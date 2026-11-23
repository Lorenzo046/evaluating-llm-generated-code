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
