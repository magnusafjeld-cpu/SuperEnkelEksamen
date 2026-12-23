# -*- coding: utf-8 -*-
"""FIE400 Investments, eksamensoppgaver om renter (/ov).

   ov-durasjon1  en portefølje av nullkupongobligasjoner: verdi og durasjon, eksakt mot
                 tilnærmet kursendring, immunisering med et lang/kort-par som koster null,
                 ett år senere, en kupongobligasjon (pris, durasjon, YTM) og intuisjonen.
                 Bygd etter vår 2026 oppgave 3 og vår 2024 oppgave 3.
   ov-kurve1     renter og priser, en kupongobligasjon mot kopien, en terminrente, et
                 terminlån eller en spareplan med flere betalinger, den implisitte renten
                 og hva som skjer når rentene flytter seg.
                 Bygd etter vår 2023 (nullkuponger og kupongobligasjon) og høst 2025 og 2026.

   Konvensjoner (kursets): årlig forrentning, hver betaling med nullkupongrenten for sitt
   eget år, porteføljevekter i markedsverdi, durasjonsregelen deler på 1 + YTM. Ett år senere
   er forfalte obligasjoner ute, og løpetidene er ett år kortere på samme kurve.

   Hver variant har sin plan (hva som er gitt, hvilke løpetider, hvilken vinkel i (f)), så de
   tolv variantene dekker bredden. Svaret er alltid det uavrundede tallet. Regnestykker som
   vises, er trukket slik at de viste tallene gir det viste svaret.
"""
from ov_lib import *  # noqa: F401,F403

_NR = {}


def _plan(oid, planer):
    """Planen for den neste varianten. Telleren går først når varianten er levert."""
    return planer[_NR.get(oid, 0) % len(planer)]


def _levert(oid, ov):
    _NR[oid] = _NR.get(oid, 0) + 1
    return ov


def _trekk(r, lag, forsok=6000):
    """Kjør lag(r) til tallene er pene nok. Det siste avviket går videre til byggeren."""
    siste = "ingen forsøk"
    for _ in range(forsok):
        try:
            return lag(r)
        except Avvis as e:
            siste = str(e)
    raise Avvis(siste)


# ---------------------------------------------------------------- tall og tekst
def _b(x, v, d=3):
    """Beløp med valuta: «$290.395», «−$2.812», «NOK 290.395», «NOK −2.812»."""
    return penger(x, d, "$") if v == "$" else v + NBSP + tall(x, d)


def _x(x, d=3):
    """Korteste form: 100, 87.5, 13.039."""
    for k in range(d + 1):
        if abs(x - rund(x, k)) < 1e-9:
            return tall(x, k)
    return tall(x, d)


def _p(x, d=3):
    """Et ledd i et regnestykke: negative tall i parentes."""
    return f"({tall(x, d)})" if rund(x, d) < 0 else tall(x, d)


def _pp(dy):
    """0.5 → «0.5 percentage points», 1 → «1 percentage point»."""
    a = abs(dy)
    return _x(a, 2) + (" percentage point" if abs(a - 1) < 1e-9 else " percentage points")


def _og(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _ar(n):
    return f"{n} year" + ("" if n == 1 else "s")


def _tab(hode, rader):
    ut = f'<table class="data"><tr><th>{hode[0]}</th>'
    ut += "".join(f'<th style="text-align:right">{h}</th>' for h in hode[1:]) + "</tr>"
    for rad in rader:
        ut += f"<tr><td>{rad[0]}</td>" + "".join(f'<td class="n">{c}</td>' for c in rad[1:]) + "</tr>"
    return ut + "</table>"


def _pot(n):
    return "" if n == 1 else f"<sup>{n}</sup>"


# ---------------------------------------------------------------- kontroll
def _summer(deler, total, d=3):
    """De avrundede leddene skal summere til den avrundede totalen."""
    if abs(sum(rund(x, d) for x in deler) - rund(total, d)) > 0.4 * 10 ** -d:
        raise Avvis("avrundede ledd summerer ikke")


def _stem(regnet, svar, d=3):
    """Et regnestykke med de viste tallene skal gi det viste svaret."""
    if abs(rund(regnet, d) - rund(svar, d)) > 0.4 * 10 ** -d:
        raise Avvis("de viste tallene gir ikke svaret")


def _lik(a, b, tol=1e-7):
    """Kontroll med en annen metode. Et avvik her er en programfeil, ikke et dårlig trekk."""
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise ValueError(f"kontrollen stemmer ikke: {a} mot {b}")


def _tol(t):
    if t.rel is None and t.abs is None:
        return STD_REL * abs(t.verdi)
    return max((t.rel or 0) * abs(t.verdi), t.abs or 0)


def _rydd(svar, feller):
    """Fjern None og to feller med samme tall. En felle for nær svaret avviser varianten."""
    ut = []
    for f in feller:
        if f is None:
            continue
        t = _tol(svar[f.i])
        if abs(f.verdi - svar[f.i].verdi) <= 1.6 * t:
            raise Avvis("felle for nær svaret: " + str(f.tekst)[:40])
        if any(g.i == f.i and abs(g.verdi - f.verdi) <= 2 * t for g in ut):
            continue
        ut.append(f)
    return ut


def _ytm(cf, pris):
    """Den ene renten som gir prisen, ved halvering. cf: {år: beløp}."""
    a, b = -0.5, 1.0
    for _ in range(200):
        m = (a + b) / 2
        if sum(c / (1 + m) ** t for t, c in cf.items()) > pris:
            a = m
        else:
            b = m
    return (a + b) / 2


# ================================================================ ov-durasjon1
# gis, løpetider i tabellen, antall per løpetid, paret (lang, kort), renteendring i prosentpoeng,
# om oppgaven sier hvilken som kjøpes, vinkelen i (f), valuta, kupongobligasjonens pålydende, kurveform
_DUR = [
    ("renter", 4, {1: 1, 2: 1, 3: 1, 4: 1}, (2, 4), 0.5, True, "legg", "$", 100, "opp"),
    ("priser", 3, {1: 1, 2: 1, 3: 1}, (1, 2), 0.4, True, "null", "NOK", 100, "opp"),
    ("renter", 5, {1: 1, 3: 1, 5: 1}, (2, 5), 0.3, False, "skjev", "NOK", 1000, "opp"),
    ("priser", 4, {1: 3, 2: 1, 3: 1}, (2, 4), -0.5, False, "legg", "$", 100, "opp"),
    ("renter", 3, {1: 1, 2: 2, 3: 3}, (1, 3), 0.6, True, "immun", "$", 1000, "opp"),
    ("priser", 5, {1: 1, 2: 1, 3: 1, 4: 1, 5: 1}, (3, 5), 0.4, True, "kupong", "NOK", 100, "opp"),
    ("renter", 4, {2: 2, 3: 1, 4: 1}, (2, 4), -0.4, True, "null", "NOK", 100, "opp"),
    ("priser", 4, {1: 2, 2: 1, 4: 2}, (1, 2), 0.5, False, "skjev", "$", 1000, "opp"),
    ("renter", 5, {1: 1, 2: 1, 5: 2}, (2, 5), -0.3, True, "legg", "$", 100, "ned"),
    ("priser", 3, {1: 2, 2: 3, 3: 1}, (1, 3), 0.5, False, "kupong", "$", 1000, "opp"),
    ("renter", 4, {1: 4, 2: 2, 3: 1}, (1, 3), 0.6, True, "legg", "NOK", 1000, "opp"),
    ("priser", 5, {2: 1, 3: 1, 4: 2}, (1, 3), -0.5, False, "immun", "NOK", 100, "opp"),
]


def _nullkurve(r, N, form):
    """Nullkupongrenter i hele tideler av en prosent, som på eksamen."""
    if form == "ned":
        k = r.randrange(42, 53)
        steg = [r.choice([4, 5, 6]), r.choice([3, 4]), r.choice([2, 3]), r.choice([1, 2])]
        fortegn = -1
    else:
        k = r.randrange(10, 33)
        steg = [r.choice([4, 5, 6, 7, 8]), r.choice([3, 4, 5, 6]), r.choice([2, 3, 4]), r.choice([1, 2, 3])]
        fortegn = 1
    y = {1: k / 1000}
    for t in range(2, N + 1):
        k += fortegn * steg[t - 2]
        y[t] = k / 1000
    return y


def _konveksfigur():
    """Den rette linjen (durasjonsregelen) mot kurven (den sanne verdien)."""
    def f(x):
        return 40 + 6300 / (x + 22)                       # høyde over bunnen, i piksler
    x0 = 95
    f0, stig = f(x0), -6300 / (x0 + 22) ** 2
    px = lambda x: 40 + x
    py = lambda h: 176 - (h - 40) * 1.15
    kurve = " ".join(f"{px(x):.1f},{py(f(x)):.1f}" for x in range(28, 271, 6))
    lin = lambda x: f0 + stig * (x - x0)
    x1, x2 = 30, 172
    tekst = 'fill="#1d1d1f"'
    return (
        '<figure><svg viewBox="0 0 330 214" width="330" xmlns="http://www.w3.org/2000/svg" role="img" '
        'aria-label="The value of the portfolio falls along a curve when yields rise. The duration rule is the straight line '
        'that touches the curve at today\'s yields and lies below it everywhere else" font-size="13">'
        '<line x1="40" y1="22" x2="40" y2="186" stroke="#8a8a92" stroke-width="1"/>'
        '<line x1="40" y1="186" x2="316" y2="186" stroke="#8a8a92" stroke-width="1"/>'
        f'<line x1="{px(x0):.1f}" y1="{py(f0):.1f}" x2="{px(x0):.1f}" y2="186" stroke="#e6e6ea" stroke-width="1.5"/>'
        f'<polyline points="{kurve}" fill="none" stroke="#257de0" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>'
        f'<line x1="{px(x1):.1f}" y1="{py(lin(x1)):.1f}" x2="{px(x2):.1f}" y2="{py(lin(x2)):.1f}" stroke="#f47230" stroke-width="2" stroke-linecap="round"/>'
        f'<circle cx="{px(x0):.1f}" cy="{py(f0):.1f}" r="4.5" fill="#257de0" stroke="#fff" stroke-width="2"/>'
        f'<text x="8" y="14" fill="#6e6e76">Value</text>'
        f'<text x="316" y="206" text-anchor="end" fill="#6e6e76">Yields</text>'
        f'<text x="{px(x0):.1f}" y="204" text-anchor="middle" fill="#6e6e76">Today</text>'
        f'<text x="206" y="122" {tekst}>True value</text>'
        f'<text x="128" y="176" {tekst}>Duration rule</text>'
        '</svg><figcaption>The curve lies above the line on both sides of today. The gap is the convexity.</figcaption></figure>')


@oppgave("ov-durasjon1", tema="durasjon", tittel="A zero-coupon portfolio: value, duration and immunisation",
         antall=12, sjanger="immunisering", kilde="Spring 2026 Q3, Spring 2024 Q3")
def _(r):
    plan = _plan("ov-durasjon1", _DUR)
    return _levert("ov-durasjon1", _trekk(r, lambda q: _durasjon(q, *plan)))


def _durasjon(r, gis, N, antall, par, dy, sagt, vinkel, v, FV, form):
    y = _nullkurve(r, N, form)
    a, b = par
    P = {t: 100 / (1 + y[t]) ** t for t in range(1, N + 1)}
    eier = sorted(antall)
    L = eier[-1]                                          # den lengste du eier
    # Prisene som vises, har tre desimaler. Med priser i casen er de tallene du regner med.
    Pv = {t: rund(P[t], 3) for t in P}
    if gis == "priser":
        for t in P:
            if abs((100 / Pv[t]) ** (1 / t) - 1 - y[t]) > 0.00001:
                raise Avvis("prisen gir ikke renten igjen")

    # ---------- (a) verdi og durasjon
    pv = {t: antall[t] * P[t] for t in eier}
    pvv = {t: antall[t] * Pv[t] for t in eier}            # slik de vises
    V, S = sum(pv.values()), sum(t * pv[t] for t in eier)
    D = S / V
    _stem(sum(pvv.values()), V)
    _stem(sum(t * pvv[t] for t in eier), S)
    _stem(rund(S, 3) / rund(V, 3), D, 4)
    # Kontroll: durasjonen er minus den relative verdiendringen når alle 1 + y vokser med samme faktor.
    h = 1e-5
    _lik(D, (sum(p * (1 - h) ** -t for t, p in pv.items()) - sum(p * (1 + h) ** -t for t, p in pv.items())) / (2 * h * V), 1e-6)
    n = sum(antall.values())
    flat = sum(t * antall[t] for t in eier) / n
    ulikt = len(set(antall.values())) > 1

    # ---------- (b) eksakt endring og durasjonsregelen
    e = dy / 100
    ny = {t: antall[t] * 100 / (1 + y[t] + e) ** t for t in eier}
    V2 = sum(ny.values())
    dV = V2 - V
    _summer(ny.values(), V2)
    _stem(rund(V2, 3) - rund(V, 3), dV)
    ytm = _ytm({t: 100 * antall[t] for t in eier}, V)
    est = -V * D / (1 + ytm) * e
    _stem(-rund(V, 3) * rund(D, 4) / (1 + rund(ytm, 5)) * e, est)
    if abs(dV - est) < 0.006 * abs(dV):
        raise Avvis("eksakt og tilnærmet er for like")

    # ---------- (c) immunisering
    X = S / (b - a)
    legg = {a: X * (1 + y[a]) ** a, b: -X * (1 + y[b]) ** b}
    F = {t: 100.0 * antall.get(t, 0) + legg.get(t, 0.0) for t in sorted(set(eier) | {a, b})}
    ipv = {t: F[t] * P[t] / 100 for t in F}
    _lik(sum(ipv.values()), V)
    if abs(sum(t * ipv[t] for t in F)) > 1e-7:
        raise ValueError("porteføljen er ikke immun")
    _stem(rund(S, 3) / (b - a), X)
    _stem(rund(X, 3) * (1 + y[a]) ** a, legg[a])
    _stem(rund(X, 3) * (1 + y[b]) ** b, -legg[b])
    _summer(ipv.values(), V)
    _summer([t * ipv[t] for t in F], 0.0)
    if min(abs(F[a]), abs(F[b])) < 60:
        raise Avvis("pålydende for nær null")
    # Samme svar når studenten regner videre fra durasjonen med tre desimaler.
    X3 = rund(V, 3) * rund(D, 3) / (b - a)
    for t, f in ((a, 1), (b, -1)):
        if abs(100 * antall.get(t, 0) + f * X3 * (1 + y[t]) ** t - F[t]) > 0.0016 * abs(F[t]):
            raise Avvis("avrundet durasjon gir for stort avvik")

    # ---------- (d) ett år senere
    rest = {t - 1: F[t] for t in F if t > 1}
    rpv = {t: rest[t] * P[t] / 100 for t in rest}
    V1, S1 = sum(rpv.values()), sum(t * rpv[t] for t in rpv)
    D1 = S1 / V1
    if abs(V1) < 100 or not 0.3 <= abs(D1) <= 4:
        raise Avvis("urimelig durasjon neste år")
    _summer(rpv.values(), V1)
    _summer([t * rpv[t] for t in rpv], S1)
    _stem(rund(S1, 3) / rund(V1, 3), D1)

    # ---------- (e) kupongobligasjonen
    k = r.choice([4, 5, 6, 7, 8, 9, 10])
    C = FV * k / 100
    k1, k2 = C / (1 + y[1]), (C + FV) / (1 + y[2]) ** 2
    PB = k1 + k2
    DB = (k1 + 2 * k2) / PB
    x = (C + sqrt(C * C + 4 * PB * (C + FV))) / (2 * PB)
    yB = x - 1
    _lik(yB, _ytm({1: C, 2: C + FV}, PB))
    _summer([k1, k2], PB)
    _stem((rund(k1, 3) + 2 * rund(k2, 3)) / rund(PB, 3), DB)
    PBv = rund(PB, 3)
    rot = sqrt(C * C + 4 * PBv * (C + FV))
    _stem((C + rund(rot, 3)) / rund(2 * PBv, 3), x, 5)
    if abs(yB - y[2]) < 0.00018:
        raise Avvis("YTM for nær toårsrenten")

    # ---------- casen
    flerv = lambda t: "" if antall.get(t, 0) else "0"
    kol = "Yield" if gis == "renter" else f"Price ({v})"
    tabell = _tab(["Maturity", kol, "Units you buy"],
                  [[_ar(t), pst(y[t], 1) if gis == "renter" else tall(Pv[t], 3), flerv(t) or str(antall[t])] for t in P])
    if gis == "renter":
        inn = f"<p>Risk-free zero-coupon bonds (ZCBs) trade at the yields in the table. Yields are per year. Each bond has a face value of {_b(100, v, 0)}."
        slutt = "Use these yields in every part, except where a part changes them."
    else:
        inn = f"<p>Risk-free zero-coupon bonds (ZCBs) trade at the prices in the table. Each bond has a face value of {_b(100, v, 0)}."
        slutt = ("When you need the yields, round them to one decimal in percent, so 2.099% becomes 2.1%. Use the rounded "
                 "yields in every part, except where a part changes them.")
    case = (f"{inn} Today you buy the number of units in the last column. That is your portfolio.</p>{tabell}"
            f"<p>There is also a risk-free <b>coupon bond</b>. It matures in 2 years, has a face value of {_b(FV, v, 0)} and pays "
            f"an annual coupon of {k}%. The first coupon comes in one year.</p>"
            f"<p>{slutt} Give answers with three decimals.</p>")

    renter = _og([f"{pst(y[t], 1)} ({_ar(t)})" for t in P])
    fra_a = "From (a): " + (f"the yields are {renter}. The portfolio" if gis == "priser" else "the portfolio")
    port = f"{fra_a} is worth {_b(V, v)} and has a duration of {tall(D, 4)} years."
    bare_renter = f"<p>From (a): the yields are {renter}.</p>"

    # ================= (a)
    if gis == "renter":
        q_a = (f"<p>Find today's price of each ZCB. What are the value and the duration of your portfolio?</p>"
               f"<p>Write the price of the {L}-year ZCB, the value and the duration.</p>")
        s1 = T(f"Price of the {L}-year ZCB", P[L], v, abs=0.012)
        kort1 = f"{L}-year ZCB: {_b(P[L], v)}"
        steg1 = (f"<p><b>Step 1: prices.</b> A ZCB makes one payment, so its price is the face value discounted at the yield for its own "
                 f"maturity. The {L}-year ZCB costs 100/{tall(1 + y[L], 3)}{_pot(L)} = <b>{_b(P[L], v)}</b>.</p>")
        f1 = [Felle(100 / (1 + L * y[L]), "You used simple interest: 1 + t × y instead of (1 + y) to the power t.", 0) if L > 1 else None,
              Felle(100 / (1 + y[L]), f"You discounted one year only. The {L}-year ZCB pays in year {L}.", 0)]
    else:
        q_a = (f"<p>Find the yield of each ZCB and round it to one decimal in percent. What are the value and the duration of your portfolio?</p>"
               f"<p>Write the yield of the {L}-year ZCB, the value and the duration.</p>")
        s1 = T(f"Yield of the {L}-year ZCB", y[L] * 100, "%", abs=0.012)
        kort1 = f"{L}-year yield: {pst(y[L], 1)}"
        steg1 = (f"<p><b>Step 1: yields.</b> A ZCB makes one payment, so P = 100/(1 + y)<sup>t</sup> and y = (100/P)<sup>1/t</sup> − 1. "
                 f"For the {L}-year ZCB: (100/{tall(Pv[L], 3)})<sup>1/{L}</sup> − 1 = {tall(y[L], 3)}, so <b>{pst(y[L], 1)}</b>. "
                 f"The yields are {renter}.</p>")
        f1 = [Felle((100 / Pv[L] - 1) * 100, f"This is the total return over {L} years, not the yield per year.", 0),
              Felle((100 / Pv[L] - 1) / L * 100, f"You divided the total return by {L}. That leaves out interest on interest.", 0)]
    sv_a = [s1, T("Value of the portfolio", V, v, abs=0.03), T("Duration D", D, "years", abs=0.004)]
    pvtab = _tab(["Year", "Units × price", "PV", "Year × PV"],
                 [[str(t), f"{antall[t]}{NBSP}×{NBSP}{tall(Pv[t], 3)}", tall(pvv[t], 3), tall(t * pvv[t], 3)] for t in eier]
                 + [["<b>Sum</b>", "", f"<b>{tall(V, 3)}</b>", f"<b>{tall(S, 3)}</b>"]])
    vektet = (f"Weighted by the number of units, the average maturity is {_x(flat, 3)} years"
              if ulikt else f"The plain average of the maturities is {_x(flat, 3)} years")
    del_a = tall_del(
        "a", poeng=4, q=q_a, svar=sv_a,
        kort=(f"<p><b>{kort1}, V = {_b(V, v)}, D = {tall(D, 3)} years.</b> The duration weights each maturity by its share of the "
              f"value: D = {tall(S, 3)}/{tall(V, 3)}.</p>"),
        losning=(f"<p>The value is the sum of the present values. The duration is your average waiting time for the money, where each "
                 f"payment counts by its present value.</p>{steg1}"
                 f"<p><b>Step 2: present values (PV).</b> Multiply each price by the number of units:</p>{pvtab}"
                 f"<p><b>Step 3: value and duration.</b> V = <b>{_b(V, v)}</b>. D = {tall(S, 3)}/{tall(V, 3)} = {tall(D, 4)}, "
                 f"so <b>{tall(D, 3)} years</b>.</p>"
                 f"<p><b>Check.</b> {vektet}. Long bonds cost less, so they count a little less and the duration must be slightly lower.</p>"
                 f"<p><b>Remember:</b> a ZCB has a duration equal to its maturity. In a portfolio you weight by present value.</p>"),
        feller=_rydd(sv_a, f1 + [
            Felle(100.0 * n, "You added the face values. The value today is the sum of the present values.", 1),
            Felle(sum(P[t] for t in eier), "You counted one unit of each bond. Multiply each price by the number of units.", 1) if ulikt else None,
            Felle(flat, "You weighted the maturities by the number of units, not by present value.", 2),
            Felle(sum(eier) / len(eier), "You took the plain average of the maturities. The bonds do not count equally.", 2) if ulikt else None,
        ]))

    # ================= (b)
    opp = dy > 0
    ord_ = "rise" if opp else "fall"
    eks = y[eier[0]]
    sv_b = [T("Exact change in value", dV, v, rel=0.002, abs=0.006), T("Change with the duration rule", est, v, rel=0.002, abs=0.006)]
    ledd = " + ".join(f"{100 * antall[t]}/{tall(1 + y[t] + e, 3)}{_pot(t)}" for t in eier)
    del_b = blandet_del(
        "b", poeng=5, tall_poeng=3,
        q=(f"<p>All yields {ord_} by {_pp(dy)} today, for example from {pst(eks, 1)} to {pst(eks + e, 1)}. Find the exact change in the "
           f"value of your portfolio and the change the duration rule gives (only the first term of the ΔP formula on the formula sheet). Before the change, the yield to "
           f"maturity (YTM) of the portfolio is {pst(ytm, 3)}. Write a fall in value with a minus sign.</p>"
           f"<p>Why are the two numbers not equal? Is the exact change better or worse for you than the estimate?</p>"),
        gitt=f"<p>{port}</p>",
        svar=sv_b,
        tekst_ledd="Why are the two not equal? Is the exact change better or worse for you?",
        kort=(f"<p><b>Exact: {_b(dV, v)}. Duration: {_b(est, v)}.</b> The new value is {tall(V2, 3)}. The rule is −{tall(V, 3)} × "
              f"{tall(D, 4)}/{tall(1 + rund(ytm, 5), 5)} × {_p(e, 3)}. It follows a straight line, but the true value bends (convexity). "
              f"That is better for you: you {'lose less' if opp else 'gain more'}.</p>"),
        losning=(f"<p>The exact change comes from pricing every bond again. The duration rule replaces the price curve with a straight line.</p>"
                 f"<p><b>Step 1: price again.</b> Every yield is {_pp(dy)} {'higher' if opp else 'lower'}:</p>"
                 f"<p>{ledd} = {' + '.join(tall(ny[t], 3) for t in eier)} = {tall(V2, 3)}</p>"
                 f"<p><b>Step 2: exact change.</b> {tall(V2, 3)} − {tall(V, 3)} = <b>{_b(dV, v)}</b>.</p>"
                 f"<p><b>Step 3: duration rule.</b> ΔP ≈ −P<sub>0</sub> × D/(1 + YTM) × Δy = −{tall(V, 3)} × {tall(D, 4)}/"
                 f"{tall(1 + rund(ytm, 5), 5)} × {_p(e, 3)} = <b>{_b(est, v)}</b>.</p>"
                 f"<p><b>Step 4: compare.</b> The rule misses by {tall(abs(rund(dV, 3) - rund(est, 3)), 3)}. When yields rise, the value falls by less than the "
                 f"line says. When they fall, it rises by more. Convexity always helps the owner.</p>{_konveksfigur()}"
                 f"<p><b>Remember:</b> write Δy as a decimal ({tall(e, 3)}, not {_x(dy, 1)}) and divide D by 1 + YTM.</p>"),
        kriterier=["Says that duration follows a straight line, while the true value follows a curve (convexity) (1 p)",
                   f"Says that the exact change is better for you: you {'lose less' if opp else 'gain more'} than the estimate says (1 p)"],
        feller=_rydd(sv_b, [
            Felle(est, "This is the estimate from duration. The exact change needs every bond priced again.", 0),
            Felle(-dV, f"Wrong sign. The value {'falls' if opp else 'rises'} when yields {ord_}.", 0),
            Felle(V2, "This is the new value. The question asks for the change.", 0),
            Felle(dV, "This is the exact change. The estimate uses only the value, the duration and the YTM.", 1),
            Felle(-V * D * e, "You used D without dividing by 1 + YTM.", 1),
            Felle(-est, f"Wrong sign. The value {'falls' if opp else 'rises'} when yields {ord_}.", 1),
            Felle(est * 100, f"You put the change in as {_x(dy, 1)} instead of {tall(e, 3)}.", 1),
        ]))

    # ================= (c)
    har_a, har_b = antall.get(a, 0), antall.get(b, 0)
    if sagt:
        oppdrag = (f"If it is not, immunise it: buy {'more of ' if har_a else ''}the {a}-year ZCB and sell the {b}-year ZCB short for the same "
                   f"amount, so that the value today does not change.")
    else:
        oppdrag = (f"If it is not, immunise it with the {a}-year ZCB and the {b}-year ZCB only. You must find out which one to buy and which one "
                   f"to sell. The value today must not change.")
    sv_c = [T(f"Total face value, {a}-year ZCB", F[a], v, rel=0.002), T(f"Total face value, {b}-year ZCB", F[b], v, rel=0.002)]

    def _fv(t):
        eid = 100 * antall.get(t, 0)
        kj = legg[t] > 0
        ut = (f"<li><b>{t}-year ZCB:</b> you {'buy' if kj else 'sell'} {tall(X, 3)} × {tall(1 + y[t], 3)}{_pot(t)} = {tall(abs(legg[t]), 3)}. ")
        if eid:
            ut += f"With the {eid} you own, the total is {eid} {'+' if kj else '−'} {tall(abs(legg[t]), 3)} = <b>{tall(F[t], 3)}</b>.</li>"
        else:
            ut += f"You own none from before, so the total is <b>{tall(F[t], 3)}</b>.</li>"
        return ut
    _stem(100 * har_a + rund(legg[a], 3), F[a])
    _stem(100 * har_b + rund(legg[b], 3), F[b])
    sjekktab = _tab(["Year", "Face value", "PV", "Year × PV"],
                    [[str(t), tall(F[t], 3) if t in par else str(int(F[t])), tall(ipv[t], 3), tall(t * ipv[t], 3)] for t in F]
                    + [["<b>Sum</b>", "", f"<b>{tall(V, 3)}</b>", "<b>0</b>"]])
    sumledd = " + ".join(f"{t} × {tall(pvv[t], 3)}" for t in eier)
    del_c = blandet_del(
        "c", poeng=6, tall_poeng=4,
        q=(f"<p>Go back to the original yields. Is your portfolio immune to interest rate risk? Give a reason.</p><p>{oppdrag} What are "
           f"the <b>total</b> face values of the {a}-year ZCB and the {b}-year ZCB in the immunised portfolio? Write a short position with "
           f"a minus sign. Explain in one or two sentences why the two trades remove the risk.</p>"),
        gitt=f"<p>{port}</p>",
        svar=sv_c,
        tekst_ledd="Is the portfolio immune before you trade? Why do the two trades remove the risk?",
        kort=(f"<p><b>Not immune, since D is not zero. Total face values: {tall(F[a], 3)} ({a}-year) and {tall(F[b], 3)} ({b}-year).</b> "
              f"Each trade is worth X = V × D/({b} − {a}) = {tall(X, 3)} today. The pair costs nothing and brings the duration to zero.</p>"),
        losning=(f"<p>The value moves with the yields as long as the duration is not zero. Buy a short maturity and sell a long one for the "
                 f"same amount: the trade is free, but the sale takes away more duration than the purchase adds.</p>"
                 f"<p><b>Step 1: immune?</b> No. The duration is {tall(D, 3)} years and not zero.</p>"
                 f"<p><b>Step 2: what must go.</b> Years × present value (PV) sum to {sumledd} = {tall(S, 3)}. This is V × D. It must become zero.</p>"
                 f"<p><b>Step 3: size of the trades.</b> Buy {a}-year ZCBs for X and sell {b}-year ZCBs for X. That changes the sum by "
                 f"{'' if a == 1 else a}X − {b}X = −{'' if b - a == 1 else b - a}X. So X = {tall(S, 3)}{'' if b - a == 1 else f'/{b - a} = {tall(X, 3)}'}.</p>"
                 f"<p><b>Step 4: face values.</b> Multiply the amount today by (1 + y)<sup>t</sup>:</p><ul>{_fv(a)}{_fv(b)}</ul>"
                 f"<p><b>Check.</b> The value is unchanged and the duration is zero:</p>{sjekktab}"
                 f"<p><b>Remember:</b> the question asks for total face values. Turn the amounts today into face values and include what you own.</p>"),
        kriterier=[f"Not immune: the duration is {tall(D, 3)} years and not zero, so the value changes when yields change (1 p)",
                   f"Explains the pair: the {b}-year ZCB you sell takes away more duration than the {a}-year ZCB adds, so the duration becomes zero (or: gains on one side cancel losses on the other) (1 p)"],
        feller=_rydd(sv_c, [
            Felle(legg[a], f"This is only what you buy. You already own a face value of {100 * har_a}.", 0) if har_a else None,
            Felle(100 * har_a + X, "You used the amount today. A face value is the amount today times (1 + y) to the power t.", 0),
            Felle(100 * har_a - legg[a], f"You sold the {a}-year ZCB. That makes the duration longer, not shorter.", 0),
            Felle(100 * har_a + S * (1 + y[a]) ** a, f"You did not divide by {b} − {a}. The pair moves the sum by {b - a} for each {v} you trade.", 0) if b - a > 1 else None,
            Felle(legg[b], f"This is only what you sell. You already own a face value of {100 * har_b}.", 1) if har_b else None,
            Felle(100 * har_b - X, "You used the amount today. A face value is the amount today times (1 + y) to the power t.", 1),
            Felle(100 * har_b - legg[b], f"You bought the {b}-year ZCB. That makes the duration longer, not shorter.", 1),
            Felle(100 * har_b - S * (1 + y[b]) ** b, f"You did not divide by {b} − {a}. The pair moves the sum by {b - a} for each {v} you trade.", 1) if b - a > 1 else None,
        ]))

    # ================= (d)
    fv_liste = _og([f"{tall(F[t], 3) if t in par else int(F[t])} ({t}-year ZCB)" for t in F])
    git_d = (f"<p>{'From (a): the yields are ' + renter + '. ' if gis == 'priser' else ''}From (c): the total face values in the immunised "
             f"portfolio are {fv_liste}.</p>")
    gammel = {t: F[t] * P[t] / 100 for t in F if t > 1}
    Vg, Dg = sum(gammel.values()), sum(t * p for t, p in gammel.items()) / sum(gammel.values())
    betalt = F.get(1, 0.0)
    if a == 1:
        grunn = (f"The large {a}-year position has been paid out, so nothing balances the {b}-year ZCBs you sold, which now have {_ar(b - 1)} left")
    elif betalt:
        grunn = "The 1-year ZCB has been paid out and every other bond has one year less left, so long and short no longer balance"
    else:
        grunn = "Every bond has one year less left, so long and short no longer balance"
    vei = "rises" if S1 < 0 else "falls"
    resttab = _tab(["Years left", "Yield", "PV", "Years × PV"],
                   [[str(t), pst(y[t], 1), tall(rpv[t], 3), tall(t * rpv[t], 3)] for t in rest]
                   + [["<b>Sum</b>", "", f"<b>{tall(V1, 3)}</b>", f"<b>{tall(S1, 3)}</b>"]])
    tr = max(rest)
    _stem(rund(rest[tr], 3) / (1 + y[tr]) ** tr, rpv[tr])
    sv_d = [T("Value in one year", V1, v, rel=0.002, abs=0.3), T("Duration in one year", D1, "years", rel=0.002, abs=0.006)]
    del_d = blandet_del(
        "d", poeng=4, tall_poeng=2,
        q=("<p>One year has passed. The yield curve looks the same as today. You have not traded since you immunised the portfolio in (c). "
           "What are the value and the duration of the portfolio now? Count only bonds that have not been paid out.</p>"
           "<p>Is the portfolio still immune to interest rate risk? Why, or why not?</p>"),
        gitt=git_d,
        svar=sv_d,
        tekst_ledd="Is the portfolio still immune? Why, or why not?",
        kort=(f"<p><b>Value {_b(V1, v)}, duration {tall(D1, 3)} years. No longer immune.</b> {grunn}. The duration is not zero any more, "
              f"so you must trade again.</p>"),
        losning=(f"<p>You have not traded, but time has. Each bond has one year less to maturity and gets the yield for that shorter maturity.</p>"
                 f"<p><b>Step 1: what is left.</b> "
                 + (f"The 1-year ZCB has been paid out. " if betalt else "No bond has been paid out. ")
                 + f"The {_og([str(t + 1) + '-year' for t in rest])} ZCB{'s have' if len(rest) > 1 else ' has'} {_og([str(t) for t in rest])} year{'s' if max(rest) > 1 else ''} left. "
                 f"Discount each face value at the yield for the years it has left. For the longest bond the present value (PV) is "
                 f"{tall(rest[tr], 3) if tr + 1 in par else int(rest[tr])}/{tall(1 + y[tr], 3)}{_pot(tr)} = {tall(rpv[tr], 3)}.</p>{resttab}"
                 f"<p><b>Step 2: value and duration.</b> The value is <b>{_b(V1, v)}</b>. D = {tall(S1, 3)}/{_p(V1, 3)} = <b>{tall(D1, 3)} years</b>.</p>"
                 f"<p><b>Step 3: immune?</b> No. {grunn}. The sum of years × present value is {tall(S1, 3)} and not zero. "
                 f"The value now {vei} when yields rise{', because a positive duration works the other way on a negative value' if V1 < 0 else ''}.</p>"
                 f"<p><b>Remember:</b> immunisation lasts for a moment. When time passes or yields move, you must adjust the positions.</p>"),
        kriterier=[f"No longer immune, because the duration is {tall(D1, 3)} years and not zero (1 p)",
                   "Gives the reason: " + ("a bond has been paid out or " if betalt else "") + "every maturity is one year shorter, so the long and short positions no longer balance (1 p)"],
        feller=_rydd(sv_d, [
            Felle(Vg, "You kept the old maturities. After one year every bond has one year less left.", 0),
            Felle(V1 + betalt, "You counted the bond that has been paid out.", 0) if betalt else None,
            Felle(V, "This is the value today. After one year the bonds have other maturities and other yields.", 0),
            Felle(Dg, "You kept the old maturities. After one year every bond has one year less left.", 1) if abs(Dg) > 1e-6 else
            Felle(0.0, "The duration was zero when you immunised the portfolio. After one year every bond has one year less left.", 1),
            Felle(-D1, "Wrong sign. Divide the sum of years × present value by the value and keep the signs of both.", 1),
            Felle(S1 / (V1 + betalt), "You counted the bond that has been paid out in the value.", 1) if betalt and abs(V1 + betalt) > 20 else None,
        ]))

    # ================= (e)
    skala = FV / 100
    sv_e = [T("Price P<sub>0</sub>", PB, v, abs=0.012 * skala), T("Duration D", DB, "years", abs=0.004), T("YTM", yB * 100, "%", abs=0.006)]
    y12 = f"<p>From (a): the 1-year yield is {pst(y[1], 1)} and the 2-year yield is {pst(y[2], 1)}.</p>"
    del_e = tall_del(
        "e", poeng=5, selvstendig=gis == "renter", gitt=None if gis == "renter" else y12,
        q=("<p>Use the original yields. Find the price, the duration and the yield to maturity (YTM) of the coupon bond.</p>"
           "<p>The YTM needs a quadratic equation. The solutions of ax² + bx + c = 0 are x = [−b ± √(b² − 4ac)]/(2a).</p>"),
        svar=sv_e,
        kort=(f"<p><b>Price {_b(PB, v)}, duration {tall(DB, 3)} years, YTM {pst(yB, 3)}.</b> The price is {_x(C)}/{tall(1 + y[1], 3)} + "
              f"{tall(C + FV, 0)}/{tall(1 + y[2], 3)}². The YTM is the one rate that gives the same price.</p>"),
        losning=(f"<p>The bond is a 1-year ZCB and a 2-year ZCB in one paper: {_x(C)} in year 1 and {tall(C + FV, 0)} in year 2. Each payment "
                 f"gets the yield for its own year.</p>"
                 f"<p><b>Step 1: price.</b> {_x(C)}/{tall(1 + y[1], 3)} + {tall(C + FV, 0)}/{tall(1 + y[2], 3)}² = {tall(k1, 3)} + {tall(k2, 3)} = "
                 f"<b>{_b(PB, v)}</b>.</p>"
                 f"<p><b>Step 2: duration.</b> ({tall(k1, 3)} × 1 + {tall(k2, 3)} × 2)/{tall(PB, 3)} = <b>{tall(DB, 3)} years</b>.</p>"
                 f"<p><b>Step 3: YTM.</b> Write x = 1 + YTM. Then {_x(C)}/x + {tall(C + FV, 0)}/x² = {tall(PB, 3)}. Multiply by x²:</p>"
                 f"<p>{tall(PB, 3)}x² − {_x(C)}x − {tall(C + FV, 0)} = 0</p>"
                 f"<p>x = [{_x(C)} + √({_x(C)}² + 4 × {tall(PB, 3)} × {tall(C + FV, 0)})]/(2 × {tall(PB, 3)}) = "
                 f"({_x(C)} + {tall(rot, 3)})/{tall(2 * PBv, 3)} = {tall(x, 5)}</p>"
                 f"<p>The YTM is <b>{pst(yB, 3)}</b>. The other solution is negative and makes no sense.</p>"
                 f"<p><b>Check.</b> The YTM lies between {pst(y[1], 1)} and {pst(y[2], 1)}, close to the 2-year yield, because almost all the money comes in year 2.</p>"
                 f"<p><b>Remember:</b> price with one yield per year. The YTM is an average you find afterwards.</p>"),
        feller=_rydd(sv_e, [
            Felle(C / (1 + y[2]) + (C + FV) / (1 + y[2]) ** 2, "You used the 2-year yield for both payments. The first coupon comes in year 1.", 0),
            Felle(C / (1 + y[1]) + FV / (1 + y[2]) ** 2, "You left out the last coupon. Year 2 pays the coupon and the face value.", 0),
            Felle(2.0, "This is the maturity. The coupon in year 1 makes the average waiting time shorter.", 1),
            Felle(1.5, "This is the plain average of years 1 and 2. Weight the years by present value.", 1),
            Felle(y[2] * 100, "This is the 2-year ZCB yield. The YTM is one rate for both payments.", 2),
            Felle((y[1] + y[2]) / 2 * 100, "This is the plain average of the two yields. Almost all the money comes in year 2.", 2),
            Felle(float(k), "This is the coupon rate. The bond does not trade at face value.", 2),
        ]))

    # ================= (f)
    del_f = _vinkel(r, vinkel, dict(D=D, DB=DB, V=V, PB=PB, S=S, F=F, k=k, v=v, a=a, b=b, eier=eier, par=par, opp=opp, dy=dy, port=port, plan=(a, b)))
    return ovelse(case, [del_a, del_b, del_c, del_d, del_e, del_f])


def _vinkel(r, vinkel, z):
    """Del (f): intuisjonen bak durasjon, fra fem vinkler. Alltid 3 poeng og ingen regning."""
    if vinkel == "legg":
        D, DB, V, PB = z["D"], z["DB"], z["V"], z["PB"]
        if abs(D - DB) < 0.15:
            raise Avvis("durasjonene er for like")
        ned = DB < D
        nyD = (V * D + PB * DB) / (V + PB)
        h, m = ("lower", "below") if ned else ("higher", "above")
        return tekst_del(
            "f", poeng=3,
            q=("<p>You add one unit of the coupon bond to the portfolio from (a). Is the duration of the new portfolio higher or lower than "
               "before? Answer without calculating it. Explain intuitively why the coupon bond has a duration below 2 years.</p>"),
            setninger="Answer in at most four sentences.",
            gitt=f"<p>From (a): the portfolio has a duration of {tall(D, 3)} years. From (e): the coupon bond has a duration of {tall(DB, 3)} years.</p>",
            kort=(f"<p>{h.capitalize()}. The duration of a portfolio is the average of its parts, weighted by value. The coupon bond "
                  f"({tall(DB, 3)} years) lies {m} the portfolio ({tall(D, 3)} years), so it pulls the average {'down' if ned else 'up'}. Its "
                  f"duration is below 2 years because the coupon gives you part of the money already in year 1.</p>"),
            losning=(f"<p><b>Direction.</b> A portfolio's duration is a weighted average of the durations in it. A new bond pulls the average toward "
                     f"its own duration. {tall(DB, 3)} is {m} {tall(D, 3)}, so the new duration is {h}.</p>"
                     f"<p><b>Why below 2 years?</b> Duration is your average waiting time, weighted by present value. A 2-year ZCB pays everything in "
                     f"year 2, so you wait exactly 2 years. The coupon bond pays a little in year 1. That part has a shorter wait, so the average falls below 2.</p>"
                     f"<p><b>Check with numbers.</b> ({tall(V, 3)} × {tall(D, 3)} + {tall(PB, 3)} × {tall(DB, 3)})/{tall(V + PB, 3)} = {tall(nyD, 2)} years.</p>"
                     f"<p><b>Typical mistake:</b> comparing the maturity of the bond with the portfolio. It is the duration that counts.</p>"
                     f"<p><b>Remember:</b> coupons bring money forward. That shortens the duration.</p>"),
            kriterier=[f"Says that the duration becomes {h} (1 p)",
                       f"Explains why: the coupon bond has a duration {m} that of the portfolio, so it pulls the average {'down' if ned else 'up'} (1 p)",
                       "Explains the coupon effect: part of the money comes already in year 1, so the average waiting time is less than 2 years (1 p)"])
    if vinkel == "null":
        opp = z["opp"]
        o, tap = ("rise", "loses") if opp else ("fall", "gains")
        return tekst_del(
            "f", poeng=3, selvstendig=True,
            q=(f"<p>The coupon bond and the 2-year ZCB mature on the same day. All yields {o} by 1 percentage point. Which of the two {tap} "
               f"more in percent? Explain intuitively, without calculations.</p>"),
            setninger="Answer in at most four sentences.",
            kort=(f"<p>The 2-year ZCB {tap} more. All its money comes in year 2, so its duration is 2 years. The coupon bond pays part of its money in year 1, "
                  f"so its duration is shorter. The longer you wait for the money, the more years the change in the yield counts.</p>"),
            losning=(f"<p><b>Think of waiting time.</b> A change in the yield is compounded over every year you wait. Money that comes in year 1 is hit "
                     f"once. Money that comes in year 2 is hit twice.</p>"
                     f"<p><b>Compare the two.</b> The ZCB has all its money in year 2: the duration is 2 years. The coupon bond has a share in year 1: the "
                     f"duration is below 2 years. The percentage change is about D/(1 + YTM) times the change in the yield, so the ZCB {tap} more.</p>"
                     f"<p><b>Typical mistake:</b> saying that they react equally because the maturity is the same. Maturity is only the date of the last payment.</p>"
                     f"<p><b>Remember:</b> same maturity, higher coupon, shorter duration and less interest rate risk.</p>"),
            kriterier=["Names the 2-year ZCB (1 p)",
                       "Says that the ZCB has the longer duration, because the coupon bond pays part of its money already in year 1 (1 p)",
                       "Links duration to risk: the longer you wait for the money, the more the price reacts to a change in the yield (1 p)"])
    if vinkel == "kupong":
        k = z["k"]
        mer = r.random() < 0.5 if 6 <= k <= 7 else k < 6
        k2 = k + 3 if mer else k - 3
        if k2 < 2:
            raise Avvis("for lav kupong")
        h, m, a1, a2 = ("lower", "less", "larger", "less") if mer else ("higher", "more", "smaller", "longer")
        return tekst_del(
            "f", poeng=3, selvstendig=True,
            q=(f"<p>The issuer of the coupon bond considers a coupon rate of {k2}% instead of {k}%. The maturity stays at 2 years. Would the duration "
               f"of the bond be higher or lower? Would its price react more or less in percent when yields change? Explain intuitively, "
               f"without calculations.</p>"),
            setninger="Answer in at most four sentences.",
            kort=(f"<p>The duration would be {h}. A {'higher' if mer else 'lower'} coupon puts a {a1} share of the value in year 1, so on average you wait "
                  f"{a2} for your money. The price would react {m} in percent, because a {'shorter' if mer else 'longer'} wait gives a change in the yield "
                  f"{'fewer' if mer else 'more'} years to work.</p>"),
            losning=(f"<p><b>Duration.</b> It is the average waiting time, weighted by present value. With a coupon of {k2}% the payment in year 1 is a {a1} "
                     f"share of the whole value. The weight on year 1 goes {'up' if mer else 'down'} and the average waiting time gets {'shorter' if mer else 'longer'}.</p>"
                     f"<p><b>Price risk.</b> The percentage change is about −D/(1 + YTM) × Δy. {'Lower' if mer else 'Higher'} D gives a {'smaller' if mer else 'larger'} "
                     f"change. In the limit without a coupon the bond is a 2-year ZCB with a duration of 2 years, the highest a 2-year bond can have.</p>"
                     f"<p><b>Typical mistake:</b> thinking that a higher coupon means more risk because more money is at stake. The question is about the change in percent.</p>"
                     f"<p><b>Remember:</b> higher coupon, shorter duration, less interest rate risk.</p>"),
            kriterier=[f"Says that the duration becomes {h} (1 p)",
                       f"Explains why: a {a1} share of the value comes already in year 1, so the average waiting time gets {'shorter' if mer else 'longer'} (1 p)",
                       f"Says that the price reacts {m} in percent, because the duration measures how strongly the price reacts to yields (1 p)"])
    if vinkel == "immun":
        opp = z["opp"]
        o, h = ("rise", "falls") if opp else ("fall", "rises")
        return tekst_del(
            "f", poeng=3,
            q=(f"<p>You add one unit of the coupon bond to the immunised portfolio from (c). Is the new portfolio immune to interest rate risk? What "
               f"happens to its value if all yields {o} by {_pp(z['dy'])}? Explain intuitively, without calculations.</p>"),
            setninger="Answer in at most four sentences.",
            gitt="<p>From (c): the immunised portfolio has a duration of zero.</p>",
            kort=(f"<p>No, it is not immune. The old part hardly reacts to the change, because its duration is zero. The coupon bond has a positive duration of its "
                  f"own and nothing balances it. So the value {h} when yields {o}, by about as much as the coupon bond {'loses' if opp else 'gains'} by itself.</p>"),
            losning=(f"<p><b>Split the portfolio in two.</b> The immunised part has a duration of zero, so a small change in all yields leaves its value almost "
                     f"unchanged. The coupon bond is new. Its duration is almost 2 years.</p>"
                     f"<p><b>Add them.</b> Zero reaction plus the reaction of the coupon bond is the reaction of the coupon bond. The value {h} when yields {o}.</p>"
                     f"<p><b>How to fix it.</b> Add another pair that costs nothing: buy a short ZCB and sell a longer one until the sum of years × present value is zero again.</p>"
                     f"<p><b>Typical mistake:</b> thinking that a portfolio stays immune when you add a safe bond. Risk-free means no default. It does not mean no interest rate risk.</p>"
                     f"<p><b>Remember:</b> every bond you add brings its own duration.</p>"),
            kriterier=["Says that the new portfolio is not immune (1 p)",
                       "Explains why: the immunised part has zero duration, but the coupon bond adds a positive duration that nothing balances (1 p)",
                       f"Says that the value {h} when yields {o} (1 p)"])
    # skjev: bare én rente flytter seg
    F, par, b = z["F"], z["par"], z["b"]
    t = b if len(z["eier"]) == 3 and z["b"] == 5 else max(F)
    kort_pos = F[t] < 0
    h = "rises" if kort_pos else "falls"
    liste = _og([f"{tall(F[s], 3) if s in par else int(F[s])} ({s}-year ZCB)" for s in F])
    grunn = (f"You have sold {t}-year ZCBs short. They become cheaper, so you owe less" if kort_pos
             else f"You own {t}-year ZCBs. They become cheaper, so you lose on them")
    kortgrunn = (f"Only the {t}-year ZCB gets a new price: it becomes cheaper and you have sold it short, so you owe less" if kort_pos
                 else f"Only the {t}-year ZCB gets a new price: it becomes cheaper and you own it, so you lose")
    return tekst_del(
        "f", poeng=3,
        q=(f"<p>Take the immunised portfolio from (c) at the original yields. This time only the {t}-year yield rises. All other yields stay the "
           f"same. Does the value of the portfolio rise, fall or stay the same? What does a duration of zero protect you against? Explain "
           f"intuitively, without calculations.</p>"),
        setninger="Answer in at most four sentences.",
        gitt=f"<p>From (c): the total face values in the immunised portfolio are {liste}.</p>",
        kort=(f"<p>The value {h}. {kortgrunn}. Zero duration protects you when all yields change by the same small "
              f"amount, because then gains and losses cancel. When one yield moves alone, there is nothing to cancel it.</p>"),
        losning=(f"<p><b>Which bond changes price?</b> Each ZCB is priced with the yield for its own maturity. Only the {t}-year ZCB gets a new price. It falls.</p>"
                 f"<p><b>Are you long or short?</b> The total face value is {tall(F[t], 3) if t in par else int(F[t])}, so you are {'short' if kort_pos else 'long'}. {grunn}. "
                 f"The value of the portfolio {h}.</p>"
                 f"<p><b>Why did immunisation not help?</b> It makes the sum of years × present value zero. That works when every yield changes by the same "
                 f"small amount, because the gain on the short positions then cancels the loss on the long ones.</p>"
                 f"<p><b>Typical mistake:</b> answering that nothing happens because the duration is zero.</p>"
                 f"<p><b>Remember:</b> duration protects against a parallel shift, not against a curve that changes shape.</p>"),
        kriterier=[f"Says that the value {h} (1 p)",
                   f"Explains why: only the {t}-year ZCB gets a new price. It becomes cheaper while you are {'short' if kort_pos else 'long'} in it (1 p)",
                   "Says that zero duration protects only when all yields change by the same small amount (1 p)"])


# ================================================================ ov-kurve1
# gis, løpetidene i (a), kupongobligasjonen (løpetid, form, prisen mot kopien), terminrenten (fra, til, hva),
# planen i (d), prøverenten i (e), rentene i (f), valuta
_KUR = [
    ("priser", (1, 3, 5), (3, "flat", "dyr"), (2, 5, "plasser"), ("lån", 2, (3, 4, 5), (1, 1, 1)), "over", "opp", "NOK"),
    ("renter", (2, 3, 5), (3, "flat", "billig"), (1, 4, "lån"), ("spar", 5, (1, 2, 3), (1, 1, 1)), "under", "opp", "$"),
    ("priser", (2, 3, 4), (4, "flat", "billig"), (1, 3, "plasser"), ("lån", 1, (2, 3, 4), (1, 2, 3)), "under", "ned", "$"),
    ("renter", (1, 3, 4), (3, "trapp", "dyr"), (2, 4, "lån"), ("lån", 1, (3, 4, 5), (1, 1, 1)), "over", "opp", "NOK"),
    ("priser", (1, 2, 4), (3, "flat", "lik"), (3, 5, "plasser"), ("spar", 4, (1, 2), (1, 1)), "over", "ned", "NOK"),
    ("renter", (1, 4, 5), (4, "flat", "dyr"), (1, 5, "plasser"), ("lån", 2, (3, 4, 5), (1, 2, 3)), "over", "ned", "$"),
    ("priser", (2, 4, 5), (5, "flat", "billig"), (1, 3, "lån"), ("lån", 1, (2, 3, 4, 5), (1, 1, 1, 1)), "under", "opp", "NOK"),
    ("renter", (1, 2, 3), (3, "flat", "billig"), (2, 5, "plasser"), ("spar", 4, (1, 2, 3), (1, 1, 1)), "over", "opp", "NOK"),
    ("priser", (1, 3, 4), (3, "trapp", "dyr"), (3, 5, "lån"), ("lån", 2, (4, 5), (1, 1)), "under", "ned", "$"),
    ("renter", (2, 4, 5), (4, "flat", "billig"), (1, 3, "plasser"), ("lån", 1, (2, 3, 4), (1, 1, 1)), "under", "opp", "$"),
    ("priser", (2, 3, 5), (3, "flat", "dyr"), (1, 4, "lån"), ("spar", 5, (1, 2, 3), (3, 2, 1)), "over", "ned", "$"),
    ("renter", (3, 4, 5), (3, "flat", "lik"), (1, 4, "plasser"), ("lån", 2, (3, 4, 5), (3, 2, 1)), "over", "ned", "NOK"),
]
_EKS_PRISER = {(98, 95, 91, 87.5, 82.5)}


@oppgave("ov-kurve1", tema="kurve", tittel="Zero-coupon bonds: arbitrage, a forward rate and a future loan",
         antall=12, sjanger="kurve", kilde="Spring 2023 Q4, Fall 2025 Q1, Fall 2026 Q2")
def _(r):
    plan = _plan("ov-kurve1", _KUR)
    return _levert("ov-kurve1", _trekk(r, lambda q: _kurveoppgave(q, *plan)))


def _prisrad(r):
    """Fem priser i hele eller halve kroner, med terminrenter mellom 1 og 8 prosent."""
    y = r.randrange(15, 36) / 1000
    P, ut = 100.0, []
    for t in range(1, 6):
        f = y + (t - 1) * r.choice([3, 5, 7, 9]) / 1000
        P = P / (1 + f)
        ut.append(rund(P * 2, 0) / 2)
    full = [100.0] + ut
    fr = [full[i] / full[i + 1] - 1 for i in range(5)]
    if not all(0.01 <= f <= 0.08 for f in fr) or tuple(ut) in _EKS_PRISER:
        raise Avvis("urimelige terminrenter")
    y_ = [(100 / p) ** (1 / (i + 1)) - 1 for i, p in enumerate(ut)]
    if any(y_[i + 1] - y_[i] < 0.0005 for i in range(4)):
        raise Avvis("kurven skal stige")
    return {t: ut[t - 1] for t in range(1, 6)}


def _kurveoppgave(r, gis, trio, bond, term, plan, prove, skift, v):
    pris = gis == "priser"
    if pris:
        P = _prisrad(r)
        y = {t: (100 / P[t]) ** (1 / t) - 1 for t in P}
        dp = 2 if any(abs(p - round(p)) > 1e-9 for p in P.values()) else 0
        Pt = {t: tall(P[t], dp) for t in P}
        Pv = dict(P)
        hel = dict(P)
    else:
        y = _nullkurve(r, 5, "opp")
        hel = {t: 100 / (1 + y[t]) ** t for t in y}
        P = {t: rund(hel[t], 3) for t in y}               # casen sier at prisene rundes til tre desimaler
        Pv = dict(P)
        Pt = {t: tall(P[t], 3) for t in P}
    prisliste = _og([f"{Pt[t]} ({_ar(t)})" for t in P])
    git_p = None if pris else f"<p>From (a): the ZCB prices are {prisliste}.</p>"

    # ---------- (b) kupongobligasjonen mot kopien
    nb, form, side = bond
    FV = 1000 if r.random() < 0.7 or form == "trapp" else 100
    if form == "flat":
        k = r.choice([3, 4, 5, 6, 7, 8, 9, 10])
        ks = [k] * nb
        kuptekst = f"pays an annual coupon of {k}%"
    else:
        k = r.choice([2, 3, 4, 5])
        ks = [k + i for i in range(nb)]
        kuptekst = "pays a coupon of " + _og([f"{x}% in year {i + 1}" for i, x in enumerate(ks)])
    CF = {t: FV * ks[t - 1] / 100 + (FV if t == nb else 0) for t in range(1, nb + 1)}
    kopi = sum(CF[t] * P[t] / 100 for t in CF)
    ledd_b = {t: CF[t] * Pv[t] / 100 for t in CF}
    _stem(sum(rund(x, 3) for x in ledd_b.values()), kopi)
    if side == "lik":
        Q = rund(kopi, 3)
        if abs(Q - kopi) > 1e-9 and pris:
            raise Avvis("kopien har flere enn tre desimaler")
    else:
        andel = r.uniform(0.008, 0.035)
        Q = rund(kopi * (1 + andel if side == "dyr" else 1 - andel), 0)
        if FV == 1000 and r.random() < 0.6:
            Q = 5 * rund(Q / 5, 0)
        if not 0.006 <= abs(Q - kopi) / kopi <= 0.04 or (Q > kopi) != (side == "dyr"):
            raise Avvis("gevinsten er for liten eller for stor")
    gev = abs(Q - kopi) if side != "lik" else 0.0
    if gev:
        _stem(abs(Q - rund(kopi, 3)), gev)

    # ---------- (c) terminrenten
    m, n, hva = term
    A = r.choice([1000, 2000, 5000, 10000, 20000])
    fak = P[m] / P[n]
    f = fak ** (1 / (n - m)) - 1
    ut = A * fak
    _lik((1 + y[n]) ** n, (1 + y[m]) ** m * (1 + f) ** (n - m), 1e-7 if pris else 3e-5)
    da = 3 if ut < 10000 else 2
    _stem((Pv[m] / Pv[n]) ** (1 / (n - m)) * 100, (1 + f) * 100)
    _stem(A * Pv[m] / Pv[n], ut, da)

    # ---------- (d) lånet eller spareplanen
    typ, ett, aar, w = plan
    lan = typ == "lån"
    L = r.choice([1000, 2000, 5000, 10000, 20000, 50000])
    if L == A:
        raise Avvis("samme beløp i (c) og (d)")
    vektsum = sum(k_ * P[t] for k_, t in zip(w, aar))
    X = L * P[ett] / vektsum
    dx = 3 if X < 10000 else 2
    vs = sum(k_ * Pv[t] for k_, t in zip(w, aar))
    _stem(L * Pv[ett] / 100, L * P[ett] / 100, 3 if L <= 20000 else 2)
    _stem(rund(L * P[ett] / 100, 3) / rund(vs / 100, 5), X, dx)
    # Kontroll: ingen penger i dag, og kontantstrømmen gir nullverdi på kurven.
    _lik(L * P[ett] / 100, sum(k_ * X * P[t] / 100 for k_, t in zip(w, aar)))

    # ---------- (e) den implisitte renten
    def verdi(i):
        """Lån: betalingene regnet til året du får pengene. Sparing: innskuddene regnet til året du tar ut."""
        return sum(k_ * X * (1 + i) ** (ett - t) for k_, t in zip(w, aar))
    lo, hi = -0.5, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if (verdi(mid) > L) == lan:
            lo = mid
        else:
            hi = mid
    imp = (lo + hi) / 2
    _lik(verdi(imp), L, 1e-6)
    # Uavhengig: internrenten til hele kontantstrømmen.
    strom = [0.0] * 6
    strom[ett] += L if lan else -L
    for k_, t in zip(w, aar):
        strom[t] += -k_ * X if lan else k_ * X
    forste = min(t for t in range(6) if abs(strom[t]) > 0)
    _lik(internrente(strom[forste:], lav=-0.4, hoy=1.0), imp, 1e-6)
    steg = 0.005
    i0 = rund(imp / steg, 0) * steg
    kand = [i0 + j * steg for j in range(-3, 4)]
    if prove == "over":
        kand = [i for i in kand if 0.0035 <= i - imp <= 0.011]
    else:
        kand = [i for i in kand if 0.0035 <= imp - i <= 0.011 and i > 0.004]
    if not kand:
        raise Avvis("ingen passende prøverente")
    i = kand[0] if prove == "over" else kand[-1]
    i = rund(i, 4)
    ve = verdi(i)
    if abs(ve - L) < 0.005 * L:
        raise Avvis("prøverenten gir nesten samme verdi")
    ledd_e = [k_ * X * (1 + i) ** (ett - t) for k_, t in zip(w, aar)]
    ledd_ev = [k_ * rund(X, dx) * (1 + i) ** (ett - t) for k_, t in zip(w, aar)]
    _summer(ledd_ev, ve, dx)
    for e1, e2 in zip(ledd_e, ledd_ev):
        _stem(e2, e1, dx)

    # ---------- casen
    tabell = _tab(["Maturity", f"Price ({v})" if pris else "Yield"], [[_ar(t), Pt[t] if pris else pst(y[t], 1)] for t in P])
    case = (f"<p>Risk-free zero-coupon bonds (ZCBs) with a face value of {_b(100, v, 0)} trade at the {'prices' if pris else 'yields'} in the "
            f"table.</p>{tabell}"
            f"<p>There is also a risk-free <b>coupon bond</b>. It matures in {nb} years, has a face value of {_b(FV, v, 0)} and {kuptekst}. The "
            f"first coupon comes in one year. The bond trades at {_b(Q, v, 2 if abs(Q - round(Q, 2)) < 1e-9 else 3)} today.</p>"
            f"<p>You can buy and sell any amount of every bond, also short, without costs. All rates are per year with annual compounding. Give "
            f"answers with three decimals.{'' if pris else ' Round the ZCB prices to three decimals and use the rounded prices in the later parts.'}</p>")

    # ================= (a)
    tre = _og([f"{t}-year" for t in trio])
    if pris:
        q_a = f"<p>Find the yield of each ZCB. Write the yields of the {tre} ZCBs in percent with three decimals.</p>"
        sv_a = [T(f"{t}-year yield", y[t] * 100, "%", abs=0.006) for t in trio]
        kort_a = (f"<p><b>{_og([f'{pst(y[t], 3)} ({_ar(t)})' for t in trio])}.</b> A ZCB pays once, so y = (100/P)<sup>1/t</sup> − 1. "
                  f"For example (100/{Pt[trio[1]]})<sup>1/{trio[1]}</sup> − 1.</p>")
        linjer = "".join(f"<li><b>{_ar(t)}:</b> (100/{Pt[t]}){'' if t == 1 else f'<sup>1/{t}</sup>'} − 1 = {'<b>' if t in trio else ''}{pst(y[t], 3)}{'</b>' if t in trio else ''}</li>" for t in P)
        los_a = (f"<p>You pay P today and get 100 in year t. The yield is the yearly rate that turns P into 100: P(1 + y)<sup>t</sup> = 100.</p>"
                 f"<p><b>Step 1: solve for y.</b> y = (100/P)<sup>1/t</sup> − 1:</p><ul>{linjer}</ul>"
                 f"<p><b>Check.</b> {Pt[trio[1]]} × {tall(1 + rund(y[trio[1]], 5), 5)}{_pot(trio[1])} = {tall(P[trio[1]] * (1 + rund(y[trio[1]], 5)) ** trio[1], 2)}. "
                 f"The curve slopes upward: the longer you lend, the higher the yield per year.</p>"
                 f"<p><b>Remember:</b> take the t-th root. Do not divide the total return by the number of years.</p>")
        fe_a = []
        for j, t in enumerate(trio):
            if t == 1:
                fe_a.append(Felle(100 - P[1], "You divided the gain by 100. Divide it by the price, which is what you pay.", j))
            else:
                fe_a.append(Felle((100 / P[t] - 1) * 100, f"This is the total return over {t} years, not the yield per year.", j))
                fe_a.append(Felle((100 / P[t] - 1) / t * 100, f"You divided the total return by {t}. That leaves out interest on interest.", j))
    else:
        q_a = f"<p>Find today's price of each ZCB. Write the prices of the {tre} ZCBs.</p>"
        sv_a = [T(f"Price, {t}-year ZCB", hel[t], v, abs=0.012) for t in trio]
        kort_a = (f"<p><b>{_og([f'{_b(P[t], v)} ({_ar(t)})' for t in trio])}.</b> A ZCB pays once, so P = 100/(1 + y)<sup>t</sup>. "
                  f"For example 100/{tall(1 + y[trio[1]], 3)}{_pot(trio[1])}.</p>")
        linjer = "".join(f"<li><b>{_ar(t)}:</b> 100/{tall(1 + y[t], 3)}{_pot(t)} = {'<b>' if t in trio else ''}{Pt[t]}{'</b>' if t in trio else ''}</li>" for t in P)
        los_a = (f"<p>A ZCB makes one payment of 100 in year t. Its price is that payment discounted t years at the yield for its own maturity.</p>"
                 f"<p><b>Step 1: discount.</b> P = 100/(1 + y)<sup>t</sup>:</p><ul>{linjer}</ul>"
                 f"<p><b>Check.</b> The price falls with the maturity, because you wait longer for the same 100.</p>"
                 f"<p><b>Remember:</b> divided by 100, these prices are discount factors: what you pay today for 1 in year t.</p>")
        fe_a = []
        for j, t in enumerate(trio):
            if t > 1:
                fe_a.append(Felle(100 / (1 + y[t]), f"You discounted one year only. The {t}-year ZCB pays in year {t}.", j))
                fe_a.append(Felle(100 / (1 + t * y[t]), "You used simple interest: 1 + t × y instead of (1 + y) to the power t.", j) if t > 2 else None)
            else:
                fe_a.append(Felle(100 - y[1] * 100, "You subtracted the yield from 100. Divide 100 by 1 + y.", j))
    del_a = tall_del("a", poeng=3, q=q_a, svar=sv_a, kort=kort_a, losning=los_a, feller=_rydd(sv_a, fe_a))

    # ================= (b)
    fvtekst = _og([f"{_x(CF[t])} (year {t})" for t in CF])
    cf0 = lambda x: ("+" if x > 0 else "−") + tall(abs(x), 3)
    cfh = lambda x: "0" if abs(x) < 1e-9 else ("+" if x > 0 else "−") + _x(abs(x))
    fs = 1 if side != "dyr" else -1                        # +1: kjøp obligasjonen og selg kopien
    radb = [["Today", cf0(-fs * Q), cf0(fs * rund(kopi, 3)), f"<b>{cf0(gev) if gev else '0'}</b>"]]
    radb += [[f"Year{NBSP}{t}", cfh(fs * CF[t]), cfh(-fs * CF[t]), "<b>0</b>"] for t in CF]
    tab_b = _tab(["", "Coupon bond", "ZCBs", "Sum"], radb)
    regn_b = " + ".join(tall(ledd_b[t], 3) for t in CF)
    ant_b = " + ".join(f"{_x(CF[t] / 100)} × {Pt[t]}" for t in CF)
    tidlig = _og([str(t) for t in range(1, nb)])
    sv_b = [T("Cost of the copy", kopi, v, abs=0.06 * FV / 1000 + 0.002), T("Profit today", gev, v, abs=0.06 * FV / 1000 + 0.002)]
    uten_siste = kopi - FV * ks[-1] / 100 * P[nb] / 100
    if side == "lik":
        dom = f"No arbitrage opportunity: the bond costs exactly what its copy costs, {_b(Q, v, 0 if abs(Q - round(Q)) < 1e-9 else 3)}"
        kort_b = (f"<p><b>Copy {_b(kopi, v)}, profit 0.</b> ZCBs with face values of {fvtekst} pay the same as the bond. The bond trades at the same "
                  f"price, so there is nothing to earn.</p>")
        steg2 = (f"<p><b>Step 2: compare.</b> The bond trades at {tall(Q, 3)}, the same as the copy. There is <b>no arbitrage opportunity</b>. If you buy one and "
                 f"sell the other, you get 0 today and 0 later.</p>")
        krit_b = [f"The copy: ZCBs with face values of {fvtekst}, the same payments as the coupon bond (1 p)",
                  "Says that there is no arbitrage opportunity, because the bond and its copy have the same price (1 p)",
                  "Says that the two have the same payments in every later year, so buying one and selling the other gives nothing (1 p)"]
        husk = "the same payments must have the same price. Here they do."
    else:
        kj, se = ("the coupon bond", "the ZCBs") if fs > 0 else ("the ZCBs", "the coupon bond")
        kort_b = (f"<p><b>Copy {_b(kopi, v)}, profit {_b(gev, v)} today.</b> The copy is ZCBs with face values of {fvtekst}. The bond costs "
                  f"{'less' if fs > 0 else 'more'}, {tall(Q, 0)}. Buy {kj} and sell {se}. All later payments cancel.</p>")
        steg2 = (f"<p><b>Step 2: compare and trade.</b> The same payments cost {tall(Q, 0)} as a coupon bond and {tall(kopi, 3)} as ZCBs. Buy the cheap one and "
                 f"sell the expensive one:</p>{tab_b}<p>The profit is <b>{_b(gev, v)}</b> today for each coupon bond.</p>")
        krit_b = [f"The copy: ZCBs with face values of {fvtekst}, the same payments as the coupon bond (1 p)",
                  f"The trades: buy {kj} and sell {se} (1 p)",
                  "Says that the payments cancel in every later year, so the price difference today is a sure profit (1 p)"]
        husk = "buy the cheap one, sell the expensive one and check that every later year sums to zero."
    del_b = blandet_del(
        "b", poeng=6, tall_poeng=3, gitt=git_p, selvstendig=pris,
        q=("<p>Is there an arbitrage opportunity in the coupon bond? Answer by copying it with ZCBs. What does the copy cost? How much do you earn today "
           "for each coupon bond you trade? Write 0 if there is no opportunity.</p>"
           "<p>Explain exactly what you buy, what you sell and what happens in the later years.</p>"),
        svar=sv_b,
        tekst_ledd="What do you buy, what do you sell and what happens in the later years?",
        kort=kort_b,
        losning=(f"<p>A coupon bond is a package of ZCBs. If the package has another price than its parts, you can earn money without risk.</p>"
                 f"<p><b>Step 1: the copy.</b> The bond pays {fvtekst}. ZCBs with the same face values pay the same. They cost {ant_b} = {regn_b} = "
                 f"<b>{_b(kopi, v)}</b>.</p>{steg2}"
                 f"<p><b>Typical mistake:</b> leaving the last coupon out of the copy. Year {nb} pays the coupon and the face value.</p>"
                 f"<p><b>Remember:</b> {husk}</p>"),
        kriterier=krit_b,
        feller=_rydd(sv_b, [
            Felle(uten_siste, f"You left out the last coupon. Year {nb} pays the coupon and the face value.", 0),
            Felle(FV * P[nb] / 100, "You copied the face value only. The coupons need ZCBs too.", 0),
            Felle(Q, "This is the price of the bond, not the cost of the copy.", 0) if side != "lik" else None,
            Felle(-gev, "Wrong sign. Buy the cheap one and sell the expensive one, then the money comes in today.", 1) if gev else None,
            Felle(abs(Q - uten_siste), f"You left out the last coupon in the copy. Year {nb} pays the coupon and the face value.", 1),
        ]))

    # ================= (c)
    ar_ = f"from year {m} to year {n}"
    if hva == "plasser":
        q_c = (f"<p>You get {_b(A, v, 0)} in year {m} and do not need the money until year {n}. Which yearly interest rate can you lock in today for this "
               f"period (the forward rate)? How much will you have in year {n}?</p>")
        navn_c = f"Money in year {n}"
        handel = f"sell {m}-year ZCBs with a face value of {tall(A, 0)} and buy {n}-year ZCBs for the money. You pay {tall(A, 0)} in year {m} and get {tall(ut, da)} in year {n}"
    else:
        q_c = (f"<p>You need {_b(A, v, 0)} in year {m} and can pay it back with interest in year {n}. Which yearly interest rate can you lock in today for this "
               f"period (the forward rate)? How much do you pay back in year {n}?</p>")
        navn_c = f"Payment in year {n}"
        handel = f"buy {m}-year ZCBs with a face value of {tall(A, 0)} and pay for them by selling {n}-year ZCBs. You get {tall(A, 0)} in year {m} and pay {tall(ut, da)} in year {n}"
    ne = n - m
    sv_c = [T("Forward rate", f * 100, "%", abs=0.006), T(navn_c, ut, v, rel=0.001)]
    rot = f"({Pt[m]}/{Pt[n]})<sup>1/{ne}</sup> − 1"
    del_c = tall_del(
        "c", poeng=3, gitt=git_p, selvstendig=pris, q=q_c, svar=sv_c,
        kort=(f"<p><b>{pst(f, 3)} a year, {_b(ut, v, da)}.</b> One unit in year {m} becomes {Pt[m]}/{Pt[n]} = {tall(fak, 5)} in year {n}. "
              f"The forward rate is {rot}.</p>"),
        losning=(f"<p>Going straight to year {n} must give the same as stopping in year {m} and continuing at the forward rate f: "
                 f"(1 + y<sub>{n}</sub>){_pot(n)} = (1 + y<sub>{m}</sub>){_pot(m)}(1 + f){_pot(ne)}.</p>"
                 f"<p><b>Step 1: use the prices.</b> (1 + f){_pot(ne)} = P<sub>{m}</sub>/P<sub>{n}</sub> = {Pt[m]}/{Pt[n]} = {tall(fak, 5)}.</p>"
                 f"<p><b>Step 2: rate per year.</b> f = {rot} = <b>{pst(f, 3)}</b>.</p>"
                 f"<p><b>Step 3: the amount.</b> {tall(A, 0)} × {Pt[m]}/{Pt[n]} = <b>{_b(ut, v, da)}</b>.</p>"
                 f"<p><b>How you lock it in.</b> Today you {handel}. No money changes hands today.</p>"
                 f"<p><b>Check.</b> The {n}-year yield is {pst(y[n], 3)}. It is an average of the rate up to year {m} and the forward rate, so f must be higher "
                 f"when the curve slopes upward.</p>"
                 f"<p><b>Remember:</b> P<sub>m</sub>/P<sub>n</sub> is what one unit grows to between the two years. The formula is not on the formula sheet.</p>"),
        feller=_rydd(sv_c, [
            Felle(y[n] * 100, f"This is the {n}-year yield. It covers all years from today, not only {ar_}.", 0),
            Felle((fak - 1) * 100, f"This is the total rate for {ne} years, not the rate per year.", 0) if ne > 1 else None,
            Felle((fak - 1) / ne * 100, f"You divided the total rate by {ne}. That leaves out interest on interest.", 0) if ne > 1 else None,
            Felle(A * (1 + y[n]) ** ne, f"You used the {n}-year yield {ar_}. Use the forward rate.", 1),
            Felle(A * (1 + y[n]) ** n, f"You earned interest from today. The money is only lent {ar_}.", 1),
            Felle(A * P[n] / P[m], "You divided the prices the wrong way round. The amount must grow over time.", 1),
        ]))

    # ================= (d)
    lik_w = len(set(w)) == 1
    aartekst = _og([str(t) for t in aar])
    def ganger(k_):
        return "X" if k_ == 1 else f"{k_}X"
    if lik_w:
        hvor = f"the same amount X in each of the years {aartekst}" if len(aar) > 2 else f"the same amount X in year {aar[0]} and in year {aar[1]}"
        bel = f"{_b(X, v, dx)} in each of the years {aartekst}" if len(aar) > 2 else f"{_b(X, v, dx)} in year {aar[0]} and in year {aar[1]}"
        fv_ledd = f"with a face value of {tall(X, dx)} for each of the years {aartekst}"
    else:
        hvor = _og([f"{ganger(k_)} in year {t}" for k_, t in zip(w, aar)])
        bel = _og([f"{_b(k_ * X, v, dx)} in year {t}" for k_, t in zip(w, aar)])
        fv_ledd = "with face values of " + _og([f"{tall(k_ * X, dx)} (year {t})" for k_, t in zip(w, aar)])
    if lan:
        q_d = (f"<p>You need {_b(L, v, 0)} in year {ett}. You will pay it back with {hvor}. You want to lock in this loan today by trading ZCBs, so that no "
               f"money changes hands today.</p><p>Find X. Explain exactly which ZCBs you buy and sell today, with face values. Why does the trade cost nothing today?</p>")
        kjop, salg = f"{ett}-year ZCBs with a face value of {tall(L, 0)}", f"ZCBs {fv_ledd}"
        git_e = f"<p>From (d): you get {_b(L, v, 0)} in year {ett} and pay {bel}.</p>"
        ide_d = (f"You get money in year {ett}, so you buy a ZCB that pays you then. You pay later, so you sell ZCBs that mature then. The trade is free when "
                 f"both sides are worth the same today.")
    else:
        q_d = (f"<p>You need {_b(L, v, 0)} in year {ett}. You will save for it with {hvor}. You want to lock in this savings plan today by trading ZCBs, so that no "
               f"money changes hands today.</p><p>Find X. Explain exactly which ZCBs you buy and sell today, with face values. Why does the trade cost nothing today?</p>")
        kjop, salg = f"{ett}-year ZCBs with a face value of {tall(L, 0)}", f"ZCBs {fv_ledd}"
        git_e = f"<p>From (d): you pay in {bel} and get {_b(L, v, 0)} in year {ett}.</p>"
        ide_d = (f"You pay in years {aartekst}, so you sell ZCBs that mature then. You want money in year {ett}, so you buy ZCBs that pay you then. The trade is "
                 f"free when both sides are worth the same today.")
    rad_d = [[f"Buy {ett}-year", cf0(-L * P[ett] / 100), "+" + tall(L, 0)]]
    for k_, t in zip(w, aar):
        rad_d.append([f"Sell {t}-year", cf0(k_ * X * P[t] / 100), "−" + tall(k_ * X, dx)])
    _summer([k_ * X * P[t] / 100 for k_, t in zip(w, aar)], L * P[ett] / 100)
    rad_d.append(["<b>Sum today</b>", "<b>0</b>", ""])
    nevner = " + ".join((f"{k_} × " if k_ > 1 else "") + tall(Pv[t] / 100, 5 if not pris else 3) for k_, t in zip(w, aar))
    snittX = L / sum(w)
    if lan:
        x_yn = L / sum(k_ * (1 + y[max(aar)]) ** (ett - t) for k_, t in zip(w, aar))
        x_na = L * 100 / vektsum
        t_na = f"You treated the loan as if you got the money today. You get it in year {ett}, so it is worth less today."
    else:
        x_yn = L / sum(k_ * (1 + y[ett]) ** (ett - t) for k_, t in zip(w, aar))
        x_na = L * P[ett] / 100 / sum(w)
        t_na = "You spread the value today over the payments as if you paid them today. Each payment comes later and must be discounted too."
    sv_d = [T("X", X, v, rel=0.002)]
    del_d = blandet_del(
        "d", poeng=6, tall_poeng=3, gitt=git_p, selvstendig=pris, q=q_d, svar=sv_d,
        tekst_ledd="Which ZCBs do you buy and sell today, with face values? Why does the trade cost nothing today?",
        kort=(f"<p><b>X = {_b(X, v, dx)}.</b> Buy {kjop}. Sell {salg}. Both sides are worth {tall(L * P[ett] / 100, 3 if L <= 20000 else 2)} today, so the trade "
              f"costs nothing.</p>"),
        losning=(f"<p>{ide_d}</p>"
                 f"<p><b>Step 1: what you buy.</b> {kjop[0].upper() + kjop[1:]}. They cost {tall(L, 0)} × {tall(Pv[ett] / 100, 5 if not pris else 3)} = "
                 f"{tall(L * P[ett] / 100, 3 if L <= 20000 else 2)} today.</p>"
                 f"<p><b>Step 2: what you sell.</b> {'X' if lik_w else hvor[0].upper() + hvor[1:]} {'in each payment year ' if lik_w else ''}is worth X × ({nevner}) = {tall(vs / 100, 5 if not pris else 3)}X today.</p>"
                 f"<p><b>Step 3: no money today.</b> X = {tall(L * P[ett] / 100, 3 if L <= 20000 else 2)}/{tall(vs / 100, 5 if not pris else 3)} = <b>{_b(X, v, dx)}</b>.</p>"
                 f"{_tab(['ZCBs', 'Today', 'At maturity'], rad_d)}"
                 f"<p>The last column is your {'loan' if lan else 'savings plan'}: "
                 f"{f'you get money in year {ett} and pay in years {aartekst}' if lan else f'you pay in years {aartekst} and get money in year {ett}'}.</p>"
                 f"<p><b>Remember:</b> buy ZCBs for the years you want money in. Sell ZCBs for the years you pay. Set the value today to zero.</p>"),
        kriterier=[f"Buys {kjop} to get the money in year {ett} (1 p)",
                   f"Sells {salg} for the payments (1 p)",
                   "Explains that what you sell is worth the same today as what you buy, so no money changes hands today (1 p)"],
        feller=_rydd(sv_d, [
            Felle(snittX, "You split the amount without interest.", 0),
            Felle(x_na, t_na, 0),
            Felle(x_yn, f"You used the {max(aar) if lan else ett}-year yield between the payments. That yield covers all years from today. Use the ZCB prices.", 0),
        ]))

    # ================= (e)
    lavere = i > imp
    ord_e = "lower" if lavere else "higher"
    mot = f"{tall(ve, dx)} is {'less' if ve < L else 'more'} than {tall(L, 0)}"
    if lan:
        q_e = (f"<p>Is the yearly interest rate on the loan in (d) higher or lower than {_x(i * 100, 1)}%? Do not solve for the rate. Find the value in year {ett} of all "
               f"the payments you make, at a rate of {_x(i * 100, 1)}%. Explain how this number gives you the answer.</p>")
        navn_e = f"Value in year {ett} at {_x(i * 100, 1)}%"
        regn_e = " + ".join(f"{tall(k_ * X, dx)}/{tall(1 + i, 3)}{_pot(t - ett)}" for k_, t in zip(w, aar))
        ide_e = f"The interest rate on a loan is the rate that makes the payments worth exactly what you borrow, {tall(L, 0)} in year {ett}."
        forkl = (f"{mot}, so {_x(i * 100, 1)}% discounts the payments too {'much' if lavere else 'little'}. The rate that gives {tall(L, 0)} is {ord_e}")
        f_e = [Felle(sum(k_ * X * (1 + i) ** -t for k_, t in zip(w, aar)), f"You discounted to today. You get the loan in year {ett}, so stop there.", 0),
               Felle(sum(w) * X, "You added the payments without discounting.", 0)]
        krit_e = [f"Says that the rate on the loan is {ord_e} than {_x(i * 100, 1)}% (1 p)",
                  f"Explains why: at the loan's own rate the payments are worth exactly {tall(L, 0)} in year {ett}. At {_x(i * 100, 1)}% they are worth "
                  f"{'less' if lavere else 'more'}, so {_x(i * 100, 1)}% is too {'high' if lavere else 'low'} (1 p)"]
    else:
        q_e = (f"<p>Is the yearly interest rate on the savings plan in (d) higher or lower than {_x(i * 100, 1)}%? Do not solve for the rate. Find what all your payments "
               f"would grow to in year {ett} at a rate of {_x(i * 100, 1)}%. Explain how this number gives you the answer.</p>")
        navn_e = f"Value in year {ett} at {_x(i * 100, 1)}%"
        regn_e = " + ".join(f"{tall(k_ * X, dx)} × {tall(1 + i, 3)}{_pot(ett - t)}" for k_, t in zip(w, aar))
        ide_e = f"The interest rate on the plan is the rate that makes your payments grow to exactly {tall(L, 0)} in year {ett}."
        forkl = (f"{mot}, so {_x(i * 100, 1)}% makes the payments grow too {'much' if lavere else 'little'}. The rate that gives {tall(L, 0)} is {ord_e}")
        f_e = [Felle(sum(k_ * X * (1 + i) ** -t for k_, t in zip(w, aar)), f"This is the value today. Let the payments grow to year {ett}.", 0),
               Felle(sum(w) * X, "You added the payments without interest.", 0)]
        krit_e = [f"Says that the rate on the savings plan is {ord_e} than {_x(i * 100, 1)}% (1 p)",
                  f"Explains why: at the plan's own rate the payments grow to exactly {tall(L, 0)} in year {ett}. At {_x(i * 100, 1)}% they grow to "
                  f"{'more' if lavere else 'less'}, so {_x(i * 100, 1)}% is too {'high' if lavere else 'low'} (1 p)"]
    sv_e = [T(navn_e, ve, v, rel=0.001)]
    del_e = blandet_del(
        "e", poeng=4, tall_poeng=2, q=q_e, gitt=git_e, svar=sv_e,
        tekst_ledd=f"Is the rate higher or lower than {_x(i * 100, 1)}%? How does the number show it?",
        kort=f"<p><b>{_b(ve, v, dx)}, so the rate is {ord_e} than {_x(i * 100, 1)}%.</b> {forkl}.</p>",
        losning=(f"<p>{ide_e}</p>"
                 f"<p><b>Step 1: try {_x(i * 100, 1)}%.</b> {regn_e} = {' + '.join(tall(x, dx) for x in ledd_ev)} = <b>{_b(ve, v, dx)}</b>.</p>"
                 f"<p><b>Step 2: compare.</b> {forkl}.</p>"
                 f"<p><b>Check.</b> Solved in Excel, the rate is {pst(imp, 3)}.</p>"
                 f"<p><b>Remember:</b> {'a higher rate makes the payments worth less. Too low a value means that you tried too high a rate.' if lan else 'a higher rate makes savings grow more. Too high a value means that you tried too high a rate.'}</p>"),
        kriterier=krit_e,
        feller=_rydd(sv_e, f_e))

    # ================= (f)
    opp = skift == "opp"
    bra = opp == lan
    o = "rise" if opp else "fall"
    d1, d2 = ("fall", "more in price") if opp else ("rise", "more in price")
    bw = "better" if bra else "worse"
    if lan:
        ny = f"the same loan would now cost {'more' if opp else 'less'}"
        obl = (f"The ZCBs you sold mature later than the ones you bought, so they {d1} {d2}. What you owe {d1}s by more than what you own")
        navn = "loan"
        laast = f"Your payments are locked in at the old rates, while {ny}"
    else:
        ny = f"a plan made now would {'earn more' if opp else 'earn less'}"
        obl = (f"The ZCBs you bought mature later than the ones you sold, so they {d1} {d2}. What you own {d1}s by more than what you owe")
        navn = "savings plan"
        laast = f"Your plan is locked in at the old rates, while {ny}"
    del_f = tekst_del(
        "f", poeng=3, gitt=git_e,
        q=(f"<p>Right after you have locked in the {navn} in (d), all yields {o} by 1 percentage point. Are you better or worse off than if you had waited? Explain "
           f"intuitively, without calculations. What has happened to the value of the ZCBs you bought and sold?</p>"),
        setninger="Answer in at most four sentences.",
        kort=f"<p>{bw.capitalize()} off. {laast}. {obl}, so your position has {'gained' if bra else 'lost'} value.</p>",
        losning=(f"<p><b>Think of the deal.</b> You fixed every payment today, so nothing changes for you in later years. Compare with someone who "
                 f"{'borrows' if lan else 'starts saving'} after the change: {ny}. That is why you are {bw} off.</p>"
                 f"<p><b>Think of the bonds.</b> When yields {o}, all ZCBs {d1} in price. The later the payment, the stronger the reaction. {obl}. A position that was worth "
                 f"zero is now worth {'more' if bra else 'less'} than zero.</p>"
                 f"<p><b>Typical mistake:</b> saying that nothing happens because the payments are fixed. The payments are the same, but their value has changed.</p>"
                 f"<p><b>Remember:</b> {'a borrower who locks in early wins when yields rise and loses when they fall.' if lan else 'a saver who locks in early loses when yields rise and wins when they fall.'}</p>"),
        kriterier=[f"Says that you are {bw} off (1 p)",
                   f"Explains with the deal: {laast[0].lower() + laast[1:]} (1 p)",
                   f"Explains with the bonds: later maturities react more to yields, so {'what you owe' if lan else 'what you own'} {d1}s by more than {'what you own' if lan else 'what you owe'} (1 p)"])
    return ovelse(case, [del_a, del_b, del_c, del_d, del_e, del_f])
