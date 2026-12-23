#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Skriver antall oppgavetyper per tema inn i temaoversikten (fag/fie400/data.js).

   Forsiden viser «12 av 14 sitter» uten å laste hele oppgavebanken. Tallet må derfor
   ligge i data.js. Kjør etter hver bygging av banken:

       python3 tools/bygg-trening.py fie400 && python3 tools/fie400-typer.py
"""
import json, pathlib, re, subprocess, sys

ROT = pathlib.Path(__file__).resolve().parent.parent
JS = """global.window={EDU_DATA:{}};require(process.argv[1]);const t=window.EDU_DATA.trening,m={};
t.sporsmal.forEach(s=>{(m[s.tema]=m[s.tema]||new Set()).add(s.begrep||s.fam||s.id)});
console.log(JSON.stringify(Object.fromEntries(Object.entries(m).map(([k,v])=>[k,v.size]))))"""
antall = json.loads(subprocess.run(["node", "-e", JS, str(ROT / "fag/fie400/trening.js")], check=True, capture_output=True, text=True).stdout)
fil = ROT / "fag/fie400/data.js"
s = fil.read_text(encoding="utf-8")
for tema, n in antall.items():
    s, k = re.subn(r'(\{ id: "%s",[^\n]*typer: )\d+' % re.escape(tema), r"\g<1>%d" % n, s)
    if k != 1:
        sys.exit(f"fant ikke temaet {tema} i data.js")
fil.write_text(s, encoding="utf-8")
print("oppgavetyper:", ", ".join(f"{k} {v}" for k, v in antall.items()), "· sum", sum(antall.values()))
