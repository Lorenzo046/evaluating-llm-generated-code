#!/usr/bin/env python
"""Annotazione dei fallimenti (RQ3): foglio per l'annotatore umano, annotatore LLM, accordo.

Comandi (tutti lavorano su runs/<run>/annotation/):
  foglio   crea annotazione.xlsx: un fallimento per riga, menu a tendina per le etichette,
           e la colonna che indica il campione da far annotare anche all'LLM
  llm      fa annotare il campione a un LLM via Ollama, con il codebook come istruzioni
  kappa    confronta etichette umane e dell'LLM sul campione (kappa di Cohen) -> kappa.md
  stato    quante righe sono annotate e distribuzione delle etichette

Esempi:
  python annotate.py foglio --run main01
  python annotate.py llm --run main01 --model gemma3:12b
  python annotate.py kappa --run main01
  python annotate.py stato --run main01
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from pilot import dataset, manifest
from pilot.llm import Ollama, OllamaError

ROOT = Path(__file__).resolve().parent
CODEBOOK = ROOT / "docs" / "codebook.md"

# Devono coincidere con la tabella della sezione 2 del codebook (controllato all'avvio).
LABELS = ["INC", "SIN", "ALL", "ATT", "TIP", "DEP", "FRA", "ESE", "NRI", "LIM", "BAN", "EFF", "CIC", "ALT"]
AMBIGUITY = ["sì", "no", "incerto"]

SAMPLE_SHARE = 0.10   # quota del campione per l'annotatore LLM (concordata con il relatore)
SAMPLE_SEED = 2026    # seme fisso: il campione è sempre lo stesso

# Colonne del foglio. Le prime sono informative (non modificarle), le ultime si compilano.
COLUMNS = [
    ("n", 6), ("modello", 30), ("task", 14), ("esito", 9), ("tipo automatico", 22),
    ("test superati", 13), ("troncata", 9), ("primo input fallito", 30), ("atteso", 22),
    ("ottenuto / errore", 34), ("campione LLM", 12),
    ("etichetta principale", 18), ("etichetta secondaria", 18), ("ambiguità requisito", 18), ("nota", 50),
]
EDITABLE = {"etichetta principale", "etichetta secondaria", "ambiguità requisito", "nota"}

LLM_OPTIONS = {"temperature": 0, "top_p": 1, "seed": 42, "num_predict": 400, "num_ctx": 8192}


# --------------------------------------------------------------------------- dati
def ann_dir(run: str) -> Path:
    d = ROOT / "runs" / run / "annotation"
    d.mkdir(parents=True, exist_ok=True)
    return d


def failures(run: str) -> list[dict]:
    """Le righe non 'correct' di results.csv, nello stesso ordine delle schede di failures.md."""
    with open(ROOT / "runs" / run / "results.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["outcome"] != "correct"]
    for i, r in enumerate(rows, 1):
        r["n"] = i
    return rows


def key(r: dict) -> str:
    return f"{r['model']}|{r['task_id']}"


def sample(rows: list[dict]) -> set[str]:
    """Campione stratificato per modello: il 10% dei fallimenti di ciascun modello
    (arrotondato, almeno 1), estratto con seme fisso."""
    by_model = defaultdict(list)
    for r in rows:
        by_model[r["model"]].append(r)
    rng = random.Random(SAMPLE_SEED)
    chosen = set()
    for model in sorted(by_model):
        group = sorted(by_model[model], key=lambda r: r["n"])
        k = max(1, math.floor(SAMPLE_SHARE * len(group) + 0.5))
        chosen |= {key(r) for r in rng.sample(group, k)}
    return chosen


def codebook_rules() -> str:
    """Sezioni 2-4 del codebook: le stesse istruzioni date all'annotatore umano."""
    text = CODEBOOK.read_text(encoding="utf-8")
    start, end = text.index("## 2."), text.index("## 5.")
    return text[start:end].strip()


def check_codebook() -> None:
    codes = re.findall(r"^\| `([A-Z]{3})` \|", CODEBOOK.read_text(encoding="utf-8"), re.MULTILINE)
    if codes != LABELS:
        sys.exit(f"Le etichette del codebook {codes} non coincidono con LABELS {LABELS}: allinea i due elenchi.")


def short(s, n=300) -> str:
    s = "" if s is None else str(s)
    return s if len(s) <= n else s[:n] + "..."


# --------------------------------------------------------------------------- foglio
def cmd_foglio(args) -> None:
    d = ann_dir(args.run)
    out = d / "annotazione.xlsx"
    if out.exists():
        if not args.force:
            sys.exit(f"{out} esiste già e potrebbe contenere le tue annotazioni: non lo sovrascrivo.\n"
                     f"Se vuoi davvero ricrearlo usa --force (la versione attuale viene rinominata, non cancellata).")
        backup = out.with_name(f"annotazione.backup-{manifest.now().replace(':', '')}.xlsx")
        out.rename(backup)
        print(f"Versione precedente salvata come {backup.name}")

    rows = failures(args.run)
    chosen = sample(rows)
    (d / "campione_llm.json").write_text(json.dumps({
        "quota": SAMPLE_SHARE, "seme": SAMPLE_SEED, "n_fallimenti": len(rows),
        "campione": sorted(chosen),
    }, indent=2, ensure_ascii=False), encoding="utf-8")

    wb = Workbook()
    ws = wb.active
    ws.title = "Annotazione"
    ws.append([c for c, _ in COLUMNS])
    for r in rows:
        ws.append([
            r["n"], r["model"], r["task_id"], r["outcome"], r["failure_kind"],
            f"{r['total_passed']}/{r['n_total']}", "sì" if r["done_reason"] == "length" else "",
            short(r["first_fail_input"]), short(r["first_fail_expected"]), short(r["first_fail_got"]),
            "sì" if key(r) in chosen else "", "", "", "", "",
        ])

    # aspetto: intestazione in grassetto, colonne da compilare evidenziate, riquadri bloccati
    edit_fill = PatternFill("solid", fgColor="FFF2CC")
    llm_fill = PatternFill("solid", fgColor="DDEBF7")
    for j, (name, width) in enumerate(COLUMNS, 1):
        col = ws.cell(row=1, column=j).column_letter
        ws.column_dimensions[col].width = width
        ws.cell(row=1, column=j).font = Font(bold=True)
        if name in EDITABLE:
            for i in range(2, len(rows) + 2):
                ws.cell(row=i, column=j).fill = edit_fill
    sample_col = [c for c, _ in COLUMNS].index("campione LLM") + 1
    for i in range(2, len(rows) + 2):
        if ws.cell(row=i, column=sample_col).value:
            ws.cell(row=i, column=sample_col).fill = llm_fill
        for j in range(1, len(COLUMNS) + 1):
            ws.cell(row=i, column=j).alignment = Alignment(vertical="top", wrap_text=j in (8, 9, 10, 15))
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = ws.dimensions

    # menu a tendina
    names = [c for c, _ in COLUMNS]
    last = len(rows) + 1
    for colname, values in (("etichetta principale", LABELS), ("etichetta secondaria", LABELS),
                            ("ambiguità requisito", AMBIGUITY)):
        col = ws.cell(row=1, column=names.index(colname) + 1).column_letter
        dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True,
                            showErrorMessage=True, errorTitle="Valore non valido",
                            error="Scegli un valore dal menu (vedi il foglio Codici).")
        dv.add(f"{col}2:{col}{last}")
        ws.add_data_validation(dv)

    # promemoria delle categorie
    wc = wb.create_sheet("Codici")
    wc.append(["codice", "categoria", "definizione"])
    for line in CODEBOOK.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| `([A-Z]{3})` \| (.+?) \| (.+?) \|", line)
        if m:
            wc.append([m.group(1), m.group(2), m.group(3)])
    for col, w in (("A", 8), ("B", 40), ("C", 110)):
        wc.column_dimensions[col].width = w
    for c in wc[1]:
        c.font = Font(bold=True)
    for row in wc.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=True)

    wb.save(out)
    by_model = Counter(r["model"] for r in rows)
    print(f"{out}\n  {len(rows)} fallimenti da annotare: " + ", ".join(f"{m} {n}" for m, n in sorted(by_model.items())))
    print(f"  campione per l'annotatore LLM: {len(chosen)} righe (colonna 'campione LLM' = sì)")


def read_human(run: str) -> dict[str, dict]:
    path = ann_dir(run) / "annotazione.xlsx"
    if not path.exists():
        sys.exit(f"Manca {path}: prima esegui `python annotate.py foglio --run {run}`.")
    ws = load_workbook(path, read_only=True, data_only=True)["Annotazione"]
    it = ws.iter_rows(values_only=True)
    head = list(next(it))
    out = {}
    for vals in it:
        if not vals or vals[0] is None:
            continue
        r = dict(zip(head, vals))
        out[f"{r['modello']}|{r['task']}"] = r
    return out


# --------------------------------------------------------------------------- LLM
PROMPT = """Sei un annotatore esperto di Python. Devi classificare PERCHÉ una soluzione generata da un modello \
linguistico fallisce, seguendo esattamente il codebook qui sotto.

=== CODEBOOK ===
{rules}
=== FINE CODEBOOK ===

=== CASO DA CLASSIFICARE ===
Esito: {outcome} (test superati: {passed}/{total}){truncated}
Primo input fallito: {inp}
Output atteso: {exp}
Output ottenuto o errore: {got}

Requisito:
```python
{requirement}
```

Codice generato:
```python
{code}
```
=== FINE CASO ===

Rispondi SOLO con un oggetto JSON con queste chiavi:
- "principale": uno tra {labels}
- "secondaria": uno tra {labels}, oppure null
- "ambiguita": uno tra "sì", "no", "incerto"
- "motivazione": una frase in italiano che giustifica la scelta
"""


def build_prompt(r: dict, task: dict, code: str) -> str:
    return PROMPT.format(
        rules=codebook_rules(), outcome=r["outcome"], passed=r["total_passed"], total=r["n_total"],
        truncated=" — risposta troncata dal limite di token" if r["done_reason"] == "length" else "",
        inp=short(r["first_fail_input"], 500), exp=short(r["first_fail_expected"], 500),
        got=short(r["first_fail_got"], 500), requirement=task["prompt"].strip(), code=code.strip(),
        labels=", ".join(f'"{x}"' for x in LABELS),
    )


def parse_answer(text: str) -> tuple[dict | None, str | None]:
    try:
        a = json.loads(text)
    except json.JSONDecodeError as e:
        return None, f"JSON non valido: {e}"
    if a.get("principale") not in LABELS:
        return None, f"etichetta principale non valida: {a.get('principale')!r}"
    if a.get("secondaria") not in LABELS + [None]:
        a["secondaria"] = None
    if a.get("ambiguita") not in AMBIGUITY:
        return None, f"valore di ambiguità non valido: {a.get('ambiguita')!r}"
    return a, None


def cmd_llm(args) -> None:
    run_root = ROOT / "runs" / args.run
    cfg = json.loads((run_root / "config.used.json").read_text(encoding="utf-8"))
    tasks = dataset.load(dataset.download(cfg["dataset"], ROOT / "data"))
    d = ann_dir(args.run)
    chosen = set(json.loads((d / "campione_llm.json").read_text(encoding="utf-8"))["campione"])
    rows = [r for r in failures(args.run) if key(r) in chosen]
    if args.model in {r["model"] for r in failures(args.run)}:
        sys.exit("L'annotatore deve essere un modello diverso da quelli valutati.")

    client = Ollama(cfg["ollama"]["host"], cfg["ollama"]["timeout_s"])
    try:
        info = client.model_info(args.model)
    except OllamaError as e:
        sys.exit(str(e))
    out_path = d / f"llm_{re.sub(r'[^A-Za-z0-9._-]+', '_', args.model)}.jsonl"
    done = set()
    if out_path.exists() and not args.force:
        done = {json.loads(l)["key"] for l in out_path.read_text(encoding="utf-8").splitlines() if l.strip()}
    mode = "a" if done else "w"
    print(f"Annotatore {args.model} (digest {str(info.get('digest'))[:12]}): {len(rows)} casi, {len(done)} già fatti")

    with open(out_path, mode, encoding="utf-8") as f:
        for i, r in enumerate(rows, 1):
            if key(r) in done:
                continue
            code_path = run_root / "eval" / re.sub(r"[^A-Za-z0-9._-]+", "_", r["model"]).strip("_") \
                / r["task_id"].replace("/", "_") / "candidate.py"
            code = code_path.read_text(encoding="utf-8") if code_path.exists() else "(nessun codice estratto)"
            prompt = build_prompt(r, tasks[r["task_id"]], code)
            answer, error, raw = None, None, ""
            for attempt in (1, 2):  # un secondo tentativo se la risposta non rispetta il formato
                res = client.chat(args.model, prompt, LLM_OPTIONS, fmt="json")
                raw = res["text"]
                answer, error = parse_answer(raw)
                if answer:
                    break
            rec = {"key": key(r), "model": r["model"], "task_id": r["task_id"], "annotator": args.model,
                   "annotator_digest": info.get("digest"), "options": LLM_OPTIONS, "attempts": attempt,
                   "answer": answer, "error": error, "raw": raw, "at": manifest.now()}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            label = answer["principale"] if answer else f"ERRORE ({error})"
            print(f"  [{i:>2}/{len(rows)}] {r['task_id']:<14} {r['model'][:28]:<28} -> {label}")
    client.unload(args.model)
    print(f"-> {out_path}")


# --------------------------------------------------------------------------- accordo
def cohen_kappa(pairs: list[tuple[str, str]]) -> tuple[float, float]:
    """Kappa di Cohen: accordo osservato corretto per l'accordo atteso per caso,
    calcolato dalle frequenze con cui ciascun annotatore usa ogni etichetta."""
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[x] * cb[x] for x in set(ca) | set(cb)) / (n * n)
    return (1.0 if pe == 1 else (po - pe) / (1 - pe)), po


def landis_koch(k: float) -> str:
    for lim, name in ((0, "scarso"), (0.20, "lieve"), (0.40, "discreto"), (0.60, "moderato"),
                      (0.80, "sostanziale"), (1.01, "quasi perfetto")):
        if k <= lim:
            return name
    return "quasi perfetto"


def cmd_kappa(args) -> None:
    d = ann_dir(args.run)
    human = read_human(args.run)
    files = sorted(d.glob("llm_*.jsonl"))
    if not files:
        sys.exit("Nessuna annotazione LLM trovata: prima esegui il comando `llm`.")
    llm_path = files[-1] if not args.annotator else d / f"llm_{args.annotator}.jsonl"
    llm = {}
    for line in llm_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            if rec["answer"]:
                llm[rec["key"]] = rec

    lab_pairs, amb_pairs, missing, rows = [], [], [], []
    for k, rec in sorted(llm.items()):
        h = human.get(k, {})
        hl, ha = h.get("etichetta principale"), h.get("ambiguità requisito")
        if not hl:
            missing.append(k)
            continue
        lab_pairs.append((hl, rec["answer"]["principale"]))
        if ha:
            amb_pairs.append((ha, rec["answer"]["ambiguita"]))
        # il separatore "|" della chiave romperebbe le tabelle Markdown
        rows.append((k.replace("|", " · "), hl, rec["answer"]["principale"],
                     str(rec["answer"].get("motivazione", "")).replace("|", "/")))

    lines = [f"# Accordo tra annotatori — run `{args.run}`", "",
             f"Annotatore LLM: `{llm_path.stem[4:]}`. Casi del campione annotati da entrambi: {len(lab_pairs)}."]
    if missing:
        lines.append(f"Casi del campione ancora da annotare a mano: {len(missing)} ({', '.join(missing)}).")
    if lab_pairs:
        k, po = cohen_kappa(lab_pairs)
        lines += ["", "| Misura | Valore |", "|---|---|",
                  f"| Accordo osservato (etichetta principale) | {po:.1%} |",
                  f"| Kappa di Cohen (etichetta principale) | {k:.3f} ({landis_koch(k)}) |"]
        if amb_pairs:
            ka, pa = cohen_kappa(amb_pairs)
            lines += [f"| Accordo osservato (ambiguità) | {pa:.1%} |",
                      f"| Kappa di Cohen (ambiguità) | {ka:.3f} ({landis_koch(ka)}) |"]
        used = sorted({x for p in lab_pairs for x in p}, key=LABELS.index)
        lines += ["", "## Matrice di confusione (righe: umano, colonne: LLM)", "",
                  "| umano \\ LLM | " + " | ".join(used) + " |", "|" + "---|" * (len(used) + 1)]
        cm = Counter(lab_pairs)
        for a in used:
            lines.append(f"| {a} | " + " | ".join(str(cm[(a, b)] or "") for b in used) + " |")
        lines += ["", "## Casi in disaccordo", "", "| caso | umano | LLM | motivazione dell'LLM |", "|---|---|---|---|"]
        lines += [f"| {k_} | {h_} | {l_} | {m_} |" for k_, h_, l_, m_ in rows if h_ != l_]
    (d / "kappa.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\n-> {d / 'kappa.md'}")


def cmd_stato(args) -> None:
    human = read_human(args.run)
    done = [r for r in human.values() if r.get("etichetta principale")]
    print(f"Annotate {len(done)} righe su {len(human)}.")
    by_model = defaultdict(Counter)
    for r in done:
        by_model[r["modello"]][r["etichetta principale"]] += 1
    if done:
        models = sorted(by_model)
        print("\n| etichetta | " + " | ".join(models) + " | totale |")
        print("|" + "---|" * (len(models) + 2))
        for lab in LABELS:
            vals = [by_model[m][lab] for m in models]
            if sum(vals):
                print(f"| {lab} | " + " | ".join(map(str, vals)) + f" | {sum(vals)} |")


def main() -> None:
    check_codebook()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("comando", choices=["foglio", "llm", "kappa", "stato"])
    ap.add_argument("--run", required=True, help="nome della run (cartella in runs/)")
    ap.add_argument("--model", default="gemma3:12b", help="modello Ollama usato come annotatore (comando llm)")
    ap.add_argument("--annotator", help="file llm_<nome>.jsonl da usare per il kappa (default: l'ultimo)")
    ap.add_argument("--force", action="store_true", help="ricrea il foglio / rifà le annotazioni LLM")
    args = ap.parse_args()
    {"foglio": cmd_foglio, "llm": cmd_llm, "kappa": cmd_kappa, "stato": cmd_stato}[args.comando](args)


if __name__ == "__main__":
    main()
