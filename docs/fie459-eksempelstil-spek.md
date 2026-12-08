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
