---
tags: [arkitektur, moduler, pedagogikk]
oppdatert: 2026-12-29
---

# Moduler og visninger

17 moduler + Konto. Faget kan slå av hvilke som helst via `modules` i
[[Fagregisteret]]; Dashboard er alltid med.

| Modul | Rute | Hva den gjør |
|---|---|---|
| Dashboard | `/` | Dagens økt, kjernepensum, eksamenstrening, repetisjon i dag, neste milepæl, kommende temaer. Ingen samlet fremdrift |
| Temaoversikt | `/` | Forsiden i et fag uten studieplan (`EDU_DATA.temakart`, `js/bundle-temakart.js`). Ett kort per tema med innganger til lesing, sjangre, kjerneoppgaver og Flyt. De store eksamensoppgavene står øverst med hver sin side (`/lop/:id`). Bare FIE400, se nederst |
| Studieplan | `/plan`, `/day/:n` | Dagene bygget pedagogisk: rammeverk → måling → vekst → kort sikt → repetisjon. «X av N fullført» øverst |
| Pensum | `/curriculum`, `/chapter/:num` | Kapitlene som rene artikler; marker *lest* / *forstått* / *usikker* |
| Kjernepensum | `/kjerne`, `/kjerne/:num`, `/kjerne/husk` | Det viktigste i faget på én kveld, i deler bygd rundt eksamensblokkene, med sjekker og en minicase etter hver del |
| Forelesninger | `/forelesninger`, `/forelesninger/:nr` | Én interaktiv gjennomgang per forelesning, ett steg om gangen: krok, idéer, gjett først, sant/usant, sortering og avdekking, og «Dette må du kunne» til slutt. Bare FIE459 foreløpig |
| Lynlæring | `/lyn` | 13 minispill for mobil, 2–5 min |
| Quiz | `/quiz` | Trekker fra hele pensum, blander gammelt og nytt. Flervalg, kortsvar og sant/usant (et flervalg med nøyaktig alternativene «True» og «False», som i FIE459) |
| Flashcards | `/flashcards` | Spaced repetition |
| Dybdetrening | `/dybde` | Selvrettede spørsmålsbanker |
| Oppgavebank | `/oppgaver` | Alle oppgaver med fasit, søk- og filtrerbare |
| Eksamenstrening | `/exam` | Tidligere eksamensoppgaver koblet til temaer og repetisjon |
| Sortering | `/sorter` | Raskt spill (bygg 301): et hint vises og spilleren trykker på gruppen det hører til. Motor i `js/bundle-sorter.js`, innhold i `EDU_DATA.sorter` (`{ tittel, intro, grupper, hint: [[gruppe, tekst]] }`). Tre runder: 60 sekunder, tre liv og alle hintene. Bommer kommer igjen etter tre hint. Fra bygg 302 vises fagets forklaring (tredje ledd i hintet) etter hvert svar til spilleren trykker «Neste», og klokka står imens. Rekorden lagres i `exams["sorter:<runde>"]`. I Flyt-appen står knappen «Spill» i topplinja. FIE459 bruker den til rammeverkene (`fag/fie459/sorter.js`). |
| Eksamenssett | `/sett` | Hele sett, i øvingsmodus eller på tid. Fanen «Per del» har sett fra én del av pensum, i FIE402 sortert i «Mest forventet» og «Med vri». Se [[Eksamenssett-modulen]] |
| Repetisjon | `/review` | Hva du bør repetere nå |
| Søk | `/search` | På tvers av begreper, formler, figurer, økonomer, variabler |
| Kapitteloppgaver | `/kapitteloppgaver`, `/kapitteloppgaver/:num`, `/kapitteloppgaver/:num/:oppg` | Oppgaver i fagets eksamensformat per kapittel: flervalg med fasit med en gang (FIE432) eller åpne oppgaver med løsning og sensorkriterier (FIE402) |
| Sjangertrening | `/sjangre`, `/sjangre/:id`, `/sjangre/:id/:n` | Én stige per oppgavesjanger, fra null til eksamensnivå: teori, eksempel og én flervalgsoppgave per steg. Bare FIE402 foreløpig |
| Problem sets | `/problemsett`, `/problemsett/:id`, `/problemsett/:id/:nr` | Øvingssettene fra kurset, med fire hint per delspørsmål og fasit bak en knapp. Bare FIE402 foreløpig |
| Oppgavetyper | `/oppgavetyper`, `/oppgavetyper/:kat`, `/oppgavetyper/:kat/:type`, `/oppgavetyper/:kat/:type/ov` | Alt som kan komme på eksamen, delt i de fire delene av pensum: en forklaring skritt for skritt per type, en rangering etter sannsynlighet og en øvemodus der en case løses ett steg om gangen. Bare FIE402 foreløpig |
| Eksamenstrening | `/trening` | Stor flervalgsbank i eksamensformat. Velg temaer og antall, få kort fasit med en gang og full gjennomgang på knapp. Spørsmålskortet har klassen `tr-kort`: fra 1000 px skjermbredde er det 880 px bredt med større tekst (spørsmål 20 px, alternativer 17,5 px). Tastene: 1–4 (eller A–D) svarer, W, Enter eller pil høyre går til neste spørsmål når det er besvart (W kom i bygg 260). Ved feil svar eller vist fasit åpnes den fulle gjennomgangen av seg selv (`visFull` settes i `registrer`, bygg 261); ved riktig svar er den lukket. Mobil er uendret, og quizen (`.quiz-card` uten `tr-kort`) er uendret (bygg 255, 8. desember 2026). Alternativene er nummerert 1, 2, 3 … i stedet for A–D, også i fasiten, og tastene 1–9 svarer. A–D virker fortsatt som taster (bygg 256). Avslutter du med ubesvarte spørsmål, er «Fortsett der du slapp (N igjen)» hovedknappen på resultatsiden: den fjerner `slutt` og går til første ubesvarte (bygg 257) Sjekk-runder huskes hver for seg i `trening:sjekk:<id>` med sammendrag `_sum` (antall, besvart, rett). Lenken `#/trening?sjekk=<id>` åpner den lagrede runden i stedet for å starte på nytt, sjekklisten har «Åpne» og «Start på nytt», og studieplanen viser «Ferdig: R av N riktig» og huker av oppgaven selv når alt er besvart. En ny tom runde overskriver ikke en lagret runde med svar før første svar (bygg 259) **Flyt** (bygg 268): endeløs økt der motoren velger neste spørsmål (læringskø, forfalte repetisjoner, svakeste tema), bare spørsmål med `stil` 1–3, «Jeg gjettet» (G) teller som ikke mestret, dekningskart per tema. Lenke `#/trening?flyt=1&pakker=…`. Fra bygg 274 også delemner (`sp.del`, `flyt.deler`): Flyt velger svakeste delemne i temaet, dekningskartet har «Øv mest på» og «Øv på dette» (Flyt med bare ett delemne, `o.fokus`). Fra bygg 276 er Flyt en egen modul, se raden Flyt. Se FIE459-notatet |
| Kjernespørsmål | `/kjernesporsmal` | Egen side fra bygg 283 (11. desember 2026, `renderKjerne` i bundle-trening.js). Samme motor som Flyt (`side === "kjerne"`), men bare oppgavetypene som har et spørsmål med `kjerne: 1` i banken. Fra bygg 290 teller oppgavetypen (samme `bkey` som Flyt): første gang vises det merkede spørsmålet, ved retur en annen formulering. Før bygg 290 telte hvert spørsmål for seg. Egen økt i `trening:kjerneokt` og egen svarlogg `kj:<id>` (bygg 284, Magnus' ønske): det som gjøres i Flyt og rundene, påvirker ikke Kjernespørsmål, men svar gitt i Kjernespørsmål speiles til `tr:<id>`, så Flyt tar dem med (`LP()` og `skrivLogg` i bundle-trening.js). Hurtigtastene gjelder også på `#/kjernesporsmal`. Ingen pakkevalg. Vises når faget har `/kjernesporsmal` i `modules`. I Flyt-appen (`?app=flyt`) bytter knappene «Flyt» og «Kjerne» i topplinja mellom de to. Utvalget for FIE459 står i `fag/fie459/_trening/_kjerne.json` (158 id-er): ett flervalg per kjernebegrep, ja/nei i tillegg der foreleseren la mest vekt, hennes egne åtte og seks regneoppgaver. `KJERNE` i `temaer.py`, og `bygg-trening.py` setter feltet |
| Flyt | `/flyt` | Egen side fra bygg 276 (`renderFlyt` i bundle-trening.js, samme motor og spørsmålsbank som Eksamenstrening). Økta i `trening:flytokt`, adskilt fra rundene i `trening:okt`. Vises bare når faget har `/flyt` i `modules`. Lenke `#/flyt?pakker=…`, `?temaer=…` eller `?lop=…` (se «Løp» nederst). Fra bygg 277: etter et riktig svar uten hjelp vurderer du med 1 Gjettet, 2 Usikker eller 3 Sikker (taster eller knapper), og hver går videre. Gjettet: `g: 1`, begrepet tilbake etter 4–6. Usikker: `u: 1`, `k: 0`, begrepet tilbake etter 8–12 med `rett: 1` i køen. Sikker: som før. `g` og `u` gjør spørsmålet «usikker» i `tilstand` og `ikkeMestret`. Etter feil svar vises ingen vurdering, og 1–3 gjør ingenting. Vanlige runder har fortsatt «Jeg gjettet» (G). Fra bygg 278 regner Flyt per begrep (`bkey` = tema + begrep): siste svar på en av formuleringene avgjør om begrepet sitter (`sisteSvar`, `begrepTilstand`), rekken `k` følger begrepet, et mestret begrep holdes unna med alle formuleringene, og repetisjon, «igjen» og hull tar en formulering du ikke har sett (`annenFormulering`). Nye begreper trekkes likt per begrep. Tallene i Flyt er begreper, ikke spørsmål, men heter «oppgavetyper» i appen (Magnus' ord: ett begrep er én oppgavetype med flere formuleringer). «Hull» er bare bommede begreper; usikre, gjettede og riktige med hjelp heter «usikre» (Magnus ville ikke ha usikker kalt hull). Køen husker grunnen (`grunn`), så teksten over spørsmålet sier om det kommer igjen fordi du bommet, var usikker, gjettet eller brukte hjelp. **Egen hjemskjermapp (bygg 279):** `?fag=<id>&app=flyt` gir klassen `flyt-app` på `<html>` (inline-skript i head i index.html), tittel og ikon «Flyt» (`ikon/flyt-180.png`, `flyt-512.png`) og manifestet `flyt.webmanifest` (start `?fag=fie459&app=flyt#/flyt`). Da skjules sidepanel og bunnmeny, topplinja har bare merket (går til Flyt) og Konto, og `/` og ukjente ruter sender til `#/flyt` (`flytApp()` i boot.js). Flyt-siden viser en lenke «Flyt uten meny» med forklaring når den ikke er i app-modus. iOS gir hjemskjermappen egen lagring, så Magnus må logge inn i appen én gang for at fremdriften synkes. **Uten skrolling i appen (bygg 280):** Magnus ville trykke seg gjennom uten å skrolle. Kortet får klassen `tr-flyt` og tilstanden `tr-ubesvart`, `tr-rett` eller `tr-feil`. I app-modus skjules tallene (`tr-flyttall`), temalinja (`tr-meta`), grunnen og Forrige/Avslutt (`tr-nav`) bak knappen «Mer» (`visMer`, klassen `vis-mer`), tastaturlinja og Spør Claude er borte, og ved riktig svar skjules de gale alternativene. `flytLås()` legger `tr-laas` på `<html>` (ingen skrolling) når kortet får plass og verken feil svar, full gjennomgang, hjelp eller «Mer» er åpen. Ved feil svar kan du skrolle, og Neste-raden står fast nederst |
| Øv uten stopp | `/ov` | Én oppgave om gangen uten oppsett, styrt av repetisjon som Anki (FSRS). Hver deloppgave er et kort, og når det kommer tilbake, får du nye tall. Bare FIE402 foreløpig, se under |
| Sjekkliste | `/sjekkliste` | Alt som kan komme på eksamen, punkt for punkt, merket ✓ (kan) eller ? (usikker), med testmodus og liste over usikre punkter. Bare FIE432, se under |
| NotebookLM | `/notebooklm` | Pensum som ren tekst, ett kapittel per kilde, med kopiknapp — se under |
| Konto | `/konto` | Innlogging, synkstatus, «Nullstill fremdrift» og «Last innhold på nytt» |

Sidepanelet grupperer dem som *Studieløp* / *Øving* / *Verktøy*. Mobilnavigasjonen
nederst viser seks: Hjem, Lyn, Plan, Quiz, Kort, Dybde. Konto-knappen ligger i
topplinja — på mobil er sidepanelet skjult, og da ville Konto vært uten inngang.

**Merker** i navigasjonen: antall forfalte flashcards, «må øve»-tellingen fra
dybdetrening, antall høyprioriterte repetisjonsforslag, og ⚡ hvis dagens lynøkt
ikke er tatt.

## Kapitteloppgaver — eksamensformatet, ett kapittel om gangen

`/kapitteloppgaver` gir et lite sett flervalgsoppgaver per kapittel, å ta rett
etter lesingen. Fire alternativer, ett riktig, og **minuspoeng for feil**: rett
gir full poengsum, galt gir `wrongFactor` × poengsummen (standard −1/3, altså
3 og −1), ubesvart gir 0.

**Hvorfor dette ikke er quizen om igjen.** Quizen trekker fra hele pensum og
sjekker om du husker. Dette sjekker om du kan *regne*, på ett kapittel, mens det
fortsatt er ferskt: flertrinns oppgaver med tall, der de tre gale alternativene
er laget av hver sin konkrete feil.

**Minuspoengene er poenget.** Fra 2026 koster et feil svar. Å la et alternativ
stå blankt er derfor en ekte strategi, og settet må trene den: et valgt
alternativ kan velges bort igjen, resultatet teller ubesvarte for seg, og
resultatkortet viser hva samme besvarelse ville gitt uten minuspoeng.

Datamodellen ligger i `EDU_DATA.chapterTasks`, med kapittelnummer som nøkkel:

```js
window.EDU_DATA.chapterTasks[5] = {
  minutes: 25,
  tasks: [{
    id: "k5-1",              // lagringsnøkkel — må aldri endres
    topic: "Skjerming", points: 3,
    body: "<p>…</p>",        // HTML
    options: ["…", "…", "…", "…"],   // nøyaktig fire
    answer: 2,
    solution: "<p><b>Steg 1 — …</b> …</p>",
    traps: [ "…", "…", null, "…" ],  // parallelt med options, null på fasiten
  }],
};
```

`traps` er den viktigste delen og den som skiller modulen fra en vanlig quiz:
én setning per galt alternativ som sier hvilken konkret feil alternativet er
laget av. Uten den lærer et galt svar deg ingenting.

**Én oppgave om gangen.** `/kapitteloppgaver/:num` er en velger: hver oppgave
med tema, poeng og status (ikke startet, løsning åpnet, vurdert, eller riktig og
galt for flervalg). Selve oppgaven løses på `/kapitteloppgaver/:num/:oppg`
(1-basert), med forrige og neste og «oppgave 2 av 4» øverst. Før lå alle
oppgavene under hverandre, og da var det vanskelig å se hvilken man var på.
Resultatkortet ligger på velgeren når settet er ferdig.

Settet vises tre steder: i menyen under Øving, som liste over alle kapitler, og
som **et kort nederst på selve kapittelsiden** — oppgavene skal tas rett etter
lesingen, og da må de ligge der kapitlet slutter, ikke bare i en meny brukeren
må huske å oppsøke.

### Eksamensvekt i hele appen

Fag med `examWeights` i manifestet får fem prikker ved hvert kapittel i pensum,
i studieplanens kapittelrader, i kapitteloppgavene, i kjernepensum (tyngste
kapittel per del) og i NotebookLM, der de sier hvilke kapitler som er verdt å
legge inn som kilde først (lagt til 28. september 2026). På kapittelsiden står
vekten og begrunnelsen som tekst, fordi mobil ikke har hover. `examWeightsNote`
i manifestet er forklaringen som vises over prikkene. Den er fagspesifikk, fordi
FIE402 vekter mot sensor og FIE432 mot flervalgsæraen. Hjelperen er
`S.u.vektmerke(num)`.

**Repetisjonsmotoren bruker vekten** når den finnes: vekt 5 gir +32, 4 gir +22,
3 gir +12 og 2 gir +4, og vekt 4–5 gir grunnen «Tungt på eksamen». Fag uten
vekter bruker fortsatt frekvensen fra koblede eksamensoppgaver (fallgruve 7u).

### Åpen oppgavetype

FIE402 eksamineres som åpne oppgaver, så en oppgave med `open: true` har ingen
`options`, `answer` eller `traps`. Den har i stedet `solution` og minst to
`criteria` i ren tekst. Du skriver svaret, åpner løsningen og gir deg selv poeng
i fire trinn av maks. Svaret lagres som `{ svar, score }` under oppgavens id, der
`score` er `null` til du har vurdert deg selv. Er *alle* settene i faget åpne,
bytter listevisningen introtekst, fordi én felles tekst ville vært feil for det
ene faget.

**Løsningen åpnes én deloppgave om gangen.** Etter «Vis løsningen» ser du bare
(a), og «Vis (b)» åpner neste, så du kan rette hver del før du ser den neste.
Kriteriene og poenggivingen kommer først når alt er vist; «Vis hele løsningen»
hopper dit. «Angre (b)» skjuler bare den siste delen som ble vist, også etter
«Vis hele», så lenge du ikke har gitt deg poeng. «Nullstill oppgaven» fjerner
svar, løsning og poeng. Motoren deler løsnings-HTML-en ved avsnitt som *begynner* med fet
«(a)», «(b)» … **i rekkefølge**. «(a)(ii)» er fortsatt (a), og et romertall som
«(i)» inne i (c) starter ingen ny del. Tekst før (a) følger (a). Derfor må hver
deloppgave i en løsning åpne med `<p><b>(x) …` — ellers slås den sammen med
forrige. Hvor langt du har klikket, huskes bare i minnet; en oppgave du har gitt
deg poeng på, vises hel.

To ting motoren gjør som innholdet ikke skal tenke på:

- **Tabeller pakkes i en rullboks** ved visning, med `S.u.rullTabeller()`, samme
  hjelper som kapittelvisningen bruker. Uten den kunne en løsningstabell med
  sju kolonner dra hele siden sidelengs på telefon (fallgruve 7i).
- **«Besvart» teller bare oppgaver som finnes nå.** Fjernes en oppgave eller får
  den ny id, blir det gamle svaret liggende i lagringen. Da sto kapitlet som
  påbegynt uten at noen av dagens oppgaver var besvart (fallgruve 7s). En
  oppgave som skrives om, får derfor ny id i stedet for å arve den gamle.

Kapitlene skrives hver for seg i `fag/<id>/_kapoppg/kN.js` og settes sammen med
`python3 tools/bygg-kapoppgaver.py <fag>`. Kontrolleres med
`node tools/sjekk-kapitteloppgaver.js <fag>`.

**Hvor mange oppgaver et kapittel skal ha, følger eksamensvekten.** Kontrollen
advarer når et kapittel har færre enn målet for vekten sin. Standardmålet er
5/3/3/2/1 for vekt 5 til 1, laget for lange åpne oppgaver som i FIE402, og et
kapittel kan også innfri det med poeng. Et fag med korte flervalgsoppgaver setter
`kapoppgPerVekt` i manifestet. FIE432 har `{ 5: 20, 4: 15, 3: 10, 2: 8, 1: 6 }`,
og der teller bare antallet, siden alle oppgavene er på 3 poeng.

**En oppgave kan ikke vise til en annen.** Kontrollen avviser «som over»,
«forrige oppgave», «samme marked som», «as above» og lignende, fordi oppgavene
vises én om gangen (fallgruve 7v). Hver oppgave gjentar tallene den trenger.

> [!warning] Fasitposisjonen styres på forhånd, ikke i etterkant
> Fallgruve 7c gjelder her mer enn noe annet sted, fordi dette *er*
> eksamensformatet. Da FIE402s drill ble skrevet av parallelle agenter, endte
> 161 av 246 riktige svar på indeks 1. Derfor får hver agent en **pålagt** liste
> over hvilket alternativ fasiten skal ligge på i hver oppgave, trukket fra en
> fast seed så fordelingen er jevn globalt og variert innad i kapitlet.
> Kontrollen avviser settet hvis fordelingen likevel skjever mer enn 35 %.

> [!info] Fire alternativer er ikke kosmetikk
> Kontrollen krever nøyaktig fire. Med tre er forventet verdi av blindt gjett
> +0,33 i stedet for 0, og hele gjettestrategien kapittel 19 lærer bort, blir
> feil.

## Sjangertrening: én oppgavetype fra null til eksamen

Magnus ba om den 22. oktober 2026, etter et opplegg han likte i FIE432: dele
eksamensoppgavene i sjangre og lage et fullt opplegg per sjanger som starter som om
han ikke kan noe og ender der han kan svare på nesten alle oppgaver i sjangeren.

**Hvert steg har samme form:** kort teori om ett nytt begrep, et lite talleksempel med
pene tall og én flervalgsoppgave med fire alternativer. Etter svaret: riktig eller
galt, utregningen steg for steg, en kontroll og hvilken typisk feil hvert galt
alternativ er laget av. Stigen er 10–14 steg; de siste er bygd som de virkelige
eksamensoppgavene i sjangeren, med nye tall.

**Ingen minuspoeng og ingen «stå over».** Et galt svar kan prøves på nytt, men det
første svaret huskes (`forste`), så stigen skiller «riktig» fra «riktig etter nytt
forsøk». Lagring per steg: `exams["sg:<steg-id>"] = { v, forste, t }`.

**Tre sider:** sjangrene etter eksamensvekt, stigen i én sjanger med status per steg og
«Fortsett med steg n», og ett steg per side med prikker for hele stigen øverst.
Tastatur: A–D eller 1–4 svarer, N/→ og P/← blar.

Motoren er `js/bundle-sjangre.js`, dataene `EDU_DATA.sjangre`, bygget fra
`fag/<fag>/_sjangre/NN-<id>.js` med `python3 tools/bygg-sjangre.py <fag>` og kontrollert med
`node tools/sjekk-sjangre.js <fag>`. Fasitposisjonene er trukket på forhånd
(`_sjangre/fasitplan.json`). Spesifikasjonen er `docs/fie402-sjanger-spek.md`.

**FIE432 fikk samme modul samme dag**, på norsk (`docs/fie432-sjanger-spek.md`). Kontrollen
sjekker komma foran både «and» og «og».

**Publiserte stiger kortes ned uten å miste svar.** Da FIE402 ble kortet ned fra 14 til
9–11 steg (96 i alt), beholdt hvert uendret steg id-en sin, og kuttede steg forsvant. Et
steg som slås sammen eller skrives om slik at oppgaven eller fasiten endres, får neste
ledige nummer. Id-ene står derfor ikke i rekkefølge i stigen, og fasitplanen er nummerert
etter id-nummeret, ikke plassen. Kontrollen godtar det. I praksis ble det bare kutt og
flytting av teori; ingen steg trengte ny id.

**Antall steg følger sjangeren, ikke et fast tall.** Magnus ba om det etter at alle
FIE402-stigene fikk 14 steg (briefen sa 10–14). Retningen er færre: typisk 8–12, større
hopp der begrepet er lett. Kontrollen varsler bare over 16.

**Lengdesjekken gjelder bare utsagnsalternativer.** Første versjon telte også
tallalternativer, og telte uavgjort som «fasiten er lengst». En agent holdt derfor
riktige prosenter ensifret, og «det tosifrede er aldri riktig» ble en ny avsløring.
Nå teller bare et utsagnsalternativ som er strengt lengst.

**Seksjoner med korte stiger (22. november 2026).** Magnus slet med del 3 i FIE402 og ba om
korte stiger per oppgavetype nederst på siden. En sjanger med `seksjon: "<id>"` står ikke i
hovedlista, men i en egen seksjon under den, beskrevet i `_sjangre/seksjoner.json` (bygget inn
som `EDU_DATA.sjangerSeksjoner`), gruppert etter `emne` med en liten overskrift når emnet
skifter. `symboler: "<sjanger>"` lar en kort stige låne symbolbetydningene til en lang stige;
uten feltet brukes `sg-<egen id>`. Kontrollen godtar 3–8 steg i en seksjon og feiler på en
seksjon som ikke står i `seksjoner.json`. Lagring og id-regler er de samme som før.

## Oppgavetyper: de fire delene, forklaring og øvemodus

`/oppgavetyper` (4. desember 2026, bygd om 5. desember) er laget for å gå gjennom alt som kan
komme og være sikker på at framgangsmåten sitter. Motoren er `js/bundle-oppgavetyper.js`,
dataene `EDU_DATA.oppgavetyper`. For FIE402 setter `fag/fie402/oppgavetyper.js` opp rammen og
`oppgavetyper-del1.js` til `-del4.js` legger inn hver sin del i `kategorier`.

Oppsettet følger podkastkilden «exam playbook»: pensum er delt i fire deler og teorioppgavene
ligger i den delen de hører til (feltet `teori: true`). Forsiden har tre faner: «De fire
delene», «Mest sannsynlig først» (alle typene sortert på `sanns`, med et filter som skjuler dem
som er merket «Kan») og «Øvemodus». En del viser typene som en liste. Hver type har sin egen
side med faste deler: slik kjenner du den igjen, skritt for skritt (`steg: [[tittel,
forklaring]]`), et lite eksempel, fellene, setningen du skriver (på engelsk), et sannsynlig
tilleggsspørsmål (`hale`) og lenker til hele oppgaver av typen.

Øvemodus (`/oppgavetyper/:kat/:type/ov`): hver type har en `case` med tekst, oppgave og steg
(`[[tittel, utregning]]`). Appen viser casen og spør «Hva er det første du gjør?». Du tenker,
trykker «Vis steget» og svarer «Ja» eller «Nei» på om du hadde rett. Slik går du videre til
hele oppgaven er løst. Stegene du er ferdig med blir stående over, og fra steg 2 kan casen åpnes
på nytt i det aktive kortet. Til slutt vises antall steg rett, stegene du bommet på og setningen.
Fanen «Øvemodus» foreslår den mest sannsynlige typen du ikke har klart uten feil.

Lagring per type: `exams["ot:<typeId>"] = { s: "kan" | "ov" | "", t, ov: { n, r, av, feil, t } }`.
`s` settes for hånd på forklaringssiden og automatisk etter en øving: «Kan» når alle steg var
rett, ellers «Må øves». `ov` holder antall gjennomføringer, steg rett sist, antall steg og
indeksene du bommet på. Øktene holdes i minnet per type, så en omtegning ikke nullstiller
fremdriften. Typenes id er lagringsnøkler og må ikke endres.

Tallene i casene er kontrollregnet i `fag/fie402/_oppgavetyper/case_regn.py`. Endres en case,
må skriptet oppdateres og kjøres. Rangeringen er ikke en egen liste: den sorterer typene på
`sanns`. Tallene kommer fra `docs/fie402-prediksjon.md` § 1 og § 2 og gjennomgangen 2. desember.
Endres en sannsynlighet der, må den endres i datafilene også.

## Problem sets: øvingssettene fra kurset, med hintstige

`/problemsett` viser settene kurset deler ut underveis (FIE402 Problem Set 1 er
det første). Motoren er `js/bundle-problemsett.js`, dataene
`EDU_DATA.problemsett` (for FIE402 i `fag/fie402/problemsett.js`).

**Hintstigen.** Hvert delspørsmål har fire hint som blir gradvis mer konkrete:
retning, verktøy, oppsett og til slutt oppskriften uten tall. Ett trykk viser
neste trinn, «Skjul hint» starter på nytt. Fasiten ligger i en egen
`<details>` under. Poenget er å komme seg videre i en oppgave du står fast i
uten å se fasiten for tidlig. Navnene på trinnene kan settes per sett
(`trinn`).

**Tre sider.** Oversikten over settene, ett sett med alle oppgavene (filter på
stjernene: tutorial, forelesning, egen trening) og én oppgave om gangen med
forrige og neste. Filteret gjelder også når du blar, så «neste» er neste
oppgave av samme slag.

**Ferdig per delspørsmål.** «Marker som ferdig» står ved fasiten på hvert
delspørsmål, så du markerer delen når du har sjekket svaret. Øverst i oppgaven
står «2 av 4 ferdig», og oppgaven er ferdig når alle delene er det.

**Lagring per oppgave:** `exams["ps:<settId>:<nr>"] = { ferdig, deler: { a: 1 },
hint: { a: 2 }, fasit: { a: 1 }, t }`. `ferdig` er true når alle delene er
ferdige og gir framdriften. Eldre lagring med bare `ferdig` regnes som at alle
delene er ferdige. Hintnivået og åpnet fasit huskes. Én nøkkel per oppgave, så
to enheter ikke overskriver hverandres oppgaver i synken.

**Retting som i Eksamenssett** (fra 25. november 2026). Magnus ba om at problem
settene skulle rettes «på samme måte» som eksamenssettene. Med API-nøkkel og svar-data
står svarfeltene under hintene, med «Rett a)», tall rettet automatisk, tekst rettet av
Claude Opus 5.5 mot fasiten og kriteriene, «Rett a) på nytt», følgefeilsjekk og
«⚐ Usikker». Fasiten (`<details>`) står lukket når svaret er riktig og åpen ellers, til
du åpner eller lukker den selv; valget gjelder bare den rettingen det ble satt for.
«Kopier det jeg ikke kunne» står nederst i oppgaven og i settet, med «Fra Problem sets»
i teksten. «Vis fasit» virker fortsatt uten retting. «Marker som ferdig» er uendret.

Rettingen er ikke kopiert: `bundle-sett.js` eksporterer den som
`S.views.sett.retting`. `settAv(ps)` bygger problem settet om til et sett i samme
form (delspørsmål som deloppgave, fasit som løsning). Lagringen er Eksamenssett-modulens,
under settets id: `"ps1-e3"` (`inn`, `rett`, `score`) og `"ps1-u3-a"` (usikker). Id-ene
`ps1` til `ps4`, `ha1` og `ha2` må derfor ikke brukes av et eksamenssett. Svar-dataene ligger i
`fag/fie402/_svar/ps1.json` til `ps4.json` (og `ha1.json`, `ha2.json` for innleveringene) og bygges inn i `svar.js`. Problem sets har
ikke poeng, så de kommer fra dataene: 1 per tall, 2 for tekst og `tallPoeng + 2` for
blandet. Tekstdelene har egne `kriterier`. Se `docs/fie402-svar-spek.md`.

**Formelarket** er ikke en del av settet. FIE402 har allerede eksamensarket
bak knappen nederst til høyre på alle sider (se under).

**Nytt sett:** legg et objekt til i `EDU_DATA.problemsett` med ny `id` og
`nr`. Id-en og oppgavenes `nr` er lagringsnøkler og må aldri endres. Tekster
med HTML ligger som malstrenger; `.calc` er et utregningsfelt i fast bredde, og
`.f` en formel i teksten.

## Kjernepensum — det viktigste på én kveld

`/kjerne` er en kort lesevei ved siden av den fulle manualen. Magnus ba om den
28. september 2026: noe man kan lese på kort tid og da ha god forståelse av det
som kommer på eksamen, enten før man prøver seg på eksamensoppgaver selv, eller
når det er kort tid igjen. **Det er greit å ikke kunne hele pensum etterpå,
men ikke å mangle noe sentralt.** Den avveiningen er hele jobben.

**Delene følger eksamensblokkene, ikke kapitlene.** FIE402s del 4 (WACC, APV og
FTE) kondenserer k2 og k17–k20, fordi eksamen spør om dem som én oppgave. Hver
del viser til kapitlene den korter ned, som lenker øverst på siden.

**Teksten er en nedkorting av manualen, ikke nytt stoff** (se
[[Beslutningslogg]]). Eksemplene i teksten er ofte manualens egne, med de
kontrollerte tallene. Minicasene har nye tall, så de tester og ikke gjenkjenner.

**Hver del starter med «Kort fortalt»** («In short» i FIE402): en boks med
fire til sju enkle setninger om hva delen handler om, før `lead-in` med
eksamensstatistikken. Magnus ba om den 7. oktober 2026, for at man ikke skal starte
helt fra null på det man leser. Den er `<div class="callout kort">`, og
`tools/sjekk-kjerne.js` krever nøyaktig én, først i teksten (ikke i del 0, som selv er
oversikten).

Hver del har tre ting etter teksten:

| Del | Hva | Lagring |
|---|---|---|
| Sjekker | 2–4 flervalg med forklaring, fasit med en gang. Tester forståelse, ikke pugg: retning på en feil, hvilken rente, hva som skjer med kursen | `sjekk: { <id>: indeks }` |
| Minicase | En kort oppgave i **fagets eksamensform**, ~10 min. Åpen i FIE402: 2–3 deloppgaver, skriv svaret, åpne løsningen del for del, gi deg selv poeng. Flervalg i FIE432: felles oppgavetekst og tre ledd med fire alternativer, +3/−1/0, «stå over» og fellene | `valg: { <id>: { svar, score } }` eller `valg: { <ledd-id>: indeks \| −1 }` |
| «Must know»-boksen | Nøyaktig én `<div class="callout tip husk">` sist i teksten, 3–5 punkter. Del 0 har også én, med de fem sjekkene, så hovedpunktsiden definerer dem | — |

Alt ligger under `state.exams["kjerne-<del-id>"]`, sammen med `lest`. En del er
**ferdig** når den er markert lest, sjekkene er besvart og minicasen er vurdert.

**`/kjerne/husk` samler alle «Must know»-boksene** på én side, som et
timinutters ark til siste dag. Derfor må hvert punkt stå på egne ben.

**Tidsestimatet regnes, ikke skrives**: 110 ord i minuttet for teksten, ett
minutt per sjekk, og minicasens egne minutter. Samme tall står i motoren og i
kontrollen, så de sier det samme.

**Henvisninger:** «k17» i teksten blir en lenke til kapitlet og «kj4» en lenke
til delen, begge med tittelen synlig. Leseren av kjernepensum har ofte ikke
vært i manualen, så koden alene sier ingenting.

Mobilnavigasjonen har ikke plass, så **dashbordet har et eget kort** som peker
på neste del som ikke er ferdig.

**Minicasen følger eksamensformen, og motoren har begge.** `case` med
`open: true` er den åpne formen; `case` med `ledd: [...]` er flervalgsformen,
der hvert ledd har samme felt som en flervalgs-kapitteloppgave (`options`,
`answer`, `traps`, `solution`, `points`). Delens status regner minuspoengene
selv, så «minicase −1/9» er et mulig resultat, og «Ta minicasen på nytt» fjerner
bare leddene.

Motoren lånte begge formene fra kapitteloppgavene i stedet for å skrive dem på
nytt: `S.views.kapitteloppgaver.åpenOppgave(nøkkel, oppgave)` og
`S.views.kapitteloppgaver.flervalg(nøkkel, oppgave)`. En nøkkel som begynner med
en bokstav («kjerne-kj3»), brukes som den er; et kapittelnummer blir
«kapoppg-N» som før. Minuspoengregelen er dermed den samme i begge moduler.

Data i `EDU_DATA.kjerne`, bygget fra `fag/<id>/_kjerne/kjN.js` med
`python3 tools/bygg-kjerne.py <fag>` og kontrollert med
`node tools/sjekk-kjerne.js <fag>`. Kontrollen tar også enkeltfragmenter, og
sjekker fasitposisjonene mot `_kjerne/fasitplan.json` (fallgruve 7c).
Forfatterspesifikasjonene er `docs/fie402-kjerne-spek.md` (åpen minicase, engelsk),
`docs/fie432-kjerne-spek.md` (flervalgsminicase, norsk) og
`docs/fie459-kjerne-spek.md` (flervalg og sant/usant, engelsk).

**FIE459 (21. oktober 2026)** har åtte deler og rundt 7 800 ord. Eksamen er flervalg
og sant/usant, så minicasen har to flervalgsledd og ett sant/usant-ledd
(`options: ["True", "False"]`). Kontrollen godtar sant/usant i sjekker og ledd og
måler balansen sanne/usanne for seg. Ingenting i kildene sier at eksamen gir
minuspoeng, så manifestet setter `wrongFactor: 0`: feil svar gir 0, «stå over»
skjules, og introen sier «svar på alt». Regelen bor i kapitteloppgavenes `fagWf()`,
som kjernepensum låner, så FIE432 er uendret.

### Symbolene i formlene

I kjernepensum har hvert symbol i formellinjene (`.formula .eq`) en svak prikket
understrek. Musepeker over viser hva det står for; på telefon gjør et trykk det
samme. Magnus ba om det 8. oktober 2026 for FIE402, og dagen etter for FIE432.

Motoren er `js/bundle-symboler.js`, og innholdet er `fag/<fag>/symboler.js`
(`EDU_DATA.symboler`). Teksten i delene er urørt: motoren finner symbolene når
delen tegnes. Et symbol er en bokstavgruppe med senket og hevet skrift rett
etter, som nøkkelen «r_U» eller «V^L_t». Oppslaget prøver full form, så uten
senket, så uten hevet, så grunnformen, så «FCF» dekker FCF_1 og FCF_t.

**Samme bokstav betyr ulike ting i ulike deler.** C er en kjøpsopsjon i kj7, en
kontantstrøm i kj9 og en kostnad i kj11; T er løpetid i kj7 og målselskapet i kj10.
Derfor har ordlisten `deler.<id>` som slås opp før `alle`. «E[» er E foran en
hakeparentes, altså forventningen og ikke egenkapitalen; «E(» og «U(» er det
samme med vanlig parentes, som FIE432 bruker (E(r<sub>p</sub>), U(W)).

**Norske formler har ord, og ordene har æ, ø og å.** Første versjon kjente bare
A–Z, så «lån» ble til «l» og «n», og «n» kunne fått forklaringen «antall
terminer». Bokstavklassen har nå æøå, og en kombinerende strek hører til
bokstaven (t̄ er ett symbol). FIE432s ordliste har derfor en lang `ikke`-liste med
ordene i formlene («bunnfradrag», «skattesats»), og egne betydninger per del der
bokstavene kolliderer: B er bunnfradraget i kj1 og kj3, men pensjonsbeholdningen
i kj9; L er et lån i kj6 og kj10 og et tap i kj11.

`node tools/sjekk-symboler.js <fag>` leser formlene likt med motoren og gir FEIL
for alt i en formel som verken er forklart eller står i `ikke` (vanlige ord som
«max» og «payoff»). `--liste` viser hva hvert symbol forklares med i hver del,
`--bare <del-id>` sjekker én del, og `--ekstra utkast.json` fletter inn et utkast
så flere kan skrive forklaringer parallelt. Endrer du en formel, kjør den.

**Sjangertreningen og formelarket (22. oktober 2026).** Magnus ba om å kunne holde
over tegn også der. I kjernepensum merkes fortsatt bare formellinjene. I
sjangertreningen merkes hele steget med `merk(rot, "sg-<sjanger>", { overalt: true })`:
alt i formellinjene, men i løpende tekst bare det som sikkert er et symbol (senket
eller hevet skrift, gresk bokstav, forkortelse med store bokstaver, E[, eller en
enkelt bokstav med et regnetegn rett ved siden av). Ellers ville «A firm» og «I» fått
forklaringer. «(d)» som deloppgave merkes ikke. Svaralternativene står i knapper og
merkes aldri, for et trykk på symbolet ville også valgt alternativet.

Hver sjanger har egne betydninger (`deler.sg-<id>`), fordi bokstavene skifter mening:
S er aksjekursen i opsjoner og synergiene i fusjoner, K innløsningskursen i opsjoner og
pålydende i agentproblemet. Formelarket har `deler.formelark` (formeldelen av hver rad,
uten navnet) og `deler.formelark-liste` (lista «Står ikke på arket», der C og P er
opsjoner). Nøkler med senket skrift skiller betydninger på samme ark: C alene er
kontantstrømmen, C_u opsjonsverdien i opptilstanden.

## Forelesninger: det du må kunne, steg for steg (19. november 2026)

Magnus fikk lite ut av å se forelesningsopptakene i FIE459 og ba om «en del i
appen som går igjennom hva jeg må kunne fra de forskjellige forelesningene på en
engasjerende måte». `/forelesninger` (`js/bundle-forelesninger.js`) gir én kort
gjennomgang per forelesning, 8–10 minutter, i forelesningens egen rekkefølge.

**Ett steg om gangen**, med en segmentert fremdriftslinje øverst (et segment per
steg, grønt eller rødt når en oppgave er besvart, og et gult mål-segment for
oppsummeringen). Piltastene blar. Stegtypene:

| Type | Hva skjer |
|---|---|
| `krok` | Åpningen: et spørsmål eller et funn som gjør det verdt å fortsette |
| `ide` | Én idé, 40–90 ord, med valgfri «Husk:»-linje |
| `felle` | En vanlig misforståelse, med rød kant |
| `gjett` | Flervalg før forklaringen. Valget låses, fella for det valgte og forklaringen vises |
| `sant` | Sant eller usant, så forklaringen |
| `sorter` | 4–8 kort i 2–3 grupper, «Sjekk», riktig gruppe markeres |
| `avdekk` | Et rammeverk som avdekkes rad for rad |

Oppgavesteg som ikke er besvart, gir «Hopp over» i stedet for «Neste». Sluttskjermen
viser poeng på første forsøk, «Dette må du kunne», snarveier tilbake til stegene du
bommet på, og knapper til neste forelesning, kapitlet og quizen.

**Alternativene stokkes fast per steg-id** (FNV-hash og xorshift), både i `gjett` og
kortene i `sorter`. Da kan ikke skribentenes vane med å legge fasiten på B slå
gjennom (fallgruve 7c), men forklaringene må vise til innholdet, aldri til en
bokstav. `tools/sjekk-forelesninger.js` stopper bokstavhenvisninger, «all of the
above», feller som siterer fasiten, tankestrek og komma før «and»/«og», og måler
hvor ofte fasiten er det lengste alternativet (fallgruve 7y).

Lagring per forelesning: `exams["fl:<nr>"] = { steg, svar: { <steg-id>: { v, ok } }, ferdig, beste: { r, n }, t }`.
Første forsøk teller. «Ta den på nytt» nullstiller svar og steg, men beholder
`ferdig` og beste resultat.

Data lastes først når modulen åpnes (`lazy["/forelesninger"]`). Forelesningene
skrives som fragmenter i `fag/<fag>/_forelesninger/fN.js` og settes sammen med
`python3 tools/bygg-forelesninger.py <fag>`. Spesifikasjonen for FIE459 er
`docs/fie459-forelesninger-spek.md`.

## Sjekkliste: finn hullene når du kan nesten alt

`/sjekkliste`, `js/bundle-sjekkliste.js`. Magnus ba om den 6. november 2026, seks
dager før FIE432-eksamen: han fikk nesten alt riktig på prøveeksamenene og ville
vite at han kunne *alt*. «Hvert del bør ha det viktigste først også mulighet til å
utvide for mer info.»

**Innholdet.** `fag/fie432/sjekkliste.js` (`EDU_DATA.sjekkliste`, 854 punkter i 110
temaer) er laget av seks agenter fra hele Canvas-eksporten: forelesning 1–11,
Kvadsheim, Næss, pensumartiklene og alle eksamener 2016–2025. Hvert punkt er én
ferdighet («Regne ut …») med `kort` svar, `mer` (forklaring, talleksempel, felle),
`kilder` og `eksamen` (hvor det er testet), og nivå kjerne, viktig eller detalj.
Temaene grupperes per forelesning, sortert på eksamensvekt, og punktene på nivå.
Kilden er `fag/privat-sjekkliste/_kilde/` (A–F.json og `bygg.py`), som er
gitignorert fordi den også har fasiten til kursgodkjenningen. `bygg.py` skriver
den åpne datafila, den private utvidelsen og en frittstående HTML-utgave i
emnemappen.

**Kursgodkjenningen er privat.** Kurset deler ikke ut fasit til MC-testen, så den
åpne datafila har ingen setninger om den (`bygg.py` renser dem og stopper hvis noe
er igjen). Seksjonen med alle 20 svarene ligger i den private utvidelsen
`privat-sjekkliste`, som legger den i `EDU_DATA.sjekklisteTillegg`.

**Visningen.** Fremdrift totalt og per forelesning (trykk for å hoppe dit), søk,
filter på status, nivå og «Testet på eksamen», testmodus (svaret skjult til du har
svart), «Tilfeldig punkt» (et du ikke har merket) og «Usikre punkter» (en liste å
lime inn hos Claude). «Mer» tegnes først når det åpnes. Datafila er nesten 0,8 MB
og står i `manifest.lazy`, som eksamenstreningen. Lagring: `exams["skl:<id>"]` og
`exams["skl:valg"]` (se [[Datamodell og lagring]]).

## Øv uten stopp: oppgave etter oppgave med repetisjon (22. november 2026)

`/ov`, `js/bundle-ov.js`. Magnus ba om en del han «bare kan trykke på» og gjøre oppgave
etter oppgave uten å velge noe: den skal huske hva han hadde riktig og feil, komme
tilbake til feilene, gi mindre av det han kan, men av og til ta opp igjen noe han hadde
riktig, «et skikkelig Anki-system» med gjenkalling og spaced repetition. I intervjuet
valgte han: eksamensoppsett (som regel én deloppgave med casen over, av og til en hel
oppgave), Claude-retting av alt som kan komme på eksamen, en lignende oppgave med en
gang etter en misforståelse, nye eksamensoppgaver med minst ti varianter, svakeste tema
først, PC først og alt levert samlet.

**Kortene.** Hver deloppgave i `EDU_DATA.ov` er et kort `"<oppgave-id>:<etikett>"`, og
hver familie i eksamenstreningen et kort `"tr:<familie>"` (typene fakta og formel er
under eksamensnivå og er utelatt). Når et kort kommer tilbake, trekkes en variant du
ikke har sett nylig, så det er metoden som må sitte. En eksamensoppgave starter i (a);
senere deloppgaver blir nye når de tidligere er sett. En deloppgave som vises alene,
har `gitt` med tallene den trenger fra de tidligere. Av og til (30 %, «Ofte» 70 %) vises
en ny oppgave som hel oppgave med alle deloppgavene, og knappen «Ta hele oppgaven»
gjør det samme for en deloppgave.

**Planleggeren er FSRS-5** med standardvektene og 90 % ønsket hukommelse, ikke
Leitner-boksene i `S.srs`. Vurderingen etter svaret: Misforståelse (G = 1: ny variant
med en gang, så om ti minutter, så i morgen; kortet læres på nytt), Slurvefeil (G = 2,
ingen nullstilling, men én gang til om ti minutter), Usikker (G = 2), Greit (G = 3) og
Lett (G = 4). Et kort i repetisjon kommer tilbake etter et antall andre kort
(`dueN` mot telleren `"ovteller"`) eller når dagene er gått, det som kommer først.
Antall kort er 8, 20 og 40 for Usikker, Greit og Lett, doblet for hver riktig på rad
(`rk`, høyst fire doblinger). Misforståelse nullstiller rekken. Er det bare kort som
venter på telleren, er annethvert kort nytt i stedet for hvert fjerde. Knappene viser
begge, for eksempel «40 kort · 4 d». Før eksamen (`EDU_DATA.ov.eksamen`) er pausen
høyst en tredjedel av dagene som er igjen og aldri forbi dagen før eksamen. Brukeren
syntes 13 dager etter «Lett» to uker før eksamen var for lenge (23. nov. 2026).
Studiedagen skifter klokka fire. Et kort med
bare én variant (statiske spørsmål) gjentas ikke med en gang; neste oppgave blir en
lignende fra samme tema.

**Retting.** Tall automatisk mot toleransen (eksamensoppgavene 0,2 %, eksamenstreningen
0,1 %), med `tolkTall` lånt fra eksamenstreningen. Et tall som treffer en felle, viser
fella og foreslår Misforståelse; et galt tall uten felle foreslår Slurvefeil. Tekst
rettes av Claude (Opus 5.5 som standard, Sonnet 5.5 som valg) mot modellsvaret,
løsningen og kriteriene; svaret slutter med `POENG: x av n` og `FEILTYPE: INGEN, SLURV
eller MISFORSTÅELSE`, som styrer forslaget. Uten nøkkel vurderer du deg selv mot
fasiten og kriteriene. Delvis riktig (under 85 %) regnes som ikke lært: knappene er
Misforståelse, Slurvefeil og Usikker.

**Rekkefølgen.** Lignende oppgave etter en misforståelse, så kort under læring som har
forfalt (minst to andre oppgaver imellom), så repetisjoner (lavest sannsynlighet for å
huske først) med en ny hver fjerde gang, så nye kort vektet med eksamensvekt × (0,4 +
andel feil i temaet) og en bonus for eksamensoppgavene, så ekstra øving. Aldri samme
oppgave to ganger på rad, helst ikke samme tema tre ganger. Fokusknappene Alle, Del 1,
Del 2 og Del 3 følger delene i `EDU_DATA.perDel`. Delene slås av og på hver for seg, så
flere kan velges samtidig (`fokus` er 0 eller en liste, for eksempel `[1, 2]`; alle tre blir 0). Svar på eksamenstreningens spørsmål
skrives også til `"tr:<id>"`, og den gamle loggen der gir startstatusen (bommet sist:
forfalt med en gang).

**Innholdet** bygges av `tools/bygg-ov.py` fra `fag/fie402/_ov/*.py` med `tools/ov_lib.py`
(spesifikasjon `docs/fie402-ov-spek.md`). Byggeren avviser varianter med ulike
deloppgaver, feller innenfor toleransen, kriterier som ikke summerer til poengene,
manglende `gitt`, språkfeil og ubalansert HTML. Fila lastes først når modulen åpnes
(`lazy["/ov"]` laster også eksamenstreningen). Merket i menyen teller kort som har
forfalt, rett fra lagringen, uten dataene.

## Eksamenstrening — mange spørsmål, fasit med en gang

`/trening`, `js/bundle-trening.js`. Magnus ba om den 9. oktober 2026 for FIE432:
«en stor mengde med spørsmål i samme format og vanskelighet som de som kommer på
eksamen», med valg av antall og tema (ett, flere eller alle), en kort fasit med en
gang og en knapp for en grundig gjennomgang «slik at man kan virkelig forstå det om
man ikke kan det fra før». Like spørsmål med nye tall var eksplisitt greit.

**Hvorfor ikke kapitteloppgavene:** de er et lite, fast sett per kapittel, ment
rett etter lesingen. Her er banken stor (754 i FIE432), temaene kan blandes slik
eksamen gjør, og regnespørsmålene finnes i mange varianter.

**Flyten.** Oppsettet har temakort (eksamensvekt som prikker, hvor mange du har sett
og hvor mange du fikk riktig sist), antall 10/20/30/50 og tre utvalg: «Nye først»
(aldri sett, så bommet, så resten), «Bare de jeg bommet på» og «Helt tilfeldig».
Antallet fordeles på temaene etter eksamensvekten, minst ett per tema. En runde er
ett spørsmål om gangen med +3/−1/0, «Stå over» og «Angre svaret» for bomtrykk. Etter
svaret kommer den korte fasiten; «Vis full gjennomgang» åpner forklaringen, fellene
per galt alternativ og lenker til kjernepensumdelen og manualkapitlene. Tastatur:
A–D, S, F, Enter. Resultatet viser poeng med og uten minuspoeng, per tema, og en
gjennomgang du kan åpne spørsmål for spørsmål.

**Må kunne** (26. november 2026). Har faget `EDU_DATA.mustKunne`, får siden to faner
øverst: «Må kunne» og spørsmålsbanken. Må kunne viser oppgavetypene Kurbatov har hintet
til, én tier om gangen (tier 1 = må kunnes perfekt), med «Neste i tieren» øverst og et
kort per type: hvorfor den er viktig, sitatene fra opptakene og tre hele eksamensoppgaver
med status og poeng. Oppgavene er eksamenssett med `kind: "must"` og åpnes i
Eksamenssett-motoren med `S.views.sett.åpne(id, { mode, tilbake })`, så retting, fasit og
eksamensmodus på tid er de samme. Knappen øverst der går tilbake hit. Valgt fane og tier
lagres i `exams["trening:mk"]`. Fanen «Må kunne» tegnes uten å vente på spørsmålsbanken,
som lastes først når du bytter fane. Se [[Eksamenssett-modulen]] og
[[FIE402 Corporate Finance]].

**Forståelse** (2. desember 2026). Tredje fane i Eksamenstrening for fag med
`lazy["/forstaelse"]` (`js/bundle-forstaelse.js`, data i `fag/<fag>/forstaelse.js`, bygd av
`tools/flett-fs.py` fra `fag/<fag>/_fs/`). Flervalg uten regning, ett trykk per svar (taster
1–4, A–D, V for «vet ikke», Enter for neste). Hvert galt alternativ peker på en navngitt
misforståelse med en «husk»-tekst. Rapporten og kortet øverst i oppsettet samler
misforståelsene (fra siste svar per spørsmål), med «Øv på denne» som starter en runde med alle
spørsmålene som tester den. Lagring: `fs:<id>`, `forstaelse:okt`, `forstaelse:valg`.
Tastene i spørsmålsbanken er slått av når en annen fane vises.

**Korte sjekker** (fra 22. november 2026). Et fag kan sette `SJEKKER` i
`_trening/temaer.py`. Det gir et kort øverst i oppsettet med én knapp per sjekk og
«Sist: X av N riktig». En sjekk er et fast utvalg i fast rekkefølge, uten trekning.
Hver id står for familien sin. Ved start tas varianten du har sett minst, så
regnespørsmålene får nye tall neste gang. Runden husker sjekken (`okt.sjekk`) og
resultatsiden har «Ta sjekken på nytt». Byggeren avviser en id som ikke finnes.
FIE402 har én sjekk per opsjonsforelesning: se [[FIE402 Corporate Finance]].

`SJEKKER` kan også være en funksjon som får hele den bygde banken og returnerer
lista (fra 6. desember 2026). FIE459 bruker det til rundene i eksamensuka: én
sant/usant-runde per pakke, én flervalgsrunde per tema og 40 sant/usant fra hele
kurset til siste dag. Da følger rundene banken når spørsmål legges til.

**Sant/usant i banken** (fra 6. desember 2026). Et spørsmål med nøyaktig
alternativene «True» og «False» er sant/usant. Skrives med `sant()` i
`tools/trening_lib.py`. Byggeren og kontrollen godtar to alternativer bare i den
formen, måler andelen sanne for seg (35–65 %) og holder dem utenfor A–D-balansen.

**Direktelenker** (fra 6. desember 2026). `#/trening?sjekk=<id>` starter en fast
runde, og `#/trening?temaer=a,b&modus=feil|nye|merket|tilfeldig&antall=N` starter
en runde i de temaene. Lenken byttes ut med `#/trening` før runden starter, så en
omlasting ikke starter den på nytt. Starten utsettes med `setTimeout`, ellers tegner
den ytre visningen over runden. Finnes ingen spørsmål (for eksempel ingen feil
ennå), kommer en melding og oppsettet vises. Brukes av studieplanens `rute`.

**Hurtiginnføring per tema.** Hvert temakort har en knapp som åpner et lite
vindu med hva temaet tester, formlene du må kunne og de typiske fellene, og en
knapp for å øve på bare det temaet. Underveis i en runde åpner temamerket og
«Les mer» i gjennomgangen det samme vinduet. Magnus ba om det 9. oktober 2026:
«veldig kort hva den tester og hva formlene man må huske er». Innholdet er
`intro` på hvert tema i `_trening/temaer.py`, en kortversjon av «Må kunne»-boksene
i kjernepensum. Formlene settes som `.formula .eq`, så symbolforklaringen virker
også der. Psykologi har begreper i stedet for formler (`formeltittel`).
Kontrollen sjekker språk og HTML i innføringene. Mens vinduet er åpent, svarer
ikke A–D på spørsmålet bak det.

**Hjelp før du svarer, i tre trinn.** Hvert spørsmål har en «Hjelp»-knapp (tasten H)
ved siden av «Stå over». Første trykk viser temaet (hvilket begrep spørsmålet handler
om), neste regelen eller formelen. Det tredje viser fremgangsmåten uten tallene, så du
regner selv. Trinnene du har åpnet, står resten av runden. Magnus ba først om én hjelp
som «i stor grad egentlig gir fasit, men ikke med tall» (9. oktober 2026). Trinnene
kom 15. oktober etter mønster fra øvingsguiden til MC-testen. Dataene er `hint: [tema,
regel]` og `hjelp` (fremgangsmåten), skrevet med `hjelp3(tema, regel, oppsett)` i
`_trening/`. Et svar lagres med `h` = antall trinn som var åpne. Et riktig svar med
hjelp regnes som ikke mestret: det kommer tilbake under «Nye først» og «Bare de jeg
bommet på». `sjekk-trening.js` stopper hint og hjelp som inneholder tall fra
alternativene, store tall eller desimaltall fra spørsmålet, eller teksten i det
riktige alternativet; kursets faste satser er unntatt. Spesifikasjonen er § 2b og
§ 2c i `docs/fie432-trening-spek.md`.

**«Prøv igjen først».** Et valg i oppsettet ved siden av utvalget. Svarer du feil,
vises bare fella for alternativet du valgte, uten fasiten. Så prøver du et annet.
«Vis fasiten» gir opp. Poengene og loggen teller første svar, så modusen endrer ikke
hva som regnes som mestret. Fasithodet sier «riktig på forsøk N». Resultatet
viser «riktig på første forsøk uten hjelp» og hvor mange du fikk på et senere
forsøk. Fordi fellene vises før fasiten, stopper kontrollen en felle som nevner
teksten i det riktige alternativet eller et tall som bare står der.

**«Ny variant».** Etter et svar på et regnespørsmål kan du ta en ny variant av samme
familie med en gang (tasten V). Den settes inn rett etter spørsmålet du står på, og
varianter du ikke har sett kommer først.

**«Øv mer på denne».** Magnus ba 16. oktober 2026 om å kunne merke et spørsmål
«som en oppgave man må øve mer på slik at man lett finner tilbake til den». Stjernen
«☆ Øv mer» står øverst på spørsmålskortet og i gjennomgangen etter runden (tasten M).
Merkede spørsmål finnes tre steder: utvalget «Bare merkede» i oppsettet, kortet «★
Merket for øving» under oppsettet (start alle, eller åpne og fjern dem ett og ett), og
knappen «Øv på de N du merket» i resultatet. Dashbordkortet teller dem. Markeringen
ligger i en egen nøkkel, `"trm:<id>" = { m, t }`, ikke i `"tr:<id>"`. Ellers ville et
merket spørsmål telt som sett. Da ville «Nye først» hoppet over det. Å fjerne merket
skriver `m: 0` i stedet for å slette nøkkelen, fordi synken slår sammen nøkler og
ville hentet tilbake en slettet markering fra den andre enheten.

**Poeng, språk og «Regn selv først» (15. november 2026, for FIE402).** Magnus ba om
eksamenstrening også i Corp, der eksamen er åpen og uten minuspoeng. Motoren leser derfor
`EDU_DATA.trening.poeng = { rett, feil, blank }` (standard +3/−1/0, så FIE432 er uendret). En
`feil` som ikke er negativ slår på modusen uten minuspoeng: ingen minustekster, «Stå over» heter
«Vis fasiten», og resultatet viser antall riktige og prosent. `temaer.py` kan sette `SPRAK`
(«en» gir punktum som desimaltegn i `tools/trening_lib.py`), `POENG` og `REGN_SELV`.
Spørsmål med tallsvar har `tall: { verdi, tol: { rel, abs }, enhet, alt }`: med «Regn selv
først» skriver studenten tallet før alternativene vises; et tall som treffer en felles verdi
(`alt`) regnes som det alternativet og fella vises. Tolkningen godtar punktum eller komma,
mellomrom eller komma som tusenskille, minus i flere former, enhet og et regnestykke med «=».
`sjekk-trening.js` har språkregler per fag og sjekker at `verdi` stemmer med det riktige
alternativet og at ingen felle ligger innenfor toleransen. Spesifikasjonen for Corp er
`docs/fie402-trening-spek.md`. Med `/trening` blir FIE402s mobilmeny Hjem, Lyn, Plan, Trening,
Quiz, Kort (Dybde faller ut).

**Familier.** Varianter av samme regnestykke har samme `fam`, og én runde tar bare
én fra hver familie så lenge utvalget rekker. Ellers ville fem like regnestykker på
rad sett ut som fem spørsmål.

**Lagring:** `state.exams["tr:<id>"] = { n, r, s, t, h }` per spørsmål, så sky-synken
slår sammen to enheter per spørsmål; `"trening:okt"` er runden (med `hjelp`,
`forsok`, `losst` og `gitt` per spørsmål) og `"trening:valg"` det du valgte sist,
også `feil: "fasit" | "igjen"`. Banken er 1,6 MB og lastes først når modulen åpnes
(manifest.lazy, se [[Arkitektur]]). Modulen har et kort på dashbordet og plass i
mobilmenyen, som nå kappes ved seks.

**Innholdet bygges, det skrives ikke for hånd i JS.** Spørsmålene skrives som
Python-moduler i `fag/<fag>/_trening/`, én per tema, og `tools/bygg-trening.py`
lager `fag/<fag>/trening.js`. Regnespørsmål er **familier**: små funksjoner som
trekker tall og regner svar, feller, kort fasit og gjennomgang av de samme
variablene, så aritmetikken er riktig per konstruksjon. Begrep, påstand, formel og
fakta er **statiske**. Byggeren stokker alternativene med jevn fasit på A–D, og
ingen tekst kan derfor si «alternativ B». Spesifikasjonen er
`docs/fie432-trening-spek.md`, hjelperne er `tools/trening_lib.py`.

| Verktøy | Hva det gjør |
|---|---|
| `python3 tools/bygg-trening.py <fag>` | bygger banken; `--bare <fil>` til et utkast, `--vis <familie>` skriver ut variantene |
| `node tools/sjekk-trening.js <fag>` | struktur, HTML, tankestrek, komma foran «og», bokstavhenvisninger, fasitposisjon, fasit lengst (7y), lengder |
| `python3 tools/trening-blind.py del/sammenlign` | blind kontroll: spørsmålene uten fasit ut, svarene inn, avvikene vist |

Se [[FIE432 Personlig økonomi]] for hvordan banken ble skrevet og kontrollert.

**FIE459 (21. november 2026)** har en bank med bare statiske flervalg: 419 spørsmål i 14
temaer, uten minuspoeng og uten «Regn selv først». Hurtiginnføringene skrives i
`_trening/_intro_<del>.py` og flettes inn av `temaer.py`, så flere skribenter kan skrive dem
samtidig. Se [[FIE459 Sustainable Finance]].

## Formelarket — alltid ett trykk unna

Fag som får utdelt et formelark på eksamen, har en rund knapp nederst til høyre
på alle sider, merket «ƒ Formelark». Den åpner et lite vindu med arket nøyaktig
slik det deles ut, og under det en kort liste over det som ikke står der og må
kunnes. Magnus ba om det for FIE402 28. september 2026: arket skal være like
tilgjengelig når du regner en kapitteloppgave eller et sett som på eksamen.

- **Data i faget, knapp i motoren.** `EDU_DATA.formelark = { tittel, kilde, html,
  ikkePaaArket }` ligger i `fag/<id>/formelark.js`; `js/bundle-formelark.js`
  monteres fra `buildShell()` i `boot.js`. Fag uten formelark får ingen knapp.
- **Knappen og vinduet henger på `<body>`**, utenfor `.content`, så de overlever
  at visningen tegnes på nytt.
- **Lukkes** med krysset, Esc, et nytt trykk på knappen eller klikk utenfor; et
  klikk inne i vinduet lukker ikke.
- **Mobil:** knappen er bare ikonet og ligger over mobilmenyen, vinduet fyller
  bredden, og etikettene («Pre-tax WACC:») står på egen linje. `body.har-formelark`
  gir innholdet 150 px luft nederst, ellers dekket knappen «Neste oppgave →».
- `.fa-vindu[hidden]` må settes eksplisitt til `display:none`, ellers vinner
  `display:flex` over `hidden`-attributtet.
- `.brok` er en stablet brøk (teller over nevner), laget for arket.
- **(i) på hver formel** (lagt til samme dag): en rund (i) helt til høyre på raden
  viser hva formelen er og, under «When to use», når den brukes. Teksten ligger i
  fagdataene som en skjult `.fa-info-tekst` inne i `.fa-rad`; motoren flytter den
  ut, pakker formelen i `.fa-formel` og legger til knappen. Ett felles tips-element
  (`.fa-tips`, `position:fixed`, inne i vinduet så klikk på det teller som «inne»)
  plasseres under (i)-en, eller over når det ikke er plass.
  - Hover og tastaturfokus viser, et trykk fester, et nytt trykk skjuler. Esc tar
    tipset før vinduet. Scroll i arket og endret vindusstørrelse skjuler tipset.
  - **Hover reagerer bare på mus** (`pointerType === "mouse"`). På iOS sluker en
    hover-effekt som endrer siden det første trykket, så (i)-en ville trengt tre
    trykk for å lukkes.
  - `.fa-formel` har `overflow-y:hidden` og 3 px luft: brøkene stikker en piksel
    utenfor linjen, og uten det tegnet nettleseren et loddrett rullefelt i raden.

FIE402-arket er hentet ordrett fra `Formula sheet.docx` med en egen OMML-leser,
fordi Word-ligningene forsvinner med vanlige verktøy (samme felle som i FIE432).

## Varianter: sjakkrepertoar på brettet

Lagt til 16. oktober 2026 for et privat sjakkfag (`/linjer`, `js/bundle-sjakk.js`,
reglene i `js/sjakk-kjerne.js`). Motoren er fagnøytral og har ikke noe repertoar
selv; innholdet ligger i faget som `EDU_DATA.repertoar = { grupper, linjer }`.

- **Reglene** (`window.SJAKK`): stilling, lovlige trekk, SAN begge veier, FEN og
  `spill(trekkrekke)`. Ren JS uten DOM, så `tools/sjekk-sjakk.js` bruker de samme
  reglene i node. Testet med perft fra fem standardstillinger (start, Kiwipete og
  tre til), som dekker rokade, en passant, forvandling og sjakk:
  `node tools/sjekk-sjakk.js --perft`.
- **Lær**: en ny linje trekk for trekk med kommentarene, så «Spill den selv».
- **Øv**: du spiller dine trekk ved å trykke brikke og felt. Motstanderens trekk
  spilles etter et halvt sekund. Feil trekk gir melding, andre bom et hint (brikken
  som skal flyttes) og tredje svaret. Linjen lagres i `state.exams["sj:<id>"] =
  { boks, neste, n, feil, t }` med Leitner-bokser: feilfri flytter ett steg ut
  (1, 3, 7, 16, 35 dager). Feil gir boks 1 og i morgen. Linjen kommer da én gang
  til på slutten av økten.
- **Flytte brikker**: dra brikken, eller trykk brikke og så felt. Draget bruker
  pekerhendelser, så mus og finger virker likt. Brettet fanger pekeren først når du
  faktisk har begynt å dra (6 px): fanges den ved trykket, går klikket til brettet i
  stedet for feltet. Da slutter trykk-trykk å virke. Markeringene under draget settes
  rett i DOM-en uten ny tegning. `touch-action:none` på brettet hindrer at siden
  ruller mens du drar på telefonen.
- **Utforsk**: alle linjene i en gruppe som et tre, med kommentarene.
- **Diagrammer i pensum**: `<div class="sjakk-diagram" data-trekk="1.d4 d5"
  data-tekst="…" data-farge="b">` tegnes som brett av trekkene, via en
  MutationObserver. Ingen skriver FEN for hånd.
- Brikkene er Unicode-tegn med `\uFE0E`, ellers tegner iOS bonden som emoji.
  Størrelsen er `10cqw` (10 % av brettets bredde). Rutenettet er
  `repeat(8, minmax(0, 1fr))` i begge retninger. Med fast skriftstørrelse presset
  brikkene feltene utover på mobil. Da forsvant den åttende raden og kolonnen.

`tools/sjekk-sjakk.js <fag>` spiller alle linjene og diagrammene. Den stopper ulovlige
trekk, kommentarer til trekk som ikke finnes og to linjer med samme farge som svarer
forskjellig i samme stilling (da kan treneren bare godta det ene svaret).
Repertoaret kan deles i flere filer (`repertoar-*.js`) som skrives samtidig.

## Planleggeren: anbefalt arbeid på tvers av fagene (privat)

Lagt til 29. oktober 2026 som privat utvidelse (`fag/privat-planlegger/planlegger.js`,
gitignorert, lastes fra bøtta, se [[Supabase]]). Rute `#/planlegger` i alle fag,
gruppe Studieløp. Velg fag, eksamensdatoer, pensumfaktor, arbeidstid, pauser og
opptatte dager.

**Ingen timeplan (fra 30. oktober 2026, versjon 20).** Magnus likte ikke en plan som
sa nøyaktig hva han skulle gjøre når. Dagsplanen med tidslinje, «Lag plan»-valget,
Claude Opus-planen, oppgaveklokka og avkrysningen er fjernet. Siden viser i stedet
«Anbefalt arbeid»: hvor mye tid hvert fag bør få og hva tiden i faget bør gå til.
Den regnes på nytt hver gang siden åpnes.

- **Måling.** I faget du står i lages et øyeblikksbilde: mestring per kapittel som
  vektet snitt av svarene, halvert vekt per 28 dager. Tidligere eksamensoppgaver
  teller mest: sett 4, eksamenstrening og sjangertrening 2,5, kapitteloppgaver 2,
  minicasene i kjernepensum 1,5, sjekkene 1, quiz 0,75, flashcards 0,5. Det du har
  lest, gir bare en svak start (0,1, eller 0,3 med kjernepensum lest eller
  forelesningen sett): et kapittel uten svar regnes som ikke kunnet, og kan du
  stoffet uten å ha lest, viser oppgavene det. Fag med under 15 svar vises som
  «Lite målt». Bildet lagres, så planleggeren ser alle fagene selv
  om bare ett er lastet. Et fag du ikke har åpnet, står som «Ikke målt».
  Sett med `kind: "svak"` (Svake temaer) teller verken i mestringen eller i
  eksamensklar-anslaget (fra 4. november 2026). De står i settlista som
  `mock` med `prog: null`, så de kan anbefales som øving uten å bli generalprøve.
  Det samme gjelder sett med `kind: "forelesning"` fra 9. november 2026
  (versjon 28): de gir ikke progresjon, men svarene teller i dagens mål.
  Deleksamenene (`kind: "del"`, versjon 30, 21. november 2026) står også som
  `mock` med `prog: null`, fordi et sett fra én del sier lite om hele eksamen.
  Svarene teller i mestringen som prøveeksamenene. Planleggeren leser settene
  gjennom `S.views.sett.alle()`, siden deleksamenene bare har `lån` i rådataene.
- **Regnemodellen.** Gjenstår = arbeidsmengde × faktorene × gap til 85 % × (0,4 +
  0,2 × eksamensvekt), summert over kapitlene. Arbeidsmengden er tiden
  kjernepensum, kapitteloppgaver og quiz for kapitlet tar; manualens ordtall brukes
  bare for kapitler uten noe av dette. Pluss resten av sjangertreningen (skal
  gjennomgås helt, uavhengig av mestring), forelesninger som ikke er sett og opptil
  fire hele sett. Dagene vektes med tiden du har (en eksamensdag med to timer
  igjen teller som en kvart dag). Tempo = gjenstår / alle dagene faget får (egne dager
  på slutten er med i nevneren, så faget trenger mindre per dag før), men minst
  forelesningene som gjenstår delt på de delte dagene. Aldri null: en tidligere
  versjon trakk egen tid på slutten fra og ga FIE432 null timer uka før eksamensuka.
- **Eksamensuka.** De siste sju dagene før en eksamen får bare det faget tid. Dager
  i andre fags eksamensuke telles ikke når tempoet regnes ut. Dagens tid fordeles etter tempo, i kvarter etter største
  rest, med minst 90 minutter de to siste dagene før en eksamen. En eksamensdag
  trekker seks timer fra kapasiteten; resten går til de andre fagene. Et fag du kan godt,
  får dermed lite selv om eksamen er nær.
- **Dagens mål (fra 31. oktober 2026, versjon 23).** Øverst på siden tre ringer
  (`ringerKort()`): **Tid** i arbeidsøkta mot studietiden i dag, **Riktige** og
  **Nytt** (oppgaver du ikke har gjort før). **Fra versjon 32 (9. desember 2026)
  bygger målene på dine egne gode dager** (`egneTall()`), fordi det felles tempoet
  fra Corp (rundt to riktige i timen) ga FIE459 under 60 riktige på dager med over
  250, og tidsmålet var hele studietiden (6 t 20 min), som Magnus nesten aldri nådde.
  Tid: 75-persentilen av de siste ti dagene med minst en time i økta, rundet til
  kvarter, høyst studietiden. Riktige: tempoet i faget per time i økta på en god dag
  (75-persentilen fra tre dager, ellers medianen), målt på dager der faget var minst
  80 % av det som ble løst, ganget med fagets andel av tidsmålet. Nytt: 80 % av
  medianen, siden nye spørsmål i en pakke tar slutt. Innspurt (tre dager eller mindre
  til eksamen): riktige halveres og nytt blir en firedel. Det målte tempoet gjelder
  hele fagets tid og ikke bare anbefalingens fordeling, for anbefalingen trodde
  FIE459 skulle bruke eksamensuka på forelesning 5 til 13, som aldri ble merket som
  sett. Uten målinger gjelder de gamle reglene: tolv riktige i timen utenom
  forelesninger (Corp halvparten), én ny oppgave per fire minutter til nytt stoff og
  hele sett i eksamenstempo. Sidepanelet viser «🎯 18/32 riktige · 5/31 nye» i
  alle fag. Under ringene **Eksamensklar** (`klarKort()`): anslått poengsum hvis
  eksamen var i dag (`prognose()`), mot A-grensen i faget, med bokstavkarakter og
  endringen i prosentpoeng siden dagen startet (`klar0` = {m, f, ts}, målt på
  forrige bilde før det byttes ut). Anslaget er mestringen (vekt 1) trukket mot
  hele sett: hvert levert eller ferdig rettet sett veier 3 ganger poengene sine
  delt på 100 (høyst 1, så et minicase på 10 poeng veier 0,3) og mister halve vekten
  på 21 dager. Settets andel (`prog` i bildet) regnes av oppgavene som har poeng,
  også i et levert sett, og usikre deler teller halvt, som i mestringen. Fra
  2. desember 2026: før veide alle sett 3, og et levert sett ble delt på alle
  poengene, så seks minicaser veide mer enn fem hele prøveeksamener. A-grensen settes per fag i innstillingene («A fra», standard 90 %,
  `innst.fag[id].aGrense`). Ingen av fagene oppgir karaktergrenser, så B til E
  følger en vanlig skala under A-grensen (−10, −30, −40, −50). Gapet til 85 %
  mestring styrer fortsatt hvor mye arbeid som gjenstår per kapittel. Etter arbeidstiden, eller når økta er avsluttet, kommer **Dagen i dag**
  (`kveldKort()`) øverst: tid, løste, riktige, nye, ringene, rekord for flest
  riktige, endringen i eksamensklar, forelesninger og det første anbefalte per fag
  i morgen.
- **Dagboka** (`T.dag[dato]`). `logg[fag][nøkkel] = [r, ny]` per svar: r er hvor
  riktig (0 til 1, null for problemsett), ny er 1 første gang. Samme oppgave teller
  én gang per dag, med siste svar. Svarene finnes ved å sammenligne hvert svar med
  forrige måling (`edu.planlegger.sig.<fag>`, lokalt per enhet), også for
  kapitteloppgaver og kjernepensum, som ikke har tidsstempel. Har svaret et
  tidsstempel, føres det den dagen. Eksamenssett telles når oppgaven er rettet.
  Synken tar unionen av svarene og den tidligste morgenmålingen. Fjorten dager
  beholdes.
- **Anbefalt arbeid** (`anbefaltKort()`). Øverst: studietid i dag, tiden per fag i
  dag (`fordel()`), hva tempoet krever (`anbefaling()`, med forklaring når det er mer
  enn dagen) og en tabell over de neste sju dagene per fag. Så ett kort per fag,
  nærmeste eksamen først (`fagAnbefaling()`), med tid i dag og de neste sju dagene.
- **Delene i et fag** (`anbefalt()`). Det som gjenstår, deles i fire deler, og hver
  del får en andel av fagets tid etter behovet per dag, altså mengden delt på dagene
  den har: sjangertrening (alle hele sjangre innen to dager før eksamen),
  forelesninger i opptak (før eksamensuka), hele sett på tid (fra fire uker før
  eksamen eller når mestringen passerer 50 %, ellers «Ikke nå»; generalprøven spares
  til to til tre dager før) og oppgaver i de svakeste kapitlene (fram til eksamen).
  Hver del viser andelen med en stolpe, hvor mange sjangre, forelesninger eller sett
  det blir de neste sju dagene, status og det neste konkrete å åpne: de to neste
  sjangrene, neste forelesning med «Merk som sett», neste sett og de tre kapitlene med
  høyest eksamensvekt × gap med oppgaven `velgTilbud()` velger (oppgaver først,
  kjernepensum bare der oppgavene viser hull). Kapitler med en forelesning som ikke
  er sett, venter på den. «Først i dag» viser repetisjon som forfaller og flashcards.
- **Forelesninger.** Per fag: antall og lengde (FIE459: 13 à 2 timer). Forelesning n
  hører til kapittel n. Sjekklisten «Forelesninger i opptak» og «Merk som sett»
  lagrer minuttene som sett (`T.fl`, største verdi vinner ved fletting).
- **Spredt repetisjon.** Etter en hel sjanger (fra svartidspunktene) kommer korte
  oppgaver på samme kapitler 1, 3 og 7 dager etter (`repetisjoner()`): dagen etter
  stegene du bommet på, ellers eksamenstrening, kapitteloppgaver eller quiz i
  kapitlene. Avkryssede oppgaver i gamle dagsplaner (`T.dager`) teller fortsatt.
- **Tid du bruker.** `T.tid` holder målingene fra den gamle oppgaveklokka; faktoren
  per fag og oppgavetype er medianen av faktisk/anslag for de siste tolv, fra to
  målinger. Det kommer ingen nye, men tid per sjangersteg måles fortsatt fra
  svartidspunktene.
- **Arbeidstid og pauser.** Innstillingene har klokkeslett (standard hverdager
  08–16, helg 09–16) og pauser (10 min etter hver 50. minutt, 30 min lunsj fra
  11:30). Studietiden er arbeidstiden minus pausene (`studietid()`; 08–16 gir 6 t 20
  min) og er tiden anbefalingen fordeler.
- **Arbeidsøkta.** Et kort øverst i planleggeren (`øktKort()`), over Dagens mål. Det
  viser tid jobbet uten pauser, tid siden forrige pause (eller hvor lenge pausen har
  vart), antall pauser og samlet pausetid, klokkeslettene for pausene og når dagen
  slutter. Knapper: Ta pause eller Fortsett, «Det var jobb» etter en borte-pause,
  «Jobber ikke nå» og Avslutt dagen. `tegnØkt()` tegner kortet på nytt på plass hvert
  20. sekund. Er økta startet, er den dagens studietid. `T.økt` synkes som resten.
  En pause under ett minutt telles ikke.
  **Ingen påminnelser om pause** (Magnus, 24. november 2026): til da lå klokka øverst
  i sidepanelet med «pause om N min», varsel, blink og ☕ i fanetittelen. Nå sier appen
  aldri fra om pause, og meldingene om automatisk start og «Velkommen tilbake» er
  også fjernet. Pauseinnstillingene brukes bare til å regne ut studietiden.
- **Automatisk start og pause** (versjon 29, 9. november 2026). Magnus glemte å
  starte arbeidsdagen, så planleggeren ser selv på bruken: klikk, taster, rulling og
  svar mens vinduet er synlig.
  - Start: ingen økt i dag og aktiv i fire ulike minutter i strekk (eller to med et
    svar). Starttid er første aktivitet. Bare fra kl. 06 til en halvtime før
    arbeidstidens slutt. «Jobber ikke nå» stanser det i to timer på enheten.
  - Borte: 15 minutter uten aktivitet på noen enhet gir pause (`type: "auto"`) fra
    siste aktivitet. Økta hentes fra skyen først, så bruk på telefonen teller.
    Pausen slutter når du er tilbake, og «Det var jobb» fjerner den.
  - En pause du tar selv, slutter også når du er aktiv igjen (etter minst ett
    minutt).
  - Siste aktivitet lagres i `T.økt.aktiv` høyst hvert andre minutt. Bryteren er
    `T.innst.auto` under Arbeidstid og pauser.
  - Svakhet: arbeid utenfor appen (PDF, opptak, papir) ser ut som pause og må
    rettes med «Det var jobb».
- **Flashcards** per fag i innstillingene; av som standard i FIE402.
- **Gamle felt.** `uke`, `klokke` og `dagvalg` slettes når tilstanden leses.
- **Kjent svakhet.** Ordtellingen i manualen er målet på pensum. FIE459-manualen er
  23 000 ord mot 105 000 i FIE402, så FIE459 trenger høyere pensumfaktor.

## Spør Claude: chat og vurdering med egen API-nøkkel

Lagt til 12. oktober 2026 (`js/bundle-claude.js`). Hver bruker legger inn sin egen
Anthropic API-nøkkel på Konto-siden eller i panelet. Nettleseren kaller Messages
API direkte. Forbruket går på brukerens konto. Hvorfor: [[Beslutningslogg]].

- **Chatpanelet.** Knappen «Spør Claude» nederst til høyre i alle fag (formelarkets
  knapp flyttes opp over den med `body.har-claude`). Vindu på PC, hele skjermen på
  telefon. Hver melding får med teksten i `.content` som en `<side>`-blokk: det som
  synes, det du har skrevet i feltene og hvilket alternativ som er valgt, riktig
  eller feil (klassene `.opt.sel/.correct/.wrong` blir til tekst). Står du på samme
  side som sist, sendes bare `<side samme="ja"/>`.
- **Lukkes** med krysset, Esc eller et trykk utenfor vinduet. Det er stedet trykket
  starter (pointerdown) som teller, siden knappene i vinduet tegner det på nytt og
  målet for click da er borte. Det er click som lukker, så rulling på telefonen ikke
  gjør det. «Fortsett i chatten» åpner vinduet fra utsiden, og det trykket hoppes
  over (`åpnetNå`).
- **Samtalen huskes i fem minutter** etter siste forespørsel, også når du bytter
  side eller laster på nytt (`localStorage["edu.claude.samtale"]`). Fem minutter er
  levetiden til Claudes cache. Etter det måtte hele samtalen sendes på nytt til full
  pris, så den glemmes i stedet. Neste spørsmål starter en ny samtale med siden du
  står på. Panelet viser klokkeslettet den glemmes. Magnus ba om dette 12. oktober 2026.
- **Vurdering av svar.** `S.claude.vurdering({ id, prompt, knapp, forklaring,
  forklaringUten, effort })` gir en boks som strømmer vurderingen inn. Brukt i
  case-spilleren og i de åpne kapitteloppgavene (FIE402 og minicasene i
  kjernepensum), der Claude er sensor og foreslår poeng mot kriteriene. Tilstanden
  lagres per `id` i minnet, fordi visningen tegnes på nytt når du setter poeng.
  Uten nøkkel kopierer boksen meldingen i stedet.
- **API-et.** Sonnet 5.5 som standard (Opus 5.5 og Haiku 5.5 kan velges), strømming,
  adaptiv tenking, `effort` medium i chat og high i vurdering, automatisk caching
  (`cache_control` på toppnivå) og `fallbacks: "default"` når sikkerhetsfilteret
  avslår. Samtalen er bare-legg-til: systemprompten fryses ved første melding og
  svarets innholdsblokker (med tenkeblokkenes signatur) sendes tilbake uendret. Da
  treffer cachen og tenkeblokkene er gyldige. Avviser API-et en signatur, prøves
  det én gang til uten tenkeblokker.
- **Svarlengde.** Systemprompten ber om så korte svar som mulig med mindre
  studenten ber om mer. «Sjekk 1a» gir bare «Riktig.» når svaret er riktig, og
  «Feil.» med kort forklaring av feilen når det er galt (3. desember 2026).
- **Forbruk.** Panelet viser et anslag for samtalen og måneden, regnet fra `usage`
  og listeprisene. Kontoen i Console er fasiten.
- **Nøkkelen sjekkes gratis** med `GET /v1/models/<modell>`, som ikke koster tokens.
- Markdown fra Claude tegnes av en liten egen `md()` som escaper alt først.
- **Rulling.** Lista følger bunnen bare så lenge du er der (`følger`). Ruller du
  opp mens svaret strømmer, blir du stående, også når svaret er ferdig og panelet
  tegnes på nytt. Den følger igjen når du ruller helt ned, sender en melding eller
  åpner panelet. Før 27. oktober 2026 dro hver ny tekstbit deg ned igjen.

## NotebookLM — pensum som ren tekst

`/notebooklm` gjør de lastede kapitlene om til ren tekst med en kopiknapp per
kapittel. Bruken er å lime pensum inn i noe som bare leser tekst: NotebookLM, en
språkmodell, et notat.

**Enheten er kapitlet, ikke delen.** Et kapittel er 2 000–5 000 ord og handler om
én ting; en hel del er opptil 20 000 og handler om fem. Skal teksten brukes som
kilde et sted som svarer på spørsmål, er det kapitlet som gir presise treff — og
det er kapitlet du selv tenker i når du leter. Delene grupperer bare visningen.
Hvert kapittel bærer sin egen leseveiledning, så det står på egne ben som kilde.

**Teksten genereres av manualen som er lastet nå.** Det er hele poenget med at
den bor i motoren og ikke som ferdige filer i repoet: rettes en regnefeil i et
kapittel, følger eksporten med av seg selv. En ferdigbygget tekstfil ville vært
utdatert fra første retting, og ingen ville oppdaget det.

Konverteringen er en oversettelse, ikke en stripping av tagger:

| I manualen | I teksten |
|---|---|
| `.formula` | `FORMEL:` ligningen, så `der:` |
| `.worked` | `GJENNOMREGNET EKSEMPEL — tittel` |
| `.callout mech/warn/tip/link/mistake` | `MEKANISME` / `ADVARSEL` / `TIPS` / `KOBLING` / `VANLIG FEIL` |
| `table.data` | pipe-tabell |
| `figure` | figurteksten pluss svg-ens `aria-label` |
| `<b>`, `<i>` | droppes — manualen utheder hvert svartall, og som markdown blir det tusen stjernepar støy |
| `<sub>`, `<sup>` | `_` og `^` |

Kapitler utenfor `coreChapters` holdes utenfor. For FIE432 er det k0
(kursintroduksjonen) og k20 (referansekapitlet), som ingen av delene har bruk for
som kilde. Fagets egne notasjonskonvensjoner legges i `copy.notebooklmNotasjon` og
havner i innledningen til hver bolk — FIE432 forklarer der hva `[dagens regel]`
og `[eksempeltall]` betyr.

`tools/manual-til-kilde.py` gjør det samme fra kommandolinjen og skriver til fil:

```
python3 tools/manual-til-kilde.py FIE432_Manual.html 5-8 ut.md
python3 tools/manual-til-kilde.py FIE432_Manual.html 0.1,1-2 ut.md
```

Spesifikasjonen er en kommaliste av kapitler, spenn og enkeltseksjoner. En
enkeltseksjon som `0.1` tas uten kapitteltittelen rundt seg, så en innledning kan
hentes ut av et kapittel man ellers ikke vil ha med. De to implementasjonene ble
sammenlignet tegn for tegn på Del I og Del II og er identiske.

> [!bug] Verktøyet kastet mellomrom, appen gjorde det ikke
> `html.parser`-versjonen droppet tekstnoder som bare var mellomrom. Manualen
> skriver `salgsverdien</b> <b>[dagens regel]</b>`, og mellomrommet mellom de to
> taggene er nettopp en slik node — resultatet ble `salgsverdien[dagens regel]`.
> Nettleserens DOM beholder den, så feilen fantes bare i Python-verktøyet, og den
> ble bare synlig fordi de to ble sammenlignet. Tre steder i Del II alene.

### Kjernepensum som kilde (29. september 2026)

Fag med `/kjerne` får et eget kort øverst på siden, før kapitlene: «Hele
kjernepensum» som én kilde (~27 000 ord i begge fag) og så én rad per del.
Kjernepensum er kilden du vil ha når tiden er kort, derfor står det først.

- **Sjekkene og minicasen er med, med fasit og løsning.** En kilde som skal svare
  på spørsmål, må kunne forklare hvorfor et alternativ er feil. Åpen minicase
  (FIE402) gir `LØSNING` og `SENSORKRITERIER`; flervalgsminicase (FIE432) gir
  alternativer, `FASIT`, løsning per ledd og «Slik er de gale alternativene laget».
- **«Må kunne»-boksen** er `.callout.tip.husk` og får etiketten `MÅ KUNNE`, ikke
  `TIPS`. Manualene bruker ikke `husk`, så kapitteleksporten er uendret og
  `tools/manual-til-kilde.py` gir fortsatt samme tekst.
- **`k17` og `kj4`** er lenker i appen. I teksten får de tittelen i parentes,
  «kj4 (kjernepensum del 4: …)», ellers peker de på noe leseren ikke kan slå opp.
- **Radene har eksamensvekt** fra det tyngste kapitlet delen dekker, som i
  kjernepensumlista. «Hele kjernepensum» har ingen.

**Tallformatet i leseveiledningen følger faget.** Den sa «komma som desimaltegn»
for alle fag, men FIE402 og FIE459 har punktum. De to fagene setter nå
`copy.notebooklmTall` i manifestet; de norske fagene bruker standardteksten.

## De fire læringsmotorene

### Spaced repetition (`S.srs`)
Leitner-bokser med intervallene **0, 1, 3, 7, 16, 35 dager**. Karakterene er
`again` (tilbake til boks 0, teller et lapse), `hard` (samme boks, halvt
intervall), `good` (+1 boks), `easy` (+2 bokser). Boks ≥ 4 regnes som *mestret*.
Bunken består av fagets flashcards **pluss** ett kort per rad i formeltabellene
fra [[Pensumparseren]].

### Repetisjonsmotoren (`S.repetition`)
Poengsetter hvert kapittel og sorterer:

| Signal | Poeng |
|---|---|
| Markert som usikker | +55 |
| Dager siden sist sett (≥ 2) | +4 per dag, maks +32 |
| Ikke lest ennå | +8 |
| Sentralt eksamenstema | +9 per gang det er brukt i en tidligere eksamensoppgave (+6 hvis bare én) |
| Svak quizscore (< 70 %) | opptil +30 |
| Kapittel 13–19 | +6 — «Oppgave 3, historisk svakest» |

Prioritet: **høy** ≥ 55, **middels** ≥ 28, ellers lav. Hvert poeng kommer med en
begrunnelse som vises i grensesnittet — motoren forklarer alltid seg selv.

> Kapittel 13–19-regelen er SAM3-spesifikk og ligger i motoren. Se [[Fallgruver]].

### Fremdrift: i hver modul, ikke samlet
Det finnes ikke lenger et samlet fremdriftstall. `S.metrics.readiness`, ringen
«% klar» på dashbordet og i sidemenyen, og Fremdrift-siden ble fjernet
28. september 2026. Hver modul viser sin egen fremdrift; se [[Beslutningslogg]]
for hvor den står. Quiz-historikken står nederst på Quiz-startsiden.

`S.metrics` har fortsatt `readPct`, `daysPct`, `quizStats`, `understoodCount`,
`nextMilestone` og `streak`. `streak()` teller sammenhengende dager bakover der
enten en dag ble fullført eller et kapittel sett.

### FSRS i Øv uten stopp (`js/bundle-ov.js`)
Egen planlegger for `/ov`, se seksjonen over. Stabilitet S (dager til hukommelsen er
90 %) og vanskelighet D per kort, med kort- og langtidsoppdatering som i FSRS-5.
`S.views.ov._test` gir `planlegg` til simuleringer i Node.

### Søkeindeksen (`S.search`)
Bygges én gang og cachet. Indekserer kapitler (vekt 3), formler (2,2), begreper
(2), økonomer (2), variabler (1,8), seksjoner (1,5) og figurtekster (1,4).
Poeng gis for eksakt titteltreff, prefiks, delstreng og treff i brødteksten;
maks 40 treff.

## Lynlæring

`bundle-lyn.js`. 13 spill, hvert med en `ready()`-test mot fagets data — spill
uten nok innhold vises ikke i det hele tatt:

Lynquiz · Sant eller usant · Formel-lyn · Par-sprint · Skift eller glid? ·
Kjede · Hoderegning · Opp eller ned? · Forklar! · En skiller seg ut · Memory ·
Hvem er økonomen? · Dagens bit

Dagens økt er 3 spill (~4 min) og gir **+25 bonus-XP**. Nivåene:
Fersking (0) → Student (120) → Gruppelærer (320) → Seminarleder (650) →
Foreleser (1100) → Sensor (1700) → Nobelkandidat (2600).

## Kapittelhenvisninger merkes ved visning

Pensummanualen skriver kryssreferanser som bare **`k17`**. Det er kompakt for
forfatteren og ubrukelig for leseren: koden sier ingenting om hva kapitlet
inneholder, og verre — den ser ut som noe han burde kjenne igjen. FIE402 har 126
framoverreferanser, og 122 av dem ga ingen antydning om at stoffet kommer senere.

`merkKapittelhenvisninger()` i `js/bundle-views.js` løser det ved visning i stedet
for i teksten, så alle 335 referansene er dekket av én endring:

- **Bakover eller allerede lest** → en stille lenke, bare koden. Du vet hva det er.
- **Framover** → koden, kapitlets tittel, og merket «senere». På skjermer under
  560 px skjules tittelen, så chipen ikke flyter ut av linja.

Hva som regnes som lest er den samme leseposisjonen som lynøkta bruker: alt i
modulene til og med den du står i, pluss alt du har huket av. Merker du et kapittel
som lest, blir referansene til det stille umiddelbart.

Bare tekstnoder røres, og aldri inne i SVG, `<code>`, `<pre>` eller en eksisterende
lenke — ellers ville mønsteret kunne treffe inne i en formel eller et attributt.
Manualfila selv er urørt; dette er ren visning.

[[SAM3 Makroøkonomi]] bruker ikke konvensjonen og får null treff.

## Lynlæringens fremdriftsport

Uten port henter minispillene fra hele pensum fra dag én, så du kan få M&A-spørsmål
i modul 3. Fag som setter **`lynFollowsProgress: true`** i manifestet får i stedet
bare kapitler de har nådd:

> alt i modulene til og med den du står i, **pluss** alt du selv har huket av som lest

Alle pooler går gjennom den samme porten: sant/usant, skift, kjeder, opp/ned,
hoderegning, lynquiz, «Forklar!», «Dagens bit», og ordlisten (symboler og økonomer
filtreres på `chapters`-feltet sitt). Elementer uten kapittelmerking slipper gjennom.

**Formeltabellene er et unntak som måtte løses særskilt.** De bærer ingen
kapittelmerking i seg selv, så manifestet oppgir den med
`formulaTableChapters` — én liste per tabell, i samme rekkefølge som de står i
manualen. Uten kartet slipper alle formler gjennom, som før. Merk at rekkefølgen
allerede er bundet av at flashcard-id-ene er posisjonsbaserte: endres den ene, må
den andre følge med. Se [[Fallgruver]].

Et spill som ikke har nok åpnet innhold faller ut av rutenettet med teksten
«Åpnes når du har lest mer», og en boks over rutenettet sier hvor mange kapitler
som er låst opp og hvor mange spill som gjenstår. Det skiller «faget mangler dette
innholdet» fra «du har ikke kommet dit ennå».

For [[FIE402 Corporate Finance]] betyr det 3 spill i modul 1 og alle 13 fra modul 6.
[[SAM3 Makroøkonomi]] har ikke flagget og er uendret.

## Dybdetrening

`bundle-dybde.js`. Tre banker, filtrerbare på nivå og tema, med
«kunne / må øve»-vurdering som lagres per bank og mater «må øve»-merket i
navigasjonen. Se [[SAM3 Makroøkonomi]] for bankene som finnes.

## Flashcards: kursets kort og formelkort i hver sin seksjon (10. november 2026)

Oppsettsiden har to adskilte seksjoner. Øverst ligger kursets egne kort (`EDU_DATA.flashcards`, `kind: "konsept"`), med kategorivelger og egne knapper. Under ligger formelkortene fra referansekapitlet, som også har egne knapper. Det finnes ikke lenger én «Alle»-kø som blander dem. Filteret er `"konsept"`, et dekknavn eller `"formel"`. Faget kan sette `EDU_DATA.flashcardsMeta = { title, icon, sub, allLabel, order }` for å gi seksjonen navn og rekkefølgen på kategoriene. FIE432 bruker det til «🎯 Oppgavekort». Uten meta heter seksjonen «Kort fra kurset», og kategoriene sorteres alfabetisk.

## Rekkefølgen på alternativene (bygg 296)

Flervalg i treningsmotoren vises i ny rekkefølge hver gang spørsmålet kommer (`altRekke(o, sp)` i `js/bundle-trening.js`). Sant/usant og ja/nei står fast. Svar, feller og fasit lagres med den opprinnelige indeksen. Bare visningen, tastene 1-4 og numrene i fellelista går via rekkefølgen. Den regnes ut fra øktas starttid og antall tidligere forsøk, så ingenting lagres og den står stille ved omlasting. Spørsmål der teksten viser til plassen («option A», «all of the above») stokkes ikke (`stokkbar`).

## Arbeidsøkt for hele appen (bygg 298)

Knappen «⏱» ved logoen (sidepanelet, og topplinja på mobil og i Flyt-appen) starter 50 minutter jobb og så 2 minutter pause, i sløyfe (`JOBB_MIN`, `PAUSE_MIN` i `js/boot.js`). Den er bevisst diskret: bare et ikon, og tiden som er igjen når den går. Tilstanden ligger i `localStorage` under `edu.arbeidsokt.v1` og synkes ikke. Pausen er et slør over hele appen (`.pomo-pause`), og en keydown-lytter i fangstfasen sperrer alle taster. Var appen lukket mer enn ti minutter etter at en fase gikk ut, stoppes økta. I bygg 297 lå knappen i Flyt-kortet.

## Tilfeldig oppgave annenhver gang i Flyt og Kjernespørsmål (bygg 299)

`flytVelg` gir annenhver gang en tilfeldig oppgavetype (`hvorfor: "tilfeldig"`), så det ikke blir mange svake på rad (Magnus' ønske 12. des. 2026). Den trekkes likt blant oppgavetyper som ikke kommer snart av seg selv: usette først, og når alt er sett, de som sitter, har mer enn `TILFELDIG_MARGIN` (15) kort igjen til repetisjon og ikke er sett blant de siste 25 kortene. Er gruppen tom, går valget som før. Dette erstatter `tvingNy` fra bygg 288, og regelen om aldri to kjente på rad mens noe er usett holder fortsatt.

## Temaoversikt: et fag uten studieplan (bygg 310)

[[FIE400 Investments]] har ingen `plan` i fagdataene. Da er forsiden temaoversikten i `js/bundle-temakart.js`, og
Dashboard, «dagens økt» og nedtellinger hoppes over (`days()` gir en tom liste når `plan` mangler).

- Data: `EDU_DATA.temakart = { intro?, grupper: [{ id, navn }], temaer: [{ id, navn, gruppe, vekt?, kjerne?, kapittel?,
  sjangre?, typer? }], eksamen?: { navn, kjerne? } }`. `typer` er antall oppgavetyper og skrives av `tools/fie400-typer.py`.
- Hvert temakort har samme løp: Les (kjernepensum), Hør (podkastkilden, merkes av for hånd), Lær (sjangrene) og Øv (Flyt
  med temaet valgt, og hvor mange oppgavetyper som sitter). Familiene i Flyt må derfor hete `<tema-id>-…`.
- «Hør»-merket ligger i `exams["tk:<tema-id>"] = { hort, t }` og synkes som annen fremdrift.
- `eksamen` gir en egen rad nederst: les om eksamen, hele oppgaver (`/ov`), prøveeksamener og tidligere (`/sett`) med «n av m».
- `temaerFor(kapitler)` og `øvMer(kapitler)` finner temaene bak `chapters` i et eksamenssett eller en sjanger. Under en
  oppgave i settene står kortet «Øv mer på dette» med «Les» og «Øv i Flyt» per tema. En ferdig stige får knappen «Øv med
  nye tall i Flyt». Fag med `/curriculum` har kapittellenkene som før.
- Faget har ikke `/search`: søket går i de lange kapitlene, og dem har det ikke.

### Løp: de store eksamensoppgavene (bygg 311)

`temakart.lop` samler det som trengs for én stor eksamensoppgave på ett sted. Forsiden viser dem øverst, og hvert løp har siden
`#/lop/<id>` (`renderLop` i `js/bundle-temakart.js`). Et fag uten `lop` ser ut som før.

Utseendet (bygg 312): `toppfelt()` tegner det fargede feltet med neste steg, tallet for oppgavetyper som sitter og fagets
tegning (`temakart.tegning`). Hver stor oppgave har `tegning` i `lop.liste`. `trinn()` viser en tynn måler per trinn.

- Data: `lop = { navn, note?, kapittel?, fotnote?, liste: [{ id, navn, poeng?, naar?, intro?, steg: [{ les } | { laer }],
  oppgaver: [{ id, navn, p, excel? }], deler: [{ navn, poeng?, aar?, excel?, slik, typer }] }] }`. `node tools/sjekk-lop.js <fag>`
  kontrollerer at alt finnes. Temaer uten `gruppe` står bare på løpssiden, ikke på forsiden.
- Veien er podkasten, stegene, Øv og hele oppgaver. Det første som ikke er ferdig, er «neste» og får hovedknappen. Podkasten
  er aldri «neste», og Øv regnes som godt nok når 80 % av oppgavetypene sitter. Kjernedeler og sjangerstiger i et løp får en
  lenke tilbake og en knapp videre til neste steg (`videre()`).
- Hvert steg har en rund hake til høyre (bygg 316). Den lagres i `exams["tk:steg-<steg>"] = { ferdig, t }`. «Les» bruker det
  samme lest-merket som kjernepensum, og «Hør» bruker `hort`. Haken flytter «neste» videre, men endrer ikke tallene for hva
  som sitter. Et steg appen selv ser er ferdig, har haken fast.
- En sjangerstige kan ha `kort: [<stegnumre>]` (bygg 316). Da er bare de stegene stigen, og resten står som «ekstra steg» som
  ikke teller med. `stigen(g)` i `js/bundle-sjangre.js` gir plassene, og temaoversikten bruker den samme. Uten `kort` er alt som før.
- `utvalg(id, del)` oversetter løpet til fokus i Flyt. `#/flyt?lop=<id>` øver på oppgavetypene i det, `&del=<n>` på én del og
  `lop=alle` på alle løpene. Økta husker `lop` og `del`, så navnet står i metalinja og «Tilbake til …» på resultatsiden.
- `#/ov?lop=<id>` gir en hel eksamensoppgave derfra, og `&oppgave=<id>` velger hvilken. Økta har `bare` og `hel`. Etter siste
  vurdering kommer en oppsummering med poeng per del i stedet for neste oppgave.
- Lagring: `exams["tk:lop"]` (podkasten hørt), `["tk:sist"]` (løpet du åpnet sist), `["ovhel:<oppgave>"] = { n, p, maks, t }` og
  `["ovpause:<oppgave>"]` (en hel oppgave du gikk fra midt i).

**Lenker til Flyt og en økt som er i gang (bygg 311).** `?temaer=` og `?lop=` fortsetter økta bare når utvalget er nøyaktig det
samme. Ellers forfaller køen (`køForfaller`), og en ny økt starter. Før åpnet de økta som var i gang uansett, så «Øv» på ett
tema kunne gi et annet. `?pakker=` fra studieplanene fortsetter fortsatt økta. Lenkene bytter ikke ut utvalget du har valgt på
Flyt-siden. Har økta et fokus, regnes anslaget, «Hva mangler jeg?» og kartet bare for det.

**Regnefag i Flyt og Kjernespørsmål.** `regnefag()` i `js/bundle-trening.js` er sann når minst halvparten av
spørsmålene i Flyt har `tall`. Da er «Regn selv først» på som standard, knappen «Formelark» står øverst i økta, og
innledningen handler om regning. FIE459 er ikke et regnefag og ser ut som før.

**Svar du skriver selv (bygg 310).** Etter et skrevet tall vises ikke de fire alternativene, bare om tallet er riktig, den
riktige verdien (`visFasit()`, tre desimaler) og utregningen. Traff tallet en kjent feil, står forklaringen på den først
(`.tr-dinfelle`, «Dette gikk galt: …»). `bareTall()` avgjør om det er slik.

**Startkortet og telefonkortet i Flyt (bygg 310, gjelder alle fag).** Status og startknapp står øverst i kortet, valget av
pakker under og forklaringen til slutt. På skjermer til og med 520 px er oppgavekortet det samme kompakte som i
Flyt-appen: grunnen, «Formelark» og «Mer» på én linje, resten bak «Mer», og knappene som går videre følger med nederst
over mobilmenyen. «Formelark» og «Spør Claude» som flytende knapper er skjult så lenge en oppgave er åpen.

**Tre flagg i `FLYT` i `_trening/temaer.py`.** `skjulType: True` viser navnet på oppgavetypen først etter svaret, fordi navnet
ofte røper metoden. `temavekt: True` ganger det tilfeldige trekket med temaets eksamensvekt (1 til 5), så et tema som nesten
aldri kommer på eksamen, ikke tar like mange kort som de store. `delErType: True` er for fag der hver familie er sitt eget
delemne: da står det «oppgavetyper» i stedet for «delemner» i oversikten, og hver type vises med én prikk og «sitter»,
«usikker», «hull» eller «ikke sett». Alle tre er bare på i [[FIE400 Investments]].

**«Øv mest på»** i oversikten vises først når noe er prøvd minst to ganger (`prøvd2`). Ett svar sier for lite.

**Eksamensoppgavene (`/ov`) på telefon.** De fire tallene øverst står på én linje til og med 520 px, så «Gi meg en
oppgave» er synlig uten å bla.

**Flyt på hjemskjermen.** Et fag kan ha sitt eget manifest, `flyt-<fag>.webmanifest`, med `start_url` til faget. `index.html`
velger fila ut fra `?fag=`. FIE459 bruker `flyt.webmanifest`. Har faget ingen egen fil, starter ikonet på siden du lagret.

**Kopier til Excel.** En tabell med klassen `data excel` får en knapp som kopierer cellene med tabulator mellom, klar
til å limes inn i Excel. Desimaltegnet (komma eller punktum) velges per maskin og ligger i `localStorage["excel-desimal"]`.

**Eksamensoppgaver uten spørsmålsbank.** `BARE_OV = True` i `fag/<fag>/_ov/temaer.py` gir `bareOv` i `ov.js`. Da bruker
`/ov` bare de hele oppgavene, og Flyt har spørsmålsbanken for seg selv.

**NotebookLM som podkastkilde.** Har faget `copy.notebooklmPrompt`, får hvert kapittel knappen «Kopier prompt» ved siden
av «Kopier». `{tema}` i prompten byttes med kapitteltittelen. Et kapittel kan ha sin egen prompt i `copy.notebooklmPrompter`. Podkastkildene står da før kjernepensum på siden.
`#/notebooklm?kap=N` åpner siden ved kapittel N og merker raden. «Hør» på temaoversikten bruker den. De ferdige kildene
bufres i IndexedDB (`edu-buffer`) per byggnummer, så en lokal kopi med samme byggnummer kan vise gamle kilder.
