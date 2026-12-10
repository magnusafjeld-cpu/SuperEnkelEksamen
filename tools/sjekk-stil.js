#!/usr/bin/env node
/* Stilkontroll for spørsmålene i Flyt (10. desember 2026).

   Måler hvert spørsmål med stil 1–3 mot stilprofilen i
   docs/fie459-eksempelstil-spek.md (foreleserens åtte eksempler) og lister
   begreper med for få eksamenslike spørsmål.

     stil 1  sant/usant og ja/nei: spørsmålet ≤ 24 ord (sant/usant-påstander ≤ 35, advarsel)
     stil 2  kort flervalg: spørsmålet ≤ 22 ord, alternativene ≤ 9 ord, høyst ett ≤ 14
     stil 3  del III-stil: spørsmålet ≤ 45 ord, alternativene ≤ 12 ord, høyst ett ≤ 18

   Feil (stopper): for lange spørsmål og alternativer, tankestrek, feil antall
   alternativer, absolutter (always, only, never …) i to eller flere gale
   alternativer og ikke i fasiten, og henvisninger til kurset («lecture 1»,
   «the slide», «on DNB's slide»).
   Advarsel: fasiten lengst med tre ord eller mer, eller lengst i mer enn 30 %
   av flervalgene i et tema.

   Dekning: med feltet «begrep» telles spørsmål per begrep. Et begrep trenger
   minst tre eksamenslike spørsmål, og minst ett flervalg (stil 2 eller 3).

   Bruk:  node tools/sjekk-stil.js fie459
          node tools/sjekk-stil.js fie459 --fil fag/fie459/_trening/_utkast-flyt_d.js
          node tools/sjekk-stil.js fie459 --temaer obligasjoner,bank --dekning
*/
const fs = require("fs"), path = require("path");
const ROT = path.join(__dirname, "..");
const args = process.argv.slice(2);
const fag = args[0];
if (!fag) { console.log("Bruk: node tools/sjekk-stil.js <fag> [--fil <utkast.js>] [--temaer a,b] [--dekning]"); process.exit(1); }
const arg = (n) => { const i = args.indexOf(n); return i > -1 ? args[i + 1] : null; };
const fil = arg("--fil") ? path.resolve(ROT, arg("--fil")) : path.join(ROT, "fag", fag, "trening.js");
const temaFilter = arg("--temaer") ? new Set(arg("--temaer").split(",")) : null;
const visDekning = args.includes("--dekning");

global.window = {};
require(fil);
const T = window.EDU_DATA.trening;
const ren = (h) => String(h || "").replace(/<[^>]+>/g, " ").replace(/&[a-z]+;/g, " ").replace(/\s+/g, " ").trim();
const ord = (h) => { const t = ren(h); return t ? t.split(" ").length : 0; };
const ABS = /\b(always|only|never|all|none|must|every|entirely|solely|completely|exclusively)\b/i;
const KURS = /\b(lectures?|lecture's|lecturers?|lecturer's|slides?|slide's|guest lectures?|guest speakers?|in class|the course|the manual|the speaker)\b|\b(PwC|DNB|Fondsfinans|Heidelberg(?: Materials)?|Folketrygdfondet|Brooks)'s (slide|chart|figure|table|list|presentation|example)|\b(shown|presented|listed|described) by (PwC|DNB|Fondsfinans|Heidelberg|Folketrygdfondet|Brooks)\b/i;
const GRENSE = {
  1: { q: 24, alt: 9, unntak: 14 },
  2: { q: 22, alt: 9, unntak: 14 },
  3: { q: 45, alt: 12, unntak: 18 },
};

const feil = [], adv = [];
const sp = T.sporsmal.filter((s) => s.stil >= 1 && (!temaFilter || temaFilter.has(s.tema)));
const lengst = {};
sp.forEach((s) => {
  const g = GRENSE[s.stil];
  const n = s.options.length;
  const tf = n === 2;
  const qOrd = ord(s.q);
  if (n !== 2 && n !== 4) feil.push(`${s.id}: ${n} alternativer (skal være 2 eller 4)`);
  if (/[—–]/.test(s.q + s.options.join(" "))) feil.push(`${s.id}: tankestrek`);
  /* Foreleseren viser aldri til kurset («In lecture 1», «on DNB's slide»).
     Forvekslingstesten 10.12 fant dette som det sikreste kjennetegnet på en etterligning. */
  const kurs = ren(s.q + " " + s.options.join(" ")).match(KURS);
  if (kurs) feil.push(`${s.id}: viser til kurset («${kurs[0]}»)`);
  /* Norske anførselstegn i engelske spørsmål avslørte etterligningene i forvekslingstest 2. */
  if (/[«»]/.test(s.q + s.options.join(" "))) feil.push(`${s.id}: norske anførselstegn (bruk “ ”)`);
  const erSant = tf && /^(True|False)$/.test(ren(s.options[0]));
  if (erSant) { if (qOrd > 35) adv.push(`${s.id}: påstanden er ${qOrd} ord (eksemplene: 12–20)`); }
  else if (qOrd > g.q) feil.push(`${s.id}: spørsmålet er ${qOrd} ord (stil ${s.stil}: høyst ${g.q})`);
  if (tf) return;
  const lens = s.options.map(ord);
  const over = lens.filter((l) => l > g.alt);
  if (over.length > 1 || over.some((l) => l > g.unntak)) feil.push(`${s.id}: alternativer på ${lens.join("/")} ord (høyst ${g.alt}, ett unntak opptil ${g.unntak})`);
  const fasit = lens[s.answer], andre = lens.filter((_, i) => i !== s.answer);
  /* Foreleserens eksempel om stress-testing har fasiten lengst med fem ord, så
     dette er en advarsel: det skal være unntaket, ikke regelen. */
  if (fasit >= Math.max(...andre) + 3) adv.push(`${s.id}: fasiten er lengst med ${fasit - Math.max(...andre)} ord`);
  const l = lengst[s.tema] || (lengst[s.tema] = { n: 0, k: 0 }); l.n++; if (fasit > Math.max(...andre)) l.k++;
  const absRett = ABS.test(ren(s.options[s.answer]));
  /* Ett galt alternativ med «all» er foreleserens egen stil («Eliminate all
     externalities»). To eller flere, og ingen i fasiten, røper svaret. */
  const absGale = s.options.filter((o, i) => i !== s.answer && ABS.test(ren(o))).length;
  if (absGale >= 2 && !absRett) feil.push(`${s.id}: absolutte ord i ${absGale} gale alternativer og ikke i fasiten (røper svaret)`);
});
Object.entries(lengst).forEach(([t, l]) => { if (l.n >= 8 && l.k / l.n > 0.3) adv.push(`${t}: fasiten er lengst i ${l.k} av ${l.n} flervalg`); });

/* Dekning per begrep. */
const utenBegrep = sp.filter((s) => !s.begrep).length;
const per = {};
sp.forEach((s) => {
  if (!s.begrep) return;
  const k = s.tema + " · " + s.begrep;
  const d = per[k] || (per[k] = { 1: 0, 2: 0, 3: 0 }); d[s.stil]++;
});
const tynne = Object.entries(per).filter(([, d]) => d[1] + d[2] + d[3] < 3 || d[2] + d[3] < 1);

const telling = [0, 0, 0, 0]; sp.forEach((s) => telling[s.stil]++);
console.log(`${sp.length} eksamenslike spørsmål: ${telling[1]} sant/usant og ja/nei, ${telling[2]} korte flervalg, ${telling[3]} del III-stil`);
if (Object.keys(per).length) console.log(`${Object.keys(per).length} begreper, ${tynne.length} med for få spørsmål, ${utenBegrep} spørsmål uten begrep`);
if (visDekning) tynne.sort().forEach(([k, d]) => console.log(`  TYNT ${k}: stil 1/2/3 = ${d[1]}/${d[2]}/${d[3]}`));
adv.forEach((a) => console.log("ADVARSEL " + a));
feil.forEach((f) => console.log("FEIL " + f));
console.log(feil.length ? `\n${feil.length} feil.` : "\nIngen feil.");
process.exit(feil.length ? 1 : 0);
