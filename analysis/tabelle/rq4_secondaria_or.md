**Tabella RQ4.3 — Analisi secondaria (con disaccordo leave-one-out): regressione logistica, variabile dipendente «fallito»**

| termine | OR | IC 95% | z | p | p (Holm, sulle feature) |
|---|---|---|---|---|---|
| modello: codellama (vs qwen) | 16.608 | [8.757, 31.500] | 8.604 | 7.71e-18 | – |
| modello: deepseek (vs qwen) | 2.281 | [1.447, 3.596] | 3.549 | 3.86e-04 | – |
| doc_parole (1 dev. st.) | 1.269 | [0.828, 1.944] | 1.094 | 0.274 | 1.000 |
| leggibilita_flesch (1 dev. st.) | 0.998 | [0.757, 1.317] | -0.012 | 0.991 | 1.000 |
| n_parametri (1 dev. st.) | 0.968 | [0.705, 1.328] | -0.203 | 0.839 | 1.000 |
| n_funzioni_supporto (1 dev. st.) | 1.089 | [1.028, 1.155] | 2.873 | 0.004 | 0.053 |
| n_esempi (1 dev. st.) | 1.165 | [0.837, 1.622] | 0.904 | 0.366 | 1.000 |
| n_parole_vincolo (1 dev. st.) | 1.044 | [0.720, 1.513] | 0.225 | 0.822 | 1.000 |
| n_parole_condizionali (1 dev. st.) | 0.998 | [0.724, 1.376] | -0.010 | 0.992 | 1.000 |
| n_casi_limite_nominati (1 dev. st.) | 0.919 | [0.688, 1.227] | -0.574 | 0.566 | 1.000 |
| canonica_cc (1 dev. st.) | 1.406 | [1.017, 1.943] | 2.061 | 0.039 | 0.471 |
| canonica_loc (1 dev. st.) | 1.309 | [0.961, 1.784] | 1.706 | 0.088 | 0.880 |
| contratto_n_assert (1 dev. st.) | 1.034 | [0.594, 1.800] | 0.119 | 0.905 | 1.000 |
| contratto_n_valore (1 dev. st.) | 1.068 | [0.597, 1.911] | 0.222 | 0.825 | 1.000 |
| disaccordo_loo (1 dev. st.) | 1.447 | [1.015, 2.064] | 2.043 | 0.041 | 0.471 |

n = 483 (modello, task), fallimenti 173; pseudo-R² di McFadden 0.227; AIC 519.2; convergenza sì. Feature standardizzate (z-score): OR per una deviazione standard. Errori standard robusti raggruppati per task (ogni task compare con 3 modelli). Riferimento del fattore modello: qwen one-shot.
