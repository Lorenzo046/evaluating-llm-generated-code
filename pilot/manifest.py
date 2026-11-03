"""Registro di riproducibilità: versioni di sistema, pacchetti, modelli, dataset, sandbox."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import platform
import subprocess
import sys
from importlib import metadata
from pathlib import Path


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


TRACKED_PACKAGES = ("radon", "bandit", "pylint", "astroid", "cognitive_complexity", "openpyxl")


def package_versions() -> dict:
    pkgs = {}
    for p in TRACKED_PACKAGES:
        try:
            pkgs[p] = metadata.version(p)
        except metadata.PackageNotFoundError:
            pkgs[p] = None
    return pkgs


def env_snapshot(run_dir: Path) -> dict:
    freeze = subprocess.run([sys.executable, "-m", "pip", "freeze", "--all"],
                            capture_output=True, text=True).stdout
    (run_dir / "pip-freeze.txt").write_text(freeze, encoding="utf-8")
    pkgs = package_versions()
    return {
        "python": sys.version,
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "packages": pkgs,
        "pip_freeze_sha256": hashlib.sha256(freeze.encode()).hexdigest(),
    }


def update(run_dir: Path, section: str, data) -> None:
    path = run_dir / "manifest.json"
    m = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    m[section] = data
    m.setdefault("history", []).append({"section": section, "at": now()})
    path.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")


def read(run_dir: Path) -> dict:
    path = run_dir / "manifest.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
