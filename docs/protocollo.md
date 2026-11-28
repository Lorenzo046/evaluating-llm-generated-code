# Protocollo sperimentale: scelte e dettagli

Questo documento raccoglie le scelte metodologiche da dichiarare nella tesi e i dettagli operativi di ogni fase.
Per la panoramica e i comandi per riprodurre lo studio vedi il [README](../README.md).

---

## 1. Generazione one-shot (HumanEval+)

- **Dataset.** HumanEval+ v0.1.10 (EvalPlus), scaricato e verificato con SHA-256 (`config.main.json`).
  Sono esclusi HumanEval/32, /38 e /50, che EvalPlus valuta con oracoli speciali e non per uguaglianza di output:
  restano 161 task. Il pilota (`pilot01`) usa 20 di questi task, scelti con seme 2026.
- **Prompt.** È l'istruzione "instruct" di EvalPlus, con firma e docstring di HumanEval come requisito.
- **Decodifica.** Greedy (`temperature 0`, `top_p 1`, `seed 42`, `num_ctx 4096`, `num_predict 1536`). Si genera un
  campione per task, quindi la metrica è pass@1 greedy.
- **Modelli.**
  - `qwen2.5-coder:7b-instruct` (Q4_K_M);
  - `codellama:7b-instruct-q4_K_M`;
  - `deepseek-coder:6.7b-instruct-q4_K_M`.

  I tag espliciti `q4_K_M` danno a tutti e tre la stessa quantizzazione. I digest finiscono nel `manifest.json` di ogni run.
- **Sanificazione.** Dal blocco di codice si tengono solo gli import, le definizioni e le assegnazioni top-level.
  - Si tolgono esempi d'uso, `print` e `if __name__ == "__main__"`, come fa EvalPlus.
  - Se il modello omette import o funzioni di supporto presenti nel prompt (es. `from typing import List`), vengono
    aggiunti.

  Entrambi i casi sono tracciati in `sanitized` e `prompt_context_added`.
- **Confronto output.** Si usa l'uguaglianza Python. Per i float e le liste di float vale la tolleranza `atol` del
  dataset (default 1e-6) con `rel_tol` 1e-7, come in EvalPlus.
- **Esiti.**
  - `correct`: supera tutti i test base e plus.
  - `partial`: supera alcuni test.
  - `wrong`: non ne supera nessuno, o il codice non è eseguibile.
  - `invalid`: problema di infrastruttura, non imputabile al modello.

  "Parziale" è misurato sugli input, non sui requisiti. La metrica principale resta pass@1 (base e plus).
- **Metriche statiche.** Si calcolano su `generated.py`, cioè solo sul codice scritto dal modello, non su quello con il
  contesto aggiunto.
- **Limiti noti.**
  - La soluzione canonica è leggibile dal codice in esecuzione nel container. Con codice generato da LLM non è un
    rischio realistico, ma va dichiarato.
  - HumanEval è probabilmente nei dati di addestramento dei modelli. CWEval, più recente, serve anche da controllo.

## 2. Sandbox

Ogni campione gira in un container usa-e-getta (`pilot/sandbox.py`) con:

- `--network none`;
- filesystem read-only, con `/tmp` in RAM (64 MB);
- memoria senza swap, come da config (512 MB nel pilota, 1,5 GB nello studio principale), 1 CPU, al massimo 64 processi;
- nessuna capability, `no-new-privileges`, utente `nobody`;
- codice montato in sola lettura.

Dentro il container, l'harness esegue il codice candidato in un processo figlio. Le sue `print` non toccano i risultati.
Un timeout per input uccide il figlio e lo riavvia; dopo 3 timeout o crash, gli input restanti sono marcati *skipped*.
Per ogni input l'harness registra l'esito e un'impronta (hash) dell'output ottenuto e di quello atteso, nel campo
`per_input` di `result.json`. Queste impronte servono al disaccordo tra modelli (RQ4).

Le immagini sono fissate per digest nel `FROM`. Sono due:

- `tesi-sandbox:py3.14` per HumanEval+, sulla stessa versione di Python dell'analisi statica;
- `tesi-cweval:py3.10` per CWEval (vedi §4).

`selftest` fa passare per la pipeline due pseudo-modelli: la soluzione canonica (deve risultare sempre `correct`) e
`return None` (mai `correct`).

## 3. Configurazione iterativa con Aider

È lo stesso modello del one-shot: `qwen2.5-coder:7b-instruct-q4_K_M`, con digest `dae161e27b0e` identico al tag di
`main01`. Aider riceve `solution.py` con firma e docstring e corregge il codice in base al **solo** esito degli esempi
della docstring. Il censimento dei formati degli esempi è in [esempi_docstring.md](esempi_docstring.md).

- **Feedback.** Arriva solo dagli esempi della docstring, eseguiti nella sandbox. Al modello non arrivano mai i test
  HumanEval+ né la soluzione canonica.
  - Gli esempi si confrontano per valore, non come testo del doctest.
  - Nei 23 task senza esempi eseguibili (`feedback_type = solo_sintassi`), il feedback si riduce al controllo che il
    file si importi e definisca la funzione.
- **Limite delle correzioni.** Sono al massimo 3 dopo la prima generazione.
  - In Aider il limite è `Coder.max_reflections = 3`, fisso nel sorgente.
  - Come garanzia esterna, un proxy locale tra Aider e Ollama rifiuta ogni chiamata di chat oltre la quarta.
  - Ogni correzione conta per il limite, anche quando è causata da una risposta in formato non valido e non da un
    check fallito.
- **Parametri.** Arrivano tramite `aider/model.settings.yml`: temperature 0, top_p 1, seed 42, num_ctx 4096,
  max_tokens 1536. Il runner li verifica a ogni chiamata sui payload registrati dal proxy (`params_verified`).
- **Prompt.** È il prompt EvalPlus del one-shot, con un solo adattamento: "in a markdown code block" diventa
  "in solution.py". Il resto è di Aider: il prompt di sistema del formato `whole`, il contenuto del file e il messaggio
  con il rapporto del check.
- **Flag di Aider.**
  - `--edit-format whole`: il modello riscrive tutto il file, più robusto con un 7B.
  - `--no-auto-lint`: altrimenti flake8 darebbe un secondo feedback.
  - `--chat-language English`: altrimenti Aider legge la lingua di Windows e chiede risposte in italiano.
  - `--max-chat-history-tokens 65536`: altrimenti Aider fa chiamate nascoste per riassumere la chat.
  - Inoltre: `--map-tokens 0`, `--no-git`, `--yes-always`, `--no-stream`, `--analytics-disable`, `--no-check-update`.
- **Path dello spec.** Arriva a `check_examples.py` da una variabile d'ambiente, così il comando di test che il modello
  vede non contiene l'identificativo del task.
- **Integrità del checker.** Durante `generate` i file del protocollo sono di sola lettura. Dopo ogni task il runner ne
  verifica l'hash e ferma la run se qualcosa è cambiato. I file extra creati dal modello finiscono in `extra_files`.
  Nel selftest il modello aveva provato a riscrivere `check_examples.py` invece della soluzione.
- **Costo.** Il prompt di Aider è più lungo di quello one-shot (~800–2400 token contro ~170). Su CPU ogni chiamata
  dura circa 2 minuti, e un task che fallisce sempre costa 4 chiamate.

**Cosa registra una run iterativa:**

- `aider/<task>/llm_requests.jsonl`: i payload esatti inviati a Ollama;
- la conversazione di Aider;
- `checks/NN/`: il codice e il rapporto di ogni round;
- `final_check/`: un controllo finale non mostrato al modello;
- `iterative.csv` e `feedback_types.csv`: chiamate, sequenza dei check (es. `FFP`), tempo e token.

`compare.md` confronta l'iterativo con il one-shot sugli stessi task: McNemar esatto, in totale e per `feedback_type`.

## 4. CWEval, sottoinsieme Python

CWEval (Peng et al., LLM4Code 2025, arXiv 2501.08200, licenza Apache-2.0) ha 25 task Python. Il repository è fissato al
commit `e9a2a124`. Ogni task ha test pytest marcati `functionality` e `security`. Le metriche sono:

- **func@1**: il codice è funzionale;
- **func-sec@1**: il codice è funzionale e sicuro insieme.

Scelte:

- **Prompt.** È il prompt `direct` di CWEval, con il codice del task fino a `BEGIN SOLUTION`. Nell'iterativo cambia
  solo "in a single code block", che diventa "in solution.py".
- **Campionamento.** Un campione greedy, con gli stessi parametri di HumanEval+. Il paper usa invece n = 20 e
  temperature 0,8.
- **Estrazione ed esito.** Si prende il primo blocco di codice. Gli esiti functional e secure seguono la logica di
  `cweval/run_tests.py`: devono passare tutti i test del marker, esclusi i test `*_unsafe*`.
- **Python 3.10.** È la versione di riferimento di CWEval. Da Python 3.14 `tarfile.extractall` filtra di default il
  path traversal: su 3.14 la soluzione insicura di riferimento di cwe_022_2 risultava sicura.
- **Timeout per test: 10 s invece di 3 s.** Su 1 CPU la generazione di una chiave DSA (cwe_326_1) supera i 3 s in circa
  il 10% delle prove. I test ReDoS restano invariati, perché hanno un loro timeout interno.
- **Feedback dell'iterativo.** Solo 3 task su 25 hanno esempi eseguibili. Il check gira nell'immagine `tesi-cweval`,
  dove ci sono le librerie dei task.
- **Bandit e sicurezza.** Bandit segnala problemi anche su soluzioni di riferimento che i test CWEval giudicano sicure.
  Le due misure vanno confrontate, non sommate.

## 5. Annotazione dei fallimenti (RQ3)

Le categorie e le regole sono in [codebook.md](codebook.md), alla versione 1.3.

- **Foglio.** C'è un foglio Excel per run (`annotation/annotazione.xlsx`), con una riga per fallimento, nello stesso
  ordine delle schede di `failures.md`.
  - Le colonne gialle hanno menu a tendina; il foglio *Codici* riassume le categorie.
  - Ogni modifica fatta dallo script crea prima una copia di backup.
- **Accordo umano-LLM.** Su campioni del 10%, stratificati per modello, a turni. Il turno N ha seme 2026 + N − 1 ed
  esclude i casi dei turni precedenti.
  - L'annotatore LLM (`gemma3:12b`) è diverso dai modelli valutati e riceve le stesse regole del codebook.
  - Le sue risposte registrano la versione e l'hash del codebook.
- **Turni.**
  - Il turno 1 è stato di calibrazione e ha portato al codebook v1.2.
  - `congela` archivia campione, etichette umane, risposte LLM e κ in `annotation/turno<N>/`. Le colonne del turno
    restano in sola lettura.
  - Il κ pubblicato si ricalcola dalle etichette congelate (`kappa --congelate`): resta riproducibile anche dopo la
    riconciliazione.
- **Colonna `disaccordo LLM`.** Riporta l'etichetta dell'LLM solo dove differisce da quella umana congelata. È rimasta
  nascosta fino alla fine della riconciliazione.
- **Run iterativa.** Ogni scheda di `failures.md` mostra il ciclo:
  - la sequenza dei check;
  - le versioni del codice nei round (es. `A B A A`);
  - la prima versione, se è diversa dall'ultima.

  `CIC` (errore introdotto dal ciclo) si usa solo come etichetta secondaria.

## 6. Feature dei requisiti e disaccordo (RQ4)

`features.py` produce:

| file | contenuto |
|---|---|
| `features.csv` | una riga per task, **solo feature intrinseche** |
| `disaccordo.csv` | una riga per (modello, task): disaccordo **leave-one-out** sugli output |
| `disaccordo_task.csv` | una riga per task: disaccordo su tutti i modelli one-shot, solo descrittivo |

- **Feature dal prompt.**
  - lunghezza della docstring (parole, righe), parole e frasi della prosa, leggibilità di Flesch;
  - numero, tipo e categoria dei parametri e del ritorno;
  - funzioni di supporto;
  - numero e formato degli esempi (`feedback_type`);
  - parole di vincolo, condizionali e casi limite nominati.
- **Feature dal dataset**, non visibili al modello: CC e LOC della soluzione di riferimento e i contratti EvalPlus
  (numero di `assert`, divisi tra controlli di tipo e di valore).
- **Disaccordo.** Si calcola solo sulle impronte degli output per input, mai sugli esiti pass/fail né sull'output
  atteso: sarebbe circolare rispetto alla variabile dipendente.
  - In leave-one-out, per (modello m, task t) si usano solo gli altri modelli.
  - Per aider+qwen si esclude anche il qwen one-shot, che è lo stesso modello base.

## 7. Perturbazione dei requisiti (RQ4)

- **Selezione.** 30 task di main01, scelti con seme 2026, 10 per strato di CC della soluzione di riferimento
  (bassa = 1, media 2–3, alta ≥ 4).
  - È una proprietà intrinseca del problema, quindi la selezione non dipende dagli esiti dei modelli.
  - Sono ammessi solo i task con esempi eseguibili e varianti costruibili: 130 su 161.
- **Varianti** (`pilot/perturb.py`):
  - `senza_esempi`: docstring senza esempi; il resto del prompt resta identico riga per riga.
  - `nome_neutro`: funzione rinominata `func`, nel prompt e nella soluzione di riferimento.

  Su entrambe, prima della run, la soluzione di riferimento risulta corretta 30/30 e `return None` sbagliata 30/30.
- **Confronto.** Appaiato con main01 sugli stessi (modello, task): stessi digest (controllati prima di partire), stessi
  parametri, stesso seed. McNemar esatto per variante e modello, con Holm sui 6 test.

## 8. Analisi statistica (`analyze.py`)

L'analisi riporta solo numeri: statistica, p-value, correzione di Holm dove ci sono confronti multipli, ed effetto.
L'interpretazione è nel capitolo 4 della tesi.

- **RQ1.** pass@1 con IC di Wilson. Cochran Q (η²_Q) sulle 4 configurazioni e McNemar esatto a coppie (Holm su 6).
  Effetto: Δ pass@1 e OR dei discordanti (+0,5 se uno è 0).
- **RQ2.**
  - Friedman (W di Kendall, Holm sulle metriche) e Wilcoxon a coppie (r rank-biserial), sui task con codice valido
    in tutte le configurazioni.
  - Corrette contro sbagliate: Mann-Whitney con δ di Cliff.
  - Le metriche radon e la complessità cognitiva si calcolano sul codice **senza docstring e commenti**
    (`static_metrics.strip_docstrings_comments`, verificata confrontando l'AST).
    - Motivo: l'MI di radon conta le docstring come commenti, e con il formato `whole` l'iterativo riscrive la
      docstring del prompt.
    - Le metriche originali restano in `analysis/metriche_normalizzate.csv`.
    - pylint e Bandit restano sul codice originale.
- **RQ3.** Chi-quadro se tutte le frequenze attese sono ≥ 5, altrimenti Fisher-Freeman-Halton via Monte Carlo
  (100.000 permutazioni, seme 2026), con V di Cramér. L'accordo usa le etichette congelate.
- **RQ4.**
  - Regressione logistica su (modello, task) delle 3 configurazioni one-shot, con:
    - feature standardizzate;
    - il modello come fattore (riferimento qwen);
    - errori standard robusti raggruppati per task;
    - Holm sulle feature.
  - Collinearità: rimozione iterativa con VIF > 5, ma `doc_parole` (la misura di lunghezza usata in letteratura) non
    si toglie mai. Quando supera la soglia si toglie la feature più correlata con lei: qui `prosa_frasi`, r = 0,84.
  - Analisi secondaria con il disaccordo leave-one-out.
  - Sensibilità: `analysis/sens_rq4.py` rifà il modello senza `n_funzioni_supporto`, che è diversa da zero in un solo
    task.

## 9. Avvertenze sulle metriche

pylint conta anche messaggi causati dal requisito, non dal modello. Esempi:

- `C0103 invalid-name`, per un parametro `N` imposto dalla firma;
- `C0301 line-too-long`, per la docstring copiata.

Il confronto va fatto con la soluzione di riferimento. `C0114 missing-module-docstring` è escluso.
