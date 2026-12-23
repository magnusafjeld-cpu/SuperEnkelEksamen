# -*- coding: utf-8 -*-
"""FIE400 Investments, tema «durasjon»: durasjon, konveksitet og immunisering.

   Våreksamen (2023, 2024 og 2026) har hatt én hel oppgave på 20 til 30 poeng om dette:
   en liten portefølje av nullkupongobligasjoner, verdi og durasjon, eksakt mot tilnærmet
   kursendring, immunisering med et lang/kort-par som koster null, durasjonen ett år senere
   og en ny kupongobligasjon inn. Høsten spør etter måldurasjon med ny verdi og rentesyn.

   Familier
     durasjon-kupong      durasjonen til én kupongobligasjon (kurve, nullkupongpriser, YTM)
     durasjon-modifisert  modifisert durasjon, og tilbake til Macaulay
     durasjon-portefolje  verdi og durasjon av nullkuponger
     durasjon-kort        det samme med korte posisjoner
     durasjon-nybond      ny kupongobligasjon inn i porteføljen
     durasjon-eksakt      kursendring ved full reprising
     durasjon-anslag      kursendring med durasjonsregelen
     durasjon-konveks     durasjon og konveksitet sammen
     durasjon-immun       immunisering i markedsverdi
     durasjon-palydende   immunisering i samlet pålydende
     durasjon-topapir     måldurasjon med to papirer
     durasjon-maal        måldurasjon når verdien også endres
     durasjon-aar         ett år senere, eller etter et skift
     durasjon-vridning    immun portefølje når kurven vrir seg
     durasjon-rentesyn    velg durasjon ut fra et rentesyn
     durasjon-bank        eiendeler mot gjeld

   Konvensjoner (kursets): vektene er nåverdier med hver betalings egen nullkupongrente, og
   porteføljevektene er markedsverdier med minus på korte posisjoner. Durasjonsregelen deler på
   1 + YTM for det den brukes på. Ett år senere er forfalte obligasjoner ute, og kontantene regnes
   ikke med. Fasiten er det uavrundede tallet. Tall som er oppgitt avrundet i oppgaven, brukes slik
   de står der.
"""
from trening_lib import *  # noqa: F401,F403

KJERNE = {"durasjon-portefolje", "durasjon-nybond", "durasjon-eksakt", "durasjon-anslag",
          "durasjon-immun", "durasjon-palydende", "durasjon-aar"}
TOPP = {"durasjon-immun", "durasjon-palydende", "durasjon-aar"}
NAVN = {"durasjon-bommer": "Why the duration estimate misses",
        "durasjon-varer": "Why immunisation wears off",
        "durasjon-parallell": "When the curve does not shift in parallel",
        "durasjon-rang": "Ranking durations without calculating"}

FOND = ["Lyngheim Fund", "Skarvøy Pension", "Tindvik Insurance", "Fagerdal Life", "Ulvesund Fund",
        "Storvik Pension", "Bergvåg Insurance", "Kvitsand Fund"]
BANK = ["Haugvik Bank", "Solberget Savings Bank", "Tverrfjord Bank", "Eidsøy Savings Bank",
        "Mjelde Bank", "Rognli Bank"]


# ---------------------------------------------------------------- regning
def _kurve(r, T, lav=20, hoy=40):
    """Nullkupongrenter for 1 til T år i hele tideler av en prosent. Stigende ni av ti ganger, som på eksamen."""
    opp = r.random() < 0.9
    k = r.randrange(lav, hoy + 1, 5) if opp else r.randrange(45, 56, 5)
    ut = {}
    for t in range(1, T + 1):
        ut[t] = k / 1000
        k += (r.choice([2, 3, 4, 5]) if t < 5 else r.choice([0, 1, 2])) if opp else -(r.choice([1, 2, 3]) if t < 5 else r.choice([0, 1]))
    return ut


def _pv(F, y, t):
    return F / (1 + y) ** t


def _snitt(rader):
    """[(markedsverdi, durasjon)] → (verdi, durasjon)."""
    V = sum(m for m, _ in rader)
    return V, sum(m * d for m, d in rader) / V


def _ytm(cf, pris):
    """Den ene renten som gir prisen. cf: {år: beløp}."""
    a, b = -0.5, 1.0
    f = lambda i: sum(c / (1 + i) ** t for t, c in cf.items()) - pris
    fa = f(a)
    if fa * f(b) > 0:
        raise Avvis("ingen YTM i intervallet")
    for _ in range(200):
        m = (a + b) / 2
        if f(m) * fa > 0:
            a = m
        else:
            b = m
    return (a + b) / 2


# ---------------------------------------------------------------- tekst
def _aar(x, d=3):
    return tall(x, d) + NBSP + "years"


def _nok(x, d=3):
    """Minustegnet står rett foran tallet: «NOK −2.812»."""
    return "NOK" + NBSP + tall(x, d)


def _mnok(x, d=3):
    return "NOK" + NBSP + tall(x, d) + NBSP + "million"


def _pp(dy):
    """0.005 → «0.5 percentage points», 0.01 → «1 percentage point»."""
    p = abs(dy) * 100
    d = 0 if abs(p - round(p)) < 1e-9 else 1 if abs(p * 10 - round(p * 10)) < 1e-9 else 2
    return tall(p, d) + (" percentage point" if abs(p - 1) < 1e-9 else " percentage points")


def _en(n):
    """«A 5-year», «An 8-year»."""
    return ("An " if str(n)[0] == "8" or n in (11, 18) else "A ") + f"{n}-year"


def _og(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _tab(T, *rader):
    """Løpetidene bortover, én rad per opplysning: («Zero-coupon yield», {1: «2.0%», …})."""
    ut = "<table class=\"data\"><tr><th>Maturity (years)</th>" + "".join(f"<th>{t}</th>" for t in T) + "</tr>"
    for navn, v in rader:
        ut += f"<tr><td>{navn}</td>" + "".join(f"<td>{v[t]}</td>" for t in T) + "</tr>"
    return ut + "</table>"


def _renter(T, y):
    return ("Zero-coupon yield", {t: pst(y[t], 1) for t in T})


def _summerer(deler, total, d=3):
    """Avvis når de avrundede leddene ikke summerer til den avrundede totalen."""
    if abs(sum(rund(x, d) for x in deler) - rund(total, d)) > 0.4 * 10 ** -d:
        raise Avvis("avrundede tall summerer ikke")


def _vekttabell(rader, verdi="Market value"):
    """Regnetabellen i gjennomgangen: (navn, markedsverdi, durasjon). Duration med 3 desimaler når den ikke er hel."""
    V, S = sum(m for _, m, _ in rader), sum(m * d for _, m, d in rader)
    _summerer([m for _, m, _ in rader], V)
    _summerer([m * d for _, m, d in rader], S)
    ut = f"<table class=\"data\"><tr><th>Bond</th><th>{verdi}</th><th>Duration</th><th>Value × duration</th></tr>"
    for navn, m, d in rader:
        ut += (f"<tr><td>{navn}</td><td class=\"n\">{tall(m, 3)}</td><td class=\"n\">{tall(d, 0 if abs(d - round(d)) < 1e-9 else 3)}</td>"
               f"<td class=\"n\">{tall(m * d, 3)}</td></tr>")
    return ut + f"<tr><td><b>Sum</b></td><td class=\"n\"><b>{tall(V, 3)}</b></td><td></td><td class=\"n\"><b>{tall(S, 3)}</b></td></tr></table>"


def _alt(r, svar, fmt, feller, fast=0, forst=0, rel=0.02, avst=0.0):
    """Fasiten og tre feller. feller: [(felletekst, verdi)]. De `fast` første er alltid med, de `forst`
       neste er med når de skiller seg nok ut, og resten trekkes. Alle ligger minst rel (og avst) fra
       fasiten og fra hverandre."""
    ok = lambda v, valgt: v is not None and all(
        not nær(v, x, rel) and abs(v - x) > avst for x in [svar] + [w for _, w in valgt])
    valgt = []
    for tekst, v in feller[:fast]:
        if not ok(v, valgt):
            raise Avvis("den viktigste fella ligger for nær")
        valgt.append((tekst, v))
    rest = list(feller[fast + forst:])
    r.shuffle(rest)
    for tekst, v in list(feller[fast:fast + forst]) + rest:
        if len(valgt) == 3:
            break
        if ok(v, valgt):
            valgt.append((tekst, v))
    if len(valgt) < 3:
        raise Avvis("for få feller som skiller seg fra svaret")
    return [R(fmt(svar), svar)] + [F(fmt(v), tekst, v) for tekst, v in valgt]


AAR_TOL = dict(enhet="years", rel=0.002, abs=0.0006)


def _fam(id, former, tittel, hjelp, type="regne"):
    """Som @familie, men hver variant har sin egen form: funksjonen får (r, form), og former[n] er
       formen til variant n + 1. En avvist trekning prøver samme form på nytt, så formene fordeler
       seg slik listen sier. antall er lengden på listen."""
    def dek(fn):
        nr = [0]

        def variant(r):
            for _ in range(300):
                try:
                    sp = fn(r, former[nr[0] % len(former)])
                except Avvis:
                    continue
                nr[0] += 1
                return sp
            raise Avvis("fant ingen gode tall for formen")
        familie(id, tema="durasjon", antall=len(former), tittel=tittel, type=type, hjelp=hjelp)(variant)
        return fn
    return dek


# ---------------------------------------------------------------------------
# durasjon-kupong · durasjonen til én kupongobligasjon
# ---------------------------------------------------------------------------
@_fam("durasjon-kupong", [("kurve", 3), ("kurve", 2), ("ytm", 3), ("priser", 3), ("kurve", 4), ("ytm", 2),
                          ("priser", 2), ("ytm", 4), ("kurve", 2)],
      tittel="Duration of a coupon bond",
      hjelp=hjelp3(
             "This is about the duration of one coupon bond: the average time you wait for its payments, in years.",
             "D = Σ t × w<sub>t</sub>, where w<sub>t</sub> is the present value of the payment in year t divided by the "
             "price P<sub>0</sub>. The price is the sum of the present values. With a yield curve, each payment is "
             "discounted with the yield for its own year.",
             "<p><b>Step 1: list the payments.</b> The coupon comes every year. The last payment is the coupon plus the "
             "face value.</p>"
             "<p><b>Step 2: find the present values.</b> Use the yield for each year, or the price of the zero-coupon bond "
             "that pays that year. Their sum is the price.</p>"
             "<p><b>Step 3: multiply each present value by its year</b> and add up.</p>"
             "<p><b>Step 4: divide</b> the second sum by the first.</p>"
             "<p><b>Watch out:</b> divide by the price, not by the face value. The answer must be below the maturity.</p>",
         ))
def _(r, form):
    form, n = form
    FV = r.choice([100, 1000])
    c = r.choice([4, 5, 6, 7, 8, 9, 10])
    C = FV * c / 100
    T = range(1, n + 1)
    i = None
    if form == "ytm":
        i = r.choice([30, 35, 40, 45, 50, 55, 60]) / 1000
        DF = {t: (1 + i) ** -t for t in T}
        gitt = f"<p>Its yield to maturity (YTM) is {pst(i, 1)}.</p>"
    else:
        y = _kurve(r, n)
        if form == "kurve":
            DF = {t: (1 + y[t]) ** -t for t in T}
            gitt = "<p>The table shows today's zero-coupon yields.</p>" + _tab(T, _renter(T, y))
        else:
            DF = {t: rund(100 * (1 + y[t]) ** -t, 3) / 100 for t in T}
            gitt = ("<p>The table shows today's prices of zero-coupon bonds with a face value of NOK 100.</p>"
                    + _tab(T, ("Price (NOK)", {t: tall(100 * DF[t], 3) for t in T})))
    PV = {t: (C + (FV if t == n else 0)) * DF[t] for t in T}
    P, S = sum(PV.values()), sum(t * PV[t] for t in T)
    D = S / P
    _summerer(PV.values(), P)
    _summerer([t * PV[t] for t in T], S)
    feller = [
        ("You used the maturity. That is the duration of a zero-coupon bond, where all the money comes at the end. This bond "
         "also pays coupons on the way.", float(n)),
        ("The last payment in your weights is the face value alone. The final coupon comes on the same day, so the weights "
         "add up to less than 1.", (S - n * C * DF[n]) / P),
        ("You divided by the face value. The weights are shares of the price, so divide by the sum of the present values.",
         S / FV),
        ("You took the plain average of the payment dates. The last payment is far bigger than the coupons, so it must "
         "weigh far more.", (n + 1) / 2),
        ("You weighted by the payments themselves. The weights must be present values, because a late payment is worth less "
         "today.", sum(t * (C + (FV if t == n else 0)) for t in T) / (n * C + FV)),
    ]
    if form == "ytm":
        feller.append(("You divided by 1 + y. That gives the modified duration, which measures price sensitivity. Here the "
                       "question is about the average waiting time.", D / (1 + i)))
    q = (f"<p>{_en(n)} bond has a face value of {_nok(FV, 0)} and pays an annual coupon of {c}%.</p>{gitt}"
         f"<p>What is the duration of the bond?</p>")
    ledd = " + ".join(f"{t} × {tall(PV[t], 3)}" if t > 1 else tall(PV[t], 3) for t in T)
    kort = (f"<p><b>{_aar(D)}.</b> The present values are {_og(tall(PV[t], 3) for t in T)}, in total {tall(P, 3)}. "
            f"D = ({ledd})/{tall(P, 3)} = {tall(D, 3)}.</p>")
    rente = {"ytm": f"Every payment is discounted with the yield to maturity: divide by (1 + y)<sup>t</sup>. The last one is "
                    f"{tall(C + FV, 0 if heltall(C) else 2)}/{tall(1 + (i or 0), 3)}<sup>{n}</sup> = {tall(PV[n], 3)}.",
             "kurve": "Each payment is discounted with the zero-coupon yield for its own year. The formula sheet writes one y "
                      "for all years. When you have the whole curve, use the curve, as the exam solutions do.",
             "priser": f"A zero-coupon price per NOK 100 is a ready-made discount factor. The last payment is worth "
                       f"{tall(C + FV, 0)} × {tall(100 * DF[n], 3)}/100 = {tall(PV[n], 3)}. You do not need the yields."}[form]
    rad = "".join(f"<tr><td>{t}</td><td class=\"n\">{tall(C + (FV if t == n else 0), 0)}</td><td class=\"n\">{tall(PV[t], 3)}</td>"
                  f"<td class=\"n\">{tall(t * PV[t], 3)}</td></tr>" for t in T)
    full = (f"<p>Duration is the average time you wait for the money. Each year counts with its share of the price. The big "
            f"payment at maturity pulls the average up towards {n} years. The coupons pull it down.</p>"
            f"<p><b>Step 1: list the payments.</b> The coupon is {_nok(C, 0)} a year. The last payment is the coupon plus the face "
            f"value, {_nok(C + FV, 0)}.</p>"
            f"<p><b>Step 2: discount them.</b> {rente}</p>"
            f"<p><b>Step 3: multiply by the year and add up.</b></p>"
            f"<table class=\"data\"><tr><th>Year t</th><th>Payment</th><th>Present value</th><th>t × present value</th></tr>{rad}"
            f"<tr><td><b>Sum</b></td><td></td><td class=\"n\"><b>{tall(P, 3)}</b></td><td class=\"n\"><b>{tall(S, 3)}</b></td></tr></table>"
            f"<p><b>Step 4: divide.</b> D = {tall(S, 3)}/{tall(P, 3)} = {_aar(D)}. The first sum is the price of the bond.</p>"
            f"<p><b>First check:</b> the answer must be below {n} years, because some of the money comes earlier. It must also be "
            f"close to {n}, because the face value dominates.</p>"
            f"<p><b>Remember:</b> duration is the sum of t × present value, divided by the price.</p>")
    # Ved to år ligger svaret fra udiskonterte vekter bare rundt 0.002 år unna. Da er toleransen siste desimal.
    tol = tallsvar(enhet="years", abs=0.001) if n == 2 else tallsvar(**AAR_TOL)
    return sporsmal(q, _alt(r, D, _aar, feller), kort, full, tall=tol)


# ---------------------------------------------------------------------------
# durasjon-modifisert · modifisert durasjon, og tilbake til Macaulay
# ---------------------------------------------------------------------------
HJELP_MOD = hjelp3(
    "This is about modified duration: how many percent the price moves when the yield moves by one percentage point.",
    "D<sup>*</sup> = D/(1 + y), where D is the (Macaulay) duration in years and y is the bond's yield to maturity. "
    "D = Σ t × w<sub>t</sub> with w<sub>t</sub> = the present value of the payment in year t divided by the price.",
    "<p><b>Step 1: find the present values</b> of the coupons and the last payment with the yield to maturity. Their sum is "
    "the price.</p>"
    "<p><b>Step 2: find the duration.</b> Multiply each present value by its year, add up and divide by the price.</p>"
    "<p><b>Step 3: divide by 1 + y.</b></p>"
    "<p><b>Watch out:</b> 1 + y uses the yield to maturity, not the coupon rate.</p>")
HJELP_MODB = hjelp3(
    "This is about the link between a price change, modified duration and duration. You work backwards from the price change.",
    "Duration rule: the percentage price change ≈ −D<sup>*</sup> × Δy, with Δy in percentage points. Modified duration: "
    "D<sup>*</sup> = D/(1 + y), so D = D<sup>*</sup> × (1 + y).",
    "<p><b>Step 1: find the modified duration.</b> Divide the percentage price fall by the change in the yield, both in "
    "percentage points.</p>"
    "<p><b>Step 2: go back to the duration.</b> Multiply by 1 + y.</p>"
    "<p><b>Watch out:</b> check which way the factor 1 + y goes. The duration in years is always a little larger than the "
    "modified duration.</p>")


@_fam("durasjon-modifisert", [(3, False), (2, True), "tilbake", (4, True), (2, False), "tilbake", (3, True), "tilbake"],
      tittel="Modified duration", hjelp=HJELP_MOD)
def _(r, form):
    if form != "tilbake":
        n, prisen = form
        FV = r.choice([100, 1000])
        c = r.choice([2, 3, 4, 5, 6, 8, 9])
        i = r.choice([30, 35, 40, 45, 50, 55, 60, 65, 70]) / 1000
        # Til pari gir to gale metoder rett svar (deling på pålydende og på 1 + kupongrenten).
        if abs(i - c / 100) < 0.005:
            raise Avvis("for nær pari")
        C = FV * c / 100
        T = range(1, n + 1)
        PV = {t: (C + (FV if t == n else 0)) / (1 + i) ** t for t in T}
        P, S = sum(PV.values()), sum(t * PV[t] for t in T)
        D = S / P
        M = D / (1 + i)
        _summerer(PV.values(), P)
        _summerer([t * PV[t] for t in T], S)
        feller = [
            ("You stopped at the duration in years. The question asks for the modified duration, which has one more step.", D),
            ("You multiplied by 1 + y. Modified duration is the smaller of the two numbers.", D * (1 + i)),
            ("You used the maturity instead of the duration. The coupons arrive before maturity, so the average waiting time is "
             "shorter.", n / (1 + i)),
            ("You divided by the face value when you found the weights. The weights are shares of the price.", S / FV / (1 + i)),
            ("You divided by 1 plus the coupon rate. The rule uses the yield to maturity.", D / (1 + c / 100)),
            ("You divided by 1 + y twice.", D / (1 + i) ** 2),
        ]
        q = (f"<p>{_en(n)} bond has a face value of {_nok(FV, 0)} and pays an annual coupon of {c}%. Its yield to maturity (YTM) "
             f"is {pst(i, 1)}" + (f" and its price is {_nok(P)}" if prisen else "") + ".</p><p>What is the modified duration of the bond?</p>")
        ledd = " + ".join(f"{t} × {tall(PV[t], 3)}" if t > 1 else tall(PV[t], 3) for t in T)
        kort = (f"<p><b>{tall(M, 3)}.</b> D = ({ledd})/{tall(P, 3)} = {_aar(D)}. "
                f"D<sup>*</sup> = {tall(D, 3)}/{tall(1 + i, 3)} = {tall(M, 3)}.</p>")
        full = (f"<p>Duration in years tells you how long you wait for the money. Modified duration turns it into price risk: the "
                f"percentage price fall when the yield rises by one percentage point. The only difference is the factor 1 + y.</p>"
                f"<p><b>Step 1: present values at the YTM.</b> The payments are worth {_og(tall(PV[t], 3) for t in T)}. The sum is "
                f"the price, {_nok(P)}.</p>"
                f"<p><b>Step 2: duration.</b> D = ({ledd})/{tall(P, 3)} = {tall(S, 3)}/{tall(P, 3)} = {_aar(D)}.</p>"
                f"<p><b>Step 3: divide by 1 + y.</b> D<sup>*</sup> = D/(1 + y) = {tall(D, 3)}/{tall(1 + i, 3)} = {tall(M, 3)}.</p>"
                f"<p><b>What it means:</b> if the yield rises by 0.1 percentage points, the price falls by about "
                f"{tall(M, 3)} × 0.1% = {tall(M * 0.1, 3)}%.</p>"
                f"<p><b>First check:</b> repricing the bond at a yield 0.1 percentage points higher gives {_nok(sum((C + (FV if t == n else 0)) / (1 + i + 0.001) ** t for t in T))}, "
                f"a change of {tall((sum((C + (FV if t == n else 0)) / (1 + i + 0.001) ** t for t in T) / P - 1) * 100, 3)}%. That is almost the same.</p>"
                f"<p><b>Remember:</b> duration is in years. Divide by 1 + y before you use it on a price.</p>")
        return sporsmal(q, _alt(r, M, lambda x: tall(x, 3), feller, fast=1), kort, full,
                        tall=tallsvar(abs=0.001) if n == 2 else tallsvar(rel=0.002, abs=0.0006))
    # Baklengs: fra prisfallet til durasjonen
    dy = r.choice([0.2, 0.25, 0.4, 0.5])
    M = r.randrange(24, 96) / 10 + r.choice([0, 0.05])
    i = r.choice([30, 35, 40, 45, 50, 55, 60]) / 1000
    pst_ = rund(M * dy, 3)
    M = pst_ / dy
    D = M * (1 + i)
    opp = r.random() < 0.5
    feller = [
        ("You stopped at the modified duration. The question asks for the duration in years.", M),
        ("You divided by 1 + y. That is the step from the duration in years to the modified duration. Here you go the other way.",
         M / (1 + i)),
        ("You multiplied the price change by 1 + y, but forgot to divide by the change in the yield first.", pst_ * (1 + i)),
        ("You multiplied by the change in the yield instead of dividing by it.", pst_ * dy * (1 + i)),
    ]
    q = (f"<p>A coupon bond has a yield to maturity (YTM) of {pst(i, 1)}. According to the duration rule its price "
         f"{'falls' if opp else 'rises'} by {tall(pst_, 3)}% when the yield {'rises' if opp else 'falls'} by {_pp(dy / 100)}.</p>"
         f"<p>What is the (Macaulay) duration of the bond, in years?</p>")
    kort = (f"<p><b>{_aar(D)}.</b> The modified duration is {tall(pst_, 3)}/{tall(dy, 2 if dy == 0.25 else 1)} = {tall(M, 3)}. "
            f"The duration is {tall(M, 3)} × {tall(1 + i, 3)} = {tall(D, 3)}.</p>")
    full = (f"<p>The duration rule says: percentage price change ≈ −D<sup>*</sup> × Δy. Modified duration D<sup>*</sup> is what you can "
            f"read straight from a price change. The duration in years is 1 + y times as large.</p>"
            f"<p><b>Step 1: modified duration.</b> A change of {tall(pst_, 3)}% for {_pp(dy / 100)} means "
            f"D<sup>*</sup> = {tall(pst_, 3)}/{tall(dy, 2 if dy == 0.25 else 1)} = {tall(M, 3)}.</p>"
            f"<p><b>Step 2: back to years.</b> D<sup>*</sup> = D/(1 + y), so D = D<sup>*</sup> × (1 + y) = {tall(M, 3)} × "
            f"{tall(1 + i, 3)} = {_aar(D)}.</p>"
            f"<p><b>First check:</b> put it back into the rule: {tall(D, 3)}/{tall(1 + i, 3)} × {tall(dy, 2 if dy == 0.25 else 1)}% = "
            f"{tall(pst_, 3)}%. This check is an identity, so it catches arithmetic slips only.</p>"
            f"<p><b>Remember:</b> prices move with D/(1 + y). The duration in years is always the larger number.</p>")
    return sporsmal(q, _alt(r, D, _aar, feller, fast=2), kort, full, hjelp=HJELP_MODB, tall=tallsvar(**AAR_TOL))


# ---------------------------------------------------------------------------
# durasjon-portefolje · verdi og durasjon av nullkuponger
# ---------------------------------------------------------------------------
HJELP_VERDI = hjelp3(
    "This is about the value today of a portfolio of zero-coupon bonds. Each bond pays its face value once, at maturity.",
    "Price of a zero-coupon bond: P = FV/(1 + y<sub>t</sub>)<sup>t</sup>, where y<sub>t</sub> is the yield for maturity t. "
    "The value of the portfolio is the sum of the values of the bonds. Not on the formula sheet.",
    "<p><b>Step 1: price each bond.</b> Divide its face value by 1 plus its own yield, raised to the number of years.</p>"
    "<p><b>Step 2: multiply by what you hold.</b> Use the number of bonds or the total face value of each maturity.</p>"
    "<p><b>Step 3: add up.</b></p>"
    "<p><b>Watch out:</b> each maturity has its own yield and its own power.</p>")


@_fam("durasjon-portefolje",
      [("D", "renter", (1, 2, 3, 4), "en"), ("D", "priser", (1, 2, 3), "antall"), ("V", "renter", (1, 2, 3), "en"),
       ("D", "renter", (1, 3, 5), "en"), ("D", "renter", (1, 2, 3), "mill"), ("V", "renter", (2, 5, 10), "mill"),
       ("D", "priser", (2, 4, 7), "en"), ("D", "renter", (1, 2, 3, 4, 5), "en"), ("V", "renter", (1, 2, 4), "antall"),
       ("D", "renter", (2, 5, 10), "mill")],
      tittel="Value and duration of a zero-coupon portfolio",
      hjelp=hjelp3(
          "This is about the duration of a portfolio of zero-coupon bonds. You need the market value and the maturity of each bond.",
          "A zero-coupon bond costs FV/(1 + y<sub>t</sub>)<sup>t</sup> and has a duration equal to its maturity. Portfolio "
          "duration = Σ (market value of bond i/V) × D<sub>i</sub>, where V is the total market value. The portfolio line is not "
          "on the formula sheet.",
          "<p><b>Step 1: find the market value of each bond.</b> If the prices are given, you are already there and need no "
          "yields.</p>"
          "<p><b>Step 2: add them up.</b> That is V.</p>"
          "<p><b>Step 3: multiply each market value by the maturity</b> and add up.</p>"
          "<p><b>Step 4: divide</b> the second sum by V.</p>"
          "<p><b>Watch out:</b> the weights are market values, not face values and not the number of bonds.</p>",
      ))
def _(r, form):
    spor, gitt, T, hold = form
    y = _kurve(r, max(T))
    N = max(T)
    per = {t: 100 / (1 + y[t]) ** t for t in T}
    if gitt == "priser":
        per = {t: rund(per[t], 3) for t in T}
    if hold == "en":
        F = {t: 100 for t in T}
        beholdning = "one zero-coupon bond of each maturity, each with a face value of NOK 100"
        navn = r.choice(["You hold", "You buy"])
    elif hold == "antall":
        F = dict(zip(T, (100 * k for k in r.sample([1, 2, 3, 4, 5, 6], len(T)))))
        beholdning = "zero-coupon bonds with a face value of NOK 100 each"
        navn = "You hold"
    else:
        F = dict(zip(T, r.sample([20, 30, 40, 50, 60, 80, 100, 120], len(T))))
        beholdning = "zero-coupon bonds with the face values in the table, in NOK million"
        navn = r.choice(FOND) + " holds"
    MV = {t: F[t] * per[t] / 100 for t in T}
    V, S = sum(MV.values()), sum(t * MV[t] for t in T)
    D = S / V
    FT = sum(F.values())
    belop = _mnok if hold == "mill" else _nok
    rader = [_renter(T, y)] if gitt == "renter" else [("Price per NOK 100 of face value", {t: tall(per[t], 3) for t in T})]
    if hold == "mill":
        rader.append(("Face value (NOK million)", {t: tall(F[t], 0) for t in T}))
    elif hold == "antall":
        rader.append(("Number of bonds you hold", {t: tall(F[t] / 100, 0) for t in T}))
    rentetekst = "The table shows today's zero-coupon yields." if gitt == "renter" else "The table shows today's prices."
    q = (f"<p>{navn} {beholdning}. {rentetekst}</p>" + _tab(T, *rader)
         + ("<p>What is the duration of the portfolio?</p>" if spor == "D" else
            f"<p>What is the portfolio worth today{', in NOK million' if hold == 'mill' else ''}?</p>"))
    _summerer(MV.values(), V)
    eks = T[-1]
    prisledd = (f"For the {eks}-year bond{'s' if F[eks] != 100 or hold == 'mill' else ''}: {tall(F[eks], 0)}/{tall(1 + y[eks], 3)}<sup>{eks}</sup> = {tall(MV[eks], 3)}."
                if gitt == "renter" else
                "You hold one bond of each, so the prices are the market values. You need no yields." if hold == "en" else
                f"The prices are given, so you need no yields. For the {eks}-year bonds: {tall(F[eks] / 100, 0)} × {tall(per[eks], 3)} = {tall(MV[eks], 3)}.")
    if spor == "V":
        feller = [
            ("You added the face values. Money that comes in the future is worth less today, so each payment must be discounted.",
             float(FT)),
            ("You discounted every bond for one year only. A bond that pays in year t is discounted t times.",
             sum(F[t] / (1 + y[t]) for t in T)),
            ("You multiplied by the interest factor. That moves money forward in time. To get today's value you divide.",
             sum(F[t] * (1 + y[t]) ** t for t in T)),
            ("You used the shortest yield for every bond. Each maturity has its own yield.",
             sum(F[t] / (1 + y[T[0]]) ** t for t in T)),
        ]
        if hold == "antall":
            feller.append(("You counted one bond of each maturity. Multiply each price by the number of bonds you hold.", sum(per.values())))
        kort = (f"<p><b>{belop(V)}.</b> Discount each face value with its own yield and its own number of years: "
                f"{' + '.join(tall(MV[t], 3) for t in T)} = {tall(V, 3)}.</p>")
        ledd = "".join(f"<li>{t} year{'s' if t > 1 else ''}: {tall(F[t], 0)}/{tall(1 + y[t], 3)}{'<sup>' + str(t) + '</sup>' if t > 1 else ''} = {tall(MV[t], 3)}</li>" for t in T)
        full = (f"<p>A zero-coupon bond pays its face value once, at maturity. What it is worth today is that payment discounted with "
                f"the yield for exactly that maturity. A portfolio is worth the sum of its parts.</p>"
                f"<p><b>Step 1: price each position.</b> Divide the face value by (1 + y<sub>t</sub>)<sup>t</sup>.</p><ul>{ledd}</ul>"
                f"<p><b>Step 2: add up.</b> V = {' + '.join(tall(MV[t], 3) for t in T)} = {belop(V)}.</p>"
                f"<p><b>First check:</b> the total must be below the sum of the face values, {tall(FT, 0)}. The discount is "
                f"{tall((1 - V / FT) * 100, 1)}%. It grows with the maturities and the yields.</p>"
                f"<p><b>Remember:</b> one yield and one power per maturity. These market values are also the weights you need for the "
                f"duration of the portfolio.</p>")
        return sporsmal(q, _alt(r, V, belop, feller), kort, full, hjelp=HJELP_VERDI,
                        tall=tallsvar(enhet="NOK million" if hold == "mill" else "NOK", rel=0.002))
    enkelt = sum(T) / len(T)
    feller = [
        ("You took the plain average of the maturities. The bonds are not worth the same today, so they cannot count the same.", enkelt),
        ("You divided by the total face value. The weights must add up to 1, so divide by the market value of the portfolio.", S / FT),
        ("You added the durations. The duration of a portfolio is a weighted average, so it lies between the shortest and the "
         "longest maturity.", float(sum(T))),
        ("You used the longest maturity. The other bonds pay earlier and pull the average down.", float(max(T))),
    ]
    if hold != "en":
        feller.insert(0, ("You weighted by face value. Money far ahead is worth less today, so the weights must be market values.",
                          sum(t * F[t] for t in T) / FT))
    ledd = " + ".join(f"{t} × {tall(MV[t], 3)}" if t > 1 else tall(MV[t], 3) for t in T)
    kort = (f"<p><b>{_aar(D)}.</b> Each zero has a duration equal to its maturity. Weight by market value: "
            f"({ledd})/{tall(V, 3)} = {tall(D, 3)}.</p>")
    etter = (f"With equal face values it also sits a little below the plain average of {tall(enkelt, 0 if heltall(enkelt) else 2)}, because the "
             f"longest bond is worth the least today." if hold == "en" else
             "It leans towards the maturities where the most money sits today.")
    full = (f"<p>A zero-coupon bond pays once, so its duration is its maturity. The duration of a portfolio is the average of the "
            f"durations. Every bond counts with its share of the market value.</p>"
            f"<p><b>Step 1: market values.</b> {prisledd}</p>"
            f"<p><b>Step 2: multiply by the duration and add up.</b></p>"
            + _vekttabell([(f"{t}-year zero", MV[t], t) for t in T])
            + f"<p><b>Step 3: divide the two sums.</b> D = {tall(S, 3)}/{tall(V, 3)} = {_aar(D)}.</p>"
            f"<p><b>First check:</b> the answer must lie between {min(T)} and {max(T)} years. {etter}</p>"
            f"<p><b>Remember:</b> portfolio duration is a weighted average with market values as weights. This line is not on the "
            f"formula sheet.</p>")
    return sporsmal(q, _alt(r, D, _aar, feller, fast=1), kort, full, tall=tallsvar(**AAR_TOL))


# ---------------------------------------------------------------------------
# durasjon-kort · porteføljedurasjon med korte posisjoner
# ---------------------------------------------------------------------------
@_fam("durasjon-kort",
      [((1, 3, 5), 1, None, 1), ((2, 4, 6), 2, 5, 1), ((1, 2, 4), 1, None, 1), ((1, 2, 5), 1, None, -1),
       ((2, 4), 1, 5, 1), ((1, 3, 6), 2, None, 1), ((1, 4), 1, 3, -1), ((2, 5, 10), 1, None, 1)],
      tittel="Portfolio duration with short positions",
      hjelp=hjelp3(
          "This is about the duration of a portfolio with both long and short positions. A short position is a bond you owe, so "
          "its market value is negative.",
          "Portfolio duration = Σ (market value of bond i/V) × D<sub>i</sub>. A short position has a negative market value in "
          "both the sum and in V. V is the net value: long minus short. Not on the formula sheet.",
          "<p><b>Step 1: find the market value of each position</b> and give the short ones a minus sign.</p>"
          "<p><b>Step 2: add them up with their signs.</b> That is the net value V.</p>"
          "<p><b>Step 3: multiply each market value by its duration</b>, still with the sign. Then add up.</p>"
          "<p><b>Step 4: divide</b> the second sum by V.</p>"
          "<p><b>Watch out:</b> the weights still add up to 1. Some are above 1 or negative, so the answer can lie outside the "
          "range of maturities.</p>",
      ))
def _(r, form):
    T, nkort, kup, tegn = form
    alle = max(T) if kup is None else max(max(T), kup)
    y = _kurve(r, alle)
    korte = set(r.sample(T, nkort))
    if kup is None and T[0] in korte and nkort == 1 and r.random() < 0.6:
        raise Avvis("helst kort i de lange")
    F = {t: r.choice([20, 30, 40, 50, 60, 80, 100, 120]) * (-1 if t in korte else 1) for t in T}
    MV = {t: F[t] / (1 + y[t]) ** t for t in T}
    pos = [(f"{t}-year zero" + (", short" if F[t] < 0 else ""), MV[t], float(t), F[t]) for t in T]
    ekstra, kjop = "", ""
    if kup:
        c = r.choice([3, 4, 5, 6])
        p = sum((c + (100 if t == kup else 0)) / (1 + y[t]) ** t for t in range(1, kup + 1))
        dk = sum(t * (c + (100 if t == kup else 0)) / (1 + y[t]) ** t for t in range(1, kup + 1)) / p
        p, dk = rund(p, 3), rund(dk, 3)
        Fk = r.choice([40, 50, 60, 80, 100])
        pos.append((f"{kup}-year coupon bond", Fk * p / 100, dk, Fk))
        ekstra = (f"<p>It also holds a {kup}-year coupon bond with a face value of NOK {tall(Fk, 0)} million. That bond costs "
                  f"NOK {tall(p, 3)} per NOK 100 of face value and has a duration of {_aar(dk)}.</p>")
        kjop = (f" The coupon bond is worth {tall(Fk, 0)} × {tall(p, 3)}/100 = {tall(Fk * p / 100, 3)}.")
    V = sum(m for _, m, _, _ in pos)
    S = sum(m * d for _, m, d, _ in pos)
    brutto = sum(abs(m) for _, m, _, _ in pos)
    D = S / V
    if V < 0.25 * brutto or not 0.4 <= abs(D) <= 12 or D * tegn < 0:
        raise Avvis("for liten nettoverdi eller feil fortegn")
    netF = sum(f for *_, f in pos)
    lang = [(m, d) for _, m, d, _ in pos if m > 0]
    feller = [
        ("You counted the short positions as if you owned them. A short position is money you owe, so it needs a minus sign.",
         sum(abs(m) * d for _, m, d, _ in pos) / brutto),
        ("You divided by the gross value, where short positions count as positive. The weights must add up to 1, so divide by the "
         "net value.", S / brutto),
        ("You left the short positions out. They change both the value and the interest rate risk of the portfolio.",
         sum(m * d for m, d in lang) / sum(m for m, _ in lang)),
        ("You used the net value in the denominator, but added the short positions in the numerator. The minus sign belongs in "
         "both places.", sum(abs(m) * d for _, m, d, _ in pos) / V),
    ]
    if abs(netF) > 1:
        feller.append(("You weighted by face value. The weights must be market values, also for the short positions.",
                       sum(f * d for _, _, d, f in pos) / netF))
    fond = r.choice(FOND)
    q = (f"<p>{fond} holds these zero-coupon bonds. A minus sign marks a short position.</p>"
         + _tab(T, _renter(T, y), ("Face value (NOK million)", {t: tall(F[t], 0) for t in T}))
         + ekstra + "<p>What is the duration of the portfolio?</p>")
    kort = (f"<p><b>{_aar(D)}.</b> Net value {tall(V, 3)}, with the short positions as minus. "
            f"Σ value × duration = {tall(S, 3)}. D = {tall(S, 3)}/{tall(V, 3)} = {tall(D, 3)}.</p>")
    st = next(t for t in T if F[t] < 0)
    if D < 0:
        tolk = ("The duration is negative: this portfolio gains when yields rise, because the short positions lose more value than "
                "the long ones.")
    elif D > max(d for _, _, d, _ in pos):
        tolk = ("The duration is above the longest one in the portfolio. That is possible with short positions: the fund has "
                "borrowed short and owns long.")
    else:
        tolk = "The short positions pull the average down when they are long-dated and up when they are short-dated."
    full = (f"<p>A short position is a promise to deliver a bond. Its value counts against you, so its market value and its weight "
            f"are negative. Apart from that, portfolio duration is the same weighted average as always.</p>"
            f"<p><b>Step 1: market values with signs.</b> For the {st}-year position: {tall(F[st], 0)}/{tall(1 + y[st], 3)}"
            f"{'<sup>' + str(st) + '</sup>' if st > 1 else ''} = {tall(MV[st], 3)}.{kjop}</p>"
            f"<p><b>Step 2: multiply by the duration and add up</b> (NOK million).</p>"
            + _vekttabell([(n, m, d) for n, m, d, _ in pos])
            + f"<p><b>Step 3: divide by the net value.</b> D = {tall(S, 3)}/{tall(V, 3)} = {_aar(D)}.</p>"
            f"<p><b>First check:</b> the weights are {_og(tall(m / V, 3) for _, m, _, _ in pos)}. They add up to 1. {tolk}</p>"
            f"<p><b>Remember:</b> minus on short positions in both sums. Divide by the net value.</p>")
    _summerer([m / V for _, m, _, _ in pos], 1)
    return sporsmal(q, _alt(r, D, _aar, feller, fast=1), kort, full, tall=tallsvar(**AAR_TOL))


# ---------------------------------------------------------------------------
# durasjon-nybond · en ny kupongobligasjon inn i porteføljen
# ---------------------------------------------------------------------------
@_fam("durasjon-nybond",
      [("kurve", 2, 1), ("kurve", 2, 3), ("gitt", 2, 4), ("ytm", 3, 0), ("kurve", 3, 2), ("kurve", 2, 2), ("gitt", 3, 5),
       ("ytm", 2, 0), ("kurve", 2, 5), ("kurve", 3, 1)],
      tittel="New bond in: duration of the new portfolio",
      hjelp=hjelp3(
          "This is about what happens to the duration of a portfolio when a new bond comes in. You combine the old portfolio with "
          "the new bond.",
          "New duration = (V × D + P × D<sub>B</sub>)/(V + P). V and D are the value and duration of the old portfolio, P and "
          "D<sub>B</sub> the market value and duration of what you add. A coupon bond's duration is the average of its payment "
          "dates weighted by present value.",
          "<p><b>Step 1: price the new bond</b> if the price is not given. Discount each payment with the yield for its year.</p>"
          "<p><b>Step 2: find its duration.</b> Multiply each present value by its year, add up and divide by the price.</p>"
          "<p><b>Step 3: find the new total value.</b> Old value plus what the new bonds are worth.</p>"
          "<p><b>Step 4: take the weighted average</b> of the two durations with market values as weights.</p>"
          "<p><b>Watch out:</b> the old duration no longer has weight 1. It counts with the old value divided by the new.</p>",
      ))
def _(r, form):
    form, n, m = form
    c = r.choice([4, 5, 6, 8, 10])
    Tn = range(1, n + 1)
    cf = {t: c + (100 if t == n else 0) for t in Tn}
    y = _kurve(r, 5)
    i = None
    if form == "ytm":                                    # et fond som kjøper for et beløp
        i = r.choice([30, 35, 40, 45, 50]) / 1000
        PV = {t: cf[t] / (1 + i) ** t for t in Tn}
        V = float(r.choice([180, 240, 300, 360, 420, 480]))
        D = r.choice([46, 52, 58, 64, 71, 78, 85]) / 10
        kjop = float(r.choice([40, 60, 80, 90, 120]))
    else:
        PV = {t: cf[t] / (1 + y[t]) ** t for t in Tn}
        N = r.choice([(1, 2, 3, 4, 5), (1, 2, 3, 4), (3, 4, 5), (2, 3, 5)])
        V, D = _snitt([(100 / (1 + y[t]) ** t, t) for t in N])
        V, D = rund(V, 3), rund(D, 3)
    P = sum(PV.values())
    Sb = sum(t * PV[t] for t in Tn)
    Db = Sb / P
    if form == "gitt":
        P, Db = rund(P, 3), rund(Db, 3)
    if form != "ytm":
        kjop = m * P
    ny = V + kjop
    Dn = (V * D + kjop * Db) / ny
    _summerer(PV.values(), P) if form != "gitt" else None
    _summerer([V * D, kjop * Db], V * D + kjop * Db)
    feller = [
        ("You kept the old value in the denominator. The total is larger now, so the old portfolio counts for less than before.",
         (V * D + kjop * Db) / V),
        ("You took the plain average of the two durations. The old portfolio and the new bond are not worth the same.", (D + Db) / 2),
        ("You swapped the weights. The old portfolio must count with its own value. So must the new bond.",
         (V * Db + kjop * D) / ny),
        ("That is the duration before the purchase. The new bond pulls the average towards its own duration.", D),
        ("You added the two durations. A portfolio duration is an average, so it lies between the two.", D + Db),
        ("You used the maturity of the coupon bond as its duration. Some of its payments come earlier.", (V * D + kjop * n) / ny),
    ]
    if form != "ytm" and m > 1:
        feller.insert(1, ("You added only one bond. Multiply its price by the number of bonds you buy.", (V * D + P * Db) / (V + P)))
    if form == "ytm":
        fond = r.choice(FOND)
        q = (f"<p>{gen(fond)} bond portfolio is worth NOK {tall(V, 0)} million and has a duration of {tall(D, 1)} years. The fund gets new "
             f"money and buys a {n}-year bond for NOK {tall(kjop, 0)} million. The bond pays an annual coupon of {c}% and has a "
             f"yield to maturity (YTM) of {pst(i, 1)}.</p><p>What is the duration of the portfolio after the purchase?</p>")
    elif form == "gitt":
        q = (f"<p>Your bond portfolio is worth {_nok(V)} and has a duration of {_aar(D)}. You add {m} units of a coupon bond. "
             f"Each unit costs {_nok(P)} and has a duration of {_aar(Db)}.</p><p>What is the duration of the new portfolio?</p>")
    else:
        q = (f"<p>Your portfolio of zero-coupon bonds is worth {_nok(V)} and has a duration of {_aar(D)}. You add "
             f"{'one unit' if m == 1 else str(m) + ' units'} of a {n}-year bond with a face value of NOK 100 and an annual coupon of "
             f"{c}%. The table shows today's zero-coupon yields.</p>" + _tab(Tn, _renter(Tn, y))
             + "<p>What is the duration of the new portfolio?</p>")
    ledd = " + ".join(f"{t} × {tall(PV[t], 3)}" if t > 1 else tall(PV[t], 3) for t in Tn)
    vd = 1 if form == "ytm" else 3
    vv = 0 if form == "ytm" else 3
    regn = (f"({tall(V, vv)} × {tall(D, vd)} + {tall(kjop, vv)} × {tall(Db, 3)})/{tall(ny, vv)}")
    if form == "gitt":
        kort = f"<p><b>{_aar(Dn)}.</b> The new bonds are worth {m} × {tall(P, 3)} = {tall(kjop, 3)}. D = {regn} = {tall(Dn, 3)}.</p>"
        steg = (f"<p><b>Step 1: value of the new bonds.</b> {m} × {tall(P, 3)} = {_nok(kjop)}.</p>"
                f"<p><b>Step 2: new total value.</b> {tall(V, 3)} + {tall(kjop, 3)} = {_nok(ny)}.</p>")
    else:
        flere = f" {m} units are worth {_nok(kjop)}." if form == "kurve" and m > 1 else ""
        kort = (f"<p><b>{_aar(Dn)}.</b> The coupon bond has a duration of ({ledd})/{tall(P, 3)} = {tall(Db, 3)}.{flere} "
                f"D = {regn} = {tall(Dn, 3)}.</p>")
        steg = (f"<p><b>Step 1: price the coupon bond.</b> {'Discount at the YTM' if form == 'ytm' else 'Discount each payment with the yield for its year'}: "
                f"{' + '.join(tall(PV[t], 3) for t in Tn)} = {tall(P, 3)} per NOK 100 of face value.{flere}</p>"
                f"<p><b>Step 2: its duration.</b> D<sub>B</sub> = ({ledd})/{tall(P, 3)} = {_aar(Db)}. That is a little below the maturity.</p>"
                f"<p><b>Step 3: new total value.</b> {tall(V, vv)} + {tall(kjop, vv)} = {'NOK ' + tall(ny, 0) + ' million' if form == 'ytm' else _nok(ny)}.</p>")
    ned = Dn < D
    full = (f"<p>The new portfolio is the old one plus the new bond. Its duration is the average of the two durations. Each counts "
            f"with its market value.</p>{steg}"
            f"<p><b>Step {3 if form == 'gitt' else 4}: weighted average.</b> D = {regn} = {_aar(Dn)}.</p>"
            f"<p><b>First check:</b> the answer must lie between {' and '.join([tall(Db, 3), tall(D, vd)][::1 if Db < D else -1])}, closest to "
            f"the part that is worth the most. The duration {'falls' if ned else 'rises'} because the new bond has a {'shorter' if ned else 'longer'} duration "
            f"than the portfolio.</p>"
            f"<p><b>Remember:</b> when the value grows, the weight of everything you already hold shrinks.</p>")
    return sporsmal(q, _alt(r, Dn, _aar, feller, fast=1), kort, full, tall=tallsvar(**AAR_TOL))


# ---------------------------------------------------------------------------
# durasjon-eksakt · kursendringen ved full reprising
# ---------------------------------------------------------------------------
PST_TOL = dict(enhet="%", skala=100, rel=0.002, abs=0.006)


def _pst3(x):
    """Prosentvis endring med tre desimaler: −0.02812 → «−2.812%»."""
    return pst(x, 3)


@_fam("durasjon-eksakt",
      [("port", (1, 2, 3), 1, "nok"), ("kupong", 2, 1, "nok"), ("port", (1, 3, 5), -1, "nok"), ("kupong", 3, 1, "pst"),
       ("port", (2, 5, 10), 1, "pst"), ("kupong", 2, -1, "pst"), ("port", (1, 2, 4), 1, "nok"), ("port", (2, 4, 7), -1, "pst"),
       ("kupong", 3, -1, "nok"), ("port", (1, 3, 4), 1, "nok")],
      tittel="Exact value change after a parallel shift",
      hjelp=hjelp3(
          "This is about the exact change in value when all yields move by the same amount. You price everything again.",
          "Exact change = new value − old value. The new value uses y<sub>t</sub> + Δy for every payment: "
          "CF<sub>t</sub>/(1 + y<sub>t</sub> + Δy)<sup>t</sup>. Percentage change = exact change/old value. No duration is needed.",
          "<p><b>Step 1: write down the new yields.</b> Add or subtract the percentage points from every yield.</p>"
          "<p><b>Step 2: discount every payment with its new yield</b> and add up. That is the new value.</p>"
          "<p><b>Step 3: subtract the old value.</b> For a percentage change, divide by the old value.</p>"
          "<p><b>Watch out:</b> a percentage point is added to the yield itself. It is not a percentage of the yield.</p>",
      ))
def _(r, form):
    hva, T, retn, maal = form
    dy = retn * r.choice([0.005, 0.01, 0.01, 0.015, 0.02])
    if hva == "kupong":
        n, T = T, tuple(range(1, T + 1))
        FV, c = 1000, r.choice([3, 4, 5, 6, 8])
        cf = {t: FV * c / 100 + (FV if t == n else 0) for t in T}
    else:
        cf = {t: 100.0 for t in T}
    y = _kurve(r, max(T), lav=25 if retn < 0 else 20)
    if min(y[t] for t in T) + dy < 0.004:
        raise Avvis("for lav rente")
    g = {t: cf[t] / (1 + y[t]) ** t for t in T}
    n_ = {t: cf[t] / (1 + y[t] + dy) ** t for t in T}
    V, W = sum(g.values()), sum(n_.values())
    V = rund(V, 3)                                       # oppgitt i oppgaven
    dV = W - V
    _summerer(n_.values(), W)
    _summerer([W, -V], dV)
    D = sum(t * g[t] for t in T) / V
    i = _ytm(cf, V)
    motsatt = sum(cf[t] / (1 + y[t] - dy) ** t for t in T) - V
    relativ = sum(cf[t] / (1 + y[t] * (1 + dy)) ** t for t in T) - V
    lengst = max(T)
    bare_lang = n_[lengst] - g[lengst]
    ti = sum(cf[t] / (1 + y[t] + 10 * dy) ** t for t in T) - V if min(y.values()) + 10 * dy > -0.3 else None
    k = V if maal == "pst" else 1.0
    opp = "rise" if dy > 0 else "fall"
    feller = [
        ("That is the duration estimate. It follows a straight line, while the price curve bends. The question asks for a full "
         "repricing.", -V * D * dy / (1 + i) / k),
        ("You moved the yields in the wrong direction before you priced the bonds again.", motsatt / k),
        ("You changed each yield by a percentage of its level. A percentage point is added to the yield itself.", relativ / k),
        (f"You repriced only the {'last payment' if hva == 'kupong' else 'longest bond'}. The shift hits every yield, so every payment "
         "must be discounted again.", bare_lang / k),
        ("You entered the shift ten times too large. One percentage point is 0.01 as a decimal.", ti / k if ti is not None else None),
    ]
    if maal == "pst":
        feller.append(("You divided by the new value. A percentage change is always measured against the value before the shift.", dV / W))
    svar = dV / k
    rente = _tab(T, _renter(T, y))
    if hva == "kupong":
        start = (f"<p>{_en(lengst)} bond has a face value of NOK 1{NBSP}000 and pays an annual coupon of {c}%. With today's zero-coupon "
                 f"yields it is worth {_nok(V)}.</p>{rente}")
        ting = "price"
    else:
        start = (f"<p>You hold one zero-coupon bond of each maturity, each with a face value of NOK 100. With today's yields the "
                 f"portfolio is worth {_nok(V)}.</p>{rente}")
        ting = "value"
    q = (start + f"<p>All yields {opp} by {_pp(dy)}. What is the exact {'percentage change' if maal == 'pst' else 'change'} in the {ting}"
         f"{'' if maal == 'pst' else ', in NOK'}? Use a minus sign for a loss.</p>")
    fmt = _pst3 if maal == "pst" else _nok
    pr = f" In percent: {tall(dV, 3)}/{tall(V, 3)} = {_pst3(dV / V)}." if maal == "pst" else ""
    kort = (f"<p><b>{fmt(svar)}.</b> The new value is {' + '.join(tall(n_[t], 3) for t in T)} = {tall(W, 3)}. "
            f"The change is {tall(W, 3)} − {tall(V, 3)} = {tall(dV, 3)}.{pr}</p>")
    rad = "".join(f"<tr><td>{t}</td><td class=\"n\">{tall(cf[t], 0)}</td><td class=\"n\">{pst(y[t], 1)}</td><td class=\"n\">{pst(y[t] + dy, 1)}</td>"
                  f"<td class=\"n\">{tall(n_[t], 3)}</td></tr>" for t in T)
    est = -V * D * dy / (1 + i)
    full = (f"<p>The exact way always works: price everything again with the new yields. The duration rule is a shortcut for the same "
            f"question. This number is what the shortcut tries to hit.</p>"
            f"<p><b>Step 1: new yields and new present values.</b></p>"
            f"<table class=\"data\"><tr><th>Year</th><th>Payment</th><th>Old yield</th><th>New yield</th><th>New value</th></tr>{rad}"
            f"<tr><td><b>Sum</b></td><td></td><td></td><td></td><td class=\"n\"><b>{tall(W, 3)}</b></td></tr></table>"
            f"<p><b>Step 2: subtract the old value.</b> {tall(W, 3)} − {tall(V, 3)} = {_nok(dV)}."
            f"{' Divide by the old value: ' + tall(dV, 3) + '/' + tall(V, 3) + ' = ' + _pst3(dV / V) + '.' if maal == 'pst' else ''}</p>"
            f"<p><b>First check:</b> the duration is {tall(D, 3)} years and the yield to maturity {tall(i * 100, 3)}%, so the duration rule gives "
            f"−{tall(V, 3)} × {tall(D, 3)} × {'(' + tall(dy, 3) + ')' if dy < 0 else tall(dy, 3)}/{tall(1 + i, 5)} = {tall(est, 3)}. The exact change is "
            f"{'a smaller loss' if dy > 0 else 'a larger gain'}, as it should be: the price curve bends in your favour.</p>"
            f"<p><b>Remember:</b> new minus old. Every payment gets its own new yield.</p>")
    if maal == "pst":
        return sporsmal(q, _alt(r, svar, fmt, feller, forst=1), kort, full, tall=tallsvar(**PST_TOL))
    return sporsmal(q, _alt(r, svar, fmt, feller, forst=1, avst=0.01), kort, full,
                    tall=tallsvar(enhet="NOK", rel=0.002, abs=0.003))


# ---------------------------------------------------------------------------
# durasjon-anslag · kursendringen med durasjonsregelen
# ---------------------------------------------------------------------------
HJELP_ANSLAG_MOD = hjelp3(
    "This is about the duration rule when you already know the modified duration. You estimate the change in value.",
    "ΔP ≈ −P<sub>0</sub> × D<sup>*</sup> × Δy, where P<sub>0</sub> is the value today, D<sup>*</sup> the modified duration and Δy "
    "the change in the yield as a decimal. D<sup>*</sup> = D/(1 + y), so the factor 1 + y is already inside.",
    "<p><b>Step 1: check which duration you have.</b> Modified duration is ready to use. Duration in years must first be divided "
    "by 1 + y.</p>"
    "<p><b>Step 2: turn the shift into a decimal.</b> 1 basis point is a hundredth of a percentage point.</p>"
    "<p><b>Step 3: multiply</b> value, modified duration and shift. Put a minus sign in front.</p>"
    "<p><b>Watch out:</b> do not divide by 1 + y twice.</p>")


def _skift(r, dy):
    """0.0025 → «25 basis points» eller «0.25 percentage points»."""
    bp = abs(dy) * 1e4
    return f"{tall(bp, 0)} basis points" if r.random() < 0.5 else _pp(dy)


@_fam("durasjon-anslag",
      [("gitt", 1, "nok"), ("nuller", (1, 2, 3), 1), ("gitt", -1, "pst"), ("mod", 1, "nok"), ("nuller", (1, 3, 5), -1),
       ("minusV", 1, "nok"), ("kupong", 3, 1), ("gitt", -1, "nok"), ("minusD", 1, "nok"), ("nuller", (2, 3, 4), 1)],
      tittel="Duration estimate of a value change",
      hjelp=hjelp3(
          "This is about the duration rule: a quick estimate of how much the value moves when all yields shift by the same small amount.",
          "ΔP ≈ −P<sub>0</sub> × D × Δy/(1 + y). P<sub>0</sub> is the value today, D the duration in years and Δy the shift as a "
          "decimal. y is the yield to maturity of what you apply the rule to: for a portfolio, the YTM of the whole portfolio.",
          "<p><b>Step 1: find the value and the duration</b> if they are not given. Weight the maturities by market value.</p>"
          "<p><b>Step 2: turn the shift into a decimal.</b> 1 percentage point is 100 basis points.</p>"
          "<p><b>Step 3: put it into the rule.</b> Value times duration times shift, divided by 1 plus the YTM, with a minus sign in "
          "front.</p>"
          "<p><b>Watch out:</b> use the YTM of the portfolio, not one of the zero-coupon yields. Check the signs of both the value and "
          "the duration before you conclude.</p>",
      ))
def _(r, form):
    form, a, b = form
    enhet, mill, tabell, hjelp = "nok", False, "", None
    dy = r.choice([0.002, 0.0025, 0.004, 0.005]) * (b if form in ("nuller", "kupong") else a)
    if form == "nuller":
        T = a
        y = _kurve(r, max(T))
        MV = {t: 100 / (1 + y[t]) ** t for t in T}
        V, S = sum(MV.values()), sum(t * MV[t] for t in T)
        D = S / V
        i = rund(_ytm({t: 100 for t in T}, V), 5)
        _summerer(MV.values(), V)
        tabell = _tab(T, _renter(T, y))
    elif form == "kupong":
        n = a
        FV, c = 1000, r.choice([4, 5, 6, 8, 10])
        T = tuple(range(1, n + 1))
        i = r.choice([30, 35, 40, 45, 50, 55]) / 1000
        MV = {t: (FV * c / 100 + (FV if t == n else 0)) / (1 + i) ** t for t in T}
        V, S = sum(MV.values()), sum(t * MV[t] for t in T)
        D = S / V
        _summerer(MV.values(), V)
    elif form == "gitt":
        enhet = b
        mill = True
        V = float(r.choice([240, 320, 360, 450, 540, 640, 750, 820]))
        D = r.randrange(310, 960, 1) / 100
        i = r.randrange(260, 560, 5) / 10000
    elif form == "mod":
        mill = True
        V = float(r.choice([240, 320, 360, 450, 540, 640, 750, 820]))
        i = r.randrange(260, 560, 5) / 10000
        D = r.randrange(310, 960, 1) / 100                # her: den modifiserte durasjonen
        hjelp = HJELP_ANSLAG_MOD
    elif form == "minusV":
        V = -r.randrange(280000, 480000, 7) / 1000
        D = r.randrange(600, 1400, 1) / 1000
        i = r.choice([30, 35, 40, 45]) / 1000
    else:                                                 # minusD
        V = r.randrange(280000, 480000, 7) / 1000
        D = -r.randrange(700, 2400, 1) / 1000
        i = r.choice([30, 35, 40, 45]) / 1000
    mod = form == "mod"
    k = 1.0 if enhet == "nok" else V
    f1 = 1.0 if mod else 1 + i
    svar = -V * D * dy / f1 / k
    skift = _skift(r, dy)
    opp = "rise" if dy > 0 else "fall"
    if mod:
        feller = [("You divided by 1 + y. The duration you were given is already the modified one, so that factor is in it.", svar / (1 + i))]
    else:
        feller = [("You left out 1 + y. Duration in years must be divided by 1 plus the YTM before it tells you about prices.", -V * D * dy / k)]
    feller.append(r.choice([
        ("You entered the shift ten times too large. One percentage point is 0.01 as a decimal. 10 basis points are 0.001.", svar * 10),
        ("You entered the shift ten times too small. One percentage point is 0.01 as a decimal. 10 basis points are 0.001.", svar / 10)]))
    if form in ("minusV", "minusD"):
        feller.insert(0, (("You read the sign of the duration alone. This portfolio has a negative value. That sign counts too."
                           if form == "minusV" else
                           "You read the shift alone. The duration of this portfolio is negative. That sign counts too."), -svar))
        feller.append(("You left the duration out. The rule is value times duration times shift.", -V * dy / f1 / k))
    else:
        feller.append(("You let the value move in the same direction as the yields. Bonds you own lose value when yields rise.", -svar))
        if enhet == "nok":
            feller.append(("You left the duration out. The rule is value times duration times shift.", -V * dy / f1 / k))
        if form == "kupong":
            feller.append(("You used the maturity as the duration. The coupons come earlier, so the duration is shorter.", -V * n * dy / f1))
        if form == "nuller" and not nær(sum(T) / len(T), D, 0.02):
            feller.append(("You used the plain average of the maturities as the duration. The weights must be market values.",
                           -V * sum(T) / len(T) * dy / f1))
    fmt = _pst3 if enhet == "pst" else _mnok if mill else _nok
    spor = ("the percentage change in value" if enhet == "pst" else "the change in value, in NOK million," if mill else "the change in value, in NOK,")
    if form == "nuller":
        q = (f"<p>You hold one zero-coupon bond of each maturity, each with a face value of NOK 100. The table shows today's yields.</p>{tabell}"
             f"<p>Excel gives a yield to maturity (YTM) of {pst(i, 3)} for the portfolio as a whole. All yields {opp} by {skift}.</p>"
             f"<p>What is {spor} according to the duration rule? Use a minus sign for a loss.</p>")
    elif form == "kupong":
        q = (f"<p>{_en(n)} bond has a face value of NOK 1{NBSP}000, pays an annual coupon of {c}% and has a yield to maturity (YTM) of "
             f"{pst(i, 1)}. The yield {'rises' if dy > 0 else 'falls'} by {skift}.</p>"
             f"<p>What is the change in the price, in NOK, according to the duration rule? Use a minus sign for a loss.</p>")
    elif form in ("gitt", "mod"):
        fond = r.choice(FOND)
        q = (f"<p>{gen(fond)} bond portfolio is worth NOK {tall(V, 0)} million. Its {'modified duration is ' + tall(D, 2) if mod else 'duration is ' + tall(D, 2) + ' years'} "
             f"and its yield to maturity (YTM) is {pst(i, 2)}. All yields {opp} by {skift}.</p>"
             f"<p>What is {spor} according to the duration rule? Use a minus sign for a loss.</p>")
    else:
        q = (f"<p>A portfolio with long and short positions has a market value of {_nok(V)} and a duration of {_aar(D)}. "
             f"All yields {opp} by {skift}. Use a yield to maturity (YTM) of {pst(i, 1)} in the duration rule.</p>"
             f"<p>What is {spor.rstrip(',')}? Use a minus sign for a loss.</p>")
    dyt = tall(abs(dy), 4)
    dyv = "(" + tall(dy, 4) + ")" if dy < 0 else dyt
    vtxt = tall(V, 0) if mill else tall(V, 3)
    dtxt = tall(D, 2) if form in ("gitt", "mod") else tall(D, 3)
    itxt = tall(1 + i, 5 if form == "nuller" else 4 if form in ("gitt", "mod") else 3)
    par = lambda s: "(" + s + ")" if s[0] == MINUS else s
    regel = ("−" + ((par(vtxt) + " × ") if enhet == "nok" else "") + par(dtxt) + " × " + dyv + ("" if mod else "/" + itxt))
    if form in ("nuller", "kupong"):
        ledd = " + ".join(f"{t} × {tall(MV[t], 3)}" if t > 1 else tall(MV[t], 3) for t in T)
        kort = (f"<p><b>{fmt(svar)}.</b> The value is {tall(V, 3)} and D = ({ledd})/{tall(V, 3)} = {tall(D, 3)}. "
                f"ΔP ≈ {regel} = {tall(svar, 3)}.</p>")
    else:
        kort = (f"<p><b>{fmt(svar)}.</b> {'Percentage change' if enhet == 'pst' else 'ΔP'} ≈ {regel} = "
                f"{_pst3(svar) if enhet == 'pst' else tall(svar, 3)}.</p>")
    if form == "minusV":
        retning = ("You owe more than you own, so the value is negative. When yields rise, what you owe falls more in value than what you "
                   "own. That is a gain.")
    elif form == "minusD":
        retning = "The value is positive and the duration negative: the short positions fall more than the long ones when yields rise. That is a gain."
    else:
        retning = "Yields rise, so the bonds lose value." if dy > 0 else "Yields fall, so the bonds gain value."
    if form in ("nuller", "kupong"):
        s1 = (f"<p><b>Step 1: value and duration.</b> The present values are {_og(tall(MV[t], 3) for t in T)}, in total {tall(V, 3)}. "
              f"D = ({ledd})/{tall(V, 3)} = {_aar(D)}.</p>")
        s2 = (f"<p><b>Step 2: the right yield.</b> " + ("The rule needs one yield for everything you apply it to. That is the YTM of the portfolio, "
              f"{pst(i, 3)}. In the exam you find it with Solver or Goal Seek.</p>" if form == "nuller" else f"One bond, one YTM: {pst(i, 1)}.</p>"))
    elif mod:
        s1 = ("<p><b>Step 1: which duration is it?</b> Modified duration D<sup>*</sup> is D/(1 + y). It is ready to use, so the YTM is not "
              "needed.</p>")
        s2 = f"<p><b>Step 2: the shift as a decimal.</b> {skift[0].upper() + skift[1:]} = {dyt}.</p>"
    else:
        s1 = "<p><b>Step 1: which duration is it?</b> The duration is in years, so it must be divided by 1 + y.</p>"
        s2 = f"<p><b>Step 2: the shift as a decimal.</b> {skift[0].upper() + skift[1:]} = {dyt}.</p>"
    if form in ("nuller", "kupong"):
        eks = sum((100 if form == "nuller" else FV * c / 100 + (FV if t == n else 0)) / (1 + (y[t] if form == "nuller" else i) + dy) ** t for t in T) - V
        sjekk = (f"pricing every payment again gives an exact change of {tall(eks, 3)}. The rule is close. It is "
                 f"{'slightly too pessimistic' if dy > 0 else 'slightly too careful'}, because it ignores convexity.")
    else:
        en = abs(D) / (1 if mod else 1 + i)
        sjekk = (f"one whole percentage point would move the value by about {tall(en, 3)}%. The shift is {tall(abs(dy) * 100, 2)} percentage points, "
                 f"so {tall(en * abs(dy) * 100, 3)}%" + ("" if enhet == "pst" else f", or {fmt(abs(svar))}") + f". {retning}")
    full = (f"<p>The duration rule turns duration into money. A long duration means that much of the value lies far ahead, so a change in the "
            f"yield hits it harder.</p>{s1}{s2}"
            f"<p><b>Step 3: use the rule.</b> {'Percentage change ≈ −D' if enhet == 'pst' else 'ΔP ≈ −P<sub>0</sub> × D'}{'<sup>*</sup>' if mod else ''} × Δy"
            f"{'' if mod else '/(1 + y)'} = {regel} = {_pst3(svar) if enhet == 'pst' else fmt(svar)}.</p>"
            f"<p><b>First check:</b> {sjekk}</p>"
            f"<p><b>Remember:</b> {'modified duration already contains 1 + y.' if mod else 'the rule only works for a small, parallel shift. It needs the YTM of the whole portfolio.' if form not in ('minusV', 'minusD') else 'multiply the signs of value, duration and shift before you say gain or loss.'}</p>")
    fast = 1 if form in ("minusV", "minusD", "mod") or i >= 0.0215 else 0
    alt = _alt(r, svar, fmt, feller, fast=fast)
    if enhet == "pst":
        return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(**PST_TOL))
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(enhet="NOK million" if mill else "NOK", rel=0.002, abs=0.0015))


# ---------------------------------------------------------------------------
# durasjon-konveks · durasjon og konveksitet sammen
# ---------------------------------------------------------------------------
HJELP_KONV = hjelp3(
    "This is about convexity itself: a number for how much the price curve bends. You find it from the payments and the yield.",
    "C<sup>*</sup> = (1/P<sub>0</sub>) × (1/(1 + y))<sup>2</sup> × Σ t(t + 1) × CF<sub>t</sub>/(1 + y)<sup>t</sup>. It is on the formula "
    "sheet. For a zero-coupon bond only the last payment exists, so P<sub>0</sub> cancels and C<sup>*</sup> = n(n + 1)/(1 + y)<sup>2</sup>.",
    "<p><b>Step 1: find the present value of each payment</b> with the yield to maturity. Their sum is the price.</p>"
    "<p><b>Step 2: multiply each present value by t(t + 1)</b> and add up.</p>"
    "<p><b>Step 3: divide by the price</b> and then by (1 + y) squared.</p>"
    "<p><b>Watch out:</b> t(t + 1), not t squared. The factor (1 + y) squared comes in addition to the discounting.</p>")


def _obl(n, c, i):
    """Pris per 100, durasjon og konveksitet for en kupongobligasjon ved YTM i."""
    pv = {t: (c + (100 if t == n else 0)) / (1 + i) ** t for t in range(1, n + 1)}
    P = sum(pv.values())
    return P, sum(t * v for t, v in pv.items()) / P, sum(t * (t + 1) * v for t, v in pv.items()) / P / (1 + i) ** 2


@_fam("durasjon-konveks",
      [("gitt", 1), ("null", 1), ("Ckup", 3), ("gittmod", -1), ("null", -1), ("Cnull", 0), ("gitt", -1), ("Ckup", 2)],
      tittel="Duration plus convexity",
      hjelp=hjelp3(
          "This is about a large shift in the yield. The duration rule alone is too rough, so you add a correction for convexity.",
          "ΔP/P<sub>0</sub> ≈ −D<sup>*</sup> × Δy + ½ × C<sup>*</sup> × (Δy)<sup>2</sup>. D<sup>*</sup> = D/(1 + y) is the modified duration "
          "and C<sup>*</sup> the convexity. For a zero-coupon bond D = n and C<sup>*</sup> = n(n + 1)/(1 + y)<sup>2</sup>.",
          "<p><b>Step 1: find the modified duration.</b> Divide the duration in years by 1 + y.</p>"
          "<p><b>Step 2: the duration part.</b> Minus modified duration times the shift.</p>"
          "<p><b>Step 3: the convexity part.</b> One half times convexity times the shift squared. It is always positive.</p>"
          "<p><b>Step 4: add the two parts.</b></p>"
          "<p><b>Watch out:</b> the convexity part is added both when yields rise and when they fall.</p>",
      ))
def _(r, form):
    form, a = form
    if form in ("Ckup", "Cnull"):
        i = r.choice([20, 25, 30, 35, 40, 45, 50, 60]) / 1000
        if form == "Cnull":
            n = r.choice([5, 7, 8, 10, 12, 15])
            C = n * (n + 1) / (1 + i) ** 2
            feller = [
                ("You left out the factor (1/(1 + y))<sup>2</sup>. The formula has it in addition to the discounting of the payments.", float(n * (n + 1))),
                ("You used t squared. The formula has t(t + 1).", n ** 2 / (1 + i) ** 2),
                ("You divided by 1 + y once. The factor is squared.", n * (n + 1) / (1 + i)),
                ("That is the duration in years squared. Convexity has its own formula.", float(n * n)),
                ("You multiplied by (1 + y) squared. The factor belongs in the denominator.", n * (n + 1) * (1 + i) ** 2),
            ]
            q = (f"<p>A zero-coupon bond matures in {n} years. Its yield to maturity (YTM) is {pst(i, 1)}.</p><p>What is the convexity "
                 f"C<sup>*</sup> of the bond?</p>")
            kort = (f"<p><b>{tall(C, 3)}.</b> There is only one payment, so the price cancels: C<sup>*</sup> = n(n + 1)/(1 + y)<sup>2</sup> = "
                    f"{n} × {n + 1}/{tall(1 + i, 3)}<sup>2</sup> = {tall(C, 3)}.</p>")
            steg = (f"<p><b>Step 1: only one payment.</b> The sum Σ t(t + 1) × CF<sub>t</sub>/(1 + y)<sup>t</sup> has one term: {n} × {n + 1} "
                    f"× the present value of the face value. That present value is the price, so it cancels against 1/P<sub>0</sub>.</p>"
                    f"<p><b>Step 2: the rest of the formula.</b> C<sup>*</sup> = {n} × {n + 1}/{tall(1 + i, 3)}<sup>2</sup> = {tall(n * (n + 1), 0)}/"
                    f"{tall((1 + i) ** 2, 4)} = {tall(C, 3)}.</p>")
            ned = _pv(100, i + 0.01, n) / _pv(100, i, n) - 1
            M = n / (1 + i)
        else:
            n = a
            c = r.choice([3, 4, 5, 6, 8, 10])
            T = range(1, n + 1)
            pv = {t: (c + (100 if t == n else 0)) / (1 + i) ** t for t in T}
            P = sum(pv.values())
            S2 = sum(t * (t + 1) * pv[t] for t in T)
            C = S2 / P / (1 + i) ** 2
            _summerer(pv.values(), P)
            _summerer([t * (t + 1) * pv[t] for t in T], S2)
            feller = [
                ("You left out the factor (1/(1 + y))<sup>2</sup>. The formula has it in addition to the discounting of the payments.", S2 / P),
                ("You used t squared. The formula has t(t + 1).", sum(t * t * pv[t] for t in T) / P / (1 + i) ** 2),
                ("You divided by the face value instead of the price.", S2 / 100 / (1 + i) ** 2),
                ("You looked at the last payment only. The coupons belong in the sum as well.", n * (n + 1) / (1 + i) ** 2),
                ("That is Σ t × present value divided by the price, the duration. Convexity multiplies by t(t + 1).",
                 sum(t * pv[t] for t in T) / P),
            ]
            q = (f"<p>{_en(n)} bond has a face value of NOK 100 and pays an annual coupon of {c}%. Its yield to maturity (YTM) is "
                 f"{pst(i, 1)}.</p><p>What is the convexity C<sup>*</sup> of the bond?</p>")
            ledd = " + ".join(f"{t * (t + 1)} × {tall(pv[t], 3)}" for t in T)
            kort = (f"<p><b>{tall(C, 3)}.</b> Price {tall(P, 3)}. Σ t(t + 1) × present value = {ledd} = {tall(S2, 3)}. "
                    f"C<sup>*</sup> = {tall(S2, 3)}/{tall(P, 3)}/{tall(1 + i, 3)}<sup>2</sup> = {tall(C, 3)}.</p>")
            steg = (f"<p><b>Step 1: present values.</b> {_og(tall(pv[t], 3) for t in T)}. The sum is the price, {tall(P, 3)}.</p>"
                    f"<p><b>Step 2: multiply by t(t + 1) and add up.</b> {ledd} = {tall(S2, 3)}.</p>"
                    f"<p><b>Step 3: divide by the price and by (1 + y)<sup>2</sup>.</b> {tall(S2, 3)}/{tall(P, 3)} = {tall(S2 / P, 3)}. Then "
                    f"{tall(S2 / P, 3)}/{tall(1 + i, 3)}<sup>2</sup> = {tall(C, 3)}.</p>")
            ned = sum((c + (100 if t == n else 0)) / (1 + i + 0.01) ** t for t in T) / P - 1
            M = sum(t * pv[t] for t in T) / P / (1 + i)
        full = (f"<p>Duration is the slope of the price curve. Convexity is how much the curve bends. The more it bends, the more the straight "
                f"duration line misses when yields move far.</p>{steg}"
                f"<p><b>First check:</b> let the yield rise by one percentage point. With modified duration {tall(M, 3)} the estimate is "
                f"−{tall(M, 3)} × 0.01 + ½ × {tall(C, 3)} × 0.01<sup>2</sup> = {_pst3(-M * 0.01 + 0.5 * C * 1e-4)}. Full repricing gives "
                f"{_pst3(ned)}. The convexity closes almost the whole gap.</p>"
                f"<p><b>Remember:</b> t(t + 1) in the sum, then divide by the price and by (1 + y)<sup>2</sup>.</p>")
        return sporsmal(q, _alt(r, C, lambda x: tall(x, 3), feller, fast=1), kort, full, hjelp=HJELP_KONV,
                        tall=tallsvar(rel=0.002, abs=0.0006))
    # Kursendringen med begge ledd
    dy = a * r.choice([0.01, 0.015, 0.02])
    i = r.choice([25, 30, 35, 40, 45, 50]) / 1000
    if form == "null":
        n = r.choice([8, 10, 12, 15, 20])
        P, D, C = _pv(100, i, n), float(n), n * (n + 1) / (1 + i) ** 2
        c = 0
        eks = _pv(100, i + dy, n) / P - 1
    else:
        n, c = r.choice([10, 15, 20, 25, 30]), r.choice([2, 3, 4, 5, 6])
        P, D, C = _obl(n, c, i)
        eks = _obl(n, c, i + dy)[0] / P - 1
        D, C, P = rund(D, 3), rund(C, 3), rund(P * 10, 3)
    M = D / (1 + i)
    if form == "gittmod":
        M = rund(M, 3)
    d1, d2 = -M * dy, 0.5 * C * dy ** 2
    x = d1 + d2
    kr_ = form == "gittmod"
    k = P if kr_ else 1.0
    feller = [
        ("You stopped at the duration part. For a shift this large the bend of the price curve matters.", d1 * k),
        ("You subtracted the convexity part. It is always added, because the bend works in your favour in both directions.", (d1 - d2) * k),
        ("You forgot the factor ½ in the convexity part.", (d1 + 2 * d2) * k),
    ]
    if form != "gittmod":
        feller.append(("You used the duration in years. The formula has the modified duration, so divide by 1 + y first.", -D * dy + d2))
    else:
        feller.append(("You divided the modified duration by 1 + y once more.", (d1 / (1 + i) + d2) * k))
    if form == "null":
        feller.append(("You left out the factor (1/(1 + y))<sup>2</sup> in the convexity.", d1 + 0.5 * n * (n + 1) * dy ** 2))
    opp = "rises" if dy > 0 else "falls"
    if form == "null":
        q = (f"<p>{_en(n)} zero-coupon bond has a yield to maturity (YTM) of {pst(i, 1)}. The yield {opp} by {_pp(dy)}.</p>"
             f"<p>What is the percentage change in the price when you use both duration and convexity? Use a minus sign for a fall.</p>")
        s1 = (f"<p><b>Step 1: duration and convexity of a zero.</b> D = {n}, so D<sup>*</sup> = {n}/{tall(1 + i, 3)} = {tall(M, 3)}. "
              f"C<sup>*</sup> = {n} × {n + 1}/{tall(1 + i, 3)}<sup>2</sup> = {tall(C, 3)}.</p>")
    elif form == "gitt":
        q = (f"<p>{_en(n)} bond with a coupon of {c}% has a yield to maturity (YTM) of {pst(i, 1)}. Its duration is {_aar(D)} and its convexity "
             f"C<sup>*</sup> is {tall(C, 3)}. The yield {opp} by {_pp(dy)}.</p><p>What is the percentage change in the price when you use both "
             f"duration and convexity? Use a minus sign for a fall.</p>")
        s1 = (f"<p><b>Step 1: modified duration.</b> The duration is in years, so divide by 1 + y: D<sup>*</sup> = {tall(D, 3)}/{tall(1 + i, 3)} = "
              f"{tall(M, 3)}.</p>")
    else:
        q = (f"<p>{_en(n)} bond with a coupon of {c}% costs {_nok(P)}. Its yield to maturity (YTM) is {pst(i, 1)}, its modified duration "
             f"{tall(M, 3)} and its convexity C<sup>*</sup> {tall(C, 3)}. The yield {opp} by {_pp(dy)}.</p><p>What is the change in the price, in "
             f"NOK, when you use both duration and convexity? Use a minus sign for a fall.</p>")
        s1 = "<p><b>Step 1: which duration?</b> The modified duration is given, so it goes straight into the formula. You do not need the YTM.</p>"
    dyv = "(" + tall(dy, 3) + ")" if dy < 0 else tall(dy, 3)
    fmt = _nok if kr_ else _pst3
    svar = x * k
    slutt = f" In NOK: {_pst3(x)} × {tall(P, 3)} = {tall(svar, 3)}." if kr_ else ""
    kort = (f"<p><b>{fmt(svar)}.</b> Duration part: −{tall(M, 3)} × {dyv} = {_pst3(d1)}. Convexity part: ½ × {tall(C, 3)} × {dyv}<sup>2</sup> = "
            f"{_pst3(d2)}. Together {_pst3(x)}.{slutt}</p>")
    _summerer([d1 * 100, d2 * 100], x * 100)
    full = (f"<p>The duration rule follows a straight line. The real price curve bends upwards, so the line always lies below it. The convexity "
            f"part measures the gap. It is tiny for small shifts and matters for large ones.</p>{s1}"
            f"<p><b>Step 2: the duration part.</b> −D<sup>*</sup> × Δy = −{tall(M, 3)} × {dyv} = {_pst3(d1)}.</p>"
            f"<p><b>Step 3: the convexity part.</b> ½ × C<sup>*</sup> × (Δy)<sup>2</sup> = ½ × {tall(C, 3)} × {dyv}<sup>2</sup> = {_pst3(d2)}.</p>"
            f"<p><b>Step 4: add them.</b> {_pst3(d1)} + {_pst3(d2)} = {_pst3(x)}.{slutt}</p>"
            f"<p><b>First check:</b> full repricing gives {_pst3(eks)}. Duration alone misses by {tall(abs(eks - d1) * 100, 3)} percentage points, "
            f"with convexity the miss is {tall(abs(eks - x) * 100, 3)}.</p>"
            f"<p><b>Remember:</b> minus for the duration part, plus for the convexity part, whichever way the yield moves.</p>")
    if kr_:
        return sporsmal(q, _alt(r, svar, fmt, feller, fast=2), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=0.02))
    return sporsmal(q, _alt(r, svar, fmt, feller, fast=2), kort, full, tall=tallsvar(**PST_TOL))


# ---------------------------------------------------------------------------
# durasjon-immun · immunisering med et par som koster null, i markedsverdi
# ---------------------------------------------------------------------------
@_fam("durasjon-immun",
      [("gitt", (1, 3), "a"), ("tab", (1, 2, 3), (1, 3), "a"), ("gitt", (2, 10), "b"), ("minus", (1, 5), "a"),
       ("tab", (1, 3, 5), (1, 5), "a"), ("gitt", (3, 7), "a"), ("tab", (2, 4, 6), (2, 6), "b"), ("minus", (2, 8), "b"),
       ("gitt", (2, 5), "a"), ("tab", (1, 2, 4), (1, 4), "b")],
      tittel="Immunise with a pair that costs nothing",
      hjelp=hjelp3(
          "This is about immunisation: making the duration of a portfolio zero, so that a small parallel shift no longer moves its "
          "value. You may not change the value of the portfolio.",
          "Put X into the bond with maturity a and −X into the bond with maturity b. The pair costs nothing, so V is unchanged. "
          "Set the duration to zero: V × D + X × a − X × b = 0. This gives X = V × D/(b − a). Not on the formula sheet.",
          "<p><b>Step 1: find V and D</b> of the portfolio you hold, if they are not given.</p>"
          "<p><b>Step 2: call the money in one bond X.</b> Then the other must get −X, because the value may not change.</p>"
          "<p><b>Step 3: write the new duration and set it to zero.</b> Each position counts with market value times duration.</p>"
          "<p><b>Step 4: solve for X</b> and check the sign.</p>"
          "<p><b>Watch out:</b> with a positive duration you buy the short maturity and short the long one. With a negative duration it is "
          "the other way round.</p>",
      ))
def _(r, form):
    form, arg, *rest = form
    if form == "tab":
        T, (a, b), spor = arg, *rest
        y = _kurve(r, max(T))
        MV = {t: 100 / (1 + y[t]) ** t for t in T}
        V, S = sum(MV.values()), sum(t * MV[t] for t in T)
        D = S / V
        _summerer(MV.values(), V)
        _summerer([t * MV[t] for t in T], S)
        mill = False
    else:
        (a, b), spor = arg, rest[0]
        V = float(r.choice([180, 240, 320, 360, 450, 540, 640]))
        D = r.randrange(130, 720, 1) / 100
        if form == "minus":
            D = -r.randrange(80, 390, 1) / 100
        S = V * D
        mill = True
    X = S / (b - a)                                       # i den korte løpetiden, −X i den lange
    fmt = _mnok if mill else _nok
    if abs(X) > 3 * V:
        raise Avvis("for store handler")
    tegn = 1 if spor == "a" else -1
    svar = tegn * X
    feller = [
        (("You traded the wrong way round. Buying the long maturity and shorting the short one makes the duration even longer."
          if D > 0 else
          "You traded the wrong way round. The duration is already negative. This makes it even more negative."), -svar),
        (f"You counted only the duration of the {b}-year bond. The {a}-year bond in the pair has a duration too. It must be in the "
         "equation.", tegn * S / b),
        ("You added the two maturities. One position is long and the other is short, so their durations pull in opposite directions.",
         tegn * S / (a + b)),
        ("You stopped at value times duration. That is what must be removed, not the size of the trade.", tegn * S),
        ("You used the value of the portfolio as the size of the trade. The size depends on the duration you must remove and on how far "
         "apart the two maturities are.", tegn * V),
    ]
    if form == "tab":
        feller.append(("You used the total face value instead of the market value of the portfolio.", tegn * 100 * len(T) * D / (b - a)))
        feller.append(("That is a face value. The question asks for the amount in market value.",
                       tegn * X * (1 + y[a if spor == "a" else b]) ** (a if spor == "a" else b)))
    denne, andre = (a, b) if spor == "a" else (b, a)
    paret = f"{a}-year and {b}-year zero-coupon bonds"
    sporsm = (f"<p>How much do you put into the {denne}-year bond, in {'NOK million of ' if mill else 'NOK of '}market value? Use a minus sign "
              f"if you go short.</p>")
    if form == "tab":
        q = (f"<p>You hold one zero-coupon bond of each maturity, each with a face value of NOK 100. The table shows today's yields.</p>"
             + _tab(T, _renter(T, y))
             + f"<p>You want to immunise the portfolio against a small parallel shift without changing its value. You trade only {paret}.</p>{sporsm}")
    else:
        fond = r.choice(FOND)
        q = (f"<p>{gen(fond)} bond portfolio is worth NOK {tall(V, 0)} million and has a duration of {tall(D, 2)} years. The fund wants to immunise it "
             f"against a small parallel shift without changing its value. It trades only {paret}.</p>"
             + sporsm.replace("do you put", "does it put").replace("if you go", "if it goes"))
    vt, dt = (tall(V, 0), tall(D, 2)) if mill else (tall(V, 3), tall(D, 3))
    dtp = "(" + dt + ")" if D < 0 else dt
    regel = f"{vt} × {dtp}/({b} − {a})"
    kjop, selg = (a, b) if X > 0 else (b, a)
    kort = (f"<p><b>{fmt(svar)}.</b> Put X into the {a}-year bond and −X into the {b}-year bond. V × D + {'' if a == 1 else str(a)}X − {b}X = 0 gives "
            f"X = {regel} = {tall(X, 3)}. So buy the {kjop}-year and short the {selg}-year.</p>")
    if form == "tab":
        ledd = " + ".join(f"{t} × {tall(MV[t], 3)}" if t > 1 else tall(MV[t], 3) for t in T)
        s1 = (f"<p><b>Step 1: value and duration today.</b> The bonds are worth {_og(tall(MV[t], 3) for t in T)}, in total {tall(V, 3)}. "
              f"D = ({ledd})/{tall(V, 3)} = {_aar(D)}. It is not zero, so the portfolio is not immune.</p>")
    else:
        s1 = (f"<p><b>Step 1: is it immune today?</b> No. The duration is {tall(D, 2)} years, not zero. "
              f"{'The portfolio loses when yields rise.' if D > 0 else 'The portfolio loses when yields fall.'}</p>")
    full = (f"<p>Immune means duration zero. You add two positions with opposite signs. Because they are equally large, the pair costs nothing "
            f"and the value of the portfolio stays the same. Because their maturities differ, the pair still changes the duration.</p>{s1}"
            f"<p><b>Step 2: name the unknown.</b> X goes into the {a}-year zero, with duration {a}. Then −X goes into the {b}-year zero, with "
            f"duration {b}.</p>"
            f"<p><b>Step 3: set the new duration to zero.</b> V × D + X × {a} − X × {b} = 0, so X = V × D/({b} − {a}) = {regel} = {tall(X, 3)}.</p>"
            f"<p><b>Step 4: read the sign.</b> X is {'positive: buy the short maturity and short the long one' if X > 0 else 'negative: short the short maturity and buy the long one, because the duration was negative'}. "
            f"The {denne}-year position is {fmt(svar)}, the {andre}-year position {fmt(-svar)}.</p>"
            f"<p><b>First check:</b> value times duration for the three parts is {tall(S, 3)}, {tall(X * a, 3)} and {tall(-X * b, 3)}. They add up to "
            f"zero, so the duration is zero. The two trades also add up to zero, so the value is unchanged.</p>"
            f"<p><b>Remember:</b> X = V × D/(b − a) in the short maturity, the same amount short in the long maturity. Not on the formula sheet.</p>")
    _summerer([S, X * a, -X * b], 0)
    return sporsmal(q, _alt(r, svar, fmt, feller, fast=2), kort, full,
                    tall=tallsvar(enhet="NOK million" if mill else "NOK", rel=0.002))


# ---------------------------------------------------------------------------
# durasjon-palydende · hele kjeden til samlet pålydende etter immuniseringen
# ---------------------------------------------------------------------------
@_fam("durasjon-palydende",
      [("tab", (1, 2, 3), (1, 3), "b"), ("tab", (1, 2, 3), (1, 2), "a"), ("gitt", (1, 2, 3, 4, 5), (2, 5), "b"),
       ("tab", (1, 2, 3), (1, 3), "a"), ("mill", (2, 5, 8), (2, 8), "b"), ("gitt", (1, 2, 3, 4), (1, 4), "b"),
       ("tab", (2, 3, 5), (2, 5), "a"), ("mill", (1, 3, 5), (1, 5), "a"), ("gitt", (1, 2, 3), (1, 2), "b"),
       ("tab", (1, 2, 4), (1, 4), "b")],
      tittel="Total face values after immunising",
      hjelp=hjelp3(
          "This is the full exam chain: immunise a portfolio at unchanged value, then state the total face value you end up with in one "
          "of the bonds.",
          "Trade in market value: X = V × D/(b − a) in the short maturity a and −X in the long maturity b. Face value of a trade = "
          "market value × (1 + y<sub>n</sub>)<sup>n</sup>. Total face value = what you already hold plus the trade. Not on the formula sheet.",
          "<p><b>Step 1: value and duration</b> of the portfolio, if they are not given.</p>"
          "<p><b>Step 2: the size of the trade.</b> Value times duration, divided by the gap between the two maturities.</p>"
          "<p><b>Step 3: turn market value into face value.</b> Multiply by 1 plus the yield, raised to the maturity of that bond.</p>"
          "<p><b>Step 4: add what you already hold</b> of the same bond. A short trade counts as minus.</p>"
          "<p><b>Watch out:</b> read whether the question asks for the trade alone or for the total position.</p>",
      ))
def _(r, form):
    form, T, (a, b), spor = form
    y = _kurve(r, max(T), lav=25 if form != "gitt" else 20)
    mill = form == "mill"
    if mill:
        F = dict(zip(T, r.sample([20, 30, 40, 50, 60, 80], len(T))))
    else:
        F = {t: 100 for t in T}
    MV = {t: F[t] / (1 + y[t]) ** t for t in T}
    V, S = sum(MV.values()), sum(t * MV[t] for t in T)
    D = S / V
    if form == "gitt":
        V, D = rund(V, 3), rund(D, 3)
        S = V * D
    else:
        _summerer(MV.values(), V)
        _summerer([t * MV[t] for t in T], S)
    X = S / (b - a)
    n = a if spor == "a" else b
    m = X if spor == "a" else -X                          # handelen i markedsverdi
    G = m * (1 + y[n]) ** n                               # handelen i pålydende
    tot = F[n] + G
    _summerer([F[n], G], tot)
    fmt = _mnok if mill else _nok
    feller = [
        ("That is the face value of the trade alone. You already hold some of this bond. The question asks for the total.", G),
        ("You added the trade in market value to a face value. Turn the trade into a face value first.", F[n] + m),
        ("You let the trade in this bond go the wrong way. " + ("With a positive duration you buy more of the short maturity." if spor == "a" else
         "With a positive duration you short the long maturity."), F[n] - G),
        ("You added up market values. The question asks for face values.", MV[n] + m),
        ("You divided by the interest factor. Going from market value today to face value at maturity means multiplying.", F[n] + m / (1 + y[n]) ** n),
        (f"You counted only the duration of the {b}-year bond when you found the size of the trade. The {a}-year bond has a duration too.",
         F[n] + (1 if spor == "a" else -1) * S / b * (1 + y[n]) ** n),
    ]
    if n > 1:
        feller.append(("You added interest for one year only. The bond grows for as many years as it has left to maturity.", F[n] + m * (1 + y[n])))
    bm = "buying more of" if spor == "a" else "buying"
    enhet = "NOK million" if mill else "NOK"
    handel = (f"You immunise the portfolio by buying the {a}-year bond and shorting the {b}-year bond for the same amount, so its value does "
              f"not change.")
    slutt = (f"<p>{handel}</p><p>What is your total face value in the {n}-year bond afterwards, in {enhet}? Use a minus sign if you end up "
             f"short.</p>")
    if mill:
        q = ("<p>You manage a portfolio of zero-coupon bonds. The table shows today's yields and what you hold.</p>"
             + _tab(T, _renter(T, y), ("Face value (NOK million)", {t: tall(F[t], 0) for t in T})) + slutt)
    elif form == "gitt":
        q = (f"<p>You hold one zero-coupon bond of each maturity, each with a face value of NOK 100. The table shows today's yields. The "
             f"portfolio is worth {_nok(V)} and has a duration of {_aar(D)}.</p>" + _tab(T, _renter(T, y)) + slutt)
    else:
        q = ("<p>You hold one zero-coupon bond of each maturity, each with a face value of NOK 100. The table shows today's yields.</p>"
             + _tab(T, _renter(T, y)) + slutt)
    potens = f"{'<sup>' + str(n) + '</sup>' if n > 1 else ''}"
    regel = f"{tall(V, 3)} × {tall(D, 3)}/({b} − {a})"
    totr = f"{tall(F[n], 0)} {'+' if G > 0 else '−'} {tall(abs(G), 3)}"
    kort = (f"<p><b>{fmt(tot)}.</b> X = {regel} = {tall(X, 3)} in market value. The {n}-year trade has a face value of {tall(m, 3)} × "
            f"{tall(1 + y[n], 3)}{potens} = {tall(G, 3)}. Total: {totr} = {tall(tot, 3)}.</p>")
    if form == "gitt":
        s1 = (f"<p><b>Step 1: value and duration.</b> They are given: V = {tall(V, 3)} and D = {tall(D, 3)}. The duration is not zero, so the "
              f"portfolio is not immune.</p>")
    else:
        ledd = " + ".join(f"{t} × {tall(MV[t], 3)}" if t > 1 else tall(MV[t], 3) for t in T)
        s1 = (f"<p><b>Step 1: value and duration.</b> The positions are worth {_og(tall(MV[t], 3) for t in T)}, in total V = {tall(V, 3)}. "
              f"D = ({ledd})/{tall(V, 3)} = {_aar(D)}. It is not zero, so the portfolio is not immune.</p>")
    o = b if spor == "a" else a
    Go = -m * (1 + y[o]) ** o
    full = (f"<p>The trade is decided in market value, because the pair must cost nothing. The question asks for face value, which is what the "
            f"bond pays at maturity. So there are two extra steps after you have found X: grow it to maturity and add what you already hold.</p>{s1}"
            f"<p><b>Step 2: the size of the trade.</b> X in the {a}-year and −X in the {b}-year bond: V × D + X × {a} − X × {b} = 0. "
            f"X = {regel} = {tall(X, 3)}.</p>"
            f"<p><b>Step 3: from market value to face value.</b> The {n}-year trade is {tall(m, 3)} today. At maturity it is {tall(m, 3)} × "
            f"{tall(1 + y[n], 3)}{potens} = {tall(G, 3)}.</p>"
            f"<p><b>Step 4: add what you hold.</b> {totr} = {fmt(tot)}.</p>"
            f"<p><b>First check:</b> do the same for the {o}-year bond: {tall(F[o], 0)} {'+' if Go > 0 else '−'} {tall(abs(Go), 3)} = {tall(F[o] + Go, 3)}. "
            f"Price all positions again and you get {tall(sum(((F[t] + (G if t == n else Go if t == o else 0)) / (1 + y[t]) ** t) for t in T), 3)}, "
            f"the same value as before.</p>"
            f"<p><b>Remember:</b> market value for the hedge, face value for the answer. Always look for the word total.</p>")
    return sporsmal(q, _alt(r, tot, fmt, feller, fast=1, forst=1, avst=0.02), kort, full,
                    tall=tallsvar(enhet=enhet, rel=0.002, abs=0.05 if not mill else 0.02))


# ---------------------------------------------------------------------------
# durasjon-topapir · måldurasjon med to papirer
# ---------------------------------------------------------------------------
VEKT_TOL = dict(enhet="%", skala=100, rel=0.002, abs=0.051)

HJELP_GJELD = hjelp3(
    "This is about matching a future payment: hold two bonds that together have the same present value and the same duration as what "
    "you must pay.",
    "Present value of the payment: amount/(1 + y<sub>T</sub>)<sup>T</sup>. Its duration is T, because it comes once. The share in the "
    "short bond a is (b − T)/(b − a) and the rest goes into the long bond b. Not on the formula sheet.",
    "<p><b>Step 1: find the present value of the payment</b> with the yield for its own year. That is how much money you need today.</p>"
    "<p><b>Step 2: find the duration you need.</b> It equals the time until you must pay.</p>"
    "<p><b>Step 3: find the two shares</b> so that the weighted average of the two maturities hits that duration.</p>"
    "<p><b>Step 4: turn the share into money.</b> If the question asks for face value, grow the amount to maturity.</p>"
    "<p><b>Watch out:</b> split the present value, not the amount you must pay.</p>")


@_fam("durasjon-topapir",
      [("vekt", "a"), ("belop", "b"), ("gjeld", "a"), ("null", "a"), ("fond", "b"), ("utenfor", "a"), ("gjeldFV", "b"), ("vekt", "b")],
      tittel="Hit a target duration with two bonds",
      hjelp=hjelp3(
          "This is about mixing two bonds so that the portfolio gets exactly the duration you want.",
          "The duration of the mix is w<sub>1</sub> × D<sub>1</sub> + (1 − w<sub>1</sub>) × D<sub>2</sub>. Set it equal to the target T: "
          "w<sub>1</sub> = (D<sub>2</sub> − T)/(D<sub>2</sub> − D<sub>1</sub>). Not on the formula sheet. The duration of a zero-coupon bond "
          "is its maturity.",
          "<p><b>Step 1: write down the two durations</b> and the target.</p>"
          "<p><b>Step 2: call the share in the first bond w.</b> The other bond gets 1 − w.</p>"
          "<p><b>Step 3: set the weighted average equal to the target</b> and solve for w.</p>"
          "<p><b>Watch out:</b> a target outside the two durations means that one share is negative. You short that bond. The other share "
          "is above 100%.</p>",
      ))
def _(r, form):
    form, spor = form
    hjelp = None
    a, b = r.choice([(1, 5), (2, 7), (2, 10), (3, 8), (3, 10), (1, 6), (2, 6), (4, 10)])
    Da, Db = float(a), float(b)
    navn = {"a": f"the {a}-year bond", "b": f"the {b}-year bond"}
    if form == "fond":
        Da, Db = r.randrange(140, 320, 1) / 100, r.randrange(640, 980, 1) / 100
        navn = {"a": "the short fund", "b": "the long fund"}
    if form == "null":
        T = 0.0
    elif form == "utenfor":
        T = float(b + r.choice([2, 3, 4]))
    elif form in ("gjeld", "gjeldFV"):
        T = float(r.randrange(a + 1, b))
    else:
        T = r.randrange(int(Da * 2) + 2, int(Db * 2) - 1) / 2
        if abs(T - (Da + Db) / 2) < 0.4:
            raise Avvis("midt mellom")
    wa, wb = (Db - T) / (Db - Da), (T - Da) / (Db - Da)
    w, u = (wa, wb) if spor == "a" else (wb, wa)
    if abs(abs(w) - 1) < 0.02:
        raise Avvis("vekten er 100 %")
    d = Da if spor == "a" else Db
    M, G, y = 1.0, None, None
    if form in ("belop", "fond"):
        M = float(r.choice([240, 320, 450, 480, 560, 640, 750]))
    if form in ("gjeld", "gjeldFV"):
        hjelp = HJELP_GJELD
        G = float(r.choice([150, 200, 250, 300, 400, 500, 600]))
        y = _kurve(r, b)
        T = int(T)
        M = G / (1 + y[T]) ** T
    vekst = (1 + y[b]) ** b if form == "gjeldFV" else 1.0
    svar = M * w * vekst
    tt, dat, dbt = (tall(x, 0 if abs(x - round(x)) < 1e-9 else 1 if abs(x * 10 - round(x * 10)) < 1e-9 else 2) for x in (float(T), Da, Db))
    begge = f"{a}-year and {b}-year zero-coupon bonds"
    feller = [(f"That belongs to the other one: it is {'the share in' if M == 1 else 'what goes into'} {navn['b' if spor == 'a' else 'a']}. The bond with a duration closest to the target must "
               f"weigh the most.", M * u * vekst)]
    feller.append((("You divided the target by the long duration. That treats the short one as if its duration were zero."
                    if spor == "b" else
                    "You gave the long one a share of target divided by long duration. That treats the short one as if its duration were zero."),
                   M * (T / Db if spor == "b" else 1 - T / Db) * vekst))
    feller.append(("You split the money equally. That gives the average of the two durations, not the target.", M * 0.5 * vekst))
    feller.append(("You weighted the two by their durations. Set the weighted average equal to the target instead.", M * d / (Da + Db) * vekst))
    if form == "utenfor":
        feller[0] = ("You dropped the minus sign. The target lies beyond the longest bond, so you must short the short one to pay for more of the long one.", -w)
        feller.append((f"That is the share in {navn['b']}. The question asks about {navn['a']}.", u))
        feller[1] = ("You compared the target with the long duration only. Both durations must be in the equation.", 1 - T / Db)
    if form == "null":
        feller = [(f"That is the share in {navn['b']}. A duration of zero needs a long position in the short bond and a short position in the long one.", u),
                  ("You left out what the short position in the long bond pays for. The two shares must add up to 100%, so this one is above 100%.", 1.0),
                  ("You forgot that one position is short. Both shares are positive here, so the duration cannot be zero.", Db / (Da + Db)),
                  ("You gave the weight that belongs to the gap between the durations, not to the short bond.", Da / (Db - Da))]
        feller = [f for f in feller if f[1] is not None]
    if form in ("gjeld", "gjeldFV"):
        feller.insert(0, ("You split the amount you must pay later. What you need today is its present value.", G * w * vekst))
    if form == "gjeldFV":
        feller.insert(0, ("That is the market value of the position. The question asks for face value, so grow it to maturity.", M * w))
    if form == "vekt" or form in ("null", "utenfor"):
        fmt, tol = _pst3, tallsvar(**VEKT_TOL)
    else:
        fmt, tol = _mnok, tallsvar(enhet="NOK million", rel=0.002)
    fond = r.choice(FOND)
    if form == "vekt":
        q = (f"<p>{fond} wants a bond portfolio with a duration of {tt} years. It uses only {begge}.</p>"
             f"<p>What share of the money goes into {navn[spor]}?</p>")
    elif form == "belop":
        q = (f"<p>{fond} invests NOK {tall(M, 0)} million in {begge}. The portfolio must have a duration of {tt} years.</p>"
             f"<p>How much goes into {navn[spor]}, in NOK million?</p>")
    elif form == "fond":
        q = (f"<p>{fond} has NOK {tall(M, 0)} million to invest. It can choose between a short bond fund with a duration of {dat} years and a long bond "
             f"fund with a duration of {dbt} years. The target duration is {tt} years.</p><p>How much goes into {navn[spor]}, in NOK million?</p>")
    elif form == "null":
        q = (f"<p>You want a bond portfolio with a positive value and a duration of zero. You use only {begge}. Short positions are "
             f"allowed.</p><p>What is the weight of {navn[spor]}, in percent of the portfolio value?</p>")
    elif form == "utenfor":
        q = (f"<p>You expect yields to fall and want a duration of {tt} years. You use only {begge}. Short positions are allowed.</p>"
             f"<p>What is the weight of {navn[spor]}, in percent of the portfolio value? Use a minus sign if you go short.</p>")
    else:
        q = (f"<p>{fond} must pay NOK {tall(G, 0)} million in {T} years. It wants to hold bonds with the same present value and the same duration as "
             f"this payment. It uses only {begge}. The table shows today's yields.</p>"
             + _tab(tuple(sorted({a, T, b})), _renter(sorted({a, T, b}), y))
             + (f"<p>How much does it put into {navn[spor]} today, in NOK million of market value?</p>" if form == "gjeld" else
                f"<p>What total face value of {navn[spor]} does it buy, in NOK million?</p>"))
    teller = (f"({dbt} − {tt})" if spor == "a" else f"({tt} − {dat})")
    brk = f"{teller}/({dbt} − {dat})"
    penger_ = form in ("belop", "fond", "gjeld", "gjeldFV")
    slutt = ""
    if penger_:
        slutt = f" {tall(M, 3 if G else 0)} × {brk} = {tall(M * w, 3)}."
        if form == "gjeldFV":
            slutt += f" Face value: {tall(M * w, 3)} × {tall(1 + y[b], 3)}<sup>{b}</sup> = {tall(svar, 3)}."
        if abs(rund(M, 3) * rund(w, 3) - M * w) > 0.0015 * M * abs(w):
            raise Avvis("avrundingen til tre desimaler synes")
    kort = (f"<p><b>{fmt(svar)}.</b> " + (f"Present value of the payment: {tall(G, 0)}/{tall(1 + y[T], 3)}<sup>{T}</sup> = {tall(M, 3)}. " if G else "")
            + f"The share in {navn[spor]} is {brk} = {tall(w, 4)}." + slutt + "</p>")
    s0 = ""
    if G:
        s0 = (f"<p><b>Step 1: what you need today.</b> The payment of {tall(G, 0)} is worth {tall(G, 0)}/{tall(1 + y[T], 3)}<sup>{T}</sup> = {tall(M, 3)} "
              f"today. It comes once, so its duration is {T} years.</p>")
    nr = 2 if G else 1
    hvor = ("The target lies outside the two durations, so one share is negative." if not Da < T < Db else
            f"The target lies between the two durations, so both shares are positive.")
    full = (f"<p>The duration of a portfolio is the weighted average of the durations in it, with market values as weights. With two bonds there is "
            f"exactly one mix that hits the target.</p>{s0}"
            f"<p><b>Step {nr}: write the duration of the mix.</b> With w in {navn['a']} and 1 − w in {navn['b']}: w × {dat} + (1 − w) × {dbt} = {tt}. {hvor}</p>"
            f"<p><b>Step {nr + 1}: solve.</b> w = ({dbt} − {tt})/({dbt} − {dat}) = {tall(wa, 4)}. The rest, {tall(wb, 4)}, goes into {navn['b']}.</p>"
            + (f"<p><b>Step {nr + 2}: turn the share into money.</b>{slutt}</p>" if penger_ else "")
            + f"<p><b>First check:</b> {tall(wa, 4)} × {dat} + {'(' + tall(wb, 4) + ')' if wb < 0 else tall(wb, 4)} × {dbt} = {tall(wa * Da + wb * Db, 3)}. That is the "
            f"target.</p><p><b>Remember:</b> the share in one bond is the distance from the target to the other bond, divided by the distance between the two.</p>")
    return sporsmal(q, _alt(r, svar, fmt, feller, fast=2 if form == "gjeldFV" else 1), kort, full, hjelp=hjelp, tall=tol)


# ---------------------------------------------------------------------------
# durasjon-maal · måldurasjon, også når verdien endres
# ---------------------------------------------------------------------------
def _ledd(k, navn="X"):
    """Leddet k × X i en likning: «X», «3X»."""
    return navn if k == 1 else f"{k}{navn}"


@_fam("durasjon-maal",
      [("uendret", 1, "a"), ("inn", 0, "a"), ("ut", 1, "b"), ("tab", 1, "a"), ("inn", 1, "b"), ("ut", 0, "a"), ("inn", -1, "a"),
       ("tab", 0, "b")],
      tittel="New duration and new value",
      hjelp=hjelp3(
          "This is about changing two things at once: the value of the portfolio and its duration. You trade two zero-coupon bonds.",
          "Let X go into the short bond a. If the value changes by ΔV, then ΔV − X goes into the long bond b. Set value times duration "
          "equal to the target T: V × D + X × a + (ΔV − X) × b = T × (V + ΔV). Not on the formula sheet.",
          "<p><b>Step 1: find the new value</b> of the portfolio, V + ΔV. A withdrawal makes ΔV negative.</p>"
          "<p><b>Step 2: name the trades.</b> X in the short bond. The long bond gets the rest, so that the two together equal ΔV.</p>"
          "<p><b>Step 3: write the equation.</b> Old value times duration plus the two trades times their maturities equals the target "
          "times the new value.</p>"
          "<p><b>Step 4: solve for X.</b> If the question is about the long bond, use ΔV − X.</p>"
          "<p><b>Watch out:</b> the old bonds keep their value times duration. The target applies to the new value.</p>",
      ))
def _(r, form):
    form, mt, spor = form
    a, b = r.choice([(1, 5), (2, 6), (1, 4), (2, 8), (3, 7), (1, 3), (2, 5)])
    mill, tabell = True, ""
    if form == "tab":
        T3 = tuple(sorted(r.sample([1, 2, 3, 4, 5, 6], 3)))
        y = _kurve(r, 6)
        F0 = dict(zip(T3, [r.choice([40, 60, 80, 100]), r.choice([30, 50, 70, 90]), -r.choice([10, 20, 30, 40])]))
        MV = {t: F0[t] / (1 + y[t]) ** t for t in T3}
        V, S = sum(MV.values()), sum(t * MV[t] for t in T3)
        D = S / V
        _summerer(MV.values(), V)
        _summerer([t * MV[t] for t in T3], S)
        tabell = _tab(T3, _renter(T3, y), ("Face value (NOK million)", {t: tall(F0[t], 0) for t in T3}))
        ny = float(round(V / 10) * 10 + r.choice([-20, 20, 30]))
        dV = ny - V
        if V < 60 or not 0.4 < D < 4 or ny < 40:
            raise Avvis("for liten eller for skjev portefølje")
    else:
        V = float(r.choice([180, 240, 300, 360, 420, 480]))
        D = r.randrange(24, 72, 1) / 10
        S = V * D
        dV = 0.0 if form == "uendret" else float(r.choice([40, 60, 80, 100, 120])) * (1 if form == "inn" else -1)
        ny = V + dV
    mal = 0.0 if mt == 0 else (-r.choice([1, 1.5, 2]) if mt < 0 else r.choice([1, 1.5, 2, 2.5, 3, 4, 5]))
    if abs(mal - D) < 0.8:
        raise Avvis("målet er nesten lik dagens durasjon")
    X = (S + dV * b - mal * ny) / (b - a)
    Z = dV - X
    svar, andre = (X, Z) if spor == "a" else (Z, X)
    if max(abs(X), abs(Z)) > 2.6 * ny or min(abs(X), abs(Z)) < 8:
        raise Avvis("urimelige handler")
    fra = lambda x: x if spor == "a" else dV - x           # svaret når X ble x
    feller = []
    if form == "uendret":
        feller += [
            ("You immunised the portfolio. The target is not zero here, so only the gap between today's duration and the target must be removed.",
             (1 if spor == "a" else -1) * S / (b - a)),
            ("You traded the wrong way round. That makes the duration longer instead of shorter." if D > mal else
             "You traded the wrong way round. That makes the duration shorter instead of longer.", -svar),
            (f"You counted only the duration of the {b}-year bond. The {a}-year bond in the pair has a duration too. It must be in the equation.",
             (1 if spor == "a" else -1) * V * (D - mal) / b),
            ("You added the two maturities. One trade is long and the other is short, so their durations pull in opposite directions.",
             (1 if spor == "a" else -1) * V * (D - mal) / (a + b)),
            ("You used the target alone. What you must remove is today's duration minus the target.",
             (1 if spor == "a" else -1) * V * mal / (b - a)),
        ]
    else:
        X0 = V * (D - mal) / (b - a)
        feller += [
            ("You used the formula for an unchanged value. Here the value changes too, so the two trades must add up to that change.",
             X0 if spor == "a" else -X0),
            (f"That is what goes into the {b if spor == 'a' else a}-year bond. The question asks about the {a if spor == 'a' else b}-year bond.", andre),
            ("You let the old bonds grow with the portfolio. They still have their old value times duration. Only the trades are new.",
             fra((ny * D + dV * b - mal * ny) / (b - a))),
            ("You added the two maturities. The rest of the money goes into the long bond, so the equation divides by the difference.",
             fra((S + dV * b - mal * ny) / (b + a))),
        ]
        if mal:
            feller.insert(1, ("You applied the target to the old value. The new portfolio is the one that must have the target duration.",
                              fra((S + dV * b - mal * V) / (b - a))))
            feller.append(("You made the duration zero. The target is another one here.", fra((S + dV * b) / (b - a))))
        else:
            feller.append(("You left the change in value out of the equation. The long bond gets ΔV − X, not −X.", fra(S / (b - a)) if spor == "b" else None))
    denne, den2 = (a, b) if spor == "a" else (b, a)
    mtxt = tall(mal, 0 if abs(mal - round(mal)) < 1e-9 else 1)
    sporsm = (f"<p>How much goes into the {denne}-year bond, in NOK million of market value? Use a minus sign for a short position.</p>")
    paret = f"{a}-year and {b}-year zero-coupon bonds"
    fond = r.choice(FOND)
    maltekst = "a duration of zero" if mal == 0 else f"a duration of {mtxt} year{'' if mal == 1 else 's'}"
    mny = "0" if mal == 0 else f"{mtxt} × {tall(ny, 0)}"                # målet × ny verdi, slik det står i likningen
    mminus = "" if mal == 0 else (f" + {tall(-mal, 0 if abs(mal - round(mal)) < 1e-9 else 1)} × {tall(ny, 0)}" if mal < 0 else f" − {mny}")
    if form == "tab":
        q = (f"<p>{fond} holds zero-coupon bonds. The table shows today's yields and the positions. A minus sign means a short position.</p>{tabell}"
             f"<p>The fund wants a new portfolio value of NOK {tall(ny, 0)} million and {maltekst}. It keeps what it has and trades only {paret}.</p>{sporsm}")
    elif form == "uendret":
        q = (f"<p>{gen(fond)} bond portfolio is worth NOK {tall(V, 0)} million and has a duration of {tall(D, 1)} years. The fund wants {maltekst} "
             f"and an unchanged value. It trades only {paret}.</p>{sporsm}")
    else:
        hva = (f"receives NOK {tall(dV, 0)} million in new money and invests all of it" if dV > 0 else
               f"must pay out NOK {tall(-dV, 0)} million and raises the money in the bond market")
        q = (f"<p>{gen(fond)} bond portfolio is worth NOK {tall(V, 0)} million and has a duration of {tall(D, 1)} years. The fund {hva}. Afterwards the "
             f"portfolio must have {maltekst}. The fund keeps what it has and trades only {paret}.</p>{sporsm}")
    dd = 3 if form == "tab" else 0
    Vt, dVt, nyt, St = tall(V, dd), tall(dV, dd), tall(ny, 0), tall(S, 3)
    hoyre = S + dV * b - mal * ny
    fmt = _mnok
    pm = lambda x, d=3: ("+ " if x >= 0 else "− ") + tall(abs(x), d)
    if form == "uendret":
        likn = f"{Vt} × ({tall(D, 1)} − {mtxt})/({b} − {a})"
        kort = (f"<p><b>{fmt(svar)}.</b> Put X into the {a}-year bond and −X into the {b}-year bond. X = V × (D − T)/(b − a) = {likn} = {tall(X, 3)}"
                + ("" if spor == "a" else f", so the {b}-year bond gets {tall(Z, 3)}") + ".</p>")
        steg = (f"<p><b>Step 1: the value stays the same.</b> Then the two trades must cancel out: X in the {a}-year and −X in the {b}-year bond.</p>"
                f"<p><b>Step 2: write the equation.</b> {Vt} × {tall(D, 1)} + X × {a} − X × {b} = {mtxt} × {Vt}.</p>"
                f"<p><b>Step 3: solve.</b> X = {likn} = {tall(X, 3)}. The {a}-year bond gets {fmt(X)}, the {b}-year bond {fmt(Z)}.</p>")
    else:
        forst = ""
        if form == "tab":
            ledd = " + ".join((f"{t} × " if t > 1 else "") + (f"({tall(MV[t], 3)})" if MV[t] < 0 else tall(MV[t], 3)) for t in T3)
            forst = (f" The positions are worth {_og(tall(MV[t], 3) for t in T3)}, so V = {Vt} and V × D = {ledd} = {St}.")
        likn = f"{St} + {_ledd(a)} + ({dVt} − X) × {b} = {mny}"
        kort = (f"<p><b>{fmt(svar)}.</b>{' V = ' + Vt + ' and V × D = ' + St + '.' if form == 'tab' else ''} X in the {a}-year and {dVt} − X in the {b}-year "
                f"bond: {likn} gives X = {tall(X, 3)}" + ("" if spor == "a" else f". The {b}-year bond gets {dVt} − X = {tall(Z, 3)}") + ".</p>")
        steg = (f"<p><b>Step 1: old and new value.</b>{forst} The new value is {nyt}, so the trades must add up to ΔV = {dVt}.</p>"
                f"<p><b>Step 2: name the trades.</b> X goes into the {a}-year bond. The rest, {dVt} − X, goes into the {b}-year bond.</p>"
                f"<p><b>Step 3: write the equation.</b> Value times duration must be the target times the new value: {likn}.</p>"
                f"<p><b>Step 4: solve.</b> {tall(b - a, 0) + 'X' if b - a > 1 else 'X'} = {St} {pm(dV * b)}{mminus} = {tall(hoyre, 3)}, so X = {tall(X, 3)}. "
                f"The {b}-year bond gets {dVt} − {'(' + tall(X, 3) + ')' if X < 0 else tall(X, 3)} = {tall(Z, 3)}.</p>")
        _summerer([dV, -X], Z)
    ny_S = S + X * a + Z * b
    full = (f"<p>Value times duration adds up across positions. So you can keep the old bonds as one block and find the two trades that bring the total to "
            f"the target.</p>{steg}"
            f"<p><b>First check:</b> the new value is {Vt} {pm(X)} {pm(Z)} = {tall(V + X + Z, 0)}. Value times duration is {St} {pm(X * a)} {pm(Z * b)} = "
            f"{tall(ny_S, 3)}. Divided by {nyt} this gives {tall(ny_S / ny, 3)}, the target.</p>"
            f"<p><b>Remember:</b> two conditions, two trades. The trades add up to the change in value. Value times duration adds up to the target.</p>")
    _summerer([S, X * a, Z * b], ny_S)
    return sporsmal(q, _alt(r, svar, fmt, feller, fast=1), kort, full, tall=tallsvar(enhet="NOK million", rel=0.002, abs=0.02))


# ---------------------------------------------------------------------------
# durasjon-aar · ett år senere, eller etter et skift: er porteføljen fortsatt immun?
# ---------------------------------------------------------------------------
HJELP_SKIFT = hjelp3(
    "This is about how long a hedge lasts. The portfolio has a duration of zero today. Then all yields move. The market values move with them.",
    "Price every position again with the new yields. Then D = Σ (market value/V) × maturity, with minus on the short positions. The "
    "maturities are the same, because no time has passed.",
    "<p><b>Step 1: find the new yields.</b> Add the shift to every yield in the table.</p>"
    "<p><b>Step 2: price every position again.</b> The face values are the same.</p>"
    "<p><b>Step 3: add up</b> the values. Then add up value times maturity.</p>"
    "<p><b>Step 4: divide</b> the second sum by the first.</p>"
    "<p><b>Watch out:</b> the answer is small but it is not zero. Keep three decimals in the market values.</p>")
HJELP_AARV = hjelp3(
    "This is about what the portfolio looks like one year from now, when nobody has traded and the yield curve is the same.",
    "Every bond has one year less to run. A bond with n years to maturity today is priced as an (n − 1)-year bond next year: face "
    "value/(1 + y<sub>n−1</sub>)<sup>n−1</sup>. The value is the sum, with minus on the short positions.",
    "<p><b>Step 1: remove what has matured.</b> The question says what happened to that money.</p>"
    "<p><b>Step 2: take one year off every other maturity.</b> The face values are the same.</p>"
    "<p><b>Step 3: price again</b> with the yield for the new maturity.</p>"
    "<p><b>Watch out:</b> move one column to the left in the yield table for every bond.</p>")


def _immuniser(F0, y, a, b):
    """Samlet pålydende, avrundet til tre desimaler, etter et par i a og b som koster null og gir durasjon null."""
    S = sum(t * f / (1 + y[t]) ** t for t, f in F0.items())
    X = S / (b - a)
    F1 = dict(F0)
    F1[a] = F1.get(a, 0.0) + X * (1 + y[a]) ** a
    F1[b] = F1.get(b, 0.0) - X * (1 + y[b]) ** b
    return {t: rund(f, 3) for t, f in sorted(F1.items())}


@_fam("durasjon-aar",
      [("D", (1, 2, 3), (1, 3)), ("D", (1, 2, 3, 4, 5), (2, 5)), ("V", (1, 2, 3), (1, 3)), ("D", (1, 2, 3), (1, 2)),
       ("skift", (1, 2, 3), (1, 3)), ("kupong", 3, (1, 5)), ("D", (1, 2, 3, 4), (1, 4)), ("endring", (1, 2, 3), (1, 2)),
       ("D", (2, 3, 5), (2, 5)), ("V", (1, 2, 3, 4, 5), (2, 5))],
      tittel="Is the portfolio still immune one year later?",
      hjelp=hjelp3(
          "This is about what happens to an immune portfolio when one year passes and nobody trades. You must find its duration again.",
          "Every bond has one year less to run, so price it with the yield for its new maturity. Then D = Σ (market value/V) × years left, "
          "with minus on the short positions. V is the sum of the market values and may be negative.",
          "<p><b>Step 1: remove the bonds that have matured.</b> The money from them has left the portfolio.</p>"
          "<p><b>Step 2: take one year off every other maturity.</b> The face values do not change.</p>"
          "<p><b>Step 3: price again</b> with the yield for the new maturity. Move one column to the left in the table.</p>"
          "<p><b>Step 4: find V and D</b> in the usual way.</p>"
          "<p><b>Watch out:</b> when V is negative, dividing by it turns the sign.</p>",
      ))
def _(r, form):
    form, T, (a, b) = form
    N = b if form == "kupong" else max(T)
    y = _kurve(r, N)
    mill = r.random() < 0.35 and form not in ("kupong", "endring")
    kup = None
    if form == "kupong":
        n, c = T, r.choice([4, 5, 6, 7, 8])
        kup = {t: 10.0 * c + (1000 if t == n else 0) for t in range(1, n + 1)}
        S = sum(t * f / (1 + y[t]) ** t for t, f in kup.items())
        X = S / (b - a)
        nul = {a: rund(X * (1 + y[a]) ** a, 3), b: rund(-X * (1 + y[b]) ** b, 3)}
        CF = {t: kup.get(t, 0.0) + nul.get(t, 0.0) for t in sorted(set(kup) | set(nul))}
    else:
        F0 = {t: float(v) for t, v in zip(T, r.sample([20, 30, 40, 50, 60, 80], len(T)))} if mill else {t: 100.0 for t in T}
        CF = _immuniser(F0, y, a, b)
    pv0 = {t: f / (1 + y[t]) ** t for t, f in CF.items()}
    V0 = sum(pv0.values())
    dy = 0.0
    if form == "skift":
        dy = r.choice([0.005, 0.0075, 0.01, -0.005, -0.0075, -0.01])
        rest = dict(CF)                                   # løpetidene er de samme
        ny = {t: f / (1 + y[t] + dy) ** t for t, f in rest.items()}
        liv = {t: t for t in rest}
    else:
        rest = {t: f for t, f in CF.items() if t > 1}
        ny = {t: f / (1 + y[t - 1]) ** (t - 1) for t, f in rest.items()}
        liv = {t: t - 1 for t in rest}
    V, S = sum(ny.values()), sum(liv[t] * ny[t] for t in rest)
    D = S / V
    _summerer(ny.values(), V)
    _summerer([liv[t] * ny[t] for t in rest], S)
    if form != "skift" and (abs(V) < 0.15 * abs(V0) or not 0.25 < abs(D) < 7):
        raise Avvis("verdien er nær null")
    if form == "skift" and not 0.006 < abs(D) < 0.2:
        raise Avvis("for liten endring")
    snitt = lambda verdi, tid: sum(tid[t] * verdi[t] for t in verdi) / sum(verdi.values())
    gml = {t: pv0[t] for t in rest}
    penger_ = CF.get(1, 0.0)
    glemt = {t: abs(v) for t, v in ny.items()}
    hjelp = None
    if form in ("D", "kupong"):
        svar, fmt, tol = D, _aar, tallsvar(**AAR_TOL)
        feller = [
            ("You assumed that the portfolio stays immune. Every bond has one year less to run" + (" and the 1-year bond is gone" if penger_ else "") +
             ", so the long and short positions no longer balance.", 0.0),
            ("You took one year off the old duration of zero. The weights change as well, so you must price the positions again.", -1.0),
            (("You divided by the value without its minus sign. The portfolio is worth less than zero. That turns the sign of the duration."
              if V < 0 else "You lost a minus sign. The short position outweighs the long ones when you multiply by the maturities."), -D),
            ("You removed the bond that matured but kept the old maturities and values for the rest.", snitt(gml, {t: t for t in gml}) if penger_ else None),
            ("You kept the money from the bonds that matured in the value. It has left the portfolio.", S / (V + penger_) if penger_ else None),
            ("You counted the short position as if you owned the bond. A short position gets a minus sign, both in the value and in the sum.",
             snitt(glemt, liv)),
        ]
    elif form == "V":
        hjelp = HJELP_AARV
        svar, fmt, tol = V, (_mnok if mill else _nok), tallsvar(enhet="NOK million" if mill else "NOK", rel=0.002)
        feller = [
            ("That is the value today. One year later " + ("the 1-year bond is gone and " if penger_ else "") + "every other bond has one year less to run.", V0),
            ("You kept the money from the bond that matured. The question says that it has left the portfolio.", V + penger_ if penger_ else None),
            ("You removed the bond that matured but priced the others with their old maturities.", sum(gml.values())),
            ("You priced the short position as if you owned the bond. A short position has a negative value.", sum(glemt.values())),
            ("You priced each bond with the yield for its old maturity. Use the yield for the years it has left.",
             sum(f / (1 + y[t]) ** (t - 1) for t, f in rest.items())),
            ("You added up face values. The bonds that are left must be discounted.", sum(rest.values())),
        ]
    elif form == "endring":
        skift = r.choice([0.005, 0.01, -0.005, -0.01])
        etter = {t: f / (1 + y[t - 1] + skift) ** (t - 1) for t, f in rest.items()}
        V2 = sum(etter.values())
        svar, fmt = V2 - V, _nok
        tol = tallsvar(enhet="NOK", rel=0.002, abs=0.004)
        _summerer(etter.values(), V2)
        _summerer([V2, -V], V2 - V)
        feller = [
            ("You assumed that the portfolio is still immune. It was immune one year ago, but its duration is no longer zero.", 0.0),
            ("You read only the sign of the duration. The value of the portfolio is negative. That sign counts too: what you owe loses "
             "value when yields rise. That is your gain.", -svar),
            ("You counted the short position as if you owned the bond.", sum(abs(etter[t]) - abs(ny[t]) for t in rest)),
            ("You priced the bonds with their old maturities.", sum(f / (1 + y[t] + skift) ** t - f / (1 + y[t]) ** t for t, f in rest.items())),
            ("You looked at the short position only. The bond you own moves too. It moves the other way.",
             sum(etter[t] - ny[t] for t in rest if rest[t] < 0)),
        ]
    else:
        hjelp = HJELP_SKIFT
        svar, fmt, tol = D, _aar, tallsvar(**AAR_TOL)
        bare1 = {t: f / (1 + y[t] + (dy if t == 1 else 0)) ** t for t, f in CF.items()}
        ett = {t: f / (1 + y[t - 1] + dy) ** (t - 1) for t, f in CF.items() if t > 1}
        motsatt = {t: f / (1 + y[t] - dy) ** t for t, f in CF.items()}
        feller = [
            ("You assumed that the duration stays at zero. The shift changes the market values by different percentages, so the weights change.", 0.0),
            ("You moved the yields in the wrong direction.", snitt(motsatt, {t: t for t in motsatt})),
            ("You let one year pass as well. The shift happens today, so all maturities are the same.", snitt(ett, {t: t - 1 for t in ett})),
            ("You moved only the 1-year yield. A parallel shift moves all yields.", snitt(bare1, {t: t for t in bare1})),
        ]
    enhet = "NOK million" if mill else "NOK"
    if form == "kupong":
        q = (f"<p>You own a {n}-year bond with a face value of NOK 1{NBSP}000 and an annual coupon of {c}%. To make the portfolio immune today, you have "
             f"bought {a}-year zero-coupon bonds with a face value of {_nok(nul[a])} and shorted {b}-year zero-coupon bonds with a face value of "
             f"{_nok(-nul[b])}. The table shows today's yields.</p>" + _tab(range(1, N + 1), _renter(range(1, N + 1), y))
             + "<p>One year later the yield curve is the same as today. The coupon and the money from the 1-year zeros have left the portfolio.</p>"
             "<p>What is the duration of the portfolio then?</p>")
    else:
        kol = range(1, N + 1)
        fv = {t: (tall(CF[t], 0 if abs(CF[t] - round(CF[t])) < 1e-9 else 3) if t in CF else "0") for t in kol}
        start = ("<p>You hold zero-coupon bonds. Your portfolio is immune to small parallel shifts today: its duration is zero. The table shows today's "
                 "yields and your total face values. A minus sign means a short position.</p>"
                 + _tab(kol, _renter(kol, y), (f"Face value ({enhet})", fv)))
        if form == "skift":
            q = (start + f"<p>Then all yields {'rise' if dy > 0 else 'fall'} by {_pp(dy)}. No time passes and you do not trade.</p>"
                 "<p>What is the duration of the portfolio now?</p>")
        else:
            tid = ("One year later the yield curve is the same as today. "
                   + ("The 1-year bond has been paid out and that money has left the portfolio. " if penger_ else "No bond has matured yet. ")
                   + "You have not traded.")
            if form == "D":
                q = start + f"<p>{tid}</p><p>What is the duration of the portfolio then?</p>"
            elif form == "V":
                q = start + f"<p>{tid}</p><p>What is the market value of the portfolio then, in {enhet}? Use a minus sign if it is negative.</p>"
            else:
                q = (start + f"<p>{tid} At that moment all yields {'rise' if skift > 0 else 'fall'} by {_pp(skift)}.</p>"
                     f"<p>What is the exact change in the value of the portfolio, in {enhet}? Use a minus sign for a loss.</p>")
    # ---- gjennomgang
    pm = lambda xs: " ".join((("+ " if i else "") if x >= 0 else ("− " if i else MINUS)) + tall(abs(x), 3) for i, x in enumerate(xs))
    skr = lambda t: ("" if liv[t] == 1 else f"{liv[t]} × ") + (f"({tall(ny[t], 3)})" if ny[t] < 0 else tall(ny[t], 3))
    Dledd = " + ".join(skr(t) for t in sorted(rest))
    Dregn = f"({Dledd})/{'(' + tall(V, 3) + ')' if V < 0 else tall(V, 3)}"
    if form == "skift":
        tabell = _vekttabell([(f"{t}-year", ny[t], float(t)) for t in sorted(rest)])
        kort = (f"<p><b>{fmt(D)}.</b> With the new yields the positions are worth {_og(tall(ny[t], 3) for t in sorted(rest))}, in total {tall(V, 3)}. "
                f"D = {Dregn} = {tall(D, 3)}.</p>")
        full = (f"<p>A duration of zero holds at today's yields. When yields move, long bonds change by more percent than short bonds. The weights "
                f"shift a little, so the duration does too.</p>"
                f"<p><b>Step 1: price again.</b> Every yield is {_pp(dy)} {'higher' if dy > 0 else 'lower'}. The face values and "
                f"the maturities are the same.</p>{tabell}"
                f"<p><b>Step 2: divide.</b> D = {tall(S, 3)}/{tall(V, 3)} = {fmt(D)}.</p>"
                f"<p><b>First check:</b> the value was {tall(V0, 3)} before the shift and is {tall(V, 3)} now, so it has hardly moved. The hedge worked. Now the "
                f"duration is close to zero but not equal to it.</p>"
                f"<p><b>Remember:</b> after a parallel shift the portfolio is almost immune. After a year it is not. Both call for a new look at the hedge.</p>")
    else:
        navn = lambda t: (f"Matures in {liv[t]} year{'' if liv[t] == 1 else 's'}")
        tabell = _vekttabell([(navn(t), ny[t], float(liv[t])) for t in sorted(rest)])
        ut = ("The coupon of year 1 and the 1-year zeros are gone. " if form == "kupong" else "The 1-year bond is gone. " if penger_ else "")
        hva = "payments" if form == "kupong" else "bonds"
        s1 = (f"<p><b>Step 1: what is left.</b> {ut}Every {'other ' if ut else ''}{'payment comes' if form == 'kupong' else 'bond matures'} one year sooner. The face "
              f"values are the same.</p>")
        verdier = _og(f"{tall(rest[t], 0 if heltall(rest[t]) else 3)}/{tall(1 + y[liv[t]], 3)}" + (f"<sup>{liv[t]}</sup>" if liv[t] > 1 else "") + f" = {tall(ny[t], 3)}"
                      for t in sorted(rest))
        s2 = f"<p><b>Step 2: price again</b> with the yield for the years that are left: {verdier}.</p>{tabell}"
        if form in ("D", "kupong"):
            kort = (f"<p><b>{fmt(D)}.</b> The {hva} that are left mature one year sooner and are worth {_og(tall(ny[t], 3) for t in sorted(rest))}. "
                    f"V = {tall(V, 3)} and D = {Dregn} = {tall(D, 3)}. The portfolio is no longer immune.</p>")
            opp1 = sum(f / (1 + y[t - 1] + 0.001) ** (t - 1) for t, f in rest.items()) - V
            tegn = "gains" if opp1 > 0 else "loses"
            full = (f"<p>The hedge was built for today's maturities. After a year every bond is one year shorter. The curve is the same, but the balance between "
                    f"the long and short positions is not.</p>{s1}{s2}"
                    f"<p><b>Step 3: divide.</b> D = {tall(S, 3)}/{'(' + tall(V, 3) + ')' if V < 0 else tall(V, 3)} = {fmt(D)}. It is not zero, so the portfolio is no "
                    f"longer immune.</p>"
                    f"<p><b>First check:</b> raise all yields by 0.1 percentage points and price again. The value changes by {tall(opp1, 3)}, so the portfolio "
                    f"{tegn} when yields rise. {'The value is negative and the duration positive, so the two signs together give a gain.' if V < 0 < D else 'A negative duration and a positive value give a gain.' if D < 0 < V else 'A positive duration and a positive value give a loss.' if V > 0 else 'Both signs are negative. That gives a loss.'}</p>"
                    f"<p><b>Remember:</b> one year later: remove, shorten, price again. An immune portfolio must be rebalanced as time passes.</p>")
        elif form == "V":
            kort = (f"<p><b>{fmt(V)}.</b> The bonds that are left mature one year sooner: {verdier}. The sum is {tall(V, 3)}.</p>")
            full = (f"<p>Nothing is traded and the curve is the same. Still the value changes, because {'one bond has been paid out and ' if penger_ else ''}the "
                    f"others are closer to maturity.</p>{s1}{s2}"
                    f"<p><b>Step 3: add up.</b> V = {pm(ny[t] for t in sorted(rest))} = {fmt(V)}.</p>"
                    f"<p><b>First check:</b> the {'1-year bond paid ' + tall(penger_, 3) + ' and the remaining bonds are worth ' + tall(V, 3) + '. Together that is ' + tall(V + penger_, 3) + ', close to' if penger_ else 'value has grown to ' + tall(V, 3) + ' from'} "
                    f"today's value of {tall(V0, 3)}{' plus a year of interest' if penger_ else ', about one year of interest'}.</p>"
                    f"<p><b>Remember:</b> move one column to the left in the yield table for every bond. {'A negative value means that you owe more than you own.' if V < 0 else 'Short positions keep their minus sign.'}</p>")
        else:
            kort = (f"<p><b>{fmt(svar)}.</b> One year later the bonds that are left are worth {tall(V, 3)}. With the new yields they are worth {tall(V2, 3)}. "
                    f"The change is {tall(V2, 3)} − {'(' + tall(V, 3) + ')' if V < 0 else tall(V, 3)} = {tall(svar, 3)}.</p>")
            full = (f"<p>The portfolio was immune one year ago. Now every bond is one year shorter, so the duration is not zero any more and a shift changes the "
                    f"value.</p>{s1}{s2}"
                    f"<p><b>Step 3: price with the new yields.</b> The same bonds are worth {_og(tall(etter[t], 3) for t in sorted(rest))}, in total {tall(V2, 3)}.</p>"
                    f"<p><b>Step 4: subtract.</b> {tall(V2, 3)} − {'(' + tall(V, 3) + ')' if V < 0 else tall(V, 3)} = {fmt(svar)}.</p>"
                    f"<p><b>First check:</b> the duration is {tall(S, 3)}/{'(' + tall(V, 3) + ')' if V < 0 else tall(V, 3)} = {_aar(D)} and the value is "
                    f"{'negative' if V < 0 else 'positive'}. "
                    f"{'You owe more than you own. Higher yields make the debt worth less.' if V < 0 < D else ''} So "
                    f"{'higher' if skift > 0 else 'lower'} yields give a {'gain' if svar > 0 else 'loss'}.</p>"
                    f"<p><b>Remember:</b> read the sign of the duration together with the sign of the value.</p>")
    return sporsmal(q, _alt(r, svar, fmt, feller, fast=1, forst=1 if form in ("D", "kupong", "endring") else 0,
                            avst=0.003 if form == "skift" else 0.02), kort, full, hjelp=hjelp, tall=tol)


# ---------------------------------------------------------------------------
# durasjon-vridning · en immun portefølje når kurven ikke skifter parallelt
# ---------------------------------------------------------------------------
HJELP_IMMUNRENTE = hjelp3(
    "This is about which new long yield would keep the portfolio immune when the shorter yields have already moved.",
    "The portfolio is immune when Σ t × (market value of the position with maturity t) = 0, with minus on the short positions. The value V "
    "does not matter for this condition. Not on the formula sheet.",
    "<p><b>Step 1: price the positions with known yields.</b> Use the new yields.</p>"
    "<p><b>Step 2: multiply each by its maturity</b> and add up.</p>"
    "<p><b>Step 3: find the market value the last position must have</b> so that the whole sum becomes zero.</p>"
    "<p><b>Step 4: turn that market value into a yield.</b> Face value divided by market value, then the root for the maturity, minus 1.</p>"
    "<p><b>Watch out:</b> do not assume a parallel shift. Solve for the yield that makes the sum zero.</p>")


@_fam("durasjon-vridning",
      [("tap", (1, 2, 3), (1, 3), "bratt"), ("rente", (1, 2, 3), (1, 2)), ("tap", (1, 2, 3), (1, 3), "flat"), ("tap", (1, 2, 3, 4, 5), (2, 5), "bratt"),
       ("rente", (1, 2, 3), (1, 2)), ("tap", (1, 3, 5), (1, 5), "motsatt"), ("tap", (1, 2, 4), (1, 4), "flat"), ("rente", (1, 2, 3), (1, 3))],
      tittel="An immune portfolio when the curve twists",
      hjelp=hjelp3(
          "This is about the limits of immunisation. The duration is zero, but the yields do not all move by the same amount.",
          "The duration rule needs a parallel shift. When yields move by different amounts, price every position again: face value/(1 + new "
          "y<sub>t</sub>)<sup>t</sup>. The change is new value minus old value, with minus on the short positions.",
          "<p><b>Step 1: find the value today</b> with the yields in the first row.</p>"
          "<p><b>Step 2: find the value with the new yields.</b> The face values are the same.</p>"
          "<p><b>Step 3: subtract</b> the old value from the new one.</p>"
          "<p><b>Watch out:</b> for a short position the sign is the opposite. When its yield falls, you owe more. That is a loss for you.</p>",
      ))
def _(r, form):
    form, T, (a, b), *vri = form
    y = _kurve(r, max(T))
    CF = _immuniser({t: 100.0 for t in T}, y, a, b)
    kol = list(T)
    fv = {t: tall(CF[t], 0 if heltall(CF[t]) else 3) for t in kol}
    pv0 = {t: CF[t] / (1 + y[t]) ** t for t in kol}
    V0 = sum(pv0.values())
    start = ("<p>You hold zero-coupon bonds. Your portfolio is immune to small parallel shifts: its duration is zero. ")
    if form == "rente":
        k = max(T)                                        # den ukjente renten
        d = r.choice([0.003, 0.004, 0.005, 0.006, -0.003, -0.004, -0.005])
        ny = {t: y[t] + d for t in kol if t != k}
        if min(ny.values()) < 0.004:
            raise Avvis("for lav rente")
        pv = {t: CF[t] / (1 + ny[t]) ** t for t in ny}
        S = sum(t * pv[t] for t in ny)
        mv = -S / k                                       # markedsverdien posisjonen i k må ha
        if mv * CF[k] <= 0:
            raise Avvis("ingen løsning")
        yk = (CF[k] / mv) ** (1 / k) - 1
        svar = yk
        if abs(yk - (y[k] + d)) < 0.0012 or yk <= 0.003 or yk > 0.09:
            raise Avvis("for nær parallelt skift")
        opp = "rises" if d > 0 else "falls"
        kjente = [t for t in kol if t != k]
        feller = [
            ("You assumed that the long yield moves by the same amount as the others. That is a good guess, but the duration would not be exactly zero.",
             y[k] + d),
            ("You kept today's long yield. When the other yields have moved, the balance needs a new long yield as well.", y[k]),
            ("You moved the known yields in the wrong direction.",
             (lambda q: (CF[k] / q) ** (1 / k) - 1 if q * CF[k] > 0 else None)(-sum(t * CF[t] / (1 + y[t] - d) ** t for t in kjente) / k)),
            (f"You forgot the root. The market value gives the growth over {k} years, not over one year.", CF[k] / mv - 1),
            (f"You divided the growth over {k} years by {k}. With annual compounding you take the root.", (CF[k] / mv - 1) / k),
        ]
        q = (start + "The table shows today's yields and your total face values. A minus sign means a short position.</p>"
             + _tab(kol, _renter(kol, y), ("Face value (NOK)", fv))
             + f"<p>Now the {_og(str(t) + '-year' for t in kjente)} yields {'rise' if d > 0 else 'fall'} by {_pp(d)}. No time passes and you do not trade.</p>"
             f"<p>Which {k}-year yield would keep the duration of the portfolio at exactly zero?</p>")
        ledd = " + ".join(("" if t == 1 else f"{t} × ") + (f"({tall(pv[t], 3)})" if pv[t] < 0 else tall(pv[t], 3)) for t in kjente)
        mvt = f"({tall(mv, 3)})" if mv < 0 else tall(mv, 3)
        kort = (f"<p><b>{_pst3(svar)}.</b> The sum of maturity times market value must be zero: {ledd} + {k} × MV = 0 gives MV = {tall(mv, 3)}. "
                f"So the yield is ({fv[k]}/{mvt})<sup>1/{k}</sup> − 1 = {_pst3(svar)}.</p>")
        _summerer([t * pv[t] for t in kjente], S)
        full = (f"<p>Duration zero means that maturity times market value adds up to zero. Two of the three yields are known, so you can find the market value "
                f"that the last position must have. That market value gives the yield.</p>"
                f"<p><b>Step 1: price the positions with known yields.</b> {_og(f'{fv[t]}/{tall(1 + ny[t], 4)}' + (f'<sup>{t}</sup>' if t > 1 else '') + f' = {tall(pv[t], 3)}' for t in kjente)}.</p>"
                f"<p><b>Step 2: maturity times market value.</b> {ledd} = {tall(S, 3)}.</p>"
                f"<p><b>Step 3: the last position must bring the sum to zero.</b> {k} × MV = {tall(-S, 3)}, so MV = {tall(mv, 3)}.</p>"
                f"<p><b>Step 4: find the yield.</b> (1 + y<sub>{k}</sub>)<sup>{k}</sup> = {fv[k]}/{mvt} = {tall(CF[k] / mv, 5)}, so y<sub>{k}</sub> = {_pst3(svar)}.</p>"
                f"<p><b>First check:</b> a parallel shift would give {pst(y[k] + d, 1)}. The answer is {tall(abs(svar - y[k] - d) * 100, 2)} percentage points "
                f"{'higher' if svar > y[k] + d else 'lower'}. The hedge is made for small shifts, so after a real shift the balance is slightly off.</p>"
                f"<p><b>Remember:</b> duration zero is one equation. If one yield is unknown, solve for it. Not on the formula sheet.</p>")
        return sporsmal(q, _alt(r, svar, _pst3, feller, fast=1, forst=1, avst=0.0006), kort, full, hjelp=HJELP_IMMUNRENTE,
                        tall=tallsvar(enhet="%", skala=100, rel=0.002, abs=0.051))
    # endringen når kurven vrir seg
    vri = vri[0]
    s = r.choice([1, -1])
    n = len(kol)
    if vri == "bratt":                                    # korte renter står nesten stille, lange beveger seg
        e = [round(s * x, 4) for x in ([0.001, 0.003, 0.006] if n == 3 else [0.0, 0.001, 0.002, 0.004, 0.006])]
    elif vri == "flat":                                   # korte beveger seg mest
        e = [round(s * x, 4) for x in ([0.006, 0.004, 0.001] if n == 3 else [0.006, 0.005, 0.004, 0.002, 0.001])]
    else:                                                 # motsatte retninger
        e = [round(s * x, 4) for x in [0.004, 0.0, -0.004]]
    y1 = {t: y[t] + e[i] for i, t in enumerate(kol)}
    if min(y1.values()) < 0.005:
        raise Avvis("for lav rente")
    pv1 = {t: CF[t] / (1 + y1[t]) ** t for t in kol}
    V1 = sum(pv1.values())
    svar = V1 - V0
    if abs(svar) < 0.6:
        raise Avvis("for liten endring")
    _summerer(pv0.values(), V0)
    _summerer(pv1.values(), V1)
    _summerer([V1, -V0], svar)
    d1 = {t: pv1[t] - pv0[t] for t in kol}
    kort_ = [t for t in kol if CF[t] < 0]
    feller = [
        ("You concluded that nothing happens because the duration is zero. Immunisation only works when all yields shift by the same amount.", 0.0),
        ("You gave the short position the wrong sign. When its yield falls you owe more. When its yield rises you owe less.",
         sum(d1[t] * (-1 if CF[t] < 0 else 1) for t in kol)),
        ("You subtracted in the wrong order. The change is the new value minus the old value.", -svar),
        ("You forgot the short position. Its value changes as well.", sum(d1[t] for t in kol if CF[t] > 0)),
        ("You looked at the short position only. The bonds you own change in value too.", sum(d1[t] for t in kort_)),
    ]
    q = (start + "The table shows today's yields, the new yields after some news and your total face values. A minus sign means a short position.</p>"
         + _tab(kol, ("Zero-coupon yield today", {t: pst(y[t], 1) for t in kol}), ("New zero-coupon yield", {t: pst(y1[t], 1) for t in kol}),
                ("Face value (NOK)", fv))
         + "<p>What is the change in the value of the portfolio, in NOK? Use a minus sign for a loss.</p>")
    kort = (f"<p><b>{_nok(svar)}.</b> The value today is {tall(V0, 3)}. With the new yields the positions are worth {_og(tall(pv1[t], 3) for t in kol)}, in total "
            f"{tall(V1, 3)}. The change is {tall(V1, 3)} − {tall(V0, 3)} = {tall(svar, 3)}.</p>")
    lang = kort_[0]
    beveg = lambda t: "does not move" if abs(y1[t] - y[t]) < 1e-9 else ("rises" if y1[t] > y[t] else "falls") + f" by {_pp(y1[t] - y[t])}"
    full = (f"<p>A duration of zero protects against small shifts that are equal for all maturities. Here the 1-year or the shortest yield moves by another amount than the "
            f"longest one. So you must price every position again.</p>"
            f"<p><b>Step 1: value today.</b> The positions are worth {_og(tall(pv0[t], 3) for t in kol)}. The sum is {tall(V0, 3)}.</p>"
            f"<p><b>Step 2: value with the new yields.</b> The same face values are worth {_og(tall(pv1[t], 3) for t in kol)}. The sum is {tall(V1, 3)}.</p>"
            f"<p><b>Step 3: subtract.</b> {tall(V1, 3)} − {tall(V0, 3)} = {_nok(svar)}.</p>"
            f"<p><b>First check:</b> the {lang}-year yield {beveg(lang)} and you are short that bond. That alone gives {tall(d1[lang], 3)}. The bonds you own give "
            f"{tall(sum(d1[t] for t in kol if t != lang), 3)}. A parallel shift would have made these two cancel out.</p>"
            f"<p><b>Remember:</b> immunised means protected against small parallel shifts, not against a curve that twists.</p>")
    full = full.replace("Here the 1-year or the shortest yield moves by another amount than the longest one.",
                        f"Here the {kol[0]}-year yield {beveg(kol[0])} and the {kol[-1]}-year yield {beveg(kol[-1])}.")
    _summerer([d1[lang], sum(d1[t] for t in kol if t != lang)], svar)
    return sporsmal(q, _alt(r, svar, _nok, feller, fast=1, forst=1, avst=0.02), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=0.006))


# ---------------------------------------------------------------------------
# durasjon-rentesyn · velg durasjon ut fra et rentesyn
# ---------------------------------------------------------------------------
HJELP_SYN = hjelp3(
    "This is about using a view on interest rates. You pick the duration that earns the most if the view is right, then you find the gain.",
    "ΔP ≈ −P<sub>0</sub> × D × Δy/(1 + y). A fall in yields gives the largest gain with the longest duration. A rise gives the largest gain "
    "with the shortest duration. A negative duration then gives a gain.",
    "<p><b>Step 1: read the view.</b> Do yields rise or fall?</p>"
    "<p><b>Step 2: pick the duration.</b> The longest one if yields fall, the lowest one if they rise. Negative is lower than zero.</p>"
    "<p><b>Step 3: use the duration rule</b> with the duration you picked, not with the one the portfolio has today.</p>"
    "<p><b>Watch out:</b> keep both minus signs when the duration is negative.</p>")


@_fam("durasjon-rentesyn",
      [("handel", -1, "a"), ("gevinst", 1), ("handel", 1, "b"), ("gevinst", -1), ("forskjell", 1), ("handel", -1, "b"),
       ("forskjell", -1), ("handel", 1, "a")],
      tittel="Pick a duration from an interest rate view",
      hjelp=hjelp3(
          "This is about using a view on interest rates. First you pick the best duration, then you find the trades that give it.",
          "Falling yields: pick the longest duration. Rising yields: pick the lowest, even when it is negative. At an unchanged value the trade in "
          "the short bond a is X = V × (D − T)/(b − a), with −X in the long bond b. T is the duration you picked. Not on the formula sheet.",
          "<p><b>Step 1: read the view</b> and pick the duration.</p>"
          "<p><b>Step 2: find the gap</b> between today's duration and the one you picked.</p>"
          "<p><b>Step 3: find the trade.</b> Value times gap, divided by the difference between the two maturities.</p>"
          "<p><b>Watch out:</b> a longer duration means shorting the short bond and buying the long one.</p>",
      ))
def _(r, form):
    form, s, *rest = form
    fond = r.choice(FOND)
    V = float(r.choice([180, 240, 300, 320, 360, 450, 480, 540, 600]))
    lav, midt, hoy = -r.choice([1, 2, 3, 4]), r.choice([1, 2, 3]), r.choice([5, 6, 7, 8])
    D = r.randrange(22, 58, 1) / 10
    if min(abs(D - x) for x in (lav, midt, hoy)) < 0.6:
        raise Avvis("dagens durasjon ligger på et av valgene")
    T = hoy if s < 0 else lav                             # fallende renter: lengst, stigende: lavest
    andre = [midt, lav if s < 0 else hoy]
    opp = "rise" if s > 0 else "fall"
    valg = f"{tall(lav)}, {tall(midt)} or {tall(hoy)} years"
    par = lambda x, d=0: f"({tall(x, d)})" if x < 0 else tall(x, d)
    ar = lambda x: tall(x) + (" year" if x == 1 else " years")
    felles = (f"<p>{gen(fond)} bond portfolio is worth NOK {tall(V, 0)} million and has a duration of {tall(D, 1)} years. The mandate allows three new "
              f"durations: {valg}. ")
    hvorfor = ("Yields are expected to fall, so the longest duration gains the most" if s < 0 else
               "Yields are expected to rise, so you want the lowest duration. A negative duration gains when yields rise")
    if form == "handel":
        spor = rest[0]
        a, b = r.choice([(1, 5), (2, 7), (1, 6), (2, 10), (3, 8), (2, 6)])
        tegn = 1 if spor == "a" else -1
        X = V * (D - T) / (b - a)
        svar = tegn * X
        if abs(X) > 3 * V:
            raise Avvis("for store handler")
        feller = [
            (f"You picked {ar(andre[1])}. That duration loses the most if the view is right.", tegn * V * (D - andre[1]) / (b - a)),
            (f"You picked {ar(andre[0])}, the one in the middle. If the view is right, another choice gains more.", tegn * V * (D - andre[0]) / (b - a)),
            ("You traded the wrong way round. " + ("A longer duration means that you short the short bond and buy the long one." if s < 0 else
             "A lower duration means that you buy the short bond and short the long one."), -svar),
            ("You immunised the portfolio. With a view on interest rates you do not want a duration of zero.", tegn * V * D / (b - a)),
            ("You divided by the long maturity. Both bonds in the pair have a duration, so divide by the difference.", tegn * V * (D - T) / b),
        ]
        denne = a if spor == "a" else b
        q = (felles + f"The manager expects all yields to {opp} and picks the duration that gains the most if this is right.</p>"
             f"<p>The value of the portfolio must not change. The fund trades only {a}-year and {b}-year zero-coupon bonds.</p>"
             f"<p>How much goes into the {denne}-year bond, in NOK million of market value? Use a minus sign for a short position.</p>")
        regel = f"{tall(V, 0)} × ({tall(D, 1)} − {par(T)})/({b} − {a})"
        kort = (f"<p><b>{_mnok(svar)}.</b> {hvorfor}. The target is T = {tall(T)}. With X in the {a}-year and −X in the {b}-year bond, X = V × (D − T)/(b − a) = {regel} = "
                f"{tall(X, 3)}" + ("" if spor == "a" else f", so the {b}-year bond gets {tall(-X, 3)}") + ".</p>")
        ny = V * D + X * a - X * b
        full = (f"<p>There are two questions in one. Which duration do you want? Which trades give it?</p>"
                f"<p><b>Step 1: pick the duration.</b> {hvorfor}. Pick {tall(T)} years.</p>"
                f"<p><b>Step 2: name the trades.</b> The value must not change, so X goes into the {a}-year bond and −X into the {b}-year bond.</p>"
                f"<p><b>Step 3: solve.</b> V × D + X × {a} − X × {b} = T × V gives X = {regel} = {tall(X, 3)}. The {a}-year bond gets {_mnok(X)}, the {b}-year bond "
                f"{_mnok(-X)}.</p>"
                f"<p><b>First check:</b> value times duration is now {tall(V * D, 3)} {'+' if X > 0 else '−'} {tall(abs(X * a), 3)} {'−' if X > 0 else '+'} {tall(abs(X * b), 3)} = "
                f"{tall(ny, 3)}. Divided by {tall(V, 0)} this is {tall(ny / V, 3)}, the duration you picked.</p>"
                f"<p><b>Remember:</b> falling yields: go long duration. Rising yields: go as low as you may, also below zero.</p>")
        return sporsmal(q, _alt(r, svar, _mnok, feller, fast=2), kort, full, tall=tallsvar(enhet="NOK million", rel=0.002, abs=0.02))
    dy = s * r.choice([0.0025, 0.004, 0.005, 0.006, 0.0075])
    i = r.randrange(26, 56, 1) / 1000
    k = -V * dy / (1 + i)                                 # verdiendring per års durasjon
    dyv = f"({tall(dy, 4)})" if dy < 0 else tall(dy, 4)
    if form == "gevinst":
        svar = k * T
        feller = [
            (f"You picked {ar(andre[1])}. That duration loses the most if the view is right.", k * andre[1]),
            (f"You picked {ar(andre[0])}, the one in the middle. Another choice gives a larger gain.", k * andre[0]),
            ("You used today's duration. The manager changes it before yields move.", k * D),
            ("You left out 1 + y. Duration in years must be divided by 1 plus the YTM.", svar * (1 + i)),
            ("You lost a minus sign. The rule has a minus in front. " + ("The shift is negative too." if s < 0 else "The duration is negative too."), -svar),
        ]
        sporsm = "What is the change in value if the view is right, in NOK million, according to the duration rule? Use a minus sign for a loss."
        regel = f"−{tall(V, 0)} × {par(T)} × {dyv}/{tall(1 + i, 3)}"
        kort = f"<p><b>{_mnok(svar)}.</b> {hvorfor}: D = {tall(T)}. ΔP ≈ {regel} = {tall(svar, 3)}.</p>"
        steg = f"<p><b>Step 2: use the duration rule.</b> ΔP ≈ −P<sub>0</sub> × D × Δy/(1 + y) = {regel} = {_mnok(svar)}.</p>"
    else:
        svar = k * (T - D)
        feller = [
            ("You gave the whole change with the new duration. The question asks for the difference from keeping today's duration.", k * T),
            (f"You picked {ar(andre[1])}. That duration loses the most if the view is right.", k * (andre[1] - D)),
            (f"You picked {ar(andre[0])}, the one in the middle. Another choice gives a larger gain.", k * (andre[0] - D)),
            ("You added the two changes. The question asks for the difference between them.", k * (T + D)),
            ("You left out 1 + y. Duration in years must be divided by 1 plus the YTM.", svar * (1 + i)),
        ]
        sporsm = ("How much better does the fund do than if it had kept today's duration, in NOK million, according to the duration rule?")
        regel = f"−{tall(V, 0)} × ({tall(T)} − {tall(D, 1)}) × {dyv}/{tall(1 + i, 3)}"
        kort = (f"<p><b>{_mnok(svar)}.</b> {hvorfor}: pick {tall(T)} years. The difference is {regel} = {tall(svar, 3)}.</p>")
        steg = (f"<p><b>Step 2: the change with each duration.</b> With {tall(T)} years: −{tall(V, 0)} × {par(T)} × {dyv}/{tall(1 + i, 3)} = {tall(k * T, 3)}. With "
                f"{tall(D, 1)} years: −{tall(V, 0)} × {tall(D, 1)} × {dyv}/{tall(1 + i, 3)} = {tall(k * D, 3)}.</p>"
                f"<p><b>Step 3: subtract.</b> {tall(k * T, 3)} − {par(k * D, 3)} = {_mnok(svar)}.</p>")
        _summerer([k * T, -k * D], svar)
    q = (felles + f"The manager expects all yields to {opp} by {_pp(dy)}. The value of the portfolio stays the same when the duration is changed. The yield to "
         f"maturity (YTM) is {pst(i, 1)}.</p><p>The manager picks the duration that gains the most if the view is right. {sporsm}</p>")
    alle = _og(f"{tall(k * x, 3)} with {ar(x)}" for x in (lav, midt, hoy))
    full = (f"<p>The change in value has the opposite sign of the shift when the duration is positive. When the duration is negative, the value moves the same way as "
            f"the yields.</p>"
            f"<p><b>Step 1: pick the duration.</b> {hvorfor}. Pick {tall(T)} years.</p>{steg}"
            f"<p><b>First check:</b> the changes for the three choices are {alle}. The choice you made has the largest gain.</p>"
            f"<p><b>Remember:</b> falling yields: go long duration. Rising yields: go as low as you may, also below zero.</p>")
    return sporsmal(q, _alt(r, svar, _mnok, feller, fast=2 if form == "gevinst" else 1, forst=1), kort, full, hjelp=HJELP_SYN,
                    tall=tallsvar(enhet="NOK million", rel=0.002, abs=0.006))


# ---------------------------------------------------------------------------
# durasjon-bank · eiendeler mot gjeld
# ---------------------------------------------------------------------------
@_fam("durasjon-bank",
      [("dE", 1), ("DL", 1), ("dE", -1), ("DE", 1), ("flytt", 1), ("dE2", 1), ("DA", 1), ("pst", 1)],
      tittel="A bank with assets and debt",
      hjelp=hjelp3(
          "This is about a bank that owns long loans and owes short deposits. The owners get the difference, so both sides matter.",
          "Change in equity = change in assets − change in debt. Each change is −value × D × Δy/(1 + y). Only that rule is on the formula sheet. The equity is "
          "immune when assets × D<sub>A</sub> = debt × D<sub>L</sub>, where D<sub>A</sub> and D<sub>L</sub> are the durations of the assets and the debt.",
          "<p><b>Step 1: find value times duration</b> for the assets and for the debt.</p>"
          "<p><b>Step 2: subtract the debt from the assets.</b> When yields rise, the debt becomes worth less, which is good for the owners.</p>"
          "<p><b>Step 3: use the duration rule</b> on that difference, or set the difference to zero if the bank must be immune.</p>"
          "<p><b>Watch out:</b> you cannot subtract the two durations directly. The assets are larger than the debt, so weight with the amounts.</p>",
      ))
def _(r, form):
    form, s = form
    bank = r.choice(BANK)
    A = float(r.choice([600, 700, 800, 900, 1000, 1200]))
    L = round(A * r.choice([0.88, 0.9, 0.92, 0.94]) / 10) * 10.0
    E = A - L
    DA, DL = r.randrange(36, 72, 1) / 10, r.randrange(6, 22, 1) / 10
    i = r.randrange(30, 60, 5) / 1000
    dy = s * r.choice([0.0025, 0.005, 0.01])
    SA, SL = A * DA, L * DL
    gap = SA - SL
    f1 = 1 + i
    dA, dL = -SA * dy / f1, -SL * dy / f1
    dE = dA - dL
    opp = "rise" if dy > 0 else "fall"
    d1 = tall(DA, 1)
    d2 = tall(DL, 1)
    t0 = lambda x: tall(x, 0 if abs(x - round(x)) < 1e-6 else 1)
    start = f"<p>{bank} has assets with a market value of NOK {tall(A, 0)} million and debt with a market value of NOK {tall(L, 0)} million. "
    dur = f"The duration is {d1} years for the assets and {d2} years for the debt. "
    hjelp = None
    dyt = f"({tall(dy, 4)})" if dy < 0 else tall(dy, 4)
    mill = lambda x: _mnok(x)
    if form in ("dE", "pst"):
        k = 1.0 if form == "dE" else E
        svar = dE / k
        fmt = mill if form == "dE" else _pst3
        tol = tallsvar(enhet="NOK million", rel=0.002, abs=0.006) if form == "dE" else tallsvar(**VEKT_TOL)
        feller = [
            ("You added the two changes. When yields rise, the debt is worth less too. That is a gain for the owners." if dy > 0 else
             "You added the two changes. When yields fall, the debt becomes worth more. That is a loss for the owners.", (dA + dL) / k),
            ("You looked at the assets only. The debt changes in value as well.", dA / k),
            ("You subtracted the durations and used the difference on all the assets. The debt is smaller than the assets, so weight each side with its own amount.",
             -A * (DA - DL) * dy / f1 / k),
            ("You used the difference between the two durations on the equity. The equity's own duration is far larger, because the bank has so much debt.",
             -E * (DA - DL) * dy / f1 / k),
            ("You left out 1 + y. Duration in years must be divided by 1 plus the YTM.", -gap * dy / k),
        ]
        if form == "pst":
            feller.append(("You divided by the assets. The question asks for the loss as a share of the equity.", dE / A))
        hva = ("What is the change in the value of the equity, in NOK million, according to the duration rule? Use a minus sign for a loss." if form == "dE" else
               "By how many percent does the value of the equity change, according to the duration rule? Use a minus sign for a loss.")
        q = (start + dur + f"The yield to maturity (YTM) is {pst(i, 1)} on both sides. All yields {opp} by {_pp(dy)}.</p><p>{hva}</p>")
        kort = (f"<p><b>{fmt(svar)}.</b> The assets change by −{tall(A, 0)} × {d1} × {dyt}/{tall(f1, 3)} = {tall(dA, 3)} and the debt by {tall(dL, 3)}. The equity changes by "
                f"{tall(dA, 3)} − {'(' + tall(dL, 3) + ')' if dL < 0 else tall(dL, 3)} = {tall(dE, 3)}"
                + ("" if form == "dE" else f". The equity is {tall(E, 0)}, so that is {fmt(svar)}") + ".</p>")
        steg = (f"<p><b>Step 1: the assets.</b> −{tall(A, 0)} × {d1} × {dyt}/{tall(f1, 3)} = {tall(dA, 3)}.</p>"
                f"<p><b>Step 2: the debt.</b> −{tall(L, 0)} × {d2} × {dyt}/{tall(f1, 3)} = {tall(dL, 3)}.</p>"
                f"<p><b>Step 3: the equity.</b> {tall(dA, 3)} − {'(' + tall(dL, 3) + ')' if dL < 0 else tall(dL, 3)} = {tall(dE, 3)}.</p>")
        if form == "pst":
            steg += f"<p><b>Step 4: as a share of the equity.</b> The equity is {tall(A, 0)} − {tall(L, 0)} = {tall(E, 0)}. {tall(dE, 3)}/{tall(E, 0)} = {fmt(svar)}.</p>"
        sjekk = (f"the duration of the equity is ({t0(SA)} − {t0(SL)})/{tall(E, 0)} = {tall(gap / E, 3)} years. The rule on the equity alone gives "
                 f"−{tall(E, 0)} × {tall(gap / E, 3)} × {dyt}/{tall(f1, 3)} = {tall(dE, 3)}. The same answer")
        husk = "subtract the change in the debt. A small move in yields can take a large part of the equity, because the bank has long assets and short debt."
        _summerer([dA, -dL], dE)
    elif form == "dE2":
        iL = i - r.choice([0.01, 0.015, 0.02])
        dy2 = dy
        dA2, dL2 = -SA * dy2 / (1 + i), -SL * dy2 / (1 + iL)
        svar, fmt, tol = dA2 - dL2, mill, tallsvar(enhet="NOK million", rel=0.002, abs=0.006)
        feller = [
            ("You added the two changes. When yields rise, the debt is worth less too. That is a gain for the owners.", dA2 + dL2),
            ("You looked at the assets only. The debt changes in value as well.", dA2),
            ("You subtracted the durations and used the difference on all the assets. Weight each side with its own amount.", -A * (DA - DL) * dy2 / (1 + i)),
            ("You looked at the debt only. The assets fall by much more.", -dL2),
            ("You left out 1 + y. Duration in years must be divided by 1 plus the YTM.", -gap * dy2),
        ]
        q = (start + dur + f"The yield to maturity (YTM) is {pst(i, 1)} on the assets and {pst(iL, 1)} on the debt. All yields rise by {_pp(dy2)}.</p>"
             "<p>What is the change in the value of the equity, in NOK million, according to the duration rule? Use a minus sign for a loss.</p>")
        kort = (f"<p><b>{fmt(svar)}.</b> The assets change by −{tall(A, 0)} × {d1} × {dyt}/{tall(1 + i, 3)} = {tall(dA2, 3)}, the debt by −{tall(L, 0)} × {d2} × "
                f"{dyt}/{tall(1 + iL, 3)} = {tall(dL2, 3)}. The equity changes by {tall(dA2, 3)} − ({tall(dL2, 3)}) = {tall(svar, 3)}.</p>")
        steg = (f"<p><b>Step 1: the assets.</b> They have their own YTM: −{tall(A, 0)} × {d1} × {dyt}/{tall(1 + i, 3)} = {tall(dA2, 3)}.</p>"
                f"<p><b>Step 2: the debt.</b> It has a lower YTM: −{tall(L, 0)} × {d2} × {dyt}/{tall(1 + iL, 3)} = {tall(dL2, 3)}.</p>"
                f"<p><b>Step 3: the equity.</b> {tall(dA2, 3)} − ({tall(dL2, 3)}) = {fmt(svar)}.</p>")
        sjekk = (f"the equity is only {tall(E, 0)}, so the loss is {tall(-svar / E * 100, 1)}% of it. The assets themselves lose just {tall(-dA2 / A * 100, 2)}%. The debt "
                 f"makes the loss large for the owners")
        husk = "one duration rule for each side, each with its own YTM. Then subtract."
        _summerer([dA2, -dL2], svar)
    elif form in ("DL", "DA"):
        if form == "DL":
            svar = SA / L
            feller = [
                ("You set the two durations equal. The debt is smaller than the assets, so it needs a longer duration to balance them.", DA),
                ("You turned the fraction upside down. The debt is the smaller side, so its duration must be the longer one.", DA * L / A),
                ("You divided by the equity. The balance is between the assets and the debt.", SA / E),
                ("You weighted the assets with their share of all assets and debt.", DA * A / (A + L)),
            ]
            q = (start + f"The assets have a duration of {d1} years. The bank wants its equity to be immune to a small parallel shift in yields.</p>"
                 f"<p>What duration must the debt have?</p>")
            kort = (f"<p><b>{_aar(svar)}.</b> The equity is immune when assets × D<sub>A</sub> = debt × D<sub>L</sub>. So D<sub>L</sub> = {tall(A, 0)} × {d1}/{tall(L, 0)} = "
                    f"{tall(svar, 3)}.</p>")
            steg = (f"<p><b>Step 1: value times duration of the assets.</b> {tall(A, 0)} × {d1} = {t0(SA)}.</p>"
                    f"<p><b>Step 2: the debt must match it.</b> {tall(L, 0)} × D<sub>L</sub> = {t0(SA)}, so D<sub>L</sub> = {t0(SA)}/{tall(L, 0)} = {_aar(svar)}.</p>")
            sjekk = (f"compare the ratios. The debt duration is {tall(svar, 3)}/{d1} = {tall(svar / DA, 3)} times the asset duration. The assets are {tall(A, 0)}/{tall(L, 0)} = "
                     f"{tall(A / L, 3)} times the debt. The two match, so both sides move by the same amount")
        else:
            svar = SL / A
            feller = [
                ("You set the two durations equal. The assets are larger than the debt, so they need a shorter duration to balance it.", DL),
                ("You turned the fraction upside down. The assets are the larger side, so their duration must be the shorter one.", DL * A / L),
                ("You divided by the equity. The balance is between the assets and the debt.", SL / E),
                ("You weighted with the equity share. The balance is assets times duration against debt times duration.", DL * E / A),
            ]
            q = (start + f"The debt has a duration of {d2} years. The bank wants its equity to be immune to a small parallel shift in yields.</p>"
                 f"<p>What duration must the assets have?</p>")
            kort = (f"<p><b>{_aar(svar)}.</b> The equity is immune when assets × D<sub>A</sub> = debt × D<sub>L</sub>. So D<sub>A</sub> = {tall(L, 0)} × {d2}/{tall(A, 0)} = "
                    f"{tall(svar, 3)}.</p>")
            steg = (f"<p><b>Step 1: value times duration of the debt.</b> {tall(L, 0)} × {d2} = {t0(SL)}.</p>"
                    f"<p><b>Step 2: the assets must match it.</b> {tall(A, 0)} × D<sub>A</sub> = {t0(SL)}, so D<sub>A</sub> = {t0(SL)}/{tall(A, 0)} = {_aar(svar)}.</p>")
            sjekk = (f"compare the ratios. The asset duration is {tall(svar, 3)}/{d2} = {tall(svar / DL, 3)} times the debt duration. The debt is {tall(L, 0)}/{tall(A, 0)} = "
                     f"{tall(L / A, 3)} times the assets. The two match, so both sides move by the same amount")
        fmt, tol = _aar, tallsvar(**AAR_TOL)
        husk = "the larger side needs the shorter duration. Equal durations are not enough when the assets are larger than the debt."
    elif form == "DE":
        svar, fmt, tol = gap / E, _aar, tallsvar(enhet="years", rel=0.002, abs=0.006)
        feller = [
            ("You subtracted the two durations. The equity is a small slice of the balance sheet, so both sides must be weighted with their amounts.", DA - DL),
            ("You divided by the assets. The question is about the equity.", gap / A),
            ("You left the debt out. Its value times duration must be subtracted.", SA / E),
            ("You added the debt. The bank owes it, so it counts with a minus sign.", (SA + SL) / E),
        ]
        q = start + dur + "</p><p>What is the duration of the equity?</p>"
        kort = (f"<p><b>{fmt(svar)}.</b> The equity is worth {tall(A, 0)} − {tall(L, 0)} = {tall(E, 0)}. Its duration is ({tall(A, 0)} × {d1} − {tall(L, 0)} × {d2})/{tall(E, 0)} = "
                f"{t0(gap)}/{tall(E, 0)} = {tall(svar, 3)}.</p>")
        steg = (f"<p><b>Step 1: the equity.</b> {tall(A, 0)} − {tall(L, 0)} = {tall(E, 0)}. It is a portfolio: long the assets, short the debt.</p>"
                f"<p><b>Step 2: value times duration.</b> {tall(A, 0)} × {d1} − {tall(L, 0)} × {d2} = {t0(SA)} − {t0(SL)} = {t0(gap)}.</p>"
                f"<p><b>Step 3: divide by the equity.</b> {t0(gap)}/{tall(E, 0)} = {fmt(svar)}.</p>")
        sjekk = (f"use the weights instead. The assets weigh {tall(A / E, 4)} and the debt −{tall(L / E, 4)}. {tall(A / E, 4)} × {d1} − {tall(L / E, 4)} × {d2} = {tall(svar, 2)}, "
                 f"rounded to two decimals")
        husk = "equity is long assets and short debt. A bank with much debt gets a very long equity duration."
    else:                                                 # flytt
        Dl, Dk = r.randrange(74, 98, 1) / 10, r.randrange(2, 9, 1) / 10
        svar = gap / (Dl - Dk)
        if svar > 0.8 * A:
            raise Avvis("for mye å flytte")
        fmt, tol = mill, tallsvar(enhet="NOK million", rel=0.002)
        feller = [
            ("You counted only the loans that you sell. The money goes into bills. They have a duration too.", gap / Dl),
            ("You forgot the debt. It already balances a part of the assets.", SA / (Dl - Dk)),
            ("You subtracted the durations and used the difference on all the assets. Weight each side with its own amount.", A * (DA - DL) / (Dl - Dk)),
            ("You added the two durations. Selling the loans and buying the bills pull in opposite directions.", gap / (Dl + Dk)),
        ]
        q = (start + dur + f"The bank can sell long loans with a duration of {tall(Dl, 1)} years and put the money into short bills with a duration of {tall(Dk, 1)} "
             f"years.</p><p>How much must it move from loans to bills to make its equity immune to a small parallel shift, in NOK million?</p>")
        kort = (f"<p><b>{fmt(svar)}.</b> Value times duration is {t0(SA)} for the assets and {t0(SL)} for the debt. The gap is {t0(gap)}. Each million moved "
                f"removes {tall(Dl, 1)} − {tall(Dk, 1)} = {tall(Dl - Dk, 1)}. {t0(gap)}/{tall(Dl - Dk, 1)} = {tall(svar, 3)}.</p>")
        steg = (f"<p><b>Step 1: the gap.</b> {tall(A, 0)} × {d1} − {tall(L, 0)} × {d2} = {t0(SA)} − {t0(SL)} = {t0(gap)}. The equity is immune when this is zero.</p>"
                f"<p><b>Step 2: what one million moved does.</b> It leaves loans with duration {tall(Dl, 1)} and enters bills with duration {tall(Dk, 1)}. Value times duration "
                f"falls by {tall(Dl - Dk, 1)}.</p>"
                f"<p><b>Step 3: divide.</b> {t0(gap)}/{tall(Dl - Dk, 1)} = {fmt(svar)}.</p>")
        sjekk = (f"after the move the assets have value times duration {t0(SA)} − {tall(svar, 3)} × {tall(Dl, 1)} + {tall(svar, 3)} × {tall(Dk, 1)} = "
                 f"{t0(SA - gap)}. That is the same as for the debt")
        husk = "the value of the assets does not change when you swap loans for bills. Only their duration does."
    full = (f"<p>The equity is what is left for the owners: assets minus debt. So the owners are long the assets and short the debt, just like a portfolio with a long and a "
            f"short position.</p>{steg}<p><b>First check:</b> {sjekk}.</p><p><b>Remember:</b> {husk}</p>")
    return sporsmal(q, _alt(r, svar, fmt, feller, fast=1), kort, full, hjelp=hjelp, tall=tol)


# ===========================================================================
# Verbale spørsmål: det eksamen ber deg forklare
# ===========================================================================
HJELP_BOMMER = hjelp3(
    "This is about why the duration rule and an exact repricing give different answers.",
    "The duration rule follows a straight line. The true relation between price and yield is a curve that bends upwards. It touches the line only at "
    "today's yield. The bend is called convexity.",
    "<p><b>Step 1: picture the curve</b> with the yield along the bottom and the price upwards. It falls and flattens out.</p>"
    "<p><b>Step 2: draw the straight line</b> that touches it at today's yield.</p>"
    "<p><b>Step 3: move away from today's yield</b>, first to the right and then to the left. Look at which one is on top.</p>")

statisk("durasjon-bommer-s01", tema="durasjon",
        q="<p>You own a portfolio of ordinary bonds. All yields rise by one percentage point. The duration rule says that you lose NOK 24 million.</p>"
          "<p>How large is the exact loss?</p>",
        alternativer=[
            R("Smaller than NOK 24 million, because the price curve lies above the duration line"),
            F("Larger than NOK 24 million, because each further rise in yields costs more than the one before",
              "It is the opposite. The price curve flattens out, so each further rise costs less than the one before."),
            F("Exactly NOK 24 million, because duration measures how sensitive the value is to yields",
              "Duration is the slope at today's yield. It is exact only for tiny shifts. One percentage point is not tiny."),
            F("Smaller for low coupons and larger for high coupons",
              "The coupon changes how wide the gap is, not which side it is on. The exact value is always above the line for bonds you own.")],
        kort="<p><b>The loss is smaller.</b> The duration rule follows a straight line, but the price curve bends upwards. The exact value is above the line, so the rule "
             "makes the loss look too large.</p>",
        full="<p>The duration rule assumes that the price falls by the same amount for every step the yield takes. In reality the price curve flattens out. When yields are high, "
             "late payments are already worth little, so there is less left to lose.</p>"
             f"<p><b>An example:</b> a 10-year zero-coupon bond with a face value of 100 costs {tall(_pv(100, 0.04, 10), 3)} at a yield of 4%. The rule says that it falls by "
             f"{tall(_pv(100, 0.04, 10) * 10 * 0.01 / 1.04, 3)} when the yield rises to 5%. The new price is {tall(_pv(100, 0.05, 10), 3)}, so it falls by only "
             f"{tall(rund(_pv(100, 0.04, 10), 3) - rund(_pv(100, 0.05, 10), 3), 3)}.</p>"
             "<p><b>Remember:</b> the duration rule is too pessimistic. It overstates losses and understates gains.</p>",
        hjelp=HJELP_BOMMER)

statisk("durasjon-bommer-s02", tema="durasjon",
        q="<p>All yields fall by one percentage point. The duration rule says that your bond portfolio gains NOK 24 million. You own only ordinary bonds and have no "
          "short positions.</p><p>What does a full repricing show?</p>",
        alternativer=[
            R("A larger gain than NOK 24 million"),
            F("A smaller gain than NOK 24 million, because the rule exaggerates every price change",
              "The rule exaggerates losses, not gains. The exact value lies above the duration line on both sides of today's yield."),
            F("The same gain, because the shift is parallel",
              "A parallel shift is needed for the rule to make sense, but it does not make the rule exact. The price curve still bends."),
            F("A larger gain if yields are high today and a smaller gain if they are low",
              "The level of yields changes the size of the gap, not its direction. The curve bends the same way everywhere.")],
        kort="<p><b>A larger gain.</b> The exact value lies above the duration line for falls as well as for rises. So the rule understates the gain.</p>",
        full="<p>When yields fall, prices rise faster and faster. The straight duration line cannot follow that. It continues with the slope from today's yield, so it ends up below the "
             "true price.</p>"
             f"<p><b>An example:</b> a 10-year zero-coupon bond with a face value of 100 costs {tall(_pv(100, 0.04, 10), 3)} at a yield of 4%. The rule says that it gains "
             f"{tall(_pv(100, 0.04, 10) * 10 * 0.01 / 1.04, 3)} when the yield falls to 3%. The new price is {tall(_pv(100, 0.03, 10), 3)}, so the gain is "
             f"{tall(rund(_pv(100, 0.03, 10), 3) - rund(_pv(100, 0.04, 10), 3), 3)}.</p>"
             "<p><b>Remember:</b> the error always has the same sign for bonds you own. The true value is above the estimate, both up and down.</p>",
        hjelp=HJELP_BOMMER)

statisk("durasjon-bommer-s03", tema="durasjon",
        q="<p>You use the duration rule on four bonds and compare with a full repricing.</p><p>For which one is the gap largest, in percent of the price?</p>",
        alternativer=[
            R("A 25-year bond when its yield moves by 2 percentage points"),
            F("A 25-year bond when its yield moves by 0.2 percentage points",
              "The bond is right, but the shift is small. The gap grows with the square of the shift, so a shift that is ten times smaller gives a gap that is about a "
              "hundred times smaller."),
            F("A 3-year bond when its yield moves by 2 percentage points",
              "The shift is right, but a short bond has little convexity. Its price curve is almost a straight line."),
            F("A 3-year bond when its yield moves by 0.2 percentage points",
              "Both the bond and the shift are small here. This is where the duration rule works best.")],
        kort="<p><b>The long bond with the large shift.</b> The gap is about ½ × convexity × shift squared. Convexity is large for long bonds. The shift counts twice, because it is squared.</p>",
        full="<p>The formula sheet shows what the duration rule leaves out: ½ × C<sup>*</sup> × (Δy)<sup>2</sup>, in percent of the price. Two things make it large: high convexity and a "
             "large shift.</p>"
             f"<p><b>An example with zero-coupon bonds at a yield of 4%:</b> the convexity is about {tall(25 * 26 / 1.04 ** 2, 0)} for 25 years and {tall(3 * 4 / 1.04 ** 2, 0)} for 3 years. A "
             f"shift of 2 percentage points gives a correction of about {pst(0.5 * 25 * 26 / 1.04 ** 2 * 0.0004, 1)} for the long bond and {pst(0.5 * 3 * 4 / 1.04 ** 2 * 0.0004, 1)} for the "
             f"short one. With a shift of 0.2 percentage points the long bond gets only {pst(0.5 * 25 * 26 / 1.04 ** 2 * 0.000004, 2)}.</p>"
             "<p><b>Remember:</b> the duration rule is good for small shifts and short bonds. For long bonds and large shifts you need convexity or a full repricing.</p>",
        hjelp=hjelp3("This is about when the duration rule is a good approximation and when it is not.",
                     "What the rule leaves out is about ½ × C<sup>*</sup> × (Δy)<sup>2</sup>. C<sup>*</sup> is the convexity. It grows quickly with maturity.",
                     "<p><b>Step 1: compare the shifts.</b> The shift is squared in the correction.</p>"
                     "<p><b>Step 2: compare the bonds.</b> Which one has the most money far into the future?</p>"
                     "<p><b>Step 3: combine the two.</b></p>"))

statisk("durasjon-bommer-s04", tema="durasjon",
        q="<p>A fund compares the duration estimate with a full repricing. The exact value was above the estimate when yields rose. It was also above the estimate when yields fell.</p>"
          "<p>What explains this?</p>",
        alternativer=[
            R("Convexity: the price curve bends, but the rule follows a straight line"),
            F("The fund used the wrong duration: with the right one the gaps would have opposite signs",
              "A wrong duration tilts the line. Then the estimate would be too high on one side and too low on the other. Here the exact value is above on both sides."),
            F("The shift was not parallel, so some of the yields moved more than the rule assumed",
              "A shift that is not parallel can pull either way. A gap that is positive every time comes from the bend of the curve."),
            F("The coupons that the fund received between the two calculations were not counted",
              "Both calculations are done at the same point in time. No coupons are paid in between.")],
        kort="<p><b>Convexity.</b> The exact price lies above the straight duration line on both sides of today's yield. That is why the estimate is too low whether yields rise or fall.</p>",
        full="<p>The price curve is steep at low yields and flattens out at high yields. The duration line touches it at today's yield. Move to either side and the curve is above the line.</p>"
             f"<p><b>An example:</b> a 20-year zero-coupon bond at 4%. With one percentage point up, the rule says {_pst3(-20 * 0.01 / 1.04)} and the exact change is "
             f"{_pst3((1.04 / 1.05) ** 20 - 1)}. With one percentage point down, the rule says {_pst3(20 * 0.01 / 1.04)} and the exact change is {_pst3((1.04 / 1.03) ** 20 - 1)}. The exact number "
             "is higher both times.</p>"
             "<p><b>Remember:</b> convexity is good for the owner. The value falls less and rises more than the straight line says.</p>",
        hjelp=HJELP_BOMMER)

statisk("durasjon-bommer-s05", tema="durasjon",
        q="<p>Bond G and bond H have the same price, the same yield and the same duration. Bond H has higher convexity. Yields may move a lot, but you do not know which way.</p>"
          "<p>Which bond would you rather own?</p>",
        alternativer=[
            R("Bond H: it gains more when yields fall and loses less when they rise"),
            F("Bond G: low convexity means that the price moves less in both directions",
              "Convexity is not risk in both directions. More of it means larger gains and smaller losses."),
            F("It does not matter: equal duration means equal price changes for every shift",
              "Equal duration means equal changes only for tiny shifts. For large shifts the bend of the price curve decides."),
            F("Bond H, but only if you expect yields to fall",
              "Bond H is better when yields rise too, because it then loses less. You do not need a view.")],
        kort="<p><b>Bond H.</b> The two have the same slope at today's yield, but the price curve of H bends more. It is above the curve of G on both sides.</p>",
        full="<p>The two curves touch at today's yield, because price and duration are equal. From there the curve with the most convexity rises faster to the left and falls more slowly to "
             "the right.</p>"
             "<p><b>In the market this is not free.</b> Investors want convexity, so they pay for it. A bond with higher convexity normally has a slightly lower yield. In this question the "
             "yields are equal, so H is simply better.</p>"
             "<p><b>What makes convexity high?</b> For a given duration it is high when the payments are spread out in time. A mix of short and long bonds has more convexity than one "
             "bond in the middle.</p>"
             "<p><b>Remember:</b> duration says how much you lose or gain at first. Convexity says that the gains speed up and the losses slow down.</p>",
        hjelp=hjelp3("This is about what convexity means for someone who owns a bond.",
                     "ΔP/P<sub>0</sub> ≈ −D<sup>*</sup> × Δy + ½ × C<sup>*</sup> × (Δy)<sup>2</sup>. The last part is never negative.",
                     "<p><b>Step 1: compare the first part</b> of the formula for the two bonds.</p>"
                     "<p><b>Step 2: compare the second part</b> when yields rise and when they fall.</p>"
                     "<p><b>Step 3: ask whether the answer depends on the direction.</b></p>"))

HJELP_VARER = hjelp3(
    "This is about how long a hedge lasts. The duration was made zero on one particular day.",
    "Duration is an average of maturities with market values as weights. Anything that changes the maturities or the weights changes the duration.",
    "<p><b>Step 1: ask what has changed</b> since the hedge was made: time, yields or positions.</p>"
    "<p><b>Step 2: ask how this changes the maturities and the market values</b> of the long and the short side.</p>"
    "<p><b>Step 3: ask whether the two sides still balance.</b></p>")

statisk("durasjon-varer-s01", tema="durasjon",
        q="<p>One year ago you made a portfolio of zero-coupon bonds immune with a long position in 1-year bonds and a short position in 3-year bonds. The yield curve is exactly the same "
          "today. You have not traded.</p><p>Is the portfolio still immune?</p>",
        alternativer=[
            R("No, the 1-year bonds are paid out and the others are one year shorter, so the two sides no longer balance"),
            F("Yes, a portfolio with duration zero stays immune as long as the yield curve is unchanged",
              "An unchanged curve does not stop time. The maturities have changed. They are what the duration is made of."),
            F("Yes, every maturity has fallen by one year, so the changes on the long and the short side cancel out",
              "The two sides do not have the same size when you count years. The long side in 1-year bonds has even left the portfolio."),
            F("No, the market values have grown by a year of interest, which makes the duration positive",
              "If all values grew by the same percentage, the weights would be the same. It is the maturities that break the balance.")],
        kort="<p><b>No.</b> The hedge balanced today's maturities. A year later the 1-year bonds are gone and the short position has become a 2-year bond. The balance is broken.</p>",
        full="<p>Duration zero means that maturity times market value adds up to zero, with the short positions as minus. After one year each maturity is one lower and the bond that balanced "
             "the short position has been paid out.</p>"
             "<p><b>This is a standard exam question.</b> First you immunise a portfolio, then one year passes with the same curve. You must find the new duration and say whether the "
             "portfolio is still immune. The answer is no. The sign can surprise you, because the value itself can have become negative.</p>"
             "<p><b>What to do about it:</b> calculate the duration again and trade back to zero. This is called rebalancing.</p>"
             "<p><b>Remember:</b> immunisation is a photo, not a film. It is right on the day you make it.</p>",
        hjelp=HJELP_VARER)

statisk("durasjon-varer-s02", tema="durasjon",
        q="<p>You have just made your portfolio immune. The same day all yields rise by half a percentage point. You price every bond again and find a duration of 0.02 years.</p>"
          "<p>What has happened?</p>",
        alternativer=[
            R("The market values changed by different percentages, so the weights moved a little"),
            F("The hedge was wrong: a correct hedge keeps the duration at zero after every parallel shift",
              "The hedge was right at the old yields. The weights are market values. They change when yields change."),
            F("The maturities became shorter, so the portfolio must be rebalanced",
              "It happened the same day, so no maturity has changed. The market values have."),
            F("The shift was not parallel, because a parallel shift cannot change the duration",
              "All yields rose by the same amount, so it was parallel. Even then the long bonds lose more in percent than the short ones.")],
        kort="<p><b>The weights moved.</b> A long bond loses more in percent than a short bond when yields rise. So the balance between the long and the short side changes slightly.</p>",
        full="<p>Duration is measured at the yields you have now. Move the yields and every market value changes, the long bonds most. The long and the short side no longer weigh exactly the "
             "same when you multiply by the maturities.</p>"
             "<p><b>How much does it matter?</b> Very little. A duration of 0.02 years means that another shift of one percentage point moves the value by about 0.02%. The portfolio is still "
             "almost immune.</p>"
             "<p><b>Compare with time.</b> When a whole year passes, the duration can move by more than a year. That is why time is a bigger threat to the hedge than a small shift.</p>"
             "<p><b>Remember:</b> small parallel shifts leave the hedge almost intact. Large shifts and time do not.</p>",
        hjelp=HJELP_VARER)

statisk("durasjon-varer-s03", tema="durasjon",
        q="<p>A pension fund wants its bond portfolio to stay immune to interest rate risk for several years.</p><p>What must it do?</p>",
        alternativer=[
            R("Calculate the duration again from time to time and trade back to zero"),
            F("Nothing after the first trade, because a pair that costs nothing holds until the bonds mature",
              "The pair cost nothing on the first day. As time passes the maturities change and the duration leaves zero."),
            F("Hold every bond until it matures, so that price changes no longer matter",
              "The long and the short positions mature at different times. In between, the portfolio has a duration that is not zero."),
            F("Trade only when the yield curve moves, because the hedge depends on the yields alone",
              "The hedge also depends on the maturities. They change every day, even when the curve stands still.")],
        kort="<p><b>Rebalance.</b> Both time and yield changes move the duration away from zero. So the fund must calculate it again and trade back.</p>",
        full="<p>The trades that make the duration zero are right for one set of maturities and yields. Time changes the first and the market changes the second. After a while the portfolio has a "
             "duration again.</p>"
             "<p><b>In practice</b> the fund sets a limit, for example half a year. When the duration passes the limit, the fund trades a new pair with one long and one short position. Trading every day "
             "would keep the duration closer to zero, but it costs money.</p>"
             "<p><b>What rebalancing does not solve:</b> a curve that twists. Then the loss comes at once, before the fund can trade.</p>"
             "<p><b>Remember:</b> the exam wants the word rebalance and the reason: maturities and weights change.</p>",
        hjelp=HJELP_VARER)

statisk("durasjon-varer-s04", tema="durasjon",
        q="<p>A portfolio of long and short bond positions has a value of NOK 290 million and a duration of zero.</p><p>What does the duration tell you?</p>",
        alternativer=[
            R("The value hardly changes if all yields move by the same small amount today"),
            F("The value cannot fall, whatever happens to the yield curve",
              "Duration zero is not a guarantee. Large moves, moves that differ between maturities and time can all change the value."),
            F("The long and the short positions are equally large, so the portfolio is worth nothing",
              "The value is NOK 290 million. Duration zero means that values times maturities balance, not that the values do."),
            F("The portfolio earns no interest, because all the money comes back today",
              "The duration is zero because the short position balances the long ones. The portfolio still earns interest over the year.")],
        kort="<p><b>Protection against small parallel shifts today.</b> The gain on one side balances the loss on the other. It says nothing about large moves, twists or what happens next year.</p>",
        full="<p>The duration rule says that the change in value is value times duration times the shift. With a duration of zero the first effect disappears.</p>"
             "<p><b>Three limits belong to a full answer on the exam:</b></p>"
             "<ul><li>The shift must be <b>small</b>. For large shifts convexity matters.</li>"
             "<li>The shift must be <b>parallel</b>: the same change for all maturities.</li>"
             "<li>It holds <b>now</b>. As time passes the maturities change.</li></ul>"
             "<p>The portfolio is not the same as cash either. It has a value. It earns interest as the bonds come closer to maturity.</p>"
             "<p><b>Remember:</b> small, parallel, today. Say all three words when you explain what immune means.</p>",
        hjelp=hjelp3("This is about what the word immune promises and what it does not.",
                     "ΔP ≈ −P<sub>0</sub> × D × Δy/(1 + y). The rule assumes one small shift that is the same for all maturities.",
                     "<p><b>Step 1: put a duration of zero into the rule.</b> What disappears?</p>"
                     "<p><b>Step 2: ask what the rule assumes</b> about the shift.</p>"
                     "<p><b>Step 3: ask what the rule says nothing about.</b></p>"))

statisk("durasjon-varer-s05", tema="durasjon",
        q="<p>Your portfolio has long and short positions in zero-coupon bonds, a positive value and a duration of exactly zero.</p>"
          "<p>Which of these events leaves the duration at exactly zero?</p>",
        alternativer=[
            R("You double every position, both the long and the short ones"),
            F("You buy more of the shortest bond, because it has the least risk",
              "The shortest bond still has a positive duration. More of it pulls the average above zero."),
            F("One year passes and the yield curve does not move",
              "Every maturity falls by one year. The long and the short side no longer balance."),
            F("All yields rise by one percentage point",
              "The long bonds lose more in percent than the short ones. The weights change, so the duration moves a little away from zero.")],
        kort="<p><b>Doubling everything.</b> All the weights are the same as before, so the weighted average is the same: zero.</p>",
        full="<p>Duration is an average with market values as weights. It depends on the shares, not on how much money you have in total.</p>"
             "<p><b>Go through the events:</b></p>"
             "<ul><li>Double everything: every weight is unchanged. The duration is still zero.</li>"
             "<li>Buy more of one bond: its maturity gets a larger weight. The duration moves towards that maturity.</li>"
             "<li>One year passes: the maturities change.</li>"
             "<li>Yields move: the market values change by different percentages, so the weights change.</li></ul>"
             "<p>This also explains why you can immunise with a pair that costs nothing. The pair changes the shares without changing the value.</p>"
             "<p><b>Remember:</b> ask two questions. Did any maturity change? Did any weight change? If both answers are no, the duration is the same.</p>",
        hjelp=HJELP_VARER)

HJELP_PARA = hjelp3(
    "This is about curves that do not shift in parallel. A duration of zero assumes that all yields move by the same amount.",
    "Look at each position alone. A bond you own gains when its own yield falls. A bond you are short costs you money when its own yield falls.",
    "<p><b>Step 1: find out which yields move</b> and in which direction.</p>"
    "<p><b>Step 2: for each of them, ask if you are long or short</b> the bond with that maturity.</p>"
    "<p><b>Step 3: add the effects.</b> Without a parallel shift they need not cancel out.</p>")

statisk("durasjon-parallell-s01", tema="durasjon",
        q="<p>Your bond portfolio has a duration of zero. In total you are long 1-year and 2-year zeros and short 3-year zeros. Then the 3-year yield falls, while the two other yields stay "
          "where they are.</p>"
          "<p>What happens to the value of your portfolio?</p>",
        alternativer=[
            R("It falls, because the bond you are short becomes more expensive"),
            F("Nothing, because the duration of the portfolio is zero",
              "Duration zero protects against shifts that are the same for all maturities. Here only one yield moves."),
            F("It rises, because bond prices go up when yields fall",
              "The price goes up, but you owe that bond. A higher price is a loss for the one who is short."),
            F("It rises, because a short position in a bond gains when its yield falls",
              "A short position gains when the price falls, so when the yield rises. Here the yield falls.")],
        kort="<p><b>It falls.</b> The price of the 3-year zero rises. You are short that bond, so what you owe grows. Nothing on the long side makes up for it.</p>",
        full="<p>The hedge works like a seesaw. When all yields fall together, the bonds you own gain and the bond you are short costs you the same amount. Here only the short side moves.</p>"
             f"<p><b>An example:</b> you are short 3-year zeros with a face value of 200. The 3-year yield falls from 4.0% to 3.5%. What you owe grows from "
             f"{tall(_pv(200, 0.04, 3), 3)} to {tall(_pv(200, 0.035, 3), 3)}. That is a loss of {tall(rund(_pv(200, 0.035, 3), 3) - rund(_pv(200, 0.04, 3), 3), 3)}. The other zeros are worth the "
             "same as before.</p>"
             "<p><b>Say this on the exam:</b> immunisation protects against small parallel shifts. A curve that becomes flatter or steeper can still cost you money.</p>"
             "<p><b>Remember:</b> look at the yield of the bond you are short. A fall in that yield is your risk.</p>",
        hjelp=HJELP_PARA)

statisk("durasjon-parallell-s02", tema="durasjon",
        q="<p>You have immunised a portfolio of 1-year, 2-year and 3-year zeros. Then you learn that the 1-year and the 2-year yields have both risen by 0.4 percentage points. You have not seen "
          "the 3-year yield yet.</p><p>Without calculations: which change in the 3-year yield would leave the portfolio close to immune?</p>",
        alternativer=[
            R("A rise of about 0.4 percentage points, the same as for the others"),
            F("No change, because the hedge only used the two shorter bonds",
              "The 3-year bond is part of the portfolio. The hedge balances all three, so its yield matters as well."),
            F("A fall of about 0.4 percentage points, to make up for the other two",
              "That would be a twist of the curve. The hedge assumes that all yields move the same way by the same amount."),
            F("A rise of about 1.2 percentage points, because the bond has three times the maturity",
              "The maturity is already in the duration. The hedge needs equal changes in the yields, not changes that grow with maturity.")],
        kort="<p><b>About the same rise.</b> The portfolio is immune to parallel shifts. So the best guess is that the third yield moved by the same amount as the other two.</p>",
        full="<p>The hedge was built on one assumption: every yield changes by the same small amount. Two of them have risen by 0.4 percentage points. For the shift to be parallel, the third one must do "
             "the same.</p>"
             "<p><b>Is it exactly immune then?</b> Almost. After a real shift the weights have moved a little, so the duration is close to zero but not equal to zero. If the question wants the "
             "exact yield, you must solve for the market value that makes maturity times market value add up to zero.</p>"
             "<p><b>The exam has asked for both:</b> the exact yield with Solver and your best guess without it. The best guess needs only one sentence about parallel shifts.</p>"
             "<p><b>Remember:</b> immune and parallel belong together. When you hear one word, use the other.</p>",
        hjelp=hjelp3("This is about which kind of shift the hedge was made for.",
                     "Immunised means that value times duration is zero for the whole portfolio. The rule behind it uses one Δy for all maturities.",
                     "<p><b>Step 1: ask what the duration rule assumes</b> about the changes in the yields.</p>"
                     "<p><b>Step 2: look at the two changes you know.</b></p>"
                     "<p><b>Step 3: decide what the third one must be</b> for the assumption to hold.</p>"))

statisk("durasjon-parallell-s03", tema="durasjon",
        q="<p>The 1-year yield stays where it is. The 5-year yield rises by 0.7 percentage points and the 10-year yield by 1.1 percentage points. You own bonds with all three maturities.</p>"
          "<p>How do you find the change in the value of your portfolio?</p>",
        alternativer=[
            R("Price every bond again with its own new yield and compare with the old value"),
            F("Use the duration of the portfolio and the average of the three changes",
              "The duration rule uses one shift for everything. The average is wrong when the bonds with most value times maturity have another change than the rest."),
            F("Use the duration of the portfolio and the largest of the three changes",
              "That gives a loss that is too large. The 1-year bond has not changed in value at all."),
            F("Use the duration of the portfolio and add the convexity part",
              "Convexity repairs the error from a large shift. It does not repair the error from yields that move by different amounts.")],
        kort="<p><b>Full repricing.</b> The duration rule has only one Δy. When each maturity has its own change, you must discount each payment with its own new yield.</p>",
        full="<p>The portfolio duration is one number that sums up all the payments. That works when all yields move together. When they do not, the change depends on which bond sits at which "
             "maturity.</p>"
             "<p><b>What to do:</b> make a table with maturity, face value, old yield and new yield. Price each bond twice and add up. The difference between the two sums is the change in value.</p>"
             "<p><b>A shortcut</b> that is allowed when the shifts are small: use the duration rule on each zero-coupon bond alone, with its own change in yield, then add. But never on the "
             "portfolio as a whole.</p>"
             "<p><b>Remember:</b> one duration needs one shift. Several shifts need several calculations.</p>",
        hjelp=hjelp3("This is about what to do when the yields move by different amounts.",
                     "ΔP ≈ −P<sub>0</sub> × D × Δy/(1 + y) has one Δy. Exact pricing uses y<sub>t</sub> for each maturity.",
                     "<p><b>Step 1: count the shifts.</b> Is there one or several?</p>"
                     "<p><b>Step 2: ask whether one number can stand for all of them.</b></p>"
                     "<p><b>Step 3: pick the method that treats each maturity by itself.</b></p>"))

statisk("durasjon-parallell-s04", tema="durasjon",
        q="<p>Your portfolio has a duration of zero. It is long 1-year zeros and short 5-year zeros. Then the 1-year yield falls and the 5-year yield rises, so the curve becomes steeper.</p>"
          "<p>What happens to the value of your portfolio?</p>",
        alternativer=[
            R("It rises, because both the long and the short position gain"),
            F("It does not change, because the fall in one yield cancels out the rise in the other",
              "The two effects would cancel out if both yields moved the same way. Here you gain on both sides."),
            F("It falls, because long bonds lose the most when yields rise",
              "The long bond does lose value, but you are short that bond. Its lower price is a gain for you."),
            F("It does not change, because the portfolio is immune",
              "It is immune to small parallel shifts. A steeper curve is not a parallel shift.")],
        kort="<p><b>It rises.</b> The 1-year zeros you own become worth more. The 5-year zeros you owe become worth less. Both are good for you.</p>",
        full="<p>In a parallel shift the two sides pull in opposite directions. The hedge makes them equally strong. In a twist they can pull in the same direction.</p>"
             "<p><b>Take the sides one by one:</b></p>"
             "<ul><li>Long 1-year: the yield falls, the price rises. Gain.</li>"
             "<li>Short 5-year: the yield rises, the price falls. You owe less. Gain.</li></ul>"
             "<p><b>The opposite twist</b> hurts on both sides. If the short yield rises and the long yield falls, you lose twice. So this portfolio is a bet on a steeper curve, even though its "
             "duration is zero.</p>"
             "<p><b>Remember:</b> duration zero removes the risk that all yields move together. It does not remove the risk that the curve changes shape.</p>",
        hjelp=HJELP_PARA)

statisk("durasjon-parallell-s05", tema="durasjon",
        q="<p>Two funds have the same value and both have a duration of zero. After a change in the yield curve one fund has lost NOK 1.4 million and the other NOK 0.5 million.</p>"
          "<p>How is this possible?</p>",
        alternativer=[
            R("The yields moved by different amounts and the two funds have their positions at different maturities"),
            F("One of the durations must be wrong, because equal durations always give equal changes in value",
              "Equal durations give equal changes only for small parallel shifts. When the curve twists, the positions behind the duration matter."),
            F("Yields rose. A duration of zero only protects when yields fall",
              "The protection works both ways for small parallel shifts. What matters is whether all yields moved by the same amount."),
            F("The fund with the larger loss holds more bonds. Each bond adds to the interest rate risk",
              "The number of bonds does not matter. Risk comes from the size of the positions and from their maturities.")],
        kort="<p><b>The shift was not parallel.</b> Duration zero can be reached with many different positions. Each of them reacts in its own way when the curve changes shape.</p>",
        full="<p>There are many ways to get a duration of zero. One fund may be long 1-year and short 3-year bonds, another long 2-year and short 10-year bonds. For a small parallel shift they behave "
             "the same. For other shifts they do not.</p>"
             "<p><b>So what does duration hide?</b> It is one number for the whole portfolio. It does not tell you where on the curve your long and short positions sit.</p>"
             "<p><b>This has been asked on an exam:</b> two portfolios with the same value and the same duration lost different amounts when all yields jumped to one common level. The "
             "answer is short: duration only covers small parallel shifts. The two portfolios have their money at different maturities.</p>"
             "<p><b>Remember:</b> same duration does not mean same portfolio.</p>",
        hjelp=HJELP_PARA)

_d6 = [_obl(6, c, 0.04)[1] for c in (0, 2, 7)]
_d8 = [_obl(8, 5, i)[1] for i in (0.03, 0.06)]
_dny = _obl(2, 8, 0.04)[1]
_mv3 = [100 / 1.03, 100 / 1.035 ** 2, 100 / 1.04 ** 3]
_d4 = [_obl(4, c, 0.04) for c in (3, 9)]
_g4 = [_obl(4, c, 0.03)[0] / p[0] - 1 for c, p in zip((3, 9), _d4)]

HJELP_RANG = hjelp3(
    "This is about comparing durations by reasoning. You do not need to calculate anything.",
    "Duration is the average waiting time for the money, with present values as weights. Money that comes early pulls it down. Money that comes late pulls it up.",
    "<p><b>Step 1: ask when the money comes</b> in each case.</p>"
    "<p><b>Step 2: ask which payments weigh the most.</b> The weights are present values.</p>"
    "<p><b>Step 3: decide which way the average is pulled.</b></p>")

statisk("durasjon-rang-s01", tema="durasjon",
        q="<p>Three bonds mature in six years and have the same yield to maturity. Bond K pays no coupon, bond L pays a coupon of 2% and bond M pays a coupon of 7%.</p>"
          "<p>What is the order from longest to shortest duration?</p>",
        alternativer=[
            R("K, L, M"),
            F("M, L, K", "You ranked by the size of the coupon. A higher coupon gives more money early. That makes the duration shorter."),
            F("They are equal, because all three mature in six years", "Maturity is only the date of the last payment. The coupons on the way pull the average waiting time down."),
            F("L, M, K", "You put the zero-coupon bond last. It is the one with the longest wait, because all its money comes at maturity.")],
        kort="<p><b>K, L, M.</b> The higher the coupon, the more of the money comes early. That pulls the average waiting time down. Without coupons the duration equals the maturity.</p>",
        full="<p>Duration is the average waiting time for the money. Bond K gives everything after six years, so its duration is exactly six years. Bond L gives a little on the way and bond M more.</p>"
             f"<p><b>With numbers,</b> at a yield of 4%: K has a duration of {tall(_d6[0], 3)} years, L of {tall(_d6[1], 3)} and M of {tall(_d6[2], 3)}.</p>"
             "<p><b>What it means:</b> when yields rise by the same amount, K loses the most in percent and M the least. The same ranking holds when yields fall: K gains the most.</p>"
             "<p><b>Remember:</b> same maturity and same yield: lower coupon, longer duration.</p>",
        hjelp=HJELP_RANG)

statisk("durasjon-rang-s02", tema="durasjon",
        q="<p>An 8-year bond pays a coupon of 5%. Its yield to maturity rises from 3% to 6%.</p><p>Without calculations: what happens to its duration?</p>",
        alternativer=[
            R("It becomes shorter, because the late payments lose the most in present value"),
            F("It becomes longer, because the price falls and duration is divided by the price",
              "The price falls, but the present values in the sum fall as well. The late ones fall the most. That pulls the average down."),
            F("It does not change, because the payments still come on the same dates",
              "The dates are the same, but the weights are present values. They change when the yield changes."),
            F("It becomes shorter, because the coupons are paid out earlier than before",
              "The coupon dates do not move. The weights do: the late payments count less than before.")],
        kort="<p><b>Shorter.</b> A higher yield hits the late payments hardest. They get less weight, so the average waiting time falls.</p>",
        full="<p>The dates are the same, but each date is weighted with its present value. When the yield rises, a payment in year 8 loses far more value than a payment in year 1. The balance point "
             "moves to the left.</p>"
             f"<p><b>With numbers:</b> the duration is {tall(_d8[0], 3)} years at a yield of 3% and {tall(_d8[1], 3)} years at a yield of 6%.</p>"
             "<p><b>What it means:</b> after a rise in yields the bond reacts a little less to the next change. After a fall it reacts a little more. That is one reason why the duration of a "
             "portfolio must be calculated again when yields have moved.</p>"
             "<p><b>One exception:</b> a zero-coupon bond has only one payment, so its duration is the maturity whatever the yield is.</p>"
             "<p><b>Remember:</b> higher yield, shorter duration.</p>",
        hjelp=HJELP_RANG)

statisk("durasjon-rang-s03", tema="durasjon",
        q="<p>Your bond portfolio has a duration of 2.7 years. You receive new money and buy a 2-year bond with a coupon of 8%.</p>"
          "<p>Without calculations: what happens to the duration of the portfolio?</p>",
        alternativer=[
            R("It falls, because the new bond has a duration below 2 years"),
            F("It rises, because more money is now exposed to interest rates",
              "More money means larger changes in NOK. Duration measures the change in percent. That depends on the average."),
            F("It does not change, because you did not sell anything",
              "The old bonds are the same, but they now weigh less. The new bond pulls the average towards its own duration."),
            F("It rises to 4.7 years, because durations are added together",
              "Durations are averaged with market values as weights. They are never added.")],
        kort="<p><b>It falls.</b> A bond that matures in two years and pays coupons has a duration below 2. That is lower than 2.7, so it pulls the average down.</p>",
        full="<p>The new duration is a weighted average of 2.7 and the duration of the new bond. An average always ends up between the two numbers.</p>"
             "<p><b>You do not need the exact duration of the new bond.</b> The last payment comes after two years and some of the money comes earlier. So the duration must be below 2 years. Then it is "
             f"below 2.7 as well. At a yield of 4% it is {tall(_dny, 3)} years.</p>"
             "<p><b>This is a typical exam sentence:</b> will the duration of the portfolio go up or down when you add this bond? Compare the duration of the new bond with the duration you have. The "
             "size of the purchase decides how far the average moves, not in which direction.</p>"
             "<p><b>Remember:</b> below the average pulls down, above the average pulls up.</p>",
        hjelp=HJELP_RANG)

statisk("durasjon-rang-s04", tema="durasjon",
        q="<p>You hold one zero-coupon bond of each maturity: 1, 2 and 3 years. The face values are equal, all yields are positive and the yield curve slopes upwards.</p>"
          "<p>Without calculations: what is the duration of the portfolio?</p>",
        alternativer=[
            R("A little below 2 years"),
            F("Exactly 2 years", "That is the plain average. The weights are market values. They are not equal even though the face values are."),
            F("A little above 2 years", "That would need the 3-year bond to have the largest market value. It has the smallest, because it is discounted for the longest time."),
            F("Exactly 3 years", "That is the maturity of the longest bond. The two other bonds pay earlier and pull the average down.")],
        kort="<p><b>A little below 2 years.</b> The 3-year bond is worth the least today and the 1-year bond the most. So the average is pulled slightly towards the short end.</p>",
        full="<p>With equal weights the average of 1, 2 and 3 is 2. But the weights are market values. The longer you wait for 100, the less it is worth today.</p>"
             f"<p><b>With numbers,</b> at yields of 3.0%, 3.5% and 4.0%: the bonds are worth {tall(_mv3[0], 3)}, {tall(_mv3[1], 3)} and {tall(_mv3[2], 3)}. The duration is "
             f"{tall((_mv3[0] + 2 * _mv3[1] + 3 * _mv3[2]) / sum(_mv3), 3)} years.</p>"
             "<p><b>Use this as a check on the exam.</b> The portfolio in the exam question often looks like this one. If your answer is above the plain average of the maturities, you have made a "
             "mistake. The answer should be only slightly below it, because yields are low.</p>"
             "<p><b>Remember:</b> equal face values do not mean equal weights.</p>",
        hjelp=HJELP_RANG)

statisk("durasjon-rang-s05", tema="durasjon",
        q="<p>Bond P pays a coupon of 3% and bond Q pays a coupon of 9%. Both mature in four years and have a yield to maturity of 4%. All yields fall by one percentage point.</p>"
          "<p>Without calculations: which bond gains the most in percent?</p>",
        alternativer=[
            R("Bond P: its lower coupon gives it the longer duration"),
            F("Bond Q: it pays more money, so there is more that can rise in value",
              "More money gives a larger change in NOK, but the question is about percent. Then the waiting time decides."),
            F("They gain the same, because both have the same maturity and the same yield",
              "The maturity is the same but the coupons are not. Bond Q gets more of its money early, so it reacts less."),
            F("Bond Q: it trades above its face value. Such bonds react more to yields",
              "A price above face value comes from a high coupon. A high coupon makes the duration shorter, so the bond reacts less.")],
        kort="<p><b>Bond P.</b> The percentage change depends on the duration. A low coupon means that more of the value sits in the last payment, so P has the longer duration.</p>",
        full="<p>The percentage change is about minus duration times the shift, divided by 1 plus the yield. Both bonds have the same yield and the same shift, so only the durations differ.</p>"
             f"<p><b>With numbers:</b> the duration is {tall(_d4[0][1], 3)} years for P and {tall(_d4[1][1], 3)} years for Q. When the yield falls to 3%, P gains {_pst3(_g4[0])} and Q "
             f"{_pst3(_g4[1])}.</p>"
             "<p><b>If you expect yields to fall,</b> you want the bond with the longest duration. If you expect them to rise, you want the shortest one, or a portfolio with negative "
             "duration.</p>"
             "<p><b>Remember:</b> percent follows duration. NOK follows duration times value.</p>",
        hjelp=HJELP_RANG)
