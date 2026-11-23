"""Metriche statiche: radon (complessità, manutenibilità), complessità cognitiva,
pylint (code smell) e Bandit (sicurezza).
Il codice viene solo analizzato, mai eseguito: è sicuro farlo fuori dalla sandbox."""
from __future__ import annotations

import ast
import io
import json
import subprocess
import sys
import tokenize
from collections import Counter
from pathlib import Path

from cognitive_complexity.api import get_cognitive_complexity
from radon.complexity import cc_visit
from radon.metrics import h_visit, mi_visit
from radon.raw import analyze

# Messaggi pylint esclusi, con il motivo (da riportare nella tesi):
#   C0114 missing-module-docstring: il codice generato è una funzione isolata, non un modulo;
#         il messaggio comparirebbe in quasi ogni campione senza dire nulla sulla qualità.
PYLINT_DISABLE = ["C0114"]

EMPTY = {"loc": None, "sloc": None, "lloc": None, "comments": None,
         "cc_max": None, "cc_mean": None, "n_blocks": None, "mi": None,
         "halstead_volume": None, "halstead_difficulty": None,
         "cog_max": None, "cog_total": None,
         "pylint_convention": None, "pylint_refactor": None, "pylint_warning": None,
         "pylint_error": None, "pylint_symbols": None, "pylint_error_msg": None,
         "bandit_high": None, "bandit_medium": None, "bandit_low": None,
         "bandit_ids": None, "bandit_error": None}


def _without_docstrings(tree: ast.AST) -> ast.AST:
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                node.body = node.body[1:] or [ast.Pass()]
    return tree


def strip_docstrings_comments(code: str) -> tuple[str, str]:
    """Il codice senza docstring e commenti, con la formattazione del resto invariata.

    MI di radon (mi_visit con multi=True) conta docstring e commenti nella quota di commenti e LOC/LLOC le
    contano come righe: per confrontare codice con e senza docstring copiata dal prompt si normalizza.
    Si lavora per righe: si tolgono le righe occupate solo da una docstring (primo statement stringa di
    modulo, classe o funzione) o solo da un commento, e si taglia il commento in fondo alle righe di
    codice; le righe vuote originali restano. Una docstring che è l'unico statement del corpo diventa
    `pass`. Verifica: l'AST del risultato deve coincidere con l'AST originale privato delle docstring;
    altrimenti si ripiega su ast.unparse dello stesso AST (che perde la formattazione).
    Ritorna (codice, metodo)."""
    tree = ast.parse(code)
    docs = []  # (riga inizio, riga fine, colonna, unico statement del corpo)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                docs.append((first.lineno, first.end_lineno, first.col_offset, len(node.body) == 1))
    target = ast.dump(_without_docstrings(ast.parse(code)))
    lines = code.splitlines()
    drop, cut, replace = set(), {}, {}
    try:
        for tok in tokenize.generate_tokens(io.StringIO(code).readline):
            if tok.type == tokenize.COMMENT:
                row, col = tok.start
                if lines[row - 1][:col].strip():
                    cut[row] = min(col, cut.get(row, col))
                else:
                    drop.add(row)
        for start, end, col, only in docs:
            rows = set(range(start, end + 1))
            if only:
                replace[start] = " " * col + "pass"
                rows.discard(start)
            drop |= rows
        new = []
        for i, line in enumerate(lines, 1):
            if i in replace:
                new.append(replace[i])
            elif i in drop:
                continue
            else:
                new.append(line[:cut[i]].rstrip() if i in cut else line)
        text = "\n".join(new) + "\n"
        if ast.dump(ast.parse(text)) == target:
            return text, "righe"
    except (tokenize.TokenError, SyntaxError, ValueError, IndexError):
        pass
    return ast.unparse(_without_docstrings(ast.parse(code))) + "\n", "unparse"


def radon_metrics(code: str) -> dict:
    raw = analyze(code)
    blocks = cc_visit(code)
    cc = [b.complexity for b in blocks]
    h = h_visit(code).total
    return {
        "loc": raw.loc, "sloc": raw.sloc, "lloc": raw.lloc,
        "comments": raw.comments + raw.multi,
        "cc_max": max(cc) if cc else 0,
        "cc_mean": round(sum(cc) / len(cc), 2) if cc else 0,
        "n_blocks": len(cc),
        "mi": round(mi_visit(code, multi=True), 2),
        "halstead_volume": round(h.volume, 2),
        "halstead_difficulty": round(h.difficulty, 2),
    }


def cognitive_metrics(code: str) -> dict:
    """Complessità cognitiva (Campbell, SonarSource) per ogni funzione.
    A differenza della ciclomatica, pesa di più le strutture annidate: misura quanto il
    codice è difficile da leggere, non quanti percorsi ha. Le funzioni annidate sono
    conteggiate dentro la funzione che le contiene, quindi si guardano solo quelle top-level
    e i metodi delle classi top-level."""
    tree = ast.parse(code)
    funcs = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    for cls in (n for n in tree.body if isinstance(n, ast.ClassDef)):
        funcs += [n for n in cls.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    values = [get_cognitive_complexity(f) for f in funcs]
    return {"cog_max": max(values) if values else 0, "cog_total": sum(values)}


def pylint_metrics(path: Path) -> dict:
    """Code smell secondo pylint, contati per categoria:
    convention (stile e nomi), refactor (strutture da semplificare), warning (probabili
    problemi), error (probabili bug, es. variabile non definita)."""
    p = subprocess.run(
        [sys.executable, "-m", "pylint", "--output-format=json2", "--score=n",
         "--persistent=n", f"--disable={','.join(PYLINT_DISABLE)}", str(path)],
        capture_output=True, text=True)
    # exit code != 0 = messaggi trovati (normale); serve comunque un JSON valido
    try:
        msgs = json.loads(p.stdout).get("messages", [])
    except json.JSONDecodeError:
        return {"pylint_error_msg": (p.stderr or p.stdout).strip()[-200:]}
    cat = Counter(m["type"] for m in msgs)
    sym = Counter(f"{m['messageId']}:{m['symbol']}" for m in msgs)
    return {
        "pylint_convention": cat["convention"],
        "pylint_refactor": cat["refactor"],
        "pylint_warning": cat["warning"],
        "pylint_error": cat["error"] + cat["fatal"],
        "pylint_symbols": ";".join(f"{k}x{v}" for k, v in sorted(sym.items())),
    }


def bandit_metrics(path: Path) -> dict:
    p = subprocess.run([sys.executable, "-m", "bandit", "-q", "-f", "json", str(path)],
                       capture_output=True, text=True)
    # exit code 1 = issue trovate (normale); serve comunque un JSON valido
    try:
        report = json.loads(p.stdout)
    except json.JSONDecodeError:
        return {"bandit_error": (p.stderr or p.stdout).strip()[-200:]}
    issues = report.get("results", [])
    sev = [i["issue_severity"] for i in issues]
    return {
        "bandit_high": sev.count("HIGH"),
        "bandit_medium": sev.count("MEDIUM"),
        "bandit_low": sev.count("LOW"),
        "bandit_ids": ";".join(sorted({f"{i['test_id']}:{i['issue_severity'][0]}" for i in issues})),
        "bandit_error": "; ".join(e.get("reason", "") for e in report.get("errors", [])) or None,
    }


def compute(path: Path) -> dict:
    out = dict(EMPTY)
    code = path.read_text(encoding="utf-8")
    out.update(radon_metrics(code))
    out.update(cognitive_metrics(code))
    out.update(pylint_metrics(path))
    out.update(bandit_metrics(path))
    return out
