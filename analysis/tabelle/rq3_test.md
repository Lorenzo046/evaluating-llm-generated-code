**Tabella RQ3.2 — Indipendenza tra categoria e configurazione**

| confronto | n fallimenti | test | statistica | p | V di Cramér | celle attese < 5 |
|---|---|---|---|---|---|---|
| 4 configurazioni | 200 | Fisher esatto (Monte Carlo, 100000 perm.) | χ² = 26.95, gdl 21 | 0.185 | 0.212 | 25/32 |
| qwen one-shot vs qwen iterativo | 52 | Fisher esatto (Monte Carlo, 100000 perm.) | χ² = 6.35, gdl 6 | 0.448 | 0.349 | 11/14 |
| 3 configurazioni one-shot | 173 | Fisher esatto (Monte Carlo, 100000 perm.) | χ² = 13.24, gdl 12 | 0.356 | 0.196 | 15/21 |

Fisher-Freeman-Halton via Monte Carlo (100000 permutazioni, seme 2026) quando almeno una frequenza attesa è < 5; categorie senza casi nel confronto escluse.
