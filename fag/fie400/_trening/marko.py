# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «marko» (prefiks marko-): to og flere risikable aktiva, minste varians,
   tangentporteføljen og hele porteføljen. Alt regnes med penn og enkel kalkulator. Oppgaver som
   trenger Solver, ligger i excel.py (marko-xl…). Kontrakten er docs/fie400-forfatterspek.md § 7.

   Familier (regnespørsmål med tallsvar)
     marko-risiko      forventet avkastning og σ for en blanding av to aktiva
     marko-kovarians   fra korrelasjon til kovarians og tilbake
     marko-treaktiva   σ og Sharpe-raten med tre aktiva
     marko-minvar      minste varians med to aktiva: vekt, σ, Sharpe-raten, short
     marko-tangent     tangentporteføljen med to aktiva
     marko-sharpe      Sharpe-raten til en gitt blanding, også med risikofri andel
     marko-tak         tangentporteføljen med shortforbud eller vektgrense
     marko-perfekt     perfekt korrelasjon: risikofri blanding og arbitrasje mot r_f
     marko-maal        blandingen som gir en bestemt avkastning eller risiko
     marko-endelig     endelige vekter: y* ganger tangentvektene
     marko-optimal     kan disse vektene være optimale? (tall og tekst)
     marko-nlike       n like aktiva og grensen når n vokser
     marko-utenrf      beste blanding uten risikofri rente
     marko-baklengs    fra vektene tilbake til kovarians, avkastning eller A

   Statiske grupper: marko-grense, marko-beste, marko-plass, marko-typer.

   Konvensjoner (kart/pensum-portefolje.md): D er det tryggeste aktivumet og E det mest risikable,
   som på formelarket. Vektene summerer til 1, short er lov når oppgaven ikke sier noe annet, og
   r_f gjelder både lån og plassering. Fasiten er uavrundet. Tall som er oppgitt avrundet i
   oppgaven, brukes slik de står der.
"""
from trening_lib import *  # noqa: F401,F403

KJERNE = {"marko-minvar", "marko-tangent", "marko-tak", "marko-endelig", "marko-optimal", "marko-grense"}
TOPP = {"marko-tangent", "marko-endelig"}
NAVN = {
    "marko-grense": "Explain: why limits never raise the Sharpe ratio",
    "marko-beste": "Explain: lowest risk against highest Sharpe ratio",
    "marko-plass": "Explain: why a low-return asset can belong in the mix",
    "marko-typer": "Explain: systematic and firm-specific risk",
}

PST = dict(skala=100, enhet="%", rel=0.002, abs=0.051)       # brøk i koden, prosent i feltet
SH = dict(rel=0.002, abs=0.002)                              # Sharpe-raten: σ kan være avrundet til tre desimaler

# Symbolene, skrevet som på formelarket.
ED, EE, RF = "E(r<sub>D</sub>)", "E(r<sub>E</sub>)", "r<sub>f</sub>"
SD, SE, SDE = "σ<sub>D</sub>", "σ<sub>E</sub>", "σ<sub>D,E</sub>"
WD, WE, SP, SHP = "w<sub>D</sub>", "w<sub>E</sub>", "σ<sub>P</sub>", "S<sub>P</sub>"
EP = "E(r<sub>P</sub>)"

FOND = [("Havblikk Bond Fund", "Toppen Equity Fund"), ("Fjordro Bond Fund", "Nordkalott Equity Fund"),
        ("Stillvann Bond Fund", "Brattlia Equity Fund")]
AKSJER = [("Kvitsund Foods", "Stormnes Shipping"), ("Fagerlia Utilities", "Lynvik Software"),
          ("Soltun Property", "Ramnfjell Energy"), ("Eikemo Telecom", "Granlid Biotech"),
          ("Myrdal Insurance", "Skarstein Robotics")]


# ---------------------------------------------------------------- tekst
def _stor(s):
    return s[0].upper() + s[1:]


def _og(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _pct(x, d=2):
    """Brøk til prosent uten flyttallsstøy: 0.16638 → «16.64%»."""
    return tall(round(x * 100, 9), d) + "%"


def _ep(x, mind=0, maxd=4):
    """Brøk til prosent i korteste eksakte form: 0.05 → «5%», 0.125 → «12.5%»."""
    for d in range(mind, maxd + 1):
        if abs(rund(round(x * 100, 9), d) - x * 100) < 1e-7:
            return _pct(x, d)
    return _pct(x, maxd)


def _et(x, mind=0, maxd=8):
    """Tall i korteste eksakte form: 0.0060000001 → «0.006»."""
    x = round(x, 11)
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _m(x, maxd=8):
    """Som _et, men i parentes når tallet er negativt: «(−0.0096)»."""
    return f"({_et(x, 0, maxd)})" if x < 0 else _et(x, 0, maxd)


def _nok(x, d=0):
    return penger(x, d, "NOK")


def _s3(x):
    return tall(round(x, 9), 3)


def _tab(hode, rader):
    """Liten tabell. Første kolonne er navnet, resten er tall."""
    def rad(celler, tagg):
        return "<tr>" + "".join(f"<{tagg}{' class=' + chr(34) + 'n' + chr(34) if i else ''}>{c}</{tagg}>"
                                for i, c in enumerate(celler)) + "</tr>"
    return '<table class="data">' + rad(hode, "th") + "".join(rad(x, "td") for x in rader) + "</table>"


# ---------------------------------------------------------------- to aktiva
class To:
    """To risikable aktiva, D og E, som brøker."""
    def __init__(s, ED, EE, sD, sE, rho, rf=0.0):
        s.ED, s.EE, s.sD, s.sE, s.rho, s.rf = ED, EE, sD, sE, rho, rf
        s.vD, s.vE, s.c = round(sD * sD, 10), round(sE * sE, 10), round(rho * sD * sE, 10)
        s.RD, s.RE = round(ED - rf, 10), round(EE - rf, 10)
        s.SD, s.SE = s.RD / sD, s.RE / sE

    def E(s, w):
        return w * s.ED + (1 - w) * s.EE

    def V(s, w):
        return w * w * s.vD + (1 - w) ** 2 * s.vE + 2 * w * (1 - w) * s.c

    def sd(s, w):
        return sqrt(s.V(w))

    def S(s, w):
        return (s.E(w) - s.rf) / s.sd(w)

    def mvp(s):
        return (s.vE - s.c) / (s.vD + s.vE - 2 * s.c)

    def tang(s):
        """Vekten i D med høyest Sharpe-rate. Den finnes bare når minste varians-porteføljen slår renten."""
        if s.E(s.mvp()) - s.rf < 0.004:
            raise Avvis("ingen tangentportefølje")
        return (s.RD * s.vE - s.RE * s.c) / (s.RD * s.vE + s.RE * s.vD - (s.RD + s.RE) * s.c)

    def nytte(s, A):
        return (s.ED - s.EE + A * (s.vE - s.c)) / (A * (s.vD + s.vE - 2 * s.c))


def _to(r, rho, rf=(1, 1.5, 2, 2.5, 3, 3.5, 4), sD=(10, 12, 14, 15, 16, 18), sE=(20, 22, 24, 25, 28, 30, 32, 35)):
    """Trekker to aktiva med hele og halve prosenter. E har høyest avkastning og høyest risiko."""
    f = r.choice(rf)
    a, b = r.choice(sD), r.choice(sE)
    x, y = r.choice([4, 4.5, 5, 5.5, 6, 6.5, 7, 8]), r.choice([9, 10, 11, 12, 13, 14, 15, 16])
    t = To(x / 100, y / 100, a / 100, b / 100, r.choice(rho), f / 100)
    if b - a < 6 or y - x < 3 or not 0.12 <= t.SD <= 0.45 or not 0.2 <= t.SE <= 0.55:
        raise Avvis("urealistiske aktiva")
    return t


class _Navn:
    """Navnene på de to aktivaene i oppgaven og setningen som knytter dem til D og E."""
    def __init__(s, D, E, slag, kall):
        s.D, s.E, s.slag, s.kall = D, E, slag, kall


def _navn(r, slag=None):
    """«Bond fund D» og «stock fund E» som på arket, to fond med navn eller to aksjer."""
    slag = slag or r.choice(["ark", "fond", "aksjer", "aksjer"])
    if slag == "ark":
        return _Navn("bond fund D", "stock fund E", "fund", "")
    D, E = r.choice(FOND if slag == "fond" else AKSJER)
    return _Navn(D, E, "fund" if slag == "fond" else "stock", f"Call {D} D and {E} E, as on the formula sheet. ")


def _data(r, n, t, kob, rf=True, tabell=None):
    """Opplysningene om de to: tabell eller setninger. kob er «korr» eller «kov»."""
    tabell = r.random() < 0.5 if tabell is None else tabell
    kobling = (f"The correlation between the two is {_et(t.rho)}." if kob == "korr"
               else f"The covariance between the two is {_et(t.c)}.")
    rente = f" The risk-free rate is {_ep(t.rf)}." if rf else ""
    if tabell:
        hode = r.choice([["Expected return", "Standard deviation"], ["E(r)", "σ"]])
        return (_tab([_stor(n.slag)] + hode,
                     [[_stor(n.D), _ep(t.ED), _ep(t.sD)], [_stor(n.E), _ep(t.EE), _ep(t.sE)]])
                + f"<p>{kobling}{rente}</p>")
    return (f"<p>{_stor(n.D)} has an expected return of {_ep(t.ED)} and a standard deviation of {_ep(t.sD)}. "
            f"{_stor(n.E)} has {_ep(t.EE)} and {_ep(t.sE)}. {kobling}{rente}</p>")


def _kovlinje(t):
    """«σ_D,E = ρσ_Dσ_E = 0.2 × 0.12 × 0.25 = 0.006»"""
    return f"{SDE} = ρ{SD}{SE} = {_m(t.rho)} × {_et(t.sD)} × {_et(t.sE)} = {_et(t.c)}"


def _kovsteg(t, kob, nr=1):
    """Steg i gjennomgangen: kovariansen, når oppgaven bare gir korrelasjonen."""
    if kob == "kov":
        return (f"<p><b>Step {nr}: the covariance.</b> {SDE} = {_et(t.c)} is given, so you can use it as it stands. It is a "
                "covariance, not a correlation.</p>")
    return (f"<p><b>Step {nr}: the covariance.</b> {_kovlinje(t)}. This formula is not on the formula sheet.</p>")


def _varregn(t, w, v=None, varians=False):
    """«0.4² × 0.12² + 0.6² × 0.25² + 2 × 0.4 × 0.6 × 0.006». varians: med 0.0144 i stedet for 0.12²."""
    v = 1 - w if v is None else v
    a, b = (_et(t.vD), _et(t.vE)) if varians else (_et(t.sD) + "²", _et(t.sE) + "²")
    return f"{_m(w)}² × {a} + {_m(v)}² × {b} + 2 × {_m(w)} × {_m(v)} × {_m(t.c)}"


VARFORMEL = f"{SP}² = {WD}²{SD}² + {WE}²{SE}² + 2{WD}{WE}{SDE}"


# ---------------------------------------------------------------- alternativer
def _alt(r, svar, vis, feller, fast=0, forst=0, rel=0.021, avst=0.0011):
    """Fasiten og tre feller. feller: [(verdi, tekst)]. De `fast` første er alltid med, de `forst` neste er
       med når de skiller seg nok ut, og resten trekkes. Alle ligger minst rel og avst fra fasiten og fra
       hverandre."""
    if vis(svar * (1 + 1e-10)) != vis(svar * (1 - 1e-10)):
        raise Avvis("svaret ligger midt mellom to avrundinger")

    def ok(v, valgt):
        return v is not None and v == v and all(
            abs(v - x) > max(rel * max(abs(v), abs(x)), avst) for x in [svar] + [w for w, _ in valgt])
    valgt = []
    for v, tekst in feller[:fast]:
        if not ok(v, valgt):
            raise Avvis("den viktigste fella ligger for nær")
        valgt.append((v, tekst))
    rest = list(feller[fast + forst:])
    r.shuffle(rest)
    for v, tekst in list(feller[fast:fast + forst]) + rest:
        if len(valgt) == 3:
            break
        if ok(v, valgt):
            valgt.append((v, tekst))
    if len(valgt) < 3:
        raise Avvis("for få feller som skiller seg fra svaret")
    return [R(vis(svar), svar)] + [F(vis(v), tekst, v) for v, tekst in valgt]


def _rot(x):
    """Roten når den finnes, ellers None (fella faller ut)."""
    return sqrt(x) if x > 0 else None


def _stem(regnet, vist, d=2):
    """Regnestykket med tallene som vises, må gi tallet som vises. Ellers trekkes nye tall."""
    if rund(round(regnet, 9), d) != rund(round(vist, 9), d):
        raise Avvis("tallene som vises, gir et annet siste siffer enn fasiten")


def _siffer(eksakt, regn, rel=0.002, abs_=0.0):
    """Studenten runder ofte underveis. Svaret skal godtas også når hvert mellomledd er rundet til tre
       eller fire gjeldende siffer. regn(rd) er utregningen der rd runder ett mellomledd."""
    for n in (3, 4):
        if abs(regn(lambda x, n=n: float(f"{x:.{n - 1}e}")) - eksakt) > max(abs_, rel * abs(eksakt)) * 0.98:
            raise Avvis("et avrundet mellomledd gir et svar utenfor toleransen")


class _Avr:
    """Formlene i To der rd runder hvert mellomledd. En oppgitt kovarians brukes som den er."""
    def __init__(s, t, kob, rd):
        s.t, s.rd = t, rd
        s.x, s.y, s.c = rd(t.vD), rd(t.vE), t.c if kob == "kov" else rd(t.c)

    def sd(s, w, v=None):
        t, rd = s.t, s.rd
        v = 1 - w if v is None else v
        return rd(sqrt(rd(rd(w * w * t.vD) + rd(v * v * t.vE) + rd(2 * w * v * s.c))))

    def S(s, w):
        return (s.rd(s.t.E(w)) - s.t.rf) / s.sd(w)

    def mvp(s):
        return s.rd(s.rd(s.y - s.c) / s.rd(s.x + s.y - 2 * s.c))

    def tang(s):
        t, rd = s.t, s.rd
        a, b = rd(t.RD * s.y), rd(t.RE * s.x)
        return rd(rd(a - rd(t.RE * s.c)) / rd(a + b - rd((t.RD + t.RE) * s.c)))

    def nytte(s, A):
        t, rd = s.t, s.rd
        return rd(rd(t.ED - t.EE + A * rd(s.y - s.c)) / rd(A * rd(s.x + s.y - 2 * s.c)))


def _fam(id, former, tittel, hjelp, type="regne"):
    """Som @familie, men hver variant har sin egen form: funksjonen får (r, form), og former[n] er formen til
       variant n + 1. Avviste trekninger prøver samme form på nytt, så formene fordeler seg slik listen sier."""
    def dek(fn):
        nr, sett = [0], set()

        def variant(r):
            for _ in range(4000):
                try:
                    sp = fn(r, former[nr[0] % len(former)])
                except Avvis:
                    continue
                if sp["q"] in sett:
                    continue
                sett.add(sp["q"])
                nr[0] += 1
                return sp
            raise Avvis(f"fant ingen gode tall for formen {former[nr[0] % len(former)]}")
        familie(id, tema="marko", antall=len(former), tittel=tittel, type=type, hjelp=hjelp)(variant)
        return fn
    return dek


# Feller som går igjen.
T_SNITT = ("The two standard deviations are averaged with the weights. That is only right when the correlation is 1.")
T_TO = ("The 2 in front of the covariance term is missing. The pair counts twice in the sum, once as D with E and once as "
        "E with D.")
T_RHO = ("The correlation is used where the covariance belongs. Multiply it by both standard deviations first.")
T_UTENKOV = ("The covariance is left out, as if the two were uncorrelated.")
T_VEKTKV = ("The weights are not squared in the first two terms.")
T_VARIANS = ("This is the variance. The question asks for the standard deviation, so the last step is missing.")
T_FORTEGN = ("The minus sign of the covariance is lost. Then the two seem to move together and not against each other.")


# ---------------------------------------------------------------------------
# marko-risiko · forventet avkastning og σ for en blanding av to aktiva
# ---------------------------------------------------------------------------
H_RISIKO = hjelp3(
    "This is about a portfolio of two risky assets. You need its risk, measured by the standard deviation, or its expected "
    "return.",
    f"{EP} = {WD}{ED} + {WE}{EE}. {VARFORMEL}. The covariance is {SDE} = ρ{SD}{SE}. That last formula is not on the formula "
    "sheet.",
    "<p><b>Step 1: find the weights.</b> Divide each amount by your own wealth. A short position has a negative weight and the "
    "weights sum to 1.</p>"
    "<p><b>Step 2: find the covariance.</b> If you are given a correlation, multiply it by both standard deviations.</p>"
    "<p><b>Step 3: add three terms.</b> One square for each asset, then two times the weights times the covariance.</p>"
    "<p><b>Step 4: take the square root.</b></p>"
    "<p><b>Watch out:</b> the sum in step 3 is a variance. Risk is asked for as a standard deviation.</p>")

HVA_RISIKO = ("<p><b>Returns average, risks do not.</b> The expected return of a mix is the weighted average of the two. The risk "
              "is lower than the weighted average as long as the correlation is below 1, because the two do not always have "
              "their bad days together. This is what diversification gives you.</p>")
HVA_SHORT = ("<p><b>What a short sale does.</b> You borrow shares, sell them and use the money for something else. Later you must buy "
             "them back. If they have gone up, that costs you. So a short position earns minus the return of the share. In a "
             "portfolio this is a negative weight.</p>")


@_fam("marko-risiko", ["korr", "kroner", "kov", "short", "avkastning", "gevinst", "varians", "korr", "shortkr"],
      tittel="Return and risk of a two-asset mix", hjelp=H_RISIKO)
def _(r, form):
    n = _navn(r)
    t = _to(r, [-0.4, -0.3, -0.2, -0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    kob = {"kov": "kov", "varians": "kov", "shortkr": "kov"}.get(form, "korr")
    if form in ("short", "shortkr", "avkastning"):
        kort_D = form == "avkastning" or r.random() < 0.4
        k = r.choice([0.2, 0.25, 0.3, 0.4, 0.5])
        w = -k if kort_D else 1 + k
        L_, S_ = (n.E, n.D) if kort_D else (n.D, n.E)
        if form == "short":
            valg = f"<p>You put {_ep(1 + k)} of your wealth in {L_}. You finance the extra {_ep(k)} by selling {S_} short.</p>"
        else:
            W = r.choice([400_000, 500_000, 800_000, 1_000_000, 2_000_000])
            valg = (f"<p>You have {_nok(W)} of your own. You sell {S_} short for {_nok(W * k)} and put all the money, "
                    f"{_nok(W * (1 + k))}, in {L_}.</p>")
    else:
        w = r.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8])
        if form == "kroner":
            W = r.choice([400_000, 500_000, 800_000, 1_000_000, 2_000_000])
            valg = f"<p>You have {_nok(W)}. You put {_nok(W * w)} in {n.D} and the rest in {n.E}.</p>"
        else:
            valg = f"<p>You put {_ep(w)} of your money in {n.D} and {_ep(1 - w)} in {n.E}.</p>"
    v = round(1 - w, 10)
    w = round(w, 10)
    vekter = (f"<p><b>Step 1: the weights.</b> {n.kall}{WD} = {_et(w)} and {WE} = {_et(v)}. They sum to 1."
              + (" The short position counts as a negative weight." if min(w, v) < 0 else "") + "</p>")

    if form == "avkastning":
        svar = t.E(w)
        k = -w
        feller = [
            (v * t.EE + k * t.ED, "The short position is counted as if its return were yours. You owe that return to the one who "
                                  "lent you the shares, so it must be subtracted."),
            (v * t.EE, "The short position is left out. You have to pay back what you sold, including the return on it."),
            (svar / v, "The gain is divided by everything you invested, also the money from the short sale. The return is "
                       "measured on your own money."),
            (t.EE, f"This is the expected return of {n.E} alone. The extra position financed by the short sale is missing."),
        ]
        q = valg + _data(r, n, t, kob, rf=False) + "<p>What is the expected return on your own money?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> The weights are {_et(v)} in {n.E} and {_et(w)} in {n.D}: {_et(v)} × {_ep(t.EE)} − "
                f"{_et(k)} × {_ep(t.ED)} = {_pct(svar)}.</p>")
        full = (HVA_SHORT + vekter +
                f"<p><b>Step 2: the weighted average.</b> {EP} = {WD}{ED} + {WE}{EE} = {_m(w)} × {_ep(t.ED)} + {_et(v)} × "
                f"{_ep(t.EE)} = {_pct(w * t.ED)} + {_pct(v * t.EE)} = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>Check.</b> The answer is above {_ep(t.EE)}, the best single return. That is only possible because you hold "
                f"more than 100% in {n.E}. The risk goes up as well.</p>"
                "<p><b>Remember:</b> amounts are divided by your own wealth, so the weights always sum to 1, also with a short "
                "position.</p>")
        return sporsmal(q, _alt(r, svar, _pct, feller, fast=2), kort, full, tall=tallsvar(**PST))

    a, b, c2 = w * w * t.vD, v * v * t.vE, 2 * w * v * t.c
    V = a + b + c2
    svar = sqrt(V)
    if svar < 0.05:
        raise Avvis("for lav risiko")
    _stem(100 * sqrt(rund(V, 6)), 100 * svar)
    if rund(rund(a, 6) + rund(b, 6) + rund(c2, 6), 6) != rund(V, 6):
        raise Avvis("leddene summerer ikke")
    snitt = w * t.sD + v * t.sE
    if form == "varians":
        q = (valg + f"<p>The variance of {n.D} is {_et(t.vD)} and the variance of {n.E} is {_et(t.vE)}. The covariance between the "
             f"two is {_et(t.c)}.</p>")
    else:
        q = valg + _data(r, n, t, kob, rf=False, tabell=True if form == "kov" else None)
    regn = _varregn(t, w, v, varians=form == "varians")
    ledd = f"{tall(a, 6)} + {tall(b, 6)} {'+' if c2 > 0 else MINUS} {tall(abs(c2), 6)}"
    kovsteg = _kovsteg(t, kob, 2)
    lang = min(w, v) > 0
    kontroll = (f"<p><b>Check.</b> The weighted average of the two standard deviations is {_pct(snitt)}. The portfolio lies below it, "
                "as it must when the correlation is below 1.</p>" if lang else
                f"<p><b>Check.</b> The cross term is {'negative' if c2 < 0 else 'positive'}, because the short position turns the sign "
                f"of the covariance around. A short position in something that moves {'with' if t.c > 0 else 'against'} the rest "
                f"{'works as a hedge' if t.c > 0 else 'adds risk'}.</p>")
    uten2, medrho = _rot(a + b + w * v * t.c), _rot(a + b + 2 * w * v * t.rho)
    if form == "gevinst":
        gev = snitt - svar
        if gev < 0.012:
            raise Avvis("for liten gevinst")
        vis = lambda x: tall(round(100 * x, 9), 2) + " percentage points"
        feller = [
            (t.sE - svar, f"The portfolio is compared with {n.E} alone. The question asks for the distance to the weighted average "
                          "of the two."),
            (snitt - uten2, T_TO),
            (snitt - sqrt(a + b), T_UTENKOV),
            (snitt - sqrt(a + b + abs(c2)) if t.c < 0 else None, T_FORTEGN),
            (t.sE - t.sD, "These are the two standard deviations compared with each other. The mix is not in the calculation."),
            (snitt - t.sD, f"The weighted average is compared with {n.D} alone. Compare it with the risk of the mix."),
        ]
        feller = [(x, y) for x, y in feller if x is not None and x > 0.004]
        q += ("<p>How many percentage points lower is the standard deviation of the portfolio than the weighted average of the two "
              "standard deviations?</p>")
        kort = (f"<p><b>{vis(gev)}.</b> The weighted average is {_pct(snitt)}. The portfolio has {SP}² = {regn} = {tall(V, 6)}, so "
                f"{SP} = {_pct(svar)}.</p>")
        full = (HVA_RISIKO + vekter + kovsteg +
                f"<p><b>Step 3: the risk of the portfolio.</b> {VARFORMEL} = {regn} = {ledd} = {tall(V, 6)}. The root is {SP} = "
                f"{_pct(svar)}.</p>"
                f"<p><b>Step 4: compare.</b> The weighted average is {_et(w)} × {_ep(t.sD)} + {_et(v)} × {_ep(t.sE)} = {_pct(snitt)}. "
                f"The difference is {_pct(snitt)} − {_pct(svar)} = <b>{vis(gev)}</b>.</p>"
                "<p><b>What this means.</b> You gave up nothing for it. The expected return is still the weighted average. Lower "
                "correlation makes the gain larger.</p>"
                "<p><b>Remember:</b> the gain from diversification is the weighted average of the risks minus the risk of the mix.</p>")
        _stem(rund(100 * snitt, 2) - rund(100 * svar, 2), 100 * gev)
        return sporsmal(q, _alt(r, gev, vis, feller, fast=1, avst=0.0025), kort, full,
                        tall=tallsvar(skala=100, enhet="percentage points", rel=0.002, abs=0.051))

    feller = [
        (snitt if lang else None, T_SNITT),
        (uten2, T_TO),
        (medrho if kob == "korr" and lang else None, T_RHO),
        (sqrt(a + b), T_UTENKOV),
        (_rot(w * t.vD + v * t.vE + c2) if lang else None, T_VEKTKV),
        (_rot(a + b + abs(c2)) if t.c < 0 and lang else None, T_FORTEGN),
        (V, T_VARIANS),
    ]
    if not lang:
        g = abs(w) + abs(v)
        feller = [
            (sqrt(a + b + abs(c2)) if c2 < 0 else _rot(a + b - c2), "The short position is given a positive weight. Then the cross "
                                                                    "term gets the wrong sign."),
            (sqrt((w * w * t.vD + v * v * t.vE + c2) / g ** 2), "The amounts are divided by the sum of both positions. The weights "
                                                               "are measured against your own money and sum to 1."),
        ] + feller
    q += "<p>What is the standard deviation of your portfolio?</p>"
    kort = (f"<p><b>{_pct(svar)}.</b> {'' if kob == 'kov' else SDE + ' = ' + _et(t.c) + '. '}{SP}² = {regn} = {tall(V, 6)}. The root "
            f"is {_pct(svar)}.</p>")
    full = ((HVA_RISIKO if lang else HVA_SHORT) + vekter + kovsteg +
            f"<p><b>Step 3: the variance.</b> {VARFORMEL} = {regn} = {ledd} = {tall(V, 6)}.</p>"
            f"<p><b>Step 4: the root.</b> {SP} = √{tall(V, 6)} = <b>{_pct(svar)}</b>.</p>" + kontroll +
            "<p><b>Remember:</b> one square for each asset, two times the cross term, then the square root.</p>")
    return sporsmal(q, _alt(r, svar, _pct, feller, fast=1), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# marko-kovarians · fra korrelasjon til kovarians og tilbake
# ---------------------------------------------------------------------------
H_KOV = hjelp3(
    "This is about how two assets move together. Correlation and covariance say the same thing on two different scales.",
    f"σ<sub>i,j</sub> = ρ<sub>i,j</sub>σ<sub>i</sub>σ<sub>j</sub>, so ρ<sub>i,j</sub> = σ<sub>i,j</sub>/(σ<sub>i</sub>σ<sub>j</sub>). "
    "This is not on the formula sheet. In a covariance matrix the variances stand on the diagonal.",
    "<p><b>Step 1: write down both standard deviations as decimals.</b> If you are given variances, take the square roots first.</p>"
    "<p><b>Step 2: choose the direction.</b> From correlation to covariance you multiply by both standard deviations. The other way "
    "you divide by both.</p>"
    "<p><b>Step 3: given the risk of a mix?</b> Move the two squared terms to the other side of the variance formula. What is left "
    "is two times the weights times the covariance.</p>"
    "<p><b>Watch out:</b> a correlation must lie between −1 and 1. A covariance is a small number.</p>")

HVA_KOV = ("<p><b>Two scales for the same thing.</b> Covariance tells you whether two returns move together, but its size also depends on "
           "how risky the two are. Correlation divides that out and always lies between −1 and 1. The portfolio formulas on the sheet "
           "use the covariance.</p>")


@_fam("marko-kovarians", ["kov", "korr", "matrise", "negkov", "fra", "korrvar", "negkorr", "fravekt", "matrise"],
      tittel="From correlation to covariance and back", hjelp=H_KOV)
def _(r, form):
    vk = lambda x: _et(x, 0, 6)
    KOVTOL = dict(rel=0.002, abs=0.00003)
    if form in ("kov", "negkov"):
        n = _navn(r)
        t = _to(r, [-0.5, -0.4, -0.3, -0.2] if form == "negkov" else [0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7])
        if abs(t.c) < 0.004:
            raise Avvis("for liten kovarians")
        a, b = t.sD * 100, t.sE * 100
        feller = [
            (t.rho * a * b, f"The standard deviations are put in as {_et(a)} and {_et(b)}. Use decimals, so that the unit fits the rest "
                            "of the portfolio formulas."),
            (round(t.rho * t.sD, 9), f"Only the standard deviation of {n.D} is used. The covariance needs both."),
            (round(t.rho * t.vD * t.vE, 9), "The correlation is multiplied by the two variances. Use the standard deviations."),
            (round(t.rho * (a + b) / 200, 9), "The correlation is multiplied by the average of the two standard deviations. Multiply by "
                                              "both, one after the other."),
            (abs(t.c) if t.rho < 0 else None, "The minus sign is lost. A negative correlation always gives a negative covariance."),
            (round(t.rho * t.sE, 9), f"Only the standard deviation of {n.E} is used. The covariance needs both."),
        ]
        q = (f"<p>{_stor(n.D)} has a standard deviation of {_ep(t.sD)}. {_stor(n.E)} has a standard deviation of {_ep(t.sE)}. The "
             f"correlation between the two is {_et(t.rho)}.</p><p>What is the covariance between them, as a decimal number?</p>")
        kort = f"<p><b>{vk(t.c)}.</b> {_kovlinje(t)}.</p>"
        full = (HVA_KOV +
                "<p><b>Step 1: decimals.</b> " + f"{SD} = {_et(t.sD)} and {SE} = {_et(t.sE)}.</p>"
                f"<p><b>Step 2: multiply.</b> {_kovlinje(t)}.</p>"
                f"<p><b>Check.</b> Divide by both standard deviations and you should be back at the correlation: {_et(t.c)}/({_et(t.sD)} × "
                f"{_et(t.sE)}) = {_et(t.rho)}. The sign is the same as for the correlation.</p>"
                "<p><b>Where you need it.</b> Minimum variance, maximum Sharpe ratio and maximum utility on the formula sheet all use "
                f"{SDE}. Put a correlation there and every weight is wrong.</p>"
                "<p><b>Remember:</b> covariance = correlation × both standard deviations. Not on the formula sheet.</p>")
        return sporsmal(q, _alt(r, t.c, vk, feller, fast=0, forst=1, avst=0.0001), kort, full, tall=tallsvar(**KOVTOL))

    if form in ("korr", "korrvar", "negkorr"):
        n = _navn(r)
        t = _to(r, [-0.5, -0.4, -0.35, -0.3, -0.25] if form == "negkorr" else [0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6])
        if form == "korrvar":
            q = (f"<p>The variance of {n.D} is {_et(t.vD)} and the variance of {n.E} is {_et(t.vE)}. The covariance between them is "
                 f"{_et(t.c)}.</p>")
        else:
            q = (f"<p>{_stor(n.D)} has a standard deviation of {_ep(t.sD)} and {n.E} has {_ep(t.sE)}. The covariance between them is "
                 f"{_et(t.c)}.</p>")
        svar = t.rho
        feller = [
            (t.c / (t.vD * t.vE) if form == "korrvar" else None, "The covariance is divided by the two variances. Take the square roots "
                                                                 "first and divide by the standard deviations."),
            (t.c / t.vD, f"The covariance is divided by the variance of {n.D}. It should be divided by one standard deviation from each "
                         "of the two."),
            (t.c / t.vE, f"The covariance is divided by the variance of {n.E}. It should be divided by one standard deviation from each "
                         "of the two."),
            (t.c / (t.sD + t.sE), "The covariance is divided by the sum of the two standard deviations. Divide by their product."),
            (-svar if svar < 0 else None, "The minus sign is lost. A negative covariance means that the two tend to move in opposite "
                                          "directions."),
        ]
        q += "<p>What is the correlation between the two?</p>"
        start = (f"<p><b>Step 1: from variance to standard deviation.</b> {SD} = √{_et(t.vD)} = {_et(t.sD)} and {SE} = √{_et(t.vE)} = "
                 f"{_et(t.sE)}.</p>" if form == "korrvar" else
                 f"<p><b>Step 1: decimals.</b> {SD} = {_et(t.sD)} and {SE} = {_et(t.sE)}.</p>")
        brøk = f"{_et(t.c)}/({_et(t.sD)} × {_et(t.sE)})"
        kort = f"<p><b>{_s3(svar)}.</b> Divide the covariance by both standard deviations: ρ = {brøk} = {_s3(svar)}.</p>"
        full = (HVA_KOV + start +
                f"<p><b>Step 2: divide.</b> ρ = {SDE}/({SD}{SE}) = {brøk} = {_et(t.c)}/{_et(t.sD * t.sE)} = <b>{_s3(svar)}</b>.</p>"
                "<p><b>Check.</b> The number lies between −1 and 1 and has the same sign as the covariance. If you get more than 1, you "
                "have divided by something too small.</p>"
                f"<p><b>What it says.</b> The two tend to move {'in the same direction' if svar > 0 else 'in opposite directions'}, but far "
                "from perfectly. The lower the correlation, the more risk disappears when you mix them.</p>"
                "<p><b>Remember:</b> correlation = covariance divided by both standard deviations. Not on the formula sheet.</p>")
        return sporsmal(q, _alt(r, svar, _s3, feller, forst=1), kort, full, tall=tallsvar(rel=0.002, abs=0.0011))

    if form == "matrise":
        d = _tre(r)
        i, j = r.choice([(0, 1), (0, 2), (1, 2)])
        k = 3 - i - j
        navn = ["A", "B", "C"]
        c = d.C[i][j]
        svar = c / (d.s[i] * d.s[j])
        if abs(svar) < 0.08:
            raise Avvis("for liten korrelasjon")
        annet = d.C[i][k] / (d.s[i] * d.s[k])
        feller = [
            (c / (d.C[i][i] * d.C[j][j]), "The numbers on the diagonal are variances. Take their square roots before you divide."),
            (c / d.C[i][i], f"The covariance is divided by the variance of fund {navn[i]} only. Use one standard deviation from each of "
                            "the two."),
            (c / d.C[j][j], f"The covariance is divided by the variance of fund {navn[j]} only. Use one standard deviation from each of "
                            "the two."),
            (annet, f"This is the correlation between fund {navn[i]} and fund {navn[k]}. You have read the wrong cell."),
        ]
        q = ("<p>The covariance matrix of three funds, annual returns:</p>" + d.matrise() +
             f"<p>What is the correlation between fund {navn[i]} and fund {navn[j]}?</p>")
        brøk = f"{_et(c)}/({_et(d.s[i])} × {_et(d.s[j])})"
        kort = (f"<p><b>{_s3(svar)}.</b> The standard deviations are √{_et(d.C[i][i])} = {_et(d.s[i])} and √{_et(d.C[j][j])} = "
                f"{_et(d.s[j])}. ρ = {brøk} = {_s3(svar)}.</p>")
        full = (HVA_KOV +
                "<p><b>Step 1: read the matrix.</b> The diagonal holds the variances. The number where the row of one fund meets the column "
                f"of another is their covariance. For {navn[i]} and {navn[j]} it is {_et(c)}. It stands there twice.</p>"
                f"<p><b>Step 2: the standard deviations.</b> √{_et(d.C[i][i])} = {_et(d.s[i])} for fund {navn[i]} and √{_et(d.C[j][j])} = "
                f"{_et(d.s[j])} for fund {navn[j]}.</p>"
                f"<p><b>Step 3: divide.</b> ρ = {brøk} = <b>{_s3(svar)}</b>.</p>"
                "<p><b>Check.</b> The answer lies between −1 and 1, with the same sign as the covariance.</p>"
                "<p><b>Remember:</b> in a covariance matrix the diagonal is σ², not σ.</p>")
        return sporsmal(q, _alt(r, svar, _s3, feller, forst=1), kort, full, tall=tallsvar(rel=0.002, abs=0.0011))

    # Fra risikoen til en kjent blanding og tilbake til korrelasjonen.
    n = _navn(r)
    t = _to(r, [-0.4, -0.3, -0.2, 0.2, 0.3, 0.4, 0.5, 0.6])
    w = 0.5 if form == "fra" else r.choice([0.3, 0.4, 0.6, 0.7])
    v = round(1 - w, 10)
    sP = rund(100 * t.sd(w), 2) / 100
    a, b = w * w * t.vD, v * v * t.vE
    rest = sP * sP - a - b
    c = rest / (2 * w * v)
    svar = c / (t.sD * t.sE)
    snitt = w * t.sD + v * t.sE
    feller = [
        (rest / (w * v) / (t.sD * t.sE), "The 2 in the cross term is missing when the equation is solved. The pair of assets counts twice."),
        (c, "This is the covariance. The question asks for the correlation, so one step is missing."),
        (sP / snitt, "The risk of the mix is divided by the weighted average of the two standard deviations. That ratio is not a "
                     "correlation."),
        (rest / (t.sD * t.sE), "The weights are left out of the cross term. Divide by two times the product of the weights as well."),
        ((sP * sP - w * t.vD - v * t.vE) / (2 * w * v) / (t.sD * t.sE), "The weights are not squared in the first two terms."),
    ]
    feller = [(x, y) for x, y in feller if abs(x) <= 1.3]
    del_ = "half of your money in each" if w == 0.5 else f"{_ep(w)} in {n.D} and {_ep(v)} in {n.E}"
    q = (f"<p>{_stor(n.D)} has a standard deviation of {_ep(t.sD)} and {n.E} has {_ep(t.sE)}. With {del_}, the portfolio has a standard "
         f"deviation of {_pct(sP)}.</p><p>What is the correlation between the two?</p>")
    kort = (f"<p><b>{_s3(svar)}.</b> {sP * 100:.2f}% squared is {tall(sP * sP, 6)}. Subtract {tall(a, 6)} and {tall(b, 6)}: the cross term is "
            f"{tall(rest, 6)}. Divide by 2 × {_et(w)} × {_et(v)}: {SDE} = {tall(c, 6)}. Then ρ = {_s3(svar)}.</p>")
    _stem(rund(c, 6) / (t.sD * t.sE), svar, 3)
    _stem(rund(rest, 6) / (2 * w * v), c, 5)
    if rund(rund(sP * sP, 6) - rund(a, 6) - rund(b, 6), 6) != rund(rest, 6):
        raise Avvis("leddene summerer ikke")
    _siffer(svar, lambda rd: rd(rd(rd(sP * sP) - rd(a) - rd(b)) / (2 * w * v)) / rd(t.sD * t.sE), abs_=0.0021)
    full = (HVA_KOV +
            f"<p><b>Step 1: write the variance formula.</b> {n.kall}{VARFORMEL}. Everything is known except the covariance.</p>"
            f"<p><b>Step 2: the known terms.</b> {SP}² = {_et(sP)}² = {tall(sP * sP, 6)}. The first square is {_et(w)}² × {_et(t.sD)}² = "
            f"{tall(a, 6)} and the second {_et(v)}² × {_et(t.sE)}² = {tall(b, 6)}.</p>"
            f"<p><b>Step 3: what is left.</b> {tall(sP * sP, 6)} − {tall(a, 6)} − {tall(b, 6)} = {tall(rest, 6)}. This is 2{WD}{WE}{SDE}. So "
            f"{SDE} = {tall(rest, 6)}/(2 × {_et(w)} × {_et(v)}) = {tall(c, 6)}.</p>"
            f"<p><b>Step 4: the correlation.</b> ρ = {tall(c, 6)}/({_et(t.sD)} × {_et(t.sE)}) = <b>{_s3(svar)}</b>.</p>"
            f"<p><b>Check.</b> The portfolio risk of {_pct(sP)} is below the weighted average of {_pct(snitt)}. So the correlation must be "
            "below 1.</p>"
            "<p><b>Remember:</b> the risk of one known mix reveals the correlation. Isolate the cross term.</p>")
    return sporsmal(q, _alt(r, svar, _s3, feller, forst=1), kort, full, tall=tallsvar(rel=0.002, abs=0.0021))


# ---------------------------------------------------------------------------
# Tre aktiva
# ---------------------------------------------------------------------------
class Tre:
    """Tre fond A, B og C: forventet avkastning, σ og kovariansmatrise som brøker."""
    def __init__(s, E, sd, cAB, cAC, cBC, rf):
        s.E_, s.s, s.rf = E, sd, rf
        s.C = [[round(sd[0] ** 2, 8), cAB, cAC], [cAB, round(sd[1] ** 2, 8), cBC], [cAC, cBC, round(sd[2] ** 2, 8)]]

    def matrise(s):
        N = ["A", "B", "C"]
        return _tab([""] + ["Fund " + x for x in N], [["Fund " + N[i]] + [_et(s.C[i][j]) for j in range(3)] for i in range(3)])

    def liste(s):
        """Som på våreksamen: forventet avkastning, σ og de tre kovariansene."""
        rad = [["Fund " + x, _ep(s.E_[i]), _ep(s.s[i])] for i, x in enumerate("ABC")]
        return (_tab(["", "E(r)", "σ"], rad) + f"<p>Covariances: {_et(s.C[0][1])} between A and B, {_et(s.C[0][2])} between A and C, "
                f"{_et(s.C[1][2])} between B and C.</p>")

    def E(s, w):
        return sum(a * b for a, b in zip(w, s.E_))

    def V(s, w):
        return sum(w[i] * w[j] * s.C[i][j] for i in range(3) for j in range(3))

    def S(s, w):
        return (s.E(w) - s.rf) / sqrt(s.V(w))


def _tre(r):
    """Realistiske fond med pene kovarianser og en gyldig matrise."""
    E = [r.choice([4, 5, 6, 7]) / 100, r.choice([8, 9, 10]) / 100, r.choice([12, 13, 14, 15]) / 100]
    sd = [r.choice([10, 12, 14, 15]) / 100, r.choice([16, 18, 20, 22]) / 100, r.choice([25, 28, 30, 32, 35]) / 100]
    kov = [r.choice([-0.01, -0.006, -0.005, -0.004, 0.003, 0.004, 0.005, 0.006, 0.008, 0.01, 0.012, 0.015, 0.018, 0.02, 0.024, 0.025])
           for _ in range(3)]
    p = [kov[0] / (sd[0] * sd[1]), kov[1] / (sd[0] * sd[2]), kov[2] / (sd[1] * sd[2])]
    if any(not -0.4 <= x <= 0.7 for x in p):
        raise Avvis("korrelasjon utenfor det realistiske")
    if 1 + 2 * p[0] * p[1] * p[2] - p[0] ** 2 - p[1] ** 2 - p[2] ** 2 < 0.15:
        raise Avvis("nesten umulig kovariansmatrise")
    return Tre(E, sd, *kov, r.choice([1, 2, 3]) / 100)


H_TRE = hjelp3(
    "This is about the risk of a portfolio of three assets. You need every variance and every covariance, each with the right weights.",
    f"{SP}² = Σ Σ w<sub>i</sub>w<sub>j</sub>σ<sub>i,j</sub>. Written out: one term w<sub>i</sub>²σ<sub>i</sub>² for each asset and one "
    f"term 2w<sub>i</sub>w<sub>j</sub>σ<sub>i,j</sub> for each pair. {SHP} = ({EP} − {RF})/{SP}.",
    "<p><b>Step 1: three squares.</b> Square each weight and multiply it by the variance of the asset.</p>"
    "<p><b>Step 2: three pairs.</b> For each pair, take two times both weights times their covariance. Keep minus signs.</p>"
    "<p><b>Step 3: add the six terms</b> and take the square root.</p>"
    "<p><b>Step 4: if the Sharpe ratio is asked,</b> find the weighted average return, subtract the risk-free rate and divide by the "
    "standard deviation.</p>"
    "<p><b>Watch out:</b> a covariance matrix has variances on the diagonal. Do not square them again.</p>")

HVA_TRE = ("<p><b>Every pair counts.</b> With three assets the variance has nine terms: three variances and six covariances. Each pair "
           "appears twice, so by hand you need six terms. With more assets the covariances take over. That is why the way assets move "
           "together matters more than how risky each of them is.</p>")


@_fam("marko-treaktiva", ["matrise", "liste", "sharpe", "likevekt", "short", "matrise", "sharpe", "liste"],
      tittel="Risk and Sharpe ratio of three assets", hjelp=H_TRE)
def _(r, form):
    d = _tre(r)
    N = "ABC"
    if form == "likevekt":
        w = [1 / 3] * 3
    elif form == "short":
        w = r.choice([[-0.2, 0.7, 0.5], [-0.2, 0.8, 0.4], [-0.1, 0.6, 0.5], [-0.3, 0.8, 0.5], [0.6, -0.2, 0.6]])
    else:
        w = r.choice([[0.5, 0.3, 0.2], [0.4, 0.4, 0.2], [0.6, 0.3, 0.1], [0.3, 0.5, 0.2], [0.2, 0.5, 0.3], [0.25, 0.5, 0.25],
                      [0.3, 0.4, 0.3], [0.2, 0.4, 0.4], [0.5, 0.25, 0.25]])
    kv = [w[i] * w[i] * d.C[i][i] for i in range(3)]
    par = [(i, j, 2 * w[i] * w[j] * d.C[i][j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    V = d.V(w)
    sP = sqrt(V)
    P = sum(x for _, _, x in par)
    snitt = sum(abs(a) * b for a, b in zip(w, d.s)) if min(w) > 0 else None
    fortegn = sum(abs(x) for _, _, x in par) if min(w) > 0 and P < sum(abs(x) for _, _, x in par) - 1e-9 else None
    ledd = [rund(x, 6) for x in kv] + [rund(x, 6) for _, _, x in par]
    if form != "likevekt" and rund(sum(ledd), 6) != rund(V, 6):
        raise Avvis("leddene summerer ikke")
    _stem(100 * sqrt(rund(V, 6)), 100 * sP)

    def sPr(rd):
        return rd(sqrt(rd(sum(rd(x) for x in kv) + sum(rd(x) for _, _, x in par))))
    if form != "sharpe":
        _siffer(sP, sPr, abs_=0.0005)

    fV = [
        (snitt ** 2 if snitt else None, "The three standard deviations are averaged with the weights. That is only right when all "
                                        "correlations are 1."),
        (sum(kv), "Only the three variances are used. The covariances between the funds are left out."),
        (sum(kv) + P / 2, "Each covariance is counted once. Every pair stands twice in the matrix, so it needs a 2."),
        (sum(a * d.C[i][i] for i, a in enumerate(w)) + P if min(w) > 0 else None, "The weights are not squared for the three variances."),
        (sum(kv) + fortegn if fortegn else None, "A minus sign is lost. A negative covariance lowers the risk of the portfolio."),
    ]
    if min(w) < 0:
        fV.insert(0, (sum(kv) + sum(2 * abs(w[i] * w[j]) * d.C[i][j] for i, j, _ in par),
                      "The short position is given a positive weight. Its cross terms then get the wrong sign."))
    vekt = ("one third in each fund" if form == "likevekt" else
            _og([f"{_ep(a) if a > 0 else MINUS + _ep(-a)} in {N[i]}" for i, a in enumerate(w)]))
    data = "<p>The covariance matrix of three funds, annual returns:</p>" + d.matrise() if form in ("matrise", "likevekt") else (
        "<p>Annual data for three funds:</p>" + d.liste())
    hold = (f"<p>You hold {vekt}{', so you are short ' + N[[a < 0 for a in w].index(True)] if min(w) < 0 else ''}.</p>")
    rader = ([[f"{N[i]}, squared", f"{_m(w[i])}² × {_et(d.C[i][i])}", tall(kv[i], 6)] for i in range(3)]
             + [[f"{N[i]} with {N[j]}, twice", f"2 × {_m(w[i])} × {_m(w[j])} × {_m(d.C[i][j])}", tall(x, 6)] for i, j, x in par]
             + [["<b>Variance</b>", "", f"<b>{tall(V, 6)}</b>"]])
    if form == "likevekt":
        ni = sum(d.C[i][j] for i in range(3) for j in range(3))
        svar = sP
        diag, utenfor = sum(d.C[i][i] for i in range(3)), ni - sum(d.C[i][i] for i in range(3))
        feller = [(sqrt(x), y) for x, y in fV if x is not None and x > 0]
        feller += [(V, T_VARIANS), (sqrt(ni / 3), "The nine numbers are divided by three. Each weight is one third, so two weights multiplied "
                                                 "give one ninth.")]
        q = data + hold + "<p>What is the standard deviation of the portfolio?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> With equal weights the variance is the sum of all nine numbers in the matrix divided by nine: "
                f"{_et(ni)}/9 = {tall(V, 6)}. The root is {_pct(svar)}.</p>")
        full = (HVA_TRE +
                "<p><b>Step 1: use the equal weights.</b> Every term in the double sum has w<sub>i</sub>w<sub>j</sub> = 1/3 × 1/3 = 1/9. So "
                "you can add all nine numbers in the matrix first and divide by nine at the end.</p>"
                f"<p><b>Step 2: add the matrix.</b> The diagonal gives {_et(diag)}. The numbers outside the diagonal give {_et(utenfor)}, "
                f"with every pair counted twice. Together {_et(ni)}.</p>"
                f"<p><b>Step 3: divide and take the root.</b> {_et(ni)}/9 = {tall(V, 6)} and √{tall(V, 6)} = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>Check.</b> The average of the three standard deviations is {_pct(sum(d.s) / 3)}. The portfolio must be below it.</p>"
                "<p><b>Remember:</b> with n equal weights the variance is the average of all the n² numbers in the covariance matrix.</p>")
        _stem(100 * sqrt(rund(V, 6)), 100 * svar)
        return sporsmal(q, _alt(r, svar, _pct, feller, forst=1), kort, full, tall=tallsvar(**PST))

    regnet = ("<p><b>Step 1: six terms.</b> One square for each fund and one double product for each pair.</p>"
              + _tab(["Term", "Calculation", "Value"], rader))
    if form == "sharpe":
        E = d.E(w)
        svar = (E - d.rf) / sP
        if not 0.25 <= svar <= 0.7:
            raise Avvis("urealistisk Sharpe-rate")
        _siffer(svar, lambda rd: (rd(E) - d.rf) / sPr(rd), abs_=0.002)
        feller = [(E / sP, "The risk-free rate is not subtracted. The Sharpe ratio uses the return above the risk-free rate."),
                  (sum(a * (e - d.rf) / s for a, e, s in zip(w, d.E_, d.s)), "The three Sharpe ratios are averaged with the weights. "
                                                                            "The gain from diversification disappears then.")]
        feller += [((E - d.rf) / sqrt(x), y) for x, y in fV if x is not None and x > 0]
        q = (data + f"<p>The risk-free rate is {_ep(d.rf)}. A colleague suggests a portfolio with {vekt}.</p>"
             "<p>What is the Sharpe ratio of this portfolio?</p>")
        eregn = " + ".join(f"{_et(a)} × {_ep(e)}" for a, e in zip(w, d.E_))
        _stem((rund(100 * E, 3) - 100 * d.rf) / rund(100 * sP, 2), svar, 3)
        kort = (f"<p><b>{_s3(svar)}.</b> {EP} = {eregn} = {_ep(E, 0, 3)}. The variance is {tall(V, 6)}, so {SP} = {_pct(sP)}. {SHP} = "
                f"({_ep(E, 0, 3)} − {_ep(d.rf)})/{_pct(sP)}.</p>")
        full = (HVA_TRE + regnet +
                f"<p><b>Step 2: the root.</b> {SP} = √{tall(V, 6)} = {_pct(sP)}.</p>"
                f"<p><b>Step 3: the expected return.</b> {eregn} = {_ep(E, 0, 3)}.</p>"
                f"<p><b>Step 4: the Sharpe ratio.</b> {SHP} = ({_ep(E, 0, 3)} − {_ep(d.rf)})/{_pct(sP)} = <b>{_s3(svar)}</b>.</p>"
                f"<p><b>Check.</b> The three funds alone have {_og([_s3((e - d.rf) / s) for e, s in zip(d.E_, d.s)])}. A good mix beats the "
                f"best of them. This one {'does' if svar > max((e - d.rf) / s for e, s in zip(d.E_, d.s)) else 'does not'}.</p>"
                "<p><b>Remember:</b> six terms, one root, then excess return divided by risk.</p>")
        return sporsmal(q, _alt(r, svar, _s3, feller, forst=1, avst=0.0045), kort, full, tall=tallsvar(**SH))

    svar = sP
    feller = [(sqrt(x), y) for x, y in fV if x is not None and x > 0] + [(V, T_VARIANS)]
    q = data + hold + "<p>What is the standard deviation of the portfolio?</p>"
    kort = (f"<p><b>{_pct(svar)}.</b> Three squares give {tall(sum(kv), 6)} and three pairs, counted twice, give {tall(P, 6)}. The variance "
            f"is {tall(V, 6)} and the root is {_pct(svar)}.</p>")
    if rund(rund(sum(kv), 6) + rund(P, 6), 6) != rund(V, 6):
        raise Avvis("summen stemmer ikke")
    full = (HVA_TRE + regnet +
            f"<p><b>Step 2: the root.</b> {SP} = √{tall(V, 6)} = <b>{_pct(svar)}</b>.</p>"
            + (f"<p><b>Check.</b> The weighted average of the standard deviations is {_pct(snitt)}. The portfolio must be below it.</p>" if snitt
               else "<p><b>Check.</b> The square of the short position is positive. Only the terms where it is paired with another fund change "
                    "sign.</p>") +
            "<p><b>Remember:</b> one square for each fund, one double product for each pair, then the root.</p>")
    return sporsmal(q, _alt(r, svar, _pct, feller, forst=1), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# marko-minvar · minste varians med to aktiva
# ---------------------------------------------------------------------------
H_MINVAR = hjelp3(
    "This is about the minimum variance portfolio: the mix of two risky assets with the lowest possible risk. Expected returns play no "
    "part in the weights.",
    f"{WD} = ({SE}² − {SDE})/({SD}² + {SE}² − 2{SDE}). It is on the formula sheet. The covariance is {SDE} = ρ{SD}{SE}. That one is not on "
    "the sheet.",
    "<p><b>Step 1: find the covariance</b> if you are given the correlation.</p>"
    "<p><b>Step 2: put three numbers in the formula:</b> two variances and one covariance. The numerator has the variance of the "
    "<i>other</i> asset.</p>"
    "<p><b>Step 3: the rest</b> goes in the other asset. A weight above 100% means that you sell the other one short.</p>"
    "<p><b>Step 4: if risk, return or the Sharpe ratio is asked,</b> put the weights into the usual portfolio formulas.</p>"
    "<p><b>Watch out:</b> the safest asset alone is not the safest portfolio. A little of the other one usually lowers the risk.</p>")

HVA_MINVAR = ("<p><b>What you are looking for.</b> Start with everything in the safest asset and move a little to the other one. The two do "
              "not always fall together, so the risk drops at first. After a while the higher risk of the second asset takes over. The "
              "minimum variance portfolio is the turning point.</p>")


def _mvpregn(t, w):
    """Brøken i formelen med tall, for vekten i D."""
    return (f"({_et(t.vE)} − {_m(t.c)})/({_et(t.vD)} + {_et(t.vE)} − 2 × {_m(t.c)})")


def _mvpregnE(t):
    return (f"({_et(t.vD)} − {_m(t.c)})/({_et(t.vD)} + {_et(t.vE)} − 2 × {_m(t.c)})")


@_fam("marko-minvar", ["korr", "sigma", "kov", "flytt", "sharpe", "short", "kroner", "sigma", "neg"],
      tittel="Minimum variance portfolio of two assets", hjelp=H_MINVAR)
def _(r, form):
    n = _navn(r)
    if form == "short":
        t = _to(r, [0.7, 0.75, 0.8, 0.85, 0.9], sD=(14, 15, 16, 18), sE=(22, 24, 25, 28))
    elif form == "neg":
        t = _to(r, [-0.5, -0.4, -0.3, -0.2])
    else:
        t = _to(r, [-0.3, -0.2, -0.1, 0.1, 0.2, 0.3, 0.4])
    kob = "kov" if form in ("kov", "short") else "korr"
    w = t.mvp()
    v = 1 - w
    N = t.vD + t.vE - 2 * t.c
    if form == "short":
        if not 1.04 <= w <= 1.45:
            raise Avvis("shortposisjonen er for liten eller for stor")
    elif not 0.55 <= w <= 0.95:
        raise Avvis("uinteressant vekt")
    if form == "sigma":
        _siffer(t.sd(w), lambda rd: _Avr(t, kob, rd).sd(_Avr(t, kob, rd).mvp()), abs_=0.0005)
    elif form == "sharpe":
        _siffer(t.S(w), lambda rd: _Avr(t, kob, rd).S(_Avr(t, kob, rd).mvp()), abs_=0.002)
    elif form == "flytt":
        _siffer(v, lambda rd: 1 - _Avr(t, kob, rd).mvp(), abs_=0.0005)
    else:
        _siffer(w, lambda rd: _Avr(t, kob, rd).mvp(), abs_=0.0005)
    teller, nevner = _et(t.vE - t.c), _et(N)
    data = _data(r, n, t, kob, rf=form == "sharpe")
    step1 = n.kall and f"<p>{n.kall.strip()}</p>"
    vektsteg = (step1 + _kovsteg(t, kob) +
                f"<p><b>Step 2: the formula.</b> {WD} = ({SE}² − {SDE})/({SD}² + {SE}² − 2{SDE}) = {_mvpregn(t, w)} = {teller}/{nevner} = "
                f"{_pct(w)}.</p>")
    # Feller for vekten i D.
    f = [
        (v, f"This is the weight in {n.E}. The numerator uses the variance of the other asset, not the asset you look for."),
        (t.vE / (t.vD + t.vE), T_UTENKOV),
        ((t.vE - t.rho) / (t.vD + t.vE - 2 * t.rho) if kob == "korr" else None, T_RHO),
        ((t.vE - t.c) / (t.vD + t.vE + 2 * t.c), "The covariance is added in the denominator. It should be subtracted twice."),
        ((t.vE - t.c) / (t.vD + t.vE - t.c), "The covariance is subtracted only once in the denominator. It should be subtracted twice."),
        (t.sE / (t.sD + t.sE), "The weights follow the standard deviations and not the variances. That is only right when the correlation "
                               "is −1."),
        ((t.vE - abs(t.c)) / (t.vD + t.vE - 2 * abs(t.c)) if t.c < 0 else None, "The minus sign of the covariance is lost. Subtracting a "
                                                                              "negative number means adding."),
    ]
    f = [(x, y) for x, y in f if x is not None and 0 < x < 1.8]

    if form in ("korr", "kov", "neg"):
        q = data + f"<p>How much of your money do you put in {n.D} to get the lowest possible standard deviation?</p>"
        kort = (f"<p><b>{_pct(w)}.</b> The weight in {n.D} is {_mvpregn(t, w)} = {teller}/{nevner} = {_pct(w)}. The rest, {_pct(v)}, goes in "
                f"{n.E}.</p>")
        full = (HVA_MINVAR + vektsteg +
                f"<p><b>Step 3: the rest.</b> {WE} = 1 − {_pct(w)} = {_pct(v)}.</p>"
                f"<p><b>Check.</b> The mix has {SP} = {_pct(t.sd(w))}. {_stor(n.D)} alone has {_ep(t.sD)}. The mix is safer, even though part of "
                f"it is in the riskier {n.slag}.</p>"
                "<p><b>Note what is missing.</b> The expected returns are given, but you do not need them. They come back when you look for the "
                "highest Sharpe ratio.</p>"
                "<p><b>Remember:</b> variance of the other minus the covariance, divided by both variances minus two covariances.</p>")
        return sporsmal(q, _alt(r, w, _pct, f, fast=1), kort, full, tall=tallsvar(**PST))

    if form == "flytt":
        q = (data + f"<p>Your aunt wants as little risk as possible. She has put all her money in {n.D}, because it has the lowest standard "
             f"deviation. How much of her money should she move to {n.E} to get the lowest possible risk?</p>")
        f2 = [(1 - x, y) for x, y in f[1:]]
        f2 = [(w, f"This is what she should keep in {n.D}. The question asks for the part she should move."),
              (0.0, f"This says that she is already safest with everything in {n.D}. But the correlation is low enough for a little of the other "
                    f"{n.slag} to lower the risk.")] + f2
        kort = (f"<p><b>{_pct(v)}.</b> The minimum variance weight in {n.D} is {_mvpregn(t, w)} = {_pct(w)}. She should move the rest, "
                f"{_pct(v)}. The standard deviation falls from {_ep(t.sD)} to {_pct(t.sd(w))}.</p>")
        full = (HVA_MINVAR + vektsteg +
                f"<p><b>Step 3: what she should move.</b> {WE} = 1 − {_pct(w)} = <b>{_pct(v)}</b>.</p>"
                f"<p><b>Check.</b> The variance becomes {tall(t.V(w), 6)}, so {SP} = {_pct(t.sd(w))}. That is lower than {_ep(t.sD)}. She also gets "
                f"a higher expected return: {_pct(t.E(w))} against {_ep(t.ED)}.</p>"
                f"<p><b>When would she be right?</b> Only when the correlation is at least {SD}/{SE} = {_et(t.sD)}/{_et(t.sE)} = "
                f"{_s3(t.sD / t.sE)}. Then the other {n.slag} follows hers so closely that it only adds risk.</p>"
                "<p><b>Remember:</b> the safest single asset is almost never the safest portfolio.</p>")
        return sporsmal(q, _alt(r, v, _pct, f2, fast=1, forst=1), kort, full, tall=tallsvar(**PST))

    if form == "short":
        q = data + (f"<p>Short sales are allowed. How much of your wealth do you put in {n.D} to get the lowest possible standard "
                    "deviation?</p>")
        f2 = [(1.0, f"This stops at 100%. Short sales are allowed, so you can go further by selling {n.E} short."),
              (f[0][0] if f and f[0][0] == v else None, "")]
        f2 = [f2[0]] + [(x, y) for x, y in f if abs(x - v) > 1e-9]
        kort = (f"<p><b>{_pct(w)}.</b> {_mvpregn(t, w)} = {teller}/{nevner} = {_pct(w)}. That is more than all your money, so you sell "
                f"{n.E} short for {_pct(w - 1)} of your wealth.</p>")
        full = ("<p><b>What you are looking for.</b> The minimum variance portfolio is the mix with the lowest risk. Here the two move closely "
                f"together. A little of {n.E} then adds more risk than it removes. The answer is to go the other way and hold a negative "
                "amount.</p>" + vektsteg +
                f"<p><b>Step 3: the rest.</b> {WE} = 1 − {_pct(w)} = {_pct(v)}. The minus sign means a short position.</p>"
                f"<p><b>Check.</b> The mix has {SP} = {_pct(t.sd(w))} against {_ep(t.sD)} for {n.D} alone. The short position works as a "
                "hedge: when both fall, you gain on what you sold.</p>"
                f"<p><b>How to see it at once.</b> The weight passes 100% when the covariance is larger than the smallest variance. Here "
                f"{_et(t.c)} is larger than {_et(t.vD)}.</p>"
                "<p><b>Remember:</b> a weight above 100% is not a mistake. It means that the other asset is sold short.</p>")
        return sporsmal(q, _alt(r, w, _pct, f2, fast=1), kort, full, tall=tallsvar(**PST))

    if form == "kroner":
        W = r.choice([300_000, 400_000, 500_000, 600_000, 800_000, 1_200_000, 1_500_000])
        q = (data + f"<p>You have {_nok(W)} and want the lowest possible risk. How much do you put in {n.D}?</p>")
        f2 = [(x * W, y.replace("This is the weight in", "This is the amount for")) for x, y in f]
        kort = (f"<p><b>{_nok(w * W)}.</b> The minimum variance weight is {_mvpregn(t, w)} = {_pct(w)}. Multiply by {_nok(W)}.</p>")
        full = (HVA_MINVAR + vektsteg +
                f"<p><b>Step 3: the amount.</b> {_pct(w)} of {_nok(W)} is <b>{_nok(w * W)}</b>. The rest, {_nok(v * W)}, goes in {n.E}.</p>"
                f"<p><b>Check.</b> The standard deviation is {_pct(t.sd(w))}. That is lower than the {_ep(t.sD)} you get with everything in "
                f"{n.D}.</p>"
                "<p><b>Remember:</b> the formula gives a weight. Multiply by your wealth at the end.</p>")
        if rund(w * W) + rund(v * W) != W:
            raise Avvis("beløpene summerer ikke")
        return sporsmal(q, _alt(r, w * W, _nok, f2, fast=1, avst=1), kort, full,
                        tall=tallsvar(enhet="NOK", rel=0.002, abs=0.00055 * W))

    V = t.V(w)
    sP = sqrt(V)
    if form == "sigma":
        snitt = w * t.sD + v * t.sE
        q = data + "<p>What is the lowest standard deviation you can get by mixing the two?</p>"
        f2 = [
            (t.sD, f"This is the risk of {n.D} alone. A mix can be safer than the safest of the two."),
            (snitt, "The weights are right, but the two standard deviations are averaged. That is only right when the correlation is 1."),
            (_rot(w * w * t.vD + v * v * t.vE), "The weights are right, but the covariance term is left out of the variance."),
            (V, T_VARIANS),
            (t.sd(0.5), "This is the risk of an equal split. The formula for the minimum variance portfolio gives other weights."),
            (t.sd(v), "The two weights are swapped. Most of the money belongs in the safer of the two."),
        ]
        ledd = [rund(w * w * t.vD, 6), rund(v * v * t.vE, 6), rund(2 * w * v * t.c, 6)]
        if rund(sum(ledd), 6) != rund(V, 6) or t.sD - sP < 0.004:
            raise Avvis("leddene summerer ikke")
        _stem(100 * sqrt(rund(V, 6)), 100 * sP)
        regn = f"{_et(rund(w, 4))}² × {_et(t.sD)}² + {_et(rund(v, 4))}² × {_et(t.sE)}² + 2 × {_et(rund(w, 4))} × {_et(rund(v, 4))} × {_m(t.c)}"
        kort = (f"<p><b>{_pct(sP)}.</b> The minimum variance weights are {_pct(w)} in {n.D} and {_pct(v)} in {n.E}. They give a variance of "
                f"{tall(V, 6)}. The root is {_pct(sP)}.</p>")
        full = (HVA_MINVAR + vektsteg +
                f"<p><b>Step 3: the variance of this mix.</b> {VARFORMEL} = {regn} = {tall(ledd[0], 6)} + {tall(ledd[1], 6)} "
                f"{'+' if ledd[2] >= 0 else MINUS} {tall(abs(ledd[2]), 6)} = {tall(V, 6)}.</p>"
                f"<p><b>Step 4: the root.</b> {SP} = √{tall(V, 6)} = <b>{_pct(sP)}</b>.</p>"
                f"<p><b>Check.</b> The answer must be lower than {_ep(t.sD)}, the risk of the safest of the two. It is.</p>"
                "<p><b>Remember:</b> weights first, then the usual variance formula with these weights.</p>")
        return sporsmal(q, _alt(r, sP, _pct, f2, fast=1), kort, full, tall=tallsvar(**PST))

    # Sharpe-raten til porteføljen med minste varians.
    E = t.E(w)
    S = (E - t.rf) / sP
    if not 0.12 <= S <= 0.8:
        raise Avvis("urealistisk Sharpe-rate")
    _stem((rund(100 * E, 2) - 100 * t.rf) / rund(100 * sP, 2), S, 3)
    q = data + "<p>What is the Sharpe ratio of the minimum variance portfolio?</p>"
    f2 = [
        (E / sP, "The risk-free rate is not subtracted. The Sharpe ratio uses the return above the risk-free rate."),
        (t.SD, f"This is the Sharpe ratio of {n.D} alone. The minimum variance portfolio also holds {n.E}."),
        (t.S(t.tang()), "This is the highest Sharpe ratio you can reach with the two. The minimum variance portfolio has other weights."),
        (w * t.SD + v * t.SE, "The two Sharpe ratios are averaged with the weights. The gain from diversification disappears then."),
        ((E - t.rf) / (w * t.sD + v * t.sE), "The standard deviations are averaged. That is only right when the correlation is 1."),
        (t.S(v), "The two weights are swapped. Most of the money belongs in the safer of the two."),
    ]
    kort = (f"<p><b>{_s3(S)}.</b> The weights are {_pct(w)} and {_pct(v)}. They give {EP} = {_pct(E)} and {SP} = {_pct(sP)}. So {SHP} = "
            f"({_pct(E)} − {_ep(t.rf)})/{_pct(sP)} = {_s3(S)}.</p>")
    full = (HVA_MINVAR + vektsteg +
            f"<p><b>Step 3: return and risk.</b> {EP} = {_pct(w)} × {_ep(t.ED)} + {_pct(v)} × {_ep(t.EE)} = {_pct(E)}. The variance formula "
            f"gives {tall(V, 6)}, so {SP} = {_pct(sP)}.</p>"
            f"<p><b>Step 4: the Sharpe ratio.</b> {SHP} = ({EP} − {RF})/{SP} = ({_pct(E)} − {_ep(t.rf)})/{_pct(sP)} = <b>{_s3(S)}</b>.</p>"
            f"<p><b>Check.</b> The best mix of the two has a Sharpe ratio of {_s3(t.S(t.tang()))}. The lowest risk does not give the best "
            "trade-off, because the weights here ignore expected returns.</p>"
            "<p><b>Remember:</b> weights, then return and risk, then the ratio. The exam often asks for all of them in a row.</p>")
    return sporsmal(q, _alt(r, S, _s3, f2, fast=1, avst=0.0045), kort, full, tall=tallsvar(**SH))


# ---------------------------------------------------------------------------
# marko-tangent · tangentporteføljen med to aktiva
# ---------------------------------------------------------------------------
H_TANG = hjelp3(
    "This is about the tangent portfolio: the mix of risky assets with the highest Sharpe ratio. Everybody who can use the risk-free rate "
    "should hold their risky money in this mix.",
    f"{WD} = [({ED} − {RF}){SE}² − ({EE} − {RF}){SDE}] / [({ED} − {RF}){SE}² + ({EE} − {RF}){SD}² − ({ED} − {RF} + {EE} − "
    f"{RF}){SDE}]. It is on the formula sheet.",
    "<p><b>Step 1: subtract the risk-free rate</b> from both expected returns. These two risk premiums are all you use from the returns.</p>"
    "<p><b>Step 2: find the covariance</b> if you are given the correlation.</p>"
    "<p><b>Step 3: the numerator.</b> Own premium times the variance of the other, minus the premium of the other times the "
    "covariance.</p>"
    "<p><b>Step 4: the denominator.</b> Each premium times the variance of the other, minus the sum of the premiums times the "
    "covariance.</p>"
    "<p><b>Watch out:</b> risk aversion plays no part here. It decides how much you put in the tangent portfolio, not what is in it.</p>")

HVA_TANG = ("<p><b>What the tangent portfolio is.</b> Of all mixes of the two, it has the highest Sharpe ratio: the most return above the "
            "risk-free rate for each unit of risk. Draw the line from the risk-free rate through it. It just touches the frontier. That is "
            "where the name comes from.</p>")


def _tangsteg(t, nr=2):
    """Utregningen av tangentvekten i D, med premier, teller og nevner."""
    a, b, c = t.RD * t.vE, t.RE * t.c, t.RE * t.vD
    T, N = a - b, a + c - (t.RD + t.RE) * t.c
    w = T / N
    s = lambda x: tall(x, 6)
    if t.c == 0:
        _stem(100 * rund(T, 6) / rund(N, 6), 100 * w)
        return (f"<p><b>Step {nr}: the numerator.</b> The covariance term is zero, so only one product is left: {_et(t.RD)} × {_et(t.vE)} = "
                f"{s(T)}.</p>"
                f"<p><b>Step {nr + 1}: the denominator.</b> {_et(t.RD)} × {_et(t.vE)} + {_et(t.RE)} × {_et(t.vD)} = {s(a)} + {s(c)} = "
                f"{s(N)}.</p>")
    if rund(rund(a, 6) - rund(b, 6), 6) != rund(T, 6) or rund(rund(a, 6) + rund(c, 6) - rund((t.RD + t.RE) * t.c, 6), 6) != rund(N, 6):
        raise Avvis("leddene summerer ikke")
    _stem(100 * rund(T, 6) / rund(N, 6), 100 * w)
    return (f"<p><b>Step {nr}: the numerator.</b> {_et(t.RD)} × {_et(t.vE)} − {_et(t.RE)} × {_m(t.c)} = {s(a)} {'−' if b >= 0 else '+'} "
            f"{s(abs(b))} = {s(T)}.</p>"
            f"<p><b>Step {nr + 1}: the denominator.</b> {_et(t.RD)} × {_et(t.vE)} + {_et(t.RE)} × {_et(t.vD)} − ({_et(t.RD)} + {_et(t.RE)}) × "
            f"{_m(t.c)} = {s(a)} + {s(c)} {'−' if t.c >= 0 else '+'} {s(abs((t.RD + t.RE) * t.c))} = {s(N)}.</p>")


def _tangkort(t):
    a, b, c = t.RD * t.vE, t.RE * t.c, t.RE * t.vD
    return f"{tall(a - b, 6)}/{tall(a + c - (t.RD + t.RE) * t.c, 6)}"


def _tangfeller(t, n, kob, premier=False):
    """Feller for tangentvekten i D."""
    def tw(RD, RE, c, vD=t.vD, vE=t.vE):
        nv = RD * vE + RE * vD - (RD + RE) * c
        return (RD * vE - RE * c) / nv if abs(nv) > 1e-9 else None
    f = [
        (tw(t.ED, t.EE, t.c) if not premier else tw(t.RD - t.rf, t.RE - t.rf, t.c),
         "The risk-free rate is not subtracted from the expected returns. The formula uses the return above the risk-free rate." if not premier
         else "The risk-free rate is subtracted once more. The numbers in the question are already risk premiums."),
        (t.mvp(), "This is the weight with the lowest risk. It ignores the expected returns, so it does not give the highest Sharpe ratio."),
        (1 - t.tang(), f"This is the weight in {n.E}. In the numerator you start with the premium of the asset you look for."),
        (tw(t.RD, t.RE, t.rho) if kob == "korr" else None, T_RHO),
        (tw(t.RD, t.RE, 0.0) if abs(t.c) > 1e-9 else None, T_UTENKOV),
        (tw(t.RD, t.RE, -t.c) if t.c < 0 else None, "The minus sign of the covariance is lost. Subtracting a negative number means adding."),
        ((t.RD * t.vE - t.RE * t.c) / (t.RD * t.vE + t.RE * t.vD - t.RD * t.c) if t.c else None,
         "The last term in the denominator uses one premium only. It should be the sum of both premiums times the covariance."),
        (t.SD / (t.SD + t.SE), "The weights follow the Sharpe ratios of the two. The formula also needs their risks and how they move together."),
        (t.RD / (t.RD + t.RE), "The weights follow the risk premiums. The risk of the two and their covariance must count as well."),
    ]
    return [(x, y) for x, y in f if x is not None and 0 < x < 1.6]


@_fam("marko-tangent", ["korr", "sharpe", "kov", "premie", "risiko", "neg", "kroner", "sharpe", "null", "vektE"],
      tittel="Tangent portfolio of two assets", hjelp=H_TANG)
def _(r, form):
    n = _navn(r)
    rho = {"neg": [-0.4, -0.3, -0.2, -0.1], "null": [0.0]}.get(form, [-0.2, -0.1, 0.1, 0.2, 0.3, 0.4])
    kob = {"kov": "kov", "kroner": "kov", "premie": r.choice(["korr", "kov"]), "vektE": "kov"}.get(form, "korr")
    t = _to(r, rho)
    w = t.tang()
    v = 1 - w
    if not 0.12 <= w <= 0.85:
        raise Avvis("uinteressant vekt")
    if form == "risiko":
        _siffer(t.sd(w), lambda rd: _Avr(t, kob, rd).sd(_Avr(t, kob, rd).tang()), abs_=0.0005)
    elif form == "sharpe":
        _siffer(t.S(w), lambda rd: _Avr(t, kob, rd).S(_Avr(t, kob, rd).tang()), abs_=0.002)
    elif form == "vektE":
        _siffer(v, lambda rd: 1 - _Avr(t, kob, rd).tang(), abs_=0.0005)
    else:
        _siffer(w, lambda rd: _Avr(t, kob, rd).tang(), abs_=0.0005)
    premier = form == "premie"
    if premier:
        data = (_tab([_stor(n.slag), "Risk premium", "Standard deviation"],
                     [[_stor(n.D), _ep(t.RD), _ep(t.sD)], [_stor(n.E), _ep(t.RE), _ep(t.sE)]])
                + (f"<p>The correlation between the two is {_et(t.rho)}." if kob == "korr" else f"<p>The covariance between the two is "
                                                                                           f"{_et(t.c)}.")
                + f" The risk-free rate is {_ep(t.rf)}.</p>")
    elif form == "null":
        data = _data(r, n, t, "korr").replace("The correlation between the two is 0.", "The two are uncorrelated.")
    else:
        data = _data(r, n, t, kob)
    feller = _tangfeller(t, n, kob, premier)
    if form == "null":
        kov1 = f"<p><b>Step 1: the inputs.</b> {n.kall}Uncorrelated means that the covariance is 0. "
    elif kob == "korr":
        kov1 = f"<p><b>Step 1: the inputs.</b> {n.kall}{_kovlinje(t)}. "
    else:
        kov1 = f"<p><b>Step 1: the inputs.</b> {n.kall}The covariance is given: {SDE} = {_et(t.c)}. "
    kov1 += ("The risk premiums are given, so nothing is subtracted from them. " if premier else
             f"The risk premiums are {_ep(t.ED)} − {_ep(t.rf)} = {_ep(t.RD)} and {_ep(t.EE)} − {_ep(t.rf)} = {_ep(t.RE)}. ")
    kov1 += f"The variances are {_et(t.vD)} and {_et(t.vE)}.</p>"
    steg = kov1 + _tangsteg(t)
    huskt = ("<p><b>Remember:</b> own premium times the other variance, minus the other premium times the covariance. Then divide by the "
             "denominator.</p>")

    if form in ("korr", "kov", "premie", "neg", "null", "vektE"):
        ny = form == "vektE"
        mål = n.E if ny else n.D
        svar = v if ny else w
        q = data + r.choice([f"<p>What is the weight of {mål} in the portfolio of the two with the highest Sharpe ratio?</p>",
                             f"<p>You mix the two to get the highest possible Sharpe ratio. How much of this mix is {mål}?</p>"])
        if ny:
            f2 = [(1 - x, y) for x, y in feller]
            f2 = [(x, y.replace(f"This is the weight in {n.E}. In the numerator you start with the premium of the asset you look for.",
                                f"This is the weight in {n.D}. The weight in {n.E} is the rest.")) for x, y in f2 if x > 0]
        else:
            f2 = feller
        kort = (f"<p><b>{_pct(svar)}.</b> The premiums are {_ep(t.RD)} and {_ep(t.RE)}. The formula gives {_tangkort(t)} = {_pct(w)} in {n.D} "
                f"and {_pct(v)} in {n.E}.</p>")
        full = (HVA_TANG + steg +
                f"<p><b>Step 4: divide.</b> {WD} = {_tangkort(t)} = {'<b>' if not ny else ''}{_pct(w)}{'</b>' if not ny else ''} and {WE} = 1 − "
                f"{_pct(w)} = {'<b>' if ny else ''}{_pct(v)}{'</b>' if ny else ''}.</p>"
                f"<p><b>Check.</b> The Sharpe ratio of the mix is {_s3(t.S(w))}. Alone, {n.D} has {_s3(t.SD)} and {n.E} has {_s3(t.SE)}. The mix must "
                "beat both. If it does not, something went wrong on the way.</p>"
                + (f"<p><b>Against lowest risk.</b> The minimum variance portfolio has {_pct(t.mvp())} in {n.D}. The tangent portfolio moves "
                   f"towards {n.E if t.mvp() > w else n.D}, because the extra return is worth the extra risk.</p>"
                   if abs(t.mvp() - w) > 0.02 else "") + huskt)
        return sporsmal(q, _alt(r, svar, _pct, f2, forst=2), kort, full, tall=tallsvar(**PST))

    if form == "kroner":
        W = r.choice([400_000, 500_000, 600_000, 800_000, 1_000_000, 1_500_000])
        if rund(w * W) + rund(v * W) != W:
            raise Avvis("beløpene summerer ikke")
        q = (data + f"<p>You will put {_nok(W)} in these two and nothing else risky. How much goes in {n.D} if you want the highest Sharpe "
             "ratio?</p>")
        f2 = [(x * W, y.replace("This is the weight in", "This is the amount for")) for x, y in feller]
        kort = (f"<p><b>{_nok(w * W)}.</b> The tangent weight in {n.D} is {_tangkort(t)} = {_pct(w)}. Multiply by {_nok(W)}.</p>")
        full = (HVA_TANG + steg +
                f"<p><b>Step 4: divide and multiply.</b> {WD} = {_tangkort(t)} = {_pct(w)}. The amount is {_nok(W)} × {_pct(w)} = "
                f"<b>{_nok(w * W)}</b>. The rest, {_nok(v * W)}, goes in {n.E}.</p>"
                f"<p><b>Check.</b> The Sharpe ratio of this mix is {_s3(t.S(w))}. Alone, the two have {_s3(t.SD)} and {_s3(t.SE)}. The mix beats "
                "both.</p>" + huskt)
        return sporsmal(q, _alt(r, w * W, _nok, f2, forst=2, avst=1), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=0.00055 * W))

    E, V = t.E(w), t.V(w)
    sP = sqrt(V)
    S = (E - t.rf) / sP
    _stem((rund(100 * E, 2) - 100 * t.rf) / rund(100 * sP, 2), S, 3)
    if form == "risiko":
        q = data + "<p>What is the standard deviation of the portfolio of the two with the highest Sharpe ratio?</p>"
        f2 = [
            (t.sd(t.mvp()), "This is the lowest risk you can get with the two. The portfolio with the highest Sharpe ratio is a little riskier."),
            (w * t.sD + v * t.sE, "The weights are right, but the two standard deviations are averaged. That is only right when the correlation "
                                  "is 1."),
            (_rot(w * w * t.vD + v * v * t.vE), "The weights are right, but the covariance term is left out of the variance."),
            (t.sd(v), "The two weights are swapped."),
            (V, T_VARIANS),
        ]
        kort = (f"<p><b>{_pct(sP)}.</b> The tangent portfolio has {_pct(w)} in {n.D} and {_pct(v)} in {n.E}. The variance is {tall(V, 6)} and the "
                f"root is {_pct(sP)}.</p>")
        full = (HVA_TANG + steg +
                f"<p><b>Step 4: the weights.</b> {WD} = {_tangkort(t)} = {_pct(w)} and {WE} = {_pct(v)}.</p>"
                f"<p><b>Step 5: the risk.</b> {VARFORMEL} = {_et(rund(w, 4))}² × {_et(t.vD)} + {_et(rund(v, 4))}² × {_et(t.vE)} + 2 × "
                f"{_et(rund(w, 4))} × {_et(rund(v, 4))} × {_m(t.c)} = {tall(V, 6)}. The root is <b>{_pct(sP)}</b>.</p>"
                f"<p><b>Check.</b> The lowest possible risk with the two is {_pct(t.sd(t.mvp()))}. The tangent portfolio can never be below "
                "that.</p>" + huskt)
        if abs(rund(rund(w, 4) ** 2 * t.vD + rund(v, 4) ** 2 * t.vE + 2 * rund(w, 4) * rund(v, 4) * t.c, 6) - rund(V, 6)) > 1.5e-6:
            raise Avvis("variansen vises unøyaktig")
        return sporsmal(q, _alt(r, sP, _pct, f2, forst=2), kort, full, tall=tallsvar(**PST))

    q = data + r.choice(["<p>What is the highest Sharpe ratio you can get by mixing the two?</p>",
                         "<p>What is the Sharpe ratio of the tangent portfolio of the two?</p>"])
    f2 = [
        (max(t.SD, t.SE), f"This is the Sharpe ratio of the best single {n.slag}. A mix does better, because the two do not move together all the "
                          "time."),
        (t.S(t.mvp()), "This is the Sharpe ratio of the portfolio with the lowest risk. Its weights ignore the expected returns."),
        (E / sP, "The risk-free rate is not subtracted in the ratio itself."),
        (t.SD + t.SE, "The two Sharpe ratios are added. The gain from mixing is smaller than that."),
        ((E - t.rf) / (w * t.sD + v * t.sE), "The two standard deviations are averaged. That is only right when the correlation is 1."),
    ]
    kort = (f"<p><b>{_s3(S)}.</b> The tangent weights are {_pct(w)} in {n.D} and {_pct(v)} in {n.E}. They give {EP} = {_pct(E)} and {SP} = "
            f"{_pct(sP)}. {SHP} = ({_pct(E)} − {_ep(t.rf)})/{_pct(sP)} = {_s3(S)}.</p>")
    full = (HVA_TANG + steg +
            f"<p><b>Step 4: the weights.</b> {WD} = {_tangkort(t)} = {_pct(w)} and {WE} = {_pct(v)}.</p>"
            f"<p><b>Step 5: return and risk.</b> {EP} = {_pct(w)} × {_ep(t.ED)} + {_pct(v)} × {_ep(t.EE)} = {_pct(E)}. The variance formula gives "
            f"{tall(V, 6)}, so {SP} = {_pct(sP)}.</p>"
            f"<p><b>Step 6: the Sharpe ratio.</b> {SHP} = ({_pct(E)} − {_ep(t.rf)})/{_pct(sP)} = <b>{_s3(S)}</b>.</p>"
            f"<p><b>Check.</b> Alone, the two have {_s3(t.SD)} and {_s3(t.SE)}. The minimum variance portfolio has {_s3(t.S(t.mvp()))}. The tangent "
            "portfolio must beat all three.</p>"
            "<p><b>Remember:</b> no mix of the two can have a higher Sharpe ratio than this one, whatever your risk aversion is.</p>")
    return sporsmal(q, _alt(r, S, _s3, f2, forst=1, avst=0.0045), kort, full, tall=tallsvar(**SH))


# ---------------------------------------------------------------------------
# marko-sharpe · Sharpe-raten til en gitt blanding
# ---------------------------------------------------------------------------
H_SHARPE = hjelp3(
    "This is about the Sharpe ratio of a portfolio you already know the weights of: how much return above the risk-free rate you get for "
    "each unit of risk.",
    f"{SHP} = ({EP} − {RF})/{SP}. {EP} is the weighted average of the returns. {VARFORMEL}, with {SDE} = ρ{SD}{SE}. The risk-free asset has "
    "no risk and no covariance with anything.",
    "<p><b>Step 1: the expected return.</b> Weight every part of the portfolio, also the risk-free part.</p>"
    "<p><b>Step 2: the variance.</b> Two squares and one double product. The risk-free part gives nothing.</p>"
    "<p><b>Step 3: the root.</b> You need the standard deviation, not the variance.</p>"
    "<p><b>Step 4: the ratio.</b> Subtract the risk-free rate from the return, then divide.</p>"
    "<p><b>Watch out:</b> you cannot average the Sharpe ratios of the parts. That misses the gain from diversification.</p>")

HVA_SHARPE = ("<p><b>What the ratio tells you.</b> The Sharpe ratio is the return above the risk-free rate for each unit of risk. It lets you "
              "compare mixes with different risk. A mix can have a higher ratio than both its parts, because mixing takes away risk but not "
              "return.</p>")


@_fam("marko-sharpe", ["korr", "rf", "kov", "gevinst", "kroner", "lan", "neg", "rf"],
      tittel="Sharpe ratio of a given mix", hjelp=H_SHARPE)
def _(r, form):
    n = _navn(r)
    t = _to(r, [-0.4, -0.3, -0.2, -0.1] if form == "neg" else [-0.2, -0.1, 0.1, 0.2, 0.3, 0.4, 0.5])
    kob = "kov" if form in ("kov", "lan") else "korr"
    c0 = 0.0
    if form == "rf":
        c0 = r.choice([0.1, 0.2, 0.25, 0.3, 0.4])
        w = r.choice([0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5])
        v = round(1 - c0 - w, 10)
        if v < 0.2:
            raise Avvis("for lite i E")
        valg = f"<p>You hold {_ep(c0)} in the risk-free asset, {_ep(w)} in {n.D} and {_ep(v)} in {n.E}.</p>"
    elif form == "lan":
        W, L = r.choice([(400_000, 100_000), (500_000, 100_000), (800_000, 200_000), (1_000_000, 250_000), (500_000, 200_000)])
        c0 = -L / W
        w = r.choice([0.4, 0.5, 0.6, 0.75])
        v = round(1 - c0 - w, 10)
        if v < 0.3:
            raise Avvis("for lite i E")
        valg = (f"<p>You have {_nok(W)} and borrow {_nok(L)} at the risk-free rate. You put {_nok(w * W)} in {n.D} and {_nok(v * W)} in "
                f"{n.E}.</p>")
    else:
        w = r.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8])
        v = round(1 - w, 10)
        if form == "kroner":
            W = r.choice([400_000, 500_000, 800_000, 1_000_000])
            valg = f"<p>You put {_nok(w * W)} in {n.D} and {_nok(v * W)} in {n.E}. That is all your money.</p>"
        else:
            valg = f"<p>You put {_ep(w)} of your money in {n.D} and {_ep(v)} in {n.E}.</p>"
    E = c0 * t.rf + w * t.ED + v * t.EE
    a, b, k = w * w * t.vD, v * v * t.vE, 2 * w * v * t.c
    V = a + b + k
    sP = sqrt(V)
    S = (E - t.rf) / sP
    best = max(t.SD, t.SE)
    if not 0.2 <= S <= 0.75:
        raise Avvis("urealistisk Sharpe-rate")
    if rund(rund(a, 6) + rund(b, 6) + rund(k, 6), 6) != rund(V, 6):
        raise Avvis("leddene summerer ikke")
    _stem((rund(100 * E, 3) - 100 * t.rf) / rund(100 * sP, 2), S, 3)
    sum_ = w + v
    feller = [
        (E / sP, "The risk-free rate is not subtracted. The Sharpe ratio uses the return above the risk-free rate."),
        ((w * t.SD + v * t.SE) / sum_, "The Sharpe ratios of the two are averaged with the weights. The gain from diversification disappears "
                                       "then."),
        ((E - t.rf) / (w * t.sD + v * t.sE), "The two standard deviations are averaged. That is only right when the correlation is 1."),
        ((E - t.rf) / sqrt(a + b), T_UTENKOV),
        ((E - t.rf) / _rot(a + b + k / 2) if a + b + k / 2 > 0 else None, T_TO),
        ((E - t.rf) / sqrt(a + b + abs(k)) if k < 0 else None, T_FORTEGN),
        ((E - t.rf) / _rot(a + b + 2 * w * v * t.rho) if kob == "korr" and a + b + 2 * w * v * t.rho > 0 else None, T_RHO),
    ]
    if form == "rf":
        feller.insert(0, ((w * t.ED + v * t.EE - t.rf) / sP, "The interest on the risk-free part is forgotten in the expected return."))
        feller.insert(1, (S * (1 - c0), "The ratio is scaled down by the risk-free share. Return and risk fall by the same factor, so the ratio "
                                        "does not change."))
    if form == "lan":
        feller.insert(0, ((w * t.ED + v * t.EE - t.rf) / sP, "The interest on the loan is forgotten. It lowers your expected return."))
        feller.insert(1, (S * (w + v), "The ratio is scaled up with the loan. Return and risk rise by the same factor, so the ratio does not "
                                       "change."))
    data = _data(r, n, t, kob)
    ledd_E = ((f"{_et(c0)} × {_ep(t.rf)} + " if c0 > 0 else f"{_m(c0)} × {_ep(t.rf)} + " if c0 < 0 else "")
              + f"{_et(w)} × {_ep(t.ED)} + {_et(v)} × {_ep(t.EE)}")
    vekter = ""
    if form in ("kroner", "lan"):
        vekter = (f"The weights are {_et(w)} in {n.D} and {_et(v)} in {n.E}" + (f". The loan is a weight of {_et(c0)} in the risk-free asset"
                                                                              if c0 < 0 else "") + ". ")
    steg = (f"<p><b>Step 1: the expected return.</b> {n.kall}{vekter}{EP} = {ledd_E} = {_ep(E, 0, 3)}.</p>"
            + _kovsteg(t, kob, 2) +
            f"<p><b>Step 3: the variance.</b> {VARFORMEL} = {_varregn(t, w, v)} = {tall(a, 6)} + {tall(b, 6)} {'+' if k >= 0 else MINUS} "
            f"{tall(abs(k), 6)} = {tall(V, 6)}. " + ("The risk-free part adds nothing. " if c0 else "") + f"The root is {SP} = {_pct(sP)}.</p>"
            f"<p><b>Step 4: the ratio.</b> {SHP} = ({_ep(E, 0, 3)} − {_ep(t.rf)})/{_pct(sP)} = {'<b>' if form != 'gevinst' else ''}{_s3(S)}"
            f"{'</b>' if form != 'gevinst' else ''}.</p>")
    if abs(rund(100 * E, 3) - 100 * E) > 1e-7:
        raise Avvis("avkastningen har for mange desimaler")
    if form == "gevinst":
        gev = S - best
        if gev < 0.03:
            raise Avvis("for liten gevinst")
        hvem = n.D if t.SD > t.SE else n.E
        q = (valg + data + f"<p>How much higher is the Sharpe ratio of your portfolio than the Sharpe ratio of the best single {n.slag}?</p>")
        f2 = [
            (S - min(t.SD, t.SE), f"The portfolio is compared with the worst of the two. The question asks for the best single {n.slag}."),
            (S, "This is the Sharpe ratio of the portfolio itself. The question asks how much higher it is."),
            (S - (w * t.SD + v * t.SE), "The portfolio is compared with the average of the two Sharpe ratios. Compare it with the best of them."),
            (E / sP - best, "The risk-free rate is not subtracted in the Sharpe ratio of the portfolio."),
            ((E - t.rf) / sqrt(a + b) - best, T_UTENKOV),
        ]
        f2 = [(x, y) for x, y in f2 if x > 0.004]
        _stem(rund(S, 3) - rund(best, 3), gev, 3)
        kort = (f"<p><b>{_s3(gev)}.</b> The portfolio has {EP} = {_ep(E, 0, 3)} and {SP} = {_pct(sP)}, so {SHP} = {_s3(S)}. The best single "
                f"{n.slag} is {hvem} with {_s3(best)}. The difference is {_s3(gev)}.</p>")
        full = (HVA_SHARPE + steg +
                f"<p><b>Step 5: the two alone.</b> {_stor(n.D)}: ({_ep(t.ED)} − {_ep(t.rf)})/{_ep(t.sD)} = {_s3(t.SD)}. {_stor(n.E)}: "
                f"({_ep(t.EE)} − {_ep(t.rf)})/{_ep(t.sE)} = {_s3(t.SE)}. The best is {_s3(best)}.</p>"
                f"<p><b>Step 6: the difference.</b> {_s3(S)} − {_s3(best)} = <b>{_s3(gev)}</b>.</p>"
                "<p><b>What this means.</b> You get a better trade-off just by mixing. Nothing was paid for it. That is why diversification is called "
                "the only free lunch in finance.</p>"
                "<p><b>Remember:</b> compare a mix with the best of its parts, not with their average.</p>")
        return sporsmal(q, _alt(r, gev, _s3, f2, fast=1, avst=0.0045), kort, full, tall=tallsvar(rel=0.002, abs=0.0022))
    q = valg + data + "<p>What is the Sharpe ratio of your portfolio?</p>"
    kort = (f"<p><b>{_s3(S)}.</b> {EP} = {ledd_E} = {_ep(E, 0, 3)}. The variance is {tall(V, 6)}, so {SP} = {_pct(sP)}. {SHP} = "
            f"({_ep(E, 0, 3)} − {_ep(t.rf)})/{_pct(sP)}.</p>")
    if c0:
        rent = (E - c0 * t.rf - (w + v) * t.rf) / sP
        ekstra = (f"<p><b>Check.</b> Leave out the {'risk-free part' if c0 > 0 else 'loan'} and scale the two up or down to 100%. You get the same ratio, "
                  "because the risk-free asset moves you along a straight line. Only the mix of the two risky ones decides the ratio.</p>")
        husk = "<p><b>Remember:</b> the risk-free rate, borrowed or lent, changes return and risk but never the Sharpe ratio.</p>"
    else:
        ekstra = (f"<p><b>Check.</b> Alone, {n.D} has {_s3(t.SD)} and {n.E} has {_s3(t.SE)}. " +
                  ("The mix beats both, thanks to diversification.</p>" if S > best else
                   "The mix does not beat the best of them here. The weights are not the best ones.</p>"))
        husk = "<p><b>Remember:</b> return minus the risk-free rate, divided by the standard deviation of the whole mix.</p>"
    return sporsmal(q, _alt(r, S, _s3, feller, forst=2, avst=0.0045), kort, HVA_SHARPE + steg + ekstra + husk, tall=tallsvar(**SH))


# ---------------------------------------------------------------------------
# marko-tak · tangentporteføljen med shortforbud eller vektgrense
# ---------------------------------------------------------------------------
H_TAK = hjelp3(
    "This is about the best mix when you are not free to choose every weight: a ban on short sales, a cap on one fund or a floor under "
    "another.",
    "With two assets the Sharpe ratio rises all the way up to the tangent weight and falls all the way after it. So the best allowed weight "
    "is the one closest to the tangent weight.",
    "<p><b>Step 1: find the tangent weights without any limit.</b> Use the formula on the sheet, or the weights you are given.</p>"
    "<p><b>Step 2: check the limit.</b> If the tangent weights are allowed, the limit changes nothing and you are done.</p>"
    "<p><b>Step 3: if they are not allowed,</b> go to the limit. That is the allowed weight closest to the best one.</p>"
    "<p><b>Step 4: if the Sharpe ratio is asked,</b> calculate return and risk with the weights you ended up with.</p>"
    "<p><b>Watch out:</b> a limit can never give a higher Sharpe ratio than the free choice.</p>")

HVA_TAK = ("<p><b>What a limit does.</b> A limit takes choices away. It never adds a new one. If the best mix is still allowed, nothing changes. If "
           "it is not, you must settle for something worse. With two assets that is the allowed mix closest to the tangent portfolio.</p>")


@_fam("marko-tak", ["shortS", "vekt", "takS", "fri", "minus25", "tap", "kroner", "vektfri"],
      tittel="Best mix with a short-sale ban or weight limits", hjelp=H_TAK)
def _(r, form):
    n = _navn(r)
    sterk = form in ("shortS", "minus25")
    t = _to(r, [0.6, 0.65, 0.7, 0.75, 0.8] if sterk else [-0.2, -0.1, 0.1, 0.2, 0.3, 0.4], sE=(20, 22, 24, 25, 28, 30))
    w = t.tang()
    v = 1 - w
    lo, hi = 0.0, 1.0
    if form == "shortS":
        if not -0.75 <= w <= -0.12:
            raise Avvis("forbudet binder ikke")
        regel = "Your mandate bans short sales."
    elif form == "minus25":
        lo, hi = -0.25, 1.25
        if not -0.9 <= w <= -0.4:
            raise Avvis("grensen binder ikke")
        regel = "Your mandate says that no weight may be below −25%."
    elif form == "fri":
        if not 0.25 <= w <= 0.75:
            raise Avvis("blandingen er for skjev")
        regel = "Your mandate bans short sales."
    elif form in ("vekt", "kroner"):
        g = r.choice([0.3, 0.4, 0.5, 0.6])
        D_maks = r.random() < 0.5
        if D_maks:
            hi = g
            if not w > g + 0.08:
                raise Avvis("grensen binder ikke")
            regel = f"You may put at most {_ep(g)} of the money in {n.D}. The two weights must sum to 100%."
        else:
            hi = 1 - g
            if not w > hi + 0.08:
                raise Avvis("grensen binder ikke")
            regel = f"You must put at least {_ep(g)} of the money in {n.E}. The two weights must sum to 100%."
        if w > 0.92:
            raise Avvis("for skjev blanding")
    elif form == "vektfri":
        g = r.choice([0.7, 0.75, 0.8])
        hi = g
        if not 0.3 <= w <= g - 0.08:
            raise Avvis("grensen binder")
        regel = f"You may put at most {_ep(g)} of the money in either of the two."
        lo = 1 - g
        if w < lo + 0.08:
            raise Avvis("grensen binder")
    else:                                                    # takS og tap: maks g i E
        g = r.choice([0.2, 0.25, 0.3, 0.4])
        lo = 1 - g
        if not (v > g + 0.12 and v < 0.85):
            raise Avvis("grensen binder ikke")
        regel = f"Your mandate allows at most {_ep(g)} in {n.E}."
    x = min(max(w, lo), hi)                                  # beste tillatte vekt i D
    y = round(1 - x, 10)
    x = round(x, 10)
    binder = abs(x - w) > 1e-9
    kob = "kov" if form in ("vekt", "kroner", "minus25") else "korr"
    data = _data(r, n, t, kob)

    if form in ("vekt", "kroner", "vektfri"):
        steg = (f"<p><b>Step 1: the inputs.</b> {n.kall}" + (f"{_kovlinje(t)}. " if kob == "korr" else f"{SDE} = {_et(t.c)}. ") +
                f"The risk premiums are {_ep(t.RD)} and {_ep(t.RE)}. The variances are {_et(t.vD)} and {_et(t.vE)}.</p>" + _tangsteg(t) +
                f"<p><b>Step 4: the free choice.</b> {WD} = {_tangkort(t)} = {_pct(w)} and {WE} = {_pct(v)}.</p>")
        iE = form == "vekt" or (form == "kroner" and D_maks)        # hvilken vekt det spørres om
        mål, sv = (n.E, y) if iE else (n.D, x)
        snu = (lambda q_: 1 - q_) if iE else (lambda q_: q_)
        feller = [
            (snu(w) if binder else None, "This is the tangent weight without any limit. That mix is not allowed here."),
            (snu(t.mvp()), "This is the weight with the lowest risk. You want the highest Sharpe ratio."),
            (1 - sv if binder else v, f"This is the weight in {n.D if iE else n.E}."),
            (0.5 if abs(x - 0.5) > 0.03 else None, "An equal split is not the best allowed mix. Compare the limit with the tangent weights."),
            (hi if not binder else None, "The cap is not a target. The best mix lies below it, so the cap changes nothing."),
            (1.0 if binder else None, f"Everything in {mål} " + ("is allowed, but it goes further from the tangent weight than you have to." if iE
                                                                 else "breaks the limit.")),
            (snu(_tw_total(t)), "The risk-free rate is not subtracted from the expected returns."),
        ]
        feller = [(a, b) for a, b in feller if a is not None and 0 < a <= 1.3]
        if form == "kroner":
            W = r.choice([400_000, 500_000, 600_000, 800_000, 1_000_000])
            q = (data + f"<p>You have {_nok(W)} for these two {n.slag}s. {regel}</p><p>How much do you put in {mål} to get the highest Sharpe "
                 "ratio?</p>")
            svar, vis, tol = sv * W, _nok, tallsvar(enhet="NOK", rel=0.002, abs=0.00055 * W)
            feller = [(a * W, b.replace("This is the weight in", "This is the amount for")) for a, b in feller]
        else:
            q = data + f"<p>{regel}</p><p>How much do you put in {mål} to get the highest Sharpe ratio?</p>"
            svar, vis, tol = sv, _pct, tallsvar(**PST)
        if binder:
            kort = (f"<p><b>{vis(svar)}.</b> Without the limit the tangent portfolio has {_pct(w)} in {n.D}. That is not allowed. The closest allowed "
                    f"mix is {_ep(x)} in {n.D} and {_ep(y)} in {n.E}.</p>")
            slutt = (f"<p><b>Step 5: the limit.</b> {_pct(w)} is not allowed. The Sharpe ratio falls all the way as you move away from the tangent "
                     f"weight, so you stop at the first allowed mix: {_ep(x)} in {n.D} and {_ep(y)} in {n.E}.</p>"
                     + (f"<p><b>Step 6: the amount.</b> {_ep(sv)} of {_nok(W)} is <b>{_nok(svar)}</b>.</p>" if form == "kroner" else "") +
                     f"<p><b>Check.</b> The Sharpe ratio is {_s3(t.S(w))} without the limit and {_s3(t.S(x))} with it. It fell, as it must.</p>")
        else:
            kort = (f"<p><b>{vis(svar)}.</b> The tangent portfolio has {_tangkort(t)} = {_pct(w)} in {n.D} and {_pct(v)} in {n.E}. Both are below "
                    f"{_ep(hi)}, so the limit changes nothing.</p>")
            slutt = (f"<p><b>Step 5: the limit.</b> Both weights are below {_ep(hi)}. The best mix is allowed, so you keep it: <b>{_pct(w)}</b> in "
                     f"{n.D}.</p>"
                     f"<p><b>Check.</b> Going up to the cap would lower the Sharpe ratio from {_s3(t.S(w))} to {_s3(t.S(hi))}. A cap says what you may "
                     "do, not what you should do.</p>")
        full = (HVA_TAK + steg + slutt + "<p><b>Remember:</b> tangent weights first, then the limit. If they are allowed, keep them. If not, go to the "
                                         "closest allowed weight.</p>")
        return sporsmal(q, _alt(r, svar, vis, feller, fast=1, avst=1 if form == "kroner" else 0.0011), kort, full, tall=tol)

    # Sharpe-raten: tangentvektene er oppgitt, som fra Solver.
    wv, vv = rund(100 * w) / 100, rund(100 * v) / 100
    gitt = (f"<p>Without limits, the mix with the highest Sharpe ratio has {_ep(wv) if wv >= 0 else MINUS + _ep(-wv)} in {n.D} and {_ep(vv)} in "
            f"{n.E}.</p>")
    if wv + vv != 1:
        raise Avvis("vektene summerer ikke")
    # Beregn med de vektene du ender med.
    a = x if binder else wv
    b = round(1 - a, 10)
    E, V = t.E(a), t.V(a)
    sP = sqrt(V)
    S = (E - t.rf) / sP
    _stem((rund(100 * E, 3) - 100 * t.rf) / rund(100 * sP, 2), S, 3)
    Stan = t.S(wv)
    en = f"({_ep(E, 0, 3)} − {_ep(t.rf)})/{_pct(sP)}"
    hva_du_har = (f"100% in {n.E}" if a == 0 else f"{_ep(a) if a >= 0 else MINUS + _ep(-a)} in {n.D} and {_ep(b)} in {n.E}")
    feller = [
        (Stan if binder else None, "This is the Sharpe ratio without the limit. The mix behind it is not allowed."),
        (E / sP, "The risk-free rate is not subtracted. The Sharpe ratio uses the return above the risk-free rate."),
        (t.S(0.5) if abs(a - 0.5) > 0.03 else None, "This is an equal split. The allowed weight closest to the tangent weight is better."),
        (t.SD, f"This is everything in {n.D}. The best mix without limits is far from there."),
        (t.SE if a != 0 else None, f"This is everything in {n.E}. " + ("It breaks the limit." if form in ("takS", "tap") else "You can do better.")),
        ((E - t.rf) / (abs(a) * t.sD + b * t.sE) if a != 0 else None, "The two standard deviations are averaged. That is only right when the "
                                                                  "correlation is 1."),
        (t.S(t.mvp()) if 0 <= t.mvp() <= 1 else None, "This is the portfolio with the lowest risk. You want the highest Sharpe ratio."),
    ]
    kov2 = _kovsteg(t, kob, 2) if a != 0 else ""
    k = 2 * a * b * t.c
    regn = ("" if a == 0 else
            f"<p><b>Step {3}: the risk.</b> {n.kall}{SP}² = {_varregn(t, a, b)} = {tall(V, 6)}. The root is {_pct(sP)}.</p>")
    avk = ("" if a == 0 else
           f"<p><b>Step 4: the return.</b> {_m(a)} × {_ep(t.ED)} + {_et(b)} × {_ep(t.EE)} = {_ep(E, 0, 3)}.</p>")
    if form == "tap":
        tap = Stan - S
        if tap < 0.012:
            raise Avvis("for lite tap")
        Et, st = t.E(wv), t.sd(wv)
        _stem(rund(Stan, 3) - rund(S, 3), tap, 3)
        _stem((rund(100 * Et, 3) - 100 * t.rf) / rund(100 * st, 2), Stan, 3)
        q = (data + gitt + f"<p>{regel}</p><p>How much lower is the highest Sharpe ratio you can reach with this limit than without it?</p>")
        f2 = [
            (S, "This is the Sharpe ratio with the limit. The question asks how much you lose."),
            (Stan - t.SD, f"This compares with everything in {n.D}. The limit lets you hold some of {n.E}."),
            (abs(Stan - t.SE), f"This compares with everything in {n.E}. That mix breaks the limit."),
            (Stan - t.S(t.mvp()), "This compares with the portfolio with the lowest risk. The limit does not tell you to hold that one."),
            (0.0, "This says that the limit costs nothing. The best mix is not allowed, so it does cost something."),
        ]
        f2 = [(p, q_) for p, q_ in f2 if p is not None and p >= 0]
        kort = (f"<p><b>{_s3(tap)}.</b> Without the limit the Sharpe ratio is {_s3(Stan)}. With it, the best you can hold is {hva_du_har}. That gives "
                f"{_s3(S)}.</p>")
        full = (HVA_TAK + f"<p><b>Step 1: does the limit bind?</b> The best mix has {_ep(vv)} in {n.E}. You may hold {_ep(b)}. So you go to the limit: "
                f"{hva_du_har}.</p>" + kov2 + regn + avk +
                f"<p><b>Step 5: the Sharpe ratio with the limit.</b> {en} = {_s3(S)}.</p>"
                f"<p><b>Step 6: without it.</b> With {_ep(wv)} and {_ep(vv)} the return is {_ep(Et, 0, 3)} and the risk {_pct(st)}. The ratio is "
                f"{_s3(Stan)}.</p>"
                f"<p><b>Step 7: the loss.</b> {_s3(Stan)} − {_s3(S)} = <b>{_s3(tap)}</b>.</p>"
                "<p><b>Remember:</b> a limit that binds always costs something. A limit that does not bind costs nothing.</p>")
        return sporsmal(q, _alt(r, tap, _s3, f2, fast=1, avst=0.0045), kort, full, tall=tallsvar(rel=0.002, abs=0.0022))
    q = data + gitt + f"<p>{regel}</p><p>What is the highest Sharpe ratio you can get from the two?</p>"
    if not binder:
        feller.insert(0, (max(t.SD, t.SE), f"This is the best single {n.slag}. The ban does not force you to hold only one."))
        kort = (f"<p><b>{_s3(S)}.</b> Both weights are positive, so the ban changes nothing. You keep the tangent portfolio: {SHP} = {en} = "
                f"{_s3(S)}.</p>")
        start = (f"<p><b>Step 1: does the ban bind?</b> No. The best mix has {_ep(wv)} and {_ep(vv)}, both positive. You were not going to sell short "
                 "anyway.</p>")
        siste = ("<p><b>Check.</b> Alone, the two have " + f"{_s3(t.SD)} and {_s3(t.SE)}. The mix beats both.</p>"
                 "<p><b>Remember:</b> a limit only matters when the best mix breaks it.</p>")
    elif a == 0:
        kort = (f"<p><b>{_s3(S)}.</b> The best mix needs a short position in {n.D}. That is not allowed. The closest you get is 0% in {n.D} and 100% in "
                f"{n.E}: ({_ep(t.EE)} − {_ep(t.rf)})/{_ep(t.sE)} = {_s3(S)}.</p>")
        start = (f"<p><b>Step 1: does the ban bind?</b> Yes. The best mix has a negative weight in {n.D}. The closest allowed weight is 0%. So you hold "
                 f"100% in {n.E}.</p>"
                 f"<p><b>Step 2: the Sharpe ratio.</b> With one {n.slag} only, no covariance is needed: ({_ep(t.EE)} − {_ep(t.rf)})/{_ep(t.sE)} = "
                 f"<b>{_s3(S)}</b>.</p>")
        siste = (f"<p><b>Check.</b> Without the ban the ratio is {_s3(Stan)}. The ban made it lower, as it must when it binds.</p>"
                 f"<p><b>Why not a little of {n.D}?</b> The two move closely together (correlation {_et(t.rho)}) and {n.D} has a Sharpe ratio of only "
                 f"{_s3(t.SD)}. Holding some of it lowers the ratio.</p>"
                 "<p><b>Remember:</b> with two assets, a short-sale ban that binds leaves you with only one of them.</p>")
    else:
        kort = (f"<p><b>{_s3(S)}.</b> The best mix is not allowed, so you go to the limit: {hva_du_har}. {SHP} = {en} = {_s3(S)}.</p>")
        start = (f"<p><b>Step 1: does the limit bind?</b> Yes. The best mix has {_ep(wv) if wv >= 0 else MINUS + _ep(-wv)} in {n.D} and {_ep(vv)} in "
                 f"{n.E}. The closest allowed mix is {hva_du_har}.</p>")
        siste = (f"<p><b>Check.</b> Without the limit the ratio is {_s3(Stan)}. The limit made it lower, as it must when it binds.</p>"
                 "<p><b>Remember:</b> go to the limit, then use the usual formulas with the weights you ended up with.</p>")
    midt = "" if a == 0 else kov2 + regn + avk + f"<p><b>Step 5: the Sharpe ratio.</b> {en} = <b>{_s3(S)}</b>.</p>"
    return sporsmal(q, _alt(r, S, _s3, feller, fast=1 if binder else 0, forst=1, avst=0.0045), kort, HVA_TAK + start + midt + siste,
                    tall=tallsvar(**SH))


def _tw_total(t):
    """Tangentvekten når renten ikke er trukket fra."""
    nv = t.ED * t.vE + t.EE * t.vD - (t.ED + t.EE) * t.c
    return (t.ED * t.vE - t.EE * t.c) / nv


# ---------------------------------------------------------------------------
# marko-perfekt · perfekt korrelasjon: risikofri blanding og arbitrasje mot r_f
# ---------------------------------------------------------------------------
H_PERF = hjelp3(
    "This is about two assets that always move together or always move against each other. Then you can mix them so that the risk "
    "disappears completely.",
    f"Correlation −1: {SP} = |{WD}{SD} − {WE}{SE}|, so {WD} = {SE}/({SD} + {SE}). Correlation +1: {SP} = |{WD}{SD} + {WE}{SE}|, so {WD} = "
    f"{SE}/({SE} − {SD}). Not on the formula sheet. A riskless mix must earn {RF}, or there is an arbitrage.",
    "<p><b>Step 1: find the correlation.</b> Given a covariance, divide by both standard deviations. Look for −1 or 1.</p>"
    "<p><b>Step 2: set the risk to zero.</b> The risk from one position must be exactly as large as the risk from the other.</p>"
    "<p><b>Step 3: find the return of this mix.</b> Use the usual weighted average.</p>"
    "<p><b>Step 4: compare with the risk-free rate.</b> Buy the one that pays more and finance it with the one that pays less.</p>"
    "<p><b>Watch out:</b> with correlation +1 you need a short position to remove the risk.</p>")

HVA_PERF = ("<p><b>Why the risk disappears.</b> With a correlation of −1 the two always move in opposite directions. When one is one standard deviation up, "
            "the other is one standard deviation down. Choose amounts so that the two movements are equally large in money. Then they cancel "
            "each other out every time.</p>")
HVA_PLUSS = ("<p><b>Why you need a short position.</b> With a correlation of +1 the two always move in the same direction. Holding both only adds risk to "
             "risk. But if you own one and are short in the other, the movements cancel. You need more of the calm one, because each krone in it "
             "moves less.</p>")


@_fam("marko-perfekt", ["vekt", "rente", "arb", "plussvekt", "hedge", "plussrente", "arb2", "kov"],
      tittel="Perfect correlation: a riskless mix and arbitrage", hjelp=H_PERF)
def _(r, form):
    n = _navn(r)
    pluss = form.startswith("pluss")
    sD, sE = r.choice([(10, 15), (10, 30), (10, 40), (12, 18), (12, 20), (12, 24), (12, 28), (15, 25), (15, 30), (15, 35), (16, 24), (16, 32),
                       (18, 27), (18, 30), (20, 30), (14, 35), (12, 36), (9, 36), (8, 24), (8, 32)])
    x, y = r.choice([2.5, 3, 3.5, 4] if form in ("rente", "arb2") else [4, 4.5, 5, 5.5, 6, 7]), r.choice([8, 9, 10, 11, 12, 13, 14])
    t = To(x / 100, y / 100, sD / 100, sE / 100, 1.0 if pluss else -1.0, r.choice([2, 2.5, 3, 3.5, 4, 4.5, 5]) / 100)
    if y - x < 3:
        raise Avvis("for like avkastninger")
    w = t.sE / (t.sE - t.sD) if pluss else t.sE / (t.sD + t.sE)
    v = 1 - w
    E = t.E(w)
    if pluss and not (1.2 < w <= 2.6 and 0.01 <= E <= 0.05) or form == "rente" and not 0.02 <= E <= 0.055:
        raise Avvis("urimelig risikofri rente")
    ordet = "perfectly positively correlated" if pluss else "perfectly negatively correlated"
    data = (_tab([_stor(n.slag), "E(r)", "σ"], [[_stor(n.D), _ep(t.ED), _ep(t.sD)], [_stor(n.E), _ep(t.EE), _ep(t.sE)]]) if r.random() < 0.5 else
            f"<p>{_stor(n.D)} has an expected return of {_ep(t.ED)} and a standard deviation of {_ep(t.sD)}. {_stor(n.E)} has {_ep(t.EE)} and "
            f"{_ep(t.sE)}.</p>")
    kob = f"<p>The two are {ordet}.</p>"
    if form == "kov":
        kob = f"<p>The covariance between the two is {_et(t.c)}.</p>"
    vektregn = (f"{SE}/({SE} − {SD}) = {_et(t.sE)}/({_et(t.sE)} − {_et(t.sD)})" if pluss else
                f"{SE}/({SD} + {SE}) = {_et(t.sE)}/({_et(t.sD)} + {_et(t.sE)})")
    vektsteg = (f"<p><b>Step 1: the weight.</b> {n.kall}" +
                (f"The risk is {SP} = |{WD}{SD} + {WE}{SE}|. Set it to zero with {WE} = 1 − {WD}. That gives {WD} = {vektregn} = {_pct(w)} and "
                 f"{WE} = {_pct(v)}, a short position.</p>" if pluss else
                 f"The risk is {SP} = |{WD}{SD} − {WE}{SE}|. Set it to zero with {WE} = 1 − {WD}. That gives {WD} = {vektregn} = {_pct(w)} and "
                 f"{WE} = {_pct(v)}.</p>"))
    snudd = t.sD / (t.sD + t.sE)
    vf = [
        (v, f"This is the weight in {n.E}. The calm one needs the larger weight, because each krone in it moves less."),
        (t.vE / (t.vD + t.vE), "The variances are used instead of the standard deviations. Here it is the standard deviations that must balance."),
        (0.5, "Equal amounts do not cancel, because one of the two moves more than the other."),
        ((t.vE - t.c) / (t.vD + t.vE - t.c) if not pluss else None, "The covariance is subtracted only once in the denominator of the minimum "
                                                                    "variance formula. It should be subtracted twice."),
    ]
    if form in ("vekt", "kov", "plussvekt"):
        if pluss:
            vf = [
                (t.sE / (t.sD + t.sE), "This is the riskless mix when the correlation is −1. Here the two move together, so both long only adds risk."),
                (1.0, f"Everything in {n.D} still leaves you with its risk. You need a short position to remove it."),
                (v, f"This is the weight in {n.E}. It is negative, because you sell it short."),
                (t.sD / (t.sE - t.sD), f"The numerator uses the risk of {n.D}. It should be the risk of the other one."),
                ((t.vE) / (t.vE - t.vD), "The variances are used instead of the standard deviations."),
            ]
            q = data + kob + f"<p>Short sales are allowed. How much of your money do you put in {n.D} to remove all risk?</p>"
        elif form == "kov":
            q = data + kob + f"<p>How much of your money do you put in {n.D} to get the lowest possible risk?</p>"
        else:
            q = data + kob + f"<p>How much of your money do you put in {n.D} to remove all risk?</p>"
        kort = (f"<p><b>{_pct(w)}.</b> " + (f"The correlation is {_et(t.c)}/({_et(t.sD)} × {_et(t.sE)}) = −1. " if form == "kov" else "") +
                f"The movements must cancel. The weight in {n.D} is {vektregn.split(' = ', 1)[1]} = {_pct(w)}. The rest, {_pct(v)}, "
                f"{'is a short position in' if pluss else 'goes in'} {n.E}.</p>")
        full = ((HVA_PLUSS if pluss else HVA_PERF) +
                (f"<p><b>Step 0: see what you have.</b> The correlation is {_et(t.c)}/({_et(t.sD)} × {_et(t.sE)}) = −1. The two move exactly against each "
                 "other, so the lowest possible risk is zero.</p>" if form == "kov" else "") + vektsteg +
                f"<p><b>Step 2: check that the risk is gone.</b> {_pct(w)} × {_ep(t.sD)} = {_pct(w * t.sD)} and {_pct(abs(v))} × {_ep(t.sE)} = "
                f"{_pct(abs(v) * t.sE)}. The two are equal and cancel each other.</p>"
                f"<p><b>Same answer from the sheet.</b> The minimum variance formula with {SDE} = {_et(t.c)} gives ({_et(t.vE)} − {_m(t.c)})/({_et(t.vD)} + "
                f"{_et(t.vE)} − 2 × {_m(t.c)}) = {_pct(w)}.</p>"
                "<p><b>Remember:</b> " + ("correlation +1 and no risk means long in the calm one and short in the other." if pluss else
                                         "correlation −1 means that the weights follow the risk of the other asset.") + "</p>")
        return sporsmal(q, _alt(r, w, _pct, vf, forst=2), kort, full, tall=tallsvar(**PST))

    if form in ("rente", "plussrente"):
        q = (data + kob + ("<p>Short sales are allowed. " if pluss else "<p>") +
             "There is no arbitrage. What must the risk-free rate be?</p>")
        feller = [
            (t.E(0.5) if not pluss else t.E(t.sE / (t.sD + t.sE)), "Equal amounts do not cancel the risk, so this return is not riskless." if not pluss else
             "These weights remove the risk when the correlation is −1. Here the two move together."),
            (t.E(v) if not pluss else None, "The two weights are swapped. The calm one needs the larger weight."),
            (t.E(t.vE / (t.vD + t.vE)) if not pluss else t.E(t.vE / (t.vE - t.vD)), "The variances are used instead of the standard deviations when "
                                                                                    "the weights are found."),
            (t.ED, f"This is the return of {n.D} alone. It still has risk, so it says nothing about the risk-free rate."),
            (t.EE - t.ED, "This is the difference between the two returns. You need the return of the mix without risk."),
            (0.0 if not pluss else t.E(0.5), "No risk does not mean no return. The mix still earns the weighted average of the two." if not pluss else
             "Equal amounts do not cancel the risk, so this return is not riskless."),
        ]
        feller = [(a, b) for a, b in feller if a is not None and a > 0.004]
        kort = (f"<p><b>{_pct(E)}.</b> {_pct(w)} in {n.D} and {_pct(v)} in {n.E} has no risk. It earns {_pct(w)} × {_ep(t.ED)} "
                f"{'+' if v > 0 else MINUS} {_pct(abs(v))} × {_ep(t.EE)} = {_pct(E)}. The risk-free rate must be the same.</p>")
        full = ((HVA_PLUSS if pluss else HVA_PERF) + vektsteg +
                f"<p><b>Step 2: the return of the riskless mix.</b> {_pct(w)} × {_ep(t.ED)} + {_pct(v) if v > 0 else '(' + _pct(v) + ')'} × "
                f"{_ep(t.EE)} = <b>{_pct(E)}</b>.</p>"
                "<p><b>Step 3: no arbitrage.</b> Two investments without risk must pay the same. If the bank paid less, you would borrow there and buy the mix. If "
                "it paid more, you would do the opposite. Everybody would do it until the difference was gone.</p>"
                f"<p><b>Check.</b> The rate {'is below both expected returns, because you are short in the one that pays most' if pluss else 'lies between the two expected returns, because both weights are positive'}.</p>"
                "<p><b>Remember:</b> a mix without risk is the same thing as the risk-free asset. It must have the same return.</p>")
        _stem(rund(100 * w, 2) * t.ED + rund(100 * v, 2) * t.EE, 100 * E)
        return sporsmal(q, _alt(r, E, _pct, feller, forst=2, avst=0.0016), kort, full, tall=tallsvar(**PST))

    if form == "hedge":
        A0 = r.choice([200_000, 300_000, 400_000, 500_000, 600_000, 900_000])
        B0 = A0 * t.sD / t.sE
        if abs(B0 - round(B0, -2)) > 1e-6:
            raise Avvis("ikke rundt beløp")
        q = (data + kob + f"<p>You already own {n.D} for {_nok(A0)}. You will not sell it. For how much must you buy {n.E} to remove all risk?</p>")
        feller = [
            (A0, "Equal amounts do not cancel, because one of the two moves more than the other."),
            (A0 * t.sE / t.sD, f"The ratio is turned around. {_stor(n.E)} moves more, so you need less of it."),
            (A0 * t.vD / t.vE, "The variances are used instead of the standard deviations."),
            (A0 * t.sD / (t.sD + t.sE), f"The share of {n.E} in the riskless mix is multiplied by what you own today. That share is measured against the total "
                                        "after the purchase."),
        ]
        kort = (f"<p><b>{_nok(B0)}.</b> The movements must be equally large in money: {_nok(A0)} × {_ep(t.sD)} = {_nok(A0 * t.sD)}. {_stor(n.E)} moves "
                f"{_ep(t.sE)}, so you need {_nok(A0 * t.sD)}/{_et(t.sE)}.</p>")
        full = (HVA_PERF +
                f"<p><b>Step 1: how much does your position move?</b> One standard deviation is {_ep(t.sD)} of {_nok(A0)} = {_nok(A0 * t.sD)}.</p>"
                f"<p><b>Step 2: how much {n.E} moves just as much?</b> Each krone moves {_ep(t.sE)}. You need {_nok(A0 * t.sD)}/{_et(t.sE)} = "
                f"<b>{_nok(B0)}</b>.</p>"
                f"<p><b>Check with weights.</b> You now have {_nok(A0 + B0)} in total. The share in {n.D} is {_pct(A0 / (A0 + B0))}. The formula says "
                f"{vektregn.split(' = ', 1)[1]} = {_pct(w)}. The same.</p>"
                f"<p><b>What you earn.</b> The mix has an expected return of {_pct(E)} and no risk. It is a risk-free asset you have built yourself.</p>"
                "<p><b>Remember:</b> amount times standard deviation must be equal on both sides.</p>")
        return sporsmal(q, _alt(r, B0, _nok, feller, forst=2, avst=1), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=50))

    # Arbitrasje mot r_f på et gitt beløp.
    X = r.choice([500_000, 1_000_000, 2_000_000, 5_000_000, 10_000_000])
    d = E - t.rf
    if form == "arb" and not 0.008 <= d <= 0.05 or form == "arb2" and not 0.004 <= -d <= 0.03:
        raise Avvis("arbitrasjen er for liten eller for stor")
    g = abs(d) * X
    if abs(g - round(g)) > 1e-6:
        raise Avvis("ikke helt kronebeløp")
    q = data + kob + (f"<p>You can borrow and lend at a risk-free rate of {_ep(t.rf)}. Short sales are allowed and you use no money of your own. You make "
                      f"both sides of the trade {_nok(X)}.</p><p>How much can you earn without risk in one year?</p>")
    feller = [
        (abs(t.E(0.5) - t.rf) * X, "Equal amounts do not cancel the risk. This is an expected gain, not a riskless one."),
        (E * X, "This is what the riskless mix returns. The other side of the trade has a price too."),
        (abs(t.E(v) - t.rf) * X, "The two weights are swapped. The calm one needs the larger weight."),
        (t.rf * X, "This is the interest alone. The gain is the difference between the two sides of the trade."),
        (abs(t.ED - t.rf) * X, f"This uses {n.D} alone. It still has risk, so it is not an arbitrage."),
        (abs(t.E(t.vE / (t.vD + t.vE)) - t.rf) * X, "The variances are used instead of the standard deviations when the weights are found."),
    ]
    feller = [(a, b) for a, b in feller if a > 0.0015 * X]
    lang = d > 0
    handel = (f"Borrow {_nok(X)} at {_ep(t.rf)} and put it in the mix." if lang else
              f"Sell the mix short for {_nok(X)} and lend the money at {_ep(t.rf)}.")
    kort = (f"<p><b>{_nok(g)}.</b> {_pct(w)} in {n.D} and {_pct(v)} in {n.E} has no risk and earns {_pct(E)}. The risk-free rate is {_ep(t.rf)}. "
            f"{handel} The gain is {_pct(abs(d))} of {_nok(X)}.</p>")
    full = (HVA_PERF + vektsteg +
            f"<p><b>Step 2: the return of the riskless mix.</b> {_pct(w)} × {_ep(t.ED)} + {_pct(v)} × {_ep(t.EE)} = {_pct(E)}.</p>"
            f"<p><b>Step 3: compare.</b> The mix pays {_pct(E)} and the bank {_ep(t.rf)}. Both are without risk, so this is an arbitrage. {handel}</p>"
            f"<p><b>Step 4: the gain.</b> " + (f"You receive {_nok(E * X)} from the mix and pay {_nok(t.rf * X)} in interest." if lang else
                                             f"You receive {_nok(t.rf * X)} in interest and owe {_nok(E * X)} on the mix.") +
            f" What is left is <b>{_nok(g)}</b>.</p>"
            f"<p><b>In amounts.</b> The mix is {_nok(w * X)} in {n.D} and {_nok(v * X)} in {n.E}.</p>"
            "<p><b>Remember:</b> buy the riskless investment that pays more and sell the one that pays less. It cannot last, because everybody would do the "
            "same.</p>")
    if abs(E * X - round(E * X)) > 1e-6 or rund(w * X) + rund(v * X) != X or abs(rund(100 * E, 2) - 100 * E) > 1e-7:
        raise Avvis("beløpene er ikke hele")
    return sporsmal(q, _alt(r, g, _nok, feller, forst=2, avst=1), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=0.00006 * X))


# ---------------------------------------------------------------------------
# marko-maal · blandingen som gir en bestemt avkastning eller risiko
# ---------------------------------------------------------------------------
H_MAAL = hjelp3(
    "This is about hitting a target: a given expected return at the lowest risk, or the highest expected return for a given risk.",
    f"Two risky assets only: solve {EP} = {WD}{ED} + (1 − {WD}){EE} for the weight. With a risk-free asset you mix {RF} and the tangent "
    f"portfolio P instead: share in P = (target − {RF})/({EP} − {RF}). Return = {RF} + {SHP} × risk. These two are not on the formula sheet.",
    "<p><b>Step 1: can you use the risk-free rate?</b> If not, two assets leave only one mix with the target return.</p>"
    "<p><b>Step 2, without it:</b> the weight in the risky one is the distance from the low return to the target, divided by the distance between "
    "the two returns.</p>"
    "<p><b>Step 2, with it:</b> put the share above in the tangent portfolio and the rest at the risk-free rate.</p>"
    "<p><b>Step 3: find the risk</b> if it is asked. The risk-free part has none.</p>"
    "<p><b>Watch out:</b> with a risk-free rate the least risky way to the target is not a mix of the two risky ones alone.</p>")

HVA_MAAL2 = ("<p><b>Only one mix hits the target.</b> With two assets the expected return moves along a straight line from the lowest return to the highest. "
             "So the target fixes the weights at once, before you have thought about risk.</p>")
HVA_MAALF = ("<p><b>Use the tangent portfolio.</b> The best line starts at the risk-free rate and goes through the portfolio with the highest Sharpe "
             "ratio. Every point on it gives more return for the risk than any other mix. So whatever your target is, you mix the tangent "
             "portfolio with the risk-free asset.</p>")


@_fam("marko-maal", ["E", "beste", "sigma", "rf", "over", "rfsigma", "kroner", "spart"],
      tittel="Mix for a target return or a target risk", hjelp=H_MAAL)
def _(r, form):
    n = _navn(r, "aksjer" if form == "over" else None)
    t = _to(r, [-0.3, -0.2, -0.1, 0.1, 0.2, 0.3, 0.4, 0.5])
    kob = r.choice(["korr", "kov"])
    if form in ("E", "sigma", "kroner", "over"):
        if form == "over":
            T = t.EE + r.choice([1, 1.5, 2, 2.5, 3]) / 100
        else:
            T = rund(100 * (t.ED + r.choice([0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.55, 0.6, 0.65, 0.7, 0.75]) * (t.EE - t.ED)), 1) / 100
        v = (T - t.ED) / (t.EE - t.ED)
        w = 1 - v
        brøk = f"({_ep(T)} − {_ep(t.ED)})/({_ep(t.EE)} − {_ep(t.ED)})"
        vektsteg = (f"<p><b>Step 1: solve for the weight.</b> {n.kall}{_ep(T)} = {_ep(t.ED)} + {WE} × ({_ep(t.EE)} − {_ep(t.ED)}). So {WE} = {brøk} = "
                    f"{_pct(v)} and {WD} = {_pct(w)}.</p>")
        vf = [
            (w, f"This is the weight in {n.D}."),
            ((t.EE - T) / (t.EE - t.ED) if form == "over" else None, ""),
            (T / t.EE, f"The target is divided by the return of {n.E}. That leaves out the return you get from {n.D}."),
            (T / (t.ED + t.EE), "The target is divided by the sum of the two returns. Use the distance between them."),
            (t.mvp(), f"This is the minimum variance weight in {n.D}. It does not look at your target."),
            (0.5, "An equal split gives the average of the two returns, not your target."),
        ]
        vf = [(a, b) for a, b in vf if a is not None and b and 0 < a < 2.5]
        if form == "E":
            if not 0.12 < v < 0.9:
                raise Avvis("kjedelig vekt")
            q = (_data(r, n, t, kob, rf=False) + f"<p>You want an expected return of {_ep(T)} and use only these two. How much of your money do you put in "
                 f"{n.E}?</p>")
            kort = (f"<p><b>{_pct(v)}.</b> The weight in {n.E} is {brøk} = {_pct(v)}. The rest, {_pct(w)}, goes in {n.D}.</p>")
            full = (HVA_MAAL2 + vektsteg +
                    f"<p><b>Check.</b> {_pct(w)} × {_ep(t.ED)} + {_pct(v)} × {_ep(t.EE)} = {_pct(t.E(w))}. That is the target.</p>"
                    f"<p><b>What the risk is.</b> The variance formula gives {SP} = {_pct(t.sd(w))} for this mix. You had no choice: only one mix of the two "
                    "has this return.</p>"
                    "<p><b>Remember:</b> distance to the target divided by the distance between the two returns.</p>")
            return sporsmal(q, _alt(r, v, _pct, vf, forst=1), kort, full, tall=tallsvar(**PST))
        if form in ("kroner", "over"):
            W = r.choice([400_000, 500_000, 600_000, 800_000, 1_000_000, 2_000_000])
            if form == "kroner":
                if not 0.12 < v < 0.9:
                    raise Avvis("kjedelig vekt")
                q = (_data(r, n, t, kob, rf=False) + f"<p>You have {_nok(W)} and want an expected return of {_ep(T)}. You use only these two. How much do you put "
                     f"in {n.E}?</p>")
                svar = v * W
                f2 = [(a * W, b.replace("This is the weight in", "This is the amount for")) for a, b in vf]
                kort = (f"<p><b>{_nok(svar)}.</b> The weight in {n.E} is {brøk} = {_pct(v)}. Multiply by {_nok(W)}.</p>")
                slutt = (f"<p><b>Step 2: the amount.</b> {_pct(v)} of {_nok(W)} is <b>{_nok(svar)}</b>. The rest, {_nok(w * W)}, goes in {n.D}.</p>"
                         f"<p><b>Check.</b> You expect to earn {_nok(v * W)} × {_ep(t.EE)} + {_nok(w * W)} × {_ep(t.ED)} = {_nok(T * W)}. That is {_ep(T)} "
                         f"of {_nok(W)}.</p>")
            else:
                q = (_data(r, n, t, kob, rf=False) + f"<p>You have {_nok(W)} of your own and want an expected return of {_ep(T)}. You use only these two and may "
                     f"sell short. For how much do you sell {n.D} short?</p>")
                svar = -w * W
                if not 0.08 <= -w <= 0.7:
                    raise Avvis("urimelig shortposisjon")
                f2 = [
                    (v * W, f"This is what you put in {n.E}. Part of it is your own money. The question asks for the short sale."),
                    ((T - t.EE) * W, f"This is the extra return in kroner. You need a position large enough to earn it."),
                    ((T - t.EE) / t.EE * W, f"The extra return is divided by the return of {n.E}. But you must pay the return of {n.D} on what you sold, so only "
                                            "the difference is yours."),
                    ((T - t.EE) / t.ED * W, f"The extra return is divided by the return of {n.D}. What you earn on the short sale is the difference between the two "
                                            "returns."),
                    (-w / (1 - w) * W, "The short position is measured against everything you hold. Measure it against your own money."),
                ]
                kort = (f"<p><b>{_nok(svar)}.</b> The weight in {n.E} is {brøk} = {_pct(v)}. So {n.D} has {_pct(w)}, a short position of {_pct(-w)} of "
                        f"{_nok(W)}.</p>")
                slutt = (f"<p><b>Step 2: the short sale.</b> {_pct(-w)} of {_nok(W)} is <b>{_nok(svar)}</b>. Together with your own money you put {_nok(v * W)} "
                         f"in {n.E}.</p>"
                         f"<p><b>Check.</b> You expect {_nok(v * W)} × {_ep(t.EE)} − {_nok(svar)} × {_ep(t.ED)} = {_nok(T * W)}. That is {_ep(T)} of your own "
                         "money.</p>"
                         f"<p><b>Why a short sale?</b> The target is above {_ep(t.EE)}, the best of the two. No mix with positive weights can beat the best of its "
                         "parts.</p>")
            for z in (v * W, w * W, T * W):
                if abs(z - round(z)) > 1e-6:
                    raise Avvis("ikke hele beløp")
            full = HVA_MAAL2 + vektsteg + slutt + "<p><b>Remember:</b> find the weight from the returns first, then multiply by your own money.</p>"
            return sporsmal(q, _alt(r, svar, _nok, f2, forst=2 if form == "over" else 1, avst=1), kort, full,
                            tall=tallsvar(enhet="NOK", rel=0.002, abs=0.00055 * W))
        # sigma
        if abs(100 * v - round(100 * v)) > 1e-7 or not 0.15 < v < 0.85:
            raise Avvis("vekten bør være hel")
        w, v = round(w, 10), round(v, 10)
        V = t.V(w)
        sP = sqrt(V)
        a, b, k = w * w * t.vD, v * v * t.vE, 2 * w * v * t.c
        if rund(rund(a, 6) + rund(b, 6) + rund(k, 6), 6) != rund(V, 6):
            raise Avvis("leddene summerer ikke")
        _stem(100 * sqrt(rund(V, 6)), 100 * sP)
        q = (_data(r, n, t, kob, rf=False) + f"<p>You use only these two and want an expected return of {_ep(T)}. What is the standard deviation of your "
             "portfolio?</p>")
        f2 = [
            (w * t.sD + v * t.sE, T_SNITT),
            (t.sd(v), "The two weights are swapped. The mix would then have another expected return."),
            (sqrt(a + b), T_UTENKOV),
            (t.sd(t.mvp()), "This is the lowest risk you can get. That mix does not have the return you want."),
            (V, T_VARIANS),
            (_rot(a + b + 2 * w * v * t.rho) if kob == "korr" else None, T_RHO),
        ]
        kort = (f"<p><b>{_pct(sP)}.</b> The target gives {brøk} = {_ep(v)} in {n.E} and {_ep(w)} in {n.D}. The variance of this mix is {tall(V, 6)} and the "
                f"root is {_pct(sP)}.</p>")
        full = (HVA_MAAL2 + vektsteg.replace(_pct(v), _ep(v)).replace(_pct(w), _ep(w)) + _kovsteg(t, kob, 2) +
                f"<p><b>Step 3: the variance.</b> {VARFORMEL} = {_varregn(t, w, v)} = {tall(a, 6)} + {tall(b, 6)} {'+' if k >= 0 else MINUS} {tall(abs(k), 6)} "
                f"= {tall(V, 6)}. The root is <b>{_pct(sP)}</b>.</p>"
                f"<p><b>Check.</b> The weighted average of the two standard deviations is {_pct(w * t.sD + v * t.sE)}. The mix must be below it.</p>"
                "<p><b>Remember:</b> the target return fixes the weights. The weights fix the risk.</p>")
        return sporsmal(q, _alt(r, sP, _pct, f2, forst=1), kort, full, tall=tallsvar(**PST))

    # Med risikofri rente: tangentporteføljen er oppgitt.
    w = rund(t.tang(), 2)
    v = round(1 - w, 10)
    if not 0.2 <= w <= 0.8:
        raise Avvis("skjev tangentportefølje")
    EPv = t.E(w)
    sPv = rund(100 * t.sd(w), 1) / 100
    if abs(rund(100 * EPv, 2) - 100 * EPv) > 1e-7:
        raise Avvis("avkastningen har for mange desimaler")
    Sv = (EPv - t.rf) / sPv
    P = (f"<p>The mix of the two with the highest Sharpe ratio is {_ep(w)} {n.D} and {_ep(v)} {n.E}. It has an expected return of {_ep(EPv)} and a standard "
         f"deviation of {_ep(sPv)}.</p>")
    data = _data(r, n, t, kob)
    if form in ("rf", "rfsigma"):
        T = r.choice([5, 5.5, 6, 6.5, 7, 7.5, 8, 9, 10]) / 100
        yv = (T - t.rf) / (EPv - t.rf)
        if not (0.25 <= yv <= 0.85 or 1.1 <= yv <= 1.6):
            raise Avvis("uinteressant andel")
        andel = f"({_ep(T)} − {_ep(t.rf)})/({_ep(EPv)} − {_ep(t.rf)})"
        vto = (T - t.ED) / (t.EE - t.ED)
        start = HVA_MAALF + (f"<p><b>Step 1: the share y in the tangent portfolio.</b> {_ep(T)} = {_ep(t.rf)} + y × ({_ep(EPv)} − {_ep(t.rf)}). So y = {andel} = "
                             f"{_pct(yv)}. " + (f"The rest, {_pct(1 - yv)}, earns the risk-free rate.</p>" if yv < 1 else
                                              f"You borrow {_pct(yv - 1)} of your wealth at the risk-free rate.</p>"))
        if form == "rf":
            svar = yv * v
            q = (data + P + f"<p>You want an expected return of {_ep(T)} at the lowest possible risk. You can borrow and lend at the risk-free rate. How much of your "
                 f"wealth ends up in {n.E}?</p>")
            f2 = [
                (vto if vto > 0 else None, "This mixes the two risky ones only. It hits the target, but with more risk than you need."),
                (yv, "This is the share in the whole tangent portfolio. Only a part of it is in this one."),
                (v, f"This is the weight of {n.E} inside the tangent portfolio. You do not put exactly all your money there."),
                (yv * w, f"This is what ends up in {n.D}."),
                (T / EPv * v, "The risk-free rate is not subtracted when the share is found. The part you keep at the risk-free rate also earns something."),
            ]
            kort = (f"<p><b>{_pct(svar)}.</b> The share in the tangent portfolio is {andel} = {_pct(yv)}. {_stor(n.E)} is {_ep(v)} of it.</p>")
            full = (start + f"<p><b>Step 2: into the two.</b> {_pct(yv)} × {_ep(v)} = <b>{_pct(svar)}</b> in {n.E} and {_pct(yv)} × {_ep(w)} = {_pct(yv * w)} in "
                    f"{n.D}.</p>"
                    f"<p><b>Check.</b> {_pct(yv)} × {_ep(EPv)} {'+' if yv < 1 else MINUS} {_pct(abs(1 - yv))} × {_ep(t.rf)} = {_pct(T)}. The risk is {_pct(yv)} × "
                    f"{_ep(sPv)} = {_pct(yv * sPv)}.</p>"
                    "<p><b>Remember:</b> first the share in the tangent portfolio, then the weights inside it.</p>")
            _stem(rund(100 * yv, 2) * v, 100 * svar)
            return sporsmal(q, _alt(r, svar, _pct, f2, forst=2), kort, full, tall=tallsvar(**PST))
        svar = yv * sPv
        q = (data + P + f"<p>You want an expected return of {_ep(T)}. You can borrow and lend at the risk-free rate. What is the lowest standard deviation you can "
             "have?</p>")
        f2 = [
            (t.sd(1 - vto) if 0 <= vto <= 1.3 else None, "This mixes the two risky ones only. With a risk-free rate you can reach the target with less risk."),
            (sPv, "This is the risk of the tangent portfolio itself. It has another expected return than your target."),
            (T / EPv * sPv, "The risk-free rate is not subtracted when the share is found."),
            (t.sd(t.mvp()), "This is the lowest risk with the two risky ones, whatever the return. It does not hit your target."),
            (T / Sv, "The target return is divided by the Sharpe ratio. Use the part of it above the risk-free rate."),
        ]
        kort = (f"<p><b>{_pct(svar)}.</b> Mix the tangent portfolio with the risk-free asset. The share is {andel} = {_pct(yv)}, so the risk is {_pct(yv)} × "
                f"{_ep(sPv)}.</p>")
        full = (start + f"<p><b>Step 2: the risk.</b> The risk-free part has none. So the risk is {_pct(yv)} × {_ep(sPv)} = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>Same answer with the Sharpe ratio.</b> The tangent portfolio has ({_ep(EPv)} − {_ep(t.rf)})/{_ep(sPv)} = {_s3(Sv)}. The return above the "
                f"risk-free rate divided by it: ({_ep(T)} − {_ep(t.rf)})/{_s3(Sv)}. That gives the same number.</p>"
                "<p><b>Remember:</b> with a risk-free rate, the least risky way to any target goes through the tangent portfolio.</p>")
        _stem(rund(100 * yv, 2) * sPv, 100 * svar)
        return sporsmal(q, _alt(r, svar, _pct, f2, forst=1), kort, full, tall=tallsvar(**PST))
    if form == "beste":
        sT = r.choice([6, 7, 8, 9, 10, 11, 12, 15, 18, 20]) / 100
        yv = sT / sPv
        if not (0.4 <= yv <= 0.88 or 1.12 <= yv <= 1.6):
            raise Avvis("uinteressant andel")
        svar = t.rf + yv * (EPv - t.rf)
        q = (data + P + f"<p>You accept a standard deviation of exactly {_ep(sT)}. You can borrow and lend at the risk-free rate. What is the highest expected return "
             "you can get?</p>")
        f2 = [
            (EPv, "This is the return of the tangent portfolio itself. It has another risk than the one you accept."),
            (yv * EPv, "The risk-free part is forgotten. " + ("The rest of your money earns the risk-free rate." if yv < 1 else "The loan costs interest.")),
            (yv * (EPv - t.rf), "The risk-free rate is not added back. This is only the return above it."),
            (sT * EPv / sPv + t.rf, "The whole return of the tangent portfolio is multiplied by the share. Then the risk-free rate is added on top. It is counted "
                                    "twice."),
            (t.ED if t.sD > sT else None, f"This is {n.D} alone. It does not have the risk you accept. It also lies below the best line."),
        ]
        kort = (f"<p><b>{_pct(svar)}.</b> The tangent portfolio has a Sharpe ratio of ({_ep(EPv)} − {_ep(t.rf)})/{_ep(sPv)} = {_s3(Sv)}. Risk pays that much for each "
                f"unit: {_ep(t.rf)} + {_ep(EPv - t.rf)} × {_ep(sT)}/{_ep(sPv)}.</p>")
        full = (HVA_MAALF +
                f"<p><b>Step 1: how much of the tangent portfolio?</b> The risk-free part has no risk. So the share is {_ep(sT)}/{_ep(sPv)} = {_pct(yv)}"
                + (f". You borrow {_pct(yv - 1)} of your wealth" if yv > 1 else f" and {_pct(1 - yv)} stays at the risk-free rate") + ".</p>"
                f"<p><b>Step 2: the return.</b> {_ep(t.rf)} + {_pct(yv)} × ({_ep(EPv)} − {_ep(t.rf)}) = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>Same answer with the Sharpe ratio.</b> It is {_s3(Sv)}. Return = {_ep(t.rf)} + {_s3(Sv)} × {_ep(sT)}. That is the capital allocation line.</p>"
                "<p><b>Remember:</b> the share is the risk you want divided by the risk of the tangent portfolio.</p>")
        _stem(100 * t.rf + rund(100 * yv, 2) * (EPv - t.rf), 100 * svar)
        return sporsmal(q, _alt(r, svar, _pct, f2, forst=2, avst=0.0016), kort, full, tall=tallsvar(**PST))

    # spart: hvor mye lavere risiko med r_f enn uten, for samme mål
    vto = r.choice([0.6, 0.7, 0.75, 0.8, 0.9, 0.1, 0.2, 0.25, 0.3])
    T = t.ED + vto * (t.EE - t.ED)
    if abs(rund(100 * T, 2) - 100 * T) > 1e-7:
        raise Avvis("målet har for mange desimaler")
    a = round(1 - vto, 10)
    s1 = t.sd(a)
    yv = (T - t.rf) / (EPv - t.rf)
    s2 = yv * sPv
    svar = s1 - s2
    if svar < 0.012 or yv < 0.3:
        raise Avvis("for liten forskjell")
    _siffer(svar, lambda rd: _Avr(t, kob, rd).sd(a, vto) - rd(rd(yv) * sPv), abs_=0.0006)
    vis = lambda z: tall(round(100 * z, 9), 2) + " percentage points"
    q = (data + P + f"<p>You want an expected return of {_ep(T)}. By how many percentage points does your standard deviation fall if you may borrow and lend at the risk-free "
         "rate, compared with using only the two risky ones?</p>")
    f2 = [
        (s1, "This is the risk without the risk-free rate. The question asks how much it falls."),
        (s2, "This is the risk with the risk-free rate. The question asks how much it falls."),
        (abs(s1 - sPv), "The mix is compared with the tangent portfolio itself. That one has another expected return than your target."),
        (abs(a * t.sD + vto * t.sE - s2), "The risk of the two risky ones is averaged. That is only right when the correlation is 1."),
        (0.0, "This says that the risk-free rate does not help. It does, unless your target happens to be the return of the tangent portfolio."),
    ]
    V = t.V(a)
    kort = (f"<p><b>{vis(svar)}.</b> Without the risk-free rate you need {_ep(a)} {n.D} and {_ep(vto)} {n.E}, with a risk of {_pct(s1)}. With it you put {_pct(yv)} in the "
            f"tangent portfolio, with a risk of {_pct(s2)}.</p>")
    full = (HVA_MAALF +
            f"<p><b>Step 1: without the risk-free rate.</b> {n.kall}Only one mix has the target return: {WE} = ({_ep(T)} − {_ep(t.ED)})/({_ep(t.EE)} − {_ep(t.ED)}) = "
            f"{_ep(vto)}. " + (f"The covariance is {_kovlinje(t).split(' = ', 1)[1]}. " if kob == "korr" else "") +
            f"The variance is {_varregn(t, a, vto)} = {tall(V, 6)}, so the risk is {_pct(s1)}.</p>"
            f"<p><b>Step 2: with it.</b> The share in the tangent portfolio is ({_ep(T)} − {_ep(t.rf)})/({_ep(EPv)} − {_ep(t.rf)}) = {_pct(yv)}. The risk is {_pct(yv)} × "
            f"{_ep(sPv)} = {_pct(s2)}.</p>"
            f"<p><b>Step 3: the difference.</b> {_pct(s1)} − {_pct(s2)} = <b>{vis(svar)}</b>.</p>"
            "<p><b>Why it helps.</b> The risk-free rate gives you one more building block. The straight line through the tangent portfolio lies above the curve everywhere "
            "except where they touch.</p>"
            "<p><b>Remember:</b> same return, less risk. That is what the risk-free asset buys you.</p>")
    _stem(rund(100 * s1, 2) - rund(100 * s2, 2), 100 * svar)
    _stem(rund(100 * yv, 2) * sPv, 100 * s2)
    return sporsmal(q, _alt(r, svar, vis, f2, forst=1, avst=0.0025), kort, full, tall=tallsvar(skala=100, enhet="percentage points", rel=0.002, abs=0.061))


# ---------------------------------------------------------------------------
# marko-endelig · endelige vekter: y* ganger tangentvektene
# ---------------------------------------------------------------------------
H_ENDE = hjelp3(
    "This is about the whole portfolio of an investor: how much of all her money ends up in each fund and in the risk-free asset.",
    f"First y* = ({EP} − {RF})/(Aσ<sub>P</sub>²), where P is the tangent portfolio and A is the risk aversion. It is on the formula sheet. Final weight "
    f"of an asset = y* × its weight in P. The rest, 1 − y*, is at {RF}.",
    "<p><b>Step 1: find the tangent portfolio</b> if it is not given. It is the same for everybody.</p>"
    "<p><b>Step 2: find its expected return and its variance.</b></p>"
    "<p><b>Step 3: calculate y*,</b> the share of her money in the tangent portfolio. This is where risk aversion enters.</p>"
    "<p><b>Step 4: multiply y* by each tangent weight.</b> What is left is lent out or borrowed.</p>"
    "<p><b>Watch out:</b> y* above 100% means a loan. The final weights, with the loan as a negative weight, still sum to 100%.</p>")

HVA_ENDE = ("<p><b>Two separate decisions.</b> First you find the best mix of the risky assets. That is the tangent portfolio. It does not depend on who "
            "you are. Then you decide how much of your money to put in it. That depends on how much you dislike risk. So two investors hold the same "
            "risky mix, only in different amounts.</p>")


def _los3(C, R):
    """Løser C·z = R for tre aktiva (Gauss med pivotering)."""
    M = [list(C[i]) + [R[i]] for i in range(3)]
    for i in range(3):
        p = max(range(i, 3), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        for k in range(3):
            if k != i:
                f = M[k][i] / M[i][i]
                M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    return [M[i][3] / M[i][i] for i in range(3)]


def _vekt3(d, mvp=False):
    z = _los3(d.C, [1.0] * 3 if mvp else [e - d.rf for e in d.E_])
    s = sum(z)
    if abs(s) < 1e-9:
        raise Avvis("ingen tangentportefølje")
    return [x / s for x in z]


def _pv(x):
    """Vekt i prosent i kortest form, med minus foran negative: −15%."""
    return _ep(x) if x >= 0 else MINUS + _ep(-x)


def _pp(x, d=2):
    """Prosent i parentes når tallet er negativt."""
    return f"({_pct(x, d)})" if x < 0 else _pct(x, d)


@_fam("marko-endelig", ["vektE", "rf", "tre", "lan", "regn", "to", "kroner", "helt", "treshort", "lanpros"],
      tittel="Final weights: y* times the tangent portfolio", hjelp=H_ENDE)
def _(r, form):
    who = r.choice(["Ingrid", "Sigrid", "Astrid", "Kari", "Nora", "Hanne"])
    A = r.choice([2, 2.5, 3, 4, 5, 6, 8])
    tre = form in ("tre", "treshort")
    if tre:
        d = _tre(r)
        w = [rund(x, 2) for x in _vekt3(d)]
        if abs(sum(w) - 1) > 1e-9 or max(abs(x) for x in w) > 1.3 or min(abs(x) for x in w) < 0.05:
            raise Avvis("skjeve tangentvekter")
        if (form == "treshort") != (min(w) < 0):
            raise Avvis("feil fortegn for formen")
        navn = ["fund A", "fund B", "fund C"]
        E_, rf, sPx = d.E(w), d.rf, sqrt(d.V(w))
        tab = _tab(["", "Fund A", "Fund B", "Fund C"], [["Weight in the tangent portfolio"] + [_pv(x) for x in w]])
    else:
        n = _navn(r)
        t = _to(r, [0.0] if form == "helt" else [-0.2, -0.1, 0.1, 0.2, 0.3, 0.4])
        x = t.tang()
        w = [rund(x, 2), round(1 - rund(x, 2), 10)] if form != "helt" else [x, 1 - x]
        if not 0.2 <= w[0] <= 0.8:
            raise Avvis("skjev tangentportefølje")
        navn, E_, rf, sPx = [n.D, n.E], t.E(w[0]), t.rf, t.sd(w[0])
    egen = form in ("regn", "helt")                                     # studenten regner ut E(r_P) og σ_P selv
    sPv = sPx if egen else rund(100 * sPx, 1) / 100
    R = E_ - rf
    y = R / (A * sPv ** 2)
    if form != "helt" and abs(rund(100 * E_, 2) - 100 * E_) > 1e-7:
        raise Avvis("avkastningen har for mange desimaler")
    laner = form in ("lan", "lanpros")

    def yr(rd, A_=A):
        """y* når både Aσ² og svaret rundes underveis."""
        return rd(R / rd(A_ * rd(sPv ** 2)))
    if laner and not 1.12 <= y <= 2.2 or not laner and form not in ("tre", "treshort") and not 0.25 <= y <= 0.92 \
            or tre and not (0.3 <= y <= 0.92 or 1.1 <= y <= 1.9):
        raise Avvis("uinteressant y*")
    s2 = sPv ** 2
    if egen:
        s2v = rund(s2, 6)
        _stem(100 * R / (A * s2v), 100 * y)
    else:
        s2v = s2
    ystykke = f"({_ep(E_) if not egen else _pct(E_, 3) if form == 'helt' else _ep(E_)} − {_ep(rf)})/({_et(A)} × {_et(s2v, 0, 6) if egen else _et(sPv) + '²'})"
    ysteg = (f"y* = ({EP} − {RF})/(Aσ<sub>P</sub>²) = {ystykke} = {_pct(y)}")
    rest = 1 - y
    restord = f"{_pct(rest)} stays at the risk-free rate" if rest > 0 else f"she borrows {_pct(-rest)} of her wealth at the risk-free rate"
    inv = f"<p>{who} has a risk aversion of A = {_et(A)}. She can borrow and lend at the risk-free rate of {_ep(rf)}.</p>"

    def oppgitt():
        """Tangentporteføljen med forventet avkastning og σ."""
        if tre:
            return ("<p>Solver gives this mix of three funds with the highest Sharpe ratio:</p>" + tab +
                    f"<p>It has an expected return of {_ep(E_)} and a standard deviation of {_ep(sPv)}.</p>")
        return (f"<p>The mix of {navn[0]} and {navn[1]} with the highest Sharpe ratio is {_ep(w[0])} {navn[0]} and {_ep(w[1])} {navn[1]}. It has an expected "
                f"return of {_ep(E_)} and a standard deviation of {_ep(sPv)}.</p>")

    def yfeller(m):
        """Feller i y*, ført videre med faktoren m (vekten i P eller 1)."""
        return [
            (R / s2 * m, "Risk aversion is left out of the denominator. A higher A must give less in the risky mix."),
            (R / (A * sPv) * m, "The standard deviation is not squared in the denominator."),
            (E_ / (A * s2) * m, "The risk-free rate is not subtracted from the expected return."),
            (R / (0.5 * A * s2) * m, "The ½ from the utility function is put in the denominator. It cancels against the 2 when you find the maximum."),
        ]

    if form in ("rf", "lan", "lanpros"):
        _siffer(abs(1 - y), lambda rd: abs(1 - yr(rd)), abs_=0.0005)
        if form == "lan":
            W = r.choice([400_000, 500_000, 800_000, 1_000_000, 1_500_000])
            svar, vis, tol = (y - 1) * W, _nok, tallsvar(enhet="NOK", rel=0.002, abs=0.0011 * W)
            q = oppgitt() + inv + f"<p>She has {_nok(W)} of her own. How much does she borrow?</p>"
            f = [((a - 1) * W, b) for a, b in yfeller(1)] + [
                (y * W, "This is everything she puts in the risky mix. Her own money is part of it."),
                ((y - 1) / y * W, "The loan is measured against the whole position. Measure it against her own money."),
            ]
            f = [(a, b) for a, b in f if a > 0]
            kort = (f"<p><b>{_nok(svar)}.</b> y* = {ystykke} = {_pct(y)}. That is {_pct(y - 1)} more than her own money. Multiply by {_nok(W)}.</p>")
            slutt = (f"<p><b>Step 2: the loan.</b> She wants {_pct(y)} of {_nok(W)} = {_nok(y * W)} in the risky mix. She has {_nok(W)}. So she borrows "
                     f"<b>{_nok(svar)}</b>.</p>"
                     f"<p><b>Check.</b> The weight at the risk-free rate is 1 − {_pct(y)} = {_pct(1 - y)}. The minus sign means a loan.</p>")
            avst = 1
        else:
            svar, vis, tol = (y - 1, _pct, tallsvar(**PST)) if form == "lanpros" else (1 - y, _pct, tallsvar(**PST))
            if form == "lanpros":
                q = oppgitt() + inv + "<p>How much does she borrow, as a percentage of her own wealth?</p>"
                f = [(a - 1, b) for a, b in yfeller(1)] + [
                    (y, "This is everything she puts in the risky mix, measured against her own wealth. The loan is what goes beyond 100%."),
                    ((y - 1) / y, "The loan is measured against the whole position. Measure it against her own wealth."),
                ]
                f = [(a, b) for a, b in f if a > 0]
                slutt = (f"<p><b>Step 2: the loan.</b> She puts {_pct(y)} of her wealth in the risky mix, but she only has 100%. She borrows {_pct(y)} − 100% = "
                         f"<b>{_pct(svar)}</b>.</p>"
                         f"<p><b>Check.</b> The final weights are {_pct(y * w[0])} in {navn[0]}, {_pct(y * w[1])} in {navn[1]} and {_pct(1 - y)} at the risk-free rate. "
                         "They sum to 100%.</p>")
                kort = f"<p><b>{_pct(svar)}.</b> y* = {ystykke} = {_pct(y)}. Everything above 100% is borrowed.</p>"
                _stem(rund(100 * y * w[0], 2) + rund(100 * y * w[1], 2) + rund(100 * (1 - y), 2), 100)
            else:
                q = oppgitt() + inv + "<p>How much of her wealth does she keep at the risk-free rate?</p>"
                f = [(y, "This is the share in the risky mix. The rest is at the risk-free rate.")] + [(1 - a, b) for a, b in yfeller(1)] + [
                    (y * w[0], f"This is what ends up in {navn[0]}."), (y * w[1], f"This is what ends up in {navn[1]}.")]
                f = [(a, b) for a, b in f if 0 < a < 1.5]
                slutt = (f"<p><b>Step 2: the rest.</b> 1 − {_pct(y)} = <b>{_pct(svar)}</b> at the risk-free rate.</p>"
                         f"<p><b>Check.</b> The final weights are {_pct(y * w[0])} in {navn[0]}, {_pct(y * w[1])} in {navn[1]} and {_pct(1 - y)} at the risk-free rate. "
                         "They sum to 100%.</p>")
                kort = f"<p><b>{_pct(svar)}.</b> y* = {ystykke} = {_pct(y)} goes in the risky mix. The rest stays at the risk-free rate.</p>"
                _stem(rund(100 * y * w[0], 2) + rund(100 * y * w[1], 2) + rund(100 * (1 - y), 2), 100)
            avst = 0.0011
        full = (HVA_ENDE + f"<p><b>Step 1: the share in the risky mix.</b> {ysteg}.</p>" + slutt +
                "<p><b>Remember:</b> y* first. What is left of 100% is lent out, or borrowed when it is negative.</p>")
        return sporsmal(q, _alt(r, svar, vis, f, forst=1, avst=avst), kort, full, tall=tol)

    if form == "to":
        A2 = r.choice([a for a in (2, 2.5, 3, 4, 5, 6, 8, 10) if a >= A + 1.5] or [10])
        y2 = R / (A2 * s2)
        svar = (y - y2) * w[1]
        if svar < 0.05:
            raise Avvis("for liten forskjell")
        _siffer(svar, lambda rd: rd(yr(rd) * w[1]) - rd(yr(rd, A2) * w[1]), rel=0.004, abs_=0.0008)
        _stem(rund(100 * y * w[1], 2) - rund(100 * y2 * w[1], 2), 100 * svar)
        vis = lambda z: tall(round(100 * z, 9), 2) + " percentage points"
        q = (oppgitt() + f"<p>Both {who} and Tuva can borrow and lend at the risk-free rate of {_ep(rf)}. {who} has a risk aversion of A = {_et(A)} and Tuva has A = "
             f"{_et(A2)}.</p><p>How many percentage points more of her wealth does {who} have in {navn[1]} than Tuva?</p>")
        f = [
            (y - y2, f"This is the difference in the whole risky mix. Only a part of it is in {navn[1]}."),
            (0.0, "The mix of the two risky ones is the same for both. But they put different amounts in it, so the final weights differ."),
            (y * w[1], f"This is the final weight of {who}. The question asks for the difference between the two."),
            ((y - y2) * w[0], f"This is the difference in {navn[0]}."),
            ((R / (A * sPv) - R / (A2 * sPv)) * w[1], "The standard deviation is not squared in the denominator."),
        ]
        kort = (f"<p><b>{vis(svar)}.</b> {who} puts {_pct(y)} in the risky mix and Tuva {_pct(y2)}. {_stor(navn[1])} is {_ep(w[1])} of the mix for both. That gives "
                f"{_pct(y * w[1])} against {_pct(y2 * w[1])}.</p>")
        full = (HVA_ENDE + f"<p><b>Step 1: {who}.</b> {ysteg}. Her weight in {navn[1]} is {_pct(y)} × {_ep(w[1])} = {_pct(y * w[1])}.</p>"
                f"<p><b>Step 2: Tuva.</b> Only A changes: y* = ({_ep(E_)} − {_ep(rf)})/({_et(A2)} × {_et(sPv)}²) = {_pct(y2)}. Her weight in {navn[1]} is {_pct(y2)} × "
                f"{_ep(w[1])} = {_pct(y2 * w[1])}.</p>"
                f"<p><b>Step 3: the difference.</b> {_pct(y * w[1])} − {_pct(y2 * w[1])} = <b>{vis(svar)}</b>.</p>"
                f"<p><b>What they have in common.</b> The two hold {navn[0]} and {navn[1]} in the same proportions. Their portfolios have the same Sharpe ratio. Only the "
                "amount differs.</p>"
                "<p><b>Remember:</b> A enters once, in y*. The tangent weights are the same for both.</p>")
        return sporsmal(q, _alt(r, svar, vis, f, forst=1, avst=0.0025), kort, full,
                        tall=tallsvar(skala=100, enhet="percentage points", rel=0.004, abs=0.081))

    # Vekten eller beløpet i ett fond.
    if tre:
        i = r.choice([k for k in range(3) if (w[k] < 0) == (form == "treshort")])
    else:
        i = 1 if form in ("vektE", "helt", "regn") else r.choice([0, 1])
    m = w[i]
    svar = y * m
    if abs(svar) < 0.06:
        raise Avvis("for liten vekt")
    if not egen:
        _siffer(svar, lambda rd: rd(yr(rd) * m), abs_=0.0005)
    annen = [k for k in range(len(w)) if k != i]
    f = [
        (m, f"This is the weight inside the tangent portfolio. She puts {'less' if y < 1 else 'more'} than all her own money in it."),
        (y, f"This is the share in the whole risky mix. Only a part of it is in {navn[i]}."),
    ] + yfeller(m) + [(y * w[k], f"This is what ends up in {navn[k]}.") for k in annen]
    if form == "kroner":
        W = r.choice([400_000, 500_000, 800_000, 1_000_000, 1_500_000, 2_000_000])
        q = oppgitt() + inv + f"<p>She has {_nok(W)}. How much ends up in {navn[i]}?</p>"
        kort = (f"<p><b>{_nok(svar * W)}.</b> y* = {ystykke} = {_pct(y)}. {_stor(navn[i])} is {_pv(m)} of the risky mix, so its final weight is {_pct(svar)}. Multiply by "
                f"{_nok(W)}.</p>")
        full = (HVA_ENDE + f"<p><b>Step 1: the share in the risky mix.</b> {ysteg}.</p>"
                f"<p><b>Step 2: the final weight.</b> {_pct(y)} × {_pv(m)} = {_pct(svar)} in {navn[i]}.</p>"
                f"<p><b>Step 3: the amount.</b> {_pct(svar)} of {_nok(W)} is <b>{_nok(svar * W)}</b>.</p>"
                f"<p><b>Check.</b> In {navn[annen[0]]} she puts {_nok(y * w[annen[0]] * W)} and at the risk-free rate {_nok((1 - y) * W)}. The three amounts sum to "
                f"{_nok(W)}.</p>"
                "<p><b>Remember:</b> y* × weight in the tangent portfolio × wealth.</p>")
        if rund(svar * W) + rund(y * w[annen[0]] * W) + rund((1 - y) * W) != W:
            raise Avvis("beløpene summerer ikke")
        _stem(rund(100 * y, 2) * m, 100 * svar)
        return sporsmal(q, _alt(r, svar * W, _nok, [(a * W, b) for a, b in f], forst=2, avst=1), kort, full,
                        tall=tallsvar(enhet="NOK", rel=0.002, abs=0.00055 * W))

    if egen:
        # To aktiva der studenten selv finner E(r_P) og σ_P (og vektene når formen er «helt»).
        data = _data(r, n, t, "korr").replace("The correlation between the two is 0.", "The two are uncorrelated.")
        V = rund(t.V(w[0]), 6)
        if form == "helt":
            q = (data + f"<p>{who} has a risk aversion of A = {_et(A)} and can borrow and lend at the risk-free rate. How much of her wealth ends up in {navn[1]} when her "
                 "utility is as high as possible?</p>")
            a_, c_ = t.RD * t.vE, t.RE * t.vD
            st1 = (f"<p><b>Step 1: the tangent weights.</b> {n.kall}With zero covariance the formula is short: {WD} = {_et(t.RD)} × {_et(t.vE)}/({_et(t.RD)} × "
                   f"{_et(t.vE)} + {_et(t.RE)} × {_et(t.vD)}) = {tall(a_, 6)}/{tall(a_ + c_, 6)} = {_pct(w[0])} and {WE} = {_pct(w[1])}.</p>")
            avk = f"{_pct(w[0])} × {_ep(t.ED)} + {_pct(w[1])} × {_ep(t.EE)} = {_pct(E_, 3)}"
            var = f"{_et(rund(w[0], 4))}² × {_et(t.vD)} + {_et(rund(w[1], 4))}² × {_et(t.vE)} = {tall(V, 6)}"
            if rund(rund(w[0], 4) ** 2 * t.vD + rund(w[1], 4) ** 2 * t.vE, 6) != V:
                raise Avvis("variansen vises unøyaktig")
            _stem(100 * (rund(100 * E_, 3) / 100 - rf) / (A * V), 100 * y)
            kontroll = (f"<p><b>Short check for uncorrelated assets.</b> The final weight is the risk premium divided by A times the variance: "
                        f"{_et(t.RE)}/({_et(A)} × {_et(t.vE)}) = {_pct(t.RE / (A * t.vE))}. The same.</p>")
        else:
            q = (data + f"<p>The mix of the two with the highest Sharpe ratio is {_ep(w[0])} {navn[0]} and {_ep(w[1])} {navn[1]}.</p>"
                 f"<p>{who} has a risk aversion of A = {_et(A)} and can borrow and lend at the risk-free rate. How much of her wealth ends up in {navn[1]}?</p>")
            st1 = (f"<p><b>Step 1: the tangent weights.</b> They are given: {_ep(w[0])} and {_ep(w[1])}. {n.kall}{_kovlinje(t)}.</p>")
            avk = f"{_ep(w[0])} × {_ep(t.ED)} + {_ep(w[1])} × {_ep(t.EE)} = {_ep(E_)}"
            var = f"{_varregn(t, w[0], w[1])} = {tall(V, 6)}"
            kontroll = (f"<p><b>Check.</b> She also has {_pct(y * w[0])} in {navn[0]} and {_pct(1 - y)} at the risk-free rate. The three sum to 100%.</p>")
            _stem(rund(100 * y * w[0], 2) + rund(100 * svar, 2) + rund(100 * (1 - y), 2), 100)
        _stem(rund(100 * y, 2) * rund(w[1], 4), 100 * svar)
        kort = (f"<p><b>{_pct(svar)}.</b> The tangent portfolio has {_pct(w[0]) if form == 'helt' else _ep(w[0])} and {_pct(w[1]) if form == 'helt' else _ep(w[1])}, an "
                f"expected return of {_pct(E_)} and a variance of {tall(V, 6)}. y* = {_pct(y)}. Multiply by the weight in {navn[1]}.</p>")
        full = (HVA_ENDE + st1 +
                f"<p><b>Step 2: its return and variance.</b> {EP} = {avk}. {SP}² = {var}.</p>"
                f"<p><b>Step 3: y*.</b> {ysteg}.</p>"
                f"<p><b>Step 4: the final weight.</b> {_pct(y)} × {_pct(w[1]) if form == 'helt' else _ep(w[1])} = <b>{_pct(svar)}</b> in {navn[1]}.</p>" + kontroll +
                "<p><b>Remember:</b> tangent weights, then return and variance, then y*, then multiply.</p>")
        # σ_P² er liten, så en avrunding til tre desimaler på σ_P flytter svaret opp mot én prosent.
        return sporsmal(q, _alt(r, svar, _pct, f, forst=2, rel=0.03), kort, full, tall=tallsvar(skala=100, enhet="%", rel=0.011, abs=0.061))

    q = oppgitt() + inv + f"<p>What is the final weight of {navn[i]} in her whole portfolio?</p>"
    _stem(rund(100 * y, 2) * m, 100 * svar)
    sl = [_pct(y * x) for x in w]
    kort = (f"<p><b>{_pct(svar)}.</b> y* = {ystykke} = {_pct(y)}. Multiply by the weight inside the tangent portfolio, {_pv(m)}.</p>")
    full = (HVA_ENDE + f"<p><b>Step 1: the share in the risky mix.</b> {ysteg}.</p>"
            f"<p><b>Step 2: the final weight.</b> {_pct(y)} × {'(' + _pv(m) + ')' if m < 0 else _pv(m)} = <b>{_pct(svar)}</b>" +
            (". It is negative, so she sells this fund short" if m < 0 else "") + ".</p>"
            f"<p><b>Check.</b> She also has {_og([f'{_pct(y * w[k])} in {navn[k]}' for k in annen])}. At the risk-free rate she has {_pct(1 - y)}"
            f"{', a loan' if y > 1 else ''}. Together they sum to 100%.</p>"
            "<p><b>Remember:</b> the final weight is y* times the weight in the tangent portfolio.</p>")
    if rund(sum(rund(100 * y * x, 2) for x in w) + rund(100 * (1 - y), 2), 2) != 100:
        raise Avvis("vektene summerer ikke")
    if m < 0:
        f = [(a, b) for a, b in f if a < 0 or b.startswith("This is the share")] + [(-svar, "The minus sign is lost. A negative tangent weight gives a negative final "
                                                                                            "weight.")]
    return sporsmal(q, _alt(r, svar, _pct, f, forst=2), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# marko-optimal · kan disse vektene være optimale?
# ---------------------------------------------------------------------------
H_OPT = hjelp3(
    "This is about a finished portfolio: could it be the best one for anybody? You do not need to know the risk aversion of the investor to say no.",
    "With a risk-free rate, everybody holds y × the tangent weights in the risky assets and 1 − y at the risk-free rate. So the risky weights must have the "
    f"same proportions as the tangent portfolio. Risk aversion only decides y, through y* = ({EP} − {RF})/(Aσ<sub>P</sub>²).",
    "<p><b>Step 1: find y.</b> It is 100% minus the weight at the risk-free rate. A loan makes it larger than 100%.</p>"
    "<p><b>Step 2: multiply the tangent weights by y.</b> This is what an optimal portfolio with the same risk-free share looks like.</p>"
    "<p><b>Step 3: compare with the weights you are given.</b> All of them must match.</p>"
    "<p><b>Step 4: if A is asked,</b> solve the formula for y* for A.</p>"
    "<p><b>Watch out:</b> weights that sum to 100% prove nothing. Every portfolio does that.</p>")

HVA_OPT = ("<p><b>What an optimal portfolio looks like.</b> Everybody who can borrow and lend at the risk-free rate wants the highest Sharpe ratio. So they hold the "
           "tangent portfolio, scaled up or down. The scale y is personal. The proportions between the risky assets are not.</p>")


def _hold(c0, navn, vekter):
    """«She has 30% at the risk-free rate, 45% in fund A and 25% in fund B», eller et lån når c0 er negativ."""
    resten = [f"{_pv(x)} in {m}" for x, m in zip(vekter, navn)]
    if c0 < 0:
        return f"She borrows {_ep(-c0)} of her wealth and has {_og(resten)}"
    return "She has " + _og([f"{_pv(c0)} at the risk-free rate"] + resten)


@_fam("marko-optimal", ["nei", "A", "ja", "flytt", "nei3", "skal", "regn", "jalan", "Alan"],
      tittel="Can this portfolio be optimal?", hjelp=H_OPT)
def _(r, form):
    who = r.choice(["Ingrid", "Sigrid", "Astrid", "Kari", "Nora", "Hanne"])
    tre = form in ("nei3", "skal", "jalan")
    if tre:
        d = _tre(r)
        w = [rund(x, 2) for x in _vekt3(d)]
        if abs(sum(w) - 1) > 1e-9 or max(abs(x) for x in w) > 1.2 or min(abs(x) for x in w) < 0.08:
            raise Avvis("skjeve tangentvekter")
        if form == "nei3" and min(w) > 0 or form == "skal" and min(w) < 0:
            raise Avvis("feil fortegn for formen")
        navn = ["fund A", "fund B", "fund C"]
        oppgitt = ("<p>Solver gives these weights for the mix of three funds with the highest Sharpe ratio:</p>"
                   + _tab(["", "Fund A", "Fund B", "Fund C"], [["Tangent portfolio"] + [_pv(x) for x in w]]))
    else:
        n = _navn(r)
        t = _to(r, [-0.2, -0.1, 0.1, 0.2, 0.3, 0.4])
        w0 = rund(t.tang(), 2)
        w = [w0, round(1 - w0, 10)]
        if not 0.25 <= w0 <= 0.75 or abs(w0 - 0.5) < 0.04:
            raise Avvis("skjev tangentportefølje")
        navn = [n.D, n.E]
        oppgitt = f"<p>The mix of {navn[0]} and {navn[1]} with the highest Sharpe ratio is {_ep(w[0])} {navn[0]} and {_ep(w[1])} {navn[1]}.</p>"
    husk = "<p><b>Remember:</b> divide the risky weights by y. If you get the tangent weights, the portfolio can be optimal. If not, it cannot.</p>"
    SPM = "<p>Can this be an optimal portfolio for some level of risk aversion?</p>"

    if form in ("ja", "nei", "nei3", "jalan"):
        y = r.choice([1.2, 1.25, 1.3, 1.4, 1.5]) if form == "jalan" else r.choice([0.4, 0.5, 0.6, 0.7, 0.75, 0.8])
        c0 = round(1 - y, 10)
        rett = [round(y * x, 10) for x in w]
        if any(abs(rund(100 * x, 1) - 100 * x) > 1e-7 for x in rett):
            raise Avvis("for mange desimaler")
        har = list(rett)
        if form in ("nei", "nei3"):
            i, j = (0, 1) if not tre else r.choice([(0, 1), (1, 2), (0, 2), (1, 0), (2, 1), (2, 0)])
            g = r.choice([0.06, 0.08, 0.1, 0.12]) * r.choice([1, -1])
            har = [rund(x, 2) for x in rett]
            har[i], har[j] = round(har[i] + g, 10), round(har[j] - g, 10)
            if abs(sum(har) - y) > 1e-9 or min(abs(x) for x in har) < 0.03 or any(a * b < 0 for a, b in zip(har, rett)):
                raise Avvis("dårlige vekter")
        if abs(har[0] - har[1]) < 1e-9:
            raise Avvis("like vekter skjuler poenget")
        q = oppgitt + f"<p>{who} can borrow and lend at the risk-free rate. {_hold(c0, navn, har)}.</p>" + SPM
        rekke = "".join(f"<tr><td>{_stor(m)}</td><td class=\"n\">{_pv(a)}</td><td class=\"n\">{_ep(y)} × {'(' + _pv(a) + ')' if a < 0 else _pv(a)} = {_pv(b)}</td>"
                        f"<td class=\"n\">{_pv(c)}</td></tr>" for m, a, b, c in zip(navn, w, rett, har))
        tab = ('<table class="data"><tr><th></th><th class="n">Tangent weight</th><th class="n">Should have</th><th class="n">Has</th></tr>' + rekke + "</table>")
        ystart = (f"<p><b>Step 1: her y.</b> She {'has' if c0 > 0 else 'borrows'} {_ep(abs(c0))} at the risk-free rate, so y = 100% " +
                  (f"− {_ep(c0)}" if c0 > 0 else f"+ {_ep(-c0)}") + f" = {_ep(y)}.</p><p><b>Step 2: scale the tangent weights.</b> Multiply each of them by y.</p>" + tab)
        if form in ("ja", "jalan"):
            alt = [
                R("Yes, the risky weights have the same proportions as the tangent portfolio"),
                F("Yes, because all the weights together sum to 100%", "Every portfolio sums to 100%, also the bad ones. The proportions between the risky assets are what "
                                                                      "matters."),
                F("No, none of the risky weights is equal to the weight in the tangent portfolio" if form == "ja" else
                  "No, an investor who borrows money does not hold an optimal portfolio",
                  "They should not be equal. Risk-free money scales all the risky weights down by the same factor." if form == "ja" else
                  "A loan is fine for someone with low risk aversion. She then scales the tangent portfolio up."),
                F("No, the best choice for everybody is to hold only the tangent portfolio" if form == "ja" else
                  "No, a weight above 100% in the risky funds together is never optimal",
                  "The tangent portfolio alone is best for one level of risk aversion only. Others mix it with the risk-free asset." if form == "ja" else
                  "The risky weights can sum to more than 100% when she borrows. That is the same as y* above 100%."),
            ]
            kort = (f"<p><b>Yes.</b> She has y = {_ep(y)}. Multiply the tangent weights by it: {_og([_pv(x) for x in rett])}. That is exactly what she holds. It is "
                    "optimal for the investor whose y* is this number.</p>")
            slutt = ("<p><b>Step 3: compare.</b> The last two columns are the same. She holds the tangent portfolio, only " +
                     ("less than all her money" if y < 1 else "more than her own money") + " in it.</p>"
                     f"<p><b>Which risk aversion?</b> The one that gives y* = {_ep(y)}. " +
                     ("A more careful investor would keep more at the risk-free rate.</p>" if y < 1 else "It must be low, since she borrows to take more risk.</p>"))
        else:
            hoy = max(range(len(w)), key=lambda k: har[k] - rett[k])
            alt = [
                R("No, the risky weights have other proportions than the tangent portfolio"),
                F("Yes, because all the weights together sum to 100%", "Every portfolio sums to 100%, also the bad ones. Compare the proportions between the risky assets."),
                F("Yes, for an investor who is careful enough to keep some money at the risk-free rate",
                  "Risk aversion explains how much she keeps at the risk-free rate. It cannot explain why the risky part is mixed in another way than the best one."),
                F("No, an optimal portfolio has nothing at the risk-free rate", "Money at the risk-free rate is fine. It only means that y is below 100%."),
            ]
            kort = (f"<p><b>No.</b> She has y = {_ep(y)}. With that y she should hold {_og([_pv(x) for x in rett])}. She holds {_og([_pv(x) for x in har])}. No risk aversion "
                    "can explain that.</p>")
            slutt = (f"<p><b>Step 3: compare.</b> She has too much in {navn[hoy]}. The mix has a lower Sharpe ratio than the tangent portfolio.</p>"
                     f"<p><b>Why does risk aversion not help?</b> It decides y, so {_ep(c0)} at the risk-free rate can be right for somebody. But everybody wants the same "
                     "proportions in the risky part.</p>")
        full = HVA_OPT + ystart + slutt + husk
        return sporsmal(q, alt, kort, full)

    if form == "regn":
        kob = "korr"
        y = r.choice([0.5, 0.6, 0.7, 0.8])
        c0 = round(1 - y, 10)
        ek = t.tang()
        g = r.choice([0.08, 0.1, 0.12]) * r.choice([1, -1])
        h = rund(y * ek + g, 2)
        har = [h, round(y - h, 10)]
        if min(har) < 0.08 or abs(har[0] - har[1]) < 0.02:
            raise Avvis("dårlige vekter")
        andel = har[0] / y
        if abs(andel - t.mvp()) < 0.03:
            raise Avvis("treffer minste varians")
        for_mye = har[0] > y * ek
        q = (_data(r, n, t, kob) + f"<p>{who} can borrow and lend at the risk-free rate. {_hold(c0, navn, har)}.</p><p>Can this be an optimal portfolio for some level "
             "of risk aversion?</p>")
        alt = [
            R(f"No, she has too {'much' if for_mye else 'little'} {navn[0]} compared with {navn[1]}"),
            F(f"No, she has too {'little' if for_mye else 'much'} {navn[0]} compared with {navn[1]}",
              "The answer no is right, but the direction is wrong. Calculate the tangent weights and scale them down by her y."),
            F("Yes, because all the weights are positive and sum to 100%", "That is true of many bad portfolios as well. Compare with the tangent portfolio."),
            F("Yes, a risk aversion can always be found that fits the weights", "Risk aversion decides only how much she keeps at the risk-free rate. It cannot change the "
                                                                              "proportions between the two risky ones."),
        ]
        kort = (f"<p><b>No.</b> The tangent portfolio is {_tangkort(t)} = {_pct(ek)} {navn[0]}. Of her {_ep(y)} in risky assets, that would be {_pct(y * ek)} of her wealth. She "
                f"has {_ep(har[0])}.</p>")
        full = (HVA_OPT + f"<p><b>Step 1: the inputs.</b> {n.kall}{_kovlinje(t)}. The risk premiums are {_ep(t.RD)} and {_ep(t.RE)}. The variances are {_et(t.vD)} and "
                f"{_et(t.vE)}.</p>" + _tangsteg(t) +
                f"<p><b>Step 4: the tangent weights.</b> {WD} = {_pct(ek)} and {WE} = {_pct(1 - ek)}.</p>"
                f"<p><b>Step 5: scale by her y.</b> She has {_ep(c0)} at the risk-free rate, so y = {_ep(y)}. She should have {_pct(y * ek)} in {navn[0]} and "
                f"{_pct(y * (1 - ek))} in {navn[1]}.</p>"
                f"<p><b>Step 6: compare.</b> She has {_ep(har[0])} and {_ep(har[1])}. That is too {'much' if for_mye else 'little'} {navn[0]}. The Sharpe ratio of her mix is "
                f"{_s3(t.S(andel))}, against {_s3(t.S(ek))} for the best one.</p>" + husk)
        return sporsmal(q, alt, kort, full)

    if form == "skal":
        y = r.choice([0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 1.2, 1.25, 1.5])
        c0 = round(1 - y, 10)
        i = r.choice([0, 1, 2])
        svar = y * w[i]
        q = (oppgitt + f"<p>{who} " + (f"keeps {_ep(c0)} of her wealth at the risk-free rate" if c0 > 0 else f"borrows {_ep(-c0)} of her wealth at the risk-free rate") +
             f". The rest is in the three funds.</p><p>What must her weight in {navn[i]} be for the portfolio to be optimal?</p>")
        f = [
            (w[i], "This is the weight inside the tangent portfolio. It must be scaled by the share she has in risky assets."),
            (y / 3, "This splits the risky money equally between the three funds. An optimal portfolio follows the tangent weights."),
            (w[i] / y, "The weight is divided by y. It should be multiplied."),
            (abs(c0) * w[i], "The weight is multiplied by the risk-free share. Use the share in risky assets."),
        ] + [(y * w[k], f"This is the right weight for {navn[k]}.") for k in range(3) if k != i]
        kort = (f"<p><b>{_pct(svar)}.</b> She has y = {_ep(y)} in risky assets. Multiply by the tangent weight: {_ep(y)} × {_pv(w[i])} = {_pct(svar)}.</p>")
        full = (HVA_OPT + f"<p><b>Step 1: her y.</b> 100% {'− ' + _ep(c0) if c0 > 0 else '+ ' + _ep(-c0)} = {_ep(y)}.</p>"
                f"<p><b>Step 2: scale the tangent weight.</b> {_ep(y)} × {_pv(w[i])} = <b>{_pct(svar)}</b> in {navn[i]}.</p>"
                f"<p><b>Check.</b> The three funds get {_og([_pct(y * x) for x in w])}. With {_pv(c0)} at the risk-free rate they sum to 100%.</p>"
                "<p><b>Note.</b> You did not need her risk aversion. It is already built into the share she keeps at the risk-free rate.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _pct, f, forst=1), kort, full, tall=tallsvar(**PST))

    if form == "flytt":
        F0 = r.choice([200_000, 300_000, 400_000, 500_000])
        X = r.choice([400_000, 500_000, 600_000, 800_000, 1_000_000])
        a_ = w[0] * X
        g = r.choice([1, -1]) * r.choice([40_000, 50_000, 60_000, 70_000, 80_000, 90_000])
        har0 = a_ - g
        if har0 % 10_000 or not 0.1 * X < har0 < 0.9 * X:
            raise Avvis("ikke rundt beløp")
        fra, til = (navn[1], navn[0]) if g > 0 else (navn[0], navn[1])
        svar = abs(g)
        tot = F0 + X
        q = (oppgitt + f"<p>{who} has {_nok(F0)} at the risk-free rate, {_nok(har0)} in {navn[0]} and {_nok(X - har0)} in {navn[1]}. She is happy with the amount at the "
             f"risk-free rate and leaves it alone.</p><p>How much must she move from {fra} to {til} to have an optimal portfolio?</p>")
        f = [
            (abs(w[0] * tot - har0), "The tangent weight is taken of her whole wealth. It applies only to the money in the two risky ones."),
            (abs(X / 2 - har0) if abs(X / 2 - har0) > 0 else None, "This makes the two equally large. The tangent weights are not equal."),
            (a_ if g > 0 else X - a_, f"This is what she should have in {til} in the end. She has some there already."),
            (abs(w[1] * X - har0), "The two tangent weights are swapped."),
            (abs(har0 / tot - w[0]) * tot, "Her weight is measured against her whole wealth and compared with the tangent weight. Leave out the risk-free money first."),
        ]
        f = [(p, q_) for p, q_ in f if p and p > 0]
        kort = (f"<p><b>{_nok(svar)}.</b> She has {_nok(X)} in risky assets. The tangent weight gives {_ep(w[0])} of it, {_nok(a_)}, to {navn[0]}. She has {_nok(har0)} "
                "there.</p>")
        full = (HVA_OPT + f"<p><b>Step 1: the risky money.</b> {_nok(har0)} + {_nok(X - har0)} = {_nok(X)}. Leave the risk-free money out.</p>"
                f"<p><b>Step 2: what she should have.</b> {_ep(w[0])} of {_nok(X)} is {_nok(a_)} in {navn[0]}. The rest, {_nok(X - a_)}, belongs in {navn[1]}.</p>"
                f"<p><b>Step 3: the difference.</b> She has {_nok(har0)} in {navn[0]}. She must move <b>{_nok(svar)}</b> from {fra} to {til}.</p>"
                "<p><b>Why the risk-free money does not matter.</b> It shows how careful she is. The proportions in the risky part must be the same for everybody.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _nok, f, forst=1, avst=1), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=50))

    # A eller Alan: hvilken risikoaversjon gjør porteføljen optimal?
    y = r.choice([1.2, 1.25, 1.3, 1.4, 1.5, 1.6]) if form == "Alan" else r.choice([0.4, 0.5, 0.6, 0.7, 0.75, 0.8])
    c0 = round(1 - y, 10)
    rett = [round(y * x, 10) for x in w]
    if any(abs(rund(100 * x, 1) - 100 * x) > 1e-7 for x in rett):
        raise Avvis("for mange desimaler")
    EPv, sPv = t.E(w[0]), rund(100 * t.sd(w[0]), 1) / 100
    if abs(rund(100 * EPv, 2) - 100 * EPv) > 1e-7:
        raise Avvis("avkastningen har for mange desimaler")
    R0 = EPv - t.rf
    svar = R0 / (y * sPv ** 2)
    if not 1.5 <= svar <= 10:
        raise Avvis("urimelig A")
    vis = lambda z: tall(round(z, 9), 3)
    q = (oppgitt.replace("</p>", f" It has an expected return of {_ep(EPv)} and a standard deviation of {_ep(sPv)}.</p>") +
         f"<p>{who} can borrow and lend at the risk-free rate of {_ep(t.rf)}. {_hold(c0, navn, rett)}.</p><p>For which risk aversion A is this portfolio optimal?</p>")
    f = [
        (R0 / sPv ** 2, "This is the risk aversion of someone with all her own money in the tangent portfolio, no more and no less."),
        (R0 / (abs(c0) * sPv ** 2), "The risk-free share is used for y. Use the share in risky assets."),
        (EPv / (y * sPv ** 2), "The risk-free rate is not subtracted from the expected return."),
        (R0 / (y * sPv), "The standard deviation is not squared."),
        (R0 * y / sPv ** 2, "y is multiplied in instead of divided by. A larger y must mean a lower A."),
        (2 * svar, "The ½ from the utility function is put into the formula. It cancels against the 2 when you find the maximum."),
    ]
    kort = (f"<p><b>{vis(svar)}.</b> The proportions are those of the tangent portfolio, so it can be optimal. She has y = {_ep(y)}. A = ({_ep(EPv)} − {_ep(t.rf)})/({_et(y)} × "
            f"{_et(sPv)}²) = {vis(svar)}.</p>")
    full = (HVA_OPT + f"<p><b>Step 1: her y.</b> 100% {'− ' + _ep(c0) if c0 > 0 else '+ ' + _ep(-c0)} = {_ep(y)}.</p>"
            f"<p><b>Step 2: are the proportions right?</b> {_ep(y)} × {_ep(w[0])} = {_ep(rett[0])} and {_ep(y)} × {_ep(w[1])} = {_ep(rett[1])}. Yes, that is what she has.</p>"
            f"<p><b>Step 3: solve for A.</b> y* = ({EP} − {RF})/(Aσ<sub>P</sub>²), so A = ({EP} − {RF})/(y*σ<sub>P</sub>²) = ({_ep(EPv)} − {_ep(t.rf)})/({_et(y)} × {_et(sPv)}²) = "
            f"<b>{vis(svar)}</b>.</p>"
            f"<p><b>Check.</b> With all her own money in the tangent portfolio, A would be {vis(R0 / sPv ** 2)}. She has {'less' if y < 1 else 'more'} in it, so she must be "
            f"{'more' if y < 1 else 'less'} averse to risk.</p>"
            "<p><b>Remember:</b> check the proportions first. Only then does it make sense to look for A.</p>")
    return sporsmal(q, _alt(r, svar, vis, f, forst=1, avst=0.02), kort, full, tall=tallsvar(rel=0.004, abs=0.011))


# ---------------------------------------------------------------------------
# marko-nlike · n like aktiva og grensen når n vokser
# ---------------------------------------------------------------------------
H_NLIKE = hjelp3(
    "This is about how much risk disappears when you spread your money equally over more and more assets of the same kind.",
    f"With n equal weights: {SP}² = σ²/n + (1 − 1/n) × covariance, where the covariance is ρσ². It is not on the formula sheet, but it is the double sum there "
    "with every weight equal to 1/n. When n grows, only the covariance is left.",
    "<p><b>Step 1: square the standard deviation</b> of one asset and multiply by the correlation to get the covariance.</p>"
    "<p><b>Step 2: share the variance by n.</b> This is the part that disappears.</p>"
    "<p><b>Step 3: add the covariance times (1 − 1/n).</b> This is the part that stays.</p>"
    "<p><b>Step 4: take the root</b> if a standard deviation is asked. For the limit, skip steps 2 and 3 and take the root of the covariance.</p>"
    "<p><b>Watch out:</b> with positive correlation the risk never goes to zero, no matter how many assets you hold.</p>")

HVA_NLIKE = ("<p><b>Two kinds of risk.</b> Bad news about one company is balanced by good news about another when you own many. That risk disappears. But what hits all "
             "companies at the same time cannot be spread away. The correlation tells you how large that part is.</p>")

NLIKE_ANTALL = [(30, 10, 12, 15), (30, 20, 15, 16), (40, 20, 20, 16), (36, 15, 15, 36), (40, 10, 16, 15), (30, 20, 14, 45), (40, 35, 25, 16), (32, 35, 20, 16),
                (48, 15, 20, 36), (50, 10, 20, 15), (45, 20, 21, 45), (40, 10, 14, 40), (35, 10, 14, 15), (45, 10, 18, 15), (40, 50, 30, 8), (24, 15, 10, 36)]


@_fam("marko-nlike", ["sigma", "grense", "antall", "fall", "ukorr", "rho", "kov", "mer"],
      tittel="Many equal assets: the limit of diversification", hjelp=H_NLIKE)
def _(r, form):
    slag = r.choice(["stocks", "stocks", "funds", "small companies"])
    en = {"stocks": "stock", "funds": "fund", "small companies": "company"}[slag]
    s = r.choice([24, 25, 28, 30, 32, 35, 36, 40, 45]) / 100
    rho = 0.0 if form == "ukorr" else r.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.4])
    n = r.choice([4, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50])
    v2, c = round(s * s, 10), round(rho * s * s, 10)
    Vn = lambda k: v2 / k + (1 - 1 / k) * c
    par = (f"Every {en} has a standard deviation of {_ep(s)}. The correlation between any two of them is {_et(rho)}.")
    if form == "ukorr":
        par = f"Every {en} has a standard deviation of {_ep(s)}. No two of them are correlated."
    if form == "kov":
        par = f"Every {en} has a variance of {_et(v2)}. The covariance between any two of them is {_et(c)}."
    kovst = (f"<p><b>Step 1: variance and covariance of the {slag}.</b> " +
             (f"They are given: {_et(v2)} and {_et(c)}." if form == "kov" else f"The variance is {_et(s)}² = {_et(v2)}. The covariance is {_et(rho)} × {_et(v2)} = {_et(c)}.") + "</p>")
    UTL = (f"<p><b>Where the formula comes from.</b> Every weight is 1/n. In the double sum there are n variances and n(n − 1) covariances, all multiplied by 1/n². That gives "
           f"{SP}² = σ²/n + (1 − 1/n) × covariance.</p>")

    if form in ("sigma", "kov", "ukorr"):
        V = Vn(n)
        svar = sqrt(V)
        _stem(100 * sqrt(rund(V, 6)), 100 * svar)
        q = f"<p>You put the same amount in each of {n} {slag}. {par}</p><p>What is the standard deviation of your portfolio?</p>"
        f = [
            (s, f"This is the risk of one {en}. Spreading the money lowers it."),
            (s / n, "The standard deviation is divided by n. It is the variance that is divided by n, so take the root afterwards."),
            (s / sqrt(n) if form != "ukorr" else s / sqrt(n - 1), f"This is right only when the {slag} are uncorrelated. The covariance is left out." if form != "ukorr" else
             "The number is divided by n − 1. All n of them carry the same weight."),
            (sqrt(c) if c > 0 else 0.0, f"This is the limit when the number of {slag} grows without end. You do not have that many." if c > 0 else
             "The risk goes to zero only when the number grows without end."),
            (sqrt(v2 / n + c), "The factor (1 − 1/n) is missing. An asset has no covariance with itself in that part of the sum.") if c > 0 else (None, ""),
            (V, T_VARIANS),
            (sqrt(rho) * s / sqrt(n) if c > 0 else s * s / sqrt(n), "The covariance is divided by n as well. That part does not disappear." if c > 0 else
             "The variance is divided by the root of n. Divide the variance by n first and take the root at the end."),
        ]
        f = [(a, b) for a, b in f if a is not None]
        if form == "ukorr":
            kort = (f"<p><b>{_pct(svar)}.</b> Without covariance the variance is {_et(v2)}/{n} = {tall(V, 6)}. The root is {_pct(svar)}, which is {_ep(s)} divided by √{n}.</p>")
            full = (HVA_NLIKE.replace(" The correlation tells you how large that part is.", " Here there is no such common part, because the correlation is zero.") + UTL +
                    f"<p><b>Step 1: the variance.</b> With zero covariance only the first part is left: {_et(s)}²/{n} = {_et(v2)}/{n} = {tall(V, 6)}.</p>"
                    f"<p><b>Step 2: the root.</b> {SP} = √{tall(V, 6)} = <b>{_pct(svar)}</b>.</p>"
                    f"<p><b>Shortcut.</b> For uncorrelated assets the risk is σ/√n = {_ep(s)}/√{n}. Four times as many {slag} cut the risk in half.</p>"
                    "<p><b>In real life.</b> Stocks are positively correlated, because they share the same economy. So the risk stops falling long before it reaches zero.</p>"
                    "<p><b>Remember:</b> divide the variance by n, not the standard deviation.</p>")
        else:
            a, b = v2 / n, (1 - 1 / n) * c
            if rund(rund(a, 6) + rund(b, 6), 6) != rund(V, 6):
                raise Avvis("leddene summerer ikke")
            kort = (f"<p><b>{_pct(svar)}.</b> The variance is {_et(v2)}/{n} + (1 − 1/{n}) × {_et(c)} = {tall(a, 6)} + {tall(b, 6)} = {tall(V, 6)}. The root is {_pct(svar)}.</p>")
            full = (HVA_NLIKE + UTL + kovst +
                    f"<p><b>Step 2: put in n = {n}.</b> {SP}² = {_et(v2)}/{n} + (1 − 1/{n}) × {_et(c)} = {tall(a, 6)} + {tall(b, 6)} = {tall(V, 6)}.</p>"
                    f"<p><b>Step 3: the root.</b> {SP} = <b>{_pct(svar)}</b>.</p>"
                    f"<p><b>Check.</b> The answer must lie between {_pct(sqrt(c))} (the limit with very many {slag}) and {_ep(s)} (the risk of one).</p>"
                    "<p><b>Remember:</b> the variance is shared by n. The covariance stays.</p>")
        return sporsmal(q, _alt(r, svar, _pct, f, forst=3 if form != "ukorr" else 2), kort, full, tall=tallsvar(**PST))

    if form == "grense":
        svar = sqrt(c)
        q = (f"<p>You spread your money equally over more and more {slag}. {par}</p><p>Which standard deviation does your portfolio come closer and closer to?</p>")
        f = [
            (0.0, f"The risk would disappear only if the {slag} were uncorrelated. What they have in common stays."),
            (rho * s, "The standard deviation is multiplied by the correlation. Multiply the variance by it, then take the root."),
            (c, "This is the variance in the limit. Take the root to get the standard deviation."),
            (sqrt((1 - rho) * v2), "This is the part that disappears. The question asks for what is left."),
            (s * (1 - rho), "The standard deviation is reduced by the correlation. A low correlation should leave little risk, not much."),
        ]
        kort = (f"<p><b>{_pct(svar)}.</b> With very many {slag} only the covariance is left: {_et(rho)} × {_et(s)}² = {_et(c)}. The root is {_pct(svar)}.</p>")
        full = (HVA_NLIKE + UTL + kovst +
                f"<p><b>Step 2: let n grow.</b> The first part, {_et(v2)}/n, goes to zero. The factor (1 − 1/n) goes to 1. So the variance goes to the covariance, {_et(c)}.</p>"
                f"<p><b>Step 3: the root.</b> √{_et(c)} = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>What this means.</b> The share (1 − ρ) = {_ep(1 - rho)} of the variance of one {en} can be spread away. The share ρ = {_ep(rho)} is common to all of them and stays. "
                "That part is called systematic risk.</p>"
                "<p><b>Remember:</b> the lowest risk you can reach is the standard deviation times the root of the correlation.</p>")
        return sporsmal(q, _alt(r, svar, _pct, f, forst=2), kort, full, tall=tallsvar(**PST))

    if form == "antall":
        S_, R_, T_, N = r.choice(NLIKE_ANTALL)
        s, rho, T = S_ / 100, R_ / 100, T_ / 100
        v2, c = round(s * s, 10), round(rho * s * s, 10)
        vis = lambda z: f"{tall(z, 0)} {slag}"
        opp = lambda z: -((-z + 1e-9) // 1)                             # rundet opp til nærmeste hele
        q = (f"<p>You spread your money equally over a number of {slag}. Every {en} has a standard deviation of {_ep(s)}. The correlation between any two of them is {_et(rho)}.</p>"
             f"<p>How many {slag} do you need to bring the standard deviation of the portfolio down to {_ep(T)}?</p>")
        f = [
            (opp(v2 / (T * T)), "The covariance is left out, as if they were uncorrelated. Then you get too few."),
            (opp(v2 / (T * T - c)), "The factor (1 − 1/n) is missing in front of the covariance."),
            (opp(s / T), "The standard deviations are divided by each other. Work with variances."),
            (2 * N, "The number is twice as large as it needs to be. Check it: the risk is then below the target."),
            (opp((v2 + c) / (T * T - c)), "The covariance is added in the numerator. It should be subtracted when the equation is solved for n."),
            (opp((v2 - c) / (T * T)), "The covariance is subtracted in the numerator but not in the denominator."),
        ]
        f = [(a, b) for a, b in f if a is not None and a >= 2]
        kort = (f"<p><b>{N} {slag}.</b> Set {_et(v2)}/n + (1 − 1/n) × {_et(c)} = {_et(T)}² = {_et(T * T)}. That gives n = ({_et(v2)} − {_et(c)})/({_et(T * T)} − {_et(c)}) = {N}.</p>")
        full = (HVA_NLIKE + UTL +
                f"<p><b>Step 1: the numbers.</b> The variance of one {en} is {_et(s)}² = {_et(v2)}, the covariance is {_et(rho)} × {_et(v2)} = {_et(c)} and the target variance is {_et(T)}² = "
                f"{_et(T * T)}.</p>"
                f"<p><b>Step 2: the equation.</b> {_et(v2)}/n + {_et(c)} − {_et(c)}/n = {_et(T * T)}. Collect the terms with n: ({_et(v2)} − {_et(c)})/n = {_et(T * T)} − {_et(c)}.</p>"
                f"<p><b>Step 3: solve.</b> n = {_et(v2 - c)}/{_et(T * T - c)} = <b>{N}</b>.</p>"
                f"<p><b>Check.</b> {_et(v2)}/{N} + (1 − 1/{N}) × {_et(c)} = {_et(rund(v2 / N + (1 - 1 / N) * c, 8), 0, 6)}. The root is {_ep(T)}.</p>"
                f"<p><b>Could you reach any target?</b> No. The limit is {_pct(sqrt(c))}, however many {slag} you buy.</p>"
                "<p><b>Remember:</b> move the covariance to the other side first. Then n is one simple division.</p>")
        if abs((v2 - c) / (T * T - c) - N) > 1e-6:
            raise Avvis("ikke helt antall")
        return sporsmal(q, _alt(r, N, vis, f, forst=2, avst=0.9), kort, full, tall=tallsvar(enhet=slag, abs=0.4))

    if form == "rho":
        sP = rund(100 * sqrt(Vn(n)), 1) / 100
        svar = (sP * sP - v2 / n) / ((1 - 1 / n) * v2)
        if not 0.08 <= svar <= 0.45 or n < 5:
            raise Avvis("urimelig korrelasjon")
        q = (f"<p>An equally weighted portfolio of {n} {slag} has a standard deviation of {_ep(sP)}. Every {en} has a standard deviation of {_ep(s)}. The correlation is the same between "
             f"any two of them.</p><p>What is this correlation?</p>")
        kv = (sP * sP - v2 / n) / (1 - 1 / n)
        f = [
            (sP * sP / v2, f"This treats all the risk that is left as common to all {n}. A part of it is still particular to each {en}."),
            (sP / s, "The two standard deviations are divided by each other. Work with variances and take out the part that is divided by n."),
            ((sP * sP - v2 / n) / v2, "The factor (1 − 1/n) is missing in front of the covariance."),
            (kv, "This is the covariance. Divide by the variance to get the correlation."),
            (1 - svar, "This is the share of the variance that disappears with very many of them. The correlation is the share that stays."),
        ]
        kort = (f"<p><b>{_s3(svar)}.</b> The variance is {_et(sP)}² = {tall(sP * sP, 6)}. Subtract {_et(v2)}/{n} = {tall(v2 / n, 6)} and divide by (1 − 1/{n}). The covariance is {tall(kv, 6)}. "
                f"Divide by {_et(v2)}.</p>")
        full = (HVA_NLIKE + UTL +
                f"<p><b>Step 1: the known parts.</b> {SP}² = {_et(sP)}² = {tall(sP * sP, 6)}. One {en} has the variance {_et(v2)}. Divided by {n} that is {tall(v2 / n, 6)}.</p>"
                f"<p><b>Step 2: the covariance.</b> ({tall(sP * sP, 6)} − {tall(v2 / n, 6)})/(1 − 1/{n}) = {tall(kv, 6)}.</p>"
                f"<p><b>Step 3: the correlation.</b> {tall(kv, 6)}/{_et(v2)} = <b>{_s3(svar)}</b>.</p>"
                f"<p><b>Check.</b> With uncorrelated {slag} the risk would be only {_pct(s / sqrt(n))}. It is {_ep(sP)}, so they must have something in common.</p>"
                "<p><b>Remember:</b> take out the part that is divided by n. What is left is the covariance.</p>")
        _stem(rund(kv, 6) / v2, svar, 3)
        _stem((rund(sP * sP, 6) - rund(v2 / n, 6)) / (1 - 1 / n), kv, 5)
        return sporsmal(q, _alt(r, svar, _s3, f, forst=2, avst=0.006), kort, full, tall=tallsvar(rel=0.004, abs=0.0022))

    # fall og mer: hvor mye risikoen faller
    vis = lambda z: tall(round(100 * z, 9), 2) + " percentage points"
    if form == "fall":
        n1, n2 = 1, r.choice([5, 10, 20, 25])
    else:
        n1, n2 = r.choice([(10, 40), (10, 100), (20, 100), (5, 50), (25, 100), (10, 50)])
    s1, s2 = sqrt(Vn(n1)), sqrt(Vn(n2))
    svar = s1 - s2
    if svar < 0.004:
        raise Avvis("for lite fall")
    _stem(rund(100 * s1, 2) - rund(100 * s2, 2), 100 * svar)
    for V in (Vn(n1), Vn(n2)):
        _stem(100 * sqrt(rund(V, 6)), 100 * sqrt(V))
    q = ((f"<p>Today you own only one {en}. You sell most of it and spread the money equally over {n2} {slag}. {par}</p>" if form == "fall" else
          f"<p>You own {n1} {slag} with the same amount in each. You are thinking of spreading the money equally over {n2} instead. {par}</p>") +
         "<p>By how many percentage points does your standard deviation fall?</p>")
    f = [
        (s1 - sqrt(c), f"This is the fall all the way down to the limit. With {n2} {slag} you are not there yet."),
        (s1 - s / sqrt(n2) if form == "fall" else s / sqrt(n1) - s / sqrt(n2), "The covariance is left out, as if they were uncorrelated. Then the fall looks too large."),
        (s2, f"This is the risk with {n2} {slag}. The question asks how much it falls."),
        (Vn(n1) - Vn(n2), "This is the fall in the variance. Take both roots before you subtract."),
        (sqrt(Vn(n1) - Vn(n2)), "The root is taken of the difference between the two variances. Take the root of each of them first."),
        ((1 - n1 / n2) * s1, "The risk is taken to fall in step with the number. It falls quickly at first and slowly later."),
    ]
    st = lambda k, V, sd: f"{SP}² = {_et(v2)}/{k} + (1 − 1/{k}) × {_et(c)} = {tall(V, 6)}, so {SP} = {_pct(sd)}"
    kort = (f"<p><b>{vis(svar)}.</b> " + (f"One {en} has {_ep(s)}. " if form == "fall" else f"With {n1} {slag} the risk is {_pct(s1)}. ") + f"With {n2} it is {_pct(s2)}.</p>")
    full = (HVA_NLIKE + UTL + kovst +
            (f"<p><b>Step 2: before.</b> One {en} alone has {_ep(s)}.</p>" if form == "fall" else f"<p><b>Step 2: with {n1}.</b> {st(n1, Vn(n1), s1)}.</p>") +
            f"<p><b>Step 3: with {n2}.</b> {st(n2, Vn(n2), s2)}.</p>"
            f"<p><b>Step 4: the fall.</b> {_pct(s1)} − {_pct(s2)} = <b>{vis(svar)}</b>.</p>"
            f"<p><b>What is left to gain?</b> The limit is {_pct(sqrt(c))}. " +
            (f"The first few {slag} give almost the whole gain.</p>" if form == "fall" else "That is why the last ones you add make so little difference.</p>") +
            "<p><b>Remember:</b> the first few assets take away most of the risk that can be spread. After that the curve is almost flat.</p>")
    return sporsmal(q, _alt(r, svar, vis, f, forst=2, avst=0.0018), kort, full, tall=tallsvar(skala=100, enhet="percentage points", rel=0.004, abs=0.051))


# ---------------------------------------------------------------------------
# marko-utenrf · beste blanding uten risikofri rente
# ---------------------------------------------------------------------------
H_UTEN = hjelp3(
    "This is about the best mix of two risky assets for one investor when nobody can lend or borrow without risk. Then the utility must be maximised directly.",
    f"{WD} = [{ED} − {EE} + A({SE}² − {SDE})] / [A({SD}² + {SE}² − 2{SDE})]. It is on the formula sheet as the weight that maximises utility. It assumes U = E(r) − ½Aσ².",
    "<p><b>Step 1: find A.</b> If the utility is written in another way, turn it into U = E(r) − ½Aσ² first. You may multiply a utility function by a positive number "
    "without changing any choice.</p>"
    "<p><b>Step 2: find the covariance</b> if you are given the correlation.</p>"
    "<p><b>Step 3: put the numbers in the formula.</b> Start with the return of the asset you look for.</p>"
    "<p><b>Step 4: if utility is asked,</b> find return and variance of this mix and put them in the utility function.</p>"
    "<p><b>Watch out:</b> without a risk-free rate the best mix depends on risk aversion. The tangent portfolio plays no part.</p>")

HVA_UTEN = ("<p><b>Why there is no common answer now.</b> With a risk-free rate everybody holds the same risky mix and adjusts the risk with a loan or a deposit. Without it, the mix "
            "itself is the only way to adjust the risk. So a careful investor holds more of the safe asset. A bold one holds more of the risky one.</p>")


@_fam("marko-utenrf", ["korr", "skjult", "kov", "nytte", "kvart", "vektE", "to", "kroner"],
      tittel="Best mix without a risk-free asset", hjelp=H_UTEN)
def _(r, form):
    n = _navn(r)
    kob = "kov" if form in ("kov", "to", "kvart") else "korr"
    t = _to(r, [-0.3, -0.2, -0.1, 0.1, 0.2, 0.3, 0.4])
    N0 = t.vD + t.vE - 2 * t.c
    funk = ""
    k = a_ = None
    if form == "skjult":
        k = r.choice([1, 1.5, 2, 2.5, 3])
        A = 2 * k
        funk = f"U = E(r) − {'' if k == 1 else _et(k)}σ²"
    elif form == "kvart":
        a_, k = r.choice([(0.25, 1), (0.5, 1), (0.5, 1.5), (0.4, 1), (0.2, 0.5), (0.5, 2)])
        A = 2 * k / a_
        funk = f"U = {_et(a_)}E(r) − {'' if k == 1 else _et(k)}σ²"
    else:
        A = r.choice([2, 2.5, 3, 4, 5, 6, 8])
    w = t.nytte(A)
    v = 1 - w
    if not 0.1 <= w <= 0.92:
        raise Avvis("uinteressant vekt")
    if form == "vektE":
        _siffer(v, lambda rd: 1 - _Avr(t, kob, rd).nytte(A), abs_=0.0005)
    elif form not in ("to", "nytte"):
        _siffer(w, lambda rd: _Avr(t, kob, rd).nytte(A), abs_=0.0005)

    def wA(x):
        return t.nytte(x)
    teller = t.ED - t.EE + A * (t.vE - t.c)
    nevner = A * N0
    brøkd = (f"({_et(t.ED)} − {_et(t.EE)} + {_et(A)} × ({_et(t.vE)} − {_m(t.c)}))/({_et(A)} × ({_et(t.vD)} + {_et(t.vE)} − 2 × {_m(t.c)}))")
    who = r.choice(["Ingrid", "Sigrid", "Astrid", "Kari", "Nora", "Hanne"])
    data = _data(r, n, t, kob, rf=False)
    uten = "<p>There is no risk-free asset."
    if form == "skjult":
        astart = (f"<p><b>Step 1: find A.</b> Compare {funk} with U = E(r) − ½Aσ². The number in front of σ² is {_et(k)}, so ½A = {_et(k)} and A = {_et(A)}.</p>")
    elif form == "kvart":
        astart = (f"<p><b>Step 1: find A.</b> Divide {funk} by {_et(a_)}: U = E(r) − {_et(k / a_)}σ². This ranks all portfolios in the same order. Now ½A = {_et(k / a_)}, so A = "
                  f"{_et(A)}.</p>")
    else:
        astart = f"<p><b>Step 1: the risk aversion.</b> A = {_et(A)} is given.</p>"
    steg = (astart + _kovsteg(t, kob, 2) +
            f"<p><b>Step 3: the formula.</b> {n.kall}{WD} = [{ED} − {EE} + A({SE}² − {SDE})]/[A({SD}² + {SE}² − 2{SDE})] = {brøkd} = {_et(teller, 0, 6)}/{_et(nevner, 0, 6)} = "
            f"{_pct(w)}. So {WE} = {_pct(v)}.</p>")
    _stem(100 * rund(teller, 6) / rund(nevner, 6), 100 * w)
    f = [
        (t.mvp(), "This is the weight with the lowest risk. It suits an investor who does not care about return at all."),
        ((t.EE - t.ED + A * (t.vE - t.c)) / (A * N0), "The two expected returns are swapped in the numerator. Start with the asset you look for."),
        ((t.ED - t.EE + A * (t.vE - t.c)) / N0, "A is missing in the denominator."),
        (v, f"This is the weight in {n.E}."),
        ((t.ED - t.EE + A * (t.vE - t.rho)) / (A * (t.vD + t.vE - 2 * t.rho)) if kob == "korr" else None, T_RHO),
        ((t.ED - t.EE + A * t.vE) / (A * (t.vD + t.vE)), T_UTENKOV),
    ]
    if form == "skjult":
        f.insert(0, (wA(k), "The number in front of σ² is used as A. The standard form has ½A there, so A is twice as large."))
    if form == "kvart":
        f.insert(0, (wA(2 * k), "The number in front of E(r) is ignored. Divide the whole function by it before you read off A."))
        f.insert(1, (wA(k / a_), "The function is divided correctly, but the number in front of σ² is used as A. The standard form has ½A there."))
    f = [(p, q_) for p, q_ in f if p is not None and -1.0 < p < 2.5 and abs(p) > 0.004]
    husk = "<p><b>Remember:</b> no risk-free rate means that A belongs in the weights themselves.</p>"
    kontroll = (f"<p><b>Check.</b> The minimum variance portfolio has {_pct(t.mvp())} in {n.D}. She should have less than that, because {n.E} pays more. The more risk "
                "averse an investor is, the closer she gets to it.</p>")

    if form in ("korr", "kov", "vektE", "skjult", "kvart"):
        iE = form == "vektE"
        svar, mål = (v, n.E) if iE else (w, n.D)
        if iE:
            f = [(1 - p, q_) if not q_.startswith("This is the weight in") else (w, f"This is the weight in {n.D}.") for p, q_ in f]
            f = [(p, q_.replace("Start with the asset you look for.", "The formula starts with the asset whose weight it gives.")) for p, q_ in f if p > 0]
        nytte = (f"<p>{who} has the utility function {funk}.</p>" if funk else f"<p>{who} has the utility function U = E(r) − ½Aσ² with A = {_et(A)}.</p>")
        q = data + uten + " Short sales are allowed.</p>" + nytte + f"<p>How much of her wealth should she put in {mål}?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> " + (f"Her function corresponds to A = {_et(A)}. " if funk else "") + f"The weight in {n.D} is {brøkd} = {_pct(w)}" +
                (f", so {_pct(v)} goes in {n.E}" if iE else "") + ".</p>")
        full = HVA_UTEN + steg + kontroll + husk
        return sporsmal(q, _alt(r, svar, _pct, f, fast=1 if funk else 0, forst=2), kort, full, tall=tallsvar(**PST))

    if form == "kroner":
        W = r.choice([400_000, 500_000, 600_000, 800_000, 1_000_000, 1_500_000])
        if rund(w * W) + rund(v * W) != W:
            raise Avvis("beløpene summerer ikke")
        q = (data + uten + f" Short sales are allowed.</p><p>{who} has {_nok(W)} and the utility function U = E(r) − ½Aσ² with A = {_et(A)}. How much should she put in {n.D}?</p>")
        kort = f"<p><b>{_nok(w * W)}.</b> The weight in {n.D} is {brøkd} = {_pct(w)}. Multiply by {_nok(W)}.</p>"
        full = (HVA_UTEN + steg + f"<p><b>Step 4: the amount.</b> {_pct(w)} of {_nok(W)} is <b>{_nok(w * W)}</b>. The rest, {_nok(v * W)}, goes in {n.E}.</p>" + kontroll + husk)
        f = [(p * W, q_.replace("This is the weight in", "This is the amount for")) for p, q_ in f if p > 0]
        return sporsmal(q, _alt(r, w * W, _nok, f, forst=2, avst=1), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=0.00055 * W))

    if form == "to":
        A2 = r.choice([x for x in (2, 2.5, 3, 4, 5, 6, 8, 10) if x >= A + 1] or [12])
        w2 = wA(A2)
        svar = w2 - w
        if not 0.04 <= svar <= 0.5 or w2 > 0.98:
            raise Avvis("for liten forskjell")
        _siffer(svar, lambda rd: _Avr(t, kob, rd).nytte(A2) - _Avr(t, kob, rd).nytte(A), rel=0.004, abs_=0.0006)
        _stem(rund(100 * w2, 2) - rund(100 * w, 2), 100 * svar)
        vis = lambda z: tall(round(100 * z, 9), 2) + " percentage points"
        q = (data + uten + f" Short sales are allowed.</p><p>{who} and Tuva both have the utility function U = E(r) − ½Aσ². {who} has A = {_et(A)} and Tuva has A = {_et(A2)}.</p>"
             f"<p>How many percentage points more should Tuva have in {n.D} than {who}?</p>")
        f2 = [
            (0.0, "Without a risk-free rate the best mix is not the same for everybody. Each investor has her own."),
            (w2, f"This is the weight Tuva should have in {n.D}. The question asks for the difference."),
            (t.mvp() - w, "This is the distance to the portfolio with the lowest risk. Tuva does not go all the way there."),
            (((t.ED - t.EE + A2 * (t.vE - t.c)) - (t.ED - t.EE + A * (t.vE - t.c))) / N0, "A is missing in the denominator."),
            ((t.EE - t.ED) / N0 * (1 / A), "This is the distance from the minimum variance portfolio for one of them only. The question asks for the difference between the two."),
        ]
        kort = (f"<p><b>{vis(svar)}.</b> The formula gives {who} {_pct(w)} and Tuva {_pct(w2)} in {n.D}. The more careful of the two holds more of the safe one.</p>")
        t2, n2 = t.ED - t.EE + A2 * (t.vE - t.c), A2 * N0
        _stem(100 * rund(t2, 6) / rund(n2, 6), 100 * w2)
        full = (HVA_UTEN + f"<p><b>Step 1: the covariance.</b> {SDE} = {_et(t.c)} is given.</p>"
                f"<p><b>Step 2: {who}.</b> {n.kall}{WD} = [{ED} − {EE} + A({SE}² − {SDE})]/[A({SD}² + {SE}² − 2{SDE})] = {brøkd} = {_pct(w)}.</p>"
                f"<p><b>Step 3: Tuva.</b> Only A changes: {_et(t2, 0, 6)}/{_et(n2, 0, 6)} = {_pct(w2)}.</p>"
                f"<p><b>Step 4: the difference.</b> {_pct(w2)} − {_pct(w)} = <b>{vis(svar)}</b>.</p>"
                f"<p><b>With a risk-free rate it would be different.</b> Then the two would hold {n.D} and {n.E} in the same proportions. Tuva would simply keep more at the risk-free rate.</p>" + husk)
        return sporsmal(q, _alt(r, svar, vis, f2, forst=2, avst=0.0025), kort, full, tall=tallsvar(skala=100, enhet="percentage points", rel=0.004, abs=0.061))

    # Nytten til den beste blandingen.
    E, V = t.E(w), t.V(w)
    U = E - 0.5 * A * V
    if not 0.015 <= U <= 0.12:
        raise Avvis("urimelig nytte")

    def Ur(rd):
        x = _Avr(t, kob, rd)
        return rd(t.E(x.nytte(A))) - rd(0.5 * A * rd(x.sd(x.nytte(A)) ** 2))
    _siffer(U, Ur, rel=0.004, abs_=0.0006)
    vis = lambda z: tall(round(z, 9), 4)
    _stem(rund(E, 5) - 0.5 * A * rund(V, 6), U, 4)
    q = (data + uten + f" Short sales are allowed.</p><p>{who} has the utility function U = E(r) − ½Aσ² with A = {_et(A)}. What is the highest utility she can get? Use returns as decimals.</p>")
    m = t.mvp()
    f2 = [
        (E, "This is the expected return of the best mix. The penalty for risk is not subtracted."),
        (E - A * V, "The ½ in front of A is forgotten."),
        (E - 0.5 * A * sqrt(V), "The standard deviation is used in the utility function. It needs the variance."),
        (t.E(m) - 0.5 * A * t.V(m), "This is the utility of the portfolio with the lowest risk. She can do better by taking a little more risk."),
        (t.EE - 0.5 * A * t.vE, f"This is the utility of {n.E} alone."),
        (t.ED - 0.5 * A * t.vD, f"This is the utility of {n.D} alone."),
        (E - 0.5 * V, "Risk aversion is left out of the penalty for risk."),
    ]
    f2 = [(p, q_) for p, q_ in f2 if p < U or p > U + 0.002]
    kort = (f"<p><b>{vis(U)}.</b> The best weight in {n.D} is {_pct(w)}. This mix has an expected return of {_pct(E)} and a variance of {tall(V, 6)}. U = {_et(rund(E, 5))} − ½ × {_et(A)} × "
            f"{tall(V, 6)} = {vis(U)}.</p>")
    full = (HVA_UTEN + steg +
            f"<p><b>Step 4: return and variance.</b> {EP} = {_pct(w)} × {_ep(t.ED)} + {_pct(v)} × {_ep(t.EE)} = {_pct(E)}. The variance formula with the same weights gives {tall(V, 6)}.</p>"
            f"<p><b>Step 5: the utility.</b> U = {_et(rund(E, 5))} − ½ × {_et(A)} × {tall(V, 6)} = <b>{vis(U)}</b>.</p>"
            f"<p><b>Check.</b> Everything in {n.D} gives {vis(t.ED - 0.5 * A * t.vD)} and everything in {n.E} gives {vis(t.EE - 0.5 * A * t.vE)}. The best mix must beat both.</p>" + husk)
    return sporsmal(q, _alt(r, U, vis, f2, forst=2, avst=0.0022), kort, full, tall=tallsvar(rel=0.004, abs=0.0006))


# ---------------------------------------------------------------------------
# marko-baklengs · fra vektene tilbake til kovarians, avkastning eller A
# ---------------------------------------------------------------------------
H_BAK = hjelp3(
    "This is about going the other way. You know the weights of the best portfolio and must find the number that makes them right.",
    "Use the usual formula with the weight as a known number. In the tangent portfolio both weights have the same denominator. So "
    f"{WD}/{WE} = [({ED} − {RF}){SE}² − ({EE} − {RF}){SDE}] / [({EE} − {RF}){SD}² − ({ED} − {RF}){SDE}].",
    "<p><b>Step 1: decide which formula the weights come from.</b> Lowest risk, highest Sharpe ratio or highest utility.</p>"
    "<p><b>Step 2: put in everything you know,</b> also the weight.</p>"
    "<p><b>Step 3: multiply away the denominator</b> and collect the unknown on one side.</p>"
    "<p><b>Step 4: solve and check.</b> Put the answer back in the formula. You should get the weight you started with.</p>"
    "<p><b>Watch out:</b> a risk premium is the return above the risk-free rate. Add the risk-free rate at the end if the expected return is asked.</p>")


@_fam("marko-baklengs", ["kovmvp", "premie", "A", "terskel", "rhomvp", "premieE", "rhogrense", "Akr"],
      tittel="Work backwards from the weights", hjelp=H_BAK)
def _(r, form):
    n = _navn(r)
    huskb = "<p><b>Remember:</b> the formula is the same in both directions. Put the weight in, take the unknown out and check.</p>"
    if form in ("kovmvp", "rhomvp"):
        t = _to(r, [0.1])
        w = r.choice([0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9])
        c = (w * (t.vD + t.vE) - t.vE) / (2 * w - 1)
        rho = c / (t.sD * t.sE)
        if not -0.6 <= rho <= 0.6 or abs(rho) < 0.08:
            raise Avvis("urimelig korrelasjon")
        t = To(t.ED, t.EE, t.sD, t.sE, rho, t.rf)
        if abs(t.mvp() - w) > 1e-6:
            raise Avvis("regner ikke tilbake")
        tl, nv = w * (t.vD + t.vE) - t.vE, 2 * w - 1
        KOV = form == "kovmvp"
        svar, vis = (c, lambda z: tall(round(z, 9), 5)) if KOV else (rho, _s3)
        tol = tallsvar(rel=0.002, abs=0.00006) if KOV else tallsvar(rel=0.002, abs=0.0022)
        sk = 1 if KOV else 1 / (t.sD * t.sE)
        q = (f"<p>{_stor(n.D)} has a standard deviation of {_ep(t.sD)} and {n.E} has {_ep(t.sE)}. The mix of the two with the lowest risk has {_ep(w)} in {n.D} and {_ep(1 - w)} in "
             f"{n.E}.</p><p>What is the {'covariance' if KOV else 'correlation'} between the two?</p>")
        f = [
            (((1 - w) * (t.vD + t.vE) - t.vE) / (2 * (1 - w) - 1) * sk, "The two weights are swapped in the formula."),
            (tl * sk, "The last step is missing. Divide by 2w − 1, where w is the weight."),
            (tl / (w - 1) * sk, "The covariance is subtracted only once in the denominator of the formula. It should be twice."),
            (tl / (2 * w + 1) * sk, "A sign is lost when the terms with the covariance are collected on one side."),
            (-svar, "The sign is wrong. Put the number back in the formula and see that you do not get the weights."),
            (0.0, "With zero covariance the formula gives other weights than these."),
            (c if not KOV else rho, "This is the covariance. Divide by both standard deviations." if not KOV else "This is the correlation. The question asks for the covariance."),
        ]
        kort = (f"<p><b>{vis(svar)}.</b> Put the weight into the minimum variance formula and solve: covariance = ({_et(w)} × ({_et(t.vD)} + {_et(t.vE)}) − {_et(t.vE)})/(2 × {_et(w)} − 1) = "
                f"{tall(c, 5)}." + ("" if KOV else f" Divide by {_et(t.sD)} × {_et(t.sE)}.") + "</p>")
        full = ("<p><b>What you know.</b> The minimum variance formula turns two variances and a covariance into a weight. Here the weight is known and the covariance is not. So you use the same "
                "formula and solve for the other number.</p>"
                f"<p><b>Step 1: put in the numbers.</b> {n.kall}{_et(w)} = ({_et(t.vE)} − {SDE})/({_et(t.vD)} + {_et(t.vE)} − 2{SDE}).</p>"
                f"<p><b>Step 2: multiply by the denominator.</b> {_et(w)} × {_et(t.vD + t.vE)} − {_et(2 * w)} × {SDE} = {_et(t.vE)} − {SDE}.</p>"
                f"<p><b>Step 3: collect the covariance.</b> {_et(w * (t.vD + t.vE))} − {_et(t.vE)} = ({_et(2 * w)} − 1) × {SDE}. So {SDE} = {_et(tl)}/{_et(nv)} = "
                f"{'<b>' if KOV else ''}{tall(c, 5)}{'</b>' if KOV else ''}.</p>" +
                ("" if KOV else f"<p><b>Step 4: the correlation.</b> {tall(c, 5)}/({_et(t.sD)} × {_et(t.sE)}) = <b>{_s3(rho)}</b>.</p>") +
                f"<p><b>Check.</b> ({_et(t.vE)} − {_m(rund(c, 5))})/({_et(t.vD)} + {_et(t.vE)} − 2 × {_m(rund(c, 5))}) = {_pct((t.vE - rund(c, 5)) / (t.vD + t.vE - 2 * rund(c, 5)), 1)}. The weight "
                "is back.</p>" + huskb)
        if abs((t.vE - rund(c, 5)) / (t.vD + t.vE - 2 * rund(c, 5)) - w) > 0.0005:
            raise Avvis("kontrollen treffer ikke")
        if abs(c) < 0.002:
            raise Avvis("for liten kovarians")

        def cr(rd):
            return rd(rd(rd(w * rd(rd(t.vD) + rd(t.vE))) - rd(t.vE)) / nv)
        if KOV:
            _siffer(c, cr, abs_=0.00006)
        else:
            _siffer(rho, lambda rd: cr(rd) / rd(t.sD * t.sE), abs_=0.0022)
        _stem(rund(c, 5) / (t.sD * t.sE), rho, 3)
        return sporsmal(q, _alt(r, svar, vis, f, forst=3, avst=0.0003 if KOV else 0.006), kort, full, tall=tol)

    t = _to(r, [-0.2, -0.1, 0.1, 0.2, 0.3, 0.4, 0.5])
    kob = r.choice(["korr", "kov"])
    kobl = (f"The correlation between the two is {_et(t.rho)}." if kob == "korr" else f"The covariance between the two is {_et(t.c)}.")
    kovl = (f"<p><b>Step 1: the covariance.</b> {n.kall}{_kovlinje(t)}.</p>" if kob == "korr" else f"<p><b>Step 1: the covariance.</b> {n.kall}{SDE} = {_et(t.c)} is given.</p>")
    if form in ("premie", "premieE"):
        w = r.choice([0.3, 0.4, 0.5, 0.6, 0.7])
        v = round(1 - w, 10)
        k = w / v
        rel_ = (k * t.vD + t.c) / (t.vE + k * t.c)                            # R_D/R_E
        if form == "premie":
            kjent, kj, uk, søkt = t.RE, n.E, n.D, t.RE * rel_
        else:
            kjent, kj, uk, søkt = t.RD, n.D, n.E, t.RD / rel_
        svar = t.rf + søkt
        if not (0.03 <= svar <= 0.12 if form == "premie" else 0.07 <= svar <= 0.2):
            raise Avvis("urimelig avkastning")
        q = (f"<p>{_stor(kj)} has an expected return of {_ep(t.rf + kjent)}. The standard deviation is {_ep(t.sD)} for {n.D} and {_ep(t.sE)} for {n.E}. {kobl} The risk-free rate is "
             f"{_ep(t.rf)}.</p><p>What must the expected return of {uk} be for the mix with the highest Sharpe ratio to have {_ep(w)} in {n.D} and {_ep(v)} in {n.E}?</p>")
        tD, tE = f"{_et(t.vE)} × R − {_et(t.RE)} × {_m(t.c)}", f"{_et(t.RE)} × {_et(t.vD)} − R × {_m(t.c)}"
        f = [
            (søkt, "This is the risk premium. Add the risk-free rate to get the expected return."),
            (t.rf + kjent * (t.sD / t.sE if form == "premie" else t.sE / t.sD), "This gives the two the same Sharpe ratio. That is not what decides the weights when they also move together."),
            (t.rf + kjent * ((k * t.vD) / t.vE if form == "premie" else t.vE / (k * t.vD)), "The covariance is left out, as if the two were uncorrelated."),
            (t.rf + kjent * (((v / w) * t.vD + t.c) / (t.vE + (v / w) * t.c) if form == "premie" else (t.vE + (v / w) * t.c) / ((v / w) * t.vD + t.c)), "The two weights are swapped."),
            (((t.rf + kjent) * (rel_ if form == "premie" else 1 / rel_)), "The risk-free rate is not subtracted from the expected return you know."),
        ]
        f = [(a, b) for a, b in f if a is not None and a > 0.004]
        g1, g2 = (k * t.vD + t.c), (t.vE + k * t.c)
        if form == "premie":
            løs = (f"<p><b>Step 3: solve for the premium R of {n.D}.</b> {_et(t.vE)} × R − {_et(t.RE)} × {_m(t.c)} = {_et(k, 0, 4)} × ({_et(t.RE)} × {_et(t.vD)} − R × {_m(t.c)}). Collect the terms with R: R × "
                   f"{tall(g2, 6)} = {_et(t.RE)} × {tall(g1, 6)}. So R = {_pct(søkt)}.</p>")
        else:
            løs = (f"<p><b>Step 3: solve for the premium R of {n.E}.</b> {_et(t.RD)} × {_et(t.vE)} − R × {_m(t.c)} = {_et(k, 0, 4)} × (R × {_et(t.vD)} − {_et(t.RD)} × {_m(t.c)}). Collect the terms with R: R × "
                   f"{tall(g1, 6)} = {_et(t.RD)} × {tall(g2, 6)}. So R = {_pct(søkt)}.</p>")
        _stem(100 * (kjent * (rund(g1, 6) / rund(g2, 6) if form == "premie" else rund(g2, 6) / rund(g1, 6))), 100 * søkt)
        kort = (f"<p><b>{_pct(svar)}.</b> The two tangent weights have the same denominator, so their ratio {_et(w)}/{_et(v)} equals the ratio of the numerators. That gives a risk premium of {_pct(søkt)}. "
                f"Add the risk-free rate of {_ep(t.rf)}.</p>")
        full = ("<p><b>What you know.</b> The formula for the highest Sharpe ratio turns risk premiums and risks into weights. Here the weights are known and one of the premiums is not.</p>" + kovl +
                f"<p><b>Step 2: divide one weight by the other.</b> They have the same denominator, so it disappears: {WD}/{WE} = [R<sub>D</sub>{SE}² − R<sub>E</sub>{SDE}]/[R<sub>E</sub>{SD}² − "
                f"R<sub>D</sub>{SDE}], where R is the return above the risk-free rate. The ratio is {_et(w)}/{_et(v)} = {_et(k, 0, 4)}.</p>" + løs +
                f"<p><b>Step 4: the expected return.</b> {_ep(t.rf)} + {_pct(søkt)} = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>What it means.</b> A higher return would give {uk} a larger weight than this. A lower one would give it a smaller weight.</p>" + huskb)
        _stem(100 * t.rf + rund(100 * søkt, 2), 100 * svar)
        t2 = To(svar if form == "premie" else t.ED, t.EE if form == "premie" else svar, t.sD, t.sE, t.rho, t.rf)
        if abs(t2.tang() - w) > 1e-6:
            raise Avvis("regner ikke tilbake")
        return sporsmal(q, _alt(r, svar, _pct, f, forst=2, avst=0.0016), kort, full, tall=tallsvar(**PST))

    if form == "terskel":
        if t.rho < 0.15 or t.RE * t.c / t.vE < 0.008:
            raise Avvis("for lav terskel")
        b = t.c / t.vE
        svar = t.rf + b * t.RE
        q = (f"<p>{_stor(n.E)} has an expected return of {_ep(t.EE)}. The standard deviation is {_ep(t.sD)} for {n.D} and {_ep(t.sE)} for {n.E}. {kobl} The risk-free rate is {_ep(t.rf)}.</p>"
             f"<p>How high must the expected return of {n.D} be before the mix with the highest Sharpe ratio holds any of it? Short sales are allowed.</p>")
        f = [
            (t.rf + t.RE * t.sD / t.sE, f"This gives {n.D} the same Sharpe ratio as {n.E}. It does not need that much, because it also spreads the risk."),
            (t.rf, "At the risk-free rate the premium is zero. That is enough only when the two are uncorrelated."),
            (t.EE, f"{_stor(n.D)} does not have to pay as much as {n.E}, because it has less risk and spreads the risk of the other."),
            (b * t.RE, "This is the risk premium. Add the risk-free rate to get the expected return."),
            (t.rf + t.RE * t.c / t.vD, f"The covariance is divided by the variance of {n.D}. In the numerator it is the variance of the other one that counts."),
            (b * t.EE, "The risk-free rate is not subtracted from the expected return."),
        ]
        kort = (f"<p><b>{_pct(svar)}.</b> The weight in {n.D} is zero when its premium times {_et(t.vE)} equals {_ep(t.RE)} times the covariance {_et(t.c)}. That is a premium of {_pct(b * t.RE)}. Add "
                f"{_ep(t.rf)}.</p>")
        full = ("<p><b>What decides whether it gets a place.</b> Look at the numerator of the formula for the highest Sharpe ratio. The weight is positive when the numerator is positive. So you need the point where it "
                "is exactly zero.</p>" + kovl +
                f"<p><b>Step 2: set the numerator to zero.</b> ({ED} − {RF}) × {_et(t.vE)} − {_et(t.RE)} × {_et(t.c)} = 0.</p>"
                f"<p><b>Step 3: solve.</b> {ED} − {RF} = {_et(t.RE)} × {_et(t.c)}/{_et(t.vE)} = {_pct(b * t.RE)}. So {ED} = {_ep(t.rf)} + {_pct(b * t.RE)} = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>What it means.</b> Above this return you hold some {n.D}. Below it you sell it short. Its own Sharpe ratio may be lower than that of {n.E}. What counts is the return compared with the risk it adds "
                "to the mix.</p>"
                "<p><b>Remember:</b> an asset earns its place through its return and its covariance with the rest, not through its own risk.</p>")
        _stem(100 * t.rf + rund(100 * b * t.RE, 2), 100 * svar)
        return sporsmal(q, _alt(r, svar, _pct, f, forst=2, avst=0.0016), kort, full, tall=tallsvar(**PST))

    if form == "rhogrense":
        svar = t.sD / t.sE
        if not 0.3 <= svar <= 0.75:
            raise Avvis("for ekstrem grense")
        q = (f"<p>You have all your money in {n.D}, with a standard deviation of {_ep(t.sD)}. {_stor(n.E)} has a standard deviation of {_ep(t.sE)}. You think about moving a little money to {n.E}.</p>"
             "<p>Below which correlation between the two does this lower your risk?</p>")
        f = [
            (0.0, "The correlation does not have to be negative. Also with some positive correlation the first krone lowers the risk."),
            (1.0, f"Below 1 the risk is lower than the weighted average of the two. But that average is higher than {_ep(t.sD)}, so it is not enough."),
            (t.vD / t.vE, "The variances are divided by each other. Set the weight in the minimum variance formula to 100% and solve for the correlation."),
            (1 - svar, "This is 1 minus the limit."),
            (svar / 2, "The number is cut in half. The 2 in front of the covariance disappears when you solve."),
        ]
        kort = (f"<p><b>{_s3(svar)}.</b> The first krone lowers the risk when the covariance is below the variance of what you own. That means ρ × {_et(t.sD)} × {_et(t.sE)} &lt; {_et(t.vD)}, so ρ &lt; "
                f"{_et(t.sD)}/{_et(t.sE)}.</p>")
        full = ("<p><b>Where the limit comes from.</b> If the minimum variance portfolio has less than 100% in what you own, a little of the other one lowers the risk. If it has 100% or more, you are better off "
                "without it.</p>"
                f"<p><b>Step 1: use the formula.</b> {n.kall}The weight in {n.D} is ({SE}² − {SDE})/({SD}² + {SE}² − 2{SDE}). It is below 100% when {SDE} is smaller than {SD}².</p>"
                f"<p><b>Step 2: write it with the correlation.</b> ρ × {_et(t.sD)} × {_et(t.sE)} &lt; {_et(t.sD)}². Divide both sides by {_et(t.sD)} × {_et(t.sE)}: ρ &lt; {_et(t.sD)}/{_et(t.sE)} = "
                f"<b>{_s3(svar)}</b>.</p>"
                f"<p><b>What it means.</b> {_stor(n.E)} is much riskier than what you have. Still, a little of it makes you safer as long as the correlation is below the limit. The two then have their bad days at different "
                "times often enough.</p>"
                "<p><b>Remember:</b> the limit is the low standard deviation divided by the high one.</p>")
        return sporsmal(q, _alt(r, svar, _s3, f, forst=3, avst=0.02), kort, full, tall=tallsvar(rel=0.002, abs=0.0011))

    # A eller Akr: hvilken risikoaversjon gjør blandingen optimal uten risikofri rente?
    N0 = t.vD + t.vE - 2 * t.c
    w = r.choice([0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75])
    nv = (t.vE - t.c) - w * N0
    if nv < 0.004:
        raise Avvis("for nær minste varians")
    svar = (t.EE - t.ED) / nv
    if not 1.5 <= svar <= 9:
        raise Avvis("urimelig A")

    def Ar(rd):
        x = _Avr(t, kob, rd)
        return (t.EE - t.ED) / rd(rd(x.y - x.c) - rd(w * rd(x.x + x.y - 2 * x.c)))
    _siffer(svar, Ar, rel=0.004, abs_=0.011)
    vis = lambda z: tall(round(z, 9), 3)
    who = r.choice(["Ingrid", "Sigrid", "Astrid", "Kari", "Nora", "Hanne"])
    if form == "Akr":
        W = r.choice([400_000, 600_000, 800_000, 1_000_000, 2_000_000])
        har = f"{who} has {_nok(w * W)} in {n.D} and {_nok((1 - w) * W)} in {n.E}. That is all her money."
    else:
        har = f"{who} has {_ep(w)} of her wealth in {n.D} and {_ep(1 - w)} in {n.E}."
    q = (_data(r, n, t, kob, rf=False) + f"<p>There is no risk-free asset. {har} Her utility function is U = E(r) − ½Aσ².</p><p>For which risk aversion A is this the best mix for her?</p>")
    f = [
        ((t.EE - t.ED) / (t.vE - t.c), "The part with the weight is left out of the equation."),
        ((t.EE - t.ED) / abs((t.vE - t.c) - (1 - w) * N0) if abs((t.vE - t.c) - (1 - w) * N0) > 0.002 else None, "The two weights are swapped."),
        ((t.EE - t.ED) / (w * N0), f"Only one of the two parts is used in the denominator."),
        ((t.EE - t.ED) / (2 * nv), "The number is cut in half. The ½ in the utility function has already cancelled in the formula."),
        ((t.EE - t.ED) / (t.vE - w * (t.vD + t.vE)) if t.vE - w * (t.vD + t.vE) > 0.002 else None, "The covariance is left out, as if the two were uncorrelated."),
        (2 * svar, "The number is twice as large as it should be. The ½ in the utility function has already cancelled in the formula."),
    ]
    kort = (f"<p><b>{vis(svar)}.</b> Put the weight {_ep(w)} into the formula for highest utility and solve: A = ({_ep(t.EE)} − {_ep(t.ED)})/({_et(t.vE)} − {_m(t.c)} − {_et(w)} × {_et(N0)}) = {vis(svar)}.</p>")
    full = ("<p><b>What you know.</b> Without a risk-free rate the best mix depends on risk aversion. So the mix she has chosen reveals how much she dislikes risk.</p>" +
            (f"<p><b>First the weights.</b> {_nok(w * W)} of {_nok(W)} is {_ep(w)} in {n.D}.</p>" if form == "Akr" else "") + kovl +
            f"<p><b>Step 2: the formula with the weight put in.</b> {_et(w)} = [{_et(t.ED)} − {_et(t.EE)} + A × ({_et(t.vE)} − {_m(t.c)})]/[A × {_et(N0)}]. Here {_et(N0)} = {_et(t.vD)} + {_et(t.vE)} − 2 × "
            f"{_m(t.c)}.</p>"
            f"<p><b>Step 3: collect A.</b> {_et(w)} × {_et(N0)} × A = −{_et(t.EE - t.ED)} + {_et(t.vE - t.c)} × A. So A × ({_et(t.vE - t.c)} − {_et(w * N0)}) = {_et(t.EE - t.ED)}.</p>"
            f"<p><b>Step 4: solve.</b> A = {_et(t.EE - t.ED)}/{_et(nv)} = <b>{vis(svar)}</b>.</p>"
            f"<p><b>Check.</b> The minimum variance portfolio has {_pct(t.mvp())} in {n.D}. She has less than that, so she accepts some risk to get more return. That fits with a finite A.</p>" + huskb)
    if abs(t.nytte(svar) - w) > 1e-9:
        raise Avvis("regner ikke tilbake")
    return sporsmal(q, _alt(r, svar, vis, f, forst=2, avst=0.02), kort, full, tall=tallsvar(rel=0.004, abs=0.011))


# ===========================================================================
# Statiske spørsmål: forklar med ord
# ===========================================================================
# marko-grense · hvorfor en vektgrense aldri kan øke Sharpe-raten
# ---------------------------------------------------------------------------
H_GRENSE = hjelp3(
    "This is about what happens to the best Sharpe ratio when somebody takes away some of your choices.",
    "Every mix that is allowed with a limit was also allowed without it. So the best mix with the limit can never beat the best mix without it. The two are equally good only when the best "
    "free mix already respects the limit.",
    "<p><b>Step 1: the free solution.</b> Think of the best mix without any limit.</p>"
    "<p><b>Step 2: does it respect the limit?</b> If it does, the limit takes away nothing you wanted.</p>"
    "<p><b>Step 3: if it does not,</b> you must take another mix. All the others have a lower Sharpe ratio.</p>"
    "<p><b>Watch out:</b> lower risk is not the same as a higher Sharpe ratio. A limit can lower the risk and still make the trade-off worse.</p>")

statisk("marko-grense-s01", tema="marko", type="begrep", hjelp=H_GRENSE,
        q="<p>You have found the mix of six funds with the highest Sharpe ratio. Then your boss makes a rule: every weight must lie between −25% and 25%. You solve again with this rule.</p>"
          "<p>What happens to the highest Sharpe ratio?</p>",
        alternativer=[
            R("It falls or stays the same"),
            F("It rises, because the money is spread more evenly over the six funds", "An even spread is not a goal in itself. If it gave a higher Sharpe ratio, you would have found it already "
              "without the rule."),
            F("It rises, because the largest positions disappear and the risk falls", "The risk may fall, but the expected return falls as well. The ratio between them cannot get better than the best "
              "one."),
            F("It always falls, because every rule has a price", "A rule has a price only when the best mix breaks it. If all six weights were inside the limits already, nothing changes."),
        ],
        kort="<p><b>It falls or stays the same.</b> All the mixes the rule allows were available before. You chose the best of all, so none of them can beat it. If the best mix respects the rule, "
             "you keep it.</p>",
        full="<p><b>A smaller menu.</b> Think of all possible mixes as a menu. Without the rule you pick the best dish on the whole menu. The rule removes some dishes. It never adds a new one.</p>"
             "<p><b>Case 1: the best mix breaks the rule.</b> Say it has 45% in one fund. That dish is gone. You must take the best of what is left. It was worse to begin with. The Sharpe ratio "
             "falls.</p>"
             "<p><b>Case 2: the best mix respects the rule.</b> Then it is still on the menu. You choose the same mix. The Sharpe ratio is the same as before.</p>"
             "<p><b>How you use this in Excel.</b> Solve without limits first and write down the Sharpe ratio. With limits the number must be the same or lower. If it is higher, Solver stopped too early the "
             "first time. Start it again from other weights.</p>"
             "<p><b>What about the risk?</b> It can go either way. The rule was not made for the Sharpe ratio. Many funds have such limits to avoid large mistakes when the estimates are wrong.</p>"
             "<p><b>Remember:</b> restrictions can never improve the best solution. They can only leave it alone or make it worse.</p>")

statisk("marko-grense-s02", tema="marko", type="begrep", hjelp=H_GRENSE,
        q="<p>Short sales are allowed. The mix of three funds with the highest Sharpe ratio is 45% in A, 35% in B and 20% in C. Then short sales are banned and you solve again.</p>"
          "<p>What do you get?</p>",
        alternativer=[
            R("The same weights and the same Sharpe ratio"),
            F("Other weights and a lower Sharpe ratio", "That happens when the best mix has a negative weight. Here all three are positive, so the ban removes nothing you were using."),
            F("The same weights, but a lower Sharpe ratio", "The Sharpe ratio follows from the weights. With the same weights, return and risk are the same too."),
            F("One third in each fund, since none of them can be sold short", "The ban says that weights cannot be negative. It says nothing about equal weights."),
        ],
        kort="<p><b>No change at all.</b> The best mix had only positive weights. A ban on negative weights takes away nothing you wanted, so the same mix is still the best.</p>",
        full="<p><b>Does the ban bind?</b> That is always the first question. A rule binds when it stops you from doing what you wanted to do. You wanted 45%, 35% and 20%. None of them is a short sale.</p>"
             "<p><b>Why the same mix is still the best.</b> With short sales allowed you compared all possible mixes, also those with positive weights only. This one beat them all. When the mixes with negative "
             "weights are removed, it still beats those that are left.</p>"
             "<p><b>On the exam.</b> You are asked to find the best mix again without short sales. Look at your first solution before you start Solver. If all weights are positive, you can write that the "
             "solution is unchanged and explain why. That is worth full marks and saves time.</p>"
             "<p><b>When it does change.</b> Had one weight been negative, the ban would bind. Then you must solve again. The Sharpe ratio is lower.</p>"
             "<p><b>Remember:</b> check the sign of the weights first. A ban on short sales matters only when one of them is negative.</p>")

statisk("marko-grense-s03", tema="marko", type="begrep", hjelp=H_GRENSE,
        q="<p>A student uses Solver twice on the same five funds. Without limits she gets a Sharpe ratio of 0.41. With at most 40% in each fund she gets 0.46. Both ratios are calculated correctly from the "
          "weights she found.</p><p>What should she conclude?</p>",
        alternativer=[
            R("Her first solution is not the best one, so she must solve again"),
            F("The limit has improved the portfolio by spreading the money better", "A limit cannot improve the best solution. The mix with the higher ratio was allowed the first time as well."),
            F("Both are right, since each set of limits has its own tangent portfolio", "Each set of limits has its own best mix, but the one without limits must be at least as good as all the others."),
            F("Her second solution must break the limit of 40% in one of the funds", "It may well respect the limit. The problem is that a better mix than her first one exists, limit or no limit."),
        ],
        kort="<p><b>Something went wrong the first time.</b> The mix with 0.46 is also allowed without limits. So the best free mix must have a Sharpe ratio of at least 0.46, not 0.41.</p>",
        full="<p><b>Compare the two menus.</b> Without limits she may choose any mix. With limits she may choose only some of them. The mix she found the second time is on both menus.</p>"
             "<p><b>Step 1: use that mix without limits.</b> It gives a Sharpe ratio of 0.46. Nothing stopped her from choosing it the first time.</p>"
             "<p><b>Step 2: draw the conclusion.</b> The best mix without limits must be at least as good as every single mix. So its Sharpe ratio is 0.46 or higher. Her 0.41 cannot be the highest.</p>"
             "<p><b>Why it happens.</b> Solver walks uphill from where you start. It can stop early, or a constraint from an earlier task can still be active. Start again from other weights and check the list of "
             "constraints.</p>"
             "<p><b>Check that always works:</b> fewer limits must give a Sharpe ratio that is the same or higher. Use it every time you solve twice.</p>"
             "<p><b>Remember:</b> if the limited solution looks better, the free solution is wrong.</p>")

statisk("marko-grense-s04", tema="marko", type="begrep", hjelp=H_GRENSE,
        q="<p>The mix of three funds with the highest Sharpe ratio has a short position in A and positive weights in B and C. Then short sales are banned. A colleague sets the weight in A to zero and scales B and "
          "C up so that they sum to 100%.</p><p>Is this the best mix without short sales?</p>",
        alternativer=[
            R("Not in general: B and C must be weighed again without A"),
            F("Yes, because the proportions between B and C do not depend on A", "They do. Part of the reason for the large positions in B and C was that the short position in A took away some of their risk."),
            F("Yes, because scaling the weights never changes the Sharpe ratio", "Scaling all risky weights changes nothing. Here one of them is removed, so the mix itself is another one."),
            F("No, he should put everything in the fund with the highest Sharpe ratio", "One single fund is seldom the best. A mix of B and C still gives diversification."),
        ],
        kort="<p><b>Not in general.</b> The old weights in B and C were chosen together with the short position in A. When A is gone, B and C must be found again as if they were the only two funds.</p>",
        full="<p><b>The weights belong together.</b> The three weights solve one problem. The short position in A takes away risk that comes with the other two. When it disappears, their risk looks different, so the "
             "best balance between them changes.</p>"
             "<p><b>An example.</b> Expected returns are 4%, 8% and 14%. Standard deviations are 18%, 16% and 25%. The covariances are 0.018 between A and B, 0.005 between A and C and 0.01 between B and C. The "
             "risk-free rate is 2%. The best free mix is −31% in A, 78% in B and 53% in C, with a Sharpe ratio of 0.564.</p>"
             "<p><b>The shortcut.</b> Set A to zero and scale: 60% in B and 40% in C. The Sharpe ratio is 0.542.</p>"
             "<p><b>The right way.</b> Use the formula for two assets on B and C alone: 51% in B and 49% in C. The Sharpe ratio is 0.548. That is higher than with the shortcut. It is still lower than without the ban.</p>"
             "<p><b>On the exam.</b> Add the constraint in Solver and solve again. Never edit the old weights by hand.</p>"
             "<p><b>Remember:</b> a new rule means a new problem. Solve it from the start.</p>")

statisk("marko-grense-s05", tema="marko", type="begrep", hjelp=H_GRENSE,
        q="<p>With limits on the weights, the highest Sharpe ratio of a portfolio turns out to be lower than without limits. You are asked to explain intuitively why it could not have been higher.</p>"
          "<p>Which explanation is right?</p>",
        alternativer=[
            R("Every mix that respects the limits was available without them too"),
            F("Limits make the investor more risk averse, so she takes less risk", "The Sharpe ratio of the best mix does not depend on risk aversion at all. Nobody becomes more careful because of a rule."),
            F("Limits always remove the funds with the highest expected return", "Limits cut large positions, whatever fund they are in. The point is that they remove possibilities."),
            F("Limits lower the expected return, while the risk stays the same", "Both numbers usually change. The ratio cannot rise because the best ratio was found among more possibilities."),
        ],
        kort="<p><b>You choose from fewer mixes.</b> The free solution is the best of all mixes. The limited solution is the best of some of them. The best of some can never beat the best of all.</p>",
        full="<p><b>What the question wants.</b> “Explain intuitively” means one or two sentences without formulas. The examiner wants to see that you understand what a limit does.</p>"
             "<p><b>The argument.</b> Without limits you compare all possible mixes and pick the one with the highest Sharpe ratio. With limits you compare only those that respect them. Each of these was also part of "
             "the first comparison. It lost or tied.</p>"
             "<p><b>A sentence you can write.</b> “The unrestricted optimum is the best of all portfolios. Restrictions only remove portfolios, so they can never improve the optimum.”</p>"
             "<p><b>Add this if it fits.</b> The ratio is lower here because the best free mix breaks at least one limit. Had it respected all of them, the ratio would be the same.</p>"
             "<p><b>What does not belong in the reply.</b> Risk aversion. The mix with the highest Sharpe ratio is the same for everybody. Risk aversion only decides how much money goes into it.</p>"
             "<p><b>Remember:</b> the best of some can never beat the best of all.</p>")


# ---------------------------------------------------------------------------
# marko-beste · minste varians mot høyeste Sharpe-rate, og for hvem
# ---------------------------------------------------------------------------
H_BESTE = hjelp3(
    "This is about two special mixes of the same risky assets: the one with the lowest risk and the one with the highest Sharpe ratio.",
    "The minimum variance portfolio uses only risks and covariances. The tangent portfolio also uses expected returns above the risk-free rate. With a risk-free rate, every investor holds the tangent portfolio and "
    "adjusts the risk with y* = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²).",
    "<p><b>Step 1: is there a risk-free asset?</b> If there is, nobody needs any other risky mix than the tangent portfolio.</p>"
    "<p><b>Step 2: which numbers does the mix depend on?</b> Look at the two formulas on the sheet and see what is missing in one of them.</p>"
    "<p><b>Step 3: where does risk aversion enter?</b> Only in how much money you put in the tangent portfolio.</p>"
    "<p><b>Watch out:</b> careful does not mean the lowest possible risk in the risky part. You can always take down the risk with risk-free money.</p>")

statisk("marko-beste-s01", tema="marko", type="begrep", hjelp=H_BESTE,
        q="<p>You find the minimum variance portfolio of three funds and its Sharpe ratio. Then you find the tangent portfolio of the same funds. Its Sharpe ratio is higher.</p><p>Why?</p>",
        alternativer=[
            R("The weights with the lowest risk are chosen without looking at returns"),
            F("The tangent portfolio always has a lower standard deviation than the other one", "It is the other way around. No mix has lower risk than the minimum variance portfolio."),
            F("The tangent portfolio is adapted to how much risk the investor can stand", "Risk aversion plays no part in the tangent weights. It decides only how much money goes into the mix."),
            F("The tangent portfolio also contains the risk-free asset, which has no risk", "Both are mixes of the three funds only. The risk-free asset comes in later, when you decide how much to invest."),
        ],
        kort="<p><b>One of them ignores returns.</b> The minimum variance portfolio cares only about risk. The tangent portfolio takes a little more risk where it is well paid, so the ratio between return and risk is "
             "better.</p>",
        full="<p><b>Two different goals.</b> The minimum variance portfolio answers this question: how low can the risk go? The tangent portfolio answers another one: where do I get the most return above the risk-free rate "
             "for each unit of risk?</p>"
             "<p><b>An example.</b> Bond fund D has an expected return of 5% and a standard deviation of 12%. Stock fund E has 12% and 24%. The correlation is 0.2 and the risk-free rate 2%.</p>"
             "<p><b>Lowest risk:</b> 86% in D. The return is 6.0%, the risk 11.5% and the Sharpe ratio 0.349.</p>"
             "<p><b>Highest Sharpe ratio:</b> 48% in D. The return is 8.7%, the risk 14.8% and the Sharpe ratio 0.450.</p>"
             "<p><b>What happened?</b> Going from the first to the second, the risk rose by 3.3 percentage points. The return rose by 2.7. The first units of extra risk were very well paid. That is why the ratio went up.</p>"
             "<p><b>On the exam.</b> You are asked to compare this with the first portfolio and say why it is higher. One sentence is enough: the first weights minimise risk and ignore expected returns, while the new ones maximise the ratio itself.</p>"
             "<p><b>Remember:</b> the tangent portfolio has the highest Sharpe ratio of all mixes, by definition.</p>")

statisk("marko-beste-s02", tema="marko", type="begrep", hjelp=H_BESTE,
        q="<p>A client dislikes risk very much. She can lend and borrow at the risk-free rate. The premium for risk is positive.</p><p>What should she hold?</p>",
        alternativer=[
            R("Mostly the risk-free asset and a little of the tangent portfolio"),
            F("Mostly the risk-free asset and a little of the minimum variance portfolio", "The risk-free part is right. But for the same small risk, the tangent portfolio gives her more return than the other mix."),
            F("Only the minimum variance portfolio, since it has the lowest risk of all", "It has the lowest risk of all risky mixes. Together with the risk-free asset she can go much lower than that."),
            F("Only the risk-free asset, since she dislikes risk so much", "With a positive premium the first krone in the tangent portfolio is always worth it. The share gets very small, but not zero."),
        ],
        kort="<p><b>A little of the tangent portfolio.</b> Being careful means a small share in the risky mix, not another mix. The rest stays at the risk-free rate.</p>",
        full="<p><b>Two ways to be careful.</b> She can choose a safer risky mix or put less money in the best risky mix. With a risk-free rate the second way is always better.</p>"
             "<p><b>Compare them at the same risk.</b> Say the tangent portfolio has a Sharpe ratio of 0.45 and the minimum variance portfolio 0.35. She accepts a standard deviation of 5%. The risk-free rate is 2%.</p>"
             "<p><b>With the tangent portfolio:</b> 2% + 0.45 × 5% = 4.25% expected return.</p>"
             "<p><b>With the minimum variance portfolio:</b> 2% + 0.35 × 5% = 3.75%. The risk is the same, but she gets half a percentage point less.</p>"
             "<p><b>What about nothing at all?</b> y* = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²). When the premium is positive, this is positive for every A. A very large A makes it very small, but never zero.</p>"
             "<p><b>When is the minimum variance portfolio right?</b> When there is no risk-free asset and the investor cares about nothing but risk.</p>"
             "<p><b>Remember:</b> risk aversion changes the amount, not the mix.</p>")

statisk("marko-beste-s03", tema="marko", type="begrep", hjelp=H_BESTE,
        q="<p>An analyst has changed her mind about the expected returns of three funds. The standard deviations and the correlations are as before. The risk-free rate is also the same.</p>"
          "<p>Which weights must she calculate again?</p>",
        alternativer=[
            R("Those of the tangent portfolio, but not the minimum variance portfolio"),
            F("Those of the minimum variance portfolio, but not the tangent portfolio", "It is the other way around. Look at which of the two formulas contains expected returns."),
            F("Those of both portfolios, since the frontier has moved", "The frontier has moved up or down, but the point with the lowest risk still has the same weights."),
            F("None of them, since the risks and the correlations are the same", "That is enough for only one of the two. The other one weighs return against risk, so new returns give new weights."),
        ],
        kort="<p><b>Only the tangent portfolio.</b> The minimum variance weights use standard deviations and covariances. Expected returns are not in the formula, so nothing has changed there.</p>",
        full="<p><b>Look at the two formulas on the sheet.</b> The one for the lowest risk contains σ<sub>D</sub>², σ<sub>E</sub>² and σ<sub>D,E</sub>. That is all. The one for the highest Sharpe ratio contains the same numbers and "
             "also both risk premiums.</p>"
             "<p><b>New returns, old risks.</b> The first formula gives the same weights as before. The risk of that portfolio is also the same. But its expected return has changed, so its Sharpe ratio must be "
             "calculated again.</p>"
             "<p><b>The second formula gives new weights.</b> The fund she now likes better gets more money. How much more depends on its risk and on how it moves with the others.</p>"
             "<p><b>Why this matters in practice.</b> Expected returns are hard to estimate. Risks and correlations are easier. That is why some investors prefer the minimum variance portfolio. It cannot be ruined by a "
             "bad guess about returns.</p>"
             "<p><b>The same with the risk-free rate.</b> If only r<sub>f</sub> changes, the tangent weights change and the minimum variance weights do not.</p>"
             "<p><b>Remember:</b> lowest risk needs risks and covariances only.</p>")

statisk("marko-beste-s04", tema="marko", type="begrep", hjelp=H_BESTE,
        q="<p>Two investors have risk aversions of A = 2 and A = 8. They agree on all expected returns, risks and correlations. Both can borrow and lend at the same risk-free rate.</p>"
          "<p>How do their best portfolios differ?</p>",
        alternativer=[
            R("Only in how much they put in the same risky mix"),
            F("Only in the proportions between the risky assets", "The proportions are the same for both. Everybody wants the highest Sharpe ratio. Only one mix has it."),
            F("Both in the risky mix and in how much they put in it", "The risky mix does not depend on risk aversion when there is a risk-free rate."),
            F("In the Sharpe ratio, which is highest for the more careful of the two", "Both have the same Sharpe ratio. They stand on the same line from the risk-free rate, at different points."),
        ],
        kort="<p><b>Same mix, different amounts.</b> Both hold the tangent portfolio. The careful one puts in one fourth of what the other does, because y* is divided by A.</p>",
        full="<p><b>Two steps.</b> First, find the mix of risky assets with the highest Sharpe ratio. No A in that formula. Second, decide how much money to put in it: y* = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²). "
             "Here A enters.</p>"
             "<p><b>An example.</b> The tangent portfolio has an expected return of 9%, a standard deviation of 15% and the risk-free rate is 3%. The premium divided by the variance is 0.06/0.0225 = 2.667.</p>"
             "<p><b>A = 2:</b> y* = 2.667/2 = 133.3%. She borrows and puts more than all her money in the mix.</p>"
             "<p><b>A = 8:</b> y* = 2.667/8 = 33.3%. She keeps two thirds at the risk-free rate.</p>"
             "<p><b>What they share.</b> If fund B is half of the tangent portfolio, it is half of the risky part for both. Their complete portfolios also have the same Sharpe ratio, 0.4.</p>"
             "<p><b>When this breaks down.</b> Without a risk-free asset or when the borrowing rate is higher than the lending rate, the two may hold different risky mixes.</p>"
             "<p><b>Remember:</b> the tangent portfolio is for everybody. The amount is personal.</p>")

statisk("marko-beste-s05", tema="marko", type="begrep", hjelp=H_BESTE,
        q="<p>A portfolio with equal weights in four funds has a standard deviation of 19%. The safest of the four funds has 16% on its own. Short sales are allowed.</p>"
          "<p>Can the portfolio with equal weights be the minimum variance portfolio?</p>",
        alternativer=[
            R("No, because holding only the safest fund has lower risk"),
            F("Yes, if all the correlations between the funds are low enough", "The correlations are already built into the 19%. No correlation can change the fact that another portfolio has 16%."),
            F("Yes, because equal weights spread the risk as evenly as possible", "Equal amounts are not the same as equal risk. The best weights depend on the variances and the covariances."),
            F("That cannot be said without the expected returns of the funds", "Expected returns play no part in the minimum variance portfolio. Standard deviations are enough here."),
        ],
        kort="<p><b>No.</b> The minimum variance portfolio must be at least as safe as every other mix. Everything in the safest fund is also a mix, with 16%. That is lower than 19%.</p>",
        full="<p><b>What the name promises.</b> The minimum variance portfolio has the lowest risk of all possible mixes. So to prove that a portfolio is not the one, you only need to find a single mix with lower risk.</p>"
             "<p><b>The easiest mixes to check.</b> Look at 100% in one fund. That is a mix like any other, with zeros for the rest. The safest fund has 16%. The portfolio with equal weights has 19%. So it cannot have the "
             "lowest risk.</p>"
             "<p><b>What you do know.</b> The minimum variance portfolio has a standard deviation of 16% or less. Usually it is less, because some of the other funds take away risk when you add a little of them.</p>"
             "<p><b>The same trick for the tangent portfolio.</b> If one of the funds has a higher Sharpe ratio on its own than the portfolio, the portfolio cannot be the tangent portfolio.</p>"
             "<p><b>The other way does not work.</b> A portfolio that beats all the single funds is not proven to be the best. There may be a mix that is better still.</p>"
             "<p><b>Remember:</b> one better mix is enough to say no.</p>")


# ---------------------------------------------------------------------------
# marko-plass · hvorfor et aktivum med lav avkastning kan ha en plass
# ---------------------------------------------------------------------------
H_PLASS = hjelp3(
    "This is about what one asset does to a portfolio, not about how good it is on its own.",
    "What an asset adds to the risk depends on its covariance with the rest of the portfolio. Its weight in the tangent portfolio is positive when its return above the risk-free rate is high enough for the risk "
    "it adds.",
    "<p><b>Step 1: look at the return above the risk-free rate.</b> That is what the asset gives.</p>"
    "<p><b>Step 2: look at how it moves with the rest.</b> That is what it costs in risk. With a low covariance the cost is small. With a negative covariance it takes risk away.</p>"
    "<p><b>Step 3: compare the two.</b> A small gain can be worth it if the cost is even smaller.</p>"
    "<p><b>Watch out:</b> do not judge an asset by its own standard deviation or its own Sharpe ratio. Judge it by what happens to the whole portfolio.</p>")

statisk("marko-plass-s01", tema="marko", type="begrep", hjelp=H_PLASS,
        q="<p>You own a stock fund. A bond fund has a much lower expected return and also a lower Sharpe ratio. The correlation between the two is close to zero.</p>"
          "<p>Can it still be right to move some of your money to the bond fund?</p>",
        alternativer=[
            R("Yes, because the risk can fall by more than the return above r<sub>f</sub> does"),
            F("Yes, because spreading the money raises the expected return as well", "It does not. The expected return is the weighted average of the two, so it falls when you add the fund with the lowest return."),
            F("No, because a lower Sharpe ratio always makes the whole portfolio worse", "That compares the funds one by one. Together they have less risk than each of them suggests, because they do not move together."),
            F("No, because a correlation of zero means that the two do not affect each other", "Zero correlation is exactly what makes the mix useful. The bad days of one are not the bad days of the other."),
        ],
        kort="<p><b>Yes.</b> The return falls in a straight line with the weights. The risk falls faster, because the two funds seldom have bad days at the same time. So the Sharpe ratio of the mix can rise.</p>",
        full="<p><b>What you give up and what you get.</b> You give up some return. You get rid of some risk. The question is which of the two falls the most.</p>"
             "<p><b>An example.</b> The stock fund has an expected return of 10% and a standard deviation of 20%. The bond fund has 5% and 12%. The correlation is 0.1 and the risk-free rate 2%. Alone, the stock fund has a "
             "Sharpe ratio of 0.400 and the bond fund 0.250.</p>"
             "<p><b>Move 20% to bonds.</b> The return falls from 10% to 9%. The standard deviation falls from 20% to 16.4%. The Sharpe ratio becomes (9% − 2%)/16.4% = 0.426. That is better than each of the two funds.</p>"
             "<p><b>Why it works.</b> The return above the risk-free rate fell by one eighth. The risk fell by almost one fifth. The best mix of these two has 48% in bonds and a Sharpe ratio of 0.452.</p>"
             "<p><b>When it stops working.</b> With a high correlation the risk falls much less. Then a fund with a low Sharpe ratio has nothing to offer.</p>"
             "<p><b>Remember:</b> judge an asset by what it does to the portfolio.</p>")

statisk("marko-plass-s02", tema="marko", type="begrep", hjelp=H_PLASS,
        q="<p>A gold fund has an expected return slightly below the risk-free rate. It tends to rise when stocks fall. You combine it with a stock fund and maximise the Sharpe ratio.</p>"
          "<p>Can the gold fund get a positive weight?</p>",
        alternativer=[
            R("Yes, if the covariance with stocks is negative enough"),
            F("Yes, but only if its standard deviation is below that of stocks", "Its own risk is not the point. What counts is how it moves together with the stock fund."),
            F("No, since every asset must pay more than the risk-free rate", "That holds for an asset held alone. In a mix, an asset can earn its place by taking away risk."),
            F("No, since it is better to sell it short and invest the money in stocks", "Then you would also be sure to add risk, because gold rises when stocks fall. The two losses would come at the same time."),
        ],
        kort="<p><b>Yes.</b> The gold fund works like an insurance. It costs a little return, but it pays off when stocks do badly. If it takes away enough risk, the Sharpe ratio of the whole rises.</p>",
        full="<p><b>Look at the numerator of the tangent formula.</b> For asset D it is (E(r<sub>D</sub>) − r<sub>f</sub>)σ<sub>E</sub>² − (E(r<sub>E</sub>) − r<sub>f</sub>)σ<sub>D,E</sub>. The first part is negative here. But the "
             "covariance is negative too, so the second part becomes a plus. If it is large enough, the weight is positive.</p>"
             "<p><b>An example.</b> Gold has an expected return of 1.5% and a standard deviation of 20%. Stocks have 10% and 25%. The covariance is −0.02 and the risk-free rate 2%.</p>"
             "<p><b>The numerator:</b> −0.005 × 0.0625 + 0.08 × 0.02 = 0.0012875. It is positive. The tangent portfolio has 29% in gold.</p>"
             "<p><b>What it gives.</b> Stocks alone have a Sharpe ratio of 0.320. With 29% in gold it is 0.339. You lose some return and even more risk.</p>"
             "<p><b>Think of insurance.</b> You expect to lose a little money on it, because the company must live too. You buy it because it pays when things go wrong.</p>"
             "<p><b>Remember:</b> an asset that pays off in bad times can be worth holding even if it earns less than r<sub>f</sub>.</p>")

statisk("marko-plass-s03", tema="marko", type="begrep", hjelp=H_PLASS,
        q="<p>An investor wants the lowest possible risk. She can choose between a safe bond fund, a stock fund with twice the standard deviation and any mix of the two. The correlation between them is 0.2. She puts everything in "
          "the bond fund.</p><p>Is that the safest choice?</p>",
        alternativer=[
            R("No, a small share in the stock fund would lower her risk"),
            F("Yes, since every krone in the stock fund carries more risk", "Alone it does. But a small stock position moves so little with the bonds that the total swings less."),
            F("Yes, since only a negative correlation can lower the risk", "The correlation does not have to be negative. It is enough that it is below the ratio of the two standard deviations."),
            F("No, half in each fund would be the safest mix of all", "That is too much in stocks. The mix with the lowest risk has far more in the fund with the lowest variance."),
        ],
        kort="<p><b>No.</b> The first few percent in stocks lower the risk, because the two funds have their bad days at different times. The lowest risk is reached with mostly bonds and a little stocks.</p>",
        full="<p><b>Why it feels wrong.</b> The stock fund swings twice as much as the bond fund. How can it make her safer? Because the swings do not come at the same time.</p>"
             "<p><b>An example.</b> The bond fund has a standard deviation of 12% and the stock fund 24%. The correlation is 0.2, so the covariance is 0.2 × 0.12 × 0.24 = 0.00576.</p>"
             "<p><b>Everything in bonds:</b> 12.0%.</p>"
             "<p><b>10% in stocks:</b> 11.5%. The risk went down.</p>"
             "<p><b>The best she can do:</b> (0.0576 − 0.00576)/(0.0144 + 0.0576 − 2 × 0.00576) = 85.7% in bonds. The risk is 11.47%.</p>"
             "<p><b>When would she be right?</b> The first krone in stocks lowers the risk only when the correlation is below 12%/24% = 0.5. With a higher correlation the bond fund alone would be the safest choice when short "
             "sales are not allowed.</p>"
             "<p><b>A bonus.</b> Stocks usually have the highest expected return too. Then she gets less risk and more return at the same time. That is why the lower part of the frontier is never used.</p>"
             "<p><b>Remember:</b> the safest asset is seldom the safest portfolio.</p>")

statisk("marko-plass-s04", tema="marko", type="begrep", hjelp=H_PLASS,
        q="<p>Fund D has an expected return of 10%, far above the risk-free rate of 2%. Still, the tangent portfolio of D and E has a negative weight in D.</p><p>What is the most likely reason?</p>",
        alternativer=[
            R("D moves closely with E while E pays more for its risk"),
            F("The correlation between D and E is strongly negative", "Then D would take risk away from E. Together with a high return that gives a large positive weight."),
            F("The investor has a very high risk aversion", "Risk aversion plays no part in the tangent weights. It decides only how much money goes into the mix."),
            F("The expected return of D is lower than that of E", "That alone is not enough. A fund with a lower return usually gets a positive weight, because it spreads the risk."),
        ],
        kort="<p><b>D offers almost the same risk as E, but at a worse price.</b> When two funds move closely together, it pays to hold more of the better one and sell the other one short.</p>",
        full="<p><b>Two funds that are nearly the same.</b> With a high correlation the two funds carry the same kind of risk. Then you want to be paid as much as possible for it. You buy the one with the best pay and sell the other "
             "one short. The short position takes away much of the common risk.</p>"
             "<p><b>An example.</b> D has an expected return of 10% and a standard deviation of 28%. E has 12% and 20%. The correlation is 0.8 and the risk-free rate 2%.</p>"
             "<p><b>The Sharpe ratios:</b> 0.286 for D and 0.500 for E. The tangent portfolio has −43% in D and 143% in E. Its Sharpe ratio is 0.535. That is higher than for E alone.</p>"
             "<p><b>The rule for two assets.</b> D gets a positive weight only when its Sharpe ratio is above the correlation times the Sharpe ratio of E. Here the limit is 0.8 × 0.500 = 0.400. D has only 0.286. "
             "Not on the formula sheet.</p>"
             "<p><b>On the exam.</b> If Solver gives a negative weight in a fund with a good return, it is no mistake. Explain it with the covariance.</p>"
             "<p><b>Remember:</b> a high return does not help an asset that adds too much of the same risk.</p>")


# ---------------------------------------------------------------------------
# marko-typer · systematisk mot usystematisk risiko
# ---------------------------------------------------------------------------
H_TYPER = hjelp3(
    "This is about two kinds of risk: the kind that hits all firms at once and the kind that hits one firm only.",
    "Firm-specific risk averages out when you own many stocks. Systematic risk does not, because all the stocks are hit at the same time. Only the systematic part is left in a well-diversified portfolio.",
    "<p><b>Step 1: ask who is hit.</b> One firm or most firms in the economy?</p>"
    "<p><b>Step 2: ask what happens with many stocks.</b> Bad news for one firm is balanced by good news for another. Bad news for all of them has nothing to balance it.</p>"
    "<p><b>Step 3: draw the conclusion.</b> What you can remove for free gives no extra return. What you cannot remove must be paid for.</p>"
    "<p><b>Watch out:</b> an event can be very large for one firm and still be firm-specific.</p>")

statisk("marko-typer-s01", tema="marko", type="begrep", hjelp=H_TYPER,
        q="<p>You own a well-diversified stock portfolio. Which of these events changes its value noticeably?</p>",
        alternativer=[
            R("The central bank raises the interest rate more than expected"),
            F("One of the firms loses a large lawsuit about a patent", "It is serious for that firm, but the firm is a tiny part of your portfolio. Other firms have good news the same week."),
            F("The founder of one of the firms suddenly leaves the board", "This concerns one firm only. In a large portfolio such news averages out."),
            F("A fire destroys the main factory of one of the firms", "The loss is large for one firm. It is firm-specific, so it almost disappears in a portfolio of many stocks."),
        ],
        kort="<p><b>The interest rate.</b> It hits almost all firms at the same time, so nothing balances it. The three other events concern one firm each and average out.</p>",
        full="<p><b>The test.</b> Ask who is hit. If the event concerns one firm, it is firm-specific. If it concerns most firms at once, it is systematic.</p>"
             "<p><b>The interest rate.</b> A higher rate makes loans more expensive for firms and customers. It also lowers the present value of all future cash flows. Most stocks fall together. Owning more stocks does not "
             "help.</p>"
             "<p><b>The lawsuit, the founder and the fire.</b> Each of them can halve the price of one stock. If that stock is 0.5% of your portfolio, you lose 0.25%. In the same week other firms win lawsuits and sign new "
             "contracts. In sum you hardly notice.</p>"
             "<p><b>Other systematic events:</b> a recession, a change in inflation, a jump in the oil price for a whole economy that depends on oil.</p>"
             "<p><b>Other firm-specific events:</b> a product recall, a strike in one firm, a failed medical trial.</p>"
             "<p><b>Remember:</b> the size of the event for the firm is not the point. How many firms it hits is.</p>")

statisk("marko-typer-s02", tema="marko", type="begrep", hjelp=H_TYPER,
        q="<p>An investor holds 200 stocks with equal weights. The stocks come from many industries. Their pairwise correlations are positive.</p><p>Which risk does she have left?</p>",
        alternativer=[
            R("Almost only the part that the stocks have in common"),
            F("Almost none, since the money is spread over so many stocks", "Spreading removes only what is special for each stock. With positive correlations they still rise and fall together to some degree."),
            F("The average of the standard deviations of the 200 stocks", "That would need a correlation of 1 between all of them. With a lower correlation much of the risk disappears."),
            F("Almost only the part that is special for each of the stocks", "That is the part that disappears. With 200 stocks each one is only half a percent of the portfolio."),
        ],
        kort="<p><b>The common part.</b> The surprises in single firms average out over 200 stocks. What moves all of them at the same time stays, however many she buys.</p>",
        full="<p><b>Split the variance in two.</b> With n similar stocks and equal weights it is σ<sub>P</sub>² = σ²/n + (1 − 1/n) × covariance. The first part is the firms' own risk. The second is what they share.</p>"
             "<p><b>Let n grow.</b> The first part is divided by n, so it goes towards zero. The second part goes towards the covariance and stays there.</p>"
             "<p><b>An example.</b> Every stock has a standard deviation of 40% and the correlation is 0.25. The covariance is 0.25 × 0.40² = 0.04.</p>"
             "<ul><li><b>1 stock:</b> 40.0%</li><li><b>10 stocks:</b> 22.8%</li><li><b>200 stocks:</b> 20.1%</li><li><b>The limit:</b> √0.04 = 20.0%</li></ul>"
             "<p><b>Read the numbers.</b> The first ten stocks do most of the work. The next 190 take away less than three percentage points. Nothing brings her below 20%.</p>"
             "<p><b>What the names mean.</b> The part that stays is called systematic risk or market risk. The part that disappears is called firm-specific, unsystematic or diversifiable risk.</p>"
             "<p><b>Remember:</b> the average covariance decides the risk of a large portfolio. The single variances do not.</p>")

statisk("marko-typer-s03", tema="marko", type="begrep", hjelp=H_TYPER,
        q="<p>Why should you not expect a higher return for carrying firm-specific risk?</p>",
        alternativer=[
            R("Because investors can get rid of it for free by holding many stocks"),
            F("Because it is always smaller than the systematic risk of the stock", "It is often the larger of the two for a single stock. The size is not what matters here."),
            F("Because it cannot be measured with a standard deviation", "It can. It is the part of the variance that the stock does not share with the others."),
            F("Because it only leads to gains and losses that are small", "The gains and losses can be huge for the one who owns only this stock. But a diversified owner hardly notices them."),
        ],
        kort="<p><b>It costs nothing to avoid.</b> Those who hold many stocks do not feel this risk. They are willing to pay the full price for the stock, so nobody gets an extra return for carrying it.</p>",
        full="<p><b>Think of who sets the price.</b> Two people look at the same stock. One owns nothing else. The other owns hundreds of stocks. The first one feels all the risk of the stock. The second feels only the part that it "
             "shares with the market.</p>"
             "<p><b>Step 1: the first person wants a discount.</b> She carries a lot of risk, so she would like a low price and a high expected return.</p>"
             "<p><b>Step 2: the second person does not need one.</b> For him the firm-specific part disappears. He is willing to pay more.</p>"
             "<p><b>Step 3: the price follows him.</b> There are many diversified investors with a lot of money. They push the price up until the expected return pays for the systematic risk only.</p>"
             "<p><b>What it means for you.</b> If you hold one stock, you carry a risk that nobody pays you for. That is the strongest argument for spreading your money.</p>"
             "<p><b>Where you meet it again.</b> The CAPM uses the same idea. The expected return depends on beta, not on the total standard deviation.</p>"
             "<p><b>Remember:</b> you are paid for risk you cannot remove, not for risk you could have removed.</p>")

statisk("marko-typer-s04", tema="marko", type="begrep", hjelp=H_TYPER,
        q="<p>You go from 1 to 10 stocks and the risk of your portfolio falls a lot. You go from 50 to 100 stocks and it hardly changes. All stocks have the same risk and the same positive correlation with each other.</p>"
          "<p>Why?</p>",
        alternativer=[
            R("Nearly all the risk that can be removed is gone at 50 stocks"),
            F("The new stocks are more correlated than the first ones were", "The correlation is the same for all pairs here. The effect fades also when the new stocks are just as good as the old ones."),
            F("The expected return rises too, which makes up for the lower risk", "The expected return has no effect on the standard deviation. It is also the same for any number of equal stocks."),
            F("Each stock has a smaller weight, so it adds more risk than before", "A smaller weight makes the stock's own risk matter less, not more."),
        ],
        kort="<p><b>There is little left to remove.</b> The firm-specific part is divided by the number of stocks. With 50 stocks it is already only 2% of what it was. The common part never goes away.</p>",
        full="<p><b>The firm-specific part shrinks like 1/n.</b> The formula for n similar stocks is σ<sub>P</sub>² = σ²/n + (1 − 1/n)ρσ². Written another way: σ<sub>P</sub>² = ρσ² + (1 − ρ)σ²/n. The first part is fixed. Only the second "
             "part falls with n.</p>"
             "<p><b>An example with σ = 40% and ρ = 0.25.</b> The fixed part is 0.04. The other part is 0.12/n.</p>"
             "<table class=\"data\"><thead><tr><th>Stocks</th><th class=\"n\">Part that falls</th><th class=\"n\">σ</th></tr></thead><tbody>"
             "<tr><td>1</td><td class=\"n\">0.1200</td><td class=\"n\">40.0%</td></tr><tr><td>10</td><td class=\"n\">0.0120</td><td class=\"n\">22.8%</td></tr>"
             "<tr><td>50</td><td class=\"n\">0.0024</td><td class=\"n\">20.6%</td></tr><tr><td>100</td><td class=\"n\">0.0012</td><td class=\"n\">20.3%</td></tr></tbody></table>"
             "<p><b>Read the table.</b> The first nine extra stocks take away 17 percentage points. The 50 extra stocks at the end take away 0.3.</p>"
             "<p><b>What you can use it for.</b> You do not need every stock in the market. A few dozen from different industries give most of the effect. After that, the way to lower the risk is to find assets with a lower "
             "correlation or to hold more at the risk-free rate.</p>"
             "<p><b>Remember:</b> diversification works fast at first and then almost not at all.</p>")

statisk("marko-typer-s05", tema="marko", type="begrep", hjelp=H_TYPER,
        q="<p>Two stocks have the same standard deviation. Almost all the risk of stock X comes from the business cycle. Almost all the risk of stock Y comes from the search for one new medicine.</p>"
          "<p>You own a large diversified portfolio and add a little of one of them. Which one adds the most risk?</p>",
        alternativer=[
            R("Stock X, since its risk is shared with the rest of the portfolio"),
            F("Stock Y, since nobody knows whether the medicine will work", "That is uncertain, but it has nothing to do with your other stocks. In a large portfolio it averages out."),
            F("Both add the same, since they have the same standard deviation", "The standard deviation counts both kinds of risk. In a large portfolio only the common kind is left."),
            F("Neither, since a diversified portfolio removes the risk of both", "It removes the risk that is special for one firm. The business cycle hits your other stocks at the same time."),
        ],
        kort="<p><b>Stock X.</b> When the economy turns down, X falls together with everything else you own. The fate of the medicine has nothing to do with your other stocks.</p>",
        full="<p><b>What a small position adds.</b> In a large portfolio the extra risk from a new stock depends on its covariance with the rest. Its own variance hardly matters, because the weight is small and is squared.</p>"
             "<p><b>Stock X.</b> It has a high covariance with the others, since they all depend on the business cycle. In a recession you lose on X and on the rest at the same time.</p>"
             "<p><b>Stock Y.</b> The medicine works or it does not. That says nothing about the rest of the economy. The covariance is close to zero, so Y adds almost no risk.</p>"
             "<p><b>What it means for the return.</b> Investors who hold many stocks want to be paid for X but not for Y. So you should expect a higher return on X, even though the two look equally risky on their own.</p>"
             "<p><b>If you owned only one stock,</b> the two would be equally risky for you. That is why the standard deviation is the right measure for a whole portfolio, but not for one stock inside it.</p>"
             "<p><b>Remember:</b> inside a portfolio, covariance is the risk that counts.</p>")
