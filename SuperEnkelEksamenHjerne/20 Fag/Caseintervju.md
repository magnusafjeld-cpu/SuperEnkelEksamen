---
tags: [fag, case, innhold]
oppdatert: 2026-12-23
---

# Caseintervju

Fag nummer tre, og det første som ikke handler om en eksamen. Id `case`,
aksentfarge `#5b3fd6` (fiolett), logo: et problemtre. **Alt innhold på norsk**, men
fagtermene står på engelsk der de faktisk heter det — *issue tree*, *MECE*,
*candidate-led*. Magnus må kunne si dem i rommet.

## Hva det er

Trening til caseintervjuer i managementkonsulenting. Målgruppen er hans egne
søknader høsten 2026, vektet mot **MBB, Arkwright og de øvrige strategihusene** —
ikke Big 4, som ble valgt bort. **Unntaket er PwC:** Magnus har et individuelt
caseintervju hos PwC Consulting i Oslo **6. oktober 2026**, digitalt på Teams, og
fikk en egen bolk med seks caser 30. september (se under).

## Det som styrer alt: fristene

Kartleggingen 30. august 2026 fant at **søknadsfristene er nå**, ikke senere.
NHHs egen jobbportal (`nu.nhhs.no/jobs`) var den beste kilden. Se
[[Åpne spørsmål og neste steg]] for status.

| Frist | Hvem |
|---|---|
| 30.08 | Arkwright Internship 2027 · Implement (junior + graduate) |
| 06.09 | McKinsey Associate Intern og Junior Associate |
| 13.09 | **Bain Associate Consultant** · Arkwright «Preview» · BearingPoint |
| 04.10 | Accenture — det siste sikkerhetsnettet |
| rullerende | BCG er eneste som ikke har fast frist |

**Konsekvens for kurset:** det bygges hastverksrettet. Hoderegning og
strukturering først, teori underveis — ikke motsatt.

## De to nye modulene

Casetrening lot seg ikke presse inn i eksamensformatet, fordi en case er en
samtale og ikke et oppgavesett. Derfor to nye moduler i motoren:

- **[[Case-spilleren]]** (`/caser`) — én case spilt trinn for trinn, unntatt de
  14 market sizing-casene, som er ett spørsmål med fasit når du selv sier fra.
  To bolker: **Intervjucaser** (23) og **Market sizing** (14). EY-Parthenon-casene
  ligger blant intervjucasene og finnes via **Stilart**-filteret, ikke som egen bolk
- **Mock-intervjuer** (`/mock`) — 70 verifiserte YouTube-videoer med stopp-punkter
- **[[Historieporteføljen]]** (`/historier`) — dine egne fit-historier

Og fire nye minispill i lynmodulen, fordi «mer enn bare tekst» var beskjeden:
**Strukturer!** (90 sekunder per prompt, selvrettet mot en modellstruktur),
**Finn feilen** (klikk linjen der utregningen ryker — noen runder har ingen feil),
**Les grafen** (exhibit-tolkning med ekte figurer) og **Bygg estimatet**
(markedsstørrelse steg for steg, med sanity-sjekk som obligatorisk siste trinn).


## EY-Parthenon-casene

> [!info] De har ingen egen fane
> «Stilart»-filteret i casebiblioteket filtrerer på `firma`, og de fem har
> `firma: "EY-Parthenon"`. Det er der de finnes. En egen kategori-fane ble
> prøvd og forkastet: byråaksen fantes allerede, og en tredje bolk splittet
> biblioteket uten å gi noe den ikke gir.

Fem caser rettet mot **Strategy and Execution (S&E)** i Oslo, bygget etter
EY-Parthenons **egen kandidatpakke**, som ligger offentlig. Begge EYs øvingscaser
er PE-investeringsvurderinger med samme form, og den formen er malen her:

> estimer markedet → finn vekstdriverne → les et eksibit → vei muligheter mot
> risiko → anbefaling med **pris eller betingelse** i seg

Grunnspørsmålet i en CDD er ikke «er dette et bra selskap?» men **«holder planen
vi betaler for?»**. Derfor er «ja, kjøp» uten prispunkt ikke en ferdig anbefaling,
og hver syntese krever et tall eller en betingelse.

`krav`-feltene er skrevet mot **EYs egne fire vurderingskriterier**: problemløsning,
tallforståelse (deres ord: «uten unødig teknisk komplekshet»), kreativitet, og
kommunikasjon — der de uttrykkelig nevner **å svare konstruktivt på motstand og ny
informasjon**. Oljeservicecasen er bygget rundt det siste: partneren snur arket
midt i casen og velter bevisgrunnlaget for hypotesen.

| Case | Type | Hvorfor akkurat den |
|---|---|---|
| SaaS til 6× ARR | CDD, Intro | TMT er **41 %** av norsk PE-dealflow, EYs egne tall |
| Plattformen som skal doble seg | Buy-and-build, Middels | EY-P valgte selv teknisk installasjon som «case study of the quarter» |
| Leverandøren til oppdretterne | Markedsattraktivitet, Middels | EY-P har egen havbruksanalyse og partner i Bergen |
| Brønnteknologien | CDD med motstand, Avansert, 40 min | Amerikansk oppkjøpsbølge i norsk oljeservice |
| Forsvarsplattformen som har kjøpt | Synergi og PMI, Middels | «Verdirealisering ved oppkjøp eller salg» er S&E-lederens egen beskrivelse |

Settingene er norske og hentet fra EY-Parthenon Oslos egen kvartalsrapport
*Transaction Trends*. Kildene ligger i `docs/case-research/06–09`.

> [!tip] Norge er lite nok til at bunn-opp faktisk fungerer
> 5,63 mill. innbyggere, 2,65 mill. husholdninger, 207 800 bedrifter med ansatte,
> og 70–75 % av transaksjonene under 50 mill. USD. Et «stort» norsk nisjemarked er
> 2–5 mrd. kr. Det er den strukturelle forskjellen fra en amerikansk case, og det
> er derfor estimatet kan etterprøves i rommet.

Bygges med `tools/bygg-eyp-caser.py` fra fragmenter i `fag/case/_eyp/`, fordi
casene skrives parallelt. Kontrolleres med `tools/sjekk-caser.js`.

Vil du gi dem en egen bolk igjen, er det ett felt: `kategori: "EY-Parthenon"` på
hver case, pluss en tekst i `caseKategorier`. Motoren lager fanen selv.

## PwC-casene

Seks caser i formen PwC selv beskriver, bygget 30. september 2026 før intervjuet
6. oktober. Kildene ligger i `docs/case-research/10-pwc-consulting.md`, og
kontrakten i `docs/case-pwc-spek.md`. Som EY-Parthenon-casene har de ingen egen
fane; de finnes via **Stilart → PwC**.

**Formen, med PwCs egne ord:** PwC Norge gjennomfører én dag med et
kompetansebasert dybdeintervju og ett individuelt caseintervju, og råder
kandidaten til å «lese informasjonen du mottar svært nøye». PwCs egne eksempelcaser
er et skriftlig scenario med «Key considerations», lest på noen minutter, og så
spørsmål fra en engasjementsleder: tilnærming, risiko, tiltak, anbefaling, veikart,
og hvordan KI kan brukes i analysen. 30–45 minutter. Prep-bransjen kaller PwC
«candidate-led»; PwCs egne eksempler er intervjuerledet. Casene er derfor:

- **Casematerialet** som et utdelt ark, og et første trinn med **lesetid**
  (`forberedelse`).
- **Én detalj i materialet som bare den som leser nøye, får med seg**, og som biter
  i et regnetrinn senere.
- Minst ett **drøftingstrinn** (`drøfting`) om gjennomføring, risiko eller KI,
  fordi gjennomføringen er en del av svaret hos PwC Consulting.
- **Kravene merket med PwCs fem kriterier** (strukturert tenkning, håndterer
  uklarhet, kommunikasjon, forretningsforståelse og tall, nysgjerrighet og
  mottakelighet). Oppsummeringen etter casen viser treff per kriterium.
- Ny informasjon eller motstand minst to steder, alltid i syntesen.

| Case | Type | Nivå | Min | Mekanismen | Detaljen i materialet |
|---|---|---|---|---|---|
| Sportskjeden som selger mer og tjener mindre | Lønnsomhet | Intro | 35 | cost-to-serve på nett: små ordrer taper etter frakt og returer | nettallene er bestilt verdi før returer |
| Sjømatkonsernet med sju økonomiavdelinger | Kostnadskutt | Middels | 40 | gapet er kompleksitet, ikke fart; samordne før automatisering, J-kurve, payback 42 mnd | 180 ansatte, men 150 årsverk |
| Hotellkjeden som vil bygge tre nye hoteller | Vekst | Middels | 35 | fyll lavsesongen før du bygger; et nytt hotell arver mønsteret | fire hoteller er stengt om vinteren |
| Strømselskapet som vil selge solceller | Markedsinngang | Middels | 40 | adresserbart marked er lite, og montering binder; inngangsmåten er beslutningen | priser med mva., kostnader uten |
| Kundesenteret som skal kutte 40 prosent med KI | Digitalisering | Avansert | 45 | failure demand: fjern årsakene før du automatiserer svarene | hver rådgiver har to chatter samtidig |
| Hjemmetjenesten med flere 80-åringer og samme ramme | Offentlig | Avansert | 45 | etterspørselsdrevet vekst: bøy behovskurven, gevinsten er unngått kostnad | bare 60 % av tiden går til dem over 80 |

**Slik ble de laget:** seks forfattere parallelt, så **en uavhengig kontrollør per
case med blindtest**, retting, og en etterkontroll. Kontrollene fant feil som
forfatterne ikke så: detaljen avslørt i fasiten til et tidligere trinn, et prisfall
trukket fra to ganger, en syntese som motsa seg selv, krav som straffet like gode
svar, og modellsvar på ett minutt som var tre ganger for lange. Se fallgruve 7z i
[[Fallgruver]]. PwC-kildene kom også med noe konkret for selve intervjuet: **du får
en buddy før intervjudagen**; spør om lesetid, om materialet er skriftlig, og om
intervjueren styrer.

Bygges med `tools/bygg-pwc-caser.py` fra `fag/case/_pwc/`, og kontrolleres med
`node tools/sjekk-caser.js --fragment <fil>` per case og uten argumenter for hele
biblioteket.

## Kildegrunnlaget

De parallelle kartleggingene ligger i `docs/case-research/`. De er verdt å lese
før du skriver innhold, og de er **kildemerket**: hva firmaene selv sier, mot hva
prep-industrien påstår. Det skillet finnes ikke i noen av de kommersielle kildene.

De skarpeste funnene:

- **Verken BCG eller Bain nevner ett eneste navngitt rammeverk** på sine egne
  sider. Det er det sterkeste dokumenterte argumentet mot 3C og Porter — sterkere
  enn noe prep-bransjen selv sier.
- **McKinsey døpte om alle fire PEI-dimensjonene sommeren 2025** til Leadership,
  Drive, Growth og Connection. Substansen er uendret.
- **BCG Nordics' test er ikke Casey**, men logisk resonnement: 80 spørsmål på
  30 minutter uten kalkulator. Det er hastighetsdrill, ikke casetrening.
- **Ingen casetype-frekvensstatistikk er etterprøvbar.** «Lønnsomhet = 30–40 %»
  sirkulerer overalt uten metode. Behandles som folklore.
- **EY-Parthenon Oslo: EY Norge og EY UK beskriver to ulike prosesser.** UK
  dokumenterer 2×25 min ren case i R1 og to caser i finalen; EY Norges egen
  karriereblogg beskriver personlighetsdel + case i R1 og en samtale med en
  partner i finalen. Uavklart hvilken som gjelder Oslo — `06-ey-parthenon-prosess.md`.
- **Arkwright publiserer ingenting** om prosessen. Det som finnes er
  Glassdoor-rapporter: to runder, to caser i hver, candidate-led. Ryktet om en
  beryktet numerisk test **lot seg ikke bekrefte** — ikke tren mot den uten å ha
  ringt `recruiting@arkwright.no` først.
- **EY-Parthenon Oslos eget marked er kartlagt** i
  `08-ey-parthenon-norge-marked.md`. Hovedkilden er EY-Parthenons egen
  kvartalspublikasjon **Transaction Trends**, som er offentlig og skrevet av det
  teamet Magnus skal inn til. Den gir bransjefordelingen svart på hvitt:
  **industri/AM&M 31 %, forbruker 21 %, TMT 18 %** av norske transaksjoner —
  og **TMT er 41 % av PE-dealflowen**. Olje og gass er bare 6 %.
  **~70 % av norske deals er under 50 mill. USD.** EY-P valgte selv **teknisk
  installasjon** (rør, elektro, PE-drevet buy-and-build) som kvartalscase.
  Notatet ender i ti norske case-settinger som er kalibrert mot dette.

> [!warning] Tre selskaper på den opprinnelige lista er blindveier
> **Oliver Wyman, Roland Berger og Simon-Kucher har ikke Oslo-kontor.**
> **Considium** rekrutterer erfarne ledere, ikke nyutdannede. **Cordial** er
> svensk uten norsk graduate-inngang — `cordial.no` er en bistro.

## Status

| | |
|---|---|
| Motor | **ferdig** — fem moduler, alle verifisert i nettleseren |
| Manual | **16 av 16 kapitler · 21 300 ord** — 96 seksjoner, 43 tabeller, 15 gjennomregnede eksempler |
| Studieplan | **11 moduler · 14 timer** · arbeidsoppgaver med lenke inn i øvelsen |
| Caser | **43**: **29 intervjucaser** (18 generiske, 5 EY-Parthenon, 6 PwC) og 14 market sizing · 272 trinn · 1 086 minutter |
| Struktureringsprompter | **84** i åtte casetyper (9–15 hver), med modellstruktur som tre, hypotese og felle |
| Finn feilen | **34** utregninger, 7 av dem uten feil |
| Les grafen | **24** figurer — 18 SVG, 6 tabeller, 17 med innebygd felle |
| Bygg estimatet | **14** kjeder · 57 runder |
| Mock-videoer | **70**, dobbeltverifisert · 103 stopp-punkter · 34 timer |
| Historieporteføljen | 4 dimensjoner, 12 sonder, terskel 8 |
| Lynelementer totalt | **207** |
| Quiz | **48** (40 flervalg / 8 kortsvar), alle 16 kapitler dekket |
| Flashcards | **64** forfattet + 44 auto-genererte fra tallarket |
| Dybdetrening | **115** i fire banker: grunnlaget 20, struktur 25, tall 40, framføring 30 |

**Manualen er ferdig.** 21 300 ord mot kursplanens tak på 20 000 — litt over, men
forholdet holder: rundt 110 minutters lesing mot 625 minutter drill i studieplanen,
altså under en femdel av tiden, som var det ordtaket egentlig skulle sikre.

`tools/case-bygg-manual.py` setter manualen sammen av kapittelfragmenter og
normaliserer deltitlene. Manualen er sannhetskilden når den først er bygget.

## Intervjucasene dekker hele arketypekartet

De seks første casene dekket seks typer. Kartleggingen i
`docs/case-research/01-kanon.md` lister tolv, og de resterende seks — kostnadskutt,
ny lansering, turnaround, PE-vurdering, konkurrentrespons og offentlig sektor —
manglet helt. Nå finnes alle, og de tre mest testede typene har flere enn én.

| Type | Antall | Mekanismene som skilles |
|---|---|---|
| Lønnsomhet | 4 | prisøkning · **miksforskyvning** · **forsinket prisgjennomslag** · **ett tapssegment** |
| Prising | 2 | alternativkostnad som tak · **struktur framfor nivå** |
| Vekst | 2 | inntekt per kunde faller · **kanalen er mettet** |
| Operations | 2 | flaskehals i linja · **variabilitet og kø** |
| Markedsinngang · M&A · Kostnadskutt · Ny lansering · Konkurrentrespons · Offentlig · Turnaround · PE-vurdering | 1 hver | — |

Regelen ved påfyll: **en ny case av en type som finnes, må ha en annen mekanisme.**
En tredje lønnsomhetscase der marginen faller fordi prisen falt, lærer ingenting
den første ikke lærte. Derfor står mekanismen, ikke bare typen, i tabellen over.

Regnetrinnet skal bære en innsikt utover tallet. Noen eksempler på formen:
kuttet av 60 årsverk *koster* 18 millioner fordi kapasiteten faller under
arbeidsvolumet; segmentet som «taper 30 millioner» bidrar med *pluss* 30 når man
måler på det som faktisk forsvinner; PE-fondets verdiskapingsplan summerer til
nøyaktig det avkastningskravet krever, og har dermed null margin.

## Market sizing er en egen bolk

Casebiblioteket er delt i **Intervjucaser** og **Market sizing**, styrt av feltet
`kategori`. De to er ulike øvelser: den ene diagnostiserer et problem, den andre
bygger et tall av forutsetninger man setter selv.

Market sizing-casene har en annen trinnrekkefølge enn de vanlige — tre
regnetrinn på rad i stedet for ett — og trinnene bærer egne korttitler, siden
raden ellers sa «Regning» tre ganger.

**Tre former, alle representert:**

| Form | Tredje regnetrinn er | Antall |
|---|---|---|
| Tilbud møter etterspørsel | kombinasjonen | 5 |
| Topp-ned med segmentering | en **følsomhetssjekk** | 4 |
| Bunn-opp fra én enhet | en **kryssjekk motsatt vei** | 4 |

> [!info] Arketypen er brukerens egen intervjucase
> «Hvor mange bensinstasjoner finnes i USA?» fra Implement. Hele casen avgjøres
> av utnyttelsesgraden: åtte pumper åpent seksten timer kan i teorien ta 1 536
> biler i døgnet, men en stasjon tar rundt 154. Den er en **dekningsbedrift**,
> ikke en gjennomstrømningsbedrift — og det er nettopp derfor det finnes så mange
> av dem. Ved ti prosent lander kjeden på 147 000 mot et faktisk antall på
> omtrent 145 000.

Den beste av de nye er `ms-bruktbil-sprik`, der bunn-opp gir 46 milliarder og
topp-ned 96. Riktig svar er 79 — hverken det ene, det andre eller snittet — og
hele casen er å forklare hvorfor de to veiene teller ulike ting.

## Struktureringsdrillen: velg type, se treet

Drillen åpner med en typevelger — de åtte casetypene med antall bak hver — og ett
gjennomgått eksempel. Da kan man trene målrettet på den typen man er svakest på,
i stedet for å ta det som tilfeldig kommer.

**Modellstrukturen tegnes som et tre**, ikke som en punktliste. Poenget med
øvelsen er å bygge en nedbrytning, så fasiten må vise en nedbrytning. Rotnoden er
siste setning i prompten, som alltid er klientens spørsmål; grenene splittes på
«Etikett: forklaring», en form 176 av 208 grener allerede hadde. Treet er loddrett
med stamme til venstre, så det også holder på 277 piksler.

Klassifiseringen avdekket at **estimering hadde null prompter** av 34. Tre er
skrevet til: varmepumpemarkedet, treningssentre og ladepunkter. Ti av de 34 er
merket som skjønn, og fire av dem ligger i grenselandet Offentlig mot Lønnsomhet
— den ene grensen kapittel 5 selv er vagest på.

## Rekkefølgen: undervis før du krever

Første versjon av planen ba deg kjøre en hel case i modul 1 — med et
struktureringstrinn — mens bare k0 og k1 var lest. Ingen av dem lærer deg å
strukturere. **Det aller første kurset ba om, var det det ikke hadde undervist i.**

k3 er derfor flyttet til modul 1, og arbeidslista sier eksplisitt «Les kapittel 3
FØR du starter casen». Planen gikk fra 12 til 11 moduler da modul 3 og 4 ble slått
sammen.

«Strukturer!» hadde samme problem i det små: den ba om produksjon uten å ha vist
ett eneste eksempel. Den åpner nå med én gjennomgått nedbrytning fra
`lyn.strukturIntro`, som kan hoppes over med ett trykk.

> [!warning] Sjekk dette for hvert nytt fag
> Gå gjennom planen modul for modul og spør: **krever denne modulen en ferdighet
> som ennå ikke er undervist?** Det er lett å bygge planen etter fagets logikk i
> stedet for etter leserens.

## Aritmetikken er kontrollert uavhengig

Alt tallinnhold er regnet gjennom på nytt etter at agentene leverte:

- 67 uttrekkbare regnestykker i Finn feilen — null feil
- alle sju casenes figurer, regnetrinn og sanity-sjekker, for hånd — null feil
- tabellsummer og andeler i figurbanken — null feil
- tre estimeringskjeder regnet helt gjennom — null feil
- de tolv nye intervjucasene, ~150 kontroller i Python — **tre feil**, alle i
  fasittekst som agentenes egne kontroller hadde godkjent: to påstander om at to
  ulike tiltak ga «samme kroner» når de ikke gjorde det, og «halvparten» om noe
  som var to tredeler

**Strukturen sjekkes maskinelt.** `tools/case-sjekk-caser.js` laster
casefil(ene), teller opp fordelingen på type, nivå og stil, og stopper på det
motoren ellers bare ville tegnet feil i stillhet: manglende `sp`/`fasit`/`felle`,
regnetrinn uten `svar` eller `enhet`, exhibit uten `table.data`, markup i felter
som escapes, for korte idélister, dupliserte id-er og feil trinnrekkefølge.
Rekkefølgekravet er ulikt for de to bolkene — market sizing kjører legitimt tre
regnetrinn på rad og tåler videre `toleranse` (tak 0,3 mot 0,05).

> [!warning] Kontrollskript kan lyve begge veier
> De to første kontrollskriptene mine ga 21 og 25 «avvik». Alle var falske:
> uttrekkeren forsto ikke enheter (`= 120 mill.`), prosent (`= 20 %`) eller
> kjedede ledd (`a × b × c = d = e`). Tredje versjon, som sammenligner mot flere
> skalaer samtidig, ga null. **Et kontrollskript som finner feil, må selv
> kontrolleres før man tror på det.**

> [!warning] Riktig regnet betyr ikke at premisset er riktig
> Varmepumpecasen (`estimering-varmepumper`) besto alle kontrollene over med
> 1,4 millioner småhus. Tallet var feil. SSBs statistikk «Boliger» for 2026 gir
> 1,88 millioner småhus (eneboliger 1,31, tomannsboliger 0,24, rekkehus og andre
> småhus 0,33) av 2,76 millioner boliger. Aritmetikken ble kontrollert, men ikke
> kilden. Det er samme skille som i fallgruve 7q i [[Fallgruver]].
>
> Rettet 30. september 2026 til 1,9 millioner, og hele casen ble regnet om: 131 000
> enheter og 3,9 milliarder, der det før sto 100 000 og 3 milliarder. Casen bruker
> fortsatt **alle småhus, ikke bare eneboligene**, fordi penetrasjonen og nybyggtallet
> den oppgir gjelder småhus, og rekkehus og tomannsboliger får pumpe bolig for bolig.
> Husholdningsfella blåser nå svaret opp med over en tredjedel, ikke det dobbelte.
> Tallarket i k15 ble rettet samtidig. Det samme ankertallet står fortsatt tre andre
> steder, se [[Åpne spørsmål og neste steg]].

## Fasitposisjon er en gjenganger

Estimeringsbanken hadde fasiten på alternativ B i 40 av 57 runder. `mcqRunner`
stokker ikke alternativene, så drillen ville vært gjettbar på posisjon — nøyaktig
samme skjevhet som ble funnet i [[FIE402 Corporate Finance]]. Sjekk fordelingen
hver gang det produseres flervalgsinnhold.
