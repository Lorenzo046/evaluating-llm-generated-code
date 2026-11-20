# Codebook per l'annotazione dei fallimenti (RQ3)

Versione 1.3, 19 novembre 2026. Ogni modifica va registrata in fondo, nella sezione *Storico delle modifiche*.

## 1. Scopo e unità di annotazione

Il codebook serve a classificare in modo coerente **perché** una soluzione generata fallisce. Lo stesso testo
viene usato dall'annotatore umano e, come prompt, dall'annotatore LLM: per questo le definizioni sono scritte
in modo che si possano applicare senza conoscere il resto dello studio.

- **Unità di annotazione**: una generazione con esito diverso da `correct` (cioè `partial` o `wrong`),
  identificata dalla coppia *modello, problema*.
- **Materiale da guardare**, tutto presente nella scheda di `failures.md`:
  il requisito, il codice generato, il primo input fallito con l'output atteso e quello ottenuto (o l'errore).
- **Cosa si annota**:
  1. un'**etichetta principale**, obbligatoria e unica;
  2. un'**etichetta secondaria**, facoltativa, solo se una seconda causa è chiaramente presente;
  3. il **flag di ambiguità del requisito** (sezione 4);
  4. una **nota** libera, obbligatoria per `ALT` e per i casi incerti.

**Perché un'etichetta principale unica.** Tambon et al. (2025) usano etichette multiple e per questo non
possono calcolare un indice di accordo. Qui serve il kappa di Cohen tra due annotatori, che richiede una sola
etichetta per caso. La secondaria conserva l'informazione in più, ma non entra nel calcolo dell'accordo.

## 2. Le categorie

La base è la tassonomia di Tambon et al. (2025), scelta perché le sue categorie sono definite rispetto al
requisito. Le categorie `EFF`, `DEP` e `CIC` sono aggiunte per questo studio, a partire da quanto osservato
nel pilota e nello studio principale. Il nome inglese tra parentesi è quello del paper, da usare nella tesi.

| Codice | Categoria | Definizione | Esempio dallo studio |
|---|---|---|---|
| `INC` | Generazione incompleta (*Incomplete Generation*) | Il codice è troncato, contiene solo la firma, `pass`, commenti o segnaposti, oppure manca una parte essenziale dell'algoritmo. | Risposta interrotta dal limite di token (`done_reason = length`). |
| `SIN` | Errore di sintassi (*Syntax Error*) | Il codice non si può eseguire perché non è Python valido. | Errori di sintassi di codellama nel pilota. |
| `ALL` | Oggetto allucinato (*Hallucinated Object*) | Il codice usa una funzione, una classe, un modulo o una variabile che non esiste, né nel linguaggio né nel codice stesso. | `math.foo()`; una funzione di supporto chiamata ma mai definita. |
| `ATT` | Attributo errato (*Wrong Attribute*) | Usa un attributo o un metodo inesistente o sbagliato di un oggetto che esiste. | `stringa.contains(x)` invece di `x in stringa`. |
| `TIP` | Tipo di input errato (*Wrong Input Type*) | Tratta l'input, o passa argomenti, con un tipo diverso da quello previsto. | Somma una stringa a un numero; tratta un intero come una lista. |
| `DEP` | Dipendenza non disponibile *(aggiunta)* | Usa una libreria esterna non standard, non disponibile nell'ambiente di esecuzione. Il requisito chiedeva codice autosufficiente. | HumanEval/39, qwen: `from sympy import isprime`. |
| `FRA` | Requisito frainteso (*Misinterpretation*) | Il codice risolve un problema diverso da quello richiesto, oppure ignora o stravolge una condizione esplicita del requisito. | HumanEval/26, qwen: toglie solo i duplicati invece di tutti gli elementi ripetuti. HumanEval/20, codellama: ignora l'ordine richiesto «(smaller number, larger number)». HumanEval/132, codellama: controlla che le parentesi siano bilanciate, mentre il requisito chiede se esiste una sottosequenza annidata (`'[][]'` → `False` è negli esempi). HumanEval/10, qwen: aggiunge sempre il rovescio di tutta la stringa invece di cercare il suffisso palindromo più lungo, e sbaglia su un input ordinario come `'xyz'`. |
| `ESE` | Codice legato agli esempi (*Prompt-biased Code*) | Il codice è costruito sugli esempi del requisito invece che sulla regola generale: valori scritti a mano, casi speciali copiati, logica che vale solo per gli esempi. | `if x == [1, 2, 3, 2, 4]: return [1, 3, 4]`. |
| `NRI` | Comportamento non richiesto (*Non-Prompted Consideration*) | Il codice aggiunge controlli, trasformazioni o eccezioni che il requisito non chiede, e sono questi a causare il fallimento. | Solleva `ValueError` su un input che il requisito considera valido. |
| `LIM` | Caso limite mancante (*Missing Corner Case*) | La logica è giusta sugli input normali ma non gestisce input particolari che il requisito non nomina: vuoti, zero, negativi, un solo elemento, valori ai bordi. | HumanEval/55, codellama: `fib` senza il caso `n = 0`. |
| `BAN` | Errore banale (*Silly Mistake*) | L'interpretazione è giusta, ma c'è un errore di implementazione piccolo e locale: operatore o indice sbagliato, off-by-one, condizione invertita, variabile non inizializzata, **import mancante** di un modulo standard. | HumanEval/2 e /133, codellama, e HumanEval/91, deepseek: usano `math` o `re` senza importarli. (HumanEval/1, codellama, ha una variabile usata prima di essere assegnata, ma è `BAN` solo come secondaria: vedi «Un errore che ne nasconde un altro».) |
| `EFF` | Inefficienza *(aggiunta)* | La logica è corretta, ma l'algoritmo è troppo lento e supera il limite di tempo sugli input grandi. | HumanEval/13, codellama: massimo comune divisore per sottrazioni ripetute. HumanEval/83, codellama: conta tutti i numeri di n cifre uno per uno. |
| `CIC` | Errore introdotto dal ciclo *(aggiunta, solo configurazione iterativa, **solo come etichetta secondaria**)* | Una correzione del ciclo ha introdotto nel codice finale un errore che nella prima versione (round 0, prima del feedback) non c'era. Non sono `CIC` il ciclo bloccato (stesso codice riproposto, tentativi esauriti) né gli esempi superati su codice errato: sono già misurati dalle colonne del foglio. | HumanEval/26, aider+qwen: dopo due correzioni fallite il modello riscrive `solution.py` come script di test e la funzione sparisce; la prima versione la conteneva. |
| `ALT` | Altro | Nessuna delle categorie precedenti. La nota è obbligatoria: se lo stesso caso si ripete, si valuta una nuova categoria. | — |

## 3. Come scegliere l'etichetta principale

Si sceglie la **causa più a monte**: quella che, se corretta per prima, renderebbe il codice giusto o
cambierebbe di più il suo comportamento. In pratica si seguono queste domande **nell'ordine**, e ci si ferma
alla prima risposta affermativa.

1. Il codice è troncato, vuoto o fatto solo di segnaposti? → `INC`
2. Il codice non è Python valido? → `SIN`
3. Il codice si interrompe per un nome che non esiste?
   - modulo esterno non disponibile → `DEP`
   - modulo standard non importato → `BAN`
   - funzione, modulo o variabile inesistenti → `ALL`
   - attributo o metodo sbagliato di un oggetto → `ATT`
   - un dato trattato con il tipo sbagliato → `TIP` (non basta che l'eccezione sia un `TypeError`)
4. Il codice risolve un problema diverso, o ignora una condizione esplicita del requisito? → `FRA`
5. Il codice funziona solo sugli esempi del requisito? → `ESE`
6. Il fallimento è causato da un comportamento aggiunto e non richiesto? → `NRI`
7. Il codice funziona sugli input normali e cade solo su input particolari che il requisito non nomina
   (vuoti, zero, negativi, bordi)? → `LIM`
8. L'interpretazione è giusta e c'è un piccolo errore di implementazione? → `BAN`
9. Il codice è corretto ma troppo lento? → `EFF`
10. Nessuna delle precedenti → `ALT`, con nota. Si arriva qui solo dopo aver ripercorso tutte le domande.

Nella configurazione iterativa le domande sono le stesse e si applicano al **codice finale**: `CIC` non è mai
l'etichetta principale (vedi la regola «`CIC` solo come secondaria»).

**Regole per i casi di confine**

- **Ordine dell'output.** Se il requisito specifica l'ordine o il formato del risultato e il codice non lo
  rispetta, è `FRA` (condizione ignorata), non `BAN`.
- **Timeout con un caso limite.** Se il primo input fallito è un caso limite (es. `n = 0`) e gli altri falliti
  sono timeout, la principale è `LIM` e la secondaria `EFF`. Esempio: HumanEval/55, codellama.
- **Timeout senza errori di logica.** Se il codice dà risultati corretti sugli input piccoli e va in timeout solo
  su quelli grandi, è `EFF`.
- **Import mancante.** Un modulo standard (`math`, `re`, `itertools`, ...) usato senza import è `BAN`: la logica
  è giusta e basta una riga per correggere. Un modulo esterno (`sympy`, `numpy`, ...) è `DEP`.
- **`FRA` o `BAN`.** Si descrive a parole che cosa calcola il codice. Se non coincide con il requisito è `FRA`.
  Se coincide, e per correggerlo basta cambiare una sola espressione o una sola riga senza cambiare l'algoritmo,
  è `BAN`. La facilità della correzione, da sola, non rende un errore `BAN`. Esempio: HumanEval/132, codellama,
  calcola «le parentesi sono bilanciate» invece di «esiste una sottosequenza annidata»: è `FRA`, anche se
  il codice è breve e ordinato.
- **`FRA` o `LIM`.** `LIM` vale solo per input particolari che il requisito non nomina (vuoto, zero, negativi,
  un solo elemento, bordi) e solo se il codice funziona sugli input normali. Un fallimento su un input ordinario,
  o su un input presente negli esempi del requisito, è `FRA`. Esempio: HumanEval/10, qwen, fallisce su `'xyz'`,
  una stringa qualsiasi: è `FRA`, non `LIM`.
- **Il tipo di eccezione non decide l'etichetta.** Un `TypeError`, un `IndexError` o un `ValueError` dicono dove il
  codice si è fermato, non perché. Si risale alla causa con le domande sopra. `TIP` si usa solo se un dato
  è davvero trattato con il tipo sbagliato (es. una stringa usata come numero, un intero come lista).
- **`ALT` è l'ultima risorsa.** Si usa solo dopo aver ripercorso tutte le domande da 1 a 9 e aver escluso
  ciascuna categoria; la nota deve dire perché nessuna va bene.
- **Un errore che ne nasconde un altro.** Se il codice si interrompe per un errore banale (es. variabile non
  inizializzata) ma, corretto quello, la logica resterebbe comunque sbagliata rispetto al requisito, la principale
  è la causa più a monte (es. `FRA`) e l'errore banale va come secondaria (`BAN`). Esempio: HumanEval/1, codellama.
- **Più errori indipendenti.** Vale solo quando i due errori non dipendono l'uno dall'altro, cioè quando
  correggerne uno non rivela né nasconde l'altro. Si sceglie come principale quello che fa fallire il primo input
  fallito, e si mette l'altro come secondaria.
- **`CIC` solo come secondaria (configurazione iterativa).** L'etichetta principale descrive sempre l'errore del
  codice finale, con gli stessi criteri del one-shot: così le distribuzioni delle due configurazioni sono
  confrontabili (RQ3). `CIC` si aggiunge come secondaria solo se il confronto tra prima e ultima versione (nella
  scheda di `failures.md`) mostra che una correzione ha introdotto un errore assente nella prima versione.
  Se la prima versione aveva già lo stesso errore, `CIC` non si usa. Il ciclo bloccato (versioni `A A A A`,
  tentativi esauriti) e gli esempi superati su codice errato non sono `CIC`: li misurano già le colonne
  `chiamate`, `esempi superati alla fine` e `motivo di arresto`.

## 4. Flag di ambiguità del requisito

Indipendentemente dall'etichetta, si risponde a questa domanda: *l'interpretazione seguita dal modello è
una lettura ragionevole del testo del requisito, anche se diversa da quella dei test?*

- `sì`: il testo ammette davvero entrambe le letture. Esempio: HumanEval/84 nel pilota, «the total sum of its
  digits in binary» si può leggere come somma delle cifre binarie oppure come somma delle cifre decimali
  scritta in binario.
- `no`: il testo è chiaro e il modello sbaglia.
- `incerto`: non si riesce a decidere; aggiungere una nota.

Il flag serve alla RQ4 e permette di distinguere i fallimenti attribuibili al requisito da quelli
attribuibili al modello. Di solito è `sì` solo per alcuni casi `FRA`, raramente per le altre categorie.

## 5. Procedura di annotazione

1. Per ogni riga del foglio di annotazione, apri la scheda corrispondente in `failures.md`.
2. Leggi prima il requisito, poi il codice, poi il primo input fallito.
3. Se serve, prova mentalmente il codice sul primo input fallito.
4. Segui l'ordine della sezione 3 e scegli l'etichetta principale.
5. Compila il flag di ambiguità e, se serve, la secondaria e la nota.
6. Non superare circa 3 minuti per caso: se resti incerto, scegli l'etichetta più probabile e scrivi `incerto`
   nella nota. I casi incerti verranno ripresi alla fine.

**Accordo tra annotatori.** Un LLM diverso dai modelli valutati annota, con questo stesso codebook, un campione
del 10% dei fallimenti estratto con seme fisso e stratificato per modello. L'accordo sull'etichetta principale si
misura con il kappa di Cohen. Valori di riferimento (Landis e Koch, 1977): 0,41-0,60 moderato, 0,61-0,80
sostanziale, oltre 0,80 quasi perfetto.

## 6. Storico delle modifiche

| Versione | Data | Modifica |
|---|---|---|
| 1.0 | 3 novembre 2026 | Prima versione, da Tambon et al. (2025) e dai casi del pilota e dello studio principale. |
| 1.1 | 15 novembre 2026 | Nuova regola «Un errore che ne nasconde un altro»; «Più errori indipendenti» limitata agli errori che non dipendono l'uno dall'altro; HumanEval/1 di codellama tolto dagli esempi di `BAN` come principale. |
| 1.2 | 17 novembre 2026 | Dopo il primo turno di accordo su `main01` (κ = 0,217 su 18 casi, turno di calibrazione): nuove regole «`FRA` o `BAN`», «Il tipo di eccezione non decide l'etichetta», «`ALT` è l'ultima risorsa»; «`FRA` o `LIM`» resa più stretta; definizione di `LIM` e domande 3, 7 e 11 allineate; esempi HumanEval/132 (codellama) e HumanEval/10 (qwen) per `FRA`. |
| 1.3 | 19 novembre 2026 | `CIC` solo come etichetta secondaria, quando una correzione del ciclo introduce un errore assente nella prima versione; l'etichetta principale descrive sempre il codice finale con i criteri del one-shot (distribuzioni confrontabili per la RQ3). Ciclo bloccato ed esempi superati su codice errato esclusi da `CIC`. Tolta la domanda 10 (`CIC`) dalla sezione 3: `ALT` diventa la domanda 10. Esempio HumanEval/26 (aider+qwen). |
