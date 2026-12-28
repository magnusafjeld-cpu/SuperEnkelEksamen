# FIE400 Investments: forfatterspesifikasjon

For alle som skriver innhold til FIE400 i SuperEnkelEksamen. Les hele før du skriver. Kartene fra
kilderunden ligger utenfor repoet i `../8. Semester/Investments/_claude/kart/`, kildeteksten i
`../8. Semester/Investments/_claude/tekst/` og originalene (PDF, Excel) i `../8. Semester/Investments/`.

## 1. Leseren og hva som faktisk blir brukt

Leseren er en masterstudent som tar FIE400E våren 2027. Skriv for denne måten å jobbe på:

- **Oppgaver først.** Lange tekster blir ikke lest. Kjernepensum skal leses fort, én del på 4 til 7 minutter.
- **Podkast** laget av NotebookLM om hvert tema før regningen.
- **Én oppgavetype læres steg for steg** i sjangertreningen.
- **Samme oppgavetype øves om og om igjen** med nye tall i Flyt, til den sitter.
- Slurv og misforståelse er to ting. Derfor må hver felle si hvilken feil som er gjort.
- Oppgaver må være realistiske og stå på egne ben. Spørsmål som aldri kan komme på eksamen, er det verste.
- Etter hvert svar kommer en klar forklaring på hvorfor.

Spill, flashcards, quiz og dybdetrening finnes ikke i dette faget.

## 2. Eksamen

4 timer, digital, Excel (Solver og ToolPak) og penn og papir, lukket bok, enkel kalkulator, ett
formelark på to sider vedlagt (`../8. Semester/Investments/del 1/FIE400E_cheat_sheet_new.pdf`).
3 til 5 store oppgaver, 100 poeng, regning med korte forklaringer. Poengene står per deloppgave.
Våreksamen ber om tre desimaler i sluttsvar og skriver tall med desimalkomma og punktum som
tusenskille. Noen deloppgaver bygger på tidligere svar.

Eksamens-DNA (fylt inn av koordinatoren fra kartene): **se § 12**.

## 3. Temaer, id-er og eierskap

Tema-id, familie-id, sjanger-id, del-id og sett-id er lagringsnøkler. De endres aldri.

| Pakke | Tema-id | Navn | Kjernedel | Podkastkapittel | Flyt-modul | Sjangre |
|---|---|---|---|---|---|---|
| pf | `nytte` | Utility and capital allocation | kj1 | k1 | `nytte.py` | `allokering` |
| pf | `marko` | Optimal risky portfolios | kj2 | k2 | `marko.py` | `tangent`, `excel` |
| pf | `sim` | The single-index model | kj3 | k3 | `sim.py` | `indeks` |
| lik | `capm` | CAPM and the security market line | kj4 | k4 | `capm.py` | `capm` |
| lik | `apt` | APT, factor models and arbitrage | kj5 | k5 | `apt.py` | `arbitrasje` |
| lik | `emh` | Market efficiency and performance | kj6 | k6 | `emh.py` | ingen |
| rente | `oblig` | Bills, bonds and yields | kj7 | k7 | `oblig.py` | `nullkupong` |
| rente | `kurve` | Yield curve and forward rates | kj8 | k8 | `kurve.py` | `kurve` |
| rente | `durasjon` | Duration, convexity and immunisation | kj9 | k9 | `durasjon.py` | `immunisering` |
| aks | `aksje` | Equity valuation | kj10 | k10 | `aksje.py` | `vekst`, `utbytte` |
| der | `opsjon` | Option payoffs, strategies and parity | kj11 | k11 | `opsjon.py` | `strategi`, `paritet` |
| der | `tre` | Binomial trees, exotic options and Black-Scholes | kj12 | k12 | `tre.py` | `tre`, `eksotisk` |
| der | `forward` | Forwards, futures and currency | kj13 | k13 | `forward.py` | `termin` |

`kj0` og `k0` er eksamen selv: hva som kommer og hvordan poengene tas. `k14` er de fire store oppgavene samlet, skrevet for
en som ikke har hatt faget. De fire løpene (deler, oppskrifter og hvilke oppgavetyper som hører til) står i `temakart.lop` i
`fag/fie400/data.js`. Kontroll: `node tools/sjekk-lop.js fie400`.

**Rør bare filene du har fått.** Ikke rør `js/`, `index.html`, `tools/`, `temaer.py`, de byggede filene
(`trening.js`, `kjerne.js`, `sjangre.js`, `sett.js`, `svar.js`, `ov.js`) eller git.

## 4. Notasjon og tallformat

**Formelarket er fasiten for symbolene.** Han får det utdelt, så alt i appen skal se ut som der:

| Symbol | Betydning |
|---|---|
| r<sub>f</sub>, E(r<sub>i</sub>), σ<sub>i</sub>, σ<sub>i,j</sub>, ρ<sub>i,j</sub> | risikofri rente, forventet avkastning, standardavvik, kovarians, korrelasjon |
| w<sub>i</sub>; D og E som indeks | porteføljevekter; de to risikable aktivaene på formelarket heter D og E |
| U = E(r) − ½Aσ², A | nytte og risikoaversjon |
| y | andelen i den risikable porteføljen P (tema `nytte`, `marko`, `sim`) |
| S<sub>P</sub> | Sharpe-raten |
| R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub>; stor R | indeksmodellen; stor R er meravkastning (r − r<sub>f</sub>) |
| w<sup>0</sup>, w<sub>A</sub><sup>*</sup>, α<sub>A</sub>, β<sub>A</sub>, σ²(e<sub>A</sub>) | de ti stegene for aktiv portefølje |
| F<sub>j</sub>, β<sub>ij</sub>, λ<sub>0</sub>, λ<sub>j</sub> | faktoroverraskelse, faktorbeta, konstant og risikopremie i APT |
| P<sub>0</sub>, C, FV, y ≡ YTM, n, d | obligasjonspris, kupong i kroner, pålydende, effektiv rente, antall kuponger, dager til neste kupong |
| K<sub>t</sub> = P<sub>t</sub> − AI | clean price (bare i `oblig`; si alltid «clean price» ved siden av K<sub>t</sub>) |
| D, D<sup>*</sup>, C<sup>*</sup> | Macaulay-durasjon, modifisert durasjon, konveksitet |
| D<sub>1</sub>, r<sub>E</sub>, g, B<sub>0</sub>, ROE | utbytte neste år, avkastningskrav, vekst, bokført verdi per aksje, egenkapitalrentabilitet |
| S, K, C, P, T | aksjekurs, innløsningskurs, call, put, løpetid |
| Z<sub>0</sub> = S<sub>0</sub>Δ + B, Z<sub>u</sub>, Z<sub>d</sub>, u, d, π | replikering, payoff opp og ned, opp- og nedfaktor, risikonøytral sannsynlighet |
| F<sub>0</sub>, d | forwardpris, årlig utbytterente (bare i `forward`) |
| x<sub>0</sub>, r<sub>h</sub>, r<sub>u</sub> | valutakurs i hjemmevaluta per enhet utenlandsk, hjemlig og utenlandsk rente |

Samme bokstav betyr flere ting på arket (D, d, y, C, P, K, B, F). Si alltid med ord hva symbolet er første
gang det brukes i en tekst eller oppgave. Bruk lysbildenes ord der arket mangler et symbol.

**Tallformat i appen:** engelsk. Punktum som desimaltegn, hardt mellomrom som tusenskille, − (U+2212) for
minus, × for gange, prosent med %. Sluttsvar med tre desimaler der eksamen ber om det (0.125 eller 12.5%).
Skriv aldri tall for hånd i Python-familiene; bruk hjelperne i `tools/trening_lib.py`.

**Språk:** engelsk, tiltale «you», korte setninger, aktiv form. Aldri tankestrek (— eller –) som
setningsbinder. **Aldri komma foran «and».** Aldri «option B» eller andre bokstavhenvisninger til
alternativer. Aldri rå `<` eller `>` i tekst (`&lt;`, `&gt;`, `&amp;`). Fiktive selskaper i egne oppgaver.

## 5. Kjernepensum: `fag/fie400/_kjerne/kjN.js`

Format og regler: `docs/fie402-kjerne-spek.md` § 3 til 5. Se også en ferdig del: `fag/fie402/_kjerne/kj1.js`.
Avvik for dette faget:

- **450 til 750 ord** i `html` (eks. sjekker og minicase). Dette er hele poenget: kort nok til å bli lest.
- Oppbygging: `<div class="callout kort">` først (to til fire setninger: hva temaet er og hva eksamen spør om),
  så **oppskriften** for oppgavetypene (nummererte steg, ikke prosa), formlene slik de står på arket, ett lite
  gjennomregnet eksempel (`.worked`), de to til fire vanligste feilene (`.callout mistake`) og til slutt
  `<div class="callout tip husk">` med fire til sju punkter.
- Si når en formel **ikke** står på formelarket: «Not on the formula sheet.»
- **3 sjekker** (`kjN-s1` til `-s3`), fasit på plassen i `_kjerne/fasitplan.json`.
- **Minicase** `kjN-m1`, `open: true`, 6 til 10 poeng, 8 til 12 minutter, (a) til (c), formen fra en ekte
  eksamensoppgave med nye tall. `kj0` har ingen minicase.
- `chapters: [N]`.
- Kontroll: `node tools/sjekk-kjerne.js fag/fie400/_kjerne/kjN.js`

## 6. Podkastkildene: `fag/fie400/_fragmenter/kN.html`

Ett kapittel per tema. NotebookLM lager en lydsamtale av det, og han hører den på tur uten skjerm. Skriv for øret.

- `<section id="kN">`, `<h2 class="chap">N · Tittel</h2>`, `<p class="lead-in">`, så `<h3>N.1 …</h3>` osv.
  Tillatt: p, h3, ul, ol, li, b, i, sub, sup, `.formula` (`.eq`, `.where`), `.callout` (med `<span class="h">`),
  `.worked` (med `<span class="wh">`), `table.data`. Se `fag/fie459/_fragmenter/k1.html`.
- **1 800 til 2 600 ord** (`k14` dekker fire oppgaver og er rundt 7 500). Dekk hele temaet slik det er på eksamen, i rekkefølgen en venn ville forklart det:
  hvilket problem løser dette, intuisjonen, hva formelen sier med ord, et eksempel fortalt som en historie med
  få og pene tall, hva eksamen spør om, hvordan du går fram steg for steg, og hvor folk mister poeng.
- Hver formel sies med ord i brødteksten («the excess return divided by risk aversion times variance») og står
  én gang i en `.formula`.
- **«What the exam asks»**: to eller tre typiske oppgaver gjenfortalt, med fremgangsmåten.
- Slutt med **«Pause and answer»**: seks til åtte spørsmål med svar rett etter, som i en muntlig høring.
- Ikke skriv om podkasten eller NotebookLM i teksten. Den er en vanlig fagtekst.

## 7. Flyt-familiene: `fag/fie400/_trening/<tema>.py`

Format og regler: `docs/fie402-trening-spek.md` § 1, 2, 2b og 3 (familier, statiske spørsmål, tallsvar,
hjelp i tre trinn, feller). Se `fag/fie402/_trening/tvilling.py` som mønster. Biblioteket: `tools/trening_lib.py`.
Avvik for dette faget:

- **Én familie er én oppgavetype på eksamen**, altså én deloppgave du kan møte. Familien heter
  `<tema>-<kort navn>` (`capm-krav`, `durasjon-immun`), uten tall til slutt. `tittel` er navnet leseren ser i
  «Hva mangler jeg?», så skriv det slik du ville kalt oppgavetypen: «Required return from beta».
- **10 til 14 familier per tema** (aksje, opsjon og tre: opptil 16), `antall` 8 til 10. Dekk hver regnerutine
  temaet har hatt på eksamen, først de som kommer ofte.
- **Tallsvar på alle regnespørsmål.** «Regn selv først» er på, så han skriver tallet før han ser alternativene.
- **Toleranse:** eksamen vil ha tre desimaler. Bruk `tallsvar(..., rel=0.002, abs=0.051)` når svaret står i prosent
  (`skala=100`), og `rel=0.002, abs=0.0006` for andeler, vekter, betaer og Sharpe-rater. Kroner: `rel=0.002`. Da godtas
  0.082, 8.2 % og 8.21 %, men ikke en feil mellomregning. Fellene må ligge minst 2 % unna fasiten: `ulike(..., rel=0.02)`.
  Et svar som bygger på et avrundet mellomledd (tre desimaler), skal også godtas. Prøv det, og øk `abs` litt om det trengs.
- Varier formen mellom variantene, ikke bare tallene: hva som er gitt, hva det spørres etter, selskapsnavn,
  om oppgaven gir korrelasjon eller kovarians, pris eller rente.
- **Vanskelighet som eksamen.** Lette byggeklosser er greit, men minst halvparten av familiene skal kreve to
  eller tre steg. Ingen oppgave skal være over ca. fire minutter: det finnes egne eksamensoppgaver til det.
- **To til fire grupper verbale spørsmål** per tema, statiske, om det eksamen faktisk ber om å forklare. Tre til
  fem ordlyder av samme spørsmål i en gruppe: `<tema>-<navn>-s01`, `-s02` … og navn i `NAVN`. Ulike ordlyder,
  ulike distraktorer, samme innsikt.
- Øverst i modulen: `KJERNE = {...}` (oppgavetypene som kommer på nesten hver eksamen, typisk 3 til 5 per
  tema), `TOPP = {...}` (de en til tre tyngste) og `NAVN = {...}` for de statiske gruppene.
- **Tall som på eksamen**, men realistiske: r<sub>f</sub> 1 til 5 prosent, markedspremie 4 til 8 prosent,
  σ 12 til 45 prosent, renter 1 til 8 prosent, forward- og parvise korrelasjoner som gir gyldig matrise.
- Tabeller med data som skal inn i Excel, merkes `<table class="data excel">`. Da får de en kopiknapp.
- Bygg og kontroll:
  ```bash
  /usr/local/bin/python3 tools/bygg-trening.py fie400 --bare capm.py
  /usr/local/bin/python3 tools/bygg-trening.py fie400 --bare capm.py --vis capm-krav
  node tools/sjekk-trening.js fie400 --fil fag/fie400/_trening/_utkast-capm.js
  ```

## 8. Sjangrene: `fag/fie400/_sjangre/NN-<id>.js`

NN og `num`: 01 allokering, 02 tangent, 03 excel, 04 indeks, 05 capm, 06 arbitrasje, 07 nullkupong, 08 kurve, 09 immunisering,
10 vekst, 11 utbytte, 12 strategi, 13 paritet, 14 tre, 15 eksotisk, 16 termin.

Format og regler: `docs/fie402-sjanger-spek.md` § 2 til 7. Se `fag/fie402/_sjangre/01-tvilling.js` som mønster.
Avvik for dette faget:

- **7 til 9 steg.** Steg 1 forutsetter ingenting. De to siste stegene er ekte eksamensdeloppgaver med nye tall,
  det siste den vanskeligste varianten som har kommet.
- `chapters: [N]`, `exam: "Spring 2024 Q3, Spring 2025 Q1 …"` fra kartene.
- `kort: [<stegnumre>]` velger stegene som er selve stigen (3 til 6). Steg i `kort` viser bare til andre steg i `kort`, som «the last step».
- Fasitposisjon for steg n: plass n i `_sjangre/fasitplan.json`.
- Kontroll: `node tools/sjekk-sjangre.js fag/fie400/_sjangre/NN-<id>.js`

## 9. Eksamenssettene: `fag/fie400/_sett/NN-<id>.js` og `fag/fie400/_svar/<id>.json`

Datamodell: `SuperEnkelEksamenHjerne/10 Arkitektur/Eksamenssett-modulen.md` (Datamodellen) og en ferdig oppgave i
`fag/fie402/sett.js` (id `prove9`). Tallsvarene: `docs/fie402-svar-spek.md`.

- Tidligere eksamener: id `v2026`, `v2025`, `h2025` … (`v` vår, `h` høst), `label: "Spring 2025"`.
  **Skriv oppgaveteksten på nytt med egne ord**, kortere enn originalen, med nøyaktig samme tall, samme
  spørsmål og samme poeng. Repoet er offentlig, så ikke lim inn originalteksten.
- Fila har bare `window.EDU_DATA.sets.push({ … });`. NN gir rekkefølgen (nyeste først).
- `exercises[].chapters: [N]` med podkastkapitlene oppgaven bygger på, `topic` er temanavnet.
- Løsningen er en modellbesvarelse: metode, tall, kontroll. `criteria` er det sensor gir poeng for.
- Hver deloppgave får svar-data (`tall`, `tekst` eller `blandet`). Toleranse 0.01 relativt, `abs` nær null.
- Data til Excel: `<table class="data excel">`. Løsningen viser Excel-oppskriften (hvilke celler, hvilken formel,
  hva Solver maksimerer, hvilke bibetingelser) i tillegg til svaret.
- Kontroll: `node tools/sjekk-sett.js fag/fie400/_sett/NN-<id>.js` og `node tools/sjekk-svar.js fie400 <id>`.

## 9b. Hele eksamensoppgaver med nye tall: `fag/fie400/_ov/<modul>.py`

Format: `docs/fie402-ov-spek.md` § 1 og 2 (deloppgaver, `gitt`, `feller`, `kort`, `losning`, `kriterier`), biblioteket
`tools/ov_lib.py` og `fag/fie402/_ov/eksempel.py` som mønster. Avvik for dette faget:

- id `ov-<tema><n>` (`ov-kurve1`), `tema` fra `fag/fie400/_ov/temaer.py`, `sjanger` fra tabellen i § 3, `kilde` er
  eksamenen formen kommer fra («Spring 2025 Q3»).
- **Formen er en hel oppgave fra en våreksamen**: 15 til 30 poeng, 4 til 7 deloppgaver, samme oppbygging og samme type
  spørsmål, nye tall og nye navn. Forklaringsspørsmål («Explain intuitively why …») er med der eksamen har dem.
- `antall=12` varianter. Varier også hva som er gitt, ikke bare tallene.
- **Få og treffsikre.** Modulen ble lite brukt i FIE402. Her skal den ha 10 til 12 oppgaver til sammen, bare de formene som
  har kommet på flere våreksamener eller som § 12 regner som mest sannsynlige.
- Må tallene i Excel: `<table class="data excel">` i casen, realistiske data (tre til fem aksjer), og regn fasiten i ren
  Python (tangentportefølje ved invertering, med bibetingelser ved gradientsøk eller finmasket nett som er kontrollert).
  Løsningen viser Excel-oppskriften i tre til fem punkter.
- Toleranse: `rel=0.005` på tall fra Solver eller fra flere avrundede ledd, ellers `rel=0.002` og `abs` som i § 7.
- Kontroll: `/usr/local/bin/python3 tools/bygg-ov.py fie400 --bare <modul>.py` (og `--vis <id>`).

## 9c. Prøveeksamenene: `fag/fie400/_sett/NN-prove<n>.js`

Fire fulle prøveeksamener for våren 2027: `kind: "mock"`, `minutes: 240`, `points: 100`, `date` tom streng hvis
kontrollen godtar det, ellers `"2027-05-01"`. Formen er våren 2024 til 2026 (§ 12): fire oppgaver, 20 til 30 poeng hver,
én med Excel, alltid renter og alltid opsjoner. De skal være så like den neste eksamenen som mulig, ikke vanskeligere og
ikke lettere. Alle selskaper er fiktive, alle tall er nye, og ingen deloppgave er lik en i tidligere eksamener. Svar-data
og løsninger som i § 9. **Ikke omtal innholdet i rapporten**: de skal tas usett. Skriv bare antall og kontroller.

## 10. Nøyaktighet

- Bruk `/usr/local/bin/python3` (3.14). `python3` i skallet er 3.9 og stopper på nyere f-strenger.
- **Regn hvert tall i Python før du skriver det**, uavhengig av løsningsforslaget. Tall som vises må summere.
- Er løsningsforslaget feil eller tvetydig, bruk det riktige og meld fra i rapporten med eksamen, oppgave og hvorfor.
- Spørsmålet må bare tillate svaret du skrev. Si hva som forutsettes: årlig eller kontinuerlig rente, dividende
  før eller etter, short tillatt eller ikke, faktisk/365 eller 30/360, når kupongen kommer.
- Bruk kursets konvensjoner (kartene), også der andre lærebøker gjør det annerledes.
- Ikke kopier lysbildenes eksempler ordrett. Samme struktur med nye tall er riktig.

## 10b. Når du skriver et helt tema

Rekkefølge: Flyt-modulen først (da har du regnet alt), så sjangrene, kjernedelen og til slutt podkastkapittelet. Skriv
hver fil ferdig og kjør kontrollen før du går videre. Les bare de delene av kartene som gjelder temaet ditt, og slå opp
lysbildet eller eksamen i kildene når noe er uklart. Flere skriver samtidig, så rør aldri andres filer.

## 10c. Fast oppdrag til alle temaforfattere

- **Les lite og målrettet.** Denne spesifikasjonen, `fag/fie400/formelark.js`, formatspesifikasjonen når du kommer til filtypen, og
  ett mønster per filtype. Bruk helst det som alt er skrevet i dette faget (`fag/fie400/_trening/oblig.py`, `_sjangre/`,
  `_kjerne/`, `_fragmenter/`) når det finnes, ellers mønstrene fra FIE402 og FIE459 i § 5 til 8. Av kartene leser du bare
  avsnittene oppdraget nevner (`grep -n "^## " <kart>` gir linjene). Ikke les `js/`, bygde filer, hele eksamenstekster eller andre
  temaers moduler fra start til slutt.
- **Regn alt i Python** (`/usr/local/bin/python3`, bare standardbiblioteket). Kontroller hver familie ved å regne et par varianter
  på en annen måte enn generatoren gjør.
- **Les minst én variant av hver familie som student:** står alt som trengs, er svaret entydig, og sier hver felle hvilken feil
  som er gjort?
- Kladd i kladdemappen du får oppgitt. Rør ikke git, andres filer eller de bygde filene.
- Ferdig når kontrollene i § 5, 7 og 8 gir 0 feil for dine filer. Rapporter etter § 11.

## 11. Rapporten din

Høyst 200 ord: hva du skrev (filer, antall), hva kontrollene sa (skal være 0 feil), hva du regnet uavhengig,
feil du fant i løsningsforslagene, konvensjoner du er usikker på, og oppgavetyper du ikke dekket.

## 12. Eksamens-DNA

**Våreksamen er målet.** Samme kursansvarlige (Sizova) har eksamen våren 2027. Formen våren 2023 til 2026 er stabil, og 2024 og
2026 er nesten samme eksamen med nye tall. Full gjengivelse med alle tall: `kart/eksamen-var.md`.

**Formatet i 2026:** fire timer i ett strekk, fire oppgaver (25, 15, 30, 30), poeng bare per oppgave og ikke per
deloppgave. PC-en er låst til WISEflow og den utdelte Excel-fila. **Bare deloppgaver merket [EXCEL] løses i Excel**, resten
med penn. Tre desimaler i sluttsvar og lite avrunding underveis.

| Poeng i snitt vår 2023 til 2026 | Tema-id | Slik spør de |
|---|---|---|
| 15 | `tre` | toårs tre med Δ og B i hver node, eksotisk innløsning (75 % av høyeste kurs), ekstra betaling ved store kursfall, replikere med to aksjer |
| 15 | `durasjon` | portefølje av nullkupongobligasjoner: verdi, durasjon, eksakt mot tilnærmet kursendring, **immunisere med et lang/kort-par som koster null**, durasjon ett år senere, ny obligasjon inn |
| 12 | `nytte` | rangere fond etter nytte, ett fond pluss r<sub>f</sub> (Sharpe avgjør), y* for to investorer, «avhenger svaret av nyttefunksjonen?» |
| 11 | `marko` | [EXCEL] minste varians, tangentportefølje, uten shortsalg, vektgrenser ±25 %, front med fem punkter |
| 11 | `aksje` | r<sub>E</sub> fra kursen uten vekst, ROE mot r<sub>E</sub> per periode, kurs med tre prosjekter i flere stadier, PVGO, opsjon på å avslutte |
| 9 | `opsjon` | tegne payoff, tegne summen, **navngi strategien og si formålet** (protective put, straddle, bear spread) |
| 6 | `sim` | de ti stegene for hånd og Solver på Sharpe-raten, samme svar begge veier |
| 5 | `opsjon` (paritet) | paritetsarbitrasje med kontantstrømmer, amerikansk mot europeisk call |
| 5 | `oblig` | priser og renter fra nullkuponger, kupongobligasjon som sum av nullkuponger, **replikeringsarbitrasje**, YTM med andregradslikning |
| 5 | `capm` | β, r<sub>f</sub> fra en risikopremie, forventet kurs neste år, to investorer med ulik A |
| 5 | `apt` | faktorporteføljer, finn r<sub>f</sub> og premiene, arbitrasje mot en fjerde portefølje, enfaktorsjekk |
| 1 | `forward` | valutaforward-arbitrasje |
| 0 | `kurve`, `emh`, Black-Scholes | ikke vår 2023 til 2026. Kommer på høsteksamen og i pensum, så de er med, men lette |

**Faste grep eksaminator liker:** «Explain intuitively», «Does your answer depend on …?», «Is it higher or lower than in (b)?
Why?», «Without calculations», en deloppgave som bygger på den forrige, og et svar som er null eller uendret der poenget er
å se det. Forklaringene er én til tre setninger.

**Avrunding:** løsningsforslagene runder underveis. Fasiten i appen er det uavrundede tallet, og det offisielle skal godtas.

**Høsteksamen (annen kursansvarlig, samme pensum). Høsten 2026 hadde nytt formelark, de andre det gamle.** Kart: `kart/eksamen-host-23-26.md` og
`kart/eksamen-host-19-22.md`. Den er et sekundært mål: øvingen skal dekke formene, men våren vektes først.

- Fem oppgaver à 20 poeng i 2026: portefølje i Excel, renter, APT (eller CAPM), aksjeverdsetting, derivater.
- Går igjen om høsten og bør finnes som egen familie eller eget steg: terminlån eller terminplassering bygd av
  nullkuponger og den implisitte renten (over eller under x %), verdi og durasjon av en lang/kort-portefølje og valg av
  ny durasjon ut fra et rentesyn, rene faktorporteføljer og «gjelder dette for én enkelt aksje?», implisitt g, ROE og PVGO
  fra kursen, flerfaset utbyttemodell og opsjonen på å avslutte, bygge en tegnet payoff av opsjoner, grenser og paritet
  med spread mellom kjøp og salg, eksotiske kontrakter over to år der utbetalingen styres av årlig avkastning.
- Black-Scholes er aldri spurt om i de kartlagte settene, bare gitt på formelarket.

**Emner uten fast plass:** faktorregresjoner (SMB, HML, WML), konveksitet, valutaforward, indeksfuture, forventningshypotesen
og informasjonsrate har kommet én til to ganger siden 2019. Én familie hver holder.
