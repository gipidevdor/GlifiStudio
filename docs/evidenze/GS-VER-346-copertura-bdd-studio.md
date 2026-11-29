<!-- SPDX-License-Identifier: BSD-3-Clause -->

# GS-VER-346 — Copertura BDD del recupero dello Studio

| Campo | Valore |
| --- | --- |
| Identificatore | GS-VER-346 |
| Tipo | Evidenza comportamentale Cucumber e gate macOS |
| Versione | 1.0.0 |
| Stato | Gate macOS e copertura BDD superati; diagnostiche e limiti dichiarati |
| Responsabile | Codex, coordinamento della copia condivisa |
| Ultima modifica | 2026-11-28 |
| Approvazione | Richiesta esplicita di coperture BDD per il lavoro Studio |
| Riferimenti | GS-BDD-001; GS-VER-344; GS-VER-345; GS-API-007; GS-DOR-344; CMP-344; ADR-0046; ADR-0048 |

## Ambito

La feature `StudyWorkflow.feature` aggiunge tre casi di dominio già supportati
dal prodotto: conflitto fra sessioni indipendenti con riapertura e riapplicazione
esplicita della bozza, ripristino di un export valido nello stesso progetto
dopo cancellazione salvata, storia dello Studio non supportata ma con digest
valido e rifiuto delle ulteriori scritture Studio.

L'inventario derivato dal generatore CucumberSwift bloccato comprende ora
18 feature, 823 scenari e 3.361 passaggi; Studio comprende 28 scenari e 97
passaggi. Varianti pubbliche e sette workflow non cambiano. Il registro dei
contratti associa i nuovi indirizzi 106, 114 e 122 a oracoli e passi esatti.

## Ciclo osservato

Il RED seleziona esattamente i tre nuovi scenari con
`make test-bdd-dev BDD_SELECT='StudyWorkflow.feature:106,StudyWorkflow.feature:114,StudyWorkflow.feature:122'`.
I tre casi sono eseguiti e falliscono per i nuovi passi `Quando` ancora
indefiniti: tre issue, exit 2, input invariati. Non è un difetto di produzione:
questo incremento completa la specifica eseguibile di comportamenti già
verificati con test di livello inferiore. Il RED non è attribuito a compilazione,
selezione vuota o inventario incoerente.

Log, identità degli input e sorgente espanso del generatore sono conservati nel
dossier locale `GS-VER-346/run-20261128-bdd`. Il reporter temporaneo del RED
non è stato conservato; il log Swift Testing attesta i tre casi e le tre issue.

Il GREEN ripete la medesima selezione e supera i tre scenari e tutti i 14
passaggi in 43,85 secondi, exit 0, con input invariati. La cache è dedicata al
lotto. Gli step chiamano le API effettive e controllano manifest, snapshot,
byte originali, revisioni, contenuti completi e failure tipizzate. Non vengono
modificate le attese della feature per ottenere il GREEN.

La fixture di storia invalida usa `GlifiCore` direttamente nel solo target
BDD per costruire un artefatto con digest e descriptor validi; il payload ha
versione non supportata. È una dipendenza interna di test già presente nel
pacchetto, senza nuove librerie esterne o modifiche al prodotto. Il riesame
indipendente degli step non rileva problemi concreti o indebolimenti dei casi
precedenti.

La suite completa `make test-bdd` supera 18 feature, 823 scenari e 3.361
passaggi in 132,13 secondi, exit 0, con input invariati. Il report conservato
include tutti i 28 scenari Studio e i rispettivi 97 passaggi superati.
## Identità e gate finale macOS

| Campo | Valore |
| --- | --- |
| Checkpoint | `dcc2af1fcd2b4d782ad02704a8fad7c6ba3496f1` |
| Input controllati | 1.037 file nel [manifest](allegati/GS-VER-346-inputs.json) |
| Fingerprint SHA-256 | `642dd86a0d07a4f79a3683b5a721e3d7c9cba8ea379056e1de59cbbc4479ee2b` |
| Esclusioni | `docs/evidenze/**`, `appunti-1.txt`, `appunti 2.txt` |
| Ambiente | Xcode 27.2, Apple Swift 6.4.2, language mode 6, tools 6.4; Python 3.14.10 |
| Esito | `make verify`, profilo macOS, exit 0 in 722,52 secondi; input invariati |

Il [riepilogo macchina](allegati/GS-VER-346-verifica.json) conserva checkpoint,
digest, fasi del ciclo BDD, risultati, diagnostiche e pulizia. Le integrazioni
delle sole evidenze sono escluse dal fingerprint e non cambiano il codice
sottoposto al gate.

| Controllo | Esito osservato |
| --- | --- |
| Package | Core 823 definizioni, Kit 205, BDD 132, tutte superate |
| Cucumber | 18 feature, 823 scenari e 3.361 passaggi; Studio 28 scenari e 97 passaggi, tutti superati |
| API/CLI | 3.224 dichiarazioni revisionate; 165 operazioni e 330 confronti completi; 63 fixture testuali e 196 controlli CLI |
| Recupero | 22 checkpoint con interruzione del processo superati |
| Oracoli | 248 righe numeriche e 64 casi Fraction riprodotti; la presenza lessicale nei test non prova da sola l'uso negli assert |
| Nativi macOS | 196 definizioni, 514 esecuzioni superate; zero failure o skip, due eventi runtime di geometria |
| Build e bundle | Debug/test e Release superati; risorse, avvisi di licenza, localizzazione e metadati del bundle verificati |

La rilevazione veraPDF interna al gate viene saltata perché il validatore non
si trova nel percorso predefinito. Il controllo separato con `--require` usa
l'installazione esistente veraPDF 1.30.4: **due PDF conformi a PDF/A-2u**, exit 0
in 1,39 secondi. Le copie archiviate sono identiche byte per byte agli output
di questo gate e non sono rigenerate. Lo skip e il controllo positivo separato
restano distinti nel riepilogo macchina.

I 274 file versionati di `Apps` e `Packages/GlifiCore/Sources` sono identici
al checkpoint `350594f`: le prove interattive di GS-VER-345 riguardano quindi
gli stessi sorgenti applicativi. Questo incremento cambia soltanto test,
dipendenze interne del target di test, controlli e documentazione; non aggiunge
API pubbliche, migrazioni, lingue di analisi o dipendenze esterne.

Il preflight App Store locale non viene ripetuto: il nuovo head della PR #52
deve superare CI e preflight remoto prima del merge. Nessuna submission è
eseguita e questa evidenza non anticipa gli esiti remoti.

## Tentativi precedenti al gate finale

Il primo avvio del gate sul checkpoint `d0d25cb` termina al controllo delle
licenze, prima dell'esecuzione delle suite: il digest revisionato del manifest
non includeva il collegamento interno esplicito a GlifiCore nel target BDD.
Il record è conservato come `verify-license-blocked`. Il riesame verifica
che lockfile, dipendenze esterne e avvisi incorporati restino invariati;
l'inventario licenze aggiorna la nota del lavoro originale e il solo digest
del manifest interessato. Il controllo rimane attivo e non è indebolito.

Un secondo avvio usa per errore Python 3.9 di Xcode e termina sugli oracoli;
è conservato come `verify-python-blocked`. Il successivo rilancio con Python
3.14.10 supera gli oracoli ma rileva la forma precedente del target BDD nella
allowlist Apple (`verify-dependency-contract-blocked`). La forma ammessa viene
allineata al solo collegamento interno GlifiCore esplicitamente revisionato.
Il self-test aggiunge rifiuti per tale dipendenza mancante, un modulo inatteso
e una dipendenza duplicata; pin, trait e divieto di consumer di produzione
restano invariati. Questi tentativi statici non attestano le suite complete.

## Limiti

L'API moderna del risultato nativo registra due eventi «Invalid view geometry:
width is negative.» nello stesso test-run Evaluation, con un solo messaggio e
sito. Il conteggio usa `runtimeWarnings` e i due nodi di `test-details`, non la
somma degli aggregati legacy. I warning restano visibili e la loro causa non
è qualificata come esclusivamente esterna al prodotto. I messaggi IDELaunchSession
e placeholder Any Mac sono diagnostiche distinte del toolchain.

Gli scenari headless verificano dati e failure del dominio; non attestano
scorrimento, tastiera o interazione assistiva. Le correzioni e le prove native
e interattive della finestra restano descritte in GS-VER-345, insieme ai due
warning di geometria e agli audit assistivi ancora non attestati. Nessuna
promozione G4/G5 e nessuna verifica iPadOS sono incluse.

## Riesame delle aree toccate — GS-STD-001-29 § 29.6

| Area | Riscontro |
| --- | --- |
| API e dati | Nessuna nuova operazione pubblica o modifica persistente; parità Core/Kit/CLI conservata |
| Correttezza e concorrenza | Servizi indipendenti, conflitto reale, riapertura e riapplicazione esplicita; ripristino con revisione corrente e contenuto completo |
| Sicurezza e supply chain | Fixture originali; storia con digest valido rifiutata; dipendenza interna del test revisionata, pin esterni e avvisi invariati |
| Controlli | Target ammesso esatto; casi aggiuntivi per moduli inattesi, dipendenze mancanti e duplicate; nessuna disabilitazione di guardie |
| Piattaforma e accessibilità | Sorgenti applicativi invariati; test nativi superati, prove interattive precedenti applicabili agli stessi byte; audit assistivi completi non attestati |
| Prestazioni | Nessuna ottimizzazione o profilazione nuova; nessun risultato prestazionale dedotto dal gate |
| Test e documentazione | Feature, inventario derivato dal generatore, contratti, licenze, tracciabilità e documenti correnti allineati; esiti distinti dai conteggi |

## Conservazione e pulizia

Il dossier locale `GS-VER-346/run-20261128-bdd` conserva log, report Cucumber,
input, sorgente espanso del generatore, PDF verificati e risultato nativo
completo. I 2.938 file del bundle nativo, per 69.320.892 byte logici, sono
confrontati individualmente per dimensione e SHA-256 prima della pulizia.
Il digest del manifest di copia identifica tale JSON, non una serializzazione
del bundle. Le prove locali preservano anche i tre arresti preliminari e le
distinzioni tra esiti e inventario.

Dopo l'esito finale e i controlli di inattività, proprietà, marker e lock sono
rimossi soltanto la cache gestita `study-346-bdd` tramite `make clean-cache`
e la directory temporanea della verifica. Le misure allocate sono
**2.717.568 KiB** di cache e **688 KiB** di temporanei: **2.718.256 KiB**, circa
**2,59 GiB**. Il lock esterno conserva lo stesso inode. Con GS-VER-345 il
totale delle rimozioni documentate è **17.439.096 KiB**, circa **16,63 GiB**;
non è una misura dello spazio netto liberato dagli snapshot APFS.

Prove utili, file utente, altri worktree, cache preesistenti, dipendenze e
toolchain attive, incluso veraPDF, restano conservati. Non risultano nuovi
artefatti `Scripts/__pycache__` da rimuovere.
