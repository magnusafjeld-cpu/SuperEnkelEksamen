#!/usr/bin/env node
/* Kontrollerer de store oppgavene i temaoversikten (EDU_DATA.temakart.lop, vist av
   js/bundle-temakart.js): at alt løpene peker på, finnes. En id som ikke finnes, gir en
   død lenke eller en oppgavetype som aldri kan «sitte», og ingen av delene feiler høyt.

     node tools/sjekk-lop.js fie400
*/
const fs = require("fs"), path = require("path");
const ROT = path.resolve(__dirname, "..");
const fag = process.argv[2] || "fie400", mappe = path.join(ROT, "fag", fag);
global.window = { EDU_DATA: {} };
["data", "kjerne", "sjangre", "trening", "ov"].forEach((f) => { const x = path.join(mappe, f + ".js"); if (fs.existsSync(x)) require(x); });
const D = window.EDU_DATA, K = D.temakart || {}, L = K.lop;
if (!L) { console.log(`${fag}: ingen løp i temaoversikten`); process.exit(0); }
const feil = [], si = (t) => feil.push(t);

require(path.join(ROT, "js", "subjects.js"));
const S = (window.EDU_SUBJECTS || []).find((x) => x.id === fag) || {};
const kapitler = (S.parts || []).flatMap((p) => p.chapters), kjerne = new Set((D.kjerne || []).map((d) => d.num));
const sjangre = new Set((D.sjangre || []).map((g) => g.id)), oppgaver = new Map(((D.ov || {}).oppgaver || []).map((o) => [o.id, o]));
const bank = new Map();
((D.trening || {}).sporsmal || []).forEach((s) => { const k = s.begrep || s.fam || s.id; if (!bank.has(k)) bank.set(k, { tema: s.tema, del: s.del, kjerne: false, n: 0 }); const x = bank.get(k); x.n++; if (s.kjerne) x.kjerne = true; });

if (L.kapittel != null && !kapitler.includes(L.kapittel)) si(`podkasten om alle peker på kapittel ${L.kapittel}, som ikke står i parts i js/subjects.js`);
const ider = new Set(), temaIder = new Set((K.temaer || []).map((t) => t.id)), alle = new Set();
(L.liste || []).forEach((l) => {
  const hvor = `${l.id}`;
  if (ider.has(l.id)) si(`${hvor}: id brukt to ganger`); ider.add(l.id);
  if (!/^[a-z0-9-]+$/.test(l.id)) si(`${hvor}: id-en må tåle å stå i en lenke`);
  (l.steg || []).forEach((x) => {
    if (x.les != null && !kjerne.has(x.les)) si(`${hvor}: kjernedel ${x.les} finnes ikke`);
    if (x.laer && !sjangre.has(x.laer)) si(`${hvor}: sjangeren ${x.laer} finnes ikke`);
  });
  (l.oppgaver || []).forEach((o) => {
    const x = oppgaver.get(o.id);
    if (!x) { si(`${hvor}: oppgaven ${o.id} finnes ikke i ov.js`); return; }
    const p = x.deler.reduce((a, d) => a + d.poeng, 0), excel = JSON.stringify(x.varianter[0]).includes("[EXCEL]");
    if (p !== o.p) si(`${hvor}: ${o.id} har ${p} poeng, ikke ${o.p}`);
    if (o.navn !== x.tittel) si(`${hvor}: ${o.id} heter «${x.tittel}», ikke «${o.navn}»`);
    if (!!o.excel !== excel) si(`${hvor}: ${o.id} ${excel ? "har" : "har ikke"} Excel-deler`);
  });
  if (l.kapittel != null && !kapitler.includes(l.kapittel)) si(`${hvor}: podkasten peker på kapittel ${l.kapittel}, som ikke står i parts i js/subjects.js`);
  const iLøpet = new Set((l.deler || []).flatMap((d) => d.typer || [])), ider2 = new Set(((D.trening || {}).sporsmal || []).map((s) => s.id));
  (l.runde || []).forEach((id) => { if (!ider2.has(id)) si(`${hvor}: runden peker på ${id}, som ikke finnes`); else if (!iLøpet.has(id.replace(/-s?\d+$/, ""))) si(`${hvor}: ${id} i runden hører ikke til noen av delene`); });
  if ((l.runde || []).length && l.runde.length !== (l.deler || []).length) si(`${hvor}: runden har ${l.runde.length} oppgaver, men oppgaven har ${l.deler.length} deler`);
  const sett = new Set();
  (l.deler || []).forEach((d, i) => {
    const her = `${hvor} del ${i + 1} (${d.navn})`;
    if (!d.slik || !(d.typer || []).length) si(`${her}: mangler oppskrift eller oppgavetyper`);
    if (/—| –|, and /.test(d.navn + d.slik)) si(`${her}: tankestrek eller komma før and`);
    (d.typer || []).forEach((t) => {
      const x = bank.get(t);
      if (!x) si(`${her}: oppgavetypen ${t} finnes ikke i trening.js`);
      else if (x.del !== t || t.indexOf(x.tema + "-") !== 0 || !temaIder.has(x.tema)) si(`${her}: ${t} har tema ${x.tema} og delemne ${x.del}, så utvalget i Flyt blir tomt`);
      if (sett.has(t)) si(`${her}: ${t} står i to deler`);
      sett.add(t); alle.add(t);
    });
  });
  console.log(`${l.id.padEnd(14)} ${String((l.deler || []).length).padStart(2)} deler · ${String(sett.size).padStart(2)} oppgavetyper · ${(l.oppgaver || []).length} hele oppgaver · ${(l.steg || []).length} steg`);
});
/* Til orientering: kjerneoppgaver i de samme temaene som ikke står i noe løp. */
const temaer = new Set([...alle].map((t) => (bank.get(t) || {}).tema));
const utenfor = [...bank].filter(([k, x]) => x.kjerne && temaer.has(x.tema) && !alle.has(k)).map(([k]) => k);
console.log(`Kjernetyper i de samme temaene utenfor løpene: ${utenfor.join(", ") || "ingen"}`);
if (feil.length) { console.log("\nFEIL"); feil.forEach((f) => console.log(" - " + f)); process.exit(1); }
console.log("Ingen feil.");
