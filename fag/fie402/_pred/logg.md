# Logg over prediksjonseksamenene

Spesifikasjon: `docs/fie402-prediksjon-spek.md`. Ett avsnitt per sett: temaene, hva som er ny
runde på noe Magnus bommet på, og resultatet når settet er tatt.

## pred1 (28. november 2026)

Den mest sannsynlige eksamenen. 10 · 10 · 20 · 20 · 20 · 20.
E1 governance (eierens verktøykasse), E2 MM mot virkeligheten, E3 MM-rekapitalisering med
skatt som vri, E4 tvilling og WACC/APV på et prosjekt, E5 venteopsjon med ρ fra et omsatt
verdipapir, E6 dealsannsynlighet med T = 0,25.
Mål fra fremdriften før settet: venteopsjon med ρ 10,5 av 20 (del3-f3, 26. november).

Resultat (28. november, eksamensmodus, rettet i appen): **85 av 100** med følgefeil godkjent,
72 uten (appen har ikke kjørt «Sjekk følgefeil»). E1 6,5 · E2 9 · E3 18 · E4 18 · E5 13,5 · E6 20.
- E5 b 0 av 5: ρ med verdiene uten utbyttet ved t = 1 (80 og 48) sammen med (1 + r_f)S_0, 0,5344
  i stedet for 0,4375. c og d (talldelen) er følgefeil, e havnet innenfor toleransen uansett.
- E4 a 1,5 av 3: FCF = EBITDA(1 − τ) − ΔNWC = 17,9232 i stedet for 14,112 (avskrivning strøket
  mot investering før skatt). d og e er følgefeil (han brukte r_wacc 7,42 % og r_U 7,83 %).
- Forklaringene: E1 mangler «hvorfor det passer Kallmar» (6,5), E3 f sier «the investors» i stedet
  for aksjonærene ved kunngjøringen (0,5 av 1,5), E5 f er betinget og nevner ikke at begge
  tilstandene forblir lønnsomme (2 av 3). E6 d og e fikk fullt.
- En første retting fra databasen trodde E6 d og e sto tomme. De var bare ikke synket ennå.

## pred3 (28. november 2026)

Ny runde etter prediksjon 1. 10 · 10 · 20 · 20 · 20 · 20.
E1 governance (forsvar mot et fiendtlig bud: giftpille og forskjøvet styre, med kriterier som
belønner kobling til casen), E2 utbetaling verbalt (fire måter å bruke FCF, fast mot engangsbeløp),
E3 IPO med informerte investorer (Rock), E4 **ny runde på fri kontantstrøm** (avskrivning ≠
investering over tre år, to sammenlignbare, fast låneplan og APV med PV(TS) diskontert med r_D),
E5 **ny runde på ρ fra et omsatt verdipapir** (utvidelsesopsjon, annuitetssertifikat som betaler
fra t = 1), E6 aksjebytte og kontantbud med formlene på formelarket og hale om verdiskaping.
Fellene fra pred1 (EBITDA(1 − τ) og verdier uten betalingen ved t = 1) faller utenfor toleransen.
Blind kontroll: samme tall i alle 49 felt, 18 punkter om ordlyd, lekkasjer og lengde rettet.
1 365 ord, 44 svarfelt.

Resultat (29. og 30. november, eksamensmodus med pause, 2 t 3 min brukt): **88,5 av 100** etter
sensorjustering, skrevet inn i databasen. E1 5 · E2 9 · E3 17,5 · E4 19 · E5 18,5 · E6 19,5.
- **E5 ρ riktig (0,3976, 5 av 5).** Den nye runden på ρ fra et omsatt verdipapir satt. E5 d 2 av 3: opsjonens
  verdi skrevet som NPV-en med opsjonen (4,5418 i stedet for 20,2758). E5 f 2,5 av 3: mangler at beslutningen
  tas etter at tilstanden er kjent.
- E6 e fullt etter Magnus' beskjed om kalkulatorfeil (−216,78 i stedet for −246,78). E6 f 3,5 av 4: bruker
  ikke −225 og +308 til å vise hvem som betaler for mye.
- **Begge nye runder fra pred1 satt i E4:** FCF 109,08 / 115,08 / 136,08 riktig, PV(TS) med r_D 3,3210 riktig,
  og E4 e fullt (r_D ved fast plan, r_U ved konstant D/V, ingen enkelt WACC).
- E4 b 3 av 4: r_U for Brenta 8,06 % i stedet for 8,1437 % (β_U 0,847 mot 0,8625). c (19,3180) og d (22,6390)
  er følgefeil av linjens r_U 8,59 % og får fullt.
- E3 b 2,5 av 4: tildeling og vekting riktig (c 17,7241 er riktig), men delt på bestilt beløp 1 200 × 19 i
  stedet for investert 348 × 19: −1,95 % mot −6,7151 %. E3 f 2 av 3: mangler at underprisingen holder de
  uinformerte i markedet og er en kostnad for grunnleggerne, ikke juks.
- E1 5 av 10: spm. 2 og 3 er generelle uten Tallowoods fakta (taket er 1 hver). Argumentet om legemiddelet og
  kursfallet sto i spm. 4 i stedet for spm. 2. Spm. 1 mangler at et nytt styre ville fjernet giftpillen.
- E2 9 av 10: å beholde kontanter mangler kostnaden (imperiebygging), tilbakekjøp mangler hvorfor det passer.

## pred2 (28. november 2026)

Den nest mest sannsynlige. 12 · 12 · 18 · 18 · 20 · 20.
E1 governance (lønn og KPI-er), E2 kursfall ved SEO, E3 gjeldsoverheng, E4 WACC og APV over to
år, E5 CDS, E6 trinnvis realopsjon.
Mål fra fremdriften før settet: gjeldsoverheng 10 av 20 (mk-gjeldsoverheng-1, 26. november).

Resultat (29. november, eksamensmodus): **90,5 av 100** etter sensorjustering (appen ga 88).
E1 8 · E2 9 · E3 18 · E4 18 · E5 18,5 · E6 19. Alle tall riktige, ingen følgefeil.
Sensorjustert i databasen: E1 spm. 3, E2 alternativet, E3 c tekst, E4 i («cash shield» er skrivefeil),
E6 b (noden 0 er implisitt). Tapene er bare forklaringer: EPS-målet og myopi (E1 spm. 1), mekanismen
bak imperiebygging og hvorfor hakkeordenen (E2), hvorfor ρ er høyere enn reell sannsynlighet (E5 e,
risikopremie, mislighold i dårlige tider) og hvorfor en mer informativ pilot er verdt mer (E6 e).
Synk-lærdom: svarene etter kl. 09.23 lå lokalt i over en time før de kom til databasen.

## pred4 (29. november 2026)

**Avkortet 30. november:** bare E3 til E6 (76 poeng, 137 minutter). E1 og E2 er tatt ut fordi Magnus tar
kortsvarene under Per del i stedet. Nummereringen 3 til 6 er beholdt (n er lagringsnøkkelen), og E1 og E2
står fortsatt i pred4_regn.py. tools/flett-pred.py godtar nå hull i n. Bygg 238.

Ny runde etter prediksjon 2. 12 · 12 · 18 · 18 · 20 · 20.
E1 governance (styret: CEO som styreleder, innsidere, travle medlemmer og nominasjon), E2 kapitalkostnad
for et nytt prosjekt (hvorfor firmaets WACC og lånerenten er feil, sammenlignbare og r_U), E3 risikovalg
med brannsalg og lånebetingelse, E4 emisjon når ledelsen vet mer (pooling og separering), E5 gjeld og
egenkapital som opsjoner (Merton) med kredittspread, E6 budkamp der budgiverne taper på at en rival kjøper.
**Nye runder:** forklaringer med mekanisme (E1 og E2: et navn alene gir høyst 1 poeng), begrunnelsen for
hakkeordenen (E4 e) og risikonøytral mot reell sannsynlighet (E5 e: risikopremie, mislighold i dårlige tider).
Blind kontroll: samme tall i alle felt, 9 punkter om ordlyd, lekkasjer og fortegn rettet. 1 383 ord, 44 svarfelt.

Resultat: ikke tatt ennå.

Resultat (30. november og 1. desember, eksamensmodus med pause, 79 min brukt av 137): **72,5 av 76**
(95 %) etter sensorjustering, skrevet inn i databasen (appen ga 71,5). E3 18 · E4 16,5 · E5 18 · E6 20.
Alle tall riktige, ingen følgefeil.
- Sensorjustert: E4 e 1 til 1,5 av 3 (dropper prosjektet er implisitt med), E5 e 2,5 til 3 av 4 (den sikrede
  posisjonen er fullt forklart).
- **Samme tap for tredje gang: hvorfor ρ er høyere enn reell sannsynlighet** (E5 e, 1 av 2). Svaret sier
  «risk averse», men ikke at mislighold skjer i dårlige tider, når pengene er mest verdt. Samme hull i pred2 E5 e.
- E4 e (ny runde på begrunnelsen for alternativet fra pred2) 1,5 av 3: mangler at risikofri gjeld har samme
  verdi uansett type og derfor ikke kan feilprises. Skriver «issuing debt» der det er equity.
- E5 c tekst 1 av 2: obligasjonen som risikofri gjeld pluss skrevet put er riktig, egenkapitalen som call mangler.
- E3 (asset substitution, kovenant, brannsalg) og E6 (budkrig med tap ved å tape) fullt.

## pred5 (1. desember 2026)

Ny runde etter prediksjon 4, bestilt av Magnus etter retningen «det du tenker jeg bør gjøre nå». 10 · 10 · 20 · 20 · 20 · 20.
E1 governance (aksjonærtiltak: aktivist, stemmerådgiver, say-on-pay, gratispassasjer), E2 belånt rekapitalisering
verbalt (fordeler, kostnader og kursreaksjonen), E3 utbytte mot tilbakekjøp under MM med hjemmelaget utbytte og
utbytte finansiert med emisjon, E4 tre år med konstant D/V: WACC, FTE og APV som må stemme, E5 realopsjon med exit
mot gebyr og ρ fra en aksje med utbytte ved t = 1, E6 fusjon av to belånte firma uten synergier (coinsurance) og ny
senior gjeld som henter verdien tilbake.
**Nye runder:** hakkeorden med risikofri gjeld (E2), ρ mot reell sannsynlighet (E5 f) og egenkapital som call og gjeld
som risikofri gjeld pluss skrevet put (E6 e). FTE, nedlegging og coinsurance med tall er nye temaer.
Blind kontroll: alle 27 tallfelt like, 10 punkter rettet (Miles-Ezzell-tolkningen i E4 f godtas som alt, «only because»
i E4 g, lekkasjer i merkene til E5 og E6, kriterier som ga poeng for noe som ikke ble spurt om). E6 d gjort om til en
kontroll for å spare rundt 7 minutter. 1 656 ord, 52 leveranser. Bygg 240.

Resultat (1. desember, eksamensmodus med pause, 118 min brukt, E5 hoppet over og holdt utenfor): **71,5 av 80**
(89 %). Ikke levert i appen, så Claude rettet alt og skrev rett, score og levert-tid inn i databasen.
E1 8,5 · E2 8 · E3 18 · E4 19,5 · E6 17,5. Alle 27 tallfelt riktige.
- **Hakkeordenen for tredje gang** (E2 3, 3 av 4): emisjon som signal om overprising er riktig, men grunnen mangler:
  risikofri gjeld er verdt det samme uansett hva ledelsen vet, så den kan ikke feilprises.
- E3 f 1 av 3: forklarer MM I om kapitalstruktur i stedet for utbytteirrelevans (riktig pris og hjemmelaget utbytte),
  og friksjonen skatt peker mot gjeld i stedet for mot tilbakekjøp.
- E6 e 2 av 4: lavere volatilitet gir lavere call-verdi er riktig, men ikke to calls mot én, og gjelden som put mangler.
- E1 4 1 av 2: hva say-on-pay oppnår (rådgivende, offentlig press) mangler. E2 1: skatteskjoldet bare navngitt.
- E4 g 2,5 av 3: hvorfor én konstant rente virker (konstant D/V) mangler.

## pred6 (2. desember 2026)

**Toppvalget** etter en ny gjennomgang av kildene (se «Pred6 og pred7» i speken). Ikke en ny runde: temaene er
valgt bare etter sannsynlighet. 10 · 10 · 20 · 20 · 20 · 20.
E1 governance (eierens tre tiltak, med en case svaret må bruke), E2 kursfall på 12 % ved emisjon og bedre alternativ,
E3 rekapitalisering i perfekt marked fra en evigvarende kontantstrøm og så skatt med permanent gjeld, E4 prosjekt
verdsatt med WACC og APV (firmatall som felle, to sammenlignbare, D/E 0,60), E5 bygge nå eller vente uten oppgitte
sannsynligheter, med den replikerende porteføljen (formelarkets nye Δ-linje) og likegyldig investeringskostnad,
E6 dealsannsynlighet over seks måneder med egne penger og selvfinansiert, og halen om ett års utsettelse.
Blind kontroll: alle 42 tallfelt like. Rettet: E6 e (tidsverdi alene utvider ikke gapet i et aksjebud, bare lavere
sannsynlighet gir lavere kurs), E5 f (den amerikanske retten er verdt nøyaktig det samme her), strammere toleranser
i E3 e og E4 e så gammel kurs og gjeld regnet av V^U avvises, p i E6 b godtar 73 %, ordlyd i E5 b, E5 c og E6 a.
1 631 ord, 51 leveranser. Bygg 242.

Resultat (3. og 4. desember, eksamensmodus med pause, 132 min brukt): **98 av 100** etter sensorjustering,
skrevet inn i databasen (appen ga 95,5). E1 10 · E2 8 · E3 20 · E4 20 · E5 20 · E6 20. Alle 42 tallfelt riktige,
også ρ (0,405) og den replikerende porteføljen (16 mill. aksjer og lån 548,57).
- Sensorjustert: E1 9,5 til 10 (rapportering om forskningen svarer på casen), E2 6,5 til 8, E5 f 2,5 til 3.
- **Hakkeordenen for fjerde gang** (E2): rekkefølgen kontanter, gjeld og egenkapital er riktig, men grunnen mangler:
  verdien av trygg gjeld avhenger ikke av det ledelsen vet, så den kan ikke feilprises. «Does not signal anything»
  er konklusjonen, ikke grunnen.
- E2 bruker ikke fakta fra casen i signalet (60 % kursoppgang og £140m i kontanter), selv om oppgaven ber om det.

## pred7 (2. desember 2026)

**Det som er sannsynlig, men ikke fikk plass i pred6.** Ikke en ny runde. 12 · 12 · 18 · 18 · 20 · 20. Ingen egen
verdsettingsoppgave: den står i pred6.
E1 governance (lederkontrakten i en bedrift med lange utviklingsløp: EPS-bonus, bundne aksjer, fallskjerm),
E2 fire måter å bruke fri kontantstrøm på og utbytte byttet mot tilbakekjøp, E3 brannsalg og et prosjekt eierne må
betale selv (hvem vil ha det, senior banklån som løsning), E4 CDS over seks måneder med gjelden som risikofri gjeld
pluss en skrevet put og ρ mot reell sannsynlighet, E5 starte nå med rett til å gå ut mot gebyr (månedlige
kontantstrømmer, reelle sannsynligheter, likegyldig sannsynlighet), E6 fusjon av to belånte firmaer med motsatte
tilstander og så et aksjebytte med formlene på formelarket.
Blind kontroll: alle 38 tallfelt like, ingen fagfeil. Rettet: toleranser i E6 b og d, vektingen i E6 f (1 + 1 + 1),
kriterier i E2 som nå godtar nedbetaling av gjeld, skatt og forpliktelse, utskrevne tall i E4 d og to merker som
røpet retningen. 1 573 ord, 49 leveranser. Bygg 243.

Resultat (5. desember, generalprøve i eksamensmodus, 138 min brukt): **78,5 av 83** (95 %) etter sensorjustering.
E5 b til e ble hoppet over og holdes utenfor (score for E5 er tatt ut i databasen, så planleggeren regner 75,5 av 80).
E1 11 · E2 9 · E3 17,5 · E4 18 · E5 a 3 av 3 · E6 20. Alle 33 tallfelt riktige.
- **Hullene fra før er tettet:** ρ mot reell sannsynlighet fikk fullt (E4 f: «defaults usually happens in bad times
  where money is worth more»), gjeld som risikofri gjeld minus en put fikk fullt (E4 e) og coinsurance med egenkapital
  som call fikk fullt (E6 f).
- E2 9 av 12: svarte ikke på «what difference does this make in a perfect capital market?» (−1). Rangeringen bruker
  lite fakta fra casen, og «keep the cash» mangler de to sidene (buffer mot sløsing).
- E1 11 av 12 (appen ga 10,5): fallskjermen er ikke knyttet til casen (forrige CEO avsatt etter to mislykkede sorter).
- E3 f 2,5 av 3: banklånet løser overhenget fordi det er senior, ikke fordi eierne slipper å bruke egne penger.

Tillegg samme dag: settet ble åpnet igjen (pause med 138 min brukt) så Magnus kunne ta E5 b til e. Levert på nytt etter
153 min i alt: **95,5 av 100**. E5 19 av 20 (appen ga 18,5), alle 7 tallfelt riktige, også stille tilstand med gebyr
(−151 666) og likegyldig sannsynlighet (35,35 %). E5 e 3 av 4: grunnen til r_f manglet (risikoen er ikke systematisk).
Appen rettet E2 på nytt ved leveringen og ga 10 i stedet for 9. Det står.
