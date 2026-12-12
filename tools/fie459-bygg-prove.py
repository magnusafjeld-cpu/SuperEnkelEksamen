#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygger prøveeksamenene i FIE459: fag/fie459/_prove/prove<N>.json → fag/fie459/sett.js.

   Lagt til 6. desember 2026 for eksamensuka. Hvert sett er én JSON-fil med samme
   felt som et sett i EDU_DATA.sets (se js/bundle-sett.js). Formatet er eksamens:
   oppgave 1–10 sant/usant à 1 poeng, 11–40 flervalg à 2 poeng og 41–50 flervalg
   à 3 poeng, 180 minutter, 100 poeng, ingen minuspoeng.

   Byggeren sjekker formatet, at fasiten står der fag/fie459/_prove/fasitplan.json
   sier (p1 for prove1 osv.), skrivereglene (ingen tankestrek, ingen komma foran
   «and» eller «og») og at ingen oppgavetekst er brukt to ganger. Deretter kjøres
   node tools/sjekk-sett.js og node tools/sjekk-prove.js fie459 på resultatet.

   Bruk:  python3 tools/fie459-bygg-prove.py                 # alle → fag/fie459/sett.js
          python3 tools/fie459-bygg-prove.py --bare prove1   # én → fag/fie459/_prove/_utkast-prove1.js
"""
import glob, json, os, re, sys

ROT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MAPPE = os.path.join(ROT, "fag", "fie459", "_prove")

HODE = """/* ===================== FIE459 · PRØVEEKSAMENER =====================
   Laget for eksamensuka i desember 2026, i formatet foreleseren kunngjorde:
   10 sant/usant à 1 poeng, 30 flervalg à 2 poeng og 10 flervalg à 3 poeng,
   3 timer, 100 poeng, ingen minuspoeng. Kjøres av /sett (js/bundle-sett.js).

   BYGGET FIL — ikke rediger her. Kilden er fag/fie459/_prove/prove<N>.json, og
   fila lages med: python3 tools/fie459-bygg-prove.py
   id-ene er lagringsnøkler for svarene. De må aldri endres.
   ===================================================================== */
window.EDU_DATA = window.EDU_DATA || {};
window.EDU_DATA.sets = """

PRED_INTRO = ("Hele eksamener bygd på det som mest sannsynlig kommer 16. desember: foreleserens egne eksempelspørsmål, "
              "det hun pekte på i timene og de mest sentrale begrepene på lysbildene. De er ikke gitt av kurset.")

TANKESTREK = re.compile(r"[—–]")
KOMMA_OG = re.compile(r",\s+(and|og)\b")


def ren(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", str(s or ""))).strip()


def sjekk(sett, plan):
    feil = []
    sid = sett.get("id", "?")
    ex = sett.get("exercises") or []
    if sett.get("kind") != "mock":
        feil.append(f"{sid}: kind skal være «mock»")
    # «deler» (10. desember 2026): antall sant/usant, 2-poengs og 3-poengs flervalg. Uten
    # feltet er settet en hel eksamen (10/30/10). Repetisjonseksamenene for pakke A til C
    # (abc1, abc2) er kortet ned i samme forhold og oppgir delene og minuttene selv.
    deler = sett.get("deler") or [10, 30, 10]
    d0, d1, d2 = deler
    if len(ex) != d0 + d1 + d2:
        feil.append(f"{sid}: skal ha {d0 + d1 + d2} oppgaver, har {len(ex)}")
    if sett.get("points") != d0 + 2 * d1 + 3 * d2:
        feil.append(f"{sid}: points skal være {d0 + 2 * d1 + 3 * d2}")
    if not sett.get("deler") and sett.get("minutes") != 180:
        feil.append(f"{sid}: minutes skal være 180")
    if not isinstance(sett.get("minutes"), int):
        feil.append(f"{sid}: minutes mangler")
    if (sett.get("mc") or {}).get("wrongFactor") != 0:
        feil.append(f"{sid}: mc.wrongFactor skal være 0")
    pl = plan.get(sid) or plan.get("p" + re.sub(r"\D", "", sid))
    sett_q = set()
    for i, e in enumerate(ex):
        n = i + 1
        hvor = f"{sid} oppgave {n}"
        if e.get("n") != n:
            feil.append(f"{hvor}: n skal være {n}")
        tf = n <= d0
        poeng = 1 if tf else (2 if n <= d0 + d1 else 3)
        if e.get("points") != poeng:
            feil.append(f"{hvor}: points skal være {poeng}")
        opt = e.get("options") or []
        if tf and opt != ["True", "False"]:
            feil.append(f"{hvor}: sant/usant skal ha options [\"True\", \"False\"]")
        if not tf and len(opt) != 4:
            feil.append(f"{hvor}: flervalg skal ha fire alternativer")
        if not tf and len({ren(o).lower() for o in opt}) != 4:
            feil.append(f"{hvor}: to alternativer er like")
        a = e.get("answer")
        if not isinstance(a, int) or not (0 <= a < len(opt)):
            feil.append(f"{hvor}: answer mangler eller er utenfor alternativene")
        elif pl and i < len(pl) and pl[i] != a:
            feil.append(f"{hvor}: fasiten står på {a}, men fasitplanen sier {pl[i]}")
        for k in ("title", "topic", "body", "solution"):
            if not ren(e.get(k)):
                feil.append(f"{hvor}: mangler {k}")
        if not isinstance(e.get("chapters"), list):
            feil.append(f"{hvor}: chapters skal være en liste (tom for gjesteforelesninger)")
        if e.get("parts"):
            feil.append(f"{hvor}: skal ikke ha parts")
        q = ren(e.get("body")).lower()
        if q in sett_q:
            feil.append(f"{hvor}: samme tekst som en annen oppgave")
        sett_q.add(q)
        for felt in ("body", "solution", "title"):
            t = ren(e.get(felt))
            if TANKESTREK.search(t):
                feil.append(f"{hvor}.{felt}: tankestrek")
            if KOMMA_OG.search(t):
                feil.append(f"{hvor}.{felt}: komma foran «and»/«og»")
        for o in opt:
            if TANKESTREK.search(ren(o)) or KOMMA_OG.search(ren(o)):
                feil.append(f"{hvor}.options: tankestrek eller komma foran «and»")
        if len(ren(e.get("solution")).split()) < 50:
            feil.append(f"{hvor}: løsningen er under 50 ord")
    for felt in ("label", "format", "note", "practiceNote"):
        t = str(sett.get(felt) or "")
        if not t.strip():
            feil.append(f"{sid}: mangler {felt}")
        if TANKESTREK.search(t) or KOMMA_OG.search(t):
            feil.append(f"{sid}.{felt}: tankestrek eller komma foran «og»")
    # Fasiten skal ikke være det lengste alternativet for ofte.
    mc = [e for e in ex[d0:] if len(e.get("options") or []) == 4 and isinstance(e.get("answer"), int)]
    lengst = sum(1 for e in mc if (lambda l: l[e["answer"]] == max(l) and l.count(max(l)) == 1)([len(ren(o)) for o in e["options"]]))
    if mc and lengst / len(mc) > 0.4:
        feil.append(f"{sid}: fasiten er det lengste alternativet i {lengst} av {len(mc)} flervalg (høyst 40 %)")
    return feil, lengst, len(mc)


def main():
    args = sys.argv[1:]
    bare = args[args.index("--bare") + 1] if "--bare" in args else None
    plan = json.load(open(os.path.join(MAPPE, "fasitplan.json"), encoding="utf-8"))
    nr = lambda f: int(re.sub(r"\D", "", os.path.basename(f)) or 0)
    filer = sorted(glob.glob(os.path.join(MAPPE, "prove*.json")), key=nr) + sorted(glob.glob(os.path.join(MAPPE, "abc*.json")), key=nr) + sorted(glob.glob(os.path.join(MAPPE, "pred*.json")), key=nr)
    if bare:
        filer = [f for f in filer if os.path.basename(f) == bare + ".json"]
        if not filer:
            print(f"FEIL fant ikke {bare}.json i {MAPPE}"); sys.exit(1)
    alle, feil = [], []
    for f in filer:
        try:
            s = json.load(open(f, encoding="utf-8"))
        except Exception as e:
            feil.append(f"{os.path.basename(f)}: ugyldig JSON ({e})"); continue
        fe, lengst, nmc = sjekk(s, plan)
        feil += fe
        print(f"{s.get('id')}: {len(s.get('exercises') or [])} oppgaver · fasiten lengst i {lengst} av {nmc} flervalg")
        alle.append(s)
    if feil:
        print("\n".join("FEIL " + x for x in feil)); sys.exit(1)
    mål = os.path.join(ROT, "fag", "fie459", "sett.js") if not bare else os.path.join(MAPPE, f"_utkast-{bare}.js")
    # Prediksjonseksamenene (12. desember 2026, pred<N>.json med "fane": "pred") får egen fane.
    faner = ""
    if any(x.get("fane") == "pred" for x in alle):
        faner = ("window.EDU_DATA.mockFaner = Object.assign(window.EDU_DATA.mockFaner || {}, "
                 + json.dumps({"pred": {"navn": "Prediksjon", "intro": PRED_INTRO}}, ensure_ascii=False) + ");\n")
    open(mål, "w", encoding="utf-8").write(HODE + json.dumps(alle, ensure_ascii=False, indent=1) + ";\n" + faner)
    print(f"skrev {os.path.relpath(mål, ROT)}")
    print("Kjør så: node tools/sjekk-sett.js " + os.path.relpath(mål, ROT))


if __name__ == "__main__":
    main()
