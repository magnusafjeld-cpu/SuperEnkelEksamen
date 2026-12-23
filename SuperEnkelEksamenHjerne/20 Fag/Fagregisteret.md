---
tags: [fag, arkitektur]
oppdatert: 2026-12-23
---

# Fagregisteret

`js/subjects.js` er hele koblingen mellom motor og innhold. Motoren leser alt
fagspesifikt herfra.

## Plattformen

```js
window.EDU_PLATFORM = {
  name: "Super Enkel Eksamen",
  short: "SEE", logo: "SEE",
  tagline: "Eksamenstrening som faktisk sitter",
  accent: "#2f6bff",
};
```

Navnet, logoen og undertittelen på **plattformen** settes kun her — det er dette
fag-velgeren og sidetittelen viser når intet fag er valgt.

## Ett objekt per fag

| Felt | Betydning |
|---|---|
| `id` | nøkkel i URL (`?fag=sam3`) og i alle lagringsnøkler — **endres aldri i ettertid**, da mistes fremdriften |
| `name` / `short` | fullt navn (velgeren) / kort navn (sidepanelet) |
| `tagline` | undertekst i sidepanelet |
| `logo` | 1–3 tegn i logoflisen og faviconet |
| `merke` | valgfri tegning i logoflisen og faviconet i stedet for bokstavene: innholdet i en SVG på 48 × 48 |
| `merkeBunn` | valgfri bunnfarge for `merke`. Tegningen fyller da hele flisen, kant til kant |
| `accent2` | valgfri andre farge i overgangen i logoflisen og fremdriftslinjene (utelatt: blå) |
| `blurb` | én setning i velgeren |
| `accent`, `accentInk`, `accentSoft`, `accentSoft2` | settes som CSS-variabler ved oppstart |
| `scripts` | datafiler som lastes når faget velges, **i rekkefølge** |
| `manual` | `{ candidates: [stier prøvd i tur], label, hint }` — pensumkilden |
| `problems` | `{ candidates: [...] }` — oppgavebanken; tom = modulen står tom |
| `modules` | hvilke moduler faget har. `null` = alle. Dashboard er alltid med |

Gyldige moduler: `/plan` `/curriculum` `/kjerne` `/lyn` `/quiz`
`/kapitteloppgaver` `/flashcards` `/dybde` `/oppgaver` `/exam` `/sett` `/caser`
`/mock` `/historier` `/review` `/search` `/notebooklm`

`/progress` (Fremdrift) finnes ikke lenger: hver modul viser sin egen fremdrift.
Se [[Beslutningslogg]].

Moduler som er tomme uten egne data, skjules uansett hva lista sier (fallgruve
7p): `/sett` uten `EDU_DATA.sets`, `/kapitteloppgaver` uten `chapterTasks`,
`/kjerne` uten `EDU_DATA.kjerne`, og tilsvarende for casene, mockene og
historiene.

## Feltene som gjør motoren fagnøytral

Disse ble lagt til 19. august 2026 da FIE402 kom inn. **Alle har SAM3s gamle
oppførsel som default**, så et manifest uten dem er uendret.

| Felt | Erstatter | Uten feltet |
|---|---|---|
| `parts` | den hardkodede delinndelingen i parseren | SAM3s fem deler |
| `coreChapters` `{from,to}` | kapittelspennet i fremdriftsmålingen | 1–23 |
| `reviewChapters` `{from,to}` | spennet repetisjonsmotoren foreslår fra | `coreChapters`, ellers 1–22 |
| `dybdeBanks` `[{key,label,sub,tip}]` | de hardkodede bankene i dybdetrening | SAM3s tre banker |
| `manual.refSections` `{formulas,patterns,coverage}` | de hardkodede id-ene `#k22`/`#k21`/`#k23` | k22 / k21 / k23 |
| `problems.topicRules` / `.typeRules` | de norske regexene i oppgaveparseren | SAM3s regler |
| `copy` `{planEyebrow,planIntro,dybdeIntro,lynFoot}` | faste SAM3-setninger i sidetoppene | SAM3s tekst |
| `copy.searchTerms` | SAM3s makrobegreper som søkeforslag | utledes av ordlisten, ellers av kapitteltitlene |
| `copy.kjerneIntro` | ingen; ny med kjernepensum | en generell tekst om å lese delene i rekkefølge |
| `wrongFactor` | den faste minusregelen (−1/3 av poengene) i flervalg | −1/3, som FIE432. FIE459 setter 0: ingen minuspoeng, og «stå over» vises ikke |
| `copy.notebooklmNotasjon` | ingen; fagets egne tegn i NotebookLM-teksten (FIE432s hakeparenteser) | ingen ekstra linjer |
| `copy.notebooklmTall` | tallformatet i NotebookLM-teksten | norsk: mellomrom som tusenskille, komma som desimaltegn. FIE402 og FIE459 setter punktum |
| `copy.modulnavn`, `copy.modulnavnKort` `{ "/ov": "Eksamensoppgaver" }` | ingen; eget navn på en modul i menyen, på siden og i mobilmenyen | standardnavnene |
| `copy.modulrekke` `["/kjerne", …]` | rekkefølgen i menygruppen | som i `NAV` |
| `copy.modulikon` `{ "/ov": "target" }` | eget ikon på en modul, når to moduler ellers får samme | ikonet i `NAV` |
| `copy.mobilnav` `["/", "/sjangre", …]` | hvilke moduler som står nederst på telefonen, i den rekkefølgen (høyst seks med utvidelsene) | `MOBILE` i `boot.js` |
| `copy.sensor` `{ fag, kort, felt, tvil, mekanisme, mekanismeKort, desimaler }` | hvem Claude retter tekstsvar som, hva akkurat den sensoren har sagt og hvor mange desimaler eksamen vil ha (`S.claude.sensor()`, brukt i eksamenssettene og `/ov`) | en vanlig sensor i faget |
| `copy.rettUtenNokkel: true` | svarfelt og tallretting i eksamenssettene uten Claude-nøkkel, se [[Eksamenssett-modulen]] | bare fasitknapp og selvvurdering uten nøkkel |
| `copy.ovIntro` | innledningen på `/ov` | «Oppgave etter oppgave i eksamensformat …» |
| `copy.sjangreIntro`, `copy.settIntro`, `copy.proveIntro` | innledningen på `/sjangre`, på fanen med ekte eksamener og på fanen Prøveeksamener | motorens tekst (prøveeksamenene nevner minuspoeng, så et fag uten bør ha sin egen) |
| `copy.notebooklmPrompt` | ingen; ferdig prompt til lydoversikten, med `{tema}` for kapitteltittelen | ingen promptknapp |
| `copy.notebooklmPrompter` `{ 14: "…" }` | ingen; egen prompt for ett kapittel, når det ikke er ett tema | `copy.notebooklmPrompt` |
| `symbolhoder: true` | store bokstaver i tabellhoder | store bokstaver. Med feltet vises de som skrevet, så σ ikke blir Σ |

> [!info] `refSections: {}` er ikke det samme som å utelate feltet
> Utelates `manual.refSections`, arver faget SAM3s `#k21`–`#k23`. Et tomt objekt
> betyr at faget uttrykkelig ikke har formelsamling eller eksamensmønstre
> (FIE459). Parseren og `tools/sjekk-manual.py` behandler det likt; før
> 24. september 2026 gjettet kontrollen seg fram til et referansekapittel.

> [!warning] `parts` og cachen
> Delinndelingen skrives inn i den bufrede pensumparsingen. Endrer du `parts` i
> manifestet, må «Last innhold på nytt» kjøres før det slår gjennom.

`candidates` prøves i tur til én svarer med noe som ser riktig ut. Det er derfor
appen fungerer både fra rot, fra `fag/<id>/`-mappa og fra mappa over.

## Hvordan faget velges

`js/picker.js`:

1. `?fag=<id>` i URL-en
2. ellers `localStorage["edu.subject"]`
3. ellers → vis velgeren

Fagbytte skjer alltid ved full sidelasting — se [[Beslutningslogg]]. Velgeren er
alltid tilgjengelig via **«Alle fag»** nederst i sidepanelet, eller fra
Konto-siden på mobil.

**Fag du har nå (25. november 2026).** Knappen «Velg fag» nederst i velgeren gjør
hvert fagkort til en bryter («Har nå» / «Skjult»). Skjulte fag forsvinner fra
listen og ligger sammenfoldet under «Skjulte fag (N)», der de fortsatt kan åpnes.
Fremdriften røres ikke. Listen ligger i `localStorage["edu.skjulteFag"]` og
gjelder bare enheten, fordi synken er per fag og velgeren ikke har noe fag.

Se [[Legge til nytt fag]] og [[SAM3 Makroøkonomi]].
