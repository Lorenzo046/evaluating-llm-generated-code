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
