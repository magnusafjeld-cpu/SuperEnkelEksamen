# FIE459 · Eksamensuka: spesifikasjon for skribentene (LES HELE)

Laget 6. desember 2026. Magnus har eksamen i FIE459 onsdag 16. desember og jobber med faget
8.–15. desember etter en fast gameplan: opptil 8 timer på lesesal med spørsmål, og om
kvelden en lang tur med en NotebookLM-podkast om neste dags pakke. Appen skal ha nok
spørsmål til at hver dag er fylt, og de må være riktige. Han lærer feil hvis en fasit er gal.

## 0. Eksamen (kunngjøringen fra foreleseren, endelig)

- 50 spørsmål, 3 timer, digital skoleeksamen, lukket bok, på engelsk.
- Del I: 10 sant/usant à 1 poeng. Del II: 30 flervalg à 2 poeng. Del III: 10 flervalg à 3 poeng.
- Flervalg har ett riktig alternativ. Ingen minuspoeng.
- Pensum er alt som ble lagt fram i vanlige forelesninger og gjesteforelesninger. Alle deler
  teller like mye.
- Foreleseren (Jiaying Li) i timen: ikke pugg definisjoner. Forstå begrepene og rammeverkene,
  vit hvordan de brukes og koble dem til hva selskaper, investorer, banker og forsikrere
  faktisk gjør. Teoriene er viktige.

## 1. Kildene

1. **Manualkapitlet** `fag/fie459/_fragmenter/kN.html` (kontrollert mot foilene). Fasiten for
   begreper og rammeverk.
2. **Foilteksten** `FIE459 Sustainable Finance files/_tekst/` (én fil per forelesning og
   gjesteforelesning). Rammeverk som bare finnes som bilder står i `docs/fie459-forfatterspek.md` § 5.
3. **Tekstingen av opptakene** (NY):
   `/Users/magnusfjeld/Documents/Magnus Fjeld/NHH/7. Semester/FIE459 Sustainable Finance/Forelesninger/Teksting fra Panopto/`.
   Én fil per opptak: lysbildetitler med tidspunkt øverst, deretter alt hun sa med tidsstempler.
   Det er **automatisk teksting**: ord er hørt feil («FEAR 459, Sustained Finance» er FIE459
   Sustainable Finance). Tolk, siter aldri forvrengt tekst, og bruk aldri et tall eller navn fra
   tekstingen som ikke kan bekreftes i foilene eller manualen.
4. **Kjente feil i foilene** som skal læres riktig: se `SuperEnkelEksamenHjerne/20 Fag/FIE459 Sustainable Finance.md`
   («Feil i kursets egne foiler»).
5. **Det som finnes fra før**, så du ikke kopierer: `fag/fie459/_trening/*.py` (419 flervalg),
   `fag/fie459/quiz.js`, `fag/fie459/_kjerne/kj*.js`, `fag/fie459/_forelesninger/fN.js`. Samme
   begrep er greit. Samme case, samme formulering eller samme vinkel er det ikke.

**Ikke dikt opp** tall, år, sitater, studier eller funn. Fiktive selskaper i caser er greit.

## 2. Hva «fra timen» betyr

Spørsmålene i `timen_<pakke>.py` skal bygge på det hun **sa** i forelesningen, ikke bare det
som står på foilen: forklaringene hennes, eksemplene og casene hun brukte, det hun sa var
viktig eller ofte misforstås, svarene på studentspørsmål, diskusjonene i klassen og hvordan hun
koblet teorien til nyheter og selskaper. Hver `full` nevner forelesningen («lecture 5») og hva
hun la vekt på. Spørsmålet må likevel ha ett svar som manualen eller foilene støtter.

## 3. Formatet

Alt i `/trening`-banken, som Python-moduler i `fag/fie459/_trening/`. Les
`docs/fie459-trening-spek.md` § 2–4 (formatet, kort fasit, full gjennomgang, hjelp3, feller,
språk). Det gjelder fullt ut her. I tillegg:

**Sant/usant** lages med den nye hjelperen `sant(...)`:

```python
from trening_lib import *  # noqa: F401,F403

sant(
    "sf-tf01", tema="sf",
    q="<p>Påstanden, én eller to setninger. Ingen «true» eller «false» i teksten.</p>",
    sann=False,
    felle="<p>Hvorfor det gale svaret er galt: én til to setninger.</p>",
    kort="<p><b>False.</b> Det ene argumentet som avgjør. Under 50 ord.</p>",
    full="<p>60–150 ord: begrepet, hvorfor påstanden holder eller ikke, forvekslingen og «Remember:».</p>",
    hjelp=hjelp3("Tema (≤ 35 ord).", "Regelen uten svaret (≤ 70 ord).", "<p>Fremgangsmåten.</p>"),
)
```

- Én påstand tester **én skillelinje**. En usann påstand er usann på én konkret måte: byttet
  retning, feil forfatter, feil trinn i et rammeverk, feil kobling mellom begrep og eksempel,
  for sterk («always», «only», «never») der kilden sier «can» eller «tends to».
- **Ikke la ordvalg røpe svaret.** «Always» og «never» skal også finnes i sanne påstander, og
  ikke alle usanne påstander skal ha dem.
- Omtrent halvparten sanne og halvparten usanne per tema (45–55 %).
- Ingen pugg-påstander om årstall eller prosenttall med mindre foilen gjør tallet til poenget.

## 4. Fordelingen

| Pakke | Tema (`tema=`) | Prefiks | Fra timen (`timen_<pakke>.py`, id `<prefiks>l01`…) | Sant/usant (`tf_<pakke>.py`, id `<prefiks>tf01`…) | Kilder |
|---|---|---|---|---|---|
| A | sf | `sf-` | 15 | 15 | k1, L1, opptak 01 |
| A | etikk | `eti-` | 15 | 15 | k2, L2, opptak 02 |
| A | eksternaliteter | `ext-` | 15 | 15 | k3, L3, opptak 03 |
| B | stakeholder | `stk-` | 15 | 15 | k4, L4, opptak 04 |
| B | governance | `gov-` | 15 | 15 | k5, L5, opptak 05 |
| B | forretningsmodell | `bm-` | 15 | 15 | k6, L6, opptak 06 |
| C | rapportering | `rep-` | 15 | 15 | k7, L7, opptak 07 (materialitet og rapportering) |
| C | investering | `inv-` | 15 | 15 | k8, L8, opptak 07 og 08 |
| C | esg-priser | `esg-` | 15 | 15 | k9, L9, opptak 09 |
| D | obligasjoner | `bnd-` | 12 | 12 | k10, L10, opptak 10 |
| D | bank | `bnk-` | 12 | 12 | k11, L11, opptak 11 |
| D | forsikring | `ins-` | 12 | 12 | k12, L12, opptak 12 (til 42:10) |
| D | koalisjoner | `coa-` | 12 | 12 | k13, L13, opptak 12 (fra 42:10) |
| E | gjest | `gst-` | 30 flervalg (`gjest_e.py`, id `gst-n01`…) | 15 (`tf_e.py`, `gst-tf01`…) | PwC, Folketrygdfondet, Fondsfinans, DNB, Heidelberg Materials |
| E | artikler | `art-` | 25 flervalg (`artikler_e.py`, id `art-s01`…) | 10 (`tf_e.py`, `art-tf01`…) | Starks (2023), Hart og Zingales, andre artikler forelesningene bygger på |

Opptakene og forelesningene er ikke helt én til én. Se lysbildetitlene øverst i hver
tekstingsfil og plasser stoffet under temaet det hører til.

Gjesteforelesningene ble ikke tatt opp. Spør bare om det foilene selv gjør tydelig. De 24
gjestespørsmålene som finnes (`gjest.py`) dekker Folketrygdfondet, Fondsfinans og Heidelberg.
Nye spørsmål skal prioritere **PwC** og **DNB** (som til nå bare er dekket inne i
rapportering og bank) og ellers gå dypere enn de eksisterende.

## 5. NotebookLM-kilden for pakken

Skriv én kilde per pakke til podkasten Magnus hører kvelden før han jobber med pakken:
`/Users/magnusfjeld/Documents/Magnus Fjeld/NHH/7. Semester/FIE459 Sustainable Finance/NotebookLM-kilder/FIE459 NotebookLM source package <X> <tema>.md`

- **Engelsk**, som eksamen. 3 000–5 000 ord.
- For hver forelesning i pakken: historien i forelesningen (hva problemet er og hvordan
  rammeverkene svarer på det), hvert rammeverk med riktig innhold og rekkefølge, skillelinjene
  eksamen tester, eksemplene og casene hun brukte og **det hun sa i timen** som ikke står på
  foilene. Merk tydelig hva som er «she stressed in class».
- Til slutt: «Exam traps» (10–15 punkter) og «Check yourself» (10 korte spørsmål med svar).
- Ren markdown, ingen tabeller med mer enn fire kolonner (podkasten leser dem dårlig).
- Ingen tankestrek, ingen komma foran «and».

## 6. Arbeidsrutinen

```bash
cd "/Users/magnusfjeld/Documents/Magnus Fjeld/NHH/SuperEnkelEksamen"
python3 tools/bygg-trening.py fie459 --bare timen_a.py tf_a.py
node tools/sjekk-trening.js fie459 --fil fag/fie459/_trening/_utkast-<navnet byggeren skriver>.js
```

Kjør kontrollen til den sier «Ingen feil». Advarsler om andre temaer enn dine (mål ikke nådd)
kan du se bort fra. Les advarslene for dine egne spørsmål og rett dem.

1. **Les kildene først**: manualkapitlene, foilteksten og **hele** tekstingen for pakken.
2. Skriv spørsmålene. **Løs hvert spørsmål selv** før du skriver fasiten: er det nøyaktig ett
   forsvarlig svar etter kildene?
3. **Blindtest**: skriv ut spørsmålene uten fasit med et lite skript i scratchpad-mappen din,
   svar uten å se fasiten, og sammenlign. Rett alt der du var i tvil.
4. **Ikke bygg `fag/fie459/trening.js`** (uten `--bare`) og ikke rør andre filer enn dine egne
   moduler, utkastet ditt og NotebookLM-kilden din. `temaer.py` eies av koordinatoren.
   **Slett utkastfila** (`_utkast-*.js`) når du er ferdig.

## 7. Rapporten din

Antall spørsmål per tema og type, sanne/usanne per tema, hva fra timen du bygde på (med
tidspunkt i tekstingen for de viktigste), blindtestresultatet, kontrollens oppsummering,
ordtallet i NotebookLM-kilden og alt du er usikker på (id og hvorfor).

---

# Prøveeksamenene (egne skribenter)

To hele prøveeksamener i eksamensformatet, i `/sett` som `kind: "mock"`. Hver skribent skriver
én JSON-fil: `fag/fie459/_prove/prove1.json` eller `prove2.json`.

## Formatet

```json
{
  "id": "prove1", "kind": "mock", "label": "Prøveeksamen 1",
  "minutes": 180, "points": 100,
  "format": "10 sant/usant à 1 poeng · 30 flervalg à 2 poeng · 10 flervalg à 3 poeng · ingen minuspoeng",
  "note": "Norsk, to til fire setninger om hva settet vektlegger.",
  "facts": ["Norske fakta om formatet", "Laget for trening etter kunngjøringen og forelesningene. Det er ikke en ekte eksamen."],
  "practiceNote": "Norsk, ett kort råd.",
  "mc": { "wrongFactor": 0 },
  "exercises": [
    { "n": 1, "title": "Kort engelsk tittel", "points": 1, "topic": "Tema på engelsk", "chapters": [3],
      "body": "<p>Statement …</p>", "options": ["True", "False"], "answer": 1,
      "solution": "<p>…</p>" }
  ]
}
```

- Oppgave **1–10**: sant/usant, `points: 1`, `options: ["True", "False"]`.
- Oppgave **11–40**: flervalg med fire alternativer, `points: 2`.
- Oppgave **41–50**: flervalg med fire alternativer, `points: 3`. **Tyngre**: en case som krever
  to begreper eller to forelesninger samtidig, eller «Which of the statements I, II and III are
  correct?» med fire kombinasjoner. Fortsatt ett forsvarlig svar.
- `chapters`: manualkapitlet (1–13), tom liste for gjesteforelesninger og artikler.
- **Fasitposisjonen er bestemt på forhånd** i `fag/fie459/_prove/fasitplan.json` (`p1` for
  prove1, `p2` for prove2): indeks per oppgave i rekkefølge, 0 = True og 1 = False for de ti
  første. Ordne alternativene slik at fasiten står der planen sier. Skriv påstanden slik at
  den blir sann eller usann etter planen.
- **Dekning**: alle 13 forelesninger omtrent like mye (3 hver, fordelt over de tre delene),
  gjesteforelesningene 6–7 til sammen og artiklene 3–4. Bland rekkefølgen innen hver del, ikke
  forelesning for forelesning.
- **`solution`** (engelsk, 80–200 ord): hvorfor svaret er riktig, hvorfor hvert galt alternativ
  er galt (ved innhold, aldri ved bokstav), og «Remember:» til slutt.
- Fasiten skal ikke være det lengste alternativet i mer enn rundt en av fire.
- Ikke kopier spørsmål, caser eller formuleringer fra banken eller quizen (§ 1 punkt 5).
- Språkreglene i § 3 og i `docs/fie459-trening-spek.md` § 4 gjelder (engelsk fagtekst, norsk
  metadata, ingen tankestrek, ingen komma foran «and»/«og», ingen bokstavhenvisninger).

## Arbeidsrutinen

```bash
python3 tools/fie459-bygg-prove.py --bare prove1
node tools/sjekk-sett.js fag/fie459/_prove/_utkast-prove1.js
```

Til begge sier at alt er i orden. Blindtest til slutt som over. Slett utkastfila når du er
ferdig. Rør ingen andre filer.
