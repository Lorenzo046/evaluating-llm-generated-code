**Tabella RQ1.3a — McNemar esatto a coppie (pass@1 plus), correzione di Holm sui 6 confronti**

| coppia A vs B | b (A ✓, B ✗) | c (A ✗, B ✓) | statistica min(b, c) | p | p (Holm) | Δ pass@1 A − B (punti %) | OR discordanti b/c |
|---|---|---|---|---|---|---|---|
| qwen one-shot vs codellama one-shot | 82 | 4 | 4 | 5.76e-20 | 2.88e-19 | 48.447 | 20.500 |
| qwen one-shot vs deepseek one-shot | 25 | 5 | 5 | 3.25e-04 | 9.75e-04 | 12.422 | 5.000 |
| qwen one-shot vs qwen iterativo | 10 | 8 | 8 | 0.815 | 0.815 | 1.242 | 1.250 |
| codellama one-shot vs deepseek one-shot | 4 | 62 | 4 | 2.08e-14 | 8.33e-14 | -36.025 | 0.065 |
| codellama one-shot vs qwen iterativo | 2 | 78 | 2 | 5.36e-21 | 3.22e-20 | -47.205 | 0.026 |
| deepseek one-shot vs qwen iterativo | 11 | 29 | 11 | 0.006 | 0.013 | -11.180 | 0.379 |

OR con correzione di Haldane (+0,5) quando b o c è 0.
