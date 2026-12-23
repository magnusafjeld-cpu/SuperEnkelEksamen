/* ===================== FAG-VELGER =====================
   Avgjør hvilket fag som skal kjøres, tegner velgeren når intet er valgt, og
   fargelegger skallet etter fagets aksentfarge. Fagbytte går alltid via en full
   sidelasting (?fag=<id>) — da slipper vi å rive ned parsede pensumdata,
   SRS-bunken og indeksene som motoren cacher i minnet. */
window.EDU = window.EDU || {};

(function (S) {
  const CHOICE_KEY = "edu.subject";
  const all = () => window.EDU_SUBJECTS || [];
  const P = () => window.EDU_PLATFORM || { name: "Eksamenstrening", logo: "?", accent: "#2f6bff" };
  /* Byggnummeret står i script-taggen i index.html (js/picker.js?v=N). Vi leser
     det derfra og henger det på fagdataene også, slik at ett tall busts hele
     bufferen. GitHub Pages setter max-age=600 på filene, så uten dette kjører
     telefonen gammel kode i opptil ti minutter etter en push. */
  const BUILD = (() => { try { return new URL(document.currentScript.src).searchParams.get("v") || ""; } catch (e) { return ""; } })();
  const versioned = (src) => (BUILD && src.indexOf("?") < 0 ? src + "?v=" + BUILD : src);

  function stored() { try { return localStorage.getItem(CHOICE_KEY); } catch (e) { return null; } }
  function remember(id) { try { localStorage.setItem(CHOICE_KEY, id); } catch (e) {} }

  /* Fag du ikke har nå, skjules fra velgeren. Listen ligger i nettleseren og
     gjelder denne enheten. Fremdriften i faget røres ikke: et skjult fag ligger
     sammenfoldet nederst og kan åpnes eller hentes fram igjen når som helst. */
  const SKJULT_KEY = "edu.skjulteFag";
  function skjulte() {
    try { const v = JSON.parse(localStorage.getItem(SKJULT_KEY) || "[]"); return Array.isArray(v) ? v : []; } catch (e) { return []; }
  }
  function settSkjult(id, av) {
    const liste = skjulte().filter((x) => x !== id);
    if (av) liste.push(id);
    try { localStorage.setItem(SKJULT_KEY, JSON.stringify(liste)); } catch (e) {}
  }
  const erSkjult = (sub) => skjulte().indexOf(sub.id) >= 0;
  function fromUrl() { try { return new URLSearchParams(location.search).get("fag"); } catch (e) { return null; } }

  /* ?fag=alle tvinger fram velgeren selv om et fag er husket. Uten den fantes
     ingen adresse som gikk til oversikten — bare knappen «Alle fag» nederst i
     sidepanelet — og en bokmerket toppadresse gikk rett inn i sist brukte fag. */
  const vilVelge = () => { const v = fromUrl(); return v === "alle" || v === "velg"; };

  /* Valgt fag, eller null hvis brukeren ennå ikke har valgt. */
  function resolve() {
    if (vilVelge()) return null;
    return window.EDU_SUBJECT_BY_ID(fromUrl()) || window.EDU_SUBJECT_BY_ID(stored()) || null;
  }

  /* Bytt fag: husk valget og last siden på nytt med faget i URL-en. */
  function choose(id) {
    remember(id);
    const url = location.pathname + "?fag=" + encodeURIComponent(id);
    if (fromUrl() === id) location.reload(); else location.replace(url);
  }

  /* Innholdet i logoflisen: fagets tegning (merke), ellers bokstavene. */
  const merkeSvg = (inni, ekstra) => `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48' fill='none' stroke='currentColor' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round' ${ekstra || "aria-hidden='true'"}>${inni}</svg>`;
  const merke = (sub) => (sub && sub.merke ? merkeSvg(sub.merke, `class='fagmerke${sub.merkeBunn ? " hel" : ""}'${sub.merkeBunn ? ` style='background:${sub.merkeBunn}'` : ""} aria-hidden='true'`) : esc((sub && sub.logo) || "?"));

  /* Aksentfarger, tittel og ikon følger faget. */
  function applyTheme(sub) {
    const r = document.documentElement.style;
    if (sub.accent) r.setProperty("--accent", sub.accent);
    if (sub.accent2) r.setProperty("--accent-2", sub.accent2);
    document.documentElement.classList.toggle("symbolhoder", !!sub.symbolhoder);
    if (sub.accentInk) r.setProperty("--accent-ink", sub.accentInk);
    if (sub.accentSoft) r.setProperty("--accent-soft", sub.accentSoft);
    if (sub.accentSoft2) r.setProperty("--accent-soft-2", sub.accentSoft2);
    if (sub.accent) r.setProperty("--shadow-accent", "0 8px 24px " + hexA(sub.accent, 0.22));
    document.title = sub.name + " · " + P().name;
    setFavicon(sub.logo, sub.accent, sub.merke ? "data:image/svg+xml," + encodeURIComponent(
      `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><clipPath id='h'><rect width='100' height='100' rx='24'/></clipPath><g clip-path='url(#h)'><rect width='100' height='100' fill='${sub.merkeBunn || sub.accent}'/>${merkeSvg(sub.merke, sub.merkeBunn ? "width='100' height='100' color='white'" : "x='12' y='12' width='76' height='76' color='white'")}</g></svg>`) : null);
  }
  /* Velgeren har ingen fag ennå, så da er det plattformen som eier tittel og ikon. */
  function applyPlatformTheme() { document.title = P().name; setFavicon(P().logo, P().accent, P().ikon); }
  function setFavicon(logo, accent, ikon) {
    const tc = document.querySelector('meta[name="theme-color"]');
    if (tc) tc.setAttribute("content", "#f5f5f7");
    const fav = document.querySelector('link[rel="icon"]');
    if (fav && ikon) { fav.setAttribute("href", ikon); return; }
    const size = !logo ? 52 : logo.length > 2 ? 30 : logo.length > 1 ? 38 : 52;
    if (fav) fav.setAttribute("href", "data:image/svg+xml," + encodeURIComponent(
      `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='24' fill='${accent || "#2f6bff"}'/><text x='50' y='${size > 40 ? 68 : 62}' font-size='${size}' font-family='Arial' font-weight='bold' fill='white' text-anchor='middle'>${logo || "?"}</text></svg>`));
  }
  function hexA(hex, a) {
    const m = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
    return m ? `rgba(${parseInt(m[1], 16)},${parseInt(m[2], 16)},${parseInt(m[3], 16)},${a})` : `rgba(47,107,255,${a})`;
  }

  /* Laster fagets datafiler i rekkefølge (de skriver til window.EDU_DATA). */
  function loadScripts(list) {
    return (list || []).reduce((chain, src) => chain.then(() => new Promise((res, rej) => {
      const s = document.createElement("script");
      s.src = versioned(src); s.async = false;
      s.onload = res;
      s.onerror = () => rej(new Error("Fant ikke datafilen " + src));
      document.head.appendChild(s);
    })), Promise.resolve());
  }

  /* ---------------- velger-UI ---------------- */
  function card(sub) {
    const b = document.createElement("button");
    b.className = "subject-card";
    b.style.setProperty("--sc", sub.accent || "#2f6bff");
    b.innerHTML =
      `<div class="sc-logo">${merke(sub)}</div>` +
      `<div class="sc-text"><div class="sc-name">${esc(sub.name)}${sub.privat ? ' <span class="sc-privat" title="Bare synlig for deg">Privat</span>' : ""}</div>` +
      `<div class="sc-blurb">${esc(sub.blurb || sub.tagline || "")}</div></div>` +
      `<svg class="sc-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18l6-6-6-6"/></svg>`;
    b.onclick = () => choose(sub.id);
    return b;
  }
  /* I redigeringen er kortet en bryter: trykk for å ta faget med eller skjule det. */
  function velgKort(sub, opts) {
    const b = card(sub);
    const med = !erSkjult(sub);
    b.classList.add("sc-rediger");
    if (!med) b.classList.add("sc-av");
    b.setAttribute("role", "switch");
    b.setAttribute("aria-checked", med ? "true" : "false");
    b.querySelector(".sc-arrow").outerHTML =
      `<span class="sc-bryter">${med ? "Har nå" : "Skjult"}</span>`;
    b.onclick = () => { settSkjult(sub.id, med); show(opts); };
    return b;
  }

  /* Sammenfoldet gruppe under hovedlisten (private og skjulte fag). */
  function gruppe(tittel, fag) {
    const d = document.createElement("details");
    d.className = "picker-privat";
    const sum = document.createElement("summary");
    sum.textContent = tittel + " (" + fag.length + ")";
    d.appendChild(sum);
    const pl = document.createElement("div");
    pl.className = "subject-list";
    fag.forEach((s) => pl.appendChild(card(s)));
    d.appendChild(pl);
    return d;
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }

  /* Tegner velgeren i splash-kortet. Kalles ved oppstart uten valgt fag, og fra
     «Alle fag» i sidepanelet. */
  function show(opts) {
    opts = opts || {};
    /* Logget du inn etter oppstart, kan de private fagene ha kommet til siden. */
    if (S.privat && !opts.privatLastet) {
      const før = S.privat.antall() + S.privat.status().tilstand;
      S.privat.last().then(() => { if (S.privat.antall() + S.privat.status().tilstand !== før && document.getElementById("splash")) show(Object.assign({}, opts, { privatLastet: true })); });
    }
    const splash = ensureSplash();
    const card_ = splash.querySelector(".splash-card");
    card_.innerHTML = "";
    card_.classList.add("wide");

    applyPlatformTheme();
    const head = document.createElement("div");
    head.innerHTML =
      `<div class="picker-brand">${P().ikon ? `<img class="pb-logo" src="${esc(P().ikon)}" alt="">` : `<div class="pb-logo">${esc(P().logo || "?")}</div>`}` +
      `<div><div class="pb-name">${esc(P().name)}</div>` +
      `<div class="pb-tag">${esc(P().tagline || "")}</div></div></div>` +
      `<h2 class="picker-title">Hvilket fag skal du trene på?</h2>` +
      `<p class="picker-sub">Hvert fag har sin egen plan, sine egne oppgaver og sin egen fremdrift.</p>`;
    card_.appendChild(head);

    const list = document.createElement("div");
    list.className = "subject-list";
    card_.appendChild(list);

    if (opts.rediger) {
      /* Alle fag i én liste, de private sist, hver med en bryter. */
      head.querySelector(".picker-title").textContent = "Hvilke fag har du nå?";
      head.querySelector(".picker-sub").textContent =
        "Trykk på et fag for å ta det med eller skjule det. Skjulte fag beholder fremdriften og ligger sammenfoldet nederst. Valget gjelder denne enheten.";
      all().filter((s) => !s.privat).concat(all().filter((s) => s.privat))
        .forEach((s) => list.appendChild(velgKort(s, opts)));
    } else {
      all().filter((s) => !s.privat && !erSkjult(s)).forEach((s) => list.appendChild(card(s)));
      /* De private fagene ligger sammenfoldet under de vanlige, lukket hver gang
         velgeren åpnes, så de ikke synes med mindre du åpner dem selv. */
      const privat = all().filter((s) => s.privat && !erSkjult(s));
      if (privat.length) card_.appendChild(gruppe("Private fag", privat));
      const borte = all().filter(erSkjult);
      if (borte.length) card_.appendChild(gruppe("Skjulte fag", borte));
      if (all().length && !list.children.length) {
        list.innerHTML = `<p class="muted">Alle fagene er skjult. Trykk «Velg fag» under for å hente dem fram.</p>`;
      }
    }

    /* Har du hatt private fag på denne enheten, men er logget ut, sier vi hvorfor
       de mangler. */
    const ps = S.privat ? S.privat.status() : null;
    const linje = !ps ? ""
      : ps.tilstand === "laster" ? "Henter de private fagene dine …"
        : ps.tilstand === "feil" ? "De private fagene kunne ikke hentes: " + ps.melding
          : S.privat.harHatt() && !S.privat.antall() ? "De private fagene dine vises når du er logget inn (Konto i et av fagene)." : "";
    if (linje) {
      const p = document.createElement("p");
      p.className = "tiny muted"; p.style.margin = "10px 0 0";
      p.textContent = linje;
      card_.appendChild(p);
    }

    if (!all().length) {
      list.innerHTML = `<p class="muted">Ingen fag er registrert. Legg til et objekt i <code>js/subjects.js</code>.</p>`;
    }

    const foot = document.createElement("div");
    foot.className = "picker-foot";
    if (all().length) {
      const velg = document.createElement("button");
      velg.className = opts.rediger ? "btn" : "btn ghost";
      velg.textContent = opts.rediger ? "Ferdig" : "Velg fag";
      velg.onclick = () => show(Object.assign({}, opts, { rediger: !opts.rediger }));
      foot.appendChild(velg);
    }
    if (opts.cancel) {
      const back = document.createElement("button");
      back.className = "btn ghost"; back.textContent = "Avbryt";
      back.onclick = () => { card_.classList.remove("wide"); splash.remove(); if (window.EDU_SUBJECT) applyTheme(window.EDU_SUBJECT); };
      foot.appendChild(back);
    }
    card_.appendChild(foot);
    if (S.account && S.account.mountPickerSlot) S.account.mountPickerSlot(foot);
  }

  function ensureSplash() {
    let sp = document.getElementById("splash");
    if (!sp) {
      sp = document.createElement("div"); sp.id = "splash";
      sp.innerHTML = '<div class="splash-card"></div>';
      document.body.appendChild(sp);
    }
    return sp;
  }

  S.picker = { resolve, choose, show, merke, applyTheme, applyPlatformTheme, loadScripts, ensureSplash };
})(window.EDU);
