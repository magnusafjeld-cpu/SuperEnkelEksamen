# -*- coding: utf-8 -*-
"""FIE400 Investments, eksamensoppgaven om verdsetting av aksjer (/ov).

   ov-aksje1  et firma uten vekst velger mellom to prosjekter: avkastningskravet fra kursen,
              ROE eller vekst per periode, kursen med hvert prosjekt, PVGO, retten til å droppe
              et prosjekt, et prosjekt som blir utsatt, og hva nyhetene gjør med kurs og
              avkastning. Bygd etter vår 2025 oppgave 3 og vår 2023 oppgave 5.

   Konvensjoner (kursets): overskuddet vokser alt i år 1, E_t = E_0(1 + g)^t og D_t = d × E_t i
   samme år. En evigvarende rekke som starter i år n + 1, er verdt D/(r − g) i år n. Blir prosjektet
   droppet etter år T, betales utbyttet i år T som planlagt, og fra år T + 1 deles hele E_T ut
   uten vekst. Veksten kommer samme år som investeringen, så prosjektet lønner seg så lenge
   ROE er over r_E(1 + g)/(1 + r_E), litt under r_E. Den siste perioden ligger klart under begge.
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
    siste = "ingen forsøk"
    for _ in range(forsok):
        try:
            return lag(r)
        except Avvis as e:
            siste = str(e)
    raise Avvis(siste)


# ---------------------------------------------------------------- tall og tekst
def _b(x, v, d=3):
    """Beløp med valuta: «$52.500», «NOK 52.500», «NOK −2.812»."""
    return penger(x, d, "$") if v == "$" else v + NBSP + tall(x, d)


def _x(x, d=3):
    """Korteste form: 5, 6.5, 10.057."""
    for k in range(d + 1):
        if abs(x - rund(x, k)) < 1e-9:
            return tall(x, k)
    return tall(x, d)


def _k(x):
    """Kroner og øre: 6, 6.60, 13.75."""
    return tall(x, 0 if abs(x - round(x)) < 1e-9 else 2)


def _q(x):
    """Brøk til prosent i korteste form: 0.125 → «12.5%»."""
    return _x(x * 100, 3) + "%"


def _og(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _tab(hode, rader):
    ut = f'<table class="data"><tr><th>{hode[0]}</th>'
    # d er payout-graden. Overskriftene vises ellers med store bokstaver, og D er utbyttet.
    ut += "".join(f'<th style="text-align:right{";text-transform:none" if h == "d" else ""}">{h}</th>' for h in hode[1:]) + "</tr>"
    for rad in rader:
        ut += f"<tr><td>{rad[0]}</td>" + "".join(f'<td class="n">{c}</td>' for c in rad[1:]) + "</tr>"
    return ut + "</table>"


# ---------------------------------------------------------------- kontroll
def _summer(deler, total, d=3):
    if abs(sum(rund(x, d) for x in deler) - rund(total, d)) > 0.4 * 10 ** -d:
        raise Avvis("avrundede ledd summerer ikke")


def _stem(regnet, svar, d=3):
    if abs(rund(regnet, d) - rund(svar, d)) > 0.4 * 10 ** -d:
        raise Avvis("de viste tallene gir ikke svaret")


def _lik(a, b, tol=1e-7):
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise ValueError(f"kontrollen stemmer ikke: {a} mot {b}")


def _rydd(svar, feller):
    """Fjern None og to feller med samme tall. En felle for nær svaret avviser varianten."""
    ut = []
    for f in feller:
        if f is None:
            continue
        s = svar[f.i]
        t = STD_REL * abs(s.verdi) if s.rel is None and s.abs is None else max((s.rel or 0) * abs(s.verdi), s.abs or 0)
        if abs(f.verdi - s.verdi) <= 1.6 * t:
            raise Avvis("felle for nær svaret: " + str(f.tekst)[:40])
        if any(g.i == f.i and abs(g.verdi - f.verdi) <= 2 * t for g in ut):
            continue
        ut.append(f)
    return ut


# ---------------------------------------------------------------- prosjektene
# En fase er (siste år, utbytteandel, vekst). Siste år er None i den siste fasen.
def _baner(E0, faser, ar):
    """[(år, overskudd, utbytte)] for år 1 til ar."""
    ut, E = [], E0
    for t in range(1, ar + 1):
        slutt, d, g = next(f for f in faser if f[0] is None or t <= f[0])
        E *= 1 + g
        ut.append((t, E, d * E))
    return ut


def _pris(E0, r, faser):
    """Kursen i dag: hvert utbytte til og med nest siste fase, så Gordon."""
    n = max([f[0] for f in faser if f[0]] or [0])
    b = _baner(E0, faser, n)
    E = b[-1][1] if b else E0
    _, d, g = faser[-1]
    P = sum(D / (1 + r) ** t for t, _, D in b) + d * E * (1 + g) / (r - g) / (1 + r) ** n
    # Kontroll: summen av 2 000 år med utbytte, uten formler.
    _lik(P, sum(D / (1 + r) ** t for t, _, D in _baner(E0, faser, 2000)), 1e-6)
    return P


def _stopp(E0, r, faser, T_):
    """Kursen når prosjektet droppes etter år T_."""
    b = _baner(E0, faser, T_)
    E = b[-1][1] if b else E0
    return sum(D / (1 + r) ** t for t, _, D in b) + E / r / (1 + r) ** T_


def _aar(fra, til):
    if til is None:
        return "after that"
    if fra == til:
        return f"in year {fra}"
    return f"in years {fra} and {til}" if til == fra + 1 else f"in years {fra} to {til}"


def _aarkort(fra, til):
    if til is None:
        return f"from year {fra}"
    return f"year {fra}" if fra == til else f"years {fra} and {til}" if til == fra + 1 else f"years {fra} to {til}"


def _lop(verdier, slutter):
    """«0% in years 1 to 3<br>50% after that». Like verdier etter hverandre slås sammen."""
    grupper, fra = [], 1
    for i, (x, s) in enumerate(zip(verdier, slutter)):
        if grupper and abs(grupper[-1][0] - x) < 1e-12:
            grupper[-1][2] = s
        else:
            grupper.append([x, fra, s])
        fra = (s or 0) + 1
    if len(grupper) == 1:
        return f"{_q(grupper[0][0])} every year"
    return "<br>".join(f"{_q(x)} {_aar(a, b)}" for x, a, b in grupper)


# hva (a) gir, hva tabellen gir, vinkelen i (g), anbefalingen før og etter retten til å droppe, valuta, år med venting
_AKS = [
    ("eps", "vekst", "nyhet", "en", "NOK", 2),
    ("pe", "roe", "vekst", "snur", "$", 3),
    ("total", "vekst", "utsatt", "to", "NOK", 2),
    ("eps", "roe", "utbytte", "en", "$", 1),
    ("marked", "vekst", "vekst", "snur", "NOK", 3),
    ("pe", "vekst", "nyhet", "to", "$", 2),
    ("eps", "vekst", "utbytte", "snur", "NOK", 4),
    ("total", "roe", "nyhet", "snur", "$", 2),
    ("eps", "vekst", "vekst", "en", "$", 1),
    ("marked", "roe", "utsatt", "en", "NOK", 3),
    ("pe", "vekst", "utbytte", "to", "NOK", 2),
    ("eps", "roe", "utsatt", "snur", "$", 2),
]
_FIRMA = ["Kvitfjell Energy", "Solvik Medical", "Brevik Marine", "Tindra Foods", "Varde Software", "Lomsdal Paper",
          "Skarvli Tools", "Fjordheim Textiles", "Myrland Audio", "Eikeland Cycles", "Storhaug Packaging", "Haukedal Drones"]
# (E0, kurs uten vekst). Ingen av parene er brukt på en eksamen.
_PAR = [(6.6, 60), (4.5, 50), (12, 100), (5.5, 50), (9, 90), (3.6, 40), (7.2, 60), (15, 150), (18, 150), (4, 50), (6.4, 80),
        (2.7, 30), (8.8, 80), (13.5, 150), (7.5, 60), (9.6, 120), (4.4, 40), (10.8, 90), (5.6, 70), (12.6, 140)]


@oppgave("ov-aksje1", tema="aksje", tittel="Two growth projects: price, PVGO and the right to stop or wait",
         antall=12, sjanger="vekst", kilde="Spring 2025 Q3, Spring 2023 Q5")
def _(r):
    plan = _plan("ov-aksje1", _AKS)
    navn = _FIRMA[_NR.get("ov-aksje1", 0) % len(_FIRMA)]
    return _levert("ov-aksje1", _trekk(r, lambda q: _aksje(q, navn, *plan)))


def _aksje(r, navn, krav, gitt, vinkel, beste, v, k):
    # ---------- (a) avkastningskravet
    if krav == "pe":
        pe = r.choice([8, 10, 12.5])
        E0 = r.choice([3, 4, 6, 7, 9, 12])
        P0 = pe * E0
    else:
        E0, P0 = r.choice(_PAR)
        if v == "$" and P0 > 100:
            raise Avvis("dollarkursen er høy nok")
    kE = E0 / P0
    if (E0, P0) in {(20, 200), (5, 40), (3, 30), (8, 100), (6, 60), (8, 80), (10, 100), (25, 250)}:
        raise Avvis("tallene er brukt på en eksamen")

    # ---------- prosjektene
    n1 = r.choice([2, 3, 4])
    n2 = n1 + r.choice([2, 3])
    if gitt == "vekst":
        d1, g1 = r.choice([.5, .6, .7, .75, .8]), r.choice([.03, .04, .05, .06])
        roe1 = g1 / (1 - d1)
        dA, dB, dC = r.choice([0, .1, .2, .25]), r.choice([.4, .5, .6]), r.choice([.5, .6, .7])
        gA = gB = r.choice([.12, .13, .14, .15, .16])
        gC = r.choice([.02, .03, .04, .05])
        roer = [gA / (1 - dA), gB / (1 - dB), gC / (1 - dC)]
    else:
        d1, roe1 = r.choice([.5, .6, .7, .75, .8]), r.choice([.14, .15, .16, .18, .20])
        g1 = roe1 * (1 - d1)
        dA, dB, dC = r.choice([0, .1, .2, .25]), r.choice([.4, .5, .6]), r.choice([.5, .6, .7])
        roer = [r.choice([.14, .15, .16, .18, .20]), r.choice([.15, .16, .18, .20, .24]), r.choice([.05, .06, .07, .08])]
        gA, gB, gC = (R * (1 - d) for R, d in zip(roer, (dA, dB, dC)))
        if roer[0] == roer[1]:
            raise Avvis("to like perioder")
    if len({dA, dB}) < 2:
        raise Avvis("to like perioder")
    # Hele prosenter eller én desimal i tabellen og i svarene.
    for x in (g1, gA, gB, gC):
        if abs(x * 1000 - round(x * 1000)) > 1e-9:
            raise Avvis("veksten har for mange desimaler")
    if not kE + .02 < roe1 <= .22 or g1 > kE - .03 or gC > kE - .03 or min(abs(gA - kE), abs(gB - kE)) < .004:
        raise Avvis("prosjekt 1 eller veksten passer ikke")
    if not (roer[0] > kE + .015 and kE + .015 < roer[1] <= .36 and roer[2] < kE - .015):
        raise Avvis("ROE-mønsteret passer ikke")
    f1 = [(None, d1, g1)]
    f2 = [(n1, dA, gA), (n2, dB, gB), (None, dC, gC)]
    P1, P2 = _pris(E0, kE, f1), _pris(E0, kE, f2)
    pv1, pv2 = P1 - P0, P2 - P0
    if not 1.06 <= P1 / P0 <= 1.75 or not (P2 / P0 >= 1.03 or .75 <= P2 / P0 <= .95) or P2 / P0 > 1.75:
        raise Avvis("kursene er ikke realistiske")
    alle = {t: _stopp(E0, kE, f2, t) for t in range(0, 25)}
    T_ = max(alle, key=alle.get)
    PS = alle[n2]
    if T_ != n2 or PS / P2 < 1.02:
        raise Avvis("det lønner seg ikke klart å stoppe etter fase 2")
    # Prosjekt 1 skal aldri droppes: å stoppe er verre uansett når.
    if max(_stopp(E0, kE, f1, t) for t in range(0, 40)) > P1:
        raise Avvis("prosjekt 1 burde droppes")
    monster = "en" if P1 > PS else "snur" if P1 > P2 else "to"
    if monster != beste or min(abs(P1 / P2 - 1), abs(P1 / PS - 1)) < .02:
        raise Avvis("anbefalingen er en annen eller for knapp")
    PU = P0 + pv1 / (1 + kE) ** k
    _lik(PU, sum(E0 / (1 + kE) ** t for t in range(1, k + 1)) + P1 / (1 + kE) ** k)

    # ---------- casen
    e0, p0 = _b(E0, v, 0 if abs(E0 - round(E0)) < 1e-9 else 2), _b(P0, v, 0 if abs(P0 - round(P0)) < 1e-9 else 2)
    if krav == "eps":
        start = f"{navn} is financed with equity only. It has just earned {e0} per share and pays out all its earnings as dividends. It does not grow. The stock price is {p0}."
        eps_t = f"The earnings per share are {e0}"
    elif krav == "pe":
        start = (f"{navn} is financed with equity only. It has just earned {e0} per share and pays out all its earnings as dividends. It does not grow. The stock trades "
                 f"at a price-earnings ratio of {_x(pe)}, which is the price divided by the earnings per share it has just earned.")
        eps_t = f"The price is {_x(pe)} × {_k(E0)} = {_b(P0, v, 0 if abs(P0 - round(P0)) < 1e-9 else 2)}"
    else:
        aksjer = r.choice([20, 25, 40, 50, 80, 120])
        tot = E0 * aksjer
        if abs(tot - round(tot)) > 1e-9:
            raise Avvis("overskuddet er ikke et helt tall")
        if krav == "total":
            start = (f"{navn} is financed with equity only. It has just earned {_b(tot, v, 0)} million and has {aksjer} million shares. It pays out all its earnings as dividends "
                     f"and does not grow. The stock price is {p0}.")
        else:
            start = (f"{navn} is financed with equity only. It has just earned {_b(tot, v, 0)} million and has {aksjer} million shares. It pays out all its earnings as dividends "
                     f"and does not grow. The market value of all the shares is {_b(P0 * aksjer, v, 0)} million.")
        eps_t = f"The earnings per share are {tall(tot, 0)}/{aksjer} = {_b(E0, v, 0 if abs(E0 - round(E0)) < 1e-9 else 2)}"
        if krav == "marked":
            eps_t += f" and the price per share is {tall(P0 * aksjer, 0)}/{aksjer} = {p0}"
    slutter = [n1, n2, None]
    kol3 = "Growth in earnings" if gitt == "vekst" else "ROE on new investment"
    rader = [["1", _lop([d1], [None]), _lop([g1 if gitt == "vekst" else roe1], [None])],
             ["2", _lop([dA, dB, dC], slutter), _lop([gA, gB, gC] if gitt == "vekst" else roer, slutter)]]
    prosjekttab = ('<table class="data"><tr><th>Project</th><th>Payout ratio</th><th>' + kol3 + "</th></tr>"
                   + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in rad) + "</tr>" for rad in rader) + "</table>")
    case = (f"<p>{start}</p><p>{navn} can finance one of two projects by paying out less. The projects do not change the risk of the firm or its cost of equity:</p>"
            f"{prosjekttab}"
            f"<p>The payout ratio d is the share of the earnings paid out as dividends. {'ROE is the return on equity the firm gets on the earnings it keeps. ' if gitt == 'roe' else 'The growth in earnings is called g. '}"
            f"With a project the earnings grow already in year 1, even though all of this year's earnings have been paid out. Give answers with three decimals.</p>")

    # ================= (a)
    sv_a = [T("Cost of equity r<sub>E</sub>", kE * 100, "%", rel=0.002, abs=0.051)]
    gal_pe = P0 / E0
    del_a = tall_del(
        "a", poeng=2, q=f"<p>What is the cost of equity r<sub>E</sub> of {navn}?</p>", svar=sv_a,
        kort=f"<p><b>r<sub>E</sub> = {_q(kE)}.</b> Without growth the dividend is {_k(E0)} for ever, so P<sub>0</sub> = D/r<sub>E</sub> and r<sub>E</sub> = {_k(E0)}/{_k(P0)}.</p>",
        losning=(f"<p>Without growth everything is paid out, so the dividend equals the earnings and stays the same for ever. The price is then a perpetuity.</p>"
                 f"<p><b>Step 1: per share.</b> {eps_t}.</p>"
                 f"<p><b>Step 2: solve for the return.</b> P<sub>0</sub> = D/r<sub>E</sub>, so r<sub>E</sub> = {_k(E0)}/{_k(P0)} = <b>{_q(kE)}</b>.</p>"
                 f"<p><b>Check.</b> {_k(E0)}/{_x(kE, 4)} = {_k(P0)}, the price today.</p>"
                 f"<p><b>Remember:</b> this works only because the firm does not grow. With growth the price is D<sub>1</sub>/(r<sub>E</sub> − g).</p>"),
        feller=_rydd(sv_a, [
            Felle(gal_pe, "You divided the price by the earnings. That is the price-earnings ratio, not a return.") if abs(gal_pe - kE * 100) > 0.3 else None,
            Felle(tot / P0 * 100, "You divided the total earnings by the price of one share. Use the same basis for both.") if krav == "total" and abs(tot / P0 * 100 - kE * 100) > 0.3 else None,
        ]))
    fra_a = f"From (a): r<sub>E</sub> = {_q(kE)}."

    # ================= (b)
    per = [_aarkort(1, n1), _aarkort(n1 + 1, n2), _aarkort(n2 + 1, None)]
    ds, gs = [dA, dB, dC], [gA, gB, gC]
    lonn = f"creates value in years 1 to {n2} and destroys value from year {n2 + 1}"
    if gitt == "vekst":
        sv_b = [T(f"ROE, {p}", R * 100, "%", rel=0.002, abs=0.051) for p, R in zip(per, roer)]
        q_b = (f"<p>Find the return on equity (ROE) on the earnings {navn} keeps in project 2, for each of the three periods. In which periods does the project create value and in "
               f"which does it destroy value? Why?</p>")
        kort_tall = _og([_x(rund(R * 100, 3), 3) + "%" for R in roer])
        regn = "".join(f"<li><b>{p[0].upper() + p[1:]}:</b> {_q(g)}/(1 − {_x(d)}) = <b>{_x(rund(R * 100, 3), 3)}%</b>, {'above' if R > kE else 'below'} {_q(kE)}</li>"
                       for p, g, d, R in zip(per, gs, ds, roer))
        los_b = (f"<p>Growth is paid for with the earnings the firm keeps: g = ROE × (1 − d). So ROE = g/(1 − d). This is not on the formula sheet.</p>"
                 f"<p><b>Step 1: ROE in each period.</b></p><ul>{regn}</ul>")
        fe_b = []
        for j, (g, d) in enumerate(zip(gs, ds)):
            if d:
                fe_b.append(Felle(g / d * 100, "You divided by the payout ratio. Divide by the share of the earnings the firm keeps.", j) if abs(d - .5) > 1e-9 else None)
                fe_b.append(Felle(g * 100, "This is the growth rate. ROE is the growth divided by the share of the earnings the firm keeps.", j))
        kort_b = f"<p><b>ROE is {kort_tall}.</b> ROE = g/(1 − d). The cost of equity is {_q(kE)}. ROE is higher until year {n2}, so the project {lonn}.</p>"
        fra_b = f"From (b): ROE in project 2 is {_og([f'{_x(rund(R * 100, 3), 3)}% ({p})' for R, p in zip(roer, per)])}."
    else:
        sv_b = [T(f"Growth, {p}", g * 100, "%", rel=0.002, abs=0.051) for p, g in zip(per, gs)]
        q_b = ("<p>Find the growth rate of the earnings in project 2 for each of the three periods. In which periods does the project create value and in which does it destroy "
               "value? Why?</p>")
        kort_tall = _og([_q(g) for g in gs])
        regn = "".join(f"<li><b>{p[0].upper() + p[1:]}:</b> {_q(R)} × (1 − {_x(d)}) = <b>{_q(g)}</b>. ROE is {'above' if R > kE else 'below'} {_q(kE)}</li>"
                       for p, g, d, R in zip(per, gs, ds, roer))
        los_b = (f"<p>Growth is paid for with the earnings the firm keeps. Each {v if v == 'NOK' else 'dollar'} it keeps earns ROE, so g = ROE × (1 − d). This is not on the formula sheet.</p>"
                 f"<p><b>Step 1: growth in each period.</b></p><ul>{regn}</ul>")
        fe_b = []
        for j, (R, d) in enumerate(zip(roer, ds)):
            if d:
                fe_b.append(Felle(R * d * 100, "You multiplied ROE by the payout ratio. Use the share of the earnings the firm keeps.", j) if abs(d - .5) > 1e-9 else None)
                fe_b.append(Felle(R * 100, "This is ROE. The earnings grow only on the part the firm keeps.", j))
        kort_b = (f"<p><b>Growth is {kort_tall}.</b> g = ROE × (1 − d). The cost of equity is {_q(kE)}. ROE is higher until year {n2}, so the project {lonn}.</p>")
        fra_b = f"From (b): growth in project 2 is {_og([f'{_q(g)} ({p})' for g, p in zip(gs, per)])}."
    del_b = blandet_del(
        "b", poeng=5, tall_poeng=3, q=q_b, gitt=f"<p>{fra_a}</p>", svar=sv_b,
        tekst_ledd="When does project 2 create value and when does it destroy value? Why?",
        kort=kort_b,
        losning=(f"{los_b}<p><b>Step 2: compare with r<sub>E</sub>.</b> The shareholders could earn {_q(kE)} elsewhere at the same risk. Keeping money creates value only when the firm earns "
                 f"more than that. Project 2 {lonn}.</p>"
                 f"<p><b>Typical mistake:</b> judging a project by its growth. The firm grows after year {n2} too, but at an ROE that is too low.</p>"
                 f"<p><b>Remember:</b> compare ROE with r<sub>E</sub>, never g with r<sub>E</sub>.</p>"),
        kriterier=[f"Compares ROE with the cost of equity of {_q(kE)} in each period (1 p)",
                   f"Concludes that project 2 {lonn} (1 p)"],
        feller=_rydd(sv_b, fe_b))

    # ================= (c)
    D1 = d1 * E0 * (1 + g1)
    b2 = _baner(E0, f2, n2 + 1)
    pvs = [D / (1 + kE) ** t for t, _, D in b2[:n2]]
    TV = b2[n2][2] / (kE - gC)
    pvT = TV / (1 + kE) ** n2
    _summer(pvs + [pvT], P2)
    _stem(rund(D1, 4) / (kE - g1), P1)
    _stem(rund(b2[n2][2], 4) / (kE - gC), TV)
    _stem(rund(TV, 3) / (1 + kE) ** n2, pvT)
    for t, E, D in b2:
        dd = next(f for f in f2 if f[0] is None or t <= f[0])[1]
        _stem(dd * rund(E, 4), D, 4)
    diverg = _q(g1)
    tabrader = [[str(t), tall(E, 4), _q(next(f for f in f2 if f[0] is None or t <= f[0])[1]), tall(D, 4), tall(D / (1 + kE) ** t, 3)] for t, E, D in b2[:n2]]
    tabrader.append([f"{n2 + 1} and later", tall(b2[n2][1], 4), _q(dC), tall(b2[n2][2], 4), tall(pvT, 3)])
    tabrader.append(["<b>Price</b>", "", "", "", f"<b>{tall(P2, 3)}</b>"])
    # feller: utbyttet regnet av fjorårets overskudd, D_t = d_t × E_(t − 1)
    forrige = [E0] + [E for _, E, _ in b2]
    P2sein = (sum(next(f for f in f2 if f[0] is None or t <= f[0])[1] * forrige[t - 1] / (1 + kE) ** t for t in range(1, n2 + 1))
              + dC * forrige[n2] / (kE - gC) / (1 + kE) ** n2)
    sv_c = [T("Price with project 1", P1, v, rel=0.002), T("Price with project 2", P2, v, rel=0.002)]
    git_c = f"<p>{fra_a}{' ' + fra_b if gitt == 'roe' else ''}</p>"
    g1forst = f"Growth is {_q(roe1)} × (1 − {_x(d1)}) = {_q(g1)}. " if gitt == "roe" else ""
    del_c = tall_del(
        "c", poeng=7, q=f"<p>What is the stock price of {navn} today with project 1? What is it with project 2?</p>", gitt=git_c, svar=sv_c,
        kort=(f"<p><b>Project 1: {_b(P1, v)}. Project 2: {_b(P2, v)}.</b> Project 1 is {tall(D1, 4)}/({_q(kE)} − {diverg}). Project 2 is the dividends to year {n2} plus the value in year {n2} "
              f"of all later dividends, {tall(TV, 3)}, discounted {n2} years.</p>"),
        losning=(f"<p>The price is the present value of all dividends. The dividend is the payout ratio times the earnings of the same year, and the earnings grow from year 1.</p>".replace(", and the", ". The")
                 + f"<p><b>Step 1: project 1.</b> {g1forst}The first dividend is D<sub>1</sub> = {_x(d1)} × {_k(E0)} × {_x(1 + g1, 4)} = {tall(D1, 4)}. It grows at {_q(g1)} for ever, so "
                   f"P<sub>0</sub> = {tall(D1, 4)}/({_x(kE, 4)} − {_x(g1, 4)}) = <b>{_b(P1, v)}</b>.</p>"
                   f"<p><b>Step 2: project 2, year by year.</b> Let the earnings per share (EPS) grow, multiply by the payout ratio d and discount at {_q(kE)} to get the present value (PV):</p>"
                   f"{_tab(['Year', 'EPS', 'd', 'Dividend', 'PV'], tabrader)}"
                   f"<p><b>Step 3: the last row.</b> From year {n2 + 1} the dividend grows at {_q(gC)} for ever. In year {n2} that is worth {tall(b2[n2][2], 4)}/({_x(kE, 4)} − {_x(gC, 4)}) = {tall(TV, 3)}. "
                   f"Discount it {n2} years: {tall(TV, 3)}/{_x(1 + kE, 4)}<sup>{n2}</sup> = {tall(pvT, 3)}. The price is <b>{_b(P2, v)}</b>.</p>"
                   f"<p><b>Typical mistake:</b> discounting the last row {n2 + 1} years. The formula gives the value one year before the first dividend.</p>"
                   f"<p><b>Remember:</b> write the earnings first, then the dividends, then the present values.</p>"),
        feller=_rydd(sv_c, [
            Felle(d1 * E0 / (kE - g1), "You used this year's earnings for the first dividend. The earnings grow already in year 1.", 0),
            Felle(E0 * (1 + g1) / (kE - g1), "You paid out all the earnings. With project 1 the firm pays out only a part.", 0),
            Felle(D1 / kE, "You left the growth out of the formula. A growing perpetuity divides by r − g.", 0),
            Felle(sum(pvs) + TV / (1 + kE) ** (n2 + 1), f"You discounted the growing perpetuity {n2 + 1} years. Its value is in year {n2}, one year before the first dividend.", 1),
            Felle(sum(pvs) + b2[n2 - 1][2] / (kE - gC) / (1 + kE) ** n2, f"You used the dividend in year {n2} as the first one in the perpetuity. The first one comes in year {n2 + 1}.", 1),
            Felle(P2sein, "You used last year's earnings for each dividend. The earnings grow already in year 1.", 1),
            Felle(P2 / (1 + gA), "You let the earnings grow from year 2. They grow already in year 1.", 1),
            Felle(sum(pvs), f"You left out all dividends after year {n2}.", 1),
        ]))
    fra_c = f"From (c): the price is {_b(P1, v)} with project 1 and {_b(P2, v)} with project 2."

    # ================= (d)
    valg = 1 if P1 > P2 else 2
    hoy, lav = max(pv1, pv2), min(pv1, pv2)
    sv_d = [T("PVGO, project 1", pv1, v, abs=0.002 * P1), T("PVGO, project 2", pv2, v, abs=0.002 * P2)]
    _stem(rund(P1, 3) - P0, pv1)
    _stem(rund(P2, 3) - P0, pv2)
    neg = pv2 < 0
    p0r = f"{_x(pe)} × {_k(E0)} = {_k(P0)}" if krav == "pe" else f"{tall(P0 * aksjer, 0)}/{aksjer} = {_k(P0)}" if krav == "marked" else _k(P0)
    p0t = f" The price without a project is {_x(pe)} × {_k(E0)} = {_k(P0)}." if krav == "pe" else f" The price without a project is {tall(P0 * aksjer, 0)}/{aksjer} = {_k(P0)}." if krav == "marked" else ""
    del_d = blandet_del(
        "d", poeng=3, tall_poeng=2,
        q="<p>What is the present value of growth opportunities (PVGO) per share with each project? Which project do you recommend? Why?</p>",
        gitt=f"<p>{fra_c}</p>", svar=sv_d, tekst_ledd="Which project do you recommend? Why?",
        kort=(f"<p><b>Project 1: {_b(pv1, v)}. Project 2: {_b(pv2, v)}.</b> PVGO is the price with the project minus the price without growth, {_k(P0)}. Recommend project {valg}: it adds the "
              f"most value per share.</p>"),
        losning=(f"<p>PVGO is what the growth is worth: the price with the project minus the price if the firm never grows. It is not on the formula sheet.{p0t}</p>"
                 f"<p><b>Step 1: project 1.</b> {tall(P1, 3)} − {_k(P0)} = <b>{_b(pv1, v)}</b>.</p>"
                 f"<p><b>Step 2: project 2.</b> {tall(P2, 3)} − {_k(P0)} = <b>{_b(pv2, v)}</b>.</p>"
                 f"<p><b>Step 3: recommend.</b> Only one project can be financed, so take the one with the highest PVGO: <b>project {valg}</b>. "
                 f"{'Project 2 is worse than doing nothing: the bad years at the end cost more than the good years give.' if neg else 'Both projects are better than doing nothing.'}</p>"
                 f"<p><b>Typical mistake:</b> subtracting the project's own earnings in year 1 divided by r<sub>E</sub>. Without a project the earnings stay at {_k(E0)}, so subtract {_k(P0)} both times.</p>"
                 f"<p><b>Remember:</b> the project with the highest price is also the one with the highest PVGO.</p>"),
        kriterier=[f"Recommends project {valg}, because it has the highest PVGO (or the highest price) (1 p)"],
        feller=_rydd(sv_d, [
            Felle(P1 - E0 * (1 + g1) / kE, f"You subtracted the project's earnings in year 1 divided by r. Without a project the earnings stay at {_k(E0)}.", 0),
            Felle(P1, "This is the whole price. PVGO is only the part that comes from growth.", 0),
            Felle(P2 - E0 * (1 + gA) / kE, f"You subtracted the project's earnings in year 1 divided by r. Without a project the earnings stay at {_k(E0)}.", 1),
            Felle(P2, "This is the whole price. PVGO is only the part that comes from growth.", 1),
        ]))

    # ================= (e)
    ET = b2[n2 - 1][1]
    vT = ET / kE
    pvS = vT / (1 + kE) ** n2
    _summer(pvs + [pvS], PS)
    _stem(rund(ET, 4) / kE, vT)
    _stem(rund(vT, 3) / (1 + kE) ** n2, pvS)
    if vT < TV * 1.01:
        raise Avvis("verdien av å stoppe er for lik")
    valg2 = 1 if P1 > PS else 2
    sv_e = [T("Abandon after year", float(n2), "", abs=0.01), T("Price with project 2 and the right to abandon", PS, v, rel=0.002)]
    full = PS - b2[n2 - 1][2] / (1 + kE) ** n2 + ET / (1 + kE) ** n2
    skifte = ("The recommendation changes" if valg2 != valg else "The recommendation is the same as before")
    roe_t = [_x(rund(R * 100, 3), 3) + "%" for R in roer]
    if gitt == "vekst":
        git_e = f"<p>{fra_a} {fra_b} {fra_c}</p>"
    else:
        git_e = f"<p>{fra_a} {fra_b} {fra_c}</p>"
    vist = pvs if len(pvs) <= 5 else pvs
    ledd = " + ".join(tall(x, 3) for x in vist if x > 1e-9)
    del_e = blandet_del(
        "e", poeng=5, tall_poeng=3,
        q=(f"<p>{navn} can now abandon a project at the end of any year. It still pays the planned dividend that year. After that it invests no more, pays out all its earnings as dividends and "
           f"does not grow. An abandoned project cannot start again. After which year should the firm abandon project 2? What is the stock price today with project 2 then?</p>"
           f"<p>Why should it stop at that point? Which of the two projects do you recommend now?</p>"),
        gitt=git_e, svar=sv_e,
        tekst_ledd="Why should the firm stop at that point? Which project do you recommend now?",
        kort=(f"<p><b>Abandon after year {n2}. The price is {_b(PS, v)}.</b> From then on ROE ({roe_t[2]}) is below r<sub>E</sub> ({_q(kE)}), so the money is worth more as dividends. "
              f"Project 1 is worth {tall(P1, 3)}, so recommend project {valg2}.</p>"),
        losning=(f"<p>The firm should go on as long as the money it keeps earns more than the shareholders can get elsewhere.</p>"
                 f"<p><b>Step 1: when?</b> ROE in project 2 is {roe_t[0]} and {roe_t[1]} up to year {n2}, above {_q(kE)}. From year {n2 + 1} it is only {roe_t[2]}. Stop at the end of year {n2}.</p>"
                 f"<p><b>Step 2: value in year {n2}.</b> The firm then pays out all its earnings every year. They stay at the level of year {n2}, {tall(ET, 4)}. That is worth {tall(ET, 4)}/{_x(kE, 4)} = "
                 f"{tall(vT, 3)} in year {n2}. Going on is worth only {tall(TV, 3)}.</p>"
                 f"<p><b>Step 3: price today.</b> The dividends up to year {n2} are as in (c): {ledd} + {tall(vT, 3)}/{_x(1 + kE, 4)}<sup>{n2}</sup> = {tall(sum(pvs), 3)} + {tall(pvS, 3)} = "
                 f"<b>{_b(PS, v)}</b>.</p>"
                 f"<p><b>Step 4: recommend.</b> Project 1 has an ROE of {_q(roe1)} for ever, so the firm never abandons it. Its price is still {tall(P1, 3)}. That is {'more' if valg2 == 1 else 'less'} than "
                 f"{tall(PS, 3)}, so recommend <b>project {valg2}</b>. {skifte}.</p>"
                 f"<p><b>Typical mistake:</b> paying out all the earnings already in year {n2}. The firm still invests that year, so the full payout starts in year {n2 + 1}.</p>"
                 f"<p><b>Remember:</b> a right you can choose to use is never worth less than zero.</p>"),
        kriterier=[f"Explains the timing: from year {n2 + 1} ROE is below the cost of equity, so shareholders get more from dividends than from new investment (1 p)",
                   f"Recommends project {valg2}, because its price is the highest: {tall(P1, 3)} with project 1 against {tall(PS, 3)} with project 2 (1 p)"],
        feller=_rydd(sv_e, [
            Felle(float(n2 + 1), f"That is one year too late. In year {n2 + 1} the firm already invests at an ROE below the cost of equity.", 0),
            Felle(float(n1), f"That is too early. After year {n1} ROE is still above the cost of equity.", 0),
            Felle(P2, "This is the price when the firm never abandons the project.", 1),
            Felle(full, f"You paid out all the earnings already in year {n2}. The firm still invests that year.", 1),
            Felle(alle[n1], f"You stopped after year {n1}. ROE is still above the cost of equity then.", 1),
            Felle(P0, "This is the price if the firm never starts the project.", 1),
        ]))
    _stem(sum(rund(x, 3) for x in pvs), sum(pvs))
    _stem(rund(sum(pvs), 3) + rund(pvS, 3), PS)

    # ================= (f)
    disk = pv1 / (1 + kE) ** k
    _stem(rund(pv1, 3) / (1 + kE) ** k, disk)
    _stem(P0 + rund(disk, 3), PU)
    aar_k = f"{k} year" + ("" if k == 1 else "s")
    sv_f = [T("Stock price today", PU, v, rel=0.002)]
    kf = f"<sup>{k}</sup>" if k > 1 else ""
    vent = " + ".join(f"{_k(E0)}/{_x(1 + kE, 4)}{f'<sup>{t}</sup>' if t > 1 else ''}" for t in range(1, k + 1))
    del_f = blandet_del(
        "f", poeng=4, tall_poeng=2,
        q=(f"<p>Suppose {navn} chooses project 1 but needs {aar_k} to prepare it. Until then it pays out all its earnings and does not grow. From year {k + 1} the payout ratio and the {'growth' if gitt == 'vekst' else 'ROE'} are as in the "
           f"table. What is the stock price today?</p><p>Which part of the price in (c) does the wait change? Which part does it leave alone? Explain why.</p>"),
        gitt=f"<p>{fra_a} From (c): the price is {_b(P1, v)} with project 1.</p>", svar=sv_f,
        tekst_ledd="Which part of the price does the wait change? Which part does it leave alone? Why?",
        kort=(f"<p><b>{_b(PU, v)}.</b> The price without growth, {_k(P0)}, is not affected: the dividends are the same while the firm waits. Only the PVGO of {tall(pv1, 3)} comes {aar_k} later: "
              f"{_k(P0)} + {tall(pv1, 3)}/{_x(1 + kE, 4)}{kf}.</p>"),
        losning=(f"<p>Split the price in two: what the firm is worth without growth and what the growth adds (PVGO).</p>"
                 f"<p><b>Step 1: the part that stays.</b> Without growth the stock is worth {p0r}. The firm pays {_k(E0)} a year while it waits, as it does today, so this part does not change.</p>"
                 f"<p><b>Step 2: the part that moves.</b> In {aar_k} the firm is where it is today, and project 1 then adds {tall(P1, 3)} − {_k(P0)} = {tall(pv1, 3)}. Today that is worth "
                 f"{tall(pv1, 3)}/{_x(1 + kE, 4)}{kf} = {tall(disk, 3)}.</p>".replace("today, and project", "today. Project")
                 + f"<p><b>Step 3: add.</b> {_k(P0)} + {tall(disk, 3)} = <b>{_b(PU, v)}</b>.</p>"
                 f"<p><b>Check.</b> Dividends while you wait plus the price in year {k}: {vent} + {tall(P1, 3)}/{_x(1 + kE, 4)}{kf} = {tall(PU, 3)}.</p>"
                 f"<p><b>Remember:</b> waiting costs money only because the project creates value. With a negative PVGO, waiting would raise the price.</p>"),
        kriterier=[f"Says that only the value of growth (PVGO) changes: it comes {aar_k} later, so it is discounted {aar_k} more (1 p)",
                   "Says that the value without growth is not affected, because the firm pays the same dividends while it waits (1 p)"],
        feller=_rydd(sv_f, [
            Felle(P1 / (1 + kE) ** k, f"You discounted the whole price {aar_k}. The firm pays dividends while it waits.", 0),
            Felle(P1, "This is the price when the project starts at once.", 0),
            Felle(P0, "This is the price if the firm never starts the project.", 0),
            Felle(P0 + pv1 / (1 + kE) ** (k + 1), f"You discounted PVGO {k + 1} years. After {aar_k} the firm is where it is today, so discount {aar_k}.", 0),
            Felle(P0 + pv1 / (1 + kE) ** (k - 1), f"You discounted PVGO {k - 1} year{'' if k == 2 else 's'}. The project is {aar_k} later than in (c).", 0) if k > 1 else None,
        ]))

    # ================= (g)
    del_g = _vinkel(vinkel, dict(navn=navn, v=v, kE=kE, E0=E0, P0=P0, P1=P1, P2=P2, PU=PU, pv1=pv1, roe1=roe1, roe3=roer[2], g1=g1, gC=gC, d1=d1, D1=D1, n2=n2, k=k,
                                 fra_a=fra_a, valg=valg, aar_k=aar_k))
    return ovelse(case, [del_a, del_b, del_c, del_d, del_e, del_f, del_g])


def _vinkel(vinkel, z):
    """Del (g): hva nyheter og vekst gjør med kurs og avkastning. Alltid 3 poeng og ingen regning."""
    navn, v, kE, P0, P1, PU = z["navn"], z["v"], z["kE"], z["P0"], z["P1"], z["PU"]
    p0, r_ = _k(P0), _q(kE)
    krone = "krone" if v == "NOK" else "dollar"
    dy = z["D1"] / P1
    if vinkel == "nyhet":
        _stem(dy * 100 + z["g1"] * 100, kE * 100)
        return tekst_del(
            "g", poeng=3,
            q=(f"<p>The market does not expect any project. Today {navn} announces project 1, which starts at once. What happens to the stock price? You buy the stock right after the news. What yearly "
               f"return can you expect? Why is it not the ROE of the project, {_q(z['roe1'])}? Explain intuitively.</p>"),
            setninger="Answer in at most four sentences.",
            gitt=f"<p>{z['fra_a']} From (c): the price is {_b(P1, v)} with project 1.</p>",
            kort=(f"<p>The price jumps at once from {p0} to {tall(P1, 3)}, by the PVGO of the project. After that you can expect {r_} a year, the cost of equity. The high ROE is already in the price "
                  f"you pay, so the gain goes to those who owned the stock before the news.</p>"),
            losning=(f"<p><b>The price.</b> The stock price is the present value of all future dividends. New and better dividends change it the moment the market hears about them. The price goes to "
                     f"{tall(P1, 3)} at once. It does not climb there over the years.</p>"
                     f"<p><b>Your return.</b> At {tall(P1, 3)} the future dividends give exactly {r_} a year. That is how the price was found. You pay full value for the project, so you earn the normal "
                     f"return for the risk.</p>"
                     f"<p><b>Check with numbers.</b> Dividend yield plus growth is {tall(z['D1'], 4)}/{tall(P1, 3)} + {_q(z['g1'])} = {pst(dy, 3)} + {_q(z['g1'])} = {r_}.</p>"
                     f"<p><b>Typical mistake:</b> mixing up the return on the firm's investment (ROE) with the return on the stock.</p>"
                     f"<p><b>Remember:</b> good news raises the price today, not the expected return after today.</p>"),
            kriterier=["Says that the price jumps at once to the value with the project (up by PVGO) (1 p)",
                       f"Says that a buyer after the news can expect the cost of equity, {r_} a year (1 p)",
                       "Explains why: the value of the project is already in the price, so the gain goes to those who owned the stock before the news (1 p)"])
    if vinkel == "vekst":
        roe3 = _x(rund(z["roe3"] * 100, 3), 3) + "%"
        return tekst_del(
            "g", poeng=3,
            q=(f"<p>In project 2 the earnings keep growing by {_q(z['gC'])} a year after year {z['n2']}. That growth lowers the stock price today. Explain intuitively how growth can destroy value. "
               f"When does growth create value?</p>"),
            setninger="Answer in at most four sentences.",
            gitt=f"<p>{z['fra_a']} From (b): after year {z['n2']} project 2 has an ROE of {roe3}.</p>",
            kort=(f"<p>Growth is not free: the firm pays for it by keeping earnings that you could have had as dividends. After year {z['n2']} that money earns only {roe3}, while you could earn {r_} "
                  f"elsewhere at the same risk. So each {krone} the firm keeps is worth less than a {krone} paid out. Growth creates value only when ROE is higher than r<sub>E</sub>.</p>"),
            losning=(f"<p><b>What growth costs.</b> To grow, the firm keeps a part of the earnings. Your dividend falls today, and in return you get higher dividends later.</p>"
                     f"<p><b>What growth gives.</b> The money earns ROE. If ROE is {roe3} and you require {r_}, the later dividends do not make up for what you gave up.</p>"
                     f"<p><b>The break-even point.</b> With ROE equal to the required return it does not matter whether the firm grows or pays out. Above it, growth adds value. Below it, growth destroys value.</p>"
                     f"<p><b>Typical mistake:</b> thinking that higher earnings always mean a higher price. The earnings grow because the shareholders put in more money.</p>"
                     f"<p><b>Remember:</b> it is not growth that creates value. It is growth at an ROE above r<sub>E</sub>.</p>").replace("falls today, and in return", "falls today. In return"),
            kriterier=["Says that growth is paid for with earnings the firm keeps, so the dividends are lower first (1 p)",
                       f"Compares the returns: the money earns {roe3}, below the {r_} shareholders could get elsewhere at the same risk (1 p)",
                       "Concludes that growth creates value only when ROE is higher than the cost of equity (1 p)"])
    if vinkel == "utsatt":
        return tekst_del(
            "g", poeng=3,
            q=(f"<p>The market expects project 1 to start at once, so the stock trades at the price from (c). Today {navn} says that the project will start {z['aar_k']} later, as in (f). What happens to "
               f"the stock price? What yearly return can you expect if you buy after the news? Explain intuitively.</p>"),
            setninger="Answer in at most four sentences.",
            gitt=f"<p>{z['fra_a']} From (c): the price is {_b(P1, v)} when project 1 starts at once. From (f): it is {_b(PU, v)} when it starts {z['aar_k']} later.</p>",
            kort=(f"<p>The price falls at once from {tall(P1, 3)} to {tall(PU, 3)}, because the growth comes later and is worth less today. After the news you can again expect {r_} a year, the cost of "
                  f"equity. The bad news is already in the lower price, so only those who owned the stock before the news lose.</p>"),
            losning=(f"<p><b>The price.</b> It is the present value of all future dividends. The delay moves the value of growth {z['aar_k']} further away, so the price drops the moment the market hears it.</p>"
                     f"<p><b>Your return.</b> A buyer after the news pays the lower price {tall(PU, 3)}. At that price the dividends still give {r_} a year. That is how the price is set.</p>"
                     f"<p><b>Typical mistake:</b> saying that the stock is a bad buy after bad news. The news hurts the old owners once. The expected return afterwards depends on the risk, and the risk has not changed.</p>"
                     f"<p><b>Remember:</b> news moves the price at once. The expected return after the news is the cost of equity.</p>").replace("depends on the risk, and the risk has not changed", "depends on the risk, which has not changed"),
            kriterier=["Says that the price falls at once to the new value (1 p)",
                       "Explains the fall: the value of growth comes later, so it is discounted over more years (1 p)",
                       f"Says that a buyer after the news still expects the cost of equity, {r_} a year, because the news is already in the price (1 p)"])
    # utbytte
    E0 = z["E0"]
    if z["D1"] > E0 * 0.97:
        raise Avvis("utbyttet faller ikke klart")
    return tekst_del(
        "g", poeng=3,
        q=(f"<p>{navn} announces project 1. A shareholder complains: “Next year my dividend per share falls from {_b(E0, v, 0 if abs(E0 - round(E0)) < 1e-9 else 2)} to {_b(z['D1'], v, 2)}. "
           f"That makes me poorer.” Is she right? What can she do if she needs the cash? Explain intuitively.</p>"),
        setninger="Answer in at most four sentences.",
        gitt=f"<p>{z['fra_a']} From (c): the price is {_b(P1, v)} with project 1.</p>",
        kort=(f"<p>No, she becomes richer. The stock price rises at once from {p0} to {tall(P1, 3)}, much more than the dividend she loses. The money the firm keeps earns {_q(z['roe1'])}, while she could "
              f"earn {r_} elsewhere at the same risk, so a {krone} kept is worth more than a {krone} paid out. If she needs cash, she can sell a few shares.</p>"),
        losning=(f"<p><b>Look at wealth, not at the dividend.</b> She owns the stock and the dividends that follow. The price is the present value of all of them. It rises to {tall(P1, 3)}, even though the "
                 f"first dividends are lower.</p>"
                 f"<p><b>Why the price rises.</b> The firm keeps {_q(1 - z['d1'])} of the earnings and earns {_q(z['roe1'])} on them. She requires {r_}. So the later dividends are worth more today than the ones she gives up.</p>"
                 f"<p><b>Cash.</b> She can make her own dividend: sell a few shares at the higher price. She still ends up with more than before.</p>"
                 f"<p><b>Typical mistake:</b> saying that a lower dividend always lowers the price. That is true only when the money the firm keeps earns less than r<sub>E</sub>.</p>"
                 f"<p><b>Remember:</b> a lower dividend is good news when the firm can earn more on the money than you can.</p>"),
        kriterier=["Says that she is wrong: the stock price rises at once, so she becomes richer although the first dividend falls (1 p)",
                   f"Explains why: the firm earns {_q(z['roe1'])} on the money it keeps, more than the {r_} she could earn elsewhere at the same risk (1 p)",
                   "Says that she can sell some shares if she needs cash (1 p)"])
