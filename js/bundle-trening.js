/* ================ EKSAMENSTRENING — mange spørsmål i eksamensformat ================
   En stor bank med flervalgsspørsmål i samme form og vanskelighet som eksamen:
   fire alternativer og ett riktig. Poengregelen er fagets (standard 3 poeng for
   rett, −1 for feil og 0 for å stå over). Du velger ett eller flere temaer og
   antall spørsmål. Spørsmålene trekkes tilfeldig fra utvalget.

   Poengregelen er fagets: EDU_DATA.trening.poeng = { rett, feil, blank }. Uten
   minuspoeng (feil 0) er det ingen minustekster og ingen råd om å stå over;
   «Stå over» heter «Vis fasiten». Resultatet er antall riktige og prosent.

   «Regn selv først»: et fag med åpen eksamen kan gi spørsmålene et tallsvar
   (tall). Med valget på skriver du tallet du har regnet, før alternativene
   vises. Tallet sjekkes mot verdien med fagets toleranse og teller som første
   svar: riktig, et galt alternativ (når tallet treffer en felle) eller feil.
   Så kommer alternativene og fasiten som før. Spørsmål uten tall er uendret.

   Hvorfor dette ikke er kapitteloppgavene om igjen: de er et lite, fast sett per
   kapittel, ment rett etter lesingen. Her er banken stor, mange regnespørsmål
   finnes i flere varianter med nye tall, og du kan blande temaer slik eksamen
   gjør. Varianter av samme regnestykke er en familie (`fam`), og én runde tar
   bare én fra hver familie så lenge utvalget rekker.

   Fasiten kommer med en gang: først den korte, så en knapp for den fulle
   gjennomgangen og hvilken feil hvert galt alternativ er laget av. Velger du
   «Prøv igjen først», viser et galt svar bare fella for det alternativet, og
   du prøver på nytt. Poengene og loggen teller fortsatt bare første svar.

   Hjelpen åpnes i tre trinn, som i øvingsguiden til MC-testen: temaet, regelen
   og fremgangsmåten. Etter et svar kan du ta en ny variant av samme
   regnestykke med en gang.

   Data: EDU_DATA.trening = { poeng?: { rett, feil, blank }, sprak?: "no" | "en",
           regnSelv?: true, temaer: [{ id, navn, kort, vekt, kap, kjerne, intro }], sporsmal: [
           { id, tema, fam?, type, q, options[4], answer, traps[4], kort, full,
             hint?: [tema, regel], hjelp,
             tall?: { verdi, tol: { rel?, abs? }, enhet?, alt?: [4 verdier] } }] }
     poeng     standard { rett: 3, feil: −1, blank: 0 }
     sprak     fagets tallformat, bare for tolkningen og visningen av tall. UI er norsk.
     regnSelv  «Regn selv først» er på som standard
     tall      verdi i enheten ved feltet (12.5 med enhet «%»); avviket godtas når det er
               innenfor rel × |verdi| eller abs (standard rel 0,001); alt er verdien bak
               hvert alternativ, så et tall som treffer en felle, regnes som det valget
   Bygget av tools/bygg-trening.py. Fila er stor, så faget kan laste den først
   når modulen åpnes: manifest.lazy = { "/trening": ["fag/<fag>/trening.js"] }.

   Korte sjekker (fra 22. november 2026): sjekker = { tittel, tekst, liste: [{ id,
   navn, kort, tekst, ids }] } gir et kort øverst i oppsettet med én knapp per sjekk.
   En sjekk er et fast utvalg i fast rekkefølge, uten trekning. Hver id står for
   familien sin: ved start tas den varianten du har sett minst (samme regel som
   «Nye først»), så regnespørsmålene får nye tall neste gang. Runden husker sjekken
   (okt.sjekk) og «Ta sjekken på nytt» på resultatsiden starter den igjen.

   Lagring (state.exams):
     "tr:<id>"       { n, r, s, t, h }  forsøk, riktige, siste (1 rett, 0 feil, −1 stod over),
                     tid, og h = trinnene av hjelpen som var åpne sist (0–3)
     "trening:okt"   { ids, svar: { id: indeks | −1 | −2 }, hjelp: { id: trinn }, temaer, modus,
                       igjen, regn, forsok: { id: [gale valg] }, losst: { id: true }, gitt: { id: true },
                       tall: { id: { x, tekst } }, vistAlt: { id: true }, start, slutt }
                     svar er alltid første svar; −1 er stått over, −2 et tall som ikke traff
                     noe alternativ. forsok, losst og gitt gjelder bare «Prøv igjen». tall er
                     tallet du skrev med «Regn selv først», vistAlt spørsmål der du valgte å se
                     alternativene i stedet.
     "trening:valg"  { temaer, antall, modus, feil, regn? }  det du valgte sist
     "trm:<id>"      { m: 1 | 0, t }  merket «Øv mer på denne». Egen nøkkel, så et merket
                     spørsmål ikke teller som sett. Å fjerne merket skriver m: 0 i stedet
                     for å slette, ellers ville synken hentet det tilbake fra den andre enheten.
   Én nøkkel per spørsmål, så sky-synken slår sammen to enheter per spørsmål.

   Må kunne (26. november 2026). Har faget EDU_DATA.mustKunne, får siden to faner:
   «Må kunne» og spørsmålsbanken over. Må kunne er oppgavetypene Kurbatov har hintet
   til, sortert i tiers (1 = må kunnes perfekt). Hver type har tre hele
   eksamensoppgaver. De er eksamenssett med kind: "must" i EDU_DATA.sets og åpnes i
   Eksamenssett-motoren (S.views.sett.åpne) med en knapp tilbake hit. Fremdriften er
   derfor settenes egen ("<settId>-e<n>", "<settId>-run").
     EDU_DATA.mustKunne = { intro, tiers: [{ nr, navn, tekst }],
       typer: [{ id, tier, navn, hvorfor, signaler: [{ hvor, sitat }], sett: [settId × 3] }] }
     "trening:mk"    { fane: "mk" | "bank", tier }  valgt fane og tier
   ============================================================================ */
window.EDU = window.EDU || {};
(function (S) {
  const { el, frag, icon } = S.u;
  const sh = () => S.views.shared;
  const prosa = (html) => { const n = el(".prose", frag(html)); S.u.rullTabeller(n); return n; };

  const T = () => (window.EDU_DATA || {}).trening || null;
  const TEMAER = () => (T() || {}).temaer || [];
  const ALLE = () => (T() || {}).sporsmal || [];
  const temaFor = (id) => TEMAER().find((t) => t.id === id) || null;

  /* Poengregelen leses fra fagdataene hver gang, aldri på toppnivå: dataene
     lastes etter motoren (fallgruve 2). */
  const STD_POENG = { rett: 3, feil: -1, blank: 0 };
  const poengregel = () => Object.assign({}, STD_POENG, (T() || {}).poeng || {});
  const harMinus = () => poengregel().feil < 0;
  const BLANK = -1;
  /* Et tall fra «Regn selv først» som ikke traff noe alternativ. Teller som feil. */
  const FEILTALL = -2;
  const ANTALL = [10, 20, 30, 50];
  const MODI = [["nye", "Nye først"], ["feil", "Bare de jeg bommet på"], ["merket", "Bare merkede"], ["tilfeldig", "Helt tilfeldig"]];
  const FEILVALG = [["fasit", "Vis fasiten"], ["igjen", "Prøv igjen først"]];
  const SVARFORM = [["valg", "Velg blant fire"], ["regn", "Regn selv først"]];

  /* ---------- lasting ---------- */
  let lasting = null, lastefeil = null;
  function lazyListe() { return (((window.EDU_SUBJECT || {}).lazy) || {})["/trening"] || []; }
  function sikreData() {
    if (T() || lasting) return;
    const liste = lazyListe();
    if (!liste.length || !S.picker) return;
    lasting = S.picker.loadScripts(liste)
      .then(() => { lasting = null; S.app.refresh(); })
      .catch((e) => { lasting = null; lastefeil = e; S.app.refresh(); });
  }

  /* ---------- lagring ---------- */
  const exams = () => S.store.get().exams;
  /* Kjernespørsmål har egen svarlogg (kj:<id>, 11. desember 2026): det som gjøres i Flyt
     og rundene, påvirker ikke Kjernespørsmål. Svar gitt i Kjernespørsmål speiles derimot
     til tr:<id>, så Flyt tar dem med. */
  const LP = () => (side === "kjerne" ? "kj:" : "tr:");
  const logg = (id) => exams()[LP() + id] || null;
  function skrivLogg(id, patch) {
    S.store.setExam(LP() + id, patch);
    if (side === "kjerne") S.store.setExam("tr:" + id, patch);
  }
  /* Flyt har egen side (#/flyt, 10. desember 2026) og egen økt, så en vanlig runde ikke
     overskriver den. side settes av render() og renderFlyt(). */
  let side = "trening";
  const OKT = () => (side === "flyt" ? "trening:flytokt" : side === "kjerne" ? "trening:kjerneokt" : "trening:okt");
  /* Kjernespørsmål (#/kjernesporsmal, 11. desember 2026): samme motor som Flyt, men bare
     spørsmålene fagdataene har merket kjerne, og hvert spørsmål teller for seg: alle skal
     sitte. Egen økt, samme svarlogg som Flyt. */
  const kjerne = () => side === "kjerne";
  const fHash = () => (kjerne() ? "#/kjernesporsmal" : "#/flyt");
  const fNavn = () => (kjerne() ? S.modulnavn("/kjernesporsmal", "Kjernespørsmål") : S.modulnavn("/flyt", "Flyt"));
  const fEnhet = () => "oppgavetyper";
  const økt = () => exams()[OKT()] || null;
  const valg = () => Object.assign({ temaer: [], antall: 20, modus: "nye", feil: "fasit", regn: !!(T() || {}).regnSelv }, exams()["trening:valg"] || {});
  function settValg(patch) { S.store.setExam("trening:valg", patch); }
  function lagreØkt(o) {
    exams()[OKT()] = o;
    huskSjekk(o);
    S.store.emit();
  }
  /* Sjekk-runder huskes hver for seg (8. desember 2026), i "trening:sjekk:<id>" med et
     sammendrag (_sum: antall, besvart, rett) og tidspunkt (_t). Før dette fantes bare
     "trening:okt": en lenke i studieplanen startet sjekken på nytt og tok med seg en
     ferdig runde med 53 svar. Nå åpner lenken den lagrede runden, og studieplanen leser
     sammendraget. En ny, tom runde overskriver ikke en lagret runde med svar før det
     første svaret er gitt. */
  const sjekkNøkkel = (id) => "trening:sjekk:" + id;
  const harSvar = (o) => !!(o && o.svar && Object.keys(o.svar).length);
  function huskSjekk(o) {
    if (!o || !o.sjekk || !(o.ids || []).length) return;
    const før = exams()[sjekkNøkkel(o.sjekk)];
    if (!harSvar(o) && harSvar(før) && før.start !== o.start) return;
    const finn = (id) => ALLE().find((s) => s.id === id);
    const besvart = o.ids.filter((id) => o.svar[id] != null).length;
    const rett = o.ids.filter((id) => { const sp = finn(id); return sp && o.svar[id] === sp.answer; }).length;
    exams()[sjekkNøkkel(o.sjekk)] = Object.assign({}, o, { _sum: { antall: o.ids.length, besvart, rett }, _t: S.u.nowTs() });
  }
  /* Den lagrede runden for en sjekk, uten sammendraget, klar til å bli "trening:okt". */
  function lagretSjekk(id) {
    const l = exams()[sjekkNøkkel(id)];
    if (!harSvar(l)) return fraHelRunde(id);
    const o = Object.assign({}, l); delete o._sum; delete o._t;
    return o;
  }
  /* En kort runde («<id>-topp<N>») uten egne svar arver svarene fra den hele runden på de
     N første spørsmålene (10. desember 2026). Uten dette mistet Magnus 15 svar i F8 da
     studieplanen byttet lenke fra hel til kort runde midt på dagen. */
  function fraHelRunde(id) {
    const m = /^(.+)-topp(\d+)$/.exec(id || "");
    const hel = m && lagretSjekk(m[1]);
    if (!hel) return null;
    const ids = (hel.ids || []).slice(0, Number(m[2]));
    const svar = {};
    ids.forEach((x) => { if (hel.svar[x] != null) svar[x] = hel.svar[x]; });
    if (!Object.keys(svar).length) return null;
    return Object.assign({}, hel, { ids, svar, sjekk: id, pos: Math.min(hel.pos || 0, ids.length - 1) });
  }
  function åpneSjekk(s) {
    const nå = økt();
    if (nå && nå.sjekk === s.id && harSvar(nå)) { S.app.refresh(); return; }
    const l = lagretSjekk(s.id);
    if (l) { visFull = false; lagreØkt(l); S.app.refresh(); window.scrollTo({ top: 0 }); return; }
    startSjekk(s);
  }
  function forkastØkt() { delete exams()[OKT()]; S.store.emit(); }

  /* Et svar låses, som på eksamen. Det siste svaret kan likevel angres, for et
     bomtrykk på telefonen skal ikke telle; da settes også loggen tilbake. */
  /* Hjelpen i trinn: tema, regel og fremgangsmåten. Eldre økter lagret true,
     som var hele fremgangsmåten. */
  const hjelpeTrinn = (sp) => [...(sp.hint || []), sp.hjelp].filter(Boolean);
  function hjelpNivå(o, id) { const v = ((o && o.hjelp) || {})[id]; return v === true ? 3 : v || 0; }

  /* ekstra: felter som lagres i økten i samme slag, som tallet fra «Regn selv først». */
  function registrer(sp, i, ekstra) {
    const o = økt();
    if (!o || o.svar[sp.id] != null) return;
    sikreKort();
    const før = logg(sp.id);
    const svar = Object.assign({}, o.svar, { [sp.id]: i });
    const g = før || { n: 0, r: 0 };
    const s = i === BLANK ? -1 : i === sp.answer ? 1 : 0;
    const h = Math.min(hjelpNivå(o, sp.id), hjelpeTrinn(sp).length);
    const sikker = s === 1 && !h;
    /* Flyt: telleren, læringskøen og statistikken oppdateres i samme slag som svaret. */
    const flyt = o.flyt ? flytEtterSvar(o.flyt, sp, sikker, s === 1) : null;
    lagreØkt(Object.assign({}, o, ekstra || {}, flyt ? { flyt } : {},
      { svar, angre: { id: sp.id, logg: før ? Object.assign({}, før) : null, flyt: o.flyt || null,
        tr: side === "kjerne" && exams()["tr:" + sp.id] ? Object.assign({}, exams()["tr:" + sp.id]) : null } }));
    /* k: riktige på rad uten hjelp. f: når spørsmålet skal repeteres. g: gjettet. */
    /* Rekken og Flyt-tellerne (fn, fr) starter på null for svar fra før Flyt fantes. */
    const ny = nyttSvar(før);
    /* Rekken følger begrepet: sikkert riktig på en ny formulering bygger videre på
       det siste svaret om samme begrep. */
    const forrige = sp.begrep ? sisteSvar(sp) : null;
    /* «Ganske sikker» (q) bygger ikke rekke: neste helt sikre svar starter på én. */
    const rekkeFør = (x) => (x && x.q ? 0 : rekke(x) || 0);
    const k = sikker ? (forrige ? rekkeFør(forrige.g) : ny ? rekkeFør(før) : 0) + 1 : 0;
    const fn = (ny ? flytForsøk(før) : 0) + 1, fr = (ny ? flytRiktige(før) : 0) + (s === 1 ? 1 : 0);
    const nå = S.u.nowTs();
    const kj = side === "kjerne", kc = kortNå(kj) + 1;
    S.store.setExam(kortNøkkel(kj), { n: kc });
    const ny1 = { n: g.n + 1, r: g.r + (s === 1 ? 1 : 0), s, t: nå, h, k, f: nå + INTERVALL[Math.min(k, 3)], c: kc + kortEtter(k), g: 0, u: 0, q: 0, fn, fr };
    S.store.setExam(LP() + sp.id, ny1);
    if (side === "kjerne") {
      /* Speilet til Flyt: antall forsøk bygger på det Flyt-loggen hadde fra før. */
      const tr = exams()["tr:" + sp.id] || { n: 0, r: 0 }, trNy = nyttSvar(tr);
      S.store.setExam("tr:" + sp.id, Object.assign({}, ny1, { c: kortNå(false) + kortEtter(k), n: (tr.n || 0) + 1, r: (tr.r || 0) + (s === 1 ? 1 : 0),
        fn: (trNy ? flytForsøk(tr) : 0) + 1, fr: (trNy ? flytRiktige(tr) : 0) + (s === 1 ? 1 : 0) }));
    }
    if (o.flyt) svarTegn(s !== 1 ? "0" : h ? "u" : "2");
    /* Feil eller fasit vist: den fulle gjennomgangen åpnes med en gang. */
    visFull = s !== 1;
  }
  function angre(sp) {
    const o = økt();
    if (!o || !o.angre || o.angre.id !== sp.id) return;
    const svar = Object.assign({}, o.svar); delete svar[sp.id];
    const uten = (m) => { const k = Object.assign({}, m || {}); delete k[sp.id]; return k; };
    if (o.angre.logg) exams()[LP() + sp.id] = o.angre.logg; else delete exams()[LP() + sp.id];
    if (side === "kjerne") { if (o.angre.tr) exams()["tr:" + sp.id] = o.angre.tr; else delete exams()["tr:" + sp.id]; }
    visFull = false;
    if (o.flyt) svarTegn("", "angre");
    /* Et angret tall står i feltet igjen, så en skrivefeil kan rettes. */
    const tt = (o.tall || {})[sp.id];
    if (tt) utkast = { id: sp.id, tekst: tt.tekst, feil: "" };
    lagreØkt(Object.assign({}, o, { svar, angre: null, forsok: uten(o.forsok), losst: uten(o.losst), gitt: uten(o.gitt), tall: uten(o.tall), gjett: uten(o.gjett), usikker: uten(o.usikker), ganske: uten(o.ganske) },
      o.flyt && o.angre.flyt ? { flyt: o.angre.flyt } : {}));
  }

  /* «Jeg gjettet» etter et riktig svar: teller som ikke mestret, som riktig med
     hjelp. Sant/usant gir 50 % treff ved ren gjetning, så uten denne knappen
     ville et hull se ut som noe du kan. */
  function gjett(sp) {
    const o = økt();
    if (!o || o.svar[sp.id] !== sp.answer || vurdert(o, sp)) return;
    const før = logg(sp.id) || {};
    skrivLogg(sp.id, { k: 0, f: S.u.nowTs(), c: 0, g: 1, fr: Math.max(0, (før.fr != null ? før.fr : 1) - 1) });
    /* Svaret ble telt som sikkert riktig da det ble gitt. Det trekkes fra igjen. */
    let flyt = null;
    if (o.flyt) {
      const per = Object.assign({}, o.flyt.per); const p = per[sp.tema];
      if (p) per[sp.tema] = { n: p.n, r: Math.max(0, p.r - 1) };
      const perDel = Object.assign({}, o.flyt.perDel); const pd = perDel[delKey(sp)];
      if (pd) perDel[delKey(sp)] = { n: pd.n, r: Math.max(0, pd.r - 1) };
      flyt = flytBom(Object.assign({}, o.flyt, { g: (o.flyt.g || 0) + 1, r: Math.max(0, (o.flyt.r || 0) - 1), per, perDel }), sp, "gjettet");
    }
    if (o.flyt) svarTegn("g", true);
    lagreØkt(Object.assign({}, o, { gjett: Object.assign({}, o.gjett, { [sp.id]: true }) }, flyt ? { flyt } : {}));
  }
  const vurdert = (o, sp) => !!((o.gjett || {})[sp.id] || (o.usikker || {})[sp.id] || (o.ganske || {})[sp.id]);

  /* «Usikker» etter et riktig svar: riktig, men ikke mestret. Rekken starter på
     null, og begrepet kommer igjen senere i økta (etter 8–12 andre), ikke etter
     4–6 som ved gjetning. Ett sikkert riktig svar på begrepet tar det ut av køen. */
  function usikker(sp) {
    const o = økt();
    if (!o || o.svar[sp.id] !== sp.answer || vurdert(o, sp)) return;
    skrivLogg(sp.id, { k: 0, f: S.u.nowTs() + DAG, c: 0, u: 1 });
    let flyt = null;
    if (o.flyt) {
      const per = Object.assign({}, o.flyt.per); const p = per[sp.tema];
      if (p) per[sp.tema] = { n: p.n, r: Math.max(0, p.r - 1) };
      const perDel = Object.assign({}, o.flyt.perDel); const pd = perDel[delKey(sp)];
      if (pd) perDel[delKey(sp)] = { n: pd.n, r: Math.max(0, pd.r - 1) };
      const f = Object.assign({}, o.flyt, { u: (o.flyt.u || 0) + 1, r: Math.max(0, (o.flyt.r || 0) - 1), per, perDel });
      const key = nøkkel(sp), klar = (f.teller || 0) + tilfeldigMellom(KØ_USIKKER[0], KØ_USIKKER[1]);
      f.ko = (f.ko || []).filter((x) => x.key !== key).concat({ key, id: sp.id, klar, rett: 1, grunn: "usikker" });
      flyt = f;
    }
    if (o.flyt) svarTegn("u", true);
    lagreØkt(Object.assign({}, o, { usikker: Object.assign({}, o.usikker, { [sp.id]: true }) }, flyt ? { flyt } : {}));
  }
  /* «Ganske sikker» (bygg 289): riktig og mestret, men kortet kommer igjen etter
     KORT_GANSKE svar i stedet for 50, og rekken bygges ikke. */
  const KORT_GANSKE = 20;
  function ganske(sp) {
    const o = økt();
    if (!o || o.svar[sp.id] !== sp.answer || vurdert(o, sp)) return;
    const kj = side === "kjerne";
    S.store.setExam(LP() + sp.id, { k: 1, q: 1, c: kortNå(kj) + KORT_GANSKE });
    if (kj) S.store.setExam("tr:" + sp.id, { k: 1, q: 1, c: kortNå(false) + KORT_GANSKE });
    if (o.flyt) svarTegn("q", true);
    lagreØkt(Object.assign({}, o, { ganske: Object.assign({}, o.ganske, { [sp.id]: true }) }));
  }
  /* Flyt: 1 gjettet, 2 usikker, 3 ganske sikker, 4 helt sikker. Alle går videre. */
  function vurder(sp, nivå) {
    const o = økt();
    if (!o || !o.flyt || !kanVurdere(o, sp)) return;
    if (nivå === 1) gjett(sp); else if (nivå === 2) usikker(sp); else if (nivå === 3) ganske(sp);
    const ny = økt(); const a = aktivtSpørsmål(ny);
    neste(ny, a.liste, a.pos);
  }
  const kanVurdere = (o, sp) => o.svar[sp.id] === sp.answer && !hjelpNivå(o, sp.id) && !vurdert(o, sp);

  const poengFor = (sp, v) => { const P = poengregel(); return v == null ? 0 : v === BLANK ? P.blank : v === sp.answer ? P.rett : P.feil; };
  const fmt = (n) => (n > 0 ? "+" : n < 0 ? "−" : "") + Math.abs(n);

  /* ---------- «Regn selv først» ----------
     Spørsmålet har tall = { verdi, tol, enhet, alt }. Du skriver tallet før du
     ser alternativene. Det første svaret teller, tall eller valg. */
  const STD_REL = 0.001;
  const språk = () => (T() || {}).sprak || "no";
  const harTall = () => ALLE().some((s) => s.tall);
  /* Et regnefag: minst halvparten av spørsmålene i Flyt har tallsvar. Da svarer du
     med tall i Flyt også, og sidene forklares som regneoppgaver. FIE459 har noen få
     tallsvar i en bank av begrepsspørsmål og skal ikke regnes med. */
  const regnefag = () => { const a = ALLE().filter(iFlyt); return a.length > 0 && 2 * a.filter((s) => s.tall).length >= a.length; };
  const venterTall = (o, sp) => !!(o && o.regn && sp.tall && o.svar[sp.id] == null && !(o.vistAlt || {})[sp.id]);
  const tallFor = (o, sp) => ((o && o.tall) || {})[sp.id] || null;

  /* Tolker tallet slik en student skriver det. Mellomrom er tusenskille. Både
     punktum og komma kan være desimaltegn. −, – og «minus» er minustegn.
     Valutategn og enhet foran og bak hoppes over. Står det et regnestykke,
     gjelder tallet etter siste «=». Returnerer de mulige verdiene: to når «1,250»
     kan bety både 1,25 og 1250 (fagets språk avgjør hvilken som kommer først),
     ellers én. null når teksten ikke er et tall.
     Med enheten % er også brøken et svar: 0.125 er 12,5 %. Skriver du % når
     enheten er en annen, deles tallet på 100. */
  function tolkTall(rå, enhet, sprak) {
    let s = String(rå == null ? "" : rå).trim();
    if (s.includes("=")) s = s.slice(s.lastIndexOf("=") + 1);
    s = s.replace(/[\s\u00a0\u202f\u2009]/g, "").replace(/[\u2212\u2013\u2012]/g, "-").replace(/^minus/i, "-");
    if (/[()]/.test(s)) return null;
    let pst = false;
    if (/%$/.test(s)) { pst = true; s = s.slice(0, -1); }
    let neg = false;
    s = s.replace(/^\+/, "");
    if (s[0] === "-") { neg = true; s = s.slice(1); }
    s = s.replace(/^[^\d.,-]+/, "");
    if (s[0] === "-") { neg = !neg; s = s.slice(1); }
    s = s.replace(/[^\d]+$/, "");
    if (!/^[\d.,]+$/.test(s) || !/\d/.test(s)) return null;
    const punkt = (s.match(/\./g) || []).length, komma = (s.match(/,/g) || []).length;
    const grupper = (d) => d[0].length >= 1 && d[0].length <= 3 && d.slice(1).every((x) => x.length === 3);
    let kand;
    if (punkt && komma) {
      const des = s.lastIndexOf(".") > s.lastIndexOf(",") ? "." : ",";
      const tus = des === "." ? "," : ".";
      const k = s.lastIndexOf(des);
      const hel = s.slice(0, k), rest = s.slice(k + 1);
      if (hel.includes(des) || !grupper(hel.split(tus))) return null;
      kand = [Number(hel.split(tus).join("") + "." + rest)];
    } else if (punkt + komma > 1) {
      const deler = s.split(punkt ? "." : ",");
      if (!grupper(deler)) return null;
      kand = [Number(deler.join(""))];
    } else if (punkt + komma === 1) {
      const [a, b] = s.split(punkt ? "." : ",");
      const somDes = Number((a || "0") + "." + b);
      if (komma && b.length === 3 && a.length >= 1 && a.length <= 3 && Number(a) > 0) {
        const somTus = Number(a + b);
        kand = (sprak || språk()) === "en" ? [somTus, somDes] : [somDes, somTus];
      } else kand = [somDes];
    } else kand = [Number(s)];
    kand = kand.filter((x) => Number.isFinite(x)).map((x) => (neg ? -x : x));
    if (!kand.length) return null;
    if (enhet === "%") { if (!pst) kand = kand.concat(kand.map((x) => x * 100)); }
    else if (pst) kand = kand.map((x) => x / 100).concat(kand);
    return kand;
  }
  /* Innenfor toleransen: |x − v| ≤ maks(abs, rel × |v|). Uten tol gjelder 0,1 %. */
  function innenfor(x, t, v) {
    if (v == null) v = t.verdi;
    const tol = t.tol || {};
    const rel = tol.rel != null ? tol.rel : tol.abs != null ? 0 : STD_REL;
    const grense = Math.max(tol.abs || 0, rel * Math.abs(v));
    return Math.abs(x - v) <= grense * (1 + 1e-9) + 1e-12;
  }
  /* Hva tallet ditt er: riktig, et galt alternativ (når det treffer en felle)
     eller ingen av dem. */
  function vurderTall(sp, kand) {
    const t = sp.tall;
    const treff = kand.find((x) => innenfor(x, t));
    if (treff != null) return { i: sp.answer, x: treff };
    let best = null;
    (t.alt || []).forEach((v, j) => {
      if (j === sp.answer || typeof v !== "number") return;
      kand.forEach((x) => { if (innenfor(x, t, v) && (!best || Math.abs(x - v) < best.d)) best = { i: j, x, d: Math.abs(x - v) }; });
    });
    return best ? { i: best.i, x: best.x } : { i: FEILTALL, x: kand[0] };
  }
  function svarMedTall(sp, rå) {
    const kand = tolkTall(rå, sp.tall.enhet);
    if (!kand) return false;
    const { i, x } = vurderTall(sp, kand);
    const o = økt();
    registrer(sp, i, { tall: Object.assign({}, o && o.tall, { [sp.id]: { x, tekst: String(rå).trim() } }) });
    return true;
  }
  function visAlternativer(sp) {
    const o = økt();
    if (o) lagreØkt(Object.assign({}, o, { vistAlt: Object.assign({}, o.vistAlt, { [sp.id]: true }) }));
  }
  /* Et tall i fagets format, til fasiten og toleransen: «1 234.5678» (en) eller «1 234,5678». */
  function visTall(x) {
    let s = String(+Number(x).toPrecision(7));
    if (/e/.test(s)) return s;
    const neg = s[0] === "-";
    if (neg) s = s.slice(1);
    const [hel, des] = s.split(".");
    return (neg ? "−" : "") + hel.replace(/\B(?=(\d{3})+(?!\d))/g, "\u00a0") + (des ? (språk() === "en" ? "." : ",") + des : "");
  }
  /* Fasiten slik du ville skrevet den: tre desimaler, men minst tre gjeldende sifre. */
  function visFasit(x) {
    const a = Math.abs(+x);
    const d = !a || a >= 0.1 ? 3 : Math.min(8, 2 - Math.floor(Math.log10(a)));
    return visTall(+Number(x).toFixed(d));
  }
  /* Tallet med enheten bak, men ikke to ganger når du skrev den selv («12.5%»). */
  const medEnhet = (tekst, t) => !t.enhet || String(tekst).toLowerCase().includes(t.enhet.toLowerCase()) ? tekst
    : t.enhet === "%" ? tekst + (språk() === "en" ? "%" : "\u00a0%") : tekst + " " + t.enhet;
  function tolTekst(t) {
    const tol = t.tol || {};
    const rel = tol.rel != null ? tol.rel : tol.abs != null ? null : STD_REL;
    const deler = [];
    if (rel != null) deler.push(`${String(+(rel * 100).toPrecision(6)).replace(".", ",")} % av riktig verdi`);
    if (tol.abs != null) deler.push(`±${visTall(tol.abs)}${t.enhet === "%" ? " prosentpoeng" : t.enhet ? " " + t.enhet : ""}`);
    return `Godtatt avvik: ${deler.join(" eller ")}.`;
  }

  /* ---------- trekningen ---------- */
  /* Rekkefølgen på alternativene (bygg 296, Magnus 11. des. 2026): flervalg vises i ny
     rekkefølge hver gang spørsmålet kommer, så plassen ikke kan pugges. Sant/usant og
     ja/nei står fast. Svar, feller og fasit lagres fortsatt med den opprinnelige
     indeksen; bare visningen og tastene 1-4 går via rekkefølgen. Den regnes ut fra
     økta og antall tidligere forsøk, så den står stille mens spørsmålet er oppe og
     etter omlasting, uten at noe må lagres. Spørsmål der teksten viser til plassen
     («option A», «all of the above»), stokkes ikke. */
  const PLASS = /\b(all of the above|none of the above|both of the above|neither of the above|alle de over|ingen av de over|alternativ [a-d1-4]\b|option [a-d1-4]\b|of [a-d] and [a-d]\b|[a-d] og [a-d]\b)/i;
  const stokkbarMinne = new Map();
  function stokkbar(sp) {
    if (!sp.options || sp.options.length < 3) return false;
    if (!stokkbarMinne.has(sp.id)) {
      const tekst = [sp.kort, sp.full, JSON.stringify(sp.hjelp || "")].concat(sp.options, sp.traps || []).join(" ").replace(/<[^>]+>/g, " ");
      stokkbarMinne.set(sp.id, !PLASS.test(tekst));
    }
    return stokkbarMinne.get(sp.id);
  }
  function altRekke(o, sp) {
    const n = sp.options.length, rek = Array.from({ length: n }, (_, i) => i);
    if (!o || !stokkbar(sp)) return rek;
    const g = logg(sp.id);
    const før = Math.max(0, (g ? g.n || 0 : 0) - (o.svar && o.svar[sp.id] != null ? 1 : 0));
    const nøkkel = `${sp.id}|${o.start || 0}|${før}`;
    let h = 2166136261;
    for (let i = 0; i < nøkkel.length; i++) { h ^= nøkkel.charCodeAt(i); h = Math.imul(h, 16777619); }
    const tilf = () => { h += 0x6D2B79F5; let t = h; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    for (let i = n - 1; i > 0; i--) { const j = Math.floor(tilf() * (i + 1)); [rek[i], rek[j]] = [rek[j], rek[i]]; }
    return rek;
  }
  function stokk(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  /* Prioritet i «Nye først»: aldri sett, så bommet eller stått over sist, så
     resten. Lavest først. */
  /* Riktig med hjelp teller som ikke mestret ennå. */
  function prio(sp) { const g = logg(sp.id); return !g ? 0 : ikkeMestret(g) ? 1 : 2; }
  /* Bommet, stått over, riktig med hjelp eller gjettet. */
  const ikkeMestret = (g) => g.s !== 1 || !!g.h || !!g.g || !!g.u;
  /* Ett trinn til av hjelpen. Riktig svar etter hjelp teller som ikke mestret. */
  function merHjelp(sp) {
    const o = økt();
    const n = hjelpNivå(o, sp.id);
    if (!o || n >= hjelpeTrinn(sp).length) return;
    lagreØkt(Object.assign({}, o, { hjelp: Object.assign({}, o.hjelp, { [sp.id]: n + 1 }) }));
  }

  /* «Prøv igjen»: et galt første svar låser ikke spørsmålet. Du prøver til du
     treffer eller gir opp, men det er første svar som teller. */
  const prøverIgjen = (o, sp) => {
    const v = o.svar[sp.id];
    return !!o.igjen && v != null && v !== BLANK && v !== sp.answer && !(o.losst || {})[sp.id] && !(o.gitt || {})[sp.id];
  };
  const erÅpen = (o, sp) => o.svar[sp.id] != null && !prøverIgjen(o, sp);
  function velg(sp, i) {
    const o = økt();
    if (!o) return;
    if (o.svar[sp.id] == null) { registrer(sp, i); return; }
    if (!prøverIgjen(o, sp)) return;
    const prøvd = ((o.forsok || {})[sp.id] || []);
    if (i === o.svar[sp.id] || prøvd.includes(i)) return;
    if (i === sp.answer) lagreØkt(Object.assign({}, o, { losst: Object.assign({}, o.losst, { [sp.id]: true }) }));
    else lagreØkt(Object.assign({}, o, { forsok: Object.assign({}, o.forsok, { [sp.id]: prøvd.concat(i) }) }));
  }
  function giOpp(sp) {
    const o = økt();
    if (o) lagreØkt(Object.assign({}, o, { gitt: Object.assign({}, o.gitt, { [sp.id]: true }) }));
  }

  /* En ny variant av samme regnestykke, rett etter den du står på. Varianter du
     ikke har sett kommer først. */
  function nyVariant(o, sp) {
    if (!sp.fam) return null;
    const i = new Set(o.ids);
    const k = ALLE().filter((s) => s.fam === sp.fam && !i.has(s.id));
    return k.length ? stokk(k).sort((a, b) => prio(a) - prio(b))[0] : null;
  }
  function taVariant(o, pos, v) {
    const ids = o.ids.slice(); ids.splice(pos + 1, 0, v.id);
    visFull = false;
    lagreØkt(Object.assign({}, o, { ids, pos: pos + 1 }));
    S.app.refresh(); window.scrollTo({ top: 0 });
  }

  /* «Øv mer på denne»: spørsmål du vil finne tilbake til. */
  const erMerket = (id) => ((exams()["trm:" + id] || {}).m === 1);
  function merk(sp, på) {
    S.store.setExam("trm:" + sp.id, { m: på ? 1 : 0, t: S.u.nowTs() });
    S.u.toast(på ? "Merket. Du finner det under «Bare merkede»" : "Merket er fjernet");
  }
  const merkede = () => ALLE().filter((sp) => erMerket(sp.id));
  function merkKnapp(sp) {
    const på = erMerket(sp.id);
    return el("button.chip.tr-merk" + (på ? ".på" : ""), { type: "button", "aria-pressed": String(på),
      title: på ? "Fjern merket (M)" : "Merk spørsmålet så du finner tilbake til det (M)",
      onclick: () => { merk(sp, !på); S.app.refresh(); } }, på ? "★ Øv mer" : "☆ Øv mer");
  }

  function utvalg(temaIds, modus) {
    const valgte = new Set(temaIds);
    return ALLE().filter((sp) => valgte.has(sp.tema)
      && (modus !== "feil" || ((logg(sp.id) || {}).s != null && ikkeMestret(logg(sp.id))))
      && (modus !== "merket" || erMerket(sp.id)));
  }

  /* Fordeler antallet på temaene etter eksamensvekt. Hvert valgt tema får
     først ett spørsmål når antallet rekker; resten gis ett og ett til temaet som
     ligger lengst under sin andel av vekten, blant temaene som har flere igjen.
     Da blir to temaer med vekt 5 og 3 delt omtrent 5:3, og et tema med få
     spørsmål gir fra seg resten til de andre. */
  function fordel(temaIds, antall, modus) {
    const pool = {};
    temaIds.forEach((id) => { pool[id] = utvalg([id], modus).length; });
    const aktive = temaIds.filter((id) => pool[id] > 0);
    const ut = {}; aktive.forEach((id) => { ut[id] = 0; });
    let igjen = Math.min(antall, aktive.reduce((a, id) => a + pool[id], 0));
    if (igjen >= aktive.length) aktive.forEach((id) => { ut[id] = 1; igjen--; });
    const vekt = (id) => (temaFor(id) || {}).vekt || 1;
    while (igjen > 0) {
      const åpne = aktive.filter((id) => ut[id] < pool[id]);
      if (!åpne.length) break;
      const sumV = åpne.reduce((a, id) => a + vekt(id), 0);
      const mål = åpne.reduce((a, id) => a + ut[id], 0) + igjen;
      let best = åpne[0], under = -Infinity;
      åpne.forEach((id) => { const u = mål * vekt(id) / sumV - ut[id]; if (u > under) { under = u; best = id; } });
      ut[best]++; igjen--;
    }
    return ut;
  }

  /* Innen et tema: én fra hver familie før noen familie får to, og innen
     familien den med lavest prioritet. */
  function velgFraTema(id, n, modus) {
    const kandidater = utvalg([id], modus);
    const fam = new Map();
    stokk(kandidater).forEach((sp) => { const k = sp.fam || sp.id; if (!fam.has(k)) fam.set(k, []); fam.get(k).push(sp); });
    const grupper = [...fam.values()].map((g) => modus === "nye" ? g.sort((a, b) => prio(a) - prio(b)) : g);
    const valgt = [];
    for (let runde = 0; valgt.length < n; runde++) {
      const denne = grupper.filter((g) => g.length > runde).map((g) => g[runde]);
      if (!denne.length) break;
      const ordnet = modus === "nye" ? stokk(denne).sort((a, b) => prio(a) - prio(b)) : stokk(denne);
      for (const sp of ordnet) { if (valgt.length >= n) break; valgt.push(sp); }
    }
    return valgt;
  }

  /* ekstra.ordnet: de faste spørsmålene tas i rekkefølgen de står (sjekkene).
     ekstra.sjekk: sjekken runden kom fra, så resultatsiden kan starte den igjen. */
  function start(temaIds, antall, modus, faste, ekstra) {
    const ex = ekstra || {};
    let ids;
    if (faste) ids = ex.ordnet ? faste.slice() : stokk(faste);
    else {
      const f = fordel(temaIds, antall, modus);
      ids = stokk(Object.entries(f).flatMap(([id, n]) => velgFraTema(id, n, modus).map((sp) => sp.id)));
    }
    if (!ids.length) { S.u.toast("Ingen spørsmål i dette utvalget"); return; }
    utkast = { id: null, tekst: "", feil: "" };
    lagreØkt(Object.assign({ ids, svar: {}, temaer: temaIds, modus, igjen: valg().feil === "igjen", start: S.u.nowTs(), slutt: null, pos: 0 },
      harTall() ? { regn: !!valg().regn } : {}, ex.sjekk ? { sjekk: ex.sjekk } : {}));
    S.app.refresh(); window.scrollTo({ top: 0 });
  }

  /* ---------- korte sjekker ---------- */
  const SJEKKER = () => ((T() || {}).sjekker || {});
  /* Forelesningsoppgaver (14. desember 2026): samme form som sjekkene, eget kort øverst. */
  const FORELESNING = () => ((T() || {}).forelesning || {});
  /* «<id>-topp<N>» (10. desember 2026) er de N første spørsmålene i runden <id>, som egen
     runde med egen lagring. Studieplanen bruker det til å korte ned en dag uten at
     banken må bygges på nytt. Runden er stokket, så de N første er et tilfeldig utvalg. */
  const sjekkFor = (id) => {
    const liste = (FORELESNING().liste || []).concat(SJEKKER().liste || []);
    const hel = liste.find((s) => s.id === id);
    if (hel) return hel;
    const m = /^(.+)-topp(\d+)$/.exec(id || "");
    const basis = m && liste.find((s) => s.id === m[1]);
    return basis ? Object.assign({}, basis, { id, ids: basis.ids.slice(0, Number(m[2])), kort: `${Math.min(Number(m[2]), basis.ids.length)} spørsmål` }) : null;
  };
  const familien = (id) => { const sp = ALLE().find((s) => s.id === id); const f = sp ? (sp.fam || sp.id) : id; return ALLE().filter((s) => (s.fam || s.id) === f); };
  /* Varianten av familien du har sett minst: aldri sett, så bommet, så riktig. */
  function variant(id) {
    const fam = familien(id);
    if (!fam.length) return null;
    const best = Math.min(...fam.map(prio));
    return stokk(fam.filter((s) => prio(s) === best))[0];
  }
  function startSjekk(s) {
    const valgt = s.ids.map(variant).filter(Boolean);
    start([...new Set(valgt.map((sp) => sp.tema))], valgt.length, "sjekk", valgt.map((sp) => sp.id), { ordnet: true, sjekk: s.id });
  }
  /* ---------- Flyt (10. desember 2026) ----------
     Endeløs øving der appen velger neste spørsmål, som Anki tilpasset seks dager
     til eksamen og flervalg der du kan gjette:
       • Bommer du (eller trykker «Jeg gjettet»), kommer begrepet tilbake etter 4–6
         andre spørsmål og igjen etter rundt 20. Ute av køen etter to riktige på rad
         uten hjelp. Finnes et annet spørsmål om samme begrep, kommer det i stedet,
         så du ikke bare husker svaret.
       • Riktig uten hjelp skyver neste repetisjon ut: 50, 150 og 400 kort (se KORT).
       • Nye spørsmål trekkes fra temaet der du er svakest eller minst testet
         (Thompson-trekning fra Beta(riktige + 1, feil + 1)), vektet med
         eksamensvekten. Innen temaet holdes forholdet mellom del I, II og III.
       • Forfalte repetisjoner av det du kan, får høyst hvert tredje spørsmål.
     Bare eksamenslike spørsmål er med (stil 1–3 fra fagdataene). Et fag uten
     stil-felt bruker hele banken. Tilstanden per spørsmål er k og f i tr:<id>. */
  const DAG = 86400000;
  const INTERVALL = [0, DAG, 3 * DAG, 7 * DAG];
  const STIL_MÅL = [0, 10, 30, 10];          // del I, II og III på eksamen
  const KØ_FØRSTE = [4, 6], KØ_ANDRE = 20, KØ_USIKKER = [8, 12];
  const FLYT_MAKS = 40;                       // spørsmål som holdes i økta
  const FLYT = () => ((T() || {}).flyt || {});
  const harStil = () => ALLE().some((s) => s.stil != null);
  const nøkkel = (sp) => sp.begrep || sp.fam || sp.id;
  /* Kjernespørsmål (bygg 290): oppgavetypene som har minst ett merket kjernespørsmål.
     Alle formuleringene i eksamensstil av dem er med, så en repetisjon får ny ordlyd. */
  let kjerneCache = null;
  function kjerneTyper() {
    const alle = ALLE();
    if (!kjerneCache || kjerneCache.alle !== alle) kjerneCache = { alle, sett: new Set(alle.filter((sp) => sp.kjerne).map((sp) => sp.tema + "|" + nøkkel(sp))) };
    return kjerneCache.sett;
  }
  const iFlyt = (sp) => (kjerne() ? !!sp.kjerne || (sp.stil >= 1 && kjerneTyper().has(sp.tema + "|" + nøkkel(sp))) : harStil() ? sp.stil >= 1 : true);
  /* I Kjernespørsmål går det merkede spørsmålet foran de andre formuleringene. */
  const kjerneFørst = (liste) => { if (!kjerne()) return liste; const m = liste.filter((sp) => sp.kjerne); return m.length ? m : liste; };
  /* Flyt ser bare svar fra og med publiseringen av Flyt (bygg 270, 10.12.2026 16.24).
     Eldre svar ligger igjen for de vanlige rundene og feillistene, men Flyt
     regner dem som ikke sett: alt skal vises på nytt og måles fra null.
     Fagdataene kan overstyre med flyt.fra (ms). */
  const FLYT_FRA = 1796916269000;
  const flytFra = () => FLYT().fra || FLYT_FRA;
  const nyttSvar = (g) => !!g && (g.t || 0) >= flytFra();
  /* Loggen slik Flyt ser den: null for svar fra før Flyt fantes. */
  const flytLogg = (id) => { const g = logg(id); return nyttSvar(g) ? g : null; };
  /* Forsøk og riktige siden Flyt kom. Svar fra før feltene fn og fr fantes, teller som ett forsøk. */
  const flytForsøk = (g) => (g.fn != null ? g.fn : 1);
  const flytRiktige = (g) => (g.fr != null ? g.fr : g.s === 1 && !g.g ? 1 : 0);
  function rekke(g) { if (!g) return null; if (g.k != null) return g.k; return g.s === 1 && !g.h ? 1 : 0; }
  /* Repetisjonen går på antall kort, ikke dager (bygg 287): sikkert riktig én gang
     holder kortet unna i 50 svar, to ganger 150 og tre ganger 400. Telleren er
     trening:kort for Flyt og rundene, trening:kjernekort for Kjernespørsmål, og
     c i loggen er tellerstanden kortet forfaller ved. */
  const KORT = [0, 50, 150, 400];
  const kortNøkkel = (kj) => (kj ? "trening:kjernekort" : "trening:kort");
  const kortNå = (kj) => ((exams()[kortNøkkel(kj == null ? kjerne() : kj)] || {}).n || 0);
  const kortEtter = (k) => KORT[Math.min(k || 0, 3)];
  function forfall(g) { if (!g) return null; return g.c != null ? g.c : 0; }
  /* Første gang: svar fra før bygg 287 får c ut fra rekken. Det som var forfalt i
     tid, er forfalt nå. Resten kommer etter like mange kort som et nytt svar. */
  /* Svarrekka (bygg 291): de siste 200 svarene som tegn, eldst først, i
     trening:flytsvar og trening:kjernesvar. 2 helt sikker, q ganske sikker,
     u usikker eller med hjelp, g gjettet, 0 feil. Brukes av resultatsiden. */
  const svarNøkkel = (kj) => (kj ? "trening:kjernesvar" : "trening:flytsvar");
  function svarRekke() {
    const kj = kjerne(), ex = exams(), nk = svarNøkkel(kj);
    if (ex[nk]) return ex[nk].s || "";
    /* Første gang: bygges av loggen, ett tegn per spørsmål etter siste svar. */
    const pre = kj ? "kj:" : "tr:";
    const rader = Object.keys(ex).filter((k) => k.indexOf(pre) === 0 && ex[k] && typeof ex[k] === "object" && nyttSvar(ex[k])).map((k) => ex[k]);
    const s = rader.sort((a, b) => (a.t || 0) - (b.t || 0)).map((g) => (g.s !== 1 ? "0" : g.g ? "g" : g.u || g.h ? "u" : g.q ? "q" : "2")).join("").slice(-200);
    ex[nk] = { s };
    setTimeout(() => S.store.emit(), 0);
    return s;
  }
  function svarTegn(tegn, bytt) {
    const før = svarRekke();
    const s = bytt === "angre" ? før.slice(0, -1) : bytt ? før.slice(0, -1) + tegn : før + tegn;
    S.store.setExam(svarNøkkel(kjerne()), { s: s.slice(-200) });
  }
  function sikreKort() {
    const ex = exams(), kj = kjerne(), nk = kortNøkkel(kj);
    if (ex[nk]) return;
    const pre = kj ? "kj:" : "tr:", nå = S.u.nowTs();
    Object.keys(ex).forEach((key) => {
      const g = ex[key];
      if (key.indexOf(pre) !== 0 || !g || typeof g !== "object" || g.c != null) return;
      const tid = g.f != null ? g.f : (g.t || 0) + INTERVALL[Math.min(rekke(g) || 0, 3)];
      g.c = tid <= nå ? 0 : kortEtter(rekke(g));
    });
    ex[nk] = { n: 0 };
    setTimeout(() => S.store.emit(), 0);
  }
  /* ny, bommet (feil eller stått over sist), usikker (riktig med hjelp eller gjettet), mestret. */
  function tilstand(sp) {
    const g = flytLogg(sp.id);
    if (!g) return "ny";
    if (g.s !== 1) return "bommet";
    return rekke(g) >= 1 && !g.h && !g.g && !g.u ? "mestret" : "usikker";
  }
  /* Begrepet som enhet (10. desember, kveld). Banken har flere formuleringer av hvert
     begrep. Flyt regner begrepet som mestret når det siste svaret på en av
     formuleringene var sikkert riktig, holder de andre formuleringene unna så lenge,
     og tar en annen formulering når begrepet skal repeteres. Begrepet gjelder innen
     temaet. Uten begrep i fagdataene er hvert spørsmål sitt eget begrep. */
  const bkey = (sp) => sp.tema + "|" + nøkkel(sp);
  let begrepCache = null;
  function begrepIndeks() {
    const alle = ALLE();
    if (begrepCache && begrepCache.alle === alle && begrepCache.k === kjerne()) return begrepCache.map;
    const map = new Map();
    alle.forEach((sp) => { if (!iFlyt(sp)) return; const k = bkey(sp); if (!map.has(k)) map.set(k, []); map.get(k).push(sp); });
    begrepCache = { alle, map, k: kjerne() };
    return map;
  }
  const variantene = (sp) => begrepIndeks().get(bkey(sp)) || [sp];
  /* Siste besvarte formulering av begrepet siden Flyt kom: { sp, g } eller null. */
  function sisteSvar(sp) {
    let best = null, bg = null;
    variantene(sp).forEach((v) => { const g = flytLogg(v.id); if (g && (!bg || (g.t || 0) > (bg.t || 0))) { best = v; bg = g; } });
    return best ? { sp: best, g: bg } : null;
  }
  const begrepTilstand = (sp) => { const x = sisteSvar(sp); return x ? tilstand(x.sp) : "ny"; };
  /* En formulering av begrepet: helst en du ikke har sett, ellers den du så lengst siden. */
  function annenFormulering(sp, nylig, unngå) {
    const v = variantene(sp).filter((x) => !nylig.has(x.id) && x.id !== unngå);
    if (!v.length) return sp;
    const usett = v.filter((x) => !flytLogg(x.id));
    if (usett.length) return stokk(kjerneFørst(usett))[0];
    return v.slice().sort((a, b) => (flytLogg(a.id).t || 0) - (flytLogg(b.id).t || 0))[0];
  }
  /* Delemner (10. desember): ett hakk under temaet, fra fagdataene (flyt.deler og sp.del).
     Fokus er en liste «tema/del» når du øver på bestemte delemner. */
  const DELER = () => FLYT().deler || {};
  const delKey = (sp) => sp.tema + "/" + (sp.del || "");
  /* Et delemne er et knippe oppgavetyper. Med FLYT().delErType er det selve oppgavetypen
     (FIE400), og da heter det det i teksten. */
  const TYPEORD = { delemne: "oppgavetype", delemner: "oppgavetyper", delemnene: "oppgavetypene", "dette delemnet": "denne oppgavetypen" };
  const delOrd = (ord) => (FLYT().delErType ? TYPEORD[ord] : ord);
  const delNavn = (key) => { const [t, d] = key.split("/"); return ((DELER()[t] || []).find((x) => x.id === d) || {}).navn || ""; };
  const flytPool = (temaer, fokus) => {
    const v = new Set(temaer), fk = fokus && fokus.length ? new Set(fokus) : null;
    return ALLE().filter((sp) => v.has(sp.tema) && iFlyt(sp) && (!fk || fk.has(delKey(sp))));
  };
  const tilfeldigMellom = (a, b) => a + Math.floor(Math.random() * (b - a + 1));

  /* Beta-trekning via to gammatrekninger (Marsaglia og Tsang). */
  function normal() { let u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }
  function gamma(a) {
    if (a < 1) return gamma(a + 1) * Math.pow(Math.random(), 1 / a);
    const d = a - 1 / 3, c = 1 / Math.sqrt(9 * d);
    for (;;) {
      let x, v;
      do { x = normal(); v = 1 + c * x; } while (v <= 0);
      v = v * v * v;
      const u = Math.random();
      if (u < 1 - 0.0331 * x * x * x * x || Math.log(u) < 0.5 * x * x + d * (1 - v + Math.log(v))) return d * v;
    }
  }
  function beta(a, b) { const x = gamma(a); return x / (x + gamma(b)); }

  /* Siste svar per spørsmål i temaet: sikre riktige mot resten. */
  function temaTreff(pool, tema) { return treffDer(pool, (sp) => sp.tema === tema); }
  function treffDer(pool, hvor) {
    let r = 0, n = 0; const sett = new Set();
    pool.forEach((sp) => {
      if (!hvor(sp)) return;
      const k = bkey(sp); if (sett.has(k)) return; sett.add(k);
      const x = sisteSvar(sp); if (!x) return; n++; if (!ikkeMestret(x.g)) r++;
    });
    return { r, n };
  }

  /* Etter et svar i Flyt: teller, statistikk og læringskø. */
  function flytEtterSvar(f0, sp, sikker, riktig) {
    const f = Object.assign({}, f0, { teller: (f0.teller || 0) + 1, n: (f0.n || 0) + 1, r: (f0.r || 0) + (sikker ? 1 : 0) });
    const per = Object.assign({}, f.per); const p = per[sp.tema] || { n: 0, r: 0 };
    per[sp.tema] = { n: p.n + 1, r: p.r + (sikker ? 1 : 0) }; f.per = per;
    if (sp.del) { const pd = Object.assign({}, f.perDel); const x = pd[delKey(sp)] || { n: 0, r: 0 }; pd[delKey(sp)] = { n: x.n + 1, r: x.r + (sikker ? 1 : 0) }; f.perDel = pd; }
    if (!sikker) return flytBom(f, sp, riktig ? "hjelp" : "bommet");
    const key = nøkkel(sp);
    const e = (f.ko || []).find((x) => x.key === key);
    if (!e) return f;
    f.ko = e.rett + 1 >= 2 ? f.ko.filter((x) => x !== e)
      : f.ko.map((x) => (x === e ? Object.assign({}, x, { rett: x.rett + 1, klar: f.teller + KØ_ANDRE }) : x));
    return f;
  }
  /* Bom eller gjettet: begrepet inn i køen (eller tilbake til start i den). */
  function flytBom(f0, sp, grunn) {
    const f = Object.assign({}, f0);
    const key = nøkkel(sp), klar = (f.teller || 0) + tilfeldigMellom(KØ_FØRSTE[0], KØ_FØRSTE[1]);
    const ko = (f.ko || []).filter((x) => x.key !== key);
    ko.push({ key, id: sp.id, klar, rett: 0, grunn: grunn || "bommet" });
    f.ko = ko;
    return f;
  }

  /* Neste spørsmål. Returnerer { sp, hvorfor }. */
  const TILFELDIG_MARGIN = 15;
  function flytVelg(o) {
    const f = o.flyt;
    const pool = flytPool(o.temaer, o.fokus);
    if (!pool.length) return null;
    /* Runden rett etter podkasten: de faste oppgavene i rekkefølge, uten trekning. Har du
       svart på den som står i planen før, får du en annen med nye tall. */
    if (o.runde && (f.plan || []).length) {
      const fast = pool.find((sp) => sp.id === f.plan[0]);
      if (fast) return { sp: flytLogg(fast.id) ? annenFormulering(fast, new Set(f.hist || []), fast.id) : fast, hvorfor: "runde" };
    }
    const nå = S.u.nowTs();
    const hist = f.hist || [];
    const nylig = new Set(hist.slice(-25));
    const nyligeNøkler = new Set(hist.slice(-12).map((id) => { const sp = pool.find((s) => s.id === id); return sp ? nøkkel(sp) : id; }));
    const iKø = new Set((f.ko || []).map((e) => e.key));

    /* Annenhver oppgave er tilfeldig (bygg 299), så det ikke blir mange svake på rad.
       Den trekkes likt blant oppgavetyper som ikke kommer snart av seg selv: de du
       ikke har sett, og når alt er sett, de som sitter og har minst TILFELDIG_MARGIN
       kort igjen til repetisjon. Køen og det svake venter ett kort. Slik kommer det
       heller aldri to kjente på rad mens noe er usett (regelen fra bygg 288). */
    if (f.hvorfor && f.hvorfor !== "tilfeldig" && f.hvorfor !== "runde") {
      const usette = [], faste = [], tatt = new Set();
      /* Ikke noe du har sett blant de siste 25 kortene. */
      const settNylig = new Set(hist.slice(-25).map((id) => { const x = pool.find((q) => q.id === id); return x ? nøkkel(x) : id; }));
      pool.forEach((sp) => {
        const k = bkey(sp); if (tatt.has(k)) return; tatt.add(k);
        if (iKø.has(nøkkel(sp)) || nyligeNøkler.has(nøkkel(sp))) return;
        const st = begrepTilstand(sp);
        if (st === "ny") usette.push(sp);
        else if (st === "mestret" && !settNylig.has(nøkkel(sp))) { const x = sisteSvar(sp); if (x && forfall(x.g) > kortNå() + TILFELDIG_MARGIN) faste.push(x.sp); }
      });
      const fra = usette.length ? usette : faste;
      if (fra.length) {
        /* Vektet trekk (bygg 305): oppgavetyper fagdataene har merket `topp` teller 3,
           resten av kjernen 2 og alt annet 1, så det viktigste kommer oftest. Med
           FLYT().temavekt ganges det med temaets eksamensvekt (1 til 5), så et tema som
           nesten aldri kommer på eksamen, ikke tar like mange kort som de store. */
        const tv = (sp) => (FLYT().temavekt ? (temaFor(sp.tema) || {}).vekt || 1 : 1);
        const vekt = (sp) => { const vs = variantene(sp); return tv(sp) * (vs.some((x) => x.topp) ? 3 : vs.some((x) => x.kjerne) ? 2 : 1); };
        const vekter = fra.map(vekt);
        let lodd = Math.random() * vekter.reduce((s, x) => s + x, 0), vi = 0;
        while (vi < fra.length - 1 && (lodd -= vekter[vi]) >= 0) vi++;
        const v = fra[vi];
        if (!usette.length) return { sp: annenFormulering(v, nylig, v.id), hvorfor: "tilfeldig" };
        const alle = variantene(v).filter((x) => !flytLogg(x.id));
        const merket = kjerne() ? alle.filter((x) => x.kjerne) : [];
        return { sp: stokk(merket.length ? merket : alle.length ? kjerneFørst(alle) : [v])[0], hvorfor: "tilfeldig" };
      }
    }

    /* 1. Læringskøen: det du bommet på i denne økta, når avstanden er nådd. */
    const klar = (f.ko || []).filter((e) => e.klar <= (f.teller || 0)).sort((a, b) => a.klar - b.klar)[0];
    if (klar) {
      const samme = pool.filter((sp) => nøkkel(sp) === klar.key);
      const andre = samme.filter((sp) => sp.id !== klar.id && !nylig.has(sp.id));
      const rang = { ny: 0, bommet: 1, usikker: 1, mestret: 2 };
      const sp = andre.length ? stokk(andre).sort((a, b) => rang[tilstand(a)] - rang[tilstand(b)])[0] : samme.find((s) => s.id === klar.id) || samme[0];
      if (sp) return { sp, hvorfor: klar.grunn === "usikker" ? "igjenUsikker" : klar.grunn === "gjettet" ? "igjenGjettet" : klar.grunn === "hjelp" ? "igjenHjelp" : "igjen" };
    }

    const treff = {};
    const temaer = [...new Set(pool.map((sp) => sp.tema))];
    temaer.forEach((t) => { treff[t] = temaTreff(pool, t); });
    const andel = (t) => (treff[t].r + 1) / (treff[t].n + 2);

    /* 2. Forfalte repetisjoner av det du kunne, høyst hvert tredje spørsmål. */
    /* Per begrep: det siste svaret avgjør. Repetisjonen tar en annen formulering. */
    const forfalte = [], sett = new Set();
    pool.forEach((sp) => {
      const k = bkey(sp); if (sett.has(k)) return; sett.add(k);
      if (iKø.has(nøkkel(sp)) || nyligeNøkler.has(nøkkel(sp))) return;
      const x = sisteSvar(sp);
      if (x && tilstand(x.sp) === "mestret" && forfall(x.g) <= kortNå()) forfalte.push(x);
    });
    /* Kandidater til nytt stoff: begreper du ikke har sett, har bommet på eller er usikker på. */
    const nye = pool.filter((sp) => !nylig.has(sp.id) && !iKø.has(nøkkel(sp)) && begrepTilstand(sp) !== "mestret");
    if (forfalte.length && ((f.sidenRep || 0) >= 2 || !nye.length)) {
      const x = forfalte.sort((a, b) => andel(a.sp.tema) - andel(b.sp.tema) || forfall(a.g) - forfall(b.g))[0];
      return { sp: annenFormulering(x.sp, nylig, x.sp.id), hvorfor: "repetisjon" };
    }

    /* 3. Nytt eller usikkert: svakeste tema etter Thompson-trekning. */
    if (nye.length) {
      const har = new Set(nye.map((sp) => sp.tema));
      let kand = temaer.filter((t) => har.has(t));
      /* Aldri samme tema mer enn tre ganger på rad. */
      const siste = f.siste || [];
      if (siste.length >= 3 && siste.every((t) => t === siste[0]) && kand.length > 1) kand = kand.filter((t) => t !== siste[0]);
      let best = kand[0], top = -Infinity;
      kand.forEach((t) => {
        const v = ((temaFor(t) || {}).vekt || 1) * (1 - beta(treff[t].r + 1, treff[t].n - treff[t].r + 1));
        if (v > top) { top = v; best = t; }
      });
      let iTema = nye.filter((sp) => sp.tema === best);
      /* Innen temaet: svakeste delemne, også det etter Thompson-trekning. Et delemne
         du bommer i, blir trukket oftere til det sitter. */
      const deler = [...new Set(iTema.map(delKey))];
      if (deler.length > 1) {
        let bestDel = deler[0], topp = -Infinity;
        deler.forEach((k) => {
          const x = treffDer(pool, (sp) => delKey(sp) === k);
          const v = 1 - beta(x.r + 1, x.n - x.r + 1);
          if (v > topp) { topp = v; bestDel = k; }
        });
        iTema = iTema.filter((sp) => delKey(sp) === bestDel);
      }
      /* Del I, II og III i forholdet fra eksamen. */
      const brukt = f.stil || [0, 0, 0, 0];
      const sum = brukt.reduce((a, b) => a + b, 0) + 1;
      const stiler = [...new Set(iTema.map((sp) => sp.stil || 0))];
      if (stiler.length > 1) {
        const mangel = (st) => STIL_MÅL[st] / 50 - (brukt[st] || 0) / sum;
        const st = stiler.sort((a, b) => mangel(b) - mangel(a))[0];
        iTema = iTema.filter((sp) => (sp.stil || 0) === st);
      }
      /* Ikke samme begrep som nettopp, hvis det går. */
      const friske = iTema.filter((sp) => !nyligeNøkler.has(nøkkel(sp)));
      if (friske.length) iTema = friske;
      /* Like ofte et kjent hull som et ukjent spørsmål, når begge finnes. */
      const hull = iTema.filter((sp) => begrepTilstand(sp) !== "ny"), ukjent = iTema.filter((sp) => begrepTilstand(sp) === "ny");
      const fra = hull.length && ukjent.length ? (Math.random() < 0.5 ? hull : ukjent) : iTema;
      /* Likt per begrep, ikke per spørsmål, så et begrep med mange formuleringer ikke
         trekkes oftere. Ved et hull: helst en formulering du ikke har sett. */
      const nøkler = [...new Set(fra.map(bkey))];
      const valgt = nøkler[Math.floor(Math.random() * nøkler.length)];
      const iBegrep = fra.filter((sp) => bkey(sp) === valgt);
      const usett = iBegrep.filter((sp) => !flytLogg(sp.id));
      /* Kjernespørsmål: første gang er det alltid det merkede spørsmålet, også når
         stil- eller delemnefilteret over har silt det bort. */
      const merket = kjerne() && iBegrep.length && begrepTilstand(iBegrep[0]) === "ny" ? variantene(iBegrep[0]).filter((x) => x.kjerne && !flytLogg(x.id)) : [];
      const sp = stokk(merket.length ? merket : usett.length ? kjerneFørst(usett) : iBegrep)[0];
      const st = begrepTilstand(sp);
      return { sp, hvorfor: st === "ny" ? "ny" : st === "usikker" ? "laerer" : "hull" };
    }

    /* 4. Alt er mestret og ingenting forfalt: det som forfaller først. */
    const rest = pool.filter((sp) => !nylig.has(sp.id));
    let først = null, ff = Infinity;
    (rest.length ? rest : pool).forEach((sp) => { const x = sisteSvar(sp); const t = x ? forfall(x.g) || 0 : 0; if (t < ff) { ff = t; først = x || { sp }; } });
    return { sp: først.g ? annenFormulering(først.sp, nylig, først.sp.id) : først.sp, hvorfor: "ajour" };
  }

  /* Legger spørsmålet sist i økta. Et spørsmål som kommer igjen, mister det gamle
     svaret, og økta holdes på de siste FLYT_MAKS. */
  function flytLegg(o, valgt) {
    const { sp, hvorfor } = valgt;
    let ids = o.ids.filter((id) => id !== sp.id).concat(sp.id);
    const fjern = [sp.id];
    if (ids.length > FLYT_MAKS) { fjern.push(...ids.slice(0, ids.length - FLYT_MAKS)); ids = ids.slice(-FLYT_MAKS); }
    const uten = (m) => { const k = Object.assign({}, m || {}); fjern.forEach((id) => delete k[id]); return k; };
    const f = o.flyt;
    const stil = (f.stil || [0, 0, 0, 0]).slice(); stil[sp.stil || 0] = (stil[sp.stil || 0] || 0) + 1;
    const flyt = Object.assign({}, f, {
      hist: (f.hist || []).concat(sp.id).slice(-40),
      siste: (f.siste || []).concat(sp.tema).slice(-3),
      sidenRep: hvorfor === "repetisjon" ? 0 : (f.sidenRep || 0) + 1,
      stil, hvorfor, plan: hvorfor === "runde" ? f.plan.slice(1) : f.plan || null,
    });
    return Object.assign({}, o, { ids, pos: ids.length - 1, flyt, angre: null,
      svar: uten(o.svar), forsok: uten(o.forsok), losst: uten(o.losst), gitt: uten(o.gitt), tall: uten(o.tall), vistAlt: uten(o.vistAlt), hjelp: uten(o.hjelp), gjett: uten(o.gjett), usikker: uten(o.usikker), ganske: uten(o.ganske) });
  }

  const flytValg = () => Object.assign({ temaer: null }, exams()["trening:flyt"] || {});
  /* Standard: pakkene du har startet på. Ingen pakker i fagdataene: alle temaene. */
  function flytStandard() {
    if (kjerne()) return TEMAER().map((x) => x.id);
    const lagret = (flytValg().temaer || []).filter((id) => temaFor(id));
    if (lagret.length) return lagret;
    const startet = (FLYT().pakker || []).filter((p) => p.temaer.some((t) => ALLE().some((sp) => sp.tema === t && logg(sp.id))));
    const t = startet.flatMap((p) => p.temaer);
    return t.length ? t : TEMAER().map((x) => x.id);
  }
  /* opt: { lop, del } er løpet i temaoversikten utvalget kommer fra (js/bundle-temakart.js),
     så økta vet hva den heter og hvor «Tilbake» går. husk: false når en lenke valgte
     temaene, så lenken ikke bytter ut utvalget du selv har satt på Flyt-siden. */
  function startFlyt(temaer, fokus, opt) {
    opt = opt || {};
    temaer = (temaer || []).filter((id) => temaFor(id));
    fokus = fokus && fokus.length ? fokus : null;
    if (!temaer.length) { S.u.toast("Velg minst én pakke"); return; }
    if (!flytPool(temaer, fokus).length) { S.u.toast("Ingen eksamenslike spørsmål i dette utvalget"); return; }
    if (!fokus && !kjerne() && opt.husk !== false) S.store.setExam("trening:flyt", { temaer });
    if (!kjerne()) side = "flyt";
    if ((location.hash || "").indexOf(fHash()) !== 0) history.replaceState(null, "", location.pathname + location.search + fHash());
    utkast = { id: null, tekst: "", feil: "" };
    visFull = false;
    const plan = (opt.plan || []).filter((id) => flytPool(temaer, fokus).some((sp) => sp.id === id));
    const o = { ids: [], svar: {}, temaer, fokus, lop: opt.lop || null, del: opt.del || null, runde: plan.length || null, modus: "flyt", igjen: valg().feil === "igjen", regn: regnefag() && !!valg().regn, start: S.u.nowTs(), slutt: null, pos: 0,
      flyt: { teller: 0, n: 0, r: 0, g: 0, per: {}, ko: [], hist: [], siste: [], stil: [0, 0, 0, 0], sidenRep: 0, plan: plan.length ? plan : null } };
    o.flyt.m0 = flytTall(temaer, fokus).mestret;
    svarRekke();
    const v = flytVelg(o);
    lagreØkt(flytLegg(o, v));
    S.app.refresh(); window.scrollTo({ top: 0 });
  }
  /* Utvalgene fra temaoversikten: de store eksamensoppgavene, hele eller én del av dem. */
  const løpUtvalg = (id, del, runde) => (S.views.temakart && S.views.temakart.utvalg ? S.views.temakart.utvalg(id, del, runde) : null);
  const løpFor = (o) => (o && o.lop ? løpUtvalg(o.lop, o.del) : null);
  function startLøp(id, del) {
    const u = løpUtvalg(id, del), o = økt();
    if (!u) { S.u.toast("Fant ikke utvalget"); return; }
    if (o && o.flyt && !o.slutt) køForfaller(o);
    startFlyt(u.temaer, u.fokus, u);
  }
  const likeMengder = (a, b) => { const x = new Set(a || []), y = new Set(b || []); return x.size === y.size && [...x].every((k) => y.has(k)); };
  const sammeUtvalg = (o, v) => !!o.runde === !!(v.plan || []).length && likeMengder(o.temaer, v.temaer) && likeMengder(o.fokus, v.fokus);
  /* Det som står i køen når en økt er over, er ikke lært ennå. Det forfaller med en gang,
     så det kommer igjen tidlig i neste økt. Skrives rett i lagringen, uten å melde fra. */
  function køForfaller(o) {
    const nå = S.u.nowTs(), ex = exams();
    ((o.flyt || {}).ko || []).forEach((e) => { const g = ex[LP() + e.id]; if (g) ex[LP() + e.id] = Object.assign({}, g, { f: nå, c: Math.min(g.c != null ? g.c : 0, kortNå()) }); });
  }
  function flytVidere(o) {
    /* Runden rett etter podkasten er over når planen er tom. Resultatet viser hva som satt,
       og «Øv videre» går over i vanlig øving, der det du bommet på, kommer igjen. */
    if (o.runde && !((o.flyt || {}).plan || []).length) { lagreØkt(Object.assign({}, o, { slutt: S.u.nowTs(), runde: null, rundeFerdig: true })); S.app.refresh(); window.scrollTo({ top: 0 }); return; }
    const v = flytVelg(o);
    if (!v) { lagreØkt(Object.assign({}, o, { slutt: S.u.nowTs() })); S.app.refresh(); return; }
    visFull = false;
    lagreØkt(flytLegg(o, v));
    S.app.refresh(); window.scrollTo({ top: 0 });
  }

  /* Tallene øverst i Flyt og i dekningskartet. */
  function flytTall(temaer, fokus) {
    const nå = S.u.nowTs();
    /* Per begrep (antall er begreper, spørsmål er formuleringene til sammen). */
    const t = { ny: 0, bommet: 0, usikker: 0, mestret: 0, forfalt: 0, antall: 0, spørsmål: 0 };
    const sett = new Set();
    flytPool(temaer, fokus).forEach((sp) => {
      t.spørsmål++;
      const k = bkey(sp); if (sett.has(k)) return; sett.add(k);
      const x = sisteSvar(sp); const s = x ? tilstand(x.sp) : "ny"; t[s]++; t.antall++;
      if (s === "mestret" && forfall(x.g) <= kortNå()) t.forfalt++;
    });
    return t;
  }
  /* Anslått andel riktige på eksamen: treffprosenten over alle forsøk per tema
     (med en riktig og en feil som startpunkt, så et tema du ikke har sett teller
     som 50 %), vektet med eksamensvekten. Alle forsøk, ikke siste svar: siste svar
     er nesten alltid riktig etter læringskøen og ville gitt et for høyt anslag. */
  function anslag(temaer, fokus) {
    /* Bygg 292: nye svar teller mer enn gamle. For hver oppgavetype halveres vekten
       av alt som ligger bak, for hvert nye svar. Formuleringene tas i den rekkefølgen
       de sist ble besvart, så en gammel bom forsvinner når du senere svarer riktig
       på samme oppgavetype. Innen ett spørsmål er bare det siste svaret tidfestet. */
    const pool = flytPool(temaer, fokus);
    const typer = new Map();
    pool.forEach((sp) => { const g = flytLogg(sp.id); if (!g) return; const k = bkey(sp); if (!typer.has(k)) typer.set(k, { tema: sp.tema, svar: [] }); typer.get(k).svar.push(g); });
    const per = {};
    pool.forEach((sp) => { if (!per[sp.tema]) per[sp.tema] = { r: 0, n: 0 }; });
    typer.forEach((x) => {
      let n = 0, r = 0;
      const legg = (antall, andel) => { const d = Math.pow(0.5, antall), w = 2 * (1 - d); n = n * d + w; r = r * d + w * andel; };
      /* De tidligere forsøkene på et spørsmål har ingen tid. De legges eldst, foran
         alle siste svar, så de aldri skygger for et nyere riktig svar. */
      const siste = (g) => (g.s === 1 && !g.g ? 1 : 0);
      const ordnet = x.svar.sort((a, b) => (a.t || 0) - (b.t || 0));
      ordnet.forEach((g) => {
        const fn = Math.max(1, flytForsøk(g)), fr = Math.min(fn, flytRiktige(g));
        if (fn > 1) legg(fn - 1, Math.max(0, Math.min(1, (fr - siste(g)) / (fn - 1))));
      });
      ordnet.forEach((g) => legg(1, siste(g)));
      per[x.tema].n += n; per[x.tema].r += r;
    });
    let sum = 0, vekt = 0;
    Object.entries(per).forEach(([t, x]) => { const w = (temaFor(t) || {}).vekt || 1; sum += w * (x.r + 1) / (x.n + 2); vekt += w; });
    return vekt ? Math.round(100 * sum / vekt) : 0;
  }
  const FARGE = { mestret: "var(--green)", usikker: "var(--amber)", bommet: "var(--rose)", ny: "var(--hairline-strong)" };
  function stabel(t) {
    const b = el("div", { style: { display: "flex", height: "8px", borderRadius: "4px", overflow: "hidden", background: "var(--hairline)" } });
    ["mestret", "usikker", "bommet", "ny"].forEach((k) => { if (t[k]) b.appendChild(el("span", { title: `${t[k]} ${k}`, style: { width: (100 * t[k] / t.antall) + "%", background: FARGE[k] } })); });
    return b;
  }
  /* Treffprosent per delemne over alle forsøk siden Flyt kom (som anslaget). */
  function delTreff(temaer, fokus) {
    const per = {};
    flytPool(temaer, fokus).forEach((sp) => {
      if (!sp.del) return;
      const k = delKey(sp), x = per[k] || (per[k] = { key: k, tema: sp.tema, r: 0, n: 0, antall: 0 });
      x.antall++;
      const g = flytLogg(sp.id); if (g) { x.n += flytForsøk(g); x.r += flytRiktige(g); }
    });
    return Object.values(per);
  }
  /* Svakest først: andelen som sitter av det du har sett. Det du ikke har sett, teller som 50 %. */
  const svakhet = (t) => (t.mestret + 1) / (t.mestret + t.bommet + t.usikker + 2);
  const tallTekst = (t) => `${t.mestret} av ${t.antall} ${fEnhet()} sitter` + (t.usikker ? ` · ${t.usikker} usikre` : "") + (t.bommet ? ` · ${t.bommet} hull` : "") + (t.ny ? ` · ${t.ny} ikke sett` : "");
  /* Er noe prøvd minst to ganger? Før det er det ingen rangering å vise. */
  const prøvd2 = (temaer) => delTreff(temaer).some((x) => x.n >= 2);
  /* Øverst de svakeste delemnene med en knapp for å øve bare på dem. Så hvert tema,
     svakeste først, med delemnene når du åpner det. */
  function dekningskart(temaer, fokus, opt) {
    const boks = el("div");
    const fk = fokus && fokus.length ? fokus : null;
    const dt = delTreff(temaer, fk);
    const prøvd = dt.filter((x) => x.n >= 2).sort((a, b) => (a.r + 1) / (a.n + 2) - (b.r + 1) / (b.n + 2));
    const svake = prøvd.filter((x) => x.r / x.n < 0.8).slice(0, 6);
    const uprøvd = dt.filter((x) => !x.n).length;
    if (prøvd.length) {
      const liste = el("div", { style: { margin: "6px 0 14px", padding: "10px 12px", border: "1px solid var(--hairline)", borderRadius: "10px" } },
        el(".tiny", { style: { fontWeight: 620, marginBottom: "4px" } }, "Øv mest på"));
      svake.forEach((x) => {
        const tema = temaFor(x.tema);
        liste.appendChild(el(".row", { style: { gap: "8px", alignItems: "center", marginTop: "6px" } },
          el("div", { style: { flex: "1 1 auto" } },
            el(".tiny", { style: { fontWeight: 560 } }, delNavn(x.key) || x.key),
            el(".tiny.muted", `${tema ? tema.kort || tema.navn : x.tema} · ${x.r} av ${x.n} riktige`)),
          el("button.btn.sm", { type: "button", title: `Flyt med bare ${delOrd("dette delemnet")}`, onclick: () => startFlyt([x.tema], [x.key], opt) }, "Øv på dette →")));
      });
      if (!svake.length) liste.appendChild(el(".tiny.muted", `Ingen ${delOrd("delemner")} under 80 % blant dem du har prøvd minst to ganger.`));
      if (uprøvd) liste.appendChild(el(".tiny.muted", { style: { marginTop: "8px" } }, `${uprøvd} ${delOrd("delemner")} er ikke prøvd ennå. ${kjerne() ? "De kommer" : "Flyt tar dem"} etter hvert.`));
      boks.appendChild(liste);
    }
    const rader = temaer.map((id) => ({ id, i: fk && fk.filter((k) => k.indexOf(id + "/") === 0) }))
      .filter((r) => !r.i || r.i.length).map((r) => ({ id: r.id, i: r.i, t: flytTall([r.id], r.i) })).filter((r) => r.t.antall);
    rader.sort((a, b) => svakhet(a.t) - svakhet(b.t));
    rader.forEach(({ id, i, t }) => {
      const tema = temaFor(id);
      const deler = (DELER()[id] || []).filter((d) => !i || i.includes(id + "/" + d.id)).map((d) => ({ d, t: flytTall([id], [id + "/" + d.id]) })).filter((x) => x.t.antall);
      const topp = el("div", { style: { flex: "1 1 auto" } },
        el(".row", { style: { gap: "8px", alignItems: "baseline" } },
          el(".tiny", { style: { fontWeight: 560 } }, tema ? tema.navn : id), el(".spacer"), el(".tiny.muted", tallTekst(t))),
        el("div", { style: { marginTop: "4px" } }, stabel(t)));
      if (!deler.length) { boks.appendChild(el("div", { style: { marginTop: "10px" } }, topp)); return; }
      const det = el("details", { style: { marginTop: "10px" } }, el("summary", { style: { cursor: "pointer", listStyle: "none" } }, topp));
      deler.sort((a, b) => svakhet(a.t) - svakhet(b.t)).forEach(({ d, t: dt2 }) => {
        /* Én oppgavetype: en prikk og ett ord sier det samme som stolpen og «0 av 1». */
        if (dt2.antall === 1) {
          const st = dt2.mestret ? "mestret" : dt2.usikker ? "usikker" : dt2.bommet ? "bommet" : "ny";
          det.appendChild(el(".row", { style: { gap: "8px", alignItems: "center", margin: "6px 0 0 14px" } },
            el("span", { style: { flex: "none", width: "9px", height: "9px", borderRadius: "2px", background: FARGE[st] } }),
            el(".tiny", { style: { flex: "1 1 auto", minWidth: 0 } }, d.navn),
            el(".tiny.muted", { style: { flex: "none" } }, { mestret: "sitter", usikker: "usikker", bommet: "hull", ny: "ikke sett" }[st]),
            el("button.btn.ghost.sm", { type: "button", title: `Flyt med bare ${delOrd("dette delemnet")}`, onclick: () => startFlyt([id], [id + "/" + d.id], opt) }, "Øv →")));
          return;
        }
        det.appendChild(el(".row", { style: { gap: "8px", alignItems: "baseline", margin: "8px 0 0 14px" } },
          el(".tiny", d.navn), el(".spacer"), el(".tiny.muted", tallTekst(dt2)),
          el("button.btn.ghost.sm", { type: "button", title: `Flyt med bare ${delOrd("dette delemnet")}`, onclick: () => startFlyt([id], [id + "/" + d.id], opt) }, "Øv →")));
        det.appendChild(el("div", { style: { margin: "4px 0 0 14px" } }, stabel(dt2)));
      });
      boks.appendChild(det);
    });
    boks.appendChild(el(".row.wrap.tiny.muted", { style: { gap: "12px", marginTop: "10px" } },
      ...[["mestret", "Sitter"], ["usikker", "Usikre (usikker, gjettet eller med hjelp)"], ["bommet", "Hull (bommet)"], ["ny", "Ikke sett"]].map(([k, l]) =>
        el("span", el("span", { style: { display: "inline-block", width: "9px", height: "9px", borderRadius: "2px", background: FARGE[k], marginRight: "5px" } }), l))));
    return boks;
  }

  function flytKort() {
    if (!ALLE().some(iFlyt)) return null;
    const pakker = FLYT().pakker || [];
    const løp = !kjerne() && S.views.temakart && S.views.temakart.løpValg ? S.views.temakart.løpValg() : null;
    let temaer = flytStandard();
    const kort = el(".card.pad-lg", { style: { marginBottom: "18px" } });
    const innhold = el("div");
    function tegn() {
      const t = flytTall(temaer);
      const knapp = el("button.btn.primary.lg", { onclick: () => startFlyt(temaer) }, kjerne() ? "Start →" : "Start Flyt →");
      knapp.disabled = !t.antall;
      S.u.mount(innhold,
        /* Startknappen og status øverst, så du kommer i gang uten å bla (11. desember 2026). Valgene under, forklaringen til slutt. */
        el(".row.wrap.tr-start", { style: { gap: "18px", alignItems: "center", marginBottom: "16px" } },
          S.u.ring(t.antall ? 100 * t.mestret / t.antall : 0, 76, `${anslag(temaer)} %`, "anslag"),
          el("div", { style: { flex: "1 1 240px" } },
            el("div", { style: { fontWeight: 620 } }, `${t.mestret} av ${t.antall} ${fEnhet()} sitter`),
            el(".tiny.muted", `${t.usikker} usikre · ${t.bommet} hull å tette · ${t.forfalt} til repetisjon · ${t.ny} ikke sett`),
            el(".tiny.muted", { style: { marginTop: "4px" } }, "Anslaget er treffprosenten din i hvert tema, vektet med eksamensvekten. Nye svar teller mest. Temaer du ikke har prøvd, teller som 50 %.")),
          knapp),
        /* De store eksamensoppgavene starter med én gang. Pakkene under velger temaer. */
        løp ? el(".row.wrap.tr-pakker", { style: { gap: "8px", marginBottom: "12px", alignItems: "center" } }, el("span.tiny.muted", løp.navn + ":"),
          ...løp.liste.map((l) => el("button.chip", { type: "button", onclick: () => startLøp(l.id) }, l.navn)), el("button.chip", { type: "button", onclick: () => startLøp("alle") }, løp.alle.charAt(0).toUpperCase() + løp.alle.slice(1))) : null,
        pakker.length && !kjerne() ? el(".row.wrap.tr-pakker", { style: { gap: "8px", marginBottom: "12px", alignItems: "center" } }, løp ? el("span.tiny.muted", "Temaer:") : null, ...pakker.map((p) => {
          const på = p.temaer.every((x) => temaer.includes(x));
          return el("button.chip" + (på ? ".on" : ""), { type: "button", "aria-pressed": String(på),
            style: på ? { background: "var(--accent)", color: "#fff", borderColor: "var(--accent)" } : {},
            onclick: () => { temaer = på ? temaer.filter((x) => !p.temaer.includes(x)) : [...new Set(temaer.concat(p.temaer))]; S.store.setExam("trening:flyt", { temaer }); tegn(); } }, p.navn);
        })) : null,
        /* Svarformen gjelder begge sidene og huskes. Uten tallsvar i banken finnes den ikke. */
        regnefag() ? el(".row.wrap.tr-svarform", { style: { gap: "8px", marginBottom: "14px", alignItems: "center" } }, el("span.tiny.muted", "Svar ved å:"),
          ...[[true, "skrive tallet"], [false, "velge blant fire"]].map(([v, navn]) => { const på = !!valg().regn === v; return el("button.chip" + (på ? ".on" : ""), { type: "button", "aria-pressed": String(på),
            style: på ? { background: "var(--accent)", color: "#fff", borderColor: "var(--accent)" } : {},
            onclick: () => { settValg({ regn: v }); tegn(); } }, navn); })) : null,
        el("p.tiny.muted", { style: { margin: "0", maxWidth: "560px" } },
          /* En bank med tallsvar (regneoppgaver med nye tall) forklares for seg. */
          regnefag() ? "Tallene er nye hver gang, så det er metoden som må sitte. Det du bommer på, kommer tilbake etter noen få oppgaver, til du har det riktig to ganger på rad. Det du kan, hviler i 50 oppgaver, så 150." :
          kjerne() ? "De viktigste oppgavetypene fra hele kurset. Første gang får du kjernespørsmålet. Bommer du, eller skal noe repeteres, får du en annen formulering av samme oppgavetype, så du må kunne begrepet og ikke bare kjenne igjen spørsmålet. Det du svarer helt sikkert på, holdes unna i 50 spørsmål, så 150. Målet er at alle sitter før eksamen. Etter et riktig svar trykker du 1 gjettet, 2 usikker, 3 ganske sikker eller 4 helt sikker." :
          "Det du bommer på kommer tilbake etter noen få spørsmål, til du har det riktig to ganger på rad. Det du kan, holdes unna i 50 spørsmål etter første sikre svar, så 150 og 400. "
          + "Nye spørsmål trekkes fra temaene der du er svakest. Hver oppgavetype har flere formuleringer, og repetisjonen tar en du ikke har sett. Etter et riktig svar trykker du 1 gjettet, 2 usikker, 3 ganske sikker eller 4 helt sikker."),
        t.antall ? el("div", { style: { marginTop: "18px", paddingTop: "14px", borderTop: "1px solid var(--hairline)" } },
          el("h3", { style: { margin: "0 0 4px", fontSize: "16px" } }, "Hva mangler jeg?"),
          el(".tiny.muted", prøvd2(temaer) ? `Svakeste ${delOrd("delemner")} øverst. Trykk på et tema for å se ${delOrd("delemnene")}.` : `Trykk på et tema for å se ${delOrd("delemnene")}.`), dekningskart(temaer)) : null);
    }
    tegn();
    kort.appendChild(innhold);
    return kort;
  }

  /* Resultatsiden for Flyt. */
  /* Nøkkeltall på resultatsiden: treff siste 50 med trend, andel helt sikre,
     lengste rekke i økta, hvor mange flere som sitter og anslaget for eksamen. */
  function flytNøkkeltall(o, t) {
    const f = o.flyt, rekka = svarRekke();
    const rett = (c) => c !== "0" && c !== "g";
    const andel = (s, test) => (s.length ? Math.round(100 * s.split("").filter(test).length / s.length) : null);
    const siste = rekka.slice(-50), før = rekka.slice(-100, -50);
    const pSiste = andel(siste, rett), pFør = før.length >= 20 ? andel(før, rett) : null;
    const sikre = andel(siste, (c) => c === "2");
    const iØkta = rekka.slice(-Math.min(f.n || 0, rekka.length));
    let best = 0, nå = 0;
    iØkta.split("").forEach((c) => { nå = rett(c) ? nå + 1 : 0; if (nå > best) best = nå; });
    const flere = f.m0 != null ? t.mestret - f.m0 : null;
    const rute = (tall, tekst, under, farge) => el("div", { style: { padding: "12px 14px", border: "1px solid var(--hairline)", borderRadius: "12px", minWidth: 0 } },
      el("div", { style: { fontSize: "26px", fontWeight: 700, lineHeight: 1.1, color: farge || "inherit" } }, tall),
      el(".tiny", { style: { fontWeight: 560, marginTop: "4px" } }, tekst),
      under ? el(".tiny.muted", { style: { marginTop: "2px" } }, under) : null);
    const ruter = [];
    if (pSiste != null) {
      const d = pFør == null ? null : pSiste - pFør;
      ruter.push(rute(`${pSiste} %`, `riktige siste ${siste.length}`,
        d == null ? null : d > 0 ? `↑ ${d} poeng fra de ${før.length} før` : d < 0 ? `↓ ${-d} poeng fra de ${før.length} før` : `likt som de ${før.length} før`,
        pSiste >= 80 ? "var(--green)" : pSiste < 60 ? "var(--rose)" : null));
      ruter.push(rute(`${sikre} %`, `helt sikre siste ${siste.length}`, "trykket 4 uten hjelp"));
    }
    if (iØkta.length) ruter.push(rute(String(best), "riktige på rad", nå === best && nå > 0 ? "rekka er fortsatt i gang" : "lengste rekke i økta"));
    if (flere != null) ruter.push(rute((flere > 0 ? "+" : flere < 0 ? "−" : "") + Math.abs(flere), "oppgavetyper sitter", `${t.mestret} av ${t.antall} nå`, flere > 0 ? "var(--green)" : null));
    const alt = !(o.fokus || []).length && TEMAER().every((x) => o.temaer.includes(x.id));
    ruter.push(rute(`${anslag(o.temaer, o.fokus)} %`, alt ? "anslag for eksamen" : "anslag for det du øvde på", "nye svar teller mest"));
    const boks = el("div", { style: { marginTop: "18px" } },
      el("div", { style: { display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(140px, 1fr))", gap: "10px" } }, ...ruter));
    if (siste.length >= 5) {
      const FARGER = { 2: "var(--green)", q: "var(--green)", u: "var(--amber)", g: "var(--amber)", 0: "var(--rose)" };
      const NAVN = { 2: "helt sikker", q: "ganske sikker", u: "usikker", g: "gjettet", 0: "feil" };
      boks.appendChild(el(".tiny.muted", { style: { margin: "14px 0 6px" } }, `De siste ${siste.length} svarene, eldst til venstre`));
      boks.appendChild(el("div", { style: { display: "flex", gap: "3px", flexWrap: "wrap" } },
        ...siste.split("").map((c) => el("span", { title: NAVN[c], style: { width: "12px", height: "12px", borderRadius: "3px", background: FARGER[c], opacity: c === "q" ? 0.55 : 1 } }))));
    }
    return boks;
  }
  function flytResultat(o) {
    const f = o.flyt;
    /* Det som fortsatt var i køen, er ikke lært ennå: det forfaller med en gang, så
       det kommer igjen tidlig i neste økt. Gjøres én gang per avsluttet økt. */
    if ((f.ko || []).length && !f.koForfalt) {
      /* Skrives rett i lagringen og meldes etter tegningen, så visningen ikke tegnes
         på nytt midt i seg selv. */
      køForfaller(o);
      exams()[OKT()] = Object.assign({}, o, { flyt: Object.assign({}, f, { koForfalt: true }) });
      setTimeout(() => S.store.emit(), 0);
    }
    const wrap = el(".fade-in");
    const pct = f.n ? Math.round(100 * f.r / f.n) : 0;
    const løp = løpFor(o), app = document.documentElement.classList.contains("flyt-app");
    wrap.appendChild(sh().pageHead(fNavn() + (løp ? " · " + løp.navn : ""), o.rundeFerdig ? "Runden etter podkasten er ferdig" : "Økta er avsluttet", null));
    const kort = el(".card.pad-lg");
    const t = flytTall(o.temaer, o.fokus);
    /* Knappene står øverst, så Fortsett er synlig uten å bla (Magnus, 11. des. 2026). */
    kort.appendChild(el(".row.wrap", { style: { gap: "10px", marginBottom: "20px" } },
      el("button.btn.primary", { onclick: () => { lagreØkt(Object.assign({}, o, { slutt: null, runde: null, rundeFerdig: null })); flytVidere(økt()); } }, o.rundeFerdig ? "Øv videre" : kjerne() ? "Fortsett" : "Fortsett Flyt"),
      /* Kom du fra et av løpene, går veien tilbake dit. Flyt som egen app har bare denne siden. */
      løp && !app ? el("button.btn", { onclick: () => { forkastØkt(); S.router.navigate(løp.href); } }, "Tilbake til " + løp.hjem) : null,
      el("button.btn.ghost", { onclick: () => { forkastØkt(); S.app.refresh(); } }, løp && !app ? "Andre oppgaver i Flyt" : "Tilbake til oppsettet")));
    kort.appendChild(el(".row.wrap", { style: { gap: "22px", alignItems: "center" } },
      S.u.ring(pct, 120, `${f.r}`, `av ${f.n}`),
      el("div",
        el("div", { style: { fontSize: "20px", fontWeight: 680 } }, `${f.n} svar · ${f.r} sikre riktige` + (f.u ? ` · ${f.u} usikre` : "") + (f.g ? ` · ${f.g} gjettet` : "")),
        el("p.tiny.muted", { style: { margin: "6px 0 0", maxWidth: "440px" } },
          `Nå sitter ${t.mestret} av ${t.antall} ${fEnhet()}. ${t.usikker} usikre, ${t.bommet} hull igjen, ${t.ny} ikke sett. `
          + ((f.ko || []).length ? `${f.ko.length} spørsmål var fortsatt i køen. De kommer igjen tidlig i neste økt.` : "Køen av bommede er tom.")))));
    kort.appendChild(flytNøkkeltall(o, t));
    const medDel = Object.keys(f.perDel || {}).length;
    const per = Object.entries(medDel ? f.perDel : f.per || {}).filter(([, r]) => r.n);
    if (per.length) {
      kort.appendChild(el(".nav-section", { style: { paddingLeft: 0, marginTop: "18px" } }, medDel ? `Denne økta, svakeste ${delOrd("delemne")} først` : "Denne økta, svakeste tema først"));
      per.sort((a, b) => a[1].r / a[1].n - b[1].r / b[1].n).forEach(([id, r]) => {
        const tema = temaFor(medDel ? id.split("/")[0] : id);
        const navn = medDel ? `${delNavn(id) || id} · ${tema ? tema.kort || tema.navn : ""}` : tema ? tema.navn : id;
        kort.appendChild(el(".row", { style: { gap: "8px", alignItems: "baseline", marginTop: "8px" } },
          el(".tiny", { style: { fontWeight: 560 } }, navn), el(".spacer"), el(".tiny.muted", `${r.r} av ${r.n}`)));
        kort.appendChild(el("div", { style: { marginTop: "4px" } }, S.u.bar(100 * r.r / r.n, { thin: true, green: r.r === r.n })));
      });
    }
    wrap.appendChild(kort);
    wrap.appendChild(el(".card", { style: { marginTop: "18px" } }, el("h3", { style: { margin: "0 0 4px", fontSize: "16px" } }, "Hva mangler jeg?"), dekningskart(o.temaer, o.fokus, løp)));
    return wrap;
  }

  /* Siste svar i hver familie: riktige, besvarte og antall familier. */
  function sjekkStatus(s) {
    let rett = 0, gjort = 0;
    s.ids.forEach((id) => {
      const siste = familien(id).map((sp) => logg(sp.id)).filter(Boolean).sort((a, b) => (b.t || 0) - (a.t || 0))[0];
      if (siste) { gjort++; if (siste.s === 1) rett++; }
    });
    return { rett, gjort, antall: s.ids.length };
  }
  function sjekkKort(cfg = SJEKKER()) {
    if (!(cfg.liste || []).length) return null;
    const kort = el(".card", { style: { marginBottom: "18px" } });
    kort.appendChild(el("h3", { style: { margin: "0 0 4px", fontSize: "16px" } }, cfg.tittel || "Korte sjekker"));
    if (cfg.tekst) kort.appendChild(el("p.tiny.muted", { style: { margin: "0 0 10px" } }, cfg.tekst));
    cfg.liste.forEach((s) => {
      const st = sjekkStatus(s);
      const status = !st.gjort ? `${st.antall} spørsmål`
        : st.gjort === st.antall ? `Sist: ${st.rett} av ${st.antall} riktig` : `${st.gjort} av ${st.antall} besvart`;
      kort.appendChild(el(".row.wrap", { style: { gap: "10px", alignItems: "center", padding: "10px 0", borderTop: "1px solid var(--hairline)" } },
        el("div", { style: { flex: "1 1 220px", minWidth: 0 } },
          el("div", { style: { fontWeight: 620 } }, s.navn + (s.kort ? " · " + s.kort : "")),
          s.tekst ? el(".tiny.muted", s.tekst) : null),
        el(".tiny.muted", status),
        lagretSjekk(s.id) ? el("button.btn.primary.sm", { onclick: () => åpneSjekk(s) }, "Åpne") : null,
        el(lagretSjekk(s.id) ? "button.btn.sm" : "button.btn.primary.sm", { onclick: () => startSjekk(s) }, lagretSjekk(s.id) ? "Start på nytt" : "Start")));
    });
    return kort;
  }

  /* ---------- oppsett ---------- */
  function temaStatus(id) {
    const sp = ALLE().filter((s) => s.tema === id);
    let sett = 0, rett = 0;
    sp.forEach((s) => { const g = logg(s.id); if (g) { sett++; if (g.s === 1) rett++; } });
    return { antall: sp.length, sett, rett };
  }

  function oppsett() {
    const wrap = el(".fade-in");
    const v = valg();
    const gyldige = new Set(TEMAER().map((t) => t.id));
    let temaer = v.temaer.filter((id) => gyldige.has(id));
    if (!temaer.length) temaer = TEMAER().map((t) => t.id);
    let antall = v.antall, modus = v.modus, feilvalg = v.feil, regn = !!v.regn;
    const medTall = harTall();
    const P = poengregel();

    const totalt = ALLE().length;
    const sett = ALLE().filter((s) => logg(s.id)).length;
    wrap.appendChild(sh().pageHead("Eksamenstrening", `${totalt} spørsmål i eksamensformat`,
      "Velg temaer og antall. Spørsmålene trekkes tilfeldig. Du får fasiten med en gang: først kort, så en full gjennomgang hvis du vil. "
        + (harMinus() ? `${P.rett} poeng for rett, ${fmt(P.feil)} for feil og ${P.blank} for å stå over, som på eksamen.`
          : "Feil svar gir ikke minuspoeng, så resultatet er hvor mange du fikk riktig.")));

    const fr = faner("bank");
    if (fr) wrap.appendChild(fr);

    const o = økt();
    if (o && !o.slutt && o.ids.length) {
      const besvart = o.ids.filter((id) => o.svar[id] != null).length;
      wrap.appendChild(el(".card", { style: { marginBottom: "18px", background: "var(--accent-soft)", borderColor: "var(--accent-soft-2)" } },
        el(".row.wrap", { style: { gap: "12px", alignItems: "center" } },
          el("div", el("div", { style: { fontWeight: 620 } }, "Du har en påbegynt runde"),
            el(".tiny.muted", `${besvart} av ${o.ids.length} besvart`)),
          el(".spacer"),
          el("button.btn.ghost.sm", { onclick: () => { forkastØkt(); S.app.refresh(); } }, "Forkast"),
          el("button.btn.primary.sm", { onclick: () => { S.app.refresh(); } }, "Fortsett →"))));
    }

    const fo = sjekkKort(FORELESNING());
    if (fo) wrap.appendChild(fo);
    const sk = sjekkKort();
    if (sk) wrap.appendChild(sk);

    const kort = el(".card.pad-lg");
    /* regn lagres bare i fag som har tallsvar, så FIE432s valg ser ut som før. */
    const oppdater = () => { settValg(Object.assign({ temaer, antall, modus, feil: feilvalg }, medTall ? { regn } : {})); tegn(); };

    const temaBoks = el("div");
    const antallBoks = el("div");
    const modusBoks = el("div");
    const feilBoks = el("div");
    const svarBoks = el("div");
    const plan = el("div", { style: { marginTop: "18px" } });
    const startKnapp = el("button.btn.primary.lg", { onclick: () => start(temaer, antall, modus) }, "Start →");

    function tegn() {
      S.u.mount(temaBoks,
        el(".row.wrap", { style: { gap: "8px", alignItems: "baseline", marginBottom: "10px" } },
          el("h3", { style: { margin: 0 } }, "Temaer"),
          el(".spacer"),
          el("button.btn.ghost.sm", { onclick: () => { temaer = TEMAER().map((t) => t.id); oppdater(); } }, "Alle"),
          el("button.btn.ghost.sm", { onclick: () => { temaer = []; oppdater(); } }, "Ingen")),
        el(".tr-temaer", ...TEMAER().map((t) => {
          const på = temaer.includes(t.id);
          const st = temaStatus(t.id);
          const vekt = el(".kap-vekt", { title: `Eksamensvekt ${t.vekt} av 5` });
          for (let i = 1; i <= 5; i++) vekt.appendChild(el("i" + (i <= t.vekt ? ".på" : "")));
          /* Valgknappen og innføringsknappen er søsken, ikke nøstet: en knapp i en
             knapp er ugyldig HTML, og trykket ville valgt temaet i samme slag. */
          return el(".tr-tema-boks",
            el("button.tr-tema" + (på ? ".på" : ""), { type: "button", "aria-pressed": String(på),
              onclick: () => { temaer = på ? temaer.filter((x) => x !== t.id) : temaer.concat(t.id); oppdater(); } },
              el(".tr-tema-topp", el("span.tr-tema-navn", el("span.lang", t.navn), el("span.kort", t.kort || t.navn)), vekt),
              el(".tr-tema-bunn", st.sett ? `${st.sett} av ${st.antall} sett · ${Math.round(100 * st.rett / st.sett)} % riktig` : `${st.antall} spørsmål`)),
            t.intro ? el("button.tr-intro-knapp", { type: "button", title: "Hva temaet tester og formlene du må kunne",
              onclick: () => visIntro(t) }, el("span.lang", "Hurtiginnføring"), el("span.kort", "Innføring")) : null);
        })));

      const seg = el(".seg");
      ANTALL.forEach((n) => seg.appendChild(el("button" + (antall === n ? ".on" : ""), { onclick: () => { antall = n; oppdater(); } }, String(n))));
      S.u.mount(antallBoks, el(".nav-section", { style: { paddingLeft: 0 } }, "Antall spørsmål"), seg);

      const mseg = el(".seg", { style: { flexWrap: "wrap" } });
      MODI.forEach(([k, l]) => mseg.appendChild(el("button" + (modus === k ? ".on" : ""), { onclick: () => { modus = k; oppdater(); } }, l)));
      S.u.mount(modusBoks, el(".nav-section", { style: { paddingLeft: 0 } }, "Utvalg"), mseg,
        el("p.tiny.muted", { style: { margin: "8px 0 0" } },
          modus === "nye" ? "Spørsmål du ikke har sett kommer først, så de du bommet på. Fra hver familie av like regnestykker kommer bare ett om gangen."
            : modus === "feil" ? "Bare spørsmål du svarte feil på eller stod over sist du hadde dem."
              : modus === "merket" ? "Bare spørsmål du har merket med «Øv mer». Merk et spørsmål med stjernen øverst på kortet eller tasten M."
              : "Rent tilfeldig fra temaene, uansett hva du har svart før."));

      const fseg = el(".seg", { style: { flexWrap: "wrap" } });
      FEILVALG.forEach(([k, l]) => fseg.appendChild(el("button" + (feilvalg === k ? ".on" : ""), { onclick: () => { feilvalg = k; oppdater(); } }, l)));
      S.u.mount(feilBoks, el(".nav-section", { style: { paddingLeft: 0 } }, "Ved feil svar"), fseg,
        el("p.tiny.muted", { style: { margin: "8px 0 0" } },
          feilvalg === "igjen" ? "Du får vite hvorfor akkurat det alternativet frister, men ikke hva som er riktig. Så prøver du på nytt. "
            + (harMinus() ? "Poengene teller første svar." : "Resultatet teller første svar.")
            : "Fasiten og forklaringen kommer med en gang."));

      /* Bare i fag der spørsmålene har tallsvar. */
      if (medTall) {
        const sseg = el(".seg", { style: { flexWrap: "wrap" } });
        SVARFORM.forEach(([k, l]) => sseg.appendChild(el("button" + ((k === "regn") === regn ? ".on" : ""), { onclick: () => { regn = k === "regn"; oppdater(); } }, l)));
        const iUtvalg = ALLE().filter((s) => temaer.includes(s.tema));
        const nTall = iUtvalg.filter((s) => s.tall).length;
        S.u.mount(svarBoks, el(".nav-section", { style: { paddingLeft: 0 } }, "Svarform"), sseg,
          el("p.tiny.muted", { style: { margin: "8px 0 0", maxWidth: "380px" } },
            regn ? `Har spørsmålet ett tall som svar, skriver du først tallet du har regnet, som på en åpen eksamen. Tallet er svaret ditt. Så kommer alternativene og fasiten. ${nTall} av ${iUtvalg.length} spørsmål i utvalget har tallsvar.`
              : "Du ser de fire alternativene med en gang."));
      }

      const f = temaer.length ? fordel(temaer, antall, modus) : {};
      const sum = Object.values(f).reduce((a, b) => a + b, 0);
      const deler = Object.entries(f).filter(([, n]) => n > 0).map(([id, n]) => `${(temaFor(id) || {}).kort || id} ${n}`);
      S.u.mount(plan,
        el("p", { style: { margin: "0 0 14px", fontSize: "14.5px" } },
          !temaer.length ? "Velg minst ett tema."
            : !sum ? (modus === "feil" ? "Du har ikke bommet på noe i disse temaene ennå."
              : modus === "merket" ? "Du har ikke merket noe i disse temaene ennå." : "Ingen spørsmål i dette utvalget.")
              : el("span", el("b", `${sum} spørsmål`), sum < antall ? ` (alt som finnes i utvalget)` : "", deler.length > 1 ? `: ${deler.join(" · ")}` : "")),
        startKnapp);
      startKnapp.disabled = !sum;
    }
    tegn();
    kort.appendChild(temaBoks);
    kort.appendChild(el(".row.wrap", { style: { gap: "28px", marginTop: "8px" } }, antallBoks, modusBoks, feilBoks, medTall ? svarBoks : null));
    kort.appendChild(plan);
    wrap.appendChild(kort);

    const m = merkede();
    if (m.length) wrap.appendChild(merketKort(m));

    if (sett) wrap.appendChild(el("p.tiny.muted", { style: { marginTop: "14px" } },
      `Du har sett ${sett} av ${totalt} spørsmål. Fordelingen på temaene følger eksamensvekten, prikkene ved hvert tema.`));
    return wrap;
  }

  /* Spørsmålene du har merket, samlet: start en runde med alle, eller åpne og
     fjern dem ett og ett. */
  function merketKort(m) {
    const kort = el(".card", { style: { marginTop: "18px" } });
    kort.appendChild(el(".row.wrap", { style: { gap: "10px", alignItems: "center" } },
      el("div", el("h3", { style: { margin: 0, fontSize: "16px" } }, `★ Merket for øving (${m.length})`),
        el(".tiny.muted", "Spørsmålene du har merket med «Øv mer». Merket står til du fjerner det.")),
      el(".spacer"),
      el("button.btn.primary.sm", { onclick: () => start(TEMAER().map((t) => t.id), m.length, "merket", m.map((s) => s.id)) },
        `Øv på alle ${m.length}`)));
    const liste = el("details.tr-merket", { style: { marginTop: "10px" } });
    liste.appendChild(el("summary.tiny", "Vis listen"));
    m.forEach((s) => {
      const g = logg(s.id);
      const merke = !g ? "–" : g.s === 1 ? "✓" : g.s === -1 ? "○" : "✕";
      liste.appendChild(el(".row", { style: { gap: "8px", alignItems: "center", padding: "7px 0", borderTop: "1px solid var(--hairline)" } },
        el("span.tr-gj-merke", { title: "Sist: ✓ riktig, ✕ feil, ○ stod over, – ikke besvart" }, merke),
        el("span.tiny", { style: { flex: 1, minWidth: 0 } }, `${(temaFor(s.tema) || {}).kort || ""}: ${stripp(spørsmålet(s.q))}`),
        el("button.btn.ghost.sm", { onclick: () => start([s.tema], 1, "merket", [s.id]) }, "Åpne"),
        el("button.btn.ghost.sm", { title: "Fjern merket", onclick: () => { merk(s, false); S.app.refresh(); } }, "Fjern")));
    });
    kort.appendChild(liste);
    return kort;
  }

  /* ---------- én runde ---------- */
  let visFull = false;     // om den fulle gjennomgangen er åpen for spørsmålet du står på
  /* Flyt som egen app på telefonen (?app=flyt): kortet er kompakt, og skjermen låses mens
     spørsmålet og et riktig svar får plass. Etter feil svar, med full gjennomgang eller
     «Mer» åpen, kan du skrolle. «Mer» viser tallene, temaet og Forrige/Avslutt. */
  let visMer = false;

  const iApp = () => document.documentElement.classList.contains("flyt-app");
  function flytLås() {
    const h = document.documentElement;
    h.classList.remove("tr-laas");
    if (!iApp()) return;
    const kort = document.querySelector(".tr-kort.tr-flyt");
    if (!kort || kort.classList.contains("tr-feil") || kort.classList.contains("vis-mer")) return;
    if (kort.querySelector(".tr-full:not([hidden]), .tr-hjelp")) return;
    requestAnimationFrame(() => {
      if (h.scrollHeight <= window.innerHeight + 2) { window.scrollTo(0, 0); h.classList.add("tr-laas"); }
    });
  }
  window.addEventListener("hashchange", () => document.documentElement.classList.remove("tr-laas"));
  /* Det du har skrevet i tallfeltet, så det overlever at visningen tegnes på
     nytt (hjelp, merking, synk). Lagres ikke: det er ikke et svar ennå. */
  let utkast = { id: null, tekst: "", feil: "" };
  let fokusertFor = null;  // feltet får fokus én gang per spørsmål, ikke ved hver omtegning

  function aktivtSpørsmål(o) {
    const per = new Map(ALLE().map((s) => [s.id, s]));
    const liste = o.ids.map((id) => per.get(id)).filter(Boolean);
    let pos = Math.min(o.pos || 0, liste.length - 1);
    return { liste, pos, sp: liste[pos] };
  }

  function gåTil(o, pos) { visFull = false; lagreØkt(Object.assign({}, o, { pos })); S.app.refresh(); window.scrollTo({ top: 0 }); }
  function neste(o, liste, pos) {
    if (pos + 1 < liste.length) gåTil(o, pos + 1);
    else if (o.flyt) flytVidere(o);
    else { lagreØkt(Object.assign({}, o, { slutt: S.u.nowTs() })); S.app.refresh(); window.scrollTo({ top: 0 }); }
  }

  /* Feltet for «Regn selv først». Telefonens tallbord har ofte ikke minustegn,
     så ± skifter fortegn. */
  /* Skrev du tallet selv, var alternativene aldri en del av oppgaven. Da vises de ikke etterpå
     heller, så utregningen kommer rett under oppgaven (22. desember 2026). */
  const bareTall = (o, sp) => !!(o && sp.tall && tallFor(o, sp) && !((o.forsok || {})[sp.id] || []).length);

  function tallfelt(sp) {
    const t = sp.tall;
    if (utkast.id !== sp.id) utkast = { id: sp.id, tekst: "", feil: "" };
    const feilEl = el("p.tr-tall-feil", { role: "alert" }, utkast.feil || "");
    const inn = el("input.input.tr-tall-inn", { type: "text", inputmode: "decimal", autocomplete: "off", autocorrect: "off",
      autocapitalize: "off", spellcheck: "false", enterkeyhint: "done", "aria-label": "Tallet du har regnet", placeholder: "Ditt tall" });
    inn.value = utkast.tekst;
    inn.addEventListener("input", () => {
      utkast.tekst = inn.value;
      if (utkast.feil) { utkast.feil = ""; feilEl.textContent = ""; }
    });
    const sjekk = () => {
      if (!inn.value.trim()) { inn.focus(); return; }
      if (!svarMedTall(sp, inn.value)) {
        utkast.feil = `Fant ikke et tall. Skriv for eksempel ${språk() === "en" ? "1 234.5" : "1 234,5"}, 0,25 eller −12.`;
        feilEl.textContent = utkast.feil;
        return;
      }
      utkast = { id: null, tekst: "", feil: "" };
      S.app.refresh();
    };
    inn.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); sjekk(); } });
    const fortegn = el("button.btn.ghost.sm.tr-tall-fortegn", { type: "button", title: "Skift fortegn", "aria-label": "Skift fortegn",
      onclick: () => {
        const v = inn.value.trim();
        inn.value = /^[-−–]/.test(v) ? v.replace(/^[-−–]\s*/, "") : "−" + v;
        utkast.tekst = inn.value;
        inn.focus();
      } }, "±");
    if (fokusertFor !== sp.id) {
      fokusertFor = sp.id;
      /* Bare med mus: på telefonen ville tastaturet dekket spørsmålet du skal lese. */
      if (window.matchMedia && window.matchMedia("(pointer: fine)").matches)
        requestAnimationFrame(() => { if (inn.isConnected) inn.focus({ preventScroll: true }); });
    }
    return el(".tr-tall",
      el(".tr-tall-hode", "Regn selv først"),
      el(".tr-tall-rad", fortegn, inn, t.enhet ? el("span.tr-tall-enhet", t.enhet) : null,
        el("button.btn.primary.sm", { type: "button", onclick: sjekk }, "Sjekk")),
      el("p.tiny.muted", { style: { margin: "8px 0 0" } },
        `Punktum eller komma som desimaltegn, mellomrom som tusenskille. ${tolTekst(t)}`
        + (t.enhet === "%" ? " Brøken godtas også." : "")),
      feilEl);
  }

  function runde() {
    const o = økt();
    const { liste, pos, sp } = aktivtSpørsmål(o);
    if (!sp) { forkastØkt(); return oppsett(); }
    const wrap = el(".fade-in");
    const svar = o.svar[sp.id];
    const åpen = erÅpen(o, sp);
    const igjen = prøverIgjen(o, sp);
    const tallModus = venterTall(o, sp);
    const minus = harMinus();
    const P = poengregel();
    const prøvd = igjen ? [svar].concat((o.forsok || {})[sp.id] || []) : [];
    const poeng = liste.reduce((a, s) => a + poengFor(s, o.svar[s.id]), 0);
    const besvart = liste.filter((s) => o.svar[s.id] != null).length;
    const riktige = liste.filter((s) => o.svar[s.id] === s.answer).length;
    const tema = temaFor(sp.tema);

    const f = o.flyt;
    const tilstandKls = !f ? "" : svar == null && !igjen ? ".tr-ubesvart" : åpen && svar === sp.answer ? ".tr-rett" : ".tr-feil";
    const kortEl = el(".card.pad-lg.quiz-card.tr-kort" + (f ? ".tr-flyt" + tilstandKls + (visMer ? ".vis-mer" : "") : ""));
    if (f) {
      /* Flyt: tre tall i stedet for prikkrekka. */
      const t = flytTall(o.temaer, o.fokus);
      const hull = t.bommet, lærer = t.usikker, ko = (f.ko || []).length;
      const HVORFOR = { igjen: "Kommer igjen fordi du bommet", igjenUsikker: "Kommer igjen fordi du var usikker", igjenGjettet: "Kommer igjen fordi du gjettet", igjenHjelp: "Kommer igjen fordi du brukte hjelp",
        repetisjon: "Repetisjon av noe du kunne", hull: "Et hull fra før", laerer: "Noe du var usikker på", ny: "Nytt spørsmål", tilfeldig: "Tilfeldig oppgave", ajour: "Du er à jour. Repetisjon før tiden",
        runde: `Etter podkasten: ${(o.runde || 0) - (f.plan || []).length} av ${o.runde || 0}` };
      /* Bare i appen: én tynn linje med grunnen og «Mer». */
      kortEl.appendChild(el(".tr-apphode",
        el("span.tiny.muted", HVORFOR[f.hvorfor] || ""),
        el(".spacer"),
        /* Den flytende formelarkknappen er skjult i appen, så arket åpnes herfra. */
        window.EDU_DATA.formelark && S.formelark ? el("button.btn.ghost.sm", { type: "button", onclick: (e) => { e.stopPropagation(); S.formelark.åpne(); } }, "Formelark") : null,
        el("button.btn.ghost.sm", { type: "button", onclick: () => { visMer = !visMer; S.app.refresh(); } }, visMer ? "Mindre" : "Mer")));
      kortEl.appendChild(el(".row.wrap.tr-flyttall", { style: { gap: "14px", alignItems: "baseline", marginBottom: "10px", paddingBottom: "10px", borderBottom: "1px solid var(--hairline)" } },
        el("span.tiny", el("b", String(ko)), " i køen"),
        el("span.tiny", el("b", String(lærer)), " usikre"),
        el("span.tiny", el("b", String(hull)), " hull"),
        el("span.tiny", el("b", String(t.forfalt)), " til repetisjon"),
        el("span.tiny", el("b", String(t.ny)), " ikke sett"),
        el(".spacer"),
        el("span.tiny.muted", !ko && !hull && !lærer && !t.forfalt ? "Du er à jour. Resten er nytt stoff." : `${t.mestret} av ${t.antall} ${fEnhet()} sitter`)));
      if (svar == null && f.hvorfor) kortEl.appendChild(el(".tiny.muted.tr-hvorfor", { style: { marginBottom: "4px" } }, HVORFOR[f.hvorfor] || ""));
    } else {
      const prog = el(".q-progress");
      liste.forEach((s, i) => {
        const v = o.svar[s.id];
        const kls = v == null ? (i === pos ? ".cur" : "") : v === BLANK ? ".blank" : v === s.answer ? ".rett" : ".galt";
        prog.appendChild(el("span" + kls + (i === pos ? ".her" : ""), { title: `Spørsmål ${i + 1}`, onclick: () => gåTil(o, i) }));
      });
      kortEl.appendChild(prog);
    }
    kortEl.appendChild(el(".row.wrap.tr-meta", { style: { gap: "8px", alignItems: "center", marginBottom: "6px" } },
      el(".tiny.muted", f ? [løpFor(o) ? løpFor(o).navn : null, `Svar ${(f.teller || 0) + (svar == null ? 1 : 0)} i økta`].filter(Boolean).join(" · ") : `Spørsmål ${pos + 1} av ${liste.length}`),
      el(".spacer"),
      tema ? (tema.intro
        ? el("button.chip.slate.tr-temachip", { type: "button", title: "Hurtiginnføring i temaet", onclick: () => visIntro(tema, { iRunde: true }) }, tema.kort || tema.navn, el("span.tr-i", "i"))
        : el(".chip.slate", tema.kort || tema.navn)) : null,
      /* flyt.skjulType: navnet på oppgavetypen røper metoden, så den vises først etter svaret. */
      f && sp.del && delNavn(delKey(sp)) && !(FLYT().skjulType && svar == null) ? el(".chip", { title: "Delemne" }, delNavn(delKey(sp))) : null,
      merkKnapp(sp),
      f ? null /* Flyt og Kjernespørsmål viser ikke treff underveis. */
        : minus
          ? el(".chip" + (poeng > 0 ? ".green" : poeng < 0 ? ".rose" : ""), `${fmt(poeng)} poeng`)
          : el(".chip" + (riktige > 0 ? ".green" : ""), `${riktige} av ${besvart} riktige`)));

    kortEl.appendChild(el(".tr-stem", prosa(sp.q)));

    if (tallModus) kortEl.appendChild(tallfelt(sp));
    else if (!(åpen && bareTall(o, sp))) {
      const alt = el("div", { style: { marginTop: "6px" } });
      altRekke(o, sp).forEach((i, plass) => {
        const tekst = sp.options[i];
        let kls = "button.opt";
        if (åpen) kls += i === sp.answer ? ".correct" : i === svar ? ".wrong" : ".dim";
        else if (prøvd.includes(i)) kls += ".wrong";
        const låst = åpen || prøvd.includes(i);
        alt.appendChild(el(kls, { disabled: låst, onclick: () => { if (!låst) { velg(sp, i); S.app.refresh(); } } },
          el(".key", String(plass + 1)), el("span", frag(String(tekst)))));
      });
      kortEl.appendChild(alt);
    }

    /* «Prøv igjen»: fella for det siste gale valget, uten fasiten. Var første
       svar et tall, sier boksen hva tallet traff. */
    if (igjen) {
      const sist = prøvd[prøvd.length - 1];
      const tt = tallFor(o, sp);
      kortEl.appendChild(el(".tr-igjen",
        el(".tr-igjen-hode", prøvd.length === 1 ? (minus ? `Ikke riktig · ${fmt(P.feil)} poeng` : "Ikke riktig") : `Ikke riktig denne gangen heller · forsøk ${prøvd.length}`),
        tt && prøvd.length === 1
          ? el("p", { style: { margin: "0 0 4px", fontSize: "14.5px" } }, sist === FEILTALL
            ? `Tallet ditt, ${medEnhet(tt.tekst, sp.tall)}, stemmer ikke med noe av alternativene. Velg det du nå tror er riktig.`
            : `Tallet ditt, ${medEnhet(tt.tekst, sp.tall)}, er det samme som et galt alternativ, merket rødt:`)
          : null,
        sp.traps && sp.traps[sist] ? prosa(String(sp.traps[sist])) : null,
        el("p.tiny.muted", { style: { margin: "6px 0 0" } }, minus ? "Prøv et annet alternativ. Poengene teller første svar." : "Prøv et annet alternativ. Resultatet teller første svar.")));
    }

    /* Hjelpen i trinn, uten tallene, så du regner selv. Trinnene du har åpnet,
       står resten av runden. */
    const trinn = hjelpeTrinn(sp);
    const nivå = Math.min(hjelpNivå(o, sp.id), trinn.length);
    const navn = trinn.length === 3 ? ["1 · Temaet", "2 · Regelen", "3 · Slik løser du den"] : ["Slik løser du den"];
    if (nivå) {
      const boks = el(".tr-hjelp");
      trinn.slice(0, nivå).forEach((t, k) => {
        boks.appendChild(el(".tr-hjelp-hode" + (k ? ".neste" : ""), navn[k] || ""));
        boks.appendChild(prosa(t));
      });
      kortEl.appendChild(boks);
    }
    const hjelpKnapp = !åpen && nivå < trinn.length
      ? el("button.btn.ghost.sm", { title: "Ett trinn om gangen: temaet, regelen, fremgangsmåten. Spørsmålet regnes som ikke mestret ennå.",
        onclick: () => { merHjelp(sp); S.app.refresh(); } },
        !nivå ? "Hjelp" : trinn.length === 3 ? `Mer hjelp (${nivå + 1} av 3)` : "Hjelp")
      : null;

    if (igjen) {
      kortEl.appendChild(el(".row.wrap", { style: { marginTop: "6px", gap: "10px", alignItems: "center" } },
        hjelpKnapp,
        el("button.btn.ghost.sm", { onclick: () => { giOpp(sp); S.app.refresh(); } }, "Vis fasiten")));
    } else if (!åpen) {
      /* Uten minuspoeng er det ingen grunn til å stå over: knappen viser fasiten
         og teller som ikke besvart. */
      kortEl.appendChild(el(".row.wrap", { style: { marginTop: "6px", gap: "10px", alignItems: "center" } },
        el("button.btn.ghost.sm", { title: minus ? null : "Teller som ikke besvart", onclick: () => { registrer(sp, BLANK); S.app.refresh(); } }, minus ? "Stå over" : "Vis fasiten"),
        hjelpKnapp,
        tallModus ? el("button.btn.ghost.sm", { title: "Velg blant alternativene i stedet for å skrive tallet",
          onclick: () => { visAlternativer(sp); S.app.refresh(); } }, "Vis alternativene") : null,
        minus && !tallModus ? el("span.tiny.muted", "0 poeng, men ingen minus. Riktig valg når du ikke kan utelukke minst ett alternativ.") : null));
    } else {
      kortEl.appendChild(fasit(sp, svar));
    }

    const variant = åpen ? nyVariant(o, sp) : null;
    kortEl.appendChild(el(".row.wrap.tr-nav", { style: { marginTop: "20px", gap: "10px", alignItems: "center" } },
      pos > 0 ? el("button.btn.ghost.sm.tr-forrige", { onclick: () => gåTil(o, pos - 1) }, "← Forrige") : null,
      el(".spacer"),
      el("button.btn.ghost.sm", { onclick: () => { lagreØkt(Object.assign({}, o, { slutt: S.u.nowTs() })); S.app.refresh(); } }, "Avslutt"),
      åpen && variant ? el("button.btn.ghost.sm", { title: "Samme regnestykke med nye tall, rett etter dette (V)", onclick: () => taVariant(o, pos, variant) }, "Ny variant") : null,
      åpen && f && kanVurdere(o, sp) ? null
        : åpen ? el("button.btn.primary", { title: "W eller Enter", onclick: () => neste(o, liste, pos) }, pos + 1 < liste.length || f ? "Neste →" : "Se resultatet →") : null));
    /* Flyt etter et riktig svar: hvor sikker var du? Hver knapp går videre. */
    if (åpen && f && kanVurdere(o, sp)) {
      kortEl.appendChild(el(".tr-vurder", { style: { marginTop: "14px" } },
        el(".tiny.muted", { style: { marginBottom: "6px" } }, "Hvor sikker var du?"),
        el("div", { style: { display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(130px, 1fr))", gap: "8px" } },
        el("button.btn.sm", { title: "Traff på flaks. Begrepet kommer igjen etter 4–6 spørsmål (1)", onclick: () => vurder(sp, 1) }, el("span.tr-tast", "1"), " Gjettet"),
        el("button.btn.sm", { title: "Riktig, men ikke sikker. Begrepet kommer igjen senere i økta (2)", onclick: () => vurder(sp, 2) }, el("span.tr-tast", "2"), " Usikker"),
        el("button.btn.sm", { title: "Tror jeg kan det. Kommer igjen etter 20 spørsmål (3)", onclick: () => vurder(sp, 3) }, el("span.tr-tast", "3"), " Ganske sikker"),
        el("button.btn.primary.sm", { title: "Kan det. Kommer igjen etter 50 spørsmål (4, W eller Enter)", onclick: () => vurder(sp, 4) }, el("span.tr-tast", "4"), " Helt sikker →"))));
    }
    wrap.appendChild(kortEl);
    if (f) setTimeout(flytLås, 0);
    const s = minus ? "S står over" : "S viser fasiten";
    /* Flyt og Kjernespørsmål viser ikke tastehjelpen (Magnus, 11. des. 2026). */
    if (!f) wrap.appendChild(el("p.tiny.muted.tr-taster", tallModus
      ? `Tastatur: skriv tallet og trykk Enter. Utenfor feltet gir H et trinn hjelp, ${s} og M merker for øving.`
      : f ? `Tastatur: 1–4 svarer. Etter riktig svar: 1 gjettet, 2 usikker, 3 ganske sikker, 4 helt sikker (går videre). H gir et trinn hjelp, ${s}, M merker for øving, F åpner gjennomgangen, W eller Enter går videre.`
        : `Tastatur: 1–4 svarer, H gir et trinn hjelp, ${s}, G etter riktig svar betyr at du gjettet, M merker for øving, F åpner gjennomgangen, V gir en ny variant, W eller Enter går videre.`));
    return wrap;
  }

  function fasit(sp, svar) {
    const P = poengregel();
    const minus = harMinus();
    const boks = el(".tr-fasit");
    const blank = svar === BLANK;
    const rett = svar === sp.answer;
    const o = økt();
    const forsøk = 1 + (((o && o.forsok) || {})[sp.id] || []).length;
    const løst = !!((o && o.losst) || {})[sp.id];
    const tekst = minus
      ? (blank ? `Stod over · ${P.blank} poeng` : rett ? `Riktig · +${P.rett} poeng`
        : løst ? `Feil første gang · −${Math.abs(P.feil)} poeng · riktig på forsøk ${forsøk + 1}`
          : `Feil · −${Math.abs(P.feil)} poeng`)
      : (blank ? "Uten svar" : rett ? "Riktig" : løst ? `Feil første gang · riktig på forsøk ${forsøk + 1}` : "Feil");
    boks.appendChild(el(".row", { style: { alignItems: "center", gap: "10px" } },
      el(".tr-resultat" + (blank ? ".blank" : rett ? ".rett" : ".galt"), tekst),
      el(".spacer"),
      rett && o && !hjelpNivå(o, sp.id)
        ? ((o.gjett || {})[sp.id]
          ? el("span.chip.amber", { title: "Teller som ikke mestret, og kommer igjen" }, "Gjettet")
          : (o.usikker || {})[sp.id]
            ? el("span.chip.amber", { title: "Teller som ikke mestret, og kommer igjen senere i økta" }, "Usikker")
            : o.flyt ? null
              : el("button.btn.ghost.sm", { title: "Traff du på flaks? Da teller det som ikke mestret, og spørsmålet kommer igjen (G).", onclick: () => { gjett(sp); S.app.refresh(); } }, "Jeg gjettet"))
        : null,
      o && o.angre && o.angre.id === sp.id
        ? el("button.btn.ghost.sm", { title: "For bomtrykk. Har du lest fasiten, måler et nytt forsøk ingenting.", onclick: () => { angre(sp); S.app.refresh(); } }, "Angre svaret")
        : null));
    /* Tallet du skrev med «Regn selv først», mot den eksakte verdien. */
    const tt = tallFor(o, sp), bare = bareTall(o, sp);
    if (tt && sp.tall) {
      const din = medEnhet(tt.tekst, sp.tall), fasitTall = medEnhet(visFasit(sp.tall.verdi), sp.tall);
      boks.appendChild(el("p.tr-tallsvar" + (rett ? ".rett" : ""),
        rett ? `Tallet ditt, ${din}, er innenfor det godtatte avviket. Fasit: ${fasitTall}.`
          : bare ? `Tallet ditt, ${din}, er ikke riktig. Riktig verdi: ${fasitTall}.`
          : svar === FEILTALL ? `Tallet ditt, ${din}, stemmer ikke med noe av alternativene. Riktig verdi: ${fasitTall}.`
            : `Tallet ditt, ${din}, er det samme som et galt alternativ, merket rødt. Riktig verdi: ${fasitTall}.`));
    }
    /* Traff tallet en kjent feil, står forklaringen på den først. */
    const dinFelle = bare && !rett && svar !== FEILTALL && (sp.traps || [])[svar];
    if (dinFelle) boks.appendChild(el(".tr-dinfelle", el("b", "Dette gikk galt: "), frag(String(dinFelle))));
    boks.appendChild(el(".explain", prosa(sp.kort)));

    const full = el(".tr-full", { hidden: !visFull });
    full.appendChild(prosa(sp.full));
    const feller = (sp.traps || []).map((t, i) => t ? { i, t } : null).filter(Boolean);
    if (feller.length) {
      full.appendChild(el(".tr-fellehode", bare ? "Vanlige feil og svaret de gir" : "Hva de gale alternativene er laget av"));
      const ul = el("ul.tr-feller");
      const dine = new Set([svar].concat(((o && o.forsok) || {})[sp.id] || []));
      /* Numrene følger rekkefølgen alternativene sto i på skjermen. */
      const rek = altRekke(o, sp), plass = (i) => rek.indexOf(i);
      feller.sort((x, y) => plass(x.i) - plass(y.i)).forEach((f) => ul.appendChild(el("li" + (dine.has(f.i) ? ".ditt" : ""),
        bare ? el("b", frag(String(sp.options[f.i])), f.i === svar ? " (ditt tall): " : ": ")
          : el("b", String(plass(f.i) + 1) + (f.i === svar ? (tt ? " (ditt tall): " : " (ditt svar): ") : dine.has(f.i) ? " (prøvd): " : ": ")), frag(String(f.t)))));
      full.appendChild(ul);
    }
    full.appendChild(lesMer(sp));
    const knapp = el("button.btn.sm" + (visFull ? ".ghost" : ""), { "aria-expanded": String(visFull),
      onclick: () => { visFull = !visFull; full.hidden = !visFull; knapp.textContent = visFull ? "Skjul gjennomgangen" : "Vis full gjennomgang"; knapp.classList.toggle("ghost", visFull); knapp.setAttribute("aria-expanded", String(visFull)); flytLås(); } },
      visFull ? "Skjul gjennomgangen" : "Vis full gjennomgang");
    boks.appendChild(el(".row", { style: { marginTop: "12px" } }, knapp));
    boks.appendChild(full);
    return boks;
  }

  /* Hvor stoffet står: kjernepensumdelen og manualkapitlene temaet hører til. */
  function lesMer(sp) { return lesMerTema(temaFor(sp.tema), true); }
  function lesMerTema(t, medIntro) {
    const rad = el(".row.wrap.tr-lesmer");
    if (!t) return rad;
    rad.appendChild(el("span.tiny.muted", "Les mer:"));
    if (medIntro && t.intro) rad.appendChild(el("button.chip", { type: "button", onclick: () => visIntro(t, { iRunde: true }) }, "Hurtiginnføring"));
    if (t.kjerne && S.hasModule("/kjerne")) {
      const num = parseInt(String(t.kjerne).replace(/\D/g, ""), 10);
      const del = ((window.EDU_DATA || {}).kjerne || []).find((d) => d.id === t.kjerne);
      rad.appendChild(el("a.chip", { href: "#/kjerne/" + num, style: { textDecoration: "none" } },
        `Kjernepensum ${num}${del ? " · " + kutt(del.title, 34) : ""}`));
    }
    if (S.hasModule("/curriculum")) (t.kap || []).forEach((n) => {
      const k = S.data.chapter(n);
      if (k) rad.appendChild(el("a.chip", { href: "#/chapter/" + n, style: { textDecoration: "none" } }, `K${n} · ${kutt(k.title, 30)}`));
    });
    return rad;
  }

  /* ---------- hurtiginnføring ----------
     Hva temaet tester, formlene du må kunne og de vanligste fellene, i et lite
     vindu over siden. Innholdet er tema.intro fra fagdataene. Formlene settes som
     .formula .eq, så symbolforklaringen fra kjernepensum virker også her. */
  let modal = null;
  function lukkIntro() {
    if (!modal) return;
    modal.remove(); modal = null;
    document.body.classList.remove("tr-modal-åpen");
  }
  function visIntro(t, { iRunde = false } = {}) {
    lukkIntro();
    const i = t.intro || {};
    const vekt = el(".kap-vekt", { title: `Eksamensvekt ${t.vekt} av 5` });
    for (let n = 1; n <= 5; n++) vekt.appendChild(el("i" + (n <= t.vekt ? ".på" : "")));
    const kort = el(".tr-modal", { role: "dialog", "aria-modal": "true", "aria-label": "Hurtiginnføring: " + t.navn });
    const lukk = el("button.tr-modal-lukk", { type: "button", "aria-label": "Lukk", onclick: lukkIntro }, "×");
    kort.appendChild(el(".tr-modal-topp",
      el("div", el(".eyebrow", "Hurtiginnføring"), el("h3", t.navn), vekt), lukk));

    const kropp = el(".tr-modal-kropp.prose");
    if ((i.tester || []).length) {
      kropp.appendChild(el("h4", "Hva temaet tester"));
      kropp.appendChild(el("ul", ...i.tester.map((x) => el("li", frag(String(x))))));
    }
    if ((i.formler || []).length) {
      kropp.appendChild(el("h4", i.formeltittel || "Formlene du må kunne"));
      i.formler.forEach(([uttrykk, hva]) => kropp.appendChild(i.formeltittel
        ? el(".tr-begrep", el("b", frag(String(uttrykk))), el("span", frag(String(hva || ""))))
        : el(".formula", el(".eq", frag(String(uttrykk))), hva ? el(".where", frag(String(hva))) : null)));
    }
    if ((i.feller || []).length) {
      kropp.appendChild(el("h4", "Typiske feller"));
      kropp.appendChild(el("ul", ...i.feller.map((x) => el("li", frag(String(x))))));
    }
    if (S.symboler) S.symboler.merk(kropp, t.kjerne);
    kropp.appendChild(lesMerTema(t, false));
    kort.appendChild(kropp);

    const bunn = el(".tr-modal-bunn");
    bunn.appendChild(el(".row", { style: { gap: "8px" } },
      el(".spacer"),
      el("button.btn.ghost.sm", { type: "button", onclick: lukkIntro }, "Lukk"),
      iRunde ? null : el("button.btn.primary.sm", { type: "button", onclick: () => {
        const v = valg();
        settValg({ temaer: [t.id] });
        lukkIntro();
        start([t.id], v.antall, v.modus);
      } }, "Øv på dette temaet →")));
    kort.appendChild(bunn);

    modal = el(".tr-modal-bak", { onclick: (e) => { if (e.target === modal) lukkIntro(); } }, kort);
    document.body.appendChild(modal);
    document.body.classList.add("tr-modal-åpen");
    lukk.focus({ preventScroll: true });
  }

  /* ---------- resultat ---------- */
  function resultat() {
    const o = økt();
    if (o.flyt) return flytResultat(o);
    const { liste } = aktivtSpørsmål(o);
    const wrap = el(".fade-in");
    let rett = 0, galt = 0, blank = 0, ubesvart = 0;
    liste.forEach((s) => { const v = o.svar[s.id]; if (v == null) ubesvart++; else if (v === BLANK) blank++; else if (v === s.answer) rett++; else galt++; });
    const besvart = liste.length - ubesvart;
    const medHjelp = liste.filter((s) => hjelpNivå(o, s.id) && o.svar[s.id] === s.answer).length;
    const førsteGang = rett - medHjelp;
    const senere = liste.filter((s) => (o.losst || {})[s.id]).length;
    const P = poengregel();
    const minus = harMinus();
    const poeng = rett * P.rett + galt * P.feil + blank * P.blank;
    const maks = besvart * P.rett;
    /* Uten minuspoeng er resultatet andelen riktige av de besvarte. */
    const pct = minus ? (maks ? Math.max(0, Math.round(100 * poeng / maks)) : 0) : (besvart ? Math.round(100 * rett / besvart) : 0);
    /* Hvor mange du svarte med et tall du regnet selv. Hvor mange av dem var riktige? */
    const medTall = liste.filter((s) => tallFor(o, s) && o.svar[s.id] != null);
    const tallRett = medTall.filter((s) => o.svar[s.id] === s.answer).length;
    const tallLinje = medTall.length ? ` Med tall du regnet selv: ${tallRett} av ${medTall.length} riktige.` : "";

    wrap.appendChild(sh().pageHead("Eksamenstrening", "Runden er ferdig",
      ubesvart ? `Du avsluttet med ${ubesvart} ubesvarte. De er holdt utenfor ${minus ? "poengene" : "resultatet"}.` : null));
    const kort = el(".card.pad-lg");
    kort.appendChild(el(".row.wrap", { style: { gap: "22px", alignItems: "center" } },
      minus ? S.u.ring(pct, 120, `${poeng}`, `av ${maks}`) : S.u.ring(pct, 120, `${rett}`, `av ${besvart}`),
      el("div",
        el("div", { style: { fontSize: "20px", fontWeight: 680 } }, minus
          ? `${rett} riktige · ${galt} feil · ${blank} stod over`
          : `${rett} riktige · ${galt} feil` + (blank ? ` · ${blank} uten svar` : "")),
        el("p.tiny.muted", { style: { margin: "6px 0 0", maxWidth: "440px" } },
          (minus
            ? `Med +${P.rett}/${fmt(P.feil)}/${P.blank} ble det ${poeng} av ${maks} poeng (${pct} %). Uten minuspoeng hadde det vært ${rett * P.rett}.`
            : `${rett} av ${besvart} riktige (${pct} %).`)
          + ` Riktig på første forsøk uten hjelp: ${førsteGang} av ${besvart}.`
          + tallLinje
          + (senere ? ` ${senere} fikk du riktig på et senere forsøk.` : "")
          + (medHjelp ? ` ${medHjelp} av de riktige var med hjelp. De kommer tilbake under «Nye først».` : "")
          + (minus && galt && blank === 0 ? " Du stod aldri over. Svar bare når du kan utelukke minst ett alternativ." : "")))));

    /* Per tema, når runden spenner over flere. */
    const per = new Map();
    liste.forEach((s) => { const v = o.svar[s.id]; if (v == null) return; const r = per.get(s.tema) || { rett: 0, n: 0 }; r.n++; if (v === s.answer) r.rett++; per.set(s.tema, r); });
    if (per.size > 1) {
      kort.appendChild(el(".nav-section", { style: { paddingLeft: 0, marginTop: "18px" } }, "Per tema"));
      [...per].sort((a, b) => a[1].rett / a[1].n - b[1].rett / b[1].n).forEach(([id, r]) => {
        const t = temaFor(id);
        kort.appendChild(el(".row", { style: { gap: "8px", alignItems: "baseline", marginTop: "8px" } },
          el(".tiny", { style: { fontWeight: 560 } }, t ? t.navn : id), el(".spacer"), el(".tiny.muted", `${r.rett} av ${r.n}`)));
        kort.appendChild(el("div", { style: { marginTop: "4px" } }, S.u.bar(100 * r.rett / r.n, { thin: true, green: r.rett === r.n })));
      });
    }

    const bom = liste.filter((s) => { const v = o.svar[s.id]; return v != null && v !== s.answer; });
    /* Avsluttet før slutten: fortsett fra første ubesvarte er hovedvalget, ikke ny runde. */
    const førsteÅpne = liste.findIndex((s) => o.svar[s.id] == null);
    const fortsett = () => { visFull = false; lagreØkt(Object.assign({}, o, { slutt: null, pos: førsteÅpne })); S.app.refresh(); window.scrollTo({ top: 0 }); };
    const nyKls = ubesvart ? "button.btn" : "button.btn.primary";
    kort.appendChild(el(".row.wrap", { style: { gap: "10px", marginTop: "22px" } },
      ubesvart ? el("button.btn.primary", { onclick: fortsett }, `Fortsett der du slapp (${ubesvart} igjen)`) : null,
      o.sjekk && sjekkFor(o.sjekk) ? el(nyKls, { onclick: () => startSjekk(sjekkFor(o.sjekk)) }, "Ta sjekken på nytt")
        : el(nyKls, { onclick: () => start(o.temaer, liste.length, o.modus) }, "Ny runde"),
      bom.length ? el("button.btn", { onclick: () => start(o.temaer, bom.length, o.modus, bom.map((s) => s.id)) }, `Øv på de ${bom.length} du ikke fikk riktig`) : null,
      liste.some((s) => erMerket(s.id)) ? el("button.btn", { onclick: () => { const ids = liste.filter((s) => erMerket(s.id)).map((s) => s.id); start(o.temaer, ids.length, "merket", ids); } },
        `Øv på de ${liste.filter((s) => erMerket(s.id)).length} du merket`) : null,
      el("button.btn.ghost", { onclick: () => { forkastØkt(); S.app.refresh(); } }, "Endre utvalg")));
    wrap.appendChild(kort);

    /* Gjennomgang: hvert spørsmål med svaret ditt og den korte fasiten. */
    wrap.appendChild(el("div", { style: { marginTop: "24px" } }, sh().sectionTitle("Gjennomgang")));
    const listeEl = el(".card", { style: { padding: "4px 16px" } });
    liste.forEach((s, i) => {
      const v = o.svar[s.id];
      const merke = v == null ? ["–", "var(--ink-4)"] : v === BLANK ? ["○", "var(--ink-3)"] : v === s.answer ? ["✓", "var(--green)"] : ["✕", "var(--rose)"];
      const d = el("details.tr-gj");
      d.appendChild(el("summary", el("span.tr-gj-merke", { style: { color: merke[1] } }, merke[0]),
        el("span.tr-gj-tekst", `${i + 1}. ${(temaFor(s.tema) || {}).kort || ""}: ${stripp(spørsmålet(s.q))}`),
        erMerket(s.id) ? el("span.tr-gj-stjerne", { title: "Merket for øving" }, "★") : null));
      const innhold = el("div", { style: { padding: "4px 0 12px 26px" } });
      innhold.appendChild(prosa(s.q));
      innhold.appendChild(el("p.tiny", { style: { margin: "6px 0" } },
        el("b", "Riktig: "), frag(String(s.options[s.answer])),
        v != null && v !== BLANK && v !== s.answer ? el("span", { style: { color: "var(--rose)" } }, " · ditt svar: ", ...dittSvar(o, s, v)) : null));
      innhold.appendChild(el(".explain", prosa(s.kort)));
      innhold.appendChild(el("div", { style: { marginTop: "8px" } }, merkKnapp(s)));
      innhold.appendChild(el("button.btn.ghost.sm", { style: { marginTop: "8px" }, onclick: () => { const ny = Object.assign({}, o, { slutt: null, pos: i }); visFull = true; lagreØkt(ny); S.app.refresh(); window.scrollTo({ top: 0 }); } }, "Åpne med full gjennomgang"));
      d.appendChild(innhold);
      listeEl.appendChild(d);
    });
    wrap.appendChild(listeEl);
    return wrap;
  }
  /* Det gale svaret ditt i gjennomgangen: alternativet, tallet du skrev, eller begge. */
  function dittSvar(o, s, v) {
    const tt = tallFor(o, s);
    if (!tt || !s.tall) return [frag(String(s.options[v]))];
    const din = medEnhet(tt.tekst, s.tall);
    return v === FEILTALL ? [`tallet ${din}`] : [frag(String(s.options[v])), ` (du skrev ${din})`];
  }
  /* Kutter ved et ordskille, ikke midt i et ord. */
  const kutt = (t, n) => { t = String(t || ""); if (t.length <= n) return t; const k = t.slice(0, n).replace(/[\s,:;·]+\S*$/, ""); return (k || t.slice(0, n)) + " …"; };
  /* Selve spørsmålet står som regel i siste avsnitt; det sier mer i en liste
     enn innledningen, som er lik for alle variantene i en familie. */
  const spørsmålet = (html) => { const p = String(html || "").match(/<p>(?:(?!<p>)[\s\S])*<\/p>\s*$/); return p ? p[0] : html; };
  const stripp = (html) => { const t = String(html || "").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim(); return t.length > 110 ? t.slice(0, 107) + "…" : t; };

  /* ---------- tastatur ---------- */
  let tasterKoblet = false;
  function kobleTaster() {
    if (tasterKoblet) return;
    tasterKoblet = true;
    window.addEventListener("hashchange", lukkIntro);
    document.addEventListener("keydown", (e) => {
      /* Mens innføringen er åpen, skal 1–4 ikke svare på spørsmålet bak den. */
      if (modal) { if (e.key === "Escape") { e.preventDefault(); lukkIntro(); } return; }
      if (!/^#\/(trening|flyt|kjernesporsmal)/.test(location.hash || "")) return;
      /* Tastene gjelder spørsmålsbanken bare når den fanen vises. */
      if (side === "trening" && (MK() || (S.views.forstaelse && S.views.forstaelse.finnes())) && mkValg().fane !== "bank") return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const mål = e.target;
      if (mål && (mål.tagName === "INPUT" || mål.tagName === "TEXTAREA" || mål.isContentEditable)) return;
      const o = økt();
      if (!o || o.slutt) return;
      const { liste, pos, sp } = aktivtSpørsmål(o);
      if (!sp) return;
      const k = e.key.toLowerCase();
      const åpen = erÅpen(o, sp);
      /* Alternativene er nummerert 1, 2, 3 …; A–D virker fortsatt for den som er vant til dem. */
      const i = /^[1-9]$/.test(k) ? Number(k) - 1 : "abcd".indexOf(k);
      /* Med «Regn selv først» er alternativene skjult til tallet er sjekket. Et
         siffer utenfor feltet flytter fokus dit, så tegnet havner i feltet. */
      if (!åpen && venterTall(o, sp) && /^[\d.,\-−]$/.test(e.key)) { const f = document.querySelector(".tr-tall-inn"); if (f) f.focus(); return; }
      if (!åpen && i > -1 && i < sp.options.length) { if (venterTall(o, sp)) return; e.preventDefault(); velg(sp, altRekke(o, sp)[i]); S.app.refresh(); return; }
      if (!åpen && k === "s" && o.svar[sp.id] == null) { e.preventDefault(); registrer(sp, BLANK); S.app.refresh(); return; }
      if (!åpen && k === "h") { e.preventDefault(); merHjelp(sp); S.app.refresh(); return; }
      if (k === "m") { e.preventDefault(); merk(sp, !erMerket(sp.id)); S.app.refresh(); return; }
      /* Flyt: 1, 2 og 3 etter et riktig svar vurderer hvor sikker du var, og går videre. */
      if (åpen && o.flyt && /^[1234]$/.test(k) && kanVurdere(o, sp)) { e.preventDefault(); vurder(sp, Number(k)); return; }
      if (åpen && k === "g") { e.preventDefault(); gjett(sp); S.app.refresh(); return; }
      if (åpen && k === "v") { const v = nyVariant(o, sp); if (v) { e.preventDefault(); taVariant(o, pos, v); } return; }
      if (åpen && k === "f") { e.preventDefault(); visFull = !visFull; S.app.refresh(); return; }
      if (åpen && (k === "enter" || k === "w" || k === "arrowright")) { e.preventDefault(); neste(o, liste, pos); return; }
      if (k === "arrowleft" && pos > 0) { e.preventDefault(); gåTil(o, pos - 1); }
    });
  }

  /* ---------- inngang ---------- */
  /* ================= Må kunne ================= */
  const MK = () => (window.EDU_DATA || {}).mustKunne || null;
  const mkValg = () => Object.assign({ fane: "mk", tier: 0 }, exams()["trening:mk"] || {});
  function settMk(patch) { S.store.setExam("trening:mk", patch); S.app.refresh(); window.scrollTo({ top: 0 }); }
  const mkTyper = (tier) => ((MK() || {}).typer || []).filter((t) => !tier || t.tier === tier);
  const settStatus = (id) => (S.views.sett && S.views.sett.status ? S.views.sett.status(id) : null);
  const mkPoeng = (x) => String(Math.round(x * 10) / 10).replace(".", ",");
  /* Typen er gjort når alle tre oppgavene er gjort (rettet eller levert). */
  const typeGjort = (t) => (t.sett || []).filter((id) => (settStatus(id) || {}).gjort).length;
  /* Tiers med minst én type (tier 2 og 3 kan komme senere enn tier 1). */
  const mkTiers = () => ((MK() || {}).tiers || []).filter((ti) => mkTyper(ti.nr).length);
  /* Tieren du står i: den du valgte, ellers den første som ikke er ferdig. */
  function aktivTier() {
    const tiers = mkTiers();
    const v = mkValg().tier;
    if (v && tiers.some((t) => t.nr === v)) return v;
    const uferdig = tiers.find((ti) => mkTyper(ti.nr).some((t) => typeGjort(t) < (t.sett || []).length));
    return (uferdig || tiers[0] || {}).nr || 1;
  }
  function åpneMk(id, mode) {
    S.views.sett.åpne(id, { mode, tilbake: { tekst: "← Må kunne", hash: "#/trening" } });
  }

  function faner(aktiv) {
    const fs = S.views.forstaelse && S.views.forstaelse.finnes();
    if (!MK() && !fs) return null;
    const seg = el(".seg", { style: { marginBottom: "16px", flexWrap: "wrap" } });
    const n = mkTyper().length;
    [MK() ? ["mk", `Må kunne (${n} typer)`] : null, fs ? ["fs", "Forståelse"] : null, ["bank", "Spørsmålsbank"]].filter(Boolean).forEach(([f, l]) =>
      seg.appendChild(el("button" + (aktiv === f ? ".on" : ""), { onclick: () => { if (aktiv !== f) settMk({ fane: f }); } }, l)));
    return el("div", seg);
  }

  function mkOppgaveRad(t, id, i) {
    const set = (S.views.sett.alle() || []).find((x) => x.id === id);
    if (!set) return null;
    const st = settStatus(id) || {};
    const ex = (set.exercises || [])[0] || {};
    const chip = st.levert ? el(".chip.green", el(".dot"), `Levert · ${mkPoeng(st.got)} av ${st.of}`)
      : st.gjort ? el(".chip.green", el(".dot"), `Gjort · ${mkPoeng(st.got)} av ${st.of}`)
        : st.påbegynt ? el(".chip.amber", el(".dot"), st.scored ? `Påbegynt · ${mkPoeng(st.got)} p så langt` : "Påbegynt")
          : el(".chip.slate", "Ikke startet");
    return el(".mk-oppg",
      el(".mk-oppg-topp",
        el("div", el("div.mk-oppg-navn", `Oppgave ${i + 1}`), ex.title ? el(".tiny.muted", ex.title) : null),
        el(".spacer"),
        st.feil ? el(".chip.rose", `${st.feil} feil`) : null,
        st.usikre ? el(".chip.amber", `⚑ ${st.usikre}`) : null,
        chip),
      el(".row.wrap", { style: { gap: "8px", marginTop: "10px", alignItems: "center" } },
        el(".chip", icon("clock"), `${set.minutes} min`), el(".chip", `${set.points} poeng`),
        el(".spacer"),
        el("button.btn.primary.sm", { onclick: () => åpneMk(id, "practice") }, st.påbegynt && !st.gjort ? "Fortsett" : "Øving"),
        el("button.btn.sm", { onclick: () => åpneMk(id, "exam") }, "⏱ På tid"),
        (st.påbegynt || st.levert) ? el("button.btn.ghost.sm", { onclick: () => {
          if (confirm(`Nullstille ${t.navn}, oppgave ${i + 1}? Svarene, rettingen og leveringen slettes. Kan ikke angres.`)) { S.views.sett.nullstill(id); S.app.refresh(); }
        } }, "Nullstill") : null));
  }

  function mkTypeKort(t, nr) {
    const gjort = typeGjort(t), n = (t.sett || []).length;
    const kort = el(".card.pad-lg.mk-type");
    kort.appendChild(el(".row.wrap", { style: { gap: "10px", alignItems: "baseline" } },
      el("span.mk-nr", String(nr)),
      el("h3", { style: { fontSize: "18px", margin: 0, flex: "1 1 220px" } }, t.navn),
      el(gjort === n ? ".chip.green" : gjort ? ".chip.amber" : ".chip.slate", `${gjort} av ${n} gjort`)));
    if (t.hvorfor) kort.appendChild(el("p", { style: { margin: "10px 0 0", fontSize: "14.5px", lineHeight: 1.55 } }, frag(t.hvorfor)));
    if ((t.signaler || []).length) {
      const d = el("details.mk-signaler");
      d.appendChild(el("summary", `Hva Kurbatov sa (${t.signaler.length})`));
      d.appendChild(el("ul", ...t.signaler.map((g) => el("li", g.sitat ? el("i", `«${g.sitat}»`) : null, g.sitat ? " " : null, el("span.muted", g.hvor)))));
      kort.appendChild(d);
    }
    const liste = el(".mk-oppgaver");
    (t.sett || []).forEach((id, i) => { const r = mkOppgaveRad(t, id, i); if (r) liste.appendChild(r); });
    kort.appendChild(liste);
    return kort;
  }

  function renderMk() {
    const mk = MK();
    const wrap = el(".fade-in");
    const tiers = mkTiers();
    const tier = aktivTier();
    const ti = tiers.find((x) => x.nr === tier) || {};
    const typer = mkTyper(tier);
    const alle = mkTyper();
    const oppgTotalt = alle.reduce((a, t) => a + (t.sett || []).length, 0);
    const oppgGjort = alle.reduce((a, t) => a + typeGjort(t), 0);
    wrap.appendChild(sh().pageHead("Eksamenstrening", `Må kunne · ${alle.length} oppgavetyper · ${oppgTotalt} oppgaver`, mk.intro || ""));
    wrap.appendChild(faner("mk"));

    /* Én tier om gangen. Hver knapp viser hvor mye som er gjort. */
    const seg = el(".seg.mk-tiers", { style: { flexWrap: "wrap", marginBottom: "10px" } });
    tiers.forEach((x) => {
      const ts = mkTyper(x.nr);
      const n = ts.reduce((a, t) => a + (t.sett || []).length, 0), g = ts.reduce((a, t) => a + typeGjort(t), 0);
      seg.appendChild(el("button" + (x.nr === tier ? ".on" : ""), { onclick: () => { if (x.nr !== tier) settMk({ tier: x.nr }); } },
        `${x.navn} · ${g}/${n}`));
    });
    wrap.appendChild(el("div", el(".nav-section", { style: { paddingLeft: 0 } }, "Velg tier"), seg));
    if (ti.tekst) wrap.appendChild(el("p.tiny.muted", { style: { margin: "0 0 16px", maxWidth: "640px", lineHeight: 1.55 } }, frag(ti.tekst)));

    /* Neste oppgave i tieren: første som ikke er gjort, i rekkefølgen typene står. */
    let neste = null;
    for (const t of typer) {
      const i = (t.sett || []).findIndex((id) => !(settStatus(id) || {}).gjort);
      if (i >= 0) { neste = { t, id: t.sett[i], i }; break; }
    }
    if (neste) wrap.appendChild(el(".card", { style: { marginBottom: "16px", background: "var(--accent-soft)", borderColor: "var(--accent-soft-2)" } },
      el(".row.wrap", { style: { gap: "12px", alignItems: "center" } },
        el("div", el(".tiny.muted", "Neste i " + (ti.navn || "tieren")), el("div", { style: { fontWeight: 640 } }, `${neste.t.navn} · oppgave ${neste.i + 1}`)),
        el(".spacer"),
        el("button.btn.primary.sm", { onclick: () => åpneMk(neste.id, "practice") }, "Start →"))));
    else if (typer.length) wrap.appendChild(el(".card", { style: { marginBottom: "16px", background: "var(--green-soft, #e3f4ee)" } },
      el("div", { style: { fontWeight: 640 } }, `Alle oppgavene i ${ti.navn || "tieren"} er gjort.`),
      el(".tiny.muted", { style: { marginTop: "4px" } }, "Ta dem på tid, eller gå videre til neste tier.")));

    const liste = el(".stack", { style: { gap: "14px" } });
    typer.forEach((t, i) => liste.appendChild(mkTypeKort(t, i + 1)));
    wrap.appendChild(liste);
    wrap.appendChild(el("p.tiny.muted", { style: { marginTop: "16px", lineHeight: 1.55 } },
      `${oppgGjort} av ${oppgTotalt} oppgaver gjort. En oppgave er gjort når hver del er rettet i øving eller du har levert den på tid. Oppgavene åpnes i samme visning som Eksamenssett, med retting og fasit, og knappen øverst tar deg tilbake hit.`));
    return wrap;
  }

  /* En Flyt-økt fra før Flyt fikk egen side, lå i "trening:okt". Den flyttes. */
  function flyttGammelFlyt() {
    const ex = exams(), g = ex["trening:okt"];
    if (!g || !g.flyt) return;
    if (!ex["trening:flytokt"]) ex["trening:flytokt"] = g;
    delete ex["trening:okt"];
    S.store.emit();
  }
  function lasteside() {
    sikreData();
    if (lastefeil) return sh().empty("⚠️", "Fant ikke spørsmålene", String(lastefeil.message || lastefeil));
    if (lazyListe().length) return el(".fade-in", el(".card.pad-lg", { style: { textAlign: "center" } },
      el(".spinner", { style: { margin: "10px auto 14px" } }), el("p.muted", "Laster spørsmålsbanken …")));
    return sh().empty("📭", "Ingen spørsmål ennå", "Faget har ikke lagt inn EDU_DATA.trening.");
  }

  /* Flyt som egen side: #/flyt, og #/flyt?pakker=a,b eller ?temaer=x,y fra studieplanen. */
  /* Bygg 283 førte kjernesvarene i tr:<id>. Første gang etter bygg 284 kopieres svarene
     gitt etter at den første kjerneøkta startet, over til kj:<id>. */
  function flyttKjernelogg() {
    const ex = exams();
    if (ex["trening:kjernelogg"]) return;
    const start = (ex["trening:kjerneokt"] || {}).start;
    if (start) ALLE().forEach((sp) => { const g = ex["tr:" + sp.id]; if (sp.kjerne && g && (g.t || 0) >= start && !ex["kj:" + sp.id]) ex["kj:" + sp.id] = Object.assign({}, g); });
    ex["trening:kjernelogg"] = 1;
    setTimeout(() => S.store.emit(), 0);
  }
  function renderFlyt() { side = "flyt"; return flytSide(); }
  function renderKjerne() { side = "kjerne"; return flytSide(); }
  function flytSide() {
    setTimeout(flytLås, 0);
    if (!T()) return lasteside();
    kobleTaster();
    if (!kjerne()) flyttGammelFlyt(); else flyttKjernelogg();
    sikreKort();
    const q = (S.router.getCurrent() || {}).query || {};
    /* #/flyt?pakker=a,b   fra en studieplan: fortsetter økta som er i gang, ellers en ny
       #/flyt?temaer=x,y   bare disse temaene
       #/flyt?lop=<id>     oppgavetypene i en av de store eksamensoppgavene, med &del=<nr>
                           bare én del av den. lop=alle er alle sammen. &runde=1 er
                           runden rett etter podkasten: faste oppgaver i rekkefølge
       De to siste fortsetter bare en økt med nøyaktig samme utvalg. Før 23. desember 2026
       åpnet de økta som var i gang uansett, så du fikk et annet tema enn du trykket på. */
    if (!kjerne() && (q.pakker || q.temaer || q.lop)) {
      history.replaceState(null, "", location.pathname + location.search + "#/flyt");
      S.router.getCurrent().query = {};
      setTimeout(() => {
        const o = økt(), pågår = o && o.flyt && !o.slutt;
        if (pågår && q.pakker) { S.app.refresh(); return; }
        const pk = String(q.pakker || "").split(",").map((x) => x.trim()).filter(Boolean);
        const fraPakker = (FLYT().pakker || []).filter((p) => pk.includes(p.id)).flatMap((p) => p.temaer);
        const fraTemaer = String(q.temaer || "").split(",").map((x) => x.trim()).filter((x) => temaFor(x));
        const v = (q.lop && løpUtvalg(q.lop, q.del, q.runde))
          || (fraPakker.length ? { temaer: fraPakker } : fraTemaer.length ? { temaer: fraTemaer, husk: false } : { temaer: flytStandard() });
        if (pågår && sammeUtvalg(o, v)) { S.app.refresh(); return; }
        if (pågår) køForfaller(o);
        startFlyt(v.temaer, v.fokus, v);
      }, 0);
      return el(".fade-in", el(".card.pad-lg", { style: { textAlign: "center" } },
        el(".spinner", { style: { margin: "10px auto 14px" } }), el("p.muted", "Starter Flyt …")));
    }
    const o = økt();
    if (o && o.ids && o.ids.length && !o.slutt) return runde();
    if (o && o.ids && o.ids.length && o.slutt) return resultat();
    const wrap = el(".fade-in");
    const antall = ALLE().filter(iFlyt).length, begreper = begrepIndeks().size;
    if (kjerne()) wrap.appendChild(sh().pageHead(fNavn(), `${begreper} oppgavetyper du må kunne før eksamen`,
      sh().copy("kjernesporsmalIntro", "De viktigste spørsmålene fra hele kurset: det foreleseren la mest vekt på, teoriene og rammeverkene. Hold på til alle sitter.")));
    else wrap.appendChild(sh().pageHead(fNavn(), regnefag() ? `${begreper} oppgavetyper med nye tall hver gang` : `${antall} spørsmål i eksamensstil, fordelt på ${begreper} oppgavetyper`,
      sh().copy("flytIntro", "Svar så lenge du vil. Appen velger neste spørsmål: først det du har bommet på, så de svakeste delemnene.")));
    const fk = flytKort();
    wrap.appendChild(fk || sh().empty("📭", kjerne() ? "Ingen kjernespørsmål" : "Ingen spørsmål i eksamensstil", kjerne() ? "Faget har ikke merket kjernespørsmål." : "Faget har ikke merket spørsmål for Flyt."));
    if (kjerne()) return wrap;
    /* Flyt som egen app på telefonen: lenken åpner Flyt uten meny, og derfra legges den på hjemskjermen. */
    if (fk && !document.documentElement.classList.contains("flyt-app")) {
      const fag = (window.EDU_SUBJECT || {}).id || "";
      wrap.appendChild(el("p.muted.small", { style: { marginTop: "18px" } },
        "Vil du ha Flyt som egen app på telefonen? Åpne ",
        el("a", { href: "?fag=" + encodeURIComponent(fag) + "&app=flyt#/flyt" }, "Flyt uten meny"),
        " i Safari, trykk Del og så «Legg til på Hjem-skjerm». Logg inn i appen én gang, så følger fremdriften med."));
    }
    return wrap;
  }
  const harFlyt = () => finnes();
  const harKjerne = () => finnes();

  function render() {
    side = "trening";
    const fane = mkValg().fane;
    if (S.views.forstaelse) { if (fane === "fs" && S.views.forstaelse.finnes()) return S.views.forstaelse.render(faner("fs")); S.views.forstaelse.forlat(); }
    if (MK() && S.views.sett && fane === "mk") return renderMk();
    if (!T()) {
      sikreData();
      if (lastefeil) return sh().empty("⚠️", "Fant ikke spørsmålene", String(lastefeil.message || lastefeil));
      if (lazyListe().length) return el(".fade-in", el(".card.pad-lg", { style: { textAlign: "center" } },
        el(".spinner", { style: { margin: "10px auto 14px" } }), el("p.muted", "Laster spørsmålsbanken …")));
      return sh().empty("📭", "Ingen eksamenstrening ennå", "Faget har ikke lagt inn EDU_DATA.trening.");
    }
    kobleTaster();
    flyttGammelFlyt();
    if (direkteLenke()) return el(".fade-in", el(".card.pad-lg", { style: { textAlign: "center" } },
      el(".spinner", { style: { margin: "10px auto 14px" } }), el("p.muted", "Starter runden …")));
    const o = økt();
    if (o && o.ids && o.ids.length && !o.slutt) return runde();
    if (o && o.ids && o.ids.length && o.slutt) return resultat();
    return oppsett();
  }

  /* Direktelenker (6. desember 2026), så en studieplan kan peke rett på en runde:
       #/trening?sjekk=<id>                      starter den faste sjekken
       #/trening?temaer=a,b&modus=feil&antall=N  starter en runde i de temaene
     modus er nye (standard), feil, merket eller tilfeldig; antall utelatt gir hele
     utvalget. Lenken byttes ut med #/trening før runden starter, så en omlasting
     ikke starter den på nytt. Gir lenken ingen spørsmål (for eksempel ingen feil
     ennå), sier en melding fra og oppsettet vises. */
  function direkteLenke() {
    const q = (S.router.getCurrent() || {}).query || {};
    if (!q.sjekk && !q.temaer && !q.flyt) return false;
    history.replaceState(null, "", location.pathname + location.search + "#/trening");
    S.router.getCurrent().query = {};
    /* Starter etter at denne visningen er satt inn: start() tegner siden på nytt selv. */
    setTimeout(() => {
      /* #/trening?flyt=1[&pakker=a,b] eller [&temaer=x,y]: fortsetter en Flyt-økt i
         gang, ellers starter en ny med pakkene (standard: de du har startet på). */
      /* Gamle lenker (#/trening?flyt=1…) går til Flyt-siden. */
      if (q.flyt) {
        const del = q.pakker ? "pakker=" + q.pakker : q.temaer ? "temaer=" + q.temaer : "";
        location.hash = "#/flyt" + (del ? "?" + del : "");
        return;
      }
      if (q.sjekk) {
        const s = sjekkFor(q.sjekk);
        /* Lenken åpner runden du allerede har for sjekken. Ny runde bare uten svar. */
        if (s) åpneSjekk(s); else { S.u.toast("Fant ikke runden"); S.app.refresh(); }
        return;
      }
      const ider = q.temaer.split(",").map((x) => x.trim()).filter((x) => temaFor(x));
      if (!ider.length) { S.u.toast("Fant ikke temaene"); S.app.refresh(); return; }
      const modus = MODI.some(([k]) => k === q.modus) ? q.modus : "nye";
      const tilgjengelig = ALLE().filter((sp) => ider.includes(sp.tema)).length;
      const antall = Math.min(parseInt(q.antall, 10) || tilgjengelig, tilgjengelig);
      const før = økt();
      start(ider, antall, modus);
      if (økt() === før) S.app.refresh();
    }, 0);
    return true;
  }

  /* Brukes av boot.js for å vise modulen før dataene er lastet. */
  const finnes = () => !!T() || lazyListe().length > 0;

  /* Inngangen på dashbordet. Banken er kanskje ikke lastet ennå, så kortet
     teller bare det som står i lagringen. */
  function dashbordkort() {
    if (!finnes() || !S.hasModule("/trening")) return null;
    const ex = exams();
    const sett = Object.keys(ex).filter((k) => k.indexOf("tr:") === 0).length;
    /* Bare vanlige runder: Flyt har egen side (og en gammel Flyt-økt kan ligge her til den flyttes). */
    const o = ex["trening:okt"] || null;
    const igang = o && !o.flyt && o.ids && o.ids.length && !o.slutt;
    const kort = el(".card");
    kort.appendChild(el(".row", el("h3", { style: { fontSize: "16px" } }, "Eksamenstrening"), el(".spacer"),
      el(".see-all", { onclick: sh().go("#/trening") }, "Åpne →")));
    const merket = Object.keys(ex).filter((k) => k.indexOf("trm:") === 0 && ex[k].m === 1).length;
    kort.appendChild(el("p.tiny.muted", { style: { margin: "6px 0 12px" } },
      (merket ? `${merket} merket for øving. ` : "")
      + (igang ? `Du har en runde i gang: ${o.ids.filter((id) => o.svar[id] != null).length} av ${o.ids.length} besvart.`
        : sett ? `Spørsmål i eksamensformat, med fasit med en gang. Du har svart på ${sett} så langt.`
          : "Spørsmål i eksamensformat, med fasit med en gang. Velg temaer og antall.")));
    kort.appendChild(el("a.btn.primary.sm", { href: "#/trening" }, igang ? "Fortsett runden" : "Start en runde"));
    return kort;
  }

  /* tolkTall brukes også av Øv uten stopp (js/bundle-ov.js), med fagets språk som tredje argument. */
  S.views.trening = { render, renderFlyt, renderKjerne, harFlyt, harKjerne, finnes, dashbordkort, tolkTall };
})(window.EDU);
