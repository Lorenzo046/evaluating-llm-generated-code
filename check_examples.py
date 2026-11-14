#!/usr/bin/env python
"""Feedback della configurazione iterativa: SOLO gli esempi della docstring del requisito.

Mai i test HumanEval+ né la soluzione canonica: lo spec contiene solo ciò che si ricava dal prompt
(pilot/examples.py). Il codice candidato gira nella stessa sandbox Docker della valutazione.

  python check_examples.py check solution.py                     # usato da Aider come --test-cmd
                                                                 # (spec in $CHECK_EXAMPLES_SPEC)
  python check_examples.py census --config config.main.json     # conteggio dei formati degli esempi

`check` stampa un rapporto in inglese (la lingua del prompt) ed esce con 0 se tutti gli esempi
passano, 1 altrimenti. Per i task senza esempi eseguibili (feedback_type = solo_sintassi) controlla
solo che il file si importi e definisca la funzione. Ogni invocazione è un round: candidato,
esito e rapporto finiscono in <cartella dello spec>/checks/NN/ e una riga in checks.jsonl.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from pilot import dataset, examples, manifest, sandbox  # noqa: E402

EX_HARNESS = ROOT / "pilot" / "examples_harness.py"


def build_spec(task: dict, sb: dict, per_example_timeout_s: float = 5.0) -> dict:
    """Spec di un task: entry point + esempi della docstring. Niente test, niente soluzione canonica."""
    ex = examples.extract(task["prompt"], task["entry_point"])
    return {"task_id": task["task_id"], "entry_point": task["entry_point"],
            "feedback_type": ex["feedback_type"], "category": ex["category"],
            "examples": ex["examples"], "per_example_timeout_s": per_example_timeout_s,
            "sandbox": {**sb, "task_timeout_s": 120}}


def run_examples(spec: dict, code: str, work: Path) -> dict:
    work.mkdir(parents=True, exist_ok=True)
    (work / "spec.json").write_text(json.dumps({k: spec[k] for k in (
        "entry_point", "examples", "per_example_timeout_s")}, ensure_ascii=False), encoding="utf-8")
    (work / "candidate.py").write_text(code, encoding="utf-8")
    return sandbox.evaluate(work, spec["sandbox"], EX_HARNESS)


def report(spec: dict, res: dict, fname: str) -> tuple[bool, str]:
    ep = spec["entry_point"]
    if res.get("sandbox_error"):
        # problema dell'infrastruttura, non del codice: non va mostrato al modello come errore suo
        return True, f"[check_examples] sandbox error, no feedback given: {res['sandbox_error']}"
    if res["load_error"]:
        return False, f"Running {fname} failed before any example could be checked:\n{res['load_error']}"
    if res["n"] == 0:
        return True, f"{fname} imports correctly and defines `{ep}`."
    fails = [r for r in res["results"] if r["status"] != "pass"]
    head = f"Checked the examples in the docstring of `{ep}`: {res['passed']} of {res['n']} passed."
    if not fails:
        return True, head
    lines = [head, ""]
    for r in fails:
        what = {"fail": "Got", "error": "Raised", "timeout": "Timeout"}[r["status"]]
        lines += [f"Example {r['i']} failed: {r['line']}", "Expected:", f"    {r['expected']}",
                  f"{what}:", f"    {r['got']}", ""]
    return False, "\n".join(lines).rstrip()


def cmd_check(args) -> int:
    if not args.spec:
        sys.exit("[check_examples] spec mancante: usa --spec o la variabile CHECK_EXAMPLES_SPEC")
    spec_path = Path(args.spec).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    code = Path(args.file).read_text(encoding="utf-8")
    checks = spec_path.parent / "checks"
    n = len(list(checks.glob("[0-9][0-9]"))) if checks.exists() else 0
    work = checks / f"{n:02d}"
    t0 = time.time()
    res = run_examples(spec, code, work)
    ok, text = report(spec, res, Path(args.file).name)
    (work / "report.txt").write_text(text + "\n", encoding="utf-8")
    entry = {"round": n, "at": manifest.now(), "ok": ok, "feedback_type": spec["feedback_type"],
             "n": res.get("n"), "passed": res.get("passed"), "load_error": res.get("load_error"),
             "sandbox_error": res.get("sandbox_error"), "seconds": round(time.time() - t0, 3),
             "code_sha256": manifest.file_sha(work / "candidate.py"),
             "statuses": [r["status"] for r in res.get("results", [])]}
    with open(spec_path.parent / "checks.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(text)
    return 0 if ok else 1


def cmd_census(args) -> int:
    """Conta i formati degli esempi nei task del dataset (esclusi quelli del config)."""
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    tasks = dataset.load(dataset.download(cfg["dataset"], ROOT / "data"))
    excl = set(cfg["dataset"].get("exclude", []))
    ids = sorted((t for t in tasks if t not in excl), key=lambda t: int(t.split("/")[1]))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for tid in ids:
        spec = build_spec(tasks[tid], cfg["sandbox"])
        row = {"task_id": tid, "category": spec["category"], "feedback_type": spec["feedback_type"],
               "n_examples": len(spec["examples"]),
               "n_doctest": sum(e["kind"] == "doctest" for e in spec["examples"]),
               "n_prosa": sum(e["kind"] == "prosa" for e in spec["examples"]),
               "unparsed_lines": " | ".join(examples.extract(tasks[tid]["prompt"],
                                                             tasks[tid]["entry_point"])["unparsed_lines"])}
        if args.canonical and spec["examples"]:
            # Solo per il censimento: misura quanti esempi della docstring sono contraddetti dalla
            # soluzione di riferimento. Non entra mai nel feedback dato al modello.
            res = run_examples(spec, tasks[tid]["prompt"] + tasks[tid]["canonical_solution"],
                               Path(args.scratch) / tid.replace("/", "_"))
            if res.get("sandbox_error") or res.get("load_error"):
                row["canonical_passed"] = f"errore: {res.get('sandbox_error') or res.get('load_error')}"
            else:
                row["canonical_passed"] = res["passed"]
                row["canonical_failed_lines"] = " | ".join(
                    r["line"] for r in res["results"] if r["status"] != "pass")
        rows.append(row)
        print(f"{tid:<14} {row['category']:<14} {row['n_examples']:>2} esempi"
              + (f"  canonica {row.get('canonical_passed')}/{row['n_examples']}" if "canonical_passed" in row else ""))
    fields = ["task_id", "category", "feedback_type", "n_examples", "n_doctest", "n_prosa",
              "canonical_passed", "canonical_failed_lines", "unparsed_lines"]
    with open(out_dir / "esempi_docstring.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    cat = Counter(r["category"] for r in rows)
    fb = Counter(r["feedback_type"] for r in rows)
    print(f"\n{len(rows)} task — categorie: {dict(cat)} — feedback_type: {dict(fb)}")
    print(f"-> {out_dir / 'esempi_docstring.csv'}")
    if args.scratch and Path(args.scratch).exists():
        shutil.rmtree(args.scratch, ignore_errors=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="esegue gli esempi della docstring su un file (round di feedback)")
    # Il percorso dello spec arriva di norma dall'ambiente: così il comando di test che Aider mostra
    # al modello non contiene l'identificativo del task (es. "HumanEval_12").
    c.add_argument("--spec", default=os.environ.get("CHECK_EXAMPLES_SPEC"))
    c.add_argument("file")
    s = sub.add_parser("census", help="conta i formati degli esempi nei task del dataset")
    s.add_argument("--config", default=str(ROOT / "config.main.json"))
    s.add_argument("--out-dir", default=str(ROOT / "docs"))
    s.add_argument("--canonical", action="store_true",
                   help="verifica anche quanti esempi sono contraddetti dalla soluzione di riferimento (serve Docker)")
    s.add_argument("--scratch", default=str(ROOT / "runs" / "_census_tmp"))
    args = ap.parse_args()
    return cmd_check(args) if args.cmd == "check" else cmd_census(args)


if __name__ == "__main__":
    sys.exit(main())
