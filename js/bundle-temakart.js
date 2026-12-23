/* ===================== TEMAOVERSIKTEN: forsiden uten studieplan =====================
   Et fag uten daglig plan (EDU_DATA.plan) kan ha EDU_DATA.temakart i stedet. Da er
   dashbordet en oversikt over temaene, med det samme løpet for hvert av dem:

     Les      delen i kjernepensum
     Hør      podkastkilden i NotebookLM. Du merker selv av når du har hørt den.
     Lær      sjangerstigene som hører til temaet
     Øv       oppgavetypene i Flyt, med hvor mange som sitter

   Siden gir anbefalinger, ikke en timeplan (22. desember 2026): rekkefølgen er
   forslaget, og ingenting er datert eller låst.

   Data: EDU_DATA.temakart = { intro?, grupper: [{ id, navn }],
           temaer: [{ id, navn, gruppe, vekt?, kjerne?: <num>, kapittel?: <num>,
                      sjangre?: [<sjanger-id>], typer?: <antall oppgavetyper i Flyt> }],
           eksamen?: { navn, kjerne?: <num> } }   raden nederst: kjernedelen om eksamen,
                      hele eksamensoppgaver (/ov) og eksamenssettene (/sett)
   Familiene i Flyt må ha id-er som begynner med «<tema-id>-», så kan statusen leses av
   svarloggen uten å laste hele oppgavebanken.
   Lagring: exams["tk:<tema-id>"] = { hort: 1 | 0, t }
   ================================================================================== */
window.EDU = window.EDU || {};
(function (S) {
  const { el, tellord } = S.u;
  const sh = () => S.views.shared;
  const K = () => (window.EDU_DATA || {}).temakart || null;
  const exams = () => S.store.get().exams;
  const finnes = () => !!(K() && (K().temaer || []).length);

  /* ---------- status per tema ---------- */
  const lest = (t) => t.kjerne != null && !!((exams()["kjerne-" + kjerneId(t.kjerne)] || {}).lest);
  function kjerneId(num) { const d = ((window.EDU_DATA || {}).kjerne || []).find((x) => x.num === num); return d ? d.id : "kj" + num; }
  const hørt = (t) => (exams()["tk:" + t.id] || {}).hort === 1;
  const settHørt = (t, på) => S.store.setExam("tk:" + t.id, { hort: på ? 1 : 0, t: S.u.nowTs() });
  function sjanger(t) {
    const alle = (window.EDU_DATA || {}).sjangre || [];
    const steg = (t.sjangre || []).map((id) => alle.find((g) => g.id === id)).filter(Boolean).flatMap((g) => g.steps || []);
    return { antall: steg.length, rett: steg.filter((s) => (exams()["sg:" + s.id] || {}).v === s.answer).length };
  }
  /* Siste svar per oppgavetype, lest fra svarloggen: «tr:<tema>-<type>-<nn>». Samme regel
     som i Flyt: riktig uten hjelp, gjetting eller usikkerhet teller som at den sitter. */
  function flytStatus() {
    const siste = {};
    Object.entries(exams()).forEach(([k, g]) => {
      if (k.indexOf("tr:") !== 0 || !g || typeof g !== "object") return;
      const fam = k.slice(3).replace(/-s?\d+$/, "");
      if (!siste[fam] || (g.t || 0) > (siste[fam].t || 0)) siste[fam] = g;
    });
    const ut = {};
    Object.entries(siste).forEach(([fam, g]) => {
      const t = (K().temaer || []).find((x) => fam.indexOf(x.id + "-") === 0);
      if (!t) return;
      const x = ut[t.id] || (ut[t.id] = { sett: 0, sitter: 0, bom: 0 });
      x.sett++;
      if (g.s === 1 && !g.h && !g.g && !g.u) x.sitter++; else if (g.s !== 1) x.bom++;
    });
    return ut;
  }

  /* ---------- visningen ---------- */
  const HAKE = "✓";
  function trinn(navn, tekst, ferdig, igang, href, tittel) {
    return el("a.tk-trinn" + (ferdig ? ".ferdig" : igang ? ".igang" : ""), Object.assign({ href }, tittel ? { title: tittel } : {}),
      el("span.tk-navn", (ferdig ? HAKE + " " : "") + navn), el("span.tk-tall", tekst));
  }
  function rad(t, flyt) {
    const g = sjanger(t), f = flyt[t.id] || { sett: 0, sitter: 0, bom: 0 }, typer = t.typer || 0;
    const alt = lest(t) && (!g.antall || g.rett === g.antall) && typer && f.sitter >= typer;
    const r = el(".tk-rad" + (alt ? ".ferdig" : ""));
    r.appendChild(el(".tk-tema", el("span.tk-tittel", t.navn),
      t.vekt ? el("span.tk-vekt", { title: "Eksamensvekt " + t.vekt + " av 5" }, "●".repeat(t.vekt), el("span", "●".repeat(5 - t.vekt))) : null));
    const rekke = el(".tk-rekke");
    if (t.kjerne != null && S.hasModule("/kjerne")) rekke.appendChild(trinn("Les", lest(t) ? "lest" : "kort del", lest(t), false, "#/kjerne/" + t.kjerne));
    if (t.kapittel != null && S.hasModule("/notebooklm")) {
      const a = trinn("Hør", hørt(t) ? "hørt" : "podkast", hørt(t), false, "#/notebooklm?kap=" + t.kapittel);
      a.appendChild(el("button.tk-merk", { type: "button", title: hørt(t) ? "Fjern haken" : "Merk som hørt", "aria-pressed": String(hørt(t)),
        onclick: (e) => { e.preventDefault(); e.stopPropagation(); settHørt(t, !hørt(t)); S.app.refresh(); } }, HAKE));
      rekke.appendChild(a);
    }
    if (g.antall && S.hasModule("/sjangre")) rekke.appendChild(trinn("Lær", `${g.rett} av ${g.antall}`, g.rett === g.antall, g.rett > 0, (t.sjangre || []).length === 1 ? "#/sjangre/" + t.sjangre[0] : "#/sjangre", "Steg i sjangertreningen du har fått riktig"));
    if (S.hasModule("/flyt")) rekke.appendChild(trinn("Øv", typer ? `${f.sitter} av ${typer}` : `${f.sitter} sitter`, typer > 0 && f.sitter >= typer, f.sett > 0, "#/flyt?temaer=" + t.id, "Oppgavetyper i Flyt som sitter"));
    r.appendChild(rekke);
    return r;
  }

  /* Eksamen selv: hva som kommer, hele oppgaver og settene. */
  function eksamenKort(e) {
    const rekke = el(".tk-rekke");
    if (e.kjerne != null && S.hasModule("/kjerne")) { const t = { kjerne: e.kjerne }; rekke.appendChild(trinn("Les", lest(t) ? "lest" : "på én side", lest(t), false, "#/kjerne/" + e.kjerne)); }
    if (S.hasModule("/ov")) {
      const n = Object.keys(exams()).filter((k) => k.indexOf("ov:ov-") === 0 && (exams()[k] || {}).n).length;
      rekke.appendChild(trinn("Hele oppgaver", n ? tellord(n, "del øvd", "deler øvd") : "nye tall", false, n > 0, "#/ov", S.modulnavn("/ov", "Øv uten stopp")));
    }
    if (S.hasModule("/sett") && S.views.sett) {
      const alle = S.views.sett.alle(), er = (s) => { const x = S.views.sett.status(s.id) || {}; return x.levert || x.gjort; };
      [["Prøveeksamener", (s) => s.kind === "mock"], ["Tidligere", (s) => s.kind !== "mock"]].forEach(([navn, test]) => {
        const mine = alle.filter(test), n = mine.filter(er).length;
        if (mine.length) rekke.appendChild(trinn(navn, `${n} av ${mine.length}`, n === mine.length, n > 0, "#/sett", "Eksamenssett du har tatt"));
      });
    }
    if (!rekke.childNodes.length) return null;
    const kort = el(".card.tk-kort", el("h3", { style: { fontSize: "16px", margin: "0 0 12px" } }, e.navn || "Eksamen"));
    kort.appendChild(rekke);
    return kort;
  }

  /* Det store valget øverst: fortsett øvingen, eller begynn på første tema uten lesing. */
  function start() {
    const o = exams()["trening:flytokt"], k = exams()["trening:kjerneokt"];
    const åpen = (x) => x && x.ids && x.ids.length && !x.slutt;
    const neste = (K().temaer || []).find((t) => t.kjerne != null && !lest(t));
    const knapper = el(".row.wrap", { style: { gap: "10px" } });
    const legg = (tekst, href, hoved) => knapper.appendChild(el("a.btn" + (hoved ? ".primary" : ""), { href }, tekst));
    if (åpen(k) && S.hasModule("/kjernesporsmal")) legg("Fortsett " + S.modulnavn("/kjernesporsmal", "Kjernespørsmål").toLowerCase(), "#/kjernesporsmal", true);
    else if (åpen(o) && S.hasModule("/flyt")) legg("Fortsett Flyt", "#/flyt", true);
    if (neste) legg("Les: " + neste.navn, "#/kjerne/" + neste.kjerne, !åpen(k) && !åpen(o));
    if (!åpen(k) && S.hasModule("/kjernesporsmal")) legg(S.modulnavn("/kjernesporsmal", "Kjernespørsmål"), "#/kjernesporsmal", !neste && !åpen(o));
    if (!K().eksamen && S.hasModule("/sett")) legg(S.modulnavn("/sett", "Eksamenssett"), "#/sett");
    return knapper;
  }

  function render() {
    const wrap = el(".fade-in.tk"), fag = window.EDU_SUBJECT || {}, d = K();
    const temaer = d.temaer || [], flyt = flytStatus();
    wrap.appendChild(sh().pageHead(fag.tagline || "Oversikt", fag.name || "Temaene", d.intro || "Ta temaene i den rekkefølgen du vil. For hvert tema: les den korte delen, hør podkasten, lær oppgavetypen steg for steg og øv til den sitter."));
    wrap.appendChild(el(".card.pad-lg.tk-start", start()));
    const grupper = (d.grupper || []).length ? d.grupper : [{ id: null, navn: "" }];
    grupper.forEach((gr) => {
      const mine = temaer.filter((t) => gr.id == null || t.gruppe === gr.id);
      if (!mine.length) return;
      const kort = el(".card.tk-kort");
      if (gr.navn) kort.appendChild(el(".row", el("h3", { style: { fontSize: "16px", margin: 0 } }, gr.navn), el(".spacer"), el("span.tiny.muted", tellord(mine.length, "tema", "temaer"))));
      mine.forEach((t) => kort.appendChild(rad(t, flyt)));
      wrap.appendChild(kort);
    });
    const eks = d.eksamen ? eksamenKort(d.eksamen) : null;
    if (eks) wrap.appendChild(eks);
    return wrap;
  }

  /* Fra en oppgave til temaene den bygger på (ex.chapters i settene, g.chapters i sjangrene):
     den korte delen og øving med nye tall. Tom liste i fag uten temaoversikt. */
  const temaerFor = (kapitler) => (finnes() ? [...new Set(kapitler || [])].map((n) => K().temaer.find((t) => t.kapittel === n)).filter(Boolean) : []);
  function øvMer(kapitler) {
    const mine = temaerFor(kapitler);
    if (!mine.length) return null;
    return el(".card.tk-kort", { style: { marginTop: "18px" } }, el("h3", { style: { fontSize: "16px", margin: "0 0 10px" } }, "Øv mer på dette"),
      ...mine.map((t) => el(".row.wrap.tk-ovmer", el("span", t.navn), el(".spacer"),
        t.kjerne != null && S.hasModule("/kjerne") ? el("a.btn.ghost.sm", { href: "#/kjerne/" + t.kjerne }, "Les") : null,
        S.hasModule("/flyt") ? el("a.btn.sm", { href: "#/flyt?temaer=" + t.id }, "Øv i Flyt →") : null)));
  }

  S.views.temakart = { render, finnes, temaerFor, øvMer };
})(window.EDU);
