#!/usr/bin/env python
"""Pilota: generazione di codice da requisiti (HumanEval+) con modelli locali via Ollama.

Fasi (ognuna riprende da dove si era fermata; --force per rifare):
  prepare   scarica e verifica il dataset, seleziona i problemi, registra l'ambiente
  generate  invia i prompt ai modelli e salva le risposte grezze
  evaluate  estrae il codice, esegue i test nella sandbox, calcola radon + Bandit -> results.csv
  analyze   riepilogo per modello (summary.md) e schede dei fallimenti (failures.md)
  all       tutte le fasi in sequenza

Esempi:
  python run_pilot.py prepare
  python run_pilot.py selftest                 # verifica la pipeline con soluzioni note
  python run_pilot.py generate --models qwen2.5-coder:7b-instruct
  python run_pilot.py evaluate
  python run_pilot.py analyze
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

from pilot import dataset, manifest, sandbox, static_metrics
from pilot.extract import prepare_candidate
from pilot.llm import Ollama, OllamaError

ROOT = Path(__file__).resolve().parent
PSEUDO = {"__canonical__", "__null__"}  # pseudo-modelli per l'autoverifica della pipeline

CSV_FIELDS = [
    "run", "model", "model_digest", "task_id",
    "gen_status", "gen_wall_s", "gen_tokens", "done_reason",
    "extract_status", "extract_method", "sanitized", "prompt_context_added",
    "outcome", "failure_kind", "base_correct",
    "n_base", "base_passed", "n_plus", "plus_passed", "n_total", "total_passed", "pass_rate",
    "n_fail", "n_error", "n_timeout", "n_skipped", "error_types",
    "first_fail_in_base", "first_fail_status", "first_fail_input", "first_fail_expected", "first_fail_got",
    "eval_seconds",
] + list(static_metrics.EMPTY.keys()) + ["code_sha256"]


# --------------------------------------------------------------------------- util
def slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")


def load_config(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def run_dir(args) -> Path:
    d = ROOT / "runs" / args.run
    d.mkdir(parents=True, exist_ok=True)
    return d


def get_tasks(cfg: dict, rd: Path) -> tuple[dict, list[str]]:
    path = dataset.download(cfg["dataset"], ROOT / "data")
    tasks = dataset.load(path)
    sel_file = rd / "tasks.json"
    if sel_file.exists():
        ids = json.loads(sel_file.read_text(encoding="utf-8"))
    else:
        ids = dataset.select(tasks, cfg["dataset"])
        sel_file.write_text(json.dumps(ids, indent=2), encoding="utf-8")
    return tasks, ids


# --------------------------------------------------------------------------- fasi
def cmd_prepare(cfg, args):
    rd = run_dir(args)
    path = dataset.download(cfg["dataset"], ROOT / "data")
    tasks, ids = get_tasks(cfg, rd)
    shutil.copy(args.config, rd / "config.used.json")
    manifest.update(rd, "environment", manifest.env_snapshot(rd))
    manifest.update(rd, "dataset", {
        **{k: cfg["dataset"][k] for k in ("name", "version", "url", "seed", "n_tasks", "exclude")},
        "sha256_verified": dataset.sha256_file(path),
        "n_available": len(tasks),
        "selected": ids,
    })
    manifest.update(rd, "harness_sha256", manifest.file_sha(sandbox.HARNESS))
    print(f"Run '{args.run}': {len(ids)} problemi selezionati -> {rd / 'tasks.json'}")
    print("  " + ", ".join(ids))


def pseudo_response(model: str, task: dict) -> str:
    if model == "__canonical__":
        body = task["prompt"] + task["canonical_solution"]
    else:
        body = task["prompt"] + "    return None\n"
    return f"Here is the solution:\n```python\n{body}```\n"


def cmd_generate(cfg, args):
    rd = run_dir(args)
    tasks, ids = get_tasks(cfg, rd)
    models = args.models or cfg["models"]
    oc = cfg["ollama"]
    client = Ollama(oc["host"], oc["timeout_s"])
    gen_info = manifest.read(rd).get("generation", {"models": {}})
    gen_info["prompt_template"] = cfg["prompt_template"]
    gen_info["options"] = oc["options"]

    real = [m for m in models if m not in PSEUDO]
    if real:
        try:
            gen_info["ollama_version"] = client.version()
        except OllamaError as e:
            sys.exit(f"{e}\nAvvia Ollama (app o `ollama serve`) e riprova.")

    for model in models:
        out_dir = rd / "generations" / slug(model)
        out_dir.mkdir(parents=True, exist_ok=True)
        if model in PSEUDO:
            info = {"name": model, "digest": "pseudo"}
        else:
            try:
                info = client.model_info(model)
            except OllamaError as e:
                print(f"[SALTATO] {e}")
                continue
        gen_info["models"][model] = info
        manifest.update(rd, "generation", gen_info)
        print(f"\n== {model}  (digest {str(info.get('digest'))[:12]})")

        for n, tid in enumerate(ids, 1):
            meta_path = out_dir / f"{slug(tid)}.json"
            if meta_path.exists() and not args.force:
                continue
            task = tasks[tid]
            prompt = cfg["prompt_template"].format(prompt=task["prompt"].strip())
            meta = {"model": model, "model_digest": info.get("digest"), "task_id": tid,
                    "prompt": prompt, "options": oc["options"], "at": manifest.now()}
            if model in PSEUDO:
                meta.update(status="ok", text=pseudo_response(model, task), wall_seconds=0)
            else:
                try:
                    meta.update(status="ok", **client.chat(model, prompt, oc["options"]))
                except OllamaError as e:
                    meta.update(status="error", error=str(e), text="")
            meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
            (out_dir / f"{slug(tid)}.response.md").write_text(meta["text"], encoding="utf-8")
            toks = meta.get("eval_count")
            print(f"  [{n:>2}/{len(ids)}] {tid:<14} {meta['status']:<5} "
                  f"{meta.get('wall_seconds', 0):>6.1f}s  {toks if toks is not None else '-'} token")
        if model not in PSEUDO:
            client.unload(model)


def classify(gen: dict, ext: dict, res: dict | None) -> tuple[str, str]:
    if gen["status"] != "ok":
        return "wrong", "generation_error"
    if ext["extract_status"] != "ok":
        return "wrong", ext["extract_status"]
    if res is None or res.get("sandbox_error"):
        return "invalid", "sandbox_error"
    if res["load_error"]:
        return "wrong", "load_error:" + res["load_error"].split(":")[0]
    total = res["n_base"] + res["n_plus"]
    passed = res["base_passed"] + res["plus_passed"]
    if passed == total:
        return "correct", ""
    c = res["counts"]
    # gli input "skipped" seguono sempre timeout/crash ripetuti: non contano per la causa dominante
    kinds = {"wrong_output": c["fail"], "exception": c["error"], "timeout": c["timeout"]}
    kind = max(kinds, key=kinds.get)
    if kind == "exception" and res["error_types"]:
        kind += ":" + max(res["error_types"], key=res["error_types"].get)
    return ("partial" if passed > 0 else "wrong"), kind


def cmd_evaluate(cfg, args):
    rd = run_dir(args)
    tasks, ids = get_tasks(cfg, rd)
    sb = dict(cfg["sandbox"])
    if args.unsafe_local:
        sb["backend"] = "local"
        print("ATTENZIONE: sandbox locale NON isolata. Usala solo per il debug con __canonical__/__null__.")
    if sb["backend"] == "docker":
        sandbox.require_docker(sb["image"])  # prima di toccare qualsiasi campione
        manifest.update(rd, "sandbox", {**sb, **sandbox.docker_info(sb["image"])})
    else:
        manifest.update(rd, "sandbox", sb)
    # L'harness o le metriche possono cambiare dopo `prepare` (es. rivalutazione di una run):
    # si registra la versione effettivamente usata per valutare.
    manifest.update(rd, "evaluation", {
        "harness_sha256": manifest.file_sha(sandbox.HARNESS),
        "static_metrics_sha256": manifest.file_sha(Path(static_metrics.__file__)),
        "packages": manifest.package_versions(),
    })

    gen_root = rd / "generations"
    model_dirs = sorted(p for p in gen_root.iterdir() if p.is_dir()) if gen_root.exists() else []
    if args.models:
        wanted = {slug(m) for m in args.models}
        model_dirs = [p for p in model_dirs if p.name in wanted]
    rows = []
    for mdir in model_dirs:
        print(f"\n== {mdir.name}")
        for n, tid in enumerate(ids, 1):
            meta_path = mdir / f"{slug(tid)}.json"
            if not meta_path.exists():
                continue
            gen = json.loads(meta_path.read_text(encoding="utf-8"))
            task = tasks[tid]
            sdir = rd / "eval" / mdir.name / slug(tid)
            res_path = sdir / "result.json"
            if res_path.exists() and not args.force:
                rows.append(json.loads(res_path.read_text(encoding="utf-8"))["row"])
                continue
            sdir.mkdir(parents=True, exist_ok=True)
            ext = prepare_candidate(gen.get("text", ""), task["prompt"], task["entry_point"]) \
                if gen["status"] == "ok" else {"extract_status": "generation_error", "code": None,
                                               "generated_code": None, "extract_method": None,
                                               "sanitized": False, "prompt_context_added": False}
            res = None
            metrics = dict(static_metrics.EMPTY)
            if ext.get("code"):
                (sdir / "candidate.py").write_text(ext["code"], encoding="utf-8")
            if ext["extract_status"] == "ok":
                (sdir / "generated.py").write_text(ext["generated_code"], encoding="utf-8")
                (sdir / "canonical.py").write_text(task["prompt"] + task["canonical_solution"], encoding="utf-8")
                (sdir / "task.json").write_text(json.dumps({
                    "entry_point": task["entry_point"], "atol": task["atol"],
                    "base_input": task["base_input"], "plus_input": task["plus_input"],
                    "per_input_timeout_s": sb["per_input_timeout_s"], "load_timeout_s": sb["load_timeout_s"],
                }), encoding="utf-8")
                res = sandbox.evaluate(sdir, sb)
                metrics.update(static_metrics.compute(sdir / "generated.py"))
            outcome, kind = classify(gen, ext, res)
            ok_res = res if res and not res.get("sandbox_error") else {}
            ff = ok_res.get("first_fail") or {}
            counts = ok_res.get("counts", {})
            nb, npl = ok_res.get("n_base", len(task["base_input"])), ok_res.get("n_plus", len(task["plus_input"]))
            bp, pp = ok_res.get("base_passed", 0), ok_res.get("plus_passed", 0)
            row = {
                "run": args.run, "model": gen["model"], "model_digest": gen.get("model_digest"),
                "task_id": tid, "gen_status": gen["status"], "gen_wall_s": gen.get("wall_seconds"),
                "gen_tokens": gen.get("eval_count"), "done_reason": gen.get("done_reason"),
                "extract_status": ext["extract_status"], "extract_method": ext.get("extract_method"),
                "sanitized": ext.get("sanitized"), "prompt_context_added": ext.get("prompt_context_added"),
                "outcome": outcome, "failure_kind": kind, "base_correct": bool(ok_res) and bp == nb,
                "n_base": nb, "base_passed": bp, "n_plus": npl, "plus_passed": pp,
                "n_total": nb + npl, "total_passed": bp + pp,
                "pass_rate": round((bp + pp) / (nb + npl), 4) if (nb + npl) else 0,
                "n_fail": counts.get("fail"), "n_error": counts.get("error"),
                "n_timeout": counts.get("timeout"), "n_skipped": counts.get("skipped"),
                "error_types": json.dumps(ok_res.get("error_types", {})) if ok_res else "",
                "first_fail_in_base": ff.get("in_base"), "first_fail_status": ff.get("status"),
                "first_fail_input": ff.get("input"), "first_fail_expected": ff.get("expected"),
                "first_fail_got": ff.get("got_or_error") or ext.get("syntax_error")
                                  or (res or {}).get("sandbox_error"),
                "eval_seconds": ok_res.get("eval_seconds"),
                **metrics,
                "code_sha256": manifest.file_sha(sdir / "generated.py") if ext["extract_status"] == "ok" else None,
            }
            res_path.write_text(json.dumps({"row": row, "harness": res, "extract": {
                k: v for k, v in ext.items() if k not in ("code", "generated_code")}},
                indent=2, ensure_ascii=False), encoding="utf-8")
            rows.append(row)
            print(f"  [{n:>2}/{len(ids)}] {tid:<14} {outcome:<8} {row['total_passed']:>4}/{row['n_total']:<4} {kind}")

    write_csv(rd, rows)


def write_csv(rd: Path, new_rows: list[dict]) -> None:
    """Riscrive results.csv unendo tutti i result.json presenti (così il CSV è sempre completo)."""
    rows = []
    for p in sorted((rd / "eval").glob("*/*/result.json")):
        rows.append(json.loads(p.read_text(encoding="utf-8"))["row"])
    rows.sort(key=lambda r: (r["model"], int(r["task_id"].split("/")[1])))
    with open(rd / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"\n{len(rows)} righe -> {rd / 'results.csv'}")


# --------------------------------------------------------------------------- analisi
def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 2) if xs else None


def cmd_analyze(cfg, args):
    rd = run_dir(args)
    with open(rd / "results.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by_model = defaultdict(list)
    for r in rows:
        by_model[r["model"]].append(r)

    head = ["modello", "n", "corretti", "parziali", "errati", "invalidi",
            "pass@1 base", "pass@1 plus", "pass-rate medio", "CC max medio", "Cog max medio",
            "MI medio", "SLOC medio", "pylint C/R/W/E", "Bandit H/M/L", "s/gen medio"]
    lines = [f"# Riepilogo run `{args.run}`\n",
             "pass@1 base = supera i test originali HumanEval; pass@1 plus = supera anche i test "
             "estesi HumanEval+ (= 'corretti'). Metriche di codice calcolate solo sui campioni "
             "con codice estratto valido.\n",
             "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for model, rs in by_model.items():
        n = len(rs)
        oc = Counter(r["outcome"] for r in rs)
        base = sum(r["base_correct"] == "True" for r in rs)
        bandit = [sum(int(r[k] or 0) for r in rs) for k in ("bandit_high", "bandit_medium", "bandit_low")]
        pyl = [sum(int(r.get(k) or 0) for r in rs)
               for k in ("pylint_convention", "pylint_refactor", "pylint_warning", "pylint_error")]
        lines.append("| " + " | ".join(str(x) for x in [
            model, n, oc["correct"], oc["partial"], oc["wrong"], oc["invalid"],
            f"{base / n:.0%}", f"{oc['correct'] / n:.0%}",
            _mean([_f(r["pass_rate"]) for r in rs]),
            _mean([_f(r["cc_max"]) for r in rs]), _mean([_f(r.get("cog_max")) for r in rs]),
            _mean([_f(r["mi"]) for r in rs]),
            _mean([_f(r["sloc"]) for r in rs]), "/".join(map(str, pyl)), "/".join(map(str, bandit)),
            _mean([_f(r["gen_wall_s"]) for r in rs]),
        ]) + " |")

    lines += ["", "## Tipi di fallimento (parziali + errati)", ""]
    kinds = sorted({r["failure_kind"] for r in rows if r["outcome"] in ("partial", "wrong")})
    if kinds:
        lines += ["| tipo | " + " | ".join(by_model) + " |", "|" + "---|" * (len(by_model) + 1)]
        for k in kinds:
            lines.append(f"| {k} | " + " | ".join(
                str(sum(r["failure_kind"] == k and r["outcome"] in ("partial", "wrong") for r in rs))
                for rs in by_model.values()) + " |")

    lines += ["", "## Esito per problema", "",
              "| task | " + " | ".join(by_model) + " |", "|" + "---|" * (len(by_model) + 1)]
    sym = {"correct": "✅", "partial": "🟡", "wrong": "❌", "invalid": "⚠️"}
    for tid in dict.fromkeys(r["task_id"] for r in rows):
        cells = []
        for rs in by_model.values():
            r = next((x for x in rs if x["task_id"] == tid), None)
            cells.append(f"{sym[r['outcome']]} {r['total_passed']}/{r['n_total']}" if r else "–")
        lines.append(f"| {tid} | " + " | ".join(cells) + " |")
    (rd / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Schede dei fallimenti, per la lettura qualitativa
    tasks, _ = get_tasks(cfg, rd)
    fl = [f"# Fallimenti — run `{args.run}`\n"]
    for r in rows:
        if r["outcome"] == "correct":
            continue
        sdir = rd / "eval" / slug(r["model"]) / slug(r["task_id"])
        code_p = sdir / "candidate.py"
        req = tasks[r["task_id"]]["prompt"].strip()
        extra = iterative_card(rd, r)
        code_title = ("Ultima versione del codice (valutata)" if any("Prima versione" in x for x in extra)
                      else "Codice generato")
        fl += [f"## {r['task_id']} — {r['model']} — {r['outcome']} ({r['failure_kind']})", "",
               f"- test superati: {r['total_passed']}/{r['n_total']} "
               f"(base {r['base_passed']}/{r['n_base']}, plus {r['plus_passed']}/{r['n_plus']})",
               (f"- primo input fallito{' (test base)' if r['first_fail_in_base'] == 'True' else ' (test plus)'}: "
                f"`{r['first_fail_input']}`\n"
                f"- atteso: `{r['first_fail_expected']}` — ottenuto/errore: `{r['first_fail_got']}`")
               if r["first_fail_input"] else f"- errore: `{r['first_fail_got']}`",
               f"- note: `[ ]` causa: ______  (requisito ambiguo / caso limite / logica / formato / altro)",
               "", "<details><summary>Requisito</summary>\n", "```python", req, "```", "</details>", "",
               *extra,
               f"<details><summary>{code_title}</summary>\n", "```python",
               code_p.read_text(encoding="utf-8").strip() if code_p.exists() else "(nessun codice)",
               "```", "</details>", ""]
    (rd / "failures.md").write_text("\n".join(fl), encoding="utf-8")
    print("\n".join(lines))
    print(f"\n-> {rd / 'summary.md'}\n-> {rd / 'failures.md'}")


def iterative_card(rd: Path, r: dict) -> list[str]:
    """Righe in più della scheda per la configurazione iterativa (run_iterative.py): dati del ciclo e,
    se diversa dall'ultima, la prima versione del codice scritta dal modello (round 0, prima di ogni
    feedback). Per le run one-shot non aggiunge niente."""
    gen_p = rd / "generations" / slug(r["model"]) / f"{slug(r['task_id'])}.json"
    if not gen_p.exists():
        return []
    it = json.loads(gen_p.read_text(encoding="utf-8")).get("iterative")
    if not it:
        return []
    seq = "".join("P" if c["ok"] else "F" for c in it["checks"]) or "–"
    final_ok = "sì" if it["final_examples_ok"] else "no"
    if it["feedback_type"] == "solo_sintassi":
        final_ok += " (solo sintassi: nessun esempio eseguibile)"
    tdir = rd / "aider" / slug(r["task_id"])
    # versioni del codice nei round, in lettere: "A A A A" = il modello ripropone sempre lo stesso codice
    versions = ""
    checks_p = tdir / "checks.jsonl"
    if checks_p.exists():
        shas = [json.loads(l)["code_sha256"] for l in checks_p.read_text(encoding="utf-8").splitlines() if l.strip()]
        letters = {h: chr(65 + i) for i, h in enumerate(dict.fromkeys(shas))}
        versions = f", versioni del codice `{' '.join(letters[h] for h in shas)}` ({len(letters)} distinte)"
    out = [f"- ciclo: {it['n_llm_calls']} chiamate ({it['n_corrections']} correzioni), check `{seq}`{versions}, "
           f"esempi superati alla fine: {final_ok}, motivo di arresto: `{it['stop_reason']}`"
           + (f", file extra creati: {', '.join(it['extra_files'])}" if it.get("extra_files") else ""), ""]
    first_p, last_p = tdir / "checks" / "00" / "candidate.py", tdir / "work" / "solution.py"
    if first_p.exists() and last_p.exists():
        first = first_p.read_text(encoding="utf-8").strip()
        if first != last_p.read_text(encoding="utf-8").strip():
            out += ["<details><summary>Prima versione del codice (round 0, prima del feedback)</summary>\n",
                    "```python", first, "```", "</details>", "",
                    "<details><summary>Rapporti del check mostrati al modello</summary>\n", "```"]
            for rep in sorted((tdir / "checks").glob("[0-9][0-9]/report.txt")):
                out += [f"# round {rep.parent.name}", rep.read_text(encoding="utf-8").strip(), ""]
            out += ["```", "</details>", ""]
    return out


def cmd_selftest(cfg, args):
    """La soluzione canonica deve risultare 'correct' ovunque, il pseudo-modello __null__ mai."""
    args.models = ["__canonical__", "__null__"]
    args.force = True
    cmd_prepare(cfg, args)
    cmd_generate(cfg, args)
    cmd_evaluate(cfg, args)
    rd = run_dir(args)
    with open(rd / "results.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    bad = [r for r in rows if (r["model"] == "__canonical__") != (r["outcome"] == "correct")]
    if bad:
        print("\nAUTOVERIFICA FALLITA su:", [(r["model"], r["task_id"], r["outcome"]) for r in bad])
        sys.exit(1)
    print(f"\nAUTOVERIFICA OK: {len(rows)} campioni classificati come previsto.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phase", choices=["prepare", "generate", "evaluate", "analyze", "all", "selftest"])
    ap.add_argument("--run", default="pilot01", help="nome della run (cartella in runs/)")
    ap.add_argument("--config", default=str(ROOT / "config.json"))
    ap.add_argument("--models", nargs="*", help="sovrascrive i modelli del config")
    ap.add_argument("--force", action="store_true", help="rifà anche i campioni già presenti")
    ap.add_argument("--unsafe-local", action="store_true",
                    help="esegue i test senza Docker (NON isolato, solo debug)")
    args = ap.parse_args()
    cfg = load_config(Path(args.config))
    if args.phase == "selftest":
        if args.run == "pilot01":
            args.run = "selftest"
        return cmd_selftest(cfg, args)
    phases = ["prepare", "generate", "evaluate", "analyze"] if args.phase == "all" else [args.phase]
    for ph in phases:
        globals()[f"cmd_{ph}"](cfg, args)


if __name__ == "__main__":
    main()
