<!-- SPDX-License-Identifier: BSD-3-Clause -->

# GS-VER-349 — Spazio di lettura nella conclusione

| Campo | Valore |
| --- | --- |
| Identificatore | GS-VER-349 |
| Tipo | Regressione e prova applicativa macOS |
| Versione | 1.0.0 |
| Stato | Gate e preflight macOS superati; limiti interattivi e assistivi dichiarati |
| Responsabile | Codex |
| Ultima modifica | 2026-11-29 |
| Approvazione | Richiesta di proseguire e verificare l'usabilità sul Mac sbloccato |
| Riferimenti | GS-DOR-349; GS-DOR-347; GS-VER-347; GS-UX-001-18; GS-APL-002; GS-APL-003; GS-STD-001-29; CMP-349 |

## Difetto e RED

La prova nell'app reale di GS-VER-347 usa una fixture sintetica riaperta dal
dossier precedente. La fonte scorre fino all'ultima riga e conserva titolo,
testo, gruppo e supporti della bozza. Cambio fonte, chiusura e Annulla non
alterano il progetto: i due risultati pubblici `project info` coincidono e
gli 11 file del pacchetto coincidono byte per byte con la fixture archiviata.
La prova rivela però spazio vuoto sopra il documento e un foglio largo
circa 528 punti su una finestra di circa 1.280 punti.

Il RED definitivo sul consumer invariato riproduce la causa in 46,96 secondi,
exit 65 e input invariati. Prima dell'apertura il test verifica che la finestra
padre sia realmente ampia; due esecuzioni rilevano larghezza iniziale 528
e `styleMask` 65, privo di `.resizable`, prima di qualsiasi resize del foglio.
Nel layout ordinario 1.100 × 620 il viewport del testo misura 331,5 punti su
555 del pannello di contenuto, inferiore al criterio di 370 punti (due terzi).
Le medesime attese vengono usate per il GREEN; le attese preesistenti restano.

Il primo RED di 92,35 secondi e i tre tentativi successivi conservano uno
setup incompleto: dopo il primo layout NSHostingController riduce la finestra
padre a 235 punti. La diagnostica numerica conferma una larghezza calcolata
di 460 punti correttamente trasmessa al foglio, senza provare un difetto di
cattura dello stato. Il test ristabilisce la dimensione del solo padre e ne
verifica la precondizione prima dell'apertura. Il budget finale misura il
pannello di contenuto, distinguendolo dalle barre. I log diagnostici temporanei
e il tentativo di aggiornare l'observer dei comandi vengono rimossi.

## API e confini

L'SDK macOS installato dichiara `presentationSizing` e `.fitted` da macOS 15.
La documentazione Apple descrive il sizing
[automatico](https://developer.apple.com/documentation/swiftui/presentationsizing/automatic)
di macOS e il sizing
[fitted](https://developer.apple.com/documentation/swiftui/presentationsizing/fitted),
che usa l'ideale del contenuto ed espone il ridimensionamento se il frame
rimane flessibile. Il consumer mantiene limiti e dimensione ideale; nessun
resize imperativo della finestra è introdotto in produzione.

Lo stato normale della fonte usa altezza intrinseca; caricamenti ed errori
mantengono lo scorrimento limitato, separato dall'identità della fonte valida.
Il primo GREEN di 33,62 secondi, con il solo frame misurato, non elimina la
sovrapposizione visiva delle intestazioni alla barra NavigationStack. La prova
reale la riproduce anche se il rettangolo NSSplitView è contenuto nel layout
nativo della finestra. L'affiancamento usa quindi l'inset superiore effettivo
del GeometryReader (47,5 punti nella prova), entro il viewport misurato, senza
costante per l'altezza della barra. La conferma visiva è distinta dal test del
rettangolo nativo.
Nessuna nuova operazione Core/Kit/CLI, dipendenza, migrazione persistente o
lingua di analisi viene introdotta.

## Esiti e limiti

Il GREEN definitivo supera 33 definizioni e 43 esecuzioni in 35,08 secondi,
senza failure, skip o warning runtime e con input invariati. Verifica padre
ampio prima dell'apertura, flag nativo di ridimensionamento, quota del lettore,
passaggi ampio → compatto/basso → ampio → compatto, selezione visibile, bozza,
gruppo, supporti, failure e semantica esplicita di Salva/Annulla, con due
dimensioni del testo. I test non attestano il trascinamento del bordo.

Nell'app reale il pulsante dello Studio apre il foglio largo 1.100 punti
(2.200 × 1.410 pixel di acquisizione). Titolo della bozza, intestazione della
fonte e chiusura sono visibili sotto la barra; la fonte A mostra citazione e
contesto finale. Chiusura e consultazione della fonte B conservano titolo e
testo e non selezionano implicitamente i supporti. Annulla scarta la sola
bozza sintetica. Il risultato pubblico del progetto coincide con la baseline
e gli 11 file del pacchetto sono ancora identici alla fixture archiviata.
I tentativi di resize con puntatore e menu non dimostrano un cambio dimensionale:
la prova interattiva compatta e del trascinamento rimane non qualificata.

Il gate `make verify` macOS termina con exit 0 in 688,93 secondi sul checkpoint
`f91bd7ffdac4fe168c4e9a0b20e9ed76e4e48263`, con 1.040 input invariati.
Il componente `Scripts/check-app-store-packaging.sh --macos-only` termina
con exit 0 in 567,75 secondi sugli stessi input immutabili, in una cache
separata: analisi statica, archivio non firmato e validazione del bundle validi.
I componenti del preflight sono eseguiti separatamente; nessuna firma Apple o
submission viene eseguita.

| Verifica | Esito |
| --- | --- |
| Fingerprint degli input | `0ce3e214a5859dddb46aec292ae2c18ce06d176ba93f9399cd92bd480b3b6562` |
| Cucumber completo | 18 feature, 824 scenari, 3.367 passaggi superati |
| App macOS | 203 definizioni e 523 esecuzioni superate, zero failure e skip |
| Diagnostiche runtime | Due warning preesistenti Valutazione; zero Studio |
| Parità | 165 operazioni, 330 confronti completi e 3.224 dichiarazioni API |
| Parità testuale | 63 fixture e 196 controlli CLI superati |
| Recupero | 22 checkpoint con interruzione del processo superati |
| PDF/A | Due PDF/A-2u conformi con veraPDF 1.30.4, senza skip |
| Bundle | Build Debug/test e Release, risorse, catalogo e avvisi di licenza validi |

Il [manifest](allegati/GS-VER-349-inputs.json) e il
[riepilogo macchina](allegati/GS-VER-349-verifica.json) distinguono fasi e
tentativi non qualificanti. Il risultato nativo completo è conservato con
confronto SHA-256 dei 3.098 file, 69.017.410 byte logici. Log, report Cucumber,
PDF e osservazioni CUA restano nel dossier locale
`GS-VER-349/run-20261129-layout`; le immagini CUA rese nella sessione non sono
una matrice di snapshot visivi automatizzati.

La sola nota narrativa in `CHANGELOG.md` viene completata dopo i gate.
Il [delta dichiarato](allegati/GS-VER-349-nota-rilascio.json) verifica che tutti
gli altri input coincidano e registra `make quality-static` superato.
I gate funzionali non sono rieseguiti per questa sola nota; codice, test,
specifiche e configurazioni verificati non cambiano.

I due eventi runtime Valutazione preesistenti restano distinti. Nessun audit
completo VoiceOver, Voice Control, contrasto, pseudo-lingua, RTL, intuitività
con utenti o verifica iPadOS è attestato da queste regressioni.

## Riesame e pulizia

Due riesami del checkpoint non rilevano regressioni materiali. Separazione
Core/Kit/app, formati e parità restano invariati; niente dipendenze, rete,
entitlement o log di contenuto aggiunti. Il codice diagnostico temporaneo è
rimosso. La prova usa soltanto fonti sintetiche e controlli di sistema; il
test geometrico non sostituisce la conferma visiva o gli audit assistivi.

La pulizia delle cache dedicate e dei soli file temporanei della sessione
viene registrata a conclusione, conservando le evidenze utili e le dipendenze
attive. Questa prova precede e non comprende l'operazione straordinaria di
recupero e riscrittura Git autorizzata successivamente e registrata in
[GS-VER-350](GS-VER-350-stato-cli-consolidamento-main.md).
