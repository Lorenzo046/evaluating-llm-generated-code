# Accordo tra annotatori — run `main01`, turno 1

Annotatore LLM: `gemma3_12b` (codebook 1.0-1.1). Casi del campione annotati da entrambi: 18. Etichette umane: congelate (turno1/etichette_umane.csv).

| Misura | Valore |
|---|---|
| Accordo osservato (etichetta principale) | 33.3% |
| Kappa di Cohen (etichetta principale) | 0.217 (discreto) |

## Matrice di confusione (righe: umano, colonne: LLM)

| umano \ LLM | TIP | FRA | NRI | LIM | BAN | EFF | ALT |
|---|---|---|---|---|---|---|---|
| TIP | 1 |  |  | 1 | 1 |  |  |
| FRA |  | 1 |  | 3 | 3 |  |  |
| NRI |  |  |  | 1 |  |  |  |
| LIM |  |  |  | 1 |  |  |  |
| BAN |  | 1 |  |  | 2 |  |  |
| EFF |  |  |  |  |  | 1 |  |
| ALT | 1 |  |  |  | 1 |  |  |

## Casi in disaccordo

| caso | umano | LLM | motivazione dell'LLM |
|---|---|---|---|
| codellama:7b-instruct-q4_K_M · HumanEval/113 | TIP | BAN | Il codice generato contiene un errore banale: l'uso di `template.format(odd_count, i, i, i)` sostituisce 'i' con il numero di elementi dispari, ma dovrebbe sostituire 'i' con il valore di 'i' stesso, che rappresenta l'indice della stringa nella lista di input. Questo errore è facilmente correggibile con una semplice modifica nella formattazione della stringa. |
| codellama:7b-instruct-q4_K_M · HumanEval/120 | FRA | BAN | Il codice generato contiene un errore banale: ordina l'array in ordine decrescente invece di prendere i primi k elementi e ordinarli in ordine crescente, come richiesto dall'esempio 1. |
| codellama:7b-instruct-q4_K_M · HumanEval/126 | FRA | LIM | Il codice non gestisce correttamente il caso in cui la lista contiene duplicati, come specificato nel requisito. L'input [[1, 2, 2, 2, 3, 4]] dovrebbe restituire False, ma il codice restituisce True. Questo indica una mancanza di gestione di un caso limite. |
| codellama:7b-instruct-q4_K_M · HumanEval/129 | FRA | LIM | Il codice non gestisce correttamente il caso in cui k è 1 e la griglia contiene il numero 1, restituendo solo il primo elemento invece della lista corretta [1]. |
| codellama:7b-instruct-q4_K_M · HumanEval/132 | FRA | BAN | Il codice implementa una verifica di parentesi bilanciate, ma il requisito richiede la verifica di una sequenza nidificata. L'errore è banale perché si tratta di una logica errata nell'implementazione, non di un errore di sintassi, import mancante o altro. |
| codellama:7b-instruct-q4_K_M · HumanEval/33 | TIP | LIM | Il codice fallisce con l'input [[1, 2, 3]] perché tenta di accedere a un indice fuori dai limiti della lista `l_unsorted_third`. Questo indica un caso limite mancante: la logica non gestisce correttamente liste con una lunghezza non multipla di 3. |
| codellama:7b-instruct-q4_K_M · HumanEval/37 | BAN | FRA | Il codice generato ordina gli elementi agli indici pari, mentre il requisito richiede che gli elementi agli indici pari siano mantenuti come sono, e solo gli elementi agli indici dispari vengono spostati agli indici pari. |
| deepseek-coder:6.7b-instruct-q4_K_M · HumanEval/124 | ALT | BAN | Il codice generato tenta di spacchettare una stringa in tre valori usando `month, day, year = map(int, date.split('-'))`. L'errore `ValueError: too many values to unpack (expected 3)` indica che la stringa `date` non contiene esattamente tre valori separati da trattini, suggerendo un errore di implementazione locale e banale nell'elaborazione della stringa di input, non un problema di logica più profondo. |
| deepseek-coder:6.7b-instruct-q4_K_M · HumanEval/133 | FRA | BAN | Il codice generato è quasi corretto, ma non arrotonda all'intero superiore come richiesto dal requisito. Si tratta di un errore di implementazione banale, facilmente correggibile, che impedisce il corretto funzionamento della funzione. |
| deepseek-coder:6.7b-instruct-q4_K_M · HumanEval/137 | ALT | TIP | Il codice tenta di convertire entrambi gli input in float, anche quando uno di essi è una stringa che rappresenta un numero. Questo porta a un errore di tipo quando '2,3' viene interpretato come float, generando '2.3' invece di restituire la stringa originale come richiesto dal requisito. |
| qwen2.5-coder:7b-instruct · HumanEval/10 | FRA | LIM | Il codice gestisce correttamente i palindromi, ma fallisce quando l'input non e' un palindromo. L'input ['xyz'] non e' un palindromo e il codice restituisce 'xyzzyx' invece di 'xyzyx', indicando un caso limite non gestito correttamente nella logica per trovare il prefisso da invertire. |
| qwen2.5-coder:7b-instruct · HumanEval/77 | NRI | LIM | Il codice fallisce solo per input negativi, come [-1], indicando una mancanza nella gestione dei casi limite. La logica generale per numeri positivi e zero sembra corretta, quindi il fallimento è dovuto alla mancata considerazione di input negativi. |
