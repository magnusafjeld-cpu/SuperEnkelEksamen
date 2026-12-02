"""Setter sammen «Forståelse» (Eksamenstrening) fra fag/<fag>/_fs/ (docs/fie402-forstaelse-spek.md).

    python3 tools/flett-fs.py fie402            kontroller, skriv ingenting
    python3 tools/flett-fs.py fie402 --skriv    skriv fag/<fag>/forstaelse.js

Leser katalog.json (temaer og misforståelser) og <skribent>.json (spørsmål og eventuelle
nye misforståelser). Kontrollerer format, at hver feil peker på en kjent misforståelse,
skriveregler, at fasiten er jevnt fordelt per tema og at det riktige alternativet ikke er
det lengste for ofte.
"""
import json, os, re, sys
from collections import Counter

args = sys.argv[1:]
fag = args[0]
rot = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
mappe = os.path.join(rot, "fag", fag, "_fs")
kat = json.load(open(os.path.join(mappe, "katalog.json"), encoding="utf-8"))
mis = dict(kat["misforstaelser"])
temaer = {t["id"]: t for t in kat["temaer"]}
feil, adv, alle = [], [], []

for f in sorted(os.listdir(mappe)):
    if not f.endswith(".json") or f == "katalog.json":
        continue
    d = json.load(open(os.path.join(mappe, f), encoding="utf-8"))
    for k, v in d.get("nye_misforstaelser", {}).items():
        if k in mis:
            feil.append(f"{f}: misforståelsen {k} finnes fra før")
        mis[k] = v
    for s in d.get("sporsmal", []):
        s["_fra"] = f
        alle.append(s)

def sjekk_tekst(hvor, t):
    ren = re.sub(r"</?(sub|sup|b|i)>", "", str(t))
    if "—" in ren:
        feil.append(f"{hvor}: tankestrek")
    if re.search(r",\s+and\b", ren):
        feil.append(f"{hvor}: komma før and: …{ren[max(0, re.search(r',\s+and\b', ren).start() - 40):][:70]}…")
    if re.search(r"Kurbatov[^.!?]*\b(he|his|him|himself|she|her|hers)\b", ren):
        feil.append(f"{hvor}: pronomen om Kurbatov")

ider = Counter(s.get("id") for s in alle)
for k, n in ider.items():
    if n > 1:
        feil.append(f"{k}: id-en finnes {n} ganger")
for s in alle:
    hvor = f"{s.get('id')} ({s['_fra']})"
    if s.get("tema") not in temaer:
        feil.append(f"{hvor}: ukjent tema {s.get('tema')}")
    o, a, fe = s.get("options", []), s.get("answer"), s.get("feil", [])
    if len(o) != 4 or len(fe) != 4 or not isinstance(a, int) or not 0 <= a < 4:
        feil.append(f"{hvor}: trenger 4 alternativer, 4 feil-oppføringer og answer 0–3")
        continue
    if fe[a] is not None:
        feil.append(f"{hvor}: feil[answer] skal være null")
    for i, x in enumerate(fe):
        if i == a:
            continue
        if not x or x.get("m") not in mis or not x.get("tekst"):
            feil.append(f"{hvor}: alternativ {'ABCD'[i]} mangler kjent misforståelse eller tekst")
    if not s.get("why") or not s.get("q"):
        feil.append(f"{hvor}: mangler q eller why")
    for t in [s.get("q", ""), s.get("why", "")] + o + [x.get("tekst", "") for x in fe if x]:
        sjekk_tekst(hvor, t)

for tid in temaer:
    ss = [s for s in alle if s.get("tema") == tid]
    if not ss:
        continue
    fordeling = Counter(s["answer"] for s in ss)
    if max(fordeling.values()) - min(fordeling.get(i, 0) for i in range(4)) > 2:
        adv.append(f"{tid}: fasiten er skjevt fordelt {dict(sorted(fordeling.items()))}")
    lengst = sum(1 for s in ss if len(s["options"][s["answer"]]) == max(len(x) for x in s["options"]))
    if lengst > 0.4 * len(ss):
        adv.append(f"{tid}: riktig alternativ er lengst i {lengst} av {len(ss)}")

brukte = Counter(x["m"] for s in alle for x in s.get("feil", []) if x)
for f_ in feil:
    print("FEIL", f_)
for a_ in adv:
    print("ADVARSEL", a_)
per = Counter(s.get("tema") for s in alle)
print(f"{len(alle)} spørsmål i {len(per)} temaer, {len(brukte)} misforståelser i bruk, {len(feil)} feil, {len(adv)} advarsler")

if "--skriv" in args:
    if feil:
        sys.exit("skriver ikke: rett feilene først")
    orden = {t["id"]: i for i, t in enumerate(kat["temaer"])}
    sp = sorted(alle, key=lambda s: (orden[s["tema"]], s["id"]))
    ut = {"intro": kat["intro"],
          "temaer": [{k: t[k] for k in ("id", "navn", "kort")} for t in kat["temaer"] if per.get(t["id"])],
          "misforstaelser": {k: v for k, v in mis.items() if k in brukte},
          "sporsmal": [{k: v for k, v in s.items() if k != "_fra"} for s in sp]}
    tekst = ("/* FIE402 · FORSTÅELSE (Eksamenstrening). Bygget av tools/flett-fs.py fra fag/" + fag +
             "/_fs/. Ikke rediger her. */\nwindow.EDU_DATA = window.EDU_DATA || {};\nwindow.EDU_DATA.forstaelse = "
             + json.dumps(ut, ensure_ascii=False) + ";\n")
    open(os.path.join(rot, "fag", fag, "forstaelse.js"), "w", encoding="utf-8").write(tekst)
    print("skrev fag/" + fag + "/forstaelse.js")
