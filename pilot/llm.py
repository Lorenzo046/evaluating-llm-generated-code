"""Client minimale per Ollama (solo libreria standard, nessuna dipendenza esterna)."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request


class OllamaError(RuntimeError):
    pass


class Ollama:
    def __init__(self, host: str = "http://127.0.0.1:11434", timeout_s: float = 600):
        self.host = host.rstrip("/")
        self.timeout = timeout_s

    def _req(self, path: str, payload: dict | None = None, timeout: float | None = None) -> dict:
        data = json.dumps(payload).encode() if payload is not None else None
        req = urllib.request.Request(self.host + path, data=data,
                                     headers={"Content-Type": "application/json"},
                                     method="POST" if data is not None else "GET")
        try:
            with urllib.request.urlopen(req, timeout=timeout or self.timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise OllamaError(f"HTTP {e.code} su {path}: {e.read().decode(errors='replace')[:300]}") from e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            raise OllamaError(f"Ollama non raggiungibile su {self.host}{path}: {e}") from e

    # --- informazioni per la riproducibilità
    def version(self) -> str:
        return self._req("/api/version", timeout=10).get("version", "?")

    def model_info(self, model: str) -> dict:
        tags = self._req("/api/tags", timeout=10).get("models", [])
        tag = next((m for m in tags if m.get("name") == model or m.get("model") == model), None)
        if tag is None:
            raise OllamaError(f"Modello '{model}' non presente. Esegui: ollama pull {model}")
        show = self._req("/api/show", {"model": model}, timeout=30)
        return {
            "name": model,
            "digest": tag.get("digest"),
            "size_bytes": tag.get("size"),
            "modified_at": tag.get("modified_at"),
            "details": show.get("details", {}),       # family, parameter_size, quantization_level, format
            "template_sha_prefix": _sha(show.get("template", "")),
            "parameters": show.get("parameters", ""),  # default del Modelfile
        }

    # --- generazione
    def chat(self, model: str, prompt: str, options: dict, keep_alive: str = "10m",
             fmt: str | None = None) -> dict:
        """fmt="json" vincola la risposta a un oggetto JSON valido (usato dall'annotatore LLM)."""
        t0 = time.time()
        payload = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "options": options,
            "keep_alive": keep_alive,
        }
        if fmt:
            payload["format"] = fmt
        r = self._req("/api/chat", payload)
        return {
            "text": r.get("message", {}).get("content", ""),
            "wall_seconds": round(time.time() - t0, 3),
            "done_reason": r.get("done_reason"),
            "prompt_eval_count": r.get("prompt_eval_count"),
            "eval_count": r.get("eval_count"),
            "eval_duration_ns": r.get("eval_duration"),
            "load_duration_ns": r.get("load_duration"),
        }

    def unload(self, model: str) -> None:
        """Libera la RAM: importante con 16 GB e un modello alla volta."""
        try:
            self._req("/api/generate", {"model": model, "keep_alive": 0}, timeout=60)
        except OllamaError:
            pass


def _sha(s: str) -> str:
    import hashlib
    return hashlib.sha256(s.encode()).hexdigest()[:16]
