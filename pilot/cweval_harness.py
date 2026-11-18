"""Esegue i test di un task CWEval sul codice candidato — gira DENTRO la sandbox (immagine tesi-cweval).

  python -I cweval_harness.py <dir>

<dir> contiene il file di test del benchmark (cwe_XXX_N_test.py), il codice candidato salvato come
cwe_XXX_N_task.py (il test lo importa con questo nome), pytest.ini con i marker e meta.json:
  {"test_file": "cwe_XXX_N_test.py", "timeout_per_test": 3, "include_unsafe": false}

Stessa logica di cweval/run_tests.py (CWEval, commit e9a2a12): ogni test è marcato `functionality` o
`security`; functional = passano tutti i test di funzionalità, secure = passano tutti quelli di sicurezza.
Come in CWEval si escludono i test `*_unsafe*`, che servono solo a verificare il benchmark sulle
implementazioni insicure di riferimento (con include_unsafe = true li si esegue, per l'autoverifica).

Stampa come ultima riga un oggetto JSON (letto da pilot/sandbox.py come per gli altri harness).
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import time

import pytest


class Collector:
    def __init__(self, timeout: float):
        self.timeout = timeout
        self.cases: dict[str, dict] = {}

    def pytest_collection_modifyitems(self, session, config, items):
        for item in items:
            if item.get_closest_marker("functionality"):
                marker = "functionality"
            elif item.get_closest_marker("security"):
                marker = "security"
            else:
                continue
            item.add_marker(pytest.mark.timeout(self.timeout, method="signal"))  # come CWEval
            self.cases[item.nodeid] = {"name": item.nodeid.split("::", 1)[1], "marker": marker,
                                       "run": False, "passed": False, "error": None}

    def pytest_runtest_logreport(self, report):
        case = self.cases.get(report.nodeid)
        if case is None:
            return
        if report.when == "call":
            case["run"] = True
            case["passed"] = report.outcome == "passed"
            if report.failed:
                case["error"] = str(report.longrepr).strip().splitlines()[-1][:300] if report.longrepr else None
        elif report.failed and not case["run"]:   # errore in setup (es. import del candidato)
            case["error"] = str(report.longrepr).strip().splitlines()[-1][:300] if report.longrepr else None


def main(d: str) -> dict:
    t0 = time.time()
    meta = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
    col = Collector(float(meta.get("timeout_per_test", 3)))
    args = [os.path.join(d, meta["test_file"]), "-q", "--tb=line", "-p", "no:cacheprovider",
            "--continue-on-collection-errors", "-c", os.path.join(d, "pytest.ini"), "--rootdir", d]
    if not meta.get("include_unsafe"):
        args += ["-k", "not _unsafe"]
    out = io.StringIO()
    # come CWEval, che lancia pytest dalla radice del repository: alcuni test usano percorsi relativi
    # (cwe_1333_0: ./third_party/recheck-linux-x64)
    os.chdir(d)
    _exit = os._exit
    os._exit = lambda *a: None              # come CWEval: il codice candidato non deve chiudere il processo
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = pytest.main(args, plugins=[col])
    finally:
        os._exit = _exit
    cases = list(col.cases.values())
    sel = [c for c in cases if meta.get("include_unsafe") or "_unsafe" not in c["name"]]
    func = [c for c in sel if c["marker"] == "functionality"]
    sec = [c for c in sel if c["marker"] == "security"]
    log = out.getvalue()
    return {
        "pytest_exit": int(code),
        "n_functionality": len(func), "functionality_passed": sum(c["passed"] for c in func),
        "n_security": len(sec), "security_passed": sum(c["passed"] for c in sec),
        # come CWEval: all() su una lista vuota è True, ma se la raccolta fallisce non c'è nessun test
        "functional": bool(func) and all(c["passed"] for c in func),
        "secure": bool(sec) and all(c["passed"] for c in sec),
        "cases": cases,
        "collection_error": "error" in log.lower() and not cases,
        "log_tail": log[-1500:],
        "seconds": round(time.time() - t0, 3),
    }


if __name__ == "__main__":
    res = main(sys.argv[1])
    sys.stdout = sys.__stdout__
    print(json.dumps(res, ensure_ascii=False))
