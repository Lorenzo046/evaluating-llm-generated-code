**Tabella RQ1.1 — pass@1 su HumanEval+ (161 task, un campione greedy per task)**

| configurazione | n | pass@1 base | IC 95% (Wilson) | pass@1 plus | IC 95% (Wilson) |
|---|---|---|---|---|---|
| qwen one-shot | 161 | 140/161 (87.0%) | [0.809, 0.913] | 136/161 (84.5%) | [0.781, 0.893] |
| codellama one-shot | 161 | 70/161 (43.5%) | [0.361, 0.512] | 58/161 (36.0%) | [0.290, 0.437] |
| deepseek one-shot | 161 | 124/161 (77.0%) | [0.699, 0.828] | 116/161 (72.0%) | [0.647, 0.784] |
| qwen iterativo | 161 | 143/161 (88.8%) | [0.830, 0.928] | 134/161 (83.2%) | [0.767, 0.882] |

pass@1 base: supera i test originali HumanEval; pass@1 plus: supera anche i test estesi di HumanEval+.
