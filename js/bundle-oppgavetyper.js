/* ================ OPPGAVETYPER: de fire delene, forklaring og øvemodus ================
   Alt som kan komme på eksamen, delt i de fire delene av pensum. Hver
   oppgavetype har sin egen side med en forklaring skritt for skritt: slik
   kjenner du den igjen, stegene i rekkefølge, et lite eksempel, fellene og
   setningen du skriver.

   Øvemodus: du velger en oppgavetype og får en case. Appen spør hva du gjør
   først. Du tenker, sjekker steget og sier om du hadde rett. Slik går du videre
   til hele oppgaven er løst. Resultatet lagres og typen merkes som «Kan» (alle
   steg rett) eller «Må øves».

   Sidene: #/oppgavetyper                       forsiden: delene, rangeringen eller øvemodus
           #/oppgavetyper/<del>                 typene i en del
           #/oppgavetyper/<del>/<type>          forklaringen
           #/oppgavetyper/<del>/<type>/ov       øvemodus

   Lagring per type: exams["ot:<typeId>"] = { s: "kan" | "ov" | "", t,
                       ov: { n, r, av, feil: [], t } }
     n = antall gjennomføringer, r = steg rett sist, av = antall steg,
     feil = indeksene du bommet på sist.

   Data: EDU_DATA.oppgavetyper = { intro, kategorier: [{ id, nr, navn, kort,
         typer: [{ id, navn, sanns, teori, signal, kjenn, steg: [[tittel, forklaring]],
                   eks, feller: [], setning, hale, lenker: [{ t, h }],
                   case: { tekst, oppg, steg: [[tittel, utregning]] } }] }] }
   `sanns` er sannsynligheten i prosent. Rangeringen sorterer på den.
   ============================================================================ */
window.EDU = window.EDU || {};
(function (S) {
  const { el, frag, tellord } = S.u;
  const sh = () => S.views.shared;

  const D = () => window.EDU_DATA.oppgavetyper || null;
  const DELER = () => ((D() && D().kategorier) || []).slice().sort((a, b) => (a.nr || 0) - (b.nr || 0));
  const alle = () => DELER().flatMap((k) => (k.typer || []).map((t) => ({ k, t })));
  const finnDel = (id) => DELER().find((k) => k.id === id) || null;
  const sti = (k, t, ov) => `#/oppgavetyper/${k.id}/${t.id}${ov ? "/ov" : ""}`;
  const harCase = (t) => !!(t.case && (t.case.steg || []).length);

  /* ---------- lagring ---------- */
  const nøkkel = (t) => "ot:" + t.id;
  const lagret = (t) => S.store.get().exams[nøkkel(t)] || {};
  const status = (t) => lagret(t).s || "";
  const øvd = (t) => lagret(t).ov || null;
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
  const øvmerke = (t) => {
    const o = øvd(t);
    if (!o) return null;
    return el(".chip" + (o.r === o.av ? ".green" : ".amber"), `Øvd: ${o.r} av ${o.av}`);
  };
  const teorimerke = (t) => (t.teori ? el(".chip.slate", "Teori") : null);
  const prosent = (t) => el("span.ot-pst", `${t.sanns} %`);
  const oppsummering = (typer) => {
    const c = tell(typer);
    return `${tellord(c.n, "type", "typer")} · ${c.kan} kan · ${c.ov} må øves · ${c.n - c.kan - c.ov} ikke merket`;
  };
  const rangert = () => alle().slice().sort((a, b) => (b.t.sanns || 0) - (a.t.sanns || 0));

  /* Fanen på forsiden og filteret i rangeringen gjelder til du bytter dem. */
  let fane = "deler";
  let bareUkjente = false;
  /* Øktene i øvemodus, per type, så en omtegning ikke nullstiller fremdriften. */
  const økter = {};

  /* ---------- forsiden ---------- */
  function delliste() {
    const kort = el(".card.pad-lg", { style: { marginBottom: "18px" } });
    const liste = el(".kap-liste");
    DELER().forEach((k) => {
      const c = tell(k.typer || []);
      liste.appendChild(el(".kap-rad",
        el("span.ot-nr", String(k.nr || "")),
        el("a.kap-radtekst", { href: "#/oppgavetyper/" + k.id, style: { color: "inherit", textDecoration: "none", flex: "1 1 auto" } },
          el(".kap-radnavn", k.navn),
          el(".kap-radtall", `${k.kort} · ${tellord(c.n, "type", "typer")}`)),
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
    const rader = rangert();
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
        el("a.kap-radtekst", { href: sti(r.k, r.t), style: { color: "inherit", textDecoration: "none", flex: "1 1 auto" } },
          el(".kap-radnavn", r.t.navn),
          el(".kap-radtall", `Del ${r.k.nr}: ${r.k.navn}`)),
        el(".kap-radhoyre", teorimerke(r.t), statusmerke(r.t), prosent(r.t))));
    });
    kort.appendChild(liste);
    boks.appendChild(kort);
    boks.appendChild(el("p.tiny.muted", "Prosenten er sannsynligheten for minst én oppgave eller deloppgave av typen. Den bygger på Kurbatovs to eksamener, det som ble sagt i forelesningene og formelarket. Tallene er skjønn."));
    return boks;
  }

  /* Øvemodus: velg en type og løs en case steg for steg. */
  function øvevalg() {
    const boks = el("div");
    boks.appendChild(el("p", { style: { margin: "0 0 14px", maxWidth: "640px", lineHeight: "1.55" } },
      "Velg en oppgavetype. Du får en case og blir spurt hva du gjør først. Tenk gjennom steget, sjekk om du hadde rett og gå videre til hele oppgaven er løst."));
    const neste = rangert().find((r) => harCase(r.t) && !(øvd(r.t) && øvd(r.t).r === øvd(r.t).av));
    if (neste) {
      boks.appendChild(el(".card.pad-lg.ot-forslag", { style: { marginBottom: "18px" } },
        el(".tiny.muted", { style: { marginBottom: "4px" } }, "Mest sannsynlig av dem du ikke har klart uten feil"),
        el(".ot-forslagnavn", neste.t.navn),
        el(".row", { style: { marginTop: "12px", gap: "10px", alignItems: "center", flexWrap: "wrap" } },
          el("a.btn.primary", { href: sti(neste.k, neste.t, true) }, "Start øvingen"),
          el("span.tiny.muted", `${neste.t.sanns} % · Del ${neste.k.nr}`))));
    }
    DELER().forEach((k) => {
      const typer = (k.typer || []).filter(harCase);
      if (!typer.length) return;
      boks.appendChild(el("h3.ot-deltittel", `Del ${k.nr}: ${k.navn}`));
      const kort = el(".card.pad-lg", { style: { marginBottom: "18px" } });
      const liste = el(".kap-liste");
      typer.forEach((t) => {
        liste.appendChild(el(".kap-rad",
          el("a.kap-radtekst", { href: sti(k, t, true), style: { color: "inherit", textDecoration: "none", flex: "1 1 auto" } },
            el(".kap-radnavn", t.navn),
            el(".kap-radtall", `${tellord(t.case.steg.length, "steg", "steg")}${t.teori ? " · teori" : ""}`)),
          el(".kap-radhoyre", øvmerke(t) || el("span.tiny.muted", "Ikke øvd"),
            el("a.btn.sm.primary", { href: sti(k, t, true) }, "Øv"))));
      });
      kort.appendChild(liste);
      boks.appendChild(kort);
    });
    return boks;
  }

  function renderForside() {
    const wrap = el(".fade-in");
    if (!DELER().length) {
      wrap.appendChild(sh().empty("🧭", "Ingen oppgavetyper ennå", "Faget har ikke lagt inn EDU_DATA.oppgavetyper."));
      return wrap;
    }
    wrap.appendChild(sh().pageHead("Eksamen", "Oppgavetyper", D().intro || ""));
    wrap.appendChild(el("p.tiny.muted", { style: { margin: "-6px 0 14px" } }, oppsummering(alle().map((r) => r.t))));
    const seg = el(".seg", { style: { marginBottom: "16px" } });
    [["deler", "De fire delene"], ["rang", "Mest sannsynlig først"], ["ov", "Øvemodus"]].forEach(([id, navn]) =>
      seg.appendChild(el("button" + (fane === id ? ".on" : ""), { type: "button", onclick: () => { fane = id; S.app.refresh(); } }, navn)));
    wrap.appendChild(seg);
    wrap.appendChild(fane === "rang" ? rangering() : fane === "ov" ? øvevalg() : delliste());
    return wrap;
  }

  /* ---------- én del ---------- */
  function renderDel(k) {
    const wrap = el(".fade-in");
    wrap.appendChild(el(".row", { style: { marginBottom: "10px" } },
      el("a.btn.ghost.sm", { href: "#/oppgavetyper" }, "← Oppgavetyper")));
    wrap.appendChild(sh().pageHead(`Del ${k.nr}`, k.navn, k.kort || ""));
    wrap.appendChild(el("p.tiny.muted", { style: { margin: "-6px 0 14px" } }, oppsummering(k.typer || [])));
    const kort = el(".card.pad-lg", { style: { marginBottom: "18px" } });
    const liste = el(".kap-liste");
    (k.typer || []).forEach((t, i) => {
      liste.appendChild(el(".kap-rad",
        el("span.ot-nr", String(i + 1)),
        el("a.kap-radtekst", { href: sti(k, t), style: { color: "inherit", textDecoration: "none", flex: "1 1 auto" } },
          el(".kap-radnavn", t.navn),
          el(".kap-radtall.ot-kjenn", t.kjenn || "")),
        el(".kap-radhoyre", teorimerke(t), statusmerke(t), øvmerke(t), prosent(t),
          harCase(t) ? el("a.btn.sm.ghost", { href: sti(k, t, true) }, "Øv") : null)));
    });
    kort.appendChild(liste);
    wrap.appendChild(kort);

    const i = DELER().indexOf(k);
    const forrige = DELER()[i - 1], neste = DELER()[i + 1];
    wrap.appendChild(el(".row", { style: { marginTop: "18px", gap: "10px", flexWrap: "wrap" } },
      forrige ? el("a.btn.ghost", { href: "#/oppgavetyper/" + forrige.id }, "← " + forrige.navn) : null,
      el(".spacer"),
      neste ? el("a.btn.primary", { href: "#/oppgavetyper/" + neste.id }, neste.navn + " →") : null));
    return wrap;
  }

  /* ---------- forklaringen av én type ---------- */
  const punktliste = (punkter) => el("ul", (punkter || []).map((p) => el("li", frag(p))));
  const stegliste = (steg) => el("ol.ot-steg", (steg || []).map((s) =>
    el("li", el(".ot-stegtittel", frag(s[0])), s[1] ? el(".ot-stegtekst", frag(s[1])) : null)));

  /* Naboene i samme rekkefølge som delene, så du kan gå gjennom alt på rad. */
  function naboer(t) {
    const liste = alle();
    const i = liste.findIndex((r) => r.t === t);
    return { forrige: liste[i - 1] || null, neste: liste[i + 1] || null };
  }

  function renderType(k, t) {
    const wrap = el(".fade-in");
    wrap.appendChild(el(".row", { style: { marginBottom: "10px" } },
      el("a.btn.ghost.sm", { href: "#/oppgavetyper/" + k.id }, `← Del ${k.nr}: ${k.navn}`)));
    wrap.appendChild(sh().pageHead(`Del ${k.nr} · ${t.teori ? "teorioppgave" : "regneoppgave"}`, t.navn, ""));

    const merkeplass = el("span.ot-merkeplass", statusmerke(t));
    wrap.appendChild(el(".row", { style: { margin: "-6px 0 16px", gap: "10px", alignItems: "center", flexWrap: "wrap" } },
      el(".chip.accent", `${t.sanns} % sannsynlig`), merkeplass, øvmerke(t), el(".spacer"),
      harCase(t) ? el("a.btn.primary", { href: sti(k, t, true) }, "Øv på denne") : null));

    const kort = el(".card.ot-kort");
    const kropp = el(".ot-kropp");
    if (t.signal) kropp.appendChild(el("p.tiny.muted", { style: { margin: "0 0 4px" } }, t.signal));
    kropp.appendChild(el("h4", "Slik kjenner du den igjen"));
    kropp.appendChild(el("p", frag(t.kjenn || "")));
    kropp.appendChild(el("h4", "Skritt for skritt"));
    kropp.appendChild(stegliste(t.steg));
    if (t.eks) {
      kropp.appendChild(el("h4", "Lite eksempel"));
      kropp.appendChild(el(".ot-eks", t.eks));
    }
    kropp.appendChild(el("h4", "Fellene"));
    kropp.appendChild(punktliste(t.feller));
    if (t.setning) {
      kropp.appendChild(el("h4", "Setningen du skriver"));
      kropp.appendChild(el(".ot-setning", { lang: "en" }, t.setning));
    }
    if (t.hale) {
      kropp.appendChild(el("h4", "Sannsynlig tilleggsspørsmål"));
      kropp.appendChild(el("p", frag(t.hale)));
    }
    if ((t.lenker || []).length) {
      kropp.appendChild(el("h4", "Hele oppgaver av denne typen"));
      kropp.appendChild(el(".ot-rad", t.lenker.map((o) => el("a.btn.sm.ghost", { href: o.h }, o.t))));
    }

    /* Merkene oppdateres på stedet. */
    const knapper = el(".ot-rad", { style: { marginTop: "20px" } });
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
    wrap.appendChild(kort);

    const n = naboer(t);
    wrap.appendChild(el(".row", { style: { marginTop: "18px", gap: "10px", flexWrap: "wrap" } },
      n.forrige ? el("a.btn.ghost", { href: sti(n.forrige.k, n.forrige.t) }, "← " + n.forrige.t.navn) : null,
      el(".spacer"),
      n.neste ? el("a.btn.ghost", { href: sti(n.neste.k, n.neste.t) }, n.neste.t.navn + " →") : null));
    return wrap;
  }

  /* ---------- øvemodus ---------- */
  function renderØving(k, t) {
    const wrap = el(".fade-in");
    const steg = t.case.steg;
    /* En økt som ble ferdig for en stund siden, starter på nytt når du kommer tilbake. */
    const gammel = økter[t.id];
    if (gammel && gammel.lagret && Date.now() - gammel.ferdigT > 1500) økter[t.id] = null;
    const økt = økter[t.id] || (økter[t.id] = { i: 0, vist: false, svar: [], lagret: false, ferdigT: 0 });

    wrap.appendChild(el(".row", { style: { marginBottom: "10px", gap: "10px" } },
      el("a.btn.ghost.sm", { href: sti(k, t) }, "← Forklaringen"),
      el(".spacer"),
      el("a.btn.ghost.sm", { href: "#/oppgavetyper" }, "Avslutt")));
    wrap.appendChild(sh().pageHead("Øvemodus", t.navn, ""));

    wrap.appendChild(el(".card.ot-case",
      el("h4", "Casen"),
      el(".ot-casetekst", frag(t.case.tekst || "")),
      t.case.oppg ? el(".ot-oppg", el("b", "Oppgaven: "), frag(t.case.oppg)) : null));

    const fremdrift = el(".ot-fremdrift");
    const ferdige = el(".ot-ferdige");
    const scene = el("div");
    wrap.appendChild(fremdrift);
    wrap.appendChild(ferdige);
    wrap.appendChild(scene);

    const ferdigkort = (i) => el(".card.ot-gjort" + (økt.svar[i] ? ".rett" : ".feil"),
      el(".ot-gjorthode",
        el("span.ot-stegnr", String(i + 1)),
        el("span.ot-stegtittel", frag(steg[i][0])),
        el("span.chip" + (økt.svar[i] ? ".green" : ".amber"), økt.svar[i] ? "Rett" : "Bommet")),
      el(".ot-regn", frag(steg[i][1] || "")));

    const rullTil = (node) => setTimeout(() => { if (node && node.scrollIntoView) node.scrollIntoView({ block: "nearest", behavior: "smooth" }); }, 40);

    function fullfør() {
      if (økt.lagret) return;
      økt.lagret = true;
      økt.ferdigT = Date.now();
      const r = økt.svar.filter(Boolean).length;
      const feil = økt.svar.map((s, i) => (s ? -1 : i)).filter((i) => i >= 0);
      const før = øvd(t) || {};
      S.store.setExam(nøkkel(t), {
        ov: { n: (før.n || 0) + 1, r, av: steg.length, feil, t: Date.now() },
        s: r === steg.length ? "kan" : "ov", t: Date.now(),
      });
    }

    function tegn(rull) {
      const ferdig = økt.i >= steg.length;
      fremdrift.replaceChildren(
        el("span.tiny.muted", ferdig ? `Alle ${steg.length} steg er gjennomgått` : `Steg ${økt.i + 1} av ${steg.length}`),
        el(".ot-prikker", steg.map((_, i) => el("span" + (i < økt.i ? (økt.svar[i] ? ".rett" : ".feil") : i === økt.i ? ".nå" : "")))));
      ferdige.replaceChildren(...steg.slice(0, Math.min(økt.i, steg.length)).map((_, i) => ferdigkort(i)));

      if (ferdig) {
        fullfør();
        const r = økt.svar.filter(Boolean).length;
        const bom = økt.svar.map((s, i) => (s ? null : steg[i][0])).filter(Boolean);
        const n = naboer(t);
        const nesteØv = alle().slice(alle().findIndex((x) => x.t === t) + 1).find((x) => harCase(x.t)) || null;
        const kort = el(".card.pad-lg.ot-resultat",
          el(".ot-spm", r === steg.length ? "Du hadde alle stegene." : `Du hadde ${r} av ${steg.length} steg.`),
          el("p", { style: { margin: "6px 0 0" } }, r === steg.length
            ? "Typen er merket som «Kan»."
            : "Typen er merket som «Må øves». Les forklaringen og ta casen en gang til."),
          bom.length ? el("div", { style: { marginTop: "12px" } },
            el(".tiny.muted", { style: { marginBottom: "4px" } }, "Steg du bommet på"),
            el("ul", { style: { margin: 0, paddingLeft: "20px" } }, bom.map((b) => el("li", frag(b))))) : null,
          t.setning ? el("div", { style: { marginTop: "14px" } },
            el(".tiny.muted", { style: { marginBottom: "6px" } }, "Setningen du skriver"),
            el(".ot-setning", { lang: "en" }, t.setning)) : null,
          el(".ot-rad", { style: { marginTop: "16px" } },
            el("button.btn.ghost", { type: "button", onclick: () => { økter[t.id] = null; S.app.refresh(); } }, "Øv en gang til"),
            el("a.btn.ghost", { href: sti(k, t) }, "Les forklaringen"),
            nesteØv ? el("a.btn.primary", { href: sti(nesteØv.k, nesteØv.t, true) }, "Neste: " + nesteØv.t.navn)
              : (n.neste ? null : el("a.btn.primary", { href: "#/oppgavetyper" }, "Til oversikten"))));
        scene.replaceChildren(kort);
        if (rull) rullTil(kort);
        return;
      }

      const i = økt.i;
      const kort = el(".card.pad-lg.ot-aktiv");
      kort.appendChild(el(".tiny.muted", { style: { marginBottom: "6px" } }, `Steg ${i + 1}`));
      /* Casen står øverst på siden. Fra steg 2 kan den også åpnes her, så du
         slipper å rulle opp for å finne tallene. */
      const seCasen = i > 0 ? el("details.ot-secase", el("summary", "Se casen igjen"),
        el(".ot-casetekst", frag(t.case.tekst || "")),
        t.case.oppg ? el(".ot-oppg", el("b", "Oppgaven: "), frag(t.case.oppg)) : null) : null;
      if (!økt.vist) {
        kort.appendChild(el(".ot-spm", i === 0 ? "Hva er det første du gjør?" : i === steg.length - 1 ? "Hva er det siste du gjør?" : "Hva gjør du nå?"));
        kort.appendChild(el("p.tiny.muted", { style: { margin: "6px 0 14px" } }, t.teori
          ? "Tenk gjennom hva du ville skrevet før du sjekker."
          : "Tenk gjennom steget og regn det gjerne ut før du sjekker."));
        kort.appendChild(el("button.btn.primary", { type: "button", onclick: () => { økt.vist = true; tegn(true); } }, "Vis steget"));
        if (seCasen) kort.appendChild(seCasen);
      } else {
        kort.appendChild(el(".ot-stegtittel.stor", frag(steg[i][0])));
        kort.appendChild(el(".ot-regn", frag(steg[i][1] || "")));
        kort.appendChild(el(".ot-rad", { style: { marginTop: "16px", alignItems: "center" } },
          el("span.tiny.muted", "Hadde du rett?"),
          el("button.btn.ot-ja", { type: "button", onclick: () => { økt.svar[i] = 1; økt.i = i + 1; økt.vist = false; tegn(true); } }, "Ja"),
          el("button.btn.ot-nei", { type: "button", onclick: () => { økt.svar[i] = 0; økt.i = i + 1; økt.vist = false; tegn(true); } }, "Nei")));
      }
      scene.replaceChildren(kort);
      if (rull) rullTil(kort);
    }
    tegn(false);
    return wrap;
  }

  function render(delId, typeId, modus) {
    if (delId === undefined) return renderForside();
    const k = finnDel(delId);
    if (!k) return renderForside();
    if (typeId === undefined) return renderDel(k);
    const t = (k.typer || []).find((x) => x.id === typeId);
    if (!t) return renderDel(k);
    return modus === "ov" && harCase(t) ? renderØving(k, t) : renderType(k, t);
  }

  S.views.oppgavetyper = { render, finnes: () => DELER().length > 0 };
})(window.EDU);
