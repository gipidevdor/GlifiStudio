<!-- SPDX-License-Identifier: BSD-3-Clause -->

# GS-VER-347 — Fonti e contesto mentre si scrive una conclusione

| Campo | Valore |
| --- | --- |
| Identificatore | GS-VER-347 |
| Tipo | Evidenza comportamentale e nativa macOS |
| Versione | 1.0.0 |
| Stato | Gate e preflight macOS superati; limiti interattivi e diagnostiche dichiarati |
| Responsabile | Codex, coordinamento della copia condivisa |
| Ultima modifica | 2026-11-29 |
| Approvazione | Richiesta esplicita di procedere con le implementazioni dello Studio |
| Riferimenti | GS-DOR-347; GS-API-007; GS-UX-001-18; GS-BDD-001; GS-STD-001-29; CMP-347; ADR-0048 |

## Ambito

L’editor macOS consulta le revisioni archiviate attraverso le API esistenti
`resolveStudyExcerpt` e `studyOriginal`. Bozza, contesto e lettori principali
sono separati. Nessuna nuova operazione pubblica, variante CLI, dipendenza,
lingua di analisi o modifica persistente è introdotta; ADR-0048 resta invariata.

Il nuovo scenario Cucumber `StudyWorkflow.feature:129` verifica due supporti
tramite API e CLI reali: quote UTF-8, digest, revisioni, intervalli e payload
completi. La baseline precede il primo resolve; stato, snapshot Core/Kit,
grafo, manifest, artefatti e byte originali raggiungibili restano invariati
prima e dopo ogni lettura. La fixture BDD è una TXT con due citazioni; non
attesta layout, assenza di scritture identiche o di oggetti orfani.

## Ciclo e prove mirate

Il RED BDD esegue un caso e fallisce per il nuovo passo Quando indefinito
(exit 2, 108,13 s); il GREEN ripete lo stesso selettore e supera un caso e
sei passaggi (exit 0, 44,91 s). Le attese non cambiano. Il RED specifica API
già implementate, senza attribuirsi un difetto di produzione nuovo.

Tre primi tentativi nativi falliscono nel setup del test, prima dell’assert
funzionale: field editor confuso con TextEditor e toolbar non esposta dal
bridge AX hostless. Non sono RED funzionali. Il primo build del consumer
rileva un helper fileprivate; la correzione riusa il mapper interno esistente.

La selezione nativa supera 33 definizioni e 43 esecuzioni. I nuovi test di
modello usano Markdown, Unicode, TXT e PDF originale a due pagine. Verificano
provenienza, offset distinti, cancellazione, chiusura/riapertura, risposte
fuori ordine, rimozione dei supporti e contesto valido conservato. Il test
del foglio reale scrive nei controlli AppKit, legge oltre tre righe e fino
all’ultima riga, passa da 1.100 a 620 punti e a 460 punti di altezza,
con testo ordinario e ingrandito. Conserva titolo, testo, gruppo, supporti,
lettori principali e selezioni; Escape annulla, Return salva esplicitamente
con una sola nuova revisione e generazione. Le 15 definizioni preesistenti
nel file Workspace/Thematic restano conservate; il caso di localizzazione è
ampliato per la nuova etichetta accessibile con interpolazione e il selettore.

Quattro avvisi di larghezza negativa compaiono nel resize orizzontale del
TabView. Cambiare stile, caricare il solo pannello attivo e assegnare minimi
non li elimina; gli esperimenti vengono rimossi. Il selettore segmentato
nativo con un solo pannello attivo supera gli stessi test e resize senza
avvisi (`native-green-7`, 33,55 s). Non si attribuisce la causa al solo toolchain.
I due eventi preesistenti nella prova Valutazione restano un limite separato.

## Gate finale e limiti

La selezione nativa finale (`native-green-captures`) supera 33 definizioni e
43 esecuzioni senza warning in 35,61 s. `make test-bdd` supera 18 feature,
824 scenari e 3.367 passaggi in 132,71 s, con input invariati.

Il tentativo di acquisire sei PNG AppKit fuori schermo produce immagini
incomplete: parti SwiftUI mancano e il runner hostless mostra chiavi del
catalogo. L’ispezione non qualifica una verifica visiva. Il solo helper di
acquisizione temporaneo viene rimosso; PNG e risultato restano come prova
inconclusiva. L’app usa il proprio catalogo; i test di bundle/localizzazione
sono distinti dal rendering nel runner.

Il gate finale `make verify` macOS supera tutti i controlli in 812,64 s,
exit 0, con input invariati. Il successivo componente
`Scripts/check-app-store-packaging.sh --macos-only` supera analisi statica,
archivio non firmato e validazione del bundle in 578,62 s, sugli stessi input
immutabili. I due componenti di `verify-app-store` vengono eseguiti separatamente,
senza ripetere `verify`; nessuna submission o firma Apple è eseguita.

| Controllo finale | Esito osservato |
| --- | --- |
| Checkpoint | `6d2a61fa7938d6403c045256b25f1a7332ca4fd8` |
| Input | 1.038 file nel [manifest](allegati/GS-VER-347-inputs.json) |
| Fingerprint SHA-256 | `c3123c7046af826e717af7437fbf1cec9d445caf077322e1d82b96cdffb6af18` |
| Esclusioni | `docs/evidenze/**`, `appunti-1.txt`, `appunti 2.txt` |
| Toolchain | Xcode 27.2, Swift 6.4.2, language mode 6, tools 6.4, Python 3.14.10 |
| Package | Core 823, Kit 205 e BDD 133 definizioni, tutte superate |
| Cucumber | 18 feature, 824 scenari, 3.367 passaggi; Studio 29 scenari e 103 passaggi |
| Parità | 3.224 dichiarazioni API, 165 operazioni e 330 confronti completi; 63 fixture e 196 controlli CLI testuali |
| Recupero | 22 checkpoint con interruzione del processo superati |
| PDF/A | Due PDF/A-2u conformi con veraPDF 1.30.4 nel gate, senza skip |
| Nativi | 203 definizioni e 523 esecuzioni superate; zero failure o skip; due warning Valutazione, zero Studio |
| Build e bundle | Debug/test e Release superati; catalogo, risorse, metadati e avvisi di licenza verificati |
| Preflight locale | Analisi statica e archivio macOS non firmato validi, exit 0 |

I 3.107 file del risultato nativo, 68.557.762 byte logici, sono copiati nel
dossier locale e confrontati individualmente per dimensione e SHA-256. I due
PDF conservati sono copie degli output del gate. Gli eventi runtime vengono
letti dall’API moderna, senza sommare i contatori legacy. I messaggi
IDELaunchSession e del placeholder Any Mac sono diagnostiche distinte.

## Interferenza della copia di lavoro

Il primo gate nel percorso condiviso termina dopo 263,95 s, exit 2, con
`inputsUnchanged=false`: Makefile e script di verifica vengono modificati da
un’attività concorrente durante l’esecuzione; la lettura dello script termina
con `unmatched "`. Non qualifica un gate completo e non viene corretto
indebolendo i controlli. Le modifiche concorrenti restano intatte nella copia
originale. Il gate definitivo usa un worktree detached del checkpoint sopra,
con lo stesso profilo, ambiente e fingerprint iniziale: nessun WIP estraneo
all’incremento entra nelle attestazioni.

## Prova interattiva e adozione

La prova interattiva CUA è bloccata dal Mac protetto; lo sblocco è stato
richiesto. I callback dei controlli reali e i test headless non attestano click
sui pulsanti, toolbar AX, VoiceOver, Voice Control, tastiera completa,
contrasto, pseudo-lingua, RTL o intuitività con utenti rappresentativi.
Nessuna verifica iPadOS o promozione G4/G5 è dichiarata.

## Riesame delle aree toccate — GS-STD-001-29 § 29.6

| Area | Riscontro |
| --- | --- |
| API e dati | Consumer di operazioni esistenti; parità Core/Kit/CLI e formati invariati |
| Correttezza e concorrenza | I/O fuori Main Actor, request e lifecycle verificati, risposte tardive rifiutate |
| Privacy e dipendenze | Solo fixture sintetiche e fonti archiviate; nessuna rete, telemetria o dipendenza nuova |
| Piattaforma | Controlli AppKit/SwiftUI e PDFKit nativi compilati con SDK macOS 27.2 e Swift 6.4.2 |
| Accessibilità | Etichette localizzate, caratteri scalabili, viewport e comandi tastiera verificati; audit assistivi separati |
| Prestazioni | Nessuna ottimizzazione o profilazione dichiarata; una sola consultazione richiesta alla volta |
| Verifica | BDD, test di modello e foglio nativo distinti dalla prova interattiva bloccata |

## Conservazione e pulizia

Il [riepilogo macchina](allegati/GS-VER-347-verifica.json) conserva identità,
fasi riuscite e tentativi non qualificanti; il dossier locale
`GS-VER-347/run-20261129-support` conserva log, Cucumber, risultato nativo,
PDF, fixture sintetica riapribile e acquisizioni inconclusive. Il solo helper
bitmap temporaneo e i suoi tre punti di acquisizione sono rimossi dai test;
le asserzioni comportamentali rimangono attive.

Dopo i gate si verificano inattività, marker e lock della cache dedicata.
`make clean-cache` rimuove soltanto `study-347-support`, 4.005.856 KiB;
la baseline applicativa rigenerabile e la fixture temporanea già archiviata
aggiungono 71.600 KiB: **4.077.456 KiB, circa 3,89 GiB** misurati allocati,
non spazio netto APFS. Il lock esterno conserva lo stesso inode.
Il checkout temporaneo resta necessario per la pubblicazione e verrà rimosso
al termine; non entra nella misura. Le modifiche concorrenti, gli strumenti,
le dipendenze attive e i file utente restano conservati. Non vengono ricreate
copie di recupero Git né riscritta la storia.
