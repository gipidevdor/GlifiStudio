<!-- SPDX-License-Identifier: BSD-3-Clause -->

# GS-VER-348 — Preparazione e ingressi BDD

| Campo | Valore |
| --- | --- |
| Identificatore | GS-VER-348 |
| Tipo | Evidenza di regressione degli strumenti di sviluppo |
| Versione | 1.1.0 |
| Stato | Prima iterazione e semplificazione superate; gate macOS verde |
| Responsabile | Codex |
| Ultima modifica | 2026-11-29 |
| Approvazione | Richiesta esplicita di iterare, analizzare criticamente e correggere la preparazione BDD |
| Riferimenti | GS-DEV-001; GS-DEV-002; GS-BDD-001; GS-REP-005; ADR-0046 |

## Problemi riprodotti e correzioni

La preparazione locale iniziale verificava la revisione committata precedente
perché il checkout principale cambiava durante i test. L'ambiente era pronto,
ma tale risultato non attestava le modifiche in corso. La prima iterazione qui
registrata ha verificato il checkout dopo l'integrazione dello Studio in
`6d2a61f`, con gli input identificati sotto.

Gli ingressi completi avviavano Swift prima di rilevare Python incompatibile
o un inventario BDD già obsoleto. Inoltre ereditavano i filtri Cucumber:
il report finale rifiutava correttamente una suite parziale, dopo aver già
speso tempo nella compilazione e nell'esecuzione. Il profilo locale eliminava
i selettori del chiamante e sostituiva configurazioni esplicite della cache;
caricamenti ripetuti aggiungevano copie dei prefissi al `PATH`.

`check-python.sh` verifica Python almeno 3.10 prima di usare i controlli Python
negli ingressi bootstrap, statici e BDD. I comandi completi convalidano
inventario e contratti prima di temporanei, cache e Swift; il controllo sul
report continua a rifiutare errori, omissioni e sorgenti cambiati durante la
prova. Solo il processo del runner completo perde `CUCUMBER_TAGS` e
`CUCUMBER_SCENARIOS`; il comando di sviluppo mantiene la selezione esatta.

Il profilo locale resta esterno al repository, idempotente nel `PATH` e
rispettoso di valori espliciti, compresi quelli vuoti e `KEEP_CACHE=0`.
Strumenti R e veraPDF restano dipendenze di sviluppo già previste; nessuna
nuova dipendenza runtime, operazione pubblica o modifica al prodotto.

## Ciclo di regressione della prima iterazione

Tre nuovi metodi in `check-build-cache.py` riproducono undici failure prima
delle correzioni: sette ingressi con Python 3.9, due ingressi completi con
fallimento strutturale e due runner che ereditano i filtri. I test usano
processi sostitutivi e directory temporanee possedute; non fabbricano report
Cucumber superati e non compilano Swift. Il controllo Python esegue il vero
probe con `sys.version_info` controllato. La prova di rifiuto strutturale
sostituisce invece `check-bdd.py` con una failure controllata per verificare
che l'ingresso si interrompa prima della cache e di Swift; non attesta da sola
la validazione dei contenuti BDD.

La prima esecuzione GREEN supera tutti i 19 metodi in 3,257 secondi. Una
successiva estensione copre anche il rifiuto strutturale anticipato di
`verify.sh`. Le prove manuali con Python 3.9.6 reale e senza `python3` producono
la diagnostica richiesta. Sei prove in shell figlie verificano idempotenza,
selettori conservati, override parziali, valori vuoti e interprete assente
nel profilo locale. La prima iterazione supera tutti i 19 metodi in 3,172
secondi, inclusa la regressione dell'ingresso `verify.sh`. Viene anticipato
un controllo già obbligatorio; i test dimostrano che gli input rifiutati non
avviano strumenti o cache. Non si dichiara un benchmark del motore.

Log RED/GREEN e prove del profilo sono conservati nel dossier locale
`~/Library/Caches/GlifiStudio/evidence/bdd-refinement-2026-11-29`.

## Verifica della prima iterazione e confini

I risultati seguenti riguardano lo snapshot della prima iterazione. La
rifattorizzazione successiva degli ingressi richiede una nuova verifica:
i due allegati storici restano invariati e non attestano quei sorgenti.

La suite completa supera 18 feature, 824 scenari e 3.367 passaggi, sia
nell'ingresso BDD sia nel gate macOS. Le prove ereditano intenzionalmente
`CUCUMBER_TAGS=@glifi-refinement-never-match` e
`CUCUMBER_SCENARIOS=Features/Absent.feature:1`: il runner completo esegue
comunque l'intero inventario. L'iterazione esplicita `TextQuery.feature:20`
supera esattamente uno scenario e sei passaggi.

| Comando | Exit | Durata osservata |
| --- | --- | --- |
| `make test-bdd-list` | 0 | 0.126 s |
| `make test-bdd-dev BDD_SELECT=TextQuery.feature:20` | 0 | 112.196 s |
| `make test-bdd` | 0 | 144.496 s |
| `make verify` | 0 | 731.336 s |

La base è `6d2a61fa7938d6403c045256b25f1a7332ca4fd8` con le modifiche degli strumenti
presenti nel checkout durante la prima iterazione. Il
[manifest degli input](allegati/GS-VER-348-inputs.json)
registra 1039 file; il fingerprint SHA-256 è
`69c54e50d0cc4e0f570a048ecea19230e198c433c91ee7dc92e31e164c8729b8`. Il confronto finale è identico all'iniziale.
Sono esclusi soltanto `docs/evidenze/**` e i due record grezzi `appunti-1.txt`
e `appunti 2.txt`. Le successive modifiche agli ingressi sono esterne a questo
snapshot e richiedono un'identità di verifica distinta.

Il [riepilogo macchina](allegati/GS-VER-348-verifica.json) registra esiti,
durate e confini. Core supera 823 definizioni, Kit 205; il riepilogo Xcode
registra 203 test macOS superati, zero failure e zero skip. Oracoli numerici
248 righe e 64 casi Binary64, 330 confronti completi Kit/CLI, 22 checkpoint di
recupero e due PDF/A-2u conformi sono eseguiti nel gate senza skip opzionali.
Build Debug/test, Release e controllo del bundle terminano con exit 0.

I warning IDELaunchSession e placeholder Any Mac restano diagnostiche del log;
questa modifica degli strumenti non dichiara risolti i warning di geometria
applicativa già registrati in GS-VER-345/347. Il controllo sintattico statico
con grammatica Python 3.10 di 45 file e 11 blocchi incorporati non rileva
incompatibilità evidenti; l'interprete eseguito resta Python 3.14.10, senza
attestare una matrice runtime delle versioni Python.

Gli script rimuovono i temporanei delle singole prove; strumenti installati,
log e cache riutilizzabile del checkout corrente sono conservati. Il profilo
rispetta anche `GLIFI_VERIFY_KEEP_CACHE=0` quando esplicitamente richiesto.

Le correzioni riguardano gli strumenti di sviluppo. Non richiedono nuovi
scenari di dominio; le regressioni degli ingressi restano distinte da BDD,
matematica, GUI, accessibilità e audit assistivi. Il profilo eseguito è macOS;
iPadOS e distribuzione non rientrano nella verifica.


## Seconda iterazione — runner unico e CLI diretta

La richiesta successiva di ottimizzare, correggere e togliere codice inutile
mantiene gli stessi comportamenti. `test.sh` usa un unico percorso Swift e
un unico controllo finale del report, con array quotati per le differenze fra
package, BDD completa e selezione. Il secondo ramo d'errore per argomenti era
irraggiungibile dopo la prima validazione ed è rimosso.

`verify.sh` compila esplicitamente GlifiCLI, ne risolve e verifica il binario
una volta e lo riusa. Sono tolte 213 righe, una risoluzione duplicata del
percorso e 76 avvii intermedi SwiftPM per gate. Il confronto meccanico conserva
argomenti e redirezioni di 68 comandi shell e 402 assert Python; cinque prove
mirate preservano quoting, exit status, segnali e cleanup. Le build necessarie,
il grafo dei simboli e i controlli di recovery restano eseguiti.

Il test sull'ambiente del padre conteneva un confronto tautologico fra due
dizionari Python: è sostituito da controlli sugli argomenti del figlio,
sull'esatto selettore di sviluppo e sull'assenza dei filtri nei run completi.
La regressione del report mancante richiede ora la prova dell'avvio dello stub
prima del rifiuto. Tutti i 19 test passano prima e dopo il refactoring.

### Misura dell'avvio CLI

Cinque coppie alternate eseguono lo stesso `--format json status`, con binario
Debug già compilato e output identico byte per byte. La mediana locale è
1.030347 secondi tramite `swift run --skip-build` e 0.010471 secondi
tramite binario diretto. La misura riguarda l'avvio di quel comando; le durate
dell'intero gate comprendono build, cache e carichi differenti.

### Verifica della seconda iterazione

| Comando | Exit | Durata osservata |
| --- | --- | --- |
| `make test-bdd-list` | 0 | 0.128 s |
| `make test-bdd-dev BDD_SELECT=TextQuery.feature:20` | 0 | 13.402 s |
| `make test-bdd` | 0 | 132.881 s |
| `make verify` | 0 | 443.597 s |

BDD completa: 18 feature, 824 scenari e 3.367 passaggi. Il riepilogo Xcode
registra 203 test macOS superati, zero failure e zero skip.
Il gate mantiene oracoli, parità CLI/Kit, recovery, PDF/A, test/build Debug,
Release e verifica del bundle. I filtri incompatibili ereditati restano
intenzionalmente presenti nel chiamante.

Il [delta degli input e dei risultati](allegati/GS-VER-348-semplificazione.json)
registra 4 file cambiati rispetto al manifest della
prima iterazione, con hash prima/dopo e modalità. Applicando il delta al
manifest originale si ricostruiscono 1039 input e il fingerprint
`89bfca319201603f101c961e0a1413793a47d6f23168905398ab008c353d1e76`. Il confronto dopo ogni fase conferma input e
due allegati storici invariati. Gli aggiornamenti dell'evidenza sono esclusi
come dichiarato nel manifest originale; la cache attiva resta riutilizzabile.

La guida distingue ora l'SDK iPad, necessario alle build, dal runtime richiesto
per eseguire il simulatore; l'indice delle evidenze comprende GS-VER-348.
Il dossier locale della seconda iterazione è
`~/Library/Caches/GlifiStudio/evidence/bdd-simplification-2026-11-29`.
