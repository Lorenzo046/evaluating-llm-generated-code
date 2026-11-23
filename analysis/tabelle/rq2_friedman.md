**Tabella RQ2.2 — Test di Friedman sulle 4 configurazioni (160 task con codice valido in tutte), correzione di Holm sulle metriche**

| metrica | n task | χ² di Friedman | p | p (Holm) | W di Kendall |
|---|---|---|---|---|---|
| CC max | 160 | 2.709 | 0.439 | 1.000 | 0.006 |
| complessità cognitiva max | 160 | 9.285 | 0.026 | 0.232 | 0.019 |
| MI | 160 | 6.056 | 0.109 | 0.754 | 0.013 |
| Halstead volume | 160 | 6.403 | 0.094 | 0.748 | 0.013 |
| Halstead difficulty | 160 | 6.082 | 0.108 | 0.754 | 0.013 |
| LOC | 160 | 33.194 | 2.93e-07 | 4.10e-06 | 0.069 |
| SLOC | 160 | 11.927 | 0.008 | 0.084 | 0.025 |
| pylint convention | 160 | 11.240 | 0.010 | 0.105 | 0.023 |
| pylint refactor | 160 | 5.015 | 0.171 | 0.853 | 0.010 |
| pylint warning | 160 | 13.631 | 0.003 | 0.041 | 0.028 |
| pylint error | 160 | 2.200 | 0.532 | 1.000 | 0.005 |
| Bandit alta | 160 | – | – | – | – |
| Bandit media | 160 | 3.000 | 0.392 | 1.000 | 0.006 |
| Bandit bassa | 160 | 15.000 | 0.002 | 0.024 | 0.031 |

W di Kendall = χ² / (n (k − 1)). '–': metrica costante sui task comuni.
