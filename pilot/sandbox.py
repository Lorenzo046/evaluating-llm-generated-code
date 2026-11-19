"""Esecuzione isolata dell'harness: Docker (default) o processo locale (solo per debug)."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

HARNESS = Path(__file__).with_name("harness.py")


def _parse(stdout: str) -> dict:
    lines = [l for l in (stdout or "").strip().splitlines() if l.strip()]
    if not lines:
        raise ValueError("nessun output dall'harness")
    return json.loads(lines[-1])


def require_docker(image: str) -> None:
    """Da chiamare prima di una valutazione: se Docker non risponde, o l'immagine manca, si ferma subito.
    Altrimenti ogni campione verrebbe registrato come errore della sandbox e andrebbe rivalutato."""
    if not shutil.which("docker"):
        raise SystemExit("Docker non trovato nel PATH. Installa o avvia Docker Desktop e riprova.")
    try:
        p = subprocess.run(["docker", "info", "--format", "{{.ServerVersion}}"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    except subprocess.TimeoutExpired:
        p = None
    if p is None or p.returncode != 0 or not p.stdout.strip():
        detail = "nessuna risposta entro 30 s" if p is None else (p.stderr.strip().splitlines() or ["?"])[-1]
        raise SystemExit(f"Docker non risponde ({detail}).\n"
                         "Avvia Docker Desktop, aspetta che sia pronto (`docker info` funziona) e rilancia "
                         "lo stesso comando: nessun campione è stato valutato.")
    q = subprocess.run(["docker", "image", "inspect", "--format", "{{.Id}}", image],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    if q.returncode != 0:
        raise SystemExit(f"L'immagine Docker '{image}' non esiste: costruiscila prima (vedi README) e rilancia.")


def docker_info(image: str) -> dict:
    def run(args):
        try:
            return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30).stdout.strip()
        except Exception as e:  # noqa: BLE001
            return f"errore: {e}"
    return {
        "docker_server_version": run(["docker", "version", "--format", "{{.Server.Version}}"]),
        "image": image,
        "image_id": run(["docker", "image", "inspect", "--format", "{{.Id}}", image]),
        "image_repo_digests": run(["docker", "image", "inspect", "--format", "{{json .RepoDigests}}", image]),
    }


def run_docker(task_dir: Path, sb: dict, harness: Path = HARNESS) -> dict:
    name = f"pilot-{uuid.uuid4().hex[:12]}"
    cmd = [
        "docker", "run", "--rm", "--name", name,
        "--network", "none",                     # nessun accesso alla rete
        "--read-only", "--tmpfs", "/tmp:rw,size=64m",
        "--memory", sb["memory"], "--memory-swap", sb["memory"],
        "--cpus", str(sb["cpus"]), "--pids-limit", "64",
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
        "--user", "65534:65534",                 # utente nobody
        "-e", "PYTHONDONTWRITEBYTECODE=1", "-e", "PYTHONHASHSEED=0",
        "-v", f"{task_dir.resolve()}:/work:ro",
        "-v", f"{harness.resolve()}:/harness/harness.py:ro",
        "-w", "/tmp",
        sb["image"], "python", "-I", "/harness/harness.py", "/work",
    ]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=sb["task_timeout_s"])
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", name], capture_output=True)
        return {"sandbox_error": f"timeout complessivo del task ({sb['task_timeout_s']}s)"}
    if p.returncode != 0:
        return {"sandbox_error": f"exit {p.returncode}: {p.stderr.strip()[-400:]}"}
    try:
        return _parse(p.stdout)
    except ValueError as e:
        return {"sandbox_error": f"output non valido: {e}; stderr: {p.stderr[-300:]}"}


def run_local(task_dir: Path, sb: dict, harness: Path = HARNESS) -> dict:
    """NON isolato: il codice generato gira con i permessi dell'utente. Solo per debug."""
    try:
        p = subprocess.run([sys.executable, "-I", str(harness), str(task_dir.resolve())],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=sb["task_timeout_s"],
                           cwd=str(task_dir))
    except subprocess.TimeoutExpired:
        return {"sandbox_error": f"timeout complessivo del task ({sb['task_timeout_s']}s)"}
    if p.returncode != 0:
        return {"sandbox_error": f"exit {p.returncode}: {p.stderr.strip()[-400:]}"}
    return _parse(p.stdout)


def evaluate(task_dir: Path, sb: dict, harness: Path = HARNESS) -> dict:
    """harness: lo script da eseguire nella sandbox (default: i test HumanEval+; vedi examples_harness.py)."""
    if sb["backend"] == "docker":
        if not shutil.which("docker"):
            raise SystemExit("Docker non trovato. Avvia Docker Desktop o usa --unsafe-local (sconsigliato).")
        return run_docker(task_dir, sb, harness)
    if sb["backend"] == "local":
        return run_local(task_dir, sb, harness)
    raise ValueError(sb["backend"])
