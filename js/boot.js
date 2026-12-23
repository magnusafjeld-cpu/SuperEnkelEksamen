/* ===================== APP SHELL + BOOT =====================
   Fagnøytralt. Alt fagspesifikt — navn, farger, moduler, datafiler, pensumkilde —
   kommer fra manifestet i js/subjects.js via window.EDU_SUBJECT. */
window.EDU = window.EDU || {};

/* ---------------- app shell, navigation, routing ---------------- */
(function (S) {
  const { el, icon } = S.u; const V = S.views;
  const NAV = [
    { group: "Studieløp", items: [
      { route: "#/", match: "/", label: "Dashboard", ico: "home" },
      { route: "#/plan", match: "/plan", label: "Studieplan", ico: "calendar" },
      { route: "#/curriculum", match: "/curriculum", label: "Pensum", ico: "grid" },
      { route: "#/kjerne", match: "/kjerne", label: "Kjernepensum", ico: "star" },
      { route: "#/forelesninger", match: "/forelesninger", label: "Forelesninger", ico: "play" },
    ]},
    { group: "Øving", items: [
      { route: "#/ov", match: "/ov", label: "Øv uten stopp", ico: "repeat", badge: () => (S.views.ov && S.views.ov.antallForfalt()) || null },
      { route: "#/lyn", match: "/lyn", label: "Lynlæring", ico: "bolt", badge: () => (S.views.lyn && !S.views.lyn.dailyDone()) ? "⚡" : null },
      { route: "#/quiz", match: "/quiz", label: "Quiz", ico: "quiz" },
      { route: "#/kapitteloppgaver", match: "/kapitteloppgaver", label: "Kapitteloppgaver", ico: "check" },
      { route: "#/problemsett", match: "/problemsett", label: "Problem sets", ico: "book" },
      { route: "#/oppgavetyper", match: "/oppgavetyper", label: "Oppgavetyper", ico: "layers" },
      { route: "#/sjangre", match: "/sjangre", label: "Sjangertrening", ico: "chart" },
      { route: "#/kjernesporsmal", match: "/kjernesporsmal", label: "Kjernespørsmål", ico: "star" },
      { route: "#/flyt", match: "/flyt", label: "Flyt", ico: "repeat" },
      { route: "#/trening", match: "/trening", label: "Eksamenstrening", ico: "target" },
      { route: "#/sorter", match: "/sorter", label: "Sortering", ico: "bolt" },
      { route: "#/sjekkliste", match: "/sjekkliste", label: "Sjekkliste", ico: "check" },
      { route: "#/linjer", match: "/linjer", label: "Varianter", ico: "flag", badge: () => (S.views.sjakk && S.views.sjakk.antallForfalt()) || null },
      { route: "#/flashcards", match: "/flashcards", label: "Flashcards", ico: "cards", badge: () => S.srs.stats().due || null },
      { route: "#/dybde", match: "/dybde", label: "Dybdetrening", ico: "layers", badge: () => (S.views.dybde && S.views.dybde.weakCount()) || null },
      { route: "#/oppgaver", match: "/oppgaver", label: "Oppgavebank", ico: "book" },
      { route: "#/exam", match: "/exam", label: "Eksamenstrening", ico: "exam" },
      { route: "#/sett", match: "/sett", label: "Eksamenssett", ico: "clock", badge: () => (S.views.sett && S.views.sett.activeCount()) || null },
      { route: "#/caser", match: "/caser", label: "Casetrening", ico: "target", badge: () => (S.views.caser && S.views.caser.activeCount()) || null },
      { route: "#/mock", match: "/mock", label: "Mock-intervjuer", ico: "flag" },
      { route: "#/historier", match: "/historier", label: "Historier", ico: "book", badge: () => (S.views.historier && S.views.historier.hullCount()) || null },
      { route: "#/review", match: "/review", label: "Repetisjon", ico: "repeat", badge: () => S.repetition.suggest(20).filter((s) => s.priority === "high").length || null },
    ]},
    { group: "Verktøy", items: [
      { route: "#/search", match: "/search", label: "Søk", ico: "search" },
      { route: "#/notebooklm", match: "/notebooklm", label: "NotebookLM", ico: "copy" },
    ]},
  ];
  const MOBILE = [
    { route: "#/", match: "/", label: "Hjem", ico: "home" },
    { route: "#/ov", match: "/ov", label: "Øv", ico: "repeat" },
    { route: "#/lyn", match: "/lyn", label: "Lyn", ico: "bolt" },
    { route: "#/forelesninger", match: "/forelesninger", label: "Forelesning", ico: "play" },
    { route: "#/plan", match: "/plan", label: "Plan", ico: "calendar" },
    { route: "#/kjernesporsmal", match: "/kjernesporsmal", label: "Kjerne", ico: "star" },
    { route: "#/flyt", match: "/flyt", label: "Flyt", ico: "repeat" },
    { route: "#/sorter", match: "/sorter", label: "Spill", ico: "bolt" },
    { route: "#/trening", match: "/trening", label: "Trening", ico: "target" },
    { route: "#/linjer", match: "/linjer", label: "Varianter", ico: "flag" },
    { route: "#/quiz", match: "/quiz", label: "Quiz", ico: "quiz" },
    { route: "#/flashcards", match: "/flashcards", label: "Kort", ico: "cards" },
    { route: "#/dybde", match: "/dybde", label: "Dybde", ico: "layers" },
  ];

  /* Utvidelser (private moduler lastet av js/privat.js) legger seg inn her før
     appen tegnes: { route, match, label, ico, group, badge?, mobil?, ruter: [{ path, render(p, q) }] }.
     De gjelder i alle fag og overstyrer ikke fagets modules-liste for noe annet. */
  const UTV = [];
  let startet = false;
  S.utvidelser = { registrer: (u) => {
    if (!u || !u.match || UTV.some((x) => x.match === u.match)) return;
    UTV.push(u);
    if (startet) leggTilSent(u);
  } };
  /* En utvidelse kan komme etter at appen er tegnet: de private filene svarte
     etter fristen i boot(), eller du logget inn etterpå. Da får den rutene sine,
     sidepanelet tegnes på nytt, og ruten du står på løses opp igjen. */
  function leggTilSent(u) {
    (u.ruter || []).forEach((r) => S.router.on(r.path, (p, q) => setView(() => r.render(p, q))));
    const gml = document.querySelector(".app > .sidebar");
    if (gml) { gml.replaceWith(buildSidebar()); if (S.account) S.account.mountSidebar(document.getElementById("account-slot")); }
    const mob = document.querySelector("body > .mobile-nav");
    if (mob) mob.replaceWith(buildMobileNav());
    S.router.navigate(location.hash.replace(/^#/, "") || "/");
  }

  /* Faget kan slå av moduler (manifest.modules). Dashboard er alltid med. */
  const sub = () => window.EDU_SUBJECT || {};
  /* Fire moduler er helt tomme uten egne data. De skjules uansett hva manifestet
     sier: en eksplisitt modules-liste er en ønskeliste, ikke en garanti for at
     dataene finnes. Uten dette fikk et fag under bygging en menyoppføring som
     bare kunne vise «ingen sett ennå» — samme døde flis som lynspillene hadde. */
  const DATASTYRT = {
    "/sett": () => (window.EDU_DATA.sets || []).length > 0,
    "/caser": () => (window.EDU_DATA.cases || []).length > 0,
    "/mock": () => (window.EDU_DATA.mocks || []).length > 0,
    "/historier": () => !!window.EDU_DATA.historier,
    /* Teksteksporten lager kildene av manualen. Uten kapitler er den tom. */
    "/notebooklm": () => (window.EDU_DATA.curriculum || []).length > 0,
    "/kapitteloppgaver": () => Object.keys(window.EDU_DATA.chapterTasks || {}).length > 0,
    "/problemsett": () => !!(S.views.problemsett && S.views.problemsett.finnes()),
    "/oppgavetyper": () => !!(S.views.oppgavetyper && S.views.oppgavetyper.finnes()),
    "/sjangre": () => !!(S.views.sjangre && S.views.sjangre.finnes()),
    "/kjerne": () => (window.EDU_DATA.kjerne || []).length > 0,
    /* Sortering (12. desember 2026): et raskt spill der faget gir grupper og hint. */
    "/sorter": () => !!(S.views.sorter && S.views.sorter.finnes()),
    /* Spørsmålsbanken er stor og lastes først når modulen åpnes (manifest.lazy),
       så her holder det at faget har den. */
    "/trening": () => !!(S.views.trening && S.views.trening.finnes()),
    /* Flyt (10. desember 2026) bruker spørsmålsbanken, men vises bare der faget har
       den med i modules: fagene uten stil-merking skal ikke få den. */
    "/flyt": () => !!(S.views.trening && S.views.trening.harFlyt()) && (sub().modules || []).indexOf("/flyt") > -1,
    /* Kjernespørsmål (11. desember 2026): samme bank, bare spørsmålene merket kjerne. */
    "/kjernesporsmal": () => !!(S.views.trening && S.views.trening.harKjerne()) && (sub().modules || []).indexOf("/kjernesporsmal") > -1,
    /* Øv uten stopp laster eksamensoppgavene og eksamenstreningen først når den åpnes. */
    "/ov": () => !!(S.views.ov && S.views.ov.finnes()),
    /* Sjekklisten lastes også først når den åpnes. */
    "/sjekkliste": () => !!(S.views.sjekkliste && S.views.sjekkliste.finnes()),
    /* Forelesningsgjennomgangene lastes også først når de åpnes. */
    "/forelesninger": () => !!(S.views.forelesninger && S.views.forelesninger.finnes()),
    "/linjer": () => !!(S.views.sjakk && S.views.sjakk.finnes()),
  };
  function has(match) {
    const m = sub().modules;
    if (match === "/") return true;                       // Dashboard er alltid med
    if (UTV.some((u) => u.match === match)) return true;  // utvidelser gjelder i alle fag
    if (DATASTYRT[match] && !DATASTYRT[match]()) return false;
    if (Array.isArray(m)) return m.indexOf(match) > -1;   // eksplisitt liste vinner
    return true;                                          // modules: null = alle
  }
  /* Et fag kan gi en modul et eget navn (copy.modulnavn), eget ikon (copy.modulikon) og en
     egen rekkefølge i øvingsgruppa (copy.modulrekke). Uten dem er menyen som før. */
  const omdøpt = (i, felt) => {
    const c = sub().copy || {}, n = (c[felt] || {})[i.match], ico = (c.modulikon || {})[i.match];
    return n || ico ? Object.assign({}, i, n ? { label: n } : null, ico ? { ico } : null) : i;
  };
  function ordnet(items) {
    const r = (sub().copy || {}).modulrekke;
    if (!r) return items;
    const plass = (i) => { const k = r.indexOf(i.match); return k < 0 ? r.length : k; };
    return items.map((i, n) => [i, n]).sort((a, b) => plass(a[0]) - plass(b[0]) || a[1] - b[1]).map((x) => x[0]);
  }
  function nav() { return NAV.map((g) => ({ group: g.group, items: ordnet(g.items.concat(UTV.filter((u) => (u.group || "Studieløp") === g.group)).filter((i) => has(i.match)).map((i) => omdøpt(i, "modulnavn"))) })).filter((g) => g.items.length); }
  /* Seks er det som får plass på en telefon. Har et fag alle, faller de siste bort. */
  /* Utvidelser med mobil: { label, ico } står rett etter Hjem i bunnmenyen. */
  function mobileNav() {
    const utv = UTV.filter((u) => u.mobil).map((u) => Object.assign({ route: u.route, match: u.match, label: u.label, ico: u.ico }, u.mobil));
    /* copy.mobilnav: faget velger selv hva som står nederst på telefonen, i den rekkefølgen. */
    const egne = (sub().copy || {}).mobilnav, alle = NAV.flatMap((g) => g.items);
    const vis = (liste) => liste.filter((i) => i && has(i.match)).map((i) => omdøpt(i, "modulnavnKort"));
    const m = egne ? vis(egne.map((r) => MOBILE.find((i) => i.match === r) || alle.find((i) => i.match === r))) : ordnet(vis(MOBILE));
    m.splice(1, 0, ...utv);
    return m.length > 1 ? m.slice(0, 6) : [];
  }

  let contentEl, currentView = () => V.dashboard.render();
  /* Flyt som egen app (?app=flyt, satt i head i index.html): ingen meny, bare Flyt
     og Konto. Krever at faget har Flyt, ellers oppfører appen seg som vanlig. */
  const flytApp = () => document.documentElement.classList.contains("flyt-app") && has("/flyt");

  /* Arbeidsøkt for hele appen: 50 minutter jobb, så 2 minutter pause, om og om igjen.
     Knappen står diskret ved logoen (sidepanelet, og topplinja på mobil), så den følger
     med når du bytter mellom funksjoner. Tilstanden ligger bare på denne enheten og
     følger klokka, så den går videre om siden lastes på nytt. */
  const JOBB_MIN = 50, PAUSE_MIN = 2, POMO_NØKKEL = "edu.arbeidsokt.v1";
  let pomoTikk = null;
  function pomo() { try { return JSON.parse(localStorage.getItem(POMO_NØKKEL) || "null"); } catch (e) { return null; } }
  function settPomo(p) {
    try { if (p) localStorage.setItem(POMO_NØKKEL, JSON.stringify(p)); else localStorage.removeItem(POMO_NØKKEL); } catch (e) {}
    tegnPomo();
  }
  const iPause = () => { const p = pomo(); return !!(p && p.fase === "pause" && p.slutt > Date.now()); };
  const pomoTid = (ms) => { const s = Math.max(0, Math.ceil(ms / 1000)); return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); };
  function startPomo(fase) { settPomo({ fase, slutt: Date.now() + (fase === "pause" ? PAUSE_MIN : JOBB_MIN) * 60000 }); }
  /* Tegner alle knappene og pauseskjermen ut fra lagret tilstand. */
  function tegnPomo() {
    const p = pomo();
    if (p && !pomoTikk) pomoTikk = setInterval(pomoSekund, 1000);
    if (!p && pomoTikk) { clearInterval(pomoTikk); pomoTikk = null; }
    const tid = p ? pomoTid(p.slutt - Date.now()) : "";
    document.querySelectorAll(".pomo").forEach((n) => {
      n.classList.toggle("aktiv", !!p);
      n.title = p ? "Arbeidsøkt pågår. Trykk for å stoppe" : `Start arbeidsøkt: ${JOBB_MIN} min jobb, ${PAUSE_MIN} min pause`;
      n.textContent = p ? tid : "⏱";
    });
    let slør = document.querySelector(".pomo-pause");
    if (p && p.fase === "pause") {
      if (!slør) {
        slør = el(".pomo-pause",
          el("p.tiny.muted", { style: { margin: "0 0 6px" } }, "Pause"),
          el(".pomo-stor"),
          el("p.muted", { style: { margin: "10px auto 18px", maxWidth: "420px" } }, `Reis deg og se bort fra skjermen. Neste ${JOBB_MIN} minutter starter av seg selv.`),
          el(".row.wrap", { style: { gap: "10px", justifyContent: "center" } },
            el("button.btn.primary", { type: "button", onclick: () => startPomo("jobb") }, "Hopp over pausen"),
            el("button.btn.ghost", { type: "button", onclick: () => settPomo(null) }, "Stopp arbeidsøkta")));
        document.body.appendChild(slør);
      }
      slør.querySelector(".pomo-stor").textContent = tid;
    } else if (slør) slør.remove();
  }
  function pomoSekund() {
    const p = pomo();
    if (!p) return tegnPomo();
    const igjen = p.slutt - Date.now();
    if (igjen > 0) return tegnPomo();
    /* Var appen lukket lenge etter at fasen gikk ut, stoppes økta i stedet for å starte en pause for sent. */
    if (igjen < -10 * 60000) return settPomo(null);
    try { if (navigator.vibrate) navigator.vibrate(p.fase === "pause" ? [200, 100, 200] : 400); } catch (e) {}
    startPomo(p.fase === "pause" ? "jobb" : "pause");
  }
  function pomoKnapp() {
    const b = el("button.pomo", { type: "button", onclick: (e) => {
      e.stopPropagation();
      if (!pomo()) startPomo("jobb");
      else if (confirm("Stoppe arbeidsøkta?")) settPomo(null);
    } }, "⏱");
    setTimeout(tegnPomo, 0);
    return b;
  }
  /* Under pausen skal ingen taster nå funksjonene bak pauseskjermen. */
  window.addEventListener("keydown", (e) => { if (iPause()) e.stopImmediatePropagation(); }, true);

  function brand() {
    const s = sub();
    return el(".brand", { onclick: () => S.router.navigate(flytApp() ? "#/flyt" : "#/"), style: { cursor: "pointer" } },
      el(".logo", { html: S.picker.merke(s) }),
      el("div", el(".bt", s.short || s.name || "Læring"), el(".bs", flytApp() ? "Flyt" : s.tagline || "Eksamenstrening")),
      pomoKnapp());
  }
  function navButton(it) { const btn = el("button.nav-item", { dataset: { match: it.match }, onclick: () => S.router.navigate(it.route) }); btn.innerHTML = icon(it.ico) + `<span>${it.label}</span>`; if (it.badge) btn.appendChild(el(".badge", { dataset: { badge: it.match } })); return btn; }
  function buildSidebar() {
    const sb = el(".sidebar"); sb.appendChild(brand());
    nav().forEach((g) => { sb.appendChild(el(".nav-section", g.group)); g.items.forEach((it) => sb.appendChild(navButton(it))); });
    const foot = el(".sidebar-foot");
    foot.appendChild(el("div", { id: "account-slot" }));
    foot.appendChild(el("button.foot-link", { onclick: () => S.picker.show({ cancel: true }) }, "Alle fag"));
    sb.appendChild(foot); return sb;
  }
  /* Konto-knappen ligger i topplinja, ikke bare i sidepanelet — på mobil er
     sidepanelet skjult, og da ville Konto vært uten inngang. */
  function buildTopbar() {
    const tb = el(".topbar"); tb.appendChild(brand()); tb.appendChild(el(".spacer"));
    if (has("/search") && !flytApp()) tb.appendChild(el("button.iconbtn", { onclick: () => S.router.navigate("#/search"), html: icon("search"), title: "Søk" }));
    /* I Flyt-appen finnes ingen meny, så byttet mellom Flyt og Kjernespørsmål står her. */
    if (flytApp() && has("/kjernesporsmal")) {
      tb.appendChild(el("button.btn.ghost.sm.app-bytt", { dataset: { match: "/flyt" }, onclick: () => S.router.navigate("#/flyt") }, "Flyt"));
      tb.appendChild(el("button.btn.ghost.sm.app-bytt", { dataset: { match: "/kjernesporsmal" }, onclick: () => S.router.navigate("#/kjernesporsmal") }, "Kjerne"));
      if (has("/sorter")) tb.appendChild(el("button.btn.ghost.sm.app-bytt", { dataset: { match: "/sorter" }, onclick: () => S.router.navigate("#/sorter") }, "Spill"));
    }
    tb.appendChild(el("button.iconbtn", { onclick: () => S.router.navigate("#/konto"), html: icon("user"), title: "Konto" }));
    return tb;
  }
  function buildMobileNav() { const bar = el(".mobile-nav"); mobileNav().forEach((it) => { const btn = el("button", { dataset: { match: it.match }, onclick: () => S.router.navigate(it.route) }); btn.innerHTML = icon(it.ico) + `<span>${it.label}</span>`; bar.appendChild(btn); }); return bar; }
  function buildShell() {
    const app = el(".app"); app.appendChild(buildSidebar());
    const main = el(".main"); main.appendChild(buildTopbar()); contentEl = el(".content"); main.appendChild(contentEl);
    app.appendChild(main); document.body.appendChild(app); document.body.appendChild(buildMobileNav());
    /* Formelarket: knappen nederst til høyre, bare i fag som har et ark. */
    if (S.formelark) S.formelark.mount(document.body);
    /* Spør Claude: knappen nederst til høyre i alle fag. Formelarkets knapp
       flyttes opp over den (body.har-claude). */
    if (S.claude) S.claude.mount(document.body);
  }
  function bestMatch(path) {
    if (path === "/") return "/";
    if (path.startsWith("/day")) return "/plan";
    if (path.startsWith("/chapter")) return "/curriculum";
    const all = nav().flatMap((g) => g.items).map((i) => i.match);
    /* Lengste treff vinner, ellers markeres Studieplan (/plan) på /planlegger. */
    return all.filter((m) => m !== "/" && path.startsWith(m)).sort((a, b) => b.length - a.length)[0] || "/";
  }
  function updateNav() {
    const activeMatch = bestMatch(S.router.getCurrent().path);
    document.querySelectorAll(".nav-item").forEach((n) => n.classList.toggle("active", n.dataset.match === activeMatch));
    document.querySelectorAll(".mobile-nav button").forEach((n) => n.classList.toggle("active", n.dataset.match === activeMatch));
    document.querySelectorAll(".app-bytt").forEach((n) => n.classList.toggle("primary", n.dataset.match === activeMatch));
    nav().forEach((g) => g.items.forEach((it) => { if (!it.badge) return; const b = document.querySelector(`[data-badge="${it.match}"]`); if (b) { const v = it.badge(); b.textContent = v || ""; b.style.display = v ? "" : "none"; } }));
  }
  function setView(thunk) { currentView = thunk; render(true); }
  function render(isNav) {
    const y = isNav ? 0 : window.scrollY; let node;
    try { node = currentView(); } catch (e) { console.error(e); node = el(".empty", el(".ei", "⚠️"), el("h3", "Noe gikk galt"), el("p.muted", String((e && e.message) || e))); }
    S.u.mount(contentEl, node); updateNav();
    if (isNav) window.scrollTo(0, 0); else window.scrollTo(0, y);
  }
  function refresh() { render(false); }
  function routes() {
    const R = S.router;
    const when = (match, path, fn) => { if (has(match)) R.on(path, fn); };
    R.on("/", () => (flytApp() ? S.router.navigate("#/flyt") : setView(() => V.dashboard.render())));
    /* Løpene i temaoversikten (temakart.lop): én side per stor eksamensoppgave. */
    if (V.temakart) R.on("/lop/:id", (p) => setView(() => V.temakart.renderLop(p.id)));
    when("/plan", "/plan", () => setView(() => V.planOverview.render()));
    when("/plan", "/day/:n", (p) => setView(() => V.day.render(p.n)));
    when("/curriculum", "/curriculum", () => setView(() => V.curriculum.render()));
    when("/curriculum", "/chapter/:num", (p) => setView(() => V.chapter.render(p.num)));
    when("/quiz", "/quiz", () => setView(() => V.quiz.render()));
    when("/flashcards", "/flashcards", () => setView(() => V.flashcards.render()));
    when("/dybde", "/dybde", () => setView(() => V.dybde.render()));
    when("/lyn", "/lyn", () => setView(() => V.lyn.render()));
    when("/oppgaver", "/oppgaver", (p, q) => setView(() => V.problems.render(q.doc || null)));
    when("/exam", "/exam", () => setView(() => V.exam.render()));
    when("/sett", "/sett", () => setView(() => V.sett.render()));
    when("/caser", "/caser", () => setView(() => V.caser.render()));
    when("/mock", "/mock", () => setView(() => V.mock.render()));
    when("/historier", "/historier", () => setView(() => V.historier.render()));
    when("/review", "/review", () => setView(() => V.review.render()));
    when("/search", "/search", (p, q) => setView(() => V.search.render(q.q || "")));
    when("/kapitteloppgaver", "/kapitteloppgaver", () => setView(() => V.kapitteloppgaver.render()));
    when("/kapitteloppgaver", "/kapitteloppgaver/:num", (p) => setView(() => V.kapitteloppgaver.renderKap(p.num)));
    when("/kapitteloppgaver", "/kapitteloppgaver/:num/:oppg", (p) => setView(() => V.kapitteloppgaver.renderKap(p.num, p.oppg)));
    when("/problemsett", "/problemsett", () => setView(() => V.problemsett.render()));
    when("/problemsett", "/problemsett/:id", (p) => setView(() => V.problemsett.render(p.id)));
    when("/problemsett", "/problemsett/:id/:nr", (p) => setView(() => V.problemsett.render(p.id, p.nr)));
    when("/oppgavetyper", "/oppgavetyper", () => setView(() => V.oppgavetyper.render()));
    when("/oppgavetyper", "/oppgavetyper/:kat", (p) => setView(() => V.oppgavetyper.render(p.kat)));
    when("/oppgavetyper", "/oppgavetyper/:kat/:type", (p) => setView(() => V.oppgavetyper.render(p.kat, p.type)));
    when("/oppgavetyper", "/oppgavetyper/:kat/:type/:modus", (p) => setView(() => V.oppgavetyper.render(p.kat, p.type, p.modus)));
    when("/sjangre", "/sjangre", () => setView(() => V.sjangre.render()));
    when("/sjangre", "/sjangre/:id", (p) => setView(() => V.sjangre.render(p.id)));
    when("/sjangre", "/sjangre/:id/:n", (p) => setView(() => V.sjangre.render(p.id, p.n)));
    when("/notebooklm", "/notebooklm", (p, q) => { setView(() => V.notebooklm.render(q.kap)); V.notebooklm.rullTil(); });
    when("/trening", "/trening", () => setView(() => V.trening.render()));
    when("/flyt", "/flyt", () => setView(() => V.trening.renderFlyt()));
    when("/sorter", "/sorter", () => setView(() => V.sorter.render()));
    when("/kjernesporsmal", "/kjernesporsmal", () => setView(() => V.trening.renderKjerne()));
    when("/ov", "/ov", () => setView(() => V.ov.render()));
    when("/sjekkliste", "/sjekkliste", () => setView(() => V.sjekkliste.render()));
    when("/forelesninger", "/forelesninger", () => setView(() => V.forelesninger.render()));
    when("/forelesninger", "/forelesninger/:nr", (p) => setView(() => V.forelesninger.render(p.nr)));
    when("/linjer", "/linjer", () => setView(() => V.sjakk.render()));
    /* husk før :num — ruteren tar første treff. */
    when("/kjerne", "/kjerne", () => setView(() => V.kjerne.render()));
    when("/kjerne", "/kjerne/husk", () => setView(() => V.kjerne.renderHusk()));
    when("/kjerne", "/kjerne/:num", (p) => setView(() => V.kjerne.renderDel(p.num)));
    if (S.account) R.on("/konto", () => setView(() => S.account.render()));
    UTV.forEach((u) => (u.ruter || []).forEach((r) => R.on(r.path, (p, q) => setView(() => r.render(p, q)))));
    /* Også gamle lenker til #/progress havner her. Fremdrift-siden ble fjernet
       28. september 2026: fremdriften vises inne i hver modul. */
    R.setNotFound(() => (flytApp() ? S.router.navigate("#/flyt") : setView(() => V.dashboard.render())));
  }
  function init() {
    buildShell(); routes();
    S.store.subscribe(S.u.debounce(updateNav, 150));
    if (S.account) S.account.mountSidebar(document.getElementById("account-slot"));
    S.router.start();
    if (flytApp()) document.title = "Flyt · " + (sub().short || sub().name || "");
    startet = true;
  }
  S.hasModule = has;   // visningene bruker denne så de ikke lenker til moduler faget har av
  S.app = { init, refresh, navigate: (r) => S.router.navigate(r) };
})(window.EDU);

/* ---------------- innholdslaster: fag -> datafiler -> pensum -> oppgaver ---------------- */
(function (S) {
  let SUB = null;
  /* Byggnummeret fra script-taggene i index.html. Bufferen MÅ nøkles på det:
     uten versjon i nøkkelen ble den parsede manualen liggende for alltid, og en
     telefon som lastet appen mens pensum var halvferdig, viste den halvferdige
     versjonen i det uendelige. ?v=N buster JS-filene, ikke localStorage. */
  const BYGG = (function () {
    const m = [...document.querySelectorAll("script[src]")]
      .map((s) => (s.getAttribute("src") || "").match(/\?v=(\d+)/)).find(Boolean);
    return m ? m[1] : "0";
  })();
  /* Private fag lastes opp uten nytt byggnummer, så de har sin egen versjon
     (satt av tools/last-opp-privat.py) i nøkkelen. */
  const manKey = () => "edu." + SUB.id + ".manual.b" + BYGG + (SUB.versjon ? ".v" + SUB.versjon : "");
  const probKey = () => "edu." + SUB.id + ".problems.b" + BYGG + (SUB.versjon ? ".v" + SUB.versjon : "");
  /* Pensumbufferen ligger i IndexedDB, ikke localStorage. Den parsede manualen
     tar 0,4 til 1,6 MB per fag, og med fire fag fylte bufrene localStorage
     (rundt 5 MB per nettsted). Da feilet alle andre skrivinger der stille:
     innloggingen fikk ikke lagret den fornyede nøkkelen, så du ble logget ut ved
     hvert fagbytte, og fremdriften ble ikke lagret lokalt. Uten IndexedDB (privat
     surfing i enkelte nettlesere) parses pensum på nytt hver gang. */
  let idbÅpen = null;
  function idb() {
    if (!idbÅpen) idbÅpen = new Promise((ok, feil) => {
      const r = indexedDB.open("edu-buffer", 1);
      r.onupgradeneeded = () => r.result.createObjectStore("b");
      r.onsuccess = () => ok(r.result); r.onerror = () => feil(r.error);
    });
    return idbÅpen;
  }
  async function idbKjør(modus, fn) {
    const db = await idb();
    return new Promise((ok, feil) => {
      const tx = db.transaction("b", modus), req = fn(tx.objectStore("b"));
      tx.oncomplete = () => ok(req ? req.result : undefined); tx.onerror = tx.onabort = () => feil(tx.error);
    });
  }
  const idbGet = (k) => idbKjør("readonly", (b) => b.get(k)).catch(() => null);
  const idbSet = (k, v) => idbKjør("readwrite", (b) => b.put(v, k)).catch(() => {});
  const idbDel = (k) => idbKjør("readwrite", (b) => b.delete(k)).catch(() => {});
  const idbNøkler = () => idbKjør("readonly", (b) => b.getAllKeys()).catch(() => []);
  /* Rydd bort buffere fra tidligere bygg, ellers ligger det én kopi av hvert
     pensum per bygg. Gamle buffere i localStorage slettes for alle fag: de er
     flyttet til IndexedDB, og plassen trengs til innlogging og fremdrift. */
  async function ryddGamleBuffere() {
    const behold = [manKey(), probKey()];
    const mønster = new RegExp("^edu\\." + SUB.id + "\\.(manual|problems)\\.");
    try {
      Object.keys(localStorage).forEach((k) => {
        if (/^edu\.[^.]+\.(manual|problems)\./.test(k) && behold.indexOf(k) === -1) localStorage.removeItem(k);
      });
    } catch (e) {}
    for (const k of await idbNøkler()) if (mønster.test(k) && behold.indexOf(k) === -1) await idbDel(k);
  }
  /* nøklene het "sam3.*" før fag-velgeren; les dem én gang så ingenting må parses på nytt */
  /* Nøklene het "sam3.*" før fag-velgeren. De migreres én gang og slettes så —
     uten slettingen ville de servert utdatert pensum ved hver senere endring. */
  const legacy = (k) => (SUB && SUB.id === "sam3" ? { man: "sam3.manual.v1", prob: "sam3.problems.v1" }[k] : null);

  function setSplash(html) { const sp = S.picker.ensureSplash(); const c = sp.querySelector(".splash-card"); c.classList.remove("wide"); c.innerHTML = html; }
  function status(html) {
    const s = SUB || {};
    setSplash(`<div class="splash-logo">${S.picker.merke(s)}</div><h2 style="font-size:22px;font-weight:700;">${s.name || "Læring"}</h2><div id="splash-body">${html}</div>`);
  }
  function hideSplash() { const s = document.getElementById("splash"); if (s) s.remove(); }
  function lsGet(key) { try { const c = localStorage.getItem(key); return c ? JSON.parse(c) : null; } catch (e) { return null; } }
  /* Bufferen: IndexedDB først. En buffer som fortsatt ligger i localStorage under
     samme nøkkel eller en gammel nøkkel, flyttes over og slettes der. */
  async function cached(key, legacyKey) {
    const d = await idbGet(key); if (d) return d;
    for (const k of [key, legacyKey]) {
      const old = k ? lsGet(k) : null;
      if (old) { await idbSet(key, old); try { localStorage.removeItem(k); } catch (e) {} return old; }
    }
    return null;
  }

  async function loadProblems() {
    const c = await cached(probKey(), legacy("prob"));
    if (c && c.length) { S.bootProblems(c); return; }
    for (const url of (SUB.problems && SUB.problems.candidates) || []) {
      try {
        const r = await fetch(url, { cache: "no-store" });
        if (r && r.ok) { const t = await r.text(); if (t.indexOf('class="doc"') > -1) { const parsed = S.parseProblems(t); if (parsed.length) { S.bootProblems(parsed); idbSet(probKey(), parsed); return; } } }
      } catch (e) {}
    }
    S.bootProblems([]);
  }
  function looksLikeManual(t) { return t && (t.indexOf('id="k0"') > -1 || t.indexOf('class="chap"') > -1); }
  async function tryFetch() {
    for (const url of (SUB.manual && SUB.manual.candidates) || []) {
      try { const r = await fetch(url, { cache: "no-store" }); if (r && r.ok) { const t = await r.text(); if (looksLikeManual(t)) { const d = S.parseManual(t); if (d.curriculum.length) return d; } } } catch (e) {}
    }
    return null;
  }
  async function finish(d) {
    S.bootData(d.curriculum, d.reference);
    await loadProblems();
    if (S.account) { try { await S.account.start(); } catch (e) { console.warn("kontosynk utilgjengelig:", e); } }
    hideSplash(); S.app.init();
  }
  function readFile(file) {
    status('<div class="spinner"></div><p class="muted">Leser og parser pensum…</p>');
    const fr = new FileReader();
    fr.onload = () => { try { const d = S.parseManual(fr.result); if (!d.curriculum.length) throw new Error("tom"); idbSet(manKey(), d); finish(d); } catch (e) { status('<p class="muted">Klarte ikke å lese filen. Er det riktig pensum-HTML?</p>'); setTimeout(showFilePicker, 1400); } };
    fr.onerror = () => { status('<p class="muted">Kunne ikke lese filen.</p>'); setTimeout(showFilePicker, 1200); };
    fr.readAsText(file, "utf-8");
  }
  function showFilePicker() {
    const label = (SUB.manual && SUB.manual.label) || "pensumfilen";
    const hint = (SUB.manual && SUB.manual.hint) || "innholdet lastes inn og lagres lokalt";
    status('<p class="muted" style="margin-bottom:6px">Fant ikke pensum automatisk.</p>'
      + `<p class="tiny muted" style="margin:0 0 4px">Velg <b>${label}</b> — ${hint}.</p>`
      + '<div class="drop" id="drop"><input type="file" id="mfile" accept=".html,text/html" style="display:none">'
      + '<button class="btn primary lg" id="pickbtn">Velg pensumfil…</button>'
      + '<p class="tiny muted" style="margin-top:12px">…eller dra filen hit</p></div>'
      + '<p class="tiny muted" style="margin-top:14px">Tips: kjør <code>python3 tools/serve.py</code> for å slippe dette steget.</p>');
    const input = document.getElementById("mfile"); const drop = document.getElementById("drop"); const btn = document.getElementById("pickbtn");
    btn.onclick = () => input.click();
    input.onchange = () => { if (input.files[0]) readFile(input.files[0]); };
    ["dragover", "dragenter"].forEach((ev) => drop.addEventListener(ev, (e) => { e.preventDefault(); drop.classList.add("over"); }));
    ["dragleave"].forEach((ev) => drop.addEventListener(ev, (e) => { e.preventDefault(); drop.classList.remove("over"); }));
    drop.addEventListener("drop", (e) => { e.preventDefault(); drop.classList.remove("over"); const f = e.dataTransfer.files[0]; if (f) readFile(f); });
  }

  /* Tømmer bufret pensum/oppgaver for gjeldende fag (knappen på Konto). */
  S.clearContentCache = function () {
    [manKey(), probKey(), legacy("man"), legacy("prob")].forEach((k) => { if (k) { try { localStorage.removeItem(k); } catch (e) {} idbDel(k); } });
  };

  async function boot() {
    /* Private fag (js/privat.js) må finnes i registeret før faget velges, ellers
       blir et husket privat fag ikke funnet. */
    if (S.privat) { try { await S.privat.vent(8000); } catch (e) {} }
    const sub = S.picker.resolve();
    if (!sub) { S.picker.show(); return; }        // ingen fag valgt ennå — vis velgeren
    SUB = sub; window.EDU_SUBJECT = sub;
    S.picker.applyTheme(sub);
    S.store.open(sub.id);

    status('<div class="spinner"></div><p class="muted">Laster faginnhold…</p>');
    try { await S.picker.loadScripts(sub.scripts); }
    catch (e) { status(`<p class="muted">${e.message}</p><p class="tiny muted">Sjekk stiene i <code>js/subjects.js</code>.</p>`); return; }
    /* Private utvidelser registrerer menyvalg og ruter, så de må lastes før appen tegnes. */
    if (S.privat && S.privat.lastUtvidelser) { try { await S.privat.lastUtvidelser(); } catch (e) {} }

    await ryddGamleBuffere();
    const c = await cached(manKey(), legacy("man"));
    if (c && c.curriculum && c.curriculum.length) { try { await finish(c); return; } catch (e) { console.error(e); } }
    let fetched = null; try { fetched = await tryFetch(); } catch (e) {}
    if (fetched) { await idbSet(manKey(), fetched); await finish(fetched); return; }
    showFilePicker();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(window.EDU);
