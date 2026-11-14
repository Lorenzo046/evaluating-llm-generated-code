"""Esempi contenuti nella docstring del requisito (solo il prompt: mai test HumanEval+ né soluzione canonica).

Due formati riconosciuti:
  doctest  righe `>>> chiamata` seguite dall'output atteso (sintassi doctest standard);
  prosa    righe con una chiamata esplicita della funzione: `f(x) == y`, `f(x) ➞ y`, `f(x) => y`,
           `f(x) -> y`, `f(x) returns y`, `f(x)  # => y`; diventano il confronto `f(x) == y` solo se
           argomenti e valore atteso sono letterali Python (unica normalizzazione: true/false/none).

Tutto il resto (es. "For lst = [1,2,3] the output should be 14") non è eseguibile e resta fuori.
Questo modulo fa solo analisi statica: non esegue niente.
"""
from __future__ import annotations

import ast
import doctest
import re

# separatori tra chiamata e valore atteso negli esempi in prosa, dal più lungo al più corto
LOWER_CONSTANTS = {"true": "True", "false": "False", "none": "None"}
PROSE_SEPS = ("should return", "returns", "return", "--->", "-->", "==>", "==", "➞", "=>", "->", "→", "=")


def docstring_of(prompt: str, entry_point: str) -> str:
    """Docstring della funzione entry_point; se il prompt non si analizza, tutto il prompt."""
    try:
        tree = ast.parse(prompt + "    pass\n")
    except SyntaxError:
        return prompt
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == entry_point:
            return ast.get_docstring(n, clean=True) or ""
    return ""


def _call_span(line: str, entry_point: str) -> tuple[int, int] | None:
    """(inizio, fine) della prima chiamata `entry_point(...)` con parentesi bilanciate."""
    m = re.search(rf"(?<![\w.]){re.escape(entry_point)}\s*\(", line)
    if not m:
        return None
    depth, i, quote = 0, m.end() - 1, None
    while i < len(line):
        c = line[i]
        if quote:
            if c == "\\":
                i += 1
            elif c == quote:
                quote = None
        elif c in "\"'":
            quote = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
            if depth == 0:
                return m.start(), i + 1
        i += 1
    return None


def _is_literal(src: str) -> bool:
    try:
        ast.literal_eval(src)
        return True
    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
        return False


def _literal_call(src: str, entry_point: str) -> bool:
    """La chiamata ha solo argomenti letterali (niente variabili, niente codice)?"""
    try:
        node = ast.parse(src, mode="eval").body
    except SyntaxError:
        return False
    return (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == entry_point
            and all(_is_literal(ast.unparse(a)) for a in node.args)
            and all(k.arg and _is_literal(ast.unparse(k.value)) for k in node.keywords))


def _prose_example(line: str, entry_point: str) -> tuple[dict | None, bool]:
    """Ritorna (esempio, riga_con_chiamata). L'esempio è None se la riga non è convertibile."""
    span = _call_span(line, entry_point)
    if span is None:
        return None, False
    call = line[span[0]:span[1]]
    rest = line[span[1]:].strip().lstrip("#").strip()   # anche `f(x)  # => y`
    for sep in PROSE_SEPS:
        if rest.lower().startswith(sep):
            want = rest[len(sep):].strip()
            break
    else:
        return None, True
    want = re.sub(r"\s+#.*$", "", want).strip()   # commento finale
    want = want.rstrip(",;")
    if want.endswith(".") and not _is_literal(want):
        want = want[:-1].rstrip()                 # punto fermo della frase
    want = LOWER_CONSTANTS.get(want, want)         # `=> true` scritto in stile JSON
    if not (_literal_call(call, entry_point) and want and _is_literal(want)):
        return None, True
    return {"kind": "prosa", "compare": "value", "source": call, "want": want, "line": line.strip()}, True


def _doctest_example(source: str, want: str) -> dict:
    """compare = value: si confronta il valore restituito con il letterale atteso (`"21"` e `'21'`
    sono lo stesso esito); compare = text: semantica doctest standard, confronto dell'output stampato.
    In HumanEval molti esempi sono scritti `>>> f(x) == y` senza la riga `True`: per doctest
    l'output atteso sarebbe vuoto, ma l'intento è chiaramente che il confronto valga True."""
    try:
        node = ast.parse(source, mode="eval").body
    except SyntaxError:
        node = None
    if node is not None and want == "" and isinstance(node, ast.Compare) \
            and all(isinstance(o, ast.Eq) for o in node.ops):
        return {"kind": "doctest", "compare": "value", "source": source, "want": "True",
                "line": f">>> {source.strip()}", "normalized": "eq_senza_true"}
    compare = "value" if node is not None and want and _is_literal(want) else "text"
    return {"kind": "doctest", "compare": compare, "source": source, "want": want,
            "line": f">>> {source.strip()}"}


def extract(prompt: str, entry_point: str) -> dict:
    """Esempi eseguibili della docstring + diagnostica per il censimento.

    category ∈ doctest | prosa | misto | altro_formato | nessuno
      doctest/prosa/misto  almeno un esempio eseguibile (feedback_type = doctest)
      altro_formato        la docstring cita la funzione con valori, ma in forma non convertibile
      nessuno              nessun esempio
    """
    doc = docstring_of(prompt, entry_point)
    examples, unparsed = [], []
    try:
        dt = doctest.DocTestParser().get_examples(doc)
    except ValueError:
        dt = []
    for ex in dt:
        examples.append(_doctest_example(ex.source.rstrip("\n"), ex.want.rstrip("\n")))
    doctest_lines = {ex.lineno for ex in dt}
    for i, line in enumerate(doc.splitlines()):
        if ">>>" in line or i in doctest_lines:
            continue
        ex, has_call = _prose_example(line, entry_point)
        if ex:
            examples.append(ex)
        elif has_call:
            unparsed.append(line.strip())
    kinds = {e["kind"] for e in examples}
    if kinds == {"doctest"}:
        category = "doctest"
    elif kinds == {"prosa"}:
        category = "prosa"
    elif kinds:
        category = "misto"
    elif unparsed or re.search(r"\b(examples?|output|input|should be)\b", doc, re.I):
        category = "altro_formato"
    else:
        category = "nessuno"
    return {
        "category": category,
        "feedback_type": "doctest" if examples else "solo_sintassi",
        "examples": examples,
        "n_doctest": sum(e["kind"] == "doctest" for e in examples),
        "n_prosa": sum(e["kind"] == "prosa" for e in examples),
        "unparsed_lines": unparsed,
    }
