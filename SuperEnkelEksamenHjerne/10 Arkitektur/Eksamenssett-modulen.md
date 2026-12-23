---
tags: [arkitektur, moduler, eksamen]
oppdatert: 2026-12-23
---

# Eksamenssett-modulen

`js/bundle-sett.js`, rute `/sett`. Kjører hele tidligere eksamenssett på to måter.
Laget for [[FIE402 Corporate Finance]] i august 2026, men fagnøytral: enhver fag
som fyller ut `EDU_DATA.sets` får den. Fag uten sett får den **skjult automatisk**
— `has("/sett")` i `js/boot.js` sjekker at det finnes data, så
[[SAM3 Makroøkonomi]] er upåvirket.

## De to modusene, og hvorfor de er forskjellige

**Øvingsmodus.** Én oppgave om gangen. Fasiten er låst bak knappen «Jeg har
skrevet svaret — vis løsningen». Låsen er hele poenget: å lese en løsning man
ikke har forsøkt på gir gjenkjennelse, ikke kunnskap. Teksten over knappen minner
om at eksamen er penn og papir, så forsøket skal gjøres på papir.

**Fasit for én deloppgave om gangen** (fra 21. november 2026). Magnus ville kunne
sjekke a) før han regner b), siden deloppgavene bygger på hverandre og én feil
ellers forplanter seg gjennom resten. Under hver deloppgave står «Vis fasit for a)»
(«Rett a)» for flervalg). Den åpner løsningen for den delen og retter et flervalgsledd
med en gang, med feilen ført inn i «Usikre og feil». De åpnede delene lagres i `åpne`.
Når alle er åpnet, regnes oppgaven som åpnet (`revealed`). Da kommer poengraden og
«Prøv på nytt» som før. Knappen nederst heter da «Vis fasit for resten»,
og «Prøv på nytt» står der også, så du kan lukke delene igjen. Eksamensmodus er
uendret.

**Skjul fasiten igjen** (fra 25. november 2026). Det grønne fasitpanelet har
«Skjul fasit» i overskriften. Trykk på knappen eller overskriften, så står bare
en smal stripe igjen («Løsning a) · Vis fasit»). Det gjelder hver deloppgave, hel
oppgave og samlet kommentar, i øving og etter levering. Skjulingen er bare visning:
fasiten regnes fortsatt som åpnet, så poeng, retting og «Usikre og feil» endres ikke.

**Riktig svar gir lukket fasit.** Magnus ville bare se fasiten der han bommet.
Fasiten starter lukket når delen er rettet automatisk (flervalg eller innført svar)
og er helt riktig (`riktigDel`, som leser `leddStatus`). Feil, delvis riktig,
ubesvart, «Vet ikke», ikke rettet ennå og merket usikker gir åpen fasit.
Selvvurdering teller ikke, fordi du trenger fasiten for å sette poeng. Hel oppgave og
«Samlet kommentar» er lukket bare når alle delene er riktige (`alleRiktige`).

Ditt eget valg går foran og ligger i minnet (`fasitValg`, et Map med nøkkel
`"<settId>|<n>|<del>"` og true for lukket). Det overlever at visningen tegnes på nytt,
men ikke at siden lastes på nytt. En ny retting av delen (`lagreRett`) og «Prøv på
nytt» fjerner valget, så det nye svaret avgjør igjen. Panelet byttes i DOM-en uten ny
tegning, så siden ikke hopper.

**Kortsvar i «Per del»** (fra 26. november 2026). `EDU_DATA.perDel.kortsvar = { del,
navn, tekst }` gir et eget valg før Del 1, 2, 3 med settene som har den del-verdien. En
oppgave et kortsvarsett låner, tas ut av de andre deleksamenene i `SETS()`
(`utenKortsvar`), så den bare står ett sted. Er alle oppgavene i en deleksamen lånt, skjules den helt (fra 1. desember 2026; brukt av kildesettene `del1-k1`, `del2-k1` og `del3-k1`). Oppgavene som blir igjen, beholder `n` (lagringsnøkkelen)
og får `visN` til visning. Alt som viser et oppgavenummer, bruker
`nrAv(ex)`: hodet, navigasjonen, usikre-lista, Claude-prompten og kopiteksten. Poeng,
minutter (samme minutter per poeng som før) og «N oppgaver» regnes om. «Hentet fra»
lages på nytt når den var laget av lånene. `tools/sjekk-sett.js` godtar at et kortsvarsett
låner en oppgave en deleksamen også låner, men ikke at to kortsvarsett låner den samme.
Unntaket er arten `dag` (fra 29. november 2026): et dagsutvalg som med vilje låner
kortsvar som også står i andre kortsvarsett. Arten står først i `perDel.arter`, så
utvalget vises øverst under Kortsvar. Fremdriften lagres per sett, så det som gjøres i
utvalget, merkes ikke i settet oppgaven ellers står i.

**Rettingen brukes også av Problem sets** (fra 25. november 2026). `S.views.sett.retting`
eksporterer svarfeltene, «Rett a)», resultatet, «Rett på nytt», usikker-knappen,
`riktig` og «Kopier det jeg ikke kunne» (`kopierRad(sets, { kilde })`). En annen modul
bygger et sett i samme form og får alt dette uten egen kode. Lagringen skjer under det
settets id, så id-en må ikke krasje med et eksamenssett. Se [[Moduler og visninger]].

**Eksamensmodus.** Hele settet vises samtidig med nedtelling fra settets egen
tid. **Ingen fasit er nåbar noe sted** før «Lever besvarelsen». Etterpå åpnes alle
løsningene samtidig, og man poengsetter seg selv oppgave for oppgave mot
kriterielisten. Dette speiler det som faktisk feller folk: 100 poeng på 180
minutter er 1,8 minutter per poeng, og delsvarene bygger på hverandre.

Bytter du fra øving til eksamen etter å ha åpnet fasit på en oppgave, spør
modulen om du er sikker — settet gir da ikke lenger et ekte bilde.

## Datamodellen

```js
EDU_DATA.sets = [{
  id: "h2025",              // stabil — lagringsnøkkel, endres aldri
  label: "Autumn 2025", date: "2025-12-08",
  minutes: 180, points: 100,
  format: "6 exercises · no multiple choice",
  note: "…kontekst som vises på settkortet (HTML er lov, også i facts)…",
  exercises: [{
    n: 1, title: "Options", points: 12, topic: "Options",
    chapters: [21, 23],     // kapitler oppgaven bygger på
    body: "<p>…oppgaveteksten som HTML…</p>",
    parts: [{ label: "a", points: 4, body: "<p>…</p>",
              solution: "<p>…</p>", criteria: ["…", "…"] }],
    solution: "…",          // brukes når oppgaven ikke har deloppgaver
    criteria: ["…"],
  }],
}];
```

`body`, `solution` og `parts[].body` rendres som **rå HTML** i en `.prose`-blokk —
det er derfor matematikken kan settes ordentlig med `<sub>`, `<sup>` og
`<table class="data">`. `criteria` er en liste over hva som må være med for full
uttelling; den vises som punktliste under løsningen.

### Ett sett per fil (FIE400, bygg 310)

I [[FIE400 Investments]] ligger hvert sett i sin egen fil, `fag/fie400/_sett/NN-<id>.js`, og `tools/bygg-sett.py fie400`
setter dem sammen til `sett.js` i rekkefølgen NN. Da kan flere skrive samtidig. `tools/sjekk-sett.js` tar både hele faget
og én fil, og `tools/sjekk-svar.js` leser `_sett/` når mappen finnes. Rett alltid i `_sett/`, aldri i `sett.js`.

## Flervalg rettes automatisk

Lagt til 3. september 2026 for [[FIE432 Personlig økonomi]], der alle
eksamener siden 2020 er ren flervalg. En oppgave eller deloppgave med `options`
og `answer` tegnes med quizens alternativknapper og rettes ved avsløring
(øving) eller levering (eksamen):

```js
{ n: 1, title: "Skjerming", points: 1, body: "<p>…</p>",
  options: ["<p>100</p>", "200", "300"],   // rå HTML, som body
  answer: 1,                                // indeks — eller [0, 1] når fasiten godtar flere
  solution: "<p>…</p>" }
```

Poeng: riktig gir oppgavens poeng, galt gir poeng × `wrongFactor`, ubesvart 0.
Faktoren er 0 der feil svar ikke straffes, og −1/3 i formatet med minuspoeng
(3 for rett, −1 for feil, fire alternativer — forventet verdi av å gjette
blindt er null). Settet setter forvalget i `set.mc.wrongFactor`; i
eksamensmodus velges den per økt med en avkrysning på startkortet, så et eldre
sett uten straff kan kjøres slik eksamen faktisk blir. Valget lagres i
`<settId>-run.wrongFactor`.

Valgene lagres i `<settId>-e<n>.valg` som `{ "<deletikett>": indeks }` (nøkkel
`""` for en oppgave uten deler). Å klikke det valgte alternativet en gang til
fjerner svaret — med minuspoeng er «blankt» en ekte strategi. Den automatiske
poengsummen skrives inn som oppgavens `score`, så sum, ring og settkort
trenger ikke vite om flervalg. Åpne oppgaver i samme sett vurderes fortsatt selv.

Resultatkortet viser også hva settet ville gitt under den *andre* regelen —
så du ser hva gjettingen kostet eller ville kostet.

> [!warning] Eksamensstart nullstiller oppgavene
> `startRun()` sletter `valg`, `revealed` og `score` for hele settet. Før dette
> ble valg og poeng fra øvingsmodus med inn i eksamensresultatet, og et
> flervalg du alt hadde sett fasiten på, telte som riktig. Nullstill-knappen på
> settkortet vises nå også når settet bare er rørt i øvingsmodus.

> [!warning] Startkortets faktalinjer var FIE402s
> «Penn og papir», «formelarket utleveres» og «skriv på engelsk» sto hardkodet
> i motoren og ville blitt vist til et fag med digital flervalg på norsk.
> `set.facts` overstyrer listen; `set.practiceNote` overstyrer nøkkelsetningen
> i øvingsmodus. Uten feltene gjelder FIE402s tekst som før.

## Usikker-merket

Lagt til 31. oktober 2026. Hver deloppgave har en knapp «⚐ Usikker» i hodet sitt,
i både øving og eksamen. En oppgave uten deler har knappen i overskriften. Den er
for ledd du vil tilbake til selv om svaret ble riktig, for eksempel fordi du
gjettet mellom to alternativer. Merket satt først på hele oppgaven, men Magnus ville
ha det per deloppgave samme dag: ofte er bare ett ledd flaks.

- Lista viser et gult kort øverst, «Usikre oppgaver», med alle merkede ledd
  («5b», «17») i settene i fanen du står i. Ett klikk åpner oppgaven i øving.
  Fram til 6. november 2026 viste kortet alle fanene samlet, men Magnus ville bare se
  den kategorien han er inne på.
- Settkortet viser «⚑ N usikre», talt i ledd.
- Øvingsmodus har bryteren «Alle / Bare usikre». Med den på viser navigasjonen og
  Forrige/Neste bare oppgaver med minst ett merket ledd.
- **Toppfeltet i øving** (10. desember 2026, bygg 268) er som i eksamenstreningen: en stripe med
  ett felt per oppgave (grønt riktig, rødt feil eller delvis, mørkt grått ubesvart, lyst grått
  ikke rettet), «Oppgave X av N», tema, usikker-knappen og «R av N riktige». Stripen erstatter
  nummerknappene (`øvingTopp` og `oppgFarge` i `js/bundle-sett.js`). Flervalg får bare toppfeltet;
  skriftlige oppgaver beholder hodet med tittel og poeng under stripen.
- **Hurtigtaster i øving** (10. desember 2026, bygg 269), som i eksamenstreningen (`kobleØvTaster`).
  På flervalg uten deloppgaver svarer 1–9 eller A–D og retter med én gang. S retter uten svar,
  og Enter retter et valgt svar. Overalt: M merker oppgaven usikker, F viser eller skjuler fasiten,
  W eller Enter går videre når fasiten er åpen og piltastene blar. Lytteren virker bare når
  `.sett-øvkort` står i DOM-en og ikke i skrivefelt. Linjen `.tr-taster` under kortet lister tastene
  og skjules på berøringsskjerm. Med mus velger et klikk fortsatt bare alternativet.
- «↺ Prøv på nytt» i øving lukker fasiten og fjerner svar og poeng for én oppgave.
  Den vises ikke etter levering, for da ville den endret eksamensresultatet.
- Merket ligger i en egen nøkkel, `<settId>-u<n>-<del>` = `{ u: 1 | 0, t }`,
  eller `<settId>-u<n>` for en oppgave uten deler. Et gammelt merke på hele
  oppgaven vises som «⚑ Hele oppgaven» i overskriften, så det kan fjernes. Derfor
  overlever det eksamensstart og «Nullstill settet». Å fjerne merket skriver
  `u: 0` i stedet for å slette, ellers ville synken hentet det tilbake fra den
  andre enheten. Samme mønster som «Øv mer» i eksamenstreningen.
- Planleggeren senker taket for oppgavens mestring med halvparten av de merkede
  leddenes poengandel. Er b (3 av 9 poeng) usikker, teller oppgaven høyst 83 %.

### Feil svar kommer med automatisk

Lagt til 4. november 2026, fordi Magnus ville ha én liste over alt han bør gjøre på
nytt. Flervalg du har svart feil på, havner i kortet øverst, som nå heter «Usikre og
feil». En feil vises som «9b · feil» på en rød brikke, også når leddet er merket usikker
(«⚑ 1a · feil»). Ledd som bare er usikre, er gule. Settkortet viser «N feil» ved siden
av «⚑ N usikre». Øvingsbryteren heter «Bare usikre og feil». Eksamensmodus viser
ingenting av dette.

- Når oppgaven er rettet (levert eller fasit åpnet i øving), leses feilen av det
  lagrede svaret. Slik kom feilene fra settene som allerede var levert, med uten
  migrering.
- Før svarene slettes (ny eksamensøkt, «Nullstill settet», «↺ Prøv på nytt») og når et
  svar rettes, skrives resultatet til `<settId>-f<n>[-<del>]` = `{ f: 1 | 0, t }`.
  Feilen står derfor til et senere, rettet svar er riktig. Da skrives `f: 0`, av samme
  grunn som `u: 0`.
- «Vet ikke» og ubesvart teller ikke som feil.

### «Kopier det jeg ikke kunne» (25. november 2026)

Magnus ville kunne kopiere det han ikke kunne, for eksempel for å få Claude til å lage
en NotebookLM-kilde på det. Knappen kopierer en beskrivelse med en kort overskrift og så,
per sett og oppgave, hver deloppgave som trenger repetisjon: oppgaveteksten, svaret hans,
fasiten, feilen og løsningen med kriteriene.

> [!note] Bare beskrivelsen, ingen bestilling
> Den første versjonen (bygg 220) hadde et oppdrag til Claude øverst («Lag en
> NotebookLM-kilde …»). Magnus ville ikke det, fordi han vil bruke teksten til flere
> ting. Fra bygg 221 står bare beskrivelsen, og knappen og varselet nevner ikke Claude.
> Legg ikke inn en bestilling igjen.

- **Hva som kommer med:** feil, delvis riktig, «Vet ikke», ubesvart (etter retting) og
  alt som er merket usikkert, også når svaret ble riktig. Bredere enn «Usikre og feil»,
  som bare tar flervalg: rettede tall og tekst med under full uttelling kommer også med,
  med tallene hans mot fasiten og Claudes retting av teksten. En selvvurdert oppgave
  under full pott tas med i sin helhet, siden det ikke er lagret hvilken del som trakk.
- **Hva som står over:** «Riktig og sikker» og «Ikke rettet ennå» som lister med
  etiketter, så Claude ser dekningen. Et tekstsvar som venter på Claude med riktige tall,
  regnes som ikke rettet.
- **Hvor knappen står:** i resultatkortet etter levering, nederst i øvingsmodus (så snart
  noe er feil eller merket), på settkortet, i kortet «Usikre og feil» («Kopier alt jeg
  ikke kunne», alle settene i fanen) og i kartleggingsrapporten.
- Retting leses med `svarData` uten å kreve nøkkel, så meldingen blir den samme på en
  enhet uten Anthropic-nøkkel. Hevet og senket skrift skrives som `^` og `_`.
- Ingen nye lagringsnøkler. Alt leses av det som allerede lagres.

### Fanen «Svake temaer»

Lagt til 4. november 2026. Et sett med `kind: "svak"` får sin egen fane, «Svake temaer
(N)», ved siden av Prøveeksamener. Fanen vises bare når slike sett finnes. Ellers kjøres
settene som prøveeksamenene, med tid og minuspoeng. Faget leverer ingen slike sett. De
kommer fra den private utvidelsen `privat-svake` (gitignorert, i den private bøtta), som
legger dem inn i `EDU_DATA.sets` når faget er FIE432. Derfor ser bare Magnus fanen.
Innholdet er nyskrevne ledd på det han har svart feil på eller merket usikkert i
prøveeksamen 1–5 (`svak1`, `svak2`) og de fire feilene som gikk igjen etter dem (`svak3`),
bygget med `fag/privat-svake/_kilde/` og løst blindt. Se
[[FIE432 Personlig økonomi]].

Settene teller ikke i planleggerens mestring eller eksamensklar-anslaget (fra 4.
november 2026, planleggeren versjon 26). De har bare temaer han har bommet på, så
et lavt resultat der sier lite om nivået på eksamen. Planleggeren kan fortsatt
foreslå dem som øving, som en prøveeksamen. Se [[Moduler og visninger]].

## Ikke bare eksamener

Et sett trenger ikke være en eksamen. FIE432 har flervalgstesten til
kursgodkjenning 2026 (`mc2026`) som første sett: 20 spørsmål, ett poeng hvert,
uten minuspoeng. Den ble lagt inn 15. oktober 2026 fordi tre av spørsmålene er
gamle eksamensspørsmål, så testen viser hva foreleserne gjenbruker. Magnus valgte
å publisere den med løsninger før fristen for kursgodkjenning. Løsningene bygger på
referansesvaret i emnemappen. Listevisningen teller derfor «N sett», ikke «N
tidligere eksamener».

## Prøveeksamener (kind: "mock")

Et sett med `kind: "mock"` er laget for appen, ikke gitt av kurset. Lista får da
to deler med en bryter øverst: «Tidligere eksamener» og «Prøveeksamener», så de
aldri blandes. Motoren kjører dem ellers likt. Forvalget for minuspoeng følger
settets `mc.wrongFactor`, så prøveeksamenene i 2026-formatet starter med
minuspoeng på. Lagt til 29. oktober 2026 for FIE432.

**Fag uten minuspoeng får ikke valget** (fra 6. desember 2026). Har manifestet
`wrongFactor: 0` (FIE459), vises ikke avkryssingen for minuspoeng i eksamensmodus.
Teksten der er skrevet for FIE432s format og ville lært FIE459 å la ting stå tomt.

**Direktelenke** (fra 6. desember 2026). `#/sett?id=<settId>&modus=exam|practice`
åpner settet. Lenken byttes ut med `#/sett`, så en omlasting ikke åpner settet på
nytt over en pågående økt. Brukes av studieplanen i FIE459.

For åpne, selvvurderte prøveeksamener (FIE402) sjekker den i stedet poengmønsteret mot de nyeste ekte settene og at hvert ledd har løsning og kriterier. Prøvesettene flettes inn med `tools/flett-prove.py <rot> <fag> <id …>`.

### Egen fane for prøveeksamener: `fane` (28. november 2026)

Et mock-sett med `fane: "<id>"` vises i sin egen fane i stedet for under «Prøveeksamener».
Navn og tekst øverst kommer fra `EDU_DATA.mockFaner[<id>]` (`{ navn, intro }`), så motoren
ikke vet noe om faget. Settet er fortsatt `kind: "mock"`, så planleggeren, `sjekk-prove.js`
og alt annet som leser prøveeksamenene virker uendret. Et sett med en fane som ikke står i
`mockFaner`, havner under «Prøveeksamener». `sjekk-sett.js` melder feil om fanen mangler.

**Fag uten ekte eksamener (bygg 300).** Har faget ingen ekte sett, tegnes ikke fanen «Tidligere eksamener»,
og `/sett` åpner på den første fanen som har sett (prøveeksamener, så egne `mockFaner`). Gjelder FIE459,
som har fanene «Prøveeksamener» og «Prediksjon».

Brukt til prediksjonseksamenene i [[FIE402 Corporate Finance]] (fanen «Prediksjon», id
`pred`, sett `pred1`, `pred2` …). De står i `sett.js` mellom merkene PREDIKSJON og
PREDIKSJON SLUTT, rett før MÅ KUNNE, skrevet av `tools/flett-pred.py` fra
`fag/fie402/_pred/`. Blokken må stå foran MÅ KUNNE, fordi `flett-mk.py` skriver alt fra
MÅ KUNNE og ut på nytt. Spesifikasjon: `docs/fie402-prediksjon-spek.md`.

`tools/sjekk-prove.js <fag>` måler kalibreringen mot skoleeksamenene (ord per
ledd, andel tallsvar) og ser etter det som lar studenten finne svaret uten å
kunne stoffet: avvik fra fasitplanen (`fag/<fag>/_prove/fasitplan.json`), om
riktig alternativ oftere enn tilfeldig er det lengste eller det midterste tallet,
ledd som ligner et ekte spørsmål for mye, og skrivereglene.

## Per forelesning (kind: "forelesning")

Lagt til 6. november 2026 for [[FIE432 Personlig økonomi]]. Magnus ville ha ett
eksamenssett per forelesning som til sammen dekker hele pensum.

- **Egen fane** «Per forelesning (N)», sortert på settets `nr`. Øverst står et kort
  med «X av N forelesninger gjort» og ledd rettet. Et sett er gjort når det er levert
  eller hver oppgave er rettet i øving. Ellers kjøres settene som prøveeksamenene,
  med tid og minuspoeng.
- **Dekning måles mot sjekklisten.** Hvert ledd har `dekker` med id-ene til
  sjekklistepunktene det tester. Byggeskriptet stopper hvis ett av de 854 punktene
  ikke er dekket.
- **Satser og regler står i oppgaveteksten**, fordi kurset kunngjorde 6. november
  2026 at de oppgis på eksamen.
- Planleggeren regner settene som prøver: de anbefales aldri som «ekte eksamen».
  Fra 9. november 2026 (versjon 28) teller de heller ikke i mestringen eller
  eksamensklar-anslaget, som de svake temaene. Magnus ville at de ikke skulle gi
  progresjon: de øver på én forelesning om gangen og er ikke på eksamensnivå.
  Svarene teller fortsatt i dagens mål (riktige og nye oppgaver).
- Kildene ligger i `fag/fie432/_forelesning/`: `felles.py` (regnehjelp, fasitplan,
  kontrollene: tall i alternativene, skriveregler, lekkasje, dekning og
  `tools/sjekk-sett.js`), ett `<id>_regn.py` per sett, `fasitplan.json` og oppdraget
  agentene skrev etter (`OPPDRAG.md`). `python3 -I fag/fie432/_forelesning/bygg.py`
  kjører alle skriptene og skriver `fag/fie432/forelesningssett.js`, som lastes etter
  `sett.js`. `--delvis --uten=<id,…>` publiserer bare ferdige sett.

## Per del (kind: "del") og lånte oppgaver

Lagt til 21. november 2026 for [[FIE402 Corporate Finance]]. Magnus ville kunne ta
eksamener med oppgaver fra bare én del av pensum, sortert i det som er mest forventet
og det som har en vri. Han ville ikke ha de ekte eksamensoppgavene der, bare lignende
oppgaver med nye tall.

- **Egen fane** «Per del (N)» etter «Prøveeksamener». Én del om gangen (knapper
  Del 1, Del 2 …), med navn, kapitler og «X av N sett gjort». Under står settene
  gruppert etter `art`, i rekkefølgen `EDU_DATA.perDel.arter` gir, med «X av N gjort»
  og en forklarende tekst per art. Usikre og feil vises for delen du står i.
- **Settet har `del` og `art`.** Navn, kapitler og tekster ligger i
  `EDU_DATA.perDel` (`intro`, `deler`, `arter`), så motoren ikke vet noe om faget.
  Kartleggingen bruker også `del`, men den har sin egen fane og blandes ikke inn.
- **Lånte oppgaver.** Et sett med `lån: [{ sett, n, merke }]` har ingen egne
  oppgaver. `SETS()` slår dem opp når lista leses, aldri når filen lastes. En
  WeakMap gjør at samme sett gir samme objekt hver gang. Oppgavene nummereres 1, 2,
  3 … i det nye settet, siden `n` er lagringsnøkkelen. Hver får `kilde` («Mock
  exam 10 · oppgave 1») og `merke`, som vises som brikker ved oppgavehodet. Settets
  `note` lages av kildene når den mangler.
- **Hvorfor lån og ikke kopier:** en rettelse i kildesettet gjelder da også her, og
  fila vokser ikke med en kopi av 72 oppgaver. Fremdriften er likevel egen: et lånt
  sett starter blankt. Svar i det rører ikke kildesettet.
- **Andre som leser settene må bruke `S.views.sett.alle()`**, som gir lista med
  lånene slått opp. `EDU_DATA.sets` alene viser lånte sett uten oppgaver. Se
  [[Fallgruver]] om planleggeren.
- **Egne oppgaver (23. november 2026).** Et `kind: "del"`-sett kan også ha egne
  `exercises` uten `lån`, og da står `merke` på oppgaven. Motoren behandler det som
  et vanlig sett, og svar-dataene har nøkler med settets egen id (`del1-f3:1:a`).
  `tools/sjekk-sett.js` sjekker del og art for begge slagene, og for egne oppgaver
  også tiden (1,8 minutter per poeng) og at hver oppgave har et merke.
  `tools/sjekk-prove.js` regner ikke deleksamenene som ekte eksamener.

### Egen fane for en art (24. november 2026)

Lagt til for fanen «Hintet i forelesning» i [[FIE402 Corporate Finance]]. En art som står i
`EDU_DATA.perDel.faner` (`{ art, navn, intro }`) tas ut av «Per del» og får sin egen fane,
`del = "pd:<art>"`. Fanen viser én del om gangen med `perDelListe(wrap, sett, true)`, der
`true` fjerner overskriften per art, siden den bare ville gjentatt fanen. Settene er
fortsatt `kind: "del"`, så alt som leser deleksamenene (planleggeren, `sjekk-sett.js`,
`sjekk-prove.js`, `flett-del.py`, svar-dataene) virker uendret. Arten må også stå i
`perDel.arter`, ellers melder `sjekk-sett.js` feil.

### Må kunne: sett som vises et annet sted (26. november 2026)

Et sett med `kind: "must"` er én oppgave i Eksamenstrening, fanen «Må kunne»
(`js/bundle-trening.js`). Lista i Eksamenssett viser dem aldri, og de teller ikke i merket
i navigasjonen. Eksamenstrening åpner dem med `S.views.sett.åpne(settId, { mode, tilbake:
{ tekst, hash } })`, som setter `openSet` og bytter til `#/sett`. Med `tilbake` sier knappen
øverst «← Må kunne» og går til `hash` i stedet for til lista. `S.views.sett.status(id)` gir
levert, gjort, påbegynt, poeng, feil og usikre til kortene der, og `nullstill(id)` nullstiller.
Settene og `EDU_DATA.mustKunne` (tiers og typer) står sist i `fag/fie402/sett.js` mellom
merkene MÅ KUNNE og MÅ KUNNE SLUTT, skrevet av `tools/flett-mk.py` fra `fag/fie402/_mk/`.
`sjekk-sett.js` krever at typen finnes og at settet har nøyaktig én oppgave, og godtar ned til
10 minutter. `sjekk-prove.js` regner dem ikke som ekte eksamener.

## Retting med egen API-nøkkel (22. november 2026)

**Som en sensor (3. desember 2026).** Et beløp med enhet godtas også i tusen eller millioner
(45,2456 for 45 245,6 NOK), men ikke prosent eller tall uten enhet. Claude-rettingen (her, i
Øv uten stopp og i Kapitteloppgaver) retter som en sensor, ikke som en sjekkliste: riktig
konklusjon og riktig mekanisme gir full pott selv om ikke hver kriterielinje er dekket. Det
trekkes bare for feil, for noe spørsmålet uttrykkelig ber om, og for en konklusjon uten
begrunnelse. «Minimum accepted answer» gir full pott, og ved tvil gis den høyeste
poengsummen. Linjer som ikke koster poeng, merkes «(ingen trekk)».

Med en Anthropic-nøkkel under Konto (`js/bundle-claude.js`) fører du inn svarene og får
dem rettet. Uten nøkkel, uten svar-data, i kartleggingen og i oppgaver med ekte flervalg
(`options`) er alt som før. Oppgavene endres aldri: typen og fasittallene ligger i egen fil,
`fag/<fag>/svar.js` (`EDU_DATA.svar`), bygget av `tools/bygg-svar.py` fra
`fag/<fag>/_svar/<settId>.json` og kontrollert med `tools/sjekk-svar.js`. Formatet står i
`docs/fie402-svar-spek.md`. Nøkkel `"<settId>:<n>:<etikett>"` (tom etikett for en oppgave
uten deloppgaver). Lånte oppgaver slås opp via `kildeId`/`kildeN`, som `slåOppLån` nå setter.

| Type | Felt | Retting |
|---|---|---|
| `tall` | én boks per tall, med enhet | automatisk, toleranse 1 % (eller `tol`/`abs`), komma og punktum, prosent også som desimal |
| `bokstav` | én bokstav (flervalg skrevet som tekst i v2021–v2023) | automatisk |
| `tekst` | tekstfelt | Claude Opus 5.5, innsats high, mot løsning og kriterier |
| `blandet` | tallbokser og tekstfelt | tallene automatisk (`tallPoeng`), teksten med Opus |
| `ingen` | ingenting | selvvurdering (plassholdere uten oppgavetekst) |

**Nivået for full pott (26. november 2026).** `rettePrompt` sier at kriteriene setter nivået
(løsningen når det ikke finnes kriterier). Et kriterium er oppfylt når innholdet står der, også
kort eller med andre ord. Detaljer som bare står i løsningen eller er merket «Optional:» i et
kriterium, gir ikke trekk. En formulering skal sjekkes økonomisk før den kalles feil. En
riktig, men upresis formulering koster høyst et halvt poeng. Samme regel står i `bundle-ov.js`
og `bundle-kapitteloppgaver.js`. Grunnen: ps3 9b fikk 1 av 2 for et svar som dekket den
offisielle løsningen, fordi et kriterium krevde mer enn løsningen og sensoren leste
«expected loss from the lawsuit» feil. Se [[Beslutningslogg]].

**Kort tilbakemelding (26. november 2026).** Svaret har tre punkter: poeng med én kort
setning, én linje per kriterium (✓, delvis eller ✗, høyst 15 ord) og et toppsvar på én til
to setninger. «Det som kostet mest» er fjernet fordi det gjentok kriteriet med ✗. Samme
form i `bundle-ov.js` (med `FEILTYPE`-linjen) og `bundle-kapitteloppgaver.js`.

- **Øving:** «Rett a)» retter delen og åpner fasiten. «Rett alle deloppgavene» / «Rett resten»
  tar alle. Tekstdelene kjøres én om gangen (`køVurdering`), så Opus ikke får mange kall samtidig.
- **Rett på nytt i øving (25. november 2026):** feltene låses ikke etter retting, bare etter
  levering. Endrer du et rettet svar, kommer «Rett a) på nytt» (`påNyttRad`, `rettPåNytt`), og
  ✓, ✗ og fasiten skjules ved feltene du har endret. Rettingen lagrer svaret slik det var
  (`rett.svar`), og `endretSiden` sammenligner med det. Delen tegnes på nytt bare når et felt
  går fra likt til endret eller tilbake (`endringsSig`), ikke per tastetrykk. Den første
  rettingen lagres i `rett.første` (bare første gang). Var den feil, blir delen med i «Kopier
  det jeg ikke kunne» med begge svarene, fordi et svar rettet etter fasiten ikke viser at du
  kunne det. Er teksten uendret, beholdes Claudes retting, så du ikke betaler to ganger.
  Rettinger fra før dette har ingen `svar`; der merker første tastetrykk delen som endret
  (`endret`, `xEndret`). Bakgrunnen: en skrivefeil i y (0,1638 for 0,1632) i Mock exam 1 6a
  ga 2 av 6, og svaret kunne ikke rettes.
- **Eksamen:** feltene er åpne mens klokka går, ingenting rettes før levering. Ved levering
  rettes tallene (`rettSettAutomatisk`), og kortet øverst har «Rett tekstsvarene med Claude»
  med anslått pris.
- **Følgefeil:** er et tall feil og et tidligere tall i samme oppgave også feil, kan Sonnet 5.5
  sjekke om det er riktig regnet på eget grunnlag («Sjekk følgefeil», rundt 2 cent). Ja gir
  tallpoengene.
- **Poeng:** Claude avslutter med «POENG: x av y», som leses ut (`lesPoeng`, halve poeng).
  Er alle delene i en oppgave rettet, settes oppgavens poeng til summen
  (`scoreKilde: "retting"`). Knappene i poengraden overstyrer (`scoreKilde: "selv"`).
- **Lagring:** `inn` (det du skrev) og `rett` (resultatet, med Claudes tilbakemelding i `tb`)
  under `"<settId>-e<n>"`. «Prøv på nytt» nullstiller begge. Lagres per tastetrykk, siden
  `setExam` ikke tegner siden på nytt; `oppfrisk()` beholder markøren når rettingen tegner om.
- **Vurderingsboksen** (`S.claude.vurdering`) fikk `modell`, `onFerdig` og `lagret`, og
  `S.claude.kjørVurdering(id)` starter en tegnet boks og venter til den er ferdig.

FIE402 har svar-data for alle 418 deloppgavene i de 18 egne settene (191 tall, 129 blandet,
58 tekst, 30 bokstav, 10 ingen). Alle 636 tall godtas med fire desimaler. Testet med simulert
API i en lokal kopi; den første ekte rettingen krever brukerens nøkkel.

### Uten nøkkel i et regnefag (bygg 310)

Med `copy.rettUtenNokkel: true` i fagregisteret vises feltene også uten nøkkel, og tallene rettes gratis på samme måte.
Bare [[FIE400 Investments]] har det på. Uten flagget er alt som før: fasitknapp og selvvurdering.

- `utenNøkkel()` er sann når flagget er på og nøkkelen mangler. `kanRette()` erstatter `harNøkkel()` i `retting` og `rettingPå`.
  Legger brukeren inn en nøkkel, tar Claude over tekstdelene igjen.
- **Forklaringene** gir du poeng selv med «Mangler», «Delvis» og «Alt er med» (0, halve og alle tekstpoengene), mot «Dette må
  være med» i fasiten. Et tomt tekstfelt gir ikke 0 her, for svaret kan stå på papiret (`erTom`).
- **Følgefeil** godkjenner du selv («Godkjenn som følgefeil», kan angres). Knappen kommer bare når du har skrevet et tall.
- **Resultatkortet** viser det som er rettet så langt (`såLangt`), til alle forklaringene er vurdert. Ellers ser et levert
  sett ut som et dårlig resultat.
- `copy.sensor.desimaler` sier hvor mange desimaler eksamen vil ha («tre desimaler» i FIE400). Standarden er FIE402 sin.

## Kartlegging (kind: "kartlegging")

Lagt til 2. november 2026 for [[FIE402 Corporate Finance]]. Magnus ville ha en
prøve som finner ut hva han må øve mer på, og som dekker omtrent hele pensum.
Han valgte ren flervalg i tre deler à rundt 90 minutter.

- **Egen fane** «Kartlegging» ved siden av «Tidligere eksamener» og
  «Prøveeksamener». Delene er egne sett med `del: 1 | 2 | 3`.
- **Alltid hele delen synlig**, ingen øvingsmodus. Ingen nedtelling: klokka viser
  brukt tid. Ingen minuspoeng.
- **«Vet ikke»** under alternativene lagrer valget `−1`. Det teller 0 og regnes
  ikke som feil. Poenget er at et gjettet riktig svar skjuler hullet.
- **Hvert ledd har `tema`** fra `EDU_DATA.kartlegging.temaer` og **`diag`**: én
  norsk tekst per galt alternativ som navngir feilen, `null` på fasiten. Etter
  levering vises «Feilen: …» under det gale valget.
- **Rapporten** samler leddene per tema. Sikkert riktig teller 1, riktig men
  merket usikker 0,5, feil og «Vet ikke» 0. Et tema sitter fra 85 %, er ustøtt
  fra 50 %. «Jobb med dette» sorteres etter `vekt × (1 − mestring)`, der vekt
  (1 til 5) er hvor tungt temaet er på eksamen. Hver rad viser feilene du gjorde,
  leddene som trakk ned (klikk åpner delen ved leddet) og knapper til sjanger,
  kjernepensum og kapitteloppgaver fra temaets `øv`.
- Rapporten for én del vises over fasiten. Den samlede ligger øverst i fanen og
  sier hvilke deler og temaer som ikke er kartlagt ennå.
- Planleggeren regner svarene inn i mestringen, men tar ikke delene med i lista
  over hele sett å anbefale.

Kildene ligger i `fag/fie402/_kart/`: `temaer.js`, `del1.js` til `del3.js`, et
regneskript per del og oppdraget agentene skrev etter (`OPPDRAG.md`).
`python3 tools/flett-kart.py fie402` setter dem sammen til
`fag/fie402/kartlegging.js`, som lastes etter `sett.js`. `tools/sjekk-sett.js`
sjekker tema og diag i tillegg til det vanlige.

## Kontrollen

`tools/sjekk-sett.js` går gjennom `EDU_DATA.sets` og ser etter det modulen ellers
bare tegner feil:

```bash
node tools/sjekk-sett.js                    # alle fag/<id>/sett.js
node tools/sjekk-sett.js fag/fie432/sett.js
```

Den sjekker dupliserte sett-id-er og oppgavenumre (begge er lagringsnøkler),
at oppgavene summerer til settets `points` og deloppgavene til oppgavens,
at `answer` peker på et alternativ som finnes, at ikke alle alternativer er
markert riktige, at flervalg har `solution`, at selvvurderte oppgaver har det,
at `criteria` er ren tekst, at `mc.wrongFactor` ligger i [−1, 0], og at
`chapters` peker på kapitler manualen faktisk har. Testet mot et bevisst
ødelagt sett: fjorten feil, alle funnet.

Lånte sett slås opp først slik motoren gjør og sjekkes deretter som vanlige sett.
I tillegg: at hvert lån finnes, at ingen oppgave er lånt to ganger (advarsel), at
tiden stemmer med kildesettenes minutter per poeng (advarsel ved mer enn 10 minutters
avvik), at `merke` er ren tekst og at `del` og `art` finnes i `EDU_DATA.perDel`.
Testet med et ødelagt sett: manglende lån, ukjent del, ukjent art og dobbelt lån ble
alle funnet.

## Lagring

| Nøkkel | Innhold |
|---|---|
| `state.exams["<settId>-run"]` | `{ mode, startedAt, submittedAt, pausedAt, pausedMs, wrongFactor }`: selve økta |
| `state.exams["<settId>-e<n>"]` | `{ revealed, åpne, score, scoredAt, valg }` per oppgave. `åpne` er `{ "<etikett>": 1 }` for deloppgavene med åpnet fasit i øving |
| `state.exams["<settId>-u<n>[-<del>]"]` | `{ u: 1 \| 0, t }`, usikker-merket per deloppgave |
| `state.exams["<settId>-f<n>[-<del>]"]` | `{ f: 1 \| 0, t }`, feil fra et rettet svar, skrevet før svaret slettes |

Alt går gjennom `S.store.setExam()`, så det synkes som all annen fremdrift.
**Nedtellingen regnes ut fra `startedAt`, ikke fra en teller i minnet** — derfor
overlever en påbegynt eksamen at fanen lukkes eller lastes på nytt.

Etter levering viser klokka **brukt tid** («Levert · brukt tid»), ikke den frosne
nedtellingen. Den ble lest som brukt tid (endret 26. oktober 2026).

**Pause** (29. november 2026). Knappen «Pause» i klokkelinja setter `pausedAt`.
Klokka står da stille, linja blir oransje og oppgavene skjules bak et pausekort
med «Fortsett eksamen», så pausen ikke blir ekstra tid. «Fortsett» legger pausen
til `pausedMs` og nullstiller `pausedAt`. Brukt tid er `bruktMs(r)`: fra
`startedAt` til levering, pausestart eller nå, minus `pausedMs`. Levering
avslutter en åpen pause først. Pausen overlever omlasting og synk som resten av
økta. Gjelder også kartleggingen, der klokka viser brukt tid.

Se [[Datamodell og lagring]] for resten av lagringsmodellen.

## Ting å vite hvis du endrer den

- Nedtellingen er et `setInterval` som oppdaterer **kun tekstnoden**, ikke hele
  visningen. `render()` rydder alltid opp i et gammelt intervall først, og
  intervallet stopper seg selv når noden forsvinner ut av DOM-en.
- Selvvurderingen mater `state.exams`, som repetisjonsmotoren allerede leser via
  `exams.tasks[].chapters`. Koblingen fra et dårlig eksamensresultat til
  repetisjonskøen går gjennom `chapters`-feltet på oppgaven.
- Tiden får gå på overtid i stedet for å stoppe. Klokka blir rød og teller
  oppover — det er ærligere enn å låse skjermen, og du ser hvor mye du gikk over.
- **Statusen på kortet følger `erGjort`, ikke bare leveringen** (rettet
  22.11.2026). Startet du eksamensmodus og så rettet hver oppgave i øving, sto
  kortet på «Påbegynt» og menyen talte settet som uferdig, mens telleren «X av N
  gjort» regnet det som gjort. Nå viser kortet «Levert» (levert), «Gjort» (alle
  oppgaver rettet uten levering) eller «Påbegynt» (startet, ikke ferdig), og
  `activeCount()` hopper over gjorte sett, som casetreningen gjør.
