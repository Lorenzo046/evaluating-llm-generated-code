**Tabella RQ4.2 — Modello principale (feature intrinseche + modello): regressione logistica, variabile dipendente «fallito»**

| termine | OR | IC 95% | z | p | p (Holm, sulle feature) |
|---|---|---|---|---|---|
| modello: codellama (vs qwen) | 12.584 | [7.168, 22.093] | 8.818 | 1.16e-18 | – |
| modello: deepseek (vs qwen) | 2.299 | [1.475, 3.583] | 3.676 | 2.37e-04 | – |
| doc_parole (1 dev. st.) | 1.392 | [0.892, 2.175] | 1.455 | 0.146 | 1.000 |
| leggibilita_flesch (1 dev. st.) | 1.026 | [0.772, 1.363] | 0.178 | 0.859 | 1.000 |
| n_parametri (1 dev. st.) | 0.900 | [0.660, 1.229] | -0.660 | 0.509 | 1.000 |
| n_funzioni_supporto (1 dev. st.) | 1.125 | [1.067, 1.187] | 4.361 | 1.29e-05 | 1.55e-04 |
| n_esempi (1 dev. st.) | 1.116 | [0.800, 1.557] | 0.649 | 0.516 | 1.000 |
| n_parole_vincolo (1 dev. st.) | 0.973 | [0.664, 1.427] | -0.138 | 0.890 | 1.000 |
| n_parole_condizionali (1 dev. st.) | 0.962 | [0.695, 1.332] | -0.233 | 0.816 | 1.000 |
| n_casi_limite_nominati (1 dev. st.) | 0.887 | [0.650, 1.210] | -0.755 | 0.450 | 1.000 |
| canonica_cc (1 dev. st.) | 1.398 | [0.999, 1.956] | 1.955 | 0.051 | 0.557 |
| canonica_loc (1 dev. st.) | 1.391 | [0.991, 1.951] | 1.908 | 0.056 | 0.564 |
| contratto_n_assert (1 dev. st.) | 1.092 | [0.613, 1.945] | 0.297 | 0.766 | 1.000 |
| contratto_n_valore (1 dev. st.) | 1.053 | [0.568, 1.955] | 0.165 | 0.869 | 1.000 |

n = 483 (modello, task), fallimenti 173; pseudo-R² di McFadden 0.215; AIC 524.8; convergenza sì. Feature standardizzate (z-score): OR per una deviazione standard. Errori standard robusti raggruppati per task (ogni task compare con 3 modelli). Riferimento del fattore modello: qwen one-shot.
