#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Setter sammen fag/<fag>/_sett/*.js til fag/<fag>/sett.js.

   Hvert eksamenssett skrives i sin egen fil, fordi flere skriver samtidig. Fila har
   bare `window.EDU_DATA.sets.push({ … });`. Filnavnet styrer rekkefølgen:
   NN-<sett-id>.js, med det nyeste settet først.

       python3 tools/bygg-sett.py fie400              # alle → fag/fie400/sett.js
       python3 tools/bygg-sett.py fie400 --sjekk      # bygger og kjører sjekk-sett.js
"""
import glob, os, re, subprocess, sys

HODE = """/* ===================== {navn} · EKSAMENSSETT =====================
   Tidligere eksamener og prøveeksamener. Motoren: js/bundle-sett.js. Tallsvarene som
   rettes automatisk, ligger i svar.js (bygget av tools/bygg-svar.py).

   Sett-id-ene og oppgavenumrene er lagringsnøkler og endres aldri.

   BYGGET FIL, ikke rediger her. Settene ligger i _sett/*.js, og settes sammen med:
   python3 tools/bygg-sett.py {fag}
   ============================================================================ */
window.EDU_DATA = window.EDU_DATA || {{}};
window.EDU_DATA.sets = window.EDU_DATA.sets || [];
"""


def main():
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not arg:
        print(__doc__); sys.exit(1)
    fag = arg[0]
    rot = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    filer = sorted(f for f in glob.glob(os.path.join(rot, "fag", fag, "_sett", "*.js")) if not os.path.basename(f).startswith("_"))
    if not filer:
        sys.exit(f"fant ingen sett i fag/{fag}/_sett")
    biter, sett = [], {}
    for f in filer:
        t, navn = open(f, encoding="utf-8").read().strip(), os.path.basename(f)
        if t.count("window.EDU_DATA.sets.push(") != 1:
            sys.exit(f"{navn}: skal ha nøyaktig én window.EDU_DATA.sets.push(…)")
        m = re.search(r'\bid:\s*"([a-z0-9-]+)"|"id":\s*"([a-z0-9-]+)"', t)
        id_ = (m.group(1) or m.group(2)) if m else sys.exit(f"{navn}: mangler id")
        if id_ in sett:
            sys.exit(f"{id_} står både i {sett[id_]} og {navn}")
        sett[id_] = navn
        biter.append(t)
        print(f"  {navn:<26} {id_}")
    ut = os.path.join(rot, "fag", fag, "sett.js")
    with open(ut, "w", encoding="utf-8") as fil:
        fil.write(HODE.format(navn=fag.upper(), fag=fag) + "\n\n" + "\n\n".join(biter) + "\n")
    print(f"{os.path.relpath(ut, rot)}: {len(biter)} sett")
    if "--sjekk" in sys.argv:
        sys.exit(subprocess.run(["node", os.path.join(rot, "tools", "sjekk-sett.js"), ut]).returncode)


if __name__ == "__main__":
    main()
