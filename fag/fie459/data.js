/* ===================== FIE459 SUSTAINABLE FINANCE · FAGDATA =====================
   Fagteksten er på engelsk, som i FIE402: kurset undervises på engelsk og
   eksamen besvares på engelsk, så begrepene må være kursets egne. Appens
   grensesnitt og studieplanen er på norsk.

   Pensumteksten står IKKE her. Den parses fra FIE459_Manual.html, som bygges av
   fragmentene i fag/fie459/_fragmenter/ med tools/fie459-bygg-manual.py.

   Faget er bevisst kort: én kapittel per forelesning, skrevet for å gi en grei
   forståelse av hvert tema. Eksamen er 3 timers digital skoleeksamen med lukket
   bok, flervalg og sant/usant, 16. desember 2026. Det finnes ingen tidligere
   eksamenssett.

   Kontrakten for innholdet: docs/fie459-forfatterspek.md.
   ============================================================================= */
window.EDU_DATA = window.EDU_DATA || {};

/* ===================== STUDIEPLAN: EKSAMENSUKA =====================
   Byttet ut 6. desember 2026 med gameplanen for eksamensuka (emnemappen:
   «FIE459 Gameplan eksamen 16.12.md»). Datostyrt: dag 1 er mandag 7. desember,
   etter Corp-eksamen, og dag 9 er tirsdag 15. desember. Eksamen er onsdag 16.

   Dagsformen: opptil 8 timer på lesesal med spørsmål, så mat og pause, så en
   lang tur med en NotebookLM-podkast om neste dags pakke. Pakkene er A (F1–3),
   B (F4–6), C (F7–9), D (F10–13) og E (gjesteforelesningene og artiklene).

   Hver linje i «Gjør dette» lenker rett inn i arbeidet:
     #/trening?sjekk=<id>                 en fast runde (temaer.py, PAKKER)
     #/trening?sjekk=<pakke>-kort         eksamensstil: korte spørsmål etter
                                          foreleserens eksempler (7. desember)
     #/trening?temaer=a,b&modus=feil      en feilrunde i de temaene
     #/sett?id=prove1&modus=exam          prøveeksamenen på tid
     #/sett?id=abc1&modus=exam            repetisjonseksamen fra pakke A til C (10. desember)
   Podkastkildene ligger i emnemappen, i NotebookLM-kilder/.

   Den gamle planen med 8 moduler fra september ligger i git-historikken.
   ====================================================== */
const _A = "sf,etikk,eksternaliteter", _B = "stakeholder,governance,forretningsmodell",
  _C = "rapportering,investering,esg-priser", _D = "obligasjoner,bank,forsikring,koalisjoner", _E = "gjest,artikler";
const _ALLE = [_A, _B, _C, _D, _E].join(",");
const _kilde = (x, navn) => `Last opp «FIE459 NotebookLM source package ${x} ${navn}.md» fra NotebookLM-kilder i emnemappen. Prompten står i «FIE459 NotebookLM prompt.md» i samme mappe.`;
/* Repetisjon (8. desember): en blandet runde fra pakkene før, sist på hver pakkedag
   fra B. Rundene er faste (temaer.py, REPETISJON) og holder foreleserens åtte utenfor. */
const _REP = { B: ["A", 20], C: ["A og B", 25], D: ["A, B og C", 30], E: ["A, B, C og D", 30] };
const _rep = (x) => ({ t: `Repetisjon · pakke ${_REP[x][0]}`, sub: `${_REP[x][1]} blandede spørsmål fra pakkene før, også det du svarte riktig på. 15–25 minutter, så det gamle ikke glipper.`, rute: `#/trening?sjekk=rep-${x.toLowerCase()}` });
/* Flyt (10. desember): endeløs øving der appen velger neste spørsmål og starter med
   hullene dine. Erstatter den faste repetisjonsrunden fra dag 5. */
const _flyt = (pakker, navn) => ({ t: `Flyt · ${navn}`,
  sub: "Appen velger spørsmålene: først det du har bommet på, så de svakeste temaene. Det du kan, holdes unna. Trykk «Jeg gjettet» (G) når du traff på flaks. Hold på så lenge du orker, gjerne 30–60 minutter.",
  rute: `#/flyt?pakker=${pakker}` });
const _medFlyt = (t, rep, f) => t.map((x) => (x.rute === `#/trening?sjekk=${rep}` ? f : x));
const _pakkedag = (x, temaer, runder, nesteX, nesteNavn, gårs) => [
  ...(gårs ? [{ t: "Start med gårsdagens feil", sub: "Bare det du bommet på i går. 20–40 minutter.", rute: `#/trening?temaer=${gårs}&modus=feil` }] : []),
  { t: `Eksamensstil · pakke ${x}`, sub: "Korte spørsmål som foreleserens eksempler: én linje, korte alternativer og ja/nei med nektelser. Ta dem først.", rute: `#/trening?sjekk=${x.toLowerCase()}-kort` },
  { t: `Sant/usant · pakke ${x}`, sub: x === "A" ? "Raskt gjennom alle påstandene. Merk med M det du blander sammen." : "20 påstander, likt fra hvert tema. Rundt 10 minutter. Merk med M det du blander sammen.", rute: `#/trening?sjekk=${x.toLowerCase()}-tf` },
  /* Et tredje felt (antall) korter runden til de N første spørsmålene (sjekk-id «…-topp<N>»,
     se sjekkFor i js/bundle-trening.js). Ikke et trekk fra temaet, for det ville tatt med
     foreleserens åtte. */
  ...runder.map(([id, navn, n]) => ({ t: navn,
    sub: n ? `Kort runde: ${n} spørsmål. Under 80 % riktig? Ta hele runden under Eksamenstrening.` : "Alle flervalgene i temaet. Les den fulle gjennomgangen når du bommer.",
    rute: `#/trening?sjekk=${x.toLowerCase()}-${id}${n ? "-topp" + n : ""}` })),
  { t: `Feilrunde · pakke ${x}`, sub: "Bare det du bommet på i dag. Bommer du igjen, slå opp i kapitlet.", rute: `#/trening?temaer=${temaer}&modus=feil` },
  ...(gårs ? [_rep(x)] : []),
  ...(nesteX ? [{ t: `Kveld: podkast om pakke ${nesteX} på turen`, sub: _kilde(nesteX, nesteNavn) }] : []),
];
window.EDU_DATA.plan = {
  mode: "dates",
  totalDays: 9,
  startDate: "2026-12-07",
  examNote: "Onsdag 16. desember kl. 09–12 · digital skoleeksamen, lukket bok · 10 sant/usant (1 p), 30 flervalg (2 p), 10 flervalg (3 p) · ingen minuspoeng",
  phaseColors: {
    "Start": "slate",
    "Pakke A": "teal",
    "Pakke B": "amber",
    "Pakke C": "indigo",
    "Pakke D": "green",
    "Pakke E": "slate",
    "Prøveeksamen": "rose",
    "Siste dag": "rose",
  },
  days: [
    { day: 1, date: "2026-12-07", weekday: "Mandag", phase: "Start",
      title: "Etter Corp: hvil og første podkast",
      chapters: [], estMinutes: 60,
      goals: [
        "Hvile etter Corp-eksamen",
        "Høre historien i forelesning 1–3 på kveldsturen, så du kan gå rett på spørsmål i morgen",
      ],
      keyConcepts: ["SF 1.0–3.0", "Value vs values", "CSR, SRI and ESG", "Ethical theories", "Externality", "Internalisation"],
      review: [],
      tasks: [
        { t: "Hvil etter eksamen", sub: "Ingen FIE459 på dagtid i dag." },
        { t: "Lag podkasten for pakke A i NotebookLM", sub: _kilde("A", "lectures 1-3") },
        { t: "Hør den på kveldsturen", sub: "Forelesning 1–3: hva bærekraftig finans er, etikk og eksternaliteter." },
        { t: "Har du overskudd: se eksamensformatet", sub: "Kapittel 0 og eksamensinfoen i emnemappen. Ti minutter.", rute: "#/chapter/0" },
      ],
      milestone: "Klar til å starte",
      tip: "I morgen er det spørsmål fra første minutt. Podkasten i kveld gjør at du kjenner igjen stoffet." },

    { day: 2, date: "2026-12-08", weekday: "Tirsdag", phase: "Pakke A",
      title: "Pakke A: forelesning 1–3",
      chapters: [1, 2, 3], estMinutes: 360,
      goals: [
        "Skille CSR, SRI og ESG, value mot values, og plassere et eksempel på trappa fra finance as usual til SF 3.0",
        "Navngi den etiske teorien bak et argument og kjenne igjen rasjonaliseringer",
        "Forklare en eksternalitet, hvordan den internaliseres og hvorfor det stopper opp",
      ],
      keyConcepts: ["SF 1.0–3.0", "Starks' spectrum", "Utilitarianism", "Moral intensity", "Externality", "Integrated value"],
      review: [],
      tasks: [..._pakkedag("A", _A, [["sf", "F1 SF og ESG"], ["etikk", "F2 Etikk"], ["eksternaliteter", "F3 Eksternaliteter"]], "B", "lectures 4-6", null)],
      milestone: "Pakke A sitter",
      tip: "Eksamensstil er ren gjenkjenning: én linje og korte alternativer. Ja/nei-spørsmålene skjuler ofte en nektelse, som «non-consequentialist». Les hvert ord." },

    { day: 3, date: "2026-12-09", weekday: "Onsdag", phase: "Pakke B",
      title: "Pakke B: forelesning 4–6",
      chapters: [4, 5, 6], estMinutes: 380,
      goals: [
        "Skille shareholder value fra shareholder welfare og vite hva Friedman, Business Roundtable og Hart og Zingales mener",
        "Forklare agentproblemet, styrets rolle og ESG-koblet lønn",
        "Bruke materialitet og integrated value på en forretningsmodell",
      ],
      keyConcepts: ["Shareholder welfare", "Stakeholder theory", "Agency", "Board", "Materiality", "Business model"],
      review: [1, 2, 3],
      tasks: _pakkedag("B", _B, [["stakeholder", "F4 Shareholder og stakeholder"], ["governance", "F5 Governance"], ["forretningsmodell", "F6 Forretningsmodeller"]], "C", "lectures 7-9", _A),
      milestone: "Pakke B sitter",
      tip: "Hart og Zingales og Friedman er ikke motpoler på alt. Vit nøyaktig hvor de er uenige." },

    { day: 4, date: "2026-12-10", weekday: "Torsdag", phase: "Pakke C",
      title: "Pakke C: forelesning 7–9",
      chapters: [7, 8, 9], estMinutes: 380,
      goals: [
        "Skille rapporteringsrammeverkene (TCFD, taksonomien, CSRD, SFDR) og enkel mot dobbel materialitet",
        "Plassere en investeringsstrategi fra eksklusjon til impact, og skille engagement fra exit",
        "Forklare om ESG påvirker avkastning gjennom risiko eller feilprising, og hva greenium er",
      ],
      keyConcepts: ["Double materiality", "EU taxonomy", "SFDR", "ESG integration", "Engagement", "Greenium"],
      review: [4, 5, 6],
      /* To repetisjonseksamener fra pakke A til C (10. desember), lagt inn før kveldens podkast. */
      tasks: ((t) => [...t.slice(0, -1),
        { t: "Repetisjonseksamen A til C · 1 på tid", sub: "35 spørsmål fra forelesning 1 til 9 i eksamensformatet: 7 sant/usant, 21 flervalg à 2 poeng og 7 à 3 poeng. Rundt to timer, trolig mindre.", rute: "#/sett?id=abc1&modus=exam" },
        { t: "Repetisjonseksamen A til C · 2 på tid", sub: "Samme format, andre spørsmål. Les løsningen på alt du bommet på i den første før du starter.", rute: "#/sett?id=abc2&modus=exam" },
        t[t.length - 1]])(_pakkedag("C", _C, [["rapportering", "F7 Rapportering"], ["investering", "F8 Investering for LTVC", 15], ["esg-priser", "F9 ESG og priser", 25]], "D", "lectures 10-13", _B)),
      milestone: "Pakke C sitter",
      tip: "Rapporteringsrammeverkene er lette å blande. Spør hvem som rapporterer, til hvem og med hvilken materialitet." },

    { day: 5, date: "2026-12-11", weekday: "Fredag", phase: "Pakke D",
      title: "Pakke D og E: forelesning 10–13, gjestene og artiklene",
      chapters: [10, 11, 12, 13], estMinutes: 250,
      goals: [
        "Skille grønne obligasjoner fra bærekraftskoblede, og vite hva Flammer (2021) fant",
        "Forklare risk-based mot value-based banking og de tre lånetypene hos DNB",
        "Bruke katastrofemodellen og VaR i forsikring, og vite hva en cat bond gjør",
        "Forklare hvorfor selskaper går i koalisjoner, gratispassasjerproblemet og backcasting",
      ],
      keyConcepts: ["Green bond", "Sustainability-linked bond", "Value-based banking", "Cat bond", "Free riding", "Backcasting"],
      review: [7, 8, 9],
      /* Kortet ned 11. desember: Magnus vil raskere over til Flyt. Eksamensstil tar ett spørsmål per
         begrep (51, ordnet slik i temaer.py), temarundene 10 hver, og resten av dagen er Flyt. */
      tasks: _medFlyt(_pakkedag("D", _D, [["obligasjoner", "F10 Obligasjoner", 10], ["bank", "F11 Bank", 10], ["forsikring", "F12 Forsikring", 10], ["koalisjoner", "F13 Koalisjoner", 10]], "E", "guest lectures and articles", _C),
        "rep-d", _flyt("a,b,c,d", "pakke A til D"))
        .map((x) => (x.rute === "#/trening?sjekk=d-kort"
          ? Object.assign({}, x, { sub: "Kort runde: 51 spørsmål, ett per oppgavetype i pakke D. Ta dem først. Rundt 25 minutter.", rute: "#/trening?sjekk=d-kort-topp51" })
          : x))
        /* Pakke E lagt inn her 11. desember (Magnus: «Sett pakke E inn i pakke D. Kort. Så er det
           fra i morgen kun oppgaveøving»): ett spørsmål per oppgavetype (30 av 38, resten finnes bare som Flyt-varianter) før Flyt, og Flyt tar
           hele pensum. Podkasten om pakke E er tatt ut. */
        .filter((x) => !/podkast om pakke E/.test(x.t))
        .flatMap((x) => (/^#\/flyt/.test(x.rute || "")
          ? [{ t: "Eksamensstil · pakke E", sub: "Kort runde: 30 spørsmål, ett per oppgavetype fra gjestene og artiklene. Rundt 15 minutter. Mye kjenner du igjen fra pakke A til D. De siste åtte oppgavetypene kommer i Flyt.", rute: "#/trening?sjekk=e-kort-topp30" },
             { t: "Feilrunde · pakke E", sub: "Bare det du bommet på i pakke E.", rute: `#/trening?temaer=${_E}&modus=feil` },
             _flyt("a,b,c,d,e", "hele pensum")]
          : [x])),
      milestone: "Alt pensum er øvd på minst én gang",
      tip: "Kort dag med pakke D og E: ett spørsmål per oppgavetype. Så over til Flyt, som tar det du bommer på igjen med nye formuleringer. Fra i morgen er det bare oppgaveøving." },

    /* Fra 12. desember er det bare oppgaveøving (Magnus 11. desember). Pakke E ble tatt kort på dag 5. */
    { day: 6, date: "2026-12-12", weekday: "Lørdag", phase: "Oppgaveøving",
      title: "Oppgaveøving: Kjernespørsmål, Flyt og regneoppgaver",
      chapters: [], estMinutes: 300,
      goals: [
        "Få alle kjernespørsmålene til å sitte",
        "Tette hullene Flyt finner i hele pensum",
        "Regne gjennom regneoppgavene én gang",
      ],
      keyConcepts: ["Kjernespørsmål", "Flyt", "Regneoppgaver"],
      review: [1, 4, 8, 11],
      tasks: [
        { t: "Kjernespørsmål", sub: "Start her. Det du svarte sikkert på i går, kommer til repetisjon. Hold på til køen er tom.", rute: "#/kjernesporsmal" },
        { t: "Gårsdagens feil · pakke D og E", sub: "Bare det du bommet på i går.", rute: `#/trening?temaer=${_D},${_E}&modus=feil` },
        /* Foreleseren på Canvas 8.12: «Simple calculation may be required, you are allowed to bring a calculator.» */
        { t: "Regneoppgaver fra hele kurset", sub: "Enkle utregninger med tall fra foilene, som foreleseren sa kan komme. Ta frem kalkulatoren og skriv tallet før du ser alternativene. 20–30 minutter.", rute: "#/trening?sjekk=regn" },
        _flyt("a,b,c,d,e", "hele pensum"),
        { t: "Stor feilrunde · pakke A–E", sub: "Alt du har bommet på hele uka. Ta så mange du rekker.", rute: `#/trening?temaer=${_ALLE}&modus=feil` },
      ],
      milestone: "Kjernespørsmålene sitter",
      tip: "Bare oppgaver i dag. Kjernespørsmål først, så Flyt. Bytt til regneoppgavene når du trenger en pause fra flervalg." },

    { day: 7, date: "2026-12-13", weekday: "Søndag", phase: "Prøveeksamen",
      title: "Prøveeksamen 1 på tid",
      chapters: [], estMinutes: 360,
      goals: [
        "Ta en hel prøveeksamen i eksamensformatet på tre timer",
        "Forstå hver feil, og øve videre på temaene der du bommet",
      ],
      keyConcepts: ["Eksamensformatet", "Tidsbruk", "Skillelinjene"],
      review: [],
      tasks: [
        { t: "Foreleserens åtte eksempelspørsmål", sub: "Ordrett fra timen, med hennes fasit. Fem minutter før prøven, så du har stilen og nivået i hodet. De dekker hele pensum, derfor kommer de først nå.", rute: "#/trening?sjekk=foreleser" },
        { t: "Prøveeksamen 1 på tid", sub: "Tre timer, som eksamen. Svar på alt: feil gir ikke minuspoeng.", rute: "#/sett?id=prove1&modus=exam" },
        { t: "Gå gjennom hver feil", sub: "Åpne prøven i øvingsmodus og les løsningen på alt du bommet på eller var usikker på.", rute: "#/sett?id=prove1" },
        _flyt("a,b,c,d,e", "hele pensum"),
        { t: "Kveld: podkast om feilene dine", sub: "Trykk «Kopier det jeg ikke kunne» i prøveeksamenen, lim det inn som kilde i NotebookLM og bruk feilprompten i «FIE459 NotebookLM prompt.md»." },
      ],
      milestone: "Første prøve tatt",
      tip: "Bruk ikke mer enn tre minutter på ett spørsmål første gang. Merk det og kom tilbake." },

    { day: 8, date: "2026-12-14", weekday: "Mandag", phase: "Prøveeksamen",
      title: "Prøveeksamen 2 på tid",
      chapters: [], estMinutes: 360,
      goals: [
        "Ta den vanskeligere prøveeksamenen på tre timer",
        "Lukke de siste hullene",
      ],
      keyConcepts: ["Eksamensformatet", "Tidsbruk", "Skillelinjene"],
      review: [],
      tasks: [
        { t: "Prøveeksamen 2 på tid", sub: "Litt vanskeligere enn eksamen. Tre timer.", rute: "#/sett?id=prove2&modus=exam" },
        { t: "Gå gjennom hver feil", sub: "Øvingsmodus, løsningen på alt du bommet på eller var usikker på.", rute: "#/sett?id=prove2" },
        _flyt("a,b,c,d,e", "hele pensum"),
        { t: "Kveld: podkast om feilene dine", sub: "Samme framgangsmåte som i går, med feilene fra prøveeksamen 2." },
      ],
      milestone: "Begge prøvene tatt",
      tip: "Sammenlign med prøve 1: er det de samme temaene som går igjen? Da er det dem du øver på i morgen." },

    { day: 9, date: "2026-12-15", weekday: "Tirsdag", phase: "Siste dag",
      title: "Kort dag: bare det du blander",
      chapters: [0], estMinutes: 180,
      goals: [
        "Gå gjennom det du har merket og det du fortsatt bommer på",
        "Varme opp med sant/usant fra hele kurset",
        "Hvile og legge deg tidlig",
      ],
      keyConcepts: ["Skillelinjene", "Det du har merket"],
      review: [],
      tasks: [
        { t: "Alt du har merket med M", sub: "Skillene du har blandet hele uka.", rute: `#/trening?temaer=${_ALLE}&modus=merket` },
        { t: "Siste feilrunde", sub: "Høyst 60 spørsmål.", rute: `#/trening?temaer=${_ALLE}&modus=feil&antall=60` },
        { t: "Foreleserens åtte eksempelspørsmål", sub: "En gang til, så du har stilen i hodet.", rute: "#/trening?sjekk=foreleser" },
        { t: "Ja/nei fra hele kurset", sub: "Alle ja/nei-spørsmålene i eksamensstil. Les hvert ord: nektelsene avgjør.", rute: "#/trening?sjekk=slutt-janei" },
        { t: "Sant/usant fra hele kurset", sub: "25 påstander, 10 minutter.", rute: "#/trening?sjekk=slutt-tf" },
        { t: "Les eksamensformatet en gang til", sub: "Kapittel 0. Onsdag kl. 09, NHH, ta med PC og lader.", rute: "#/chapter/0" },
        { t: "Rolig tur og tidlig kveld", sub: "Ingen ny podkast. Søvn gir mer enn én time til." },
      ],
      milestone: "Klar for eksamen",
      tip: "Lukket bok: det som sitter er det du kan bruke. Les hvert ord i påstanden, særlig «always», «only» og «can»." },
  ],
};

/* ===================== FLASHCARDS =====================
   Skrevne kort per kapittel, i tre kortstokker som FIE402: begrep, mekanisme og
   intuisjon. Første versjon ble flettet inn fra agentutkast; nå er denne blokken
   kilden. id-ene er lagringsnøkler og endres aldri.
   ====================================================== */
/* <FLASHCARDS> */
window.EDU_DATA.flashcards = [
  {
    "id": "fc0-1",
    "ch": 0,
    "deck": "begrep",
    "front": "FIE459 exam format",
    "back": "<b>3-hour closed-book digital school exam</b>, 16 December 2026, 70% of the grade.<br>Multiple-choice and true/false questions, answered in English.<br>Focus: economic intuition, not calculation."
  },
  {
    "id": "fc0-2",
    "ch": 0,
    "deck": "begrep",
    "front": "The group project in brief",
    "back": "Groups of five choose <b>one of five industries</b>, <b>one strategy from Lecture 8</b> and <b>five listed stocks</b> with weights summing to 100% (no short selling), and judge whether the sustainability story is <b>already priced</b> (Lecture 9).<br>Max 5 pages, deadline 12 November, 30% of the grade.<br>Points: 20 mandate and strategy, 30 stocks, 15 evidence, 20 portfolio, 15 pricing and reflection."
  },
  {
    "id": "fc0-3",
    "ch": 0,
    "deck": "intuisjon",
    "front": "How is a false true/false statement usually built?",
    "back": "It is correct except for <b>one swapped element</b>: the wrong side of a distinction (outside-in vs inside-out, action vs measurement, moral hazard vs adverse selection) or an absolute word such as «always» or «only».<br>Check every clause."
  },
  {
    "id": "fc1-1",
    "ch": 1,
    "deck": "begrep",
    "front": "Sustainable finance: the two definitions",
    "back": "<b>Schoenmaker and Schramade (2019):</b> how finance (investing and lending) interacts with economic, social and environmental issues. Broad and two-way.<br><b>European Commission:</b> taking ESG considerations into account in investment decisions, leading to more long-term investment in sustainable activities. A process with an intended result."
  },
  {
    "id": "fc1-2",
    "ch": 1,
    "deck": "mekanisme",
    "front": "The concept chain: how are stakeholders, CSR, SRI and ESG related?",
    "back": "Sustainability requires taking care of stakeholders → <b>stakeholder management</b> → put into practice through <b>CSR</b> (corporate side) and <b>SRI</b> (investor side) → outcomes measured by <b>ESG metrics</b>.<br>CSR and SRI are actions; ESG is measurement. Most empirical problems arise at the measurement step."
  },
  {
    "id": "fc1-3",
    "ch": 1,
    "deck": "begrep",
    "front": "Double materiality",
    "back": "<b>Financial materiality</b> (outside-in): how sustainability issues affect the firm. Primary audience: investors.<br><b>Impact materiality</b> (inside-out): how the firm affects people and planet.<br>An impact can become financially material over time."
  },
  {
    "id": "fc1-4",
    "ch": 1,
    "deck": "begrep",
    "front": "Value versus values (Starks 2023)",
    "back": "<b>Value:</b> ESG matters because it is financially material to risk and return.<br><b>Values:</b> nonpecuniary preferences, e.g. not wanting to finance or profit from objectionable firms.<br>Spectrum from values towards value: impact investing → SRI → classic ESG → traditional investing."
  },
  {
    "id": "fc1-5",
    "ch": 1,
    "deck": "intuisjon",
    "front": "Why is the evidence on whether ESG «pays» so mixed?",
    "back": "Studies pool funds with different motives. A <b>values</b> fund may knowingly accept lower returns; a <b>value</b> fund aims to earn more. The average describes neither, so Starks wants the motives separated before performance is judged.<br>Similarly, most ESG ratings assess business processes and risk (what value investors want), not outcomes for society (what values investors want)."
  },
  {
    "id": "fc1-6",
    "ch": 1,
    "deck": "begrep",
    "front": "Schoenmaker and Schramade: finance as usual, SF 1.0, 2.0 and 3.0",
    "back": "<b>Finance as usual:</b> max F, short term.<br><b>SF 1.0:</b> max F subject to S and E, short term.<br><b>SF 2.0:</b> optimise I = F + S + E (triple bottom line), medium term.<br><b>SF 3.0:</b> optimise S and E subject to F (common good), long term."
  },
  {
    "id": "fc1-7",
    "ch": 1,
    "deck": "begrep",
    "front": "Adverse selection vs moral hazard",
    "back": "Both stem from information asymmetry in the principal–agent problem.<br><b>Adverse selection:</b> taking advantage of undisclosed information in a contract.<br><b>Moral hazard:</b> one party takes on extra risk that hurts the other.<br>Remedies: governance, disclosure, regulation, auditing, ratings (including ESG ratings)."
  },
  {
    "id": "fc2-1",
    "ch": 2,
    "deck": "begrep",
    "front": "Normative vs descriptive ethical theories",
    "back": "<b>Normative:</b> what is right or wrong. Absolutism (eternal, universal principles: egoism, utilitarianism, duty, rights and justice) vs relativism (context-dependent: virtue, care, discourse, postmodern ethics).<br><b>Descriptive:</b> how ethical decisions are actually made, and which individual and situational factors influence them."
  },
  {
    "id": "fc2-2",
    "ch": 2,
    "deck": "begrep",
    "front": "Consequentialist vs non-consequentialist theories",
    "back": "<b>Consequentialist</b> (judge by outcomes): ethical egoism (one's own interest), utilitarianism (collective welfare; act or rule).<br><b>Non-consequentialist</b> (judge by principles): ethics of duty (Kant: act only on principles that could become universal law), rights and justice."
  },
  {
    "id": "fc2-3",
    "ch": 2,
    "deck": "mekanisme",
    "front": "The four stages of ethical decision-making (Rest 1986, Jones 1991)",
    "back": "Recognise the moral issue → make a moral judgement → establish moral intent → engage in moral behaviour.<br>Individual and situational factors act on every stage, so the chain can break anywhere."
  },
  {
    "id": "fc2-4",
    "ch": 2,
    "deck": "begrep",
    "front": "Kohlberg's stages of cognitive moral development",
    "back": "<b>Pre-conventional:</b> 1 obedience and punishment, 2 instrumental purpose and exchange.<br><b>Conventional:</b> 3 interpersonal accord and conformity, 4 social accord and system maintenance.<br><b>Post-conventional:</b> 5 social contract and individual rights, 6 universal ethical principles."
  },
  {
    "id": "fc2-5",
    "ch": 2,
    "deck": "begrep",
    "front": "Moral intensity: the six factors (Jones 1991)",
    "back": "Magnitude of consequences, social consensus, probability of effect, temporal immediacy, proximity, concentration of effect.<br>An issue-related situational factor: low intensity makes a moral issue less likely to be recognised at all."
  },
  {
    "id": "fc2-6",
    "ch": 2,
    "deck": "begrep",
    "front": "The six rationalisation tactics",
    "back": "<b>Denial of responsibility</b> («I had no choice»), <b>denial of injury</b> («no one lost anything»), <b>denial of victim</b> («they knew the risks»), <b>social weighting</b> («others are worse; who are you to judge?»), <b>appeal to higher loyalties</b> («I did it for the team»), <b>metaphor of the ledger</b> («I've earned it»)."
  },
  {
    "id": "fc2-7",
    "ch": 2,
    "deck": "intuisjon",
    "front": "Bénabou and Tirole (2010): which view of CSR is an agency problem?",
    "back": "<b>Insider-initiated corporate philanthropy</b>: managers spend other people's money on their own values.<br>By contrast, <b>win-win</b> CSR pays for itself (reputation, employee retention, lower risk), and <b>delegated philanthropy</b> carries out stakeholders' own prosocial preferences."
  },
  {
    "id": "fc3-1",
    "ch": 3,
    "deck": "begrep",
    "front": "Externality",
    "back": "A positive or negative effect on agents <b>not involved</b> in the production or consumption of the product or service. Because prices leave it out, the free market allocates resources at a socially suboptimal level: a <b>market failure</b>."
  },
  {
    "id": "fc3-2",
    "ch": 3,
    "deck": "mekanisme",
    "front": "Why does a negative production externality lead to overproduction?",
    "back": "Supply reflects only the <b>marginal production cost</b>; the <b>marginal societal cost</b> lies above it. The market clears where demand meets supply, so Q<sub>e</sub> &gt; Q<sub>so</sub> and P<sub>e</sub> &lt; P<sub>so</sub>: too much, too cheap."
  },
  {
    "id": "fc3-3",
    "ch": 3,
    "deck": "intuisjon",
    "front": "Two-firm example: why does the free market choose the polluting option?",
    "back": "Option 1 earns a firm 100 − 20 = 80 but costs the other firm 10; option 2 earns 75 and harms no one. Each firm picks option 1 (80 &gt; 75).<br>Social welfare: 2 × (100 − 20 − 10) = 140 against 2 × 75 = 150. The 10 lands outside the decision, so nobody counts it."
  },
  {
    "id": "fc3-4",
    "ch": 3,
    "deck": "begrep",
    "front": "Internalisation",
    "back": "Bringing the costs or benefits of external effects into the decisions and prices of those responsible. Channels: <b>government</b> (taxes, quotas, subsidies), <b>civil society</b> (media), <b>investors</b> (strategy, engagement), <b>corporates</b>, <b>consumers</b>. Innovation by competitors can also force it."
  },
  {
    "id": "fc3-5",
    "ch": 3,
    "deck": "mekanisme",
    "front": "Three limitations to internalising externalities",
    "back": "<b>Territoriality of jurisdiction:</b> production moves to weaker regimes (California cap-and-trade; Bartram, Hou &amp; Kim 2022).<br><b>Information asymmetry, greenwashing:</b> e.g. selling polluting assets to less monitored private firms (Duchin, Gao &amp; Xu 2024).<br><b>Political frictions:</b> policy uncertainty and lobbying (USD 277k anti- vs 185k pro-climate a year; Leippold, Sautner &amp; Yu 2024)."
  },
  {
    "id": "fc3-6",
    "ch": 3,
    "deck": "begrep",
    "front": "Integrated value and stranded assets",
    "back": "I = F + S + E. Original process: F 15, S −3, E −3, so I = 9. Optimised: F 14, S −1, E −1, so I* = 12. Internalising costs 1 in F but adds 3 in I.<br>Firms may do it early to avoid <b>stranded assets</b> once government, employees or the public make them pay."
  },
  {
    "id": "fc3-7",
    "ch": 3,
    "deck": "mekanisme",
    "front": "Air France-KLM: carbon charge and pass-on",
    "back": "Charge = carbon price × emissions: at EUR 100/t, 32.7 million t gives about EUR 3.3 billion, more than twice 2017 EBIT of EUR 1,423 million.<br>EBIT hit = charge × (1 − pass-on): the full charge at 0%, zero at 100%. Pass-on is likely low in a price-competitive industry."
  },
  {
    "id": "fc4-1",
    "ch": 4,
    "deck": "begrep",
    "front": "Shareholder theory vs stakeholder theory",
    "back": "<b>Shareholder theory</b> (Friedman 1970): the social responsibility of business is to increase its profits, within law and ethical custom.<br><b>Stakeholder theory</b> (Freeman): the firm is also responsible to employees, creditors, customers, suppliers, the community and the environment. The Business Roundtable statement (2019, about 200 CEOs): serve all stakeholders."
  },
  {
    "id": "fc4-2",
    "ch": 4,
    "deck": "mekanisme",
    "front": "Why do critics say a stakeholder objective raises agency costs?",
    "back": "<b>Jensen (2002):</b> managers get to design their own objective function.<br><b>Mehrotra &amp; Morck (2017):</b> shareholder value is a bright line; stakeholder welfare an ill-defined charge.<br><b>Bebchuk &amp; Tallarita (2020):</b> no answer to who counts, trade-offs overlooked, no aggregation method, so everything is left to managers' discretion."
  },
  {
    "id": "fc4-3",
    "ch": 4,
    "deck": "intuisjon",
    "front": "Why did the Harvard Law School Forum call the Business Roundtable statement legally incorrect and unnecessary?",
    "back": "<b>Incorrect:</b> under Delaware law directors owe fiduciary duties to the shareholders.<br><b>Unnecessary:</b> the business judgement rule already protects directors' decisions if they meet their duties of care and loyalty, so they can pursue the statement's aims without it."
  },
  {
    "id": "fc4-4",
    "ch": 4,
    "deck": "begrep",
    "front": "Hart &amp; Zingales (2017): shareholder welfare vs market value",
    "back": "Shareholders care about money <i>and</i> values, so firms should maximise shareholder <b>welfare</b>. Friedman's separation (firms make money, people do good) holds only if the activity is <b>separable</b> (charity) or government fully internalises the externality. When profit and damage are <b>non-separable</b>, the firm can avoid harm that shareholders cannot undo. Remedy: shareholder votes on broad policy."
  },
  {
    "id": "fc4-5",
    "ch": 4,
    "deck": "mekanisme",
    "front": "Amoral drift",
    "back": "Dispersed shareholders tender to a bidder who will turn a clean firm dirty, because none is pivotal and so none feels responsible. The reverse deal (buy a dirty firm, clean it up) loses money, so nobody makes it. Unrestricted, public firms drift towards <b>social indifference</b>. A vote fixes it, because a potentially pivotal voter feels responsible."
  },
  {
    "id": "fc4-6",
    "ch": 4,
    "deck": "begrep",
    "front": "Edmans (2020): grow the pie",
    "back": "<b>Pie-splitting</b> mentality: what stakeholders gain, shareholders lose. <b>Pie-growing</b> mentality: companies can deliver both purpose and profit.<br>Purpose = the answer to <i>how is the world a better place by your company being here?</i>"
  },
  {
    "id": "fc4-7",
    "ch": 4,
    "deck": "intuisjon",
    "front": "How do supply chains carry ESG risk to a firm?",
    "back": "Nestlé stopped buying Cargill soy it could not trace to specific plantations (deforestation risk). Heat exposure hurts a firm's performance and its customers' operating income. After E&amp;S incidents at foreign suppliers, US firms cut imports by around 30% (Bisetti et al. 2024). The lecture points to the EU Corporate Sustainability Due Diligence Directive."
  },
  {
    "id": "fc5-1",
    "ch": 5,
    "deck": "begrep",
    "front": "Agency costs, and why the principal–agent problem arises",
    "back": "<b>Agency costs:</b> what owners (principals) incur to make managers (agents) act in their interest.<br>The problem arises because the agent has <b>superior information</b>, chooses her behaviour <b>after the contract</b> and can conceal the outcome, and <b>cannot be monitored</b> efficiently or costlessly."
  },
  {
    "id": "fc5-2",
    "ch": 5,
    "deck": "begrep",
    "front": "Adverse selection vs moral hazard",
    "back": "<b>Adverse selection:</b> before the transaction; hidden information is exploited (the riskiest borrowers seek loans; Akerlof's lemons).<br><b>Moral hazard:</b> after the transaction; behaviour changes because others bear the risk (debt overhang, asset substitution)."
  },
  {
    "id": "fc5-3",
    "ch": 5,
    "deck": "mekanisme",
    "front": "Voice vs exit",
    "back": "<b>Voice:</b> voting at the annual meeting and engagement ('jawboning').<br><b>Exit:</b> selling. It hurts a value-destroying manager ex post through a lower share price, and the <b>threat</b> of it makes him maximise value ex ante."
  },
  {
    "id": "fc5-4",
    "ch": 5,
    "deck": "begrep",
    "front": "Corporate governance",
    "back": "The system of controls, regulations and incentives that minimises agency costs between managers and investors and prevents corporate fraud, without unduly burdening managers with the firm's risk. OECD: it builds <b>trust, transparency and accountability</b> for long-term investment, financial stability and business integrity."
  },
  {
    "id": "fc5-5",
    "ch": 5,
    "deck": "mekanisme",
    "front": "Efficient vs adaptive markets hypothesis",
    "back": "<b>EMH (Fama 1970):</b> prices incorporate all relevant information and reflect long-term fundamental value.<br><b>AMH (Lo 2017):</b> efficiency depends on the number and nature of market participants adapting to a changing environment. With few groups or a new risk, markets are less efficient, so <b>carbon may not yet be fully priced</b>."
  },
  {
    "id": "fc5-6",
    "ch": 5,
    "deck": "intuisjon",
    "front": "Governance challenges of SF 1.0 vs SF 2.0",
    "back": "<b>SF 1.0:</b> managers less accountable (several objectives are hard to measure and control); conflicts between shareholders and stakeholders unresolved; S and E hard to measure.<br><b>SF 2.0:</b> how to balance all stakeholders; more subjectivity, so potentially higher agency costs; how to measure integrated value.<br>The broader the objective, the harder it is to hold managers to it."
  },
  {
    "id": "fc5-7",
    "ch": 5,
    "deck": "intuisjon",
    "front": "Does ESG-linked executive pay work?",
    "back": "Evidence: a <b>weak, non-causal</b> correlation between ESG pay and ESG performance. Concerns: short-term tactical targets, vague discretionary measures, low transparency.<br>Starbucks's fix: sustainability moved from the annual bonus to a <b>three-year modifier</b> of performance-based equity awards."
  },
  {
    "id": "fc6-1",
    "ch": 6,
    "deck": "begrep",
    "front": "Business model: definition and three components",
    "back": "How a firm <b>creates, delivers and captures value</b> (Osterwalder and Pigneur, 2010).<br>Johnson et al. (2008): <b>customer value proposition</b> (does a job alternatives do not), <b>profit formula</b> (revenue model, cost structure, margins, inventory turnover), <b>key resources and processes</b> (people, products, facilities, equipment, brand)."
  },
  {
    "id": "fc6-2",
    "ch": 6,
    "deck": "begrep",
    "front": "Intangible assets vs intangible resources",
    "back": "<b>Intangible assets</b> (e.g. goodwill) are on the balance sheet. <b>Intangible resources</b> (e.g. human capital) are not.<br>Goodwill = acquisition price above the book value of the assets; not necessarily a good measure of intangible resources.<br>Haskel and Westlake (2017): intangibles are sunk costs, generate spillovers, are often scalable and have synergies."
  },
  {
    "id": "fc6-3",
    "ch": 6,
    "deck": "mekanisme",
    "front": "The DuPont formula, and what Oatly's 2022 numbers show",
    "back": "ROE = (net profit / sales) × (sales / assets) × (assets / equity) = <b>net profit margin × asset turnover × financial leverage</b>.<br>Oatly 2022: −57% × 0.58 × 1.5 = −50%.<br>0.58 is <b>asset turnover</b>, not a return. With a negative margin, higher turnover and leverage make ROE more negative: the margin is the root problem."
  },
  {
    "id": "fc6-4",
    "ch": 6,
    "deck": "begrep",
    "front": "Financial vs impact vs double materiality",
    "back": "<b>Financial</b> (SASB): information reasonably likely to be important to investors. Outside-in.<br><b>Impact</b> (GRI): topics that affect economic, environmental and social value for the firm, its stakeholders and society. Inside-out.<br><b>Double</b>: both lenses; an issue is material if either applies."
  },
  {
    "id": "fc6-5",
    "ch": 6,
    "deck": "intuisjon",
    "front": "Does good performance on every ESG issue pay?",
    "back": "No. Khan, Serafeim and Yoon (2016): firms that perform well on <b>material</b> issues outperform; performance on <b>immaterial</b> issues does not matter.<br>And materiality moves: issues can become financially material over time (Rogers and Serafeim, pathways to materiality)."
  },
  {
    "id": "fc6-6",
    "ch": 6,
    "deck": "begrep",
    "front": "The three impact criteria",
    "back": "<b>Material:</b> relevant to value drivers (sales, profits, investment, cost of capital).<br><b>Intentional:</b> a deliberate choice, part of strategy and purpose.<br><b>Transformational:</b> drives major change for the better through business model, technology, scale or standards."
  },
  {
    "id": "fc6-7",
    "ch": 6,
    "deck": "begrep",
    "front": "Seven guidelines for long-term value creation (Schoenmaker and Schramade, 2019)",
    "back": "1. Make purpose a key part of strategy.<br>2. Integrate sustainability and externalities in all functions.<br>3. Communicate long-term goals to all stakeholders.<br>4. Deliver on what you promise.<br>5. Build long-term intangibles for transformational change.<br>6. Measure performance on the long term and on meeting the purpose.<br>7. Long-term incentives; <b>get rid of short-term variable pay</b>."
  },
  {
    "id": "fc7-1",
    "ch": 7,
    "deck": "begrep",
    "front": "Who is the report for? GRI vs SASB, ISSB and TCFD vs CSRD",
    "back": "<b>GRI</b>: impact materiality (inside-out), for all stakeholders.<br><b>SASB, ISSB, TCFD</b>: financial materiality (outside-in), for investors.<br><b>CSRD/ESRS</b>: double materiality, both lenses at once."
  },
  {
    "id": "fc7-2",
    "ch": 7,
    "deck": "begrep",
    "front": "The six capitals of Integrated Reporting",
    "back": "Financial, manufactured, intellectual, human, social and relationship, natural.<br>Integrated Reporting widens reporting from the first two to all six.<br>Evidence: it beats no ESG reporting and ESG reporting in the annual report, but switching from a stand-alone ESG report brings no benefit."
  },
  {
    "id": "fc7-3",
    "ch": 7,
    "deck": "begrep",
    "front": "TCFD's four pillars",
    "back": "<b>Governance:</b> board oversight and management's role.<br><b>Strategy:</b> impact of climate risks and opportunities; resilience under scenarios, including 2°C or lower.<br><b>Risk management:</b> how climate risks are identified, assessed and managed.<br><b>Metrics and targets:</b> Scope 1, 2 and, if appropriate, 3 emissions; targets.<br>Investor-focused, disclosed in annual financial filings."
  },
  {
    "id": "fc7-4",
    "ch": 7,
    "deck": "mekanisme",
    "front": "When is an economic activity taxonomy-aligned?",
    "back": "It must pass all three tests:<br>1. <b>Substantial contribution</b> to at least one of six environmental objectives.<br>2. <b>Do no significant harm</b> to the other five.<br>3. <b>Minimum safeguards</b> (OECD Guidelines, UN Guiding Principles).<br>Measured by technical screening criteria. Objectives: climate mitigation, climate adaptation, water and marine resources, circular economy, pollution prevention and control, biodiversity and ecosystems."
  },
  {
    "id": "fc7-5",
    "ch": 7,
    "deck": "begrep",
    "front": "NFRD, CSRD, ESRS and the Omnibus",
    "back": "NFRD (about 12,000 companies) was replaced by <b>CSRD</b> (about 50,000), reporting under <b>ESRS</b> with double materiality and IROs (impacts, risks, opportunities).<br><b>Omnibus</b> (26 February 2025): scope narrowed to at least 1,000 employees and net turnover above EUR 450m, from financial year 2027. The Commission estimates 80% of previously covered companies fall out."
  },
  {
    "id": "fc7-6",
    "ch": 7,
    "deck": "intuisjon",
    "front": "Why do ESG ratings disagree, and does more disclosure fix it?",
    "back": "Companies report in varied, inconsistent ways, and <b>benchmarking</b> (the choice of peers) drives the ranking.<br>Kotsantonis (2019): disagreement among data providers is large and <b>increases</b> with the quantity of public information. More data does not bring more agreement."
  },
  {
    "id": "fc7-7",
    "ch": 7,
    "deck": "intuisjon",
    "front": "Does a low carbon footprint mean low climate risk?",
    "back": "No (PwC guest lecture). A firm's carbon footprint is irrelevant to its exposure to <b>physical</b> climate risk, which arrives through own operations, supply chains and customer markets.<br>Climate risk is a today issue: global natural-disaster losses were estimated at USD 417 billion in 2024."
  },
  {
    "id": "fc8-1",
    "ch": 8,
    "deck": "begrep",
    "front": "The investment chain",
    "back": "<b>Beneficiaries/clients</b> → <b>asset owners</b> (pension funds, insurers, investment funds) → <b>asset managers</b> → <b>companies</b> (shares and bonds).<br>Each link is a principal–agent relationship with its own horizon and incentives, which is why long chains are a barrier to sustainability."
  },
  {
    "id": "fc8-2",
    "ch": 8,
    "deck": "begrep",
    "front": "SFDR: Article 8 versus Article 9",
    "back": "<b>Article 8:</b> promotes environmental or social characteristics (typically exclusions + ESG integration + engagement).<br><b>Article 9:</b> sustainable investment is the objective, with do no significant harm and good governance (often thematic or impact).<br>Article 9 is the stricter claim; many funds moved from 9 to 8 to avoid greenwashing accusations."
  },
  {
    "id": "fc8-3",
    "ch": 8,
    "deck": "intuisjon",
    "front": "Can a best-in-class ESG fund hold an oil company?",
    "back": "Yes. Best-in-class ranks firms <i>within</i> each sector and keeps those above a hurdle, so the best oil producer can qualify.<br>Excluding the whole sector would be <b>negative screening</b>; picking firms top-down from a trend would be <b>thematic investing</b>."
  },
  {
    "id": "fc8-4",
    "ch": 8,
    "deck": "mekanisme",
    "front": "Why can an ESG constraint never raise the maximum Sharpe ratio?",
    "back": "A constraint shrinks the menu of portfolios, and the best on a smaller menu cannot beat the best on the full menu.<br><b>Not binding:</b> no cost. <b>Binding:</b> lower return or more risk.<br>This is the ESG-efficient frontier (Pedersen, Fitzgibbons and Pomorski 2021)."
  },
  {
    "id": "fc8-5",
    "ch": 8,
    "deck": "mekanisme",
    "front": "Overreliance on market metrics: the three layers",
    "back": "<b>Pricing:</b> the EMH says everything is priced, so invest passively.<br><b>Allocation:</b> MPT and CAPM measure risk by past volatility, so diversify.<br><b>Performance:</b> benchmarking to a market index.<br>Result: no role for E and S, and a passive investor can vote but cannot exit."
  },
  {
    "id": "fc8-6",
    "ch": 8,
    "deck": "begrep",
    "front": "Limits of ESG tools (ratings and indices)",
    "back": "<b>Add-ons</b> that do not address core issues.<br><b>Design limits:</b> little focus on materiality, reported data and policies only, industry-neutral, operations rather than products.<br><b>More problems:</b> bias to large companies, intuitively wrong scores, failure to spot material weaknesses."
  },
  {
    "id": "fc8-7",
    "ch": 8,
    "deck": "begrep",
    "front": "The six conditions for long-term value creation (LTVC)",
    "back": "1. Long investment horizons<br>2. Active management in a concentrated portfolio<br>3. Effective engagement<br>4. Performance analysis of value added in the real economy<br>5. Long-term alignment of the mandate between asset owner and manager<br>6. Keep the investment chain short"
  },
  {
    "id": "fc9-1",
    "ch": 9,
    "deck": "begrep",
    "front": "The two channels from ESG to firm value",
    "back": "<b>Cash-flow channel:</b> revenues, costs (including litigation), capex, stranded assets.<br><b>Cost-of-capital channel:</b> the discount rate. Evidence: better CSR goes with a lower cost of capital and better access to finance."
  },
  {
    "id": "fc9-2",
    "ch": 9,
    "deck": "mekanisme",
    "front": "Why should green assets have lower expected returns than brown?",
    "back": "<b>Taste premium:</b> investors like green, so demand pushes prices up and returns down.<br><b>Risk premium:</b> green assets hedge climate risk, so they are safer and earn less.<br>(Pástor, Stambaugh and Taylor 2022)"
  },
  {
    "id": "fc9-3",
    "ch": 9,
    "deck": "intuisjon",
    "front": "Green stocks beat brown by 174% cumulatively. Does green have higher expected returns?",
    "back": "No. Realised return = expected return + surprise. Climate concerns rose <i>unexpectedly</i> and repriced green upwards; purged of those shocks, green-minus-brown is essentially flat.<br>After the repricing, green's expected return is <b>lower</b>. That is the question behind «is the sustainability story already priced?»"
  },
  {
    "id": "fc9-4",
    "ch": 9,
    "deck": "begrep",
    "front": "The four portfolio objectives (Schoenmaker and Schramade)",
    "back": "<b>Max FV:</b> risk/return optimisation, finance as usual<br><b>Max FV s.t. SEV ≥ min:</b> exclusionary screening, SF 1.0<br><b>Max IV = FV + SEV:</b> ESG integration, SF 2.0<br><b>Max SEV s.t. FV ≥ min:</b> impact investing, SF 3.0"
  },
  {
    "id": "fc9-5",
    "ch": 9,
    "deck": "begrep",
    "front": "Is ESG a systematic factor?",
    "back": "Three tests (Research Affiliates): grounded in a deep literature, robust across definitions, robust across geographies.<br>Evidence is mixed (some studies: ESG adds to returns; others: it detracts), with no agreed risk or behavioural explanation. Europe 2009–2020 long-short: ESG −0.1% a year, nothing significant."
  },
  {
    "id": "fc9-6",
    "ch": 9,
    "deck": "mekanisme",
    "front": "The «washing machine» (Gollier and Pouget 2014)",
    "back": "A large activist investor buys non-responsible firms and makes them responsible, earning positive abnormal returns as the discount disappears.<br>Needs a <b>long horizon</b> and a <b>credible pro-social orientation</b>. The other channel is voting with your feet, which raises polluters' cost of capital."
  },
  {
    "id": "fc9-7",
    "ch": 9,
    "deck": "intuisjon",
    "front": "Does divesting from low-ESG energy firms help the green transition?",
    "back": "Not necessarily. Cohen, Gurun and Nguyen (2020): oil, gas and energy firms, low-ESG and often excluded from ESG funds, produce more and higher-quality green patents.<br>Blanket exclusion can starve key green innovators; reward-based incentives may work better."
  },
  {
    "id": "fc10-5",
    "ch": 10,
    "deck": "begrep",
    "front": "Bond valuation drivers: sovereign vs corporate",
    "back": "Price moves with the <b>yield to maturity</b>, which reflects risk, which is summarised in <b>ratings</b>.<br><b>Sovereign:</b> GDP, GDP growth, GDP per capita, inflation, external debt, default history.<br><b>Corporate:</b> default risk, loss given default, liquidity risk, credit migration risk."
  },
  {
    "id": "fc10-6",
    "ch": 10,
    "deck": "mekanisme",
    "front": "Why is ESG a downside story for debt holders?",
    "back": "Debt holders get at most the promised amount D; equity holders keep everything above it. An ESG strength adds little for the bondholder, but an ESG problem that pushes asset value below D causes a loss. So ESG enters bonds through <b>default risk, loss given default and the rating</b>."
  },
  {
    "id": "fc10-7",
    "ch": 10,
    "deck": "begrep",
    "front": "The four components of the Green Bond Principles (GBP, 2017)",
    "back": "1. <b>Use of proceeds</b>: exclusively green projects, described in the legal documentation.<br>2. <b>Project evaluation and selection</b>: objectives, process and eligibility criteria.<br>3. <b>Management of proceeds</b>: sub-account, tracked and verified.<br>4. <b>Reporting</b>: mandatory, on the use of proceeds."
  },
  {
    "id": "fc10-8",
    "ch": 10,
    "deck": "begrep",
    "front": "ICMA's four voluntary sets of principles plus the regulation beside them",
    "back": "Green Bond Principles (GBP), Social Bond Principles (SBP), Sustainability Bond Guidelines (SBG) and Sustainability-Linked Bond Principles (SLBP).<br>Regulation: the EU's <b>European Green Bond Standard</b>.<br>Green, social and sustainability bonds are <i>use of proceeds</i>; sustainability-linked bonds are not."
  },
  {
    "id": "fc10-9",
    "ch": 10,
    "deck": "mekanisme",
    "front": "Five reasons bonds matter for sustainability",
    "back": "1. <b>Maturity</b>: issuers must refinance, so investors can set terms.<br>2. <b>Market size</b>: larger than equities.<br>3. <b>Short «bad» bonds</b> (Adani in the FT).<br>4. <b>Engagement</b>.<br>5. <b>Signaling</b> (Flammer 2021)."
  },
  {
    "id": "fc10-10",
    "ch": 10,
    "deck": "intuisjon",
    "front": "Flammer (2021): why is the green bond effect strongest for first-time and certified issuers?",
    "back": "Her reading is <b>signaling</b>. A first green bond carries the most new information while third-party certification makes the signal harder to fake. After issuance, environmental performance improves and long-term, green ownership rises, so the signal is credible."
  },
  {
    "id": "fc10-11",
    "ch": 10,
    "deck": "begrep",
    "front": "Sustainability-linked derivative (ING and SBM Offshore, 2019)",
    "back": "An interest rate swap hedging SBM's floating rate credit facility: SBM pays fixed. ING sets a yearly ESG target (scored by Sustainalytics). Met: fixed rate <b>5–10 bp lower</b>. Missed: <b>5–10 bp penalty</b>.<br>Contrast: in HSBC's swap with Siemens Gamesa the rate never changes; ESG rating changes trigger donations."
  },
  {
    "id": "fc11-5",
    "ch": 11,
    "deck": "begrep",
    "front": "Risk-based vs value-based banking",
    "back": "<b>Risk-based</b>: sustainability enters credit risk management and the risk premium. SF 1.0 (exclusion) and SF 2.0 (ESG integration).<br><b>Value-based</b>: the bank lends to create social and environmental value. SF 3.0 (impact lending, microfinance).<br><i>Schoenmaker &amp; Schramade (2019)</i>"
  },
  {
    "id": "fc11-6",
    "ch": 11,
    "deck": "mekanisme",
    "front": "How does ESG reach a bank's credit decision?",
    "back": "Through <b>creditworthiness</b> (ESG factors move the credit risk indicators) and through <b>collateral value</b> (e.g. real estate).<br>Four-step credit score: (1) analyse the industry, (2) paths for the average company, (3) material ESG issues, (4) weight and combine.<br>Weber (2010): sustainability criteria improve the predictive validity of credit ratings."
  },
  {
    "id": "fc11-7",
    "ch": 11,
    "deck": "begrep",
    "front": "Green loan vs transition loan vs sustainability-linked loan (DNB guest lecture)",
    "back": "<b>Green</b>: proceeds earmarked for environmental investments (LMA Green Loan Principles).<br><b>Transition</b>: proceeds earmarked for investments that cut emissions (LMA guide for transition loans).<br><b>SLL</b>: general corporate purposes; margin rises or falls with pre-agreed targets (LMA SLL Principles)."
  },
  {
    "id": "fc11-8",
    "ch": 11,
    "deck": "intuisjon",
    "front": "Why are a bank's most important ESG issues indirect?",
    "back": "A bank's ESG relates primarily to its <b>clients' activities</b>. SASB lists no environmental issue for commercial banks; the lecture calls <b>credits and investments</b> the bank's indirect material issues. Credit risk is «indirectly all risks a counterparty faces»."
  },
  {
    "id": "fc11-9",
    "ch": 11,
    "deck": "begrep",
    "front": "Equator Principles vs UN Principles for Responsible Banking",
    "back": "<b>Equator Principles</b>: benchmark for environmental and social risk in <i>projects</i>; ten principles; 116 institutions in 37 countries (March 2021).<br><b>PRB</b> (UNEP FI, 2019): six principles for the whole bank (alignment, impact and target setting, clients, stakeholders, governance and culture, transparency); impact analysis, target setting, reporting."
  },
  {
    "id": "fc11-10",
    "ch": 11,
    "deck": "begrep",
    "front": "EBA Pillar 3 ESG disclosures: what do banks report?",
    "back": "<b>Risk</b>: transition (fossil fuel exposures, real estate by energy performance) and physical (chronic and acute, by sector and geography).<br><b>Mitigating actions</b> outside the taxonomy.<br><b>GAR</b> and <b>BTAR</b>: share of exposures financing taxonomy-aligned activities.<br><b>Qualitative</b>: governance, business model, risk management."
  },
  {
    "id": "fc11-11",
    "ch": 11,
    "deck": "intuisjon",
    "front": "Does value-based banking cost return?",
    "back": "Not in the GABV data (2006–15): values-based banks had an ROE of 8.3% vs 8.7% for global banks, but an ROE standard deviation of only 4.9% vs 7.7%. They lend more (76.8% vs 41.6% of assets in 2015) and fund with deposits. <i>Similar return, more stable.</i>"
  },
  {
    "id": "fc12-5",
    "ch": 12,
    "deck": "begrep",
    "front": "Technical provisions versus equity in an insurer's balance sheet",
    "back": "<b>Technical provisions</b> cover <b>expected</b> claims.<br><b>Equity</b> covers <b>unexpected</b> claims.<br>Profit and loss: premium income + investment income − claims − expenses."
  },
  {
    "id": "fc12-6",
    "ch": 12,
    "deck": "begrep",
    "front": "The five components of the catastrophe model (Schoenmaker & Schramade 2019)",
    "back": "1. <b>Hazard</b>: extent and intensity of the catastrophe<br>2. <b>Vulnerability</b>: relative damage to the assets<br>3. <b>Exposure</b>: building, contents and business interruption values<br>4. <b>Financial loss</b>: physical damage into monetary loss, before insurance<br>5. <b>Platform</b>: integrates the four"
  },
  {
    "id": "fc12-7",
    "ch": 12,
    "deck": "mekanisme",
    "front": "How is value at risk (VaR) built up on the lecture's loss distribution?",
    "back": "<b>VaR = expected loss (EL) + unexpected loss (UL)</b> at a chosen confidence level.<br>Losses beyond VaR occur with probability 100% minus the confidence level.<br>EL matches the technical provisions, UL the equity buffer."
  },
  {
    "id": "fc12-8",
    "ch": 12,
    "deck": "mekanisme",
    "front": "How is a catastrophe too big for one insurer shared?",
    "back": "1. Divided among <b>insurers and reinsurers</b><br>2. <b>Government programmes</b> when insurance and reinsurance do not suffice (US NFIP)<br>3. <b>Cat bonds</b>: corporate bonds that let the issuer <b>skip or defer scheduled payments</b> after a catastrophic loss"
  },
  {
    "id": "fc12-9",
    "ch": 12,
    "deck": "intuisjon",
    "front": "What does DNB (2017), De Nederlandsche Bank's Waterproof report, show for climate-related claims on homeowner's policies?",
    "back": "2016: 409 of 1,858 in claims (EUR millions).<br>2085: <b>+10% to +52%</b> at 1.5 °C, <b>+25% to +131%</b> at 3.5 °C.<br>Storm stays at 187; rain and hail drive the rise. Claims rise even in the 1.5 °C scenario."
  },
  {
    "id": "fc12-10",
    "ch": 12,
    "deck": "begrep",
    "front": "The four UN Principles for Sustainable Insurance (PSI)",
    "back": "1. Embed ESG issues in decision-making<br>2. Work with <b>clients and business partners</b> on awareness, risk and solutions<br>3. Work with <b>governments, regulators and other stakeholders</b> for action across society<br>4. <b>Disclose progress</b> regularly and publicly"
  },
  {
    "id": "fc12-11",
    "ch": 12,
    "deck": "intuisjon",
    "front": "Microinsurance: what, who and with what impact?",
    "back": "Financial protection of <b>low-income people and micro-enterprises</b> against health and property risks, to avoid the poverty trap.<br>Suppliers: commercial insurers, community-based organisations and cooperatives, microfinance institutions.<br>Impact: <b>social</b> gains (healthcare access, fewer catastrophic expenditures), but the firms are <b>hard to make profitable</b>."
  },
  {
    "id": "fc13-5",
    "ch": 13,
    "deck": "begrep",
    "front": "Coalition for sustainable finance",
    "back": "A group of like-minded organisations (investors, banks or companies) forming a non-profit platform to pursue sustainable business and finance practices.<br>Examples: <b>PRI</b>, FCLT Global, GIIN (asset management); <b>Equator Principles</b>, GABV (banking); WEF, <b>WBCSD</b> (corporates)."
  },
  {
    "id": "fc13-6",
    "ch": 13,
    "deck": "begrep",
    "front": "The six motives to join a coalition",
    "back": "1. <b>Collective advocacy</b>: lobby for policy, less policy uncertainty<br>2. <b>Reputation</b>: be seen as a leader<br>3. <b>Peer effect</b>: peers joined, avoid a competitive disadvantage<br>4. <b>Outside pressure</b>: consumers, investors, NGOs<br>5. <b>Risk avoidance</b>: stranded assets<br>6. <b>Collective engagement</b>: higher engagement success"
  },
  {
    "id": "fc13-7",
    "ch": 13,
    "deck": "mekanisme",
    "front": "Why does free riding threaten a coalition and what does Ostrom's design do about it?",
    "back": "Each member bears its own compliance cost, but the benefits are shared, so it pays to join and shirk.<br>Ostrom (1990): <b>clear boundaries</b>, <b>membership rules</b>, <b>collective choice</b>, <b>monitoring</b>, <b>sanctions and rewards</b>, <b>conflict resolution</b>.<br>Monitoring makes shirking visible; sanctions make it costly."
  },
  {
    "id": "fc13-8",
    "ch": 13,
    "deck": "intuisjon",
    "front": "Why do the largest coalitions have the least ambitious SF type?",
    "back": "Size and ambition are <b>inversely related</b> (Table 4.3). Coalitions covering 20 to 40% of their sector sit at SF 1.0/2.0; SF 3.0 coalitions (GIIN, GABV at 2.0/3.0) cover under 1%.<br>A broad coalition must accept members who still put profit first. <i>Trap:</i> biggest is not most ambitious."
  },
  {
    "id": "fc13-9",
    "ch": 13,
    "deck": "mekanisme",
    "front": "Dimson, Karakaş & Li: what makes engagements succeed?",
    "back": "<b>2015:</b> success is followed by positive abnormal returns (failure by zero); more likely with reputational concerns and capacity to change; <b>collaboration among activists raises success</b>.<br><b>2020:</b> two-tier strategy (lead plus supporting investors). Best with domestic leads, international supporters and an influential coalition."
  },
  {
    "id": "fc13-10",
    "ch": 13,
    "deck": "begrep",
    "front": "Backcasting",
    "back": "Planning from the end point back to today (Figure 12.2, after Loorbach 2010):<br>1. Describe the <b>vision and ambitions</b><br>2. Create <b>pathways with stepping stones</b><br>3. Formulate <b>concrete actions</b> now<br>Forecasting extrapolates trends; backcasting fixes the goal first (e.g. a 1.5°C pathway)."
  },
  {
    "id": "fc13-11",
    "ch": 13,
    "deck": "intuisjon",
    "front": "What can government do that coalitions cannot and where is it weak?",
    "back": "Strong leadership role: <b>taxation, regulation, carbon pricing</b>, monitoring and sanctioning, supranational coalitions (IPCC) and action via the UN, the OECD and the Paris Agreement.<br>Weak spots in Table 3.1: horizon of <b>up to four years</b>, shortfall of efforts, <b>free-rider behaviour</b>.<br>Gates: pull technology, policy and markets at the same time."
  }
];
/* </FLASHCARDS> */

window.EDU_DATA.activeLearning = {};
window.EDU_DATA.glossary = { economists: [], symbols: [] };
