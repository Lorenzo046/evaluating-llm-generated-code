# Feature dei requisiti e disaccordo tra modelli — `main01` + `iter01`

161 task. Generato il 2026-11-17T16:57:33+00:00. Definizioni: docstring di `features.py`.

## Feature intrinseche (`features.csv`, modello principale della RQ4)

| feature | mediana | min | max |
|---|---|---|---|
| doc_parole | 55 | 11 | 244 |
| prosa_frasi | 3 | 1 | 10 |
| leggibilita_flesch | 64.2 | 10.6 | 102.0 |
| n_parametri | 1 | 1 | 3 |
| n_esempi | 2 | 0 | 8 |
| n_parole_vincolo | 1 | 0 | 12 |
| n_parole_condizionali | 0 | 0 | 5 |
| n_casi_limite_nominati | 0 | 0 | 3 |
| canonica_cc | 3 | 1 | 10 |
| canonica_loc | 5 | 1 | 33 |
| contratto_n_assert | 2 | 1 | 6 |
| contratto_n_valore | 1 | 0 | 5 |

feedback_type: {'doctest': 138, 'solo_sintassi': 23}; categoria del ritorno: {'bool': 2, 'list': 12, 'float': 2, 'tuple': 2, 'str': 6, 'altro': 1, 'int': 5, 'non_annotato': 131}.

## Disaccordo sugli output (`disaccordo.csv` leave-one-out; `disaccordo_task.csv` descrittivo)

| configurazione | altri modelli usati | mediana | media | task con disaccordo > 0 |
|---|---|---|---|---|
| codellama:7b-instruct-q4_K_M | deepseek-coder:6.7b-instruct-q4_K_M, qwen2.5-coder:7b-instruct | 0.0 | 0.146 | 42 |
| deepseek-coder:6.7b-instruct-q4_K_M | codellama:7b-instruct-q4_K_M, qwen2.5-coder:7b-instruct | 0.2053 | 0.405 | 106 |
| qwen2.5-coder:7b-instruct | codellama:7b-instruct-q4_K_M, deepseek-coder:6.7b-instruct-q4_K_M | 0.1322 | 0.387 | 99 |
| aider+qwen2.5-coder:7b-instruct-q4_K_M | codellama:7b-instruct-q4_K_M, deepseek-coder:6.7b-instruct-q4_K_M | 0.1322 | 0.387 | 99 |

Su tutti i modelli one-shot (solo descrittivo): media 0.435, task con disaccordo > 0: 109 su 161.
