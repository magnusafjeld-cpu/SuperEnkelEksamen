# -*- coding: utf-8 -*-
"""Eksamensoppgaver FIE400, del 1: porteføljer, indeksmodellen, CAPM og APT.

   ov-nytte1  nytte og rangering, en annen nyttefunksjon, Sharpe-raten, y* for to
              investorer. Bygd etter vår 2024 og vår 2026, oppgave 1.
   ov-sim1    indeksmodellen: de ti stegene for hånd og hele porteføljen. Bygd etter
              vår 2026, oppgave 2.
   ov-capm1   CAPM: beta eller r_f, forventet avkastning og kurs, to investorer, «er
              dette mulig i CAPM». Bygd etter vår 2024 oppgave 2 og høst 2025 oppgave 3.
   ov-apt1    to faktorer: r_f, faktorporteføljene, arbitrasje med beløp og gevinst
              under to faktorutfall. Bygd etter vår 2023 og høst 2026, oppgave 3.

   Oppgavene med Solver ligger i excel.py.

   Hver oppgave trekker tallene, regner svaret, regner det en gang til med en annen
   metode (_lik) og skriver teksten til slutt. Slår de to metodene ikke til, stopper
   byggeren. Det som er gitt i casen, varierer med formen (_former).
"""
import itertools
import math
from fractions import Fraction as Br

from ov_lib import *  # noqa: F401,F403


# ---------------------------------------------------------------------------
# Hjelpere: tallformat, tabeller, feller og former
# ---------------------------------------------------------------------------
def _et(x, lo=0, hi=4):
    """Tall med så få desimaler som trengs: 0.75, 1.5, 2."""
    for d in range(lo, hi + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, hi)


def _ep(x, hi=3):
    """Brøk til prosent med så få desimaler som trengs: 0.08 gir «8%», 0.375 gir «37.5%»."""
    return _et(x * 100, 0, hi) + "%"


def _A(n):
    return f"A&nbsp;=&nbsp;{_et(n)}"


HR = ' style="text-align:right;text-transform:none"'
HV = ' style="text-transform:none"'


def _tab(hode, rader, klasse="data"):
    """Tabell der første kolonne er navnet og resten er tall."""
    h = "".join(f"<th{HR if i else HV}>{c}</th>" for i, c in enumerate(hode))
    b = "".join("<tr>" + "".join(f'<td class="n">{c}</td>' if i else f"<td>{c}</td>" for i, c in enumerate(rad))
                + "</tr>" for rad in rader)
    return f'<table class="{klasse}"><tr>{h}</tr>{b}</table>'


def _pen(x, d):
    """Sant når x har høyst d desimaler."""
    return abs(x * 10 ** d - round(x * 10 ** d)) < 1e-6


def _lik(a, b, hva, tol=1e-9):
    """To metoder skal gi samme svar. Gjør de ikke det, er det en programfeil, ikke et dårlig trekk."""
    if abs(a - b) > tol * max(1, abs(a), abs(b)):
        raise ValueError(f"to metoder er uenige om {hva}: {a} mot {b}")


def _ff(svar, feller, luft=0.02):
    """En felle som ligger for nær svaret (2 % eller to toleranser), gir nye tall. Gir to feil samme tall,
       beholdes den første, så teksten i den første må stemme uansett hvilken feil som ble gjort. None tas
       bort. luft er mindre for kurser, der en feil i avkastningen bare flytter kursen litt."""
    ut = []
    for f in feller:
        if f is None:
            continue
        t = svar[f.i]
        rel = t.rel if t.rel is not None else (None if t.abs is not None else 0.002)
        for mål in [t.verdi] + list(t.alt):
            tol = max(t.abs or 0, (rel or 0) * abs(mål))
            if abs(f.verdi - mål) <= max(2 * tol, luft * abs(mål)) + 1e-12:
                raise Avvis("en felle ligger for nær svaret")
        if not any(g.i == f.i and abs(g.verdi - f.verdi) <= 2 * max(t.abs or 0, (rel or 0) * abs(g.verdi)) + 1e-12
                   for g in ut):
            ut.append(f)
    return ut


def _former(former, forsøk=20000):
    """Formene går på rundgang: variant 1 får den første, variant 2 den neste. Tallene trekkes til de
       er gode, så en form som ofte gir Avvis, ikke blir borte."""
    teller = [0]

    def dek(lag):
        def fn(r):
            form = former[teller[0] % len(former)]
            for _ in range(forsøk):
                try:
                    ov = lag(r, form)
                except Avvis:
                    continue
                teller[0] += 1
                return ov
            raise Avvis(f"fant ingen gode tall for formen {form}")
        return fn
    return dek


def _prøv(lag, forsøk=400):
    """Trekker ett ledd om igjen til det går opp, uten å forkaste resten av oppgaven."""
    for _ in range(forsøk):
        try:
            return lag()
        except Avvis as e:
            sist = e
    raise sist


def _liste(ord_, og="and"):
    """«Birch, Cedar and Maple»."""
    ord_ = list(ord_)
    return ord_[0] if len(ord_) == 1 else ", ".join(ord_[:-1]) + f" {og} " + ord_[-1]


FOND = ["Alder", "Aspen", "Birch", "Cedar", "Hazel", "Juniper", "Linden", "Maple", "Rowan", "Willow"]


def _fondsnavn(r, n):
    """n navn med hver sin forbokstav, så de kan forkortes på papiret."""
    while True:
        v = r.sample(FOND, n)
        if len({x[0] for x in v}) == n:
            return v


# ---------------------------------------------------------------------------
# ov-nytte1 · Nytte, Sharpe-raten og y* for to investorer
# ---------------------------------------------------------------------------
# (hva tabellen gir, (a, b) i den andre nyttefunksjonen U = aE(r) − bAσ², plassen til fondet med høyest
# Sharpe-rate når fondene står etter risiko: 0 er det tryggeste og 2 det mest risikable). Teller risiko mer
# enn før (2b > a), må plassen være 2. Ellers ligger det tryggeste fondet alt øverst, og (b) er avgjort i (a).
NYTTEFORMER = [
    ("sigma", (1.5, 0.25), 1), ("varians", (1, 1), 2), ("premie", (2, 0.5), 1), ("kurs", (1, 0.25), 1),
    ("sigma", (0.5, 0.5), 2), ("varians", (1.5, 0.5), 1), ("premie", (1, 0.75), 2), ("kurs", (1.5, 0.25), 2),
    ("sigma", (1, 0.25), 0), ("varians", (2, 0.5), 0), ("premie", (0.5, 0.5), 2), ("kurs", (1, 1), 2),
]
SIGMAER = [8, 10, 12, 14, 15, 16, 18, 20, 22, 24, 25, 28, 30, 35]
# Hvor stor risikoaversjon den nye funksjonen svarer til i den vanlige: A' = (2b/a)A.
AVERSJON = {Br(1, 3): "a third of the risk aversion", Br(1, 2): "half the risk aversion",
            Br(2, 3): "two thirds of the risk aversion", Br(3, 2): "1.5 times the risk aversion",
            Br(2): "twice the risk aversion"}


def _funksjon(a, b):
    """«1.5E(r) − 0.25Aσ²»."""
    return f"{'' if a == 1 else _et(a)}E(r) − {'' if b == 1 else _et(b)}Aσ²"


def _vektendring(a, b):
    """Setningen om hva som skjer med de to vektene i nyttefunksjonen."""
    def flytt(ny, gml):
        return f"goes {'up' if ny > gml else 'down'} from {_et(gml)} to {_et(ny)}"
    if a == 1:
        return f"The weight on expected return is still 1. The weight on risk {flytt(b, 0.5)}."
    if b == 0.5:
        return f"The weight on expected return {flytt(a, 1)}. The weight on risk is still 0.5."
    return f"The weight on expected return {flytt(a, 1)} and the weight on risk {flytt(b, 0.5)}."


@oppgave("ov-nytte1", tema="nytte", tittel="Three funds and two investors", antall=12, sjanger="allokering",
         kilde="Spring 2024 Q1, Spring 2026 Q1")
@_former(NYTTEFORMER)
def _(r, form):
    gitt, (ka, kb), b = form                               # b er fondet med høyest Sharpe-rate
    rf = r.choice([1, 1.5, 2, 2, 2.5, 3, 4]) / 100
    E = [x / 100 for x in sorted(r.sample([4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 9, 10, 11, 12, 13, 14, 15], 3))]
    sb = r.choice([[10, 12, 15], [15, 20, 25], [20, 25, 30]][b])
    under, over = [x for x in SIGMAER if x < sb], [x for x in SIGMAER if x > sb]
    s = [x / 100 for x in sorted(r.sample(under, b) + [sb] + r.sample(over, 2 - b))]
    A = r.choice([(2, 4), (2, 4), (2, 5), (3, 5), (3, 6), (2, 6), (4, 8), (2, 3)])
    if E[0] < rf + 0.015:
        raise Avvis("det sikreste fondet må lønne seg")
    rp = [e - rf for e in E]
    v = [x * x for x in s]

    def nytte(i, a_, wE=1.0, wV=0.5):
        return wE * E[i] - wV * a_ * v[i]

    def rang(a_, wE=1.0, wV=0.5, luft=0.002):
        u = sorted(range(3), key=lambda i: -nytte(i, a_, wE, wV))
        n = [nytte(i, a_, wE, wV) for i in u]
        if n[0] - n[1] < luft or n[1] - n[2] < luft:
            raise Avvis("to fond er nesten like gode")
        return u

    R = [rang(a_) for a_ in A]
    if R[0] == R[1]:
        raise Avvis("vil ha to ulike rangeringer")
    if any(not _pen(nytte(i, a_), 4) for i in range(3) for a_ in A) or min(nytte(R[k][0], A[k]) for k in (0, 1)) < 0.005:
        raise Avvis("nytten skal ha høyst fire desimaler og den beste være positiv")
    N = [rang(a_, ka, kb) for a_ in A]                    # rangeringene med den nye funksjonen
    if N == R:
        raise Avvis("den nye funksjonen skal flytte minst ett fond")
    # (b) spør hvilken investor som lettest får det mest risikable (eller tryggeste) fondet øverst. Da kan
    # fondet ikke ligge øverst fra før hos noen av dem, og fondet i den andre enden må ha noe å falle på.
    opp, ned, først_ute = (2, 0, 0) if ka > 2 * kb else (0, 2, 1)
    if R[først_ute][0] == opp or all(u[2] == ned for u in R):
        raise Avvis("svaret i (b) skal ikke stå i rangeringene fra (a)")

    S = [p / x for p, x in zip(rp, s)]
    if max(range(3), key=lambda i: S[i]) != b:
        raise Avvis("et annet fond har høyest Sharpe-rate")
    if sorted(S)[2] - sorted(S)[1] < 0.03 or sorted(S)[1] - sorted(S)[0] < 0.01 or not 0.2 <= S[b] <= 0.65:
        raise Avvis("Sharpe-ratene er for like")
    y = [rp[b] / (a_ * v[b]) for a_ in A]
    if any(not _pen(q * 100, 1) or not 0.15 <= q <= 2.5 or abs(q - 1) < 0.02 for q in y):
        raise Avvis("vil ha pene andeler")

    # (e) den andre nyttefunksjonen for én av investorene
    mindre = ka / (2 * kb) > 1                             # sant når risiko teller mindre enn før
    kand = [k for k in (0, 1) if _pen(y[k] * ka / (2 * kb) * 100, 2) and 0.15 <= y[k] * ka / (2 * kb) <= 2.0]
    if not kand:
        raise Avvis("ingen pen andel med den nye funksjonen")
    e = kand[-1] if mindre else kand[0]
    yN = ka * rp[b] / (2 * kb * A[e] * v[b])
    if abs(yN - 1) < 0.02:
        raise Avvis("andelen er 1")
    EC, sC = rf + yN * rp[b], yN * s[b]
    if not _pen(EC * 100, 3) or not _pen(sC * 100, 3) or sC > 0.5:
        raise Avvis("vil ha pene tall for porteføljen")

    # (f) investoren som rangerte et annet fond øverst i (a)
    ulikt = [k for k in (0, 1) if R[k][0] != b]
    if not ulikt:
        raise Avvis("begge rangerer det beste fondet øverst")
    f = ulikt[-1]
    fav = R[f][0]
    tryggere = s[fav] < s[b]                               # favoritten er tryggere enn det beste fondet

    # Kontroll: nytten i (d) og (e) regnes på et fint rutenett av andeler, uten formelen.
    for k, (wE, wV, svar) in enumerate([(1, 0.5, y[0]), (1, 0.5, y[1]), (ka, kb, yN)]):
        a_ = A[k] if k < 2 else A[e]
        best = max(range(0, 30001), key=lambda n: wE * (rf + n / 10000 * rp[b]) - wV * a_ * (n / 10000) ** 2 * v[b])
        _lik(best / 10000, svar, "y*", 2e-4)
    _lik(rf + S[b] ** 2 / (2 * A[f]), rf + y[f] * rp[b] - 0.5 * A[f] * (y[f] * s[b]) ** 2, "nytten av miksen")
    if (y[f] < 1) != tryggere or rf + S[b] ** 2 / (2 * A[f]) <= nytte(fav, A[f]):
        raise ValueError("forklaringen i (f) holder ikke")

    navn = sorted(_fondsnavn(r, 3)) if r.random() < 0.5 else _fondsnavn(r, 3)
    rekke = [0, 1, 2]
    if r.random() < 0.5:
        r.shuffle(rekke)                                   # rekkefølgen i tabellen
    X, Y = navn[b], navn[fav]
    trygg, vill = navn[0], navn[2]

    def rangtekst(u):
        return ", ".join(navn[i] for i in u)

    # Casen. Tabellen gir E(r) og risiko på fire måter.
    if gitt == "kurs":
        for _ in range(500):
            P0 = [r.choice([20, 25, 40, 50, 80, 100, 120, 150, 200]) for _ in range(3)]
            D = [r.choice([0.5, 1, 1.5, 2, 2.5, 3, 4, 5]) for _ in range(3)]
            P1 = [p * (1 + x) - d for p, x, d in zip(P0, E, D)]
            if len(set(P0)) == 3 and all(_pen(p, 1) and p > q0 and 0.01 <= d / q0 <= 0.04 for p, q0, d in zip(P1, P0, D)):
                break
        else:
            raise Avvis("vil ha pene kurser som stiger")
        Eu = [p / q0 - 1 for p, q0 in zip(P1, P0)]          # uten utbyttet
        tabell = _tab(["Fund", "Price today", "Expected price in one year", "Expected dividend in one year", "σ"],
                      [[navn[i], "$" + _et(P0[i], 0, 2), "$" + tall(P1[i], 2), "$" + tall(D[i], 2), _ep(s[i])] for i in rekke])
    elif gitt == "varians":
        tabell = _tab(["Fund", "E(r)", "Variance σ²"], [[navn[i], _ep(E[i]), _et(v[i])] for i in rekke])
    elif gitt == "premie":
        tabell = _tab(["Fund", "Risk premium", "σ"], [[navn[i], _ep(rp[i]), _ep(s[i])] for i in rekke])
    else:
        tabell = _tab(["Fund", "E(r)", "σ"], [[navn[i], _ep(E[i]), _ep(s[i])] for i in rekke])
    forklar = {"sigma": "E(r) is the expected return and σ is the standard deviation.",
               "varians": "E(r) is the expected return. The last column shows the variance, not the standard deviation.",
               "premie": "The risk premium is the expected return minus the risk-free rate. σ is the standard deviation.",
               "kurs": "The dividend is paid at the end of the year. σ is the standard deviation of the return."}[gitt]
    case = (f"<p>You can choose between three risky funds and a risk-free asset that pays {_ep(rf)}. All numbers are annual.</p>"
            f"{tabell}<p>{forklar}</p>"
            f"<p>Two investors have the utility function U = E(r) − 0.5Aσ², where A is the risk aversion. One has {_A(A[0])} "
            f"and the other has {_A(A[1])}. Both can lend and borrow at the risk-free rate.</p>"
            f"<p>Give utilities with four decimals and Sharpe ratios with three.</p>")

    # Hvor E(r) kommer fra når tabellen ikke gir den
    fraA = fraX = ""
    if gitt == "kurs":
        start = ("<p><b>Step 1: find the expected returns.</b> E(r) = (expected price + dividend)/price today − 1. "
                 + " ".join(f"{navn[i]}: ({tall(P1[i], 2)} + {tall(D[i], 2)})/{_et(P0[i], 0, 2)} − 1 = {_ep(E[i])}." for i in rekke) + "</p>")
        fraA = "<p>From (a): the expected returns are " + _liste([f"{_ep(E[i])} for {navn[i]}" for i in rekke]) + ".</p>"
        fraX = f" Its expected return is {_ep(E[b])}."
    elif gitt == "premie":
        start = (f"<p><b>Step 1: find the expected returns.</b> Add the risk-free rate of {_ep(rf)} to each risk premium. "
                 + " ".join(f"{navn[i]}: {_ep(E[i])}." for i in rekke) + "</p>")
    elif gitt == "varians":
        start = ("<p><b>Step 1: look at what you have.</b> The formula uses σ² and the table already shows it. Do not square it again.</p>")
    else:
        start = "<p><b>Step 1: use decimals.</b> Write 8% as 0.08 and square σ, not the percentage.</p>".replace("8% as 0.08", f"{_ep(s[1])} as {_et(s[1])}")

    # ---- (a)
    svarA = [T(f"Highest utility, {_A(A[k])}", nytte(R[k][0], A[k]), abs=0.00051) for k in (0, 1)]
    fA = []
    for k in (0, 1):
        a_ = A[k]
        fA += [Felle(max(E[i] - a_ * v[i] for i in range(3)), "You left out the 0.5 in front of Aσ².", k),
               Felle(nytte(R[1 - k][0], a_), f"This is the utility of {navn[R[1 - k][0]]} for this investor. Another fund gives more.", k)
               if R[0][0] != R[1][0] else None]
        if gitt == "varians":
            fA.append(Felle(max(E[i] - 0.5 * a_ * v[i] ** 2 for i in range(3)), "You squared the variance. The table already shows σ².", k))
        else:
            fA.append(Felle(max(E[i] - 0.5 * a_ * s[i] for i in range(3)), "You did not square σ.", k))
        if gitt == "premie":
            fA.append(Felle(max(rp[i] - 0.5 * a_ * v[i] for i in range(3)),
                            "You used the risk premium as the expected return. The risk-free rate is missing.", k))
        if gitt == "kurs":
            fA.append(Felle(max(Eu[i] - 0.5 * a_ * v[i] for i in range(3)), "You left the dividend out of the expected return.", k))
    # Bruddpunktet mellom to fond som bytter plass
    par = next((i, j) for i, j in itertools.combinations(range(3), 2)
               if (R[0].index(i) < R[0].index(j)) != (R[1].index(i) < R[1].index(j)))
    lav, hoy = par
    brudd = 2 * (E[hoy] - E[lav]) / (v[hoy] - v[lav])
    if not A[0] < brudd < A[1]:
        raise ValueError("bruddpunktet ligger feil")
    a = blandet_del(
        "a", poeng=4, tall_poeng=2,
        q=(f"<p>First, each investor puts all the money in one fund. Rank the three funds for the investor with {_A(A[0])} and "
           f"for the investor with {_A(A[1])}. What is the utility of the fund each of them ranks first?</p>"),
        svar=svarA, tekst_ledd=f"The full ranking for {_A(A[0])} and for {_A(A[1])}",
        kort=(f"<p><b>{_A(A[0])}: {rangtekst(R[0])}</b> with U = {tall(nytte(R[0][0], A[0]), 4)} for {navn[R[0][0]]}. "
              f"<b>{_A(A[1])}: {rangtekst(R[1])}</b> with U = {tall(nytte(R[1][0], A[1]), 4)} for {navn[R[1][0]]}. "
              f"Use U = E(r) − 0.5Aσ² with decimals.</p>"),
        losning=("<p>Utility turns expected return and risk into one number. It is the certain return that is worth as much to the "
                 "investor as the fund. A higher A means a larger deduction for risk.</p>"
                 + start +
                 "<p><b>Step 2: compute U = E(r) − 0.5Aσ².</b></p>"
                 + _tab(["Fund", f"U with {_A(A[0])}", f"U with {_A(A[1])}"],
                        [[navn[i]] + [f"{_et(E[i])} − 0.5 × {A[k]} × {_et(v[i])} = {tall(nytte(i, A[k]), 4)}" for k in (0, 1)] for i in rekke])
                 + f"<p><b>Step 3: rank from high to low.</b> {_A(A[0])}: <b>{rangtekst(R[0])}</b>. {_A(A[1])}: <b>{rangtekst(R[1])}</b>.</p>"
                 f"<p><b>Check.</b> {navn[hoy]} and {navn[lav]} are equally good when A = 2 × ({_et(E[hoy])} − {_et(E[lav])})/({_et(v[hoy])} − "
                 f"{_et(v[lav])}) = {tall(brudd, 2)}. Below that the riskier fund wins, above it the safer one. {_A(A[0])} lies below "
                 f"and {_A(A[1])} above, so the two investors rank them differently.</p>"
                 "<p><b>Remember:</b> square σ, keep the 0.5 and use decimals.</p>"),
        kriterier=[f"Ranks the funds {rangtekst(R[0])} for {_A(A[0])} (1 p)",
                   f"Ranks the funds {rangtekst(R[1])} for {_A(A[1])} (1 p)"],
        feller=_ff(svarA, fA))

    # ---- (b)
    mest = vill if mindre else trygg                       # fondet som kan klatre
    minst = trygg if mindre else vill
    hvem = A[0] if mindre else A[1]
    faktor = Br(kb).limit_denominator(100) * 2 / Br(ka).limit_denominator(100)
    omskrevet = (f"E(r) − {_et(kb)}Aσ² is" if ka == 1 and kb != 1 else "E(r) − Aσ² is" if ka == 1 else
                 f"Divide U by {_et(ka)}, which does not change the ranking. The result is")
    endret = [k for k in (0, 1) if N[k] != R[k]]
    b_ = tekst_del(
        "b", poeng=3, setninger="Answer in at most four sentences.",
        q=(f"<p>Now the utility function changes to U = {_funksjon(ka, kb)}. Do not calculate. Explain briefly what may happen to the "
           f"two rankings and why. For which of the two investors is it more likely that the {'riskiest' if mindre else 'safest'} "
           f"fund ends up first?</p>"),
        gitt=(f"<p>From (a): the ranking is {rangtekst(R[0])} for {_A(A[0])} and {rangtekst(R[1])} for {_A(A[1])}.</p>" + fraA),
        kort=(f"<p>Compared with return, risk now counts <b>{'less' if mindre else 'more'}</b>, so both investors act as if they were "
              f"{'less' if mindre else 'more'} risk averse. {mest} has the {'highest return and the highest' if mindre else 'lowest'} "
              f"risk, so it may climb. {minst} has the {'lowest risk and the lowest return' if mindre else 'highest risk'}, so it may "
              f"fall. {mest} is more likely to end up first for the investor with <b>{_A(hvem)}</b>, who minds risk "
              f"{'less' if mindre else 'more'} to begin with.</p>"),
        losning=("<p>A ranking depends on how much risk counts compared with return. So look at the two weights together, not one by "
                 "one.</p>"
                 f"<p><b>Step 1: what changed.</b> {_vektendring(ka, kb)} Compared with return, risk counts {'less' if mindre else 'more'} "
                 f"than before. Both investors act as if they were {'less' if mindre else 'more'} risk averse.</p>"
                 f"<p><b>Step 2: who gains.</b> {mest} is the {'riskiest fund with the highest expected return' if mindre else 'safest fund'}. "
                 f"It can only climb or stay. {minst} is the {'safest fund with the lowest expected return' if mindre else 'riskiest fund'}. "
                 f"It can only fall or stay.</p>"
                 f"<p><b>Step 3: for whom.</b> The investor with {_A(hvem)} minds risk {'less' if mindre else 'more'} from the start and is "
                 f"therefore closer to putting {mest} first.</p>"
                 f"<p><b>The numbers (not asked for).</b> {omskrevet} the old function with {AVERSJON[faktor]}. "
                 f"The rankings become {rangtekst(N[0])} for {_A(A[0])} and {rangtekst(N[1])} for {_A(A[1])}. "
                 + (f"Both change." if len(endret) == 2 else f"Only the ranking for {_A(A[endret[0]])} changes.") + "</p>"
                 "<p><b>Classic error.</b> A table with new utilities and no words. The question asks for the reason.</p>"
                 "<p><b>Remember:</b> only the ratio between the two weights matters for the ranking.</p>"),
        kriterier=[f"Says that risk counts {'less' if mindre else 'more'} compared with return, so both investors act as if they were "
                   f"{'less' if mindre else 'more'} risk averse (1 p)",
                   f"Says that {mest}, the {'riskiest fund with the highest return' if mindre else 'safest fund'}, may climb (or that "
                   f"{minst}, the {'safest' if mindre else 'riskiest'} fund, may fall) (1 p)",
                   f"Says that {mest} is more likely to end up first for {_A(hvem)}, because this investor minds risk "
                   f"{'less' if mindre else 'more'} to begin with (1 p)"])

    # ---- (c)
    svarC = [T(f"Sharpe ratio, {navn[i]}", S[i], abs=0.0006, rel=0.002) for i in rekke]
    fC = []
    for k, i in enumerate(rekke):
        if gitt == "premie":
            fC.append(Felle((rp[i] - rf) / s[i], "You subtracted the risk-free rate twice. The table already shows the risk premium.", k))
        else:
            fC.append(Felle(E[i] / s[i], "You did not subtract the risk-free rate.", k))
        fC.append(Felle(rp[i] / v[i], "You divided by the variance instead of the standard deviation.", k))
        if gitt == "kurs":
            fC.append(Felle((Eu[i] - rf) / s[i], "You left the dividend out of the expected return.", k))
    rotinfo = ("<p><b>Step 1: take the square root of the variances.</b> "
               + " ".join(f"{navn[i]}: σ = {_ep(s[i])}." for i in rekke) + "</p>") if gitt == "varians" else ""
    c = blandet_del(
        "c", poeng=4, tall_poeng=2,
        q=("<p>You may combine the risk-free asset with one of the funds, but not with two or three. Find the Sharpe ratio of each "
           "fund. Which fund do you recommend? Does your advice depend on the utility function? Explain briefly why.</p>"),
        gitt=fraA or None, selvstendig=True,
        svar=svarC, tekst_ledd="Which fund do you recommend? Does it depend on the utility function? Why?",
        setninger="Answer the text part in at most three sentences.",
        kort=(f"<p><b>{X}</b>, with a Sharpe ratio of <b>{tall(S[b], 3)}</b>. The others get "
              + _liste([f"{tall(S[i], 3)} ({navn[i]})" for i in rekke if i != b]) +
              f". It does not depend on the utility function: the fund with the highest Sharpe ratio gives the steepest line from "
              f"the risk-free rate, so every risk-averse investor prefers it.</p>"),
        losning=("<p>All mixes of the risk-free asset and one fund lie on a straight line, the capital allocation line (CAL). It starts in "
                 "r<sub>f</sub> and its slope is the Sharpe ratio of the fund.</p>"
                 + rotinfo +
                 f"<p><b>{'Step 2' if rotinfo else 'Step 1'}: compute S = [E(r) − r<sub>f</sub>]/σ.</b></p>"
                 + _tab(["Fund", "Sharpe ratio"],
                        [[navn[i], (f"{_ep(rp[i])}/{_ep(s[i])}" if gitt == "premie" else f"({_ep(E[i])} − {_ep(rf)})/{_ep(s[i])}")
                          + f" = {'<b>' if i == b else ''}{tall(S[i], 3)}{'</b>' if i == b else ''}"] for i in rekke])
                 + f"<p><b>{'Step 3' if rotinfo else 'Step 2'}: choose the steepest line.</b> {X} has the highest Sharpe ratio. For any level "
                 f"of risk, a mix with {X} has a higher expected return than a mix with one of the other funds. Every risk-averse "
                 f"investor wants that, whatever the utility function. The utility function only decides how much goes into {X}.</p>"
                 f"<p><b>Check.</b> Take a risk of {_ep(s[fav])}, the same as {Y} alone. A mix with {X} gives {_ep(rf)} + {tall(S[b], 3)} × "
                 f"{_ep(s[fav])} = {pst(rf + S[b] * s[fav], 2)}. {Y} gives only {_ep(E[fav])}.</p>"
                 "<p><b>Remember:</b> the ranking in (a) only holds when all the money goes into one fund. With a risk-free asset, look at "
                 "the Sharpe ratio.</p>"),
        kriterier=[f"Recommends {X} because it has the highest Sharpe ratio (1 p)",
                   "Says that the choice does not depend on the utility function: the highest Sharpe ratio gives the most expected return "
                   "for any level of risk (the steepest line from the risk-free rate), which every risk-averse investor prefers (1 p)"],
        feller=_ff(svarC, fC))

    # ---- (d)
    def rest(q):
        return f"{_ep(1 - q)} in the risk-free asset" if q < 1 else f"borrows {_ep(q - 1)}"
    svarD = [T(f"Share in the fund, {_A(A[k])}", y[k] * 100, "%", rel=0.002, abs=0.06) for k in (0, 1)] \
        + [T("Sharpe ratio of the portfolios", S[b], abs=0.0006, rel=0.002)]
    fD = []
    for k in (0, 1):
        a_ = A[k]
        fD += [Felle(rp[b] / (a_ * s[b]) * 100, "You divided by σ instead of σ².", k),
               Felle(E[b] / (a_ * v[b]) * 100, "You did not subtract the risk-free rate from the expected return.", k),
               Felle(rp[b] / (0.5 * a_ * v[b]) * 100, "You kept the 0.5 from the utility function. It disappears when you maximise.", k),
               Felle(rp[R[k][0]] / (a_ * v[R[k][0]]) * 100, f"This is the best share in {navn[R[k][0]]}, the fund this investor ranks first "
                     f"in (a). That ranking only holds without a risk-free asset.", k) if R[k][0] != b else None]
    fD.append(Felle(y[0] * S[b], "You multiplied the Sharpe ratio by the share in the fund. The share changes the excess return and σ by "
                                 "the same factor.", 2))
    d = tall_del(
        "d", poeng=4,
        q=("<p>Both investors use U = E(r) − 0.5Aσ² again. Each of them combines the risk-free asset with the fund you recommend in "
           "(c). What share of the money should each of them put in the fund? What is the Sharpe ratio of their portfolios?</p>"),
        gitt=(f"<p>From (c): {X} is the best fund to combine with the risk-free asset. Its Sharpe ratio is {tall(S[b], 3)}.{fraX}</p>"),
        svar=svarD,
        kort=(f"<p><b>{_ep(y[0])} for {_A(A[0])} and {_ep(y[1])} for {_A(A[1])}. The Sharpe ratio is {tall(S[b], 3)} for both.</b> "
              f"y* = [E(r) − r<sub>f</sub>]/(Aσ²) = {_et(rp[b])}/({A[0]} × {_et(v[b])}) and {_et(rp[b])}/({A[1]} × {_et(v[b])}).</p>"),
        losning=(f"<p>Both investors hold the same risky fund. Risk aversion only decides how far out on the line they go.</p>"
                 f"<p><b>Step 1: the formula.</b> The best share is y* = [E(r) − r<sub>f</sub>]/(Aσ²). {X} has a risk premium of "
                 f"{_ep(rp[b])} and a variance of {_et(v[b])}.</p>"
                 + "".join(f"<p><b>Step {k + 2}: {_A(A[k])}.</b> y* = {_et(rp[b])}/({A[k]} × {_et(v[b])}) = <b>{_et(y[k])}</b>. The investor "
                           + (f"puts {_ep(y[k])} in {X} and {rest(y[k])}." if y[k] < 1 else f"puts {_ep(y[k])} in {X} and {rest(y[k])} at the risk-free rate.")
                           + f" E(r) = {_ep(rf)} + {_et(y[k])} × {_ep(rp[b])} = {_ep(rf + y[k] * rp[b])} and σ = {_et(y[k])} × {_ep(s[b])} = "
                             f"{_ep(y[k] * s[b])}.</p>" for k in (0, 1))
                 + f"<p><b>Step 4: Sharpe ratio.</b> {_ep(y[0] * rp[b])}/{_ep(y[0] * s[b])} = {_ep(y[1] * rp[b])}/{_ep(y[1] * s[b])} = "
                 f"<b>{tall(S[b], 3)}</b>. The share multiplies the excess return and σ by the same factor, so the ratio never changes.</p>"
                 f"<p><b>Check.</b> With this utility function σ of the best portfolio is always S/A: {tall(S[b], 3)}/{A[0]} = "
                 f"{pst(S[b] / A[0], 2)} and {tall(S[b], 3)}/{A[1]} = {pst(S[b] / A[1], 2)}.</p>"
                 "<p><b>Remember:</b> the variance goes in the denominator, not σ.</p>"),
        feller=_ff(svarD, fD))

    # ---- (e)
    a_ = A[e]
    svarE = [T("Share in the fund", yN * 100, "%", rel=0.002, abs=0.06),
             T("Expected return of the portfolio", EC * 100, "%", rel=0.002, abs=0.0051),
             T("Standard deviation of the portfolio", sC * 100, "%", rel=0.002, abs=0.0051)]
    fE = [Felle(y[e] * 100, "This is the share with the old utility function. The weights on return and risk have changed.", 0),
          Felle(2 * yN * 100, "You lost the 2 that appears when you differentiate y².", 0),
          Felle(yN / ka * 100, f"You left out the weight of {_et(ka)} on expected return.", 0) if ka != 1 else None,
          Felle(ka * E[b] / (2 * kb * a_ * v[b]) * 100, "You did not subtract the risk-free rate from the expected return of the fund.", 0),
          Felle((rf + y[e] * rp[b]) * 100, "This expected return is built on the share with the old utility function.", 1),
          Felle(yN * E[b] * 100, "You left out the risk-free part of the portfolio.", 1),
          Felle((rf + yN * E[b]) * 100, "You added the full return of the fund to the risk-free rate. Only the risk premium comes on top.", 1),
          Felle(y[e] * s[b] * 100, "This σ is built on the share with the old utility function.", 2),
          Felle(yN * v[b] * 100, "You multiplied the share by the variance of the fund.", 2)]
    aB = 2 * kb * a_ / ka                                  # risikoaversjonen den nye funksjonen svarer til
    likA = (f"the function is E(r) − 0.5 × {_et(aB, 0, 3)}σ². " if ka == 1 else
            f"dividing the function by {_et(ka)} gives E(r) − 0.5 × {_et(aB, 0, 3)}σ². ")
    kaT, kbT = ("" if ka == 1 else f"{_et(ka)} × "), ("" if kb == 1 else f"{_et(kb)} × ")
    Uy = (f"{_et(rf)} + {_et(rp[b])}y" if ka == 1 else f"{kaT}({_et(rf)} + {_et(rp[b])}y)") + f" − {kbT}{a_} × {_et(v[b])}y²"
    deriv = (f"<p><b>Step 2: maximise.</b> Set the derivative with respect to y equal to zero: "
             f"{kaT}{_et(rp[b])} − 2 × {kbT}{a_} × {_et(v[b])}y = 0. This gives "
             f"y* = {_et(ka * rp[b], 0, 5)}/{_et(2 * kb * a_ * v[b], 0, 5)} = <b>{_et(yN)}</b>.</p>")
    ed = tall_del(
        "e", poeng=4,
        q=(f"<p>Suppose instead that the investor with {_A(a_)} has the utility function U = {_funksjon(ka, kb)}. What share of the money "
           f"should this investor put in the fund from (c), with the rest in the risk-free asset? What are the expected return and "
           f"the standard deviation of the whole portfolio?</p>"),
        gitt=(f"<p>From (c): {X} is the best fund to combine with the risk-free asset. Its Sharpe ratio is {tall(S[b], 3)}.{fraX}</p>"),
        svar=svarE,
        kort=(f"<p><b>{_ep(yN)} in {X}, E(r) = {_ep(EC)} and σ = {_ep(sC)}.</b> Maximise U = {Uy} over y: "
              f"y* = {kaT}{_et(rp[b])}/(2 × {kbT}{a_} × {_et(v[b])}).</p>"),
        losning=("<p>The formula y* = [E(r) − r<sub>f</sub>]/(Aσ²) belongs to U = E(r) − 0.5Aσ². With another function you must maximise "
                 "again. The fund is still the one with the highest Sharpe ratio.</p>"
                 f"<p><b>Step 1: write U as a function of y.</b> With the share y in {X}, E(r) = {_et(rf)} + {_et(rp[b])}y and the variance is "
                 f"{_et(v[b])}y². So U = {Uy}.</p>"
                 + deriv +
                 f"<p><b>Step 3: the portfolio.</b> E(r) = {_ep(rf)} + {_et(yN)} × {_ep(rp[b])} = <b>{_ep(EC)}</b> and σ = {_et(yN)} × {_ep(s[b])} = "
                 f"<b>{_ep(sC)}</b>." + ("" if yN < 1 else f" The investor borrows {_ep(yN - 1)} at the risk-free rate.") + "</p>"
                 f"<p><b>Check.</b> {likA[0].upper() + likA[1:]}So the investor acts as if A were {_et(aB, 0, 3)}: y* = {_et(rp[b])}/({_et(aB, 0, 3)} × "
                 f"{_et(v[b])}) = {_et(yN)}. With the old function the share is {_ep(y[e])}. Risk now counts {'less' if mindre else 'more'}, so the share "
                 f"{'rises' if mindre else 'falls'}.</p>"
                 "<p><b>Remember:</b> a new utility function changes the share, not which fund you hold.</p>"),
        feller=_ff(svarE, fE))

    # ---- (f)
    a_ = A[f]
    Umiks = rf + S[b] ** 2 / (2 * a_)
    likrisk = rf + S[b] * s[fav]
    fd = tekst_del(
        "f", poeng=3, setninger="Answer in at most four sentences.",
        q=(f"<p>In (d) the investor with {_A(a_)} does not hold the fund this investor ranked first in (a). The utility function is the same "
           f"in both parts. Explain briefly why this is not a contradiction.</p>"),
        gitt=(f"<p>From (a): with all the money in one fund, this investor ranks {Y} first. From (c) and (d): the Sharpe ratio is "
              f"{tall(S[b], 3)} for {X} and {tall(S[fav], 3)} for {Y}. The best share in {X} is {_ep(y[f])}.</p>"),
        kort=(f"<p>With all the money in one fund, {X} is too {'risky' if tryggere else 'cautious'} for this investor. "
              f"With a risk-free asset the investor can {'scale the risk of ' + X + ' down by lending' if tryggere else 'borrow and scale ' + X + ' up'}: "
              f"{_ep(y[f])} in {X} gives a standard deviation of {_ep(y[f] * s[b])}. {X} has the higher Sharpe ratio, so a mix with {X} gives a "
              f"higher expected return than {Y} at the same risk.</p>"),
        losning=("<p>The two questions are different. In the first you buy the whole risk of a fund. In the second you choose the amount "
                 "of risk yourself, so only the reward per unit of risk matters.</p>"
                 f"<p><b>Step 1: one fund only.</b> {X} has σ = {_ep(s[b])} and {Y} has σ = {_ep(s[fav])}. With {_A(a_)} the "
                 + (f"extra risk of {X} costs more than its extra return is worth" if tryggere else
                    f"extra return of {Y} is worth more than its extra risk costs") +
                 f": U is {tall(nytte(b, a_), 4)} for {X} and {tall(nytte(fav, a_), 4)} for {Y}.</p>"
                 f"<p><b>Step 2: add the risk-free asset.</b> The investor puts {_ep(y[f])} in {X} and "
                 f"{'lends the rest' if tryggere else 'borrows the difference'}. The risk becomes {_ep(y[f] * s[b])}, which suits {_A(a_)}. "
                 f"The utility rises to {_ep(rf + y[f] * rp[b])} − 0.5 × {a_} × {_ep(y[f] * s[b])}² = {tall(Umiks, 4)}, more than {Y} gives.</p>"
                 f"<p><b>Step 3: compare at the same risk.</b> At σ = {_ep(s[fav])}, a mix with {X} has an expected return of {_ep(rf)} + "
                 f"{tall(S[b], 3)} × {_ep(s[fav])} = {pst(likrisk, 2)}. {Y} has {_ep(E[fav])}.</p>"
                 f"<p><b>Classic error.</b> Saying that the investor changed preferences. The risk aversion is the same. The set of possible "
                 f"portfolios is larger.</p>"
                 "<p><b>Remember:</b> without a risk-free asset, compare utilities. With one, compare Sharpe ratios.</p>"),
        kriterier=[f"Says that with all the money in one fund the investor must take the whole risk of the fund, so {X} is too "
                   f"{'risky' if tryggere else 'safe with too low a return'} for this investor (1 p)",
                   f"Says that the risk-free asset lets the investor scale the risk of {X} {'down by lending' if tryggere else 'up by borrowing'} "
                   f"to the level that suits the risk aversion (1 p)",
                   f"Says that {X} has the higher Sharpe ratio, so the mix with {X} gives more expected return than {Y} at the same risk, or a "
                   f"higher utility (1 p)"])
    return ovelse(case, [a, b_, c, d, ed, fd])


# ---------------------------------------------------------------------------
# ov-sim1 · Indeksmodellen: de ti stegene for hånd og hele porteføljen
# ---------------------------------------------------------------------------
AKSJER = ["Brattli", "Elvestad", "Fjellvar", "Havstad", "Kvitnes", "Lyngen", "Myrstad", "Nordvik", "Rognli", "Solvang", "Tindra"]

# (hva tabellen gir, hva forklaringsleddet spør om)
SIMFORMER = [
    ("direkte", "hoyest"), ("total", "null"), ("alfa", "mindre"), ("direkte", "negativ"),
    ("total", "hoyest"), ("alfa", "negativ"), ("direkte", "mindre"), ("total", "negativ"),
    ("alfa", "null"), ("direkte", "null"), ("total", "mindre"), ("alfa", "hoyest"),
]


def _r3(x):
    """Avrunding som i løsningsforslaget: tre desimaler, men tre sifre når tallet er lite (0.00938)."""
    if abs(x) >= 0.1 or x == 0:
        return rund(x, 3)
    return rund(x, 2 - math.floor(math.log10(abs(x))))


def _los(M, b):
    """Løser Mx = b med Gauss-eliminasjon."""
    n = len(b)
    a = [list(map(float, rad)) + [float(y)] for rad, y in zip(M, b)]
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(a[i][k]))
        if abs(a[p][k]) < 1e-14:
            raise Avvis("singulær matrise")
        a[k], a[p] = a[p], a[k]
        for i in range(n):
            if i != k:
                q = a[i][k] / a[k][k]
                a[i] = [x - q * z for x, z in zip(a[i], a[k])]
    return [a[i][n] / a[i][i] for i in range(n)]


def _ti(aksjer, EM, sM, av=lambda x: x):
    """De ti stegene. aksjer er [(alfa, beta, σ²(e)), …]. av er avrundingen etter hvert steg: uten av er
       tallene eksakte, med av=_r3 får vi tallene til en som runder som løsningsforslaget."""
    w0 = [av(a / v) for a, b, v in aksjer]
    if sum(w0) < 0.05:
        raise Avvis("den aktive porteføljen er tom eller short")
    w = [av(x / sum(w0)) for x in w0]
    aA = av(sum(x * a for x, (a, b, v) in zip(w, aksjer)))
    vA = av(sum(x * x * v for x, (a, b, v) in zip(w, aksjer)))
    wA0 = av((aA / vA) / (EM / sM ** 2))
    bA = av(sum(x * b for x, (a, b, v) in zip(w, aksjer)))
    if 1 + (1 - bA) * wA0 < 0.2:
        raise Avvis("steg 7 sprenger")
    wA = av(wA0 / (1 + (1 - bA) * wA0))
    bP = av(1 - wA + wA * bA)
    E = av(bP * EM + wA * aA)
    var = av(bP ** 2 * sM ** 2 + wA ** 2 * vA)
    s = av(sqrt(var))
    return dict(w0=w0, w=w, aA=aA, vA=vA, wA0=wA0, bA=bA, wA=wA, wM=1 - wA, wi=[wA * x for x in w], bP=bP, E=E, var=var, s=s, S=E / s)


def _stem(regnet, vist, d):
    """Leseren skal kunne regne etter: tallene som vises, må gi svaret som vises. Ellers nye tall."""
    if rund(regnet, d) != rund(vist, d):
        raise Avvis("tallene som vises, gir et annet siste siffer")


def _tåler(grovt, t):
    """En leser som runder av underveis som løsningsforslaget gjør, skal også få rett."""
    if abs(grovt - t.verdi) > 0.95 * max(t.abs or 0, (t.rel or 0) * abs(t.verdi)):
        raise Avvis("avrunding underveis gir et svar utenfor toleransen")


@oppgave("ov-sim1", tema="sim", tittel="Two stocks and the index in ten steps", antall=12, sjanger="indeks",
         kilde="Spring 2026 Q2")
@_former(SIMFORMER)
def _(r, form):
    gitt, hvorfor = form
    EM = r.choice([4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8]) / 100
    sM = r.randrange(14, 21) / 100
    rf = r.choice([1.5, 2, 2, 2.5, 3]) / 100
    a_ = [x / 100 for x in r.sample([0.5, 0.8, 1, 1.2, 1.5, 1.8, 2, 2.4, 2.5, 3], 2)]
    if hvorfor == "negativ":
        a_ = [r.choice([1.5, 1.8, 2, 2.4, 2.5, 3]) / 100, -r.choice([0.5, 0.8, 1, 1.2, 1.5, 2]) / 100]
        r.shuffle(a_)
    b_ = r.sample([0.5, 0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4, 1.5] if gitt == "total" else
                  [0.5, 0.6, 0.7, 0.75, 0.8, 0.9, 1.1, 1.2, 1.25, 1.3, 1.4, 1.5], 2)
    if gitt == "total":
        s_ = [x / 100 for x in r.sample([18, 20, 22, 24, 25, 28, 30, 32, 35, 40], 2)]
        v_ = [s * s - b * b * sM * sM for s, b in zip(s_, b_)]
        if any(not 0.0081 <= v <= 0.1 for v in v_):
            raise Avvis("den selskapsspesifikke risikoen er utenfor det vanlige")
    else:
        e_ = [x / 100 for x in r.sample([8, 10, 12, 14, 15, 16, 18, 20, 22, 24, 25, 28, 30], 2)]
        v_ = [x * x for x in e_]
        s_ = [sqrt(b * b * sM * sM + v) for b, v in zip(b_, v_)]
    aksjer = list(zip(a_, b_, v_))
    x = _ti(aksjer, EM, sM)
    w0, w, wi = x["w0"], x["w"], x["wi"]
    SM = EM / sM
    if any(not 0.08 <= abs(q) <= 1.8 for q in w) or not 0.15 <= x["wA"] <= 1 or not 0.05 <= x["wM"] <= 0.85 \
            or any(not 0.04 <= abs(q) <= 1.5 for q in wi) or x["S"] - SM < 0.012 or x["aA"] <= 0:
        raise Avvis("vektene er for små eller for store")
    if abs(x["bA"] - 1) < 0.05 or abs(w[0] - w[1]) < 0.08:
        raise Avvis("steg 7 skal bety noe og vektene være ulike")
    hoy = 0 if a_[0] > a_[1] else 1                        # aksjen med høyest alfa
    lav = 1 - hoy
    if hvorfor == "mindre" and not w[hoy] < 0.85 * w[lav]:
        raise Avvis("aksjen med høyest alfa skal få minst vekt")
    if hvorfor == "hoyest" and not w[hoy] > w[lav]:
        raise Avvis("aksjen med høyest alfa skal få størst vekt")
    A = r.choice([2, 3, 4, 4, 5, 6])
    y = x["E"] / (A * x["var"])
    if not 0.3 <= y <= 1.8 or abs(y - 1) < 0.04:
        raise Avvis("andelen er utenfor det vanlige")
    hel = [y * q for q in wi] + [y * x["wM"], 1 - y]       # aksje 1, aksje 2, indeksen, risikofritt

    # Kontroll: samme portefølje fra tre forventninger og kovariansmatrisen, sammenlignet med de lukkede formlene.
    mu = [a + b * EM for a, b, v in aksjer] + [EM]
    kov = [[aksjer[i][1] * aksjer[j][1] * sM ** 2 + (aksjer[i][2] if i == j else 0) for j in range(2)] + [aksjer[i][1] * sM ** 2]
           for i in range(2)] + [[aksjer[0][1] * sM ** 2, aksjer[1][1] * sM ** 2, sM ** 2]]
    z = _los(kov, mu)
    for q, fasit in zip(z, wi + [x["wM"]]):
        _lik(q / sum(z), fasit, "vektene i ov-sim1")
    _lik(x["S"] ** 2, SM ** 2 + sum(a * a / v for a, b, v in aksjer), "S² i ov-sim1")
    for q, fasit in zip(z, hel):
        _lik(q / A, fasit, "hele porteføljen i ov-sim1")
    _lik(1 - sum(z) / A, hel[3], "den risikofrie andelen i ov-sim1")

    n1, n2 = navn = r.sample(AKSJER, 2)
    d = lambda q: tall(q, 4)  # noqa: E731

    # Tallene som vises, skal henge sammen fra steg til steg.
    v0 = [rund(q, 4) for q in w0]
    vw = [rund(q, 4) for q in w]
    vaA, vvA, vwA0, vbA, vwA = rund(x["aA"], 6), rund(x["vA"], 6), rund(x["wA0"], 4), rund(x["bA"], 4), rund(x["wA"], 4)
    for i in (0, 1):
        _stem(v0[i] / sum(v0), w[i], 4)
        _stem(vwA * vw[i], wi[i], 4)
    _stem(sum(q * a for q, a in zip(vw, a_)), x["aA"], 6 if gitt != "alfa" else 5)
    _stem(sum(q * q * v for q, v in zip(vw, v_)), x["vA"], 5)
    _stem((vaA / vvA) / (EM / sM ** 2), x["wA0"], 3)
    _stem(sum(q * b for q, b in zip(vw, b_)), x["bA"], 4)
    _stem(vwA0 / (1 + (1 - vbA) * vwA0), x["wA"], 4)
    vbP = rund(x["bP"], 4)
    _stem(1 - vwA + vwA * vbA, x["bP"], 4)
    _stem((vbP * EM + vwA * vaA) * 100, x["E"] * 100, 2)
    vvar = rund(x["var"], 6)
    _stem(vbP ** 2 * sM ** 2 + vwA ** 2 * vvA, x["var"], 5)
    _stem(sqrt(vvar) * 100, x["s"] * 100, 2)
    vE, vs = rund(x["E"], 4), rund(x["s"], 4)
    _stem(vE / vs, x["S"], 3)
    vy = rund(y, 3)
    _stem(vE / (A * vvar), y, 3)
    if abs(sum(rund(q * 100, 1) for q in wi) + rund(x["wM"] * 100, 1) - 100) > 0.01 or \
            abs(sum(rund(q * 100, 1) for q in hel) - 100) > 0.01 or abs(rund(w[0] * 100, 1) + rund(w[1] * 100, 1) - 100) > 0.01:
        raise Avvis("de avrundede vektene summerer ikke til 100 %")

    # Casen
    P1 = lambda q: pst(q, 1)  # noqa: E731
    if gitt == "total":
        tabell = _tab(["Stock", "α", "β", "Total σ"], [[navn[i], _ep(a_[i]), _et(b_[i]), _ep(s_[i])] for i in (0, 1)])
        forkl = ("The total σ is the standard deviation of the stock's excess return. It contains both market risk and firm-specific risk. "
                 "σ(e<sub>i</sub>) is the firm-specific part.")
        marked = f"The market index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}. The risk-free rate is {_ep(rf)}."
    elif gitt == "alfa":
        Er = [rf + a + b * EM for a, b, v in aksjer]
        tabell = _tab(["Stock", "E(r)", "β", "σ(e)"], [[navn[i], _ep(Er[i]), _et(b_[i]), _ep(e_[i])] for i in (0, 1)])
        forkl = ("E(r) is your own estimate of the total expected return, with the risk-free rate included. σ(e<sub>i</sub>) is the standard "
                 "deviation of the firm-specific part.")
        marked = (f"The market index has an expected return of {_ep(rf + EM)}, also with the risk-free rate included. It has a standard deviation of "
                  f"{_ep(sM)}. The risk-free rate is {_ep(rf)}.")
        if any(not _pen(q * 100, 3) for q in Er):
            raise Avvis("vil ha pene forventninger")
    else:
        tabell = _tab(["Stock", "α", "β", "σ(e)"], [[navn[i], _ep(a_[i]), _et(b_[i]), _ep(e_[i])] for i in (0, 1)])
        forkl = "σ(e<sub>i</sub>) is the standard deviation of the firm-specific part."
        marked = f"The market index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}. The risk-free rate is {_ep(rf)}."
    case = (f"<p>You have analysed two stocks, {n1} and {n2}, with the single-index model R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + "
            f"e<sub>i</sub>. A capital R is a return in excess of the risk-free rate. All numbers are annual.</p>{tabell}"
            f"<p>{forkl} {marked} You can sell short.</p>"
            f"<p>Use the ten steps on the formula sheet and solve by hand. Give weights and Sharpe ratios with three decimals and variances with "
            f"five.</p>")

    # Steg 0 når tabellen ikke gir alfa eller σ²(e)
    vtekst = [f"{_et(e_[i])}²" if gitt != "total" else _et(v_[i], 0, 6) for i in (0, 1)]
    if gitt == "total":
        null = ("<p><b>First: the firm-specific variances.</b> σ²(e) = σ² − β²σ<sub>M</sub>². "
                + " ".join(f"{navn[i]}: {_et(s_[i])}² − {_et(b_[i])}² × {_et(sM)}² = {_et(v_[i], 0, 6)}." for i in (0, 1)) + "</p>")
    elif gitt == "alfa":
        null = (f"<p><b>First: the alphas.</b> The index has an expected excess return of {_ep(rf + EM)} − {_ep(rf)} = {_ep(EM)}. "
                f"α = E(r) − r<sub>f</sub> − βE(R<sub>M</sub>). "
                + " ".join(f"{navn[i]}: {_ep(Er[i])} − {_ep(rf)} − {_et(b_[i])} × {_ep(EM)} = {_ep(a_[i])}." for i in (0, 1)) + "</p>")
    else:
        null = ""

    # ---- (a) steg 1 til 4
    svA = [T(f"Weight of {n1} in the active portfolio", w[0] * 100, "%", rel=0.005, abs=0.2),
           T("Alpha of the active portfolio", x["aA"] * 100, "%", rel=0.005, abs=0.003),
           T("Residual variance σ²(e) of the active portfolio", x["vA"], "", rel=0.01)]
    grov = _ti(aksjer, EM, sM, _r3)
    for t, g in zip(svA, (grov["w"][0] * 100, grov["aA"] * 100, grov["vA"])):
        _tåler(g, t)
    ws = [a / sqrt(v) for a, b, v in aksjer]                # σ(e) i stedet for σ²(e)
    if abs(sum(ws)) < 0.01 or abs(sum(a_)) < 0.002:
        raise Avvis("alfaene opphever hverandre")
    ws = [q / sum(ws) for q in ws]
    fA = [Felle(ws[0] * 100, "You divided alpha by σ(e) instead of the variance σ²(e).", 0),
          Felle(a_[0] / sum(a_) * 100, "You weighted by alpha only. Firm-specific risk must count too.", 0),
          Felle(wi[0] * 100, "This is the weight in the optimal risky portfolio, after step 8. The question asks for the weight inside the active portfolio.", 0),
          Felle(sum(a_) / 2 * 100, "This is the simple average of the two alphas. Use the weights from step 2.", 1),
          Felle(sum(q * a for q, a in zip(ws, a_)) * 100, "This alpha is built on weights from α/σ(e). Step 1 uses the variance.", 1),
          Felle(sum(q * v for q, v in zip(w, v_)), "You did not square the weights in step 4.", 2),
          Felle(sqrt(x["vA"]), "This is the residual standard deviation. The question asks for the variance.", 2)]
    if gitt == "total":
        wt = [a / s ** 2 for a, s in zip(a_, s_)]
        if abs(sum(wt)) < 0.02:
            raise Avvis("alfaene opphever hverandre")
        wt = [q / sum(wt) for q in wt]
        fA += [Felle(wt[0] * 100, "You used the total variance in step 1. Take the market part β²σ<sub>M</sub>² out first.", 0),
               Felle(sum((q * s) ** 2 for q, s in zip(w, s_)), "You used the total variances of the stocks. Take the market part out first.", 2)]
    if gitt == "alfa":
        wt = [(e - rf) / v for e, v in zip(Er, v_)]
        wt = [q / sum(wt) for q in wt]
        fA.append(Felle(wt[0] * 100, "You used the whole risk premium in step 1. Alpha is what is left after βE(R<sub>M</sub>).", 0))
    if hvorfor == "negativ":
        fA.append(Felle(100 if a_[0] > 0 else 0.0, "You left out the stock with the negative alpha. The ten steps keep it with its sign.", 0))
    neg = min(a_) < 0
    a = tall_del(
        "a", poeng=5,
        q=(f"<p>First combine the two stocks into the active portfolio (steps 1 to 4). What is the weight of {n1} in the active portfolio? What "
           f"are the alpha and the residual variance of the active portfolio?</p>"),
        svar=svA,
        kort=(f"<p><b>{P1(w[0])} in {n1}, α = {pst(x['aA'], 3)} and σ²(e) = {tall(x['vA'], 5)}.</b> α/σ²(e) is {d(w0[0])} for {n1} and "
              f"{d(w0[1])} for {n2}. Divide by the sum. Then take the weighted alpha. For the variance, square the weights.</p>"),
        losning=("<p>The index already pays for market risk. A stock only earns an extra position if it has an alpha. The active portfolio mixes the "
                 "stocks so that you get the most alpha for the firm-specific risk you take. The formula sheet writes A for the active portfolio. Here it "
                 "is called “act”, because A is the risk aversion later on.</p>"
                 + null +
                 "<p><b>Step 1: initial positions, α/σ²(e).</b> " + " ".join(f"{navn[i]}: {_et(a_[i])}/{vtekst[i]} = {d(w0[i])}." for i in (0, 1))
                 + f" The sum is {d(sum(v0))}.</p>"
                 "<p><b>Step 2: scale to a sum of 1.</b> " + " ".join(f"{navn[i]}: {d(w0[i])}/{d(sum(v0))} = {'<b>' if i == 0 else ''}{d(w[i])}{'</b>' if i == 0 else ''}." for i in (0, 1)) + "</p>"
                 f"<p><b>Step 3: alpha.</b> α<sub>act</sub> = {d(w[0])} × {_et(a_[0]) if a_[0] >= 0 else '(' + _et(a_[0]) + ')'} + {d(w[1]) if w[1] >= 0 else '(' + d(w[1]) + ')'} × "
                 f"{_et(a_[1]) if a_[1] >= 0 else '(' + _et(a_[1]) + ')'} = {tall(x['aA'], 5)}, or <b>{pst(x['aA'], 3)}</b>.</p>"
                 f"<p><b>Step 4: residual variance.</b> σ²(e<sub>act</sub>) = {d(abs(w[0]))}² × {vtekst[0]} + {d(abs(w[1]))}² × {vtekst[1]} = "
                 f"<b>{tall(x['vA'], 5)}</b>.</p>"
                 + (f"<p><b>Check.</b> The stock with the negative alpha gets a negative weight, so it is sold short. That adds to α<sub>act</sub>: minus "
                    f"times minus is plus.</p>" if neg else
                    f"<p><b>Check.</b> Both alphas are positive, so both weights are positive. α<sub>act</sub> must lie between the two alphas, {_ep(min(a_))} and "
                    f"{_ep(max(a_))}. It does.</p>")
                 + "<p><b>Remember:</b> the variance σ²(e) goes under alpha in step 1. The weights are squared in step 4.</p>"),
        feller=_ff(svA, fA))

    # ---- (b) steg 5 til 8
    svB = [T(f"Weight of {navn[i]}", wi[i] * 100, "%", rel=0.005, abs=0.2) for i in (0, 1)] + [T("Weight of the index", x["wM"] * 100, "%", rel=0.005, abs=0.2)]
    for t, g in zip(svB, [q * 100 for q in grov["wi"]] + [grov["wM"] * 100]):
        _tåler(g, t)
    if 1 - (1 - x["bA"]) * x["wA0"] < 0.1:
        raise Avvis("fella med feil fortegn sprenger")
    motsatt = x["wA0"] / (1 - (1 - x["bA"]) * x["wA0"])     # feil fortegn i steg 7
    fB = []
    for i in (0, 1):
        fB += [Felle(x["wA0"] * w[i] * 100, "You skipped step 7. The position must be adjusted for the beta of the active portfolio.", i),
               Felle(w[i] * 100, "This is the weight inside the active portfolio. Multiply it by the final position of the active portfolio.", i),
               Felle(motsatt * w[i] * 100, "You used β − 1 instead of 1 − β in step 7.", i)]
    fB += [Felle((1 - x["wA0"]) * 100, "You skipped step 7. The position must be adjusted for the beta of the active portfolio.", 2),
           Felle(x["wA"] * 100, "This is the position in the active portfolio. The index gets the rest.", 2),
           Felle((1 - motsatt) * 100, "You used β − 1 instead of 1 − β in step 7.", 2)]
    if gitt == "alfa":
        q0 = (x["aA"] / x["vA"]) / ((rf + EM) / sM ** 2)
        q1 = q0 / (1 + (1 - x["bA"]) * q0)
        fB += [Felle(q1 * w[i] * 100, "You used the total expected return of the index in step 5. Subtract the risk-free rate first.", i) for i in (0, 1)]
        fB.append(Felle((1 - q1) * 100, "You used the total expected return of the index in step 5. Subtract the risk-free rate first.", 2))
    fraA = (f"The active portfolio has a weight of {d(w[0])} in {n1} and {d(w[1])} in {n2}. Its alpha is {tall(x['aA'], 5)} and its residual "
            f"variance is {tall(x['vA'], 5)}.")
    b = tall_del(
        "b", poeng=5,
        q=("<p>Now combine the active portfolio with the index (steps 5 to 8). What are the weights of the two stocks and the index in the optimal "
           "risky portfolio?</p>"),
        gitt=f"<p>From (a): {fraA[0].lower() + fraA[1:]}</p>",
        svar=svB,
        kort=(f"<p><b>{P1(wi[0])} in {n1}, {P1(wi[1])} in {n2} and {P1(x['wM'])} in the index.</b> The initial position in the active portfolio is "
              f"{d(x['wA0'])}. Its beta is {d(x['bA'])}, so the adjusted position is {d(x['wA'])}. The index gets the rest.</p>"),
        losning=("<p>The active portfolio has alpha but also firm-specific risk. The index has no firm-specific risk. These steps find the split with the "
                 "highest Sharpe ratio.</p>"
                 f"<p><b>Step 5: initial position.</b> Compare alpha per unit of residual variance with the same ratio for the index: "
                 f"[{tall(x['aA'], 6)}/{tall(x['vA'], 6)}]/[{_et(EM)}/{_et(sM)}²] = {d(x['wA0'])}.</p>"
                 f"<p><b>Step 6: beta.</b> β<sub>act</sub> = {d(w[0])} × {_et(b_[0])} + {d(w[1]) if w[1] >= 0 else '(' + d(w[1]) + ')'} × {_et(b_[1])} = "
                 f"{d(x['bA'])}.</p>"
                 f"<p><b>Step 7: adjust for beta.</b> Step 5 is right only when beta is 1. {d(x['wA0'])}/[1 + (1 − {d(x['bA'])}) × {d(x['wA0'])}] = "
                 f"<b>{d(x['wA'])}</b>. "
                 + ("The beta is below 1. The index then diversifies the active portfolio better, so you hold more of the index and less of the active "
                    "portfolio.</p>" if x["bA"] < 1 else
                    "The beta is above 1. The index then does less to diversify the active portfolio, so you hold less of the index and more of the active "
                    "portfolio.</p>") +
                 f"<p><b>Step 8: final weights.</b> Index: 1 − {d(x['wA'])} = <b>{d(x['wM'])}</b>. "
                 + " ".join(f"{navn[i]}: {d(x['wA'])} × {d(w[i]) if w[i] >= 0 else '(' + d(w[i]) + ')'} = <b>{d(wi[i])}</b>." for i in (0, 1)) + "</p>"
                 f"<p><b>Check.</b> {_liste([d(q) for q in wi] + [d(x['wM'])])} sum to 1.</p>"
                 "<p><b>Remember:</b> step 7 is the one people forget. The two stocks share the position of the active portfolio.</p>"),
        feller=_ff(svB, fB))

    # ---- (c) steg 9 og 10
    svC = [T("Expected excess return E(R<sub>P</sub>)", x["E"] * 100, "%", rel=0.005, abs=0.011),
           T("Standard deviation σ<sub>P</sub>", x["s"] * 100, "%", rel=0.005, abs=0.011),
           T("Sharpe ratio S<sub>P</sub>", x["S"], "", rel=0.005, abs=0.0015)]
    for t, g in zip(svC, (grov["E"] * 100, grov["s"] * 100, grov["S"])):
        _tåler(g, t)
    fC = [Felle((x["E"] - rf) * 100, "You subtracted the risk-free rate. The returns in the model are already excess returns.", 0),
          Felle((x["wM"] * EM + x["wA"] * x["aA"]) * 100, "You left out the market return that the active portfolio earns through its beta.", 0),
          Felle(x["bP"] * EM * 100, "You left out the alpha of the active portfolio.", 0),
          Felle(x["bP"] * sM * 100, "This is only the market part of the risk. The firm-specific part is missing.", 1),
          Felle((x["bP"] * sM + x["wA"] * sqrt(x["vA"])) * 100, "You added standard deviations. Add the variances, then take the root.", 1),
          Felle((x["E"] - rf) / x["s"], "You subtracted the risk-free rate from an excess return.", 2),
          Felle(SM, "This is the Sharpe ratio of the index alone.", 2)]
    IR2 = x["aA"] ** 2 / x["vA"]
    c = blandet_del(
        "c", poeng=4, tall_poeng=3,
        q=("<p>Find the expected excess return, the standard deviation and the Sharpe ratio of the optimal risky portfolio (steps 9 and 10). How can "
           "you verify that this is the highest possible Sharpe ratio?</p>"),
        gitt=(f"<p>From (a) and (b): the active portfolio has α = {tall(x['aA'], 5)}, β = {d(x['bA'])} and σ²(e) = {tall(x['vA'], 5)}. The optimal risky "
              f"portfolio has {d(x['wA'])} in the active portfolio and {d(x['wM'])} in the index.</p>"),
        svar=svC, tekst_ledd="How do you know that this is a maximum?", setninger="Answer the text part in one or two sentences.",
        kort=(f"<p><b>E(R<sub>P</sub>) = {pst(x['E'], 2)}, σ<sub>P</sub> = {pst(x['s'], 2)} and S<sub>P</sub> = {tall(x['S'], 3)}.</b> The beta of the "
              f"portfolio is {d(x['bP'])}. The index alone has a Sharpe ratio of {_ep(EM)}/{_ep(sM)} = {tall(SM, 3)}. That is lower, so the ten steps have "
              f"found a maximum.</p>"),
        losning=("<p>The portfolio earns the market premium through its beta and alpha on top. Its risk also has two parts, market risk and firm-specific "
                 "risk.</p>"
                 f"<p><b>Step 9: expected excess return.</b> The beta of the portfolio is {d(x['wM'])} + {d(x['wA'])} × {d(x['bA'])} = {d(x['bP'])}. So "
                 f"E(R<sub>P</sub>) = {d(x['bP'])} × {_et(EM)} + {d(x['wA'])} × {tall(x['aA'], 6)} = {d(x['E'])}, or <b>{pst(x['E'], 2)}</b>.</p>"
                 f"<p><b>Step 10: variance.</b> σ<sub>P</sub>² = {d(x['bP'])}² × {_et(sM)}² + {d(x['wA'])}² × {tall(x['vA'], 6)} = {tall(x['var'], 6)}. The "
                 f"square root is <b>{pst(x['s'], 2)}</b>.</p>"
                 f"<p><b>Sharpe ratio.</b> {d(x['E'])}/{d(x['s'])} = <b>{tall(x['S'], 3)}</b>. Do not subtract r<sub>f</sub>. The return is already an excess "
                 f"return.</p>"
                 f"<p><b>Is it a maximum?</b> The ten steps find the point where the Sharpe ratio stops changing. The index alone is one of the mixes you could "
                 f"choose. It has {_et(EM)}/{_et(sM)} = {tall(SM, 3)}, which is lower. So the point is a maximum and not a minimum.</p>"
                 f"<p><b>Check.</b> The best Sharpe ratio must satisfy S<sub>P</sub>² = S<sub>M</sub>² + α<sub>act</sub>²/σ²(e<sub>act</sub>) = {tall(SM, 4)}² + "
                 f"{tall(IR2, 5)} = {tall(x['S'] ** 2, 4)}. The root is {tall(x['S'], 3)}. This formula is not on the formula sheet.</p>"
                 "<p><b>Remember:</b> compare with the index. If your answer is lower than S<sub>M</sub>, there is a mistake in the steps.</p>"),
        kriterier=[f"Compares with the Sharpe ratio of the index alone, {tall(SM, 3)}, which is lower, so the point is a maximum. The formula S<sub>P</sub>² = "
                   f"S<sub>M</sub>² + α<sub>act</sub>²/σ²(e<sub>act</sub>) or a Solver run is just as good (1 p)"],
        feller=_ff(svC, fC))
    _stem(rund(SM, 4) ** 2 + rund(IR2, 5), x["S"] ** 2, 4)

    # ---- (d) hele porteføljen
    svD = [T(f"Weight of {n1}", hel[0] * 100, "%", rel=0.01, abs=0.3), T("Weight of the index", hel[2] * 100, "%", rel=0.01, abs=0.3),
           T("Weight of the risk-free asset", hel[3] * 100, "%", rel=0.01, abs=0.3)]
    gy = grov["E"] / (A * _r3(grov["s"] ** 2))
    for t, g in zip(svD, (gy * grov["wi"][0] * 100, gy * grov["wM"] * 100, (1 - gy) * 100)):
        _tåler(g, t)
    ysig, yrf, y2 = x["E"] / (A * x["s"]), (x["E"] - rf) / (A * x["var"]), 2 * y
    fD = [Felle(wi[0] * 100, "This is the weight in the risky portfolio. Multiply it by the share y* that goes into risky assets.", 0),
          Felle(x["wM"] * 100, "This is the weight in the risky portfolio. Multiply it by the share y* that goes into risky assets.", 1),
          Felle(y * 100, "This is y*, the share in the risky portfolio. The risk-free asset gets the rest.", 2)]
    for yy, tekst in ((ysig, "You divided by σ<sub>P</sub> instead of σ<sub>P</sub>² when you found y*."),
                      (yrf, "You subtracted the risk-free rate from E(R<sub>P</sub>), which is already an excess return."),
                      (y2, "You kept the 0.5 from the utility function in the denominator of y*.")):
        fD += [Felle(yy * wi[0] * 100, tekst, 0), Felle(yy * x["wM"] * 100, tekst, 1), Felle((1 - yy) * 100, tekst, 2)]
    dd = tall_del(
        "d", poeng=3,
        q=(f"<p>An investor with the utility function U = E(r) − 0.5Aσ² and {_A(A)} wants the best portfolio of the two stocks, the index and the risk-free "
           f"asset. What are the weights of {n1}, the index and the risk-free asset?</p>"),
        gitt=(f"<p>From (b) and (c): the optimal risky portfolio has {d(wi[0])} in {n1}, {d(wi[1])} in {n2} and {d(x['wM'])} in the index. It has "
              f"E(R<sub>P</sub>) = {pst(x['E'], 2)} and σ<sub>P</sub> = {pst(x['s'], 2)}.</p>"),
        svar=svD,
        kort=(f"<p><b>{P1(hel[0])} in {n1}, {P1(hel[2])} in the index and {P1(hel[3])} risk-free.</b> y* = E(R<sub>P</sub>)/(Aσ<sub>P</sub>²) = "
              f"{d(x['E'])}/({A} × {tall(x['var'], 6)}) = {tall(y, 3)}. Multiply the risky weights by y*.</p>"),
        losning=("<p>The mix of risky assets is the same for every investor. Risk aversion only decides how much money goes into it.</p>"
                 f"<p><b>Step 1: the share y*.</b> y* = E(R<sub>P</sub>)/(Aσ<sub>P</sub>²) = {d(x['E'])}/({A} × {tall(x['var'], 6)}) = <b>{tall(y, 3)}</b>. "
                 f"E(R<sub>P</sub>) is already in excess of the risk-free rate.</p>"
                 f"<p><b>Step 2: scale the risky weights.</b> {n1}: {tall(y, 3)} × {d(wi[0]) if wi[0] >= 0 else '(' + d(wi[0]) + ')'} = <b>{P1(hel[0])}</b>. {n2}: {tall(y, 3)} × "
                 f"{d(wi[1]) if wi[1] >= 0 else '(' + d(wi[1]) + ')'} = {P1(hel[1])}. Index: {tall(y, 3)} × {d(x['wM'])} = <b>{P1(hel[2])}</b>.</p>"
                 f"<p><b>Step 3: the rest.</b> Risk-free: 1 − {tall(y, 3)} = <b>{P1(hel[3])}</b>."
                 + (" It is negative, so the investor borrows." if y > 1 else "") + "</p>"
                 f"<p><b>Check.</b> In the index model the final weight of a stock is α/[Aσ²(e)]. For {n1} that is {_et(a_[0])}/({A} × {vtekst[0]}) = "
                 f"{P1(a_[0] / (A * v_[0]))}. ✓</p>"
                 "<p><b>Remember:</b> multiply every risky weight by y* and put 1 − y* in the risk-free asset.</p>"),
        feller=_ff(svD, fD))
    for i in (0, 1):
        _stem(vy * rund(wi[i], 4) * 100, hel[i] * 100, 1)
    _stem(vy * rund(x["wM"], 4) * 100, hel[2] * 100, 1)

    # ---- (e) forklaringen
    S1 = [mu[i] / s_[i] for i in (0, 1)]                    # Sharpe-raten til hver aksje alene
    h, l_ = navn[hoy], navn[lav]
    vh, vl = v_[hoy], v_[lav]
    if hvorfor == "hoyest":
        q = "<p>Explain briefly why you should not put all the money in the stock with the highest alpha.</p>"
        kort = (f"<p>{h} also has firm-specific risk, which you carry in full if you hold only {h}. A mix with {l_} and the index diversifies most of it "
                f"away. {l_} has an alpha as well and the index pays the market premium without any firm-specific risk. The Sharpe ratio is "
                f"{tall(x['S'], 3)} for the mix and only {tall(S1[hoy], 3)} for {h} alone.</p>")
        los = (f"<p><b>What alpha means.</b> Alpha is the expected return on top of the pay for market risk. To earn it you must hold the stock and then you "
               f"also take its firm-specific risk, σ(e).</p>"
               f"<p><b>Why a mix is better.</b> The firm-specific surprises of {h} and {l_} are unrelated, so they partly cancel in a portfolio. The index has "
               f"none. The first money you put in {h} adds alpha and almost no risk. The more you add, the more its own risk dominates.</p>"
               f"<p><b>The numbers.</b> {h} alone has an expected excess return of {_ep(a_[hoy])} + {_et(b_[hoy])} × {_ep(EM)} = {_ep(mu[hoy])} and a standard "
               f"deviation of {pst(s_[hoy], 1)}. The Sharpe ratio is {tall(S1[hoy], 3)}. The optimal mix has {tall(x['S'], 3)}.</p>")
        krit = [f"Says that {h} also has firm-specific risk, which you carry in full with all the money in it (1 p)",
                f"Says that a mix with {l_} and the index diversifies this risk away (1 p)",
                f"Says that the aim is the highest Sharpe ratio, not the highest alpha: all the money in {h} gives a lower Sharpe ratio (1 p)"]
        feil = f"Answering that {h} is overpriced or that its alpha may be wrong. The question takes the estimates as given."
        husk = "alpha tells you what to buy. Firm-specific risk tells you how much."
        g_ = f"<p>From (b) and (c): the optimal weights are {P1(wi[hoy])} in {h}, {P1(wi[lav])} in {l_} and {P1(x['wM'])} in the index, with a Sharpe ratio of {tall(x['S'], 3)}.</p>"
    elif hvorfor == "mindre":
        q = "<p>The stock with the higher alpha gets the smaller weight in the active portfolio. Explain briefly why.</p>"
        kort = (f"<p>The weight depends on α/σ²(e), not on alpha alone. {h} has much more firm-specific risk: its residual variance is {tall(vh / vl, 1)} times "
                f"that of {l_}, while its alpha is only {tall(a_[hoy] / a_[lav], 1)} times as high. Each krone in {h} adds more risk for the alpha you get, so "
                f"{l_} deserves the larger position.</p>")
        los = (f"<p><b>What decides the weight.</b> You want alpha, but you do not want firm-specific risk. Step 1 weighs the two against each other: α/σ²(e).</p>"
               f"<p><b>The numbers.</b> {h}: {_et(a_[hoy])}/{vtekst[hoy]} = {d(w0[hoy])}. {l_}: {_et(a_[lav])}/{vtekst[lav]} = {d(w0[lav])}. The alpha of {h} is "
               f"{tall(a_[hoy] / a_[lav], 1)} times as high, but its residual variance is {tall(vh / vl, 1)} times as high.</p>"
               f"<p><b>Why the variance.</b> Doubling a position doubles the alpha you earn from it but makes its variance four times as large. A stock with a "
               f"lot of firm-specific risk therefore becomes too risky faster.</p>")
        krit = [f"Says that the weight depends on alpha relative to the residual variance, α/σ²(e), not on alpha alone (1 p)",
                f"Says that {h} has much more firm-specific risk than {l_} (1 p)",
                f"Concludes that {h} gives less alpha for the firm-specific risk it adds, so {l_} gets the larger weight (1 p)"]
        feil = "Pointing to beta. The weights inside the active portfolio do not depend on beta at all."
        husk = "divide alpha by the residual variance before you compare stocks."
        g_ = f"<p>From (a): the weights in the active portfolio are {P1(w[hoy])} in {h} and {P1(w[lav])} in {l_}.</p>"
    elif hvorfor == "negativ":
        uten = sqrt(SM ** 2 + a_[hoy] ** 2 / vh)
        if x["S"] - uten < 0.004:
            raise Avvis("shortposisjonen betyr for lite")
        q = "<p>One of the stocks has a negative alpha. Explain briefly why you sell it short instead of leaving it out.</p>"
        kort = (f"<p>A negative alpha means that {l_} earns less than its market risk deserves. If you sell it short, you earn that shortfall: a negative weight "
                f"times a negative alpha is positive. The index replaces the beta you lose. The Sharpe ratio is {tall(x['S'], 3)} with the short position and "
                f"{tall(uten, 3)} without {l_}.</p>")
        los = (f"<p><b>What a negative alpha means.</b> {l_} has an expected excess return of {_ep(mu[lav])}. With a beta of {_et(b_[lav])} it should have "
               f"{_et(b_[lav])} × {_ep(EM)} = {_ep(b_[lav] * EM)}. It is too expensive.</p>"
               f"<p><b>What the short position does.</b> For every krone of {l_} you sell, you can buy {_et(b_[lav])} kroner of the index. The market risk stays "
               f"the same, but you earn the shortfall of {_ep(-a_[lav])}. The price is some firm-specific risk, so the position is limited.</p>"
               f"<p><b>The numbers.</b> Without {l_} the best Sharpe ratio is {tall(uten, 3)}. With the short position of {P1(wi[lav])} it is {tall(x['S'], 3)}. A stock "
               f"is only useless when its alpha is exactly zero.</p>")
        krit = [f"Says that a negative alpha means that {l_} earns less than its beta deserves (it is overpriced) (1 p)",
                f"Says that a short position turns the negative alpha into a positive contribution to the return (1 p)",
                f"Says that the Sharpe ratio becomes higher with the short position than without {l_} (1 p)"]
        feil = f"Saying that the price of {l_} will fall. Its expected excess return {'is still positive' if mu[lav] > 0 else 'is low'}. It is only too low for its market risk."
        husk = "both positive and negative alphas are useful. Only an alpha of zero is not."
        g_ = f"<p>From (b) and (c): the optimal weight of {l_} is {P1(wi[lav])} and the Sharpe ratio is {tall(x['S'], 3)}.</p>"
    else:
        q = "<p>You no longer trust your analysis and set both alphas to zero. What is the optimal risky portfolio now? Explain briefly why.</p>"
        kort = (f"<p><b>All the money in the index.</b> With zero alpha a stock only pays for its market risk. The index gives the same pay without any "
                f"firm-specific risk. Adding one of the stocks would give more risk without more return, so the best Sharpe ratio is that of the index, "
                f"{tall(SM, 3)}.</p>")
        los = (f"<p><b>What the steps say.</b> With α = 0 the initial positions in step 1 are 0/σ²(e) = 0 for both stocks. The active portfolio disappears and the "
               f"index gets 100%.</p>"
               f"<p><b>Why.</b> A stock with α = 0 has an expected excess return of βE(R<sub>M</sub>). You can get the same expected return and the same market risk "
               f"with the index and the risk-free asset. The stock adds firm-specific risk that nobody pays you for.</p>"
               f"<p><b>The numbers.</b> The Sharpe ratio falls from {tall(x['S'], 3)} to {tall(SM, 3)}. The difference was the value of your analysis.</p>")
        krit = ["Answers that the optimal risky portfolio is the index alone (1 p)",
                "Says that without alpha a stock only pays for its market risk, the same pay as the index gives (1 p)",
                "Says that the stocks would add firm-specific risk without extra return, so the Sharpe ratio would fall (1 p)"]
        feil = "Keeping the stock with the lowest σ(e). It still adds risk and nothing else."
        husk = "no alpha, no active position."
        g_ = f"<p>From (b) and (c): with your own alphas the index gets {P1(x['wM'])} and the Sharpe ratio is {tall(x['S'], 3)}.</p>"
    if gitt == "alfa":                                       # tabellen viser E(r), så alfaene kommer fra (a)
        g_ = f"<p>From (a): alpha is {_ep(a_[0])} for {n1} and {_ep(a_[1])} for {n2}.</p>" + g_
    e = tekst_del(
        "e", poeng=3, setninger="Answer in at most four sentences.", q=q, gitt=g_, kort=kort,
        losning=los + f"<p><b>Classic error.</b> {feil}</p><p><b>Remember:</b> {husk}</p>", kriterier=krit)
    if hvorfor != "null" and not (S1[hoy] < x["S"]):
        raise ValueError("forklaringen i (e) holder ikke")
    return ovelse(case, [a, b, c, dd, e])


# ---------------------------------------------------------------------------
# ov-capm1 · CAPM: beta eller r_f, forventet avkastning og kurs, to investorer, «er dette mulig?»
# ---------------------------------------------------------------------------
def _sml_par(r):
    """Risikofri rente og markedspremie, i prosent."""
    return r.choice([2, 2.5, 3, 4, 5]), r.choice([4, 5, 6, 7, 8])


def _mulig(r, slag, ja):
    """Én tabell til «kan alle tallene være sanne i CAPM?». ja er fasiten. Fasiten kontrolleres til slutt
       med en annen test enn den løsningen bruker."""
    rf, p = _sml_par(r)
    g, h, k = "Stock G", "Stock H", "Stock K"

    def rad(navn, *c):
        return [navn] + list(c)
    if slag == "rente":                                      # to betaer og r_f
        b1, b2 = sorted(r.sample([0.5, 0.6, 0.8, 0.9, 1.2, 1.25, 1.4, 1.5], 2), reverse=True)
        p2 = p if ja else p + r.choice([-2, -1.5, -1, 1, 1.5])
        E1, E2 = rf + b1 * p, rf + b2 * p2
        if E1 <= E2 + 0.4 or p2 < 2.5 or not _pen(E1, 2) or not _pen(E2, 2):
            raise Avvis("rekkefølgen skal se riktig ut")
        tab = _tab(["Asset", "E(r)", "β"], [rad(g, _et(E1) + "%", _et(b1)), rad(h, _et(E2) + "%", _et(b2)), rad("Risk-free asset", _et(rf) + "%", "0")])
        regn = f"({_et(E1)}% − {_et(rf)}%)/{_et(b1)} = {_et(p)}% for G and ({_et(E2)}% − {_et(rf)}%)/{_et(b2)} = {_et(p2, 0, 2)}% for H"
        if ja:
            kort = f"Both stocks give the same market risk premium: {regn}. They lie on the same security market line."
        else:
            kort = (f"The two stocks give different market risk premiums: {regn}. There is only one market, so there can be only one premium.")
        los = (f"All assets must have the same (E(r) − r<sub>f</sub>)/β, because that is the market risk premium. It is {regn}. "
               + (f"The two agree, so both lie on the security market line." if ja else
                  f"With {_et(p)}%, H should have {_et(rf)}% + {_et(b2)} × {_et(p)}% = {_et(rf + b2 * p, 0, 2)}%, not {_et(E2)}%. It is not enough that the "
                  f"stock with the higher beta has the higher return."))
        krit = ["finds the market risk premium that each stock implies, or prices one stock with the premium from the other",
                ("both stocks lie on the same security market line" if ja else "the two stocks do not lie on the same security market line")]
        fasit = abs((E1 - rf) * b2 - (E2 - rf) * b1) < 1e-9
    elif slag == "tre":                                      # tre betaer uten r_f
        b1, b2 = r.choice([(1.5, 0.5), (1.4, 0.6), (1.6, 0.4), (1.3, 0.5), (1.5, 0.7)])
        b3 = r.choice([x for x in (0.8, 0.9, 1.1, 1.2) if b2 < x < b1])
        E1, E2, E3 = rf + b1 * p, rf + b2 * p, rf + b3 * p + (0 if ja else r.choice([-1.5, -1, -0.5, 0.5, 1]))
        if not E2 + 0.2 < E3 < E1 - 0.2 or any(not _pen(x, 2) for x in (E1, E2, E3)):
            raise Avvis("rekkefølgen skal se riktig ut")
        tab = _tab(["Asset", "E(r)", "β"], [rad(g, _et(E1) + "%", _et(b1)), rad(h, _et(E2) + "%", _et(b2)), rad(k, _et(E3) + "%", _et(b3))])
        regn = (f"G and H give a premium of ({_et(E1)}% − {_et(E2)}%)/({_et(b1)} − {_et(b2)}) = {_et(p)}% and a risk-free rate of "
                f"{_et(E2)}% − {_et(b2)} × {_et(p)}% = {_et(rf)}%. K should then have {_et(rf)}% + {_et(b3)} × {_et(p)}% = {_et(rf + b3 * p, 0, 2)}%")
        kort = regn + (" and it does." if ja else f", not {_et(E3)}%.")   # to setninger, som oppgaven ber om
        los = ("The risk-free rate is missing, but two stocks are enough to find it. " + regn
               + (" and it does. All three lie on the same security market line." if ja else f", not {_et(E3)}%. The three do not lie on one line.")
               + " Any two of the three can be used to test the last one.")
        krit = ["uses two of the stocks to find the premium and the risk-free rate, or compares the premium from two pairs of stocks",
                ("the third stock lies on the same line" if ja else "the third stock does not lie on the same line")]
        fasit = abs((E1 - E3) * (b3 - b2) - (E3 - E2) * (b1 - b3)) < 1e-9
    elif slag == "sharpe":                                   # aksjen mot markedet, uten beta
        sM = r.choice([10, 12, 15, 16, 20])
        EM = rf + p
        E1 = EM + r.choice([1, 2, 3, 4])
        s1 = r.randrange(sM + 2, 46)
        S1, SM = (E1 - rf) / s1, p / sM
        if (S1 < SM - 0.04) != ja or (S1 > SM + 0.03) == ja or (not ja and S1 > SM + 0.2) or SM > 0.6 or (ja and S1 < 0.12):
            raise Avvis("Sharpe-ratene passer ikke med fasiten")
        tab = _tab(["Asset", "E(r)", "σ"], [rad(g, _et(E1) + "%", f"{s1}%"), rad("Market portfolio", _et(EM) + "%", f"{sM}%"), rad("Risk-free asset", _et(rf) + "%", "0%")])
        beta = (E1 - rf) / p
        regn = f"The Sharpe ratio is {_et(E1 - rf)}%/{s1}% = {tall(S1, 3)} for G and {_et(p)}%/{sM}% = {tall(SM, 3)} for the market"
        kort = f"{regn}. " + ("The market has the highest Sharpe ratio, as it must in the CAPM." if ja else
                              "In the CAPM the market is the tangent portfolio, so no asset can have a higher Sharpe ratio.")
        los = (f"In the CAPM the market is the tangent portfolio, so no asset can have a higher Sharpe ratio. {regn}. "
               + (f"That fits. G then has a beta of {_et(E1 - rf)}%/{_et(p)}% = {tall(beta, 2)}. Its market risk is {tall(beta, 2)} × {sM}% = {tall(beta * sM, 1)}%, "
                  f"less than its total risk of {s1}%. The rest is firm-specific." if ja else
                  f"G beats the market, which is impossible. You can also see it from beta. It must be {_et(E1 - rf)}%/{_et(p)}% = {tall(beta, 2)}, so the market "
                  f"risk alone would be {tall(beta, 2)} × {sM}% = {tall(beta * sM, 1)}%, more than the total risk of {s1}%."))
        krit = ["compares the Sharpe ratio of the stock with that of the market, or its market risk βσ<sub>M</sub> with its total risk",
                ("the market has the highest Sharpe ratio, as the CAPM requires (or: the market risk is below the total risk)" if ja else
                 "no asset can have a higher Sharpe ratio than the market (or: the market risk cannot be above the total risk)")]
        fasit = beta * sM <= s1
    elif slag == "under":                                    # forventning under r_f
        b1 = -r.choice([0.2, 0.25, 0.3, 0.4, 0.5]) if ja else r.choice([0.2, 0.25, 0.3, 0.4])
        E1 = rf - abs(b1) * p
        if E1 < 0.3 or not _pen(E1, 2):
            raise Avvis("forventningen skal være positiv, men under r_f")
        tab = _tab(["Asset", "E(r)", "β"], [rad(g, _et(E1) + "%", _et(b1)), rad("Market portfolio", _et(rf + p) + "%", "1"), rad("Risk-free asset", _et(rf) + "%", "0")])
        fair = rf + b1 * p
        regn = f"{_et(rf)}% {'−' if b1 < 0 else '+'} {_et(abs(b1))} × {_et(p)}% = {_et(fair, 0, 2)}%"
        if ja:
            kort = f"The security market line gives {regn}. A negative beta makes the stock an insurance, so investors accept less than the risk-free rate."
            los = (f"The security market line gives {regn}, exactly the number in the table. A stock with a negative beta tends to rise when the market falls. "
                   f"It lowers the risk of the portfolio, so investors accept an expected return below the risk-free rate.")
        else:
            kort = (f"G has a positive beta, so it must have an expected return above the risk-free rate. The security market line gives {regn}, not {_et(E1)}%.")
            los = (f"G has a positive beta. It adds market risk, so it must pay more than the risk-free rate. The security market line gives {regn}, not {_et(E1)}%. "
                   f"Only a stock with a negative beta can have an expected return below r<sub>f</sub>.")
        krit = ["uses the security market line on the stock, with numbers or in words",
                ("a negative beta gives an expected return below the risk-free rate" if ja else "a positive beta requires an expected return above the risk-free rate")]
        fasit = abs(E1 - fair) < 1e-9
    else:                                                    # "korr": korrelasjon og σ, så beta må regnes først
        sM = r.choice([10, 15, 16, 20])
        s1, rho = r.choice([20, 24, 25, 30, 32, 40, 45, 50]), r.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8])
        b1 = rho * s1 / sM
        E1 = rf + b1 * p + (0 if ja else r.choice([-3, -2.5, -2, 2, 2.5, 3]))
        if not _pen(b1, 2) or not 0.4 <= b1 <= 1.8 or abs(b1 - 1) < 0.05 or not _pen(E1, 2) or E1 < rf + 0.5:
            raise Avvis("vil ha en pen beta")
        tab = _tab(["Asset", "E(r)", "σ", "Correlation with the market"],
                   [rad(g, _et(E1) + "%", f"{s1}%", _et(rho)), rad("Market portfolio", _et(rf + p) + "%", f"{sM}%", "1"), rad("Risk-free asset", _et(rf) + "%", "0%", "–")])
        regn = f"β = {_et(rho)} × {s1}%/{sM}% = {_et(b1)}, so the security market line gives {_et(rf)}% + {_et(b1)} × {_et(p)}% = {_et(rf + b1 * p, 0, 2)}%"
        kort = f"{regn}, " + ("the number in the table." if ja else f"not {_et(E1)}%.")
        los = (f"Find beta first: {regn}, " + ("exactly the number in the table." if ja else f"not {_et(E1)}%. The stock does not lie on the security market line."))
        krit = [f"finds the beta of {_et(b1)} from the correlation and the standard deviations",
                ("the expected return fits the security market line" if ja else "the expected return does not fit the security market line")]
        fasit = abs((E1 - rf) * sM - rho * s1 * p) < 1e-9     # samme «premie per korrelert risiko»
    if fasit != ja:
        raise ValueError(f"fasiten i «er dette mulig» stemmer ikke ({slag}, {ja})")
    svar = "Yes" if ja else "No"
    return dict(tab=tab, svar=svar, kort=kort, los=los, krit=krit, nøkkel=(slag, tab))


# (hva casen gir, kursretning for aksje 1 og 2, de to tabellene i «er dette mulig?»)
CAPMFORMER = [
    ("premie", ("fram", "fram"), (("rente", False), ("sharpe", True))),
    ("kov", ("fram", "bak"), (("tre", True), ("sharpe", False))),
    ("korr", ("bak", "fram"), (("under", True), ("rente", False))),
    ("to", ("fram", "fram"), (("korr", False), ("sharpe", True))),
    ("kov", ("bak", "bak"), (("sharpe", False), ("under", False))),
    ("premie", ("fram", "bak"), (("korr", True), ("tre", False))),
    ("korr", ("fram", "fram"), (("sharpe", True), ("tre", True))),
    ("to", ("bak", "fram"), (("under", True), ("sharpe", False))),
    ("premie", ("bak", "fram"), (("sharpe", False), ("rente", True))),
    ("kov", ("fram", "fram"), (("korr", True), ("under", False))),
    ("to", ("fram", "bak"), (("tre", False), ("sharpe", True))),
    ("korr", ("bak", "bak"), (("rente", False), ("korr", False))),
]


# Rente, markedspremie, σ i markedet og de to risikoaversjonene, slik at andelene y* blir pene. To varianter
# får aldri de samme andelene (CAPMBRUKT).
CAPMBRUKT = set()
CAPMTALL = [(rf / 100, m / 100, sm / 100, a) for rf in (1, 1.5, 2, 2.5, 3, 4) for m in (4, 4.5, 5, 5.5, 6, 6.4, 6.5, 7, 7.5, 8, 9)
            for sm in (15, 16, 18, 20, 25) for a in ((2, 4), (2, 5), (3, 6), (3, 5), (4, 8), (2, 6))
            if rf + m <= 12 and all(_pen(100 * m / 100 / (q * (sm / 100) ** 2), 2) and 0.15 <= m / 100 / (q * (sm / 100) ** 2) <= 2
                   and abs(m / 100 / (q * (sm / 100) ** 2) - 1) > 0.03 for q in a)]


@oppgave("ov-capm1", tema="capm", tittel="Two stocks, two investors and the CAPM", antall=12, sjanger="capm",
         kilde="Spring 2024 Q2, Fall 2025 Q3")
@_former(CAPMFORMER)
def _(r, form):
    gitt, retning, slag = form
    rf, mrp, sM, A = r.choice(CAPMTALL)
    EM = rf + mrp
    y = [mrp / (a * sM ** 2) for a in A]
    andeler = tuple(round(q, 4) for q in y)
    if andeler in CAPMBRUKT:
        raise Avvis("andelene er brukt i en annen variant")

    def aksjer():
        """Beta, σ og korrelasjon for to aksjer. Aksjen med høyest σ har lavest beta."""
        s_ = [r.choice([20, 24, 25, 28, 30, 32, 35, 36, 40, 45]) / 100 for _ in (0, 1)]
        if gitt == "korr":
            rho = [r.randrange(20, 91, 5) / 100 for _ in (0, 1)]
            b_ = [q * s / sM for q, s in zip(rho, s_)]
        else:
            b_ = r.sample([0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 1.2, 1.25, 1.3, 1.4, 1.5, 1.6], 2)
            rho = [b * sM / s for b, s in zip(b_, s_)]
        ris = 0 if s_[0] > s_[1] else 1
        if (any(not 0.15 <= q <= 0.92 for q in rho) or any(not _pen(b, 2) or not 0.4 <= b <= 1.7 or abs(b - 1) < 0.15 for b in b_)
                or abs(b_[0] - b_[1]) < 0.25 or abs(s_[0] - s_[1]) < 0.029 or b_[ris] > b_[1 - ris]
                or sqrt(s_[ris] ** 2 - (b_[ris] * sM) ** 2) <= b_[ris] * sM):
            raise Avvis("betaene passer ikke sammen")
        kov = [b * sM ** 2 for b in b_]
        E = [rf + b * mrp for b in b_]
        if any(not _pen(e * 100, 2) for e in E) or (gitt == "kov" and any(not _pen(c, 5) for c in kov)):
            raise Avvis("vil ha pene forventninger og kovarianser")
        return s_, rho, b_, kov, E, ris

    s_, rho, b_, kov, E, ris = _prøv(aksjer, 2000)

    def kurser():
        P0 = [r.choice([10, 15, 20, 25, 40, 50, 60, 80, 100, 120, 150, 200]) for _ in (0, 1)]
        D = [r.choice([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) for _ in (0, 1)]
        P1 = [p * (1 + e) - d for p, e, d in zip(P0, E, D)]
        if P0[0] == P0[1] or any(not _pen(p, 2) or not 0.01 <= d / q <= 0.11 for p, d, q in zip(P1, D, P0)):
            raise Avvis("vil ha pene kurser")
        return P0, D, P1

    P0, D, P1 = _prøv(kurser, 2000)
    val = r.choice(["$", "NOK"])
    n = r.sample(AKSJER, 2)
    n1, n2 = n

    # Kontroll: forventningen skal gi like stor premie per beta som markedet. Kursene skal gi den tilbake.
    for i in (0, 1):
        _lik((P1[i] + D[i] - P0[i]) / P0[i], E[i], "avkastningen fra kursene")
        _lik((E[i] - rf) * sM ** 2, rho[i] * s_[i] * sM * (EM - rf), "SML på kovariansform")
    for a, q in zip(A, y):
        best = max(range(0, 30001), key=lambda m: rf + m / 10000 * mrp - 0.5 * a * (m / 10000 * sM) ** 2)
        _lik(best / 10000, q, "y* i CAPM", 2e-4)

    Pv = lambda x: penger(x, 2, val)  # noqa: E731
    # Casen
    felles = [[Pv(P0[i]) if retning[i] == "fram" else "?", "?" if retning[i] == "fram" else Pv(P1[i]), Pv(D[i])] for i in (0, 1)]
    prishode = ["Price today", "Expected price in one year", "Expected dividend in one year"]
    marked = f"The market portfolio has an expected return of {_ep(EM)} and a standard deviation of {_ep(sM)}."
    f_ = _fondsnavn(r, 2)
    bf = None
    if gitt == "kov":
        tabell = _tab(["Stock", "Covariance with the market", "σ"] + prishode, [[n[i], _et(kov[i], 0, 5), _ep(s_[i])] + felles[i] for i in (0, 1)])
        ekstra = f"{marked} The risk-free rate is {_ep(rf)}."
    elif gitt == "korr":
        tabell = _tab(["Stock", "Correlation with the market", "σ"] + prishode, [[n[i], _et(rho[i]), _ep(s_[i])] + felles[i] for i in (0, 1)])
        ekstra = f"{marked} The risk-free rate is {_ep(rf)}."
    elif gitt == "premie":
        tabell = _tab(["Stock", "β", "σ"] + prishode, [[n[i], _et(b_[i]), _ep(s_[i])] + felles[i] for i in (0, 1)])
        ekstra = f"{marked} The risk premium of {n1} is {_ep(b_[0] * mrp)}. You do not know the risk-free rate."
    else:
        bf = r.choice([(0.5, 1.3), (0.6, 1.4), (0.4, 1.2), (0.7, 1.5), (0.8, 1.6), (0.3, 1.1), (0.6, 1.1)])
        Ef = [rf + b * mrp for b in bf]                      # høyst to desimaler, for premien er et helt tall
        tabell = (_tab(["Fund", "E(r)", "β"], [[f_[i], _ep(Ef[i]), _et(bf[i])] for i in (0, 1)])
                  + _tab(["Stock", "β", "σ"] + prishode, [[n[i], _et(b_[i]), _ep(s_[i])] + felles[i] for i in (0, 1)]))
        ekstra = (f"The market portfolio has a standard deviation of {_ep(sM)}. You know neither its expected return nor the risk-free rate, but you know "
                  f"the two funds in the first table.")
    case = (f"<p>Assume that the CAPM holds. You look at two stocks, {n1} and {n2}. All numbers are annual and dividends are paid at the end of the year.</p>"
            f"{tabell}<p>{ekstra}</p>"
            f"<p>σ is the standard deviation of the return. A question mark is a price you find in (c). Give betas, returns in percent and prices with two decimals.</p>")

    # ---- (a) beta, eller r_f og markedspremien
    if gitt in ("kov", "korr"):
        svA = [T(f"Beta of {n[i]}", b_[i], "", rel=0.002, abs=0.0051) for i in (0, 1)]
        q = "<p>Find the beta of each stock.</p>"
        if gitt == "kov":
            fA = []
            for i in (0, 1):
                fA += [Felle(kov[i] / sM, "You divided by the standard deviation of the market. The formula has the variance.", i),
                       Felle(kov[i] / s_[i] ** 2, "You divided by the variance of the stock. The formula has the variance of the market.", i),
                       Felle(rho[i], "This is the correlation with the market. Divide the covariance by σ<sub>M</sub>², not by σ<sub>i</sub>σ<sub>M</sub>.", i)]
            regn = [f"{_et(kov[i], 0, 5)}/{_et(sM)}² = {_et(kov[i], 0, 5)}/{_et(sM ** 2)}" for i in (0, 1)]
            formel = "β<sub>i</sub> = Cov(r<sub>i</sub>, r<sub>M</sub>)/σ<sub>M</sub>²"
            husk = "divide by the variance of the market, not by its standard deviation."
        else:
            fA = []
            for i in (0, 1):
                fA += [Felle(s_[i] / sM, "You left out the correlation. Only the part of the risk that moves with the market counts.", i),
                       Felle(rho[i], "This is the correlation. Beta also depends on the two standard deviations.", i),
                       Felle(rho[i] * sM / s_[i], "You turned the ratio of the standard deviations upside down.", i)]
            regn = [f"{_et(rho[i])} × {_et(s_[i])}/{_et(sM)}" for i in (0, 1)]
            formel = "β<sub>i</sub> = ρ<sub>i,M</sub>σ<sub>i</sub>/σ<sub>M</sub>"
            husk = "a high standard deviation gives a high beta only if the stock also moves with the market."
        a = tall_del(
            "a", poeng=4, q=q, svar=svA,
            kort=(f"<p><b>β = {_et(b_[0], 2)} for {n1} and β = {_et(b_[1], 2)} for {n2}.</b> {formel}: {regn[0]} and {regn[1]}.</p>"),
            losning=("<p>Beta measures how much a stock moves when the market moves by 1%. This is the risk you cannot diversify away. It is also the only risk "
                     "the CAPM pays for.</p>"
                     + f"<p><b>Step 1: the formula.</b> {formel}."
                     + (" It follows from β = Cov/σ<sub>M</sub>² because the covariance is ρ<sub>i,M</sub>σ<sub>i</sub>σ<sub>M</sub>." if gitt == "korr" else
                        f" The variance of the market is {_et(sM)}² = {_et(sM ** 2)}.") + "</p>"
                     f"<p><b>Step 2: {n1}.</b> {regn[0]} = <b>{_et(b_[0], 2)}</b>.</p>"
                     f"<p><b>Step 3: {n2}.</b> {regn[1]} = <b>{_et(b_[1], 2)}</b>.</p>"
                     f"<p><b>Check.</b> Beta can never be larger than σ<sub>i</sub>/σ<sub>M</sub>, because a correlation is at most 1. The ceilings are "
                     f"{tall(s_[0] / sM, 2)} for {n1} and {tall(s_[1] / sM, 2)} for {n2}. Both betas are below.</p>"
                     f"<p><b>Remember:</b> {husk}</p>"),
            feller=_ff(svA, fA))
        fraA = f"<p>From (a): β is {_et(b_[0], 2)} for {n1} and {_et(b_[1], 2)} for {n2}.</p>"
    else:
        svA = [T("Market risk premium", mrp * 100, "%", rel=0.002, abs=0.0051), T("Risk-free rate", rf * 100, "%", rel=0.002, abs=0.0051)]
        q = "<p>What is the market risk premium? What is the risk-free rate?</p>"
        if gitt == "premie":
            RP = b_[0] * mrp
            fA = [Felle(RP * 100, f"This is the risk premium of {n1}. Divide by its beta to get the premium of the market.", 0),
                  Felle(RP * b_[0] * 100, "You multiplied by beta instead of dividing.", 0),
                  Felle((EM - RP) * 100, f"You subtracted the risk premium of {n1} from the return on the market. Use the premium of the market.", 1),
                  Felle((RP - b_[0] * EM) / (1 - b_[0]) * 100, f"You read the risk premium of {n1} as its expected return.", 1)]
            kortA = f"The risk premium of {n1} is β times the market risk premium: {_ep(RP)}/{_et(b_[0])} = {_ep(mrp)}. So r<sub>f</sub> = {_ep(EM)} − {_ep(mrp)}."
            steg = (f"<p><b>Step 1: the market risk premium.</b> The risk premium of a stock is E(r) − r<sub>f</sub> = β × [E(r<sub>M</sub>) − r<sub>f</sub>]. For {n1}: "
                    f"{_ep(RP)} = {_et(b_[0])} × premium, so the premium is {_ep(RP)}/{_et(b_[0])} = <b>{_ep(mrp)}</b>.</p>"
                    f"<p><b>Step 2: the risk-free rate.</b> The market has a beta of 1, so its premium is E(r<sub>M</sub>) − r<sub>f</sub>. This gives r<sub>f</sub> = "
                    f"{_ep(EM)} − {_ep(mrp)} = <b>{_ep(rf)}</b>.</p>"
                    f"<p><b>Check.</b> {n1} has an expected return of {_ep(rf)} + {_et(b_[0])} × {_ep(mrp)} = {_ep(E[0])}. Its risk premium is {_ep(E[0])} − {_ep(rf)} = "
                    f"{_ep(RP)}, as given.</p>")
            husk = "a risk premium is already in excess of the risk-free rate."
        else:
            hb, lb = 1, 0
            fA = [Felle((Ef[hb] - Ef[lb]) * 100, "This is the difference in expected return. Divide it by the difference in beta.", 0),
                  Felle(Ef[hb] / bf[hb] * 100, f"You divided the expected return of {f_[hb]} by its beta. The risk-free rate must come out first.", 0),
                  Felle((Ef[lb] - (Ef[hb] - Ef[lb]) * bf[lb]) * 100, "You used the difference in expected return as the premium.", 1),
                  Felle((Ef[lb] - mrp) * 100, f"You subtracted the whole premium from the return on {f_[lb]}. Its beta is {_et(bf[lb])}, not 1.", 1)]
            kortA = (f"The two funds lie on the security market line. Premium: ({_ep(Ef[hb])} − {_ep(Ef[lb])})/({_et(bf[hb])} − {_et(bf[lb])}). "
                     f"r<sub>f</sub> = {_ep(Ef[lb])} − {_et(bf[lb])} × {_ep(mrp)}.")
            steg = (f"<p><b>Step 1: write the line for both funds.</b> {f_[hb]}: {_ep(Ef[hb])} = r<sub>f</sub> + {_et(bf[hb])} × premium. {f_[lb]}: {_ep(Ef[lb])} = "
                    f"r<sub>f</sub> + {_et(bf[lb])} × premium.</p>"
                    f"<p><b>Step 2: subtract.</b> r<sub>f</sub> disappears: {_ep(Ef[hb] - Ef[lb])} = {_et(bf[hb] - bf[lb])} × premium, so the premium is <b>{_ep(mrp)}</b>.</p>"
                    f"<p><b>Step 3: the risk-free rate.</b> r<sub>f</sub> = {_ep(Ef[lb])} − {_et(bf[lb])} × {_ep(mrp)} = <b>{_ep(rf)}</b>.</p>"
                    f"<p><b>Check.</b> The other fund must give the same rate: {_ep(Ef[hb])} − {_et(bf[hb])} × {_ep(mrp)} = {_ep(rf)}. ✓</p>")
            husk = "two assets on the security market line are enough to find both its slope and its starting point."
        a = tall_del(
            "a", poeng=4, q=q, svar=svA,
            kort=f"<p><b>The market risk premium is {_ep(mrp)} and r<sub>f</sub> = {_ep(rf)}.</b> {kortA}</p>",
            losning=("<p>In the CAPM all assets lie on one line, the security market line: E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. It starts in "
                     "the risk-free rate and its slope is the market risk premium.</p>" + steg + f"<p><b>Remember:</b> {husk}</p>"),
            feller=_ff(svA, fA))
        fraA = f"<p>From (a): the risk-free rate is {_ep(rf)} and the market risk premium is {_ep(mrp)}.</p>"

    # ---- (b) forventet avkastning
    svB = [T(f"Expected return of {n[i]}", E[i] * 100, "%", rel=0.002, abs=0.0051) for i in (0, 1)]
    fB = []
    for i in (0, 1):
        fB += [Felle((rf + b_[i] * EM) * 100, "You used the expected return of the market as the premium. Subtract the risk-free rate first.", i),
               Felle(b_[i] * mrp * 100, "This is the risk premium of the stock. The risk-free rate is missing.", i),
               Felle(b_[i] * EM * 100, "You multiplied beta by the expected return of the market. The line starts in the risk-free rate.", i)]
    bsteg = "".join(f"<p><b>Step {i + (1 if gitt in ('premie', 'to') else 2)}: {n[i]}.</b> {_ep(rf)} + {_et(b_[i])} × {_ep(mrp)} = <b>{_ep(E[i])}</b>.</p>" for i in (0, 1))
    b = tall_del(
        "b", poeng=3, q="<p>What is the expected return on each of the two stocks?</p>", gitt=fraA, svar=svB,
        kort=(f"<p><b>{_ep(E[0])} for {n1} and {_ep(E[1])} for {n2}.</b> E(r) = r<sub>f</sub> + β × market risk premium: {_ep(rf)} + {_et(b_[0])} × {_ep(mrp)} and "
              f"{_ep(rf)} + {_et(b_[1])} × {_ep(mrp)}.</p>"),
        losning=("<p>The security market line gives the expected return that pays for the market risk of a stock. You get the risk-free rate for waiting and a premium for "
                 "each unit of beta.</p>"
                 + ("" if gitt in ("premie", "to") else f"<p><b>Step 1: the market risk premium.</b> E(r<sub>M</sub>) − r<sub>f</sub> = {_ep(EM)} − {_ep(rf)} = {_ep(mrp)}.</p>")
                 + bsteg +
                 f"<p><b>Check.</b> The market has a beta of 1 and an expected return of {_ep(EM)}. {n[0] if b_[0] < 1 else n[1]}"
                 + (f" has a lower beta and must be below that. {n[1] if b_[0] < 1 else n[0]} has a higher beta and must be above.</p>" if (b_[0] < 1) != (b_[1] < 1) else
                    f" and {n[1] if b_[0] < 1 else n[0]} both have a beta {'below' if b_[0] < 1 else 'above'} 1, so both must be {'below' if b_[0] < 1 else 'above'} that.</p>")
                 + "<p><b>Remember:</b> beta multiplies the premium E(r<sub>M</sub>) − r<sub>f</sub>, never E(r<sub>M</sub>) alone.</p>"),
        feller=_ff(svB, fB))

    # ---- (c) kursene
    svC, fC, kC, lC = [], [], [], []
    for i in (0, 1):
        if retning[i] == "fram":
            svC.append(T(f"Expected price of {n[i]} in one year", P1[i], val, rel=0.002, abs=0.0051))
            fC += [Felle(P0[i] * (1 + E[i]), "You left out the dividend. Part of the return comes as a dividend and not as a higher price.", i),
                   Felle(P0[i] * (1 + E[i]) + D[i], "You added the dividend. It is a part of the return, so it must come out of the price.", i),
                   Felle(P0[i] * (1 + EM) - D[i], "You used the expected return of the market instead of the return of the stock.", i)]
            kC.append(f"{n[i]}: {Pv(P0[i])} × {_et(1 + E[i])} − {Pv(D[i])}")
            lC.append(f"<p><b>{n[i]}: from today to next year.</b> The expected return is [E(P<sub>1</sub>) + D<sub>1</sub>]/P<sub>0</sub> − 1. Solve for the price: "
                      f"E(P<sub>1</sub>) = P<sub>0</sub> × [1 + E(r)] − D<sub>1</sub> = {tall(P0[i], 2)} × {_et(1 + E[i])} − {tall(D[i], 2)} = <b>{Pv(P1[i])}</b>.</p>")
        else:
            svC.append(T(f"Price of {n[i]} today", P0[i], val, rel=0.002, abs=0.0051))
            fC += [Felle(P1[i] / (1 + E[i]), "You left out the dividend. The buyer also receives the dividend in one year.", i),
                   Felle((P1[i] + D[i]) / (1 + EM), "You discounted with the expected return of the market instead of the return of the stock.", i),
                   Felle((P1[i] + D[i]) / (1 + rf), "You discounted with the risk-free rate. The price must also pay for the market risk.", i),
                   Felle((P1[i] + D[i]) * (1 - E[i]), "You multiplied by 1 − E(r) instead of dividing by 1 + E(r).", i)]
            kC.append(f"{n[i]}: ({Pv(P1[i])} + {Pv(D[i])})/{_et(1 + E[i])}")
            lC.append(f"<p><b>{n[i]}: from next year to today.</b> Discount everything you expect to receive with the expected return: P<sub>0</sub> = [E(P<sub>1</sub>) + "
                      f"D<sub>1</sub>]/[1 + E(r)] = ({tall(P1[i], 2)} + {tall(D[i], 2)})/{_et(1 + E[i])} = <b>{Pv(P0[i])}</b>.</p>")
    falt = [i for i in (0, 1) if P1[i] < P0[i]]
    sjekk = " ".join(f"{n[i]}: ({tall(P1[i], 2)} + {tall(D[i], 2)} − {tall(P0[i], 2)})/{tall(P0[i], 2)} = {_ep(E[i])}." for i in (0, 1))
    c = tall_del(
        "c", poeng=4, q="<p>Find the two missing prices in the table.</p>",
        gitt=f"<p>From (b): the expected return is {_ep(E[0])} for {n1} and {_ep(E[1])} for {n2}.</p>", svar=svC,
        kort=(f"<p><b>{Pv(P1[0] if retning[0] == 'fram' else P0[0])} for {n1} and {Pv(P1[1] if retning[1] == 'fram' else P0[1])} for {n2}.</b> "
              f"{kC[0]}. {kC[1]}.</p>"),
        losning=("<p>The return on a stock has two parts, the change in price and the dividend. The CAPM gives the total. If you know two of the three numbers price today, "
                 "expected price and dividend, the expected return gives you the last one.</p>" + lC[0] + lC[1]
                 + f"<p><b>Check.</b> Put the numbers back into the return. {sjekk}</p>"
                 + (f"<p>{_liste([n[i] for i in falt])} {'has' if len(falt) == 1 else 'have'} an expected price below today's price and still a positive expected return. The dividend makes "
                    f"up for it.</p>" if falt else "")
                 + "<p><b>Remember:</b> expected price plus dividend equals today's price times 1 + E(r).</p>"),
        feller=_ff(svC, fC, 0.005))

    # ---- (d) to investorer
    svD = [T(f"Share in the risky portfolio, {_A(A[k])}", y[k] * 100, "%", rel=0.002, abs=0.06) for k in (0, 1)]
    fD = []
    for k in (0, 1):
        fD += [Felle(mrp / (A[k] * sM) * 100, "You divided by σ<sub>M</sub> instead of σ<sub>M</sub>².", k),
               Felle(EM / (A[k] * sM ** 2) * 100, "You used the expected return of the market. Only the premium above the risk-free rate counts.", k),
               Felle(2 * y[k] * 100, "You kept the 0.5 from the utility function. It disappears when you maximise.", k)]
    def deling(q):
        return f"{_ep(1 - q)} in the risk-free asset" if q < 1 else f"borrows {_ep(q - 1)}"
    d = blandet_del(
        "d", poeng=5, tall_poeng=2,
        q=(f"<p>Two investors have the utility function U = E(r) − 0.5Aσ². One has {_A(A[0])} and the other {_A(A[1])}. They can invest in all stocks in the market and "
           f"in the risk-free asset. What is the optimal risky portfolio for each of them and how much of their money do they put in it? Explain briefly what is the same and "
           f"what is different in their total portfolios.</p>"),
        gitt=fraA if gitt in ("premie", "to") else None, selvstendig=True, svar=svD,
        tekst_ledd="Which risky portfolio does each investor hold? What is the same, what is different and why?",
        setninger="Answer the text part in at most four sentences.",
        kort=(f"<p><b>Both hold the market portfolio, {_ep(y[0])} of their money with {_A(A[0])} and {_ep(y[1])} with {_A(A[1])}.</b> y* = {_et(mrp)}/(A × {_et(sM)}²). In the CAPM "
              f"the market is the tangent portfolio with the highest Sharpe ratio, so everyone wants it. Risk aversion only decides the split: the investor with {_A(A[1])} "
              f"keeps more in the risk-free asset.</p>"),
        losning=("<p>In the CAPM all investors have the same information, so they all find the same tangent portfolio. Together they own every stock. That tangent portfolio "
                 "must therefore be the market portfolio.</p>"
                 f"<p><b>Step 1: the risky portfolio.</b> Both choose the market. It has the highest Sharpe ratio, {_ep(mrp)}/{_ep(sM)} = {tall(mrp / sM, 3)}. The two stocks "
                 f"above are only a small part of it.</p>"
                 + "".join(f"<p><b>Step {k + 2}: {_A(A[k])}.</b> y* = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub>²) = {_et(mrp)}/({A[k]} × {_et(sM ** 2)}) = <b>{_et(y[k])}</b>. "
                           f"The investor puts {_ep(y[k])} in the market and {deling(y[k])}{'' if y[k] < 1 else ' at the risk-free rate'}.</p>" for k in (0, 1))
                 + f"<p><b>Same and different.</b> The mix of stocks is the same. The split between the market and the risk-free asset is different. The investor with {_A(A[1])} "
                 f"dislikes risk more and holds more of the risk-free asset.</p>"
                 f"<p><b>Check.</b> The standard deviations are {_et(y[0])} × {_ep(sM)} = {_ep(y[0] * sM)} and {_et(y[1])} × {_ep(sM)} = {_ep(y[1] * sM)}. The ratio between them is "
                 f"{tall(A[1] / A[0], 2)}, the same as {A[1]}/{A[0]}.</p>"
                 "<p><b>Classic error.</b> Giving the more risk-averse investor stocks with a low beta. Everyone holds the same stocks.</p>"
                 "<p><b>Remember:</b> in the CAPM everyone holds the market. Only the share differs.</p>"),
        kriterier=["Says that both investors hold the market portfolio as their risky portfolio (1 p)",
                   "Explains why: the market is the tangent portfolio with the highest Sharpe ratio, so the choice does not depend on risk aversion (1 p)",
                   f"Says that risk aversion only decides the split, so the investor with {_A(A[1])} holds more of the risk-free asset (1 p)"],
        feller=_ff(svD, fD))

    # ---- (e) er dette mulig i CAPM?
    M = [_prøv(lambda s=s, ja=ja: _mulig(r, s, ja), 2000) for s, ja in slag]
    e = tekst_del(
        "e", poeng=4, setninger="Answer yes or no for each table and give a reason in one or two sentences.", selvstendig=True,
        q=("<p>Forget the numbers above. The two tables below are independent of each other. For each table: can all the numbers be true in the CAPM? Give a short reason.</p>"
           f"<p><b>Table 1</b></p>{M[0]['tab']}<p><b>Table 2</b></p>{M[1]['tab']}"),
        kort="".join(f"<p><b>Table {k + 1}: {M[k]['svar'].lower()}.</b> {M[k]['kort']}</p>" for k in (0, 1)),
        losning=("<p>The CAPM puts two demands on the numbers. All assets must lie on the same security market line. No asset can have a higher Sharpe ratio than the market "
                 "portfolio. Look at what the table gives you and choose the test.</p>"
                 + "".join(f"<p><b>Table {k + 1}: {M[k]['svar'].lower()}.</b> {M[k]['los']}</p>" for k in (0, 1))
                 + "<p><b>Classic error.</b> Answering yes because the asset with more risk has the higher return. The order can be right while the numbers are impossible.</p>"
                   "<p><b>Remember:</b> with betas, compare the market risk premium each asset implies. With standard deviations and the market, compare Sharpe ratios.</p>"),
        kriterier=[z for k in (0, 1) for z in (f"Table {k + 1}: {M[k]['krit'][0]} (1 p)", f"Table {k + 1}: answers {M[k]['svar'].lower()}, because {M[k]['krit'][1]} (1 p)")])

    # ---- (f) σ mot beta
    h, l_ = ris, 1 - ris
    uns = [sqrt(s_[i] ** 2 - (b_[i] * sM) ** 2) for i in (0, 1)]
    f = tekst_del(
        "f", poeng=3, setninger="Answer in at most three sentences.",
        q=("<p>The stock with the higher standard deviation has the lower expected return. Explain briefly why this is possible in the CAPM.</p>"),
        gitt=(f"<p>From (a) and (b): {n[h]} has σ = {_ep(s_[h])}, β = {_et(b_[h])} and E(r) = {_ep(E[h])}. {n[l_]} has σ = {_ep(s_[l_])}, β = {_et(b_[l_])} and E(r) = "
              f"{_ep(E[l_])}.</p>"),
        kort=(f"<p>The CAPM only pays for systematic risk, which is measured by beta. {n[h]} has the higher standard deviation but the lower beta, so most of its risk is "
              f"firm-specific. Investors diversify that risk away in the market portfolio, so they do not ask for a higher return to carry it.</p>"),
        losning=("<p><b>Two kinds of risk.</b> The standard deviation measures total risk. One part comes from the market and the other from the firm itself. In a large portfolio the "
                 "firm-specific parts cancel out. Only the market part is left. It is proportional to beta.</p>"
                 + f"<p><b>The numbers.</b> The market part of σ is βσ<sub>M</sub>. For {n[h]} it is {_et(b_[h])} × {_ep(sM)} = {_ep(b_[h] * sM)} out of a total of {_ep(s_[h])}. The "
                   f"firm-specific part is √({_et(s_[h])}² − {_et(b_[h] * sM)}²) = {pst(uns[h], 1)}. For {n[l_]} the market part is {_et(b_[l_])} × {_ep(sM)} = {_ep(b_[l_] * sM)} and the "
                   f"firm-specific part is {pst(uns[l_], 1)}.</p>"
                   f"<p><b>Why it is not priced.</b> If firm-specific risk gave extra return, everyone would hold it in a diversified portfolio and earn the extra return without the "
                   f"risk. They would bid up the price until the extra return was gone.</p>"
                   f"<p><b>Classic error.</b> Saying that the numbers contradict the CAPM because more risk must give more return. That holds for beta, not for σ.</p>"
                   "<p><b>Remember:</b> beta decides the expected return. The standard deviation does not.</p>"),
        kriterier=["Says that the CAPM only rewards systematic risk, measured by beta (1 p)",
                   "Says that the standard deviation also contains firm-specific risk, which investors can diversify away (1 p)",
                   f"Says that {n[h]} has the lower beta, so more of its risk is firm-specific (1 p)"])
    CAPMBRUKT.add(andeler)
    return ovelse(case, [a, b, c, d, e, f])


# ---------------------------------------------------------------------------
# ov-apt1 · To faktorer: r_f, faktorporteføljene og arbitrasjen i kroner
# ---------------------------------------------------------------------------
FAKTORER = [("industrial production", "inflation"), ("GDP growth", "the oil price"), ("the long-term interest rate", "the oil price"),
            ("GDP growth", "the credit spread"), ("inflation", "the long-term interest rate"), ("consumer spending", "the exchange rate")]
# (hva casen gir, er D for billig, spørsmålet i (f))
APTFORMER = [
    ("ligning", True, "aksje"), ("tabell", False, "pris"), ("kurs", True, "rf"), ("ligning", False, "rf"),
    ("tabell", True, "aksje"), ("kurs", False, "pris"), ("ligning", True, "pris"), ("tabell", False, "rf"),
    ("kurs", False, "aksje"), ("ligning", False, "aksje"), ("tabell", True, "rf"), ("kurs", True, "pris"),
]
wA, wB, wC = (f"w<sub>{x}</sub>" for x in "ABC")


def _ledd(par):
    """[(1.5, «wA»), (-0.5, «wB»)] gir «1.5wA − 0.5wB». Ledd med koeffisienten 0 tas bort."""
    ut = ""
    for k, navn in par:
        if abs(k) > 1e-12:
            ut += (" − " if k < 0 else " + ") if ut else ("−" if k < 0 else "")
            ut += ("" if abs(abs(k) - 1) < 1e-12 else _et(abs(k))) + navn
    return ut


def _prod(par, e=""):
    """[(0.5, 6.5), (-0.25, 9.5)] gir «0.5 × 6.5 − 0.25 × 9.5», med e bak hvert andre tall."""
    ut = ""
    for k, x in par:
        ut += (" − " if k < 0 else " + ") if ut else ("−" if k < 0 else "")
        ut += f"{_et(abs(k))} × " + (_et(x) + e if x >= 0 else f"({_et(x)}{e})")
    return ut


def _løs_tekst(a11, a12, c1, a21, a22, c2, x, y):
    """Teksten som løser de to ligningene a11·wA + a12·wB = c1 og a21·wA + a22·wB = c2 for hånd."""
    null = lambda z: abs(z) < 1e-12  # noqa: E731
    X, Y = f"{wA} = {_et(x)}", f"{wB} = {_et(y)}"
    if null(a12):
        return f"The first equation gives {X}. Put it into the second and get {Y}."
    if null(a11):
        return f"The first equation gives {Y}. Put it into the second and get {X}."
    if null(a21):
        return f"The second equation gives {Y}. Put it into the first and get {X}."
    if null(a22):
        return f"The second equation gives {X}. Put it into the first and get {Y}."
    if null(a12 - a22):
        hvordan, k, c = "Subtract the second equation from the first", a11 - a21, c1 - c2
    elif null(a12 + a22):
        hvordan, k, c = "Add the two equations", a11 + a21, c1 + c2
    elif null(a22 - 1):
        hvordan, k, c = f"Multiply the second equation by {_et(a12)} and subtract it from the first", a11 - a21 * a12, c1 - c2 * a12
    elif null(a12 - 1):
        hvordan, k, c = f"Multiply the first equation by {_et(a22)} and subtract the second", a11 * a22 - a21, c1 * a22 - c2
    else:
        hvordan, k, c = f"Multiply the first equation by {_et(a22)} and the second by {_et(a12)}. Subtract", a11 * a22 - a21 * a12, c1 * a22 - c2 * a12
    return f"{hvordan}, so that {wB} disappears: {_ledd([(k, wA)])} = {_et(c)}. This gives {X}. Put it back and get {Y}."


@oppgave("ov-apt1", tema="apt", tittel="Two factors and a mispriced portfolio", antall=12, sjanger="arbitrasje",
         kilde="Spring 2023 Q3, Fall 2026 Q3")
@_former(APTFORMER)
def _(r, form):
    gitt, billig, hva = form

    def betaer():
        """Tre porteføljer der alle de ni vektene går opp i 5 %. Eksponeringene er i tideler."""
        t = [(r.randrange(-5, 21), r.randrange(-5, 21)) for _ in range(3)]
        (a1, a2), (b1, b2), (c1, c2) = t
        D = (a1 - c1) * (b2 - c2) - (b1 - c1) * (a2 - c2)
        if D == 0 or 0 in (a1, a2, b1, b2, c1, c2) or len(set(t)) < 3 or sum(x < 0 for x in (a1, a2, b1, b2, c1, c2)) > 2:
            raise Avvis("eksponeringene duger ikke")
        W = []
        for m1, m2 in ((0, 0), (10, 0), (0, 10)):
            nA = (m1 - c1) * (b2 - c2) - (b1 - c1) * (m2 - c2)
            nB = (a1 - c1) * (m2 - c2) - (a2 - c2) * (m1 - c1)
            if nA * 20 % D or nB * 20 % D:
                raise Avvis("vil ha vekter som går opp i 5 %")
            w = (nA / D, nB / D, 1 - nA / D - nB / D)
            if any(not 0.05 <= abs(x) <= 2.5 for x in w):
                raise Avvis("vektene er for store eller for små")
            W.append(w)
        return [(x / 10, y / 10) for x, y in t], W

    be, W = _prøv(betaer, 40000)

    def premier():
        rf, l1, l2 = r.choice([1, 1.5, 2, 2, 2.5, 3, 3, 4]), r.choice([2, 2.5, 3, 4, 5, 6]), r.choice([2, 2.5, 3, 4, 5, 6])
        E = [rf + x * l1 + y * l2 for x, y in be]
        if len({rf, l1, l2}) < 3 or min(E) < 0.5 or max(E) > 20 or min(abs(E[i] - E[j]) for i, j in ((0, 1), (0, 2), (1, 2))) < 0.3:
            raise Avvis("forventningene er urimelige")
        return rf, l1, l2, E

    rf, l1, l2, E = _prøv(premier, 300)
    E1, E2 = rf + l1, rf + l2                                # forventningen til de to faktorporteføljene

    def ny():
        d1, d2 = r.choice([-5, -4, -2, 4, 5, 6, 8, 12, 15, 16, 18, 20]) / 10, r.choice([-5, -4, -2, 4, 5, 6, 8, 12, 15, 16, 18, 20]) / 10
        rest = 1 - d1 - d2
        rett = rf + d1 * l1 + d2 * l2
        avvik = r.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6])
        ED = rett + (avvik if billig else -avvik)
        if d1 == d2 or min(d1, d2) < 0 and max(d1, d2) < 0.8 or abs(rest) < 0.15 or not 3 <= rett <= 18 or (d1, d2) in be:
            raise Avvis("den nye porteføljen duger ikke")
        return d1, d2, rest, rett, avvik, ED

    d1, d2, rest, rett, avvik, ED = _prøv(ny, 400)
    M = r.choice([5, 10, 10, 10, 20, 25, 40, 50])            # millioner i D
    gevinst = M * 1e6 * avvik / 100
    s = 1 if billig else -1
    utfall = [(r.choice([-4, -3, -2, 2, 3, 4]), r.choice([-4, -3, -2, 2, 3, 4])), (r.choice([-12, -10, -8, 8]), r.choice([-12, -10, -9, 6]))]
    if utfall[0][0] == utfall[0][1] or utfall[1][0] == utfall[1][1]:
        raise Avvis("vil ha ulike utslag")
    k = r.choice(FAKTORER)

    # Kontroll 1: prisligningene løst rett fram gir de samme premiene.
    sol = _los([[1, x, y] for x, y in be], E)
    for a_, b_, n_ in zip(sol, (rf, l1, l2), ("r_f", "λ1", "λ2")):
        _lik(a_, b_, n_)
    for w, mål, e in zip(W, ((0, 0), (1, 0), (0, 1)), (rf, E1, E2)):
        _lik(sum(x * y for x, y in zip(w, E)), e, "forventningen til porteføljen")
        for j in (0, 1):
            _lik(1 + sum(x * y[j] for x, y in zip(w, be)), 1 + mål[j], "eksponeringen")
    # Kontroll 2: handelen utført i A, B, C og den risikofrie investeringen gir samme gevinst i begge utfall.
    vABC = [d1 * p + d2 * q for p, q in zip(W[1], W[2])]
    for f1, f2 in utfall:
        rD = ED + d1 * f1 + d2 * f2
        kopi = rest * rf + sum(v * (e + x * f1 + y * f2) for v, e, (x, y) in zip(vABC, E, be))
        _lik(s * (rD - kopi) / 100 * M * 1e6, gevinst, "gevinsten")

    # ---- casen
    P = lambda x: _et(x) + "%"  # noqa: E731
    F1, F2 = "F<sub>1</sub>", "F<sub>2</sub>"
    kurs = kursD = None
    if gitt == "kurs":
        def kurser():
            K = [r.choice([20, 25, 40, 50, 60, 80, 100, 120, 125, 150, 200, 250]) for _ in range(4)]
            V = [p * (1 + e / 100) for p, e in zip(K, E + [ED])]
            if len(set(K)) < 4 or any(not _pen(v, 2) for v in V):
                raise Avvis("vil ha pene kurser")
            return list(zip(K, V))
        kurs = _prøv(kurser, 4000)
        kursD = kurs.pop()
        tabell = _tab(["Portfolio", "Price today", "Expected value in one year", "Exposure to " + F1, "Exposure to " + F2],
                      [["ABC"[i], penger(kurs[i][0], 2, "NOK"), penger(kurs[i][1], 2, "NOK"), _et(be[i][0]), _et(be[i][1])] for i in range(3)])
    elif gitt == "tabell":
        tabell = _tab(["Portfolio", "E(r)", "Exposure to " + F1, "Exposure to " + F2], [["ABC"[i], P(E[i]), _et(be[i][0]), _et(be[i][1])] for i in range(3)])
    else:
        tabell = "<p>" + "<br>".join(f"r<sub>{'ABC'[i]}</sub> = {P(E[i])} + ".replace("+ ", "+ " if be[i][0] > 0 else "− ")
                                     + _ledd([(abs(be[i][0]), F1), (be[i][1], F2)]) for i in range(3)) + "</p>"
    case = (f"<p>Returns follow a two-factor model: r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>{F1} + β<sub>i2</sub>{F2} + e<sub>i</sub>. {F1} is the surprise in {k[0]} and "
            f"{F2} is the surprise in {k[1]}. Both have an expected value of zero. The firm-specific part is e<sub>i</sub>.</p>"
            f"<p>Portfolios A, B and C are well diversified and correctly priced:</p>{tabell}"
            f"<p>There is also a risk-free asset, but you do not know its return. You can sell short and borrow without limits. A negative weight means a short sale. "
            f"Give weights and returns in percent.</p>")

    # ---- løsningen av de to ligningene for et mål (m1, m2)
    (a1, a2), (b1, b2), (c1, c2) = be
    def system(m1, m2, w):
        a11, a12, h1 = a1 - c1, b1 - c1, m1 - c1
        a21, a22, h2 = a2 - c2, b2 - c2, m2 - c2
        lign = f"{_ledd([(a11, wA), (a12, wB)])} = {_et(h1)}<br>{_ledd([(a21, wA), (a22, wB)])} = {_et(h2)}"
        return lign, _løs_tekst(a11, a12, h1, a21, a22, h2, w[0], w[1])

    def feil_fortegn(m1, m2):
        """Svaret når minustegnet på den første negative eksponeringen blir borte. None når det ikke går opp."""
        z = [list(x) for x in be]
        for i in range(3):
            for j in (0, 1):
                if z[i][j] < 0:
                    z[i][j] = -z[i][j]
                    L = [[1, 1, 1], [x[0] for x in z], [x[1] for x in z]]
                    D = (z[0][0] - z[2][0]) * (z[1][1] - z[2][1]) - (z[1][0] - z[2][0]) * (z[0][1] - z[2][1])
                    if abs(D) < 1e-9:
                        return None
                    w = _los(L, [1, m1, m2])
                    return w, sum(x * y for x, y in zip(w, E)), "ABC"[i], j + 1
        return None

    def eksp(w):
        return (f"factor 1: {_prod([(w[i], be[i][0]) for i in range(3)])} = {_et(sum(w[i] * be[i][0] for i in range(3)) + 0.0)}. "
                f"Factor 2: {_prod([(w[i], be[i][1]) for i in range(3)])} = {_et(sum(w[i] * be[i][1] for i in range(3)) + 0.0)}.").replace("−0.", "−0.").replace("= −0.0000", "= 0")

    forv = lambda w: _prod([(w[i], E[i]) for i in range(3)], "%")  # noqa: E731
    Etxt = f" The expected returns are {P(E[0])} for A, {P(E[1])} for B and {P(E[2])} for C." if gitt == "kurs" else ""

    def vektsvar(w, slutt, navn, siste):
        return [T(f"Weight of A in {navn}", w[0] * 100, "%", rel=0.005, abs=0.2), T(f"Weight of B in {navn}", w[1] * 100, "%", rel=0.005, abs=0.2),
                T(siste, slutt, "%", rel=0.002, abs=0.021)]

    def vektfeller(sv, m1, m2, andre, minus_i=None):
        """andre = [(vekter, siste tall eller None, tekst)]"""
        ut = []
        f = feil_fortegn(m1, m2)
        if f:
            w, e, p_, j = f
            tk = f"You lost the minus sign on the exposure of {p_} to factor {j}."
            ut += [Felle(w[0] * 100, tk, 0), Felle(w[1] * 100, tk, 1), Felle(e - (minus_i or 0), tk, 2)]
        for w, e, tk in andre:
            if w:
                ut += [Felle(w[0] * 100, tk, 0), Felle(w[1] * 100, tk, 1)]
            if e is not None:
                ut.append(Felle(e, tk, 2))
        # to feil kan treffe riktig tall på ett av feltene. Da er de ikke en feil der.
        def nær_rett(f):
            t = sv[f.i]
            return abs(f.verdi - t.verdi) <= max(2 * (t.abs or 0), 0.02 * abs(t.verdi)) + 1e-12
        return _ff(sv, [f for f in ut if not nær_rett(f)])

    # ---- (a) den risikofrie renten
    w0, w1, w2 = W
    lign, løst = system(0, 0, w0)
    kursledd = ""
    if gitt == "kurs":
        kursledd = ("<p><b>Step 0: expected returns.</b> " + " ".join(f"{'ABC'[i]}: {_et(kurs[i][1], 2)}/{_et(kurs[i][0], 2)} − 1 = {P(E[i])}." for i in range(3)) + "</p>")
    svA = vektsvar(w0, rf, "the portfolio", "Risk-free rate")
    a = tall_del(
        "a", poeng=4, svar=svA,
        q="<p>Build a portfolio of A, B and C with no exposure to the two factors. What are the weights of A and B? What is the risk-free rate?</p>",
        kort=(f"<p><b>{P(w0[0] * 100)} in A, {P(w0[1] * 100)} in B and r<sub>f</sub> = {P(rf)}.</b> The rest, {P(w0[2] * 100)}, is in C. The portfolio has no risk, so it must earn "
              f"r<sub>f</sub>: {forv(w0)}.</p>"),
        losning=("<p>A portfolio with no exposure to the two factors has no factor risk. It is also well diversified, so it has no firm-specific risk. Its return is certain and must be "
                 "r<sub>f</sub>. Otherwise you could earn money without risk.</p>" + kursledd +
                 f"<p><b>Step 1: three demands.</b> The weights sum to 1 and both exposures are 0:<br>{wA} + {wB} + {wC} = 1<br>{_ledd([(a1, wA), (b1, wB), (c1, wC)])} = 0<br>"
                 f"{_ledd([(a2, wA), (b2, wB), (c2, wC)])} = 0</p>"
                 f"<p><b>Step 2: remove C.</b> Put {wC} = 1 − {wA} − {wB} into the last two:<br>{lign}</p>"
                 f"<p><b>Step 3: solve.</b> {løst} The rest is in C: {wC} = {_et(w0[2])}.</p>"
                 f"<p><b>Step 4: the expected return.</b> r<sub>f</sub> = {forv(w0)} = <b>{P(rf)}</b>.</p>"
                 f"<p><b>Check.</b> The exposures are zero. Exposure to {eksp(w0)}</p>"
                 "<p><b>Remember:</b> no risk means the risk-free rate. Do not forget that the weights must sum to 1.</p>"),
        feller=vektfeller(svA, 0, 0, [(w1, E1, "This is the portfolio with an exposure of 1 to factor 1. Here both exposures must be 0."),
                                      (w2, E2, "This is the portfolio with an exposure of 1 to factor 2. Here both exposures must be 0.")]))

    # ---- (b) og (c) faktorporteføljene
    def faktordel(l, nr, w, w_annen, lam, Epfp, E_annen):
        m = (1, 0) if nr == 1 else (0, 1)
        an = 3 - nr
        lign, løst = system(*m, w)
        sv = vektsvar(w, lam, f"factor portfolio {nr}", f"Risk premium of factor {nr}")
        if l == "b":
            sjekk = f"<p><b>Check.</b> Exposure to {eksp(w)}</p>"
            husk = "the premium of a factor is the expected return of its pure factor portfolio minus the risk-free rate."
        else:
            sjekk = ("<p><b>Check.</b> The three numbers must price A, B and C. " + " ".join(
                f"{'ABC'[i]}: {P(rf)} {'−' if be[i][0] < 0 else '+'} {_et(abs(be[i][0]))} × {P(l1)} {'−' if be[i][1] < 0 else '+'} {_et(abs(be[i][1]))} × {P(l2)} = {P(E[i])}." for i in range(3)) + " ✓</p>")
            husk = "with three correctly priced portfolios you can find r<sub>f</sub> and both premiums. After that you can price any well-diversified portfolio."
        return tall_del(
            l, poeng=4, svar=sv, gitt=f"<p>From (a): the risk-free rate is {P(rf)}.{Etxt}</p>",
            q=(f"<p>Build a pure factor portfolio for factor {nr} from A, B and C. It has an exposure of 1 to {F1 if nr == 1 else F2} and 0 to {F2 if nr == 1 else F1}. What are the weights "
               f"of A and B? What is the risk premium of factor {nr}?</p>"),
            kort=(f"<p><b>{P(w[0] * 100)} in A, {P(w[1] * 100)} in B and a risk premium of {P(lam)}.</b> The rest, {P(w[2] * 100)}, is in C. The portfolio has an expected return of "
                  f"{forv(w)} = {P(Epfp)}. Subtract r<sub>f</sub> = {P(rf)}.</p>"),
            losning=(f"<p>A pure factor portfolio follows one factor and nothing else. What it earns above r<sub>f</sub> is the pay for one unit of that risk. This is the risk premium "
                     f"λ<sub>{nr}</sub>.</p>"
                     f"<p><b>Step 1: the equations.</b> The exposure to factor {nr} is now 1 and the exposure to factor {an} is 0. The weights still sum to 1. With {wC} = 1 − {wA} − {wB} you "
                     f"get<br>{lign}</p>"
                     f"<p><b>Step 2: solve.</b> {løst} The rest is in C: {wC} = {_et(w[2])}.</p>"
                     f"<p><b>Step 3: the expected return.</b> {forv(w)} = {P(Epfp)}.</p>"
                     f"<p><b>Step 4: the premium.</b> λ<sub>{nr}</sub> = {P(Epfp)} − {P(rf)} = <b>{P(lam)}</b>.</p>" + sjekk +
                     f"<p><b>Classic error.</b> Giving {P(Epfp)} as the premium. The factor portfolio also earns the risk-free rate.</p>"
                     f"<p><b>Remember:</b> {husk}</p>"),
            feller=vektfeller(sv, *m, [(None, Epfp, "This is the expected return of the factor portfolio. Subtract the risk-free rate to get the premium."),
                                       (w_annen, E_annen - rf, f"This is the pure factor portfolio for factor {an}. Here the exposure to factor {nr} is 1."),
                                       (w0, None, "This portfolio has no exposure to either factor. Here one exposure must be 1.")], rf))

    b = faktordel("b", 1, w1, w2, l1, E1, E2)
    c = faktordel("c", 2, w2, w1, l2, E2, E1)

    # ---- (d) den nye porteføljen
    mill_ = lambda x: f"NOK&nbsp;{_et(abs(x))} million"  # noqa: E731
    kjøp, selg = ("buy", "sell") if billig else ("sell", "buy")
    ben = [(f"D", s * M), ("Factor portfolio 1", -s * d1 * M), ("Factor portfolio 2", -s * d2 * M), ("Risk-free asset", -s * rest * M)]
    if gitt == "kurs":
        Dtekst = (f"costs {penger(kursD[0], 2, 'NOK')} today and has an expected value of {penger(kursD[1], 2, 'NOK')} in one year. Its exposure is {_et(d1)} to {F1} and {_et(d2)} to {F2}")
        Dregn = f"D offers {_et(kursD[1], 2)}/{_et(kursD[0], 2)} − 1 = {P(ED)}"
    elif gitt == "tabell":
        Dtekst = f"has an expected return of {P(ED)}. Its exposure is {_et(d1)} to {F1} and {_et(d2)} to {F2}"
        Dregn = f"D offers {P(ED)}"
    else:
        Dtekst = f"follows r<sub>D</sub> = {P(ED)} {'−' if d1 < 0 else '+'} {_ledd([(abs(d1), F1), (d2, F2)])}"
        Dregn = f"D offers {P(ED)}"
    fair = f"{P(rf)} {'−' if d1 < 0 else '+'} {_et(abs(d1))} × {P(l1)} {'−' if d2 < 0 else '+'} {_et(abs(d2))} × {P(l2)}"
    svD = [T("Expected return D should have", rett, "%", rel=0.002, abs=0.021)]
    fD = [Felle(rf + d1 * E1 + d2 * E2, "You used the expected returns of the factor portfolios as premiums. Subtract the risk-free rate first.", 0),
          Felle(rett - rf, "You left out the risk-free rate.", 0),
          Felle(rf + abs(d1) * l1 + abs(d2) * l2, "You lost the minus sign on an exposure of D.", 0) if min(d1, d2) < 0 else None,
          Felle(rf + d1 * l2 + d2 * l1, "You switched the two risk premiums.", 0)]
    if any(f and abs(f.verdi - ED) < 0.06 for f in fD):
        raise Avvis("en feil gir akkurat den observerte forventningen")

    def beinord(navn, x):
        if navn == "Risk-free asset":
            return ("lend " if x > 0 else "borrow ") + mill_(x) + " at the risk-free rate"
        navn = navn if navn == "D" else navn[0].lower() + navn[1:]
        return ("buy " if x > 0 else "sell ") + mill_(x) + f" of {navn}"
    handel = _liste([beinord(n_, x) for n_, x in ben])
    handel_ = handel[0].upper() + handel[1:]
    rader = []
    for (n_, x), (e1, e2), er in zip(ben, ((d1, d2), (1, 0), (0, 1), (0, 0)), (ED, E1, E2, rf)):
        rader.append([n_, ("+" if x > 0 else "") + _et(x), _et(x * e1 + 0.0) if e1 else "0", _et(x * e2 + 0.0) if e2 else "0", ("+" if x * er > 0 else "") + _et(x * er / 100, 0, 4)])
    rader.append(["<b>Sum</b>", "<b>0</b>", "<b>0</b>", "<b>0</b>", f"<b>+{_et(gevinst / 1e6, 0, 4)}</b>"])
    handelstab = _tab(["NOK million", "Position", f"Exposure to {F1}", f"Exposure to {F2}", "Expected gain"], rader)
    d = blandet_del(
        "d", poeng=5, tall_poeng=2, svar=svD, feller=_ff(svD, fD, 0.015),
        q=(f"<p>A new portfolio D is also well diversified. It {Dtekst}. What expected return should D have? Is there an arbitrage? If there is, use the two pure factor "
           f"portfolios and describe the trade with NOK&nbsp;{M} million in D. Give the amount in every position.</p>"),
        gitt=(f"<p>From (a) to (c): the risk-free rate is {P(rf)}. The risk premium is {P(l1)} for factor 1 and {P(l2)} for factor 2.</p>"),
        tekst_ledd="Is there an arbitrage? Which positions do you take and how much money is in each?",
        setninger="Answer the text part in at most four sentences or as a small table.",
        kort=(f"<p><b>D should have {P(rett)}, so there is an arbitrage. {handel_}.</b> {Dregn}, so it is too {'cheap' if billig else 'expensive'}. {'You sell' if billig else 'You buy'} a copy of D with "
              f"the same exposures: {P(d1 * 100)} in factor portfolio 1, {P(d2 * 100)} in factor portfolio 2 and {P(rest * 100)} in the risk-free asset.</p>"),
        losning=("<p>D is well diversified, so its only risk is the two factors. You can copy it with the factor portfolios and the risk-free asset. Two investments with the same risk must "
                 "have the same expected return.</p>"
                 f"<p><b>Step 1: the correct return.</b> λ<sub>0</sub> + β<sub>D1</sub>λ<sub>1</sub> + β<sub>D2</sub>λ<sub>2</sub> = {fair} = <b>{P(rett)}</b>.</p>"
                 f"<p><b>Step 2: cheap or expensive?</b> {Dregn}, which is too {'much' if billig else 'little'}. A return that is too {'high' if billig else 'low'} means a price that is too "
                 f"{'low' if billig else 'high'}. {'Buy' if billig else 'Sell'} D and {'sell' if billig else 'buy'} the copy.</p>"
                 f"<p><b>Step 3: the copy.</b> It needs {_et(d1)} in factor portfolio 1 and {_et(d2)} in factor portfolio 2. The rest is risk-free: 1 − {_et(d1) if d1 > 0 else '(' + _et(d1) + ')'} − "
                 f"{_et(d2) if d2 > 0 else '(' + _et(d2) + ')'} = {_et(rest)}. {'You sell the copy, so every sign turns around.' if billig else 'You buy the copy, so the signs stay.'}</p>"
                 + f"<p><b>Step 4: the amounts.</b> A plus is money you invest and a minus is money you receive:</p>{handelstab}"
                 "<p><b>Check.</b> You use no money of your own and have no exposure to the factors. What is left is a certain gain.</p>"
                 "<p><b>Classic error.</b> Leaving out the risk-free position. Then the money does not add up to zero.</p>"
                 "<p><b>Remember:</b> with the same risk, buy the side with the high expected return and sell the other.</p>"),
        kriterier=[f"Says that there is an arbitrage because D has an expected return of {P(ED)} and should have {P(rett)}, so D is too {'cheap' if billig else 'expensive'} (1 p)",
                   f"{'Buys D and sells' if billig else 'Sells D and buys'} a copy of D with the same factor exposures for the same amount (1 p)",
                   f"Gives the amounts: {beinord(*ben[1])}, {beinord(*ben[2])} and {beinord(*ben[3])} (1 p)"])

    # ---- (e) gevinsten i to utfall
    def ret(e, f1, f2):
        return e + d1 * f1 + d2 * f2
    svE = [T(f"Profit in case {i + 1}", gevinst, "NOK", rel=0.002) for i in (0, 1)]
    fE = []
    for i, (f1, f2) in enumerate(utfall):
        L = ret(ED if billig else rett, f1, f2)
        fE += [Felle(-gevinst, "You have the two sides the wrong way round. Buy the one with the high expected return.", i),
               Felle(L / 100 * M * 1e6, "This is only the side you bought. Subtract what you owe on the side you sold.", i) if abs(L) > 0.05 else None,
               Felle(s * (ED - d1 * E1 - d2 * E2) / 100 * M * 1e6, "You left out the risk-free position.", i),
               Felle(10 * gevinst, f"This is ten times too much. {P(avvik)} is {_et(avvik / 100, 0, 4)}.", i)]
    utab = _tab(["", F1, F2], [[f"Case {i + 1}", f"{_et(f1)}%", f"{_et(f2)}%"] for i, (f1, f2) in enumerate(utfall)])
    ru = []
    for i, (f1, f2) in enumerate(utfall):
        ru.append((ret(ED, f1, f2), ret(rett, f1, f2)))
    lt = lambda x: (("+" if x > 0 else "") + tall(x)) if abs(x) > 0.5 else "0"  # noqa: E731
    etab = _tab(["", "Case 1", "Case 2"], [
        ["Return on D", P(ru[0][0]), P(ru[1][0])],
        ["Return on the copy", P(ru[0][1]), P(ru[1][1])],
        [f"NOK from the long side ({'D' if billig else 'the copy'})"] + [lt((x[0] if billig else x[1]) / 100 * M * 1e6) for x in ru],
        [f"NOK from the short side ({'the copy' if billig else 'D'})"] + [lt(-(x[1] if billig else x[0]) / 100 * M * 1e6) for x in ru],
        ["<b>Profit in NOK</b>"] + [f"<b>{lt(gevinst)}</b>"] * 2])
    e = blandet_del(
        "e", poeng=4, tall_poeng=2, svar=svE, feller=_ff(svE, fE),
        q=(f"<p>You make the trade from (d) with NOK&nbsp;{M} million in D. What is your profit after one year in each of the two cases? Explain briefly why the profit does or does not depend on "
           f"the factors.</p>{utab}"),
        gitt=(f"<p>From (a) to (d): D has an expected return of {P(ED)}, an exposure of {_et(d1)} to factor 1 and an exposure of {_et(d2)} to factor 2. A portfolio with the same exposures should "
              f"have {P(rett)}. Factor portfolio 1 has an expected return of {P(E1)}, factor portfolio 2 has {P(E2)} and the risk-free rate is {P(rf)}. The trade: {handel}.</p>"),
        tekst_ledd="Why does the profit depend or not depend on the factors?", setninger="Answer the text part in at most three sentences.",
        kort=(f"<p><b>NOK&nbsp;{tall(gevinst)} in both cases.</b> The profit is {tall(M * 1e6)} × {P(avvik)}. D and the copy have the same factor exposures. You own one and owe the other, so the factor "
              f"terms cancel. Both are well diversified, so no firm-specific risk is left.</p>"),
        losning=("<p>Put the surprises into the two returns. D and the copy move together, because they have the same exposures.</p>"
                 f"<p><b>Step 1: the returns.</b> D earns {P(ED)} {'−' if d1 < 0 else '+'} {_ledd([(abs(d1), F1), (d2, F2)])}. The copy earns {P(rett)} {'−' if d1 < 0 else '+'} "
                 f"{_ledd([(abs(d1), F1), (d2, F2)])}.</p>"
                 f"<p><b>Step 2: the money.</b> You have NOK&nbsp;{tall(M * 1e6)} on each side:</p>{etab}"
                 f"<p><b>Step 3: the short way.</b> The factor terms are the same on both sides and cancel. The profit is {tall(M * 1e6)} × ({P(max(ED, rett))} − {P(min(ED, rett))}) = "
                 f"<b>NOK&nbsp;{tall(gevinst)}</b> whatever the factors do.</p>"
                 "<p><b>Classic error.</b> Only counting the side you bought. That side has all the factor risk. The short side removes it.</p>"
                 "<p><b>Remember:</b> a profit that is the same in every case and needs no money today is an arbitrage.</p>"),
        kriterier=["Says that the long and the short side have the same factor exposures, so the factor terms cancel (1 p)",
                   "Says that the profit is always the difference in expected return times the amount, because no other risk is left (1 p)"])

    # ---- (f) forståelse
    if hva == "aksje":
        q = "<p>A single stock has the same factor exposures and the same expected return as D. Explain briefly whether you can make the same arbitrage with the stock.</p>"
        g_ = f"<p>From (d): D has an expected return of {P(ED)}. A well-diversified portfolio with the same exposures should have {P(rett)}.</p>"
        kort = ("<p>No, because a single stock also has firm-specific risk, which is not in the copy. You can hedge the two factors but not the firm-specific part, so the trade can lose money. It may be a "
                "good bet, but it is not an arbitrage. The APT only prices well-diversified portfolios exactly.</p>")
        los = (f"<p><b>The question.</b> The stock looks as {'cheap' if billig else 'expensive'} as D. The difference is the firm-specific part e of its return.</p>"
               f"<p><b>Well-diversified portfolio.</b> With many stocks the firm-specific parts cancel out. Only the factors are left and the copy removes them. The profit is certain.</p>"
               f"<p><b>Single stock.</b> The return is E(r) + β<sub>1</sub>{F1} + β<sub>2</sub>{F2} + e. The copy removes the two factor terms. Nothing removes e. If "
               f"{'you buy the stock and the firm gets bad news' if billig else 'you sell the stock short and the firm gets good news'}, you lose money.</p>"
               f"<p><b>What it means for the price.</b> Without a riskless trade nobody is forced to push the price back. The APT therefore says little about one single stock.</p>"
               "<p><b>Classic error.</b> Using the formula r<sub>f</sub> + β<sub>1</sub>λ<sub>1</sub> + β<sub>2</sub>λ<sub>2</sub> as an exact price for a single stock.</p>"
               "<p><b>Remember:</b> an arbitrage has no risk. A single stock always has some.</p>")
        krit = ["Says no: it is not an arbitrage (1 p)", "Says that a single stock has firm-specific risk that the copy does not remove (1 p)",
                "Says that the trade can therefore lose money, or that the APT only holds exactly for well-diversified portfolios (1 p)"]
    elif hva == "pris":
        opp = "up" if billig else "down"
        q = "<p>Many investors find the arbitrage. Explain briefly what happens to the price and the expected return of D and when it stops.</p>"
        g_ = f"<p>From (d): D has an expected return of {P(ED)} and should have {P(rett)}.</p>"
        kort = (f"<p>Investors {kjøp} D and {selg} the copy, which pushes the price of D {opp}. The expected value next year is the same, so a {'higher' if billig else 'lower'} price today gives a "
                f"{'lower' if billig else 'higher'} expected return. It stops when D has an expected return of {P(rett)}. Then the copy is just as good.</p>")
        los = (f"<p><b>The trade.</b> D is too {'cheap' if billig else 'expensive'}. Everyone who sees it wants to {kjøp} D and {selg} the copy. The trade needs no money and has no risk, so everyone "
               f"wants to do it on a large scale.</p>"
               f"<p><b>The price.</b> The {'demand' if billig else 'supply'} pushes the price of D {opp}. The value you expect in one year has not changed. When the price today is "
               f"{'higher' if billig else 'lower'}, the expected return is {'lower' if billig else 'higher'}.</p>"
               f"<p><b>Example.</b> Say that D is worth 100 today. The expected value is {_et(100 + ED)}. With the correct return the price is {_et(100 + ED)}/{_et(1 + rett / 100)} = "
               f"{tall((100 + ED) / (1 + rett / 100), 2)}. The price {'rises' if billig else 'falls'} by {tall(abs((100 + ED) / (1 + rett / 100) - 100), 2)}%.</p>"
               f"<p><b>The end.</b> It stops when the expected return is {P(rett)}. Then D and the copy give the same return for the same risk. There is nothing more to gain.</p>"
               "<p><b>Classic error.</b> Moving price and expected return in the same direction. For a given value next year they move in opposite directions.</p>"
               "<p><b>Remember:</b> a few investors are enough. The arbitrage itself pushes the price to its correct level.</p>")
        krit = [f"Says that investors {kjøp} D, so its price goes {opp} (1 p)", f"Says that a {'higher' if billig else 'lower'} price means a {'lower' if billig else 'higher'} expected return (1 p)",
                f"Says that it stops when D has the correct expected return of {P(rett)}, the same as the copy (1 p)"]
    else:
        q = "<p>Explain briefly why the portfolio in (a) must earn exactly the risk-free rate.</p>"
        g_ = f"<p>From (a): the portfolio has {P(w0[0] * 100)} in A, {P(w0[1] * 100)} in B and {P(w0[2] * 100)} in C. It has no exposure to the two factors.</p>"
        kort = ("<p>It has no exposure to the factors and no firm-specific risk, because A, B and C are well diversified. Its return is therefore certain. If it earned more than r<sub>f</sub>, "
                "you could borrow at r<sub>f</sub> and buy it for a sure gain. If it earned less, you would do the opposite.</p>")
        los = ("<p><b>No risk.</b> The return of a portfolio has three uncertain parts: the exposure to factor 1, the exposure to factor 2 and the firm-specific part. The two exposures are zero "
               "by construction. The firm-specific part is zero because A, B and C are well diversified. Nothing uncertain is left.</p>"
               "<p><b>If it earned more than r<sub>f</sub>.</b> Borrow at r<sub>f</sub> and buy the portfolio. You use no money of your own and the gain is certain. Everyone would do it. The prices would "
               "change until the difference was gone.</p>"
               "<p><b>If it earned less.</b> Sell the portfolio short and put the money in the risk-free asset. The gain is again certain.</p>"
               "<p><b>Conclusion.</b> Two investments without risk must have the same return. The only return without an arbitrage is r<sub>f</sub>.</p>"
               "<p><b>Classic error.</b> Only saying that the exposures are zero. A portfolio of a few stocks could also have zero exposures and still be risky because of firm-specific risk.</p>"
               "<p><b>Remember:</b> no arbitrage means that the same risk gives the same expected return. That also holds for no risk at all.</p>")
        krit = ["Says that the portfolio has no factor risk (1 p)", "Says that it has no firm-specific risk because A, B and C are well diversified, so its return is certain (1 p)",
                "Says that any other return than r<sub>f</sub> would give an arbitrage, for example by borrowing at r<sub>f</sub> and buying the portfolio (1 p)"]
    f = tekst_del("f", poeng=3, q=q, gitt=g_, setninger="Answer in at most four sentences.", kort=kort, losning=los, kriterier=krit)
    return ovelse(case, [a, b, c, d, e, f])
