# Riepilogo run `pilot01`

pass@1 base = supera i test originali HumanEval; pass@1 plus = supera anche i test estesi HumanEval+ (= 'corretti'). Metriche di codice calcolate solo sui campioni con codice estratto valido.

| modello | n | corretti | parziali | errati | invalidi | pass@1 base | pass@1 plus | pass-rate medio | CC max medio | MI medio | SLOC medio | Bandit H/M/L | s/gen medio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| codellama:7b-instruct | 20 | 8 | 10 | 2 | 0 | 40% | 40% | 0.58 | 3.95 | 87.7 | 8.47 | 1/1/0 | 90.69 |
| deepseek-coder:6.7b-instruct | 20 | 12 | 8 | 0 | 0 | 65% | 60% | 0.75 | 3.45 | 83.49 | 8.15 | 1/0/0 | 78.12 |
| qwen2.5-coder:7b-instruct | 20 | 15 | 5 | 0 | 0 | 80% | 75% | 0.83 | 3.6 | 84.65 | 8.15 | 1/0/8 | 52.22 |

## Tipi di fallimento (parziali + errati)

| tipo | codellama:7b-instruct | deepseek-coder:6.7b-instruct | qwen2.5-coder:7b-instruct |
|---|---|---|---|
| exception:IndexError | 0 | 1 | 0 |
| exception:SyntaxError | 1 | 0 | 0 |
| exception:ValueError | 1 | 0 | 0 |
| syntax_error | 1 | 0 | 0 |
| wrong_output | 9 | 7 | 5 |

## Esito per problema

| task | codellama:7b-instruct | deepseek-coder:6.7b-instruct | qwen2.5-coder:7b-instruct |
|---|---|---|---|
| HumanEval/0 | ✅ 1006/1006 | ✅ 1006/1006 | ✅ 1006/1006 |
| HumanEval/20 | 🟡 1004/1005 | ✅ 1005/1005 | ✅ 1005/1005 |
| HumanEval/26 | 🟡 25/865 | 🟡 25/865 | 🟡 25/865 |
| HumanEval/28 | ✅ 864/864 | ✅ 864/864 | ✅ 864/864 |
| HumanEval/30 | ✅ 1003/1003 | ✅ 1003/1003 | ✅ 1003/1003 |
| HumanEval/60 | ✅ 164/164 | ✅ 164/164 | ✅ 164/164 |
| HumanEval/64 | 🟡 162/999 | 🟡 998/999 | ✅ 999/999 |
| HumanEval/84 | 🟡 5/216 | 🟡 5/216 | ✅ 216/216 |
| HumanEval/110 | 🟡 566/1007 | ✅ 1007/1007 | ✅ 1007/1007 |
| HumanEval/115 | ❌ 0/806 | 🟡 412/806 | 🟡 412/806 |
| HumanEval/128 | 🟡 34/1003 | 🟡 342/1003 | ✅ 1003/1003 |
| HumanEval/131 | 🟡 212/237 | 🟡 219/237 | ✅ 237/237 |
| HumanEval/134 | 🟡 412/1001 | ✅ 1001/1001 | 🟡 935/1001 |
| HumanEval/143 | ✅ 1007/1007 | ✅ 1007/1007 | ✅ 1007/1007 |
| HumanEval/145 | 🟡 25/1006 | 🟡 43/1006 | 🟡 43/1006 |
| HumanEval/149 | 🟡 452/986 | ✅ 986/986 | ✅ 986/986 |
| HumanEval/153 | ✅ 203/203 | ✅ 203/203 | ✅ 203/203 |
| HumanEval/156 | ✅ 220/220 | ✅ 220/220 | ✅ 220/220 |
| HumanEval/160 | ❌ 0/452 | 🟡 70/452 | 🟡 70/452 |
| HumanEval/162 | ✅ 1004/1004 | ✅ 1004/1004 | ✅ 1004/1004 |
