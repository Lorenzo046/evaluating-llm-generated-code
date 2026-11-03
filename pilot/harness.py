"""Harness di esecuzione dei test — gira DENTRO la sandbox (container Docker).

Usa solo la libreria standard. Due ruoli nello stesso file:

  python -I harness.py <task_dir>                -> processo "parent" (fidato)
  python -I harness.py --child <task_dir> <start> -> processo "child" (esegue codice NON fidato)

Il parent:
  1. carica la soluzione canonica (dataset, fidata) e calcola gli output attesi;
  2. avvia un child che carica il codice candidato ed esegue gli input uno alla volta,
     restituendo ogni output serializzato su una pipe dedicata;
  3. confronta output e atteso, applica un timeout per singolo input (se scade, uccide
     il child e lo riavvia dall'input successivo);
  4. stampa su stdout UN solo oggetto JSON con l'esito.

Il codice candidato non vede mai gli output attesi e non può scrivere sullo stdout
del parent (stdout/stderr del child sono rediretti su devnull).

task_dir deve contenere:
  task.json      {entry_point, atol, base_input, plus_input, per_input_timeout_s, load_timeout_s}
  canonical.py   prompt + canonical_solution del dataset
  candidate.py   codice generato (già estratto/sanificato)
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import os
import pickle
import queue
import struct
import subprocess
import sys
import threading
import time

MAX_ABNORMAL = 3          # dopo N timeout/crash del processo gli input restanti sono "skipped"
REPR_LIMIT = 300
FLOAT_DIGITS = 6          # arrotondamento dei float prima dell'impronta (coerente con la tolleranza)
DIGEST_LEN = 12           # caratteri esadecimali dell'impronta (48 bit: collisioni trascurabili)
STATUS_CODE = {"pass": "P", "fail": "F", "error": "E", "timeout": "T", "skipped": "S"}


# --------------------------------------------------------------------------- utilità
def short_repr(x) -> str:
    try:
        r = repr(x)
    except Exception as e:  # noqa: BLE001
        r = f"<repr fallito: {type(e).__name__}>"
    return r if len(r) <= REPR_LIMIT else r[:REPR_LIMIT] + "...<troncato>"


def _normalize(x):
    """Forma canonica di un output, così che due output 'uguali' abbiano la stessa impronta.
    Float arrotondati, insiemi e dizionari ordinati, oggetti sconosciuti ridotti al nome del tipo
    (la loro repr può contenere indirizzi di memoria, diversi a ogni esecuzione)."""
    if isinstance(x, bool) or x is None or isinstance(x, (int, str, bytes)):
        return x
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            return ("float", repr(x))
        return round(x, FLOAT_DIGITS)
    if isinstance(x, list):
        return [_normalize(i) for i in x]
    if isinstance(x, tuple):
        return ("tuple", [_normalize(i) for i in x])
    if isinstance(x, (set, frozenset)):
        return ("set", sorted((_normalize(i) for i in x), key=repr))
    if isinstance(x, dict):
        return ("dict", sorted(((repr(_normalize(k)), _normalize(v)) for k, v in x.items()),
                               key=lambda kv: kv[0]))
    return ("obj", type(x).__name__)


def digest(x) -> str:
    """Impronta breve e deterministica di un output (per confrontare output tra modelli
    senza salvarli per intero: alcuni sono liste di un milione di elementi)."""
    try:
        data = pickle.dumps(_normalize(x), protocol=4)
    except Exception:  # noqa: BLE001
        data = repr(type(x)).encode()
    return hashlib.sha256(data).hexdigest()[:DIGEST_LEN]


def load_module(path: str, name: str) -> dict:
    with open(path, encoding="utf-8") as f:
        src = f.read()
    ns: dict = {"__name__": name}
    exec(compile(src, path, "exec"), ns)  # noqa: S102
    return ns


def is_floats(x) -> bool:
    if isinstance(x, float):
        return True
    if isinstance(x, (list, tuple)) and x:
        return all(isinstance(i, float) for i in x)
    return False


def outputs_equal(exp, out, atol: float) -> bool:
    """Confronto in stile EvalPlus: tolleranza solo per float/liste di float."""
    if is_floats(exp):
        tol = atol if atol else 1e-6
        if isinstance(exp, float):
            exp_l, out_l = [exp], [out]
        else:
            exp_l, out_l = list(exp), out
        try:
            if len(exp_l) != len(out_l):
                return False
            return all(
                isinstance(o, (int, float)) and not isinstance(o, bool)
                and math.isclose(e, o, rel_tol=1e-7, abs_tol=tol)
                for e, o in zip(exp_l, out_l)
            )
        except TypeError:
            return False
    try:
        return bool(exp == out)
    except Exception:  # noqa: BLE001
        return False


# --------------------------------------------------------------------------- child
def child_main(task_dir: str, start: int) -> None:
    # Canale risultati = stdout originale; poi stdout/stderr -> devnull,
    # così le print del codice candidato non corrompono il protocollo.
    res_fd = os.dup(1)
    devnull = os.open(os.devnull, os.O_WRONLY)
    os.dup2(devnull, 1)
    os.dup2(devnull, 2)
    out = os.fdopen(res_fd, "wb", buffering=0)

    def send(obj) -> None:
        data = pickle.dumps(obj, protocol=4)
        out.write(struct.pack(">I", len(data)) + data)

    with open(os.path.join(task_dir, "task.json"), encoding="utf-8") as f:
        task = json.load(f)
    inputs = task["base_input"] + task["plus_input"]

    try:
        ns = load_module(os.path.join(task_dir, "candidate.py"), "candidate")
        fn = ns[task["entry_point"]]
    except BaseException as e:  # noqa: BLE001  (anche SystemExit)
        send(("load_error", f"{type(e).__name__}: {str(e)[:200]}"))
        return
    send(("ready", None))

    for i in range(start, len(inputs)):
        args = copy.deepcopy(inputs[i])
        try:
            result = fn(*args)
        except BaseException as e:  # noqa: BLE001
            send((i, "error", f"{type(e).__name__}: {str(e)[:200]}"))
            continue
        try:
            payload = pickle.dumps(result, protocol=4)
            send((i, "ok", payload))
        except BaseException as e:  # noqa: BLE001
            send((i, "unpicklable", f"{type(result).__name__}: {e}"[:200]))


# --------------------------------------------------------------------------- parent
class Child:
    def __init__(self, task_dir: str, start: int):
        self.proc = subprocess.Popen(
            [sys.executable, "-I", os.path.abspath(__file__), "--child", task_dir, str(start)],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        )
        self.q: queue.Queue = queue.Queue()
        threading.Thread(target=self._reader, daemon=True).start()

    def _reader(self) -> None:
        f = self.proc.stdout
        try:
            while True:
                hdr = f.read(4)
                if len(hdr) < 4:
                    break
                (n,) = struct.unpack(">I", hdr)
                self.q.put(("msg", pickle.loads(f.read(n))))
        except Exception:  # noqa: BLE001
            pass
        self.q.put(("eof", None))

    def get(self, timeout: float):
        try:
            return self.q.get(timeout=timeout)
        except queue.Empty:
            return ("timeout", None)

    def kill(self) -> None:
        if self.proc.poll() is None:
            self.proc.kill()
        self.proc.wait()


def parent_main(task_dir: str) -> dict:
    t0 = time.time()
    with open(os.path.join(task_dir, "task.json"), encoding="utf-8") as f:
        task = json.load(f)
    entry, atol = task["entry_point"], task.get("atol") or 0
    inputs = task["base_input"] + task["plus_input"]
    n_base = len(task["base_input"])
    base_timeout = float(task.get("per_input_timeout_s", 2.0))
    load_timeout = float(task.get("load_timeout_s", 10.0))

    # 1) output attesi dalla soluzione canonica (codice fidato)
    canon = load_module(os.path.join(task_dir, "canonical.py"), "canonical")[entry]
    expected, limits = [], []
    for args in inputs:
        s = time.perf_counter()
        expected.append(canon(*copy.deepcopy(args)))
        limits.append(max(base_timeout, 20 * (time.perf_counter() - s)))

    exp_digest = [digest(e) for e in expected]

    # 2) esecuzione del candidato
    status = [None] * len(inputs)      # pass | fail | error | timeout | skipped
    detail = [None] * len(inputs)
    got_digest = [None] * len(inputs)  # impronta dell'output del candidato, per ogni input
    load_error = None
    n_timeouts = 0
    i = 0
    while i < len(inputs):
        child = Child(task_dir, i)
        kind, msg = child.get(load_timeout)
        if kind != "msg" or msg[0] != "ready":
            child.kill()
            if kind == "msg" and msg[0] == "load_error":
                load_error = msg[1]
            elif kind == "timeout":
                load_error = "LoadTimeout: il modulo non si carica entro il limite"
            else:
                load_error = "LoadCrash: il processo è terminato durante il caricamento"
            break
        restart = False
        while i < len(inputs):
            kind, msg = child.get(limits[i])
            if kind == "timeout":
                status[i], detail[i] = "timeout", f"> {limits[i]:.2f}s"
                n_timeouts += 1
                i += 1
                restart = True
                break
            if kind == "eof":  # il child è morto (os._exit, segfault, OOM...)
                status[i], detail[i] = "error", f"ProcessDied: exit code {child.proc.poll()}"
                n_timeouts += 1
                i += 1
                restart = True
                break
            idx, st, payload = msg
            if st == "ok":
                try:
                    got = pickle.loads(payload)
                except Exception as e:  # noqa: BLE001
                    status[idx], detail[idx] = "fail", f"output non deserializzabile ({type(e).__name__})"
                else:
                    got_digest[idx] = digest(got)
                    if outputs_equal(expected[idx], got, atol):
                        status[idx] = "pass"
                    else:
                        status[idx], detail[idx] = "fail", short_repr(got)
            elif st == "unpicklable":
                status[idx], detail[idx] = "fail", f"output non serializzabile: {payload}"
            else:
                status[idx], detail[idx] = "error", payload
            i = idx + 1
        child.kill()
        if restart and n_timeouts >= MAX_ABNORMAL:
            for j in range(i, len(inputs)):
                status[j], detail[j] = "skipped", "saltato dopo troppi timeout/crash"
            break

    if load_error:
        status = ["error"] * len(inputs)

    base_passed = sum(s == "pass" for s in status[:n_base])
    plus_passed = sum(s == "pass" for s in status[n_base:])
    first = next((k for k, s in enumerate(status) if s != "pass"), None)
    counts = {k: status.count(k) for k in ("pass", "fail", "error", "timeout", "skipped")}
    error_types: dict = {}
    for s, d in zip(status, detail):
        if s == "error" and d:
            t = d.split(":")[0]
            error_types[t] = error_types.get(t, 0) + 1

    res = {
        "load_error": load_error,
        "n_base": n_base, "base_passed": base_passed,
        "n_plus": len(inputs) - n_base, "plus_passed": plus_passed,
        "counts": counts, "error_types": error_types,
        "eval_seconds": round(time.time() - t0, 3),
        "first_fail": None,
        # Una voce per input, nello stesso ordine di base_input + plus_input:
        #   [esito, impronta dell'output ottenuto, impronta dell'output atteso]
        # esito: P=pass F=fail E=error T=timeout S=skipped. Per E, al posto dell'impronta
        # c'è il tipo di eccezione. Serve a confrontare gli output di modelli diversi (RQ4)
        # e a riconoscere fallimenti con lo stesso output sbagliato (RQ3).
        "per_input": [
            [STATUS_CODE.get(s, "?"),
             (d.split(":")[0] if s == "error" and d else got_digest[k]),
             exp_digest[k]]
            for k, (s, d) in enumerate(zip(status, detail))
        ],
    }
    if first is not None:
        res["first_fail"] = {
            "index": first,
            "in_base": first < n_base,
            "status": status[first],
            "input": short_repr(inputs[first]),
            "expected": short_repr(expected[first]),
            "got_or_error": load_error or detail[first],
        }
    return res


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--child":
        child_main(sys.argv[2], int(sys.argv[3]))
    else:
        print(json.dumps(parent_main(sys.argv[1])))
