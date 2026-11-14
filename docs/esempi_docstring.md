# Esempi nelle docstring di HumanEval+ — censimento per la configurazione iterativa

Il feedback della configurazione iterativa viene **solo** dagli esempi scritti nella docstring del requisito
(`check_examples.py`). Questo documento conta quanti task ne hanno e in che forma.
Dettaglio per task: [`esempi_docstring.csv`](esempi_docstring.csv). Per rigenerarlo:
`python check_examples.py census --canonical` (con Docker attivo).

## Risultato (161 task, esclusi HumanEval/32, /38, /50)

| categoria | task | feedback_type |
|---|---|---|
| `doctest`: solo esempi `>>>` | 71 | doctest |
| `prosa`: solo esempi in prosa con chiamata esplicita (`f(x) == y`, `f(x) ➞ y`, …) | 64 | doctest |
| `misto`: entrambi | 3 | doctest |
| `altro_formato`: esempi presenti ma non eseguibili senza interpretarli | 20 | solo_sintassi |
| `nessuno`: nessun esempio | 3 | solo_sintassi |
| **totale con esempi eseguibili** | **138** (86%) | doctest |
| **totale solo sintassi** | **23** (14%) | solo_sintassi |

In tutto gli esempi eseguibili sono 392: 174 doctest e 218 in prosa.

`feedback_type` finisce in `feedback_types.csv` e `iterative.csv` di ogni run iterativa: è la variabile
da incrociare in RQ3/RQ4. Per i 23 task `solo_sintassi` il feedback si riduce a "il file si importa e
definisce la funzione", cioè ai soli errori di sintassi, di caricamento o di nome della funzione.

- `altro_formato` (20): HumanEval/67, 68, 78, 80, 81, 84, 94, 105, 107, 112, 115, 120, 122, 129, 133, 142, 143, 147, 149, 160.
  Sono di quattro tipi:
  - schemi "Input / Output" (es. /68, /115, /143);
  - frasi "For lst = [...] the output should be 14" (/78, /94, /133);
  - esempi che chiamano un nome diverso da quello della funzione (/81 `grade_equation` invece di `numerical_letter_grade`);
  - valori non letterali (/67 `-> 19 - 5 - 6 = 8`, /80 `is_happy(a)` senza virgolette).
- `nessuno` (3): HumanEval/41, 51, 83.

## Regole di estrazione (da dichiarare nella tesi)

Le regole sono meccaniche e usano solo il testo del prompt. Le implementa [`pilot/examples.py`](../pilot/examples.py).

1. **Doctest.** Le righe `>>>` sono lette con `doctest.DocTestParser` della libreria standard.
   - Se l'output atteso è un letterale Python, si confronta il **valore** restituito (`==`). Così `"21"` e `'21'`
     contano come lo stesso esito: un doctest stretto, che confronta il testo, li considererebbe diversi.
   - In 14 esempi (6 task) HumanEval scrive `>>> f(x) == y` senza la riga `True` sotto. Questi esempi vengono letti come
     "il confronto deve valere True". Un doctest stretto si aspetterebbe nessun output e boccerebbe anche la soluzione giusta.
   - Solo 2 esempi (/12, /116) usano il confronto testuale standard.
2. **Prosa.** Vale una riga che contiene una chiamata esplicita della funzione `entry_point(...)`, seguita da un
   separatore e da un valore atteso. I separatori ammessi sono `==`, `==>`, `=>`, `➞`, `->`, `→`, `=`, `returns`, `should return`, anche dopo `#`.
   Argomenti e valore atteso devono essere letterali Python. L'unica normalizzazione è `true`/`false`/`none` →
   `True`/`False`/`None` (/76). Il confronto è `==`.
3. Il resto non viene convertito, per non interpretare il requisito al posto del modello.

## Esempi contraddetti dalla soluzione di riferimento

Il censimento esegue anche la soluzione canonica sugli esempi estratti. È solo una misura descrittiva:
la soluzione canonica **non** entra mai nel feedback, e gli esempi non vengono filtrati in base a essa,
perché sarebbe una fuga d'informazione. In 4 task almeno un esempio è contraddetto:

| task | esempi superati dalla canonica | causa |
|---|---|---|
| HumanEval/47 | 1/2 | esempio sbagliato nel dataset (`median([-10, 4, 6, 1000, 10, 20])` → `15.0`, la mediana è 8.0) |
| HumanEval/116 | 0/3 | esempi incoerenti con il testo del requisito (noto in letteratura) |
| HumanEval/130 | 1/3 | `tri(1) = 3`, `tri(4) = 3` definiscono la successione, non l'output della funzione (che è una lista) |
| HumanEval/148 | 2/3 | `("Venus")` in Python è una stringa, non una tupla di un elemento |

In questi task il feedback può spingere il modello **lontano** dalla soluzione corretta. Va dichiarato come
minaccia alla validità e conviene guardarli a parte nell'analisi di RQ4. /47 e /116 sono errori del dataset;
/130 e /148 nascono dalla lettura letterale della prosa.
