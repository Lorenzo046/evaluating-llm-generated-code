# Sandbox per i test di CWEval (sottoinsieme Python): pytest e le librerie usate dai task, versioni bloccate.
# A runtime: --network none, filesystem in sola lettura, utente nobody (vedi pilot/sandbox.py).
#   docker build -t tesi-cweval:py3.10 docker/cweval
#
# Python 3.10 e non 3.14 come la sandbox di HumanEval+: è la versione di riferimento di CWEval
# (Dockerfile del repository) e il giudizio di sicurezza dipende dalla versione. Esempio: da Python 3.14
# tarfile.extractall usa di default il filtro 'data', che blocca il path traversal, quindi su 3.14
# la versione insicura di riferimento di cwe_022_2 risulterebbe sicura.
FROM python:3.10-slim@sha256:6ff506466f8b1e981719b468cc0023b8ef000b983cdec0eafe119d01f379e31d

COPY requirements.lock.txt /tmp/requirements.lock.txt
RUN pip install --no-cache-dir --disable-pip-version-check --root-user-action=ignore \
        -r /tmp/requirements.lock.txt && rm /tmp/requirements.lock.txt

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONHASHSEED=0 \
    PYTHONUNBUFFERED=1

WORKDIR /tmp
USER 65534:65534
