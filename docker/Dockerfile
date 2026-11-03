# Immagine minimale per eseguire il codice generato in isolamento.
# Solo l'interprete Python: nessun pacchetto extra, nessuna rete a runtime
# (--network none in sandbox.py). L'harness viene montato in sola lettura.
#
# Per la massima riproducibilità, dopo il primo build sostituisci il tag con il digest:
#   docker image inspect python:3.14-slim --format "{{index .RepoDigests 0}}"
#   FROM python:3.14-slim@sha256:<digest>
FROM python:3.14-slim@sha256:a2b82f3c48559aa0a8446d9af49826b6e2b2016f4cd2afabfe6013ec53729170

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONHASHSEED=0 \
    PYTHONUNBUFFERED=1

WORKDIR /tmp
USER 65534:65534
