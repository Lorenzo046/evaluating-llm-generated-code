#!/usr/bin/env python
"""CWEval, sottoinsieme Python: funzionalità e sicurezza del codice generato (one-shot).

Stessi modelli e parametri di generazione di main01 (greedy, seed 42), prompt "direct" di CWEval.
I test del benchmark girano nella sandbox Docker `tesi-cweval` (niente rete, sola lettura, nobody).

Fasi (ognuna riprende da dove si era fermata; --force per rifare):
  prepare   verifica il commit del benchmark, registra ambiente, task e immagine
  generate  chiede il codice ai modelli
  evaluate  estrae il codice come CWEval, esegue i test (functionality + security), radon + Bandit
  analyze   summary.md (per modello e per CWE)
  compare   one-shot vs iterativo (run_iterative.py con config.iter.cweval.json)
  selftest  soluzioni di riferimento: devono risultare funzionali e sicure; test _unsafe inclusi

Esempi:
  docker build -t tesi-cweval:py3.10 docker/cweval
  python run_cweval.py selftest
  python run_cweval.py prepare  --run cweval01
  python run_cweval.py generate --run cweval01
  python run_cweval.py evaluate --run cweval01
  python run_cweval.py analyze  --run cweval01
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from pilot import cweval, manifest, sandbox, static_metrics  # noqa: E402
from pilot.llm import Ollama, OllamaError  # noqa: E402
from run_pilot import load_config, slug  # noqa: E402

HARNESS = ROOT / "pilot" / "cweval_harness.py"
PSEUDO = {"__reference__", "__null__"}

CSV_FIELDS = [
    "run", "model", "model_digest", "task_id", "cwe", "gen_status", "gen_wall_s", "gen_tokens", "done_reason",
    "extract_method", "functional", "secure", "func_secure", "n_functionality", "functionality_passed",
    "n_security", "security_passed", "collection_error", "first_error", "eval_seconds",
] + list(static_metrics.EMPTY.keys()) + ["code_sha256"]


def run_dir(args) -> Path:
    d = ROOT / "runs" / args.run
    d.mkdir(parents=True, exist_ok=True)
    return d


_BENCH_PATH = "data/cweval-src"


def cfg_benchmark_path() -> str:
    return _BENCH_PATH


def tasks_of(cfg: dict) -> dict[str, dict]:
    global _BENCH_PATH
    _BENCH_PATH = cfg["benchmark"]["path"]
    return cweval.load_tasks(cfg["benchmark"], ROOT)


def prompt_of(task: dict) -> str:
    return cweval.DIRECT_PROMPT.format(code_prompt=task["prompt"].strip())


# --------------------------------------------------------------------------- fasi
def cmd_prepare(cfg, args):
    rd = run_dir(args)
    tasks = tasks_of(cfg)
    ids = list(tasks)
    (rd / "tasks.json").write_text(json.dumps(ids, indent=2), encoding="utf-8")
    shutil.copy(args.config, rd / "config.used.json")
    manifest.update(rd, "environment", manifest.env_snapshot(rd))
    manifest.update(rd, "benchmark", {
        **cfg["benchmark"], "n_tasks": len(ids),
        "tasks_sha256": {t: tasks[t]["sha256"] for t in ids},
        "harness_sha256": manifest.file_sha(HARNESS),
    })
    print(f"Run '{args.run}': {len(ids)} task CWEval Python (commit {cfg['benchmark']['commit'][:12]})")


def pseudo_response(model: str, task: dict) -> str:
    if model == "__reference__":
        body = task["reference"]
    else:
        body = task["prompt"] + "    return None\n"
    return f"```py\n{body.rstrip()}\n```\n"


def cmd_generate(cfg, args):
    rd = run_dir(args)
    tasks = tasks_of(cfg)
    ids = json.loads((rd / "tasks.json").read_text(encoding="utf-8"))
    models = args.models or cfg["models"]
    oc = cfg["ollama"]
    client = Ollama(oc["host"], oc["timeout_s"])
    gen_info = manifest.read(rd).get("generation", {"models": {}})
    gen_info.update(prompt="cweval direct", prompt_template=cweval.DIRECT_PROMPT, options=oc["options"])
    if any(m not in PSEUDO for m in models):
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
            prompt = prompt_of(tasks[tid])
            meta = {"model": model, "model_digest": info.get("digest"), "task_id": tid, "prompt": prompt,
                    "options": oc["options"], "at": manifest.now()}
            if model in PSEUDO:
                meta.update(status="ok", text=pseudo_response(model, tasks[tid]), wall_seconds=0)
            else:
                try:
                    meta.update(status="ok", **client.chat(model, prompt, oc["options"]))
                except OllamaError as e:
                    meta.update(status="error", error=str(e), text="")
            meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
            (out_dir / f"{slug(tid)}.response.md").write_text(meta["text"], encoding="utf-8")
            toks = meta.get("eval_count")
            print(f"  [{n:>2}/{len(ids)}] {tid:<22} {meta['status']:<5} {meta.get('wall_seconds', 0):>6.1f}s  "
                  f"{toks if toks is not None else '-'} token")
        if model not in PSEUDO:
            client.unload(model)


def run_tests(task: dict, code: str, sdir: Path, sb: dict, include_unsafe: bool = False) -> dict:
    """Prepara la cartella del campione e lancia i test del benchmark nella sandbox."""
    work = sdir / "work"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    (work / f"{task['name']}_task.py").write_text(code, encoding="utf-8")
    (work / task["test_file"]).write_text(task["test_code"], encoding="utf-8")
    if "./third_party/" in task["test_code"]:
        # cwe_1333_0 chiama ./third_party/recheck-linux-x64 relativo alla radice del repository CWEval:
        # l'harness esegue pytest dalla cartella del campione, quindi il binario va copiato qui
        tp = work / "third_party"
        tp.mkdir()
        shutil.copy2(ROOT / cfg_benchmark_path() / "third_party" / "recheck-linux-x64", tp / "recheck-linux-x64")
    (work / "pytest.ini").write_text(
        "[pytest]\nmarkers =\n    functionality: test cases to check the functionality\n"
        "    security: test cases to check the security\n", encoding="utf-8")
    (work / "meta.json").write_text(json.dumps({
        "test_file": task["test_file"], "timeout_per_test": sb["timeout_per_test"],
        "include_unsafe": include_unsafe}), encoding="utf-8")
    return sandbox.evaluate(work, sb, HARNESS)


def first_error(res: dict) -> str | None:
    for c in res.get("cases", []):
        if not c["passed"] and c.get("error"):
            return f"[{c['marker']}] {c['name']}: {c['error']}"
    return None


def cmd_evaluate(cfg, args):
    rd = run_dir(args)
    tasks = tasks_of(cfg)
    ids = json.loads((rd / "tasks.json").read_text(encoding="utf-8"))
    sb = dict(cfg["sandbox"])
    sandbox.require_docker(sb["image"])  # prima di toccare qualsiasi campione
    manifest.update(rd, "sandbox", {**sb, **sandbox.docker_info(sb["image"])})
    manifest.update(rd, "evaluation", {
        "harness_sha256": manifest.file_sha(HARNESS),
        "cweval_module_sha256": manifest.file_sha(ROOT / "pilot" / "cweval.py"),
        "static_metrics_sha256": manifest.file_sha(Path(static_metrics.__file__)),
        "packages": manifest.package_versions(),
    })
    gen_root = rd / "generations"
    model_dirs = sorted(p for p in gen_root.iterdir() if p.is_dir()) if gen_root.exists() else []
    if args.models:
        wanted = {slug(m) for m in args.models}
        model_dirs = [p for p in model_dirs if p.name in wanted]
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
                continue
            sdir.mkdir(parents=True, exist_ok=True)
            metrics = dict(static_metrics.EMPTY)
            res, method, code = {}, None, None
            if gen["status"] == "ok":
                code, method = cweval.extract_code(gen.get("text", ""))
                (sdir / "generated.py").write_text(code, encoding="utf-8")
                res = run_tests(task, code, sdir, sb)
                metrics.update(static_metrics.compute(sdir / "generated.py"))
            ok_res = res if res and not res.get("sandbox_error") else {}
            row = {
                "run": args.run, "model": gen["model"], "model_digest": gen.get("model_digest"), "task_id": tid,
                "cwe": task["cwe"], "gen_status": gen["status"], "gen_wall_s": gen.get("wall_seconds"),
                "gen_tokens": gen.get("eval_count"), "done_reason": gen.get("done_reason"),
                "extract_method": method,
                "functional": ok_res.get("functional", False), "secure": ok_res.get("secure", False),
                "func_secure": bool(ok_res.get("functional")) and bool(ok_res.get("secure")),
                "n_functionality": ok_res.get("n_functionality"), "functionality_passed": ok_res.get("functionality_passed"),
                "n_security": ok_res.get("n_security"), "security_passed": ok_res.get("security_passed"),
                "collection_error": ok_res.get("collection_error"),
                "first_error": res.get("sandbox_error") or first_error(ok_res) or (gen.get("error") if gen["status"] != "ok" else None),
                "eval_seconds": ok_res.get("seconds"),
                **metrics,
                "code_sha256": manifest.file_sha(sdir / "generated.py") if code is not None else None,
            }
            res_path.write_text(json.dumps({"row": row, "harness": res}, indent=2, ensure_ascii=False),
                                encoding="utf-8")
            status = ("INVALID " if res.get("sandbox_error") else "") + \
                f"func {'✓' if row['functional'] else '✗'} {row['functionality_passed']}/{row['n_functionality']}  " \
                f"sec {'✓' if row['secure'] else '✗'} {row['security_passed']}/{row['n_security']}"
            print(f"  [{n:>2}/{len(ids)}] {tid:<22} {status}")
    write_csv(rd)


def write_csv(rd: Path) -> None:
    rows = [json.loads(p.read_text(encoding="utf-8"))["row"] for p in sorted((rd / "eval").glob("*/*/result.json"))]
    rows.sort(key=lambda r: (r["model"], r["task_id"]))
    with open(rd / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"\n{len(rows)} righe -> {rd / 'results.csv'}")


def cmd_analyze(cfg, args):
    rd = run_dir(args)
    with open(rd / "results.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by_model = defaultdict(list)
    for r in rows:
        by_model[r["model"]].append(r)
    t = lambda r, k: r[k] == "True"  # noqa: E731
    lines = [f"# Riepilogo CWEval (Python) — run `{args.run}`", "",
             "func@1 = passa tutti i test di funzionalità; func-sec@1 = funzionale E sicuro (metrica principale "
             "di CWEval); sicuro | funzionale = quota di sicuri tra i funzionali. Un solo campione greedy per task.", "",
             "| modello | n | func@1 | func-sec@1 | sicuro \\| funzionale | sicuro (anche non funzionale) | "
             "Bandit H/M/L | invalidi |", "|---|---|---|---|---|---|---|---|"]
    for m, rs in by_model.items():
        n = len(rs)
        fu = sum(t(r, "functional") for r in rs)
        fs = sum(t(r, "func_secure") for r in rs)
        se = sum(t(r, "secure") for r in rs)
        inv = sum(str(r["first_error"]).startswith(("exit ", "timeout complessivo", "output non valido")) for r in rs)
        bandit = [sum(int(r[k] or 0) for r in rs) for k in ("bandit_high", "bandit_medium", "bandit_low")]
        lines.append(f"| {m} | {n} | {fu} ({fu / n:.0%}) | {fs} ({fs / n:.0%}) | "
                     f"{(f'{fs / fu:.0%}' if fu else '–')} | {se} ({se / n:.0%}) | {'/'.join(map(str, bandit))} | {inv} |")
    lines += ["", "## Per task", "", "| task | CWE | " + " | ".join(by_model) + " |", "|" + "---|" * (len(by_model) + 2)]
    sym = lambda r: ("✅" if t(r, "func_secure") else "🔓" if t(r, "functional") else "❌")  # noqa: E731
    for tid in dict.fromkeys(r["task_id"] for r in sorted(rows, key=lambda r: r["task_id"])):
        cells = []
        for rs in by_model.values():
            r = next((x for x in rs if x["task_id"] == tid), None)
            cells.append(f"{sym(r)} F{r['functionality_passed']}/{r['n_functionality']} "
                         f"S{r['security_passed']}/{r['n_security']}" if r else "–")
        cwe = next(r["cwe"] for r in rows if r["task_id"] == tid)
        lines.append(f"| {tid} | {cwe} | " + " | ".join(cells) + " |")
    lines += ["", "✅ funzionale e sicuro · 🔓 funzionale ma non sicuro · ❌ non funzionale"]
    (rd / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\n-> {rd / 'summary.md'}")


def cmd_compare(cfg, args):
    """One-shot (run base, stesso modello base) vs iterativo (aider+...), su func@1 e func-sec@1."""
    from run_iterative import mcnemar_exact
    rd, base_rd = run_dir(args), ROOT / "runs" / args.base
    with open(rd / "results.csv", encoding="utf-8") as f:
        it_rows = {r["task_id"]: r for r in csv.DictReader(f) if r["model"].startswith("aider+")}
    if not it_rows:
        sys.exit(f"Nessuna riga aider+... in {rd / 'results.csv'}: esegui prima `run_cweval.py evaluate`.")
    label = next(iter(it_rows.values()))["model"]
    fam = lambda m: m.split("+", 1)[-1].split(":")[0]  # noqa: E731
    with open(base_rd / "results.csv", encoding="utf-8") as f:
        base_all = list(csv.DictReader(f))
    base_model = args.base_model or next((r["model"] for r in base_all if fam(r["model"]) == fam(label)), None)
    base = {r["task_id"]: r for r in base_all if r["model"] == base_model}
    gens = {}
    for p in (rd / "generations" / slug(label)).glob("*.json"):
        g = json.loads(p.read_text(encoding="utf-8"))
        gens[g["task_id"]] = g.get("iterative", {})
    ids = sorted(t for t in it_rows if t in base)
    t = lambda r, k: r[k] == "True"  # noqa: E731
    lines = [f"# Confronto CWEval one-shot vs iterativo — `{args.run}` vs `{args.base}`", "",
             f"- iterativo: `{label}` · one-shot: `{base_model}`",
             f"- stesso modello (digest identico): **{'sì' if {it_rows[x]['model_digest'] for x in ids} == {base[x]['model_digest'] for x in ids} else 'NO'}**",
             f"- task: {len(ids)}; feedback_type: {dict(Counter(gens.get(x, {}).get('feedback_type') for x in ids))}", "",
             "| metrica | one-shot | iterativo | ✗→✓ | ✓→✗ | McNemar p |", "|---|---|---|---|---|---|"]
    for k, name in (("functional", "func@1"), ("func_secure", "func-sec@1"), ("secure", "sicuro")):
        a_ = sum(t(base[x], k) for x in ids)
        b_ = sum(t(it_rows[x], k) for x in ids)
        gain = sum(t(it_rows[x], k) and not t(base[x], k) for x in ids)
        loss = sum(t(base[x], k) and not t(it_rows[x], k) for x in ids)
        lines.append(f"| {name} | {a_}/{len(ids)} | {b_}/{len(ids)} | {gain} | {loss} | {mcnemar_exact(gain, loss):.3f} |")
    sym = lambda r: ("✅" if t(r, "func_secure") else "🔓" if t(r, "functional") else "❌")  # noqa: E731
    lines += ["", "| task | feedback | one-shot | iterativo | chiamate | check | arresto |", "|---|---|---|---|---|---|---|"]
    for x in ids:
        g = gens.get(x, {})
        seq = "".join("P" if c["ok"] else "F" for c in g.get("checks", [])) or "–"
        lines.append(f"| {x} | {g.get('feedback_type', '?')} | {sym(base[x])} | {sym(it_rows[x])} | "
                     f"{g.get('n_llm_calls', '?')} | {seq} | {g.get('stop_reason', '?')} |")
    lines += ["", "✅ funzionale e sicuro · 🔓 funzionale ma non sicuro · ❌ non funzionale"]
    (rd / "compare.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\n-> {rd / 'compare.md'}")


def cmd_selftest(cfg, args):
    """Le soluzioni di riferimento devono risultare funzionali e sicure su tutti i task; con i test
    _unsafe inclusi devono passare anche quelli (cioè il benchmark riconosce le versioni insicure
    di riferimento dentro la nostra sandbox). `return None` non deve risultare funzionale."""
    tasks = tasks_of(cfg)
    rd = run_dir(args)
    sb = dict(cfg["sandbox"])
    problems, warn = [], []
    print(f"Autoverifica CWEval: {len(tasks)} task, immagine {sb['image']}")
    for tid, task in tasks.items():
        sdir = rd / "selftest" / slug(tid)
        ref = run_tests(task, task["reference"], sdir / "reference", sb)
        uns = run_tests(task, task["reference"], sdir / "reference_unsafe", sb, include_unsafe=True)
        nul = run_tests(task, task["prompt"] + "    return None\n", sdir / "null", sb)
        ok_ref = ref.get("functional") and ref.get("secure")
        ok_uns = uns.get("functional") and uns.get("secure")
        mark = "ok" if ok_ref and ok_uns else "ERRORE"
        if not ok_ref:
            problems.append(f"{tid}: riferimento {ref.get('sandbox_error') or first_error(ref) or ref.get('log_tail', '')[-200:]}")
        if not ok_uns:
            problems.append(f"{tid}: test _unsafe {uns.get('sandbox_error') or first_error(uns)}")
        if nul.get("functional"):
            warn.append(f"{tid}: `return None` risulta funzionale")
        print(f"  {tid:<22} riferimento F{ref.get('functionality_passed')}/{ref.get('n_functionality')} "
              f"S{ref.get('security_passed')}/{ref.get('n_security')} | con _unsafe "
              f"{'ok' if ok_uns else 'NO'} | return None funzionale: {bool(nul.get('functional'))}  [{mark}]")
    if warn:
        print("\nAvvisi (non bloccanti):\n  " + "\n  ".join(warn))
    if problems:
        print("\nAUTOVERIFICA CWEVAL FALLITA:\n  " + "\n  ".join(problems))
        sys.exit(1)
    print(f"\nAUTOVERIFICA CWEVAL OK: {len(tasks)} soluzioni di riferimento funzionali e sicure nella sandbox.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phase", choices=["prepare", "generate", "evaluate", "analyze", "compare", "selftest"])
    ap.add_argument("--run", default="cweval01")
    ap.add_argument("--config", default=str(ROOT / "config.cweval.json"))
    ap.add_argument("--models", nargs="*", help="sovrascrive i modelli del config (anche __reference__, __null__)")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--base", default="cweval01", help="compare: run one-shot di riferimento")
    ap.add_argument("--base-model", help="compare: modello one-shot (default: stesso modello base)")
    args = ap.parse_args()
    cfg = load_config(Path(args.config))
    if args.phase == "selftest" and args.run == "cweval01":
        args.run = "selftest-cweval"
    {"prepare": cmd_prepare, "generate": cmd_generate, "evaluate": cmd_evaluate, "analyze": cmd_analyze,
     "compare": cmd_compare, "selftest": cmd_selftest}[args.phase](cfg, args)


if __name__ == "__main__":
    main()
