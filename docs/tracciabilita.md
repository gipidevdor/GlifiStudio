# Matrice di tracciabilità

| Campo | Valore |
| --- | --- |
| Identificatore | GS-TRC-001 |
| Tipo | Requirements traceability matrix |
| Versione | 0.101.0 |
| Stato | Bozza controllata |
| Responsabile | Iniziatore del progetto |
| Ultima modifica | 2026-11-29 |
| Approvazione | Non ancora approvato |

## Scopo

La matrice collega le fonti iniziali alle necessità degli stakeholder, ai requisiti software, alle parti dell'architettura e alle evidenze di verifica pianificate. Gli identificatori fanno riferimento a [Requisiti](requisiti.md) e [Architettura](architettura.md).

## Dimensionamento nativo del laboratorio

| Requisiti e clausola | Attuazione circoscritta | Verifica |
| --- | --- | --- |
| RQ-012/062/063; CMP-340 | Intestazione e pannelli misurati nel viewport reale; split e tab nativi scorrevoli conservati | [GS-DOR-340](pianificazione/dor-altezza-laboratorio.md); [GS-VER-340](evidenze/GS-VER-340-altezza-laboratorio.md) |

Il RED e il GREEN sono osservati nella finestra documento reale con API
pubbliche e interazioni CUA. I probe hostless non riproducono il difetto e
restano fuori dal gate; la clausola resta implemented, senza promozione G4
né attestazione di audit assistivo completo.

## Correttezza delle etichette localizzate

| Requisiti e clausola | Attuazione circoscritta | Verifica |
| --- | --- | --- |
| RQ-058/060/062/063; CMP-339 | Identità complete delle chiavi SwiftUI/Foundation, argomenti testuali conservati e osservazione GUI | [GS-DOR-339](pianificazione/dor-chiavi-localizzazione-dinamiche.md); [GS-VER-339](evidenze/GS-VER-339-localizzazione-interattiva.md) |

## Copertura BDD e correttezza CSV

| Requisiti e clausola | Attuazione circoscritta | Verifica |
| --- | --- | --- |
| RQ-058/060/062/063; CMP-337 | Tutte le varianti pubbliche nelle tre fasi, tutte le fixture testuali, associazioni e fonti controllate | [GS-DOR-337](pianificazione/dor-scenari-completi.md); [GS-VER-337](evidenze/GS-VER-337-scenari-completi.md) |
| RQ-011/061/062/063; CMP-338 | Quoting CSV anche per CRLF isolato; rifiuto dei payload incoerenti dopo rehash | [GS-DOR-338](pianificazione/dor-csv-crlf.md); [GS-VER-338](evidenze/GS-VER-338-csv-crlf.md) |

## Sviluppo BDD e interazione della ricerca

| Requisiti e clausola | Attuazione circoscritta | Verifica |
| --- | --- | --- |
| RQ-058/060/062/063; CMP-334 | RED/GREEN con selezione inventariata esatta e gate completo obbligatorio | [GS-DOR-334](pianificazione/dor-sviluppo-bdd.md); [GS-VER-334](evidenze/GS-VER-334-sviluppo-bdd.md) |
| RQ-058/060/062/063; CMP-335 | Query e fonte pubblicate insieme, bozza distinta, stati vuoti con azioni eseguibili | [GS-DOR-335](pianificazione/dor-ricerca-contesto.md); [GS-VER-335](evidenze/GS-VER-335-ricerca-contesto.md) |
| RQ-058/060/062/063; CMP-336 | Invio non ambiguo, conteggio dei risultati e semantica dello stato accessibile | [GS-DOR-336](pianificazione/dor-catalogo-tastiera.md); [GS-VER-336](evidenze/GS-VER-336-catalogo-stato-accessibile.md) |

Questi incrementi applicano gli standard esistenti. La presenza di controlli
nativi e test del modello non promuove G4 né attesta un audit VoiceOver completo.

## Ownership, precisione dei riferimenti e cancellazione dell'export

| Requisiti e clausola | Attuazione circoscritta | Verifica |
| --- | --- | --- |
| RQ-062/063; CMP-315 | Cleanup dell'output PDF/A durante unwind dell'export preliminare, input forniti conservati | [GS-DOR-315](pianificazione/dor-cleanup-validazione-pdfa.md); RED/GREEN e gate macOS superati in [GS-VER-315](evidenze/GS-VER-315-cleanup-validazione-pdfa.md) |
| RQ-008/027/062/063; CMP-316 | Relativo puro per tiny significativi e linkage; sei eccezioni di arrotondamento senza aumento delle tolleranze | [GS-DOR-316](pianificazione/dor-oracoli-valori-piccoli.md); regressioni e gate macOS superati in [GS-VER-316](evidenze/GS-VER-316-oracoli-valori-piccoli.md) |
| RF-085, RQ-011/058/060/061/062/063; CMP-317 | Cancellazione cooperativa fino al rename dell'export, receipt conservato dopo commit | [GS-DOR-317](pianificazione/dor-cancellazione-export-scientifico.md); regressioni e gate macOS superati in [GS-VER-317](evidenze/GS-VER-317-cancellazione-export-scientifico.md) |

Le prove del lotto precedente 312–314 restano storiche e preservate. Nessun
risultato numerico, formato di progetto o API pubblica cambia; i nuovi esiti
vengono attestati soltanto dalle rispettive evidenze osservate.

## Correzioni dei verificatori e della ricerca statistica

| Requisiti e clausola | Attuazione circoscritta | Verifica |
| --- | --- | --- |
| RQ-062, RQ-063; GS-STD-001-16; CMP-312 | PDF/A richiede processo riuscito e risultati completi; oracoli rifiutano numeri non finiti senza eccezioni accidentali | [GS-DOR-312](pianificazione/dor-affidabilita-verificatori.md) Ready; regressioni negative e gate integrato macOS superati in [GS-VER-312](evidenze/GS-VER-312-affidabilita-verificatori.md) |
| RQ-058, RQ-060, RQ-062, RQ-063; GS-STD-001-15; CMP-313 | Formattazione comune alle celle statistiche e al filtro, locale esplicito e cancellazione della proiezione superata | [GS-DOR-313](pianificazione/dor-ricerca-statistica-localizzata.md) Ready; regressioni it/en, Debug/Release e gate integrato macOS superati in [GS-VER-313](evidenze/GS-VER-313-ricerca-statistica-localizzata.md) |
| RF-004, RF-006, RQ-011, RQ-013, RQ-044, RQ-058, RQ-060, RQ-062, RQ-063; GS-STD-001-17; CMP-314 | Indice temporaneo selettivo nelle mappe di ammissione già eager; percorso singolo e ciclo con budget intercalato conservati | [GS-DOR-314](pianificazione/dor-ammissione-documentale-batch.md) Ready; confronto differenziale, misura Release e gate macOS superati in [GS-VER-314](evidenze/GS-VER-314-ammissione-documentale-batch.md) |

I risultati scientifici, i contratti Core/Kit/CLI e i dati persistenti non
cambiano. Le evidenze distinguono i controlli automatici dagli audit visuali e
assistivi non eseguiti. Le tolleranze storiche finite degli oracoli restano
invariate: la sola verifica lessicale non protegge tutti i valori molto piccoli.

## Progetto Xcode completo e verificabile

| Requisiti e clausola | Attuazione circoscritta | Verifica |
| --- | --- | --- |
| RQ-005, RQ-062, RQ-063; GS-STD-001-08 § 8.4; CMP-306 | Navigator completo senza nuova membership Sources; configurazioni test distinte, schemi, package locale e descrizione documento it/en | [GS-DOR-306](pianificazione/dor-progetto-xcode-completo.md) Ready; checker completo/portabile e fixture, sei configurazioni risolte; [GS-VER-306](evidenze/GS-VER-306-progetto-xcode-completo.md): gate, nativi Debug/Release e preflight macOS superati sul checkpoint 328169f7 |

CMP-306 è `implemented`: 215 oggetti PBX, 12 cartelle native e 1219 file
inventariati nel controllo mirato; 23 fixture negative e cinque positive
lessicali. Il rifiuto dei duplicati raw ha RED/GREEN distinto dalla
normalizzazione di plutil. Il verificatore bundle compilato ha una fixture
sintetica positiva e sette negative; il bundle reale ha lookup it/en e 15 voci
ispezionate, senza corrispondenze nell'ambito vietato dichiarato. Gate e archivio
sono superati; i nativi Debug e Release hanno ciascuno 125 definizioni e 409
esecuzioni, zero failure/skip/runtime warning. La composizione è base d368285
overlay 302/303/304, 1219 file invariati durante le prove: nessun esito è
attribuito al nuovo Core 305 del checkout principale 76e5871. Nessuna prova Finder,
restoration interattiva, UI assistiva o test plan è inferita; EA-T-01 resta aperto.

## Componenti e campi nativi dei laboratori macOS

| Requisiti e clausola | Contratto circoscritto | Verifica nel perimetro dichiarato |
| --- | --- | --- |
| RQ-012, RQ-047, RQ-063; GS-APL-002/003; CMP-304 | Tab native nei sette rami compatti; editor Valutazione con etichette permanenti, disposizione verticale e contesto delle azioni ripetute; binding, identità, dati e API invariati | [GS-DOR-304](pianificazione/dor-hig-laboratori-macos.md) Ready; [GS-VER-304](evidenze/GS-VER-304-hig-laboratori-macos.md): gate e preflight macOS superati sul checkpoint 9c9e0098, 771 Core/Kit e 113 definizioni/345 esecuzioni native; TV-017/048/058/076 soltanto per la frazione strutturale |

CMP-304 resta `implemented`. Review differenziale, localizzazione,
controlli statici, suite native esistenti e profilo macOS non chiudono RQ-012
o RQ-030: prove visuali, tecnologie assistive, Full Keyboard Access e G4 restano
aperte. Nessuna dichiarazione di conformità HIG globale deriva dal lotto.

## Parità continua fra GlifiKit e CLI

RQ-060 e RQ-063 sono attuati da [ADR-0036](adr/0036-parita-continua-kit-cli.md),
[GS-DOR-275](pianificazione/dor-parita-continua-kit-cli.md) e
[GS-API-003](api/03-parita-continua-cli.md): operazioni e parametri pubblici,
dispatcher condivisi, inventario compilato e fixture dinamiche di parità.
TV-073 e CMP-275 collegano codice e test alla verifica in
[GS-VER-275](evidenze/GS-VER-275-parita-continua-kit-cli.md).
Gate completo superato su snapshot isolato: 126 operazioni, 252 confronti
CLI/Kit e 2.266 dichiarazioni pubbliche controllate; CMP-275 è `verified`
per il contratto headless, con i limiti dell'evidenza registrati separatamente.
La copertura del trasporto non promuove lo stato scientifico delle analisi.

## Riprogettazione ergonomica della GUI

| Unità | Requisiti e verifiche | Contratto e stato |
| --- | --- | --- |
| [GS-DOR-222](pianificazione/dor-riprogettazione-gui.md), ADR-0034, CMP-222 | RF-046, RF-087, RQ-012, RQ-030, RQ-058, RQ-063; TV-017, TV-035, TV-058, TV-071, TV-076, TV-087 | GS-UI-001 e GS-UX-001-17: navigazione per compiti, strumenti raggiungibili, scope e risultati espliciti; client macOS delle famiglie in memoria, senza nuovi Artifact o planner. Implementazione e verifiche autonome in [GS-VER-222](evidenze/GS-VER-222-riprogettazione-gui.md); nessuna promozione scientifica o chiusura G4/G5 |

L'autorizzazione applicativa del 2026-11-22 supera la sola esclusione UI dello
storico lotto ADR-0032. La disponibilità del motore non è usata come prova della
nuova presentazione; efficacia, accessibilità e prestazioni complessive restano
valutazioni distinte.

GS-VER-222 registra `make verify` completo superato sullo snapshot isolato
`c77d0e37…0129f`: 423 test package, 224 esecuzioni native macOS, 194 righe di
oracoli, due PDF/A-2u e build Debug/Release macOS/iPadOS. La GUI è osservata
parzialmente; CMP-222 resta `implemented` per gli audit ancora aperti, senza
promozioni scientifiche o chiusura G4/G5.

## Tracciabilità end-to-end

| Necessità | Requisiti derivati | View/decisioni architetturali | Verifica pianificata | Stato |
| --- | --- | --- | --- | --- |
| NS-001 Analizzare documenti e corpus | RF-001–RF-004, RF-015–RF-030, RF-034–RF-035, RF-050–RF-056, RF-079–RF-081, CV-006 | VA-01, VA-02, VA-06, VA-07, GS-LNG-001, GS-QRY-001, GS-ANA-001, ADR-0013–ADR-0016 | TV-001, TV-002, TV-007, TV-008, TV-014, TV-026, TV-029–TV-030, TV-039–TV-041, TV-052–TV-054 | Slice TXT/Markdown, query/KWIC, profilo corpus, DAG, planner ed esecutore MVP persistenti verificati; indice e analisi complete aperti |
| NS-002 Verificare risultati sulla fonte | RF-005, RF-009, RF-014, RF-029, RF-039, RF-043, RF-046, RF-077–RF-078, RF-084, RQ-003, RQ-023, RQ-028 | VA-03, VA-06, GS-DAT-001, GS-VIZ-001, ADR-0013, ADR-0016 | TV-003, TV-004, TV-006, TV-027, TV-035, TV-051, TV-058 | SourceRevision, SpanMap e salto UI KWIC→fonte (GS-VER-039); audit dispositivo aperto |
| NS-003 Elaborare corpus massivi | RF-014, RQ-001, RQ-002, RQ-006, RQ-009, RQ-015, RQ-016, RQ-018, RQ-041, RQ-048, RQ-052–RQ-055, CV-013, CV-016 | VA-03, VA-04, GS-RUN-001, GS-APL-015, ADR-0008, ADR-0016, ADR-0018 | TV-009, TV-010, TV-019, TV-056–TV-057, TV-065–TV-068 | Admission e stream bounded attivi; progresso intra-nodo, baseline hardware e soglie da misurare |
| NS-004 Riprendere il lavoro senza ricalcolo inutile | RF-001, RF-011, RF-047–RF-048, RF-070–RF-071, RF-075–RF-077, RF-081, RQ-004, RQ-033, RQ-043, RQ-059 | VA-03, VA-07, GS-DOM-001, GS-DAT-001, GS-ANA-001, ADR-0014, ADR-0016, ADR-0019, ADR-0021 | TV-001, TV-005, TV-037, TV-047, TV-050–TV-051, TV-054, TV-060, TV-072 | Artifact riusabili e storia dell'indagine sopravvivono alla riapertura; recovery read-only verso la generazione precedente verificata; indice, autosave e migrazione N-1 aperti |
| NS-005 Confrontare sottoinsiemi tramite metadati | RF-012, RF-013, RF-018–RF-021, RF-031, RF-040 | VA-02, VA-03, VA-06 | TV-007, TV-008, TV-027, TV-031 | Keyness fra revisioni esplicite verificata; selezione metadata-first incompleta |
| NS-006 Usare capacità headless e automatizzabili | RF-023, RF-080, RF-083, RQ-058, RQ-060, CV-003 | VA-01, VA-02, GS-QRY-001, GS-ANA-001, GS-API-001, ADR-0002, ADR-0016, ADR-0019, ADR-0022–ADR-0023 | TV-011, TV-053, TV-056, TV-071, TV-073 | Progetto/import, query, planner, esecuzione, Investigation ed export PDF/Markdown/CSV/JSON verificati in GlifiKit/CLI |
| NS-007 Ottenere risultati corretti e riproducibili | RF-022, RF-041, RF-045, RF-076, RF-081–RF-083, RQ-003, RQ-007–RQ-018, RQ-023–RQ-029, RQ-043–RQ-062, CV-014, CV-016 | VA-03–VA-06, GS-DAT-001, GS-ANA-001, GS-VAL-001, GS-SEC-001, GS-API-001, GS-APL-014–GS-APL-015, ADR-0006, ADR-0008, ADR-0013, ADR-0016–ADR-0019 | TV-004, TV-008, TV-009, TV-012, TV-016, TV-018–TV-020, TV-026–TV-033, TV-051, TV-054–TV-075 | Descriptor/DAG e prime analisi hanno prove riproducibili; validazione completa, hardware e studi restano incompleti |
| NS-008 Lavorare in app native macOS e iPadOS | RF-024, RF-072–RF-073, RF-083, RF-086, RQ-012, RQ-019–RQ-022, RQ-032, RQ-034, RQ-037–RQ-039, RQ-047, RQ-049–RQ-056, CV-001–CV-020 | VA-01, VA-02, VA-04, VA-05, VA-07, GS-UI-001, GS-PROD-001, GS-APL-014–GS-APL-015, ADR-0001, ADR-0003, ADR-0005, ADR-0006, ADR-0008, ADR-0011, ADR-0014–ADR-0018 | TV-013, TV-015–TV-025, TV-044, TV-048–TV-049, TV-058, TV-061–TV-069 | Percorso Must UI condiviso su Kit (GS-VER-035); audit dispositivo e App Store aperti |
| NS-009 Comprendere metodi e limiti | RF-026–RF-038, RF-042, RF-044–RF-046, RQ-023, RQ-025–RQ-028 | VA-06, ADR-0013, GS-MET-001 | TV-026–TV-032, TV-034–TV-036 | Profilo corpus e keyness bounded verificati; restanti metodi e review scientifica esterna aperti |
| NS-010 Analizzare metadati e tempo | RF-029, RF-031, RF-032, RF-035, RF-040 | VA-03, VA-06, GS-MET-001-17 | TV-027, TV-029–TV-031 | Aggregazione temporale headless realizzata (GS-VER-168); metadati persistenti e planner aperti |
| NS-011 Esplorare strutture multivariate e reti | RF-029, RF-033, RF-036–RF-039, RF-046 | VA-06, GS-MET-001-06, GS-MET-001-10, GS-MET-001-13–16, GS-MET-001-22 | TV-030, TV-032, TV-035 | CA/PCA/LSA, HAC, reti e viste dedicate (GS-VER-099–114); audit su dispositivo aperto |
| NS-012 Eseguire content analysis manuale | RF-043, RF-044, RQ-023, RQ-028 | VA-03, VA-06, GS-MET-001-20 | TV-027, TV-034 | Perimetro confermato; flusso MVP da decidere |
| NS-013 Valutare la qualità linguistica | RF-010, RF-041, RQ-027, RQ-029 | VA-02, VA-05, VA-06, ADR-0004, GS-MET-001-18 | TV-014, TV-026, TV-033 | Gold token V0 con split (GS-VER-036); metriche headless lemma/POS/NER/morfologia realizzate (GS-VER-168), backend e gold avanzati aperti |
| NS-014 Sintesi e topic classici riproducibili | RF-038, RF-042, RQ-025, RQ-028, CV-014 | VA-06, ADR-0008, ADR-0013, GS-MET-001-15, GS-MET-001-19, GS-PROD-001 | TV-028, TV-032, TV-036 | Specificati come evoluzione post-MVP |
| NS-015 Iniziare da domanda e intenzione | RF-049–RF-050, RF-063, RF-066, RF-074 | VA-07, ADR-0014, GS-UX-001-01, GS-UX-001-07 | TV-038, TV-039, TV-042, TV-045 | Domanda/intenzione/piano in UI Must; studi UX aperti |
| NS-016 Sviluppare indagini persistenti | RF-047–RF-048, RF-070–RF-071, RF-075–RF-076, RF-085, RQ-033, RQ-040, RQ-043 | VA-03, VA-07, GS-DOM-001, GS-DAT-001, ADR-0014, ADR-0016, ADR-0021–ADR-0023 | TV-037, TV-047, TV-050–TV-051, TV-059 | Storia append-only, selezione e proiezione Report PDF/Markdown/CSV/JSON verificate; altri eventi, autosave e UI aperti |
| NS-017 Ottenere analisi applicabili e spiegabili | RF-051, RF-053–RF-056, RF-068, RF-081–RF-083, RQ-035 | VA-04, VA-07, GS-ANA-001, GS-PROD-001, ADR-0014, ADR-0016 | TV-040–TV-042, TV-045, TV-054–TV-055 | Planner/esecutore e interpretazione descrittiva/keyness verificati; CollectionProfile qualitativo e spiegazione UI completa aperti |
| NS-018 Comprendere e verificare i risultati | RF-057–RF-065, RF-071, RF-073–RF-074, RF-082, RF-085, RQ-030–RQ-031, RQ-036, RQ-040 | VA-06, VA-07, GS-ANA-001, GS-VIZ-001, GS-PROD-001, ADR-0014, ADR-0016, ADR-0022–ADR-0023 | TV-043, TV-045, TV-047, TV-055, TV-058–TV-059 | Evidence/Finding/Caveat e Report selettivo nei quattro formati verificati; UI, studi e visualizzazioni aperti |
| NS-019 Interrogare numeri e segni | RF-061–RF-062, RQ-037 | VA-03, VA-06, VA-07, GS-MET-001-01, GS-MET-001-22, GS-UX-001-09 | TV-035, TV-044 | Classi di lineage definite; UI non implementata |
| NS-020 Esplorare oggetti e confrontarli | RF-066–RF-068 | VA-07, ADR-0014, GS-UX-001-07, GS-UX-001-08 | TV-041–TV-042, TV-045 | `compare.objects` pianifica keyness applicabile; oggetti di dominio e interazione da validare |
| NS-021 Comprendere solidità e limiti | RF-051, RF-055, RF-057, RF-064–RF-065, RQ-031, RQ-036 | VA-06, VA-07, GS-UX-001-05, GS-UX-001-06 | TV-040, TV-043, TV-045 | Policy descrittiva/keyness e insufficienza esplicita verificate senza score universale; calibrazione e altre famiglie aperte |
| NS-022 Esperienza nativa e accessibile | RF-052, RF-072–RF-073, RF-084, RQ-030, RQ-032, RQ-034, RQ-037–RQ-039, RQ-047 | VA-05, VA-07, GS-UI-001, GS-VIZ-001, ADR-0006, ADR-0014, ADR-0016 | TV-015, TV-017–TV-018, TV-039, TV-044–TV-045, TV-048, TV-058 | Prima IA adattiva/localizzata implementata; audit assistivi e studi mancanti |
| NS-023 Domande naturali tipizzate | RF-049, RF-069, RQ-036 | VA-04, VA-07, ADR-0008, ADR-0014, GS-UX-001-11 | TV-046 | Funzione post-MVP specificata; implementazione assente |

## Autorità delle specifiche di design

| Specifica | Requisiti primari | View | Verifiche |
| --- | --- | --- | --- |
| GS-DOM-001 | RF-047–RF-048, RF-057–RF-058, RF-075 | VA-02, VA-03, VA-07 | TV-037, TV-043, TV-050 |
| GS-DAT-001 | RF-001–RF-014, RF-076–RF-078, RF-085; RQ-010, RQ-033, RQ-043–RQ-044 | VA-03 | TV-001–TV-006, TV-027, TV-037, TV-047, TV-051, TV-059–TV-060 |
| GS-LNG-001 | RF-008–RF-010, RF-025, RF-041, RF-079; RQ-029 | VA-03, VA-06 | TV-014, TV-033, TV-052 |
| GS-QRY-001 | RF-015–RF-018, RF-080; RQ-042 | VA-02–VA-04 | TV-007, TV-053, TV-060 |
| GS-ANA-001 | RF-053–RF-065, RF-068, RF-081–RF-083; RQ-024, RQ-035–RQ-036 | VA-03, VA-04, VA-06, VA-07 | TV-027, TV-041–TV-045, TV-054–TV-056 |
| GS-RUN-001 | RF-083; RQ-001–RQ-002, RQ-006, RQ-009, RQ-011, RQ-018, RQ-041, RQ-048, RQ-052–RQ-055 | VA-04, VA-05 | TV-009–TV-010, TV-012, TV-018–TV-019, TV-056–TV-057, TV-065–TV-068 |
| GS-UI-001 | RF-050, RF-052, RF-061, RF-066–RF-074; RQ-030–RQ-039, RQ-047 | VA-07 | TV-039–TV-048, TV-058 |
| GS-VIZ-001 | RF-046, RF-062, RF-084; RQ-028, RQ-037 | VA-06, VA-07 | TV-035, TV-044, TV-058 |
| GS-VAL-001 | RF-022, RF-041, RF-045; RQ-008, RQ-023–RQ-029, RQ-045 | Tutte | TV-026–TV-036, TV-052–TV-060 |
| GS-PROD-001 | RF-024–RF-025, RF-086; RQ-020 | VA-01, VA-05, VA-07 | TV-024–TV-025, TV-061 |
| GS-SEC-001 | RQ-042, RQ-044, RQ-046, RQ-049–RQ-050, RQ-057 | Tutte le superfici non fidate | TV-060, TV-062–TV-063, TV-070 |
| GS-API-001 | RF-023, RF-080, RF-083; RQ-007, RQ-011, RQ-058, RQ-060 | VA-01, VA-02, VA-04 | TV-011–TV-012, TV-056, TV-071, TV-073 |

## Matrice di conformità implementativa

La fonte machine-readable è
[`Config/Compliance/specification-matrix.json`](../Config/Compliance/specification-matrix.json).
Ogni riga collega una clausola a requisito, documento autorevole, codice, test,
fixture, evidenza e gate. `make check-compliance` verifica ID univoci, requisiti e
path esistenti e impedisce le promozioni prive delle prove minime.

| Stato | Significato | Riferimenti minimi |
| --- | --- | --- |
| `specified` | contratto presente, implementazione non dichiarata | specifica e requisito |
| `implemented` | codice presente, verifica non ancora acquisita | specifica, requisito e codice |
| `verified` | prova riproducibile registrata | specifica, requisito, codice, test ed evidenza |
| `blocked` | lavoro impedito da una lacuna esplicita | specifica, requisito e `blockingReason` |

La matrice include 45 clausole ad alto rischio e rende visibili, senza
falsi positivi, le lacune su corpus italiano, baseline numerica, SupportPolicy e
ranking, studi UX, PDF/OCR e hardware. La domanda “GS-DAT, protocollo di commit: è
implementato e provato?” ottiene quindi stato, percorsi e blocco dalla stessa riga.
L'estensione alle restanti clausole avviene prima del coding tramite Definition of
Ready; l'assenza di una riga per codice nuovo è una non conformità.

## Evidenze acquisite

| Evidenza | Verifiche coperte | Esito | Limite |
| --- | --- | --- | --- |
| [GS-VER-177](evidenze/GS-VER-177-betweenness-indicizzata.md) | TV-008, TV-009, TV-033; RF-039, RQ-008, RQ-009, RQ-063 | Undici regressioni Release, confronti bitwise e gate completo con 764 test superati | Misure locali con contesa; nessuna soglia o promozione scientifica |
| [GS-VER-179](evidenze/GS-VER-179-identita-canoniche.md) | RQ-009, RQ-023, RQ-028, RQ-042, RQ-063; CMP-187 | Riferimenti canonici, manomissioni, 48 osservazioni Release e gate macOS con 771 test superati | Encoder/SHA del produttore inclusi; solo SHA di verifica esclusi; tre produttori Core |
| [GS-VER-178](evidenze/GS-VER-178-digest-export-viste.md) | TV-058; RF-084, RQ-028, RQ-044, RQ-063 | Vettori, bundle completo, nove regressioni Release e gate completo con 764 test superati | Verifica grande invariata; API e profilo v1 invariati |
| [GS-VER-176](evidenze/GS-VER-176-cancellazione-resampling.md) | TV-012, TV-056, TV-057; RQ-011, RQ-041, RQ-063 | Superato: checkpoint intra-replica, parità e gate congiunto | Limite in osservazioni ricampionate, non deadline; sort non preemptive |
| [GS-VER-175](evidenze/GS-VER-175-integrita-export-viste.md) | TV-058; RF-084, RQ-028, RQ-044 | Superato: RED/verde, quattro famiglie e gate congiunto | Integrità interna del bundle; autenticazione e progetto esterno fuori contratto |
| [GS-VER-174](evidenze/GS-VER-174-betweenness-cammini-estremi.md) | TV-008, TV-009, TV-033; RF-039, RQ-008, RQ-009, RQ-063 | Superato: estremi, riferimenti indipendenti e gate congiunto | Nessuna nuova API, variante, dipendenza o promozione scientifica |
| [GS-VER-173](evidenze/GS-VER-173-layout-e-visite-analitiche.md) | TV-008, TV-009, TV-032, TV-033, TV-036; RQ-008, RQ-009, RQ-063 | Superato: 18 confronti identici, 544 test e gate completo | CMP-177 `implemented`; NMF alto +0,7% tempo, bootstrap +96 KiB RSS; nessuna promozione scientifica |
| [GS-VER-172](evidenze/GS-VER-172-query-sparse-e-silhouette.md) | TV-008, TV-009, TV-029, TV-032; RF-030, RF-037; RQ-008, RQ-009, RQ-063 | Superato: venti confronti finali, 440 test e 185 righe di oracoli; gate completo | CMP-176 `implemented`; nessuna promozione dei metodi o soglia prestazionale |
| [GS-VER-171](evidenze/GS-VER-171-integrazione-algoritmi.md) | TV-008, TV-009, TV-029, TV-032, TV-033, TV-036; RQ-008, RQ-063 | Superato: integrazione isolata, correzione Welch, 425 test e 177 righe di oracoli sulla base upstream `fe6f654` | Evidenze storiche GS-VER-168/169/170 conservate; nuovo gate completo eseguito sulla proiezione integrata |
| [GS-VER-170](evidenze/GS-VER-170-raffinamento-algoritmi.md) | TV-008, TV-009, TV-029, TV-032, TV-033, TV-036; RQ-008, RQ-009, RQ-063 | Superato nello snapshot storico sorgente: 14 confronti Release, 480 test e gate completo; riferimenti diretti e oracolo degli estremi BM25 | Nessuna promozione scientifica o soglia; costi dei fallback e memoria dichiarati |
| [GS-VER-169](evidenze/GS-VER-169-ottimizzazione-algoritmi.md) | TV-008, TV-009, TV-029, TV-032, TV-033, TV-036; RQ-008, RQ-009, RQ-063 | Superato nello snapshot storico sorgente: 13 confronti Release prima/dopo, controlli input/output invariati, 447 test e gate completo; cache HAC, K-means incrementale, CSR PageRank e visite ridotte | Misure locali informative; compromessi dichiarati, formule/tolleranze e stati scientifici invariati |
| [GS-VER-168](evidenze/GS-VER-168-completamento-algoritmi.md) | TV-008, TV-029, TV-032, TV-033, TV-036; RF-026, RF-028, RF-037, RF-038, RF-040, RF-041, RF-042, RF-045 | Superato nello snapshot storico sorgente: distribuzioni/OLS, descrittive, Welch ANOVA, HAC/NMF, tempo, metriche linguistiche e riassunti a grafo; 431 test, 152 righe di oracoli, CLI/recovery e build macOS/iPadOS | Primitive nuove candidate; planner/UI e validazione empirica restano separati |
| [GS-VER-163](evidenze/GS-VER-163-integrita-documenti-macos.md) | TV-001, TV-058, TV-071 | Superato: otto test del modello macOS in locale e gate CI `xcode-27` (`verify`, `app-store-baseline`) su `main` `a86a53b`; inizializzazione non distruttiva, attacco idempotente e sessione conservata dopo apertura fallita | Conteggio dei test macOS non visibile nel log remoto (`-quiet`); GUI, sandbox reale, autosave e file provider aperti; CMP-107 verified |
| [GS-VER-230](evidenze/GS-VER-230-selezione-kwic-coerente-macos.md) | TV-003, TV-058, TV-071; RF-009, RF-017, RQ-047 | RED/GREEN, gate e preflight macOS superati prima su 4d6969dd e poi sul checkpoint ffbfb431; selezione e fonte coerenti | CMP-230 verified per automatici; layout HomeView successivo escluso, nessun audit GUI o iPadOS |
| [GS-VER-231](evidenze/GS-VER-231-indice-fonti-ui-macos.md) | TV-009, TV-018, TV-058; RQ-009, RQ-013, RQ-047, RQ-063 | Cinque stadi Release con output identici; tre candidati respinti e predicato Sendable misurato con compromessi espliciti | CMP-231 verified per automatici sul checkpoint ffbfb431; nessun beneficio universale o prova GUI/energia/G4; WIP 223 escluso |
| [GS-VER-232](evidenze/GS-VER-232-selezione-visuale-coerente-macos.md) | TV-058, TV-071; RF-084, RQ-028, RQ-047 | RED/GREEN, gate e preflight macOS superati prima su 4d6969dd e poi sul checkpoint ffbfb431; mark e contesto coerenti | CMP-232 verified per automatici; layout HomeView successivo escluso, nessun audit GUI o iPadOS |
| [GS-VER-198](evidenze/GS-VER-198-keyness-macos.md) | TV-031, TV-058, TV-071; RF-031, RF-045, RQ-026 | 67 nuove esecuzioni client e sette di facciata superate; target macOS 55 definizioni/195 esecuzioni e gate/preflight superati sullo snapshot 0ed9b459 | CMP-198 verified per automatici; 48 DTO del helper distinti dal package end-to-end, GUI e G4 aperti |
| [GS-VER-199](evidenze/GS-VER-199-identita-keyness.md) | TV-004, TV-005, TV-027, TV-031, TV-071; RF-011, RF-031, RQ-003, RQ-024, RQ-058 | Due RED, quattro test Core e gate macOS superati: livello/budget della cache, guard su payload difforme e riapertura del legacy v2 senza riscrittura | CMP-199 verified per automatici sullo snapshot 0ed9b459; nessuna prova del payload v1 pre-Fisher/CI, nuova formula o migrazione |
| [GS-VER-197](evidenze/GS-VER-197-ponderazione-termini-macos.md) | TV-029, TV-030, TV-058, TV-071; RF-029, RF-030 | 78 esecuzioni dedicate superate: 54 varianti, 20 DTO incoerenti e quattro ulteriori test; gate/preflight macOS superati sullo snapshot 58d18024 | CMP-197 verified per automatici; contenimento helper distinto dal package end-to-end, GUI e G4 aperti |
| [GS-VER-196](evidenze/GS-VER-196-collegamento-documenti-macos.md) | TV-001, TV-012, TV-071; RF-001, RQ-011, RQ-032, RQ-058 | RED riprodotto, cinque regressioni e gate/preflight macOS superati sullo snapshot 58d18024 | CMP-196 verified per automatici; cancellazione durante letture candidate revisionata, non forzata dal test; iPadOS e G4 aperti |
| [GS-VER-195](evidenze/GS-VER-195-cancellazione-analisi-dirette-macos.md) | TV-012, TV-071; RQ-011, RQ-058 | Otto nuove esecuzioni superate: sei analisi cancellabili, propagazione al figlio, commit tardivo valido e retry; gate e preflight macOS superati | Solo flussi dichiarati; GUI manuale, altre operazioni, iPadOS e G4 aperti |
| [GS-VER-194](evidenze/GS-VER-194-anteprima-export-macos.md) | TV-018, TV-060; RQ-013, RQ-044 | Quattro nuovi test superati, con export reale: anteprima UTF-8 bounded fuori dal Main Actor e receipt indipendente; gate e preflight macOS superati | Nessuna prova Instruments/provider, iPadOS e G4 aperti |
| [GS-VER-193](evidenze/GS-VER-193-contenuto-accessibile-macos.md) | TV-017, TV-058; RQ-012 | Superato nel profilo macOS: tre override accessibili rimossi soltanto su macOS | Correzione statica, nessun audit VoiceOver o G4 attestato |
| [GS-VER-192](evidenze/GS-VER-192-frequenze-mtld-macos.md) | TV-007, TV-029, TV-058, TV-071; RF-019, RF-020, RF-027 | Otto nuove esecuzioni lessicali superate nel modello: denominatori/pagine e MTLD finito/infinito/nullo; gate e preflight macOS superati | Solo API esistenti; GUI manuale, iPadOS e G4 aperti |
| [GS-VER-191](evidenze/GS-VER-191-bm25-macos.md) | TV-029, TV-058, TV-071; RF-030, RQ-003, RQ-058 | Due nuovi test BM25 superati nel modello: scope/query lessicale, score zero/OOV, riuso e stato conservati; gate e preflight macOS superati | Nessun match KWIC inventato; GUI manuale, iPadOS e G4 aperti |
| [GS-VER-190](evidenze/GS-VER-190-riassunto-macos.md) | TV-036, TV-058, TV-071; RF-042, RF-077, RF-078 | Superato nel profilo macOS: riassunto contestuale macOS con scope e parametri espliciti, coordinate estratte distinte dai sourceRanges originali | Solo due metodi dichiarati; GUI, iPadOS e famiglie restanti aperti |
| [GS-VER-188](evidenze/GS-VER-188-gate-macos.md) | TV-013, TV-049, TV-076; RQ-005, RQ-063 | Superato nel profilo macOS: profilo macOS esplicito con controlli condivisi invariati | Non equivale al gate globale; iPadOS e G4 non certificati |
| [GS-VER-187](evidenze/GS-VER-187-riapertura-nativa-macos.md) | TV-001, TV-058, TV-071; RF-001, RQ-004 | Superato nel profilo macOS: routing Riapri macOS verso azione documentale nativa con dipendenza iniettabile | Confine hostless; finestre SwiftUI, autosave e G4 aperti |
| [GS-VER-186](evidenze/GS-VER-186-cancellazione-modello-macos.md) | TV-012, TV-071; RQ-011, RQ-058 | Superato nel profilo macOS: annullamento e cleanup terminale mantengono ownership e stato occupato coerenti | Solo automatici per scelta esplicita; Mac bloccato, GUI/VoiceOver e G4 aperti |
| [GS-VER-185](evidenze/GS-VER-185-importazione-parziale.md) | TV-002, TV-071; RF-002, RF-003, RQ-058 | Gate locale, packaging e undici test macOS superati: stato coerente dopo import parziale, progresso azzerato e query/riapertura utilizzabili; CMP-108 verified | GUI, sandbox reale e file provider aperti |
| [GS-VER-150](evidenze/GS-VER-150-interfaccia-essenziale.md) | TV-015, TV-017–TV-018, TV-039, TV-044, TV-048, TV-058 | Branch UI: make verify, 246 test e oracoli superati | Audit assistivi, contrasto, pseudo-lingua e dispositivi fisici aperti |
| [GS-VER-001](evidenze/GS-VER-001-bootstrap-ambiente.md) | TV-011 preliminare; TV-013 build baseline | Superato | Non copre flussi funzionali, firma o dispositivi fisici |
| [GS-VER-002](evidenze/GS-VER-002-baseline-linguistica-italiana.md) | TV-014 configurazione iniziale | Superato | Non copre ancora la qualità delle analisi linguistiche italiane |
| [GS-VER-003](evidenze/GS-VER-003-interfaccia-internazionalizzabile.md) | TV-015 catalogo e build `it`/`en` | Superato | Test UI del cambio lingua richiesti quando esisteranno flussi interattivi |
| [GS-VER-004](evidenze/GS-VER-004-baseline-applicativa-apple.md) | TV-016 baseline Apple; predisposizione TV-017/TV-018 | Superato | Audit UI, profiling e dispositivi richiesti con i primi flussi funzionali |
| [GS-VER-005](evidenze/GS-VER-005-ridenominazione-glifi-studio.md) | Regressione TV-013, TV-015 e TV-016 dopo ADR-0007 | Superato | Non copre disponibilità legale del nome, firma o sistemi esterni |
| [GS-VER-006](evidenze/GS-VER-006-portafoglio-tecnologico-apple.md) | Strategia ADR-0008 e predisposizione TV-019–TV-021 | Superato | Non sostituisce benchmark e prove funzionali su dispositivi reali |
| [GS-VER-009](evidenze/GS-VER-009-preflight-app-store.md) | TV-022; baseline di TV-023 e TV-025 | Superato localmente | Packaging senza firma; submission, account Apple, prodotto e dispositivi esclusi |
| [GS-VER-012](evidenze/GS-VER-012-revisione-fondazione-scientifica.md) | Revisione documentale di TV-026–TV-036 | Superato per struttura e coerenza | Non costituisce validazione delle future implementazioni né peer review scientifica esterna |
| [GS-VER-013](evidenze/GS-VER-013-revisione-esperienza-utente.md) | Revisione documentale e architetturale di TV-037–TV-048 | Superato per struttura e coerenza | Non costituisce implementazione UI né validazione con utenti o tecnologie assistive |
| [GS-VER-014](evidenze/GS-VER-014-baseline-swift-6-4.md) | CV-020; TV-049 e regressione TV-011/TV-013 | Superato localmente | CI remota non avviata per il budget Actions già registrato |
| [GS-VER-015](evidenze/GS-VER-015-specifiche-di-design.md) | Revisione documentale di TV-050–TV-061 | Superato per struttura e coerenza | Non costituisce implementazione, benchmark o validazione scientifica/UX |
| [GS-VER-016](evidenze/GS-VER-016-osservabilita-e-sostenibilita-macos.md) | TV-062, TV-064–TV-065; baseline statica TV-063/TV-069 | Superato localmente per policy, test, build e packaging | Profiling event-driven, hardware e Organizer TV-063/TV-066–TV-068 ancora aperti |
| [GS-VER-017](evidenze/GS-VER-017-sicurezza-api-e-conformita.md) | Revisione documentale TV-070–TV-076 e gate della matrice | Superato localmente per contratti e automazione | Non prova parser, persistenza, API funzionale, corpus, benchmark o studi UX |
| [GS-VER-018](evidenze/GS-VER-018-primo-incremento-verticale.md) | Slice parziale TV-002, TV-003, TV-040, TV-052 e TV-073 | Superato localmente per TXT bounded e integrazione Xcode | Non prova streaming, package, corpus gold, UI assistiva o dispositivi fisici |
| [GS-VER-019](evidenze/GS-VER-019-package-glifi-transazionale.md) | Slice parziale TV-001, TV-002, TV-051, TV-060, TV-071–TV-073 | Superato localmente per package G2, commit point e API/CLI | Non prova power-loss, provider reali, migrazione, recovery completa o DocumentGroup |
| [GS-VER-020](evidenze/GS-VER-020-query-ast-kwic-bounded.md) | Slice parziale TV-003, TV-007, TV-053, TV-060 e TV-073 | Superato localmente per QueryAST, parser, regex NFA, KWIC e CLI | Non prova indice, metadati/annotazioni, fuzz, benchmark, streaming o navigazione UI |
| [GS-VER-021](evidenze/GS-VER-021-markdown-spanmap.md) | Slice parziale TV-002, TV-003, TV-007, TV-051, TV-060 e TV-073 | Superato localmente per estrazione Markdown, SpanMap e sourceRanges | Non prova document model/CommonMark completo, streaming, fuzz o navigazione UI |
| [GS-VER-022](evidenze/GS-VER-022-profilo-corpus-riproducibile.md) | Slice parziale TV-008, TV-011, TV-029, TV-030, TV-056, TV-064 e TV-073 | Superato localmente per profilo corpus bounded e reference seed indipendente | Non prova segmenti, streaming/spill, tempo, UI, export o benchmark; persistenza acquisita da GS-VER-026 |
| [GS-VER-023](evidenze/GS-VER-023-keyness-gtest-bh.md) | Slice parziale TV-008, TV-011, TV-031, TV-056, TV-064 e TV-073 | Superato localmente per keyness G-test/effect/BH bounded e reference seed indipendente | Non prova Fisher/CI, corpus gold, UI, review esterna o benchmark; persistenza acquisita da GS-VER-026 |
| [GS-VER-024](evidenze/GS-VER-024-analysis-descriptor-dag.md) | Slice parziale TV-004, TV-005, TV-027, TV-028, TV-054 e TV-060 | Superato localmente per descriptor canonico, DAG bounded, invalidazione e riuso | Persistenza/esecuzione acquisite da GS-VER-025/026; scheduler, recovery, fuzz e benchmark aperti |
| [GS-VER-025](evidenze/GS-VER-025-persistenza-artifact-dag.md) | Slice parziale TV-001, TV-004, TV-005, TV-027, TV-051, TV-054, TV-060 e TV-072 | Superato localmente per persistenza Artifact/DAG, riapertura fail-closed e commit point | Non prova kill reale, power-loss, file provider o GC; commit analisi/planner acquisiti da GS-VER-026/027 |
| [GS-VER-026](evidenze/GS-VER-026-analisi-persistenti-riusabili.md) | Slice parziale TV-004, TV-005, TV-008, TV-011, TV-031, TV-054, TV-056, TV-060 e TV-073 | Superato localmente per commit e riuso di profilo corpus e keyness | Non prova altre famiglie, streaming/spill, concorrenza multiprocesso, UI o hardware; planner acquisito da GS-VER-027 |
| [GS-VER-027](evidenze/GS-VER-027-planner-mvp-deterministico.md) | Slice parziale TV-005, TV-041, TV-054, TV-060 e TV-073 | Superato localmente per planner puro, rationale, budget, persistenza e Kit/CLI | Non prova catalogo Must completo, runtime/hardware, esecuzione piano, UI o studi con utenti |
| [GS-VER-028](evidenze/GS-VER-028-esecuzione-piano-progressi.md) | Slice parziale TV-005, TV-012, TV-056, TV-065, TV-071 e TV-073 | Superato localmente per admission, esecuzione, progresso, cancellazione e riuso Core/Kit/CLI | Non prova progresso intra-nodo, checkpoint, parallelismo, UI, hardware o benchmark |
| [GS-VER-029](evidenze/GS-VER-029-loop-qualita-dialetto-swift.md) | CV-020; TV-049; loop GS-DEV-002 / ADR-0020; CI `static-quality`/`format-check`/`verify`/`app-store-baseline` | Superato localmente e sui runner GitHub | Dispositivi fisici, distribuzione firmata e revisione App Store restano aperti |
| [GS-VER-030](evidenze/GS-VER-030-evidence-finding-caveat.md) | Slice parziale TV-027, TV-043, TV-054–TV-055, TV-071 e TV-073 | Superato localmente per interpretazione deterministica, identità e lineage | Conflitti, altre famiglie, UI e validazione scientifica completa aperti |
| [GS-VER-031](evidenze/GS-VER-031-investigation-history.md) | Slice parziale TV-037, TV-047, TV-050–TV-051, TV-059–TV-060 e TV-072–TV-073 | Superato localmente per storia append-only, rami, migrazione e superfici | Altri eventi, autosave, recovery reale e UI aperti |
| [GS-VER-032](evidenze/GS-VER-032-export-scientifico.md) | Slice parziale TV-047, TV-059–TV-060 e TV-072–TV-074 | Superato localmente per Report JSON/Markdown, manifest, digest, staging e superfici | PDF/CSV acquisiti da GS-VER-033; firma, preview UI e kill reale aperti |
| [GS-VER-033](evidenze/GS-VER-033-export-pdf-csv.md) | Slice parziale TV-047, TV-059–TV-060 e TV-072–TV-074 | Superato localmente per PDF/A-2u taggato e CSV lossless in Core/Kit/CLI | Firma, preview UI, VoiceOver manuale e kill reale aperti |
| [GS-VER-072](evidenze/GS-VER-072-process-kill-recovery.md) | Slice parziale TV-051, TV-060 e TV-072 | Superato localmente per 16 checkpoint `SIGKILL`, riapertura/ispezione e retry di import/Artifact/export | Non prova power-loss, indice, autosave, migrazione, storia o file provider reali |
| [GS-VER-073](evidenze/GS-VER-073-recovery-read-only-generazione-precedente.md) | Slice parziale TV-051 e TV-060 | Superato localmente per apertura read-only della generazione precedente verificata senza riscrivere il package | Richiede un manifest leggibile; non copre database inapribile, GC, retention o UI |
| [GS-VER-084](evidenze/GS-VER-084-tabelle-contingenza-cramers-v.md) | Slice parziale TV-008 e TV-031 | Superato localmente per `PearsonChiSquareRxC-v1`, `CramersV-v1` e residui bounded, incrociati con la forma chiusa `erfc` del keyness a df=1 | Non prova persistenza, wiring Kit/CLI, provenienza per cella, Fisher/Monte Carlo RxC o Correspondence Analysis |
| [GS-VER-085](evidenze/GS-VER-085-dispersione-griesdpnorm-juillandd.md) | Slice parziale TV-008 e TV-029 | Superato localmente per `GriesDPnorm-v1` e `JuillandD-equal-v1` bounded su partizione esplicita | Non prova wiring al profilo corpus persistito, altre partizioni, dispersion plot o corpus gold |
| [GS-VER-086](evidenze/GS-VER-086-similarita-insiemi-vettori-distribuzioni.md) | Slice parziale TV-008 e TV-032 | Superato localmente per Jaccard/Dice, Cosine/Euclidean/Manhattan e KL/JS/Hellinger bounded, incrociati con forme chiuse note | Non prova persistenza, wiring Kit/CLI, varianti pesate/multiset o corpus gold |
| [GS-VER-087](evidenze/GS-VER-087-welch-t-oneway-anova.md) | Slice parziale TV-008 e TV-031 | Superato localmente per Welch t e ANOVA one-way con p-value asintotico, incrociati con identità Cauchy e F=t² | Non prova le altre famiglie GS-MET-001-21, intervalli, bootstrap/permutation, persistenza o wiring Kit/CLI |
| [GS-VER-088](evidenze/GS-VER-088-cohen-kappa-krippendorff-alpha.md) | Slice parziale TV-008 e TV-034 | Superato localmente per Cohen's Kappa e Krippendorff's Alpha nominale bounded, con valori a forma chiusa | Non prova codebook, codifiche persistite, livelli ordinali/intervallo, persistenza o wiring Kit/CLI |
| [GS-VER-089](evidenze/GS-VER-089-collocazione-pmi-npmi-dice-logdice.md) | Slice parziale TV-029 e TV-032 | Superato localmente per PMI/NPMI/Dice/Jaccard/t-score/logDice bounded su tabella 2×2 esplicita | Non prova estrazione del contesto dal testo, reti di co-occorrenza, persistenza o wiring Kit/CLI |
| [GS-VER-090](evidenze/GS-VER-090-grafo-degree-pagerank.md) | Slice parziale TV-032 e TV-035 | Superato localmente per grafo diretto, Degree/WeightedDegree, PageRank, Betweenness e HarmonicCloseness bounded, incrociati con casi a forma chiusa | Non prova componenti/eigenvector centrality, costruzione da testo, persistenza o wiring Kit/CLI |
| [GS-VER-091](evidenze/GS-VER-091-similarita-corpus-persistita-kit-cli.md) | Slice parziale TV-004, TV-011, TV-032, TV-054, TV-056 e TV-073 | Superato localmente per `corpus-term-similarity-v1` persistito, riusato e con parità GlifiCore/Kit/CLI | Non prova Euclidean/Manhattan/KL/JS/Hellinger né le altre primitive di sessione wired; `make verify` bloccato da un problema preesistente non correlato |
| [GS-VER-092](evidenze/GS-VER-092-wiring-persistente-moduli-derivati.md) | Slice parziale TV-004, TV-011, TV-029, TV-031, TV-032, TV-034, TV-035, TV-054, TV-056 e TV-073 | Superato localmente per il wiring persistente e riusabile, con parità GlifiCore/Kit/CLI, di association, dispersion, group-metric, collocations, network, agreement e similarity v2 | Non prova metodi SVD, altre famiglie statistiche, co-occorrenze a finestra, soglie/componenti di rete né UI/planner |
| [GS-VER-093](evidenze/GS-VER-093-pdf-xref-traslazione-corretta.md) | Correzione difetto RQ-061 (export PDF) | Superato localmente per offset xref coerenti dopo la sostituzione dei metadati XMP | Non aggiunge un validatore PDF/A esterno né una validazione strutturale generale |
| [GS-VER-094](evidenze/GS-VER-094-collocazioni-a-finestra-persistite.md) | Slice parziale TV-008, TV-029, TV-032, TV-054, TV-056 e TV-073 | Superato localmente per `corpus-window-collocation-v1` persistito, riusato e con parità GlifiCore/Kit/CLI | Non prova pesatura per distanza, lineage per cella, posizioni né UI/planner |
| [GS-VER-095](evidenze/GS-VER-095-statistica-non-parametrica-e-correlazione.md) | Slice parziale TV-031, TV-054, TV-056 e TV-073 | Superato localmente per Pearson, Spearman, Mann–Whitney, Kruskal–Wallis, Bonferroni/BH e wiring group-metric v2 e correlate | Non prova p-value esatti di correlazione, intervalli, Wilcoxon, bootstrap, permutation, post-hoc né UI/planner |
| [GS-VER-096](evidenze/GS-VER-096-t-appaiato-wilcoxon-cohen-d.md) | Slice parziale TV-031, TV-054, TV-056 e TV-073 | Superato localmente per OneSampleT, PairedT, WilcoxonSignedRank bounded e CohenD-pooled nel confronto di gruppo v3 persistito | Non collega test appaiati a operazioni persistite; nessun intervallo per d né Hedges' g |
| [GS-VER-097](evidenze/GS-VER-097-bootstrap-e-permutazione.md) | Slice parziale TV-031, TV-054, TV-056 e TV-073 | Superato localmente per SplitMix64, BootstrapPercentile, PermutationMeanDifference e confronto di gruppo v4 persistito | Non prova BCa, bootstrap a blocchi, seed come parametro di richiesta né UI/planner |
| [GS-VER-098](evidenze/GS-VER-098-post-hoc-a-coppie-con-famiglie.md) | Slice parziale TV-031, TV-054, TV-056 e TV-073 | Superato localmente per il post-hoc a coppie persistito come nodo separato, con Bonferroni e BH per famiglia e parità GlifiCore/Kit/CLI | Non prova Tukey, Games–Howell, Dunn, contrasti pianificati né UI/planner |
| [GS-VER-099](evidenze/GS-VER-099-tukey-games-howell-dunn-effect-size.md) | Slice parziale TV-031, TV-054, TV-056 e TV-073 | Superato localmente con oracolo R per Tukey, Games–Howell, Dunn, Hedges g, rank-biserial, ε², Fisher-z, Spearman esatto e post-hoc v2 persistito | Contrasti pianificati aperti |
| [GS-VER-100](evidenze/GS-VER-100-bca-contrasti-appaiati-intervalli.md) | Slice parziale TV-031, TV-054, TV-056 e TV-073 | Superato localmente con oracolo R per BCa, contrasti pianificati, confronto appaiato persistito, correlazione v2 e confronto di gruppo v5 con opzioni di richiesta | BCa solo per la media |
| [GS-VER-101](evidenze/GS-VER-101-reti-lessicali-componenti-comunita-lineage.md) | Slice parziale TV-008, TV-029, TV-032, TV-035, TV-054, TV-056 e TV-073 | Superato localmente per componenti, eigenvector (oracolo R), cammini pesati, Louvain, soglie, pesatura per distanza e lineage per cella/arco persistiti | Nessun oracolo esterno per Louvain; grafi molto grandi fuori dimensionamento |
| [GS-VER-102](evidenze/GS-VER-102-svd-ca-pca-lsa-nmf-clustering.md) | Slice parziale TV-032, TV-054, TV-056 e TV-073 | Superato localmente con oracolo R per SVD, CA, PCA, LSA, HAC, k-means e proprietà NMF, persistiti | Nessuna SVD sparsa/randomizzata; LDA, MDS, K-medoids e indici di validazione fuori ambito |
| [GS-VER-103](evidenze/GS-VER-103-accordo-livelli-fleiss-fisher-montecarlo.md) | Slice parziale TV-031, TV-034, TV-054, TV-056 e TV-073 | Superato localmente con oracolo R per Krippendorff per livello, Fleiss, bootstrap di alpha, Fisher esatto e χ² Monte Carlo persistiti | Codebook e codifiche persistite (RF-043) aperti |
| [GS-VER-104](evidenze/GS-VER-104-similarita-pesata-partizioni-xref-blocchi.md) | Slice parziale TV-029, TV-031, TV-032, TV-054, TV-056, TV-073 e RQ-061 | Superato localmente per similarità v3, dispersione v2 con partizioni dichiarate, validazione xref e bootstrap a blocchi | Conformità PDF/A completa richiede un validatore esterno |
| [GS-VER-105](evidenze/GS-VER-105-suite-oracoli-r-igraph-nmf.md) | Slice parziale TV-031, TV-032, TV-034, TV-035, TV-054 e TV-073 | Superato localmente: oracoli R/Python rieseguibili (`make check-oracles`) collegati ai letterali dei test, confronto con igraph (Louvain, modularità, cammini pesati, eigenvector, componenti) e NMF | Richiede R con igraph, NMF e Biobase; PDF/A completo non autorizzato |
| [GS-VER-106](evidenze/GS-VER-106-planner-v2-capability-estese.md) | Slice parziale TV-027, TV-028, TV-054, TV-056 e TV-073 | Superato localmente: planner-v2 con sette capability estese pianificate, eseguite e tracciate nell'interpretazione | Regole interpretative e viste UI delle famiglie estese aperte |
| [GS-VER-107](evidenze/GS-VER-107-validazione-pdfa-verapdf.md) | RQ-061 (export PDF) | Superato localmente: PDF esportati conformi PDF/A-2u secondo veraPDF, controllo negativo FAIL su xref corrotta, integrazione in `make verify` | Corpus PDF dedicato a script e font diversi aperto |
| [GS-VER-108](evidenze/GS-VER-108-scala-reti-e-svd-troncata.md) | Slice parziale TV-032, TV-035, TV-054 e TV-073 | Superato localmente: Dijkstra con heap, Louvain sparso e SVD troncata verificati contro igraph e R, LSA oltre il limite denso | Benchmark release su milioni di celle aperto; CA e PCA dense |
| [GS-VER-109](evidenze/GS-VER-109-benchmark-scala-release.md) | RF-038, RF-039 (prestazioni) | Osservato: SVD troncata su 5 milioni di celle 1,63 s, betweenness su 2 000 nodi 2,75 s, Louvain su 20 000 nodi 0,90 s in release | Soglie da confermare in G4 |
| [GS-VER-110](evidenze/GS-VER-110-policy-di-supporto-adr-0026.md) | GS-UX-006, ADR-0026 | Superato localmente: sette policy di supporto eseguibili e silhouette verificata contro R | Applicazione nell'interprete aperta |
| [GS-VER-111](evidenze/GS-VER-111-findings-famiglie-estese.md) | GS-UX-006, ADR-0026, RF-055 | Superato localmente: findings delle famiglie estese con classi, dimensioni e caveat ADR-0026 | Presentazione dedicata nelle app (P4) aperta |
| [GS-VER-112](evidenze/GS-VER-112-ca-pca-svd-troncata.md) | RF-033, RF-038 | Superato localmente: CA e PCA con backend troncato oltre il limite denso, identiche a Jacobi | — |
| [GS-VER-113](evidenze/GS-VER-113-intenzioni-estese-nelle-app.md) | GS-UX-004, GS-UX-006, RF-049 | Superato localmente: intenzioni estese selezionabili e findings estesi presentati nelle app | Viste dedicate in GS-VER-114 |
| [GS-VER-114](evidenze/GS-VER-114-viste-dei-risultati-estesi.md) | Slice parziale TV-035 e TV-044; RF-046, GS-VIZ-001, GS-MET-001-22 | Superato localmente: grafico fattoriale, dendrogramma, rete e tabella delle collocazioni come specifiche versionate da Artifact persistiti, con tabella equivalente, lineage e oracolo R per l'ordine delle foglie | Audit accessibilità su dispositivo (G4), export delle viste e viste collegate aperti |
| [GS-VER-115](evidenze/GS-VER-115-ponderazione-termini-e-bm25.md) | Slice TV-029; RF-030, GS-MET-001-07 | Superato localmente: varianti TF/IDF, normalizzazioni di riga e BM25-v1 verificate contro R e persistite | Normalizzazione pivotata e BM25F fuori specifica |
| [GS-VER-116](evidenze/GS-VER-116-mtld-bidirezionale.md) | Slice TV-029; RF-027, GS-MET-001-04 | Superato localmente: MTLD bidirezionale con +∞ esplicito verificato contro R e persistito | Oracolo R indipendente, non pacchetto terzo |
| [GS-VER-117](evidenze/GS-VER-117-ngrammi-e-frequenze-filtrate.md) | Slice TV-007, TV-008; RF-019, RF-020, GS-MET-001-04 | Superato localmente: n-grammi di caratteri e di parole con filtri dichiarati verificati contro R e persistiti | Nessuna lista di stopword predefinita per scelta |
| [GS-VER-118](evidenze/GS-VER-118-keyness-fisher-e-intervalli.md) | Slice TV-031; RF-031, GS-MET-001-08 | Superato localmente: selezione di Fisher pre-registrata e intervalli di Katz/Woolf verificati contro R e Python, payload keyness.v2 | Soglie di supporto validate in G4 |
| [GS-VER-119](evidenze/GS-VER-119-tassonomia-failure-eseguibile.md) | Slice TV-071; RQ-058, GS-API-001 § 8 | Superato localmente: tassonomia eseguibile, violazioni corrette, controllo statico nel gate | Asserzione solo in debug |
| [GS-VER-120](evidenze/GS-VER-120-fuzz-deterministico-parser.md) | Slice TV-060; RQ-044, THR-001, THR-009 | Superato localmente: 7.000 input di fuzz deterministico, invarianti di SpanMap e lineage, difetto del doppio BOM corretto | Fuzz guidato da copertura e PDF/OCR aperti |
| [GS-VER-121](evidenze/GS-VER-121-validation-manifest-capacita-estese.md) | Slice TV-059; RQ-045, GS-VAL-001 | Superato localmente: manifest V0–V4 per ponderazione/BM25, MTLD, n-grammi e keyness v2 | Stato candidate fino a review esterna degli oracoli |
| [GS-VER-122](evidenze/GS-VER-122-spanmap-componibili.md) | Slice TV-051; RF-078, GS-DAT-001 | Superato localmente: classe contributive e composizione di SpanMap con conservazione delle origini | Pipeline ancora a un passo |
| [GS-VER-123](evidenze/GS-VER-123-parita-queryast-client.md) | Slice TV-053; RF-080, GS-QRY-001 | Superato localmente: parità QueryAST fra GlifiCore, GlifiKit e CLI sulla fixture di query | GUI verificata per architettura, non su dispositivo |
| [GS-VER-124](evidenze/GS-VER-124-export-viste-con-provenienza.md) | Slice TV-058; RF-084, GS-VIZ-001 § Export | Superato localmente: bundle vista con manifest SHA-256, scrittura atomica e rifiuto di Artifact non correnti | PDF/PNG delle viste aperti |
| [GS-VER-125](evidenze/GS-VER-125-privacy-failure-e-revisioni.md) | Slice TV-051, TV-060; RQ-046, RF-077 | Superato localmente: canary assente da failure e CLI; revisioni distinte e incorporate | Log su dispositivo e riferimenti esterni aperti |
| [GS-VER-126](evidenze/GS-VER-126-storia-qualitativa-persistita.md) | Slice TV-034; RF-043, ADR-0027, GS-MET-001-20 | Superato localmente: storia qualitativa append-only persistita, compatibile e migrata | Operazioni Kit/CLI in C3 |
| [GS-VER-127](evidenze/GS-VER-127-codifica-qualitativa-kit-cli.md) | Slice TV-034; RF-043, RF-044 | Superato localmente: codifica e accordo dalle codifiche in GlifiKit e CLI; BOM nel testo sorgente corretto | UI di codifica aperta |
| [GS-VER-128](evidenze/GS-VER-128-codifica-nelle-app.md) | Slice TV-034; RF-043, GS-UX-001-16, ADR-0029 | Superato localmente: sezione «Codifica» nelle app su GlifiKit | Audit su dispositivo in G4 |
| [GS-VER-129](evidenze/GS-VER-129-selezione-libera-del-passaggio.md) | Slice TV-034; RF-043, GS-UX-001-16 § Accessibilità | Superato localmente: passaggi per frasi, caratteri o byte allineati ai confini di carattere in GlifiCore, GlifiKit, CLI e app | Selezione diretta con il puntatore e audit su dispositivo aperti |
| [GS-VER-130](evidenze/GS-VER-130-determinismo-accordo-e-modularita.md) | Slice TV-028; RQ-025, GS-MET-001-03 § Riduzioni concorrenti | Superato localmente: misure d'accordo e modularità identiche bit a bit dopo la correzione delle somme su contenitori hash | Nessun controllo automatico delle riduzioni nel gate |
| [GS-VER-131](evidenze/GS-VER-131-descrittore-v2-revisioni-dichiarate.md) | Slice TV-007; RF-011, GS-MET-001-01 § Profilo v2, ADR-0028 | Superato localmente: revisioni dichiarate nel descrittore, identità v1 invariata per valore d'oro, digest selettivo stabile dopo un'importazione estranea | Invariante, commit e riuso negli incrementi B e C |
| [GS-VER-132](evidenze/GS-VER-132-invariante-selettivo-e-trasporto.md) | Slice TV-005, TV-054; RF-011, GS-MET-001-02 § Validità e invalidazione, ADR-0028 | Superato localmente: invariante unico per i tre punti di enforcement e trasporto degli Artifact immutati al commit d'importazione | Fabbriche di analisi ancora non dichiaranti (incremento C) |
| [GS-VER-133](evidenze/GS-VER-133-riuso-selettivo-osservabile.md) | Slice TV-005, TV-054; RF-011, GS-MET-001-02 § Riutilizzo, ADR-0028 | Superato localmente: analisi dichiaranti riusate dopo un'importazione estranea in motore, GlifiKit e CLI, con fixture di persistenza v2 nel gate | Piano e interpretazione ancora legati all'intera generazione; nessun benchmark |
| [GS-VER-134](evidenze/GS-VER-134-misura-del-riuso-selettivo.md) | Slice TV-005, TV-009; RF-011, ADR-0024 | Osservato localmente: riuso selettivo a 0,066 s contro 0,333 s a freddo (rapporto 5,08) su corpus sintetico; attese della fixture v1 lette dal caso | Soglie non vincolanti; nessuna misura su corpus reali o hardware di riferimento |
| [GS-VER-135](evidenze/GS-VER-135-messaggi-delle-failure.md) | Slice TV-071; GS-API-001 § 8, GS-UX-001-14 | Superato localmente: ripiego per categoria, chiavi di GlifiKit tradotte e controllo nel gate contro la chiave grezza | Codici interni senza messaggio proprio; nessuna validazione con utenti |
| [GS-VER-136](evidenze/GS-VER-136-approvazione-numerica-e-tolleranze.md) | Slice TV-028; RQ-025, GS-VAL-001, ADR-0031 | Superato localmente: tolleranze dichiarate nei dodici manifest, sette capacità supported con oracolo indipendente e review registrata | Review esterna richiesta prima della 1.0; cinque capacità restano candidate |
| [GS-VER-137](evidenze/GS-VER-137-linea-di-base-tokenizzazione.md) | Slice TV-013; GS-MET-001-18, ADR-0030 | Superato localmente: P/R/F1 sui confini con linea di base legata al digest del corpus, regressione bloccata nel gate | Gold ancora sintetico (19 token): la misura non dice nulla sulla lingua reale |
| [GS-VER-138](evidenze/GS-VER-138-gold-italiano-su-prosa-reale.md) | Slice TV-013; GS-LNG-001, GS-MET-001-18, ADR-0030 | Superato localmente: gold su 434 token di prosa italiana di pubblico dominio, annotazione indipendente in accordo pieno con il prodotto | Un solo autore ottocentesco; dialogo, lemma, POS e NER esclusi |
| [GS-VER-139](evidenze/GS-VER-139-cache-di-build-limitata.md) | Slice TV-063; GS-DEV-002 § Cache di build | Superato localmente: picco su disco da ~37 GiB a 1,8 GiB, seconda esecuzione a 303 s contro 773 s, arresto anticipato se lo spazio non basta | Tetto prudenziale non ottimizzato; misure su una sola macchina |
| [GS-VER-141](evidenze/GS-VER-141-prima-ci-remota-verde.md) | TV-011, TV-013, TV-049; GS-STD-001-20, GS-REP-005, GS-WVR-001…004 | Superato su runner remoto: `verify` verde su `xcode-27` con 257 test, 22 checkpoint di recovery e build macOS/iPadOS; deroghe budget in rientro | Rscript e veraPDF assenti sul runner; dispositivi, firma e TestFlight non coperti; non conformità 2026-09-22→2026-10-03 registrata |
| [GS-VER-221](evidenze/GS-VER-221-integrazione-branch.md) | RF-028, TV-029, CMP-166; GS-STD-001-08/20 | Audit: sette tip storici con tree identici ai rispettivi squash già in main; gate locale combinato superato, con 537 test e build macOS/iPadOS | Conservati metodi headless, percorso persistito e prove storiche; nessuna promozione scientifica |
| [GS-VER-220](evidenze/GS-VER-220-leggi-lessicali-zipf-heaps.md) | Prima slice TV-029; RF-028, GS-MET-001-05, CMP-166 | Superato nella CI storica `xcode-27` sulla head `b3e9926` di #38: tre test Core (304 Core, 37 Kit) e contract test CLI `laws`; oracolo Python `lexical_laws.py` (`LAWS_*`) confrontato in locale | Gate locale combinato superato (GS-VER-221); preflight e CI definitivi nel record PR #38; fit OLS log-log descrittivo senza incertezza; una sola sequenza del gruppo; nessuna presentazione nelle app |
| [GS-VER-167](evidenze/GS-VER-167-costi-riassunto.md) | Robustezza TV-036; RF-042, GS-MET-001-19, CMP-164 | Costi non positivi rifiutati e confronto col budget residuo senza overflow; regressioni native e preflight da eseguire | Riproduzione isolata su Linux, non gate Apple; CMP-164 torna implemented |
| [GS-VER-166](evidenze/GS-VER-166-riassunto-textrank.md) | Sesta slice TV-036; RF-042, GS-MET-001-19, CMP-165 | In verifica sul runner remoto: oracolo Python esteso (`TEXTRANK_*`), test Core e contract test CLI aggiunti; controlli statici superati | Grafo di sovrapposizione con soglia zero e nodi pendenti uniformi; nessuna valutazione ROUGE o umana; CMP-165 implemented |
| [GS-VER-165](evidenze/GS-VER-165-riassunto-budget-caratteri.md) | Quinta slice TV-036; RF-042, GS-MET-001-19, CMP-164 | Superato in CI `xcode-27` sulla head `3c3cfef` di #31 e su `main` `4c59a50`: oracolo Python esteso (`*_SELECTED_C40`, `MMR_ORDER_C40_L05`), tre test Core su 299 e contract test CLI | Costo in scalari Unicode, non grafemi; nessuna valutazione ROUGE o umana; CMP-164 verified |
| [GS-VER-164](evidenze/GS-VER-164-riassunto-lexrank.md) | Quarta slice TV-036; RF-042, GS-MET-001-19, CMP-163 | Superato: oracolo Python esteso (`LEXRANK_*`), test Core/Kit (296 Core, 37 Kit) e contract test CLI nei quattro controlli CI `xcode-27` sulla head `c3f7bab` di #29 e su `main` `aaf8ff3` | Variante continua senza soglia; grafo denso fino a 2 000 nodi; nessuna valutazione ROUGE o umana; CMP-163 verified |
| [GS-VER-151](evidenze/GS-VER-151-riassunto-mmr.md) | Terza slice TV-036; RF-042, GS-MET-001-19, CMP-106 | Superato: oracolo Python esteso (`MMR_*`), test Core/Kit e contract test CLI nei quattro controlli CI `xcode-27` sulla head definitiva di #24 e su `main` `dfdcdbe` e `a86a53b` | Ridondanza come parametro del descrittore; rilevanza non normalizzata; nessuna valutazione ROUGE o umana; Rscript assente sul runner; CMP-106 verified |
| [GS-VER-149](evidenze/GS-VER-149-riassunto-centroide.md) | Seconda slice TV-036; RF-042, GS-MET-001-19, CMP-097 | Superato: gate nativo locale (261 test Core e 26 Kit, 115 righe di oracoli Python/R, compatibilità API/payload e CLI) e quattro controlli CI `xcode-27` sulla head definitiva della PR #22 e su `main` `3fa454f` | Metodo di punteggio come parametro del descrittore; nessuna valutazione ROUGE o umana; CMP-097 verified |
| [GS-VER-146](evidenze/GS-VER-146-riassunto-estrattivo.md) | Slice TV-036; RF-042, GS-MET-001-19, CMP-096 | Superato su runner remoto (#16, `19ca4c7`): oracolo Python indipendente, test di persistenza e contract test CLI aggiunti; controlli statici superati | Una sola famiglia; nessuna valutazione ROUGE o umana; Rscript assente sul runner |
| [GS-VER-142](evidenze/GS-VER-142-letture-directory-package.md) | Slice TV-060; RF-043, RQ-044, RQ-057, CMP-095 | Parziale: letture descriptor-relative, regressioni su directory simboliche e sostituzioni controllate; statici, lint e compilazione Apple superati | Test compilati, non eseguiti su host 26.5.2; scritture, SQLite, ACL e file provider esclusi dalla garanzia |
| [GS-VER-148](evidenze/GS-VER-148-letture-export.md) | Slice TV-060, TV-074; RQ-044, RQ-061, CMP-095 | Gate locale e CI superati (#21, `1883af9`), inclusi oracoli Python/R e veraPDF locali; letture export bounded/no-follow, regressioni e packaging; CMP-095 resta blocked | Inventario path-based e non bounded; nessuna protezione delle scritture, degli antenati o attestazione ACL/file provider |
| [GS-VER-144](evidenze/GS-VER-144-pubblicazione-oggetti-package.md) | Slice TV-060; RF-043, RQ-044, RQ-057, CMP-095 | Parziale: pubblicazione descriptor-relative ed esclusiva, regressioni su cinque tipi di oggetto e collisioni; gate locale e CI verdi su `97527ba`, integrata con #14 | Manifest replacement, cleanup e SQLite esclusi; CMP-095 resta blocked |
| [GS-VER-145](evidenze/GS-VER-145-staging-transazioni-package.md) | Slice TV-060; RF-043, RQ-044, RQ-057, CMP-095 | Parziale: staging privato, esclusivo e descriptor-relative; gate locale e CI verdi su `97527ba`, integrata con #14 | Manifest replacement, cleanup, SQLite e identità globale della radice esclusi; CMP-095 resta blocked |

## Catalogo delle verifiche pianificate

Incremento [GS-VER-148](evidenze/GS-VER-148-letture-export.md): GS-DOR-004 S4,
letture di manifest e payload dell'export ancorate alla radice aperta, limiti durante
la lettura e failure export tipizzate. Formato, inventario e digest invariati;
nessuna promozione di clausole o chiusura globale di TV-060.

Incremento [GS-VER-147](evidenze/GS-VER-147-permessi-queryast.md): TV-053 e TV-060,
RF-080, RQ-044, RQ-046, CMP-081. Permessi negati in `query --ast` classificati
`authorizationDenied`/`afterUserAction`; test CLI su file non leggibile e file
mancante. Statici e gate Xcode 27 superati in PR #18; concorre alla verifica G3
di CMP-081. EPERM/ACL e revoca concorrente non riprodotti separatamente.

Incremento [GS-VER-166](evidenze/GS-VER-166-riassunto-textrank.md): sesta slice di TV-036 con
RF-042 e CMP-165 (`implemented`): metodo `TextRankSentence-v1` del riassunto estrattivo,
centralità stazionaria del grafo di sovrapposizione lessicale con nodi pendenti uniformi e
`--method TextRankSentence-v1` in `glifi summarize`. Esito del gate remoto da registrare.

Incremento [GS-VER-220](evidenze/GS-VER-220-leggi-lessicali-zipf-heaps.md): prima slice di TV-029
per RF-028 con CMP-166 (`implemented`): rank-frequency, spectrum e vocabulary growth separati
dai fit `ZipfLogOLS-v1` e `HeapsLogOLS-v1` con residui e avviso descrittivo, persistiti come
Artifact `corpus-lexical-laws-v1` e disponibili in GlifiKit e `glifi laws`.

Incremento [GS-VER-165](evidenze/GS-VER-165-riassunto-budget-caratteri.md): quinta slice di TV-036
con RF-042 e CMP-164 (`verified`): unità di budget `Budget-characters-v1` del riassunto
estrattivo, costo in scalari Unicode del testo sorgente esatto di ogni frase e
`--characters <n>` in `glifi summarize`.

Incremento [GS-VER-164](evidenze/GS-VER-164-riassunto-lexrank.md): quarta slice di TV-036 con
RF-042 e CMP-163 (`verified`): metodo `LexRankSentence-v1` del riassunto estrattivo,
centralità stazionaria del grafo coseno continuo dei vettori frase con damping 0,85, limiti
fail-closed su nodi e iterazioni e `--method LexRankSentence-v1` in `glifi summarize`.

Incremento [GS-VER-151](evidenze/GS-VER-151-riassunto-mmr.md): terza slice di TV-036 con
RF-042 e CMP-106 (`verified`): politica di ridondanza `MMR-v1` del riassunto estrattivo,
`λ` e similarità coseno tra vettori frase nel descrittore, `selectionOrder` persistito per frase
scelta e `--mmr` in `glifi summarize`. CI su `main` `dfdcdbe` e `a86a53b` registrata nell'evidenza.

Incremento [GS-VER-149](evidenze/GS-VER-149-riassunto-centroide.md): seconda slice di
TV-036 con RF-042 e CMP-097 (`verified`): variante `CentroidCosine-v1` del riassunto
estrattivo, coseno tra vettore della frase e centroide del gruppo, vettori nulli esclusi con
flag `isEligible` persistito; metodo di punteggio come parametro del descrittore e `--method`
in `glifi summarize`. Gate locale e CI su `main` `3fa454f` registrati nell'evidenza.

Incremento [GS-VER-146](evidenze/GS-VER-146-riassunto-estrattivo.md): prima slice di
TV-036 con RF-042, GS-DOR-013 e CMP-096 (`verified`): riassunto estrattivo
`SentenceTFIDFMean-v1` con budget, tie-break, lineage della frase e distinzione dal generativo;
esito del gate remoto registrato nell'evidenza.

Incremento [GS-VER-145](evidenze/GS-VER-145-staging-transazioni-package.md): TV-060,
RF-043, RQ-044, RQ-057 e CMP-095. Directory di transazione nuove `0700`, file `0600`
creati esclusivamente tramite descriptor; promozione dalla stessa directory staged.
Non cambia il commit point; CI macOS 27 verde su `4bd5dde`, con 255 test Swift e
22 checkpoint di recovery. CMP-095 resta `blocked` e TV-060 aperto.

Incremento [GS-VER-144](evidenze/GS-VER-144-pubblicazione-oggetti-package.md): TV-060,
RF-043, RQ-044, RQ-057 e CMP-095. Pubblicazione di oggetti immutabili tramite directory
aperte e rinomina esclusiva; regressioni su cinque tipi di oggetto, collisioni e directory
sostituite. CI integrata con staging verde su `4bd5dde`; da ripetere dopo
il riallineamento documentale a `f348553`.
Manifest replacement, cleanup, SQLite, ACL e file provider non attestati;
CMP-095 resta `blocked`.

Incremento [GS-VER-143](evidenze/GS-VER-143-ingresso-queryast.md): TV-053 e TV-060,
RF-080, RQ-042, RQ-044, RQ-046, CMP-081. Ingresso QueryAST v1 bounded in Core,
Kit e CLI; parità e input avversari eseguiti nel gate Xcode 27 di PR #18.
Fixture profonda generata direttamente in JSON per evitare il crash dell'encoder
prima della verifica bounded.
CMP-081 `verified` per il perimetro G3;
nessuna estensione della garanzia a indice, streaming o audit su dispositivo.

Incremento [GS-VER-142](evidenze/GS-VER-142-letture-directory-package.md): TV-060, RF-043,
RQ-044 e RQ-057, CMP-095. Letture descriptor-relative con regressioni sui link intermedi e
sostituzioni controllate delle directory. Statici, lint e compilazione Apple superati; verifica
dinamica del nuovo incremento pendente su macOS 27. Scritture, SQLite, ACL e file provider
non attestati; CMP-095 resta `blocked`.

Incremento [GS-VER-141](evidenze/GS-VER-141-prima-ci-remota-verde.md): prima CI remota
verde su runner Xcode 27, GS-WVR-001…004 in rientro tardivo (chiusura dopo App Store preflight verde). I test aggiunti da
GS-VER-140 sono stati eseguiti dal runner; CMP-095 resta `blocked` finché la review
non li promuove.

Incremento [GS-VER-140](evidenze/GS-VER-140-accessi-file-package.md): TV-060, RF-043,
RQ-044 e RQ-057, CMP-095. Controlli statici superati; test degli accessi ai file e dei
permessi aggiunti ma non ancora eseguiti. Verifica nativa bloccata dal runtime macOS 26.5.2;
nessuna promozione a requisito verificato.

| ID | Metodo | Evidenza attesa |
| --- | --- | --- |
| TV-001 | Test di sistema | Creazione, chiusura e riapertura di un progetto senza perdita di stato |
| TV-002 | Test di importazione | Importazione dei formati approvati con contenuto e metadati attesi |
| TV-003 | Test di round-trip delle posizioni | Dall'occorrenza indicizzata alla porzione corretta della fonte |
| TV-004 | Test di lineage | Ogni risultato espone corpus, trasformazioni, versioni e parametri |
| TV-005 | Test di invalidazione | Una modifica invalida soltanto gli artefatti dipendenti |
| TV-006 | Test PDF/OCR | Distinzione di provenienza e navigazione a pagina/posizione |
| TV-007 | Test funzionale query | Frequenze, ricerca, filtri e concordanze su corpus noto |
| TV-008 | Test numerico | Risultati confrontati con dataset o implementazione di riferimento |
| TV-009 | Benchmark | Throughput, latenza e I/O sui corpus di riferimento |
| TV-010 | Profiling memoria | Memoria entro la soglia approvata su corpus maggiore della memoria assegnata |
| TV-011 | Test headless | Stesso caso d'uso eseguito senza dipendenza dalla GUI |
| TV-012 | Test negativo e robustezza | Input corrotti, errori strutturati e cancellazione controllata |
| TV-013 | Build/test di piattaforma | Build ed esecuzione dei flussi `Must` sulla matrice macOS, iPadOS e hardware approvata |
| TV-014 | Verifica linguistica italiana | Catalogo e regione `it`, default analitico `it`, locale `it_IT` e fixture italiane entro le soglie approvate |
| TV-015 | Verifica internazionalizzazione UI | Chiavi semantiche, cataloghi `it`/`en`, risorse condivise e build di entrambe le app senza modifiche al motore |
| TV-016 | Verifica privacy e capability | Privacy manifest, App Sandbox, Hardened Runtime, entitlement minimi e assenza di capability non autorizzate |
| TV-017 | Audit accessibilità | Accessibility Inspector, VoiceOver, tastiera, Dynamic Type, contrasto, movimento ridotto e testo localizzato sui flussi `Must` |
| TV-018 | Diagnostica e prestazioni UI | Main Thread Checker, Thread Performance Checker, sanitizer applicabili e Instruments sui flussi critici |
| TV-019 | Benchmark e conformità degli acceleratori | Confronto Swift/CPU, Accelerate, Core ML e Metal applicabili per correttezza, tempo, memoria, energia, termica e cancellazione |
| TV-020 | Disponibilità e provenienza dell'intelligenza locale | Prove con modello disponibile/indisponibile, limiti di contesto, fallback, output probabilistico e metadati persistiti |
| TV-021 | Integrazione con il sistema | Test di App Intents, App Entities, Spotlight, Core Transferable, deep link e BackgroundTasks sui target applicabili |
| TV-022 | Packaging App Store | Identità condivisa, version/build, icone, privacy manifest, sandbox, export compliance, analisi e archivi coerenti |
| TV-023 | Audit dichiarazioni | Comportamento, SDK, dati, Required Reason API, privacy manifest, label e policy confrontati sulla stessa build |
| TV-024 | Validazione di prodotto | Flussi `Must`, accessibilità, dispositivi, prestazioni, TestFlight e modello di accesso soddisfano i criteri approvati |
| TV-025 | Validazione di submission | Record, firma, metadati, supporto, App Review e richiesta `unlisted` accettati nei sistemi Apple |
| TV-026 | Review di conformità scientifica | Ogni metodo pubblico soddisfa il contratto minimo GS-MET-001 e possiede un oracolo indipendente |
| TV-027 | Test di descriptor e DAG | Round-trip, identità semantica, lineage, cicli, invalidazione transitiva e riuso selettivo |
| TV-028 | Test di riproducibilità | D0/D1/P1 ripetuti tra processi, scheduling e backend entro tolleranze e invarianti |
| TV-029 | Reference test testuale-statistico | Conteggi, diversità, distribuzioni, weighting, associazioni e dispersione su fixture note |
| TV-030 | Test matrici massive | Equivalenza in-memory/streaming/sparsa, spill su disco e lineage delle celle |
| TV-031 | Test inferenziale | Keyness, contingenza, test, intervalli, effect size e correzioni multiple contro riferimenti |
| TV-032 | Test multivariato | CA, similarità, clustering, SVD/PCA/LSA/NMF e grafi contro invarianti e riferimenti |
| TV-033 | Valutazione linguistica | Corpus gold per lingua/servizio con precision, recall, F1, accuracy, offset e deriva |
| TV-034 | Test di content analysis | Versionamento codebook, lineage delle codifiche, Cohen's kappa e Krippendorff's alpha |
| TV-035 | Test di visualizzazione e navigazione | Mapping dati-segni, accessibilità e round-trip bidirezionale tra vista e fonte |
| TV-036 | Test di sintesi e topic | Budget, tie-break, source lineage, seed e distinzione estrattivo/generativo |
| TV-037 | Test del dominio dell'indagine | Cardinalità Project/Corpus/Investigation, round-trip, revisioni e integrità dei riferimenti |
| TV-038 | Test della tassonomia delle intenzioni | ID, versioni, slot, famiglie candidate e indipendenza dalle localizzazioni |
| TV-039 | Studio del primo percorso | Creazione, importazione e domanda iniziale senza configurazione algoritmica |
| TV-040 | Test del profilo della raccolta | Accuratezza, provenienza, aggiornamento progressivo, problemi e impatto sul piano |
| TV-041 | Decision table del planner | Applicabilità, esclusioni, costo, fallback, ordine e determinismo del piano |
| TV-042 | Test di navigazione ed esplorazione | Oggetti, ambito, confronto, ricerca, ritorno e spiegazione del piano |
| TV-043 | Test della pipeline epistemica | Evidence/Finding/Caveat, rule set, soppressione, propagazione e confine generativo |
| TV-044 | Test del lineage interattivo | Numero/segno alla fonte con classe exact/contributive/derivational e input equivalenti |
| TV-045 | Studio di comprensione | Sintesi, solidità, caveat, associazione/causalità e approfondimenti su utenti rappresentativi |
| TV-046 | Test dell'interpretazione naturale | Domanda originale, struttura canonica, ambiguità, conferma e piano equivalente |
| TV-047 | Test di storia e relazione | Diramazioni, riapertura, selezione editoriale, attribuzione, export e contenuto generativo ostile |
| TV-048 | Test adattivo e accessibile cross-platform | Flussi semantici su macOS/iPadOS, finestre, dimensioni, tastiera, touch e VoiceOver |
| TV-049 | Verifica della baseline Swift | Xcode 27, compilatore Swift 6.4+, serie 6, language mode 6, tools 6.4, strict concurrency, manifest, `.swift-format`, dialetto e build coerenti |
| TV-050 | Test del modello di dominio | Identità tipizzate, cardinalità, aggregate, revisioni, invarianti e lifecycle |
| TV-051 | Test package e lineage | `.glifi` round-trip, commit/recovery, digest, SourceRevision, SpanMap e migrazione N/N-1 |
| TV-052 | Validazione linguistica italiana | Golden corpus `it-token-v1`, offset esatti, lemma/POS/NER e rapporto di deriva |
| TV-053 | Test QueryAST | Grammatica, precedenza, tipi, Unicode, round-trip, ordine, fuzz e limiti regex |
| TV-054 | Test del sistema analitico | Identità nodo, DAG, deduplica, invalidazione, checkpoint e planner deterministico |
| TV-055 | Test interpretazione e ranking | Decision table, evidence conflict, caveat propagation, non-ridondanza e explanation contract |
| TV-056 | Test runtime concorrente | Task ownership, backpressure, cancellation, progress, actor isolation e stati terminali |
| TV-057 | Benchmark del modello di risorse | Classi S/M/L/XL applicabili con memoria, I/O, energia, termica e rifiuto sicuro |
| TV-058 | Test IA, interazione e visualizzazione | Route, restoration, multiwindow, input equivalenti, VisualizationSpec, lineage e accessibilità |
| TV-059 | Validazione ed export | ValidationManifest V0–V4 per ogni Must ed export PDF/Markdown/CSV/JSON con provenance |
| TV-060 | Test ostile, privacy e recovery | Fuzz, path traversal, regex DoS, corruzione, kill injection, rete/telemetria assenti e diagnostica redatta |
| TV-061 | Audit di completezza prodotto 0.1 | Tutto il percorso Must e i gate G1–G5, nessuna capacità post-MVP esposta come stabile |
| TV-062 | Audit di telemetria e raccolta | Nessun SDK, endpoint, identificatore, subscriber MetricKit o dichiarazione difforme nella build 0.1 |
| TV-063 | Test di logging privacy-safe | Solo facciata e categorie approvate; canary di contenuto, query e path assenti da Console e archivio |
| TV-064 | Test dei signpost | Nomi allowlist, ID effimeri, coppie bilanciate e risultato/errore invariati |
| TV-065 | Test della policy di sostenibilità | Matrice completa intento × Low Power Mode × termica × memoria × attività con profilo atteso |
| TV-066 | Profiling idle e App Nap | Nessun polling, timer, task o assertion residui entro 60 secondi; App Nap eleggibile |
| TV-067 | Audit QoS e attività | Priorità coerenti con intento, token owned e conclusi, idle system sleep consentito |
| TV-068 | Baseline operativa macOS | Instruments e Organizer per energia, CPU, memoria, I/O, launch e hang con regressioni governate |
| TV-069 | Audit export diagnostico | Funzione assente in 0.1; una futura versione prova gesto esplicito, preview, limiti, redazione e cleanup |
| TV-070 | Threat review e prove di sicurezza | Asset/TB/THR GS-SEC allineati; corpus avversario, fuzz, limiti, entitlement e rischio residuo riesaminati |
| TV-071 | Contract test delle failure | Tutte le categorie preservano retry, retained state, terminale unico e messaggi localizzabili non sensibili |
| TV-072 | Kill-injection e crash recovery | Import, indice, DAG, autosave, migrazione ed export interrotti a ogni passo espongono solo generazioni verificate |
| TV-073 | Contract test GlifiKit/GlifiCLI | API surface, Sendable/isolation, progress, cancellazione, exit status, stream JSON e parità fra interfacce |
| TV-074 | Test ExportManifest v1 | Schema canonico, digest, descriptor, backend, provenance, file e assenza di path/fonti non selezionate |
| TV-075 | Audit della matrice di conformità | ID, requisiti, path e promozioni di stato validati automaticamente; campione revisionato manualmente |
| TV-076 | Audit Definition of Ready | Ogni feature in coding possiede outcome, requisiti, dominio/API, failure, UX, verifica, sicurezza e prestazioni applicabili |

## Lacune note

- La baseline 0.1 assegna il profilo Must/Should/fuori perimetro; manca la sua
  approvazione formale al gate G1.
- Esistono incrementi funzionali TXT/Markdown, package, query/KWIC e profilo corpus
  bounded; il percorso Must completo è ancora incompleto.
- TV-009, TV-010 e TV-019 richiedono dataset, soglie e hardware di riferimento.
- TV-020 e TV-021 richiedono funzioni di prodotto e contratti persistenti ancora da implementare.
- TV-026–TV-036 restano parziali: GS-VER-022 prova una slice di TV-029/TV-030 con
  seed indipendente, GS-VER-146 e GS-VER-149 due slice di TV-036 (due famiglie estrattive,
  `SentenceTFIDFMean-v1` e `CentroidCosine-v1`), ma corpus gold, review, streaming e le
  altre famiglie mancano.
- TV-037–TV-048 richiedono prototipi, utenti rappresentativi, soglie UX, dispositivi
  e tecnologie assistive; la revisione GS-UX valida soltanto contratti e coerenza.
- TV-050–TV-061 richiedono implementazione, fixture, prototipi, benchmark,
  dispositivi e approvazioni; GS-VER-015 valida soltanto struttura e integrazione.
- Il runner `xcode-27` non dispone di Rscript né veraPDF: oracoli numerici e PDF/A
  sono verificati solo dal gate locale (GS-VER-141).
- TV-063, TV-066–TV-069 richiedono flussi reali, corpus canary, build di rilascio e
  hardware; la baseline corrente copre soltanto policy, audit statico e test unitari.
- TV-070–TV-074 e TV-076 restano verifiche parziali: le evidenze correnti provano
  query, analisi, esecuzione ed export PDF/Markdown/CSV/JSON bounded, ma non
  sostituiscono fuzz, recovery completa, progresso intra-nodo o prove kill reali.
- La matrice di conformità è inizialmente campionata sulle clausole ad alto rischio;
  ogni feature deve aggiungere le proprie righe al gate Definition of Ready.
- TV-023–TV-025 richiedono una build funzionalmente completa, identità Apple, URL pubblici e attività nei sistemi Apple.
- La matrice deve essere aggiornata insieme a ogni modifica dei requisiti o dell'architettura.

## Operatori analitici nativi delle famiglie KH Coder

| Verifica | Requisiti | Codice e prova | Evidenza |
| --- | --- | --- | --- |
| TV-087 | RF-087; RF-033; RF-037; RF-038; RF-043; RQ-025; RQ-048; RQ-058; RQ-063 | GlifiExploratoryAnalysis, GlifiProbabilisticTextAnalysis, GlifiCodingRules, GlifiTextMatrixOperators, GlifiStudioTextAnalytics; completamento comunità/layout/Prim/Simpson, MDS/SOM, selezione K e pipeline italiana; facciate dedicate e test mirati; test KHOperator e oracolo R; benchmark Release | [GS-VER-160](evidenze/GS-VER-160-operatori-analitici-nativi.md), GS-MET-001-23, ADR-0032, GS-DOR-160; baseline storica conservata; ampliamento ADR-0035 e [GS-VER-233](evidenze/GS-VER-233-completamento-kh-coder.md), nuovi identificatori candidate e gate locale del completamento superato; riverifica delle degenerazioni, dei budget e dei tie in [GS-VER-234](evidenze/GS-VER-234-riverifica-correttezza-completezza.md), con gate locale superato nel perimetro dichiarato |

| [GS-VER-161](evidenze/GS-VER-161-revisione-scientifica-operatori.md) | RF-087; TV-087; ADR-0031 | Correzioni Stress-1/LDA/codifica, oracoli R/Python e sette ValidationManifest per nove varianti; review tecnica automatica, V6 esterno aperto |

| TV-088 | RF-087; RQ-058; RQ-060; RQ-063 | Request analitica tipizzata e dispatcher GlifiKit, CLI text-analysis, fixture condivise e test di input ostili; nove operazioni avanzate piatte più ordinal/simpson, 30 fixture presenti nello schema/versione 1 | [GS-VER-162](evidenze/GS-VER-162-parita-operatori-kit-cli.md), GS-API-002, GS-DOR-162; parità e gate storico a 15 fixture verificati localmente; nuovo ambito GS-DOR-233 e [GS-VER-233](evidenze/GS-VER-233-completamento-kh-coder.md) verificati nel perimetro dichiarato; 30 fixture/95 controlli CLI della riverifica e gate locale superato in [GS-VER-234](evidenze/GS-VER-234-riverifica-correttezza-completezza.md) |

La riverifica GS-VER-234 collega anche RF-009/RF-078 (intervalli e composizione),
RF-034 (overflow delle collocazioni), RF-037 (HAC) e RF-087 con RQ-025/RQ-048/
RQ-058/RQ-060/RQ-063 (contratti numerici, risorse e trasporto). Le regressioni
`GlifiKHReauditContractTests`, `GlifiSpanMapReauditTests` e
`GlifiCollocationAnalysisTests` coprono intervalli, byte sorgenti e overflow;
`GlifiExploratoryReauditTests`, `GlifiLDAModelSelectionTests`,
`GlifiNaiveBayesReauditTests`, `GlifiCodingRuleReauditTests`,
`GlifiGraphCompletionTests` e `GlifiGraphBinary64SumTests` coprono degenerazioni,
lavoro cumulativo, grammatica e tie; `GlifiTextAnalysisReauditTests` copre il
trasporto Unicode. I collegamenti riguardano TV-003/TV-008/TV-009/TV-032/TV-051/
TV-060/TV-087/TV-088 e le clausole CMP-031/051/066/080/160/162/202 esistenti,
senza promuoverne gli stati. Il gate locale della riverifica è superato:
660 test Core/Kit, 99 test app macOS e 95 controlli CLI su 30 fixture.
I limiti di completezza KH così registrati riguardano la revisione della
riverifica; i nuovi profili pubblici e il loro gate sono distinti in GS-VER-300.
Non si attestano promozione scientifica, audit GUI, V6 esterno, qualità NLP
rappresentativa o prove su dispositivo.

## Lotto complementare macOS GS-PLAN-180

| Evidenza | Requisiti e verifiche | Esito e limite |
| --- | --- | --- |
| [GS-VER-180](evidenze/GS-VER-180-feedback-statico-failure.md) | RQ-058, RQ-063, RF-073; TV-071; CMP-180 | Loop statico con tassonomia e messaggi; due regressioni sintetiche intercettate rispetto al loop precedente. Verifica UI e G4 separate |
| [GS-VER-181](evidenze/GS-VER-181-profondita-query-testuale.md) | RQ-042, RQ-063; TV-053, TV-060; CMP-181 | Profondità AST verificata anche per AND/OR e catene NEAR/BEFORE: 20 test Core, parità Kit e fuzz query; nessuna estensione a indice o streaming |

## Riconciliazione degli stati documentali

[GS-VER-184](evidenze/GS-VER-184-riconciliazione-documentale.md) collega la roadmap
alle evidenze storiche e chiarisce il contratto di prosecuzione GS-DOR-168. Gli
stati di RQ-012/RQ-020/RQ-038, RF-022/RF-043 e la tabella di adozione distinguono
capacità implementate, verifiche riferite a revisioni precise e audit ancora
aperti. Nessun gate o capacità candidata viene promosso da questa revisione.

## Runtime e integrità del manifest candidato

| Evidenza | Requisiti e verifiche | Esito e limite |
| --- | --- | --- |
| [GS-VER-182](evidenze/GS-VER-182-runtime-eventi-macos.md) | RQ-052–RQ-054, RQ-063; TV-065–TV-067; CMP-182 | Snapshot atomici, admission e callback owned; dieci test Core/Kit e tre test monitor nel workspace. Energia, Instruments e G4 restano aperti |
| [GS-VER-183](evidenze/GS-VER-183-manifest-candidato.md) | RQ-043, RQ-044, RQ-063; TV-051, TV-060, TV-072; CMP-183 | Quattro commit condividono verifica bounded descriptor-relative del candidato atteso; 32 casi e mutante diagnostico. Replacement, cleanup, SQLite e CMP-095 restano distinti |

## Ottimizzazione misurata delle letture e della query

| Evidenza | Requisiti e verifiche | Perimetro |
| --- | --- | --- |
| [GS-VER-200](evidenze/GS-VER-200-letture-verificate-passata-unica.md) | RQ-009, RQ-043, RQ-044, RQ-063; TV-009, TV-051, TV-060; CMP-200 | Payload restituiti verificati nella stessa passata, guardie preservate; nove scenari Release da 1/8/32 MiB, 36 casi funzionali e cancellazione |
| [GS-VER-201](evidenze/GS-VER-201-normalizzazione-query.md) | RF-080, RQ-009, RQ-042, RQ-063; TV-009, TV-053, TV-060; CMP-201 | Termine confrontabile immutabile fuori dalla scansione; risultati completi Unicode/KWIC/digest, troncatura, cancellazione e fuzz invariati |

Il confronto usa copia immutabile con soli due file produttivi differenti,
fixture e harness identici, warm-up e sette campioni. Le latenze misurano le
API dichiarate con cache OS calda; non sono prestazioni complessive UI, energia
o soglie G4 approvate.

## Costi di scala della pipeline: coordinate, token speciali e CSV

| Evidenza | Requisiti e verifiche | Perimetro |
| --- | --- | --- |
| [GS-VER-202](evidenze/GS-VER-202-spanmap-indicizzata.md) | RF-009, RF-017, RQ-009, RQ-063; TV-003, TV-009, TV-051; CMP-202 | Ricerca e composizione dei segmenti sovrapposti, fallback legacy e sette campi Codable invariati; riferimento completo e costo di costruzione misurato |
| [GS-VER-203](evidenze/GS-VER-203-token-speciali.md) | RF-079, RF-009, RQ-009, RQ-011, RQ-063; TV-003, TV-009, TV-052; CMP-203 | Confini dei suffissi riusati nel run, limiti email/URL esistenti, output e frasi identici al riferimento precedente; punteggiatura scalabile e controlli Unicode |
| [GS-VER-204](evidenze/GS-VER-204-indice-export-csv.md) | RQ-009, RQ-040, RQ-044, RQ-063; TV-009, TV-047, TV-060; CMP-204 | Indice locale EvidenceID verso FindingID; byte CSV, metadati, ordine, quoting e protezione formule invariati |

Il confronto Release isola tre file produttivi su 271 file congelati. Dieci
scenari, un warmup e sette campioni grezzi, confronto integrale fuori timer;
nessuna promozione di soglie, famiglia linguistica o prestazioni dell'app.

## Pianificazione, proiezioni e identità di dominio

| Evidenza | Requisiti e verifiche | Perimetro |
| --- | --- | --- |
| [GS-VER-205](evidenze/GS-VER-205-coda-dag.md) | RQ-009, RQ-023, RQ-024, RQ-063; TV-009, TV-027, TV-054; CMP-205 | Kahn con heap minimo, identico spareggio e ordine; richieste, invalidazione, riuso e failure invariati; fase strutture distinta da digest |
| [GS-VER-206](evidenze/GS-VER-206-proiezione-ca.md) | RF-033, RQ-009, RQ-028, RQ-063; TV-009, TV-032; CMP-206 | Proiezione CA con appartenenza Set locale; DTO intero e JSON identici, costi di memoria e caso piccolo espliciti |
| [GS-VER-207](evidenze/GS-VER-207-codifica-digest.md) | RQ-009, RQ-010, RQ-023, RQ-063; TV-009, TV-027, TV-054; CMP-207 | Validazione ASCII e codifica SHA-256 senza formatter; byte, errori, namespace Unicode e descrittori v1/v2 invariati |
| [GS-VER-208](evidenze/GS-VER-208-supporto-benchmark-test.md) | RQ-009, RQ-063; TV-009; CMP-208 | Protocollo di misura condiviso dai soli test Core/Kit, senza product membership; corpo preesistente invariato |

Sedici workload Release e undici riscontri intermedi isolano gli effetti delle
strutture dal digest usato anche dal DAG. Campioni, inventari e risultati
completi sono conservati; nessuna nuova soglia o promessa di prestazione UI.

## Integrazioni native Apple coordinate

GS-DOR-260, ADR-0040 e GS-APL-016 distinguono adozioni effettive e tecnologie
condizionali. [GS-VER-260](evidenze/GS-VER-260-integrazioni-native-apple.md) registra
CMP-261 (fonti bounded, RF-002/003 e RQ-002/007/011/013), CMP-262 (attività finita,
RQ-053/054) e CMP-264 (comandi nativi,
RQ-058). Non sono promossi nuovi backend scientifici o audit GUI non eseguiti.

Il sort vDSP valutato per RQ-063 è scartato; la prova bitwise e prestazionale
rimane in GS-VER-260 senza modificare il backend numerico di produzione.

## Copertura delle capacità analitiche nell'app macOS

[ADR-0041](adr/0041-copertura-funzionale-core-nelle-app.md),
[GS-DOR-223](pianificazione/dor-copertura-core-app.md) e
[GS-VER-223](evidenze/GS-VER-223-copertura-core-app.md) collegano le famiglie
RF-026/028/033/037/040/041/044/045/046/087 ai laboratori corpus, statistico,
temporale/linguistico e matrici/grafi. CMP-223 rimane implemented: il catalogo
è un accesso alle capacità del core, non una promozione dei manifest scientifici
o una chiusura degli audit assistivi. Le revisioni complete e i mapping qualitativi
riusano RF-043 e la storia append-only già definita.
La composizione con il core aggiornato supera `make verify`, inclusi i nuovi
binding linguistici/grafici e i 345 passaggi nativi; GS-VER-223 identifica
snapshot verificato, supplemento di soli metadati e audit manuali aperti.


## Accessibilità dei grafici e comandi nativi

| Requisito | Implementazione | Verifica |
| --- | --- | --- |
| RF-084, RQ-037, RQ-038 | Grafico audio fattoriale, quantità specifica per metodo e selezione delle fusioni dalla tabella | [GS-VER-270](evidenze/GS-VER-270-grafici-comandi-neural-engine.md), CMP-270 |
| GS-APL-002, GS-STD-001-29 EA-U-02 | Menu della scena attiva su macOS e iPadOS | GS-VER-270, audit di tastiera su dispositivo aperto |
| ADR-0008, GS-APL-009/011 | Indicazioni per carico e prova Vision delle capacità OCR | GS-VER-270, misure di inferenza su dispositivi fisici aperte |

## Barriera di reset dei laboratori macOS

[GS-DOR-273](pianificazione/dor-barriera-reset-laboratori-macos.md) è Ready per
RQ-011/013/047/058/060/063, in attuazione del contratto di GS-DOR-223 e ADR-0041.
[GS-VER-273](evidenze/GS-VER-273-barriera-reset-laboratori-macos.md) distingue il
RED/fix Advanced legacy e le regressioni preesistenti dal checkpoint allineato
ea48ba88/base137, che preserva il guard peer executionRevision più forte.
CMP-233 è verified per automatici su tale checkpoint: 592 test Core/Kit,
104 definizioni/327 esecuzioni native, gate e packaging macOS superati.
L'originale legacy preserva la GUI diversa; non è dichiarata l'equivalenza
dell'intero checkout corrente. La barriera non annulla Artifact già committati.
Il reset usa GS-DOR-273 e GS-VER-273, allineati al registro remoto;
le precedenti denominazioni locali 233 e 235 restano provenienza storica.
Directory e log storici non sono rinominati. G4/G5 e iPadOS separati.

## Presentazione corpus coerente su macOS

[GS-DOR-274](pianificazione/dor-presentazione-corpus-coerente-macos.md) è Ready
per RF-046 e RQ-013/047/058/060/063. Righe, indici, conteggio, pagina e asse
appartengono alla presentazione corrente; filtro e proiezione separati
conservano l'ultimo intento. [GS-VER-274](evidenze/GS-VER-274-presentazione-corpus-coerente-macos.md)
registra il primo errore di fixture, il RED pertinente corretto e i GREEN
legacy/allineato distinti. CMP-234 è verified nel solo perimetro automatico del
checkpoint ea48ba88/base137, con gate e packaging macOS superati. Nessun
risultato numerico Core/Kit, payload o stato scientifico viene promosso dal
lotto; il checkout originale con GUI diversa non è certificato nel suo intero.

## Struttura e coesione dei confini applicativi

| Clausola | Attuazione | Verifica |
| --- | --- | --- |
| CMP-280; RQ-005/011/063 | Bootstrap, contratti valore e actor Kit separati; policy equivalenti condivise, mapping specializzati e ownership preservati | GS-DOR-280; [GS-VER-280](evidenze/GS-VER-280-struttura-e-coesione-del-codice.md); confronto API e suite di sessione/runtime |
| CMP-281; RQ-005/010/023/063 | Factory private di staging e digest/manifest; ordine I/O, checkpoint e confini delle quattro famiglie invariati | Suite package/qualitative, fault injection e recovery; gate process-kill |
| CMP-282; RQ-005/011/063 | Owner privato della sessione CLI su ogni uscita, collector condiviso e presentazione dopo chiusura | Confronto completo di byte/exit in 98 casi, CLI contrattuale e gate completo |

Nessun modulo, backend, formato o stato scientifico cambia. Gli indicatori di
coesione e duplicazione non costituiscono una promessa di prestazioni.

### Priorità operativa macOS

CMP-283, RQ-005/RQ-063: richiesta esplicita ribadita dall’iniziatore; Make e CI
predefiniti sul profilo macOS, ingressi `*-all` per entrambe le piattaforme solo
su richiesta. AGENTS e GS-DEV-002 conservano la priorità; il checker del loop
verifica i comandi canonici con prove negative. Nessun controllo condiviso o
macOS viene rimosso, né è attestata verifica iPadOS dal profilo predefinito.

## Chiusura dei profili KH pubblici (GS-DOR-300)

RF-087, RQ-025, RQ-058, RQ-060 e RQ-063 collegano le preparazioni di matrice,
le varianti ordinali e SOM, il ranking LR/FLR, le misure globali di collocazione
e la continuazione/valutazione NB a Core, GlifiKit e allo stesso trasporto CLI.
Le regressioni GlifiKHMatrixPreparationTests, GlifiKHExploratoryProfilesTests,
GlifiKHCollocationScoresTests, GlifiTermExtractionTests,
GlifiIncrementalNaiveBayesTests e GlifiNaiveBayesVocabularyBudgetTests verificano
formule, casi discriminanti, budget e cancellazione.
GlifiKHDocumentScoresTests, GlifiKHLegacyClusteringTests e
GlifiKHChiSquareTests coprono i punteggi dei documenti, Ward.D2 e χ²/Yates.
GlifiKHAnalysisTransportTests e le 63 fixture condivise verificano i parametri
e risultati del trasporto; i nuovi profili restano candidate.

[GS-VER-300](evidenze/GS-VER-300-completezza-funzionale-kh.md) registra gli esiti
e il gate macOS della versione unita superato: 771 test Core/Kit in
Debug/Release e nei sanitizzatori, 113 test nativi e 189 controlli sulle 63 fixture CLI. ADR-0043 governa l’estensione; le clausole
CMP-160 e CMP-162 conservano i propri stati, senza promozioni V6 o GUI.

## Robustezza trasversale della baseline (GS-DOR-302)

| Requisiti | Correzione e verifica | Evidenza |
| --- | --- | --- |
| RF-015, RF-016, RF-018, RQ-060 | Overflow KWIC/slop, completezza degli operandi, ordine canonico e budget della singola valutazione Core; enumerazione indipendente e misure Release | GS-VER-302; CMP-302 |
| RQ-058, RQ-063 | Ammissione delle richieste CLI su descrittore, categorie/retry e parità; regressioni di processo e gate compilato | GS-VER-302; CMP-275; CMP-302 |
| RF-001, RQ-063 | Cancellazione, attesa e chiusura della sessione macOS; regressioni lifecycle e Thread Sanitizer | GS-VER-302; CMP-302 |
| RQ-063 | Lock e proprietà delle cache, conservazione di directory sconosciute o attività interrotte; regressioni isolate degli strumenti | GS-VER-302; CMP-302 |

Questa revisione verifica le correzioni esercitate; non promuove criteri
assistivi, scientifici, energetici o di rilascio ancora aperti.

## Importazione PDF ed EPUB (GS-DOR-310)

RF-004/005/006 e RF-088 collegano originale, testo acquisito e locatori nei
percorsi Core/Kit/CLI e nel selettore nativo. ADR-0044 governa snapshot atomico
e riapertura senza riestrazione. GS-VER-310 registra fixture sintetiche, prove
ostili, limiti e gate locali superati. CMP-310 resta implemented: la verifica
funzionale sintetica non chiude corpus reali, qualifica G4/G5 o prove UX manuali.

## Scenari di analisi verificabili

[GS-DOR-303](pianificazione/dor-scenari-di-analisi.md),
[GS-TST-001](pianificazione/scenari-di-analisi.md) e
[GS-VER-303](evidenze/GS-VER-303-scenari-di-analisi.md) attuano
GS-STD-001-16 § 16.4: 172 varianti operative inventariate dopo l’estensione
PDF/EPUB GS-VER-310, scenari di progetto,
riapertura e revisioni, 11 intenti del planner, barriere dei modelli e casi
scientifici indipendenti. CMP-303 riguarda questa verifica software, senza
promozione di manifest scientifici o audit manuali. Le estensioni KH prive di
adattatore GUI restano dichiarate headless.

## Disponibilità OCR e profilo effettivo

GS-DOR-311, ADR-0045 e GS-VER-311 collegano RF-004/005/006 alla tassonomia
corretta degli errori Vision, alla selezione bounded del profilo e alla
conservazione degli snapshot V1/V2. I test OCR restano rigorosi; CMP-311 non
qualifica accuratezza reale, energia o G4/G5.

## Operatori tipizzati e failure coese (GS-DOR-286)

CMP-286 collega RQ-007/011/060/063 all’AST privato degli operatori, conservando
grammatica, evidenze, budget e cancellazione. CMP-287 collega RQ-007/058/060/063
alla policy di failure condivisa dalle due facciate della famiglia testuale.
[GS-VER-286](evidenze/GS-VER-286-operatori-tipizzati-e-failure-coese.md) registra
compatibilità e verifiche macOS, senza promozioni della maturità scientifica.

CMP-288 collega RQ-007/011/060/063 ai checkpoint interni deterministici
all’ingresso di iterazioni MDS ed epoche SOM. La prova neutra conserva il
risultato pubblico; l’auto-cancellazione al checkpoint 1 richiede un passo
completato e `CancellationError`, senza dipendenza da attese temporali.
GS-VER-286 distingue i mirati superati dal gate corrente della composizione,
ancora aperto: la diagnosi OCR resta nel lotto documentale proprietario.

## Licenze, fonti e correttezza dei risultati

| Requisiti | Implementazione e verifica | Evidenza |
| --- | --- | --- |
| RQ-062, RQ-063 | Fonti algoritmiche, avvisi, attribuzione della trascrizione e annotazioni separate; inventario con digest di revisione | CMP-318; GS-VER-318 |
| RQ-008, RQ-011, RQ-027, RQ-062, RQ-063 | Nuclei numerici originali, log-gamma reentrant, code estreme e non finitezza; revisioni selettive per evitare riuso di risultati precedenti | CMP-319; GS-VER-319 |
| RQ-011, RQ-058, RQ-060, RQ-061, RQ-062, RQ-063 | Cancellazione fino al commit dell’export delle viste, conservazione di dati e file utente, stesso trasporto CLI | CMP-320; GS-VER-320 |
| RQ-062, RQ-063 | Gate dell’inventario e dei metadati gold, risorse legali e identità dei testi nel bundle macOS | CMP-321; GS-VER-321 |
| RQ-027, RQ-062, RQ-063 | Esempio LR/FLR derivato dalla pubblicazione sostituito da dati originali, Decimal indipendente e regressioni dei discriminanti | CMP-323; GS-VER-323 |

La revisione distingue conformità strutturale verificabile, provenienza
ricostruita e diritti non dimostrabili automaticamente. Non promuove
implicitamente manifest scientifici, diritti storici o G4/G5.

## Ottimizzazione statistica misurata

RQ-008/009/027/060/062/063 collegano CMP-324 al riuso del quantile nella
keyness e all’harness Release, CMP-325 all’inversione normale protetta e
CMP-326 alla valutazione del candidato beta/gamma poi scartato.
GS-VER-324 confronta fasi isolate e binari alternati, GS-VER-325 documenta
D1 e consumatori, GS-VER-326 conserva risultati negativi e ripristino.
La nuova griglia verifica bit dei riferimenti R, casi limite, failure e
propagazione degli intervalli; non promuove soglie prestazionali o G4/G5.

## Specifiche comportamentali BDD

RQ-027/058/060/062/063 collegano CMP-332 a
[GS-STD-001-16 § 16.5](standard/16-strategia-di-verifica-e-test.md),
[ADR-0046](adr/0046-bdd-cucumber-swift.md) e
[GS-DOR-332](pianificazione/dor-bdd-cucumber-swift.md).
[GS-BDD-001](testing/01-bdd-cucumber-swift.md) descrive feature italiane,
step Swift, fixture isolate, oracoli osservabili e integrazione nel gate macOS.
La dipendenza di sviluppo è separata dai target di produzione e inventariata
con revisioni e licenze. Gli esiti del lotto sono registrati in
[GS-VER-332](evidenze/GS-VER-332-bdd-cucumber-swift.md);
l'integrazione non sostituisce oracoli scientifici, parità, audit assistivi o
verifica iPadOS, né promuove G4/G5.

Il successivo riesame RQ-062/063 in
[GS-VER-333](evidenze/GS-VER-333-licenze-bdd.md) completa gli avvisi dei
materiali Cucumber/Gherkin e Cucumber Expressions incorporati, oltre ai due
pin SwiftPM. [GS-LIC-001 § 8](licenza.md) e ADR-0046 versione 1.1.0
distinguono le revisioni risolte delle dipendenze dagli snapshot di revisione
delle licenze indirette, che non attestano l'origine storica esatta degli
adattamenti. Avvisi sorgente, risorsa byte-identica del test bundle e relativo
test Swift sono verifiche separate dai 116 esempi comportamentali.
La copertura automatica dei pin richiede una voce revisionata e fonte
immutabile per ogni dipendenza remota; la review dei materiali senza pin
rimane necessaria. GS-VER-332 conserva gli esiti storici; la verifica del nuovo
lotto resta esplicitata in GS-VER-333 senza certificazioni legali universali.

## Affidabilità verificabile dei test e dell'inferenza

RQ-011/027/058/060/062/063 collegano CMP-341 a
[GS-DOR-341](pianificazione/dor-ingegneria-verificabile.md),
[GS-BDD-001](testing/01-bdd-cucumber-swift.md) e
[GS-MET-001-21](metodi-analitici/21-fondazione-statistica.md).
L'incremento rende posseduto e cancellabile il figlio CLI dei test, vincola
l'ordine dei passaggi nel report con l'inventario V2, rifiuta JSON ambiguo e
disabilita esplicitamente i trait opzionali della dipendenza. Corregge
inoltre intermedi numerici traboccati con risultati finali finiti e conserva
le code di confidenza estreme; il producer passa a `4` soltanto per
`group-metric-comparison`, con storici 1–3 leggibili.

[GS-VER-341](evidenze/GS-VER-341-ingegneria-verificabile.md) registra la
checklist GS-STD-001-29 § 29.6, le regressioni e gli esiti effettivi. Le
evidenze GS-VER-332/333 restano storiche. UI e accessibilità, sanitizer, DocC
e metriche/audit G4 senza prove specifiche non sono promossi dalla presenza
dei test o da un giudizio numerico complessivo sul repository.

## Flussi tematici e dendrogrammi esplorabili

RF-033/RF-087 e RQ-027/028/033/037/038/058/060/063 collegano CMP-342 alla
copertura operativa macOS di tutti i metodi del catalogo, ai diciannove tag
KH e al completamento delle viste CA/HAC. Il clustering delle parole usa
unità e fonti contributive distinte; API e CLI condividono `hierarchicalTerms`.
Il taglio nativo ha il binding `project-call`/`recut-visualization` per numero
o altezza, con risultato completo e failure uguali. Taglio, zoom e compressione del dendrogramma rimangono proiezioni dell'albero
completo, senza ricalcolo del corpus o sostituzione del risultato persistito.

[GS-DOR-342](pianificazione/dor-flussi-tematici-e-dendrogrammi.md) consolida il
perimetro autorizzato; [GS-VER-342](evidenze/GS-VER-342-flussi-tematici-e-dendrogrammi.md)
registra 928 test Core/Kit, 451 esecuzioni native e parità CLI superati sullo
snapshot isolato con manifesto dei digest; il gate del checkout condiviso
rimane non attestato. CMP-342 resta `implemented`. Gli audit assistivi/manuali
non sono eseguiti e gli stati scientifici dei profili KH o G4/G5 non vengono
promossi.

## Flusso di ricerca persistente

| Evidenza | Requisiti | Realizzazione e verifica |
| --- | --- | --- |
| [GS-VER-343](evidenze/GS-VER-343-flusso-ricerca-persistente.md) | RF-006; RF-008; RF-011; RF-013; RF-015; RF-016; RF-040; RF-087; RQ-058; RQ-060; RQ-063 | Import CSV/XLSX, metadati tipizzati, sottoinsiemi, preparazione condivisa, acquisizione/ripristino ed export avanzato; contratti GS-API-004/005/006, ADR-0047; esiti finali distinti dagli intermedi |

## Studio dei documenti e conclusioni

RF-089 e RQ-028/030/032/033/037/043/047 sono governati da
[GS-DOR-344](pianificazione/dor-studio-documentale.md), ADR-0048, GS-API-007
e GS-UX-001-18. La lettura privilegia il contenuto; il taccuino collega conclusioni
personali a estratti della revisione originale verificata. La nuova annotazione
manuale non viene promossa a Evidence scientifica. GS-VER-344 registra gli esiti
osservati di Core/Kit/CLI/macOS; usabilità con utenti e audit assistivi sono distinti.

Il seguito [GS-VER-345](evidenze/GS-VER-345-scorrimento-studio.md) applica
GS-APL-002/003 alle dimensioni della finestra, allo scorrimento e ai comandi.
Il test `studyNativeReaderScrollsLongDocumentsAndPreservesSelectionOnResize`
verifica la geometria del lettore e la selezione su un testo lungo; composizione
Home/inspector e finestra documento reale hanno prove separate. I controlli
automatici non qualificano un audit completo VoiceOver, Voice Control, Full
Keyboard Access, contrasto, pseudo-lingua o destra-sinistra.

[GS-VER-346](evidenze/GS-VER-346-copertura-bdd-studio.md) registra l'estensione
BDD dello stesso contratto di studio, senza nuove operazioni o formati:
conflitto fra due sessioni indipendenti, ripristino valido del taccuino dopo
cancellazione nello stesso progetto e rifiuto di una storia corrotta con digest
validi. Gli oracoli verificano `project.stale-generation`, riapertura e
riapplicazione esplicita della bozza senza perdere il commit concorrente;
revisione corrente e provenienza nel ripristino; `study.invalid-history` con
`readOnlyRecovery`, fonti e generazione conservate, senza riparazioni implicite.
L'inventario e i contratti BDD rendono questi casi verificabili; gli esiti del
runner e del gate completo restano prove distinte, senza attestazioni GUI o
assistive derivanti dalla sola copertura comportamentale.

## Consultazione delle fonti nell'editor della conclusione

RF-089 e RQ-028/030/032/033/037/047/058/060/063 collegano CMP-347 a
[GS-DOR-347](pianificazione/dor-consultazione-fonti-conclusioni.md),
[GS-UX-001-18 § Consultare i supporti durante la scrittura](esperienza-utente/18-studio-documentale.md#consultare-i-supporti-durante-la-scrittura)
e [GS-API-007](api/07-studio-documentale.md). Il consumer applicativo deve
mostrare il contesto completo della revisione verificata mentre si scrive,
conservando bozza e lettura principale, senza salvataggi impliciti.

La clausola è `implemented` (G3), con [GS-VER-347](evidenze/GS-VER-347-fonti-nella-conclusione.md).
I tre oracoli sono contenuto e digest
coerenti con una fonte sintetica lunga, bozza e lettura conservate nei layout
ampio/compatto e nelle failure, snapshot e byte originali invariati dopo la
consultazione. BDD, test nativi, prova GUI, gate macOS e audit assistivi rimangono
esiti distinti da registrare in GS-VER-347. Nessuna nuova API pubblica o modifica
del formato è prevista; ADR-0048 resta invariata. I due warning runtime di
geometria già registrati nelle prove Valutazione GS-VER-345/346 restano aperti
e non sono dichiarati corretti da questo incremento.

## Preparazione e ingressi BDD riproducibili

[GS-VER-348](evidenze/GS-VER-348-preparazione-bdd.md) collega GS-DEV-001,
GS-BDD-001 e GS-REP-005 ai controlli anticipati di Python e dell'inventario,
all'isolamento dei filtri del runner completo e alle regressioni sul ciclo
di vita delle cache. La verifica finale riguarda il checkout corrente e
mantiene distinti suite completa, selezioni di sviluppo e strumenti esterni
per oracoli e PDF/A. Non introduce operazioni di dominio, dipendenze runtime,
formati persistenti o promozioni di conformità scientifica o assistiva.

## Spazio di lettura nella conclusione

CMP-349 collega RF-089 e RQ-028/030/032/033/037/047/058/060/063 a
[GS-DOR-349](pianificazione/dor-spazio-lettura-conclusioni.md) e
GS-UX-001-18. L'apertura del foglio deve usare la larghezza disponibile ed
esporre il ridimensionamento nativo; una fonte caricata non deve cedere spazio
a un'intestazione vuota. Le regressioni iniziali precedono ogni resize
programmato; scorrimento, conservazione della bozza, prova interattiva e gate
completo rimangono evidenze distinte. Nessuna API pubblica, formato persistente
o lingua di analisi cambia.

La correzione è `implemented` (G3);
[GS-VER-349](evidenze/GS-VER-349-spazio-lettura-conclusioni.md) distingue il RED
con finestra padre realmente ampia, le prove native, la conferma visiva delle
intestazioni e gli audit assistivi non eseguiti.

## Stato CLI e consolidamento straordinario di main

[GS-VER-350](evidenze/GS-VER-350-stato-cli-consolidamento-main.md) collega il
controllo esplicito dell'exit status delle prove negative a GS-API-001 e
l'eccezione puntuale richiesta dal titolare a GS-REP-002/007/008. Il backup
precedente e gli identificatori delle evidenze storiche sono conservati;
verifica integrata e pubblicazione del nuovo commit rimangono da registrare.
La richiesta non modifica la policy ordinaria delle riscritture né introduce
API di prodotto, formati o promozioni di conformità.
