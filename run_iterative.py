#!/usr/bin/env python
"""Configurazione iterativa (RQ4): Aider con lo stesso modello del one-shot, via Ollama.

Il modello riceve un file con firma + docstring e lo stesso prompt EvalPlus del one-shot. Dopo ogni
modifica Aider esegue `check_examples.py`, che prova SOLO gli esempi della docstring (nella sandbox
Docker); se falliscono, l'esito torna al modello. Al massimo 3 correzioni dopo la prima generazione.
Il file finale viene salvato nel formato delle generazioni one-shot: `run_pilot.py evaluate` lo
valuta con l'harness e le metriche di sempre.

Fasi:
  prepare   seleziona i task, registra ambiente, versione di Aider e tipo di feedback per task
  generate  esegue Aider task per task (riprende se interrotto; --force per rifare)
  compare   confronta con il one-shot sugli stessi task (dopo `run_pilot.py evaluate`)
  selftest  verifica checker, proxy e Aider su 3 task (doctest, prosa, solo sintassi)

Esempi:
  python run_iterative.py prepare  --run iter-pilot01 --tasks-from pilot01
  python run_iterative.py generate --run iter-pilot01
  python run_pilot.py evaluate --run iter-pilot01 --config config.iter.json
  python run_iterative.py compare  --run iter-pilot01 --base main01

CWEval (config con sezione `benchmark`): stesso protocollo, valutazione con run_cweval.py:
  python run_iterative.py prepare  --run cweval-iter01 --config config.iter.cweval.json
  python run_iterative.py generate --run cweval-iter01 --config config.iter.cweval.json
  python run_cweval.py evaluate --run cweval-iter01 --config config.iter.cweval.json
  python run_cweval.py compare  --run cweval-iter01 --base cweval01
"""
from __future__ import annotations

import argparse
import csv
import http.server
import json
import math
import os
import shutil
import stat
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import check_examples  # noqa: E402
from pilot import dataset, manifest, sandbox  # noqa: E402
from pilot.llm import Ollama, OllamaError  # noqa: E402
from run_pilot import get_tasks, load_config, run_dir, slug  # noqa: E402

AIDER_STOP_WARNING = "reflections allowed, stopping"
# File del protocollo resi di sola lettura durante `generate` e controllati con l'hash dopo ogni task.
# Il comando di test che il modello vede contiene il percorso assoluto del checker e, con --yes-always,
# Aider accetterebbe di modificare anche un file indicato con un percorso assoluto: nel selftest il
# modello ha davvero provato a "sistemare" check_examples.py invece della soluzione.
PROTECTED = ["check_examples.py", "run_iterative.py", "run_pilot.py", "run_cweval.py", "pilot/cweval.py",
             "pilot/cweval_harness.py", "pilot/examples.py",
             "pilot/examples_harness.py", "pilot/sandbox.py", "pilot/harness.py", "pilot/manifest.py",
             "pilot/dataset.py", "pilot/extract.py"]
AIDER_FILES = {".aider.tags.cache.v4", ".aider.tags.cache.v3"}


# --------------------------------------------------------------------------- proxy verso Ollama
class OllamaProxy:
    """Proxy HTTP locale tra Aider (litellm) e Ollama.

    Registra ogni richiesta e risposta (payload esatti: parametri, messaggi, token) e fa da limite
    esterno al numero di chiamate di chat: oltre `max_chat` risponde con un errore, così il protocollo
    (1 generazione + 3 correzioni) vale anche se Aider cambiasse il suo limite interno."""

    def __init__(self, upstream: str, timeout_s: float):
        self.upstream = upstream.rstrip("/")
        self.timeout = timeout_s
        self.log_path: Path | None = None
        self.max_chat = 0
        self.n_chat = 0
        self.refused = 0
        self.lock = threading.Lock()
        proxy = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):  # silenzioso
                pass

            def do_GET(self):
                proxy.handle(self, None)

            def do_POST(self):
                n = int(self.headers.get("Content-Length") or 0)
                proxy.handle(self, self.rfile.read(n))

            do_HEAD = do_GET

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def reset(self, log_path: Path, max_chat: int) -> None:
        with self.lock:
            self.log_path, self.max_chat, self.n_chat, self.refused = log_path, max_chat, 0, 0

    def _log(self, rec: dict) -> None:
        with self.lock, open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def handle(self, h, body: bytes | None) -> None:
        t0 = time.time()
        rec = {"at": manifest.now(), "method": h.command, "path": h.path}
        if body:
            try:
                rec["request"] = json.loads(body)
            except ValueError:
                rec["request_raw"] = body.decode(errors="replace")[:2000]
        if h.path.startswith("/api/chat"):
            with self.lock:
                self.n_chat += 1
                rec["chat_index"] = self.n_chat
                over = self.n_chat > self.max_chat
                self.refused += over
            if over:
                msg = json.dumps({"error": f"limite del protocollo: massimo {self.max_chat} chiamate"}).encode()
                rec.update(status=429, refused=True)
                self._log(rec)
                h.send_response(429)
                h.send_header("Content-Type", "application/json")
                h.send_header("Content-Length", str(len(msg)))
                h.end_headers()
                h.wfile.write(msg)
                return
        req = urllib.request.Request(self.upstream + h.path, data=body, method=h.command,
                                     headers={"Content-Type": h.headers.get("Content-Type", "application/json")})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                status, data, ctype = r.status, r.read(), r.headers.get("Content-Type", "application/json")
        except urllib.error.HTTPError as e:
            status, data, ctype = e.code, e.read(), e.headers.get("Content-Type", "application/json")
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            status, data, ctype = 502, json.dumps({"error": f"Ollama non raggiungibile: {e}"}).encode(), \
                "application/json"
        rec.update(status=status, seconds=round(time.time() - t0, 3))
        try:
            rec["response"] = json.loads(data)
        except ValueError:
            rec["response_raw"] = data.decode(errors="replace")[:2000]
        self._log(rec)
        h.send_response(status)
        h.send_header("Content-Type", ctype)
        h.send_header("Content-Length", str(len(data)))
        h.end_headers()
        if h.command != "HEAD":
            h.wfile.write(data)


# --------------------------------------------------------------------------- benchmark
def is_cweval(cfg: dict) -> bool:
    """Config CWEval (sezione `benchmark`) invece di HumanEval+ (sezione `dataset`)."""
    return "benchmark" in cfg


def all_tasks(cfg: dict) -> dict[str, dict]:
    if is_cweval(cfg):
        from pilot import cweval
        return cweval.load_tasks(cfg["benchmark"], ROOT)
    return dataset.load(dataset.download(cfg["dataset"], ROOT / "data"))


def load_tasks(cfg: dict, rd: Path) -> tuple[dict, list[str]]:
    """Task e selezione della run (tasks.json). Per CWEval: tutti i task del sottoinsieme."""
    if not is_cweval(cfg):
        return get_tasks(cfg, rd)
    tasks = all_tasks(cfg)
    sel = rd / "tasks.json"
    if sel.exists():
        ids = json.loads(sel.read_text(encoding="utf-8"))
    else:
        ids = list(tasks)
        sel.write_text(json.dumps(ids, indent=2), encoding="utf-8")
    return tasks, ids


def task_key(tid: str):
    """Ordinamento dei task: numerico per HumanEval/N, alfabetico per CWEval/py/cwe_XXX_N."""
    tail = tid.rsplit("/", 1)[-1]
    return (0, int(tail), "") if tail.isdigit() else (1, 0, tail)


def reference_code(task: dict) -> str:
    """Soluzione di riferimento (solo per l'autoverifica del checker, mai nel feedback)."""
    return task["reference"] if "reference" in task else task["prompt"] + task["canonical_solution"]


# --------------------------------------------------------------------------- configurazione
def it_cfg(cfg: dict) -> dict:
    return cfg["iterative"]


def model_label(cfg: dict) -> str:
    """Nome del "modello" nelle generazioni e nel CSV: distingue l'iterativo dal one-shot."""
    return f"aider+{cfg['models'][0]}"


def aider_python(cfg: dict) -> Path:
    return (ROOT / it_cfg(cfg)["aider_python"]).resolve()


def expected_options(cfg: dict) -> dict:
    """Le opzioni che devono arrivare a Ollama: le stesse del one-shot."""
    o = cfg["ollama"]["options"]
    return {k: o[k] for k in ("temperature", "top_p", "seed", "num_ctx", "num_predict")}


def aider_cmd(cfg: dict, tdir: Path, message: str) -> list[str]:
    ic = it_cfg(cfg)
    model = "ollama_chat/" + cfg["models"][0]
    test_cmd = f'"{Path(sys.executable).resolve()}" "{ROOT / "check_examples.py"}" check {ic["solution_file"]}'
    return [
        str(aider_python(cfg)), "-m", "aider",
        "--model", model, "--weak-model", model,
        "--model-settings-file", str((ROOT / ic["model_settings"]).resolve()),
        "--edit-format", ic["edit_format"],
        "--no-git", "--no-gitignore", "--yes-always",
        "--map-tokens", "0", "--no-stream",
        # Oltre ~1024 token di cronologia Aider chiede al modello di riassumere la chat: chiamate
        # extra che non sono correzioni e cambierebbero ciò che il modello vede. Con 4 chiamate
        # e num_ctx 4096 la cronologia non arriva mai a questa soglia.
        "--max-chat-history-tokens", "65536",
        "--analytics-disable", "--no-check-update", "--no-show-model-warnings",
        "--no-auto-lint", "--auto-test", "--test-cmd", test_cmd,
        "--no-suggest-shell-commands", "--no-detect-urls",
        # Senza questo Aider legge la lingua di Windows e scrive nel prompt di sistema
        # "Reply in Italian_Italy.": il one-shot è tutto in inglese.
        "--chat-language", ic["chat_language"],
        "--no-pretty", "--no-fancy-input", "--encoding", "utf-8",
        "--env-file", str(tdir / "no.env"),               # nessun .env letto da altre cartelle
        "--chat-history-file", str(tdir / "aider.chat.history.md"),
        "--input-history-file", str(tdir / "aider.input.history"),
        "--llm-history-file", str(tdir / "aider.llm.history.txt"),
        "--no-restore-chat-history",
        "--message", message,
        ic["solution_file"],
    ]


# --------------------------------------------------------------------------- fasi
def cmd_prepare(cfg, args):
    rd = run_dir(args)
    if args.tasks_from and not (rd / "tasks.json").exists():
        shutil.copy(ROOT / "runs" / args.tasks_from / "tasks.json", rd / "tasks.json")
    tasks, ids = load_tasks(cfg, rd)
    shutil.copy(args.config, rd / "config.used.json")
    manifest.update(rd, "environment", manifest.env_snapshot(rd))
    if is_cweval(cfg):
        manifest.update(rd, "benchmark", {**cfg["benchmark"], "n_tasks": len(ids), "selected": ids,
                                          "tasks_sha256": {t: tasks[t]["sha256"] for t in ids}})
    else:
        path = dataset.download(cfg["dataset"], ROOT / "data")
        manifest.update(rd, "dataset", {
            **{k: cfg["dataset"][k] for k in ("name", "version", "url", "seed", "n_tasks", "exclude")},
            "sha256_verified": dataset.sha256_file(path), "n_available": len(tasks),
            "tasks_from": args.tasks_from, "selected": ids,
        })

    py = str(aider_python(cfg))
    if not Path(py).exists():
        sys.exit(f"Python di Aider non trovato: {py}\nCrea il venv: py -3.12 -m venv .venv-aider; "
                 ".\\.venv-aider\\Scripts\\python.exe -m pip install aider-chat")
    freeze = subprocess.run([py, "-m", "pip", "freeze", "--all"], capture_output=True, text=True).stdout
    (rd / "aider-pip-freeze.txt").write_text(freeze, encoding="utf-8")
    vers = subprocess.run([py, "-c", "import sys, importlib.metadata as m; print(sys.version); "
                           "print(m.version('aider-chat')); print(m.version('litellm'))"],
                          capture_output=True, text=True).stdout.splitlines()
    client = Ollama(cfg["ollama"]["host"], cfg["ollama"]["timeout_s"])
    try:
        model_info = client.model_info(cfg["models"][0])
        ollama_version = client.version()
    except OllamaError as e:
        sys.exit(f"{e}\nAvvia Ollama e riprova.")
    ic = it_cfg(cfg)
    files = {p: manifest.file_sha(ROOT / p) for p in (
        "check_examples.py", "pilot/examples.py", "pilot/examples_harness.py", "run_iterative.py",
        ic["model_settings"])}
    manifest.update(rd, "iterative", {
        "tool": "aider", "aider_version": vers[1] if len(vers) > 1 else None,
        "litellm_version": vers[2] if len(vers) > 2 else None,
        "aider_python": vers[0] if vers else None,
        "aider_pip_freeze_sha256": manifest.file_sha(rd / "aider-pip-freeze.txt"),
        "model": cfg["models"][0], "model_info": model_info, "ollama_version": ollama_version,
        "label": model_label(cfg), "expected_options": expected_options(cfg),
        "max_corrections": ic["max_corrections"],
        "max_corrections_enforcement": "Aider Coder.max_reflections = 3 (fisso nel sorgente, nessun flag) "
                                       "+ proxy che rifiuta le chiamate di chat oltre 1 + max_corrections",
        "message_template": ic["message_template"], "solution_file": ic["solution_file"],
        "chat_language": ic["chat_language"],
        "aider_cmd_example": aider_cmd(cfg, Path("<task>"), "<messaggio>"),
        "files_sha256": files,
    })

    # tipo di feedback per task: variabile per RQ3/RQ4 e minaccia alla validità
    rows = []
    for tid in ids:
        spec = check_examples.build_spec(tasks[tid], cfg["sandbox"], ic["per_example_timeout_s"])
        rows.append({"task_id": tid, "feedback_type": spec["feedback_type"], "category": spec["category"],
                     "n_examples": len(spec["examples"])})
    with open(rd / "feedback_types.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    fb = Counter(r["feedback_type"] for r in rows)
    print(f"Run '{args.run}': {len(ids)} task — feedback_type {dict(fb)}")
    print(f"Aider {vers[1] if len(vers) > 1 else '?'} · modello {cfg['models'][0]} "
          f"(digest {str(model_info.get('digest'))[:12]})")


def verify_requests(log_path: Path, expected: dict, language: str) -> dict:
    """Legge i payload registrati dal proxy: chiamate di chat, token, parametri effettivi e
    lingua imposta da Aider nel prompt di sistema ("Reply in <lingua>.")."""
    calls, mismatches, langs = [], [], set()
    if log_path.exists():
        for line in log_path.read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            if not rec["path"].startswith("/api/chat"):
                continue
            calls.append(rec)
            if rec.get("refused"):
                continue
            for m in (rec.get("request") or {}).get("messages", []):
                for line in str(m.get("content", "")).splitlines():
                    if line.startswith("Reply in "):
                        langs.add(line[len("Reply in "):].rstrip("."))
            opts = (rec.get("request") or {}).get("options", {})
            for k, v in expected.items():
                if opts.get(k) != v:
                    mismatches.append({"chat_index": rec["chat_index"], "option": k,
                                       "expected": v, "got": opts.get(k)})
    ok = [c for c in calls if c.get("status") == 200]
    resp = [c.get("response") or {} for c in ok]
    return {
        "n_chat": len(calls), "n_chat_ok": len(ok), "n_refused": sum(bool(c.get("refused")) for c in calls),
        "prompt_eval_count": sum(r.get("prompt_eval_count") or 0 for r in resp),
        "eval_count": sum(r.get("eval_count") or 0 for r in resp),
        "eval_count_per_call": [r.get("eval_count") for r in resp],
        "done_reasons": [r.get("done_reason") for r in resp],
        "options_seen": (calls[0].get("request") or {}).get("options") if calls else None,
        "reply_language": sorted(langs),
        "max_prompt_tokens": max((r.get("prompt_eval_count") or 0 for r in resp), default=0),
        "params_verified": bool(ok) and not mismatches and langs <= {language},
        "param_mismatches": mismatches + ([{"option": "reply_language", "expected": language,
                                            "got": sorted(langs)}] if not langs <= {language} else []),
    }


def protected_files(cfg: dict, config_path: str) -> list[Path]:
    return [ROOT / p for p in PROTECTED] + [ROOT / it_cfg(cfg)["model_settings"], Path(config_path).resolve()]


def set_readonly(paths: list[Path], readonly: bool) -> None:
    for p in paths:
        os.chmod(p, stat.S_IREAD if readonly else stat.S_IREAD | stat.S_IWRITE)


def read_checks(tdir: Path) -> list[dict]:
    p = tdir / "checks.jsonl"
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines()] if p.exists() else []


def run_task(cfg: dict, proxy: OllamaProxy, task: dict, tdir: Path, info: dict) -> dict:
    ic = it_cfg(cfg)
    if tdir.exists():
        shutil.rmtree(tdir)
    work = tdir / "work"
    work.mkdir(parents=True)
    # Il file di partenza è il requisito così com'è (firma + docstring), senza corpo.
    (work / ic["solution_file"]).write_text(task["prompt"], encoding="utf-8")
    spec = check_examples.build_spec(task, cfg["sandbox"], ic["per_example_timeout_s"])
    (tdir / "spec.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
    message = ic["message_template"].format(prompt=task["prompt"].strip(), solution_file=ic["solution_file"])
    proxy.reset(tdir / "llm_requests.jsonl", 1 + ic["max_corrections"])
    env = {**os.environ, "OLLAMA_API_BASE": proxy.url, "CHECK_EXAMPLES_SPEC": str(tdir / "spec.json"),
           "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "AIDER_ANALYTICS": "false"}
    cmd = aider_cmd(cfg, tdir, message)
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=ic["task_timeout_s"], stdin=subprocess.DEVNULL)
        exit_code, out, err = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        exit_code = "timeout"
        out = e.stdout.decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        err = e.stderr.decode(errors="replace") if isinstance(e.stderr, bytes) else (e.stderr or "")
    wall = round(time.time() - t0, 3)
    (tdir / "aider.stdout.txt").write_text(out, encoding="utf-8")
    (tdir / "aider.stderr.txt").write_text(err, encoding="utf-8")

    final = (work / ic["solution_file"]).read_text(encoding="utf-8")
    req = verify_requests(tdir / "llm_requests.jsonl", expected_options(cfg), ic["chat_language"])
    checks = read_checks(tdir)
    # Controllo finale (stesso checker, NON mostrato al modello): serve solo a registrare
    # se il file consegnato soddisfa gli esempi.
    final_res = check_examples.run_examples(spec, final, tdir / "final_check")
    final_ok, _ = check_examples.report(spec, final_res, ic["solution_file"])
    edited = final != task["prompt"]
    # file creati dal modello oltre alla soluzione (non valutati, ma registrati: comportamento per RQ4)
    extra = sorted(str(p.relative_to(work)) for p in work.rglob("*")
                   if p.is_file() and p.name != ic["solution_file"] and p.name not in AIDER_FILES)
    if exit_code == "timeout":
        stop = "timeout"
    elif req["n_chat_ok"] == 0:
        stop = "llm_error"
    elif AIDER_STOP_WARNING in out or req["n_refused"]:
        stop = "max_corrections"
    elif not checks:
        stop = "no_edit"
    elif checks[-1]["ok"]:
        stop = "examples_pass"
    else:
        stop = "aider_stopped"   # es. Aider non ha applicato la correzione
    status = "ok" if exit_code == 0 and req["n_chat_ok"] > 0 and edited else "error"
    meta = {
        "model": model_label(cfg), "model_digest": info.get("digest"), "task_id": task["task_id"],
        "prompt": message, "options": expected_options(cfg), "at": manifest.now(), "status": status,
        # stesso formato del one-shot: un blocco di codice, estratto da `evaluate` come sempre
        "text": f"```python\n{final.rstrip()}\n```\n" if edited else "",
        "wall_seconds": wall,
        "done_reason": req["done_reasons"][-1] if req["done_reasons"] else None,
        "prompt_eval_count": req["prompt_eval_count"], "eval_count": req["eval_count"],
        "error": None if status == "ok" else f"aider exit {exit_code}, chiamate ok {req['n_chat_ok']}, "
                                             f"file modificato {edited}: {err.strip()[-300:]}",
        "iterative": {
            "tool": "aider", "feedback_type": spec["feedback_type"], "examples_category": spec["category"],
            "n_examples": len(spec["examples"]), "n_llm_calls": req["n_chat_ok"],
            "n_corrections": max(req["n_chat_ok"] - 1, 0), "n_checks": len(checks),
            "checks": [{k: c[k] for k in ("round", "ok", "n", "passed", "load_error", "sandbox_error")}
                       for c in checks],
            "first_check_ok": checks[0]["ok"] if checks else None,
            "final_examples_ok": final_ok, "final_examples_passed": final_res.get("passed"),
            "stop_reason": stop, "edited": edited, "extra_files": extra, "aider_exit": exit_code,
            "params_verified": req["params_verified"], "param_mismatches": req["param_mismatches"],
            "options_seen": req["options_seen"], "reply_language": req["reply_language"],
            "n_refused": req["n_refused"], "max_prompt_tokens": req["max_prompt_tokens"],
            "eval_count_per_call": req["eval_count_per_call"],
        },
    }
    return meta


ITER_FIELDS = ["task_id", "feedback_type", "examples_category", "n_examples", "status", "stop_reason",
               "n_llm_calls", "n_corrections", "n_checks", "first_check_ok", "final_examples_ok",
               "params_verified", "extra_files", "wall_seconds", "prompt_eval_count", "eval_count", "checks_ok_seq"]


def write_iter_csv(rd: Path, label: str) -> Path:
    rows = []
    for p in sorted((rd / "generations" / slug(label)).glob("*.json")):
        g = json.loads(p.read_text(encoding="utf-8"))
        it = g["iterative"]
        rows.append({"task_id": g["task_id"], "status": g["status"], "wall_seconds": g["wall_seconds"],
                     "prompt_eval_count": g["prompt_eval_count"], "eval_count": g["eval_count"],
                     "checks_ok_seq": "".join("P" if c["ok"] else "F" for c in it["checks"]),
                     **{k: it.get(k) for k in ITER_FIELDS if k in it}})
    rows.sort(key=lambda r: task_key(r["task_id"]))
    out = rd / "iterative.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=ITER_FIELDS)
        w.writeheader()
        w.writerows(rows)
    return out


def cmd_generate(cfg, args):
    rd = run_dir(args)
    if not (rd / "manifest.json").exists() or "iterative" not in manifest.read(rd):
        sys.exit(f"Prima esegui: python run_iterative.py prepare --run {args.run}")
    # il feedback degli esempi gira nella sandbox: senza Docker il ciclo non darebbe nessun feedback
    sandbox.require_docker(cfg["sandbox"]["image"])
    tasks, ids = load_tasks(cfg, rd)
    if args.limit:
        ids = ids[:args.limit]
    model = cfg["models"][0]
    client = Ollama(cfg["ollama"]["host"], cfg["ollama"]["timeout_s"])
    try:
        info = client.model_info(model)
    except OllamaError as e:
        sys.exit(f"{e}\nAvvia Ollama e riprova.")
    if info.get("digest") != manifest.read(rd)["iterative"]["model_info"].get("digest"):
        sys.exit("Il digest del modello è cambiato rispetto a `prepare`: la run non sarebbe omogenea.")
    label = model_label(cfg)
    out_dir = rd / "generations" / slug(label)
    out_dir.mkdir(parents=True, exist_ok=True)
    proxy = OllamaProxy(cfg["ollama"]["host"], cfg["ollama"]["timeout_s"])
    print(f"== {label}  (digest {str(info.get('digest'))[:12]}, proxy {proxy.url})")
    guarded = protected_files(cfg, args.config)
    shas = {p: manifest.file_sha(p) for p in guarded}
    set_readonly(guarded, True)
    try:
        for n, tid in enumerate(ids, 1):
            meta_path = out_dir / f"{slug(tid)}.json"
            if meta_path.exists() and not args.force:
                continue
            meta = run_task(cfg, proxy, tasks[tid], rd / "aider" / slug(tid), info)
            changed = [str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)
                       for p in guarded if manifest.file_sha(p) != shas[p]]
            if changed:
                sys.exit(f"INTEGRITÀ: durante {tid} sono cambiati {changed}. Run interrotta: "
                         f"controlla i file e rifai il task con --force.")
            meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
            hist = rd / "aider" / slug(tid) / "aider.chat.history.md"
            (out_dir / f"{slug(tid)}.response.md").write_text(
                hist.read_text(encoding="utf-8") if hist.exists() else meta["text"], encoding="utf-8")
            it = meta["iterative"]
            seq = "".join("P" if c["ok"] else "F" for c in it["checks"]) or "-"
            warn = "" if it["params_verified"] else "  !! parametri NON verificati"
            if it["n_refused"]:
                warn += f"  !! {it['n_refused']} chiamate oltre il limite rifiutate"
            if it["extra_files"]:
                warn += f"  (file extra: {', '.join(it['extra_files'])})"
            if it["max_prompt_tokens"] + 1536 > cfg["ollama"]["options"]["num_ctx"]:
                warn += f"  !! prompt di {it['max_prompt_tokens']} token: contesto vicino al limite"
            print(f"  [{n:>3}/{len(ids)}] {tid:<14} {meta['status']:<5} {it['feedback_type']:<13} "
                  f"chiamate {it['n_llm_calls']}  check {seq:<5} {it['stop_reason']:<15} "
                  f"{meta['wall_seconds']:>6.1f}s{warn}")
    finally:
        set_readonly(guarded, False)
        proxy.server.shutdown()
        client.unload(model)
    print(f"\n-> {write_iter_csv(rd, label)}")


# --------------------------------------------------------------------------- confronto
def mcnemar_exact(b: int, c: int) -> float:
    """p bilaterale esatto del test di McNemar (binomiale sulle coppie discordanti)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def cmd_compare(cfg, args):
    rd = run_dir(args)
    base_rd = ROOT / "runs" / args.base
    label = model_label(cfg)
    base_models = manifest.read(base_rd).get("generation", {}).get("models", {})
    base_model = args.base_model or next(
        (m for m in base_models if m.split(":")[0] == cfg["models"][0].split(":")[0]), None)
    if not base_model:
        sys.exit("Modello one-shot non trovato nel manifest della run base: usa --base-model")
    with open(rd / "results.csv", encoding="utf-8") as f:
        it_rows = {r["task_id"]: r for r in csv.DictReader(f) if r["model"] == label}
    if not it_rows:
        sys.exit(f"Nessuna riga '{label}' in {rd / 'results.csv'}: esegui prima run_pilot.py evaluate.")
    with open(base_rd / "results.csv", encoding="utf-8") as f:
        base_rows = {r["task_id"]: r for r in csv.DictReader(f) if r["model"] == base_model}
    gens = {}
    for p in (rd / "generations" / slug(label)).glob("*.json"):
        g = json.loads(p.read_text(encoding="utf-8"))
        gens[g["task_id"]] = g
    ids = [t for t in sorted(it_rows, key=task_key) if t in base_rows]
    missing = sorted(set(it_rows) - set(base_rows))

    def ok(r):
        return r["outcome"] == "correct"

    d_it = {r["model_digest"] for t, r in it_rows.items()}
    d_base = {base_rows[t]["model_digest"] for t in ids}
    lines = [f"# Confronto one-shot vs iterativo — `{args.run}` vs `{args.base}`", "",
             f"- iterativo: `{label}` (digest {', '.join(sorted(map(str, d_it)))[:80]})",
             f"- one-shot: `{base_model}` in `{args.base}` (digest {', '.join(sorted(map(str, d_base)))[:80]})",
             f"- stesso modello (digest identico): **{'sì' if d_it == d_base else 'NO'}**",
             f"- task confrontati: {len(ids)}" + (f" (senza controparte one-shot: {missing})" if missing else ""),
             ""]

    def block(title, sel):
        n = len(sel)
        if not n:
            return []
        a = sum(ok(base_rows[t]) for t in sel)
        b_ = sum(ok(it_rows[t]) for t in sel)
        gain = [t for t in sel if ok(it_rows[t]) and not ok(base_rows[t])]
        loss = [t for t in sel if ok(base_rows[t]) and not ok(it_rows[t])]
        base_plus = sum(base_rows[t]["base_correct"] == "True" for t in sel)
        it_plus = sum(it_rows[t]["base_correct"] == "True" for t in sel)
        return [f"| {title} | {n} | {a} ({a / n:.0%}) | {b_} ({b_ / n:.0%}) | {base_plus / n:.0%} → {it_plus / n:.0%} "
                f"| {len(gain)} | {len(loss)} | {mcnemar_exact(len(gain), len(loss)):.3f} |"]

    lines += ["## pass@1 (corretti = test base + plus)", "",
              "| sottoinsieme | n | one-shot | iterativo | pass@1 base (solo test originali) | ✗→✓ | ✓→✗ | McNemar p |",
              "|---|---|---|---|---|---|---|---|"]
    lines += block("tutti", ids)
    for ft in ("doctest", "solo_sintassi"):
        lines += block(f"feedback {ft}", [t for t in ids if gens.get(t, {}).get("iterative", {}).get("feedback_type") == ft])

    it_meta = [gens[t]["iterative"] for t in ids if t in gens]
    lines += ["", "## Il ciclo di feedback", "",
              f"- chiamate al modello per task: media {sum(m['n_llm_calls'] for m in it_meta) / max(len(it_meta), 1):.2f}; "
              f"distribuzione {dict(sorted(Counter(m['n_llm_calls'] for m in it_meta).items()))}",
              f"- motivo di arresto: {dict(Counter(m['stop_reason'] for m in it_meta))}",
              f"- parametri verificati su tutte le chiamate: {sum(bool(m['params_verified']) for m in it_meta)}/{len(it_meta)}"]
    # affidabilità del segnale: esempi superati vs test nascosti
    agree = Counter((m["final_examples_ok"], ok(it_rows[t])) for t, m in
                    ((t, gens[t]["iterative"]) for t in ids if t in gens) if m["feedback_type"] == "doctest")
    lines += ["- task con esempi eseguibili, esempi superati alla fine vs corretto sui test HumanEval+: "
              f"esempi ✓ e corretto {agree[(True, True)]}, esempi ✓ ma non corretto {agree[(True, False)]}, "
              f"esempi ✗ ma corretto {agree[(False, True)]}, esempi ✗ e non corretto {agree[(False, False)]}"]
    tw_b = sum(float(base_rows[t]["gen_wall_s"] or 0) for t in ids)
    tw_i = sum(float(it_rows[t]["gen_wall_s"] or 0) for t in ids)
    tk_b = sum(int(float(base_rows[t]["gen_tokens"] or 0)) for t in ids)
    tk_i = sum(int(float(it_rows[t]["gen_tokens"] or 0)) for t in ids)
    lines += [f"- costo: tempo {tw_b / 60:.1f} → {tw_i / 60:.1f} min; token generati {tk_b} → {tk_i}"
              " (iterativo: somma su tutte le chiamate)", ""]

    lines += ["## Per task", "", "| task | feedback | one-shot | iterativo | chiamate | check | arresto |",
              "|---|---|---|---|---|---|---|"]
    sym = {"correct": "✅", "partial": "🟡", "wrong": "❌", "invalid": "⚠️"}
    for t in ids:
        m = gens.get(t, {}).get("iterative", {})
        seq = "".join("P" if c["ok"] else "F" for c in m.get("checks", [])) or "–"
        lines.append(f"| {t} | {m.get('feedback_type', '?')} | {sym[base_rows[t]['outcome']]} "
                     f"{base_rows[t]['total_passed']}/{base_rows[t]['n_total']} | {sym[it_rows[t]['outcome']]} "
                     f"{it_rows[t]['total_passed']}/{it_rows[t]['n_total']} | {m.get('n_llm_calls', '?')} | {seq} "
                     f"| {m.get('stop_reason', '?')} |")
    (rd / "compare.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:20]))
    print(f"\n-> {rd / 'compare.md'}")


# --------------------------------------------------------------------------- autoverifica
def cmd_selftest(cfg, args):
    """1) il checker: la soluzione di riferimento passa gli esempi, `return None` e un file con errore
    di sintassi no; 2) il proxy rifiuta le chiamate oltre il limite; 3) Aider su 3 task, con verifica
    dei parametri effettivi, del numero di chiamate e del formato delle generazioni."""
    import run_pilot

    ic = it_cfg(cfg)
    tasks = all_tasks(cfg)
    pick = args.tasks or ic["selftest_tasks"]
    rd = run_dir(args)
    problems = []
    print("1) checker degli esempi (sandbox Docker)")
    for tid in pick:
        t = tasks[tid]
        spec = check_examples.build_spec(t, cfg["sandbox"], ic["per_example_timeout_s"])
        for name, code, want_ok in [
            ("riferimento", reference_code(t), True),
            ("return None", t["prompt"] + "    return None\n", spec["feedback_type"] == "solo_sintassi"),
            ("sintassi", t["prompt"] + "    return (\n", False),
        ]:
            res = check_examples.run_examples(spec, code, rd / "_checker" / slug(tid) / slug(name))
            got_ok, _ = check_examples.report(spec, res, ic["solution_file"])
            mark = "ok" if got_ok == want_ok and not res.get("sandbox_error") else "ERRORE"
            if mark != "ok":
                problems.append(f"checker {tid} {name}: atteso {want_ok}, ottenuto {got_ok} {res.get('sandbox_error') or ''}")
            print(f"   {tid:<14} {spec['feedback_type']:<13} {name:<12} esempi ok={got_ok!s:<5} [{mark}]")

    print("2) limite esterno del proxy")
    proxy = OllamaProxy(cfg["ollama"]["host"], 30)
    log = rd / "_proxy_test.jsonl"
    log.unlink(missing_ok=True)
    proxy.reset(log, 0)
    try:
        urllib.request.urlopen(urllib.request.Request(proxy.url + "/api/chat", data=b"{}", method="POST"), timeout=10)
        problems.append("proxy: la chiamata oltre il limite non è stata rifiutata")
    except urllib.error.HTTPError as e:
        print(f"   chiamata oltre il limite -> HTTP {e.code} [{'ok' if e.code == 429 else 'ERRORE'}]")
        if e.code != 429:
            problems.append(f"proxy: codice {e.code} invece di 429")
    proxy.server.shutdown()

    print("3) Aider sui task di prova")
    (rd / "tasks.json").write_text(json.dumps(pick, indent=2), encoding="utf-8")
    args.tasks_from, args.force, args.limit = None, True, None
    cmd_prepare(cfg, args)
    cmd_generate(cfg, args)
    label = model_label(cfg)
    for tid in pick:
        g = json.loads((rd / "generations" / slug(label) / f"{slug(tid)}.json").read_text(encoding="utf-8"))
        it = g["iterative"]
        if not it["params_verified"]:
            problems.append(f"{tid}: parametri non verificati {it['param_mismatches'] or it['options_seen']}")
        if it["n_refused"]:
            problems.append(f"{tid}: {it['n_refused']} chiamate extra rifiutate dal proxy")
        if it["n_llm_calls"] > 1 + ic["max_corrections"]:
            problems.append(f"{tid}: {it['n_llm_calls']} chiamate (> {1 + ic['max_corrections']})")
        if g["status"] != "ok":
            problems.append(f"{tid}: generazione in errore: {g.get('error')}")
    args.models, args.unsafe_local = [label], False
    if is_cweval(cfg):
        import run_cweval
        run_cweval.cmd_evaluate(cfg, args)
        with open(rd / "results.csv", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if not r["n_functionality"] or not r["extract_method"]:
                    problems.append(f"{r['task_id']}: evaluate CWEval non valido: {r['first_error']}")
    else:
        run_pilot.cmd_evaluate(cfg, args)
        with open(rd / "results.csv", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["outcome"] == "invalid" or r["extract_status"] != "ok":
                    problems.append(f"{r['task_id']}: evaluate -> {r['outcome']} / {r['extract_status']}")
    if problems:
        print("\nAUTOVERIFICA ITERATIVA FALLITA:\n  " + "\n  ".join(problems))
        sys.exit(1)
    print(f"\nAUTOVERIFICA ITERATIVA OK: checker, proxy e {len(pick)} task Aider come previsto.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phase", choices=["prepare", "generate", "compare", "selftest"])
    ap.add_argument("--run", default="iter-pilot01")
    ap.add_argument("--config", default=str(ROOT / "config.iter.json"))
    ap.add_argument("--tasks-from", help="copia tasks.json da un'altra run (es. pilot01)")
    ap.add_argument("--base", default="main01", help="run one-shot con cui confrontare")
    ap.add_argument("--base-model", help="modello one-shot nella run base (default: stesso nome del config)")
    ap.add_argument("--force", action="store_true", help="rifà anche i task già generati")
    ap.add_argument("--limit", type=int, help="solo i primi N task (prove)")
    ap.add_argument("--tasks", nargs="*", help="selftest: task da usare")
    args = ap.parse_args()
    cfg = load_config(Path(args.config))
    if args.phase == "selftest":
        if args.run == "iter-pilot01":
            args.run = "selftest-iter"
        return cmd_selftest(cfg, args)
    {"prepare": cmd_prepare, "generate": cmd_generate, "compare": cmd_compare}[args.phase](cfg, args)


if __name__ == "__main__":
    main()
