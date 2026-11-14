# Confronto one-shot vs iterativo — `iter-pilot01` vs `main01`

- iterativo: `aider+qwen2.5-coder:7b-instruct-q4_K_M` (digest dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364)
- one-shot: `qwen2.5-coder:7b-instruct` in `main01` (digest dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364)
- stesso modello (digest identico): **sì**
- task confrontati: 20

## pass@1 (corretti = test base + plus)

| sottoinsieme | n | one-shot | iterativo | pass@1 base (solo test originali) | ✗→✓ | ✓→✗ | McNemar p |
|---|---|---|---|---|---|---|---|
| tutti | 20 | 15 (75%) | 16 (80%) | 80% → 80% | 1 | 0 | 1.000 |
| feedback doctest | 15 | 12 (80%) | 12 (80%) | 87% → 80% | 0 | 0 | 1.000 |
| feedback solo_sintassi | 5 | 3 (60%) | 4 (80%) | 60% → 80% | 1 | 0 | 1.000 |

## Il ciclo di feedback

- chiamate al modello per task: media 1.45; distribuzione {1: 17, 4: 3}
- motivo di arresto: {'examples_pass': 17, 'max_corrections': 3}
- parametri verificati su tutte le chiamate: 20/20
- task con esempi eseguibili, esempi superati alla fine vs corretto sui test HumanEval+: esempi ✓ e corretto 12, esempi ✓ ma non corretto 0, esempi ✗ ma corretto 0, esempi ✗ e non corretto 3
- costo: tempo 15.0 → 60.2 min; token generati 4100 → 9496 (iterativo: somma su tutte le chiamate)

## Per task

| task | feedback | one-shot | iterativo | chiamate | check | arresto |
|---|---|---|---|---|---|---|
| HumanEval/0 | doctest | ✅ 1006/1006 | ✅ 1006/1006 | 1 | P | examples_pass |
| HumanEval/20 | doctest | ✅ 1005/1005 | ✅ 1005/1005 | 1 | P | examples_pass |
| HumanEval/26 | doctest | 🟡 25/865 | ❌ 0/865 | 4 | FFFF | max_corrections |
| HumanEval/28 | doctest | ✅ 864/864 | ✅ 864/864 | 1 | P | examples_pass |
| HumanEval/30 | doctest | ✅ 1003/1003 | ✅ 1003/1003 | 1 | P | examples_pass |
| HumanEval/60 | doctest | ✅ 164/164 | ✅ 164/164 | 1 | P | examples_pass |
| HumanEval/64 | doctest | ✅ 999/999 | ✅ 999/999 | 1 | P | examples_pass |
| HumanEval/84 | solo_sintassi | ✅ 216/216 | ✅ 216/216 | 1 | P | examples_pass |
| HumanEval/110 | doctest | ✅ 1007/1007 | ✅ 1007/1007 | 1 | P | examples_pass |
| HumanEval/115 | solo_sintassi | 🟡 412/806 | 🟡 412/806 | 1 | P | examples_pass |
| HumanEval/128 | doctest | ✅ 1003/1003 | ✅ 1003/1003 | 1 | P | examples_pass |
| HumanEval/131 | doctest | ✅ 237/237 | ✅ 237/237 | 1 | P | examples_pass |
| HumanEval/134 | doctest | 🟡 935/1001 | 🟡 998/1001 | 4 | FFFF | max_corrections |
| HumanEval/143 | solo_sintassi | ✅ 1007/1007 | ✅ 1007/1007 | 1 | P | examples_pass |
| HumanEval/145 | doctest | 🟡 43/1006 | 🟡 43/1006 | 4 | FFFF | max_corrections |
| HumanEval/149 | solo_sintassi | ✅ 986/986 | ✅ 986/986 | 1 | P | examples_pass |
| HumanEval/153 | doctest | ✅ 203/203 | ✅ 203/203 | 1 | P | examples_pass |
| HumanEval/156 | doctest | ✅ 220/220 | ✅ 220/220 | 1 | P | examples_pass |
| HumanEval/160 | solo_sintassi | 🟡 70/452 | ✅ 452/452 | 1 | P | examples_pass |
| HumanEval/162 | doctest | ✅ 1004/1004 | ✅ 1004/1004 | 1 | P | examples_pass |
