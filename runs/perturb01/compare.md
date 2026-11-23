# Perturbazione dei requisiti — confronto appaiato con `main01`

30 task (complessità ciclomatica (radon) della soluzione di riferimento: bassa 1-1, media 2-3, alta 4-…; seme 2026). McNemar esatto per variante e modello, correzione di Holm sui 6 test. Digest uguali a main01: sì.

| variante | modello | n | pass@1 originale | pass@1 variante | ✓→✗ | ✗→✓ | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| senza_esempi | qwen2.5-coder:7b-instruct | 30 | 24 | 24 | 2 | 2 | 1.000 | 1.000 |
| senza_esempi | codellama:7b-instruct-q4_K_M | 30 | 12 | 11 | 1 | 0 | 1.000 | 1.000 |
| senza_esempi | deepseek-coder:6.7b-instruct-q4_K_M | 30 | 24 | 19 | 5 | 0 | 0.062 | 0.375 |
| nome_neutro | qwen2.5-coder:7b-instruct | 30 | 24 | 26 | 0 | 2 | 0.500 | 1.000 |
| nome_neutro | codellama:7b-instruct-q4_K_M | 30 | 12 | 11 | 1 | 0 | 1.000 | 1.000 |
| nome_neutro | deepseek-coder:6.7b-instruct-q4_K_M | 30 | 24 | 23 | 2 | 1 | 1.000 | 1.000 |

## Per strato di difficoltà (pass@1 originale → variante, somma sui modelli)

| variante | strato | originale | variante |
|---|---|---|---|
| senza_esempi | bassa | 20/30 | 20/30 |
| senza_esempi | media | 21/30 | 17/30 |
| senza_esempi | alta | 19/30 | 17/30 |
| nome_neutro | bassa | 20/30 | 22/30 |
| nome_neutro | media | 21/30 | 19/30 |
| nome_neutro | alta | 19/30 | 19/30 |
