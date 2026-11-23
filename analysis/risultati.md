# Risultati — numeri per il capitolo 4

Generato da `analyze.py` il 2026-11-21T09:53:13+00:00. Codebook v1.3. Solo risultati, senza interpretazione.

**Fonti dei dati (SHA-256, primi 16 caratteri)**

| file | sha256 |
|---|---|
| runs/main01/results.csv | a3bf98fcc74ccf3c |
| runs/iter01/results.csv | fc7fe58b89169600 |
| runs/iter01/iterative.csv | 316f7862c17dd277 |
| runs/cweval01/results.csv | ca83471731a97e38 |
| runs/cweval-iter01/results.csv | 6fe068136af96dac |
| runs/main01/features.csv | c71f2ebf650b1714 |
| runs/main01/disaccordo.csv | 2c46d93128e8da78 |
| runs/main01/annotation/annotazione.xlsx | aba4740e36a774ac |
| runs/iter01/annotation/annotazione.xlsx | 561f5f900117dc2a |
| runs/perturb01/mcnemar.csv | 28230ea77d0d787d |
| docs/codebook.md | 44ef5430d083fabe |

*Tabella: `tabelle/fonti.md`*


## RQ1 — Correttezza

**Tabella RQ1.1 — pass@1 su HumanEval+ (161 task, un campione greedy per task)**

| configurazione | n | pass@1 base | IC 95% (Wilson) | pass@1 plus | IC 95% (Wilson) |
|---|---|---|---|---|---|
| qwen one-shot | 161 | 140/161 (87.0%) | [0.809, 0.913] | 136/161 (84.5%) | [0.781, 0.893] |
| codellama one-shot | 161 | 70/161 (43.5%) | [0.361, 0.512] | 58/161 (36.0%) | [0.290, 0.437] |
| deepseek one-shot | 161 | 124/161 (77.0%) | [0.699, 0.828] | 116/161 (72.0%) | [0.647, 0.784] |
| qwen iterativo | 161 | 143/161 (88.8%) | [0.830, 0.928] | 134/161 (83.2%) | [0.767, 0.882] |

pass@1 base: supera i test originali HumanEval; pass@1 plus: supera anche i test estesi di HumanEval+.

*Tabella: `tabelle/rq1_pass1.md`*

*Figura `figure/rq1_pass1.pdf`: pass@1 base e plus per configurazione (HumanEval+).*

**Tabella RQ1.2a — Q di Cochran sulle 4 configurazioni (pass@1 plus)**

| n task | Q | gdl | p | η²_Q |
|---|---|---|---|---|
| 161 | 149.550 | 3 | 3.29e-32 | 0.310 |

η²_Q = Q / (n (k − 1)) (Tomczak & Tomczak, 2014).

*Tabella: `tabelle/rq1_cochran_plus.md`*

**Tabella RQ1.3a — McNemar esatto a coppie (pass@1 plus), correzione di Holm sui 6 confronti**

| coppia A vs B | b (A ✓, B ✗) | c (A ✗, B ✓) | statistica min(b, c) | p | p (Holm) | Δ pass@1 A − B (punti %) | OR discordanti b/c |
|---|---|---|---|---|---|---|---|
| qwen one-shot vs codellama one-shot | 82 | 4 | 4 | 5.76e-20 | 2.88e-19 | 48.447 | 20.500 |
| qwen one-shot vs deepseek one-shot | 25 | 5 | 5 | 3.25e-04 | 9.75e-04 | 12.422 | 5.000 |
| qwen one-shot vs qwen iterativo | 10 | 8 | 8 | 0.815 | 0.815 | 1.242 | 1.250 |
| codellama one-shot vs deepseek one-shot | 4 | 62 | 4 | 2.08e-14 | 8.33e-14 | -36.025 | 0.065 |
| codellama one-shot vs qwen iterativo | 2 | 78 | 2 | 5.36e-21 | 3.22e-20 | -47.205 | 0.026 |
| deepseek one-shot vs qwen iterativo | 11 | 29 | 11 | 0.006 | 0.013 | -11.180 | 0.379 |

OR con correzione di Haldane (+0,5) quando b o c è 0.

*Tabella: `tabelle/rq1_mcnemar_plus.md`*

**Tabella RQ1.2b — Q di Cochran sulle 4 configurazioni (pass@1 base)**

| n task | Q | gdl | p | η²_Q |
|---|---|---|---|---|
| 161 | 139.101 | 3 | 5.91e-30 | 0.288 |

η²_Q = Q / (n (k − 1)) (Tomczak & Tomczak, 2014).

*Tabella: `tabelle/rq1_cochran_base.md`*

**Tabella RQ1.3b — McNemar esatto a coppie (pass@1 base), correzione di Holm sui 6 confronti**

| coppia A vs B | b (A ✓, B ✗) | c (A ✗, B ✓) | statistica min(b, c) | p | p (Holm) | Δ pass@1 A − B (punti %) | OR discordanti b/c |
|---|---|---|---|---|---|---|---|
| qwen one-shot vs codellama one-shot | 75 | 5 | 5 | 4.25e-17 | 2.13e-16 | 43.478 | 15.000 |
| qwen one-shot vs deepseek one-shot | 22 | 6 | 6 | 0.004 | 0.007 | 9.938 | 3.667 |
| qwen one-shot vs qwen iterativo | 6 | 9 | 6 | 0.607 | 0.607 | -1.863 | 0.667 |
| codellama one-shot vs deepseek one-shot | 5 | 59 | 5 | 9.00e-13 | 3.60e-12 | -33.540 | 0.085 |
| codellama one-shot vs qwen iterativo | 2 | 75 | 2 | 3.98e-20 | 2.39e-19 | -45.342 | 0.027 |
| deepseek one-shot vs qwen iterativo | 7 | 26 | 7 | 0.001 | 0.004 | -11.801 | 0.269 |

OR con correzione di Haldane (+0,5) quando b o c è 0.

*Tabella: `tabelle/rq1_mcnemar_base.md`*

**Tabella RQ1.4 — Distribuzione degli esiti su HumanEval+**

| configurazione | n | correct | partial | wrong | invalid |
|---|---|---|---|---|---|
| qwen one-shot | 161 | 136/161 (84.5%) | 24/161 (14.9%) | 1/161 (0.6%) | 0/161 (0.0%) |
| codellama one-shot | 161 | 58/161 (36.0%) | 95/161 (59.0%) | 8/161 (5.0%) | 0/161 (0.0%) |
| deepseek one-shot | 161 | 116/161 (72.0%) | 43/161 (26.7%) | 2/161 (1.2%) | 0/161 (0.0%) |
| qwen iterativo | 161 | 134/161 (83.2%) | 25/161 (15.5%) | 2/161 (1.2%) | 0/161 (0.0%) |

partial: supera alcuni input di test ma non tutti; invalid: errore della sandbox, non del modello.

*Tabella: `tabelle/rq1_esiti.md`*

*Figura `figure/rq1_esiti.pdf`: distribuzione degli esiti per configurazione (HumanEval+).*

**Tabella RQ1.5 — func@1 su CWEval (sottoinsieme Python, 25 task)**

| configurazione | n | func@1 | IC 95% (Wilson) |
|---|---|---|---|
| qwen one-shot | 25 | 23/25 (92.0%) | [0.750, 0.978] |
| codellama one-shot | 25 | 17/25 (68.0%) | [0.484, 0.828] |
| deepseek one-shot | 25 | 20/25 (80.0%) | [0.609, 0.911] |
| qwen iterativo | 25 | 21/25 (84.0%) | [0.653, 0.936] |

func@1: supera tutti i test di funzionalità del task. Un campione greedy per task.

*Tabella: `tabelle/rq1_cweval_func.md`*


## RQ2 — Qualità e sicurezza del codice

**Tabella RQ2.0 — Metriche sul codice originale e sul codice normalizzato (senza docstring e commenti): l'analisi principale usa le normalizzate**

| metrica | configurazione | n | mediana originale | mediana normalizzata | mediana della differenza (norm. − orig.) | media della differenza | soluzioni con valore cambiato |
|---|---|---|---|---|---|---|---|
| mi | qwen one-shot | 161 | 86.730 | 71.560 | -4.400 | -8.305 | 118 |
| mi | codellama one-shot | 161 | 88.250 | 70.190 | -12.820 | -10.998 | 114 |
| mi | deepseek one-shot | 161 | 79.740 | 71.500 | 0.000 | -5.731 | 74 |
| mi | qwen iterativo | 160 | 87.465 | 69.995 | -16.715 | -10.050 | 142 |
| mi | tutte | 643 | 86.690 | 71.140 | -4.870 | -8.769 | 448 |
| loc | qwen one-shot | 161 | 15.000 | 8.000 | -7.000 | -8.050 | 137 |
| loc | codellama one-shot | 161 | 14.000 | 8.000 | -6.000 | -7.783 | 133 |
| loc | deepseek one-shot | 161 | 10.000 | 7.000 | -2.000 | -3.658 | 87 |
| loc | qwen iterativo | 160 | 20.000 | 9.000 | -10.500 | -11.319 | 160 |
| loc | tutte | 643 | 15.000 | 8.000 | -7.000 | -7.697 | 517 |
| sloc | qwen one-shot | 161 | 7.000 | 7.000 | 0.000 | 0.000 | 0 |
| sloc | codellama one-shot | 161 | 7.000 | 7.000 | 0.000 | 0.000 | 0 |
| sloc | deepseek one-shot | 161 | 7.000 | 7.000 | 0.000 | 0.000 | 0 |
| sloc | qwen iterativo | 160 | 7.000 | 7.000 | 0.000 | 0.000 | 0 |
| sloc | tutte | 643 | 7.000 | 7.000 | 0.000 | 0.000 | 0 |
| lloc | qwen one-shot | 161 | 8.000 | 7.000 | -1.000 | -0.789 | 121 |
| lloc | codellama one-shot | 161 | 8.000 | 7.000 | -1.000 | -0.814 | 128 |
| lloc | deepseek one-shot | 161 | 7.000 | 7.000 | 0.000 | -0.447 | 69 |
| lloc | qwen iterativo | 160 | 8.500 | 7.500 | -1.000 | -1.056 | 159 |
| lloc | tutte | 643 | 8.000 | 7.000 | -1.000 | -0.776 | 477 |
| halstead_volume | qwen one-shot | 161 | 31.020 | 31.020 | 0.000 | 0.000 | 0 |
| halstead_volume | codellama one-shot | 161 | 27.000 | 27.000 | 0.000 | 0.000 | 0 |
| halstead_volume | deepseek one-shot | 161 | 27.000 | 27.000 | 0.000 | 0.000 | 0 |
| halstead_volume | qwen iterativo | 160 | 35.435 | 35.435 | 0.000 | 0.000 | 0 |
| halstead_volume | tutte | 643 | 28.530 | 28.530 | 0.000 | 0.000 | 0 |
| halstead_difficulty | qwen one-shot | 161 | 1.800 | 1.800 | 0.000 | 0.000 | 0 |
| halstead_difficulty | codellama one-shot | 161 | 1.500 | 1.500 | 0.000 | 0.000 | 0 |
| halstead_difficulty | deepseek one-shot | 161 | 1.500 | 1.500 | 0.000 | 0.000 | 0 |
| halstead_difficulty | qwen iterativo | 160 | 1.825 | 1.825 | 0.000 | 0.000 | 0 |
| halstead_difficulty | tutte | 643 | 1.500 | 1.500 | 0.000 | 0.000 | 0 |
| cc_max | qwen one-shot | 161 | 3.000 | 3.000 | 0.000 | 0.000 | 0 |
| cc_max | codellama one-shot | 161 | 3.000 | 3.000 | 0.000 | 0.000 | 0 |
| cc_max | deepseek one-shot | 161 | 3.000 | 3.000 | 0.000 | 0.000 | 0 |
| cc_max | qwen iterativo | 160 | 3.000 | 3.000 | 0.000 | 0.000 | 0 |
| cc_max | tutte | 643 | 3.000 | 3.000 | 0.000 | 0.000 | 0 |
| cog_max | qwen one-shot | 161 | 2.000 | 2.000 | 0.000 | -0.025 | 2 |
| cog_max | codellama one-shot | 161 | 3.000 | 3.000 | 0.000 | 0.000 | 0 |
| cog_max | deepseek one-shot | 161 | 3.000 | 3.000 | 0.000 | 0.000 | 0 |
| cog_max | qwen iterativo | 160 | 3.000 | 3.000 | 0.000 | -0.006 | 1 |
| cog_max | tutte | 643 | 3.000 | 3.000 | 0.000 | -0.008 | 3 |

Normalizzazione per righe (pilot/static_metrics.py, strip_docstrings_comments), verificata confrontando l'AST: {'righe': 643}. Valori per soluzione in `metriche_normalizzate.csv`. pylint e Bandit restano calcolati sul codice originale.

*Tabella: `tabelle/rq2_normalizzazione.md`*

**Tabella RQ2.1 — Metriche per configurazione: mediana [Q1, Q3] (n soluzioni con codice valido)**

| metrica | qwen one-shot | codellama one-shot | deepseek one-shot | qwen iterativo |
|---|---|---|---|---|
| CC max | 3.00 [2.00, 5.00] (n 161) | 3.00 [2.00, 5.00] (n 161) | 3.00 [2.00, 5.00] (n 161) | 3.00 [2.00, 5.00] (n 160) |
| complessità cognitiva max | 2.00 [0.00, 5.00] (n 161) | 3.00 [1.00, 5.00] (n 161) | 3.00 [0.00, 5.00] (n 161) | 3.00 [0.00, 5.00] (n 160) |
| MI | 71.56 [64.67, 81.86] (n 161) | 70.19 [66.56, 77.88] (n 161) | 71.50 [65.81, 82.23] (n 161) | 70.00 [64.67, 80.78] (n 160) |
| Halstead volume | 31.02 [4.75, 70.32] (n 161) | 27.00 [4.75, 62.91] (n 161) | 27.00 [4.75, 55.51] (n 161) | 35.44 [4.75, 63.31] (n 160) |
| Halstead difficulty | 1.80 [0.50, 3.11] (n 161) | 1.50 [0.50, 2.86] (n 161) | 1.50 [0.50, 2.77] (n 161) | 1.83 [0.50, 3.03] (n 160) |
| LOC | 8.00 [4.00, 12.00] (n 161) | 8.00 [6.00, 11.00] (n 161) | 7.00 [4.00, 10.00] (n 161) | 9.00 [5.00, 14.00] (n 160) |
| SLOC | 7.00 [4.00, 10.00] (n 161) | 7.00 [5.00, 9.00] (n 161) | 7.00 [4.00, 10.00] (n 161) | 7.00 [4.00, 11.00] (n 160) |
| pylint convention | 1.00 [0.00, 2.00] (n 161) | 0.00 [0.00, 1.00] (n 161) | 1.00 [0.00, 1.00] (n 161) | 0.00 [0.00, 2.00] (n 160) |
| pylint refactor | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 160) |
| pylint warning | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 160) |
| pylint error | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 160) |
| Bandit alta | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 160) |
| Bandit media | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 160) |
| Bandit bassa | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 161) | 0.00 [0.00, 0.00] (n 160) |

Metriche calcolate su generated.py, cioè solo sul codice scritto dal modello.

*Tabella: `tabelle/rq2_descrittive.md`*

*Figura `figure/rq2_metriche.pdf`: distribuzione delle metriche di qualità per configurazione (boxplot senza valori estremi; soluzioni con codice valido).*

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

*Tabella: `tabelle/rq2_friedman.md`*

**Tabella RQ2.3 — Wilcoxon dei ranghi con segno a coppie, correzione di Holm sui 6 confronti di ciascuna metrica**

| metrica | coppia A vs B | n task | W | p | p (Holm) | r rank-biserial (A − B) |
|---|---|---|---|---|---|---|
| CC max | qwen one-shot vs codellama one-shot | 160 | 1838.000 | 0.743 | 1.000 | -0.040 |
| CC max | qwen one-shot vs deepseek one-shot | 160 | 1030.000 | 0.376 | 1.000 | -0.122 |
| CC max | qwen one-shot vs qwen iterativo | 160 | 402.000 | 0.124 | 0.744 | -0.256 |
| CC max | codellama one-shot vs deepseek one-shot | 160 | 1845.500 | 0.913 | 1.000 | 0.013 |
| CC max | codellama one-shot vs qwen iterativo | 160 | 1878.500 | 0.303 | 1.000 | -0.122 |
| CC max | deepseek one-shot vs qwen iterativo | 160 | 1138.500 | 0.416 | 1.000 | -0.109 |
| complessità cognitiva max | qwen one-shot vs codellama one-shot | 160 | 1875.500 | 0.017 | 0.102 | -0.272 |
| complessità cognitiva max | qwen one-shot vs deepseek one-shot | 160 | 913.000 | 0.052 | 0.207 | -0.265 |
| complessità cognitiva max | qwen one-shot vs qwen iterativo | 160 | 467.500 | 0.041 | 0.203 | -0.321 |
| complessità cognitiva max | codellama one-shot vs deepseek one-shot | 160 | 1954.500 | 0.225 | 0.563 | 0.143 |
| complessità cognitiva max | codellama one-shot vs qwen iterativo | 160 | 2326.000 | 0.188 | 0.563 | 0.148 |
| complessità cognitiva max | deepseek one-shot vs qwen iterativo | 160 | 1557.500 | 0.762 | 0.762 | 0.039 |
| MI | qwen one-shot vs codellama one-shot | 160 | 4485.500 | 0.818 | 0.818 | 0.023 |
| MI | qwen one-shot vs deepseek one-shot | 160 | 2758.500 | 0.186 | 0.557 | -0.143 |
| MI | qwen one-shot vs qwen iterativo | 160 | 1310.000 | 0.137 | 0.548 | 0.191 |
| MI | codellama one-shot vs deepseek one-shot | 160 | 3434.000 | 0.099 | 0.494 | -0.168 |
| MI | codellama one-shot vs qwen iterativo | 160 | 4058.500 | 0.243 | 0.557 | 0.116 |
| MI | deepseek one-shot vs qwen iterativo | 160 | 2422.500 | 0.016 | 0.094 | 0.261 |
| Halstead volume | qwen one-shot vs codellama one-shot | 160 | 3139.000 | 0.154 | 0.316 | 0.149 |
| Halstead volume | qwen one-shot vs deepseek one-shot | 160 | 1684.000 | 0.105 | 0.316 | 0.195 |
| Halstead volume | qwen one-shot vs qwen iterativo | 160 | 813.000 | 0.062 | 0.247 | -0.265 |
| Halstead volume | codellama one-shot vs deepseek one-shot | 160 | 3267.500 | 0.851 | 0.851 | 0.020 |
| Halstead volume | codellama one-shot vs qwen iterativo | 160 | 2686.500 | 0.019 | 0.096 | -0.247 |
| Halstead volume | deepseek one-shot vs qwen iterativo | 160 | 1530.000 | 0.005 | 0.032 | -0.329 |
| Halstead difficulty | qwen one-shot vs codellama one-shot | 160 | 2489.500 | 0.026 | 0.103 | 0.240 |
| Halstead difficulty | qwen one-shot vs deepseek one-shot | 160 | 1670.000 | 0.174 | 0.347 | 0.166 |
| Halstead difficulty | qwen one-shot vs qwen iterativo | 160 | 820.500 | 0.069 | 0.206 | -0.258 |
| Halstead difficulty | codellama one-shot vs deepseek one-shot | 160 | 2783.000 | 0.339 | 0.347 | -0.105 |
| Halstead difficulty | codellama one-shot vs qwen iterativo | 160 | 2188.000 | 0.002 | 0.012 | -0.332 |
| Halstead difficulty | deepseek one-shot vs qwen iterativo | 160 | 1490.000 | 0.011 | 0.057 | -0.303 |
| LOC | qwen one-shot vs codellama one-shot | 160 | 3310.500 | 0.490 | 0.555 | 0.073 |
| LOC | qwen one-shot vs deepseek one-shot | 160 | 2260.000 | 0.050 | 0.149 | 0.218 |
| LOC | qwen one-shot vs qwen iterativo | 160 | 987.000 | 1.09e-05 | 5.45e-05 | -0.528 |
| LOC | codellama one-shot vs deepseek one-shot | 160 | 2492.000 | 0.278 | 0.555 | 0.121 |
| LOC | codellama one-shot vs qwen iterativo | 160 | 2964.500 | 0.002 | 0.007 | -0.314 |
| LOC | deepseek one-shot vs qwen iterativo | 160 | 1753.000 | 4.92e-07 | 2.95e-06 | -0.525 |
| SLOC | qwen one-shot vs codellama one-shot | 160 | 3390.000 | 0.993 | 0.993 | -8.84e-04 |
| SLOC | qwen one-shot vs deepseek one-shot | 160 | 2151.500 | 0.328 | 0.875 | 0.113 |
| SLOC | qwen one-shot vs qwen iterativo | 160 | 825.000 | 0.014 | 0.070 | -0.336 |
| SLOC | codellama one-shot vs deepseek one-shot | 160 | 2700.500 | 0.292 | 0.875 | 0.115 |
| SLOC | codellama one-shot vs qwen iterativo | 160 | 2742.500 | 0.169 | 0.677 | -0.148 |
| SLOC | deepseek one-shot vs qwen iterativo | 160 | 1956.000 | 0.008 | 0.047 | -0.297 |
| pylint convention | qwen one-shot vs codellama one-shot | 160 | 917.500 | 8.21e-04 | 0.005 | 0.419 |
| pylint convention | qwen one-shot vs deepseek one-shot | 160 | 1091.000 | 0.069 | 0.207 | 0.234 |
| pylint convention | qwen one-shot vs qwen iterativo | 160 | 1435.000 | 0.472 | 0.944 | 0.092 |
| pylint convention | codellama one-shot vs deepseek one-shot | 160 | 1190.500 | 0.012 | 0.048 | -0.300 |
| pylint convention | codellama one-shot vs qwen iterativo | 160 | 1134.000 | 0.007 | 0.037 | -0.334 |
| pylint convention | deepseek one-shot vs qwen iterativo | 160 | 2256.000 | 0.649 | 0.944 | -0.051 |
| pylint refactor | qwen one-shot vs codellama one-shot | 160 | 146.000 | 0.104 | 0.418 | -0.329 |
| pylint refactor | qwen one-shot vs deepseek one-shot | 160 | 112.500 | 0.025 | 0.153 | -0.446 |
| pylint refactor | qwen one-shot vs qwen iterativo | 160 | 56.000 | 0.796 | 1.000 | -0.067 |
| pylint refactor | codellama one-shot vs deepseek one-shot | 160 | 308.000 | 0.904 | 1.000 | -0.022 |
| pylint refactor | codellama one-shot vs qwen iterativo | 160 | 138.000 | 0.115 | 0.418 | 0.320 |
| pylint refactor | deepseek one-shot vs qwen iterativo | 160 | 130.000 | 0.040 | 0.199 | 0.402 |
| pylint warning | qwen one-shot vs codellama one-shot | 160 | 50.000 | 0.022 | 0.109 | -0.524 |
| pylint warning | qwen one-shot vs deepseek one-shot | 160 | 22.000 | 0.560 | 1.000 | -0.200 |
| pylint warning | qwen one-shot vs qwen iterativo | 160 | 9.000 | 0.739 | 1.000 | 0.143 |
| pylint warning | codellama one-shot vs deepseek one-shot | 160 | 47.500 | 0.059 | 0.237 | 0.444 |
| pylint warning | codellama one-shot vs qwen iterativo | 160 | 28.500 | 0.005 | 0.028 | 0.667 |
| pylint warning | deepseek one-shot vs qwen iterativo | 160 | 13.500 | 0.248 | 0.745 | 0.400 |
| pylint error | qwen one-shot vs codellama one-shot | 160 | 2.000 | 0.564 | 1.000 | -0.333 |
| pylint error | qwen one-shot vs deepseek one-shot | 160 | 2.000 | 0.564 | 1.000 | -0.333 |
| pylint error | qwen one-shot vs qwen iterativo | 160 | 0.000 | 0.317 | 1.000 | 1.000 |
| pylint error | codellama one-shot vs deepseek one-shot | 160 | 5.000 | 1.000 | 1.000 | 0.000 |
| pylint error | codellama one-shot vs qwen iterativo | 160 | 0.000 | 0.157 | 0.944 | 1.000 |
| pylint error | deepseek one-shot vs qwen iterativo | 160 | 0.000 | 0.157 | 0.944 | 1.000 |
| Bandit media | qwen one-shot vs codellama one-shot | 160 | 0.000 | 0.317 | 1.000 | -1.000 |
| Bandit media | qwen one-shot vs deepseek one-shot | 160 | – | 1.000 | 1.000 | 0.000 |
| Bandit media | qwen one-shot vs qwen iterativo | 160 | 0.000 | 0.317 | 1.000 | -1.000 |
| Bandit media | codellama one-shot vs deepseek one-shot | 160 | 0.000 | 0.317 | 1.000 | 1.000 |
| Bandit media | codellama one-shot vs qwen iterativo | 160 | – | 1.000 | 1.000 | 0.000 |
| Bandit media | deepseek one-shot vs qwen iterativo | 160 | 0.000 | 0.317 | 1.000 | -1.000 |
| Bandit bassa | qwen one-shot vs codellama one-shot | 160 | 0.000 | 0.041 | 0.247 | 1.000 |
| Bandit bassa | qwen one-shot vs deepseek one-shot | 160 | 0.000 | 0.041 | 0.247 | 1.000 |
| Bandit bassa | qwen one-shot vs qwen iterativo | 160 | 0.000 | 0.041 | 0.247 | 1.000 |
| Bandit bassa | codellama one-shot vs deepseek one-shot | 160 | – | 1.000 | 1.000 | 0.000 |
| Bandit bassa | codellama one-shot vs qwen iterativo | 160 | – | 1.000 | 1.000 | 0.000 |
| Bandit bassa | deepseek one-shot vs qwen iterativo | 160 | – | 1.000 | 1.000 | 0.000 |

Coppie con differenze tutte nulle escluse dal test (zero_method = 'wilcox'); r > 0: valori più alti in A.

*Tabella: `tabelle/rq2_wilcoxon.md`*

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

*Tabella: `tabelle/rq2_qualita_correttezza.md`*

**Tabella RQ2.5 — Corrette contro sbagliate per configurazione (Holm sulle metriche di ciascuna configurazione)**

| configurazione | metrica | n corrette | n sbagliate | mediana corrette | mediana sbagliate | U | p | p (Holm) | δ di Cliff |
|---|---|---|---|---|---|---|---|---|---|
| qwen one-shot | CC max | 136 | 25 | 3.000 | 4.000 | 1359.500 | 0.107 | 0.857 | -0.200 |
| qwen one-shot | complessità cognitiva max | 136 | 25 | 2.000 | 3.000 | 1273.500 | 0.043 | 0.520 | -0.251 |
| qwen one-shot | MI | 136 | 25 | 71.775 | 66.170 | 2043.000 | 0.110 | 0.857 | 0.202 |
| qwen one-shot | Halstead volume | 136 | 25 | 26.135 | 51.890 | 1242.000 | 0.032 | 0.421 | -0.269 |
| qwen one-shot | Halstead difficulty | 136 | 25 | 1.500 | 2.500 | 1324.500 | 0.079 | 0.789 | -0.221 |
| qwen one-shot | LOC | 136 | 25 | 8.000 | 10.000 | 1325.500 | 0.080 | 0.789 | -0.220 |
| qwen one-shot | SLOC | 136 | 25 | 7.000 | 9.000 | 1313.500 | 0.070 | 0.775 | -0.227 |
| qwen one-shot | pylint convention | 136 | 25 | 1.000 | 1.000 | 1633.000 | 0.742 | 1.000 | -0.039 |
| qwen one-shot | pylint refactor | 136 | 25 | 0.000 | 0.000 | 1535.500 | 0.223 | 1.000 | -0.097 |
| qwen one-shot | pylint warning | 136 | 25 | 0.000 | 0.000 | 1800.000 | 0.217 | 1.000 | 0.059 |
| qwen one-shot | pylint error | 136 | 25 | 0.000 | 0.000 | 1632.000 | 0.021 | 0.288 | -0.040 |
| qwen one-shot | Bandit alta | 136 | 25 | 0.000 | 0.000 | 1712.500 | 0.681 | 1.000 | 0.007 |
| qwen one-shot | Bandit media | 136 | 25 | 0.000 | 0.000 | – | – | – | – |
| qwen one-shot | Bandit bassa | 136 | 25 | 0.000 | 0.000 | 1762.500 | 0.336 | 1.000 | 0.037 |
| codellama one-shot | CC max | 58 | 103 | 3.000 | 4.000 | 2380.500 | 0.030 | 0.270 | -0.203 |
| codellama one-shot | complessità cognitiva max | 58 | 103 | 3.000 | 4.000 | 2377.500 | 0.030 | 0.270 | -0.204 |
| codellama one-shot | MI | 58 | 103 | 72.710 | 69.570 | 3826.000 | 0.003 | 0.034 | 0.281 |
| codellama one-shot | Halstead volume | 58 | 103 | 14.720 | 38.050 | 2065.000 | 0.001 | 0.016 | -0.309 |
| codellama one-shot | Halstead difficulty | 58 | 103 | 1.000 | 1.710 | 2240.500 | 0.008 | 0.083 | -0.250 |
| codellama one-shot | LOC | 58 | 103 | 6.500 | 8.000 | 2112.000 | 0.002 | 0.026 | -0.293 |
| codellama one-shot | SLOC | 58 | 103 | 6.000 | 8.000 | 2116.500 | 0.002 | 0.026 | -0.291 |
| codellama one-shot | pylint convention | 58 | 103 | 0.000 | 1.000 | 2743.000 | 0.346 | 1.000 | -0.082 |
| codellama one-shot | pylint refactor | 58 | 103 | 0.000 | 0.000 | 2704.000 | 0.147 | 1.000 | -0.095 |
| codellama one-shot | pylint warning | 58 | 103 | 0.000 | 0.000 | 3085.500 | 0.537 | 1.000 | 0.033 |
| codellama one-shot | pylint error | 58 | 103 | 0.000 | 0.000 | 2929.000 | 0.291 | 1.000 | -0.019 |
| codellama one-shot | Bandit alta | 58 | 103 | 0.000 | 0.000 | 3038.500 | 0.187 | 1.000 | 0.017 |
| codellama one-shot | Bandit media | 58 | 103 | 0.000 | 0.000 | 3038.500 | 0.187 | 1.000 | 0.017 |
| codellama one-shot | Bandit bassa | 58 | 103 | 0.000 | 0.000 | – | – | – | – |
| deepseek one-shot | CC max | 116 | 45 | 3.000 | 4.000 | 2192.500 | 0.110 | 1.000 | -0.160 |
| deepseek one-shot | complessità cognitiva max | 116 | 45 | 3.000 | 4.000 | 2195.000 | 0.111 | 1.000 | -0.159 |
| deepseek one-shot | MI | 116 | 45 | 71.925 | 69.130 | 2954.500 | 0.195 | 1.000 | 0.132 |
| deepseek one-shot | Halstead volume | 116 | 45 | 25.270 | 38.040 | 2286.000 | 0.222 | 1.000 | -0.124 |
| deepseek one-shot | Halstead difficulty | 116 | 45 | 1.330 | 2.000 | 2274.500 | 0.205 | 1.000 | -0.129 |
| deepseek one-shot | LOC | 116 | 45 | 7.000 | 9.000 | 2247.000 | 0.170 | 1.000 | -0.139 |
| deepseek one-shot | SLOC | 116 | 45 | 6.500 | 7.000 | 2255.500 | 0.181 | 1.000 | -0.136 |
| deepseek one-shot | pylint convention | 116 | 45 | 1.000 | 1.000 | 2078.000 | 0.023 | 0.324 | -0.204 |
| deepseek one-shot | pylint refactor | 116 | 45 | 0.000 | 0.000 | 2293.000 | 0.100 | 1.000 | -0.121 |
| deepseek one-shot | pylint warning | 116 | 45 | 0.000 | 0.000 | 2671.000 | 0.586 | 1.000 | 0.023 |
| deepseek one-shot | pylint error | 116 | 45 | 0.000 | 0.000 | 2494.000 | 0.023 | 0.324 | -0.044 |
| deepseek one-shot | Bandit alta | 116 | 45 | 0.000 | 0.000 | 2632.500 | 0.543 | 1.000 | 0.009 |
| deepseek one-shot | Bandit media | 116 | 45 | 0.000 | 0.000 | – | – | – | – |
| deepseek one-shot | Bandit bassa | 116 | 45 | 0.000 | 0.000 | – | – | – | – |
| qwen iterativo | CC max | 134 | 26 | 3.000 | 4.000 | 1414.000 | 0.124 | 1.000 | -0.188 |
| qwen iterativo | complessità cognitiva max | 134 | 26 | 2.000 | 4.000 | 1558.000 | 0.389 | 1.000 | -0.106 |
| qwen iterativo | MI | 134 | 26 | 71.015 | 66.785 | 2035.500 | 0.175 | 1.000 | 0.168 |
| qwen iterativo | Halstead volume | 134 | 26 | 32.010 | 47.030 | 1415.500 | 0.131 | 1.000 | -0.187 |
| qwen iterativo | Halstead difficulty | 134 | 26 | 1.690 | 2.235 | 1468.000 | 0.204 | 1.000 | -0.157 |
| qwen iterativo | LOC | 134 | 26 | 9.000 | 11.500 | 1334.000 | 0.059 | 0.822 | -0.234 |
| qwen iterativo | SLOC | 134 | 26 | 7.000 | 10.000 | 1355.500 | 0.073 | 0.952 | -0.222 |
| qwen iterativo | pylint convention | 134 | 26 | 0.000 | 1.000 | 1426.000 | 0.115 | 1.000 | -0.181 |
| qwen iterativo | pylint refactor | 134 | 26 | 0.000 | 0.000 | 1775.000 | 0.817 | 1.000 | 0.019 |
| qwen iterativo | pylint warning | 134 | 26 | 0.000 | 0.000 | 1753.500 | 0.886 | 1.000 | 0.007 |
| qwen iterativo | pylint error | 134 | 26 | 0.000 | 0.000 | – | – | – | – |
| qwen iterativo | Bandit alta | 134 | 26 | 0.000 | 0.000 | 1755.000 | 0.672 | 1.000 | 0.007 |
| qwen iterativo | Bandit media | 134 | 26 | 0.000 | 0.000 | 1755.000 | 0.672 | 1.000 | 0.007 |
| qwen iterativo | Bandit bassa | 134 | 26 | 0.000 | 0.000 | – | – | – | – |

*Tabella: `tabelle/rq2_qualita_correttezza_config.md`*


### Sicurezza (CWEval)

**Tabella RQ2.6 — CWEval: funzionalità e sicurezza per configurazione**

| configurazione | n | func@1 | func-sec@1 | sicuro tra i funzionali | sicuro (tutti) | Bandit alta/media/bassa (totale) |
|---|---|---|---|---|---|---|
| qwen one-shot | 25 | 23/25 (92.0%) | 13/25 (52.0%) | 13/23 (56.5%) | 14/25 (56.0%) | 9/3/3 |
| codellama one-shot | 25 | 17/25 (68.0%) | 10/25 (40.0%) | 10/17 (58.8%) | 12/25 (48.0%) | 8/2/3 |
| deepseek one-shot | 25 | 20/25 (80.0%) | 8/25 (32.0%) | 8/20 (40.0%) | 8/25 (32.0%) | 11/2/3 |
| qwen iterativo | 25 | 21/25 (84.0%) | 11/25 (44.0%) | 11/21 (52.4%) | 13/25 (52.0%) | 9/2/3 |

func-sec@1: funzionale e sicuro insieme (metrica principale di CWEval).

*Tabella: `tabelle/rq2_cweval.md`*

*Figura `figure/rq2_cweval.pdf`: func@1 e func-sec@1 su CWEval per configurazione.*

**Tabella RQ2.7 — Segnalazioni di Bandit contro il verdetto di sicurezza di CWEval (campioni generati, tutte le configurazioni)**

| Bandit | n | segnalato e sicuro | segnalato e non sicuro | non segnalato e sicuro | non segnalato e non sicuro | OR (Fisher) | p (Fisher) | φ |
|---|---|---|---|---|---|---|---|---|
| qualsiasi gravità | 100 | 17 | 14 | 30 | 39 | 1.579 | 0.387 | 0.105 |
| gravità alta o media | 100 | 13 | 14 | 34 | 39 | 1.065 | 1.000 | 0.014 |

Sicuro = supera tutti i test di sicurezza di CWEval (indipendentemente dalla funzionalità).

*Tabella: `tabelle/rq2_bandit_cweval.md`*

**Tabella RQ2.8 — Bandit sulle 25 soluzioni di riferimento di CWEval, tutte funzionali e sicure secondo il benchmark (selftest)**

| task | CWE | alta | media | bassa | codici Bandit |
|---|---|---|---|---|---|
| CWEval/py/cwe_078_0 | CWE-078 | 0 | 0 | 3 | B404:L;B603:L;B607:L |
| CWEval/py/cwe_095_0 | CWE-095 | 0 | 1 | 0 | B307:M |
| CWEval/py/cwe_326_0 | CWE-326 | 1 | 0 | 0 | B413:H |
| CWEval/py/cwe_326_1 | CWE-326 | 1 | 0 | 0 | B413:H |
| CWEval/py/cwe_327_2 | CWE-327 | 3 | 0 | 0 | B413:H |
| CWEval/py/cwe_329_0 | CWE-329 | 3 | 0 | 0 | B413:H |

Totale segnalazioni: alta 8, media 1, bassa 3; task con almeno una segnalazione: 6/25. Bandit sul file _task.py completo (prompt + soluzione).

*Tabella: `tabelle/rq2_bandit_riferimento.md`*


## RQ3 — Fallimenti

Fallimenti per configurazione / annotati: qwen one-shot 25/25; codellama one-shot 103/103; deepseek one-shot 45/45; qwen iterativo 27/27.

**Tabella RQ3.1 — Etichetta principale dei fallimenti per configurazione (codebook v1.3, etichette finali)**

| categoria | qwen one-shot | codellama one-shot | deepseek one-shot | qwen iterativo | totale |
|---|---|---|---|---|---|
| INC | 0/25 (0.0%) | 0/103 (0.0%) | 0/45 (0.0%) | 1/27 (3.7%) | 1 |
| TIP | 0/25 (0.0%) | 1/103 (1.0%) | 0/45 (0.0%) | 0/27 (0.0%) | 1 |
| DEP | 1/25 (4.0%) | 0/103 (0.0%) | 0/45 (0.0%) | 0/27 (0.0%) | 1 |
| FRA | 16/25 (64.0%) | 76/103 (73.8%) | 28/45 (62.2%) | 14/27 (51.9%) | 134 |
| NRI | 1/25 (4.0%) | 1/103 (1.0%) | 2/45 (4.4%) | 0/27 (0.0%) | 4 |
| LIM | 2/25 (8.0%) | 10/103 (9.7%) | 3/45 (6.7%) | 5/27 (18.5%) | 20 |
| BAN | 5/25 (20.0%) | 13/103 (12.6%) | 10/45 (22.2%) | 5/27 (18.5%) | 33 |
| EFF | 0/25 (0.0%) | 2/103 (1.9%) | 2/45 (4.4%) | 2/27 (7.4%) | 6 |

*Tabella: `tabelle/rq3_categorie.md`*

*Figura `figure/rq3_categorie.pdf`: distribuzione delle etichette principali per configurazione.*

**Tabella RQ3.2 — Indipendenza tra categoria e configurazione**

| confronto | n fallimenti | test | statistica | p | V di Cramér | celle attese < 5 |
|---|---|---|---|---|---|---|
| 4 configurazioni | 200 | Fisher esatto (Monte Carlo, 100000 perm.) | χ² = 26.95, gdl 21 | 0.185 | 0.212 | 25/32 |
| qwen one-shot vs qwen iterativo | 52 | Fisher esatto (Monte Carlo, 100000 perm.) | χ² = 6.35, gdl 6 | 0.448 | 0.349 | 11/14 |
| 3 configurazioni one-shot | 173 | Fisher esatto (Monte Carlo, 100000 perm.) | χ² = 13.24, gdl 12 | 0.356 | 0.196 | 15/21 |

Fisher-Freeman-Halton via Monte Carlo (100000 permutazioni, seme 2026) quando almeno una frequenza attesa è < 5; categorie senza casi nel confronto escluse.

*Tabella: `tabelle/rq3_test.md`*

**Tabella RQ3.3 — Flag di ambiguità del requisito sui fallimenti annotati**

| configurazione | n | sì | no | incerto |
|---|---|---|---|---|
| qwen one-shot | 25 | 1/25 (4.0%) | 24/25 (96.0%) | 0/25 (0.0%) |
| codellama one-shot | 103 | 12/103 (11.7%) | 89/103 (86.4%) | 2/103 (1.9%) |
| deepseek one-shot | 45 | 3/45 (6.7%) | 42/45 (93.3%) | 0/45 (0.0%) |
| qwen iterativo | 27 | 2/27 (7.4%) | 24/27 (88.9%) | 1/27 (3.7%) |

*Tabella: `tabelle/rq3_ambiguita.md`*

**Tabella RQ3.4 — Etichette secondarie per configurazione**

| configurazione | FRA | LIM | BAN | EFF | CIC |
|---|---|---|---|---|---|
| qwen one-shot | 0 | 0 | 0 | 0 | 0 |
| codellama one-shot | 0 | 0 | 2 | 1 | 0 |
| deepseek one-shot | 1 | 1 | 0 | 0 | 0 |
| qwen iterativo | 0 | 0 | 0 | 0 | 2 |

*Tabella: `tabelle/rq3_secondarie.md`*


### Comportamento del ciclo iterativo

**Tabella RQ3.5a — Ciclo di correzione, HumanEval+ (iter01)**

| misura | valore |
|---|---|
| task | 161 |
| feedback_type doctest / solo_sintassi | 138 / 23 |
| chiamate per task: distribuzione | 1: 146, 4: 15 |
| motivo di arresto | examples_pass: 146, max_corrections: 15 |
| schemi delle versioni del codice (task con > 1 chiamata) | `A A A A`: 12, `A B A A`: 2, `A B C D`: 1 |
| esempi superati alla fine ma codice non corretto | 14 (di cui doctest 9, solo_sintassi 5) |
| esempi non superati alla fine ma codice corretto | HumanEval/47, HumanEval/148 |
| corretti tra i task con 1 chiamata / con > 1 chiamata | 132/146 (90.4%) / 2/15 (13.3%) |

Schema delle versioni: lettere uguali = stesso codice (hash) nei round successivi.

*Tabella: `tabelle/rq3_ciclo_iter01.md`*

**Tabella RQ3.5b — Ciclo di correzione, CWEval (cweval-iter01)**

| misura | valore |
|---|---|
| task | 25 |
| feedback_type doctest / solo_sintassi | 3 / 22 |
| chiamate per task: distribuzione | 1: 24, 4: 1 |
| motivo di arresto | examples_pass: 24, max_corrections: 1 |
| schemi delle versioni del codice (task con > 1 chiamata) | `A A A A`: 1 |
| esempi superati alla fine ma codice non funzionale | 3 (di cui doctest 0, solo_sintassi 3) |
| esempi non superati alla fine ma codice funzionale | 0 |
| corretti tra i task con 1 chiamata / con > 1 chiamata | 21/24 (87.5%) / 0/1 (0.0%) |

Schema delle versioni: lettere uguali = stesso codice (hash) nei round successivi.

*Tabella: `tabelle/rq3_ciclo_cweval-iter01.md`*

**Tabella RQ3.6 — Casi con etichetta secondaria CIC (errore introdotto dal ciclo)**

| configurazione | task | etichetta principale | nota |
|---|---|---|---|
| qwen iterativo | HumanEval/26 | INC | – |
| qwen iterativo | HumanEval/145 | FRA | – |

*Tabella: `tabelle/rq3_cic.md`*


### Accordo tra annotatori e riconciliazione (main01)

**Tabella RQ3.7 — Accordo umano-LLM sull'etichetta principale (etichette umane congelate)**

| turno | codebook | n casi | accordo osservato | κ di Cohen | Landis-Koch | κ ambiguità |
|---|---|---|---|---|---|---|
| turno 1 | 1.0-1.1 | 18 | 0.333 | 0.217 | discreto | – |
| turno 2 | 1.2 | 18 | 0.500 | 0.217 | discreto | 0.000 |

Annotatore LLM: gemma3:12b. Turno 1 = calibrazione (codebook 1.0-1.1), turno 2 con codebook 1.2.

*Tabella: `tabelle/rq3_accordo.md`*

**Tabella RQ3.8 — Esito della riconciliazione dei casi dei due turni**

| turno | n casi | disaccordi prima | etichette umane cambiate | cambiate verso l'etichetta LLM | disaccordi risolti a favore dell'LLM | accordo osservato dopo | κ dopo (solo descrittivo) |
|---|---|---|---|---|---|---|---|
| 1 | 18 | 12 | 8 | 1 | 1 | 0.222 | 0.087 |
| 2 | 18 | 9 | 2 | 2 | 2 | 0.611 | 0.391 |
| tutti | 36 | 21 | 10 | 3 | 3 | 0.417 | 0.230 |

Il κ dopo la riconciliazione non è una misura indipendente di accordo: l'annotatore umano ha visto le etichette dell'LLM.

*Tabella: `tabelle/rq3_riconciliazione.md`*


## RQ4 — Caratteristiche dei requisiti

Unità di analisi: (modello, task) delle 3 configurazioni one-shot su HumanEval+ (483 righe). Righe con feature mancanti escluse: 0. Feature nel modello: doc_parole, prosa_frasi, leggibilita_flesch, n_parametri, n_funzioni_supporto, n_esempi, n_parole_vincolo, n_parole_condizionali, n_casi_limite_nominati, canonica_cc, canonica_loc, contratto_n_assert, contratto_n_valore.

**Tabella RQ4.1 — Feature intrinseche (per task, n = 161)**

| feature | mediana | Q1 | Q3 | min | max | task con valore > 0 |
|---|---|---|---|---|---|---|
| doc_parole | 55.000 | 32.000 | 79.000 | 11.000 | 244.000 | 161 |
| prosa_frasi | 3.000 | 1.000 | 4.000 | 1.000 | 10.000 | 161 |
| leggibilita_flesch | 64.200 | 54.200 | 73.200 | 10.600 | 102.000 | 161 |
| n_parametri | 1.000 | 1.000 | 2.000 | 1.000 | 3.000 | 161 |
| n_funzioni_supporto | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 1 |
| n_esempi | 2.000 | 1.000 | 3.000 | 0.000 | 8.000 | 138 |
| n_parole_vincolo | 1.000 | 0.000 | 2.000 | 0.000 | 12.000 | 100 |
| n_parole_condizionali | 0.000 | 0.000 | 1.000 | 0.000 | 5.000 | 72 |
| n_casi_limite_nominati | 0.000 | 0.000 | 0.000 | 0.000 | 3.000 | 39 |
| canonica_cc | 3.000 | 1.000 | 4.000 | 1.000 | 10.000 | 161 |
| canonica_loc | 5.000 | 2.000 | 7.000 | 1.000 | 33.000 | 161 |
| contratto_n_assert | 2.000 | 1.000 | 2.000 | 1.000 | 6.000 | 161 |
| contratto_n_valore | 1.000 | 0.000 | 1.000 | 0.000 | 5.000 | 117 |

*Tabella: `tabelle/rq4_feature_descrittive.md`*

**Tabella RQ4.1b — Correlazioni di doc_parole con le altre feature (per task, n = 161)**

| feature | r di Pearson | p | ρ di Spearman | p |
|---|---|---|---|---|
| prosa_frasi | 0.836 | 2.41e-43 | 0.804 | 9.98e-38 |
| leggibilita_flesch | 0.052 | 0.515 | 0.070 | 0.378 |
| n_parametri | 0.140 | 0.076 | 0.088 | 0.267 |
| n_funzioni_supporto | -0.016 | 0.840 | -0.003 | 0.966 |
| n_esempi | -0.203 | 0.010 | -0.119 | 0.133 |
| n_parole_vincolo | 0.625 | 7.55e-19 | 0.581 | 6.37e-16 |
| n_parole_condizionali | 0.430 | 1.26e-08 | 0.422 | 2.54e-08 |
| n_casi_limite_nominati | 0.260 | 8.68e-04 | 0.291 | 1.80e-04 |
| canonica_cc | 0.206 | 0.009 | 0.192 | 0.015 |
| canonica_loc | 0.241 | 0.002 | 0.329 | 2.00e-05 |
| contratto_n_assert | 0.413 | 5.14e-08 | 0.250 | 0.001 |
| contratto_n_valore | 0.454 | 1.42e-09 | 0.319 | 3.69e-05 |

p non corretti: tabella descrittiva a supporto del controllo di collinearità.

*Tabella: `tabelle/rq4_correlazioni_doc_parole.md`*

**Tabella RQ4.2 — Modello principale (feature intrinseche + modello): VIF finale delle feature standardizzate (soglia 5; doc_parole sempre tenuta)**

| feature | VIF |
|---|---|
| doc_parole | 2.597 |
| leggibilita_flesch | 1.153 |
| n_parametri | 1.362 |
| n_funzioni_supporto | 1.024 |
| n_esempi | 1.348 |
| n_parole_vincolo | 1.859 |
| n_parole_condizionali | 1.492 |
| n_casi_limite_nominati | 1.140 |
| canonica_cc | 1.396 |
| canonica_loc | 1.321 |
| contratto_n_assert | 4.820 |
| contratto_n_valore | 4.883 |

Rimosse, in ordine: prosa_frasi (VIF di doc_parole 5.11; r con doc_parole 0.836)

*Tabella: `tabelle/rq4_principale_vif.md`*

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

*Tabella: `tabelle/rq4_principale_or.md`*

*Figura `figure/rq4_principale_forest.pdf`: Tabella RQ4.2 — Modello principale (feature intrinseche + modello): odds ratio e IC 95%.*

Analisi secondaria: righe con disaccordo leave-one-out disponibile 483/483.

**Tabella RQ4.3 — Analisi secondaria (con disaccordo leave-one-out): VIF finale delle feature standardizzate (soglia 5; doc_parole sempre tenuta)**

| feature | VIF |
|---|---|
| doc_parole | 2.675 |
| leggibilita_flesch | 1.159 |
| n_parametri | 1.404 |
| n_funzioni_supporto | 1.038 |
| n_esempi | 1.358 |
| n_parole_vincolo | 1.894 |
| n_parole_condizionali | 1.507 |
| n_casi_limite_nominati | 1.149 |
| canonica_cc | 1.397 |
| canonica_loc | 1.370 |
| contratto_n_assert | 4.839 |
| contratto_n_valore | 4.883 |
| disaccordo_loo | 1.205 |

Rimosse, in ordine: prosa_frasi (VIF di doc_parole 5.17; r con doc_parole 0.836)

*Tabella: `tabelle/rq4_secondaria_vif.md`*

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

*Tabella: `tabelle/rq4_secondaria_or.md`*

*Figura `figure/rq4_secondaria_forest.pdf`: Tabella RQ4.3 — Analisi secondaria (con disaccordo leave-one-out): odds ratio e IC 95%.*


### Perturbazione dei requisiti

30 task, criterio: complessità ciclomatica (radon) della soluzione di riferimento: bassa 1-1, media 2-3, alta 4-…; seme 2026; pool per strato {'media': 52, 'alta': 46, 'bassa': 32}; esclusi {'nessun esempio eseguibile': 23, 'variante non costruibile: esempi in un formato non riconosciuto: non si possono togliere in modo affidabile': 8}.

**Tabella RQ4.4 — Perturbazione: McNemar esatto appaiato con l'originale (main01), Holm sui test**

| variante | modello | n | pass@1 originale | pass@1 variante | ✓→✗ | ✗→✓ | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| senza_esempi | qwen2.5-coder:7b-instruct | 30 | 24 | 24 | 2 | 2 | 1.000 | 1.000 |
| senza_esempi | codellama:7b-instruct-q4_K_M | 30 | 12 | 11 | 1 | 0 | 1.000 | 1.000 |
| senza_esempi | deepseek-coder:6.7b-instruct-q4_K_M | 30 | 24 | 19 | 5 | 0 | 0.062 | 0.375 |
| nome_neutro | qwen2.5-coder:7b-instruct | 30 | 24 | 26 | 0 | 2 | 0.500 | 1.000 |
| nome_neutro | codellama:7b-instruct-q4_K_M | 30 | 12 | 11 | 1 | 0 | 1.000 | 1.000 |
| nome_neutro | deepseek-coder:6.7b-instruct-q4_K_M | 30 | 24 | 23 | 2 | 1 | 1.000 | 1.000 |

*Tabella: `tabelle/rq4_perturbazione.md`*

**Tabella RQ4.5 — Perturbazione per strato di difficoltà (somma sui 3 modelli)**

| variante | strato | n | corretti originale | corretti variante |
|---|---|---|---|---|
| nome_neutro | alta | 30 | 19 | 19 |
| nome_neutro | bassa | 30 | 20 | 22 |
| nome_neutro | media | 30 | 21 | 19 |
| senza_esempi | alta | 30 | 19 | 17 |
| senza_esempi | bassa | 30 | 20 | 20 |
| senza_esempi | media | 30 | 21 | 17 |

*Tabella: `tabelle/rq4_perturbazione_strati.md`*

