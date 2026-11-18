# Riepilogo run `iter01`

pass@1 base = supera i test originali HumanEval; pass@1 plus = supera anche i test estesi HumanEval+ (= 'corretti'). Metriche di codice calcolate solo sui campioni con codice estratto valido.

| modello | n | corretti | parziali | errati | invalidi | pass@1 base | pass@1 plus | pass-rate medio | CC max medio | Cog max medio | MI medio | SLOC medio | pylint C/R/W/E | Bandit H/M/L | s/gen medio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aider+qwen2.5-coder:7b-instruct-q4_K_M | 161 | 134 | 25 | 2 | 0 | 89% | 83% | 0.91 | 3.75 | 3.31 | 83.34 | 8.3 | 156/28/8/0 | 1/1/0 | 153.74 |

## Tipi di fallimento (parziali + errati)

| tipo | aider+qwen2.5-coder:7b-instruct-q4_K_M |
|---|---|
| exception:IndexError | 1 |
| exception:KeyError | 1 |
| missing_entry_point | 1 |
| timeout | 2 |
| wrong_output | 22 |

## Esito per problema

| task | aider+qwen2.5-coder:7b-instruct-q4_K_M |
|---|---|
| HumanEval/0 | ✅ 1006/1006 |
| HumanEval/1 | ✅ 87/87 |
| HumanEval/2 | ✅ 974/974 |
| HumanEval/3 | ✅ 904/904 |
| HumanEval/4 | ✅ 788/788 |
| HumanEval/5 | ✅ 156/156 |
| HumanEval/6 | ✅ 69/69 |
| HumanEval/7 | ✅ 182/182 |
| HumanEval/8 | ✅ 1005/1005 |
| HumanEval/9 | ✅ 963/963 |
| HumanEval/10 | 🟡 2/785 |
| HumanEval/11 | ✅ 408/408 |
| HumanEval/12 | ✅ 936/936 |
| HumanEval/13 | ✅ 991/991 |
| HumanEval/14 | ✅ 906/906 |
| HumanEval/15 | ✅ 137/137 |
| HumanEval/16 | ✅ 1005/1005 |
| HumanEval/17 | ✅ 220/220 |
| HumanEval/18 | ✅ 1004/1004 |
| HumanEval/19 | 🟡 2/133 |
| HumanEval/20 | ✅ 1005/1005 |
| HumanEval/21 | ✅ 1004/1004 |
| HumanEval/22 | 🟡 790/956 |
| HumanEval/23 | ✅ 967/967 |
| HumanEval/24 | ✅ 173/173 |
| HumanEval/25 | ✅ 146/146 |
| HumanEval/26 | ❌ 0/865 |
| HumanEval/27 | ✅ 976/976 |
| HumanEval/28 | ✅ 864/864 |
| HumanEval/29 | ✅ 998/998 |
| HumanEval/30 | ✅ 1003/1003 |
| HumanEval/31 | ✅ 167/167 |
| HumanEval/33 | ✅ 965/965 |
| HumanEval/34 | ✅ 904/904 |
| HumanEval/35 | ✅ 940/940 |
| HumanEval/36 | ✅ 156/156 |
| HumanEval/37 | ✅ 977/977 |
| HumanEval/39 | 🟡 11/12 |
| HumanEval/40 | ✅ 988/988 |
| HumanEval/41 | ✅ 83/83 |
| HumanEval/42 | ✅ 1002/1002 |
| HumanEval/43 | ✅ 983/983 |
| HumanEval/44 | ✅ 478/478 |
| HumanEval/45 | ✅ 1003/1003 |
| HumanEval/46 | ✅ 136/136 |
| HumanEval/47 | ✅ 1000/1000 |
| HumanEval/48 | ✅ 996/996 |
| HumanEval/49 | 🟡 989/990 |
| HumanEval/51 | ✅ 1004/1004 |
| HumanEval/52 | ✅ 425/425 |
| HumanEval/53 | ✅ 971/971 |
| HumanEval/54 | ✅ 1006/1006 |
| HumanEval/55 | 🟡 1/50 |
| HumanEval/56 | ✅ 1012/1012 |
| HumanEval/57 | ✅ 979/979 |
| HumanEval/58 | ✅ 989/989 |
| HumanEval/59 | ✅ 179/179 |
| HumanEval/60 | ✅ 164/164 |
| HumanEval/61 | ✅ 1011/1011 |
| HumanEval/62 | ✅ 953/953 |
| HumanEval/63 | ✅ 70/70 |
| HumanEval/64 | ✅ 999/999 |
| HumanEval/65 | ✅ 987/987 |
| HumanEval/66 | ✅ 1008/1008 |
| HumanEval/67 | ✅ 348/348 |
| HumanEval/68 | ✅ 1008/1008 |
| HumanEval/69 | ✅ 1025/1025 |
| HumanEval/70 | ✅ 984/984 |
| HumanEval/71 | ✅ 1009/1009 |
| HumanEval/72 | ✅ 697/697 |
| HumanEval/73 | ✅ 970/970 |
| HumanEval/74 | ✅ 986/986 |
| HumanEval/75 | ✅ 97/97 |
| HumanEval/76 | 🟡 884/907 |
| HumanEval/77 | ✅ 173/173 |
| HumanEval/78 | ✅ 1013/1013 |
| HumanEval/79 | ✅ 202/202 |
| HumanEval/80 | ✅ 949/949 |
| HumanEval/81 | ✅ 1006/1006 |
| HumanEval/82 | ✅ 978/978 |
| HumanEval/83 | 🟡 1/109 |
| HumanEval/84 | ✅ 216/216 |
| HumanEval/85 | ✅ 998/998 |
| HumanEval/86 | ✅ 1007/1007 |
| HumanEval/87 | ✅ 213/213 |
| HumanEval/88 | ✅ 1007/1007 |
| HumanEval/89 | ✅ 1008/1008 |
| HumanEval/90 | ✅ 829/829 |
| HumanEval/91 | 🟡 908/1006 |
| HumanEval/92 | ✅ 1010/1010 |
| HumanEval/93 | 🟡 16/1005 |
| HumanEval/94 | ✅ 1009/1009 |
| HumanEval/95 | ✅ 524/524 |
| HumanEval/96 | 🟡 2/190 |
| HumanEval/97 | 🟡 544/985 |
| HumanEval/98 | ✅ 1007/1007 |
| HumanEval/99 | ✅ 715/715 |
| HumanEval/100 | ✅ 117/117 |
| HumanEval/101 | ✅ 1006/1006 |
| HumanEval/102 | ✅ 952/952 |
| HumanEval/103 | ✅ 951/951 |
| HumanEval/104 | ✅ 1003/1003 |
| HumanEval/105 | ✅ 1004/1004 |
| HumanEval/106 | ✅ 108/108 |
| HumanEval/107 | ✅ 177/177 |
| HumanEval/108 | ✅ 1008/1008 |
| HumanEval/109 | 🟡 906/958 |
| HumanEval/110 | ✅ 1007/1007 |
| HumanEval/111 | ✅ 663/663 |
| HumanEval/112 | ✅ 1006/1006 |
| HumanEval/113 | ✅ 986/986 |
| HumanEval/114 | ✅ 1012/1012 |
| HumanEval/115 | 🟡 412/806 |
| HumanEval/116 | 🟡 729/730 |
| HumanEval/117 | ✅ 1014/1014 |
| HumanEval/118 | ✅ 1013/1013 |
| HumanEval/119 | ✅ 660/660 |
| HumanEval/120 | ✅ 1011/1011 |
| HumanEval/121 | ✅ 1005/1005 |
| HumanEval/122 | 🟡 760/1005 |
| HumanEval/123 | ✅ 143/143 |
| HumanEval/124 | 🟡 989/1001 |
| HumanEval/125 | ✅ 812/812 |
| HumanEval/126 | ✅ 1012/1012 |
| HumanEval/127 | 🟡 368/588 |
| HumanEval/128 | ✅ 1003/1003 |
| HumanEval/129 | 🟡 24/199 |
| HumanEval/130 | ❌ 0/125 |
| HumanEval/131 | ✅ 237/237 |
| HumanEval/132 | 🟡 251/1014 |
| HumanEval/133 | ✅ 1010/1010 |
| HumanEval/134 | 🟡 998/1001 |
| HumanEval/135 | ✅ 975/975 |
| HumanEval/136 | ✅ 1009/1009 |
| HumanEval/137 | ✅ 1008/1008 |
| HumanEval/138 | ✅ 121/121 |
| HumanEval/139 | ✅ 131/131 |
| HumanEval/140 | ✅ 1005/1005 |
| HumanEval/141 | ✅ 1026/1026 |
| HumanEval/142 | 🟡 70/1008 |
| HumanEval/143 | ✅ 1007/1007 |
| HumanEval/144 | ✅ 1011/1011 |
| HumanEval/145 | 🟡 43/1006 |
| HumanEval/146 | ✅ 995/995 |
| HumanEval/147 | ✅ 119/119 |
| HumanEval/148 | ✅ 982/982 |
| HumanEval/149 | ✅ 986/986 |
| HumanEval/150 | ✅ 1008/1008 |
| HumanEval/151 | ✅ 1006/1006 |
| HumanEval/152 | ✅ 1004/1004 |
| HumanEval/153 | ✅ 203/203 |
| HumanEval/154 | 🟡 1003/1006 |
| HumanEval/155 | ✅ 257/257 |
| HumanEval/156 | ✅ 220/220 |
| HumanEval/157 | ✅ 1011/1011 |
| HumanEval/158 | ✅ 907/907 |
| HumanEval/159 | ✅ 982/982 |
| HumanEval/160 | ✅ 452/452 |
| HumanEval/161 | ✅ 991/991 |
| HumanEval/162 | ✅ 1004/1004 |
| HumanEval/163 | 🟡 19/986 |
