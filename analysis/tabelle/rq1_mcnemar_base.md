**Tabella RQ1.3b — McNemar esatto a coppie (pass@1 base), correzione di Holm sui 6 confronti**

| coppia A vs B | b (A ✓, B ✗) | c (A ✗, B ✓) | statistica min(b, c) | p | p (Holm) | Δ pass@1 A − B (punti %) | OR discordanti b/c |
|---|---|---|---|---|---|---|---|
| qwen one-shot vs codellama one-shot | 75 | 5 | 5 | 4.25e-17 | 2.13e-16 | 43.478 | 15.000 |
| qwen one-shot vs deepseek one-shot | 22 | 6 | 6 | 0.004 | 0.007 | 9.938 | 3.667 |
| qwen one-shot vs qwen iterativo | 6 | 9 | 6 | 0.607 | 0.607 | -1.863 | 0.667 |
| codellama one-shot vs deepseek one-shot | 5 | 59 | 5 | 9.00e-13 | 3.60e-12 | -33.540 | 0.085 |
| codellama one-shot vs qwen iterativo | 2 | 75 | 2 | 3.98e-20 | 2.39e-19 | -45.342 | 0.027 |
| deepseek one-shot vs qwen iterativo | 7 | 26 | 7 | 0.001 | 0.004 | -11.801 | 0.269 |

OR con correzione di Haldane (+0,5) quando b o c è 0.
