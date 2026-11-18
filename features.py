#!/usr/bin/env python
"""Feature intrinseche dei requisiti e disaccordo tra modelli (RQ4), in due file separati.

  python features.py --run main01 --iter iter01
    -> runs/main01/features.csv         una riga per task: SOLO feature intrinseche del problema
    -> runs/main01/disaccordo.csv       una riga per (modello, task): disaccordo leave-one-out
    -> runs/main01/disaccordo_task.csv  una riga per task: disaccordo su tutti i modelli (solo descrittivo)
    -> runs/main01/features.md          riepilogo

Feature intrinseche (entrano nel modello principale della RQ4). Nessuna dipende dagli esiti dei modelli.
  - dal prompt (ciò che vede il modello): lunghezza della docstring, frasi, leggibilità, numero e tipo dei
    parametri e del ritorno, funzioni di supporto, numero e formato degli esempi (feedback_type),
    parole di vincolo, condizionali e casi limite nominati;
  - dal dataset, NON visibili al modello: CC e LOC della soluzione di riferimento (difficoltà del
    problema) e contratti EvalPlus (le `assert` che definiscono gli input validi).

Disaccordo tra modelli: solo sugli output per input, cioè le impronte registrate dall'harness
(`per_input` in result.json). Mai sugli esiti pass/fail né sull'output atteso, che sarebbero circolari
rispetto alla variabile dipendente. Per ogni input il "token" di un modello è l'impronta dell'output,
il tipo di eccezione, T (timeout) o S (saltato); NOCODE su tutti gli input se il codice non è stato
eseguito (estrazione fallita, errore di caricamento).
  - leave-one-out: per (modello m, task t), quota di input in cui gli output degli ALTRI modelli non
    coincidono tutti. L'output di m non entra mai nella sua misura. Per la configurazione iterativa
    (aider+qwen) si escludono sia la riga stessa sia il one-shot dello stesso modello base.
  - su tutti i modelli: la stessa quota con tutti i modelli one-shot, solo descrittiva per task.
"""
from __future__ import annotations

import argparse
import ast
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from pilot import dataset, examples, manifest  # noqa: E402

# Parole che esprimono vincoli o condizioni nel testo del requisito (confronto su parole intere, minuscolo).
CONSTRAINT_WORDS = ["only", "must", "should", "exactly", "at least", "at most", "all", "each", "every",
                    "sorted", "order", "unique", "distinct", "not", "never"]
CONDITIONAL_WORDS = ["if", "unless", "otherwise", "when", "except", "else", "whether"]
EDGE_WORDS = ["empty", "zero", "negative", "none", "null", "single", "no elements"]
TYPE_CATEGORIES = ["int", "float", "str", "bool", "list", "tuple", "dict", "altro", "non_annotato"]


def _count(words: list[str], text: str) -> int:
    low = text.lower()
    return sum(len(re.findall(rf"\b{re.escape(w)}\b", low)) for w in words)


def _syllables(word: str) -> int:
    """Stima delle sillabe di una parola inglese (gruppi di vocali, 'e' muta finale)."""
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


def prose_of(doc: str) -> str:
    """Il testo in linguaggio naturale della docstring: senza righe di esempio (>>>, output, chiamate)."""
    keep, skip_output = [], False
    for line in doc.splitlines():
        s = line.strip()
        if s.startswith(">>>"):
            skip_output = True
            continue
        if skip_output and s and not s.endswith((".", ":")):
            continue
        skip_output = False
        if re.match(r"^[\w\.]+\(.*\)\s*(==|➞|=>|->|→|=|returns?|should return|#)", s):
            continue
        keep.append(line)
    return "\n".join(keep)


def flesch(text: str) -> float | None:
    """Flesch Reading Ease (più alto = più facile). Indicativo: i requisiti mescolano prosa e codice."""
    sentences = [s for s in re.split(r"[.!?]+(?:\s|$)", text) if re.search(r"[A-Za-z]", s)]
    words = re.findall(r"[A-Za-z]+", text)
    if not sentences or not words:
        return None
    syl = sum(_syllables(w) for w in words)
    return round(206.835 - 1.015 * len(words) / len(sentences) - 84.6 * syl / len(words), 1)


def type_category(t: str) -> str:
    """Categoria grossolana di un'annotazione di tipo: `List[int]` -> list, `Optional[str]` -> altro."""
    if not t:
        return "non_annotato"
    base = re.split(r"[\[\]|,]", t.strip())[0].strip().lower()
    return {"int": "int", "float": "float", "str": "str", "bool": "bool", "list": "list", "tuple": "tuple",
            "dict": "dict"}.get(base, "altro")


def canonical_features(task: dict) -> dict:
    """Difficoltà del problema misurata sulla soluzione di riferimento (NON visibile al modello)."""
    from radon.complexity import cc_visit
    code = task["prompt"] + task["canonical_solution"]
    try:
        blocks = cc_visit(code)
        cc = max((b.complexity for b in blocks if b.name == task["entry_point"]), default=None)
        cc_tot = sum(b.complexity for b in blocks)
    except SyntaxError:
        cc = cc_tot = None
    body = [l for l in task["canonical_solution"].splitlines() if l.strip() and not l.strip().startswith("#")]
    return {"canonica_cc": cc, "canonica_cc_totale": cc_tot, "canonica_loc": len(body)}


def contract_features(task: dict) -> dict:
    """Contratti EvalPlus: `assert` sugli input validi (NON visibili al modello). Si distinguono i
    controlli di tipo (isinstance/type) da quelli sui valori (confronti, appartenenza, lunghezze)."""
    lines = [l.strip() for l in task.get("contract", "").splitlines() if l.strip().startswith("assert")]
    typ = [l for l in lines if re.search(r"\b(isinstance|type)\s*\(", l)]
    val = [l for l in lines
           if re.search(r"(<=|>=|<|>|==|!=|\bin\b|len\()", re.sub(r"type\([^)]*\)\s*==", "", l))]
    return {"contratto_n_assert": len(lines), "contratto_n_tipo": len(typ), "contratto_n_valore": len(val)}


def requirement_features(task: dict) -> dict:
    prompt, ep = task["prompt"], task["entry_point"]
    doc = examples.docstring_of(prompt, ep)
    prose = prose_of(doc)
    try:
        tree = ast.parse(prompt + "    pass\n")
    except SyntaxError:
        tree = None
    fn = next((n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
               and n.name == ep), None) if tree else None
    params = (fn.args.posonlyargs + fn.args.args + fn.args.kwonlyargs) if fn else []
    helpers = [n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
               and n.name != ep] if tree else []
    ex = examples.extract(prompt, ep)
    sentences = [s for s in re.split(r"[.!?]+(?:\s|$)", prose) if re.search(r"[A-Za-z]", s)]
    types = [ast.unparse(a.annotation) if a.annotation is not None else "" for a in params]
    cats = Counter(type_category(t) for t in types)
    ret = ast.unparse(fn.returns) if fn is not None and fn.returns is not None else ""
    return {
        # dal prompt
        "doc_parole": len(re.findall(r"\S+", doc)),
        "doc_righe": len([l for l in doc.splitlines() if l.strip()]),
        "prosa_parole": len(re.findall(r"[A-Za-z]+", prose)),
        "prosa_frasi": len(sentences),
        "leggibilita_flesch": flesch(prose),
        "n_parametri": len(params),
        "n_parametri_annotati": sum(a.annotation is not None for a in params),
        "tipi_parametri": ", ".join(t or "?" for t in types),
        **{f"n_param_{c}": cats[c] for c in TYPE_CATEGORIES},
        "tipo_ritorno": ret,
        "categoria_ritorno": type_category(ret),
        "n_funzioni_supporto": len(helpers),
        "n_esempi": len(ex["examples"]),
        "n_esempi_doctest": ex["n_doctest"],
        "n_esempi_prosa": ex["n_prosa"],
        "formato_esempi": ex["category"],
        "feedback_type": ex["feedback_type"],
        "n_parole_vincolo": _count(CONSTRAINT_WORDS, prose),
        "n_parole_condizionali": _count(CONDITIONAL_WORDS, prose),
        "n_casi_limite_nominati": _count(EDGE_WORDS, prose),
        # dal dataset, non visibili al modello
        **canonical_features(task),
        **contract_features(task),
    }


# --------------------------------------------------------------------------- disaccordo tra modelli
def output_tokens(res_path: Path) -> list[str] | None:
    """Un "token" per input: impronta dell'output, tipo di eccezione, T o S. L'output atteso non si usa.
    None se il codice non è stato eseguito."""
    if not res_path.exists():
        return None
    h = json.loads(res_path.read_text(encoding="utf-8")).get("harness") or {}
    if not h.get("per_input"):
        return None
    return [{"E": f"E:{got}", "T": "T", "S": "S"}.get(status, f"O:{got}") for status, got, _exp in h["per_input"]]


def tokens_for(run_dir: Path, model: str, tid: str) -> list[str] | None:
    p = run_dir / "eval" / re.sub(r"[^A-Za-z0-9._-]+", "_", model).strip("_") / tid.replace("/", "_") / "result.json"
    return output_tokens(p)


def share_disagree(token_lists: list[list[str] | None]) -> tuple[float | None, int]:
    """Quota di input in cui i token non coincidono tutti. Un modello senza codice eseguito vale
    NOCODE su ogni input. Con meno di due modelli non c'è disaccordo da misurare."""
    if len(token_lists) < 2:
        return None, 0
    n_in = max((len(t) for t in token_lists if t), default=0)
    if not n_in:
        return None, 0
    dis = sum(len({(t[k] if t and k < len(t) else "NOCODE") for t in token_lists}) > 1 for k in range(n_in))
    return round(dis / n_in, 4), n_in


def same_family(a: str, b: str) -> bool:
    """Stesso modello base, a meno del prefisso della configurazione e del tag di quantizzazione
    (es. aider+qwen2.5-coder:7b-instruct-q4_K_M e qwen2.5-coder:7b-instruct)."""
    def norm(m: str) -> str:
        return re.sub(r"-q\d.*$", "", m.split("+", 1)[-1])
    return norm(a) == norm(b)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", default="main01", help="run one-shot con i modelli da confrontare")
    ap.add_argument("--iter", help="run iterativa da affiancare nel disaccordo (es. iter01)")
    args = ap.parse_args()
    rd = ROOT / "runs" / args.run
    cfg = json.loads((rd / "config.used.json").read_text(encoding="utf-8"))
    tasks = dataset.load(dataset.download(cfg["dataset"], ROOT / "data"))
    ids = json.loads((rd / "tasks.json").read_text(encoding="utf-8"))
    with open(rd / "results.csv", encoding="utf-8") as f:
        models = sorted({r["model"] for r in csv.DictReader(f)})

    # 1) feature intrinseche
    rows = [{"task_id": tid, **requirement_features(tasks[tid])} for tid in ids]
    out = rd / "features.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # 2) disaccordo leave-one-out, per (modello, task); 3) su tutti i modelli one-shot, per task
    configs = [(m, rd) for m in models]
    if args.iter:
        it_rd = ROOT / "runs" / args.iter
        with open(it_rd / "results.csv", encoding="utf-8") as f:
            configs += [(m, it_rd) for m in sorted({r["model"] for r in csv.DictReader(f)})]
    toks = {(m, tid): tokens_for(src, m, tid) for m, src in configs for tid in ids}
    loo, per_task = [], []
    for tid in ids:
        for m, _ in configs:
            others = [o for o in models if o != m and not same_family(o, m)]
            q, n_in = share_disagree([toks[(o, tid)] for o in others])
            loo.append({"modello": m, "task_id": tid, "altri_modelli": ", ".join(others),
                        "n_input": n_in, "disaccordo_loo": q})
        q, n_in = share_disagree([toks[(m, tid)] for m in models])
        per_task.append({"task_id": tid, "modelli": ", ".join(models), "n_input": n_in, "disaccordo_tutti": q})
    for name, data in (("disaccordo.csv", loo), ("disaccordo_task.csv", per_task)):
        with open(rd / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0]))
            w.writeheader()
            w.writerows(data)

    # riepilogo leggibile
    def med(vals):
        vals = sorted(v for v in vals if v is not None)
        return (vals[len(vals) // 2], vals[0], vals[-1]) if vals else (None, None, None)

    lines = [f"# Feature dei requisiti e disaccordo tra modelli — `{args.run}`" + (f" + `{args.iter}`" if args.iter else ""),
             "", f"{len(rows)} task. Generato il {manifest.now()}. Definizioni: docstring di `features.py`.", "",
             "## Feature intrinseche (`features.csv`, modello principale della RQ4)", "",
             "| feature | mediana | min | max |", "|---|---|---|---|"]
    for k in ("doc_parole", "prosa_frasi", "leggibilita_flesch", "n_parametri", "n_esempi", "n_parole_vincolo",
              "n_parole_condizionali", "n_casi_limite_nominati", "canonica_cc", "canonica_loc",
              "contratto_n_assert", "contratto_n_valore"):
        lines.append(f"| {k} | " + " | ".join(str(v) for v in med([r[k] for r in rows])) + " |")
    lines += ["", f"feedback_type: {dict(Counter(r['feedback_type'] for r in rows))}; "
              f"categoria del ritorno: {dict(Counter(r['categoria_ritorno'] for r in rows))}.", "",
              "## Disaccordo sugli output (`disaccordo.csv` leave-one-out; `disaccordo_task.csv` descrittivo)", "",
              "| configurazione | altri modelli usati | mediana | media | task con disaccordo > 0 |",
              "|---|---|---|---|---|"]
    for m, _ in configs:
        vals = [r["disaccordo_loo"] for r in loo if r["modello"] == m and r["disaccordo_loo"] is not None]
        oth = next(r["altri_modelli"] for r in loo if r["modello"] == m)
        lines.append(f"| {m} | {oth} | {med(vals)[0]} | {sum(vals) / len(vals):.3f} | {sum(v > 0 for v in vals)} |")
    allv = [r["disaccordo_tutti"] for r in per_task if r["disaccordo_tutti"] is not None]
    lines += ["", f"Su tutti i modelli one-shot (solo descrittivo): media {sum(allv) / len(allv):.3f}, "
              f"task con disaccordo > 0: {sum(v > 0 for v in allv)} su {len(allv)}."]
    (rd / "features.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\n-> {out}\n-> {rd / 'disaccordo.csv'}\n-> {rd / 'disaccordo_task.csv'}\n-> {rd / 'features.md'}")


if __name__ == "__main__":
    main()
