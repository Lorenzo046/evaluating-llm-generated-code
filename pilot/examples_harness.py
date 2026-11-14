"""Esegue gli esempi della docstring sul codice candidato — gira DENTRO la sandbox (container Docker).

  python -I examples_harness.py <dir>

<dir> contiene:
  spec.json      {entry_point, examples: [{kind, source, want, line}], per_example_timeout_s}
  candidate.py   il file scritto dal modello

Usa solo la libreria standard. Stampa su stdout UN oggetto JSON:
  {load_error, n, passed, results: [{i, kind, line, status, expected, got}], seconds}
status ∈ pass | fail | error | timeout. Con compare = value si confronta il valore restituito con il
letterale atteso (`==`); con compare = text vale la semantica doctest (confronto dell'output stampato).
"""
from __future__ import annotations

import ast
import contextlib
import doctest
import io
import json
import os
import signal
import sys
import time
import traceback

LIMIT = 300


class ExampleTimeout(Exception):
    pass


def _alarm(signum, frame):
    raise ExampleTimeout()


def _short(s: str) -> str:
    s = s.rstrip("\n")
    return s if len(s) <= LIMIT else s[:LIMIT] + "...<truncated>"


def run_doctest(ex: dict, globs: dict) -> tuple[str, str]:
    """Un solo esempio doctest: ritorna (status, got)."""
    example = doctest.Example(ex["source"] + "\n", ex["want"] + "\n" if ex["want"] else "")
    test = doctest.DocTest([example], globs, "example", None, 0, None)
    runner = doctest.DocTestRunner(verbose=False)
    out = io.StringIO()
    got = {}
    orig = runner.report_failure, runner.report_unexpected_exception

    def failure(o, t, e, g):
        got["status"], got["got"] = "fail", g

    def unexpected(o, t, e, exc_info):
        got["status"] = "error"
        got["got"] = "".join(traceback.format_exception_only(exc_info[0], exc_info[1])).strip()

    runner.report_failure, runner.report_unexpected_exception = failure, unexpected
    try:
        runner.run(test, out=out.write, clear_globs=False)
    finally:
        runner.report_failure, runner.report_unexpected_exception = orig
    return got.get("status", "pass"), got.get("got", "")


def run_value(ex: dict, globs: dict) -> tuple[str, str]:
    expected = ast.literal_eval(ex["want"])
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            got = eval(compile(ex["source"], "<example>", "eval"), globs)  # noqa: S307
        except ExampleTimeout:
            raise
        except BaseException as e:  # noqa: BLE001
            return "error", f"{type(e).__name__}: {e}"
    return ("pass" if got == expected else "fail"), repr(got)


def main(d: str) -> dict:
    t0 = time.time()
    spec = json.load(open(os.path.join(d, "spec.json"), encoding="utf-8"))
    timeout = float(spec.get("per_example_timeout_s", 5))
    out = {"load_error": None, "n": len(spec["examples"]), "passed": 0, "results": []}
    signal.signal(signal.SIGALRM, _alarm)
    globs = {"__name__": "candidate"}
    try:
        src = open(os.path.join(d, "candidate.py"), encoding="utf-8").read()
        signal.setitimer(signal.ITIMER_REAL, timeout)
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src, "candidate.py", "exec"), globs)  # noqa: S102
        signal.setitimer(signal.ITIMER_REAL, 0)
        if not callable(globs.get(spec["entry_point"])):
            out["load_error"] = f"NameError: function '{spec['entry_point']}' is not defined"
    except ExampleTimeout:
        out["load_error"] = f"Timeout: importing the file took more than {timeout:g}s"
    except BaseException as e:  # noqa: BLE001
        signal.setitimer(signal.ITIMER_REAL, 0)
        out["load_error"] = _short("".join(traceback.format_exception_only(type(e), e)).strip())
    if out["load_error"] is None:
        for i, ex in enumerate(spec["examples"], 1):
            try:
                signal.setitimer(signal.ITIMER_REAL, timeout)
                status, got = (run_value if ex.get("compare") == "value" else run_doctest)(ex, globs)
            except ExampleTimeout:
                status, got = "timeout", f"no result after {timeout:g}s"
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
            out["passed"] += status == "pass"
            out["results"].append({"i": i, "kind": ex["kind"], "line": ex["line"], "status": status,
                                   "expected": _short(ex["want"]), "got": _short(got)})
    out["seconds"] = round(time.time() - t0, 3)
    return out


if __name__ == "__main__":
    res = main(sys.argv[1])
    sys.stdout = sys.__stdout__
    print(json.dumps(res, ensure_ascii=False))
