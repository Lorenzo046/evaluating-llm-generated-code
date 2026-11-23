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
