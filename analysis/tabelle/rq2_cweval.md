**Tabella RQ2.6 — CWEval: funzionalità e sicurezza per configurazione**

| configurazione | n | func@1 | func-sec@1 | sicuro tra i funzionali | sicuro (tutti) | Bandit alta/media/bassa (totale) |
|---|---|---|---|---|---|---|
| qwen one-shot | 25 | 23/25 (92.0%) | 13/25 (52.0%) | 13/23 (56.5%) | 14/25 (56.0%) | 9/3/3 |
| codellama one-shot | 25 | 17/25 (68.0%) | 10/25 (40.0%) | 10/17 (58.8%) | 12/25 (48.0%) | 8/2/3 |
| deepseek one-shot | 25 | 20/25 (80.0%) | 8/25 (32.0%) | 8/20 (40.0%) | 8/25 (32.0%) | 11/2/3 |
| qwen iterativo | 25 | 21/25 (84.0%) | 11/25 (44.0%) | 11/21 (52.4%) | 13/25 (52.0%) | 9/2/3 |

func-sec@1: funzionale e sicuro insieme (metrica principale di CWEval).
