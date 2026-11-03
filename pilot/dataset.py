"""Download verificato di HumanEval+ e selezione riproducibile dei problemi."""
from __future__ import annotations

import gzip
import hashlib
import json
import random
import urllib.request
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(cfg: dict, data_dir: Path) -> Path:
    data_dir.mkdir(parents=True, exist_ok=True)
    path = data_dir / f"HumanEvalPlus-{cfg['version']}.jsonl.gz"
    if not path.exists():
        print(f"Scarico {cfg['url']}")
        tmp = path.with_suffix(".part")
        urllib.request.urlretrieve(cfg["url"], tmp)
        tmp.replace(path)
    digest = sha256_file(path)
    if cfg.get("sha256") and digest != cfg["sha256"]:
        raise SystemExit(f"SHA-256 del dataset non corrisponde!\n atteso {cfg['sha256']}\n trovato {digest}")
    return path


def load(path: Path) -> dict[str, dict]:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    return {r["task_id"]: r for r in rows}


def select(tasks: dict[str, dict], cfg: dict) -> list[str]:
    """Campione casuale con seme fisso, escludendo i task che EvalPlus valuta con oracoli
    speciali (non confrontabili per uguaglianza di output)."""
    if cfg.get("task_ids"):
        return list(cfg["task_ids"])
    pool = sorted((t for t in tasks if t not in set(cfg.get("exclude", []))),
                  key=lambda t: int(t.split("/")[1]))
    rng = random.Random(cfg["seed"])
    chosen = rng.sample(pool, cfg["n_tasks"])
    return sorted(chosen, key=lambda t: int(t.split("/")[1]))
