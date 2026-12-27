#!/usr/bin/env python3
"""
Setter sammen FIE400_Manual.html av podkastkildene i fag/fie400/_fragmenter/.

I FIE400 er «manualen» ikke pensum å lese, men én podkastkilde per tema, skrevet
for øret. Appen viser den bare under NotebookLM, der hvert kapittel kopieres som
ren tekst. Kjernepensum (fag/fie400/_kjerne/) er det som leses.

    python3 tools/fie400-bygg-manual.py            # manualen
    python3 tools/fie400-bygg-manual.py --kilder   # også .md-kopier i emnemappen

Med --kilder skrives hvert kapittel som ren tekst til
../8. Semester/Investments/NotebookLM-kilder/ (tools/manual-til-kilde.py gjør
oversettelsen), klart til å lastes opp som kilde.
"""
import pathlib, re, subprocess, sys

# Kapittelkartet. Må stemme med `parts` i js/subjects.js og docs/fie400-forfatterspek.md.
DELER = [
    ("Part 0", "The exam", [14, 15, 0]),
    ("Part I", "Portfolio choice", [1, 2, 3]),
    ("Part II", "Equilibrium and efficiency", [4, 5, 6]),
    ("Part III", "Fixed income", [7, 8, 9]),
    ("Part IV", "Equity", [10]),
    ("Part V", "Derivatives", [11, 12, 13]),
]
ROT = pathlib.Path(__file__).resolve().parent.parent
MÅL = ROT / "FIE400_Manual.html"
KILDER = ROT.parent / "8. Semester" / "Investments" / "NotebookLM-kilder"

HODE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FIE400 Investments: podcast sources</title>
<style>
  :root{ --ink:#1a1a1a; --paper:#fbf9f4; --plum:#0b3182; --rule:#d8d0c0; --box:#eaefff; }
  body{ margin:0; background:var(--paper); color:var(--ink); font-family:Georgia,serif; line-height:1.62; font-size:18px; }
  .wrap{ max-width:860px; margin:0 auto; padding:0 28px 120px; }
  .cover{ min-height:70vh; display:flex; flex-direction:column; justify-content:center; border-bottom:3px double var(--plum); padding:60px 0 40px; }
  .cover h1{ font-size:3rem; line-height:1.08; margin:.2em 0 .15em; }
  .cover .tagline{ font-style:italic; color:#444; font-size:1.2rem; max-width:34em; }
  .cover .meta{ margin-top:34px; font-size:.92rem; color:#555; border-top:1px solid var(--rule); padding-top:16px; }
  h2.part{ font-variant:small-caps; letter-spacing:.14em; color:var(--plum); border-bottom:2px solid var(--plum); margin-top:64px; padding-bottom:6px; }
  h2.chap{ font-size:1.9rem; margin:.4em 0 .6em; }
  h3{ color:var(--plum); margin-top:1.7em; }
  .lead-in{ font-style:italic; color:#3a3a3a; }
  .formula{ background:var(--box); border-left:3px solid var(--plum); padding:14px 18px; margin:18px 0; }
  .formula .eq{ font-family:"Iowan Old Style",Georgia,serif; font-size:1.05rem; }
  .formula .where{ font-size:.9rem; color:#4a4a4a; margin-top:8px; }
  .callout{ background:var(--box); border-radius:8px; padding:14px 18px; margin:18px 0; border:1px solid transparent; }
  .callout .h{ display:block; font-weight:700; font-size:.8rem; text-transform:uppercase; letter-spacing:.04em; margin-bottom:.35em; color:var(--plum); }
  /* Variantene, så den frittstående filen leses like godt som i appen. */
  .callout.tip{ background:#e9f6ee; border-color:#cdeed8; } .callout.tip .h{ color:#1d7a47; }
  .callout.mistake{ background:#fdf3e3; border-color:#f2dcb6; } .callout.mistake .h{ color:#9a630f; }
  .callout.warn{ background:#fdecef; border-color:#f6d5dc; } .callout.warn .h{ color:#a32741; }
  .callout.link{ background:#eef0fd; border-color:#dcdefb; } .callout.link .h{ color:#4044c9; }
  .callout.mech{ background:var(--box); border-color:#f0d8c8; }
  .worked{ background:#fff; border:1px dashed #c9bfae; border-radius:8px; padding:14px 18px; margin:18px 0; }
  .worked .wh{ display:block; text-transform:uppercase; letter-spacing:.05em; font-size:.75rem; font-weight:700; color:var(--plum); margin-bottom:.4em; }
  table.data{ border-collapse:collapse; width:100%; margin:18px 0; font-size:.95rem; }
  table.data th, table.data td{ border-bottom:1px solid var(--rule); padding:7px 10px; text-align:left; vertical-align:top; }
  table.data td.n, table.data th.n{ text-align:right; font-variant-numeric:tabular-nums; }
  blockquote{ border-left:3px solid var(--plum); margin:18px 0; padding:2px 0 2px 18px; color:#3a3a3a; }
  .backtotop{ float:right; font-size:.75rem; color:#8a8070; text-decoration:none; margin-top:8px; }
  #toc ol{ columns:2; column-gap:38px; font-size:.95rem; }
  hr.sec{ border:0; border-top:1px solid var(--rule); margin:40px 0; }
</style>
</head>
<body>
<div class="wrap">

<div class="cover">
  <h1>FIE400 Investments</h1>
  <p class="tagline">One chapter per exam theme, written to be listened to: the idea, the recipe, what the exam asks and where people lose points.</p>
  <div class="meta">NHH, spring 2027. Four-hour digital exam with Excel, pen and paper, closed book, two-page formula sheet attached.</div>
</div>
"""


def les(mappe, n):
    f = mappe / f"k{n}.html"
    if not f.exists():
        return None
    t = f.read_text().strip()
    # normaliser: fjern alle deltitler fra fragmentene
    t = re.sub(r'<h2 class="part">.*?</h2>\s*', "", t, flags=re.S)
    if not re.match(r'<section id="k%d">' % n, t):
        sys.exit(f"k{n}: filen starter ikke med <section id=\"k{n}\">")
    return t


def tittel(frag):
    m = re.search(r'<h2 class="chap">(.*?)</h2>', frag, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else "(uten tittel)"


def main():
    mappe = ROT / "fag" / "fie400" / "_fragmenter"

    frag, mangler = {}, []
    for _, _, kap in DELER:
        for n in kap:
            f = les(mappe, n)
            if f is None:
                mangler.append(n)
            else:
                frag[n] = f
    if mangler:
        print("⚠ mangler kapittel:", ", ".join(f"k{n}" for n in mangler))

    # innholdsfortegnelse
    toc = ['<nav id="toc">', "<h2 class=\"part\">Contents</h2>", "<ol>"]
    for tag, navn, kap in DELER:
        har = [n for n in kap if n in frag]
        if not har:
            continue
        toc.append(f'<li style="list-style:none;margin-top:.7em"><b>{tag} · {navn}</b></li>')
        for n in har:
            toc.append(f'<li><a href="#k{n}">{tittel(frag[n])}</a></li>')
    toc += ["</ol>", "</nav>"]

    kropp = []
    for tag, navn, kap in DELER:
        har = [n for n in kap if n in frag]
        if not har:
            continue
        kropp.append(f'<h2 class="part">{tag} · {navn}</h2>')
        for i, n in enumerate(har):
            kropp.append(frag[n])
            if i < len(har) - 1:
                kropp.append('<hr class="sec">')

    ut = HODE + "\n".join(toc) + "\n\n" + "\n\n".join(kropp) + "\n\n</div>\n</body>\n</html>\n"
    MÅL.write_text(ut)

    ord_ = len(re.sub(r"<[^>]+>", " ", ut).split())
    print(f"{MÅL.name}: {len(frag)} kapitler, {ord_} ord, {len(ut)//1024} KB")
    if "--kilder" in sys.argv:
        skriv_kilder(frag)


def skriv_kilder(frag):
    """Ett kapittel, én fil. Navnet er tittelen, så den er lett å finne ved opplasting."""
    KILDER.mkdir(exist_ok=True)
    for n, f in sorted(frag.items()):
        t = re.sub(r"&amp;", "and", tittel(f))
        navn = re.sub(r"[^A-Za-z0-9 ,'-]+", "", re.sub(r"^\d+\s*·\s*", "", t)).strip()
        ut = KILDER / f"FIE400 podcast source {n:02d} {navn}.md"
        subprocess.run([sys.executable, str(ROT / "tools" / "manual-til-kilde.py"), str(MÅL), f"{n}-{n}", str(ut)], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(frag)} kilder i {KILDER}")


if __name__ == "__main__":
    main()
