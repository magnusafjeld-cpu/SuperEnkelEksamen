# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «nytte» (prefiks nytte-): avkastning, nytte, Sharpe-rate, y* og den samlede
   porteføljen. Kontrakten er docs/fie400-forfatterspek.md § 7.

   Familier, én per oppgavetype
     nytte-hpr           avkastning over en periode med utbytte, kjøps- og salgskurs, scenarier
     nytte-snitt         aritmetisk mot geometrisk snitt
     nytte-annualisering fra måned, uke eller kvartal til år
     nytte-rang          nytten av hvert fond og rangeringen for to investorer
     nytte-likegyldig    A, E(r) eller σ som gjør en investor likegyldig
     nytte-ekvivalent    sikkerhetsekvivalenten som rente og i kroner
     nytte-sharpe        Sharpe-raten og fondet som skal kombineres med risikofri rente
     nytte-ystar         y* med formelen på arket
     nytte-annen         y* når nyttefunksjonen er en annen (faktor, σ³, σ⁴, (σ + c)²)
     nytte-kroner        y over 1 i kroner: lån, beløp i fondet, resultat på egne penger
     nytte-samlet        forventet avkastning, σ og Sharpe-rate for den samlede porteføljen
     nytte-maal          y som treffer et mål for avkastning eller σ, og likningen for CAL
     nytte-aversjon      A, r_f eller E(r) bak et observert valg
     nytte-knekk         høyere utlånsrente enn innskuddsrente: CAL med knekk

   Statiske grupper
     nytte-avhenger      avhenger svaret av nyttefunksjonen?
     nytte-samme         hvorfor alle velger samme risikable fond
     nytte-hvaa          hva A måler og hvordan nytten leses
     nytte-laane         hvorfor en investor av og til låner

   Konvensjoner (kart/pensum-portefolje.md § 2.1): desimaltall i formlene, U = E(r) − ½Aσ², y er andelen i
   det risikable fondet P, resten 1 − y står i det risikofrie aktivaet og er et lån når den er negativ.
   Årstall fra månedstall: snittet × 12, σ × √12 og Sharpe-raten × √12. Fasiten er uavrundet, og et svar
   regnet med mellomledd avrundet til tre desimaler (_godta) eller til tre og fire gjeldende siffer
   (_siffer) godtas.
"""
from collections import namedtuple

from trening_lib import *  # noqa: F401,F403

KJERNE = {"nytte-rang", "nytte-sharpe", "nytte-ystar", "nytte-annen", "nytte-samlet", "nytte-avhenger"}
TOPP = {"nytte-ystar", "nytte-sharpe", "nytte-annen"}
NAVN = {
    "nytte-avhenger": "Does the answer depend on the utility function?",
    "nytte-samme": "Why everyone picks the same risky fund",
    "nytte-hvaa": "What risk aversion and a utility score mean",
    "nytte-laane": "Why an investor sometimes borrows",
}

SKALA = dict(skala=100, enhet="%", rel=0.002, abs=0.051)     # avkastning og σ: brøk i koden, prosent i feltet
ANDEL = dict(skala=100, enhet="%", rel=0.002, abs=0.06)      # y: 0.494 er 49.38%
TALL = dict(enhet="", rel=0.002, abs=0.0006)                 # Sharpe-rate, A og nytte som desimaltall
KRONER = dict(enhet="NOK", rel=0.002)
ORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight"}

Pers = namedtuple("Pers", "n s p o")                         # navn, hun/han, hennes/hans, henne/ham
FOLK = [Pers("Nora", "she", "her", "her"), Pers("Elias", "he", "his", "him"), Pers("Ingrid", "she", "her", "her"),
        Pers("Sander", "he", "his", "him"), Pers("Thea", "she", "her", "her"), Pers("Oskar", "he", "his", "him"),
        Pers("Selma", "she", "her", "her"), Pers("Jonas", "he", "his", "him"), Pers("Hedda", "she", "her", "her"),
        Pers("Aksel", "he", "his", "him")]
AKSJER = ["Skarvheim Seafood", "Brattli Shipping", "Nordlei Energy", "Havgap Salmon", "Rimfoss Power",
          "Lyngmo Software", "Vardheim Tools"]
LAV = ["Stillvann Income", "Furulund Income", "Solvik Defensive", "Tunet Defensive"]
MIDT = ["Fjellro Balanced", "Elvestrand Balanced", "Bakketun Mixed", "Viddero Mixed"]
HOY = ["Tindra Equity", "Stormkast Equity", "Varghei Growth", "Brattvik Growth"]
ETT = ["Tindra Equity", "Skarvheim Global", "Nordlei Equity", "Vardheim Equity", "Lyngmo Global", "Rimfoss Equity",
       "Brattvik Growth", "Elvestrand Equity"]


# ---------------------------------------------------------------- hjelpere
_tall = tall


def tall(x, d=0):
    """Som i trening_lib, men uten flyttallsstøy: 0.1/0.32 = 0.3125 vises som 0.313, ikke 0.312."""
    return _tall(round(x, 10), d)


def _pct(x, d=3):
    """Brøk til prosent uten flyttallsstøy: 0.015861 → «1.586%»."""
    return tall(round(x * 100, 9), d) + "%"


def _pp(x, d=2):
    """Forskjellen mellom to prosenttall: 0.3401 → «34.01 percentage points»."""
    return tall(round(x * 100, 9), d) + " percentage points"


def _ep(x, mind=0, maxd=4):
    """Brøk til prosent i korteste eksakte form: 0.05 → «5%», 0.125 → «12.5%»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x * 100, d) - x * 100) < 1e-7:
            return _pct(x, d)
    return _pct(x, maxd)


def _et(x, mind=0, maxd=6):
    """Tall i korteste eksakte form: 0.6 → «0.6», 11.0 → «11», 0.0324 → «0.0324»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _nok(x, d=0):
    return penger(x, d, "NOK")


def _y(x):
    """Andel med to desimaler i prosenttallet: 0.49383 → «49.38%»."""
    return _pct(x, 2)


def _u(x):
    """Nytte som desimaltall, fire desimaler eller fem når tallet trenger det."""
    return _et(x, 4, 5)


def _tab(hode, rader, excel=False):
    """Liten tabell: første kolonne er navnet, resten er tall."""
    def rad(celler, tagg):
        ut = "".join(f'<{tagg}{" class=" + chr(34) + "n" + chr(34) if i else ""}>{c}</{tagg}>' for i, c in enumerate(celler))
        return f"<tr>{ut}</tr>"
    return (f'<table class="data{" excel" if excel else ""}"><thead>' + rad(hode, "th") + "</thead><tbody>"
            + "".join(rad(x, "td") for x in rader) + "</tbody></table>")


def _stor(s):
    return s[0].upper() + s[1:]


def _kf(fond):
    """Kortnavnet på et fond: «Tindra Equity» → «Tindra»."""
    return fond.split()[0]


def _og(deler):
    """«a, b and c», uten komma foran «and»."""
    return deler[0] if len(deler) == 1 else ", ".join(deler[:-1]) + " and " + deler[-1]


def _ord(n):
    return ORD.get(n, str(n))


def _rot(n):
    """2 → «square», 3 → «third», 4 → «fourth» (rot)."""
    return {2: "square", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth"}[n]


def _folk(r, n=2):
    return r.sample(FOLK, n)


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
    if vis(svar + 1e-9 * max(1, abs(svar))) != vis(svar - 1e-9 * max(1, abs(svar))):
        # Eksakte svar (0.4 vist som 0.400) er greie. Et svar midt mellom to avrundinger er det ikke.
        raise Avvis("svaret ligger midt mellom to avrundinger")
    return [R(vis(svar), svar)] + [F(vis(v), t, v) for v, t in feller]


def _stem(regnet, vist, d=3):
    """Leseren skal kunne regne etter: regnestykket med de tallene som vises, må gi det tallet som
       vises. Ellers trekkes nye tall."""
    if rund(regnet, d) != rund(vist, d):
        raise Avvis("tallene som vises, gir et annet siste siffer enn fasiten")


def _godta(eksakt, avrundet, rel=0.002, abs_=0.0):
    """Et svar regnet med mellomledd avrundet til tre desimaler skal godtas av toleransen."""
    if abs(eksakt - avrundet) > max(abs_, rel * abs(eksakt)) * 0.98:
        raise Avvis("et avrundet mellomledd gir et svar utenfor toleransen")


def _siffer(eksakt, regn, rel=0.002, abs_=0.0):
    """Studenten runder ofte underveis. Svaret skal godtas også når hvert mellomledd er rundet til tre
       eller fire gjeldende siffer. regn(rd) er utregningen der rd runder ett mellomledd."""
    for n in (3, 4):
        _godta(eksakt, regn(lambda x, n=n: float(f"{x:.{n - 1}e}")), rel, abs_)


# Så mange tall kastes før formen velges. Tallene er valgt slik at formene fordeler seg på
# variantene omtrent som i listen til _former.
KAST = {"nytte-hpr": 1170, "nytte-snitt": 650, "nytte-annualisering": 558, "nytte-rang": 1515, "nytte-likegyldig": 320,
        "nytte-ekvivalent": 1062, "nytte-sharpe": 559, "nytte-ystar": 3167, "nytte-annen": 7127, "nytte-kroner": 787,
        "nytte-samlet": 2341, "nytte-maal": 1063, "nytte-aversjon": 1554, "nytte-knekk": 2}


def _former(fam, former):
    """Velger formen først og trekker tall til de er gode. Da blir ikke formene som oftest gir
       Avvis, borte. Samme form flere ganger i listen gir den større vekt."""
    def dek(lag):
        def fn(r):
            for _ in range(KAST.get(fam, 0)):
                r.random()
            form = r.choice(former)
            for _ in range(400):
                try:
                    return lag(r, form)
                except Avvis:
                    continue
            raise Avvis(f"fant ingen gode tall for formen {form}")
        fn.former = former
        return fn
    return dek


def _bland(r, fast, rest):
    """Fellene i fast først, så resten i tilfeldig rekkefølge. Da varierer fellene mellom variantene."""
    rest = list(rest)
    r.shuffle(rest)
    return list(fast) + rest


# Tallsett fra eksamener, oblig og lysbilder. Oppgavene her skal ha andre tall.
KJENTE = {(5, 15), (10, 20), (15, 35), (4, 10), (8, 20), (10, 30), (6, 12), (16, 32), (10, 16), (20, 30), (15, 22),
          (9, 10), (13, 20), (7, 5), (11, 18)}


def _tre(r):
    """Tre fond med navn, E(r) og σ i hele prosent, der avkastning og risiko stiger sammen."""
    navn = [r.choice(LAV), r.choice(MIDT), r.choice(HOY)]
    E = [r.randrange(4, 8), r.randrange(7, 12), r.randrange(11, 17)]
    s = [r.randrange(7, 14), r.randrange(15, 24), r.randrange(26, 39)]
    if E[1] - E[0] < 2 or E[2] - E[1] < 2 or sum((a, b) in KJENTE for a, b in zip(E, s)) > 0:
        raise Avvis("for like fond eller et kjent tallsett")
    if max((a - 2.5) / b for a, b in zip(E, s)) > 0.52:
        raise Avvis("urealistisk høy Sharpe-rate")
    return navn, [e / 100 for e in E], [x / 100 for x in s]


def _ett(r, lav=7, hoy=15, slav=14, shoy=30):
    """Ett fond: E(r) og σ i hele prosent, utenom de kjente tallsettene."""
    e, s = r.randrange(lav, hoy + 1), r.randrange(slav, shoy + 1)
    if (e, s) in KJENTE or not 0.18 < (e - 2.5) / s < 0.52:
        raise Avvis("kjent tallsett eller urealistisk fond")
    return e / 100, s / 100


def _rf(r, lav=2, hoy=8, e=None, sd=None):
    """Risikofri rente i halve prosent: 1% til 4%. Med e og sd avvises tall som gir en urimelig Sharpe-rate."""
    rf = r.randrange(lav, hoy + 1) / 200
    if e is not None and not 0.17 < (e - rf) / sd < 0.52:
        raise Avvis("urealistisk Sharpe-rate")
    return rf


# ---------------------------------------------------------------------------
# nytte-hpr · Avkastning over en periode med utbytte
# ---------------------------------------------------------------------------
HVA_HPR = ("<p><b>What it is.</b> The holding-period return (HPR) is what each krone you invested earned while you held the "
           "share. You earn in two ways: the price moves and the share pays a dividend. Both are measured against the price "
           "you paid, because that is the money you had at work.</p>")
H_HPR = hjelp3(
    "The question is about the return on a share over one holding period. You earn from the change in price and from the dividend.",
    "HPR = (P<sub>1</sub> − P<sub>0</sub>)/P<sub>0</sub> + Div<sub>1</sub>/P<sub>0</sub>, as on the formula sheet. P<sub>0</sub> "
    "is the price you pay, P<sub>1</sub> the price you sell at and Div<sub>1</sub> the dividend.",
    "<p><b>Step 1: money out.</b> Find the price you pay today. A dealer quotes two prices. You buy at the ask, the higher "
    "one. You sell at the bid, the lower one.</p>"
    "<p><b>Step 2: money in.</b> Add the dividend to the price you sell at.</p>"
    "<p><b>Step 3: compare.</b> Divide the gain by the price you paid. If the return is given and a price is missing, turn the "
    "formula around.</p>"
    "<p><b>Watch out:</b> the dividend is part of the return. The base is the price at the start, not at the end.</p>")
H_SCEN = hjelp3(
    "The question is about the expected return, or the risk, when next year can turn out in several ways with known probabilities.",
    "E(r) = Σp(s)r(s) and σ² = Σp(s)[r(s) − E(r)]². p(s) is the probability of scenario s and r(s) is the return in it. Not on "
    "the formula sheet. The return in a scenario includes the dividend.",
    "<p><b>Step 1: one return per scenario.</b> Price change plus dividend, divided by the price today.</p>"
    "<p><b>Step 2: the expected return.</b> Multiply each return by its probability and add up.</p>"
    "<p><b>Step 3: the risk, if it is asked for.</b> Square each deviation from the expected return, multiply by the probability "
    "and add up. Finish with the square root.</p>"
    "<p><b>Watch out:</b> the probabilities are the weights. You never divide by the number of scenarios.</p>")


@familie("nytte-hpr", tema="nytte", antall=9, tittel="Holding-period return with a dividend", hjelp=H_HPR)
@_former("nytte-hpr", ["enkel", "enkel", "spread", "spread", "kurs", "kurs", "scenario", "scenario", "sigma"])
def _(r, form):
    navn = r.choice(AKSJER)
    if form == "enkel":
        P0 = r.randrange(60, 421, 4)
        P1 = rund(P0 * (1 + r.choice([-0.11, -0.08, -0.06, 0.03, 0.05, 0.08, 0.11, 0.14])))
        D = rund(P0 * r.choice([0.025, 0.03, 0.04, 0.05, 0.06]) * 2) / 2
        svar = (P1 - P0 + D) / P0
        if abs(svar) < 0.012:
            raise Avvis("for liten avkastning")
        n = r.choice([None, 200, 300, 500])
        opp = P1 > P0
        kand = _bland(r, [
            ((P1 - P0) / P0, f"The dividend is missing: ({_et(P1)} − {_et(P0)})/{_et(P0)}. You also received cash while you held "
                             "the share.")], [
            ((P1 - P0 + D) / P1, "The gain is divided by the price at the end. You invested the price at the start, so that is "
                                 "the base."),
            (D / P0, "This is only the dividend yield, the dividend over the price. The change in the price is missing."),
            ((P1 - P0 - D) / P0, "The dividend is subtracted. It is cash you receive on top of the price you sell at."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        kjop = (f"You buy {n} shares in {navn} at {_nok(P0)} each. One year later every share pays a dividend of "
                f"{_nok(D, 2 if D % 1 else 0)}. Right after that you sell all of them at {_nok(P1)} each."
                if n else
                f"You buy a share in {navn} at {_nok(P0)}. One year later it pays a dividend of {_nok(D, 2 if D % 1 else 0)}. "
                f"You sell right after the dividend at {_nok(P1)}.")
        q = f"<p>{kjop}</p><p>What is your holding-period return?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> HPR = ({_et(P1)} − {_et(P0)} + {_et(D)})/{_et(P0)} = {_et(P1 - P0 + D)}/{_et(P0)}.</p>")
        full = (HVA_HPR
                + f"<p><b>Step 1: money out.</b> You pay {_et(P0)} per share.</p>"
                  f"<p><b>Step 2: money in.</b> You sell at {_et(P1)} and have received {_et(D)}, so {_et(P1 + D)} in total.</p>"
                  f"<p><b>Step 3: compare.</b> The gain is {_et(P1 + D)} − {_et(P0)} = {_et(P1 + D - P0)}. Divided by the price "
                  f"you paid: {_et(P1 + D - P0)}/{_et(P0)} = <b>{_pct(svar)}</b>."
                + (f" The number of shares does not matter: {n} times the gain over {n} times the price is the same fraction."
                   if n else "") + "</p>"
                + f"<p><b>Check.</b> Split it as on the formula sheet. The price {'rose' if opp else 'fell'} by "
                  f"{_pct(abs(P1 - P0) / P0)} and the dividend yield is {_pct(D / P0)}. "
                + (f"The sum" if opp else "The yield minus the fall") + f" is {_pct(svar)}.</p>"
                  "<p><b>Remember:</b> price change plus dividend, over the price you paid.</p>")
        _stem(rund(D / P0 * 100, 3) + rund((P1 - P0) / P0 * 100, 3), svar * 100)
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "spread":
        a0 = r.randrange(80, 401, 5)
        gap = max(1, round(a0 * r.choice([0.01, 0.015, 0.02])))
        b0 = a0 - gap
        b1 = rund(a0 * (1 + r.choice([-0.06, -0.03, 0.02, 0.05, 0.07, 0.1, 0.13])))
        a1 = b1 + gap
        D = rund(a0 * r.choice([0.02, 0.025, 0.03, 0.04]))
        svar = (b1 + D - a0) / a0
        if abs(svar) < 0.012:
            raise Avvis("for liten avkastning")
        kand = _bland(r, [
            ((a1 + D - b0) / b0, f"This buys at {_et(b0)} and sells at {_et(a1)}. Only the dealer gets those prices. You pay the "
                                 "higher quote when you buy and receive the lower one when you sell.")], [
            ((b1 - a0) / a0, "The dividend is missing. You own the share when it is paid, so it is part of your return."),
            ((a1 + D - a0) / a0, f"The sale is at {_et(a1)}. That is the price a new buyer pays. You receive the lower quote."),
            ((b1 + D - b0) / b0, f"The purchase is at {_et(b0)}. That is what a seller receives. You pay the higher quote."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        q = (f"<p>A dealer quotes these prices in NOK for one share in {navn}:</p>"
             + _tab(["", "Bid", "Ask"], [["Today", _et(b0), _et(a0)], ["One year from now", _et(b1), _et(a1)]])
             + f"<p>You buy one share today and sell it one year from now, right after a dividend of {_nok(D)}. What is your "
               "holding-period return?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> You buy at the ask, {_et(a0)}. You sell at the bid, {_et(b1)}. HPR = ({_et(b1)} + "
                f"{_et(D)} − {_et(a0)})/{_et(a0)}.</p>")
        full = (HVA_HPR
                + "<p>A dealer lives from the difference between two prices. The <i>ask</i> is what the dealer asks for, so you pay "
                  "it. The <i>bid</i> is what the dealer bids, so you receive it.</p>"
                  f"<p><b>Step 1: money out.</b> You buy at the ask today: {_et(a0)}.</p>"
                  f"<p><b>Step 2: money in.</b> You sell at the bid one year from now: {_et(b1)}. With the dividend you have "
                  f"{_et(b1)} + {_et(D)} = {_et(b1 + D)}.</p>"
                  f"<p><b>Step 3: compare.</b> ({_et(b1 + D)} − {_et(a0)})/{_et(a0)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The spread must cost you something. With a purchase at {_et(b0)} and a sale at {_et(a1)} the "
                  f"return would be {_pct((a1 + D - b0) / b0)}. Yours is lower.</p>"
                  "<p><b>Remember:</b> you always get the worse of the two quotes.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "kurs":
        P0 = r.randrange(80, 401, 5)
        D = rund(P0 * r.choice([0.03, 0.035, 0.04, 0.05, 0.06]) * 2) / 2
        x = r.choice([0.08, 0.09, 0.1, 0.11, 0.12, 0.13, 0.15])
        svar = P0 * (1 + x) - D
        if abs(svar * 100 - round(svar * 100)) > 1e-6:
            raise Avvis("kursen skal ha høyst to desimaler")
        d = 0 if abs(svar - round(svar)) < 1e-9 else 2
        kand = _bland(r, [
            (P0 * (1 + x), f"The dividend is forgotten: {_et(P0)} × {_et(1 + x)}. Part of the return comes as cash, so the price "
                           "does not have to rise that far.")], [
            (P0 * (1 + x) + D, "The dividend is added to the price. It helps you reach the return, so it lowers the price you "
                               "need."),
            ((P0 - D) * (1 + x), "The dividend is taken off the price you pay today. It comes one year from now, together with the "
                                 "sale."),
            (P0 * (1 + x) - 2 * D, "The dividend is subtracted twice. It is paid once."),
            (P0 + P0 * x / 2, "Half the return is given to the price and half to the dividend. The dividend is a fixed amount, so "
                              "the price must cover the rest."),
        ])
        feller = _velg(svar, kand, rel=0.0205)
        q = (f"<p>A share in {navn} costs {_nok(P0)} today. You expect a dividend of {_nok(D, 2 if D % 1 else 0)} in one year and "
             f"plan to sell right after it.</p><p>Which price must you sell at to get a holding-period return of {_ep(x)}?</p>")
        kort = (f"<p><b>{_nok(svar, d)}.</b> You need {_et(P0)} × {_et(1 + x)} = {_et(P0 * (1 + x))} in total. The dividend covers "
                f"{_et(D)} of it.</p>")
        full = (HVA_HPR
                + f"<p><b>Step 1: the total you need.</b> A return of {_ep(x)} on {_et(P0)} means that you must have "
                  f"{_et(P0)} × {_et(1 + x)} = {_et(P0 * (1 + x))} after one year.</p>"
                  f"<p><b>Step 2: take away the dividend.</b> {_et(D)} of this comes as cash. The rest must come from the sale: "
                  f"{_et(P0 * (1 + x))} − {_et(D)} = <b>{_nok(svar, d)}</b>.</p>"
                  f"<p><b>Check.</b> HPR = ({_et(svar)} − {_et(P0)} + {_et(D)})/{_et(P0)} = {_et(P0 * x)}/{_et(P0)} = {_ep(x)}.</p>"
                  "<p>The dividend yield is " + _pct(D / P0) + ", so the price only has to rise by " + _pct((svar - P0) / P0)
                + ". The two parts add up to the return.</p>"
                  "<p><b>Remember:</b> the higher the dividend, the lower the price you need for the same return.</p>")
        _stem(rund(D / P0 * 100, 3) + rund((svar - P0) / P0 * 100, 3), x * 100)
        return sporsmal(q, _alt(svar, feller, lambda v: _nok(v, d)), kort, full, tall=tallsvar(**KRONER))

    ps = r.choice([(0.25, 0.5, 0.25), (0.2, 0.5, 0.3), (0.3, 0.5, 0.2), (0.2, 0.6, 0.2), (0.3, 0.4, 0.3), (0.25, 0.6, 0.15)])
    sc = r.choice([("Strong", "Normal", "Weak"), ("Boom", "Normal growth", "Recession")])
    if form == "scenario":
        P0 = r.choice([50, 80, 100, 120, 125, 160, 200, 250])
        slutt = [rund(P0 * (1 + g)) for g in (r.choice([0.2, 0.26, 0.3, 0.34]), r.choice([0.05, 0.08, 0.1]),
                                              r.choice([-0.3, -0.24, -0.2, -0.16]))]
        D = [rund(P0 * a) for a in (0.05, 0.04, r.choice([0, 0.02]))]
        ret = [(p + d) / P0 - 1 for p, d in zip(slutt, D)]
        svar = sum(p * x for p, x in zip(ps, ret))
        if svar < 0.02:
            raise Avvis("for lav forventet avkastning")
        uten = sum(p * (s / P0 - 1) for p, s in zip(ps, slutt))
        kand = _bland(r, [
            (sum(ret) / 3, "The three returns count equally. The probabilities are the weights, so the normal year must count "
                           "more.")], [
            (uten, "The dividends are missing. The return in each scenario is price change plus dividend."),
            (ret[1], "This is the return in the most likely scenario. The expected return also weighs in the other two."),
            (sum(p * x for p, x in zip(ps, ret)) / 3, "The weighted sum is divided by three. The probabilities already sum to one, so "
                                                      "nothing is left to divide by."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        q = (f"<p>A share in {navn} costs {_nok(P0)} today. You expect one of three scenarios for next year:</p>"
             + _tab(["Scenario", "Probability", "Price in one year", "Dividend"],
                    [[sc[i], _et(ps[i]), _et(slutt[i]), _et(D[i])] for i in range(3)])
             + "<p>What is the expected holding-period return?</p>")
        if any(abs(x * 1e5 - round(x * 1e5)) > 1e-6 for x in ret):
            raise Avvis("avkastningene skal kunne skrives med høyst tre desimaler")
        ledd = " + ".join(f"{_et(p)} × {_ep(x)}" for p, x in zip(ps, ret)).replace("+ " + _et(ps[2]) + " × " + MINUS,
                                                                                  MINUS + " " + _et(ps[2]) + " × ")
        kort = (f"<p><b>{_pct(svar)}.</b> The returns are {_og([_ep(x) for x in ret])}, dividends included. E(r) = {ledd}.</p>")
        full = ("<p><b>What it is.</b> The expected return is the average you would earn if next year could be played again and again. "
                "Each scenario counts as often as it happens, so the probabilities are the weights.</p>"
                "<p><b>Step 1: the return in each scenario.</b> Price change plus dividend, over the price today.</p><ul>"
                + "".join(f"<li>{sc[i]}: ({_et(slutt[i])} + {_et(D[i])} − {_et(P0)})/{_et(P0)} = {_ep(ret[i])}.</li>" for i in range(3))
                + f"</ul><p><b>Step 2: weigh them.</b> {ledd} = <b>{_pct(svar)}</b>.</p>"
                  "<p><b>Check.</b> Take the expected cash first. "
                + " + ".join(f"{_et(p)} × {_et(a + b)}" for p, a, b in zip(ps, slutt, D))
                + f" = {_et(sum(p * (a + b) for p, a, b in zip(ps, slutt, D)))}. Over {_et(P0)} it is a return of {_pct(svar)} "
                  "again.</p>"
                  "<p><b>Remember:</b> one return per scenario, then weigh with the probabilities. Not on the formula sheet.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA), hjelp=H_SCEN)

    # sigma: standardavviket over tre scenarier
    ret = [r.choice([22, 24, 26, 28, 30, 32]) / 100, r.choice([7, 8, 9, 10, 11]) / 100, r.choice([-22, -18, -16, -14, -12]) / 100]
    m = sum(p * x for p, x in zip(ps, ret))
    var = sum(p * (x - m) ** 2 for p, x in zip(ps, ret))
    svar = sqrt(var)
    snitt = sum(ret) / 3
    kand = _bland(r, [
        (sqrt(sum(p * x * x for p, x in zip(ps, ret))), "The returns are squared as they stand. Risk is measured from the expected "
                                                        "return, so subtract it from each return first.")], [
        (sqrt(sum((x - snitt) ** 2 for x in ret) / 2), "This is the formula for a sample of past returns: a plain average and "
                                                       "division by two. Here the probabilities are given and must be the weights."),
        (var, "This is the variance. The square root is missing."),
        (sum(p * abs(x - m) for p, x in zip(ps, ret)), "This is the average distance from the expected return, without squares. The "
                                                       "standard deviation squares first and takes the root at the end."),
    ])
    feller = _velg(svar, kand, mind=0.0008)
    q = (f"<p>You expect one of three scenarios for the share in {navn} next year:</p>"
         + _tab(["Scenario", "Probability", "Return"], [[sc[i], _et(ps[i]), _ep(ret[i])] for i in range(3)])
         + "<p>What is the standard deviation of the return?</p>")
    if abs(m * 1e4 - round(m * 1e4)) > 1e-6:
        raise Avvis("forventet avkastning skal ha høyst to desimaler")
    _godta(svar, sqrt(rund(var, 4)), abs_=0.0005)
    kv = " + ".join(f"{_et(p)} × {_et(abs(x - m), 0, 5)}²" for p, x in zip(ps, ret))
    _stem(sqrt(rund(var, 6)) * 100, svar * 100)
    kort = (f"<p><b>{_pct(svar)}.</b> E(r) = {_pct(m, 2)}. The variance is the weighted sum of the squared deviations, "
            f"{tall(var, 6)}. The root of it is {_pct(svar)}.</p>")
    full = ("<p><b>What it is.</b> The standard deviation tells how far the return usually lands from what you expect. Squaring makes "
            "misses in both directions count and big misses count most. The root brings the number back to percent.</p>"
            f"<p><b>Step 1: the expected return.</b> " + " + ".join(f"{_et(p)} × {_et(x)}" for p, x in zip(ps, ret)).replace(
                "+ " + _et(ps[2]) + " × " + MINUS, MINUS + " " + _et(ps[2]) + " × ") + f" = {_et(m)}, or {_ep(m)}.</p>"
            f"<p><b>Step 2: the variance.</b> The deviations are {_og([_ep(x - m) for x in ret])}. Square them and weigh them: {kv} = "
            f"{tall(var, 6)}.</p>"
            f"<p><b>Step 3: the root.</b> √{tall(var, 6)} = <b>{_pct(svar)}</b>.</p>"
            f"<p><b>Check.</b> The answer must be smaller than the largest deviation, {_ep(max(abs(x - m) for x in ret))}. It must "
            "be larger than the smallest. It is.</p>"
            "<p><b>Remember:</b> deviation, square, weigh, add, root. Not on the formula sheet.</p>")
    return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA), hjelp=H_SCEN)


# ---------------------------------------------------------------------------
# nytte-snitt · Aritmetisk mot geometrisk snitt
# ---------------------------------------------------------------------------
HVA_SNITT = ("<p><b>What it is.</b> Two averages answer two questions. The <i>arithmetic</i> average adds the returns and divides by "
             "the number of years. It is the best estimate of the return in one single year. The <i>geometric</i> average is the "
             "constant return per year that takes you from the first value to the last. It tells what your money really earned, "
             "because losses and gains work on different amounts.</p>")
H_SNITT = hjelp3(
    "The question is about average return over several years. Find out first whether you need a guess for one year or the growth "
    "that really happened.",
    "Arithmetic: r̄ = Σr/n. Geometric: g = [(1 + r<sub>1</sub>)(1 + r<sub>2</sub>)…(1 + r<sub>n</sub>)]<sup>1/n</sup> − 1. It equals "
    "(end value/start value)<sup>1/n</sup> − 1. Neither is on the formula sheet.",
    "<p><b>Step 1: which average?</b> Growth that happened, or a value at the end, is geometric. The expected return for one coming "
    "year is arithmetic.</p>"
    "<p><b>Step 2: grow one krone.</b> Multiply one plus the return for every year. A loss gives a factor below one.</p>"
    "<p><b>Step 3: turn it into the number you need.</b> Take the n-th root for a rate per year, or multiply by the amount for a "
    "value.</p>"
    "<p><b>Watch out:</b> a gain does not undo a loss of the same size, because the gain works on a smaller amount.</p>")


@familie("nytte-snitt", tema="nytte", antall=8, tittel="Arithmetic and geometric average return", hjelp=H_SNITT)
@_former("nytte-snitt", ["geo", "geo", "verdi", "verdi", "slutt", "slutt", "tap", "arit"])
def _(r, form):
    fond = r.choice(ETT)
    if form == "verdi":
        n = r.choice([3, 4, 5, 6])
        V0 = r.choice([80, 100, 120, 125, 150, 200, 250])
        V1 = rund(V0 * r.choice([1.18, 1.24, 1.32, 1.4, 1.46, 1.55, 1.64]))
        g = (V1 / V0) ** (1 / n) - 1
        tot = V1 / V0 - 1
        kand = _bland(r, [
            (tot / n, f"The total return of {_pct(tot)} is divided by {n}. That ignores interest on interest: each year's return also "
                      "works on the gains so far.")], [
            ((V1 / V0) ** (1 / (n - 1)) - 1, f"The root is taken over {_ord(n - 1)} years. The money was invested for {_ord(n)}."),
            (ln(V1 / V0) / n, "This is the continuously compounded rate. The question asks for a return per year, compounded once a "
                              "year."),
            (tot, f"This is the total return over all {_ord(n)} years. It has not been turned into a rate per year."),
        ])
        feller = _velg(g, kand, mind=0.0008)
        _siffer(g, lambda rd: rd(V1 / V0) ** (1 / n) - 1, abs_=0.0005)
        q = (f"<p>One unit in {fond} cost {_nok(V0)} {_ord(n)} years ago. Today it is worth {_nok(V1)}. The fund pays no "
             "dividends.</p><p>What was the geometric average return per year?</p>")
        kort = (f"<p><b>{_pct(g)}.</b> ({_et(V1)}/{_et(V0)})<sup>1/{n}</sup> − 1 = {_et(V1 / V0, 0, 5)}<sup>1/{n}</sup> − 1.</p>")
        full = (HVA_SNITT
                + f"<p><b>Step 1: grow one krone.</b> {_et(V1)}/{_et(V0)} = {_et(V1 / V0, 0, 5)}. One krone has become this much over "
                  f"{_ord(n)} years.</p>"
                  f"<p><b>Step 2: back to one year.</b> The same growth every year for {_ord(n)} years must give this number, so take "
                  f"the {_rot(n)} root: {_et(V1 / V0, 0, 5)}<sup>1/{n}</sup> = {tall(1 + g, 5)}.</p>"
                  f"<p><b>Step 3: the return.</b> {tall(1 + g, 5)} − 1 = <b>{_pct(g)}</b>.</p>"
                  f"<p><b>Check.</b> The total return is {_pct(tot)}. Split evenly it would be {_pct(tot / n)} a year. The geometric "
                  "average must be a little lower, because gains also earn a return.</p>"
                  "<p><b>Remember:</b> end over start, n-th root, minus one.</p>")
        return sporsmal(q, _alt(g, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "tap":
        a = r.choice([0.15, 0.2, 0.25, 0.3, 0.35, 0.4])
        mål = r.choice([0.0, 0.01, 0.02, 0.1])                                # (1 + mål)² har få siffer
        svar = (1 + mål) ** 2 / (1 - a) - 1
        kand = _bland(r, [
            (2 * mål + a, f"This makes the plain average of the two returns {_ep(mål)}. The second return works on a smaller amount "
                          "than the first, so the plain average is not enough.")], [
            (a if mål else None, "A gain of the same size as the loss does not bring the money back. It works on a smaller amount."),
            (1 / (1 - a) - 1 if mål else None, "This only brings you back to where you started. The target is higher than that."),
            ((1 + mål) / (1 - a) - 1 if mål else None, "The target growth is used for one year only. It must hold for both years."),
            (None if mål else a / (1 + a), f"The loss is divided by {_et(1 + a)}. Divide by what is left after the loss."),
            (None if mål else 1 - a, "This is the share that is left after the loss. The question asks how much it must grow."),
            (None if mål else a * (1 - a), "The loss is multiplied by what is left. To find the growth you need, divide by it."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        _siffer(svar, lambda rd: rd((1 + mål) ** 2) / (1 - a) - 1, abs_=0.0005)
        etter = ("the fund to be back where it started" if mål == 0 else f"a geometric average return of {_ep(mål)} a year over the two "
                                                                         "years")
        q = (f"<p>{fond} lost {_ep(a)} of its value in the first year.</p><p>Which return does it need in the second year for "
             f"{etter}?</p>")
        vekst = (1 + mål) ** 2
        kort = (f"<p><b>{_pct(svar)}.</b> The value must grow to {_et(vekst)} per krone. After the loss {_et(1 - a)} is left: "
                f"{_et(vekst)}/{_et(1 - a)} − 1.</p>")
        full = (HVA_SNITT
                + f"<p><b>Step 1: where you must end.</b> "
                + (f"Back at the start means one krone per krone invested." if mål == 0 else
                   f"{_ep(mål)} a year for two years means {_et(1 + mål)}² = {_et(vekst)} per krone invested.") + "</p>"
                f"<p><b>Step 2: where you are.</b> After the first year 1 − {_et(a)} = {_et(1 - a)} is left.</p>"
                f"<p><b>Step 3: the return in year two.</b> {_et(vekst)}/{_et(1 - a)} − 1 = <b>{_pct(svar)}</b>.</p>"
                f"<p><b>Check.</b> {_et(1 - a)} × {tall(1 + svar, 5)} = {_et(vekst)}. The arithmetic average of the two returns is "
                f"{_pct((svar - a) / 2)}, well above {_ep(mål)}. That is why the arithmetic average can look fine for a fund that "
                f"{'has gone nowhere' if mål == 0 else 'has grown far less'}.</p>"
                "<p><b>Remember:</b> after a loss you need a larger gain, because less money is at work.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    # geo, slutt og arit: en rekke med avkastninger
    n = r.choice([3, 4, 4]) if form != "slutt" else 3
    ret = [r.choice([18, 21, 24, 27, 30, 34]), r.choice([-26, -22, -18, -15, -12]), r.choice([4, 6, 8, 11, 13]),
           r.choice([7, 9, 12, 16, -5])][:n]
    r.shuffle(ret)
    x = [v / 100 for v in ret]
    prod = 1.0
    for v in x:
        prod *= 1 + v
    g, m = prod ** (1 / n) - 1, sum(x) / n
    if g < 0.012 or m - g < 0.004:
        raise Avvis("for liten avstand mellom snittene")
    liste = _og([_ep(v) for v in x])
    fakt = " × ".join(_et(1 + v, 2) for v in x)

    def vekst_(rd):
        """Veksten til én krone når produktet rundes etter hvert år."""
        k = 1.0
        for v in x:
            k = rd(k * (1 + v))
        return k
    if form == "slutt":
        W = r.choice([100, 150, 200, 250, 300, 400, 500]) * 1000
        if abs(m * 1e4 - round(m * 1e4)) > 1e-6:
            raise Avvis("snittet skal ha høyst to desimaler i prosent")
        svar = W * prod
        kand = _bland(r, [
            (W * (1 + m) ** n, f"This lets the money grow by the average, {_ep(m)}, every year: {_et(1 + m)}<sup>{n}</sup>. The "
                               "arithmetic average is not the growth your money had.")], [
            (W * (1 + sum(x)), "The three returns are added and applied once. Each year's return works on the value at the start of that "
                               "year."),
            (W * (1 + m), "Only one year of average growth is counted. The money was invested for three years."),
            (W * prod * (1 + m), "One extra year of growth is included."),
        ])
        feller = _velg(svar, kand)
        _siffer(svar, lambda rd: W * vekst_(rd))
        q = (f"<p>{fond} advertises an average return of {_ep(m)} a year over the last three years. The number is the arithmetic average "
             f"of {liste}, in that order. You put {_nok(W)} into the fund at the start and left it there.</p>"
             "<p>What is your money worth after the three years?</p>")
        kort = (f"<p><b>{_nok(svar)}.</b> {tall(W)} × {fakt} = {tall(W)} × {tall(prod, 5)}. The average of {_ep(m)} is not what your money "
                "earned.</p>")
        _stem(W * rund(prod, 5), svar, 0)
        full = (HVA_SNITT
                + f"<p><b>Step 1: grow one krone.</b> {fakt} = {tall(prod, 5)}.</p>"
                  f"<p><b>Step 2: scale it up.</b> {tall(W)} × {tall(prod, 5)} = <b>{_nok(svar)}</b>.</p>"
                  f"<p><b>Step 3: what you earned per year.</b> {tall(prod, 5)}<sup>1/3</sup> − 1 = {_pct(g)}. This is the geometric "
                  f"average.</p>"
                  f"<p><b>Check.</b> The geometric average, {_pct(g)}, must lie below the arithmetic one, {_ep(m)}. The more the returns "
                  f"jump, the larger the gap. With {_ep(m)} every year you would have had {_nok(W * (1 + m) ** 3)}.</p>"
                  "<p><b>Remember:</b> an end value always comes from multiplying the yearly factors.</p>")
        return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(**KRONER))
    med = sorted(x)
    if form == "geo":
        kand = _bland(r, [
            (m, "This is the arithmetic average. It ignores that a loss and a gain of the same size do not cancel.")], [
            (prod - 1, f"This is the total return over {_ord(n)} years. A root is needed to get a rate per year."),
            ((prod - 1) / n, f"The total return is divided by {n}. A constant yearly return compounds, so take a root instead."),
            (prod ** (1 / (n - 1)) - 1, f"The root is taken over {_ord(n - 1)} years. There are {_ord(n)} returns."),
        ])
        feller = _velg(g, kand, mind=0.0008)
        _siffer(g, lambda rd: vekst_(rd) ** (1 / n) - 1, abs_=0.0005)
        q = (f"<p>{fond} returned {liste} over the last {_ord(n)} years.</p>"
             + r.choice([f"<p>Which constant return per year would have given the same value after {_ord(n)} years?</p>",
                         "<p>What was the geometric average return per year?</p>"]))
        kort = (f"<p><b>{_pct(g)}.</b> One krone grew to {fakt} = {tall(prod, 5)}. The {_rot(n)} root minus one is the return per "
                "year.</p>")
        full = (HVA_SNITT
                + f"<p><b>Step 1: grow one krone.</b> Multiply one plus each return: {fakt} = {tall(prod, 5)}.</p>"
                  f"<p><b>Step 2: take the {_rot(n)} root.</b> {tall(prod, 5)}<sup>1/{n}</sup> = {tall(1 + g, 5)}.</p>"
                  f"<p><b>Step 3: subtract one.</b> The geometric average is <b>{_pct(g)}</b> per year.</p>"
                  f"<p><b>Check.</b> The arithmetic average is {_pct(m)}. The geometric average is never higher. The gap grows when the "
                  "returns jump a lot, as here.</p>"
                  "<p><b>Remember:</b> multiply, take the root, subtract one.</p>")
        return sporsmal(q, _alt(g, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    # arit
    midt = med[1] if n == 3 else (med[1] + med[2]) / 2
    kand = _bland(r, [
        (g, "This is the geometric average. It tells what the money earned over the whole period. The question asks for a guess for one "
            "single year.")], [
        (sum(x) / (n - 1), f"The sum is divided by {n - 1}. That correction belongs to the variance of a sample, not to the average."),
        (sum(x), "The returns are added but not divided by the number of years."),
        (midt, "This is the median, the return in the middle. An expected return gives every year the same weight."),
    ])
    feller = _velg(m, kand, mind=0.0008)
    q = (f"<p>{fond} returned {liste} over the last {_ord(n)} years. You treat each of these years as an equally likely scenario for "
         "next year.</p><p>What is your estimate of the expected return next year?</p>")
    summ = " + ".join(_ep(v) for v in x).replace("+ " + MINUS, MINUS + " ")
    kort = f"<p><b>{_pct(m)}.</b> Equally likely scenarios means a plain average: ({summ})/{n}.</p>"
    full = (HVA_SNITT
            + f"<p><b>Step 1: which average?</b> The question is about one single year ahead, with every past year as an equally likely "
              "scenario. That is the arithmetic average.</p>"
              f"<p><b>Step 2: add and divide.</b> ({summ})/{n} = {_ep(sum(x))}/{n} = <b>{_pct(m)}</b>.</p>"
              f"<p><b>Check.</b> The geometric average is {_pct(g)}. It is lower, as it always is when the returns vary. It says "
              "what the fund earned per year, not what you expect next year.</p>"
              "<p><b>Remember:</b> looking ahead one year, use the arithmetic average. Looking back over all the years, use the geometric "
              "one.</p>")
    return sporsmal(q, _alt(m, feller, _pct), kort, full, tall=tallsvar(**SKALA))


# ---------------------------------------------------------------------------
# nytte-annualisering · Fra måned, uke eller kvartal til år
# ---------------------------------------------------------------------------
HVA_ANN = ("<p><b>What it is.</b> Returns add up over time, so twelve months give twelve times the average monthly return. Risk grows "
           "more slowly, because good and bad months partly cancel. When the months are independent, the <i>variance</i> adds up. The "
           "standard deviation is its square root, so it grows with the square root of time.</p>")
H_ANN = hjelp3(
    "The question is about numbers measured over a short period, such as a month. You turn them into numbers for a year, or the other "
    "way round.",
    "With m periods in a year: annual mean = m × mean, annual variance = m × variance, annual σ = √m × σ and annual Sharpe ratio = √m × "
    "Sharpe ratio. Not on the formula sheet.",
    "<p><b>Step 1: the number of periods in a year.</b> Twelve months, four quarters or 52 weeks.</p>"
    "<p><b>Step 2: which number scales how?</b> The average return and the risk-free rate scale with the number of periods. The standard "
    "deviation scales with the square root of it.</p>"
    "<p><b>Step 3: the Sharpe ratio.</b> The top scales with m and the bottom with the root of m, so the ratio scales with the root.</p>"
    "<p><b>Watch out:</b> going from a year to a month, you divide by the root. Everything inside one formula must cover the same "
    "period.</p>")


@familie("nytte-annualisering", tema="nytte", antall=8, tittel="From monthly to annual return, risk and Sharpe ratio", hjelp=H_ANN)
@_former("nytte-annualisering", ["opp", "opp", "ned", "ned", "sharpe", "sharpe", "full", "full"])
def _(r, form):
    fond = r.choice(ETT)
    if form == "opp":
        navn, m, en, rot = r.choice([("monthly", 12, "month", "√12"), ("weekly", 52, "week", "√52"), ("quarterly", 4, "quarter", "√4")])
        s = {12: r.randrange(32, 79), 52: r.randrange(16, 38), 4: r.randrange(65, 135)}[m] / 1000
        mu = {12: r.randrange(6, 13), 52: r.randrange(2, 4), 4: r.randrange(18, 34)}[m] / 1000
        svar = s * sqrt(m)
        kand = _bland(r, [
            (s * m, f"The standard deviation is multiplied by {m}. That is the rule for the average return. Good and bad periods partly "
                    "cancel, so risk grows more slowly.")], [
            (s, f"This is still the number for one {en}. It has not been scaled."),
            (s * s * m, "This is the annual variance. The square root is missing."),
            (s / sqrt(m), f"The standard deviation is divided by {rot}. Going from a short period to a year, the risk must grow."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        q = (f"<p>The {navn} returns of {fond} have an average of {_ep(mu)} and a standard deviation of {_ep(s)}. The returns are "
             f"independent from one {en} to the next.</p><p>What is the annual standard deviation?</p>")
        rt = _et(sqrt(m), 0, 4)
        _stem(s * 100 * rund(sqrt(m), 4), svar * 100)
        kort = f"<p><b>{_pct(svar)}.</b> The standard deviation scales with the square root of time: {_ep(s)} × {rot} = {_ep(s)} × {rt}.</p>"
        full = (HVA_ANN
                + f"<p><b>Step 1: periods in a year.</b> There are {m} {en}s in a year.</p>"
                  f"<p><b>Step 2: the annual variance.</b> {m} × {_et(s)}² = {_et(m * s * s, 0, 6)}.</p>"
                  f"<p><b>Step 3: the root.</b> √{_et(m * s * s, 0, 6)} = <b>{_pct(svar)}</b>. In one step: {_ep(s)} × {rot} = {_ep(s)} × "
                  f"{rt}.</p>"
                  f"<p><b>Check.</b> The average return scales with {m}: {m} × {_ep(mu)} = {_ep(m * mu)}. An annual average of {_ep(m * mu)} "
                  f"with a risk of {_pct(svar, 1)} is normal for a fund. With {m} times the risk you would get {_ep(s * m)}, which is "
                  "not.</p>"
                  f"<p><b>Remember:</b> mean times {m}, standard deviation times {rot}.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "ned":
        sa = r.choice([14, 15, 16, 18, 19, 20, 24, 25, 26, 28]) / 100
        svar = sa / sqrt(12)
        kand = _bland(r, [
            (sa / 12, "The target is divided by 12. That is the rule for the average return. The standard deviation follows the square root "
                      "of time.")], [
            (sa, "The annual target is used on monthly data as it stands. Solver would then allow far too much risk."),
            (sa * sqrt(12), "The target is multiplied by the root of 12. A month is shorter than a year, so its risk must be lower."),
            (sa * sa / 12, "This is the monthly variance. The square root is missing."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        q = r.choice([
            f"<p>You have monthly returns for ten funds in Excel and want a portfolio with an <i>annual</i> standard deviation of {_ep(sa)}. "
            "The returns are independent from month to month.</p><p>Which standard deviation must you give Solver as the target for the "
            "monthly data?</p>",
            f"<p>A pension fund allows an annual standard deviation of {_ep(sa)}. The risk system works with monthly returns, which are "
            "independent from month to month.</p><p>Which monthly standard deviation does the limit correspond to?</p>"])
        _stem(sa * 100 / rund(sqrt(12), 4), svar * 100)
        kort = f"<p><b>{_pct(svar)}.</b> From a year to a month you divide by the root of 12: {_ep(sa)}/√12 = {_ep(sa)}/{tall(sqrt(12), 4)}.</p>"
        full = (HVA_ANN
                + "<p><b>Step 1: periods in a year.</b> Twelve months.</p>"
                  f"<p><b>Step 2: the direction.</b> You go from a long period to a short one, so the number must become smaller. Divide by "
                  "√12.</p>"
                  f"<p><b>Step 3: calculate.</b> {_ep(sa)}/{tall(sqrt(12), 4)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Scale back: {_pct(svar)} × √12 = {_ep(sa)}. Dividing by 12 would give {_pct(sa / 12)}. Over a year that is "
                  f"only {_pct(sa / 12 * sqrt(12))}, far below the target.</p>"
                  "<p><b>Remember:</b> the target and the data must cover the same period before you press Solve.</p>")
        _stem(rund(svar * 100, 3) * sqrt(12), sa * 100, 2)
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "sharpe":
        Sm = r.randrange(9, 27) / 100
        svar = Sm * sqrt(12)
        baklengs = r.random() < 0.4
        if baklengs:
            Sa = r.choice([0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.8])
            svar = Sa / sqrt(12)
            kand = _bland(r, [
                (Sa / 12, "The ratio is divided by 12. The top scales with 12 but the bottom with the root of 12, so the ratio scales with "
                          "the root.")], [
                (Sa, "The Sharpe ratio is left unchanged. It has no unit, but it still depends on the length of the period."),
                (Sa * sqrt(12), "The ratio is multiplied by the root of 12. Over a month there is less return for each unit of risk, so the "
                                "number must fall."),
                (sqrt(Sa / 12), "The root is taken of the whole ratio. Only the number of months goes under the root."),
            ])
            q = (f"<p>{fond} has an annual Sharpe ratio of {_et(Sa, 2)}. The monthly returns are independent.</p><p>What is the Sharpe ratio "
                 "measured on monthly returns?</p>")
            kort = f"<p><b>{tall(svar, 3)}.</b> The Sharpe ratio scales with the square root of time: {_et(Sa, 2)}/√12.</p>"
            steg3 = (f"<p><b>Step 3: the direction.</b> From a year to a month, divide: {_et(Sa, 2)}/{tall(sqrt(12), 4)} = "
                     f"<b>{tall(svar, 3)}</b>.</p>")
            _stem(Sa / rund(sqrt(12), 4), svar)
        else:
            kand = _bland(r, [
                (Sm * 12, "The ratio is multiplied by 12. The top scales with 12, but the bottom scales too, with the root of 12.")], [
                (Sm, "The Sharpe ratio is left unchanged. It has no unit, but it still depends on the length of the period."),
                (Sm / sqrt(12), "The ratio is divided by the root of 12. Over a year the return outgrows the risk, so the number must rise."),
                (sqrt(Sm * 12), "The root is taken of the whole product. Only the number of months goes under the root."),
            ])
            q = (f"<p>{fond} has a Sharpe ratio of {_et(Sm, 2)} measured on monthly returns. The returns are independent from month to month."
                 "</p><p>What is the annual Sharpe ratio?</p>")
            kort = f"<p><b>{tall(svar, 3)}.</b> The Sharpe ratio scales with the square root of time: {_et(Sm, 2)} × √12.</p>"
            steg3 = (f"<p><b>Step 3: from a month to a year.</b> {_et(Sm, 2)} × {tall(sqrt(12), 4)} = <b>{tall(svar, 3)}</b>.</p>")
            _stem(Sm * rund(sqrt(12), 4), svar)
        feller = _velg(svar, kand, mind=0.0015)
        full = (HVA_ANN
                + "<p><b>Step 1: the top of the ratio.</b> The average return above the risk-free rate is twelve times as large over a year as over a month.</p>"
                  "<p><b>Step 2: the bottom.</b> The standard deviation is only √12 times as large. The ratio therefore changes by 12/√12 = "
                  "√12.</p>" + steg3
                + "<p><b>Check.</b> The annual number must be the larger of the two. Over a longer period, luck evens out and the reward "
                  "stands out more clearly from the risk.</p>"
                  "<p><b>Remember:</b> compare Sharpe ratios only when they are measured over the same length of time.</p>")
        return sporsmal(q, _alt(svar, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))

    # full: månedlig snitt, σ og risikofri rente til årlig Sharpe-rate
    mu, s, rf = r.randrange(7, 15) / 1000, r.randrange(35, 71, 5) / 1000, r.choice([0.0015, 0.002, 0.0025, 0.003])
    Sm = (mu - rf) / s
    svar = Sm * sqrt(12)
    if not 0.25 < svar < 0.95:
        raise Avvis("urealistisk Sharpe-rate")
    kand = _bland(r, [
        (Sm, "This is the monthly Sharpe ratio. It has not been scaled to a year.")], [
        (mu / s * sqrt(12), "The risk-free rate is not subtracted. The Sharpe ratio measures the return on top of it."),
        (Sm * 12, "The monthly ratio is multiplied by 12. The return scales with 12, but the risk scales too, with the root of 12."),
        ((mu - 12 * rf) / s * sqrt(12), "The annual risk-free rate is subtracted from a monthly return. Both must cover one month."),
    ])
    feller = _velg(svar, kand, mind=0.0015)
    _godta(svar, rund(Sm, 3) * sqrt(12), abs_=0.0006)
    q = (f"<p>Monthly data for {fond}:</p>"
         + _tab(["", "Per month"], [["Average return", _ep(mu, 1)], ["Standard deviation", _ep(s, 1)], ["Risk-free rate", _ep(rf, 2)]])
         + "<p>The returns are independent from month to month. What is the annual Sharpe ratio?</p>")
    kort = (f"<p><b>{tall(svar, 3)}.</b> Monthly: ({_ep(mu, 1)} − {_ep(rf, 2)})/{_ep(s, 1)} = {tall(Sm, 4)}. Times √12 = {tall(svar, 3)}.</p>")
    _stem(rund(Sm, 4) * rund(sqrt(12), 4), svar)
    _stem((12 * mu - 12 * rf) / rund(s * sqrt(12), 5), svar)
    full = (HVA_ANN
            + "<p>The Sharpe ratio is the return on top of the risk-free rate, per unit of risk. It is on the formula sheet. The scaling to "
              "a year is not.</p>"
              f"<p><b>Step 1: the monthly Sharpe ratio.</b> ({_ep(mu, 1)} − {_ep(rf, 2)})/{_ep(s, 1)} = {tall(Sm, 4)}. All three numbers cover one "
              "month.</p>"
              f"<p><b>Step 2: to a year.</b> {tall(Sm, 4)} × {tall(sqrt(12), 4)} = <b>{tall(svar, 3)}</b>.</p>"
              f"<p><b>Check.</b> Annualise first instead. The mean is 12 × {_ep(mu, 1)} = {_ep(12 * mu)} and the risk-free rate 12 × "
              f"{_ep(rf, 2)} = {_ep(12 * rf)}. The standard deviation is {_ep(s, 1)} × √12 = {_pct(s * sqrt(12))}. The ratio is ({_ep(12 * mu)} − "
              f"{_ep(12 * rf)})/{_pct(s * sqrt(12))} = {tall(svar, 3)} again.</p>"
              "<p><b>Remember:</b> mean and risk-free rate times 12, standard deviation times √12, Sharpe ratio times √12.</p>")
    return sporsmal(q, _alt(svar, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))


# ---------------------------------------------------------------------------
# nytte-rang · Nytten av hvert fond og rangeringen for to investorer
# ---------------------------------------------------------------------------
HVA_NYTTE = ("<p><b>What it is.</b> A utility score puts one number on return and risk together. It starts with the expected return and "
             "takes away a penalty for risk. The penalty is half the variance times A, the risk aversion. The higher the A, the more one "
             "unit of variance costs. When all the money must go into one fund, you pick the fund with the highest score.</p>")
H_RANG = hjelp3(
    "The question is about an investor who must put all the money in one place. You score every alternative with the utility function and "
    "rank the scores.",
    "U = E(r) − ½Aσ², on the formula sheet. E(r) is the expected return, σ the standard deviation and A the risk aversion. Money without "
    "risk has U = r<sub>f</sub>. With another utility function you use exactly the one that is given.",
    "<p><b>Step 1: decimals.</b> Write returns and risk as decimal numbers, not as percent numbers.</p>"
    "<p><b>Step 2: is it σ or σ²?</b> Square the standard deviation. If the table gives the variance, it is already squared.</p>"
    "<p><b>Step 3: score each alternative.</b> Expected return minus half of A times the variance. Repeat for each investor.</p>"
    "<p><b>Step 4: rank.</b> The highest score comes first.</p>"
    "<p><b>Watch out:</b> a negative score is allowed. It only says that the risk costs more than the expected return is worth.</p>")


def _fondtab(navn, E, s, varians=False, mind=0):
    if varians:
        return _tab(["Fund", "E(r)", "σ²"], [[n, _ep(e, mind), _et(x * x, 4)] for n, e, x in zip(navn, E, s)])
    return _tab(["Fund", "E(r)", "σ"], [[n, _ep(e, mind), _ep(x)] for n, e, x in zip(navn, E, s)])


def _rekke(navn, verdier):
    """Kortnavnene sortert fra høyest til lavest verdi."""
    return [n for n, _ in sorted(zip(navn, verdier), key=lambda t: -t[1])]


@familie("nytte-rang", tema="nytte", antall=10, tittel="Rank funds by utility for two investors", hjelp=H_RANG)
@_former("nytte-rang", ["to", "to", "to", "bank", "bank", "tall", "tall", "varians", "annen", "annen"])
def _(r, form):
    navn, E, s = _tre(r)
    k = [_kf(n) for n in navn]
    p, p2 = _folk(r, 2)
    if form in ("to", "bank"):
        A1, A2 = r.choice([(1, 4), (2, 4), (2, 5), (2, 6), (3, 6), (1, 3), (2, 8), (3, 8)])
        if form == "bank":
            navn, E, s = navn[1:], E[1:], s[1:]
            rf = _rf(r, 4, 8)
            navn, k = ["Bank deposit"] + navn, ["bank"] + k[1:]
            E, s = [rf] + E, [0.0] + s
        U1, U2 = [e - A1 / 2 * x * x for e, x in zip(E, s)], [e - A2 / 2 * x * x for e, x in zip(E, s)]
        for U in (U1, U2):
            v = sorted(U)
            if min(b - a for a, b in zip(v, v[1:])) < 0.0025:
                raise Avvis("for liten forskjell i nytte")
        r1, r2 = _rekke(k, U1), _rekke(k, U2)
        if r1 == r2:
            raise Avvis("samme rangering for begge")

        def par(a, b):
            return f"{p.n}: {', '.join(a)}<br>{p2.n}: {', '.join(b)}"
        u1 = _rekke(k, [e - A1 * x * x for e, x in zip(E, s)])
        u2 = _rekke(k, [e - A2 * x * x for e, x in zip(E, s)])
        etterE, etterS = _rekke(k, E), _rekke(k, [-x for x in s])
        forslag = [
            (par(r2, r1), f"The two investors are swapped. {p2.n} has the higher risk aversion, so the penalty for risk is larger for "
                          f"{p2.o}."),
            (par(u1, u2), "The ½ is left out, so the variance is punished twice as hard as the utility function says."),
            (par(etterE, etterE), "Both rankings follow the expected return alone. The risk must cost something for a risk-averse investor."),
            (par(etterS, etterS), "Both rankings go from the lowest to the highest risk. The expected return counts as well."),
            (par(r1, r1), f"Both get the same ranking. {p2.n} has another risk aversion, so the penalties must be calculated again."),
            (par(r2, r2), f"Both get the same ranking. {p.n} has another risk aversion, so the penalties must be calculated again."),
        ]
        rett = par(r1, r2)
        valgt, brukt = [], {rett}
        for t, f in _bland(r, [], forslag[:2]) + _bland(r, [], forslag[2:]):
            if t not in brukt:
                valgt.append(F(t, f))
                brukt.add(t)
        if len(valgt) < 3:
            raise Avvis("for få ulike rangeringer")
        hva = ("one of these three alternatives" if form == "bank" else "one of these three funds")
        tab = (_tab(["Alternative", "E(r)", "σ"], [[n, _ep(e), _ep(x)] for n, e, x in zip(navn, E, s)]) if form == "bank"
               else _fondtab(navn, E, s))
        q = (f"<p>{p.n} has risk aversion A = {A1} and {p2.n} has A = {A2}. Both use the utility function U = E(r) − ½Aσ². Each of them must "
             f"put all the money in {hva}:</p>{tab}<p>How do they rank the alternatives, from best to worst?</p>")
        vis = lambda U: _og([f"{n} {_u(u)}" for n, u in zip(k, U)])   # noqa: E731
        kort = (f"<p><b>{p.n}: {', '.join(r1)}. {p2.n}: {', '.join(r2)}.</b> Scores for {p.n}: {vis(U1)}. For {p2.n}: {vis(U2)}.</p>")
        linjer = "".join(
            f"<li>{n}: {_et(e)} − ½ × {A1} × {_et(x)}² = {_u(a)} for {p.n} and {_et(e)} − ½ × {A2} × {_et(x)}² = {_u(b)} for {p2.n}.</li>"
            for n, e, x, a, b in zip(navn, E, s, U1, U2) if x > 0)
        bank = (f"<li>Bank deposit: no risk, so the score is the rate itself, {_u(E[0])}, for both.</li>" if form == "bank" else "")
        full = (HVA_NYTTE
                + "<p><b>Step 1: score each alternative.</b> Use decimals.</p><ul>" + bank + linjer + "</ul>"
                  f"<p><b>Step 2: rank the scores.</b> {p.n}: <b>{', '.join(r1)}</b>. {p2.n}: <b>{', '.join(r2)}</b>.</p>"
                  f"<p><b>Check.</b> Compare the two rankings. {p2.n} has the higher A, so the risky alternatives must fall or stay where they "
                  f"are when you go from {p.n} to {p2.n}. No risky alternative can climb past a safer one.</p>"
                  "<p><b>Remember:</b> a higher A moves the ranking towards the safer alternatives. The expected returns count the same for "
                  "everyone.</p>")
        return sporsmal(q, [R(rett)] + valgt[:3], kort, full)

    A = r.choice([1, 2, 3, 4, 5, 6])
    if form == "annen":
        a, b = r.choice([(1.5, 0.35), (1.2, 0.3), (0.8, 0.4), (1.4, 0.25), (0.5, 0.2), (2, 0.6), (1.6, 0.3)])
    else:
        a, b = 1, 0.5
    U = [a * e - b * A * x * x for e, x in zip(E, s)]
    i = max(range(3), key=lambda j: U[j])
    v = sorted(U)
    if v[2] - v[1] < 0.0025 or U[i] < 0.004:
        raise Avvis("for liten forskjell i nytte, eller negativ nytte av det beste")
    if i != r.choice([0, 1, 1, 2]):
        raise Avvis("det midterste fondet skal vinne omtrent halvparten av gangene")
    u0, u1 = [j for j in range(3) if j != i]
    andre = [(U[u1], f"This is the score of {navn[u1]}. Another fund scores higher."),
             (U[u0], f"This is the score of {navn[u0]}. Another fund scores higher.")]
    slutt = f"<p>What is the utility of the fund {p.s} ranks first? Answer with a decimal number.</p>"
    if form == "annen":
        ft = f"U = {_et(a)}E(r) − {_et(b)}Aσ²"
        kand = _bland(r, [
            (max(e - 0.5 * A * x * x for e, x in zip(E, s)), "This is the highest score with the standard function, E(r) − ½Aσ². Use the "
                                                             "function in the question.")], [
            (max(e - b * A * x * x for e, x in zip(E, s)), f"The factor {_et(a)} in front of the expected return is left out."),
            (max(a * e - b * x * x for e, x in zip(E, s)), "The risk aversion A is left out of the penalty for risk."),
            (max(a * (e - b * A * x * x) for e, x in zip(E, s)), f"The factor {_et(a)} is used on the penalty for risk as well. It belongs "
                                                                 "to the expected return only."),
        ] + andre)
        q = (f"<p>{p.n} has risk aversion A = {A} and the utility function {ft}. {_stor(p.s)} must put all {p.p} money in one of three "
             f"funds:</p>{_fondtab(navn, E, s)}{slutt}")
    else:
        kand = _bland(r, [
            (max(e - A * x * x for e, x in zip(E, s)), "The ½ is left out of the penalty. The utility function takes away <i>half</i> of A "
                                                       "times the variance.")], [
            (max(e - 0.5 * A * x ** 4 for e, x in zip(E, s)), "The numbers in the table are squared. They are variances, so they are squared "
                                                              "already.") if form == "varians" else
            (max(e - 0.5 * A * x for e, x in zip(E, s)), "The standard deviation is not squared."),
            (E[i], "This is only the expected return of the fund. The penalty for risk is missing."),
            (max(e - 0.5 * x * x for e, x in zip(E, s)), "The risk aversion A is left out of the penalty."),
        ] + andre)
        q = (f"<p>{p.n} must put all {p.p} money in one of three funds. {_stor(p.s)} has the utility function U = E(r) − ½Aσ² with risk "
             f"aversion A = {A}. The table shows the expected return and the {'variance' if form == 'varians' else 'standard deviation'} of "
             f"each fund:</p>{_fondtab(navn, E, s, form == 'varians')}{slutt}")
    feller = _velg(U[i], kand, mind=0.0012)

    def regn(j):
        v2 = _et(s[j] ** 2, 4) if form == "varians" else f"{_et(s[j])}²"
        return (f"{'' if a == 1 else _et(a) + ' × '}{_et(E[j])} − {'½' if form != 'annen' else _et(b)} × {A} × {v2} = {_u(U[j])}")
    kort = f"<p><b>{_u(U[i])}.</b> {navn[i]} scores highest: {regn(i)}. The others score {_u(U[u0])} and {_u(U[u1])}.</p>"
    full = (HVA_NYTTE
            + (f"<p>Here the utility function is {ft}, not the usual one. The steps are the same, with the factors that are given.</p>"
               if form == "annen" else "")
            + "<p><b>Step 1: score each fund.</b> Use decimals."
            + (" The table gives the variance, so do not square again." if form == "varians" else "") + "</p><ul>"
            + "".join(f"<li>{navn[j]}: {regn(j)}.</li>" for j in range(3)) + "</ul>"
              f"<p><b>Step 2: rank.</b> From best to worst: {', '.join(_rekke(navn, U))}. The first one scores <b>{_u(U[i])}</b>.</p>")
    if form == "annen":
        full += (f"<p><b>Check.</b> Divide the whole function by {_et(a)}. It becomes E(r) − {_et(b / a, 0, 4)}Aσ² and ranks the funds in the "
                 f"same way. The usual function has ½ in that place, so risk costs {p.n} {'less' if b / a < 0.5 else 'more'} than usual.</p>"
                 "<p><b>Remember:</b> put the numbers into the function you are given. The highest score wins.</p>")
    else:
        full += (f"<p><b>Check.</b> Read the score as a rate. {navn[i]} is worth as much to {p.n} as a safe {_ep(U[i])}. That must be lower "
                 f"than its expected return of {_ep(E[i])}, because {p.s} dislikes risk.</p>"
                 "<p><b>Remember:</b> variance times A, take half of it and subtract from the expected return. The highest score wins.</p>")
    return sporsmal(q, _alt(U[i], feller, _u), kort, full, tall=tallsvar(**TALL))


# ---------------------------------------------------------------------------
# nytte-likegyldig · A, E(r) eller σ som gjør investoren likegyldig
# ---------------------------------------------------------------------------
HVA_LIK = ("<p><b>What it is.</b> An investor is indifferent when two alternatives give the same utility. The riskier one offers more "
           "expected return and costs more in risk. For one level of risk aversion these two effects cancel exactly. Investors below that "
           "level take the riskier alternative. Investors above it take the safer one.</p>")
H_LIK = hjelp3(
    "The question is about the point where two alternatives are equally good for an investor. You set the two utilities equal and solve "
    "for the number that is missing.",
    "E(r<sub>1</sub>) − ½Aσ<sub>1</sub>² = E(r<sub>2</sub>) − ½Aσ<sub>2</sub>². Solved for A: A = 2[E(r<sub>1</sub>) − "
    "E(r<sub>2</sub>)]/(σ<sub>1</sub>² − σ<sub>2</sub>²). A risk-free alternative has utility r<sub>f</sub> and no variance. Not on the "
    "formula sheet.",
    "<p><b>Step 1: write down both utilities.</b> Expected return minus half of A times the variance. For a risk-free alternative it is just "
    "the rate.</p>"
    "<p><b>Step 2: set them equal.</b> Gather the returns on one side and the variances on the other.</p>"
    "<p><b>Step 3: solve</b> for the unknown: A, an expected return or a standard deviation.</p>"
    "<p><b>Watch out:</b> square each standard deviation before you subtract. The square of the difference is something else. The ½ becomes a "
    "factor 2 when it changes sides.</p>")


@familie("nytte-likegyldig", tema="nytte", antall=9, tittel="Risk aversion that makes an investor indifferent", hjelp=H_LIK)
@_former("nytte-likegyldig", ["tofond", "tofond", "tofond", "bank", "bank", "krav", "krav", "sigma", "sigma"])
def _(r, form):
    p = _folk(r, 1)[0]
    if form in ("tofond", "krav"):
        navn, E, s = _tre(r)
        i, j = r.choice([(0, 1), (0, 2), (1, 2)])
        (n1, e1, s1), (n2, e2, s2) = (navn[i], E[i], s[i]), (navn[j], E[j], s[j])
    if form == "tofond":
        dv = s2 * s2 - s1 * s1
        A = 2 * (e2 - e1) / dv
        if not 0.7 < A < 9 or abs(A - round(A)) < 0.004:
            raise Avvis("urealistisk eller for pen A")
        kand = _bland(r, [
            ((e2 - e1) / dv, "The ½ in the utility function is left out, so the risk is punished twice as hard."),
            (2 * (e2 - e1) / (s2 - s1), "The standard deviations are not squared. The penalty for risk works on the variance.")], [
            (2 * (e2 - e1) / (s2 - s1) ** 2, "The difference between the standard deviations is squared. Square each of them first and then "
                                             "subtract."),
            (2 * (e2 - e1) / (s2 * s2 + s1 * s1), "The variances are added. Both funds have a penalty, so only the difference between them "
                                                  "matters."),
        ])
        feller = _velg(A, kand, mind=0.004)
        _siffer(A, lambda rd: 2 * (e2 - e1) / rd(rd(s2 * s2) - rd(s1 * s1)), abs_=0.0006)
        kap = f"{_et(e2 - e1)}/{_et(dv)}"
        q = (f"<p>Two funds are for sale:</p>{_fondtab([n1, n2], [e1, e2], [s1, s2])}<p>An investor with the utility function U = E(r) − ½Aσ² "
             "must put all the money in one of them. For which risk aversion A are the two funds equally good?</p>")
        kort = (f"<p><b>A = {tall(A, 3)}.</b> A = 2 × ({_ep(e2)} − {_ep(e1)})/({_et(s2)}² − {_et(s1)}²) = 2 × {kap}.</p>")
        full = (HVA_LIK
                + f"<p><b>Step 1: set the utilities equal.</b> {_et(e2)} − ½A × {_et(s2)}² = {_et(e1)} − ½A × {_et(s1)}².</p>"
                  f"<p><b>Step 2: gather the terms.</b> {_kf(n2)} offers {_et(e2)} − {_et(e1)} = {_et(e2 - e1)} more in expected return. It "
                  f"costs ½A × ({_et(s2 * s2)} − {_et(s1 * s1)}) = ½A × {_et(dv)} more in risk.</p>"
                  f"<p><b>Step 3: solve.</b> A = 2 × {kap} = <b>{tall(A, 3)}</b>.</p>"
                  f"<p><b>Check.</b> With this A, {_kf(n1)} scores {_et(e1)} − ½ × {tall(A, 3)} × {_et(s1 * s1)} = {tall(e1 - A / 2 * s1 * s1, 4)} "
                  f"and {_kf(n2)} scores {_et(e2)} − ½ × {tall(A, 3)} × {_et(s2 * s2)} = {tall(e2 - A / 2 * s2 * s2, 4)}. They are equal.</p>"
                  f"<p>An investor with a lower A picks {n2}. One with a higher A picks {n1}.</p>"
                  "<p><b>Remember:</b> twice the difference in return over the difference in variance. Not on the formula sheet.</p>")
        A3 = rund(A, 3)
        _stem(e1 - A3 / 2 * s1 * s1, e1 - A / 2 * s1 * s1, 4)
        _stem(e2 - A3 / 2 * s2 * s2, e2 - A / 2 * s2 * s2, 4)
        return sporsmal(q, _alt(A, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))

    if form == "krav":
        A = r.choice([2, 3, 4, 5, 6])
        U1 = e1 - A / 2 * s1 * s1
        svar = U1 + A / 2 * s2 * s2
        if not (e1 + 0.01 < svar < 0.2) or U1 < 0.005:
            raise Avvis("urealistisk krav")
        kand = _bland(r, [
            (e1 + A * (s2 * s2 - s1 * s1), "The ½ is left out, so the extra risk is paid twice."),
            (e1 + A / 2 * s2 * s2, f"The penalty for risk in {_kf(n1)} is forgotten. The investor compares two risky funds, so only the "
                                   "<i>extra</i> risk must be paid for.")], [
            (e1 + A / 2 * (s2 - s1) ** 2, "The difference between the standard deviations is squared. Square each of them first and then "
                                          "subtract."),
            (e1 * s2 / s1, "The expected return is scaled up with the standard deviation. The utility function charges for variance, with A as "
                           "the price."),
            (A / 2 * s2 * s2, f"This is only the penalty for risk in {_kf(n2)}. The utility {p.s} must reach is missing."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        q = (f"<p>{p.n} has the utility function U = E(r) − ½Aσ² with A = {A} and must put all {p.p} money in one fund. {_stor(p.s)} considers "
             f"{n1}, with an expected return of {_ep(e1)} and a standard deviation of {_ep(s1)}. {n2} has a standard deviation of "
             f"{_ep(s2)}.</p><p>Which expected return must {n2} have to be just as good for {p.o}?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> {_kf(n1)} scores {_et(e1)} − ½ × {A} × {_et(s1)}² = {_u(U1)}. Add the penalty for {_kf(n2)}: "
                f"½ × {A} × {_et(s2)}² = {_u(A / 2 * s2 * s2)}.</p>")
        full = (HVA_LIK.replace("For one level of risk aversion these two effects cancel exactly. Investors below that "
                                "level take the riskier alternative. Investors above it take the safer one.",
                                "Here the risk aversion is known. You look for the expected return that makes up for the extra risk.")
                + f"<p><b>Step 1: the score to match.</b> {_kf(n1)}: {_et(e1)} − ½ × {A} × {_et(s1)}² = {_u(U1)}.</p>"
                  f"<p><b>Step 2: the penalty in {_kf(n2)}.</b> ½ × {A} × {_et(s2)}² = {_u(A / 2 * s2 * s2)}.</p>"
                  f"<p><b>Step 3: solve.</b> E(r) − {_u(A / 2 * s2 * s2)} = {_u(U1)}, so E(r) = {_u(U1)} + {_u(A / 2 * s2 * s2)} = "
                  f"<b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> {_kf(n2)} must offer more than {_kf(n1)}. The extra is {_ep(svar - e1)}, which is ½ × {A} × ({_et(s2 * s2)} − "
                  f"{_et(s1 * s1)}), the price of the extra variance.</p>"
                  "<p><b>Remember:</b> required return = the utility you must reach + ½Aσ² of the new fund. Not on the formula sheet.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    fond = r.choice(ETT)
    e, sd = _ett(r, 6, 14, 14, 32)
    rf = _rf(r)
    if form == "bank":
        A = 2 * (e - rf) / (sd * sd)
        if not 0.8 < A < 9 or abs(A - round(A)) < 0.004:
            raise Avvis("urealistisk eller for pen A")
        kand = _bland(r, [
            ((e - rf) / (sd * sd), "The ½ in the utility function is left out. This A would make the fund the best place for <i>all</i> the money, "
                                   "not equal to the bank deposit."),
            (2 * e / (sd * sd), "The risk-free rate is left out. The bank deposit also has utility: the rate itself.")], [
            (2 * (e - rf) / sd, "The standard deviation is not squared. The penalty for risk works on the variance."),
            ((e - rf) / sd, "This is the Sharpe ratio of the fund. It says nothing about the investor."),
        ])
        feller = _velg(A, kand, mind=0.004)
        A3 = rund(A, 3)
        _stem(e - A3 / 2 * sd * sd, rf, 4)
        q = (f"<p>{fond} has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. A bank deposit pays {_ep(rf)} without risk. An "
             "investor with the utility function U = E(r) − ½Aσ² must choose between all the money in the fund and all the money in the "
             "bank.</p><p>For which risk aversion A are the two choices equally good?</p>")
        kort = (f"<p><b>A = {tall(A, 3)}.</b> {_et(e)} − ½A × {_et(sd)}² = {_et(rf)}, so A = 2 × {_et(e - rf)}/{_et(sd * sd)}.</p>")
        full = (HVA_LIK
                + f"<p><b>Step 1: the two utilities.</b> The fund scores {_et(e)} − ½A × {_et(sd)}². The bank deposit has no risk, so it scores "
                  f"{_et(rf)}.</p>"
                  f"<p><b>Step 2: set them equal.</b> {_et(e)} − {_et(rf)} = ½A × {_et(sd * sd)}, so {_et(e - rf)} = ½A × {_et(sd * sd)}.</p>"
                  f"<p><b>Step 3: solve.</b> A = 2 × {_et(e - rf)}/{_et(sd * sd)} = <b>{tall(A, 3)}</b>.</p>"
                  f"<p><b>Check.</b> {_et(e)} − ½ × {tall(A, 3)} × {_et(sd * sd)} = {tall(rf, 4)}, the same as the bank.</p>"
                  "<p>An investor with exactly this A would still gain from mixing. The best mix puts half the money in the fund. That beats "
                  "putting in everything or nothing.</p>"
                  "<p><b>Remember:</b> twice the risk premium over the variance. Not on the formula sheet.</p>")
        return sporsmal(q, _alt(A, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))

    # sigma: hvor høyt σ kan være før banken er like god
    A = r.choice([2, 3, 4, 5, 6, 8])
    svar = sqrt(2 * (e - rf) / A)
    if not 0.12 < svar < 0.42:
        raise Avvis("urealistisk standardavvik")
    kand = _bland(r, [
        (sqrt((e - rf) / A), "The ½ in the utility function is left out, so the risk is punished twice as hard."),
        (2 * (e - rf) / A, "This is the highest <i>variance</i>. The square root is missing.")], [
        (sqrt(2 * e / A), "The risk-free rate is left out. The bank deposit also has utility: the rate itself."),
        (sqrt(2 * (e - rf)), "The risk aversion A is left out. The more an investor dislikes risk, the less of it is accepted."),
    ])
    feller = _velg(svar, kand, mind=0.0008)
    var = 2 * (e - rf) / A
    _godta(svar, sqrt(rund(var, 4)), abs_=0.0005)
    _stem(sqrt(rund(var, 5)) * 100, svar * 100)
    q = (f"<p>{p.n} has the utility function U = E(r) − ½Aσ² with A = {A}. {_stor(p.s)} can put all {p.p} money in {fond}, which has an expected "
         f"return of {_ep(e)}, or in a bank deposit that pays {_ep(rf)} without risk.</p><p>How high can the standard deviation of the fund be "
         f"before {p.s} prefers the bank?</p>")
    kort = (f"<p><b>{_pct(svar)}.</b> {_et(e)} − ½ × {A} × σ² = {_et(rf)} gives σ² = 2 × {_et(e - rf)}/{A} = {_et(var, 4, 5)}.</p>")
    full = (HVA_LIK.replace("For one level of risk aversion these two effects cancel exactly. Investors below that level take the riskier "
                            "alternative. Investors above it take the safer one.",
                            "Here the risk aversion is known. You look for the risk that eats up the whole risk premium.")
            + f"<p><b>Step 1: the two utilities.</b> The fund scores {_et(e)} − ½ × {A} × σ². The bank deposit scores {_et(rf)}.</p>"
              f"<p><b>Step 2: set them equal.</b> ½ × {A} × σ² = {_et(e)} − {_et(rf)} = {_et(e - rf)}.</p>"
              f"<p><b>Step 3: solve.</b> σ² = 2 × {_et(e - rf)}/{A} = {_et(var, 4, 5)}, so σ = √{_et(var, 4, 5)} = <b>{_pct(svar)}</b>.</p>"
              f"<p><b>Check.</b> The penalty is ½ × {A} × {_et(var, 4, 5)} = {_et(rund(e - rf, 4))}, exactly the risk premium. With more risk than this "
              f"the penalty is larger than the premium.</p>"
              f"<p><b>Remember:</b> the limit holds for all or nothing. If {p.s} may mix, some money in the fund is always worth it as long as the "
              "expected return is above the risk-free rate.</p>")
    return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))


# ---------------------------------------------------------------------------
# nytte-ekvivalent · Sikkerhetsekvivalenten
# ---------------------------------------------------------------------------
HVA_CE = ("<p><b>What it is.</b> The certainty equivalent is the safe return that makes the investor exactly as satisfied as the risky "
          "fund. Money without risk has a utility equal to its rate. So the utility score of the fund <i>is</i> the certainty "
          "equivalent, read as a rate.</p>")
H_CE = hjelp3(
    "The question is about how much a risky fund is worth to one investor, measured in safe money.",
    "Certainty equivalent = U = E(r) − ½Aσ². A safe alternative with rate r<sub>f</sub> is as good as the fund when U = r<sub>f</sub>. The "
    "utility function is on the formula sheet, the reading as a safe rate is not.",
    "<p><b>Step 1: score the fund.</b> Expected return minus half of A times the variance.</p>"
    "<p><b>Step 2: read the score as a safe rate.</b> An investor who gets this rate without risk is just as satisfied.</p>"
    "<p><b>Step 3: turn it into what you need.</b> For an amount, let the money grow at this rate. For a required expected return, set the "
    "score equal to the risk-free rate and solve.</p>"
    "<p><b>Watch out:</b> compare the score with the risk-free rate, not the expected return with the risk-free rate. The risk has a price.</p>")


@familie("nytte-ekvivalent", tema="nytte", antall=8, tittel="Certainty equivalent of a risky fund", hjelp=H_CE)
@_former("nytte-ekvivalent", ["rente", "belop", "belop", "gebyr", "krav", "krav", "blanding", "blanding"])
def _(r, form):
    p = _folk(r, 1)[0]
    fond = r.choice(ETT)
    e, sd = _ett(r, 6, 15, 13, 30)
    A = r.choice([2, 3, 4, 5, 6])
    rf = _rf(r)
    v2 = sd * sd
    U = e - A / 2 * v2
    if form == "krav":
        svar = rf + A / 2 * v2
        if not 0.05 < svar < 0.17:
            raise Avvis("urealistisk krav")
        kand = _bland(r, [
            (rf + A * v2, "The ½ is left out, so the risk is paid twice."),
            (A / 2 * v2, "This is only the pay for the risk. The fund must also give what the bank gives.")], [
            (rf + v2 / 2, "The risk aversion A is left out. The more an investor dislikes risk, the more it must be paid for."),
            (A / 2 * v2 - rf, "The risk-free rate is subtracted. The fund must beat the bank, so the rate is added."),
            (rf + A / 2 * sd, "The standard deviation is not squared. The penalty for risk works on the variance."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        q = (f"<p>{p.n} has the utility function U = E(r) − ½Aσ² with A = {A}. {_stor(p.s)} can put all {p.p} money in a bank deposit that pays "
             f"{_ep(rf)} without risk, or all of it in {fond}, which has a standard deviation of {_ep(sd)}.</p><p>Which expected return must the "
             f"fund have to be as good as the bank for {p.o}?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> The fund is as good as the bank when E(r) − ½Aσ² = r<sub>f</sub>. E(r) = {_ep(rf)} + ½ × {A} × "
                f"{_et(sd)}² = {_ep(rf)} + {_ep(A / 2 * v2)}.</p>")
        full = (HVA_CE
                + f"<p><b>Step 1: the utility {p.s} can have for sure.</b> The bank deposit gives {_ep(rf)}.</p>"
                  f"<p><b>Step 2: the penalty for risk in the fund.</b> ½ × {A} × {_et(sd)}² = ½ × {A} × {_et(v2)} = {_ep(A / 2 * v2)}.</p>"
                  f"<p><b>Step 3: add the two.</b> E(r) = {_ep(rf)} + {_ep(A / 2 * v2)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The certainty equivalent of the fund is then {_ep(svar)} − {_ep(A / 2 * v2)} = {_ep(rf)}, the same as the bank.</p>"
                  f"<p>The risk premium {p.s} demands is {_ep(A / 2 * v2)}. With twice the standard deviation it would be four times as large, because "
                  "the variance counts.</p>"
                  "<p><b>Remember:</b> required return = risk-free rate + half of A times the variance. Not on the formula sheet.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "blanding":
        S = (e - rf) / sd
        y = S / (A * sd)
        svar = rf + S * S / (2 * A)
        if not (0.25 < y < 1.7) or abs(y - 1) < 0.08 or svar - rf < 0.004 or abs(U - svar) < 0.002:
            raise Avvis("for lite å hente på å blande")
        EC, sC = rf + y * (e - rf), y * sd
        kand = _bland(r, [
            (U, f"This is the certainty equivalent with all the money in the fund. {p.n} may mix the fund with the risk-free asset and "
                f"{'take less' if y < 1 else 'take more'} risk."),
            (EC, "This is the expected return of the best mix. The penalty for its risk is missing.")], [
            (svar - rf, "This is what the mix adds on top of the risk-free rate. The certainty equivalent is the whole safe rate."),
            (EC - A / 2 * v2, f"The penalty uses the risk of {_kf(fond)}. The mix has another risk, so scale the standard deviation with the share."),
            (EC - A / 2 * y * v2, "The share in the fund is not squared in the penalty. The standard deviation scales with the share, so the variance "
                                  "scales with its square."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        _godta(svar, rf + rund(y, 3) * (e - rf) - A / 2 * (rund(y, 3) * sd) ** 2, abs_=0.0005)
        yv, Ev, sv = rund(y, 4), rund(EC, 5), rund(sC, 5)
        _stem(rf + yv * (e - rf), EC, 5)
        _stem(yv * sd, sC, 5)
        _stem((Ev - A / 2 * sv * sv) * 100, svar * 100)
        q = (f"<p>{p.n} has the utility function U = E(r) − ½Aσ² with A = {A}. {_stor(p.s)} can combine {fond} (expected return {_ep(e)}, standard "
             f"deviation {_ep(sd)}) with a risk-free asset that pays {_ep(rf)}. {_stor(p.s)} can lend and borrow at this rate and picks the best "
             f"mix.</p><p>What is the certainty equivalent of the best mix?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> y<sup>*</sup> = {_et(e - rf)}/({A} × {_et(v2)}) = {_y(y)}. The mix has E(r) = {_pct(EC)} and σ = {_pct(sC)}. "
                f"Its utility is {_pct(svar)}.</p>")
        full = (HVA_CE
                + f"<p><b>Step 1: the best mix.</b> The share in the fund is y<sup>*</sup> = [E(r) − r<sub>f</sub>]/(Aσ²) = {_et(e - rf)}/({A} × "
                  f"{_et(v2)}) = {_et(yv, 4)}.</p>"
                  f"<p><b>Step 2: return and risk of the mix.</b> E(r) = {_ep(rf)} + {_et(yv, 4)} × {_ep(e - rf)} = {_pct(EC)}. σ = {_et(yv, 4)} × "
                  f"{_ep(sd)} = {_pct(sC)}.</p>"
                  f"<p><b>Step 3: its utility.</b> {tall(EC, 5)} − ½ × {A} × {tall(sC, 5)}² = {tall(svar, 5)}, or <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> At the best mix the utility is r<sub>f</sub> + S²/(2A), where S = {_et(e - rf)}/{_et(sd)} = {tall(S, 4)} is the "
                  f"Sharpe ratio: {_ep(rf)} + {tall(S, 4)}²/{2 * A} = {_pct(rf + rund(S, 4) ** 2 / (2 * A))}. It must beat both the bank ({_ep(rf)}) "
                  f"and everything in the fund ({_ep(U)}).</p>"
                  "<p><b>Remember:</b> first the best mix, then its utility, read as a safe rate.</p>")
        _stem(rf * 100 + rund(S, 4) ** 2 / (2 * A) * 100, svar * 100)
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "gebyr":
        svar = U - rf
        if not 0.004 < svar < 0.05:
            raise Avvis("urealistisk gebyr")
        kand = _bland(r, [
            (e - rf, "This is the whole risk premium. Part of it is needed as pay for the risk, so not all of it can go to fees."),
            (U, "This is the utility of the fund. The investor can have the risk-free rate anyway, so only the part above it can be paid "
                "away.")], [
            (e - A * v2 - rf if e - A * v2 - rf > 0 else None, "The ½ is left out, so the risk is punished twice as hard."),
            (A / 2 * v2, "This is the penalty for risk. It is what the risk costs, not what the investor can pay."),
            (e - v2 / 2 - rf, "The risk aversion A is left out of the penalty."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        q = (f"<p>{p.n} must choose between all {p.p} money in {fond} and all of it in a bank deposit that pays {_ep(rf)} without risk. The fund has an "
             f"expected return of {_ep(e)} before fees and a standard deviation of {_ep(sd)}. {p.n} has the utility function U = E(r) − ½Aσ² with "
             f"A = {A}. A yearly fee lowers the return for certain.</p><p>What is the highest yearly fee, in percent of the amount invested, that "
             f"{p.s} would accept before choosing the bank?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> The fund is worth a safe {_et(e)} − ½ × {A} × {_et(sd)}² = {_ep(U)}. The bank gives {_ep(rf)}. The fee can eat "
                "the difference.</p>")
        full = (HVA_CE
                + f"<p><b>Step 1: score the fund before fees.</b> {_et(e)} − ½ × {A} × {_et(sd)}² = {_et(e)} − {_et(A / 2 * v2)} = {_et(U)}, or "
                  f"{_ep(U)}.</p>"
                  f"<p><b>Step 2: the alternative.</b> The bank gives {_ep(rf)} for sure.</p>"
                  f"<p><b>Step 3: the room for a fee.</b> A fee is a certain loss, so it lowers the score one for one. {p.n} accepts a fee up to "
                  f"{_ep(U)} − {_ep(rf)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> With this fee the expected return is {_ep(e - svar)}. Take away the penalty of {_ep(A / 2 * v2)}: {_ep(rf)}, the "
                  "same as the bank.</p>"
                  "<p><b>Remember:</b> the certainty equivalent minus the risk-free rate is what the fund adds for this investor.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if U < 0.012:
        raise Avvis("for lav sikkerhetsekvivalent")
    if form == "rente":
        kand = _bland(r, [
            (e - A * v2, "The ½ is left out of the penalty for risk.")], [
            (e, "This is the expected return. A risk-averse investor would trade it for a lower but safe return."),
            (e - v2 / 2, "The risk aversion A is left out of the penalty."),
            (A / 2 * v2, "This is the penalty for risk alone. It must be taken away from the expected return."),
            (e - rf, "This is the risk premium. It says how much more the fund is expected to give than the bank, not what the fund is worth "
                     f"to {p.n}."),
        ])
        feller = _velg(U, kand, mind=0.0008)
        q = (f"<p>{p.n} has all {p.p} money in {fond}, with an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. {_stor(p.p)} "
             f"utility function is U = E(r) − ½Aσ² with A = {A}.</p><p>Which safe rate of return would make {p.o} exactly as satisfied as the "
             "fund?</p>")
        kort = f"<p><b>{_pct(U)}.</b> The certainty equivalent is the utility: {_et(e)} − ½ × {A} × {_et(sd)}² = {_u(U)}.</p>"
        full = (HVA_CE
                + f"<p><b>Step 1: the penalty for risk.</b> ½ × {A} × {_et(sd)}² = ½ × {A} × {_et(v2)} = {_et(A / 2 * v2)}.</p>"
                  f"<p><b>Step 2: the utility.</b> {_et(e)} − {_et(A / 2 * v2)} = {_u(U)}.</p>"
                  f"<p><b>Step 3: read it as a rate.</b> {_u(U)} is <b>{_pct(U)}</b>. A safe deposit with this rate has the same utility, because it has no "
                  "penalty.</p>"
                  f"<p><b>Check.</b> The rate must lie below the expected return of {_ep(e)}. The gap, {_ep(A / 2 * v2)}, is what {p.n} gives up to be rid "
                  "of the risk.</p>"
                  f"<p>If a bank offers more than {_ep(U)}, {p.s} prefers the bank to having everything in the fund.</p>"
                  "<p><b>Remember:</b> utility score = certainty equivalent = a safe rate.</p>")
        return sporsmal(q, _alt(U, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    W = r.choice([100, 200, 250, 300, 400, 500, 800]) * 1000
    svar = W * (1 + U)
    kand = _bland(r, [
        (W * (1 + e), "This is what the fund is expected to grow to. The money is not certain, so it is worth less than that to a risk-averse "
                      "investor.")], [
        (W * (1 + e - A * v2), "The ½ is left out of the penalty for risk."),
        (W * (1 + e - v2 / 2), "The risk aversion A is left out of the penalty."),
        (W * U, "This is only the safe gain. The question asks for the whole amount at the end of the year."),
        (W * (1 - A / 2 * v2), "Only the penalty for risk is used. The expected return is missing."),
    ])
    feller = _velg(svar, kand)
    q = (f"<p>{p.n} puts {_nok(W)} in {fond} for one year. The fund has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. "
         f"{_stor(p.p)} utility function is U = E(r) − ½Aσ² with A = {A}.</p><p>Which certain amount at the end of the year would make {p.o} exactly "
         "as satisfied?</p>")
    kort = (f"<p><b>{_nok(svar)}.</b> The fund is worth a safe rate of {_et(e)} − ½ × {A} × {_et(sd)}² = {_ep(U)}. {tall(W)} × {_et(1 + U)} = "
            f"{tall(svar)}.</p>")
    full = (HVA_CE
            + f"<p><b>Step 1: the utility of the fund.</b> {_et(e)} − ½ × {A} × {_et(sd)}² = {_et(e)} − {_et(A / 2 * v2)} = {_et(U)}.</p>"
              f"<p><b>Step 2: read it as a safe rate.</b> {_ep(U)} without risk is as good as the fund.</p>"
              f"<p><b>Step 3: let the money grow.</b> {tall(W)} × {_et(1 + U)} = <b>{_nok(svar)}</b>.</p>"
              f"<p><b>Check.</b> The fund is expected to grow to {tall(W)} × {_et(1 + e)} = {tall(W * (1 + e))}. The certain amount must be smaller. The "
              f"gap of {tall(rund(W * (1 + e)) - rund(svar))} is the price {p.n} puts on the risk.</p>"
              "<p><b>Remember:</b> certain amount = money invested × (1 + utility score).</p>")
    return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(**KRONER))


# ---------------------------------------------------------------------------
# nytte-sharpe · Sharpe-raten og fondet som skal kombineres med risikofri rente
# ---------------------------------------------------------------------------
HVA_SHARPE = ("<p><b>What it is.</b> The Sharpe ratio is the expected return above the risk-free rate, divided by the standard deviation. It "
              "tells how much you are paid for each unit of risk. When you can mix a fund with the risk-free asset, you choose the amount of "
              "risk yourself. All mixes lie on a straight line from the risk-free rate, the capital allocation line (CAL). Its slope is the "
              "Sharpe ratio. The steepest line gives the highest expected return at every level of risk.</p>")
H_SHARPE = hjelp3(
    "The question is about an investor who can mix one fund with a risk-free asset. You look for the best partner for the risk-free asset.",
    "S<sub>P</sub> = [E(r<sub>P</sub>) − r<sub>f</sub>]/σ<sub>P</sub>, on the formula sheet. It is the slope of the CAL. The best fund is the one "
    "with the highest S<sub>P</sub>, for every risk-averse investor.",
    "<p><b>Step 1: the risk premium.</b> Subtract the risk-free rate from the expected return of each fund.</p>"
    "<p><b>Step 2: divide by the standard deviation.</b> If the table gives the variance, take the square root first.</p>"
    "<p><b>Step 3: compare.</b> The highest ratio wins. Risk aversion and the utility function do not enter.</p>"
    "<p><b>Watch out:</b> the fund with the highest utility on its own can be the wrong partner. Utility ranks funds when all the money must go "
    "into one of them.</p>")


@familie("nytte-sharpe", tema="nytte", antall=10, tittel="Pick the fund to combine with the risk-free asset", hjelp=H_SHARPE)
@_former("nytte-sharpe", ["hvem", "hvem", "hvem", "tall", "tall", "varians", "krav", "krav", "mer", "mer"])
def _(r, form):
    navn, E, s = _tre(r)
    k = [_kf(n) for n in navn]
    rf = _rf(r, 3, 8)
    if min(E) - rf < 0.01:
        raise Avvis("for lav risikopremie")
    S = [(e - rf) / x for e, x in zip(E, s)]
    b = max(range(3), key=lambda j: S[j])
    v = sorted(S)
    if v[2] - v[1] < 0.02 or not 0.15 < v[0] or v[2] > 0.6:
        raise Avvis("for like Sharpe-rater")
    if form in ("tall", "varians", "hvem") and b != r.choice([0, 1, 1, 2]):
        raise Avvis("det beste fondet skal variere")
    if form in ("hvem", "tall", "varians"):
        p, p2 = _folk(r, 2)
        A1, A2 = r.choice([(2, 4), (2, 5), (2, 6), (3, 6), (3, 8), (1, 4)])
        nytte = lambda A: max(range(3), key=lambda j: E[j] - A / 2 * s[j] ** 2)   # noqa: E731
        i1, i2 = nytte(A1), nytte(A2)
        e0 = max(range(3), key=lambda j: E[j] / s[j])
    if form == "hvem":
        if i1 == i2 or (i1 == b and i2 == b):
            raise Avvis("nytten skal gi to ulike fond")
        begge = lambda j: f"Both choose {navn[j]}"   # noqa: E731
        rett = begge(b)
        forslag = [(f"{p.n} chooses {navn[i1]} and {p2.n} chooses {navn[i2]}",
                    "Each investor gets the fund with the highest utility on its own. That ranks funds when all the money must go into one of "
                    "them. Here each investor can scale the risk with the risk-free asset.")]
        rest = [(begge(2), "This is the fund with the highest expected return. It also has the most risk, so look at the return per unit of "
                           "risk.") if b != 2 else None,
                (begge(e0), "This is the fund with the highest expected return over risk. The risk-free rate must be subtracted first, because "
                            "you get it without taking any risk.") if e0 != b else None,
                (begge(0), "This is the fund with the lowest risk. You can lower the risk of any fund by holding more of the risk-free asset.")
                if b != 0 else None,
                (begge(i2), f"This is the fund {p2.n} would pick if all the money had to go into one fund. That is not the situation here.")
                if i2 != b else None,
                (begge(i1), f"This is the fund {p.n} would pick if all the money had to go into one fund. That is not the situation here.")
                if i1 != b else None,
                (f"{p.n} chooses {navn[2]} and {p2.n} chooses {navn[0]}", "Risk aversion decides how much each investor puts in the fund, not "
                                                                         "which fund. Both compare the same lines from the risk-free rate."),
                (f"{p.n} chooses {navn[b]} and {p2.n} chooses {navn[0 if b else 1]}",
                 f"The higher risk aversion of {p2.n} changes how much goes into the fund, not which fund is best."),
                ]
        valgt, brukt = [], {rett}
        for x in forslag + _bland(r, [], [x for x in rest if x]):
            if x[0] not in brukt:
                valgt.append(F(*x))
                brukt.add(x[0])
        if len(valgt) < 3:
            raise Avvis("for få feller")
        q = (f"<p>{p.n} has risk aversion A = {A1} and {p2.n} has A = {A2}. Both use the utility function U = E(r) − ½Aσ². Each of them can "
             f"combine <i>one</i> of these funds with a risk-free asset that pays {_ep(rf)}:</p>{_fondtab(navn, E, s)}"
             "<p>Which fund do they choose?</p>")
        sr = _og([f"{n} {tall(x, 3)}" for n, x in zip(k, S)])
        kort = (f"<p><b>{rett}.</b> It has the highest Sharpe ratio: {sr}. The risk aversion only decides how much each of them puts in the "
                "fund.</p>")
        full = (HVA_SHARPE
                + "<p><b>Step 1: the Sharpe ratios.</b></p><ul>"
                + "".join(f"<li>{n}: ({_ep(e)} − {_ep(rf)})/{_ep(x)} = {tall(z, 3)}.</li>" for n, e, x, z in zip(navn, E, s, S))
                + f"</ul><p><b>Step 2: choose.</b> {navn[b]} has the highest ratio, so it gives the steepest CAL. <b>Both investors combine it with "
                  "the risk-free asset.</b></p>"
                  f"<p><b>Check.</b> Alone, {navn[i1]} has the highest utility for {p.n} and {navn[i2]} for {p2.n}. That would be the answer if all the "
                  "money had to go into one fund. With the risk-free asset in the picture, compare at the same risk instead. "
                + (f"Mix {_kf(navn[b])} and the risk-free asset until the risk is {_ep(s[i2 if i2 != b else i1])}, as in "
                   f"{_kf(navn[i2 if i2 != b else i1])}. The expected return is then {_ep(rf)} + {tall(S[b], 3)} × "
                   f"{_ep(s[i2 if i2 != b else i1])} = {_pct(rf + rund(S[b], 3) * s[i2 if i2 != b else i1], 2)}, above "
                   f"{_ep(E[i2 if i2 != b else i1])}.</p>")
                + "<p><b>Remember:</b> with a risk-free asset, the Sharpe ratio picks the fund. Risk aversion picks the amount.</p>")
        return sporsmal(q, [R(rett)] + valgt[:3], kort, full)

    if form in ("tall", "varians"):
        A = r.choice([2, 3, 4, 5, 6])
        iu = nytte(A)
        andre = [j for j in range(3) if j != b]
        kand = _bland(r, [
            (E[b] / s[b], "The risk-free rate is not subtracted. Only the return above the risk-free rate is pay for risk.")], [
            (S[iu] if iu != b else None, f"This is the Sharpe ratio of {navn[iu]}, the fund with the highest utility for A = {A} on its own. Another "
                                         "fund has a higher ratio."),
            ((E[b] - rf) / s[b] ** 2, "The risk premium is divided by the variance. The Sharpe ratio uses the standard deviation."),
            (S[2] if b != 2 and iu != 2 else None, f"This is the Sharpe ratio of {navn[2]}, the fund with the highest expected return. Another fund "
                                                   "has a higher ratio."),
            (S[andre[0]], f"This is the Sharpe ratio of {navn[andre[0]]}. Another fund has a higher ratio."),
        ])
        feller = _velg(S[b], kand, mind=0.0015)
        p = _folk(r, 1)[0]
        q = (f"<p>{p.n} has risk aversion A = {A}. {_stor(p.s)} will combine one of these funds with a risk-free asset that pays {_ep(rf)}:</p>"
             f"{_fondtab(navn, E, s, form == 'varians')}<p>What is the Sharpe ratio of the fund {p.s} should choose?</p>")
        delt = (lambda j: f"({_ep(E[j])} − {_ep(rf)})/√{_et(s[j] ** 2, 4)}") if form == "varians" else (
            lambda j: f"({_ep(E[j])} − {_ep(rf)})/{_ep(s[j])}")
        kort = (f"<p><b>{tall(S[b], 3)}.</b> {navn[b]} has the highest ratio: {delt(b)}. The others have {tall(S[andre[0]], 3)} and "
                f"{tall(S[andre[1]], 3)}.</p>")
        full = (HVA_SHARPE
                + ("<p>The table gives the variance, so take the square root to get the standard deviation.</p>" if form == "varians" else "")
                + "<p><b>Step 1: the ratio of each fund.</b></p><ul>"
                + "".join(f"<li>{navn[j]}: {delt(j)} = {tall(S[j], 3)}.</li>" for j in range(3))
                + f"</ul><p><b>Step 2: choose the highest.</b> {navn[b]}, with <b>{tall(S[b], 3)}</b>.</p>"
                + (f"<p><b>Check.</b> On its own, {navn[iu]} has the highest utility for A = {A}. That does not matter here. {p.n} can reach any level of "
                   f"risk with {_kf(navn[b])} and the risk-free asset, always with a higher expected return.</p>" if iu != b else
                   f"<p><b>Check.</b> The risk aversion was not used. {_kf(navn[b])} also has the highest utility on its own for A = {A}, but that is "
                   "luck. The choice would be the same for any risk-averse investor.</p>")
                + "<p><b>Remember:</b> subtract the risk-free rate, divide by the standard deviation, choose the highest.</p>")
        return sporsmal(q, _alt(S[b], feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))

    p = _folk(r, 1)[0]
    if form == "krav":
        i = r.choice([0, 1, 1, 2])
        if not 0.2 < S[i] < 0.5:
            raise Avvis("urealistisk Sharpe-rate")
        ny = r.choice([x for x in (12, 14, 16, 18, 21, 24, 25, 28, 32, 34) if abs(x / 100 - s[i]) > 0.03]) / 100
        svar = rf + S[i] * ny
        A = r.choice([2, 3, 4, 5])
        nn = r.choice([n for n in ETT if n not in navn])
        kand = _bland(r, [
            (E[i] * ny / s[i], "The expected return is scaled up with the risk as a whole. Only the part above the risk-free rate is pay for risk.")], [
            (S[i] * ny, "This is only the required risk premium. The risk-free rate must be added."),
            (E[i] + S[i] * ny, f"The premium is added to the expected return of {_kf(navn[i])}. The line starts at the risk-free rate."),
            (E[i], "This is the same expected return as before. The new fund has another risk, so it needs another expected return."),
            (E[i] - A / 2 * s[i] ** 2 + A / 2 * ny ** 2, "This makes the utility of the two funds equal. That is the test when all the money must go "
                                                         "into one fund, not when it is mixed with the risk-free asset."),
        ])
        feller = _velg(svar, kand, mind=0.0008)
        _godta(svar, rf + rund(S[i], 3) * ny, abs_=0.0005)
        q = (f"<p>{p.n} (A = {A}) combines {navn[i]} with a risk-free asset that pays {_ep(rf)}. The fund has an expected return of {_ep(E[i])} and a "
             f"standard deviation of {_ep(s[i])}. {_stor(p.s)} considers replacing it with {nn}, which has a standard deviation of {_ep(ny)}.</p>"
             f"<p>Which expected return must {nn} have to be just as good a partner for the risk-free asset?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> The new fund needs the same Sharpe ratio, ({_ep(E[i])} − {_ep(rf)})/{_ep(s[i])} = {tall(S[i], 4)}. "
                f"{_ep(rf)} + {tall(S[i], 4)} × {_ep(ny)}.</p>")
        full = (HVA_SHARPE
                + f"<p><b>Step 1: the ratio to match.</b> {_kf(navn[i])}: ({_ep(E[i])} − {_ep(rf)})/{_ep(s[i])} = {tall(S[i], 4)}.</p>"
                  f"<p><b>Step 2: the premium for the new risk.</b> {tall(S[i], 4)} × {_ep(ny)} = {_pct(S[i] * ny)}.</p>"
                  f"<p><b>Step 3: add the risk-free rate.</b> {_ep(rf)} + {_pct(S[i] * ny)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> ({_pct(svar)} − {_ep(rf)})/{_ep(ny)} = {tall(S[i], 4)}, the same slope. The risk aversion of {p.n} was not needed.</p>"
                  f"<p>With a higher expected return than this, {nn} is the better partner for every risk-averse investor.</p>"
                  "<p><b>Remember:</b> required return = risk-free rate + Sharpe ratio × standard deviation. This is the CAL. Not on the formula "
                  "sheet.</p>")
        _stem(rund(S[i], 4) * ny * 100, S[i] * ny * 100)
        _stem(rf * 100 + rund(S[i] * ny * 100, 3), svar * 100)
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    # mer: hvor mye mer forventet avkastning ved samme risiko
    i = r.choice([j for j in range(3) if j != b])
    svar = rf + S[b] * s[i] - E[i]
    if svar < 0.006:
        raise Avvis("for liten gevinst")
    y = s[i] / s[b]
    if not 0.3 < y < 1.9:
        raise Avvis("urealistisk stort lån eller en ubetydelig andel")
    kand = _bland(r, [
        (S[b] * s[i] + rf, f"This is the expected return of the new mix. The question asks how much it is above what {_kf(navn[i])} gives.")], [
        (E[b] - E[i] if b > i else None, f"This compares the two funds as they stand. {_kf(navn[b])} has more risk, so first bring it to the same risk."),
        (E[b] / s[b] * s[i] - E[i], "The risk-free rate is not subtracted in the Sharpe ratio, so the line is drawn too steep and from the wrong "
                                    "starting point."),
        (S[b] * s[i] - E[i] if S[b] * s[i] - E[i] > 0 else None, "The risk-free rate is left out of the expected return of the mix."),
        ((S[b] - S[i]), "This is the difference between the Sharpe ratios. Multiply it by the standard deviation to get a return."),
        ((S[b] - S[i]) * s[b], f"The difference in Sharpe ratio is multiplied by the risk of {_kf(navn[b])}. The comparison is made at the risk of "
                               f"{_kf(navn[i])}."),
    ])
    feller = _velg(svar, kand, mind=0.0008)
    _godta(svar, (rund(S[b], 3) - rund(S[i], 3)) * s[i], abs_=0.0005)
    _godta(svar, rf + rund(S[b], 3) * s[i] - E[i], abs_=0.0005)
    q = (f"<p>{p.n} has all {p.p} money in {navn[i]}. A friend says that {p.s} should mix {navn[b]} with a risk-free asset that pays {_ep(rf)}, so "
         f"that the total risk is the same as today.</p>{_fondtab([navn[i], navn[b]], [E[i], E[b]], [s[i], s[b]])}"
         f"<p>How many percentage points higher is the expected return of the mix?</p>")
    kort = (f"<p><b>{_pp(svar, 3)}.</b> The mix gives {_ep(rf)} + ({_ep(E[b])} − {_ep(rf)})/{_ep(s[b])} × {_ep(s[i])} = {_pct(rf + S[b] * s[i])} at a risk "
            f"of {_ep(s[i])}. {_kf(navn[i])} gives {_ep(E[i])}.</p>")
    full = (HVA_SHARPE
            + f"<p><b>Step 1: the slope of the line.</b> {_kf(navn[b])}: ({_ep(E[b])} − {_ep(rf)})/{_ep(s[b])} = {tall(S[b], 4)}.</p>"
              f"<p><b>Step 2: the expected return at the same risk.</b> {_ep(rf)} + {tall(S[b], 4)} × {_ep(s[i])} = {_pct(rf + S[b] * s[i])}.</p>"
              f"<p><b>Step 3: compare.</b> {_pct(rf + S[b] * s[i])} − {_ep(E[i])} = <b>{_pp(svar, 3)}</b>.</p>"
              f"<p><b>Check.</b> The gain is also the difference in Sharpe ratio times the risk: ({tall(S[b], 4)} − {tall(S[i], 4)}) × {_ep(s[i])} = "
              f"{_pp((rund(S[b], 4) - rund(S[i], 4)) * s[i])}. The mix has {_y(y)} in {_kf(navn[b])}"
            + (f" and the rest in the risk-free asset.</p>" if y < 1 else f", so {p.s} borrows the part above the whole of {p.p} money.</p>")
            + f"<p>This is why the choice does not depend on risk aversion. More return at the same risk is better for everyone.</p>"
              "<p><b>Remember:</b> compare at the same risk. The highest Sharpe ratio always wins.</p>")
    _stem((rf + rund(S[b], 4) * s[i]) * 100, (rf + S[b] * s[i]) * 100)
    _stem(rund((rf + S[b] * s[i]) * 100, 3) - E[i] * 100, svar * 100)
    _stem((rund(S[b], 4) - rund(S[i], 4)) * s[i] * 100, svar * 100, 2)
    return sporsmal(q, _alt(svar, feller, lambda v: _pp(v, 3)), kort, full, tall=tallsvar(**{**SKALA, "enhet": "percentage points"}))


# ---------------------------------------------------------------------------
# nytte-ystar · y* med formelen på arket
# ---------------------------------------------------------------------------
HVA_YSTAR = ("<p><b>What it is.</b> y<sup>*</sup> is the share of your money that belongs in the risky fund. More money in the fund adds "
             "expected return at a constant pace, but the penalty for risk grows faster and faster, because the variance grows with the "
             "square of the share. At y<sup>*</sup> the last krone in the fund adds exactly as much return as it costs in risk. The rest, "
             "1 − y<sup>*</sup>, goes to the risk-free asset. If the rest is negative, it is a loan.</p>")
H_YSTAR = hjelp3(
    "The question is about how an investor splits the money between one risky fund and the risk-free asset.",
    "y = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²), on the formula sheet, for U = E(r) − ½Aσ². y is the share in the risky fund P. The "
    "share in the risk-free asset is 1 − y.",
    "<p><b>Step 1: which fund?</b> With several funds, find the one with the highest Sharpe ratio first.</p>"
    "<p><b>Step 2: the top.</b> The expected return of the fund minus the risk-free rate. If a risk premium is given, the rate is already taken "
    "out.</p>"
    "<p><b>Step 3: the bottom.</b> Risk aversion times the variance. Square the standard deviation, unless the variance is given.</p>"
    "<p><b>Step 4: what is asked?</b> The share in the fund, or what is left for the risk-free asset.</p>"
    "<p><b>Watch out:</b> the ½ in the utility function has already disappeared from this formula.</p>")


def _yfeller(e, sd, rf, A, y):
    """De vanligste feilene i formelen for y*, som (andel, tekst)."""
    v2 = sd * sd
    return [
        ((e - rf) / (0.5 * A * v2), "The ½ from the utility function is used again in the formula. It disappeared when the utility was "
                                    "maximised."),
        ((e - rf) / (A * sd), "The standard deviation is not squared. The formula divides by the variance."),
        (e / (A * v2), "The risk-free rate is not subtracted. Only the return above the risk-free rate is pay for risk."),
        ((e - rf) / v2 if A > 1 else None, "The risk aversion A is left out. This is the share for an investor with A = 1."),
    ]


@familie("nytte-ystar", tema="nytte", antall=10, tittel="Optimal share in the risky fund (y*)", hjelp=H_YSTAR)
@_former("nytte-ystar", ["fond", "fond", "bank", "bank", "velg", "velg", "velg", "varians", "premie", "to"])
def _(r, form):
    p, p2 = _folk(r, 2)
    if form == "velg":
        navn, E, s = _tre(r)
        rf = _rf(r, 3, 8)
        S = [(e - rf) / x for e, x in zip(E, s)]
        b = max(range(3), key=lambda j: S[j])
        v = sorted(S)
        A = r.choice([2, 3, 4, 5, 6])
        iu = max(range(3), key=lambda j: E[j] - A / 2 * s[j] ** 2)
        if v[2] - v[1] < 0.015 or v[0] < 0.12 or iu == b or b != r.choice([1, 1, 2]):
            raise Avvis("Sharpe og nytte skal peke på hvert sitt fond")
        e, sd, fond = E[b], s[b], navn[b]
        y = (e - rf) / (A * sd * sd)
        if not 0.2 < y < 1.9 or abs(y - 1) < 0.04:
            raise Avvis("urealistisk andel")
        annet = lambda j: (E[j] - rf) / (A * s[j] ** 2)   # noqa: E731
        kand = _bland(r, [
            (annet(iu), f"The formula is used on {navn[iu]}, the fund with the highest utility on its own. With a risk-free asset, choose the fund "
                        "by its Sharpe ratio first.")],
            _yfeller(e, sd, rf, A, y) + [
                (annet(2) if b != 2 and iu != 2 else None, f"The formula is used on {navn[2]}, the fund with the highest expected return. Choose the "
                                                           "fund by its Sharpe ratio first.")])
        feller = _velg(y, kand, mind=0.0014)
        _siffer(y, lambda rd: (e - rf) / rd(A * rd(sd * sd)), abs_=0.0006)
        q = (f"<p>{p.n} has the utility function U = E(r) − ½Aσ² with A = {A}. {_stor(p.s)} will combine <i>one</i> of these funds with a risk-free "
             f"asset that pays {_ep(rf)}:</p>{_fondtab(navn, E, s)}<p>What share of {p.p} money should {p.s} put in the fund {p.s} chooses?</p>")
        kort = (f"<p><b>{_y(y)}.</b> {navn[b]} has the highest Sharpe ratio, {tall(S[b], 3)}. y<sup>*</sup> = ({_ep(e)} − {_ep(rf)})/({A} × "
                f"{_et(sd)}²) = {_et(e - rf)}/{_et(A * sd * sd)}.</p>")
        full = (HVA_YSTAR
                + "<p><b>Step 1: choose the fund.</b> The Sharpe ratios are "
                + _og([f"{tall(x, 3)} for {_kf(n)}" for n, x in zip(navn, S)]) + f". {navn[b]} is the best partner for the risk-free asset, whatever the "
                  "risk aversion is.</p>"
                  f"<p><b>Step 2: the top of the formula.</b> {_et(e)} − {_et(rf)} = {_et(e - rf)}.</p>"
                  f"<p><b>Step 3: the bottom.</b> {A} × {_et(sd)}² = {A} × {_et(sd * sd)} = {_et(A * sd * sd)}.</p>"
                  f"<p><b>Step 4: divide.</b> {_et(e - rf)}/{_et(A * sd * sd)} = {tall(y, 4)}, so <b>{_y(y)}</b> goes into {navn[b]}"
                + (f" and {_y(1 - y)} into the risk-free asset.</p>" if y < 1 else f". {_stor(p.s)} borrows {_y(y - 1)} of {p.p} own money.</p>")
                + f"<p><b>Check.</b> The risk of the whole portfolio is {tall(y, 4)} × {_ep(sd)} = {_pct(y * sd, 2)}. At the best split it equals the "
                  f"Sharpe ratio over A: {tall(S[b], 4)}/{A} = {_pct(S[b] / A, 2)}.</p>"
                  f"<p>On its own, {navn[iu]} has the highest utility for {p.n}. That would only matter if all the money had to go into one fund.</p>"
                  "<p><b>Remember:</b> the Sharpe ratio picks the fund, then y<sup>*</sup> picks the amount.</p>")
        _stem(rund(y, 4) * sd * 100, S[b] / A * 100, 2)
        _stem(rund(S[b], 4) / A * 100, S[b] / A * 100, 2)
        return sporsmal(q, _alt(y, feller, _y), kort, full, tall=tallsvar(**ANDEL))

    fond = r.choice(ETT)
    e, sd = _ett(r)
    rf = _rf(r, 2, 8, e, sd)
    v2 = sd * sd
    if form == "to":
        A1, A2 = r.choice([(2, 5), (3, 5), (2, 8), (3, 7), (4, 8), (3, 8), (2, 6)])
        y1, y2 = (e - rf) / (A1 * v2), (e - rf) / (A2 * v2)
        svar = y1 - y2
        if not 0.15 < y2 or y1 > 1.8 or svar < 0.1:
            raise Avvis("urealistiske andeler")
        Am = (A1 + A2) / 2
        kand = _bland(r, [
            ((e - rf) / ((A2 - A1) * v2), "One formula is used with the difference in risk aversion. The share is not a straight line in A, so find "
                                          "each share first and then subtract.")], [
            (2 * svar, "The ½ from the utility function is used again in the formula. It disappeared when the utility was maximised."),
            ((e - rf) / sd * (1 / A1 - 1 / A2), "The standard deviation is not squared. The formula divides by the variance."),
            (e / v2 * (1 / A1 - 1 / A2), "The risk-free rate is not subtracted. Only the return above it is pay for risk."),
            (y1, f"This is the share of {p.n} alone. The question asks for the difference."),
            (y2, f"This is the share of {p2.n} alone. The question asks for the difference."),
        ])
        feller = _velg(svar, kand, mind=0.0014)
        _siffer(svar, lambda rd: rd((e - rf) / rd(A1 * rd(v2))) - rd((e - rf) / rd(A2 * rd(v2))), abs_=0.0006)
        q = (f"<p>{p.n} (A = {A1}) and {p2.n} (A = {A2}) both combine {fond} with a risk-free asset that pays {_ep(rf)}. The fund has an expected "
             f"return of {_ep(e)} and a standard deviation of {_ep(sd)}. Both use U = E(r) − ½Aσ² and pick the best share for themselves.</p>"
             f"<p>How many percentage points larger is {gen(p.n)} share in the fund than {gen(p2.n)}?</p>")
        kort = (f"<p><b>{_pp(svar)}.</b> {p.n}: {_et(e - rf)}/({A1} × {_et(v2)}) = {_y(y1)}. {p2.n}: {_et(e - rf)}/({A2} × {_et(v2)}) = "
                f"{_y(y2)}.</p>")
        _stem(rund(y1 * 100, 2) - rund(y2 * 100, 2), svar * 100, 2)
        full = (HVA_YSTAR
                + f"<p><b>Step 1: what is the same for both?</b> The risk premium is {_ep(e)} − {_ep(rf)} = {_ep(e - rf)}. The variance is {_et(sd)}² = "
                  f"{_et(v2)}.</p>"
                + f"<p><b>Step 2: each share.</b> {p.n}: {_et(e - rf)}/({A1} × {_et(v2)}) = {_y(y1)}. {p2.n}: {_et(e - rf)}/({A2} × {_et(v2)}) = "
                  f"{_y(y2)}.</p>"
                  f"<p><b>Step 3: subtract.</b> {_y(y1)} − {_y(y2)} = <b>{_pp(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The shares must stand in the opposite ratio of the risk aversions: {_y(y1)}/{_y(y2)} = {tall(y1 / y2, 3)} and "
                  f"{A2}/{A1} = {tall(A2 / A1, 3)}.</p>"
                  "<p>Both hold the same fund and get the same Sharpe ratio. Only the amount of risk is different.</p>"
                  "<p><b>Remember:</b> with twice the risk aversion you hold half as much in the fund.</p>")
        _stem(rund(y1, 4) / rund(y2, 4), y1 / y2, 2)
        return sporsmal(q, _alt(svar, feller, _pp), kort, full, tall=tallsvar(**{**ANDEL, "enhet": "percentage points"}))

    A = r.choice([1.5, 2, 2.5, 3, 4, 5, 6])
    y = (e - rf) / (A * v2)
    if not 0.2 < y < 2.1 or abs(y - 1) < 0.04:
        raise Avvis("urealistisk andel")
    _siffer(y, lambda rd: rd((e - rf) / rd(A * rd(v2))), abs_=0.0006)
    if form == "bank":
        svar = 1 - y
        if abs(svar) < 0.06:
            raise Avvis("for liten andel i banken")
        fy = [(1 - v if v is not None else None, t) for v, t in _yfeller(e, sd, rf, A, y)]
        kand = _bland(r, [
            (y, "This is the share in the fund. The question asks for the rest."),
            (y - 1 if y > 1 else None, "The size is the size of the loan, but a loan is a negative position in the risk-free asset.")], fy)
        feller = _velg(svar, kand, mind=0.0014)
        q = (f"<p>{p.n} has the utility function U = E(r) − ½Aσ² with A = {_et(A)} and combines {fond} with a risk-free asset that pays {_ep(rf)}. "
             f"{_stor(p.s)} can lend and borrow at that rate. The fund has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}.</p>"
             f"<p>What share of {p.p} money should {p.s} hold in the risk-free asset? A loan counts as a negative share.</p>")
        kort = (f"<p><b>{_y(svar)}.</b> y<sup>*</sup> = {_et(e - rf)}/({_et(A)} × {_et(v2)}) = {_y(y)} in the fund. The rest is 100% − {_y(y)}"
                + (", a loan" if y > 1 else "") + ".</p>")
        full = (HVA_YSTAR
                + f"<p><b>Step 1: the risk premium.</b> {_et(e)} − {_et(rf)} = {_et(e - rf)}.</p>"
                  f"<p><b>Step 2: risk aversion times variance.</b> {_et(A)} × {_et(sd)}² = {_et(A)} × {_et(v2)} = {_et(A * v2)}.</p>"
                  f"<p><b>Step 3: the share in the fund.</b> {_et(e - rf)}/{_et(A * v2)} = {tall(y, 4)}, or {_y(y)}.</p>"
                  f"<p><b>Step 4: the rest.</b> 100% − {_y(y)} = <b>{_y(svar)}</b>. "
                + ("The number is negative, so it is a loan. " + f"For every NOK 100 {p.s} owns, {p.s} borrows NOK {tall((y - 1) * 100, 2)} and puts it "
                   "all in the fund." if y > 1 else f"{_stor(p.s)} lends this part at the risk-free rate.") + "</p>"
                + f"<p><b>Check.</b> The two shares sum to 100%: {_y(y)} "
                + (f"− {_y(y - 1)}" if y > 1 else f"+ {_y(svar)}") + " = 100%.</p>"
                  "<p><b>Remember:</b> find y<sup>*</sup> first. The risk-free asset always gets 1 − y<sup>*</sup>, with the sign.</p>")
        return sporsmal(q, _alt(svar, feller, _y), kort, full, tall=tallsvar(**ANDEL))

    if form == "premie":
        kand = _bland(r, [
            ((e - 2 * rf) / (A * v2) if e - 2 * rf > 0 else None, "The risk-free rate is subtracted once more. A risk premium is already the return "
                                                                  "above the risk-free rate.")],
            [k for k in _yfeller(e, sd, rf, A, y) if "not subtracted" not in k[1]] + [
                (e / (A * v2), "The risk-free rate is added to the premium. The formula needs the premium alone.")])
        feller = _velg(y, kand, mind=0.0014)
        q = (f"<p>{fond} has a risk premium of {_ep(e - rf)} and a standard deviation of {_ep(sd)}. The risk-free rate is {_ep(rf)}. {p.n} has the "
             f"utility function U = E(r) − ½Aσ² with A = {_et(A)} and combines the fund with the risk-free asset.</p><p>What share of {p.p} money should "
             f"{p.s} put in the fund?</p>")
        steg1 = (f"<p><b>Step 1: the top of the formula.</b> The risk premium is E(r<sub>P</sub>) − r<sub>f</sub>, so it goes straight in: "
                 f"{_et(e - rf)}. The expected return is {_ep(rf)} + {_ep(e - rf)} = {_ep(e)}, but you do not need it.</p>")
    elif form == "varians":
        kand = _bland(r, [
            ((e - rf) / (A * v2 * v2) if (e - rf) / (A * v2 * v2) < 30 else None, "The variance is squared. The number in the question is already a "
                                                                                 "variance."),
            ((e - rf) / (A * sd), "The square root of the variance is used. The formula divides by the variance itself.")],
            [k for k in _yfeller(e, sd, rf, A, y) if "not squared" not in k[1]])
        feller = _velg(y, kand, mind=0.0014)
        q = (f"<p>{fond} has an expected return of {_ep(e)}. The <i>variance</i> of the return is {_et(v2, 4)}. The risk-free rate is {_ep(rf)}. {p.n} has "
             f"the utility function U = E(r) − ½Aσ² with A = {_et(A)}.</p><p>What share of {p.p} money should {p.s} put in the fund, with the rest in the "
             "risk-free asset?</p>")
        steg1 = f"<p><b>Step 1: the top of the formula.</b> {_et(e)} − {_et(rf)} = {_et(e - rf)}.</p>"
    else:
        feller = _velg(y, _bland(r, [], _yfeller(e, sd, rf, A, y)), mind=0.0014)
        q = r.choice([
            f"<p>{fond} has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. The risk-free rate is {_ep(rf)}, for both lending and "
            f"borrowing. {p.n} has the utility function U = E(r) − ½Aσ² with A = {_et(A)}.</p><p>What share of {p.p} money should {p.s} put in the "
            "fund?</p>",
            f"<p>You can combine {fond} (expected return {_ep(e)}, standard deviation {_ep(sd)}) with a risk-free asset that pays {_ep(rf)}. You can lend "
            f"and borrow at that rate. Your utility function is U = E(r) − ½Aσ² and your risk aversion is A = {_et(A)}.</p><p>What share of your money "
            "goes into the fund?</p>"])
        steg1 = f"<p><b>Step 1: the top of the formula.</b> {_et(e)} − {_et(rf)} = {_et(e - rf)}.</p>"
    du = "Your utility" in q
    hvem, eier = ("you", "your") if du else (p.s, p.p)
    kort = (f"<p><b>{_y(y)}.</b> y<sup>*</sup> = {'' if form == 'premie' else '(' + _ep(e) + ' − ' + _ep(rf) + ')/'}"
            f"{_et(e - rf) + '/' if form == 'premie' else ''}({_et(A)} × {_et(v2, 4) if form == 'varians' else _et(sd) + '²'}) = "
            f"{_et(e - rf)}/{_et(A * v2)}.</p>")
    full = (HVA_YSTAR + steg1
            + f"<p><b>Step 2: the bottom.</b> {_et(A)} × {_et(v2, 4) if form == 'varians' else _et(sd) + '² = ' + _et(A) + ' × ' + _et(v2)} = "
              f"{_et(A * v2)}."
            + (" The variance is given, so there is nothing to square." if form == "varians" else "") + "</p>"
            + f"<p><b>Step 3: divide.</b> {_et(e - rf)}/{_et(A * v2)} = {tall(y, 4)}, or <b>{_y(y)}</b>. "
            + (f"The remaining {_y(1 - y)} goes to the risk-free asset.</p>" if y < 1 else
               f"This is more than 100%, so {hvem} {'borrow' if du else 'borrows'} {_y(y - 1)} of {eier} own money at the risk-free rate.</p>")
            + f"<p><b>Check.</b> The risk of the whole portfolio is {tall(y, 4)} × {_ep(sd)} = {_pct(y * sd, 2)}. At the best split it must equal the "
              f"Sharpe ratio over A: {tall((e - rf) / sd, 4)}/{_et(A)} = {_pct((e - rf) / sd / A, 2)}.</p>"
              "<p><b>Remember:</b> risk premium over risk aversion times variance.</p>")
    _stem(rund(y, 4) * sd * 100, y * sd * 100, 2)
    _stem(rund((e - rf) / sd, 4) / A * 100, y * sd * 100, 2)
    return sporsmal(q, _alt(y, feller, _y), kort, full, tall=tallsvar(**ANDEL))


# ---------------------------------------------------------------------------
# nytte-annen · y* når nyttefunksjonen er en annen
# ---------------------------------------------------------------------------
HVA_ANNEN = ("<p><b>What it is.</b> The formula for y on the sheet holds only for U = E(r) − ½Aσ². With another utility function you find the best "
             "share yourself. Write the utility of the whole portfolio as a function of y, differentiate and set the derivative equal to zero. The "
             "derivative says what one more krone in the fund does to the utility. When it is zero, no change makes you better off.</p>")
H_ANNEN = hjelp3(
    "The question is about the best share in the risky fund when the utility function is not the usual one. The formula on the sheet does not fit.",
    "Put E(r<sub>C</sub>) = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] and σ<sub>C</sub> = yσ<sub>P</sub> into the utility function. For U = aE(r) − "
    "bσ² the best share is y<sup>*</sup> = a[E(r<sub>P</sub>) − r<sub>f</sub>]/(2bσ<sub>P</sub>²). Not on the formula sheet.",
    "<p><b>Step 1: the whole portfolio.</b> Write its expected return and its risk with y, then put them into the utility function.</p>"
    "<p><b>Step 2: differentiate with respect to y.</b> A term with y² gives 2y, a term with y³ gives 3y² and a term with y⁴ gives 4y³.</p>"
    "<p><b>Step 3: set the derivative equal to zero</b> and solve for y. Take a root if y is raised to a power.</p>"
    "<p><b>Watch out:</b> keep the factor in front of the expected return. Do not forget the factor that comes down from the exponent.</p>")


@familie("nytte-annen", tema="nytte", antall=10, tittel="y* with another utility function", hjelp=H_ANNEN)
@_former("nytte-annen", ["tall", "tall", "medA", "medA", "skjult", "tredje", "fjerde", "kvadrat", "ganger", "likning"])
def _(r, form):
    p = _folk(r, 1)[0]
    fond = r.choice(ETT)
    e, sd = _ett(r)
    rf = _rf(r, 2, 8, e, sd)
    v2, R_ = sd * sd, e - rf
    fakta = (f"{fond} has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. The risk-free rate is {_ep(rf)}, for both lending and "
             "borrowing.")
    spm = f"<p>What share of {p.p} money should {p.s} put in the fund?</p>"

    if form == "ganger":
        a, b = r.choice([(1.5, 0.3), (1.2, 0.3), (0.8, 0.25), (1.6, 0.4), (1.4, 0.35), (0.6, 0.4), (2, 0.4), (0.9, 0.3), (0.5, 0.4)])
        svar = a / (2 * b)
        kand = _bland(r, [
            (a / b, "The factor in front of the variance is compared with A alone. In the usual function there is a ½ there.")], [
            (0.5 / b, f"The factor {_et(a)} in front of the expected return is left out. It makes the return count {'more' if a > 1 else 'less'}."),
            (a, "Only the change in front of the expected return is counted. The penalty for risk has changed as well."),
            (2 * b / a, "The fraction is upside down. A lower penalty for risk must give a larger share."),
            (a + 0.5 / b, "The two changes are added. They work on each side of the same fraction, so they are multiplied."),
        ])
        feller = _velg(svar, kand, mind=0.004)
        q = (f"<p>Investors combine one risky fund with the risk-free asset. {p.n} has the usual utility function U = E(r) − ½Aσ². {_stor(p.p)} "
             f"neighbour has the same risk aversion A, but the utility function U = {_et(a)}E(r) − {_et(b)}Aσ².</p><p>How many times as large a share "
             f"does the neighbour hold in the fund?</p>")
        kort = (f"<p><b>{_et(svar, 3, 4)} times.</b> The neighbour has y = {_et(a)}[E(r<sub>P</sub>) − r<sub>f</sub>]/(2 × {_et(b)}Aσ<sub>P</sub>²). That is "
                f"{_et(a)}/{_et(2 * b)} times the usual y.</p>")
        full = (HVA_ANNEN
                + f"<p><b>Step 1: the usual share.</b> y = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²), as on the formula sheet.</p>"
                  f"<p><b>Step 2: the neighbour.</b> U = {_et(a)}[r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>)] − {_et(b)}Ay²σ<sub>P</sub>². The derivative "
                  f"is {_et(a)}[E(r<sub>P</sub>) − r<sub>f</sub>] − 2 × {_et(b)}Ayσ<sub>P</sub>². Set to zero: y = {_et(a)}[E(r<sub>P</sub>) − r<sub>f</sub>]/"
                  f"({_et(2 * b)}Aσ<sub>P</sub>²).</p>"
                  f"<p><b>Step 3: compare.</b> The neighbour's share is {_et(a)}/{_et(2 * b)} = <b>{_et(svar, 3, 4)}</b> times the usual one.</p>"
                  f"<p><b>Check.</b> Divide the neighbour's function by {_et(a)}. It becomes E(r) − ½ × {_et(2 * b / a, 0, 4)}Aσ². The neighbour acts like an "
                  f"investor with a risk aversion of {_et(2 * b / a, 0, 4)}A, which is {'lower' if svar > 1 else 'higher'}. The share in the fund must be "
                  f"{'larger' if svar > 1 else 'smaller'}.</p>"
                  "<p>The fund itself does not change. Both choose the one with the highest Sharpe ratio.</p>"
                  "<p><b>Remember:</b> the factor on the return goes on top. Twice the factor on the variance goes below.</p>")
        return sporsmal(q, _alt(svar, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))

    if form == "likning":
        prem, A, B = "E(r<sub>P</sub>) − r<sub>f</sub>", r.choice([2, 3, 4]), r.choice([20, 30, 40, 50])
        rett = f"{prem} = {A}yσ<sub>P</sub>² + {4 * B}y³σ<sub>P</sub>⁴"
        q = (f"<p>{p.n} has the utility function U = E(r) − ½ × {A}σ² − {B}σ⁴. {_stor(p.s)} combines a fund P with a risk-free asset and holds the share y "
             "in the fund.</p><p>Which equation does the best share solve?</p>")
        alt = [R(rett),
               F(f"{prem} = {_et(A / 2)}yσ<sub>P</sub>² + {B}y³σ<sub>P</sub>⁴", "The factors from the exponents are missing. The derivative of y² is 2y and "
                                                                               "the derivative of y⁴ is 4y³."),
               F(f"E(r<sub>P</sub>) = {A}yσ<sub>P</sub>² + {4 * B}y³σ<sub>P</sub>⁴", "The risk-free rate is gone. More money in the fund means less in the "
                                                                                    "risk-free asset, so you give up its rate."),
               F(f"{prem} = {_et(A / 2)}y²σ<sub>P</sub>² + {B}y⁴σ<sub>P</sub>⁴", "This sets the risk premium equal to the whole penalty. Differentiate with "
                                                                                "respect to y first.")]
        kort = (f"<p><b>{rett}.</b> The left side is what one more unit of y adds to the expected return. The right side is the derivative of the two "
                "penalties for risk.</p>")
        full = (HVA_ANNEN
                + f"<p><b>Step 1: the whole portfolio.</b> E(r<sub>C</sub>) = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] and σ<sub>C</sub> = "
                  f"yσ<sub>P</sub>. The utility is r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] − ½ × {A}y²σ<sub>P</sub>² − {B}y⁴σ<sub>P</sub>⁴.</p>"
                  f"<p><b>Step 2: differentiate.</b> The first part gives E(r<sub>P</sub>) − r<sub>f</sub>. The second gives {A}yσ<sub>P</sub>², since 2 × ½ = 1. "
                  f"The third gives 4 × {B}y³σ<sub>P</sub>⁴ = {4 * B}y³σ<sub>P</sub>⁴.</p>"
                  f"<p><b>Step 3: set to zero.</b> <b>{rett}</b>.</p>"
                  f"<p><b>Check.</b> Remove the last penalty. Then y = [E(r<sub>P</sub>) − r<sub>f</sub>]/({A}σ<sub>P</sub>²), the formula on the sheet with A = "
                  f"{A}. The extra penalty must make the share smaller.</p>"
                  "<p>There is no simple formula for y here. In Excel, let Solver maximise the utility with y as the changing cell. The choice of fund "
                  "still follows the Sharpe ratio.</p>"
                  "<p><b>Remember:</b> marginal return on the left, marginal penalty on the right.</p>")
        return sporsmal(q, alt, kort, full, hjelp=None)

    E_ = "E(r<sub>C</sub>)"
    prem = f"{_et(rf)} + {_et(R_)}y"
    if form in ("tall", "skjult"):
        a = 1 if form == "skjult" else r.choice([0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.2, 1.4, 1.5, 2])
        b = r.choice([0.4, 0.5, 0.6, 0.75, 0.8, 1, 1.2, 1.5, 1.8, 2, 2.5, 3])
        if form == "skjult" and b == 0.5 or (a, b) in ((0.25, 1), (0.25, 2)):
            raise Avvis("vanlig nytte eller tall fra eksamen")
        y = a * R_ / (2 * b * v2)
        if not 0.2 < y < 1.9 or abs(y - 1) < 0.04:
            raise Avvis("urealistisk andel")
        astr = "" if a == 1 else _et(a)
        bstr = "" if b == 1 else _et(b)
        kand = _bland(r, [
            (R_ / (b * v2), f"The formula on the sheet is used with {_et(b)} as the risk aversion. That formula belongs to a function with ½A in front "
                            "of the variance."),
            (a * R_ / (b * v2) if a != 1 else None, "The factor 2 is missing. The derivative of y² is 2y.")], [
            (R_ / (2 * b * v2) if a != 1 else None, f"The factor {_et(a)} in front of the expected return is left out."),
            (a * e / (2 * b * v2), "The risk-free rate is not subtracted. More money in the fund means less at the risk-free rate."),
            ((a * e - rf) / (2 * b * v2) if a != 1 and a * e > rf else None, f"The factor {_et(a)} is used on the expected return of the fund, but not on "
                                                                            "the risk-free rate. It belongs to the return of the whole portfolio."),
            (a * R_ / (2 * b * sd), "The standard deviation is not squared."),
            (R_ / (0.5 * b * v2) if a == 1 else None, f"The risk aversion is found by halving {_et(b)}. In the usual function ½A stands in front of the "
                                                      "variance, so double the factor instead."),
        ])
        feller = _velg(y, kand, mind=0.0014)
        _siffer(y, lambda rd: rd(rd(a * R_) / rd(2 * b * rd(v2))), abs_=0.0006)
        ft = f"U = {astr}E(r) − {bstr}σ²"
        q = f"<p>{fakta} {p.n} has the utility function {ft}.</p>{spm}"
        topp = f"{_et(a)} × {_et(R_)}" if a != 1 else _et(R_)
        kort = (f"<p><b>{_y(y)}.</b> The derivative is zero when {topp} = 2 × {_et(b)} × {_et(v2)}y. y<sup>*</sup> = {_et(a * R_)}/"
                f"{_et(2 * b * v2)}.</p>")
        full = (HVA_ANNEN
                + f"<p><b>Step 1: the utility with y.</b> The portfolio has {E_} = {prem} and σ<sub>C</sub> = {_et(sd)}y. So U = "
                  f"{astr + '(' if a != 1 else ''}{prem}{')' if a != 1 else ''} − {_et(b) + ' × ' if b != 1 else ''}{_et(v2)}y².</p>"
                  f"<p><b>Step 2: differentiate.</b> {topp} − 2 × {_et(b)} × {_et(v2)}y = {_et(a * R_) + ' − ' if a != 1 else _et(R_) + ' − '}{_et(2 * b * v2)}y.</p>"
                  f"<p><b>Step 3: set to zero.</b> y<sup>*</sup> = {_et(a * R_)}/{_et(2 * b * v2)} = {tall(y, 4)}, or <b>{_y(y)}</b>.</p>"
                  f"<p><b>Check.</b> "
                + (f"Compare with E(r) − ½Aσ². The function has ½A = {_et(b)}, so A = {_et(2 * b)}. The formula on the sheet gives {_et(R_)}/({_et(2 * b)} × "
                   f"{_et(v2)}) = {_y(y)} again." if a == 1 else
                   f"Divide the function by {_et(a)}. It becomes E(r) − {_et(b / a, 0, 4)}σ², which is the usual function with A = {_et(2 * b / a, 0, 4)}. The "
                   f"formula on the sheet gives {_et(R_)}/({_et(2 * b / a, 0, 4)} × {_et(v2)}) = {_y(R_ / (rund(2 * b / a, 4) * v2))}.") + "</p>"
                + "<p><b>Remember:</b> y<sup>*</sup> = a × risk premium/(2b × variance) for U = aE(r) − bσ².</p>")
        if a != 1:
            _stem(R_ / (rund(2 * b / a, 4) * v2) * 100, y * 100, 2)
        return sporsmal(q, _alt(y, feller, _y), kort, full, tall=tallsvar(**ANDEL))

    if form == "medA":
        a, c = r.choice([(1.5, 0.3), (1.2, 0.3), (0.8, 0.3), (1.4, 0.4), (0.6, 0.25), (2, 0.4), (1.6, 0.4), (0.9, 0.4), (1.3, 0.25), (0.7, 0.2)])
        A = r.choice([2, 3, 4, 5, 6, 8])
        y = a * R_ / (2 * c * A * v2)
        if not 0.2 < y < 1.9 or abs(y - 1) < 0.04:
            raise Avvis("urealistisk andel")
        kand = _bland(r, [
            (R_ / (A * v2), "This is the formula on the sheet. It belongs to U = E(r) − ½Aσ², not to this function."),
            (a * R_ / (c * A * v2), "The factor 2 is missing. The derivative of y² is 2y.")], [
            (R_ / (2 * c * A * v2), f"The factor {_et(a)} in front of the expected return is left out."),
            (a * R_ / (A * v2), f"The factor {_et(c)} in front of the penalty is treated as if it were ½."),
            (a * e / (2 * c * A * v2), "The risk-free rate is not subtracted. More money in the fund means less at the risk-free rate."),
            (a * R_ / (2 * c * v2) if a * R_ / (2 * c * v2) < 12 else None, "The risk aversion A is left out of the penalty for risk."),
        ])
        feller = _velg(y, kand, mind=0.0014)
        _siffer(y, lambda rd: rd(rd(a * R_) / rd(2 * c * A * rd(v2))), abs_=0.0006)
        ft = f"U = {_et(a)}E(r) − {_et(c)}Aσ²"
        q = f"<p>{fakta} {p.n} has the utility function {ft} with A = {A}.</p>{spm}"
        kort = (f"<p><b>{_y(y)}.</b> The derivative is zero when {_et(a)} × {_et(R_)} = 2 × {_et(c)} × {A} × {_et(v2)}y. y<sup>*</sup> = {_et(a * R_)}/"
                f"{_et(2 * c * A * v2)}.</p>")
        full = (HVA_ANNEN
                + f"<p><b>Step 1: the utility with y.</b> The portfolio has {E_} = {prem} and σ<sub>C</sub> = {_et(sd)}y. So U = {_et(a)}({prem}) − {_et(c)} × "
                  f"{A} × {_et(v2)}y².</p>"
                  f"<p><b>Step 2: differentiate.</b> {_et(a)} × {_et(R_)} − 2 × {_et(c)} × {A} × {_et(v2)}y = {_et(a * R_)} − {_et(2 * c * A * v2)}y.</p>"
                  f"<p><b>Step 3: set to zero.</b> y<sup>*</sup> = {_et(a * R_)}/{_et(2 * c * A * v2)} = {tall(y, 4)}, or <b>{_y(y)}</b>.</p>"
                  f"<p><b>Check.</b> With the usual function the share would be {_et(R_)}/({A} × {_et(v2)}) = {_y(R_ / (A * v2))}. Here "
                  + (f"both the return and the variance count {'more' if a > 1 else 'less'}" if (a > 1) == (c > 0.5) else
                     f"the return counts {'more' if a > 1 else 'less'} and the variance {'less' if c < 0.5 else 'more'}")
                  + f", a net factor of {_et(a)}/(2 × {_et(c)}) = "
                  f"{_et(a / (2 * c), 0, 4)}. {tall(R_ / (A * v2), 4)} × {_et(a / (2 * c), 0, 4)} = {_y(rund(R_ / (A * v2), 4) * rund(a / (2 * c), 4))}.</p>"
                  "<p><b>Remember:</b> the factor on the return goes on top. Twice the factor on the variance goes below.</p>")
        _stem(rund(R_ / (A * v2), 4) * rund(a / (2 * c), 4) * 100, y * 100, 2)
        return sporsmal(q, _alt(y, feller, _y), kort, full, tall=tallsvar(**ANDEL))

    if form == "kvadrat":
        c = r.choice([0.04, 0.05, 0.06, 0.08, 0.1, 0.12])
        k = r.choice([1, 1, 1.5, 2])
        y = R_ / (2 * k * v2) - c / sd
        if not 0.2 < y < 1.8 or abs(y - 1) < 0.04:
            raise Avvis("urealistisk andel")
        kstr = "" if k == 1 else _et(k)
        kand = _bland(r, [
            (R_ / (2 * k * v2), f"The {_et(c)} inside the bracket has disappeared. It adds a cost to the first bit of risk, so it must lower the share."),
            (R_ / (k * v2) - c / sd, "The factor 2 from the square is missing.")], [
            (R_ / (2 * k * v2) + c / sd, f"The term with {_et(c)} has the wrong sign. It is part of the penalty for risk."),
            (e / (2 * k * v2) - c / sd, "The risk-free rate is not subtracted. More money in the fund means less at the risk-free rate."),
            (R_ / (2 * k * v2) - c, f"The {_et(c)} is subtracted as it stands. When you solve for y, it is divided by the standard deviation."),
        ])
        feller = _velg(y, kand, mind=0.0014)
        q = f"<p>{fakta} {p.n} has the utility function U = E(r) − {kstr}(σ + {_et(c)})².</p>{spm}"
        kort = (f"<p><b>{_y(y)}.</b> The derivative is zero when {_et(R_)} = 2 × {kstr + ' × ' if k != 1 else ''}{_et(sd)} × ({_et(sd)}y + {_et(c)}). "
                f"So {_et(sd)}y + {_et(c)} = {_et(rund(R_ / (2 * k * sd), 5))}.</p>")
        h = R_ / (2 * k * sd)
        _stem((rund(h, 5) - c) / sd * 100, y * 100, 2)
        full = (HVA_ANNEN
                + f"<p><b>Step 1: the utility with y.</b> The portfolio has {E_} = {prem} and σ<sub>C</sub> = {_et(sd)}y. So U = {prem} − {kstr}({_et(sd)}y + "
                  f"{_et(c)})².</p>"
                  f"<p><b>Step 2: differentiate.</b> The square gives 2 times the bracket, times {_et(sd)} from inside it. The derivative is {_et(R_)} − 2 × "
                  f"{kstr + ' × ' if k != 1 else ''}{_et(sd)} × ({_et(sd)}y + {_et(c)}).</p>"
                  f"<p><b>Step 3: set to zero.</b> {_et(sd)}y + {_et(c)} = {_et(R_)}/{_et(2 * k * sd)} = {_et(rund(h, 5))}. So y<sup>*</sup> = ({_et(rund(h, 5))} − {_et(c)})/"
                  f"{_et(sd)} = <b>{_y(y)}</b>.</p>"
                  f"<p><b>Check.</b> Without the {_et(c)} the share would be {_et(R_)}/(2 × {kstr + ' × ' if k != 1 else ''}{_et(v2)}) = {_y(R_ / (2 * k * v2))}. The "
                  "extra cost of risk must make the share smaller. It does.</p>"
                  "<p><b>Remember:</b> differentiate the bracket as a whole. Outer derivative times inner derivative.</p>")
        return sporsmal(q, _alt(y, feller, _y), kort, full, tall=tallsvar(**ANDEL))

    # tredje og fjerde potens
    n = 3 if form == "tredje" else 4
    B = r.choice([2, 2.5, 3, 4, 5, 6, 8, 10] if n == 3 else [10, 12, 15, 20, 25, 30, 40, 50])
    sn = sd ** n
    x = R_ / (n * B * sn)
    y = x ** (1 / (n - 1))
    if not 0.35 < y < 1.7 or abs(y - 1) < 0.04:
        raise Avvis("urealistisk andel")
    pot = {3: "³", 4: "⁴"}[n]
    ned = {3: "²", 4: "³"}[n]
    rot = {3: "square", 4: "cube"}[n]
    kand = _bland(r, [
        (x, f"The {rot} root is missing. This is y{ned}, not y."),
        ((R_ / (B * sn)) ** (1 / (n - 1)), f"The factor {n} is missing. The derivative of y{pot} is {n}y{ned}.")], [
        (R_ / (B * v2), f"The formula on the sheet is used with {_et(B)} as the risk aversion. It belongs to a penalty with σ², not σ{pot}."),
        ((e / (n * B * sn)) ** (1 / (n - 1)), "The risk-free rate is not subtracted. More money in the fund means less at the risk-free rate."),
        ((R_ / (2 * B * sn)) ** (1 / (n - 1)), f"The factor 2 is used. That is the derivative of a square. Here the exponent is {n}."),
        (x ** (1 / n) if n == 3 else x ** 0.5, f"The wrong root is taken. After you differentiate, y stands in the power {n - 1}."),
    ])
    feller = _velg(y, kand, mind=0.0014)
    kn = _et(n * B)
    sv = _et(rund(sn, 7), 0, 7)
    nev = n * B * rund(sn, 7)
    q = f"<p>{fakta} {p.n} has the utility function U = E(r) − {_et(B)}σ{pot}.</p>{spm}"
    kort = (f"<p><b>{_y(y)}.</b> The derivative is zero when {_et(R_)} = {n} × {_et(B)} × {_et(sd)}{pot}y{ned}. So y{ned} = {tall(x, 4)} and y<sup>*</sup> is its "
            f"{rot} root.</p>")
    _stem(R_ / nev, x, 4)
    _stem(rund(x, 4) ** (1 / (n - 1)) * 100, y * 100, 2)
    _godta(y, rund(x, 3) ** (1 / (n - 1)), abs_=0.0006)
    full = (HVA_ANNEN
            + f"<p><b>Step 1: the utility with y.</b> The portfolio has {E_} = {prem} and σ<sub>C</sub> = {_et(sd)}y. So U = {prem} − {_et(B)} × "
              f"{_et(sd)}{pot}y{pot}.</p>"
              f"<p><b>Step 2: differentiate.</b> y{pot} becomes {n}y{ned}. The derivative is {_et(R_)} − {n} × {_et(B)} × {_et(sd)}{pot}y{ned} = {_et(R_)} − "
              f"{_et(nev, 0, 7)}y{ned}, with {_et(sd)}{pot} = {sv}.</p>"
              f"<p><b>Step 3: set to zero.</b> y{ned} = {_et(R_)}/{_et(nev, 0, 7)} = {tall(x, 4)}.</p>"
              f"<p><b>Step 4: the root.</b> y<sup>*</sup> = {tall(x, 4)}<sup>1/{n - 1}</sup> = <b>{_y(y)}</b>.</p>"
              f"<p><b>Check.</b> At {_y(y)} the risk of the portfolio is {_pct(y * sd, 2)}. One more unit of y adds {_ep(R_)} in return and costs "
              f"{n} × {_et(B)} × {_et(sd)}{pot} × {tall(x, 4)} = {_pct(nev * rund(x, 4), 2)} in penalty. They balance.</p>"
              f"<p><b>Remember:</b> the exponent comes down as a factor. What is left is a power of y, so finish with a root.</p>")
    if rund(nev * rund(x, 4) * 100, 2) != rund(R_ * 100, 2):
        raise Avvis("kontrollen skal gå opp med tallene som vises")
    return sporsmal(q, _alt(y, feller, _y), kort, full, tall=tallsvar(**ANDEL))


# ---------------------------------------------------------------------------
# nytte-kroner · fra y* til kroner: lån, beløp i fondet og resultat på egne penger
# ---------------------------------------------------------------------------
HVA_KRONER = ("<p><b>What it is.</b> y<sup>*</sup> is measured against your own money. Below 100% the rest stands at the risk-free rate. Above "
              "100% you put in everything you own plus a loan. The whole amount in the fund earns what the fund earns, up or down. The loan must be "
              "paid back with interest no matter what the fund does. What is left after that is yours.</p>")
H_KRONER = hjelp3(
    "The question is about turning the share in the risky fund into amounts of money.",
    "Amount in the fund = y × own money. Loan = (y − 1) × own money. Return on own money: r<sub>C</sub> = yr<sub>P</sub> − (y − 1)r<sub>f</sub>. "
    "Not on the formula sheet. The formula for y is there.",
    "<p><b>Step 1: the share.</b> Use the formula for y, or divide the amount in the fund by the money the investor owns.</p>"
    "<p><b>Step 2: the amounts.</b> Multiply by the investor's own money. What goes beyond it is the loan. What is not used goes to the "
    "risk-free asset.</p>"
    "<p><b>Step 3: the result, if it is asked for.</b> Let the whole amount earn the return of the fund. Then pay back the loan with "
    "interest.</p>"
    "<p><b>Watch out:</b> the loan and its interest are the same in good and bad years. Only the fund moves.</p>")


@familie("nytte-kroner", tema="nytte", antall=8, tittel="From y* to amounts, loans and results in NOK", hjelp=H_KRONER)
@_former("nytte-kroner", ["laan", "laan", "belop", "egen", "egen", "formue", "formue", "dele"])
def _(r, form):
    p = _folk(r, 1)[0]
    fond = r.choice(ETT)
    e, sd = _ett(r)
    rf = _rf(r, 3, 8, e, sd)
    v2 = sd * sd
    krt = lambda W, m=0.0006: tallsvar(enhet="NOK", rel=0.002, abs=max(1, m * W))   # noqa: E731
    if form in ("laan", "belop", "dele"):
        A = r.choice([1.2, 1.5, 1.8, 2, 2.5] if form != "dele" else [3, 4, 5, 6])
        W = r.choice([200, 250, 300, 400, 500, 600, 800, 900, 1200, 1500]) * 1000
        y = (e - rf) / (A * v2)
        if form == "dele" and not 0.2 < y < 0.9 or form != "dele" and not 1.08 < y < 1.9:
            raise Avvis("andelen skal ligge på riktig side av 100%")
        yU, yF, yS = e / (A * v2), (e - rf) / (0.5 * A * v2), (e - rf) / (A * sd)
        rfut = "The risk-free rate is not subtracted when the share is found. Only the return above it is pay for risk."
        halv = "The ½ from the utility function is used again in the formula for the share. It disappeared when the utility was maximised."
        oppg = (f"<p>{p.n} owns {_nok(W)} and has the utility function U = E(r) − ½Aσ² with A = {_et(A)}. {_stor(p.s)} combines {fond} with a risk-free "
                f"asset that pays {_ep(rf)}. The fund has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. "
                + ("" if form == "dele" else f"{_stor(p.s)} can also borrow at {_ep(rf)}.") + "</p>").replace(". </p>", ".</p>")
        steg = (f"<p><b>Step 1: the share.</b> y<sup>*</sup> = ({_ep(e)} − {_ep(rf)})/({_et(A)} × {_et(sd)}²) = {_et(e - rf)}/{_et(A * v2)} = "
                f"{tall(y, 4)}.</p>")
        if form == "laan":
            svar = (y - 1) * W
            kand = _bland(r, [
                (y * W, f"This is the whole amount in the fund. {_stor(p.p)} own money covers a part of it.")], [
                ((yU - 1) * W, rfut),
                ((yF - 1) * W, halv),
                ((1 - 1 / y) * W, "The loan is measured against the amount in the fund. The share is measured against the investor's own money."),
            ])
            feller = _velg(svar, kand, mind=0.0014 * W)
            _siffer(svar, lambda rd: (rd((e - rf) / rd(A * rd(v2))) - 1) * W, abs_=0.0006 * W)
            q = oppg + f"<p>How much does {p.s} borrow to reach the best split?</p>"
            kort = (f"<p><b>{_nok(svar)}.</b> y<sup>*</sup> = {_et(e - rf)}/{_et(A * v2)} = {_y(y)}. {_stor(p.s)} borrows the part above 100%: "
                    f"{_y(y - 1)} of {_nok(W)}.</p>")
            full = (HVA_KRONER + steg
                    + f"<p><b>Step 2: the loan.</b> The share is above 1, so {p.p} own money is not enough. {_stor(p.s)} borrows {tall(y, 4)} − 1 = "
                      f"{tall(y - 1, 4)} of what {p.s} owns: {tall(y - 1, 4)} × {_nok(W)} = <b>{_nok(svar)}</b>"
                    + ("" if rund(rund(y - 1, 4) * W) == rund(svar) else " (with all the decimals)") + ".</p>"
                    + f"<p><b>Step 3: the amount in the fund.</b> {_nok(W)} + {_nok(svar)} = {_nok(W + rund(svar))}.</p>"
                      f"<p><b>Check.</b> {_nok(W + rund(svar))}/{_nok(W)} = {tall(y, 4)}, the share from step 1. The expected return of the fund is "
                      f"{_ep(e)}, more than the {_ep(rf)} the loan costs. That is why it can be worth it.</p>"
                      "<p><b>Remember:</b> the loan is (y − 1) times your own money.</p>")
        elif form == "belop":
            svar = y * W
            kand = _bland(r, [
                ((y - 1) * W, "This is only the loan. The fund also gets all of the investor's own money.")], [
                (yU * W, rfut),
                (yF * W, halv),
                (float(W), "This is only the investor's own money. With a share above 100% there is a loan on top."),
            ])
            feller = _velg(svar, kand, mind=0.0014 * W)
            _siffer(svar, lambda rd: rd((e - rf) / rd(A * rd(v2))) * W, abs_=0.0006 * W)
            q = oppg + f"<p>How much money does {p.s} hold in the fund in total, when {p.s} picks the best split?</p>"
            kort = (f"<p><b>{_nok(svar)}.</b> y<sup>*</sup> = {_et(e - rf)}/{_et(A * v2)} = {_y(y)} of {_nok(W)}. {_nok(rund(svar) - W)} of it is "
                    "borrowed.</p>")
            full = (HVA_KRONER + steg
                    + f"<p><b>Step 2: the amount.</b> The share is measured against the {_nok(W)} {p.s} owns: {tall(y, 4)} × {_nok(W)} = <b>{_nok(svar)}</b>"
                    + ("" if rund(rund(y, 4) * W) == rund(svar) else " (with all the decimals)") + ".</p>"
                    + f"<p><b>Step 3: where it comes from.</b> {_nok(W)} is {p.p} own. The rest, {_nok(rund(svar) - W)}, is a loan at {_ep(rf)}.</p>"
                      f"<p><b>Check.</b> The position in the risk-free asset is 100% − {_y(y)} = {_y(1 - y)}. A negative share there means a loan. "
                      f"{_stor(_y(y - 1))} of {_nok(W)} is the same {_nok(rund(svar) - W)}"
                    + ("" if rund(rund(y - 1, 4) * W) == rund(svar) - W else " before rounding") + ".</p>"
                      "<p><b>Remember:</b> multiply the share by what you own, not by what you own plus the loan.</p>")
        else:
            svar = (1 - y) * W
            kand = _bland(r, [
                (y * W, "This is the amount in the fund. The question asks for the part that is kept safe.")], [
                ((1 - yU) * W if yU < 1 else None, rfut),
                ((1 - yF) * W if yF < 1 else None, halv),
                ((1 - yS) * W, "The standard deviation is not squared in the formula for the share. The formula divides by the variance."),
                (W / 2, "This is an equal split. The best split follows from the premium, the risk and the risk aversion."),
            ])
            feller = _velg(svar, kand, mind=0.0014 * W)
            _siffer(svar, lambda rd: (1 - rd((e - rf) / rd(A * rd(v2)))) * W, abs_=0.0006 * W)
            q = oppg + f"<p>How much money does {p.s} keep in the risk-free asset, when {p.s} picks the best split?</p>"
            kort = (f"<p><b>{_nok(svar)}.</b> y<sup>*</sup> = {_et(e - rf)}/{_et(A * v2)} = {_y(y)} goes into the fund. The rest, {_y(1 - y)} of "
                    f"{_nok(W)}, is kept safe.</p>")
            full = (HVA_KRONER + steg
                    + f"<p><b>Step 2: the rest.</b> 1 − {tall(y, 4)} = {tall(1 - y, 4)} goes to the risk-free asset. That is {tall(1 - y, 4)} × {_nok(W)} = "
                      f"<b>{_nok(svar)}</b>" + ("" if rund(rund(1 - y, 4) * W) == rund(svar) else " (with all the decimals)") + ".</p>"
                      f"<p><b>Step 3: the fund.</b> {_nok(W)} − {_nok(svar)} = {_nok(W - rund(svar))} goes into {_kf(fond)}.</p>"
                      f"<p><b>Check.</b> {_nok(W - rund(svar))}/{_nok(W)} = {tall(y, 4)}, the share from step 1.</p>"
                      f"<p>With A = {_et(A)}, {p.n} is careful. An investor with half the risk aversion would hold twice as much in the fund.</p>"
                      "<p><b>Remember:</b> the share first, then the money. The two amounts must add up to what you own.</p>")
        return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=krt(W))

    # egen og formue: resultatet etter ett år
    W = r.choice([200, 300, 400, 500, 600, 800, 1000]) * 1000
    y = r.choice([1.2, 1.25, 1.3, 1.4, 1.5, 1.6])
    L = (y - 1) * W
    if abs(L / 10000 - round(L / 10000)) > 1e-9:
        raise Avvis("lånet skal være et rundt beløp")
    L = round(L)
    g = r.choice([-0.26, -0.22, -0.18, -0.14, -0.12, 0.14, 0.17, 0.19, 0.22, 0.24])
    T = W + L
    beveg = f"falls by {_ep(-g)}" if g < 0 else f"rises by {_ep(g)}"
    inn = (f"<p>{p.n} owns {_nok(W)}. {_stor(p.s)} borrows {_nok(L)} at {_ep(rf)} and puts everything in {fond}. During the next year the fund {beveg}. "
           "Then the loan is paid back with interest.</p>")
    slutt = T * (1 + g)
    rente = L * rf
    igjen = slutt - L - rente
    if form == "formue":
        kand = _bland(r, [
            (slutt - L, "The interest is forgotten. The bank wants the loan back and one year of interest.")], [
            (slutt, "This is the value of the fund holding. A part of it belongs to the bank."),
            (W * (1 + g), "This follows only the investor's own money. The borrowed money was in the fund too."),
            (slutt - rente, "Only the interest is paid. The loan itself must be paid back as well."),
            (slutt - L + rente, "The interest is added. It is a cost for the one who borrows."),
        ])
        feller = _velg(igjen, kand, rel=0.0065)
        q = inn + f"<p>How much money does {p.s} have left?</p>"
        kort = (f"<p><b>{_nok(igjen)}.</b> The fund holding is worth {_nok(T)} × {_et(1 + g)} = {_nok(slutt)}. The bank gets {_nok(L)} × {_et(1 + rf)} = "
                f"{_nok(L + rente)}.</p>")
        full = (HVA_KRONER
                + f"<p><b>Step 1: the amount in the fund.</b> {_nok(W)} + {_nok(L)} = {_nok(T)}.</p>"
                  f"<p><b>Step 2: after one year.</b> {_nok(T)} × {_et(1 + g)} = {_nok(slutt)}.</p>"
                  f"<p><b>Step 3: the bank.</b> The loan grows to {_nok(L)} × {_et(1 + rf)} = {_nok(L + rente)}.</p>"
                  f"<p><b>Step 4: what is left.</b> {_nok(slutt)} − {_nok(L + rente)} = <b>{_nok(igjen)}</b>.</p>"
                  f"<p><b>Check.</b> The return on {p.p} own money is {_nok(igjen)}/{_nok(W)} − 1 = {_pct(igjen / W - 1, 2)}. With y = {_et(y)} it should be "
                  f"{_et(y)} × {_ep(g)} − {_et(y - 1)} × {_ep(rf)} = {_pct(y * g - (y - 1) * rf, 2)}.</p>"
                  f"<p>Without the loan the result would have been {_nok(W * (1 + g))}. "
                + ("The loan made a bad year worse.</p>" if g < 0 else "The loan made a good year better.</p>")
                + "<p><b>Remember:</b> the whole amount moves with the fund. The debt does not.</p>")
        return sporsmal(q, _alt(igjen, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.001, abs=0.0006 * W))
    svar = igjen / W - 1
    kand = _bland(r, [
        (y * g, "The interest on the loan is forgotten. The bank must be paid whatever the fund does.")], [
        (g, f"This is the return of the fund. More than 100% of {p.p} own money is in it, so {p.p} own money moves more."),
        (y * g + (y - 1) * rf, "The interest is added. It is a cost for the one who borrows."),
        ((slutt - L - rente - W) / T, "The gain or loss is divided by the whole amount in the fund. The question asks about the investor's own "
                                      "money."),
        (y * g - rf, "The interest is charged on the investor's own money. It is paid on the loan."),
    ])
    feller = _velg(svar, kand, mind=0.0014)
    q = inn + f"<p>What is the return on {p.p} own money?</p>"
    kort = (f"<p><b>{_pct(svar, 2)}.</b> The share in the fund is y = {_nok(T)}/{_nok(W)} = {_et(y)}. The return is {_et(y)} × {_ep(g)} − {_et(y - 1)} × "
            f"{_ep(rf)}.</p>")
    full = (HVA_KRONER
            + f"<p><b>Step 1: the share.</b> {_nok(W)} + {_nok(L)} = {_nok(T)} is in the fund. That is y = {_nok(T)}/{_nok(W)} = {_et(y)} times what {p.s} "
              "owns.</p>"
              f"<p><b>Step 2: the fund.</b> It contributes {_et(y)} × {_ep(g)} = {_ep(y * g)}.</p>"
              f"<p><b>Step 3: the loan.</b> It costs {_et(y - 1)} × {_ep(rf)} = {_ep((y - 1) * rf)}.</p>"
              f"<p><b>Step 4: together.</b> {_ep(y * g)} − {_ep((y - 1) * rf)} = <b>{_pct(svar, 2)}</b>.</p>"
              f"<p><b>Check.</b> In money: {_nok(T)} × {_et(1 + g)} − {_nok(L)} × {_et(1 + rf)} = {_nok(igjen)}. Compared with {_nok(W)} this is a "
              f"{'loss' if svar < 0 else 'gain'} of {_nok(abs(igjen - W))}, or {_pct(abs(svar), 2)}.</p>"
              "<p><b>Remember:</b> a loan makes good years better and bad years worse. The interest comes on top.</p>")
    return sporsmal(q, _alt(svar, feller, lambda v: _pct(v, 2)), kort, full, tall=tallsvar(**SKALA))


# ---------------------------------------------------------------------------
# nytte-samlet · forventet avkastning, σ og Sharpe-rate for den samlede porteføljen
# ---------------------------------------------------------------------------
HVA_SAMLET = ("<p><b>What it is.</b> Your complete portfolio C is the risky fund P and the risk-free asset together. You can think of it in two layers. All your "
              "money earns the risk-free rate. The share y in the fund earns the risk premium on top. The risk-free asset has no risk of its own. "
              "All the risk comes from the fund, so the standard deviation is scaled by y.</p>")
H_SAMLET = hjelp3(
    "The question is about the whole portfolio, the risky fund and the risk-free asset taken together.",
    "E(r<sub>C</sub>) = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] and σ<sub>C</sub> = yσ<sub>P</sub>. Not on the formula sheet. y is the share in "
    "the risky fund P. If the investor picks the best split, find y with the formula on the sheet first.",
    "<p><b>Step 1: the share.</b> It is given, or it is the amount in the fund over the investor's own money, or you find it from the utility "
    "function.</p>"
    "<p><b>Step 2: the expected return.</b> Start at the risk-free rate and add the share times the risk premium.</p>"
    "<p><b>Step 3: the standard deviation.</b> Multiply the standard deviation of the fund by the share. Only the variance is scaled with the "
    "square of the share.</p>"
    "<p><b>Watch out:</b> with a loan the share is above 100%. The same formulas hold.</p>")


@familie("nytte-samlet", tema="nytte", antall=9, tittel="Expected return and risk of the complete portfolio", hjelp=H_SAMLET)
@_former("nytte-samlet", ["E", "varians", "belopS", "belopE", "ystarE", "ystarE", "ystarS", "ystarS", "sharpe"])
def _(r, form):
    p = _folk(r, 1)[0]
    fond = r.choice(ETT)
    e, sd = _ett(r)
    rf = _rf(r, 2, 8, e, sd)
    v2 = sd * sd
    prem = e - rf
    if form in ("E", "varians", "sharpe"):
        y = r.choice([0.3, 0.35, 0.4, 0.45, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 1.15, 1.2, 1.25, 1.3, 1.4])
        if y < 1:
            del_ = f"puts {_ep(y)} of {p.p} money in {fond} and the rest in a risk-free asset that pays {_ep(rf)}"
        else:
            del_ = (f"borrows {_ep(y - 1)} of what {p.s} owns at the risk-free rate of {_ep(rf)}. {_stor(p.s)} puts everything, {_ep(y)} of {p.p} own "
                    f"money, in {fond}")
    if form == "E":
        svar = rf + y * prem
        kand = _bland(r, [
            (y * e, f"The risk-free part is missing. {'The money outside the fund also earns something.' if y < 1 else 'The loan costs interest.'}")], [
            ((1 - y) * e + y * rf if y < 1 else None, "The two shares are swapped. The larger number belongs to the asset with the larger share."),
            (y * prem, "This is only the extra return for taking risk. Add the risk-free rate, which all the money earns."),
            ((e + rf) / 2 if y < 1 else None, "This is a simple average of the two. Weigh each return with its share."),
            (e, "This is the return of the fund alone. The portfolio does not hold exactly 100% in it."),
            (rf + y * e, "The full return of the fund is added to the risk-free rate. The money in the fund does not earn both."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = (f"<p>{p.n} {del_}. The fund has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}.</p><p>What is the expected return of "
             f"{p.p} whole portfolio?</p>")
        kort = f"<p><b>{_pct(svar)}.</b> E(r<sub>C</sub>) = {_ep(rf)} + {_et(y)} × ({_ep(e)} − {_ep(rf)}) = {_ep(rf)} + {_ep(y * prem)}.</p>"
        full = (HVA_SAMLET
                + f"<p><b>Step 1: the risk premium of the fund.</b> {_ep(e)} − {_ep(rf)} = {_ep(prem)}.</p>"
                  f"<p><b>Step 2: the part you get.</b> The share is {_et(y)}, so the portfolio earns {_et(y)} × {_ep(prem)} = {_ep(y * prem)} above the "
                  "risk-free rate.</p>"
                  f"<p><b>Step 3: add the risk-free rate.</b> {_ep(rf)} + {_ep(y * prem)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Weigh the two parts: {_et(y)} × {_ep(e)} {'+' if y < 1 else '−'} {_et(abs(1 - y))} × {_ep(rf)} = {_pct(svar)}. "
                + ("The answer lies between the two returns, as it must without a loan." if y < 1 else
                   "The answer is above the return of the fund, because the fund is expected to earn more than the loan costs.") + "</p>"
                + "<p><b>Remember:</b> risk-free rate plus share times premium.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "varians":
        svar = y * sd
        kand = _bland(r, [
            (y * y * sd, "The share is squared. That scaling belongs to the variance. A standard deviation is scaled by the share itself.")], [
            (y * v2, "This multiplies the variance by the share. Take the square root of the variance first."),
            (sqrt(y) * sd, "The square root of the share is used. If the variance is multiplied by the square of the share, the standard deviation is "
                           "multiplied by the share."),
            (sd, "This is the risk of the fund alone. The portfolio does not hold exactly 100% in it."),
            (abs(1 - y) * sd, "The share outside the fund is used. That part has no risk."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = (f"<p>{p.n} {del_}. The <i>variance</i> of the return of the fund is {_et(v2, 4)}.</p><p>What is the standard deviation of {p.p} whole "
             "portfolio?</p>")
        kort = f"<p><b>{_pct(svar)}.</b> σ<sub>C</sub> = yσ<sub>P</sub> = {_et(y)} × √{_et(v2, 4)} = {_et(y)} × {_ep(sd)}.</p>"
        full = (HVA_SAMLET
                + f"<p><b>Step 1: from variance to standard deviation.</b> √{_et(v2, 4)} = {_et(sd)}, or {_ep(sd)}.</p>"
                  f"<p><b>Step 2: scale with the share.</b> {_et(y)} × {_ep(sd)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Go through the variance: {_et(y)}² × {_et(v2, 4)} = {_et(y * y * v2, 0, 8)}. The square root is {_pct(svar)} again.</p>"
                  "<p>"
                + ("The portfolio has less risk than the fund, because a part of the money is safe." if y < 1 else
                   "The portfolio has more risk than the fund. The loan does not add risk by itself, but more money moves with the fund.")
                + "</p><p><b>Remember:</b> the standard deviation is scaled by y, the variance by y².</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "sharpe":
        svar = prem / sd
        EC, sC = rf + y * prem, y * sd
        kand = _bland(r, [
            (y * svar, "The ratio of the fund is multiplied by the share. Return and risk are both scaled by the share, so it cancels."),
            (EC / sC, "The risk-free rate is not subtracted. The ratio uses the return above the risk-free rate.")], [
            (svar / y, "The ratio of the fund is divided by the share. Scale both the return above the risk-free rate and the risk."),
            (e / sd, "This is the expected return of the fund over its risk. The risk-free rate must be subtracted first."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = (f"<p>{p.n} {del_}. The fund has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}.</p><p>What is the Sharpe ratio of "
             f"{p.p} whole portfolio?</p>")
        kort = (f"<p><b>{tall(svar, 3)}.</b> The portfolio has E(r<sub>C</sub>) = {_ep(EC)} and σ<sub>C</sub> = {_ep(sC)}, so the ratio is "
                f"({_ep(EC)} − {_ep(rf)})/{_ep(sC)}. It is the same as for the fund.</p>")
        full = (HVA_SAMLET
                + f"<p><b>Step 1: the expected return.</b> {_ep(rf)} + {_et(y)} × ({_ep(e)} − {_ep(rf)}) = {_ep(EC)}.</p>"
                  f"<p><b>Step 2: the standard deviation.</b> {_et(y)} × {_ep(sd)} = {_ep(sC)}.</p>"
                  f"<p><b>Step 3: the Sharpe ratio.</b> ({_ep(EC)} − {_ep(rf)})/{_ep(sC)} = {_ep(y * prem)}/{_ep(sC)} = <b>{tall(svar, 3)}</b>.</p>"
                  f"<p><b>Check.</b> The fund alone: ({_ep(e)} − {_ep(rf)})/{_ep(sd)} = {tall(svar, 3)}. Both the premium and the risk are multiplied by "
                  f"{_et(y)}, so the share cancels.</p>"
                  "<p>This is a common exam question for two investors with different risk aversion. They hold different shares, but the Sharpe ratio is "
                  "the same for both.</p>"
                  "<p><b>Remember:</b> mixing with the risk-free asset moves you along the line. It never changes its slope.</p>")
        return sporsmal(q, _alt(svar, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))

    if form in ("belopE", "belopS"):
        W = r.choice([200, 250, 400, 500, 600, 800, 1000]) * 1000
        y = r.choice([0.3, 0.4, 0.6, 0.65, 0.7, 0.75, 1.2, 1.25, 1.3, 1.4, 1.5])
        if form == "belopE" and y < 1 or form == "belopS" and y > 1:
            raise Avvis("ett spørsmål med lån og ett uten")
        F_ = round(y * W)
        B = abs(W - F_)
        if B % 5000:
            raise Avvis("runde beløp")
        if y < 1:
            inn = (f"{p.n} has {_nok(F_)} in {fond} and {_nok(B)} in a risk-free account that pays {_ep(rf)}. The fund has an expected return of {_ep(e)} and a "
                   f"standard deviation of {_ep(sd)}.")
        else:
            inn = (f"{p.n} owns {_nok(W)}. {_stor(p.s)} borrows another {_nok(B)} at {_ep(rf)} and puts everything in {fond}. The fund has an expected return "
                   f"of {_ep(e)} and a standard deviation of {_ep(sd)}.")
        if form == "belopS":
            svar = y * sd
            kand = _bland(r, [
                (F_ / B * sd, "The amount in the fund is divided by the amount in the account. Divide by all the money.")], [
                (sd, "This is the risk of the fund alone. A part of the money is in an account without risk."),
                (y * y * sd, "The share is squared. That scaling belongs to the variance."),
                ((1 - y) * sd, "The share of the account is used. That part has no risk."),
                (sd / 2, "The two parts count equally. Weigh with the share of the money in the fund."),
            ])
            feller = _velg(svar, kand, mind=0.0013)
            q = f"<p>{inn}</p><p>What is the standard deviation of the return on {p.p} money as a whole?</p>"
            kort = (f"<p><b>{_pct(svar)}.</b> The share in the fund is y = {_nok(F_)}/{_nok(W)} = {_et(y)}. σ<sub>C</sub> = {_et(y)} × {_ep(sd)}.</p>")
            full = (HVA_SAMLET
                    + f"<p><b>Step 1: all the money.</b> {_nok(F_)} + {_nok(B)} = {_nok(W)}.</p>"
                      f"<p><b>Step 2: the share in the fund.</b> {_nok(F_)}/{_nok(W)} = {_et(y)}.</p>"
                      f"<p><b>Step 3: the risk.</b> {_et(y)} × {_ep(sd)} = <b>{_pct(svar)}</b>.</p>"
                      f"<p><b>Check.</b> Think of a year in which the fund falls by one standard deviation, {_ep(sd)}. {p.n} loses {_ep(sd)} of {_nok(F_)}, which "
                      f"is {_nok(sd * F_)}. Compared with {_nok(W)} this is {_pct(svar)}.</p>"
                      "<p><b>Remember:</b> turn amounts into shares of all the money first.</p>")
            return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))
        svar = rf + y * prem
        kand = _bland(r, [
            (y * e, "The interest on the loan is missing. The borrowed money is not free.")], [
            (e, "This is the return of the fund alone. With a loan, more than 100% of the own money is in the fund."),
            ((F_ * e - B * rf) / F_, "The gain is divided by the whole amount in the fund. The question asks about the money the investor owns."),
            (y * e + (y - 1) * rf, "The interest is added. It is a cost for the one who borrows."),
            (B / W * e + (1 - B / W) * rf, "The loan is treated as the only money in the fund. The own money is in the fund as well."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = f"<p>{inn}</p><p>What is the expected return on the money {p.s} owns?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> y = {_nok(F_)}/{_nok(W)} = {_et(y)}. E(r<sub>C</sub>) = {_ep(rf)} + {_et(y)} × ({_ep(e)} − {_ep(rf)}).</p>")
        full = (HVA_SAMLET
                + f"<p><b>Step 1: the amount in the fund.</b> {_nok(W)} + {_nok(B)} = {_nok(F_)}.</p>"
                  f"<p><b>Step 2: the share.</b> Measure it against what {p.s} owns: {_nok(F_)}/{_nok(W)} = {_et(y)}.</p>"
                  f"<p><b>Step 3: the expected return.</b> {_ep(rf)} + {_et(y)} × {_ep(prem)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> In money: the fund is expected to earn {_ep(e)} of {_nok(F_)}, or {_nok(F_ * e)}. The loan costs {_ep(rf)} of {_nok(B)}, or "
                  f"{_nok(B * rf)}. The difference is {_nok(F_ * e - B * rf)}, which is {_pct(svar)} of {_nok(W)}.</p>"
                  f"<p>The price for the higher return is risk. The standard deviation is {_et(y)} × {_ep(sd)} = {_ep(y * sd)}, not {_ep(sd)}.</p>"
                  "<p><b>Remember:</b> the share is measured against your own money. The loan is not your money.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    # ystarE og ystarS: først y*, så porteføljen
    A = r.choice([1.5, 2, 2.5, 3, 4, 5, 6])
    y = prem / (A * v2)
    if not 0.25 < y < 1.7 or abs(y - 1) < 0.04:
        raise Avvis("urealistisk andel")
    S = prem / sd
    lan = "" if y < 1 else f" {_stor(p.s)} can borrow at the same rate."
    inn = (f"<p>{p.n} has the utility function U = E(r) − ½Aσ² with A = {_et(A)}. {_stor(p.s)} combines {fond} (expected return {_ep(e)}, standard deviation "
           f"{_ep(sd)}) with a risk-free asset that pays {_ep(rf)}.{lan} {_stor(p.s)} picks the split that gives the highest utility.</p>")
    steg = (f"<p><b>Step 1: the best share.</b> y<sup>*</sup> = ({_ep(e)} − {_ep(rf)})/({_et(A)} × {_et(sd)}²) = {_et(prem)}/{_et(A * v2)} = {tall(y, 4)}.</p>")
    y2, yN = prem / (0.5 * A * v2), e / (A * v2)
    if form == "ystarE":
        svar = rf + y * prem
        kand = _bland(r, [
            (y * e, "The risk-free part of the portfolio is missing. " + ("The money outside the fund also earns something." if y < 1 else
                                                                          "The loan costs interest."))], [
            (rf + y2 * prem, "The ½ from the utility function is used again when the share is found. It disappeared when the utility was maximised."),
            (e, "This is the return of the fund alone. The best split does not hold exactly 100% in it."),
            (rf + yN * prem, "The risk-free rate is not subtracted when the share is found. Only the return above it is pay for risk."),
            ((1 - y) * e + y * rf if y < 1 else None, "The two shares are swapped. The best share belongs to the fund."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = inn + f"<p>What is the expected return of {p.p} whole portfolio?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> y<sup>*</sup> = {_et(prem)}/{_et(A * v2)} = {_y(y)}. E(r<sub>C</sub>) = {_ep(rf)} + {tall(y, 4)} × {_ep(prem)}.</p>")
        full = (HVA_SAMLET + steg
                + f"<p><b>Step 2: the expected return.</b> {_ep(rf)} + {tall(y, 4)} × {_ep(prem)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> At the best split the return above the risk-free rate is the Sharpe ratio squared over A. The Sharpe ratio is "
                  f"{_ep(prem)}/{_ep(sd)} = {tall(S, 4)}, so {tall(S, 4)}²/{_et(A)} = {_pct(S * S / A, 2)}. Added to {_ep(rf)} it gives {_pct(rf + S * S / A, 2)}.</p>"
                  f"<p>The risk is {tall(y, 4)} × {_ep(sd)} = {_pct(y * sd, 2)}, {'lower' if y < 1 else 'higher'} than the {_ep(sd)} of the fund.</p>"
                  "<p><b>Remember:</b> the share first, then the risk-free rate plus share times premium.</p>")
        _stem((rf + rund(y, 4) * prem) * 100, svar * 100)
        _stem(rund(S, 4) ** 2 / A * 100, S * S / A * 100, 2)
        _stem(rund(y, 4) * sd * 100, y * sd * 100, 2)
        _godta(svar, rf + rund(y, 3) * prem, abs_=0.0005)
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))
    svar = y * sd
    kand = _bland(r, [
        (sd, "This is the risk of the fund alone. The best split does not hold exactly 100% in it."),
        (y2 * sd, "The ½ from the utility function is used again when the share is found. It disappeared when the utility was maximised.")], [
        (y * y * sd, "The share is squared. That scaling belongs to the variance. A standard deviation is scaled by the share itself."),
        (yN * sd, "The risk-free rate is not subtracted when the share is found. Only the return above it is pay for risk."),
        (rf + y * sd, "The risk-free rate is added, as for the expected return. It has nothing to do with the risk."),
        (abs(1 - y) * sd, "The share outside the fund is used. That part has no risk."),
    ])
    feller = _velg(svar, kand, mind=0.0013)
    q = inn + f"<p>What is the standard deviation of {p.p} whole portfolio?</p>"
    kort = (f"<p><b>{_pct(svar)}.</b> y<sup>*</sup> = {_et(prem)}/{_et(A * v2)} = {_y(y)}. σ<sub>C</sub> = {tall(y, 4)} × {_ep(sd)}.</p>")
    full = (HVA_SAMLET + steg
            + f"<p><b>Step 2: the risk.</b> {tall(y, 4)} × {_ep(sd)} = <b>{_pct(svar)}</b>.</p>"
              f"<p><b>Check.</b> At the best split the risk is the Sharpe ratio over A. The Sharpe ratio is {_ep(prem)}/{_ep(sd)} = {tall(S, 4)}. Then "
              f"{tall(S, 4)}/{_et(A)} = {_pct(S / A, 2)}.</p>"
              f"<p>The expected return is {_ep(rf)} + {tall(y, 4)} × {_ep(prem)} = {_pct(rf + y * prem, 2)}. An investor with a higher A would choose less "
              "risk and accept a lower expected return.</p>"
              "<p><b>Remember:</b> first the share, then scale the risk of the fund with it.</p>")
    _stem(rund(y, 4) * sd * 100, svar * 100)
    _stem(rund(S, 4) / A * 100, S / A * 100, 2)
    _stem((rf + rund(y, 4) * prem) * 100, (rf + y * prem) * 100, 2)
    _godta(svar, rund(y, 3) * sd, abs_=0.0005)
    return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))


# ---------------------------------------------------------------------------
# nytte-maal · et mål for avkastning eller risiko, og likningen for CAL
# ---------------------------------------------------------------------------
HVA_MAAL = ("<p><b>What it is.</b> All mixes of the risky fund and the risk-free asset lie on one straight line, the capital allocation line (CAL). "
            "It starts at the risk-free rate, where the risk is zero. From there it climbs with the Sharpe ratio of the fund. When you fix the return you want, "
            "you also fix the share in the fund and the risk. When you fix the risk, you also fix the return. You cannot choose both.</p>")
H_MAAL = hjelp3(
    "The question is about a mix of one risky fund and the risk-free asset that has to reach a given return or a given risk.",
    "The capital allocation line: E(r<sub>C</sub>) = r<sub>f</sub> + S<sub>P</sub>σ<sub>C</sub>, where S<sub>P</sub> = [E(r<sub>P</sub>) − r<sub>f</sub>]/σ<sub>P</sub>. "
    "With the share y: E(r<sub>C</sub>) = r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] and σ<sub>C</sub> = yσ<sub>P</sub>. Only the Sharpe ratio is on "
    "the formula sheet.",
    "<p><b>Step 1: what is fixed?</b> The target is a return, a risk or neither.</p>"
    "<p><b>Step 2: the share.</b> For a target return, divide the return you want above the risk-free rate by the risk premium of the fund. For a target "
    "risk, divide it by the standard deviation of the fund.</p>"
    "<p><b>Step 3: the other number.</b> Use the share, or go straight along the line with the Sharpe ratio as the slope.</p>"
    "<p><b>Watch out:</b> the line starts at the risk-free rate, not at zero. Subtract that rate before you scale a return.</p>")


@familie("nytte-maal", tema="nytte", antall=8, tittel="Hit a target return or a target risk", hjelp=H_MAAL)
@_former("nytte-maal", ["yE", "yE", "yS", "ES", "ES", "SE", "SE", "cal"])
def _(r, form):
    p = _folk(r, 1)[0]
    fond = r.choice(ETT)
    e, sd = _ett(r)
    rf = _rf(r, 2, 8, e, sd)
    prem = e - rf
    S = prem / sd
    fakta = (f"{fond} has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. The risk-free rate is {_ep(rf)}, for both lending and "
             "borrowing.")
    if form == "cal":
        if abs(S * 1000 - round(S * 1000)) > 1e-6:
            raise Avvis("helningen skal være et kort tall")
        lin = lambda a, b: f"E(r<sub>C</sub>) = {_ep(a)} + {b}σ<sub>C</sub>" if a else f"E(r<sub>C</sub>) = {b}σ<sub>C</sub>"   # noqa: E731
        Ss = tall(S, 3)
        ulike(S, e / sd, prem, rel=0.02)
        q = (f"<p>{fakta} You can hold any mix of the two.</p><p>Which equation describes the capital allocation line, the expected return of your "
             "portfolio C as a function of its risk?</p>")
        alt = [R(lin(rf, Ss)),
               F(lin(rf, tall(e / sd, 3)), "The slope is the full expected return of the fund over its risk. Subtract the risk-free rate first."),
               F(lin(rf, tall(prem, 3)), "The slope is the risk premium of the fund. That is the slope if you draw the return against the share y. Against "
                                     "the risk, divide by the standard deviation."),
               r.choice([
                   F(lin(e, Ss), "The line starts at the expected return of the fund. With no risk at all you hold only the risk-free asset."),
                   F(lin(0, Ss), "The line starts at zero. With no risk at all you still earn the risk-free rate.")])]
        kort = (f"<p><b>{lin(rf, Ss)}.</b> The line starts at the risk-free rate. Its slope is the Sharpe ratio of the fund: ({_ep(e)} − {_ep(rf)})/{_ep(sd)} "
                f"= {Ss}.</p>")
        full = (HVA_MAAL
                + f"<p><b>Step 1: where it starts.</b> With all your money in the risk-free asset the risk is 0 and the return is {_ep(rf)}.</p>"
                  f"<p><b>Step 2: the slope.</b> For each unit of risk you get the Sharpe ratio in extra return: ({_ep(e)} − {_ep(rf)})/{_ep(sd)} = {Ss}.</p>"
                  f"<p><b>Step 3: put it together.</b> <b>{lin(rf, Ss)}</b>.</p>"
                  f"<p><b>Check.</b> The fund itself must lie on the line. With σ<sub>C</sub> = {_ep(sd)} the equation gives {_ep(rf)} + {Ss} × {_ep(sd)} = "
                  f"{_ep(rf + S * sd)}, the expected return of the fund.</p>"
                  "<p>In a plot the risk is on the horizontal axis. Points to the right of the fund are reached with a loan.</p>"
                  "<p><b>Remember:</b> start at the risk-free rate, climb with the Sharpe ratio.</p>")
        return sporsmal(q, alt, kort, full)

    if form in ("yE", "SE"):
        m = r.randrange(round(rf * 200) + 3, 41) / 200
        y = (m - rf) / prem
        if not 0.25 < y < 1.7 or abs(y - 1) < 0.06 or abs(m - e) < 1e-9:
            raise Avvis("målet skal gi en rimelig andel")
        if form == "yE":
            svar = y
            kand = _bland(r, [
                (m / e, "The two returns are divided as they stand. The risk-free rate is not subtracted, but all the money earns at least that.")], [
                (m / prem, "The risk-free rate is subtracted only below the line. Take it away from the target as well."),
                (1 - y if y < 1 else None, "This is the share of the risk-free asset. The question asks for the fund."),
                ((m - rf) / e, "The risk-free rate is subtracted only from the target. Take it away from the return of the fund as well."),
                ((m - rf) / sd, "The target is divided by the risk of the fund. A target return is measured against the risk premium."),
                (y - 1 if y > 1 else None, "This is only the loan. The share in the fund also includes the own money."),
            ])
            feller = _velg(svar, kand, mind=0.0014)
            q = (f"<p>{fakta}</p><p>{p.n} wants an expected return of {_ep(m)} on {p.p} money. What share should {p.s} put in the fund?</p>")
            kort = f"<p><b>{_y(y)}.</b> {_ep(m)} = {_ep(rf)} + y × {_ep(prem)}, so y = {_ep(m - rf)}/{_ep(prem)}.</p>"
            full = (HVA_MAAL
                    + f"<p><b>Step 1: the extra return {p.s} wants.</b> {_ep(m)} − {_ep(rf)} = {_ep(m - rf)} above the risk-free rate.</p>"
                      f"<p><b>Step 2: what the fund gives.</b> {_ep(e)} − {_ep(rf)} = {_ep(prem)} above the risk-free rate.</p>"
                      f"<p><b>Step 3: the share.</b> {_ep(m - rf)}/{_ep(prem)} = {tall(y, 4)}, or <b>{_y(y)}</b>.</p>"
                      f"<p><b>Check.</b> {_ep(rf)} + {tall(y, 4)} × {_ep(prem)} = {_pct(m, 2)}, the target. The risk that comes with it is {tall(y, 4)} × "
                      f"{_ep(sd)} = {_pct(y * sd, 2)}.</p><p>"
                    + (f"The target is above the {_ep(e)} of the fund, so {p.s} has to borrow {_y(y - 1)} of {p.p} own money." if y > 1 else
                       f"The target is below the {_ep(e)} of the fund, so a part of the money can be kept safe.")
                    + "</p><p><b>Remember:</b> compare the returns above the risk-free rate, not the returns themselves.</p>")
            _stem((rf + rund(y, 4) * prem) * 100, m * 100, 2)
            _stem(rund(y, 4) * sd * 100, y * sd * 100, 2)
            return sporsmal(q, _alt(svar, feller, _y), kort, full, tall=tallsvar(**ANDEL))
        svar = y * sd
        kand = _bland(r, [
            (m / e * sd, "The risk is scaled with the ratio of the two returns. Subtract the risk-free rate from both first.")], [
            (m / S, "The risk-free rate is not subtracted from the target. The line starts at the risk-free rate, where the risk is zero."),
            (sd, "This is the risk of the fund alone. The mix has another expected return, so it has another risk."),
            (y * y * sd, "The share is squared. That scaling belongs to the variance."),
            ((m - rf) * S, "The return above the risk-free rate is multiplied by the slope. To go from return to risk, divide by it."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = (f"<p>{fakta}</p><p>{p.n} wants an expected return of {_ep(m)}. What is the lowest standard deviation {p.s} can get with that return?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> The Sharpe ratio is {_ep(prem)}/{_ep(sd)} = {tall(S, 4)}. To earn {_ep(m - rf)} above the risk-free rate, the risk must be "
                f"{_ep(m - rf)}/{tall(S, 4)}.</p>")
        full = (HVA_MAAL
                + f"<p><b>Step 1: the extra return.</b> {_ep(m)} − {_ep(rf)} = {_ep(m - rf)} above the risk-free rate.</p>"
                  f"<p><b>Step 2: the share.</b> The fund gives {_ep(prem)} above the risk-free rate, so y = {_ep(m - rf)}/{_ep(prem)} = {tall(y, 4)}.</p>"
                  f"<p><b>Step 3: the risk.</b> {tall(y, 4)} × {_ep(sd)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Go along the line instead. Its slope is the Sharpe ratio, {_ep(prem)}/{_ep(sd)} = {tall(S, 4)}. Then {_ep(rf)} + {tall(S, 4)} × "
                  f"{_pct(svar)} = {_pct(m, 2)}, the target.</p>"
                  "<p>No mix does better. A fund with a higher Sharpe ratio would give the same return with less risk.</p>"
                  "<p><b>Remember:</b> risk = extra return over the Sharpe ratio.</p>")
        _stem(rund(y, 4) * sd * 100, svar * 100)
        _stem((m - rf) / rund(S, 4) * 100, svar * 100, 2)
        _stem((rf + rund(S, 4) * rund(svar, 5)) * 100, m * 100, 2)
        _godta(svar, (m - rf) / rund(S, 3), abs_=0.0005)
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    # yS og ES: målet er en risiko
    m = r.randrange(5, 41) / 100
    y = m / sd
    if not 0.25 < y < 1.7 or abs(y - 1) < 0.06:
        raise Avvis("målet skal gi en rimelig andel")
    if form == "yS":
        svar = y
        kand = _bland(r, [
            (y * y, "The variances are divided. The standard deviation of the mix is the share times the standard deviation of the fund.")], [
            (1 - y if y < 1 else y - 1, "This is the size of the position in the risk-free asset. The question asks for the fund."),
            (m / e, "The risk is divided by the expected return of the fund. Divide by its risk."),
            (1 / y, "The fraction is upside down. The fund's risk belongs below the line."),
            (sqrt(y), "The square root is taken. It belongs to variances, not to standard deviations."),
        ])
        feller = _velg(svar, kand, mind=0.0014)
        q = (f"<p>{fakta}</p><p>{p.n} is willing to accept a standard deviation of {_ep(m)}, not more. {_stor(p.s)} wants the highest expected return "
             f"{p.s} can get at that risk. What share of {p.p} money goes into the fund?</p>")
        kort = f"<p><b>{_y(y)}.</b> The risk of the mix is y × {_ep(sd)}. It must be {_ep(m)}, so y = {_ep(m)}/{_ep(sd)}.</p>"
        full = (HVA_MAAL
                + "<p><b>Step 1: use all the risk.</b> More risk gives a higher expected return, so the best mix goes all the way to the limit.</p>"
                  f"<p><b>Step 2: the share.</b> σ<sub>C</sub> = yσ<sub>P</sub>, so y = {_ep(m)}/{_ep(sd)} = {tall(y, 4)}, or <b>{_y(y)}</b>.</p>"
                  f"<p><b>Step 3: the rest.</b> "
                + (f"100% − {_y(y)} = {_y(1 - y)} stays at the risk-free rate.</p>" if y < 1 else
                   f"The limit is above the {_ep(sd)} of the fund, so {p.s} borrows {_y(y - 1)} of {p.p} own money.</p>")
                + f"<p><b>Check.</b> {tall(y, 4)} × {_ep(sd)} = {_pct(m, 2)}. The expected return is {_ep(rf)} + {tall(y, 4)} × {_ep(prem)} = "
                  f"{_pct(rf + y * prem, 2)}.</p>"
                  "<p>You do not need the utility function here. The limit on the risk already tells which point on the line to choose.</p>"
                  "<p><b>Remember:</b> the share is the risk you want over the risk of the fund.</p>")
        _stem(rund(y, 4) * sd * 100, m * 100, 2)
        _stem((rf + rund(y, 4) * prem) * 100, (rf + y * prem) * 100, 2)
        return sporsmal(q, _alt(svar, feller, _y), kort, full, tall=tallsvar(**ANDEL))
    svar = rf + S * m
    kand = _bland(r, [
        (y * e, "The expected return of the fund is scaled with the risk. Only the part above the risk-free rate can be scaled.")], [
        (S * m, "The risk-free rate is not added. This is only the extra return for the risk."),
        (rf + e / sd * m, "The slope uses the full expected return of the fund. Subtract the risk-free rate first."),
        (e, "This is the return of the fund alone, at another level of risk."),
        (rf + prem * m, "The risk premium is used as the slope. Divide it by the standard deviation of the fund first."),
    ])
    feller = _velg(svar, kand, mind=0.0013)
    q = (f"<p>{fakta}</p><p>What is the highest expected return {p.n} can get when {p.p} portfolio must have a standard deviation of {_ep(m)}?</p>")
    kort = (f"<p><b>{_pct(svar)}.</b> The Sharpe ratio of the fund is {_ep(prem)}/{_ep(sd)} = {tall(S, 4)}. E(r<sub>C</sub>) = {_ep(rf)} + {tall(S, 4)} × "
            f"{_ep(m)}.</p>")
    full = (HVA_MAAL
            + f"<p><b>Step 1: the slope of the line.</b> The Sharpe ratio is ({_ep(e)} − {_ep(rf)})/{_ep(sd)} = {tall(S, 4)}.</p>"
              f"<p><b>Step 2: walk along the line.</b> {_ep(rf)} + {tall(S, 4)} × {_ep(m)} = <b>{_pct(svar)}</b>.</p>"
              f"<p><b>Check.</b> Use the share instead. y = {_ep(m)}/{_ep(sd)} = {tall(y, 4)}. Then {_ep(rf)} + {tall(y, 4)} × {_ep(prem)} = {_pct(svar, 2)}.</p><p>"
            + (f"The risk is lower than the {_ep(sd)} of the fund, so {_y(1 - y)} of the money is kept safe." if y < 1 else
               f"The risk is higher than the {_ep(sd)} of the fund, so {p.s} borrows {_y(y - 1)} of {p.p} own money.")
            + "</p><p>No other mix of the two gives more at this risk. A fund with a higher Sharpe ratio would.</p>"
              "<p><b>Remember:</b> start at the risk-free rate and add the Sharpe ratio times the risk.</p>")
    _stem((rf + rund(S, 4) * m) * 100, svar * 100)
    _stem((rf + rund(y, 4) * prem) * 100, svar * 100, 2)
    _godta(svar, rf + rund(S, 3) * m, abs_=0.0005)
    return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))


# ---------------------------------------------------------------------------
# nytte-aversjon · risikoaversjonen bak et observert valg
# ---------------------------------------------------------------------------
HVA_AVERSJON = ("<p><b>What it is.</b> The formula for y goes from tastes to a choice. Here the choice is known, so you go the other way. If the share is "
                "the best one for the investor, the extra return on the last krone in the fund equals what it costs her in risk. A low share means that "
                "risk weighs heavily, so A is high.</p>")
H_AVERSJON = hjelp3(
    "The question starts with a choice an investor has made and asks which number makes this choice the best one.",
    "y = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) is on the formula sheet. Solve it for A: A = [E(r<sub>P</sub>) − r<sub>f</sub>]/(yσ<sub>P</sub>²). It "
    "can be solved for the expected return or the risk-free rate in the same way.",
    "<p><b>Step 1: the share.</b> Find y from what the investor does. It is the amount in the fund over the investor's own money. A loan makes it larger than "
    "one.</p>"
    "<p><b>Step 2: turn the formula around.</b> Move the number you look for to the other side and leave the rest.</p>"
    "<p><b>Step 3: put in decimals.</b> Square the standard deviation.</p>"
    "<p><b>Step 4: test it.</b> Put the answer back in the formula. It must give the share you started with.</p>"
    "<p><b>Watch out:</b> a higher share means a lower A. The two move in opposite directions.</p>")


@familie("nytte-aversjon", tema="nytte", antall=8, tittel="Risk aversion behind an observed choice", hjelp=H_AVERSJON)
@_former("nytte-aversjon", ["andel", "andel", "belop", "belop", "alt", "rente", "forventning", "laan"])
def _(r, form):
    p = _folk(r, 1)[0]
    fond = r.choice(ETT)
    e, sd = _ett(r)
    rf = _rf(r, 2, 8, e, sd)
    prem, v2 = e - rf, sd * sd
    her = HVA_AVERSJON.replace("costs her", f"costs {p.o}")
    nyt = "U = E(r) − ½Aσ²"
    if form == "rente":
        A = r.choice([1, 1.5, 2, 2.5, 3])
        svar = e - A * v2
        if not 0.012 < svar < 0.06 or abs(svar - rf) < 0.004:
            raise Avvis("renten skal være rimelig")
        kand = _bland(r, [
            (e - A / 2 * v2, "The ½ is kept. The formula for the best share has no ½. It disappeared when the utility was maximised.")], [
            (e - A * sd if e - A * sd > 0 else None, "The standard deviation is not squared."),
            (e - v2, "The risk aversion is left out. The premium must be as large as A times the variance."),
            (A * v2, "This is the risk premium that makes the share 100%. Subtract it from the expected return to get the rate."),
            (e - 2 * A * v2 if e - 2 * A * v2 > 0.002 else None, "The penalty is counted twice."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = (f"<p>{p.n} has the utility function {nyt} with A = {_et(A)}. {fond} has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}.</p>"
             f"<p>At which risk-free rate would {p.s} put exactly 100% of {p.p} money in the fund, with no loan and nothing in the bank?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> With y = 1 the formula says E(r<sub>P</sub>) − r<sub>f</sub> = Aσ<sub>P</sub>². So r<sub>f</sub> = {_ep(e)} − {_et(A)} × "
                f"{_et(sd)}².</p>")
        full = (her
                + "<p><b>Step 1: use the share.</b> All the money in the fund and nothing else means y = 1.</p>"
                  "<p><b>Step 2: turn the formula around.</b> 1 = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) gives r<sub>f</sub> = E(r<sub>P</sub>) − "
                  "Aσ<sub>P</sub>².</p>"
                  f"<p><b>Step 3: put in the numbers.</b> {_et(e)} − {_et(A)} × {_et(v2)} = {_et(e)} − {_et(A * v2)} = {_et(svar)}, or <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The premium is then {_et(A * v2)} and y<sup>*</sup> = {_et(A * v2)}/({_et(A)} × {_et(v2)}) = 1.</p>"
                  f"<p>At a lower rate the premium is larger, so {p.s} borrows to hold more of the fund. At a higher rate {p.s} moves money to the bank.</p>"
                  "<p><b>Remember:</b> the best share is 100% when the risk premium equals A times the variance.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "forventning":
        A, y = r.choice([2, 3, 4, 5]), r.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.2])
        svar = rf + y * A * v2
        if not 0.055 < svar < 0.16 or not 0.17 < (svar - rf) / sd < 0.52:
            raise Avvis("forventningen skal være rimelig")
        kand = _bland(r, [
            (rf + y * A / 2 * v2, "The ½ from the utility function is used. The formula for the best share has no ½.")], [
            (y * A * v2, "This is only the risk premium. The expected return also contains the risk-free rate."),
            (rf + A * v2, "The share is left out. This is the expected return that would make 100% in the fund the best choice."),
            (rf + A * v2 / y, "The share stands on the wrong side. A larger share needs a larger premium, so multiply."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = (f"<p>{p.n} has the utility function {nyt} with A = {A}. The risk-free rate is {_ep(rf)}. {_stor(p.s)} has "
             + (f"put {_ep(y)} of {p.p} money in {fond}" if y < 1 else f"borrowed and holds {_ep(y)} of {p.p} own money in {fond}")
             + f", which has a standard deviation of {_ep(sd)}. The split is the best one for {p.o}.</p><p>What expected return must {p.s} have in mind for the "
               "fund?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> The risk premium must be yAσ<sub>P</sub>² = {_et(y)} × {A} × {_et(sd)}² = {_et(y * A * v2)}. Add the risk-free rate of "
                f"{_ep(rf)}.</p>")
        full = (her
                + "<p><b>Step 1: turn the formula around.</b> y = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) gives E(r<sub>P</sub>) = r<sub>f</sub> + "
                  "yAσ<sub>P</sub>².</p>"
                  f"<p><b>Step 2: the premium.</b> {_et(y)} × {A} × {_et(v2)} = {_et(y * A * v2)}, or {_ep(y * A * v2)}.</p>"
                  f"<p><b>Step 3: add the risk-free rate.</b> {_ep(rf)} + {_ep(y * A * v2)} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Put it back: {_et(y * A * v2)}/({A} × {_et(v2)}) = {_et(y)}, the share {p.s} holds.</p>"
                  f"<p>This is how you read a belief out of a portfolio. If {p.s} expected less than this, {p.s} would hold less of the fund.</p>"
                  "<p><b>Remember:</b> the larger the share someone holds, the higher the return they expect or the less they mind risk.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form == "alt":
        y = 1.0
        hva = (f"{p.n} has put all {p.p} money in {fond}. {_stor(p.s)} has nothing in the bank and no loan")
        ystr, yforkl = "1", "All the money in the fund, nothing else: y = 1."
    elif form == "andel":
        y = r.choice([0.25, 0.3, 0.35, 0.4, 0.45, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85])
        hva = f"{p.n} has put {_ep(y)} of {p.p} money in {fond} and the rest in the risk-free asset"
        ystr, yforkl = _et(y), f"The share is given: y = {_et(y)}."
    elif form == "laan":
        y = r.choice([1.1, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4, 1.5])
        hva = (f"{p.n} has borrowed {_ep(y - 1)} of what {p.s} owns at the risk-free rate. {_stor(p.s)} has put everything, the loan included, in {fond}")
        ystr, yforkl = _et(y), f"The own money is 100% and the loan is {_ep(y - 1)} on top, so y = {_et(y)}."
    else:
        W = r.choice([200, 250, 400, 500, 600, 800, 1000]) * 1000
        y = r.choice([0.3, 0.35, 0.4, 0.45, 0.6, 0.65, 0.7, 0.75, 0.8])
        F_ = round(y * W)
        if F_ % 10000:
            raise Avvis("runde beløp")
        hva = f"{p.n} has {_nok(F_)} in {fond} and {_nok(W - F_)} in the risk-free asset"
        ystr, yforkl = _et(y), f"All the money is {_nok(F_)} + {_nok(W - F_)} = {_nok(W)}. The share is y = {_nok(F_)}/{_nok(W)} = {_et(y)}."
    svar = prem / (y * v2)
    if not 1.1 < svar < 9:
        raise Avvis("risikoaversjonen skal være rimelig")
    kand = _bland(r, [
        (prem / v2 if y != 1 else None, "The share is left out. This would be the risk aversion of someone with 100% in the fund."),
        (2 * svar, "The ½ from the utility function is used. The formula for the best share has no ½. It disappeared when the utility was "
                   "maximised.")], [
        (y * prem / v2 if y != 1 else None, "The share is multiplied in. It stands below the line together with the variance, so a larger share means a lower "
                                            "risk aversion."),
        (e / (y * v2), "The risk-free rate is not subtracted. Only the return above it is pay for risk."),
        (prem / (y * sd), "The standard deviation is not squared. The formula has the variance."),
        (prem / ((1 - y) * v2) if y < 1 else None, "The share of the risk-free asset is used. The formula is about the share in the fund."),
        (svar / 2, "The risk is counted twice. With the usual utility function there is no 2 in the formula."),
        (prem / (F_ / (W - F_) * v2) if form == "belop" else None, "The amount in the fund is divided by the amount outside it. Divide by all the "
                                                                   "money."),
        (prem / ((y - 1) * v2) if y > 1 else None, "Only the loan is used as the share. The own money is in the fund as well."),
    ])
    feller = _velg(svar, kand, mind=0.0013)
    q = (f"<p>{hva}. The fund has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. The risk-free rate is {_ep(rf)}.</p><p>{_stor(p.p)} "
         f"utility function is {nyt}. For which risk aversion A is this the best split?</p>")
    kort = (f"<p><b>A = {tall(svar, 3)}.</b> " + (f"y = {ystr}. " if form in ("laan", "alt") else "")
            + (f"The share is y = {_nok(F_)}/{_nok(W)} = {ystr}. " if form == "belop" else "")
            + f"Turn the formula around: A = ({_ep(e)} − {_ep(rf)})/({ystr} × {_et(sd)}²) = {_et(prem)}/{_et(y * v2, 0, 8)}.</p>")
    full = (her
            + f"<p><b>Step 1: the share.</b> {yforkl}</p>"
              "<p><b>Step 2: turn the formula around.</b> y = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) gives A = [E(r<sub>P</sub>) − r<sub>f</sub>]/"
              "(yσ<sub>P</sub>²).</p>"
              f"<p><b>Step 3: put in the numbers.</b> A = {_et(prem)}/({ystr} × {_et(v2)}) = {_et(prem)}/{_et(y * v2, 0, 8)} = <b>{tall(svar, 3)}</b>.</p>"
              f"<p><b>Check.</b> Put it back: {_et(prem)}/({tall(svar, 3)} × {_et(v2)}) = {tall(y, 3)}, the share we started with.</p><p>"
            + {"andel": f"With the same view of the fund, someone with a higher A than {tall(svar, 3)} would hold a smaller share in it.",
               "belop": f"With as much money and the same view of the fund, someone with a higher A than {tall(svar, 3)} would hold less in it.",
               "alt": f"Someone with a higher A would keep some money in the bank. Someone with a lower A would borrow.",
               "laan": f"Borrowing does not mean that {p.s} likes risk. A is above zero, so {p.s} still demands to be paid for it."}[form]
            + "</p><p><b>Remember:</b> the more someone holds in the fund, the lower the risk aversion behind it.</p>")
    _stem(prem / (rund(svar, 3) * v2), y, 3)
    return sporsmal(q, _alt(svar, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL))


# ---------------------------------------------------------------------------
# nytte-knekk · det koster mer å låne enn man får på innskudd
# ---------------------------------------------------------------------------
HVA_KNEKK = ("<p><b>What it is.</b> With two rates the capital allocation line has a kink at the point where 100% is in the fund. To the left you lend to "
             "the bank and earn the low rate. To the right you borrow at the high rate, so the line is flatter there. This splits investors into three "
             "groups. Careful ones save a part. Brave ones borrow. The group in the middle stops exactly at 100%, because saving pays too little and "
             "borrowing costs too much.</p>")
H_KNEKK = hjelp3(
    "The question is about an investor who earns one rate on savings and pays a higher rate on loans.",
    "Use y = [E(r<sub>P</sub>) − r]/(Aσ<sub>P</sub>²) twice. First r is the lending rate, what you earn on savings. Then r is the borrowing rate. The sheet has "
    "the formula with one rate only. An investor is a saver, a borrower or neither.",
    "<p><b>Step 1: try the lending rate.</b> If the share comes out below 100%, the investor saves a part. That is the answer.</p>"
    "<p><b>Step 2: if not, try the borrowing rate.</b> If the share is still above 100%, the investor borrows. That is the answer.</p>"
    "<p><b>Step 3: if neither fits,</b> the investor neither saves nor borrows. Ask what the share in the fund is then.</p>"
    "<p><b>Watch out:</b> each rate counts only on its own side. Never use the average of the two and never use the low rate for someone who "
    "borrows.</p>")
H_KNEKK_E = hjelp3(
    "The question is about the return of an investor who borrows at a rate that is higher than the rate on savings.",
    "y = [E(r<sub>P</sub>) − r<sub>B</sub>]/(Aσ<sub>P</sub>²) and E(r<sub>C</sub>) = r<sub>B</sub> + y[E(r<sub>P</sub>) − r<sub>B</sub>] when the share y is above "
    "100%. r<sub>B</sub> is the borrowing rate. Not on the formula sheet.",
    "<p><b>Step 1: which side?</b> Find the share with the borrowing rate. If it is above 100%, the investor borrows.</p>"
    "<p><b>Step 2: the return.</b> The whole amount in the fund earns the expected return. The part above 100% is a loan that costs the borrowing "
    "rate.</p>"
    "<p><b>Step 3: test it.</b> Start at the borrowing rate and add the share times the premium above that rate. You should get the same.</p>"
    "<p><b>Watch out:</b> a borrower has no savings, so the lending rate plays no part at all.</p>")
H_KNEKK_A = hjelp3(
    "The question is about the investors who neither save nor borrow. It asks for the risk aversion where that group ends.",
    "The best share is exactly 100% when the premium equals Aσ<sub>P</sub>², so A = [E(r<sub>P</sub>) − r]/σ<sub>P</sub>². The rate r is the borrowing rate at "
    "one end and the lending rate at the other. Not on the formula sheet.",
    "<p><b>Step 1: which end?</b> Investors with a low A want more risk and think about a loan. Investors with a high A want less risk and think about "
    "saving.</p>"
    "<p><b>Step 2: the rate at that end.</b> For someone who thinks about a loan it is the borrowing rate. For a saver it is the lending rate.</p>"
    "<p><b>Step 3: the limit.</b> Set the share to 100% in the formula for y and solve for A.</p>"
    "<p><b>Watch out:</b> use the variance of the fund, not the standard deviation.</p>")


@familie("nytte-knekk", tema="nytte", antall=9, tittel="Borrowing costs more than saving pays", hjelp=H_KNEKK)
@_former("nytte-knekk", ["laaner", "laaner", "knekk", "knekk", "sparer", "sparer", "E", "lavA", "hoyA"])
def _(r, form):
    p = _folk(r, 1)[0]
    fond = r.choice(ETT)
    e, sd = _ett(r, 9, 15, 14, 28)
    rL = r.randrange(2, 8) / 200
    rB = rL + r.choice([4, 5, 6, 7]) / 200
    v2 = sd * sd
    if e - rB < 0.025 or not 0.2 < (e - rL) / sd < 0.55:
        raise Avvis("fondet skal gi mer enn lånet koster")
    bank = f"{fond} has an expected return of {_ep(e)} and a standard deviation of {_ep(sd)}. The bank pays {_ep(rL)} on savings (the lending rate) and charges {_ep(rB)} on loans (the borrowing rate)."
    if form in ("lavA", "hoyA"):
        lav, hoy = (e - rB) / v2, (e - rL) / v2
        svar, annen = (lav, hoy) if form == "lavA" else (hoy, lav)
        rr, ra = (rB, rL) if form == "lavA" else (rL, rB)
        if not 1 < lav or not hoy < 9:
            raise Avvis("grensene skal være rimelige")
        kand = _bland(r, [
            (annen, f"This limit uses the {'lending' if form == 'lavA' else 'borrowing'} rate. The investors at this end of the group think about "
                    f"{'a loan' if form == 'lavA' else 'saving'}, so another rate counts.")], [
            (2 * svar, "The ½ from the utility function is used. The formula for the best share has no ½."),
            ((lav + hoy) / 2, "The average of the two rates is used. Each rate counts only on its own side."),
            ((e - rr) / sd, "The standard deviation is not squared. The formula has the variance."),
            (e / v2, "No rate is subtracted. Compare the fund with the rate the investor would pay or earn."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        if form == "lavA":
            spm = "Below which risk aversion A does an investor start to borrow?"
        else:
            spm = "Above which risk aversion A does an investor start to keep some money in the bank?"
        q = (f"<p>{bank} All investors agree on this and use U = E(r) − ½Aσ², but they have different risk aversion. Some of them put exactly 100% of their "
             f"money in the fund.</p><p>{spm}</p>")
        side = "borrowing" if form == "lavA" else "lending"
        kort = (f"<p><b>A = {tall(svar, 3)}.</b> With the {side} rate the best share is 100% when A = ({_ep(e)} − {_ep(rr)})/{_et(sd)}² = {_et(e - rr)}/"
                f"{_et(v2)}.</p>")
        full = (HVA_KNEKK
                + f"<p><b>Step 1: which rate?</b> "
                + ("Someone who wants to go above 100% needs a loan, so the borrowing rate counts." if form == "lavA" else
                   "Someone who wants to go below 100% puts the rest in the bank, so the lending rate counts.") + "</p>"
                  f"<p><b>Step 2: set the share to 100%.</b> 1 = ({_et(e)} − {_et(rr)})/(A × {_et(v2)}).</p>"
                  f"<p><b>Step 3: solve for A.</b> A = {_et(e - rr)}/{_et(v2)} = <b>{tall(svar, 3)}</b>.</p>"
                  f"<p><b>Step 4: the whole group.</b> The other limit uses the {_ep(ra)}: {_et(e - ra)}/{_et(v2)} = {tall(annen, 3)}. Everyone with A between "
                  f"{tall(lav, 3)} and {tall(hoy, 3)} stays at exactly 100%.</p>"
                  f"<p><b>Check.</b> Take A = {_et(rund((lav + hoy) / 2, 1))}. With the lending rate the share would be "
                  f"{_y((e - rL) / (rund((lav + hoy) / 2, 1) * v2))}, so no saving. With the borrowing rate it would be "
                  f"{_y((e - rB) / (rund((lav + hoy) / 2, 1) * v2))}, so no loan.</p>"
                  "<p><b>Remember:</b> the borrowing rate sets the lower limit for A. The lending rate sets the upper one.</p>")
        m = rund((lav + hoy) / 2, 1)
        if not (e - rL) / (m * v2) > 1.02 or not (e - rB) / (m * v2) < 0.98:
            raise Avvis("kontrollen skal ligge midt i gruppen")
        return sporsmal(q, _alt(svar, feller, lambda v: tall(v, 3)), kort, full, tall=tallsvar(**TALL), hjelp=H_KNEKK_A)

    A = r.choice([1.2, 1.5, 1.8, 2, 2.5, 3, 3.5, 4, 5, 6])
    Av = A * v2
    yL, yB, yM = (e - rL) / Av, (e - rB) / Av, (e - (rL + rB) / 2) / Av
    gruppe = "sparer" if yL < 0.96 else "laaner" if yB > 1.05 else "knekk" if yL > 1.06 and yB < 0.95 else None
    if gruppe is None or gruppe != ("laaner" if form == "E" else form) or not 0.25 < yL < 2.2:
        raise Avvis("investoren skal høre til den gruppen formen spør om")
    if form == "E":
        svar = rB + yB * (e - rB)
        kand = _bland(r, [
            (rL + yL * (e - rL), "The rate on savings is used for the loan, both in the share and in the return. The bank charges more for a loan."),
            (yB * e - (yB - 1) * rL, "The share is right, but the interest is counted at the rate on savings. The loan costs the higher rate.")], [
            (yB * e, "The interest on the loan is missing."),
            (e, "This is the return of the fund alone. The best split holds more than 100% in it."),
            (rL + yB * (e - rB), "The start is the rate on savings. A borrower has no savings, so start at the borrowing rate."),
        ])
        feller = _velg(svar, kand, mind=0.0013)
        q = (f"<p>{bank} {p.n} has the utility function U = E(r) − ½Aσ² with A = {_et(A)} and picks the best split.</p><p>What is the expected return on {p.p} own "
             "money?</p>")
        kort = (f"<p><b>{_pct(svar)}.</b> {p.n} borrows: y<sup>*</sup> = {_et(e - rB)}/{_et(Av)} = {_y(yB)} with the borrowing rate. E(r<sub>C</sub>) = {_ep(rB)} + "
                f"{tall(yB, 4)} × {_ep(e - rB)}.</p>")
        full = (HVA_KNEKK
                + f"<p><b>Step 1: does {p.s} borrow?</b> With the borrowing rate the share is ({_ep(e)} − {_ep(rB)})/({_et(A)} × {_et(sd)}²) = {_et(e - rB)}/{_et(Av)} = "
                  f"{tall(yB, 4)}. It is above 1, so {p.s} borrows {_y(yB - 1)} of {p.p} own money.</p>"
                  f"<p><b>Step 2: the expected return.</b> {_ep(rB)} + {tall(yB, 4)} × ({_ep(e)} − {_ep(rB)}) = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> In parts: the fund gives {tall(yB, 4)} × {_ep(e)} = {_pct(yB * e, 2)}. The loan costs {tall(yB - 1, 4)} × {_ep(rB)} = "
                  f"{_pct((yB - 1) * rB, 2)}. The difference is {_pct(svar, 2)}.</p>"
                  f"<p>If {p.s} could borrow at {_ep(rL)}, the share would be {_y(yL)} and the expected return {_pct(rL + yL * (e - rL), 2)}. The more expensive loan "
                  "makes risk less rewarding.</p>"
                  "<p><b>Remember:</b> for a borrower the borrowing rate takes the place of the risk-free rate everywhere.</p>")
        _stem((rB + rund(yB, 4) * (e - rB)) * 100, svar * 100)
        _stem(rund(rund(yB, 4) * e * 100, 2) - rund(rund(yB - 1, 4) * rB * 100, 2), svar * 100, 2)
        _stem(rund(yB, 4) * e * 100, yB * e * 100, 2)
        _stem(rund(yB - 1, 4) * rB * 100, (yB - 1) * rB * 100, 2)
        _godta(svar, rB + rund(yB, 3) * (e - rB), abs_=0.0005)
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA), hjelp=H_KNEKK_E)

    svar = {"sparer": yL, "laaner": yB, "knekk": 1.0}[form]
    fL = (yL, "This uses the rate on savings, but the result is above 100%. That takes a loan and the bank charges more for it." if form != "sparer" else "")
    fB = (yB, {"sparer": "This uses the borrowing rate, but the result is below 100%. Then there is no loan. The money outside the fund earns the rate on "
                         "savings.",
               "knekk": "This uses the borrowing rate, but the result is below 100%. Then there is no loan and that rate does not count.",
               "laaner": ""}[form])
    fast = {"sparer": [fB], "laaner": [fL], "knekk": [fL, fB]}[form]
    kand = _bland(r, fast, [
        (yM, "The average of the two rates is used. An investor saves or borrows, never both, so only one rate can count."),
        (2 * svar if form != "knekk" else 2 * yL, "The ½ from the utility function is used again in the formula. It disappeared when the utility was maximised."),
        (1.0 if form != "knekk" else None, "This is right for investors who neither want to save nor to borrow. Test both rates before you stop here."),
        (e / Av, "No rate is subtracted. Compare the fund with what the money costs or earns in the bank."),
    ])
    feller = _velg(svar, kand, mind=0.0014)
    q = (f"<p>{bank} {p.n} has the utility function U = E(r) − ½Aσ² with A = {_et(A)}.</p><p>What share of {p.p} money should {p.s} put in the fund?</p>")
    s1 = f"({_ep(e)} − {_ep(rL)})/({_et(A)} × {_et(sd)}²) = {_et(e - rL)}/{_et(Av)} = {_y(yL)}"
    s2 = f"({_ep(e)} − {_ep(rB)})/({_et(A)} × {_et(sd)}²) = {_et(e - rB)}/{_et(Av)} = {_y(yB)}"
    if form == "sparer":
        kort = f"<p><b>{_y(yL)}.</b> With the rate on savings: {_et(e - rL)}/{_et(Av)}. It is below 100%, so {p.s} saves the rest and never needs the loan.</p>"
        steg = (f"<p><b>Step 1: try the rate on savings.</b> {s1}.</p>"
                f"<p><b>Step 2: does it fit?</b> Yes. The share is below 100%, so {p.s} really puts money in the bank and earns {_ep(rL)}. The answer is "
                f"<b>{_y(yL)}</b>.</p>"
                f"<p><b>Step 3: the rate on loans.</b> It plays no part. {_stor(p.s)} has {_y(1 - yL)} left over and does not borrow.</p>")
        sjekk = (f"At 100% in the fund, the last krone adds {_ep(e - rL)} more than the bank but costs {_et(A)} × {_et(v2)} = {_ep(Av)} in risk. That is too much, so "
                 f"{p.s} should hold less than 100%.")
    elif form == "laaner":
        kort = (f"<p><b>{_y(yB)}.</b> With the rate on savings the share would be {_y(yL)}, which takes a loan. With the rate on loans it is {_et(e - rB)}/{_et(Av)}, "
                "still above 100%.</p>")
        steg = (f"<p><b>Step 1: try the rate on savings.</b> {s1}. This is above 100%, so it takes a loan. The rate is wrong for a loan.</p>"
                f"<p><b>Step 2: try the rate on loans.</b> {s2}.</p>"
                f"<p><b>Step 3: does it fit?</b> Yes. It is above 100%, so {p.s} borrows {_y(yB - 1)} of {p.p} own money at {_ep(rB)}. The answer is <b>{_y(yB)}</b>.</p>")
        sjekk = (f"At 100% in the fund, one more krone adds {_ep(e - rB)} more than the loan costs. The price in risk is {_et(A)} × {_et(v2)} = {_ep(Av)}. That is less, so "
                 f"{p.s} should go beyond 100%.")
    else:
        kort = (f"<p><b>100.00%.</b> With the rate on savings the share would be {_y(yL)}, but that takes a loan. With the rate on loans it is {_y(yB)}, but then there "
                "is no loan. All the money in the fund is best.</p>")
        steg = (f"<p><b>Step 1: try the rate on savings.</b> {s1}. This is above 100%, so it takes a loan. {_stor(p.s)} does not want to save.</p>"
                f"<p><b>Step 2: try the rate on loans.</b> {s2}. This is below 100%, so there would be no loan. {_stor(p.s)} does not want to borrow.</p>"
                "<p><b>Step 3: neither fits.</b> The best choice is the kink itself, <b>100.00%</b> in the fund.</p>")
        sjekk = (f"At 100% the last krone costs {_et(A)} × {_et(v2)} = {_ep(Av)} in risk. Moved to the bank it would lose {_ep(e - rL)} in extra return, which is more. "
                 f"One more borrowed krone would add only {_ep(e - rB)}, which is less. So {p.s} stays.")
    full = (HVA_KNEKK + steg + f"<p><b>Check.</b> {sjekk}</p>"
            "<p><b>Remember:</b> savings rate first, loan rate second. If neither fits, stop at 100%.</p>")
    return sporsmal(q, _alt(svar, feller, _y), kort, full, tall=tallsvar(**ANDEL))


# ---------------------------------------------------------------------------
# STATISKE · avhenger svaret av nyttefunksjonen?
# ---------------------------------------------------------------------------
H_AVHENGER = hjelp3(
    "The question is about what the utility function decides and what it leaves alone.",
    "The Sharpe ratio is [E(r<sub>P</sub>) − r<sub>f</sub>]/σ<sub>P</sub>. The best share is y = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) for "
    "U = E(r) − ½Aσ². Look for A in each of them.",
    "<p><b>Step 1: is there a risk-free asset?</b> With one you can scale the risk of a fund up or down. Without one you must take the fund as it is.</p>"
    "<p><b>Step 2: which decision?</b> Which fund to hold and how much of it are two separate questions.</p>"
    "<p><b>Step 3: look for the taste.</b> If the number that settles the question contains A or the utility function, the answer can differ between "
    "investors.</p>"
    "<p><b>Watch out:</b> ranking funds on their own is not the same task as finding the best partner for the risk-free asset.</p>")

statisk("nytte-avhenger-s01", tema="nytte", type="begrep", hjelp=H_AVHENGER,
        q="<p>There are three risky funds and a risk-free asset. You may combine the risk-free asset with only one of the funds. Does the best choice of fund "
          "depend on how risk-averse you are?</p>",
        alternativer=[
            R("No, everyone who dislikes risk picks the highest Sharpe ratio"),
            F("Yes, a careful investor should pick the fund with the lowest standard deviation", "A careful investor can lower the risk in another way: hold "
              "less of a fund that pays better for its risk."),
            F("Yes, you should pick the fund that gives you the highest utility on its own", "That is how you rank funds when all the money must go into one "
              "of them. Here a part can be kept safe or borrowed."),
            F("No, everyone should pick the fund with the highest expected return", "A high return can be bought with a lot of risk. Compare the funds at the "
              "same risk."),
        ],
        kort="<p><b>No.</b> The steepest capital allocation line gives the most expected return at every level of risk. Its slope is the Sharpe ratio, which "
             "contains no A. Risk aversion only decides how much you put in.</p>",
        full="<p><b>Two decisions, not one.</b> First you decide which fund to hold. Then you decide how much of it. Only the second one is a matter of "
             "taste.</p>"
             "<p><b>Step 1: what each fund offers.</b> Mixed with the risk-free asset, a fund gives a straight line of choices. The slope is its Sharpe "
             "ratio.</p>"
             "<p><b>Step 2: compare at the same risk.</b> The risk-free rate is 2%. Fund X has 7% and a risk of 10%. Fund Y has 11% and a risk of 25%. The "
             "Sharpe ratios are 0.5 and 0.36. Mix Y down to a risk of 10%: 2% + 0.36 × 10% = 5.6%. X gives 7% at the same risk.</p>"
             "<p><b>Step 3: this holds everywhere.</b> Pick any risk you like. The line of X is higher. Someone who loves safety and someone who loves risk both "
             "want to be on it.</p>"
             "<p><b>On the exam:</b> give the Sharpe ratios, name the fund and add that the choice does not depend on the risk aversion. The risk aversion comes "
             "in when you find y<sup>*</sup>.</p>"
             "<p><b>Remember:</b> Sharpe ratio for which fund, utility for how much.</p>")

statisk("nytte-avhenger-s02", tema="nytte", type="tolkning", hjelp=H_AVHENGER,
        q="<p>You have found the best fund to combine with the risk-free asset and the best share in it for U = E(r) − ½Aσ². Then you learn that the investor "
          "really has U = E(r) − 0.8Aσ³. What changes?</p>",
        alternativer=[
            R("The fund stays the same, the share in it changes"),
            F("The fund changes, the share in it stays the same", "The share comes from maximising the utility, so it must be found again. Then ask what the choice "
              "of fund was based on."),
            F("Both the fund and the share in it change", "Look at the number that picks the fund. It is a ratio of return and risk with no trace of the utility "
              "function."),
            F("Neither the fund nor the share in it changes", "The formula for y was derived from the first function. With σ³ the penalty for risk grows in another "
              "way."),
        ],
        kort="<p><b>Same fund, new share.</b> The fund was chosen by its Sharpe ratio, which contains no utility function. The share comes from maximising the "
             "utility, so it must be found again.</p>",
        full="<p><b>What the new function says.</b> The investor still likes return and dislikes risk. Only the shape of the penalty is new.</p>"
             "<p><b>Step 1: the fund.</b> At any level of risk the investor wants as much expected return as possible. That is true for both functions. So the "
             "steepest line is still the best and the fund with the highest Sharpe ratio is still the right one.</p>"
             "<p><b>Step 2: the share.</b> The formula on the sheet belongs to ½Aσ². Now you maximise r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>] − "
             "0.8Ay³σ<sub>P</sub>³. The derivative gives E(r<sub>P</sub>) − r<sub>f</sub> = 2.4Ay²σ<sub>P</sub>³, so y<sup>*</sup> is a square root.</p>"
             "<p><b>Step 3: what this means for your answer.</b> Keep the first part of your solution. Redo only y<sup>*</sup> and the numbers that follow from "
             "it.</p>"
             "<p><b>Remember:</b> as long as the investor likes return and dislikes risk, the fund does not depend on the utility function.</p>")

statisk("nytte-avhenger-s03", tema="nytte", type="begrep", hjelp=H_AVHENGER,
        q="<p>Two investors must each put all their money in one of these funds. There is no risk-free asset.</p>"
          + _tab(["Fund", "E(r)", "σ"], [["Stillvann Income", "5%", "9%"], ["Fjellro Balanced", "9%", "18%"], ["Tindra Equity", "13%", "31%"]])
          + "<p>Both use U = E(r) − ½Aσ². Can they end up in different funds?</p>",
        alternativer=[
            R("Yes, because a high A makes risk count more and can put a safer fund on top"),
            F("No, both should take the fund with the highest Sharpe ratio", "The Sharpe ratio decides when you can scale the risk with a risk-free asset. Here you "
              "must take each fund with all its risk."),
            F("No, the utility describes the fund and is the same for everyone", "The penalty for risk contains A. The same fund gets another score from another "
              "investor."),
            F("Yes, a high A pulls the investor towards the fund with the highest return", "A high A makes the penalty for risk heavier. That hurts the funds with "
              "most risk."),
        ],
        kort="<p><b>Yes.</b> Without a risk-free asset you rank the funds by utility, which contains A. A heavy penalty for risk moves the safer funds up the "
             "list.</p>",
        full="<p><b>Why this case is different.</b> Without a risk-free asset you cannot tune the risk. You get the fund as it is. Then your own taste decides "
             "whether the extra return is worth the extra risk.</p>"
             "<p><b>Step 1: an investor with A = 1.</b> The utilities are 0.05 − ½ × 0.09² = 0.0460, 0.09 − ½ × 0.18² = 0.0738 and 0.13 − ½ × 0.31² = 0.0820. "
             "Tindra comes first.</p>"
             "<p><b>Step 2: an investor with A = 6.</b> Now they are 0.05 − 3 × 0.09² = 0.0257, 0.09 − 3 × 0.18² = −0.0072 and 0.13 − 3 × 0.31² = −0.1583. "
             "Stillvann comes first and Tindra last.</p>"
             "<p><b>Step 3: what happened?</b> The expected returns are the same for both. Only the weight on the variance is new. It hits Tindra hardest, because its "
             "variance is the largest.</p>"
             "<p><b>Remember:</b> no risk-free asset, rank by utility. With a risk-free asset, rank by Sharpe ratio.</p>")

statisk("nytte-avhenger-s04", tema="nytte", type="tolkning", hjelp=H_AVHENGER,
        q="<p>You have ranked some funds on their own with U = E(r) − ½Aσ². Now the investor uses U = 1.4E(r) − 0.3Aσ² instead, with the same A. What may happen to "
          "the ranking?</p>",
        alternativer=[
            R("Funds with high return and high risk may climb"),
            F("Funds with low return and low risk may climb", "Return counts more than before and risk counts less. Which kind of fund gains from that?"),
            F("Nothing, because all the funds get the same new factors", "The factors are the same for all, but the funds have different amounts of return and risk. "
              "So their scores change by different amounts."),
            F("The scores change, but every fund rises by the same amount", "Each fund gains in step with its own return and its own variance. These are not the "
              "same."),
        ],
        kort="<p><b>High return and high risk may climb.</b> Each unit of return now counts more and each unit of variance counts less. That helps the funds that have "
             "much of both.</p>",
        full="<p><b>How to answer without a calculation.</b> Compare the weights. The factor in front of the expected return goes from 1 to 1.4. The factor in front of "
             "Aσ² goes from 0.5 to 0.3. Return has become more important and risk less important.</p>"
             "<p><b>Step 1: who gains?</b> A fund with a high return gains most from the first change. A fund with a high variance gains most from the second. Often "
             "this is the same fund.</p>"
             "<p><b>Step 2: how sure is it?</b> It <i>may</i> climb. If the ranking was clear before, it can stay as it was. The size of A matters too. With a high A "
             "the penalty can still keep the risky fund down.</p>"
             "<p><b>Step 3: the same thing in one number.</b> Divide the function by 1.4. It becomes E(r) − 0.214Aσ², which is the usual function with a risk aversion "
             "of 0.429A. The investor acts like someone who is less risk-averse.</p>"
             "<p><b>Remember:</b> look at the two factors. More weight on return and less on risk favour the bold funds.</p>")

statisk("nytte-avhenger-s05", tema="nytte", type="tolkning", hjelp=H_AVHENGER,
        q="<p>An investor combines one risky fund with a risk-free asset. Her utility function turns out to be U = 1.6E(r) − 0.3Aσ², not U = E(r) − ½Aσ². What happens to "
          "her best choice?</p>",
        alternativer=[
            R("She holds a larger share of the same fund"),
            F("She holds a smaller share of the same fund", "Return counts more and risk counts less than you thought. That makes a risky fund more attractive, not "
              "less."),
            F("She moves to a fund with a higher expected return", "She can already get more return from the fund she has, by holding more of it. Is there a better way to "
              "pay for risk?"),
            F("She holds the same share of the same fund", "The share comes from maximising the utility. When the weights in the function change, the best share "
              "moves."),
        ],
        kort="<p><b>The same fund, but more of it.</b> The Sharpe ratio picks the fund. The new function puts more weight on return and less on risk, so the best share "
             "rises to 1.6/(2 × 0.3) = 2.667 times the old one.</p>",
        full="<p><b>Step 1: the fund.</b> The Sharpe ratio uses the expected return, the risk-free rate and the standard deviation. None of these has changed. She keeps the "
             "fund.</p>"
             "<p><b>Step 2: the share.</b> Maximise 1.6{r<sub>f</sub> + y[E(r<sub>P</sub>) − r<sub>f</sub>]} − 0.3Ay²σ<sub>P</sub>². The derivative is zero when "
             "1.6[E(r<sub>P</sub>) − r<sub>f</sub>] = 0.6Ayσ<sub>P</sub>². So y<sup>*</sup> = 1.6[E(r<sub>P</sub>) − r<sub>f</sub>]/(0.6Aσ<sub>P</sub>²).</p>"
             "<p><b>Step 3: compare.</b> The usual share is [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²). The new one is 1.6/0.6 = 2.667 times as large.</p>"
             "<p><b>Check.</b> Divide the new function by 1.6: E(r) − 0.1875Aσ². This is the usual function with a risk aversion of 0.375A. A less risk-averse "
             "investor holds more of the fund.</p>"
             "<p><b>Remember:</b> a new utility function moves you along the line. It does not move you to another line.</p>")


# ---------------------------------------------------------------------------
# STATISKE · hvorfor alle velger samme risikable fond
# ---------------------------------------------------------------------------
H_SAMME = hjelp3(
    "The question is about why investors with different tastes can agree on one risky fund.",
    "Every mix of a fund and the risk-free asset lies on the line E(r<sub>C</sub>) = r<sub>f</sub> + S<sub>P</sub>σ<sub>C</sub>. The slope S<sub>P</sub> is the Sharpe ratio. "
    "Not on the formula sheet.",
    "<p><b>Step 1: draw the picture.</b> Put risk on the horizontal axis and expected return on the vertical one. Each fund gives a line from the risk-free rate.</p>"
    "<p><b>Step 2: compare the lines at one level of risk.</b> Go straight up from any risk you like and see which line you meet last.</p>"
    "<p><b>Step 3: place the investors.</b> Careful ones stand far to the left and bold ones far to the right.</p>"
    "<p><b>Watch out:</b> a fund can be the best one on its own for you and still not be the best one to mix.</p>")

statisk("nytte-samme-s01", tema="nytte", type="begrep", hjelp=H_SAMME,
        q="<p>With a risk-free asset available, the fund with the steepest capital allocation line gives the highest utility to every risk-averse investor. Why?</p>",
        alternativer=[
            R("Its line offers the highest expected return at every level of risk"),
            F("It has the lowest risk, so the penalty is the smallest", "A steep line does not mean low risk. The fund itself can have a high "
              "standard deviation."),
            F("Its return is so high that the risk no longer matters", "The penalty always matters. It is the reason why investors choose different "
              "places on the line."),
            F("It also has the highest utility without the risk-free asset", "On its own, another fund can score higher for you. The claim is only about "
              "mixes."),
        ],
        kort="<p><b>More return at the same risk.</b> Whatever risk an investor wants, the steepest line gives the most expected return there. Same penalty, more return, "
             "higher utility.</p>",
        full="<p><b>The idea.</b> Utility has two parts. Expected return adds and risk subtracts. Hold the risk fixed. Then the penalty is the same and only the return "
             "counts.</p>"
             "<p><b>Step 1: pick a risk.</b> Say that you want a standard deviation of 12%. Every fund can be mixed with the risk-free asset until the risk is 12%.</p>"
             "<p><b>Step 2: compare.</b> The risk-free rate is 3%. A fund with a Sharpe ratio of 0.45 gives 3% + 0.45 × 12% = 8.4%. A fund with 0.3 gives 3% + 0.3 × 12% = "
             "6.6%.</p>"
             "<p><b>Step 3: use another risk.</b> At 4% the two give 4.8% and 4.2%. At 25% they give 14.25% and 10.5%. The first fund wins each time.</p>"
             "<p><b>Step 4: so A does not matter.</b> A decides which risk you want, but at that risk the answer is always the same fund.</p>"
             "<p><b>Remember:</b> the steepest line is above all the others everywhere except at the start.</p>")

statisk("nytte-samme-s02", tema="nytte", type="begrep", hjelp=H_SAMME,
        q="<p>Nora has A = 2 and Jonas has A = 7. Each of them combines the risk-free asset with the best of three risky funds. What separates their portfolios?</p>",
        alternativer=[
            R("Only how much each of them holds in the fund"),
            F("Only which of the three funds they hold", "Look at how the best partner for the risk-free asset is found. Does that number contain A?"),
            F("Both which fund they hold and how much of it", "One of these two decisions depends on taste. The other one does not."),
            F("The Sharpe ratio, which is lower for the careful one", "Work out the ratio for two different shares in the same fund. The share cancels."),
        ],
        kort="<p><b>Only the split.</b> Both hold the fund with the highest Sharpe ratio. Nora holds 7/2 = 3.5 times as large a share as Jonas, because y<sup>*</sup> is "
             "proportional to 1/A.</p>",
        full="<p><b>Same fund.</b> The best partner for the risk-free asset is the fund with the highest Sharpe ratio. The ratio is the same number for Nora and Jonas.</p>"
             "<p><b>Another share.</b> y<sup>*</sup> = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²). Only A differs between them.</p>"
             "<p><b>Example.</b> The fund has an expected return of 9% and a standard deviation of 20%. The risk-free rate is 2%. Nora: 0.07/(2 × 0.04) = 87.5%. Jonas: "
             "0.07/(7 × 0.04) = 25%.</p>"
             "<p><b>Check.</b> Nora's portfolio has a risk premium of 0.875 × 7% = 6.125% and a risk of 0.875 × 20% = 17.5%. That is a ratio of 0.35. Jonas has 1.75% and 5%, "
             "again 0.35.</p>"
             "<p><b>Why it is useful.</b> A bank can sell the same fund to all its customers. The adviser only has to find out how much each customer should hold.</p>"
             "<p><b>Remember:</b> one fund for all, but a personal amount.</p>")

statisk("nytte-samme-s03", tema="nytte", type="tolkning", hjelp=H_SAMME,
        q="<p>On its own, Furulund Income gives you a higher utility than Tindra Equity. But Tindra has the higher Sharpe ratio. When a risk-free asset is available, you should still "
          "choose Tindra. How can that be right?</p>",
        alternativer=[
            R("You can hold less of Tindra and keep the rest safe until the risk suits you"),
            F("The risk-free asset lowers the risk of Tindra, but it does nothing for Furulund", "It can be mixed with both funds. After mixing, compare them at the same risk."),
            F("One of the numbers must be wrong, since the two measures always agree", "They answer different questions. One compares whole funds, the other compares what you are "
              "paid for each unit of risk."),
            F("A risk-free asset makes you less risk-averse, so you accept more risk", "Your taste is the same as before. What is new is the set of choices you have."),
        ],
        kort="<p><b>Scale it down.</b> Tindra lost on its own because it had too much risk for you. With a risk-free asset you hold a smaller share, keep the better pay for risk and "
             "beat Furulund.</p>",
        full="<p><b>Two different questions.</b> The utility of a fund on its own assumes that all your money is in it. The Sharpe ratio asks how well the fund pays for each unit of "
             "risk.</p>"
             "<p><b>Example.</b> You have A = 5 and the risk-free rate is 2%. Furulund has 5% and a risk of 9%. Tindra has 13% and a risk of 28%.</p>"
             "<p><b>Step 1: on their own.</b> Furulund: 0.05 − 2.5 × 0.09² = 0.0298. Tindra: 0.13 − 2.5 × 0.28² = −0.0660. Furulund wins clearly.</p>"
             "<p><b>Step 2: pay for risk.</b> The Sharpe ratios are 3%/9% = 0.333 and 11%/28% = 0.393. Tindra wins.</p>"
             "<p><b>Step 3: mix Tindra.</b> Your best share is 0.11/(5 × 0.0784) = 28.06%. The utility is 0.02 + 0.393²/(2 × 5) = 0.0354. The best mix with Furulund gives 0.02 + "
             "0.333²/(2 × 5) = 0.0311.</p>"
             "<p><b>Remember:</b> too much risk is easy to fix with a risk-free asset. Poor pay for risk is not.</p>")

statisk("nytte-samme-s04", tema="nytte", type="tolkning", hjelp=H_SAMME,
        q="<p>Sander keeps 40% of his money in a fund and the rest in the risk-free asset. Hedda holds 130% in the same fund with a loan at the risk-free rate. Compare the Sharpe ratios of "
          "their whole portfolios.</p>",
        alternativer=[
            R("They are equal, because the share scales the premium and the risk alike"),
            F("Hedda's is higher, because she can expect a higher return than Sander can", "She can expect more, but she also takes more risk. The ratio compares the two."),
            F("Sander's is higher, because most of his money has no risk at all", "He has less risk, but also a smaller premium. The ratio compares the two."),
            F("Hedda's is lower, because the interest on the loan eats up her return", "The interest is already counted when you subtract the risk-free rate. Write out the premium of her "
              "portfolio."),
        ],
        kort="<p><b>They are equal.</b> The premium is y[E(r<sub>P</sub>) − r<sub>f</sub>] and the risk is yσ<sub>P</sub>. In the ratio y cancels, both below and above 100%.</p>",
        full="<p><b>Step 1: the general rule.</b> For any share y the premium of the portfolio is y times the premium of the fund. The risk is y times the risk of the fund. Divide the "
             "two and y is gone.</p>"
             "<p><b>Step 2: with numbers.</b> The fund has an expected return of 11% and a risk of 20%. The risk-free rate is 3%. The ratio of the fund is 8%/20% = 0.4.</p>"
             "<ul><li>Sander: E(r<sub>C</sub>) = 3% + 0.4 × 8% = 6.2% and σ<sub>C</sub> = 8%. The ratio is 3.2%/8% = 0.4.</li>"
             "<li>Hedda: E(r<sub>C</sub>) = 3% + 1.3 × 8% = 13.4% and σ<sub>C</sub> = 26%. The ratio is 10.4%/26% = 0.4.</li></ul>"
             "<p><b>Step 3: the picture.</b> Both stand on the same line, Sander to the left of the fund and Hedda to the right. The Sharpe ratio is the slope, so it is the same.</p>"
             "<p><b>What breaks the rule?</b> A borrowing rate above the risk-free rate. Then the line is flatter to the right of the fund.</p>"
             "<p><b>Remember:</b> you cannot raise the Sharpe ratio by borrowing or saving.</p>")

statisk("nytte-samme-s05", tema="nytte", type="begrep", hjelp=H_SAMME,
        q="<p>There is no risk-free asset and all the money must go into one fund. Lyngmo has both a higher expected return and a lower standard deviation than Nordlei. Which investors with "
          "U = E(r) − ½Aσ² and A above zero prefer Nordlei?</p>",
        alternativer=[
            R("None of them, whatever their A is"),
            F("Those with a very high A", "A high A makes low risk more important. Which of the two funds has the lower risk?"),
            F("Those with an A close to zero", "With an A close to zero the expected return decides. Which of the two funds has the higher one?"),
            F("It cannot be said without the numbers", "You know the sign of both differences. Put them into the utility function and see which way each one pulls."),
        ],
        kort="<p><b>None.</b> Lyngmo has more of what they like and less of what they dislike. Its utility is higher for every positive A.</p>",
        full="<p><b>Look at the utility.</b> U = E(r) − ½Aσ². The first part is higher for Lyngmo. The penalty is lower for Lyngmo, whatever positive number A is. Both parts point the same "
             "way.</p>"
             "<p><b>When does A matter, then?</b> Only when the funds pull in different directions: one has more return and the other has less risk. Then a careful and a bold investor can "
             "disagree.</p>"
             "<p><b>Example.</b> Lyngmo has 10% and a risk of 15%. Nordlei has 8% and a risk of 21%. With A = 1 the utilities are 0.0888 and 0.0580. With A = 8 they are 0.0100 and −0.0964. "
             "Lyngmo wins both times.</p>"
             "<p><b>On the exam:</b> look for such a fund before you calculate. If one fund is worse on both counts, it can never be ranked first by a risk-averse investor.</p>"
             "<p><b>Remember:</b> higher return and lower risk beats the other fund for everyone.</p>")


# ---------------------------------------------------------------------------
# STATISKE · hva A måler og hvordan nytten leses
# ---------------------------------------------------------------------------
H_HVAA = hjelp3(
    "The question is about what the numbers in the utility function mean in words.",
    "U = E(r) − ½Aσ². A is the risk aversion. The term ½Aσ² is a deduction for risk. U is measured in the same unit as a return.",
    "<p><b>Step 1: split the function in two.</b> The first part is what you expect to earn. The second part is what you take off because the return is uncertain.</p>"
    "<p><b>Step 2: think of an asset without risk.</b> Its variance is zero, so nothing is taken off. Its utility is simply its return.</p>"
    "<p><b>Step 3: compare.</b> A risky fund and a safe asset with the same utility are equally good for the investor.</p>"
    "<p><b>Watch out:</b> the score assumes that all the money is in the fund. A small share in it is another portfolio with another score.</p>")

statisk("nytte-hvaa-s01", tema="nytte", type="begrep", hjelp=H_HVAA,
        q="<p>Nora has U = E(r) − ½Aσ² with A = 6. Elias has the same function with A = 2. What is the difference between them?</p>",
        alternativer=[
            R("Nora wants three times as much extra return for the same extra variance"),
            F("Nora has three times as much risk in her portfolio as Elias has in his", "A high A means that risk weighs heavily. Would she then hold more of it or less?"),
            F("Nora expects only a third of the return that Elias expects on the same fund", "A describes taste, not beliefs. The two can agree completely on what the fund will "
              "earn."),
            F("Nora buys a risky fund only when it pays three times the risk-free rate", "There is no such limit. She holds at least a little of any fund with a premium above zero."),
        ],
        kort="<p><b>A is the price of risk for the investor.</b> One more unit of variance costs ½A in utility. For Nora that is 3 and for Elias 1, so she demands three times as "
             "much.</p>",
        full="<p><b>What A measures.</b> In U = E(r) − ½Aσ² the variance is taken off with the weight ½A. That weight tells how much extra expected return the investor demands before "
             "one more unit of variance is worth it.</p>"
             "<p><b>Step 1: put a number on it.</b> A fund goes from a variance of 0.02 to 0.03. Elias needs ½ × 2 × 0.01 = 1% more in expected return to be as happy as before. Nora needs "
             "½ × 6 × 0.01 = 3%.</p>"
             "<p><b>Step 2: what follows?</b> If both can mix the same fund with a risk-free asset, the best share is [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²). Nora holds a third "
             "of what Elias holds.</p>"
             "<p><b>Step 3: what does not follow?</b> Nora is not more pessimistic. She does not refuse risk. She holds a little of every fund that is expected to beat the risk-free "
             "rate.</p>"
             "<p><b>Remember:</b> A is how much extra return you demand per unit of variance. High A, small share.</p>")

statisk("nytte-hvaa-s02", tema="nytte", type="tolkning", hjelp=H_HVAA,
        q="<p>For you, a risky fund has a utility of 0.041 with U = E(r) − ½Aσ². How can you read this number?</p>",
        alternativer=[
            R("A safe 4.1% would be just as good for you as the whole fund"),
            F("You can expect the fund to give you a return of 4.1% next year", "The expected return is higher than the score. Something has been taken off for risk."),
            F("The fund is expected to beat the risk-free rate by 4.1% next year", "The risk-free rate is not in the calculation. It is something you compare the score with "
              "afterwards."),
            F("You should put 4.1% of your money in the fund to be as well off as possible", "How much to hold is another question, with y as the answer. The score is measured as a "
              "return."),
        ],
        kort="<p><b>It is a safe return.</b> An asset without risk has no penalty, so its utility is its return. A safe 4.1% also has a utility of 0.041. The two are equally good for "
             "you.</p>",
        full="<p><b>The certainty equivalent.</b> The utility score has a practical meaning. It is the safe rate that makes you just as happy as the risky fund. This rate is called the "
             "certainty equivalent.</p>"
             "<p><b>Step 1: a safe asset.</b> Its variance is 0. Then U = E(r) − 0, so the utility is the rate itself.</p>"
             "<p><b>Step 2: a risky fund.</b> Say that it has an expected return of 9% and a standard deviation of 14%. With A = 5 the utility is 0.09 − 2.5 × 0.0196 = 0.0410. You give up "
             "4.9% of expected return because of the risk.</p>"
             "<p><b>Step 3: use it.</b> A bank that offers you 3% is worse than putting everything in the fund. A bank that offers 5% is better.</p>"
             "<p><b>Watch out:</b> another investor gets another score for the same fund. The certainty equivalent is personal.</p>"
             "<p><b>Remember:</b> read the utility as a safe rate.</p>")

statisk("nytte-hvaa-s03", tema="nytte", type="tolkning", hjelp=H_HVAA,
        q="<p>A fund has an expected return of 9%, but for you its utility is only 0.018. The bank pays 3% without risk. What does this tell you?</p>",
        alternativer=[
            R("All your money in the bank beats all of it in the fund, but a mix can beat both"),
            F("The fund is a bad investment for you, so you should not hold any of it", "The score is for all your money in the fund. With a small share the risk is small, "
              "because the variance falls with the square of the share."),
            F("The utility must be wrong, since the fund earns more than the bank", "It does earn more on average. The score has a deduction for risk, which is large here."),
            F("The fund is good for you, so you should borrow to hold more of it", "With 100% the penalty for risk already eats up the whole premium. More of the fund makes "
              "that worse."),
        ],
        kort="<p><b>Not everything, but something.</b> 100% in the fund is like a safe 1.8%, less than the bank pays. But the fund has a premium above zero, so a small share raises your "
             "utility.</p>",
        full="<p><b>What the score covers.</b> 0.018 is the utility of having <i>all</i> your money in the fund. It says nothing about smaller shares.</p>"
             "<p><b>Step 1: compare the two ends.</b> 0% in the fund gives a utility of 0.03. 100% gives 0.018. Between these two you prefer the bank.</p>"
             "<p><b>Step 2: look in between.</b> The deduction for risk at 100% is 9% − 1.8% = 7.2%. At a share of 40% the variance is only 0.4² = 0.16 of that, so the deduction is 1.152%. The "
             "expected return is 3% + 0.4 × 6% = 5.4%. The utility is 5.4% − 1.152% = 4.248%, better than both ends.</p>"
             "<p><b>Step 3: why it always works.</b> The first krone in the fund adds a premium and almost no risk. So as long as the fund is expected to beat the bank, you hold a little of "
             "it.</p>"
             "<p><b>Remember:</b> a utility below the risk-free rate means less than half of your money in the fund, not zero.</p>")

statisk("nytte-hvaa-s04", tema="nytte", type="begrep", hjelp=H_HVAA,
        q="<p>An investor has U = E(r) − ½Aσ² with A = 0. How does she choose between funds?</p>",
        alternativer=[
            R("She takes the highest expected return and ignores the risk"),
            F("She takes the lowest risk and ignores the expected return", "That is what a very high A leads to. Put A = 0 into the function and see which part disappears."),
            F("She takes the highest risk, because she likes uncertainty", "Someone who likes uncertainty has an A below zero. With exactly zero the variance has no effect at all."),
            F("She keeps everything in the bank, because she takes no chances", "Zero is not her appetite for risk. It is the weight she puts on it."),
        ],
        kort="<p><b>Only the expected return counts.</b> With A = 0 the deduction for risk is gone and U = E(r). Such an investor is called risk neutral.</p>",
        full="<p><b>Read the function.</b> With A = 0 the term ½Aσ² is zero for every fund. What is left is U = E(r).</p>"
             "<p><b>Three kinds of investors.</b></p><ul><li>A above zero: risk-averse. Risk is taken off, so she must be paid to bear it. This is what the course assumes.</li>"
             "<li>A equal to zero: risk neutral. A safe 6% and a wild fund with an expected return of 6% are equally good.</li>"
             "<li>A below zero: she likes risk and pays to get it.</li></ul>"
             "<p><b>What would she do with a risk-free asset?</b> The best share is the premium divided by A times the variance. When A goes to zero, the share grows without limit. She would "
             "borrow as much as anyone let her to buy the fund.</p>"
             "<p>That is not how people behave, which is why A is above zero in the exam questions.</p>"
             "<p><b>Remember:</b> A is the weight on risk. Zero weight means that risk is ignored, not that it is avoided.</p>")


# ---------------------------------------------------------------------------
# STATISKE · hvorfor en investor av og til låner
# ---------------------------------------------------------------------------
H_LAANE = hjelp3(
    "The question is about investors who want more than their own money in the risky fund.",
    "The best share is y = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) for U = E(r) − ½Aσ². The share in the risk-free asset is 1 − y. A negative share is a loan.",
    "<p><b>Step 1: where does the money come from?</b> The shares in the fund and in the risk-free asset must add up to what the investor owns.</p>"
    "<p><b>Step 2: what pulls towards more?</b> The premium of the fund over the interest on the loan.</p>"
    "<p><b>Step 3: what holds back?</b> The risk aversion and the variance. The cost of risk grows for each krone that is added.</p>"
    "<p><b>Watch out:</b> interest and premium belong together. When the interest changes and the fund does not, the premium changes too.</p>")

statisk("nytte-laane-s01", tema="nytte", type="tolkning", hjelp=H_LAANE,
        q="<p>Ingrid finds that her best share in the risky fund is y<sup>*</sup> = 140%. What does she do in practice?</p>",
        alternativer=[
            R("She borrows 40% of what she owns and puts it in the fund with her own money"),
            F("She borrows 140% of what she owns and puts the whole loan in the fund", "The share is the whole amount in the fund. Her own money covers the first 100% of it."),
            F("She puts 100% of what she owns in the fund and saves another 40% in the bank", "That adds up to more than she owns. What must the position in the bank be for the sum to be "
              "100%?"),
            F("She puts 100% of what she owns in the fund, since more than that is impossible", "It is possible when she can borrow. Then she can buy for more than her own money."),
        ],
        kort="<p><b>She borrows.</b> With 140% in the fund the position in the risk-free asset is 100% − 140% = −40%. A negative position is a loan of 40% of what she owns.</p>",
        full="<p><b>What y means.</b> y is the amount in the fund measured against her own money. The rest, 1 − y, is in the risk-free asset. The two always add up to 100%.</p>"
             "<p><b>Step 1: the risk-free position.</b> 1 − 1.4 = −0.4. She does not lend to the bank. She borrows from it.</p>"
             "<p><b>Step 2: in money.</b> If she owns NOK 500&nbsp;000, she borrows 0.4 × 500&nbsp;000 = NOK 200&nbsp;000. In all NOK 700&nbsp;000 goes into the fund.</p>"
             "<p><b>Step 3: what it does.</b> If the fund earns 10% and the loan costs 3%, her return is 1.4 × 10% − 0.4 × 3% = 12.8%. If the fund falls by 10%, it is 1.4 × (−10%) − 0.4 × 3% = "
             "−15.2%. Gains and losses are both larger than in the fund.</p>"
             "<p><b>On the exam:</b> write the loan as an amount or as a share of own money. Mention that she must be able to borrow at the risk-free rate.</p>"
             "<p><b>Remember:</b> above 100%, the part on top is the loan.</p>")

statisk("nytte-laane-s02", tema="nytte", type="begrep", hjelp=H_LAANE,
        q="<p>An investor with U = E(r) − ½Aσ² can lend and borrow at the risk-free rate. When does she want to borrow to hold more of the risky fund?</p>",
        alternativer=[
            R("When the premium of the fund is above A times the variance of the fund"),
            F("When the premium of the fund is above the risk-free rate", "The size of the premium must be compared with what the risk costs her. The rate is already taken out of the premium."),
            F("When the utility of the fund is above the risk-free rate", "Then 100% in the fund beats 0%. That is already the case when the best share is above one half, so it does not take a "
              "loan."),
            F("When the Sharpe ratio of the fund is above her A", "The ratio over A is the risk she wants in her portfolio. It must be compared with the risk of the fund."),
        ],
        kort="<p><b>When y<sup>*</sup> is above 1.</b> [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²) is larger than 1 exactly when the premium is larger than Aσ<sub>P</sub>².</p>",
        full="<p><b>Think of the last krone.</b> With all her own money in the fund, should she borrow one more krone? It earns the premium of the fund, since the loan costs the risk-free rate. It "
             "also adds risk. At 100% the price of that risk is Aσ<sub>P</sub>².</p>"
             "<p><b>Step 1: the rule.</b> If the premium is larger than Aσ<sub>P</sub>², the krone is worth it and she borrows. If it is smaller, she keeps some money safe.</p>"
             "<p><b>Step 2: an example.</b> The fund has a premium of 8% and a standard deviation of 20%, so the variance is 0.04. With A = 1.5 the price is 1.5 × 0.04 = 6%. She borrows: y<sup>*</sup> = "
             "0.08/0.06 = 133.33%. With A = 3 the price is 12%. She does not: y<sup>*</sup> = 0.08/0.12 = 66.67%.</p>"
             "<p><b>Step 3: three reasons to borrow.</b> A high premium, a low variance or a low risk aversion. Each of them makes y<sup>*</sup> larger.</p>"
             "<p><b>Remember:</b> borrow when the fund pays more than the risk costs at 100%.</p>")

statisk("nytte-laane-s03", tema="nytte", type="tolkning", hjelp=H_LAANE,
        q="<p>An investor has all his money in a risky fund. Now he borrows at the risk-free rate and buys more of it. The fund is expected to earn more than the loan costs. What happens to his "
          "portfolio?</p>",
        alternativer=[
            R("More expected return and more risk, but the Sharpe ratio is the same as before"),
            F("More expected return and more risk, with a higher Sharpe ratio than before", "Both the premium and the risk grow with the share. By how much does each of them grow?"),
            F("More expected return with unchanged risk, since the loan itself is risk-free", "The loan has no risk, but the extra money it buys moves with the fund."),
            F("More risk with unchanged expected return, since the loan must be paid back", "The bank gets the interest. The rest of what the extra money earns is his."),
        ],
        kort="<p><b>More of both, same ratio.</b> The premium and the risk are multiplied by the same number, so he moves to the right on the same line.</p>",
        full="<p><b>What a loan does.</b> He gets more money at work in the fund. Everything the fund does then hits him harder, in good years and in bad ones.</p>"
             "<p><b>Step 1: before the loan.</b> The fund has an expected return of 10% and a risk of 18%. The risk-free rate is 4%. The Sharpe ratio is 6%/18% = 0.333.</p>"
             "<p><b>Step 2: after a loan of 50% of what he owns.</b> The expected return is 4% + 1.5 × 6% = 13%. The risk is 1.5 × 18% = 27%. The ratio is 9%/27% = 0.333.</p>"
             "<p><b>Step 3: is it a good idea?</b> That depends on his A. A loan is neither better nor worse in itself. It is a place on the line with more risk.</p>"
             "<p><b>What if the loan is more expensive?</b> At 6% the expected return is 1.5 × 10% − 0.5 × 6% = 12%. Now the ratio is (12% − 4%)/27% = 0.296. An expensive loan lowers the pay for "
             "risk.</p>"
             "<p><b>Remember:</b> a loan at the risk-free rate buys more return with more risk, at the old price.</p>")

statisk("nytte-laane-s04", tema="nytte", type="begrep", hjelp=H_LAANE,
        q="<p>Loans cost more than savings pay. A whole group of investors with <i>different</i> risk aversion then ends up with exactly 100% in the risky fund. Why?</p>",
        alternativer=[
            R("Saving pays too little for them and a loan costs too much"),
            F("The Sharpe ratio is highest when exactly 100% is in the fund", "From 0% to 100% the ratio is the same all the way. So it cannot be the reason to stop there."),
            F("Their best share is exactly 100% with both of the two rates", "Work it out for one of them. With the lending rate the share is above 100%, with the borrowing rate it is below."),
            F("They are so careful that they never want to owe the bank money", "The careful ones are found below 100%. These investors would borrow if the loan were as cheap as the savings."),
        ],
        kort="<p><b>Neither rate is good enough.</b> With the low rate they would want more than 100%, but then they need a loan. With the high rate they would want less, but then there is no loan. So "
             "they stop in between.</p>",
        full="<p><b>The line has a kink.</b> Below 100% it is steep, because the money outside the fund earns the lending rate. Above 100% it is flatter, because the loan costs the borrowing "
             "rate.</p>"
             "<p><b>Step 1: an example.</b> The fund has an expected return of 11% and a standard deviation of 20%. Savings pay 2% and loans cost 5%. Take A = 2, so Aσ² is 8%.</p>"
             "<p><b>Step 2: should she save?</b> The last krone in the fund earns 9% more than the bank pays. The risk costs 8%. She keeps it in the fund.</p>"
             "<p><b>Step 3: should she borrow?</b> A borrowed krone earns 6% more than the loan costs. The risk costs 8%. She does not borrow.</p>"
             "<p><b>Step 4: how large is the group?</b> The same holds for every A between 6%/0.04 = 1.5 and 9%/0.04 = 2.25.</p>"
             "<p><b>On the exam:</b> test the lending rate first. If the share is above 100%, test the borrowing rate. If that share is below 100%, the answer is 100%.</p>"
             "<p><b>Remember:</b> two rates give three groups: savers, borrowers and those who stay at the fund.</p>")

statisk("nytte-laane-s05", tema="nytte", type="tolkning", hjelp=H_LAANE,
        q="<p>Oskar has borrowed at the risk-free rate to hold 130% in a fund. This was his best choice. Then the risk-free rate rises by one percentage point. The expected return and the risk of the fund "
          "are the same as before. What should he do?</p>",
        alternativer=[
            R("Sell a part of the fund and use the money to pay down the loan"),
            F("Borrow more, so that the extra return covers the higher interest", "More of the fund adds more risk, while each borrowed krone now earns less than before."),
            F("Nothing, since the fund itself is as good as it was before", "The fund is the same, but its premium over the risk-free rate is not."),
            F("Sell the whole fund and move the money to the bank", "The fund is still expected to earn more than the bank pays. Then some of it belongs in the portfolio."),
        ],
        kort="<p><b>Hold less.</b> The premium E(r<sub>P</sub>) − r<sub>f</sub> falls when r<sub>f</sub> rises. The top of the formula for y<sup>*</sup> gets smaller, so the best share goes "
             "down.</p>",
        full="<p><b>Two things happen when the rate rises.</b> The loan becomes more expensive and safe money pays more. Both make the fund less attractive compared with the bank.</p>"
             "<p><b>Step 1: in the formula.</b> y<sup>*</sup> = [E(r<sub>P</sub>) − r<sub>f</sub>]/(Aσ<sub>P</sub>²). Only r<sub>f</sub> changes. A higher rate gives a smaller premium and a smaller "
             "share.</p>"
             "<p><b>Step 2: an example.</b> Say that the fund has an expected return of 9.8% and a standard deviation of 20%. With A = 1.5 and a rate of 2% the share was 0.078/0.06 = 130%. At 3% it "
             "is 0.068/0.06 = 113.33%.</p>"
             "<p><b>Step 3: in practice.</b> He sells fund shares for 16.67% of what he owns and pays down the loan. He still borrows a little.</p>"
             "<p><b>Check.</b> The Sharpe ratio falls from 0.39 to 0.34. The pay for risk is lower, so he takes less of it: 0.34/1.5 = 22.67% instead of 26%.</p>"
             "<p><b>Remember:</b> a higher risk-free rate means a smaller share in the fund, if everything else is the same.</p>")
