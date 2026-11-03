# Pilota tesi — generazione di codice da requisiti (HumanEval+, modelli locali)

Pilota usa-e-getta per verificare la fattibilità dello studio empirico:
stessi requisiti → più generatori → test funzionali + metriche statiche → CSV → prima analisi.

```
pilota-tesi/
├── run_pilot.py          # CLI: prepare | selftest | generate | evaluate | analyze | all
├── annotate.py           # CLI annotazione RQ3: foglio | llm | kappa | stato
├── config.json           # configurazione del pilota (20 problemi)
├── config.main.json      # configurazione dello studio principale (161 problemi)
├── requirements.txt      # dipendenze dirette (versioni bloccate)
├── docker/Dockerfile     # immagine sandbox (solo Python, niente rete)
├── docs/codebook.md      # categorie e regole per annotare i fallimenti
├── pilot/
│   ├── dataset.py        # download HumanEval+ con verifica SHA-256, selezione con seme fisso
│   ├── llm.py            # client Ollama (solo stdlib)
│   ├── extract.py        # estrazione/sanificazione del codice dalla risposta
│   ├── harness.py        # esecuzione dei test — gira DENTRO il container
│   ├── sandbox.py        # docker run isolato (o locale, solo debug)
│   ├── static_metrics.py # radon, complessità cognitiva, pylint, Bandit
│   └── manifest.py       # registro versioni per la riproducibilità
├── data/                 # dataset scaricato (non versionato)
└── runs/<nome-run>/      # tutto ciò che produce una run
    └── annotation/       # foglio di annotazione, campione LLM, annotazioni LLM, kappa
```

### Modifiche del 3 novembre 2026

- **harness.py**: per ogni input registra esito e impronta (hash) dell'output ottenuto e di quello atteso
  (`per_input` in `result.json`). Serve a misurare il disaccordo tra modelli (RQ4) e a riconoscere fallimenti
  con lo stesso output sbagliato (RQ3). Gli esiti e i conteggi non cambiano.
- **static_metrics.py**: aggiunte complessità cognitiva (`cog_max`, `cog_total`) e code smell di pylint
  per categoria (`pylint_convention/refactor/warning/error`, `pylint_symbols`). `C0114` è escluso.
- **run_pilot.py**: `evaluate` registra nel manifest le versioni di harness, metriche e pacchetti usate
  (sezione `evaluation`); `summary.md` mostra complessità cognitiva e pylint.
- **llm.py**: opzione per chiedere risposte in formato JSON (usata dall'annotatore LLM).
- **annotate.py** e **docs/codebook.md**: nuovi, per l'annotazione dei fallimenti.

Attenzione nell'analisi: pylint conta anche messaggi causati dal requisito, non dal modello
(es. `C0103 invalid-name` per un parametro `N` imposto dalla firma, `C0301 line-too-long` per la docstring copiata).
Conviene confrontare con la soluzione di riferimento o escludere quei messaggi.

---

## 1. Prerequisiti su Windows (una volta sola)

Installa **solo** questi tre programmi, poi nient'altro di globale.

**Python 3.14** — installer da python.org (spunta *“Add python.exe to PATH”*).
Verifica in PowerShell: `py -3.14 --version`.
3.14 è la stessa versione dell'immagine sandbox: l'analisi statica (`ast`, radon) e l'esecuzione usano la stessa grammatica.

**Ollama** — installer per Windows da ollama.com. Parte in background come servizio su `http://127.0.0.1:11434`.
Verifica: `ollama --version`.
Nota: la Iris Xe non viene usata per l'inferenza; i modelli girano su CPU. Va bene, è solo più lento.

**Docker Desktop** (backend WSL2) — serve per eseguire il codice generato in isolamento.
Richiede la virtualizzazione attiva nel BIOS. Verifica: `docker run --rm hello-world`.

**RAM (16 GB): limita WSL2.** Docker Desktop di default può prendersi metà della RAM. Crea `C:\Users\<tu>\.wslconfig`:

```ini
[wsl2]
memory=4GB
processors=4
swap=2GB
```

poi `wsl --shutdown` e riavvia Docker Desktop. Le due fasi pesanti sono separate apposta:
durante `generate` puoi tenere chiuso Docker Desktop, durante `evaluate` Ollama non serve.

## 2. Ambiente del progetto (isolato)

```powershell
cd C:\percorso\pilota-tesi
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1          # se bloccato: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
python -m pip install --upgrade pip
pip install -r requirements.txt
pip freeze > requirements.lock.txt    # fotografia completa delle dipendenze, da committare
```

Tutto il resto del progetto usa solo la libreria standard (anche il client Ollama).

## 3. Immagine della sandbox

```powershell
docker build -t tesi-sandbox:py3.14 docker
docker image inspect python:3.14-slim --format "{{index .RepoDigests 0}}"
```

Copia il digest stampato nel `FROM` del Dockerfile (`FROM python:3.14-slim@sha256:...`) e rifai il build:
così l'immagine resta identica anche quando il tag `3.14-slim` viene aggiornato.

Ogni campione gira in un container usa-e-getta con: `--network none`, filesystem read-only (`/tmp` in RAM, 64 MB),
512 MB di RAM senza swap, 1 CPU, max 64 processi, nessuna capability, utente `nobody`, codice montato in sola lettura.
Dentro, l'harness esegue il codice candidato in un processo figlio separato: le sue `print` non toccano i risultati,
e un timeout per input uccide e riavvia il figlio (dopo 3 timeout/crash gli input restanti sono marcati *skipped*).

## 4. Modelli

```powershell
ollama pull qwen2.5-coder:7b-instruct      # ~4.7 GB, Q4_K_M
ollama pull codellama:7b-instruct          # ~3.8 GB, Q4_0
ollama pull deepseek-coder:6.7b-instruct   # ~3.8 GB, Q4_0
```

Un 7B quantizzato occupa ~5 GB di RAM durante l'uso; lo script ne carica uno alla volta e lo scarica a fine modello.
Se la RAM non basta, `qwen2.5-coder:1.5b-instruct` è un ripiego veloce.
I digest dei modelli finiscono automaticamente nel manifest.

Attenzione per la tesi: i tag di default hanno **quantizzazioni diverse** (qwen Q4_K_M, gli altri Q4_0).
Per un confronto pulito puoi usare tag espliciti, es. `codellama:7b-instruct-q4_K_M`, `deepseek-coder:6.7b-instruct-q4_K_M`.

## 5. Esecuzione

```powershell
python run_pilot.py prepare        # scarica e verifica il dataset, sceglie 20 problemi, registra l'ambiente
python run_pilot.py selftest       # OBBLIGATORIO la prima volta: verifica sandbox + harness
python run_pilot.py generate       # chiede il codice ai modelli (riprende se interrotto)
python run_pilot.py evaluate       # test in sandbox + radon + Bandit -> runs/pilot01/results.csv
python run_pilot.py analyze        # summary.md + failures.md
```

`selftest` fa passare per la pipeline due pseudo-modelli: la soluzione canonica (deve risultare *correct* in tutti i 20 casi)
e una funzione che restituisce `None` (mai *correct*). Se fallisce, i numeri dei modelli veri non sono affidabili.

Opzioni utili: `--run nome` (cartella separata per ogni run), `--models m1 m2` (sottoinsieme di modelli),
`--force` (rifà i campioni già presenti). Ogni fase riprende da dove si era fermata.

Tempi indicativi su CPU (i7, 7B Q4): 30–90 s per problema in generazione → circa 1–1,5 ore per 20 problemi × 3 modelli.
La valutazione richiede pochi minuti. Puoi provare prima con `--models qwen2.5-coder:7b-instruct`.

## 6. Cosa produce una run

| file | contenuto |
|---|---|
| `manifest.json` | Python, OS, versioni radon/Bandit, versione Ollama, digest e quantizzazione dei modelli, opzioni di generazione, prompt, SHA-256 del dataset e dell'harness, versione Docker e ID immagine |
| `pip-freeze.txt` | dipendenze esatte del venv |
| `tasks.json` | i 20 problemi selezionati (seme 2026) |
| `generations/<modello>/` | prompt, risposta grezza, token e tempi per ogni problema |
| `eval/<modello>/<task>/` | `generated.py` (codice del modello, base per le metriche), `candidate.py` (codice eseguito), `result.json` |
| `results.csv` | una riga per (modello, problema) — vedi sotto |
| `summary.md` | tabella per modello, tipi di fallimento, griglia problema × modello |
| `failures.md` | una scheda per ogni fallimento con requisito, codice, primo input fallito e un campo per annotare la causa |

Colonne principali di `results.csv`:

- **outcome**: `correct` (tutti i test base + plus), `partial` (alcuni), `wrong` (nessuno o codice non eseguibile), `invalid` (problema di infrastruttura, da indagare, non imputabile al modello)
- **failure_kind**: `wrong_output`, `exception:<Tipo>`, `timeout`, `syntax_error`, `no_code`, `missing_entry_point`, `load_error:<Tipo>`, `generation_error`
- **base_correct**: passa i test originali HumanEval (consente il confronto HumanEval vs HumanEval+)
- **n_base/base_passed, n_plus/plus_passed, pass_rate**: conteggi per input
- **first_fail_***: primo input fallito, atteso, ottenuto/errore
- **loc, sloc, lloc, comments, cc_max, cc_mean, n_blocks, mi, halstead_\***: radon
- **bandit_high/medium/low, bandit_ids**: Bandit (es. `B324:H` = hash debole)
- **gen_wall_s, gen_tokens, done_reason**: costo della generazione (`done_reason=length` = risposta troncata)

## 7. Scelte metodologiche da tenere a mente (e da scrivere nella tesi)

- **Prompt**: istruzione “instruct” di EvalPlus, con la firma + docstring di HumanEval come requisito. Generazione greedy (`temperature 0`, `seed 42`) → un campione per problema, quindi pass@1 greedy.
- **Sanificazione**: dal blocco di codice si tengono solo import, definizioni e assegnazioni top-level; esempi d'uso, `print` e `if __name__ == "__main__"` vengono rimossi (come fa EvalPlus). Se il modello omette import o funzioni di supporto presenti nel prompt (es. `from typing import List`), vengono aggiunti. Entrambi i casi sono tracciati in `sanitized` e `prompt_context_added`.
- **Esclusi** HumanEval/32, /38, /50: EvalPlus li valuta con oracoli speciali, non per uguaglianza di output.
- **Confronto output**: uguaglianza Python; per float e liste di float tolleranza `atol` del dataset (default 1e-6) e `rel_tol` 1e-7, come EvalPlus.
- **“Parziale”** è misurato sugli input di test, non sui requisiti: una funzione che restituisce sempre `None` risulta “parziale” se alcuni output attesi sono `None`. Per RQ1 la metrica principale resta pass@1 (base e plus); il pass-rate è secondario.
- **Metriche statiche** calcolate su `generated.py` (solo ciò che ha scritto il modello), non sul codice con il contesto aggiunto.
- **Limite noto**: la soluzione canonica è leggibile dal codice in esecuzione nel container. Per codice generato da LLM non è un rischio realistico, ma va dichiarato.
- **Contaminazione**: HumanEval è probabilmente nei dati di addestramento dei modelli; per lo studio finale valuta anche un benchmark più recente (es. LiveCodeBench o problemi scritti da te).
- **Mappatura RQ**: RQ1 → `outcome`, `base_correct`; RQ2 → colonne radon/Bandit; RQ3 → `failure_kind` + annotazioni in `failures.md` incrociate con caratteristiche dei requisiti (lunghezza docstring, numero di esempi, vincoli impliciti); RQ4 → servirà un secondo generatore che esegue i test e itera.

## 8. Problemi comuni

- **`Ollama non raggiungibile`** → avvia l'app Ollama o `ollama serve`.
- **`Modello ... non presente`** → `ollama pull <nome>` con lo stesso tag del config.
- **`Docker non trovato` / errori `docker run`** → avvia Docker Desktop; verifica `docker run --rm hello-world`.
- **Esiti `invalid`** → leggi `first_fail_got` in `results.csv`: è l'errore della sandbox.
- **Generazione lentissima o swap** → chiudi Docker Desktop durante `generate`, riduci `num_ctx` a 2048, oppure usa un modello più piccolo.
- **Debug senza Docker** → `python run_pilot.py selftest --unsafe-local` funziona anche senza container, ma NON è isolato: mai usarlo sul codice dei modelli.

## 9. Annotazione dei fallimenti (RQ3)

```powershell
python annotate.py foglio --run main01                 # crea runs\main01\annotation\annotazione.xlsx
python annotate.py llm --run main01 --model gemma3:12b # l'LLM annota il campione del 10%
python annotate.py stato --run main01                  # avanzamento e distribuzione delle etichette
python annotate.py kappa --run main01                  # accordo umano-LLM sul campione -> kappa.md
```

- Il foglio ha una riga per fallimento, nello stesso ordine delle schede di `failures.md` (colonna `n`).
  Si compilano solo le colonne in giallo, con i menu a tendina; il foglio *Codici* riassume le categorie.
- Il campione per l'LLM (colonna `campione LLM`, in azzurro) è il 10% dei fallimenti di ciascun modello,
  estratto con seme fisso e salvato in `campione_llm.json`.
- `foglio` non sovrascrive mai un foglio esistente: con `--force` lo rinomina e ne crea uno nuovo.
- L'annotatore LLM deve essere un modello diverso da quelli valutati (lo script lo controlla). Riceve come
  istruzioni le sezioni 2-4 di `docs/codebook.md`, cioè le stesse regole dell'annotatore umano. Le risposte grezze,
  il digest del modello e le opzioni finiscono in `llm_<modello>.jsonl`; il comando riprende se interrotto.
- Il kappa va calcolato solo dopo aver annotato a mano le righe del campione, senza guardare le risposte dell'LLM.
