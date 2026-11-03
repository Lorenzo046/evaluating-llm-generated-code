"""Estrazione e sanificazione del codice dalla risposta del modello (solo analisi statica, nessuna esecuzione)."""
from __future__ import annotations

import ast
import re

FENCE = re.compile(r"```[ \t]*([\w+-]*)[ \t]*\n(.*?)```", re.DOTALL)
KEEP = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef,
        ast.ClassDef, ast.Assign, ast.AnnAssign)


def extract_code(response: str, entry_point: str) -> tuple[str | None, str]:
    """Ritorna (codice, metodo). metodo ∈ fenced_entry | fenced_first | unfenced | none."""
    blocks = [(lang.lower(), body) for lang, body in FENCE.findall(response)]
    blocks = [b for lang, b in blocks if lang in ("", "python", "py", "python3")]
    pat = re.compile(rf"^\s*(async\s+)?def\s+{re.escape(entry_point)}\s*\(", re.MULTILINE)
    for b in blocks:
        if pat.search(b):
            return b, "fenced_entry"
    if blocks:
        return blocks[0], "fenced_first"
    if pat.search(response):
        return response, "unfenced"
    return None, "none"


def sanitize(code: str) -> tuple[str, bool]:
    """Tiene solo import, definizioni e assegnazioni top-level.
    Rimuove esempi d'uso, print, assert, `if __name__ == "__main__":` ecc.
    Ritorna (codice, modificato?). Solleva SyntaxError se il codice non è valido."""
    tree = ast.parse(code)
    kept = [n for n in tree.body if isinstance(n, KEEP)]
    if len(kept) == len(tree.body):
        return code, False
    # Ritaglia il testo originale (conserva commenti e formattazione dentro i nodi tenuti,
    # così le metriche radon non sono falsate da ast.unparse).
    lines = code.splitlines()
    parts = []
    for n in kept:
        start = min([n.lineno] + [d.lineno for d in getattr(n, "decorator_list", [])])
        parts.append("\n".join(lines[start - 1:n.end_lineno]))
    return "\n\n".join(parts) + "\n", True


def add_prompt_context(code: str, prompt: str, entry_point: str) -> tuple[str, bool]:
    """Antepone import e funzioni di supporto presenti nel prompt ma assenti nel candidato
    (es. `from typing import List`, helper come is_palindrome in HumanEval/10)."""
    cand = ast.parse(code)
    defined = {n.name for n in cand.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
    try:
        ptree = ast.parse(prompt + "    pass\n")
    except SyntaxError:
        return code, False
    extra = []
    for n in ptree.body:
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            extra.append(ast.unparse(n))
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name != entry_point and n.name not in defined:
            extra.append(ast.unparse(n))
    if not extra:
        return code, False
    return "\n".join(extra) + "\n\n" + code, True


def prepare_candidate(response: str, prompt: str, entry_point: str) -> dict:
    """Pipeline completa. Ritorna un dict con codice finale e diagnostica."""
    out = {"code": None, "generated_code": None, "extract_method": None, "extract_status": None,
           "sanitized": False, "prompt_context_added": False, "syntax_error": None}
    code, method = extract_code(response, entry_point)
    out["extract_method"] = method
    if code is None:
        out["extract_status"] = "no_code"
        return out
    try:
        code, out["sanitized"] = sanitize(code)
    except SyntaxError as e:
        out["extract_status"] = "syntax_error"
        out["syntax_error"] = f"{e.msg} (riga {e.lineno})"
        out["code"] = code  # conservato per l'analisi dei fallimenti
        return out
    if not any(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == entry_point
               for n in ast.parse(code).body):
        out["extract_status"] = "missing_entry_point"
        out["code"] = code
        return out
    out["generated_code"] = code  # cosa ha scritto il modello: base per le metriche statiche
    code, out["prompt_context_added"] = add_prompt_context(code, prompt, entry_point)
    out["code"] = code            # cosa viene eseguito nei test
    out["extract_status"] = "ok"
    return out
