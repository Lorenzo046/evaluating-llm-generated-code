"""Varianti perturbate dei requisiti HumanEval+ (RQ4): trasformazioni automatiche e verificate.

  senza_esempi  la docstring perde tutti gli esempi eseguibili (righe `>>>` con il loro output e righe
                di esempio in prosa) e le intestazioni rimaste vuote ("Example:", "For example:", ...)
  nome_neutro   il nome della funzione diventa `func` nel prompt e nella soluzione di riferimento

Regole per nome_neutro: se il nome contiene `_` (es. `remove_duplicates`) si sostituisce ovunque come
parola intera; se è una sola parola inglese (es. `add`, `median`) solo dove è seguito da `(`, per non
toccare la stessa parola nella prosa ("add two numbers"). Ogni variante viene verificata: il prompt si
analizza con ast, la soluzione di riferimento si compila, e (senza_esempi) non restano esempi.
"""
from __future__ import annotations

import ast
import re

from pilot import examples

NEUTRAL_NAME = "func"
HEADER = re.compile(r"^\s*(for\s+)?(examples?|example usage|e\.g\.)\s*[:.,]?\s*$", re.IGNORECASE)


class PerturbationError(ValueError):
    pass


def _docstring_span(prompt: str, entry_point: str) -> tuple[int, int]:
    """Righe (0-based, estremi inclusi) della docstring della funzione entry_point."""
    tree = ast.parse(prompt + "    pass\n")
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == entry_point:
            first = n.body[0]
            if isinstance(first, ast.Expr) and isinstance(getattr(first, "value", None), ast.Constant) \
                    and isinstance(first.value.value, str):
                return first.lineno - 1, first.end_lineno - 1
    raise PerturbationError("docstring non trovata")


def remove_examples(prompt: str, entry_point: str) -> str:
    """Toglie gli esempi dalla docstring di entry_point. Il resto del prompt resta identico, riga per riga."""
    ex = examples.extract(prompt, entry_point)
    if ex["unparsed_lines"]:
        raise PerturbationError("esempi in un formato non riconosciuto: non si possono togliere in modo affidabile")
    prose = {e["line"] for e in ex["examples"] if e["kind"] == "prosa"}
    lines = prompt.splitlines()
    start, end = _docstring_span(prompt, entry_point)
    doc, in_output = [], False
    for i in range(start, end + 1):
        line = lines[i]
        s = line.strip()
        closing = i == end and i != start and s in ('"""', "'''")
        if closing:
            doc.append(line)
            continue
        if s.startswith(">>>"):
            in_output = True
            continue
        if in_output and s:
            continue                                  # output del doctest precedente
        in_output = False
        if s and (s in prose or HEADER.match(s)):
            continue
        doc.append(line)
    # dentro la docstring: niente righe vuote ripetute né riga vuota subito prima della chiusura
    clean = []
    for line in doc:
        if not line.strip() and clean and not clean[-1].strip():
            continue
        clean.append(line)
    if len(clean) >= 2 and not clean[-2].strip() and clean[-1].strip() in ('"""', "'''"):
        del clean[-2]
    text = "\n".join(lines[:start] + clean + lines[end + 1:]) + ("\n" if prompt.endswith("\n") else "")
    check = examples.extract(text, entry_point)
    if check["examples"] or check["unparsed_lines"]:
        raise PerturbationError("dopo la rimozione restano esempi")
    if not examples.docstring_of(text, entry_point).strip():
        raise PerturbationError("la docstring resta vuota")
    ast.parse(text + "    pass\n")
    return text


def rename(code: str, old: str, new: str = NEUTRAL_NAME) -> str:
    if "_" in old:
        return re.sub(rf"\b{re.escape(old)}\b", new, code)
    return re.sub(rf"\b{re.escape(old)}\b(?=\s*\()", new, code)


def neutral_name(task: dict) -> dict:
    """Task con la funzione rinominata, nel prompt e nella soluzione di riferimento."""
    old = task["entry_point"]
    full = task["prompt"] + task["canonical_solution"]
    if re.search(rf"\b{NEUTRAL_NAME}\b", full):
        raise PerturbationError(f"il nome neutro `{NEUTRAL_NAME}` compare già nel task")
    prompt = rename(task["prompt"], old)
    canonical = rename(task["canonical_solution"], old)
    tree = ast.parse(prompt + canonical)
    if not any(isinstance(n, ast.FunctionDef) and n.name == NEUTRAL_NAME for n in tree.body):
        raise PerturbationError("la funzione rinominata non è definita")
    if any(isinstance(n, ast.FunctionDef) and n.name == old for n in tree.body):
        raise PerturbationError("il nome originale è ancora definito")
    return {**task, "prompt": prompt, "canonical_solution": canonical, "entry_point": NEUTRAL_NAME,
            "original_entry_point": old}


def no_examples(task: dict) -> dict:
    return {**task, "prompt": remove_examples(task["prompt"], task["entry_point"])}


VARIANTS = {"senza_esempi": no_examples, "nome_neutro": neutral_name}
