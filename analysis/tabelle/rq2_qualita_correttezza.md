**Tabella RQ2.4 — Soluzioni corrette contro sbagliate, tutte le configurazioni insieme: Mann-Whitney, correzione di Holm sulle metriche, delta di Cliff**

| insieme | metrica | n corrette | n sbagliate | mediana corrette | mediana sbagliate | U | p | p (Holm) | δ di Cliff (corrette − sbagliate) |
|---|---|---|---|---|---|---|---|---|---|
| tutte | CC max | 444 | 199 | 3.000 | 4.000 | 37304.000 | 0.001 | 0.011 | -0.156 |
| tutte | complessità cognitiva max | 444 | 199 | 2.000 | 4.000 | 35768.500 | 8.86e-05 | 0.001 | -0.190 |
| tutte | MI | 444 | 199 | 71.890 | 69.020 | 51275.500 | 0.001 | 0.010 | 0.161 |
| tutte | Halstead volume | 444 | 199 | 25.270 | 39.860 | 36806.000 | 6.93e-04 | 0.008 | -0.167 |
| tutte | Halstead difficulty | 444 | 199 | 1.500 | 2.000 | 38366.000 | 0.007 | 0.052 | -0.132 |
| tutte | LOC | 444 | 199 | 8.000 | 9.000 | 37006.000 | 9.53e-04 | 0.010 | -0.162 |
| tutte | SLOC | 444 | 199 | 7.000 | 8.000 | 36323.000 | 2.94e-04 | 0.004 | -0.178 |
| tutte | pylint convention | 444 | 199 | 1.000 | 1.000 | 41448.000 | 0.178 | 0.712 | -0.062 |
| tutte | pylint refactor | 444 | 199 | 0.000 | 0.000 | 40727.000 | 0.019 | 0.113 | -0.078 |
| tutte | pylint warning | 444 | 199 | 0.000 | 0.000 | 44068.500 | 0.909 | 0.909 | -0.002 |
| tutte | pylint error | 444 | 199 | 0.000 | 0.000 | 43068.000 | 8.11e-04 | 0.009 | -0.025 |
| tutte | Bandit alta | 444 | 199 | 0.000 | 0.000 | 44576.000 | 0.180 | 0.712 | 0.009 |
| tutte | Bandit media | 444 | 199 | 0.000 | 0.000 | 44377.000 | 0.345 | 0.712 | 0.005 |
| tutte | Bandit bassa | 444 | 199 | 0.000 | 0.000 | 44675.500 | 0.134 | 0.668 | 0.011 |

Le soluzioni dello stesso task in configurazioni diverse non sono indipendenti: la tabella RQ2.5 ripete il confronto per configurazione.
