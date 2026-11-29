<!-- SPDX-License-Identifier: BSD-3-Clause -->

# DoR — Consultare le fonti mentre si scrive una conclusione

| Campo | Valore |
| --- | --- |
| Identificatore | GS-DOR-347 |
| Tipo | Scheda Definition of Ready |
| Versione | 1.0.0 |
| Stato | Ready per implementazione e verifica |
| Responsabile | Iniziatore del progetto |
| Ultima modifica | 2026-11-29 |
| Approvazione | Richiesta esplicita di procedere con le implementazioni; incremento circoscritto alla consultazione dei supporti nell'editor della conclusione |
| Riferimenti | RF-089; RQ-028; RQ-030; RQ-032; RQ-033; RQ-037; RQ-047; RQ-058; RQ-060; RQ-063; ADR-0048; GS-API-007; GS-UX-001-18; GS-APL-002; GS-APL-003; GS-STD-001-16; GS-STD-001-29; CMP-347 |

## Perimetro e contratto

| Voce | Contratto dell'incremento |
| --- | --- |
| outcome e confini | Mentre scrive o modifica una conclusione, la persona può aprire un passaggio di supporto e leggere il documento archiviato nel suo contesto, senza chiudere l'editor o cambiare la lettura principale |
| dominio/API | Consumer applicativo delle operazioni esistenti `resolveStudyExcerpt(excerptID:)` e, quando serve il documento nativo, `studyOriginal(sourceRevisionID:)`; nessuna nuova operazione pubblica, variante CLI, formato, dipendenza o migrazione; ADR-0048 invariata |
| esperienza prevista | Citazione e fonte identificate separatamente; contesto completo scorrevole, senza il limite di tre righe dell'anteprima; editor e fonte affiancati nello spazio ampio, schede nello spazio compatto, con bozza conservata |
| failure semantics | Caricamento, cancellazione, supporto rimosso, lettura negata o fonte non verificabile restano espliciti; nessun contenuto di una richiesta precedente è attribuito al supporto corrente; titolo, testo, gruppo, supporti della bozza e lettura principale restano validi |
| dati e migrazione | Consultare, cambiare supporto e chiudere il contesto non salvano lo studio e non pubblicano generazioni; solo il comando esplicito Salva conserva il contratto di scrittura esistente |
| sicurezza/privacy | Solo revisioni già archiviate nel progetto, con identità e digest verificati; nessun recupero per somiglianza, rete, telemetria o nuovo log del contenuto; nessuna modifica delle fonti |
| prestazioni/sistema | I/O e risoluzione asincroni tramite Kit, limiti esistenti mantenuti, risultato applicato solo alla richiesta corrente; cancellazione alla chiusura, nessun OCR o ricalcolo analitico, nessun caricamento preventivo di tutti i supporti |
| accessibilità | Controlli nativi con etichette localizzabili, azioni da tastiera e focus comprensibile; citazione e fonte distinguibili senza colore; scorrimento e azioni essenziali raggiungibili in finestra bassa e testo ingrandito |
| verifica | Specifica BDD italiana e RED/GREEN per gli invarianti condivisi; regressioni native del consumer, prova GUI del percorso di scrittura e `make verify` macOS; gli audit assistivi e lo studio con utenti hanno esiti separati |
| tracciabilità | CMP-347 inizialmente `specified`; GS-UX-001-18 e GS-API-007 aggiornati prima del codice; esiti e lacune da registrare in GS-VER-347 senza promuovere G4 o altri audit |

## Tre criteri principali di accettazione

1. **Fonte e contesto verificati.** Da una conclusione con più supporti si apre
   ciascun estratto per identità. Una fixture sintetica contiene una citazione
   molto più lunga di tre righe e testo riconoscibile prima e dopo: l'intero
   contesto è raggiungibile scorrendo. Citazione, revisione, digest e intervalli
   corrispondono al risultato Kit e ai byte della fixture, senza normalizzare o
   sostituire il testo. Gli offset del testo estratto non vengono applicati alla
   rappresentazione originale; per PDF si usano i locatori reali e non rettangoli
   inventati.
2. **Scrittura e lettura conservate.** Con titolo, testo, gruppo e supporti non
   ancora salvati, aprire e cambiare contesto, passare da affiancamento a schede,
   annullare un caricamento o ricevere una failure conserva esattamente la bozza
   e la lettura principale, compresa la selezione corrente. Una risposta tardiva
   non sostituisce il supporto scelto. Nello spazio ampio bozza e contesto sono
   visibili insieme; nello spazio compatto le schede mantengono entrambi e le
   azioni Salva/Annulla restano raggiungibili con mouse e tastiera.
3. **Consultazione senza scritture.** Snapshot, generazione, revisione dello
   studio, Artifact, eventi e byte originali osservati prima e dopo consultazione,
   cambio supporto, chiusura, errore e cancellazione coincidono. La prova usa il
   progetto reale e le API pubbliche di lettura, non un testo sostitutivo nella
   view. Salva e Annulla conservano la semantica preesistente della bozza; i test
   non trasformano la consultazione in un salvataggio implicito.

**Ready** per questo incremento macOS. Implementazione, RED/GREEN, gate e audit
non sono ancora attestati da questa scheda. I due eventi runtime preesistenti
«Invalid view geometry: width is negative» della prova Valutazione restano un
limite aperto delle evidenze GS-VER-345/346 fino a diagnosi e correzione verificate.
Lavagna, canvas, scrittura a mano, sincronizzazione, nuove lingue di analisi e
audit assistivi completi sono fuori da questo incremento.
