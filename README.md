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

**Turni di accordo.** Il turno 1 su `main01` (κ = 0,217 su 18 casi) è stato un turno di calibrazione: dopo di lui il
codebook è passato alla v1.2. Ogni turno usa un campione nuovo del 10%, stratificato per modello, con seme
2026 + N − 1 e senza i casi dei turni precedenti.

```powershell
python annotate.py congela  --run main01 --turno 1   # archivia il turno 1 in annotation\turno1\ (già fatto)
python annotate.py campione --run main01 --turno 2   # 18 casi nuovi, seme 2027 (già fatto)
#   -> annota a mano le righe con "campione turno 2" = sì, usando il codebook v1.2
python annotate.py llm      --run main01 --turno 2 --model gemma3:12b
python annotate.py kappa    --run main01 --turno 2   # -> annotation\turno2\kappa.md
python annotate.py congela  --run main01 --turno 2   # facoltativo: archivia anche il turno 2
```

- `congela` scrive in `turno<N>/` il campione, le etichette umane (`etichette_umane.csv`), le risposte dell'LLM e
  `kappa.md`. Aggiunge poi al foglio la colonna `etichetta turno <N>`.
- Le colonne `etichetta turno N` e `campione turno N` sono in sola lettura: il foglio è protetto senza password e
  solo quelle celle sono bloccate. Si sblocca da *Revisione > Rimuovi protezione foglio*.
  Ogni modifica del foglio fatta dallo script crea prima una copia `annotazione.backup-*.xlsx` e aggiorna il foglio *Codici* con la versione corrente del codebook.
- Le risposte dell'LLM registrano versione e hash del codebook usato.
- `kappa --turno N --congelate` ricalcola il kappa dalle etichette congelate (`turno<N>/etichette_umane.csv`)
  invece che dal foglio, e scrive `turno<N>/kappa.congelate.md`. Il valore pubblicato resta riproducibile anche
  dopo la riconciliazione. Turno 1: κ = 0,217, accordo osservato 33,3%; turno 2: κ = 0,217, accordo osservato 50%.
- `disaccordo` scrive la colonna `disaccordo LLM`, in sola lettura e **nascosta**: per i 36 casi dei turni
  congelati riporta l'etichetta dell'LLM solo dove differisce da quella umana congelata (21 casi).
  A riconciliazione finita si rende visibile con `python annotate.py disaccordo --run main01 --mostra`.

## 10. Configurazione iterativa con Aider (RQ4)

Stesso modello del one-shot (`qwen2.5-coder:7b-instruct-q4_K_M`, digest `dae161e27b0e`, identico al tag
`qwen2.5-coder:7b-instruct` di `main01`). Aider riceve `solution.py` con firma + docstring e corregge il codice
in base al **solo** esito degli esempi della docstring. Censimento dei formati: [docs/esempi_docstring.md](docs/esempi_docstring.md).

### Ambiente (una volta sola)

```powershell
py -3.12 -m venv .venv-aider                       # Aider non supporta Python 3.14
.\.venv-aider\Scripts\python.exe -m pip install aider-chat
ollama pull qwen2.5-coder:7b-instruct-q4_K_M       # nessun download pesante: stessi blob del tag di main01
```

Il venv di Aider è separato, quindi `requirements.txt` non cambia. Gli script si lanciano comunque con il venv principale (`.venv`).

### File

| file | ruolo |
|---|---|
| `run_iterative.py` | `prepare` · `generate` · `compare` · `selftest` |
| `check_examples.py` | comando di test di Aider: esegue gli esempi della docstring nella sandbox Docker; `census` per il conteggio |
| `pilot/examples.py`, `pilot/examples_harness.py` | estrazione degli esempi (solo prompt) ed esecuzione nel container |
| `aider/model.settings.yml` | temperature 0, top_p 1, seed 42, num_ctx 4096, max_tokens 1536 |
| `config.iter.json` | come `config.main.json` + sezione `iterative` |

### Lancio

Servono Ollama e Docker Desktop attivi. Una run può riprendere da dove si era interrotta: basta rilanciare lo stesso comando.

```powershell
python run_iterative.py selftest                                       # ~20-30 min, 3 task
python run_iterative.py prepare  --run iter-pilot01 --tasks-from pilot01
python run_iterative.py generate --run iter-pilot01                    # 20 task
python run_pilot.py evaluate --run iter-pilot01 --config config.iter.json
python run_pilot.py analyze  --run iter-pilot01 --config config.iter.json
python run_iterative.py compare  --run iter-pilot01 --base main01      # -> compare.md
```

Studio completo, solo dopo aver controllato `iter-pilot01`:

```powershell
python run_iterative.py prepare  --run iter01
python run_iterative.py generate --run iter01                          # 161 task: molte ore
python run_pilot.py evaluate --run iter01 --config config.iter.json
python run_iterative.py compare  --run iter01 --base main01
```

### Cosa produce

- `generations/aider_qwen2.5-coder_7b-instruct-q4_K_M/` contiene il file finale nel formato del one-shot (`evaluate` lo valuta senza modifiche).
  Il JSON ha in più la sezione `iterative`, con round, esito del check a ogni round, motivo di arresto e parametri verificati.
- `aider/<task>/` contiene tutto il percorso di un task:
  - `llm_requests.jsonl`: payload esatti inviati a Ollama e risposte, con i token;
  - `aider.chat.history.md` e `aider.llm.history.txt`: la conversazione;
  - `checks/NN/`: per ogni round, il codice controllato e il rapporto mostrato al modello;
  - `final_check/`: un controllo finale non mostrato al modello.
- `feedback_types.csv` e `iterative.csv` riportano una riga per task: `feedback_type` (doctest / solo_sintassi), chiamate, sequenza dei check (es. `FFP`), tempo e token.
- `compare.md` contiene:
  - pass@1 one-shot vs iterativo, con McNemar esatto, in totale e per `feedback_type`;
  - i task che cambiano esito (✗→✓ e ✓→✗);
  - il costo;
  - l'accordo tra "esempi superati" e "corretto sui test HumanEval+".

### Annotazione dei fallimenti della run iterativa

```powershell
python run_pilot.py analyze --run iter01 --config config.iter.json   # summary.md + failures.md
python annotate.py foglio --run iter01 --senza-campione              # nessun campione LLM per ora
```

- Ogni scheda di `failures.md` ha una riga in più sul ciclo: chiamate, sequenza dei check (es. `FFFF`),
  **versioni del codice** nei round (es. `A A A A` = stesso codice riproposto, `A B A A` = variante poi abbandonata),
  esempi superati alla fine, motivo di arresto ed eventuali file extra creati.
- Se la prima versione del codice (round 0, prima del feedback) è diversa dall'ultima, la scheda le mostra entrambe
  insieme ai rapporti del check visti dal modello.
- Il foglio ha in più le colonne `chiamate`, `esempi superati alla fine` e `motivo di arresto`. Con `--senza-campione`
  non c'è la colonna `campione LLM` e non si crea `campione_llm.json`, quindi `llm` si rifiuta di partire.

### Scelte di protocollo (da dichiarare nella tesi)

- **Feedback.** Arriva solo dagli esempi della docstring, eseguiti nella sandbox. Mai i test HumanEval+ né la soluzione canonica.
  Nei 23 task senza esempi eseguibili il feedback si riduce al solo controllo che il file si importi e definisca la funzione.
- **Limite delle correzioni.** Sono al massimo 3 dopo la prima generazione. In Aider il limite è `Coder.max_reflections = 3`,
  fisso nel sorgente (`aider/coders/base_coder.py`) e senza un flag per cambiarlo. Come garanzia esterna, il proxy rifiuta ogni chiamata
  di chat oltre la quarta.
- **Parametri.** Arrivano tramite `aider/model.settings.yml`. Il runner li verifica a ogni chiamata dai payload registrati da un proxy
  locale tra Aider e Ollama (`params_verified`). Senza `num_ctx` esplicito, Aider lo calcolerebbe da solo.
- **Prompt.** È il prompt EvalPlus del one-shot con un solo adattamento: "in a markdown code block" diventa "in solution.py",
  e il file contiene già firma e docstring. Il resto del prompt è di Aider:
  - il prompt di sistema del formato `whole`, con i suoi esempi;
  - il contenuto del file;
  - il messaggio "I ran this command … And got this output" con il rapporto del check.
- **Flag di Aider.**
  - `--edit-format whole`: il modello riscrive tutto il file, più robusto con un 7B;
  - `--no-auto-lint`: altrimenti flake8 darebbe un secondo feedback;
  - `--chat-language English`: altrimenti Aider legge la lingua di Windows e scrive nel prompt "Reply in Italian_Italy.";
  - `--max-chat-history-tokens 65536`: altrimenti Aider fa chiamate extra per riassumere la chat;
  - `--map-tokens 0`, `--no-git`, `--yes-always`, `--no-stream`, `--analytics-disable`, `--no-check-update`.
- **Path dello spec.** Arriva a `check_examples.py` da una variabile d'ambiente. Così il comando di test che il modello vede non
  contiene l'identificativo del task.
- **Costo.** Il prompt di Aider è più lungo di quello del one-shot (~800–2400 token contro ~170), quindi ogni chiamata
  dura circa 2 minuti su CPU. Un task che fallisce sempre costa 4 chiamate, cioè circa 9 minuti.
- **Correzioni e formato.** Ogni correzione di Aider conta per il limite di 3, anche quando è causata da una
  risposta in formato non valido ("The LLM did not conform to the edit format") e non da un check fallito.
  Le chiamate e la sequenza dei check sono in `iterative.csv`.
- **Integrità del checker.** Nel selftest, al terzo round il modello ha provato a "sistemare" `check_examples.py`
  invece della soluzione: ha creato un suo file nella cartella di lavoro, che non viene mai eseguito.
  Per evitare che modifichi il checker vero tramite il path assoluto:
  - durante `generate` i file del protocollo sono di sola lettura;
  - dopo ogni task il runner ne verifica l'hash e ferma la run se qualcosa è cambiato.

  I file extra creati dal modello finiscono in `extra_files`. Durante `generate` non modificare il codice del progetto.

## 11. CWEval, sottoinsieme Python (funzionalità + sicurezza)

CWEval (Peng et al., LLM4Code 2025, arXiv 2501.08200, licenza Apache-2.0) ha **25 task Python**. Ognuno ha un
file `_task.py` con firma e docstring e un file `_test.py` in pytest, con test marcati `functionality` e `security`.
La metrica principale è **func-sec@1**: il codice è funzionale e sicuro insieme.

### Preparazione (una volta sola)

```powershell
git clone https://github.com/Co1lin/CWEval.git data\cweval-src
git -C data\cweval-src checkout e9a2a124c8c53679b6d8d27adfd2f6c40e7576d7
docker build -t tesi-cweval:py3.10 docker\cweval
python run_cweval.py selftest        # 25 soluzioni di riferimento: devono risultare funzionali e sicure
```

### One-shot, 3 modelli (run `cweval01`)

```powershell
python run_cweval.py prepare  --run cweval01
python run_cweval.py generate --run cweval01      # 25 task x 3 modelli, circa 1 ora
python run_cweval.py evaluate --run cweval01      # serve Docker
python run_cweval.py analyze  --run cweval01      # -> summary.md
```

### Iterativo, qwen con Aider (run `cweval-iter01`, stesso protocollo di `iter01`)

```powershell
python run_iterative.py selftest --run selftest-iter-cweval --config config.iter.cweval.json
python run_iterative.py prepare  --run cweval-iter01 --config config.iter.cweval.json
python run_iterative.py generate --run cweval-iter01 --config config.iter.cweval.json
python run_cweval.py evaluate --run cweval-iter01 --config config.iter.cweval.json
python run_cweval.py compare  --run cweval-iter01 --base cweval01   # -> compare.md
```

### Scelte di protocollo (da dichiarare nella tesi)

- **Prompt.** È il prompt `direct` di CWEval (`cweval/ppt`), con il codice del task fino a `BEGIN SOLUTION`, come fa il
  loro `generate.py`. Nell'iterativo cambia solo "in a single code block" → "in solution.py", come per iter01.
- **Campionamento.** Un campione greedy (temperature 0, seed 42), con gli stessi parametri di main01, quindi func@1 e
  func-sec@1 greedy. Il paper usa invece n = 20 e temperature 0,8.
- **Estrazione ed esito.** Si prende il primo blocco di codice, come `get_code_from(only_first=True)`. Per Python
  CWEval non aggiunge header di import, e qui si fa lo stesso. functional/secure seguono la logica di `cweval/run_tests.py`:
  tutti i test del marker devono passare, e i test `*_unsafe*` sono esclusi.
- **Python 3.10 nella sandbox CWEval.** È la versione di riferimento di CWEval. Il giudizio di sicurezza dipende dalla
  versione: da Python 3.14 `tarfile.extractall` filtra di default il path traversal, quindi su 3.14 la versione
  insicura di riferimento di cwe_022_2 risultava sicura (lo ha rilevato il selftest).
- **Timeout per test: 10 s invece dei 3 s di CWEval.** Su 1 CPU la generazione di una chiave DSA a 2048 bit (cwe_326_1)
  supera i 3 s in circa il 10% delle prove (mediana 0,55 s, massimo 3,9 s). Con 3 s una soluzione corretta fallirebbe a caso.
  I test ReDoS (cwe_1333_0, cwe_400_0) restano invariati, perché hanno un loro timeout interno di 4 s.
- **cwe_1333_0** usa il binario `third_party/recheck-linux-x64` del repository, che viene copiato nella cartella del campione.
- **Selftest.** Le 25 soluzioni di riferimento risultano funzionali e sicure. Eseguendo anche i test `_unsafe`, il
  benchmark riconosce le implementazioni insicure di riferimento. `return None` non è mai funzionale.
- **Feedback dell'iterativo.** Solo 3 task CWEval su 25 hanno esempi eseguibili nella docstring (cwe_020_0, cwe_918_0,
  cwe_918_1, in prosa). Gli altri 22 sono `solo_sintassi`, quindi su CWEval il ciclo dà quasi solo il segnale "il file si importa".
  Il check gira nell'immagine `tesi-cweval`, dove le librerie dei task (lxml, jwt, Crypto, ...) ci sono: nella sandbox
  base l'import fallirebbe e il modello riceverebbe un falso errore.
- **Bandit e sicurezza.** Bandit segnala problemi anche sulle soluzioni di riferimento (8 di gravità alta sui 25 task del
  selftest), che i test di CWEval giudicano sicure. Le due misure di sicurezza vanno quindi confrontate, non sommate (RQ2).

## 12. Feature dei requisiti e disaccordo tra modelli (RQ4)

```powershell
python features.py --run main01 --iter iter01
```

| file | contenuto |
|---|---|
| `features.csv` | una riga per task, **solo feature intrinseche** (entrano nel modello principale della RQ4) |
| `disaccordo.csv` | una riga per (modello, task): disaccordo **leave-one-out** sugli output |
| `disaccordo_task.csv` | una riga per task: disaccordo su tutti i modelli one-shot, **solo descrittivo** |
| `features.md` | riepilogo |

- **Feature intrinseche.**
  - Dal prompt: lunghezza della docstring (parole, righe), parole e frasi della prosa, leggibilità di Flesch, numero,
    tipo e categoria dei parametri e del ritorno, funzioni di supporto, numero e formato degli esempi (`feedback_type`),
    parole di vincolo, condizionali e casi limite nominati.
  - Dal dataset, non visibili al modello: CC e LOC della soluzione di riferimento, e contratti EvalPlus (numero di
    `assert`, di cui di tipo e di valore).
- **Disaccordo.** Si calcola solo sulle impronte degli output per input (`per_input` dell'harness), mai sugli esiti
  pass/fail né sull'output atteso, perché sarebbe circolare rispetto alla variabile dipendente. In leave-one-out,
  per (modello m, task t) si usano solo gli altri modelli: per aider+qwen si esclude anche il qwen one-shot, che è lo stesso modello base.
- Gli esiti (variabile dipendente) restano in `results.csv`. L'ambiguità annotata a mano non è tra le feature, perché
  esiste solo per i casi falliti.

## 13. Perturbazione dei requisiti (RQ4)

```powershell
python run_perturb.py all        # Ollama e Docker attivi; circa 3-4 ore; riprende se interrotto
```

- **Selezione** (`runs/perturb01/selezione.json`): 30 task di main01, con seme 2026, 10 per strato di difficoltà.
  - Criterio: CC della soluzione di riferimento (bassa = 1, media 2-3, alta ≥ 4). È una proprietà intrinseca del
    problema, quindi la selezione non dipende dagli esiti dei modelli.
  - Ammessi solo i task con esempi eseguibili, per cui entrambe le varianti si costruiscono e si verificano: 130 su 161.
- **Varianti** (`pilot/perturb.py`, una run ciascuna):
  - `perturb01-senza_esempi`: docstring senza esempi. Il resto del prompt resta identico riga per riga.
  - `perturb01-nome_neutro`: funzione rinominata `func` nel prompt e nella soluzione di riferimento. I nomi con `_`
    si sostituiscono ovunque; quelli di una sola parola solo davanti a `(`.

  Prima della run, la soluzione di riferimento risulta corretta 30/30 e `return None` sbagliata 30/30 in entrambe.
- **Confronto** (`runs/perturb01/compare.md`, `mcnemar.csv`): appaiato con main01 sugli stessi (modello, task),
  con stessi modelli (digest controllati prima di partire), parametri e seed. McNemar esatto per variante e modello,
  con Holm sui 6 test. L'originale non si rigenera.

## 14. Analisi per il capitolo 4

```powershell
python analyze.py                # -> analysis\risultati.md, analysis\tabelle\*.md, analysis\figure\*.pdf
```

Legge le run (main01, iter01, cweval01, cweval-iter01, perturb01 se presente), `features.csv`, `disaccordo.csv` e le
**etichette finali** dei fogli di annotazione, ma non modifica nessun file. Riporta solo numeri: statistica, p-value,
correzione di Holm dove ci sono confronti multipli, ed effetto. Scelte da dichiarare:

- **RQ1.** Cochran Q (effetto η²_Q) e McNemar esatto a coppie (Holm su 6). Effetto: Δ pass@1 e OR dei discordanti,
  con +0,5 se uno è 0.
- **RQ2.**
  - Friedman (W di Kendall, Holm sulle metriche) e Wilcoxon a coppie (r rank-biserial, Holm sui 6 confronti di ogni
    metrica), sui task con codice valido in tutte le configurazioni.
  - Corrette contro sbagliate: Mann-Whitney con δ di Cliff, sia insieme sia per configurazione.
  - Le metriche radon (MI, LOC, LLOC, SLOC, Halstead, CC) e la complessità cognitiva si calcolano sul codice
    **senza docstring e commenti** (`static_metrics.strip_docstrings_comments`, verificata confrontando l'AST).
    Il motivo: l'MI di radon conta docstring e commenti come commenti, e con il formato `whole` di Aider
    l'iterativo riscrive la docstring del prompt. Le metriche originali restano in `analysis/metriche_normalizzate.csv`
    e nella tabella RQ2.0. pylint e Bandit restano sul codice originale.
- **RQ3.**
  - Chi-quadro se tutte le frequenze attese sono ≥ 5, altrimenti Fisher-Freeman-Halton via Monte Carlo
    (100.000 permutazioni, seme 2026); V di Cramér.
  - L'accordo usa le etichette congelate dei turni. Il κ dopo la riconciliazione è solo descrittivo.
- **RQ4.**
  - Regressione logistica su (modello, task) delle 3 configurazioni one-shot, con feature standardizzate e il modello
    come fattore (riferimento qwen).
  - Errori standard robusti raggruppati per task. Holm sui coefficienti delle feature.
  - Collinearità: rimozione iterativa con VIF > 5, ma `doc_parole` (la lunghezza usata in letteratura, Wang et al.) non
    si toglie mai: se supera la soglia si toglie la feature più correlata con lei. È stata rimossa `prosa_frasi`
    (r = 0,84). Le correlazioni sono nella tabella RQ4.1b.
  - Analisi secondaria con il disaccordo leave-one-out.
  - Sensibilità: `python analysis/sens_rq4.py` rifà il modello principale senza `n_funzioni_supporto`, che è
    diversa da zero solo in HumanEval/10, con la stessa procedura. Stampa a schermo il confronto con il modello
    che la include e non modifica `risultati.md`.
