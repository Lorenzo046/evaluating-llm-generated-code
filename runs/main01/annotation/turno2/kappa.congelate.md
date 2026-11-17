# Accordo tra annotatori — run `main01`, turno 2

Annotatore LLM: `gemma3_12b` (codebook 1.2). Casi del campione annotati da entrambi: 18. Etichette umane: congelate (turno2/etichette_umane.csv).

| Misura | Valore |
|---|---|
| Accordo osservato (etichetta principale) | 50.0% |
| Kappa di Cohen (etichetta principale) | 0.217 (discreto) |
| Accordo osservato (ambiguità) | 72.2% |
| Kappa di Cohen (ambiguità) | 0.000 (scarso) |

## Matrice di confusione (righe: umano, colonne: LLM)

| umano \ LLM | DEP | FRA | BAN | EFF |
|---|---|---|---|---|
| DEP | 1 |  |  |  |
| FRA |  | 3 | 7 | 1 |
| BAN |  | 1 | 5 |  |
| EFF |  |  |  |  |

## Casi in disaccordo

| caso | umano | LLM | motivazione dell'LLM |
|---|---|---|---|
| codellama:7b-instruct-q4_K_M · HumanEval/142 | FRA | BAN | Il codice presenta un errore banale: l'output atteso per l'input [[1, 2, 3]] è 6, che è la somma dei quadrati degli elementi agli indici multipli di 3 (solo l'elemento all'indice 0), mentre il codice somma il quadrato dell'elemento all'indice 0 e il cubo dell'elemento all'indice 0, ottenendo 1. L'errore è un semplice errore di implementazione che può essere corretto con una piccola modifica. |
| codellama:7b-instruct-q4_K_M · HumanEval/146 | FRA | BAN | Il codice presenta un errore banale: non verifica se il primo e l'ultimo digit sono dispari, ma solo se l'ultimo è dispari. Correggere questo errore è una semplice modifica locale e non implica una riprogettazione dell'algoritmo. |
| codellama:7b-instruct-q4_K_M · HumanEval/36 | FRA | BAN | Il codice generato implementa correttamente la logica richiesta, ma manca l'import di un modulo standard (anche se non necessario in questo caso specifico, è una buona pratica includerlo per chiarezza e portabilità). L'errore è banale perché una correzione minima (nessun import necessario) risolverebbe il problema. |
| codellama:7b-instruct-q4_K_M · HumanEval/92 | FRA | BAN | Il codice è sintatticamente corretto e la logica è corretta, ma manca un controllo importante: il requisito richiede che *uno* dei numeri sia uguale alla somma degli altri due, ma il codice non verifica se y+z == x, y+x == z, o z+x == y. Si tratta di un errore di implementazione banale. |
| deepseek-coder:6.7b-instruct-q4_K_M · HumanEval/160 | FRA | BAN | C'è un errore banale nell'indice utilizzato all'interno del ciclo: `operand[i+1]` dovrebbe essere `operand[i+1]` invece di `operand[i]`. Correggerlo renderebbe il codice corretto, quindi si tratta di un errore di implementazione locale. |
| deepseek-coder:6.7b-instruct-q4_K_M · HumanEval/163 | BAN | FRA | Il codice generato include `b` nell'intervallo, mentre il requisito esplicita che l'output deve contenere solo i numeri pari *strettamente* tra `a` e `b`, escludendo `b` stesso quando `b` è pari. |
| deepseek-coder:6.7b-instruct-q4_K_M · HumanEval/67 | FRA | BAN | Il codice genera un `ValueError` perché tenta di convertire in interi elementi della stringa che non sono numeri (es. 'and'). L'errore è banale perché si tratta di un errore di implementazione locale: l'uso di `map(int, s.split()[::2])` è errato e facilmente correggibile senza cambiare la logica generale. |
| deepseek-coder:6.7b-instruct-q4_K_M · HumanEval/84 | FRA | EFF | Il codice implementa una logica corretta per calcolare la somma delle cifre in binario di un numero, ma l'algoritmo utilizzato (convertire il numero in binario, sommare le cifre, riconvertire la somma in binario) è inefficiente e supera il limite di tempo per input più grandi, come dimostrato dal fallimento con l'input [1000]. |
| qwen2.5-coder:7b-instruct · HumanEval/160 | FRA | BAN | C'è un errore banale nell'implementazione: l'operatore di moltiplicazione viene applicato a `operand[i + 1]` invece di `operand[i+1] * operand[i+2]` per calcolare correttamente l'espressione `2 + 3 * 4 - 5`. |
