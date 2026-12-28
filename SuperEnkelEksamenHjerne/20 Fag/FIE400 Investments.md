---
tags: [fag, fie400, innhold]
oppdatert: 2026-12-29
---

# FIE400 Investments

Fag nummer seks. Id `fie400` (lagringsnøkkel, endres aldri), aksentfarge `#2251ff` på marineblå `#051c2c` (var kobber til bygg 312), logoen er en kurslinje med markør. Emnekoden er
FIE400E, og eksamen er våren 2027. **Fagteksten er på engelsk, appen rundt er norsk**, som i
[[FIE402 Corporate Finance]].

**Oppgaver først, lite å lese.** Faget har bare det som faktisk blir brukt: kort kjernepensum, sjangertrening, Kjerneoppgaver, Flyt, hele eksamensoppgaver, prøveeksamener og
podkastkilder. Spill, flashcards, quiz, dybdetrening, lang manual, søk og dagsplan er **utelatt med vilje**. De ligger
urørt i de andre fagene.

## Kursfakta

| | |
|---|---|
| Kurs | FIE400E Investments, 7,5 sp, på engelsk, A til F |
| Kursansvarlig | Våren: Elizaveta Sizova. Høsten: Francisco Santos. Kildefilene er Santos sitt høstopplegg 2026 |
| Eksamen | 4 timer digital skoleeksamen, lukket bok, formelark på to sider vedlagt. Datoen for 2027 er ikke kunngjort (tidligere: 4. mai 2023, 2. mai 2024, 20. mai 2025, 22. mai 2026) |
| Format 2026 | Fire oppgaver (25, 15, 30, 30 p). Låst PC med WISEflow og utdelt Excel-fil. Bare deler merket [EXCEL] løses der, resten med penn. Poeng bare per oppgave |
| Kilder | `../8. Semester/Investments/` (utenfor repoet). Kart over alle eksamener og hele pensum: `_claude/kart/` der |

Våreksamen er målet. Vår 2024 og vår 2026 har tre av fire oppgaver på samme form med nye tall. Fordelingen av poeng
per tema, faste spørsmålsformer og det som sjelden kommer, står i `docs/fie400-forfatterspek.md` § 12.

## Hva faget har

| Modul | Innhold | Kilde |
|---|---|---|
| Forside | Farget toppfelt med neste steg (bygg 312), så «De fire store» med én tegning per kort, så temaene som varierer og de sjeldne. Hvert tema har Les (kjernepensum), Hør (podkastkilden), Lær (sjanger) og Øv (Flyt). Nederst en rad for eksamen | `fag/fie400/data.js` (`temakart`) |
| De fire store (`/lop/<id>`) | Portefølje, Opsjoner, Obligasjonsportefølje og Aksjer med vekstprosjekter. Én side per eksamensoppgave: veien gjennom den (hvert steg kan krysses av), oppgaven del for del med oppskrift og «Øv på dette», og temaene under | `temakart.lop` i samme fil |
| Kjernepensum | kj0 til kj13, 450 til 750 ord per del, tre sjekker og en minicase | `_kjerne/kjN.js` |
| Sjangertrening | 16 stiger med 3 til 6 steg, 68 i alt (bygg 316). `kort` i hver fil velger stegene. De 76 andre ligger som valgfrie ekstra steg, særlig grunnsteg og hele eksamensoppgaver, som `/kjerne` og `/ov` alt dekker | `_sjangre/NN-<id>.js` |
| Kjerneoppgaver og Flyt | Én familie = én oppgavetype på eksamen, med nye tall hver gang. «Regn selv først» er på | `_trening/<tema>.py` |
| Eksamensoppgaver (`/ov`) | Hele oppgaver på 15 til 30 poeng med nye tall | `_ov/<pakke>.py` |
| Eksamenssett | Fire prøveeksamener og åtte tidligere eksamener, omskrevet med samme tall. Tallene rettes automatisk også uten Claude-nøkkel (`rettUtenNokkel`), og forklaringene gir du poeng selv | `_sett/NN-<id>.js`, `_svar/<id>.json` |
| Podkastkilder | Én kilde per tema, én om de fire store samlet (k14) og én om porteføljeoppgaven alene (k15), skrevet for øret, med «Kopier prompt» | `_fragmenter/kN.html` |
| Formelarket | Fast knapp nederst til høyre på alle sider, som i FIE402. På telefon ligger den i linja øverst mens du øver i Flyt og Kjerneoppgaver. Ordrett arket fra høsten 2026, pluss «i»-forklaringer og en liste over det som ikke står der | `tools/fie400-bygg-formelark.py` |

## Slik bygges det

```bash
/usr/local/bin/python3 tools/bygg-trening.py fie400 && node tools/sjekk-trening.js fie400
/usr/local/bin/python3 tools/fie400-typer.py              # antall oppgavetyper per tema inn i temakartet
/usr/local/bin/python3 tools/bygg-kjerne.py fie400 && node tools/sjekk-kjerne.js fie400
/usr/local/bin/python3 tools/bygg-sjangre.py fie400 && node tools/sjekk-sjangre.js fie400
/usr/local/bin/python3 tools/bygg-ov.py fie400
/usr/local/bin/python3 tools/bygg-sett.py fie400 && node tools/sjekk-sett.js fie400
/usr/local/bin/python3 tools/bygg-svar.py fie400 && node tools/sjekk-svar.js fie400
/usr/local/bin/python3 tools/fie400-bygg-manual.py --kilder   # manualen og .md-kopier i emnemappen
/usr/local/bin/python3 tools/fie400-bygg-formelark.py
node tools/sjekk-symboler.js fie400
node tools/sjekk-lop.js fie400                            # at alt de fire store peker på, finnes
```

> [!warning] Bruk Python 3.14
> `python3` i skallet er 3.9 og stopper på f-strenger i familiene. `/usr/local/bin/python3` virker.

## Når semesteret starter (januar 2027)

- **Formelarket.** Appen viser arket fra høsten 2026. PVGO og g = b × ROE sto på arket til og med våren 2026, men ikke på det
  nye. Sjekk hvilket ark våren 2027 får, og bygg det på nytt med `tools/fie400-bygg-formelark.py`.
- **Eksamensdatoen og kursplanen.** Rett tabellen over når datoen er kjent. Appen viser ingen nedtelling i dette faget.
- **Vektene.** Legger våren vekt på andre temaer, endres `vekt` i `data.js` og `_trening/temaer.py`.

**Ikke prøvd i ekte Excel:** formlene og Solver-oppskriftene er regnet i egen regnemotor, celle for celle.
Kontrollen av fagstoffet står i `docs/fie400-plan.md`.

## De fire store

Fire oppgaver ga 75, 80, 80 og 85 av 100 poeng på våreksamenene 2023 til 2026. Portefølje og opsjoner kom hver gang.
Obligasjonsporteføljen kom i 2023, 2024 og 2026. Aksjer med vekstprosjekter kom i 2023 og 2025. Resten (15 til 25 poeng)
har vært APT, CAPM, indeksmodellen eller korte arbitrasjespørsmål. De fire er derfor stedet å begynne, men de er ikke nok
til en A alene.

Poengene per del i `temakart.lop` er anslag, fordi eksamen bare oppgir poeng per oppgave. Endrer en ny våreksamen bildet,
rettes `poeng`, `naar` og `aar` der, teksten i `_fragmenter/k14.html` og innledningen på forsiden.

**Rett etter podkasten** (bygg 315). En av de store kan ha sin egen podkast (`kapittel`) og en runde (`runde`): én fast
oppgave per del, i samme rekkefølge som podkasten. Portefølje har begge. Runden ligger som steg to i veien, før
lesingen. Den er ferdig når alle typene er prøvd, og avbrutt midtveis tar den bare resten. Etterpå går «Øv videre» over i
vanlig Flyt, der det du bommet på, kommer først. Når de tre andre får egne podkaster, legges `kapittel` og `runde` til
der på samme måte. `tools/sjekk-lop.js` kontrollerer at id-ene finnes og at runden har én oppgave per del.

## Valg som ikke skal reverseres i vanvare

- **Ingen dagsplan.** `plan` mangler med vilje, og motoren tåler det. Forsiden er temakartet.
- **Hver familie er sitt eget «delemne»**, så «Hva mangler jeg?» viser oppgavetyper og ikke forelesninger.
- **Eksamenssettene er omskrevet.** Repoet er offentlig, så originalteksten limes aldri inn. Tallene er de samme.
- **Kjerneoppgaver** er oppgavetypene som går igjen på våreksamen (`KJERNE` i hver modul). `TOPP` er de tyngste.
- **Manualen er podkastkildene.** Den leses ikke i appen, bare kopieres eller lastes opp i NotebookLM. «Hør» på forsiden
  åpner riktig kilde (`#/notebooklm?kap=N`).
- **Ikke `/search`.** Treffene går til `#/chapter/N`, og faget har ingen lange kapitler.
- **Temavekten styrer trekket** (`FLYT.temavekt`). Vektene følger poengene på våreksamenene: porteføljer, trær, opsjoner,
  durasjon og nytte 5, aksjer 4, CAPM, APT, indeksmodell og obligasjoner 3, rentekurve og terminer 2, effisiens 1.

Se [[Moduler og visninger]], [[Eksamenssett-modulen]] og [[Fagregisteret]].
