# Confronto one-shot vs iterativo — `iter01` vs `main01`

- iterativo: `aider+qwen2.5-coder:7b-instruct-q4_K_M` (digest dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364)
- one-shot: `qwen2.5-coder:7b-instruct` in `main01` (digest dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364)
- stesso modello (digest identico): **sì**
- task confrontati: 161

## pass@1 (corretti = test base + plus)

| sottoinsieme | n | one-shot | iterativo | pass@1 base (solo test originali) | ✗→✓ | ✓→✗ | McNemar p |
|---|---|---|---|---|---|---|---|
| tutti | 161 | 136 (84%) | 134 (83%) | 87% → 89% | 8 | 10 | 0.815 |
| feedback doctest | 138 | 117 (85%) | 116 (84%) | 88% → 90% | 7 | 8 | 1.000 |
| feedback solo_sintassi | 23 | 19 (83%) | 18 (78%) | 83% → 83% | 1 | 2 | 1.000 |

## Il ciclo di feedback

- chiamate al modello per task: media 1.28; distribuzione {1: 146, 4: 15}
- motivo di arresto: {'examples_pass': 146, 'max_corrections': 15}
- parametri verificati su tutte le chiamate: 161/161
- task con esempi eseguibili, esempi superati alla fine vs corretto sui test HumanEval+: esempi ✓ e corretto 114, esempi ✓ ma non corretto 9, esempi ✗ ma corretto 2, esempi ✗ e non corretto 13
- costo: tempo 111.0 → 412.5 min; token generati 30693 → 66270 (iterativo: somma su tutte le chiamate)

## Per task

| task | feedback | one-shot | iterativo | chiamate | check | arresto |
|---|---|---|---|---|---|---|
| HumanEval/0 | doctest | ✅ 1006/1006 | ✅ 1006/1006 | 1 | P | examples_pass |
| HumanEval/1 | doctest | ✅ 87/87 | ✅ 87/87 | 1 | P | examples_pass |
| HumanEval/2 | doctest | ✅ 974/974 | ✅ 974/974 | 1 | P | examples_pass |
| HumanEval/3 | doctest | ✅ 904/904 | ✅ 904/904 | 1 | P | examples_pass |
| HumanEval/4 | doctest | ✅ 788/788 | ✅ 788/788 | 1 | P | examples_pass |
| HumanEval/5 | doctest | ✅ 156/156 | ✅ 156/156 | 1 | P | examples_pass |
| HumanEval/6 | doctest | ✅ 69/69 | ✅ 69/69 | 1 | P | examples_pass |
| HumanEval/7 | doctest | ✅ 182/182 | ✅ 182/182 | 1 | P | examples_pass |
| HumanEval/8 | doctest | ✅ 1005/1005 | ✅ 1005/1005 | 1 | P | examples_pass |
| HumanEval/9 | doctest | ✅ 963/963 | ✅ 963/963 | 1 | P | examples_pass |
| HumanEval/10 | doctest | 🟡 53/785 | 🟡 2/785 | 4 | FFFF | max_corrections |
| HumanEval/11 | doctest | ✅ 408/408 | ✅ 408/408 | 1 | P | examples_pass |
| HumanEval/12 | doctest | ✅ 936/936 | ✅ 936/936 | 1 | P | examples_pass |
| HumanEval/13 | doctest | ✅ 991/991 | ✅ 991/991 | 1 | P | examples_pass |
| HumanEval/14 | doctest | ✅ 906/906 | ✅ 906/906 | 1 | P | examples_pass |
| HumanEval/15 | doctest | ✅ 137/137 | ✅ 137/137 | 1 | P | examples_pass |
| HumanEval/16 | doctest | ✅ 1005/1005 | ✅ 1005/1005 | 1 | P | examples_pass |
| HumanEval/17 | doctest | ✅ 220/220 | ✅ 220/220 | 1 | P | examples_pass |
| HumanEval/18 | doctest | ✅ 1004/1004 | ✅ 1004/1004 | 1 | P | examples_pass |
| HumanEval/19 | doctest | ✅ 133/133 | 🟡 2/133 | 4 | FFFF | max_corrections |
| HumanEval/20 | doctest | ✅ 1005/1005 | ✅ 1005/1005 | 1 | P | examples_pass |
| HumanEval/21 | doctest | ✅ 1004/1004 | ✅ 1004/1004 | 1 | P | examples_pass |
| HumanEval/22 | doctest | 🟡 790/956 | 🟡 790/956 | 1 | P | examples_pass |
| HumanEval/23 | doctest | ✅ 967/967 | ✅ 967/967 | 1 | P | examples_pass |
| HumanEval/24 | doctest | ✅ 173/173 | ✅ 173/173 | 1 | P | examples_pass |
| HumanEval/25 | doctest | ✅ 146/146 | ✅ 146/146 | 1 | P | examples_pass |
| HumanEval/26 | doctest | 🟡 25/865 | ❌ 0/865 | 4 | FFFF | max_corrections |
| HumanEval/27 | doctest | ✅ 976/976 | ✅ 976/976 | 1 | P | examples_pass |
| HumanEval/28 | doctest | ✅ 864/864 | ✅ 864/864 | 1 | P | examples_pass |
| HumanEval/29 | doctest | ✅ 998/998 | ✅ 998/998 | 1 | P | examples_pass |
| HumanEval/30 | doctest | ✅ 1003/1003 | ✅ 1003/1003 | 1 | P | examples_pass |
| HumanEval/31 | doctest | ✅ 167/167 | ✅ 167/167 | 1 | P | examples_pass |
| HumanEval/33 | doctest | ✅ 965/965 | ✅ 965/965 | 1 | P | examples_pass |
| HumanEval/34 | doctest | ✅ 904/904 | ✅ 904/904 | 1 | P | examples_pass |
| HumanEval/35 | doctest | ✅ 940/940 | ✅ 940/940 | 1 | P | examples_pass |
| HumanEval/36 | doctest | ✅ 156/156 | ✅ 156/156 | 1 | P | examples_pass |
| HumanEval/37 | doctest | ✅ 977/977 | ✅ 977/977 | 1 | P | examples_pass |
| HumanEval/39 | doctest | ❌ 0/12 | 🟡 11/12 | 1 | P | examples_pass |
| HumanEval/40 | doctest | ✅ 988/988 | ✅ 988/988 | 1 | P | examples_pass |
| HumanEval/41 | solo_sintassi | ✅ 83/83 | ✅ 83/83 | 1 | P | examples_pass |
| HumanEval/42 | doctest | ✅ 1002/1002 | ✅ 1002/1002 | 1 | P | examples_pass |
| HumanEval/43 | doctest | ✅ 983/983 | ✅ 983/983 | 1 | P | examples_pass |
| HumanEval/44 | doctest | ✅ 478/478 | ✅ 478/478 | 1 | P | examples_pass |
| HumanEval/45 | doctest | ✅ 1003/1003 | ✅ 1003/1003 | 1 | P | examples_pass |
| HumanEval/46 | doctest | ✅ 136/136 | ✅ 136/136 | 1 | P | examples_pass |
| HumanEval/47 | doctest | ✅ 1000/1000 | ✅ 1000/1000 | 4 | FFFF | max_corrections |
| HumanEval/48 | doctest | ✅ 996/996 | ✅ 996/996 | 1 | P | examples_pass |
| HumanEval/49 | doctest | ✅ 990/990 | 🟡 989/990 | 1 | P | examples_pass |
| HumanEval/51 | solo_sintassi | ✅ 1004/1004 | ✅ 1004/1004 | 1 | P | examples_pass |
| HumanEval/52 | doctest | ✅ 425/425 | ✅ 425/425 | 1 | P | examples_pass |
| HumanEval/53 | doctest | ✅ 971/971 | ✅ 971/971 | 1 | P | examples_pass |
| HumanEval/54 | doctest | ✅ 1006/1006 | ✅ 1006/1006 | 1 | P | examples_pass |
| HumanEval/55 | doctest | ✅ 50/50 | 🟡 1/50 | 4 | FFFF | max_corrections |
| HumanEval/56 | doctest | ✅ 1012/1012 | ✅ 1012/1012 | 1 | P | examples_pass |
| HumanEval/57 | doctest | ✅ 979/979 | ✅ 979/979 | 1 | P | examples_pass |
| HumanEval/58 | doctest | ✅ 989/989 | ✅ 989/989 | 1 | P | examples_pass |
| HumanEval/59 | doctest | ✅ 179/179 | ✅ 179/179 | 1 | P | examples_pass |
| HumanEval/60 | doctest | ✅ 164/164 | ✅ 164/164 | 1 | P | examples_pass |
| HumanEval/61 | doctest | ✅ 1011/1011 | ✅ 1011/1011 | 1 | P | examples_pass |
| HumanEval/62 | doctest | ✅ 953/953 | ✅ 953/953 | 1 | P | examples_pass |
| HumanEval/63 | doctest | ✅ 70/70 | ✅ 70/70 | 1 | P | examples_pass |
| HumanEval/64 | doctest | ✅ 999/999 | ✅ 999/999 | 1 | P | examples_pass |
| HumanEval/65 | doctest | 🟡 977/987 | ✅ 987/987 | 1 | P | examples_pass |
| HumanEval/66 | doctest | ✅ 1008/1008 | ✅ 1008/1008 | 1 | P | examples_pass |
| HumanEval/67 | solo_sintassi | ✅ 348/348 | ✅ 348/348 | 1 | P | examples_pass |
| HumanEval/68 | solo_sintassi | ✅ 1008/1008 | ✅ 1008/1008 | 1 | P | examples_pass |
| HumanEval/69 | doctest | ✅ 1025/1025 | ✅ 1025/1025 | 1 | P | examples_pass |
| HumanEval/70 | doctest | ✅ 984/984 | ✅ 984/984 | 1 | P | examples_pass |
| HumanEval/71 | doctest | ✅ 1009/1009 | ✅ 1009/1009 | 1 | P | examples_pass |
| HumanEval/72 | doctest | ✅ 697/697 | ✅ 697/697 | 1 | P | examples_pass |
| HumanEval/73 | doctest | ✅ 970/970 | ✅ 970/970 | 1 | P | examples_pass |
| HumanEval/74 | doctest | ✅ 986/986 | ✅ 986/986 | 1 | P | examples_pass |
| HumanEval/75 | doctest | 🟡 82/97 | ✅ 97/97 | 1 | P | examples_pass |
| HumanEval/76 | doctest | 🟡 904/907 | 🟡 884/907 | 1 | P | examples_pass |
| HumanEval/77 | doctest | 🟡 168/173 | ✅ 173/173 | 1 | P | examples_pass |
| HumanEval/78 | solo_sintassi | ✅ 1013/1013 | ✅ 1013/1013 | 1 | P | examples_pass |
| HumanEval/79 | doctest | ✅ 202/202 | ✅ 202/202 | 1 | P | examples_pass |
| HumanEval/80 | solo_sintassi | ✅ 949/949 | ✅ 949/949 | 1 | P | examples_pass |
| HumanEval/81 | solo_sintassi | ✅ 1006/1006 | ✅ 1006/1006 | 1 | P | examples_pass |
| HumanEval/82 | doctest | ✅ 978/978 | ✅ 978/978 | 1 | P | examples_pass |
| HumanEval/83 | solo_sintassi | 🟡 1/109 | 🟡 1/109 | 1 | P | examples_pass |
| HumanEval/84 | solo_sintassi | ✅ 216/216 | ✅ 216/216 | 1 | P | examples_pass |
| HumanEval/85 | doctest | ✅ 998/998 | ✅ 998/998 | 1 | P | examples_pass |
| HumanEval/86 | doctest | ✅ 1007/1007 | ✅ 1007/1007 | 1 | P | examples_pass |
| HumanEval/87 | doctest | ✅ 213/213 | ✅ 213/213 | 1 | P | examples_pass |
| HumanEval/88 | doctest | ✅ 1007/1007 | ✅ 1007/1007 | 1 | P | examples_pass |
| HumanEval/89 | doctest | ✅ 1008/1008 | ✅ 1008/1008 | 1 | P | examples_pass |
| HumanEval/90 | doctest | ✅ 829/829 | ✅ 829/829 | 1 | P | examples_pass |
| HumanEval/91 | doctest | 🟡 908/1006 | 🟡 908/1006 | 1 | P | examples_pass |
| HumanEval/92 | doctest | ✅ 1010/1010 | ✅ 1010/1010 | 1 | P | examples_pass |
| HumanEval/93 | doctest | 🟡 16/1005 | 🟡 16/1005 | 4 | FFFF | max_corrections |
| HumanEval/94 | solo_sintassi | ✅ 1009/1009 | ✅ 1009/1009 | 1 | P | examples_pass |
| HumanEval/95 | doctest | 🟡 329/524 | ✅ 524/524 | 1 | P | examples_pass |
| HumanEval/96 | doctest | ✅ 190/190 | 🟡 2/190 | 4 | FFFF | max_corrections |
| HumanEval/97 | doctest | ✅ 985/985 | 🟡 544/985 | 1 | P | examples_pass |
| HumanEval/98 | doctest | ✅ 1007/1007 | ✅ 1007/1007 | 1 | P | examples_pass |
| HumanEval/99 | doctest | ✅ 715/715 | ✅ 715/715 | 1 | P | examples_pass |
| HumanEval/100 | doctest | ✅ 117/117 | ✅ 117/117 | 1 | P | examples_pass |
| HumanEval/101 | doctest | ✅ 1006/1006 | ✅ 1006/1006 | 1 | P | examples_pass |
| HumanEval/102 | doctest | ✅ 952/952 | ✅ 952/952 | 1 | P | examples_pass |
| HumanEval/103 | doctest | ✅ 951/951 | ✅ 951/951 | 1 | P | examples_pass |
| HumanEval/104 | doctest | ✅ 1003/1003 | ✅ 1003/1003 | 1 | P | examples_pass |
| HumanEval/105 | solo_sintassi | ✅ 1004/1004 | ✅ 1004/1004 | 1 | P | examples_pass |
| HumanEval/106 | doctest | ✅ 108/108 | ✅ 108/108 | 1 | P | examples_pass |
| HumanEval/107 | solo_sintassi | ✅ 177/177 | ✅ 177/177 | 1 | P | examples_pass |
| HumanEval/108 | doctest | ✅ 1008/1008 | ✅ 1008/1008 | 1 | P | examples_pass |
| HumanEval/109 | doctest | ✅ 958/958 | 🟡 906/958 | 1 | P | examples_pass |
| HumanEval/110 | doctest | ✅ 1007/1007 | ✅ 1007/1007 | 1 | P | examples_pass |
| HumanEval/111 | doctest | ✅ 663/663 | ✅ 663/663 | 1 | P | examples_pass |
| HumanEval/112 | solo_sintassi | ✅ 1006/1006 | ✅ 1006/1006 | 1 | P | examples_pass |
| HumanEval/113 | doctest | ✅ 986/986 | ✅ 986/986 | 1 | P | examples_pass |
| HumanEval/114 | doctest | ✅ 1012/1012 | ✅ 1012/1012 | 1 | P | examples_pass |
| HumanEval/115 | solo_sintassi | 🟡 412/806 | 🟡 412/806 | 1 | P | examples_pass |
| HumanEval/116 | doctest | ✅ 730/730 | 🟡 729/730 | 4 | FFFF | max_corrections |
| HumanEval/117 | doctest | ✅ 1014/1014 | ✅ 1014/1014 | 1 | P | examples_pass |
| HumanEval/118 | doctest | ✅ 1013/1013 | ✅ 1013/1013 | 1 | P | examples_pass |
| HumanEval/119 | doctest | ✅ 660/660 | ✅ 660/660 | 1 | P | examples_pass |
| HumanEval/120 | solo_sintassi | ✅ 1011/1011 | ✅ 1011/1011 | 1 | P | examples_pass |
| HumanEval/121 | doctest | 🟡 48/1005 | ✅ 1005/1005 | 1 | P | examples_pass |
| HumanEval/122 | solo_sintassi | ✅ 1005/1005 | 🟡 760/1005 | 1 | P | examples_pass |
| HumanEval/123 | doctest | ✅ 143/143 | ✅ 143/143 | 1 | P | examples_pass |
| HumanEval/124 | doctest | 🟡 990/1001 | 🟡 989/1001 | 1 | P | examples_pass |
| HumanEval/125 | doctest | ✅ 812/812 | ✅ 812/812 | 1 | P | examples_pass |
| HumanEval/126 | doctest | ✅ 1012/1012 | ✅ 1012/1012 | 1 | P | examples_pass |
| HumanEval/127 | doctest | 🟡 368/588 | 🟡 368/588 | 4 | FFFF | max_corrections |
| HumanEval/128 | doctest | ✅ 1003/1003 | ✅ 1003/1003 | 1 | P | examples_pass |
| HumanEval/129 | solo_sintassi | 🟡 52/199 | 🟡 24/199 | 1 | P | examples_pass |
| HumanEval/130 | doctest | 🟡 5/125 | ❌ 0/125 | 4 | FFFF | max_corrections |
| HumanEval/131 | doctest | ✅ 237/237 | ✅ 237/237 | 1 | P | examples_pass |
| HumanEval/132 | doctest | 🟡 251/1014 | 🟡 251/1014 | 4 | FFFF | max_corrections |
| HumanEval/133 | solo_sintassi | ✅ 1010/1010 | ✅ 1010/1010 | 1 | P | examples_pass |
| HumanEval/134 | doctest | 🟡 935/1001 | 🟡 998/1001 | 4 | FFFF | max_corrections |
| HumanEval/135 | doctest | ✅ 975/975 | ✅ 975/975 | 1 | P | examples_pass |
| HumanEval/136 | doctest | ✅ 1009/1009 | ✅ 1009/1009 | 1 | P | examples_pass |
| HumanEval/137 | doctest | ✅ 1008/1008 | ✅ 1008/1008 | 1 | P | examples_pass |
| HumanEval/138 | doctest | ✅ 121/121 | ✅ 121/121 | 1 | P | examples_pass |
| HumanEval/139 | doctest | ✅ 131/131 | ✅ 131/131 | 1 | P | examples_pass |
| HumanEval/140 | doctest | ✅ 1005/1005 | ✅ 1005/1005 | 1 | P | examples_pass |
| HumanEval/141 | doctest | 🟡 1008/1026 | ✅ 1026/1026 | 1 | P | examples_pass |
| HumanEval/142 | solo_sintassi | ✅ 1008/1008 | 🟡 70/1008 | 1 | P | examples_pass |
| HumanEval/143 | solo_sintassi | ✅ 1007/1007 | ✅ 1007/1007 | 1 | P | examples_pass |
| HumanEval/144 | doctest | ✅ 1011/1011 | ✅ 1011/1011 | 1 | P | examples_pass |
| HumanEval/145 | doctest | 🟡 43/1006 | 🟡 43/1006 | 4 | FFFF | max_corrections |
| HumanEval/146 | doctest | ✅ 995/995 | ✅ 995/995 | 1 | P | examples_pass |
| HumanEval/147 | solo_sintassi | ✅ 119/119 | ✅ 119/119 | 1 | P | examples_pass |
| HumanEval/148 | doctest | ✅ 982/982 | ✅ 982/982 | 4 | FFFF | max_corrections |
| HumanEval/149 | solo_sintassi | ✅ 986/986 | ✅ 986/986 | 1 | P | examples_pass |
| HumanEval/150 | doctest | ✅ 1008/1008 | ✅ 1008/1008 | 1 | P | examples_pass |
| HumanEval/151 | doctest | ✅ 1006/1006 | ✅ 1006/1006 | 1 | P | examples_pass |
| HumanEval/152 | doctest | ✅ 1004/1004 | ✅ 1004/1004 | 1 | P | examples_pass |
| HumanEval/153 | doctest | ✅ 203/203 | ✅ 203/203 | 1 | P | examples_pass |
| HumanEval/154 | doctest | ✅ 1006/1006 | 🟡 1003/1006 | 1 | P | examples_pass |
| HumanEval/155 | doctest | 🟡 255/257 | ✅ 257/257 | 1 | P | examples_pass |
| HumanEval/156 | doctest | ✅ 220/220 | ✅ 220/220 | 1 | P | examples_pass |
| HumanEval/157 | doctest | ✅ 1011/1011 | ✅ 1011/1011 | 1 | P | examples_pass |
| HumanEval/158 | doctest | ✅ 907/907 | ✅ 907/907 | 1 | P | examples_pass |
| HumanEval/159 | doctest | ✅ 982/982 | ✅ 982/982 | 1 | P | examples_pass |
| HumanEval/160 | solo_sintassi | 🟡 70/452 | ✅ 452/452 | 1 | P | examples_pass |
| HumanEval/161 | doctest | ✅ 991/991 | ✅ 991/991 | 1 | P | examples_pass |
| HumanEval/162 | doctest | ✅ 1004/1004 | ✅ 1004/1004 | 1 | P | examples_pass |
| HumanEval/163 | doctest | 🟡 19/986 | 🟡 19/986 | 4 | FFFF | max_corrections |
