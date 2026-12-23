# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «sim» (prefiks sim-): indeksmodellen, risikoen delt i to, alfa, de ti stegene
   for den aktive porteføljen og porteføljen til én investor. Kontrakten er docs/fie400-forfatterspek.md § 7.

   Familier (regnespørsmål med tallsvar)
     sim-risiko           total risiko = markedsdel + selskapsspesifikk del
     sim-kovarians        kovarians og korrelasjon mellom to aksjer, alt går gjennom markedet
     sim-r2               andelen av variansen som kommer fra markedet
     sim-alfa             alfa fra forventet avkastning, fra kurs og utbytte eller fra snittene i regresjonen
     sim-startvekt        steg 1 og 2: vektene inne i den aktive porteføljen
     sim-aktiv            steg 3, 4 og 6: α_A, σ(e_A) og β_A
     sim-justert          steg 5, 7 og 8: hvor mye i den aktive porteføljen, i markedet og i hver aksje
     sim-sharpe           steg 9 og 10: forventet meravkastning, risiko og Sharpe-rate
     sim-inforate         informasjonsraten: hva de aktive posisjonene er verdt
     sim-investor         y* og de endelige vektene til en investor
     sim-short            negativ alfa og shortposisjon, også når summen av startposisjonene er negativ
     sim-estimat          antall estimater mot en full kovariansmatrise
     sim-diversifisering  selskapsspesifikk risiko i en portefølje av n aksjer

   Statiske grupper: sim-avveining, sim-solver, sim-tolkning.
   Oppgaver som trenger Solver ligger i excel-modulen (prefiks sim-xl).

   Konvensjoner (kart/pensum-portefolje.md § 2 og R9, vår 2026 oppgave 2, vår 2023 Excel 2): α, E(R_M)
   og E(R_P) er meravkastning, så r_f trekkes ikke fra en gang til. Alle alfaer brukes slik de er gitt,
   også de som ikke er signifikante (tavla 10. september sier noe annet, men eksamensløsningene bruker
   alle). Short er tillatt. Fasiten er uavrundet, og et svar regnet med tre desimaler underveis godtas.
"""
from trening_lib import *  # noqa: F401,F403

KJERNE = {"sim-startvekt", "sim-aktiv", "sim-justert", "sim-sharpe", "sim-investor", "sim-solver"}
TOPP = {"sim-justert", "sim-sharpe"}
NAVN = {
    "sim-avveining": "Why not everything in the highest alpha",
    "sim-solver": "Ten steps, Solver and how you verify the maximum",
    "sim-tolkning": "What alpha and beta tell you",
}

# Symbolene slik de står på formelarket.
E_M, E_P = "E(R<sub>M</sub>)", "E(R<sub>P</sub>)"
SIG_M, SIG_P = "σ<sub>M</sub>", "σ<sub>P</sub>"
SH_M, SH_P = "S<sub>M</sub>", "S<sub>P</sub>"
ALF_A, BET_A = "α<sub>A</sub>", "β<sub>A</sub>"
VAR_A, SIG_A = "σ²(e<sub>A</sub>)", "σ(e<sub>A</sub>)"
W0_I, W_I = "w<sub>i</sub><sup>0</sup>", "w<sub>i</sub>"
W0_A, WS_A = "w<sub>A</sub><sup>0</sup>", "w<sub>A</sub><sup>*</sup>"
WS_M, WS_I = "w<sub>M</sub><sup>*</sup>", "w<sub>i</sub><sup>*</sup>"

# Tallsvarene. PST2 og SHARPE er for svar som bygger på flere avrundede ledd.
PST = dict(skala=100, enhet="%", rel=0.002, abs=0.051)
PST2 = dict(skala=100, enhet="%", rel=0.002, abs=0.11)
SHARPE = dict(rel=0.002, abs=0.0021)

FIRMA = ["Lofthus Salmon", "Breidvik Shipping", "Tindra Software", "Kvitberg Hydro", "Sundalen Foods",
         "Myrdal Robotics", "Havgløtt Offshore", "Almli Pharma", "Grindheim Retail", "Rossvik Cement",
         "Elvestad Media", "Rypdal Airlines", "Skogheim Timber", "Vinterdal Telecom"]


# ---------------------------------------------------------------- hjelpere
def _pct(x, d=1):
    """Brøk til prosent uten flyttallsstøy: 0.51082 → «51.1%»."""
    return tall(round(x * 100, 9), d) + "%"


def _ep(x, mind=0, maxd=4):
    """Brøk til prosent i korteste eksakte form: 0.05 → «5%», 0.018 → «1.8%»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x * 100, d) - x * 100) < 1e-7:
            return _pct(x, d)
    return _pct(x, maxd)


def _et(x, mind=0, maxd=6):
    """Tall i korteste eksakte form: 0.6 → «0.6», 0.0225 → «0.0225». Ellers maxd desimaler."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _v(x, d=5):
    """Varians rundet til d desimaler, vist uten unødige nuller: 0.039204 → «0.0392»."""
    return _et(rund(x, d), 0, d)


def _pp(x, d=2):
    """Forskjellen mellom to prosenttall: 0.018 → «1.8 percentage points»."""
    t = _et(rund(x * 100, d), 0, d)
    return t + (" percentage point" if t == "1" else " percentage points")


def _nok(x, d=0):
    return penger(x, d, "NOK")


def _tab(hode, rader):
    """Liten tabell: første kolonne er navnet, resten er tall."""
    def rad(celler, tagg):
        ut = "".join(f'<{tagg}{" class=" + chr(34) + "n" + chr(34) if i else ""}>{c}</{tagg}>' for i, c in enumerate(celler))
        return f"<tr>{ut}</tr>"
    return ('<table class="data"><thead>' + rad(hode, "th") + "</thead><tbody>"
            + "".join(rad(x, "td") for x in rader) + "</tbody></table>")


def _r3(x):
    """Avrunding som i løsningsforslaget: tre desimaler, men tre sifre når tallet er lite (0.00938)."""
    if abs(x) >= 0.1 or x == 0:
        return rund(x, 3)
    return rund(x, 2 - math.floor(math.log10(abs(x))))


def _grov(grovt, svar, t):
    """En leser som runder av underveis som løsningsforslaget gjør, skal også få rett. Ellers nye tall."""
    s = t.get("skala", 1)
    if abs(grovt - svar) * s > 0.95 * max(t.get("abs") or 0, (t.get("rel") or 0) * abs(svar) * s):
        raise Avvis("avrunding underveis gir et svar utenfor toleransen")


def _stem(regnet, vist, d=1):
    """Leseren skal kunne regne etter: regnestykket med de tallene som vises, må gi det tallet som
       vises. Ellers trekkes nye tall."""
    if rund(regnet, d) != rund(vist, d):
        raise Avvis("tallene som vises, gir et annet siste siffer enn fasiten")


def _velg(svar, kand, rel=0.021, mind=0.004, n=3):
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
    if vis(svar + 1e-9) != vis(svar - 1e-9):
        raise Avvis("svaret ligger midt mellom to avrundinger")
    return [R(vis(svar), svar)] + [F(vis(v), t, v) for v, t in feller]


def _bland(r, fast, rest):
    """Fellene i fast først, så resten i tilfeldig rekkefølge. Da varierer fellene mellom variantene."""
    rest = list(rest)
    r.shuffle(rest)
    return list(fast) + rest


def _former(former):
    """Formene går på rundgang: variant 1 får den første formen, variant 2 den neste. Tallene trekkes
       til de er gode, så en form som ofte gir Avvis, ikke blir borte."""
    teller = [0]

    def dek(lag):
        def fn(r):
            form = former[teller[0] % len(former)]
            for _ in range(600):
                try:
                    sp = lag(r, form)
                except Avvis:
                    continue
                teller[0] += 1
                return sp
            raise Avvis(f"fant ingen gode tall for formen {form}")
        return fn
    return dek


def _stor(s):
    return s[0].upper() + s[1:]


# Navnene eksamenene bruker på den selskapsspesifikke risikoen.
MERKE_E = ["Firm-specific standard deviation σ(e)", "Idiosyncratic standard deviation", "Residual standard deviation σ(e)"]


def _ti(aksjer, EM, sM, av=lambda x: x):
    """De ti stegene. aksjer er [(alfa, beta, σ(e)), …]. av er avrundingen etter hvert steg: uten av er
       tallene eksakte, med av=_r3 får vi tallene til en leser som runder som løsningsforslaget."""
    w0 = [av(a / se ** 2) for a, b, se in aksjer]
    su = sum(w0)
    w = [av(x / su) for x in w0]
    aA = av(sum(x * a for x, (a, b, se) in zip(w, aksjer)))
    vA = av(sum((x * se) ** 2 for x, (a, b, se) in zip(w, aksjer)))
    bA = av(sum(x * b for x, (a, b, se) in zip(w, aksjer)))
    d = _to(aA, vA, bA, EM, sM, av)
    d.update(w0=w0, su=su, w=w, wi=[d["wA"] * x for x in w])
    return d


def _to(aA, vA, bA, EM, sM, av=lambda x: x):
    """Steg 5 og 7 til 10 når den aktive porteføljen er gitt med alfa, σ²(e) og beta."""
    wA0 = av(av(aA / vA) / av(EM / sM ** 2))
    wA = av(wA0 / (1 + (1 - bA) * wA0))
    wM = 1 - wA
    bP = av(wM + wA * bA)
    E = av(bP * EM + wA * aA)
    v = av(bP ** 2 * sM ** 2 + wA ** 2 * vA)
    s = av(sqrt(v))
    return dict(aA=aA, vA=vA, sA=sqrt(vA), bA=bA, wA0=wA0, wA=wA, wM=wM, bP=bP, E=E, v=v, s=s, S=E / s, SM=EM / sM)


def _aksjer(r, n, neg=0):
    """n aksjer med navn, alfa, beta og σ(e) i det området eksamen bruker. neg av dem har negativ alfa."""
    a = [r.choice([0.8, 1, 1.2, 1.5, 1.8, 2, 2.4, 2.5, 3]) / 100 for _ in range(n)]
    a = [-x if i < neg else x for i, x in enumerate(a)]
    r.shuffle(a)
    b = r.sample([0.5, 0.6, 0.7, 0.75, 0.8, 0.9, 1.1, 1.2, 1.25, 1.3, 1.4, 1.5], n)
    e = r.sample(range(8, 31), n)
    return r.sample(FIRMA, n), [(a[i], b[i], e[i] / 100) for i in range(n)]


def _marked(r):
    """Forventet meravkastning og standardavvik for indeksen."""
    return r.choice([4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8]) / 100, r.randrange(14, 21) / 100


# ---------------------------------------------------------------------------
# sim-risiko · Total risiko: markedsdelen og den selskapsspesifikke delen
# ---------------------------------------------------------------------------
HVA_RISIKO = ("<p><b>Two sources of risk.</b> In the index model a stock moves for two reasons. The market moves and pulls "
              "the stock along, more so the higher the beta. Or something happens to the firm itself, such as a lost "
              "contract. The two are uncorrelated, so their <i>variances</i> add up. Standard deviations do not.</p>")


@familie("sim-risiko", tema="sim", antall=9, tittel="Total risk split into market risk and firm-specific risk",
         hjelp=hjelp3(
             "The question splits the risk of a stock into what comes from the market and what comes from the firm. You get "
             "two of the pieces and find the third.",
             "On the formula sheet: σ<sub>i</sub>² = β<sub>i</sub>²σ<sub>M</sub>² + σ²(e<sub>i</sub>). The first term is "
             "systematic risk, the second is firm-specific risk. To go from months to years, multiply a variance by the "
             "number of months and a standard deviation by the square root of that number.",
             "<p><b>Step 1: square what you have.</b> The formula holds for variances. Turn every standard deviation into a "
             "variance first. Beta is squared too.</p>"
             "<p><b>Step 2: add or subtract.</b> If you want the total, add the two parts. If you want one part, subtract the "
             "other from the total.</p>"
             "<p><b>Step 3: go back.</b> Take the square root. If you want beta, divide the market part by the variance of the "
             "index before you take the root.</p>"
             "<p><b>Watch out:</b> standard deviations cannot be added or subtracted here.</p>"))
@_former(["total", "rest", "beta", "aar", "rest", "total", "beta", "rest", "aar-e"])
def _(r, form):
    f = r.choice(FIRMA)
    if form == "total":
        b = r.choice([0.6, 0.7, 0.8, 1.2, 1.3, 1.4, 1.5])
        sM, se = r.randrange(14, 21) / 100, r.randrange(16, 36) / 100
        m, e = b * b * sM * sM, se * se
        svar = sqrt(m + e)
        _stem(sqrt(rund(m, 5) + rund(e, 5)) * 100, svar * 100)
        _grov(sqrt(_r3(m) + _r3(e)), svar, PST2)
        q = r.choice([
            f"<p>{f} follows the single-index model. Its beta is {_et(b)} and its firm-specific standard deviation σ(e) is "
            f"{_ep(se)}. The market index has a standard deviation of {_ep(sM)}.</p>",
            f"<p>A regression of the excess return of {f} on the excess return of the market index gives a beta of {_et(b)} "
            f"and a residual standard deviation σ(e) of {_ep(se)}. The index has a standard deviation of {_ep(sM)}. All "
            f"numbers are per year.</p>"]) + "<p>What is the total standard deviation of the stock?</p>"
        kand = _bland(r, [(b * sM + se, "The two standard deviations are added. The market part and the firm-specific part are "
                                        "uncorrelated, so it is the variances that add up.")], [
            (sqrt(b * sM * sM + e), "Beta is not squared. Beta multiplies the return, so it enters the variance squared."),
            (b * sM, "This is only the part that comes from the market. The firm-specific part is missing."),
            (sqrt(sM * sM + e), "Beta is missing. A stock takes on more or less of the market's risk than the index itself."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> Market part: {_et(b)}² × {_et(sM)}² = {_v(m)}. Firm-specific part: {_et(se)}² = "
                f"{_v(e)}. Add them and take the square root.</p>")
        full = (HVA_RISIKO
                + f"<p><b>Step 1: the market part.</b> β²σ<sub>M</sub>² = {_et(b)}² × {_et(sM)}² = {_v(m)}. As a standard "
                  f"deviation this is {_et(b)} × {_ep(sM)} = {_ep(b * sM)}.</p>"
                  f"<p><b>Step 2: the firm-specific part.</b> σ²(e) = {_et(se)}² = {_v(e)}.</p>"
                  f"<p><b>Step 3: add and take the root.</b> σ² = {_v(m)} + {_v(e)} = {_et(rund(m, 5) + rund(e, 5), 0, 5)}, so "
                  f"σ = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The total must be larger than each of the two parts, {_ep(b * sM)} and {_ep(se)}, but smaller than "
                  f"their sum.</p>"
                  "<p><b>Remember:</b> square, add, take the root.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand), _pct), kort, full, tall=tallsvar(**PST2))

    if form == "rest":
        b = r.choice([0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4])
        sM, s = r.randrange(14, 21) / 100, r.randrange(20, 41) / 100
        m, tot = b * b * sM * sM, s * s
        if not 0.25 <= m / tot <= 0.75:
            raise Avvis("vil ha to merkbare deler")
        svar = sqrt(tot - m)
        _stem(sqrt(rund(tot, 5) - rund(m, 5)) * 100, svar * 100)
        _grov(sqrt(_r3(tot) - _r3(m)), svar, PST2)
        q = r.choice([
            f"<p>{f} has a total standard deviation of {_ep(s)} and a beta of {_et(b)}. The market index has a standard deviation of "
            f"{_ep(sM)}. The single-index model holds.</p>",
            f"<p>An analyst wants to know how much of the risk of {f} has nothing to do with the market. The stock has a standard "
            f"deviation of {_ep(s)} and a beta of {_et(b)}. The market index has a standard deviation of {_ep(sM)}.</p>"]) \
            + "<p>How large is the firm-specific standard deviation σ(e)?</p>"
        kand = _bland(r, [(s - b * sM, "The market part is subtracted as a standard deviation. The split holds for variances.")], [
            (sqrt(tot - sM * sM) if tot > sM * sM else None, "Beta is missing. The market part of the variance is beta squared times the "
                                                            "variance of the index."),
            (b * sM, "This is the part that comes from the market. The question asks for the rest."),
            (sqrt(tot - b * sM * sM) if tot > b * sM * sM else None, "Beta is not squared. Beta multiplies the return, so it enters the "
                                                                    "variance squared."),
            (sqrt(tot + m), "The market part is added. The total already contains it, so it must come out."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> Total variance {_et(s)}² = {_v(tot)}. Take out the market part, {_et(b)}² × {_et(sM)}² = "
                f"{_v(m)}. Then take the square root.</p>")
        full = (HVA_RISIKO
                + f"<p><b>Step 1: the total variance.</b> σ² = {_et(s)}² = {_v(tot)}.</p>"
                  f"<p><b>Step 2: the market part.</b> β²σ<sub>M</sub>² = {_et(b)}² × {_et(sM)}² = {_v(m)}.</p>"
                  f"<p><b>Step 3: what is left belongs to the firm.</b> σ²(e) = {_v(tot)} − {_v(m)} = "
                  f"{_et(rund(tot, 5) - rund(m, 5), 0, 5)}. The square root is <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Put it back: √({_v(m)} + {tall(svar, 3)}²) = {_pct(sqrt(rund(m, 5) + rund(svar, 3) ** 2))}, the total "
                  f"standard deviation you started with.</p>"
                  "<p><b>Remember:</b> you need σ²(e) for the first of the ten steps. If the exam gives you total risk, take out the "
                  "market part first.</p>")
        _stem(sqrt(rund(m, 5) + rund(svar, 3) ** 2) * 100, s * 100)
        return sporsmal(q, _alt(svar, _velg(svar, kand), _pct), kort, full, tall=tallsvar(**PST2))

    if form == "beta":
        sM, se, s = r.randrange(14, 21) / 100, r.randrange(12, 30) / 100, r.randrange(20, 41) / 100
        if s <= se + 0.02:
            raise Avvis("total risiko må være klart størst")
        m = s * s - se * se
        svar = sqrt(m) / sM
        if not 0.5 <= svar <= 1.8 or abs(svar - 1) < 0.05:
            raise Avvis("vil ha en vanlig beta")
        t = dict(rel=0.002, abs=0.0061)
        _stem(sqrt(rund(m, 5) / rund(sM * sM, 5)), svar, 2)
        _grov(_r3(sqrt(_r3(m))) / sM, svar, t)
        q = (f"<p>In the single-index model {f} has a total standard deviation of {_ep(s)}. The firm-specific part has a standard "
             f"deviation of {_ep(se)}. The market index has a standard deviation of {_ep(sM)} and the stock tends to rise when the "
             f"index rises.</p><p>What is the beta of the stock?</p>")
        kand = _bland(r, [((s - se) / sM, "The firm-specific part is subtracted as a standard deviation. The split holds for variances.")], [
            (s / sM, "This uses the total risk. Only the part that comes from the market belongs in beta."),
            (m / (sM * sM), "This is beta squared. The last square root is missing."),
            (se / sM, "This uses the firm-specific part, which has nothing to do with the market."),
        ])
        kort = (f"<p><b>{tall(svar, 2)}.</b> Market part of the variance: {_et(s)}² − {_et(se)}² = {_v(m)}. Divide by {_et(sM)}² "
                f"and take the square root.</p>")
        full = (HVA_RISIKO
                + f"<p><b>Step 1: take out the firm-specific part.</b> β²σ<sub>M</sub>² = σ² − σ²(e) = {_v(s * s)} − {_v(se * se)} "
                  f"= {_v(m)}.</p>"
                  f"<p><b>Step 2: divide by the variance of the index.</b> β² = {_v(m)}/{_v(sM * sM)} = "
                  f"{_v(m / (sM * sM), 4)}.</p>"
                  f"<p><b>Step 3: take the root.</b> The stock moves with the index, so beta is the positive root: "
                  f"<b>{tall(svar, 2)}</b>.</p>"
                  f"<p><b>Check.</b> {tall(svar, 2)} × {_ep(sM)} = {_pct(rund(svar, 2) * sM)} is the market risk as a standard deviation. It "
                  f"must be smaller than the total of {_ep(s)}, which it is.</p>"
                  "<p><b>Remember:</b> total variance minus residual variance is what the market explains.</p>")
        _stem(rund(m / (sM * sM), 4) ** 0.5, svar, 2)
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.02), lambda v: tall(v, 2)), kort, full, tall=tallsvar(**t))

    # aar: månedstall fra en regresjon, årlig standardavvik
    b = r.choice([0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4])
    sM, se = r.choice([3.5, 4, 4.5, 5]) / 100, r.choice([5, 5.5, 6, 6.5, 7, 7.5, 8, 9]) / 100
    bare_e = form == "aar-e"
    m, e = b * b * sM * sM, se * se
    mnd = se if bare_e else sqrt(m + e)
    svar = mnd * sqrt(12)
    q0 = (f"<p>You regress the monthly excess return of {f} on the monthly excess return of the market index. The slope is {_et(b)} "
          f"and the standard error of the regression, which is σ(e), is {_ep(se)} per month. The index has a standard deviation of "
          f"{_ep(sM)} per month. Returns in different months are uncorrelated.</p>")
    if bare_e:
        q = q0 + "<p>What is the firm-specific standard deviation of the stock per year?</p>"
        kand = _bland(r, [(se * 12, "The standard deviation is multiplied by the number of months. It is the variance that grows with "
                                    "time, so a standard deviation grows with the square root.")], [
            (se, "This is still a monthly number. A year has more risk than a month."),
            (sqrt(m + e) * sqrt(12), "This is the total risk per year. The part that comes from the market is not firm-specific."),
            (b * sM * sqrt(12), "This is the market part per year. The question asks for the part that belongs to the firm."),
        ])
        _stem(rund(sqrt(12), 4) * se * 100, svar * 100)
        kort = (f"<p><b>{_pct(svar)}.</b> The standard error of the regression is σ(e) per month. Per year: {_ep(se)} × √12 = "
                f"{_pct(svar)}. The slope and the index do not enter.</p>")
        full = (HVA_RISIKO
                + f"<p><b>Step 1: find the right number in the output.</b> The standard error of the regression is the standard "
                  f"deviation of the residuals, so σ(e) = {_ep(se)} per month. The slope only tells you about the market part.</p>"
                  f"<p><b>Step 2: from months to years.</b> Variances add up over time when months are uncorrelated. Twelve months give "
                  f"12 times the variance and √12 = {tall(sqrt(12), 4)} times the standard deviation.</p>"
                  f"<p>{_ep(se)} × {tall(sqrt(12), 4)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The yearly number must be between three and four times the monthly one: {tall(svar / se, 2)} "
                  f"times.</p>"
                  "<p><b>Remember:</b> averages are multiplied by 12, standard deviations by √12.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand), _pct), kort, full, tall=tallsvar(**PST2))
    q = q0 + "<p>What is the total standard deviation of the stock per year?</p>"
    kand = _bland(r, [(mnd * 12, "The monthly standard deviation is multiplied by the number of months. Variances grow with time, so "
                                 "standard deviations grow with the square root.")], [
        (mnd, "This is the total risk per month. It has not been turned into a yearly number."),
        ((b * sM + se) * sqrt(12), "The two standard deviations are added before you scale. It is the variances that add up."),
        (se * sqrt(12), "This is only the firm-specific part per year. The stock also carries market risk."),
    ])
    mnd4 = rund(mnd, 5)
    _stem(sqrt(rund(m, 6) + rund(e, 6)) * 100, mnd * 100, 3)
    _stem(mnd4 * rund(sqrt(12), 4) * 100, svar * 100)
    _grov(_r3(sqrt(m + e)) * 3.464, svar, PST2)
    kort = (f"<p><b>{_pct(svar)}.</b> Per month: √({_et(b)}² × {_et(sM)}² + {_et(se)}²) = {_pct(mnd, 3)}. Per year: times √12.</p>")
    full = (HVA_RISIKO
            + f"<p><b>Step 1: the variance per month.</b> Market part: {_et(b)}² × {_et(sM)}² = {_et(m)}. Firm-specific part: "
              f"{_et(se)}² = {_et(e)}.</p>"
              f"<p><b>Step 2: the standard deviation per month.</b> √({_et(m)} + {_et(e)}) = {_pct(mnd, 3)}.</p>"
              f"<p><b>Step 3: from months to years.</b> Twelve uncorrelated months give 12 times the variance, so the standard "
              f"deviation is multiplied by √12 = {tall(sqrt(12), 4)}: {_pct(mnd, 3)} × {tall(sqrt(12), 4)} = <b>{_pct(svar)}</b>.</p>"
              f"<p><b>Check.</b> Do it in the other order: the firm-specific part per year is {_pct(se * sqrt(12))} and the market part is "
              f"{_pct(b * sM * sqrt(12))}. The total must be larger than both.</p>"
              "<p><b>Remember:</b> averages are multiplied by 12, standard deviations by √12.</p>")
    return sporsmal(q, _alt(svar, _velg(svar, kand), _pct), kort, full, tall=tallsvar(**PST2))


# ---------------------------------------------------------------------------
# sim-kovarians · Kovarians og korrelasjon mellom to aksjer
# ---------------------------------------------------------------------------
HVA_KOV = ("<p><b>Why two stocks move together.</b> In the index model two stocks have only one thing in common: the market. What "
           "happens inside one firm says nothing about the other. So the covariance needs just the two betas and the variance "
           "of the market. The firm-specific parts add nothing to it.</p>")


@familie("sim-kovarians", tema="sim", antall=9, tittel="Covariance and correlation between two stocks",
         hjelp=hjelp3(
             "Two stocks move together only because both follow the market. The question asks how strong that link is.",
             "On the formula sheet: Cov(r<sub>i</sub>, r<sub>j</sub>) = β<sub>i</sub>β<sub>j</sub>σ<sub>M</sub>² for two different stocks. "
             "Not on the sheet: a correlation is the covariance divided by the two total standard deviations. With the market index "
             "it is β<sub>i</sub>σ<sub>M</sub>/σ<sub>i</sub>, the square root of R² when beta is positive.",
             "<p><b>Step 1: the covariance.</b> Multiply the two betas by the variance of the market. Square the standard deviation of "
             "the index first.</p>"
             "<p><b>Step 2: the total risks.</b> For a correlation you need the total standard deviation of each stock. If you only have "
             "the firm-specific part, add the market part as variances and take the root.</p>"
             "<p><b>Step 3: divide.</b> Covariance over the product of the two total standard deviations.</p>"
             "<p><b>Shortcut:</b> the correlation between two stocks is the product of their correlations with the market.</p>"
             "<p><b>Watch out:</b> a correlation lies between −1 and 1. A covariance is a small number.</p>"))
@_former(["korr-e", "kov", "r2", "korr", "marked", "korr-e", "kov", "r2", "korr"])
def _(r, form):
    f1, f2 = r.sample(FIRMA, 2)
    TKORR = dict(rel=0.002, abs=0.0031)
    if form == "r2":
        R1, R2 = r.sample([0.16, 0.20, 0.25, 0.30, 0.36, 0.40, 0.45, 0.49, 0.55, 0.64], 2)
        k1, k2 = sqrt(R1), sqrt(R2)
        svar = k1 * k2
        _stem(rund(k1, 4) * rund(k2, 4), svar, 3)
        _grov(_r3(k1) * _r3(k2), svar, TKORR)
        q = (f"<p>You regress the excess return of two stocks on the excess return of the market index. R² is {tall(R1, 2)} for {f1} and "
             f"{tall(R2, 2)} for {f2}. Both betas are positive and the single-index model holds.</p>"
             "<p>What is the correlation between the two stocks?</p>")
        kand = _bland(r, [(R1 * R2, "The two R² are multiplied. R² is a squared correlation, so take the root of each first.")], [
            ((R1 + R2) / 2, "This is the average of the two R². The link between the stocks goes through the market in two steps, so the "
                            "steps are multiplied."),
            ((k1 + k2) / 2, "This is the average correlation with the market. The link between the stocks is weaker than the link each of "
                            "them has with the market."),
            (min(k1, k2), "This is the correlation between one of the stocks and the market, not between the two stocks."),
        ])
        kort = (f"<p><b>{tall(svar, 3)}.</b> With a positive beta the correlation with the market is √R²: {_v(k1, 4)} and {_v(k2, 4)}. "
                "The correlation between the stocks is the product.</p>")
        full = (HVA_KOV
                + f"<p><b>Step 1: from R² to the correlation with the market.</b> R² is the squared correlation between the stock and the "
                  f"index. Both betas are positive, so take the positive roots: √{tall(R1, 2)} = {_v(k1, 4)} and √{tall(R2, 2)} = "
                  f"{_v(k2, 4)}.</p>"
                  f"<p><b>Step 2: multiply.</b> The only link between the two stocks goes through the market. ρ = {_v(k1, 4)} × {_v(k2, 4)} = "
                  f"<b>{tall(svar, 3)}</b>.</p>"
                  "<p><b>Why this works.</b> Write the covariance as β<sub>i</sub>β<sub>j</sub>σ<sub>M</sub>² and divide by "
                  "σ<sub>i</sub>σ<sub>j</sub>. You can split it into (β<sub>i</sub>σ<sub>M</sub>/σ<sub>i</sub>) × "
                  "(β<sub>j</sub>σ<sub>M</sub>/σ<sub>j</sub>), which are the two correlations with the market.</p>"
                  "<p><b>Check.</b> The answer must be smaller than both correlations with the market, since both stocks also have risk of "
                  "their own.</p>"
                  "<p><b>Remember:</b> correlation through the market = product of the two correlations with the market.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.012), lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TKORR))

    if form == "marked":
        b = r.choice([0.6, 0.75, 0.8, 1.2, 1.25, 1.4, 1.5])
        rho, s = r.choice([0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75]), r.randrange(20, 41) / 100
        svar = rho * s / b
        if not 0.12 <= svar <= 0.25:
            raise Avvis("vil ha en vanlig markedsrisiko")
        q = (f"<p>{f1} has a beta of {_et(b)}, a standard deviation of {_ep(s)} and a correlation of {_et(rho)} with the market "
             "index.</p><p>What is the standard deviation of the market index?</p>")
        kand = _bland(r, [(rho * s, "Beta is missing. This is the part of the stock's risk that comes from the market, which is beta times the "
                                    "risk of the index.")], [
            (s / b, "The correlation is missing. Dividing by beta alone treats all the risk of the stock as market risk."),
            (b * s, "This multiplies by beta. Beta takes you from the index to the stock, so the way back is a division."),
            (b * s * rho, "The correlation is right, but beta is used in the wrong direction. Divide by it."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> The stock's market risk is ρσ<sub>i</sub> = {_et(rho)} × {_ep(s)} = {_ep(rho * s)}. It also equals "
                f"β{SIG_M}. Divide by {_et(b)}.</p>")
        full = ("<p><b>Beta, correlation and risk hang together.</b> A stock's market risk can be written in two ways. It is beta times "
                "the risk of the index. It is also the correlation with the index times the stock's own risk. Both measure the part of the "
                "stock's moves that follow the market.</p>"
                "<p><b>Step 1: two ways to write the same thing.</b> Beta is the covariance with the market divided by the market's variance. "
                  f"The covariance is ρσ<sub>i</sub>{SIG_M}. Together: β = ρσ<sub>i</sub>/{SIG_M}.</p>"
                  f"<p><b>Step 2: solve for the market.</b> {SIG_M} = ρσ<sub>i</sub>/β = {_et(rho)} × {_ep(s)}/{_et(b)} = "
                  f"{_ep(rho * s)}/{_et(b)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The market part of the stock's risk is {_et(b)} × {_pct(svar)} = {_pct(b * rund(svar, 3))}. Divided by the total of "
                  f"{_ep(s)} it gives {tall(b * rund(svar, 3) / s, 2)}, the correlation you were given.</p>"
                  "<p><b>Remember:</b> βσ<sub>M</sub> = ρσ<sub>i</sub>. Three of the four numbers give you the last one. It is not on the "
                  "formula sheet, but it follows from the definition of beta in the CAPM box.</p>")
        _stem(b * rund(svar, 3) / s, rho, 2)
        return sporsmal(q, _alt(svar, _velg(svar, kand), _pct), kort, full, tall=tallsvar(**PST2))

    b1, b2 = r.sample([0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4, 1.5], 2)
    sM = r.randrange(14, 21) / 100
    c = b1 * b2 * sM * sM
    if form == "kov":
        s1, s2 = r.randrange(20, 41) / 100, r.randrange(20, 41) / 100
        if min(s1 / (b1 * sM), s2 / (b2 * sM)) < 1.15 or s1 == s2:
            raise Avvis("total risiko må være større enn markedsdelen")
        svar = c
        t = dict(rel=0.005, abs=0.0006)
        q = (f"<p>The single-index model holds. {f1} has a beta of {_et(b1)} and a standard deviation of {_ep(s1)}. {f2} has a beta of {_et(b2)} "
             f"and a standard deviation of {_ep(s2)}. The market index has a standard deviation of {_ep(sM)}.</p>"
             "<p>What is the covariance between the two stocks? Use decimals, so 20% is 0.2.</p>")
        kand = _bland(r, [(b1 * b2 * sM, f"{SIG_M} is not squared. A covariance is built from the variance of the market.")], [
            (b1 * b2 * s1 * s2, "This uses the total risks of the two stocks. Only the risk they share, the market, belongs in the covariance."),
            (s1 * s2, "This is the product of the two standard deviations. It would be the covariance if the stocks moved in perfect step."),
            (c / (s1 * s2), "This is the correlation. The question asks for the covariance, before you divide by the standard deviations."),
            (sM * sM, "The betas are missing. This is the covariance between two stocks that both have a beta of 1."),
        ])
        kort = (f"<p><b>{tall(svar, 4)}.</b> β<sub>1</sub>β<sub>2</sub>σ<sub>M</sub>² = {_et(b1)} × {_et(b2)} × {_et(sM)}² = {tall(svar, 4)}. The two "
                "total standard deviations are not needed.</p>")
        full = (HVA_KOV
                + f"<p><b>Step 1: the variance of the market.</b> {_et(sM)}² = {_et(sM * sM)}.</p>"
                  f"<p><b>Step 2: scale with both betas.</b> {_et(b1)} × {_et(b2)} × {_et(sM * sM)} = <b>{tall(svar, 4)}</b>.</p>"
                  f"<p><b>Step 3: what about the total risks?</b> They are extra information. They contain the firm-specific risk, which does not "
                  "link the two stocks.</p>"
                  f"<p><b>Check.</b> Divide by the total standard deviations: {tall(svar, 4)}/({_et(s1)} × {_et(s2)}) = "
                  f"{tall(rund(svar, 4) / (s1 * s2), 2)}. That is the correlation. It lies between −1 and 1, as it must.</p>"
                  "<p><b>Remember:</b> covariance = beta times beta times the variance of the market. The formula is on the sheet.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.002), lambda v: tall(v, 4)), kort, full, tall=tallsvar(**t))

    if form == "korr":
        s1, s2 = r.randrange(20, 41) / 100, r.randrange(20, 41) / 100
        if min(s1 / (b1 * sM), s2 / (b2 * sM)) < 1.2 or max(s1 / (b1 * sM), s2 / (b2 * sM)) > 2.6 or s1 == s2:
            raise Avvis("vil ha vanlige R²")
        e1, e2 = sqrt(s1 ** 2 - (b1 * sM) ** 2), sqrt(s2 ** 2 - (b2 * sM) ** 2)
        data = (f"<p>The single-index model holds. {f1} has a beta of {_et(b1)} and a standard deviation of {_ep(s1)}. {f2} has a beta of "
                f"{_et(b2)} and a standard deviation of {_ep(s2)}. The market index has a standard deviation of {_ep(sM)}.</p>")
        steg2 = (f"<p><b>Step 2: divide by the total risks.</b> ρ = {tall(c, 5)}/({_et(s1)} × {_et(s2)}) = {tall(c, 5)}/{_et(s1 * s2)} = "
                 f"<b>{tall(c / (s1 * s2), 3)}</b>.</p>")
        _stem(rund(c, 5) / (s1 * s2), c / (s1 * s2), 3)
        _grov(_r3(c) / (s1 * s2), c / (s1 * s2), TKORR)
        kort2 = f"Divide by {_et(s1)} × {_et(s2)}."
        S1, S2 = s1, s2
    else:                                                       # korr-e: total risiko må bygges først
        e1, e2 = r.randrange(16, 33) / 100, r.randrange(16, 33) / 100
        if e1 == e2:
            raise Avvis("ulike tall")
        s1, s2 = sqrt((b1 * sM) ** 2 + e1 ** 2), sqrt((b2 * sM) ** 2 + e2 ** 2)
        S1, S2 = rund(s1, 4), rund(s2, 4)
        merke = r.choice(["Firm-specific standard deviation σ(e)", "Idiosyncratic standard deviation", "Residual standard deviation σ(e)"])
        data = ("<p>The single-index model gives these estimates for two stocks. The market index has a standard deviation of "
                f"{_ep(sM)}.</p>" + _tab(["Stock", "Beta", merke], [[f1, _et(b1), _ep(e1)], [f2, _et(b2), _ep(e2)]]))
        steg2 = (f"<p><b>Step 2: the total risks.</b> Add the market part and the firm-specific part as variances. {f1}: √({_et(b1)}² × "
                 f"{_et(sM)}² + {_et(e1)}²) = {tall(S1, 4)}. {f2}: √({_et(b2)}² × {_et(sM)}² + {_et(e2)}²) = {tall(S2, 4)}.</p>"
                 f"<p><b>Step 3: divide.</b> ρ = {tall(c, 5)}/({tall(S1, 4)} × {tall(S2, 4)}) = <b>{tall(c / (s1 * s2), 3)}</b>.</p>")
        _stem(rund(c, 5) / (S1 * S2), c / (s1 * s2), 3)
        _grov(_r3(c) / (_r3(s1) * _r3(s2)), c / (s1 * s2), TKORR)
        kort2 = f"The total standard deviations are {tall(S1, 4)} and {tall(S2, 4)}. Divide by their product."
    svar = c / (s1 * s2)
    kand = _bland(r, [
        (c, "This is the covariance. A correlation is the covariance divided by the two standard deviations.") if form == "korr" else
        (c / (e1 * e2) if c / (e1 * e2) < 1 else c, "The covariance is divided by the firm-specific standard deviations. A correlation uses "
         "the total risk of each stock." if c / (e1 * e2) < 1 else
         "This is the covariance. A correlation is the covariance divided by the two standard deviations.")], [
        (sM * sM / (s1 * s2), "The betas are missing. A stock with a higher beta shares more of the market's moves."),
        (svar ** 2, "This is the product of the two R², which is the correlation squared."),
        (b1 * sM / s1, f"This is the correlation between {f1} and the market. The question asks about the two stocks."),
        ((c + e1 * e2) / (s1 * s2), "The firm-specific risks are added to the covariance. They are uncorrelated across firms, so they add "
                                    "nothing to it."),
    ])
    q = data + "<p>What is the correlation between the two stocks?</p>"
    kort = (f"<p><b>{tall(svar, 3)}.</b> Covariance: {_et(b1)} × {_et(b2)} × {_et(sM)}² = {tall(c, 5)}. {kort2}</p>")
    full = (HVA_KOV
            + f"<p><b>Step 1: the covariance.</b> β<sub>1</sub>β<sub>2</sub>σ<sub>M</sub>² = {_et(b1)} × {_et(b2)} × {_et(sM)}² = {tall(c, 5)}.</p>"
            + steg2
            + f"<p><b>Check.</b> Take the correlation of each stock with the market, βσ<sub>M</sub>/σ<sub>i</sub>: {tall(b1 * sM / s1, 3)} and "
              f"{tall(b2 * sM / s2, 3)}. Their product is {tall(rund(b1 * sM / s1, 3) * rund(b2 * sM / s2, 3), 3)}, the same number by another "
              "route.</p>"
              "<p><b>Remember:</b> covariance from betas and the market's variance, then divide by the <i>total</i> standard deviations.</p>")
    _stem(rund(b1 * sM / s1, 3) * rund(b2 * sM / s2, 3), svar, 3)
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.012), lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TKORR))


# ---------------------------------------------------------------------------
# sim-r2 · R²: andelen av variansen som kommer fra markedet
# ---------------------------------------------------------------------------
HVA_R2 = ("<p><b>What R² tells you.</b> R² is the share of the stock's variance that comes from the market. The rest is firm-specific. A high "
          "R² means that the stock mostly follows the index. It says nothing about whether the stock is a good buy.</p>")


@familie("sim-r2", tema="sim", antall=8, tittel="R²: how much of the risk comes from the market",
         hjelp=hjelp3(
             "R² is the share of the stock's variance that comes from the market. The rest of the variance is firm-specific.",
             "R² = β<sub>i</sub>²σ<sub>M</sub>²/σ<sub>i</sub>². The bottom is the total variance, β<sub>i</sub>²σ<sub>M</sub>² + "
             "σ²(e<sub>i</sub>). So the firm-specific variance is (1 − R²)σ<sub>i</sub>². The ratio is not on the formula sheet, but the "
             "variance formula is.",
             "<p><b>Step 1: work with variances.</b> R² compares variances, so square every standard deviation and beta.</p>"
             "<p><b>Step 2: which way?</b> To find R², divide the market part by the total. To go from R² to a risk, multiply the total "
             "variance by R² for the market part or by one minus R² for the firm-specific part.</p>"
             "<p><b>Step 3: back to a standard deviation or a beta.</b> Take the square root. For beta, divide by the standard deviation of "
             "the index.</p>"
             "<p><b>Watch out:</b> the ratio of two standard deviations is a correlation, not R².</p>"))
@_former(["fra-e", "til-e", "til-beta", "fra-total", "fra-e", "til-e", "til-beta", "fra-total"])
def _(r, form):
    f = r.choice(FIRMA)
    sM = r.randrange(14, 21) / 100
    if form in ("fra-e", "fra-total"):
        b = r.choice([0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4, 1.5])
        m = (b * sM) ** 2
        if form == "fra-e":
            se = r.randrange(12, 33) / 100
            e = se * se
            tot = m + e
            gitt = f"a firm-specific standard deviation of {_ep(se)}"
            linje = (f"<p><b>Step 2: the total.</b> Add the firm-specific part, {_et(se)}² = {_v(e)}. The total variance is "
                     f"{_v(rund(m, 5) + rund(e, 5))}.</p>")
            nevner = rund(m, 5) + rund(e, 5)
        else:
            s = r.randrange(20, 41) / 100
            tot = s * s
            e = tot - m
            if e < 0.15 * tot:
                raise Avvis("total risiko må være klart størst")
            se = sqrt(e)
            gitt = f"a total standard deviation of {_ep(s)}"
            linje = f"<p><b>Step 2: the total.</b> The total variance is {_et(s)}² = {_v(tot)}.</p>"
            nevner = tot
        svar = m / tot
        if not 0.12 <= svar <= 0.75 or abs(svar - 0.5) < 0.03:
            raise Avvis("vil ha en vanlig R²")
        s = sqrt(tot)
        _stem(rund(m, 5) / rund(nevner, 5) * 100, svar * 100)
        q = (f"<p>{f} has a beta of {_et(b)} and {gitt}. The market index has a standard deviation of {_ep(sM)}. The single-index model "
             "holds.</p>" + r.choice(["<p>What is R² in a regression of the stock on the index? Give it in percent.</p>",
                                      "<p>How large a share of the stock's variance comes from the market?</p>"]))
        kand = _bland(r, [(b * sM / s, "This is a ratio of standard deviations, which is the correlation with the market. R² compares variances, "
                                       "so it is the square of that.")], [
            (1 - svar, "This is the firm-specific share. The question asks for the share that comes from the market."),
            (b * sM / (b * sM + se), "Standard deviations are added in the bottom. The two parts add up as variances."),
            (b * sM * sM / tot, "Beta is not squared. Beta multiplies the return, so it enters the variance squared."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> Market part {_et(b)}² × {_et(sM)}² = {_v(m)}. Total variance {_v(nevner)}. R² = {_v(m)}/"
                f"{_v(nevner)}.</p>")
        full = (HVA_R2
                + f"<p><b>Step 1: the market part.</b> β²σ<sub>M</sub>² = {_et(b)}² × {_et(sM)}² = {_v(m)}.</p>" + linje
                + f"<p><b>Step 3: the share.</b> R² = {_v(m)}/{_v(nevner)} = <b>{_pct(svar)}</b>. The other {_pct(1 - svar)} is "
                  "firm-specific.</p>"
                  f"<p><b>Check.</b> The correlation with the market is the root of R²: {tall(sqrt(svar), 3)}. It must be larger than R² itself, "
                  "because both lie between 0 and 1.</p>"
                  "<p><b>Remember:</b> R² = market variance over total variance.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.006), _pct), kort, full, tall=tallsvar(**{**PST2, "abs": 0.16}))

    R2 = r.choice([0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.55, 0.60, 0.65])
    s = r.randrange(20, 41) / 100
    if form == "til-e":
        svar = s * sqrt(1 - R2)
        _stem(sqrt(rund((1 - R2) * s * s, 5)) * 100, svar * 100)
        _grov(sqrt(_r3((1 - R2) * s * s)), svar, PST2)
        q = (f"<p>A regression of the excess return of {f} on the market's excess return gives an R² of {tall(R2, 2)}. The stock has a total "
             f"standard deviation of {_ep(s)}.</p><p>What is the firm-specific standard deviation σ(e)?</p>")
        kand = _bland(r, [(s * (1 - R2), "R² is a share of the <i>variance</i>. This takes the share of the standard deviation.")], [
            (s * sqrt(R2), "This is the part that comes from the market. The firm-specific part is the rest."),
            (s * R2, "This takes R² of the standard deviation. That is neither the market part nor the firm-specific part."),
            (s * (1 - sqrt(R2)), "The market part is subtracted as a standard deviation. The two parts add up as variances."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> The firm-specific share of the variance is 1 − {tall(R2, 2)} = {tall(1 - R2, 2)}. σ²(e) = {tall(1 - R2, 2)} × "
                f"{_et(s)}² = {_v((1 - R2) * s * s)}. Take the root.</p>")
        full = (HVA_R2
                + f"<p><b>Step 1: the total variance.</b> {_et(s)}² = {_v(s * s)}.</p>"
                  f"<p><b>Step 2: the firm-specific share.</b> The market explains {_ep(R2)} of it, so {_ep(1 - R2)} is firm-specific. σ²(e) = "
                  f"{tall(1 - R2, 2)} × {_v(s * s)} = {_v((1 - R2) * s * s)}.</p>"
                  f"<p><b>Step 3: take the root.</b> σ(e) = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The market part is {_pct(s * sqrt(R2))}. Square the two parts and add them: you must be back at "
                  f"{_v(s * s)}.</p>"
                  "<p><b>Remember:</b> R² splits the variance. Go through the variance, then take the root.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand), _pct), kort, full, tall=tallsvar(**PST2))

    svar = sqrt(R2) * s / sM
    if not 0.5 <= svar <= 1.8 or abs(svar - 1) < 0.04:
        raise Avvis("vil ha en vanlig beta")
    t = dict(rel=0.002, abs=0.0061)
    _stem(rund(sqrt(R2), 4) * s / sM, svar, 2)
    _grov(_r3(_r3(sqrt(R2)) * s) / sM, svar, t)
    q = (f"<p>The market index explains {_ep(R2)} of the variance of {f} (R² = {tall(R2, 2)}). The stock has a standard deviation of {_ep(s)} and the "
         f"index one of {_ep(sM)}. The stock tends to rise when the index rises.</p><p>What is the beta of the stock?</p>")
    kand = _bland(r, [(R2 * s / sM, "R² is used as if it were the correlation. R² is the correlation squared, so take the root first.")], [
        (s / sM, "This treats all of the stock's risk as market risk. Only the part that the market explains belongs in beta."),
        (sqrt(1 - R2) * s / sM, "This uses the firm-specific part. Beta comes from the part that the market explains."),
        (R2 * (s / sM) ** 2, "This is beta squared. The last square root is missing."),
    ])
    kort = (f"<p><b>{tall(svar, 2)}.</b> The market part of the risk is √{tall(R2, 2)} × {_ep(s)} = {_pct(sqrt(R2) * s)}. That equals β{SIG_M}, so divide "
            f"by {_ep(sM)}.</p>")
    full = (HVA_R2
            + f"<p><b>Step 1: the part that comes from the market.</b> R² is a share of the variance. For a standard deviation use the root: "
              f"√{tall(R2, 2)} = {_v(sqrt(R2), 4)}. The market part is {_v(sqrt(R2), 4)} × {_ep(s)} = {_pct(sqrt(R2) * s, 2)}.</p>"
              f"<p><b>Step 2: that part is beta times the risk of the index.</b> β = {_pct(sqrt(R2) * s, 2)}/{_ep(sM)} = "
              f"<b>{tall(svar, 2)}</b>. The stock moves with the index, so beta is positive.</p>"
              f"<p><b>Check.</b> Go back to R²: {tall(svar, 2)}² × {_et(sM)}²/{_et(s)}² = {tall((rund(svar, 2) * sM / s) ** 2, 2)}. That is the number you "
              "started with.</p>"
              "<p><b>Remember:</b> βσ<sub>M</sub> = √R² × σ<sub>i</sub> when beta is positive.</p>")
    _stem(rund(sqrt(R2) * s, 4) / sM, svar, 2)
    _stem((rund(svar, 2) * sM / s) ** 2, R2, 2)
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.02), lambda v: tall(v, 2)), kort, full, tall=tallsvar(**t))


# ---------------------------------------------------------------------------
# sim-alfa · Alfa fra en forventet avkastning
# ---------------------------------------------------------------------------
HVA_ALFA = ("<p><b>What alpha is.</b> Part of a stock's expected return is pay for market risk: beta times the risk premium of the market. Alpha "
            "is what you expect on top of that. A positive alpha says that the stock is cheap. In equilibrium alpha is zero, because investors "
            "buy cheap stocks until they are no longer cheap.</p>")


@familie("sim-alfa", tema="sim", antall=9, tittel="Alpha from an expected return",
         hjelp=hjelp3(
             "Alpha is the expected return that market risk does not explain. You compare what you expect with what the stock should give for "
             "its beta.",
             "On the formula sheet: E[R<sub>i</sub>] = α<sub>i</sub> + β<sub>i</sub>E[R<sub>M</sub>]. Capital R is an excess return, so "
             "E(R<sub>i</sub>) = E(r<sub>i</sub>) − r<sub>f</sub>. Turned around: α<sub>i</sub> = E(r<sub>i</sub>) − r<sub>f</sub> − "
             "β<sub>i</sub>E(R<sub>M</sub>).",
             "<p><b>Step 1: the expected return.</b> If you only have prices, find it: next year's price plus the dividend, divided by today's "
             "price, minus one.</p>"
             "<p><b>Step 2: make excess returns.</b> Subtract the risk-free rate from the stock. Do the same with the market if the question gives "
             "the market's <i>total</i> return.</p>"
             "<p><b>Step 3: take out the pay for market risk.</b> Beta times the market's excess return. What is left is alpha.</p>"
             "<p><b>Watch out:</b> read whether the number for the market is a total return or an excess return (a risk premium).</p>"))
@_former(["premie", "total", "kurs", "forventet", "total", "premie", "snitt", "kurs", "forventet"])
def _(r, form):
    f = r.choice(FIRMA)
    rf = r.choice([1.5, 2, 2.5, 3, 3.5, 4]) / 100
    p = r.choice([4, 4.5, 5, 5.5, 6, 6.5, 7]) / 100
    b = r.choice([0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4, 1.5])
    if form == "snitt":
        RiM = r.choice([45, 50, 55, 60, 65, 70, 80]) / 10000
        a = r.choice([-25, -20, 15, 20, 25, 30, 35, 40]) / 10000
        Ri = rund(a + b * RiM, 5)
        if abs(rund(Ri * 100, 2) - Ri * 100) > 1e-9 or Ri <= 0:
            raise Avvis("vil ha to desimaler i prosent")
        svar = Ri - b * RiM
        antall = r.choice(["three", "five", "eight"])
        q = (f"<p>Over the last {antall} years the average monthly excess return was {_pct(Ri, 2)} for {f} and {_pct(RiM, 2)} for the market index. "
             f"A regression of the stock's excess returns on those of the index gives a slope of {_et(b)}.</p>"
             "<p>What is the intercept of the regression, the alpha per month?</p>")
        kand = _bland(r, [(Ri - RiM, "Beta is left out. This only says how much more the stock gave than the index.")], [
            (b * RiM - Ri, "The sign is turned around. Alpha is what the stock gave minus what its beta explains."),
            (b * RiM, "This is the part that beta explains. Alpha is the rest of the average."),
            (Ri / b - RiM, "The stock's average is divided by beta first. Beta belongs to the market's return."),
        ])
        full = (HVA_ALFA
                + "<p><b>Step 1: the line goes through the averages.</b> A regression line always passes through the point given by the two averages. "
                  "The residuals are zero on average. So average R<sub>i</sub> = α + β × average R<sub>M</sub>.</p>"
                  f"<p><b>Step 2: the part that beta explains.</b> {_et(b)} × {_pct(RiM, 2)} = {_ep(b * RiM, 2)}.</p>"
                  f"<p><b>Step 3: the rest is alpha.</b> {_pct(Ri, 2)} − {_ep(b * RiM, 2)} = <b>{_pct(svar, 2)}</b> per month. In a figure this is where the "
                  "line crosses the vertical axis.</p>"
                  f"<p><b>Check.</b> With no market excess return, the line gives {_pct(svar, 2)}. With the average market return it gives {_pct(Ri, 2)}, "
                  "the stock's average. This repeats the calculation, so it only catches slips.</p>"
                  "<p><b>Remember:</b> both numbers are excess returns already. Do not subtract r<sub>f</sub> again.</p>")
        kort = (f"<p><b>{_pct(svar, 2)}.</b> The line goes through the averages, so α = {_pct(Ri, 2)} − {_et(b)} × {_pct(RiM, 2)} = "
                f"{_pct(Ri, 2)} − {_ep(b * RiM, 2)}.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.0003), lambda v: _pct(v, 2)), kort, full,
                        tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.0065))

    if form == "forventet":
        a = r.choice([-2, -1.5, -1, 1, 1.5, 2, 2.5, 3]) / 100
        svar = rf + a + b * p
        q = (f"<p>Your analysis of {f} gives an alpha of {_ep(a)} and a beta of {_et(b)}. The risk-free rate is {_ep(rf)} and the market's expected "
             f"excess return is {_ep(p)}.</p><p>What total return do you expect on the stock?</p>")
        kand = _bland(r, [(a + b * p, "This is the expected <i>excess</i> return. The risk-free rate comes on top.")], [
            (rf + b * p, "Alpha is missing. This is the return that only pays for the risk-free rate and the market risk."),
            (rf + a + b * (p - rf), "The risk-free rate is subtracted from a number that already is an excess return."),
            (rf + a + p, "Beta is missing. The market premium must be scaled with the market risk of this stock."),
        ])
        kort = (f"<p><b>{_ep(svar, 1)}.</b> Excess return: {_ep(a)} + {_et(b)} × {_ep(p)} = {_ep(a + b * p, 1)}. Add the risk-free rate of "
                f"{_ep(rf)}.</p>")
        full = (HVA_ALFA
                + f"<p><b>Step 1: pay for market risk.</b> β × {E_M} = {_et(b)} × {_ep(p)} = {_ep(b * p, 1)}.</p>"
                  f"<p><b>Step 2: add alpha.</b> The expected excess return is {_ep(a)} + {_ep(b * p, 1)} = {_ep(a + b * p, 1)}.</p>"
                  f"<p><b>Step 3: add the risk-free rate.</b> Capital R is an excess return. The total return is {_ep(rf)} + {_ep(a + b * p, 1)} = "
                  f"<b>{_ep(svar, 1)}</b>.</p>"
                  f"<p><b>Check.</b> Without alpha the stock would give {_ep(rf + b * p, 1)}. Your number must lie {_pp(abs(a))} "
                  f"{'above' if a > 0 else 'below'} that.</p>"
                  "<p><b>Remember:</b> r<sub>f</sub> + alpha + beta × premium. Leave out r<sub>f</sub> and you have the excess return.</p>")
        d = 1 if abs(rund(svar * 100, 1) - svar * 100) < 1e-9 else 2
        return sporsmal(q, _alt(svar, _velg(svar, kand), lambda v: _pct(v, d)), kort, full, tall=tallsvar(**PST))

    krav = rf + b * p
    rm = rf + p
    if form == "kurs":
        P0 = r.choice([80, 100, 120, 125, 150, 160, 200, 240, 250])
        div = r.choice([2, 3, 4, 5, 6, 8])
        P1 = P0 + r.randrange(2, 34)
        E = (P1 + div) / P0 - 1
        if abs(rund(E * 100, 1) - E * 100) > 1e-9:
            raise Avvis("vil ha én desimal i avkastningen")
    else:
        E = rund(krav + r.choice([-3, -2.5, -2, -1.5, -1.2, 1.2, 1.5, 1.8, 2, 2.4, 2.5, 3, 3.5]) / 100, 4)
        if abs(rund(E * 100, 1) - E * 100) > 1e-9:
            raise Avvis("vil ha én desimal i avkastningen")
    svar = E - krav
    if not 0.009 <= abs(svar) <= 0.045 or E < 0.03:
        raise Avvis("vil ha en alfa som på eksamen")
    premie = form == "premie" or (form == "kurs" and r.random() < 0.5)
    marked = f"the market's expected excess return is {_ep(p)}" if premie else f"the expected return on the market index is {_ep(rm)}"
    kand = _bland(r, [
        ((E - rf - b * (p - rf), "The risk-free rate is subtracted from the market's excess return. It already is an excess return.") if premie else
         (E - rf - b * rm, "Beta is multiplied by the market's total return. The pay for market risk is beta times the return <i>above</i> the "
                           "risk-free rate."))], [
        (E - b * p, "The risk-free rate is not subtracted from the stock's return. Alpha compares excess returns."),
        (krav - E, "The sign is turned around. Alpha is what you expect minus what the stock should give for its risk."),
        (E - rm, "Beta is missing. This compares the stock with the index as if they had the same market risk."),
        ((P1 / P0 - 1 - krav) if form == "kurs" else None, "The dividend is missing. The return is the gain in price plus the dividend."),
    ])
    if form == "kurs":
        q = (f"<p>{f} trades at {_nok(P0)}. You expect a price of {_nok(P1)} in one year and a dividend of {_nok(div)} just before that. The stock has a "
             f"beta of {_et(b)}. The risk-free rate is {_ep(rf)} and {marked}.</p><p>What is the alpha of the stock?</p>")
        steg1 = (f"<p><b>Step 1: the expected return.</b> ({tall(P1)} + {div})/{tall(P0)} − 1 = {_ep(E)}. As an excess return: {_ep(E)} − {_ep(rf)} = "
                 f"{_ep(E - rf)}.</p>")
        kort1 = f"Expected return ({tall(P1)} + {div})/{tall(P0)} − 1 = {_ep(E)}. "
    else:
        q = (f"<p>You expect {f} to return {_ep(E)} over the next year. The stock has a beta of {_et(b)}. The risk-free rate is {_ep(rf)} and "
             f"{marked}.</p><p>What is the alpha of the stock?</p>")
        steg1 = f"<p><b>Step 1: the stock's excess return.</b> {_ep(E)} − {_ep(rf)} = {_ep(E - rf)}.</p>"
        kort1 = ""
    prem = "" if premie else f" The market's excess return is {_ep(rm)} − {_ep(rf)} = {_ep(p)}."
    kort = (f"<p><b>{_ep(svar, 1)}.</b> {kort1}For its risk the stock should give {_ep(rf)} + {_et(b)} × {_ep(p)} = {_ep(krav, 1)}. Alpha is the "
            "difference.</p>")
    full = (HVA_ALFA + steg1
            + f"<p><b>Step 2: pay for market risk.</b>{prem} β × {E_M} = {_et(b)} × {_ep(p)} = {_ep(b * p, 1)}.</p>"
              f"<p><b>Step 3: alpha is the rest.</b> {_ep(E - rf)} − {_ep(b * p, 1)} = <b>{_ep(svar, 1)}</b>. "
            + ("You expect more than the risk justifies, so the stock looks cheap.</p>" if svar > 0 else
               "You expect less than the risk justifies, so the stock looks expensive. In the ten steps it is sold short.</p>")
            + f"<p><b>Check.</b> The CAPM return is {_ep(rf)} + {_ep(b * p, 1)} = {_ep(krav, 1)}. Your expected {_ep(E)} lies "
              f"{_pp(abs(svar))} {'above' if svar > 0 else 'below'} it.</p>"
              "<p><b>Remember:</b> alpha = expected return − CAPM return.</p>")
    d = 1 if abs(rund(svar * 100, 1) - svar * 100) < 1e-9 else 2
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.003), lambda v: _pct(v, d)), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# sim-startvekt · Steg 1 og 2: startposisjon og skalering
# ---------------------------------------------------------------------------
HVA_START = ("<p><b>What earns a stock its place.</b> Alpha is the reward for holding more of a stock than the index does. Firm-specific risk is "
             "the price you pay for it. So each stock gets a position equal to its alpha per unit of firm-specific <i>variance</i>. A high alpha "
             "with a lot of noise can end up with less than a small alpha that is almost certain.</p>")


@familie("sim-startvekt", tema="sim", antall=10, tittel="Weights inside the active portfolio (steps 1 and 2)",
         hjelp=hjelp3(
             "The active portfolio holds the stocks that have an alpha. You find how the money inside it is split between them.",
             "On the formula sheet, step 1: w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>). Step 2: divide each one by the sum of "
             "them, so the weights add up to 1. The bottom is the firm-specific <i>variance</i>, not the standard deviation. Neither beta nor "
             "the market is used yet.",
             "<p><b>Step 1: the firm-specific variance.</b> Square the firm-specific standard deviation. If you only have the total risk, subtract "
             "the market part, beta squared times the market variance, from the total variance.</p>"
             "<p><b>Step 2: the initial position.</b> Alpha divided by that variance, for every stock.</p>"
             "<p><b>Step 3: scale.</b> Add the initial positions and divide each one by the sum.</p>"
             "<p><b>Watch out:</b> an initial position can be larger than 1. It is no weight before you have scaled it.</p>"))
@_former(["to", "tre", "varians", "total", "to", "tre", "to", "varians", "total", "tre"])
def _(r, form):
    n = 3 if form == "tre" else 2
    navn, ak = _aksjer(r, n)
    EM, sM = _marked(r)
    if form == "varians":                                       # residualvariansen er gitt, som i høsteksamenene 2016 og 2017
        var = [r.choice([0.01, 0.0125, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.12]) for _ in ak]
        ak = [(a, b, sqrt(v)) for (a, b, e), v in zip(ak, var)]
    if form == "total":                                         # total risiko er gitt, så markedsdelen må ut først
        tot = [r.randrange(18, 41) / 100 for _ in ak]
        rest = [s * s - (b * sM) ** 2 for (a, b, e), s in zip(ak, tot)]
        if min(rest) < 0.006 or min(x / (s * s) for x, s in zip(rest, tot)) < 0.25:
            raise Avvis("markedsdelen kan ikke være nesten alt")
        ak = [(a, b, sqrt(x)) for (a, b, e), x in zip(ak, rest)]
    d = _ti(ak, EM, sM)
    i = r.randrange(n)
    j = (i + 1) % n
    svar = d["w"][i]
    if not (0.12 if n == 2 else 0.1) <= svar <= 0.88 or min(d["w"]) < 0.06 or len({round(a / e ** 2, 2) for a, b, e in ak}) < n:
        raise Avvis("vil ha vekter som sier noe")
    v = [e * e for a, b, e in ak]
    w0v = [rund(a / x, 4) for a, x in zip([z[0] for z in ak], v)]
    if form == "total":
        w0v = [rund(z[0] / rund(x, 5), 4) for z, x in zip(ak, v)]
    _stem(w0v[i] / sum(w0v) * 100, svar * 100)
    _grov(_r3(d["w0"][i]) / sum(_r3(x) for x in d["w0"]), svar, PST2)

    if form == "varians":
        hode, rader = ["Stock", "Alpha", "Beta", "Residual variance σ²(e)"], [[navn[k], _ep(ak[k][0]), _et(ak[k][1]), _et(v[k])] for k in range(n)]
    elif form == "total":
        hode, rader = ["Stock", "Alpha", "Beta", "Total standard deviation"], [[navn[k], _ep(ak[k][0]), _et(ak[k][1]), _ep(tot[k])] for k in range(n)]
    else:
        hode, rader = ["Stock", "Alpha", "Beta", r.choice(MERKE_E)], [[navn[k], _ep(ak[k][0]), _et(ak[k][1]), _ep(ak[k][2])] for k in range(n)]
    med_marked = form == "total" or r.random() < 0.4
    marked = (f" The market index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}." if med_marked else "")
    q = (f"<p>You estimate the single-index model for {'two' if n == 2 else 'three'} stocks.{marked}</p>" + _tab(hode, rader)
         + f"<p>What is the weight of {navn[i]} <i>inside</i> the active portfolio, when the weights add up to 1?</p>")

    def andel(tallene):
        su = sum(tallene)
        return tallene[i] / su
    alfa = [z[0] for z in ak]
    fast = {
        "to": [(andel([a / z[2] for a, z in zip(alfa, ak)]), "Alpha is divided by the standard deviation. The bottom of step 1 is the "
                                                           "<i>variance</i>, so square it first.")],
        "varians": [(andel([a / x ** 2 for a, x in zip(alfa, v)]), "The residual variance is squared once more. The table already gives a "
                                                                    "variance.")],
        "total": [(andel([a / s ** 2 for a, s in zip(alfa, tot)]) if form == "total" else None,
                   "The total variance is used. Take out the market part first, so only the firm-specific variance is left.")],
    }
    fast["tre"] = fast["to"]
    kand = _bland(r, fast[form], [
        (andel(alfa), "The money is split by alpha alone. The stock's noise, its firm-specific variance, must count as well."),
        (d["w"][j], f"This is the weight of {navn[j]}."),
        (d["w0"][i], "This is the initial position from step 1. It is not scaled yet, so the positions do not add up to 1."),
        (andel([1 / x for x in v]), "Alpha is left out. This gives the least risk, not the most alpha for the risk."),
        ((andel([a / x for a, x in zip(alfa, [sqrt(q_) for q_ in v])]) if form == "varians" else None),
         "The square root of the variance is taken first. Step 1 divides by the variance as it stands."),
    ])
    felt = _velg(svar, kand)
    vist = [_v(x) for x in v]
    if form == "total":
        steg0 = ("<p><b>Step 0: the firm-specific variance.</b> Take the market part out of the total variance. "
                 + " ".join(f"{navn[k]}: {_et(tot[k])}² − {_et(ak[k][1])}² × {_et(sM)}² = {vist[k]}." for k in range(n)) + "</p>")
    else:
        steg0 = ""
    kvad = "" if form in ("varians", "total") else "²"

    def nevner(k):
        return vist[k] if kvad == "" else f"{_et(ak[k][2])}²"
    steg1 = ("<p><b>Step 1: the initial positions.</b> "
             + " ".join(f"{navn[k]}: {_et(alfa[k])}/{nevner(k)} = {tall(w0v[k], 4)}." for k in range(n)) + "</p>")
    summen = tall(sum(w0v), 4)
    full = (HVA_START + steg0 + steg1
            + f"<p><b>Step 2: scale to a sum of 1.</b> The sum is {' + '.join(tall(x, 4) for x in w0v)} = {summen}. The weight of {navn[i]} is "
              f"{tall(w0v[i], 4)}/{summen} = <b>{_pct(svar)}</b>.</p>"
            + f"<p><b>Check.</b> The other weight{'s are' if n == 3 else ' is'} "
              f"{' and '.join(_pct(d['w'][k]) for k in range(n) if k != i)}. Together with your answer the sum is 100%. "
            + (f"{navn[max(range(n), key=lambda k: d['w'][k])]} gets the most, because it has the most alpha per unit of firm-specific variance.</p>")
            + "<p><b>Remember:</b> alpha over firm-specific variance, then divide by the sum. Beta"
            + (" is only used to take out the market part" if form == "total" else " and the market come in later steps") + ".</p>")
    if abs(sum(rund(x * 100, 1) for x in d["w"]) - 100) > 1e-6:
        raise Avvis("de viste vektene må summere til 100 %")
    kort = (f"<p><b>{_pct(svar)}.</b> Initial positions α/σ²(e): {', '.join(tall(x, 4) for x in w0v[:-1])} and {tall(w0v[-1], 4)}. "
            f"Divide {tall(w0v[i], 4)} by the sum of {summen}.</p>")
    return sporsmal(q, _alt(svar, felt, _pct), kort, full, tall=tallsvar(**PST2))


# ---------------------------------------------------------------------------
# sim-aktiv · Steg 3, 4 og 6: den aktive porteføljen som én aksje
# ---------------------------------------------------------------------------
HVA_AKTIV = ("<p><b>Treat the active portfolio as one stock.</b> After step 2 you no longer need the single stocks. The active portfolio has its own "
             "alpha, beta and firm-specific risk. Alpha and beta are weighted averages. The firm-specific risk is not. What happens in one firm has "
             "nothing to do with the other, so part of the noise cancels out.</p>")


@familie("sim-aktiv", tema="sim", antall=10, tittel="Alpha, beta and firm-specific risk of the active portfolio (steps 3, 4 and 6)",
         hjelp=hjelp3(
             "You put the stocks together and describe the active portfolio as if it were one stock, with one alpha, one beta and one firm-specific "
             "risk.",
             "On the formula sheet: α<sub>A</sub> = Σw<sub>i</sub>α<sub>i</sub> (step 3), σ²(e<sub>A</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>) (step 4) "
             "and β<sub>A</sub> = Σw<sub>i</sub>β<sub>i</sub> (step 6). The weights are the scaled ones, which add up to 1. Only step 4 squares the "
             "weights.",
             "<p><b>Step 1: the scaled weights.</b> If they are not given, divide alpha by firm-specific variance for each stock and scale the results "
             "to a sum of 1.</p>"
             "<p><b>Step 2: alpha or beta.</b> Multiply each stock's number by its weight and add.</p>"
             "<p><b>Step 3: firm-specific risk.</b> Square the weight and the standard deviation, multiply and add. Take the square root if the "
             "question wants a standard deviation.</p>"
             "<p><b>Watch out:</b> there is no covariance term in step 4. The firm-specific risks of two firms are uncorrelated.</p>"))
@_former(["alfa", "risiko", "beta", "risiko-gitt", "tre-beta", "risiko", "alfa", "beta", "risiko-gitt", "tre-risiko"])
def _(r, form):
    n = 3 if form.startswith("tre") else 2
    navn, ak = _aksjer(r, n)
    EM, sM = _marked(r)
    d = _ti(ak, EM, sM)
    if min(d["w"]) < 0.1 or max(d["w"]) > 0.88:
        raise Avvis("vil ha vekter som sier noe")
    alfa, beta, e = [z[0] for z in ak], [z[1] for z in ak], [z[2] for z in ak]
    merke = r.choice(MERKE_E)
    gitt = form == "risiko-gitt"
    if gitt:                                                    # vektene er gitt og runde
        w1 = r.choice([0.3, 0.35, 0.4, 0.45, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8])
        w = [w1, 1 - w1]
    else:
        w = d["w"]
    w0v = [rund(a / x ** 2, 4) for a, x in zip(alfa, e)]
    wv = [rund(x, 4) for x in w]
    if abs(sum(wv) - 1) > 1e-9:
        raise Avvis("de viste vektene må summere til 1")
    hode = ["Stock"] + (["Weight in the active portfolio"] if gitt else []) + ["Alpha", "Beta", merke]
    rader = [[navn[k]] + ([_ep(w[k])] if gitt else []) + [_ep(alfa[k]), _et(beta[k]), _ep(e[k])] for k in range(n)]
    maal = "risiko" if gitt else form.replace("tre-", "")
    intro = (f"<p>You estimate the single-index model for {'two' if n == 2 else 'three'} stocks and put them together in an active portfolio"
             + (" with these weights" if gitt else ", weighted as in the ten steps") + ".</p>")
    steg1 = ("" if gitt else
             "<p><b>Step 1: the weights.</b> Alpha over firm-specific variance: "
             + ", ".join(f"{_et(alfa[k])}/{_et(e[k])}² = {tall(w0v[k], 4)}" for k in range(n)) + f". The sum is {tall(sum(w0v), 4)}. Scaled: "
             + " and ".join([", ".join(tall(x, 4) for x in wv[:-1]), tall(wv[-1], 4)]) + ".</p>")
    if not gitt:
        for k in range(n):
            _stem(w0v[k] / sum(w0v), wv[k], 4)
    nr = "1" if gitt else "2"
    w3 = [_r3(x) for x in w]
    lik = [1 / n] * n
    psig = [(a / x) / sum(p / q_ for p, q_ in zip(alfa, e)) for a, x in zip(alfa, e)]
    palfa = [a / sum(alfa) for a in alfa]

    if maal == "risiko":
        var = sum((x * s) ** 2 for x, s in zip(w, e))
        svar = sqrt(var)
        _stem(sqrt(rund(sum((x * s) ** 2 for x, s in zip(wv, e)), 6)) * 100, svar * 100)
        _grov(sqrt(_r3(sum((x * s) ** 2 for x, s in zip(w3, e)))), svar, PST2)
        kand = _bland(r, [
            (sum(x * s for x, s in zip(w, e)), "This is the weighted average of the standard deviations. It misses that part of the noise cancels "
                                               "out."),
            (sqrt(sum(x * s * s for x, s in zip(w, e))), "The weights are not squared. In a variance both the weight and the standard deviation are "
                                                        "squared.")], [
            (sqrt(sum((x * s) ** 2 for x, s in zip(lik, e))), "Equal weights are used. The active portfolio weights each stock by alpha over "
                                                             "firm-specific variance." if not gitt else
             "Equal weights are used. The table gives the weights."),
            (sum(e) / n, "This is the plain average of the standard deviations, with no weights and no diversification."),
        ])
        led = " + ".join(f"{_et(wv[k])}² × {_et(e[k])}²" for k in range(n))
        q = intro + _tab(hode, rader) + "<p>What is the firm-specific standard deviation of the active portfolio, σ(e<sub>A</sub>)?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> Square the weights: {VAR_A} = {led} = {_v(var, 6)}. Take the square root.</p>")
        midt = (f"<p><b>Step {nr}: the firm-specific variance.</b> {VAR_A} = {led} = {_v(var, 6)}. There is no covariance term, since the "
                "firm-specific risks are uncorrelated.</p>"
                f"<p><b>Step {int(nr) + 1}: the square root.</b> {SIG_A} = <b>{_pct(svar)}</b>.</p>")
        sjekk = (f"<p><b>Check.</b> The weighted average of the standard deviations is {_pct(sum(x * s for x, s in zip(w, e)))}. Your number must be lower, "
                 "because the noise in the stocks partly cancels out.</p>")
        husk = "<p><b>Remember:</b> squared weights times firm-specific variances. Alpha and beta use plain weights.</p>"
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.003), _pct), kort, HVA_AKTIV + steg1 + midt + sjekk + husk, tall=tallsvar(**PST2))

    tallene = alfa if maal == "alfa" else beta
    svar = sum(x * t for x, t in zip(w, tallene))
    if maal == "alfa":
        T = dict(skala=100, enhet="%", rel=0.002, abs=0.011)
        vis = lambda x: _pct(x, 2)                              # noqa: E731
        _stem(sum(x * t for x, t in zip(wv, tallene)) * 100, svar * 100, 2)
        led = " + ".join(f"{tall(wv[k], 4)} × {_ep(alfa[k])}" for k in range(n))
        q = intro + _tab(hode, rader) + "<p>What is the alpha of the active portfolio?</p>"
        var = sum((x * s) ** 2 for x, s in zip(wv, e))
        sjekk = (f"<p><b>Check.</b> Step 4 gives {VAR_A} = {_v(var, 6)}. {ALF_A}/{VAR_A} must equal the sum of the initial positions: "
                 f"{tall(rund(svar, 6), 6)}/{_v(var, 6)} = {tall(rund(svar, 6) / rund(var, 6), 2)}. The sum in step 1 was {tall(sum(w0v), 2)}.</p>")
        _stem(rund(svar, 6) / rund(var, 6), sum(w0v), 2)
        navnet, sym, mind = "alpha", ALF_A, 0.0004
    else:
        T = dict(rel=0.002, abs=0.0061)
        vis = lambda x: tall(x, 2)                              # noqa: E731
        _stem(sum(x * t for x, t in zip(wv, tallene)), svar, 2)
        led = " + ".join(f"{tall(wv[k], 4)} × {_et(beta[k])}" for k in range(n))
        q = intro + _tab(hode, rader) + "<p>What is the beta of the active portfolio?</p>"
        sjekk = (f"<p><b>Check.</b> A weighted average with positive weights lies between the lowest and the highest number, here {_et(min(beta))} and "
                 f"{_et(max(beta))}. {navn[max(range(n), key=lambda k: w[k])]} has the largest weight, so the answer is pulled towards its beta.</p>")
        navnet, sym, mind = "beta", BET_A, 0.012
    _grov(sum(x * t for x, t in zip(w3, tallene)), svar, T)
    kand = _bland(r, [], [
        (sum(tallene) / n, "This is the plain average. The stocks do not have the same weight in the active portfolio."),
        (sum(x * t for x, t in zip(psig, tallene)), "The weights come from alpha over the standard deviation. Step 1 divides by the <i>variance</i>."),
        (sum(x * t for x, t in zip(palfa, tallene)), "The weights are proportional to alpha alone. The firm-specific variance must be in the bottom."),
        (sum(x * t for x, t in zip(w[::-1], tallene)) if n == 2 else None, "The two weights have changed places."),
        (sum(x * x * t for x, t in zip(w, tallene)), f"The weights are squared. That belongs to the variance in step 4. For {navnet} you use plain "
                                                     "weights."),
    ])
    kort = (f"<p><b>{vis(svar)}.</b> Scaled weights {', '.join(tall(x, 4) for x in wv[:-1])} and {tall(wv[-1], 4)}. {sym} = {led}.</p>")
    midt = f"<p><b>Step 2: the weighted average.</b> {sym} = {led} = <b>{vis(svar)}</b>.</p>"
    husk = f"<p><b>Remember:</b> {navnet} is a weighted average with plain weights. Only the firm-specific variance squares them.</p>"
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=mind), vis), kort, HVA_AKTIV + steg1 + midt + sjekk + husk, tall=tallsvar(**T))


# ---------------------------------------------------------------------------
# sim-justert · Steg 5, 7 og 8: hvor mye i den aktive porteføljen og i markedet
# ---------------------------------------------------------------------------
HVA_JUST = ("<p><b>How far you move away from the index.</b> Step 5 compares two prices: the alpha you get per unit of firm-specific variance and the "
            "excess return the index gives per unit of market variance. Step 7 corrects for beta. The active stocks carry market exposure of their "
            "own. The higher their beta, the less of the index you need beside them, so the active share goes up.</p>")


@familie("sim-justert", tema="sim", antall=10, tittel="How much in the active portfolio and in the market (steps 5, 7 and 8)",
         hjelp=hjelp3(
             "The active portfolio is ready. You decide how much of the risky money goes into it and how much stays in the market index.",
             "On the formula sheet, step 5: w<sub>A</sub><sup>0</sup> = [α<sub>A</sub>/σ²(e<sub>A</sub>)]/[E(R<sub>M</sub>)/σ<sub>M</sub>²]. "
             "Step 7: w<sub>A</sub>* = w<sub>A</sub><sup>0</sup>/[1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup>]. Step 8: the market gets "
             "1 − w<sub>A</sub>*. Each stock gets w<sub>A</sub>* times its weight inside the active portfolio.",
             "<p><b>Step 1: two ratios.</b> Alpha over firm-specific variance for the active portfolio. Expected excess return over variance for "
             "the market. Divide the first by the second.</p>"
             "<p><b>Step 2: adjust for beta.</b> Put the result into step 7. Take care with the sign: one minus beta, not beta minus one.</p>"
             "<p><b>Step 3: read what is asked.</b> The active portfolio, the market (the rest) or a single stock (multiply by its weight inside "
             "the active portfolio).</p>"
             "<p><b>Quick check:</b> with a beta below one, the adjusted weight is smaller than the first one. With a beta above one it is larger.</p>"))
@_former(["aktiv", "aksje", "marked", "en", "aktiv", "aksje", "fond", "marked", "en", "aksje"])
def _(r, form):
    EM, sM = _marked(r)
    bA = r.choice([0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4, 1.5])
    aA = r.choice([0.8, 1, 1.2, 1.4, 1.5, 1.6, 1.8, 2, 2.2, 2.5, 3]) / 100
    if form == "en":                                            # én aksje, total risiko gitt (høst 2019, oppgave 2)
        tot = r.randrange(20, 41) / 100
        vA = tot * tot - (bA * sM) ** 2
        if vA < 0.3 * tot * tot:
            raise Avvis("markedsdelen kan ikke være nesten alt")
        sA = sqrt(vA)
    else:
        sA = r.randrange(7, 25) / 100
        vA = sA * sA
    d = _to(aA, vA, bA, EM, sM)
    if not 0.15 <= d["wA"] <= 0.88 or abs(d["wA"] - d["wA0"]) < 0.015:
        raise Avvis("vil ha en aktiv andel som sier noe")
    g = _to(_r3(aA), _r3(vA), bA, EM, sM, _r3)
    f = r.choice(FIRMA)
    marked = f"The market index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}."
    w_i = r.choice([0.22, 0.28, 0.34, 0.38, 0.42, 0.46, 0.55, 0.58, 0.64, 0.68, 0.74])
    if form == "aktiv":
        svar, grovt = d["wA"], g["wA"]
        q = (f"<p>You have built an active portfolio of the stocks you follow. It has an alpha of {_ep(aA)}, a beta of {_et(bA)} and a firm-specific "
             f"standard deviation of {_ep(sA)}. {marked}</p><p>How large a share of the optimal risky portfolio is the active portfolio?</p>")
    elif form == "fond":
        svar, grovt = d["wA"], g["wA"]
        q = (f"<p>An active fund expects an alpha of {_ep(aA)} after fees. It has a beta of {_et(bA)} and a residual standard deviation of "
             f"{_ep(sA)}. You can also buy the market index. It has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}.</p>"
             "<p>How much of your risky money should go into the fund, if you want the highest Sharpe ratio?</p>")
    elif form == "marked":
        svar, grovt = d["wM"], g["wM"]
        q = (f"<p>Your active portfolio has an alpha of {_ep(aA)}, a beta of {_et(bA)} and an idiosyncratic standard deviation of {_ep(sA)}. "
             f"{marked}</p><p>What is the weight of the market index in the optimal risky portfolio?</p>")
    elif form == "aksje":
        svar, grovt = d["wA"] * w_i, g["wA"] * w_i
        q = (f"<p>{f} makes up {_ep(w_i)} of your active portfolio. The active portfolio has an alpha of {_ep(aA)}, a beta of {_et(bA)} and a "
             f"firm-specific standard deviation of {_ep(sA)}. {marked}</p>"
             f"<p>What is the weight of {f} in the optimal risky portfolio of stocks and the index?</p>")
    else:
        svar, grovt = d["wA"], g["wA"]
        q = (f"<p>You follow only one stock, {f}. You expect an alpha of {_ep(aA)}. The stock has a beta of {_et(bA)} and a <i>total</i> standard "
             f"deviation of {_ep(tot)}. {marked}</p><p>How much of the optimal risky portfolio is in {f}, when the rest is in the index?</p>")
    x, m = aA / vA, EM / sM ** 2
    # Tallene som vises: to forhold med to desimaler er for grovt, så de vises med fire.
    vis_v = rund(vA, 5)
    x4, m4 = rund(aA / vis_v, 4), rund(m, 4)
    w04 = rund(x4 / m4, 4)
    w4 = rund(w04 / (1 + (1 - bA) * w04), 4)
    vist = {"marked": 1 - w4, "aksje": w4 * w_i}.get(form, w4)
    _stem(vist * 100, svar * 100)
    _grov(grovt, svar, PST2)

    def videre(w0):                                             # samme sluttregning med en feil verdi inn i steg 7
        w = w0 / (1 + (1 - bA) * w0)
        return {"marked": 1 - w, "aksje": w * w_i}.get(form, w)
    ferdig = {"marked": lambda w: 1 - w, "aksje": lambda w: w * w_i}.get(form, lambda w: w)
    fast = [(ferdig(d["wA0"]), "Step 7 is missing. This stops at the first weight, before the correction for beta.")]
    if form == "aksje":
        fast.append((w_i, "This is the weight inside the active portfolio. The active portfolio is only a part of the risky portfolio, so multiply "
                          "by its share."))
    if form == "en":
        fast.insert(0, (videre((aA / tot ** 2) / m), "The total variance is used. Step 5 needs the firm-specific part, so take out beta squared "
                                                     "times the market variance."))
    def rimelig(v):                                             # en andel langt utenfor 0 til 100 % avslører seg selv
        return v if -0.25 <= v <= 1.4 else None
    kand = _bland(r, fast, [
        (rimelig(ferdig(d["wA0"] / (1 + (bA - 1) * d["wA0"]))), "The sign in step 7 is turned around. The bottom is 1 plus (1 − β<sub>A</sub>) times the first "
                                                       "weight."),
        (rimelig(videre((aA / vA) / (EM / sM))), "The market's standard deviation is not squared in step 5. The excess return is divided by the variance."),
        (videre((aA / sA) / m), "The firm-specific standard deviation is not squared in step 5. Alpha is divided by the variance."),
        (d["wA"] if form == "marked" else (d["wM"] if form != "aksje" else d["wA"]),
         "This is the share of the active portfolio. The question asks for the index." if form == "marked" else
         "This is the whole active portfolio. The question asks for one of the stocks in it." if form == "aksje" else
         "This is what goes into the index. The question asks for the active part."),
    ])
    steg0 = ("" if form != "en" else
             f"<p><b>First: the firm-specific variance.</b> {_et(tot)}² − {_et(bA)}² × {_et(sM)}² = {_v(vA)}. With one stock, that stock is the whole "
             "active portfolio.</p>")
    kvad = _v(vA) if form == "en" else f"{_et(sA)}²"
    full = (HVA_JUST + steg0
            + f"<p><b>Step 5: the first weight.</b> Active: {_et(aA)}/{kvad} = {tall(x4, 4)}. Market: {_et(EM)}/{_et(sM)}² = {tall(m4, 4)}. "
              f"{W0_A} = {tall(x4, 4)}/{tall(m4, 4)} = {tall(w04, 4)}.</p>"
              f"<p><b>Step 7: adjust for beta.</b> {WS_A} = {tall(w04, 4)}/[1 + (1 − {_et(bA)}) × {tall(w04, 4)}] = "
            + (f"<b>{_pct(svar)}</b>" if form not in ("marked", "aksje") else tall(w4, 4)) + f". Beta is {'below' if bA < 1 else 'above'} 1, so the "
              f"share {'falls' if bA < 1 else 'rises'} from the first weight.</p>"
            + (f"<p><b>Step 8: the index gets the rest.</b> 1 − {tall(w4, 4)} = <b>{_pct(svar)}</b>.</p>" if form == "marked" else
               f"<p><b>Step 8: the single stock.</b> {tall(w4, 4)} × {_ep(w_i)} = <b>{_pct(svar)}</b>.</p>" if form == "aksje" else ""))
    y4 = rund(m4 - rund(bA * x4, 4), 4)
    _stem({"marked": 1 - x4 / (x4 + y4), "aksje": x4 / (x4 + y4) * w_i}.get(form, x4 / (x4 + y4)) * 100, svar * 100)
    full += (f"<p><b>Check.</b> Think in positions instead. The active portfolio's position is {tall(x4, 4)}. It already brings {_et(bA)} × {tall(x4, 4)} = "
             f"{tall(bA * x4, 4)} of market exposure, so the index needs only {tall(m4, 4)} − {tall(bA * x4, 4)} = {tall(y4, 4)}. The active share is "
             f"{tall(x4, 4)}/({tall(x4, 4)} + {tall(y4, 4)}) = {tall(x4 / (x4 + y4), 3)}, the same as in step 7.</p>"
             "<p><b>Remember:</b> step 5 gives a first weight, step 7 corrects it for beta and step 8 gives the rest to the index.</p>")
    _stem(x4 / (x4 + y4), w4, 3)
    slutt = {"marked": " The index gets the rest.", "aksje": f" Multiply by {_ep(w_i)}."}.get(form, "")
    kort = (f"<p><b>{_pct(svar)}.</b> {W0_A} = {tall(x4, 4)}/{tall(m4, 4)} = {tall(w04, 4)}. Adjusted for beta: {WS_A} = {tall(w4, 4)}.{slutt}</p>")
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.008), _pct), kort, full, tall=tallsvar(**PST2))


# ---------------------------------------------------------------------------
# sim-sharpe · Steg 9 og 10: forventet meravkastning, risiko og Sharpe-rate
# ---------------------------------------------------------------------------
HVA_SHARPE = ("<p><b>What the portfolio is made of.</b> You hold the index and the active stocks. The index has a beta of 1. So the beta of the whole "
              "portfolio is the market weight plus the active weight times its beta. That part earns the market's premium. The active part also "
              "earns alpha. Market risk and firm-specific risk are uncorrelated, so they add up as variances.</p>")


@familie("sim-sharpe", tema="sim", antall=10, tittel="Expected excess return, risk and Sharpe ratio of the portfolio (steps 9 and 10)",
         hjelp=hjelp3(
             "You have the final weights. Now you describe the whole risky portfolio: what it earns, how much it moves and how good that trade is.",
             "On the formula sheet, step 9: E[R<sub>P</sub>] = (w<sub>M</sub>* + w<sub>A</sub>*β<sub>A</sub>)E[R<sub>M</sub>] + "
             "w<sub>A</sub>*α<sub>A</sub>. Step 10: σ<sub>P</sub>² = (w<sub>M</sub>* + w<sub>A</sub>*β<sub>A</sub>)²σ<sub>M</sub>² + "
             "[w<sub>A</sub>*σ(e<sub>A</sub>)]². The Sharpe ratio is E[R<sub>P</sub>]/σ<sub>P</sub>. These are excess returns already.",
             "<p><b>Step 1: the beta of the portfolio.</b> The market weight plus the active weight times its beta. With single stocks, add weight "
             "times beta for each of them.</p>"
             "<p><b>Step 2: expected excess return.</b> That beta times the market's excess return, plus weight times alpha.</p>"
             "<p><b>Step 3: the variance.</b> The portfolio beta squared times the market variance, plus the squared weight times the firm-specific "
             "variance. Take the root.</p>"
             "<p><b>Step 4: the Sharpe ratio.</b> Divide. Compare with the index alone: the optimal portfolio must do better.</p>"))
@_former(["sharpe", "forventet", "vekter", "sigma", "hele", "vekter", "forventet", "sharpe", "sigma", "vekter-s"])
def _(r, form):
    EM, sM = _marked(r)
    SM = EM / sM
    if form.startswith("vekter"):                               # endelige vekter i aksjer og marked, som i Solver-arket
        navn, ak = _aksjer(r, 2)
        d = _ti(ak, EM, sM)
        w = [rund(x, 2) for x in d["wi"]]
        wM = rund(1 - sum(w), 2)
        if min(w) < 0.06 or not 0.1 <= wM <= 0.8:
            raise Avvis("vil ha vekter som sier noe")
        a, b, e = zip(*ak)
        bP = wM + sum(x * y for x, y in zip(w, b))
        alfa = sum(x * y for x, y in zip(w, a))
        ev = sum((x * y) ** 2 for x, y in zip(w, e))
        wA, bA = sum(w), None
        q0 = ("<p>You have found the optimal risky portfolio of two stocks and the market index. "
              f"The index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}.</p>"
              + _tab(["", "Weight", "Alpha", "Beta", r.choice(MERKE_E)],
                     [[navn[k], _ep(w[k]), _ep(a[k]), _et(b[k]), _ep(e[k])] for k in range(2)] + [["Market index", _ep(wM), "0%", "1", "0%"]]))
        blinke = " + ".join(f"{_et(w[k])} × {_et(b[k])}" for k in range(2))
        beta_t = f"{_et(wM)} + {blinke}"
        alfa_t = " + ".join(f"{_et(w[k])} × {_ep(a[k])}" for k in range(2))
        ev_t = " + ".join(f"({_et(w[k])} × {_et(e[k])})²" for k in range(2))
        utenb = wM + sum(w)
    else:
        bA = r.choice([0.5, 0.6, 0.7, 0.75, 0.8, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5])
        aA = r.choice([1, 1.2, 1.4, 1.5, 1.6, 1.8, 2, 2.2, 2.5]) / 100
        sA = r.randrange(7, 21) / 100
        d = _to(aA, sA * sA, bA, EM, sM)
        if not 0.2 <= d["wA"] <= 0.85:
            raise Avvis("vil ha en aktiv andel som sier noe")
        wA = d["wA"] if form == "hele" else rund(d["wA"], 2)
        wM = 1 - wA
        bP, alfa, ev = wM + wA * bA, wA * aA, (wA * sA) ** 2
        intro = (f"<p>Your active portfolio has an alpha of {_ep(aA)}, a beta of {_et(bA)} and a firm-specific standard deviation of {_ep(sA)}. "
                 f"The market index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}.")
        q0 = intro + ("</p>" if form == "hele" else
                      f" You put {_ep(wA)} of the risky money in the active portfolio and {_ep(wM)} in the index.</p>")
        wAt, wMt = (tall(wA, 4), tall(1 - rund(wA, 4), 4)) if form == "hele" else (_et(wA), _et(rund(wM, 4)))
        beta_t = f"{wMt} + {wAt} × {_et(bA)}"
        alfa_t = f"{wAt} × {_ep(aA)}"
        ev_t = f"({wAt} × {_et(sA)})²"
        utenb = 1.0
    E = bP * EM + alfa
    v = bP ** 2 * sM ** 2 + ev
    s = sqrt(v)
    S = E / s
    if S <= SM * 1.02:
        raise Avvis("forbedringen skal synes")
    bPv, Ev, vv = rund(bP, 4), rund(E, 5), rund(v, 5)
    _stem((bPv * EM + rund(alfa, 6)) * 1000, Ev * 1000, 2)
    _stem((bPv ** 2 * sM ** 2 + ev) * 1000, vv * 1000, 2)
    _stem(sqrt(vv), s, 4)
    vis3 = lambda x: tall(x, 3)                                 # noqa: E731
    steg_b = f"<p><b>Step 1: the beta of the portfolio.</b> {beta_t} = {_et(bPv, 0, 4)}.</p>"
    steg_E = (f"<p><b>Step 9: expected excess return.</b> {_et(bPv, 0, 4)} × {_ep(EM)} + {alfa_t} = "
              f"{'<b>' if form == 'forventet' else ''}{_pct(E, 2)}{'</b>' if form == 'forventet' else ''}.</p>")
    steg_s = (f"<p><b>Step 10: the risk.</b> {SIG_P}² = {_et(bPv, 0, 4)}² × {_et(sM)}² + {ev_t} = {tall(vv, 5)}. The root is "
              f"{'<b>' if form == 'sigma' or form == 'vekter-s' else ''}{_pct(s, 2 if form not in ('sigma', 'vekter-s') else 1)}"
              f"{'</b>' if form == 'sigma' or form == 'vekter-s' else ''}.</p>")

    if form == "forventet":
        svar = E
        _stem(rund(E, 4) * 100, E * 100, 2)
        q = q0 + "<p>What is the expected excess return of the whole risky portfolio?</p>"
        kand = _bland(r, [(utenb * EM + alfa, "Beta is left out. The active part does not earn the full market premium, only its beta times the "
                                              "premium.")], [
            (wA * (aA + bA * EM), "The index position is missing. The money in the index earns the market's excess return as well."),
            (bP * EM + aA, "Alpha is not multiplied by the active weight. Only the active part of the money earns it."),
            (bP * EM, "Alpha is missing. This is only the pay for market risk."),
        ])
        T = dict(skala=100, enhet="%", rel=0.002, abs=0.021)
        _grov(_r3(bP) * EM + _r3(alfa), svar, T)
        kort = (f"<p><b>{_pct(E, 2)}.</b> The portfolio beta is {beta_t} = {_et(bPv, 0, 4)}. Times {_ep(EM)}, plus {alfa_t} of alpha.</p>")
        full = (HVA_SHARPE + steg_b + steg_E
                + f"<p><b>Check.</b> Take the two parts one by one. The index gives {wMt} × {_ep(EM)} = {_pct(wM * EM, 2)}. The active portfolio gives "
                  f"{wAt} × ({_ep(aA)} + {_et(bA)} × {_ep(EM)}) = {_pct(wA * (aA + bA * EM), 2)}. The sum is {_pct(E, 2)}.</p>"
                  "<p><b>Remember:</b> portfolio beta times the premium, plus the active weight times alpha. This is an excess return, so do not subtract "
                  "r<sub>f</sub> again.</p>")
        _stem(rund(wM * EM, 4) * 100 + rund(wA * (aA + bA * EM), 4) * 100, E * 100, 2)
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.0012), lambda x: _pct(x, 2)), kort, full, tall=tallsvar(**T))

    if form in ("sigma", "vekter-s"):
        svar = s
        _grov(sqrt(_r3(_r3(bP) ** 2 * sM ** 2 + _r3(ev))), svar, PST2)
        _stem(sqrt(vv) * 100, s * 100)
        q = q0 + "<p>What is the standard deviation of the whole risky portfolio?</p>"
        lin = (sum(x * y for x, y in zip(w, e)) if form == "vekter-s" else wA * sA)
        ukv = (sum(x * y * y for x, y in zip(w, e)) if form == "vekter-s" else wA * sA * sA)
        kand = _bland(r, [(bP * sM + lin, "The standard deviations are added. The two kinds of risk are uncorrelated, so add the variances and take the "
                                          "root.")], [
            (sqrt(bP ** 2 * sM ** 2 + ukv), "The weights in the firm-specific part are not squared. A weight enters a variance squared."),
            (bP * sM, "The firm-specific risk is missing. This is only the part of the risk that comes from the market."),
            (sqrt(utenb ** 2 * sM ** 2 + ev), "Beta is left out. The active stocks do not have the same market risk as the index."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> Portfolio beta {_et(bPv, 0, 4)}. Variance {_et(bPv, 0, 4)}² × {_et(sM)}² + {ev_t} = {tall(vv, 5)}. Take the "
                "root.</p>")
        full = (HVA_SHARPE + steg_b + steg_s
                + f"<p><b>Check.</b> The market part alone gives {_et(bPv, 0, 4)} × {_ep(sM)} = {_pct(bP * sM)}. The firm-specific part alone gives "
                  f"{_pct(sqrt(ev))}. The total must be larger than each of them and smaller than their sum.</p>"
                  "<p><b>Remember:</b> portfolio beta squared times market variance, plus squared weights times firm-specific variance.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.003), _pct), kort, full, tall=tallsvar(**PST2))

    svar = S
    if form == "hele":
        g = _to(_r3(aA), _r3(sA * sA), bA, EM, sM, _r3)
        _grov(rund(g["S"], 4), svar, SHARPE)
        q = q0 + "<p>What is the Sharpe ratio of the optimal risky portfolio of the active portfolio and the index?</p>"
        x4, m4 = rund(aA / sA ** 2, 4), rund(EM / sM ** 2, 4)
        w04 = rund(x4 / m4, 4)
        _stem(w04 / (1 + (1 - bA) * w04), wA, 4)
        steg_b = (f"<p><b>Steps 5 to 8: the weights.</b> {W0_A} = {tall(x4, 4)}/{tall(m4, 4)} = {tall(w04, 4)}. Adjusted for beta, {WS_A} = {wAt} and "
                  f"{WS_M} = {wMt}. The portfolio beta is {beta_t} = {_et(bPv, 0, 4)}.</p>")
    else:
        q = q0 + "<p>What is the Sharpe ratio of the whole risky portfolio?</p>"
        _grov(_r3(E) / _r3(s), svar, SHARPE)
    _stem(Ev / rund(s, 4), S, 3)
    rf = r.choice([2, 2.5, 3]) / 100
    lin = (sum(x * y for x, y in zip(w, e)) if form == "vekter" else wA * sA)
    kand = _bland(r, [(SM, "This is the Sharpe ratio of the index alone. The active stocks lift it.")], [
        (E / (bP * sM + lin), "The two kinds of risk are added as standard deviations. Add the variances and take the root."),
        (bP * EM / s, "Alpha is missing in the expected excess return. Then the stocks only add noise."),
        ((utenb * EM + alfa) / sqrt(utenb ** 2 * sM ** 2 + ev), "Beta is left out. The stocks get the same market risk and premium as the index."),
        (E / (bP * sM), "The firm-specific risk is missing in the bottom. Alpha never comes without it."),
    ])
    topp = sqrt(SM ** 2 + (sum((x / y) ** 2 for x, y in zip(a, e)) if form == "vekter" else (aA / sA) ** 2))
    kort = (f"<p><b>{vis3(S)}.</b> Portfolio beta {_et(bPv, 0, 4)}. Expected excess return {_pct(E, 2)} and standard deviation {_pct(s, 2)}. Divide.</p>")
    full = (HVA_SHARPE + steg_b + steg_E + steg_s
            + f"<p><b>Then: the Sharpe ratio.</b> {_pct(E, 2)}/{_pct(s, 2)} = <b>{vis3(S)}</b>.</p>"
              f"<p><b>Check.</b> The index alone gives {_ep(EM)}/{_ep(sM)} = {vis3(SM)}. Your portfolio beats it, as the optimal risky portfolio must. If you get "
              "a positive number below the index, look for a slip in the calculation.</p>"
              "<p><b>Remember:</b> E(R<sub>P</sub>) is an excess return already. Do not subtract r<sub>f</sub> once more.</p>")
    if S > topp + 1e-9:
        raise Avvis("umulig Sharpe-rate")
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.006), vis3), kort, full, tall=tallsvar(**SHARPE))


# ---------------------------------------------------------------------------
# sim-inforate · Informasjonsraten: hva de aktive posisjonene er verdt
# ---------------------------------------------------------------------------
HVA_IR = ("<p><b>What the active stocks are worth.</b> The information ratio is alpha divided by firm-specific standard deviation. It is the reward for "
          "the noise you take on when you leave the index. The market bet and the bets on single firms are independent of each other. Then the "
          "<i>squares</i> of their ratios add up in the optimal portfolio.</p>")


@familie("sim-inforate", tema="sim", antall=10, tittel="The information ratio: the gain over holding only the market",
         hjelp=hjelp3(
             "The question asks what the active stocks add to the index. The information ratio measures how good the alpha is compared with the noise "
             "that follows it.",
             "Not on the formula sheet: S<sub>P</sub>² = S<sub>M</sub>² + [α<sub>A</sub>/σ(e<sub>A</sub>)]² for the optimal portfolio. The last term is "
             "the sum of [α<sub>i</sub>/σ(e<sub>i</sub>)]² over the stocks. At the risk of the market, the extra return is "
             "(S<sub>P</sub> − S<sub>M</sub>)σ<sub>M</sub>.",
             "<p><b>Step 1: one ratio for each source.</b> The market has its Sharpe ratio. Each stock has alpha over firm-specific standard deviation.</p>"
             "<p><b>Step 2: square and add.</b> A negative alpha counts just as much as a positive one, because its square is positive.</p>"
             "<p><b>Step 3: take the root.</b> That is the Sharpe ratio of the optimal portfolio.</p>"
             "<p><b>Step 4: in percent.</b> To turn a higher Sharpe ratio into return, multiply the difference by a standard deviation.</p>"
             "<p><b>Watch out:</b> the ratios themselves cannot be added.</p>"))
@_former(["to", "ir", "ekstra", "krav", "to-neg", "gebyr", "ekstra", "ir", "krav", "to"])
def _(r, form):
    vis3 = lambda x: tall(x, 3)                                 # noqa: E731
    EM, sM = _marked(r)
    SM = EM / sM
    if form.startswith("to"):
        n = 2
        navn, ak = _aksjer(r, n, neg=1 if form == "to-neg" else 0)
        ir = [a / e for a, b, e in ak]
        if max(abs(x) for x in ir) > 0.3 or min(abs(x) for x in ir) < 0.05 or abs(abs(ir[0]) - abs(ir[1])) < 0.01:
            raise Avvis("vil ha vanlige informasjonsrater")
        svar = sqrt(SM ** 2 + sum(x * x for x in ir))
        kv = [rund(x * x, 5) for x in [SM] + ir]
        _stem(sqrt(sum(kv)), svar, 3)
        _grov(sqrt(sum(_r3(x) ** 2 for x in [SM] + ir)), svar, SHARPE)
        q = ("<p>You estimate the single-index model for two stocks. The market index has an expected excess return of "
             f"{_ep(EM)} and a standard deviation of {_ep(sM)}. You can sell short.</p>"
             + _tab(["Stock", "Alpha", "Beta", r.choice(MERKE_E)], [[navn[k], _ep(ak[k][0]), _et(ak[k][1]), _ep(ak[k][2])] for k in range(n)])
             + "<p>You combine the stocks and the index in the best possible way. What Sharpe ratio can you reach?</p>")
        kand = _bland(r, [(SM + sum(abs(x) for x in ir), "The ratios are added. Only their squares add up.")], [
            (SM ** 2 + sum(x * x for x in ir), "The last square root is missing. This is the Sharpe ratio squared."),
            (sqrt(SM ** 2 + sum(ir) ** 2), "The two stock ratios are added before they are squared. Square each one first."),
            (SM, "This is the index alone. Any alpha different from zero lifts the Sharpe ratio."),
            (sqrt(SM ** 2 + max(abs(x) for x in ir) ** 2), "Only the stock with the best ratio is used. The other one adds something too."),
        ])
        led = " + ".join(f"{tall(x, 5)}" for x in kv)
        kort = (f"<p><b>{vis3(svar)}.</b> Square and add: ({_ep(EM)}/{_ep(sM)})² + " + " + ".join(f"({_ep(a)}/{_ep(e)})²" for a, b, e in ak)
                + f" = {tall(sum(kv), 5)}. Take the root.</p>")
        d = _ti(ak, EM, sM)
        full = (HVA_IR
                + f"<p><b>Step 1: the ratios.</b> Index: {_ep(EM)}/{_ep(sM)} = {tall(SM, 4)}. "
                + " ".join(f"{navn[k]}: {_ep(ak[k][0])}/{_ep(ak[k][2])} = {tall(ir[k], 4)}." for k in range(n)) + "</p>"
                + f"<p><b>Step 2: square and add.</b> {led} = {tall(sum(kv), 5)}."
                + (" The negative alpha helps as well, because you can sell that stock short.</p>" if min(ir) < 0 else "</p>")
                + f"<p><b>Step 3: the root.</b> √{tall(sum(kv), 5)} = <b>{vis3(svar)}</b>.</p>"
                + f"<p><b>Check.</b> The ten steps give the same number the long way: {_pct(d['wA'])} in the active portfolio, an expected excess return of "
                  f"{_pct(d['E'], 2)} and a standard deviation of {_pct(d['s'], 2)}. The ratio is {vis3(rund(d['E'], 4) / rund(d['s'], 4))}.</p>"
                  "<p><b>Remember:</b> squares add up, ratios do not. Use this to check your ten steps. The formula is not on the sheet.</p>")
        _stem(rund(d["E"], 4) / rund(d["s"], 4), svar, 3)
        if not 0.05 < d["wA"] < 0.95 or d["s"] > 0.26:
            raise Avvis("vil ha en vanlig aktiv andel")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.006), vis3), kort, full, tall=tallsvar(**SHARPE))

    if form == "ir":
        SM = r.choice([0.3, 0.32, 0.35, 0.38, 0.4, 0.42, 0.45])
        ir = r.sample([0.1, 0.12, 0.15, 0.18, 0.2, 0.22, 0.25, 0.28, 0.3], 3)
        ir[r.randrange(3)] *= -1
        svar = sqrt(SM ** 2 + sum(x * x for x in ir))
        q = (f"<p>The market index has a Sharpe ratio of {_et(SM)}. You follow three stocks. Their information ratios, alpha over firm-specific standard "
             f"deviation, are {_et(ir[0])}, {_et(ir[1])} and {_et(ir[2])}. You can sell short.</p>"
             "<p>What is the Sharpe ratio of the optimal risky portfolio?</p>")
        pos = [x for x in ir if x > 0]
        neg = [x for x in ir if x < 0][0]
        kand = _bland(r, [(sqrt(SM ** 2 + sum(x * x for x in pos)), "The stock with the negative ratio is left out. A negative alpha is worth just as "
                                                                    "much, because you can sell the stock short.")], [
            (SM + sum(ir), "The ratios are added with their signs. Only squares add up."),
            (sqrt(SM ** 2 + sum(x * x for x in pos) - neg ** 2), "The square of the negative ratio is subtracted. A square is always added."),
            (sqrt(SM ** 2 + sum(ir) ** 2), "The three ratios are added before they are squared. Square each one first."),
            (svar ** 2, "The last square root is missing. This is the Sharpe ratio squared."),
        ])
        kv = [SM ** 2] + [x * x for x in ir]
        led = " + ".join(_et(x) for x in kv)
        kort = f"<p><b>{vis3(svar)}.</b> Square and add: {led} = {_et(sum(kv))}. Take the root.</p>"
        full = (HVA_IR
                + f"<p><b>Step 1: square each ratio.</b> The index gives {_et(SM)}² = {_et(kv[0])}. The stocks give "
                  f"{_et(kv[1])}, {_et(kv[2])} and {_et(kv[3])}. The minus sign disappears.</p>"
                  f"<p><b>Step 2: add.</b> {led} = {_et(sum(kv))}.</p>"
                  f"<p><b>Step 3: the root.</b> √{_et(sum(kv))} = <b>{vis3(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The answer must be higher than the {_et(SM)} of the index. It must be lower than the sum of all four ratios without "
                  f"signs, {_et(SM + sum(abs(x) for x in ir))}.</p>"
                  "<p><b>Remember:</b> with short sales, only the size of the information ratio counts. The sign tells you which way to trade.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.006), vis3), kort, full, tall=tallsvar(**SHARPE))

    if form == "krav":
        SM = r.choice([0.3, 0.32, 0.35, 0.36, 0.38, 0.4, 0.42, 0.45])
        SP = rund(SM + r.choice([0.05, 0.06, 0.08, 0.1, 0.12]), 2)
        svar = sqrt(SP ** 2 - SM ** 2)
        q = (f"<p>The market index has a Sharpe ratio of {_et(SM)}. A manager wants to combine the index with an active portfolio and reach a Sharpe ratio of "
             f"{_et(SP)}.</p><p>What information ratio, α<sub>A</sub>/σ(e<sub>A</sub>), must the active portfolio have?</p>")
        kand = _bland(r, [(SP - SM, "This is the plain difference. The squares add up, so the difference must be taken between squares.")], [
            (SP ** 2 - SM ** 2, "The square root is missing. This is the information ratio squared."),
            (sqrt(SP ** 2 + SM ** 2), "The squares are added. The target is the sum, so the market's square must be subtracted from it."),
            (SP / SM - 1, "This is the improvement in percent of the market's ratio. It is no information ratio."),
        ])
        kort = f"<p><b>{vis3(svar)}.</b> The square is {_et(SP)}² − {_et(SM)}² = {_et(SP ** 2 - SM ** 2)}. Take the root.</p>"
        full = (HVA_IR
                + f"<p><b>Step 1: the target squared.</b> {_et(SP)}² = {_et(SP ** 2)}.</p>"
                  f"<p><b>Step 2: take out the index.</b> {_et(SM)}² = {_et(SM ** 2)}. What is left is {_et(SP ** 2)} − {_et(SM ** 2)} = "
                  f"{_et(SP ** 2 - SM ** 2)}.</p>"
                  f"<p><b>Step 3: the root.</b> √{_et(SP ** 2 - SM ** 2)} = <b>{vis3(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Put it back: √({_et(SM)}² + {vis3(svar)}²) = {tall(sqrt(SM ** 2 + rund(svar, 3) ** 2), 2)}, the target. A small lift in the "
                  "Sharpe ratio takes a large information ratio.</p>"
                  "<p><b>Remember:</b> S<sub>P</sub>² = S<sub>M</sub>² + information ratio squared. Solve it like Pythagoras.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.006), vis3), kort, full, tall=tallsvar(**SHARPE))

    if form == "ekstra":
        ir = r.choice([0.15, 0.18, 0.2, 0.22, 0.25, 0.28, 0.3])
        SP = sqrt(SM ** 2 + ir ** 2)
        svar = (SP - SM) * sM
        T = dict(skala=100, enhet="%", rel=0.002, abs=0.031)
        _stem((rund(SP, 4) - rund(SM, 4)) * sM * 100, svar * 100, 2)
        _grov((_r3(SP) - _r3(SM)) * sM, svar, T)
        q = (f"<p>The market index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}. Your active portfolio has an information "
             f"ratio of {_et(ir)}. You combine the two optimally. Then you mix the result with the risk-free asset until your total risk is the same as "
             "that of the index.</p><p>How much more do you expect to earn per year than with the index?</p>")
        kand = _bland(r, [(SP * sM, "This is the whole expected excess return at the risk of the market. Subtract what the index gives.")], [
            (ir * sM, "The information ratio is multiplied by the risk. It must first be squared and combined with the market's Sharpe ratio."),
            (SP - SM, "This is the lift in the Sharpe ratio. Multiply by the standard deviation to get a return."),
            ((SP ** 2 - SM ** 2) * sM, "This uses the difference between the squares. Take the roots first."),
        ])
        kort = (f"<p><b>{_pct(svar, 2)}.</b> The Sharpe ratio rises from {tall(SM, 4)} to √({tall(SM, 4)}² + {_et(ir)}²) = {tall(SP, 4)}. Multiply the "
                f"difference by {_ep(sM)}.</p>")
        full = (HVA_IR
                + f"<p><b>Step 1: the index.</b> S<sub>M</sub> = {_ep(EM)}/{_ep(sM)} = {tall(SM, 4)}.</p>"
                  f"<p><b>Step 2: the optimal portfolio.</b> S<sub>P</sub> = √({tall(SM, 4)}² + {_et(ir)}²) = {tall(SP, 4)}.</p>"
                  f"<p><b>Step 3: turn it into return.</b> A Sharpe ratio is return per unit of risk. With a risk of {_ep(sM)} the gain is "
                  f"({tall(SP, 4)} − {tall(SM, 4)}) × {_ep(sM)} = <b>{_pct(svar, 2)}</b> per year.</p>"
                  f"<p><b>Check.</b> At this risk the optimal portfolio gives {tall(SP, 4)} × {_ep(sM)} = {_pct(SP * sM, 2)}. The index gives {_ep(EM)}. The "
                  "difference is your answer.</p>"
                  "<p><b>Remember:</b> compare two portfolios at the same risk. The extra return is the difference in Sharpe ratios times that risk.</p>")
        _stem((rund(SP * sM, 4) - EM) * 100, svar * 100, 2)
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.0012), lambda x: _pct(x, 2)), kort, full, tall=tallsvar(**T))

    # gebyr: det høyeste årlige honoraret (høst 2017, oppgave 2)
    sP = r.randrange(13, 24) / 100
    EP = r.randrange(45, 121) / 1000
    svar = EP - SM * sP
    if not 0.004 <= svar <= 0.02 or abs(sP - sM) < 0.015:
        raise Avvis("vil ha et vanlig honorar")
    _stem((EP - rund(rund(SM, 4) * sP, 5)) * 100, svar * 100, 2)
    T = dict(skala=100, enhet="%", rel=0.002, abs=0.021)
    _grov(EP - _r3(SM) * sP, svar, T)
    q = (f"<p>A manager offers you an optimal risky portfolio. Before fees it has an expected excess return of {_ep(EP)} and a standard deviation of "
         f"{_ep(sP)}. On your own you can only buy the market index. It has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}. "
         "You can lend and borrow at the risk-free rate.</p>"
         "<p>What is the highest yearly fee, in percent of the money you invest, that leaves you as well off as with the index?</p>")
    kand = _bland(r, [(EP - EM, "This compares the two expected returns as if the risk were the same. The two portfolios do not have the same "
                                "standard deviation.")], [
        ((EP / sP - SM) * sM, "The difference in Sharpe ratios is multiplied by the risk of the index. The fee is paid on the manager's portfolio, so use its "
                              "risk."),
        (EP / sP - SM, "This is the difference in Sharpe ratios. Multiply by the risk of the manager's portfolio to get a fee in percent."),
        (EP - EM * (sP / sM) ** 2 if EP > EM * (sP / sM) ** 2 else None, "The index is scaled up by the ratio of variances. Return grows in line with the standard deviation when you borrow."),
    ])
    kort = (f"<p><b>{_pct(svar, 2)}.</b> With the same risk of {_ep(sP)}, the index and borrowing or lending give {tall(SM, 4)} × {_ep(sP)} = "
            f"{_pct(SM * sP, 2)}. The rest of the {_ep(EP)} can go to the fee.</p>")
    full = ("<p><b>The idea.</b> A fee lowers the expected return and leaves the risk as it is. You are willing to pay until the Sharpe ratio after the fee has "
            "fallen to that of the index. Below that you are better off on your own.</p>"
            f"<p><b>Step 1: the index.</b> S<sub>M</sub> = {_ep(EM)}/{_ep(sM)} = {tall(SM, 4)}.</p>"
            f"<p><b>Step 2: the same risk with the index.</b> Mix the index with the risk-free asset until the risk is {_ep(sP)}. The expected excess return is "
            f"{tall(SM, 4)} × {_ep(sP)} = {_pct(SM * sP, 2)}.</p>"
            f"<p><b>Step 3: the difference is the fee.</b> {_ep(EP)} − {_pct(SM * sP, 2)} = <b>{_pct(svar, 2)}</b>.</p>"
            f"<p><b>Check.</b> After the fee the portfolio has a Sharpe ratio of ({_ep(EP)} − {_pct(svar, 2)})/{_ep(sP)} = "
            f"{tall((EP - rund(svar, 4)) / sP, 3)}. The index has {tall(SM, 3)}.</p>"
            "<p><b>Remember:</b> highest fee = E(R<sub>P</sub>) − S<sub>M</sub>σ<sub>P</sub>. It is not on the formula sheet.</p>")
    _stem((EP - rund(SM * sP, 4)) * 100, svar * 100, 2)
    _stem((EP - rund(svar, 4)) / sP, SM, 3)
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.0012), lambda x: _pct(x, 2)), kort, full, tall=tallsvar(**T))


# ---------------------------------------------------------------------------
# sim-investor · Fra risikoporteføljen til investoren
# ---------------------------------------------------------------------------
HVA_INV = ("<p><b>Two separate decisions.</b> Everybody with the same estimates holds the same risky portfolio, the one with the highest Sharpe ratio. What differs is how much "
           "each investor puts into it. A careful investor keeps more in the risk-free asset. The split <i>inside</i> the risky portfolio stays the "
           "same.</p>")


@familie("sim-investor", tema="sim", antall=10, tittel="From the risky portfolio to an investor: y* and the final weights",
         hjelp=hjelp3(
             "The risky portfolio is finished. Now one investor decides how much of the wealth goes into it and how much into the risk-free asset.",
             "On the formula sheet: y* = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) for U = E(r) − ½Aσ². In the index model E(R<sub>P</sub>) already is "
             "the excess return, so it is the whole top. With another utility function, write U as a function of y, differentiate and set the "
             "result equal to zero.",
             "<p><b>Step 1: is the return an excess return?</b> If so, use it as it stands. The risk-free rate is not subtracted again.</p>"
             "<p><b>Step 2: find y*.</b> Divide by risk aversion times the <i>variance</i>.</p>"
             "<p><b>Step 3: the whole wealth.</b> The risk-free asset gets 1 − y*. Each asset in the risky portfolio gets y* times its weight there. Multiply "
             "by the wealth if you need an amount.</p>"
             "<p><b>Watch out:</b> y* can be above one. Then the investor borrows. The risk-free share is negative.</p>"))
@_former(["y", "marked", "utility", "kroner", "rf-laan", "marked", "y", "rf", "kroner", "utility"])
def _(r, form):
    EP = r.randrange(40, 96) / 1000
    sP = r.randrange(22, 41) / 200                               # 11 % til 20 % i halve prosent
    A = r.choice([2, 2.5, 3, 3.5, 4, 5, 6])
    rf = r.choice([1.5, 2, 2.5, 3, 3.5, 4]) / 100
    y = EP / (A * sP ** 2)
    if form == "utility":
        a, b = r.choice([(0.5, 1.5), (0.4, 1.5), (0.6, 2), (0.8, 2), (0.5, 2), (0.3, 1.5), (0.8, 2.5), (0.6, 1.5), (0.4, 2)])
        y = a * EP / (2 * b * sP ** 2)
    if form == "rf-laan" and not 1.1 <= y <= 1.7:
        raise Avvis("vil ha lån")
    if form != "rf-laan" and not (0.35 <= y <= 0.93 or (form in ("y", "utility") and 1.08 <= y <= 1.6)):
        raise Avvis("vil ha en vanlig andel")
    yv = rund(y, 4)
    _grov(EP / (A * _r3(sP ** 2)) if form != "utility" else a * EP / (2 * b * _r3(sP ** 2)), y, PST2)
    data = (f"<p>You have found the optimal risky portfolio with the single-index model. It has an expected excess return of {_ep(EP)} and a standard deviation of "
            f"{_ep(sP)}. The risk-free rate is {_ep(rf)}.")
    nytte = f" An investor has the utility function U = E(r) − ½Aσ² with A = {_et(A)}."
    steg1 = (f"<p><b>Step 1: how much in the risky portfolio.</b> y* = E(R<sub>P</sub>)/(Aσ<sub>P</sub>²) = {_et(EP)}/({_et(A)} × {_et(sP)}²) = "
             f"{tall(yv, 4)}. The {_ep(EP)} is an excess return already, so r<sub>f</sub> is not subtracted.</p>")
    SP = EP / sP
    sjekk = (f"<p><b>Check.</b> Go by the risk instead. The investor wants a total standard deviation of S<sub>P</sub>/A = {tall(SP, 4)}/{_et(A)} = "
             f"{_pct(SP / A, 2)}. That is {_pct(SP / A, 2)}/{_ep(sP)} = {_pct(y)} of the risk in the risky portfolio.</p>")
    if form != "utility":
        _stem(rund(SP / A, 4) / sP * 100, y * 100)
    yrf, yhalv, ysd = (EP - rf) / (A * sP ** 2), 2 * y, EP / (A * sP)
    T_RF = "The risk-free rate is subtracted once more. The expected excess return already has it taken out."
    T_HALV = "The ½ is left in the formula. It disappears when you differentiate the utility function."
    T_SD = "The standard deviation is not squared. The bottom is risk aversion times the variance."

    if form == "y":
        svar = y
        q = data + nytte + "</p><p>What share of the wealth should go into the risky portfolio?</p>"
        kand = _bland(r, [(yrf, T_RF)], [(yhalv, T_HALV), (ysd, T_SD),
                                        (1 - y if y < 1 else None, "This is the share in the risk-free asset. The question asks for the risky portfolio.")])
        kort = (f"<p><b>{_pct(svar)}.</b> y* = {_et(EP)}/({_et(A)} × {_et(sP)}²) = {tall(yv, 4)}. Use the excess return as it stands.</p>")
        full = (HVA_INV + steg1.replace(f"= {tall(yv, 4)}.", f"= <b>{_pct(svar)}</b>.") + (
            "<p><b>Step 2: what the number means.</b> The rest of the wealth is in the risk-free asset.</p>" if y < 1 else
            "<p><b>Step 2: what the number means.</b> It is above 100%, so the investor borrows at the risk-free rate and puts that money into the risky "
            "portfolio too.</p>") + sjekk
            + "<p><b>Remember:</b> excess return over A times the variance.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.012), _pct), kort, full, tall=tallsvar(**PST2))

    if form in ("rf", "rf-laan"):
        svar = 1 - y
        spm = ("<p>What share of the wealth is in the risk-free asset? A negative number means that the investor borrows.</p>")
        q = data + nytte + "</p>" + spm
        kand = _bland(r, [(1 - yrf, T_RF)], [
            (y, "This is the share in the risky portfolio. The risk-free asset gets the rest."),
            (1 - ysd, T_SD),
            (y - 1 if y > 1 else None, "The size is right, but the sign is wrong. When the risky share is above 100%, the investor borrows the difference."),
            (1 - yhalv, T_HALV),
        ])
        kort = f"<p><b>{_pct(svar)}.</b> y* = {_et(EP)}/({_et(A)} × {_et(sP)}²) = {tall(yv, 4)}. The risk-free asset gets 1 − y*.</p>"
        full = (HVA_INV + steg1 + f"<p><b>Step 2: the rest.</b> 1 − {tall(yv, 4)} = <b>{_pct(svar)}</b>. "
                + ("The investor holds more than the whole wealth in the risky portfolio and borrows the difference.</p>" if y > 1 else
                   "This is lent out at the risk-free rate.</p>")
                + sjekk + "<p><b>Remember:</b> risky share plus risk-free share is always 100%.</p>")
        _stem((1 - yv) * 100, svar * 100)
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.012), _pct), kort, full, tall=tallsvar(**PST2))

    if form == "utility":
        svar = y
        q = (data + f" An investor has the utility function U = {_et(a)}E(r) − {_et(b)}σ².</p>"
             "<p>What share of the wealth should go into the risky portfolio?</p>")
        kand = _bland(r, [(a * EP / (b * sP ** 2), "The 2 is missing. When you differentiate σ² = y²σ<sub>P</sub>², you get 2yσ<sub>P</sub>².")], [
            (EP / (b * sP ** 2), f"The {_et(b)} is used as if it were A in the standard formula. This utility function has another shape."),
            (EP / (2 * b * sP ** 2), f"The {_et(a)} in front of the expected return is left out. It scales the reward, so it belongs in the top."),
            (a * (EP - rf) / (2 * b * sP ** 2), T_RF),
            (EP / (2 * b * sP ** 2) / a if a < 1 else None, f"The {_et(a)} has ended up in the bottom. It multiplies the expected return, so it belongs in the top."),
        ])
        # riktig svar må ikke være så stort at fellene blir urimelige
        kand = [(v, t) for v, t in kand if v is not None and v < 6]
        kort = (f"<p><b>{_pct(svar)}.</b> U = {_et(a)}(r<sub>f</sub> + y × {_et(EP)}) − {_et(b)}y² × {_et(sP)}². Differentiate: y* = {_et(a)} × {_et(EP)}/(2 × "
                f"{_et(b)} × {_et(sP)}²).</p>")
        full = (HVA_INV
                + "<p><b>Step 1: write U as a function of y.</b> With the share y in the risky portfolio, E(r) = r<sub>f</sub> + yE(R<sub>P</sub>) and "
                  f"σ² = y²σ<sub>P</sub>². So U = {_et(a)}[r<sub>f</sub> + yE(R<sub>P</sub>)] − {_et(b)}y²σ<sub>P</sub>².</p>"
                  f"<p><b>Step 2: differentiate and set equal to zero.</b> {_et(a)}E(R<sub>P</sub>) − 2 × {_et(b)}yσ<sub>P</sub>² = 0. The risk-free rate drops "
                  "out.</p>"
                  f"<p><b>Step 3: solve for y.</b> y* = {_et(a)} × {_et(EP)}/(2 × {_et(b)} × {_et(sP)}²) = {tall(a * EP, 5)}/{tall(2 * b * sP ** 2, 5)} = "
                  f"<b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Divide U by {_et(a)} and the ranking stays the same: E(r) − {_et(rund(b / a, 4), 0, 3)}σ². That is the standard form with "
                  f"½A = {_et(rund(b / a, 4), 0, 3)}, so A = {_et(rund(2 * b / a, 4), 0, 3)}. The sheet's formula then gives "
                  f"{_et(EP)}/({_et(rund(2 * b / a, 4), 0, 3)} × {_et(sP)}²) = {_pct(EP / (rund(2 * b / a, 3) * sP ** 2))}.</p>"
                  "<p><b>Remember:</b> the formula on the sheet only fits U = E(r) − ½Aσ². With another function, find A first or differentiate.</p>")
        _stem(rund(a * EP, 5) / rund(2 * b * sP ** 2, 5) * 100, svar * 100)
        _stem(EP / (rund(2 * b / a, 3) * sP ** 2) * 100, svar * 100)
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.012), _pct), kort, full, tall=tallsvar(**PST2))

    f = r.choice(FIRMA)
    w = r.choice([0.18, 0.22, 0.24, 0.28, 0.32, 0.36, 0.42, 0.45, 0.48, 0.52, 0.55])
    if form == "marked":
        svar = y * w
        _stem(yv * w * 100, svar * 100)
        hva = "The market index"
        q = (data + f" {hva} is {_ep(w)} of the risky portfolio and stocks are the rest.{nytte}</p>"
             "<p>What share of the investor's <i>whole wealth</i> is in the market index?</p>")
        kand = _bland(r, [(w, "This is the weight inside the risky portfolio. The investor puts only a part of the wealth into that portfolio.")], [
            (yrf * w, T_RF), (y, "This is the whole risky portfolio. The index is only a part of it."),
            (y * (1 - w), "This is the share in the stocks. The question asks for the index."), (ysd * w, T_SD),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> y* = {_et(EP)}/({_et(A)} × {_et(sP)}²) = {tall(yv, 4)}. The index gets {_ep(w)} of that.</p>")
        full = (HVA_INV + steg1
                + f"<p><b>Step 2: the index's part.</b> {tall(yv, 4)} × {_ep(w)} = <b>{_pct(svar)}</b> of the wealth.</p>"
                  f"<p><b>Check.</b> The stocks get {_pct(y * (1 - w))} and the risk-free asset {_pct(1 - y)}. With your answer the three shares add up to "
                  "100%.</p>"
                  "<p><b>Remember:</b> y* times the weight in the risky portfolio. The weights in the risky portfolio add up to 1, the final ones add up to "
                  "y*.</p>")
        if abs(rund(y * (1 - w) * 100, 1) + rund((1 - y) * 100, 1) + rund(svar * 100, 1) - 100) > 1e-6:
            raise Avvis("de viste andelene må summere til 100 %")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.008), _pct), kort, full, tall=tallsvar(**PST2))

    # kroner
    W = r.choice([200, 250, 300, 400, 500, 600, 800, 1200]) * 1000
    svar = y * w * W
    if abs(rund(yv * w * W, -2) - rund(svar, -2)) > 1e-6:
        raise Avvis("avrundingen skal ikke flytte svaret")
    T = dict(enhet="NOK", rel=0.004)
    _grov(EP / (A * _r3(sP ** 2)) * w * W, svar, T)
    q = (data + f" {f} is {_ep(w)} of the risky portfolio.{nytte} The wealth is {_nok(W)}.</p>"
         f"<p>How much money should the investor put into {f}?</p>")
    kand = _bland(r, [(w * W, "The whole wealth is put into the risky portfolio. Only the share y* goes there.")], [
        (yrf * w * W, T_RF), (y * W, f"This is the amount in the whole risky portfolio. {f} is only a part of it."),
        (y * (1 - w) * W, "This is the amount in the other assets of the risky portfolio."), (ysd * w * W, T_SD),
    ])
    vis = lambda x: _nok(rund(x, -2))                           # noqa: E731
    kort = (f"<p><b>About {vis(svar)}.</b> y* = {_et(EP)}/({_et(A)} × {_et(sP)}²) = {tall(yv, 4)}. Then {tall(yv, 4)} × {_ep(w)} × {_nok(W)}.</p>")
    full = (HVA_INV + steg1
            + f"<p><b>Step 2: the share in {f}.</b> {tall(yv, 4)} × {_ep(w)} = {_pct(y * w, 2)} of the wealth.</p>"
              f"<p><b>Step 3: in money.</b> {tall(yv, 4)} × {_ep(w)} × {_nok(W)} = <b>{vis(svar)}</b>, rounded to the nearest hundred.</p>"
              f"<p><b>Check.</b> The risky portfolio gets {vis(y * W)} in all and the risk-free asset gets the other {vis((1 - y) * W)}. {_ep(w)} of the risky part "
              "is your answer.</p>"
              "<p><b>Remember:</b> wealth × y* × weight in the risky portfolio.</p>")
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0), vis), kort, full, tall=tallsvar(**T))


# ---------------------------------------------------------------------------
# sim-short · Negativ alfa og shortposisjon
# ---------------------------------------------------------------------------
HVA_SHORT = ("<p><b>A negative alpha is useful too.</b> It says that the stock gives less than its market risk deserves. You earn that shortfall by selling "
             "the stock short. The ten steps do this on their own. Keep the minus sign all the way and the weight comes out negative.</p>")


@familie("sim-short", tema="sim", antall=9, tittel="A negative alpha: the short position",
         hjelp=hjelp3(
             "One of the stocks has a negative alpha. You follow the minus sign through the ten steps and find how much to sell short.",
             "The formulas on the sheet do not change: w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>), then divide by the sum of them. The sum "
             "is taken with signs. In the end w<sub>i</sub>* = w<sub>A</sub>* times the scaled weight. A stock with a negative alpha gets a "
             "negative final weight.",
             "<p><b>Step 1: the initial positions.</b> Alpha over firm-specific variance. A negative alpha gives a negative position.</p>"
             "<p><b>Step 2: scale.</b> Add the positions with their signs and divide each one by that sum. The other weight can then be above 1.</p>"
             "<p><b>Step 3: go on as usual.</b> Steps 3 to 8 work with the signs. If the sum in step 2 was negative, the active portfolio itself gets a "
             "negative weight. Then the market weight ends above 1.</p>"
             "<p><b>Watch out:</b> never drop the stock and never use its absolute value.</p>"))
@_former(["skalert", "endelig", "kroner", "neg-marked", "skalert-pos", "endelig", "neg-aksje", "kroner", "skalert"])
def _(r, form):
    EM, sM = _marked(r)
    negativ_sum = form.startswith("neg")
    navn, ak = _aksjer(r, 2, neg=1)
    i = 0 if ak[0][0] < 0 else 1                                # aksjen med negativ alfa
    j = 1 - i
    d = _ti(ak, EM, sM)
    a, b, e = zip(*ak)
    w0v = [rund(x / y ** 2, 4) for x, y in zip(a, e)]
    su = sum(w0v)
    if abs(su) < 0.12 or (d["su"] < 0) != negativ_sum:
        raise Avvis("vil ha en klar sum")
    if max(abs(x) for x in d["w"]) > 1.9 or min(abs(x) for x in d["w"]) < 0.12:
        raise Avvis("vil ha skalerte vekter i et vanlig område")
    if not (0.12 <= d["wA"] <= 1.1 if not negativ_sum else -0.6 <= d["wA"] <= -0.08):
        raise Avvis("vil ha en vanlig aktiv andel")
    if min(abs(x) for x in d["wi"]) < 0.03 or d["S"] < d["SM"]:
        raise Avvis("vil ha en shortposisjon som synes")
    merke = r.choice(MERKE_E)
    tabell = _tab(["Stock", "Alpha", "Beta", merke], [[navn[k], _ep(a[k]), _et(b[k]), _ep(e[k])] for k in range(2)])
    wv = [rund(x / su, 4) for x in w0v]
    steg1 = ("<p><b>Step 1: the initial positions.</b> " + " ".join(f"{navn[k]}: {_et(a[k])}/{_et(e[k])}² = {tall(w0v[k], 4)}." for k in range(2)) + "</p>")
    steg2 = (f"<p><b>Step 2: scale with signs.</b> The sum is {tall(w0v[0], 4)} + ({tall(w0v[1], 4)}) = {tall(su, 4)}. " if w0v[1] < 0 else
             f"<p><b>Step 2: scale with signs.</b> The sum is {tall(w0v[0], 4)} + {tall(w0v[1], 4)} = {tall(su, 4)}. ")
    for k in range(2):
        _stem(wv[k], d["w"][k], 3)
    if abs(sum(wv) - 1) > 1e-9:
        raise Avvis("de viste vektene må summere til 1")
    absw = [abs(x) / sum(abs(z) for z in w0v) for x in w0v]

    if form.startswith("skalert"):
        k = j if form == "skalert-pos" else i
        svar = d["w"][k]
        _stem(w0v[k] / su * 100, svar * 100)
        _grov(_r3(d["w0"][k]) / sum(_r3(x) for x in d["w0"]), svar, PST2)
        q = (f"<p>You estimate the single-index model for two stocks. You can sell short.</p>" + tabell
             + f"<p>What is the weight of {navn[k]} inside the active portfolio, when the weights add up to 1?</p>")
        kand = _bland(r, [(absw[k] if k == j else -absw[k], "The sum is taken without signs. Add the initial positions as they are, the negative one with its "
                                                         "minus.")], [
            (w0v[k], "This is the initial position from step 1, before it is scaled."),
            (1.0 if k == j else 0.0, "The stock with the negative alpha is left out. It belongs in the portfolio as a short position."),
            (-svar if k == i else None, "The size is right, but the sign is lost. A negative alpha gives a short position."),
            ((a[k] / e[k]) / sum(x / y for x, y in zip(a, e)) if abs(sum(x / y for x, y in zip(a, e))) > 0.02 else None,
             "Alpha is divided by the standard deviation. Step 1 divides by the variance."),
        ])
        kand = [(v, t) for v, t in kand if v is not None and abs(v) < 3]
        kort = (f"<p><b>{_pct(svar)}.</b> Initial positions {tall(w0v[0], 4)} and {tall(w0v[1], 4)}. Divide {tall(w0v[k], 4)} by their sum, {tall(su, 4)}.</p>")
        full = (HVA_SHORT + steg1 + steg2 + f"The weight of {navn[k]} is {tall(w0v[k], 4)}/{tall(su, 4)} = <b>{_pct(svar)}</b>.</p>"
                + f"<p><b>Check.</b> The other weight is {_pct(d['w'][1 - k])}. The two add up to 100%. The money from the short sale of {navn[i]} is put into "
                  f"{navn[j]}, so that weight is above 100%.</p>"
                  "<p><b>Remember:</b> add with signs, then divide. One weight below zero means another one above 100%.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.012), _pct), kort, full, tall=tallsvar(**PST2))

    marked = f" The market index has an expected excess return of {_ep(EM)} and a standard deviation of {_ep(sM)}."
    aA4, vA6, bA4 = rund(sum(x * y for x, y in zip(wv, a)), 6), rund(sum((x * y) ** 2 for x, y in zip(wv, e)), 6), rund(sum(x * y for x, y in zip(wv, b)), 4)
    m4 = rund(EM / sM ** 2, 4)
    w04 = rund(su / m4, 4)
    w4 = rund(w04 / (1 + (1 - bA4) * w04), 4)
    steg3 = (f"<p><b>Steps 3 to 6: the active portfolio.</b> {ALF_A} = {_pct(aA4, 2)}, {VAR_A} = {tall(vA6, 5)} and {BET_A} = {tall(bA4, 4)}. "
             f"{ALF_A}/{VAR_A} is the sum from step 2, {tall(su, 4)}. The market gives {_et(EM)}/{_et(sM)}² = {tall(m4, 4)}, so {W0_A} = {tall(w04, 4)}.</p>"
             f"<p><b>Step 7: adjust for beta.</b> {WS_A} = {tall(w04, 4)}/[1 + (1 − {tall(bA4, 4)}) × {('(' + tall(w04, 4) + ')') if w04 < 0 else tall(w04, 4)}] = "
             f"{tall(w4, 4)}.</p>")
    g = _ti(ak, EM, sM, _r3)

    # En rask kontroll: posisjonene i stedet for de ti stegene. Indeksen får det som er igjen når
    # aksjene har tatt med seg sin del av markedseksponeringen.
    def par(x):
        return f"({tall(x, 4)})" if x < 0 else tall(x, 4)
    xM = rund(m4 - sum(rund(b[k] * w0v[k], 6) for k in range(2)), 4)
    alt_ = rund(su + xM, 4)
    raskt = (f"<p><b>Check.</b> Use positions instead. The index needs {tall(m4, 4)} − {_et(b[0])} × {par(w0v[0])} − {_et(b[1])} × {par(w0v[1])} = {tall(xM, 4)}. "
             f"With the stocks the sum is {tall(alt_, 4)}. ")

    if form == "neg-marked":
        svar = d["wM"]
        _stem((1 - w4) * 100, svar * 100)
        _grov(g["wM"], svar, PST2)
        q = ("<p>You estimate the single-index model for two stocks and want the optimal risky portfolio of the stocks and the index. You can sell short."
             + marked + "</p>" + tabell + "<p>What is the weight of the market index?</p>")
        kand = _bland(r, [(1 + d["wA"], "The minus sign in front of the active weight is lost. The active portfolio has a negative weight here, so the index "
                                        "gets more than 100%.")], [
            (1 - d["wA0"], "Step 7 is missing. This uses the first weight, before the correction for beta."),
            (1.0, "The active stocks are dropped because their sum is negative. They still lift the Sharpe ratio."),
            (-d["wA"], "This is the size of the active portfolio's weight. The question asks for the index."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> The initial positions add up to {tall(su, 4)}. Then {W0_A} = {tall(w04, 4)} and {WS_A} = {tall(w4, 4)}. The index gets "
                "1 minus that.</p>")
        full = (HVA_SHORT + steg1 + steg2 + f"The scaled weights are {tall(wv[0], 4)} and {tall(wv[1], 4)}.</p>" + steg3
                + f"<p><b>Step 8: the index.</b> 1 − ({tall(w4, 4)}) = <b>{_pct(svar)}</b>.</p>"
                + raskt + f"The index gets {tall(xM, 4)}/{tall(alt_, 4)} = {_pct(xM / alt_)}. The final weights of the stocks are {_pct(d['wi'][i])} in {navn[i]} and "
                  f"{_pct(d['wi'][j])} in {navn[j]}. Their signs follow the alphas.</p>"
                  "<p><b>Remember:</b> a negative sum in step 2 is no error. The market weight just ends above 100%.</p>")
        _stem(xM / alt_ * 100, svar * 100)
        if abs(sum(rund(x * 100, 1) for x in d["wi"]) + rund(svar * 100, 1) - 100) > 1e-6:
            raise Avvis("de viste vektene må summere til 100 %")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.012), _pct), kort, full, tall=tallsvar(**PST2))

    if form in ("endelig", "neg-aksje"):
        svar = d["wi"][i]
        _stem(w4 * wv[i] * 100, svar * 100)
        _grov(g["wi"][i], svar, PST2)
        q = ("<p>You estimate the single-index model for two stocks and want the optimal risky portfolio of the stocks and the index. You can sell short."
             + marked + "</p>" + tabell + f"<p>What is the final weight of {navn[i]} in that portfolio?</p>")
        kand = _bland(r, [(d["w"][i], "This is the weight inside the active portfolio. Multiply it by the active portfolio's share of the risky portfolio.")], [
            (d["wA0"] * d["w"][i], "Step 7 is missing. The active share is not corrected for beta."),
            (-svar, "The size is right, but the sign is lost. A stock with a negative alpha ends as a short position."),
            (d["wi"][j], f"This is the final weight of {navn[j]}."),
            (0.0, "The stock is left out because its alpha is negative. Selling it short lifts the Sharpe ratio."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> Scaled weight {tall(wv[i], 4)} inside the active portfolio. The active portfolio gets {WS_A} = {tall(w4, 4)}. Multiply the "
                "two.</p>")
        full = (HVA_SHORT + steg1 + steg2 + f"The scaled weights are {tall(wv[0], 4)} and {tall(wv[1], 4)}.</p>" + steg3
                + f"<p><b>Step 8: the single stock.</b> {tall(w4, 4)} × {('(' + tall(wv[i], 4) + ')') if wv[i] < 0 else tall(wv[i], 4)} = <b>{_pct(svar)}</b>.</p>"
                + raskt + f"The weight of {navn[i]} is {tall(w0v[i], 4)}/{tall(alt_, 4)} = {_pct(w0v[i] / alt_)}. {navn[j]} ends at {_pct(d['wi'][j])}, with a plus like "
                  "its alpha.</p>"
                  "<p><b>Remember:</b> a negative alpha ends as a short position"
                + (", also when the sum in step 2 is negative. Then the scaled weight and the active share both change sign.</p>" if negativ_sum else
                   ". The sign follows you through all the steps.</p>"))
        _stem(w0v[i] / alt_ * 100, svar * 100)
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.006), _pct), kort, full, tall=tallsvar(**PST2))

    # kroner: de skalerte vektene og den aktive andelen er kjent, spørsmålet er beløpet
    wA = r.choice([0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6])
    W = r.choice([100, 200, 250, 400, 500, 800, 1000]) * 1000
    svar = -wA * d["w"][i] * W
    if abs(rund(-wA * rund(d["w"][i], 4) * W, -2) - rund(svar, -2)) > 1e-6:
        raise Avvis("avrundingen skal ikke flytte svaret")
    T = dict(enhet="NOK", rel=0.004)
    _grov(-wA * _r3(d["w0"][i]) / sum(_r3(x) for x in d["w0"]) * W, svar, T)
    q = (f"<p>You put {_nok(W)} into the optimal risky portfolio. {_ep(wA)} of it is an active portfolio of two stocks and the rest is the market index. You can sell "
         "short.</p>" + tabell + f"<p>For how much money do you sell {navn[i]} short?</p>")
    kand = _bland(r, [(wA * absw[i] * W, "The sum in step 2 is taken without signs. Add the initial positions with the minus sign. Then the scaled weights get "
                                         "larger.")], [
        (-d["w"][i] * W, "The scaled weight is used on all the money. The active portfolio is only a part of it."),
        (wA * -w0v[i] * W, "The initial position is not scaled. Divide it by the sum of the positions first."),
        (wA * d["w"][j] * W, f"This is what you put into {navn[j]}."),
        (wA * -a[i] / sum(abs(x) for x in a) * W, "The split goes by alpha alone. The firm-specific variance belongs in the bottom."),
    ])
    vis = lambda x: _nok(rund(x, -2))                           # noqa: E731
    kort = (f"<p><b>About {vis(svar)}.</b> The scaled weight is {tall(w0v[i], 4)}/{tall(su, 4)} = {tall(wv[i], 4)}. Times {_ep(wA)} of {_nok(W)}, that is a short position "
            "of this size.</p>")
    full = (HVA_SHORT + steg1 + steg2 + f"The scaled weight of {navn[i]} is {tall(w0v[i], 4)}/{tall(su, 4)} = {tall(wv[i], 4)}.</p>"
            + f"<p><b>Step 8: in money.</b> {_ep(wA)} × ({tall(wv[i], 4)}) × {_nok(W)} = −{vis(svar)}. You sell {navn[i]} short for <b>{vis(svar)}</b>, rounded to the nearest "
              "hundred.</p>"
              f"<p><b>Check.</b> You buy {navn[j]} for {vis(wA * d['w'][j] * W)}. The difference between the two amounts is {_ep(wA)} of {_nok(W)}, the size of the active "
              "portfolio.</p>"
              "<p><b>Remember:</b> the money from the short sale is used to buy more of the other stock.</p>")
    if abs(rund(wA * d["w"][j] * W, -2) - rund(svar, -2) - wA * W) > 101:
        raise Avvis("beløpene må gå opp")
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0), vis), kort, full, tall=tallsvar(**T))


# ---------------------------------------------------------------------------
# sim-estimat · Hvor mange estimater trenger du?
# ---------------------------------------------------------------------------
HVA_EST = ("<p><b>Why the index model exists.</b> The full method needs a covariance for every pair of stocks. The number of pairs grows with the square of the number of "
           "stocks, so it soon gets out of hand. In the index model stocks move together only through the market. Then one beta per stock gives you "
           "all the covariances.</p>")


@familie("sim-estimat", tema="sim", antall=8, tittel="How many estimates: the index model against a full covariance matrix",
         hjelp=hjelp3(
             "You count the numbers that must be estimated before you can find the optimal portfolio. The two methods need very different amounts.",
             "Not on the formula sheet. Index model: alpha, beta and firm-specific variance for every stock, plus the market's expected excess return and "
             "variance. That is 3n + 2. Full covariance matrix: n expected returns, n variances and n(n − 1)/2 covariances.",
             "<p><b>Step 1: which method?</b> Read whether the question is about the index model or the full covariance matrix.</p>"
             "<p><b>Step 2: count per stock.</b> Three numbers in the index model. Two in the full method.</p>"
             "<p><b>Step 3: add the rest.</b> Two numbers for the market in the index model. One covariance for each pair in the full method.</p>"
             "<p><b>Watch out:</b> the covariance between two stocks is counted once. Divide the number of ordered pairs by two.</p>"))
@_former(["full", "index", "diff", "kov", "bakover", "full", "index", "diff"])
def _(r, form):
    n = r.choice([8, 12, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 120, 150, 200])
    ix, kv = 3 * n + 2, n * (n - 1) // 2
    fu = 2 * n + kv
    vis = lambda x: tall(x)                                     # noqa: E731
    T = dict(enhet="estimates", rel=1e-6, abs=0.5)
    analytiker = r.random() < 0.5
    if form == "index":
        svar = ix
        q = ((f"<p>An analyst follows {n} stocks. She wants to combine them with a market index and uses the single-index model.</p>" if analytiker else
              f"<p>You want the optimal risky portfolio of {n} stocks and a market index. You use the single-index model.</p>")
             + "<p>How many numbers must be estimated?</p>")
        feil = [(3 * n, "The market is forgotten. You also need its expected excess return and its variance."),
                (2 * n + 2, "One number per stock is missing. You need alpha, beta and firm-specific variance."),
                (fu, "This is the full covariance matrix. The index model replaces the covariances with one beta per stock."),
                (2 * n + kv + 2, "This counts a covariance for every pair. In the index model they all follow from the betas.")]
        kort = f"<p><b>{vis(svar)}.</b> Three per stock and two for the market: 3 × {n} + 2.</p>"
        steg = (f"<p><b>Step 1: per stock.</b> Alpha, beta and firm-specific variance: 3 × {n} = {vis(3 * n)}.</p>"
                "<p><b>Step 2: the market.</b> Its expected excess return and its variance: 2.</p>"
                f"<p><b>Step 3: add.</b> {vis(3 * n)} + 2 = <b>{vis(svar)}</b>.</p>"
                f"<p><b>Check.</b> Compare with the full method: 2 × {n} + {n} × {n - 1}/2 = {vis(fu)}. The index model must need fewer once you have more than a "
                "handful of stocks.</p>")
    elif form == "full":
        svar = fu
        q = ((f"<p>An analyst follows {n} stocks. She wants the optimal risky portfolio and uses a full covariance matrix, not the index model.</p>" if analytiker else
              f"<p>You want the optimal risky portfolio of {n} stocks. You use a full covariance matrix, not the index model.</p>")
             + "<p>How many numbers must be estimated?</p>")
        feil = [(2 * n + n * (n - 1), "Every covariance is counted twice. The covariance between two stocks is the same in both directions."),
                (kv, "These are only the covariances. You also need the expected returns and the variances."),
                (n + kv, "One set per stock is missing. You need both an expected return and a variance for each."),
                (ix, "This is the number for the index model."),
                (n * n + n, "This counts all cells in the matrix. It is symmetric, so half of the covariances are repeats.")]
        kort = f"<p><b>{vis(svar)}.</b> {n} expected returns, {n} variances and {n} × {n - 1}/2 = {vis(kv)} covariances.</p>"
        steg = (f"<p><b>Step 1: per stock.</b> An expected return and a variance: 2 × {n} = {vis(2 * n)}.</p>"
                f"<p><b>Step 2: the pairs.</b> Each stock can be paired with {n - 1} others. Every pair is then counted twice, so divide by 2: {n} × {n - 1}/2 = "
                f"{vis(kv)}.</p>"
                f"<p><b>Step 3: add.</b> {vis(2 * n)} + {vis(kv)} = <b>{vis(svar)}</b>.</p>"
                f"<p><b>Check.</b> The index model needs only 3 × {n} + 2 = {vis(ix)}. That gap is the reason to use it.</p>")
    elif form == "kov":
        svar = kv
        T = dict(enhet="covariances", rel=1e-6, abs=0.5)
        q = (f"<p>You want to find the optimal risky portfolio of {n} stocks with a full covariance matrix.</p>"
             "<p>How many <i>different covariances</i> between two stocks must be estimated?</p>")
        feil = [(n * (n - 1), "Every pair is counted twice. The covariance is the same in both directions."),
                (n * n, "This is the number of cells in the matrix. The diagonal holds variances. The rest is repeated on the other side."),
                (n * (n + 1) // 2, "The variances on the diagonal are counted too. The question asks for covariances between two different stocks."),
                (fu, "The expected returns and the variances are included. The question asks only for the covariances.")]
        kort = f"<p><b>{vis(svar)}.</b> Each pair once: {n} × {n - 1}/2.</p>"
        steg = (f"<p><b>Step 1: ordered pairs.</b> Each of the {n} stocks meets {n - 1} others: {n} × {n - 1} = {vis(n * (n - 1))}.</p>"
                f"<p><b>Step 2: count each pair once.</b> {vis(n * (n - 1))}/2 = <b>{vis(svar)}</b>.</p>"
                f"<p><b>Check.</b> The matrix has {n} × {n} = {vis(n * n)} cells. Take away the {n} variances on the diagonal and split the rest in two. You get the same "
                "number.</p>")
    elif form == "diff":
        svar = fu - ix
        q = (f"<p>You follow {n} stocks. You compare the single-index model with a full covariance matrix.</p>"
             "<p>How many fewer numbers must you estimate with the index model?</p>")
        feil = [(2 * n + n * (n - 1) - ix, "Every covariance in the full method is counted twice."),
                (fu - 2 * n - 2, "One number per stock is missing in the index model. You need alpha, beta and firm-specific variance."),
                (kv - ix, "The full method also needs an expected return and a variance for each stock."),
                (fu, "This is what the full method needs. Subtract what the index model needs."),
                (kv, "These are the covariances in the full method. The index model has some numbers of its own to count.")]
        kort = f"<p><b>{vis(svar)}.</b> Full method: 2 × {n} + {vis(kv)} = {vis(fu)}. Index model: 3 × {n} + 2 = {vis(ix)}. Subtract.</p>"
        steg = (f"<p><b>Step 1: the full method.</b> 2 × {n} + {n} × {n - 1}/2 = {vis(2 * n)} + {vis(kv)} = {vis(fu)}.</p>"
                f"<p><b>Step 2: the index model.</b> 3 × {n} + 2 = {vis(ix)}.</p>"
                f"<p><b>Step 3: the difference.</b> {vis(fu)} − {vis(ix)} = <b>{vis(svar)}</b>.</p>"
                f"<p><b>Check.</b> Both methods need two numbers per stock for return and risk. The index model drops the {vis(kv)} covariances, but adds a beta per "
                f"stock and two numbers for the market: {vis(kv)} − {n} − 2 = {vis(kv - n - 2)}.</p>")
    else:
        svar = n
        T = dict(enhet="stocks", rel=1e-6, abs=0.5)
        q = (f"<p>You have {vis(ix)} estimates, exactly what the single-index model needs for the stocks you follow and the market.</p>"
             "<p>How many stocks do you follow?</p>")
        feil = [((ix - 2) // 2, "This splits by two numbers per stock. The index model needs three: alpha, beta and firm-specific variance."),
                (ix // 3 + 1, "The two numbers for the market are not taken out first."),
                (ix - 2, "This is the number of estimates for the stocks. Each stock takes three of them."),
                ((ix - 2) // 4, "This splits by four numbers per stock. The index model needs three.")]
        kort = f"<p><b>{vis(svar)}.</b> Take out the two for the market and divide by three: ({vis(ix)} − 2)/3.</p>"
        steg = (f"<p><b>Step 1: take out the market.</b> Its expected excess return and its variance are two of the numbers: {vis(ix)} − 2 = {vis(ix - 2)}.</p>"
                f"<p><b>Step 2: divide by three.</b> Alpha, beta and firm-specific variance for each stock: {vis(ix - 2)}/3 = <b>{n}</b>.</p>"
                f"<p><b>Check.</b> 3 × {n} + 2 = {vis(ix)}. With a full covariance matrix the same {n} stocks would need {vis(fu)} numbers.</p>")
    husk = "<p><b>Remember:</b> 3n + 2 for the index model. 2n + n(n − 1)/2 for the full covariance matrix.</p>"
    valgt, r_feil = [], list(feil)
    fast, resten = r_feil[:1], r_feil[1:]
    r.shuffle(resten)
    for v, t in fast + resten:
        nær_nok = form != "index" and any(abs(v - x) < 0.02 * max(v, x) for x in [svar] + [y for y, _ in valgt])
        if v > 0 and v != svar and v not in [x for x, _ in valgt] and not nær_nok:
            valgt.append((v, t))
    if len(valgt) < 3 or svar <= 0:
        raise Avvis("for få feller")
    return sporsmal(q, [R(vis(svar), svar)] + [F(vis(v), t, v) for v, t in valgt[:3]], kort, HVA_EST + steg + husk, tall=tallsvar(**T))


# ---------------------------------------------------------------------------
# sim-diversifisering · Selskapsspesifikk risiko i en portefølje av n aksjer
# ---------------------------------------------------------------------------
HVA_DIV = ("<p><b>What diversification can do.</b> Firm-specific risks are independent of each other. When you hold many stocks, good and bad news in single firms cancel "
           "out. The market risk does not go away, because all stocks share it. So the risk falls towards beta times the risk of the market and stops there.</p>")


@familie("sim-diversifisering", tema="sim", antall=8, tittel="Firm-specific risk in a portfolio of n stocks",
         hjelp=hjelp3(
             "The question is about how much of the firm-specific risk is left when the money is spread over many stocks.",
             "Not on the formula sheet: with equal weights the firm-specific variance of the portfolio is the average firm-specific variance divided by n. In general "
             "σ²(e<sub>P</sub>) = Σw<sub>i</sub>²σ²(e<sub>i</sub>). The market part, β<sub>P</sub>²σ<sub>M</sub>², does not depend on n.",
             "<p><b>Step 1: work with variances.</b> Square the firm-specific standard deviation. With different stocks, take the average of the variances.</p>"
             "<p><b>Step 2: divide by the number of stocks.</b> This holds for the variance. The standard deviation falls with the square root of n.</p>"
             "<p><b>Step 3: add the market part if you need the total risk.</b> Portfolio beta squared times the market variance. Then take the root.</p>"
             "<p><b>Watch out:</b> only the firm-specific part shrinks. The market part stays.</p>"))
@_former(["rest", "total", "antall", "grupper", "total", "rest", "grupper", "antall"])
def _(r, form):
    n = r.choice([10, 15, 20, 25, 30, 40, 50, 60, 80, 100])
    se = r.randrange(24, 51, 2) / 100
    sM = r.randrange(14, 21) / 100
    if form == "rest":
        svar = se / sqrt(n)
        _stem(sqrt(rund(se * se / n, 6)) * 100, svar * 100)
        q = (f"<p>You put the same amount into each of {n} stocks. Every stock has a firm-specific standard deviation of {_ep(se)}. The single-index model holds.</p>"
             "<p>What is the firm-specific standard deviation of the portfolio?</p>")
        kand = _bland(r, [(se / n, "The standard deviation is divided by n. It is the <i>variance</i> that falls in proportion to n.")], [
            (se, "This is the risk of one stock. Most of it cancels out when you hold many."),
            (se * se / n, "This is the firm-specific <i>variance</i> of the portfolio. Take the square root at the end."),
            (se * se, "This is the variance of one stock, not the risk of the portfolio."),
        ])
        kort = f"<p><b>{_pct(svar)}.</b> The variance is divided by n, so the standard deviation is {_ep(se)}/√{n}.</p>"
        full = (HVA_DIV
                + f"<p><b>Step 1: the variance.</b> Every weight is 1/{n}. The portfolio's firm-specific variance is {n} × (1/{n})² × {_et(se)}² = {_et(se)}²/{n} = "
                  f"{_v(se * se / n, 6)}.</p>"
                  f"<p><b>Step 2: the root.</b> √{_v(se * se / n, 6)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Divide directly: {_ep(se)}/√{n} = {_ep(se)}/{tall(sqrt(n), 2)} = {_pct(se / rund(sqrt(n), 2))}. Four times as many stocks would cut the risk in "
                  "half.</p>"
                  "<p><b>Remember:</b> variance over n, standard deviation over the root of n.</p>")
        _stem(se / rund(sqrt(n), 2) * 100, svar * 100)
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.003), _pct), kort, full, tall=tallsvar(**PST2))

    if form == "total":
        n = r.choice([5, 8, 10, 12, 16, 20, 25, 30])
        b = r.choice([0.8, 0.9, 1.1, 1.2, 1.3])
        m, rest = (b * sM) ** 2, se * se / n
        svar = sqrt(m + rest)
        if svar - b * sM < 0.006:
            raise Avvis("resten av selskapsrisikoen skal synes")
        _stem(sqrt(rund(m, 5) + rund(rest, 5)) * 100, svar * 100)
        q = (f"<p>You hold an equally weighted portfolio of {n} stocks. The average beta is {_et(b)}. Every stock has a firm-specific standard deviation of {_ep(se)}. The market "
             f"index has a standard deviation of {_ep(sM)}.</p><p>What is the total standard deviation of the portfolio?</p>")
        kand = _bland(r, [(b * sM, "Only the market part is counted. With this few stocks some firm-specific risk is left.")], [
            (sqrt(m + se * se), "The firm-specific variance is not divided by the number of stocks. This is the risk of a single stock."),
            (b * sM + se / sqrt(n), "The two parts are added as standard deviations. Add the variances and take the root."),
            (se / sqrt(n), "This is only the firm-specific part. The market risk must be added."),
            (sqrt(sM ** 2 + rest), "Beta is left out of the market part."),
        ])
        kort = (f"<p><b>{_pct(svar)}.</b> Market part {_et(b)}² × {_et(sM)}² = {_v(m)}. Firm-specific part {_et(se)}²/{n} = {_v(rest)}. Add and take the root.</p>")
        full = (HVA_DIV
                + f"<p><b>Step 1: the market part.</b> β<sub>P</sub>²σ<sub>M</sub>² = {_et(b)}² × {_et(sM)}² = {_v(m)}.</p>"
                  f"<p><b>Step 2: the firm-specific part.</b> {_et(se)}²/{n} = {_v(rest)}.</p>"
                  f"<p><b>Step 3: add and take the root.</b> √({_v(m)} + {_v(rest)}) = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> With endlessly many stocks the risk would be {_et(b)} × {_ep(sM)} = {_pct(b * sM)}. One stock alone has {_pct(sqrt(m + se * se))}. Your number "
                  "must lie between the two.</p>"
                  "<p><b>Remember:</b> only the firm-specific variance is divided by n.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.005), _pct), kort, full, tall=tallsvar(**PST2))

    if form == "antall":
        mal = r.choice([0.02, 0.025, 0.03, 0.04, 0.05, 0.06])
        x = (se / mal) ** 2
        n = math.ceil(x - 1e-9)
        if not 12 <= n <= 400 or 0 < x - math.floor(x) < 0.08 or (x - math.floor(x)) > 0.92:
            raise Avvis("vil ha et tydelig heltall")
        svar = n
        q = (f"<p>All stocks have a firm-specific standard deviation of {_ep(se)}. You put the same amount into each stock you buy. The single-index model holds.</p>"
             f"<p>How many stocks do you need at least, so that the firm-specific standard deviation of the portfolio is no more than {_ep(mal)}?</p>")
        lin = math.ceil(se / mal - 1e-9)
        feil = [(lin, "The standard deviation is divided by n. It falls only with the <i>root</i> of n, so you need far more stocks."),
                (math.ceil(se / mal ** 2 - 1e-9), "Only the limit is squared. Compare variances with variances, so square both."),
                (math.ceil(se ** 2 / mal - 1e-9), "Only the firm-specific standard deviation is squared. The limit must be squared as well."),
                (2 * n, "This is twice as many as needed. The variance is divided by n, not by half of n.")]
        kort = f"<p><b>{n}.</b> The variance must fall from {_et(se)}² to {_et(mal)}². The ratio is ({_ep(se)}/{_ep(mal)})² = {_et(rund(x, 2))}.</p>"
        full = (HVA_DIV
                + f"<p><b>Step 1: write down the condition.</b> The portfolio's firm-specific standard deviation is {_ep(se)}/√n. It must be no more than {_ep(mal)}.</p>"
                  f"<p><b>Step 2: solve for n.</b> √n must be at least {_ep(se)}/{_ep(mal)} = {_et(rund(se / mal, 4))}. Square it: {_et(rund(x, 2))}.</p>"
                + (f"<p><b>Step 3: round up.</b> With one stock fewer there is still too much risk, so you need <b>{n}</b> stocks.</p>" if abs(x - n) > 1e-6 else
                   f"<p><b>Step 3: the number.</b> It is a whole number, so <b>{n}</b> stocks are just enough.</p>")
                + f"<p><b>Check.</b> {_ep(se)}/√{n} = {_pct(se / sqrt(n), 2)}. One stock fewer gives {_pct(se / sqrt(n - 1), 2)}, which is too much.</p>"
                  "<p><b>Remember:</b> to halve the firm-specific risk you need four times as many stocks.</p>")
        valgt = []
        for v, t in [feil[0]] + r.sample(feil[1:], 3):
            if v != svar and v > 1 and all(abs(v - z) >= 2 for z in [svar] + [y for y, _ in valgt]):
                valgt.append((v, t))
        if len(valgt) < 3 or _pct(se / sqrt(n - 1), 2) == _pct(mal, 2):
            raise Avvis("for få feller")
        return sporsmal(q, [R(tall(svar), svar)] + [F(tall(v), t, v) for v, t in valgt[:3]], kort, full,
                        tall=tallsvar(enhet="stocks", rel=1e-6, abs=0.5))

    # grupper: halvparten av aksjene har én risiko, halvparten en annen
    n = r.choice([10, 20, 40, 50, 80, 100])
    e1, e2 = r.sample(range(20, 57, 2), 2)
    e1, e2 = e1 / 100, e2 / 100
    if abs(e1 - e2) < 0.1:
        raise Avvis("gruppene skal være ulike")
    snitt = (e1 ** 2 + e2 ** 2) / 2
    svar = sqrt(snitt / n)
    _stem(sqrt(rund(snitt / n, 6)) * 100, svar * 100, 2)
    q = (f"<p>You put the same amount into each of {n} stocks. Half of them have a firm-specific standard deviation of {_ep(e1)}. The other half have {_ep(e2)}. The "
         "single-index model holds.</p><p>What is the firm-specific standard deviation of the portfolio?</p>")
    T = dict(skala=100, enhet="%", rel=0.002, abs=0.031)
    kand = _bland(r, [((e1 + e2) / 2 / n, "The standard deviation is divided by n. It is the variance that falls in proportion to n.")], [
        ((e1 + e2) / 2 / sqrt(n), "This averages the standard deviations. Average the <i>variances</i>, since variances are what add up."),
        (sqrt(snitt), "This is the average risk of one stock. It is not divided by the number of stocks."),
        (sqrt(snitt / (n / 2)), "This divides by half the number of stocks. The average covers both groups, so divide by all of them."),
        (sqrt((e1 ** 2 + e2 ** 2) / 2) / n, "The root is taken first and then divided by n. Divide the variance by n, then take the root."),
    ])
    kort = (f"<p><b>{_pct(svar, 2)}.</b> Average variance ({_et(e1)}² + {_et(e2)}²)/2 = {_v(snitt)}. Divide by {n} and take the root.</p>")
    full = (HVA_DIV
            + f"<p><b>Step 1: the average variance.</b> ({_et(e1)}² + {_et(e2)}²)/2 = {_v(snitt)}.</p>"
              f"<p><b>Step 2: divide by the number of stocks.</b> {_v(snitt)}/{n} = {_v(snitt / n, 6)}.</p>"
              f"<p><b>Step 3: the root.</b> √{_v(snitt / n, 6)} = <b>{_pct(svar, 2)}</b>.</p>"
              f"<p><b>Check.</b> If all stocks had {_ep(min(e1, e2))}, the answer would be {_pct(min(e1, e2) / sqrt(n), 2)}. If all had {_ep(max(e1, e2))}, it would be "
              f"{_pct(max(e1, e2) / sqrt(n), 2)}. Your number must lie between them.</p>"
              "<p><b>Remember:</b> average the variances, divide by n and take the root at the end.</p>")
    return sporsmal(q, _alt(svar, _velg(svar, kand, mind=0.0007), lambda x: _pct(x, 2)), kort, full, tall=tallsvar(**T))


# ---------------------------------------------------------------------------
# STATISKE GRUPPER
# ---------------------------------------------------------------------------

# --------------------------------------------------- sim-avveining
H_AVV = hjelp3(
    "The question is about what decides the weight of a stock in the active portfolio and which stocks belong there at all.",
    "The initial position is alpha divided by firm-specific variance: w<sub>i</sub><sup>0</sup> = α<sub>i</sub>/σ²(e<sub>i</sub>). Beta is not part "
    "of it. A stock with zero alpha gets zero. The sign of the position follows the sign of alpha.",
    "<p><b>Step 1: find alpha.</b> It is the reward for holding more or less of the stock than the index does. Is it positive, negative or zero?</p>"
    "<p><b>Step 2: find the price.</b> Moving away from the index adds firm-specific risk. The index has almost none of it.</p>"
    "<p><b>Step 3: compare.</b> The position is reward per unit of that price. Then ask what each statement would do to the total risk and to the Sharpe "
    "ratio.</p>"
    "<p><b>Watch out:</b> market risk can always be bought through the index. A stock must offer something else to earn a place.</p>")

statisk("sim-avveining-s01", tema="sim", type="begrep", hjelp=H_AVV,
        q="<p>Three stocks have positive alphas. One of them has clearly the highest alpha. Why does the index model still not put all the active money into that "
          "stock?</p>",
        alternativer=[
            R("Its firm-specific risk would no longer be diversified away"),
            F("A high alpha means a high beta, so the market risk would become too large", "Alpha and beta are two different numbers. A stock can have a high "
              "alpha and a low beta."),
            F("The other two stocks also have a positive alpha, so all three must get the same weight", "The weights depend on alpha per unit of firm-specific "
              "variance. They are equal only by chance."),
            F("The formula requires that every stock you follow gets a positive weight", "No such rule exists. A stock with zero alpha gets nothing. One with a "
              "negative alpha is sold short."),
        ],
        kort="<p><b>Too much firm-specific risk.</b> You would gain some alpha, but carry the full noise of one firm. Spreading the money over several stocks cancels a "
             "part of it, so you get more return per unit of risk.</p>",
        full="<p><b>There is a trade-off.</b> Every step away from the index brings two things: the alpha you want and firm-specific risk you do not get paid "
             "for. Put all the money in one stock and that risk is as large as it can be.</p>"
             "<p><b>Step 1: what the model does.</b> Each stock gets a position of alpha over firm-specific variance. The highest alpha gets a lot if its variance is "
             "modest. It gets little if it is noisy.</p>"
             "<p><b>Step 2: see it in numbers.</b> The index has a Sharpe ratio of 0.40. Two stocks have alphas of 3% and 2% and firm-specific standard deviations of "
             "30% and 20%. With only the first stock beside the index the Sharpe ratio is √(0.40² + 0.10²) = 0.412. With both it is √(0.40² + 0.10² + 0.10²) = "
             "0.424.</p>"
             "<p><b>Exam answer in one line:</b> we balance alpha against the loss of diversification.</p>"
             "<p><b>Remember:</b> alpha is the reward and firm-specific variance is the price.</p>")

statisk("sim-avveining-s02", tema="sim", type="tolkning", hjelp=H_AVV,
        q="<p>Stock X has an alpha of 3% and a firm-specific standard deviation of 40%. Stock Y has an alpha of 1% and a firm-specific standard deviation of 10%. Which "
          "of them gets the larger weight in the active portfolio?</p>",
        alternativer=[
            R("Y, because it has more alpha per unit of firm-specific variance"),
            F("X, because a stock with three times the alpha gets three times the weight", "The weight does not follow alpha alone. The firm-specific variance stands in "
              "the bottom."),
            F("X, because its high firm-specific risk is diversified away in the portfolio", "Only a part cancels out. The rest stays, so a noisy stock gets a smaller "
              "position."),
            F("It cannot be decided before you know the two betas", "Beta does not enter the split between the stocks. It is used later, when the active portfolio is "
              "combined with the index."),
        ],
        kort="<p><b>Y.</b> The positions are 0.01/0.10² = 1.00 for Y and 0.03/0.40² = 0.19 for X. X has three times the alpha, but sixteen times the variance.</p>",
        full="<p><b>Reward against price.</b> A stock earns its place with alpha and pays with firm-specific variance. The model divides one by the other.</p>"
             "<p><b>Step 1: stock X.</b> 0.03/0.40² = 0.03/0.16 = 0.1875.</p>"
             "<p><b>Step 2: stock Y.</b> 0.01/0.10² = 0.01/0.01 = 1.</p>"
             "<p><b>Step 3: scale.</b> The sum is 1.1875. Y gets 1/1.1875 = 84% of the active portfolio and X gets 16%.</p>"
             "<p><b>Why the variance and not the standard deviation?</b> Risk grows with the square of the position. When you double a position, its firm-specific variance "
             "becomes four times as large. So a noisy stock is cut back hard.</p>"
             "<p><b>Remember:</b> look at alpha over σ²(e), not at alpha. A small alpha that is almost certain can beat a large one full of noise.</p>")

statisk("sim-avveining-s03", tema="sim", type="tolkning", hjelp=H_AVV,
        q="<p>You estimate the index model for twenty stocks and find that every alpha is zero. What is the optimal risky portfolio?</p>",
        alternativer=[
            R("The market index and nothing else"),
            F("The twenty stocks with equal weights, since none of them stands out", "Without alpha the stocks only add firm-specific risk that nobody pays you for. The index "
              "carries less of it."),
            F("The stock with the highest beta, because it has the highest expected return", "The higher expected return only pays for more market risk. You can get the same "
              "with the index and borrowed money, without the risk of a single firm."),
            F("Only the risk-free asset, because no stock beats the market", "The index still has a positive expected excess return. That is reason enough to hold it."),
        ],
        kort="<p><b>The index alone.</b> With zero alpha the initial positions are zero, so the active portfolio gets nothing. The optimal risky portfolio is the market.</p>",
        full="<p><b>What alpha is for.</b> Alpha is the only reason to hold a stock in another proportion than the index does. If there is none, every step away from the index "
             "adds firm-specific risk and no return.</p>"
             "<p><b>Step 1: the positions.</b> Zero over any variance is zero. All twenty initial positions disappear.</p>"
             "<p><b>Step 2: the whole portfolio.</b> The active weight is zero, so the market weight is 1. The Sharpe ratio is that of the market.</p>"
             "<p><b>Step 3: the link to the CAPM.</b> This is the world of the CAPM. In equilibrium every alpha is zero. Everybody holds the market portfolio. The ten steps "
             "only help an investor who knows something that is not in the prices.</p>"
             "<p><b>Remember:</b> no alpha, no active portfolio. Hold the index and choose your risk with the risk-free asset.</p>")

statisk("sim-avveining-s04", tema="sim", type="tolkning", hjelp=H_AVV,
        q="<p>Breidvik Shipping has an alpha of zero, a beta of 1.6 and the highest expected return of all the stocks you follow. How much of it belongs in the active "
          "portfolio?</p>",
        alternativer=[
            R("Nothing: it adds firm-specific risk, but no pay beyond the market risk"),
            F("A large share, because the expected return is higher than for the other stocks", "The return is high only because beta is high. You can get that return with "
              "the index and borrowed money."),
            F("A short position, since a beta above 1 makes the total portfolio too risky", "A short position needs a negative alpha. The risk of the total portfolio is set with the "
              "risk-free asset."),
            F("The same share as in the market index, so that the portfolio stays diversified", "The index position already holds that share. The active portfolio only contains what "
              "comes on top of it."),
        ],
        kort="<p><b>Nothing.</b> Zero alpha gives a zero position in step 1. A high beta is just more market risk. The index gives you that without the noise of one firm.</p>",
        full="<p><b>Two ways to get market risk.</b> A stock with a beta of 1.6 gives you 1.6 times the premium of the market. So does the index if you borrow and invest 160% of your "
             "money in it. The stock also brings the noise of one firm. The index does not.</p>"
             "<p><b>Step 1: the reward.</b> Alpha is zero, so the expected return only pays for the market risk.</p>"
             "<p><b>Step 2: the price.</b> The firm-specific risk is not paid for at all.</p>"
             "<p><b>Step 3: the numbers.</b> The index has an excess return of 5% and a standard deviation of 20%, a Sharpe ratio of 0.25. Move a fifth of the money into a stock with "
             "a beta of 1.6, no alpha and σ(e) of 25%. The return rises to 5.6% and the standard deviation to 23.0%. The Sharpe ratio falls to 0.244.</p>"
             "<p><b>Remember:</b> a high expected return is no reason to buy. A high expected return for its beta is.</p>")

statisk("sim-avveining-s05", tema="sim", type="paastand", hjelp=H_AVV,
        q="<p>A colleague says: “Two of our stocks have negative alphas. We should take them out of the analysis and only use the others.” What do you answer, when short sales "
          "are allowed?</p>",
        alternativer=[
            R("Keep them: a negative alpha is as useful as a positive one, because you can sell the stock short"),
            F("Agree: a stock with a negative alpha can only lower the Sharpe ratio of the portfolio", "That holds for a positive position. A short position in the stock earns the "
              "alpha with the opposite sign."),
            F("Keep them, but use the absolute value of alpha so that the weights stay positive", "Then you would buy stocks that you expect to do worse than their risk deserves. "
              "The sign tells you which way to trade."),
            F("Agree: the ten steps break down when one of the initial positions is negative", "The steps work as they stand. You add the positions with their signs and get a negative "
              "weight."),
        ],
        kort="<p><b>Keep them.</b> With an alpha of −2% you earn 2% beyond the market risk by selling the stock short. In the formula for the Sharpe ratio alpha is squared, so the "
             "sign does not matter.</p>",
        full="<p><b>What a negative alpha says.</b> The stock is expected to give less than its market risk deserves. It is too expensive. That is useful knowledge, just like the "
             "opposite.</p>"
             "<p><b>Step 1: the position.</b> Alpha over firm-specific variance is negative. The final weight becomes negative, which is a short position.</p>"
             "<p><b>Step 2: the value.</b> The index has a Sharpe ratio of 0.40. One stock has an alpha of −2% and σ(e) of 20%. Its information ratio is −0.10. The best portfolio "
             "reaches √(0.40² + (−0.10)²) = 0.412, exactly as with an alpha of +2%.</p>"
             "<p><b>Step 3: the limit.</b> If short sales are forbidden, you cannot use the stock. Then its weight is zero.</p>"
             "<p><b>Remember:</b> the size of alpha over σ(e) tells you how much the stock is worth to you. The sign tells you whether to buy or to sell short.</p>")

# --------------------------------------------------- sim-solver
H_SOLVER = hjelp3(
    "You can find the optimal risky portfolio with the ten steps or with Solver. The question is about how the two relate and how you check the result.",
    "Both look for the weights with the highest Sharpe ratio, S<sub>P</sub> = E(R<sub>P</sub>)/σ<sub>P</sub>, in the same model with the same data. The index alone is "
    "one of the portfolios you may choose. So the optimum can never have a lower Sharpe ratio than the index.",
    "<p><b>Step 1: ask what each method maximises.</b> What is the goal, which weights may change and what must add up to 1?</p>"
    "<p><b>Step 2: compare the inputs.</b> The same alphas, betas and risks give the same problem.</p>"
    "<p><b>Step 3: check the result.</b> Compare with the Sharpe ratio of the index. You can also move the weights a little and see what happens.</p>"
    "<p><b>Watch out:</b> hand calculation with few decimals gives small differences. They are no sign that a method is wrong.</p>")

statisk("sim-solver-s01", tema="sim", type="begrep", hjelp=H_SOLVER,
        q="<p>You find the optimal weights of two stocks and the index with Solver. Then you do the ten steps by hand with the same estimates. Why do you get the same "
          "weights?</p>",
        alternativer=[
            R("Both methods maximise the Sharpe ratio in the same model"),
            F("Both methods minimise the variance of the portfolio for a return that you choose first", "No return is chosen first. That would give a point on the frontier, not the "
              "portfolio with the highest Sharpe ratio."),
            F("Solver runs the ten steps in the background and shows you the result", "Solver knows nothing about the steps. It changes the weights by trial until the target cell "
              "cannot get higher."),
            F("It is a coincidence that happens when the betas are close to 1", "The result holds for all betas. Step 7 takes care of a beta that is not 1."),
        ],
        kort="<p><b>Same problem, same solution.</b> The ten steps are the formula for the weights that give the highest Sharpe ratio in the index model. Solver finds the same maximum by "
             "searching.</p>",
        full="<p><b>One problem, two tools.</b> You want the weights that give the highest expected excess return per unit of risk. The index model says how return and risk depend on the "
             "weights.</p>"
             "<p><b>Step 1: Solver.</b> You set up E(R<sub>P</sub>) and σ<sub>P</sub> as functions of the weights and let Solver change them until the Sharpe ratio is as high as possible. The "
             "weights must add up to 1.</p>"
             "<p><b>Step 2: by hand.</b> Somebody has already solved this maximisation with calculus. The ten steps are the solution, written as a recipe.</p>"
             "<p><b>Step 3: why the answers match.</b> The problem has one maximum. Two methods that both find it must agree, apart from rounding.</p>"
             "<p><b>Exam answer in one line:</b> yes, because both maximise the Sharpe ratio under the same assumptions.</p>"
             "<p><b>Remember:</b> if they differ by more than rounding, look for a mistake in the sheet or in the steps.</p>")

statisk("sim-solver-s02", tema="sim", type="begrep", hjelp=H_SOLVER,
        q="<p>You have found the optimal risky portfolio by hand and the exam asks you to verify that its Sharpe ratio is the highest one. What is the quickest check that your "
          "answer makes sense?</p>",
        alternativer=[
            R("The Sharpe ratio must be higher than that of the market index alone"),
            F("The expected excess return must be higher than that of the market index", "It can be lower. With low betas the portfolio carries less market risk and can still have "
              "a higher Sharpe ratio."),
            F("The standard deviation must be lower than that of the market index", "It can be higher. The portfolio is chosen for the best trade-off, not for the lowest risk."),
            F("All the weights must lie between 0 and 1 and add up to 1", "The sum must be 1, but a stock with a negative alpha has a negative weight. This says nothing about the "
              "Sharpe ratio."),
        ],
        kort="<p><b>Compare with the index.</b> Holding only the index is one of your choices. A portfolio that does worse is not the optimal one. As long as one alpha differs from "
             "zero, the optimal one must do strictly better.</p>",
        full="<p><b>The logic of a maximum.</b> The best choice can never be worse than any other choice you could have made. The index alone is always available.</p>"
             "<p><b>Step 1: the benchmark.</b> Calculate S<sub>M</sub> = E(R<sub>M</sub>)/σ<sub>M</sub>. It takes ten seconds.</p>"
             "<p><b>Step 2: your portfolio.</b> S<sub>P</sub> must be higher. This is how the official solution shows that the steps have found the maximum and not the minimum.</p>"
             "<p><b>Step 3: a sharper check.</b> S<sub>P</sub> should equal √(S<sub>M</sub>² + Σ[α<sub>i</sub>/σ(e<sub>i</sub>)]²). If it does, all ten steps are right. This formula is not on the "
             "sheet.</p>"
             "<p><b>Step 4: a check without formulas.</b> Move one or two percentage points between the assets and calculate the Sharpe ratio again. It must fall whichever way you go.</p>"
             "<p><b>Remember:</b> write the comparison down on the exam. It shows that you know what you have maximised.</p>")

statisk("sim-solver-s03", tema="sim", type="tolkning", hjelp=H_SOLVER,
        q="<p>A student does the ten steps and gets a Sharpe ratio of 0.31 for the optimal portfolio. The market index has 0.35. What should the student conclude?</p>",
        alternativer=[
            R("This is not the optimal risky portfolio, because the index alone does better"),
            F("The alphas are too small to beat the market, which is a normal result", "Small alphas give a small improvement, never a loss. With no alpha at all the result equals that of "
              "the index."),
            F("The portfolio is fine, because lower risk explains the lower Sharpe ratio", "The Sharpe ratio already divides by the risk. Lower risk is no excuse for a lower "
              "ratio."),
            F("The investor should put all the money into the risk-free asset", "The index still has a positive Sharpe ratio, so it is worth holding."),
        ],
        kort="<p><b>Not the optimal portfolio.</b> The student could have chosen the index alone and got 0.35. The slides say that there is no optimal risky portfolio when S<sub>P</sub> is lower than "
             "S<sub>M</sub>. A <i>positive</i> number below the index comes from a slip, so check the signs and the squares in steps 4, 5, 7 and 10 first.</p>",
        full="<p><b>Why 0.31 cannot be the optimum.</b> You want the mix of the index and the stocks with the highest Sharpe ratio. One of the possible mixes is 100% in the index. So the best one "
             "gives at least 0.35.</p>"
             "<p><b>Step 1: what the slides say.</b> If S<sub>P</sub> is higher than S<sub>M</sub>, P is the optimal risky portfolio. If it is lower, there is no optimal risky portfolio.</p>"
             "<p><b>Step 2: when that happens.</b> Only when the bottom in step 7, 1 + (1 − β<sub>A</sub>)w<sub>A</sub><sup>0</sup>, is negative. Then the steps lead to the <i>lowest</i> Sharpe "
             "ratio and S<sub>P</sub> is negative too.</p>"
             "<p><b>Step 3: 0.31 is positive, so look for a slip.</b> The usual suspects are a standard deviation that was not squared in step 1, 4 or 5, a wrong sign in step 7 or weights that were "
             "not squared in step 10. Two quick tests: the scaled weights must add up to 1 and α<sub>A</sub>/σ²(e<sub>A</sub>) must equal the sum of the initial positions in step 1.</p>"
             "<p><b>Step 4: if you are out of time.</b> Write that P cannot be the optimal risky portfolio because S<sub>P</sub> is lower than S<sub>M</sub>. That shows the examiner that you "
             "understand the method.</p>"
             "<p><b>Remember:</b> always compare S<sub>P</sub> with S<sub>M</sub> at the end.</p>")

statisk("sim-solver-s04", tema="sim", type="tolkning", hjelp=H_SOLVER,
        q="<p>By hand you get a Sharpe ratio of 0.411 and 7.2% in one of the stocks. Solver shows 0.412 and 7.3%. What is the most likely reason?</p>",
        alternativer=[
            R("You rounded the numbers between the steps"),
            F("Solver has stopped at a local maximum that is not the best one", "The Sharpe ratio in this problem has one maximum. Solver also found the higher number here."),
            F("The ten steps ignore the covariance between the stocks, but Solver includes it", "Both use the index model. The covariance runs through the betas and the market in "
              "both."),
            F("Solver uses the sample standard deviation, while the formulas use the one for the population", "No standard deviation is estimated here. Both methods start from the same "
              "given numbers."),
        ],
        kort="<p><b>Rounding.</b> Three decimals in each step are enough to move the last digit of the answer. The methods solve the same problem.</p>",
        full="<p><b>Small errors travel.</b> Each step uses the result of the one before. If you round to three decimals ten times, the last digit of the answer can move.</p>"
             "<p><b>Step 1: how large is it?</b> 0.001 in the Sharpe ratio and 0.1 percentage points in a weight are typical for rounding. The official solutions have such gaps as "
             "well.</p>"
             "<p><b>Step 2: when to worry.</b> A gap of several percentage points in a weight is no rounding. Then look for a wrong formula.</p>"
             "<p><b>Step 3: how to avoid it.</b> Keep the full numbers in the calculator and write four decimals on paper. Take most care in steps 3 and 4. α<sub>A</sub> and "
             "σ²(e<sub>A</sub>) are small numbers. Three decimals can leave you with only one or two digits.</p>"
             "<p><b>What to write on the exam:</b> the answers are the same apart from rounding.</p>"
             "<p><b>Remember:</b> small numbers need more decimals, not fewer.</p>")

# --------------------------------------------------- sim-tolkning
H_TOLK = hjelp3(
    "The question asks what the numbers from the index model mean: alpha, beta, the firm-specific risk and how certain the estimates are.",
    "R<sub>i</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>M</sub> + e<sub>i</sub>, all in excess returns. Beta is the slope: how much the stock moves with the market. Alpha is the "
    "intercept: what is left when the market does nothing. The spread around the line is e<sub>i</sub>, the firm-specific part.",
    "<p><b>Step 1: picture the line.</b> The market's excess return goes along the horizontal axis and the stock's along the vertical one.</p>"
    "<p><b>Step 2: place the word.</b> Is the statement about the slope, the height of the line or the distance from the points to the line?</p>"
    "<p><b>Step 3: test the statement.</b> Change only that one thing and ask what happens to the return and to the risk.</p>"
    "<p><b>Watch out:</b> slope, height and spread are three separate things. One of them tells you nothing about the other two.</p>")

statisk("sim-tolkning-s01", tema="sim", type="begrep", hjelp=H_TOLK,
        q="<p>An analysis gives Kvitberg Hydro an alpha of 2% per year. What does that mean?</p>",
        alternativer=[
            R("The stock is expected to give 2 percentage points more than its market risk justifies"),
            F("The stock is expected to give 2 percentage points more than the market index each year", "That compares with the index without looking at beta. A stock with a high beta can beat "
              "the index and still have a negative alpha."),
            F("The stock is expected to give 2 percentage points more than the risk-free rate each year", "That is the whole expected excess return. Alpha is what remains after the pay for "
              "market risk."),
            F("The stock rises by 2% when the market index rises by 1%", "That describes a beta of 2. Alpha has nothing to do with how the stock follows the market."),
        ],
        kort="<p><b>Return beyond the pay for market risk.</b> First take out the risk-free rate, then beta times the market premium. What is left is alpha.</p>",
        full="<p><b>Alpha is a comparison.</b> It compares what you expect from the stock with what a stock with that beta should give.</p>"
             "<p><b>Step 1: what the stock should give.</b> The risk-free rate is 3%, beta is 0.8 and the market premium is 5%. Then a fair return is 3% + 0.8 × 5% = 7%.</p>"
             "<p><b>Step 2: what you expect.</b> With an alpha of 2% you expect 9%.</p>"
             "<p><b>Step 3: what it says about the price.</b> The stock gives more than its risk deserves, so it is too cheap. If everyone agreed, they would buy, the price would rise and "
             "alpha would disappear.</p>"
             "<p><b>In the regression</b> alpha is where the line crosses the vertical axis. It is the average excess return in months when the market has none.</p>"
             "<p><b>Remember:</b> alpha is measured against the right benchmark for the risk, not against the index and not against zero.</p>")

statisk("sim-tolkning-s02", tema="sim", type="begrep", hjelp=H_TOLK,
        q="<p>A regression of monthly excess returns gives a stock a beta of 0.8. Which statement is right?</p>",
        alternativer=[
            R("On average the stock moves by 0.8% when the market moves by 1%"),
            F("The market explains 80% of the movements in the stock", "That would be R². Beta is the size of the response, not how much of the variation the market "
              "explains."),
            F("The stock has 80% of the total risk that the market index has", "Beta measures only the market risk. A stock with a low beta often has a much larger total risk than the "
              "index."),
            F("The stock moves in the same direction as the market in 80% of the months", "Beta is a slope. It does not count months."),
        ],
        kort="<p><b>The slope of the line.</b> Beta says how strongly the stock responds to the market on average. It says nothing about how close the points lie to the line.</p>",
        full="<p><b>Beta is a slope.</b> Move one step to the right along the market axis. The line rises by beta steps.</p>"
             "<p><b>Step 1: read the number.</b> With a beta of 0.8 the stock takes 0.8 of the market's move on average, up and down.</p>"
             "<p><b>Step 2: what it does not say.</b> In a single month the stock can do anything. News about the firm pushes it away from the line. That is the firm-specific part, "
             "e<sub>i</sub>.</p>"
             "<p><b>Step 3: keep three numbers apart.</b> Beta is the size of the response. R² is the share of the variance that the market explains. The total standard deviation contains "
             "both the market part and the firm-specific part.</p>"
             "<p><b>Example.</b> A beta of 0.8 with an index risk of 15% gives a market part of 12%. If the total risk is 30%, R² is only (12/30)² = 16%.</p>"
             "<p><b>Remember:</b> beta below 1 means defensive, above 1 means that the stock exaggerates the market's moves.</p>")

statisk("sim-tolkning-s03", tema="sim", type="tolkning", hjelp=H_TOLK,
        q="<p>Two stocks have the same beta of 1.2. In a plot of excess returns against the market, the points of Tindra Software lie close to the line. Those of Almli Pharma are spread "
          "widely around it. What do you conclude?</p>",
        alternativer=[
            R("Equal systematic risk, but more firm-specific risk in Almli Pharma"),
            F("Almli Pharma has more systematic risk, since its returns vary more", "The systematic part is beta times the risk of the market. It is the same when the betas are the "
              "same."),
            F("Tindra Software has a higher alpha, since its points lie closer to the line", "Alpha is the height of the line. The spread around the line says nothing about "
              "it."),
            F("They have the same total risk, since the slope of the two lines is the same", "The slope only gives the market part. The spread comes on top and makes the total risk "
              "larger."),
        ],
        kort="<p><b>Same market part, different noise.</b> The slope sets the systematic risk. The distance from the points to the line is the firm-specific risk.</p>",
        full="<p><b>Three things to read in the figure.</b> The slope is beta. The height where the line crosses the vertical axis is alpha. The spread around the line is the firm-specific "
             "risk.</p>"
             "<p><b>Step 1: the slopes are equal.</b> With an index risk of 15% both stocks have a systematic risk of 1.2 × 15% = 18%.</p>"
             "<p><b>Step 2: the spread differs.</b> Say that σ(e) is 10% for Tindra and 40% for Almli. The total risks are √(0.18² + 0.10²) = 20.6% and √(0.18² + 0.40²) = "
             "43.9%.</p>"
             "<p><b>Step 3: what follows.</b> R² is much higher for Tindra. In a large portfolio the difference between the two almost disappears, because the firm-specific risk is "
             "diversified away.</p>"
             "<p><b>Exam tip:</b> when you compare stocks in such figures, comment on slope, height and spread one by one.</p>"
             "<p><b>Remember:</b> slope = market risk, spread = firm-specific risk.</p>")

statisk("sim-tolkning-s04", tema="sim", type="tolkning", hjelp=H_TOLK,
        q="<p>A regression gives an alpha of 1.2% per year with a p-value of 0.35. What does the p-value tell you?</p>",
        alternativer=[
            R("The true alpha may well be zero, so the evidence for a mispriced stock is weak"),
            F("There is a 35% chance that the stock will beat the market next year", "A p-value says nothing about next year. It measures how well the estimate fits with a true alpha of "
              "zero."),
            F("Alpha is only 35% of what it should be, so the estimate must be scaled up", "The p-value is a probability and no correction factor."),
            F("The market explains 35% of the variance, so the rest is due to alpha", "That mixes the p-value with R². The rest of the variance is firm-specific risk, not alpha."),
        ],
        kort="<p><b>Not significant.</b> If the true alpha were zero, an estimate at least this far from zero would turn up in 35% of all samples. The usual limit is 5%.</p>",
        full="<p><b>Estimates are uncertain.</b> The returns are noisy, so even a stock with no alpha gets an estimate that differs from zero. The p-value tells you how easily that happens.</p>"
             "<p><b>Step 1: read it.</b> 0.35 is far above 0.05. You cannot reject that alpha is zero.</p>"
             "<p><b>Step 2: what the t-value says.</b> It is alpha divided by its standard error. In long samples it must be above about 2 in size to be significant.</p>"
             "<p><b>Step 3: what you do with it.</b> In practice you should be careful about building a portfolio on such an alpha. In the lectures only significant alphas are used. The exam "
             "solutions use every alpha as it is given, so do the same there unless the question says otherwise.</p>"
             "<p><b>A good sentence to add:</b> “The alphas are not significant, so the gain in the Sharpe ratio is uncertain.”</p>"
             "<p><b>Remember:</b> a high p-value means little evidence. It does not prove that alpha is zero.</p>")

statisk("sim-tolkning-s05", tema="sim", type="paastand", hjelp=H_TOLK,
        q="<p>“This stock has a beta of 1.5, so it must have a high alpha.” What is wrong with the statement?</p>",
        alternativer=[
            R("Beta and alpha are unrelated: one is market risk, the other is return beyond the pay for it"),
            F("It is the other way around: a high beta always gives a negative alpha", "Beta decides nothing about the sign of alpha. It can be positive, zero or negative for any "
              "beta."),
            F("Only a stock with a beta of exactly 1 can have an alpha that is not zero", "The index has a beta of 1 and an alpha of zero, but single stocks with any beta can have an "
              "alpha."),
            F("The statement is right if the stock also has a high R²", "R² says how closely the stock follows the market. It says nothing about alpha either."),
        ],
        kort="<p><b>Two separate things.</b> A high beta gives a high <i>expected return</i>, because market risk is paid for. Alpha is what comes on top of that. It can have any "
             "sign.</p>",
        full="<p><b>Where the confusion comes from.</b> A stock with a high beta has a high expected return. It is easy to believe that this is alpha. It is only pay for more market risk.</p>"
             "<p><b>Step 1: the pay for risk.</b> With a market premium of 5% a stock with a beta of 1.5 should give 7.5% above the risk-free rate.</p>"
             "<p><b>Step 2: alpha.</b> If you expect 9% above it, alpha is 1.5%. If you expect 6% above it, alpha is −1.5%. Beta is the same in both cases.</p>"
             "<p><b>Step 3: in the figure.</b> Beta is the slope of the regression line and alpha is its height. You can lift or lower a line without changing how steep it is.</p>"
             "<p><b>Why it matters:</b> in the ten steps only alpha earns a stock a place in the active portfolio. Beta is used afterwards, to find how much of the index you need beside "
             "it.</p>"
             "<p><b>Remember:</b> high return because of beta is fair pay. High return because of alpha is a gift.</p>")
