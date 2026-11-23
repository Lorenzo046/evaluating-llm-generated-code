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
