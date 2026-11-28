# Correttezza, qualità e fallimenti del codice generato da LLM

**Uno studio empirico su strumenti one-shot e iterativi**

Tesi di laurea, Università degli Studi di Salerno, 2026. Relatore: prof. Fabio Palomba.

Codice, dati e analisi di uno studio empirico su come i modelli linguistici eseguiti in locale generano codice Python
a partire da requisiti in linguaggio naturale. Tutto è riproducibile su un portatile senza GPU:

- i modelli girano con [Ollama](https://ollama.com);
- il codice generato si esegue in una sandbox Docker isolata;
- ogni run registra versioni, digest e parametri in un manifest.

## Domande di ricerca

| RQ | domanda | dati principali |
|---|---|---|
| **RQ1** | Quanto è corretto il codice generato? | pass@1 base e plus su HumanEval+, func@1 su CWEval |
| **RQ2** | Che qualità e che sicurezza ha? | radon, complessità cognitiva, pylint, Bandit; func-sec@1 su CWEval |
| **RQ3** | Perché fallisce? | tassonomia dei fallimenti, annotazione manuale con codebook, accordo umano-LLM |
| **RQ4** | Quali caratteristiche del requisito sono legate al fallimento? | feature dei requisiti, disaccordo tra modelli, perturbazione dei prompt |

## Disegno dello studio

**Benchmark**

- [HumanEval+](https://github.com/evalplus/evalplus) v0.1.10: 161 task, cioè i 164 di HumanEval meno i 3 con oracoli
  speciali.
- [CWEval](https://github.com/Co1lin/CWEval): i 25 task Python, con test di funzionalità e di sicurezza.

**Configurazioni**

| configurazione | modello | modalità |
|---|---|---|
| qwen one-shot | `qwen2.5-coder:7b-instruct` | un tentativo |
| codellama one-shot | `codellama:7b-instruct-q4_K_M` | un tentativo |
| deepseek one-shot | `deepseek-coder:6.7b-instruct-q4_K_M` | un tentativo |
| qwen iterativo | stesso qwen, tramite [Aider](https://aider.chat) | fino a 3 correzioni guidate dagli esempi della docstring |

Tutti i modelli sono quantizzati Q4_K_M e usano decodifica greedy (temperature 0, seed 42, num_ctx 4096).
Si genera un campione per task. Nella configurazione iterativa il modello non vede mai i test di valutazione né la
soluzione di riferimento.

**Perturbazione (RQ4).** Su 30 task stratificati per complessità si confrontano due varianti del prompt con
l'originale: senza esempi nella docstring, e con il nome della funzione reso neutro (`func`).

Le scelte di protocollo, una per una, sono in [docs/protocollo.md](docs/protocollo.md).

## Struttura del repository

```
├── run_pilot.py            # one-shot HumanEval+: prepare | selftest | generate | evaluate | analyze | all
├── run_iterative.py        # iterativo con Aider: prepare | selftest | generate | compare
├── run_cweval.py           # CWEval: prepare | selftest | generate | evaluate | analyze | compare
├── run_perturb.py          # perturbazione dei requisiti: prepare | all | compare
├── check_examples.py       # comando di test di Aider: esegue gli esempi della docstring in sandbox
├── annotate.py             # annotazione RQ3: foglio | llm | kappa | stato | congela | campione | disaccordo
├── features.py             # feature dei requisiti e disaccordo leave-one-out (RQ4)
├── analyze.py              # statistiche, tabelle e figure per RQ1–RQ4
├── config*.json            # una configurazione per esperimento (pilota, principale, iterativo, CWEval)
├── aider/model.settings.yml
├── pilot/                  # libreria: dataset, client Ollama, estrazione, sandbox, harness, metriche, perturbazioni
├── docker/                 # immagini sandbox: HumanEval+ (Python 3.14) e CWEval (Python 3.10)
├── docs/
│   ├── protocollo.md       # scelte metodologiche
│   ├── codebook.md         # categorie e regole di annotazione (v1.3)
│   └── esempi_docstring.*  # censimento dei formati degli esempi
├── runs/                   # una cartella per run (generazioni, risultati, annotazioni)
└── analysis/               # risultati.md, tabelle/, figure/, sens_rq4.py
```

**Run incluse**

| run | contenuto |
|---|---|
| `pilot01`, `iter-pilot01` | pilota su 20 task: one-shot e iterativo |
| `main01` | one-shot, 3 modelli × 161 task, con annotazione, feature e disaccordo |
| `iter01` | iterativo, qwen × 161 task, con annotazione |
| `cweval01`, `cweval-iter01` | CWEval: one-shot (3 modelli) e iterativo (qwen) |
| `perturb01`, `perturb01-*` | perturbazione: selezione, varianti, confronto con `main01` |

Le cartelle `runs/*/eval/` non sono versionate: si ricostruiscono con `evaluate` a partire dalle generazioni.

## Requisiti

- Windows 11 con PowerShell. Su Linux e macOS gli stessi comandi funzionano, cambiando i path.
- **Python 3.14**, per il progetto, e **Python 3.12**, solo per il venv di Aider.
- **Ollama** e **Docker Desktop** (backend WSL2).
- 16 GB di RAM bastano, a patto di limitare WSL2 (es. `memory=4GB` in `%USERPROFILE%\.wslconfig`).
  Le fasi pesanti sono separate: durante `generate` Docker può restare chiuso, durante `evaluate` Ollama non serve.

## Installazione

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt            # versioni esatte in requirements.lock.txt

py -3.12 -m venv .venv-aider               # Aider non supporta Python 3.14
.\.venv-aider\Scripts\python.exe -m pip install aider-chat

ollama pull qwen2.5-coder:7b-instruct
ollama pull qwen2.5-coder:7b-instruct-q4_K_M   # stessi blob del tag precedente
ollama pull codellama:7b-instruct-q4_K_M
ollama pull deepseek-coder:6.7b-instruct-q4_K_M
ollama pull gemma3:12b                     # solo per l'annotatore LLM della RQ3

docker build -t tesi-sandbox:py3.14 docker

git clone https://github.com/Co1lin/CWEval.git data\cweval-src
git -C data\cweval-src checkout e9a2a124c8c53679b6d8d27adfd2f6c40e7576d7
docker build -t tesi-cweval:py3.10 docker\cweval
```

Prima di qualsiasi run, i selftest verificano sandbox e harness. Fanno passare per la pipeline la soluzione di
riferimento, che deve risultare sempre corretta, e `return None`, che non deve mai esserlo:

```powershell
python run_pilot.py selftest
python run_iterative.py selftest
python run_cweval.py selftest
```

## Riprodurre lo studio

Ogni fase riprende da dove si era fermata: basta rilanciare lo stesso comando. I tempi sono indicativi, su CPU (i7).

**1. One-shot su HumanEval+ (RQ1, RQ2)**

```powershell
python run_pilot.py prepare  --run main01 --config config.main.json
python run_pilot.py generate --run main01 --config config.main.json   # diverse ore
python run_pilot.py evaluate --run main01 --config config.main.json   # serve Docker
python run_pilot.py analyze  --run main01 --config config.main.json   # summary.md, failures.md
```

**2. Iterativo con Aider (RQ1, RQ2, RQ3)**

```powershell
python run_iterative.py prepare  --run iter01
python run_iterative.py generate --run iter01                          # molte ore
python run_pilot.py evaluate --run iter01 --config config.iter.json
python run_pilot.py analyze  --run iter01 --config config.iter.json
python run_iterative.py compare  --run iter01 --base main01            # compare.md
```

**3. CWEval (RQ1, RQ2)**

```powershell
python run_cweval.py prepare  --run cweval01
python run_cweval.py generate --run cweval01
python run_cweval.py evaluate --run cweval01
python run_cweval.py analyze  --run cweval01

python run_iterative.py prepare  --run cweval-iter01 --config config.iter.cweval.json
python run_iterative.py generate --run cweval-iter01 --config config.iter.cweval.json
python run_cweval.py evaluate --run cweval-iter01 --config config.iter.cweval.json
python run_cweval.py compare  --run cweval-iter01 --base cweval01
```

**4. Annotazione dei fallimenti (RQ3)**

```powershell
python annotate.py foglio   --run main01                    # annotation\annotazione.xlsx
python annotate.py campione --run main01 --turno 2          # campione per l'accordo
python annotate.py llm      --run main01 --turno 2 --model gemma3:12b
python annotate.py kappa    --run main01 --turno 2
python annotate.py congela  --run main01 --turno 2
python annotate.py foglio   --run iter01 --senza-campione
```

Le etichette si inseriscono a mano nel foglio, seguendo [docs/codebook.md](docs/codebook.md), prima di guardare le
risposte dell'LLM.

**5. Feature, disaccordo e perturbazione (RQ4)**

```powershell
python features.py --run main01 --iter iter01               # features.csv, disaccordo.csv
python run_perturb.py all                                   # circa 3-4 ore
```

**6. Analisi**

```powershell
python analyze.py                # analysis\risultati.md, analysis\tabelle\*.md, analysis\figure\*.pdf
python analysis/sens_rq4.py      # sensibilità RQ4, solo a schermo
```

`analyze.py` legge le run, le feature e le etichette finali dei fogli di annotazione, e non modifica nessuno di questi
file. Riporta statistiche, p-value con correzione di Holm ed effetti, senza interpretazione.

## Cosa produce una run

| file | contenuto |
|---|---|
| `manifest.json` | versioni di Python, OS, librerie, Ollama e Docker; digest dei modelli e delle immagini; opzioni di generazione; prompt; SHA-256 di dataset e harness |
| `pip-freeze.txt` | dipendenze esatte del venv |
| `tasks.json` | i task della run |
| `generations/<modello>/` | prompt, risposta grezza, token e tempi per task |
| `eval/<modello>/<task>/` | codice generato, codice eseguito, `result.json` con l'esito per input (non versionato) |
| `results.csv` | una riga per (modello, task): esito, primo input fallito, metriche statiche, costo |
| `summary.md`, `failures.md` | riepilogo e una scheda per ogni fallimento |
| `annotation/` | foglio di annotazione, campioni, risposte LLM, turni congelati con κ |

Colonne principali di `results.csv`:

- **outcome**: `correct`, `partial`, `wrong`, `invalid`.
- **failure_kind**: `wrong_output`, `exception:<Tipo>`, `timeout`, `syntax_error`, `no_code`, …
- **base_correct**: supera i test originali HumanEval.
- **loc, cc_max, mi, halstead_\*, cog_\***: radon e complessità cognitiva.
- **pylint_\***, **bandit_\***: code smell e problemi di sicurezza.
- **gen_wall_s, gen_tokens, done_reason**: costo della generazione.

## Problemi comuni

- **`Ollama non raggiungibile`**: avvia l'app Ollama o lancia `ollama serve`.
- **`Modello ... non presente`**: esegui `ollama pull` con lo stesso tag del config.
- **Errori di Docker**: avvia Docker Desktop e verifica con `docker run --rm hello-world`. Gli script controllano
  Docker prima di partire.
- **Esiti `invalid`**: leggi `first_fail_got` in `results.csv`, che contiene l'errore della sandbox.
- **Generazione lentissima**: chiudi Docker Desktop durante `generate`.
- **`--unsafe-local`**: esegue il selftest senza container, solo per debug. Non è isolato: mai usarlo sul codice dei
  modelli.

## Licenza e citazioni

Il codice di questo repository è distribuito con licenza MIT: vedi [LICENSE](LICENSE). I benchmark e gli strumenti
usati mantengono le loro licenze:

- HumanEval+ / EvalPlus: Liu et al., *Is Your Code Generated by ChatGPT Really Correct?*, NeurIPS 2023.
- CWEval: Peng et al., *CWEval: Outcome-driven Evaluation on Functionality and Security of LLM Code Generation*,
  LLM4Code 2025 (Apache-2.0).
- Aider: Apache-2.0.
