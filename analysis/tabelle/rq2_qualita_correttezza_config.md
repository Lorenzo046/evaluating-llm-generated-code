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
