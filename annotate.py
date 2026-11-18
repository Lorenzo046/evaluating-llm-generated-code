#!/usr/bin/env python
"""Annotazione dei fallimenti (RQ3): foglio per l'annotatore umano, annotatore LLM, accordo.

Comandi (tutti lavorano su runs/<run>/annotation/):
  foglio   crea annotazione.xlsx: un fallimento per riga, menu a tendina per le etichette,
           e la colonna che indica il campione da far annotare anche all'LLM
  llm      fa annotare il campione a un LLM via Ollama, con il codebook come istruzioni
  kappa    confronta etichette umane e dell'LLM sul campione (kappa di Cohen) -> kappa.md
  stato    quante righe sono annotate e distribuzione delle etichette
  congela  archivia un turno di accordo in turno<N>/ (campione, etichette umane, LLM, kappa) e aggiunge
           al foglio la colonna "etichetta turno <N>" in sola lettura
  campione estrae il campione di un nuovo turno (--turno 2, 3, ...) senza i casi dei turni precedenti
  disaccordo  colonna nascosta "disaccordo LLM" per la riconciliazione: l'etichetta dell'LLM sui casi
           dei turni congelati, solo dove differisce da quella umana congelata (--mostra per vederla)

Turni di accordo: il turno 1 usa i file in annotation/ (campione con seme 2026). Dal turno 2 tutto sta in
annotation/turno<N>/ e il seme è 2026 + N - 1 (turno 2 -> 2027). `llm` e `kappa` con --turno N lavorano
solo sul campione di quel turno.

Esempi:
  python annotate.py foglio --run main01
  python annotate.py foglio --run iter01 --senza-campione   # run iterativa: colonne del ciclo, nessun campione
  python annotate.py llm --run main01 --model gemma3:12b
  python annotate.py kappa --run main01
  python annotate.py stato --run main01
  python annotate.py congela --run main01 --turno 1
  python annotate.py campione --run main01 --turno 2   # poi annota a mano le righe "campione turno 2"
  python annotate.py llm --run main01 --turno 2
  python annotate.py kappa --run main01 --turno 2
  python annotate.py kappa --run main01 --turno 1 --congelate   # dalle etichette congelate, non dal foglio
  python annotate.py disaccordo --run main01                    # colonna nascosta; --mostra a fine riconciliazione
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill, Protection
from openpyxl.worksheet.datavalidation import DataValidation

from pilot import dataset, manifest
from pilot.llm import Ollama, OllamaError

ROOT = Path(__file__).resolve().parent
CODEBOOK = ROOT / "docs" / "codebook.md"

# Devono coincidere con la tabella della sezione 2 del codebook (controllato all'avvio).
LABELS = ["INC", "SIN", "ALL", "ATT", "TIP", "DEP", "FRA", "ESE", "NRI", "LIM", "BAN", "EFF", "CIC", "ALT"]
AMBIGUITY = ["sì", "no", "incerto"]

SAMPLE_SHARE = 0.10   # quota del campione per l'annotatore LLM (concordata con il relatore)
SAMPLE_SEED = 2026    # seme fisso del turno 1; il turno N usa SAMPLE_SEED + N - 1

# Colonne del foglio. Le prime sono informative (non modificarle), le ultime si compilano.
COLUMNS = [
    ("n", 6), ("modello", 30), ("task", 14), ("esito", 9), ("tipo automatico", 22),
    ("test superati", 13), ("troncata", 9), ("primo input fallito", 30), ("atteso", 22),
    ("ottenuto / errore", 34), ("campione LLM", 12),
    ("etichetta principale", 18), ("etichetta secondaria", 18), ("ambiguità requisito", 18), ("nota", 50),
]
EDITABLE = {"etichetta principale", "etichetta secondaria", "ambiguità requisito", "nota"}
# Colonne in più per le run della configurazione iterativa (run_iterative.py), da iterative.csv.
ITER_COLUMNS = [("chiamate", 10), ("esempi superati alla fine", 16), ("motivo di arresto", 17)]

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


def iterative_info(run: str) -> dict[str, dict] | None:
    """Dati del ciclo per task, se la run è della configurazione iterativa (ha iterative.csv)."""
    path = ROOT / "runs" / run / "iterative.csv"
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as f:
        return {r["task_id"]: r for r in csv.DictReader(f)}


def key(r: dict) -> str:
    return f"{r['model']}|{r['task_id']}"


def sample(rows: list[dict], seed: int = SAMPLE_SEED, exclude: set[str] = frozenset()) -> set[str]:
    """Campione stratificato per modello: il 10% dei fallimenti di ciascun modello
    (arrotondato, almeno 1), estratto con seme fisso. La quota si calcola su tutti i fallimenti del
    modello; i casi in `exclude` (turni precedenti) non possono essere estratti."""
    by_model = defaultdict(list)
    for r in rows:
        by_model[r["model"]].append(r)
    rng = random.Random(seed)
    chosen = set()
    for model in sorted(by_model):
        group = sorted(by_model[model], key=lambda r: r["n"])
        k = max(1, math.floor(SAMPLE_SHARE * len(group) + 0.5))
        pool = [r for r in group if key(r) not in exclude]
        chosen |= {key(r) for r in rng.sample(pool, min(k, len(pool)))}
    return chosen


# --------------------------------------------------------------------------- turni di accordo
def turno_dir(run: str, turno: int | None) -> Path:
    """Cartella dei file di un turno: annotation/ per il turno 1 (storico), annotation/turno<N>/ dal 2."""
    d = ann_dir(run)
    if not turno or turno == 1:
        return d
    d = d / f"turno{turno}"
    d.mkdir(exist_ok=True)
    return d


def turno_sample(run: str, turno: int | None) -> set[str]:
    path = turno_dir(run, turno) / "campione_llm.json"
    if not path.exists():
        sys.exit(f"Manca {path}: prima esegui `python annotate.py campione --run {run} --turno {turno}`.")
    return set(json.loads(path.read_text(encoding="utf-8"))["campione"])


def codebook_version() -> str:
    m = re.search(r"^Versione ([\d.]+)", CODEBOOK.read_text(encoding="utf-8"), re.MULTILINE)
    return m.group(1) if m else "?"


def read_frozen(run: str, turno: int | None) -> dict[str, dict]:
    """Etichette umane congelate di un turno (turno<N>/etichette_umane.csv), nello stesso formato del foglio."""
    path = ann_dir(run) / f"turno{turno or 1}" / "etichette_umane.csv"
    if not path.exists():
        sys.exit(f"Manca {path}: prima esegui `python annotate.py congela --run {run} --turno {turno or 1}`.")
    with open(path, encoding="utf-8") as f:
        return {r["chiave"]: r for r in csv.DictReader(f)}


def llm_labels(run: str, turno: int | None) -> dict[str, dict]:
    """Risposte valide dell'LLM per il turno (l'ultimo file llm_*.jsonl della cartella del turno)."""
    files = sorted(turno_dir(run, turno).glob("llm_*.jsonl"))
    if not files:
        sys.exit(f"Nessuna annotazione LLM per il turno {turno or 1}.")
    out = {}
    for line in files[-1].read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            if rec["answer"]:
                out[rec["key"]] = rec
    return out


def sheet_column(run: str, name: str, values: dict[str, str], fill: str, hidden: bool = False) -> Path:
    """Scrive (o riscrive) una colonna informativa in fondo al foglio, in sola lettura.

    La protezione del foglio blocca solo le celle di queste colonne: tutte le altre restano modificabili,
    e filtri, ordinamento e larghezze restano permessi. Nessuna password: è una protezione contro le
    modifiche involontarie, si toglie da Revisione > Rimuovi protezione foglio."""
    path = ann_dir(run) / "annotazione.xlsx"
    if (path.parent / f"~${path.name}").exists():
        sys.exit(f"{path.name} è aperto in Excel: chiudilo e riprova.")
    backup = path.with_name(f"annotazione.backup-{manifest.now().replace(':', '')}.xlsx")
    shutil.copy2(path, backup)
    wb = load_workbook(path)
    ws = wb["Annotazione"]
    head = [c.value for c in ws[1]]
    col = head.index(name) + 1 if name in head else ws.max_column + 1
    ws.cell(row=1, column=col, value=name).font = Font(bold=True)
    ws.column_dimensions[ws.cell(row=1, column=col).column_letter].width = max(14, len(name) + 2)
    ws.column_dimensions[ws.cell(row=1, column=col).column_letter].hidden = hidden
    i_model, i_task = head.index("modello") + 1, head.index("task") + 1
    paint = PatternFill("solid", fgColor=fill)
    for i in range(2, ws.max_row + 1):
        k = f"{ws.cell(row=i, column=i_model).value}|{ws.cell(row=i, column=i_task).value}"
        c = ws.cell(row=i, column=col, value=values.get(k) or None)
        c.alignment = Alignment(vertical="top")
        if values.get(k):
            c.fill = paint
    readonly = {j for j, v in enumerate([c.value for c in ws[1]], 1)
                if isinstance(v, str) and v.startswith(("etichetta turno", "campione turno", "disaccordo LLM"))}
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=ws.max_column):
        for c in row:
            c.protection = Protection(locked=c.column in readonly)
    p = ws.protection
    p.sheet = True
    # in openpyxl True = azione vietata: queste restano permesse
    p.formatCells = p.formatColumns = p.formatRows = p.autoFilter = p.sort = False
    ws.auto_filter.ref = ws.dimensions
    codici_sheet(wb)
    wb.save(path)
    return backup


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
def codici_sheet(wb) -> None:
    """(Ri)crea il foglio Codici, promemoria delle categorie, dalla versione attuale del codebook."""
    if "Codici" in wb.sheetnames:
        del wb["Codici"]
    wc = wb.create_sheet("Codici")
    wc.append(["codice", "categoria", "definizione", f"codebook {codebook_version()}"])
    for line in CODEBOOK.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| `([A-Z]{3})` \| (.+?) \| (.+?) \|", line)
        if m:
            wc.append([m.group(1), m.group(2), m.group(3)])
    for col, w in (("A", 8), ("B", 40), ("C", 110), ("D", 14)):
        wc.column_dimensions[col].width = w
    for c in wc[1]:
        c.font = Font(bold=True)
    for row in wc.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=True)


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
    it = iterative_info(args.run)
    if args.senza_campione:
        # nessun campione LLM finché non si decide come proseguire con l'accordo
        chosen = set()
    else:
        chosen = sample(rows)
        (d / "campione_llm.json").write_text(json.dumps({
            "quota": SAMPLE_SHARE, "seme": SAMPLE_SEED, "n_fallimenti": len(rows),
            "campione": sorted(chosen),
        }, indent=2, ensure_ascii=False), encoding="utf-8")

    # le colonne del ciclo iterativo vanno dopo quelle dell'esito; "campione LLM" solo se c'è un campione
    cols = (COLUMNS[:10] + (ITER_COLUMNS if it else [])
            + ([] if args.senza_campione else [("campione LLM", 12)]) + COLUMNS[11:])
    names = [c for c, _ in cols]

    wb = Workbook()
    ws = wb.active
    ws.title = "Annotazione"
    ws.append(names)
    for r in rows:
        vals = {
            "n": r["n"], "modello": r["model"], "task": r["task_id"], "esito": r["outcome"],
            "tipo automatico": r["failure_kind"], "test superati": f"{r['total_passed']}/{r['n_total']}",
            "troncata": "sì" if r["done_reason"] == "length" else "",
            "primo input fallito": short(r["first_fail_input"]), "atteso": short(r["first_fail_expected"]),
            "ottenuto / errore": short(r["first_fail_got"]), "campione LLM": "sì" if key(r) in chosen else "",
        }
        if it:
            g = it.get(r["task_id"], {})
            ok = {"True": "sì", "False": "no"}.get(g.get("final_examples_ok"), "")
            if ok and g.get("feedback_type") == "solo_sintassi":
                ok += " (solo sintassi)"
            vals.update({"chiamate": int(g["n_llm_calls"]) if g.get("n_llm_calls") else "",
                         "esempi superati alla fine": ok, "motivo di arresto": g.get("stop_reason", "")})
        ws.append([vals.get(n, "") for n in names])

    # aspetto: intestazione in grassetto, colonne da compilare evidenziate, riquadri bloccati
    edit_fill = PatternFill("solid", fgColor="FFF2CC")
    llm_fill = PatternFill("solid", fgColor="DDEBF7")
    wrap = {"primo input fallito", "atteso", "ottenuto / errore", "nota"}
    for j, (name, width) in enumerate(cols, 1):
        col = ws.cell(row=1, column=j).column_letter
        ws.column_dimensions[col].width = width
        ws.cell(row=1, column=j).font = Font(bold=True)
        for i in range(2, len(rows) + 2):
            c = ws.cell(row=i, column=j)
            c.alignment = Alignment(vertical="top", wrap_text=name in wrap)
            if name in EDITABLE:
                c.fill = edit_fill
            elif name == "campione LLM" and c.value:
                c.fill = llm_fill
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = ws.dimensions

    # menu a tendina
    last = len(rows) + 1
    for colname, values in (("etichetta principale", LABELS), ("etichetta secondaria", LABELS),
                            ("ambiguità requisito", AMBIGUITY)):
        col = ws.cell(row=1, column=names.index(colname) + 1).column_letter
        dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True,
                            showErrorMessage=True, errorTitle="Valore non valido",
                            error="Scegli un valore dal menu (vedi il foglio Codici).")
        dv.add(f"{col}2:{col}{last}")
        ws.add_data_validation(dv)

    codici_sheet(wb)
    wb.save(out)
    by_model = Counter(r["model"] for r in rows)
    print(f"{out}\n  {len(rows)} fallimenti da annotare: " + ", ".join(f"{m} {n}" for m, n in sorted(by_model.items())))
    if args.senza_campione:
        print("  nessun campione LLM (--senza-campione)")
    else:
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
    d = turno_dir(args.run, args.turno)
    chosen = turno_sample(args.run, args.turno)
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
    print(f"Annotatore {args.model} (digest {str(info.get('digest'))[:12]}), turno {args.turno or 1}, "
          f"codebook {codebook_version()}: {len(rows)} casi, {len(done)} già fatti")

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
                   "answer": answer, "error": error, "raw": raw, "at": manifest.now(),
                   "turno": args.turno or 1, "codebook_version": codebook_version(),
                   "codebook_sha256": manifest.file_sha(CODEBOOK)}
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
    d = turno_dir(args.run, args.turno)
    # --congelate: le etichette del momento del congelamento, così il kappa resta ricalcolabile
    # anche dopo la riconciliazione (che cambia le etichette nel foglio)
    human = read_frozen(args.run, args.turno) if args.congelate else read_human(args.run)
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

    cb = sorted({str(r.get("codebook_version", "1.0-1.1")) for r in llm.values()})
    lines = [f"# Accordo tra annotatori — run `{args.run}`, turno {args.turno or 1}", "",
             f"Annotatore LLM: `{llm_path.stem[4:]}` (codebook {', '.join(cb)}). "
             f"Casi del campione annotati da entrambi: {len(lab_pairs)}. Etichette umane: "
             + (f"congelate (turno{args.turno or 1}/etichette_umane.csv)." if args.congelate else "foglio attuale.")]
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
    out = (ann_dir(args.run) / f"turno{args.turno or 1}" / "kappa.congelate.md") if args.congelate \
        else d / "kappa.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\n-> {out}")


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


def cmd_congela(args) -> None:
    """Archivia un turno di accordo così com'è: le etichette umane possono poi cambiare nel foglio
    (es. dopo una revisione del codebook) senza perdere quelle usate per quel kappa."""
    n = args.turno or 1
    src = turno_dir(args.run, n)
    dest = ann_dir(args.run) / f"turno{n}"
    if (dest / "etichette_umane.csv").exists() and not args.force:
        sys.exit(f"Il turno {n} è già congelato in {dest}: non lo sovrascrivo (usa --force se serve davvero).")
    dest.mkdir(exist_ok=True)
    chosen = turno_sample(args.run, n)
    if src != dest:
        for f in ["campione_llm.json", "kappa.md", *[p.name for p in src.glob("llm_*.jsonl")]]:
            if (src / f).exists():
                shutil.copy2(src / f, dest / f)
    human = read_human(args.run)
    cols = ["etichetta principale", "etichetta secondaria", "ambiguità requisito", "nota"]
    rows = [{"chiave": k, "modello": k.split("|")[0], "task": k.split("|")[1],
             **{c: human.get(k, {}).get(c) or "" for c in cols}} for k in sorted(chosen)]
    with open(dest / "etichette_umane.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    missing = [r["chiave"] for r in rows if not r["etichetta principale"]]
    (dest / "congelato.json").write_text(json.dumps({
        "turno": n, "at": manifest.now(), "n_casi": len(rows), "senza_etichetta": missing,
        "foglio_sha256": manifest.file_sha(ann_dir(args.run) / "annotazione.xlsx"),
        "codebook_version_al_congelamento": codebook_version(),
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    backup = sheet_column(args.run, f"etichetta turno {n}",
                          {r["chiave"]: r["etichetta principale"] for r in rows}, "E2EFDA")
    print(f"Turno {n} congelato in {dest}: {len(rows)} casi"
          + (f", {len(missing)} senza etichetta umana" if missing else ""))
    print(f"  foglio: colonna 'etichetta turno {n}' in sola lettura (copia di sicurezza: {backup.name})")


def cmd_campione(args) -> None:
    n = args.turno
    if not n or n < 2:
        sys.exit("Il campione del turno 1 lo crea `foglio`: per un nuovo turno usa --turno 2 (3, ...).")
    d = turno_dir(args.run, n)
    out = d / "campione_llm.json"
    if out.exists() and not args.force:
        sys.exit(f"{out} esiste già: il campione del turno {n} non va cambiato (usa --force se serve davvero).")
    previous = set()
    for t in range(1, n):
        previous |= turno_sample(args.run, t)
    rows = failures(args.run)
    seed = SAMPLE_SEED + n - 1
    chosen = sample(rows, seed, previous)
    out.write_text(json.dumps({
        "turno": n, "quota": SAMPLE_SHARE, "seme": seed, "n_fallimenti": len(rows),
        "esclusi_turni_precedenti": len(previous), "campione": sorted(chosen),
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    backup = sheet_column(args.run, f"campione turno {n}", {k: "sì" for k in chosen}, "DDEBF7")
    by_model = Counter(k.split("|")[0] for k in chosen)
    print(f"Turno {n}: {len(chosen)} casi (seme {seed}, esclusi {len(previous)} dei turni precedenti) -> {out}")
    print("  " + ", ".join(f"{m} {c}" for m, c in sorted(by_model.items())))
    print(f"  foglio: colonna 'campione turno {n}' (copia di sicurezza: {backup.name})")
    print("  Annota a mano queste righe PRIMA di lanciare `llm`, senza guardare le risposte dell'LLM.")


def cmd_disaccordo(args) -> None:
    """Per la riconciliazione: su tutti i turni congelati, l'etichetta dell'LLM dove differisce da quella
    umana congelata. La colonna è nascosta finché non si passa --mostra, per non influenzare la revisione."""
    turni = sorted(int(p.name[5:]) for p in ann_dir(args.run).glob("turno*")
                   if p.name[5:].isdigit() and (p / "etichette_umane.csv").exists())
    if not turni:
        sys.exit("Nessun turno congelato: prima esegui `congela`.")
    values, n_cases = {}, 0
    for t in turni:
        human, llm = read_frozen(args.run, t), llm_labels(args.run, t)
        for k, h in human.items():
            n_cases += 1
            lab = llm.get(k, {}).get("answer", {}).get("principale")
            if lab and h["etichetta principale"] and lab != h["etichetta principale"]:
                values[k] = lab
    backup = sheet_column(args.run, "disaccordo LLM", values, "FCE4D6", hidden=not args.mostra)
    print(f"Turni {turni}: {n_cases} casi, {len(values)} in disaccordo -> colonna 'disaccordo LLM' "
          f"{'visibile' if args.mostra else 'NASCOSTA'} (copia di sicurezza: {backup.name})")
    if not args.mostra:
        print(f"  A riconciliazione finita: python annotate.py disaccordo --run {args.run} --mostra")


def main() -> None:
    check_codebook()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("comando", choices=["foglio", "llm", "kappa", "stato", "congela", "campione", "disaccordo"])
    ap.add_argument("--run", required=True, help="nome della run (cartella in runs/)")
    ap.add_argument("--model", default="gemma3:12b", help="modello Ollama usato come annotatore (comando llm)")
    ap.add_argument("--annotator", help="file llm_<nome>.jsonl da usare per il kappa (default: l'ultimo)")
    ap.add_argument("--force", action="store_true", help="ricrea il foglio / rifà le annotazioni LLM")
    ap.add_argument("--turno", type=int, help="turno di accordo (default 1: i file in annotation/)")
    ap.add_argument("--congelate", action="store_true", help="kappa: usa le etichette umane congelate del turno")
    ap.add_argument("--mostra", action="store_true", help="disaccordo: rende visibile la colonna")
    ap.add_argument("--senza-campione", action="store_true",
                    help="foglio: nessun campione per l'annotatore LLM (es. iter01, in attesa del relatore)")
    args = ap.parse_args()
    {"foglio": cmd_foglio, "llm": cmd_llm, "kappa": cmd_kappa, "stato": cmd_stato,
     "congela": cmd_congela, "campione": cmd_campione, "disaccordo": cmd_disaccordo}[args.comando](args)


if __name__ == "__main__":
    main()
