# FIE402: prediksjonseksamener i Eksamenssett (28. november 2026)

Magnus vil ha **hele eksamener bygd på det som mest sannsynlig kommer** 7. desember 2026, i
en egen fane «Prediksjon» i Eksamenssett. Først to sett. Når han er ferdig med et sett, lages
et nytt: én oppgave som ligner det han bommet på i settet han nettopp tok, pluss andre
eksamensoppgaver. Slik fortsetter det: prediksjon 1 ferdig gir prediksjon 3, prediksjon 2
ferdig gir prediksjon 4 og så videre.

Settene er `kind: "mock"` med `fane: "pred"` (se Eksamenssett-modulen i hjernen). Kilden er
`fag/fie402/_pred/`, flettet inn med `tools/flett-pred.py`.

## Les før du skriver

1. **`docs/fie402-mk-spek.md`, hele.** Reglene, «Ikke gjenbruk», lærdommene fra den blinde
   kontrollen og tabellen med forelesningssteder og tidsstempler per oppgavetype gjelder her.
2. **`docs/fie402-deleksamen-spek.md`** og det den viser til: `docs/fie402-svar-spek.md`,
   `docs/fie402-forfatterspek.md` (§ 4 notasjon og § 9 lærdommer), `docs/fie402-ov-spek.md`
   § 6b. I `docs/fie402-proveeksamen-spek.md` leser du «The format», «Sources», «What very
   similar means», «Data format», «Writing rules», «Checks before delivery», «Lessons from the
   blind review» og «Signals from all lecture recordings». **Hopp over «The three exams» og
   «Mock exams 4 to 12»**: Magnus skal kunne ta prøveeksamenene uten å ha fått dem forklart.
3. **`docs/fie402-prediksjon.md` § 0 til § 4.** Ikke § 5 og 6 (planene for prøveeksamenene).
4. **Kurbatovs to eksamener** (`h2024` og `h2025` i `fag/fie402/sett.js`) og nøklene
   `FIE402_Corp_course_files/2024 - S.pdf` og `2025 - S.pdf` (les med PyMuPDF). Formen, lengden
   og hvor kort et fullt svar kan være, kommer herfra.
5. **Forelesningsstedet** for hver oppgave (tidsstemplene i mk-spek-tabellen). Tekstingen ligger
   i `../7. Semester/FIE402 Corporate Finance/Forelesninger/Teksting fra Panopto/`.

Prøveeksamenene (`prove1` til `prove12` i `sett.js` og alt i `fag/fie402/_prove/`) skal du
**ikke lese for innhold** og ikke bygge på. Bruk dem bare i `grep` for å sjekke at firmanavn og
hovedtall ikke er gjenbrukt.

## Formatet

Hele eksamener: **6 oppgaver, 100 poeng, 180 minutter**, ingen flervalg. E1 og E2 er teori
(ett avsnitt med setningsbudsjett og poeng per element), E3 til E6 regning med 4 til 9
deloppgaver der del a er lett og siste del er en verbal hale på 3 til 5 poeng.

| Sett | Poeng | Hvorfor |
|---|---|---|
| pred1 | 10 · 10 · 20 · 20 · 20 · 20 | Mest sannsynlige fordeling (45 %): teori «about 10 points each», regning «like 80 %» |
| pred2 | 12 · 12 · 18 · 18 · 20 · 20 | Begge Kurbatov-settene (30 %) |
| pred3 og videre | Veksle mellom de to | |

**Ingen reserveverdier** («If you could not solve (b), use …»). Kurbatov bruker dem ikke. Den
blinde kontrollen av pred2 viste at de lekker svar: en reserveverdi kan ligge innenfor toleransen
til det tidligere leddet eller røpe retningen på det. Følgefeil rettes i appen med «Sjekk
følgefeil» (`følgePrompt` i `js/bundle-sett.js`). Dette går foran lærdommen om reserveverdier i
mk-spek.

**Toleranser.** Rettingen godtar max(`abs`, `tol` × |verdi|), med `tol` 0,01 som standard. En `abs`
under 1 % av verdien gjør derfor ingenting alene: sett også en liten `tol`. Regneskriptet skal
sjekke at hver kjent felle (enkel rente i stedet for rentes rente, glemt rente for brøkdel av år,
ρ mot 1 − ρ, gammel kurs i tilbakekjøp) faller utenfor toleransen. Unntak: enkel mot sammensatt rente over
noen få måneder skiller seg mindre enn avrunding (1 + 0,03 × 0,25 mot 1,03<sup>0,25</sup>) og godtas. Riktige svar rundet til
4 desimaler skal falle innenfor.

`facts` på settet (vises på startkortet), for eksempel:
- «Prediction exam in Kurbatov's format: 6 exercises, 100 points, 180 minutes, no multiple choice, calculator and one bilingual dictionary permitted.»
- «Points per exercise: … Two verbal exercises with sentence budgets, then four computational exercises.»
- «The formula sheet is handed out.»
- «Recommended precision: 4 decimal places. An error carried forward is not penalised again in later parts.»
- «Written for this app from the prediction of the 2026 exam. Every number in the solutions is computed in a script.»

`note` (vises i lista, norsk): én til to setninger om hva settet tester, uten å røpe mekanismen.
`label`: «Prediksjon 1» osv. `format`: «6 oppgaver · 100 poeng · ingen flervalg».

`merke` på hver oppgave (norsk, vises ved oppgaven): hvilken form den har og hvor sannsynlig
temaet er, for eksempel «Som H2025 E6, med tre måneder · M&A med regning 65 %». Fra pred3 står
det også når oppgaven er en ny runde på noe fra et tidligere sett: «Ny runde: gjeldsoverheng
fra prediksjon 2». Merket navngir aldri mekanismen oppgaven spør etter.

## Pred1: den mest sannsynlige eksamenen

Blokkmønsteret med høyest sannsynlighet (40 %): kapitalstruktur, verdsetting, realopsjon, M&A.

| Opp. | Poeng | Tema (kode i prediksjonen) | Form |
|---|---|---|---|
| E1 | 10 | Governance: eierens verktøykasse (D11, 40 % av governance-vinklene) | En eier (for eksempel et fond med en stor post) i et børsnotert selskap med spredt eierskap og en ny CEO. Tre tiltak (kontrakt og insentiver, styret, åpenhet eller stemmegivning) som får lederen til å handle for eierne «but not scare them too much». Setningsbudsjett og poeng per element som H2025 E2. Opptak 17, 1:18:44 til 1:22:27 |
| E2 | 10 | Kapitalstruktur verbalt: MM mot virkeligheten (25 %) | Hvilke MM-forutsetninger som ikke holder og hva det betyr for valg av gjeld: skatt, kostnader ved financial distress (med brannsalg), byråkostnader. Opptak 03, 11:33 til 11:45 («This could be like the question one») og opptak 04, 4:56 og 26:24 |
| E3 | 20 | MM-rekapitalisering (A2 70 %) med skatt som vri (A5 40 %) | Del a til d i perfekt marked: kurs ved kunngjøring, gjeld til tilbakekjøp (eller utbytte), antall aksjer, ny r<sub>E</sub> via r<sub>U</sub>, hvem som er bedre stilt. Så «Now assume corporate taxes of τ and that the new debt is permanent»: PV(TS) = τD, kurs ved kunngjøring, aksjer kjøpt tilbake til ny kurs. H2024 E3 og H2025 E3, L3 s16 til s18 |
| E4 | 20 | Tvilling og CAPM (A1 90 %), WACC og APV med konstant D/V (B1 80 %) | Prosjekt (ikke firma) over flere år med annuitet eller voksende evigrente (75 %), FCF med ΔNWC i del a (B5 30 %), r<sub>U</sub> fra en tvilling med gjeldsbeta fra CAPM, r<sub>wacc</sub>, NPV, gjeldskapasitet, APV med PV(TS) diskontert med r<sub>U</sub>, samme svar, hale om r<sub>wacc</sub> mot r<sub>U</sub>. H2024 E5, H2025 E4, opptak 08, 1:19:30 |
| E5 | 20 | Realopsjon: investere nå eller vente (C6 50 %) med ρ fra et omsatt verdipapir (C10 30 %) | Ingen sannsynligheter oppgitt: ρ fra prisen på et omsatt verdipapir som avhenger av samme tilstand. NPV nå, NPV ved å vente (den dårlige tilstanden mot 0), beslutning, X som gir indifferens, hale «what if σ is very low?» (opptak 14, 46:34). Si tydelig om kontantstrømmen starter nå. H2024 E6, opptak 14, 1:05:41 til 1:16:09. **Magnus fikk 10,5 av 20 på en venteopsjon med ρ 26. november** |
| E6 | 20 | Dealsannsynlighet (D1 45 %) med rente for brøkdel av år (B6 40 %) | Aksjebud, kurser før ryktene og nå, T = 0,25 år, long-short-posisjonen, verdier ved suksess og fiasko, sikkerhetsekvivalenten (1 + r<sub>f</sub>)<sup>T</sup>, implisitt p, hvem betaler for mye, motiv utenom synergier som hale. H2025 E6, L12 s20 til s23, opptak 16, 54:58 til 1:22:12 |

## Pred2: den nest mest sannsynlige

Dekker det som er sannsynlig og ikke står i pred1. Blokkmønster (20 %): kapitalstruktur,
verdsetting, kreditt, realopsjon.

| Opp. | Poeng | Tema | Form |
|---|---|---|---|
| E1 | 12 | Governance: lønn, KPI-er og kortsiktighet (20 %) | Et styre som knytter bonusen til EPS eller et annet kortsiktig mål. Hva det oppmuntrer til og hvordan det slår feil (tilbakekjøp, kutt i FoU) og en bedre utforming. Ikke samme scenario som `mk-governance-2`. Opptak 17, 35:23 og 38:23; (1:11:48) |
| E2 | 12 | Emisjon: kursfall ved SEO og bedre alternativ (A10 40 %) | Et selskap kunngjør en emisjon og kursen faller 12 %. Mulige grunner (asymmetrisk informasjon og Myers-Majluf, byråkostnader ved fri kontantstrøm) og et bedre alternativ (hakkeorden: interne midler, gjeld). Rundt fem setninger. Opptak 18, 47:12 til 48:05 |
| E3 | 18 | Gjeldsoverheng finansiert med ny egenkapital (A8 40 %, byråkostnader samlet 65 %) | Firma med gjeld i to tilstander, prosjekt med positiv NPV finansiert med ny EK, vil lederen (som eier EK) det, hvem vinner og taper (formuesoverføring), reforhandling av pålydende som får alle med. «The firm forgoes positive-NPV projects». Opptak 04, 33:41 til 49:46, opptak 18, 29:31. **Magnus fikk 10 av 20 på gjeldsoverheng 26. november** |
| E4 | 18 | WACC og APV over to år med gjeldsjustering (B1 80 %) | H2025 E4-formen: 9 × 2 poeng, kjede der hvert ledd bygger på det forrige, r<sub>U</sub> fra tvilling, konstant D/V, V<sup>L</sup> hvert år, gjeld, PV(TS) med r<sub>U</sub>, samme svar med begge metoder, tolkning |
| E5 | 20 | Risikabel obligasjon og CDS (C5 40 %) | Løpetid 1,5 år eller 2 år, pris på risikofri og risikabel obligasjon, lovet mot forventet avkastning, ρ som risikonøytral misligholdssannsynlighet, CDS-pris, antall kontrakter, hale om hvorfor ρ er høyere enn den reelle, eller gjeld som PV(F) minus en put. V2024 P3, opptak 13, 17:42 til 32:24 |
| E6 | 20 | Realopsjon: trinnvis finansiering (C8, aldri brukt, «ny form» i rotasjonen) | Et prosjekt i to trinn (en test eller pilot først, så full investering bare hvis testen går bra). Verdi uten opsjonen, verdi med trinn, verdien av fleksibiliteten, gå ut sammenlignet med 0, hale om sunk cost eller volatilitet. L11 s10 til s12, opptak 14, 56:52 til 1:04:09 |

## Pred3 og videre: ny runde på det som gikk galt

Når Magnus sier at han er ferdig med prediksjon N (eller resultatet står i databasen), lages
neste sett med nummeret etter det høyeste som finnes.

1. **Hent resultatet.** Fremdriften ligger i Supabase-prosjektet (`public.progress`,
   `subject_id = 'fie402'`, `state->'exams'`). Per oppgave: `"predN-e<n>"` med `rett.<etikett>`
   (poeng per del = `tp + cp`, maks = delens `points`; `cp: null` betyr at teksten ikke er
   rettet) og `score`. Usikre deler: `"predN-u<n>-<etikett>"`. Innlevert: `"predN-run"`.
   ```sql
   select key, value from public.progress p, jsonb_each(p.state->'exams')
   where p.subject_id = 'fie402' and key like 'predN-%';
   ```
2. **Finn det han bommet på.** List delene med tapte poeng (og usikre), med oppgavetype og
   hvilket konstruksjonsledd som gikk galt. Les svaret hans (`rett.<etikett>.svar` og
   `første`) for å skille slurv fra misforståelse.
3. **Lag én oppgave som ligner** den typen der han tapte mest: samme oppgavetype og samme
   konstruksjonsledd, ny historie, nye tall og gjerne en annen rekkefølge på leddene. Ikke en
   kopi med nye tall. Tapte han mye på flere typer, kan to av de fire regneoppgavene være nye
   runder. Merket sier «Ny runde: … fra prediksjon N».
4. **Fyll resten med de mest sannsynlige temaene** som ikke er gått i de siste settene, etter
   sannsynlighetene i prediksjonen § 1 og § 2. Governance er alltid med (90 %), med en ny
   vinkel. Hver av de fire blokkene skal ha minst én oppgave eller deloppgave (90 %).
5. **Før loggen** i `fag/fie402/_pred/logg.md`: settet, temaene, hva som er ny runde og hvorfor.

## Pred6 og pred7: den endelige prediksjonen (2. desember 2026)

Magnus ba 2. desember om de to mest pålitelige prediksjonene som kan lages, uten overlapp:
**pred6 er toppvalget**, **pred7 er det som er sannsynlig, men ikke fikk plass i pred6**. De er
ikke «nye runder»: temaene velges bare etter sannsynlighet, også når de er gått i pred1 til pred5.
Historie, firmanavn, tall og vri skal være nye (samme grep-kontroll som før).

Grunnlaget er gjennomgått på nytt 2. desember: `docs/fie402-prediksjon.md` § 0 til § 4,
signalfilen, hele oppsummeringsforelesningen (opptak 18), slutten av M&A-forelesningen
(opptak 16, 1:22 til 1:32) og begge Kurbatov-eksamenene med nøkler. Tre ting veier tyngre enn før:

1. **Formelarket fikk en ny linje i november 2026: Δ = (C<sub>u</sub> − C<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>).**
   Arket fra august har den ikke (`FIE402 Claude/Gammel FIE402_Corp_course_files-kopi/Formula sheet.docx`),
   arket fra 14. november har den. Det er den eneste endringen. Replikering med Δ og B er derfor
   mer sannsynlig enn 35 % (C1): minst ett ledd som ber om den replikerende porteføljen.
2. **Oppsummeringen navngir to teorioppgaver ordrett:** kursfallet på 12 % ved en SEO («could be one
   of the first two theoretical questions in the exam», 48:05) og de fire måtene å bruke fri
   kontantstrøm på («a very nice exam question for the theoretical part», 39:15).
3. **Oppsummeringen sier hvordan en byråkostnadsoppgave blir stilt:** «most likely I will tell you …
   check whether the manager wants this project, whether the shareholders want the project, whether
   the debt holders want this project» (29:40). Brannsalg med egne tall: gjeld 30, eiendeler 80
   eller 15, konkurs gir halvparten (28:13). «We might see such an exercise.»

Andre steder å lese: «exercise three has something like assume perfect capital markets» (21:07),
«expect something about depreciation» (19:23), verdsett prosjektet og ikke firmaet (6:41),
månedsrente mot årsrente (10:23), M&A som stor regneoppgave med halen «what if we can delay this M&A
by one year?» (5:20), Mannesmann «one of the biggest exercises that you should focus on» (1:11:04),
europeisk opsjon regnet med halen «what if the option was American?» (58:09), gjeld som risikofri
gjeld pluss en skrevet put (1:04:19), nedlegging «with a small fee» (1:06:47).

### Pred6: toppvalget (10 · 10 · 20 · 20 · 20 · 20)

Blokkmønsteret med høyest sannsynlighet: kapitalstruktur, verdsetting, realopsjon, M&A.

| Opp. | Poeng | Tema | Form |
|---|---|---|---|
| E1 | 10 | Governance: eierens verktøykasse (D11) | Du er eier. Velg tre tiltak som får lederen til å handle for eierne «but not scare them too much», rundt tre setninger hver. Ny case med fakta som svaret må bruke (Magnus tapte poeng i pred1 og pred3 på svar som ikke brukte casen). Kriteriene følger Kurbatovs rettelse i timen: uavhengig styre er første hake, tosidige tiltak skal ha begge sider, «make shareholders vote» krever et hvordan. Opptak 17, 1:18:44 til 1:22:27 |
| E2 | 10 | Kursfall på 12 % ved SEO (A10) | Kurbatovs egen tekst fra oppsummeringen med ny bedrift: mulige grunner i rundt fem setninger og et bedre alternativ. Kriteriene krever mekanismen: emisjonen leses som et signal om overprising (ledelsen vet mer). Alternativet (interne midler, så sikker gjeld) virker fordi verdien av risikofri gjeld ikke avhenger av det ledelsen vet, så den kan ikke feilprises. Opptak 18, 47:17 til 48:38 og 37:50 |
| E3 | 20 | MM-rekapitalisering i perfekt marked, så skatt (A2, A5) | «Assume perfect capital markets». Firma med eksisterende gjeld og evigvarende kontantstrøm. Uten skatt: r<sub>U</sub>, kurs, kunngjøring av gjeldsfinansiert tilbakekjøp, antall aksjer (to likninger), ny r<sub>E</sub>, de som selger mot de som blir. Så selskapsskatt og permanent gjeld: PV(TS) = τD, kurshopp ved kunngjøring, aksjer kjøpt til ny kurs, hvem får gevinsten. Hale: hvorfor ikke 100 % gjeld (to friksjoner fra virkeligheten). Annen oppbygging enn pred1 E3 og pred5 E3. PS1 E4, L3 s16 til s18, opptak 03 (1:00:59, 1:18:26) |
| E4 | 20 | Verdsetting av et prosjekt med WACC og APV (A1, B1, B5) | Detaljerte tall for hele firmaet som felle, men prosjektet skal verdsettes. (a) FCF for ett år fra EBIT, avskrivning, investering og ΔNWC. r<sub>U</sub> fra to sammenlignbare som unlevers og snittes (én med gjeldsbeta 0, én med gjeldsbeta fra CAPM). D/E oppgitt (må gjøres om til D/V). r<sub>E</sub>, r<sub>wacc</sub>, NPV over tre år, gjeldskapasitet, APV med skatteskjold periode for periode diskontert med r<sub>U</sub>, samme svar, hale om r<sub>wacc</sub> mot r<sub>U</sub>. Opptak 08 (1:19:30), 09 (44:22, 51:10), 18 (6:41, 19:23) |
| E5 | 20 | Realopsjon: nå eller vente, uten oppgitte sannsynligheter (C6, C10, C1) | ρ fra et omsatt verdipapir som følger samme tilstand («light bulb», opptak 14, 1:07:34). NPV nå, verdi av å vente (dårlig tilstand mot 0), opsjonens verdi, **den replikerende porteføljen (Δ aksjer og lån) for opsjonen**, en indifferensstørrelse, hale om lav volatilitet eller amerikansk opsjon. Fellen fra H2024 E6c skal ligge utenfor toleransen: S<sub>0</sub>, S<sub>u</sub> og S<sub>d</sub> må gjelde samme eiendel. Si tydelig når første kontantstrøm kommer. H2024 E6, L11 s14 til s15 |
| E6 | 20 | Dealsannsynlighet i ny form (D1, B6) | Aksjebud, kurser før og etter kunngjøring, T som brøkdel av år (ikke 0,25 som pred1 og ikke 1 som H2025), selvfinansiert arbitrasje som Kurbatov viste i 2026 (opptak 16, 1:14:18) eller long-short, implisitt sannsynlighet, hva kursreaksjonen sier om synergiene og hvem som vinner, motiv utenom synergier, hale: «what if the deal is delayed by one year?». L12 s20 til s23, opptak 16 (54:00 til 1:22:12) |

### Pred7: det som ikke fikk plass (12 · 12 · 18 · 18 · 20 · 20)

Poengene som i H2024 og H2025. Ingen egen verdsettingsoppgave: den står i pred6.

| Opp. | Poeng | Tema | Form |
|---|---|---|---|
| E1 | 12 | Governance: lederkontrakten, KPI-er og kortsiktighet (D8) | Et styre skal utforme lønnen til en ny CEO. Tre valg i kontrakten à 4 poeng (som H2025 E2): hva et kortsiktig mål som EPS oppmuntrer til (tilbakekjøp, kutt i FoU), hvordan langsiktige mål virker og hva de koster, fallskjerm eller ansettelsesvern i en FoU-tung bedrift. Annet scenario enn pred2 E1 og `mk-governance-2`. Opptak 18 (1:13:12 til 1:14:40), opptak 17 (16:18, 38:23) |
| E2 | 12 | Fire måter å bruke fri kontantstrøm på (A12) | List de fire, ranger dem for en moden bedrift uten gode prosjekter og begrunn. «Invest» gir ett poeng, vilkåret «if there are good investment opportunities» gir ett til. Ta med hva som skjer når et selskap slutter med utbytte og kjøper tilbake i stedet (opptak 18, 46:08). Opptak 18 (39:15 til 47:02), opptak 05 (12:17, 14:43) |
| E3 | 18 | Finansiell nød: brannsalg og gjeldsoverheng (A6, A8) | Firma med gjeld, eiendeler i god og dårlig tilstand, konkurs gir bare en andel (brannsalg). Verdi av gjeld og egenkapital, forventet nødkostnad og hvem som bærer den. Så et prosjekt med positiv NPV finansiert med ny egenkapital: vil lederen, aksjonærene og kreditorene ha det? Formuesoverføring. En løsning (nedskrevet pålydende eller senior finansiering) og hvorfor kovenanter står i veien. Nøkkelsetninger: «the firm forgoes positive-NPV projects» og «wealth transfer». Opptak 18 (28:13 til 30:26), opptak 04 (33:41 til 50:13), PS1 E6 |
| E4 | 18 | Kreditt og opsjoner: CDS (C5, C4) | Risikofri og risikabel obligasjon, lovet mot forventet avkastning, ρ som misligholdssannsynlighet i nedre gren, CDS-pris per krone, antall kontrakter, syntetisk risikofri obligasjon. Hale 1: forklar hvorfor gjelden kan skrives som risikofri gjeld pluss en skrevet put. Hale 2: hvorfor ρ er høyere enn den reelle sannsynligheten (mislighold kommer i dårlige tider, når en krone er mest verdt). Annen løpetid og andre tall enn pred2 E5. Opptak 13 (17:42 til 33:22), opptak 18 (1:01:23, 1:04:19) |
| E5 | 20 | Realopsjon: starte nå med rett til å gå ut mot gebyr (C7, B6) | Reelle sannsynligheter og risiko som ikke er systematisk (si det i teksten). Kontantstrøm per måned med årsrente oppgitt, eller første kontantstrøm «starting now». Forpliktet for alltid mot utgang etter en gitt tid mot et lite gebyr (sammenlign med minus gebyret, ikke med den negative verdien og ikke med 0), opsjonens verdi, en indifferensstørrelse X, vente i stedet, hale. Annen historie enn pred5 E5 (som brukte ρ). H2025 E5, L11 s16, opptak 18 (1:06:11 til 1:09:30), opptak 14 (16:58, 29:46, 1:18:41) |
| E6 | 20 | Fusjon av to belånte firmaer og aksjebytte (D4, D2) | Kurbatovs «hint»: to firmaer med gjeld og motsatte tilstander slår seg sammen uten synergier. Gjeld og egenkapital før og etter, hvem vinner (formuesoverføring til kreditorene, gjelden ble priset før fusjonen). Så et aksjebytte med synergier regnet med formlene på formelarket: y, bytteforhold, NPV for partene, største bytteforhold kjøperens aksjonærer godtar. Hale: hvorfor risikoreduksjon ikke er et motiv for aksjonærene, eller hva de kan gjøre for å hente verdien tilbake. Annen oppbygging enn pred5 E6 og pred3 E6. L12 s16 til s18 og s27 til s28, opptak 16 (1:27:59 til 1:31:43) |

**Det som fortsatt ikke har plass** (dekket i tidligere sett): budkampen om bank D (pred4 E6),
vinnerens forbannelse i IPO (pred3 E3), signalisering og sertifisering (pred4 E4, HA1 E3),
«gambling for resurrection» med kovenant (pred4 E3), senior og junior gjeld fra noterte calls
(`mk-senior-junior`), FTE og fast låneplan (pred5 E4, pred3 E4), MM mot virkeligheten som teori
(pred1 E2). Ber Magnus om et tredje sett, er det disse som står for tur.

## Data

Skribenten eier bare `fag/fie402/_pred/predN_regn.py`, `predN.json` og `predN_svar.json`.

- `predN_regn.py` regner alle tall med full presisjon og skriver de to filene. Kjør med
  `python3 -I`, med `assert` på alle sjekker (WACC = APV, summer som skal gå opp, ρ mellom 0 og 1).
- `predN.json`: hele settet (`id`, `kind: "mock"`, `fane: "pred"`, `nr`, `label`, `minutes: 180`,
  `points: 100`, `format`, `note`, `facts`, `exercises`). Oppgavene som i deleksamenene:
  `n`, `title`, `points`, `topic`, `chapters`, `body`, `merke`, `parts` med `label`, `points`,
  `body`, `solution`, `criteria`. Teorioppgaver uten `parts` har `solution` og `criteria` på
  oppgaven.
- `predN_svar.json`: svar-data etter `docs/fie402-svar-spek.md`, nøkler `"predN:<n>:<etikett>"`
  (teorioppgave uten deler: `"predN:<n>:"`).

Ikke rør `sett.js`, `svar.js`, `_svar/` eller andre filer.

## Kontroll før levering

1. `python3 -I fag/fie402/_pred/predN_regn.py` uten feil.
2. `python3 tools/flett-pred.py fie402 --sett predN` viser ingen `FEIL`.
3. Hvert tall i svar-dataene står i løsningsteksten, eller er merket `regnet: true` med `merknad`.
4. `grep -rn` etter firmanavnene og hovedtallene dine i `fag/fie402/` (også `_prove`, `_mk`,
   `_del`, `_ov`, `sett.js`) gir ingen treff utenfor dine filer.

## Kontroll etterpå

Hvert sett løses blindt av en uavhengig kontrollør fra `python3 tools/flett-pred.py fie402
--blind <mappe>`. Kontrolløren regner alt på nytt, sammenligner med løsningen og vurderer om
hvert ledd har ett forsvarlig svar, om feltnavn og `topic` røper svaret og om eksamenen ligner
Kurbatov. Funnene rettes. Så `--skriv`, `python3 tools/bygg-svar.py fie402`,
`node tools/sjekk-sett.js`, `node tools/sjekk-svar.js fie402 predN`, `node tools/sjekk-prove.js
fie402`. Til slutt bumpes byggnummeret.
