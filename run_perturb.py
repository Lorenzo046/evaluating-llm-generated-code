#!/usr/bin/env python
"""Perturbazione dei requisiti (RQ4): stessi task, stessi modelli e parametri di main01, requisito modificato.

Selezione: 30 task di main01, con seme fisso, stratificati per difficoltà = complessità ciclomatica della
soluzione di riferimento (proprietà intrinseca del problema, indipendente dagli esiti dei modelli):
bassa CC = 1, media CC 2-3, alta CC >= 4; 10 task per strato. Sono ammessi solo i task con esempi
eseguibili nella docstring e per cui entrambe le varianti si costruiscono e si verificano (pilot/perturb.py).

Varianti (una run ciascuna, stessa pipeline di run_pilot.py):
  perturb01-senza_esempi   docstring senza esempi
  perturb01-nome_neutro    funzione rinominata `func`
L'originale non si rigenera: il confronto appaiato usa i risultati di main01 sugli stessi (modello, task),
ottenuti con gli stessi modelli (digest controllati), parametri e seed.

  python run_perturb.py prepare   # selezione + varianti (runs/perturb01/selezione.json, varianti.md)
  python run_perturb.py all       # prepare + generate + evaluate + compare (per la notte)
  python run_perturb.py compare   # McNemar per variante e modello -> runs/perturb01/compare.md
"""
from __future__ import annotations

import argparse
import csv
import difflib
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import run_pilot  # noqa: E402
from features import canonical_features  # noqa: E402
from pilot import dataset, examples, manifest, perturb, sandbox  # noqa: E402
from pilot.llm import Ollama, OllamaError  # noqa: E402
from run_iterative import mcnemar_exact  # noqa: E402

BASE_RUN = "main01"
SEED = 2026
N_PER_STRATUM = 10
STRATA = [("bassa", 1, 1), ("media", 2, 3), ("alta", 4, 99)]


def stratum(cc: int) -> str:
    return next(name for name, lo, hi in STRATA if lo <= cc <= hi)


def out_dir(prefix: str) -> Path:
    d = ROOT / "runs" / prefix
    d.mkdir(parents=True, exist_ok=True)
    return d


def variant_run(prefix: str, variant: str) -> str:
    return f"{prefix}-{variant}"


def select(tasks: dict, ids: list[str]) -> tuple[list[dict], dict]:
    pool, excluded = [], Counter()
    for tid in ids:
        t = tasks[tid]
        if examples.extract(t["prompt"], t["entry_point"])["feedback_type"] != "doctest":
            excluded["nessun esempio eseguibile"] += 1
            continue
        try:
            for fn in perturb.VARIANTS.values():
                fn(t)
        except perturb.PerturbationError as e:
            excluded[f"variante non costruibile: {e}"] += 1
            continue
        cc = canonical_features(t)["canonica_cc"]
        pool.append({"task_id": tid, "canonica_cc": cc, "strato": stratum(cc)})
    rng = random.Random(SEED)
    chosen = []
    for name, _, _ in STRATA:
        group = [p for p in pool if p["strato"] == name]
        chosen += sorted(rng.sample(group, min(N_PER_STRATUM, len(group))),
                         key=lambda p: int(p["task_id"].split("/")[1]))
    info = {"criterio": "complessità ciclomatica (radon) della soluzione di riferimento: "
                        + ", ".join(f"{n} {lo}-{hi if hi < 99 else '…'}" for n, lo, hi in STRATA),
            "seme": SEED, "per_strato": N_PER_STRATUM, "base": BASE_RUN,
            "pool_per_strato": dict(Counter(p["strato"] for p in pool)), "esclusi": dict(excluded)}
    return chosen, info


def perturbed_tasks(tasks: dict, ids: list[str], variant: str) -> dict:
    out = dict(tasks)
    for tid in ids:
        out[tid] = perturb.VARIANTS[variant](tasks[tid])
    return out


def patch_tasks(tasks: dict, ids: list[str]) -> None:
    """run_pilot.generate/evaluate leggono i task con get_tasks: qui restituiscono quelli perturbati."""
    run_pilot.get_tasks = lambda cfg, rd: (tasks, ids)


def cmd_prepare(cfg, args):
    od = out_dir(args.prefix)
    sel_path = od / "selezione.json"
    tasks = dataset.load(dataset.download(cfg["dataset"], ROOT / "data"))
    base_ids = json.loads((ROOT / "runs" / BASE_RUN / "tasks.json").read_text(encoding="utf-8"))
    if sel_path.exists():
        sel = json.loads(sel_path.read_text(encoding="utf-8"))
        chosen = sel["task"]
    else:
        chosen, info = select(tasks, base_ids)
        sel = {**info, "task": chosen}
        sel_path.write_text(json.dumps(sel, indent=2, ensure_ascii=False), encoding="utf-8")
    ids = [c["task_id"] for c in chosen]
    md = [f"# Varianti perturbate — {len(ids)} task", "", f"Criterio: {sel['criterio']}; seme {sel['seme']}.",
          f"Task per strato: {dict(Counter(c['strato'] for c in chosen))}; pool: {sel['pool_per_strato']}; "
          f"esclusi: {sel['esclusi']}.", ""]
    for variant in perturb.VARIANTS:
        vt = perturbed_tasks(tasks, ids, variant)
        args.run = variant_run(args.prefix, variant)
        rd = run_pilot.run_dir(args)
        (rd / "tasks.json").write_text(json.dumps(ids, indent=2), encoding="utf-8")
        (rd / "variant_tasks.json").write_text(json.dumps(
            {t: {k: vt[t][k] for k in ("prompt", "entry_point", "canonical_solution")} for t in ids},
            indent=2, ensure_ascii=False), encoding="utf-8")
        patch_tasks(vt, ids)
        run_pilot.cmd_prepare(cfg, args)
        manifest.update(rd, "perturbation", {"variant": variant, "base_run": BASE_RUN, "selection": sel,
                                             "perturb_sha256": manifest.file_sha(ROOT / "pilot" / "perturb.py")})
        md += [f"## {variant}", ""]
        for c in chosen[:3]:
            tid = c["task_id"]
            md += [f"### {tid} (CC {c['canonica_cc']}, {c['strato']})", "```diff",
                   *difflib.unified_diff(tasks[tid]["prompt"].splitlines(), vt[tid]["prompt"].splitlines(),
                                         lineterm="", n=1), "```", ""]
    (od / "varianti.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(ids)} task: {dict(Counter(c['strato'] for c in chosen))} -> {sel_path}, {od / 'varianti.md'}")
    return tasks, ids


def preflight(cfg) -> None:
    """Prima di ore di generazione: Ollama, modelli (stessi digest di main01) e Docker devono esserci."""
    client = Ollama(cfg["ollama"]["host"], cfg["ollama"]["timeout_s"])
    base = manifest.read(ROOT / "runs" / BASE_RUN).get("generation", {}).get("models", {})
    try:
        client.version()
        for m in cfg["models"]:
            d = client.model_info(m).get("digest")
            if base.get(m, {}).get("digest") and d != base[m]["digest"]:
                sys.exit(f"{m}: digest {d[:12]} diverso da main01 ({base[m]['digest'][:12]}): confronto non appaiato.")
    except OllamaError as e:
        sys.exit(f"{e}\nAvvia Ollama e riprova.")
    sandbox.require_docker(cfg["sandbox"]["image"])


def cmd_all(cfg, args):
    preflight(cfg)
    tasks, ids = cmd_prepare(cfg, args)
    for phase in ("generate", "evaluate"):
        for variant in perturb.VARIANTS:
            args.run = variant_run(args.prefix, variant)
            patch_tasks(perturbed_tasks(tasks, ids, variant), ids)
            print(f"\n######## {phase} — {args.run}")
            getattr(run_pilot, f"cmd_{phase}")(cfg, args)
    cmd_compare(cfg, args)


def holm(pvals: list[float]) -> list[float]:
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj, running = [0.0] * len(pvals), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvals) - rank) * pvals[i]))
        adj[i] = running
    return adj


def cmd_compare(cfg, args):
    od = out_dir(args.prefix)
    sel = json.loads((od / "selezione.json").read_text(encoding="utf-8"))
    info = {c["task_id"]: c for c in sel["task"]}
    with open(ROOT / "runs" / BASE_RUN / "results.csv", encoding="utf-8") as f:
        base = {(r["model"], r["task_id"]): r for r in csv.DictReader(f)}
    rows, tests = [], []
    for variant in perturb.VARIANTS:
        path = ROOT / "runs" / variant_run(args.prefix, variant) / "results.csv"
        if not path.exists():
            print(f"[manca] {path}")
            continue
        with open(path, encoding="utf-8") as f:
            var = {(r["model"], r["task_id"]): r for r in csv.DictReader(f)}
        for (m, tid), r in sorted(var.items()):
            b = base[(m, tid)]
            rows.append({"variante": variant, "modello": m, "task_id": tid, "strato": info[tid]["strato"],
                         "canonica_cc": info[tid]["canonica_cc"],
                         "corretto_originale": b["outcome"] == "correct", "corretto_variante": r["outcome"] == "correct",
                         "esito_originale": b["outcome"], "esito_variante": r["outcome"],
                         "digest_uguale": b["model_digest"] == r["model_digest"]})
    if not rows:
        sys.exit("Nessun risultato delle varianti: esegui prima generate ed evaluate.")
    with open(od / "perturbazione.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for variant in perturb.VARIANTS:
        for m in cfg["models"]:
            sub = [r for r in rows if r["variante"] == variant and r["modello"] == m]
            if not sub:
                continue
            b10 = sum(r["corretto_originale"] and not r["corretto_variante"] for r in sub)
            b01 = sum(r["corretto_variante"] and not r["corretto_originale"] for r in sub)
            tests.append({"variante": variant, "modello": m, "n": len(sub),
                          "pass_originale": sum(r["corretto_originale"] for r in sub),
                          "pass_variante": sum(r["corretto_variante"] for r in sub),
                          "persi": b10, "guadagnati": b01, "p": mcnemar_exact(b10, b01)})
    for t, p in zip(tests, holm([t["p"] for t in tests])):
        t["p_holm"] = p
    lines = [f"# Perturbazione dei requisiti — confronto appaiato con `{BASE_RUN}`", "",
             f"{len(sel['task'])} task ({sel['criterio']}; seme {sel['seme']}). McNemar esatto per variante e modello, "
             f"correzione di Holm sui {len(tests)} test. Digest uguali a main01: "
             f"{'sì' if all(r['digest_uguale'] for r in rows) else 'NO'}.", "",
             "| variante | modello | n | pass@1 originale | pass@1 variante | ✓→✗ | ✗→✓ | p | p (Holm) |",
             "|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {t['variante']} | {t['modello']} | {t['n']} | {t['pass_originale']} | {t['pass_variante']} | "
              f"{t['persi']} | {t['guadagnati']} | {t['p']:.3f} | {t['p_holm']:.3f} |" for t in tests]
    lines += ["", "## Per strato di difficoltà (pass@1 originale → variante, somma sui modelli)", "",
              "| variante | strato | originale | variante |", "|---|---|---|---|"]
    for variant in perturb.VARIANTS:
        for name, _, _ in STRATA:
            sub = [r for r in rows if r["variante"] == variant and r["strato"] == name]
            if sub:
                lines.append(f"| {variant} | {name} | {sum(r['corretto_originale'] for r in sub)}/{len(sub)} | "
                             f"{sum(r['corretto_variante'] for r in sub)}/{len(sub)} |")
    (od / "compare.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with open(od / "mcnemar.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(tests[0]))
        w.writeheader()
        w.writerows(tests)
    print("\n".join(lines))
    print(f"\n-> {od / 'compare.md'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phase", choices=["prepare", "all", "compare"])
    ap.add_argument("--prefix", default="perturb01")
    ap.add_argument("--config", default=str(ROOT / "config.main.json"))
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    # attributi attesi da run_pilot
    args.models, args.unsafe_local = None, False
    cfg = run_pilot.load_config(Path(args.config))
    {"prepare": cmd_prepare, "all": cmd_all, "compare": cmd_compare}[args.phase](cfg, args)


if __name__ == "__main__":
    main()
