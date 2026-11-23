**Tabella RQ4.4 — Perturbazione: McNemar esatto appaiato con l'originale (main01), Holm sui test**

| variante | modello | n | pass@1 originale | pass@1 variante | ✓→✗ | ✗→✓ | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| senza_esempi | qwen2.5-coder:7b-instruct | 30 | 24 | 24 | 2 | 2 | 1.000 | 1.000 |
| senza_esempi | codellama:7b-instruct-q4_K_M | 30 | 12 | 11 | 1 | 0 | 1.000 | 1.000 |
| senza_esempi | deepseek-coder:6.7b-instruct-q4_K_M | 30 | 24 | 19 | 5 | 0 | 0.062 | 0.375 |
| nome_neutro | qwen2.5-coder:7b-instruct | 30 | 24 | 26 | 0 | 2 | 0.500 | 1.000 |
| nome_neutro | codellama:7b-instruct-q4_K_M | 30 | 12 | 11 | 1 | 0 | 1.000 | 1.000 |
| nome_neutro | deepseek-coder:6.7b-instruct-q4_K_M | 30 | 24 | 23 | 2 | 1 | 1.000 | 1.000 |
