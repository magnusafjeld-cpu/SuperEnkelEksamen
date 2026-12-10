# FIE459 · Eksamensstil: korte spørsmål etter foreleserens eksempler (LES HELE)

Laget 7. desember 2026. Magnus fikk tak i foreleserens egne eksempelspørsmål («Sample MCQ»,
vist i Mentimeter i de to siste gjesteforelesningene) og ba om at oppgavene i appen skulle
passe til dem. Eksamen er onsdag 16. desember.

Banken som finnes (865 spørsmål) er skrevet etter «bruk på en kort case»: lange caser og
alternativer på en hel setning. **Eksemplene viser noe annet: korte gjenkjenningsspørsmål.**
Dette laget kommer i tillegg til banken. Ingenting av det gamle slettes eller skrives om.

## 1. Foreleserens åtte eksempelspørsmål (fasiten er hennes)

Ja/nei (del I-stil):

1. Is utilitarianism classified as a non-consequentialist ethical theory? **No**
2. Does backcasting start from a desired future end-state and work backwards to define the pathway? **Yes**
3. Can the adaptive markets hypothesis help explain why carbon risk may not yet be fully priced? **Yes**

Flervalg (del II-stil), fasiten i fet skrift:

4. In the principal–agent problem within a corporation, the manager acts as the:
   Principal · **Agent** · Beneficiary · Regulator
5. According to Milton Friedman (1970), the social responsibility of business is to:
   Fund social programmes chosen by managers · Maximize stakeholder welfare · Eliminate all externalities · **Increase its profits**
6. Stress-testing differs from scenario analysis in that stress-testing asks:
   What the average outcome will be · How a firm would be like in each scenario · **How the firm would be like if everything goes wrong in a drastic scenario** · How competitors will react in a drastic scenario
7. Full ESG integration means:
   Adding an ESG logo to fund marketing · **Building ESG issues into the fundamental analysis and valuation itself** · Voting at shareholder meetings · Excluding all controversial sectors
8. ESG issues can affect firm value through which channel:
   Tax channel · **Cash flow channel** · Cost of capital channel · Dividend channel

Disse åtte ligger alt i `fag/fie459/_trening/eksempel.py`. **Ikke skriv dem på nytt og ikke lag
nære kopier.** Samme begrep fra en annen vinkel er greit.

**Merk spørsmål 8.** Forelesning 9 har både «the cash flow channel» og «the cost of capital
channel», men fasiten hennes godtar bare cash flow. Lær av det: **du skal aldri ha to
alternativer som kildene støtter.** Står to riktige ting i lysbildene, kan bare ett av dem være
med blant alternativene.

## 2. Hva stilen er

- **Spørsmålet er én linje, høyst 22 ord.** Ingen case, ingen selskapsnavn som ramme, ingen
  «Which statement is correct?». Typiske former:
  - «X means:», «X refers to:», «X is best described as:»
  - «According to <forfatter> (<år>), …» / «Who argued that …?»
  - «In <rammeverket>, the <rolle/trinn> is the:»
  - «A differs from B in that A:»
  - «Which of these is a <kategori>?» / «Which of these is not a <kategori>?»
  - «Which step comes first in <rammeverket>?»
- **Alternativene er korte: 1–9 ord**, substantivfraser eller korte verbfraser, uten punktum.
  Nøyaktig fire, ett riktig. Bare **ett** alternativ per spørsmål får være lengre (opptil 14 ord),
  og det skal være fasiten i høyst hvert fjerde spørsmål.
- **De gale alternativene** er ekte begreper fra kurset eller troverdige naboer (Principal,
  Beneficiary, Regulator), ikke tull. Ett av dem kan være en åpenbar feil, som «Dividend channel».
- **Det som testes:** definisjoner, hvem som sa hva, hvilken kategori et begrep hører til,
  hva som skiller to begreper, rekkefølge og innhold i rammeverk, hovedfunnet i en navngitt
  studie. Ren gjenkjenning. Ingen tolkning av en situasjon.
- **Ja/nei** er et spørsmål, ikke en påstand: «Is …?», «Does …?», «Can …?», «Are …?». Én linje,
  høyst 24 ord, én skillelinje. Omtrent halvparten har svaret «No». En «No» er gal på **én**
  måte: en nektelse som snur kategorien («non-consequentialist»), to begreper byttet om, feil
  forfatter eller feil retning. Ikke la «always», «only» og «never» røpe svaret.
- **Vanskegraden er lav til middels**, som i eksemplene. Likevel svarte bare 25 av 76 i klassen
  riktig på Friedman (43 valgte «Maximize stakeholder welfare»). Rene navn og definisjoner er
  altså det klassen er svakest på. Spør om dem.

## 3. Formatet

Én fil per pakke: `fag/fie459/_trening/kort_<pakke>.py`. Les `docs/fie459-trening-spek.md` § 2–4
(R og F, hjelp3, feller, språk). Det gjelder her også, med disse lettelsene fordi spørsmålene
er korte:

```python
# -*- coding: utf-8 -*-
"""Eksamensstil FIE459, pakke A: korte spørsmål etter foreleserens eksempler.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md."""
from trening_lib import *  # noqa: F401,F403

statisk(
    "sf-k01", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Tema: hvilket begrep det gjelder (≤ 25 ord).",
        "Regelen eller definisjonen slik kurset skriver den, uten svaret (≤ 50 ord).",
        "<p>Én setning om hvordan du skiller alternativene.</p>",
    ),
    q="<p>Én linje, høyst 22 ord.</p>",
    alternativer=[
        R("Kort fasit"),
        F("Kort galt alternativ", "Fella: hva dette begrepet egentlig er. Én setning."),
        F("Kort galt alternativ", "Fella."),
        F("Kort galt alternativ", "Fella."),
    ],
    kort="<p><b>Svaret.</b> Én setning om hvorfor. Under 35 ord.</p>",
    full="<p>50–110 ord: begrepet med vanlige ord, hva det oftest forveksles med, hvilken "
         "forelesning det er fra.</p><p><b>Remember:</b> regelen på én linje.</p>",
)

janei(
    "sf-j01", tema="sf",
    q="<p>Is …? (høyst 24 ord)</p>",
    ja=False,
    felle="<p>Hvorfor det gale svaret er galt. Én til to setninger.</p>",
    kort="<p><b>No.</b> Det ene argumentet. Under 35 ord.</p>",
    full="<p>40–100 ord, med «Remember:» til slutt.</p>",
    hjelp=hjelp3("Tema.", "Regelen uten svaret.", "<p>Fremgangsmåten i én setning.</p>"),
)
```

- `type` for flervalg: `begrep` (definisjon, kategori, skillelinje) eller `fakta` (hvem sa hva,
  funnet i en navngitt studie).
- **Id-ene:** `<prefiks>k01`, `k02` … for flervalg og `<prefiks>j01` … for ja/nei. Prefiksene
  står i tabellen under. Rundene i appen plukker ut spørsmålene på dette mønsteret, så følg det.
- En felle sier hva som er galt med dette valget, eller hva begrepet egentlig er. Den røper
  ikke fasiten.
- Engelsk. Ingen tankestrek (— eller –), heller ikke i «principal–agent»: skriv
  «principal-agent». Ingen komma foran «and». Ingen bokstavhenvisninger.

## 4. Fordelingen

| Pakke | Fil | Tema (`tema=`) | Prefiks | Flervalg | Ja/nei | Kilder |
|---|---|---|---|---|---|---|
| A | `kort_a.py` | sf | `sf-` | 12 | 5 | k1, forelesning 1 |
| A | | etikk | `eti-` | 12 | 5 | k2, forelesning 2 |
| A | | eksternaliteter | `ext-` | 12 | 5 | k3, forelesning 3 |
| B | `kort_b.py` | stakeholder | `stk-` | 12 | 5 | k4, forelesning 4 |
| B | | governance | `gov-` | 12 | 5 | k5, forelesning 5 |
| B | | forretningsmodell | `bm-` | 12 | 5 | k6, forelesning 6 |
| C | `kort_c.py` | rapportering | `rep-` | 12 | 5 | k7, forelesning 7 |
| C | | investering | `inv-` | 12 | 5 | k8, forelesning 8 |
| C | | esg-priser | `esg-` | 12 | 5 | k9, forelesning 9 |
| D | `kort_d.py` | obligasjoner | `bnd-` | 10 | 4 | k10, forelesning 10 |
| D | | bank | `bnk-` | 10 | 4 | k11, forelesning 11 |
| D | | forsikring | `ins-` | 10 | 4 | k12, forelesning 12 |
| D | | koalisjoner | `coa-` | 10 | 4 | k13, forelesning 13 |
| E | `kort_e.py` | gjest | `gst-` | 14 | 6 | lysbildene til gjestene |
| E | | artikler | `art-` | 10 | 4 | Starks (2023), Hart og Zingales |

Spre spørsmålene over **hele** forelesningen: hvert rammeverk og hver navngitte forfatter eller
studie i kapitlet bør få minst ett. Ikke tre spørsmål om samme begrep.

## 5. Kildene

1. **Manualkapitlet** `fag/fie459/_fragmenter/kN.html`. Kontrollert mot foilene. Fasiten for
   begreper og rammeverk.
2. **Foilteksten**:
   `/Users/magnusfjeld/Documents/Magnus Fjeld/NHH/7. Semester/FIE459 Sustainable Finance/_claude/tekst/`
   (én fil per forelesning, gjesteforelesning og artikkel). Finner du ikke en forelesning der:
   `…/FIE459 Sustainable Finance/course_files_export-2/` og `fag/fie459/_forelesninger/fN.js`.
3. **Kjente feil i foilene** som skal læres riktig, og rammeverk som bare finnes som bilder:
   `SuperEnkelEksamenHjerne/20 Fag/FIE459 Sustainable Finance.md` og `docs/fie459-forfatterspek.md` § 5.
4. **Det som finnes fra før** i pakken din, for å se hva som er dekket: de andre modulene i
   `fag/fie459/_trening/` for de samme temaene. Samme begrep er greit, det er meningen. Du
   trenger ikke lese alt, bare skumme spørsmålene.

**Ikke les `fag/fie459/_prove/` eller `fag/fie459/sett.js`.** Prøveeksamenene skal være usette.

**Ikke dikt opp** tall, år, forfattere, studier eller funn. Står det ikke i manualen eller
foilene, spør du ikke om det.

## 6. Arbeidsrutinen

```bash
cd "/Users/magnusfjeld/Documents/Magnus Fjeld/NHH/SuperEnkelEksamen"
python3 tools/bygg-trening.py fie459 --bare kort_<pakke>.py
node tools/sjekk-trening.js fie459 --fil fag/fie459/_trening/_utkast-<navnet byggeren skriver>.js
```

Kjør til kontrollen sier «Ingen feil». Advarsler om andre temaer (mål ikke nådd) kan du se
bort fra. Les advarslene om dine egne spørsmål og rett dem, bortsett fra advarsler om at
`full`, `kort` eller hjelpen er kortere enn vanlig: det er meningen her.

1. Les manualkapitlene og foilteksten for pakken først.
2. Skriv spørsmålene. For hvert: er det **nøyaktig ett** alternativ kildene støtter? Hvis en
   flink student kunne forsvart et annet, bytt det gale alternativet.
3. **Blindtest:** skriv ut spørsmål og alternativer uten fasit (lite skript i scratchpad),
   svar uten å se, sammenlign. Rett alt der du nølte.
4. Tell ordene: spørsmål ≤ 22 (ja/nei ≤ 24), alternativer ≤ 9 med høyst ett unntak per spørsmål.
5. Rør bare din egen `kort_<pakke>.py` og utkastfila. **Ikke bygg `trening.js`** (uten `--bare`).
   **Slett utkastfila** (`_utkast-*.js`) når du er ferdig.

## 7. Rapporten din (kort)

Antall flervalg og ja/nei per tema, antall «Yes» og «No», blindtestresultatet, kontrollens
oppsummering og id-ene du er usikker på med én linje om hvorfor.

---

## 8. Flyt: fler eksamenslike spørsmål, del III-stil og begreper (10. desember 2026)

Flyt (Eksamenstrening) trekker **bare** eksamenslike spørsmål: sant/usant (`-tfNN`), ja/nei
(`-jNN`), korte flervalg (`-kNN`) og del III-stil (`-dNN`). Casespørsmålene er utenfor. Målt
mot foreleserens åtte har banken 472 slike, og ingen i del III-stil. Denne delen gjelder for
skribentene som fyller hullene.

### 8.1 Fasiten om eksamen

- 50 spørsmål: del I 10 sant/usant eller ja/nei (1 poeng), del II 30 flervalg (2 poeng),
  del III 10 flervalg (3 poeng). Ett riktig, ingen minuspoeng.
- De åtte eksemplene (§ 1) viser del I og del II. **Del III har ingen sett.** Hintet fra timen er
  «koble teorien til hva selskaper gjør». Vi dekker to varianter, likt fordelt:
  - **Kort scenario:** to til tre setninger om en anonym aktør («A pension fund …», «A bank …»),
    så «This is an example of:» eller «Which concept best explains …?». Alternativene er
    begreper fra kurset.
  - **Skille mellom nære begreper:** «Which statement correctly distinguishes X from Y?» eller
    «Which of these is true of X but not of Y?». Alternativene er korte påstander.
- Hun sa i timene at **dobbel materialitet** kommer «definitely» og at **kognitiv moralsk
  utvikling** er «a very important concept». Dekk dem godt der de hører til.
- **Ordlyden hentes fra foilene.** Hun skriver spørsmålene fra sine egne lysbilder. Bruk hennes
  begreper og formuleringer, ikke lærebokas eller dine egne.

### 8.2 Grensene (`node tools/sjekk-stil.js fie459 --fil <utkast>`)

| Stil | Spørsmålet | Alternativene |
|---|---|---|
| 1 ja/nei | ≤ 24 ord | Yes / No |
| 2 kort flervalg | ≤ 22 ord | ≤ 9 ord, høyst ett ≤ 14 |
| 3 del III-stil | ≤ 45 ord | ≤ 12 ord, høyst ett ≤ 18 |

- Ett galt alternativ med et absolutt ord («Eliminate all externalities») er hennes stil. To
  eller flere gale med absolutte ord og ingen i fasiten røper svaret, og stopper kontrollen.
- Fasiten skal ikke være lengst oftere enn i ca. hvert fjerde flervalg.
- Del III er tyngre fordi du må kjenne igjen teorien i en situasjon, ikke fordi teksten er lang.

### 8.3 Begreper og hull

1. Lag en **begrepsliste per forelesning** fra foilteksten (`…/_claude/tekst/FIE459 H26 N - ….txt`)
   og manualkapitlet `fag/fie459/_fragmenter/kN.html`: hvert rammeverk, hver definisjon, hver
   navngitt forfatter eller studie, hver kategori og hvert skille hun bruker tid på. Typisk 20 til
   40 per forelesning. Korte engelske navn, for eksempel `TCFD pillars`, `double materiality`,
   `Friedman (1970)`.
2. Merk **hvert eksisterende** spørsmål med stil 1 eller 2 i pakken din med ett begrep fra lista.
   Skriv til `fag/fie459/_trening/_begrep_<pakke>.json` (`{"bnd-k01": "bond payoff and ESG downside", …}`).
   Samme navn for samme begrep, nøyaktig likt, så Flyt kan finne andre spørsmål om det.
3. **Hull:** et begrep med færre enn tre eksamenslike spørsmål, eller uten flervalg (stil 2 eller 3).
   `node tools/sjekk-stil.js fie459 --fil <utkast> --temaer <dine> --dekning` lister dem.
4. **Fyll hullene** med nye spørsmål i `fag/fie459/_trening/flyt_<pakke>.py`. Merk dem også i
   `_begrep_<pakke>.json`. Hvert begrep skal ha minst ett ja/nei eller sant/usant og to flervalg,
   og de viktigste (rammeverk, navngitte forfattere) gjerne ett i del III-stil.
5. **Id-ene** fortsetter nummereringen: finn høyeste `<prefiks>kNN` og `<prefiks>jNN` i pakken og
   fortsett derfra. Del III-stil får `<prefiks>d01`, `d02` …. Ja/nei med `janei(...)`, flervalg
   med `statisk(...)` som i § 3. Del III bruker `statisk(..., type="tolkning")`.
6. **Ikke skriv om eksisterende spørsmål**, med ett unntak: rett spørsmålene i pakken din som
   `sjekk-stil.js` gir FEIL på. Fasitposisjonen er låst, så bytt bare ordlyden i alternativene.

### 8.4 Kontrollene før et spørsmål slipper inn

1. **Stilkontrollen** (`sjekk-stil.js`) og **byggekontrollen** (`sjekk-trening.js`): ingen feil.
2. **Blind løser:** en uavhengig agent løser alle nye spørsmål uten fasit, bare med foilene.
   Avvik eller «to kan forsvares» skrives om.
3. **Forvekslingstest:** en dommer får foreleserens åtte blandet med 24 nye og skal peke ut de
   åtte ekte. Spørsmål dommeren plukker ut som «ikke hennes» med en begrunnelse, skrives om.
   Målet er at dommeren ikke treffer bedre enn tilfeldig.

### 8.5 Resultatet av kontrollene 10. desember 2026

- **Blind løser:** 353 nye spørsmål i pakke A til E, 353 like fasiten. De 45 som ble skrevet om
  etter første runde, ble løst på nytt: 45 av 45.
- **Det løseren fant mest av:** svaret var det eneste alternativet av sitt slag (det eneste med
  «mandatory», det eneste positive, det eneste som ikke er en eksklusjon), stammen brukte et ord fra
  fasiten («hedging» → insurance, «theme» → thematic), og ett spørsmål røpet svaret på et annet om
  samme begrep. Det siste betyr mye i Flyt, som viser spørsmål om samme begrep tett etter hverandre.
- **Forvekslingstest 1:** dommeren fant 5 av foreleserens 8 (tilfeldig gir 2). Alle 12 spørsmål
  dommeren var sikker på at var etterligninger, var det.
- **Forvekslingstest 2** (etter at 161 kurshenvisninger var fjernet, nytt utvalg av 24): 3 av 8,
  nær tilfeldig. Gjenstående kjennetegn: norske anførselstegn («») i engelske spørsmål (rettet,
  `sjekk-stil.js` stopper dem nå), sant/usant-påstander (alle fire i utvalget var våre, hennes
  del I-eksempler er ja/nei-spørsmål), sitater av typen «According to X and Y (2019)» om et enkelt
  funn, og konstruerte scenarier.

### 8.6 Stilreglene fra forvekslingstesten

1. **Aldri vis til kurset.** Ikke «In lecture 1», «the lecture's table», «on DNB's slide», «shown by
   PwC». Dette var det sikreste kjennetegnet. `sjekk-stil.js` stopper det nå. Forankre heller i
   begrepet, forfatteren eller rammeverket («Under SF 1.0, …», «In the TCFD framework, …»).
2. **Korte stammer**, gjerne med kolon til slutt («Full ESG integration means:»). Ingen lange
   oppsett unntatt i del III.
3. **Alternativer på ett til tre ord.** Unngå perfekt parallelle alternativer og speilpar
   (fasiten med sidene byttet).
4. **Generelle ja/nei-spørsmål** («Is utilitarianism a consequentialist theory?»), ikke bundet til
   en artikkel, et årstall eller en modellbetegnelse.
5. **Kjente kilder kan siteres** («Friedman (1970)»). Nisjeartikler med årstall er et kjennetegn på
   etterligning, men pensumartiklene (Starks, Hart og Zingales) kan stå.
6. **Distraktorene hennes er lettere enn våre.** Hun bruker åpenbart gale eller litt tullete
   alternativer («Adding an ESG logo», «Tax channel»). Vi beholder plausible distraktorer fra
   nabobegreper med vilje: det gjør øvingen strengere enn eksamen, ikke mildere.

---

## 9. Nye formuleringer: forståelse, ikke gjenkjenning (10. desember 2026, kveld)

Magnus vil ha banken utvidet med flere formuleringer av de samme begrepene, så Flyt kan spørre om
et begrep på en ny måte når det skal repeteres. Foreleseren på Canvas 8.12: «Memorising is not
recommended, understanding the concepts is a must for the final exam.» Han skal ikke kunne svare
ved å kjenne igjen stammen. Banken skal også dekke alt som med rimelig sannsynlighet kan komme.

### 9.1 Filer og id-er

- Én fil per skribent: `fag/fie459/_trening/var_<n>.py`, og begrepene i
  `fag/fie459/_trening/_begrep_var<n>.json` (`{"rep-vk01": "TCFD pillars", …}`). Ikke rør andre filer.
- Id-ene er et nytt navnerom, og nummereringen starter på 01 per prefiks:
  `<prefiks>vjNN` ja/nei (`janei`, stil 1), `<prefiks>vkNN` kort flervalg (`statisk`, stil 2),
  `<prefiks>vdNN` del III-stil (`statisk(..., type="tolkning")`, stil 3). For eksempel `rep-vk01`.
  Disse id-ene er bare med i Flyt. Rundene i studieplanen endres ikke.
- Nye begreper (ting som kan komme på eksamen og ikke har noe begrep i dag) skrives i
  `fag/fie459/_trening/_deler_var<n>.json` som `{"<tema>": {"<delemne-id>": ["nytt begrep", …]}}`
  med et delemne-id som finnes i `_deler.json`. Bruk ellers nøyaktig samme begrepsnavn som før.

### 9.2 Mål per begrep

- Se hva som finnes: `node <scratchpad>/vis-begrep.js <temaer>` lister alle eksamenslike spørsmål per
  begrep med stamme og fasit.
- Etter din runde skal **hvert begrep ha minst seks** eksamenslike spørsmål, fra **minst fire
  ulike vinkler** (§ 9.3): minst to ja/nei (ett «Yes» og ett «No»), minst tre flervalg og, for
  rammeverk, kategorier og skiller hun bruker tid på, minst ett i del III-stil. Viktige begreper
  (dobbel materialitet, kognitiv moralsk utvikling, rammeverkene, kanalene, principal-agent) kan få
  åtte til ti. Typisk legger du til to til fire per begrep.
- Fordel ca. 30 % ja/nei, 50 % flervalg og 20 % del III, som i banken i dag.
- **Nye begreper:** les foilteksten og Panopto-tekstingen for forelesningene dine. Alt hun
  definerer, lister, sammenligner eller understreker («important», «exam», «remember», «key»),
  og som ikke har et begrep i dag, får et nytt begrep med minst to ja/nei og tre flervalg.

### 9.3 Vinklene

Skriv et nytt spørsmål fra en vinkel begrepet ikke har fra før:

1. **Definisjon til begrep:** beskrivelsen i stammen, begrepet blant alternativene.
2. **Begrep til definisjon:** begrepet i stammen, beskrivelsen blant alternativene.
3. **Kategori:** «Which of these is a …», «Which of these is not a …», hvilken gruppe noe hører til.
4. **Skille:** hva som skiller begrepet fra nabobegrepet det oftest blandes med.
5. **Anvendelse:** en anonym aktør gjør noe kort (del III-stil), hvilket begrep er dette.
6. **Konsekvens eller retning:** hva skjer med X når Y øker, hvem bærer kostnaden, hva følger av funnet.
7. **Nektelse og bytte (ja/nei):** samme skillelinje som et eksisterende spørsmål, men snudd: byttet
   kategori, byttet rolle, feil retning. Halvparten «No».

### 9.4 Ikke gjenkjenning

- **Stammen og fasiten deler ikke nøkkelord.** Står «stewardship» i stammen, skal ikke fasiten
  være det eneste alternativet med «steward». Gi heller distraktorene de samme overflateordene.
- **Ikke samme stamme med nye ord.** En parafrase av et eksisterende spørsmål med samme fasit teller
  ikke. Spør fra en annen vinkel, eller om en annen side av begrepet.
- **Ingen lekkasje mellom spørsmål om samme begrep.** Flyt viser dem tett etter hverandre. Stammen
  din skal ikke inneholde svaret på et annet spørsmål om begrepet, og omvendt. Sjekk mot lista.
- **Svaret er aldri bare et navn** (forfatter, selskap, organisasjon). Forfatteren kan stå i stammen.
- Ingen nye regneoppgaver. Ingen nære kopier av foreleserens åtte (§ 1).

### 9.5 Kontroll før du leverer

```bash
cd "/Users/magnusfjeld/Documents/Magnus Fjeld/NHH/SuperEnkelEksamen"
python3 tools/bygg-trening.py fie459 --bare var_<n>.py
node tools/sjekk-trening.js fie459 --fil fag/fie459/_trening/_utkast-var_<n>.js
node tools/sjekk-stil.js fie459 --fil fag/fie459/_trening/_utkast-var_<n>.js --temaer <dine>
```

Ingen FEIL fra noen av dem. Blindtest som i § 6. Slett utkastfila til slutt.
