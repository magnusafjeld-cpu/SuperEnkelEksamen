/* ===================== TEMAOVERSIKTEN: forsiden uten studieplan =====================
   Et fag uten daglig plan (EDU_DATA.plan) kan ha EDU_DATA.temakart i stedet. Da er
   dashbordet en oversikt over temaene, med det samme løpet for hvert av dem:

     Les      delen i kjernepensum
     Hør      podkastkilden i NotebookLM. Du merker selv av når du har hørt den.
     Lær      sjangerstigene som hører til temaet
     Øv       oppgavetypene i Flyt, med hvor mange som sitter

   Siden gir anbefalinger, ikke en timeplan (22. desember 2026): rekkefølgen er
   forslaget, og ingenting er datert eller låst.

   De store oppgavene (23. desember 2026): `lop` er eksamensoppgavene som kommer nesten
   hver gang. De står øverst. Hver av dem har sin egen side på #/lop/<id> med veien
   gjennom den: hør, les, lær, øv bare på de oppgavetypene og ta hele oppgaven med nye
   tall. Under står oppgaven del for del, med oppskriften og en knapp som øver på bare
   den delen. Temaene inni dem står på løpssiden og ikke på forsiden. Et fag uten `lop`
   ser ut som før.

   Utseendet (23. desember 2026): et farget toppfelt med det neste du bør gjøre, ett kort
   per stor oppgave med fagets tegning og en tynn måler per trinn i stedet for bokser.

   Data: EDU_DATA.temakart = { intro?, tegning?: <svg bak toppfeltet>, grupper: [{ id, navn, note? }],
           temaer: [{ id, navn, gruppe, vekt?, kjerne?: <num>, kapittel?: <num>,
                      sjangre?: [<sjanger-id>], typer?: <antall oppgavetyper i Flyt> }],
           eksamen?: { navn, kjerne?: <num> },    raden nederst: kjernedelen om eksamen,
                      hele eksamensoppgaver (/ov) og eksamenssettene (/sett)
           lop?: { navn, note?, kapittel?: <podkasten om alle>, fotnote?,
                   liste: [{ id, navn, poeng?, naar?, intro?, tegning?: <innholdet i en svg på 48 × 48>,
                     steg: [{ les: <kjernedel> } | { laer: <sjanger-id> }],
                     kapittel?: <podkasten om bare denne oppgaven>,
                     runde?: [<spørsmåls-id>]  rett etter podkasten: én oppgave per del, i rekkefølge,
                     oppgaver: [{ id: <oppgave i EDU_DATA.ov>, navn, p, excel? }],
                     deler: [{ navn, poeng?, aar?: [<år>], excel?, slik: <html>,
                               typer: [<oppgavetype>] }] }] } }
   Familiene i Flyt må ha id-er som begynner med «<tema-id>-», så kan statusen leses av
   svarloggen uten å laste hele oppgavebanken.
   Lagring: exams["tk:<tema-id>"] = { hort: 1 | 0, t }. «tk:lop» er podkasten om alle,
            «tk:lop-<id>» podkasten om én av oppgavene
            exams["tk:steg-<steg>"] = { ferdig: 1 | 0, t }  steg i veien du har krysset av selv
            exams["tk:sist"] = { id, t }     løpet du åpnet sist
            exams["ovhel:<oppgave-id>"]      hele oppgaver, skrives av js/bundle-ov.js
   ================================================================================== */
window.EDU = window.EDU || {};
(function (S) {
  const { el, frag, tellord } = S.u;
  const K = () => (window.EDU_DATA || {}).temakart || null;
  const exams = () => S.store.get().exams;
  const finnes = () => !!(K() && (K().temaer || []).length);

  /* ---------- status per tema ---------- */
  const lest = (t) => t.kjerne != null && !!((exams()["kjerne-" + kjerneId(t.kjerne)] || {}).lest);
  function kjerneId(num) { const d = ((window.EDU_DATA || {}).kjerne || []).find((x) => x.num === num); return d ? d.id : "kj" + num; }
  const hørt = (t) => (exams()["tk:" + t.id] || {}).hort === 1;
  const settHørt = (t, på) => S.store.setExam("tk:" + t.id, { hort: på ? 1 : 0, t: S.u.nowTs() });
  const stigen = (g) => (S.views.sjangre ? S.views.sjangre.stigen(g) : (g.steps || []).map((_, i) => i));   // uten de ekstra stegene
  function sjanger(t) {
    const alle = (window.EDU_DATA || {}).sjangre || [];
    const steg = (t.sjangre || []).map((id) => alle.find((g) => g.id === id)).filter(Boolean).flatMap((g) => stigen(g).map((i) => g.steps[i]));
    return { antall: steg.length, rett: steg.filter((s) => (exams()["sg:" + s.id] || {}).v === s.answer).length };
  }
  /* Siste svar per oppgavetype, lest fra svarloggen: «tr:<tema>-<type>-<nn>». Samme regel
     som i Flyt: riktig uten hjelp, gjetting eller usikkerhet teller som at den sitter. */
  function sisteSvar() {
    const siste = {};
    Object.entries(exams()).forEach(([k, g]) => {
      if (k.indexOf("tr:") !== 0 || !g || typeof g !== "object") return;
      const fam = k.slice(3).replace(/-s?\d+$/, "");
      if (!siste[fam] || (g.t || 0) > (siste[fam].t || 0)) siste[fam] = g;
    });
    return siste;
  }
  const sitterDen = (g) => g.s === 1 && !g.h && !g.g && !g.u;
  const temaAv = (type) => ((K().temaer || []).find((x) => type.indexOf(x.id + "-") === 0) || {}).id || null;
  function flytStatus(siste) {
    const ut = {};
    Object.entries(siste).forEach(([fam, g]) => {
      const t = temaAv(fam);
      if (!t) return;
      const x = ut[t] || (ut[t] = { sett: 0, sitter: 0, bom: 0 });
      x.sett++;
      if (sitterDen(g)) x.sitter++; else if (g.s !== 1) x.bom++;
    });
    return ut;
  }

  /* ---------- de store oppgavene ---------- */
  const LOP = () => (K() || {}).lop || null;
  const TALLORD = ["", "", "begge", "alle tre", "alle fire", "alle fem", "alle seks"];
  const alleOrd = () => TALLORD[alleLøp().length] || "alle " + alleLøp().length;
  const alleLøp = () => (LOP() || {}).liste || [];
  const finnLøp = (id) => alleLøp().find((l) => l.id === id) || null;
  const typerI = (l) => [...new Set((l.deler || []).flatMap((d) => d.typer || []))];
  function typeTall(typer, siste) {
    const t = { antall: typer.length, sett: 0, sitter: 0, bom: 0 };
    typer.forEach((x) => { const g = siste[x]; if (!g) return; t.sett++; if (sitterDen(g)) t.sitter++; else if (g.s !== 1) t.bom++; });
    return t;
  }
  const typeAv = (id) => id.replace(/-s?\d+$/, "");
  /* Runden rett etter podkasten. Avbrutt midtveis tar den bare det du ikke har prøvd; er alt
     prøvd, går den fra start med nye tall. */
  function rundePlan(l) {
    const siste = sisteSvar(), igjen = (l.runde || []).filter((x) => !siste[typeAv(x)]);
    return igjen.length ? igjen : l.runde || null;
  }
  /* Utvalget i Flyt for #/flyt?lop=<id>[&del=<nr>] og #/flyt?lop=alle. Fokus er
     «tema/oppgavetype», som ellers i Flyt. */
  function utvalg(id, del, runde) {
    const alle = id === "alle" && !!LOP(), l = alle ? null : finnLøp(id);
    if (!alle && !l) return null;
    const d = l && del ? l.deler[Number(del) - 1] || null : null;
    const typer = d ? d.typer : alle ? alleLøp().flatMap(typerI) : typerI(l);
    const fokus = [...new Set(typer)].filter(temaAv).map((x) => temaAv(x) + "/" + x);
    return { lop: id, del: d ? Number(del) : null, plan: runde && l && !d ? rundePlan(l) : null, fokus, temaer: [...new Set(fokus.map((k) => k.split("/")[0]))],
      navn: d ? d.navn : alle ? LOP().navn : l.navn, hjem: alle ? LOP().navn : l.navn, href: alle ? "#/" : "#/lop/" + l.id };
  }
  /* Podkasten til oppgaven: dens egen når den finnes, ellers den om alle. */
  const podkastFor = (l) => (l.kapittel != null ? { id: "lop-" + l.id, kapittel: l.kapittel } : { id: "lop", kapittel: LOP().kapittel });
  const helLogg = (id) => { const g = exams()["ovhel:" + id]; return g && g.n ? g : null; };
  const poeng = (x) => String(Math.round(x * 2) / 2).replace(".", ",");
  const godHel = (id) => { const g = helLogg(id); return !!g && g.p >= 0.8 * g.maks; };
  const kjerneNavn = (n) => (((window.EDU_DATA || {}).kjerne || []).find((x) => x.num === n) || {}).title || "del " + n;
  const sjangerNavn = (id) => (((window.EDU_DATA || {}).sjangre || []).find((x) => x.id === id) || {}).title || id;
  function sjangerLenke(id) {
    const g = ((window.EDU_DATA || {}).sjangre || []).find((x) => x.id === id);
    const rekke = g ? stigen(g) : [], i = rekke.findIndex((k) => (exams()["sg:" + g.steps[k].id] || {}).v !== g.steps[k].answer);
    return "#/sjangre/" + id + (i > 0 ? "/" + (rekke[i] + 1) : "");
  }
  /* Hvert steg kan krysses av for hånd. Haken flytter bare veien videre: tallene for hva som
     sitter, regnes fortsatt av svarene. Et steg appen selv ser er ferdig, har haken fast. */
  const krysset = (id) => (exams()["tk:steg-" + id] || {}).ferdig === 1;
  const settKrysset = (id, på) => S.store.setExam("tk:steg-" + id, { ferdig: på ? 1 : 0, t: S.u.nowTs() });
  const medKryss = (x, id) => Object.assign(x, { fast: x.ferdig, ferdig: x.ferdig || krysset(id), kryss: (på) => settKrysset(id, på) });
  /* Veien gjennom løpet, steg for steg. Podkasten er med, men er aldri «neste»: den hører
     du på tur. Resten skal ikke vente på den. */
  function veien(l, siste) {
    const ut = [];
    if ((l.kapittel != null || LOP().kapittel != null) && S.hasModule("/notebooklm")) {
      const pod = podkastFor(l), på = hørt(pod);
      ut.push({ type: "hør", tekst: "Hør: podkasten om " + (l.kapittel != null ? "denne oppgaven" : alleOrd()), tall: på ? "hørt" : "på tur", ferdig: på, href: "#/notebooklm?kap=" + pod.kapittel, kryss: (v) => settHørt(pod, v) });
    }
    /* Rett etter podkasten: én oppgave per del, i rekkefølgen podkasten tar dem. Den er
       ferdig når du har svart på alle typene. Hva som sitter, viser «Øv» lenger nede. */
    if ((l.runde || []).length && S.hasModule("/flyt")) {
      const typer = l.runde.map(typeAv), n = typer.filter((x) => siste[x]).length;
      ut.push(medKryss({ type: "runde", tekst: "Rett etter podkasten: én oppgave av hver del", tall: `${n} av ${typer.length} prøvd`, ferdig: n >= typer.length, igang: n > 0, href: `#/flyt?lop=${l.id}&runde=1` }, l.id + "-runde"));
    }
    (l.steg || []).forEach((x) => {
      if (x.les != null && S.hasModule("/kjerne")) {
        const på = lest({ kjerne: x.les });
        ut.push({ type: "les", tekst: "Les: " + kjerneNavn(x.les), tall: på ? "lest" : "kort del", ferdig: på, href: "#/kjerne/" + x.les, kryss: (v) => S.store.setExam("kjerne-" + kjerneId(x.les), { lest: v }) });
      } else if (x.laer && S.hasModule("/sjangre")) {
        const g = sjanger({ sjangre: [x.laer] });
        ut.push(medKryss({ type: "lær", tekst: "Lær: " + sjangerNavn(x.laer), tall: `${g.rett} av ${g.antall} steg`, ferdig: g.antall > 0 && g.rett === g.antall, igang: g.rett > 0, href: sjangerLenke(x.laer) }, "laer-" + x.laer));
      }
    });
    if (S.hasModule("/flyt")) {
      const f = typeTall(typerI(l), siste);
      ut.push(medKryss({ type: "øv", tekst: "Øv: oppgavetypene med nye tall", tall: `${f.sitter} av ${f.antall} sitter`, ferdig: f.sitter >= f.antall, nok: f.sitter >= 0.8 * f.antall, igang: f.sett > 0, href: "#/flyt?lop=" + l.id }, l.id + "-ov"));
    }
    if (S.hasModule("/ov")) (l.oppgaver || []).forEach((o) => {
      const g = helLogg(o.id);
      ut.push(medKryss({ type: "hel", tekst: "Hel oppgave: " + o.navn, excel: o.excel, tall: g ? `sist ${poeng(g.p)} av ${poeng(g.maks)} p` : `${o.p} p`, ferdig: godHel(o.id), igang: !!g, href: `#/ov?lop=${l.id}&oppgave=${o.id}` }, "hel-" + o.id));
    });
    return ut;
  }
  /* Det som bør gjøres nå: første steg som ikke er ferdig. Når fire av fem oppgavetyper
     sitter, er det tid for hele oppgaver. */
  const nesteAv = (vei) => vei.find((x) => x.type !== "hør" && !x.ferdig && !x.nok) || null;
  const nesteI = (l, siste) => nesteAv(veien(l, siste));
  const begynt = (l, siste) => veien(l, siste).some((x) => x.type !== "hør" && (x.ferdig || x.igang));
  /* Løpet du holder på med: det du åpnet sist, så et annet du har begynt på, ellers det
     første som ikke er ferdig. Et løp du bare har tittet på, flytter ikke startknappen. */
  function aktivtLøp(siste) {
    const sist = finnLøp((exams()["tk:sist"] || {}).id), igang = (l) => !!nesteI(l, siste) && begynt(l, siste);
    return (sist && igang(sist) ? sist : null) || alleLøp().find(igang) || alleLøp().find((l) => nesteI(l, siste)) || null;
  }
  function huskLøp(id) {
    const ex = exams();
    if ((ex["tk:sist"] || {}).id === id) return;
    ex["tk:sist"] = { id, t: S.u.nowTs() };
    setTimeout(() => S.store.persist ? S.store.persist() : S.store.emit(), 0);
  }
  /* Fra en kjernedel eller en sjangerstige: løpet den hører til og det neste i det. */
  function videre(steg) {
    const l = alleLøp().find((x) => (x.steg || []).some((y) => (steg.les != null ? y.les === steg.les : y.laer === steg.laer)));
    if (!l) return null;
    const n = nesteI(l, sisteSvar());
    return { navn: l.navn, href: "#/lop/" + l.id, neste: n && { tekst: n.tekst, href: n.href } };
  }

  /* ---------- visningen ---------- */
  const HAKE = "✓";
  /* Ett trinn: navn, tynn måler og tall. Andelen leses av «3 av 12» når den ikke er gitt. */
  function trinn(navn, tekst, ferdig, igang, href, tittel) {
    const m = /^(\d+) av (\d+)/.exec(tekst), andel = ferdig ? 1 : m && +m[2] ? +m[1] / +m[2] : 0;
    return el("a.tk-trinn" + (ferdig ? ".ferdig" : igang ? ".igang" : ""), Object.assign({ href }, tittel ? { title: tittel } : {}),
      el("span.tk-navn", navn), måler(andel), el("span.tk-tall", (ferdig ? HAKE + " " : "") + tekst));
  }
  const måler = (andel) => el("span.tk-maler", { "aria-hidden": "true" }, el("span", { style: { width: Math.round(100 * Math.max(0, Math.min(1, andel))) + "%" } }));
  const tegning = (inni) => el("span.tk-ikon", { html: `<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${inni}</svg>` });
  /* Det fargede feltet øverst, på forsiden og på siden til en stor oppgave. */
  function toppfelt(x) {
    const f = el(".hero.tk-topp"), venstre = el(".tk-topptekst", x.over ? el(".eyebrow", x.over) : null, el("h1", x.navn), x.tekst ? el("p", x.tekst) : null);
    if (x.kunst) f.appendChild(el(".tk-kunst" + (x.liten ? ".liten" : ""), { html: x.kunst, "aria-hidden": "true" }));
    x.knapper.classList.add("hero-cta");
    venstre.appendChild(x.knapper);
    f.appendChild(venstre);
    if (x.tall) f.appendChild(el(".tk-toppmal", el("div", el("b", String(x.tall.sitter)), el("span", " av " + x.tall.antall)), måler(x.tall.sitter / (x.tall.antall || 1)), el("span.tk-toppnavn", x.tall.navn)));
    return f;
  }
  const hørMerke = (t) => el("button.tk-merk", { type: "button", title: hørt(t) ? "Fjern haken" : "Merk som hørt", "aria-pressed": String(hørt(t)),
    onclick: (e) => { e.preventDefault(); e.stopPropagation(); settHørt(t, !hørt(t)); S.app.refresh(); } }, HAKE);
  function stegMerke(x) {
    const tittel = x.fast ? "Ferdig" : x.ferdig ? "Fjern haken" : x.type === "hør" ? "Merk som hørt" : "Merk som ferdig";
    return el("button.tk-merk", { type: "button", title: tittel, "aria-label": tittel + ": " + x.tekst, "aria-pressed": String(!!x.ferdig), "aria-disabled": String(!!x.fast),
      onclick: (e) => { e.preventDefault(); e.stopPropagation(); if (x.fast) return; x.kryss(!x.ferdig); S.app.refresh(); } }, HAKE);
  }
  function hørTrinn(t) {
    const a = trinn("Hør", hørt(t) ? "hørt" : "podkast", hørt(t), false, "#/notebooklm?kap=" + t.kapittel);
    a.appendChild(hørMerke(t));
    return a;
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
      rekke.appendChild(hørTrinn(t));
    }
    if (g.antall && S.hasModule("/sjangre")) rekke.appendChild(trinn("Lær", `${g.rett} av ${g.antall}`, g.rett === g.antall, g.rett > 0, (t.sjangre || []).length === 1 ? "#/sjangre/" + t.sjangre[0] : "#/sjangre", "Steg i sjangertreningen du har fått riktig"));
    if (S.hasModule("/flyt")) rekke.appendChild(trinn("Øv", typer ? `${f.sitter} av ${typer}` : `${f.sitter} sitter`, typer > 0 && f.sitter >= typer, f.sett > 0, "#/flyt?temaer=" + t.id, "Oppgavetyper i Flyt som sitter"));
    r.appendChild(rekke);
    return r;
  }

  /* De store oppgavene: én rad per oppgave. Navnet åpner siden for løpet, trinnene går
     rett til det neste du ikke har gjort. */
  function løpKort(siste) {
    const felt = el(".tk-lop", el(".tk-seksjon", el("h2", LOP().navn), LOP().note ? el("span", LOP().note) : null)), nett = el(".tk-nett");
    felt.appendChild(nett);
    alleLøp().forEach((l) => {
      const vei = veien(l, siste), av = (type) => vei.filter((x) => x.type === type);
      const les = av("les"), lær = av("lær"), øv = av("øv")[0], hel = av("hel");
      const r = el(".card.tk-stor" + (nesteAv(vei) ? "" : ".ferdig"));
      r.appendChild(el("a.tk-hode", { href: "#/lop/" + l.id }, l.tegning ? tegning(l.tegning) : null,
        el("span.tk-tema", el("span.tk-tittel", l.navn), el("span.tk-meta", [l.poeng, l.naar].filter(Boolean).join(" · "))), el("span.tk-pil", { "aria-hidden": "true" }, "→")));
      const rekke = el(".tk-rekke"), gjort = (liste) => liste.filter((x) => x.ferdig).length;
      const mål = (liste) => (liste.find((x) => !x.ferdig) || liste[0]).href;
      if (les.length) rekke.appendChild(trinn("Les", `${gjort(les)} av ${les.length}`, gjort(les) === les.length, gjort(les) > 0, mål(les)));
      if (lær.length) {
        const g = sjanger({ sjangre: (l.steg || []).map((x) => x.laer).filter(Boolean) });
        rekke.appendChild(trinn("Lær", `${g.rett} av ${g.antall}`, g.rett === g.antall, g.rett > 0, mål(lær), "Steg i sjangertreningen du har fått riktig"));
      }
      if (øv) { const f = typeTall(typerI(l), siste); rekke.appendChild(trinn("Øv", `${f.sitter} av ${f.antall}`, øv.fast, øv.igang, øv.href, "Oppgavetypene i denne oppgaven som sitter")); }
      if (hel.length) rekke.appendChild(trinn("Hel oppgave", `${hel.filter((x) => x.igang || x.ferdig).length} av ${hel.length}`, gjort(hel) === hel.length, hel.some((x) => x.igang), "#/ov?lop=" + l.id, "Hele eksamensoppgaver du har tatt, med nye tall hver gang"));
      r.appendChild(rekke);
      nett.appendChild(r);
    });
    /* Podkasten dekker alle. Flyt kan blande dem. */
    const f = typeTall([...new Set(alleLøp().flatMap(typerI))], siste), rekke = el(".tk-rekke");
    if (LOP().kapittel != null && S.hasModule("/notebooklm")) rekke.appendChild(hørTrinn({ id: "lop", kapittel: LOP().kapittel }));
    if (S.hasModule("/flyt")) rekke.appendChild(trinn("Øv", `${f.sitter} av ${f.antall}`, f.sitter >= f.antall, f.sett > 0, "#/flyt?lop=alle", "Oppgavetypene i alle oppgavene, blandet"));
    if (rekke.childNodes.length) felt.appendChild(el(".card.tk-kort.tk-alle", el(".tk-rad", el(".tk-tema", el("span.tk-tittel", "Alle sammen"), el("span.tk-meta", "én podkast og blandet øving")), rekke)));
    return felt;
  }

  const STATUS = { sitter: "sitter", usikker: "usikker", bom: "hull" };
  function delStatus(d, siste) {
    const typer = d.typer || [], f = typeTall(typer, siste);
    if (typer.length !== 1) return { tekst: `${f.sitter} av ${f.antall} sitter`, ferdig: f.sitter >= f.antall };
    const g = siste[typer[0]], st = !g ? null : sitterDen(g) ? "sitter" : g.s === 1 ? "usikker" : "bom";
    return { tekst: st ? STATUS[st] : "ikke sett", ferdig: st === "sitter" };
  }
  /* #/lop/<id>: det neste øverst, så veien, så oppgaven del for del. */
  function renderLop(id) {
    const l = finnLøp(id);
    if (!l) return finnes() ? render() : S.views.dashboard.render();
    huskLøp(l.id);
    const siste = sisteSvar(), vei = veien(l, siste), neste = nesteAv(vei), wrap = el(".fade-in.tk");
    wrap.appendChild(el(".row.wrap", { style: { gap: "10px", marginBottom: "14px" } }, el("a.btn.ghost.sm", { href: "#/" }, "← " + LOP().navn)));

    const øv = vei.find((x) => x.type === "øv"), hel = vei.find((x) => x.type === "hel");
    const f = typeTall(typerI(l), siste);
    wrap.appendChild(toppfelt({ over: [l.poeng, l.naar].filter(Boolean).join(" · "), navn: l.navn, tekst: l.intro,
      liten: true, kunst: l.tegning ? tegning(l.tegning).innerHTML : null, tall: { sitter: f.sitter, antall: f.antall, navn: "oppgavetyper sitter" }, knapper: el(".row.wrap",
      neste ? el("a.btn.primary", { href: neste.type === "hel" ? "#/ov?lop=" + l.id : neste.href }, (neste.type === "hel" ? "Ta en hel oppgave" : neste.type === "runde" ? (neste.igang ? "Fortsett runden etter podkasten" : "Oppgavene etter podkasten") : neste.tekst) + " →") : null,
      øv && (!neste || neste.type !== "øv") ? el("a.btn" + (neste ? ".ghost" : ".primary"), { href: øv.href }, "Øv på denne oppgaven") : null,
      hel && (!neste || neste.type !== "hel") ? el("a.btn.ghost", { href: "#/ov?lop=" + l.id }, "Hel oppgave") : null) }));

    const kort = el(".card.tk-kort", el("h3", { style: { fontSize: "16px", margin: "0 0 10px" } }, "Veien"));
    vei.forEach((x, i) => kort.appendChild(el("a.tk-steg" + (x.ferdig ? ".ferdig" : x === neste ? ".neste" : ""), { href: x.href },
      el("span.tk-nr", x.ferdig ? HAKE : String(i + 1)),
      el("span.tk-stegtekst", x.tekst + (x.excel ? " " : ""), x.excel ? el("span.chip.tk-excel", "Excel") : null),
      el("span.tk-stegtall", x.tall),
      stegMerke(x))));
    wrap.appendChild(kort);

    const del = el(".card.tk-kort", el(".row", el("h3", { style: { fontSize: "16px", margin: 0 } }, "Oppgaven del for del"), el(".spacer"),
      el("span.tiny.muted", tellord((l.deler || []).length, "del", "deler"))));
    (l.deler || []).forEach((d, i) => {
      const st = delStatus(d, siste), slik = el("p.tk-slik", frag(d.slik || ""));
      const tema = (K().temaer || []).find((t) => t.id === temaAv((d.typer || [])[0] || ""));
      if (S.symboler && tema && tema.kjerne != null) try { S.symboler.merk(slik, kjerneId(tema.kjerne)); } catch (e) { /* symbolene er pynt */ }
      del.appendChild(el(".tk-del",
        el(".row.wrap", { style: { gap: "4px 8px", alignItems: "baseline" } }, el("span.tk-tittel", d.navn), d.excel ? el("span.chip.tk-excel", "Excel") : null, el(".spacer"),
          el("span.tiny.muted.tk-delmeta", [d.poeng ? d.poeng + " p" : null, (d.aar || []).join(", ")].filter(Boolean).join(" · "))),
        slik,
        S.hasModule("/flyt") ? el(".row", { style: { gap: "8px", alignItems: "center" } }, el("span.tiny" + (st.ferdig ? ".tk-ok" : ".muted"), (st.ferdig ? HAKE + " " : "") + st.tekst), el(".spacer"),
          el("a.btn.sm", { href: `#/flyt?lop=${l.id}&del=${i + 1}` }, "Øv på dette →")) : null));
    });
    if (LOP().fotnote) del.appendChild(el("p.tiny.muted", { style: { margin: "12px 0 0" } }, LOP().fotnote));
    wrap.appendChild(del);

    /* Temaene oppgaven bygger på, med alt som hører til dem. */
    const ider = [...new Set(typerI(l).map(temaAv).filter(Boolean))], flyt = flytStatus(siste);
    if (ider.length) {
      const hele = el(".card.tk-kort", el(".row", el("h3", { style: { fontSize: "16px", margin: 0 } }, "Hele temaet"), el(".spacer"), el("span.tiny.muted", "også det sjeldne")));
      ider.forEach((tid) => hele.appendChild(rad(K().temaer.find((t) => t.id === tid), flyt)));
      wrap.appendChild(hele);
    }
    return wrap;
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
    const kort = el(".card.tk-kort.tk-eks", el("h3", { style: { fontSize: "16px", margin: "0 0 12px" } }, e.navn || "Eksamen"));
    kort.appendChild(rekke);
    return kort;
  }

  /* Det store valget øverst: fortsett øvingen, eller gå til det neste i løpet du holder
     på med. Uten løp: første tema uten lesing. */
  function start(siste) {
    const o = exams()["trening:flytokt"], k = exams()["trening:kjerneokt"];
    const åpen = (x) => x && x.ids && x.ids.length && !x.slutt;
    const løp = LOP() ? aktivtLøp(siste) : null;
    const neste = LOP() ? null : (K().temaer || []).find((t) => t.kjerne != null && !lest(t));
    const knapper = el(".row.wrap", { style: { gap: "10px" } });
    const legg = (tekst, href, hoved) => knapper.appendChild(el("a.btn" + (hoved ? ".primary" : ".ghost"), { href }, tekst));
    if (åpen(k) && S.hasModule("/kjernesporsmal")) legg("Fortsett " + S.modulnavn("/kjernesporsmal", "Kjernespørsmål").toLowerCase(), "#/kjernesporsmal", true);
    else if (åpen(o) && S.hasModule("/flyt")) { const u = o.lop ? utvalg(o.lop, o.del) : null; legg("Fortsett Flyt" + (u ? ": " + u.navn : ""), "#/flyt", true); }
    if (løp) {
      const i = begynt(løp, siste), n = nesteI(løp, siste);
      legg((i ? "Neste i " : "Begynn med ") + løp.navn, i ? n.href : "#/lop/" + løp.id, !åpen(k) && !åpen(o));
    }
    if (LOP() && !åpen(o) && S.hasModule("/flyt")) legg("Øv på " + alleOrd(), "#/flyt?lop=alle", !løp && !åpen(k));
    if (neste) legg("Les: " + neste.navn, "#/kjerne/" + neste.kjerne, !åpen(k) && !åpen(o));
    if (!åpen(k) && S.hasModule("/kjernesporsmal")) legg(S.modulnavn("/kjernesporsmal", "Kjernespørsmål"), "#/kjernesporsmal", !LOP() && !neste && !åpen(o));
    if (!K().eksamen && S.hasModule("/sett")) legg(S.modulnavn("/sett", "Eksamenssett"), "#/sett");
    return knapper;
  }

  /* Når du er i gang, står det neste steget i toppfeltet i stedet for innledningen. */
  function nesteTekst(siste) {
    const l = LOP() ? aktivtLøp(siste) : null;
    return l && begynt(l, siste) ? `Neste i ${l.navn} · ${nesteI(l, siste).tekst}` : null;
  }

  function render() {
    const wrap = el(".fade-in.tk"), fag = window.EDU_SUBJECT || {}, d = K();
    const temaer = d.temaer || [], siste = sisteSvar(), flyt = flytStatus(siste);
    const f = LOP() ? typeTall([...new Set(alleLøp().flatMap(typerI))], siste) : null;
    wrap.appendChild(toppfelt({ over: fag.tagline || "Oversikt", navn: fag.name || "Temaene", kunst: d.tegning, knapper: start(siste),
      tall: f && { sitter: f.sitter, antall: f.antall, navn: "oppgavetyper sitter i " + LOP().navn.toLowerCase() }, tekst: nesteTekst(siste) || d.intro || "Ta temaene i den rekkefølgen du vil. For hvert tema: les den korte delen, hør podkasten, lær oppgavetypen steg for steg og øv til den sitter." }));
    if (LOP()) wrap.appendChild(løpKort(siste));
    const grupper = (d.grupper || []).length ? d.grupper : [{ id: null, navn: "" }];
    grupper.forEach((gr) => {
      const mine = temaer.filter((t) => gr.id == null || t.gruppe === gr.id);
      if (!mine.length) return;
      const kort = el(".card.tk-kort");
      if (gr.navn) kort.appendChild(el(".row", el("h3", { style: { fontSize: "16px", margin: 0 } }, gr.navn), el(".spacer"), el("span.tiny.muted", gr.note || tellord(mine.length, "tema", "temaer"))));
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

  S.views.temakart = { render, renderLop, finnes, temaerFor, øvMer, utvalg, videre, løp: finnLøp,
    løpValg: () => (LOP() ? { navn: LOP().navn, liste: alleLøp(), alle: alleOrd() } : null) };
})(window.EDU);
