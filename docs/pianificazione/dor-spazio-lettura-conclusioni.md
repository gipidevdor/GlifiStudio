<!-- SPDX-License-Identifier: BSD-3-Clause -->

# GS-DOR-349 — Spazio di lettura nella conclusione

| Campo | Valore |
| --- | --- |
| Identificatore | GS-DOR-349 |
| Tipo | Definition of Ready di correzione macOS |
| Versione | 1.0.0 |
| Stato | Ready |
| Responsabile | Iniziatore del progetto |
| Ultima modifica | 2026-11-29 |
| Approvazione | Richiesta di proseguire le implementazioni e verificare l'usabilità sul Mac sbloccato |
| Riferimenti | GS-DOR-347; GS-UX-001-18; GS-APL-002; GS-APL-003; GS-STD-001-29; CMP-349 |

## Outcome e confini

La prova interattiva della versione GS-VER-347 conferma scorrimento fino al
contesto finale e conservazione di titolo, testo, gruppo e supporti. Rivela
però spazio vuoto sopra il documento e un foglio stretto anche quando la
finestra dispone di spazio per l'affiancamento. I tentativi di trascinamento
non ne dimostrano il ridimensionamento. Il confronto pubblico del progetto
prima e dopo lettura, cambio supporto, chiusura e Annulla coincide.

La correzione riguarda soltanto la presentazione macOS: API, CLI, persistenza,
preparazione del corpus e lingua italiana di analisi restano invariate.
Si usano API SwiftUI/AppKit disponibili nell'SDK installato, senza dipendenze,
nuove finestre o interventi imperativi sulle dimensioni in produzione.

## Failure semantics e tracciabilità

| Aspetto | Decisione |
| --- | --- |
| outcome e confini | Foglio ridimensionabile e lettura dominante, solo GUI macOS |
| failure semantics | Errori e cancellazione conservano bozza e fonte verificata |
| tracciabilità | GS-DOR-349, CMP-349 e GS-VER-349 |

Caricamenti, errori e cancellazione conservano la bozza e la fonte verificata
secondo GS-DOR-347. Il ridimensionamento non scrive il progetto e non introduce
nuove failure di dominio. CMP-349 è inizialmente `specified`; GS-VER-349
registrerà RED/GREEN, prova interattiva e gate senza promuovere audit assistivi.

## Criteri di accettazione

1. Con una finestra ampia il foglio apre uno spazio sufficiente ad affiancare
   bozza e fonte, entro la larghezza disponibile, ed espone un contratto di
   ridimensionamento nativo verificabile. Le asserzioni iniziali precedono ogni
   ridimensionamento programmato del test.
2. A fonte caricata l'intestazione occupa la propria altezza necessaria e il
   documento riceve almeno due terzi del pannello di contenuto nel layout ampio
   ordinario di prova (1.100 × 620 punti). Caricamenti ed
   errori restano leggibili senza coprire il contesto valido conservato.
3. Passaggi fra dimensioni ampie, compatte e basse conservano bozza, supporti,
   gruppo, identità della fonte e selezione. Salva e Annulla rimangono
   raggiungibili. Testo ingrandito usa il selettore compatto nativo.

## Verifica e compatibilità

Registrare il RED nativo sul consumer attuale, poi il GREEN con le medesime
attese; ripetere il percorso nell'app reale e il gate `make verify` macOS.
La suite BDD completa protegge i contratti di dominio già esistenti: nessun
nuovo comportamento condiviso o formato richiede migrazione. I controlli
assistivi non eseguiti e le diagnostiche preesistenti restano distinti dalle
prove di geometria, scorrimento e conservazione della bozza.

**Ready** per la correzione macOS, prima dell'implementazione; gli esiti di
verifica non sono attestati da questa scheda.
