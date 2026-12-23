# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «capm» (prefiks capm-): beta, krevd avkastning, risikofri rente fra en
   risikopremie, alfa, kurser, effektive porteføljer, to investorer og «er dette mulig i CAPM?».
   Kontrakten er docs/fie400-forfatterspek.md § 7.

   Familier (regnespørsmål med tallsvar)
     capm-beta        beta fra kovarians, varians, korrelasjon, scenarioer og for en del av markedet
     capm-krav        krevd avkastning fra SML, også når beta må regnes ut først
     capm-rf          risikofri rente fra en risikopremie eller fra to aksjer på SML
     capm-premie      risikopremie mot forventet avkastning (tabellen fra våren 2024)
     capm-portefolje  beta og krevd avkastning for en portefølje, vekt og fusjon
     capm-alfa        alfa, over- eller underpriset
     capm-nestekurs   forventet kurs om ett år, med og uten utbytte
     capm-kurs        kurs i dag: ett år, to utfall, fast utbytte og vekst
     capm-tvilling    effektiv portefølje med samme avkastning, risiko eller beta som en aksje
     capm-investor    investorer med ulik A: andel i markedet, lån og beholdning
     capm-aversjon    markedets risikopremie fra risikoaversjon og varians
     capm-mulig       er tallene mulige i CAPM? (tekstsvar, to varianter med tall)
     capm-endring     ny beta, nytt krav og ny kurs når kovariansen endres
     capm-negativ     aktivum med negativ beta

   Statiske grupper: capm-systematisk, capm-smlcml, capm-underpriset, capm-sammeport.

   Konvensjoner (kart/pensum-capm-apt.md): ett år om gangen, årlig rente, utbyttet kommer om ett år
   og er ikke med i kursen da, «risk premium» er forventet avkastning minus risikofri rente. Tallene
   er valgt slik at mellomleddene går opp med tre desimaler.
"""
from trening_lib import *  # noqa: F401,F403

KJERNE = {"capm-krav", "capm-rf", "capm-nestekurs", "capm-mulig", "capm-sammeport"}
TOPP = {"capm-nestekurs", "capm-mulig"}
NAVN = {
    "capm-systematisk": "Why only systematic risk is rewarded",
    "capm-smlcml": "Which line prices what: SML against CML",
    "capm-underpriset": "What happens to a mispriced stock",
    "capm-sammeport": "Why investors with different risk aversion hold the same stocks",
}

# Slik formelarket skriver symbolene.
RF, ERM, ERI = "r<sub>f</sub>", "E(r<sub>M</sub>)", "E(r<sub>i</sub>)"
SM, SM2, SI = "σ<sub>M</sub>", "σ<sub>M</sub><sup>2</sup>", "σ<sub>i</sub>"
KOV, RHO, BI = "σ<sub>i,M</sub>", "ρ<sub>i,M</sub>", "β<sub>i</sub>"

FIRMA = ["Tindra Foods", "Havnes Shipping", "Lyngmo Software", "Kvitvik Power", "Rognan Seafood", "Elvestad Paper",
         "Bjerkeli Retail", "Solbakk Hotels", "Varden Robotics", "Nesheim Salmon", "Ormdal Timber", "Fjordlys Media",
         "Granli Pharma", "Steindal Mining", "Hegra Insurance", "Myrland Telecom"]
FOLK = ["Ida", "Jonas", "Sara", "Sindre", "Nora", "Emil", "Maja", "Oskar", "Tuva", "Henrik"]

PROSENT = dict(skala=100, enhet="%", rel=0.002, abs=0.051)     # brøk i koden, prosent i feltet
TALLET = dict(rel=0.002, abs=0.0006)                           # betaer, korrelasjoner og Sharpe-rater


# ---------------------------------------------------------------- hjelpere
def _p(x, maxd=3, mind=0):
    """Brøk til prosent i korteste eksakte form: 0.116 → «11.6%», ellers maxd desimaler."""
    for d in range(mind, maxd + 1):
        if abs(rund(x * 100, d) - x * 100) < 1e-7:
            return tall(x * 100, d) + "%"
    return tall(x * 100, maxd) + "%"


def _t(x, maxd=3, mind=0):
    """Tall i korteste eksakte form: 1.2 → «1.2», ellers maxd desimaler."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _pp(x, maxd=3):
    """Differanse mellom to prosenttall: 0.036 → «3.6 percentage points»."""
    return _p(x, maxd)[:-1] + " percentage point" + ("" if abs(abs(x) - 0.01) < 1e-12 else "s")


def _des(x, maks=3, minst=0):
    """Hvor mange desimaler tallet trenger for å vises eksakt, høyst maks."""
    for d in range(minst, maks + 1):
        if abs(rund(x, d) - x) < 1e-7:
            return d
    return maks


def _pengevis(v, x):
    """Formatet for beløpene i ett spørsmål: to desimaler, tre når svaret x trenger det, ingen når
       det er et helt beløp på minst tusen."""
    d = _des(x, 3)
    d = 0 if d == 0 and abs(x) >= 1000 else max(2, d)
    return lambda b: penger(b, d, v)


def _m(x, v="NOK", maks=3):
    """Beløp i korteste form: «NOK 107.20», «NOK 25», «$9.40»."""
    d = _des(x, maks)
    return penger(x, 2 if d == 1 else d, v)


def _b(x, maks=3):
    """Beløp uten valuta: «107.40», «25», «78.125»."""
    d = _des(x, maks)
    return tall(x, 2 if d == 1 else d)


def _par(x, maxd=4):
    """Tall som kan være negativt i et regnestykke: 0.4 → «0.4», −0.6 → «(−0.6)»."""
    return _t(x, maxd) if x >= 0 else f"({_t(x, maxd)})"


def _krev(d, *tall_):
    """Avvis når et mellomledd ikke går opp med d desimaler. Da kan leseren følge regnestykket."""
    for x in tall_:
        if abs(rund(x, d) - x) > 1e-9:
            raise Avvis(f"{x} går ikke opp med {d} desimaler")


def _krevp(d, *tall_):
    """Som _krev, for brøker som vises i prosent."""
    _krev(d, *[x * 100 for x in tall_])


def _godta(svar, avrundet, rel=0.002, abs_=0.0):
    """Et svar som bygger på mellomledd med tre desimaler, skal også godtas."""
    for x in avrundet:
        if abs(x - svar) > 0.9 * max(rel * abs(svar), abs_):
            raise Avvis("avrundet mellomledd faller utenfor toleransen")


def _alt(r, svar, vis, feller, fast=1, rel=0.021, avst=0.0):
    """Fasiten og tre feller. feller: [(verdi, felletekst)] med de vanligste først. De `fast` første er
       alltid med, resten trekkes. Alle ligger minst rel og avst fra fasiten og fra hverandre."""
    def ok(v, valgt):
        return v is not None and all(not nær(v, x, rel) and abs(v - x) > avst for x in [svar] + [w for w, _ in valgt])
    valgt = []
    for v, tekst in feller[:fast]:
        if not ok(v, valgt):
            raise Avvis("den viktigste fella ligger for nær")
        valgt.append((v, tekst))
    rest = list(feller[fast:])
    r.shuffle(rest)
    for v, tekst in rest:
        if len(valgt) == 3:
            break
        if ok(v, valgt):
            valgt.append((v, tekst))
    if len(valgt) < 3:
        raise Avvis("for få feller som skiller seg fra svaret")
    return [R(vis(svar), svar)] + [F(vis(v), tekst, v) for v, tekst in valgt]


def _prosent(r, svar, feller, fast=1, maxd=None):
    """Alternativene når svaret er en brøk som vises i prosent."""
    d = max(2, _des(svar * 100, 3)) if maxd is None else maxd
    return _alt(r, svar, lambda v: _p(v, d), feller, fast, avst=0.0012)


def _tallene(r, svar, feller, fast=1):
    """Alternativene når svaret er en beta, korrelasjon eller Sharpe-rate."""
    return _alt(r, svar, lambda v: _t(v, 3), feller, fast, avst=0.0025)


def _penger(r, svar, v, feller, fast=1):
    return _alt(r, svar, _pengevis(v, svar), feller, fast)


def _penger_to(r, svar, v, feller, fast=1):
    """Beløp som ikke går opp, alltid med to desimaler."""
    return _alt(r, svar, lambda b: penger(b, 2, v), feller, fast)


def _full(hva, steg, sjekk, husk):
    """Gjennomgangen: begrepet, stegene, en kontroll og regelen på én linje."""
    ut = f"<p>{hva}</p>"
    for i, (tittel, tekst) in enumerate(steg, 1):
        ut += f"<p><b>Step {i}: {tittel}.</b> {tekst}</p>"
    return ut + f"<p><b>Check.</b> {sjekk}</p><p><b>Remember:</b> {husk}</p>"


def _fam(id, former, tittel, hjelp, type="regne"):
    """Som @familie, men hver variant har sin egen form: funksjonen får (r, form), og former[n] er
       formen til variant n + 1. En avvist trekning prøver samme form på nytt, så formene fordeler
       seg slik listen sier. antall er lengden på listen."""
    def dek(fn):
        nr = [0]

        def variant(r):
            for _ in range(4000):
                try:
                    sp = fn(r, former[nr[0] % len(former)])
                except Avvis:
                    continue
                nr[0] += 1
                return sp
            raise Avvis(f"fant ingen gode tall for formen {former[nr[0] % len(former)]}")
        familie(id, tema="capm", antall=len(former), tittel=tittel, type=type, hjelp=hjelp)(variant)
        return fn
    return dek


def _tab(hode, rader):
    """Liten tabell: første kolonne er navnet, resten er tall."""
    def rad(celler, tagg):
        return "<tr>" + "".join(f'<{tagg}{" class=" + chr(34) + "n" + chr(34) if i else ""}>{c}</{tagg}>'
                                for i, c in enumerate(celler)) + "</tr>"
    return ('<table class="data"><thead>' + rad(hode, "th") + "</thead><tbody>"
            + "".join(rad(x, "td") for x in rader) + "</tbody></table>")


def _marked(r, rf=(10, 45), mp=(40, 80)):
    """Risikofri rente og markedspremie i halve prosentpoeng: (r_f, premie, E(r_M))."""
    f = r.randrange(rf[0], rf[1] + 1, 5) / 1000
    p = r.randrange(mp[0], mp[1] + 1, 5) / 1000
    return f, p, rund(f + p, 4)


def _aksjerisiko(r, b, sm, lav=0.35, hoy=0.8):
    """Et standardavvik i hele prosent som passer til betaen: korrelasjonen ligger mellom lav og hoy."""
    kand = [s / 100 for s in range(16, 49) if lav <= abs(b) * sm / (s / 100) <= hoy and abs(s / 100 - sm) > 0.015]
    if not kand:
        raise Avvis("ingen passende standardavvik")
    return r.choice(kand)


def _er(b):
    """«more», «less» eller «as much» markedsrisiko enn markedet selv."""
    return "more market risk than the market itself" if b > 1 else "less market risk than the market itself"


# ---------------------------------------------------------------------------
# capm-beta · Beta fra kovarians eller korrelasjon
# ---------------------------------------------------------------------------
HVA_BETA = ("Beta says how much market risk a stock carries. When the market moves by 1%, a stock with a beta of 1.5 moves by 1.5% on "
            "average. The rest of its movements come from news about the firm itself. In the CAPM beta is the only risk that is paid for.")


@_fam("capm-beta", ["kov", "kor", "scenario", "kov", "kor", "sigmaM", "varians", "kor", "del", "rho"],
      tittel="Beta from a covariance or a correlation",
      hjelp=hjelp3(
          "This is about beta: how much a stock moves with the market portfolio. Find out what you are given before you choose a formula.",
          "On the formula sheet: β<sub>i</sub> = σ<sub>i,M</sub>/σ<sub>M</sub><sup>2</sup>, covariance over the <i>variance</i> of the market. "
          "Not on the sheet: σ<sub>i,M</sub> = ρ<sub>i,M</sub>σ<sub>i</sub>σ<sub>M</sub>, so β<sub>i</sub> = "
          "ρ<sub>i,M</sub>σ<sub>i</sub>/σ<sub>M</sub>.",
          "<p><b>Step 1: sort the numbers.</b> A covariance is a small decimal. A correlation lies between −1 and 1. Check whether you have "
          "the market's standard deviation or its variance.</p>"
          "<p><b>Step 2: covariance given.</b> Divide it by the variance of the market. Square the standard deviation in decimals first.</p>"
          "<p><b>Step 3: correlation given.</b> Multiply it by the stock's standard deviation and divide by the market's. Turn the formula "
          "around when another number is missing.</p>"
          "<p><b>Watch out:</b> total risk is not beta. Without the covariance or the correlation you cannot find beta.</p>"))
def _(r, form):
    X = r.choice(FIRMA)
    if form in ("kov", "varians", "kor", "rho", "sigmaM"):
        sm = r.choice([0.12, 0.15, 0.16, 0.18, 0.20, 0.22, 0.25])
        b = r.randrange(40, 191, 5) / 100
        if b == 1:
            raise Avvis("beta lik 1")
        si = _aksjerisiko(r, b, sm)
        kov, rho = b * sm ** 2, b * sm / si
    if form in ("kov", "varians"):
        _krev(4, kov)
        riktig = "Read the result: beta is " + ("above" if b > 1 else "below") + f" 1, so {X} carries {_er(b)}."
        kor_sjekk = (f"The correlation this implies is {_t(kov, 4)}/({_t(si, 2)} × {_t(sm, 2)}) = {_t(rho)}. It lies between −1 and 1, so the "
                     "numbers can be real. The stock's own standard deviation is not needed for beta.")
        if form == "kov":
            q = (f"<p>{X} has a standard deviation of {_p(si)}. The covariance between its return and the return on the market portfolio is "
                 f"{_t(kov, 4)}. The market portfolio has a standard deviation of {_p(sm)}.</p><p>What is the beta of {X}?</p>")
            f_first = (kov / sm, "You divided by the standard deviation of the market. Beta divides by the variance, so square it first.")
            steg1 = ("the variance of the market", f"Square the standard deviation in decimals: {_t(sm, 2)}<sup>2</sup> = {_t(sm ** 2, 4)}. Work in "
                     "decimals because the covariance is a decimal.")
            regn = f"{_t(kov, 4)}/{_t(sm, 2)}<sup>2</sup> = {_t(kov, 4)}/{_t(sm ** 2, 4)}"
        else:
            q = (f"<p>The return on {X} has a variance of {_t(si ** 2, 4)}. The variance of the return on the market portfolio is "
                 f"{_t(sm ** 2, 4)}. The covariance between the two is {_t(kov, 4)}.</p><p>What is the beta of {X}?</p>")
            f_first = (kov / sm, "You took the square root of the market's variance before you divided. The covariance is divided by the variance "
                                 "itself.")
            steg1 = ("which numbers count", f"The market's variance is given directly, so there is nothing to square. The variance of {X} is "
                     "extra information.")
            regn = f"{_t(kov, 4)}/{_t(sm ** 2, 4)}"
        feller = [f_first,
                  (kov / si ** 2, f"You divided by the variance of {X}. Beta compares the covariance with the variance of the market."),
                  (rho, "This is the correlation. You divided by both standard deviations. Beta divides by the market's variance."),
                  (sm ** 2 / kov, "The fraction is upside down. The covariance goes on top."),
                  (si / sm, "This is one standard deviation over the other. It ignores the covariance, so it counts firm-specific risk as "
                            "market risk.")]
        kort = f"<p><b>{_t(b)}.</b> β = {KOV}/{SM2} = {regn} = {_t(b)}. The total risk of the stock is not needed.</p>"
        full = _full(HVA_BETA, [steg1, ("divide", f"β<sub>i</sub> = {KOV}/{SM2} = {regn} = <b>{_t(b)}</b>. This formula is on the sheet."),
                                ("read the result", riktig[len("Read the result: "):][0].upper() + riktig[len("Read the result: "):][1:])],
                     kor_sjekk, "covariance with the market over the variance of the market.")
        return sporsmal(q, _tallene(r, b, feller), kort, full, tall=tallsvar(**TALLET))

    if form == "kor":
        rho = r.randrange(30, 91, 5) / 100
        si = r.randrange(20, 47) / 100
        b = rho * si / sm
        _krev(3, b)
        if not 0.4 <= b <= 1.95 or abs(b - 1) < 0.02:
            raise Avvis("beta utenfor")
        feller = [
            (si / sm, "The correlation is left out. The ratio of the standard deviations is beta only when the stock moves in perfect step with "
                      "the market."),
            (rho * sm / si, "The standard deviations are swapped. The stock's risk goes on top and the market's below."),
            (rho * si * sm, "This is the covariance. You still have to divide by the variance of the market."),
            (rho, "This is the correlation. It says how closely the two move together, not how much the stock moves."),
        ]
        q = (f"<p>The return on {X} has a standard deviation of {_p(si)} and a correlation of {_t(rho, 2)} with the return on the market "
             f"portfolio. The market portfolio has a standard deviation of {_p(sm)}.</p><p>What is the beta of {X}?</p>")
        kort = (f"<p><b>{_t(b)}.</b> β = {RHO}{SI}/{SM} = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. Not on the formula sheet: it follows from "
                f"{KOV} = {RHO}{SI}{SM}.</p>")
        full = _full(HVA_BETA, [
            ("from correlation to covariance", f"The sheet needs a covariance and you have a correlation. {KOV} = {RHO}{SI}{SM} = {_t(rho, 2)} × "
             f"{_t(si, 2)} × {_t(sm, 2)} = {_t(rho * si * sm, 6)}. You have to remember this link."),
            ("divide by the market's variance", f"β<sub>i</sub> = {_t(rho * si * sm, 6)}/{_t(sm, 2)}<sup>2</sup> = <b>{_t(b)}</b>."),
            ("the short way", f"One {SM} cancels, so β<sub>i</sub> = {RHO}{SI}/{SM} = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. Percent is fine "
             "here because the units cancel.")],
            f"Beta can never be larger than {SI}/{SM} = {_t(si / sm)}, since a correlation is at most 1. {_t(b)} is below that.",
            "correlation times the stock's risk over the market's risk.")
        return sporsmal(q, _tallene(r, b, feller), kort, full, tall=tallsvar(**TALLET))

    if form == "rho":
        _krev(3, rho)
        feller = [
            (b * si / sm, "The standard deviations are swapped. Solve the beta formula for the correlation: the market's risk ends up on top."),
            (b * sm ** 2, "This is the covariance. Divide it by both standard deviations to get a correlation."),
            (sm / si, "Beta is left out. This is what the correlation would be with a beta of 1."),
            (b * sm ** 2 / si ** 2, "You divided the covariance by the variance of the stock. A correlation divides by the product of the two "
                                    "standard deviations."),
        ]
        if any(v > 1.0 for v, _ in feller[1:]):
            raise Avvis("felle over 1")
        q = (f"<p>{X} has a beta of {_t(b, 2)} and a standard deviation of {_p(si)}. The market portfolio has a standard deviation of "
             f"{_p(sm)}.</p><p>What is the correlation between {X} and the market portfolio?</p>")
        kort = (f"<p><b>{_t(rho)}.</b> β = {RHO}{SI}/{SM} turned around: {RHO} = β{SM}/{SI} = {_t(b, 2)} × {_p(sm)}/{_p(si)} = {_t(rho)}.</p>")
        full = _full("Beta mixes two things: how closely the stock follows the market and how much it moves. The correlation is only the first "
                     "part. Take the size of the movements out of beta and the correlation is left.", [
            ("the link", f"β<sub>i</sub> = {RHO}{SI}/{SM}. It is not on the sheet. It follows from {KOV} = {RHO}{SI}{SM}."),
            ("turn it around", f"Multiply by {SM} and divide by {SI}: {RHO} = β<sub>i</sub>{SM}/{SI}."),
            ("insert", f"{RHO} = {_t(b, 2)} × {_p(sm)}/{_p(si)} = <b>{_t(rho)}</b>.")],
            f"Go back: {_t(rho)} × {_p(si)}/{_p(sm)} = {_t(b, 2)}. The answer lies between −1 and 1, as every correlation must.",
            "beta times the market's risk over the stock's risk gives the correlation.")
        return sporsmal(q, _tallene(r, rho, feller), kort, full, tall=tallsvar(**TALLET))

    if form == "sigmaM":
        rho = r.randrange(35, 86, 5) / 100
        b = r.choice([0.6, 0.7, 0.75, 0.8, 0.9, 1.2, 1.25, 1.4, 1.5, 1.6])
        si = r.randrange(20, 47) / 100
        sm = rho * si / b
        _krevp(2, sm)
        if not 0.12 <= sm <= 0.26:
            raise Avvis("markedsrisikoen er urimelig")
        feller = [
            (si / b, "The correlation is left out. Only the part of the stock's risk that follows the market belongs in the numerator."),
            (rho * si * b, "You multiplied by beta. Solve β = ρσ/σ for the market's standard deviation: beta ends up below the line."),
            (rho * si, "This is the systematic part of the stock's risk. It still has to be divided by beta."),
            (b * si / rho, "Correlation and beta have changed places."),
        ]
        feller = [(v, t.replace("β = ρσ/σ", "the beta formula")) for v, t in feller]
        q = (f"<p>{X} has a beta of {_t(b, 2)}, a standard deviation of {_p(si)} and a correlation of {_t(rho, 2)} with the market "
             f"portfolio.</p><p>What is the standard deviation of the market portfolio?</p>")
        kort = (f"<p><b>{_p(sm)}.</b> β = {RHO}{SI}/{SM} turned around: {SM} = {RHO}{SI}/β = {_t(rho, 2)} × {_p(si)}/{_t(b, 2)} = {_p(sm)}.</p>")
        full = _full("Beta, the correlation and the two standard deviations are tied together by one equation. Know three of them and you can "
                     "find the fourth. The market's risk is often missing on purpose, because the next part of the task needs it.", [
            ("write the link", f"β<sub>i</sub> = {RHO}{SI}/{SM}. It is not on the sheet, so learn it."),
            ("turn it around", f"Multiply by {SM} and divide by beta: {SM} = {RHO}{SI}/β<sub>i</sub>."),
            ("insert", f"The systematic part of the stock's risk is {_t(rho, 2)} × {_p(si)} = {_p(rho * si)}. Divide by {_t(b, 2)}: {SM} = "
             f"<b>{_p(sm)}</b>.")],
            f"Go back: {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b, 2)}, the beta you started with.",
            "beta, correlation and two standard deviations: three known, one to find.")
        return sporsmal(q, _prosent(r, sm, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "scenario":
        p = r.choice([(0.25, 0.5, 0.25), (0.2, 0.5, 0.3), (0.3, 0.5, 0.2), (0.2, 0.6, 0.2), (0.3, 0.4, 0.3), (0.1, 0.6, 0.3), (0.2, 0.4, 0.4)])
        m = [r.randrange(-18, -3), r.randrange(4, 13), r.randrange(15, 31)]
        x = [r.randrange(-34, 3), r.randrange(2, 19), r.randrange(12, 46)]
        em, ex = sum(a * b_ for a, b_ in zip(p, m)), sum(a * b_ for a, b_ in zip(p, x))
        if abs(em - round(em)) > 1e-9 or abs(ex - round(ex)) > 1e-9 or not 6 <= em <= 11 or not 5 <= ex <= 18:
            raise Avvis("forventningene er ikke hele")
        var = sum(a * (v - em) ** 2 for a, v in zip(p, m)) / 1e4
        kov = sum(a * (v - em) * (w - ex) for a, v, w in zip(p, m, x)) / 1e4
        b = kov / var
        _krev(2, b)
        _krev(5, var, kov)
        if not 0.5 <= b <= 2.0 or abs(b - 1) < 0.04:
            raise Avvis("beta utenfor")
        lm, lx = sum(m) / 3, sum(x) / 3
        lik = sum((v - lm) * (w - lx) for v, w in zip(m, x)) / sum((v - lm) ** 2 for v in m)
        rå = sum(a * v * w for a, v, w in zip(p, m, x)) / sum(a * v * v for a, v in zip(p, m))
        feller = [
            (lik, "The three scenarios got equal weight. They are not equally likely, so use the probabilities in the means, the variance and the "
                  "covariance."),
            (rå, "You multiplied the returns themselves. A covariance uses deviations: subtract the expected return first."),
            ((x[2] - x[0]) / (m[2] - m[0]), "This is the slope between the worst and the best scenario. It leaves out the middle one and the "
                                            "probabilities."),
            (kov / var ** 0.5, "You divided by the standard deviation of the market. Beta divides by the variance."),
        ]
        navn = ["Recession", "Normal growth", "Boom"]
        def pr(v):
            return prosent_tekst(v, 0)
        q = (f"<p>The table shows next year's returns in three scenarios.</p>"
             + _tab(["Scenario", "Probability", "Market", X], [[navn[i], _t(p[i], 2), pr(m[i]), pr(x[i])] for i in range(3)])
             + f"<p>What is the beta of {X}?</p>")
        dev = _tab(["Scenario", "Probability", "Market minus mean", "Stock minus mean"],
                   [[navn[i], _t(p[i], 2), pr(m[i] - em), pr(x[i] - ex)] for i in range(3)])
        kort = (f"<p><b>{_t(b)}.</b> Means: market {pr(em)}, stock {pr(ex)}. Covariance {_t(kov, 5)}, variance of the market {_t(var, 5)}. β = "
                f"{_t(kov, 5)}/{_t(var, 5)} = {_t(b)}.</p>")
        full = _full(HVA_BETA, [
            ("the expected returns", f"Weight each return with its probability. {ERM} = {pr(em)} and the stock's expected return is {pr(ex)}."),
            ("the deviations", f"Subtract the means.</p>{dev}<p>These are the surprises. Covariance and variance are built from them."),
            ("covariance and variance", f"Multiply the two deviations in each row, weight with the probability and add up: {KOV} = {_t(kov, 5)}. Do the "
             f"same with the market's deviation squared: {SM2} = {_t(var, 5)}."),
            ("divide", f"β<sub>i</sub> = {_t(kov, 5)}/{_t(var, 5)} = <b>{_t(b)}</b>.")],
            "The deviations, weighted with the probabilities, must add up to zero in each column. If they do not, a mean is wrong.",
            "means first, then deviations, then covariance over variance.")
        return sporsmal(q, _tallene(r, b, feller), kort, full, tall=tallsvar(rel=0.002, abs=0.0015))

    # del: et aktivum som selv er en del av markedet (høsten 2018)
    wa = r.choice([0.5, 0.6, 0.7, 0.75, 0.8])
    sa, sb = r.choice([0.16, 0.18, 0.2, 0.22, 0.25]), r.choice([0.05, 0.06, 0.08, 0.1])
    rho = r.choice([0.1, 0.15, 0.2, 0.25, 0.3])
    kab = rho * sa * sb
    var = wa ** 2 * sa ** 2 + (1 - wa) ** 2 * sb ** 2 + 2 * wa * (1 - wa) * kab
    ka = wa * sa ** 2 + (1 - wa) * kab
    b = ka / var
    bb = (1 - (wa * b)) / (1 - wa)
    feller = [
        (wa * sa ** 2 / var, "Only the shares' own variance is in the numerator. The market also contains bonds, so the covariance with them counts "
                             "too."),
        (sa / var ** 0.5, "This is one standard deviation over the other. It is beta only if shares and the market move in perfect step."),
        (rho * sa / var ** 0.5, "The correlation given is between shares and bonds. You need the covariance between shares and the whole market."),
        (sa ** 2 / var, "This is the shares' variance over the market's variance. The shares are only a part of the market, so weight it."),
        ((1 - wa) * kab / var, "Only the covariance with bonds is in the numerator. The shares are in the market themselves."),
    ]
    q = (f"<p>In a small economy the market portfolio consists of {_p(wa)} shares and {_p(1 - wa)} bonds. Shares have a standard deviation of "
         f"{_p(sa)}, bonds {_p(sb)}. The correlation between shares and bonds is {_t(rho, 2)}.</p>"
         "<p>What is the beta of the shares against this market portfolio?</p>")
    kort = (f"<p><b>{_t(b)}.</b> Covariance with the market = {_t(wa, 2)} × {_t(sa, 2)}<sup>2</sup> + {_t(1 - wa, 2)} × {_t(kab, 5)} = {_t(ka, 6)}. "
            f"Variance of the market = {_t(var, 6)}. β = {_t(b)}.</p>")
    full = _full("The shares are themselves a part of the market. They move with the market for two reasons: they move with themselves and they move "
                 "a little with the bonds.", [
        ("the covariance between shares and bonds", f"ρσσ = {_t(rho, 2)} × {_t(sa, 2)} × {_t(sb, 2)} = {_t(kab, 5)}.".replace("ρσσ", "Correlation times "
                                                                                                                   "both standard deviations")),
        ("the covariance with the market", f"Weight the two sources: {_t(wa, 2)} × {_t(sa, 2)}<sup>2</sup> + {_t(1 - wa, 2)} × {_t(kab, 5)} = "
         f"{_t(ka, 6)}. The first part is the shares' own variance."),
        ("the variance of the market", "Use the portfolio variance on the sheet: "
         f"{_t(wa, 2)}<sup>2</sup> × {_t(sa, 2)}<sup>2</sup> + {_t(1 - wa, 2)}<sup>2</sup> × {_t(sb, 2)}<sup>2</sup> + 2 × {_t(wa, 2)} × "
         f"{_t(1 - wa, 2)} × {_t(kab, 5)} = {_t(var, 6)}."),
        ("divide", f"β = {_t(ka, 6)}/{_t(var, 6)} = <b>{_t(b)}</b>.")],
        f"The market's own beta is 1, so the weighted betas must sum to 1. That gives the bonds a beta of (1 − {_t(wa, 2)} × {_t(b)})/"
        f"{_t(1 - wa, 2)} = {_t(bb)}, low as it should be for bonds.",
        "an asset inside the market gets its own variance times its weight, plus the covariance with the rest.")
    return sporsmal(q, _tallene(r, b, feller), kort, full, tall=tallsvar(rel=0.002, abs=0.0015))


# ---------------------------------------------------------------------------
# capm-krav · Krevd avkastning fra SML
# ---------------------------------------------------------------------------
HVA_SML = ("The security market line (SML) gives the return investors demand for a stock. They want the risk-free rate for waiting. On top they want "
           "pay for the market risk they carry: beta times the market risk premium. Firm-specific risk gives nothing extra, because it can "
           "be diversified away.")
SML_TXT = f"{ERI} = {RF} + β<sub>i</sub>[{ERM} − {RF}]"
F_MKT = ("You multiplied beta by the whole expected return on the market. The bracket holds the market risk premium, so subtract the risk-free "
         "rate first.")
F_UTENRF = "This is only the risk premium of the stock. Investors also want the risk-free rate for waiting."
F_SKALER = "You scaled the whole market return with beta. Only the premium is scaled. The risk-free part is the same for every asset."


@_fam("capm-krav", ["standard", "kov", "premie", "kor", "tangent", "standard", "forskjell", "kor", "kov"],
      tittel="Required return from beta",
      hjelp=hjelp3(
          "This is about the return the CAPM demands for the market risk of an asset. You need beta, the risk-free rate and the market risk "
          "premium.",
          "On the formula sheet: E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>] with β<sub>i</sub> = "
          "σ<sub>i,M</sub>/σ<sub>M</sub><sup>2</sup>. The bracket is the market risk premium. Not on the sheet: β<sub>i</sub> = "
          "ρ<sub>i,M</sub>σ<sub>i</sub>/σ<sub>M</sub>.",
          "<p><b>Step 1: find beta.</b> Use it if it is given. Otherwise divide the covariance by the variance of the market, or turn the "
          "correlation into beta.</p>"
          "<p><b>Step 2: find the market risk premium.</b> Subtract the risk-free rate from the expected market return. If the text already "
          "says «premium», use the number as it is.</p>"
          "<p><b>Step 3: put it together.</b> The risk-free rate plus beta times the premium.</p>"
          "<p><b>Watch out:</b> the stock's own standard deviation is often in the text. It does not decide the required return.</p>"
          .replace("«premium»", "“premium”")))
def _(r, form):
    X, Y = r.sample(FIRMA, 2)
    f, mp, em = _marked(r)
    sm = r.choice([0.12, 0.15, 0.16, 0.18, 0.20, 0.22, 0.25])
    b = r.randrange(50, 181, 5) / 100
    if abs(b - 1) < 0.08:
        raise Avvis("beta nær 1")
    E = f + b * mp
    _krevp(3, E)
    steg_mp = ("the market risk premium", f"{ERM} − {RF} = {_p(em)} − {_p(f)} = {_p(mp)}. This is what the market pays for a beta of 1.")
    steg_sml = ("the SML", f"{SML_TXT} = {_p(f)} + {_t(b)} × {_p(mp)} = <b>{_p(E)}</b>.")
    mellom = f"A beta {'above' if b > 1 else 'below'} 1 must give a return {'above' if b > 1 else 'below'} the market's {_p(em)}. It does."

    if form == "standard":
        q = r.choice([
            f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}. {X} has a beta of "
            f"{_t(b, 2)}.</p><p>What is the expected return on {X}?</p>",
            f"<p>{X} is financed with equity only and has a beta of {_t(b, 2)}. The expected return on the market portfolio is {_p(em)} and the "
            f"risk-free rate is {_p(f)}. The CAPM holds.</p><p>What is the cost of equity of {X}?</p>",
            f"<p>A one-year government bill yields {_p(f)}. Analysts expect the market portfolio to return {_p(em)} over the same year. {X} has a beta "
            f"of {_t(b, 2)}.</p><p>What return does the CAPM require on {X}?</p>"])
        feller = [(f + b * em, F_MKT), (b * mp, F_UTENRF), (b * em, F_SKALER),
                  (em + b * mp, "You started from the market return. The line starts at the risk-free rate, which is the return on an asset with no "
                                "market risk.")]
        kort = f"<p><b>{_p(E)}.</b> Premium = {_p(em)} − {_p(f)} = {_p(mp)}. Then {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}.</p>"
        full = _full(HVA_SML, [steg_mp, steg_sml], mellom, "risk-free rate plus beta times the premium. The bracket is a difference.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "premie":
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the market risk premium is {_p(mp)}. {X} has a beta of {_t(b, 2)}.</p>"
             f"<p>What is the expected return on {X}?</p>")
        feller = [(f + b * (mp - f), "You subtracted the risk-free rate from a number that already is a premium. A premium is measured from the "
                                     "risk-free rate."),
                  (b * mp, F_UTENRF),
                  (b * (f + mp), F_SKALER),
                  (f + mp, "This is the expected return on the market portfolio, which has a beta of 1.")]
        kort = f"<p><b>{_p(E)}.</b> The premium is given, so {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}.</p>"
        full = _full(HVA_SML, [
            ("read the words", f"“Market risk premium” means {ERM} − {RF}. It is the whole bracket on the formula sheet, so there is nothing to subtract."),
            ("the SML", f"{ERI} = {RF} + β<sub>i</sub> × premium = {_p(f)} + {_t(b)} × {_p(mp)} = <b>{_p(E)}</b>.")],
            f"The expected return on the market is {_p(f)} + {_p(mp)} = {_p(em)}. {mellom}",
            "expected market return: subtract the risk-free rate. Market risk premium: use it as it is.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "kov":
        kov = b * sm ** 2
        _krev(4, kov)
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)}. The market portfolio has an expected return of {_p(em)} and a standard deviation of "
             f"{_p(sm)}. The covariance between the return on {X} and the return on the market is {_t(kov, 4)}.</p>"
             f"<p>What is the expected return on {X}?</p>")
        feller = [(f + kov / sm * mp, "Your beta is too low because you divided the covariance by the standard deviation. Divide by the variance of "
                                      "the market."),
                  (f + b * em, F_MKT), (b * mp, F_UTENRF), (b * em, F_SKALER)]
        kort = (f"<p><b>{_p(E)}.</b> β = {_t(kov, 4)}/{_t(sm, 2)}<sup>2</sup> = {_t(b)}. Then {_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = "
                f"{_p(E)}.</p>")
        full = _full(HVA_SML, [
            ("beta", f"β<sub>i</sub> = {KOV}/{SM2} = {_t(kov, 4)}/{_t(sm, 2)}<sup>2</sup> = {_t(kov, 4)}/{_t(sm ** 2, 4)} = {_t(b)}. Square the standard "
                     "deviation in decimals."), steg_mp, steg_sml], mellom,
            "covariance over variance gives beta. Beta gives the return.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "kor":
        rho = r.randrange(30, 86, 5) / 100
        si = r.randrange(20, 47) / 100
        b = rho * si / sm
        _krev(2, b)
        E = f + b * mp
        _krevp(3, E)
        if not 0.45 <= b <= 1.9 or abs(b - 1) < 0.05 or abs(si - sm) < 0.015:
            raise Avvis("beta utenfor")
        steg_sml = ("the SML", f"{SML_TXT} = {_p(f)} + {_t(b)} × {_p(mp)} = <b>{_p(E)}</b>.")
        mellom = f"A beta {'above' if b > 1 else 'below'} 1 must give a return {'above' if b > 1 else 'below'} the market's {_p(em)}. It does."
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)}. The market portfolio has an expected return of {_p(em)} and a standard deviation of "
             f"{_p(sm)}. {X} has a standard deviation of {_p(si)} and a correlation of {_t(rho, 2)} with the market.</p>"
             f"<p>What is the expected return on {X}?</p>")
        feller = [(f + si / sm * mp, "You left out the correlation and priced the total risk. That works for efficient portfolios only. A single stock "
                                     "is paid for the part of its risk that follows the market."),
                  (f + rho * mp, "You used the correlation as beta. Beta also depends on how much the stock moves compared with the market."),
                  (f + b * em, F_MKT), (b * mp, F_UTENRF)]
        kort = (f"<p><b>{_p(E)}.</b> β = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. Then {_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(E)}.</p>")
        full = _full(HVA_SML, [
            ("beta", f"You have a correlation, not a covariance. β<sub>i</sub> = {RHO}{SI}/{SM} = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. This form is "
                     "not on the formula sheet."), steg_mp, steg_sml],
            f"{mellom} The total risk of {_p(si)} played no part of its own. Only the share that follows the market did.",
            "correlation first, then beta, then the SML.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "tangent":
        var = r.choice([0.04, 0.05, 0.0625, 0.08, 0.09])
        mp = r.randrange(70, 101, 5) / 1000
        em = rund(f + mp, 4)
        kov = b * var
        E = f + b * mp
        _krev(4, kov)
        _krevp(3, E)
        si = _aksjerisiko(r, b, var ** 0.5, 0.4, 0.8)
        n = r.choice([12, 15, 20, 25])
        q = (f"<p>You have mixed {n} stocks into the risky portfolio with the highest possible Sharpe ratio. It has an expected return of {_p(em)} and "
             f"a variance of {_t(var, 4)}. The risk-free rate is {_p(f)}. One of the stocks is {X}. It has a standard deviation of {_p(si)} and a "
             f"covariance of {_t(kov, 4)} with your portfolio.</p><p>Which expected return on {X} is consistent with your portfolio being "
             "optimal?</p>")
        feller = [(f + si / var ** 0.5 * mp, "You used the stock's total risk. That formula is for efficient portfolios. A stock inside the portfolio "
                                             "is paid for its covariance with the portfolio."),
                  (f + kov / var ** 0.5 * mp, "You divided the covariance by the standard deviation of the portfolio. The variance is given, so use it "
                                              "directly."),
                  (f + b * em, "You multiplied by the whole expected return on the portfolio. Subtract the risk-free rate first."),
                  (b * mp, F_UTENRF)]
        kort = (f"<p><b>{_p(E)}.</b> The best risky portfolio plays the role of the market. β = {_t(kov, 4)}/{_t(var, 4)} = {_t(b)}. Then {_p(f)} + "
                f"{_t(b)} × ({_p(em)} − {_p(f)}) = {_p(E)}.</p>")
        full = _full("If your portfolio really is the best one, no small change can improve it. Every stock in it must then pay exactly for the risk "
                     "it adds. That is the same condition as the SML, with your portfolio in the place of the market. The CAPM only adds that this "
                     "best portfolio is the market portfolio.", [
            ("beta against your portfolio", f"Covariance over variance: {_t(kov, 4)}/{_t(var, 4)} = {_t(b)}. The variance is given, so do not square it."),
            ("the premium of your portfolio", f"{_p(em)} − {_p(f)} = {_p(mp)}."),
            ("the expected return", f"{_p(f)} + {_t(b)} × {_p(mp)} = <b>{_p(E)}</b>.")],
            f"With the total risk of {_p(si)} you would get {_p(f + si / var ** 0.5 * mp)}. That is the highest return a portfolio with this risk can "
            "have, so a single stock should lie below it. It does.",
            "the tangency portfolio prices every asset in it. Use the covariance with it, never the stock's own standard deviation.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    # forskjell
    by = r.randrange(40, 121, 5) / 100
    if b - by < 0.3:
        raise Avvis("betaene for like")
    d = b - by
    svar = d * mp
    _krevp(3, svar)
    q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}. {X} has a beta of {_t(b, 2)} and "
         f"{Y} has a beta of {_t(by, 2)}.</p><p>How many percentage points higher is the expected return on {X} than on {Y}?</p>")
    feller = [(d * em, "You multiplied the gap in beta by the whole market return. Beta is paid with the market risk premium."),
              (f + d * mp, "You added the risk-free rate. It is part of both expected returns, so it disappears in the difference."),
              (b * mp, f"This is the whole risk premium of {X}. {Y} also earns a premium, so only the gap in beta counts."),
              (d * f, "You multiplied by the risk-free rate. The reward for beta is the market risk premium.")]
    def vis(v):
        return _pp(v, max(2, _des(svar * 100, 3)))
    kort = (f"<p><b>{_pp(svar)}.</b> The gap in beta times the market risk premium: ({_t(b, 2)} − {_t(by, 2)}) × ({_p(em)} − {_p(f)}) = {_t(d)} × "
            f"{_p(mp)}. The risk-free rate cancels.</p>")
    full = _full("Both stocks lie on the same line. They share the starting point, the risk-free rate. What separates them is how much market risk they "
                 "carry. Each unit of beta costs one market risk premium.", [
        ("the premium", f"{ERM} − {RF} = {_p(em)} − {_p(f)} = {_p(mp)}."),
        ("the gap in beta", f"{_t(b, 2)} − {_t(by, 2)} = {_t(d)}."),
        ("multiply", f"{_t(d)} × {_p(mp)} = <b>{_pp(svar)}</b>.")],
        f"The long way: {X} {_p(f + b * mp)} and {Y} {_p(f + by * mp)}. The difference is the same.",
        "the slope of the SML is the market risk premium. A difference in beta costs that much per unit.")
    return sporsmal(q, _alt(r, svar, vis, feller, 1, avst=0.0012), kort, full,
                    tall=tallsvar(skala=100, enhet="percentage points", rel=0.002, abs=0.051))


# ---------------------------------------------------------------------------
# capm-rf · Risikofri rente fra en risikopremie eller fra to aksjer
# ---------------------------------------------------------------------------
HVA_PREMIE = ("A risk premium is what you earn <i>on top of</i> the risk-free rate. A stock's risk premium is its beta times the market risk "
              "premium. So a premium and a beta together reveal what the market pays for one unit of beta. The risk-free rate is then what is "
              "left of the expected market return.")


@_fam("capm-rf", ["premie", "toaksjer", "tabell", "avkastning", "kov", "premie", "toaksjer", "avkastning", "fond"],
      tittel="Risk-free rate from a risk premium or from two stocks",
      hjelp=hjelp3(
          "The risk-free rate is not given, but the CAPM holds. Use what you know about one or two assets to work backwards along the security "
          "market line.",
          "Risk premium of a stock = E(r<sub>i</sub>) − r<sub>f</sub> = β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. With two stocks: "
          "market risk premium = the gap in expected return over the gap in beta. This is the SML on the sheet, turned around.",
          "<p><b>Step 1: read the words.</b> Is the number a risk premium or an expected return? A premium has the risk-free rate taken out "
          "already.</p>"
          "<p><b>Step 2: find the market risk premium.</b> Divide the stock's premium by its beta. With two stocks, divide the gap in return by the "
          "gap in beta.</p>"
          "<p><b>Step 3: find the risk-free rate.</b> Subtract the market risk premium from the expected market return. With two stocks, start at "
          "one of them and take away beta times the premium.</p>"
          "<p><b>Watch out:</b> with an expected return and one stock the risk-free rate appears twice. Write the equation and solve it.</p>"))
def _(r, form):
    X, Y = r.sample(FIRMA, 2)
    f, mp, em = _marked(r)
    b = r.choice([0.5, 0.6, 0.7, 0.75, 0.8, 1.2, 1.25, 1.3, 1.4, 1.5, 1.6, 1.75, 1.8])
    rp = b * mp
    _krevp(2, rp)
    feil_b = (em - rp, "You subtracted the stock's own risk premium from the market return. The stock does not have the market's risk, so use beta to "
                       "find the market's premium first.")
    feil_avk = ((b * em - rp) / (b - 1), "You read the risk premium as an expected return. A premium is already measured from the risk-free rate.")
    feil_mp = (mp, "This is the market risk premium: what the market pays for a beta of 1. You were asked for the return without any risk.")
    feil_gang = (em - b * rp, "You multiplied the stock's premium by beta. The stock's premium is beta times the market's, so divide.")

    if form in ("premie", "tabell"):
        if form == "premie":
            q = r.choice([
                f"<p>The CAPM holds. The expected return on the market portfolio is {_p(em)}. {X} has a beta of {_t(b, 2)} and a risk premium of "
                f"{_p(rp)}.</p><p>What is the risk-free rate?</p>",
                f"<p>Investors demand a risk premium of {_p(rp)} on shares in {X}, which has a beta of {_t(b, 2)}. The market portfolio has an expected "
                f"return of {_p(em)} and the CAPM holds.</p><p>What is the risk-free rate?</p>"])
        else:
            by = r.choice([0.4, 0.5, 0.6, 0.7, 0.9, 1.1])
            if by == b:
                raise Avvis("samme beta")
            q = (f"<p>The CAPM holds and the expected return on the market portfolio is {_p(em)}. You know this about two of the many stocks in the "
                 "market.</p>" + _tab(["Stock", "Beta", "Risk premium"], [[X, _t(b, 2), _p(rp)], [Y, _t(by, 2), "not given"]])
                 + "<p>What is the risk-free rate?</p>")
        kort = (f"<p><b>{_p(f)}.</b> The market risk premium is {_p(rp)}/{_t(b)} = {_p(mp)}. The risk-free rate is {_p(em)} − {_p(mp)} = {_p(f)}.</p>")
        full = _full(HVA_PREMIE, [
            ("write what the premium is", f"Risk premium = {ERI} − {RF} = β<sub>i</sub>[{ERM} − {RF}]. So {_p(rp)} = {_t(b)} × ({_p(em)} − {RF})."),
            ("the market risk premium", f"Divide by beta: {_p(em)} − {RF} = {_p(rp)}/{_t(b)} = {_p(mp)}."),
            ("the risk-free rate", f"{RF} = {_p(em)} − {_p(mp)} = <b>{_p(f)}</b>." + ("" if form == "premie" else f" {Y} was not needed yet. Its beta comes "
                                                                                  "into play when you price it."))],
            f"Go forward again: {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(rp)}, the premium you were given.",
            "a risk premium has no risk-free rate in it. Divide it by beta to get the market's premium.")
        return sporsmal(q, _prosent(r, f, [feil_b, feil_mp, feil_avk, feil_gang]), kort, full, tall=tallsvar(**PROSENT))

    if form == "kov":
        sm = r.choice([0.15, 0.18, 0.20, 0.22, 0.25])
        kov = b * sm ** 2
        _krev(4, kov)
        q = (f"<p>The CAPM holds. The market portfolio has an expected return of {_p(em)} and a standard deviation of {_p(sm)}. The covariance between "
             f"{X} and the market is {_t(kov, 4)}. Investors demand a risk premium of {_p(rp)} on {X}.</p><p>What is the risk-free rate?</p>")
        kort = (f"<p><b>{_p(f)}.</b> β = {_t(kov, 4)}/{_t(sm, 2)}<sup>2</sup> = {_t(b)}. The market risk premium is {_p(rp)}/{_t(b)} = {_p(mp)}. "
                f"{_p(em)} − {_p(mp)} = {_p(f)}.</p>")
        full = _full(HVA_PREMIE, [
            ("beta", f"β<sub>i</sub> = {KOV}/{SM2} = {_t(kov, 4)}/{_t(sm ** 2, 4)} = {_t(b)}."),
            ("the market risk premium", f"{_p(rp)} = {_t(b)} × ({_p(em)} − {RF}), so {_p(em)} − {RF} = {_p(rp)}/{_t(b)} = {_p(mp)}."),
            ("the risk-free rate", f"{RF} = {_p(em)} − {_p(mp)} = <b>{_p(f)}</b>.")],
            f"Go forward again: {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(rp)}, the premium you were given.",
            "covariance to beta, beta to the market's premium, premium to the risk-free rate.")
        return sporsmal(q, _prosent(r, f, [feil_b, feil_mp, feil_avk, feil_gang]), kort, full, tall=tallsvar(**PROSENT))

    if form == "avkastning":
        E = f + rp
        _krevp(3, E)
        q = (f"<p>The CAPM holds. The expected return on the market portfolio is {_p(em)}. {X} has a beta of {_t(b, 2)} and an expected return of "
             f"{_p(E)}.</p><p>What is the risk-free rate?</p>")
        feller = [
            (em - E / b, "You treated the expected return as a risk premium. The risk-free rate is inside it, so it cannot be divided by beta."),
            (E - b * em, f"You left the risk-free rate out of the bracket. It appears twice in the formula: once alone and once inside "
                         f"[{ERM} − {RF}]."),
            (abs(E - em), "This is the gap between two expected returns. It is the market risk premium times the gap in beta, not the risk-free rate."),
            feil_mp]
        k = 1 - b
        venstre = (f"{_p(E)} = {_p(b * em)} {'−' if k < 0 else '+'} {_t(abs(k))}{RF}")
        kort = (f"<p><b>{_p(f)}.</b> {_p(E)} = {RF} + {_t(b)} × ({_p(em)} − {RF}) gives {venstre}, so {RF} = {_p(f)}.</p>")
        full = _full("Here you get an expected return, not a risk premium. The risk-free rate is hidden in two places in the SML: as the starting "
                     "point and inside the premium. That is why you have to solve an equation.", [
            ("write the SML with the unknown", f"{_p(E)} = {RF} + {_t(b)} × ({_p(em)} − {RF})."),
            ("collect", f"Multiply out: {venstre}."),
            ("solve", f"{RF} = ({_p(b * em)} − {_p(E)})/{_t(abs(k))} = <b>{_p(f)}</b>." if k < 0 else
             f"{RF} = ({_p(E)} − {_p(b * em)})/{_t(k)} = <b>{_p(f)}</b>.")],
            f"The market risk premium is {_p(em)} − {_p(f)} = {_p(mp)}. Then {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}, as given.",
            "expected return given: solve for the risk-free rate in both places. Risk premium given: divide by beta.")
        return sporsmal(q, _prosent(r, f, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "toaksjer":
        by = r.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
        d = b - by
        if d < 0.35 or abs(d - 1) < 0.05:
            raise Avvis("betagapet er uegnet")
        E, Ey = f + b * mp, f + by * mp
        _krevp(3, E, Ey)
        q = ("<p>The CAPM holds. These two stocks are fairly priced.</p>"
             + _tab(["Stock", "Beta", "Expected return"], [[X, _t(b, 2), _p(E)], [Y, _t(by, 2), _p(Ey)]]) + "<p>What is the risk-free rate?</p>")
        feller = [
            (Ey - by * (E - Ey), "You used the gap in expected return as the market risk premium. Divide it by the gap in beta first."),
            (mp, "This is the market risk premium, the slope of the line. The risk-free rate is where the line starts, at a beta of 0."),
            (Ey - mp, f"You took away a whole market premium from {Y}. Its beta is not 1, so take away beta times the premium."),
            ((E + Ey) / 2 - mp, "You took away one market premium from the average of the two returns. That assumes an average beta of 1."),
        ]
        kort = (f"<p><b>{_p(f)}.</b> The premium per unit of beta is ({_p(E)} − {_p(Ey)})/({_t(b, 2)} − {_t(by, 2)}) = {_p(mp)}. Then {_p(Ey)} − "
                f"{_t(by)} × {_p(mp)} = {_p(f)}.</p>")
        full = _full("Two fairly priced stocks are two points on the same straight line, the SML. Two points fix a line. The slope is the market risk "
                     "premium. The line starts at the risk-free rate, where beta is 0.", [
            ("the slope", f"The gap in return over the gap in beta: ({_p(E)} − {_p(Ey)})/({_t(b, 2)} − {_t(by, 2)}) = {_p(E - Ey)}/{_t(d)} = {_p(mp)}."),
            ("walk down to a beta of 0", f"{Y} has a beta of {_t(by, 2)}, so its risk premium is {_t(by)} × {_p(mp)} = {_p(by * mp)}."),
            ("the risk-free rate", f"{RF} = {_p(Ey)} − {_p(by * mp)} = <b>{_p(f)}</b>.")],
            f"Use the other stock: {_p(E)} − {_t(b)} × {_p(mp)} = {_p(f)}. Same answer.",
            "slope first, then walk down the line to a beta of zero.")
        return sporsmal(q, _prosent(r, f, feller), kort, full, tall=tallsvar(**PROSENT))

    # fond: en blanding av markedet og risikofritt
    w = r.choice([0.4, 0.5, 0.6, 0.7, 0.8])
    E = f + w * mp
    _krevp(2, E)
    q = (f"<p>A pension fund holds {_p(w)} of its money in the market portfolio and the rest in the risk-free asset. The expected return on the fund is "
         f"{_p(E)}. The expected return on the market portfolio is {_p(em)}.</p><p>What is the risk-free rate?</p>")
    feller = [
        (E - w * em, "This is what the risk-free part adds to the return of the whole fund. Divide it by the share that sits in the risk-free asset."),
        ((E - w * em) / w, "You divided by the share in the market. What is left is earned by the other share."),
        (em - E / w, "You treated the fund's expected return as a risk premium. It also contains the risk-free rate."),
        (mp, "This is the market risk premium: what the market pays for a beta of 1. You were asked for the return without any risk."),
        (em - E, "This is the gap between the two expected returns. It is not the risk-free rate."),
    ]
    kort = (f"<p><b>{_p(f)}.</b> {_p(E)} = {_t(w)} × {_p(em)} + {_t(1 - w)} × {RF}, so {RF} = ({_p(E)} − {_p(w * em)})/{_t(1 - w)} = {_p(f)}.</p>")
    full = _full("A fund that mixes the market portfolio with the risk-free asset has a beta equal to its share in the market. Its expected return is a "
                 "weighted average of the two. You know the average and one of the parts, so the other part follows.", [
        ("write the average", f"{_p(E)} = {_t(w)} × {_p(em)} + {_t(1 - w)} × {RF}."),
        ("take away the market part", f"{_t(w)} × {_p(em)} = {_p(w * em)}. What is left is {_p(E)} − {_p(w * em)} = {_p(E - w * em)}."),
        ("divide by the risk-free share", f"{RF} = {_p(E - w * em)}/{_t(1 - w)} = <b>{_p(f)}</b>.")],
        f"With the SML and a beta of {_t(w)}: {_p(f)} + {_t(w)} × ({_p(em)} − {_p(f)}) = {_p(E)}, as given.",
        "a mix of the market and the risk-free asset has a beta equal to the share in the market.")
    return sporsmal(q, _prosent(r, f, feller), kort, full, tall=tallsvar(**PROSENT))


# ---------------------------------------------------------------------------
# capm-premie · Risikopremie mot forventet avkastning
# ---------------------------------------------------------------------------
HVA_TO_ORD = ("Expected return and risk premium describe the same stock from two starting points. The expected return is counted from zero. The risk "
              "premium is counted from the risk-free rate. Expected return = risk-free rate + risk premium. Exam tables like to give you one of them "
              "for one stock and ask for the other for the next stock.")


@_fam("capm-premie", ["nabo", "samme", "forhold", "marked", "nabo", "beta", "samme", "forhold", "nabo"],
      tittel="Risk premium against expected return",
      hjelp=hjelp3(
          "One stock's risk premium is given, but the question is about something else: an expected return, another stock or a beta. Keep premium and "
          "return apart.",
          "Expected return = r<sub>f</sub> + risk premium. Risk premium of a stock = β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. So premium over "
          "beta is the same for every fairly priced stock. It equals the market risk premium.",
          "<p><b>Step 1: the market risk premium.</b> Divide the known stock's premium by its beta.</p>"
          "<p><b>Step 2: the risk-free rate, if you need it.</b> Take the market risk premium away from the expected market return.</p>"
          "<p><b>Step 3: go to what is asked.</b> Another stock's premium is its beta times the market's premium. For an expected return you also add "
          "the risk-free rate.</p>"
          "<p><b>Watch out:</b> never put a risk premium in the place of an expected return. Check which of the two the question wants.</p>"))
def _(r, form):
    X, Y = r.sample(FIRMA, 2)
    f, mp, em = _marked(r)
    b = r.choice([0.6, 0.75, 0.8, 1.2, 1.25, 1.4, 1.5, 1.6, 1.8])
    by = r.choice([0.4, 0.5, 0.6, 0.7, 0.9, 1.1, 1.3, 1.5])
    if abs(b - by) < 0.25:
        raise Avvis("betaene for like")
    rp, rpy = b * mp, by * mp
    _krevp(2, rp, rpy)
    steg_mp = ("the market risk premium", f"{gen(X)} premium is beta times the market's: {_p(rp)} = {_t(b)} × premium. So the market risk premium is "
               f"{_p(rp)}/{_t(b)} = {_p(mp)}.")
    steg_rf = ("the risk-free rate", f"{RF} = {ERM} − premium = {_p(em)} − {_p(mp)} = {_p(f)}.")

    if form == "nabo":
        E = f + rpy
        rf_feil = (b * em - rp) / (b - 1)
        q = (f"<p>The CAPM holds and the expected return on the market portfolio is {_p(em)}. The table shows two of the stocks in the market.</p>"
             + _tab(["Stock", "Beta", "Risk premium"], [[X, _t(b, 2), _p(rp)], [Y, _t(by, 2), "not given"]])
             + f"<p>What is the expected return on {Y}?</p>")
        feller = [(rpy, f"This is the risk premium of {Y}. The question asks for the expected return, which also contains the risk-free rate."),
                  (rf_feil + by * (em - rf_feil), f"You read {gen(X)} risk premium as its expected return. That gives the wrong risk-free rate and the "
                                                  "wrong market premium."),
                  (by * em, F_SKALER),
                  (em - rp + by * rp, f"You used {gen(X)} premium as if it were the market's. Divide it by beta before you use it for other stocks.")]
        kort = (f"<p><b>{_p(E)}.</b> Market risk premium {_p(rp)}/{_t(b)} = {_p(mp)}. Risk-free rate {_p(em)} − {_p(mp)} = {_p(f)}. Then {_p(f)} + "
                f"{_t(by)} × {_p(mp)} = {_p(E)}.</p>")
        full = _full(HVA_TO_ORD, [steg_mp, steg_rf, (f"price {Y}", f"{_p(f)} + {_t(by)} × {_p(mp)} = <b>{_p(E)}</b>.")],
                     f"{gen(Y)} beta is {'above' if by > 1 else 'below'} 1, so its return must be {'above' if by > 1 else 'below'} the market's {_p(em)}. "
                     "It is.", "one stock's premium gives you the whole line. Then every other stock is one multiplication away.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "samme":
        E = f + rp
        q = r.choice([
            f"<p>The CAPM holds and the expected return on the market portfolio is {_p(em)}. {X} has a beta of {_t(b, 2)} and a risk premium of "
            f"{_p(rp)}.</p><p>What is the expected return on {X}?</p>",
            f"<p>An analyst writes that {X} has a beta of {_t(b, 2)} and that investors get a risk premium of {_p(rp)} for holding it. She expects the "
            f"market portfolio to return {_p(em)}. The CAPM holds.</p><p>What is the expected return on {X}?</p>"])
        feller = [(rp, "This is the risk premium, which was given. The expected return also contains the risk-free rate."),
                  (em, "You found the risk-free rate without using beta. Then the stock gets the same return as the market, although its beta is not 1."),
                  (b * em, F_SKALER),
                  (em + rp, "You added the premium to the expected market return. A premium is measured from the risk-free rate.")]
        kort = (f"<p><b>{_p(E)}.</b> Market risk premium {_p(rp)}/{_t(b)} = {_p(mp)}, so the risk-free rate is {_p(em)} − {_p(mp)} = {_p(f)}. Add the "
                f"stock's premium: {_p(f)} + {_p(rp)} = {_p(E)}.</p>")
        full = _full(HVA_TO_ORD, [steg_mp, steg_rf, ("add the two parts", f"Expected return = risk-free rate + risk premium = {_p(f)} + {_p(rp)} = "
                                                                       f"<b>{_p(E)}</b>.")],
                     f"The SML gives the same: {_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(E)}.",
                     "a risk premium is not an expected return. The risk-free rate is the difference.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "forhold":
        q = (f"<p>The CAPM holds. {X} has a beta of {_t(b, 2)} and a risk premium of {_p(rp)}. {Y} has a beta of {_t(by, 2)}. You know neither the "
             f"risk-free rate nor the expected return on the market.</p><p>What is the risk premium of {Y}?</p>")
        feller = [(rp * by, f"You multiplied {gen(X)} premium by the new beta. That premium already belongs to a beta of its own, so scale it to a beta "
                            "of 1 first."),
                  (rp * b / by, "The ratio of the betas is upside down. More beta must give a higher premium."),
                  (mp, "This is the premium for a beta of 1, the market's own premium."),
                  (rp, "Two stocks have the same premium only when they have the same beta.")]
        kort = (f"<p><b>{_p(rpy)}.</b> Premium per unit of beta is {_p(rp)}/{_t(b)} = {_p(mp)}. {gen(Y)} premium is {_t(by)} × {_p(mp)} = "
                f"{_p(rpy)}.</p>")
        full = _full("In the CAPM a stock's risk premium is proportional to its beta. Twice the beta, twice the premium. The risk-free rate is not part of "
                     "a premium, so you can compare two stocks without knowing it.", [
            ("the price of one unit of beta", f"{_p(rp)}/{_t(b)} = {_p(mp)}. This is the market risk premium, since the market has a beta of 1."),
            (f"scale to {Y}", f"{_t(by)} × {_p(mp)} = <b>{_p(rpy)}</b>.")],
            f"Premium over beta must be equal: {_p(rp)}/{_t(b)} and {_p(rpy)}/{_t(by)} are both {_p(mp)}.",
            "premiums scale with beta. Expected returns do not, because the risk-free rate is in the way.")
        return sporsmal(q, _prosent(r, rpy, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "marked":
        q = (f"<p>The CAPM holds and the risk-free rate is {_p(f)}. Investors demand a risk premium of {_p(rp)} on {X}, which has a beta of "
             f"{_t(b, 2)}.</p><p>What is the expected return on the market portfolio?</p>")
        feller = [(mp, "This is the market risk premium. The expected return also contains the risk-free rate."),
                  (f + rp, f"This is the expected return on {X}. The market has a beta of 1, so its premium is different."),
                  (f + b * rp, f"You multiplied by beta. {gen(X)} premium already contains its beta, so divide."),
                  ((rp - f) / b + f, "You subtracted the risk-free rate from a premium. It is not in there.")]
        kort = f"<p><b>{_p(em)}.</b> The market risk premium is {_p(rp)}/{_t(b)} = {_p(mp)}. Add the risk-free rate: {_p(f)} + {_p(mp)} = {_p(em)}.</p>"
        full = _full(HVA_TO_ORD, [steg_mp, ("the expected return on the market", f"{ERM} = {RF} + premium = {_p(f)} + {_p(mp)} = <b>{_p(em)}</b>.")],
                     f"The SML gives {gen(X)} premium back: {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(rp)}.",
                     "divide a stock's premium by its beta and you have the market's premium.")
        return sporsmal(q, _prosent(r, em, feller), kort, full, tall=tallsvar(**PROSENT))

    # beta: betaen til en annen aksje
    E = f + rpy
    q = (f"<p>The CAPM holds and the risk-free rate is {_p(f)}. {X} has a beta of {_t(b, 2)} and a risk premium of {_p(rp)}. {Y} has an expected return "
         f"of {_p(E)}.</p><p>What is the beta of {Y}?</p>")
    feller = [(E / mp, f"You divided {gen(Y)} whole expected return by the market premium. Take out the risk-free rate first."),
              (rpy / rp, f"You divided by {gen(X)} premium. That is the premium for its own beta, not for a beta of 1."),
              (E / em, "You compared the two expected returns. Beta compares the premiums above the risk-free rate."),
              (E / (f + rp) * b, f"You scaled {gen(X)} beta with the ratio of the expected returns. Only the premiums are proportional to beta.")]
    kort = (f"<p><b>{_t(by)}.</b> Market risk premium {_p(rp)}/{_t(b)} = {_p(mp)}. {gen(Y)} premium is {_p(E)} − {_p(f)} = {_p(rpy)}. β = "
            f"{_p(rpy)}/{_p(mp)} = {_t(by)}.</p>")
    full = _full(HVA_TO_ORD, [steg_mp, (f"{gen(Y)} risk premium", f"Here you get an expected return, so subtract the risk-free rate: {_p(E)} − {_p(f)} = "
                                        f"{_p(rpy)}."), ("beta", f"Premium over premium: {_p(rpy)}/{_p(mp)} = <b>{_t(by)}</b>.")],
                 f"Forward again: {_p(f)} + {_t(by)} × {_p(mp)} = {_p(E)}, as given.",
                 "beta is the stock's risk premium over the market's risk premium. Both must be premiums.")
    return sporsmal(q, _tallene(r, by, feller), kort, full, tall=tallsvar(**TALLET))


# ---------------------------------------------------------------------------
# capm-portefolje · Beta og krevd avkastning for en portefølje
# ---------------------------------------------------------------------------
HVA_PORT = ("Market risk adds up. A portfolio's beta is the average of the betas, weighted with the share of the money in each asset. Nothing is lost "
            "or gained by mixing, unlike standard deviation, which falls when you spread the money. That is why beta is so easy to work with.")


@_fam("capm-portefolje", ["belop", "krav", "vekt", "bytt", "rest", "fusjon", "krav", "vekt", "belop"],
      tittel="Beta and required return of a portfolio",
      hjelp=hjelp3(
          "This is about the market risk of a whole portfolio: its beta, what return it should give or how much money goes where.",
          "β<sub>P</sub> = Σ w<sub>i</sub>β<sub>i</sub>, where the weights are shares of the money and sum to 1. The risk-free asset has a beta of 0. The "
          "market portfolio has a beta of 1. Then use the SML on the portfolio: E(r<sub>P</sub>) = r<sub>f</sub> + "
          "β<sub>P</sub>[E(r<sub>M</sub>) − r<sub>f</sub>].",
          "<p><b>Step 1: turn amounts into weights.</b> Divide by the total, with deposits and other risk-free money included.</p>"
          "<p><b>Step 2: average the betas</b> with these weights.</p>"
          "<p><b>Step 3: use the SML</b> if the question is about a return.</p>"
          "<p><b>Step 4: working backwards?</b> Find the beta you need first. Then write the weighted average with one unknown weight or one unknown "
          "beta and solve.</p>"
          "<p><b>Watch out:</b> weights follow the money, not the number of holdings.</p>"))
def _(r, form):
    X, Y = r.sample(FIRMA, 2)
    f, mp, em = _marked(r)

    if form == "belop":
        a, c, d = [r.randrange(100, 601, 50) for _ in range(3)]
        tot = a + c + d
        bx, by = r.randrange(105, 181, 5) / 100, r.randrange(40, 96, 5) / 100
        b = (a * bx + c * by) / tot
        if tot not in (500, 600, 750, 800, 900, 1000, 1200, 1250):
            raise Avvis("totalen er ikke rund")
        _krev(3, b)
        kr_ = lambda v: tall(v * 1000)
        q = ("<p>Your savings are invested like this.</p>"
             + _tab(["Holding", "Amount (NOK)", "Beta"], [[X, kr_(a), _t(bx, 2)], [Y, kr_(c), _t(by, 2)], ["Risk-free deposit", kr_(d), "not given"]])
             + "<p>What is the beta of your total portfolio?</p>")
        feller = [
            ((a * bx + c * by) / (a + c), "You left the deposit out of the total. It is part of the portfolio, so it belongs in the weights."),
            ((a * bx + c * by + d) / tot, "You gave the deposit a beta of 1. A risk-free return does not move with the market at all."),
            ((bx + by) / 3, "You took the plain average of the three betas. Weight each beta with its share of the money."),
            ((bx + by) / 2, "You took the plain average of the two stocks. The amounts differ and the deposit counts too."),
        ]
        kort = (f"<p><b>{_t(b)}.</b> The deposit has a beta of 0. ({tall(a)} × {_t(bx)} + {tall(c)} × {_t(by)})/{tall(tot)} = {_t(b)}, with amounts in "
                "thousands.</p>")
        full = _full(HVA_PORT, [
            ("the total", f"{kr_(a)} + {kr_(c)} + {kr_(d)} = {kr_(tot)}. The deposit is included."),
            ("the beta of the deposit", "A risk-free return is the same whatever the market does. Its covariance with the market is 0, so its beta is 0."),
            ("the weighted average", f"β<sub>P</sub> = ({tall(a)} × {_t(bx)} + {tall(c)} × {_t(by)} + {tall(d)} × 0)/{tall(tot)} = "
             f"{_t(a * bx + c * by)}/{tall(tot)} = <b>{_t(b)}</b>, with amounts in thousands.")],
            f"The stocks alone have a beta of {_t((a * bx + c * by) / (a + c))}. The deposit must pull it down. It does.",
            "weights are shares of all the money. Risk-free money counts with a beta of zero.")
        return sporsmal(q, _tallene(r, b, feller), kort, full, tall=tallsvar(**TALLET))

    if form == "krav":
        w1, w2 = r.choice([(.4, .4), (.5, .3), (.45, .3), (.3, .5), (.6, .25), (.5, .25), (.35, .45), (.4, .3), (.55, .25)])
        w0 = 1 - w1 - w2
        bx, by = r.randrange(110, 181, 10) / 100, r.randrange(40, 91, 10) / 100
        b = w1 * bx + w2 * by
        E = f + b * mp
        _krev(3, b)
        _krevp(3, E)
        q = (f"<p>The CAPM holds. A fund has {_p(w1)} of its money in {X} with a beta of {_t(bx, 2)}, {_p(w2)} in {Y} with a beta of {_t(by, 2)} and "
             f"{_p(w0)} in the risk-free asset. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}.</p>"
             "<p>What is the expected return on the fund?</p>")
        feller = [
            (f + b * em, F_MKT),
            (w0 * f + b * mp, "You gave the risk-free rate only to the money in the risk-free asset. Every krone earns it. The premiums come on top.".replace(
                "Every krone", "All the money")),
            (b * mp, "This is the fund's risk premium. The risk-free rate is missing."),
            (f + (bx + by) / 2 * mp, "You used the plain average of the two betas. The weights matter, and so does the risk-free share.".replace(
                "matter, and so does the risk-free share", "matter. The risk-free share pulls the beta down")),
        ]
        kort = (f"<p><b>{_p(E)}.</b> β<sub>P</sub> = {_t(w1)} × {_t(bx)} + {_t(w2)} × {_t(by)} = {_t(b)}. Then {_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = "
                f"{_p(E)}.</p>")
        ex, ey = f + bx * mp, f + by * mp
        full = _full(HVA_PORT, [
            ("the fund's beta", f"β<sub>P</sub> = {_t(w1)} × {_t(bx)} + {_t(w2)} × {_t(by)} + {_t(w0)} × 0 = {_t(b)}. The risk-free asset has a beta of 0."),
            ("the market risk premium", f"{_p(em)} − {_p(f)} = {_p(mp)}."),
            ("the SML", f"E(r<sub>P</sub>) = {_p(f)} + {_t(b)} × {_p(mp)} = <b>{_p(E)}</b>.")],
            f"The long way: {X} should give {_p(ex)}, {Y} {_p(ey)} and the rest {_p(f)}. The weighted average is {_t(w1)} × {_p(ex)} + {_t(w2)} × "
            f"{_p(ey)} + {_t(w0)} × {_p(f)} = {_p(E)}.",
            "average the betas first, then use the SML once.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "vekt":
        bx, by = r.randrange(120, 181, 5) / 100, r.randrange(40, 96, 5) / 100
        w = r.choice([0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8])
        b = w * bx + (1 - w) * by
        E = f + b * mp
        _krev(3, b)
        _krevp(2, E)
        _godta(w, [(rund(b, 2) - by) / (bx - by)] if abs(rund(b, 2) - b) < 1e-9 else [], 0.002, 0.0005)
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the market risk premium is {_p(mp)}. You want to split your money between {X} with a "
             f"beta of {_t(bx, 2)} and {Y} with a beta of {_t(by, 2)}. The expected return on your portfolio should be {_p(E)}.</p>"
             f"<p>What share of your money goes into {X}?</p>")
        feller = [
            (1 - w, f"This is the share in {Y}. The question asks for the other stock."),
            (b / bx, f"This is the share if the rest of the money were risk-free. {Y} has a beta of its own, so it does part of the job."),
            ((E / mp - by) / (bx - by), "You divided the whole expected return by the market premium. Take out the risk-free rate before you find the "
                                        "beta you need."),
            ((b - by) / bx, "You divided by one beta. Moving money from one stock to the other changes the portfolio's beta by the gap between them."),
        ]
        feller = [(v, t) for v, t in feller if 0.02 < v < 1.6]
        kort = (f"<p><b>{_p(w)}.</b> You need β = ({_p(E)} − {_p(f)})/{_p(mp)} = {_t(b)}. Then w = ({_t(b)} − {_t(by, 2)})/({_t(bx, 2)} − {_t(by, 2)}) = "
                f"{_t(w)}.</p>")
        full = _full(HVA_PORT, [
            ("the beta you need", f"Turn the SML around: β<sub>P</sub> = ({_p(E)} − {_p(f)})/{_p(mp)} = {_t(b)}."),
            ("write the weighted average", f"{_t(b)} = w × {_t(bx)} + (1 − w) × {_t(by)}, where w is the share in {X}."),
            ("solve", f"w = ({_t(b)} − {_t(by)})/({_t(bx)} − {_t(by)}) = {_t(b - by)}/{_t(bx - by)} = <b>{_p(w)}</b>. The other {_p(1 - w)} goes "
                      f"into {Y}.")],
            f"{_t(w)} × {_t(bx)} + {_t(1 - w)} × {_t(by)} = {_t(b)}, the beta you need.",
            "from return to beta, from beta to weight.")
        return sporsmal(q, _prosent(r, w, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "bytt":
        tot = r.choice([400, 500, 600, 800, 1000, 1200, 2000])
        w = r.choice([0.1, 0.15, 0.2, 0.25, 0.3])
        s = tot * w
        if abs(s - round(s)) > 1e-9:
            raise Avvis("ikke helt beløp")
        b0 = r.randrange(80, 131, 5) / 100
        bx, by = r.randrange(40, 91, 10) / 100, r.randrange(130, 201, 10) / 100
        if r.random() < 0.4:
            bx, by = by, bx
        b = b0 + w * (by - bx)
        _krev(3, b)
        q = (f"<p>Your portfolio is worth NOK {tall(tot * 1000)} and has a beta of {_t(b0, 2)}. You sell shares in {X} for NOK {tall(s * 1000)} and use all "
             f"of the money to buy shares in {Y}. {X} has a beta of {_t(bx, 2)} and {Y} has a beta of {_t(by, 2)}.</p>"
             "<p>What is the beta of the portfolio after the trade?</p>")
        feller = [
            ((1 - w) * b0 + w * by, "You assumed that the shares you sold had the same beta as the whole portfolio. They had a beta of their own."),
            (b0 + (by - bx), "You used the whole gap between the betas. Only a part of the portfolio changed, so weight the gap."),
            (b0 + w * by, f"You added {Y} but forgot to take out {X}."),
            (b0 - w * (by - bx), "The change has the wrong sign. Compare what you bought with what you sold."),
        ]
        kort = (f"<p><b>{_t(b)}.</b> The trade moves {_p(w)} of the money from a beta of {_t(bx)} to a beta of {_t(by)}: {_t(b0)} + {_t(w)} × ({_t(by)} − "
                f"{_t(bx)}) = {_t(b)}.</p>")
        full = _full(HVA_PORT, [
            ("how much changes", f"{tall(s * 1000)}/{tall(tot * 1000)} = {_p(w)} of the portfolio is swapped."),
            ("take out the old, put in the new", f"{X} contributed {_t(w)} × {_t(bx)} = {_t(w * bx)} to the beta. {Y} contributes {_t(w)} × {_t(by)} = "
             f"{_t(w * by)}."),
            ("the new beta", f"{_t(b0)} − {_t(w * bx)} + {_t(w * by)} = <b>{_t(b)}</b>.")],
            f"You swapped a {'low' if bx < by else 'high'} beta for a {'high' if bx < by else 'low'} one, so the portfolio's beta must "
            f"{'rise' if by > bx else 'fall'}. It does.",
            "the change in beta is the weight you move times the gap between the two betas.")
        return sporsmal(q, _tallene(r, b, feller), kort, full, tall=tallsvar(**TALLET))

    if form == "rest":
        w1, w2 = r.choice([(.5, .3), (.4, .35), (.45, .3), (.6, .2), (.55, .25), (.35, .4), (.5, .25)])
        w3 = 1 - w1 - w2
        b1, b2 = r.randrange(110, 146, 5) / 100, r.randrange(50, 96, 5) / 100
        if r.random() < 0.5:
            b1, b2 = b2, b1
        b = (1 - w1 * b1 - w2 * b2) / w3
        _krev(3, b)
        if not 0.3 <= b <= 1.9 or abs(b - 1) < 0.05:
            raise Avvis("beta utenfor")
        s1, s2, s3 = r.choice([("Energy", "Finance", "All other firms"), ("Industry", "Consumer goods", "All other firms"),
                               ("Banks", "Shipping", "All other firms")])
        q = ("<p>All the shares in a market fall into three groups. The table shows their share of the total market value and their beta against the market "
             "portfolio.</p>" + _tab(["Group", "Share of market value", "Beta"], [[s1, _p(w1), _t(b1, 2)], [s2, _p(w2), _t(b2, 2)],
                                                                                 [s3, _p(w3), "not given"]])
             + f"<p>What is the beta of the last group?</p>")
        feller = [
            (1 - w1 * b1 - w2 * b2, "This is what the last group adds to the market's beta. Divide it by the group's weight to get its own beta."),
            (3 - b1 - b2, "You let the plain average of the three betas be 1. The average must use the market values as weights."),
            (1.0, "Only the whole market must have a beta of 1. A part of it can lie above or below."),
            ((b1 + b2) / 2, "You took the average of the two known betas. The last group must bring the weighted average to 1."),
        ]
        kort = (f"<p><b>{_t(b)}.</b> The market's beta is 1. So {_t(w1)} × {_t(b1)} + {_t(w2)} × {_t(b2)} + {_t(w3)} × β = 1, which gives β = "
                f"{_t(1 - w1 * b1 - w2 * b2)}/{_t(w3)} = {_t(b)}.</p>")
        full = _full("Put the three groups together and you have the market portfolio. Its beta against itself is 1, because the covariance of the market "
                     "with itself is its own variance. So the weighted betas of all the parts must add up to 1.", [
            ("write the average", f"{_t(w1)} × {_t(b1)} + {_t(w2)} × {_t(b2)} + {_t(w3)} × β = 1."),
            ("what the known groups add", f"{_t(w1 * b1)} + {_t(w2 * b2)} = {_t(w1 * b1 + w2 * b2)}."),
            ("solve", f"β = (1 − {_t(w1 * b1 + w2 * b2)})/{_t(w3)} = <b>{_t(b)}</b>.")],
            f"The known groups have an average beta of {_t((w1 * b1 + w2 * b2) / (w1 + w2))}, {'above' if b < 1 else 'below'} 1. The rest must then lie "
            f"{'below' if b < 1 else 'above'} 1. It does.",
            "the market's beta is 1, so the weighted betas of its parts sum to 1.")
        return sporsmal(q, _tallene(r, b, feller), kort, full, tall=tallsvar(rel=0.002, abs=0.0015))

    # fusjon
    v1, v2 = r.choice([(12, 4), (9, 3), (6, 2), (10, 6), (3, 9), (4, 6), (15, 5), (8, 2), (14, 6), (5, 15)])
    b1, b2 = r.randrange(50, 96, 5) / 100, r.randrange(120, 171, 5) / 100
    w = v1 / (v1 + v2)
    b = w * b1 + (1 - w) * b2
    E = f + b * mp
    _krev(4, b)
    _krevp(3, E)
    if abs(b - 1) < 0.04:
        raise Avvis("beta nær 1")
    q = (f"<p>{X} and {Y} merge. Both firms are financed with equity only. {X} is worth NOK {v1} billion and has a beta of {_t(b1, 2)}. {Y} is worth NOK "
         f"{v2} billion and has a beta of {_t(b2, 2)}. The merger does not change the two businesses. It only spreads the risk. The risk-free rate is "
         f"{_p(f)}, the expected return on the market portfolio is {_p(em)} and the CAPM holds.</p>"
         "<p>What is the expected return on the merged firm?</p>")
    feller = [
        (f + (b1 + b2) / 2 * mp, "You gave the two firms the same weight. Weight the betas with the market values."),
        (f + ((1 - w) * b1 + w * b2) * mp, "The weights are swapped. The larger firm must count the most."),
        (f + b * em, F_MKT),
        (b * mp, "This is the risk premium of the merged firm. The risk-free rate is missing."),
    ]
    kort = (f"<p><b>{_p(E)}.</b> β = ({v1} × {_t(b1)} + {v2} × {_t(b2)})/{v1 + v2} = {_t(b, 4)}. Then {_p(f)} + {_t(b, 4)} × {_p(mp)} = {_p(E)}. "
            "Diversification changes nothing here.</p>")
    e1, e2 = f + b1 * mp, f + b2 * mp
    full = _full("A merger that only spreads risk lowers the standard deviation. It does not lower the return investors demand. They could hold both "
                 "shares already, so the firm-specific risk was never paid for. The market risk is unchanged: it is the weighted average.", [
        ("the weights", f"{X}: {v1}/{v1 + v2} = {_p(w)}. {Y}: {_p(1 - w)}."),
        ("the beta", f"{_t(w, 4)} × {_t(b1)} + {_t(1 - w, 4)} × {_t(b2)} = {_t(b, 4)}."),
        ("the SML", f"{_p(f)} + {_t(b, 4)} × ({_p(em)} − {_p(f)}) = <b>{_p(E)}</b>.")],
        f"Before the merger the firms had expected returns of {_p(e1)} and {_p(e2)}. The answer is their average, weighted with the values.",
        "a merger that only diversifies leaves the value-weighted average of the required returns unchanged.")
    return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))


# ---------------------------------------------------------------------------
# capm-alfa · Alfa: over- eller underpriset
# ---------------------------------------------------------------------------
HVA_ALFA = ("Alpha compares two returns. One is what the market price lets you expect. The other is what the SML demands for the stock's beta. If "
            "you can expect more than you demand, the price is too low. Alpha is the distance from the line, straight up or down.")


def _dom(a, maxd=2):
    """Alfaen med konklusjonen: «1.2%: underpriced, buy»."""
    if abs(a) < 1e-9:
        return "0%: fairly priced, no trade"
    return f"{_p(a, maxd)}: " + ("underpriced, buy" if a > 0 else "overpriced, sell")


@_fam("capm-alfa", ["gitt", "kurs", "kor", "gitt", "null", "kurs", "kov", "kor", "kurs", "gitt"],
      tittel="Alpha: is the stock over- or underpriced?",
      hjelp=hjelp3(
          "This is about mispricing. Compare the return you can expect at today's price with the return that the CAPM demands for the stock's beta.",
          "Alpha = expected return − [r<sub>f</sub> + β<sub>i</sub>(E(r<sub>M</sub>) − r<sub>f</sub>)]. Not on the formula sheet. Above the SML, positive "
          "alpha: the price is too low. Below the SML, negative alpha: the price is too high.",
          "<p><b>Step 1: the return you can expect.</b> It may be given. If you have prices, add the dividend to the expected price and compare with "
          "what you pay today.</p>"
          "<p><b>Step 2: the return that is required.</b> Find beta if it is not given. Then use the SML.</p>"
          "<p><b>Step 3: subtract.</b> Expected minus required, in that order.</p>"
          "<p><b>Step 4: conclude.</b> A positive alpha says buy. A negative alpha says sell.</p>"
          "<p><b>Watch out:</b> the yardstick is the SML at the stock's own beta. It is not the return on the market.</p>"))
def _(r, form):
    X = r.choice(FIRMA)
    f, mp, em = _marked(r)
    b = r.randrange(50, 181, 5) / 100
    if abs(b - 1) < 0.08:
        raise Avvis("beta nær 1")
    sm = r.choice([0.15, 0.16, 0.18, 0.20, 0.22, 0.25])
    beta_steg, beta_kort, beta_felle = None, "", None
    if form == "kor":
        rho, si = r.randrange(30, 86, 5) / 100, r.randrange(20, 47) / 100
        b = rho * si / sm
        _krev(2, b)
        if not 0.45 <= b <= 1.9 or abs(b - 1) < 0.05:
            raise Avvis("beta utenfor")
        beta_steg = ("beta", f"You have a correlation, so β<sub>i</sub> = {RHO}{SI}/{SM} = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. This form is not on "
                             "the formula sheet.")
        beta_kort = f"β = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. "
        beta_felle = (si / sm, "You left out the correlation. That makes beta too high, so the required return is too high as well.")
    elif form == "kov":
        kov = b * sm ** 2
        _krev(4, kov)
        beta_steg = ("beta", f"β<sub>i</sub> = {KOV}/{SM2} = {_t(kov, 4)}/{_t(sm, 2)}<sup>2</sup> = {_t(b)}.")
        beta_kort = f"β = {_t(kov, 4)}/{_t(sm, 2)}<sup>2</sup> = {_t(b)}. "
        beta_felle = (kov / sm, "You divided the covariance by the standard deviation of the market. That makes beta far too low and the stock looks "
                                "better than it is.")
    krav = f + b * mp
    _krevp(3, krav)
    a = 0.0 if form == "null" else r.choice([-1, 1]) * r.randrange(4, 27) / 1000
    E = krav + a
    _krevp(2, E)
    if E <= f + 0.004:
        raise Avvis("forventet avkastning under risikofri rente")
    d_maks = max(1, _des(a * 100, 3))
    forventet_steg, kurs_felle = None, None
    if form == "kurs":
        P0 = r.choice([20, 25, 40, 50, 60, 75, 80, 100, 120, 125, 150, 200])
        D1 = P0 * r.choice([0.01, 0.015, 0.02, 0.025, 0.03, 0.04])
        _krev(1, D1)
        P1 = P0 * (1 + E) - D1
        _krev(2, P1)
        v = r.choice(["NOK", "NOK", "$"])
        inn = (f"Shares in {X} cost {_m(P0, v)} today. Analysts expect a price of {_m(P1, v)} in one year, just after a dividend of {_m(D1, v)}.")
        forventet_steg = ("the expected return", f"What you get in one year over what you pay today: ({_b(P1)} + {_b(D1)})/{_b(P0)} − 1 = "
                                                 f"{_p(E)}. The dividend is part of the return.")
        kurs_felle = (P1 / P0 - 1 - krav, "The dividend is missing from the expected return. The holder gets both the new price and the dividend.")
        exp_kort = f"Expected return ({_b(P1)} + {_b(D1)})/{_b(P0)} − 1 = {_p(E)}. "
    else:
        inn = f"Analysts expect a return of {_p(E)} on shares in {X} over the next year."
        exp_kort = ""
    if form == "kor":
        risiko = (f"{X} has a standard deviation of {_p(si)} and a correlation of {_t(rho, 2)} with the market portfolio, which has a standard "
                  f"deviation of {_p(sm)}.")
    elif form == "kov":
        risiko = (f"The covariance between {X} and the market portfolio is {_t(kov, 4)}. The market portfolio has a standard deviation of {_p(sm)}.")
    else:
        risiko = f"{X} has a beta of {_t(b, 2)}."
    q = (f"<p>{inn} {risiko} The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}.</p>"
         f"<p>What is the alpha of {X} according to the CAPM?</p>")
    snudd = (-a, "You subtracted in the wrong order. Alpha is what you expect minus what you demand, never the other way round.") if a else None
    feller = [x for x in (
        kurs_felle, (f + beta_felle[0] * mp, beta_felle[1]) if beta_felle else None, snudd,
        (E - em, "You compared the stock with the market. The yardstick is the SML at the stock's own beta."),
        (E - (f + b * em), "Your required return is too high. You multiplied beta by the whole market return, not by the market risk premium."),
        (E - b * mp, "Your required return is too low. You left out the risk-free rate."),
    ) if x is not None]
    if beta_felle:
        i = 1 if kurs_felle else 0
        feller[i] = (E - feller[i][0], feller[i][1])
    alt = _alt(r, a, lambda v: _dom(v, max(2, d_maks)), feller, fast=2 if (beta_felle or kurs_felle) and a else 1, avst=0.0015)
    steg = [s for s in (beta_steg, forventet_steg) if s]
    steg.append(("the required return", f"{_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(krav)}."))
    steg.append(("alpha", f"{_p(E)} − {_p(krav)} = <b>{_p(a)}</b>."))
    if a > 0:
        dom_kort, slutt = "Underpriced: buy.", ("The stock lies above the SML. You get more than you demand, so the price is too low. When investors buy, "
                                                "the price rises and the expected return falls until alpha is zero.")
    elif a < 0:
        dom_kort, slutt = "Overpriced: sell.", ("The stock lies below the SML. You get less than you demand, so the price is too high. When investors sell, "
                                                "the price falls and the expected return rises until alpha is zero.")
    else:
        dom_kort, slutt = "Fairly priced.", ("The stock lies on the SML. The price gives exactly the return the beta demands. There is no reason to buy or "
                                             "sell it because of its price.")
    steg.append(("conclude", slutt))
    kort = f"<p><b>{_p(a)}. {dom_kort}</b> {beta_kort}{exp_kort}Required: {_p(f)} + {_t(b)} × {_p(mp)} = {_p(krav)}. Alpha = {_p(E)} − {_p(krav)}.</p>"
    if abs(E - em) < 1e-9:
        raise Avvis("lik markedet")
    sjekk = (f"The market is expected to return {_p(em)}. That comparison says nothing on its own: a stock with a beta of {_t(b)} should give "
             f"{_p(krav)}, not {_p(em)}.")
    full = _full(HVA_ALFA, steg, sjekk, "expected minus required. Positive: cheap, buy. Negative: expensive, sell.")
    return sporsmal(q, alt, kort, full, tall=tallsvar(**PROSENT))


# ---------------------------------------------------------------------------
# capm-nestekurs · Forventet kurs om ett år
# ---------------------------------------------------------------------------
HVA_NESTE = ("Investors demand a return for the market risk of a share. They can get it in two ways: a higher price and a dividend. The CAPM fixes the "
             "sum of the two. What is paid out as a dividend does not have to come from the price, so the price in one year is what is left after the "
             "dividend.")
KURSER = [10, 15, 20, 25, 30, 40, 50, 60, 75, 80, 100, 120, 150, 180, 200, 250]


@_fam("capm-nestekurs", ["beta", "kjede", "premie", "kov", "beta", "kjede", "stigning", "uten", "utbytte", "kjede"],
      tittel="Expected price next year",
      hjelp=hjelp3(
          "The CAPM gives the return investors expect on a share. Turn it into an expected price in one year. Remember what the owner gets on the way.",
          "The sheet's holding-period return, in expectation: E(r) = [E(P<sub>1</sub>) − P<sub>0</sub> + D<sub>1</sub>]/P<sub>0</sub>. Solved for the "
          "price: E(P<sub>1</sub>) = P<sub>0</sub>[1 + E(r)] − D<sub>1</sub>. The solved form is not on the sheet.",
          "<p><b>Step 1: the market risk premium and the risk-free rate.</b> If only one stock's risk premium is given, divide it by that stock's "
          "beta.</p>"
          "<p><b>Step 2: the expected return on the stock.</b> The risk-free rate plus beta times the premium.</p>"
          "<p><b>Step 3: grow today's price</b> with this return. That is what the owner has in total after one year.</p>"
          "<p><b>Step 4: take out the dividend.</b> The rest is the expected price.</p>"
          "<p><b>Watch out:</b> a big dividend can push the price below today's price, although the return is positive.</p>"))
def _(r, form):
    X, Y = r.sample(FIRMA, 2)
    f, mp, em = _marked(r)
    b = r.randrange(50, 181, 5) / 100
    if abs(b - 1) < 0.08:
        raise Avvis("beta nær 1")
    v = r.choice(["NOK", "NOK", "$"])
    P0 = r.choice(KURSER)
    D1 = 0 if form == "uten" else P0 * r.choice([0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.15, 0.2])
    _krev(1 if P0 < 60 else 0, D1)
    E = f + b * mp
    _krevp(2, E)
    tot = P0 * (1 + E)
    P1 = tot - D1
    _krev(3, P1)
    svar_steg = [("grow the price", f"{_b(P0)} × (1 + {_p(E)}) = {_b(P0)} × {_t(1 + E, 4)} = {_b(tot)}. This is what one share should give in total: price "
                                   "plus dividend."),
                 ("take out the dividend", f"E(P<sub>1</sub>) = {_b(tot)} − {_b(D1)} = <b>{_m(P1, v)}</b>. The buyer in one year does not get this "
                                           "dividend.")]
    def f_utb(e=E, p0=P0, d1=D1):
        return (p0 * (1 + e), "The dividend is still in there. Whoever buys the share in one year does not get it.")
    pluss = (tot + D1, "You added the dividend. The return covers price and dividend together, so a dividend lowers the price that is needed.")
    mkt = (P0 * (1 + f + b * em) - D1, "Your return is too high. You multiplied beta by the whole market return, not by the market risk premium.")
    urf = (P0 * (1 + b * mp) - D1, "Your return is only the risk premium. Investors also want the risk-free rate.")
    marked = (P0 * (1 + em) - D1, "You let the share earn the market's return. Its beta is not 1.")
    kontroll = (f"({_b(P1)} − {_b(P0)} + {_b(D1)})/{_b(P0)} = {_p(E)}, the required return." if D1 else
                f"({_b(P1)} − {_b(P0)})/{_b(P0)} = {_p(E)}, the required return.")
    kurs_tol = tallsvar(enhet="NOK" if v == "NOK" else "$", rel=0.002)

    if form == "beta":
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}. A share in {X} costs "
             f"{_m(P0, v)} today and has a beta of {_t(b, 2)}. It pays a dividend of {_m(D1, v)} in one year.</p>"
             "<p>What is the expected share price in one year, right after the dividend?</p>")
        kort = (f"<p><b>{_m(P1, v)}.</b> E(r) = {_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(E)}. Then {_b(P0)} × {_t(1 + E, 4)} − {_b(D1)} = "
                f"{_b(P1)}.</p>")
        full = _full(HVA_NESTE, [("the expected return", f"{_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}.")] + svar_steg,
                     kontroll, "price in one year = price today times one plus the return, minus the dividend.")
        return sporsmal(q, _penger(r, P1, v, [f_utb(), mkt, urf, pluss, marked]), kort, full, tall=kurs_tol)

    if form == "uten":
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}. A share in {X} costs "
             f"{_m(P0, v)} today and has a beta of {_t(b, 2)}. The firm pays no dividend this year.</p>"
             "<p>What is the expected share price in one year?</p>")
        kort = (f"<p><b>{_m(P1, v)}.</b> E(r) = {_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(E)}. Without a dividend all of it must come from the price: "
                f"{_b(P0)} × {_t(1 + E, 4)} = {_b(P1)}.</p>")
        full = _full("Investors demand a return for the market risk of a share. Without a dividend the whole return must come from a higher price. So the price "
                     "is expected to grow at exactly the rate the SML gives.", [
            ("the expected return", f"{_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}."),
            ("grow the price", f"E(P<sub>1</sub>) = {_b(P0)} × (1 + {_p(E)}) = <b>{_m(P1, v)}</b>.")],
            kontroll, "no dividend means that the price carries the whole return.")
        feller = [(P0 * (1 + f + b * em), mkt[1]), (P0 * (1 + b * mp), urf[1]), (P0 * (1 + em), marked[1]),
                  (P0 * (1 + f), "You used the risk-free rate. The share has market risk, so investors demand more."),
                  (P0 * (1 + b * em), F_SKALER)]
        return sporsmal(q, _penger(r, P1, v, feller), kort, full, tall=kurs_tol)

    if form == "premie":
        rp = b * mp
        q = (f"<p>The CAPM holds and the risk-free rate is {_p(f)}. A share in {X} costs {_m(P0, v)} today and pays a dividend of {_m(D1, v)} in one year. "
             f"Its beta is {_t(b, 2)} and its risk premium is {_p(rp)}.</p><p>What is the expected share price in one year, right after the dividend?</p>")
        kort = (f"<p><b>{_m(P1, v)}.</b> E(r) = {_p(f)} + {_p(rp)} = {_p(E)}. The risk premium already contains beta. Then {_b(P0)} × {_t(1 + E, 4)} − "
                f"{_b(D1)} = {_b(P1)}.</p>")
        full = _full(HVA_NESTE, [("the expected return", f"A risk premium is what comes on top of the risk-free rate: {_p(f)} + {_p(rp)} = {_p(E)}. The beta is "
                                                         "already inside this premium, so you do not need it here.")] + svar_steg,
                     kontroll, "risk premium plus risk-free rate is the return. Then grow the price and take out the dividend.")
        feller = [f_utb(),
                  (P0 * (1 + rp) - D1, "You used the risk premium as the whole return. The risk-free rate comes in addition."),
                  (P0 * (1 + f + b * rp) - D1, "You multiplied the risk premium by beta. This is the stock's own premium, so beta is already in it."),
                  pluss]
        return sporsmal(q, _penger(r, P1, v, feller, fast=2), kort, full, tall=kurs_tol)

    if form == "kov":
        sm = r.choice([0.15, 0.18, 0.20, 0.22, 0.25])
        kov = b * sm ** 2
        _krev(4, kov)
        si = _aksjerisiko(r, b, sm)
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)}. The market portfolio has an expected return of {_p(em)} and a standard deviation of "
             f"{_p(sm)}.</p>"
             + f"<p>A share in {X} costs {_m(P0, v)} today and pays a dividend of {_m(D1, v)} in one year. The share has a standard deviation of {_p(si)} "
             + f"and its covariance with the market is {_t(kov, 4)}.</p>"
             + "<p>What is the expected share price in one year, right after the dividend?</p>")
        kort = (f"<p><b>{_m(P1, v)}.</b> β = {_t(kov, 4)}/{_t(sm, 2)}<sup>2</sup> = {_t(b)}. E(r) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. Then {_b(P0)} × "
                f"{_t(1 + E, 4)} − {_b(D1)} = {_b(P1)}.</p>")
        full = _full(HVA_NESTE, [
            ("beta", f"β<sub>i</sub> = {KOV}/{SM2} = {_t(kov, 4)}/{_t(sm ** 2, 4)} = {_t(b)}. The share's own standard deviation is not needed."),
            ("the expected return", f"{_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(E)}.")] + svar_steg,
            kontroll, "covariance, beta, return, price. Then take out the dividend.")
        feller = [f_utb(), (P0 * (1 + f + si / sm * mp) - D1, "You priced the share's total risk. Only the part that follows the market gives extra return."),
                  (P0 * (1 + f + kov / sm * mp) - D1, "Your beta is too low. The covariance must be divided by the variance of the market."), mkt, pluss]
        return sporsmal(q, _penger(r, P1, v, feller), kort, full, tall=kurs_tol)

    if form == "kjede":
        bx = r.choice([0.8, 1.2, 1.25, 1.4, 1.5, 1.6])
        if abs(bx - b) < 0.3:
            raise Avvis("betaene for like")
        rp = bx * mp
        _krevp(2, rp)
        Px = r.choice([p for p in KURSER if p != P0])
        Dx = r.choice([0.03, 0.04, 0.05, 0.06]) * Px
        _krev(1, Dx)
        q = (f"<p>The CAPM holds and the expected return on the market portfolio is {_p(em)}. The dividends are paid in one year.</p>"
             + _tab(["Share", "Price today", "Dividend", "Beta"],
                    [[X, _m(Px, v), _m(Dx, v), _t(bx, 2)], [Y, _m(P0, v), _m(D1, v), _t(b, 2)]])
             + f"<p>{X} has a risk premium of {_p(rp)}.</p><p>What is the expected price of {Y} in one year, right after the dividend?</p>")
        rf_feil = (bx * em - rp) / (bx - 1)
        Ef = rf_feil + b * (em - rf_feil)
        feller = [f_utb(),
                  (P0 * (1 + b * mp) - D1, f"Your return on {Y} is only its risk premium. The risk-free rate comes in addition."),
                  (P0 * (1 + Ef) - D1, f"You read {gen(X)} risk premium as its expected return. That gives the wrong risk-free rate."),
                  (P0 * (1 + em - rp + b * rp) - D1, f"You used {gen(X)} own premium as the market's. It has to be scaled with beta."),
                  pluss]
        kort = (f"<p><b>{_m(P1, v)}.</b> Market premium {_p(rp)}/{_t(bx)} = {_p(mp)}, so {RF} = {_p(f)}. {Y}: {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. Then "
                f"{_b(P0)} × {_t(1 + E, 4)} − {_b(D1)} = {_b(P1)}.</p>")
        full = _full(HVA_NESTE, [
            ("the market risk premium", f"{gen(X)} premium is beta times the market's, so {_p(rp)}/{_t(bx)} = {_p(mp)}."),
            ("the risk-free rate", f"{RF} = {_p(em)} − {_p(mp)} = {_p(f)}."),
            (f"the expected return on {Y}", f"{_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}.")] + svar_steg,
            kontroll, "premium over beta gives the line. The line gives the return. The return gives the price.")
        return sporsmal(q, _penger(r, P1, v, feller), kort, full, tall=kurs_tol)

    if form == "stigning":
        dy = D1 / P0
        g = E - dy
        if abs(g) < 0.004 or dy < 0.03:
            raise Avvis("kursendringen er for liten")
        _krevp(2, g)
        q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the market risk premium is {_p(mp)}. A share in {X} costs {_m(P0, v)} today and has a beta "
             f"of {_t(b, 2)}. It pays a dividend of {_m(D1, v)} in one year.</p>"
             "<p>By how many percent do investors expect the share price to change over the year? Give a fall as a negative number.</p>")
        feller = [(E, "This is the whole expected return. Part of it comes as a dividend, so the price does not have to deliver all of it."),
                  (E + dy, "You added the dividend yield. The dividend is a part of the return, not something on top of it."),
                  (b * mp - dy, "You left out the risk-free rate in the return that investors demand."),
                  (f + b * (mp - f) - dy, "You subtracted the risk-free rate from a number that already is a premium."),
                  (-g, "The sign is wrong. Compare the demanded return with what the dividend gives on its own.")]
        kort = (f"<p><b>{_p(g)}.</b> E(r) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. The dividend gives {_b(D1)}/{_b(P0)} = {_p(dy)}. The price must give the "
                f"rest: {_p(E)} − {_p(dy)}.</p>")
        full = _full(HVA_NESTE, [
            ("the expected return", f"The market risk premium is given: {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}."),
            ("the dividend's part", f"{_b(D1)}/{_b(P0)} = {_p(dy)}. This is the second term in the holding-period return on the sheet."),
            ("the price's part", f"{_p(E)} − {_p(dy)} = <b>{_p(g)}</b>.")],
            f"The expected price is {_b(P0)} × (1 + {_p(E)}) − {_b(D1)} = {_b(P1)}. That is {_p(g)} compared with {_b(P0)}."
            + (" The price is expected to fall and the investors still get what they demand." if g < 0 else ""),
            "return = change in price + dividend yield. The CAPM fixes the sum.")
        return sporsmal(q, _prosent(r, g, feller), kort, full, tall=tallsvar(**PROSENT))

    # utbytte: hvilket utbytte som ligger i forventningene
    if D1 / P0 < 0.02:
        raise Avvis("for lite utbytte")
    q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}. A share in {X} is fairly priced at "
         f"{_m(P0, v)} and has a beta of {_t(b, 2)}. Investors expect a price of {_m(P1, v)} in one year, right after the dividend.</p>"
         "<p>Which dividend per share do they expect in one year?</p>")
    d_ = lambda e: P0 * (1 + e) - P1
    feller = [(d_(f + b * em), mkt[1]), (d_(em), marked[1]), (d_(b * mp), urf[1]),
              (abs(P1 - P0), "This is only the change in the price. The dividend must bring the total return up to what the CAPM demands."),
              (P0 * E, "This is the whole return in money. Part of it comes from the change in the price.")]
    feller = [(x, t) for x, t in feller if x > 0.005 * P0]
    kort = (f"<p><b>{_m(D1, v)}.</b> E(r) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}, so a share must give {_b(P0)} × {_t(1 + E, 4)} = {_b(tot)} in total. The "
            f"price gives {_b(P1)}. The dividend is the rest.</p>")
    full = _full(HVA_NESTE, [
        ("the expected return", f"{_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(E)}."),
        ("what a share must give in total", f"{_b(P0)} × (1 + {_p(E)}) = {_b(tot)}."),
        ("the dividend", f"D<sub>1</sub> = {_b(tot)} − {_b(P1)} = <b>{_m(D1, v)}</b>.")],
        f"({_b(P1)} − {_b(P0)} + {_b(D1)})/{_b(P0)} = {_p(E)}, the required return.",
        "price in one year plus dividend = price today times one plus the return.")
    return sporsmal(q, _penger(r, D1, v, feller), kort, full, tall=tallsvar(enhet="NOK" if v == "NOK" else "$", rel=0.002, abs=0.001 * P0))


# ---------------------------------------------------------------------------
# capm-kurs · Kurs i dag fra CAPM
# ---------------------------------------------------------------------------
HVA_KURS = ("A share is a claim on money that comes later. Its price today is the expected money divided by one plus the return investors demand. The CAPM "
            "gives that return: the risk-free rate plus a premium for the market risk. A higher beta means a higher discount rate and a lower price.")


@_fam("capm-kurs", ["en", "to", "gordon", "en", "evig", "to", "kor", "gordon", "dom"],
      tittel="Price today from the CAPM",
      hjelp=hjelp3(
          "Here you know what a share is expected to pay later. The CAPM gives the discount rate and the discount rate gives the price today.",
          "The holding-period return on the sheet, solved for today's price: P<sub>0</sub> = [E(P<sub>1</sub>) + D<sub>1</sub>]/[1 + E(r)]. This form is not "
          "on the sheet. With dividends that grow forever, the sheet has P<sub>0</sub> = D<sub>1</sub>/(r − g).",
          "<p><b>Step 1: the discount rate.</b> Find beta if it is not given. Then use the SML.</p>"
          "<p><b>Step 2: the expected money.</b> Weight the outcomes with their probabilities. Add the dividend to the price if there is one.</p>"
          "<p><b>Step 3: discount.</b> Divide by one plus the discount rate for money in one year. Use the growth formula when the payments never "
          "stop.</p>"
          "<p><b>Watch out:</b> the risk goes into the discount rate once. Do not lower the expected money as well.</p>"
          "<p><b>Watch out:</b> the growth formula needs next year's dividend. If the last one was just paid, let it grow once.</p>"))
def _(r, form):
    X = r.choice(FIRMA)
    f, mp, em = _marked(r)
    b = r.randrange(50, 181, 5) / 100
    if abs(b - 1) < 0.1:
        raise Avvis("beta nær 1")
    v = r.choice(["NOK", "NOK", "$"])
    kurs_tol = tallsvar(enhet=v, rel=0.002)
    E = f + b * mp
    beta_steg = []
    beta_kort = ""
    risiko = f"has a beta of {_t(b, 2)}"
    if form == "kor":
        sm = r.choice([0.15, 0.16, 0.18, 0.20, 0.22, 0.25])
        rho, si = r.randrange(30, 86, 5) / 100, r.randrange(20, 47) / 100
        b = rho * si / sm
        _krev(2, b)
        if not 0.45 <= b <= 1.9 or abs(b - 1) < 0.1:
            raise Avvis("beta utenfor")
        E = f + b * mp
        beta_steg = [("beta", f"β<sub>i</sub> = {RHO}{SI}/{SM} = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. This form is not on the formula sheet.")]
        beta_kort = f"β = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. "
    _krevp(2, E)
    r_mkt = f + b * em
    rente_steg = ("the discount rate", f"{_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}.")
    rente_kort = f"{beta_kort}E(r) = {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. "
    mktfeil = "Your discount rate is too high. You multiplied beta by the whole market return, not by the market risk premium."

    if form in ("en", "kor", "dom"):
        P1 = r.choice([22, 26, 34, 45, 48, 55, 64, 72, 85, 96, 110, 125, 140, 165, 180, 210])
        D1 = P1 * r.choice([0.025, 0.05, 0.075, 0.1])
        _krev(1, D1)
        tot = P1 + D1
        P0 = tot / (1 + E)
        _godta(P0, [rund(tot / (1 + E), 2)], 0.002)
        if form == "kor":
            risiko = (f"has a standard deviation of {_p(si)} and a correlation of {_t(rho, 2)} with the market portfolio, which has a standard deviation "
                      f"of {_p(sm)}")
        feller = [
            (tot / (1 + r_mkt), mktfeil),
            (tot / (1 + em), "You discounted with the market's return. The share has its own beta, so it has its own discount rate."),
            (tot / (1 + f), "You discounted with the risk-free rate. The money is uncertain and moves with the market."),
            (P1 / (1 + E), "You left out the dividend. The buyer today gets that too."),
            (tot * (1 - E), "You took a percentage off the future amount. A discount works the other way: the price today must grow into that amount."),
        ]
        if form == "kor":
            feller.insert(0, (tot / (1 + f + si / sm * mp), "You left out the correlation. That gives too high a beta and too low a price."))
        steg = beta_steg + [rente_steg,
                            ("the expected money", f"Price plus dividend: {_b(P1)} + {_b(D1)} = {_b(tot)}."),
                            ("discount one year", f"P<sub>0</sub> = {_b(tot)}/{_t(1 + E, 4)} = <b>{penger(P0, 2, v)}</b>.")]
        if form != "dom":
            q = (f"<p>The CAPM holds. A share in {X} {risiko}. Investors expect a price of {_m(P1, v)} in one year, right after a dividend of {_m(D1, v)}. The "
                 f"risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}.</p><p>What is the share worth today?</p>")
            kort = f"<p><b>{penger(P0, 2, v)}.</b> {rente_kort}The owner gets {_b(P1)} + {_b(D1)} = {_b(tot)} in one year, so P<sub>0</sub> = {_b(tot)}/{_t(1 + E, 4)}.</p>"
            full = _full(HVA_KURS, steg,
                         f"Buy at {tall(P0, 2)} and get {_b(tot)}: the return is {_b(tot)}/{tall(P0, 2)} − 1 = {_p(E, 1)}, what the CAPM demands.",
                         "price today = expected price plus dividend, divided by one plus the CAPM return.")
            return sporsmal(q, _penger_to(r, P0, v, feller, fast=1), kort, full, tall=kurs_tol)
        # dom: rettferdig kurs mot kursen i markedet
        avvik = r.choice([-0.14, -0.12, -0.1, -0.08, -0.07, 0.07, 0.08, 0.1, 0.12, 0.14])
        PM = rund(P0 * (1 + avvik), 0)
        if abs(PM / P0 - 1) < 0.05:
            raise Avvis("for lite avvik")
        def dom(x):
            return f"{penger(x, 2, v)}: " + ("underpriced, buy" if x > PM else "overpriced, sell")
        q = (f"<p>A share in {X} trades at {_m(PM, v)}. It {risiko}. Investors expect a price of {_m(P1, v)} in one year, right after a dividend of "
             f"{_m(D1, v)}. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}.</p>"
             "<p>What is the share worth according to the CAPM, and what does that say about the price in the market?</p>".replace(", and what", " and what"))
        riktig = "underpriced" if P0 > PM else "overpriced"
        forv = tot / PM - 1
        kort = (f"<p><b>{penger(P0, 2, v)}, so the share is {riktig}.</b> {rente_kort}({_b(P1)} + {_b(D1)})/{_t(1 + E, 4)} = {tall(P0, 2)}, "
                f"{'above' if P0 > PM else 'below'} the market price of {_b(PM)}.</p>")
        steg.append(("compare", f"The market asks {_b(PM)} for something worth {tall(P0, 2)}. The share is {riktig}: "
                                f"{'buy' if P0 > PM else 'sell'}."))
        full = _full(HVA_KURS, steg,
                     f"In returns: at {_b(PM)} you expect {_b(tot)}/{_b(PM)} − 1 = {_p(forv, 1)}. The CAPM demands {_p(E)}. Alpha is "
                     f"{'positive' if forv > E else 'negative'}, the same conclusion.",
                     "worth more than it costs: buy. Worth less than it costs: sell.")
        alt = _alt(r, P0, dom, feller, fast=1)
        return sporsmal(q, alt, kort, full, tall=kurs_tol)

    if form == "to":
        p = r.choice([0.3, 0.4, 0.6, 0.7])
        mid = r.choice([40, 50, 60, 80, 100, 120, 150])
        opp, ned = rund(mid * r.choice([1.3, 1.4, 1.5, 1.6]), 0), rund(mid * r.choice([0.6, 0.7, 0.8]), 0)
        ev = p * opp + (1 - p) * ned
        _krev(1, ev)
        P0 = ev / (1 + E)
        q = (f"<p>The CAPM holds. A share in {X} pays no dividend this year and has a beta of {_t(b, 2)}. In one year its price is {_m(opp, v)} with a "
             f"probability of {_p(p)} and {_m(ned, v)} with a probability of {_p(1 - p)}. The risk-free rate is {_p(f)} and the expected return on the "
             f"market portfolio is {_p(em)}.</p><p>What is the share worth today?</p>")
        feller = [
            (ev / (1 + f), "You discounted with the risk-free rate. The probabilities give the expected price. They do not pay investors for the market risk."),
            ((opp + ned) / 2 / (1 + E), "You took the plain average of the two prices. Weight them with their probabilities."),
            (((1 - p) * opp + p * ned) / (1 + E), "You swapped the two probabilities."),
            (ev / (1 + r_mkt), mktfeil),
            (ev, "This is the expected price in one year. Nobody pays that today, because the owner wants a return."),
            (ned / (1 + f), "You used the lowest price as a safe amount. The share pays more than that on average, so it is worth more."),
        ]
        kort = (f"<p><b>{penger(P0, 2, v)}.</b> Expected price: {_t(p)} × {_b(opp)} + {_t(1 - p)} × {_b(ned)} = {_b(ev)}. {rente_kort}P<sub>0</sub> = "
                f"{_b(ev)}/{_t(1 + E, 4)}.</p>")
        full = _full(HVA_KURS, [
            ("the expected price", f"{_t(p)} × {_b(opp)} + {_t(1 - p)} × {_b(ned)} = {_b(ev)}."), rente_steg,
            ("discount one year", f"P<sub>0</sub> = {_b(ev)}/{_t(1 + E, 4)} = <b>{penger(P0, 2, v)}</b>.")],
            f"The two possible returns are {_p(opp / P0 - 1, 2)} and {_p(ned / P0 - 1, 2)}. Weighted with the probabilities they give {_p(E, 2)}, what the "
            "CAPM demands.",
            "probabilities give the expected money. Beta gives the discount rate.")
        return sporsmal(q, _penger_to(r, P0, v, feller), kort, full, tall=kurs_tol)

    # en diskonteringsrente med tre desimaler skal gi svaret: 0.087, ikke 0.0875
    _krevp(1, E)
    if form == "evig":
        D = r.choice([3, 4, 5, 6, 8, 9, 10, 12, 15])
        P0 = D / E
        q = (f"<p>The CAPM holds. {X} is expected to pay a dividend of {_m(D, v)} per share every year forever, with the first payment in one year. The share "
             f"has a beta of {_t(b, 2)}. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}.</p>"
             "<p>What is the share worth today?</p>")
        feller = [
            (D / r_mkt, mktfeil),
            (D / em, "You discounted with the market's return. The share has its own beta, so it has its own discount rate."),
            (D / (b * mp), "You discounted with the risk premium only. The risk-free rate is part of what investors demand."),
            (D / (1 + E), "You discounted one single dividend. The share pays a dividend every year forever."),
            (D / f, "You discounted with the risk-free rate. The dividends are uncertain and follow the market."),
        ]
        kort = f"<p><b>{penger(P0, 2, v)}.</b> {rente_kort}A constant dividend forever is worth D/r = {_b(D)}/{_t(E, 4)}.</p>"
        full = _full(HVA_KURS, [rente_steg,
                                ("value the dividends", f"The growth formula on the sheet with g = 0: P<sub>0</sub> = D<sub>1</sub>/(r − g) = {_b(D)}/{_t(E, 4)} "
                                                        f"= <b>{penger(P0, 2, v)}</b>.")],
                     f"The yearly dividend over the price is {_b(D)}/{tall(P0, 2)} = {_p(E, 2)}, what the CAPM demands. With no growth the dividend is the whole "
                     "return.", "same dividend forever: price = dividend divided by the CAPM return.")
        return sporsmal(q, _penger_to(r, P0, v, feller), kort, full, tall=kurs_tol)

    # gordon: siste utbytte er nettopp betalt og vokser
    g = r.choice([0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04])
    D0 = r.choice([2, 2.5, 3, 4, 5, 6, 8])
    if not 0.035 <= E - g <= 0.12:
        raise Avvis("for lite eller for stor avstand til veksten")
    D1 = D0 * (1 + g)
    _krev(3, D1)
    P0 = D1 / (E - g)
    if P0 > 260:
        raise Avvis("for høy kurs")
    q = (f"<p>The CAPM holds. {X} has just paid a dividend of {_m(D0, v)} per share. The dividend is expected to grow by {_p(g)} a year forever. The share "
         f"has a beta of {_t(b, 2)}. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}.</p>"
         "<p>What is the share worth today?</p>")
    feller = [
        (D0 / (E - g), "You used the dividend that was just paid. The formula needs the next one, which is one year of growth larger."),
        (D1 / (r_mkt - g), mktfeil),
        (D1 / (em - g) if em - g > 0.015 else None, "You discounted with the market's return. The share has its own beta, so it has its own discount rate."),
        (D1 / E, "You left the growth out of the discounting. Dividends that grow are worth more."),
        (D1 / (E + g), "You added the growth to the discount rate. Growth makes the share worth more, not less."),
    ]
    feller = [(x, t) for x, t in feller if x is not None]
    kort = (f"<p><b>{penger(P0, 2, v)}.</b> {rente_kort}Next dividend: {_b(D0)} × {_t(1 + g, 3)} = {_b(D1)}. P<sub>0</sub> = {_b(D1)}/({_p(E)} − {_p(g)}).</p>")
    full = _full(HVA_KURS, [rente_steg,
                            ("the next dividend", f"The last dividend is gone. The next is {_b(D0)} × (1 + {_p(g)}) = {_b(D1)}."),
                            ("the growth formula", f"P<sub>0</sub> = D<sub>1</sub>/(r − g) = {_b(D1)}/({_t(E, 4)} − {_t(g, 3)}) = {_b(D1)}/{_t(E - g, 4)} = "
                                                   f"<b>{penger(P0, 2, v)}</b>.")],
                 f"The dividend gives {_b(D1)}/{tall(P0, 2)} = {_p(D1 / P0, 2)} and the price grows by {_p(g)}. Together that is {_p(E, 2)}, what the CAPM "
                 "demands.", "the CAPM gives r. The formula needs next year's dividend.")
    # to desimaler på det første utbyttet er nok til å treffe
    _godta(P0, [rund(D1, 2) / (E - g)], 0.002)
    return sporsmal(q, _penger_to(r, P0, v, feller), kort, full, tall=kurs_tol)


# ---------------------------------------------------------------------------
# capm-tvilling · Effektiv portefølje som svarer til en aksje
# ---------------------------------------------------------------------------
HVA_TVILLING = ("In the CAPM every efficient portfolio is a mix of the market portfolio and the risk-free asset. These mixes lie on the capital market line. "
                "A single stock has risk that can be spread away, so it lies to the right of that line. You can always build an efficient portfolio that "
                "beats it: same return with less risk, or same risk with more return.")
F_YSI = ("You multiplied the share in the market by the stock's standard deviation. The efficient portfolio holds the market, so its risk comes from the "
         "market's standard deviation.")


@_fam("capm-tvilling", ["E-sigma", "sigma-E", "beta-sigma", "E-y", "sigma-laan", "sigma-E", "E-belop", "reduksjon", "E-sigma", "sigma-y"],
      tittel="Efficient portfolio that matches a stock",
      hjelp=hjelp3(
          "You are given one stock and should build a better portfolio from the market and the risk-free asset. Read carefully which number should match.",
          "With a share y in the market portfolio and the rest risk-free: E(r) = r<sub>f</sub> + y[E(r<sub>M</sub>) − r<sub>f</sub>], σ = yσ<sub>M</sub> and "
          "β = y. Together the first two give the capital market line. It is not on the formula sheet, but it is the CAL with the market as risky "
          "portfolio.",
          "<p><b>Step 1: find y</b> from the number that should match.</p>"
          "<p>Same expected return: divide the stock's risk premium by the market's. That is also the stock's beta when it lies on the SML.</p>"
          "<p>Same standard deviation: divide the stock's standard deviation by the market's.</p>"
          "<p><b>Step 2: use y</b> to find the number that is asked for.</p>"
          "<p><b>Step 3: read y.</b> Above 1 means that you borrow at the risk-free rate and buy more of the market.</p>"
          "<p><b>Watch out:</b> matching the return and matching the risk give two different portfolios.</p>"))
def _(r, form):
    X = r.choice(FIRMA)
    f, mp, em = _marked(r)
    sm = r.choice([0.10, 0.12, 0.14, 0.15, 0.16, 0.18, 0.20, 0.22, 0.25])
    b = r.randrange(50, 181, 5) / 100
    if abs(b - 1) < 0.08:
        raise Avvis("beta nær 1")
    E = f + b * mp
    _krevp(2, E)
    kand = [s / 100 for s in range(15, 49) if 0.3 <= b * sm / (s / 100) <= 0.88]
    if not kand:
        raise Avvis("ingen passende standardavvik")
    si = r.choice(kand)
    ys = si / sm
    marked = f"The risk-free rate is {_p(f)}. The market portfolio has an expected return of {_p(em)} and a standard deviation of {_p(sm)}."
    y_E = (f"the share in the market", f"You need a risk premium of {_p(E)} − {_p(f)} = {_p(E - f)}. The market gives {_p(em)} − {_p(f)} = {_p(mp)}. So y = "
                                      f"{_p(E - f)}/{_p(mp)} = {_t(b)}.")

    if form == "E-sigma":
        _krevp(2, b * sm)
        q = (f"<p>The CAPM holds. {marked} The stock {X} has an expected return of {_p(E)} and a standard deviation of {_p(si)}. You want the same expected "
             f"return as {X} with as little risk as possible.</p><p>What is the standard deviation of the portfolio you build?</p>")
        svar = b * sm
        feller = [
            (b * si, F_YSI),
            (E / em * sm, "You divided the whole expected returns. The risk-free money already gives a return, so only the part above the risk-free rate "
                          "comes from the market."),
            (sm, "That is the risk of the market itself. Your portfolio should not have the market's expected return."),
            ((E - f) / si * sm, "You mixed up the two standard deviations. The stock's own risk plays no role when you match the return."),
        ]
        kort = (f"<p><b>{_p(svar)}.</b> y = ({_p(E)} − {_p(f)})/({_p(em)} − {_p(f)}) = {_t(b)}. σ = {_t(b)} × {_p(sm)} = {_p(svar)}, against {_p(si)} for the "
                "stock.</p>")
        full = _full(HVA_TVILLING, [y_E, ("the risk", f"σ = yσ<sub>M</sub> = {_t(b)} × {_p(sm)} = <b>{_p(svar)}</b>. The risk-free part adds no risk."),
                                    ("what you gain", f"The stock has {_p(si)}. You get the same expected return with {_p(si - svar)[:-1]} percentage points less risk. "
                                                      "That part was risk you can spread away.")],
                     f"The mix gives {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}, the same as the stock.",
                     "match the return with y = the ratio of the risk premiums. Then σ = y times the market's σ.")
        return sporsmal(q, _prosent(r, svar, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "sigma-E":
        _krev(3, ys)
        Ep = f + ys * mp
        _krevp(3, Ep)
        if ys < 1.05 and ys > 0.95:
            raise Avvis("andelen nær 1")
        q = (f"<p>The CAPM holds. {marked} The stock {X} has a beta of {_t(b, 2)} and a standard deviation of {_p(si)}. You are willing to carry the same total risk "
             f"as {X}, but in an efficient portfolio.</p><p>What expected return can you get?</p>")
        feller = [
            (E, "That is the expected return on the stock itself. An efficient portfolio with the same total risk gives more."),
            (f + si / sm * em, "You multiplied the share in the market by the whole market return. The money you borrow or lend also has a return, so use the premium."),
            (ys * mp, "This is the risk premium of the portfolio. The risk-free rate is missing."),
            (em, "That is the market's expected return. Your portfolio carries more or less risk than the market."),
            (f + b * ys * mp, "You used the stock's beta as well. The efficient portfolio holds only the market and the risk-free asset."),
        ]
        kort = (f"<p><b>{_p(Ep)}.</b> y = {_p(si)}/{_p(sm)} = {_t(ys)}. E(r) = {_p(f)} + {_t(ys)} × {_p(mp)} = {_p(Ep)}. The stock itself gives only {_p(E)}.</p>")
        full = _full(HVA_TVILLING, [
            ("the share in the market", f"Your portfolio should have σ = {_p(si)}. The market has {_p(sm)}, so y = {_p(si)}/{_p(sm)} = {_t(ys)}."
             + (f" You borrow {_p(ys - 1)} of your own money and buy more of the market." if ys > 1 else f" The other {_p(1 - ys)} is risk-free.")),
            ("the expected return", f"{_p(f)} + {_t(ys)} × ({_p(em)} − {_p(f)}) = <b>{_p(Ep)}</b>."),
            ("compare with the stock", f"The SML gives {X} {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. With the same total risk you get {_p(Ep)} from the efficient "
                                       "portfolio. The stock pays only for its market risk.")],
            f"The slope of the line is {_p(mp)}/{_p(sm)} = {_t(mp / sm)}. {_p(f)} + {_t(mp / sm)} × {_p(si)} = {_p(f + mp / sm * si)}.",
            "match the risk with y = the ratio of the standard deviations. Then use the market's premium.")
        return sporsmal(q, _prosent(r, Ep, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "beta-sigma":
        _krevp(2, b * sm)
        svar = b * sm
        q = (f"<p>The CAPM holds. {marked} The stock {X} has a beta of {_t(b, 2)} and a standard deviation of {_p(si)}. An efficient portfolio has the same beta as "
             f"{X}.</p><p>What is the standard deviation of that portfolio?</p>")
        feller = [
            (b * si, F_YSI),
            (si, "Same beta does not mean same standard deviation. The stock also has risk that can be spread away. The efficient portfolio has none of it."),
            (sm, "That is the risk of the market itself, which has a beta of 1."),
            (si / b, "You divided the stock's risk by its beta. Start from the market: the efficient portfolio is a share of the market."),
            (sm / b, "You divided by beta. A higher beta means more of the market in the portfolio, so the risk must grow with it."),
        ]
        kort = (f"<p><b>{_p(svar)}.</b> A mix with a share y in the market has a beta of y, so y = {_t(b)}. σ = {_t(b)} × {_p(sm)} = {_p(svar)}.</p>")
        full = _full(HVA_TVILLING, [
            ("the share in the market", f"The market has a beta of 1 and the risk-free asset has a beta of 0. A share y in the market gives a beta of y. So y = "
             f"{_t(b)}" + (f": you borrow {_p(b - 1)} of your own money." if b > 1 else f" and {_p(1 - b)} is risk-free.")),
            ("the risk", f"σ = yσ<sub>M</sub> = {_t(b)} × {_p(sm)} = <b>{_p(svar)}</b>."),
            ("compare with the stock", f"The two have the same beta and the same expected return, {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. The stock has a standard "
                                       f"deviation of {_p(si)}. The difference is risk nobody pays for.")],
            f"The correlation between {X} and the market is βσ<sub>M</sub>/{SI} = {_p(svar)}/{_p(si)} = {_t(svar / si, 2)}, below 1 as it must be for a stock that is not efficient.",
            "for an efficient portfolio beta is the share in the market and σ is beta times the market's σ.")
        return sporsmal(q, _prosent(r, svar, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "E-y":
        q = (f"<p>The CAPM holds. {marked} The stock {X} has an expected return of {_p(E)} and a standard deviation of {_p(si)}. You want an efficient portfolio "
             f"with the same expected return as {X}.</p><p>What share of your own money goes into the market portfolio? Above 100% means that you borrow.</p>")
        feller = [
            (E / em, "You divided the whole expected returns. The risk-free rate comes without any market risk, so take it out of both."),
            (ys, "You matched the standard deviation. The question asks for the same expected return."),
            (1 - b if b < 0.95 else b - 1, f"This is the share {'in the risk-free asset' if b < 1 else 'you borrow'}. The question asks for the share in the market."),
            ((E - f) / em, "You took the risk-free rate out of the stock's return but not out of the market's."),
            ((em - f) / (E - f), "You turned the fraction upside down. The stock's premium goes over the market's."),
        ]
        kort = (f"<p><b>{_p(b)}.</b> y = ({_p(E)} − {_p(f)})/({_p(em)} − {_p(f)}) = {_p(E - f)}/{_p(mp)} = {_t(b)}. "
                + ("You borrow the rest." if b > 1 else "The rest is risk-free.") + "</p>")
        full = _full(HVA_TVILLING, [
            ("write the return of the mix", f"E(r) = {_p(f)} + y × ({_p(em)} − {_p(f)}). It should be {_p(E)}."),
            ("solve for y", f"y = ({_p(E)} − {_p(f)})/{_p(mp)} = {_p(E - f)}/{_p(mp)} = <b>{_p(b)}</b>."),
            ("read the answer", (f"Above 100%: for each 100 you own, you borrow {_t(b * 100 - 100)} and buy the market for {_t(b * 100)}." if b > 1 else
                                 f"Of each 100 you own, {_t(b * 100)} goes into the market and {_t(100 - b * 100)} stays risk-free."))],
            f"The share is also the stock's beta, because the stock lies on the SML. The mix has a standard deviation of {_t(b)} × {_p(sm)} = {_p(b * sm)}, below the "
            f"stock's {_p(si)}.", "same expected return as a stock: put its beta in the market.")
        return sporsmal(q, _prosent(r, b, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "sigma-laan":
        _krev(3, ys)
        if not 1.15 <= ys <= 3.6:
            raise Avvis("ikke lån")
        W = r.choice([100, 200, 250, 400, 500, 800])
        L = (ys - 1) * W * 1000
        q = (f"<p>The CAPM holds. {marked} You own NOK {tall(W * 1000)}. You considered putting all of it into {X}, which has a beta of {_t(b, 2)} and a standard "
             f"deviation of {_p(si)}. Instead you build an efficient portfolio with the same standard deviation as {X}. You can borrow at the risk-free rate.</p>"
             "<p>How much money do you borrow?</p>")
        feller = [
            (ys * W * 1000, "This is what you invest in the market. Part of it is your own money."),
            (abs(b - 1) * W * 1000 if b > 1.04 else None, "You matched beta instead of the standard deviation. An efficient portfolio with the same beta has less total risk than the stock."),
            ((1 - 1 / ys) * W * 1000, "This is the loan as a share of the total investment. The share y is measured against your own money."),
            (W * 1000 / ys, "You divided your money by the ratio. More risk than the market means more money in the market, not less."),
            (ys * b * W * 1000, "You used the stock's beta as well. Only the two standard deviations matter here."),
        ]
        feller = [(x, t) for x, t in feller if x is not None]
        kort = (f"<p><b>NOK {tall(L)}.</b> y = {_p(si)}/{_p(sm)} = {_t(ys)}. You invest {_t(ys)} × {tall(W * 1000)} = {tall(ys * W * 1000)} in the market. "
                f"{tall(W * 1000)} is yours. The rest is borrowed.</p>")
        Ep = f + ys * mp
        full = _full(HVA_TVILLING, [
            ("the share in the market", f"σ = yσ<sub>M</sub> should be {_p(si)}, so y = {_p(si)}/{_p(sm)} = {_t(ys)}. The share is above 1."),
            ("the investment", f"{_t(ys)} × {tall(W * 1000)} = NOK {tall(ys * W * 1000)} in the market."),
            ("the loan", f"{tall(ys * W * 1000)} − {tall(W * 1000)} = <b>NOK {tall(L)}</b>.")],
            f"The portfolio gives {_p(f)} + {_t(ys)} × {_p(mp)} = {_p(Ep)}. {X} gives {_p(E)} with the same total risk. That is why you take the loan.",
            "same σ as a stock: y = the ratio of the standard deviations. What is above 1 is borrowed.")
        return sporsmal(q, _alt(r, L, lambda x: f"NOK {tall(x)}", feller), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    if form == "E-belop":
        W = r.choice([100, 200, 250, 400, 500, 800, 1000])
        M = b * W * 1000
        q = (f"<p>The CAPM holds. {marked} You own NOK {tall(W * 1000)}. You want the same expected return as the stock {X}, which is {_p(E)}, but with an efficient "
             f"portfolio. You can borrow and lend at the risk-free rate.</p><p>How much money do you put into the market portfolio?</p>")
        feller = [
            (E / em * W * 1000, "You divided the whole expected returns. The risk-free money already gives a return, so compare the parts above the risk-free rate."),
            (abs(1 - b) * W * 1000, f"This is what you {'lend' if b < 1 else 'borrow'} at the risk-free rate. The question asks for the market portfolio."),
            ((E - f) / em * W * 1000, "You took the risk-free rate out of the stock's return but not out of the market's."),
            (mp / (E - f) * W * 1000, "You turned the fraction upside down. The premium you want goes over the premium the market gives."),
        ]
        kort = (f"<p><b>NOK {tall(M)}.</b> y = ({_p(E)} − {_p(f)})/({_p(em)} − {_p(f)}) = {_t(b)}. {_t(b)} × {tall(W * 1000)} = {tall(M)}. "
                + (f"You borrow {tall(M - W * 1000)}." if b > 1 else f"The other {tall(W * 1000 - M)} is risk-free.") + "</p>")
        full = _full(HVA_TVILLING, [y_E, ("the amount", f"{_t(b)} × {tall(W * 1000)} = <b>NOK {tall(M)}</b>. "
                                          + (f"You own {tall(W * 1000)} and borrow {tall(M - W * 1000)}." if b > 1 else
                                             f"The other {tall(W * 1000 - M)} goes into the risk-free asset."))],
                     f"In one year you expect {tall(M)} × {_p(em)} = {tall(M * em)} from the market "
                     + (f"and pay {tall((M - W * 1000) * f)} in interest" if b > 1 else f"and {tall((W * 1000 - M) * f)} in interest")
                     + f". Together that is {tall(M * em + (W * 1000 - M) * f)}, or {_p(E)} of {tall(W * 1000)}.",
                     "the ratio of the risk premiums gives the share in the market.")
        return sporsmal(q, _alt(r, M, lambda x: f"NOK {tall(x)}", feller), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    if form == "reduksjon":
        _krevp(2, b * sm)
        svar = si - b * sm
        if svar < 0.03:
            raise Avvis("for liten forskjell")
        q = (f"<p>The CAPM holds. {marked} All your money is in the stock {X}. It has a beta of {_t(b, 2)} and a standard deviation of {_p(si)}. You replace it with "
             "an efficient portfolio that has the same expected return.</p><p>By how many percentage points does your standard deviation fall?</p>")
        feller = [
            (b * sm, "This is the standard deviation of the new portfolio. The question asks how much you got rid of."),
            (si - sm if si > sm + 0.01 else None, "You compared with the market. Your new portfolio is not the market itself, because it should have the stock's expected return."),
            (abs(si - b * si), "You multiplied the share in the market by the stock's standard deviation. The new portfolio holds the market, not the stock."),
            (sqrt(si ** 2 - (b * sm) ** 2), "This is the stock's firm-specific standard deviation. Variances add up, standard deviations do not, so the fall is smaller."),
        ]
        feller = [(x, t) for x, t in feller if x is not None]
        kort = (f"<p><b>{_p(svar)[:-1]} percentage points.</b> Same expected return needs y = β = {_t(b)}. New σ = {_t(b)} × {_p(sm)} = {_p(b * sm)}. The fall is {_p(si)} − "
                f"{_p(b * sm)}.</p>")
        full = _full(HVA_TVILLING, [
            ("the share in the market", f"The stock lies on the SML, so its premium is {_t(b)} times the market's. A mix with y = {_t(b)} gives the same premium."),
            ("the new risk", f"σ = yσ<sub>M</sub> = {_t(b)} × {_p(sm)} = {_p(b * sm)}."),
            ("the fall", f"{_p(si)} − {_p(b * sm)} = <b>{_p(svar)[:-1]} percentage points</b>.")],
            f"The expected return stays at {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. You carried risk without being paid for it.",
            "an efficient portfolio with a stock's beta has the same expected return and less risk.")
        d = max(2, _des(svar * 100, 3))
        return sporsmal(q, _alt(r, svar, lambda x: _pp(x, d), feller, avst=0.0012), kort, full,
                        tall=tallsvar(skala=100, enhet="percentage points", rel=0.002, abs=0.051))

    # sigma-y: andelen i markedet når standardavviket skal være likt, oppgitt med korrelasjon
    _krev(4, ys)
    rho = b * sm / si
    _krev(2, rho)
    if abs(ys - 1) < 0.06 or ys > 3:
        raise Avvis("andelen")
    q = (f"<p>The CAPM holds. {marked} The stock {X} has a standard deviation of {_p(si)} and a correlation of {_t(rho, 2)} with the market portfolio. You want an "
         f"efficient portfolio with the same standard deviation as {X}.</p>"
         "<p>What share of your own money goes into the market portfolio? Above 100% means that you borrow.</p>")
    feller = [
        (b, "This is the stock's beta. It gives an efficient portfolio with the same expected return, not the same standard deviation."),
        (1 / ys, "You turned the fraction upside down. More risk than the market means more than 100% in the market."),
        (abs(ys - 1), f"This is the share you {'borrow' if ys > 1 else 'keep risk-free'}. The question asks for the share in the market."),
        (ys / rho if rho > 0.3 else None, "You divided by the correlation. It plays no role when you match the total risk."),
    ]
    feller = [(x, t) for x, t in feller if x is not None]
    kort = (f"<p><b>{_p(ys)}.</b> σ = yσ<sub>M</sub>, so y = {_p(si)}/{_p(sm)} = {_t(ys, 4)}. The correlation is not needed: the mix has to match the stock's total "
            "risk.</p>")
    full = _full(HVA_TVILLING, [
        ("what should match", "The standard deviation. The risk-free asset has none, so all of it comes from the market part: σ = yσ<sub>M</sub>."),
        ("solve for y", f"y = {_p(si)}/{_p(sm)} = <b>{_p(ys)}</b>. " + (f"You borrow {_p(ys - 1)} of your own money." if ys > 1 else f"The other {_p(1 - ys)} stays risk-free.")),
        ("what the correlation is for", f"It gives beta: {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. You would use that if you wanted the same expected return.")],
        f"The mix gives {_p(f)} + {_t(ys, 4)} × {_p(mp)} = {_p(f + ys * mp)}. The stock gives {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}. Same risk, more return.",
        "same σ: compare standard deviations. Same expected return: use beta.")
    return sporsmal(q, _prosent(r, ys, feller), kort, full, tall=tallsvar(**PROSENT))


# ---------------------------------------------------------------------------
# capm-investor · Investorer med ulik risikoaversjon
# ---------------------------------------------------------------------------
HVA_INV = ("In the CAPM all investors see the same numbers, so they all pick the same risky portfolio: the market portfolio. Risk aversion decides only one "
           "thing, how much money goes into it. The rest is risk-free. A high A means a small share in the market. It does not mean other stocks.")
Y_ARK = "y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>)"


@_fam("capm-investor", ["rf-andel", "aksje", "forhold", "laan", "A", "E", "beta", "aksje2", "forhold", "sigma"],
      tittel="Two investors: how much in the market?",
      hjelp=hjelp3(
          "The CAPM says that all investors hold the same risky portfolio. This is about how much of their money they put into it.",
          "The sheet has the optimal share y in the risky portfolio. In the CAPM that portfolio is the market: y = [E(r<sub>M</sub>) − "
          "r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>). The total portfolio then has β = y, σ = yσ<sub>M</sub> and E(r) = r<sub>f</sub> + "
          "y[E(r<sub>M</sub>) − r<sub>f</sub>].",
          "<p><b>Step 1: find y.</b> Risk premium over A times the variance. The standard deviation must be squared.</p>"
          "<p><b>Step 2: read the question.</b> Is it the market, the risk-free part, a loan or one single stock?</p>"
          "<p><b>Step 3: one single stock?</b> Everybody holds stocks in the same proportions as the market. Multiply the money in the market with the "
          "stock's share of the market.</p>"
          "<p><b>Step 4: two investors?</b> Everything except A is the same for both. So y times A is the same number for everybody.</p>"
          "<p><b>Watch out:</b> y above 1 means a loan at the risk-free rate.</p>"))
def _(r, form):
    f, mp, em = _marked(r)
    sm = r.choice([0.10, 0.12, 0.15, 0.16, 0.20, 0.25])
    var = sm ** 2
    P, Q = r.sample(FOLK, 2)
    X = r.choice(FIRMA)
    A = r.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8, 10])
    y = mp / (A * var)
    marked = f"The risk-free rate is {_p(f)}. The market portfolio has an expected return of {_p(em)} and a standard deviation of {_p(sm)}."
    y_steg = ("the share in the market", f"{Y_ARK} = ({_p(em)} − {_p(f)})/({_t(A)} × {_t(sm)}<sup>2</sup>) = {_t(mp, 4)}/{_t(A * var, 4)} = {_t(y, 4)}.")
    y_kort = f"y = {_t(mp, 4)}/({_t(A)} × {_t(sm)}<sup>2</sup>) = {_t(y, 4)}. "
    f_kvad = "You forgot to square the standard deviation. The formula uses the variance."
    f_em = "You used the whole market return. The formula needs the part above the risk-free rate."
    f_halv = "You used half of A. The ½ belongs in the utility function. It disappears when you find the best share."
    if form not in ("forhold", "aksje2"):
        _krev(4, y)

    if form == "rf-andel":
        if not 0.2 <= y <= 0.85:
            raise Avvis("andel")
        svar = 1 - y
        q = (f"<p>The CAPM holds. {marked} {P} has mean-variance utility with a risk aversion of A = {_t(A)} and holds the best mix for this preference.</p>"
             f"<p>What share of {gen(P)} money is in the risk-free asset?</p>")
        feller = [(y, "This is the share in the market portfolio. The question asks for the rest."),
                  (1 - mp / (A * sm), f_kvad), (1 - em / (A * var), f_em), (1 - 2 * y if y < 0.48 else None, f_halv),
                  (1 - mp / (0.5 * A * sm), f_kvad)]
        feller = [(x, t) for x, t in feller if x is not None and 0.01 < x < 1]
        kort = f"<p><b>{_p(svar)}.</b> {y_kort}The rest is risk-free: 1 − {_t(y, 4)}.</p>"
        full = _full(HVA_INV, [y_steg, ("the risk-free part", f"1 − {_t(y, 4)} = <b>{_p(svar)}</b>.")],
                     f"Turn it around: with y = {_t(y, 4)} the formula gives A = {_t(mp, 4)}/({_t(y, 4)} × {_t(var, 4)}) = {_t(A)}.",
                     "find y with the variance. The rest is risk-free.")
        return sporsmal(q, _prosent(r, svar, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "aksje":
        if not 0.2 <= y <= 2.2 or abs(y - 1) < 0.05:
            raise Avvis("andel")
        W = r.choice([200, 300, 400, 500, 600, 800, 1000, 1200]) * 1000
        w = r.choice([0.02, 0.03, 0.04, 0.05, 0.06, 0.08])
        svar = W * y * w
        if abs(svar - round(svar)) > 1e-6 or svar < 2000:
            raise Avvis("beløp")
        q = (f"<p>The CAPM holds. {marked} {P} owns NOK {tall(W)} and has mean-variance utility with a risk aversion of A = {_t(A)}. {X} makes up {_p(w)} of the "
             f"market portfolio.</p><p>How much money does {P} hold in {X}?</p>")
        feller = [(W * w, "You put all of the money into the market. Risk aversion decides how much goes there first."),
                  (W * em / (A * var) * w, f_em), (W * mp / (A * sm) * w, f_kvad), (2 * svar, f_halv),
                  (W * abs(1 - y) * w, "You used the risk-free part. The stock is in the market portfolio.")]
        kort = (f"<p><b>NOK {tall(svar)}.</b> {y_kort}So {_t(y, 4)} × {tall(W)} = {tall(W * y)} is in the market and {_p(w)} of that is in {X}.</p>")
        full = _full(HVA_INV, [y_steg, ("the money in the market", f"{_t(y, 4)} × {tall(W)} = NOK {tall(W * y)}."),
                               ("the money in the stock", f"{P} holds stocks in the same proportions as the market: {_t(w)} × {tall(W * y)} = <b>NOK {tall(svar)}</b>.")],
                     f"{X} is {tall(svar)}/{tall(W * y)} = {_p(w)} of the risky part. Every other investor has the same proportion.",
                     "first how much in the market, then the stock's share of the market.")
        return sporsmal(q, _alt(r, svar, lambda x: f"NOK {tall(x)}", feller), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    if form == "forhold":
        A1, A2 = r.choice([(2, 4), (2, 5), (3, 4), (4, 6), (3, 6), (5, 3), (4, 2.5), (6, 4), (5, 2), (3, 7.5), (8, 5), (2.5, 4)])
        y1 = r.randrange(20, 131, 5) / 100
        y2 = y1 * A1 / A2
        _krevp(1, y2)
        if not 0.12 <= y2 <= 1.5 or abs(y1 - 1) < 0.04 or abs(y2 - 1) < 0.04 or abs(y1 + y2 - 1) < 0.03:
            raise Avvis("andel")
        mer = "more" if A2 > A1 else "less"
        q = (f"<p>{P} and {Q} live in a world where the CAPM holds. Both have mean-variance utility and hold the best mix for their own preferences. {P} has a "
             f"risk aversion of A = {_t(A1)} and has {_p(y1)} of the money in the market portfolio. {Q} has a risk aversion of A = {_t(A2)}.</p>"
             f"<p>What share of {gen(Q)} money is in the market portfolio?</p>")
        feller = [(y1, f"The two hold the same risky portfolio, but not the same amount of it. {Q} is {mer} risk averse."),
                  (y1 * A2 / A1, "You scaled the wrong way. A higher A means less money in the market."),
                  (1 - y2 if 0.03 < 1 - y2 else None, "This is the risk-free part. The question asks for the market portfolio."),
                  (y1 / A2, "You divided by the new A but did not take out the old one."),
                  ((1 - y1) * A1 / A2 if y1 < 0.95 else None, f"You scaled the risk-free part. It is the share in the market that moves with A.")]
        feller = [(x, t) for x, t in feller if x is not None]
        kort = (f"<p><b>{_p(y2)}.</b> y × A is the same for both: {_t(y1)} × {_t(A1)} = {_t(y1 * A1)}. So {Q} holds {_t(y1 * A1)}/{_t(A2)} = {_t(y2)}. You need no other "
                "numbers.</p>")
        full = _full(HVA_INV, [
            ("write the rule for both", f"{Y_ARK}. The risk premium and the variance of the market are the same for everybody. Only A differs."),
            ("what is equal", f"So y × A is the same number for both. {P}: {_t(y1)} × {_t(A1)} = {_t(y1 * A1)}."),
            (f"{gen(Q)} share", f"{_t(y1 * A1)}/{_t(A2)} = <b>{_p(y2)}</b>." + (f" {Q} borrows {_p(y2 - 1)}." if y2 > 1 else f" The other {_p(1 - y2)} is risk-free."))],
            f"{Q} is {mer} risk averse than {P} and holds {'less' if A2 > A1 else 'more'} of the market. The stocks inside are the same.",
            "the share in the market is inversely proportional to A.")
        return sporsmal(q, _prosent(r, y2, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "laan":
        if not 1.1 <= y <= 3:
            raise Avvis("ikke lån")
        W = r.choice([100, 200, 250, 400, 500, 600, 800]) * 1000
        svar = (y - 1) * W
        if abs(svar - round(svar)) > 1e-6:
            raise Avvis("beløp")
        q = (f"<p>The CAPM holds and everybody can borrow and lend at the risk-free rate. {marked} {P} owns NOK {tall(W)} and has mean-variance utility with a risk "
             f"aversion of A = {_t(A)}.</p><p>How much money does {P} borrow to hold the best portfolio?</p>")
        feller = [(y * W, "This is the whole amount in the market. Part of it is money the investor already owns."),
                  ((em / (A * var) - 1) * W, f_em), ((2 * y - 1) * W, f_halv),
                  ((1 - 1 / y) * W, "This is the loan as a share of the total investment. y is measured against the investor's own money."),
                  (W / y, "You divided by y. A share above 1 means more in the market than the investor owns.")]
        kort = f"<p><b>NOK {tall(svar)}.</b> {y_kort}{P} holds {_t(y, 4)} × {tall(W)} = {tall(y * W)} in the market and owns {tall(W)}.</p>"
        full = _full(HVA_INV, [y_steg, ("the money in the market", f"{_t(y, 4)} × {tall(W)} = NOK {tall(y * W)}."),
                               ("the loan", f"{tall(y * W)} − {tall(W)} = <b>NOK {tall(svar)}</b>.")],
                     f"A share above 1 can only be reached with borrowed money. An investor with A = {_t(mp / var, 2)} would have y = 1. {P} is less risk averse than that.",
                     "the part of y above 1 is borrowed at the risk-free rate.")
        return sporsmal(q, _alt(r, svar, lambda x: f"NOK {tall(x)}", feller), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    if form == "A":
        if not 0.2 <= y <= 1.6 or abs(y - 1) < 0.05 or abs(y - 0.5) < 0.03:
            raise Avvis("andel")
        q = (f"<p>The CAPM holds. {marked} {P} has mean-variance utility and holds the best mix for this preference: {_p(y)} of the money is in the market portfolio"
             + (f" and {_p(1 - y)} is risk-free.</p>" if y < 1 else ". Part of it is borrowed at the risk-free rate.</p>")
             + f"<p>What is {gen(P)} risk aversion A?</p>")
        feller = [(mp / (y * sm), f_kvad), (em / (y * var), f_em),
                  (mp / (abs(1 - y) * var), f"You used the {'risk-free' if y < 1 else 'borrowed'} share as y. The formula has the share in the market."),
                  (y * mp / var, "You multiplied by the share. The share and A are on the same side of the formula, so divide."),
                  (2 * A, f_halv.replace("half of A", "an extra factor of 2"))]
        kort = (f"<p><b>A = {_t(A)}.</b> Solve the share for A: A = ({_p(em)} − {_p(f)})/({_t(y, 4)} × {_t(sm)}<sup>2</sup>) = {_t(mp, 4)}/{_t(y * var, 5)} = {_t(A)}.</p>")
        full = _full(HVA_INV, [
            ("write the rule", f"{Y_ARK}. You know everything except A."),
            ("solve for A", f"A = [E(r<sub>M</sub>) − r<sub>f</sub>]/(yσ<sub>M</sub><sup>2</sup>) = {_t(mp, 4)}/({_t(y, 4)} × {_t(var, 4)}) = <b>{_t(A)}</b>.")],
            f"Put it back: {_t(mp, 4)}/({_t(A)} × {_t(var, 4)}) = {_t(y, 4)}, the share {P} holds.",
            "the share in the market reveals the risk aversion.")
        return sporsmal(q, _tallene(r, A, feller, fast=1), kort, full, tall=tallsvar(rel=0.004, abs=0.0051))

    if form == "E":
        if not 0.2 <= y <= 1.8 or abs(y - 1) < 0.05:
            raise Avvis("andel")
        E = f + y * mp
        q = (f"<p>The CAPM holds. {marked} {P} has mean-variance utility with a risk aversion of A = {_t(A)} and holds the best mix of the market and the risk-free "
             f"asset.</p><p>What is the expected return on {gen(P)} total portfolio?</p>")
        feller = [(em, "This is the return on the risky part. The risk-free part or the loan changes the total."),
                  (y * mp, "This is the risk premium of the total portfolio. The risk-free rate is missing."),
                  (f + y * em, "You multiplied the share by the whole market return. That counts the risk-free rate twice."),
                  (f + mp / (A * sm) * mp, f_kvad), (f + em / (A * var) * mp, f_em)]
        _krevp(4, E)
        _godta(E, [f + rund(y, 3) * mp], 0.002, 0.0005)
        kort = f"<p><b>{_p(E)}.</b> {y_kort}E(r) = {_p(f)} + {_t(y, 4)} × {_p(mp)} = {_p(E)}.</p>"
        full = _full(HVA_INV, [y_steg, ("the expected return", f"{_p(f)} + {_t(y, 4)} × ({_p(em)} − {_p(f)}) = <b>{_p(E)}</b>.")],
                     f"The weighted average says the same: {_t(y, 4)} × {_p(em)} + {_par(1 - y)} × {_p(f)} = {_p(E)}.",
                     "the risk-free rate plus the share in the market times the market's premium.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "beta":
        if not 0.2 <= y <= 1.8 or abs(y - 1) < 0.05 or abs(y - 0.5) < 0.02:
            raise Avvis("andel")
        q = (f"<p>The CAPM holds. {marked} {P} has mean-variance utility with a risk aversion of A = {_t(A)} and holds the best mix of the market and the risk-free "
             f"asset.</p><p>What is the beta of {gen(P)} total portfolio?</p>")
        feller = [(1.0, "That is the beta of the risky part alone. The risk-free part has a beta of 0 and a loan makes the total beta larger than 1."),
                  (abs(1 - y), f"This is the {'risk-free' if y < 1 else 'borrowed'} share. Only the money in the market follows the market."),
                  (y * sm, "This is the standard deviation of the total portfolio. Beta measures how it follows the market."),
                  (mp / (A * sm), f_kvad), (em / (A * var), f_em)]
        kort = f"<p><b>{_t(y, 4)}.</b> {y_kort}The market has a beta of 1 and the risk-free asset 0, so the total beta is {_t(y, 4)} × 1.</p>"
        full = _full(HVA_INV, [y_steg, ("the beta", f"β<sub>P</sub> = {_t(y, 4)} × 1 + {_par(1 - y)} × 0 = <b>{_t(y, 4)}</b>. For an efficient portfolio beta is simply the "
                                                    "share in the market.")],
                     f"A higher A gives a lower beta. With A = {_t(mp / var, 2)} the investor would hold exactly the market and have a beta of 1.",
                     "the beta of an investor's total portfolio is the share in the market.")
        return sporsmal(q, _tallene(r, y, feller), kort, full, tall=tallsvar(rel=0.002, abs=0.0006))

    if form == "aksje2":
        A1, A2 = r.choice([(2, 4), (3, 6), (2, 5), (4, 5), (5, 2), (4, 2), (6, 3), (3, 4), (4, 3), (2.5, 5)])
        W1, W2 = r.sample([200, 300, 400, 500, 600, 800, 900], 2)
        H1 = r.choice([6, 9, 12, 15, 18, 20, 24, 30, 36]) * 1000
        svar = H1 * (A1 / A2) * (W2 / W1)
        if abs(svar / 500 - round(svar / 500)) > 1e-6 or not 3000 <= svar <= 90000 or H1 > 0.09 * W1 * 1000:
            raise Avvis("beløp")
        q = (f"<p>The CAPM holds. {P} and {Q} have mean-variance utility and hold the best portfolios for their own preferences.</p>"
             + _tab(["Investor", "Risk aversion A", "Total wealth (NOK)", f"Holding in {X} (NOK)"],
                    [[P, _t(A1), tall(W1 * 1000), tall(H1)], [Q, _t(A2), tall(W2 * 1000), "not given"]])
             + f"<p>How much money does {Q} hold in {X}?</p>")
        feller = [(H1 * W2 / W1, "You scaled with the wealth only. The two do not put the same share of their money into the market."),
                  (H1 * A1 / A2, "You scaled with the risk aversion only. The two do not own the same amount of money."),
                  (H1 * (A2 / A1) * (W2 / W1), "You scaled the wrong way with A. A more risk averse investor puts a smaller share into the market."),
                  (H1, "The risky portfolios have the same mix, not the same size.")]
        kort = (f"<p><b>NOK {tall(svar)}.</b> Same risky portfolio, different size. The share in the market falls with A: factor {_t(A1)}/{_t(A2)}. Wealth: factor "
                f"{tall(W2)}/{tall(W1)}. {tall(H1)} × {_t(A1 / A2, 4)} × {_t(W2 / W1, 4)} = {tall(svar)}.</p>")
        full = _full(HVA_INV, [
            ("what is the same", f"{X} is the same proportion of the risky part for both, because both hold the market portfolio."),
            ("the share in the market", f"{Y_ARK}. Only A differs, so {gen(Q)} share is {_t(A1)}/{_t(A2)} = {_t(A1 / A2, 4)} of {gen(P)} share."),
            ("the wealth", f"{Q} owns {tall(W2 * 1000)}/{tall(W1 * 1000)} = {_t(W2 / W1, 4)} times as much."),
            ("combine", f"{tall(H1)} × {_t(A1)}/{_t(A2)} × {tall(W2)}/{tall(W1)} = <b>NOK {tall(svar)}</b>.")],
            f"{P} has {_p(H1 / (W1 * 1000), 2)} of all the money in {X}. {Q} has {_p(svar / (W2 * 1000), 2)}. The ratio is {_t(A1)}/{_t(A2)}, as it should be.",
            "the mix of stocks is the same for all. The amount follows wealth and falls with A.")
        return sporsmal(q, _alt(r, svar, lambda x: f"NOK {tall(x)}", feller, fast=2), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    # sigma: standardavviket til hele porteføljen
    if not 0.2 <= y <= 1.8 or abs(y - 1) < 0.05:
        raise Avvis("andel")
    svar = y * sm
    _krevp(3, svar)
    _godta(svar, [rund(y, 3) * sm], 0.002, 0.0005)
    q = (f"<p>The CAPM holds. {marked} {P} has mean-variance utility with a risk aversion of A = {_t(A)} and holds the best mix of the market and the risk-free asset.</p>"
         f"<p>What is the standard deviation of {gen(P)} total portfolio?</p>")
    feller = [(sm, "This is the standard deviation of the market. The investor does not have exactly all of the money there."),
              (y * var, "You multiplied the share by the variance. The standard deviation scales with the share."),
              (sqrt(y) * sm, "You took the root of the share. Both the share and σ come out of the square root as they are."),
              (abs(1 - y) * sm, f"You used the {'risk-free' if y < 1 else 'borrowed'} share. Only the money in the market has risk."),
              (em / (A * var) * sm, f_em)]
    kort = f"<p><b>{_p(svar)}.</b> {y_kort}σ = {_t(y, 4)} × {_p(sm)} = {_p(svar)}.</p>"
    full = _full(HVA_INV, [y_steg, ("the standard deviation", f"The risk-free part has none, so σ = yσ<sub>M</sub> = {_t(y, 4)} × {_p(sm)} = <b>{_p(svar)}</b>.")],
                 f"A shortcut: σ is the Sharpe ratio of the market over A: ({_t(mp, 4)}/{_t(sm)})/{_t(A)} = {_t(mp / sm, 4)}/{_t(A)} = {_t(svar, 4)}.",
                 "share in the market times the market's standard deviation.")
    return sporsmal(q, _prosent(r, svar, feller), kort, full, tall=tallsvar(**PROSENT))


# ---------------------------------------------------------------------------
# capm-aversjon · Markedets risikopremie fra risikoaversjon og varians
# ---------------------------------------------------------------------------
HVA_AV = ("Somebody must own every share. If the premium were too low, investors would want less of the market than there is, prices would fall and the "
          "premium would rise. It stops when the average investor is happy with exactly 100% in the market. That is where the size of the premium comes from: "
          "how much investors dislike risk times how much risk there is.")
SNITT = "Every loan is somebody else's deposit, so the average investor has exactly 100% of the money in the market portfolio."
F_KVAD = "You forgot to square the standard deviation. The rule uses the variance of the market."
F_HALV = "The ½ belongs in the utility function. It disappears when you find the best share in the market."


@_fam("capm-aversjon", ["premie", "EM", "A", "endring", "krav", "sigma", "opp", "aksje"],
      tittel="The market risk premium from risk aversion",
      hjelp=hjelp3(
          "This links the market's risk premium to how much investors dislike risk and how much the market moves.",
          "The sheet has y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>). For the average investor y is 1, because all shares must be owned "
          "and all loans cancel out. So E(r<sub>M</sub>) − r<sub>f</sub> = Aσ<sub>M</sub><sup>2</sup>. This last form is not on the sheet.",
          "<p><b>Step 1: write the share for the average investor</b> and set it equal to 1.</p>"
          "<p><b>Step 2: solve for the unknown.</b> It can be the premium, the risk aversion or the standard deviation.</p>"
          "<p><b>Step 3: go on if needed.</b> Add the risk-free rate for the market's return. Multiply the premium by beta for a stock.</p>"
          "<p><b>Watch out:</b> the variance counts, not the standard deviation. If the market's standard deviation doubles, the premium must become four "
          "times as large.</p>"))
def _(r, form):
    X = r.choice(FIRMA)
    f = r.randrange(10, 46, 5) / 1000
    A = r.choice([1.5, 2, 2.5, 3, 4, 5])
    sm = r.choice([0.12, 0.14, 0.15, 0.16, 0.18, 0.20, 0.22])
    mp = A * sm ** 2
    if not 0.04 <= mp <= 0.08:
        raise Avvis("premien utenfor")
    _krevp(2, mp)
    em = f + mp
    utg = "<p>In an economy where the CAPM holds, " + SNITT[0].lower() + SNITT[1:-1] + ". "
    regel = ("the rule for the average investor", "y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>) = 1. So the market risk premium is "
                                                  "Aσ<sub>M</sub><sup>2</sup>.")
    reg = f"{_t(A)} × {_t(sm)}<sup>2</sup>"

    if form == "premie":
        q = (utg + f"This investor has mean-variance utility with a risk aversion of A = {_t(A)}. The market portfolio has a standard deviation of {_p(sm)}.</p>"
             "<p>What is the market risk premium?</p>")
        feller = [(A * sm, F_KVAD), (0.5 * mp, F_HALV), (sm ** 2 / A, "You divided by the risk aversion. Investors who dislike risk more must be paid more to hold the market."),
                  (sm / A, "You divided the standard deviation by A. The premium grows with the risk aversion and with the variance."), (2 * mp, F_HALV)]
        kort = f"<p><b>{_p(mp)}.</b> The average investor has y = 1, so the premium is Aσ<sub>M</sub><sup>2</sup> = {reg} = {_t(mp, 5)}.</p>"
        full = _full(HVA_AV, [regel, ("the numbers", f"{reg} = {_t(A)} × {_t(sm ** 2, 4)} = {_t(mp, 5)} = <b>{_p(mp)}</b>.")],
                     f"Put it back: y = {_t(mp, 5)}/({_t(A)} × {_t(sm ** 2, 4)}) = 1.", "market risk premium = average risk aversion times the variance of the market.")
        return sporsmal(q, _prosent(r, mp, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "EM":
        q = (utg + f"This investor has mean-variance utility with a risk aversion of A = {_t(A)}. The market portfolio has a standard deviation of {_p(sm)} and the risk-free "
             f"rate is {_p(f)}.</p><p>What is the expected return on the market portfolio?</p>")
        feller = [(mp, "This is the risk premium. The risk-free rate comes on top."), (f + 0.5 * mp, F_HALV), (f + A * sm, F_KVAD),
                  (mp - f, "You subtracted the risk-free rate. The formula gives the part of the return above it."),
                  (f + sm ** 2 / A, "You divided by the risk aversion. Investors who dislike risk more must be paid more to hold the market.")]
        feller = [(x, t) for x, t in feller if x > 0.002]
        kort = f"<p><b>{_p(em)}.</b> Premium: Aσ<sub>M</sub><sup>2</sup> = {reg} = {_p(mp)}. Add the risk-free rate: {_p(f)} + {_p(mp)}.</p>"
        full = _full(HVA_AV, [regel, ("the premium", f"{reg} = {_t(mp, 5)} = {_p(mp)}."), ("the expected return", f"{_p(f)} + {_p(mp)} = <b>{_p(em)}</b>.")],
                     f"Put it back: ({_p(em)} − {_p(f)})/({_t(A)} × {_t(sm ** 2, 4)}) = 1.", "the rule gives a premium. Add the risk-free rate for the return.")
        return sporsmal(q, _prosent(r, em, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "A":
        q = (f"<p>The risk-free rate is {_p(f)}. The market portfolio has an expected return of {_p(em)} and a standard deviation of {_p(sm)}. An investor has mean-variance "
             "utility and can borrow and lend at the risk-free rate.</p>"
             "<p>Which risk aversion A makes this investor hold exactly 100% in the market portfolio, with no loan and no deposit?</p>")
        feller = [(mp / sm, F_KVAD), (em / sm ** 2, "You used the whole market return. Only the part above the risk-free rate pays for the risk."),
                  (2 * A, F_HALV), (0.5 * A, F_HALV), (sm ** 2 / mp * 1.0, "You turned the fraction upside down. The premium goes over the variance.")]
        kort = f"<p><b>A = {_t(A)}.</b> Set y = 1: A = ({_p(em)} − {_p(f)})/{_t(sm)}<sup>2</sup> = {_t(mp, 5)}/{_t(sm ** 2, 4)} = {_t(A)}.</p>"
        full = _full("An investor with a very low A borrows to buy more of the market. An investor with a high A keeps money risk-free. Somewhere in between is the "
                     "investor who holds the market and nothing else. In the CAPM this is the average investor.", [
            ("the share in the market", "y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>) should be 1."),
            ("solve for A", f"A = [E(r<sub>M</sub>) − r<sub>f</sub>]/σ<sub>M</sub><sup>2</sup> = {_t(mp, 5)}/{_t(sm ** 2, 4)} = <b>{_t(A)}</b>.")],
            f"With A = {_t(2 * A)} the share is 50%. With A = {_t(A / 2, 3)} it is 200%. The investor in between holds 100%.",
            "premium over variance is the risk aversion of the investor who holds just the market.")
        return sporsmal(q, _tallene(r, A, feller), kort, full, tall=tallsvar(rel=0.004, abs=0.0051))

    if form == "endring":
        s2 = rund(sm + r.choice([0.02, 0.03, 0.04, 0.05]), 2)
        svar = A * (s2 ** 2 - sm ** 2)
        _krevp(3, svar)
        if svar < 0.01:
            raise Avvis("for liten endring")
        ny = A * s2 ** 2
        q = (utg + f"This investor has mean-variance utility with a risk aversion of A = {_t(A)}. The standard deviation of the market portfolio rises from {_p(sm)} to "
             f"{_p(s2)}. The risk aversion does not change.</p><p>By how many percentage points must the market risk premium rise?</p>")
        feller = [(ny, "This is the whole new premium. The question asks for the change."),
                  (A * (s2 - sm) ** 2, "You squared the change. Square each standard deviation first and then take the difference."),
                  (0.5 * svar, F_HALV), (A * (s2 - sm), F_KVAD),
                  (mp * (s2 / sm - 1), "You let the premium follow the standard deviation. It follows the variance, so it rises faster.")]
        kort = (f"<p><b>{_p(svar)[:-1]} percentage points.</b> The premium is Aσ<sub>M</sub><sup>2</sup>. It goes from {reg} = {_p(mp)} to {_t(A)} × {_t(s2)}<sup>2</sup> = "
                f"{_p(ny)}.</p>")
        full = _full(HVA_AV, [regel, ("before", f"{reg} = {_p(mp)}."), ("after", f"{_t(A)} × {_t(s2)}<sup>2</sup> = {_p(ny)}."),
                              ("the change", f"{_p(ny)} − {_p(mp)} = <b>{_p(svar)[:-1]} percentage points</b>.")],
                     f"The standard deviation is {_t(s2 / sm, 3)} times as large. The premium is {_t((s2 / sm) ** 2, 3)} times as large, the square of that.",
                     "the premium moves with the variance. More risk in the market means lower prices today and a higher expected return.")
        d = max(2, _des(svar * 100, 3))
        return sporsmal(q, _alt(r, svar, lambda x: _pp(x, d), feller, avst=0.0012), kort, full,
                        tall=tallsvar(skala=100, enhet="percentage points", rel=0.002, abs=0.051))

    b = r.randrange(50, 181, 10) / 100
    if form == "krav":
        if abs(b - 1) < 0.15:
            raise Avvis("beta nær 1")
        E = f + b * mp
        _krevp(3, E)
        q = (utg + f"This investor has mean-variance utility with a risk aversion of A = {_t(A)}. The market portfolio has a standard deviation of {_p(sm)}. The risk-free rate is "
             f"{_p(f)}.</p><p>What is the expected return on a stock with a beta of {_t(b, 2)}?</p>")
        feller = [(f + mp, "This is the expected return on the market. The stock has another beta."), (b * mp, "This is the stock's risk premium. The risk-free rate is missing."),
                  (f + b * (mp - f), "You subtracted the risk-free rate from a number that already is a premium."), (f + 0.5 * b * mp, F_HALV), (f + b * A * sm, F_KVAD)]
        kort = f"<p><b>{_p(E)}.</b> Market premium: {reg} = {_p(mp)}. SML: {_p(f)} + {_t(b)} × {_p(mp)} = {_p(E)}.</p>"
        full = _full(HVA_AV, [regel, ("the premium", f"{reg} = {_p(mp)}."), ("the SML", f"{_p(f)} + {_t(b)} × {_p(mp)} = <b>{_p(E)}</b>. The bracket in the SML is already the premium.")],
                     f"The market itself gives {_p(f)} + {_p(mp)} = {_p(em)}. The stock has {_er(b)}, so it should give {'more' if b > 1 else 'less'}.",
                     "risk aversion and variance give the premium. Beta gives the stock's part of it.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "sigma":
        q = (utg + f"This investor has mean-variance utility with a risk aversion of A = {_t(A)}. The risk-free rate is {_p(f)} and the expected return on the market portfolio is "
             f"{_p(em)}.</p><p>What is the standard deviation of the market portfolio?</p>")
        feller = [(mp / A, "This is the variance. Take the square root to get the standard deviation."), (sqrt(em / A), "You used the whole market return. The rule needs the part above the risk-free rate."),
                  (sqrt(2 * mp / A), F_HALV), (sqrt(mp / (2 * A)), F_HALV), (sqrt(mp) / A, "You took the root of the premium only. Divide by A first. Then take the root.")]
        kort = f"<p><b>{_p(sm)}.</b> Premium = Aσ<sub>M</sub><sup>2</sup>, so σ<sub>M</sub><sup>2</sup> = {_t(mp, 5)}/{_t(A)} = {_t(sm ** 2, 4)}. The root is {_t(sm)}.</p>"
        full = _full(HVA_AV, [regel, ("the premium", f"{_p(em)} − {_p(f)} = {_p(mp)}."), ("the variance", f"σ<sub>M</sub><sup>2</sup> = {_t(mp, 5)}/{_t(A)} = {_t(sm ** 2, 4)}."),
                              ("the standard deviation", f"√{_t(sm ** 2, 4)} = <b>{_p(sm)}</b>.")],
                     f"{reg} = {_t(mp, 5)}, the premium.", "premium over risk aversion is the variance. Take the root at the end.")
        return sporsmal(q, _prosent(r, sm, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "opp":
        A2 = r.choice([1.5, 2, 2.5, 3, 4, 5, 6])
        ny = mp * A2 / A
        _krevp(3, ny)
        if A2 == A or not 0.02 <= ny <= 0.13 or abs(ny - mp) < 0.008:
            raise Avvis("ny premie utenfor")
        mer = "more" if A2 > A else "less"
        q = (utg + f"The market risk premium is {_p(mp)} and the average investor has a risk aversion of A = {_t(A)}. {'After a crisis' if A2 > A else 'After some good years'} the average "
             f"risk aversion is A = {_t(A2)}. The risk of the market is the same as before.</p><p>What is the new market risk premium?</p>")
        feller = [(mp, "The risk is the same, but the price of risk is not. Investors now want " + ("more" if A2 > A else "less") + " for each unit of it."),
                  (mp * A / A2, "You scaled the wrong way. A higher risk aversion means a higher premium."),
                  (abs(ny - mp), "This is only the change in the premium."), (mp * (A2 / A) ** 2, "You squared the change in A. The premium is proportional to A. Only the standard deviation is squared.")]
        kort = f"<p><b>{_p(ny)}.</b> The premium is Aσ<sub>M</sub><sup>2</sup>. The variance is unchanged, so scale with A: {_p(mp)} × {_t(A2)}/{_t(A)} = {_p(ny)}.</p>"
        full = _full(HVA_AV, [regel, ("the variance", f"σ<sub>M</sub><sup>2</sup> = {_t(mp, 5)}/{_t(A)} = {_t(mp / A, 4)}. It does not change."),
                              ("the new premium", f"{_t(A2)} × {_t(mp / A, 4)} = <b>{_p(ny)}</b>.")],
                     f"Investors are {mer} risk averse, so the premium is {'higher' if A2 > A else 'lower'}. Share prices {'fall' if A2 > A else 'rise'} today, which gives the "
                     f"{'higher' if A2 > A else 'lower'} expected return from now on.", "the premium is proportional to the average risk aversion.")
        return sporsmal(q, _prosent(r, ny, feller), kort, full, tall=tallsvar(**PROSENT))

    # aksje: markedet blir mer urolig, hva blir kravet til en aksje med uendret beta
    s1, s2 = r.choice([(0.12, 0.15), (0.15, 0.18), (0.16, 0.20), (0.20, 0.25), (0.10, 0.15), (0.12, 0.18), (0.20, 0.16), (0.18, 0.15), (0.25, 0.20), (0.16, 0.14), (0.20, 0.24)])
    p1 = r.choice([0.032, 0.04, 0.045, 0.048, 0.05, 0.054, 0.06, 0.064, 0.072, 0.075, 0.08])
    k = (s2 / s1) ** 2
    p2 = p1 * k
    _krevp(3, p2)
    if abs(b - 1) < 0.15 or not 0.025 <= p2 <= 0.115:
        raise Avvis("utenfor")
    E1, E2 = f + b * p1, f + b * p2
    _krevp(3, E2)
    q = (utg + f"The market risk premium is {_p(p1)} and the market portfolio has a standard deviation of {_p(s1)}. The market then becomes {'more' if s2 > s1 else 'less'} volatile and the "
         f"standard deviation is {_p(s2)}. The average risk aversion and the risk-free rate of {_p(f)} do not change.</p>"
         f"<p>What is the new expected return on a stock with a beta of {_t(b, 2)}? Its beta is also unchanged.</p>")
    feller = [(f + b * p1 * s2 / s1, "You let the premium follow the standard deviation. It follows the variance."),
              (E1, "This is the return before the change. The premium per unit of beta has moved."),
              (E1 * k, "You scaled the whole return. The risk-free rate does not change, only the premium does."),
              (f + p2, "This is the new return on the market. The stock has another beta."),
              (f + b * p1 / k, "You scaled the wrong way. More risk in the market means a higher premium.")]
    kort = (f"<p><b>{_p(E2)}.</b> The premium follows the variance: {_p(p1)} × ({_p(s2)}/{_p(s1)})<sup>2</sup> = {_p(p1)} × {_t(k, 4)} = {_p(p2)}. SML: {_p(f)} + {_t(b)} × {_p(p2)}.</p>")
    full = _full(HVA_AV, [regel, ("the new premium", f"A is unchanged, so the premium scales with the variance: {_p(p1)} × ({_t(s2)}/{_t(s1)})<sup>2</sup> = {_p(p1)} × {_t(k, 4)} = {_p(p2)}."),
                          ("the stock", f"{_p(f)} + {_t(b)} × {_p(p2)} = <b>{_p(E2)}</b>.")],
                 f"Before the change it was {_p(f)} + {_t(b)} × {_p(p1)} = {_p(E1)}. The market has {'more' if s2 > s1 else 'less'} risk, so investors want {'more' if s2 > s1 else 'less'}.",
                 "variance moves the premium, beta passes it on to the stock.")
    return sporsmal(q, _prosent(r, E2, feller, fast=2), kort, full, tall=tallsvar(**PROSENT))


# ---------------------------------------------------------------------------
# capm-mulig · Er tallene mulige i CAPM?
# ---------------------------------------------------------------------------
HVA_MULIG = ("The CAPM allows many numbers but not all. It breaks in two ways only. Either the assets do not lie on one line that rises from the risk-free rate when "
             "you plot return against beta. Or some asset has a higher Sharpe ratio than the market. If neither happens, the numbers are possible.")
T_UNDER = "If the CAPM holds, every asset already lies on the line. A stock that is mispriced means that the model does not hold."
T_MANGLER_MARKED = ("You do not need it. With the risk-free rate, each stock gives you the premium of the market on its own: its risk premium divided by its beta.")
T_FORHOLD = "Take out the risk-free rate first. The risk premium is proportional to beta, the whole return is not."


@_fam("capm-mulig", ["sigma", "beta", "sharpe", "premie", "tre", "tre-tall", "sharpe-ok", "sml", "premie-ok", "tak"],
      tittel="Is this possible within the CAPM?",
      hjelp=hjelp3(
          "The CAPM puts limits on the numbers. Some combinations can never occur. Find out which test your numbers allow.",
          "Every asset has E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>] with the same bracket. No asset has a higher Sharpe ratio "
          "than the market portfolio. A standard deviation alone says nothing about the expected return.",
          "<p><b>Betas and a risk-free rate?</b> Divide each stock's risk premium by its beta. All stocks must give the same number.</p>"
          "<p><b>Betas but no risk-free rate?</b> Two stocks give you the line. Test the rest against it.</p>"
          "<p><b>Standard deviations and the market?</b> Compare Sharpe ratios. The market must have the highest.</p>"
          "<p><b>A correlation?</b> Find beta first and use the SML.</p>"
          "<p><b>Only standard deviations for single stocks?</b> Then there is nothing to test. You are free to choose betas that fit.</p>"
          "<p><b>Watch out:</b> one broken rule is enough for a no. For a yes you must be able to say which test the numbers pass.</p>"))
def _(r, form):
    X, Y, Z = r.sample(FIRMA, 3)
    f, mp, em = _marked(r)
    inn = "<p>This is all you know.</p>"
    slutt = "<p>Is this possible within the CAPM?</p>"

    if form == "sigma":
        e1 = r.randrange(70, 111, 5) / 1000
        e2 = rund(e1 + r.choice([0.01, 0.015, 0.02, 0.025]), 4)
        s1, s2 = r.randrange(27, 45) / 100, r.randrange(15, 24) / 100
        q = (f"<p>The risk-free rate is {_p(f)}. This is all you know about two stocks.</p>"
             + _tab(["Stock", "Expected return", "Standard deviation"], [[X, _p(e1), _p(s1)], [Y, _p(e2), _p(s2)]]) + slutt)
        alt = [R("Yes. Expected return follows beta and the two betas are not given."),
               F(f"No. {X} has the higher standard deviation, so it must also have the higher expected return.",
                 "The CAPM pays for market risk, not for total risk. A stock can move a lot for reasons that have nothing to do with the market."),
               F(f"No. {Y} has the higher Sharpe ratio. In the CAPM all stocks have the same one.",
                 "Only efficient portfolios share the Sharpe ratio of the market. Single stocks lie below it and can differ."),
               F(f"Yes, as long as {X} has the higher beta of the two.",
                 "It is the other way round. On the SML the stock with the higher expected return must have the higher beta.")]
        kort = (f"<p><b>Yes.</b> The standard deviation is total risk. The CAPM only pays for the part that follows the market. {X} can have a low beta and a lot of "
                "firm-specific risk.</p>")
        b1, b2 = (e1 - f) / mp, (e2 - f) / mp
        full = _full(HVA_MULIG, [
            ("which test do you have", "No betas, so you cannot check the SML. No market portfolio, so you cannot compare Sharpe ratios with it."),
            ("find betas that work", f"Say that the market risk premium is {_p(mp)}. Then {X} needs a beta of ({_p(e1)} − {_p(f)})/{_p(mp)} = {_t(b1, 2)} and {Y} needs {_t(b2, 2)}. "
                                     "Nothing in the numbers stands in the way."),
            ("answer", f"It is possible. {Y} follows the market more and moves less in total. {X} has much risk that investors spread away.")],
            f"One condition remains: the market must have a Sharpe ratio of at least ({_p(e2)} − {_p(f)})/{_p(s2)} = {_t((e2 - f) / s2, 2)}. You are not told that it is lower.",
            "a higher σ with a lower return is fine for single stocks. A higher beta with a lower return is not.")
        return sporsmal(q, alt, kort, full)

    if form == "beta":
        b1 = r.randrange(105, 161, 5) / 100
        b2 = rund(b1 - r.choice([0.3, 0.4, 0.5, 0.6]), 2)
        e1 = r.randrange(75, 111, 5) / 1000
        e2 = rund(e1 + r.choice([0.01, 0.015, 0.02, 0.025]), 4)
        s1, s2 = r.randrange(24, 40) / 100, r.randrange(24, 40) / 100
        if abs(s1 - s2) < 0.03:
            raise Avvis("for like standardavvik")
        hoy_s = "more" if s2 > s1 else "less"
        q = ("<p>This is all you know about two stocks.</p>"
             + _tab(["Stock", "Expected return", "Beta", "Standard deviation"], [[X, _p(e1), _t(b1, 2), _p(s1)], [Y, _p(e2), _t(b2, 2), _p(s2)]]) + slutt)
        alt = [R(f"No. {Y} has the lower beta but the higher expected return."),
               F("You cannot tell. You need the risk-free rate and the return on the market to use the SML.",
                 "Two stocks are enough to see which way the line slopes. It must slope upwards."),
               F(f"Yes. The CAPM holds on average and {Y} can be cheap for a while.", T_UNDER),
               (F(f"Yes. {Y} has the higher standard deviation and that pays for the higher return.",
                  "Total risk is not priced in the CAPM. Only beta moves the expected return.") if s2 > s1 else
                F(f"No. {Y} has the lower standard deviation, so it cannot have the higher return.",
                  "The verdict is right but the reason is wrong. A lower standard deviation with a higher return is possible. Look at the betas."))]
        kort = (f"<p><b>No.</b> The line would go from a beta of {_t(b2, 2)} and {_p(e2)} to a beta of {_t(b1, 2)} and {_p(e1)}. It would slope downwards. Then the market would "
                "have a negative risk premium.</p>")
        full = _full(HVA_MULIG, [
            ("which test do you have", "Two betas and two expected returns. That gives the slope of the SML, also without the risk-free rate."),
            ("the slope", f"({_p(e2)} − {_p(e1)})/({_t(b2, 2)} − {_t(b1, 2)}) = {_p(e2 - e1)}/{_t(b2 - b1, 2)} = {_p((e2 - e1) / (b2 - b1), 2)}. This is the market risk premium."),
            ("answer", "It is negative. Nobody who dislikes risk would then hold the market. The numbers are not possible.")],
            f"The standard deviations of {_p(s1)} and {_p(s2)} play no role. {Y} moves {hoy_s} in total, but that is not what the CAPM pays for.",
            "higher beta, higher expected return. Always.")
        return sporsmal(q, alt, kort, full)

    if form in ("sharpe", "sharpe-ok"):
        sm = r.choice([0.10, 0.12, 0.15, 0.16, 0.18, 0.20])
        sx = r.randrange(int(sm * 100) + 3, 40) / 100
        ex = r.randrange(50, 181, 5) / 1000
        SMk, SX = mp / sm, (ex - f) / sx
        bx = (ex - f) / mp
        q = ("<p>This is all you know.</p>" + _tab(["Asset", "Expected return", "Standard deviation"],
             [[X, _p(ex), _p(sx)], ["Market portfolio", _p(em), _p(sm)], ["Risk-free asset", _p(f), "0%"]]) + slutt)
        if form == "sharpe":
            if not (1.03 * SMk < SX < 1.35 * SMk and ex > em + 0.01) or abs(rund(SX, 3) - rund(SMk, 3)) < 0.015:
                raise Avvis("Sharpe-raten passer ikke")
            _krev(3, bx)
            alt = [R(f"No. {X} has a higher Sharpe ratio than the market portfolio."),
                   F(f"Yes. {X} has more risk than the market portfolio and also a higher expected return.",
                     "More return for more risk is not enough. In the CAPM nothing gives more return per unit of risk than the market."),
                   F(f"Yes. With the right beta {X} lies exactly on the SML.",
                     f"That beta would need a correlation with the market above 1. No stock can have that."),
                   F(f"No. A single stock cannot have a higher expected return than the market portfolio.",
                     "It can. Every stock with a beta above 1 has a higher expected return than the market.")]
            kort = (f"<p><b>No.</b> {X}: ({_p(ex)} − {_p(f)})/{_p(sx)} = {_t(SX)}. Market: ({_p(em)} − {_p(f)})/{_p(sm)} = {_t(SMk)}. The market must have the highest Sharpe ratio of "
                    "all.</p>")
            full = _full(HVA_MULIG, [
                ("which test do you have", "Standard deviations and the market portfolio, but no beta. So compare Sharpe ratios."),
                ("the stock", f"({_p(ex)} − {_p(f)})/{_p(sx)} = {_t(SX)}."), ("the market", f"({_p(em)} − {_p(f)})/{_p(sm)} = {_t(SMk)}."),
                ("answer", f"{X} gives more return per unit of risk than the market. Then the market would not be the best risky portfolio and nobody would hold it as it is. Not possible.")],
                f"On the SML the stock would need a beta of {_t(bx, 3)}. Its correlation with the market would then be {_t(bx, 3)} × {_p(sm)}/{_p(sx)} = {_t(bx * sm / sx, 2)}. That is above 1, "
                "which cannot happen.", "no asset beats the market's Sharpe ratio.")
            return sporsmal(q, alt, kort, full)
        if not (0.2 * SMk < SX < 0.8 * SMk and f + 0.015 < ex < em - 0.009):
            raise Avvis("Sharpe-raten passer ikke")
        _krev(3, bx)
        rho = bx * sm / sx
        alt = [R(f"Yes. {X} has a lower Sharpe ratio than the market, as single stocks do."),
               F(f"No. {X} has more risk than the market portfolio but a lower expected return.",
                 "The table shows total risk. A stock can move a lot and still have a low beta, so its expected return can be low."),
               F(f"No. {X} lies below the capital market line, so it must be overpriced.",
                 "Only efficient portfolios lie on that line. Single stocks lie below it without being overpriced. Judge a stock by the SML."),
               F(f"Yes, because {X} has a beta above 1 when it moves more than the market.",
                 "The verdict is right but the reason is wrong. Its expected return is below the market's, so its beta must be below 1.")]
        kort = (f"<p><b>Yes.</b> {X}: ({_p(ex)} − {_p(f)})/{_p(sx)} = {_t(SX)}. Market: ({_p(em)} − {_p(f)})/{_p(sm)} = {_t(SMk)}. The market is the best. A beta of {_t(bx)} puts the stock on the "
                "SML.</p>")
        full = _full(HVA_MULIG, [
            ("which test do you have", "Standard deviations and the market portfolio, but no beta. So compare Sharpe ratios."),
            ("compare", f"{X} has {_t(SX)}. The market has {_t(SMk)}. The market is highest, so the test is passed."),
            ("find a beta that works", f"The stock needs β = ({_p(ex)} − {_p(f)})/({_p(em)} − {_p(f)}) = {_t(bx)} to lie on the SML."),
            ("answer", f"It is possible. {X} moves more than the market, but most of that is risk that can be spread away.")],
            f"The correlation with the market would be βσ<sub>M</sub>/{SI} = {_t(bx)} × {_p(sm)}/{_p(sx)} = {_t(rho, 2)}. That is between −1 and 1, so such a stock can exist.",
            "a single stock may lie below the capital market line. It may not lie above it.")
        return sporsmal(q, alt, kort, full)

    b1, b2, b3 = [r.randrange(40, 181, 10) / 100 for _ in range(3)]
    if min(abs(b1 - b2), abs(b1 - b3), abs(b2 - b3)) < 0.25 or 1.0 in (b1, b2, b3):
        raise Avvis("betaene for like")
    E1, E2, E3 = f + b1 * mp, f + b2 * mp, f + b3 * mp
    _krevp(2, E1, E2, E3)

    if form == "premie":
        av = r.choice([-1, 1]) * r.choice([0.005, 0.0075, 0.01, 0.012])
        E2x = rund(E2 + av, 5)
        p2 = (E2x - f) / b2
        if (E2x - E1) * (b2 - b1) <= 0.003 or p2 < 0.02 or abs(p2 - mp) < 0.004:
            raise Avvis("rekkefølgen røper svaret")
        _krevp(2, E2x)
        q = (f"<p>The risk-free rate is {_p(f)}. This is all you know about two stocks.</p>"
             + _tab(["Stock", "Expected return", "Beta"], [[X, _p(E1), _t(b1, 2)], [Y, _p(E2x), _t(b2, 2)]]) + slutt)
        lav, hoy = (X, Y) if b1 < b2 else (Y, X)
        alt = [R("No. The two stocks give different market risk premiums."),
               F("Yes. The stock with the higher beta also has the higher expected return.",
                 "That is needed but it is not enough. Both must lie on the same straight line from the risk-free rate."),
               F("You cannot tell. The expected return on the market portfolio is missing.", T_MANGLER_MARKED),
               F(f"Yes. Both expected returns are above the risk-free rate, as they should be when beta is positive.",
                 "That is needed but it is not enough. The size of the premium must also fit the beta.")]
        kort = (f"<p><b>No.</b> {X} gives a market premium of ({_p(E1)} − {_p(f)})/{_t(b1)} = {_p(mp)}. {Y} gives ({_p(E2x)} − {_p(f)})/{_t(b2)} = {_p(p2, 2)}. There is only one market "
                "premium.</p>")
        full = _full(HVA_MULIG, [
            ("which test do you have", "Betas and a risk-free rate. So each stock gives you the market risk premium."),
            (X, f"({_p(E1)} − {_p(f)})/{_t(b1)} = {_p(E1 - f)}/{_t(b1)} = {_p(mp)}."),
            (Y, f"({_p(E2x)} − {_p(f)})/{_t(b2)} = {_p(E2x - f)}/{_t(b2)} = {_p(p2, 2)}."),
            ("answer", "The two numbers differ. The SML has the same premium for everybody, so this is not possible.")],
            f"With a premium of {_p(mp)}, {Y} should have {_p(f)} + {_t(b2)} × {_p(mp)} = {_p(E2)}. The table says {_p(E2x)}.",
            "risk premium divided by beta must be the same number for every asset.")
        return sporsmal(q, alt, kort, full)

    if form == "premie-ok":
        s1, s2 = r.randrange(20, 45) / 100, r.randrange(20, 45) / 100
        if (b2 - b1) * (s2 - s1) >= -0.02:
            raise Avvis("standardavvikene skal gå motsatt vei")
        q = (f"<p>The risk-free rate is {_p(f)}. This is all you know about two stocks.</p>"
             + _tab(["Stock", "Expected return", "Beta", "Standard deviation"], [[X, _p(E1), _t(b1, 2), _p(s1)], [Y, _p(E2), _t(b2, 2), _p(s2)]]) + slutt)
        hb = X if b1 > b2 else Y
        alt = [R("Yes. Both stocks give the same market risk premium."),
               F("No. The two stocks do not have the same ratio of expected return to beta.", T_FORHOLD),
               F(f"No. {hb} has the lower standard deviation, so it cannot have the higher expected return.",
                 "The standard deviation is total risk. The CAPM prices beta only, so look at the betas instead."),
               F("You cannot tell. The expected return on the market portfolio is missing.", T_MANGLER_MARKED)]
        kort = (f"<p><b>Yes.</b> {X}: ({_p(E1)} − {_p(f)})/{_t(b1)} = {_p(mp)}. {Y}: ({_p(E2)} − {_p(f)})/{_t(b2)} = {_p(mp)}. Same premium, so both lie on the same line. The standard "
                "deviations change nothing.</p>")
        full = _full(HVA_MULIG, [
            ("which test do you have", "Betas and a risk-free rate. So each stock gives you the market risk premium."),
            (X, f"({_p(E1)} − {_p(f)})/{_t(b1)} = {_p(mp)}."), (Y, f"({_p(E2)} − {_p(f)})/{_t(b2)} = {_p(mp)}."),
            ("answer", "The two agree. Both stocks lie on the SML and the numbers are possible.")],
            f"The market portfolio would have {_p(f)} + {_p(mp)} = {_p(em)}. The Sharpe ratios are {_t((E1 - f) / s1, 2)} and {_t((E2 - f) / s2, 2)}. The market must have more than that, but nothing "
            "says it does not.", "same premium per unit of beta: possible.")
        return sporsmal(q, alt, kort, full)

    if form in ("tre", "tre-tall"):
        if (b3 - b1) * (b3 - b2) == 0:
            raise Avvis("like betaer")
        hode = ["Stock", "Beta", "Expected return"]
        linje = ("the line from two stocks", f"The beta rises by {_t(abs(b1 - b2), 2)} and the return by {_p(abs(E1 - E2))}. The premium is {_p(abs(E1 - E2))}/{_t(abs(b1 - b2), 2)} = {_p(mp)}.")
        rf_steg = ("the risk-free rate", f"{_p(E1)} − {_t(b1)} × {_p(mp)} = {_p(f)}.")
        if form == "tre":
            av = r.choice([-1, 1]) * r.choice([0.005, 0.0075, 0.01])
            E3x = rund(E3 + av, 5)
            _krevp(2, E3x)
            rekke = sorted([(b1, E1), (b2, E2), (b3, E3x)])
            if not rekke[0][1] + 0.003 < rekke[1][1] < rekke[2][1] - 0.003 or E3x < f + 0.01:
                raise Avvis("rekkefølgen røper svaret")
            q = (f"<p>This is all you know about three stocks.</p>" + _tab(hode, [[X, _t(b1, 2), _p(E1)], [Y, _t(b2, 2), _p(E2)], [Z, _t(b3, 2), _p(E3x)]]) + slutt)
            alt = [R("No. The three stocks do not lie on one straight line."),
                   F("Yes. The higher the beta, the higher the expected return.",
                     "The order is right but that is not enough. The returns must also rise in step with the betas."),
                   F("You cannot tell. The risk-free rate and the market's return are missing.",
                     "Two stocks give you both the slope and the risk-free rate. The third stock is the test."),
                   F("No. The ratio of expected return to beta is not the same for the three stocks.",
                     "The verdict is right but the reason is wrong. " + T_FORHOLD)]
            kort = (f"<p><b>No.</b> {X} and {Y} give a premium of {_p(abs(E1 - E2))}/{_t(abs(b1 - b2), 2)} = {_p(mp)} and {RF} = {_p(f)}. Then {Z} should have {_p(f)} + {_t(b3)} × {_p(mp)} = "
                    f"{_p(E3)}, not {_p(E3x)}.</p>")
            full = _full(HVA_MULIG, [("which test do you have", "Three betas and no risk-free rate. Two stocks give the line. The third is the test."), linje, rf_steg,
                                     ("the third stock", f"{_p(f)} + {_t(b3)} × {_p(mp)} = {_p(E3)}. The table says {_p(E3x)}. Not possible.")],
                         f"Any other pair gives another line and the same conclusion. {Y} and {Z} have a slope of {_p(E3x - E2)}/{_t(b3 - b2, 2)} = {_p((E3x - E2) / (b3 - b2), 2)}, not {_p(mp)}.",
                         "without a risk-free rate you need three stocks: two for the line and one for the test.")
            return sporsmal(q, alt, kort, full)
        if abs(E3 - mp) < 0.004 or abs(E3 - em) < 0.004:
            raise Avvis("svaret ligner premien")
        q = ("<p>The CAPM holds. This is all you know about three stocks.</p>"
             + _tab(hode, [[X, _t(b1, 2), _p(E1)], [Y, _t(b2, 2), _p(E2)], [Z, _t(b3, 2), "not given"]])
             + f"<p>Which expected return on {Z} makes the table possible?</p>")
        feller = [(E1 / b1 * b3, f"You scaled the whole return of {X} with beta. The risk-free rate does not depend on beta."),
                  (E2 / b2 * b3, f"You scaled the whole return of {Y} with beta. The risk-free rate does not depend on beta."),
                  (b3 * mp, "This is the stock's risk premium. The risk-free rate is missing."), ((E1 + E2) / 2, "You took the average of the two known returns. That fits only a stock with "
                                                                                                                 "the average beta."),
                  (f + mp, "This is the expected return on the market. The stock has another beta.")]
        kort = (f"<p><b>{_p(E3)}.</b> Premium: {_p(abs(E1 - E2))}/{_t(abs(b1 - b2), 2)} = {_p(mp)}. {RF} = {_p(E1)} − {_t(b1)} × {_p(mp)} = {_p(f)}. Then {_p(f)} + {_t(b3)} × {_p(mp)} = {_p(E3)}.</p>")
        full = _full(HVA_MULIG, [linje, rf_steg, ("the third stock", f"{_p(f)} + {_t(b3)} × {_p(mp)} = <b>{_p(E3)}</b>. With any other number the three stocks do not lie on one line.")],
                     f"From {Y}: {_p(E2)} + ({_t(b3)} − {_t(b2)}) × {_p(mp)} = {_p(E3)}. Same answer.", "two stocks give the line. Every other stock must fit on it.")
        return sporsmal(q, _prosent(r, E3, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "sml":
        sm = r.choice([0.10, 0.12, 0.15, 0.16, 0.18, 0.20])
        rho, si = r.randrange(30, 86, 5) / 100, r.randrange(20, 45) / 100
        b = rho * si / sm
        _krev(2, b)
        if not 0.5 <= b <= 1.8 or abs(b - 1) < 0.1:
            raise Avvis("beta utenfor")
        krav = f + b * mp
        _krevp(2, krav)
        E = rund(krav + r.choice([-1, 1]) * r.choice([0.01, 0.015, 0.02]), 5)
        tot = f + si / sm * mp
        if (E - f) / si > 0.93 * mp / sm or E < f + 0.01 or abs(E - em) < 0.004 or abs(tot - E) < 0.01:
            raise Avvis("Sharpe-testen røper svaret")
        q = (f"<p>This is all you know. σ is the standard deviation and {RHO} the correlation with the market.</p>" + _tab(["Asset", "Expected return", "σ", RHO],
             [[X, _p(E), _p(si), _t(rho, 2)], ["Market portfolio", _p(em), _p(sm), "1"], ["Risk-free asset", _p(f), "0%", "0"]]) + slutt)
        alt = [R(f"No. With its beta {X} should have an expected return of {_p(krav)}."),
               F(f"Yes. {X} has a lower Sharpe ratio than the market portfolio.",
                 "That test is needed but it is not enough here. The correlation gives you beta. Then the return must fit the SML exactly."),
               F(f"No. With its standard deviation {X} should have an expected return of {_p(tot, 2)}.",
                 "You priced the total risk. Only the part that moves with the market is paid for, so the correlation must go in."),
               (F(f"Yes. {X} has more risk than the market portfolio and a higher expected return.",
                  "The order is right but that is not enough. The return must fit the beta exactly.") if E > em else
                F(f"Yes. {X} is not perfectly correlated with the market, so a lower expected return is fine.",
                  "The direction can be right, but the size must fit too. The correlation gives an exact beta and an exact return."))]
        kort = (f"<p><b>No.</b> β = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. The SML gives {_p(f)} + {_t(b)} × {_p(mp)} = {_p(krav)}. The table says {_p(E)}.</p>")
        full = _full(HVA_MULIG, [
            ("which test do you have", "A correlation and both standard deviations. That gives beta, so you can use the SML and not only the Sharpe ratio."),
            ("beta", f"{RHO}{SI}/{SM} = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. This form is not on the formula sheet."),
            ("the SML", f"{_p(f)} + {_t(b)} × ({_p(em)} − {_p(f)}) = {_p(krav)}."),
            ("answer", f"The table says {_p(E)}. The stock lies {'above' if E > krav else 'below'} the line, so the numbers are not possible.")],
            f"The Sharpe ratio is {_t((E - f) / si, 3)} against {_t(mp / sm, 3)} for the market. That test is passed. It is weaker, because it does not use the correlation.",
            "if you can find beta, test the SML. The Sharpe ratio is for when you cannot.")
        return sporsmal(q, alt, kort, full)

    # tak: høyeste mulige standardavvik for markedet
    s1, s2 = r.randrange(20, 45) / 100, r.randrange(20, 45) / 100
    S1, S2 = (E1 - f) / s1, (E2 - f) / s2
    if abs(S1 / S2 - 1) < 0.1 or max(S1, S2) < 0.12 or (S1 - S2) * (E1 - E2) > 0 and r.random() < 0.5:
        raise Avvis("Sharpe-ratene")
    best, dar = (X, Y) if S1 > S2 else (Y, X)
    eb, sb, ed, sd = (E1, s1, E2, s2) if S1 > S2 else (E2, s2, E1, s1)
    Sb, Sd = max(S1, S2), min(S1, S2)
    svar = mp / Sb
    if not 0.10 <= svar <= 0.32:
        raise Avvis("svaret utenfor")
    _godta(svar, [mp / rund(Sb, 3)], 0.002, 0.0005)
    q = (f"<p>The CAPM holds. The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}. This is all you know about two stocks.</p>"
         + _tab(["Stock", "Expected return", "Standard deviation"], [[X, _p(E1), _p(s1)], [Y, _p(E2), _p(s2)]])
         + "<p>What is the highest standard deviation the market portfolio can have?</p>")
    feller = [(mp / Sd, f"You used the stock with the lowest Sharpe ratio. The market must beat the best one."),
              (min(s1, s2), "You took the lowest of the two standard deviations. The market needs the best ratio of premium to risk, not the lowest risk."),
              (em / (eb / sb), "You divided the whole returns by the standard deviations. A Sharpe ratio uses the part above the risk-free rate."),
              ((s1 + s2) / 2, "You took an average of the two stocks. The two stocks are only a small part of the market."),
              (mp / ((Sb + Sd) / 2), "You used the average Sharpe ratio. The market must be at least as good as the best stock.")]
    kort = (f"<p><b>{_p(svar, 2)}.</b> No stock may have a higher Sharpe ratio than the market. The best is {best} with ({_p(eb)} − {_p(f)})/{_p(sb)} = {_t(Sb, 4)}. So {_p(mp)}/{SM} ≥ {_t(Sb, 4)}, which "
            f"gives {SM} ≤ {_p(svar, 2)}.</p>")
    full = _full(HVA_MULIG, [
        ("the Sharpe ratios of the stocks", f"{best}: ({_p(eb)} − {_p(f)})/{_p(sb)} = {_t(Sb, 4)}. {dar}: ({_p(ed)} − {_p(f)})/{_p(sd)} = {_t(Sd, 4)}."),
        ("the rule", f"The market must have at least the best of these: {_p(mp)}/{SM} ≥ {_t(Sb, 4)}."),
        ("solve", f"{SM} ≤ {_p(mp)}/{_t(Sb, 4)} = <b>{_p(svar, 2)}</b>.")],
        f"At this limit {best} would lie on the capital market line. It would be perfectly correlated with the market. With a lower {SM} there is room for firm-specific risk.",
        "the market's Sharpe ratio is the highest of all, so the best stock sets the limit.")
    return sporsmal(q, _prosent(r, svar, feller, maxd=2), kort, full, tall=tallsvar(**PROSENT))


# ---------------------------------------------------------------------------
# capm-endring · Ny beta, nytt krav og ny kurs når kovariansen endres
# ---------------------------------------------------------------------------
HVA_ENDR = ("When a stock follows the market more closely, it gets more market risk. Investors want a higher return for that. The expected money from the firm is the same, "
            "so the only way to give a higher return is a lower price today. The risk-free part of the return never changes with the stock.")
F_HELE = "You scaled the whole return. The risk-free part does not depend on the stock's risk. Only the premium does."


@_fam("capm-endring", ["krav", "evig", "beta", "ett", "korrelasjon", "evig-pst", "ett-pst", "sigmaM"],
      tittel="New beta or price when the covariance changes",
      hjelp=hjelp3(
          "Something changes in how a stock moves with the market. Follow the change step by step: covariance, beta, risk premium, required return, price.",
          "β<sub>i</sub> = σ<sub>i,M</sub>/σ<sub>M</sub><sup>2</sup>. If only the covariance changes, beta and the stock's risk premium change by the same factor. The "
          "risk-free rate stays. The price is the expected money divided by the new return.",
          "<p><b>Step 1: the old risk premium.</b> Required return minus the risk-free rate.</p>"
          "<p><b>Step 2: scale the premium</b> with the same factor as the covariance or the correlation.</p>"
          "<p><b>Step 3: add the risk-free rate.</b> That is the new required return.</p>"
          "<p><b>Step 4: the price.</b> Find the money the share pays from the old price and the old return. That money is unchanged. Discount it with the new return.</p>"
          "<p><b>Watch out:</b> a higher required return gives a lower price today.</p>"))
def _(r, form):
    X = r.choice(FIRMA)
    f, mp, em = _marked(r)
    b = r.randrange(40, 151, 5) / 100
    E1 = f + b * mp
    _krevp(2, E1)
    ord_, k = r.choice([("doubles", 2.0), ("rises by 50%", 1.5), ("falls by half", 0.5), ("rises by 25%", 1.25), ("rises by 20%", 1.2), ("falls by 20%", 0.8), ("falls by 40%", 0.6),
                        ("rises by 60%", 1.6), ("falls by 25%", 0.75)])
    E2 = f + k * (E1 - f)
    _krevp(3, E2)
    if abs(E2 - E1) < 0.009 or not 0.02 <= E2 <= 0.21 or b * k > 2.3:
        raise Avvis("nytt krav utenfor")
    if form not in ("krav", "korrelasjon", "beta", "sigmaM"):
        _krevp(1, E1, E2)       # kursen skal tåle at kravene skrives med tre desimaler
    v = r.choice(["NOK", "NOK", "$"])
    kurs_tol = tallsvar(enhet=v, rel=0.002)
    opp = k > 1
    prem = ("the old risk premium", f"{_p(E1)} − {_p(f)} = {_p(E1 - f)}.")
    nyp = ("the new risk premium", f"The variance of the market is unchanged, so beta changes by the same factor as the covariance. The premium becomes {_t(k)} × {_p(E1 - f)} = "
                                   f"{_p(k * (E1 - f))}.")
    nyk = ("the new required return", f"{_p(f)} + {_p(k * (E1 - f))} = {_p(E2)}.")
    kort_k = f"The premium goes from {_p(E1 - f)} to {_t(k)} × {_p(E1 - f)} = {_p(k * (E1 - f))}. New required return: {_p(E2)}. "

    if form == "krav":
        q = (f"<p>The CAPM holds. {X} has an expected return of {_p(E1)}. The risk-free rate is {_p(f)}. The firm changes its business and its covariance with the market portfolio "
             f"{ord_}. The market portfolio itself is the same as before.</p><p>What is the new expected return on {X}?</p>")
        feller = [(k * E1, F_HELE), (E1, "Beta is not what it was. The covariance goes straight into beta."), (k * (E1 - f), "This is the new risk premium. Add the risk-free rate."),
                  (f + (E1 - f) / k, "You scaled the wrong way. A higher covariance gives a higher beta."), 
                  (f + k * E1, "You scaled the whole return and added the risk-free rate once more.")]
        kort = f"<p><b>{_p(E2)}.</b> Only the risk premium follows the covariance: {_p(f)} + {_t(k)} × ({_p(E1)} − {_p(f)}) = {_p(E2)}.</p>"
        full = _full(HVA_ENDR, [prem, nyp, ("the new expected return", f"{_p(f)} + {_p(k * (E1 - f))} = <b>{_p(E2)}</b>.")],
                     f"With a market premium of {_p(mp)} beta goes from {_t(b)} to {_t(k * b)}: {_p(f)} + {_t(k * b)} × {_p(mp)} = {_p(E2)}.",
                     "the covariance scales the risk premium. The risk-free rate stays put.")
        return sporsmal(q, _prosent(r, E2, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "korrelasjon":
        r1, r2 = r.choice([(0.4, 0.6), (0.3, 0.6), (0.5, 0.7), (0.6, 0.3), (0.8, 0.6), (0.5, 0.8), (0.4, 0.5), (0.7, 0.35), (0.25, 0.5), (0.6, 0.45)])
        k = r2 / r1
        E2 = f + k * (E1 - f)
        _krevp(1, E2)
        if abs(E2 - E1) < 0.009 or E2 > 0.21:
            raise Avvis("nytt krav utenfor")
        q = (f"<p>The CAPM holds. {X} has an expected return of {_p(E1)} and a correlation of {_t(r1, 2)} with the market portfolio. The risk-free rate is {_p(f)}. The firm enters a "
             f"new line of business. Its correlation with the market is then {_t(r2, 2)}. All standard deviations and the market's expected return are unchanged.</p>"
             f"<p>What is the new expected return on {X}?</p>")
        feller = [(k * E1, F_HELE), (E1, "The standard deviation is unchanged but the market risk is not. More of the risk now follows the market." if k > 1 else
                                         "The standard deviation is unchanged but the market risk is not. Less of the risk now follows the market."),
                  (k * (E1 - f), "This is the new risk premium. Add the risk-free rate."), (f + (E1 - f) / k, "You scaled the wrong way. A higher correlation gives a higher beta."),
                  (f + (1 + r2 - r1) * (E1 - f), "You used the difference between the correlations. Beta changes with their ratio.")]
        kort = (f"<p><b>{_p(E2)}.</b> β = ρσ/σ<sub>M</sub>, so beta changes by {_t(r2, 2)}/{_t(r1, 2)} = {_t(k)}. The premium goes from {_p(E1 - f)} to {_p(k * (E1 - f))}. Add {_p(f)}.</p>")
        full = _full(HVA_ENDR, [
            ("the change in beta", f"β<sub>i</sub> = {RHO}{SI}/{SM}. Only the correlation changes, so beta is multiplied by {_t(r2, 2)}/{_t(r1, 2)} = {_t(k)}. This form of beta is not on the "
                                   "formula sheet."), prem,
            ("the new risk premium", f"{_t(k)} × {_p(E1 - f)} = {_p(k * (E1 - f))}."), ("the new expected return", f"{_p(f)} + {_p(k * (E1 - f))} = <b>{_p(E2)}</b>.")],
            f"With a market premium of {_p(mp)} beta goes from {_t(b)} to {_t(k * b)}. The SML gives {_p(f)} + {_t(k * b)} × {_p(mp)} = {_p(E2)}.",
            "correlation, covariance and beta change by the same factor when the standard deviations stay.")
        return sporsmal(q, _prosent(r, E2, feller), kort, full, tall=tallsvar(**PROSENT))

    if form in ("evig", "evig-pst"):
        P0 = r.choice([40, 50, 60, 80, 100, 120, 150, 200])
        D = P0 * E1
        _krev(3, D)
        P2 = D / E2
        if form == "evig":
            _krev(2, D)
            q = (f"<p>The CAPM holds. A share in {X} costs {_m(P0, v)}. It is expected to pay the same dividend every year forever and has an expected return of {_p(E1)}. The risk-free "
                 f"rate is {_p(f)}. The covariance with the market portfolio suddenly {ord_}. The expected dividends and the market portfolio are the same as before.</p>"
                 "<p>What is the new share price?</p>")
            feller = [(D / (k * E1), F_HELE), (P0 * E2 / E1, "The price moved the wrong way. A higher required return makes the same dividends worth less today." if opp else
                                               "The price moved the wrong way. A lower required return makes the same dividends worth more today."),
                      (P0 * (1 + E1) / (1 + E2), "You discounted only one year. The dividends go on forever, so the price is the dividend divided by the return."),
                      (D / (k * (E1 - f)), "You discounted with the risk premium only. The risk-free rate is part of the return.")]
            kort = (f"<p><b>{penger(P2, 2, v)}.</b> The dividend is {_b(P0)} × {_p(E1)} = {_b(D)}. {kort_k}New price: {_b(D)}/{_t(E2, 5)}.</p>")
            full = _full(HVA_ENDR, [("the dividend", f"A constant dividend forever has the price D/r. So D = {_b(P0)} × {_t(E1, 4)} = {_b(D)}."), prem, nyp, nyk,
                                    ("the new price", f"{_b(D)}/{_t(E2, 5)} = <b>{penger(P2, 2, v)}</b>.")],
                         f"The buyer at the new price gets {_b(D)}/{tall(P2, 2)} = {_p(E2, 2)} a year, what the CAPM now demands.",
                         "covariance, beta, premium, return, price. The dividends do not change.")
            return sporsmal(q, _penger_to(r, P2, v, feller), kort, full, tall=kurs_tol)
        svar = P2 / P0 - 1
        if not 0.08 <= abs(svar) <= 0.6:
            raise Avvis("endringen er for stor eller liten")
        q = (f"<p>The CAPM holds. {X} is expected to pay the same dividend every year forever. Its expected return is {_p(E1)} and the risk-free rate is {_p(f)}. The covariance with "
             f"the market portfolio suddenly {ord_}. The expected dividends and the market portfolio are the same as before.</p>"
             "<p>By how many percent does the share price change? Give a fall as a negative number.</p>")
        feller = [(1 / k - 1, F_HELE), (E2 / E1 - 1, "This is how much the return changes. The price moves the other way."),
                  ((1 + E1) / (1 + E2) - 1, "You treated the share as money in one year. The dividends go on forever."), (E1 - E2, "This is the change in the required return. The price "
                                                                                                                                   "changes much more when the money lies far ahead."),
                  (k - 1, "This is the change in the covariance. The price depends on the whole return.")]
        kort = f"<p><b>{_p(svar, 2)}.</b> {kort_k}Price is D/r with the same D, so new price over old price is {_p(E1)}/{_p(E2)} = {_t(E1 / E2)}.</p>"
        full = _full(HVA_ENDR, [prem, nyp, nyk,
                                ("compare the prices", f"Old price D/{_t(E1, 4)}, new price D/{_t(E2, 5)}. The dividend cancels out: {_t(E1, 4)}/{_t(E2, 5)} = {_t(E1 / E2, 4)}. The change is "
                                                       f"<b>{_p(svar, 2)}</b>.")],
                     f"Say that the share pays 10 a year. It cost {tall(10 / E1, 2)} and now costs {tall(10 / E2, 2)}.",
                     "for a constant dividend the price moves with one over the required return.")
        return sporsmal(q, _prosent(r, svar, feller, maxd=2), kort, full, tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.11))

    if form in ("ett", "ett-pst"):
        if form == "ett":
            P0 = r.choice([40, 50, 60, 80, 100, 120, 150, 200])
            tot = P0 * (1 + E1)
            _krev(3, tot)
            P2 = tot / (1 + E2)
            if abs(P2 / P0 - 1) < 0.025:
                raise Avvis("for liten endring")
            q = (f"<p>The CAPM holds. A share in {X} costs {_m(P0, v)} and has an expected return of {_p(E1)} over the next year. The firm pays no dividend. The risk-free rate is "
                 f"{_p(f)}. News makes it clear that the covariance with the market portfolio {ord_}. The expected share price in one year and the market portfolio are the same as "
                 "before.</p><p>What is the share worth right after the news?</p>")
            feller = [(tot / (1 + k * E1), F_HELE), (P0, "The expected price in one year is the same, but investors now want another return. That changes the price today."),
                      (P0 * (1 + E2) / (1 + E1), "The price moved the wrong way. A higher required return makes the same future amount worth less today." if opp else
                       "The price moved the wrong way. A lower required return makes the same future amount worth more today."),
                      (tot / (1 + k * (E1 - f)), "You discounted with the risk premium only. The risk-free rate is part of the return."),
                      (P0 * E1 / E2, "You used the rule for a constant dividend forever. Here all the money comes in one year.")]
            kort = f"<p><b>{penger(P2, 2, v)}.</b> Expected price in one year: {_b(P0)} × {_t(1 + E1, 4)} = {_b(tot)}. {kort_k}New price: {_b(tot)}/{_t(1 + E2, 5)}.</p>"
            full = _full(HVA_ENDR, [("the money in one year", f"{_b(P0)} × (1 + {_p(E1)}) = {_b(tot)}. This does not change."), prem, nyp, nyk,
                                    ("the new price", f"{_b(tot)}/{_t(1 + E2, 5)} = <b>{penger(P2, 2, v)}</b>.")],
                         f"From {tall(P2, 2)} to {_b(tot)} is a return of {_p(E2, 2)}. The share {'falls' if opp else 'rises'} today so that the return from now on is {'higher' if opp else 'lower'}.",
                         "same money later, new discount rate, new price today.")
            return sporsmal(q, _penger_to(r, P2, v, feller), kort, full, tall=kurs_tol)
        svar = (1 + E1) / (1 + E2) - 1
        if abs(svar) < 0.02:
            raise Avvis("for liten endring")
        q = (f"<p>The CAPM holds. {X} pays no dividend and has an expected return of {_p(E1)} over the next year. The risk-free rate is {_p(f)}. News makes it clear that the covariance "
             f"with the market portfolio {ord_}. The expected share price in one year and the market portfolio are the same as before.</p>"
             "<p>By how many percent does the share price change at once? Give a fall as a negative number.</p>")
        feller = [((1 + E1) / (1 + k * E1) - 1, F_HELE), (E1 - E2, "This is the difference between the two returns. The price is the future amount divided by one plus the return, so use the ratio."),
                  (E1 / E2 - 1, "You used the rule for a constant dividend forever. Here all the money comes in one year."),
                  ((1 + E2) / (1 + E1) - 1, "You turned the ratio upside down. Price and required return move in opposite directions."),
                  (1 / k - 1, "This is one over the change in the covariance. Only the premium in the discount rate changes with it.")]
        kort = f"<p><b>{_p(svar, 2)}.</b> {kort_k}Same money in one year, so new price over old price is {_t(1 + E1, 4)}/{_t(1 + E2, 5)} = {_t((1 + E1) / (1 + E2), 4)}.</p>"
        full = _full(HVA_ENDR, [prem, nyp, nyk, ("compare the prices", f"The money in one year is the same. Old price: divide by {_t(1 + E1, 4)}. New price: divide by {_t(1 + E2, 5)}. The "
                                                                      f"ratio is {_t((1 + E1) / (1 + E2), 4)}, so the change is <b>{_p(svar, 2)}</b>.")],
                     f"Say that the share cost 100. The expected price is {tall(100 * (1 + E1), 2)}. Divided by {_t(1 + E2, 5)} that is {tall(100 * (1 + E1) / (1 + E2), 2)}.",
                     "with one payment in one year, the price moves with one over (1 + return).")
        return sporsmal(q, _prosent(r, svar, feller, maxd=2), kort, full, tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.051))

    if form == "beta":
        kv, kt = r.choice([(1.5, "rises by 50%"), (1.25, "rises by 25%"), (2.0, "doubles"), (0.8, "falls by 20%"), (0.5, "falls by half")])
        b2 = b * k / kv
        _krev(3, b2)
        if abs(k - kv) < 0.1 or not 0.25 <= b2 <= 2.4 or abs(b2 - b) < 0.06 or abs(b2 - 1) < 0.02:
            raise Avvis("beta")
        sm = r.choice([0.15, 0.16, 0.18, 0.20, 0.22])
        kov = b * sm ** 2
        _krev(4, kov)
        q = (f"<p>The covariance between {X} and the market portfolio is {_t(kov, 4)}. The variance of the market portfolio is {_t(sm ** 2, 4)}. During the year the covariance {ord_} and the "
             f"variance of the market {kt}.</p><p>What is the beta of {X} afterwards?</p>")
        feller = [(b * k, "You changed the covariance only. The variance of the market is in the formula too."), (b / kv, "You changed the variance only. The covariance is in the formula too."),
                  (b, "The two changes do not cancel out, because they are not of the same size."), (b * k * kv, "You multiplied with both factors. The variance is below the line."),
                  (b * kv / k, "You turned the fraction upside down. The covariance goes over the variance."),
                  (b * k / sqrt(kv), "You took the root of the change in the variance. Beta uses the variance itself.")]
        kort = (f"<p><b>{_t(b2)}.</b> New covariance: {_t(k)} × {_t(kov, 4)} = {_t(k * kov, 5)}. New variance: {_t(kv)} × {_t(sm ** 2, 4)} = {_t(kv * sm ** 2, 5)}. β = {_t(k * kov, 5)}/"
                f"{_t(kv * sm ** 2, 5)} = {_t(b2)}.</p>")
        full = _full("Beta is the covariance with the market measured against the market's own variance. It rises when the stock follows the market more. It falls when the market itself "
                     "becomes more volatile and the stock does not follow.", [
            ("the old beta", f"{KOV}/{SM2} = {_t(kov, 4)}/{_t(sm ** 2, 4)} = {_t(b)}."), ("the new covariance", f"{_t(k)} × {_t(kov, 4)} = {_t(k * kov, 5)}."),
            ("the new variance", f"{_t(kv)} × {_t(sm ** 2, 4)} = {_t(kv * sm ** 2, 5)}."), ("the new beta", f"{_t(k * kov, 5)}/{_t(kv * sm ** 2, 5)} = <b>{_t(b2)}</b>.")],
            f"Shortcut: {_t(b)} × {_t(k)}/{_t(kv)} = {_t(b2)}.", "covariance over variance. Change both parts of the fraction.")
        return sporsmal(q, _tallene(r, b2, feller), kort, full, tall=tallsvar(**TALLET))

    # sigmaM: markedets standardavvik endres, korrelasjonen og aksjens standardavvik er de samme
    s1, s2 = r.choice([(0.20, 0.16), (0.16, 0.20), (0.15, 0.20), (0.20, 0.25), (0.25, 0.20), (0.18, 0.15), (0.15, 0.18), (0.12, 0.15), (0.24, 0.20), (0.10, 0.125)])
    si = r.randrange(22, 45) / 100
    rho = b * s1 / si
    b2 = b * s1 / s2
    _krev(3, b2)
    if not 0.3 <= rho <= 0.85 or abs(b2 - b) < 0.05 or abs(b2 - 1) < 0.02:
        raise Avvis("korrelasjonen")
    q = (f"<p>The stock {X} has a beta of {_t(b, 2)} when the market portfolio has a standard deviation of {_p(s1)}. The market then becomes {'calmer' if s2 < s1 else 'more volatile'} and its "
         f"standard deviation is {_p(s2)}. The standard deviation of {X} and its correlation with the market are the same as before.</p><p>What is the new beta of {X}?</p>")
    feller = [(b * (s1 / s2) ** 2, "You used the variance on its own. The covariance also has the market's standard deviation in it, so one of the two cancels out."),
              (b * s2 / s1, "You turned the fraction upside down. The market's standard deviation is below the line."), (b, "The stock itself is unchanged, but beta measures it against the market, "
                                                                                                                          "which is not the same."),
              (b + (s1 - s2), "You added the change in the standard deviation. Beta changes with the ratio.")]
    kort = f"<p><b>{_t(b2)}.</b> β = ρσ/σ<sub>M</sub>. Only {SM} changes, so β = {_t(b, 2)} × {_p(s1)}/{_p(s2)} = {_t(b2)}.</p>"
    full = _full("Beta tells how much the stock moves for each percent the market moves. If the stock moves as before and the market moves "
                 + ("less, each percent in the market goes with more in the stock. Beta rises." if s2 < s1 else "more, each percent in the market goes with less in the stock. Beta falls."), [
        ("choose the right form", f"The correlation and the stock's standard deviation are fixed, so use {BI} = {RHO}{SI}/{SM}. This form is not on the formula sheet."),
        ("what is fixed", f"{RHO}{SI} = {_t(b, 2)} × {_p(s1)} = {_p(b * s1)}."), ("the new beta", f"{_p(b * s1)}/{_p(s2)} = <b>{_t(b2)}</b>.")],
        f"With the covariance: it is {RHO}{SI}{SM}, so it changes by {_t(s2 / s1, 4)} while the variance changes by {_t((s2 / s1) ** 2, 4)}. The ratio of the two gives the same answer.",
        "with the correlation fixed, beta moves with one over the market's standard deviation.")
    return sporsmal(q, _tallene(r, b2, feller), kort, full, tall=tallsvar(**TALLET))


# ---------------------------------------------------------------------------
# capm-negativ · Aktivum med negativ beta
# ---------------------------------------------------------------------------
HVA_NEG = ("An asset with a negative beta tends to pay well when the market falls. It works like insurance: it lowers the risk of everything else you own. Investors are willing to "
           "accept a return below the risk-free rate for that. The SML goes on to the left of zero.")
F_FORTEGN = "You lost the minus sign. A negative beta takes something away from the risk-free rate."


@_fam("capm-negativ", ["krav", "kor", "kurs", "sikring", "alfa", "kov", "null", "neste"],
      tittel="Assets with a negative beta",
      hjelp=hjelp3(
          "The SML also covers assets that move against the market. The numbers may look strange. Trust the formula and keep the sign.",
          "E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. A negative covariance or correlation gives a negative β<sub>i</sub>. Then the second part is "
          "negative and the expected return is below the risk-free rate.",
          "<p><b>Step 1: beta with its sign.</b> The sign comes from the covariance or the correlation.</p>"
          "<p><b>Step 2: the SML.</b> Risk-free rate plus a negative number.</p>"
          "<p><b>Step 3: use the return</b> as always: discount with it, grow a price with it or compare it with what analysts expect.</p>"
          "<p><b>Step 4: portfolio beta?</b> Average the betas with the weights. The negative one pulls the total down.</p>"
          "<p><b>Watch out:</b> a return below the risk-free rate does not make such an asset overpriced.</p>"))
def _(r, form):
    X = r.choice(FIRMA)
    f = r.randrange(20, 51, 5) / 1000
    mp = r.randrange(40, 76, 5) / 1000
    em = rund(f + mp, 4)
    b = -r.randrange(10, 66, 5) / 100
    E = f + b * mp
    _krevp(3, E)
    sm = r.choice([0.15, 0.16, 0.18, 0.20, 0.22, 0.25])
    v = r.choice(["NOK", "NOK", "$"])
    slag = r.choice(["A gold fund", "A crisis fund", "A fund that bets against the market", "A gold mining share"])
    if form != "null" and not 0.004 <= E <= f - 0.004:
        raise Avvis("avkastningen utenfor")
    marked = f"The risk-free rate is {_p(f)} and the expected return on the market portfolio is {_p(em)}."
    sml = ("the SML", f"{_p(f)} + ({_t(b, 3)}) × ({_p(em)} − {_p(f)}) = {_p(f)} − {_p(-b * mp)} = {_p(E)}.")
    feller_E = [(f - b * mp, F_FORTEGN),
                (f + b * em, "You multiplied beta by the whole return on the market. The bracket holds the premium."),
                (b * mp, "This is the risk premium. The risk-free rate is missing."),
                (f, "That would be right for a beta of 0. This asset also reduces risk, so investors accept less."),
                (0.0, "A negative beta does not mean a return of zero. It is the premium that is negative.")]

    if form in ("krav", "kor", "kov"):
        steg = []
        if form == "krav":
            risiko = f"{slag} has a beta of {_t(b, 2)}."
            bk = ""
        elif form == "kor":
            si = r.randrange(18, 41) / 100
            rho = -r.randrange(10, 61, 5) / 100
            b = rho * si / sm
            _krev(2, b)
            E = f + b * mp
            _krevp(3, E)
            if not -0.8 <= b <= -0.08 or not 0.004 <= E <= f - 0.004:
                raise Avvis("beta utenfor")
            risiko = f"{slag} has a standard deviation of {_p(si)} and a correlation of {_t(rho, 2)} with the market portfolio, which has a standard deviation of {_p(sm)}."
            steg = [("beta", f"{RHO}{SI}/{SM} = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. The minus sign follows along.")]
            bk = f"β = {_t(rho, 2)} × {_p(si)}/{_p(sm)} = {_t(b)}. "
        else:
            kov = b * sm ** 2
            _krev(4, kov)
            risiko = f"The covariance between a fund and the market portfolio is {_t(kov, 4)}. The market portfolio has a standard deviation of {_p(sm)}."
            slag = "The fund"
            steg = [("beta", f"{KOV}/{SM2} = {_t(kov, 4)}/{_t(sm)}<sup>2</sup> = {_t(kov, 4)}/{_t(sm ** 2, 4)} = {_t(b)}.")]
            bk = f"β = {_t(kov, 4)}/{_t(sm)}<sup>2</sup> = {_t(b)}. "
        sml = ("the SML", f"{_p(f)} + ({_t(b, 3)}) × ({_p(em)} − {_p(f)}) = {_p(f)} − {_p(-b * mp)} = <b>{_p(E)}</b>.")
        feller = [(f - b * mp, F_FORTEGN)] + [(f + b * em, feller_E[1][1])] + feller_E[3:]
        feller.append((b * mp, feller_E[2][1]))
        if form == "kor":
            feller.append((f - si / sm * mp if f - si / sm * mp > -0.2 else None, "You left out the size of the correlation and kept only its sign."))
        feller = [(x, t) for x, t in feller if x is not None]
        q = f"<p>The CAPM holds. {risiko} {marked}</p><p>What is the expected return on {'this asset' if form != 'kov' else 'the fund'}?</p>"
        kort = f"<p><b>{_p(E)}.</b> {bk}SML: {_p(f)} + ({_t(b)}) × {_p(mp)} = {_p(E)}. It is below the risk-free rate because the asset works as insurance.</p>"
        full = _full(HVA_NEG, steg + [sml, ("why less than risk-free", "The asset has a standard deviation of its own, so alone it is risky. In a portfolio it reduces risk. That is what investors pay "
                                                                       "for with a low return.")],
                     f"An asset with a beta of 0 gives {_p(f)}. The market with a beta of 1 gives {_p(em)}. A beta to the left of zero must give less than {_p(f)}. It does.",
                     "negative beta: a negative risk premium and a return below the risk-free rate.")
        return sporsmal(q, _prosent(r, E, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "kurs":
        P1 = r.choice([40, 50, 60, 75, 80, 90, 100, 120, 150, 200])
        P0 = P1 / (1 + E)
        q = (f"<p>The CAPM holds. {slag} is expected to be worth {_m(P1, v)} per share in one year. It pays nothing before that and has a beta of {_t(b, 2)}. {marked}</p>"
             "<p>What is a share worth today?</p>")
        feller = [(P1 / (1 + f - b * mp), F_FORTEGN), (P1 / (1 + f), "You discounted with the risk-free rate. This asset reduces risk, so investors accept even less and pay more."),
                  (P1 / (1 + em), "You discounted with the market's return. The asset has a beta of its own."), (P1 / (1 - b * mp), "Your discount rate has the wrong sign and no risk-free rate."),
                  (P1, "This is the value in one year. The expected return is low, but it is not zero."),
                  (P1 / (1 + b * mp), "You discounted with the risk premium only. The risk-free rate is missing.")]
        kort = f"<p><b>{penger(P0, 2, v)}.</b> E(r) = {_p(f)} + ({_t(b)}) × {_p(mp)} = {_p(E)}. The price is {_b(P1)}/{_t(1 + E, 5)}. A low discount rate gives a high price.</p>"
        full = _full(HVA_NEG, [("the discount rate", sml[1]), ("the price", f"{_b(P1)}/{_t(1 + E, 5)} = <b>{penger(P0, 2, v)}</b>.")],
                     f"A risk-free claim on the same amount would cost {_b(P1)}/{_t(1 + f, 4)} = {tall(P1 / (1 + f), 2)}. Investors pay more than that for this asset, because it also protects them.",
                     "negative beta, low discount rate, high price today.")
        return sporsmal(q, _alt(r, P0, lambda x: penger(x, 2, v), feller), kort, full, tall=tallsvar(enhet=v, rel=0.002))

    if form == "sikring":
        maal = r.choice([0.0, 0.25, 0.4, 0.5, 0.6])
        w = (1 - maal) / (1 - b)
        if maal == 0.0 and b > -0.2:
            raise Avvis("for svak sikring")
        _krevp(1, w)
        if not 0.1 <= w <= 0.92:
            raise Avvis("andelen")
        Ep = f + maal * mp
        q = (f"<p>All your money is in the market portfolio. {slag} has a beta of {_t(b, 2)}. You want to sell part of the market and buy this asset, so that the beta of your portfolio "
             f"becomes {_t(maal, 2)}.</p><p>What share of your money goes into the asset with the negative beta?</p>")
        feller = [(1 - w, "This is the share that stays in the market. The question asks for the other part."),
                  ((1 - maal) if maal else None, "This is the share if the asset had a beta of 0. Its negative beta does part of the job, so you need less."),
                  ((1 - maal) / (-b) if (1 - maal) / (-b) < 9 else None, "You forgot that the market part shrinks at the same time. Moving money changes both parts."),
                  ((1 - maal) / (1 + b), "You lost the minus sign of the beta. The gap between the two betas is more than 1."), (-b / (1 - b) if maal else None, "This leaves the market with a weight that does not reach the beta you want.")]
        feller = [(x, t) for x, t in feller if x is not None]
        kort = f"<p><b>{_p(w)}.</b> w × ({_t(b)}) + (1 − w) × 1 = {_t(maal)}. So 1 − {_t(1 - b)}w = {_t(maal)} and w = {_t(1 - maal)}/{_t(1 - b)} = {_t(w)}.</p>"
        full = _full(HVA_NEG, [("write the portfolio beta", f"With a share w in the asset: β<sub>P</sub> = w × ({_t(b)}) + (1 − w) × 1."),
                               ("collect", f"Moving all of your money would take beta from 1 to {_t(b)}, a fall of {_t(1 - b)}. Moving a share w lowers it by {_t(1 - b)}w."),
                               ("solve", f"You want to go from 1 to {_t(maal)}, a fall of {_t(1 - maal)}. w = {_t(1 - maal)}/{_t(1 - b)} = <b>{_p(w)}</b>.")],
                     f"{_t(w)} × ({_t(b)}) + {_t(1 - w)} × 1 = {_t(maal)}." + (" A beta of 0 means no market risk, so the CAPM gives you just the risk-free rate." if maal == 0 else ""),
                     "the fall in beta you want, divided by the gap between the two betas.")
        return sporsmal(q, _prosent(r, w, feller), kort, full, tall=tallsvar(**PROSENT))

    if form == "alfa":
        a = r.choice([-1, 1]) * r.randrange(4, 14) / 1000
        Ef = E + a
        _krevp(2, Ef)
        if not 0.003 <= Ef < f - 0.002:
            raise Avvis("forventet avkastning")

        def dom(x):
            return f"{_p(x, max(2, _des(a * 100, 3)))}: " + ("underpriced, buy" if x > 0 else "overpriced, sell")
        q = (f"<p>{slag} has a beta of {_t(b, 2)}. Analysts expect a return of {_p(Ef)} over the next year. {marked}</p>"
             "<p>What is its alpha according to the CAPM?</p>")
        feller = [(Ef - f, "You compared with the risk-free rate. An asset that reduces risk may give less than that and still be a good buy."),
                  (Ef - (f - b * mp), F_FORTEGN), (-a, "You subtracted in the wrong order. Alpha is what you expect minus what you demand."),
                  (Ef - em, "You compared with the market. The yardstick is the SML at the asset's own beta."), (Ef - b * mp, "Your required return lacks the risk-free rate.")]
        kort = f"<p><b>{dom(a).split(':')[0]}.</b> Required: {_p(f)} + ({_t(b)}) × {_p(mp)} = {_p(E)}. Alpha = {_p(Ef)} − {_p(E)} = {_p(a)}, so it is {'underpriced' if a > 0 else 'overpriced'}.</p>"
        full = _full(HVA_NEG, [("the required return", sml[1]), ("alpha", f"{_p(Ef)} − {_p(E)} = <b>{_p(a)}</b>."),
                               ("conclude", "You get more than you demand for this beta: buy." if a > 0 else "You get less than you demand for this beta: sell.")],
                     f"The expected return is below the risk-free rate in any case. That alone says nothing. What counts is {_p(E)}, the return that fits a beta of {_t(b)}.",
                     "judge every asset against the SML at its own beta, also to the left of zero.")
        return sporsmal(q, _alt(r, a, dom, feller, fast=1, avst=0.0015), kort, full, tall=tallsvar(**PROSENT))

    if form == "null":
        maal = r.choice([0.0, 0.01, 0.015])
        b0 = (maal - f) / mp
        _krev(3, b0)
        if not -0.95 <= b0 <= -0.15 or maal >= f - 0.004:
            raise Avvis("beta")
        q = (f"<p>The CAPM holds. {marked} Investors hold an asset with an expected return of only {_p(maal)}.</p>".replace("only 0%", "0%")
             + "<p>Which beta explains that?</p>")
        feller = [(-b0, "This beta gives a return above the risk-free rate. The asset gives less, so beta must be negative."),
                  (maal / em, "You divided the two returns. The risk-free rate has to come out of both first."),
                  ((maal - f) / em, "You divided by the whole return on the market. Use the premium."), (-1.0, "That beta would give the risk-free rate minus the whole market premium. That is too low."),
                  (maal / mp if maal else None, "You forgot to take out the risk-free rate from the asset's return."), (0.0 if maal else None, "A beta of 0 gives the risk-free rate, not a return below it.")]
        feller = [(x, t) for x, t in feller if x is not None]
        kort = f"<p><b>{_t(b0)}.</b> Solve the SML for beta: ({_p(maal)} − {_p(f)})/({_p(em)} − {_p(f)}) = {_p(maal - f)}/{_p(mp)} = {_t(b0)}.</p>"
        full = _full(HVA_NEG, [("the asset's risk premium", f"{_p(maal)} − {_p(f)} = {_p(maal - f)}. It is negative."), ("the market's risk premium", f"{_p(em)} − {_p(f)} = {_p(mp)}."),
                               ("beta", f"{_p(maal - f)}/{_p(mp)} = <b>{_t(b0)}</b>.")],
                     f"{_p(f)} + ({_t(b0)}) × {_p(mp)} = {_p(maal)}. Investors accept this because the asset pays off when the rest of the portfolio falls.",
                     "a return below the risk-free rate means a negative beta.")
        return sporsmal(q, _tallene(r, b0, feller), kort, full, tall=tallsvar(rel=0.002, abs=0.0011))

    # neste: forventet kurs om ett år
    P0 = r.choice([40, 50, 60, 80, 100, 120, 150, 200, 250])
    D1 = P0 * r.choice([0.02, 0.03, 0.04, 0.05])
    _krev(1, D1)
    P1 = P0 * (1 + E) - D1
    _krev(3, P1)
    q = (f"<p>The CAPM holds. A share in {X} costs {_m(P0, v)} and pays a dividend of {_m(D1, v)} in one year. It tends to rise when the market falls and has a beta of {_t(b, 2)}. {marked}</p>"
         "<p>What is the expected share price in one year, right after the dividend?</p>")
    feller = [(P0 * (1 + f - b * mp) - D1, F_FORTEGN), (P0 * (1 + E), "The dividend is still in there. Whoever buys the share in one year does not get it."),
              (P0 * (1 + E) + D1, "You added the dividend. The return covers price and dividend together."), (P0 * (1 + b * mp) - D1, "Your return is only the risk premium. The risk-free rate is missing."),
              (P0 * (1 + em) - D1, "You let the share earn the market's return. Its beta is far from 1.")]
    kort = f"<p><b>{_m(P1, v)}.</b> E(r) = {_p(f)} + ({_t(b)}) × {_p(mp)} = {_p(E)}. Then {_b(P0)} × {_t(1 + E, 5)} − {_b(D1)} = {_b(P1)}.</p>"
    full = _full(HVA_NEG, [("the expected return", sml[1]), ("grow the price", f"{_b(P0)} × (1 + {_p(E)}) = {_b(P0 * (1 + E))}. This is price plus dividend."),
                           ("take out the dividend", f"{_b(P0 * (1 + E))} − {_b(D1)} = <b>{_m(P1, v)}</b>.")],
                 f"({_b(P1)} − {_b(P0)} + {_b(D1)})/{_b(P0)} = {_p(E)}. " + ("The price is expected to fall and that is fine: the dividend gives more than the return investors demand." if P1 < P0 else
                                                                                "The rest of the low return comes from the price."),
                 "same recipe as for any share. Keep the sign of beta.")
    return sporsmal(q, _alt(r, P1, _pengevis(v, P1), feller, fast=2), kort, full, tall=tallsvar(enhet=v, rel=0.002))


# ---------------------------------------------------------------------------
# Verbale spørsmål: det eksamen ber deg forklare med to eller tre setninger
# ---------------------------------------------------------------------------
def _st(id, q, riktig, feller, kort, full, hjelp):
    statisk(id, tema="capm", q=f"<p>{q}</p>", alternativer=[R(riktig)] + [F(a, b) for a, b in feller],
            kort=f"<p>{kort}</p>", full="".join(f"<p>{x}</p>" for x in full), hjelp=hjelp3(*hjelp))


# ------------------------------------------------ bare systematisk risiko prises
_st("capm-systematisk-s01",
    "A small drug firm has one product in testing. Its share has a standard deviation of 60% and a beta of 0.8. The market portfolio has a standard deviation of 18%. "
    "According to the CAPM, must the share have a higher expected return than the market because it is so risky?",
    "No. Most of its risk disappears in a portfolio, so nobody pays for it.",
    [("Yes. Investors dislike risk and this share has far more risk than the market portfolio.",
      "Investors dislike the risk that stays in their portfolio. The test result of one firm hardly moves a portfolio with many shares."),
     ("Yes, but only until the test result is known. After that the risk is gone.",
      "The timing does not matter. Risk that can be spread away is never paid for in the CAPM."),
     ("No. A beta below 1 means that the share has less total risk than the market portfolio.",
      "Beta measures only the risk that follows the market. The total risk of this share is clearly higher than the market's.")],
    "<b>No.</b> Expected return follows beta. A beta of 0.8 gives a lower expected return than the market. The rest of the risk is about one product and can be spread away.",
    ["Split the risk of a share in two. One part comes from things that hit all firms: interest rates, oil prices, recessions. This part is called systematic risk. The other part comes from "
     "things that hit only this firm: a test result, a strike, a new boss. This part is firm-specific.",
     "Own hundreds of shares and the firm-specific parts cancel out. One firm gets good news on the day another gets bad news. The systematic part stays, because it hits all of them at once.",
     "Now think about the price. An investor with many shares does not feel the drug firm's test result. She is happy to buy the share without extra return for it. An investor who owns only this "
     "share would like to be paid for it. But he is outbid. So the price only pays for beta.",
     "<b>An example.</b> With a risk-free rate of 3% and a market premium of 5%, the share should give 3% + 0.8 × 5% = 7%. The market gives 8%. The share with the high standard deviation gives less.",
     "<b>Remember:</b> high volatility is not high beta."],
    ("The question is about which part of a share's risk investors are paid for.",
     "In the CAPM the expected return depends on beta only. Beta measures the risk that follows the market. A standard deviation measures all risk.",
     "<p>Ask first: does this risk disappear when the share is one of many in a portfolio?</p><p>If it does, investors do not demand extra return for it.</p><p>Then compare the share's beta with 1, "
     "the beta of the market.</p>"))

_st("capm-systematisk-s02",
    "You own shares in many different firms. Which of these news items is about risk that you cannot spread away?",
    "The central bank raises the interest rate more than expected.",
    [("The founder of a large listed firm resigns without any warning.",
      "This hits one firm. In a portfolio of many shares it almost disappears."),
     ("A car maker must recall a popular model because of a fault in the brakes.",
      "This is about one product from one firm. Its competitors may even gain from it."),
     ("A mining firm finds much less copper in a new field than it had hoped for.",
      "The size of one find concerns one firm. A change in the world price of copper would be another matter.")],
    "<b>The interest rate.</b> It changes the value of nearly all shares at the same time. The other three hit one firm each. Such news cancels out in a large portfolio.",
    ["Systematic risk hits the whole market. You cannot escape it by owning more shares, because they all move together. Firm-specific risk hits one firm or a few. With many shares the good and the "
     "bad surprises cancel out.",
     "The test is simple. Ask how many firms the news touches. A higher interest rate makes loans more expensive for everybody and lowers the value of all future money. Nearly every share falls.",
     "A boss who quits, a fault in a product and a poor find matter a lot for the owners of that one firm. In a portfolio with a hundred shares each of them is about one hundredth of your money.",
     "This is also why only the first kind gives a higher expected return. Investors cannot avoid it, so they must be paid to carry it.",
     "<b>Remember:</b> news about one firm is firm-specific. News that touches all firms is systematic."],
    ("The question is about the difference between systematic risk and firm-specific risk.",
     "Systematic risk comes from events that move most shares at the same time. It stays in every portfolio. Firm-specific risk disappears when you own many shares.",
     "<p>Go through the news one by one. Ask how many firms each of them touches.</p><p>If it is one firm, the effect on a large portfolio is tiny.</p><p>Look for the event that moves almost all shares "
     "in the same direction.</p>"))

_st("capm-systematisk-s03",
    "Two listed firms with the same beta merge. The two businesses go on as before and no costs are saved. The merged firm has a lower standard deviation than each of the two had alone. What happens to "
    "the expected return that investors demand?",
    "It does not change, because beta does not change.",
    [("It falls, because the merged firm has less total risk than before.",
      "Investors could own both shares before the merger. They had already spread this risk away and were not paid for it."),
     ("It falls for investors with high risk aversion, but not for the others.",
      "The required return of a share is the same for everybody. Risk aversion only decides how much of the market an investor holds."),
     ("It rises, because investors can no longer choose between two shares.",
      "In the CAPM investors own both firms in any case, through the market portfolio. The merger does not change what they own.")],
    "<b>No change.</b> The merged firm's beta is the average of two equal betas. The risk that disappeared was firm-specific. Investors had already spread it away themselves, for free.",
    ["A merger can be a good idea when it saves costs or creates new business. This one does neither. It only mixes two firms, so that their surprises partly cancel out.",
     "Look at beta. The merged firm is a portfolio of the two old firms. The beta of a portfolio is the weighted average of the betas. Both are equal, so the average is the same number. The SML then gives the "
     "same required return as before.",
     "Look at the standard deviation. It falls, because firm-specific surprises cancel out. But an investor who owned both shares had the same benefit already. Nobody pays for something they can do themselves "
     "at no cost.",
     "So the value of the merged firm is just the sum of the two values. Diversification inside a firm creates no value for investors who can diversify on their own.",
     "<b>Remember:</b> spreading risk lowers σ, not beta. The required return follows beta."],
    ("The question is about what a merger does to total risk and to market risk.",
     "The beta of a combined firm is the value-weighted average of the two betas. The SML uses beta and nothing else about the firm.",
     "<p>Find out what happens to beta when two equal betas are mixed.</p><p>Then ask who gains from the lower standard deviation. Could investors have got the same effect without the merger?</p>"))

_st("capm-systematisk-s04",
    "An investor puts all her money into one share. It has a beta of 1 and a standard deviation of 45%. The market portfolio has a standard deviation of 18%. The CAPM holds. What is the expected return on her "
    "share?",
    "The same as on the market portfolio.",
    [("Higher than on the market portfolio, because she carries much more risk.",
      "She does carry more risk, but by her own choice. The price is set by investors who spread their money and do not carry it."),
     ("Lower than on the market portfolio, because her portfolio is not efficient.",
      "Her portfolio is a poor choice, but the share does not know who owns it. Its expected return follows from its beta."),
     ("It depends on how many other investors also hold just this one share.",
      "In the CAPM nobody else does. All investors hold the market portfolio, so they set the price.")],
    "<b>The same.</b> With a beta of 1 the SML gives the market's expected return. The extra standard deviation is firm-specific and gives her nothing. She could have the same expected return with much less risk.",
    ["The SML has only one thing about the share in it: beta. A beta of 1 gives r<sub>f</sub> + 1 × [E(r<sub>M</sub>) − r<sub>f</sub>] = E(r<sub>M</sub>).",
     "Her standard deviation is two and a half times that of the market. The difference is firm-specific risk. It is real for her, because she has put everything in one place. It is not real for the investors who set the "
     "price, because they hold the share together with all the others.",
     "This is the most useful lesson of the CAPM for a saver. Risk you could have spread away gives no reward. She gets the return of the market with far more risk than the market.",
     "She should sell the share and buy the market portfolio. Same expected return, much lower standard deviation. Or she could borrow and buy more of the market until she has the same risk as now. Then she would get a much "
     "higher expected return.",
     "<b>Remember:</b> you are paid for beta, not for putting all your eggs in one basket."],
    ("The question is about an investor who has not spread her risk. Does the market pay her for that?",
     "E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. The standard deviation of the share is not in the formula.",
     "<p>Put the beta into the SML and see which return comes out.</p><p>Then ask who decides the price of the share: the investor with one share or the investors with many?</p>"))

_st("capm-systematisk-s05",
    "A fund spreads its money evenly over more and more shares. All of them have a beta of 1 and their firm-specific surprises have nothing to do with each other. What happens to the standard deviation of the fund?",
    "It falls towards the standard deviation of the market portfolio.",
    [("It falls towards zero, because the risks of the shares cancel out.",
      "Only the firm-specific parts cancel out. All the shares follow the market, so that part stays in full."),
     ("It does not change, because the beta of the fund is 1 all the time.",
      "Beta does not change, but the standard deviation also contains firm-specific risk. That part gets smaller and smaller."),
     ("It falls below the standard deviation of the market portfolio when there are enough shares.",
      "A beta of 1 means that the fund moves as much with the market as the market itself. It cannot have less risk than that.")],
    "<b>Towards the market's.</b> Total risk has two parts. The firm-specific part disappears when the number of shares grows. The market part, β<sup>2</sup>σ<sub>M</sub><sup>2</sup>, stays. With a beta of 1 it is the market's "
    "own variance.",
    ["The variance of any share or portfolio is β<sup>2</sup>σ<sub>M</sub><sup>2</sup> plus firm-specific variance. For the fund, beta is the average of the betas. They are all 1, so it stays at 1.",
     "The firm-specific part of the fund is an average of many surprises that have nothing to do with each other. The more there are, the more they cancel out. With enough shares almost nothing is left.",
     "What remains is 1 × σ<sub>M</sub>. That is the floor. No matter how many shares the fund buys, it cannot come below it as long as beta is 1.",
     "To come lower it must change its beta: buy shares with a low beta or keep some money risk-free. In both cases the expected return falls too.",
     "<b>Remember:</b> spreading money removes firm-specific risk. It never removes market risk."],
    ("The question is about what is left when a portfolio becomes large.",
     "Total variance = β<sup>2</sup>σ<sub>M</sub><sup>2</sup> + firm-specific variance. Only the last part shrinks when the number of shares grows.",
     "<p>Find the beta of the fund first. It is the average of the betas of the shares.</p><p>Then see what is left of the variance when the firm-specific part is gone.</p>"))


# ------------------------------------------------ SML mot CML
_st("capm-smlcml-s01",
    "The security market line (SML) and the capital market line (CML) both start at the risk-free rate and go through the market portfolio. What is the main difference?",
    "The SML has beta on the horizontal axis. The CML has the standard deviation.",
    [("The SML has the standard deviation on the horizontal axis. The CML has beta.",
      "You swapped them. The SML is the picture of the CAPM formula and that formula has beta in it."),
     ("The SML is for single shares only. The CML is for all portfolios, efficient or not.",
      "The SML holds for every asset and every portfolio. It is the CML that is limited: only efficient portfolios lie on it."),
     ("The SML shows what investors expect. The CML shows what they actually get afterwards.",
      "Both lines are about expected returns. They differ in the way they measure risk.")],
    "<b>The axis.</b> The SML measures market risk with beta and holds for all assets. The CML measures total risk with the standard deviation and holds for efficient portfolios only.",
    ["Both lines have expected return on the vertical axis. The difference is how they measure risk.",
     "The SML is E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. It takes any asset: a share, a bond, a fund. All of them lie on the line when the CAPM holds.",
     "The CML is E(r) = r<sub>f</sub> + [E(r<sub>M</sub>) − r<sub>f</sub>]/σ<sub>M</sub> × σ. It shows the mixes of the market portfolio and the risk-free asset. These are the efficient portfolios. They have no firm-specific "
     "risk, so their standard deviation is all market risk.",
     "A single share has firm-specific risk that gives no return. So it lies on the SML but to the right of the CML.",
     "<b>Remember:</b> use the SML to price an asset. Use the CML to find the best mix of return and total risk."],
    ("The question is about two lines that look alike but are used for different things.",
     "SML: expected return against the risk that follows the market. CML: expected return against total risk.",
     "<p>Write down the formula behind each line. Which measure of risk is in it?</p><p>Then ask which assets lie on each line when the CAPM holds.</p>"))

_st("capm-smlcml-s02",
    "The CAPM holds. You know the risk-free rate, the expected return and the standard deviation of the market portfolio. You also know the standard deviation of one share, but not its beta. What can the CML tell "
    "you about the expected return on the share?",
    "Only an upper limit. The share cannot lie above the line.",
    [("Exactly what it is. You put the standard deviation of the share into the line.",
      "That works for an efficient portfolio. A single share has firm-specific risk that gives no return, so it lies below the line."),
     ("Only a lower limit. The share cannot lie below the line, because it also has firm-specific risk.",
      "It is the other way round. Nobody is paid for firm-specific risk, so a share with such risk gives less than the line shows."),
     ("That the share is overpriced if its expected return is below the line.",
      "Single shares lie below the line also when the price is right. To find mispricing you need beta and the SML.")],
    "<b>An upper limit.</b> The CML prices efficient portfolios. A share lies on it only if it is perfectly correlated with the market. In all other cases it lies below.",
    ["The CML is made of the market portfolio and the risk-free asset. The market has the highest Sharpe ratio of all, so the line shows the best return you can get for each level of total risk.",
     "A share has some risk that does not follow the market. It is included in the standard deviation, but nobody pays for it. So the share gives less than an efficient portfolio with the same standard deviation.",
     "How much less? The SML gives E(r<sub>i</sub>) − r<sub>f</sub> = β<sub>i</sub> × premium and β<sub>i</sub> = ρ<sub>i,M</sub>σ<sub>i</sub>/σ<sub>M</sub>. Put this together and the share gets the fraction ρ<sub>i,M</sub> of the premium that the CML shows. With a "
     "correlation of 0.5 it gets half.",
     "Without the correlation you cannot say more than this: the expected return is not above the line. So the CML cannot tell you whether a share is over- or underpriced. For that you need its beta and the SML. This has been an exam question.",
     "<b>Remember:</b> the CML is a ceiling for single shares, not a price list."],
    ("The question is about what you can and cannot say about a single share from its total risk.",
     "The CML goes through the risk-free asset and the market portfolio. The market has the highest Sharpe ratio of all assets.",
     "<p>Which portfolios lie on the CML? Is a single share one of them?</p><p>Then ask what it would mean for the market portfolio if a share were above the line.</p>"))

_st("capm-smlcml-s03",
    "The market risk premium is 6% and the market portfolio has a standard deviation of 20%. What are the slopes of the two lines?",
    "The SML has a slope of 6%. The CML has a slope of 0.3.",
    [("The SML has a slope of 0.3. The CML has a slope of 6%.",
      "You swapped them. The SML has beta on the axis, so one step to the right is a whole unit of beta."),
     ("Both have a slope of 0.3, because both go through the market portfolio.",
      "They go through the same portfolio but the horizontal axes are different. The market lies at a beta of 1 on one of them and at its standard deviation on the other."),
     ("Both have a slope of 6%, because both start at the risk-free rate.",
      "Same start and same height, but the distance along the horizontal axis is not the same.")],
    "<b>6% and 0.3.</b> From the risk-free asset to the market you go up 6%. On the SML you go 1 to the right, a beta of 1. On the CML you go 0.20 to the right. 0.06/0.20 = 0.3.",
    ["A slope is how far up you go for each step to the right. Both lines go from the risk-free asset to the market portfolio. The climb is the same: the market risk premium.",
     "<b>SML.</b> The risk-free asset has a beta of 0 and the market has a beta of 1. The step to the right is 1. So the slope is the market risk premium itself. Every extra unit of beta gives 6% more in expected return.",
     "<b>CML.</b> The risk-free asset has a standard deviation of 0 and the market has 20%. The slope is 0.06/0.20 = 0.3. This is the Sharpe ratio of the market. Every extra percentage point of standard deviation gives 0.3 "
     "percentage points more in expected return.",
     "<b>Check.</b> An efficient portfolio with a beta of 0.5 has a standard deviation of 10%. The SML gives a premium of 0.5 × 6% = 3%. The CML gives 0.3 × 10% = 3%. The lines agree.",
     "<b>Remember:</b> the slope of the SML is the market risk premium. The slope of the CML is the market's Sharpe ratio."],
    ("The question is about how steep the two lines are.",
     "Slope = how far up divided by how far to the right. Both lines go from the risk-free asset to the market portfolio.",
     "<p>Find the climb. It is the same for both lines.</p><p>Find the step to the right on each axis: from the risk measure of the risk-free asset to the risk measure of the market.</p><p>Divide.</p>"))

_st("capm-smlcml-s04",
    "The CAPM holds. A portfolio lies on the CML. Where does it lie compared with the SML?",
    "On the SML as well.",
    [("Above the SML, because it is an efficient portfolio.",
      "Efficient means the highest return for its total risk. It is still paid for its beta like everything else."),
     ("Below the SML, because it has no firm-specific risk.",
      "Firm-specific risk plays no role on the SML. The line pays for beta only."),
     ("You cannot tell without knowing its beta.",
      "You do not need the number. When the CAPM holds, no asset or portfolio lies off the SML, whatever its beta is.")],
    "<b>On both.</b> When the CAPM holds, everything lies on the SML. Efficient portfolios also lie on the CML. Single shares lie on the SML but below the CML.",
    ["Start with the SML. The CAPM says that every asset has the return r<sub>f</sub> + β[E(r<sub>M</sub>) − r<sub>f</sub>]. Mix assets into a portfolio and both the return and the beta are weighted averages. So every portfolio "
     "lies on the line too.",
     "The CML is stricter. Only portfolios without firm-specific risk are on it: mixes of the market portfolio and the risk-free asset.",
     "Take a mix with a share y in the market. Its beta is y and its standard deviation is yσ<sub>M</sub>. The SML gives a premium of y times the market's. The CML gives the market's Sharpe ratio times yσ<sub>M</sub>, which is also "
     "y times the market's premium. Same answer.",
     "So the picture is this. Everybody is on the SML. The efficient ones are on both.",
     "<b>Remember:</b> on the CML means on the SML. The other way round is not true."],
    ("The question is about which portfolios lie on which line.",
     "The SML holds for all assets and portfolios when the CAPM holds. The CML holds for mixes of the market portfolio and the risk-free asset.",
     "<p>Ask what the CAPM says about the return on any asset, given its beta.</p><p>Does it make an exception for efficient portfolios?</p>"))

_st("capm-smlcml-s05",
    "You are told the true expected returns and standard deviations. A fund has a higher Sharpe ratio than the market portfolio. What does that tell you?",
    "The CAPM does not hold. The market is not the best risky portfolio.",
    [("The fund has a beta above 1, so it must give more than the market portfolio.",
      "A high beta gives a higher expected return. It does not give a higher Sharpe ratio."),
     ("The fund lies on the SML but above the CML. That is what good funds do.",
      "In the CAPM nothing lies above the CML, because the market portfolio is the best mix of all risky assets."),
     ("The fund has less firm-specific risk than the market portfolio.",
      "It cannot have. The market portfolio holds everything, so there is no firm-specific risk left to remove.")],
    "<b>The CAPM fails.</b> If a fund has a better Sharpe ratio, all investors would want the fund and not the market. Then the market would not be the portfolio everybody holds.",
    ["In the CAPM all investors look for the risky portfolio with the highest Sharpe ratio. They agree on the numbers, so they all find the same one. Since all shares must be owned by somebody, that portfolio is the market.",
     "Turn this around. If another portfolio has a higher Sharpe ratio, the market is not the best. Then investors should not hold it. The whole argument falls.",
     "This is a quick test on the exam. You get expected returns, standard deviations and the risk-free rate. Compute the Sharpe ratio of each asset and compare it with the market's. If one is higher, the numbers are not possible within the CAPM.",
     "<b>Be careful with history.</b> A fund can have a higher Sharpe ratio than the market over some years by luck. The rule is about expected values.",
     "<b>Remember:</b> in the CAPM no asset has a higher Sharpe ratio than the market."],
    ("The question is about the special role of the market portfolio in the CAPM.",
     "All investors choose the risky portfolio with the highest Sharpe ratio. In the CAPM this portfolio is the market portfolio.",
     "<p>Ask what investors would do if they saw a fund with a better Sharpe ratio.</p><p>Would they still hold the market portfolio? What does that mean for the model?</p>"))


# ------------------------------------------------ hva som skjer med en feilpriset aksje
_st("capm-underpriset-s01",
    "A share lies above the SML at today's price. More and more investors discover this. What happens?",
    "They buy, the price rises today and the expected return falls.",
    [("They buy, the price rises today and the expected return rises too.",
      "The expected money later is the same. If you pay more for it today, your return from now on is lower."),
     ("They sell, because the share gives more than its beta says it should.",
      "More return than you demand is good for a buyer. The share is cheap, not expensive."),
     ("They wait, because the share's beta will rise until it fits the return.",
      "Beta comes from how the share moves with the market. It is the price that adjusts.")],
    "<b>Price up, return down.</b> The share gives more than its beta demands, so it is a good buy. Buying pushes the price up. The same future money divided by a higher price gives a lower return, until alpha is zero.",
    ["Above the SML means a positive alpha. The share gives more than investors demand for its market risk. The only way this can happen is that today's price is too low.",
     "Everybody wants to buy a cheap share. The buying pushes the price up. The expected price and dividend next year are the same as before, so each step up in today's price makes the return lower.",
     "It stops when the share lies on the SML. Then the expected return is just what beta demands and nobody has a reason to buy more.",
     "<b>An example.</b> The expected price next year is 110 with no dividend. The SML demands 8%. At a price of 100 the share gives 10%, an alpha of 2%. The fair price is 110/1.08 = 101.85. At that price the return is 8%.",
     "<b>Remember:</b> alpha disappears through the price. The line does not move and beta does not move."],
    ("The question is about how a wrong price is corrected.",
     "Return = future money divided by today's price, minus 1. Above the SML means more expected return than beta demands.",
     "<p>Is a share above the line cheap or expensive?</p><p>What do investors do with such a share and what does that do to its price?</p><p>The future money is the same. What does the new price do to the return?</p>"))

_st("capm-underpriset-s02",
    "A share has a negative alpha. Investors discover it. What happens to today's price and to the expected return from then on?",
    "The price falls and the expected return rises.",
    [("The price rises and the expected return rises.",
      "Nobody pays more for a share that already gives too little. A higher price would make the return even lower."),
     ("The price falls and the expected return falls.",
      "The first half is right. But the future money is the same, so a buyer at the new price earns more, not less."),
     ("The price stays and the SML moves down to the share.",
      "One share does not change the risk-free rate or the market's premium. The line stays where it is.")],
    "<b>Price down, return up.</b> A negative alpha means that the share gives less than its beta demands. Investors sell. At the lower price the same future money gives a higher return, until alpha is zero.",
    ["A negative alpha means that the share lies below the SML. At today's price it gives less than investors demand for its market risk. The price is too high.",
     "Investors sell the share. Some even sell it short. The price falls. The expected price and dividend next year are unchanged, so the return for a buyer at the new price is higher.",
     "Those who owned the share before the fall lose money. Those who buy after the fall get a fair return. This is why it matters so much whether you talk about the return up to now or the return from now on.",
     "<b>An example.</b> The expected price next year is 105 with no dividend. The SML demands 9%. At 100 the share gives only 5%, an alpha of −4%. The fair price is 105/1.09 = 96.33. At that price a buyer gets 9%.",
     "<b>Remember:</b> price and expected return move in opposite directions when the future money is fixed."],
    ("The question is about how an overpriced share gets back to the SML.",
     "Return = future money divided by today's price, minus 1. Below the SML means less expected return than beta demands.",
     "<p>Would you buy or sell a share that gives less than you demand?</p><p>What does that do to the price today?</p><p>Then find the return for somebody who buys at the new price.</p>"))

_st("capm-underpriset-s03",
    "A share has had a positive alpha for many years. You are sure that it is not just luck. How can you read this?",
    "The share was too cheap or the CAPM leaves out a risk that investors are paid for.",
    [("The share was too cheap or it had a much higher beta than the average share.",
      "Beta is already in the calculation. A high beta gives a high required return, not a positive alpha."),
     ("The share was too cheap or it had a lot of firm-specific risk that investors were paid for.",
      "That is not a reading within the CAPM. Firm-specific risk can be spread away, so nobody is paid for it."),
     ("The share was too cheap or the market as a whole had many good years.",
      "Good years for the market are already in the calculation. They lift the return that beta demands as well.")],
    "<b>Two readings.</b> The price was wrong, or the model is wrong. Alpha is measured against the CAPM. If investors care about more than one kind of risk, the CAPM demands too little and the share looks better than it is.",
    ["Alpha is the difference between what you got and what the CAPM says you should have got. If the difference is not luck, one of the two must be wrong.",
     "<b>First reading: the price.</b> The model is right and the share was underpriced. Clever investors could have earned extra return without extra risk. This goes against the idea of an efficient market.",
     "<b>Second reading: the model.</b> Prices were right all the time, but the CAPM does not see all the risk. Say that investors also dislike shares that fall in a recession. Such shares must give more than beta says. In the CAPM this shows up as "
     "alpha, although it is a fair payment for risk.",
     "You cannot tell the two apart from the numbers alone. Every test of prices is also a test of the model you use to measure them. This is a favourite point when the exam asks what alpha means.",
     "<b>Remember:</b> an alpha is only as good as the model behind it."],
    ("The question is about what a positive alpha does and does not prove.",
     "Alpha = return − [r<sub>f</sub> + β<sub>i</sub>(E(r<sub>M</sub>) − r<sub>f</sub>)]. It has two ingredients: a return and a model.",
     "<p>Alpha is a difference. Which two things can be wrong when it is not zero?</p><p>Check each explanation: is it already inside the bracket? Then it cannot explain alpha.</p>"))

_st("capm-underpriset-s04",
    "Two shares lie exactly on the SML. One has an expected return of 14%, the other 8%. Which of them is the better buy?",
    "Neither. Both give what their market risk demands.",
    [("The one with 14%, because it gives the highest return.",
      "It also has the highest beta. The extra return is just the payment for more market risk."),
     ("The one with 8%, because it has the lowest risk.",
      "It has less market risk and gives less return for that reason. There is no gift in it."),
     ("The first for brave investors and the second for careful investors.",
      "In the CAPM both investors hold the same mix of shares. The careful one keeps more money risk-free.")],
    "<b>Neither.</b> On the SML alpha is zero. The difference in expected return is a fair price for the difference in beta. A good buy is a share above the line, not a share high up on it.",
    ["It is tempting to pick the share with the highest expected return. But the SML says that you can have any expected return you like, if you accept the beta that belongs to it.",
     "You could copy each of the two shares with the market portfolio and the risk-free asset. For the first one you put more into the market. For the second one you put less. So neither offers you anything you do not have already.",
     "What makes a share a good buy is the distance from the line, straight up. That is alpha. Here it is zero for both.",
     "<b>An example.</b> With a risk-free rate of 4% and a market premium of 5% the first share has a beta of 2 and the second 0.8. You get 5% per unit of beta in both cases.",
     "<b>Remember:</b> high on the line is not the same as above the line."],
    ("The question is about the difference between a high expected return and a good price.",
     "A good buy has an expected return above r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. A share on the line has an alpha of zero.",
     "<p>What is alpha for a share on the SML?</p><p>Why can the expected returns differ when both are fairly priced?</p>"))


# ------------------------------------------------ hvorfor alle holder de samme aksjene
_st("capm-sammeport-s01",
    "Ida has a risk aversion of 2 and Jonas has 4. The CAPM holds and both hold the best portfolio for themselves. How do their portfolios compare?",
    "Same mix of shares. Jonas keeps a larger part of his money risk-free.",
    [("Same mix of shares and the same part of the money risk-free.",
      "The mix of shares is the same, but Jonas dislikes risk more. He puts a smaller part of his money into it."),
     ("Different mixes of shares. Jonas holds more shares with a low beta.",
      "He gets a low beta by keeping money risk-free, not by picking other shares. Another mix would have a lower Sharpe ratio."),
     ("Ida holds only shares. Jonas holds only the risk-free asset.",
      "Risk aversion lowers the share in the market but never to zero. As long as the market has a premium, everybody holds some of it.")],
    "<b>Same shares, different amounts.</b> Both want the highest Sharpe ratio and that is the market portfolio. y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>), so Jonas puts half as large a part of his money into it as Ida.",
    ["Choosing a portfolio is two separate jobs. The first job is to find the best mix of risky assets. The best mix is the one with the highest Sharpe ratio. Risk aversion plays no role here, because more return per unit of risk is better for everybody.",
     "In the CAPM all investors see the same expected returns, standard deviations and correlations. So they find the same mix. Since all shares must be owned by somebody, this mix is the market portfolio.",
     "The second job is to decide how much money goes into the mix. Here risk aversion matters. The sheet gives y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>). Twice the A gives half the y.",
     "So Jonas has a lower beta, a lower standard deviation and a lower expected return on his total portfolio. The Sharpe ratio is the same for both.",
     "<b>On the exam:</b> say both things. The risky portfolio is the same. The total portfolio is not."],
    ("The question is about what risk aversion decides and what it does not decide.",
     "The best risky portfolio is the one with the highest Sharpe ratio. The share of the money in it is y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>).",
     "<p>Is A part of the Sharpe ratio?</p><p>Is A part of y?</p><p>Then you know which part of the portfolio is common and which part differs.</p>"))

_st("capm-sammeport-s02",
    "In the CAPM all investors want the same risky portfolio. Why must this be the market portfolio?",
    "All shares must be owned. If everybody holds the same mix, that mix is all shares put together.",
    [("The market portfolio has the lowest standard deviation, so it is the safest mix for everybody who dislikes risk.",
      "That is another portfolio, the minimum-variance portfolio. The market portfolio has the highest Sharpe ratio, not the lowest risk."),
     ("Nobody knows which shares are best, so it is sensible to hold a little of every one of them.",
      "That is a good argument for index funds in real life. In the CAPM all investors know the numbers and still end up with the market."),
     ("It has a beta of 1, which lies in the middle of all the betas an investor can choose from.",
      "It does have a beta of 1, but that follows from what beta means. It is not a reason to hold it.")],
    "<b>Supply meets demand.</b> Everybody wants the tangency portfolio. All shares must be owned by somebody. This is only possible when the tangency portfolio holds every share in proportion to its market value. That is the market portfolio.",
    ["Think of all investors as one large owner. Together they own every share that exists. Loans between them cancel out, because one investor's loan is another's deposit.",
     "In the CAPM they all agree on the best mix. If each of them holds the same mix, then the sum of all of them is also that mix. But the sum is all shares in the market, weighted with their market values.",
     "What if a share is not in the mix? Then nobody wants to own it. Its price falls. A lower price means a higher expected return. At some point it is good enough to be part of the best mix. In the same way, a share everybody wants too much of becomes "
     "more expensive. Prices move until the best mix is exactly what exists.",
     "This gives the CAPM its power. You do not have to calculate a tangency portfolio with thousands of shares. You just buy the market.",
     "<b>Remember:</b> same mix for all + every share has an owner = the mix is the market."],
    ("The question is about why the best risky portfolio and the market portfolio are the same thing in the CAPM.",
     "All investors choose the tangency portfolio, the mix with the highest Sharpe ratio. The market portfolio is all shares, weighted with their market values.",
     "<p>Add up what all investors own. What do you get?</p><p>What happens to the price of a share that nobody wants to hold?</p>"))

_st("capm-sammeport-s03",
    "The CAPM holds. You compare the total portfolios of two investors who both hold the best portfolio for themselves. What shows that one of them is more risk averse?",
    "The beta of the total portfolio is lower.",
    [("The portfolio has more food shares and fewer technology shares.",
      "You would not see this in the CAPM. All investors hold shares in the same proportions."),
     ("The total portfolio has a lower Sharpe ratio.",
      "Every mix of the market and the risk-free asset has the same Sharpe ratio. It says nothing about risk aversion."),
     ("The amount of money in the market portfolio is smaller.",
      "The investor may just have less money. Look at the part of the money that is in the market, not at the amount.")],
    "<b>A lower beta.</b> A more risk averse investor has a smaller part of the money in the market. That part is the beta of the total portfolio. A lower expected return or a lower standard deviation on the total portfolio shows the same.",
    ["The CAPM gives you one single clue to risk aversion: how large a part of the money is in the market portfolio. Call it y. A high A gives a low y.",
     "You can see y in several ways. The beta of the total portfolio is y, because the market has a beta of 1 and the risk-free asset has 0. The standard deviation is yσ<sub>M</sub>. The expected return is r<sub>f</sub> + y[E(r<sub>M</sub>) − r<sub>f</sub>]. All three "
     "are lower for a more risk averse investor.",
     "You cannot see it from the shares, because the mix is the same for all. You cannot see it from the Sharpe ratio, because all points on the CML have the same one. And the amount in kroner also depends on how rich the investor is.",
     "This has been an exam question. One of the clues is enough. Give the reason: only the split between the market and the risk-free asset depends on A.",
     "<b>Remember:</b> look at proportions, not at shares and not at amounts."],
    ("The question is about what you can see from the outside when investors differ in risk aversion.",
     "Everybody holds a mix of the market portfolio and the risk-free asset. The part in the market is y = [E(r<sub>M</sub>) − r<sub>f</sub>]/(Aσ<sub>M</sub><sup>2</sup>).",
     "<p>Ask for each clue: does it change when y changes?</p><p>If it is the same for all values of y, it cannot tell you anything about A.</p><p>If it can also change for other reasons, it is not a safe clue.</p>"))

_st("capm-sammeport-s04",
    "An adviser puts brave clients into technology shares and careful clients into power and food shares. What would the CAPM say?",
    "Give all clients the same mix of shares and vary the risk-free part instead.",
    [("This is right. Careful clients should own shares with a low beta and brave clients shares with a high beta.",
      "Both groups get firm-specific risk they are not paid for. The market portfolio gives more return for the same total risk."),
     ("Give all clients the same mix of shares and the same risk-free part, since the best portfolio is the same for all.",
      "Only the risky part is the same for all. The split between risky and risk-free depends on how much risk a client can stand."),
     ("Give brave clients shares with a positive alpha. Careful clients should have shares on the SML.",
      "In the CAPM no share has a positive alpha. All of them lie on the line.")],
    "<b>Same shares, different amounts.</b> The market portfolio has the highest Sharpe ratio. A careful client holds little of it and much risk-free. A brave client holds more, maybe with a loan.",
    ["The adviser's idea sounds sensible, but it mixes up two choices. How much risk do you want? And how do you get the most return for that risk?",
     "The second choice has the same answer for everybody: the portfolio with the highest Sharpe ratio. In the CAPM that is the market. A portfolio of only technology shares or only power shares leaves out most of the market. It carries firm-specific and "
     "industry-specific risk that gives no extra return.",
     "The first choice is about the client. The careful client puts, say, 30% into the market and 70% into the risk-free asset. The brave client puts 100% or more into the market.",
     "Both are then on the CML. With the adviser's portfolios both are below it. They could have had the same risk with a higher expected return.",
     "<b>Remember:</b> adjust the risk with the risk-free asset, not with the choice of shares."],
    ("The question is about a common piece of advice that goes against the CAPM.",
     "The best risky portfolio has the highest Sharpe ratio and does not depend on risk aversion. Risk aversion decides the split between risky and risk-free.",
     "<p>What happens to the Sharpe ratio when you leave out a large part of the market?</p><p>Is there another way to give a careful client less risk?</p>"))

_st("capm-sammeport-s05",
    "Which assumption is needed for all investors to hold the same risky portfolio?",
    "They expect the same returns, standard deviations and covariances.",
    [("They have the same risk aversion.",
      "This is not needed. Risk aversion only decides how much of the money goes into the risky portfolio."),
     ("They have the same amount of money to invest.",
      "A rich investor holds more of every share, but in the same proportions as a poor one."),
     ("They plan to keep their shares for a very long time.",
      "The CAPM is a model for one period. What matters is that the period is the same for all, not that it is long.")],
    "<b>The same expectations.</b> The best mix depends on expected returns, standard deviations and covariances. If all investors use the same numbers, they get the same answer. If they disagree, they hold different mixes.",
    ["The best risky portfolio comes out of a calculation. Its input is expected returns, standard deviations and covariances, together with the risk-free rate. Two investors with the same input get the same output.",
     "The CAPM assumes that all investors have the same input. This is called homogeneous expectations. It also assumes that they can all borrow and lend at one risk-free rate, that there are no taxes or trading costs, that they care only about mean "
     "and variance, that they look one period ahead and that all assets can be traded in any amount.",
     "Differences in risk aversion and wealth are fine. They change how much each investor holds, not what they hold.",
     "In real life people disagree a lot. That is one reason why they hold different shares and trade with each other. In the pure CAPM nobody has a reason to trade because of different views.",
     "<b>Remember:</b> same numbers in, same portfolio out."],
    ("The question is about which of the CAPM's assumptions makes everybody agree on the best shares.",
     "The best risky portfolio maximises [E(r<sub>P</sub>) − r<sub>f</sub>]/σ<sub>P</sub>. Look at which numbers go into this ratio.",
     "<p>Which numbers do you need to calculate the portfolio with the highest Sharpe ratio?</p><p>Does the calculation change when an investor is richer or more careful?</p>"))
