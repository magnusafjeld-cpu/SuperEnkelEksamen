# FIE400 Investments: planen for faget (desember 2026)

Hva faget består av og hvorfor. Forfatterkravene står i `docs/fie400-forfatterspek.md`, og statusen i
`SuperEnkelEksamenHjerne/20 Fag/FIE400 Investments.md`. Arbeidsloggen ligger utenfor repoet, i
`../8. Semester/Investments/_claude/fie400-arbeidslogg.md`.

## Hva faget skal være

Oppgaver først. Kort kjernepensum som leses fort, sjangertrening, øving om og om igjen der appen finner det du bommer på
(Flyt), kjerneoppgaver, hele eksamensoppgaver, prøveeksamener og podkastkilder til NotebookLM. Ingen spill, flashcards,
quiz, dybdetrening, søk eller lang manual. De andre fagene er ikke rørt.

## Kurset

FIE400E, 7,5 sp, engelsk, A til F. Kursansvarlig våren 2027 er Elizaveta Sizova (NHHs kursside).
Høstens materiale (Francisco Santos) er kilden, fordi våreksamenene viser til de samme lysbildene.
4 timers digital skoleeksamen: Excel (Solver, ToolPak) og penn og papir, lukket bok, formelark vedlagt.
Kilder: `../8. Semester/Investments/` (utenfor repoet). Kart fra agentene: `_claude/kart/*.md` der.

## Fag-id og moduler

Id `fie400` (lagringsnøkkel, endres aldri). Moduler:

| Rute | Navn i menyen | Innhold |
|---|---|---|
| `/kjerne` | Kjernepensum | 14 korte deler (kj0 er eksamen på én side), hver 4 til 7 min |
| `/sjangre` | Sjangertrening | én stige per eksamenssjanger, 7 til 9 steg |
| `/kjernesporsmal` | Kjerneoppgaver | Flyt-motoren, bare familiene merket kjerne |
| `/flyt` | Flyt | alle oppgavetypene, nye tall hver gang, «Regn selv først» |
| `/ov` | Eksamensoppgaver | hele eksamensoppgaver med nye tall (bare ov-banken, ikke tr-kortene) |
| `/sett` | Eksamenssett | tidligere eksamener (vår først) og fire prøveeksamener |
| `/notebooklm` | NotebookLM | én podkastkilde per tema (manualen er podkastkildene) |
| (ingen `/search`) | Tatt ut 23. desember: søket går i de lange kapitlene, og dem har ikke faget | |

Dashbordet blir en temaoversikt: ett tema per rad med lenke til lesing, podkast, sjanger og Flyt, og status.
Ingen studieplan med datoer. Formelarket ligger bak den faste knappen.

## Temaene (id er lagringsnøkkel)

| Pakke | id | Navn | Kjerne | Podkast |
|---|---|---|---|---|
| pf | nytte | Utility and capital allocation | kj1 | k1 |
| pf | marko | Optimal risky portfolios | kj2 | k2 |
| pf | sim | The single-index model | kj3 | k3 |
| lik | capm | CAPM and the security market line | kj4 | k4 |
| lik | apt | APT, factor models and arbitrage | kj5 | k5 |
| lik | emh | Market efficiency and performance | kj6 | k6 |
| rente | oblig | Bills, bonds and yields | kj7 | k7 |
| rente | kurve | Yield curve and forward rates | kj8 | k8 |
| rente | durasjon | Duration, convexity and immunisation | kj9 | k9 |
| aks | aksje | Equity valuation | kj10 | k10 |
| der | opsjon | Option payoffs, strategies and parity | kj11 | k11 |
| der | tre | Binomial trees, exotic options and Black-Scholes | kj12 | k12 |
| der | forward | Forwards, futures and currency | kj13 | k13 |

## Kilder og avgrensning

Kartene over eksamener og pensum ligger i `../8. Semester/Investments/_claude/kart/`: `eksamen-var`, `eksamen-host-19-22`,
`eksamen-host-23-26`, `eksamen-12-18`, `pensum-portefolje`, `pensum-capm-apt`, `pensum-renter`, `pensum-aksjer`,
`pensum-derivater` og `excel`. Eksamener fra før 2022 er ikke lagt inn som sett, men er kilde for øvingsoppgavene.
Sjangrene: 01 allokering, 02 tangent, 03 excel, 04 indeks, 05 capm, 06 arbitrasje, 07 nullkupong, 08 kurve, 09 immunisering,
10 vekst, 11 utbytte, 12 strategi, 13 paritet, 14 tre, 15 eksotisk, 16 termin. Markedseffisiens (emh) har ingen sjanger.

## Kontrollen

Fagstoffet skrives av én og kontrolleres av en annen. Tabellen viser det som er ført så langt. Kontrolløren løser spørsmålene blindt, regner alle varianter på
nytt med egen kode og en annen metode, og prøver kjente gale metoder mot det godtatte avviket.

| Del | Omfang | Funn |
|---|---|---|
| Tidligere eksamener (8) | alle svarverdier regnet på nytt | ingen avvik fra originalene. Regnefeil i fire offisielle løsningsforslag, der sluttsvaret var riktig: høst 2022 oppgave 3 (Z_d), høst 2023 oppgave 6, høst 2024 oppgave 5 og høst 2025 oppgave 4 |
| Prøveeksamener (4) | 90 deler løst blindt | ingen gal fasit. Hint og feltnavn som røpet svaret er rettet |
| nytte, marko | 94 løst blindt, 229 tallsvar | ingen gal fasit. 29 varianter fikk nye tall fordi avrundede mellomledd ble avvist |
| sim, capm | 282 løst uavhengig | ingen gal fasit. En positiv S_P under S_M er en regnefeil |
| aksje, apt | 124 løst blindt, 267 varianter | ingen gal fasit. Ett flertydig spørsmål er presisert |
| oblig, kurve, durasjon | 413 løst uavhengig | ingen gal fasit. Gale metoder innenfor avviket er luket ut |
| Excel i marko og sim, og stigen | 113 løst blindt | ingen gal fasit. 21 avvik er utvidet for avrundede mellomledd, og to oppgaver der en gal metode ble godtatt, har nye tall. F2 og F4 er sperret på eksamen. Formlene er prøvd i egen regnemotor, ikke i ekte Excel |
| emh | 66 løst blindt | ingen gal fasit. Kursoppgang før en nyhet er «consistent with» at noen visste, ikke et bevis |
| tre | 145 regnevarianter, 84 løst blindt | ingen gal fasit. Tall der en vanlig feil ga nesten samme svar, er byttet |
| forward | 87 løst blindt | ingen gal fasit. Margin og basis har aldri vært på eksamen |
| Eksamensoppgavene (`/ov`, 12) | alle felt i alle varianter regnet på nytt | ingen gal fasit. Avvik som var for smale for avrundede mellomledd, er utvidet per variant. Ett galt beløp i et modellsvar og tekst som røpet svar i andre deler er rettet. Excel er etterlignet celle for celle, ikke kjørt |

## Bygge på nytt

`tools/bygg-trening.py`, `tools/fie400-typer.py`, `tools/bygg-kjerne.py`, `tools/bygg-sjangre.py`, `tools/bygg-ov.py`,
`tools/bygg-sett.py` og `tools/bygg-svar.py` (alle med `fie400`), `tools/fie400-bygg-manual.py --kilder` og
`tools/fie400-bygg-formelark.py`. Etterpå sjekkskriptene: `sjekk-trening`, `sjekk-kjerne`, `sjekk-sjangre`, `sjekk-svar`,
`sjekk-symboler` (med `fie400`) og `sjekk-sett` på hver fil i `_sett/`. Bruk Python 3.12 eller nyere.
