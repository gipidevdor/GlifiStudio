<!-- SPDX-License-Identifier: BSD-3-Clause -->

# GS-VER-350 — Stato CLI e consolidamento di main

| Campo | Valore |
| --- | --- |
| Identificatore | GS-VER-350 |
| Tipo | Evidenza di verifica e operazione straordinaria sul repository |
| Versione | 1.0.0 |
| Stato | Contenuto verificato; consolidamento Git autorizzato e registrato separatamente |
| Responsabile | Codex |
| Ultima modifica | 2026-11-29 |
| Approvazione | Richiesta esplicita di consolidare tutti i branch in main, committare ed eseguire il push sul remoto esistente, sostituendo la storia con un solo commit |
| Riferimenti | GS-API-001; GS-REP-002; GS-REP-007; GS-REP-008; GS-VER-349 |

## Controllo dello stato CLI

Due prove negative di `Scripts/verify.sh` verificavano l'envelope JSON per
la ripetizione di una revisione del codebook e per un intervallo di caratteri
non valido, senza richiedere lo stato di uscita `3` della categoria
`invalidInput`. La correzione conserva lo stato del processo e lo confronta
esplicitamente, oltre alle attese sul contenuto.

La prova del solo frammento di controllo accetta tutti gli otto casi proposti
prima della correzione e soltanto `3` dopo. Non è una prova di mutazione
dell'intero gate né dimostra da sola l'esecuzione dei comandi CLI reali.
La verifica integrata sul contenuto finale supera entrambi i controlli CLI reali;
la prova di mutazione resta limitata ai frammenti descritti.

## Eccezione puntuale alla strategia Git

La richiesta del titolare del 2026-11-29 autorizza, per questa sola operazione,
il consolidamento in `main`, il push del contenuto integrato sul remoto esistente e la
sostituzione della cronologia con un unico commit iniziale. È un'eccezione
puntuale ai divieti ordinari di riscrittura e force push di
[GS-REP-002](../repository/02-strategia-git-e-pull-request.md) e di
[GOVERNANCE.md](../../GOVERNANCE.md); la policy generale resta valida per le
operazioni successive.

L'inventario precedente mostra tre branch locali lungo la stessa linea:

| Branch | Revisione precedente |
| --- | --- |
| `main` | `a39c4677bdfc4c2bfc6660fd9aea982f7f3284c9` |
| `build/bdd-runner-preflight` | `ddda04211a7b0c05f6344568a09959380e9995c9` |
| `fix/study-sheet-layout` | `f91bd7ffdac4fe168c4e9a0b20e9ed76e4e48263` |

L'API remota rileva visibilità pubblica, branch predefinito `main` e repository
non archiviato; l'operazione conserva visibilità e impostazioni remote.
I branch remoti osservati sono `main` e `build/bdd-runner-preflight`; non
risultano tag, pull request aperte o ruleset attive. I 45 riferimenti GitHub
di pull request in sola lettura restano fuori dalle normali operazioni di
push. Il consolidamento dei branch non attesta la cancellazione fisica degli
oggetti conservati da GitHub o di altre copie.

## Recupero e identità delle evidenze

Secondo [GS-REP-007](../repository/07-backup-e-recupero.md) e la clausola
sulla riscrittura di [GS-REP-008](../repository/08-passaggio-a-pubblico.md),
la copia precedente è conservata in
`~/Library/Application Support/GlifiStudio/GitBackups/main-reset-20261129T134537Z`.
Comprende il bundle di tutti i riferimenti locali acquisiti, patch dell'indice e del checkout,
file non versionati e inventario con digest. La verifica del bundle è positiva;
il suo SHA-256 è
`187c3f6980765b5ed6c750e75c7edcf23ec2fc9aa2cfc9d2f7b06d3355823310`.
La directory ha modo `0700`, i file `0600`, su volume con FileVault attivo.
La copia viene conservata finché il titolare non ne autorizza esplicitamente
la rimozione dopo i controlli di recupero.

Gli SHA delle prove storiche restano quelli delle esecuzioni originali.
Gli allegati di GS-VER-349 e la nota in `CHANGELOG.md` vengono preservati;
la riscrittura non attribuisce retroattivamente i gate al nuovo commit.
La mappa fra revisioni precedenti e nuovo commit iniziale sarà completata in
un record esterno dopo la creazione del commit, evitando un riferimento
circolare nel contenuto del commit stesso.

## Verifica del contenuto candidato

`make verify` macOS termina con exit 0 in 564.458
secondi sul checkpoint `f91bd7ffdac4fe168c4e9a0b20e9ed76e4e48263` con le modifiche
registrate nel [delta di verifica](allegati/GS-VER-350-verifica.json).
I 1040 input di codice e documentazione controllata,
i file di lavoro e HEAD restano invariati durante la prova; gli aggiornamenti
dell'evidenza successivi sono esclusi come nel manifest di GS-VER-349.
Il fingerprint SHA-256 del candidato è
`7e3790e052065781276ea35e8789135b7ca3dcd983b6b1824ab4bbfdad702e54`.

Superati 19 test degli script, 18 feature BDD, 824 scenari e 3.367 passaggi,
203 test macOS senza failure o skip, 330 confronti completi Kit/CLI,
248 righe degli oracoli e 64 casi Binary64, 22 checkpoint di recupero e
due PDF/A-2u conformi. Test/build Debug, Release e controllo del bundle sono
positivi. La correzione richiede exit status 3 nei due casi CLI reali e
rimuove quattro modifiche globali di `errexit`, senza processi aggiuntivi.

Il bundle è anche ripristinato in una directory isolata: HEAD corretto,
patch del checkout identica byte per byte e tre file non tracciati recuperati.
Un archivio separato dell'amministrazione Git conserva oggetti locali,
pseudoriferimenti e reflog; l'estrazione supera `git fsck --full`. Le directory
di prova sono eliminate e i backup utili restano protetti.

## Registro della pubblicazione

La creazione del commit iniziale, il suo tree, la mappa vecchi riferimenti →
nuovo commit, il push con lease, la rimozione degli altri branch e il controllo
da un clone nuovo sono registrati nel file esterno `rewrite-map.json` della
copia di recupero. Il suo SHA finale non è incorporato nel proprio commit,
per evitare un riferimento circolare. La normale clonazione di `main` deve
ricevere un solo commit senza genitori; i 45 riferimenti interni delle PR
GitHub sono un limite distinto, non una prova di cancellazione fisica.

Nessuna verifica iPadOS, firma o distribuzione dell'app è attestata da questa
operazione sul repository. Le diagnostiche runtime già dichiarate in
GS-VER-349 non vengono promosse a correzioni da questa modifica degli script.
