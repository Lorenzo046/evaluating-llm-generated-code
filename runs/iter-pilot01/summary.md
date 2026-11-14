# Riepilogo run `iter-pilot01`

pass@1 base = supera i test originali HumanEval; pass@1 plus = supera anche i test estesi HumanEval+ (= 'corretti'). Metriche di codice calcolate solo sui campioni con codice estratto valido.

| modello | n | corretti | parziali | errati | invalidi | pass@1 base | pass@1 plus | pass-rate medio | CC max medio | Cog max medio | MI medio | SLOC medio | pylint C/R/W/E | Bandit H/M/L | s/gen medio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aider+qwen2.5-coder:7b-instruct-q4_K_M | 20 | 16 | 3 | 1 | 0 | 80% | 80% | 0.88 | 3.58 | 2.26 | 81.92 | 7.68 | 20/2/2/0 | 1/1/0 | 180.58 |

## Tipi di fallimento (parziali + errati)

| tipo | aider+qwen2.5-coder:7b-instruct-q4_K_M |
|---|---|
| missing_entry_point | 1 |
| wrong_output | 3 |

## Esito per problema

| task | aider+qwen2.5-coder:7b-instruct-q4_K_M |
|---|---|
| HumanEval/0 | ✅ 1006/1006 |
| HumanEval/20 | ✅ 1005/1005 |
| HumanEval/26 | ❌ 0/865 |
| HumanEval/28 | ✅ 864/864 |
| HumanEval/30 | ✅ 1003/1003 |
| HumanEval/60 | ✅ 164/164 |
| HumanEval/64 | ✅ 999/999 |
| HumanEval/84 | ✅ 216/216 |
| HumanEval/110 | ✅ 1007/1007 |
| HumanEval/115 | 🟡 412/806 |
| HumanEval/128 | ✅ 1003/1003 |
| HumanEval/131 | ✅ 237/237 |
| HumanEval/134 | 🟡 998/1001 |
| HumanEval/143 | ✅ 1007/1007 |
| HumanEval/145 | 🟡 43/1006 |
| HumanEval/149 | ✅ 986/986 |
| HumanEval/153 | ✅ 203/203 |
| HumanEval/156 | ✅ 220/220 |
| HumanEval/160 | ✅ 452/452 |
| HumanEval/162 | ✅ 1004/1004 |
