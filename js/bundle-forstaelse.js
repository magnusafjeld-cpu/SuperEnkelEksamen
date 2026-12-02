/* ================ FORSTÅELSE — flervalg uten regning (fanen i Eksamenstrening) ================
   Flervalg bare for forståelse: ingen regning, ett spørsmål om gangen, svar med ett trykk.
   Hvert galt alternativ er knyttet til en navngitt misforståelse. Etter svaret ser du om det
   var riktig, hvorfor, og ved feil hvilken misforståelse alternativet avslører og hvordan den
   rettes. Rapporten samler misforståelsene, ikke bare antall riktige. «Vet ikke» teller som
   et hull, ikke som en misforståelse.

   Vises som fanen «Forståelse» i Eksamenstrening (bundle-trening.js kaller render(faner)).
   Dataene lastes først når fanen åpnes: manifest.lazy["/forstaelse"].

   Data: EDU_DATA.forstaelse = { intro, temaer: [{ id, navn, kort }],
           misforstaelser: { id: { navn, fiks } },
           sporsmal: [{ id, tema, q, options[4], answer, why, feil: [null | { m, tekst }] }] }
   Bygget av tools/flett-fs.py fra fag/<fag>/_fs/ (docs/fie402-forstaelse-spek.md).

   Lagring (state.exams):
     "fs:<id>"          { v, r, t }   siste svar: indeks, −1 for «Vet ikke»; r = 1 riktig, 0 ellers
     "forstaelse:okt"   { ids, pos, svar: { id: v }, start, slutt }
     "forstaelse:valg"  { temaer, utvalg }   "alle" | "nye" | "feil"
   ============================================================================ */
window.EDU = window.EDU || {};
(function (S) {
  const { el, frag } = S.u;
  const sh = () => S.views.shared;
  const D = () => (window.EDU_DATA || {}).forstaelse || null;
  const SP = () => (D() || {}).sporsmal || [];
  const TEM = () => (D() || {}).temaer || [];
  const MIS = () => (D() || {}).misforstaelser || {};
  const VET_IKKE = -1;
  const UTVALG = [["alle", "Alle"], ["nye", "Ikke besvart"], ["feil", "Bare feil og «vet ikke»"]];

  /* ---------- lasting ---------- */
  let lasting = null, lastefeil = null;
  const lazyListe = () => (((window.EDU_SUBJECT || {}).lazy) || {})["/forstaelse"] || [];
  const finnes = () => !!D() || lazyListe().length > 0;
  function sikre() {
    if (D() || lasting || !S.picker) return;
    lasting = S.picker.loadScripts(lazyListe())
      .then(() => { lasting = null; S.app.refresh(); })
      .catch((e) => { lasting = null; lastefeil = e; S.app.refresh(); });
  }

  /* ---------- lagring ---------- */
  const ex = () => S.store.get().exams;
  const logg = (id) => ex()["fs:" + id] || null;
  const økt = () => ex()["forstaelse:okt"] || null;
  const valg = () => Object.assign({ temaer: [], utvalg: "alle" }, ex()["forstaelse:valg"] || {});
  function lagreØkt(o) { ex()["forstaelse:okt"] = o; S.store.emit(); }
  function forkast() { delete ex()["forstaelse:okt"]; S.store.emit(); }
  const finn = (id) => SP().find((s) => s.id === id) || null;
  const temaNavn = (id) => (TEM().find((t) => t.id === id) || {}).kort || id;

  /* Misforståelsen et svar avslører (null ved riktig eller «vet ikke»). */
  function misAv(sp, v) { return v == null || v === VET_IKKE || v === sp.answer ? null : ((sp.feil || [])[v] || {}).m || null; }

  /* Misforståelsene i en samling svar, flest først. */
  function samle(par) {
    const m = new Map();
    par.forEach(([sp, v]) => {
      const id = misAv(sp, v);
      if (!id) return;
      if (!m.has(id)) m.set(id, []);
      m.get(id).push(sp);
    });
    return [...m.entries()].sort((a, b) => b[1].length - a[1].length);
  }

  function stokk(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  function start(ids) {
    if (!ids.length) return;
    lagreØkt({ ids: stokk(ids), pos: 0, svar: {}, start: Date.now(), slutt: null });
    S.app.refresh(); window.scrollTo({ top: 0 });
  }
  function utvalgIds(temaer, utvalg) {
    return SP().filter((s) => temaer.includes(s.tema)).filter((s) => {
      const g = logg(s.id);
      return utvalg === "nye" ? !g : utvalg === "feil" ? (g && g.r !== 1) : true;
    }).map((s) => s.id);
  }

  /* ---------- kort: misforståelser ---------- */
  function misKort(liste, tittel, tekst, medKnapp) {
    if (!liste.length) return null;
    const kort = el(".card.pad-lg", { style: { marginBottom: "16px" } });
    kort.appendChild(el("h3", { style: { margin: "0 0 4px", fontSize: "17px" } }, tittel));
    if (tekst) kort.appendChild(el("p.tiny.muted", { style: { margin: "0 0 12px" } }, tekst));
    liste.forEach(([id, sps]) => {
      const m = MIS()[id] || { navn: id, fiks: "" };
      kort.appendChild(el(".fs-mis",
        el(".row", { style: { gap: "8px", alignItems: "baseline" } },
          el("b", m.navn), el(".spacer"), el(".chip.rose", sps.length + (sps.length === 1 ? " gang" : " ganger"))),
        m.fiks ? el("p", { style: { margin: "6px 0 0", fontSize: "14px", lineHeight: 1.5 } }, frag(m.fiks)) : null,
        medKnapp ? el("button.btn.ghost.sm", { style: { marginTop: "8px" }, onclick: () => start(SP().filter((s) => (s.feil || []).some((f) => f && f.m === id)).map((s) => s.id)) },
          "Øv på denne →") : null));
    });
    return kort;
  }

  /* ---------- oppsett ---------- */
  function oppsett(faner) {
    const wrap = el(".fade-in");
    const v = valg();
    let temaer = v.temaer.filter((id) => TEM().some((t) => t.id === id));
    if (!temaer.length) temaer = TEM().map((t) => t.id);
    let utvalg = v.utvalg;
    const sett = SP().filter((s) => logg(s.id)).length;
    wrap.appendChild(sh().pageHead("Eksamenstrening", `Forståelse · ${SP().length} spørsmål`, (D() || {}).intro || ""));
    if (faner) wrap.appendChild(faner);

    /* Det du har vist ved siste svar på hvert spørsmål. */
    const siste = SP().map((s) => [s, (logg(s.id) || {}).v]).filter(([, x]) => x != null);
    const mk = misKort(samle(siste), "Misforståelser du har vist",
      "Fra siste svar på hvert spørsmål. Et riktig svar senere tar det ut av lista.", true);
    if (mk) wrap.appendChild(mk);

    const kort = el(".card.pad-lg");
    const boks = el("div");
    const plan = el("div", { style: { marginTop: "16px" } });
    const oppdater = () => { S.store.setExam("forstaelse:valg", { temaer, utvalg }); tegn(); };
    function tegn() {
      S.u.mount(boks,
        el(".row.wrap", { style: { gap: "8px", alignItems: "baseline", marginBottom: "10px" } },
          el("h3", { style: { margin: 0 } }, "Temaer"), el(".spacer"),
          el("button.btn.ghost.sm", { onclick: () => { temaer = TEM().map((t) => t.id); oppdater(); } }, "Alle"),
          el("button.btn.ghost.sm", { onclick: () => { temaer = []; oppdater(); } }, "Ingen")),
        el(".tr-temaer", ...TEM().map((t) => {
          const på = temaer.includes(t.id);
          const ss = SP().filter((s) => s.tema === t.id);
          const sv = ss.filter((s) => logg(s.id)), rett = sv.filter((s) => logg(s.id).r === 1).length;
          return el("button.tr-tema" + (på ? ".på" : ""), { type: "button", "aria-pressed": String(på),
            onclick: () => { temaer = på ? temaer.filter((x) => x !== t.id) : temaer.concat(t.id); oppdater(); } },
            el("span.tr-tema-navn", t.navn),
            el(".tr-tema-bunn", sv.length ? `${sv.length} av ${ss.length} besvart · ${rett} riktig` : `${ss.length} spørsmål`));
        })),
        el(".nav-section", { style: { paddingLeft: 0, marginTop: "14px" } }, "Utvalg"),
        (() => { const seg = el(".seg"); UTVALG.forEach(([k, l]) => seg.appendChild(el("button" + (utvalg === k ? ".on" : ""), { onclick: () => { utvalg = k; oppdater(); } }, l))); return seg; })());
      const ids = utvalgIds(temaer, utvalg);
      S.u.mount(plan,
        el("p", { style: { margin: "0 0 12px", fontSize: "14.5px" } }, ids.length ? el("b", `${ids.length} spørsmål`) : "Ingen spørsmål i dette utvalget."),
        el("button.btn.primary.lg", { disabled: !ids.length, onclick: () => start(ids) }, "Start →"));
    }
    tegn();
    kort.appendChild(boks); kort.appendChild(plan);
    wrap.appendChild(kort);
    wrap.appendChild(el("p.tiny.muted", { style: { marginTop: "14px" } },
      `Du har svart på ${sett} av ${SP().length}. Tast 1–4 eller A–D for å svare, V for «vet ikke» og Enter for neste.`));
    return wrap;
  }

  /* ---------- runde ---------- */
  function svar(o, sp, v) {
    if (o.svar[sp.id] != null) return;
    const svarene = Object.assign({}, o.svar, { [sp.id]: v });
    S.store.setExam("fs:" + sp.id, { v, r: v === sp.answer ? 1 : 0, t: Date.now() });
    lagreØkt(Object.assign({}, o, { svar: svarene }));
    S.app.refresh();
  }
  function neste(o) {
    const pos = o.pos + 1;
    lagreØkt(Object.assign({}, o, pos >= o.ids.length ? { slutt: Date.now() } : { pos }));
    S.app.refresh(); window.scrollTo({ top: 0 });
  }
  function runde(faner) {
    const o = økt();
    const sp = finn(o.ids[o.pos]);
    if (!sp) { neste(o); return el("div"); }
    const v = o.svar[sp.id];
    const besvart = v != null;
    const wrap = el(".fade-in.quiz-card");
    if (faner) wrap.appendChild(faner);
    const prog = el(".q-progress");
    o.ids.forEach((id, i) => prog.appendChild(el("span" + (i < o.pos || (i === o.pos && besvart) ? ".done" : i === o.pos ? ".cur" : ""))));
    wrap.appendChild(el(".row", { style: { gap: "10px", alignItems: "center", marginBottom: "6px" } },
      el(".chip.slate", temaNavn(sp.tema)), el(".spacer"),
      el(".tiny.muted", `${o.pos + 1} av ${o.ids.length}`),
      el("button.btn.ghost.sm", { onclick: () => { lagreØkt(Object.assign({}, o, { slutt: Date.now() })); S.app.refresh(); } }, "Avslutt")));
    wrap.appendChild(prog);
    wrap.appendChild(el(".q-stem.prose", frag(sp.q)));
    sp.options.forEach((txt, i) => {
      let k = "";
      if (besvart) k = i === sp.answer ? ".correct" : i === v ? ".wrong" : ".dim";
      wrap.appendChild(el("button.opt" + k, { disabled: besvart, onclick: () => svar(o, sp, i) },
        el("span.key", "ABCD"[i]), el("span", frag(txt))));
    });
    if (!besvart) wrap.appendChild(el("button.btn.ghost.sm", { style: { marginTop: "2px" }, onclick: () => svar(o, sp, VET_IKKE) }, "Vet ikke"));
    else {
      const rett = v === sp.answer;
      const boks = el(".explain");
      boks.appendChild(el("div", el("b", rett ? "Riktig." : v === VET_IKKE ? "Riktig svar: " + "ABCD"[sp.answer] + "." : "Ikke riktig. Riktig svar er " + "ABCD"[sp.answer] + "."), " ", frag(sp.why)));
      const f = !rett && v !== VET_IKKE ? (sp.feil || [])[v] : null;
      if (f) {
        const m = MIS()[f.m] || {};
        boks.appendChild(el(".fs-avslor",
          el("div", el("b", "Misforståelse: "), m.navn || f.m),
          el("p", { style: { margin: "4px 0 0" } }, frag(f.tekst)),
          m.fiks ? el("p.tiny", { style: { margin: "6px 0 0" } }, el("b", "Husk: "), frag(m.fiks)) : null));
      }
      wrap.appendChild(boks);
      wrap.appendChild(el(".row", { style: { marginTop: "14px" } }, el(".spacer"),
        el("button.btn.primary", { onclick: () => neste(o) }, o.pos + 1 >= o.ids.length ? "Se rapporten →" : "Neste →")));
    }
    return wrap;
  }

  /* ---------- rapport ---------- */
  function rapport(faner) {
    const o = økt();
    const wrap = el(".fade-in");
    const par = o.ids.map((id) => [finn(id), o.svar[id]]).filter(([s, v]) => s && v != null);
    const rett = par.filter(([s, v]) => v === s.answer).length;
    const vi = par.filter(([, v]) => v === VET_IKKE).length;
    wrap.appendChild(sh().pageHead("Eksamenstrening", "Forståelse · rapport",
      `${rett} av ${par.length} riktig` + (vi ? `, ${vi} «vet ikke»` : "") + (par.length < o.ids.length ? ` (${o.ids.length - par.length} ikke besvart)` : "") + "."));
    if (faner) wrap.appendChild(faner);
    const mis = samle(par);
    const mk = misKort(mis, "Det du ikke har forstått ennå", "Hver gal type svar peker på én misforståelse. Les «husk»-linjen, og øv på den med knappen.", true);
    if (mk) wrap.appendChild(mk);
    else if (par.length) wrap.appendChild(el(".card", { style: { marginBottom: "16px" } }, el("b", "Ingen misforståelser i denne runden."), vi ? " Spørsmålene du svarte «vet ikke» på, står under." : ""));

    const tab = el(".card.pad-lg", { style: { marginBottom: "16px" } });
    tab.appendChild(el("h3", { style: { margin: "0 0 10px", fontSize: "17px" } }, "Per tema"));
    TEM().forEach((t) => {
      const p = par.filter(([s]) => s.tema === t.id);
      if (!p.length) return;
      const r = p.filter(([s, v]) => v === s.answer).length;
      tab.appendChild(el(".row", { style: { gap: "10px", padding: "5px 0", borderBottom: "1px solid var(--hairline)" } },
        el("span", t.navn), el(".spacer"), el(r === p.length ? ".chip.green" : r ? ".chip.amber" : ".chip.rose", `${r} av ${p.length}`)));
    });
    wrap.appendChild(tab);

    const hull = par.filter(([s, v]) => v !== s.answer);
    if (hull.length) {
      const d = el("details.card.pad-lg", { style: { marginBottom: "16px" } });
      d.appendChild(el("summary", `Spørsmålene du ikke fikk til (${hull.length})`));
      hull.forEach(([s, v]) => d.appendChild(el(".fs-gjennom",
        el(".tiny.muted", temaNavn(s.tema) + (v === VET_IKKE ? " · vet ikke" : " · du svarte " + "ABCD"[v])),
        el("div.prose", { style: { margin: "4px 0" } }, frag(s.q)),
        el("div", { style: { fontSize: "14px" } }, el("b", "Riktig: " + "ABCD"[s.answer] + ". "), frag(s.options[s.answer])),
        el("p.tiny", { style: { margin: "4px 0 0", lineHeight: 1.5 } }, frag(s.why)))));
      wrap.appendChild(d);
    }
    wrap.appendChild(el(".row.wrap", { style: { gap: "8px" } },
      hull.length ? el("button.btn.primary", { onclick: () => start(hull.map(([s]) => s.id)) }, "Ta disse på nytt →") : null,
      el("button.btn.ghost", { onclick: () => { forkast(); S.app.refresh(); window.scrollTo({ top: 0 }); } }, "Tilbake til oppsettet")));
    return wrap;
  }

  /* ---------- taster ---------- */
  let koblet = false;
  function taster() {
    if (koblet) return;
    koblet = true;
    document.addEventListener("keydown", (e) => {
      if (!/^#\/trening/.test(location.hash || "") || !aktiv()) return;
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const t = e.target;
      if (t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.isContentEditable)) return;
      const o = økt();
      if (!o || o.slutt) return;
      const sp = finn(o.ids[o.pos]);
      if (!sp) return;
      const k = e.key.toLowerCase();
      const i = "1234".indexOf(k) >= 0 ? "1234".indexOf(k) : "abcd".indexOf(k);
      if (o.svar[sp.id] == null) {
        if (i >= 0) { e.preventDefault(); svar(o, sp, i); }
        else if (k === "v") { e.preventDefault(); svar(o, sp, VET_IKKE); }
      } else if (k === "enter") { e.preventDefault(); neste(o); }
    });
  }
  let erAktiv = false;
  const aktiv = () => erAktiv;

  /* Kalles av Eksamenstrening når fanen «Forståelse» er valgt. faner er fanelinjen. */
  function render(faner) {
    erAktiv = true;
    taster();
    if (!D()) {
      sikre();
      if (lastefeil) return sh().empty("⚠️", "Fant ikke spørsmålene", String(lastefeil.message || lastefeil));
      return el(".fade-in", faner || null, el(".card.pad-lg", { style: { textAlign: "center" } }, el(".spinner", { style: { margin: "10px auto 14px" } }), el("p.muted", "Laster spørsmålene …")));
    }
    const o = økt();
    if (o && o.ids && o.ids.length && !o.slutt) return runde(faner);
    if (o && o.ids && o.ids.length && o.slutt) return rapport(faner);
    return oppsett(faner);
  }
  function forlat() { erAktiv = false; }

  S.views.forstaelse = { render, finnes, forlat };
})(window.EDU);
