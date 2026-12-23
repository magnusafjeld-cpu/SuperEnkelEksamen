---
tags: [drift, fallgruver, viktig]
oppdatert: 2026-12-23
---

# Fallgruver

Ting som har bitt før, eller som garantert vil bite. **Les denne før du endrer
noe.**

## 1. Byggnummeret

Endrer du `js/` eller `fag/` uten å bumpe `?v=N` i `index.html`, kjører telefonen
gammel kode i opptil ti minutter. Se [[Publisering og cache]].

## 2. Motoren må aldri snapshotte `EDU_DATA`

Fagets datafiler lastes **etter** motoren. `const plan = EDU_DATA.plan` på
toppnivå i en motorfil gir `undefined`. Bruk `S.data`-gettere. Feilen viser seg
først når faget velges, ikke ved lasting. Se [[Arkitektur]].

## 3. SAM3-lekkasjer i motoren — seks lukket, ni igjen

Kartleggingen 19. august 2026 fant **15** steder der motoren visste noe den ikke
burde. De seks som blokkerte et nytt fag er flyttet ut i fagmanifestet, med SAM3s
verdi som default — se [[Fagregisteret]]:

| Lukket | Var |
|---|---|
| `parts` | delinndelingen hardkodet i parseren |
| `coreChapters` / `reviewChapters` | kapittelspennene 1–23 og 1–22, som dessuten var innbyrdes inkonsistente |
| `dybdeBanks` | bankene `kort`/`lang`/`eksamen` med SAM3-beskrivelser |
| `manual.refSections` | `#k21`/`#k22`/`#k23` slått opp direkte |
| `problems.topicRules` / `.typeRules` | norske makro-regexer i oppgaveparseren |
| `EDU_DATA.lyn.hode` | ~230 linjer generert makroøkonomi inne i lynmotoren, alltid påslått |

`srs.deck()` sin `oppgLabel`-liste ble bare slettet — tabelltittelen fra manualen
var allerede riktig oppførsel.

**De ni som sto igjen** var kosmetiske, men synlige for et annet fag. Fem er nå
lukket — fire i gjennomgangen 31. august (se 7l) og tre til 3. september 2026,
da et fjerde fag skulle inn:

| Lukket 3. sept. | Var |
|---|---|
| `copy.searchTerms` | søkeforslagene var SAM3s makrobegreper for alle fag. **Caseintervju tilbød «Solow, steady state, MPK» til en som trener til konsulentintervju.** Manifestet kan nå sette en kuratert liste; uten den utledes forslagene av fagets ordliste (etternavn og symboler vekselvis), og ellers av de korteste kapitteltitlene. Søkefeltets plassholder bruker de fire første |
| `exams.format.aids` | «Ingen kalkulator»-chippen sto hardkodet i eksamensvisningen. SAM3 setter den nå selv; et fag der kalkulator er tillatt, slipper å få beskjed om det motsatte |
| `deckLabel()` | ukjente kortstokker fikk etiketten «Kort». Nå brukes dekkets eget navn med stor forbokstav, slik kortstokkvelgeren allerede gjorde |

**Igjen står** «Oppgave 1/2/3» som fast akse i eksamensvisningen og de faste
SAM3-setningene i oppgavebankens sidetopp. Begge unngås ved å slå av `/oppgaver`
og `/exam`, som FIE402, Caseintervju og FIE432 gjør.

## 4. `id` i fagregisteret er en lagringsnøkkel

Endres `id` etter at faget er tatt i bruk, peker `edu.<id>.progress.v1` plutselig
et annet sted og all fremdrift ser ut som borte. (Den ligger fortsatt der, under
den gamle nøkkelen.)

## 5. Arvede localStorage-nøkler

`sam3.progress.v1`, `sam3.manual.v1` og `sam3.problems.v1` er fra tiden før
fag-velgeren. De leses én gang og kopieres til `edu.sam3.*`. Fjerner du
migreringskoden, mister eksisterende installasjoner historikken sin.

## 6. Endret pensum vises ikke

Parset pensum ligger i IndexedDB, nøklet på byggnummeret. Endrer du manual-HTML-en, må
**«Last innhold på nytt»** på Konto-siden trykkes (Fremdrift-siden, der den
lå før, ble fjernet 28. september 2026).

## 7. Studieplanen kan gå ut på dato

`activeDayIndex()` klamper til `totalDays`. Er planen ferdig, står dashbordet
permanent på siste dag uten å si fra. Gjelder SAM3 nå.

Fag som ikke skal være datostyrt setter `plan.mode = "modules"` i stedet. Da er
«i dag» første ufullførte modul, og dato og ukedag droppes overalt. Se
[[Datamodell og lagring]].

## 7b. Formelkortenes id-er er posisjonsbaserte

Kortene som genereres fra formeltabellene får id `fmla-<tabellindeks>-<radindeks>`.
**Omorganiserer du tabellene eller setter inn en rad midt i, forskyves hele
spaced repetition-historikken** — kort du har mestret dukker opp som nye, og
vurderingene havner på feil formel. Legg tabellene i endelig rekkefølge fra start,
og legg nye rader nederst i sin seksjon.

## 7c. Quiz: riktig svar samler seg på alternativ B

Da drillen ble skrevet av parallelle agenter, endte **161 av 246 riktige svar på
indeks 1**. Leseren lærer da posisjonen, ikke faget.

Fellen ligger i den åpenbare fiksen. Å stokke om alternativene brekker
forklaringene, fordi de refererer til dem ved bokstav — og en automatisk
bokstav-remapping er direkte farlig, siden enkeltbokstaver også er fagsymboler:
i M&A er **A** kjøperen og **T** målet, i opsjonskapitlene er **S** aksjekursen og
**K** innløsningskursen, og **D** er markedsverdien av gjeld overalt.

Løsningen som ble brukt: skriv forklaringene om så de refererer til **innholdet** i
alternativet («the answer that multiplies tau_c by D»), og stokk først deretter.
Fordelingen er nå 25/25/25/25 med null bokstavreferanser igjen. Skriver du ny drill,
kontroller fordelingen før du legger den inn:

```bash
node -e 'global.window={};eval(require("fs").readFileSync("fag/fie402/data.js","utf8"));
const m=window.EDU_DATA.quizzes.filter(q=>q.type==="mcq");const t=[0,0,0,0];
m.forEach(q=>t[q.answer]++);console.log(t,"av",m.length)'
```

> [!warning] SAM3 hadde samme skjevhet, og ble ikke oppdaget før september 2026
> Fellen ble funnet i FIE402 og rettet der, men **SAM3 ble aldri kontrollert**:
> 35 av 44 riktige svar sto på alternativ B, altså 80 prosent. En quiz du kan
> gjette deg gjennom ved å trykke B.
>
> Rettingen var enkel her, fordi ingen av SAM3s forklaringer refererer til en
> bokstav eller en posisjon — det ble kontrollert først. Alternativene ble
> stokket deterministisk til 11/11/11/11, og resultatet verifisert mot en
> sikkerhetskopi: samme alternativsett og samme riktige svar i alle 44, bare ny
> rekkefølge.
>
> Lærdommen er ikke om quizen, men om kontrollen: en feil som rettes i ett fag
> må sjekkes i alle. `tools/sjekk-drill.js` gjør det nå automatisk.

## 7c2. Nye treningsspørsmål stokket om de gamle

`bygg-trening.py` plasserer fasiten der den har stått minst så langt (en global teller). Et nytt
spørsmål tidlig i lasterekkefølgen flyttet derfor alternativene i hundrevis av spørsmål lenger
ut, også i pakker studenten alt hadde tatt. Appen lagrer svaret som posisjon (`o.svar[id] === sp.answer`),
så gamle resultater og feillister ville blitt feil. Oppdaget 9.12.2026 før publisering.

Løsningen: `fag/<fag>/_trening/_laas.json` (id → fasitposisjon) låser alle publiserte spørsmål.
Byggeren bruker den låste posisjonen og stokker de gale alternativene som før (seed per id).
Nye id-er balanseres fritt. Legger du til spørsmål: ikke rør låsen. Ny lås for et nytt fag lages
fra den publiserte `trening.js`. Kontroller etter bygg at `answer` er uendret for alle gamle id-er.

## 7d. Eksamenssettenes oppgavenummer er ikke papirets

De fire eldre settene har en flervalgsdel som ligger som **oppgave 1** i appen.
Papirets «Problem 1» havner dermed på plass 2, og hele nummereringen er forskjøvet
med én. Manualen siterer papirets nummerering («V2024 Problem 3»), så uten et
mottiltak ville leseren landet på feil oppgave.

Løsningen er at titlene bærer papirets egen merkelapp: oppgave 3 heter
«Problem 2 — Valuation with leverage». Da er koblingen synlig uansett hvilken
posisjon den har.

**Kurbatov-settene (H2024, H2025) har ingen flervalgsdel**, så der er oppgave N
lik Exercise N. Ikke «rett» dem — formatstrengen deres sier «no multiple choice»,
og et regex-søk etter «multiple choice» treffer den. Avgjør på om settet faktisk
*har* en flervalgsblokk som oppgave 1, ikke på formatteksten.

## 7e. Pensumbufferen vokser med manualen

> [!warning] Full localStorage logger deg ut (31. oktober 2026)
> Bufrene fylte localStorage, og da feilet alle andre skrivinger stille: Supabase
> fikk ikke lagret den fornyede innloggingen (ny innlogging i hvert fag) og
> fremdriften ble ikke lagret lokalt. Bufrene ligger nå i IndexedDB. **Legg aldri
> store data i localStorage igjen.** Den er til innlogging, fremdrift og små
> innstillinger. Se [[Datamodell og lagring]].

Historikk: `localStorage` lå på **2,3 MB** med tre fag installert: FIE402 1 513 KB,
SAM3 566 KB pluss 202 KB oppgavebank, Caseintervju 14 KB. Grensen i de fleste
nettlesere er 5 MB.

Merk at tallet **563 → 296 KB** som sto her tidligere, gjaldt FIE402 før manualen
vokste til 109 000 ord. Trimmingen virker fortsatt; det er innholdet som er
større. Blir det trangt, er det FIE402 som må trimmes videre, ikke motoren.

## 7f. Deltitler leses fra manifestet, ikke fra manualen

`<h2 class="part">` i manualen brukes **ikke** til å bestemme hvilken del et
kapittel hører til. Parseren fjerner dem, og `partFor()` slår opp i
`manifest.parts` — med SAM3s makrotabell som stille fallback.

Caseintervju manglet en slik tabell og arvet derfor SAM3s deler: k2 sto som
«Oppgave 1: Nasjonalregnskap og måling». Det så riktig ut helt til det tredje
kapitlet kom, fordi k0 og k1 tilfeldigvis traff SAM3s Del 0.

**Legger du til et fag med flere enn to kapitler, må `parts` settes.**

## 7g. I dybdebankene er `n` nivået, ikke et løpenummer

Feltnavnene i `EDU_DATA.dybde` er ikke selvforklarende, og jeg leste dem feil:

| Felt | Hva det faktisk er |
|---|---|
| `n` | **nivået**, 1–4 — må finnes som nøkkel i bankens `lvl` |
| `id` | unik nøkkel innenfor banken, og **lagringsnøkkel** for vurderingene |
| `k` | kategori, må finnes i bankens `cats` |

`visible()` filtrerer på `fLevels.has(q.n)`. Bruker du `n` som løpenummer og
`lvl` som nivå, forsvinner alt med `n` over 4 — og banken viser «Ingen spørsmål
matcher filteret» selv om tellingen på knappen er riktig, siden den teller
`items.length` direkte.

Det ble ikke oppdaget med én gang, fordi den første banken hadde nøyaktig tre
spørsmål nummerert 1–3, som alle tilfeldigvis er gyldige nivåer.

**Sjekk mot `fag/fie402/dybde.js` når du lager en ny bank.** Den er riktig.

## 7h. `dybdeBanks` må settes, ellers arves SAM3s tre banker

Samme mønster som deltabellen i 7f: `js/bundle-dybde.js` faller tilbake på
SAM3s hardkodede «Kort sikt / Lang sikt / Eksamensoppgaver» hvis manifestet
mangler `dybdeBanks`. Faget viser da tre knapper som ikke har data.

## 7i. Tre mobilfeil som lå i motoren, ikke i innholdet

Funnet ved å måle `scrollWidth − clientWidth` på hver rute i 375 px bredde.
Alle tre rammet også [[FIE402 Corporate Finance]] og [[SAM3 Makroøkonomi]].

**Brede tabeller strakk hele kapitlet.** Et grid-barn har `min-width:auto` som
standard og kan derfor ikke krympe under innholdets bredde — så den bredeste
tabellen bestemte bredden på all brødteksten. Rettet med `minmax(0,1fr)` og
`min-width:0`, pluss at `rullTabeller()` i `bundle-views.js` nå pakker hver
`table.data` i en `.tabell-scroll` ved visning. Gjøres ved visning og ikke i
manualen, så det virker for alle tre fagene uten å røre innholdet.

> [!warning] Samme feil kom tilbake i en ny modul
> Kapitteloppgavene rendret sin egen HTML og kalte aldri `rullTabeller()`, som da
> lå privat i kapittelvisningen. En løsningstabell på 379 px i en spalte på
> 277 px gjorde at siden kunne dras 53 px sidelengs. Hjelperen ligger nå i
> `S.u.rullTabeller`. **Enhver modul som setter inn innholds-HTML, skal kalle
> den.** Mål `scrollWidth − clientWidth` på 375 px med løsningene *åpne*, ikke
> bare på oppgaveteksten.
>
> Eksamenssettene hadde samme hull fram til 25. november 2026: en skjermingstabell i
> en FIE432-fasit skjøv siden 322 px sidelengs. `body()` i `bundle-sett.js` kaller nå
> `rullTabeller`.

**Pensumlisten klemte tittelen til 56 px.** `.chap-row` er et grid med fire
kolonner der to er `auto`. På mobil vant «Forstått / Usikker»-knappene med sine
182 px, og kapitteltittelen fikk resten. Under 560 px flyttes de ned på egen
linje.

**Sidetoppen dyttet knappene ut av skjermen.** Tittel og knapper ligger i samme
flexrad uten `flex-wrap`. Lange kapitteltitler skjøv «Usikker» utenfor kanten.

I tillegg var chips som fungerer som knapper 24 px høye. `button.chip` får nå
mer luft under 560 px — etikett-chips er `div` og treffes ikke av regelen.

> [!bug] Fagvelgeren kunne ikke rulles (rettet 30. september 2026)
> `#splash` er et fast lag over hele skjermen med `align-items:center` og uten
> `overflow`. Med fem fag ble velgeren høyere enn en telefonskjerm, og både toppen
> og bunnen ble kuttet uten at noe kunne rulles. Nå har laget `overflow-y:auto`, og
> kortet har `margin:auto`, som sentrerer når det er plass og starter øverst når
> det ikke er det. `align-items:center` på en beholder som kan bli for liten, er
> den samme feilen hvor som helst.

## 7j. `el()` svelget tall som eneste barn

`el(spec, attrs, ...children)` avgjør om andre argument er et barn eller et
attributt-objekt slik:

```js
if (attrs && (attrs.nodeType || Array.isArray(attrs) || typeof attrs === "string"))
```

Et **tall** passerer ingen av testene og ble derfor behandlet som attributter.
`for (const k in 3)` itererer ingenting, så tallet forsvant uten feilmelding.

`el(".cnum", 3)` ga altså en tom sirkel — og kapittelnumrene i pensumlisten har
vært blanke i **alle tre fagene** siden motoren ble skrevet. Ingen la merke til
det, fordi en tom grå sirkel ser ut som design.

`typeof attrs === "number"` er nå med i testen.

**Lærdom:** en `el()`-hjelper som stilltiende kaster bort argumenter, feiler
usynlig. Er du i tvil, send barn som eksplisitt tredje argument.

## 7k. Studieplanen må peke på arbeidet, ikke bare beskrive det

Dagvisningen kunne vise «Les og forstå» (fra `day.chapters`) og «Oppgaver i dag»
(fra `day.problems`, og bare for fag med oppgavebank). Et fag der arbeidet er å
kjøre en case eller en drill, hadde ingen måte å si det på — modulen viste mål og
begreper, og lot deg stå igjen uten en vei inn i noe.

`day.tasks` løser det: en liste med `{ t, sub, rute }` som rendres som «Gjør
dette», med avkryssing per linje og lenke rett inn i øvelsen. Avkryssingen ligger
i `state.active` under `dag-<n>-<i>`.

`rute` kan ha spørrestreng (fra 6. desember 2026): `#/trening?sjekk=…`,
`#/trening?temaer=…&modus=feil` og `#/sett?id=…&modus=exam`. Modulene som tar
imot, må bytte ut lenken med den rene ruten før de starter noe, ellers starter en
omlasting runden eller eksamenen på nytt. Se [[Moduler og visninger]] og
[[Eksamenssett-modulen]].

## 7l. Gjennomgangen som fant ni feller til

Etter at tre feil av samme slag dukket opp i det nye faget, ble hele motoren gått
gjennom systematisk. Ni til ble funnet, og alle er nå rettet.

**Aktive feil, i alvorlighetsrekkefølge:**

| Feil | Hva som skjedde |
|---|---|
| Quizmodus «Oppgave 2/3» | Hardkodet for alle fag. Caseintervju har alt på `oppg: 1`, så pool ble tom og `runScreen()` krasjet på `questions[0].ch`. To av fem moduser døde med «⚠️ Noe gikk galt» |
| `el()` og tallet 0 | Førstefiksen testet `attrs &&`, og 0 er falsy. `el(".cnum", 0)` ga fortsatt tom sirkel på kapittel 0 i alle tre fagene |
| Repetisjonsvekting 13–19 | `if (num >= 13 && num <= 19)` var **ubetinget** hardkodet, ikke en fallback. Alle fag fikk «Oppgave 3 — historisk svakest» |
| Død lenke til `/exam` | «Åpne eksamenstrening» rendret uten `hasModule`-vakt. FIE402 har `pastExam` på 23 av 25 moduler, men ikke ruten — klikket landet på dashbordet |
| Milepælkortet | Dagvisningens chip ble vaktet, dashbordkortet ikke. Caseintervju fikk en tom fet linje i 9 av 12 moduler |
| Synlig markup i escapede felt | 38 SAM3-dybdespørsmål, 28 FIE402-symboler, 8 flashcard-forsider, 17 kriterier |
| Dekkfilteret | «Mekanismer» og «Intuisjon» var hardkodet og ga tom kø i fag uten dem |
| XP-stigen | Endte på «Sensor» og «Nobelkandidat» også i et kurs om jobbintervjuer |
| «Dager fullført» | Sto slik også i fag som teller moduler |

**Latent, også rettet:** `daysPct()` delte på `plan.totalDays` uten vakt, og
`NaN` forplantet seg til beredskapsringen — «NaN % klar» på hver eneste side.
(Ringen ble fjernet 28. september 2026, men vakten i `daysPct()` står, fordi
Studieplan viser prosenten.)

> [!warning] To lærdommer om kontrollen selv
> **Min egen verifisering var feil to ganger.** Regexen `<[a-z]` fanger ikke
> `</b>`, siden det kommer en skråstrek etter vinkelparentesen — så en opprydding
> som bare fjernet åpningstagger ble godkjent som fullført. Bruk
> `</?[a-zA-Z][^>]*>`.
>
> **`textContent` inkluderer skjulte elementer.** En sveip som leter etter
> lekkasjer i teksten vil se innhold bak `display:none` — quizens modellsvar så
> ut til å lekke før avsløring, men gjorde det ikke.

## 7m. Drillen var kalibrert hardere enn faget den trener til

Meldt fra bruk: hoderegningen føltes for vanskelig. Den var det, og
sammenligningen mot kursets eget materiale viste hvorfor.

| | Drillen før | Casene i samme kurs |
|---|---|---|
| Tid per regnestykke | 25 sekunder, fast | **90–120 sekunder** |
| Antall ledd | 1 til 3, uten skille | 2 til 4 |
| Krav til presisjon | eksakt | avrundet, med retning oppgitt |

Verst var `19 × 41`, som krevde nøyaktig 779. **Det motsier kapittel 6**, som
lærer bort kompenserende avrunding: rund én opp og én ned, 20 × 40 = 800, juster.
Drillen straffet altså teknikken kurset nettopp hadde undervist i.

**Rettet:** `mcqRunner` leser nå tid per runde (`r.sek`) og faller tilbake på
`cfg.secs`. Banken er kalibrert i tre nivåer — 15–20 s for ettrinns ankere,
25–30 s for to ledd, 40–45 s for flere — og utvidet fra 12 til 20 oppgaver så det
finnes en stigning. Ingen oppgave krever lenger et eksakt tall der en case ville
tålt avrunding.

> [!warning] Sjekk dette for hver drill
> Sammenlign drillens tidspress og presisjonskrav mot det materialet den trener
> til. En drill som er hardere enn virkeligheten på **en annen akse** enn den
> skal trene, lærer bort feil vane — her: å jage desimaler i stedet for å runde
> av og gå videre.

## 7n. Spillregisteret var felles for alle fag

De sytten minispillene i `js/bundle-lyn.js` ble vist til alle fag, uansett om
faget hadde data til dem. Konsekvensen gikk begge veier:

- **Caseintervju** fikk «Skift eller glid? — kurveskift vs. bevegelse langs», som
  er ren makroøkonomi, pluss fire fliser som aldri kunne åpne seg fordi faget
  verken har symbolliste, økonomer eller aktiv læring.
- **SAM3 og FIE402** fikk de fire casespesifikke spillene som «Kommer snart».
  FIE402 lovet «14 spill åpner seg etter hvert» — fire av dem fantes ikke.

`manifest.lynGames` er nå en hviteliste, og `manifest.lynLabels` kan overstyre
navn, emoji og undertekst per spill. Utelates feltene, gjelder alle spill som før.

Alle tre fagene har nå **13 fliser hver**, og ingen av dem er døde.

> [!info] Gjenbruk av en bank under et annet navn
> Caseintervjus `shift`-bank inneholder ekte casematte — volumeffekt, priskutt,
> 72-regelen, nullpunkt — så spillet er beholdt under merkelappen «Regn eller
> avgjør». Første forsøk het «Hva skjer med tallet?», men banken har også fire
> rene vurderingsspørsmål, så navnet dekket bare seks av ti.

## 7o. Ikke rediger en fil en agent fortsatt eier

Under utvidelsen av struktureringsbanken rettet jeg to for lange rotnoder i
`_str-a.js` mens agenten som skrev filen fortsatt jobbet. Den oppdaget
endringene som ekstern korrupsjon og **gjenopprettet originalene** — helt riktig
av den, men rettelsene var borte, og de lange nodene ble med inn i banken.

Fanget fordi validatoren ble kjørt på nytt etter sammenslåingen og flagget de
samme to igjen.

**Regelen:** rediger aldri en fil mens en agent skriver til den. Vent til
notifikasjonen, eller gjør rettelsen i målfilen etter sammenslåing. Det samme
gjelder delte mellomkataloger — en av agentene meldte at scratchpad-en ble
overskrevet av en søsteragent midtveis.

Se også 7p om samme mønster: k9 og k14 ble skrevet om fire minutter etter at
manualen var bygget.

## 7p. En eksplisitt `modules`-liste garanterte ikke at dataene fantes

`has()` i `js/boot.js` returnerte tidlig når faget listet modulene sine
eksplisitt, og hoppet dermed over datasjekken for `/sett`, `/caser`, `/mock` og
`/historier`. Et fag som **listet** en av dem uten å ha data, fikk en
menyoppføring som bare kunne vise «ingen sett ennå» — samme døde flis som
lynspillene hadde i 7n.

Oppdaget da FIE432 ble registrert med `/sett` i lista mens `sett.js` ennå var tom.
Datasjekken kjører nå **først**, uansett hva manifestet sier: en eksplisitt liste
er en ønskeliste, ikke en garanti. SAM3, FIE402 og Caseintervju er upåvirket —
alle har data for det de lister.

## 7q. En agent som melder en feil, kan ta feil selv

Agenten som skrev dybdebanken «finans» meldte to regnefeil i k16. **Den ene var
ekte, den andre var ikke det** — og forskjellen er verdt å kjenne igjen.

*Den falske:* «Manualen skriver 280 000 × 11,2578 = 3 152 184, men eksakt
annuitetsfaktor gir 3 152 179.» Manualen oppgir selv faktoren avrundet til
11,2578, og 280 000 × 11,2578 **er** 3 152 184. Femkronersavviket er avrundingen
av den oppgitte faktoren, ikke en feil. Å «rette» summen til 3 152 179 ville
gjort det viste regnestykket galt for leseren som taster det inn.

*Den ekte:* `12 × 16 104,65 − 150 000 = 43 256` som avdrag første år. Riktig
regnet, men 150 000 er 5 % av hele lånet, og saldoen faller for hver termin.
Rentene er 148 995, avdraget 44 261.

Skillet: den falske klaget på **presisjon i et tall manualen selv har avrundet**,
den ekte på **en premiss som er feil**. Regn alltid om selv før du retter — og
regn om med manualens egne oppgitte mellomtall, ikke bare med full presisjon.

> [!tip] Den ekte feilen ble avslørt av at kapitlet motsa seg selv
> 16.1 advarer eksplisitt mot at 150 000 «bare er renten på et evig lån», mens
> 16.5 brukte akkurat det tallet som første års renter. Når to steder i samme
> kapittel er uenige, er minst ett av dem galt — og det er en sjekk ingen
> aritmetikkontroll kan gjøre, fordi begge regnestykkene er riktig regnet.

## 7r. `node --check` er en syntakssjekk, ikke en referansesjekk

Hver bundle er sin egen IIFE. En hjelper deklarert med `const` inni én av dem er
usynlig for de andre — men `node --check` sier ingenting, fordi filen er
syntaktisk feilfri. Feilen dukker først opp når linjen faktisk kjøres.

Slik skjedde det: `tellord()` ble skrevet i `bundle-notebooklm.js`, og en senere
retting av entallsformen i `bundle-kapitteloppgaver.js` kalte den derfra.
`node --check` var grønn på begge filene. Listevisningen krasjet med
«Can't find variable: tellord» så snart den ble åpnet.

Hjelperen bor nå i `S.u` i `bundle-core.js`, som er stedet for akkurat dette.

> [!warning] Testing av feil skjerm er ikke testing
> Jeg åpnet `/kapitteloppgaver/19` etter rettingen og så at den virket. Feilen lå
> i `/kapitteloppgaver`, listevisningen, som jeg ikke åpnet. En modul har ofte to
> visninger, og den ene kan være hel mens den andre er knust.

**Rutinen som fanger det:** gå gjennom hver rute etter en endring i `js/`, ikke
bare den du nettopp rørte. Det tar sekunder i konsollen:

```js
for (const r of [...new Set([...document.querySelectorAll('[data-match]')].map(n => n.dataset.match))]) {
  location.hash = '#' + r;
  await new Promise(x => setTimeout(x, 380));
  const t = (document.querySelector('.content').innerText || '').trim();
  if (t.includes('Noe gikk galt') || t.length < 40) console.warn('BREKKER:', r);
}
```

Kjør den for **alle fem fagene**. En endring i `bundle-core.js` treffer alle, og
fag-id-ene er `sam3`, `fie402`, `case`, `fie432` og `fie459` — merk at
Caseintervju heter `case`, ikke `caseintervju`.

## 7s. Svar på oppgaver som ikke finnes lenger

Oppgave-id-en er lagringsnøkkelen. Da k6-1 og k6-2 i FIE402 ble erstattet av
k6-6, ble eventuelle gamle svar liggende i `exams["kapoppg-6"].valg`, og
`besvart()` talte alle nøklene der. Kapitlet sto som «Påbegynt · 2 av 4
besvart» uten at noen av dagens fire oppgaver var rørt.

Nå teller `besvart()` bare id-er som finnes i settet. `ferdig()` og `resultat()`
gikk allerede over dagens oppgaver. **Regelen:** en oppgave som skrives om, får
ny id. Den arver aldri den gamle, for da ville et gammelt svar og en gammel
poengsum havne på en ny oppgave.

## 7t. Kursplanen er ikke fasiten, PDF-ene er det

Forfatterspeken §9.6 sa at «2017H MC6» var oppdiktet, fordi kursplanen bare
lister 2017H MC1–5. Men 2017F.pdf *er* høsten 2017, og spørsmål 6 finnes: et
tvillingfirma med gjeldsbeta 0.4. Revisjonen målte sitatene mot kursplanen,
ikke mot kilden.

Det samme gjorde agentene i gjennomgangen av kapitteloppgavene. Fire av deres
påstander falt da de ble sjekket mot `FIE402_Corp_course_files/`: H2025 E4(a),
2015 P4, H2025 E5(b) og en påstått identitet i k12-3. Motsatt var de juridiske
påstandene om norske ASA-er riktige, og de ble bekreftet ordrett på Lovdata før
noe ble endret.

**Rutinen:** et eksamenssitat sjekkes mot PDF-en, en lovpåstand mot Lovdata, og
en påstått feil i et regnestykke regnes om med oppgavens egne mellomtall (7q).
Kursplanen er et kart, ikke kilden. Merk også at vårsettet 2024 med fasit heter
`2024V - S.pdf`, mens `2024 - S.pdf` og `2025 - S.pdf` er Kurbatovs **nøkler** til
høsten 2024 og 2025. Før 14. november 2026 lå vårsettet under navnet `2024 - S.pdf`.

## 7u. «Sentrale eksamenstemaer» var null i to fag

Repetisjonsmotoren løftet kapitler etter hvor mange tidligere eksamensoppgaver
som var koblet til dem, via `S.data.exams.tasks`. Bare SAM3 har den koblingen.
I FIE402 og FIE432 var frekvensen null for hvert kapittel, så faktoren gjorde
ingenting, mens repetisjonssiden lovet at sentrale eksamenstemaer ble vektet opp.

Nå bruker motoren `examWeights` når faget har dem. **Et løfte i UI-teksten er en
påstand om data.** Sjekk at dataene faktisk finnes i hvert fag teksten vises i,
som i 7p.

## 7v. Én om gangen brøt oppgaver som viste til hverandre

Da kapitteloppgavene gikk fra én lang side til én oppgave om gangen, sluttet
seks FIE432-oppgaver å gi mening. De skrev «samme marked som over» eller «som i
forrige oppgave» og hentet tallene sine derfra. På en side der bare én oppgave
vises, peker det på ingenting, og oppgaven kan ikke løses.

Ingen kontroll fanget det, fordi hver oppgave var gyldig hver for seg. Den blinde
gjennomgangen gjorde det, fordi den som løser uten fasit merker at et tall mangler.
Nå avviser `sjekk-kapitteloppgaver.js` slike henvisninger.

**Regelen:** en visningsendring kan gjøre innhold ugyldig. Når motoren endrer
*hvordan* noe vises, søk gjennom innholdet etter det den gamle visningen tok for
gitt.

## 7w. Lovpåstander sjekkes på Lovdata, også de som står i manualen

Tre juridiske feil i FIE432 sto likt i manualen og i oppgavene, fordi oppgavene
var skrevet fra manualen:

- **Kreditfradrag uten skatteavtale.** Manualen sa at uten avtale blir det
  dobbeltbeskatning. Skatteloven § 16-20 gir ensidig kreditfradrag også uten
  avtale. Det rammet 13.1, 13.3 og k13-3/k13-4.
- **Ektefeller i giftermålsåret.** k7-15 behandlet et par som giftet seg i
  fjor, som om de var gift hele året. Etter sktl § 2-12 bokstav a skattlegges
  ektefellene hver for seg det året de gifter seg. Oppgaven er skrevet om.
- **Utbytte tilordnes den som eier aksjen når utdelingen vedtas**, ikke den som
  eier den 31.12. Det er skjermingsfradraget som følger eieren 31.12. 5.4 og
  k5-5 blandet de to sammen.

Alle tre ble oppdaget av agenter og kontrollert mot kilden før noe ble endret: de
to første ordrett på Lovdata, utbytteregelen i Skatte-ABC slik
Skatteklagenemnda siterer den («på det tidspunktet utdelingen ble besluttet»). Det motsatte skjedde også: to påstander fra agenter falt da de ble sjekket
mot kilden (7q, 7t). **Rutinen:** en regel som står i manualen, er ikke bevist av
at den står der. Oppgaver som skrives fra manualen, arver feilene dens, og en
blind gjennomgang av oppgavene er også en gjennomgang av manualen.

**Kursfasiten kan også avvike fra loven.** Sensorveiledningene til H2022 og H2024
sier at § 10-71 gir oppgjør på både selskaps- og aksjonærnivå når et selskap
flytter ut. Lovteksten nevner bare selskapets eiendeler. Da gjelder samme regel
som for femårsregelen: fasitsvaret står der eksamen gir poeng for det, men
forklaringen sier hva loven sier, og en øvingsoppgave lages slik at svaret er
riktig under begge lesingene.

## 7x. FIE432-manualen bygges fra fragmenter — rett i fragmentene

`FIE432_Manual.html` lages av `tools/fie432-bygg-manual.py` fra
`fag/fie432/_fragmenter/kN.html`, og byggingen overskriver hele fila. Rettinger
gjort direkte i den bygde fila forsvinner ved neste bygging uten at noen merker
det. Det skjedde nesten 24. september 2026: 22 rettinger og et nytt gjennomregnet
eksempel lå bare i den bygde fila før de ble overført.

**Kontrollen:** bygg til en kladdefil og sammenlign med `FIE432_Manual.html`. Er
diffen tom, er fragmentene og manualen i takt. FIE459 er bygget på samme måte, med
`tools/fie459-bygg-manual.py`. SAM3 og Caseintervju har ingen fragmenter; der er
manualfila selve kilden.

**FIE402 er et mellomtilfelle.** `FIE402_Manual.html` er nøyaktig `_hode.html` +
`k0.html` … `k29.html` + `_hale.html` fra `fag/fie402/_manual_arbeid/` (sjekket med
`cmp` 22.11.2026). Rett i fragmentene og sett sammen med `cat` i den rekkefølgen.
Fragmentmappa er gitignorert, så den finnes bare lokalt; den committede manualen er
kopien som overlever.
**Ikke bruk `tools/bygg-manual.py` på FIE402**: den skriver et annet hode
(`lang="no"` og uten `_hode.html`). Kontroller med `python3 tools/sjekk-manual.py
FIE402_Manual.html`.

## 7y. Fasiten var oftest det lengste alternativet

Fallgruve 7c på en annen akse. Da kjernepensum for FIE402 ble skrevet, var
fasitposisjonene trukket på forhånd og helt jevne, 10/10/10/9. Likevel løste en
blind gjennomgang alle 39 sjekkene, og la merke til at **fasiten var det lengste
alternativet i 26 av dem**. Den som alltid velger det lengste, får to av tre
riktige uten å kunne faget.

Årsaken er den samme hver gang: forfatteren skriver det riktige svaret med hele
begrunnelsen og de gale som korte påstander. Rettingen var å flytte begrunnelsen
fra fasiten inn i forklaringen, og gi et galt alternativ en plausibel begrunnelse
av samme lengde. Etterpå var fasiten lengst i 10 av 39, 26 %, og kortest i 6.

`tools/sjekk-kjerne.js` melder nå FEIL når fasiten er lengst i mer enn 40 %, og
ADVARSEL per spørsmål der den er over 1,3 ganger det lengste gale alternativet.

> [!warning] Advarselen ble overkorrigert
> I FIE432 fikk agentene beskjed om at fasiten ikke skulle være det lengste
> alternativet. Resultatet ble **0 av 38**: fasiten var aldri lengst, og da lærer
> leseren å stryke det lengste. Kontrollen melder derfor også FEIL under 10 %, og
> spesifikasjonen sier nå «rundt én av fire». Ni fasiter ble forlenget litt, uten
> ny mening, til 9 av 38. Et forbud skaper en ny skjevhet; be om en fordeling.

**Samme skjevhet ligger i tre av quizene**, målt 28. september 2026: SAM3 66 %,
FIE402 61 % (151 av 246) og Caseintervju 53 %. FIE432 og FIE459 er under 30 %.
Det er ikke rettet ennå; se [[Åpne spørsmål og neste steg]].

## 7z. En case kan avsløre seg selv før tiden

PwC-casene ble skrevet av seks agenter som hver kontrollerte sin egen case, med
null feil i strukturkontrollen og alle tall regnet i Python. En uavhengig
kontrollør per case, med **blindtest** (les bare materialet og spørsmålet, svar,
og åpne så fasiten), fant likevel det samme mønsteret i nesten alle:

| Lekkasje | Hvorfor den er lett å overse |
|---|---|
| Fasit og krav for tidlige trinn nevnte detaljen som skulle bite senere | Fasit og krav vises etter hvert trinn. En lesetid med kravet «Du noterer at tallene er før returer» gjør at fella tre trinn senere aldri biter |
| Egne titler på trinnknappene («Per ordre», «Kapasitet», «Feilkildene») | Raden vises fra første skjerm og forteller hva intervjueren skal spørre om |
| `blurb` og `label` navnga mekanismen eller innvendingen | De vises i biblioteket før casen starter |
| Regnetrinnet viste ✓ eller ✗ før fasiten | Du kunne prøve deg fram til riktig tall, og «feil tall gir Delvis» ble tomt |
| Krav som gjaldt noe spørsmålet ikke spurte om | Et perfekt svar på spørsmålet ga Delvis |
| Modellsvaret «på ett minutt» var 270–390 ord | Et forbilde som er tre ganger for langt, lærer bort det motsatte |

Motoren tar nå to av dem: egne trinntitler vises først når du er kommet til
trinnet, og regnesvaret sjekkes først når utregningen åpnes. Resten er regler i
`docs/case-pwc-spek.md`, og `tools/sjekk-caser.js` varsler når syntesen er over
170 ord.

> [!warning] En rettelse kan regne på feil grunnlag
> I hjemmetjenestecasen fant kontrollen at to tiltak overlapper: et besøk som
> faller bort, kan ikke også bli tre minutter kortere. Riktig, men overlappen ble
> trukket fra **dagens** besøk, mens gapet den ble holdt mot, gjelder **2030**, med
> 1 800 flere besøk som også blir kortere. De to opphever hverandre. Rettelsen
> gjorde et overskudd på rundt 2 millioner til et «kronegap» på 0,6, og jeg ba
> forfatteren si gapet rett ut i anbefalingen. Etterkontrollen fant det. Når en
> rettelse endrer et regnestykke, sjekk at den bruker samme år, volum og grunnlag
> som tallet den sammenlignes med (se også 7q).

**Lærdommen:** en forfatter kan ikke blindteste sin egen case, fordi hun vet
svaret. Kontrollen må gjøres av noen som ikke har skrevet den, og den må lese i
samme rekkefølge som kandidaten. Det samme gjelder premisser: 1,4 millioner småhus
besto hver aritmetikkontroll, men var feil hos SSB (se [[Caseintervju]] og 7q).

## 7æ. Stigende tall låste fasiten på samme plass

Eksamen setter talloptionene i stigende rekkefølge, og byggeren for
eksamenstreningen gjorde det samme. Første familie fikk fasiten på C i alle åtte
variantene: fellene er laget av de samme feilene hver gang, så de ligger alltid på
samme side av svaret. Den som lærer posisjonen, trenger ikke faget. Byggeren
stokker nå alt med jevn fasit på A–D; stigende rekkefølge må velges eksplisitt,
og `tools/sjekk-trening.js` advarer når én families fasit står på samme plass i
over 60 % av variantene. Flere skribenter fant det samme på rangplass: fasiten var
«alltid nest lavest» eller «alltid høyest» i en familie, og fikk en ny felle på
den andre siden.

## 7ø. To alternativer som bare skilte seg i store og små bokstaver ble regnet som like

Byggeren sammenlignet alternativene med `.lower()`, og avviste dermed
«(R − r)/R» og «(R − r)/r» som like. I formelspørsmål er det nettopp det som er
forskjellen (P og p, R og r). Sammenligningen skiller nå store og små bokstaver og
holder senket og hevet skrift adskilt. Samme lærdom for alt som normaliserer tekst
før en likhetstest: tenk på hva normaliseringen kaster.

## 7å. Språksjekken så ikke kommaet etter en tagg

`sjekk-trening.js` byttet tagger med mellomrom før den lette etter komma foran
«og». «r<sub>e</sub>, og» ble da «r e , og», og regelen bommet. Inline-tagger
fjernes nå uten mellomrom. En skribent fant det med sin egen strengere sjekk. Når
en kontroll leter etter tegn ved siden av hverandre, må den ikke sette inn noe
mellom dem.

## 8. Filer som ikke er koblet til noe

- `SAM3_oppgavebank_2.html` — frittstående side, ikke referert fra koden
- `SAM3 Oppgavebank MC/` — tom mappe, ingen referanser

(`.claude/launch.json` var også feil, men ble rettet 19. august 2026 og peker nå
på `tools/serve.py`. `serve.py` leser porten fra `PORT` når den ikke får et
argument, slik at forhåndsvisningen kan velge en ledig port når 4178 er opptatt.)

## 9. Supabase-adressene følger ikke med på navnebytte

Site URL og Redirect URLs må oppdateres manuelt i Supabase når Pages-adressen
endres, ellers går glemt-passord-lenker til en død adresse. Se [[Supabase]].

## 10. `.gitignore` ignorerer `.claude/`

Prosjektinnstillinger for Claude Code følger altså ikke med repoet. Bevisst nok,
men verdt å vite hvis noe «mangler» på en annen maskin.

## 11. Markdown-tegneren i Spør Claude må alltid gå framover

`md()` i `js/bundle-claude.js` kjøres på hele svaret for hver bit som strømmer
inn. Første versjon (12. oktober 2026) frøs hele siden: en linje som startet med
`|` uten å slutte med `|` ble verken lest som tabell eller som avsnitt, og løkka
sto stille. Det skjer hver gang Claude strømmer en tabell (den siste raden er
halvferdig) og i tekst som «|ρ| ≤ 1». Panelet og resten av siden sluttet å svare,
og bare omlasting hjalp.

Rettet ved at et avsnitt alltid tar med første linje, og ved at den siste, ufullstendige
linjen under en tabell regnes som tabellrad. Endrer du `md()`: hver gren i
hovedløkka må øke `i`. Test med prefiksene av tilfeldige markdown-biter, slik et
svar ser ut underveis, ikke bare med ferdige svar.

## 12. En felle kan røpe svaret uten å nevne det

I «Prøv igjen» vises fella for alternativet du valgte, før fasiten. `sjekk-trening.js`
stopper feller som nevner teksten i det riktige alternativet eller et tall som bare
står der (43 i oktober 2026). Agentene fant om lag 90 til som kontrollen ikke kan se:
- påstandsspørsmål der fella for «Bare II» sier «påstand I er riktig»
- «Riktig tall, men …» eller «Riktig brøk, men retningen snudd»
- et mellomtall som gir fasiten med én multiplikasjon

Skriver du nye feller: si hva som er galt med *dette* valget, ikke hva som er riktig.

## 13. Tekstuttrekk fra pptx mister formlene

Formler i PowerPoint ligger som egne objekter og forsvinner i et vanlig tekstuttrekk.
FIE432-banken ble bygget fra et uttrekk uten dem. Derfor lærte den bort den eldre
inntektsskiftingslikningen fra eksamensfasitene i stedet for forelesningens 2026-form.
Det rettede uttrekket ligger i emnemappens `_claude/tekst/`. Sjekk formler mot det.

## 14. Ingen Supabase-kall rett i onAuthStateChange

Supabase-biblioteket holder innloggingslåsen mens varslingen i
`client.auth.onAuthStateChange` kjører. Et kall som trenger økten (`getSession`,
lagring, tabeller), venter på den samme låsen og henger for alltid, uten feilmelding.
Det skjedde med de private fagene 16. oktober 2026: de sto på «Henter …», og «Hent på
nytt» gjorde ingenting. Legg kallene i `setTimeout(() => …, 0)` i varslingen, og gi
nettverksjobber et tidsavbrudd med en feilmelding.

## 15. Planleggeren leser eksamenssettene selv

Den private planleggeren (`fag/privat-planlegger/planlegger.js`) leser
`EDU_DATA.sets` direkte for mestringen, settlista og dagens mål. Den velger hva som er
prøve og hva som er «ekte eksamen» ut fra `kind`. Da deleksamenene kom 21. november
2026, ville den sett 25 sett uten oppgaver (de har bare `lån` i rådataene) og regnet
dem som ekte eksamener. Den leser nå gjennom `S.views.sett.alle()` og regner
`kind: "del"` som prøve uten anslag (versjon 30).

**Regelen:** et nytt `kind` eller et nytt felt i eksamenssettene må også inn i
planleggeren. Den ligger utenfor repoet (`fag/privat-*` er i `.gitignore`), så et søk
i `js/` finner den ikke. Endringen virker først når den er lastet opp med
`python3 tools/last-opp-privat.py opp privat-planlegger`.

## 16. Forhåndsvisningen får ikke lese Dokumenter-mappa

Prosjektet ligger under `~/Documents`. macOS gir ikke forhåndsvisningen i
Claude-appen tilgang dit: `tools/serve.py` stopper med «Operation not permitted».
Python klarer ikke engang `os.getcwd()`. Forhåndsvisningen leser dessuten
`launch.json` i økta sin rotmappe (`NHH/.claude/`), ikke prosjektets.

Det som virket 21. november 2026: kopier `index.html`, manualen, `js/` og `fag/` til
scratchpad-mappa med `rsync` og start en midlertidig oppføring med `/bin/sh -c "cd
<kopien> && exec python3 -I -m http.server <port>"`. Skallet må bytte mappe før
Python starter. Fjern oppføringen etterpå. Synk kopien på nytt etter hver endring.

**Bruk aldri port 4179 eller 4178 til å teste (8. desember 2026).** localStorage følger
opprinnelsen (port), og Magnus er innlogget på `localhost:4179` fra en tidligere økt.
En test der ga en gammel lokal kopi av eksamenstreningsrunden, som ble synket opp
og slettet de 14 svarene han nettopp hadde gitt på telefonen. `trening:okt` er én
nøkkel, og nyeste `savedAt` vinner hele nøkkelen. Bruk en fast ubrukt port
(`autoPort: false`, for eksempel 4183) og sjekk at sidefeltet sier «Ikke innlogget»
før du klikker eller trykker noe.

## 7z. proveN_regn.py skriver filer når det kjøres

Regneskriptene for prøveeksamenene (`fag/fie402/_prove/proveN_regn.py`) skriver
`proveN.json` og `proveN_oppgave.md` ved siden av seg når de kjøres. JSON-filen er bare
mellomlager for `tools/flett-prove.py` og skal slettes etterpå (sett.js er kilden). Skal du
bare lese tallene, kjør en kopi i scratchpad. Det skjedde 22.11.2026: agentene som lagde
svar-dataene la igjen `prove3.json` og `prove6–9.json`.

## 17. NotebookLM-kildene regner ut tall Kurbatov aldri sa

Kildene i `7. Semester/FIE402 Corporate Finance/NotebookLM-kilder/` er sammendrag skrevet fra
lysbildene og opptakene. De fyller ut regnestykker selv. Kilden for forelesning 11 (og 14) sier at
butikkens exit-klausul er verdt 108 588 − (−46 018) = 154 606. Kurbatov regner aldri ut det, og
sier om butikken i opptak 14 (1:23:28): «Originally, if we have to commit for life, we would not
take it.» Uten klausulen står firmaet utenfor, så klausulen måles mot 0, slik Kurbatov også sier i
oppsummeringen (opptak 18, 1:08:11). Feilen havnet både i sjangerstige 108 (steg 4) og i to av
oppgavene i Øv uten stopp før en kontrollør fant den 23. november 2026.

**Regelen:** Skal noe tilskrives Kurbatov («Kurbatov says», «as in Kurbatov's example»), les det i
Panopto-tekstingen (`Forelesninger/Teksting fra Panopto/`) eller på lysbildet, ikke i sammendraget.
Et tall eller en konklusjon som bare står i NotebookLM-kilden, er kildens egen.

Samme regel gjelder formler: τ*<sub>d</sub> = (τ<sub>d</sub> − τ<sub>g</sub>)/(1 − τ<sub>g</sub>) og
r<sub>D</sub> = y − p·L kom fra læreboka, ikke fra Kurbatov, og ble drillet som eksamensstoff til
23.11.2026. Før en formel blir regnefamilie eller eksamensoppgave: finn den på lysbildet, formelarket
eller i tekstingen.

## 18. flett-mk.py skriver alt fra MÅ KUNNE og ut på nytt

`tools/flett-mk.py --skriv` kutter `fag/fie402/sett.js` ved merket MÅ KUNNE og skriver blokken
på nytt sist i filen. Alt som står etter merket, forsvinner. Prediksjonseksamenene
(`tools/flett-pred.py`, 28. november 2026) står derfor rett **før** MÅ KUNNE, og verktøyet
setter dem inn der. Legger du til en ny blokk i `sett.js`, plasser den foran MÅ KUNNE.

## 19. Oppgavene i studieplanen er nøklet på plassen i lista

Avhukingen av «Gjør dette» lagres som `active["dag-<n>-<i>"]`, der `i` er plassen i
`tasks`. Fjerner eller flytter du en oppgave i en dag som er i bruk, flytter alle
avhukinger etter den seg til feil oppgave. Legg nye oppgaver sist, eller flytt hakene
med. Oppgaver som lenker til en sjekk (`?sjekk=<id>`) hukes av av sammendraget i
`trening:sjekk:<id>` og er ikke avhengige av plassen (8. desember 2026).

## 20. Den lokale testserveren mister skript når flere sider lastes samtidig

`python3 -m http.server` tar bare noen få forbindelser i kø. Laster tre testsider samtidig, faller tilfeldige skript ut, og
siden viser feil som ikke finnes i appen: «Cannot destructure property 'el'», eller «Noe gikk galt» på forsiden i
[[FIE400 Investments]] når `js/bundle-temakart.js` mangler. Kjør siden alene før du leter etter feilen i koden
(23. desember 2026).
