/* ================ OPPGAVETYPER — oppslagsverk over eksamensoppgavene ================
   Alt som kan komme på eksamen, sortert i kategorier. Poenget er å kunne bla
   raskt gjennom for å finne det du ikke kan, eller slå opp hvordan en bestemt
   oppgave løses. Ikke øving i seg selv: hver type lenker til der du øver den.

   Hver type har fire faste deler: slik kjenner du den igjen, stegene i
   rekkefølge, fellene og setningen du skriver i forklaringen. Noen har også et
   lite talleksempel. Du merker hver type som «Kan» eller «Må øves».

   Sidene: #/oppgavetyper (kategoriene, eller alle typene rangert etter
   sannsynlighet), #/oppgavetyper/<kategori> (typene i en kategori) og
   #/oppgavetyper/<kategori>/<type> (samme side med den typen åpnet).

   Lagring per type: exams["ot:<typeId>"] = { s: "kan" | "ov" | "", t }.

   Data: EDU_DATA.oppgavetyper = { intro, kategorier: [{ id, navn, kort,
         typer: [{ id, navn, sanns, signal, kjenn, steg: [], feller: [], eks,
                   setning, ov: [{ t, h }] }] }] }
   `sanns` er sannsynligheten i prosent. Rangeringen sorterer på den.
   ============================================================================ */
window.EDU = window.EDU || {};
(function (S) {
  const { el, frag, tellord } = S.u;
  const sh = () => S.views.shared;

  const D = () => window.EDU_DATA.oppgavetyper || null;
  const KAT = () => (D() && D().kategorier) || [];
  const alle = () => KAT().flatMap((k) => (k.typer || []).map((t) => ({ k, t })));
  const finnKat = (id) => KAT().find((k) => k.id === id) || null;

  /* ---------- lagring ---------- */
  const nøkkel = (t) => "ot:" + t.id;
  const status = (t) => (S.store.get().exams[nøkkel(t)] || {}).s || "";
  /* Et nytt trykk på samme knapp fjerner merket igjen. */
  const settStatus = (t, s) => S.store.setExam(nøkkel(t), { s: status(t) === s ? "" : s, t: Date.now() });
  const tell = (typer) => ({
    n: typer.length,
    kan: typer.filter((t) => status(t) === "kan").length,
    ov: typer.filter((t) => status(t) === "ov").length,
  });

  const statusmerke = (t) => {
    const s = status(t);
    return s === "kan" ? el(".chip.green", el(".dot"), "Kan") : s === "ov" ? el(".chip.amber", el(".dot"), "Må øves") : null;
  };
  const prosent = (t) => el("span.ot-pst", `${t.sanns} %`);
  const oppsummering = (typer) => {
    const c = tell(typer);
    return `${tellord(c.n, "type", "typer")} · ${c.kan} kan · ${c.ov} må øves · ${c.n - c.kan - c.ov} ikke merket`;
  };

  /* Fanen på forsiden og filteret i rangeringen gjelder til du bytter dem. */
  let fane = "emne";
  let bareUkjente = false;

  /* ---------- forsiden ---------- */
  function emneliste() {
    const kort = el(".card.pad-lg", { style: { marginBottom: "18px" } });
    const liste = el(".kap-liste");
    KAT().forEach((k) => {
      const c = tell(k.typer || []);
      const topp = Math.max(0, ...(k.typer || []).map((t) => t.sanns || 0));
      liste.appendChild(el(".kap-rad",
        el("a.kap-radtekst", { href: "#/oppgavetyper/" + k.id, style: { color: "inherit", textDecoration: "none", flex: "1 1 auto" } },
          el(".kap-radnavn", k.navn),
          el(".kap-radtall", `${k.kort} · ${tellord(c.n, "type", "typer")} · høyest ${topp} %`)),
        el(".kap-radhoyre",
          c.ov ? el(".chip.amber", el(".dot"), `${c.ov} må øves`) : null,
          c.kan === c.n && c.n ? el(".chip.green", el(".dot"), "Kan alle") : c.kan ? el(".chip", `${c.kan} av ${c.n} kan`) : null,
          el("a.btn.sm.primary", { href: "#/oppgavetyper/" + k.id }, "Åpne"))));
    });
    kort.appendChild(liste);
    return kort;
  }

  function rangering() {
    const boks = el("div");
    const rader = alle().slice().sort((a, b) => (b.t.sanns || 0) - (a.t.sanns || 0));
    const vis = bareUkjente ? rader.filter((r) => status(r.t) !== "kan") : rader;
    boks.appendChild(el("label.tiny", { style: { display: "inline-flex", gap: "8px", alignItems: "center", margin: "0 0 12px", cursor: "pointer" } },
      el("input", { type: "checkbox", checked: bareUkjente ? "" : null, onchange: (e) => { bareUkjente = e.target.checked; S.app.refresh(); } }),
      "Skjul dem jeg har merket som «Kan»"));
    const kort = el(".card.pad-lg", { style: { marginBottom: "18px" } });
    const liste = el(".kap-liste");
    if (!vis.length) liste.appendChild(el("p.muted", { style: { margin: 0 } }, "Du har merket alle typene som «Kan»."));
    vis.forEach((r) => {
      const nr = rader.indexOf(r) + 1;
      liste.appendChild(el(".kap-rad",
        el("span.ot-nr", String(nr)),
        el("a.kap-radtekst", { href: `#/oppgavetyper/${r.k.id}/${r.t.id}`, style: { color: "inherit", textDecoration: "none", flex: "1 1 auto" } },
          el(".kap-radnavn", r.t.navn),
          el(".kap-radtall", r.k.navn)),
        el(".kap-radhoyre", statusmerke(r.t), prosent(r.t))));
    });
    kort.appendChild(liste);
    boks.appendChild(kort);
    boks.appendChild(el("p.tiny.muted", "Prosenten er sannsynligheten for minst én oppgave eller deloppgave av typen. Den bygger på Kurbatovs to eksamener, det som ble sagt i forelesningene og formelarket. Tallene er skjønn."));
    return boks;
  }

  function renderForside() {
    const wrap = el(".fade-in");
    if (!KAT().length) {
      wrap.appendChild(sh().empty("🧭", "Ingen oppgavetyper ennå", "Faget har ikke lagt inn EDU_DATA.oppgavetyper."));
      return wrap;
    }
    wrap.appendChild(sh().pageHead("Eksamen", "Oppgavetyper", D().intro || ""));
    wrap.appendChild(el("p.tiny.muted", { style: { margin: "-6px 0 14px" } }, oppsummering(alle().map((r) => r.t))));
    const seg = el(".seg", { style: { marginBottom: "16px" } });
    [["emne", "Etter emne"], ["rang", "Mest sannsynlig først"]].forEach(([id, navn]) =>
      seg.appendChild(el("button" + (fane === id ? ".on" : ""), { type: "button", onclick: () => { fane = id; S.app.refresh(); } }, navn)));
    wrap.appendChild(seg);
    wrap.appendChild(fane === "rang" ? rangering() : emneliste());
    return wrap;
  }

  /* ---------- én type ---------- */
  const liste = (tag, punkter) => el(tag, (punkter || []).map((p) => el("li", frag(p))));

  function typekort(k, t, åpen) {
    const kort = el("details.card.ot-type", { id: "ot-" + t.id, open: åpen ? "" : null });
    const merkeplass = el("span.ot-merkeplass", statusmerke(t));
    kort.appendChild(el("summary",
      el("span.ot-navn", t.navn),
      merkeplass,
      prosent(t)));

    const kropp = el(".ot-kropp");
    if (t.signal) kropp.appendChild(el("p.tiny.muted", { style: { margin: "0 0 4px" } }, t.signal));
    kropp.appendChild(el("h4", "Slik kjenner du den igjen"));
    kropp.appendChild(el("p", frag(t.kjenn || "")));
    kropp.appendChild(el("h4", "Stegene"));
    kropp.appendChild(liste("ol", t.steg));
    kropp.appendChild(el("h4", "Fellene"));
    kropp.appendChild(liste("ul", t.feller));
    if (t.eks) {
      kropp.appendChild(el("h4", "Lite eksempel"));
      kropp.appendChild(el(".ot-eks", t.eks));
    }
    if (t.setning) {
      kropp.appendChild(el("h4", "Setningen du skriver"));
      kropp.appendChild(el(".ot-setning", { lang: "en" }, t.setning));
    }
    if ((t.ov || []).length) {
      kropp.appendChild(el("h4", "Øv her"));
      kropp.appendChild(el(".ot-rad", t.ov.map((o) => el("a.btn.sm.ghost", { href: o.h }, o.t))));
    }

    /* Merkene oppdateres på stedet, så kortet blir stående åpent. */
    const knapper = el(".ot-rad", { style: { marginTop: "18px" } });
    const tegn = () => {
      merkeplass.replaceChildren(...[statusmerke(t)].filter(Boolean));
      knapper.replaceChildren(
        el("button.ps-ferdig", { type: "button", "aria-pressed": String(status(t) === "kan"), onclick: () => { settStatus(t, "kan"); tegn(); } },
          el("span.ok"), el("span", "Kan")),
        el("button.ps-ferdig.ot-ov", { type: "button", "aria-pressed": String(status(t) === "ov"), onclick: () => { settStatus(t, "ov"); tegn(); } },
          el("span.ok"), el("span", "Må øves")));
    };
    tegn();
    kropp.appendChild(knapper);
    kort.appendChild(kropp);
    return kort;
  }

  /* ---------- én kategori ---------- */
  function renderKategori(k, typeId) {
    const wrap = el(".fade-in");
    wrap.appendChild(el(".row", { style: { marginBottom: "10px" } },
      el("a.btn.ghost.sm", { href: "#/oppgavetyper" }, "← Oppgavetyper")));
    wrap.appendChild(sh().pageHead("Oppgavetyper", k.navn, k.kort || ""));
    const kort = (k.typer || []).map((t) => typekort(k, t, t.id === typeId));
    const alleÅpne = () => kort.every((d) => d.open);
    const veksle = el("button.btn.sm.ghost", { type: "button" });
    const oppdater = () => { veksle.textContent = alleÅpne() ? "Lukk alle" : "Åpne alle"; };
    veksle.onclick = () => { const åpne = !alleÅpne(); kort.forEach((d) => { d.open = åpne; }); oppdater(); };
    kort.forEach((d) => d.addEventListener("toggle", oppdater));
    oppdater();
    wrap.appendChild(el(".row", { style: { margin: "0 0 14px", gap: "12px", alignItems: "center", flexWrap: "wrap" } },
      el("span.tiny.muted", oppsummering(k.typer || [])), el(".spacer"), veksle));
    kort.forEach((d) => wrap.appendChild(d));

    /* Naboene, så du kan gå gjennom alt uten å gå tilbake til lista. */
    const i = KAT().indexOf(k);
    const forrige = KAT()[i - 1], neste = KAT()[i + 1];
    wrap.appendChild(el(".row", { style: { marginTop: "18px", gap: "10px", flexWrap: "wrap" } },
      forrige ? el("a.btn.ghost", { href: "#/oppgavetyper/" + forrige.id }, "← " + forrige.navn) : null,
      el(".spacer"),
      neste ? el("a.btn.primary", { href: "#/oppgavetyper/" + neste.id }, neste.navn + " →") : null));

    /* Kom du hit fra rangeringen, ruller siden til typen du trykket på. Ved en
       direkte lenke tegnes siden før pensum er ferdig lastet, så rullingen
       prøves én gang til hvis typen fortsatt står utenfor skjermen. */
    if (typeId) {
      const rull = (bareUtenfor) => {
        const mål = document.getElementById("ot-" + typeId);
        if (!mål) return;
        const topp = mål.getBoundingClientRect().top;
        if (!bareUtenfor || topp < 0 || topp > window.innerHeight * 0.6) mål.scrollIntoView({ block: "start", behavior: "auto" });
      };
      setTimeout(() => rull(false), 60);
      setTimeout(() => rull(true), 500);
    }
    return wrap;
  }

  function render(katId, typeId) {
    if (katId === undefined) return renderForside();
    const k = finnKat(katId);
    return k ? renderKategori(k, typeId) : renderForside();
  }

  S.views.oppgavetyper = { render, finnes: () => KAT().length > 0 };
})(window.EDU);
