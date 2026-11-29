# Integrazione continua e runner Xcode 27

| Campo | Valore |
| --- | --- |
| Identificatore | GS-REP-005 |
| Tipo | Descrizione della pipeline |
| Versione | 1.8.0 |
| Stato | Eseguito sul runner remoto |
| Responsabile | Responsabile tecnico, da assegnare |
| Ultima modifica | 2026-11-29 |
| Approvazione | Baseline operativa richiesta dal promotore |

## Pipeline

`.github/workflows/ci.yml` esegue il quality gate su pull request, push a `main` e
avvio manuale con tre job:

| Job | Runner | Ingresso locale | Ruolo |
| --- | --- | --- | --- |
| `static-quality` | `ubuntu-latest` | `Scripts/quality-static.sh` / `make quality-static` | Early-fail docs, compliance, segreti, dialetto e baseline statiche |
| `format-check` | `xcode-27` | `check-swift-dialect` + `Scripts/format.sh --check` | Early-fail dialetto e formattazione Apple `swift-format` |
| `verify` | `xcode-27` | `Scripts/verify.sh --macos-only` / `make verify` | Gate condiviso e macOS obbligatorio; dipende dai due early-fail; cache SPM |

`.github/workflows/app-store.yml` aggiunge il job obbligatorio
`app-store-baseline` su `xcode-27`: esegue
`Scripts/verify-app-store.sh --macos-only`, ripete il gate condiviso e macOS e
verifica analisi statica e archivi macOS senza firma, con cache SPM. Il gate
di submission finale non gira in CI finché richiede dati, firma e approvazioni
esterne; viene invocato deliberatamente con `make app-store-submission-check`.

Il gate completo verifica repository e segreti, Xcode 27, Apple Swift 6.4 o
successiva compatibile della serie 6, Swift 6 language mode, SwiftPM tools 6.4 e
strict concurrency completa. Python 3.10 o successivo deve essere disponibile
come `python3` nel `PATH`; il preflight segnala una versione assente o
incompatibile prima dei controlli Python e delle build. Verifica inoltre identità,
documentazione, architettura, localizzazione, baseline Apple, dialetto/formato Swift, test, smoke
test CLI, test applicativi e build Debug/Release di macOS senza firma.

Il profilo predefinito del Makefile e dei due workflow CI è macOS, come stabilito
in [GS-DEV-002](../loop-di-sviluppo-e-qualita.md). I controlli condivisi restano
attivi; iPadOS è rinviato e non è attestato da questi esiti. I profili locali
`make verify-all` e `make verify-app-store-all` includono iPadOS soltanto su
richiesta esplicita; gli script senza argomenti conservano il profilo globale
per compatibilità.

Il loop locale rapido è documentato in [GS-DEV-002](../loop-di-sviluppo-e-qualita.md)
e deciso da ADR-0020: `make quality` / `make quality-static` non sostituiscono
`make verify`.

## Integrità della supply chain

`actions/checkout` e `actions/cache` sono fissate a commit SHA completi e non
conservano credenziali. Dependabot controlla settimanalmente soltanto GitHub
Actions. [ADR-0046](../adr/0046-bdd-cucumber-swift.md) aggiunge CucumberSwift e
CucumberSwiftExpressions esclusivamente ai test BDD: versione diretta esatta,
lockfile versionato e licenze inventariate. Gli aggiornamenti SwiftPM sono
manuali con riesame di pin, transitive, licenze e gate; l'eventuale automazione
sarà aggiunta dopo aver verificato il supporto corrente del servizio.

La suite BDD viene eseguita dal normale `swift test` incluso nel gate e non
richiede servizi esterni durante gli scenari. La prima risoluzione può scaricare
le dipendenze approvate; runner e cache devono poter raggiungere i repository
prima dei test. Inventario e contratti BDD vengono convalidati prima di acquisire
la cache o invocare Swift; l'esito richiede anche il report completo e il successo
di Swift Testing. Non sono richiesti pacchetti `pip`. R e veraPDF sono strumenti
di verifica indipendenti dalla sola suite BDD: `make check-oracles` e
`make check-pdfa` li richiedono, mentre il gate generale riporta esplicitamente
un eventuale controllo opzionale saltato. Il prodotto mantiene la propria policy
senza rete o telemetria.

Tag come `v5` sono leggibili ma mobili e non devono essere usati come riferimento eseguibile. L'annotazione del tag resta accanto allo SHA per consentire manutenzione e revisione.

## Runner e costi

Al 15 settembre 2026 il runner `xcode-27` è pubblicato da GitHub come immagine Apple Silicon in public preview e comprende Xcode 27 e gli SDK 27. La disponibilità, le caratteristiche e la tariffazione dei minuti per repository privati devono essere riverificate prima della creazione del remote e a ogni variazione del servizio.

Il job `static-quality` usa Ubuntu soltanto per controlli che non richiedono Xcode,
riducendo il consumo di minuti Apple Silicon sui fallimenti documentali o di
policy. L'immagine preview Xcode può cambiare: `Scripts/check-toolchain.sh`
trasforma una variazione incompatibile in un fallimento esplicito.

## Evoluzione

La cache SPM è attiva con chiave deterministica sul manifest e sui sorgenti del
package e non contiene segreti. Coverage, benchmark e test UI si introducono quando
esistono soglie reali. Workflow di firma e pubblicazione restano separati e
richiedono un ambiente protetto. Il packaging senza firma è obbligatorio e non
costituisce una release. SwiftLint non è adottato.

## Stato remoto iniziale

Sul primo push GitHub ha creato entrambi i job, ma non ha avviato step perché il
budget Actions dell'account impedisce ulteriore utilizzo. Questa condizione è un
blocco infrastrutturale: la CI non è verificata e non deve essere marcata verde o
sostituita da Xcode precedente. L'evidenza è [GS-VER-010](../evidenze/GS-VER-010-attivazione-github-privato.md).

## Prima esecuzione remota

Il 2026-10-03, dopo il ripristino del budget, il runner `xcode-27` (macOS 27.0, immagine
`xcode-27-arm64`) ha eseguito `static-quality`, `format-check`, `verify` e
`app-store-baseline` sulla PR #11. `verify` è verde in circa 8,5 minuti senza cache.
Il runner non dispone di `Rscript` né di veraPDF: oracoli numerici e validazione
PDF/A sono saltati in remoto e restano a carico del gate locale. Dettagli in
[GS-VER-141](../evidenze/GS-VER-141-prima-ci-remota-verde.md).

## Riferimenti operativi

- [Immagine ufficiale del runner Xcode 27](https://github.com/actions/runner-images/blob/main/images/macos/xcode-27-Readme.md)
- [Runner ospitati da GitHub](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [Catalogo e ciclo delle immagini runner](https://github.com/actions/runner-images)
- [Uso sicuro di GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- [ADR-0020](../adr/0020-loop-di-qualita-e-dialetto-swift.md)
