# -*- coding: utf-8 -*-
"""Flyt for FIE400, tema «kurve»: rentekurven, terminrenter og terminlån bygd av
   nullkuponger. Kontrakten er docs/fie400-forfatterspek.md § 7 og
   docs/fie402-trening-spek.md § 1 til 3.

   Familier, én per oppgavetype
     kurve-ett          ettårig terminrente fra kurven, også baklengs til y_n
     kurve-flere        terminrente over flere år, regnet per år
     kurve-priser       terminrente rett fra kursene på nullkupongene
     kurve-laan         terminlån eller terminplassering med én betaling
     kurve-plan         finansieringsplan med to eller tre betalinger
     kurve-overunder    ligger den implisitte renten over eller under x %?
     kurve-implisitt    implisitt rente med to betalinger (andregradslikning)
     kurve-posisjon     verdien av terminposisjonen etter at rentene har flyttet seg
     kurve-stille       ettårig avkastning når kurven står stille eller skifter
     kurve-forventning  forventningshypotesen: kurs, rente og avkastning om ett år
     kurve-premie       likviditetspremien: forventet kortrente, premie, låse eller vente
     kurve-sertifikat   terminrente mellom to sertifikater med enkel rente

   Grupper av verbale spørsmål
     kurve-helning      hva en stigende kurve sier under hver hypotese
     kurve-nullkost     hvorfor terminlånet er gratis i dag og uten risiko
     kurve-forventet    terminrenten mot den forventede kortrenten

   Konvensjoner (Topic 9 og PS3): årlig rentesregning, y_n er renten på en
   nullkupong med n år igjen, f_n går fra slutten av år n−1 til slutten av år n og
   f_{m,n} er renten per år fra år m til år n. Låntakeren kjøper den korte og selger
   den lange. Fellene ligger minst 2 % fra svaret. Tallene er trukket slik at et svar
   regnet med vekstfaktorer avrundet til tre desimaler også godtas.
"""
import re

import trening_lib
from trening_lib import *  # noqa: F401,F403

KJERNE = {"kurve-flere", "kurve-laan", "kurve-plan", "kurve-overunder"}
TOPP = {"kurve-plan"}
NAVN = {
    "kurve-helning": "What the slope of the curve tells you",
    "kurve-nullkost": "Why a forward loan is free and risk-free",
    "kurve-forventet": "Forward rate against expected short rate",
}

LAANER = ["Skarvik Shipping", "Storholm Ferries", "Elvebakk Housing", "Varden Wind", "Rimfrost Storage",
          "Tindheim Brewery", "Granlund Timber", "Nordfjell Cabins"]
SPARER = ["Furulund Foundation", "Havgløtt Pension Fund", "Brattlia Insurance", "Solbakken Foundation"]
# Så mange tilfeldige tall kastes først i hver variant. Valgt så hver familie får med alle formene sine.
BLAND = {"kurve-ett": 44, "kurve-flere": 26, "kurve-priser": 26, "kurve-laan": 40, "kurve-plan": 128, "kurve-overunder": 38,
         "kurve-implisitt": 1, "kurve-posisjon": 59, "kurve-stille": 7, "kurve-forventning": 59, "kurve-premie": 46,
         "kurve-sertifikat": 34}
ORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


# ---------------------------------------------------------------- hjelpere
def _ord(s):
    """«1-year» i løpende tekst blir «one-year». Tabellene beholder tallet, så radene står likt.
       NOK og beløpet holdes på samme linje."""
    s = re.sub(r"NOK (?=[\d−])", "NOK" + NBSP, s)
    deler = re.split(r"(<table.*?</table>)", s, flags=re.S)
    return "".join(d if d.startswith("<table") else re.sub(r"(?<![\d.,])1-year", "one-year", d) for d in deler)


def sporsmal(q, alternativer, kort, full, **kw):
    """Som i biblioteket, men teksten går gjennom _ord først."""
    for a in alternativer:
        a.tekst = _ord(a.tekst)
        a.felle = _ord(a.felle) if a.felle else a.felle
    return trening_lib.sporsmal(_ord(q), alternativer, _ord(kort), _ord(full), **kw)


def _et(x, mind=2, maxd=6):
    """Kortest eksakte form med minst mind desimaler: 1.035 → «1.035», 1.03 → «1.03»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _pt(p):
    """Prosenttall i kortest form med minst én desimal: 3.5 → «3.5%», 4.25 → «4.25%»."""
    return _et(p, 1, 4) + "%"


def _opp(grunntall, n):
    """«1.035<sup>4</sup>», eller bare «1.035» når eksponenten er 1."""
    return _et(grunntall) + (f"<sup>{n}</sup>" if n != 1 else "")


def _nok(x, d=None):
    """Beløp i NOK: hele kroner fra 10 000 og opp, ellers to desimaler."""
    if d is None:
        d = 0 if abs(x) >= 10_000 else 2
    return "NOK" + NBSP + tall(x, d)


def _bel(x, d=0):
    """Beløp til en kontantstrømtabell, med fortegn: «+466 755» eller «−466 755»."""
    return ("+" if rund(x, d) > 0 else "") + tall(x, d)


def _kurve(r, n=5, bare_opp=False):
    """n nullkupongrenter i prosent med én desimal. De fleste kurvene stiger, noen faller."""
    if bare_opp or r.random() < 0.8:
        p = r.choice([1.2, 1.5, 1.8, 2.0, 2.4, 2.5, 2.8, 3.0, 3.2, 3.5])
        steg = r.choice([[0.5] * 5, [0.4] * 5, [0.3] * 5, [0.5, 0.4, 0.3, 0.2, 0.2], [0.2, 0.3, 0.4, 0.5, 0.4],
                         [0.4, 0.3, 0.3, 0.2, 0.2], [0.2, 0.2, 0.3, 0.3, 0.4]])
    else:
        p = r.choice([4.8, 5.0, 5.2, 5.5, 6.0])
        steg = r.choice([[-0.3] * 5, [-0.4, -0.3, -0.2, -0.2, -0.1], [-0.2, -0.3, -0.3, -0.2, -0.2]])
    ys = [p]
    for s in steg[:n - 1]:
        ys.append(round(ys[-1] + s, 1))
    return ys


def _kurvetabell(ps, excel=False):
    """Kurven slik den står på eksamen, lagt på langs så den får plass på telefonen.
       excel=True gir en kopiknapp, for planene som er raskest i et regneark."""
    topp = "".join(f'<th class="n">{i + 1}</th>' for i in range(len(ps)))
    rad = "".join(f'<td class="n">{_pt(p)}</td>' for p in ps)
    return (f'<table class="data{" excel" if excel else ""}"><tr><th>Years</th>{topp}</tr>'
            f'<tr><td>Yield</td>{rad}</tr></table>')


def _tabell(hode, rader):
    """Tabell der første kolonne er tekst og resten er tall."""
    h = "".join(f"<th>{c}</th>" if i == 0 else f'<th class="n">{c}</th>' for i, c in enumerate(hode))
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" if i == 0 else f'<td class="n">{c}</td>' for i, c in enumerate(rad))
                + "</tr>" for rad in rader)
    return f'<table class="data"><tr>{h}</tr>{b}</table>'


def _pristabell(par, fv):
    """Kursene nedover: [(løpetid, kurs), …] per pålydende fv."""
    return _tabell(["Bond", f"Price per {tall(fv)} face value"], [[f"{t}-year ZCB", tall(p, 2)] for t, p in par])


def _velg(r, svar, kand, n=3, minst=0.0, rel=0.02, fast=0):
    """n feller (verdi, felletekst) i tilfeldig rekkefølge, minst 2 % fra svaret og fra
       hverandre og aldri nærmere enn minst. De første `fast` skal alltid med: den vanligste
       feilen i oppgavetypen. Avvis når det ikke finnes nok."""
    rest = [k for k in kand if k is not None]
    forst, rest = rest[:fast], rest[fast:]
    r.shuffle(rest)
    rest = forst + rest
    valgt = []
    for v, t in rest:
        if all(abs(v - u) > max(minst, rel * max(abs(v), abs(u))) for u in [svar] + [x for x, _ in valgt]):
            valgt.append((v, t))
        if len(valgt) == n:
            return valgt
    raise Avvis("for få feller som skiller seg fra svaret")


def _godta(eksakt, avrundet, rel=0.002, abs_=0.0):
    """Et svar regnet med avrundede mellomledd skal godtas. Trekk på nytt når det ikke gjør det."""
    if abs(eksakt - avrundet) > max(abs_, rel * abs(eksakt)) * 0.98:
        raise Avvis("avrundede mellomledd gir et svar utenfor toleransen")


def _entydig(svar, kand, rel=0.002, abs_=0.0):
    """En feilmetode som havner innenfor toleransen, ville blitt godtatt som riktig svar. Trekk på nytt da."""
    if any(k is not None and abs(k[0] - svar) <= max(rel * abs(svar), abs_) for k in kand):
        raise Avvis("en feilmetode gir samme svar som fasiten")


def _rente(r, q, f, kand, kort, full, hjelp=None, fast=0):
    """Svaret er en rente: tre desimaler i prosent og fellene minst 0.12 prosentpoeng unna."""
    _entydig(f, kand, abs_=0.00051)
    alt = [R(pst(f, 3), f)] + [F(pst(v, 3), t, v) for v, t in _velg(r, f, kand, minst=0.0012, fast=fast)]
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.051))


def _belop(r, q, x, kand, kort, full, hjelp=None, rel=0.002, d=None, fast=0):
    """Svaret er et beløp i NOK."""
    d = d if d is not None else (0 if abs(x) >= 10_000 else 2)
    _entydig(x, kand, rel)
    alt = [R(_nok(x, d), x)] + [F(_nok(v, d), t, v) for v, t in _velg(r, x, kand, fast=fast)]
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(enhet="NOK", rel=rel))


def _bland(r, fam):
    """Kaster de første tallene fra generatoren, så formene fordeler seg jevnt på variantene.
       Hver variant har fortsatt sin egen seed. Antallet per familie står i BLAND."""
    for _ in range(BLAND.get(fam, 0)):
        r.random()
    return r


def _form(r, former):
    """Hvilken form varianten får. Samme form flere ganger i listen gir den større vekt."""
    return r.choice(former)


def _v(x, n=2):
    """Vekstfaktor til gjennomgangen: seks desimaler, eller kort form når eksponenten er 1."""
    return _et(x) if n == 1 else tall(x, 6)


def _kurs(r, q, P, kand, kort, full, hjelp=None):
    """Svaret er en obligasjonskurs. Feilene flytter en kurs lite (0.5 til 2 %), så toleransen er
       0.2 % og fellene ligger minst 0.5 % unna. Da godtas også en forwardrente avrundet til tre desimaler."""
    _entydig(P, kand)
    alt = [R(_nok(P, 3), P)] + [F(_nok(v, 3), t, v) for v, t in _velg(r, P, kand, rel=0.005)]
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(enhet="NOK", rel=0.002))


def _fl(n, ett="year", flere="years"):
    """«one year», «three years»."""
    return f"{ORD[n]} {ett if n == 1 else flere}"


# ---------------------------------------------------------------------------
# kurve-ett · Ettårig terminrente fra kurven
# ---------------------------------------------------------------------------
@familie("kurve-ett", tema="kurve", antall=8, tittel="One-year forward rate from the curve",
         hjelp=hjelp3(
             "A forward rate is the rate you can lock in today for a loan in a future year. You move between zero "
             "yields and the rate for one single year.",
             "(1 + y<sub>n</sub>)<sup>n</sup> = (1 + y<sub>n−1</sub>)<sup>n−1</sup>(1 + f<sub>n</sub>). "
             "y<sub>n</sub> is the yield on an n-year ZCB and f<sub>n</sub> is the forward rate from the end of year "
             "n−1 to the end of year n. Not on the formula sheet.",
             "<p><b>Step 1: draw the timeline.</b> The longer yield covers the whole line. The shorter yield covers "
             "the part before the last year.</p>"
             "<p><b>Step 2: grow one krone.</b> Raise one plus each yield to its own number of years.</p>"
             "<p><b>Step 3: solve.</b> For a forward rate, divide the long growth by the short growth and subtract "
             "one. For a yield, multiply the growth factors and take the root that matches all the years.</p>"
             "<p><b>Watch out:</b> a yield is an average per year over the whole life of the bond. It is not the rate "
             "for the last year.</p>",
         ))
def _(r):
    _bland(r, "kurve-ett")
    form = _form(r, ["tabell", "tabell", "tabell", "laas", "laas", "yfraf", "yfraf", "snitt"])
    ps = _kurve(r, 5)
    if form in ("tabell", "laas"):
        n = r.choice([2, 3, 3, 4, 5])
        pa, pb = ps[n - 2], ps[n - 1]
        a, b = pa / 100, pb / 100
        lang, kort_ = (1 + b) ** n, (1 + a) ** (n - 1)
        f = lang / kort_ - 1
        _godta(f, rund(lang, 3) / rund(kort_, 3) - 1, abs_=0.00051)
        if form == "tabell":
            q = (f"<p>Risk-free zero-coupon bonds (ZCBs) trade at these yields, with annual compounding:</p>"
                 f"{_kurvetabell(ps)}<p>What is the one-year forward rate f<sub>{n}</sub>, from the end of year "
                 f"{n - 1} to the end of year {n}?</p>")
        else:
            hvem = r.choice(LAANER)
            q = (f"<p>{hvem} will borrow for one year, starting {_fl(n - 1)} from today. "
                 f"Risk-free {n - 1}-year ZCBs yield {_pt(pa)} and {n}-year ZCBs yield {_pt(pb)}, with annual "
                 f"compounding.</p><p>Which interest rate can {hvem} lock in today by trading these bonds?</p>")
        kand = [
            ((1 + b) / (1 + a) - 1,
             f"The exponents are missing: {_et(1 + b)}/{_et(1 + a)} − 1. The {n}-year yield is earned for {_fl(n)} and "
             f"the {n - 1}-year yield for {_fl(n - 1)}, so raise each factor to its own maturity first."),
            ((a + b) / 2,
             f"This is the average of the two yields, ({_pt(pa)} + {_pt(pb)})/2. A yield is already an average over "
             f"all its years, so a new average does not isolate the last year."),
            (b, f"This is the {n}-year yield. It is the average rate per year from today to year {n}, not the rate for "
                f"year {n} alone."),
            ((1 + f) ** (1 / n) - 1,
             "A root was taken at the end. The forward period is one year, so there is nothing to annualise."),
        ]
        if n >= 3:
            kand.append((b + (b - a),
                         f"The yield gap is added once: {_pt(pb)} + ({_pt(pb)} − {_pt(pa)}). The last year must move the "
                         f"average of all {ORD[n]} years, so one gap is not enough."))
        if n >= 3 and form == "tabell":
            kand.append((lang / (1 + ps[0] / 100) - 1,
                         f"The long growth is divided by one year of growth only, {_et(1 + ps[0] / 100)}. That is the "
                         f"total growth from year 1 to year {n}, not year {n} alone."))
        opp = b > a
        kort = (f"<p><b>{pst(f, 3)}.</b> f<sub>{n}</sub> = {_opp(1 + b, n)}/{_opp(1 + a, n - 1)} − 1 = "
                f"{tall(lang, 6)}/{_v(kort_, n - 1)} − 1.</p>")
        full = (
            f"<p><b>What the forward rate is.</b> You can invest for {_fl(n)} without risk in two ways. Buy the "
            f"{n}-year ZCB. Or buy the {n - 1}-year ZCB and agree today on the rate for the last year. Both must give "
            f"the same, otherwise there is an arbitrage. The rate that makes them equal is f<sub>{n}</sub>.</p>"
            f"<p><b>Step 1: the long way.</b> One krone in the {n}-year ZCB grows to {_opp(1 + b, n)} = "
            f"{tall(lang, 6)}.</p>"
            f"<p><b>Step 2: the short way.</b> One krone in the {n - 1}-year ZCB grows to "
            + (f"{_opp(1 + a, n - 1)} = {tall(kort_, 6)}" if n > 2 else _et(1 + a)) + ".</p>"
            f"<p><b>Step 3: the last year closes the gap.</b> 1 + f<sub>{n}</sub> = {tall(lang, 6)}/{_v(kort_, n - 1)} = "
            f"{tall(1 + f, 5)}, so f<sub>{n}</sub> = <b>{pst(f, 3)}</b>.</p>"
            f"<p><b>Check:</b> the yield {'rises' if opp else 'falls'} from {_pt(pa)} to {_pt(pb)}. To pull the average "
            f"{'up' if opp else 'down'}, the last year must pay {'more' if opp else 'less'} than {_pt(pb)}. "
            f"{pst(f, 3)} does.</p>"
            f"<p><b>Remember:</b> long growth divided by short growth, each with its own exponent.</p>")
        return _rente(r, q, f, kand, kort, full)

    if form == "yfraf":
        n = r.choice([3, 4])
        pa = ps[n - 2]
        a = pa / 100
        pf = round(pa + r.choice([-0.9, 0.9, 1.1, 1.25, 1.4, 1.6, 1.75]), 2)
        f = pf / 100
        vekst = (1 + a) ** (n - 1) * (1 + f)
        y = vekst ** (1 / n) - 1
        _godta(y, rund(vekst, 3) ** (1 / n) - 1, abs_=0.00051)
        q = (f"<p>Risk-free {n - 1}-year ZCBs yield {_pt(pa)}, with annual compounding. The one-year forward rate from the "
             f"end of year {n - 1} to the end of year {n} is {_pt(pf)}.</p><p>Which yield must the {n}-year ZCB "
             f"have?</p>")
        kand = [
            ((a + f) / 2, f"A plain average of {_pt(pa)} and {_pt(pf)}. The first rate runs for {_fl(n - 1)} and the "
                          f"second for one, so they cannot count the same."),
            (f, f"This is the forward rate for year {n} alone. The {n}-year yield averages it with the earlier years."),
            (vekst - 1, f"This is the total growth over {_fl(n)}. A yield is a rate per year, so a root is missing."),
            (((1 + a) * (1 + f) ** (n - 1)) ** (1 / n) - 1,
             f"The weights are swapped: {_pt(pa)} is used for one year and {_pt(pf)} for {_fl(n - 1)}."),
            (vekst ** (1 / (n - 1)) - 1, f"The root is taken over {_fl(n - 1)}. The growth covers {ORD[n]}."),
        ]
        kort = (f"<p><b>{pst(y, 3)}.</b> (1 + y<sub>{n}</sub>)<sup>{n}</sup> = {_opp(1 + a, n - 1)} × {_et(1 + f)} = "
                f"{tall(vekst, 6)}, so y<sub>{n}</sub> = {tall(vekst, 6)}<sup>1/{n}</sup> − 1.</p>")
        full = (
            f"<p><b>How yields and forward rates hang together.</b> The {n}-year yield is the average rate per year over "
            f"{_fl(n)}. The first {_fl(n - 1)} earn {_pt(pa)} and the last year earns the forward rate. If the "
            f"{n}-year ZCB paid anything else, you could buy the better route, sell the other and pocket the "
            f"difference.</p>"
            f"<p><b>Step 1: grow one krone.</b> {_opp(1 + a, n - 1)} × {_et(1 + f)} = {tall((1 + a) ** (n - 1), 6)} × "
            f"{_et(1 + f)} = {tall(vekst, 6)}.</p>"
            f"<p><b>Step 2: turn it into a rate per year.</b> {tall(vekst, 6)}<sup>1/{n}</sup> − 1 = "
            f"<b>{pst(y, 3)}</b>.</p>"
            f"<p><b>Check:</b> the yield must lie between {_pt(pa)} and {_pt(pf)} and closer to {_pt(pa)}, since that rate "
            f"runs for {ORD[n - 1]} of the {_fl(n)}. It does.</p>"
            f"<p><b>Remember:</b> a yield is the geometric average of the rates for each year.</p>")
        return _rente(r, q, y, kand, kort, full)

    # snitt: y_1 og terminrentene gir y_n
    n = r.choice([3, 4])
    p1 = ps[0]
    pf = [round(p1 + d, 2) for d in r.choice([[0.7, 1.35, 1.9], [0.45, 1.1, 1.6], [0.85, 1.5, 2.25], [0.6, 1.25, 1.75]])]
    pf = pf[:n - 1]
    bare_f = 1.0
    for p in pf:
        bare_f *= 1 + p / 100
    vekst = (1 + p1 / 100) * bare_f
    y = vekst ** (1 / n) - 1
    _godta(y, rund(vekst, 3) ** (1 / n) - 1, abs_=0.00051)
    liste = " and ".join(map(_pt, pf)) if n == 3 else f"{_pt(pf[0])}, {_pt(pf[1])} and {_pt(pf[2])}"
    aar = "2 and 3" if n == 3 else "2, 3 and 4"
    ledd = " × ".join(_et(1 + p / 100) for p in [p1] + pf)
    q = (f"<p>The risk-free one-year yield is {_pt(p1)}. The one-year forward rates for years {aar} are {liste}. All rates "
         f"use annual compounding.</p><p>What is the yield on a {n}-year ZCB?</p>")
    kand = [
        (vekst - 1, f"This is the total growth over {_fl(n)}. A yield is a rate per year, so take the root over "
                    f"{_fl(n)}."),
        (bare_f ** (1 / (n - 1)) - 1, "Only the forward rates are averaged. Year 1 earns the one-year yield and belongs in "
                                      "the average too."),
        (pf[-1] / 100, f"This is the forward rate for year {n} alone. The yield averages all {_fl(n)}."),
        (vekst ** (1 / (n - 1)) - 1, f"The root is taken over {_fl(n - 1)}, one for each forward rate. The growth "
                                     f"covers {_fl(n)}."),
    ]
    kort = (f"<p><b>{pst(y, 3)}.</b> (1 + y<sub>{n}</sub>)<sup>{n}</sup> = {ledd} = {tall(vekst, 6)}. Then "
            f"{tall(vekst, 6)}<sup>1/{n}</sup> − 1.</p>")
    full = (
        f"<p><b>How yields and forward rates hang together.</b> A {n}-year ZCB locks in the rates for all {_fl(n)} at "
        f"once. Year 1 earns today's one-year yield. Each later year earns the forward rate that can be locked in "
        f"today. The {n}-year yield is the one rate per year that gives the same growth.</p>"
        f"<p><b>Step 1: grow one krone year by year.</b> {ledd} = {tall(vekst, 6)}.</p>"
        f"<p><b>Step 2: turn it into a rate per year.</b> {tall(vekst, 6)}<sup>1/{n}</sup> − 1 = "
        f"<b>{pst(y, 3)}</b>.</p>"
        f"<p><b>Check:</b> the plain average of the {ORD[n]} rates is "
        f"{prosent_tekst((p1 + sum(pf)) / n, 3)}. The geometric average is always a little lower and the gap is small "
        f"when the rates are close to each other.</p>"
        f"<p><b>Remember:</b> multiply one plus each rate, then take the root over all the years.</p>")
    return _rente(r, q, y, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-flere · Terminrente over flere år, regnet per år
# ---------------------------------------------------------------------------
@familie("kurve-flere", tema="kurve", antall=9, tittel="Annual forward rate over several years",
         hjelp=hjelp3(
             "This is the rate per year on money that is lent in one future year and paid back several years later, "
             "all agreed today.",
             "(1 + f<sub>m,n</sub>)<sup>n−m</sup> = (1 + y<sub>n</sub>)<sup>n</sup>/(1 + y<sub>m</sub>)<sup>m</sup>. "
             "The forward period runs from the end of year m to the end of year n, so it lasts n − m years. Not on "
             "the formula sheet.",
             "<p><b>Step 1: find m and n.</b> When does the money go out and when does it come back? The forward "
             "period is the difference.</p>"
             "<p><b>Step 2: divide the growth factors.</b> Growth to year n over growth to year m is the total growth "
             "in the forward period.</p>"
             "<p><b>Step 3: annualise.</b> Take the root over the length of the forward period and subtract one.</p>"
             "<p><b>Watch out:</b> three different numbers of years are in play. The exponents are m and n, the root is "
             "n − m.</p>",
         ))
def _(r):
    _bland(r, "kurve-flere")
    form = _form(r, ["tabell", "tabell", "laas", "laas", "ledd", "baklengs"])
    k = r.choice([2, 3])
    m = r.choice([1, 2, 3])
    n = m + k
    ps = _kurve(r, max(n, 5))
    pm, pn = ps[m - 1], ps[n - 1]
    a, b = pm / 100, pn / 100
    forklar = (f"<p><b>What f<sub>{m},{n}</sub> is.</b> It is the rate per year you can lock in today on money that goes out "
               f"at the end of year {m} and comes back at the end of year {n}. Investing to year {n} in one go must give "
               f"the same as investing to year {m} and then rolling over at this rate. If not, there is an "
               f"arbitrage.</p>")

    if form in ("tabell", "laas"):
        lang, kort_ = (1 + b) ** n, (1 + a) ** m
        tot = lang / kort_
        f = tot ** (1 / k) - 1
        _godta(f, (rund(lang, 3) / rund(kort_, 3)) ** (1 / k) - 1, abs_=0.00051)
        if form == "tabell":
            q = (f"<p>Risk-free ZCBs trade at these yields, with annual compounding:</p>{_kurvetabell(ps)}"
                 f"<p>Determine f<sub>{m},{n}</sub>, the annual forward rate from the end of year {m} to the end of year "
                 f"{n}.</p>")
        elif r.random() < 0.5:
            hvem = r.choice(LAANER)
            q = (f"<p>{hvem} will take up a loan at the end of year {m} and repay everything, interest included, at the end "
                 f"of year {n}. Risk-free {m}-year ZCBs yield {_pt(pm)} and {n}-year ZCBs yield {_pt(pn)}, with annual "
                 f"compounding.</p><p>Which annual interest rate can {hvem} lock in today by trading these "
                 f"bonds?</p>")
        else:
            hvem = r.choice(SPARER)
            q = (f"<p>{hvem} receives money at the end of year {m} and wants to place it until the end of year {n}, at a rate "
                 f"fixed today. Risk-free {m}-year ZCBs yield {_pt(pm)} and {n}-year ZCBs yield {_pt(pn)}, with annual "
                 f"compounding.</p><p>Which annual deposit rate do these bonds lock in?</p>")
        kand = [
            (tot - 1, f"This is the total growth from year {m} to year {n}. The rate must be per year, so a root over "
                      f"{_fl(k)} is missing."),
            ((tot - 1) / k, f"The total growth is divided by {ORD[k]}. That ignores interest on interest. Growth over "
                            f"several years is annualised with a root."),
            (tot ** (1 / n) - 1, f"The root is taken over all {_fl(n)}. The forward period runs from year {m} to year "
                                 f"{n}, which is {_fl(k)}."),
            (b, f"This is the {n}-year yield. It is the average rate from today to year {n}, so it includes the "
                f"{'year' if m == 1 else ORD[m] + ' years'} before the money goes out."),
            ((a + b) / 2, f"This is the average of the two yields, ({_pt(pm)} + {_pt(pn)})/2. Both yields start today, so their "
                          f"average is not a rate for the years in between."),
        ]
        if form == "tabell":
            pn1 = ps[n - 2]
            kand.append((lang / (1 + pn1 / 100) ** (n - 1) - 1,
                         f"This is the one-year forward rate for year {n} alone, {_opp(1 + b, n)}/"
                         f"{_opp(1 + pn1 / 100, n - 1)} − 1. The period asked for starts at the end of year {m}."))
        opp = b > a
        kort = (f"<p><b>{pst(f, 3)}.</b> f<sub>{m},{n}</sub> = ({_opp(1 + b, n)}/{_opp(1 + a, m)})<sup>1/{k}</sup> − 1 = "
                f"{tall(tot, 6)}<sup>1/{k}</sup> − 1.</p>")
        full = (
            forklar
            + f"<p><b>Step 1: growth to each date.</b> To year {n}: {_opp(1 + b, n)} = {tall(lang, 6)}. To year {m}: "
            + (f"{_opp(1 + a, m)} = {tall(kort_, 6)}" if m > 1 else _et(1 + a)) + ".</p>"
              f"<p><b>Step 2: growth in the forward period.</b> {tall(lang, 6)}/"
              f"{tall(kort_, 6) if m > 1 else _et(1 + a)} = {tall(tot, 6)}. That is {pst(tot - 1, 2)} in total over "
              f"{_fl(k)}.</p>"
              f"<p><b>Step 3: per year.</b> {tall(tot, 6)}<sup>1/{k}</sup> − 1 = <b>{pst(f, 3)}</b>.</p>"
              f"<p><b>Check:</b> the curve {'rises' if opp else 'falls'} from {_pt(pm)} to {_pt(pn)}, so the later years must "
              f"pay {'more' if opp else 'less'} than {_pt(pn)}. {pst(f, 3)} is {'above' if opp else 'below'} it.</p>"
              f"<p><b>Remember:</b> exponents {m} and {n}, root over {n} − {m} = {k} years.</p>")
        return _rente(r, q, f, kand, kort, full)

    if form == "ledd":
        start, steg = pn + r.choice([0.2, 0.4, 0.6]), r.choice([0.35, 0.45, 0.6, 0.75])
        pf = [round(start + i * steg, 2) for i in range(k)]
        tot = 1.0
        for p in pf:
            tot *= 1 + p / 100
        f = tot ** (1 / k) - 1
        _godta(f, rund(tot, 3) ** (1 / k) - 1, abs_=0.00051)
        aar = [m + 1 + i for i in range(k)]
        aar_t = " and ".join(map(str, aar)) if k == 2 else f"{aar[0]}, {aar[1]} and {aar[2]}"
        pf_t = " and ".join(map(_pt, pf)) if k == 2 else f"{_pt(pf[0])}, {_pt(pf[1])} and {_pt(pf[2])}"
        ledd = " × ".join(_et(1 + p / 100) for p in pf)
        q = (f"<p>The risk-free {m}-year yield is {_pt(pm)}. The one-year forward rates for years {aar_t} are {pf_t}. All "
             f"rates use annual compounding.</p><p>Determine f<sub>{m},{n}</sub>, the annual forward rate from the end of "
             f"year {m} to the end of year {n}.</p>")
        kand = [
            (tot - 1, f"This is the total growth over {_fl(k)}. The rate must be per year, so a root is missing."),
            (((1 + a) ** m * tot) ** (1 / n) - 1,
             f"The {m}-year yield is included. That gives the {n}-year yield, which starts today. The forward period starts "
             f"at the end of year {m}."),
            (pf[-1] / 100, f"This is the forward rate for year {n} alone. The loan period covers {_fl(k)}."),
            (tot ** (1 / n) - 1, f"The root is taken over {_fl(n)}. The growth covers {ORD[k]}."),
            ((pm + pf[-1]) / 200, f"The average of the {m}-year yield and the last forward rate: ({_pt(pm)} + "
                                  f"{_pt(pf[-1])})/2. The yield belongs to the time before the forward period."),
        ]
        kort = (f"<p><b>{pst(f, 3)}.</b> (1 + f<sub>{m},{n}</sub>)<sup>{k}</sup> = {ledd} = {tall(tot, 6)}, so "
                f"f<sub>{m},{n}</sub> = {tall(tot, 6)}<sup>1/{k}</sup> − 1.</p>")
        full = (
            forklar
            + f"<p><b>Step 1: pick the right years.</b> The period runs from the end of year {m} to the end of year {n}. It "
              f"covers years {aar_t}. The {m}-year yield belongs to the time before and is not needed.</p>"
              f"<p><b>Step 2: grow one krone through the period.</b> {ledd} = {tall(tot, 6)}.</p>"
              f"<p><b>Step 3: per year.</b> {tall(tot, 6)}<sup>1/{k}</sup> − 1 = <b>{pst(f, 3)}</b>.</p>"
              f"<p><b>Check:</b> the plain average of the {ORD[k]} forward rates is {prosent_tekst(sum(pf) / k, 3)}, almost "
              f"the same. The geometric average is never higher.</p>"
              f"<p><b>Remember:</b> a forward rate over several years is the geometric average of the one-year forward "
              f"rates inside the period.</p>")
        return _rente(r, q, f, kand, kort, full)

    # baklengs: y_m og f_{m,n} gir y_n
    pf = round(pm + r.choice([0.85, 1.1, 1.35, 1.6, 1.85]), 2)
    f = pf / 100
    vekst = (1 + a) ** m * (1 + f) ** k
    y = vekst ** (1 / n) - 1
    _godta(y, rund(vekst, 3) ** (1 / n) - 1, abs_=0.00051)
    q = (f"<p>The fair forward rate on a deposit from the end of year {m} to the end of year {n} is {_pt(pf)} per year. "
         f"Risk-free {m}-year ZCBs yield {_pt(pm)}. All rates use annual compounding.</p>"
         f"<p>What is the yield on {n}-year ZCBs?</p>")
    kand = [
        (vekst - 1, f"This is the total growth over {_fl(n)}. A yield is a rate per year."),
        (f, f"This is the forward rate. It covers only the last {_fl(k)} of the {ORD[n]}."),
        ((1 + a) * (1 + f) - 1, f"Each rate is used for one year only: {_et(1 + a)} × {_et(1 + f)} − 1. Together they must "
                                f"cover {_fl(n)}."),
        (vekst ** (1 / k) - 1, f"The root is taken over {_fl(k)}. The growth covers all {ORD[n]}."),
    ]
    if m != k:
        kand += [
            ((a + f) / 2, f"A plain average of {_pt(pm)} and {_pt(pf)}. The rates run for {_fl(m)} and {_fl(k)}, so they do "
                          f"not count the same."),
            (((1 + a) ** k * (1 + f) ** m) ** (1 / n) - 1,
             f"The years are swapped: {_pt(pm)} is used for {_fl(k)} and {_pt(pf)} for {_fl(m)}."),
        ]
    kort = (f"<p><b>{pst(y, 3)}.</b> (1 + y<sub>{n}</sub>)<sup>{n}</sup> = {_opp(1 + a, m)} × {_opp(1 + f, k)} = "
            f"{tall(vekst, 6)}, so y<sub>{n}</sub> = {tall(vekst, 6)}<sup>1/{n}</sup> − 1.</p>")
    full = (
        f"<p><b>How the three rates hang together.</b> Placing money to year {n} in one go must give the same as placing it to "
        f"year {m} and then from year {m} to year {n} at the forward rate you lock in today. The {n}-year yield is the "
        f"single rate per year that matches the two legs.</p>"
        f"<p><b>Step 1: grow one krone through both legs.</b> {_opp(1 + a, m)} × {_opp(1 + f, k)} = "
        f"{tall((1 + a) ** m, 6)} × {tall((1 + f) ** k, 6)} = {tall(vekst, 6)}.</p>"
        f"<p><b>Step 2: per year over all {_fl(n)}.</b> {tall(vekst, 6)}<sup>1/{n}</sup> − 1 = "
        f"<b>{pst(y, 3)}</b>.</p>"
        f"<p><b>Check:</b> the yield lies between {_pt(pm)} and {_pt(pf)}. "
        + (f"The forward rate runs for {ORD[k]} of the {_fl(n)}, so the yield sits closer to {_pt(pf) if k > m else _pt(pm)}."
           if k != m else "Both rates run equally long, so the yield sits in the middle.")
        + f"</p><p><b>Remember:</b> each rate gets the number of years it runs. The root covers them all.</p>")
    return _rente(r, q, y, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-priser · Terminrente rett fra kursene
# ---------------------------------------------------------------------------
@familie("kurve-priser", tema="kurve", antall=8, tittel="Forward rate from zero-coupon prices",
         hjelp=hjelp3(
             "The exam often gives bond prices instead of yields. You can go straight from two zero-coupon prices to the "
             "forward rate between their maturities.",
             "(1 + f<sub>m,n</sub>)<sup>n−m</sup> = P<sub>m</sub>/P<sub>n</sub>, where P<sub>m</sub> and P<sub>n</sub> are the "
             "prices of ZCBs with the same face value. It follows from P<sub>n</sub> = FV/(1 + y<sub>n</sub>)<sup>n</sup>. Not "
             "on the formula sheet.",
             "<p><b>Step 1: pick the two prices.</b> One bond matures when the forward period starts, the other when it "
             "ends.</p>"
             "<p><b>Step 2: divide.</b> The shorter bond costs more, so the short price goes on top and the ratio is above "
             "one.</p>"
             "<p><b>Step 3: per year.</b> Take the root over the length of the forward period and subtract one. Going from a "
             "rate to a price, turn the formula around.</p>"
             "<p><b>Watch out:</b> you do not need the yields. Finding them first is a detour with more rounding.</p>",
         ))
def _(r):
    _bland(r, "kurve-priser")
    form = _form(r, ["flere", "flere", "ett", "pris", "laas"])
    fv = r.choice([100, 100, 1000])
    ps = _kurve(r, 5)
    P = {t: rund(fv / (1 + ps[t - 1] / 100) ** t, 2) for t in range(1, 6)}
    if form == "ett":
        m, k = r.choice([1, 2, 3, 4]), 1
    else:
        m = r.choice([1, 2, 3])
        k = r.choice([2, 3]) if m < 3 else 2
    n = m + k
    tot = P[m] / P[n]
    f = tot ** (1 / k) - 1
    _godta(f, rund(tot, 3) ** (1 / k) - 1, abs_=0.00051)
    rot = f"<sup>1/{k}</sup>" if k > 1 else ""
    yn = (fv / P[n]) ** (1 / n) - 1
    ide = (f"<p><b>Why prices are enough.</b> A price is what a certain payment later is worth today. P<sub>{m}</sub> buys "
           f"{tall(fv)} in year {m} and P<sub>{n}</sub> buys {tall(fv)} in year {n}. Sell one {m}-year bond and you can buy "
           f"P<sub>{m}</sub>/P<sub>{n}</sub> of the {n}-year bond for the same money. That ratio is the growth you lock in "
           f"from year {m} to year {n}.</p>")

    if form == "pris":
        pf = rund(f * 100, 2)
        fg = pf / 100
        Pn = P[m] / (1 + fg) ** k
        _godta(Pn, P[m] / rund((1 + fg) ** k, 3))
        q = (f"<p>A risk-free {m}-year ZCB with a face value of NOK {tall(fv)} trades at NOK {tall(P[m], 2)}. The annual "
             f"forward rate from the end of year {m} to the end of year {n} is {_pt(pf)}, with annual compounding.</p>"
             f"<p>What is the price of a {n}-year ZCB with the same face value?</p>")
        kand = [
            (P[m] / (1 + fg), f"Discounted one year only: {tall(P[m], 2)}/{_et(1 + fg)}. The bond matures {_fl(k)} after the "
                              f"{m}-year bond."),
            (fv / (1 + fg) ** k, f"The face value of {tall(fv)} is discounted over {_fl(k)}. That gives the value in "
                                 f"year {m}, not the price today."),
            (fv / (1 + fg) ** n, f"The forward rate is used for all {_fl(n)}. It only applies from year {m} to year "
                                 f"{n}."),
            (P[m] * (1 + fg) ** k, "The price is multiplied up. A longer ZCB pays later, so it must cost less."),
        ]
        ks = f"<sup>{k}</sup>"
        kort = (f"<p><b>NOK {tall(Pn, 3)}.</b> P<sub>{n}</sub> = P<sub>{m}</sub>/(1 + f<sub>{m},{n}</sub>){ks} = "
                f"{tall(P[m], 2)}/{_opp(1 + fg, k)}.</p>")
        full = (
            ide
            + f"<p><b>Step 1: write the link.</b> P<sub>{m}</sub>/P<sub>{n}</sub> = (1 + f<sub>{m},{n}</sub>){ks}. Turn it "
              f"around: P<sub>{n}</sub> = P<sub>{m}</sub>/(1 + f<sub>{m},{n}</sub>){ks}.</p>"
              f"<p><b>Step 2: put in the numbers.</b> {_opp(1 + fg, k)} = {tall((1 + fg) ** k, 6)} and "
              f"{tall(P[m], 2)}/{tall((1 + fg) ** k, 6)} = <b>{tall(Pn, 3)}</b>.</p>"
              f"<p><b>Read it as two discount steps.</b> The {n}-year ZCB pays {tall(fv)} in year {n}. The forward rate "
              f"brings that back to year {m} and the {m}-year price brings it back to today.</p>"
              f"<p><b>Check:</b> the longer bond must be cheaper than {tall(P[m], 2)}. It is.</p>"
              f"<p><b>Remember:</b> the {m}-year price already holds the discounting for the first "
              f"{'year' if m == 1 else _fl(m)}. The forward rate takes care of the rest.</p>")
        return _belop(r, q, Pn, kand, kort, full, d=3)

    lopetider = sorted({m, n} | set(r.sample([1, 2, 3, 4, 5], 4)))
    tabell = _pristabell([(t, P[t]) for t in lopetider], fv)
    if form == "laas":
        hvem = r.choice(LAANER)
        q = (f"<p>Risk-free ZCBs trade at these prices:</p>{tabell}"
             f"<p>{hvem} wants a loan that is paid out at the end of year {m} and repaid with interest at the end of year "
             f"{n}. Which annual interest rate, with annual compounding, can it lock in today?</p>")
    else:
        q = (f"<p>Risk-free ZCBs trade at these prices:</p>{tabell}"
             f"<p>Determine the {'one-year' if k == 1 else 'annual'} forward rate f<sub>{m},{n}</sub>, from the end of year "
             f"{m} to the end of year {n}. Use annual compounding.</p>")
    per_k = f"/{k}" if k > 1 else ""
    kand = [
        (yn, f"This is the {n}-year yield, ({tall(fv)}/{tall(P[n], 2)})<sup>1/{n}</sup> − 1. It starts today, not at the end "
             f"of year {m}."),
        ((P[m] - P[n]) / P[m] / k,
         f"The price drop is divided by the {m}-year price: ({tall(P[m], 2)} − {tall(P[n], 2)})/{tall(P[m], 2)}{per_k}. That "
         f"is a discount on the larger value. Interest is measured on the smaller one."),
        ((P[m] - P[n]) / fv / k,
         f"The price drop is measured against the face value: ({tall(P[m], 2)} − {tall(P[n], 2)})/{tall(fv)}{per_k}. A "
         f"growth rate compares two values of the same money, so divide one price by the other."),
        (tot ** (1 / n) - 1, f"The root is taken over {_fl(n)}. The forward period lasts {_fl(k)}." if k > 1 else
         "A root was taken at the end. The forward period is one year, so there is nothing to annualise."),
    ]
    if k > 1:
        kand += [
            (tot - 1, f"This is the total growth over {_fl(k)}: {tall(P[m], 2)}/{tall(P[n], 2)} − 1. The rate must be "
                      f"per year."),
            ((tot - 1) / k, f"The total growth is divided by {ORD[k]}. Interest on interest is lost, so take a root "
                            f"instead."),
        ]
    ym = (fv / P[m]) ** (1 / m) - 1
    kort = (f"<p><b>{pst(f, 3)}.</b> f<sub>{m},{n}</sub> = "
            + (f"({tall(P[m], 2)}/{tall(P[n], 2)}){rot}" if k > 1 else f"{tall(P[m], 2)}/{tall(P[n], 2)}")
            + " − 1. The short price goes on top.</p>")
    steg2 = (f"<p><b>Step 2: per year.</b> The period lasts {_fl(k)}, so {tall(tot, 6)}<sup>1/{k}</sup> − 1 = "
             f"<b>{pst(f, 3)}</b>.</p>" if k > 1 else
             f"<p><b>Step 2: per year.</b> The period is one year, so no root is needed: f<sub>{m},{n}</sub> = "
             f"<b>{pst(f, 3)}</b>.</p>")
    full = (
        ide
        + f"<p><b>Step 1: divide the prices.</b> P<sub>{m}</sub>/P<sub>{n}</sub> = {tall(P[m], 2)}/{tall(P[n], 2)} = "
          f"{tall(tot, 6)}. The short price is on top, since money grows from year {m} to year {n}.</p>"
        + steg2
        + f"<p><b>Check with yields.</b> y<sub>{m}</sub> = {pst(ym, 3)} and y<sub>{n}</sub> = {pst(yn, 3)}. The forward rate "
          f"lies {'above' if f > yn else 'below'} y<sub>{n}</sub>, as it must when the curve "
          f"{'rises' if yn > ym else 'falls'} from year {m} to year {n}.</p>"
          f"<p><b>Remember:</b> short price over long price, then the root over the years in between.</p>")
    return _rente(r, q, f, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-laan · Terminlån eller terminplassering med én betaling
# ---------------------------------------------------------------------------
@familie("kurve-laan", tema="kurve", antall=10, tittel="Forward loan or deposit with one payment",
         hjelp=hjelp3(
             "You lock in a loan or a deposit that starts later by trading two ZCBs today. No money changes hands "
             "today. You need one amount in that plan.",
             "Loan from year m to year n: buy m-year ZCBs with face value L and sell n-year ZCBs for the same money "
             "today. The repayment is X = L(1 + y<sub>n</sub>)<sup>n</sup>/(1 + y<sub>m</sub>)<sup>m</sup> = "
             "L × P<sub>m</sub>/P<sub>n</sub>. A deposit swaps buy and sell. Not on the formula sheet.",
             "<p><b>Step 1: timeline.</b> A bond you own pays you at maturity. A bond you have sold makes you pay at "
             "maturity. Match each date with the right bond.</p>"
             "<p><b>Step 2: value the known leg today.</b> Discount the known amount with the yield for its own "
             "maturity, or use the price of that bond.</p>"
             "<p><b>Step 3: make today zero.</b> The other leg must be worth the same today. Grow that value to its own "
             "maturity to find the face value.</p>"
             "<p><b>Watch out:</b> the two legs have the same market value today, not the same face value.</p>",
         ))
def _(r):
    _bland(r, "kurve-laan")
    form = _form(r, ["laan", "laan", "innskudd", "innskudd", "handel", "handel", "antall", "verdi", "maks"])
    fra_kurs = r.random() < 0.4
    m = r.choice([1, 2, 2, 3])
    k = r.choice([1, 2, 3]) if m < 3 else r.choice([1, 2])
    n = m + k
    ps = _kurve(r, 5)
    pm, pn = ps[m - 1], ps[n - 1]
    a, b = pm / 100, pn / 100
    laan = form != "innskudd" and not (form == "handel" and r.random() < 0.5)
    hvem = r.choice(LAANER if laan else SPARER)
    kjent = float(r.choice([1_500_000, 2_000_000, 2_500_000, 4_000_000, 5_000_000, 6_000_000, 8_000_000] if laan else
                           [400_000, 600_000, 750_000, 1_200_000, 3_000_000]))
    if fra_kurs:
        Pm, Pn = rund(1000 / (1 + a) ** m, 2), rund(1000 / (1 + b) ** n, 2)
        dm, dn = Pm / 1000, Pn / 1000
        gitt = (f"Risk-free ZCBs with a face value of NOK {tall(1000)} trade at NOK {tall(Pm, 2)} for {_fl(m)} and NOK "
                f"{tall(Pn, 2)} for {_fl(n)}.")
        til_m = f"× {tall(Pm, 2)}/{tall(1000)}"                 # beløp i år m → verdi i dag
        til_n = f"× {tall(Pn, 2)}/{tall(1000)}"
        fra_m = f"/{tall(Pm, 2)} × {tall(1000)}"                # verdi i dag → pålydende
        fra_n = f"/{tall(Pn, 2)} × {tall(1000)}"
        forhold = f"{tall(Pm, 2)}/{tall(Pn, 2)}"
    else:
        dm, dn = (1 + a) ** -m, (1 + b) ** -n
        gitt = f"Risk-free {m}-year ZCBs yield {_pt(pm)} and {n}-year ZCBs yield {_pt(pn)}, with annual compounding."
        til_m, til_n = f"/{_opp(1 + a, m)}", f"/{_opp(1 + b, n)}"
        fra_m, fra_n = f"× {_opp(1 + a, m)}", f"× {_opp(1 + b, n)}"
        forhold = f"{_opp(1 + b, n)}/{_opp(1 + a, m)}"
    if form == "maks":
        X = kjent
        V0 = X * dn
        L = V0 / dm
    else:
        L = kjent
        V0 = L * dm
        X = V0 / dn
    f = (X / L) ** (1 / k) - 1

    # Kontantstrømmene, med hele kroner som må summere
    tab = _tabell(["Trade today", "Today", f"Year {m}", f"Year {n}"], [
        [f"{'Buy' if laan else 'Sell'} {m}-year ZCBs", _bel(-V0 if laan else V0), _bel(L if laan else -L), "0"],
        [f"{'Sell' if laan else 'Buy'} {n}-year ZCBs", _bel(V0 if laan else -V0), "0", _bel(-X if laan else X)],
        ["Sum", "0", _bel(L if laan else -L), _bel(-X if laan else X)]])
    ide = ("<p><b>What you are building.</b> "
           + (f"You want money in at the end of year {m}, money out at the end of year {n} and nothing today. A bond you own "
              f"pays you at maturity, so you buy the {m}-year ZCB. A bond you have sold makes you pay at maturity, so you sell "
              f"the {n}-year ZCB." if laan else
              f"You pay money in at the end of year {m}, get it back with interest at the end of year {n} and want nothing to "
              f"happen today. A bond you have sold makes you pay at maturity, so you sell the {m}-year ZCB. A bond you own pays "
              f"you at maturity, so you buy the {n}-year ZCB.") + "</p>")
    slutt = (f"<p><b>Check:</b> {tall(X)}/{tall(L)} = {tall(X / L, 5)}"
             + (f" over {_fl(k)}, which is {pst(f, 3)} per year" if k > 1 else f", so the rate is {pst(f, 3)}")
             + f". That is the forward rate f<sub>{m},{n}</sub>, known today.</p>"
               f"<p><b>Remember:</b> same money today on both legs. The face values differ by the interest.</p>")

    if form in ("laan", "innskudd", "antall"):
        antall = form == "antall"
        svar = X / 1000 if antall else X
        if laan:
            handel = antall or r.random() < 0.5
            q = (f"<p>{hvem} needs {_nok(L)} at the end of year {m} and will repay at the end of year {n}. It wants to fix the "
                 f"terms today with ZCBs and no net cash flow today"
                 + (f", so it buys {m}-year ZCBs with a total face value of {_nok(L)} and sells {n}-year ZCBs" if handel else "")
                 + f". {gitt}</p>")
            if antall:
                q += (f"<p>How many {n}-year ZCBs"
                      + ("" if fra_kurs else f", each with a face value of NOK {tall(1000)},")
                      + " must it sell? Fractions of a bond are allowed.</p>")
            elif handel:
                q += f"<p>Which total face value of {n}-year ZCBs must it sell?</p>"
            else:
                q += f"<p>How much does it repay at the end of year {n}?</p>"
        else:
            q = (f"<p>{hvem} receives {_nok(L)} at the end of year {m} and wants to place it until the end of year {n}, at terms "
                 f"fixed today with ZCBs and no net cash flow today. {gitt}</p>"
                 + r.choice([f"<p>How much will it have at the end of year {n}?</p>",
                             f"<p>Which total face value of {n}-year ZCBs does it buy today?</p>"]))
        kand = [
            (L, "Same face value on both bonds. The longer bond is cheaper today, so the two trades would not cancel today "
                "and the plan would carry no interest."),
            (V0, f"This is what each of the two trades is worth today. The amount in year {n} is a face value, so interest up "
                 f"to year {n} is missing."),
            (L * dn / dm, f"The ratio is upside down, so the amount in year {n} ends below the amount in year {m}. That is "
                          f"negative interest."),
            (L / dn, f"The amount is grown from today to year {n}. The money only arrives at the end of year {m}, so it is "
                     f"worth less than {_nok(L)} today."),
        ]
        if not fra_kurs:
            kand.append((L * (1 + b) ** k, f"The {n}-year yield is used as the rate: {_opp(1 + b, k)}. That yield starts today. "
                                           f"The rate from year {m} to year {n} is a forward rate."))
        if k > 1:
            kand.append((L * (1 + f), f"Interest for one year only. The money is out for {_fl(k)}."))
        if antall:
            kand = [(v / 1000, t) for v, t in kand]
        svar_t = tall(svar, 3) if antall else _nok(svar)
        kort = (f"<p><b>{svar_t}{' bonds' if antall else ''}.</b> {tall(L)} × {forhold} = {_nok(X)}"
                + (f", divided by {tall(1000)} per bond" if antall else "") + ".</p>")
        full = (
            ide
            + f"<p><b>Step 1: the leg you know.</b> {'Buy' if laan else 'Sell'} {m}-year ZCBs with face value {tall(L)}. "
              f"They are worth {tall(L)} {til_m} = {tall(V0)} today.</p>".replace(f"{tall(L)} /", f"{tall(L)}/")
            + f"<p><b>Step 2: make today zero.</b> {'Sell' if laan else 'Buy'} {n}-year ZCBs for exactly {tall(V0)}.</p>"
              f"<p><b>Step 3: the amount in year {n}.</b> {tall(V0)} {fra_n} = <b>{tall(X)}</b>. That is the total face "
              f"value{' and the repayment' if laan else ' and the withdrawal'}.</p>".replace(f"{tall(V0)} /", f"{tall(V0)}/")
            + (f"<p><b>Step 4: number of bonds.</b> {tall(X)}/{tall(1000)} = <b>{tall(svar, 3)}</b>.</p>" if antall else "")
            + tab + slutt)
        if antall:
            alt = [R(tall(svar, 3), svar)] + [F(tall(v, 3), t, v) for v, t in _velg(r, svar, kand)]
            return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="bonds", rel=0.002))
        return _belop(r, q, svar, kand, kort, full)

    if form == "handel":
        ord_ = "borrow" if laan else "place"
        q = (f"<p>{hvem} wants to {ord_} {_nok(L)} at the end of year {m} and "
             + ("repay" if laan else "get the money back") + f" with interest at the end of year {n}. The terms are locked in "
             f"today with ZCBs, with no net cash flow today. {gitt}</p><p>Which trades give this {'loan' if laan else 'deposit'}? "
             f"All amounts are total face values.</p>")

        def handler(kjop, fv_kjop, selg, fv_selg):
            return f"Buy {kjop}-year ZCBs for {_nok(fv_kjop)}, sell {selg}-year ZCBs for {_nok(fv_selg)}"
        def par(xm, xn, riktig_vei=True):
            return handler(m, xm, n, xn) if laan == riktig_vei else handler(n, xn, m, xm)
        opp_ned = L * dn / dm
        ulike(L, X, opp_ned, rel=0.02)
        alt = [
            R(par(L, X)),
            F(par(L, X, False), f"This gives the opposite cash flows. A bond you buy pays you at maturity and a bond you sell makes "
                                f"you pay. Here you would {'pay' if laan else 'receive'} money in year {m}."),
            F(par(L, L), "Same face value on both bonds. The longer bond is cheaper today, so the two trades do not cancel today "
                         "and the plan carries no interest."),
            F(par(L, opp_ned), f"The ratio of the growth factors is upside down. The amount in year {n} is then smaller than the "
                               f"amount in year {m}, which means negative interest."),
        ]
        kort = (f"<p><b>{'Buy short, sell long' if laan else 'Sell short, buy long'}.</b> The {m}-year leg has face value "
                f"{tall(L)}. The {n}-year leg has {tall(L)} × {forhold} = {tall(X)}, so that both are worth {tall(V0)} "
                f"today.</p>")
        full = (
            ide
            + f"<p><b>Step 1: the leg you know.</b> The {m}-year ZCBs need face value {tall(L)}. They are worth {tall(L)} {til_m} = "
              f"{tall(V0)} today.</p>".replace(f"{tall(L)} /", f"{tall(L)}/")
            + f"<p><b>Step 2: make today zero.</b> The {n}-year ZCBs must be worth {tall(V0)} as well.</p>"
              f"<p><b>Step 3: their face value.</b> {tall(V0)} {fra_n} = <b>{tall(X)}</b>. That is the "
              f"{'repayment' if laan else 'withdrawal'} in year {n}.</p>".replace(f"{tall(V0)} /", f"{tall(V0)}/")
            + tab + slutt)
        return sporsmal(q, alt, kort, full)

    if form == "verdi":
        q = (f"<p>{hvem} locks in a loan of {_nok(L)} from the end of year {m} to the end of year {n}. It trades ZCBs so that the "
             f"net cash flow today is zero. {gitt}</p><p>For how much money does it sell {n}-year ZCBs today?</p>")
        kand = [
            (L, f"This is the amount it receives in year {m}. The trades happen today, so the amount must be discounted."),
            (L * dn, f"The loan amount is discounted from year {n}. It arrives at the end of year {m}."),
            (X, f"This is the face value it sells, the payment in year {n}. The buyer pays today's price for it."),
            (L * dn / dm, f"The amount is discounted from year {n} to year {m} only. That does not take it to today."),
        ]
        if m > 1 and not fra_kurs:
            kand.append((L / (1 + a), f"Discounted one year only. The {m}-year ZCB pays after {_fl(m)}."))
        kort = (f"<p><b>{_nok(V0)}.</b> The {m}-year ZCBs it buys cost {tall(L)} {til_m}. The sale must bring in the same "
                f"amount.</p>".replace(f"{tall(L)} /", f"{tall(L)}/"))
        full = (
            ide
            + f"<p><b>Step 1: the leg you know.</b> Buy {m}-year ZCBs with face value {tall(L)}. They cost {tall(L)} {til_m} = "
              f"{tall(V0)} today.</p>".replace(f"{tall(L)} /", f"{tall(L)}/")
            + f"<p><b>Step 2: make today zero.</b> The purchase must be paid by the sale, so the {n}-year ZCBs are sold for "
              f"<b>{tall(V0)}</b>. The {n}-year yield is not needed for this.</p>"
              f"<p><b>What it is needed for.</b> The buyer pays {tall(V0)} for a face value of {tall(V0)} {fra_n} = {tall(X)}. "
              f"That is the repayment in year {n}.</p>".replace(f"{tall(V0)} /", f"{tall(V0)}/")
            + tab + slutt)
        return _belop(r, q, V0, kand, kort, full)

    # maks: hvor mye kan lånes når tilbakebetalingen er kjent
    q = (f"<p>{hvem} can repay {_nok(X)}, interest included, at the end of year {n}. It wants to lock in today the largest loan "
         f"this can pay for, paid out at the end of year {m}, by trading ZCBs with no net cash flow today. {gitt}</p>"
         f"<p>How much can it borrow at the end of year {m}?</p>")
    kand = [
        (X, "Same amount in and out. The lender wants interest, so the loan must be smaller than the repayment."),
        (V0, f"This is what the repayment is worth today. The loan is paid out at the end of year {m}, so grow the value to "
             f"that date."),
        (X * dm / dn, "The ratio is upside down. A loan cannot be larger than a repayment that includes interest."),
        (X * dm, f"The repayment is discounted from year {m}. It comes at the end of year {n}."),
    ]
    if k > 1:
        kand.append((X / (1 + f), f"Discounted one year only. There are {_fl(k)} between the loan and the repayment."))
    if not fra_kurs:
        kand.append((X / (1 + b) ** k, f"The {n}-year yield is used as the loan rate. It starts today. The rate from year {m} to "
                                       f"year {n} is a forward rate."))
    kort = (f"<p><b>{_nok(L)}.</b> The repayment is worth {tall(X)} {til_n} = {tall(V0)} today. That buys {m}-year ZCBs with "
            f"face value {tall(V0)} {fra_m}.</p>".replace(f"{tall(X)} /", f"{tall(X)}/").replace(f"{tall(V0)} /", f"{tall(V0)}/"))
    full = (
        ide
        + f"<p><b>Step 1: the leg you know.</b> This time it is the repayment. Sell {n}-year ZCBs with face value {tall(X)}. "
          f"They bring in {tall(X)} {til_n} = {tall(V0)} today.</p>".replace(f"{tall(X)} /", f"{tall(X)}/")
        + f"<p><b>Step 2: make today zero.</b> Spend all of it on {m}-year ZCBs.</p>"
          f"<p><b>Step 3: the loan.</b> {tall(V0)} {fra_m} = <b>{tall(L)}</b> in face value, paid to you at the end of year "
          f"{m}.</p>".replace(f"{tall(V0)} /", f"{tall(V0)}/")
        + tab + slutt)
    return _belop(r, q, L, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-plan · Finansieringsplan med to eller tre betalinger
# ---------------------------------------------------------------------------
MØNSTER = {
    (1, 1, 1): "The three {b}s are equal.",
    (1, 2, 3): "The second {b} is twice the first and the third is three times the first.",
    (1, 2, 4): "Each {b} is twice the one before.",
    (1, 1): "The two {b}s are equal.",
    (1, 2): "The second {b} is twice the first.",
}


def _plan(r, bare_en=False):
    """En plan med lån eller innskudd i år m (eller i to år) og betalinger etter et mønster.
       Returnerer alt som trengs til teksten. X er første betaling, uavrundet."""
    laan = r.random() < 0.65
    ps = _kurve(r, 5, bare_opp=True)
    DF = {t: (1 + ps[t - 1] / 100) ** -t for t in range(1, 6)}
    to = not bare_en and laan and r.random() < 0.3
    if to:
        A, B = r.choice([(200_000, 300_000), (400_000, 600_000), (1_000_000, 500_000), (150_000, 250_000),
                         (2_000_000, 3_000_000), (500_000, 800_000)])
        inn = {1: float(A), 2: float(B)}
        aar, k = [3, 4, 5], r.choice([(1, 1, 1), (1, 2, 3)])
    else:
        m = r.choice([1, 2])
        L = r.choice([300_000, 500_000, 800_000, 1_000_000, 2_000_000, 4_000_000, 6_000_000] if laan else
                     [250_000, 400_000, 600_000, 900_000, 1_500_000])
        inn = {m: float(L)}
        k = r.choice([(1, 1, 1), (1, 1, 1), (1, 2, 3), (1, 2, 3), (1, 2, 4), (1, 2, 4), (1, 1)])
        aar = [m + 1 + i for i in range(len(k))]
        if len(k) == 3 and m == 1 and r.random() < 0.4:
            aar = [3, 4, 5]
    V0 = sum(b * DF[t] for t, b in inn.items())
    S = sum(kj * DF[t] for kj, t in zip(k, aar))
    return dict(laan=laan, ps=ps, DF=DF, inn=inn, aar=aar, k=k, V0=V0, S=S, X=V0 / S,
                hvem=r.choice(LAANER if laan else SPARER))


def _aarliste(aar):
    return f"{aar[0]} and {aar[1]}" if len(aar) == 2 else f"{aar[0]}, {aar[1]} and {aar[2]}"


def _gange(k, t="X"):
    return t if k == 1 else f"{k}{t}"


@familie("kurve-plan", tema="kurve", antall=10, tittel="Financing plan with several repayments",
         hjelp=hjelp3(
             "You design a loan or a deposit with several payments from ZCBs traded today. The payments follow a pattern, "
             "so there is only one unknown.",
             "No cash flow today: the value today of what you receive equals the value today of what you pay. "
             "L/(1 + y<sub>m</sub>)<sup>m</sup> = Σ k<sub>t</sub>X/(1 + y<sub>t</sub>)<sup>t</sup>, where k<sub>t</sub> is the "
             "pattern, such as 1, 2 and 3. Every date uses its own yield. Not on the formula sheet.",
             "<p><b>Step 1: timeline.</b> Put every amount on its date. Write all the unknown payments as multiples of the "
             "first one, X.</p>"
             "<p><b>Step 2: value today.</b> Discount each date with its own yield and its own number of years.</p>"
             "<p><b>Step 3: one equation.</b> Set the two sides equal and solve for X. Then find the amount you were asked "
             "for.</p>"
             "<p><b>Watch out:</b> the loan arrives in the future too, so it must also be discounted to today.</p>",
         ))
def _(r):
    _bland(r, "kurve-plan")
    p = _plan(r)
    laan, ps, DF, inn, aar, k, V0, S, X, hvem = (p[x] for x in ("laan", "ps", "DF", "inn", "aar", "k", "V0", "S", "X", "hvem"))
    sum_inn = sum(inn.values())
    i = 0 if k[0] == k[-1] else r.choice([0, 0, len(k) - 1, 1])
    svar = k[i] * X
    _godta(svar, k[i] * sum(b * rund(DF[t], 3) for t, b in inn.items()) / sum(kj * rund(DF[t], 3) for kj, t in zip(k, aar)))
    lik = k[0] == k[-1]
    bet, ln = ("repayment", "loan") if laan else ("withdrawal", "deposit")
    mt = MØNSTER[k].format(b=bet)
    innt = " and ".join(f"{_nok(b)} at the end of year {t}" for t, b in inn.items())
    q = (f"<p>Risk-free ZCBs trade at these yields, with annual compounding:</p>{_kurvetabell(ps, excel=True)}"
         + (f"<p>{hvem} will borrow {innt} and repay at the end of years {_aarliste(aar)}. {mt}" if laan else
            f"<p>{hvem} will deposit {innt} and empty the account with withdrawals at the end of years {_aarliste(aar)}. {mt}")
         + " The plan is locked in today by trading ZCBs, with no net cash flow today.</p>")
    navn = ["first", "second", "last"] if len(k) == 3 else ["first", "last"]
    pal = not lik and r.random() < 0.4
    if lik:
        q += f"<p>How large is each {bet}?</p>"
    elif pal:
        q += (f"<p>Which total face value of {aar[i]}-year ZCBs does it {'sell' if laan else 'buy'} today?</p>")
    else:
        q += f"<p>How large is the {navn[i]} {bet}?</p>"

    # Feller
    kk = k[i]
    m0 = min(inn)
    brok = f"{kk}/{sum(k)}"
    kand = [
        (sum_inn * kk / S, f"The {ln} goes into the equation with its full amount, as if the money moved today. It moves at the end "
                           f"of year{f' {m0}' if len(inn) == 1 else 's 1 and 2'}, so it must be discounted as well."),
        (sum_inn * kk / sum(k), f"This is {tall(sum_inn)} × {brok}, a plan without interest."),
        (sum_inn * kk / sum(kj * (1 + ps[t - m0 - 1] / 100) ** -(t - m0) for kj, t in zip(k, aar)) if len(inn) == 1 else None,
         f"The {bet}s are discounted to year {m0} with today's yields for 1, 2 and 3 years. Those yields apply from today, not from "
         f"year {m0}." if aar[0] == m0 + 1 and len(k) == 3 else
         f"The {bet}s are discounted to year {m0} with the yields for the years left after that date. Today's yields apply from "
         f"today, not from year {m0}."),
        (sum_inn * kk / sum(kj * (1 + ps[t - 1] / 100) ** -(t - m0) for kj, t in zip(k, aar)) if len(inn) == 1 else None,
         f"Each {bet} is discounted with the right yield, but only for the years after year {m0}. A yield for t years needs all t "
         f"years from today."),
    ]
    if not lik:
        kand += [
            (V0 / sum(DF[t] for t in aar), f"The {bet}s are set equal. The plan says that they grow."),
            (X * k[-1 if i == 0 else 0], f"This is another {bet} in the plan. Read which date the question asks about."),
        ]
    if len(inn) > 1:
        kand += [
            (inn[1] * DF[1] * kk / S, "Only the money borrowed in year 1 is counted. The amount in year 2 must be repaid as well."),
        ]
    kand = [x for x in kand if x[0] is not None]

    # Kontroll: tallene som vises, må summere
    rader = []
    for t, b in inn.items():
        rader.append((("Buy" if laan else "Sell") + f" {t}-year ZCBs", b, (-1 if laan else 1) * b * DF[t]))
    for kj, t in zip(k, aar):
        rader.append((("Sell" if laan else "Buy") + f" {t}-year ZCBs", kj * X, (1 if laan else -1) * kj * X * DF[t]))
    if sum(rund(x[2]) for x in rader) != 0:
        raise Avvis("de avrundede kontantstrømmene summerer ikke til null")
    S6 = rund(sum(kj * rund(DF[t], 6) for kj, t in zip(k, aar)), 6)
    if S6 != rund(S, 6):
        raise Avvis("diskonteringsfaktorene som vises, summerer ikke")
    tab = _tabell(["Trade today", "Face value", "Cash today"],
                  [[a, tall(b), _bel(c)] for a, b, c in rader] + [["Sum", "", "0"]])
    ledd = " + ".join((f"{kj} × " if kj > 1 else "") + tall(DF[t], 6) for kj, t in zip(k, aar))
    venstre = " + ".join(f"{tall(b)}/{_opp(1 + ps[t - 1] / 100, t)}" for t, b in inn.items())
    hoyre = " + ".join(f"{_gange(kj)}/{_opp(1 + ps[t - 1] / 100, t)}" for kj, t in zip(k, aar))
    kort = (f"<p><b>{_nok(svar)}.</b> {venstre} = {hoyre}. "
            + (f"X = {tall(V0)}/{tall(S, 6)}" + ("" if kk == 1 else f" = {tall(X)} and the answer is {kk}X") + ".</p>"))
    full = (
        f"<p><b>The idea.</b> "
        + (f"Buy ZCBs that mature when you need the money. Sell ZCBs that mature on the repayment dates." if laan else
           f"Sell ZCBs that mature when you pay the deposit in. Buy ZCBs that mature on the withdrawal dates.")
        + " If the sales bring in exactly what the purchases cost, nothing is paid today and every later amount is fixed.</p>"
        f"<p><b>Step 1: value today of the {ln}.</b> {venstre} = {tall(V0)}.</p>"
        f"<p><b>Step 2: value today of the {bet}s.</b> Call the first one X. The pattern gives "
        f"{', '.join(_gange(kj) for kj in k[:-1])} and {_gange(k[-1])}. ".replace("X, X and X", "X three times").replace("X and X.", "X twice.")
        + f"One krone in years {_aarliste(aar)} is worth "
        + (f"{tall(DF[aar[0]], 6)} and {tall(DF[aar[1]], 6)}" if len(aar) == 2 else
           f"{tall(DF[aar[0]], 6)}, {tall(DF[aar[1]], 6)} and {tall(DF[aar[2]], 6)}")
        + f" today. The {bet}s are worth X × ({ledd}) = X × {tall(S, 6)}.</p>"
        f"<p><b>Step 3: solve.</b> X = {tall(V0)}/{tall(S, 6)} = "
        + (f"<b>{tall(X)}</b>." if kk == 1 else f"{tall(X)}. The one asked for is {kk}X = <b>{tall(svar)}</b>.")
        + f"</p>{tab}"
        f"<p><b>Check:</b> the last column sums to zero, so the plan costs nothing today. The {bet}s add up to "
        f"{tall(sum(k) * X)}. That is more than {tall(sum_inn)} and the difference is the interest.</p>"
        f"<p><b>Remember:</b> everything to today, each date with its own yield, then one equation in X.</p>")
    return _belop(r, q, svar, kand, kort, full, fast=1)


# ---------------------------------------------------------------------------
# kurve-overunder · Ligger den implisitte renten over eller under x %?
# ---------------------------------------------------------------------------
@familie("kurve-overunder", tema="kurve", antall=10, tittel="Implicit rate: above or below x%?",
         hjelp=hjelp3(
             "A loan with several repayments has one implicit rate. The exam asks whether it is above or below a given rate, "
             "without asking you to find it.",
             "The implicit rate r solves L = Σ X<sub>t</sub>/(1 + r)<sup>t−m</sup>, where the loan L is paid out at the end of "
             "year m. Discount the payments at the test rate instead. A higher discount rate gives a lower value. Not on the "
             "formula sheet.",
             "<p><b>Step 1: move to the loan date.</b> Count the years from the date the loan is paid out, not from today.</p>"
             "<p><b>Step 2: discount at the test rate.</b> Every payment gets the same rate here, since the implicit rate is one "
             "number for the whole plan.</p>"
             "<p><b>Step 3: compare with the loan.</b> If the value misses the loan, ask which way the rate must move to close "
             "the gap.</p>"
             "<p><b>Watch out:</b> no forward rate gives the answer directly. The payments cover periods of different "
             "length.</p>",
         ))
def _(r):
    _bland(r, "kurve-overunder")
    form = _form(r, ["dom", "dom", "dom", "verdi", "verdi"])
    p = _plan(r, bare_en=True)
    laan, ps, inn, aar, k, hvem = (p[x] for x in ("laan", "ps", "inn", "aar", "k", "hvem"))
    if len(k) != 3:
        raise Avvis("tre betalinger her")
    (m, L), = inn.items()
    bel = [rund(kj * rund(p["X"])) for kj in k]                      # betalingene slik oppgaven oppgir dem
    strom = [L] + [0.0] * (aar[-1] - m)
    for t, b in zip(aar, bel):
        strom[t - m] -= b
    ekte = internrente(strom, 0.0001, 0.5)
    n = aar[-1]
    fmn = ((1 + ps[n - 1] / 100) ** n / (1 + ps[m - 1] / 100) ** m) ** (1 / (n - m)) - 1
    if r.random() < 0.35:
        x = rund(fmn, 5)                                            # slik høsten 2026 spør: mot f_{m,n}
        xt = pst(x, 3)
        test = f"f<sub>{m},{n}</sub>, the annual forward rate from year {m} to year {n}, which is {xt}"
    else:
        x = rund(ekte + r.choice([-0.008, -0.006, -0.004, 0.004, 0.006, 0.008]), 3)
        x = rund(x * 200) / 200 if r.random() < 0.5 else x          # ofte en rund rente som 4.0% eller 3.5%
        xt = _pt(round(x * 100, 1))
        test = xt
    if not 0.002 <= abs(x - ekte) <= 0.012:
        raise Avvis("prøverenten ligger for nær eller for langt fra den implisitte renten")
    ver = lambda skift=0: sum(b / (1 + x) ** (t - m + skift) for t, b in zip(aar, bel))
    V = ver()
    if abs(V / L - 1) < 0.003:
        raise Avvis("verdien ligger for nær lånet til at dommen er tydelig")
    bet, ln = ("repayment", "loan") if laan else ("withdrawal", "deposit")
    under = V < L
    dom = lambda v: "Lower" if v < L else "Higher"
    fra_idag, forskjovet = ver(m), ver(-1)

    if k[0] == k[-1]:
        betalinger = f"The {bet}s are {_nok(bel[0])} at the end of each of the years {_aarliste(aar)}."
    else:
        betalinger = (f"The {bet}s are {_nok(bel[0])} at the end of year {aar[0]}, {_nok(bel[1])} at the end of year {aar[1]} and "
                      f"{_nok(bel[2])} at the end of year {aar[2]}.")
    naar = f"{'paid out' if laan else 'made'} at the end of year {m}"
    q0 = f"<p>{hvem} has locked in a forward {ln} of {_nok(L)}, {naar}. {betalinger}</p>"
    ledd = " + ".join(f"{tall(b)}/{_opp(1 + x, t - m)}" for t, b in zip(aar, bel))
    pv = [b / (1 + x) ** (t - m) for t, b in zip(aar, bel)]
    if sum(rund(v) for v in pv) != rund(V):
        raise Avvis("de avrundede nåverdiene summerer ikke")
    kort_v = (f"<p><b>{{svar}}</b> At {xt} the {bet}s are worth {ledd} = {tall(V)} in year {m}. That is "
              f"{'less' if under else 'more'} than {tall(L)}, so the implicit rate is {'below' if under else 'above'} {xt}.</p>")
    full = (
        f"<p><b>What the implicit rate is.</b> It is the one rate that makes the {bet}s worth exactly the {ln} on the day the "
        f"{ln} is {'paid out' if laan else 'made'}. You do not have to find it. Try the given rate and see on which side of "
        f"{tall(L)} you land.</p>"
        f"<p><b>Step 1: count from year {m}.</b> The {bet}s come {', '.join(str(t - m) for t in aar[:-1])} and {aar[-1] - m} years "
        f"after the {ln}.</p>"
        f"<p><b>Step 2: discount at {xt}.</b> {ledd} = {' + '.join(tall(v) for v in pv)} = <b>{tall(V)}</b>.</p>"
        f"<p><b>Step 3: compare.</b> {tall(V)} is {'less' if under else 'more'} than {tall(L)}. "
        + (f"To lift the value to {tall(L)} you must discount less hard, so the implicit rate is <b>lower than {xt}</b>."
           if under else
           f"To bring the value down to {tall(L)} you must discount harder, so the implicit rate is <b>higher than {xt}</b>.")
        + f"</p><p><b>Check:</b> solving the equation, for example with Goal Seek, gives {pst(ekte, 3)}. You do not need it "
          f"here. {'It also differs from ' + f'f<sub>{m},{n}</sub>, since that rate is for one single payment in year {n}.' if x == rund(fmn, 5) else 'The rate is a mix of several forward rates, one for each period.'}</p>"
          f"<p><b>Remember:</b> worth less than the {ln} at the test rate means a lower rate. Worth more means a higher "
          f"rate.</p>")

    if form == "verdi":
        q = (q0 + f"<p>You want to know if the implicit annual rate of the {ln} is above or below {test}. What are the three "
             f"{bet}s worth at the end of year {m}, discounted at {xt}?</p>")
        kand = [
            (fra_idag, f"The years are counted from today: exponents {_aarliste(aar)}. The implicit rate runs from the end of year "
                       f"{m}."),
            (forskjovet, f"Every exponent is one too low. The first {bet} comes {_fl(aar[0] - m)} after the {ln}."),
            (sum(bel), f"The {bet}s are added without discounting."),
            (sum(bel) / (1 + x) ** (n - m), f"All three {bet}s are discounted as if they came in year {n}."),
            (sum(bel) / (1 + x), "The whole sum is discounted for one year only."),
        ]
        return _belop(r, q, V, kand, kort_v.replace("{svar}", _nok(V) + "."), full, fast=1)

    q = (q0 + f"<p>Without finding the implicit annual rate of this {ln}, decide whether it is higher or lower than {test}.</p>")

    def alt_t(d, v):
        return (f"{d} than {xt}: at {xt} the {bet}s are worth {_nok(v)} in year {m}, {'less' if v < L else 'more'} than the {ln}")
    motsatt = "Higher" if under else "Lower"
    alt = [
        R(alt_t(dom(V), V)),
        F(alt_t(motsatt, V), f"The direction is turned around. Raising the discount rate makes the {bet}s worth less and lowering it "
                             f"makes them worth more. Which way closes the gap to the {ln}?"),
        F(alt_t(dom(fra_idag), fra_idag), f"The {bet}s are discounted to today, with exponents {_aarliste(aar)}. The {ln} is "
                                          f"{'paid out' if laan else 'made'} in year {m}, so the values must be compared on that "
                                          f"date."),
        F(alt_t(dom(forskjovet), forskjovet), f"Every exponent is one too low. The first {bet} comes {_fl(aar[0] - m)} after the "
                                              f"{ln} and must be discounted for that time."),
    ]
    ulike(V, fra_idag, forskjovet, rel=0.015)
    return sporsmal(q, alt, kort_v.replace("{svar}", ("Lower" if under else "Higher") + f" than {xt}."), full)


# ---------------------------------------------------------------------------
# kurve-implisitt · Implisitt rente med to betalinger (andregradslikning)
# ---------------------------------------------------------------------------
@familie("kurve-implisitt", tema="kurve", antall=8, tittel="Implicit rate with two repayments",
         hjelp=hjelp3(
             "With only two repayments you can find the implicit rate of a forward loan exactly, by pen. It is one rate that "
             "prices both repayments.",
             "L = X<sub>1</sub>/(1 + r) + X<sub>2</sub>/(1 + r)<sup>2</sup>. With q = 1 + r this is Lq<sup>2</sup> − "
             "X<sub>1</sub>q − X<sub>2</sub> = 0, so q = [X<sub>1</sub> + √(X<sub>1</sub><sup>2</sup> + 4LX<sub>2</sub>)]/(2L). "
             "Not on the formula sheet.",
             "<p><b>Step 1: timeline.</b> Count the years from the date the loan is paid out. That date is time zero for the "
             "rate.</p>"
             "<p><b>Step 2: the equation.</b> Set the loan equal to the discounted repayments. Replace one plus the rate by q and "
             "multiply through by q squared.</p>"
             "<p><b>Step 3: solve.</b> Use the quadratic formula and keep the positive root. Subtract one.</p>"
             "<p><b>Watch out:</b> dividing the total interest by the number of years is wrong, since part of the loan is paid "
             "back early.</p>",
         ))
def _(r):
    _bland(r, "kurve-implisitt")
    laan = r.random() < 0.65
    hvem = r.choice(LAANER if laan else SPARER)
    m = r.choice([1, 2, 3])
    ps = _kurve(r, 5, bare_opp=True)
    k = r.choice([(1, 1), (1, 1), (1, 2), (2, 1), (1, 3)])
    L = float(r.choice([200, 300, 400, 500, 600, 800])) * 1000
    dt = lambda t: (1 + ps[t - 1] / 100) ** -t
    X = L * dt(m) / (k[0] * dt(m + 1) + k[1] * dt(m + 2))
    x1, x2 = (rund(kj * X / 100) * 100 for kj in k)                  # hele hundrelapper
    rot = sqrt(x1 ** 2 + 4 * L * x2)
    f = (x1 + rot) / (2 * L) - 1
    if not 0.015 < f < 0.085:
        raise Avvis("urimelig rente")
    # to desimaler på roten i tusen kroner skal holde
    l_, a_, b_ = L / 1000, x1 / 1000, x2 / 1000
    _godta(f, (a_ + rund(rot / 1000, 2)) / (2 * l_) - 1, abs_=0.00051)
    bet, ln = ("repay", "loan") if laan else ("withdraw", "deposit")
    tot = (x1 + x2) / L - 1
    idag = internrente([-L] + [0.0] * m + [x1, x2], 0.0001, 0.5)
    q = ((f"<p>{hvem} has locked in a loan with ZCBs. It receives {_nok(L)} at the end of year {m}. " if laan else
          f"<p>{hvem} has locked in a deposit with ZCBs. It pays in {_nok(L)} at the end of year {m}. ")
         + (f"It {bet}s {_nok(x1)} at the end of each of the years {m + 1} and {m + 2}" if x1 == x2 else
            f"It {bet}s {_nok(x1)} at the end of year {m + 1} and {_nok(x2)} at the end of year {m + 2}")
         + (".</p>" if laan else ", which empties the account.</p>")
         + f"<p>What is the implicit annual interest rate of this {ln}?</p>")
    kand = [
        (tot, f"This is the total interest over the whole {ln}, ({tall(x1)} + {tall(x2)})/{tall(L)} − 1. The question asks for a "
              f"rate per year."),
        (tot / 2, f"The total interest is divided by two years. Part of the {ln} is paid back after one year, so less money is "
                  f"outstanding in the second year."),
        (idag, f"The years are counted from today, with exponents {m + 1} and {m + 2}. The {ln} starts at the end of year {m}, so the "
               f"payments come one and two years later."),
    ]
    if x1 != x2:
        kand.append(((x2 + sqrt(x2 ** 2 + 4 * L * x1)) / (2 * L) - 1,
                     f"The two payments are swapped: {tall(x2)} is placed in year {m + 1} and {tall(x1)} in year {m + 2}."))
    kort = (f"<p><b>{pst(f, 3)}.</b> In thousands: {_et(l_, 0)}q<sup>2</sup> − {_et(a_, 1)}q − {_et(b_, 1)} = 0, so q = "
            f"[{_et(a_, 1)} + √({_et(a_, 1)}<sup>2</sup> + 4 × {_et(l_, 0)} × {_et(b_, 1)})]/{_et(2 * l_, 0)} = "
            f"{tall(1 + f, 5)}.</p>")
    full = (
        f"<p><b>What the implicit rate is.</b> The {ln} has two payments on different dates, so no single forward rate describes it. "
        f"The implicit rate is the one rate that makes the payments worth exactly {tall(L)} at the end of year {m}.</p>"
        f"<p><b>Step 1: the equation.</b> Year {m} is time zero, so the payments come after one and two years. In thousands of NOK: "
        f"{_et(l_, 0)} = {_et(a_, 1)}/(1 + r) + {_et(b_, 1)}/(1 + r)<sup>2</sup>.</p>"
        f"<p><b>Step 2: make it a quadratic.</b> With q = 1 + r: {_et(l_, 0)}q<sup>2</sup> − {_et(a_, 1)}q − {_et(b_, 1)} = 0.</p>"
        f"<p><b>Step 3: solve.</b> The number under the root is {_et(a_, 1)}<sup>2</sup> + 4 × {_et(l_, 0)} × {_et(b_, 1)} = "
        f"{tall(rot ** 2 / 1e6, 2)} and its root is {tall(rot / 1000, 4)}. Then q = ({_et(a_, 1)} + {tall(rot / 1000, 4)})/"
        f"{_et(2 * l_, 0)} = {tall(1 + f, 5)}, so r = <b>{pst(f, 3)}</b>.</p>"
        f"<p><b>Check:</b> the {ln} grows to {_et(l_, 0)} × {tall(1 + f, 5)} = {tall(l_ * (1 + f), 3)} after one year. Take off "
        f"{_et(a_, 1)} and {tall(l_ * (1 + f) - a_, 3)} is left. That grows to {tall((l_ * (1 + f) - a_) * (1 + f), 1)} in the second "
        f"year, the last payment.</p>"
        f"<p><b>Remember:</b> count years from the {ln} date and use the quadratic formula. It is the same trick as the YTM of a "
        f"two-year bond.</p>")
    return _rente(r, q, f, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-posisjon · Verdien av terminposisjonen etter at rentene har flyttet seg
# ---------------------------------------------------------------------------
@familie("kurve-posisjon", tema="kurve", antall=8, tittel="Value of a forward position after yields move",
         hjelp=hjelp3(
             "A forward loan costs nothing on day one. Once yields move, the two bonds change in value by different amounts and "
             "the position is worth something.",
             "Value = Σ FV/(1 + new yield)<sup>years left</sup>, plus for the bonds you own and minus for the bonds you have sold. "
             "The borrower owns the short bond and has sold the long one. Not on the formula sheet.",
             "<p><b>Step 1: list the two legs.</b> Who owns which bond? The face values are fixed from day one.</p>"
             "<p><b>Step 2: price each leg now.</b> Use the new yield and the number of years left today. If a year has passed, each "
             "bond is one year shorter.</p>"
             "<p><b>Step 3: own minus owe.</b> Add the bond you own and subtract the bond you have sold.</p>"
             "<p><b>Watch out:</b> the answer is a small difference between two large amounts. Keep all the decimals until the "
             "end.</p>",
         ))
def _(r):
    _bland(r, "kurve-posisjon")
    form = _form(r, ["straks", "straks", "aar", "aar"])
    laan = r.random() < 0.65
    hvem = r.choice(LAANER if laan else SPARER)
    m = r.choice([1, 2, 3]) if form == "straks" else r.choice([2, 3])
    n = m + r.choice([1, 2, 3])
    if n > 5:
        raise Avvis("for lang løpetid")
    ps = _kurve(r, 5, bare_opp=True)
    L = float(r.choice([2, 3, 4, 5, 8, 10])) * 1_000_000
    X = rund(L * (1 + ps[n - 1] / 100) ** n / (1 + ps[m - 1] / 100) ** m)
    skift = r.choice([-1.0, -0.5, -0.4, 0.3, 0.4, 0.5, 0.8, 1.0])
    if form == "straks":
        mm, nn = m, n
        ny_m, ny_n = round(ps[m - 1] + skift, 1), round(ps[n - 1] + skift, 1)
    else:
        mm, nn = m - 1, n - 1
        ny_m, ny_n = round(ps[mm - 1] + skift, 1), round(ps[nn - 1] + skift, 1)
    if min(ny_m, ny_n) < 0.5:
        raise Avvis("for lav rente")
    vm, vn = L / (1 + ny_m / 100) ** mm, X / (1 + ny_n / 100) ** nn
    fortegn = 1 if laan else -1
    V = fortegn * (vm - vn)
    if abs(V) < 0.002 * L:
        raise Avvis("for liten verdi til å regne på")
    if rund(vm) - rund(vn) != rund(fortegn * V):
        raise Avvis("de avrundede verdiene summerer ikke")
    # hele kroner i mellomregningen skal holde
    _godta(V, fortegn * (rund(vm) - rund(vn)), rel=0.01)

    eier, skylder = (m, n) if laan else (n, m)
    fv_e, fv_s = (L, X) if laan else (X, L)
    q = (f"<p>{hvem} has locked in a forward {'loan' if laan else 'deposit'} at zero cost. It bought {eier}-year ZCBs with a face "
         f"value of {_nok(fv_e)} and sold {skylder}-year ZCBs with a face value of {_nok(fv_s)}. The {m}-year yield was "
         f"{_pt(ps[m - 1])} and the {n}-year yield was {_pt(ps[n - 1])}, with annual compounding.</p>")
    if form == "straks":
        q += (f"<p>Right after the trades, all yields {'rise' if skift > 0 else 'fall'} by {_et(abs(skift), 1)} percentage points. What "
              f"is the position worth to {hvem} now? Give a loss as a negative number.</p>")
    else:
        q += (f"<p>One year later, {mm}-year ZCBs yield {_pt(ny_m)} and {nn}-year ZCBs yield {_pt(ny_n)}. What is the "
              f"position worth to {hvem} then? Give a loss as a negative number.</p>")

    kand = [
        (-V, f"The signs of the two legs are swapped. {hvem} owns the {eier}-year bond and owes the {skylder}-year bond."),
        (0.0, "The position was worth zero at the old yields. The two bonds have different maturities, so new yields do not move "
              "them by the same amount."),
        (fortegn * (L * (1 + ny_n / 100) ** nn / (1 + ny_m / 100) ** mm - X),
         f"The amounts are compared in year {n}. That gives the gain in money received then, not what the position is worth now."),
    ]
    if form == "straks":
        gm = L / (1 + ps[m - 1] / 100) ** m
        kand += [
            (fortegn * (gm - vn), f"Only the {n}-year bond is repriced. The {m}-year bond is kept at its old yield of "
                                  f"{_pt(ps[m - 1])}, but all yields moved."),
        ]
    else:
        kand += [
            (fortegn * (L / (1 + ny_m / 100) ** m - X / (1 + ny_n / 100) ** n),
             f"The bonds are still priced with {_fl(m)} and {_fl(n)} left. One year has passed, so each is one year shorter."),
            (fortegn * (L / (1 + ps[m - 1] / 100) ** mm - X / (1 + ps[n - 1] / 100) ** nn),
             "The time left is right, but the old yields are used. The position is priced at the yields that apply on that day."),
        ]
    kand = [(v, t) for v, t in kand if v == 0 or abs(v) > 0.05 * abs(V)]       # «NOK −67» lærer ingen noe
    kort = (f"<p><b>{_nok(V, 0)}.</b> The {m}-year bonds are worth {tall(L)}/{_opp(1 + ny_m / 100, mm)} = {tall(vm)} and the "
            f"{n}-year bonds {tall(X)}/{_opp(1 + ny_n / 100, nn)} = {tall(vn)}. {hvem} owns the "
            f"{'first' if laan else 'second'} and owes the {'second' if laan else 'first'}.</p>")
    full = (
        f"<p><b>Why a free position gets a value.</b> On day one both legs were worth the same, so the net was zero. The face values "
        f"are fixed, but the prices are not. When yields change, the longer bond moves more than the shorter one and the two no "
        f"longer cancel.</p>"
        f"<p><b>Step 1: the legs.</b> {hvem} owns {eier}-year ZCBs with face value {tall(fv_e)} and owes {skylder}-year ZCBs with face "
        f"value {tall(fv_s)}.</p>"
        + (f"<p><b>Step 2: reprice at the new yields.</b> The yields are now {_pt(ny_m)} and {_pt(ny_n)}. " if form == "straks" else
           f"<p><b>Step 2: reprice with one year less.</b> The bonds now have {_fl(mm)} and {_fl(nn)} left. ")
        + f"{tall(L)}/{_opp(1 + ny_m / 100, mm)} = {tall(vm)} and {tall(X)}/{_opp(1 + ny_n / 100, nn)} = {tall(vn)}.</p>"
          f"<p><b>Step 3: own minus owe.</b> {tall(vm if laan else vn)} − {tall(vn if laan else vm)} = <b>{tall(V)}</b>.</p>"
        + (f"<p><b>Check the sign:</b> yields went {'up' if skift > 0 else 'down'}. "
           + ("A borrower who locked in the old rate " if laan else "A depositor who locked in the old rate ")
           + ("is better off when new loans cost more" if laan and skift > 0 else
              "is worse off when new loans cost less" if laan else
              "is worse off when new deposits pay more" if skift > 0 else
              "is better off when new deposits pay less")
           + f". So the value must be {'positive' if V > 0 else 'negative'}.</p>" if form == "straks" else
           f"<p><b>Check the sign:</b> the market forward rate for the same period is now "
           f"{pst(((1 + ny_n / 100) ** nn / (1 + ny_m / 100) ** mm) ** (1 / (n - m)) - 1, 3)} and {hvem} locked in "
           f"{pst((X / L) ** (1 / (n - m)) - 1, 3)}. "
           + (f"{'Borrowing below' if V > 0 else 'Borrowing above'} the market rate is a {'gain' if V > 0 else 'loss'}." if laan else
              f"{'A deposit above' if V > 0 else 'A deposit below'} the market rate is a {'gain' if V > 0 else 'loss'}.") + "</p>")
        + "<p><b>Remember:</b> new yields, years left today and own minus owe.</p>")
    return _belop(r, q, V, kand, kort, full, rel=0.01, d=0)


# ---------------------------------------------------------------------------
# kurve-stille · Ettårig avkastning når kurven står stille eller skifter
# ---------------------------------------------------------------------------
@familie("kurve-stille", tema="kurve", antall=8, tittel="One-year return when the curve stays or shifts",
         hjelp=hjelp3(
             "You buy a bond with several years left and sell it after one year. You are told what the yield curve looks like "
             "then and need your return.",
             "HPR = (P<sub>1</sub> + C)/P<sub>0</sub> − 1. P<sub>0</sub> uses today's curve and all the years. P<sub>1</sub> uses "
             "next year's curve and one year less. If the curve is unchanged, an n-year ZCB is sold at y<sub>n−1</sub>. The sheet "
             "has HPR for a stock, with a dividend where the coupon stands.",
             "<p><b>Step 1: price today.</b> Discount every payment with the yield for its own maturity.</p>"
             "<p><b>Step 2: price in one year.</b> Every payment is one year closer. Give each one the yield that next year's curve "
             "has for the time left.</p>"
             "<p><b>Step 3: the return.</b> Add the coupon you have received, divide by the price you paid and subtract one.</p>"
             "<p><b>Watch out:</b> an unchanged curve does not mean an unchanged yield on your bond. The bond gets shorter and "
             "moves to another point on the curve.</p>",
         ))
def _(r):
    _bland(r, "kurve-stille")
    form = _form(r, ["null", "null", "nullskift", "nullskift", "kupong", "kupong", "kupong"])
    ps = _kurve(r, 5)
    y = {t: ps[t - 1] / 100 for t in range(1, 6)}
    fv = 1000
    skift = 0.0 if form != "nullskift" else r.choice([-0.5, -0.4, -0.3, 0.3, 0.4, 0.5, 0.6])
    if form == "nullskift":
        neste = f"In one year, all yields on the curve are {_et(abs(skift), 1)} percentage points {'higher' if skift > 0 else 'lower'} than today"
    else:
        neste = "In one year, the yield curve looks exactly the same as today"

    if form in ("null", "nullskift"):
        n = r.choice([2, 3, 4, 5])
        s = skift / 100
        ny = y[n - 1] + s
        P0, P1 = fv / (1 + y[n]) ** n, fv / (1 + ny) ** (n - 1)
        h = P1 / P0 - 1
        _godta(h, rund((1 + y[n]) ** n, 3) / rund((1 + ny) ** (n - 1), 3) - 1, abs_=0.00051)
        q = (f"<p>Risk-free ZCBs trade at these yields, with annual compounding:</p>{_kurvetabell(ps)}"
             f"<p>You buy a {n}-year ZCB today and sell it after one year. {neste}. What is your return over the "
             f"year?</p>")
        kand = [
            (y[n], f"This is the {n}-year yield. You earn it per year if you hold the bond to maturity, or if the bond's own yield "
                   f"stays the same. Here the bond has {_fl(n - 1)} left when you sell."),
            (P1 / (fv / (1 + y[n - 1]) ** (n - 1)) * (1 + y[n]) - 1 if s else 0.0,
             f"The new yield is taken as {_pt(ps[n - 1])} {'+' if s > 0 else '−'} {_et(abs(skift), 1)} percentage points. That is the "
             f"yield on a {n}-year bond next year. Yours has {_fl(n - 1)} left." if s else
             f"Same curve, same price. But your bond is not the same: it now has {_fl(n - 1)} left and pays its face value one year "
             f"sooner."),
            (((1 + y[n]) / (1 + ny)) ** n - 1, f"The sale price is found with the right yield, but still with {_fl(n)} left. One year "
                                                f"has passed."),
            (y[1], "This is the one-year yield, the return on a one-year ZCB. A longer bond earns that only if yields move just "
                   "enough to make all maturities pay the same."),
        ]
        if s:
            # samme feil som over, men regnet rett: renten på n år pluss skiftet, over n−1 år
            galt = y[n] + s
            kand[1] = ((1 + y[n]) ** n / (1 + galt) ** (n - 1) - 1, kand[1][1])
            kand.append(((1 + y[n]) ** n / (1 + y[n - 1]) ** (n - 1) - 1,
                         "The change in yields is left out. This is the return if the curve does not move."))
        kort = (f"<p><b>{pst(h, 3)}.</b> You buy at {tall(fv)}/{_opp(1 + y[n], n)} = {tall(P0, 3)} and sell at {tall(fv)}/"
                f"{_opp(1 + ny, n - 1)} = {tall(P1, 3)}, since the bond has {_fl(n - 1)} left.</p>")
        full = (
            f"<p><b>What you earn.</b> You earn the change in price. Two things move it: the bond gets one year shorter and the "
            f"yields may change. Next year your {n}-year bond is {'an ordinary' if n > 2 else 'a'} {n - 1}-year bond and trades at "
            f"the {n - 1}-year yield.</p>"
            f"<p><b>Step 1: the price today.</b> {tall(fv)}/{_opp(1 + y[n], n)} = {tall(P0, 3)} per {tall(fv)} of face value.</p>"
            f"<p><b>Step 2: the price in one year.</b> "
            + (f"The {n - 1}-year yield is then {_pt(ps[n - 2])} {'+' if s > 0 else '−'} {_et(abs(skift), 1)}% = {_pt(round(ny * 100, 2))}. "
               if s else f"The curve is unchanged, so the {n - 1}-year yield is {_pt(ps[n - 2])}. ")
            + f"The price is {tall(fv)}/{_opp(1 + ny, n - 1)} = {tall(P1, 3)}.</p>"
              f"<p><b>Step 3: the return.</b> {tall(P1, 3)}/{tall(P0, 3)} − 1 = <b>{pst(h, 3)}</b>.</p>"
            + (f"<p><b>Check:</b> the return is {'above' if h > y[n] else 'below'} the {n}-year yield of {_pt(ps[n - 1])}. "
               + ("The curve slopes upward, so the bond rolls down to a lower yield and its price gets an extra lift." if h > y[n] else
                  "The curve slopes downward, so the bond rolls up to a higher yield and its price lags.")
               + f" It equals today's forward rate f<sub>{n}</sub>.</p>" if not s else
               f"<p><b>Check:</b> with an unchanged curve the return would be f<sub>{n}</sub> = "
               f"{pst((1 + y[n]) ** n / (1 + y[n - 1]) ** (n - 1) - 1, 3)}. {'Higher' if s > 0 else 'Lower'} yields "
               f"{'push the price down' if s > 0 else 'lift the price'}, so the return is {'lower' if s > 0 else 'higher'}.</p>")
            + "<p><b>Remember:</b> sell with one year less to maturity, at next year's yield for that maturity.</p>")
        return _rente(r, q, h, kand, kort, full)

    # Kupongobligasjon med tre år igjen, uendret kurve
    c = r.choice([3, 4, 5, 6, 7])
    C = 10.0 * c
    P0 = C / (1 + y[1]) + C / (1 + y[2]) ** 2 + (C + fv) / (1 + y[3]) ** 3
    P1 = C / (1 + y[1]) + (C + fv) / (1 + y[2]) ** 2
    h = (P1 + C) / P0 - 1
    ledd0 = [C / (1 + y[1]), C / (1 + y[2]) ** 2, (C + fv) / (1 + y[3]) ** 3]
    ledd1 = [C / (1 + y[1]), (C + fv) / (1 + y[2]) ** 2]
    if rund(sum(rund(v, 3) for v in ledd0), 3) != rund(P0, 3) or rund(sum(rund(v, 3) for v in ledd1), 3) != rund(P1, 3):
        raise Avvis("de avrundede nåverdiene summerer ikke")
    P1_gml = C / (1 + y[2]) + (C + fv) / (1 + y[3]) ** 2
    q = (f"<p>Risk-free ZCBs trade at these yields, with annual compounding:</p>{_kurvetabell(ps)}"
         f"<p>You buy a risk-free 3-year bond with a face value of NOK {tall(fv)} and an annual coupon of {c}%. You sell it after one "
         f"year, just after the first coupon. {neste}. What is your return over the year?</p>")
    kand = [
        (P1 / P0 - 1, f"The coupon of {tall(C)} is left out. You have received it by the time you sell, so it is part of the "
                      f"return."),
        (y[3], "This is the 3-year yield on the curve. You sell after one year, so what matters is the price then."),
        ((P1_gml + C) / P0 - 1, f"Each payment keeps its old yield: the last one is still discounted at {_pt(ps[2])}. One year later it "
                                f"is only two years away and gets the 2-year yield."),
        (C / P0, "The price is assumed unchanged, so only the coupon counts. The bond is one year shorter when you sell, so its "
                 "price is different."),
        (y[1], "This is the one-year yield, the return on a one-year ZCB. A longer bond earns that only if yields move just "
               "enough to make all maturities pay the same."),
    ]
    kort = (f"<p><b>{pst(h, 3)}.</b> P<sub>0</sub> = {tall(P0, 3)} with three years left and P<sub>1</sub> = {tall(P1, 3)} with two "
            f"years left, both from the same curve. HPR = ({tall(P1, 3)} + {tall(C)})/{tall(P0, 3)} − 1.</p>")
    full = (
        f"<p><b>What you earn.</b> You get one coupon and the change in price. The curve stands still, but your bond does not: every "
        f"payment is one year closer and is discounted at a shorter yield.</p>"
        f"<p><b>Step 1: the price today.</b> {tall(C)}/{_opp(1 + y[1], 1)} + {tall(C)}/{_opp(1 + y[2], 2)} + {tall(C + fv)}/"
        f"{_opp(1 + y[3], 3)} = {' + '.join(tall(v, 3) for v in ledd0)} = {tall(P0, 3)}.</p>"
        f"<p><b>Step 2: the price in one year,</b> just after the coupon. {tall(C)}/{_opp(1 + y[1], 1)} + {tall(C + fv)}/"
        f"{_opp(1 + y[2], 2)} = {' + '.join(tall(v, 3) for v in ledd1)} = {tall(P1, 3)}.</p>"
        f"<p><b>Step 3: the return.</b> ({tall(P1, 3)} + {tall(C)})/{tall(P0, 3)} − 1 = <b>{pst(h, 3)}</b>.</p>"
        f"<p><b>Check:</b> the 3-year ZCB would earn f<sub>3</sub> = {pst((1 + y[3]) ** 3 / (1 + y[2]) ** 2 - 1, 3)} on an unchanged "
        f"curve. Most of the bond's value sits in the last payment, so its return is close to that.</p>"
        f"<p><b>Remember:</b> same curve, shorter bond. And add the coupon.</p>")
    return _rente(r, q, h, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-forventning · Forventningshypotesen: kurs, rente og avkastning om ett år
# ---------------------------------------------------------------------------
@familie("kurve-forventning", tema="kurve", antall=8, tittel="Expectations hypothesis: price, yield and return next year",
         hjelp=hjelp3(
             "The expectations hypothesis turns forward rates into forecasts. You use today's curve to find what the market expects "
             "in one year.",
             "E(r<sub>n</sub>) = f<sub>n</sub>. The yield expected in one year for k years is f<sub>1,k+1</sub>. For a ZCB, "
             "E(P<sub>1</sub>) = FV/(1 + f<sub>1,n</sub>)<sup>n−1</sup> = P<sub>0</sub>(1 + y<sub>1</sub>). Every bond has the same "
             "expected one-year return. Not on the formula sheet.",
             "<p><b>Step 1: what is asked?</b> It can be a future short rate, a future yield, a future price or a return over one "
             "year.</p>"
             "<p><b>Step 2: find the forward rate for that period.</b> Mark on the timeline when the period starts and ends. A bond "
             "sold next year is discounted from maturity back to the end of year 1.</p>"
             "<p><b>Step 3: treat it as the expected rate.</b> Discount what the bond still pays if you need a price.</p>"
             "<p><b>Watch out:</b> under this hypothesis the curve is not expected to stay where it is, unless it is flat.</p>",
         ))
def _(r):
    _bland(r, "kurve-forventning")
    form = _form(r, ["kurs", "kurs", "rente", "kortrente", "avk", "kupong"])
    ps = _kurve(r, 5, bare_opp=r.random() < 0.6)
    y = {t: ps[t - 1] / 100 for t in range(1, 6)}
    fv = 1000
    terminer = lambda m, n: ((1 + y[n]) ** n / (1 + y[m]) ** m) ** (1 / (n - m)) - 1
    start = (f"<p>Risk-free ZCBs trade at these yields, with annual compounding:</p>{_kurvetabell(ps)}"
             f"<p>Assume that the expectations hypothesis holds. ")
    ide = ("<p><b>What the hypothesis says.</b> The forward rate equals the short rate the market expects. Investors do not ask for "
           "a premium for risk, so all bonds have the same expected return over the next year. That return is the one-year yield, "
           "because the one-year ZCB pays it for certain.</p>")

    if form == "kurs":
        n = r.choice([3, 4, 5])
        P0 = fv / (1 + y[n]) ** n
        f1n = terminer(1, n)
        P1 = P0 * (1 + y[1])
        q = start + (f"What price do you expect in one year for a ZCB that has {_fl(n)} to maturity today? Its face value is NOK "
                     f"{tall(fv)}.</p>")
        kand = [
            (fv / (1 + y[n - 1]) ** (n - 1), f"This uses today's {n - 1}-year yield of {_pt(ps[n - 2])}. That is right only if the curve "
                                             f"stands still, but the hypothesis says that yields follow the forward rates."),
            (fv / (1 + y[n]) ** (n - 1), f"This keeps the yield of {_pt(ps[n - 1])} for the {_fl(n - 1)} left. That gives an expected "
                                         f"return equal to the {n}-year yield, not equal for all bonds."),
            (P0, "This is the price today. The bond pays its face value one year sooner next year, so its price is expected to "
                 "rise."),
            (fv / (1 + f1n), f"The face value is discounted for one year only. The bond has {_fl(n - 1)} left next year."),
            (fv / (1 + f1n) ** n, f"The forward rate is used for {_fl(n)}. Next year only {_fl(n - 1)} are left."),
        ]
        kort = (f"<p><b>NOK {tall(P1, 3)}.</b> f<sub>1,{n}</sub> = {pst(f1n, 3)}, so E(P<sub>1</sub>) = {tall(fv)}/(1 + "
                f"f<sub>1,{n}</sub>)<sup>{n - 1}</sup>. Quicker: P<sub>0</sub>(1 + y<sub>1</sub>) = {tall(P0, 3)} × "
                f"{_et(1 + y[1])}.</p>")
        full = (
            ide
            + f"<p><b>Step 1: the expected yield.</b> In one year the bond has {_fl(n - 1)} left, from year 1 to year {n}. The expected "
              f"yield is f<sub>1,{n}</sub> = ({_opp(1 + y[n], n)}/{_et(1 + y[1])})<sup>1/{n - 1}</sup> − 1 = {pst(f1n, 3)}.</p>"
              f"<p><b>Step 2: the price.</b> {tall(fv)}/(1 + f<sub>1,{n}</sub>)<sup>{n - 1}</sup> = <b>{tall(P1, 3)}</b>.</p>"
              f"<p><b>The short way.</b> The bond costs {tall(fv)}/{_opp(1 + y[n], n)} = {tall(P0, 3)} today and is expected to earn "
              f"{_pt(ps[0])}. So E(P<sub>1</sub>) = {tall(P0, 3)} × {_et(1 + y[1])} = {tall(P1, 3)}. Both ways give the same, since "
              f"they are the same formula written twice.</p>"
              f"<p><b>Remember:</b> next year's prices come from forward rates, not from today's yields.</p>")
        return _kurs(r, q, P1, kand, kort, full)

    if form == "rente":
        k = r.choice([2, 3])
        f = terminer(1, k + 1)
        _godta(f, (rund((1 + y[k + 1]) ** (k + 1), 3) / (1 + y[1])) ** (1 / k) - 1, abs_=0.00051)
        q = start + f"Which yield does the market expect on {k}-year ZCBs one year from now?</p>"
        kand = [
            (y[k], f"This is today's {k}-year yield. Next year's is expected to be the same only if the curve is flat."),
            (y[k + 1], f"This is today's {k + 1}-year yield. It also covers year 1, which is over when the new bond starts."),
            (terminer(k, k + 1), f"This is the expected one-year rate for year {k + 1} alone. The bond covers years 2 to {k + 1}."),
            ((1 + f) ** k - 1, f"This is the growth over {_fl(k)}. A yield is a rate per year."),
            (terminer(1, 2), f"This is the expected one-year rate for year 2 alone. The bond covers years 2 to {k + 1}.") if k == 3 else None,
        ]
        kort = (f"<p><b>{pst(f, 3)}.</b> The bond runs from year 1 to year {k + 1}, so its expected yield is f<sub>1,{k + 1}</sub> = "
                f"({_opp(1 + y[k + 1], k + 1)}/{_et(1 + y[1])})<sup>1/{k}</sup> − 1.</p>")
        full = (
            ide
            + f"<p><b>Step 1: place the bond on the timeline.</b> A {k}-year bond bought in one year runs from the end of year 1 to the "
              f"end of year {k + 1}. The matching forward rate is f<sub>1,{k + 1}</sub>.</p>"
              f"<p><b>Step 2: the forward rate.</b> {_opp(1 + y[k + 1], k + 1)}/{_et(1 + y[1])} = "
              f"{tall((1 + y[k + 1]) ** (k + 1) / (1 + y[1]), 6)}. The period lasts {_fl(k)}, so take the root: "
              f"{tall((1 + y[k + 1]) ** (k + 1) / (1 + y[1]), 6)}<sup>1/{k}</sup> − 1 = <b>{pst(f, 3)}</b>.</p>"
              f"<p><b>Check:</b> the curve slopes {'upward' if y[k + 1] > y[1] else 'downward'}, so rates are expected to "
              f"{'rise' if y[k + 1] > y[1] else 'fall'}. The expected yield is {'above' if f > y[k] else 'below'} today's {k}-year yield of "
              f"{_pt(ps[k - 1])}.</p>"
              f"<p><b>Remember:</b> an expected yield next year is a forward rate that starts at the end of year 1.</p>")
        return _rente(r, q, f, kand, kort, full)

    if form == "kortrente":
        n = r.choice([3, 4, 5])
        f = terminer(n - 1, n)
        _godta(f, rund((1 + y[n]) ** n, 3) / rund((1 + y[n - 1]) ** (n - 1), 3) - 1, abs_=0.00051)
        blind = r.random() < 0.6                                    # premien er oppgitt, men brukes ikke
        lam = r.choice([0.3, 0.4, 0.5, 0.6])
        if blind:
            start = start.replace("<p>Assume that the expectations hypothesis holds. ",
                                  f"<p>A bank puts the liquidity premium for year {n} at {_et(lam, 1)} percentage points. You assume "
                                  f"instead that the expectations hypothesis holds. ")
        q = start + f"Which one-year rate does the market expect for year {n}, from the end of year {n - 1} to the end of year {n}?</p>"
        kand = [
            (f - lam / 100, "The liquidity premium is taken off. Under the expectations hypothesis there is no premium, so the bank's "
                            "number is not used.") if blind else None,
            (y[n], f"This is today's {n}-year yield, the average over all {_fl(n)}."),
            (y[1], "This is today's one-year rate. The market expects it to stay there only if the curve is flat."),
            (terminer(1, n), f"This is f<sub>1,{n}</sub>, the average rate from year 1 to year {n}. The question is about the last year "
                             f"alone."),
            ((y[n] + y[n - 1]) / 2, f"The average of the {n - 1}-year and the {n}-year yield. Both start today."),
        ]
        kort = (f"<p><b>{pst(f, 3)}.</b> E(r<sub>{n}</sub>) = f<sub>{n}</sub> = {_opp(1 + y[n], n)}/{_opp(1 + y[n - 1], n - 1)} − 1.</p>")
        full = (
            ide
            + f"<p><b>Step 1: the matching forward rate.</b> Year {n} runs from the end of year {n - 1} to the end of year {n}. Under the "
              f"hypothesis E(r<sub>{n}</sub>) = f<sub>{n}</sub>.</p>"
              f"<p><b>Step 2: compute it.</b> {_opp(1 + y[n], n)}/{_opp(1 + y[n - 1], n - 1)} = {tall((1 + y[n]) ** n, 6)}/"
              f"{tall((1 + y[n - 1]) ** (n - 1), 6)} = {tall(1 + f, 5)}, so the expected rate is <b>{pst(f, 3)}</b>.</p>"
            + (f"<p><b>The bank's premium.</b> It is not used. The hypothesis says that the premium is zero, so nothing is taken off the "
               f"forward rate.</p>" if blind else "")
            +
              f"<p><b>Check:</b> the curve slopes {'upward' if y[n] > y[1] else 'downward'} and today's one-year rate is {_pt(ps[0])}. The "
              f"market expects {'higher' if f > y[1] else 'lower'} short rates, which fits.</p>"
              f"<p><b>Remember:</b> f<sub>n</sub> is a fact you can lock in. It is a forecast only if you believe in the "
              f"hypothesis.</p>")
        return _rente(r, q, f, kand, kort, full, fast=int(blind))

    if form == "avk":
        n = r.choice([3, 4, 5])
        f = terminer(n - 1, n)
        q = start + f"You buy a {n}-year ZCB today and sell it after one year. What return do you expect over that year?</p>"
        kand = [
            (y[n], f"This is the {n}-year yield. You earn it per year if you hold the bond to maturity. You sell after one year."),
            (f, f"This is f<sub>{n}</sub>, the return if the curve stands still. The hypothesis says that yields move to the forward "
                f"rates instead."),
            (terminer(1, n), f"This is f<sub>1,{n}</sub>, the yield you expect the bond to have next year. It is not what you earn "
                             f"until then."),
            (0.0, "The price does not stay the same. The bond pays its face value one year sooner next year."),
        ]
        P0, P1 = fv / (1 + y[n]) ** n, fv / (1 + y[n]) ** n * (1 + y[1])
        kort = (f"<p><b>{pst(y[1], 3)}.</b> Under the expectations hypothesis every bond has the same expected one-year return: the "
                f"one-year yield. No calculation is needed.</p>")
        full = (
            ide
            + f"<p><b>Step 1: see it.</b> The {n}-year ZCB must promise the same as the one-year ZCB over the first year. The answer is "
              f"y<sub>1</sub> = <b>{pst(y[1], 3)}</b>.</p>"
              f"<p><b>Step 2: show it with prices.</b> The bond costs {tall(fv)}/{_opp(1 + y[n], n)} = {tall(P0, 3)}. Next year it has "
              f"{_fl(n - 1)} left and the expected yield is f<sub>1,{n}</sub> = {pst(terminer(1, n), 3)}. The expected price is "
              f"{tall(P1, 3)} and {tall(P1, 3)}/{tall(P0, 3)} − 1 = {pst(P1 / P0 - 1, 3)}.</p>"
              f"<p><b>Why not the {n}-year yield?</b> The curve slopes {'upward because rates are expected to rise. Rising rates hold back the price in the first year' if y[n] > y[1] else 'downward because rates are expected to fall. Falling rates lift the price in the first year'}, "
              f"so the bond earns {'less' if y[n] > y[1] else 'more'} than {_pt(ps[n - 1])} at first.</p>"
              f"<p><b>Remember:</b> expectations hypothesis means the same expected one-year return on all maturities.</p>")
        return _rente(r, q, y[1], kand, kort, full)

    # kupong: forventet kurs på en treårig kupongobligasjon rett etter første kupong
    c = r.choice([2, 3, 4, 5, 6])
    C = 10.0 * c
    f2, f13 = terminer(1, 2), terminer(1, 3)
    P0 = C / (1 + y[1]) + C / (1 + y[2]) ** 2 + (C + fv) / (1 + y[3]) ** 3
    ledd = [C / (1 + f2), (C + fv) / (1 + f13) ** 2]
    P1 = sum(ledd)
    if rund(sum(rund(v, 3) for v in ledd), 3) != rund(P1, 3) or rund(rund(P0, 3) * (1 + y[1]) - C, 3) != rund(P1, 3):
        raise Avvis("tallene som vises, stemmer ikke på siste desimal")
    q = start + (f"A risk-free 3-year bond has a face value of NOK {tall(fv)} and an annual coupon of {c}%. What price do you expect in one "
                 f"year, just after the first coupon?</p>")
    kand = [
        (C / (1 + y[1]) + (C + fv) / (1 + y[2]) ** 2, f"This uses today's one-year and two-year yields next year. That is right only if "
                                                      f"the curve stands still."),
        (C / (1 + y[2]) + (C + fv) / (1 + y[3]) ** 2, f"Each payment keeps the yield it has today, {_pt(ps[1])} and {_pt(ps[2])}. The "
                                                      f"payments are one year closer and the market expects new yields."),
        (P1 + C, f"This includes the coupon of {tall(C)}. The price is asked for just after it is paid."),
        (P0, "This is the price today, with three coupons left."),
        ((C + fv) / (1 + f13) ** 2, "The coupon in year 2 is missing. Two payments are left after the first coupon."),
    ]
    kort = (f"<p><b>NOK {tall(P1, 3)}.</b> {tall(C)}/(1 + f<sub>2</sub>) + {tall(C + fv)}/(1 + f<sub>1,3</sub>)<sup>2</sup> with "
            f"f<sub>2</sub> = {pst(f2, 3)} and f<sub>1,3</sub> = {pst(f13, 3)}. Quicker: P<sub>0</sub>(1 + y<sub>1</sub>) − C.</p>")
    full = (
        ide
        + f"<p><b>Step 1: the expected yields.</b> After the first coupon two payments are left, in years 2 and 3. Seen from year 1 they "
          f"are one and two years away. The expected yields are f<sub>2</sub> = {_opp(1 + y[2], 2)}/{_et(1 + y[1])} − 1 = {pst(f2, 3)} "
          f"and f<sub>1,3</sub> = ({_opp(1 + y[3], 3)}/{_et(1 + y[1])})<sup>1/2</sup> − 1 = {pst(f13, 3)}.</p>"
          f"<p><b>Step 2: the expected price.</b> {tall(C)}/(1 + f<sub>2</sub>) + {tall(C + fv)}/(1 + f<sub>1,3</sub>)<sup>2</sup> = "
          f"{tall(ledd[0], 3)} + {tall(ledd[1], 3)} = <b>{tall(P1, 3)}</b>.</p>"
          f"<p><b>The short way.</b> Today's price is P<sub>0</sub> = {tall(P0, 3)}. The expected return is {_pt(ps[0])}, so the bond with "
          f"its coupon is expected to be worth {tall(P0, 3)} × {_et(1 + y[1])} = {tall(rund(P0, 3) * (1 + y[1]), 3)}. Take off the coupon "
          f"of {tall(C)} and {tall(P1, 3)} is left.</p>"
          f"<p><b>Remember:</b> under the expectations hypothesis next year's bond is priced with forward rates that start at the end of "
          f"year 1.</p>")
    return _kurs(r, q, P1, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-premie · Likviditetspremien: forventet kortrente, premie, låse eller vente
# ---------------------------------------------------------------------------
@familie("kurve-premie", tema="kurve", antall=9, tittel="Liquidity premium: expected rate, return and waiting",
         hjelp=hjelp3(
             "When investors want to be paid for risk, the forward rate is not the expected short rate. The gap is the liquidity "
             "premium. You move between the two.",
             "Liquidity premium = f<sub>n</sub> − E(r<sub>n</sub>), so E(r<sub>n</sub>) = f<sub>n</sub> − premium. For a two-year ZCB, "
             "E(P<sub>1</sub>) = FV/(1 + E(r<sub>2</sub>)). The premium is in percentage points per year. Not on the formula sheet.",
             "<p><b>Step 1: the forward rate.</b> Find it from the curve. It is known today and can be locked in.</p>"
             "<p><b>Step 2: link it to the expectation.</b> The premium is what the forward rate has on top of the expected short "
             "rate. It can be negative.</p>"
             "<p><b>Step 3: use the expected rate.</b> For a price next year, discount with the expected short rate. For a loan, "
             "compare the interest at the two rates.</p>"
             "<p><b>Watch out:</b> the premium is measured against the forward rate, not against the yield.</p>",
         ))
def _(r):
    _bland(r, "kurve-premie")
    form = _form(r, ["kort", "kort", "premie", "premie", "avk", "vente", "kurs"])
    ps = _kurve(r, 5, bare_opp=True)
    y = {t: ps[t - 1] / 100 for t in range(1, 6)}
    fv = 1000
    ide = ("<p><b>What the premium is.</b> A short-term investor who buys a long bond must sell it at a price nobody knows today. She "
           "accepts that only if the bond pays extra. The extra shows up as a forward rate above the expected short rate: premium = "
           "f<sub>n</sub> − E(r<sub>n</sub>).</p>")

    if form in ("kort", "premie"):
        n = r.choice([2, 3, 4])
        f = (1 + y[n]) ** n / (1 + y[n - 1]) ** (n - 1) - 1
        a, b = ps[n - 2], ps[n - 1]
        fbrok = f"{_opp(1 + y[n], n)}/{_opp(1 + y[n - 1], n - 1)}"
        yt = (f"Risk-free {n - 1}-year ZCBs yield {_pt(a)} and {n}-year ZCBs yield {_pt(b)}, with annual compounding.")
        if form == "kort":
            lam = r.choice([0.3, 0.4, 0.5, 0.6, 0.8, 1.0])
            e = f - lam / 100
            if e < 0.008:
                raise Avvis("for lav forventet rente")
            _godta(e, rund((1 + y[n]) ** n, 3) / rund((1 + y[n - 1]) ** (n - 1), 3) - 1 - lam / 100, abs_=0.00051)
            q = (f"<p>{yt} The liquidity premium in the one-year forward rate for year {n} is {_et(lam, 1)} percentage points.</p>"
                 f"<p>Which one-year rate does the market expect for year {n}?</p>")
            kand = [
                (f + lam / 100, "The premium is added. Investors are paid extra through the forward rate, so the expected short rate "
                                "must lie on the other side of it."),
                (f, f"This is the forward rate f<sub>{n}</sub>. It equals the expected rate only when the premium is zero."),
                (y[n] - lam / 100, f"The premium is taken from the {n}-year yield, {_pt(b)} − {_et(lam, 1)}%. It is measured against the "
                                   f"forward rate for the year."),
                (y[n], f"This is the {n}-year yield, an average over {_fl(n)}. It says nothing directly about year {n} alone."),
            ]
            kort = (f"<p><b>{pst(e, 3)}.</b> f<sub>{n}</sub> = {fbrok} − 1 = {pst(f, 3)}. E(r<sub>{n}</sub>) = {pst(f, 3)} − "
                    f"{_et(lam, 1)}%.</p>")
            full = (
                ide
                + f"<p><b>Step 1: the forward rate.</b> f<sub>{n}</sub> = {fbrok} − 1 = {pst(f, 3)}. This rate can be locked in today.</p>"
                  f"<p><b>Step 2: take off the premium.</b> E(r<sub>{n}</sub>) = {pst(f, 3)} − {_et(lam, 1)}% = <b>{pst(e, 3)}</b>.</p>"
                  f"<p><b>What it means.</b> "
                + (f"Today's {n - 1}-year yield is {_pt(a)}. " if n > 2 else f"Today's short rate is {_pt(a)}, so the market expects the short "
                                                                             f"rate to {'rise' if e > y[1] else 'fall'}. ")
                + f"Part of the slope of the curve is premium and only the rest is a forecast. Somebody who locks in a loan for year {n} "
                  f"pays {_et(lam, 1)} percentage points more than the rate the market expects. That is the price of certainty.</p>"
                  f"<p><b>Remember:</b> expected short rate = forward rate − premium.</p>")
            return _rente(r, q, e, kand, kort, full)

        # premie: finn premien fra kurven og forventet kortrente
        e = rund(f - r.choice([-0.006, -0.004, 0.004, 0.005, 0.007, 0.009, 0.011]), 3)
        prem = (f - e) * 100
        if abs(prem) < 0.25 or e < 0.008:
            raise Avvis("premien er for liten")
        _godta(prem, (rund((1 + y[n]) ** n, 4) / rund((1 + y[n - 1]) ** (n - 1), 4) - 1 - e) * 100, rel=0.0001, abs_=0.03)
        q = (f"<p>{yt} The market expects a one-year rate of {_pt(e * 100)} in year {n}, from the end of year {n - 1} to the end of year "
             f"{n}.</p><p>What is the liquidity premium for year {n}, in percentage points? Give a negative premium with a minus "
             f"sign.</p>")
        enh = " percentage points"
        kand = [
            (-prem, "The signs are swapped. The premium is what the forward rate has on top of the expected short rate."),
            ((y[n] - e) * 100, f"The expected rate is taken from the {n}-year yield of {_pt(b)}. The yield averages {_fl(n)}, while the "
                               f"expectation is about year {n} alone."),
            ((y[n] - y[n - 1]) * 100, f"This is the slope of the curve, {_pt(b)} − {_pt(a)}. It mixes premium and expectations."),
            ((e - y[n - 1]) * 100, f"This compares the expected rate with the {n - 1}-year yield. That is an expected change, not a "
                                   f"premium."),
        ]
        kand = [(v, t) for v, t in kand if abs(v) > 0.04]
        _entydig(prem, kand, 0, 0.03)
        feller = _velg(r, prem, kand, minst=0.08)
        alt = [R(tall(prem, 3) + enh, prem)] + [F(tall(v, 3) + enh, t, v) for v, t in feller]
        kort = (f"<p><b>{tall(prem, 3)} percentage points.</b> f<sub>{n}</sub> = {fbrok} − 1 = {pst(f, 3)}. Premium = {pst(f, 3)} − "
                f"{_pt(e * 100)}.</p>")
        full = (
            ide
            + f"<p><b>Step 1: the forward rate.</b> f<sub>{n}</sub> = {fbrok} − 1 = {pst(f, 3)}.</p>"
              f"<p><b>Step 2: subtract the expectation.</b> {pst(f, 3)} − {_pt(e * 100)} = <b>{tall(prem, 3)}</b> percentage points.</p>"
              f"<p><b>What it tells you.</b> "
            + ("The premium is positive, so the market pays extra to those who hold long bonds. Short-term investors dominate: they fear "
               "the uncertain price when they sell." if prem > 0 else
               "The premium is negative, so the forward rate lies below the expected short rate. Long-term investors dominate: they fear "
               "the uncertain rate when they roll over short bonds and accept less to lock in a long one.")
            + f"</p><p><b>Check:</b> the expectations hypothesis would need E(r<sub>{n}</sub>) = {pst(f, 3)}. It does not hold here.</p>"
              f"<p><b>Remember:</b> premium = forward rate − expected short rate, in that order.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="percentage points", abs=0.03))

    # Toårig nullkupong, solgt etter ett år
    f2 = (1 + y[2]) ** 2 / (1 + y[1]) - 1
    lam = r.choice([0.4, 0.5, 0.6, 0.8, 1.0, 1.2])
    P0 = fv / (1 + y[2]) ** 2
    if form == "avk":
        e = rund(f2 - lam / 100, 3)
        P1 = fv / (1 + e)
        h = P1 / P0 - 1
        prem = (f2 - e) * 100
        if e < 0.008:
            raise Avvis("for lav forventet rente")
        _godta(h, rund((1 + y[2]) ** 2, 3) / (1 + e) - 1, abs_=0.00051)
        q = (f"<p>Risk-free one-year ZCBs yield {_pt(ps[0])} and two-year ZCBs yield {_pt(ps[1])}, with annual compounding. The market expects "
             f"the one-year rate to be {_pt(e * 100)} next year.</p><p>You buy a two-year ZCB and plan to sell it after one year. What return do "
             f"you expect over the year?</p>")
        kand = [
            (y[1], "This is the one-year yield. The two-year bond would have that expected return only under the expectations "
                   "hypothesis. Here the expected rate differs from the forward rate."),
            (f2, "This is the forward rate for year 2. It is the return over the first year only if the curve stands still."),
            (y[2], "This is the two-year yield, earned per year if you hold the bond to maturity."),
            (e, "This is the expected one-year rate for next year. It sets the price you sell at. It is not your return."),
        ]
        kort = (f"<p><b>{pst(h, 3)}.</b> P<sub>0</sub> = {tall(fv)}/{_opp(1 + y[2], 2)} = {tall(P0, 3)}. E(P<sub>1</sub>) = {tall(fv)}/"
                f"{_et(1 + e)} = {tall(P1, 3)}. The return is {tall(P1, 3)}/{tall(P0, 3)} − 1.</p>")
        full = (
            ide
            + f"<p><b>Step 1: the price today.</b> Per {tall(fv)} of face value: {tall(fv)}/{_opp(1 + y[2], 2)} = {tall(P0, 3)}.</p>"
              f"<p><b>Step 2: the price you expect.</b> Next year the bond has one year left, so it is discounted with the expected one-year "
              f"rate: {tall(fv)}/{_et(1 + e)} = {tall(P1, 3)}.</p>"
              f"<p><b>Step 3: the return.</b> {tall(P1, 3)}/{tall(P0, 3)} − 1 = <b>{pst(h, 3)}</b>.</p>"
              f"<p><b>Check with the premium.</b> f<sub>2</sub> = {pst(f2, 3)}, so the premium is {tall(prem, 3)} percentage points. The bond "
              f"earns the sure one-year yield of {_pt(ps[0])} plus about that premium. It is the reward for not knowing the selling "
              f"price.</p>"
              f"<p><b>Remember:</b> the expected short rate sets next year's price, not the forward rate.</p>")
        return _rente(r, q, h, kand, kort, full)

    if form == "kurs":
        e = f2 - lam / 100
        P1 = fv / (1 + e)
        if e < 0.008:
            raise Avvis("for lav forventet rente")
        q = (f"<p>Risk-free one-year ZCBs yield {_pt(ps[0])} and two-year ZCBs yield {_pt(ps[1])}, with annual compounding. The liquidity premium "
             f"for year 2 is {_et(lam, 1)} percentage points.</p><p>What price do you expect in one year for a two-year ZCB bought today? Its "
             f"face value is NOK {tall(fv)}.</p>")
        kand = [
            (fv / (1 + f2), "This discounts with the forward rate. That is the expected price when the premium is zero."),
            (fv / (1 + f2 + lam / 100), "The premium is added to the forward rate. The expected short rate lies below a forward rate that "
                                        "contains a premium."),
            (P0, "This is the price today. Next year the bond is one year closer to its face value."),
            (fv / (1 + y[2]), f"The two-year yield of {_pt(ps[1])} is used for the last year. It averages both years."),
            (fv / (1 + y[1]), "Today's one-year yield is used. The market expects another one-year rate next year."),
        ]
        kort = (f"<p><b>NOK {tall(P1, 3)}.</b> f<sub>2</sub> = {pst(f2, 3)}, so E(r<sub>2</sub>) = {pst(f2, 3)} − {_et(lam, 1)}% = {pst(e, 3)} "
                f"and E(P<sub>1</sub>) = {tall(fv)}/(1 + {pst(e, 3)}).</p>")
        full = (
            ide
            + f"<p><b>Step 1: the forward rate.</b> f<sub>2</sub> = {_opp(1 + y[2], 2)}/{_et(1 + y[1])} − 1 = {pst(f2, 3)}.</p>"
              f"<p><b>Step 2: the expected short rate.</b> Take off the premium: {pst(f2, 3)} − {_et(lam, 1)}% = {pst(e, 3)}.</p>"
              f"<p><b>Step 3: the expected price.</b> Next year the bond has one year left: {tall(fv)}/(1 + {pst(e, 3)}) = "
              f"<b>{tall(P1, 3)}</b>.</p>"
              f"<p><b>Check the return.</b> The bond costs {tall(P0, 3)} today, so you expect {pst(P1 / P0 - 1, 3)} over the year. That is "
              f"more than the sure {_pt(ps[0])} on the one-year bond, by about the size of the premium.</p>"
              f"<p><b>Remember:</b> forward rate minus premium first, then discount.</p>")
        return _kurs(r, q, P1, kand, kort, full)

    # vente: forventet besparelse ved å vente i stedet for å låse
    m = r.choice([1, 2, 3])
    n = m + 1
    f = (1 + y[n]) ** n / (1 + y[m]) ** m - 1
    e = rund(f - lam / 100, 3)
    if e < 0.008:
        raise Avvis("for lav forventet rente")
    L = float(r.choice([20, 40, 50, 60, 80, 100])) * 1_000_000
    x = L * (f - e)
    _godta(x, L * (rund(f, 5) - e))
    hvem = r.choice(LAANER)
    q = (f"<p>{hvem} will borrow {_nok(L)} for one year, from the end of year {m} to the end of year {n}. Risk-free {m}-year ZCBs yield "
         f"{_pt(ps[m - 1])} and {n}-year ZCBs yield {_pt(ps[n - 1])}, with annual compounding. The market expects a one-year rate of "
         f"{_pt(e * 100)} for that year.</p><p>How much less interest does {hvem} expect to pay if it waits and borrows then, instead of "
         f"locking in the loan with ZCBs today?</p>")
    kand = [
        (L * (y[n] - e), f"The {n}-year yield is used as the rate that can be locked in. The rate for year {n} is a forward rate."),
        (L * f, "This is all the interest on the locked-in loan. Waiting does not remove the interest."),
        (L * e, "This is the interest the firm expects to pay if it waits, not the difference between the two choices."),
        (L * (y[n] - y[m]), f"This uses the slope of the curve, {_pt(ps[n - 1])} − {_pt(ps[m - 1])}. The choice is between the forward rate and "
                            f"the expected rate."),
        # Dagens ettårsrente står bare i oppgaven når lånet starter om ett år.
        (L * (e - y[1]) if m == 1 else 0, "This compares the expected rate with today's one-year rate. Neither choice gives today's "
                                          "one-year rate."),
    ]
    kand = [(v, t) for v, t in kand if v > 0]
    kort = (f"<p><b>{_nok(x)}.</b> f<sub>{n}</sub> = {pst(f, 3)} can be locked in. The expected rate is {_pt(e * 100)}. The gap is "
            f"{tall((f - e) * 100, 3)}% of {tall(L)}. The price of waiting is uncertainty.</p>")
    full = (
        ide
        + f"<p><b>Step 1: the rate you can lock in.</b> f<sub>{n}</sub> = {_opp(1 + y[n], n)}/{_opp(1 + y[m], m)} − 1 = {pst(f, 3)}.</p>"
          f"<p><b>Step 2: the rate you expect.</b> {_pt(e * 100)}. The premium is {tall((f - e) * 100, 3)} percentage points.</p>"
          f"<p><b>Step 3: in money.</b> {tall(L)} × {tall((f - e) * 100, 3)}% = <b>{tall(x)}</b> less interest at the end of year {n}, on "
          f"average.</p>"
          f"<p><b>So should {hvem} wait?</b> Not necessarily. The saving is only expected. If the one-year rate ends above {pst(f, 3)}, waiting "
          f"costs more. Locking in removes that risk and the premium is what it costs. A firm that would struggle with a higher rate "
          f"locks in.</p>"
          f"<p><b>Remember:</b> with a positive premium, waiting is cheaper on average but uncertain.</p>")
    return _belop(r, q, x, kand, kort, full, rel=0.005)


# ---------------------------------------------------------------------------
# kurve-sertifikat · Terminrente mellom to sertifikater med enkel rente
# ---------------------------------------------------------------------------
@familie("kurve-sertifikat", tema="kurve", antall=8, tittel="Forward rate between two bills",
         hjelp=hjelp3(
             "Bills run for less than a year and use simple interest. The forward rate between two bills is found on the same timeline "
             "as before, but without exponents.",
             "1 + r<sub>2</sub>t<sub>2</sub> = (1 + r<sub>1</sub>t<sub>1</sub>)[1 + f(t<sub>2</sub> − t<sub>1</sub>)], with simple annual rates "
             "and time in years. With prices, 1 + f(t<sub>2</sub> − t<sub>1</sub>) is the short price over the long price. Not on the "
             "formula sheet.",
             "<p><b>Step 1: growth to each date.</b> One plus the annual rate times the part of the year. No exponents.</p>"
             "<p><b>Step 2: divide.</b> Long growth over short growth gives the growth in the period between the two dates.</p>"
             "<p><b>Step 3: annualise.</b> Subtract one and divide by the length of that period in years. For a loan amount, skip this "
             "step and multiply by the growth.</p>"
             "<p><b>Watch out:</b> the period between the dates is shorter than the life of the long bill.</p>",
         ))
def _(r):
    _bland(r, "kurve-sertifikat")
    form = _form(r, ["mnd", "mnd", "dager", "kurs", "laan"])
    r1 = r.choice([2.0, 2.4, 2.8, 3.0, 3.2, 3.6, 4.0])
    r2 = round(r1 + r.choice([0.2, 0.3, 0.4, 0.5, 0.6]), 1)
    if form in ("mnd", "laan"):
        a, b = r.choice([(3, 6), (3, 9), (6, 9), (4, 10), (2, 8), (5, 11)])
        t1, t2 = a / 12, b / 12
        d1, d2 = f"{a} months", f"{b} months"
        T1, T2, gap = f"{a}/12", f"{b}/12", f"{b - a}/12"
        regel = "Both are simple annual rates and a month counts as 1/12 of a year."
    else:
        a, b = r.choice([(60, 150), (90, 180), (90, 240), (120, 270), (100, 250), (75, 200)])
        t1, t2 = a / 365, b / 365
        d1, d2 = f"{a} days", f"{b} days"
        T1, T2, gap = f"{a}/365", f"{b}/365", f"{b - a}/365"
        regel = "Both are simple annual rates and a year has 365 days."
    if form == "kurs":
        P1, P2 = rund(100 / (1 + r1 / 100 * t1), 3), rund(100 / (1 + r2 / 100 * t2), 3)
        g1, g2 = 100 / P1, 100 / P2
        i1, i2 = (g1 - 1) / t1, (g2 - 1) / t2
    else:
        i1, i2 = r1 / 100, r2 / 100
        g1, g2 = 1 + i1 * t1, 1 + i2 * t2
    vekst = g2 / g1
    f = (vekst - 1) / (t2 - t1)
    if not form == "laan":
        _godta(f, (rund(g2, 5) / rund(g1, 5) - 1) / (t2 - t1), abs_=0.00051)
    ide = ("<p><b>Same idea as with bonds.</b> Money can go straight to the later date, or to the first date and then on at a rate agreed "
           "today. Both ways must give the same. The only difference is that bills use simple interest, so growth is one plus rate "
           "times time.</p>")

    if form == "laan":
        hvem = r.choice(LAANER)
        L = float(r.choice([2, 5, 10, 20, 25, 40])) * 1_000_000
        X = L * vekst
        renter = X - L
        q = (f"<p>{hvem} needs {_nok(L)} in {d1} and can repay {b - a} months later. It locks in the loan today by buying and selling "
             f"risk-free bills, with no net cash flow today. Bills with {d1} left pay {_pt(r1)} and bills with {d2} left pay {_pt(r2)}. "
             f"{regel}</p><p>How much interest does it pay, in NOK, when it repays the loan?</p>")
        kand = [
            (L * i2 * t2, f"This is interest from today until {d2} from now. The loan is paid out after {d1}, so it runs for {b - a} months."),
            (L * i2 * (t2 - t1), f"The rate on the long bill, {_pt(r2)}, is used for the {b - a} months. That rate starts today. The loan "
                                 f"starts later and needs a forward rate."),
            (L * i1 * (t2 - t1), f"The rate on the short bill, {_pt(r1)}, is used for the {b - a} months. It covers the time before the loan is "
                                 f"paid out."),
            (L * f, "This is the interest for a full year. The loan runs for a part of the year."),
        ]
        kort = (f"<p><b>{_nok(renter)}.</b> Growth between the dates is (1 + {_pt(r2)} × {T2})/(1 + {_pt(r1)} × {T1}) = {tall(vekst, 7)}. The loan "
                f"costs {tall(L)} × {tall(vekst - 1, 7)}.</p>")
        full = (
            ide
            + f"<p><b>Step 1: the trades.</b> Buy bills with {d1} left and face value {tall(L)}. They cost {tall(L)}/{tall(g1, 6)} = "
              f"{tall(L / g1)} today. Sell bills with {d2} left for the same amount.</p>"
              f"<p><b>Step 2: the repayment.</b> The face value sold is {tall(L / g1)} × {tall(g2, 6)} = {tall(X)}.</p>"
              f"<p><b>Step 3: the interest.</b> {tall(X)} − {tall(L)} = <b>{tall(renter)}</b>.</p>"
              f"<p><b>Check:</b> per year this is {tall(renter)}/{tall(L)} divided by {gap}, which is {pst(f, 3)}. That is above both bill "
              f"rates, as it must be when the longer bill pays more.</p>"
              f"<p><b>Remember:</b> buy the bill that matures when you need the money and sell the one that matures when you can pay.</p>")
        if tall(X - L) != tall(rund(X) - L):
            raise Avvis("avrundingen summerer ikke")
        return _belop(r, q, renter, kand, kort, full, rel=0.005, d=0)

    if form == "kurs":
        q = (f"<p>A risk-free bill with {d1} left trades at {tall(P1, 3)} per 100 of face value. A bill with {d2} left trades at {tall(P2, 3)}. "
             f"Bills use simple interest and a year has 365 days.</p><p>What simple annual rate can be locked in today for the {b - a} "
             f"days between the two maturities?</p>")
        v1, v2 = f"100/{tall(P1, 3)}", f"100/{tall(P2, 3)}"
    else:
        q = (f"<p>Risk-free bills with {d1} left pay {_pt(r1)} and bills with {d2} left pay {_pt(r2)}. {regel}</p>"
             + r.choice([f"<p>What is the simple annual forward rate for the {(str(b - a) + ' months') if form == 'mnd' else (str(b - a) + ' days')} "
                         f"between the two maturities?</p>",
                         f"<p>A firm will borrow from the date the first bill matures to the date the second one matures. Which simple annual "
                         f"rate can it lock in today?</p>"]))
        v1, v2 = f"1 + {_pt(r1)} × {T1}", f"1 + {_pt(r2)} × {T2}"
    kand = [
        (vekst - 1, "This is the interest for the period itself. An annual rate is asked for, so divide by the length of the period in "
                    "years."),
        ((vekst - 1) / t2, f"The interest is divided by {T2}, the life of the long bill. The forward period is only the time between the two "
                           f"maturities."),
        ((i1 + i2) / 2, "The average of the two bill rates. Both rates start today, so their average is not a rate for the time in "
                        "between."),
        (i2, "This is the rate on the long bill. It starts today, not when the short bill matures."),
        ((1 + i2) / (1 + i1) - 1, "The parts of the year are left out: the two annual rates are compared as if both bills ran for a full "
                                  "year."),
    ]
    kort = (f"<p><b>{pst(f, 3)}.</b> "
            + (f"{tall(P1, 3)}/{tall(P2, 3)} = {tall(vekst, 6)}" if form == "kurs" else f"({v2})/({v1}) = {tall(vekst, 6)}")
            + f". Subtract 1 and divide by {gap}.</p>")
    full = (
        ide
        + (f"<p><b>Step 1: growth between the dates.</b> The bills pay 100 at maturity, so the growth is the short price over the long price: "
           f"{tall(P1, 3)}/{tall(P2, 3)} = {tall(vekst, 6)}.</p>" if form == "kurs" else
           f"<p><b>Step 1: growth to each date.</b> Long: {v2} = {tall(g2, 6)}. Short: {v1} = {tall(g1, 6)}.</p>"
           f"<p><b>Step 2: growth between the dates.</b> {tall(g2, 6)}/{tall(g1, 6)} = {tall(vekst, 6)}.</p>")
        + f"<p><b>Step {2 if form == 'kurs' else 3}: per year.</b> ({tall(vekst, 6)} − 1)/({gap}) = <b>{pst(f, 3)}</b>.</p>"
          f"<p><b>Check:</b> the bill rates are {pst(i1, 2) if form == 'kurs' else _pt(r1)} and {pst(i2, 2) if form == 'kurs' else _pt(r2)}. The "
          f"longer bill pays more, so the time after the first bill must pay more than both. {pst(f, 3)} does.</p>"
          f"<p><b>Remember:</b> rate times time for bills, exponents for bonds.</p>")
    return _rente(r, q, f, kand, kort, full)


# ---------------------------------------------------------------------------
# kurve-helning · Hva helningen på kurven sier, med og uten premie
# ---------------------------------------------------------------------------
H_HELNING = hjelp3(
    "The yield curve slopes up or down, or it is flat. You decide what that says about the short rates the market expects.",
    "Every forward rate has two parts: f<sub>n</sub> = E(r<sub>n</sub>) + liquidity premium. The slope of the curve gives you the "
    "forward rate. It never shows you the two parts separately. Not on the formula sheet.",
    "<p><b>Step 1: from slope to forward rate.</b> Decide if the forward rate lies above, below or level with today's one-year "
    "rate.</p>"
    "<p><b>Step 2: the premium.</b> Look for what the question says about it. It can be zero, positive, negative or unknown.</p>"
    "<p><b>Step 3: what is left.</b> Take the premium out of the forward rate. What remains is the expected short rate. Compare it "
    "with today's rate.</p>")

statisk("kurve-helning-s01", tema="kurve", type="begrep", hjelp=H_HELNING,
        q="<p>The yield curve slopes upward. You believe in the expectations hypothesis. What do you conclude?</p>",
        alternativer=[
            R("The market expects next year's one-year rate to be above today's"),
            F("Nothing certain, because part of the slope can be a liquidity premium", "That is the answer when the premium is "
              "unknown. Under the expectations hypothesis it is zero, so the whole slope is a forecast."),
            F("A long bond has a higher expected return over the next year than a short bond", "Under this hypothesis all bonds have the "
              "same expected return over the next year. The higher yield on the long bond is earned in the later years."),
            F("The market expects the yield curve to look the same next year as it does today", "Then the one-year rate would stay "
              "where it is. Under this hypothesis that goes with a flat curve only."),
        ],
        kort="<p><b>The short rate is expected to rise.</b> An upward curve puts the forward rate for year 2 above today's one-year "
             "rate. Under this hypothesis the forward rate is the expected rate.</p>",
        full="<p><b>Read a yield as an average.</b> The two-year yield averages today's one-year rate and the rate for year 2. If the "
             "average is above the first number, the second number must be higher still.</p>"
             "<p><b>Step 1: the rate for year 2.</b> Say the yields are 2% for one year and 2.5% for two years. The forward rate is "
             "1.025<sup>2</sup>/1.02 − 1 = 3.002%.</p>"
             "<p><b>Step 2: use the hypothesis.</b> It says that the forward rate equals the expected short rate, with no premium mixed "
             "in. The market expects about 3% next year. That is more than today's 2%.</p>"
             "<p><b>Step 3: say it precisely.</b> “Rates are expected to rise” means that next year's one-year rate is expected to be "
             "above today's one-year rate. It does not mean that the two-year yield is above the one-year yield. That is only the "
             "slope.</p>"
             "<p><b>Check:</b> with a flat curve the forward rate equals today's rate, so no change is expected.</p>"
             "<p><b>Remember:</b> upward curve and no premium means that short rates are expected to rise.</p>")

statisk("kurve-helning-s02", tema="kurve", type="begrep", hjelp=H_HELNING,
        q="<p>The yield curve slopes upward. Investors demand a liquidity premium for holding long bonds, but nobody has told you how "
          "large it is. What does the curve say about the short rates the market expects?</p>",
        alternativer=[
            R("Nothing certain: they can be expected to rise, fall or stay put"),
            F("They will rise, since an upward curve is a forecast of higher rates", "That holds when the premium is zero. Here some or "
              "all of the slope is payment for risk."),
            F("They will fall, since a premium pulls the expected rates below today's", "The premium puts the expected rate below the "
              "forward rate. The forward rate starts above today's rate, so the result can land on either side."),
            F("They will equal the forward rates, since those are known already today", "The forward rates are known, but they include "
              "the premium. The expected rates lie below them."),
        ],
        kort="<p><b>Nothing certain.</b> The forward rate is above today's rate, but it is the expected rate plus a premium. "
             "Without the size of the premium you cannot tell the two parts apart.</p>",
        full="<p><b>One number, two unknowns.</b> The curve gives you the forward rate. The forward rate is the expected short rate plus "
             "the premium. You know the sum, not the parts.</p>"
             "<p><b>Step 1: a curve.</b> Yields of 2% for one year and 2.5% for two years give a forward rate of 3.002%.</p>"
             "<p><b>Step 2: a small premium.</b> If investors ask for 0.4 percentage points, the expected rate is 2.602%. That is above "
             "today's 2%, so the short rate is expected to rise.</p>"
             "<p><b>Step 3: a large premium.</b> If they ask for 1.5 percentage points, the expected rate is 1.502%. Now the short rate is "
             "expected to fall, with exactly the same curve.</p>"
             "<p><b>What you can say.</b> The expected rate is below the forward rate. You cannot say on which side of today's rate it "
             "lies.</p>"
             "<p><b>Remember:</b> an upward curve is a clear forecast only when you know that the premium is zero.</p>")

statisk("kurve-helning-s03", tema="kurve", type="begrep", hjelp=H_HELNING,
        q="<p>All risk-free ZCBs yield 3%, whatever the maturity. Investors demand a positive liquidity premium for long bonds. You do not "
          "know its size. What does the market expect for next year's one-year rate?</p>",
        alternativer=[
            R("That it will be below 3%, whatever the size of the premium"),
            F("That it will stay at 3%, since the curve is flat", "A flat curve means no change only when the premium is zero. Here the "
              "forward rate of 3% includes a premium."),
            F("That it will be above 3%, since the premium comes on top", "The premium is already inside the forward rate of 3%. You take "
              "it out to find the expected rate. You do not add it."),
            F("Nothing certain, since the size of the premium is unknown", "The size is not needed here. Any positive premium puts the "
              "expected rate below 3%."),
        ],
        kort="<p><b>Below 3%.</b> A flat curve gives a forward rate of 3%. Take out a positive premium of any size and the expected rate "
             "is lower than today's rate.</p>",
        full="<p><b>Start with the forward rate.</b> When every maturity yields 3%, the forward rate for each year is 3% as well: "
             "1.03<sup>2</sup>/1.03 − 1.</p>"
             "<p><b>Step 1: split it.</b> The forward rate is the expected short rate plus the premium. So 3% = expected rate + "
             "premium.</p>"
             "<p><b>Step 2: use the sign.</b> The premium is positive, so the expected rate must be less than 3%. Today's one-year rate is "
             "3%. The market expects the short rate to fall.</p>"
             "<p><b>Why the curve is still flat.</b> Two forces cancel. Falling short rates pull the long yields down. The premium pushes "
             "them up.</p>"
             "<p><b>Check:</b> a premium of 0.5 percentage points gives an expected rate of 2.5%. A premium of 1 percentage point gives 2%. Both are below "
             "3%.</p>"
             "<p><b>Remember:</b> with a positive premium, a flat curve is a forecast of lower rates.</p>")

statisk("kurve-helning-s04", tema="kurve", type="begrep", hjelp=H_HELNING,
        q="<p>Long-term investors dominate the bond market, so the liquidity premium is negative. The yield curve slopes upward. What does "
          "the market expect for next year's one-year rate?</p>",
        alternativer=[
            R("That it will be higher than today's one-year rate"),
            F("That it will be lower than today's one-year rate", "A negative premium is not a fall in rates. It says that the forward "
              "rate lies below the expected rate."),
            F("That it will be the same as the forward rate for year 2", "That needs a premium of zero. Here the expected rate lies above "
              "the forward rate."),
            F("Nothing certain, since you do not know the size of the premium", "That is right when the premium is positive. A negative one "
              "moves the expected rate further up, so the direction is clear."),
        ],
        kort="<p><b>Higher than today's.</b> The upward curve puts the forward rate above today's rate. The negative premium puts the "
             "expected rate above the forward rate.</p>",
        full="<p><b>Two steps, same direction.</b> The question gives you the slope and the sign of the premium. That is enough.</p>"
             "<p><b>Step 1: the slope.</b> An upward curve means that the forward rate for year 2 is above today's one-year rate. With yields "
             "of 2.4% and 2.8% it is 1.028<sup>2</sup>/1.024 − 1 = 3.202%.</p>"
             "<p><b>Step 2: the premium.</b> Premium = forward rate − expected rate. When it is negative, the expected rate is the larger of "
             "the two. With a premium of −0.3 percentage points the expected rate is 3.202% + 0.3% = 3.502%.</p>"
             "<p><b>Why it is negative.</b> A long-term investor who rolls over short bonds does not know next year's rate. A long bond "
             "removes that risk, so she accepts a lower rate on it.</p>"
             "<p><b>Compare:</b> with a positive premium the two steps pull in opposite directions. Then you need the size.</p>"
             "<p><b>Remember:</b> upward curve and negative premium means that rates are expected to rise, for certain.</p>")

statisk("kurve-helning-s05", tema="kurve", type="begrep", hjelp=H_HELNING,
        q="<p>The yield curve is inverted: long ZCBs yield less than short ones. Short-term investors dominate the market and the liquidity "
          "premium is positive. What does the market expect for next year's one-year rate?</p>",
        alternativer=[
            R("That it will be lower than today's one-year rate"),
            F("Nothing certain, since the slope can be caused by the premium", "A positive premium lifts the long yields. It can explain an "
              "upward curve, but it can never explain a downward one."),
            F("That it will be higher than today's, since a premium is added", "The premium is part of the forward rate. Take it out and the "
              "expected rate ends below a forward rate that is already low."),
            F("That it will be the same as the forward rate for year 2", "That needs a premium of zero. Here the expected rate lies below the "
              "forward rate."),
        ],
        kort="<p><b>Lower than today's.</b> The downward curve puts the forward rate below today's rate. The positive premium puts the "
             "expected rate even lower.</p>",
        full="<p><b>Two steps, same direction.</b> The slope places the forward rate. The premium places the expected rate.</p>"
             "<p><b>Step 1: the slope.</b> Say the yields are 4% for one year and 3.6% for two years. The forward rate for year 2 is "
             "1.036<sup>2</sup>/1.04 − 1 = 3.202%. That is below today's 4%.</p>"
             "<p><b>Step 2: the premium.</b> It is positive, so the expected rate is below 3.202%. The size does not matter for the "
             "conclusion.</p>"
             "<p><b>What it means.</b> The market expects lower short rates, for example because the central bank is expected to cut them. "
             "The premium works against the slope, so the expected fall is larger than the forward rate suggests.</p>"
             "<p><b>Compare:</b> with an upward curve and a positive premium you cannot tell, since the premium alone may lift the long "
             "yields.</p>"
             "<p><b>Remember:</b> a positive premium can explain an upward curve, never a downward one.</p>")


# ---------------------------------------------------------------------------
# kurve-nullkost · Hvorfor terminlånet er gratis i dag og uten risiko
# ---------------------------------------------------------------------------
H_NULLKOST = hjelp3(
    "A forward loan is built from two bond trades today. You explain why it costs nothing now, why its terms are fixed and what can "
    "still move.",
    "You buy and sell for the same market value, so the net payment today is zero. Each ZCB pays its face value at maturity, whatever "
    "happens to yields. The rate you lock in is the forward rate.",
    "<p><b>Step 1: today.</b> Compare the market values of the two trades, not the face values.</p>"
    "<p><b>Step 2: the maturity dates.</b> Ask what each bond pays then and if a change in yields can alter it.</p>"
    "<p><b>Step 3: the time in between.</b> Separate the payments from the market value of the position. One of them is fixed, the "
    "other moves with yields.</p>")

statisk("kurve-nullkost-s01", tema="kurve", type="begrep", hjelp=H_NULLKOST,
        q="<p>A firm locks in a loan from the end of year 3 to the end of year 5 by trading ZCBs today. No money changes hands today. "
          "Why not?</p>",
        alternativer=[
            R("The ZCBs it buys cost exactly what the ZCBs it sells bring in"),
            F("The two ZCBs have the same face value, so the trades cancel", "With equal face values the longer bond brings in less than the "
              "shorter one costs. The firm must sell a larger face value."),
            F("A risk-free loan carries no interest until it is paid out", "Risk-free does not mean free of interest. The firm pays the "
              "forward rate. It is built into the larger face value it sells."),
            F("The lender is paid at the end of year 3 instead of today", "At the end of year 3 the firm receives the loan. It pays at the "
              "end of year 5, with interest."),
        ],
        kort="<p><b>Purchase and sale have the same market value today.</b> The firm chooses the face value it sells so that the sale pays "
             "for the purchase.</p>",
        full="<p><b>What the firm does.</b> It buys 3-year ZCBs, which will pay it the loan. It sells 5-year ZCBs, which will make it pay the "
             "loan back. The amount it sells is free to choose. It is chosen so that nothing is left to pay today.</p>"
             f"<p><b>Step 1: the purchase.</b> Say the loan is {tall(1_000_000)} and the yields are 2.7% for three years and 3.2% for five years. The "
             f"3-year ZCBs cost {tall(1_000_000)}/1.027<sup>3</sup> = {tall(923_185)}.</p>"
             f"<p><b>Step 2: the sale.</b> Sell 5-year ZCBs for {tall(923_185)} as well. Their face value is {tall(923_185)} × 1.032<sup>5</sup> = {tall(1_080_655)}.</p>"
             "<p><b>Step 3: today.</b> Money out and money in are equal, so the sum is zero.</p>"
             f"<p><b>Where the interest is.</b> The firm receives {tall(1_000_000)} in year 3 and pays {tall(1_080_655)} in year 5. The difference is the "
             "interest at the forward rate.</p>"
             "<p><b>Remember:</b> same market value today, different face values.</p>")

statisk("kurve-nullkost-s02", tema="kurve", type="begrep", hjelp=H_NULLKOST,
        q="<p>A firm has bought 2-year ZCBs and sold 4-year ZCBs for the same amount. It says: “The rate on our loan is fixed, whatever "
          "happens to interest rates.” Why is it right?</p>",
        alternativer=[
            R("Both bonds pay their face value at maturity, whatever yields do"),
            F("The prices of the two bonds always move by the same amount", "The longer bond moves more when yields change. The market value "
              "of the position does move. The payments at maturity do not."),
            F("The forward rate turns out to equal the short rate in the end", "The market rate can end anywhere. The firm is protected by the "
              "bonds it has traded, not by a correct forecast."),
            F("It can close the position without cost if yields should fall", "Closing the position costs money after a fall in yields. The "
              "firm is bound, which is exactly why its rate is fixed."),
        ],
        kort="<p><b>The face values are fixed.</b> In year 2 the firm receives one known amount. In year 4 it pays another. No yield enters "
             "those payments.</p>",
        full="<p><b>What can change and what cannot.</b> A risk-free ZCB is a promise of one amount on one date. Yields decide what others will "
             "pay for that promise on the way. They do not change the promise.</p>"
             "<p><b>Step 1: year 2.</b> The bonds the firm owns mature and pay their face value. That is the loan.</p>"
             "<p><b>Step 2: year 4.</b> The bonds it has sold mature and it pays their face value. That is the repayment.</p>"
             "<p><b>Step 3: the rate.</b> Loan and repayment are both known today, so the rate between them is known today too.</p>"
             "<p><b>What does move.</b> The market value of the position changes every day. It starts at zero. It becomes positive if all yields "
             "rise and negative if they all fall. This matters only if the firm closes the position early.</p>"
             "<p><b>Remember:</b> hold both bonds to maturity and the yields on the way play no part.</p>")

statisk("kurve-nullkost-s03", tema="kurve", type="begrep", hjelp=H_NULLKOST,
        q="<p>Risk-free ZCBs give a forward rate of 3.2% from year 1 to year 3. A bank offers you a loan for the same two years at 2.9%, fixed "
          "today and without fees. You can buy and sell ZCBs freely. How do you make a certain profit?</p>",
        alternativer=[
            R("Take the bank loan and build a forward deposit with ZCBs"),
            F("Take the bank loan and build a forward loan with ZCBs as well", "Then you borrow twice and earn nothing on the money. You "
              "need to place it at the higher rate."),
            F("Build a forward loan with ZCBs and place the money in the bank", "You would borrow at the higher rate and lend at the lower "
              "one. The bank also offers a loan, not a deposit."),
            F("You cannot, since nobody knows where rates will be in year 1", "Both rates are fixed today. The profit is the gap between them "
              "and does not depend on later rates."),
        ],
        kort="<p><b>Borrow at 2.9% and place at 3.2%.</b> Sell one-year ZCBs and buy 3-year ZCBs for the same amount. The bank loan pays the "
             "first and the second repays the bank with something left.</p>",
        full="<p><b>Why there can be only one rate.</b> With ZCBs anyone can borrow or lend between the two dates at the forward rate, at no "
             "cost today. A bank that quotes another rate can be traded against.</p>"
             "<p><b>Step 1: which side is cheap?</b> The bank lends at 2.9%. The bonds pay 3.2%. Borrow where it is cheap and lend where it "
             "is dear.</p>"
             "<p><b>Step 2: the deposit.</b> Sell one-year ZCBs and buy 3-year ZCBs for the same money. You pay in year 1 and receive in "
             "year 3.</p>"
             f"<p><b>Step 3: the dates.</b> In year 1 the bank loan of {tall(1_000_000)} pays the face value of the bonds you sold. In year 3 your "
             f"bonds pay {tall(1_000_000)} × 1.032<sup>2</sup> = {tall(1_065_024)}. The bank wants {tall(1_000_000)} × 1.029<sup>2</sup> = {tall(1_058_841)}.</p>"
             f"<p><b>Result:</b> {tall(6_183)} left in year 3, with no money and no risk at any other date.</p>"
             "<p><b>Remember:</b> a fixed loan rate that differs from the forward rate is an arbitrage.</p>")

statisk("kurve-nullkost-s04", tema="kurve", type="begrep", hjelp=H_NULLKOST,
        q="<p>Last month a firm locked in a forward loan with ZCBs at zero cost. Since then all yields have risen by the same amount. What has "
          "happened to the market value of its position?</p>",
        alternativer=[
            R("It is positive: new loans for the period are now dearer"),
            F("It is still zero: the terms of the loan have not changed", "The terms are the same and that is why the value moves. A right to "
              "borrow at the old rate is worth something when the new rate is higher."),
            F("It is negative: both bonds have fallen in price since then", "Both have fallen, but the firm has sold the long one. That one "
              "falls the most, so its debt shrinks more than its asset."),
            F("It is negative: the firm must now repay a larger amount", "The repayment is the face value it sold. It is fixed and does not "
              "follow the market."),
        ],
        kort="<p><b>Positive.</b> The firm owns the short bond and owes the long one. The long one falls the most when yields rise, so what it "
             "owes shrinks more than what it owns.</p>",
        full="<p><b>Zero at the start is not zero for ever.</b> The trades had the same value on the day they were made. Later the two bonds are "
             "priced at new yields.</p>"
             f"<p><b>Step 1: the loan.</b> Say the firm borrows {tall(1_000_000)} from year 2 to year 4 at yields of 2.4% and 3.0%. It owns 2-year ZCBs "
             f"with face value {tall(1_000_000)} and owes 4-year ZCBs with face value {tall(1_073_369)}.</p>"
             f"<p><b>Step 2: yields rise by one percentage point.</b> What it owns is worth {tall(1_000_000)}/1.034<sup>2</sup> = {tall(935_317)}. What it owes is "
             f"worth {tall(1_073_369)}/1.04<sup>4</sup> = {tall(917_520)}.</p>"
             f"<p><b>Step 3: the value.</b> {tall(935_317)} − {tall(917_520)} = {tall(17_797)}, a gain.</p>"
             "<p><b>Without numbers.</b> Everyone else must now pay a higher rate for the same loan. The firm holds the old and lower one.</p>"
             "<p><b>Remember:</b> the borrower gains when yields rise. The one who has locked in a deposit loses.</p>")


# ---------------------------------------------------------------------------
# kurve-forventet · Terminrenten mot den forventede kortrenten
# ---------------------------------------------------------------------------
H_FORVENTET = hjelp3(
    "The forward rate can be locked in today. The expected short rate is a forecast. You explain when the two are equal and why they often "
    "differ.",
    "Liquidity premium = f<sub>n</sub> − E(r<sub>n</sub>). It is zero under the expectations hypothesis, positive when short-term investors "
    "dominate and negative when long-term investors dominate.",
    "<p><b>Step 1: sort the rates.</b> One is known today, one is a forecast and one is known only when the year comes.</p>"
    "<p><b>Step 2: who carries a risk?</b> A short-term investor in a long bond does not know the price she can sell at. A long-term "
    "investor in short bonds does not know the next rate.</p>"
    "<p><b>Step 3: who must be paid?</b> The bond that is risky for the typical investor must promise more on average.</p>")

statisk("kurve-forventet-s01", tema="kurve", type="begrep", hjelp=H_FORVENTET,
        q="<p>The yield curve gives a forward rate of 4% for year 2. A friend says: “So the market expects a one-year rate of 4% next year.” "
          "When is that right?</p>",
        alternativer=[
            R("Only when the liquidity premium for year 2 is zero"),
            F("Always, because the forward rate can be locked in today", "You can lock it in, but that does not make it a forecast. It can "
              "include payment for risk."),
            F("Only when the yield curve slopes upward from year 1", "The slope places the forward rate above or below today's rate. It does not "
              "tell you if a premium is included."),
            F("Never, because forward rates are not known until next year", "The forward rate follows from today's yields, so it is known now. "
              "The short rate is the one you must wait for."),
        ],
        kort="<p><b>Only without a premium.</b> The forward rate is the expected rate plus the liquidity premium. The two are equal when the "
             "expectations hypothesis holds.</p>",
        full="<p><b>Three rates for the same year.</b> The forward rate f<sub>2</sub> is computed from today's yields and can be locked in now. The "
             "expected rate E(r<sub>2</sub>) is what the market believes. The short rate r<sub>2</sub> is what it turns out to be.</p>"
             "<p><b>Step 1: the link.</b> f<sub>2</sub> = E(r<sub>2</sub>) + premium.</p>"
             "<p><b>Step 2: a zero premium.</b> If investors do not care about risk, the premium is zero. Then a forward rate of 4% means an "
             "expected rate of 4%. This is the expectations hypothesis.</p>"
             "<p><b>Step 3: a premium.</b> If they ask for 0.5 percentage points, the expected rate is 3.5%. The curve and the forward rate are "
             "the same as before.</p>"
             "<p><b>And the outcome?</b> In neither case do you know what the rate will be. An expected rate is an average over many possible "
             "outcomes.</p>"
             "<p><b>Remember:</b> the forward rate is a price you can trade at. It is a forecast only without a premium.</p>")

statisk("kurve-forventet-s02", tema="kurve", type="begrep", hjelp=H_FORVENTET,
        q="<p>You have money to invest for one year. Why do you want a higher expected return on a risk-free two-year ZCB than on a risk-free "
          "one-year ZCB?</p>",
        alternativer=[
            R("You must sell it in a year at a price that nobody knows today"),
            F("The issuer is more likely to default in year 2 than in year 1", "Both bonds are risk-free, so neither can default. The risk is the "
              "price you get when you sell."),
            F("Your money is tied up for two years before you get it back", "You can sell after one year. What you do not know is what you will "
              "get."),
            F("Its price is lower today, so it has more room to fall", "The lower price only reflects that the payment comes later. You can "
              "invest the same amount in both bonds."),
        ],
        kort="<p><b>The selling price is uncertain.</b> In one year the two-year ZCB has one year left. Its price then depends on next year's "
             "one-year rate, which is unknown today.</p>",
        full="<p><b>Risk depends on your horizon.</b> Both bonds are certain if you hold them to maturity. Your horizon is one year, so only the "
             "one-year ZCB gives you a certain amount when you need it.</p>"
             f"<p><b>Step 1: the price today.</b> Say the two-year yield is 2.5%. A face value of {tall(1_000)} costs 951.814.</p>"
             f"<p><b>Step 2: the price in a year.</b> It is {tall(1_000)}/(1 + r<sub>2</sub>). If the one-year rate is 2% you get 980.392, a return of "
             "3.002%. If it is 4% you get 961.538, a return of 1.022%.</p>"
             "<p><b>Step 3: your demand.</b> You carry that risk only if the expected return is higher. When investors like you dominate the "
             "market, the forward rate must exceed the expected short rate. The gap is the liquidity premium.</p>"
             "<p><b>The opposite case.</b> An investor with a two-year horizon sees the two-year bond as the safe one.</p>"
             "<p><b>Remember:</b> a long bond is risky for a short-term investor, since she must sell it early.</p>")

statisk("kurve-forventet-s03", tema="kurve", type="begrep", hjelp=H_FORVENTET,
        q="<p>Long-term investors dominate a bond market. They dislike risk. How does the forward rate for year 2 compare with the one-year rate "
          "the market expects for that year?</p>",
        alternativer=[
            R("It is lower: they give up some return to avoid rolling over"),
            F("It is higher: they must be paid extra to hold long bonds", "That is how short-term investors think. For a long-term investor the "
              "long bond is the safe choice."),
            F("It is equal: over a long horizon only the average counts", "That is the expectations hypothesis, which ignores risk. These "
              "investors dislike not knowing next year's rate."),
            F("It is lower: they expect the short rate to fall over time", "The question compares the forward rate with the expected rate. "
              "An expected fall lowers both of them."),
        ],
        kort="<p><b>The forward rate is lower.</b> Rolling over short bonds means an unknown rate next year. To avoid that, long-term investors "
             "accept less on the long bond. The premium is negative.</p>",
        full="<p><b>Which bond is safe?</b> Take an investor who needs her money in two years. The two-year ZCB pays a known amount on that date. "
             "One-year ZCBs must be rolled over at a rate she learns in a year. For her the short bonds are risky.</p>"
             "<p><b>Step 1: what she demands.</b> She rolls over only if that pays more on average. So the expected short rate must be above the "
             "rate she can lock in.</p>"
             "<p><b>Step 2: what the market shows.</b> When such investors dominate, E(r<sub>2</sub>) &gt; f<sub>2</sub>. The premium f<sub>2</sub> "
             "− E(r<sub>2</sub>) is negative.</p>"
             "<p><b>Step 3: an example.</b> With a forward rate of 3% and a premium of −0.4 percentage points, the market expects 3.4%.</p>"
             "<p><b>The opposite case.</b> Short-term investors fear the selling price of long bonds. When they dominate, the forward rate is above "
             "the expected rate.</p>"
             "<p><b>Remember:</b> the investors who dominate decide which bond is risky and that bond must promise more.</p>")

statisk("kurve-forventet-s04", tema="kurve", type="begrep", hjelp=H_FORVENTET,
        q="<p>A firm needs a one-year loan in three years. The forward rate for that year contains a positive liquidity premium. The firm "
          "wonders if it should wait and borrow at the rate of that day. What is the best advice?</p>",
        alternativer=[
            R("Waiting is cheaper on average, but the rate is uncertain"),
            F("Waiting is cheaper for certain, since the premium is saved", "The premium is saved on average only. The actual rate is not known "
              "until the loan starts and it can end above the forward rate."),
            F("Locking in is cheaper on average, since the rate is known", "A known rate is safer, not cheaper. With a positive premium the "
              "locked-in rate is above the expected one."),
            F("Both cost the same on average, since the forward rate is fair", "Equal expected cost needs a premium of zero. Here the firm pays "
              "for certainty when it locks in."),
        ],
        kort="<p><b>Cheaper on average, but uncertain.</b> A positive premium means that the expected rate is below the forward rate. Locking in "
             "costs the premium and removes the risk.</p>",
        full="<p><b>Two ways to borrow.</b> The firm can lock in the forward rate with ZCBs today. Or it can wait and pay the one-year rate that "
             "applies when the loan starts.</p>"
             "<p><b>Step 1: compare the averages.</b> Premium = forward rate − expected rate. When the premium is positive, the expected rate is "
             "lower. With a forward rate of 4% and a premium of 0.5 percentage points, the firm expects to pay 3.5% if it waits.</p>"
             "<p><b>Step 2: compare the risk.</b> If it locks in, it pays 4% whatever happens. If it waits, the rate may be 2% or 6%.</p>"
             "<p><b>Step 3: the choice.</b> A firm that can live with a higher rate may wait and save money on average. A firm that would be in "
             "trouble at 6% should lock in. The premium is the price of that insurance.</p>"
             "<p><b>Remember:</b> an expected saving is not a certain one. Say both things on the exam.</p>")
