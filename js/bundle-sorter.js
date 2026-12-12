/* ===================== SORTERING — hint inn, riktig gruppe ut =====================
   Et raskt spill for stoff som lett forveksles (12. desember 2026). Faget gir en liste
   med grupper og hint i EDU_DATA.sorter; spilleren får ett hint om gangen og trykker
   på gruppen det hører til. Bommer kommer igjen etter tre hint. Etter hvert svar vises fagets forklaring
   (tredje ledd i hintet) til spilleren går videre, og klokka står imens. Motoren kjenner ikke
   innholdet. Rekorden lagres med resten av fremdriften, så den synkes. */
window.EDU = window.EDU || {};
window.EDU_DATA = window.EDU_DATA || {};

(function (S) {
  const { el } = S.u;
  const D = () => window.EDU_DATA.sorter || null;
  const finnes = () => { const d = D(); return !!(d && (d.grupper || []).length > 1 && (d.hint || []).length); };
  const MODUS = [["60", "60 sekunder"], ["liv", "Tre liv"], ["alle", "Alle hintene"]];
  const nøkkel = (m) => "sorter:" + m;
  const rekord = (m) => ((S.store.get().exams || {})[nøkkel(m)] || {}).best || 0;

  let modus = "60", økt = null, klokke = null;
  const stokk = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function stopp() { if (klokke) { clearInterval(klokke); klokke = null; } }

  function start() {
    stopp();
    økt = { kø: stokk(D().hint), nå: null, poeng: 0, rekke: 0, best: 0, liv: 3, bom: [], svart: 0, låst: false, valgt: null, slutt: modus === "60" ? S.u.nowTs() + 60000 : 0, ferdig: false, gml: rekord(modus) };
    neste(true);
    if (modus === "60") klokke = setInterval(() => {
      if (!økt || økt.ferdig || !document.querySelector(".sorter-spill")) return stopp();
      if (økt.låst) return;
      if (S.u.nowTs() >= økt.slutt) return ferdig();
      const t = document.querySelector(".sorter-tid"), i = document.querySelector(".sorter-igjen");
      const s = Math.max(0, økt.slutt - S.u.nowTs());
      if (t) t.style.width = (s / 600) + "%";
      if (i) i.textContent = Math.ceil(s / 1000);
    }, 200);
    S.app.refresh();
  }
  function neste(stille) {
    if (!økt.kø.length) { if (modus === "alle") return ferdig(); økt.kø = stokk(D().hint); }
    økt.nå = økt.kø.shift(); økt.låst = false; økt.valgt = null;
    if (!stille) S.app.refresh();
  }
  function velg(g) {
    if (!økt || økt.låst || økt.ferdig) return;
    økt.låst = true; økt.valgt = g; økt.svart++;
    const rett = g === økt.nå[0];
    if (rett) { økt.rekke++; økt.best = Math.max(økt.best, økt.rekke); økt.poeng += 10 + Math.min(økt.rekke - 1, 5) * 2; }
    else { økt.rekke = 0; økt.liv--; økt.bom.push(økt.nå); økt.kø.splice(Math.min(økt.kø.length, 3), 0, økt.nå); }
    økt.lest = S.u.nowTs();                    // klokka står mens forklaringen leses
    S.app.refresh();
  }
  /* Forklaringen står til spilleren går videre, så den rekker å bli lest. */
  function videre() {
    if (!økt || !økt.låst || økt.ferdig) return;
    if (modus === "60") økt.slutt += S.u.nowTs() - økt.lest;
    if (modus === "liv" && økt.liv <= 0) return ferdig();
    neste();
  }
  function ferdig() {
    stopp(); if (!økt || økt.ferdig) return;
    økt.ferdig = true;
    if (økt.poeng > økt.gml) S.store.setExam(nøkkel(modus), { best: økt.poeng, t: S.u.nowTs() });
    S.app.refresh();
  }

  function oppsett(d) {
    const kort = el(".card.pad-lg");
    kort.appendChild(el("div", { style: { fontWeight: 650, marginBottom: "8px" } }, "Velg runde"));
    kort.appendChild(el(".row", { style: { gap: "8px", flexWrap: "wrap" } },
      MODUS.map(([m, navn]) => el("button.btn" + (m === modus ? ".primary" : ""), { onclick: () => { modus = m; S.app.refresh(); } }, navn))));
    kort.appendChild(el("button.btn.primary", { style: { width: "100%", marginTop: "14px", justifyContent: "center" }, onclick: start }, "Start"));
    kort.appendChild(el(".tiny.muted", { style: { marginTop: "12px" } }, "Beste hittil: " + MODUS.map(([m, navn]) => navn.toLowerCase() + " " + rekord(m)).join(" · ")));
    kort.appendChild(el(".tiny.muted", { style: { marginTop: "4px" } }, `${d.hint.length} hint fordelt på ${d.grupper.length} grupper. Tastene 1 til 9 og 0 velger gruppe, Enter går videre.`));
    return kort;
  }
  function spill(d) {
    const wrap = el(".sorter-spill");
    const rute = (tall, tekst, kl) => el(".sorter-rute", el("b" + (kl || ""), String(tall)), el("span", tekst));
    wrap.appendChild(el(".sorter-topp",
      rute(økt.poeng, "poeng"), rute(økt.rekke, "på rad"),
      modus === "60" ? rute(Math.ceil(Math.max(0, økt.slutt - S.u.nowTs()) / 1000), "sekunder", ".sorter-igjen")
        : modus === "liv" ? rute(økt.liv, "liv") : rute(økt.kø.length + 1, "hint igjen")));
    if (modus === "60") wrap.appendChild(el(".sorter-stolpe", el("i.sorter-tid", { style: { width: (Math.max(0, økt.slutt - S.u.nowTs()) / 600) + "%" } })));
    const kort = el(".card", { style: { padding: "16px" } });
    kort.appendChild(el(".sorter-hint", økt.nå[1]));
    const rett = økt.låst && økt.valgt === økt.nå[0];
    kort.appendChild(el(".sorter-valg", d.grupper.map((g, i) =>
      el("button.sorter-knapp" + (økt.låst && g === økt.nå[0] ? ".rett" : økt.låst && g === økt.valgt ? ".feil" : ""),
        { onclick: () => velg(g) }, el("small", String((i + 1) % 10)), g))));
    if (økt.låst) {
      kort.appendChild(el(".sorter-hvorfor" + (rett ? ".rett" : ".feil"),
        el("b", (rett ? "Riktig: " : "Riktig svar: ") + økt.nå[0]), økt.nå[2] ? el("div", økt.nå[2]) : null));
      kort.appendChild(el("button.btn.primary", { style: { width: "100%", marginTop: "10px", justifyContent: "center" }, onclick: videre }, "Neste"));
    }
    wrap.appendChild(kort);
    wrap.appendChild(el(".row", { style: { justifyContent: "center", marginTop: "10px" } }, el("button.btn.ghost.sm", { onclick: ferdig }, "Avslutt")));
    return wrap;
  }
  function resultat() {
    const kort = el(".card.pad-lg");
    kort.appendChild(el("div", { style: { fontSize: "22px", fontWeight: 700 } }, økt.poeng > økt.gml ? `Ny rekord: ${økt.poeng} poeng` : `${økt.poeng} poeng`));
    kort.appendChild(el(".muted", { style: { margin: "6px 0 12px" } }, `${økt.svart} svar, ${økt.svart - økt.bom.length} riktige, lengste rekke ${økt.best}. Forrige beste: ${økt.gml}.`));
    kort.appendChild(el(".row", { style: { gap: "8px", flexWrap: "wrap", marginBottom: "12px" } },
      el("button.btn.primary", { onclick: start }, "Spill igjen"),
      el("button.btn", { onclick: () => { økt = null; S.app.refresh(); } }, "Bytt runde")));
    const unike = []; økt.bom.forEach((x) => { if (!unike.some((y) => y[1] === x[1])) unike.push(x); });
    if (unike.length) {
      kort.appendChild(el("div", { style: { fontWeight: 650, marginBottom: "4px" } }, "Disse bommet du på"));
      unike.forEach((x) => kort.appendChild(el(".task-row", el("div", "•"), el("div", el("b", x[0] + ": "), x[1], x[2] ? el(".tiny.muted", x[2]) : null))));
    } else kort.appendChild(el(".chip.green", "Ingen bom"));
    return kort;
  }

  function render() {
    const d = D();
    /* Ingen inntoning under spillet: siden tegnes på nytt for hvert svar. */
    const wrap = el(økt && !økt.ferdig ? "div" : ".fade-in", { style: { maxWidth: "720px", margin: "0 auto" } });
    if (!finnes()) { wrap.appendChild(el(".card.pad-lg", "Dette faget har ingen sortering.")); return wrap; }
    if (!økt || økt.ferdig) stopp();
    wrap.appendChild(el("h1", { style: { margin: "4px 0 2px" } }, d.tittel || "Sortering"));
    if (d.intro && (!økt || økt.ferdig)) wrap.appendChild(el(".muted", { style: { marginBottom: "14px" } }, d.intro));
    wrap.appendChild(!økt ? oppsett(d) : økt.ferdig ? resultat() : spill(d));
    return wrap;
  }

  document.addEventListener("keydown", (e) => {
    if (!økt || økt.ferdig || !document.querySelector(".sorter-spill") || e.metaKey || e.ctrlKey || e.altKey) return;
    if (økt.låst) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); videre(); } return; }
    if (!/^[0-9]$/.test(e.key)) return;
    const g = D().grupper[e.key === "0" ? 9 : +e.key - 1];
    if (g) { e.preventDefault(); velg(g); }
  });

  S.views.sorter = { render, finnes };
})(window.EDU);
