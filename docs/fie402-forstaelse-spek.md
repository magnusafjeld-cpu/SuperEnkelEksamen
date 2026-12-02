# FIE402: «Forståelse» i Eksamenstrening (2. desember 2026)

Magnus vil ha en del med flervalg **bare for forståelse**: ingen regning, bare trykke seg
gjennom, og den skal avdekke om det er noe han ikke har forstått. Eksamen er 7. desember.

Fanen «Forståelse» i Eksamenstrening (`js/bundle-forstaelse.js`) viser ett spørsmål om
gangen. Etter hvert svar ser han om det var riktig, hvorfor, og ved feil hvilken
misforståelse alternativet avslører. Rapporten til slutt samler misforståelsene, ikke bare
antall riktige.

## Data

Temaer og misforståelser står i `fag/fie402/_fs/katalog.json` (ikke endre). Skribent `<W>`
(`a`, `b`, `c` eller `d`) eier bare `fag/fie402/_fs/<W>.json`:

```json
{
  "nye_misforstaelser": { "<id>": { "navn": "...", "fiks": "..." } },
  "sporsmal": [
    { "id": "fs-<tema>-01", "tema": "<tema>",
      "q": "Question text (English, HTML allowed: <sub>, <sup>, <b>, <i>)",
      "options": ["...", "...", "...", "..."],
      "answer": 2,
      "why": "1–3 sentences: why the right answer is right (the mechanism).",
      "feil": [ { "m": "<misforståelse-id>", "tekst": "1–2 sentences: why this option tempts and why it is wrong." },
                { "m": "...", "tekst": "..." }, null, { "m": "...", "tekst": "..." } ] }
  ]
}
```

`feil[i]` er `null` for det riktige alternativet. `m` er en id fra katalogen eller fra
`nye_misforstaelser` i egen fil (bruk katalogen først; legg til en ny bare når ingen passer,
med id som starter med `<W>-`).

Bygg og kontroller med `python3 tools/flett-fs.py fie402` (skriver ingenting) og
`--skriv` (skriver `fag/fie402/forstaelse.js`).

## Hva et godt spørsmål er

- **Ingen regning.** Svaret skal kunne gis uten kalkulator og uten å regne på papir. Tall er
  lov bare når de illustrerer (retning, større eller mindre, hvilken formel), aldri når
  svaret krever et regnestykke.
- **Ett begrep per spørsmål**, på eksamensnivå hos Kurbatov. Spør etter retning, mekanisme,
  hvilken metode eller rente, hvem som vinner og taper, hva som skjer hvis, hva en antakelse
  betyr. Bruk gjerne små scenarioer («A firm in distress can switch to a riskier strategy…»).
- **Hvert gale alternativ er én navngitt misforståelse** som studenter faktisk har.
  Ingen fyllalternativer, ingen «all of the above», ingen spøk.
- **Ikke lengdebias.** Det riktige alternativet skal ikke være det lengste oftere enn de
  andre. Lag alternativene omtrent like lange.
- **Fasiten fordelt jevnt** på A–D innen hvert tema (verktøyet sjekker).
- **Kurbatovs syn går foran læreboka** der de er uenige (`docs/fie402-forelesninger-2026.md`
  og `docs/fie402-proveeksamen-spek.md`, «Signals from all lecture recordings»): bare
  formelarkets formler; WACC forutsetter konstant D/V; ingen Black-Scholes-tall; bare
  retning for amerikanske opsjoner; skattemessige underskudd er ikke et M&A-motiv; styret
  7–11; gjeld = PV(F) − put.
- Engelsk, ingen tankestrek (—), ikke komma før «and», minus «−». Ingen kjønnede pronomen om
  Kurbatov.

## Fordeling

Rundt 9 spørsmål per tema, 150 i alt. Dekk temaets viktigste begreper bredt, og legg flest
spørsmål der misforståelsene koster mest på eksamen. Kilder for hvert tema:
kjernepensum `fag/fie402/_kjerne/`, manualen `FIE402_Manual.html`, `docs/fie402-kursplan.md`,
`docs/fie402-prediksjon.md` og NotebookLM-kildene i
`../7. Semester/FIE402 Corporate Finance/NotebookLM-kilder/`.

## Ikke gjenbruk

Ikke kopier spørsmål fra spørsmålsbanken (`fag/fie402/_trening/*.py`), sjangertreningen
(`fag/fie402/sjangre.js`), kartleggingen (`fag/fie402/kartlegging.js`) eller quizen. Samme
begrep er greit, ny formulering og nytt scenario.
