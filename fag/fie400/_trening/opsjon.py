# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «opsjon» (prefiks opsjon-): payoff-tegninger, strategier, put-call-paritet, grenser
   og tidlig innløsning. Kontrakten er docs/fie400-forfatterspek.md § 7.

   Familier med tallsvar
     opsjon-payoff     payoff for én opsjon i en gitt kurs, kjøpt eller solgt
     opsjon-kombi      payoff for en kombinasjon i en gitt kurs
     opsjon-gevinst    gevinst (payoff minus premie) og break-even
     opsjon-ytter      største og minste payoff, gevinst og tap
     opsjon-tak        det meste (eller minste) en payoff kan koste i dag
     opsjon-paritet    put-call-paritet løst for call, put, aksje, obligasjon, rente, strike eller en strategi
     opsjon-pararb     paritetsarbitrasje: gevinsten i dag
     opsjon-bidask     paritet når prisene har kjøps- og salgskurs
     opsjon-grense     nedre og øvre grense for én opsjon, og gevinsten når den er brutt
     opsjon-rekke      rekkefølge og konveksitet i innløsningskursen
     opsjon-tidlig     tidlig innløsning: hva du taper eller tjener på det
   Familier med tekstsvar
     opsjon-tegn       tegningen av én opsjon: hvor linjen møter aksene
     opsjon-sum        tegningen av summen av to eller tre posisjoner
     opsjon-navn       navnet på strategien (og formålet), fra figur, tabell eller posisjoner
     opsjon-bygg       hvilke posisjoner gir en tegnet payoff (fire av variantene spør om antall)
     opsjon-handler    hvilke handler låser inn paritetsarbitrasjen

   Statiske grupper: opsjon-formal, opsjon-nullsum, opsjon-levende, opsjon-europeisk.

   Konvensjoner (kart/pensum-derivater.md): payoff er kontantstrømmen ved forfall og tar ikke med
   premien. Årlig rente, PV(K) = K/(1 + r)^T. Europeiske opsjoner uten utbytte når ikke annet står.
   Short og brøkdeler er tillatt og gratis. Fasiten er uavrundet.

   Alle payoff-er regnes av _pay() fra posisjonene. Figurene, sonetabellene og beskrivelsene lages av
   de samme posisjonene, så tegning, tekst og tall kan ikke si forskjellige ting.
"""
import random as _random
import re as _re

from trening_lib import *  # noqa: F401,F403
from trening_lib import NBSP, MINUS

KJERNE = {"opsjon-tegn", "opsjon-sum", "opsjon-navn", "opsjon-formal", "opsjon-paritet", "opsjon-pararb", "opsjon-handler"}
TOPP = {"opsjon-sum", "opsjon-navn", "opsjon-pararb"}
NAVN = {
    "opsjon-formal": "What each strategy is for",
    "opsjon-nullsum": "Why buyer and seller sum to zero",
    "opsjon-levende": "Why you do not exercise a call early",
    "opsjon-europeisk": "Why parity needs European options",
}

ST = "S<sub>T</sub>"
ORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


# ---------------------------------------------------------------- tall og tekst
def _et(x, mind=0, maxd=6):
    """Tall i korteste eksakte form: 0.6 → «0.6», 11.0 → «11»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _b(x):
    """Beløp uten valutategn, til svar som kan være negative: «−20.40», «−25»."""
    return tall(x, 0 if abs(rund(x) - x) < 1e-7 else 2)


def _tre(v):
    """Sluttsvar i kroner med tre desimaler, men «$0» når svaret er null."""
    return lambda x: v(0) if x == 0 else v(x, 3)


def _pct(x, d=3):
    """Brøk til prosent uten flyttallsstøy: 0.0526315 → «5.263%»."""
    return tall(round(x * 100, 9), d) + "%"


def _ep(x):
    """Brøk til prosent i korteste eksakte form: 0.05 → «5%», 0.018 → «1.8%»."""
    return _et(round(x * 100, 9), 0, 4) + "%"


def _nr(n):
    return ORD.get(n, str(n))


def _år(T):
    return "one year" if T == 1 else f"{_nr(T)} years" if T == int(T) else f"{_et(T)} years"


class Val:
    """Valutaen i en variant. «$» som på våreksamen, eller NOK."""
    def __init__(self, tegn):
        self.tegn = tegn

    def __call__(self, x, d=None):
        """Beløp med valutategn. d=None gir hele kroner når beløpet er helt, ellers to desimaler: $12, $4.50."""
        if d is None:
            d = 0 if abs(rund(x) - x) < 1e-7 else 2
        return penger(x, d, self.tegn)


def _tab(hode, rader, tallfra=1):
    """Liten tabell. Kolonnene fra og med tallfra høyrestilles."""
    def rad(celler, tagg):
        ut = "".join(f'<{tagg}{" class=" + chr(34) + "n" + chr(34) if i >= tallfra else ""}>{c}</{tagg}>'
                     for i, c in enumerate(celler))
        return f"<tr>{ut}</tr>"
    return ('<table class="data"><thead>' + rad(hode, "th") + "</thead><tbody>"
            + "".join(rad(x, "td") for x in rader) + "</tbody></table>")


# ---------------------------------------------------------------- feller og former
def _velg(svar, kand, rel=0.021, mind=0.0, n=3):
    """De n første fellene (verdi, tekst) som ligger langt nok fra svaret og fra hverandre.
       De vanligste feilene står først i kand. mind er minste avstand i absolutte tall."""
    valgt = []
    for v, t in kand:
        if v is None:
            continue
        if all(abs(v - u) > max(rel * max(abs(v), abs(u)), mind) for u in [svar] + [x for x, _ in valgt]):
            valgt.append((v, t))
        if len(valgt) == n:
            return valgt
    raise Avvis("for få feller som skiller seg fra svaret")


def _alt(svar, feller, vis):
    if vis is not _et and vis is not _b and vis(svar * (1 + 1e-9)) != vis(svar * (1 - 1e-9)):
        raise Avvis("svaret ligger midt mellom to avrundinger")
    return [R(vis(svar), svar)] + [F(vis(v), t, v) for v, t in feller]


def _bland(r, fast, rest):
    """Fellene i fast først, så resten i tilfeldig rekkefølge. Da varierer fellene mellom variantene."""
    rest = list(rest)
    r.shuffle(rest)
    return list(fast) + rest


def _former(fam, former):
    """former er én form per variant, i rekkefølge. Byggeren lager Random(«fam:n:forsøk») for variant n,
       så den første trekningen sier hvilken variant det er. Da styrer listen nøyaktig hva familien
       inneholder, uten at noe må telles mellom kallene."""
    kart = {_random.Random(f"{fam}:{n}:{k}").random(): n for n in range(1, len(former) + 1) for k in range(60)}

    def dek(lag):
        def fn(r):
            n = kart.get(r.random())
            form = former[n - 1] if n else r.choice(former)
            for _ in range(600):
                try:
                    return lag(r, form)
                except Avvis:
                    continue
            raise Avvis(f"fant ingen gode tall for formen {form}")
        return fn
    return dek


# ---------------------------------------------------------------- posisjoner
# En posisjon er (antall, type, K): antall > 0 er kjøpt, < 0 er solgt. Typene er C (call), P (put),
# S (aksjen, K er None) og B (risikofri nullkupongobligasjon med pålydende K).
def _verdi(t, K, s):
    return {"C": lambda: max(s - K, 0), "P": lambda: max(K - s, 0), "S": lambda: s, "B": lambda: K}[t]()


def _pay(ben, s):
    return sum(n * _verdi(t, K, s) for n, t, K in ben)


def _stign(ben, s):
    """Stigningstallet like til høyre for kursen s."""
    return sum(n * {"C": 1 if s >= (K or 0) else 0, "P": -1 if s < (K or 0) else 0, "S": 1, "B": 0}[t] for n, t, K in ben)


def _knekk(ben):
    """Kursene der stigningstallet til summen faktisk endrer seg."""
    ks = sorted({K for _, t, K in ben if t in "CP"})
    forrige, ut = _stign(ben, 0), []
    for k in ks:
        ny = _stign(ben, k)
        if ny != forrige:
            ut.append(k)
        forrige = ny
    return ut


def _lik(a, b):
    """Gir to porteføljer samme payoff i alle kurser? Sjekket på et nett av kurser og langt til høyre."""
    ks = sorted({K for _, t, K in a + b if t in "CP"})
    topp = (ks[-1] if ks else 100) * 3 + 50
    nett = sorted({0.0, float(topp)} | {i * topp / 600 for i in range(601)} | {float(k) for k in ks})
    return all(abs(_pay(a, s) - _pay(b, s)) < 1e-9 for s in nett)


def _lin(a, b):
    """a·S_T + b som tekst: (−1, 100) → «100 − S_T», (1, −80) → «S_T − 80», (0, 20) → «20»."""
    if a == 0:
        return tall(b) if b == int(b) else _et(b)
    led = ("" if abs(a) == 1 else _et(abs(a))) + ST
    if a > 0:
        return led + ("" if b == 0 else f" + {_et(b)}" if b > 0 else f" {MINUS} {_et(-b)}")
    if b == 0:
        return MINUS + led
    return (f"{_et(b)} {MINUS} {led}" if b > 0 else f"{MINUS}{led} {MINUS} {_et(-b)}")


def _ledd(n, t, K, s):
    """Posisjonen som (a, b) i a·S_T + b i sonen like til høyre for s."""
    a, b = {"C": (1, -K if t == "C" else 0) if s >= (K or 0) else (0, 0),
            "P": (-1, K) if s < (K or 0) else (0, 0), "S": (1, 0), "B": (0, K)}[t]
    return n * a, n * b


def _merke(n, t, K):
    """+P(100), −2C(90), +S, −B(80). Fortegnet er kjøpt eller solgt, som på tavlen."""
    ant = "" if abs(n) == 1 else _et(abs(n))
    return ("+" if n > 0 else MINUS) + ant + (f"{t}({_et(K)})" if t in "CP" else "S" if t == "S" else f"B({_et(K)})")


def _sonetabell(ben, sum_=True, navn=None):
    """Sonetabellen: én rad per posisjon, én kolonne mellom hver innløsningskurs, og summen nederst."""
    ks = sorted({K for _, t, K in ben if t in "CP"})
    starter = [0] + ks
    hode = ["Position", f"{ST} &lt; {_et(ks[0])}"] + [f"{_et(a)} to {_et(b)}" for a, b in zip(ks, ks[1:])] \
        + [f"{ST} &gt; {_et(ks[-1])}"]
    rader = []
    for n, t, K in ben:
        rader.append([(navn or {}).get((n, t, K), _merke(n, t, K))] + [_lin(*_ledd(n, t, K, s)) for s in starter])
    if sum_:
        tot = []
        for s in starter:
            par = [_ledd(n, t, K, s) for n, t, K in ben]
            tot.append(f"<b>{_lin(sum(a for a, _ in par), sum(b for _, b in par))}</b>")
        rader.append(["<b>Sum</b>"] + tot)
    return _tab(hode, rader)


def _beskriv(ben):
    """Tegningen med ord, fra venstre mot høyre: «20 up to S_T = 80, falls to 0 at 100, then flat»."""
    ks, a0, y0 = _knekk(ben), _stign(ben, 0), _pay(ben, 0)
    ord_ = lambda a: "rises" if a > 0 else "falls"
    fart = lambda a: f"{ord_(a)} {_nr(abs(a))} for one"
    if not ks:
        return f"flat at {_et(y0)}" if a0 == 0 else f"{_et(y0)} at {ST} = 0, then {fart(a0)}"
    ut = [f"{_et(y0)} up to {ST} = {_et(ks[0])}" if a0 == 0 else
          f"{_et(y0)} at {ST} = 0, {ord_(a0)} to {_et(_pay(ben, ks[0]))} at {_et(ks[0])}"]
    for k, neste in zip(ks, ks[1:]):
        a = _stign(ben, k)
        ut.append(f"flat to {_et(neste)}" if a == 0 else f"{ord_(a)} to {_et(_pay(ben, neste))} at {_et(neste)}")
    a = _stign(ben, ks[-1])
    ut.append("then flat" if a == 0 else f"then {fart(a)}")
    return ", ".join(ut)


# ---------------------------------------------------------------- figuren
BLEKK, BLÅ, ORANSJE, GRÅ = "#191919", "#1f63c4", "#c2410c", "#8a8f98"


def _fig(ben, alt, legg=None, tekst=None, val="", xmax=None, streng=True, ekstra=()):
    """Payoff-tegningen som inline-SVG: S_T bortover, payoff oppover, tall på begge aksene i hvert
       knekkpunkt og der linjen krysser aksen. legg er posisjonene som tegnes tynt bak summen, som i
       eksamenens «plot on the same chart». streng: kast Avvis når to tall på samme akse kolliderer."""
    B, V, H0, TOPPM, BUNN = 340, 50, 14, 30, 30
    ks = _knekk(ben)
    legg = list(legg or [])
    alle_k = sorted(set(ks) | {K for _, t, K in legg if t in "CP"} | set(ekstra))
    siste = alle_k[-1] if alle_k else 100
    xm = xmax or siste * 1.38
    linjer = [([n_], [0] + [k for k in [K] if t in "CP" and 0 < k < xm] + [xm]) for n_ in legg for _, t, K in [n_]]
    pts = [0] + ks + [xm]
    ys = [_pay(ben, x) for x in pts] + [_pay(b, x) for b, xs in linjer for x in xs]
    lo, hi = min(0, min(ys)), max(0, max(ys))
    H = 214 if not legg else 236
    indre = H - TOPPM - BUNN
    luft = 0.06 * (hi - lo)
    if lo < 0:
        lo -= luft
    X = lambda x: V + x * (B - H0 - V) / xm
    Y = lambda y: TOPPM + (hi - y) * indre / (hi - lo)
    y0 = Y(0)
    alle_linjer = [(ben, pts)] + linjer
    f = lambda v: f"{v:.1f}"

    def går(x, a, b):
        """Går en av linjene gjennom båndet [a, b] (piksler) rundt x?"""
        for bb, _ in alle_linjer:
            for dx in range(-13, 14, 2):
                s = (x + dx - V) * xm / (B - H0 - V)
                if 0 <= s <= xm and a < Y(_pay(bb, s)) < b:
                    return True
        return False
    alt = _re.sub(r"<[^>]+>", "", alt).replace("ST", "S_T")
    ut = [f'<svg viewBox="0 0 {B} {H}" role="img" aria-label="{alt}" font-size="15" fill="{BLEKK}" '
          f'style="max-width:430px">']
    # aksene
    ut.append(f'<line x1="{V}" y1="{TOPPM - 8}" x2="{V}" y2="{H - BUNN + (4 if lo < 0 else 0)}" stroke="{GRÅ}" stroke-width="1.4"/>')
    ut.append(f'<line x1="{V}" y1="{f(y0)}" x2="{B - H0 + 6}" y2="{f(y0)}" stroke="{GRÅ}" stroke-width="1.4"/>')
    # punktene som skal ha tall
    punkt, kryss = [(x, _pay(ben, x)) for x in ks], {}
    for a, b in zip(pts, pts[1:]):                              # der summen krysser aksen mellom to knekk
        ya, yb = _pay(ben, a), _pay(ben, b)
        if ya * yb < 0:
            punkt.append((a + (b - a) * ya / (ya - yb), 0))
            kryss[punkt[-1][0]] = 1 if yb > ya else -1
    for x, y in punkt:
        if abs(y) > 1e-9:
            ut.append(f'<path d="M{f(X(x))},{f(y0)} V{f(Y(y))} H{V}" stroke="{GRÅ}" stroke-width="1" stroke-dasharray="2 4" fill="none"/>')
    # summen tykt og svart, posisjonene stiplet i farger oppå, så begge synes der de faller sammen
    d = " L".join(f"{f(X(x))},{f(Y(_pay(ben, x)))}" for x in pts)
    ut.append(f'<path d="M{d}" stroke="{BLEKK}" stroke-width="{3 if not legg else 4.2}" stroke-linejoin="round" fill="none"/>')
    stil = [(BLÅ, "8 5"), (ORANSJE, "2.5 4.5"), ("#5b6470", "10 3 2 3")]
    for i, (b, xs) in enumerate(linjer):
        farge, strek = stil[i % 3]
        d = " L".join(f"{f(X(x))},{f(Y(_pay(b, x)))}" for x in xs)
        ut.append(f'<path d="M{d}" stroke="{farge}" stroke-width="2.4" stroke-dasharray="{strek}" fill="none"/>')
    for x, y in [(0, _pay(ben, 0))] + punkt:
        ut.append(f'<circle cx="{f(X(x))}" cy="{f(Y(y))}" r="3.6" fill="{BLEKK}"/>')
    # tallene på den vannrette aksen
    xtall = sorted({x for x, _ in punkt} | {K for _, t, K in legg if t in "CP"} | set(ekstra))
    bredde = {x: 8.4 * len(_et(rund(x, 2))) for x in xtall}
    # der linjen krysser aksen, står tallet på den ledige siden under aksen: til høyre når linjen stiger, til venstre når den faller
    start = {x: X(x) + (1 if kryss[x] > 0 else -1 - bredde[x]) if x in kryss else X(x) - bredde[x] / 2 for x in xtall}
    if any(start[b] - start[a] - bredde[a] < 5 for a, b in zip(xtall, xtall[1:])):
        raise Avvis("tallene på den vannrette aksen kolliderer i figuren")
    halo = 'paint-order="stroke" stroke="#fff" stroke-width="4"'
    for x in xtall:
        px = X(x)
        if x in kryss:
            ut.append(f'<text x="{f(start[x])}" y="{f(y0 + 17)}" {halo}>{_et(rund(x, 2))}</text>')
            continue
        under = går(px, y0 + 2, y0 + 19)
        over = går(px, y0 - 19, y0 - 2)
        y = y0 + 17 if not under or over else y0 - 7
        ut.append(f'<text x="{f(px)}" y="{f(y)}" text-anchor="middle" {halo}>{_et(rund(x, 2))}</text>')
    # tallene på den loddrette aksen
    viktig = sorted({rund(y, 6) for _, y in punkt} | {_pay(ben, 0), 0})
    mindre = sorted({_pay(b, 0) for b, _ in linjer} - set(viktig))
    satt = []
    for v in viktig + mindre:
        if any(abs(Y(v) - Y(w)) < 15.5 for w in satt):
            if streng and v in viktig:
                raise Avvis("tallene på den loddrette aksen kolliderer i figuren")
            continue
        satt.append(v)
        ut.append(f'<text x="{V - 7}" y="{f(Y(v) + 5)}" text-anchor="end">{_et(v)}</text>')
    # navnene på aksene
    ut.append(f'<text x="4" y="14" font-size="14" fill="#44494f">Payoff{" (" + val + ")" if val else ""}</text>')
    nederst = går(B - H0 - 8, y0 + 2, y0 + 20)
    ut.append(f'<text x="{B - 2}" y="{f(y0 - 8 if nederst else y0 + 17)}" text-anchor="end" font-size="14" fill="#44494f" {halo}>'
              f'S<tspan dy="4" font-size="11">T</tspan></text>')
    ut.append("</svg>")
    if any(X(x) > B - H0 - 30 for x in xtall):
        raise Avvis("det siste tallet ligger for nær navnet på aksen")
    return "<figure>" + "".join(ut) + (f"<figcaption>{tekst}</figcaption>" if tekst else "") + "</figure>"


def _hvem(n, t, K, v):
    """«the put you buy, strike $100», til teksten under figuren."""
    m = "" if abs(n) == 1 else _nr(abs(n)) + " "
    if t == "S":
        return f"the {m}share{'' if abs(n) == 1 else 's'} you {'own' if n > 0 else 'have sold short'}"
    if t == "B":
        return f"the bond you {'own' if n > 0 else 'have sold'}, face value {v(K)}"
    return f"the {m}{'call' if t == 'C' else 'put'}{'' if abs(n) == 1 else 's'} you {'buy' if n > 0 else 'sell'}, strike {v(K)}"


def _figsum(ben, v):
    """Løsningsfiguren: hver posisjon stiplet og summen tykt, slik eksamen ber om det («on the same chart»)."""
    merker = ["Blue dashes", "Orange dots", "Grey dash-dots"]
    tekst = ". ".join(f"{m}: {_hvem(*b, v)}" for m, b in zip(merker, ben)) + ". Black: the sum."
    return _fig(ben, "Each position and the sum: " + _beskriv(ben), legg=ben, tekst=tekst, val=v.tegn)


# ---------------------------------------------------------------- strategiene
STRAT = {
    "protective": lambda k: [(1, "S", None), (1, "P", k[0])],
    "covered": lambda k: [(1, "S", None), (-1, "C", k[0])],
    "straddle": lambda k: [(1, "C", k[0]), (1, "P", k[0])],
    "strangle": lambda k: [(1, "P", k[0]), (1, "C", k[1])],
    "bull": lambda k: [(1, "C", k[0]), (-1, "C", k[1])],
    "bear": lambda k: [(1, "P", k[1]), (-1, "P", k[0])],
    "butterfly": lambda k: [(1, "C", k[0]), (-2, "C", k[1]), (1, "C", k[2])],
    "collar": lambda k: [(1, "S", None), (1, "P", k[0]), (-1, "C", k[1])],
    "condor": lambda k: [(1, "C", k[0]), (-1, "C", k[1]), (-1, "C", k[2]), (1, "C", k[3])],
    "snudd": lambda k: [(-1, "P", k[1]), (1, "P", k[0])],
    "ratio": lambda k: [(1, "P", k[1]), (-2, "P", k[0])],
}
ANTALLK = {"protective": 1, "covered": 1, "straddle": 1, "strangle": 2, "bull": 2, "bear": 2, "butterfly": 3,
           "collar": 2, "condor": 4, "snudd": 2, "ratio": 2}
FULLT = {"protective": "Protective put", "covered": "Covered call", "straddle": "Long straddle", "strangle": "Long strangle",
         "bull": "Bull spread", "bear": "Bear spread", "butterfly": "Butterfly spread", "collar": "Collar"}


def _strikes(r, navn, lav=40, hoy=180, gap=(10, 15, 20, 25, 30, 40)):
    """Innløsningskursene til en strategi, like langt fra hverandre."""
    n = ANTALLK[navn]
    g = r.choice(gap)
    topp = hoy - g * (n - 1)
    if topp < lav:
        raise Avvis("for bredt")
    k = r.randrange(lav, topp + 1, 5)
    return [k + i * g for i in range(n)]


def _bt(n, t, K, v):
    """«buy one put with a strike price of $100», slik eksamen skriver det."""
    m = _nr(abs(n))
    fl = "" if abs(n) == 1 else "s"
    if t == "S":
        return f"{'buy' if n > 0 else 'sell short'} {m} share{fl}"
    if t == "B":
        return f"{'buy' if n > 0 else 'sell'} {m} risk-free bond{fl} with a face value of {v(K)}"
    return f"{'buy' if n > 0 else 'sell'} {m} {'call' if t == 'C' else 'put'}{fl} with a strike price of {v(K)}"


def _og(deler):
    """«a, b and c» uten komma foran and."""
    deler = list(deler)
    return deler[0] if len(deler) == 1 else ", ".join(deler[:-1]) + " and " + deler[-1]


def _bliste(ben, v):
    return _og(_bt(*b, v) for b in ben)


def _stor(t):
    return t[0].upper() + t[1:]


NAVNELISTE = ["Nordvik Energy", "Halden Shipping", "Tindra Foods", "Brevik Cement", "Vardal Seafood", "Kvitnes Robotics",
              "Fjellheim Rail", "Solheim Solar", "Ravnå Metals", "Lysekloster Media"]


# ---------------------------------------------------------------------------
# opsjon-payoff · Payoff for én opsjon
# ---------------------------------------------------------------------------
HVA_PAYOFF = ("<p><b>What a payoff is.</b> The payoff is the cash flow on the expiry date. The premium was paid when the contract was "
              "made, so it is not part of the payoff. The holder has a right and uses it only when it pays. The seller has an "
              "obligation and pays exactly what the holder gets.</p>")


@familie("opsjon-payoff", tema="opsjon", antall=8, tittel="Payoff of one option at expiry",
         hjelp=hjelp3(
             "A payoff is the cash flow on the expiry date. Find out which option it is, which side of the contract you are on and "
             "whether the holder uses the right.",
             f"Holder of a call: max({ST} − K, 0). Holder of a put: max(K − {ST}, 0). The seller gets the same number with a minus. "
             f"{ST} is the stock price at expiry and K the strike price. Not on the formula sheet.",
             "<p><b>Step 1: call or put?</b> A call is the right to buy at K, a put the right to sell at K.</p>"
             "<p><b>Step 2: is it used?</b> The holder of a call uses it when the stock ends above K, the holder of a put when it ends "
             "below. Otherwise the payoff is zero.</p>"
             "<p><b>Step 3: which side are you on?</b> If you sold the option, change the sign.</p>"
             "<p><b>Step 4: the number of options.</b> Multiply at the end.</p>"
             "<p><b>Watch out:</b> a premium in the text is not part of the payoff. It belongs to the profit.</p>"))
@_former("opsjon-payoff", ["-P", "+P", "-C", "+C", "null", "mange", "bakP", "bakC"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    K = r.randrange(50, 186, 5)
    d = r.randrange(7, 36)
    p = r.choice([3, 4, 5, 6, 7, 8, 9])
    if abs(d - p) < 2 or abs(d - 2 * p) < 1:
        raise Avvis("premien gir et uklart tall")
    selger = form in ("-P", "-C", "mange")
    t = {"-P": "P", "+P": "P", "-C": "C", "+C": "C", "null": "C", "mange": "P", "bakP": "P", "bakC": "C"}[form]
    navn = "call" if t == "C" else "put"
    inn = "above" if t == "C" else "below"
    S = K + d if t == "C" else K - d
    if form == "null":
        S = K - d
    if S < 12:
        raise Avvis("for lav kurs")
    regel = f"max({ST} − K, 0)" if t == "C" else f"max(K − {ST}, 0)"
    if form in ("bakP", "bakC"):
        n = 1 if form == "bakP" else r.choice([100, 200, 300, 400])
        if form == "bakP":
            q = (f"<p>You own one European put with a strike price of {v(K)}. You paid {v(p)} for it. On the expiry date you exercise "
                 f"it and your payoff is {v(d)}.</p><p>What is the stock price on the expiry date?</p>")
        else:
            q = (f"<p>You sold {tall(n)} European calls with a strike price of {v(K)} and received {v(p)} for each. On the expiry date "
                 f"the holders exercise and you pay {v(n * d)} in total.</p><p>What is the stock price on the expiry date?</p>")
        svar = S
        tegn = 1 if t == "C" else -1
        kand = _bland(r, [(K - tegn * d, f"This is on the other side of the strike price. There the {navn} is worthless and nobody "
                                         "exercises.")], [
            (S - tegn * p if t == "P" else S - p, "The premium has been taken into the payoff. The payoff is only the cash flow on the "
                                                  "expiry date."),
            (K, "At the strike price the payoff is zero. The stock must have moved past it."),
            (S + tegn * p, "The premium has been added to the move in the stock. It was paid earlier and does not affect the payoff."),
        ])
        feller = _velg(svar, kand)
        per = f"The payoff per call is {tall(n * d)}/{tall(n)} = {tall(d)}. " if n > 1 else ""
        fort = "+" if t == "C" else MINUS
        kort = f"<p><b>{v(svar)}.</b> {per}{'A call' if t == 'C' else 'A put'} pays when the stock ends {inn} the strike: {tall(K)} {fort} {tall(d)}.</p>"
        steg1 = (f"<p><b>Step 1: the payoff per option.</b> {tall(n * d)}/{tall(n)} = {tall(d)} for each call. The premium of "
                 f"{v(p)} came earlier and plays no role.</p>" if n > 1 else
                 f"<p><b>Step 1: the payoff per option.</b> It is {v(d)}. The premium of {v(p)} was paid earlier and plays no role.</p>")
        full = (HVA_PAYOFF + steg1
                + f"<p><b>Step 2: which side of the strike?</b> The {navn} was exercised, so the stock ended {inn} the strike price. "
                  f"The payoff is the distance: {'S<sub>T</sub> − ' + tall(K) if t == 'C' else tall(K) + ' − S<sub>T</sub>'} = "
                  f"{tall(d)}.</p>"
                  f"<p><b>Step 3: solve.</b> S<sub>T</sub> = {tall(K)} {fort} {tall(d)} = <b>{v(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Go forward: with the stock at {tall(svar)} the holder of the {navn} earns {tall(d)} by exercising.</p>"
                  f"<p><b>Remember:</b> a call pays above the strike, a put below it. The payoff is the distance.</p>")
        return sporsmal(q, _alt(svar, feller, v), kort, full, tall=tallsvar(enhet=v.tegn, rel=0.001, abs=0.02))

    n = r.choice([200, 300, 400, 500]) if form == "mange" else 1
    holder = 0 if form == "null" else d
    svar = (-1 if selger else 1) * holder * n
    hva = {"-P": "You sold one", "+P": "You bought one", "-C": "You sold one", "+C": "You bought one", "null": "You bought one",
           "mange": f"You sold {tall(n)}"}[form]
    pris = f"for {v(p)}" if n == 1 else f"for {v(p)} each"
    q = (f"<p>{hva} European {navn}{'s' if n > 1 else ''} on {r.choice(NAVNELISTE)} with a strike price of {v(K)} {pris}. On the expiry "
         f"date the stock trades at {v(S)}.</p>"
         f"<p>What is your {'total ' if n > 1 else ''}payoff on the expiry date?{' Use a minus sign if you pay.' if selger else ''}</p>")
    if form == "null":
        kand = [(-d, "The option is used although it loses money. You have a right, not an obligation, so you let it expire."),
                (-p, "This is your profit. The premium is gone, but it was paid when you bought the option."),
                (d, "This is the distance from the strike price in the wrong direction. A put would have paid that, a call does not.")]
        kand = _velg(svar, kand, mind=0.5)
    elif selger:
        kand = _velg(svar, _bland(r, [
            (n * d, "This is what the holder gets. You are on the other side of the contract, so you pay it.")], [
            (n * (p - d), "The premium has been included. That is your profit. The payoff is only the cash flow on the expiry date."),
            (0, f"The seller only gets away with nothing when the holder does not exercise. Here the stock ends {inn} the strike "
                "price."),
            (-n * (d + p), "The premium has been subtracted once more. You received it when the contract was made."),
            (-d if n > 1 else None, "This is the payoff on one option. You sold many."),
        ]), mind=0.5)
    else:
        kand = _velg(svar, _bland(r, [
            (d - p, "The premium has been subtracted. That is your profit. The payoff is only the cash flow on the expiry date."),
            (-d, f"The sign is turned. You bought the {navn} and it ends in the money, so you receive money.")], [
            (0, f"The option is not worthless. A {navn} pays when the stock ends {inn} the strike price, as it does here."),
            (S, "This is the stock price. You have to give something in return, so only the difference is yours."),
            (d + p, "The premium has been added. You paid it, and it belongs to the profit.".replace("it, and it", "it. It")),
        ]), mind=0.5)
    diff = f"{tall(S)} − {tall(K)}" if t == "C" else f"{tall(K)} − {tall(S)}"
    if form == "null":
        kort = (f"<p><b>{v(0)}.</b> The stock at {tall(S)} is below the strike price of {tall(K)}. You would not pay {tall(K)} for "
                f"something you can buy for {tall(S)}, so the call expires unused.</p>")
        midt = (f"<p><b>Step 2: is it used?</b> Exercising means paying {tall(K)} for a share worth {tall(S)}. You let the call "
                f"expire.</p><p><b>Step 3: the payoff.</b> max({tall(S)} − {tall(K)}, 0) = max({tall(S - K)}, 0) = "
                f"<b>{v(0)}</b>.</p>")
    else:
        siste = (f" You sold it, so your payoff is {v(-d)}" + (f" per option. {tall(n)} × {tall(-d)} = {v(svar)}" if n > 1 else "")
                 + "." if selger else "")
        kort = f"<p><b>{v(svar)}.</b> The holder of the {navn} exercises and gets {diff} = {tall(d)}.{siste}</p>"
        midt = (f"<p><b>Step 2: is it used?</b> The stock ends at {tall(S)}, {inn} the strike price of {tall(K)}. The holder "
                f"exercises.</p>"
                f"<p><b>Step 3: the holder's payoff.</b> {diff} = {tall(d)} per option.</p>"
                + (f"<p><b>Step 4: your side.</b> You sold the option, so you pay: {v(-d)}" + (
                    f" on each. In total {tall(n)} × {tall(-d)} = <b>{v(svar)}</b>.</p>" if n > 1 else f". That is <b>{v(svar)}</b>.</p>")
                   if selger else f"<p>You are the holder, so this is your payoff: <b>{v(svar)}</b>.</p>"))
    full = (HVA_PAYOFF
            + f"<p><b>Step 1: the rule.</b> The holder of a {navn} gets {regel}.</p>" + midt
            + _fig([(-1 if selger else 1, t, K)], f"Payoff of one {navn} {'sold' if selger else 'bought'} with strike {tall(K)}",
                   val=v.tegn, tekst=f"Payoff of one {navn} {'sold' if selger else 'bought'}, strike {v(K)}.")
            + (f"<p><b>Check.</b> The buyer gets {tall(d)} and the seller pays {tall(d)}. The two add up to zero.</p>" if selger else
               "<p><b>Check.</b> A holder's payoff can never be negative. If you get a minus, the max is forgotten.</p>")
            + "<p><b>Remember:</b> payoff is the cash flow at expiry. Premiums belong to the profit.</p>")
    return sporsmal(q, _alt(svar, kand, _et), kort, full, tall=tallsvar(enhet=v.tegn, rel=0.001, abs=0.02))


# ---------------------------------------------------------------------------
# opsjon-tegn · Tegningen av én opsjon (tekstsvar)
# ---------------------------------------------------------------------------
HVA_TEGN = {
    "P": ("<p><b>What a put is.</b> A put is the right to sell the stock at the strike price K. It pays when the stock ends below K, "
          f"and then it pays the distance K − {ST}. The most it can pay is K, when the stock is worth nothing.</p>").replace("K, and then", "K. Then"),
    "C": ("<p><b>What a call is.</b> A call is the right to buy the stock at the strike price K. It pays when the stock ends above K, "
          f"and then it pays the distance {ST} − K. There is no upper limit.</p>").replace("K, and then", "K. Then"),
}
TEGN_HJELP = hjelp3(
    "A payoff line shows what one position gives for every possible stock price at expiry. Four basic lines exist: a call or a put, bought "
    "or sold.",
    f"Bought call: 0 up to K, then slope +1. Bought put: K on the vertical axis, slope −1 down to 0 at K, then 0. A sold option is the "
    "mirror image below the horizontal axis. Not on the formula sheet.",
    f"<p><b>Step 1: the axes.</b> {ST} on the horizontal axis, payoff on the vertical axis.</p>"
    "<p><b>Step 2: mark the strike price</b> on the horizontal axis. The line has its only kink there.</p>"
    f"<p><b>Step 3: find the side that pays.</b> A call pays to the right of the strike, a put to the left.</p>"
    f"<p><b>Step 4: the value at {ST} = 0.</b> Put zero into the formula. That is where the line meets the vertical axis.</p>"
    "<p><b>Step 5: bought or sold?</b> A sold option is flipped below the axis.</p>"
    "<p><b>Watch out:</b> do not draw the premium into a payoff plot.</p>")


@familie("opsjon-tegn", tema="opsjon", antall=10, tittel="Draw the payoff of one option", hjelp=TEGN_HJELP)
@_former("opsjon-tegn", [("ord", "+P"), ("ord", "-P"), ("ord", "+C"), ("ord", "-C"), ("Nordvik Energy", "-P"), ("Halden Shipping", "-C"), ("Tindra Foods", "+P"),
                         ("premie", "+P"), ("premie", "+C"), ("akser", "P")])
def _(r, form):
    slag, pos = form
    v = Val(r.choice(["$", "$", "NOK"]))
    K = r.randrange(50, 186, 5)
    if K == 100:
        raise Avvis("100 er for likt eksamen")
    if slag == "akser":
        ben = [(1, "P", K)]
        q = (f"<p>Plot on two separate charts the payoff of buying a put and the payoff of selling a put. Both have a strike price of "
             f"{v(K)} and {ST} is on the horizontal axis. Draw them on paper first.</p>"
             "<p>Where do the two lines meet the vertical axis and where do they meet the horizontal axis?</p>")
        alt = [R(f"Vertical axis: {tall(K)} and {tall(-K)}. Horizontal axis: both at {tall(K)}"),
               F(f"Vertical axis: both at {tall(K)}. Horizontal axis: {tall(K)} and {tall(-K)}",
                 "The axes are mixed up. A stock price is never negative, so no line can meet the horizontal axis at a minus."),
               F(f"Vertical axis: {tall(K)} and 0. Horizontal axis: both at {tall(K)}",
                 "The seller does not start at zero. When the stock is worthless, the holder uses the put and the seller loses the most."),
               F("Vertical axis: both at 0. Horizontal axis: both at " + tall(K),
                 "That is how two calls start. When the stock is worthless, a put is worth the most.")]
        kort = (f"<p><b>{tall(K)} and {tall(-K)} on the vertical axis, {tall(K)} on the horizontal axis.</b> With the stock at 0 the holder "
                f"gets {tall(K)} and the seller pays {tall(K)}. At {tall(K)} and above both are 0.</p>")
        full = (HVA_TEGN["P"]
                + f"<p><b>Step 1: the bought put.</b> At {ST} = 0 the payoff is {tall(K)} − 0 = {tall(K)}. It falls one for one and is 0 "
                  f"from {ST} = {tall(K)}.</p>"
                  f"<p><b>Step 2: the sold put.</b> The same line with a minus: {tall(-K)} at {ST} = 0, up to 0 at {tall(K)}, then 0.</p>"
                + _fig([(1, "P", K)], "Bought put", val=v.tegn, tekst=f"Buy one put, strike {v(K)}.")
                + _fig([(-1, "P", K)], "Sold put", val=v.tegn, tekst=f"Sell one put, strike {v(K)}.")
                + "<p><b>Check.</b> Add the two lines at any stock price. The sum is 0, since one side pays what the other side gets.</p>"
                  "<p><b>Remember:</b> the exam asks for the numbers where the lines meet the axes. Write all of them on the chart.</p>")
        return sporsmal(q, alt, kort, full)

    n, t = (1 if pos[0] == "+" else -1), pos[1]
    navn = "call" if t == "C" else "put"
    ben = [(n, t, K)]
    handling = ("buying" if n > 0 else "selling") + f" one {navn}"
    motsatt = "seller" if n > 0 else "buyer"
    if slag in NAVNELISTE:
        q = (_fig(ben, _beskriv(ben), val=v.tegn)
             + f"<p>The chart shows what one option position in {slag} pays on the expiry date. Which position is it?</p>")
        tekster = {(1, "C"): (f"Buy one call, strike {v(K)}", "A bought call is flat at zero to the left and climbs to the right of the "
                                                            "strike price."),
                   (-1, "C"): (f"Sell one call, strike {v(K)}", "A sold call is flat at zero to the left and drops to the right of the strike "
                                                              "price."),
                   (1, "P"): (f"Buy one put, strike {v(K)}", "A bought put starts high on the vertical axis and drops to zero at the strike "
                                                           "price."),
                   (-1, "P"): (f"Sell one put, strike {v(K)}", "A sold put starts below zero on the vertical axis and climbs to zero at the "
                                                             "strike price.")}
        alt = [R(tekster[(n, t)][0])] + [F(a, b) for k, (a, b) in tekster.items() if k != (n, t)]
        side = "right" if t == "C" else "left"
        kort = (f"<p><b>{_stor(_bt(n, t, K, v))}.</b> The line moves only to the {side} of the strike price, so it is a {navn}. It lies "
                f"{'above' if n > 0 else 'below'} the axis, so it is {'bought' if n > 0 else 'sold'}.</p>")
        full = (HVA_TEGN[t]
                + f"<p><b>Step 1: call or put?</b> Look for the side where something happens. The line moves to the {side} of "
                  f"{tall(K)}. {'Calls pay when the stock is high' if t == 'C' else 'Puts pay when the stock is low'}, so this is a "
                  f"{navn}.</p>"
                  f"<p><b>Step 2: bought or sold?</b> The payoff is never {'negative' if n > 0 else 'positive'}. "
                + ("A holder can always let the option expire, so the position is bought.</p>" if n > 0 else
                   "The seller can only pay, so the position is sold.</p>")
                + f"<p><b>Step 3: the strike price.</b> The kink is at {ST} = {tall(K)}. <b>{_stor(_bt(n, t, K, v))}.</b></p>"
                  f"<p><b>Check.</b> Take {ST} = {tall(K - 20 if t == 'P' else K + 20)}. The holder of the {navn} gets 20, so this line must be at "
                  f"{tall(20 * n)} there.</p>"
                  "<p><b>Remember:</b> the kink gives the strike, the side gives call or put, the sign gives bought or sold.</p>")
        return sporsmal(q, alt, kort, full)

    p = r.choice([4, 5, 6, 7, 8, 9])
    riktig = _beskriv(ben)
    f_motsatt = (_beskriv([(-n, t, K)]), f"This is the line of the {motsatt}. " + (
        "You hold the right, so your payoff can never be negative." if n > 0 else
        "You have the obligation, so your payoff can never be positive."))
    annen = "P" if t == "C" else "C"
    f_annen = (_beskriv([(n, annen, K)]), f"This is a {'put' if annen == 'P' else 'call'}. " + (
        "The question is about the right to buy, which matters when the stock ends high." if t == "C" else
        "The question is about the right to sell, which matters when the stock ends low."))
    # max glemt: den rette linjen S − K eller K − S uten knekk
    y0 = n * (-K if t == "C" else K)
    f_max = (f"{_et(y0)} at {ST} = 0, {'rises' if y0 < 0 else 'falls'} one for one through 0 at {tall(K)} and on",
             "The line has no kink. The holder does not exercise at a loss, so the payoff stays at zero on one side of the strike price.")
    if slag == "ord":
        q = (f"<p>Plot the payoff at expiry of {handling} with a strike price of {v(K)}. Put {ST} on the horizontal axis and draw the line on "
             f"paper first.</p><p>Which description fits your line, read from left to right?</p>")
        alt = [R(riktig), F(*f_motsatt), F(*f_annen), F(*f_max)]
        ekstra = ""
    else:
        q = (f"<p>You buy one {navn} with a strike price of {v(K)} for {v(p)}. Plot the <b>payoff</b> at expiry with {ST} on the "
             f"horizontal axis. Draw the line on paper first.</p><p>Which description fits your line, read from left to right?</p>")
        be = K + p if t == "C" else K - p
        gev = (f"{_et(-p)} up to {ST} = {tall(K)}, then rises one for one" if t == "C" else
               f"{_et(K - p)} at {ST} = 0, falls to {_et(-p)} at {tall(K)}, then flat")
        feil = _beskriv([(1, t, be)]) if t == "C" else f"{tall(K)} at {ST} = 0, falls to 0 at {tall(be)}, then flat"
        alt = [R(riktig),
               F(gev, "The premium has been subtracted. That is the profit line. A payoff line shows only the cash flow at expiry."),
               F(feil, "The kink is placed at the break-even price. The kink is always at the strike price, where the holder starts to "
                       "exercise."),
               F(*(f_annen if r.random() < 0.5 else f_motsatt))]
        ekstra = (f"<p><b>Step 4: the premium.</b> The {v(p)} is paid today. It would shift the <i>profit</i> line down by {tall(p)} and move "
                  f"the break-even price to {tall(be)}. The payoff line does not change.</p>")
    kort = (f"<p><b>{_stor(riktig)}.</b> " + (
        f"Below {tall(K)} nothing happens. Above it the holder {'gains' if n > 0 else 'gains and you lose'} one for one." if t == "C" else
        f"At {ST} = 0 the put is worth {tall(K)} to the holder{'' if n > 0 else ', so you lose that much'}. At {tall(K)} and above it is "
        "worthless.") + (" The premium is not drawn." if slag == "premie" else "") + "</p>")
    full = (HVA_TEGN[t]
            + f"<p><b>Step 1: the kink.</b> Mark {tall(K)} on the horizontal axis. That is where the holder starts or stops exercising.</p>"
            + (f"<p><b>Step 2: the holder's line.</b> 0 up to {tall(K)}. To the right the call pays {ST} − {tall(K)}, so the slope is +1.</p>"
               if t == "C" else
               f"<p><b>Step 2: the holder's line.</b> At {ST} = 0 the put pays {tall(K)}. The line falls with slope −1 and reaches 0 at "
               f"{tall(K)}. Then it stays there.</p>")
            + (f"<p><b>Step 3: your side.</b> You {'bought' if n > 0 else 'sold'} the option"
               + (", so this is your line.</p>" if n > 0 else ", so flip the line below the axis.</p>"))
            + ekstra
            + _fig(ben, _beskriv(ben), val=v.tegn, tekst=f"{_stor(_bt(n, t, K, v))}.")
            + f"<p><b>Check.</b> Test one price. With the stock at {tall(K + 30 if t == 'C' else K - 30)} the holder gets 30, so the line is at "
              f"{tall(30 * n)} there.</p>"
              "<p><b>Remember:</b> strike first, then the side that pays, then the sign. Write the numbers on both axes.</p>")
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# opsjon-kombi · Payoff for en kombinasjon i én kurs
# ---------------------------------------------------------------------------
HVA_KOMBI = ("<p><b>How payoffs add.</b> A portfolio of options pays the sum of what each option pays. You do not need a formula for the "
             "whole package. Take the stock price at expiry, find each position's cash flow and add them with the right signs.</p>")


@familie("opsjon-kombi", tema="opsjon", antall=10, tittel="Payoff of a combination at one stock price",
         hjelp=hjelp3(
             "Several positions on the same stock expire on the same day. Find what the whole package pays you at one stock price.",
             f"Bought call max({ST} − K, 0), bought put max(K − {ST}, 0), a share {ST}. Put a minus in front of what you have sold and "
             "multiply by the number. The payoff of the package is the sum.",
             "<p><b>Step 1: list the positions</b> with a plus for what you bought and a minus for what you sold.</p>"
             "<p><b>Step 2: which options are used?</b> Compare the stock price with each strike price. An option that is out of the money "
             "counts as zero, never as a negative number.</p>"
             "<p><b>Step 3: one payoff per position.</b> Remember the number of options.</p>"
             "<p><b>Step 4: add.</b></p>"
             "<p><b>Watch out:</b> a share you own pays its full price, not a difference.</p>"))
@_former("opsjon-kombi", ["bear", "straddle", "butterfly", "protective", "bull", "collar", "ratio", "strangle", "covered", "condor"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    k = _strikes(r, form)
    ben = STRAT[form](k)
    under, over = k[0] - r.randrange(6, 33), k[-1] + r.randrange(6, 33)
    S = {"bear": under, "straddle": r.choice([under, over]), "butterfly": k[1] + r.randrange(3, max(4, k[1] - k[0] - 2)) if len(k) > 2 else 0,
         "protective": under, "bull": over, "collar": over, "ratio": under,
         "strangle": k[0] + r.randrange(3, max(4, k[-1] - k[0] - 2)), "covered": over,
         "condor": k[2] + r.randrange(2, max(3, k[-1] - k[-2] - 1)) if len(k) > 3 else 0}[form]
    if S < 10 or S in k:
        raise Avvis("kursen passer ikke")
    svar = _pay(ben, S)
    q_navn = r.choice(NAVNELISTE)
    antall_ops = sum(1 for _, t, _ in ben if t in "CP")
    felles = "All options are European and expire on the same day." if antall_ops > 1 else "The option is European."
    q = (f"<p>You set up this position in {q_navn} today: {_bliste(ben, v)}. {felles}</p>"
         f"<p>On the expiry date the stock trades at {v(S)}. What is the combined payoff?"
         f"{' Use a minus sign if you pay.' if form == 'ratio' else ''}</p>")
    uten_salg = sum(n * _verdi(t, K, S) for n, t, K in ben if n > 0)
    pluss_salg = sum(abs(n) * _verdi(t, K, S) for n, t, K in ben)
    ett_salg = sum((1 if n > 0 else -1) * _verdi(t, K, S) for n, t, K in ben)
    uten_max = sum(n * {"C": S - (K or 0), "P": (K or 0) - S, "S": S}[t] for n, t, K in ben)
    uten_aksje = sum(n * _verdi(t, K, S) for n, t, K in ben if t != "S")
    har_salg, har_aksje = any(n < 0 for n, _, _ in ben), any(t == "S" for _, t, _ in ben)
    kand = [
        (uten_salg if har_salg else None, "What you sold is missing. The holder exercises against you, so it costs you money at this stock "
                                          "price."),
        (uten_aksje if har_aksje else None, "The share is missing. You own it and can sell it at the market price."),
        (ett_salg if any(n < -1 for n, _, _ in ben) else None, "Only one of the two sold options has been counted."),
        (uten_max, "An option that ends out of the money has been given a negative payoff. The holder just lets it expire, so it counts as "
                   "zero."),
        (pluss_salg if har_salg else None, "The options you sold have been added. They must be subtracted, since you are the one who pays."),
        (S if har_aksje else None, "Only the share has been counted. The options change what you end up with at this stock price."),
        (-svar if svar else None, "The signs are turned. A plus is what you bought and a minus is what you sold."),
        (abs(S - k[0]) if form in ("strangle", "straddle") else None, "This is the distance to one strike price. Check first whether that "
                                                                   "option is used at all."),
        (abs(S - k[-1]) if form == "strangle" else None, "This is the distance to one strike price. Check first whether that option is used "
                                                         "at all."),
        (2 * svar if form == "straddle" else None, "Both options have been counted as if they pay. Only one of them can be in the money at a "
                                                  "time."),
    ]
    feller = _velg(svar, kand, mind=0.9)
    rader, led = [], []
    for n, t, K in ben:
        x = n * _verdi(t, K, S)
        led.append(x)
        if t == "S":
            regn = tall(S)
        else:
            d1 = f"max({tall(S)} − {tall(K)}, 0)" if t == "C" else f"max({tall(K)} − {tall(S)}, 0)"
            regn = ("" if n == 1 else MINUS if n == -1 else f"{MINUS if n < 0 else ''}{_et(abs(n))} × ") + d1
        rader.append([_merke(n, t, K), regn, tall(x)])
    rader.append(["<b>Sum</b>", "", f"<b>{tall(svar)}</b>"])
    sumtekst = " ".join((("+ " if x >= 0 else MINUS + " ") if i else ("" if x >= 0 else MINUS)) + tall(abs(x)) for i, x in enumerate(led))
    kort = f"<p><b>{v(svar)}.</b> With the stock at {tall(S)}: {sumtekst} = {tall(svar)}, in the order the positions are listed.</p>"
    merknad = {
        "bear": f"Below both strikes the two puts move together, so the package pays the distance between the strikes, {tall(k[-1])} − {tall(k[0])}, however far the stock falls.",
        "bull": f"Above both strikes the two calls move together, so the package pays the distance between the strikes, {tall(k[-1])} − {tall(k[0])}, however far the stock rises.",
        "straddle": "Only one of the two options can be in the money at a time. The package pays the distance from the strike price in either direction.",
        "strangle": "Between the two strikes neither option is used. The stock has not moved enough, so the package pays nothing.",
        "protective": "The put pays exactly what the share lacks up to the strike price. You can never end up with less.",
        "covered": "What the share gains above the strike price goes to the holder of the call. You can never end up with more.",
        "collar": "What the share gains above the higher strike goes to the holder of the call. The put is not used.",
        "butterfly": "Past the middle strike the two sold calls take away more than the first call gives, so the payoff falls again.",
        "condor": "Past the third strike two sold calls work against one bought call, so the payoff falls again.",
        "ratio": f"You sold two puts and bought one. Below {tall(k[0])} the two sold puts lose more than the bought put gains.",
    }[form]
    full = (HVA_KOMBI
            + "<p><b>Step 1: the positions and their payoffs.</b></p>" + _tab(["Position", "Payoff rule", "Payoff"], rader)
            + "<p>A plus is bought and a minus is sold. C is a call, P is a put and S is the share, with the strike price in brackets.</p>"
            + f"<p><b>Step 2: add.</b> {sumtekst} = <b>{v(svar)}</b>.</p>"
            + _fig(ben, _beskriv(ben), val=v.tegn, tekst="The combined payoff for every stock price.")
            + f"<p><b>Check.</b> {merknad}</p>"
              "<p><b>Remember:</b> one stock price, one row per position, signs from bought and sold.</p>")
    return sporsmal(q, _alt(svar, feller, _et), kort, full, tall=tallsvar(enhet=v.tegn, rel=0.001, abs=0.02))


# ---------------------------------------------------------------------------
# opsjon-sum · Tegningen av summen (tekstsvar)
# ---------------------------------------------------------------------------
HVA_SUM = ("<p><b>How a combined line is drawn.</b> At every stock price the package pays the sum of what the positions pay. The slopes "
           "add up as well. So the sum can only bend at a strike price and it is a straight line between two strike prices.</p>")

# Galne tegninger: posisjonene som ville gitt dem, og hvilken feil det er
def _sumfeller(form, k):
    a, b = k[0], k[-1]
    if form == "bear":
        return [([(1, "P", b)], "The put you sold is missing. Below the lower strike price its holder exercises against you."),
                ([(1, "P", b), (1, "P", a)], "Both puts have been added. You sold the one with the lower strike price, so it is subtracted."),
                ([(-1, "P", b), (1, "P", a)], "The signs are turned. You bought the put with the higher strike price."),
                ([(1, "C", a), (-1, "C", b)], "This is made of calls. Puts pay when the stock ends low, so the money comes on the left side.")]
    if form == "bull":
        return [([(1, "C", a)], "The call you sold is missing. Above the higher strike price its holder exercises against you."),
                ([(1, "C", a), (1, "C", b)], "Both calls have been added. You sold the one with the higher strike price, so it is subtracted."),
                ([(1, "P", b), (-1, "P", a)], "This is made of puts. Calls pay when the stock ends high, so the money comes on the right side."),
                ([(-1, "C", a), (1, "C", b)], "The signs are turned. You bought the call with the lower strike price.")]
    if form == "protective":
        return [([(1, "P", a)], "The share is missing. You own it, so its full price is part of the payoff."),
                ([(1, "C", a)], "The shape is right, but the level is wrong. With the stock at zero the put still gives you the strike price."),
                ([(1, "S", None), (-1, "C", a)], "This is the share with a call you sold. Here you bought a put."),
                ([(1, "S", None)], "The put is missing. It pays when the stock ends below the strike price.")]
    if form == "covered":
        return [([(-1, "C", a)], "The share is missing. You own it, so its full price is part of the payoff."),
                ([(1, "S", None), (1, "C", a)], "The call has been bought here. You sold it, so its payoff is subtracted."),
                ([(1, "S", None), (1, "P", a)], "This is the share with a put you bought. Here you sold a call."),
                ([(-1, "P", a)], "The shape is right, but the level is wrong. With the stock at zero you own a worthless share and owe nothing.")]
    if form == "straddle":
        return [([(1, "C", a)], "The put is missing. It pays when the stock ends below the strike price."),
                ([(-1, "C", a), (-1, "P", a)], "This is the line of the seller of both options. You bought them, so you never pay at expiry."),
                ([(1, "C", a), (-1, "P", a)], "The put has been subtracted. You bought it, so it is added."),
                ([(1, "P", a), (-1, "P", a)], "The two options do not cancel. When one of them is worthless, the other one pays.")]
    if form == "strangle":
        return [([(1, "P", b), (1, "C", a)], "The strike prices are swapped. The put has the lower strike price and the call the higher."),
                ([(1, "P", a), (1, "C", a)], "Both options have been drawn with the same strike price. Between the two strike prices neither pays."),
                ([(1, "P", a), (-1, "C", b)], "The call has been subtracted. You bought it, so it is added."),
                ([(-1, "P", a), (-1, "C", b)], "This is the line of the seller of both options. You bought them, so you never pay at expiry.")]
    if form == "collar":
        return [([(1, "P", a), (-1, "C", b)], "The share is missing. You own it, so its full price is part of the payoff."),
                ([(1, "S", None), (1, "P", a)], "The call you sold is missing. Above the higher strike price the gains go to its holder."),
                ([(1, "S", None), (-1, "C", b)], "The put is missing. It gives you a floor under the value."),
                ([(1, "C", a), (-1, "C", b)], "The shape is right, but the level is wrong. With the stock at zero the put still gives you the lower strike price.")]
    if form == "butterfly":
        return [([(1, "C", a), (-1, "C", k[1]), (1, "C", b)], "Only one call has been sold at the middle strike price. You sold two."),
                ([(1, "C", a), (-2, "C", k[1])], "The last call is missing. It stops the fall at the highest strike price."),
                ([(1, "C", a), (-1, "C", b)], "The two sold calls are missing. They turn the line down at the middle strike price."),
                ([(-1, "C", a), (2, "C", k[1]), (-1, "C", b)], "The signs are turned. You bought the two outer calls and sold the two in the middle.")]
    if form == "syntetisk":
        return [([(1, "C", a), (1, "P", a)], "The put has been added. You sold it, so its payoff is subtracted."),
                ([(1, "C", a)], "The put you sold is missing. Below the strike price its holder exercises against you."),
                ([(1, "S", None)], "This is the line of the share alone. The package lies below it by the strike price everywhere."),
                ([(-1, "C", a), (1, "P", a)], "The signs are turned. You bought the call and sold the put.")]
    return [([(1, "P", a)], "This is the buyer alone. The seller pays exactly the same amount."),            # null: samme put kjøpt og solgt
            ([(-1, "P", a)], "This is the seller alone. The buyer receives exactly the same amount."),
            ([(2, "P", a)], "The seller's payoff has been added with a plus. It is negative, so the two cancel.")]


@familie("opsjon-sum", tema="opsjon", antall=10, tittel="Draw the payoff of a combination",
         hjelp=hjelp3(
             "You draw each position on the same chart and then the line for the whole package. The question is about the shape of that last line.",
             f"Between two strike prices every position is a straight line, so the sum is one too. Add the payoffs at {ST} = 0 and at each strike "
             "price, then add the slopes to the right of the last one. Not on the formula sheet.",
             "<p><b>Step 1: mark all the strike prices</b> on the horizontal axis. They split it into zones.</p>"
             "<p><b>Step 2: one line per position.</b> Write each payoff in each zone, for example K − S<sub>T</sub> for a put in the money and 0 "
             "outside. Minus in front of what you sold. A share you own is S<sub>T</sub> everywhere.</p>"
             "<p><b>Step 3: add down each column.</b> The S<sub>T</sub> terms often cancel. Then the sum is flat in that zone.</p>"
             "<p><b>Step 4: draw the sum</b> and write the numbers at each kink on both axes.</p>"
             "<p><b>Watch out:</b> never start with the name of the strategy. Start with the zones.</p>"))
@_former("opsjon-sum", ["bear", "protective", "straddle", "null", "bull", "covered", "strangle", "collar", "butterfly", "syntetisk"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    k = _strikes(r, "straddle" if form in ("null", "syntetisk") else form, lav=50, gap=(20, 25, 30, 40))
    ben = {"null": lambda: [(1, "P", k[0]), (-1, "P", k[0])], "syntetisk": lambda: [(1, "C", k[0]), (-1, "P", k[0])]}.get(form, lambda: STRAT[form](k))()
    riktig = _beskriv(ben)
    feller = _sumfeller(form, k)
    if len(feller) > 3:                                        # den første fella er den vanligste feilen
        rest = feller[1:]
        r.shuffle(rest)
        feller = feller[:1] + rest[:2]
    tekster = [riktig] + [_beskriv(b) for b, _ in feller]
    if len(set(tekster)) < 4 or any(_lik(ben, b) for b, _ in feller):
        raise Avvis("to like tegninger")
    if form == "null":
        q = (f"<p>One investor buys a put with a strike price of {v(k[0])}. Another investor sells the same put. Plot the payoff of each on the "
             "same chart together with the sum of the two. Draw it on paper first.</p><p>Which description fits the sum?</p>")
    else:
        q = (f"<p>You {_bliste(ben, v)}. The option{'s' if sum(t != 'S' for _, t, _ in ben) > 1 else ''} expire{'' if sum(t != 'S' for _, t, _ in ben) > 1 else 's'} in one year. "
             "Plot the payoff of each position at expiry on the same chart together with the sum. Draw it on paper first.</p>"
             "<p>Which description fits the sum, read from left to right?</p>")
    alt = [R(riktig)] + [F(_beskriv(b), t) for b, t in feller]
    ks = _knekk(ben)
    hvorfor = {
        "bear": f"Below {tall(k[0])} the two puts move together, so what one gains the other takes. Only the distance {tall(k[-1])} − {tall(k[0])} is left.",
        "bull": f"Above {tall(k[-1])} the two calls move together, so only the distance {tall(k[-1])} − {tall(k[0])} is left.",
        "protective": f"Below {tall(k[0])} the put pays exactly what the share lacks. Above it you just own the share.",
        "covered": f"Above {tall(k[0])} the holder of the call takes every gain on the share. Below it you just own the share.",
        "straddle": f"To the left the put pays, to the right the call pays. Only at exactly {tall(k[0])} do you get nothing.",
        "strangle": f"The put pays below {tall(k[0])}, the call above {tall(k[-1])}. Between them neither pays.",
        "collar": f"The put holds the value at {tall(k[0])}. The sold call holds it at {tall(k[-1])}. Between them you just own the share.",
        "butterfly": f"The first call rises, the two sold calls turn the line down at {tall(k[1] if len(k) > 1 else 0)} and the last call stops it at zero.",
        "null": "At every stock price the seller pays what the buyer gets, so the sum is zero.",
        "syntetisk": f"Above {tall(k[0])} the call pays {ST} − {tall(k[0])}. Below it you owe {tall(k[0])} − {ST}, which is the same straight line.",
    }[form]
    kort = f"<p><b>{_stor(riktig)}.</b> {hvorfor}</p>"
    punkter = "".join(f"<li>{_merke(*b)}: {_beskriv([b])}.</li>" for b in ben)
    prøve = {"bear": (k[0] + k[-1]) / 2, "bull": k[-1] + 10, "protective": k[0] - 20, "covered": k[0] + 20, "straddle": k[0] - 20, "null": k[0] - 20, "syntetisk": k[0] - 20,
             "strangle": k[-1] + 10, "collar": k[0] - 10, "butterfly": k[1] + 10 if len(k) > 1 else 0}[form]
    ledd = [n * _verdi(t, K, prøve) for n, t, K in ben]
    regn = " ".join((("+ " if x >= 0 else MINUS + " ") if i else ("" if x >= 0 else MINUS)) + _et(abs(x)) for i, x in enumerate(ledd))
    fig = (_fig(ben, _beskriv(ben), val=v.tegn, tekst="The sum. The two sold calls make the peak.") if form == "butterfly" else _figsum(ben, v))
    full = (HVA_SUM
            + f"<p><b>Step 1: each line alone.</b></p><ul>{punkter}</ul><p>A plus is bought and a minus is sold. C is a call, P a put"
              f"{' and S the share' if any(t == 'S' for _, t, _ in ben) else ''}. The strike price stands in brackets.</p>"
              "<p><b>Step 2: add zone by zone.</b></p>" + _sonetabell(ben)
            + f"<p><b>Step 3: draw the sum.</b> {_stor(riktig)}. {hvorfor}</p>" + fig
            + f"<p><b>Check.</b> Take {ST} = {_et(prøve)}: {regn} = {_et(_pay(ben, prøve))}. The line must pass through that point.</p>"
            + ("<p><b>Remember:</b> an option is a zero-sum game between buyer and seller. Say that sentence when the exam asks for the sum.</p>"
               if form == "null" else
               f"<p><b>Remember:</b> a bought call and a sold put with the same strike price pay {ST} − K. That is a share minus the strike price and the reason why put-call parity holds.</p>"
               if form == "syntetisk" else
               f"<p><b>Remember:</b> the sum bends only at strike prices{' (here ' + _og(_et(x) for x in ks) + ')' if ks else ''}. Write the numbers on both axes at each kink.</p>"))
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# opsjon-navn · Navnet på strategien og formålet (tekstsvar)
# ---------------------------------------------------------------------------
SER_UT = {
    "protective": "a protective put is flat at the strike price to the left and rises one for one to the right",
    "covered": "a covered call starts at zero, rises one for one and is flat above the strike price",
    "straddle": "a long straddle pays on both sides and touches zero at one single strike price",
    "strangle": "a long strangle pays on both sides and is zero on a whole stretch between two strike prices",
    "bull": "a bull spread is zero to the left, rises between two strike prices and is flat to the right",
    "bear": "a bear spread is flat above zero to the left, falls between two strike prices and is zero to the right",
    "butterfly": "a butterfly spread is zero on both sides with a peak in the middle",
    "collar": "a collar is flat to the left and flat to the right, with both levels at a strike price and none at zero",
}
LAGET_AV = {
    "protective": "the share and a put you buy", "covered": "the share and a call you sell",
    "straddle": "a call and a put you buy with the same strike price", "strangle": "a put you buy and a call you buy with a higher strike price",
    "bull": "a call you buy and a call you sell with a higher strike price", "bear": "a put you buy and a put you sell with a lower strike price",
    "butterfly": "two calls you buy and two calls you sell with the strike price in the middle",
    "collar": "the share, a put you buy and a call you sell with a higher strike price",
}
BRUK = {
    "protective": "It protects a share you own against a fall and keeps the upside",
    "covered": "It earns a premium today in return for the gains above the strike price",
    "straddle": "It bets on a large move when you do not know the direction",
    "strangle": "It bets on a very large move in either direction at a low cost",
    "bull": "It bets on a moderate rise and costs less than the call alone",
    "bear": "It bets on a moderate fall and costs less than the put alone",
    "butterfly": "It bets that the stock ends close to the middle strike price",
    "collar": "It locks the value of a share between a floor and a cap",
}
SKRIV = {   # setningen du kan skrive på eksamen
    "protective": "It is called a protective put. The purpose is to protect yourself against a fall in the price of a share you own, while you keep "
                  "the gains if it rises.",
    "covered": "It is called a covered call. The purpose is to earn the premium today when you own the share and do not expect it to end far above "
               "the strike price.",
    "straddle": "It is called a long straddle. The purpose is to bet on, or protect yourself against, large volatility when you do not know which way "
                "the stock will move.",
    "strangle": "It is called a long strangle. The purpose is to bet on a very large move in either direction. It is cheaper than a straddle since "
                "both options start out of the money.",
    "bull": "It is called a bull spread. The purpose is to bet on a moderate rise. The call you sell makes it cheaper, but it caps the gain.",
    "bear": "It is called a bear spread. The purpose is to bet on a moderate fall. The put you sell makes it cheaper, but it caps the gain.",
    "butterfly": "It is called a butterfly spread. The purpose is to bet that the stock stays close to the middle strike price, at a low cost.",
    "collar": "It is called a collar. The purpose is to lock the value of a share you own between a floor and a cap. The call you sell helps to pay "
              "for the put.",
}
NAVNFELLER = {   # (navn, formål, forklaring): rett navn med galt formål, galt navn med rett formål, naboen
    "protective": [
        (FULLT["protective"], BRUK["covered"], "The name is right, but this is the purpose of a covered call. There you sell an option. Here you buy one."),
        (FULLT["covered"], BRUK["protective"], "The purpose is right, but a covered call is the share and a call you sell. Here you buy a put."),
        (FULLT["straddle"], BRUK["straddle"], "A straddle is a call and a put with the same strike price. Here you own the share, so you win only when it rises.")],
    "covered": [
        (FULLT["covered"], "It protects a share you own against a large fall", "The name is right, the purpose is not. The premium is only a small cushion. In a large "
                                                                             "fall you still lose almost everything."),
        (FULLT["protective"], BRUK["protective"], "A protective put is the share and a put you buy. Here you sell a call, so you have no floor."),
        (FULLT["collar"], BRUK["collar"], "A collar also has a put you buy. Here nothing protects you when the stock falls.")],
    "straddle": [
        (FULLT["straddle"], "It bets that the stock will hardly move", "The name is right, but the purpose is turned around. You paid two premiums, so you lose the most "
                                                                       "when the stock stands still. The seller makes that bet."),
        (FULLT["strangle"], BRUK["strangle"], "A strangle has two different strike prices. Here both options have the same one."),
        (FULLT["butterfly"], BRUK["butterfly"], "A butterfly needs three strike prices and two options you sell. Here you only buy.")],
    "bear": [
        (FULLT["bear"], "It pays more and more the further the stock falls", "The name is right, the purpose is not. The put you sold caps the payoff at the distance "
                                                                             "between the strike prices."),
        (FULLT["bull"], BRUK["bull"], "A bull spread pays when the stock ends high. Here you bought the put with the higher strike price, so you are paid when the stock "
                                      "ends low."),
        (FULLT["protective"], BRUK["protective"], "There is no share in this position. Without the share there is nothing to protect.")],
    "bull": [
        (FULLT["bull"], "It gives the full upside with a smaller premium", "The name is right, the purpose is not. The call you sold takes every gain above the higher "
                                                                          "strike price."),
        (FULLT["bear"], BRUK["bear"], "A bear spread pays when the stock ends low. Here you bought the call with the lower strike price, so you are paid when the stock "
                                      "ends high."),
        (FULLT["covered"], BRUK["covered"], "A covered call contains the share. Here you own a call instead and you pay a premium today.")],
}


@familie("opsjon-navn", tema="opsjon", antall=12, tittel="Name the strategy and its purpose",
         hjelp=hjelp3(
             "Every common combination of options has a name and a purpose. The exam asks for both, right after the drawing.",
             "Look at four things: what happens to the left, what happens to the right, how many strike prices there are and whether the lowest level "
             "is zero or a strike price. If the lowest level is far above zero, the share is part of the package.",
             "<p><b>Step 1: read the shape</b> from left to right. If you only have the positions, make a zone table first.</p>"
             "<p><b>Step 2: which side pays?</b> Both sides: straddle or strangle. Only when the stock ends high: a bull spread or something with the "
             "share. Only when it ends low: a bear spread. Only in the middle: a butterfly.</p>"
             "<p><b>Step 3: count the strike prices.</b> One gives a straddle, a protective put or a covered call. Two gives a spread, a strangle or a "
             "collar. Three gives a butterfly.</p>"
             "<p><b>Step 4: the purpose.</b> Ask who would be happy with this payoff. Someone who owns the share? Someone who expects a large move? "
             "Someone who wants a cheaper bet?</p>"))
@_former("opsjon-navn", [("fig", "bear"), ("ben", "protective"), ("tab", "bull"), ("fig", "covered"), ("ben", "straddle"), ("fig", "strangle"),
                         ("tab", "collar"), ("ben", "bear"), ("fig", "butterfly"), ("ben", "covered"), ("tab", "straddle"), ("ben", "bull")])
def _(r, form):
    slag, s = form
    v = Val(r.choice(["$", "$", "NOK"]))
    k = _strikes(r, s, lav=50, gap=(20, 25, 30, 40))
    ben = STRAT[s](k)
    selskap = NAVNELISTE[list(STRAT).index(s)]
    if slag == "ben":
        q = (f"<p>You {_bliste(ben, v)}. The underlying stock is {selskap} and the options expire on the same day.</p>".replace(
            "the options expire on the same day", "the option expires in one year" if sum(t != "S" for _, t, _ in ben) == 1 else "the options expire on the same day")
             + "<p>What is this strategy called and what is it for?</p>")
        alt = [R(f"{FULLT[s]}. {BRUK[s]}")] + [F(f"{n}. {b}", t) for n, b, t in NAVNFELLER[s]]
    else:
        naboer = {"bear": ["bull", "protective", "butterfly"], "covered": ["protective", "collar", "bull"], "strangle": ["straddle", "butterfly", "collar"],
                  "butterfly": ["straddle", "strangle", "bull"], "bull": ["bear", "covered", "collar"], "collar": ["bull", "protective", "strangle"],
                  "straddle": ["strangle", "butterfly", "protective"]}[s]
        alt = [R(FULLT[s])] + [F(FULLT[n], f"This does not fit: {SER_UT[n]}.") for n in naboer]
        if slag == "fig":
            q = (_fig(ben, _beskriv(ben), val=v.tegn)
                 + f"<p>The chart shows what a combination of positions in {selskap} pays at expiry. What is the strategy called?</p>")
        else:
            g = k[-1] - k[0] if len(k) > 1 else r.choice([20, 25, 30])
            punkt = [k[0] - g, k[0], (k[0] + k[-1]) / 2, k[-1], k[-1] + g, k[-1] + 2 * g] if len(k) > 1 else \
                [k[0] - 2 * g, k[0] - g, k[0], k[0] + g, k[0] + 2 * g]
            if punkt[0] < 5:
                raise Avvis("kursen blir for lav")
            q = (f"<p>The table shows what a combination of positions in {selskap} pays at expiry.</p>"
                 + _tab([f"Stock price {ST}", "Payoff"], [[v(x), v(_pay(ben, x))] for x in punkt], tallfra=0)
                 + "<p>What is the strategy called?</p>")
    form_ = SER_UT[s]
    kort = {
        "protective": f"The put pays what the share lacks below {tall(k[0])}, so the package is never worth less. Above {tall(k[0])} you follow the share.",
        "covered": f"You own the share up to {tall(k[0])}. Above that the holder of the call takes the gains, so you end at {tall(k[0])}.",
        "straddle": f"The put pays when the stock falls below {tall(k[0])} and the call when it rises above. You need a move, not a direction.",
        "strangle": f"You are paid below {tall(k[0])} and above {tall(k[-1])}, with nothing in between.",
        "bull": f"The payoff climbs from {tall(k[0])} and stops at {tall(k[-1] - k[0])} once the stock passes {tall(k[-1])}.",
        "bear": f"The payoff is {tall(k[-1] - k[0])} when the stock ends below {tall(k[0])} and zero above {tall(k[-1])}.",
        "butterfly": f"The payoff peaks at {tall(k[1] if len(k) > 1 else 0)} and is zero outside {tall(k[0])} and {tall(k[-1])}.",
        "collar": f"The lowest value is {tall(k[0])} and the highest {tall(k[-1])}. Neither is zero. This is a share with a floor and a cap.",
    }[s]
    fig = _figsum(ben, v) if slag == "ben" else (_fig(ben, _beskriv(ben), val=v.tegn, tekst="The same payoff as a chart.") if slag == "tab" else "")
    tell = {"protective": "one strike price and a floor at that price", "covered": "one strike price and a cap at that price",
            "straddle": "one strike price and money on both sides", "strangle": "two strike prices and money on both sides",
            "bull": "two strike prices, zero to the left and a cap to the right", "bear": "two strike prices, a cap to the left and zero to the right",
            "butterfly": "three strike prices and money only in the middle",
            "collar": "two strike prices, a floor to the left and a cap to the right, both well above zero"}[s]
    full = ("<p><b>What a strategy name tells.</b> Traders give names to combinations they use often. The name follows from the shape of the payoff. The "
            "purpose follows from who would like that shape.</p>"
            + ("<p><b>Step 1: the payoff zone by zone.</b></p>" + _sonetabell(ben) if slag != "fig" else
               f"<p><b>Step 1: read the chart.</b> From left to right: {_beskriv(ben)}.</p>")
            + fig
            + f"<p><b>Step 2: the signs to look for.</b> You see {tell}.</p>"
              f"<p><b>Step 3: the name.</b> {_stor(form_)}. It is made of {LAGET_AV[s]}{'' if slag == 'ben' else ': ' + _og(_merke(*b) for b in ben)}.</p>"
              f"<p><b>Step 4: what to write on the exam.</b> “{SKRIV[s]}”</p>"
            + (f"<p><b>Check.</b> Take a stock price far to the left and one far to the right. The package pays {v(_pay(ben, 0))} with the stock at 0 and "
               f"{v(_pay(ben, k[-1] * 2))} with the stock at {tall(k[-1] * 2)}. That is the shape of a {FULLT[s].lower()}.</p>")
            + "<p><b>Remember:</b> name and purpose are two separate points. Always write both.</p>")
    return sporsmal(q, alt, f"<p><b>{FULLT[s]}.</b> {kort}</p>", full)


# ---------------------------------------------------------------- realistiske premier
def _bs(t, S, K, r, T, sig):
    """Black-Scholes, bare brukt til å trekke premier som henger sammen. Avrundet til nærmeste 0.05."""
    rc = math.log(1 + r)
    d1 = (math.log(S / K) + (rc + sig * sig / 2) * T) / (sig * math.sqrt(T))
    d2 = d1 - sig * math.sqrt(T)
    N = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
    c = S * N(d1) - K * (1 + r) ** -T * N(d2)
    x = c if t == "C" else c - S + K * (1 + r) ** -T
    return max(rund(round(x * 20) / 20, 2), 0.05)


def _marked(r, K0):
    """Et marked rundt kursen K0: aksjekurs, rente og volatilitet. Kursen er et helt tall nær K0."""
    S0 = K0 + r.randrange(-6, 7)
    return S0, r.choice([0.02, 0.03, 0.04, 0.05]), r.choice([0.2, 0.25, 0.3, 0.35])


# ---------------------------------------------------------------------------
# opsjon-gevinst · Gevinst og break-even
# ---------------------------------------------------------------------------
HVA_GEVINST = ("<p><b>Payoff and profit.</b> The payoff is the cash flow on the expiry date. The profit also counts what you paid or received "
               "today. So the profit is the payoff minus what the position cost. At the break-even price the payoff is exactly as large as the "
               "cost.</p>")


@familie("opsjon-gevinst", tema="opsjon", antall=10, tittel="Profit and break-even price",
         hjelp=hjelp3(
             "Profit counts two dates: the premium today and the cash flow at expiry. The break-even price is the stock price where the two cancel.",
             f"Profit = payoff at expiry − net cost today. A premium you receive counts as a negative cost. For the break-even price, set the "
             f"payoff equal to the net cost and solve for {ST}. Interest on the premium is ignored. Not on the formula sheet.",
             "<p><b>Step 1: the net cost today.</b> Add what you pay and subtract what you receive. A share you buy is part of the cost.</p>"
             "<p><b>Step 2: the payoff at expiry</b> for the stock price in the question. For a break-even price, write the payoff as an expression in "
             "the zone where the line crosses.</p>"
             "<p><b>Step 3: the difference.</b> Payoff minus net cost is the profit. For a break-even price, set it to zero.</p>"
             "<p><b>Watch out:</b> exercise whenever the option is in the money, even when you still lose money in total. You get some of the premium "
             "back.</p>"))
@_former("opsjon-gevinst", ["call_tap", "straddle_opp", "bear_be", "protective_be", "bull_gev", "solgt_put", "strangle_ned", "covered_gev",
                            "put_be", "straddle_n"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    K = r.randrange(60, 171, 5)
    S0, rf, sig = _marked(r, K)
    pr = lambda t, k: _bs(t, S0, k, rf, 1, sig)
    selskap = r.choice(NAVNELISTE)
    vis = v
    if form == "call_tap":
        C = pr("C", K)
        S = K + r.randrange(2, max(3, int(C) - 1))
        if C < 5:
            raise Avvis("for billig")
        ben, kost, svar, fig_be = [(1, "C", K)], C, S - K - C, K + C
        vis = _b
        q = (f"<p>You buy one call on {selskap} with a strike price of {v(K)} for {v(C, 2)}. On the expiry date the stock trades at {v(S)}. Ignore interest "
             "on the premium.</p><p>What is your profit? Use a minus sign for a loss.</p>")
        kand = [(S - K, "This is the payoff. The premium you paid must be subtracted."),
                (-C, "You have let the call expire. It is in the money, so you exercise and get part of the premium back."),
                (S - K + C, "The premium has been added. You paid it, so it is subtracted.")]
        regn = f"Payoff {tall(S)} − {tall(K)} = {tall(S - K)}. Profit {tall(S - K)} − {tall(C, 2)} = {tall(svar, 2)}"
        kort = "You exercise even though you lose money in total. Without exercising you would lose the whole premium."
        sjekk = f"The break-even price is {tall(K)} + {tall(C, 2)} = {tall(K + C, 2)}. The stock ended below it, so a loss is right."
    elif form == "put_be":
        P = pr("P", K)
        if P < 3 or abs(S0 - K) < 3:
            raise Avvis("for likt")
        ben, kost, svar = [(1, "P", K)], P, K - P
        q = (f"<p>{selskap} trades at {v(S0)}. You buy one put with a strike price of {v(K)} for {v(P, 2)}. Ignore interest on the premium.</p>"
             "<p>At which stock price on the expiry date do you break even?</p>")
        kand = [(K + P, "This is the break-even price of a call. A put earns money when the stock falls."),
                (S0 - P, "You have measured from the stock price today. The payoff of a put is measured from the strike price."),
                (K, "At the strike price the payoff is zero, so you have lost the whole premium.")]
        regn = f"{tall(K)} − {ST} = {tall(P, 2)}, so {ST} = {tall(K)} − {tall(P, 2)} = {tall(svar, 2)}"
        kort = "The put must pay back the premium. It does so when the stock ends that far below the strike price."
        sjekk = f"With the stock at {tall(svar, 2)} the put pays {tall(P, 2)}. That is exactly the premium."
    elif form == "solgt_put":
        P = pr("P", K)
        S = K - r.randrange(int(P) + 4, int(P) + 22)
        if P < 4:
            raise Avvis("for billig")
        ben, kost, svar = [(-1, "P", K)], -P, P - (K - S)
        vis = _b
        q = (f"<p>You sell one put on {selskap} with a strike price of {v(K)} and receive {v(P, 2)}. On the expiry date the stock trades at {v(S)}. Ignore "
             "interest on the premium.</p><p>What is your profit? Use a minus sign for a loss.</p>")
        kand = [(-(K - S), "This is the payoff. You also received the premium, so the loss is smaller."),
                (K - S - P, "This is the profit of the buyer. Your profit is the same number with the opposite sign."),
                (-(K - S) - P, "The premium has been subtracted. You sold the option, so you received it.")]
        regn = f"Payoff −({tall(K)} − {tall(S)}) = {tall(S - K)}. Profit {tall(S - K)} + {tall(P, 2)} = {tall(svar, 2)}"
        kort = "The holder exercises and you must buy the share at the strike price. The premium covers part of the loss."
        sjekk = f"The buyer earns {tall(K - S)} − {tall(P, 2)} = {tall(-svar, 2)}. Your profit is the same with a minus, so the two sum to zero."
    elif form == "straddle_opp":
        C, P = pr("C", K), pr("P", K)
        kost = rund(C + P, 2)
        ben, svar = [(1, "C", K), (1, "P", K)], K + kost
        q = (f"<p>You buy one call for {v(C, 2)} and one put for {v(P, 2)} on {selskap}. Both have a strike price of {v(K)} and expire on the same day. Ignore "
             "interest on the premiums.</p><p>What is the higher of the two break-even stock prices?</p>")
        kand = [(K + C, "Only the call has been paid back. The put cost you money too, although it ends worthless on this side."),
                (K - kost, "This is the lower break-even price. There the put pays back both premiums."),
                (K + abs(C - P), "The premiums have been subtracted from each other. You bought both options, so they are added."),
                (K + P, "Only the premium of the put is included. You paid for both options.")]
        regn = f"Cost {tall(C, 2)} + {tall(P, 2)} = {tall(kost, 2)}. Then {ST} − {tall(K)} = {tall(kost, 2)}, so {ST} = {tall(svar, 2)}"
        kort = "The call must earn back both premiums. The lower break-even price lies equally far below the strike price."
        sjekk = f"At {tall(svar, 2)} the call pays {tall(kost, 2)} and the put nothing. The lower break-even price is {tall(K)} − {tall(kost, 2)} = {tall(K - kost, 2)}."
    elif form == "strangle_ned":
        g = r.choice([15, 20, 25, 30])
        K2 = K + g
        S0 = K + g // 2
        P, C = pr("P", K), pr("C", K2)
        kost = rund(C + P, 2)
        if min(C, P) < 1.5 or abs(C - P) < 0.3:
            raise Avvis("for billig")
        ben, svar = [(1, "P", K), (1, "C", K2)], K - kost
        q = (f"<p>You buy one put with a strike price of {v(K)} for {v(P, 2)} and one call with a strike price of {v(K2)} for {v(C, 2)}. Both are written on "
             f"{selskap} and expire on the same day. Ignore interest on the premiums.</p><p>What is the lower of the two break-even stock prices?</p>")
        kand = [(K - P, "Only the put has been paid back. The call cost you money too, although it ends worthless on this side."),
                (K2 + kost, "This is the higher break-even price, where the call pays back both premiums."),
                (K2 - kost, "You have started from the strike price of the call. Below both strike prices it is the put that pays.")]
        regn = f"Cost {tall(P, 2)} + {tall(C, 2)} = {tall(kost, 2)}. Then {tall(K)} − {ST} = {tall(kost, 2)}, so {ST} = {tall(svar, 2)}"
        kort = "On the low side the put must earn back both premiums, so you start from the strike price of the put."
        sjekk = f"The higher break-even price is {tall(K2)} + {tall(kost, 2)} = {tall(K2 + kost, 2)}. Between the two you lose money."
    elif form == "bull_gev":
        g = r.choice([15, 20, 25, 30])
        K2 = K + g
        C1, C2 = pr("C", K), pr("C", K2)
        kost = rund(C1 - C2, 2)
        S = K2 + r.randrange(6, 31)
        if C2 < 1:
            raise Avvis("for billig")
        ben, svar = [(1, "C", K), (-1, "C", K2)], g - kost
        q = (f"<p>You buy one call on {selskap} with a strike price of {v(K)} for {v(C1, 2)} and sell one call with a strike price of {v(K2)} for {v(C2, 2)}. On the "
             f"expiry date the stock trades at {v(S)}. Ignore interest on the premiums.</p><p>What is your profit?</p>")
        kand = [(S - K - kost, "The call you sold is missing at expiry. The stock ends above its strike price too, so you must pay its holder."),
                (g, "This is the payoff. The net premium you paid must be subtracted."),
                (g - C1, "The premium you received for the call you sold is missing."),
                (g + kost, "The net premium has been added. You paid it, so it is subtracted.")]
        regn = (f"Payoff ({tall(S)} − {tall(K)}) − ({tall(S)} − {tall(K2)}) = {tall(g)}. Cost {tall(C1, 2)} − {tall(C2, 2)} = {tall(kost, 2)}. Profit "
                f"{tall(g)} − {tall(kost, 2)} = {tall(svar, 2)}")
        kort = "This is a bull spread. Above both strike prices it pays the distance between them, however far the stock rises."
        sjekk = f"The stock price of {tall(S)} dropped out. Any price above {tall(K2)} gives the same profit, since the call you sold caps the gain."
    elif form == "bear_be":
        g = r.choice([15, 20, 25, 30])
        K1 = K - g
        S0 = K - g // 3
        P2, P1 = pr("P", K), pr("P", K1)
        kost = rund(P2 - P1, 2)
        if P1 < 1 or K1 < 30:
            raise Avvis("for billig")
        ben, svar = [(1, "P", K), (-1, "P", K1)], K - kost
        q = (f"<p>You buy one put on {selskap} with a strike price of {v(K)} for {v(P2, 2)} and sell one put with a strike price of {v(K1)} for {v(P1, 2)}. Ignore "
             "interest on the premiums.</p><p>At which stock price on the expiry date do you break even?</p>")
        kand = [(K - P2, "The premium you received for the put you sold is missing. It lowers the cost."),
                (K1 - kost, "You have started from the lower strike price. Below it the payoff is already flat at its highest level."),
                (K - P2 - P1, "The two premiums have been added. You received one of them, so it is subtracted."),
                (K1 + kost, "This would be right for a spread that pays more as the stock rises. Puts pay when the stock falls.")]
        regn = f"Cost {tall(P2, 2)} − {tall(P1, 2)} = {tall(kost, 2)}. Then {tall(K)} − {ST} = {tall(kost, 2)}, so {ST} = {tall(svar, 2)}"
        kort = f"This is a bear spread. Between the strike prices only the put you bought pays, and it must earn back the net cost.".replace("pays, and it must", "pays. It must")
        sjekk = f"The answer lies between {tall(K1)} and {tall(K)}, where only the put you bought is in the money. If it does not, you solved in the wrong zone."
    elif form == "protective_be":
        K = S0 - r.randrange(3, 13)
        P = pr("P", K)
        if P < 2.5:
            raise Avvis("for billig")
        kost = rund(S0 + P, 2)
        ben, svar = [(1, "S", None), (1, "P", K)], kost
        q = (f"<p>You buy one share of {selskap} for {v(S0)} and one put with a strike price of {v(K)} for {v(P, 2)}. Ignore interest on what you pay today.</p>"
             "<p>At which stock price on the expiry date do you break even?</p>")
        kand = [(K + P, "You have started from the strike price. Your cost is the price of the share plus the premium."),
                (S0, "Then you get back what you paid for the share, but you have still lost the premium."),
                (S0 - P, "The premium has been subtracted. You bought the put, so it adds to the cost."),
                (K, "At the strike price you still have less than you paid. This is the floor under the payoff.")]
        regn = f"Cost {tall(S0)} + {tall(P, 2)} = {tall(kost, 2)}. Above {tall(K)} the package pays {ST}, so {ST} = {tall(kost, 2)}"
        kort = "The insurance costs the premium, so the share must rise by that amount before you earn anything."
        sjekk = f"At {tall(kost, 2)} the put is worthless and the share is worth {tall(kost, 2)}, exactly what the package cost."
    elif form == "covered_gev":
        K = S0 + r.randrange(4, 16)
        C = pr("C", K)
        S = K + r.randrange(5, 26)
        if C < 2:
            raise Avvis("for billig")
        kost = rund(S0 - C, 2)
        ben, svar = [(1, "S", None), (-1, "C", K)], K - S0 + C
        q = (f"<p>You buy one share of {selskap} for {v(S0)} and sell one call with a strike price of {v(K)} for {v(C, 2)}. On the expiry date the stock trades at "
             f"{v(S)}. Ignore interest on what you pay and receive today.</p><p>What is your profit?</p>")
        kand = [(S - S0 + C, "The holder of the call has been forgotten. The stock ends above the strike price, so you must hand over the share for the "
                             "strike price."),
                (K - S0, "The premium is missing. You received it when you sold the call."),
                (S - S0, "This is the profit on the share alone. You sold the gains above the strike price."),
                (K - S0 - C, "The premium has been subtracted. You sold the call, so you received it.")]
        regn = f"Payoff {tall(S)} − ({tall(S)} − {tall(K)}) = {tall(K)}. Cost {tall(S0)} − {tall(C, 2)} = {tall(kost, 2)}. Profit {tall(K)} − {tall(kost, 2)} = {tall(svar, 2)}"
        kort = "This is a covered call. Above the strike price you always end up with the strike price, plus the premium you already have."
        sjekk = f"The stock price of {tall(S)} dropped out. Every price above {tall(K)} gives the same profit."
    else:                                                       # straddle_n
        n = r.choice([100, 200, 300, 500])
        C, P = pr("C", K), pr("P", K)
        kost = rund(C + P, 2)
        ned = r.random() < 0.6
        d = int(kost) + r.randrange(3, 16)
        S = K - d if ned else K + d
        if S < 10:
            raise Avvis("for lav kurs")
        ben, svar = [(1, "C", K), (1, "P", K)], n * (d - kost)
        q = (f"<p>You buy {tall(n)} calls for {v(C, 2)} each and {tall(n)} puts for {v(P, 2)} each on {selskap}. All of them have a strike price of {v(K)}. On the "
             f"expiry date the stock trades at {v(S)}. Ignore interest on the premiums.</p><p>What is your total profit?</p>")
        kand = [(n * d, "This is the payoff. The premiums you paid must be subtracted."),
                (n * (d - (P if ned else C)), "Only one of the two premiums has been subtracted. You paid for both options."),
                (d - kost, f"This is the profit on one straddle. You bought {tall(n)}."),
                (n * (d + kost), "The premiums have been added. You paid them, so they are subtracted.")]
        diff = f"{tall(K)} − {tall(S)}" if ned else f"{tall(S)} − {tall(K)}"
        regn = (f"Payoff per straddle {diff} = {tall(d)}. Cost {tall(C, 2)} + {tall(P, 2)} = {tall(kost, 2)}. Profit {tall(n)} × ({tall(d)} − {tall(kost, 2)}) = "
                f"{_b(svar)}")
        kort = "Only one of the two options pays, but it must earn back both premiums."
        sjekk = f"The stock moved {tall(d)}, more than the {tall(kost, 2)} you paid for both options. So a profit is right."
    svar = rund(svar, 6)
    kand = _velg(svar, _bland(r, kand[:1], kand[1:]), mind=0.25)
    be = form.endswith("_be") or form in ("straddle_opp", "strangle_ned")
    full = (HVA_GEVINST
            + (f"<p><b>Step 1: the net cost.</b> You receive the premium of {tall(-kost, 2)}, so the cost is negative.</p>" if kost < 0 else
               f"<p><b>Step 1: the net cost.</b> The net cost today is {_b(kost)}{' for one straddle' if form == 'straddle_n' else ''}.</p>")
            + (f"<p><b>Step 2: the payoff in the right zone.</b> " + {
                "put_be": f"Below {tall(K)} the put pays {tall(K)} − {ST}.", "straddle_opp": f"Above {tall(K)} the call pays {ST} − {tall(K)} and the put is worthless.",
                "strangle_ned": f"Below {tall(K)} the put pays {tall(K)} − {ST} and the call is worthless.",
                "bear_be": f"Between the strike prices the put you bought pays {tall(K)} − {ST} and the other one is worthless.",
                "protective_be": f"Above {tall(K)} the put is worthless and the package is worth {ST}."}[form]
               + "</p><p><b>Step 3: set the payoff equal to the cost.</b> " + regn + ".</p>" if be else
               f"<p><b>Step 2: the payoff and the profit.</b> {regn}.</p>")
            + f"<p>The answer is <b>{vis(svar)}</b>.</p>"
            + f"<p><b>Check.</b> {sjekk}</p>"
              "<p><b>Remember:</b> the payoff is what you get at expiry. The profit also counts the premium. A profit line is the payoff line moved down by "
              "the net cost.</p>")
    return sporsmal(q, _alt(svar, kand, vis), f"<p><b>{vis(svar)}.</b> {regn}. {kort}</p>", full, tall=tallsvar(enhet=v.tegn, rel=0.002, abs=0.011))


# ---------------------------------------------------------------------------
# opsjon-ytter · Største og minste payoff, gevinst og tap
# ---------------------------------------------------------------------------
@familie("opsjon-ytter", tema="opsjon", antall=8, tittel="Highest and lowest payoff, profit or loss",
         hjelp=hjelp3(
             "Every payoff line has a highest and a lowest level, unless it keeps rising or falling at one of the ends. Find that level first.",
             "The extreme values lie at a stock price of zero, at a strike price or far to the right. Profit = payoff − net cost today. A largest loss is "
             "the net cost minus the lowest payoff. Interest on the premium is ignored. Not on the formula sheet.",
             f"<p><b>Step 1: list the candidates.</b> {ST} = 0, each strike price and a stock price far above the last strike.</p>"
             "<p><b>Step 2: the payoff at each candidate.</b> The line is straight between them, so the extremes must be among these points.</p>"
             "<p><b>Step 3: pick the highest or lowest.</b></p>"
             "<p><b>Step 4: payoff or profit?</b> For a profit or a loss, take the net cost today into account.</p>"
             "<p><b>Watch out:</b> the seller of a put can lose a lot, but not without limit. A stock price cannot fall below zero.</p>"))
@_former("opsjon-ytter", ["bear_max", "protective_tap", "covered_max", "butterfly_max", "put_selger", "protective_min", "straddle_tap", "bakover"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    K = r.randrange(60, 171, 5)
    S0, rf, sig = _marked(r, K)
    pr = lambda t, k: _bs(t, S0, k, rf, 1, sig)
    selskap = r.choice(NAVNELISTE)
    g = r.choice([15, 20, 25, 30, 35])
    tegn_ = " Ignore interest on the premium."
    if form == "bear_max":
        K1 = K - g
        ben, svar = [(1, "P", K), (-1, "P", K1)], g
        q = (f"<p>You buy one put on {selskap} with a strike price of {v(K)} and sell one put with a strike price of {v(K1)}. Both expire on the same day.</p>"
             "<p>What is the highest payoff you can get at expiry?</p>")
        kand = [(K, "The put you sold is missing. When the stock is worthless, you must pay its holder the lower strike price."),
                (K + K1, "The two payoffs have been added. You sold the second put, so its payoff is subtracted."),
                (K1, "This is what you pay on the put you sold when the stock is worthless. It must be subtracted from what the first put gives.")]
        punkter = [0, K1, K]
        steg = f"The highest level is {tall(g)}. You get it whenever the stock ends below {tall(K1)}."
        kort = f"Below {tall(K1)} both puts are in the money. You get {tall(K)} − {ST} and pay {tall(K1)} − {ST}. The difference is {tall(K)} − {tall(K1)} = {tall(g)}."
        sjekk = f"With the stock at 0 the package pays {tall(K)} − {tall(K1)} = {tall(g)}. A further fall is impossible."
    elif form == "protective_min":
        ben, svar = [(1, "S", None), (1, "P", K)], K
        q = (f"<p>You own one share of {selskap}, which trades at {v(S0)} today. You also own one put with a strike price of {v(K)}.</p>"
             "<p>What is the lowest combined payoff of the share and the put at expiry?</p>")
        kand = [(0, "This is the lowest value of the share alone. The put pays exactly what the share lacks up to the strike price."),
                (S0, "This is the stock price today. It plays no role at expiry. The put guarantees the strike price."),
                (abs(S0 - K), "This is the distance between the stock price today and the strike price. The put lets you sell the whole share for the strike "
                              "price."),
                (S0 + K, "The strike price has been added to the stock price today. When you use the put, you hand over the share and get only the strike price for it.")]
        punkter = [0, K]
        steg = f"The lowest level is {tall(K)}. It holds for every stock price up to {tall(K)}."
        kort = f"With the stock below {tall(K)} you use the put and sell the share for {tall(K)}. Above it the share alone is worth more."
        sjekk = f"Take {ST} = {tall(K - 40)}: the share gives {tall(K - 40)} and the put gives 40. The sum is {tall(K)}."
    elif form == "protective_tap":
        K = S0 - r.randrange(4, 14)
        P = pr("P", K)
        if P < 2:
            raise Avvis("for billig")
        ben, svar = [(1, "S", None), (1, "P", K)], S0 + P - K
        q = (f"<p>You buy one share of {selskap} for {v(S0)} and one put with a strike price of {v(K)} for {v(P)}. Ignore interest on what you pay today.</p>"
             "<p>What is the largest loss you can have on the package? Give it as a positive number.</p>")
        kand = [(P, "Only the premium has been counted. The put starts to work at its strike price, which is below what you paid for the share."),
                (S0 + P, "This is everything you paid. The put guarantees that you get the strike price back."),
                (S0 - K, "The premium is missing. You pay it whatever happens."),
                (S0 - K - P if S0 - K - P > 0.5 else None, "The premium has been subtracted. You bought the put, so it adds to the loss.")]
        punkter = [0, K]
        steg = f"The lowest payoff is {tall(K)}. You paid {tall(S0)} + {_b(P)} = {_b(S0 + P)}. The largest loss is {_b(S0 + P)} − {tall(K)} = {_b(svar)}."
        kort = f"The package never pays less than {tall(K)}. You paid {_b(S0 + P)}, so the most you can lose is {_b(S0 + P)} − {tall(K)}."
        sjekk = f"The loss has two parts: {tall(S0 - K)} from the share down to the strike price and {_b(P)} for the insurance. {tall(S0 - K)} + {_b(P)} = {_b(svar)}."
    elif form == "covered_max":
        K = S0 + r.randrange(4, 16)
        C = pr("C", K)
        if C < 2:
            raise Avvis("for billig")
        ben, svar = [(1, "S", None), (-1, "C", K)], K - S0 + C
        q = (f"<p>You buy one share of {selskap} for {v(S0)} and sell one call with a strike price of {v(K)} for {v(C)}. Ignore interest on what you pay and receive "
             "today.</p><p>What is the largest profit you can make?</p>")
        kand = [(C, "Only the premium has been counted. You also earn the rise in the share up to the strike price."),
                (K - S0, "The premium is missing. You keep it whatever happens."),
                (K + C, "What you paid for the share has been forgotten. A profit is what is left after your cost."),
                (K - S0 - C if K - S0 - C > 0.5 else None, "The premium has been subtracted. You sold the call, so you received it.")]
        punkter = [0, K]
        steg = f"The highest payoff is {tall(K)}. The net cost is {tall(S0)} − {_b(C)} = {_b(S0 - C)}. The largest profit is {tall(K)} − {_b(S0 - C)} = {_b(svar)}."
        kort = f"The payoff stops at {tall(K)}, since the holder of the call takes the rest. You paid {_b(S0 - C)} net, so the most you can earn is {tall(K)} − {_b(S0 - C)}."
        sjekk = f"The profit has two parts: {tall(K - S0)} from the share up to the strike price and {_b(C)} in premium. {tall(K - S0)} + {_b(C)} = {_b(svar)}."
    elif form == "butterfly_max":
        g = r.choice([15, 20, 25])
        k = [K - g, K, K + g]
        c = [pr("C", x) for x in k]
        netto = rund(c[0] - 2 * c[1] + c[2], 2)
        if netto < 0.8 or k[0] < 30:
            raise Avvis("for billig")
        ben, svar = STRAT["butterfly"](k), g - netto
        q = (f"<p>Three calls on {selskap} expire on the same day. The strike prices are {v(k[0])}, {v(k[1])} and {v(k[2])} and the prices {v(c[0])}, {v(c[1])} and {v(c[2])}. "
             "You buy one of the first, sell two of the second and buy one of the third. Ignore interest on the premiums.</p><p>What is the largest profit you can make?</p>")
        kand = [(g, "This is the highest payoff. The net premium you paid must be subtracted."),
                (g + netto, "The net premium has been added. You paid it, so it is subtracted."),
                (2 * g - netto, "The payoff has been measured to the highest strike price. The line turns down at the middle strike price."),
                (g - c[0] + c[1], "Only one of the two sold calls and none of the last one is in the cost. Count the premiums of all four options.")]
        punkter = k
        steg = (f"The highest payoff is {tall(g)} at {ST} = {tall(K)}. The net cost is {_b(c[0])} − 2 × {_b(c[1])} + {_b(c[2])} = {_b(netto)}. The largest profit is "
                f"{tall(g)} − {_b(netto)} = {_b(svar)}.")
        kort = f"The payoff peaks at the middle strike price, where only the first call pays {tall(K)} − {tall(K - g)} = {tall(g)}. The four options cost {_b(netto)} net."
        sjekk = f"Move one step to either side of {tall(K)} and the payoff falls by one. So the peak is right."
    elif form == "straddle_tap":
        C, P = pr("C", K), pr("P", K)
        ben, svar = [(1, "C", K), (1, "P", K)], C + P
        q = (f"<p>You buy one call for {v(C)} and one put for {v(P)} on {selskap}. Both have a strike price of {v(K)} and expire on the same day. Ignore interest on the "
             "premiums.</p><p>What is the largest loss you can have? Give it as a positive number.</p>")
        kand = [(max(C, P), "Only one of the premiums has been counted. When the stock ends exactly at the strike price, both options expire worthless."),
                (K, "This is the strike price. A buyer of options can never lose more than the premiums."),
                (abs(C - P), "The premiums have been subtracted from each other. You bought both options, so they are added."),
                (min(C, P), "Only one of the premiums has been counted. In the worst case both options expire worthless.")]
        punkter = [0, K, 2 * K]
        steg = f"The lowest payoff is 0, at exactly {ST} = {tall(K)}. The cost is {_b(C)} + {_b(P)} = {_b(C + P)}, so that is the largest loss."
        kort = f"If the stock ends exactly at {tall(K)}, both options are worthless. You lose both premiums: {_b(C)} + {_b(P)}."
        sjekk = "At any other stock price one of the options pays something, so the loss is smaller."
    elif form == "put_selger":
        P = pr("P", K)
        if P < 3:
            raise Avvis("for billig")
        ben, svar = [(-1, "P", K)], K - P
        q = (f"<p>You sell one put on {selskap} with a strike price of {v(K)} and receive {v(P)}. The stock trades at {v(S0)} today. Ignore interest on the premium.</p>"
             "<p>What is the largest loss you can have? Give it as a positive number.</p>")
        kand = [(K, "This is the largest amount you can pay at expiry. You also received the premium, so the loss is smaller."),
                (P, "This is the largest loss of the buyer. The seller risks much more."),
                (K + P, "The premium has been added. You received it, so it reduces the loss."),
                (S0 - P, "You have started from the stock price today. The buyer sells you the share for the strike price.")]
        punkter = [0, K]
        steg = f"The lowest payoff is −{tall(K)}, when the stock is worthless. You received {_b(P)}, so the largest loss is {tall(K)} − {_b(P)} = {_b(svar)}."
        kort = f"In the worst case you pay {tall(K)} for a worthless share. You keep the premium of {_b(P)}."
        sjekk = "A stock price cannot fall below zero, so the loss of a put seller has a limit. The seller of a call has no such limit."
    else:                                                       # bakover: finn innløsningskursen
        netto = r.choice([4, 5, 6, 7, 8, 9]) + r.choice([0, 0.25, 0.5, 0.75])
        gev = g - netto
        if gev < 3 or abs(gev - netto) < 1:
            raise Avvis("for likt")
        K1 = K - g
        ben, svar = [(1, "P", K), (-1, "P", K1)], K1
        q = (f"<p>A bear spread on {selskap} costs {v(netto)} today. You buy a put with a strike price of {v(K)} and sell a put with a lower strike price. The largest "
             f"profit you can make is {v(gev)}. Ignore interest on the premiums.</p><p>What is the lower strike price?</p>")
        kand = [(K - gev, "The net premium is missing. The highest payoff is the largest profit plus what the spread cost."),
                (K - gev + netto, "The net premium has been subtracted from the profit. It must be added to get the highest payoff."),
                (K + g, "You have moved up from the strike price. The put you sell has the lower one."),
                (K - netto, "This is the break-even price. The lower strike price is where the payoff stops growing.")]
        punkter = [0, K1, K]
        steg = (f"The highest payoff is the largest profit plus the cost: {_b(gev)} + {_b(netto)} = {tall(g)}. That is the distance between the strike prices, so the lower one is "
                f"{tall(K)} − {tall(g)} = {tall(K1)}.")
        kort = f"The spread pays at most {_b(gev)} + {_b(netto)} = {tall(g)}, which is the distance between the two strike prices. {tall(K)} − {tall(g)} = {tall(K1)}."
        sjekk = f"Go forward: the spread pays at most {tall(K)} − {tall(K1)} = {tall(g)} and costs {_b(netto)}. That leaves {_b(gev)}."
    svar = rund(svar, 6)
    feller = _velg(svar, _bland(r, kand[:1], kand[1:]), mind=0.3)
    lang = "" if form not in ("straddle_tap",) else " To the right there is no upper limit."
    full = ("<p><b>Where the extremes are.</b> A payoff line is straight between the strike prices. So its highest and lowest points are at a stock price of zero, at a "
            "strike price or far to the right. Test those points and you are done.</p>"
            "<p><b>Step 1: the payoff at the points that matter.</b></p>"
            + _tab([f"Stock price {ST}", "Payoff"], [[tall(x), _b(_pay(ben, x))] for x in punkter + ([punkter[-1] * 2] if form not in ("straddle_tap",) else [])], tallfra=0)
            + f"<p><b>Step 2: read the table.</b> {steg}{lang}</p><p>The answer is <b>{v(svar)}</b>.</p>"
            + _fig(ben, _beskriv(ben), val=v.tegn, tekst="The payoff at expiry, without premiums.")
            + f"<p><b>Check.</b> {sjekk}</p>"
              "<p><b>Remember:</b> buyers of options can lose the premiums and nothing more. A sold option inside a package caps the gain, a bought option caps the loss.</p>")
    return sporsmal(q, _alt(svar, feller, v), f"<p><b>{v(svar)}.</b> {kort}</p>", full, tall=tallsvar(enhet=v.tegn, rel=0.002, abs=0.011))


# ---------------------------------------------------------------------------
# opsjon-bygg · Bygg en tegnet payoff av opsjoner
# ---------------------------------------------------------------------------
def _del(n, t, K):
    """«buy two C(60)», «sell a bond with face value 40», «short one share»."""
    if t == "B":
        return f"{'buy' if n > 0 else 'sell'} a bond with face value {_et(K * abs(n))}"
    if t == "S":
        return f"{'buy' if n > 0 else 'short'} {_nr(abs(n))} share{'' if abs(n) == 1 else 's'}"
    return f"{'buy' if n > 0 else 'sell'} {_nr(abs(n))} {t}({_et(K)})"


def _liste(ben):
    return _stor(_og(_del(*b) for b in ben))


HVA_BYGG = ("<p><b>How a drawn payoff is built.</b> Read the chart from left to right. The value at a stock price of zero gives the bond. The first slope gives the number "
            "of shares. After that, every change of slope is one call position: the number of calls equals the new slope minus the old slope. Each position keeps working to the "
            "right, so you only ever add the <i>change</i>.</p>")


def _bygg_form(r, form):
    """(riktige posisjoner, [(gale posisjoner, felle), …]) for en tegnet payoff."""
    if form == "gulv":                                          # obligasjon + bull spread
        F0, K1, g = r.choice([20, 25, 30, 40, 50]), r.randrange(40, 91, 5), r.choice([20, 25, 30, 40])
        if abs(F0 - K1) < 10:
            raise Avvis("for likt")
        K2 = K1 + g
        return [(1, "B", F0), (1, "C", K1), (-1, "C", K2)], [
            ([(1, "B", F0), (1, "C", K1)], f"After {tall(K2)} the line should be flat. The first call keeps rising, so you must sell a call there."),
            ([(1, "B", F0 + g), (1, "C", K1), (-1, "C", K2)], "The bond has been set to the highest level. It must match the value at a stock price of zero."),
            ([(1, "S", None), (1, "C", K1), (-1, "C", K2)], "The share gives a slope of one from the start. The chart is flat there, so you need a bond."),
            ([(1, "B", F0), (1, "P", K1), (-1, "P", K2)], "Puts move the line to the left of their strike price. This package falls where the chart rises.")]
    if form == "lån":                                           # aksje finansiert med gjeld, med tak
        K, X = r.randrange(60, 121, 10), r.choice([20, 25, 30, 35, 40, 45])
        return [(1, "S", None), (-1, "C", K), (-1, "B", X)], [
            ([(1, "S", None), (-1, "C", K), (1, "B", X)], "The bond has been bought. The chart starts below zero, so you must owe money at expiry."),
            ([(1, "S", None), (-1, "C", K)], "The bond is missing. A share and an option alone cannot give a negative value at a stock price of zero here."),
            ([(-1, "P", K), (1, "B", X)], f"This starts at {tall(X - K)}. A sold put needs a bond that lifts the whole line to the right level."),
            ([(1, "S", None), (1, "P", K), (-1, "B", X)], f"A bought put gives a floor to the left. The chart is flat to the right of {tall(K)}, so you need a sold call.")]
    if form == "trapes":                                        # opp med n, flatt, ned med m
        n, m = r.choice([(2, 1), (3, 1), (3, 2), (1, 2), (4, 2), (2, 3)])
        K1 = r.randrange(30, 61, 5)
        topp = r.choice([20, 30, 40, 60])
        if topp % n or topp % m:
            raise Avvis("ikke hele kurser")
        K2 = K1 + topp // n
        K3 = K2 + r.choice([15, 20, 25, 30])
        K4 = K3 + topp // m
        if K4 > 150:
            raise Avvis("for bredt")
        return [(n, "C", K1), (-n, "C", K2), (-m, "C", K3), (m, "C", K4)], [
            ([(n, "C", K1), (-m, "C", K3), (m, "C", K4)], f"The line should be flat after {tall(K2)}. The first calls keep rising until you sell just as many."),
            ([(n, "C", K1), (-n, "C", K2), (-m, "C", K3)], f"The line should be flat after {tall(K4)}. The sold calls keep pulling it down until you buy just as many."),
            ([(n, "C", K1), (-n, "C", K2), (m, "P", K3), (-m, "P", K4)], "The puts pay to the left of their strike prices, so they change the left part of the chart as well."),
            ([(1, "C", K1), (-1, "C", K2), (-1, "C", K3), (1, "C", K4)], "The number of options must match the slope. A slope of two needs two calls.")]
    if form == "grop":                                          # ned til et bunnpunkt og opp igjen, på en obligasjon
        g = r.choice([15, 20, 25, 30])
        F0 = g + r.choice([10, 15, 20, 25])
        K1 = r.randrange(40, 91, 5)
        K2, K3 = K1 + g, K1 + 2 * g
        return [(1, "B", F0), (-1, "C", K1), (2, "C", K2), (-1, "C", K3)], [
            ([(1, "B", F0), (-1, "C", K1), (1, "C", K2), (-1, "C", K3)], f"One call at {tall(K2)} only makes the line flat. The slope goes from −1 to +1, so you need two."),
            ([(1, "B", F0 - g), (-1, "C", K1), (2, "C", K2), (-1, "C", K3)], "The bond has been set to the lowest level. It must match the value at a stock price of zero."),
            ([(1, "B", F0), (1, "C", K1), (-2, "C", K2), (1, "C", K3)], "The signs are turned. This gives a peak in the middle, but the chart has a dip."),
            ([(1, "B", F0), (-1, "C", K1), (2, "C", K2)], f"The line should be flat after {tall(K3)}. The two calls you bought keep rising, so you must sell one more.")]
    if form == "skjev":                                         # n puts til venstre, m calls til høyre
        n, m = r.choice([(2, 1), (1, 2), (3, 1), (1, 3)])
        K1 = r.randrange(30, 71, 5)
        K2 = K1 + r.choice([25, 30, 35, 40, 45])
        return [(n, "P", K1), (m, "C", K2)], [
            ([(m, "P", K1), (n, "C", K2)], "The numbers are swapped. The slope to the left gives the number of puts and the slope to the right the number of calls."),
            ([(1, "P", K1), (1, "C", K2)], "The number of options must match the slope. One of the sides is steeper than one for one."),
            ([(n, "C", K1), (m, "P", K2)], "Calls and puts are swapped. Puts pay to the left of their strike price and calls to the right."),
            ([(n, "P", K2), (m, "C", K1)], "The strike prices are swapped. Then both options pay between them, but the chart is zero there.")]
    # aksjevarianten: gulv og tak likt innløsningskursene (aksje + put − call)
    K1 = r.randrange(40, 91, 5)
    K2 = K1 + r.choice([25, 30, 35, 40])
    return [(1, "S", None), (1, "P", K1), (-1, "C", K2)], [
        ([(1, "C", K1), (-1, "C", K2)], f"The shape is right, but this starts at zero. The chart starts at {tall(K1)}."),
        ([(1, "S", None), (-1, "P", K1), (1, "C", K2)], "The signs of the two options are turned. The put must give a floor and the call must take away the top."),
        ([(1, "S", None), (1, "P", K2), (-1, "C", K1)], "The strike prices are swapped. The put sets the lowest level and the call the highest."),
        ([(1, "B", K1), (1, "P", K1), (-1, "C", K2)], "A bond does not rise with the stock. Between the strike prices the chart has a slope of one, so you need the share.")]


BYGG_HJELP = hjelp3(
    "You get a drawing and must find positions that give it. Each position explains one piece of the line.",
    "Value at a stock price of zero = face value of the bond. First slope = number of shares. At each kink, number of calls = new slope − old slope. A minus means "
    "sell. Slope = change in value divided by change in stock price. Not on the formula sheet.",
    "<p><b>Step 1: start to the left.</b> The value at zero is the face value of a risk-free bond. Below zero means that you sell the bond, so you owe money at expiry.</p>"
    "<p><b>Step 2: the slope from zero</b> up to the first kink is the number of shares.</p>"
    "<p><b>Step 3: go to each kink.</b> Work out the slope on both sides. The difference is the number of calls with that strike price.</p>"
    "<p><b>Step 4: check the last piece.</b> The sum of all shares and calls must equal the slope to the far right.</p>"
    "<p><b>Watch out:</b> puts work from the other side. If the left part is a slope down to zero, puts are often shorter.</p>")


@familie("opsjon-bygg", tema="opsjon", antall=10, tittel="Build a drawn payoff from options", hjelp=BYGG_HJELP)
@_former("opsjon-bygg", [("t", "gulv"), ("t", "trapes"), ("n", "kink"), ("t", "lån"), ("t", "krage"), ("n", "siste"), ("t", "grop"), ("n", "obl"), ("t", "skjev"), ("n", "bratt")])
def _(r, form):
    slag, hva = form
    v = Val("$")
    if slag == "t":
        ben, feller = _bygg_form(r, hva)
        if any(_lik(ben, b) for b, _ in feller):
            raise Avvis("en felle er også riktig")
        rest = feller[1:]
        r.shuffle(rest)
        feller = feller[:1] + rest[:2]
        # like mange ord i alternativene så det riktige ikke skiller seg ut
        navn = {"gulv": "Nordvik Energy", "trapes": "Halden Shipping", "lån": "Tindra Foods", "krage": "Brevik Cement", "grop": "Vardal Seafood", "skjev": "Fjellheim Rail"}[hva]
        q = (_fig(ben, _beskriv(ben))
             + f"<p>The chart shows what a portfolio pays in one year. You can use shares of {navn}, risk-free zero-coupon bonds and European calls and puts, all maturing in one year. "
               "C(60) stands for a call and P(60) for a put with a strike price of 60."
             + (f" To the right of {tall(ben[1][2])} the payoff rises by {_nr(ben[1][0])} for every one the stock rises." if hva == "skjev" else "")
             + "</p><p>Which portfolio gives this payoff?</p>")
        alt = [R(_liste(ben))] + [F(_liste(b), t) for b, t in feller]
        ks = _knekk(ben)
        # løsningen leses alltid fra venstre med obligasjon, aksjer og calls
        y0, a0 = _pay(ben, 0), _stign(ben, 0)
        rader, forrige = [], a0
        for k in ks:
            ny = _stign(ben, k)
            d = ny - forrige
            rader.append([tall(k), tall(forrige), tall(ny), ("+" if d > 0 else "") + tall(d)])
            forrige = ny
        std = ([(1 if y0 > 0 else -1, "B", abs(y0))] if y0 else []) + ([(a0, "S", None)] if a0 else []) + [(int(rad_n), "C", k) for rad_n, k in
                                                                                                  [(_stign(ben, k) - _stign(ben, k - 0.5), k) for k in ks]]
        if not _lik(ben, std):
            raise Avvis("oppskriften gir ikke figuren")
        samme = sorted(map(str, std)) == sorted(map(str, ben))
        if samme:
            ekstra = f"<p><b>Step 4: the portfolio.</b> {_liste(std)}.</p>"
        elif hva == "skjev":
            ekstra = (f"<p><b>Step 4: a shorter way.</b> The recipe gives: {_liste(std).lower().replace('c(', 'C(')}. That is right, but puts are easier here. To the right of {tall(ks[0])} the left "
                      f"part is zero and to the left of it the slope is {tall(a0)}. That is exactly {_del(*ben[0]).replace('buy ', '')}. The calls take the right side.</p>")
        else:
            ekstra = (f"<p><b>Step 4: other portfolios.</b> The recipe gives: {_liste(std).replace('Buy', 'buy')}. Put-call parity gives the same payoff with the share: "
                      f"{_liste(ben).replace('Buy', 'buy')}. Both get full points.</p>")
        full = (HVA_BYGG
                + f"<p><b>Step 1: the value at zero.</b> It is {tall(y0)}. " + (f"{'Buy' if y0 > 0 else 'Sell'} a bond with face value {tall(abs(y0))}.</p>" if y0 else "No bond is needed.</p>")
                + f"<p><b>Step 2: the first slope.</b> It is {tall(a0)}. " + (f"{'Buy' if a0 > 0 else 'Short'} {_nr(abs(a0))} share{'' if abs(a0) == 1 else 's'}.</p>" if a0 else "No shares are needed.</p>")
                + "<p><b>Step 3: every kink.</b></p>" + _tab(["Strike price", "Slope before", "Slope after", "Calls"], rader, tallfra=0)
                + "<p>A plus means buy and a minus means sell.</p>" + ekstra
                + "<p><b>Check with a zone table.</b></p>" + _sonetabell(ben)
                + "<p><b>Remember:</b> bond, share, then one call position per kink. Any portfolio with the same payoff in every state gets full points.</p>")
        kort = f"<p><b>{_liste(ben)}.</b> " + {
            "gulv": f"The value at zero gives the bond. At {tall(ks[0])} the slope goes from 0 to 1 and at {tall(ks[-1])} back to 0.",
            "trapes": "The slope changes four times. Each change is a call position of that size.",
            "lån": f"The value at zero is below zero, so you owe money. The share gives the slope of one and the sold call makes the line flat from {tall(ks[-1])}.",
            "krage": f"The put gives a floor at {tall(ks[0])}, the share the slope of one and the sold call a cap at {tall(ks[-1])}.",
            "grop": "The bond gives the level. The slope goes 0, −1, +1, 0, so the calls are −1, +2 and −1.",
            "skjev": "The slope to the left gives the number of puts. The slope to the right gives the number of calls.",
        }[hva] + "</p>"
        return sporsmal(q, alt, kort, full)

    # tallsvar: antall calls i ett knekkpunkt, eller obligasjonens pålydende
    fra, til = {"kink": (2, 3), "siste": (3, 4), "obl": (2, 3), "bratt": (4, 5)}[hva]
    n_k = r.randrange(fra, til + 1) if hva != "bratt" else 4
    stigninger = [r.choice([0, 1, 0, 1, 2, -1])]
    for _i in range(n_k):
        stigninger.append(r.choice([s for s in (-3, -2, -1, 0, 1, 2, 3, 4) if s != stigninger[-1]]))
    stigninger[-1] = 0                                          # flatt lengst til høyre, så alle stigninger kan leses av tallene
    if stigninger[-2] == 0:
        raise Avvis("siste knekk forsvinner")
    ks = [r.choice([20, 25, 30, 40])]
    for _i in range(n_k - 1):
        ks.append(ks[-1] + r.choice([10, 15, 20, 25, 30]))
    y0 = r.choice([0, 10, 20, 30, -10, -20, 40]) if hva != "obl" else r.choice([-40, -30, -20, 30, 50])
    ben = ([(1 if y0 > 0 else -1, "B", abs(y0))] if y0 else []) + ([(stigninger[0], "S", None)] if stigninger[0] else []) \
        + [(b - a, "C", k) for a, b, k in zip(stigninger, stigninger[1:], ks)]
    verdier = [y0] + [_pay(ben, k) for k in ks]
    if max(verdier) - min(verdier) > 130 or max(verdier) - min(verdier) < 20 or max(abs(s) for s in stigninger) < 2:
        raise Avvis("figuren blir for bratt eller for flat")
    fig = _fig(ben, _beskriv(ben))
    navn = {"kink": "Kvitnes Robotics", "siste": "Solheim Solar", "obl": "Ravnå Metals", "bratt": "Lysekloster Media"}[hva]
    start = (fig + f"<p>The chart shows what a portfolio pays in one year. You build it from the left with one risk-free zero-coupon bond, shares of {navn} and European calls. "
             "Everything matures in one year.</p>")
    rader, forrige = [], stigninger[0]
    for a, b, k in zip(stigninger, stigninger[1:], ks):
        rader.append([tall(k), tall(a), tall(b), ("+" if b > a else "") + tall(b - a)])
    if hva == "obl":
        svar = y0
        q = start + "<p>Which face value must the bond have? Use a minus sign if you sell the bond.</p>"
        kand = [(-y0, "The sign is turned. A value below zero at a stock price of zero means that you owe money. Above zero means that you own the bond."),
                (verdier[1], "This is the value at the first kink. The bond must match the value at a stock price of zero."),
                (min(verdier), "This is the lowest point on the chart. The bond must match the value at a stock price of zero."),
                (max(verdier), "This is the highest point on the chart. The bond must match the value at a stock price of zero."),
                (_pay(ben, ks[-1]), "This is the level at the far right. The bond must match the value at a stock price of zero."),
                (0, "Without a bond the portfolio would be worth zero when the stock is worthless.")]
        kort = f"At a stock price of zero the share and all the calls are worthless, so only the bond is left. The chart starts at {tall(y0)}."
    else:
        j = {"kink": r.randrange(0, n_k - 1) if n_k > 2 else 0, "siste": n_k - 1, "bratt": r.randrange(1, 3)}[hva]
        a, b = stigninger[j], stigninger[j + 1]
        nivå = lambda i: _pay(ben, ks[i]) if i >= 0 else y0
        svar = b - a
        if abs(svar) < 2 or abs(a) + abs(b) < 2:
            raise Avvis("for enkelt")
        q = start + f"<p>How many calls with a strike price of {tall(ks[j])} do you need? Use a minus sign if you sell them.</p>"
        kand = [(b, "This is the new slope. You only need the change, since the positions from further left keep working."),
                (-svar, "The sign is turned. When the line bends down, you sell calls. When it bends up, you buy calls."),
                (a, "This is the slope before the kink. You need the difference between the slopes on the two sides."),
                (a + b, "The two slopes have been added. The number of calls is the new slope minus the old slope."),
                (svar + stigninger[0], "The share has been forgotten. The slope before the kink comes from the share and all the calls further left."),
                (nivå(j) - nivå(j - 1), "This is how much the value changes before the kink. Divide by the change in the stock price to get a slope, then compare the slopes on the two sides.")]
        vx = ks[j - 1] if j > 0 else 0
        hoy = (f"from {tall(ks[j])} to {tall(ks[j + 1])} the value goes from {tall(nivå(j))} to {tall(nivå(j + 1))}, so the slope is {tall(b)}" if j + 1 < n_k else
               f"to the right of {tall(ks[j])} the line {'is flat, so the slope is 0' if b == 0 else 'moves one for one, so the slope is ' + tall(b)}")
        kort = (f"Before the kink the value goes from {tall(nivå(j - 1))} to {tall(nivå(j))} while the stock goes from {tall(vx)} to {tall(ks[j])}, so the slope is {tall(a)}. After it the slope is "
                f"{tall(b)}. The change is {tall(b)} − {'(' + tall(a) + ')' if a < 0 else tall(a)} = {tall(svar)}.")
    feller = _velg(svar, _bland(r, kand[:2] if hva != "obl" else kand[:1], kand[2:] if hva != "obl" else kand[1:]), mind=0.5)
    vis = (lambda x: tall(x))
    full = (HVA_BYGG
            + f"<p><b>Step 1: the value at zero.</b> It is {tall(y0)}. {'Buy' if y0 > 0 else 'Sell' if y0 < 0 else 'No'}{' a' if y0 else ''} bond{' with face value ' + tall(abs(y0)) if y0 else ' is needed'}.</p>"
            + f"<p><b>Step 2: the first slope.</b> From 0 to {tall(ks[0])} the value goes from {tall(y0)} to {tall(verdier[1])}. The slope is {tall(stigninger[0])}, so you need "
              f"{'no shares' if not stigninger[0] else _nr(abs(stigninger[0])) + ' share' + ('' if abs(stigninger[0]) == 1 else 's') + (' sold short' if stigninger[0] < 0 else '')}.</p>"
            + "<p><b>Step 3: every kink.</b> Slope = change in value divided by change in stock price.</p>" + _tab(["Strike price", "Slope before", "Slope after", "Calls"], rader, tallfra=0)
            + f"<p>The answer is <b>{tall(svar)}</b>.{' A minus means that you sell.' if svar < 0 else ''}</p>"
            + f"<p><b>Check.</b> Add up the slopes at the far right: {' '.join((('+ ' if x >= 0 else MINUS + ' ') if i else ('' if x >= 0 else MINUS)) + tall(abs(x)) for i, x in enumerate([stigninger[0]] + [b - a for a, b in zip(stigninger, stigninger[1:])]))} = "
              f"{tall(stigninger[-1])}. That is the slope of the last piece of the chart.</p>"
              "<p><b>Remember:</b> the number of calls is the change of slope, not the slope itself.</p>")
    return sporsmal(q, _alt(svar, feller, _et), f"<p><b>{tall(svar)}.</b> {kort}</p>", full,
                    tall=tallsvar(enhet="$" if hva == "obl" else "calls", rel=0.001, abs=0.02))


# ---------------------------------------------------------------- pariteten
HVA_PARITET = ("<p><b>What parity says.</b> A share plus a put pays S<sub>T</sub> or K, whichever is higher. A call plus the strike price in the bank pays exactly the "
               "same. Two packages with the same payoff must cost the same today: S + P = C + PV(K). On the formula sheet it is written C − P = S − PV(K) when the stock "
               "pays no dividends.</p>")


def _paritettabell(K):
    """Viser at de to pakkene betaler det samme."""
    return _tab(["At expiry", f"{ST} &lt; {tall(K)}", f"{ST} &gt; {tall(K)}"], [
        ["Share + put", f"{ST} + ({tall(K)} − {ST}) = {tall(K)}", f"{ST} + 0 = {ST}"],
        [f"Call + {tall(K)} in the bank", f"0 + {tall(K)} = {tall(K)}", f"({ST} − {tall(K)}) + {tall(K)} = {ST}"]])


def _pv(K, rf, T):
    return K / (1 + rf) ** T


def _pvtekst(K, rf, T):
    """«100/1.04 = 96.154» eller «100/1.04² = 92.456»."""
    return f"{tall(K)}/{_et(1 + rf, 2)}{'' if T == 1 else '<sup>' + _et(T) + '</sup>'} = {tall(_pv(K, rf, T), 3)}"


def _rentetekst(rf):
    """Renten slik spørsmålene oppgir den. Formelarket har e^(−rT) i Black-Scholes, så spørsmålet må si at renten er årlig."""
    return f"The risk-free rate is {_ep(rf)} per year with annual compounding."


def _slakk(belop, rf, T, svar, frem=False):
    """abs-avviket når svaret bygger på et beløp som er diskontert i T år (frem: flyttet fram). Den som runder (1 + r)^T eller
       1/(1 + r)^T til tre desimaler, skal få rett. Den som bruker kontinuerlig eller enkel rente, skal ikke. Tallene avvises
       når ett og samme avvik ikke kan skille de to."""
    D = (1 + rf) ** T
    feil = lambda d: abs(belop * (d - D) if frem else belop / d - belop / D)
    rundet = 1.02 * max(feil(rund(D, 3)), feil(1 / rund(1 / D, 3))) + 0.0055
    gal = min([feil(math.exp(rf * T))] + ([feil(1 + rf * T)] if T > 1 else []))
    if gal < 1.25 * rundet:
        raise Avvis("en avrundet faktor og feil rentemetode gir nesten samme svar")
    return rund(max(rundet, min(0.002 * abs(svar), 0.8 * gal)), 3)


@familie("opsjon-paritet", tema="opsjon", antall=10, tittel="Solve put-call parity for a missing number",
         hjelp=hjelp3(
             "A call and a put with the same strike price and expiry are tied to the stock and to a risk-free bond. When all prices but one are known, the last one follows.",
             "Put-call parity: C − P = S − PV(dividends) − PV(K), with PV(K) = K/(1 + r)<sup>T</sup>. It needs European options with the same strike price and the same "
             "expiry date.",
             "<p><b>Step 1: the present value of the strike price.</b> Discount K for the time to expiry. If you get the price of a zero-coupon bond instead, scale it: "
             "PV(K) = K/100 × the price of a bond with face value 100.</p>"
             "<p><b>Step 2: write parity as two packages:</b> S + P = C + PV(K).</p>"
             "<p><b>Step 3: move the unknown</b> to one side and put in the numbers.</p>"
             "<p><b>Step 4: check.</b> Both packages must cost the same with your answer.</p>"
             "<p><b>Watch out:</b> never use K itself. It is paid at expiry.</p>"))
@_former("opsjon-paritet", ["put1", "call2", "tbill", "aksje", "rente", "protective", "obl", "utbytte", "straddle", "strike"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    K = r.randrange(60, 146, 5)
    S = K + r.choice([-12, -9, -7, -6, -5, -4, 4, 5, 6, 7, 9, 12])
    rf = r.choice([0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05])
    T = 2 if form in ("call2", "straddle") or (form in ("rente", "strike") and r.random() < 0.5) else 1
    sig = r.choice([0.2, 0.25, 0.3, 0.35])
    selskap = r.choice(NAVNELISTE)
    if form == "strike":                                        # PV(K) går opp i øre, så innløsningskursen blir et helt tall
        S, T = S - K, 1
        K, rf = r.choice([(65, 0.04), (105, 0.05), (130, 0.04)])
        S += K
    PV = _pv(K, rf, T)
    C = _bs("C", S, K, rf, T, sig)
    P = C - S + PV
    if P < 2 or C < 2 or K == 100 and form in ("tbill", "obl"):
        raise Avvis("for billig")
    fr = f"European options on {selskap} with a strike price of {v(K)} expire in {_år(T)}. The stock pays no dividends."
    rt = _rentetekst(rf)
    ett = _pv(K, rf, 1)
    if form == "put1":
        svar, vis = P, (lambda x: v(x, 3))
        q = f"<p>{fr} The stock trades at {v(S)} and the call at {v(C)}. {rt}</p><p>What must the put cost?</p>"
        kand = [(C - S + K, "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
                (C + S - PV, "The share and the strike price have swapped signs. A put becomes cheaper when the stock price rises."),
                (C, "A call and a put only cost the same when the stock price equals PV(K).")]
        utled = f"P = C − S + PV(K) = {_b(C)} − {tall(S)} + {tall(PV, 3)} = {tall(svar, 3)}"
        sjekk = f"Share + put = {tall(S)} + {tall(P, 3)} = {tall(S + P, 3)}. Call + PV(K) = {_b(C)} + {tall(PV, 3)} = {tall(C + PV, 3)}."
    elif form == "call2":
        P = _bs("P", S, K, rf, T, sig)
        C = P + S - PV
        svar, vis = C, (lambda x: v(x, 3))
        q = f"<p>{fr} The stock trades at {v(S)} and the put at {v(P)}. {rt}</p><p>What must the call cost?</p>"
        kand = [(P + S - K, "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
                (P + S - ett, "The strike price has been discounted for one year only. The options expire in two years."),
                (P - S + PV, "The share and the strike price have swapped signs. A call becomes dearer when the stock price rises."),
                (P, "A call and a put only cost the same when the stock price equals PV(K).")]
        utled = f"C = P + S − PV(K) = {_b(P)} + {tall(S)} − {tall(PV, 3)} = {tall(svar, 3)}"
        sjekk = f"Share + put = {tall(S)} + {_b(P)} = {_b(S + P)}. Call + PV(K) = {tall(C, 3)} + {tall(PV, 3)} = {tall(C + PV, 3)}."
    elif form == "tbill":
        B = rund(100 / (1 + rf), 2)
        PV = K * B / 100
        P = C - S + PV
        svar, vis = P, (lambda x: v(x, 3))
        q = (f"<p>{fr} The stock trades at {v(S)} and the call at {v(C)}. A one-year risk-free zero-coupon bond with a face value of {v(100)} trades at {v(B, 2)}.</p>"
             "<p>What must the put cost?</p>")
        kand = [(C - S + B, f"One whole bond has been used. It pays 100 at expiry, but the strike price is {tall(K)}. You need {_et(K / 100)} bonds."),
                (C - S + K, "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
                (C + S - PV, "The share and the strike price have swapped signs. A put becomes cheaper when the stock price rises.")]
        utled = f"P = C − S + PV(K) = {_b(C)} − {tall(S)} + {tall(PV, 3)} = {tall(svar, 3)}"
        sjekk = f"Share + put = {tall(S)} + {tall(P, 3)} = {tall(S + P, 3)}. Call + {_et(K / 100)} bonds = {_b(C)} + {tall(PV, 3)} = {tall(C + PV, 3)}."
    elif form == "aksje":
        P = _bs("P", S, K, rf, T, sig)
        svar, vis = C - P + PV, (lambda x: v(x, 3))
        q = f"<p>{fr} The call trades at {v(C)} and the put at {v(P)}. {rt}</p><p>Which stock price rules out arbitrage?</p>"
        kand = [(C - P + K, "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
                (P - C + PV, "The call and the put have swapped signs. A dear call goes together with a high stock price."),
                (PV, "This is only the present value of the strike price. The two option prices are missing."),
                (C + P + PV, "The put has been added. The share equals a call, minus a put, plus the strike price in the bank.")]
        utled = f"S = C − P + PV(K) = {_b(C)} − {_b(P)} + {tall(PV, 3)} = {tall(svar, 3)}"
        sjekk = f"Share + put = {tall(svar, 3)} + {_b(P)} = {tall(svar + P, 3)}. Call + PV(K) = {_b(C)} + {tall(PV, 3)} = {tall(C + PV, 3)}."
    elif form == "obl":
        P = rund(round(P * 20) / 20, 2)
        svar, vis = (S + P - C) * 100 / K, (lambda x: v(x, 3))
        if not 93 < svar < 99.5:
            raise Avvis("urealistisk rente")
        q = (f"<p>{fr} The stock trades at {v(S)}, the call at {v(C)} and the put at {v(P)}.</p><p>What must a one-year risk-free zero-coupon bond with a face value of "
             f"{v(100)} cost?</p>")
        kand = [(S + P - C, f"This is the present value of the strike price, so it is the price of a bond with face value {tall(K)}. Scale it to 100."),
                ((S + C - P) * 100 / K, "The call and the put have swapped signs. A share plus a put equals a call plus the bond."),
                ((S + P - C) * K / 100, "You have multiplied by the strike price instead of dividing by it.")]
        utled = (f"PV(K) = S + P − C = {tall(S)} + {_b(P)} − {_b(C)} = {_b(S + P - C)}. That is {_et(K / 100)} bonds with face value 100, so one bond costs {_b(S + P - C)}/{_et(K / 100)} = "
                 f"{tall(svar, 3)}")
        sjekk = f"{_et(K / 100)} × {tall(svar, 3)} = {tall(K / 100 * svar, 3)} and that plus the call is {tall(S + P, 3)}, the price of the share plus the put."
    elif form == "rente":
        P = rund(round(P * 20) / 20, 2)
        PV = S + P - C
        svar = (K / PV) ** (1 / T) - 1
        vis = _pct
        if not 0.012 < svar < 0.08:
            raise Avvis("urealistisk rente")
        q = (f"<p>{fr} The stock trades at {v(S)}, the call at {v(C)} and the put at {v(P)}.</p><p>Which yearly risk-free rate do these prices imply? Use annual compounding.</p>")
        bytt = S + C - P
        if K <= S or bytt >= K:
            raise Avvis("fellene gir ikke mening")
        kand = [(K / PV - 1 if T > 1 else 1 - PV / K, "This is the return over two years. The question asks for the rate per year." if T > 1 else
                 "The gain has been divided by the strike price. A rate is the gain divided by what you pay today."),
                ((K / bytt) ** (1 / T) - 1, "The call and the put have swapped signs. A share plus a put equals a call plus PV(K)."),
                ((K / S) ** (1 / T) - 1, "The option prices are missing. The strike price must be compared with S + P − C, not with the stock price alone.")]
        utled = (f"PV(K) = S + P − C = {tall(S)} + {_b(P)} − {_b(C)} = {_b(PV)}. Then " + (
            f"r = {tall(K)}/{_b(PV)} − 1 = {_pct(svar)}" if T == 1 else f"(1 + r)² = {tall(K)}/{_b(PV)} = {tall(K / PV, 5)} and r = {_pct(svar)}"))
        sjekk = f"Discount {tall(K)} with this rate and you get {_b(PV)} back."
    elif form == "strike":
        P = rund(P, 2)
        svar, vis = (S + P - C) * (1 + rf) ** T, (lambda x: v(x, 3))
        q = (f"<p>A European call and a European put on {selskap} have the same strike price and expire in {_år(T)}. The stock pays no dividends and trades at {v(S)}. The call costs "
             f"{v(C)} and the put {v(P)}. {rt}</p><p>What is the strike price?</p>")
        kand = [(S + P - C, "This is the present value of the strike price. Move it forward to the expiry date."),
                ((S + C - P) * (1 + rf) ** T, "The call and the put have swapped signs. A share plus a put equals a call plus PV(K)."),
                ((S + P - C) * (1 + rf) if T > 1 else S * (1 + rf), "It has been moved forward one year only. The options expire in two years." if T > 1 else
                 "The option prices are missing. This is only the value of the stock price in one year."),
                ((S + P - C) / (1 + rf) ** T, "It has been discounted once more. The present value must be moved forward.")]
        utled = (f"PV(K) = S + P − C = {tall(S)} + {_b(P)} − {_b(C)} = {_b(S + P - C)}. Then K = {_b(S + P - C)} × {_et(1 + rf)}{'' if T == 1 else '<sup>2</sup>'} = {tall(svar, 3)}")
        sjekk = f"The put costs {'more' if P > C else 'less'} than the call, which fits with {'a strike price above' if svar > S * (1 + rf) ** T else 'a strike price below'} the forward value of the stock, {tall(S * (1 + rf) ** T, 3)}."
        if (P > C) != (svar > S * (1 + rf) ** T):
            raise Avvis("sjekken stemmer ikke")
    elif form == "utbytte":
        D = r.choice([2, 2.5, 3, 3.5, 4, 5])
        PVD = D / (1 + rf) ** 0.5
        C = _bs("C", S - PVD, K, rf, T, sig)
        P = C - (S - PVD) + PV
        if C < 2 or P < 2:
            raise Avvis("for billig")
        svar, vis = P, (lambda x: v(x, 3))
        q = (f"<p>European options on {selskap} with a strike price of {v(K)} expire in one year. The stock trades at {v(S)} and pays a dividend of {v(D)} in six months. The call trades at "
             f"{v(C)}. {rt}</p><p>What must the put cost?</p>")
        kand = [(C - S + PV, "The dividend is missing. The holder of the share gets it, but the holder of the options does not."),
                (C - S - PVD + PV, "The dividend has the wrong sign. It lowers the stock price later, so it makes the put worth more."),
                (C - S + D + K, "Nothing has been discounted. Both the dividend and the strike price come later."),
                (C - S + PVD + K, "The strike price has not been discounted. It is paid at expiry.")]
        utled = (f"PV(dividend) = {_b(D)}/{_et(1 + rf)}<sup>0.5</sup> = {tall(PVD, 3)}. Then P = C − S + PV(dividend) + PV(K) = {_b(C)} − {tall(S)} + {tall(PVD, 3)} + {tall(PV, 3)} = "
                 f"{tall(svar, 3)}")
        sjekk = f"Without the dividend the put would cost {tall(C - S + PV, 3)}. A dividend makes the stock drop, so a put must cost more."
    elif form == "straddle":
        svar, vis = C + P, (lambda x: v(x, 3))
        q = (f"<p>{fr} The stock trades at {v(S)} and the call at {v(C)}. {rt}</p><p>What does it cost to buy one straddle, that is one call and one put with this strike price?</p>")
        kand = [(P, "This is the price of the put alone. A straddle also has the call."),
                (2 * C, "The put has been given the same price as the call. Use parity to find what the put costs."),
                (2 * C - S + K, "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
                (2 * C - S + ett, "The strike price has been discounted for one year only. The options expire in two years.")]
        utled = f"P = C − S + PV(K) = {_b(C)} − {tall(S)} + {tall(PV, 3)} = {tall(P, 3)}. The straddle costs {_b(C)} + {tall(P, 3)} = {tall(svar, 3)}"
        sjekk = f"Share + put = {tall(S + P, 3)} and call + PV(K) = {tall(C + PV, 3)}. The price of the put is right."
    else:                                                       # protective: S + P direkte fra callen
        svar, vis = C + PV, (lambda x: v(x, 3))
        q = (f"<p>{fr} The call trades at {v(C)}. {rt}</p><p>What does a protective put cost, that is one share and one put with this strike price?</p>")
        kand = [(C + K, "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
                (PV, "The call is missing. The protective put equals a call plus the strike price in the bank."),
                (PV - C, "The call has been subtracted. The protective put equals a call plus the strike price in the bank."),
                (K, "This is the lowest payoff at expiry. The question asks for the cost today.")]
        utled = f"S + P = C + PV(K) = {_b(C)} + {tall(PV, 3)} = {tall(svar, 3)}"
        sjekk = f"The package pays at least {tall(K)}, so it must cost at least {tall(PV, 3)}. It does."
    skala, enhet = (100, "%") if form == "rente" else (1, v.tegn)
    rest = kand[1:]
    if form not in ("rente",):
        r.shuffle(rest)
    rel, slakk = (0.002, 0.051 if form == "rente" else 0.011) if form in ("rente", "tbill", "obl") else (
        None, _slakk(S + P - C, rf, T, svar, frem=True) if form == "strike" else _slakk(K, rf, T, svar))
    feller = _velg(svar, kand[:1] + rest, rel=0.021, mind=0.0011 if form == "rente" else max(0.05, 2.5 * slakk))
    if any(x <= 0 for x, _ in feller):
        raise Avvis("negativ felle")
    pv_steg = ("" if form in ("rente", "strike", "obl") else
               f"<p><b>Step 1: the present value of the strike price.</b> " + (
                   f"The bond with face value 100 costs {tall(B, 2)}. You need {_et(K / 100)} of them: {_et(K / 100)} × {tall(B, 2)} = {tall(PV, 3)}." if form == "tbill" else
                   f"PV(K) = {_pvtekst(K, rf, T)}.") + "</p>")
    full = (HVA_PARITET + _paritettabell(K if form != "strike" else rund(svar)) .replace(tall(rund(svar)) if form == "strike" else "\0", "K" if form == "strike" else "\0")
            + pv_steg
            + f"<p><b>Step {2 if pv_steg else 1}: solve parity.</b> {utled}.</p><p>The answer is <b>{vis(svar)}</b>.</p>"
            + f"<p><b>Check.</b> {sjekk}</p>"
              "<p><b>Remember:</b> start from share + put = call + PV(K). Then no sign can go wrong.</p>")
    return sporsmal(q, _alt(svar, feller, vis), f"<p><b>{vis(svar)}.</b> {utled}.</p>", full,
                    tall=tallsvar(enhet=enhet, skala=skala, rel=rel, abs=slakk))


# ---------------------------------------------------------------- arbitrasjen
def _arbdata(r, form):
    """Trekker et sett priser der pariteten er brutt (eller holder, i formen «null»)."""
    v = Val(r.choice(["$", "$", "NOK"]))
    zcb = form in ("zcb1", "zcb1d", "zcb2", "null")
    T = 2 if form in ("r2", "r2d", "zcb2") else 1
    K = r.randrange(60, 146, 5)
    if K == 100 and zcb:
        raise Avvis("K er lik pålydende")
    S = K + r.choice([-10, -8, -7, -6, -5, -4, -3, 3, 4, 5, 6, 7, 8, 10])
    rf = r.choice([0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05])
    sig = r.choice([0.2, 0.25, 0.3, 0.35])
    B = rund(100 / (1 + rf) ** T, 1 if form == "null" else 2)
    PV = K * B / 100 if zcb else _pv(K, rf, T)
    C = _bs("C", S, K, rf, T, sig)
    P = rund(round((C - S + PV) * 20) / 20, 2)
    dyr = form.endswith("d") or (form in ("n", "zcb2") and r.random() < 0.5)      # er aksje + put den dyre siden?
    skift = r.choice([0.8, 1, 1.2, 1.5, 1.8, 2, 2.4, 2.75, 3, 3.5])
    if form == "null":
        P = rund(C - S + PV, 4)
        if abs(P - rund(P, 2)) > 1e-9:
            raise Avvis("prisene går ikke opp i øre")
        skift = 0
    hva = r.choice(["C", "P"])
    if skift:                                                   # flytt én av opsjonsprisene
        if hva == "P":
            P += skift if dyr else -skift
        else:
            C += -skift if dyr else skift
    P, C = rund(P, 2), rund(C, 2)
    if P < 1.5 or C < 1.5 or abs(P - C) < 0.6 or C < max(0, S - PV) + 0.3 or P < max(0, PV - S) + 0.3:
        raise Avvis("urimelige priser")
    a, b = S + P, C + PV
    if form != "null" and (abs(a - b) < 0.4 or (a > b) != dyr):
        raise Avvis("for liten forskjell")
    return dict(v=v, zcb=zcb, T=T, K=K, S=S, rf=rf, B=B, PV=PV, C=C, P=P, dyr=dyr, a=a, b=b, gev=abs(a - b))


def _arbtabell(d):
    """Handlene med kontantstrøm i dag og i de to sonene ved forfall."""
    K, f = d["K"], (-1 if d["dyr"] else 1)                      # f = 1: kjøp aksje + put, selg call + obligasjon
    n = d["K"] / 100
    s_ = lambda x, dd=3: ("+" if x > 0 else "") + (tall(x, dd) if x != int(x) else tall(x))
    bond = (f"{'Sell' if f > 0 else 'Buy'} {_et(n)} bond{'' if n == 1 else 's'}" if d["zcb"] else f"{'Borrow' if f > 0 else 'Lend'} {tall(d['PV'], 3)}")
    rad = [
        [f"{'Buy' if f > 0 else 'Short'} the share", s_(-f * d["S"]), ("" if f > 0 else MINUS) + ST, ("" if f > 0 else MINUS) + ST],
        [f"{'Buy' if f > 0 else 'Sell'} the put", s_(-f * d["P"], 2), f"{tall(K)} − {ST}" if f > 0 else f"{ST} − {tall(K)}", "0"],
        [f"{'Sell' if f > 0 else 'Buy'} the call", s_(f * d["C"], 2), "0", f"{tall(K)} − {ST}" if f > 0 else f"{ST} − {tall(K)}"],
        [bond, s_(f * d["PV"]), s_(-f * K), s_(-f * K)],
        ["<b>Sum</b>", f"<b>{s_(d['gev'])}</b>", "<b>0</b>", "<b>0</b>"]]
    # kontroll: summen er null ved forfall for alle kurser, og gevinsten kommer i dag
    for s in range(0, 401):
        if abs(f * (s + max(K - s, 0) - max(s - K, 0) - K)) > 1e-9:
            raise ValueError("arbitrasjen er ikke risikofri")
    if abs(f * (-d["S"] - d["P"] + d["C"] + d["PV"]) - d["gev"]) > 1e-9:
        raise ValueError("gevinsten stemmer ikke")
    return _tab(["Action today", "Today", f"{ST} &lt; {tall(K)}", f"{ST} &gt; {tall(K)}"], rad)


def _arbtekst(d, selskap):
    v = d["v"]
    t = (f"European options on {selskap} with a strike price of {v(d['K'])} expire in {_år(d['T'])}. The stock pays no dividends and trades at {v(d['S'])}. The call costs {v(d['C'], 2)} and the "
         f"put {v(d['P'], 2)}. ")
    if d["zcb"]:
        return t + f"A {'one' if d['T'] == 1 else 'two'}-year risk-free zero-coupon bond with a face value of {v(100)} trades at {v(d['B'], 2)}."
    return t + f"You can borrow and lend at a risk-free rate of {_ep(d['rf'])} per year with annual compounding."


ARB_HJELP = hjelp3(
    "Two packages pay the same at expiry: a share plus a put, or a call plus the strike price in risk-free bonds. If their costs differ today, there is money to earn without "
    "risk.",
    "Put-call parity without dividends: S + P = C + PV(K). Buy the cheap package and sell the dear one. The profit today is the difference between the two costs. At expiry the cash "
    "flows cancel in every state.",
    "<p><b>Step 1: PV(K).</b> Discount the strike price, or scale the zero-coupon bond so that it pays exactly K.</p>"
    "<p><b>Step 2: the cost of each package.</b> S + P on one side, C + PV(K) on the other.</p>"
    "<p><b>Step 3: buy the cheap one, sell the dear one.</b> Selling a bond means borrowing.</p>"
    "<p><b>Step 4: the cash-flow table.</b> One row per trade, one column for today and one for each state at expiry. The sums at expiry must be zero.</p>"
    "<p><b>Watch out:</b> if the face value of the bond is not the strike price, the number of bonds is not one.</p>")


@familie("opsjon-pararb", tema="opsjon", antall=10, tittel="Parity arbitrage: the profit today", hjelp=ARB_HJELP)
@_former("opsjon-pararb", ["r1", "zcb1", "r2", "r1d", "zcb1d", "n", "r2d", "zcb2", "null", "r2"])
def _(r, form):
    d = _arbdata(r, form)
    v, K, PV = d["v"], d["K"], d["PV"]
    n = r.choice([100, 200, 300, 500, 1000]) if form == "n" else 1
    svar = 0 if form == "null" else d["gev"] * n
    selskap = r.choice(NAVNELISTE)
    q = (f"<p>{_arbtekst(d, selskap)} You can sell short and trade fractions without costs.</p>"
         + (f"<p>How much can you earn today, without risk, if you do this with {tall(n)} shares? Write 0 if there is no arbitrage.</p>" if n > 1 else
            "<p>How much can you earn today, without risk, for each share you trade? Write 0 if there is no arbitrage.</p>"))
    gal = lambda pv: abs(d["a"] - d["C"] - pv) * n
    feil_dir = lambda x: abs(d["S"] + d["C"] - d["P"] - x) * n
    kand = [(gal(d["B"]) if d["zcb"] else gal(K), f"One whole bond has been used. It pays 100 at expiry, but the strike price is {tall(K)}. You need {_et(K / 100)} bonds." if d["zcb"] else
             "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
            (gal(_pv(K, d["rf"], 1)) if d["T"] == 2 and not d["zcb"] else None, "The strike price has been discounted for one year only. The options expire in two years."),
            (feil_dir(PV), "The call and the put have been swapped. The put belongs together with the share."),
            (gal(K) if d["zcb"] else None, "The strike price has not been discounted. It is paid at expiry, so only its present value counts today."),
            (d["gev"] * (1 + d["rf"]) ** d["T"] * n if d["T"] == 2 and form != "null" else None, "The profit has been moved forward to the expiry date. You have it already today."),
            (d["gev"] if n > 1 else None, f"This is the profit for one share. You trade {tall(n)}."),
            (d["P"] if form == "null" else None, "This is the price of the put. The profit is the difference between the costs of the two packages."),
            (abs(d["P"] - d["C"]) * n, "This is the difference between the two option prices. The share and the strike price are missing.")]
    rel, slakk = (0.002, 0.011) if d["zcb"] else (None, _slakk(n * K, d["rf"], d["T"], svar))
    feller = _velg(svar, kand, rel=0.03, mind=max(0.08 * n, 2.5 * slakk))
    vis = _tre(v) if n == 1 else (lambda x: v(x, 2))
    pvt = (f"{_et(K / 100)} × {tall(d['B'], 2)} = {tall(PV, 3)}" if d["zcb"] else _pvtekst(K, d["rf"], d["T"]))
    billig, dyr = ("call + PV(K)", "share + put") if d["a"] > d["b"] else ("share + put", "call + PV(K)")
    kost = f"share + put = {tall(d['S'])} + {tall(d['P'], 2)} = {tall(d['a'], 2)} and call + PV(K) = {tall(d['C'], 2)} + {tall(PV, 3)} = {tall(d['b'], 3)}"
    if form == "null":
        kort = f"<p><b>{vis(0)}.</b> PV(K) = {pvt}. Then {kost}. The two packages cost the same, so there is nothing to earn.</p>"
        slutt = ("<p><b>Step 3: compare.</b> The two packages cost exactly the same. Parity holds, so no trade gives a sure profit. The answer is <b>0</b>.</p>"
                 "<p><b>Check.</b> Buy one package and sell the other. The cash flow is zero today and zero at expiry. You neither win nor lose.</p>"
                 "<p><b>Remember:</b> the exam also has questions where the prices are right. Show both sums and say that there is no arbitrage.</p>")
    else:
        kort = f"<p><b>{vis(svar)}.</b> PV(K) = {pvt}. Then {kost}. Buy the cheap package, sell the dear one and keep {tall(d['gev'], 3)}{' per share' if n > 1 else ''} today.</p>"
        slutt = (f"<p><b>Step 3: trade.</b> The package {billig} is the cheap one. Buy it and sell {dyr}.</p>" + _arbtabell(d)
                 + (f"<p>With {tall(n)} shares: {tall(n)} × {tall(d['gev'], next(m for m in range(3, 9) if tall(rund(n * rund(d['gev'], m), 2), 2) == tall(svar, 2)))} = {tall(svar, 2)}.</p>" if n > 1 else "")
                 + f"<p>You earn <b>{vis(svar)}</b> today and owe nothing at expiry.</p>"
                   "<p><b>Check.</b> Both columns at expiry sum to zero. If one of them does not, a sign or the number of bonds is wrong.</p>"
                   "<p><b>Remember:</b> the exam wants the table, not only the number. State which side is cheap, list the four trades and show the zeros.</p>")
    full = (HVA_PARITET + f"<p><b>Step 1: the present value of the strike price.</b> PV(K) = {pvt}.{' The bonds must pay exactly the strike price, so you need ' + _et(K / 100) + ' of them.' if d['zcb'] else ''}</p>"
            f"<p><b>Step 2: the cost of each package.</b> {_stor(kost)}.</p>" + slutt)
    return sporsmal(q, _alt(svar, feller, vis), kort, full, tall=tallsvar(enhet=v.tegn, rel=rel, abs=slakk))


# ---------------------------------------------------------------------------
# opsjon-handler · Hvilke handler låser inn arbitrasjen (tekstsvar)
# ---------------------------------------------------------------------------
@familie("opsjon-handler", tema="opsjon", antall=10, tittel="Parity arbitrage: which trades today", hjelp=ARB_HJELP)
@_former("opsjon-handler", ["r1d", "zcb1", "r2", "zcb1d", "r1", "null", "zcb2", "r2d", "zcb1", "r1d"])
def _(r, form):
    d = _arbdata(r, form)
    v, K, PV, f = d["v"], d["K"], d["PV"], (-1 if d["dyr"] else 1)
    selskap = r.choice(NAVNELISTE)

    def tekst(s, p, c, b):
        """s, p, c er +1 (kjøp) eller −1 (selg). b er beløpet i obligasjonen: > 0 er utlån eller kjøpte obligasjoner."""
        kj, sg = [], []
        (kj if p > 0 else sg).append("the put")
        (kj if c > 0 else sg).append("the call")
        ak = "buy the share" if s > 0 else "short the share"
        if d["zcb"]:
            bo = f"{'buy' if b > 0 else 'sell'} {_et(abs(b))} bond{'' if abs(b) == 1 else 's'}"
        else:
            bo = f"{'lend' if b > 0 else 'borrow'} {v(abs(b), 3)}"
        deler = [ak] + ([f"buy {_og(kj)}"] if kj else []) + ([f"sell {_og(sg)}"] if sg else []) + [bo]
        return _stor(_og(deler))

    def strom(s, p, c, b):
        """Kontantstrøm i dag og verdien ved forfall på et rutenett."""
        pris = d["B"] if d["zcb"] else 1
        idag = -s * d["S"] - p * d["P"] - c * d["C"] - b * pris
        slutt_ = (lambda x: b * 100) if d["zcb"] else (lambda x: b * (1 + d["rf"]) ** d["T"])
        return idag, [s * x + p * max(K - x, 0) + c * max(x - K, 0) + slutt_(x) for x in range(0, 401, 5)]

    m = K / 100 if d["zcb"] else PV                             # obligasjoner eller beløp
    rett = (f, f, -f, -f * m)
    ingen = "Do nothing: the two packages cost the same, so there is no arbitrage"
    gal_m = 1 if d["zcb"] else K
    feil = [
        ((-f, -f, f, f * m), "All four trades are turned around. This buys the dear package and sells the cheap one, so you pay today and get nothing back."),
        ((f, f, -f, -f * gal_m), (f"One bond pays 100 at expiry, but you need {tall(K)}. The cash flows at expiry do not cancel." if d["zcb"] else
                                  f"This is the strike price, not its present value. With interest it grows to more than {tall(K)} at expiry.")),
        ((f, -f, f, -f * m), "The call and the put are swapped. The package then moves two for one with the stock, so there is risk."),
        ((f, f, -f, f * m), "The bond goes the wrong way. The share and the options together leave you with the strike price at expiry, so you must take the other side with bonds.")]
    if form == "null":
        i0, sl = strom(*rett)
        if abs(i0) > 1e-9 or any(abs(x) > 1e-9 for x in sl):
            raise Avvis("pariteten holder ikke")
        g = lambda t: "The two packages cost exactly the same. This gives zero today and zero at expiry, so you earn nothing." if t == 0 else \
            f"One bond pays 100 at expiry, but the strike price is {tall(K)}. The cash flows at expiry do not cancel, so this is a bet."
        alt = [R(ingen), F(tekst(*rett), g(0)), F(tekst(*feil[0][0]), g(0)), F(tekst(*feil[1][0]), g(1))]
    else:
        i0, sl = strom(*rett)
        if i0 < 0.3 or any(abs(x) > 1e-6 for x in sl):
            raise ValueError("de riktige handlene er ikke en arbitrasje")
        for t, _ in feil:
            j0, sj = strom(*t)
            if j0 > -1e-9 and all(x > -1e-6 for x in sj):
                raise Avvis("en felle er også en arbitrasje")
        valg = [feil[0], feil[1]] + ([(None, "The two packages do not cost the same. Compute PV(K) first and compare the sums.")] if r.random() < 0.35 else
                                     [feil[2 if r.random() < 0.5 else 3]])
        alt = [R(tekst(*rett))] + [F(ingen if t is None else tekst(*t), txt) for t, txt in valg]
    q = (f"<p>{_arbtekst(d, selskap)} You can sell short and trade fractions without costs.</p><p>Which trades give you a profit today and leave you with exactly zero at expiry?</p>")
    pvt = (f"{_et(K / 100)} × {tall(d['B'], 2)} = {tall(PV, 3)}" if d["zcb"] else _pvtekst(K, d["rf"], d["T"]))
    kost = f"share + put = {tall(d['S'])} + {tall(d['P'], 2)} = {tall(d['a'], 2)} and call + PV(K) = {tall(d['C'], 2)} + {tall(PV, 3)} = {tall(d['b'], 3)}"
    if form == "null":
        kort = f"<p><b>No trade works.</b> PV(K) = {pvt}. Then {kost}. Parity holds exactly.</p>"
        slutt = ("<p><b>Step 3: compare.</b> The packages cost the same, so parity holds. Every way of buying one and selling the other gives zero today and zero at expiry.</p>"
                 "<p><b>Check.</b> A trade that gives money today must then cost money in some state at expiry. That is a bet, not an arbitrage.</p>"
                 "<p><b>Remember:</b> compute both sums before you choose. The answer can be that the prices are right.</p>")
    else:
        kort = (f"<p><b>{tekst(*rett)}.</b> PV(K) = {pvt}. Then {kost}. Buy the cheap package and sell the dear one. You keep {tall(d['gev'], 3)} today.</p>")
        slutt = (f"<p><b>Step 3: buy cheap, sell dear.</b> {'Call + PV(K)' if d['dyr'] else 'Share + put'} is the cheap package.</p>" + _arbtabell(d)
                 + f"<p>You earn {tall(d['gev'], 3)} today and the sums at expiry are zero in both states.</p>"
                   "<p><b>Check.</b> Ask what you owe at expiry. " + (
                     f"You own the share and the put, so you can always get {tall(K)} for the share or hand it to the holder of the call for {tall(K)}. That pays back the "
                     f"{'bonds' if d['zcb'] else 'loan'}.</p>" if not d["dyr"] else
                     f"The {'bonds pay' if d['zcb'] else 'bank pays'} you {tall(K)}. With that you buy one share, either through your call or from the holder of the put. You use it to close the short sale.</p>")
                 + "<p><b>Remember:</b> the share and the put always go the same way. The call and the bond go the other way.</p>")
    full = (HVA_PARITET + f"<p><b>Step 1: the present value of the strike price.</b> PV(K) = {pvt}.</p><p><b>Step 2: the cost of each package.</b> {_stor(kost)}.</p>" + slutt)
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# opsjon-bidask · Paritet med kjøps- og salgskurs
# ---------------------------------------------------------------------------
@familie("opsjon-bidask", tema="opsjon", antall=8, tittel="Parity with bid and ask prices",
         hjelp=hjelp3(
             "Every price comes in two versions. You buy at the ask, which is the high one. You sell at the bid, which is the low one. The package itself is the same as before.",
             "A share built from options: S = C − P + PV(K). When you buy the package, you buy the call, sell the put and buy the bonds. When you sell it, every trade is turned "
             "around.",
             "<p><b>Step 1: solve parity for what you want to build.</b> A plus means buy and a minus means sell.</p>"
             "<p><b>Step 2: one price per position.</b> Ask where you buy, bid where you sell.</p>"
             "<p><b>Step 3: scale the bond</b> so that it pays exactly the strike price.</p>"
             "<p><b>Step 4: add up.</b> When you build something you want to own, the sum is a cost. When you sell it, turn all the signs and all the prices.</p>"
             "<p><b>Watch out:</b> you never trade at the middle price. And only a risk-free bond pays the strike price for sure.</p>"))
@_former("opsjon-bidask", ["ask", "bid", "call", "gev_kjop", "ask", "put", "gev_salg", "bid"])
def _(r, form):
    v = Val(r.choice(["$", "NOK", "NOK"]))
    K = r.randrange(60, 141, 4)
    if K == 100:
        raise Avvis("K er lik pålydende")
    S0 = K + r.choice([-9, -7, -5, -4, -3, 3, 4, 5, 7, 9])
    rf, sig = r.choice([0.02, 0.03, 0.04, 0.05]), r.choice([0.2, 0.25, 0.3, 0.35])
    Bm = 100 / (1 + rf)
    Cm = _bs("C", S0, K, rf, 1, sig)
    Pm = Cm - S0 + K * Bm / 100
    if Cm < 3 or Pm < 3:
        raise Avvis("for billig")
    h = lambda x, w: (rund(x - w, 2), rund(x + w, 2))           # (bid, ask)
    Cb, Ca = h(Cm, r.choice([0.1, 0.15, 0.2, 0.25]))
    Pb, Pa = h(Pm, r.choice([0.1, 0.15, 0.2, 0.25]))
    Bb, Ba = h(Bm, r.choice([0.02, 0.05, 0.1]))
    m = K / 100
    ask_syn, bid_syn = Ca - Pb + m * Ba, Cb - Pa + m * Bb
    skift = r.choice([0.8, 1, 1.25, 1.5, 2])
    if form == "gev_kjop":
        Sb = rund(ask_syn + skift, 2)
        Sa = rund(Sb + r.choice([0.1, 0.2, 0.3]), 2)
    elif form == "gev_salg":
        Sa = rund(bid_syn - skift, 2)
        Sb = rund(Sa - r.choice([0.1, 0.2, 0.3]), 2)
    else:
        Sb, Sa = h(S0, r.choice([0.1, 0.15, 0.2]))
    selskap = r.choice(NAVNELISTE)
    rader = [[f"Call, strike price {tall(K)}", tall(Cb, 2), tall(Ca, 2)], [f"Put, strike price {tall(K)}", tall(Pb, 2), tall(Pa, 2)],
             ["Risk-free zero-coupon bond, face value 100", tall(Bb, 2), tall(Ba, 2)]]
    if form in ("gev_kjop", "gev_salg", "call", "put"):
        rader = [["Share", tall(Sb, 2), tall(Sa, 2)]] + rader
    egen = form in ("ask", "bid") and r.random() < 0.6          # obligasjonen selskapet selv har utstedt, som i høst 2021
    if egen:
        kb, ka = rund(Bb - r.choice([1.5, 2, 2.5]), 2), 0
        ka = rund(kb + 0.15, 2)
        rader.append([f"Zero-coupon bond issued by {selskap}, face value 100", tall(kb, 2), tall(ka, 2)])
    if form == "put":
        rader = [x for x in rader if not x[0].startswith("Put")]
    if form == "call":
        rader = [x for x in rader if not x[0].startswith("Call")]
    tabell = _tab(["", f"Bid ({v.tegn})", f"Ask ({v.tegn})"], rader)
    innl = f"<p>The options are European and expire in one year. The bonds mature on the same day. {selskap} pays no dividends before that.</p>" + tabell
    mid = lambda a, b: (a + b) / 2
    if form == "ask":
        svar = ask_syn
        q = innl + "<p>You want a package of options and bonds that pays exactly the stock price in one year. What does it cost to buy this package today?</p>"
        kand = [(bid_syn, "This is what you get if you sell the package. When you buy, you pay the high prices and receive the low ones."),
                (Ca - Pa + m * Ba, "The put has been sold at the ask price. When you sell, you only get the bid price."),
                (Ca - Pb + Ba, f"One whole bond has been used. It pays 100, but the strike price is {tall(K)}. You need {_et(m)} bonds."),
                (Ca - Pb + m * ka if egen else None, "The company's own bond has been used. It is not risk-free, so it may pay less than its face value."),
                (Ca - Pb + K, "The strike price has not been discounted. You only need the bonds that pay it in one year.")]
        rad = [["Buy the call", tall(Ca, 2)], ["Sell the put", tall(-Pb, 2)], [f"Buy {_et(m)} bonds", f"{_et(m)} × {tall(Ba, 2)} = {tall(m * Ba, 3)}"], ["<b>Cost</b>", f"<b>{tall(svar, 3)}</b>"]]
        kort = f"S = C − P + PV(K). You buy the call at the ask, sell the put at the bid and buy {_et(m)} bonds at the ask: {tall(Ca, 2)} − {tall(Pb, 2)} + {tall(m * Ba, 3)} = {tall(svar, 3)}."
        mening = "So nobody will pay more than this for the share itself. If its bid price is higher, you buy the package and sell the share."
    elif form == "bid":
        svar = bid_syn
        q = innl + "<p>You sell a package of options and bonds that pays exactly the stock price in one year. How much do you receive for it today?</p>"
        kand = [(ask_syn, "This is what it costs to buy the package. When you sell, you receive the low prices and pay the high ones."),
                (Cb - Pb + m * Bb, "The put has been bought at the bid price. When you buy, you must pay the ask price."),
                (Cb - Pa + Bb, f"One whole bond has been used. It pays 100, but the strike price is {tall(K)}. You need {_et(m)} bonds."),
                (Cb - Pa + m * kb if egen else None, "The company's own bond has been used. It is not risk-free, so it does not give a sure strike price."),
                (Cb - Pa + K, "The strike price has not been discounted. It is paid in one year.")]
        rad = [["Sell the call", tall(Cb, 2)], ["Buy the put", tall(-Pa, 2)], [f"Sell {_et(m)} bonds", f"{_et(m)} × {tall(Bb, 2)} = {tall(m * Bb, 3)}"], ["<b>You receive</b>", f"<b>{tall(svar, 3)}</b>"]]
        kort = f"S = C − P + PV(K), sold. You sell the call at the bid, buy the put at the ask and sell {_et(m)} bonds at the bid: {tall(Cb, 2)} − {tall(Pa, 2)} + {tall(m * Bb, 3)} = {tall(svar, 3)}."
        mening = "So nobody will sell the share itself for less than this. If its ask price is lower, you buy the share and sell the package."
    elif form == "gev_kjop":
        svar = Sb - ask_syn
        q = innl + "<p>How much can you earn today, without risk, for each share you trade?</p>"
        kand = [(Sa - ask_syn, "The share has been sold at the ask price. When you sell, you only get the bid price."),
                (Sb - bid_syn, "The package has been bought at the prices you get when you sell it. You must pay the ask for the call and the bonds."),
                (mid(Sb, Sa) - mid(ask_syn, bid_syn), "Middle prices have been used. You buy at the ask and sell at the bid."),
                (abs(Sb - (Ca - Pb + Ba)), f"One whole bond has been used. It pays 100, but the strike price is {tall(K)}. You need {_et(m)} bonds.")]
        rad = [["Short the share", tall(Sb, 2)], ["Buy the call", tall(-Ca, 2)], ["Sell the put", tall(Pb, 2)], [f"Buy {_et(m)} bonds", tall(-m * Ba, 3)], ["<b>Sum today</b>", f"<b>{tall(svar, 3)}</b>"]]
        kort = f"The package C − P + PV(K) costs {tall(Ca, 2)} − {tall(Pb, 2)} + {tall(m * Ba, 3)} = {tall(ask_syn, 3)}. You can sell the share for {tall(Sb, 2)}. The difference is {tall(svar, 3)}."
        mening = f"At expiry the package gives you {ST}, which is what you need to buy back the share. The sum is zero in every state."
    elif form == "gev_salg":
        svar = bid_syn - Sa
        q = innl + "<p>How much can you earn today, without risk, for each share you trade?</p>"
        kand = [(bid_syn - Sb, "The share has been bought at the bid price. When you buy, you must pay the ask price."),
                (ask_syn - Sa, "The package has been sold at the prices you pay when you buy it. You only get the bid for the call and the bonds."),
                (mid(ask_syn, bid_syn) - mid(Sb, Sa), "Middle prices have been used. You buy at the ask and sell at the bid."),
                (abs(Cb - Pa + Bb - Sa), f"One whole bond has been used. It pays 100, but the strike price is {tall(K)}. You need {_et(m)} bonds.")]
        rad = [["Buy the share", tall(-Sa, 2)], ["Sell the call", tall(Cb, 2)], ["Buy the put", tall(-Pa, 2)], [f"Sell {_et(m)} bonds", tall(m * Bb, 3)], ["<b>Sum today</b>", f"<b>{tall(svar, 3)}</b>"]]
        kort = f"The package C − P + PV(K) can be sold for {tall(Cb, 2)} − {tall(Pa, 2)} + {tall(m * Bb, 3)} = {tall(bid_syn, 3)}. The share costs {tall(Sa, 2)}. The difference is {tall(svar, 3)}."
        mening = f"At expiry the share covers what you owe on the package, which is {ST}. The sum is zero in every state."
    elif form == "call":
        svar = Sa + Pa - m * Bb
        q = innl + "<p>Nobody quotes a call with this strike price, so you build one from the share, the put and bonds. What does it cost today?</p>"
        kand = [(Sb + Pb - m * Ba, "This is what you get if you sell the package. When you build it, you pay the high prices and receive the low ones."),
                (Sa + Pa - m * Ba, "The bonds have been sold at the ask price. You borrow by selling bonds, so you only get the bid price."),
                (Sa + Pa - Bb, f"One whole bond has been used. It pays 100, but the strike price is {tall(K)}. You need {_et(m)} bonds."),
                (Sa + Pa - K, "The strike price has not been discounted. You only borrow its present value.")]
        rad = [["Buy the share", tall(Sa, 2)], ["Buy the put", tall(Pa, 2)], [f"Sell {_et(m)} bonds", f"−{_et(m)} × {tall(Bb, 2)} = {tall(-m * Bb, 3)}"], ["<b>Cost</b>", f"<b>{tall(svar, 3)}</b>"]]
        kort = f"C = S + P − PV(K). You buy the share and the put at the ask and sell {_et(m)} bonds at the bid: {tall(Sa, 2)} + {tall(Pa, 2)} − {tall(m * Bb, 3)} = {tall(svar, 3)}."
        mening = f"Above {tall(K)} the package pays {ST} − {tall(K)} and below it pays zero. That is a call."
    else:                                                       # put
        svar = Ca - Sb + m * Ba
        q = innl + "<p>Nobody quotes a put with this strike price, so you build one from the call, the share and bonds. What does it cost today?</p>"
        kand = [(Cb - Sa + m * Bb, "This is what you get if you sell the package. When you build it, you pay the high prices and receive the low ones."),
                (Ca - Sa + m * Ba, "The share has been sold at the ask price. When you sell short, you only get the bid price."),
                (Ca - Sb + Ba, f"One whole bond has been used. It pays 100, but the strike price is {tall(K)}. You need {_et(m)} bonds."),
                (Ca - Sb + K, "The strike price has not been discounted. You only need the bonds that pay it in one year.")]
        rad = [["Buy the call", tall(Ca, 2)], ["Short the share", tall(-Sb, 2)], [f"Buy {_et(m)} bonds", f"{_et(m)} × {tall(Ba, 2)} = {tall(m * Ba, 3)}"], ["<b>Cost</b>", f"<b>{tall(svar, 3)}</b>"]]
        kort = f"P = C − S + PV(K). You buy the call at the ask, short the share at the bid and buy {_et(m)} bonds at the ask: {tall(Ca, 2)} − {tall(Sb, 2)} + {tall(m * Ba, 3)} = {tall(svar, 3)}."
        mening = f"Below {tall(K)} the package pays {tall(K)} − {ST} and above it pays zero. That is a put."
    if svar < 0.3:
        raise Avvis("for lite svar")
    lite = form.startswith("gev")
    feller = _velg(svar, _bland(r, kand[:2], kand[2:]), rel=0.021 if lite or form in ("call", "put") else 0.0035, mind=0.03 if lite else 0.12)
    if any(x <= 0 for x, _ in feller):
        raise Avvis("negativ felle")
    vis = lambda x: v(x, 3)
    full = ("<p><b>Two prices for everything.</b> The ask is what you pay when you buy. The bid is what you get when you sell. The ask is always the higher one. Put-call parity still "
            "tells which positions you need, but each of them has its own price.</p>"
            f"<p><b>Step 1: how many bonds.</b> The package needs {tall(K)} at expiry. One bond pays 100, so you use {_et(m)} bonds{', and only risk-free ones' if egen else ''}.</p>".replace(", and only", ". Use only")
            + "<p><b>Step 2: the right price for each position.</b></p>" + _tab(["Trade", f"Amount ({v.tegn})"], rad)
            + f"<p>The answer is <b>{vis(svar)}</b>. {mening}</p>"
              "<p><b>Check.</b> Every price you used must be the one that is worst for you. If one of them is good for you, it is on the wrong side.</p>"
              "<p><b>Remember:</b> buy at the ask, sell at the bid. Selling a bond is the same as borrowing.</p>")
    return sporsmal(q, _alt(svar, feller, vis), f"<p><b>{vis(svar)}.</b> {kort}</p>", full,
                    tall=tallsvar(enhet=v.tegn, rel=0.0002 if not lite and form not in ("call", "put") else 0.001, abs=0.0106))


# ---------------------------------------------------------------------------
# opsjon-tak · Det meste (eller minste) en payoff kan koste i dag
# ---------------------------------------------------------------------------
HVA_TAK = ("<p><b>Why a payoff limits the price.</b> If a package can never pay more than a fixed amount, nobody should pay more for it than that amount costs in the bank today. If it "
           "always pays at least that amount, it cannot cost less. If a price breaks the limit, you buy the cheap one and sell the dear one.</p>")


@familie("opsjon-tak", tema="opsjon", antall=8, tittel="The most or least a payoff can cost today",
         hjelp=hjelp3(
             "You do not know the prices of the options. But you know what the package can pay at expiry. That is enough to say how much it can cost today.",
             "Highest price today = PV(highest payoff). Lowest price today = PV(lowest payoff). PV means divided by (1 + r)<sup>T</sup>. When the payoff is the same in every state, the "
             "two meet and the price is exact. Not on the formula sheet.",
             "<p><b>Step 1: the payoff zone by zone.</b> Find the highest and the lowest level at expiry.</p>"
             "<p><b>Step 2: which one do you need?</b> The most it can cost comes from the highest payoff. The least comes from the lowest payoff.</p>"
             "<p><b>Step 3: discount</b> that level for the time to expiry.</p>"
             "<p><b>Watch out:</b> the payoff comes at expiry, so the limit today is always smaller than the payoff itself.</p>"))
@_former("opsjon-tak", ["bear", "boks", "gulv", "fly", "diff", "krage", "gev", "dekket"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    T = {"bear": 2, "boks": r.choice([1, 2]), "gulv": 2, "fly": 2, "diff": 1, "krage": 1, "gev": r.choice([1, 2]), "dekket": 2}[form]
    rf = r.choice([0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05])
    g = r.choice([15, 20, 25, 30, 40])
    K1 = r.randrange(60, 131, 5)
    K2 = K1 + g
    selskap = r.choice(NAVNELISTE)
    pv = lambda x, t=T: x / (1 + rf) ** t
    tid = f"European options on {selskap} expire in {_år(T)}. The stock pays no dividends. {_rentetekst(rf)}"
    flere = lambda x: (pv(x, 1), "It has been discounted for one year only. The options expire in two years.") if T == 2 else (None, "")
    regn = lambda x: f"{tall(x)}/{_et(1 + rf)}{'' if T == 1 else '<sup>2</sup>'}"
    if form in ("bear", "fly", "krage", "dekket"):
        ben = STRAT[{"bear": "bear", "fly": "butterfly", "krage": "collar", "dekket": "covered"}[form]]([K1, K2, K2 + g] if form == "fly" else [K1, K2] if form != "dekket" else [K1])
        nivå = {"bear": g, "fly": g, "krage": K2, "dekket": K1}[form]
        svar = pv(nivå)
        q = f"<p>{tid} You want to {_bliste(ben, v)}.</p><p>What is the most this package can cost today without giving an arbitrage?</p>"
        if form == "bear":
            kand = [(g, "The payoff has not been discounted. You get it at expiry, so it is worth less today."), flere(g),
                    (pv(K2), "The put you sold is missing. Below the lower strike price you must pay its holder."),
                    (g * (1 + rf) ** T, "The payoff has been moved forward instead of back to today.")]
        elif form == "fly":
            kand = [(g, "The payoff has not been discounted. You get it at expiry, so it is worth less today."), flere(g),
                    (pv(2 * g), "This uses the distance between the two outer strike prices. The line turns down already at the middle one."),
                    (pv(K2), "This is the present value of the middle strike price. The payoff there is only the distance from the lowest strike price.")]
        elif form == "krage":
            kand = [(K2, "The payoff has not been discounted. You get it at expiry, so it is worth less today."),
                    (pv(K1), "This is the least the package can cost. It comes from the lowest payoff, which the put guarantees."),
                    (pv(g), "This is the distance between the strike prices. The share is in the package too, so the payoff is much higher."),
                    (pv(K1 + K2), "The two strike prices have been added. The payoff can never pass the higher one.")]
        else:
            kand = [(K1, "The payoff has not been discounted. You get it at expiry, so it is worth less today."), flere(K1),
                    (K1 * (1 + rf) ** T, "The payoff has been moved forward instead of back to today."),
                    (0, "This is the lowest payoff, when the stock is worthless. The most the package can cost comes from the highest payoff.")]
        hvor = {"bear": f"below {tall(K1)}", "fly": f"at exactly {tall(K2)}", "krage": f"above {tall(K2)}", "dekket": f"above {tall(K1)}"}[form]
        steg2 = (f"<p><b>Step 2: the highest payoff.</b> It is {tall(nivå)}. You get it when the stock ends {hvor}.</p><p><b>Step 3: discount.</b> {regn(nivå)} = {tall(svar, 3)}.</p>")
        sjekk = (f"Suppose the package cost more. Then you would sell it and put {tall(svar, 3)} in the bank. At expiry you have {tall(nivå)}, which covers what you owe in every state. The rest "
                 "is a sure profit today.")
        kort = f"The package never pays more than {tall(nivå)}. That amount costs {regn(nivå)} = {tall(svar, 3)} today."
        tabell = _sonetabell(ben)
    elif form == "gulv":
        S = K1 - r.randrange(8, 16)
        if S > pv(K1) - 1:
            raise Avvis("aksjen er dyrere enn gulvet")
        ben, svar = STRAT["protective"]([K1]), pv(K1)
        q = (f"<p>{tid} The stock trades at {v(S)}. You want to {_bliste(ben, v)}.</p><p>What is the least this package can cost today without giving an arbitrage?</p>")
        kand = [(K1, "The payoff has not been discounted. You get it at expiry, so it is worth less today."), flere(K1),
                (S, "This is the price of the share alone. The put is worth something too, since the package always pays at least the strike price."),
                (pv(S), "The stock price has been discounted. It is already a price today.")]
        steg2 = (f"<p><b>Step 2: the lowest payoff.</b> It is {tall(K1)}. Above {tall(K1)} the package pays even more.</p><p><b>Step 3: discount.</b> {regn(K1)} = {tall(svar, 3)}. The share alone costs "
                 f"{tall(S)}, which is a weaker limit.</p>")
        sjekk = (f"Suppose the package cost less. Then you would buy it and borrow {tall(svar, 3)}. At expiry you owe {tall(K1)}, which the package always pays. The rest is a sure profit today.")
        kort = f"The package never pays less than {tall(K1)}. That amount costs {regn(K1)} = {tall(svar, 3)} today, so the package must cost at least that."
        tabell = _sonetabell(ben)
    elif form == "boks":
        ben, svar = [(1, "C", K1), (-1, "C", K2), (1, "P", K2), (-1, "P", K1)], pv(g)
        if any(abs(_pay(ben, s) - g) > 1e-9 for s in range(0, 400)):
            raise ValueError("boksen betaler ikke det samme i alle kurser")
        q = f"<p>{tid} You {_bliste(ben, v)}.</p><p>What must this package cost today?</p>"
        kand = [(g, "The payoff has not been discounted. You get it at expiry, so it is worth less today."),
                (pv(2 * g), "The two spreads have been counted as if both pay in full. When one of them pays, the other one does not."), flere(g),
                (pv(K1 + K2), "The two strike prices have been added. The strike prices cancel except for the distance between them."),
                (g * (1 + rf) ** T, "The payoff has been moved forward instead of back to today.")]
        steg2 = (f"<p><b>Step 2: the payoff is the same everywhere.</b> It is {tall(g)} in every state, so the package is a risk-free bond.</p><p><b>Step 3: discount.</b> {regn(g)} = {tall(svar, 3)}.</p>")
        sjekk = "The highest and the lowest payoff are equal, so the upper and the lower limit meet. That is why the price is exact and not only a limit."
        kort = f"The package pays {tall(g)} in every state. It is a risk-free bond with that face value and costs {regn(g)} = {tall(svar, 3)}."
        tabell = _sonetabell(ben)
    elif form == "diff":
        S = K1 + r.randrange(0, 12)
        p1 = _bs("P", S, K1, rf, T, r.choice([0.2, 0.25, 0.3]))
        if p1 < 2:
            raise Avvis("for billig")
        svar = p1 + pv(g)
        ben = STRAT["bear"]([K1, K2])
        q = (f"<p>{tid} A put with a strike price of {v(K1)} costs {v(p1, 2)}.</p><p>What is the most a put with a strike price of {v(K2)} can cost today without giving an arbitrage?</p>")
        kand = [(p1 + g, "The distance between the strike prices has not been discounted. You get it at expiry."),
                (pv(g), "This is the most the difference between the two prices can be. The price of the first put must be added."),
                (p1 + pv(K2), "The whole strike price has been used. The put you compare with already pays for the lowest part."),
                (p1, "This is the least it can cost. A put with a higher strike price is worth more.")]
        steg2 = (f"<p><b>Step 2: the highest payoff.</b> The spread pays at most {tall(g)}, below {tall(K1)}.</p><p><b>Step 3: discount and add.</b> The two prices can differ by at most {regn(g)} = "
                 f"{tall(pv(g), 3)}. So the put costs at most {tall(p1, 2)} + {tall(pv(g), 3)} = {tall(svar, 3)}.</p>")
        sjekk = (f"Suppose it cost more. Then you would sell it, buy the put with the lower strike price and put {tall(pv(g), 3)} in the bank. The bank covers the most you can owe.")
        kort = f"The higher strike price can give at most {tall(g)} more at expiry. That is worth {regn(g)} = {tall(pv(g), 3)} today. Add the {tall(p1, 2)}."
        tabell = "<p>Compare the two puts by looking at the spread: buy the one with the higher strike price and sell the other.</p>" + _sonetabell(ben)
    else:                                                       # gev: et spread som koster mer enn taket
        ben = STRAT["bull"]([K1, K2])
        c2 = rund(r.randrange(40, 200) / 10 + 0.05 * r.randrange(0, 2), 2)
        over = r.choice([0.4, 0.6, 0.8, 1.0, 1.2, 1.5])
        c1 = rund(round((c2 + pv(g) + over) * 20) / 20, 2)
        svar = c1 - c2 - pv(g)
        if svar < 0.3 or c1 - c2 > g + 1.4 or abs(c1 - c2 - g) < 0.15:
            raise Avvis("for liten eller for åpenbar gevinst")
        q = (f"<p>{tid} A call with a strike price of {v(K1)} trades at {v(c1, 2)} and a call with a strike price of {v(K2)} at {v(c2, 2)}.</p>"
             "<p>How much can you earn today, without risk, for each pair of calls you trade?</p>")
        kand = [(c1 - c2, "This is what you receive for the spread. You must set money aside for what you may owe at expiry."),
                (abs(c1 - c2 - g), "The distance between the strike prices has not been discounted. You owe it at expiry, so less is enough today."),
                (abs(c1 - c2 - pv(g, 1)) if T == 2 else None, "It has been discounted for one year only. The options expire in two years."),
                (g - pv(g), "This is only the interest on the distance between the strike prices. Compare its present value with the price of the spread.")]
        steg2 = (f"<p><b>Step 2: the ceiling.</b> The spread pays at most {tall(g)}, so it should cost at most {regn(g)} = {tall(pv(g), 3)}. It costs {tall(c1, 2)} − {tall(c2, 2)} = {tall(c1 - c2, 2)}.</p>"
                 "<p><b>Step 3: sell it and put the ceiling in the bank.</b></p>"
                 + _tab(["Action today", "Today", f"{ST} &lt; {tall(K1)}", f"{tall(K1)} to {tall(K2)}", f"{ST} &gt; {tall(K2)}"], [
                     [f"Sell C({tall(K1)})", "+" + tall(c1, 2), "0", f"{tall(K1)} − {ST}", f"{tall(K1)} − {ST}"],
                     [f"Buy C({tall(K2)})", tall(-c2, 2), "0", "0", f"{ST} − {tall(K2)}"],
                     [f"Lend {tall(pv(g), 3)}", tall(-pv(g), 3), "+" + tall(g), "+" + tall(g), "+" + tall(g)],
                     ["<b>Sum</b>", f"<b>+{tall(svar, 3)}</b>", f"<b>{tall(g)}</b>", f"<b>{tall(K2)} − {ST}</b>", "<b>0</b>"]]))
        sjekk = "The sums at expiry are never negative. So the money today is free, and you may even get more later.".replace("free, and you", "free. You")
        kort = f"The spread pays at most {tall(g)}, worth {regn(g)} = {tall(pv(g), 3)} today. It sells for {tall(c1 - c2, 2)}. Sell it, put {tall(pv(g), 3)} in the bank and keep the rest."
        tabell = _sonetabell(ben)
    slakk = _slakk({"krage": K2, "dekket": K1, "gulv": K1}.get(form, g), rf, T, svar)
    feller = _velg(svar, _bland(r, kand[:1], kand[1:]), rel=0.021, mind=max(0.05, 2.5 * slakk))
    vis = _tre(v)
    full = (HVA_TAK + "<p><b>Step 1: the payoff zone by zone.</b></p>" + tabell + steg2 + f"<p>The answer is <b>{vis(svar)}</b>.</p><p><b>Check.</b> {sjekk}</p>"
            "<p><b>Remember:</b> you can say a lot about a price without a model. Look at the highest and the lowest payoff and discount them.</p>")
    return sporsmal(q, _alt(svar, feller, vis), f"<p><b>{vis(svar)}.</b> {kort}</p>", full, tall=tallsvar(enhet=v.tegn, abs=slakk))


# ---------------------------------------------------------------------------
# opsjon-grense · Nedre og øvre grense for én opsjon
# ---------------------------------------------------------------------------
@familie("opsjon-grense", tema="opsjon", antall=8, tittel="Price bounds for a call or a put",
         hjelp=hjelp3(
             "An option price has a floor and a ceiling that hold in every model. They follow from parity, since no option can cost less than zero.",
             "European call: at least max(S − PV(K), 0) and at most S. European put: at least max(PV(K) − S, 0) and at most PV(K). An American put is never worth less than K − S. "
             "With dividends, replace S by S − PV(dividends). Not on the formula sheet.",
             "<p><b>Step 1: PV(K).</b> Discount the strike price for the time to expiry.</p>"
             "<p><b>Step 2: which bound?</b> Call or put, floor or ceiling, European or American?</p>"
             "<p><b>Step 3: compare with zero.</b> A floor below zero is no floor. Then the option is only worth at least zero.</p>"
             "<p><b>Step 4: if a price breaks the bound,</b> buy what is too cheap and build the rest from the share and the bank. The distance to the bound is your profit today.</p>"
             "<p><b>Watch out:</b> use PV(K), not K, for a European option.</p>"))
@_former("opsjon-grense", ["call_ned", "put_brutt", "am_put", "put_ned", "call_brutt", "put_tak", "call_null", "call_utb"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    T = {"call_ned": 2, "put_brutt": 1, "am_put": 1, "put_ned": 2, "call_brutt": 1, "put_tak": 2, "call_null": 1, "call_utb": 1}[form]
    rf = r.choice([0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05])
    K = r.randrange(60, 161, 5)
    PV = _pv(K, rf, T)
    selskap = r.choice(NAVNELISTE)
    opp = form in ("call_ned", "call_brutt", "call_utb")
    S = K + (r.randrange(4, 26) if opp else -r.randrange(9, 26))
    if form == "call_null":
        S = K - r.randrange(5, 15)
    if form in ("put_tak",):
        S = K + r.randrange(-6, 7)
    pvt = _pvtekst(K, rf, T)
    rt = _rentetekst(rf)
    grunn = f"on {selskap} with a strike price of {v(K)} expires in {_år(T)}. The stock trades at {v(S)}"
    s_ = lambda x, d=3: ("+" if x > 0 else "") + (tall(x) if x == int(x) else tall(x, d))
    ett = (_pv(K, rf, 1), "The strike price has been discounted for one year only. The option expires in two years.")
    tab = ""
    if form == "call_ned":
        svar = S - PV
        q = f"<p>A European call {grunn} and pays no dividends. {rt}</p><p>What is the lowest price the call can have without giving an arbitrage?</p>"
        kand = [(S - K, "The strike price has not been discounted. You pay it at expiry, so only PV(K) counts today."), (S - ett[0], ett[1]),
                (0, "A call can never cost less than zero, but here the limit is stricter. The share is worth more than PV(K)."), (S, "This is the highest price a call can have. It can never be worth more than the share.")]
        logikk = f"The call must cost at least S − PV(K) = {tall(S)} − {tall(PV, 3)} = {tall(svar, 3)}."
        sjekk = f"By parity the call costs S − PV(K) plus the put. The put is never worth less than zero, so {tall(svar, 3)} is the floor."
    elif form == "put_ned":
        svar = PV - S
        if svar < 2:
            raise Avvis("grensen er for lav")
        q = f"<p>A European put {grunn} and pays no dividends. {rt}</p><p>What is the lowest price the put can have without giving an arbitrage?</p>"
        kand = [(K - S, "The strike price has not been discounted. This is the floor for an American put, which you can exercise at once."), (ett[0] - S, ett[1]),
                (0, "A put can never cost less than zero, but here the limit is stricter. PV(K) is worth more than the share."), (PV, "This is the highest price a European put can have, not the lowest.")]
        logikk = f"The put must cost at least PV(K) − S = {tall(PV, 3)} − {tall(S)} = {tall(svar, 3)}."
        sjekk = f"By parity the put costs PV(K) − S plus the call. The call is never worth less than zero, so {tall(svar, 3)} is the floor."
    elif form == "call_null":
        svar = 0
        q = f"<p>A European call {grunn} and pays no dividends. {rt}</p><p>What is the lowest price the call can have without giving an arbitrage?</p>"
        kand = [(PV - S, "This is the floor for a put with the same strike price. For the call the difference S − PV(K) is negative here."),
                (K - S, "This is what you would lose by exercising today. You would not exercise a call that is out of the money."),
                (S, "This is the highest price a call can have. It can never be worth more than the share.")]
        logikk = f"S − PV(K) = {tall(S)} − {tall(PV, 3)} = {tall(S - PV, 3)}. That is negative, so the floor is 0."
        sjekk = "The holder of an option can always throw it away. So its price is never negative and the higher of the two limits counts."
        if PV - S < 1:
            raise Avvis("for nær")
    elif form == "put_tak":
        svar = PV
        q = f"<p>A European put {grunn} and pays no dividends. {rt}</p><p>What is the highest price the put can have without giving an arbitrage?</p>"
        kand = [(K, "The strike price has not been discounted. The put pays at most K, but not before expiry."), ett,
                (S, "This is the highest price of a call. A put can never pay more than the strike price."), (abs(PV - S), "This is the distance between the share and PV(K). It gives a floor, not a ceiling.")]
        logikk = f"The most the put can pay is K = {tall(K)}, when the stock is worthless. Today that is worth PV(K) = {tall(PV, 3)}."
        sjekk = f"If the put cost more, you would sell it and put {tall(PV, 3)} in the bank. At expiry you have {tall(K)}, which covers the most you can owe."
    elif form == "call_utb":
        D = r.choice([2, 3, 4, 5, 6])
        PVD = D / (1 + rf) ** 0.5
        svar = S - PVD - PV
        if svar < 2.5:
            raise Avvis("grensen er for lav")
        q = (f"<p>A European call {grunn} and pays a dividend of {v(D)} in six months. {rt}</p><p>What is the lowest price the call can have without giving an arbitrage?</p>")
        kand = [(S - PV, "The dividend is missing. The holder of the call does not get it, so the call is worth less."), (S - D - K, "Nothing has been discounted. Both the dividend and the strike price come later."),
                (S + PVD - PV, "The dividend has the wrong sign. It goes to the owner of the share, not to the holder of the call."), (S - PVD - K, "The strike price has not been discounted. You pay it at expiry.")]
        logikk = f"PV(dividend) = {tall(D)}/{_et(1 + rf)}<sup>0.5</sup> = {tall(PVD, 3)}. The floor is S − PV(dividend) − PV(K) = {tall(S)} − {tall(PVD, 3)} − {tall(PV, 3)} = {tall(svar, 3)}."
        sjekk = f"Parity with dividends is C − P = S − PV(dividend) − PV(K). The put is never worth less than zero, so {tall(svar, 3)} is the floor."
    elif form == "call_brutt":
        c = rund(round((S - PV - r.choice([0.6, 0.8, 1, 1.25, 1.5, 2])) * 20) / 20, 2)
        svar = S - PV - c
        if c < 1.5 or svar < 0.4:
            raise Avvis("for billig")
        q = f"<p>A European call {grunn} and pays no dividends. The call costs {v(c, 2)}. {rt} You can sell short without costs.</p><p>How much can you earn today, without risk, for each call you trade?</p>"
        kand = [(S - PV, "This is the lowest fair price of the call. The profit is the distance from there to what the call costs."),
                (abs(S - K - c), "The strike price has not been discounted. You pay it at expiry, so only PV(K) counts today."), (S - c, "The strike price is missing. You must set aside its present value today."),
                (c, "This is the price of the call. The profit is what is left of the short sale after you have bought the call and set aside PV(K).")]
        logikk = f"The floor is S − PV(K) = {tall(S)} − {tall(PV, 3)} = {tall(S - PV, 3)}. The call costs {tall(c, 2)}, which is {tall(svar, 3)} too little."
        tab = ("<p><b>Step 3: buy the call and build the other side.</b></p>" + _tab(["Action today", "Today", f"{ST} &lt; {tall(K)}", f"{ST} &gt; {tall(K)}"], [
            ["Buy the call", tall(-c, 2), "0", f"{ST} − {tall(K)}"], ["Short the share", s_(S), f"{MINUS}{ST}", f"{MINUS}{ST}"], [f"Lend {tall(PV, 3)}", tall(-PV, 3), s_(K), s_(K)],
            ["<b>Sum</b>", f"<b>+{tall(svar, 3)}</b>", f"<b>{tall(K)} − {ST}</b>", "<b>0</b>"]]))
        sjekk = "The sum at expiry is positive below the strike price and zero above it. It is never negative, so the money today is free."
    elif form == "put_brutt":
        p = rund(round((PV - S - r.choice([0.6, 0.8, 1, 1.25, 1.5, 2])) * 20) / 20, 2)
        svar = PV - S - p
        if p < 1.5 or svar < 0.4:
            raise Avvis("for billig")
        q = f"<p>A European put {grunn} and pays no dividends. The put costs {v(p, 2)}. {rt}</p><p>How much can you earn today, without risk, for each put you trade?</p>"
        kand = [(PV - S, "This is the lowest fair price of the put. The profit is the distance from there to what the put costs."),
                (K - S - p, "The strike price has not been discounted. A European put cannot be exercised today, so only PV(K) counts."), (p, "This is the price of the put. The profit is what is left of the loan after you have bought the put and the share."),
                (PV - p, "The price of the share is missing. You must own it to use the put.")]
        logikk = f"The floor is PV(K) − S = {tall(PV, 3)} − {tall(S)} = {tall(PV - S, 3)}. The put costs {tall(p, 2)}, which is {tall(svar, 3)} too little."
        tab = ("<p><b>Step 3: buy the put and build the other side.</b></p>" + _tab(["Action today", "Today", f"{ST} &lt; {tall(K)}", f"{ST} &gt; {tall(K)}"], [
            ["Buy the put", tall(-p, 2), f"{tall(K)} − {ST}", "0"], ["Buy the share", tall(-S), ST, ST], [f"Borrow {tall(PV, 3)}", "+" + tall(PV, 3), tall(-K), tall(-K)],
            ["<b>Sum</b>", f"<b>+{tall(svar, 3)}</b>", "<b>0</b>", f"<b>{ST} − {tall(K)}</b>"]]))
        sjekk = "The sum at expiry is zero below the strike price and positive above it. It is never negative, so the money today is free."
    else:                                                       # am_put
        p = rund(K - S - r.choice([0.5, 0.75, 1, 1.2, 1.5, 2]), 2)
        svar = K - S - p
        q = (f"<p>An <b>American</b> put {grunn}. The put costs {v(p, 2)}. {rt}</p><p>How much can you earn today, without risk, for each put you trade?</p>")
        kand = [(abs(PV - S - p), "The strike price has been discounted. An American put can be exercised today, so you get the full strike price at once."), (K - S, "This is what you get by exercising. You must also pay for the put."),
                (p, "This is the price of the put. The profit is what exercising gives beyond that price."), (0, "You do not have to wait for the expiry date. Buy the put and the share and exercise at once.")]
        logikk = f"Exercising at once gives K − S = {tall(K)} − {tall(S)} = {tall(K - S)}. The put costs {tall(p, 2)}, which is {_b(svar)} too little."
        tab = ("<p><b>Step 3: do it all today.</b></p>" + _tab(["Action today", "Today"], [["Buy the put", tall(-p, 2)], ["Buy the share", tall(-S)], ["Exercise the put", "+" + tall(K)], ["<b>Sum</b>", f"<b>+{_b(svar)}</b>"]]))
        sjekk = "Nothing is left open. You sold the share through the put the same second, so there is no risk and no cash flow later."
    slakk = 0.011 if form in ("am_put", "call_null") else _slakk(K, rf, T, svar)
    feller = _velg(svar, _bland(r, kand[:1], kand[1:]), rel=0.021, mind=max(0.06, 2.5 * slakk))
    vis = _tre(v)
    full = ("<p><b>Where the bounds come from.</b> Put-call parity says C − P = S − PV(K) for European options without dividends. Neither option can be worth less than zero. Set the other option to zero and "
            "you have the lowest possible price. The highest price follows from the most the option can ever give you.</p>"
            + (f"<p><b>Step 1: the present value of the strike price.</b> PV(K) = {pvt}.</p>" if form != "am_put" else
               "<p><b>Step 1: American, not European.</b> You may exercise today. Then you get the strike price at once and nothing is discounted.</p>")
            + f"<p><b>Step 2: the bound.</b> {logikk}</p>" + tab + f"<p>The answer is <b>{vis(svar)}</b>.</p><p><b>Check.</b> {sjekk}</p>"
              "<p><b>Remember:</b> a call lies between S − PV(K) and S. A European put lies between PV(K) − S and PV(K). No price is below zero.</p>")
    return sporsmal(q, _alt(svar, feller, vis), f"<p><b>{vis(svar)}.</b> {logikk}</p>", full, tall=tallsvar(enhet=v.tegn, abs=slakk))


# ---------------------------------------------------------------------------
# opsjon-rekke · Rekkefølge og konveksitet i innløsningskursen
# ---------------------------------------------------------------------------
HVA_REKKE = ("<p><b>Three rules across strike prices.</b> First, the order: a call gets cheaper and a put gets dearer when the strike price rises. Second, the distance: two European prices never differ by more than the "
             "present value of the distance between the strike prices. Third, the curve: a price in the middle is never above the weighted average of its neighbours. A price that breaks a rule can be "
             "exploited with a spread or a butterfly.</p>")


@familie("opsjon-rekke", tema="opsjon", antall=8, tittel="Prices across strike prices: order and convexity",
         hjelp=hjelp3(
             "Options on the same stock with the same expiry, but with different strike prices, are tied to each other. Compare them pair by pair or three at a time.",
             "Higher strike price: call cheaper, put dearer. Three strike prices: C(middle) ≤ w × C(low) + (1 − w) × C(high), where w × K(low) + (1 − w) × K(high) = K(middle). The same holds for puts. Parity moves "
             "a rule for calls over to puts. Not on the formula sheet.",
             "<p><b>Step 1: sort the prices</b> by strike price.</p>"
             "<p><b>Step 2: check the order.</b> If the wrong one is cheaper, buy it and sell the other. Your option is then at least as good at expiry.</p>"
             "<p><b>Step 3: check the curve.</b> Equal distances: compare twice the middle price with the sum of the outer ones. That is a butterfly.</p>"
             "<p><b>Step 4: use parity</b> when the rule is about calls but the question is about a put.</p>"
             "<p><b>Watch out:</b> the profit is the price difference today. Money you may get at expiry comes on top.</p>"))
@_former("opsjon-rekke", ["call_orden", "mulig", "put_orden", "fly_gev", "put_lavest", "midt_tak", "ulik", "mulig"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    selskap = r.choice(NAVNELISTE)
    rf = r.choice([0.02, 0.03, 0.04, 0.05])
    sig = r.choice([0.2, 0.25, 0.3, 0.35])
    vis = v
    if form in ("mulig", "put_lavest"):
        # som høst 2024: to calls gitt, hvilken putpris i midten er mulig?
        S = r.randrange(50, 131, 5)
        K1 = S + r.choice([-6, -4, -2, 2, 4])
        K3 = K1 + r.choice([4, 5, 6, 8, 10])
        K2 = K1 + r.randrange(2, K3 - K1 - 1) if K3 - K1 > 3 else K1 + 2
        c1, c3 = (rund(_bs("C", S, k, rf, 1, sig) + r.choice([0.01, 0.03, -0.02, 0.04]), 2) for k in (K1, K3))
        p1, p3 = c1 - S + _pv(K1, rf, 1), c3 - S + _pv(K3, rf, 1)          # putene med de samme innløsningskursene
        pv2 = _pv(K2, rf, 1)
        fra_c = (c3 - S + pv2, c1 - S + pv2)                               # grensene fra call-rekkefølgen og paritet
        lav, hoy = max(p1, fra_c[0]), min(p3, fra_c[1])
        w = (K3 - K2) / (K3 - K1)
        tak = w * p1 + (1 - w) * p3                                        # konveksiteten gir det strengeste taket
        if not (p1 > 1.5 and lav + 0.5 < min(hoy, tak) and p3 - tak > 0.05 and fra_c[0] - p1 > 0.35 and fra_c[1] - p3 > 0.35):
            raise Avvis("grensene ligger for tett")
        tid = f"European options on {selskap} expire in one year. The stock pays no dividends and trades at {v(S)}. {_rentetekst(rf)} "
        priser = f"C({K1}) = {v(c1, 2)} and C({K3}) = {v(c3, 2)}, where C(K) is the price of a call with strike price K."
        regn = (f"P({K1}) = {tall(c1, 2)} − {tall(S)} + {tall(_pv(K1, rf, 1), 3)} = {tall(p1, 3)} and P({K3}) = {tall(c3, 2)} − {tall(S)} + {tall(_pv(K3, rf, 1), 3)} = {tall(p3, 3)}")
        steg = (f"<p><b>Step 1: the puts next to it.</b> Parity gives {regn}. A put gets dearer with a higher strike price, so P({K2}) must lie between them.</p>"
                f"<p><b>Step 2: the calls next to it.</b> C({K2}) must lie between {tall(c3, 2)} and {tall(c1, 2)}. Parity turns that into a rule for the put: P({K2}) = C({K2}) − {tall(S)} + {tall(pv2, 3)}, so it "
                f"lies between {tall(fra_c[0], 3)} and {tall(fra_c[1], 3)}.</p>"
                f"<p><b>Step 3: both rules at once.</b> The put must cost more than {tall(lav, 3)} and less than {tall(hoy, 3)}.</p>")
        if form == "put_lavest":
            svar, vis = lav, _tre(v)
            q = f"<p>{tid}{priser}</p><p>What is the lowest price a put with a strike price of {v(K2)} can have, given that calls get cheaper and puts get dearer when the strike price rises?</p>"
            kand = [(p1, f"This is the put with a strike price of {K1}. It is one limit, but the call prices give a stricter one through parity."),
                    (hoy, "This is the highest price the two rules allow."), (c3, f"This is the lowest price of the call with a strike price of {K2}. Use parity to move it over to the put."),
                    (c3 - S + K2, "The strike price has not been discounted in parity. It is paid at expiry.")]
            slakk = _slakk(K2, rf, 1, svar)
            feller = _velg(svar, _bland(r, kand[:1], kand[1:]), rel=0.021, mind=max(0.05, 2.5 * slakk))
            kort = f"P({K2}) is above P({K1}) = {tall(p1, 3)}. It is also above C({K3}) − S + PV({K2}) = {tall(fra_c[0], 3)}, since C({K2}) is dearer than C({K3}). The higher limit counts."
            full = (HVA_REKKE + steg + f"<p>The lowest price is <b>{vis(svar)}</b>.</p><p><b>Check.</b> Put this price into parity and the call with a strike price of {K2} costs {tall(svar + S - pv2, 3)}, the same as the "
                    f"call with a strike price of {K3}. Any lower and the order of the calls is broken.</p><p><b>Remember:</b> a rule for calls is also a rule for puts. Parity is the bridge.</p>")
            return sporsmal(q, _alt(svar, feller, vis), f"<p><b>{vis(svar)}.</b> {kort}</p>", full, tall=tallsvar(enhet=v.tegn, abs=slakk))
        midt = rund((lav + min(hoy, tak)) / 2, 1)
        lave = rund((p1 + fra_c[0]) / 2, 1)                                # over P(K1), men bryter call-rekkefølgen
        hoye = rund((p3 + fra_c[1]) / 2, 1)                                # under call-grensen, men dyrere enn P(K3)
        langt = rund(fra_c[1] + r.choice([0.6, 0.8, 1.0]), 1)
        if not (lav + 0.12 < midt < min(hoy, tak) - 0.12 and p1 + 0.08 < lave < fra_c[0] - 0.12 and p3 + 0.08 < hoye < fra_c[1] - 0.08 and langt > fra_c[1] + 0.3):
            raise Avvis("prisene ligger for nær grensene")
        q = f"<p>{tid}{priser}</p><p>A put with a strike price of {v(K2)} is quoted at four different places. Only one of the prices leaves no arbitrage. Which one?</p>"
        alt = [R(v(midt, 2), midt), F(v(lave, 2), f"This is above P({K1}), but too low for the calls. By parity a call with a strike price of {K2} would cost less than the call with a strike price of {K3}.", lave),
               F(v(hoye, 2), f"This is more than P({K3}). A put with a lower strike price can never be the dearer one.", hoye),
               F(v(langt, 2), f"This breaks both rules. It is more than P({K3}) and by parity the call would cost more than C({K1}).", langt)]
        kort = f"<p><b>{v(midt, 2)}.</b> The order of the puts gives {tall(p1, 3)} to {tall(p3, 3)}. The order of the calls and parity give {tall(fra_c[0], 3)} to {tall(fra_c[1], 3)}. Only {tall(midt, 2)} lies in both.</p>"
        full = (HVA_REKKE + steg + f"<p>Only <b>{v(midt, 2)}</b> does.</p><p><b>Check.</b> The curve rule holds too: the weighted average of P({K1}) and P({K3}) is {tall(tak, 3)} and {tall(midt, 2)} is below it.</p>"
                "<p><b>Remember:</b> a rule for calls is also a rule for puts. Parity is the bridge.</p>")
        return sporsmal(q, alt, kort, full)

    T = 1
    K1 = r.randrange(60, 131, 5)
    g = r.choice([5, 10, 15, 20])
    S = K1 + g + r.randrange(-8, 9)
    if form in ("call_orden", "put_orden"):
        t, navn = ("C", "call") if form == "call_orden" else ("P", "put")
        K2 = K1 + g
        a = _bs(t, S, K1, rf, T, sig)
        gap = rund(r.choice([0.4, 0.5, 0.75, 0.9, 1.0, 1.25, 1.6]), 2)
        # den billige siden er alltid den som skulle vært dyrest
        p1, p2 = (a, rund(a + gap, 2)) if t == "C" else (a, rund(a - gap, 2))
        if min(p1, p2) < 2:
            raise Avvis("for billig")
        svar = gap
        am = r.random() < 0.6
        q = (f"<p>Two {'American' if am else 'European'} {navn}s on {selskap} expire on the same day. The one with a strike price of {v(K1)} costs {v(p1, 2)} and the one with a strike price of {v(K2)} costs {v(p2, 2)}. The "
             f"stock trades at {v(S)}.</p><p>How much can you earn today, without risk, for each pair you trade?</p>")
        kand = [(0, f"There is an arbitrage. A {navn} with a {'higher' if t == 'C' else 'lower'} strike price can never be worth more, but here it costs more."),
                (g, "This is the distance between the strike prices. You may get up to that much at expiry, but it is not certain."),
                (g - gap, "The price difference has been subtracted from the distance between the strike prices. You receive the price difference today and owe nothing at expiry."),
                (g + gap, "This is the most you can end up with. Only the money you get today is certain."), (p1 + p2, "The two prices have been added. You buy one option and sell the other.")]
        billig, dyr = (K1, K2) if t == "C" else (K2, K1)
        ben = [(1, t, billig), (-1, t, dyr)]
        tabell = _sonetabell(ben)
        logikk = f"Buy the {navn} with strike price {tall(billig)} and sell the one with strike price {tall(dyr)}. You receive {tall(max(p1, p2), 2)} − {tall(min(p1, p2), 2)} = {tall(gap, 2)} today."
        steg = (f"<p><b>Step 1: the order.</b> The {navn} with strike price {tall(billig)} should be the dearer one, since it pays {'at a lower stock price' if t == 'C' else 'at a higher stock price'}. Here it is the cheaper one.</p>"
                f"<p><b>Step 2: the trades.</b> {logikk}</p><p><b>Step 3: what you may owe at expiry.</b></p>" + tabell + "<p>The sum is never negative, so the money today is yours.</p>")
        sjekk = ("If the holder of the American option you sold exercises early, you exercise yours too. You still end up with the distance between the strike prices." if am else
                 "At every stock price your option pays at least as much as the one you sold.")
        kort = logikk + " Your option is worth at least as much in every state."
    elif form in ("fly_gev", "midt_tak"):
        t = r.choice(["C", "P"]) if form == "midt_tak" else "C"
        navn = "call" if t == "C" else "put"
        k = [K1, K1 + g, K1 + 2 * g]
        p = [_bs(t, S, x, rf, T, sig) for x in k]
        snitt = (p[0] + p[2]) / 2
        if min(p) < 1 or g < 10:
            raise Avvis("for billig")
        if form == "midt_tak":
            svar = snitt
            q = (f"<p>European {navn}s on {selskap} expire on the same day. The one with a strike price of {v(k[0])} costs {v(p[0], 2)} and the one with a strike price of {v(k[2])} costs {v(p[2], 2)}.</p>"
                 f"<p>What is the most a {navn} with a strike price of {v(k[1])} can cost without giving an arbitrage?</p>")
            kand = [(max(p[0], p[2]), "This only uses the order of the prices. The curve rule is stricter: the middle price is never above the average of its neighbours."),
                    (min(p[0], p[2]), "This is the least it can cost. The question asks for the most."), (p[0] + p[2], "The two prices have been added. A butterfly has two options in the middle, so the sum is shared between them."),
                    (abs(p[0] - p[2]), "This is the difference between the two prices. Use the average.")]
            logikk = f"2 × {'C' if t == 'C' else 'P'}({tall(k[1])}) can be at most {tall(p[0], 2)} + {tall(p[2], 2)} = {tall(p[0] + p[2], 2)}, so one costs at most {_et(svar, 2)}."
            sjekk = "If the middle option cost more, the butterfly would cost less than zero. You would be paid to own something that can never cost you money."
            kort = "A butterfly never pays less than zero, so it can never cost less than zero. " + logikk
            steg = ("<p><b>Step 1: build a butterfly.</b> Buy one of each outer option and sell two in the middle.</p>" + _sonetabell([(1, t, k[0]), (-2, t, k[1]), (1, t, k[2])])
                    + f"<p><b>Step 2: the price.</b> The payoff is never negative, so the butterfly cannot have a negative price. {logikk}</p>")
        else:
            ned = r.choice([0.3, 0.4, 0.5, 0.75, 1, 1.2])
            p[1] = rund(round((snitt + ned / 2) * 20) / 20, 2)
            svar = 2 * p[1] - p[0] - p[2]
            if svar < 0.2 or not p[2] < p[1] < p[0]:
                raise Avvis("rekkefølgen er brutt")
            q = (f"<p>Three European calls on {selskap} expire on the same day. The strike prices are {v(k[0])}, {v(k[1])} and {v(k[2])}. The prices are {v(p[0], 2)}, {v(p[1], 2)} and {v(p[2], 2)}.</p>"
                 "<p>How much can you earn today, without risk, for each butterfly you trade? A butterfly has two calls with the middle strike price.</p>")
            kand = [(0, "The order is right, but the curve is not. Two of the middle call cost more than the two outer calls together."),
                    (g, "This is the highest payoff of the butterfly. You may get it at expiry, but it is not certain."),
                    (abs(p[1] - p[2]), "Only one pair has been compared. You need all three prices to see the mispricing."), (p[0] - p[1] + p[2], "Only one call has been sold at the middle strike price. A butterfly has two."),
                    (svar / 2, "This is how much one middle call is too dear. You sell two of them.")]
            logikk = f"Sell two C({tall(k[1])}), buy one C({tall(k[0])}) and one C({tall(k[2])}). You receive 2 × {tall(p[1], 2)} − {tall(p[0], 2)} − {tall(p[2], 2)} = {tall(svar, 2)} today."
            sjekk = "At expiry the butterfly pays zero or more. So you keep the money from today in every state."
            kort = "The middle price is above the average of its neighbours. " + logikk
            steg = (f"<p><b>Step 1: the curve.</b> The average of the outer prices is ({tall(p[0], 2)} + {tall(p[2], 2)})/2 = {_et(snitt, 2)}. The middle call costs {tall(p[1], 2)}, which is more.</p>"
                    f"<p><b>Step 2: the trades.</b> {logikk}</p><p><b>Step 3: the payoff at expiry.</b></p>" + _sonetabell([(1, "C", k[0]), (-2, "C", k[1]), (1, "C", k[2])]))
    else:                                                       # ulik avstand mellom innløsningskursene
        deler = r.choice([3, 4, 5])
        steg_ = r.choice([5, 10]) if deler < 5 else 5
        j = r.randrange(1, deler)
        if 2 * j == deler:
            raise Avvis("lik avstand")
        k = [K1, K1 + j * steg_, K1 + deler * steg_]
        S = k[1] + r.randrange(-6, 7)
        p0, p2 = _bs("C", S, k[0], rf, T, sig), _bs("C", S, k[2], rf, T, sig)
        w = (k[2] - k[1]) / (k[2] - k[0])
        svar = w * p0 + (1 - w) * p2
        if p2 < 1:
            raise Avvis("for billig")
        vis = _tre(v)
        q = (f"<p>European calls on {selskap} expire on the same day. The one with a strike price of {v(k[0])} costs {v(p0, 2)} and the one with a strike price of {v(k[2])} costs {v(p2, 2)}.</p>"
             f"<p>What is the most a call with a strike price of {v(k[1])} can cost without giving an arbitrage?</p>")
        kand = [((p0 + p2) / 2, f"This is the plain average. It only holds when the middle strike price lies halfway. Here it is closer to {tall(k[0] if w > 0.5 else k[2])}."),
                ((1 - w) * p0 + w * p2, "The weights are swapped. The closest strike price must get the largest weight."), (p0, "This only uses the order of the prices. The curve rule is stricter."), (p2, "This is the least it can cost. The question asks for the most.")]
        hel = abs(rund(w, 3) - w) < 1e-12                        # tredeler vises som brøk, så regnestykket går opp med tallene som står der
        w1, w2 = (tall(w, 3), tall(1 - w, 3)) if hel else (f"{deler - j}/{deler}", f"{j}/{deler}")
        logikk = (f"{tall(k[1])} = w × {tall(k[0])} + (1 − w) × {tall(k[2])} gives w = ({tall(k[2])} − {tall(k[1])})/({tall(k[2])} − {tall(k[0])}) = {w1}. The most is {w1} × {tall(p0, 2)} + {w2} × {tall(p2, 2)} = {tall(svar, 3)}.")
        sjekk = (f"The answer lies between the two prices and closer to the one of the nearest strike price, {tall(k[0] if w > 0.5 else k[2])}.")
        kort = logikk
        for s in range(0, 400):
            if w * max(s - k[0], 0) + (1 - w) * max(s - k[2], 0) - max(s - k[1], 0) < -1e-9:
                raise ValueError("sommerfuglen kan bli negativ")
        steg = (f"<p><b>Step 1: the weights.</b> Buy w calls with strike price {tall(k[0])} and 1 − w calls with strike price {tall(k[2])}. Choose w so that the average strike price is {tall(k[1])}.</p>"
                f"<p><b>Step 2: the limit.</b> {logikk}</p><p>These calls pay at least as much as one call with strike price {tall(k[1])} in every state, so that call cannot cost more.</p>")
    svar = rund(svar, 9)
    feller = _velg(svar, _bland(r, kand[:1], kand[1:]), rel=0.021, mind=0.06)
    full = HVA_REKKE + steg + f"<p>The answer is <b>{vis(svar)}</b>.</p><p><b>Check.</b> {sjekk}</p><p><b>Remember:</b> sort by strike price, check the order, then check the curve.</p>"
    return sporsmal(q, _alt(svar, feller, vis), f"<p><b>{vis(svar)}.</b> {kort}</p>", full, tall=tallsvar(enhet=v.tegn, rel=0.002, abs=0.011))


# ---------------------------------------------------------------------------
# opsjon-tidlig · Hva er tidlig innløsning verdt?
# ---------------------------------------------------------------------------
HVA_TIDLIG = ("<p><b>Alive or dead.</b> An American option can be exercised on any day. Exercising a call gives you S − K at once and then the option is gone. Kept alive, it is worth at least S − PV(K) when the stock "
              "pays no dividends. That is more, since you pay the strike price later and keep the right to say no. For a put it is the other way around: early exercise gives you the strike price sooner.</p>")


@familie("opsjon-tidlig", tema="opsjon", antall=8, tittel="What early exercise is worth",
         hjelp=hjelp3(
             "The holder of an American option can exercise today, sell the option or wait. Compare what each choice is worth today.",
             "Exercise value: S − K for a call, K − S for a put. Without dividends a call is worth at least S − PV(K), which is more than S − K. So an American call costs the same as a European one. An American put can "
             "be worth more than a European one. Not on the formula sheet.",
             "<p><b>Step 1: the exercise value today.</b></p>"
             "<p><b>Step 2: the value of keeping it.</b> Use the market price if you have it. If not, use the floor or parity.</p>"
             "<p><b>Step 3: the difference</b> is what you win or lose by exercising early.</p>"
             "<p><b>Step 4: ask what could turn it around.</b> A dividend can do it for a call. Interest on the strike price can do it for a put.</p>"
             "<p><b>Watch out:</b> if you do not want the call any more, sell it. Do not exercise it.</p>"))
@_former("opsjon-tidlig", ["tap", "minst", "am_pris", "utbytte", "antall", "grense_utb", "put_null", "put_premie"])
def _(r, form):
    v = Val(r.choice(["$", "$", "NOK"]))
    selskap = r.choice(NAVNELISTE)
    rf = r.choice([0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05])
    sig = r.choice([0.2, 0.25, 0.3, 0.35])
    K = r.randrange(60, 161, 5)
    T = 1 if form not in ("minst", "put_null") else r.choice([1, 2])
    S = K + r.randrange(8, 31)
    PV = _pv(K, rf, T)
    vis = v
    rt = _rentetekst(rf)
    n = 1
    if form in ("tap", "antall"):
        C = _bs("C", S, K, rf, T, sig)
        n = 1 if form == "tap" else r.choice([100, 200, 300, 500])
        svar = n * (C - (S - K))
        if C - (S - K) < 1.5:
            raise Avvis("for liten tidsverdi")
        q = (f"<p>You own {'an American call' if n == 1 else tall(n) + ' American calls'} on {selskap} with a strike price of {v(K)}. {'It expires' if n == 1 else 'They expire'} in one year and the stock pays no dividends. The stock trades at {v(S)} and "
             f"the call at {v(C, 2)}. You need cash today.</p><p>How much {'' if n == 1 else 'in total '}do you lose if you exercise instead of selling the call{'' if n == 1 else 's'}?</p>")
        kand = [(n * (S - K), "This is what you get by exercising. Compare it with what you get by selling."), (n * C, "This is what you get by selling. Compare it with what you get by exercising."),
                (n * abs(C - (S - PV)) if abs(C - (S - PV)) > 0.4 else None, "The strike price has been discounted. If you exercise today, you pay all of it today."),
                (C - (S - K) if n > 1 else None, f"This is the loss on one call. You own {tall(n)}."), (0, "The two choices do not give the same amount. The market pays more for the call than its exercise value.")]
        regn = f"Exercising gives {tall(S)} − {tall(K)} = {tall(S - K)}. Selling gives {tall(C, 2)}. The difference is {tall(C - (S - K), 2)}" + (f" per call and {tall(n)} × {tall(C - (S - K), 2)} = {_b(svar)} in total" if n > 1 else "")
        steg = f"<p><b>Step 1: exercise.</b> You pay {tall(K)} for a share worth {tall(S)}. That gives {tall(S - K)}.</p><p><b>Step 2: sell the call.</b> That gives {tall(C, 2)}.</p><p><b>Step 3: compare.</b> {regn}.</p>"
        sjekk = "You did not need the market price to know the sign. A call without dividends is worth at least S − PV(K) and that is more than S − K."
        kort = regn + ". Exercising throws away the time value."
        husk = "never exercise an American call early on a stock without dividends. Sell it instead."
    elif form == "minst":
        svar, vis = K - PV, _tre(v)
        q = (f"<p>An American call on {selskap} with a strike price of {v(K)} expires in {_år(T)}. The stock trades at {v(S)} and pays no dividends. {rt} You do not know the price of the call.</p>"
             "<p>How much do you lose at least if you exercise the call today instead of selling it?</p>")
        kand = [(S - K, "This is what you get by exercising. The question asks how much more the call is worth."), (S - PV, "This is the least the call can be worth. Subtract what you get by exercising."),
                (K - _pv(K, rf, 1) if T == 2 else None, "The strike price has been discounted for one year only. The option expires in two years."), (0, "The call is worth more than S − K. It is worth at least S − PV(K)."),
                (PV, "This is the present value of the strike price. The loss is only the interest on it.")]
        regn = f"The call is worth at least S − PV(K) = {tall(S)} − {tall(PV, 3)} = {tall(S - PV, 3)}. Exercising gives {tall(S)} − {tall(K)} = {tall(S - K)}. The difference is K − PV(K) = {tall(svar, 3)}"
        steg = f"<p><b>Step 1: the present value of the strike price.</b> PV(K) = {_pvtekst(K, rf, T)}.</p><p><b>Step 2: alive against dead.</b> {regn}.</p>"
        sjekk = f"The stock price dropped out. What you lose is the interest on {tall(K)} for {_år(T)}, plus the right to say no if the stock falls."
        kort = regn + ". The market price can only make the loss larger."
        husk = "by waiting you keep the interest on the strike price and the insurance against a fall."
    elif form == "am_pris":
        P = _bs("P", S, K, rf, T, sig)
        svar, vis = S + P - PV, _tre(v)
        if P < 1.5:
            raise Avvis("for billig")
        q = (f"<p>A <b>European</b> put on {selskap} with a strike price of {v(K)} expires in one year and costs {v(P, 2)}. The stock trades at {v(S)} and pays no dividends. {rt}</p>"
             "<p>What is an <b>American</b> call with the same strike price and expiry date worth?</p>")
        kand = [(S - K, "This is what you get by exercising today. The call is worth more alive."), (S + P - K, "The strike price has not been discounted. It is paid at expiry, so only PV(K) counts today."),
                (S - PV, "This is only the lowest possible price. You know the price of the put, so parity gives the exact value."), (S - P - PV, "The put has the wrong sign. By parity C = P + S − PV(K).")]
        regn = f"The American call is worth the same as the European one. Parity gives C = P + S − PV(K) = {tall(P, 2)} + {tall(S)} − {tall(PV, 3)} = {tall(svar, 3)}"
        steg = (f"<p><b>Step 1: is the right to exercise early worth anything?</b> No. The stock pays no dividends, so the call is always worth more alive. The American call costs the same as the European one.</p>"
                f"<p><b>Step 2: parity for the European call.</b> PV(K) = {_pvtekst(K, rf, T)}. {regn}.</p>")
        sjekk = f"Exercising today gives {tall(S - K)}. The call is worth {tall(svar, 3)}, which is more. So nobody exercises."
        kort = regn + "."
        husk = "parity holds for European options. For a call without dividends the American price is the same."
    elif form == "utbytte":
        D = r.choice([4, 5, 6, 7, 8])
        etter = rund(_bs("C", S - D, K, rf, T / 4, 0.2), 2)
        svar = S - K - etter
        if svar < 0.5 or etter <= S - D - K:
            raise Avvis("det lønner seg ikke å innløse")
        q = (f"<p>You own an American call on {selskap} with a strike price of {v(K)}. The stock trades at {v(S)} and pays a dividend of {v(D)} tomorrow. If you do not exercise today, the call will be worth {v(etter, 2)} after "
             "the dividend.</p><p>How much do you gain by exercising today instead of keeping the call?</p>")
        kand = [(S - K, "This is what you get by exercising. You must subtract the value of the call you give up."), (D, "This is the dividend. You get it, but you also give up a call that still has time value."),
                (abs(S - D - K - etter), "The dividend has been subtracted from the exercise value. If you exercise today, you own the share before the dividend is paid."), (etter, "This is what the call is worth if you keep it. Compare it with what you get by exercising."),
                (0, "The choice matters here. The stock drops when the dividend is paid and the call drops with it.")]
        regn = f"Exercising today gives {tall(S)} − {tall(K)} = {tall(S - K)}. Keeping the call leaves you with {tall(etter, 2)}. The gain is {tall(svar, 2)}"
        steg = f"<p><b>Step 1: exercise today.</b> You own the share before the dividend, so you get the full {tall(S)} − {tall(K)} = {tall(S - K)}.</p><p><b>Step 2: wait.</b> The stock falls by about the dividend tomorrow. The call is then worth {tall(etter, 2)}.</p><p><b>Step 3: compare.</b> {regn}.</p>"
        sjekk = f"The dividend is {tall(D)}. You gain a bit less than that, since you give up the time value of the call and pay the strike price early."
        if svar >= D:
            raise Avvis("gevinsten kan ikke være større enn utbyttet")
        kort = regn + ". A dividend goes to the owner of the share, not to the holder of the call."
        husk = "the only time it can pay to exercise a call early is just before a dividend."
    elif form == "grense_utb":
        svar, vis = K - PV, _tre(v)
        q = (f"<p>An American call on {selskap} with a strike price of {v(K)} expires in one year. The stock trades at {v(S)} and pays one dividend, tomorrow. {rt}</p>"
             "<p>How large must the dividend be, at least, before it can pay to exercise the call today?</p>")
        kand = [(0, "Not every dividend is large enough. By exercising early you also lose the interest on the strike price."), (S - K, "This is the exercise value. The dividend must beat what you lose by paying the strike price early."),
                (S - PV, "This is the lowest value of a call without dividends. Compare the choices with and without exercise."), (S * rf, "This is the interest on the stock price. What you pay early is the strike price."),
                (PV, "This is the present value of the strike price. You only lose the interest on it.")]
        regn = f"Exercising gives S − K. If you wait, the call is worth at least S − D − PV(K). Exercise can only win if D is larger than K − PV(K) = {tall(K)} − {tall(PV, 3)} = {tall(svar, 3)}"
        steg = f"<p><b>Step 1: the present value of the strike price.</b> PV(K) = {_pvtekst(K, rf, T)}.</p><p><b>Step 2: exercise or wait.</b> {regn}.</p>"
        sjekk = "The stock price dropped out. You weigh two things: the dividend you win against the interest you lose."
        kort = regn + "."
        husk = "a small dividend is not enough. It must be larger than the interest on the strike price."
    elif form == "put_null":
        svar, vis = K - PV, _tre(v)
        q = (f"<p>{selskap} is bankrupt and its stock is worthless. You own an American put with a strike price of {v(K)} that expires in {_år(T)}. {rt}</p>"
             "<p>How much more, in today's money, do you get by exercising today instead of waiting until the expiry date?</p>")
        kand = [(0, "The payoff is the same, but the date is not. Money today is worth more than the same money later."), (K, "This is what you get by exercising today. Compare it with the value of getting the same amount later."),
                (PV, "This is what the payoff at expiry is worth today. Subtract it from what you get by exercising now."), (K * ((1 + rf) ** T - 1), "This is the interest you will have earned at the expiry date. The question asks for the value today."),
                (K - _pv(K, rf, 1) if T == 2 else None, "The strike price has been discounted for one year only. The option expires in two years.")]
        regn = f"Today you get {tall(K)}. If you wait, you get {tall(K)} in {_år(T)}, which is worth PV(K) = {_pvtekst(K, rf, T)} now. The difference is {tall(svar, 3)}"
        steg = f"<p><b>Step 1: exercise today.</b> The put pays {tall(K)} − 0 = {tall(K)}.</p><p><b>Step 2: wait.</b> The stock cannot fall further, so the payoff can never get larger. {regn}.</p>"
        sjekk = f"Put {tall(PV, 3)} in the bank and you have {tall(K)} at the expiry date. So the difference is the interest, valued today."
        kort = regn + "."
        husk = "it can pay to exercise an American put early, also without dividends. Then parity does not hold for American options."
    else:                                                       # put_premie
        S = K + r.randrange(-12, 6)
        C = _bs("C", S, K, rf, T, sig)
        pe = C - S + PV
        svar = r.choice([0.35, 0.4, 0.5, 0.6, 0.75, 0.9]) + r.choice([0, 0.05])
        pa = rund(round((pe + svar) * 20) / 20, 2)
        svar, vis = pa - pe, _tre(v)
        if pa < max(K - S, 0) + 0.2 or pe < 2 or svar < 0.3:
            raise Avvis("urimelig premie")
        q = (f"<p>An <b>American</b> put on {selskap} with a strike price of {v(K)} expires in one year and costs {v(pa, 2)}. A <b>European</b> call with the same strike price and expiry date costs {v(C, 2)}. The stock trades at {v(S)} and pays no dividends. "
             f"{rt}</p><p>How much are you paying for the right to exercise the put early?</p>")
        kand = [(abs(pa - (C - S + K)), "The strike price has not been discounted when you found the price of the European put."), (pa - max(K - S, 0), "This is the price minus what you get by exercising today. Compare with a European put instead."),
                (abs(pa - C), "You have compared the put with the call. First use parity to find what a European put costs."), (pe, "This is what a European put costs. Subtract it from the price of the American put."),
                (0, "An American put can be worth more than a European one, also without dividends.")]
        regn = f"By parity a European put costs C − S + PV(K) = {tall(C, 2)} − {tall(S)} + {tall(PV, 3)} = {tall(pe, 3)}. The American put costs {tall(pa, 2)}. The difference is {tall(svar, 3)}"
        steg = f"<p><b>Step 1: the European put.</b> PV(K) = {_pvtekst(K, rf, T)}. Parity gives the price.</p><p><b>Step 2: compare.</b> {regn}.</p>"
        sjekk = "The difference is positive. An American option gives every right a European one gives and more, so it can never cost less."
        kort = regn + "."
        husk = "early exercise has value for a put, since you get the strike price sooner. That is why parity is only for European options."
    svar = rund(svar, 9)
    rel, slakk = (0.002, 0.011) if form in ("tap", "antall", "utbytte") else (None, _slakk(K, rf, T, svar))
    feller = _velg(svar, _bland(r, kand[:1], kand[1:]), rel=0.021, mind=max(0.06, 2.5 * slakk))
    full = HVA_TIDLIG + steg + f"<p>The answer is <b>{vis(svar)}</b>.</p><p><b>Check.</b> {sjekk}</p><p><b>Remember:</b> {husk}</p>"
    return sporsmal(q, _alt(svar, feller, vis), f"<p><b>{vis(svar)}.</b> {kort}</p>", full, tall=tallsvar(enhet=v.tegn, rel=rel, abs=slakk))


# ---------------------------------------------------------------------------
# STATISKE · formålet med hver strategi
# ---------------------------------------------------------------------------
H_FORMAL = hjelp3(
    "The question is about why someone would want a certain payoff. Start with the person: what do they own, what do they believe and what do they fear?",
    "A bought put is protection, a sold call is income, a call plus a put is a bet on movement and a spread is a cheaper bet on one direction. What you sell gives money today "
    "and takes away a part of the payoff.",
    "<p><b>Step 1: who is it?</b> Someone who owns the share wants to change its risk. Someone who does not own it wants to make a bet.</p>"
    "<p><b>Step 2: up, down, both or none?</b> Write down for which stock prices the person must be paid.</p>"
    "<p><b>Step 3: how large a move?</b> If only a moderate move is expected, something can be sold to make the bet cheaper.</p>"
    "<p><b>Step 4: say what it costs.</b> Every strategy gives something up. If you find none, you have missed a part.</p>")

statisk("opsjon-formal-s01", tema="opsjon", type="tolkning", hjelp=H_FORMAL,
        q="<p>You own shares in Halden Shipping. The quarterly report comes next week. You fear a sharp fall, but you want to keep the gains if the report is good.</p>"
          "<p>What should you do?</p>",
        alternativer=[
            R("Buy puts on the shares"),
            F("Sell calls on the shares", "The premium is only a small cushion in a sharp fall. You also give away the gains if the report is good."),
            F("Buy calls on the shares", "Calls add to the bet on a rise. They do nothing for the shares you own when the price falls."),
            F("Sell puts on the shares", "Then you lose twice in a fall: on the shares and on the puts you must pay out."),
        ],
        kort="<p><b>Buy puts.</b> A share and a put is a protective put. The put gives you the right to sell at the strike price, however far the stock falls. Above the strike price you still own the "
             "share.</p>",
        full="<p><b>What you need.</b> You want a floor under the value of the shares and no ceiling above it. Only one basic option pays when the stock falls and leaves the upside alone: a put you "
             "buy.</p>"
             "<p><b>Step 1: the bad report.</b> The shares fall below the strike price. The put pays the difference, so the package is worth the strike price.</p>"
             "<p><b>Step 2: the good report.</b> The put expires worthless. You keep the whole gain on the shares.</p>"
             "<p><b>Step 3: the cost.</b> You pay the premium in both cases. It works like the price of an insurance policy.</p>"
             "<p><b>Name and purpose:</b> it is called a protective put. The purpose is to protect yourself against a fall in the price of a share you own.</p>"
             "<p><b>Check.</b> Every other choice either leaves the downside open or sells the upside.</p>"
             "<p><b>Remember:</b> a put is insurance for the owner of the share. The strike price is the insured value.</p>")

statisk("opsjon-formal-s02", tema="opsjon", type="tolkning", hjelp=H_FORMAL,
        q="<p>An investor expects a moderate fall in Brevik Cement. She buys a put with a strike price of $90 and sells a put with a strike price of $70 at the same time.</p>"
          "<p>Why does she sell the second put?</p>",
        alternativer=[
            F("It earns extra money if the stock falls far below 70", "Below 70 the put she sold costs her as much as the other one gains. The payoff is flat there."),
            R("It makes the bet cheaper and she does not expect the stock to end below 70"),
            F("It protects her against a loss if the stock rises above 90", "Above 90 both puts are worthless. The most she can lose there is the net premium."),
            F("It turns the position into a bet on a large move in either direction", "The position never pays when the stock rises. It is still a bet on a fall."),
        ],
        kort="<p><b>It makes the bet cheaper.</b> The premium she receives pays for a part of the put she bought. In return she gives up everything the stock falls below 70, which she does not expect "
             "anyway.</p>",
        full="<p><b>Selling what you do not need.</b> The put with a strike price of 90 pays for a fall of any size. She only expects a moderate fall, so the part below 70 is worth little to her. She "
             "sells that part to someone else.</p>"
             "<p><b>Step 1: the payoff.</b> Zero above 90. Between 70 and 90 it rises one for one as the stock falls. Below 70 it stays at 90 − 70 = 20.</p>"
             "<p><b>Step 2: the cost.</b> The net premium is the price of the first put minus the price of the second. That is less than the put alone.</p>"
             "<p><b>Step 3: what she gives up.</b> If the company goes bankrupt, the put alone would pay 90. The package pays 20.</p>"
             "<p><b>Name and purpose:</b> it is a bear spread. The purpose is to bet on a moderate fall at a lower cost.</p>"
             "<p><b>Check.</b> The most she can lose is the net premium and the most the package can pay is 20.</p>"
             "<p><b>Remember:</b> the option you sell in a spread lowers the cost and caps the gain.</p>")

statisk("opsjon-formal-s03", tema="opsjon", type="tolkning", hjelp=H_FORMAL,
        q="<p>A pension fund owns shares in Solheim Solar and does not expect the price to move much this year. It sells calls with a strike price a bit above the stock price.</p>"
          "<p>What does the fund give up in return for the premium?</p>",
        alternativer=[
            F("Its protection if the stock falls a lot", "The fund never had such protection. If the stock falls, it still owns the shares and keeps the premium."),
            F("The dividends the shares pay until the expiry date", "The fund owns the shares and gets the dividends as before, as long as the calls are not exercised."),
            F("Nothing, since the calls are out of the money today", "They are out of the money today, but the stock can rise. Then the holders exercise and the fund must deliver."),
            R("The gains above the strike price"),
        ],
        kort="<p><b>The gains above the strike price.</b> If the stock ends higher, the holders of the calls exercise and the fund must sell its shares for the strike price. The premium is the payment "
             "for that promise.</p>",
        full="<p><b>Income now, less upside later.</b> The share together with a sold call is a covered call. It is called covered since the fund already owns the shares it may have to deliver.</p>"
             "<p><b>Step 1: the stock ends below the strike price.</b> The calls expire worthless. The fund keeps the shares and the premium.</p>"
             "<p><b>Step 2: the stock ends above it.</b> The holders exercise. The fund gets the strike price for each share and nothing more, but it keeps the premium.</p>"
             "<p><b>Step 3: who should do this?</b> Someone who owns the share and does not believe that it will end far above the strike price.</p>"
             "<p><b>Check.</b> If the stock collapses, the fund loses almost as much as any other owner. The premium is only a small cushion.</p>"
             "<p><b>Remember:</b> a covered call sells the upside. It does not protect the downside.</p>")

statisk("opsjon-formal-s04", tema="opsjon", type="tolkning", hjelp=H_FORMAL,
        q="<p>A straddle has one strike price. A strangle has a put with a lower strike price and a call with a higher one.</p><p>When would you choose the strangle?</p>",
        alternativer=[
            F("When you expect the stock to stay where it is", "A strangle pays nothing between its two strike prices. Its buyer loses the most when the stock stands still."),
            R("When you expect a very large move and want to pay less today"),
            F("When you are quite sure that the stock will rise and not fall", "Then the put is wasted money. A call or a bull spread is a better bet on a rise."),
            F("When you want to be paid also for the small moves in the stock", "It is the other way around. The straddle pays from the first step away from the strike price."),
        ],
        kort="<p><b>When you expect a very large move and want to pay less.</b> Both options start out of the money, so they are cheap. In return the stock must move further before you are paid.</p>",
        full="<p><b>Two versions of the same idea.</b> Both strategies pay when the stock moves far in either direction. The difference is how far it must move and what it costs.</p>"
             "<p><b>Step 1: the straddle.</b> It is a bet on large volatility. It pays from the first step away from the strike price. For that you pay two premiums for options that are close to the money.</p>"
             "<p><b>Step 2: the strangle.</b> It pays nothing between the two strike prices. The options are out of the money today, so the premiums are lower.</p>"
             "<p><b>Step 3: compare.</b> With a huge move both win, but the strangle cost less. With a small move the straddle pays something and the strangle nothing.</p>"
             "<p><b>Check.</b> Draw them on the same chart. The straddle pays more at every stock price except its own strike price, where both pay zero. So it must cost more.</p>"
             "<p><b>Remember:</b> a strangle is the cheap bet on a very large move.</p>")

statisk("opsjon-formal-s05", tema="opsjon", type="tolkning", hjelp=H_FORMAL,
        q="<p>An analyst thinks that Kvitnes Robotics will trade close to $120 when the options expire. She does not want to risk more than a small premium.</p><p>Which strategy fits her view?</p>",
        alternativer=[
            F("A long straddle with a strike price of $120", "A straddle pays when the stock ends far from 120. She would lose the most if she is right."),
            F("A protective put with a strike price of $120", "That is protection for someone who owns the share. It pays more the higher the stock ends."),
            R("A butterfly spread with its middle strike price at $120"),
            F("A bear spread with its higher strike price at $120", "That pays when the stock falls well below 120. At 120 it is worth nothing."),
        ],
        kort="<p><b>A butterfly around 120.</b> Its payoff has a peak at the middle strike price and is zero further out. It costs little and she can never lose more than the net premium.</p>",
        full="<p><b>Betting on calm.</b> Most strategies pay when the stock moves. A butterfly does the opposite: it pays when the stock ends near one chosen price.</p>"
             "<p><b>Step 1: how it is made.</b> Buy a call with a lower strike price, sell two calls with a strike price of 120 and buy a call with a higher strike price. The distances are equal.</p>"
             "<p><b>Step 2: the payoff.</b> Zero up to the lowest strike price, a peak at 120 and zero again above the highest one.</p>"
             "<p><b>Step 3: the risk.</b> The payoff is never negative, so she can only lose the net premium. Selling a straddle is also a bet on calm, but there the loss has no limit.</p>"
             "<p><b>Check.</b> At 120 only the first call is in the money. The payoff is the distance between two strike prices.</p>"
             "<p><b>Remember:</b> a butterfly is a cheap bet that the stock ends close to the middle strike price.</p>")

# ---------------------------------------------------------------------------
# STATISKE · nullsumspillet
# ---------------------------------------------------------------------------
H_NULLSUM = hjelp3(
    "The question is about the two sides of one option contract. Think about where the money comes from.",
    "Payoff of the seller = − payoff of the buyer. Profit of the seller = − profit of the buyer. An option makes no money of its own. It only moves money from one side to the other.",
    "<p><b>Step 1: follow the cash.</b> Who pays whom today and who pays whom at expiry?</p>"
    "<p><b>Step 2: add the two sides</b> at one stock price below the strike price and one above.</p>"
    "<p><b>Step 3: is something left?</b> If nothing comes from outside, the sum must be zero.</p>"
    "<p><b>Watch out:</b> zero-sum in money does not mean that the trade is useless. The two sides may have different risks.</p>")

statisk("opsjon-nullsum-s01", tema="opsjon", type="begrep", hjelp=H_NULLSUM,
        q="<p>You plot the payoff of buying a put, the payoff of selling the same put and the sum of the two. The sum is zero for every stock price.</p><p>Explain intuitively why.</p>",
        alternativer=[
            F("Because the put is fairly priced, so nobody can expect to earn money on it", "The payoffs would sum to zero at any price. The premium is not even a part of the payoff."),
            R("Because every krone the buyer receives comes out of the seller's pocket"),
            F("Because the put is worthless above the strike price for both of them", "That explains only the right side of the chart. The sum is also zero where the put pays."),
            F("Because put-call parity makes the two positions cancel each other out", "Parity links a put to a call, the share and a bond. Here there is only one contract with two sides."),
        ],
        kort="<p><b>What the buyer gets, the seller pays.</b> The contract makes no money of its own. It only moves money between two people, so their payoffs cancel at every stock price. It is a zero-sum "
             "game.</p>",
        full="<p><b>One contract, two sides.</b> An option is an agreement between two people. The company behind the stock is not a part of it and pays nothing.</p>"
             "<p><b>Step 1: the stock ends below the strike price.</b> The buyer uses the put and earns the distance to the strike price. The seller must take the share at the strike price and loses exactly the "
             "same distance.</p>"
             "<p><b>Step 2: the stock ends above it.</b> The put is not used. Both sides get zero.</p>"
             "<p><b>Step 3: add.</b> Plus and minus the same number is zero. This holds for every stock price.</p>"
             "<p><b>What to write on the exam:</b> “The sum is zero everywhere, since an option is a zero-sum game. What one side gains, the other side loses.”</p>"
             "<p><b>Check.</b> Take any point on the first line. The second line is equally far below the axis.</p>"
             "<p><b>Remember:</b> flip the buyer's line around the horizontal axis and you have the seller's line.</p>")

statisk("opsjon-nullsum-s02", tema="opsjon", type="begrep", hjelp=H_NULLSUM,
        q="<p>A friend says: “The seller of a call always gets the premium. So if the call also pays off, both sides have earned money.”</p><p>What is wrong with this?</p>",
        alternativer=[
            F("Nothing, since the premium is paid on a different day than the payoff", "The premium the seller gets is the premium the buyer pays. Different days do not make it new money."),
            F("The seller only gets the premium if the call expires worthless in the end", "The seller gets the premium when the contract is made and keeps it whatever happens."),
            R("The buyer paid that premium, so one side's profit is always the other side's loss"),
            F("The seller of a call can never earn money, since the loss has no limit", "The seller earns the premium when the call expires worthless. That happens often."),
        ],
        kort="<p><b>The premium came from the buyer.</b> It is a plus for the seller and the same minus for the buyer. So the profits also sum to zero, not only the payoffs.</p>",
        full="<p><b>Two cash flows, two zeros.</b> Money changes hands twice. Today the buyer pays the premium. At expiry the seller pays the payoff. Each time one side gets exactly what the other side "
             "gives.</p>"
             "<p><b>Step 1: an example.</b> A call with a strike price of 50 costs 4. The stock ends at 57.</p>"
             "<p><b>Step 2: the buyer.</b> The payoff is 57 − 50 = 7. The profit is 7 − 4 = 3.</p>"
             "<p><b>Step 3: the seller.</b> The payoff is −7. The profit is −7 + 4 = −3.</p>"
             "<p><b>Step 4: add.</b> 3 − 3 = 0. Interest on the premium does not change this, since it is also a plus for one side and a minus for the other.</p>"
             "<p><b>Check.</b> Let the stock end at 45. The buyer loses 4 and the seller earns 4. The sum is again zero.</p>"
             "<p><b>Remember:</b> both sides cannot win on the same contract.</p>")

statisk("opsjon-nullsum-s03", tema="opsjon", type="begrep", hjelp=H_NULLSUM,
        q="<p>An option is a zero-sum game between the buyer and the seller.</p><p>Why would two sensible investors still make the trade?</p>",
        alternativer=[
            F("One of them must be wrong about the price, or else they would not trade", "They can agree fully on the price. An owner of a house and an insurance company also agree on a premium."),
            F("Both can earn money if the stock moves enough before the expiry date", "At expiry the two profits always sum to zero, however much the stock moves."),
            F("The premium makes the trade worth more than zero for the two together", "The premium only moves money from the buyer to the seller."),
            R("One of them gets rid of a risk that the other is paid to carry"),
        ],
        kort="<p><b>The risk moves to someone who will carry it.</b> The owner of a share may gladly pay for a put. The seller gets the premium for taking the risk. Both can be better off, even though the "
             "money sums to zero.</p>",
        full="<p><b>Money and usefulness are two different things.</b> Zero-sum means that the payoffs cancel in every state. It does not mean that both sides like the states equally well.</p>"
             "<p><b>Step 1: the buyer.</b> A person with most of her savings in one stock is hurt a lot by a crash. She pays a premium for a put and sleeps well.</p>"
             "<p><b>Step 2: the seller.</b> A large fund holds thousands of different positions. One more small risk hardly matters, so the premium is a fair payment.</p>"
             "<p><b>Step 3: compare.</b> The buyer has less risk and the seller has more income. Both chose the trade freely.</p>"
             "<p><b>Check.</b> Insurance works in the same way. On average you pay more than you get back and still it makes sense.</p>"
             "<p><b>Remember:</b> options move risk. They do not create or destroy money.</p>")

statisk("opsjon-nullsum-s04", tema="opsjon", type="begrep", hjelp=H_NULLSUM,
        q="<p>One investor buys a straddle and another investor sells the same straddle to her.</p><p>What do you get if you add their profits at expiry, premiums included?</p>",
        alternativer=[
            R("Zero at every stock price"),
            F("The two premiums at every stock price", "The premiums are a plus for the seller and a minus for the buyer. They cancel when you add the two."),
            F("Zero only if the stock ends at the strike price", "There the buyer loses both premiums and the seller earns them. The sum is zero there too, but also everywhere else."),
            F("Zero only at the two break-even prices", "At those prices each of them has zero profit. At other prices one of them wins what the other loses."),
        ],
        kort="<p><b>Zero everywhere.</b> A straddle is two contracts. In each of them the seller pays what the buyer gets. The premiums also go from one to the other.</p>",
        full="<p><b>More contracts change nothing.</b> A straddle is a call and a put. Each one is a zero-sum game. If you add two zeros, you still have zero.</p>"
             "<p><b>Step 1: a large fall.</b> The put pays the buyer. The seller pays the same amount.</p>"
             "<p><b>Step 2: no move.</b> Both options expire worthless. The buyer has lost the two premiums and the seller has earned them.</p>"
             "<p><b>Step 3: a large rise.</b> The call pays the buyer. The seller pays the same amount.</p>"
             "<p><b>Step 4: the shape.</b> The profit line of the buyer is a V. The line of the seller is the same V upside down. Their sum is the horizontal axis.</p>"
             "<p><b>Check.</b> Choose any stock price and add the two numbers. You always get zero.</p>"
             "<p><b>Remember:</b> any package of options has a mirror image, which is what the other side holds.</p>")

# ---------------------------------------------------------------------------
# STATISKE · hvorfor en call ikke innløses tidlig
# ---------------------------------------------------------------------------
H_LEVENDE = hjelp3(
    "The holder of an American option can exercise today, sell it or wait. The question is which choice is worth the most and why.",
    "Without dividends a call is worth at least S − PV(K). Exercising gives S − K. Since PV(K) is smaller than K, the call is worth more alive than dead.",
    "<p><b>Step 1: what does exercising give today?</b> S − K for a call and K − S for a put.</p>"
    "<p><b>Step 2: what do you lose?</b> Think of interest on the strike price and the right to change your mind.</p>"
    "<p><b>Step 3: is something paid before expiry</b> that only the owner of the share gets?</p>"
    "<p><b>Step 4: do you want out?</b> Compare exercising with selling the option.</p>")

statisk("opsjon-levende-s01", tema="opsjon", type="begrep", hjelp=H_LEVENDE,
        q="<p>A stock pays no dividends. Explain why it does not pay to exercise an American call on it before the expiry date.</p>",
        alternativer=[
            F("The stock price rises on average, so the payoff will be larger if you wait", "This does not depend on what you believe about the stock. Also a holder who expects a fall should not exercise."),
            F("An American call can only be exercised on the last day of the contract", "That is a European option. An American call can be exercised on any day until expiry."),
            R("You would pay the strike price too early and give up the right to say no"),
            F("The exercise value S − K is always zero until the expiry date comes", "S − K is positive for every call in the money. It is just less than what the call is worth."),
        ],
        kort="<p><b>You pay too early and give up the insurance.</b> Kept alive, the call is worth at least S − PV(K). Exercising gives only S − K. The difference is the interest on the strike price and the "
             "right to walk away.</p>",
        full="<p><b>Alive is worth more than dead.</b> A call is a right to buy later at a fixed price. Exercising turns the right into a share today. You lose two things and win nothing.</p>"
             "<p><b>Step 1: the interest.</b> If you wait, you pay K at expiry. Today that is only worth PV(K). The money can earn interest until then.</p>"
             "<p><b>Step 2: the insurance.</b> If the stock falls below K before expiry, the holder of the call walks away. The owner of the share carries the loss.</p>"
             "<p><b>Step 3: in numbers.</b> By parity C = S − PV(K) + P. The put is worth zero or more and PV(K) is less than K. So C ≥ S − PV(K) &gt; S − K.</p>"
             "<p><b>Step 4: what follows.</b> The right to exercise early is worthless here. An American call costs the same as a European one.</p>"
             "<p><b>Check.</b> The only thing the owner of the share gets before expiry is a dividend. This stock pays none.</p>"
             "<p><b>Remember:</b> C ≥ S − PV(K) &gt; S − K. Write that line on the exam.</p>")

statisk("opsjon-levende-s02", tema="opsjon", type="tolkning", hjelp=H_LEVENDE,
        q="<p>A friend owns an American call that is deep in the money. The stock pays no dividends. She is sure that the stock will fall next week, so she wants to take her gain today.</p>"
          "<p>What do you tell her to do?</p>",
        alternativer=[
            F("Exercise the call and sell the share at once", "That gives S − K. The call can be sold for more than that."),
            R("Sell the call in the market"),
            F("Exercise the call and keep the share as a reserve", "Then she owns the share, which she expects to fall. She has also paid the strike price too early."),
            F("Wait until expiry, since early exercise never pays", "It is right that she should not exercise. But waiting is no help if she wants her gain today."),
        ],
        kort="<p><b>Sell the call.</b> Another investor pays at least S − PV(K) for it. Exercising only gives S − K. The view on the stock does not matter for this choice.</p>",
        full="<p><b>Two ways out.</b> She can exercise the call or sell it. Both give her money today, but not the same amount.</p>"
             "<p><b>Step 1: exercise.</b> She pays the strike price K and sells the share for S. She is left with S − K.</p>"
             "<p><b>Step 2: sell.</b> The market price can never be below S − PV(K) when there are no dividends. If it were, there would be an arbitrage.</p>"
             "<p><b>Step 3: compare.</b> PV(K) is smaller than K, so selling always gives more.</p>"
             "<p><b>Step 4: her view of the stock.</b> She may be right that it will fall. That is a reason to get out of the call today. It is not a reason to exercise.</p>"
             "<p><b>Check.</b> With S = 80, K = 50 and an interest rate of 4% for one year, exercising gives 30. The call is worth at least 80 − 50/1.04 = 31.923.</p>"
             "<p><b>Remember:</b> if you do not want the call any more, sell it.</p>")

statisk("opsjon-levende-s03", tema="opsjon", type="begrep", hjelp=H_LEVENDE,
        q="<p>An American and a European call have the same strike price and the same expiry date. The stock pays no dividends.</p><p>What can you say about their prices?</p>",
        alternativer=[
            F("The American call costs more, since it gives more rights", "It does give more rights, but the extra right is never used here. So nobody pays for it."),
            F("The European call costs more, since it is easier to value", "An American option can never cost less than a European one. It gives the same rights and more."),
            F("It depends on the volatility and the time left to expiry", "Both prices depend on these things, but they do so in the same way."),
            R("The two calls cost the same"),
        ],
        kort="<p><b>They cost the same.</b> The only extra right in the American call is to exercise early. Without dividends that never pays, so the right is worth nothing.</p>",
        full="<p><b>What is an extra right worth?</b> An American option can do everything a European one can. So it can never cost less. The question is whether the extra right has a value.</p>"
             "<p><b>Step 1: what early exercise gives.</b> S − K.</p>"
             "<p><b>Step 2: what the European call is worth.</b> At least S − PV(K), which is more than S − K.</p>"
             "<p><b>Step 3: compare.</b> Nobody gives up something worth more to get something worth less. The holder of the American call always waits.</p>"
             "<p><b>Step 4: the price.</b> The two calls are used on the same day and pay the same amount. So they cost the same.</p>"
             "<p><b>Check.</b> This is only for calls without dividends. An American put can be worth more than a European one.</p>"
             "<p><b>Remember:</b> if the exam asks for the price of the American call after you have priced the European one, look for dividends. If there are none, the answer is the same number.</p>")

statisk("opsjon-levende-s04", tema="opsjon", type="tolkning", hjelp=H_LEVENDE,
        q="<p>What could make it right to exercise an American call before the expiry date?</p>",
        alternativer=[
            R("A large dividend that is paid tomorrow"),
            F("A sharp rise in the stock price today", "The call gains just as much as the share. Being deep in the money is no reason to exercise."),
            F("A higher volatility than when you bought it", "That makes the right to say no worth more. It is a reason to keep the call."),
            F("A higher interest rate than when you bought it", "Then the money you would pay for the share earns more in the bank. It is a reason to wait."),
        ],
        kort="<p><b>A large dividend just ahead.</b> It goes to the owner of the share, not to the holder of the call. If it is larger than the interest on the strike price, it can pay to exercise the day "
             "before.</p>",
        full="<p><b>What does the owner of the share have that you do not?</b> Until expiry the only difference is the dividend. When it is paid, the stock price falls by about the same amount and the call falls "
             "with it.</p>"
             "<p><b>Step 1: exercise the day before.</b> You pay K, get the share and receive the dividend.</p>"
             "<p><b>Step 2: wait.</b> You keep the call. It is now written on a stock that is worth less.</p>"
             "<p><b>Step 3: when does exercise win?</b> The dividend must be larger than what you give up: the interest on the strike price and the right to say no.</p>"
             "<p><b>Step 4: when?</b> Only right before a dividend. On every other day waiting is better.</p>"
             "<p><b>Check.</b> Take the dividend away and the old argument is back: C ≥ S − PV(K) &gt; S − K.</p>"
             "<p><b>Remember:</b> no dividend, no early exercise of a call.</p>")

statisk("opsjon-levende-s05", tema="opsjon", type="begrep", hjelp=H_LEVENDE,
        q="<p>A stock pays no dividends. An American call on it is never exercised early. An American put may be.</p><p>Why is the put different?</p>",
        alternativer=[
            F("The holder of a put gets the dividends until expiry", "The stock pays none. Dividends go to the owner of the share in any case."),
            F("The payoff of a put has no upper limit, so it is urgent", "It has a limit. A put can never pay more than the strike price, since the stock cannot fall below zero."),
            R("Exercising a put gives you the strike price sooner"),
            F("A put loses its value quickly when the stock price falls", "A put gains when the stock price falls."),
        ],
        kort="<p><b>You receive the strike price instead of paying it.</b> The sooner you get it, the more interest you earn. When the stock is close to zero, there is also little more to win by waiting.</p>",
        full="<p><b>Look at who pays the strike price.</b> The holder of a call pays K, so she wants to wait. The holder of a put receives K, so she wants it early.</p>"
             "<p><b>Step 1: the extreme case.</b> The company is bankrupt and the stock is worth zero. The put pays K today. It can never pay more.</p>"
             "<p><b>Step 2: wait or not?</b> If you wait one year, you get the same K, but it is only worth PV(K) today. So exercise now.</p>"
             "<p><b>Step 3: a normal case.</b> With the stock far below the strike price the interest can be worth more than the chance of a further fall. Then early exercise is right.</p>"
             "<p><b>Step 4: what follows.</b> An American put can cost more than a European one. So parity does not hold for American options.</p>"
             "<p><b>Check.</b> With an interest rate of zero the reason disappears.</p>"
             "<p><b>Remember:</b> calls wait and puts may hurry. The strike price goes in opposite directions.</p>")

# ---------------------------------------------------------------------------
# STATISKE · hva pariteten krever
# ---------------------------------------------------------------------------
H_EUROPEISK = hjelp3(
    "Put-call parity compares two packages that pay the same at expiry. The question is what must be true for that comparison to hold.",
    "S + P = C + PV(K). It needs the same stock, the same strike price, the same expiry date and European options. It needs no model for how the stock moves. With dividends, subtract their present value from S.",
    "<p><b>Step 1: write down the two packages.</b> A share and a put on one side, a call and a bond on the other.</p>"
    "<p><b>Step 2: check that they pay the same</b> in both states at expiry.</p>"
    "<p><b>Step 3: is there a cash flow before expiry</b> that only one package gives, or can someone end one of them early?</p>"
    "<p><b>Step 4: what did you not use?</b> If you never needed an assumption, parity does not depend on it.</p>")

statisk("opsjon-europeisk-s01", tema="opsjon", type="begrep", hjelp=H_EUROPEISK,
        q="<p>Put-call parity holds for European options. Why does it not have to hold for American ones?</p>",
        alternativer=[
            F("American options pay a different amount on the expiry date", "On the expiry date they pay exactly the same as European options. The difference is what can happen before."),
            R("The option you sell can be exercised against you before expiry"),
            F("American options are only traded on stocks that pay dividends", "They are traded on all kinds of stocks. Parity can fail also without dividends."),
            F("The strike price of an American option can change over time", "It is fixed in the contract, as for a European option."),
        ],
        kort="<p><b>The other side can end it early.</b> Parity compares two packages that both live until expiry. If the holder of an option you sold exercises early, your package is broken before the payoffs "
             "can cancel.</p>",
        full="<p><b>What the proof uses.</b> Buy the cheap package, sell the dear one and wait. At expiry the cash flows cancel in every state. That only works if nothing happens on the way.</p>"
             "<p><b>Step 1: European options.</b> Nobody can do anything before expiry. The two packages pay the same on the same day, so they cost the same today.</p>"
             "<p><b>Step 2: American options.</b> Suppose you sold the put. If the stock falls a lot, its holder may exercise at once. You must pay K today, but your bond only gives you K at expiry.</p>"
             "<p><b>Step 3: what follows.</b> A price gap between the two packages is not a sure profit any more. So nothing forces it to close.</p>"
             "<p><b>Step 4: which way?</b> An American put can cost more than parity says, since early exercise can be worth something.</p>"
             "<p><b>Check.</b> Without dividends the American call costs the same as the European one. It is the put that breaks parity.</p>"
             "<p><b>Remember:</b> before you use parity on the exam, check for the word European.</p>")

statisk("opsjon-europeisk-s02", tema="opsjon", type="begrep", hjelp=H_EUROPEISK,
        q="<p>You price a put with put-call parity. Which of these do you <b>not</b> need to know or assume?</p>",
        alternativer=[
            F("The risk-free rate until the options expire", "You need it to find PV(K). Without it you cannot compare money today with the strike price at expiry."),
            F("The price of a call with the same strike price", "Parity ties the put to this call. Without its price there is one equation and two unknowns."),
            F("Whether the stock pays dividends before expiry", "Dividends go to the owner of the share only. Their present value must be subtracted from the stock price."),
            R("How much the stock price is likely to move"),
        ],
        kort="<p><b>The volatility.</b> Parity compares two packages that pay the same at every stock price. How likely each price is, plays no role.</p>",
        full="<p><b>A rule without a model.</b> A binomial tree and the Black-Scholes formula both need to know how much the stock can move. Parity does not.</p>"
             "<p><b>Step 1: list what is in the formula.</b> C − P = S − PV(dividends) − PV(K). You see a call, a put, the share, the dividends, the strike price and the interest rate.</p>"
             "<p><b>Step 2: what is missing?</b> No volatility, no probabilities and no expected return.</p>"
             "<p><b>Step 3: why?</b> The share with the put and the call with the bond pay the same in every single state. Then it does not matter how likely the states are.</p>"
             "<p><b>Step 4: where the volatility hides.</b> It is already in the price of the call. If the volatility rises, the call and the put rise by the same amount.</p>"
             "<p><b>Check.</b> Try the numbers for a calm stock and a wild one. The difference C − P is the same.</p>"
             "<p><b>Remember:</b> parity gives the price of one option from the other. A model gives the price of an option from the stock.</p>")

statisk("opsjon-europeisk-s03", tema="opsjon", type="begrep", hjelp=H_EUROPEISK,
        q="<p>You want to use put-call parity on a call and a put on Fjellheim Rail.</p><p>What must the two options have in common?</p>",
        alternativer=[
            F("Only the strike price", "If they expire on different days, the payoffs come at different times and cannot cancel."),
            F("Only the expiry date", "With different strike prices the kinks are in different places. Then the sum depends on where the stock ends."),
            F("The strike price and the premium", "The premiums are normally different. Parity is there to explain the difference."),
            R("Both the strike price and the expiry date"),
        ],
        kort="<p><b>Same strike price and same expiry date.</b> Then the share and the put pay the higher of the stock price and K, exactly like the call and K in the bank. With anything else the two packages differ in "
             "some state.</p>",
        full="<p><b>When do two packages match?</b> They must pay the same amount on the same day in every state. Test it with the two packages.</p>"
             "<p><b>Step 1: the share and a put.</b> At expiry they pay K when the stock ends below K and the stock price when it ends above.</p>"
             "<p><b>Step 2: a call and K in the bank.</b> With the same strike price they also pay K below and the stock price above. The match is perfect.</p>"
             "<p><b>Step 3: change one strike price.</b> Give the call a higher one. Between the two strike prices it pays nothing while the put is also worthless. The packages no longer pay the same.</p>"
             "<p><b>Step 4: change one expiry date.</b> Then one of the options is still alive when the other is gone. You cannot know what it is worth that day.</p>"
             "<p><b>Check.</b> The options must also be European and be written on the same stock.</p>"
             "<p><b>Remember:</b> same stock, same strike price, same expiry date, European.</p>")

statisk("opsjon-europeisk-s04", tema="opsjon", type="tolkning", hjelp=H_EUROPEISK,
        q="<p>The options on Ravnå Metals are American and the stock pays no dividends. You see that the put costs a bit more than parity says. A colleague calls it a free lunch.</p>"
          "<p>What do you answer?</p>",
        alternativer=[
            F("She is right: sell the put and the share, then buy the call and bonds", "This is the trade for European options. With an American put the buyer can exercise early and ruin the plan."),
            R("The extra price may just be the value of exercising the put early"),
            F("Parity must hold, so one of the prices has to be a typing error", "Parity does not have to hold for American options. Prices like these are normal."),
            F("It is the other way around: buy the put, since it will become dearer", "Nothing says that it will. The higher price is already the market's payment for an extra right."),
        ],
        kort="<p><b>It is probably no free lunch.</b> An American put can be exercised early and that right has a value. So it may cost more than the European put that parity describes.</p>",
        full="<p><b>What parity describes.</b> It gives the price of a European put. An American put gives the same rights and one more: you can get the strike price today.</p>"
             "<p><b>Step 1: is the extra right worth anything?</b> Yes, if the stock can fall so far that the interest on the strike price is worth more than waiting.</p>"
             "<p><b>Step 2: try the arbitrage.</b> Sell the put and the share short, buy the call and buy bonds. If the put is exercised early, you must pay K at once. The bonds are only worth PV(K).</p>"
             "<p><b>Step 3: the conclusion.</b> The plan can lose money in some states. So it is a bet and not an arbitrage.</p>"
             "<p><b>Check.</b> Had the put been European, your colleague would have been right.</p>"
             "<p><b>Remember:</b> an American put can cost more than parity says. An American call without dividends cannot.</p>")
