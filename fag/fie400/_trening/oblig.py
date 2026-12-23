# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «oblig» (prefiks oblig-): sertifikater, nullkuponger, kupongobligasjoner,
   effektiv rente, replikering og arbitrasje. Kontrakten er docs/fie400-forfatterspek.md § 7.

   Familier (regnespørsmål med tallsvar)
     oblig-bill        sertifikat: rente i kroner, enkel årsrente eller effektiv årsrente
     oblig-null        nullkupong: pris, rente og diskonteringsfaktor
     oblig-kupong      kupongobligasjon priset fra nullkupongrentene eller nullkupongprisene
     oblig-prisytm     pris fra effektiv rente, med formelen på arket
     oblig-ytm         effektiv rente på to år, andregradslikningen
     oblig-clean       clean price, påløpt rente og det kjøperen betaler
     oblig-antall      antall av hver nullkupong i replikaen
     oblig-arbitrasje  gevinsten i dag når replikaen har en annen pris enn obligasjonen
     oblig-boot        nullkupongrenten som ligger gjemt i en kupongobligasjon
     oblig-pari        kupongrenten som gir pari kurs
     oblig-konkurs     obligasjon med konkursrisiko: pris, lovet rente og forventet avkastning
     oblig-repo        gjenkjøpsavtale: hva lånet koster (høsteksamen)
   Familie med tekstsvar
     oblig-handel      hvilke handler som låser inn gevinsten

   Statiske grupper: oblig-motsatt, oblig-premium, oblig-risikofri, oblig-avkastning.

   Konvensjoner (kart/pensum-renter.md): årlig rente og årlig kupong, neste kupong om nøyaktig ett
   år når dager ikke er oppgitt, enkel rente og 365 dager på sertifikater, pålydende 100 eller
   1 000, short tillatt og gratis, brøkdeler av obligasjoner tillatt. Fasiten er uavrundet.
"""
from trening_lib import *  # noqa: F401,F403

KJERNE = {"oblig-null", "oblig-kupong", "oblig-ytm", "oblig-arbitrasje", "oblig-handel"}
TOPP = {"oblig-arbitrasje", "oblig-ytm"}
NAVN = {
    "oblig-motsatt": "Why price and yield move in opposite directions",
    "oblig-premium": "Premium, discount and the pull to par",
    "oblig-risikofri": "Why the replication trade is riskless",
    "oblig-avkastning": "Yield to maturity against the return you earn",
}

ORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
ROT = {2: "square", 3: "cube", 4: "fourth", 5: "fifth", 6: "sixth"}
SKALA = dict(skala=100, enhet="%", rel=0.002, abs=0.051)     # rentesvar: brøk i koden, prosent i feltet


# ---------------------------------------------------------------- hjelpere
def _ord(n):
    return ORD.get(n, str(n))


def _år(n):
    """1 → «one year», 3 → «three years»."""
    return f"{_ord(n)} year" + ("" if n == 1 else "s")


def _pct(x, d=3):
    """Brøk til prosent uten flyttallsstøy: 0.015861 → «1.586%»."""
    return tall(round(x * 100, 9), d) + "%"


def _ep(x, mind=0, maxd=4):
    """Brøk til prosent i korteste eksakte form: 0.05 → «5%», 0.018 → «1.8%» (mind=1: «5.0%»)."""
    for d in range(mind, maxd + 1):
        if abs(rund(x * 100, d) - x * 100) < 1e-7:
            return _pct(x, d)
    return _pct(x, maxd)


def _et(x, mind=0, maxd=6):
    """Tall i korteste eksakte form: 0.6 → «0.6», 11.0 → «11»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _nok(x, d=3):
    return penger(x, d, "NOK")


def _df(y, t):
    return (1 + y) ** -t


def _kurve(r, n, lav=10, hoy=34, steg=(2, 3, 4, 5, 6)):
    """Stigende nullkupongrenter for år 1 til n i tideler av en prosent: [0.012, 0.016, 0.019]."""
    y = [r.randrange(lav, hoy + 1)]
    while len(y) < n:
        y.append(y[-1] + r.choice(steg))
    return [v / 1000 for v in y]


def _nullpriser(y, FV=100, d=2):
    """Nullkupongprisene slik de står på skjermen: avrundet til d desimaler."""
    return [rund(FV * _df(v, t), d) for t, v in enumerate(y, 1)]


def _tab(hode, rader):
    """Liten tabell: første kolonne er navnet, resten er tall."""
    def rad(celler, tagg):
        ut = "".join(f'<{tagg}{" class=" + chr(34) + "n" + chr(34) if i else ""}>{c}</{tagg}>' for i, c in enumerate(celler))
        return f"<tr>{ut}</tr>"
    return ('<table class="data"><thead>' + rad(hode, "th") + "</thead><tbody>"
            + "".join(rad(x, "td") for x in rader) + "</tbody></table>")


def _løpetabell(navn, verdier):
    """Pris eller rente for hver løpetid fra år 1. Fra fire løpetider står årene nedover: da får
       tallene plass på telefonen uten at tabellen må dras. Der er tallene venstrestilt, ellers
       havner de langt fra overskriften på en bred skjerm."""
    år = [f"{t} year" + ("" if t == 1 else "s") for t in range(1, len(verdier) + 1)]
    if len(verdier) <= 3:
        return _tab(["Maturity"] + år, [[navn] + verdier])
    return (f'<table class="data"><thead><tr><th>Maturity</th><th>{navn}</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{a}</td><td>{v}</td></tr>" for a, v in zip(år, verdier)) + "</tbody></table>")


def _ledd(kontant, y):
    """«5/1.012 + 105/1.018²» for kontantstrømmene i år 1 til n."""
    ut = []
    for t, (c, v) in enumerate(zip(kontant, y), 1):
        ut.append(f"{_et(c)}/{_et(1 + v, 3)}" + (f"<sup>{t}</sup>" if t > 1 else ""))
    return " + ".join(ut)


def _summer(verdier, d=3):
    """Leddene avrundet til d desimaler og summen av de avrundede leddene."""
    a = [rund(v, d) for v in verdier]
    return " + ".join(tall(v, d) for v in a), rund(sum(a), d)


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


def _entydig(svar, kand, rel=0.002, abs_=0.0):
    """En feilmetode som havner innenfor toleransen, ville blitt godtatt som riktig svar. Trekk på nytt da."""
    if any(v is not None and abs(v - svar) <= max(rel * abs(svar), abs_) for v, _ in kand):
        raise Avvis("en feilmetode gir samme svar som fasiten")


def _alt(svar, feller, vis):
    if vis(svar * (1 + 1e-9)) != vis(svar * (1 - 1e-9)):
        raise Avvis("svaret ligger midt mellom to avrundinger")
    return [R(vis(svar), svar)] + [F(vis(v), t, v) for v, t in feller]


def _stem(regnet, vist, d=3):
    """Leseren skal kunne regne etter: regnestykket med de tallene som vises, må gi det tallet som
       vises. Ellers trekkes nye tall."""
    if rund(regnet, d) != rund(vist, d):
        raise Avvis("tallene som vises, gir et annet siste siffer enn fasiten")


def _sats(c):
    """«an 8%», «a 5%»."""
    return ("an " if _ep(c)[0] == "8" else "a ") + _ep(c)


# Så mange tall kastes før formen velges. Tallene er valgt slik at formene fordeler seg på
# variantene omtrent som i listen til _former.
KAST = {
    "oblig-bill": 191, "oblig-null": 143, "oblig-kupong": 93, "oblig-prisytm": 17, "oblig-ytm": 249,
    "oblig-clean": 95, "oblig-antall": 23, "oblig-arbitrasje": 131, "oblig-handel": 335, "oblig-boot": 5,
    "oblig-pari": 170, "oblig-konkurs": 31, "oblig-repo": 42,
}


def _former(fam, former):
    """Velger formen først og trekker tall til de er gode. Da blir ikke formene som oftest gir
       Avvis, borte. Samme form flere ganger i listen gir den større vekt."""
    def dek(lag):
        def fn(r):
            for _ in range(KAST.get(fam, 0)):
                r.random()
            form = r.choice(former)
            for _ in range(200):
                try:
                    return lag(r, form)
                except Avvis:
                    continue
            raise Avvis(f"fant ingen gode tall for formen {form}")
        return fn
    return dek


def _bland(r, fast, rest):
    """Fellene i fast først, så resten i tilfeldig rekkefølge. Da varierer fellene mellom variantene."""
    rest = list(rest)
    r.shuffle(rest)
    return list(fast) + rest


# ---------------------------------------------------------------------------
# oblig-bill · Sertifikat: rente i kroner, enkel rente, effektiv rente
# ---------------------------------------------------------------------------
HVA_BILL = ("<p><b>What a bill is.</b> A bill is a loan for less than a year. It pays no coupon. You pay less than the "
            "face value today and get the face value at maturity, so the difference is your interest. The market "
            "quotes it as a <i>simple</i> annual rate: the return for the period, scaled up to a year without "
            "interest on interest.</p>")


def _tid(r):
    """Restløpetid for et sertifikat med ett års opprinnelig løpetid: (andel av året, tekst, tekst for tiden
       som er gått, brøken i regnestykket)."""
    if r.random() < 0.65:
        d = r.choice([60, 73, 75, 90, 100, 120, 135, 150, 165, 200, 215, 240, 270])
        return d / 365, f"{d} days", f"{365 - d} days", f"{d}/365", tall(d / 365, 4)
    t = r.choice([0.2, 0.25, 0.3, 0.4, 0.6, 0.7, 0.75])
    return t, f"{_et(t)} years", f"{_et(1 - t)} years", _et(t), _et(t)


@familie("oblig-bill", tema="oblig", antall=9, tittel="Short bill: price, simple rate and effective rate",
         hjelp=hjelp3(
             "A bill is a loan for less than a year with one payment at the end. You move between its price, its "
             "simple annual rate and its effective annual rate.",
             "Simple rate r: P<sub>0</sub> = FV/(1 + r × d/365), so r = (FV − P<sub>0</sub>)/P<sub>0</sub> × 365/d. "
             "Not on the formula sheet. Effective rate, on the sheet: EAR = (1 + r(T))<sup>1/T</sup> − 1, where r(T) is "
             "the return for the period and T is the time left in years.",
             "<p><b>Step 1: the time left.</b> Count from today to maturity and write it as a fraction of a year. The "
             "time that has already passed does not matter.</p>"
             "<p><b>Step 2: the return for the period.</b> The gain divided by the price you pay. With a quoted simple "
             "rate, multiply the rate by the fraction of the year.</p>"
             "<p><b>Step 3: to a year or to a price.</b> A simple rate is scaled: divide by the fraction. An effective "
             "rate is compounded: raise one plus the return to one over the fraction. A price is the face value "
             "divided by one plus the return.</p>"
             "<p><b>Watch out:</b> the base is the price you pay, never the face value.</p>"))
@_former("oblig-bill", ["kroner", "kroner", "enkel", "enkel", "effektiv"])
def _(r, form):
    t, igjen, brukt, brøk, bdes = _tid(r)
    rr = r.randrange(36, 69) / 1000
    if form == "kroner":
        FV = r.choice([2, 3, 4, 5, 8, 10, 20]) * 1_000_000
        hvem = r.choice(["A shipping company", "A property company", "A university foundation", "A software company",
                         "A fishing company"])
        P = FV / (1 + rr * t)
        svar = FV - P
        P0 = rund(P)
        kand = _bland(r, [
            (FV * rr * t, "The rate is applied to the face value. The investor only puts in the price, so the price "
                          "is the base of the rate.")], [
            (FV - FV / (1 + rr), f"This is interest for a whole year. The bill has {igjen} left, so scale the annual "
                                 "rate down first."),
            (FV - FV / (1 + rr * (1 - t)), f"This uses the {brukt} that have already passed. You earn interest from "
                                           "today to maturity."),
            (FV - FV / (1 + rr) ** t, "The rate is compounded with the fraction of the year as an exponent. A bill is "
                                      "quoted with a simple rate, which is multiplied by the fraction."),
        ])
        feller = _velg(svar, kand)
        q = (f"<p>{hvem} has spare cash and buys government bills with a total face value of {_nok(FV, 0)}. The bills "
             f"were issued with one year to maturity and {igjen} are left. The simple annual rate is {_ep(rr, 1)}"
             f"{', with 365 days in a year' if 'days' in igjen else ''}.</p>"
             f"<p>How much interest does it earn by holding the bills to maturity?</p>")
        kort = (f"<p><b>{_nok(svar, 0)}.</b> Price = {tall(FV)}/(1 + {_ep(rr, 1)} × {brøk}) = {tall(P0)}. The interest "
                f"is the face value minus the price.</p>")
        full = (HVA_BILL
                + f"<p><b>Step 1: the time left.</b> {igjen[0].upper() + igjen[1:]} are left, so the fraction of the year "
                  f"is {bdes}. The {brukt} that have passed belong to the previous owner.</p>"
                  f"<p><b>Step 2: the price.</b> P<sub>0</sub> = FV/(1 + r × fraction) = {tall(FV)}/(1 + {_ep(rr, 1)} × "
                  f"{brøk}) = {_nok(P0, 0)}. This formula is not on the formula sheet.</p>"
                  f"<p><b>Step 3: the interest.</b> {tall(FV)} − {tall(P0)} = <b>{_nok(FV - P0, 0)}</b>.</p>"
                  f"<p><b>Check.</b> Interest over price is {_pct((FV - P0) / P0)} for the period. Divided by {bdes} it is "
                  f"{_ep(rr, 1)} per year again. The check only repeats the quote backwards, so it catches arithmetic "
                  f"slips.</p>"
                  "<p><b>Remember:</b> scale the simple rate to the time left, then divide the face value by one plus "
                  "the result.</p>")
        return sporsmal(q, _alt(svar, feller, lambda v: _nok(v, 0)), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    FV = r.choice([100, 100, 1000])
    dp = 2
    P = rund(FV / (1 + rr * t), 2 if FV == 100 else 1)
    per = FV / P - 1                                       # avkastning i perioden
    enkel, eff = per / t, (FV / P) ** (1 / t) - 1
    hvem = r.choice(["A one-year government bill", "A one-year treasury bill", "A one-year bill from a municipality"])
    q0 = (f"<p>{hvem} has {igjen} left to maturity. It pays {_nok(FV, 0)} at maturity and trades at {_nok(P, dp)} "
          f"today{'. Use 365 days in a year' if 'days' in igjen else ''}.</p>")
    if form == "enkel":
        svar = enkel
        kand = _bland(r, [
            (per, "This is the return for the period you hold the bill. It is not yet an annual rate."),
            ((FV - P) / FV / t, "The gain is divided by the face value. You invest the price, so the price is the "
                                "base.")], [
            (eff, "This is the effective annual rate, with interest on interest. The question asks for the simple "
                  "rate, which is scaled without compounding."),
            (per / (1 - t), f"This annualises with the {brukt} that have passed. Your money is tied up for the time "
                            "that is left."),
            (per * t, "The return is multiplied by the fraction of the year. Going from a short period up to a year, "
                      "you divide by it."),
        ])
        _entydig(svar, kand, abs_=0.00051)
        feller = _velg(svar, kand, mind=0.0008)
        _stem(rund(per, 6) / t * 100, svar * 100)
        _stem(rund(per, 6) / rund(t, 4) * 100, svar * 100)
        kort = (f"<p><b>{_pct(svar)}.</b> The return for the period is ({tall(FV)} − {tall(P, dp)})/{tall(P, dp)} = "
                f"{_pct(per, 4)}. Divided by {brøk} it is {_pct(svar)} per year.</p>")
        full = (HVA_BILL
                + f"<p><b>Step 1: the return for the period.</b> You pay {tall(P, dp)} and get {tall(FV)}, so you gain "
                  f"{tall(FV - P, dp)}. Divided by the price: {tall(FV - P, dp)}/{tall(P, dp)} = {_pct(per, 4)}.</p>"
                  f"<p><b>Step 2: scale to a year.</b> The money is tied up for {igjen}"
                  f"{', which is ' + bdes + ' of a year' if 'days' in igjen else ''}. {_pct(per, 4)}/{bdes} = "
                  f"<b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Price it back: {tall(FV)}/(1 + {_pct(svar)} × {bdes}) = "
                  f"{tall(FV / (1 + svar * t), dp)}, the market price. The effective rate is a little higher, "
                  f"{_pct(eff)}, because it adds interest on interest.</p>"
                  "<p><b>Remember:</b> simple rate = gain over price, divided by the fraction of the year. The formula "
                  "is not on the formula sheet.</p>")
        return sporsmal(q0 + "<p>What is the simple annual rate on the bill?</p>",
                        _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    svar = eff
    kand = _bland(r, [
        (enkel, "This is the simple annual rate. The effective rate also counts interest on interest when the money is "
                "reinvested through the year."),
        (per, "This is the return for the period only. It has not been turned into a yearly rate.")], [
        ((1 + enkel) ** (1 / t) - 1, "An annual rate is compounded as if it were the return for one short period. Use "
                                     "the return for the period inside the bracket."),
        ((FV / P) ** (1 / (1 - t)) - 1, f"The exponent uses the {brukt} that have passed. Use the time that is left."),
        ((FV / P) ** t - 1, "The exponent is upside down. Going from a short period to a year, the exponent is one "
                            "over the fraction of the year."),
    ])
    _entydig(svar, kand, abs_=0.00051)
    feller = _velg(svar, kand, mind=0.0008)
    _stem((rund(1 + per, 6) ** rund(1 / t, 4) - 1) * 100, svar * 100)
    _stem(rund(per, 6) / rund(t, 4) * 100, enkel * 100)
    kort = (f"<p><b>{_pct(svar)}.</b> The bill returns {tall(FV)}/{tall(P, dp)} − 1 = {_pct(per, 4)} over {igjen}. "
            f"Compounded to a year: (1 + {_pct(per, 4)})<sup>1/{bdes}</sup> − 1.</p>")
    full = (HVA_BILL
            + "<p>The <i>effective</i> annual rate asks what you would earn in a full year if you could reinvest at the "
              "same rate every time a bill matures. That adds interest on interest, so it lies above the simple "
              "rate.</p>"
              f"<p><b>Step 1: the return for the period.</b> r(T) = {tall(FV)}/{tall(P, dp)} − 1 = {_pct(per, 4)}.</p>"
              f"<p><b>Step 2: the number of periods in a year.</b> The time left is T = {bdes} of a year, "
              f"so a year holds 1/{bdes} = {tall(1 / t, 4)} such periods.</p>"
              f"<p><b>Step 3: compound.</b> EAR = (1 + r(T))<sup>1/T</sup> − 1 = {tall(1 + per, 6)}<sup>{tall(1 / t, 4)}"
              f"</sup> − 1 = <b>{_pct(svar)}</b>. This formula is on the formula sheet.</p>"
              f"<p><b>Check.</b> The simple rate is {_pct(per, 4)}/{bdes} = {_pct(enkel)}. The effective rate must be a "
              f"little higher, which it is.</p>"
              "<p><b>Remember:</b> simple rates are scaled, effective rates are compounded.</p>")
    return sporsmal(q0 + "<p>What is the effective annual rate on the bill?</p>",
                    _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))


# ---------------------------------------------------------------------------
# oblig-null · Nullkupong: pris, rente og diskonteringsfaktor
# ---------------------------------------------------------------------------
HVA_NULL = ("<p><b>What a zero-coupon bond is.</b> It makes one payment, at maturity. You buy it below the face value "
            "and the whole return is the climb from the price to the face value. Its yield is the yearly rate, "
            "compounded, that gives exactly that climb.</p>")


@familie("oblig-null", tema="oblig", antall=10, tittel="Zero-coupon bond: price, yield and discount factor",
         hjelp=hjelp3(
             "A zero-coupon bond pays once, at maturity. Its price, its yield and its discount factor are three ways of "
             "saying the same thing. Find the one that is missing.",
             "Yield: y<sub>n</sub> = (FV/P<sub>0</sub>)<sup>1/n</sup> − 1. On the formula sheet this is EAR = (1 + r(T))<sup>1/T</sup> "
             "− 1 with T = n and r(T) = FV/P<sub>0</sub> − 1. Price: P<sub>0</sub> = FV/(1 + y<sub>n</sub>)<sup>n</sup>. Discount "
             "factor: P<sub>0</sub>/FV, today's value of one krone paid in year n.",
             "<p><b>Step 1: match the date.</b> Pick the bond that matures exactly when the payment comes. The number "
             "of years n is its maturity.</p>"
             "<p><b>Step 2: choose the direction.</b> From price to yield: divide the face value by the price, take the "
             "n-th root and subtract 1. From yield to price: divide the face value by one plus the yield, raised to "
             "n.</p>"
             "<p><b>Step 3: another payment on the same date.</b> Multiply it by price over face value.</p>"
             "<p><b>Watch out:</b> the return over all the years is not a yield. A yield is per year, with interest on "
             "interest.</p>"))
@_former("oblig-null", ["tabell", "tabell", "tabell", "enkel", "faktor", "pris", "pris", "prisenkel", "betaling", "betaling"])
def _(r, form):
    if form in ("tabell", "enkel", "faktor"):
        if form == "tabell":
            y = _kurve(r, 3)
            FV = 100
            priser = _nullpriser(y, 100, 2)
            n = r.choice([2, 3, 3])
            P = priser[n - 1]
            q = ("<p>Risk-free zero-coupon bonds with a face value of NOK 100 trade at these prices.</p>"
                 + _løpetabell("Price", [tall(p, 2) for p in priser])
                 + f"<p>What is the {_ord(n)}-year zero-coupon yield, y<sub>{n}</sub>?</p>")
            pt = tall(P, 2)
        elif form == "enkel":
            n = r.choice([3, 4, 5, 6])
            FV = r.choice([100, 1000])
            P = rund(FV * _df(r.randrange(18, 52) / 1000, n), 2)
            pt = tall(P, 2)
            q = (f"<p>A risk-free zero-coupon bond pays {_nok(FV, 0)} in exactly {_år(n)}. It trades at {_nok(P, 2)} "
                 f"today.</p><p>What is its yield to maturity, with annual compounding?</p>")
        else:
            n = r.choice([2, 3, 4, 5])
            FV = 1
            P = rund(_df(r.randrange(20, 50) / 1000, n), 4)
            pt = tall(P, 4)
            q = (f"<p>The discount factor for a risk-free payment in exactly {_år(n)} is {pt}: one krone paid then is "
                 f"worth {pt} kroner today.</p><p>What is the {_ord(n)}-year zero-coupon yield, y<sub>{n}</sub>, with "
                 f"annual compounding?</p>")
        ft = tall(FV)
        svar = (FV / P) ** (1 / n) - 1
        kand = _bland(r, [], [
            (FV / P - 1, f"This is the return over {'both' if n == 2 else 'all ' + _ord(n)} years together. A yield is per "
                         "year, so take the root."),
            ((FV - P) / FV / n, "The discount is measured against the face value and split evenly over the years. The "
                                "return is earned on the price, with interest on interest."),
            ((FV / P - 1) / n, "The total return is split evenly over the years. That ignores interest on interest."),
            ((FV / P) ** (1 / (n + 1)) - 1, "The root is one year too long. Today is year 0, not year 1."),
            ((FV / P) ** (1 / (n - 1)) - 1 if n > 2 else None, "The root is one year too short. Count the full time to "
                                                               "maturity."),
            ((FV / P) ** n - 1, "The ratio is raised to the number of years. Going from the total return to a yearly "
                                "rate, you take the root."),
        ])
        _entydig(svar, kand, abs_=0.00051)
        feller = _velg(svar, kand, mind=0.0009)
        _stem((rund(FV / P, 5) ** (1 / n) - 1) * 100, svar * 100)
        kort = (f"<p><b>{_pct(svar)}.</b> The ratio {ft}/{pt} = {tall(FV / P, 5)} is the growth over {_år(n)}. The "
                f"{ROT[n]} root gives {tall(1 + svar, 5)} per year.</p>")
        full = (HVA_NULL
                + f"<p><b>Step 1: the total growth.</b> FV/P<sub>0</sub> = {ft}/{pt} = {tall(FV / P, 5)}. Every krone you "
                  f"invest becomes {tall(FV / P, 5)} kroner after {_år(n)}.</p>"
                  f"<p><b>Step 2: per year.</b> The money grows by the same factor every year, so take the {n}-year root: "
                  f"y<sub>{n}</sub> = {tall(FV / P, 5)}<sup>1/{n}</sup> − 1 = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> Price it back: {ft}/(1 + {_pct(svar)})<sup>{n}</sup> = "
                  f"{tall(FV / (1 + rund(svar, 5)) ** n, 2 if FV > 1 else 4)}. The check uses the same formula the other way, so it "
                  f"catches slips on the calculator, not a wrong n.</p>"
                  "<p><b>Remember:</b> face value over price, the n-th root, minus 1. It is the effective annual rate on the "
                  "formula sheet, with T equal to the maturity in years.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    if form in ("pris", "prisenkel"):
        n = r.choice([2, 3, 4, 5])
        y = _kurve(r, n, 22, 34) if form == "pris" else None
        yn = y[-1] if y else r.randrange(24, 56) / 1000
        FV = r.choice([100, 1000, 1000])
        svar = FV * _df(yn, n)
        if y:
            q = ("<p>The table shows risk-free zero-coupon yields, compounded once a year.</p>"
                 + _løpetabell("Yield", [_ep(v, 1) for v in y])
                 + f"<p>What does a {_ord(n)}-year zero-coupon bond with a face value of {_nok(FV, 0)} cost today?</p>")
        else:
            q = (f"<p>The {_ord(n)}-year risk-free zero-coupon yield is {_ep(yn, 1)}, compounded once a year.</p>"
                 f"<p>What does a zero-coupon bond that pays {_nok(FV, 0)} in exactly {_år(n)} cost today?</p>")
        kand = _bland(r, [(FV / (1 + yn), "Only one year of discounting. The payment is further away, so the yield "
                                          "works once for every year.") if n > 2 else (None, "x")], [
            (FV * _df(yn, n - 1), "The exponent is one year too low. Count from today to the payment."),
            (FV * _df(yn, n + 1), "The exponent is one year too high. Today is year 0."),
            (FV * (1 + yn) ** n, "The face value is compounded forward. You want the value today, so divide."),
            (FV * (1 - n * yn), "The yield times the years is taken straight off the face value. That is not "
                                "discounting: you earn interest on the price, year by year."),
        ])
        feller = _velg(svar, kand)
        _stem(FV / rund((1 + yn) ** n, 6), svar)
        kort = (f"<p><b>{_nok(svar)}.</b> P<sub>0</sub> = {tall(FV)}/{_et(1 + yn, 3)}<sup>{n}</sup> = {tall(FV)}/"
                f"{tall((1 + yn) ** n, 6)}.</p>")
        full = (HVA_NULL
                + f"<p><b>Step 1: the right yield.</b> The payment comes in year {n}, so use y<sub>{n}</sub> = "
                  f"{_ep(yn, 1)}. Yields for other maturities belong to other bonds.</p>"
                  f"<p><b>Step 2: the growth.</b> One krone invested today grows to {_et(1 + yn, 3)}<sup>{n}</sup> = "
                  f"{tall((1 + yn) ** n, 6)} kroner.</p>"
                  f"<p><b>Step 3: the price.</b> You need {_nok(FV, 0)} at maturity, so P<sub>0</sub> = {tall(FV)}/"
                  f"{tall((1 + yn) ** n, 6)} = <b>{_nok(svar)}</b>. The discount factor is {tall(svar / FV, 5)}.</p>"
                  f"<p><b>Check.</b> The price is below the face value, as it must be with a positive yield. As a rough "
                  f"guide the discount is close to {n} × {_ep(yn, 1)} = {_ep(n * yn, 1)} of the face value, but a "
                  f"little smaller.</p>"
                  "<p><b>Remember:</b> the exponent is the number of years to the payment. On the formula sheet it is the last "
                  "term of the bond price, FV/(1 + y)<sup>n</sup>. A zero has no coupon part.</p>")
        return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    # betaling: en annen betaling verdsatt med nullkupongprisen
    y = _kurve(r, 4, 24, 36)
    FV = r.choice([100, 1000])
    dp = 2 if FV == 100 else 1
    priser = _nullpriser(y, FV, dp)
    n = r.choice([2, 3, 3])
    X = r.choice([240, 350, 450, 600, 750, 900]) * 1000
    P = priser[n - 1]
    svar = X * P / FV
    hva = r.choice(["A customer will pay you", "The state will pay your company a grant of",
                    "A sold building will bring you a final payment of"])
    q = (f"<p>{hva} {_nok(X, 0)} in exactly {_år(n)}, without risk. Risk-free zero-coupon bonds with a face value of "
         f"{_nok(FV, 0)} trade at these prices.</p>"
         + _løpetabell("Price", [tall(p, dp) for p in priser])
         + "<p>What is the payment worth today?</p>")
    kand = _bland(r, [], [
        (X * priser[n - 2] / FV, f"This uses the bond that matures one year before the payment."),
        (X * priser[n] / FV, f"This uses the bond that matures one year after the payment."),
        (X, "This is the amount in the future. Money today is worth more, so it must be discounted."),
        (X * FV / P, "The amount is divided by the discount factor. That moves the money forward in time, not back to "
                     "today."),
    ])
    feller = _velg(svar, kand)
    df = P / FV
    kort = (f"<p><b>{_nok(svar, 0)}.</b> The {_ord(n)}-year discount factor is {tall(P, dp)}/{tall(FV)} = "
            f"{_et(df, 4)}. Multiply the payment by it.</p>")
    full = ("<p><b>What a discount factor is.</b> The price of a zero-coupon bond divided by its face value is what one "
            "krone on that date costs today. You can use it on <i>any</i> risk-free payment on the same date, because "
            "you could buy exactly that payment in the market.</p>"
            f"<p><b>Step 1: match the date.</b> The payment comes in year {n}, so use the {_ord(n)}-year bond at "
            f"{tall(P, dp)}.</p>"
            f"<p><b>Step 2: the discount factor.</b> {tall(P, dp)}/{tall(FV)} = {_et(df, 4)}.</p>"
            f"<p><b>Step 3: the value.</b> {tall(X)} × {_et(df, 4)} = <b>{_nok(svar, 0)}</b>. No yield is needed.</p>"
            f"<p><b>Check.</b> Buy the payment in the market: {tall(X)}/{tall(FV)} = {tall(X / FV)} bonds at "
            f"{tall(P, dp)} cost {_nok(X / FV * P, 0)}. It is the same calculation in another order, but it shows why the "
            f"value is right: this is what a copy costs.</p>"
            "<p><b>Remember:</b> with zero prices in the table, value = payment × price/face value.</p>")
    return sporsmal(q, _alt(svar, feller, lambda v: _nok(v, 0)), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))


# ---------------------------------------------------------------------------
# oblig-kupong · Kupongobligasjon priset fra nullkupongkurven
# ---------------------------------------------------------------------------
@familie("oblig-kupong", tema="oblig", antall=10, tittel="Coupon bond priced from the zero curve",
         hjelp=hjelp3(
             "A coupon bond is a bundle of single payments. Each payment has its own date and therefore its own rate. "
             "Find what the whole bundle is worth today.",
             "P<sub>0</sub> = C/(1 + y<sub>1</sub>) + C/(1 + y<sub>2</sub>)<sup>2</sup> + … + (C + FV)/(1 + "
             "y<sub>n</sub>)<sup>n</sup>. C is the coupon in kroner: coupon rate times face value. With zero prices: "
             "multiply each payment by price over face value. Not on the formula sheet.",
             "<p><b>Step 1: the timeline.</b> Write the payment for each year. The coupon is a percentage of the face "
             "value. In the last year you get the coupon <i>and</i> the face value.</p>"
             "<p><b>Step 2: discount one by one.</b> Use the yield for that year and the year as the exponent. If the "
             "table shows zero prices, multiply by price over face value instead.</p>"
             "<p><b>Step 3: add.</b> Compare with the face value: a coupon rate above the yields must give a price above "
             "par.</p>"
             "<p><b>Watch out:</b> each payment has its own rate. One rate for all of them is only right when the curve "
             "is flat.</p>"))
@_former("oblig-kupong", ["rente", "rente", "rente", "pris", "pris"])
def _(r, form):
    n = r.choice([2, 3, 3, 3, 4, 4, 5])
    FV = r.choice([100, 100, 1000])
    c = r.choice([20, 25, 30, 35, 40, 50, 60, 70, 80, 100]) / 1000
    y = _kurve(r, n, 12, 32)
    C = c * FV
    CF = [C] * (n - 1) + [C + FV]
    fra_pris = form == "pris"
    if fra_pris:
        zp = _nullpriser(y, 100, 2)
        df = [p / 100 for p in zp]
    else:
        df = [_df(v, t) for t, v in enumerate(y, 1)]
    pv = [a * b for a, b in zip(CF, df)]
    svar = sum(pv)
    gammel = r.choice([0, 0, 0, 3, 4, 5, 6])
    if gammel:
        bond = (f"A risk-free bond was issued {_år(gammel)} ago with {_ord(n + gammel) if n + gammel < 11 else n + gammel} "
                f"years to maturity and {_sats(c)} annual coupon. The face value is {_nok(FV, 0)}. This year's coupon has just been "
                f"paid, so {_år(n)} are left and the next coupon comes in exactly one year.")
    else:
        bond = (f"A risk-free bond has {_år(n)} left to maturity, a face value of {_nok(FV, 0)} and "
                f"{_sats(c)} annual coupon. The next coupon comes in exactly one year.")
    if fra_pris:
        q = (f"<p>{bond} Risk-free zero-coupon bonds with a face value of NOK 100 trade at these prices.</p>"
             + _løpetabell("Price", [tall(p, 2) for p in zp])
             + "<p>What is the coupon bond worth today?</p>")
    else:
        q = (f"<p>{bond} The table shows the risk-free zero-coupon yields.</p>"
             + _løpetabell("Yield", [_ep(v, 1) for v in y])
             + "<p>What is the coupon bond worth today?</p>")
    feil_c = c * 100
    kand = [(svar - C * df[-1], "The last coupon is missing. In the final year the bond pays the coupon and the face "
                                "value on the same day.")]
    if fra_pris:
        rest = [
            (sum(CF), "The payments are added without discounting. Money in later years is worth less than money today."),
            (sum(a / b for a, b in zip(CF, df)), "The payments are divided by the discount factors. That moves them "
                                                 "forward in time. Multiply to get today's value."),
            (feil_c * sum(df) + FV * df[-1] if FV == 1000 else None,
             "The coupon rate is applied to 100. The coupon is a percentage of this bond's own face value."),
            (sum(CF) * df[0], "Every payment is valued with the one-year price. Later payments need the price of a later "
                              "zero-coupon bond."),
            (CF[0] + sum(a * b for a, b in zip(CF[1:], df)), "Every payment is valued one year too early. The first "
                                                             "coupon comes in one year, not today."),
        ]
    else:
        rest = [
            (sum(CF), "The payments are added without discounting. Money in later years is worth less than money today."),
            (sum(a / (1 + v) for a, v in zip(CF, y)), "Each payment is divided by one plus the yield only once. The "
                                                     f"payment in year {n} must be discounted {'twice' if n == 2 else _ord(n) + ' times'}."),
            (feil_c * sum(df) + FV * df[-1] if FV == 1000 else None,
             "The coupon rate is applied to 100. The coupon is a percentage of this bond's own face value."),
            (sum(a * _df(v, t - 1) for t, (a, v) in enumerate(zip(CF, y), 1)),
             "All exponents are one too low, as if the first coupon came today."),
            (sum(a * _df(v, t + 1) for t, (a, v) in enumerate(zip(CF, y), 1)),
             "All exponents are one too high. The first coupon is one year away, not two."),
            (sum(a * _df(y[-1], t) for t, a in enumerate(CF, 1)),
             "The longest yield is used on every payment. Each year has its own yield when the curve is not flat."),
        ]
    feller = _velg(svar, _bland(r, kand, rest))
    _entydig(svar, kand + rest, rel=0.001)
    leddene, ssum = _summer(pv)
    _stem(ssum, svar)
    if fra_pris:
        regn = " + ".join(f"{_et(a)} × {tall(b, 4)}" for a, b in zip(CF, df))
        steg2 = (f"<p><b>Step 2: value each payment.</b> The price over the face value is the discount factor for that "
                 f"year. {regn} = {leddene}.</p>")
    else:
        regn = _ledd(CF, y)
        steg2 = (f"<p><b>Step 2: discount each payment with its own yield.</b> {regn} = {leddene}.</p>")
    over = svar > FV
    kort = (f"<p><b>{_nok(svar)}.</b> The payments are {', '.join(_et(a) for a in CF[:-1])} and {_et(CF[-1])}. "
            f"{regn} = {tall(svar, 3)}.</p>")
    full = ("<p><b>Why you use several rates.</b> A coupon bond is a package of zero-coupon bonds: one small zero for each "
            "coupon and one big zero for the last payment. The package must cost what its parts cost, so every payment "
            "gets the rate for its own date.</p>"
            f"<p><b>Step 1: the payments.</b> The coupon is {_ep(c)} of {tall(FV)} = {_et(C)}. The payments are "
            f"{', '.join(f'{_et(a)} in year {t}' for t, a in enumerate(CF[:-1], 1))} and {_et(CF[-1])} in year {n}.</p>"
            + steg2 +
            f"<p><b>Step 3: add.</b> The sum is <b>{_nok(svar)}</b>.</p>"
            f"<p><b>Check.</b> The coupon rate of {_ep(c)} is {'above' if c > y[-1] else 'below' if c < y[0] else 'close to'} the zero yields, "
            f"so the price should be {'above' if over else 'below'} the face value. It is.</p>"
            "<p><b>Remember:</b> coupon in kroner, face value with the last coupon, one rate per date. The formula sheet "
            "only has the version with a single yield.</p>")
    if (c > y[-1]) != over or y[0] <= c <= y[-1]:
        raise Avvis("kupongen ligger inne i kurven, kontrollen blir utydelig")
    # Én rente på alle betalingene bommer lite. Derfor 0.1 % og ikke 0.2 %.
    return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.001))


# ---------------------------------------------------------------------------
# oblig-prisytm · Pris fra effektiv rente (formelen på arket)
# ---------------------------------------------------------------------------
@familie("oblig-prisytm", tema="oblig", antall=8, tittel="Bond price from the yield to maturity",
         hjelp=hjelp3(
             "One yield applies to all the payments of the bond. The coupons are an annuity and the face value comes at "
             "the end. Find today's price.",
             "On the formula sheet: P<sub>0</sub> = (1 + y)<sup>1 − d/365</sup> × (C/y × [1 − 1/(1 + y)<sup>n</sup>] + "
             "FV/(1 + y)<sup>n</sup>). n is the number of coupons left. When the next coupon is a full year away, d is a "
             "whole year and the first factor is 1.",
             "<p><b>Step 1: the inputs.</b> Coupon in kroner, number of coupons left and the yield as a decimal.</p>"
             "<p><b>Step 2: the coupons.</b> Value them as an annuity at the yield.</p>"
             "<p><b>Step 3: the face value.</b> Discount it with the full number of years.</p>"
             "<p><b>Step 4: add and check the side.</b> A coupon rate above the yield gives a price above par. A coupon "
             "rate below the yield gives a price below par.</p>"
             "<p><b>Watch out:</b> the coupon rate decides the payments. The yield decides the discounting. Do not mix "
             "them up.</p>"))
@_former("oblig-prisytm", ["vanlig", "vanlig", "vanlig", "stor"])
def _(r, form):
    n = r.choice([5, 6, 7, 8, 10, 12, 15, 20])
    c = r.choice([20, 30, 40, 50, 60, 70, 80]) / 1000
    y = r.randrange(25, 76, 5) / 1000
    if abs(c - y) < 0.0099:
        raise Avvis("kupong og rente ligger for nær hverandre")
    stor = form == "stor"
    FV = r.choice([10, 20, 50]) * 1_000_000 if stor else r.choice([100, 1000, 1000])
    dp = 0 if stor else 3
    C = c * FV
    ann = annuitetsfaktor(y, n)
    pvc, pvf = C * ann, FV * _df(y, n)
    svar = pvc + pvf
    hvem = r.choice(["Nordhavn Ferries", "Fjellgard Hydro", "Solvang Dairies", "Havbris Telecom", "Lerkelund Rail"])
    if stor:
        q = (f"<p>A fund owns bonds issued by {hvem} with a total face value of {_nok(FV, 0)}. They pay "
             f"{_sats(c)} annual coupon and have {_år(n)} left. A coupon has just been paid, "
             f"so the next one comes in exactly one year. The yield to maturity is {_ep(y, 1)}.</p>"
             f"<p>What are the bonds worth today?</p>")
    else:
        q = (f"<p>A bond issued by {hvem} has a face value of {_nok(FV, 0)}, {_sats(c)} annual "
             f"coupon and {_år(n)} left to maturity. The next coupon comes in exactly one year. The yield to maturity "
             f"is {_ep(y, 1)}.</p><p>What is the price of the bond?</p>")
    kand = _bland(r, [], [
        (pvc, "Only the coupons are valued. The face value at maturity is also yours."),
        (pvc + FV, "The face value is added without discounting. You wait until maturity for it."),
        (FV, "This is the face value. A bond only trades at par when its coupon rate equals its yield."),
        (n * C + pvf, "The coupons are added without discounting. Each of them must also be brought back to today."),
        (C / y, "The coupons are valued as if they went on forever. The face value is also missing."),
        (y * FV * annuitetsfaktor(c, n) + FV * _df(c, n), "The coupon rate and the yield have changed places. The coupon "
                                                          "rate sets the payments, the yield discounts them."),
    ])
    feller = _velg(svar, kand)
    a1, a2 = rund(pvc, dp), rund(pvf, dp)
    sum_ok = abs(rund(a1 + a2, dp) - rund(svar, dp)) < 10 ** -dp / 2
    if not sum_ok:
        raise Avvis("de avrundede leddene summerer ikke til fasiten")
    da = 7 if stor else 5
    _stem(C * rund(ann, da), a1, dp)
    over = svar > FV
    kort = (f"<p><b>{_nok(svar, dp)}.</b> Coupons: {tall(C)}/{_ep(y, 1)} × [1 − 1/{_et(1 + y, 3)}<sup>{n}</sup>] = "
            f"{tall(a1, dp)}. Face value: {tall(FV)}/{_et(1 + y, 3)}<sup>{n}</sup> = {tall(a2, dp)}. Add them.</p>")
    full = ("<p><b>What the yield to maturity does.</b> It is one single rate that discounts every payment of this bond. "
            "With one rate, the coupons become an ordinary annuity and the formula gets short.</p>"
            f"<p><b>Step 1: the inputs.</b> C = {_ep(c)} × {tall(FV)} = {tall(C)}, n = {n} and y = {_ep(y, 1)}. The next "
            "coupon is a full year away, so the factor in front of the bracket on the formula sheet is 1.</p>"
            f"<p><b>Step 2: the coupons.</b> C/y × [1 − 1/(1 + y)<sup>n</sup>] = {tall(C)} × {tall(ann, da)} = "
            f"{tall(a1, dp)}.</p>"
            f"<p><b>Step 3: the face value.</b> {tall(FV)}/{_et(1 + y, 3)}<sup>{n}</sup> = {tall(a2, dp)}.</p>"
            f"<p><b>Step 4: add.</b> {tall(a1, dp)} + {tall(a2, dp)} = <b>{_nok(svar, dp)}</b>.</p>"
            f"<p><b>Check.</b> The coupon rate ({_ep(c)}) is {'above' if c > y else 'below'} the yield ({_ep(y, 1)}), so the "
            f"bond must trade {'above' if over else 'below'} par. It does. In Excel, "
            f"<code>=-PV({y:g},{n},{C:.0f},{FV:.0f})</code> gives the same number.</p>"
            "<p><b>Remember:</b> annuity of coupons plus discounted face value, both at the yield.</p>")
    return sporsmal(q, _alt(svar, feller, lambda v: _nok(v, dp)), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))


# ---------------------------------------------------------------------------
# oblig-ytm · Effektiv rente på to år: andregradslikningen
# ---------------------------------------------------------------------------
@familie("oblig-ytm", tema="oblig", antall=10, tittel="Yield to maturity of a two-year bond",
         hjelp=hjelp3(
             "The yield to maturity is the one rate that makes the discounted payments equal the price. With two "
             "payments left, that is a quadratic equation.",
             "P<sub>0</sub> = C/(1 + y) + (C + FV)/(1 + y)<sup>2</sup>. Set x = 1 + y and multiply by x<sup>2</sup>: "
             "P<sub>0</sub>x<sup>2</sup> − Cx − (C + FV) = 0. For ax<sup>2</sup> + bx + c = 0 the solutions are x = [−b ± "
             "√(b<sup>2</sup> − 4ac)]/(2a).",
             "<p><b>Step 1: the price.</b> Use the market price. If you only have the zero yields, price the bond with "
             "them first.</p>"
             "<p><b>Step 2: the equation.</b> Set x to one plus the yield and multiply through by x squared. The "
             "coefficients are the price, minus the coupon and minus the last payment.</p>"
             "<p><b>Step 3: solve.</b> Only the positive root makes sense. Subtract 1 to get the yield.</p>"
             "<p><b>Watch out:</b> b is negative, so −b is plus the coupon. Check the side: a price above par means a "
             "yield below the coupon rate.</p>"))
@_former("oblig-ytm", ["pris", "kurve"])
def _(r, form):
    FV = r.choice([100, 100, 1000])
    c = r.choice([20, 30, 40, 50, 60, 70, 80, 90, 100]) / 1000
    C = c * FV
    kurve = form == "kurve"
    if kurve:
        y1 = r.randrange(10, 32) / 1000
        y2 = y1 + r.choice([5, 6, 7, 8, 9]) / 1000
        P = C / (1 + y1) + (C + FV) / (1 + y2) ** 2
        Pv = rund(P, 3)
    else:
        mål = r.randrange(12, 70) / 1000
        P = Pv = rund(C / (1 + mål) + (C + FV) / (1 + mål) ** 2, 2 if FV == 100 else 1)
    dp = 3 if kurve else 2
    rot = sqrt(C * C + 4 * P * (C + FV))
    svar = (C + rot) / (2 * P) - 1
    if abs(svar - c) < 0.006:
        raise Avvis("for nær pari")
    # Fra kurven ligger svaret tett under y2. Toleransen er strammere der, så y2 ikke godtas som svar.
    if kurve and y2 - svar < 0.0002:
        raise Avvis("svaret kan ikke skilles fra toårsrenten")
    dis = C * C + 4 * Pv * (C + FV)
    kand = [(c, "This is the coupon rate. It equals the yield only when the bond trades at par.")]
    rest = [
        (C / P, "This is the coupon divided by the price. It ignores that the price moves to the face value by "
                "maturity."),
        ((2 * C + FV) / P - 1, "This is the return over both years together. A yield is a rate per year."),
        ((-C + rot) / (2 * P) - 1, "The sign of b is lost. In the equation b is minus the coupon, so −b is plus the "
                                   "coupon."),
        ((FV / P) ** 0.5 - 1, "The coupons are left out, so only the change from the price to the face value counts."),
    ]
    if kurve:
        rest.append(((y1 + y2) / 2, "This is the plain average of the two zero yields. Most of the money comes in year 2, "
                                    "so the years do not count equally."))
        kand.append((y2, "This is the two-year zero yield. It belongs to the last payment only. The first coupon is discounted "
                         "at a lower rate."))
    feller = _velg(svar, _bland(r, kand, rest), mind=0.0009)
    if kurve:
        q = (f"<p>The one-year risk-free zero-coupon yield is {_ep(y1, 1)} and the two-year yield is {_ep(y2, 1)}. A "
             f"risk-free bond with exactly two years left pays {_sats(c)} annual coupon on a face value of "
             f"{_nok(FV, 0)}. The next coupon comes in exactly one year.</p>"
             "<p>What is the bond's yield to maturity? Round only at the end, to at least two decimals in the percentage.</p>")
        steg1 = (f"<p><b>Step 1: the price.</b> The zero yields give the price: {_et(C)}/{_et(1 + y1, 3)} + {_et(C + FV)}/"
                 f"{_et(1 + y2, 3)}<sup>2</sup> = {tall(Pv, 3)}.</p>")
        pris = f"The zero yields give a price of {tall(Pv, 3)}. "
    else:
        q = (f"<p>A risk-free bond with exactly two years left pays {_sats(c)} annual coupon on a "
             f"face value of {_nok(FV, 0)}. It trades at {_nok(P, dp)} and the next coupon comes in exactly one year.</p>"
             "<p>What is the bond's yield to maturity?</p>")
        steg1 = (f"<p><b>Step 1: the payments.</b> You pay {tall(Pv, dp)} and get {_et(C)} in year 1 and {_et(C + FV)} in "
                 "year 2.</p>")
        pris = ""
    kort = (f"<p><b>{_pct(svar)}.</b> {pris}With x = 1 + y: {tall(Pv, dp)}x<sup>2</sup> − {_et(C)}x − {_et(C + FV)} = 0. The "
            f"positive root is x = {tall(1 + svar, 5)}.</p>")
    k1 = C / (1 + rund(svar, 5)) + (C + FV) / (1 + rund(svar, 5)) ** 2
    if abs(k1 - Pv) > (0.02 if FV == 100 else 0.2):
        raise Avvis("kontrollen treffer ikke prisen")
    _stem((C + rund(sqrt(dis), 3)) / (2 * Pv), 1 + svar, 5)
    if not kurve:
        _stem(k1, Pv, 2 if FV == 100 else 1)
    side = "above" if P > FV else "below"
    full = ("<p><b>What the yield to maturity is.</b> It is the single yearly rate that turns the bond's payments into its "
            "price. One rate is used on both payments, even when the zero curve is not flat. "
            "The yield sums up the price in one number, so you need the price first.</p>"
            + steg1 +
            f"<p><b>Step 2: the equation.</b> {tall(Pv, dp)} = {_et(C)}/x + {_et(C + FV)}/x<sup>2</sup> with x = 1 + y. "
            f"Multiply by x<sup>2</sup>: {tall(Pv, dp)}x<sup>2</sup> − {_et(C)}x − {_et(C + FV)} = 0.</p>"
            f"<p><b>Step 3: solve.</b> x = [{_et(C)} + √({_et(C)}<sup>2</sup> + 4 × {tall(Pv, dp)} × {_et(C + FV)})]/(2 × "
            f"{tall(Pv, dp)}) = [{_et(C)} + {tall(sqrt(dis), 3)}]/{tall(2 * Pv, dp)} = {tall(1 + svar, 5)}. The yield is "
            f"<b>{_pct(svar)}</b>. The other root is negative and has no meaning here.</p>"
            f"<p><b>Check.</b> Discount both payments at {_pct(svar)}: you get {tall(k1, 2 if FV == 100 else 1)}, the price. The price is "
            f"{side} par, so the yield must be {'below' if side == 'above' else 'above'} the coupon rate of {_ep(c)}. It is.</p>"
            + ((f"<p><b>Compare with the curve.</b> The yield lies just below y<sub>2</sub> = {_ep(y2, 1)}. Most of the money comes in "
                f"year 2, but the first coupon is discounted at the lower y<sub>1</sub> = {_ep(y1, 1)}. The yield is close to a "
                "weighted average of the two.</p>") if kurve else "") +
            "<p><b>Remember:</b> x = [C + √(C<sup>2</sup> + 4P<sub>0</sub>(C + FV))]/(2P<sub>0</sub>) and y = x − 1. It is "
            "not on the formula sheet.</p>")
    return sporsmal(q, _alt(svar, feller, _pct), kort, full,
                    tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.012) if kurve else tallsvar(**SKALA))


# ---------------------------------------------------------------------------
# oblig-clean · Clean price, påløpt rente og det kjøperen betaler
# ---------------------------------------------------------------------------
HVA_AI = ("<p><b>Why there are two prices.</b> The next coupon pays for a whole year, but the seller owned the bond for part of "
          "that year. The buyer therefore pays the seller for the coupon earned so far. The market quotes the price without "
          "that part, the <i>clean</i> price K<sub>t</sub>. The amount that changes hands is the <i>dirty</i> price "
          "P<sub>t</sub>.</p>")


@familie("oblig-clean", tema="oblig", antall=8, tittel="Clean price, accrued interest and what the buyer pays",
         hjelp=hjelp3(
             "Bonds are quoted without the interest the seller has earned since the last coupon. The buyer pays that "
             "interest on top. Keep the quoted price and the amount paid apart.",
             "All on the formula sheet. Accrued interest: AI = (365 − d)/365 × C, with d days to the next coupon. Clean "
             "price: K<sub>t</sub> = P<sub>t</sub> − AI. P<sub>t</sub> is the dirty price, which the buyer pays. From a "
             "yield: P<sub>t</sub> = (1 + y)<sup>1 − d/365</sup> × (the price formula in brackets).",
             "<p><b>Step 1: the days.</b> d is the time to the <i>next</i> coupon. The days since the last coupon are the "
             "rest of the year.</p>"
             "<p><b>Step 2: accrued interest.</b> The seller gets the share of the coupon that matches the days since the "
             "last coupon.</p>"
             "<p><b>Step 3: the direction.</b> From quoted to paid: add accrued interest. From paid to quoted: subtract "
             "it. If you start from a yield, the formula gives the amount paid.</p>"
             "<p><b>Watch out:</b> it is easy to give the seller the buyer's days.</p>"))
@_former("oblig-clean", ["faktura", "påløpt", "rente", "rente"])
def _(r, form):
    c = r.choice([30, 40, 45, 50, 60, 70, 80]) / 1000
    hvem = r.choice(["Nordhavn Ferries", "Fjellgard Hydro", "Solvang Dairies", "Havbris Telecom", "Lerkelund Rail"])
    if form == "faktura":
        d = r.choice([40, 55, 73, 90, 110, 125, 146, 165, 219, 240])
        FV = r.choice([100, 1000])
        C = c * FV
        K = rund(FV * r.randrange(930, 1090) / 1000, 2)
        AI = (365 - d) / 365 * C
        svar = K + AI
        q = (f"<p>A bond issued by {hvem} has a face value of {_nok(FV, 0)} and {_sats(c)} annual "
             f"coupon. The quoted (clean) price is {_nok(K, 2)}. The next coupon comes in {d} days. Use 365 days in a "
             f"year.</p><p>What does a buyer pay for one bond today?</p>")
        kand = _bland(r, [(K, "This is the quoted price. The seller also gets the interest earned since the last coupon.")], [
            (K - AI, "Accrued interest is subtracted. The buyer pays it on top of the quoted price."),
            (K + C, "The whole coupon is added. The seller has only earned the part since the last coupon."),
            (K + d / 365 * C, "This gives the seller the days that are left to the next coupon. Those days belong to the "
                              "buyer."),
        ])
        feller = _velg(svar, kand)
        kort = (f"<p><b>{_nok(svar)}.</b> {365 - d} of 365 days have passed, so accrued interest is {365 - d}/365 × "
                f"{_et(C)} = {tall(AI, 3)}. The buyer pays the quoted price plus this.</p>")
        full = (HVA_AI
                + f"<p><b>Step 1: the days.</b> The next coupon is {d} days away, so 365 − {d} = {365 - d} days have passed "
                  "since the last one.</p>"
                  f"<p><b>Step 2: accrued interest.</b> The coupon is {_ep(c)} × {tall(FV)} = {_et(C)}. AI = {365 - d}/365 × "
                  f"{_et(C)} = {tall(AI, 3)}.</p>"
                  f"<p><b>Step 3: the amount paid.</b> P<sub>t</sub> = K<sub>t</sub> + AI = {tall(K, 2)} + {tall(AI, 3)} = "
                  f"<b>{_nok(rund(K + rund(AI, 3), 3))}</b>.</p>"
                  f"<p><b>Check.</b> The buyer gets the whole coupon of {_et(C)} in {d} days but only keeps {d}/365 of it, "
                  f"{tall(C * d / 365, 3)}. The two shares add up to the coupon.</p>"
                  "<p><b>Remember:</b> paid = quoted + accrued. The seller's days are the days since the last coupon.</p>")
        return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    if form == "påløpt":
        siden = r.choice([60, 73, 95, 120, 146, 210, 230, 255, 290])
        d = 365 - siden
        FV = r.choice([2, 4, 5, 10, 20]) * 1_000_000
        C = c * FV
        kv = r.choice([92, 93, 94, 95, 106, 107, 108])
        svar = C * siden / 365
        q = (f"<p>A pension fund sells bonds issued by {hvem} with a total face value of {_nok(FV, 0)}. The annual coupon rate "
             f"is {_ep(c)} and the last coupon was paid {siden} days ago. The quoted (clean) price is {kv} per 100 of face "
             f"value. Use 365 days in a year.</p>"
             "<p>How much accrued interest does the buyer pay the fund?</p>")
        kand = _bland(r, [(C * d / 365, "This is the share for the days that are left to the next coupon. That part belongs "
                                        "to the buyer.")], [
            (C, "This is the coupon for the whole year. The fund has only earned the part since the last coupon."),
            (C * kv / 100 * siden / 365, "The coupon is calculated from the market price. It is a percentage of the face "
                                         "value."),
            (C / 2, "This splits the coupon in the middle. The split follows the days, not a rule of half each."),
        ])
        feller = _velg(svar, kand)
        kort = (f"<p><b>{_nok(svar, 0)}.</b> The yearly coupon is {_ep(c)} × {tall(FV)} = {tall(C)}. The fund has earned "
                f"{siden}/365 of it.</p>")
        full = (HVA_AI
                + f"<p><b>Step 1: the coupon in kroner.</b> {_ep(c)} of the face value of {tall(FV)} is {tall(C)} per year. "
                  "The quoted price does not change what the bond pays.</p>"
                  f"<p><b>Step 2: the seller's share.</b> {siden} days have passed since the last coupon, so {d} are left. AI "
                  f"= (365 − d)/365 × C = {siden}/365 × {tall(C)} = <b>{_nok(svar, 0)}</b>.</p>"
                  f"<p><b>Check.</b> The buyer's share is {d}/365 × {tall(C)} = {tall(C * d / 365)}. The two shares add up to "
                  f"{tall(C)}, the whole coupon.</p>"
                  f"<p>The buyer also pays the quoted price: {kv}% of {tall(FV)}. The total is the dirty price.</p>"
                  "<p><b>Remember:</b> accrued interest follows the face value and the days since the last coupon. On the "
                  "sheet d counts the days that are <i>left</i>.</p>")
        return sporsmal(q, _alt(svar, feller, lambda v: _nok(v, 0)), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))

    # rente: dirty og clean price fra effektiv rente mellom to kupongdatoer
    n = r.choice([3, 4, 5, 6, 8, 10])
    y = r.randrange(30, 72, 2) / 1000
    d = r.choice([45, 60, 73, 90, 100, 120, 146])
    FV = r.choice([100, 1000])
    C = c * FV
    br = C * annuitetsfaktor(y, n) + FV * _df(y, n)
    dirty = br * (1 + y) ** (1 - d / 365)
    AI = (365 - d) / 365 * C
    vil_clean = r.random() < 0.6
    svar = dirty - AI if vil_clean else dirty
    kand = _bland(r, [
        (dirty, "This is the dirty price, the amount the buyer pays. The quoted price leaves out accrued interest.")
        if vil_clean else
        (dirty - AI, "This is the clean price, which is only the quote. The buyer pays accrued interest as well.")], [
        (br, "This is the value on the day of the last coupon. It has not been compounded forward to today."),
        (dirty + AI, "Accrued interest is added to a price that already contains it."),
        (dirty - d / 365 * C if vil_clean else br * (1 + y) ** (d / 365),
         "Accrued interest is calculated with the days that are left. The seller has earned the days that have passed."
         if vil_clean else
         "The price is compounded over the days that are left. Compound from the last coupon to today."),
        (br - AI if vil_clean else br + C,
         "The bracket on the sheet is used without the factor in front, so the time since the last coupon is missing."
         if vil_clean else
         "The whole next coupon is added. The price already contains the value of that coupon."),
        (br * (1 + y), "The price is compounded for a whole year. Compound only for the part of the year that has passed."),
    ])
    feller = _velg(svar, kand)
    q = (f"<p>A bond issued by {hvem} has a face value of {_nok(FV, 0)} and {_sats(c)} annual coupon. "
         f"There are {_ord(n)} coupons left and the next one comes in {d} days. The yield to maturity is {_ep(y, 1)}. Use 365 "
         f"days in a year.</p><p>"
         + ("What is the clean price of the bond today?" if vil_clean else "What does a buyer pay for the bond today, accrued "
            "interest included?") + "</p>")
    d3 = rund(dirty, 3)
    vekst = (1 + y) ** (1 - d / 365)
    _stem(rund(br, 3) * rund(vekst, 6), dirty)
    _stem(d3 - rund(AI, 3), dirty - AI)
    kort = (f"<p><b>{_nok(svar)}.</b> The bracket on the sheet is {tall(br, 3)}. Times {_et(1 + y, 3)}<sup>1 − {d}/365</sup> it is "
            f"{tall(d3, 3)}. " + (f"Subtract accrued interest of {tall(AI, 3)}.</p>" if vil_clean else
                                  "Accrued interest is already in it.</p>"))
    siste = (f"<p><b>Step 3: take out accrued interest.</b> AI = {365 - d}/365 × {_et(C)} = {tall(AI, 3)}. The clean price is "
             f"K<sub>t</sub> = {tall(d3, 3)} − {tall(AI, 3)} = <b>{_nok(rund(d3 - rund(AI, 3), 3))}</b>.</p>" if vil_clean else
             f"<p><b>Step 3: which price is it?</b> The formula discounts everything the buyer will receive, including the "
             f"whole next coupon. It is therefore the dirty price, the amount paid: <b>{_nok(svar)}</b>. The quote would be "
             f"lower by accrued interest, {365 - d}/365 × {_et(C)} = {tall(AI, 3)}.</p>")
    full = (HVA_AI
            + f"<p><b>Step 1: the bracket.</b> Pretend the next coupon is a full year away. With C = {_et(C)}, n = {n} and y = "
              f"{_ep(y, 1)}: C/y × [1 − 1/(1 + y)<sup>n</sup>] + FV/(1 + y)<sup>n</sup> = {tall(br, 3)}. That was the value just "
              "after the last coupon.</p>"
              f"<p><b>Step 2: move to today.</b> {365 - d} days have passed, so the value has grown by (1 + y)<sup>1 − d/365"
              f"</sup> = {_et(1 + y, 3)}<sup>{tall(1 - d / 365, 4)}</sup> = {tall(vekst, 6)}. {tall(br, 3)} × "
              f"{tall(vekst, 6)} = {tall(d3, 3)}.</p>"
            + siste +
            "<p><b>Check.</b> The dirty price must be the higher of the two, because the buyer pays for interest the seller has "
            "earned.</p>"
            "<p><b>Remember:</b> the price formula on the sheet gives the dirty price. Subtract accrued interest to get the "
            "clean price.</p>")
    return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.002))


# ---------------------------------------------------------------------------
# oblig-antall · Antall av hver nullkupong i replikaen
# ---------------------------------------------------------------------------
HVA_KOPI = ("<p><b>What copying a bond means.</b> A coupon bond is a list of dates and amounts. If you hold zero-coupon bonds "
            "that pay exactly the same amounts on the same dates, you own the same thing under another name. Each date "
            "needs its own zero, because a zero pays on one date only.</p>")


def _pene(tall_, lav, hoy, maks_des=2):
    """Pålydende på nullkupongen som gir et antall med høyst maks_des desimaler mellom lav og hoy."""
    ut = []
    for z in [4, 5, 8, 10, 12, 15, 16, 20, 24, 25, 30, 32, 35, 36, 40, 42, 45, 48, 50, 52, 53, 54, 56, 60, 64, 65, 70, 72, 75,
              80, 84, 88, 90, 96]:
        a = tall_ / z
        if lav <= a <= hoy and abs(rund(a, maks_des) - a) < 1e-9:
            ut.append(z)
    return ut


@familie("oblig-antall", tema="oblig", antall=8, tittel="How many zeros copy a coupon bond",
         hjelp=hjelp3(
             "You copy a coupon bond with zero-coupon bonds, payment by payment. Find how many units of one particular "
             "zero you need.",
             "Units of the zero for year t = the payment in year t divided by the face value of that zero. For the early "
             "years the payment is C. In the last year it is C + FV. Not on the formula sheet.",
             "<p><b>Step 1: the payments.</b> Write the bond's payment for every year in kroner. The coupon rate applies to "
             "the bond's own face value.</p>"
             "<p><b>Step 2: the right zero.</b> Find the zero that matures in the year you are asked about. The others play "
             "no role for that year.</p>"
             "<p><b>Step 3: divide.</b> Payment over the face value of the zero gives the units. Multiply by the number of "
             "bonds you copy.</p>"
             "<p><b>Watch out:</b> the last year has two payments on the same day. Forgetting one of them is the most "
             "common mistake.</p>"))
@_former("oblig-antall", ["en", "ulike", "posisjon"])
def _(r, form):
    if form == "en":
        n = r.choice([2, 3, 3, 4])
        c = r.choice([30, 40, 50, 60, 70, 80, 90]) / 1000
        FV, FZ, antall = 1000, 100, 1
        siste = r.random() < 0.6
        t = n if siste else r.randrange(1, n)
        fz = {k: FZ for k in range(1, n + 1)}
        nuller = f"Risk-free zero-coupon bonds with a face value of {_nok(FZ, 0)} trade for every maturity."
        hvem = f"A risk-free bond has a face value of {_nok(FV, 0)}, {_sats(c)} annual coupon and {_år(n)} left."
        mål = "You want to copy one bond with zeros."
    elif form == "ulike":
        n = 2
        FV, antall = 100, 1
        c = r.choice([4, 5, 6, 8, 10, 12]) / 100
        C = c * FV
        z1 = r.choice(_pene(C, 0.1, 0.9))
        z2 = r.choice([z for z in _pene(C + FV, 1.1, 4.5) if z not in (55, z1)])
        fz = {1: z1, 2: z2}
        siste = r.random() < 0.7
        t = 2 if siste else 1
        nuller = (f"Two risk-free zero-coupon bonds trade. The one-year zero pays {_nok(z1, 0)} at maturity and the two-year "
                  f"zero pays {_nok(z2, 0)}.")
        hvem = f"A risk-free bond has a face value of {_nok(FV, 0)}, {_sats(c)} annual coupon and two years left."
        mål = "You want to copy one bond with the zeros."
    else:
        n = r.choice([2, 3])
        FV = 1000
        FZ = r.choice([100, 1000])
        c = r.choice([30, 40, 50, 60, 80]) / 1000
        antall = r.choice([200, 250, 400, 500, 800])
        siste = r.random() < 0.7
        t = n if siste else r.randrange(1, n)
        fz = {k: FZ for k in range(1, n + 1)}
        nuller = f"Risk-free zero-coupon bonds with a face value of {_nok(FZ, 0)} trade for every maturity."
        hvem = (f"You have sold {antall} risk-free bonds short. Each has a face value of {_nok(FV, 0)}, {_sats(c)} "
                f"annual coupon and {_år(n)} left.")
        mål = "You want to buy zeros that cover every payment you owe."
    C = c * FV
    betaling = C + FV if siste else C
    svar = antall * betaling / fz[t]
    q = (f"<p>{hvem} {nuller} {mål}</p><p>How many {_ord(t)}-year zeros do you need?</p>")
    if siste:
        kand = [(antall * FV / fz[t], "Only the face value is covered. In the last year the bond also pays a coupon.")]
        rest = [
            (antall * C / fz[t], "Only the coupon is covered. The face value also comes in the last year."),
            (antall * betaling, "This is the payment in kroner. Divide it by what one zero pays."),
            (betaling / fz[t] if antall > 1 else None, "This covers one bond. You have sold more than one."),
            (antall * (n * C + FV) / fz[t], "All the coupons are gathered in the last year. The earlier coupons are covered by "
                                            "zeros that mature earlier."),
            (fz[t] / betaling if antall == 1 else None, "The ratio is upside down. Divide the payment you need by the "
                                                        "payment one zero gives."),
        ]
    else:
        kand = [(antall * (C + FV) / fz[t], "This is the payment in the last year. In the year you are asked about, the bond "
                                            "only pays the coupon.")]
        rest = [
            (antall * C, "This is the payment in kroner. Divide it by what one zero pays."),
            (antall * c * 100 / fz[t] if FV != 100 else None, "The coupon rate is applied to 100. The coupon is a percentage of "
                                                              "the bond's own face value."),
            (antall * (n - 1) * C / fz[t] if n > 2 else None, "The coupons for several years are gathered in one zero. Each "
                                                              "year needs its own zero."),
            (C / fz[t] if antall > 1 else None, "This covers one bond. You have sold more than one."),
            (fz[t] / C if antall == 1 else None, "The ratio is upside down. Divide the payment you need by the payment one "
                                                 "zero gives."),
            (antall * FV / fz[t], "The face value is only paid in the last year. Earlier years pay the coupon."),
        ]
    feller = _velg(svar, _bland(r, kand, rest), mind=0.002)
    vis = lambda v: _et(rund(v, 4), 0, 4)
    alle = {k: antall * (C + (FV if k == n else 0)) / fz[k] for k in range(1, n + 1)}
    pr = f"{tall(antall)} × " if antall > 1 else ""
    btekst = f"{_et(C)} + {tall(FV)} = {_et(C + FV)}" if siste else f"{_et(C)}"
    kort = (f"<p><b>{vis(svar)}.</b> In year {t} the bond pays {btekst}. One zero pays {tall(fz[t])}, so you need {pr}"
            f"{_et(betaling)}/{tall(fz[t])} = {vis(svar)}.</p>")
    rad = [[f"Year {k}", _et(C + (FV if k == n else 0)), tall(fz[k]), vis(alle[k])] for k in range(1, n + 1)]
    full = (HVA_KOPI
            + f"<p><b>Step 1: the payments.</b> The coupon is {_ep(c)} of {tall(FV)} = {_et(C)}. In year {n} the bond also pays "
              f"back the face value.</p>"
            + f"<p><b>Step 2: divide by what one zero pays.</b>{' Everything is multiplied by ' + tall(antall) + ' bonds.' if antall > 1 else ''}</p>"
            + _tab(["Date", "Bond pays", "One zero pays", "Units"], rad)
            + f"<p><b>Step 3: read off year {t}.</b> You need <b>{vis(svar)}</b> of the {_ord(t)}-year zeros.</p>"
              f"<p><b>Check.</b> {vis(svar)} × {tall(fz[t])} = {_et(rund(svar * fz[t], 6))}, which is "
              f"{'the amount you owe' if antall > 1 else 'what the bond pays'} in year {t}. If the amounts match on every date, "
              "the copy is complete.</p>"
              "<p><b>Remember:</b> units = payment in that year over the zero's face value. The last year is coupon plus face "
              "value.</p>")
    return sporsmal(q, _alt(svar, feller, vis), kort, full, tall=tallsvar(rel=0.002, abs=0.0006))


# ---------------------------------------------------------------------------
# oblig-arbitrasje · Gevinsten i dag
# ---------------------------------------------------------------------------
HVA_ARB = ("<p><b>Why there is money on the table.</b> A coupon bond and zeros that pay the same amounts on the same dates are the "
           "same thing. If they cost different amounts, you buy the cheap one and sell the expensive one. All later payments "
           "cancel, so the price difference today is yours without risk.</p>")
ARB_HJELP = hjelp3(
    "Two ways to buy the same payments have different prices. Copy the coupon bond with the other bonds and find what the "
    "difference is worth to you today.",
    "Copy: in each year hold payment/face value units of the zero that matures then. In the last year the payment is C + FV. Cost "
    "of the copy = Σ units × price. Profit today = expensive side − cheap side. Not on the formula sheet.",
    "<p><b>Step 1: the payments.</b> List what the coupon bond pays each year.</p>"
    "<p><b>Step 2: the units.</b> Start with the last year, where coupon and face value come together. Divide each payment by "
    "what one zero pays.</p>"
    "<p><b>Step 3: the cost of the copy.</b> Multiply the units by the prices and add.</p>"
    "<p><b>Step 4: compare.</b> Buy the cheaper of the copy and the bond, sell the other. Every later payment cancels, so the "
    "price gap is the profit.</p>"
    "<p><b>Watch out:</b> compare with the market price of the bond, never with its face value.</p>")


def _strøm_tabell(kjøp_bond, P, units, priser, CF, dp):
    """Kontantstrømtabellen: én rad per posisjon, én kolonne per dato. Summen er gevinsten i dag og null senere."""
    n = len(CF)
    s = 1 if kjøp_bond else -1                              # +1: eier kupongobligasjonen, −1: har solgt den
    vis = lambda v, d=0: tall(v, d) if abs(v) > 1e-9 else "0"
    rader = [[("Buy" if s > 0 else "Sell") + " the coupon bond", vis(-s * P, dp)] + [_et(s * a) for a in CF]]
    for k, (u, p, a) in enumerate(zip(units, priser, CF), 1):
        rader.append([("Sell" if s > 0 else "Buy") + f" {_et(rund(u, 6))} × {_ord(k)}-year zero", vis(s * u * p, 3)]
                     + [_et(-s * a) if j == k else "0" for j in range(1, n + 1)])
    rader.append(["<b>Sum</b>", f"<b>{vis(s * (sum(u * p for u, p in zip(units, priser)) - P), 3)}</b>"] + ["0"] * n)
    return _tab(["Position", "Today"] + [f"Year {k}" for k in range(1, n + 1)], rader)


@familie("oblig-arbitrasje", tema="oblig", antall=10, tittel="Arbitrage profit: a coupon bond against its copy",
         hjelp=ARB_HJELP)
@_former("oblig-arbitrasje", ["null", "null", "ulike", "rente", "annuitet"])
def _(r, form):
    if form == "annuitet":
        n = r.choice([5, 6, 7, 8, 10])
        y = r.randrange(40, 66) / 1000
        CC = r.choice([8, 10, 12, 15, 16, 20, 25])           # annuitetsobligasjonens årlige betaling
        C = r.choice([3, 4, 5, 6, 7, 8, 9])
        k = C / CC
        if k > 0.8 or rund(k, 2) != k:
            raise Avvis("andelen av annuitetsobligasjonen blir ikke et pent tall")
        PB = rund(100 * _df(y, n), 0)
        PC = rund(CC * annuitetsfaktor(y, n), 0)
        kopi = PB + k * PC
        gap = r.choice([-2.5, -2, -1.5, -1.2, 1.2, 1.5, 2, 2.5])
        P = rund(kopi - gap, 1)                              # gap > 0: obligasjonen er billigst
        gap = kopi - P
        svar = abs(gap)
        if svar < 0.8:
            raise Avvis("for liten gevinst")
        q = (f"<p>You have no yield curve, but three risk-free bonds with {_år(n)} left trade today. Payments come once a year, the "
             f"next ones in exactly one year.</p>"
             + _tab(["Bond", "Pays each year", "Face value at the end", "Price"],
                    [["Coupon bond", _et(C), "100", tall(P, 2)], ["Zero-coupon bond", "0", "100", tall(PB, 2)],
                     ["Annuity bond", _et(CC), "0", tall(PC, 2)]])
             + "<p>You can buy and sell short any fraction of a bond without costs. You trade one coupon bond and set up the rest so "
               "that all later payments cancel. How much do you earn today?</p>")
        kand = _bland(r, [
            (abs(PB + PC - P), f"A whole annuity bond is used. It pays {_et(CC)} a year, more than the coupon you want to "
                               "copy.")], [
            (abs(PB - P), "The coupons are not copied. The zero only pays the face value."),
            (abs(PB + PC / k - P), "The ratio of the payments is upside down. Use the coupon divided by "
                                                          "the annuity payment."),
            (abs(100 - P), "This compares the price with the face value. Compare it with what the same payments cost "
                           "elsewhere."),
            (abs(PB + n * C - P), "The coupons are added without discounting. Use the price of the annuity bond to value them."),
        ])
        feller = _velg(svar, kand, mind=0.1)
        billig = "copy" if kopi < P else "coupon bond"
        kort = (f"<p><b>{_nok(svar)}.</b> {_et(C)}/{_et(CC)} = {_et(k)} annuity bond plus one zero copies the coupon bond. The copy "
                f"costs {tall(PB, 2)} + {_et(k)} × {tall(PC, 2)} = {tall(kopi, 2)} against {tall(P, 2)}.</p>")
        s_ = 1 if billig == "coupon bond" else -1             # +1: eier kupongobligasjonen, −1: har solgt den
        vis = lambda v: tall(v, 2) if abs(v) > 1e-9 else "0"
        handler = _tab(["Position", "Today", "Every year", f"Face value, year {n}"], [
            [("Buy" if s_ > 0 else "Sell") + " the coupon bond", vis(-s_ * P), _et(s_ * C), _et(s_ * 100)],
            [("Sell" if s_ > 0 else "Buy") + " one zero", vis(s_ * PB), "0", _et(-s_ * 100)],
            [("Sell" if s_ > 0 else "Buy") + f" {_et(k)} annuity bond", vis(s_ * k * PC), _et(-s_ * C), "0"],
            ["<b>Sum</b>", f"<b>{vis(svar)}</b>", "0", "0"]])
        full = (HVA_ARB
                + "<p>Without a yield curve you cannot discount, but you do not need to. Look for a mix of the traded bonds that "
                  "pays the same.</p>"
                  f"<p><b>Step 1: the last payment.</b> One zero pays the 100 in year {n}.</p>"
                  f"<p><b>Step 2: the coupons.</b> The annuity bond pays {_et(CC)} every year and you need {_et(C)}. That is "
                  f"{_et(C)}/{_et(CC)} = {_et(k)} annuity bond.</p>"
                  f"<p><b>Step 3: the cost.</b> {tall(PB, 2)} + {_et(k)} × {tall(PC, 2)} = {tall(kopi, 2)}. The coupon bond costs "
                  f"{tall(P, 2)}, so the {billig} is cheap.</p>"
                  f"<p><b>Step 4: the trades.</b> "
                + (f"Sell one coupon bond, buy one zero and buy {_et(k)} annuity bond." if billig == "copy" else
                   f"Buy one coupon bond, sell one zero and sell {_et(k)} annuity bond.")
                + f" You keep <b>{_nok(svar)}</b> today.</p>" + handler
                + f"<p><b>Check.</b> Every year {_et(C)} comes in and {_et(C)} goes out. In year {n} the 100 also cancels. Nothing is "
                  "left after today.</p>"
                  "<p><b>Remember:</b> no curve does not mean no answer. Copy with the bonds you have.</p>")
        return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=0.02))

    if form == "ulike":
        n, FV = 2, 100
        c = r.choice([4, 5, 6, 8, 12]) / 100
        C = c * FV
        z1 = r.choice(_pene(C, 0.1, 0.9))
        z2 = r.choice([z for z in _pene(C + FV, 1.1, 4.5) if z not in (55, z1)])
        y = _kurve(r, 2, 20, 45)
        fz = [z1, z2]
        priser = [rund(z1 * _df(y[0], 1), 2), rund(z2 * _df(y[1], 2), 2)]
        units = [C / z1, (C + FV) / z2]
        gapmeny, dpP, abs_ = [-3.2, -2.6, -2.1, -1.7, 1.6, 2.2, 2.7, 3.1], 2, 0.02
    elif form == "rente":
        n = r.choice([2, 2, 3])
        FV = 100
        c = r.choice([3, 4, 5, 7, 8, 9]) / 100
        C = c * FV
        y = _kurve(r, n, 12, 34)
        fz = [100] * n
        priser = [100 * _df(v, t) for t, v in enumerate(y, 1)]
        units = [C / 100] * (n - 1) + [(C + FV) / 100]
        gapmeny, dpP, abs_ = [-2.4, -1.9, -1.4, -1.1, 1.2, 1.6, 2.1, 2.6], 2, 0.055
    else:
        n = r.choice([2, 3, 3, 3])
        FV = r.choice([100, 1000, 1000])
        c = r.choice([4, 5, 6, 7, 8, 9]) / 100
        C = c * FV
        y = _kurve(r, n, 10, 32)
        fz = [100] * n
        priser = _nullpriser(y, 100, 2)
        units = [C / 100] * (n - 1) + [(C + FV) / 100]
        gapmeny = [-28, -22, -17, -13, 12, 16, 21, 27, 33] if FV == 1000 else [-2.6, -2.1, -1.6, -1.2, 1.3, 1.7, 2.2, 2.8]
        dpP, abs_ = (0, 0.05) if FV == 1000 else (2, 0.02)
    CF = [C] * (n - 1) + [C + FV]
    kopi = sum(u * p for u, p in zip(units, priser))
    P = rund(kopi - r.choice(gapmeny), 0 if FV == 1000 else 1)
    _stem(sum(rund(u * p, 3) for u, p in zip(units, priser)), kopi)
    gap = kopi - P                                           # > 0: kupongobligasjonen er billig
    svar = abs(gap)
    if svar < 0.009 * P:
        raise Avvis("for liten gevinst")
    bond = (f"A risk-free bond has a face value of {_nok(FV, 0)}, {_sats(c)} annual coupon and {_år(n)} left. The next coupon "
            f"comes in exactly one year. The bond trades at {_nok(P, dpP)}.")
    if form == "ulike":
        data = ("<p>Two risk-free zero-coupon bonds also trade.</p>"
                + _tab(["Zero-coupon bond", "Pays at maturity", "Price"],
                       [["One year", tall(z1), tall(priser[0], 2)], ["Two years", tall(z2), tall(priser[1], 2)]]))
    elif form == "rente":
        data = ("<p>Zero-coupon bonds trade for every maturity at these yields, compounded once a year.</p>"
                + _løpetabell("Yield", [_ep(v, 1) for v in y]))
    else:
        data = ("<p>Risk-free zero-coupon bonds with a face value of NOK 100 trade at these prices.</p>"
                + _løpetabell("Price", [tall(p, 2) for p in priser]))
    q = (f"<p>{bond}</p>{data}<p>You can buy and sell short any fraction of a bond without costs. You trade one coupon bond and "
         "set up the zeros so that all later payments cancel. How much do you earn today?</p>")
    glemt = kopi - C / fz[-1] * priser[-1]
    kand = _bland(r, [(abs(glemt - P), "The last coupon is missing from the copy. In the final year the bond pays the coupon and "
                                       "the face value.")], [
        (abs(sum(CF) - P), "The later payments are added without discounting and compared with the price. Compare two prices "
                           "today."),
        (abs(FV - P), "This compares the price with the face value. A bond can trade away from par without any mispricing."),
        (abs(sum(CF) * priser[-1] / fz[-1] - P), "The longest zero is used for every payment. The coupons come earlier and need "
                                                 "zeros that mature earlier."),
        (abs(sum(priser) - P) if form == "ulike" else None, "One unit of each zero does not copy the bond. Match the amounts, not "
                                                            "the number of bonds."),
        (abs(sum(CF) * priser[0] / fz[0] - P), "The one-year zero is used for every payment. Later payments need later zeros."),
        (svar / 10 if FV == 1000 else None, "This is the gain per NOK 100 of face value. One bond has a face value of NOK 1&nbsp;000."),
        (svar * priser[-1] / fz[-1], "The gain is discounted from the last year. You receive it today, when you set up the trade."),
    ])
    feller = _velg(svar, kand, mind=0.09 if FV == 100 else 0.5)
    billig = gap > 0
    ut = " + ".join(f"{_et(rund(u, 6))} × {tall(p, 2 if form != 'rente' else 3)}" for u, p in zip(units, priser))
    if form == "rente":
        pv, _ = _summer([a * _df(v, t) for t, (a, v) in enumerate(zip(CF, y), 1)])
        kopitekst = f"{_ledd(CF, y)} = {tall(kopi, 3)}"
        steg3 = (f"<p><b>Step 2: the cost of the copy.</b> With yields you can value each payment directly: {_ledd(CF, y)} = {pv}. "
                 f"The copy costs {tall(kopi, 3)}.</p>")
    else:
        kopitekst = f"{ut} = {tall(kopi, 3)}"
        steg3 = (f"<p><b>Step 2: the units.</b> Payment over what one zero pays: "
                 + ", ".join(f"{_et(a)}/{tall(z)} = {_et(rund(u, 6))}" for a, z, u in zip(CF, fz, units))
                 + f".</p><p><b>Step 3: the cost of the copy.</b> {ut} = {tall(kopi, 3)}.</p>")
    kort = (f"<p><b>{_nok(svar)}.</b> The copy costs {kopitekst}. The bond trades at {tall(P, dpP)}. "
            f"{'Buy the bond and sell the copy' if billig else 'Sell the bond and buy the copy'}.</p>")
    siste = 3 if form == "rente" else 4
    full = (HVA_ARB
            + f"<p><b>Step 1: the payments.</b> {', '.join(f'{_et(a)} in year {t}' for t, a in enumerate(CF[:-1], 1))} and "
              f"{_et(CF[-1])} in year {n}, which is the last coupon plus the face value.</p>"
            + steg3
            + f"<p><b>Step {siste}: compare.</b> The bond at {tall(P, dpP)} is {'cheaper' if billig else 'more expensive'} than the copy, "
              f"so {'buy the bond and sell the copy' if billig else 'sell the bond and buy the copy'}.</p>"
            + _strøm_tabell(billig, P, units, priser, CF, dpP)
            + f"<p>You earn <b>{_nok(svar)}</b> today for each coupon bond.</p>"
              "<p><b>Check.</b> The columns for the later years sum to zero. If one of them does not, the units are wrong and the "
              "trade is not riskless.</p>"
              "<p><b>Remember:</b> copy, compare, buy cheap, sell dear. Show a table where only today is different from zero.</p>")
    return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=abs_))


# ---------------------------------------------------------------------------
# oblig-handel · Hvilke handler låser inn gevinsten (tekstsvar)
# ---------------------------------------------------------------------------
HVA_HANDEL = ("<p><b>When there is money to earn.</b> A coupon bond and zeros that pay the same amounts on the same dates are the same "
              "thing. Only if they cost different amounts can you buy the cheap one, sell the expensive one and keep the "
              "difference.</p>")


@familie("oblig-handel", tema="oblig", antall=10, tittel="Which trades exploit a mispriced bond",
         hjelp=hjelp3(
             "A coupon bond and the zeros that copy it should cost the same. Decide whether they do, which side is cheap and how "
             "many units each trade needs.",
             "Units of each zero = the bond's payment that year over the zero's face value. In the last year the payment is C + FV. "
             "Cost of the copy = Σ units × price. Buy the side that costs less and sell the side that costs more.",
             "<p><b>Step 1: the units.</b> Match every payment of the coupon bond, starting with the last year.</p>"
             "<p><b>Step 2: the cost.</b> Units times prices, added up.</p>"
             "<p><b>Step 3: the direction.</b> Compare the cost with the market price of the bond. If the two are equal, there is "
             "nothing to earn.</p>"
             "<p><b>Step 4: test the trade.</b> Money must come in today and every later year must net to zero.</p>"
             "<p><b>Watch out:</b> wrong units in the last year can turn the whole trade around.</p>"))
@_former("oblig-handel", 3 * [("billig", False)] + [("billig", True)] + 3 * [("dyr", False)] + [("dyr", True)]
         + 2 * [("riktig", False)])
def _(r, form):
    slag, ulike_pål = form
    n = 2 if ulike_pål else r.choice([2, 2, 3])
    if ulike_pål:
        FV = 100
        c = r.choice([4, 5, 6, 8, 12]) / 100
        C = c * FV
        z1 = r.choice(_pene(C, 0.1, 0.9))
        z2 = r.choice([z for z in _pene(C + FV, 1.1, 4.5) if z not in (55, z1)])
        fz = [z1, z2]
        y = _kurve(r, 2, 20, 45)
        priser = [rund(z1 * _df(y[0], 1), 2), rund(z2 * _df(y[1], 2), 2)]
    else:
        FV = r.choice([100, 1000, 1000])
        c = r.choice([4, 5, 6, 7, 8, 9]) / 100
        C = c * FV
        fz = [100] * n
        y = _kurve(r, n, 10, 32)
        priser = _nullpriser(y, 100, 2)
    CF = [C] * (n - 1) + [C + FV]
    units = [a / z for a, z in zip(CF, fz)]
    kopi = sum(u * p for u, p in zip(units, priser))
    glemt_u = units[:-1] + [FV / fz[-1]]
    glemt = sum(u * p for u, p in zip(glemt_u, priser))
    if slag == "riktig":
        P, dpP = rund(kopi, 2), 2
        if abs(P - kopi) > 1e-9:
            raise Avvis("prisen kan ikke treffe kopien på øret")
    else:
        # Gapet er mindre enn verdien av den siste kupongen når obligasjonen er billig. Da snur feilen handelen.
        rom = kopi - glemt
        g = r.choice([0.25, 0.35, 0.45, 0.55]) * rom if slag == "billig" else -r.choice([0.3, 0.4, 0.5]) * rom
        dpP = 0 if FV == 1000 else 2
        P = rund(kopi - g, 0 if FV == 1000 else 1)
        _stem(sum(rund(u * p, 3) for u, p in zip(units, priser)), kopi)
        if not 0.009 * P < abs(kopi - P) < 0.04 * P:
            raise Avvis("for liten forskjell")
    u_t = lambda u: _et(rund(u, 4), 0, 4)

    def handel(kjøp, uu):
        a, b = ("Buy", "sell") if kjøp else ("Sell", "buy")
        ledd = [f"{u_t(u)} {_ord(t)}-year" for t, u in enumerate(uu, 1)]
        return f"{a} 1 coupon bond, {b} " + (", ".join(ledd[:-1]) + " and " + ledd[-1] if len(ledd) > 1 else ledd[0]) + " zeros"
    if any(abs(u_t_ - v) > 5e-5 for u_t_, v in zip(units, [rund(u, 4) for u in units])) or \
            abs(rund(glemt_u[-1], 4) - glemt_u[-1]) > 5e-5:
        raise Avvis("antallet får for mange desimaler")
    ingen = "No trade: the coupon bond and its copy cost the same"
    f_snu = "This buys the expensive side and sells the cheap side. You would pay money today and get nothing back later."
    f_enh = ("The last coupon is missing in the units. In the final year the bond pays coupon plus face value, so this trade leaves "
             "one payment open.")
    f_begge = ("The copy leaves out the last coupon. That makes it look cheaper than it is and points the trade the wrong way.")
    f_enh2 = ("The direction is wrong and so are the units: the last payment is coupon plus face value.")
    f_ingen = "Add up the copy once more. The gap to the market price is much larger than rounding can explain."
    if slag == "riktig":
        alt = [R(ingen),
               F(handel(True, units), "You pay the same for the bond as you get for the zeros. The payments cancel, but nothing is "
                                      "left today."),
               F(handel(False, units), "You get the same for the bond as you pay for the zeros. The payments cancel, but nothing is "
                                       "left today."),
               F(handel(False, glemt_u), "The last coupon is missing in the units. The money you seem to earn today is what you owe "
                                         "in the final year.")]
    else:
        kjøp = slag == "billig"
        fjerde = r.random() < 0.5
        alt = [R(handel(kjøp, units)), F(handel(not kjøp, units), f_snu), F(handel(kjøp, glemt_u), f_enh)]
        alt.append(F(ingen, f_ingen) if fjerde else F(handel(not kjøp, glemt_u), f_begge if kjøp else f_enh2))
    bond = (f"A risk-free bond has a face value of {_nok(FV, 0)}, {_sats(c)} annual coupon and {_år(n)} left. The next coupon "
            f"comes in exactly one year. The bond trades at {_nok(P, dpP)}.")
    if ulike_pål:
        data = ("<p>Two risk-free zero-coupon bonds also trade.</p>"
                + _tab(["Zero-coupon bond", "Pays at maturity", "Price"],
                       [["One year", tall(z1), tall(priser[0], 2)], ["Two years", tall(z2), tall(priser[1], 2)]]))
    else:
        data = ("<p>Risk-free zero-coupon bonds with a face value of NOK 100 trade at these prices.</p>"
                + _løpetabell("Price", [tall(p, 2) for p in priser]))
    q = (f"<p>{bond}</p>{data}<p>You can buy and sell short any fraction of a bond without costs. Which trade gives you a riskless "
         "profit today, if there is one?</p>")
    ut = " + ".join(f"{u_t(u)} × {tall(p, 2)}" for u, p in zip(units, priser))
    gap = kopi - P
    if slag == "riktig":
        kort = (f"<p><b>No trade.</b> The copy costs {ut} = {tall(kopi, 2)}, exactly the price of the bond. Both sides are priced "
                "consistently.</p>")
        slutt = (f"<p><b>Step 3: compare.</b> The bond trades at {tall(P, 2)}, exactly what the copy costs. <b>There is no "
                 "arbitrage.</b> Any trade with matching units gives zero today and zero later.</p>"
                 "<p><b>Check.</b> The bond trades away from its face value, but that proves nothing. A coupon above the market yields "
                 "gives a price above par in a market without mispricing.</p>")
    else:
        kort = (f"<p><b>{'Buy the bond, sell the copy' if gap > 0 else 'Sell the bond, buy the copy'}.</b> The copy costs {ut} = "
                f"{tall(kopi, 3)}. The bond trades at {tall(P, dpP)}, so you keep {tall(abs(gap), 3)} today.</p>")
        slutt = (f"<p><b>Step 3: compare.</b> The bond trades at {tall(P, dpP)}, so the bond is {'cheap' if gap > 0 else 'expensive'}. "
                 f"<b>{'Buy it and sell the copy' if gap > 0 else 'Sell it and buy the copy'}.</b></p>"
                 + _strøm_tabell(gap > 0, P, units, priser, CF, dpP)
                 + f"<p><b>Check.</b> The later years sum to zero, so the profit of {_nok(abs(gap))} is yours whatever happens to "
                   "interest rates.</p>")
    full = (HVA_HANDEL
            + "<p><b>Step 1: the units.</b> Payment over what one zero pays: "
            + ", ".join(f"{_et(a)}/{tall(z)} = {u_t(u)}" for a, z, u in zip(CF, fz, units))
            + ". The last payment is coupon plus face value.</p>"
              f"<p><b>Step 2: the cost of the copy.</b> {ut} = {tall(kopi, 2 if slag == 'riktig' else 3)}.</p>"
            + slutt
            + "<p><b>Remember:</b> state every position with sign and units. That is what gives the points.</p>")
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# oblig-boot · Nullkupongrenten som ligger i en kupongobligasjon
# ---------------------------------------------------------------------------
HVA_BOOT = ("<p><b>What bootstrapping is.</b> Long zero-coupon bonds often do not trade, but coupon bonds do. A coupon bond is a "
            "package of zeros. If you know what the early payments are worth, you can take them out. What is left of the price "
            "belongs to the last payment alone. That last payment is a zero.</p>")


@familie("oblig-boot", tema="oblig", antall=8, tittel="Zero yields from coupon bonds (bootstrapping)",
         hjelp=hjelp3(
             "A coupon bond is a package of zeros. When you know the short zero yields, you can take out the early coupons and find "
             "the yield that belongs to the last payment.",
             "Rest = P<sub>0</sub> − the present value of the coupons before year n. The rest is the value of C + FV in year n, so "
             "y<sub>n</sub> = [(C + FV)/rest]<sup>1/n</sup> − 1. Not on the formula sheet.",
             "<p><b>Step 1: the known part.</b> Discount each coupon before the last year with its own zero yield. If a yield is "
             "missing, find it first from the shorter bond.</p>"
             "<p><b>Step 2: the rest.</b> Subtract these values from the price.</p>"
             "<p><b>Step 3: the last payment.</b> The rest is today's value of coupon plus face value. Treat it as a zero.</p>"
             "<p><b>Step 4: per year.</b> Divide the payment by the rest, take the root for the number of years and subtract "
             "1.</p>"
             "<p><b>Watch out:</b> the coupons you take out must be discounted, not subtracted in full.</p>"))
@_former("oblig-boot", ["rente", "rente", "to", "to", "pris"])
def _(r, form):
    FV = r.choice([100, 100, 1000])
    dp, dr = 2, 2 if FV == 100 else 1                        # vises med to desimaler, rundes til dr
    if form == "to":
        c1, c2 = r.choice([2, 3, 4, 5, 6]) / 100, r.choice([3, 4, 5, 6, 7, 8]) / 100
        if c1 == c2:
            raise Avvis("like kuponger")
        y = _kurve(r, 2, 15, 40)
        C1, C2 = c1 * FV, c2 * FV
        P1 = rund((C1 + FV) * _df(y[0], 1), dr)
        P2 = rund(C2 * _df(y[0], 1) + (C2 + FV) * _df(y[1], 2), dr)
        y1 = (C1 + FV) / P1 - 1
        pv1 = C2 / (1 + y1)
        rest = P2 - pv1
        svar = sqrt((C2 + FV) / rest) - 1
        _stem(C2 / rund(1 + y1, 5), pv1)
        _stem((sqrt((C2 + FV) / rund(P2 - rund(pv1, 3), 3)) - 1) * 100, svar * 100)
        q = (f"<p>No zero-coupon bonds trade in this market, but two risk-free coupon bonds with a face value of {_nok(FV, 0)} do. "
             "Coupons are paid once a year, the next time in exactly one year.</p>"
             + _tab(["Bond", "Coupon rate", "Price"], [["One year left", _ep(c1), tall(P1, dp)], ["Two years left", _ep(c2), tall(P2, dp)]])
             + "<p>What is the two-year zero-coupon yield, y<sub>2</sub>?</p>")
        kand = _bland(r, [(sqrt((C2 + FV) / P2) - 1, "The first coupon is still in the price. Take out its value before you "
                                                     "solve for the last payment.")], [
            (sqrt(FV / rest) - 1, "The last payment is coupon plus face value, not the face value alone."),
            ((C2 + FV) / rest - 1, "This is the return over both years. Take the square root to get a yearly rate."),
            (y1, "This is the one-year zero yield from the shorter bond. It is only the first step."),
            (c2, "This is the coupon rate of the longer bond. A coupon rate is not a yield."),
        ])
        feller = _velg(svar, kand, mind=0.0009)
        kort = (f"<p><b>{_pct(svar)}.</b> The one-year bond gives y<sub>1</sub> = {_et(C1 + FV)}/{tall(P1, dp)} − 1 = {_pct(y1)}. The "
                f"rest of the two-year price is {tall(P2, dp)} − {tall(pv1, 3)} = {tall(rest, 3)}, the value of {_et(C2 + FV)} in year "
                "2.</p>")
        full = (HVA_BOOT
                + f"<p><b>Step 1: the one-year yield.</b> The one-year bond has one payment left, {_et(C1 + FV)}. y<sub>1</sub> = "
                  f"{_et(C1 + FV)}/{tall(P1, dp)} − 1 = {_pct(y1)}.</p>"
                  f"<p><b>Step 2: take out the first coupon.</b> The two-year bond pays {_et(C2)} in year 1. That is worth {_et(C2)}/"
                  f"{tall(1 + y1, 5)} = {tall(pv1, 3)} today.</p>"
                  f"<p><b>Step 3: the rest.</b> {tall(P2, dp)} − {tall(pv1, 3)} = {tall(rest, 3)}. This is today's price of "
                  f"{_et(C2 + FV)} in year 2.</p>"
                  f"<p><b>Step 4: per year.</b> y<sub>2</sub> = ({_et(C2 + FV)}/{tall(rest, 3)})<sup>1/2</sup> − 1 = <b>{_pct(svar)}</b>."
                  "</p>"
                  f"<p><b>Check.</b> Price the bond with both yields: {tall(pv1, 3)} + {_et(C2 + FV)}/{tall(1 + svar, 5)}<sup>2</sup> = "
                  f"{tall(pv1 + (C2 + FV) / rund(1 + svar, 5) ** 2, dp)}, the market price.</p>"
                  "<p><b>Remember:</b> work from the short end. Each bond gives you one new zero yield.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    n = r.choice([2, 3, 3, 4])
    c = r.choice([2, 3, 4, 5, 6, 7]) / 100
    C = c * FV
    y = _kurve(r, n, 14, 34)
    P = rund(sum(C * _df(v, t) for t, v in enumerate(y, 1)) + FV * _df(y[-1], n), dr)
    kjent = [C * _df(v, t) for t, v in enumerate(y[:-1], 1)]
    rest = P - sum(kjent)
    yn = ((C + FV) / rest) ** (1 / n) - 1
    leddene, ksum = _summer(kjent)
    _stem((((C + FV) / rund(P - ksum, 3)) ** (1 / n) - 1) * 100, yn * 100)
    _stem(100 * rund(P - ksum, 3) / (C + FV), 100 * rest / (C + FV))
    kjente = _ledd([C] * (n - 1), y[:-1])
    sumtekst = f"{kjente} = {leddene}" + (f" = {tall(ksum, 3)}" if n > 2 else "")
    kurve_t = _løpetabell("Yield", [_ep(v, 1) for v in y[:-1]] + ["?"])
    innl = (f"<p>The table shows risk-free zero-coupon yields. No {_ord(n)}-year zero-coupon bond trades, but a {_ord(n)}-year risk-free "
            f"bond with {_sats(c)} annual coupon and a face value of {_nok(FV, 0)} trades at {_nok(P, dp)}. "
            f"The next coupon comes in exactly one year.</p>{kurve_t}")
    if form == "rente":
        svar = yn
        kand = _bland(r, [(((C + FV) / P) ** (1 / n) - 1, "The early coupons are still in the price. Take out their value first.")], [
            ((FV / rest) ** (1 / n) - 1, "The last payment is coupon plus face value, not the face value alone."),
            ((C + FV) / rest - 1, "This is the return over all the years together. Take the root to get a yearly rate."),
            (((C + FV) / (P - (n - 1) * C)) ** (1 / n) - 1, "The early coupons are subtracted in full. They come in the future, so "
                                                            "subtract their present value."),
            (((C + FV) / rest) ** (1 / (n - 1)) - 1 if n > 2 else None, "The root is one year too short. The last payment comes in "
                                                                       "the final year."),
            (y[-2], "This is the last yield in the table. The curve does not stop there."),
        ])
        feller = _velg(svar, kand, mind=0.0009)
        q = innl + f"<p>What is the {_ord(n)}-year zero-coupon yield, y<sub>{n}</sub>?</p>"
        kort = (f"<p><b>{_pct(svar)}.</b> The early coupons are worth {tall(ksum, 3)}. The rest, {tall(P, dp)} − {tall(ksum, 3)} = "
                f"{tall(P - ksum, 3)}, is the value of {_et(C + FV)} in year {n}. y<sub>{n}</sub> = ({_et(C + FV)}/{tall(P - ksum, 3)})"
                f"<sup>1/{n}</sup> − 1.</p>")
        siste = (f"<p><b>Step 3: per year.</b> The rest grows to {_et(C + FV)} in {_år(n)}: y<sub>{n}</sub> = ({_et(C + FV)}/"
                 f"{tall(P - ksum, 3)})<sup>1/{n}</sup> − 1 = <b>{_pct(svar)}</b>.</p>")
        ts, vis = tallsvar(**SKALA), _pct
        husk = "take out the early coupons at their present value, then treat the last payment as a zero."
    else:
        svar = 100 * rest / (C + FV)
        kand = _bland(r, [(100 * P / (C + FV), "The early coupons are still in the price. Take out their value first.")], [
            (100 * rest / FV, "The rest is divided by the face value alone. The last payment also contains a coupon."),
            (100 * (P - (n - 1) * C) / (C + FV), "The early coupons are subtracted in full. They come in the future, so subtract their "
                                                 "present value."),
            (rest if FV == 100 else rest / 10, "This is the value of the whole last payment. A zero that pays NOK 100 is a smaller "
                                               "piece of it."),
            (100 * _df(y[-2], n - 1) if n > 2 else 100 * _df(y[-2], 1), "This is the price of the zero that matures one year "
                                                                        "earlier."),
            (100.0, "This is the face value. Money that comes in the future costs less today."),
            (100 * P / FV, "This is the price of the coupon bond per 100 of face value. A zero has no coupons, so it costs less."),
        ])
        _entydig(svar, kand)
        feller = _velg(svar, kand)
        q = innl + f"<p>What should a {_ord(n)}-year zero-coupon bond with a face value of NOK 100 cost today?</p>"
        kort = (f"<p><b>{_nok(svar)}.</b> The early coupons are worth {tall(ksum, 3)}, so {_et(C + FV)} in year {n} costs {tall(P, dp)} − "
                f"{tall(ksum, 3)} = {tall(P - ksum, 3)}. A payment of 100 costs 100/{_et(C + FV)} of that.</p>")
        siste = (f"<p><b>Step 3: scale to 100.</b> {_et(C + FV)} kroner in year {n} cost {tall(P - ksum, 3)}. So 100 kroner cost 100 × "
                 f"{tall(P - ksum, 3)}/{_et(C + FV)} = <b>{_nok(svar)}</b>. The yield is {_pct(yn)}.</p>")
        ts, vis = tallsvar(enhet="NOK", rel=0.002), _nok
        husk = "the rest over the last payment is the discount factor for that year."
    full = (HVA_BOOT
            + f"<p><b>Step 1: the early coupons.</b> The bond pays {_et(C)} in each year before the last. With the known yields: "
              f"{sumtekst}.</p>"
              f"<p><b>Step 2: the rest.</b> {tall(P, dp)} − {tall(ksum, 3)} = {tall(P - ksum, 3)}. This is today's value of the last "
              f"payment, {_et(C)} + {tall(FV)} = {_et(C + FV)}.</p>"
            + siste
            + f"<p><b>Check.</b> The new yield is {_pct(yn)}, a little above the last known one ({_ep(y[-2], 1)}). That fits a curve that "
              "slopes upward.</p>"
              f"<p><b>Remember:</b> {husk}</p>")
    return sporsmal(q, _alt(svar, feller, vis), kort, full, tall=ts)


# ---------------------------------------------------------------------------
# oblig-pari · Kupongrenten som gir pari kurs
# ---------------------------------------------------------------------------
@familie("oblig-pari", tema="oblig", antall=8, tittel="The coupon rate that makes a bond sell at par",
         hjelp=hjelp3(
             "A new bond is issued at par when its price equals its face value. The zero curve decides which coupon rate does "
             "that.",
             "FV = C × (DF<sub>1</sub> + … + DF<sub>n</sub>) + FV × DF<sub>n</sub>. Solve for the coupon rate: C/FV = (1 − "
             "DF<sub>n</sub>)/(DF<sub>1</sub> + … + DF<sub>n</sub>). DF<sub>t</sub> = 1/(1 + y<sub>t</sub>)<sup>t</sup>, or zero price "
             "over face value. Not on the formula sheet.",
             "<p><b>Step 1: the discount factors.</b> One for each year, from the yields or the zero prices.</p>"
             "<p><b>Step 2: the sum.</b> Add them. That is the value of one krone every year.</p>"
             "<p><b>Step 3: what the coupons must cover.</b> The face value at the end is worth less than the face value today. The "
             "coupons must fill the gap.</p>"
             "<p><b>Step 4: divide.</b> The gap divided by the sum gives the coupon per krone of face value.</p>"
             "<p><b>Watch out:</b> the answer lies close to the longest yield, but it is not equal to it unless the curve is "
             "flat.</p>"))
@_former("oblig-pari", [("rente", False), ("rente", False), ("pris", False), ("pris", False),
                       ("rente", True), ("pris", True)])
def _(r, form):
    n = r.choice([3, 4, 4, 5])
    y = _kurve(r, n, 12, 28, (4, 5, 6, 7))
    fra_pris, i_kroner = form[0] == "pris", form[1]
    zp = _nullpriser(y, 100, 2)
    df = [p / 100 for p in zp] if fra_pris else [_df(v, t) for t, v in enumerate(y, 1)]
    par = (1 - df[-1]) / sum(df)
    yn = df[-1] ** (-1 / n) - 1
    # Parikupongen ligger tett under yn. Toleransen er strammere enn ellers, så yn ikke godtas som svar.
    # Diskonteringsfaktorer rundet til tre desimaler skal fortsatt gi rett.
    df3 = [rund(d, 3) for d in df]
    if yn - par < 0.00026 or abs((1 - df3[-1]) / sum(df3) - par) > 0.00018:
        raise Avvis("svaret kan ikke skilles fra den lengste renten")
    snitt = sum(d ** (-1 / t) - 1 for t, d in enumerate(df, 1)) / n
    hvem = r.choice(["Nordhavn Municipality", "Fjellgard Hydro", "The city of Lerkelund", "Havbris Telecom", "Solvang Dairies"])
    data = (_løpetabell("Price", [tall(p, 2) for p in zp]) if fra_pris else
            _løpetabell("Yield", [_ep(v, 1) for v in y]))
    kilde = ("Zero-coupon bonds with a face value of NOK 100 and the same risk trade at these prices." if fra_pris else
             "The table shows the zero-coupon yields for bonds with the same risk.")
    M = r.choice([200, 300, 400, 500, 800]) if i_kroner else 1
    e = M if i_kroner else 1
    svar = par * e
    q = (f"<p>{hvem} will borrow {'NOK ' + tall(M) + ' million' if i_kroner else 'money'} today by issuing a {_ord(n)}-year bond with annual "
         f"coupons. The bond must be sold at par. {kilde}</p>{data}"
         + (f"<p>What will the yearly coupon payment be, in NOK million?</p>" if i_kroner else
            "<p>Which coupon rate must the bond have? Round only at the end, to at least two decimals in the percentage.</p>"))
    kand = _bland(r, [(yn * e, f"This uses the {_ord(n)}-year zero yield. It belongs to the last payment only. The coupons come "
                               "earlier, when the yields are lower.")], [
        (snitt * e, "This uses the plain average of the zero yields. The last year carries almost all of the money and must weigh "
                    "more."),
        ((1 - df[-1]) / n * e, "The gap is split over the years as if all coupons were worth full value today. Divide by the sum of "
                               "the discount factors."),
        ((1 - df[-1]) * e, "This is the whole gap between par and the value of the face value. It must be spread over all the "
                           "coupons."),
        ((1 / df[-1] - 1) / n * e, "The total growth to the last year is split evenly. That ignores interest on interest and the "
                                   "earlier coupons."),
        ((df[0] ** -1 - 1) * e, "This uses the one-year yield. The bond runs longer than that."),
    ])
    feller = _velg(svar, kand, mind=0.0009 * e if not i_kroner else 0.0)
    dfl = [tall(d, 4 if fra_pris else 5) for d in df]
    s5 = rund(sum(rund(d, 5) for d in df), 5)
    d1 = tall(1 - rund(df[-1], 5), 4 if fra_pris else 5)
    st = tall(s5, 4 if fra_pris else 5)
    _stem(rund(1 - rund(df[-1], 5), 5) / s5 * 100, par * 100)
    vis = (lambda v: "NOK" + NBSP + tall(v, 3) + NBSP + "million") if i_kroner else _pct
    kort = (f"<p><b>{vis(svar)}.</b> The discount factors sum to {st}. The coupon rate is (1 − {dfl[-1]})/{st} = {d1}/{st} = {_pct(par)}"
            + (f". Times {tall(M)} million." if i_kroner else ".") + "</p>")
    C1000 = rund(1000 * par, 3)
    pris = sum(C1000 * d for d in df) + 1000 * df[-1]
    full = ("<p><b>What par means.</b> A bond sells at par when investors pay exactly the face value. Then the coupons give a fair "
            "return on their own, with no gain or loss on the price. If the coupon were lower, buyers would demand a discount. If it "
            "were higher, they would pay a premium.</p>"
            f"<p><b>Step 1: the discount factors.</b> "
            + ("Price over face value: " if fra_pris else "1/(1 + y<sub>t</sub>)<sup>t</sup>: ")
            + ", ".join(dfl[:-1]) + f" and {dfl[-1]}.</p>"
            f"<p><b>Step 2: their sum.</b> {' + '.join(dfl)} = {st}. One krone every year is worth this much today.</p>"
            f"<p><b>Step 3: the gap.</b> One krone of face value in year {n} is worth {dfl[-1]}. To reach a price of 1, the coupons must be "
            f"worth 1 − {dfl[-1]} = {d1}.</p>"
            f"<p><b>Step 4: divide.</b> The coupon rate is {d1}/{st} = {_pct(par) if i_kroner else '<b>' + _pct(par) + '</b>'}."
            + (f" On {tall(M)} million that is <b>{vis(svar)}</b> a year." if i_kroner else "") + "</p>"
            f"<p><b>Check.</b> Price a bond with a face value of 1&nbsp;000 and a coupon of {tall(C1000, 3)}: {tall(C1000, 3)} × {st} + 1&nbsp;000 × "
            f"{dfl[-1]} = {tall(pris, 1)}. The bond sells at par.</p>"
            f"<p><b>Remember:</b> (1 − last discount factor)/(sum of all discount factors). With an upward curve the par coupon lies a "
            f"little below y<sub>{n}</sub>.</p>")
    return sporsmal(q, _alt(svar, feller, vis), kort, full,
                    tall=tallsvar(enhet="NOK million", abs=rund(0.0002 * M, 3)) if i_kroner else
                    tallsvar(skala=100, enhet="%", abs=0.02))


# ---------------------------------------------------------------------------
# oblig-konkurs · Obligasjon med konkursrisiko, ett år
# ---------------------------------------------------------------------------
@familie("oblig-konkurs", tema="oblig", antall=9, tittel="Bond with default risk: price, yield and expected return",
         hjelp=hjelp3(
             "The bond promises one amount, but you expect less because the issuer may default. Keep the promised payment and the "
             "expected payment apart.",
             "Expected payment = (1 − p) × FV + p × recovery × FV. Price: P<sub>0</sub> = expected payment/(1 + r<sub>f</sub> + risk "
             "premium). Yield: YTM = FV/P<sub>0</sub> − 1. Expected return: E(r) = expected payment/P<sub>0</sub> − 1. Not on the formula "
             "sheet.",
             "<p><b>Step 1: the expected payment.</b> Weight the payment without default and the payment in default by their "
             "probabilities.</p>"
             "<p><b>Step 2: the price.</b> Discount the expected payment at the expected return investors demand: the risk-free rate "
             "plus the premium.</p>"
             "<p><b>Step 3: yield or expected return.</b> The yield compares the price with the <i>promised</i> payment. The expected "
             "return compares it with the <i>expected</i> payment.</p>"
             "<p><b>Watch out:</b> recovery is what you get back, not what you lose.</p>"))
@_former("oblig-konkurs", ["pris", "ytm", "ytm", "forventet"])
def _(r, form):
    FV = r.choice([100, 1000, 1000])
    p = r.choice([5, 6, 8, 10, 12, 15, 20]) / 100
    rec = r.choice([30, 35, 40, 60, 65, 70]) / 100
    rf = r.choice([20, 25, 30, 35, 40]) / 1000
    prem = r.choice([10, 15, 20, 25, 30]) / 1000
    hvem = r.choice(["Nordhavn Ferries", "Lerkelund Rail", "Solvang Dairies", "Tindra Mining", "Havbris Telecom"])
    E = ((1 - p) + p * rec) * FV
    P = E / (1 + rf + prem)
    er = f"{_ep(rf)} + {_ep(prem)}"
    hendelse = (f"The probability of default is {_ep(p)}. In default, bondholders get {_ep(rec)} of the face value on the maturity date.")
    if form == "pris":
        svar = P
        q = (f"<p>{hvem} has issued a one-year zero-coupon bond with a face value of {_nok(FV, 0)}. {hendelse} The risk-free rate is "
             f"{_ep(rf, 1)} and investors demand a risk premium of {_ep(prem, 1)} on the bond.</p>"
             "<p>What is the price of the bond today?</p>")
        kand = _bland(r, [(FV / (1 + rf + prem), "The promised payment is discounted. You must first allow for the chance that you get "
                                                "less.")], [
            (E / (1 + rf), "The expected payment is discounted at the risk-free rate. Investors demand a premium for this bond."),
            (((1 - p) + p * (1 - rec)) * FV / (1 + rf + prem), "The recovery rate is read as the loss. It is the share you get "
                                                               "back."),
            ((1 - p) * FV / (1 + rf + prem), "The payment in default is left out. Bondholders still get something back."),
            (E, "This is the expected payment in one year. It has not been discounted to today."),
            (FV / (1 + rf), "This is the price of a bond that cannot default."),
        ])
        feller = _velg(svar, kand)
        kort = (f"<p><b>{_nok(svar)}.</b> The expected payment is {_et(1 - p)} × {tall(FV)} + {_et(p)} × {tall(rec * FV)} = {_et(E)}. "
                f"Discount at {er} = {_ep(rf + prem)}.</p>")
        siste = (f"<p><b>Step 2: discount.</b> Investors demand {er} = {_ep(rf + prem)} on average. P<sub>0</sub> = {_et(E)}/"
                 f"{_et(1 + rf + prem)} = <b>{_nok(svar)}</b>.</p>"
                 f"<p><b>Check.</b> The promised yield is {tall(FV)}/{tall(P, 3)} − 1 = {_pct(FV / P - 1)}. It must be above "
                 f"{_ep(rf + prem)}, because it counts the full face value as certain.</p>")
        ts, vis = tallsvar(enhet="NOK", rel=0.002), _nok
    elif form == "ytm":
        svar = FV / P - 1
        _stem((FV / rund(P, 3) - 1) * 100, svar * 100)
        q = (f"<p>{hvem} has issued a one-year zero-coupon bond with a face value of {_nok(FV, 0)}. {hendelse} The risk-free rate is "
             f"{_ep(rf, 1)} and investors demand a risk premium of {_ep(prem, 1)} on the bond, so it is priced to give that expected "
             "return.</p><p>What is the bond's yield to maturity?</p>")
        kand = _bland(r, [(rf + prem, "This is the expected return. The yield is calculated from the promised payment, which is "
                                      "higher than the expected one.")], [
            (FV / E - 1, "This compares the promised payment with the expected one. Use the price, which is lower because of the "
                         "discounting."),
            (rf + prem + p, "The whole default probability is added to the expected return. In default you still get something back."),
            (FV / ((1 - p) + p * (1 - rec)) / FV * (1 + rf + prem) - 1, "The recovery rate is read as the loss. It is the share you "
                                                                       "get back."),
            (FV / ((1 - p) * FV / (1 + rf + prem)) - 1, "The payment in default is left out of the price. Bondholders still get "
                                                        "something back."),
            (FV / (E / (1 + rf)) - 1, "The bond is priced at the risk-free rate. Investors demand a premium on top of it."),
        ])
        feller = _velg(svar, kand, mind=0.0009)
        kort = (f"<p><b>{_pct(svar)}.</b> The expected payment is {_et(E)} and the price is {_et(E)}/{_et(1 + rf + prem)} = {tall(P, 3)}. The "
                f"yield uses the promised payment: {tall(FV)}/{tall(P, 3)} − 1.</p>")
        siste = (f"<p><b>Step 2: the price.</b> Investors demand {er} = {_ep(rf + prem)} on average: P<sub>0</sub> = {_et(E)}/"
                 f"{_et(1 + rf + prem)} = {tall(P, 3)}.</p>"
                 f"<p><b>Step 3: the yield.</b> The yield pretends that the full face value is paid: {tall(FV)}/{tall(P, 3)} − 1 = "
                 f"<b>{_pct(svar)}</b>.</p>"
                 f"<p><b>Check.</b> The yield is above the expected return of {_ep(rf + prem)}. The gap pays for the losses in default. For a "
                 "bond that cannot default the two are equal.</p>")
        ts, vis = tallsvar(**SKALA), _pct
    else:
        Pv = rund(P * r.choice([0.985, 0.99, 1.0, 1.005]), 0 if FV == 1000 else 1)
        svar = E / Pv - 1
        if not 0.028 <= svar <= 0.09:
            raise Avvis("forventet avkastning utenfor det rimelige")
        q = (f"<p>{hvem} has issued a one-year zero-coupon bond with a face value of {_nok(FV, 0)}. The bond trades at "
             f"{_nok(Pv, 0 if FV == 1000 else 2)}. {hendelse}</p><p>What is the expected return on the bond?</p>")
        kand = _bland(r, [(FV / Pv - 1, "This is the yield to maturity. It assumes that the full face value is always paid.")], [
            (((1 - p) + p * (1 - rec)) * FV / Pv - 1, "The recovery rate is read as the loss. It is the share you get back."),
            ((1 - p) * FV / Pv - 1, "The payment in default is left out. Bondholders still get something back."),
            ((FV / Pv - 1) * (1 - p), "The yield is multiplied by the chance of no default. That forgets that you lose part of the money "
                                      "you put in when the issuer defaults."),
            (FV / Pv - 1 - p, "The default probability is subtracted from the yield. You do not lose everything in default."),
        ])
        feller = _velg(svar, kand, mind=0.0009)
        dpv = 0 if FV == 1000 else 2
        kort = (f"<p><b>{_pct(svar)}.</b> The expected payment is {_et(1 - p)} × {tall(FV)} + {_et(p)} × {tall(rec * FV)} = {_et(E)}. Divide by "
                f"the price of {tall(Pv, dpv)} and subtract 1.</p>")
        siste = (f"<p><b>Step 2: the expected return.</b> E(r) = {_et(E)}/{tall(Pv, dpv)} − 1 = <b>{_pct(svar)}</b>.</p>"
                 f"<p><b>Check.</b> The yield to maturity is {tall(FV)}/{tall(Pv, dpv)} − 1 = {_pct(FV / Pv - 1)}. It must be higher, because it "
                 "counts the promised payment as certain.</p>")
        ts, vis = tallsvar(**SKALA), _pct
    full = ("<p><b>Promised is not expected.</b> The issuer promises the face value. If there is a chance of default, the average payment "
            "is lower. Investors know this, so they pay less today. That pushes the yield up, but the yield is only what you earn if "
            "nothing goes wrong.</p>"
            f"<p><b>Step 1: the expected payment.</b> With probability {_ep(1 - p)} you get {tall(FV)}. With probability {_ep(p)} you get "
            f"{_ep(rec)} of it, {tall(rec * FV)}. On average: {_et(1 - p)} × {tall(FV)} + {_et(p)} × {tall(rec * FV)} = {_et(E)}.</p>"
            + siste +
            "<p><b>Remember:</b> yield from the promised payment, expected return from the expected payment. The formulas are not on the "
            "formula sheet.</p>")
    return sporsmal(q, _alt(svar, feller, vis), kort, full, tall=ts)


# ---------------------------------------------------------------------------
# oblig-repo · Gjenkjøpsavtale (høsteksamen 2018 og 2024)
# ---------------------------------------------------------------------------
HVA_REPO = ("<p><b>What a repo is.</b> A company that needs cash sells a bill today and agrees to buy it back later at a fixed price. "
            "In practice it is a loan with the bill as security. The gap between the two prices is the interest. All rates are "
            "simple annual rates, as for bills.</p>")


@familie("oblig-repo", tema="oblig", antall=8, tittel="Repo: what the loan costs",
         hjelp=hjelp3(
             "A repo is a loan with a bill as security: sell today, buy back later at an agreed price. The gap between the prices is "
             "the interest on the loan.",
             "Repurchase price = FV/(1 + r<sub>rep</sub> × the time the bill has left then). Sale price today = repurchase price/(1 + "
             "r<sub>lender</sub> × the length of the repo). Simple annual rate of the loan = (repurchase price/sale price − 1)/length in "
             "years. Not on the formula sheet.",
             "<p><b>Step 1: the timeline.</b> Mark today, the repurchase date and the date the bill matures. The loan lasts from today "
             "to the repurchase.</p>"
             "<p><b>Step 2: the repurchase price.</b> If it is not given, price the bill on that date with the time that is left "
             "then.</p>"
             "<p><b>Step 3: the sale price.</b> The lender pays an amount today that grows to the repurchase price at the lender's "
             "rate.</p>"
             "<p><b>Step 4: the interest.</b> Repurchase price minus sale price. As a rate, divide by the sale price and scale to a "
             "year.</p>"
             "<p><b>Watch out:</b> the time to maturity of the bill is not the length of the loan.</p>"))
@_former("oblig-repo", ["rate", "kost", "marked"])
def _(r, form):
    hvem = r.choice(["Tindra Mining", "Havbris Telecom", "Solvang Dairies", "Nordhavn Ferries", "Lerkelund Rail"])
    F_ = r.choice([5, 8, 10, 20, 25]) * 1_000_000
    if form == "rate":
        τ_d = r.choice([30, 45, 60, 73, 90])
        T_d = τ_d + r.choice([60, 90, 120, 150])
        rl = r.randrange(38, 66) / 1000
        S = rund(F_ / (1 + 0.045 * T_d / 365), -4)
        B = rund(S * (1 + rl * τ_d / 365), -3)
        t = τ_d / 365
        svar = (B / S - 1) / t
        q = (f"<p>{hvem} needs cash and enters into a repo. It sells a bill for {_nok(S, 0)} today and agrees to buy it back for "
             f"{_nok(B, 0)} in {τ_d} days. The bill has a face value of {_nok(F_, 0)} and matures in {T_d} days. Use 365 days in a "
             f"year.</p><p>Which simple annual interest rate does {hvem} pay on this loan?</p>")
        kand = _bland(r, [(B / S - 1, f"This is the interest for {τ_d} days. Scale it to a year.")], [
            ((B / S - 1) * 365 / T_d, "The interest is scaled with the time to the maturity of the bill. The loan ends when the bill is "
                                      "bought back."),
            ((F_ / S - 1) * 365 / T_d, "This is the return from holding the bill to maturity. The company borrows only until the "
                                       "repurchase."),
            ((F_ / S - 1) * 365 / τ_d, "The face value is used as the amount paid back. The company pays the agreed repurchase price."),
            ((B - S) / F_ * 365 / τ_d, "The interest is divided by the face value. The loan is the cash the company gets today."),
            ((B / S) ** (365 / τ_d) - 1, "The rate is compounded. The question asks for a simple rate."),
        ])
        feller = _velg(svar, kand, mind=0.0009)
        _stem(rund(B / S - 1, 6) * 365 / τ_d * 100, svar * 100)
        kort = (f"<p><b>{_pct(svar)}.</b> The interest is {tall(B)} − {tall(S)} = {tall(B - S)}. Over the sale price it is "
                f"{_pct(B / S - 1, 4)} for {τ_d} days. Times 365/{τ_d} gives the annual rate.</p>")
        full = (HVA_REPO
                + f"<p><b>Step 1: the interest.</b> The company gets {tall(S)} and pays back {tall(B)}. The difference is {tall(B - S)}.</p>"
                  f"<p><b>Step 2: the return for the period.</b> {tall(B - S)}/{tall(S)} = {_pct(B / S - 1, 4)} in {τ_d} days.</p>"
                  f"<p><b>Step 3: per year.</b> {_pct(B / S - 1, 4)} × 365/{τ_d} = <b>{_pct(svar)}</b>.</p>"
                  f"<p><b>Check.</b> {tall(S)} × (1 + {_pct(svar)} × {τ_d}/365) = {tall(rund(S * (1 + rund(svar, 5) * t), -3))}, the repurchase "
                  "price to the nearest thousand. The face value and the maturity of the bill are not needed: they matter for how safe the "
                  "loan is, not for its rate.</p>"
                  "<p><b>Remember:</b> interest over the cash you receive, scaled to a year with the length of the repo.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**SKALA))

    τ = r.choice([0.2, 0.25, 0.3, 0.4, 0.5])
    igjen = r.choice([0.2, 0.25, 0.3, 0.4, 0.5])
    T = rund(τ + igjen, 2)
    if T > 0.95:
        raise Avvis("sertifikatet skal være kortere enn ett år")
    if form == "kost":
        r_rep = r.randrange(38, 62) / 1000
        rl = r_rep - r.choice([3, 4, 5, 6, 7]) / 1000
        B = F_ / (1 + r_rep * igjen)
        S = B / (1 + rl * τ)
        svar = B - S
        q = (f"<p>{hvem} needs cash and enters into a repo. It sells a bill with a face value of {_nok(F_, 0)} that matures in {_et(T)} years "
             f"and buys it back in {_et(τ)} years. The repurchase price is the bill's price on that date at a simple annual rate of "
             f"{_ep(r_rep, 1)}. The lender demands a simple annual return of {_ep(rl, 1)} for the time of the repo.</p>"
             f"<p>How much interest does {hvem} pay for the loan? That is the repurchase price minus the sale price.</p>")
        kand = _bland(r, [
            (F_ - F_ / (1 + rl * τ), "The bill is bought back at face value. It has not matured yet, so its price is lower then.")], [
            (B * rl, "This is interest for a whole year. The loan is shorter."),
            (B - B / (1 + r_rep * τ), "The lender's return is calculated with the rate that sets the repurchase price. The lender has a "
                                      "separate demand."),
            (F_ / (1 + r_rep * τ) - F_ / (1 + r_rep * τ) / (1 + rl * τ) if abs(igjen - τ) > 0.04 else None,
             "The repurchase price uses the length of the repo. Use the time the bill has left after the repurchase."),
            (F_ - S, "This runs all the way to the face value. The loan ends at the repurchase."),
            (B - B / (1 + rl * T), "The lender's interest runs until the bill matures. The loan ends at the repurchase."),
        ])
        feller = _velg(svar, kand)
        B0, S0 = rund(B), rund(S)
        _stem(B0 - S0, svar, 0)
        kort = (f"<p><b>{_nok(svar, 0)}.</b> Repurchase price: {tall(F_)}/(1 + {_ep(r_rep, 1)} × {_et(igjen)}) = {tall(B0)}. Sale price: "
                f"{tall(B0)}/(1 + {_ep(rl, 1)} × {_et(τ)}) = {tall(S0)}.</p>")
        full = (HVA_REPO
                + f"<p><b>Step 1: the timeline.</b> The loan lasts {_et(τ)} years. When it ends, the bill has {_et(T)} − {_et(τ)} = "
                  f"{_et(igjen)} years left.</p>"
                  f"<p><b>Step 2: the repurchase price.</b> {tall(F_)}/(1 + {_ep(r_rep, 1)} × {_et(igjen)}) = {tall(B0)}.</p>"
                  f"<p><b>Step 3: the sale price today.</b> The lender must earn {_ep(rl, 1)} × {_et(τ)} = {_ep(rl * τ)} on what she pays: "
                  f"{tall(B0)}/(1 + {_ep(rl * τ)}) = {tall(S0)}.</p>"
                  f"<p><b>Step 4: the interest.</b> {tall(B0)} − {tall(S0)} = <b>{_nok(B0 - S0, 0)}</b>.</p>"
                  f"<p><b>Check.</b> {tall(B0 - S0)}/{tall(S0)} = {_pct((B0 - S0) / S0)} for the period. Divided by {_et(τ)} it is "
                  f"{_ep(rl, 1)} per year, the lender's demand. The exam asks for exactly this confirmation.</p>"
                  "<p><b>Remember:</b> first the price on the repurchase date, then back to today at the lender's rate.</p>")
        return sporsmal(q, _alt(svar, feller, lambda v: _nok(v, 0)), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=2))

    # marked: selger til dagens markedspris, motparten skal ha markedsrenten for lånets lengde (høst 2018)
    r_k = r.randrange(24, 46) / 1000
    r_l = r_k + r.choice([4, 5, 6, 8, 10]) / 1000
    P = F_ / (1 + r_l * T)
    svar = P * r_k * τ
    q = (f"<p>{hvem} owns a government bill with a face value of {_nok(F_, 0)} and {_et(T)} years to maturity. It needs cash for {_et(τ)} "
         f"years. It sells the bill at today's market price and agrees to buy it back in {_et(τ)} years. There is no risk that it fails to do "
         f"so, so the lender earns the market rate for that period. Simple annual rates are {_ep(r_k, 1)} for {_et(τ)} years and "
         f"{_ep(r_l, 1)} for {_et(T)} years.</p>"
         f"<p>How much interest does {hvem} pay for the loan? That is the repurchase price minus the sale price.</p>")
    kand = _bland(r, [(P * r_l * τ, "The lender gets the rate of the longer bill. She only lends for the time of the repo, so she earns the "
                                    "rate for that period.")], [
        (F_ - P, "This runs all the way to the face value. The bill is bought back before it matures."),
        (P * r_k, "This is interest for a whole year. The loan is shorter."),
        (F_ * r_k * τ, "The interest is calculated on the face value. The loan is the cash the company gets today."),
        (P * r_k * T, "The interest runs until the bill matures. The loan ends at the repurchase."),
    ])
    feller = _velg(svar, kand)
    P0 = rund(P)
    kort = (f"<p><b>{_nok(svar, 0)}.</b> Sale price: {tall(F_)}/(1 + {_ep(r_l, 1)} × {_et(T)}) = {tall(P0)}. Interest: {tall(P0)} × "
            f"{_ep(r_k, 1)} × {_et(τ)}.</p>")
    full = (HVA_REPO
            + f"<p><b>Step 1: the sale price.</b> The bill has {_et(T)} years left, so it is priced with the rate for {_et(T)} years: "
              f"{tall(F_)}/(1 + {_ep(r_l, 1)} × {_et(T)}) = {tall(P0)}.</p>"
              f"<p><b>Step 2: what the lender earns.</b> She lends without risk for {_et(τ)} years. She could have bought a bill for that "
              f"period instead, so she earns {_ep(r_k, 1)} × {_et(τ)} = {_ep(r_k * τ)}.</p>"
              f"<p><b>Step 3: the interest.</b> {tall(P0)} × {_ep(r_k * τ)} = <b>{_nok(svar, 0)}</b>. The repurchase price is {tall(P0)} + "
              f"{tall(svar)} = {tall(P0 + rund(svar))}.</p>"
              f"<p><b>Check.</b> The repurchase price is still below the face value, as it must be for a bill with {_et(igjen)} years "
              "left.</p>"
              "<p><b>Remember:</b> price the bill with its own rate. Charge the loan at the rate for the length of the loan.</p>")
    if P + svar >= F_:
        raise Avvis("gjenkjøpsprisen skal ligge under pålydende")
    return sporsmal(q, _alt(svar, feller, lambda v: _nok(v, 0)), kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=2))


# ---------------------------------------------------------------------------
# STATISKE · hvorfor kurs og rente går motsatt vei
# ---------------------------------------------------------------------------
H_MOTSATT = hjelp3(
    "The question is about why bond prices react when market yields move. Think about what a bond promises you and which part of the "
    "deal is free to change.",
    "Price = the sum of fixed payments, each divided by one plus the yield. The payments are written in the contract. The yield is set by "
    "the market.",
    "<p><b>Step 1: what is fixed?</b> The coupon and the face value were decided when the bond was issued.</p>"
    "<p><b>Step 2: what does a new buyer demand?</b> The same return as on other bonds with the same risk and maturity today.</p>"
    "<p><b>Step 3: what must give?</b> If the payments cannot move, only one number is left that can bring the return into line.</p>"
    "<p><b>Watch out:</b> keep apart what a new buyer earns from now on and what the present owner has gained or lost today.</p>")

statisk("oblig-motsatt-s01", tema="oblig", type="begrep", hjelp=H_MOTSATT,
        q="<p>The market yield on a government bond rises from one day to the next. The state is as safe as before. Why does the price of "
          "the bond fall?</p>",
        alternativer=[
            R("The payments are fixed, so a buyer can only earn more by paying less"),
            F("The state lowers the coupon when the market yield goes up", "The coupon is written in the contract. It does not follow the "
              "market yield."),
            F("Investors now think that a default is more likely than it was yesterday", "The question says that the state is as safe as "
              "before. The price would move for a bond that cannot default at all."),
            F("The face value is written down to fit the new and higher yield", "The face value is fixed too. The bond still repays the "
              "same amount at maturity."),
        ],
        kort="<p><b>Fixed payments, lower price.</b> A buyer now demands a higher return. Coupon and face value cannot change, so the price "
             "must fall until the same payments give that return.</p>",
        full="<p><b>What is fixed and what is not.</b> A bond is a contract. It says how much you get and when. None of this changes when "
             "the market changes. The only number that can move is the price at which the contract changes hands.</p>"
             "<p><b>Step 1: the new demand.</b> When yields rise, investors can get more elsewhere. Nobody buys the old bond unless it gives "
             "the same return.</p>"
             "<p><b>Step 2: the adjustment.</b> The return is payments compared with price. With the payments locked, the price must "
             "fall.</p>"
             "<p><b>Example.</b> A one-year zero that pays 100 costs 100/1.03 = 97.087 at a yield of 3%. At 4% it costs 100/1.04 = 96.154. "
             "The payment is the same.</p>"
             "<p><b>Remember:</b> the yield is what you get out of the price. Same payments, higher yield, lower price.</p>")

statisk("oblig-motsatt-s02", tema="oblig", type="tolkning", hjelp=H_MOTSATT,
        q="<p>You own a risk-free bond with eight years left. Overnight all market yields fall by half a percentage point. What happens to the "
          "value of your bond?</p>",
        alternativer=[
            R("It rises: the same payments are now discounted at a lower rate"),
            F("It falls: from now on your bond earns a lower yield than before", "The lower yield is what a new buyer earns. You keep the "
              "payments you already own. Others will pay more for them."),
            F("It is unchanged: the payments are certain whatever yields do", "Certain payments still have a price. That price depends on the "
              "rate the market uses today."),
            F("It rises: the state must lift the coupon on its old bonds", "The coupon on an old bond never changes. The value moves because "
              "the discounting changes."),
        ],
        kort="<p><b>It rises.</b> Your coupons and the face value are the same as yesterday. Discounted at a lower rate, they are worth more "
             "today.</p>",
        full="<p><b>Look at your bond as a list of payments.</b> Nothing on the list changed overnight. What changed is the price other "
             "people will pay for such a list.</p>"
             "<p><b>Step 1: new bonds are worse.</b> A bond issued today gives half a percentage point less per year than bonds gave "
             "yesterday.</p>"
             "<p><b>Step 2: your bond is better.</b> It still pays what it promised when yields were higher. Buyers compete for it and the "
             "price rises until its yield matches the new level.</p>"
             "<p><b>Step 3: the size.</b> With eight years left the lower rate works on every payment. A longer bond gains more than a "
             "short one.</p>"
             "<p><b>Remember:</b> when yields fall, the people who already own bonds gain. The people who buy now earn less from here "
             "on.</p>")

statisk("oblig-motsatt-s03", tema="oblig", type="begrep", hjelp=H_MOTSATT,
        q="<p>A risk-free two-year bond with a 3% annual coupon trades at par. Then the market yield for two years rises, so new two-year "
          "bonds are issued at par with a 4% coupon. What must happen before anyone buys the old bond?</p>",
        alternativer=[
            R("Its price must fall below par, so that the total return matches the new bonds"),
            F("Its coupon must be raised to 4%, so that it pays the same as the new bonds", "The coupon is fixed until maturity. The issuer "
              "has no reason to pay more than it promised."),
            F("Its price must rise above par, which makes up for the coupon being too low", "A higher price makes the return even lower. The "
              "buyer needs help in the other direction."),
            F("Nothing, since both bonds are risk-free and repay the same face value", "Both are safe, but one pays more on the way. At the "
              "same price everyone would choose the new bond."),
        ],
        kort="<p><b>The price must fall below par.</b> The old bond pays 1% of the face value less each year. A buyer accepts that only with a "
             "gain at maturity, when the price climbs back to par.</p>",
        full="<p><b>Two sources of return.</b> A bond pays you in coupons and in the change from the price you pay to the face value you get. "
             "The market makes the <i>sum</i> equal for bonds with the same risk and maturity.</p>"
             "<p><b>Step 1: the coupon gap.</b> The old bond pays 3 a year per 100 of face value. A new one pays 4.</p>"
             "<p><b>Step 2: close the gap with the price.</b> At a yield of 4% the old bond is worth 3/1.04 + 103/1.04<sup>2</sup> = 2.885 + "
             "95.229 = 98.114.</p>"
             "<p><b>Step 3: read the result.</b> The buyer gets low coupons plus a gain of 1.886 at maturity. Together that is 4% a "
             "year.</p>"
             "<p><b>Remember:</b> coupons cannot move, so prices do.</p>")

statisk("oblig-motsatt-s04", tema="oblig", type="tolkning", hjelp=H_MOTSATT,
        q="<p>A friend reads that the yield on ten-year government bonds rose today and says: “Good news for everyone who owns these bonds.” "
          "What is wrong with this?</p>",
        alternativer=[
            R("The yield rose because the price fell, so the owners lost money today"),
            F("Nothing: a higher yield means that the owners get higher coupons from now on", "The coupons are fixed. The higher yield goes to "
              "those who buy at the new price."),
            F("The news is neutral, since the owners get the same payments as before in any case", "The payments are the same, but the value "
              "of owning them is not. An owner who sells today gets a different price."),
            F("The news is only good for owners who planned to sell their bonds this week", "Selling this week is when the change in price "
              "hurts the most."),
        ],
        kort="<p><b>The owners lost money today.</b> The yield is calculated from the price. The payments did not change, so a higher yield can "
             "only come from a lower price.</p>",
        full="<p><b>Yield and price are two sides of one number.</b> The payments are given. Tell me the price and I can calculate the yield. "
             "Tell me the yield and I can calculate the price. They cannot both go up.</p>"
             "<p><b>Step 1: translate the headline.</b> “The yield rose” means that ten-year bonds became cheaper today.</p>"
             "<p><b>Step 2: who gains?</b> People who buy now get more for their money. People who already own the bonds hold something that is "
             "worth less than yesterday.</p>"
             "<p><b>Step 3: what if they keep the bonds?</b> They get every payment as promised, but they earn less than a new buyer. That is "
             "the loss, seen another way.</p>"
             "<p><b>Remember:</b> rising yields are bad news for owners and good news for buyers.</p>")

# ---------------------------------------------------------------------------
# STATISKE · premium, discount og veien til pari
# ---------------------------------------------------------------------------
H_PREMIUM = hjelp3(
    "The question is about why some bonds cost more than their face value and others less. It also asks what time does to that gap.",
    "Compare the bond's coupon rate with its yield to maturity. Equal: the price is the face value. The return consists of coupons plus the "
    "change from the price to the face value.",
    "<p><b>Step 1: find the two rates.</b> The coupon rate decides what the bond pays. The yield is what the market demands.</p>"
    "<p><b>Step 2: is the coupon generous or poor?</b> A generous coupon is something buyers pay extra for. A poor coupon must be made up "
    "for in the price.</p>"
    "<p><b>Step 3: follow the price to the end.</b> On the maturity date the bond pays its face value, whatever you paid for it.</p>"
    "<p><b>Watch out:</b> compare with the yield of this bond, not with the coupons on other bonds.</p>")

statisk("oblig-premium-s01", tema="oblig", type="begrep", hjelp=H_PREMIUM,
        q="<p>When does a bond trade at a premium, that is above its face value?</p>",
        alternativer=[
            R("When its coupon rate is higher than its yield to maturity"),
            F("When its yield to maturity is higher than its coupon rate", "Then the bond pays less than the market demands. Buyers would not "
              "pay extra for that."),
            F("When its coupon rate is higher than the coupon rate on most other bonds", "The comparison is with what the market demands for "
              "this bond. Other coupons were set at other times and for other risks."),
            F("When it has more years left to maturity than comparable bonds", "A long life makes a gap to par larger, but it does not decide "
              "on which side of par the price is."),
        ],
        kort="<p><b>Coupon rate above the yield.</b> The bond pays more than the market demands. Buyers compete for it and pay extra until the "
             "return is down at the market yield.</p>",
        full="<p><b>The coupon rate is history, the yield is today.</b> The coupon rate was fixed when the bond was issued. The yield is the "
             "return the market demands now.</p>"
             "<p><b>Step 1: equal rates.</b> If the coupon rate equals the yield, the coupons alone give the right return. The price is the "
             "face value.</p>"
             "<p><b>Step 2: a generous coupon.</b> With 5% coupon and 3% yield, the bond pays 2% of the face value too much every year. Buyers "
             "pay for that in advance. With two years left the price is 5/1.03 + 105/1.03<sup>2</sup> = 4.854 + 98.973 = 103.827.</p>"
             "<p><b>Step 3: a poor coupon.</b> If the coupon rate is below the yield, the price must be below par.</p>"
             "<p><b>Remember:</b> coupon above yield, price above par. Use it as a check on every price you calculate.</p>")

statisk("oblig-premium-s02", tema="oblig", type="tolkning", hjelp=H_PREMIUM,
        q="<p>A bond with a 6% coupon trades at 108 with five years left. Suppose its yield to maturity never changes. What happens to the price "
          "as the years go by?</p>",
        alternativer=[
            R("It falls gradually towards the face value and ends there"),
            F("It stays at 108 until maturity, because the yield is constant", "A constant yield does not mean a constant price. For each year "
              "that passes, there are fewer generous coupons left to pay for."),
            F("It rises, because the face value is discounted over fewer years", "The face value does become worth more, but the coupons that "
              "are left become fewer. For this bond the last effect is stronger."),
            F("It drops below the face value shortly before the bond matures", "With an unchanged yield the bond is a premium bond all the way. "
              "There is no reason to cross par."),
        ],
        kort="<p><b>It falls towards par.</b> The premium pays for coupons above the market yield. For every coupon paid out, fewer are left. At "
             "maturity only the face value remains.</p>",
        full="<p><b>What the premium buys.</b> The extra 8 kroner are payment in advance for coupons that are higher than the market demands. "
             "When a coupon has been paid, that part of the advantage is used up.</p>"
             "<p><b>Step 1: the start.</b> Five generous coupons are left, so the premium is large.</p>"
             "<p><b>Step 2: along the way.</b> With four, three and two coupons left, the premium shrinks each year.</p>"
             "<p><b>Step 3: the end.</b> On the last day the bond pays its face value. The price must meet it.</p>"
             "<p><b>And a discount bond?</b> It moves the other way: the price climbs to par and the gain makes up for low coupons.</p>"
             "<p><b>Remember:</b> with an unchanged yield every bond price is pulled to par.</p>")

statisk("oblig-premium-s03", tema="oblig", type="tolkning", hjelp=H_PREMIUM,
        q="<p>You buy a risk-free bond above par and hold it to maturity, where you only get the face value back. Was it a worse investment than a "
          "bond bought at par with the same yield and maturity?</p>",
        alternativer=[
            R("No: the high coupons make up for the loss on the price"),
            F("Yes: you lose the premium at maturity, so you earn less than the yield", "The yield already counts the fall in price. It is the "
              "return on coupons and price change together."),
            F("No: the issuer pays back the price you paid, not the face value", "At maturity the issuer pays the face value to whoever owns the "
              "bond. What you paid does not matter to the issuer."),
            F("Yes: a price above par shows that the bond is overpriced in the market", "A price above par comes from a coupon rate above the "
              "yield. It says nothing about mispricing."),
        ],
        kort="<p><b>No.</b> You pay extra for coupons that are higher than the market demands. The fall to par takes that extra back. Together the "
             "two give the same yield.</p>",
        full="<p><b>Return has two parts.</b> You earn coupons and you gain or lose on the price. A premium bond has high coupons and a loss on "
             "the price. A par bond has medium coupons and no change in price.</p>"
             "<p><b>Step 1: why you paid extra.</b> The market demanded, say, 3% and the bond pays 5%. Without the premium everybody would want "
             "it.</p>"
             "<p><b>Step 2: what happens to the premium.</b> It is eaten up year by year while you receive the high coupons.</p>"
             "<p><b>Step 3: the sum.</b> The price is set so that coupons and price change together give exactly the market yield. The par bond "
             "gives the same yield in another way.</p>"
             "<p><b>Remember:</b> look at the yield, not at the distance to par.</p>")

statisk("oblig-premium-s04", tema="oblig", type="paastand", hjelp=H_PREMIUM,
        q="<p>Two risk-free bonds have six years left and pay annual coupons. The first has a 2% coupon, the second a 7% coupon. The zero curve is "
          "flat at 4%. Answer without calculating. Which statement is correct?</p>",
        alternativer=[
            R("The first trades below par, the second above par. Both yield 4%"),
            F("The first trades above par, the second below par. Both yield 4%", "This turns the rule around. Buyers pay extra for generous "
              "coupons, not for small ones."),
            F("Both trade at par, since neither of them can default. Both yield 4%", "No default risk does not mean a price at par. The price "
              "also depends on how the coupon compares with the market yield."),
            F("The first trades below par, the second above par. The second yields more", "The higher coupon is already paid for in the price. "
              "With a flat curve all risk-free bonds have the same yield."),
        ],
        kort="<p><b>Below par, above par and both at 4%.</b> The 2% coupon is below the market yield and the 7% coupon is above it. The prices adjust "
             "until both bonds yield 4%.</p>",
        full="<p><b>The curve sets the yield, the coupon sets the price.</b> When the zero curve is flat at 4%, every risk-free payment is "
             "discounted at 4%. Then every risk-free bond yields 4%, whatever its coupon.</p>"
             "<p><b>Step 1: the first bond.</b> 2% is less than the market demands. The buyer needs a gain on the price, so the bond trades below "
             "par.</p>"
             "<p><b>Step 2: the second bond.</b> 7% is more than the market demands. The buyer pays extra for it, so the bond trades above "
             "par.</p>"
             "<p><b>Step 3: the yields.</b> The two prices are exactly what makes both bonds yield 4%.</p>"
             "<p><b>Remember:</b> coupon rate against yield tells you the side of par. No calculator needed.</p>")

# ---------------------------------------------------------------------------
# STATISKE · hvorfor arbitrasjen er risikofri
# ---------------------------------------------------------------------------
H_RISIKOFRI = hjelp3(
    "The question is about a trade where you own one set of payments and owe an identical set. Think about what is left on each date.",
    "If the units are right, the payments you receive and the payments you owe are equal on every future date. The only amount that is not "
    "zero is the price difference today.",
    "<p><b>Step 1: write the table.</b> One row for each position and one column for each date.</p>"
    "<p><b>Step 2: add each column.</b> What is left in the later years when the units match?</p>"
    "<p><b>Step 3: ask what could change it.</b> Do market prices enter the later columns if you hold both sides to maturity?</p>"
    "<p><b>Watch out:</b> the trade does not need the market to correct itself. It does need that you are able to do both sides of "
    "it.</p>")

statisk("oblig-risikofri-s01", tema="oblig", type="begrep", hjelp=H_RISIKOFRI,
        q="<p>A risk-free coupon bond costs more than zero-coupon bonds that pay the same amounts on the same dates. You sell the coupon bond short "
          "and buy the zeros. Why is your profit riskless?</p>",
        alternativer=[
            R("The zeros pay exactly what you owe on each date, whatever interest rates do"),
            F("The two prices will soon meet, so you can close both positions with a gain", "You do not have to wait for that. The gain is in your "
              "hands on the first day."),
            F("Zero-coupon bonds do not fall in value when interest rates rise in the market", "They do fall, often more than coupon bonds. That is "
              "not what protects you."),
            F("The short sale brings in money, so you have no money of your own at stake", "Money in today is not the same as no risk. You owe "
              "payments for years after a short sale."),
        ],
        kort="<p><b>The payments match on every date.</b> What you owe on the bond you sold is covered by zeros that mature on the same day. Nothing is "
             "left that interest rates could change.</p>",
        full="<p><b>Look at the dates, not at the prices.</b> After a short sale you owe every coupon and the face value. The danger is that you "
             "lack the money when they are due.</p>"
             "<p><b>Step 1: cover the payments.</b> For each date you own a zero that pays exactly what you owe.</p>"
             "<p><b>Step 2: add up each date.</b> In every later year the sum is zero. Interest rates do not enter the calculation, because the "
             "amounts are fixed.</p>"
             "<p><b>Step 3: today.</b> The coupon bond brought in more than the zeros cost. That difference is yours at once.</p>"
             "<p><b>Remember:</b> an arbitrage gives money today and nothing to pay later. The table of payments is the proof.</p>")

statisk("oblig-risikofri-s02", tema="oblig", type="tolkning", hjelp=H_RISIKOFRI,
        q="<p>You have bought a cheap risk-free coupon bond and sold the zeros that copy it. The next day the whole yield curve rises by one "
          "percentage point. You hold both sides to maturity. What happens to your profit?</p>",
        alternativer=[
            R("Nothing: what you receive and what you owe still cancel on every date"),
            F("It falls: the coupon bond you own is now worth less", "The zeros you owe also became worth less. The two changes cancel."),
            F("It grows: the zeros you sold fall more in value than the bond", "Both sides consist of the same payments. They react in the same "
              "way to a change in the curve."),
            F("It disappears: the bond is no longer cheap at the new yields", "You collected the profit when you set up the trade. New prices do "
              "not take it back."),
        ],
        kort="<p><b>Nothing happens.</b> You got the profit on day one. After that you receive and pay the same amounts on the same dates, at any level of "
             "interest rates.</p>",
        full="<p><b>Both sides are the same thing.</b> The coupon bond and the zeros that copy it pay the same amounts on the same dates. A shift in the "
             "curve changes the value of both in exactly the same way.</p>"
             "<p><b>Step 1: values.</b> Your bond falls. What you owe falls by the same amount.</p>"
             "<p><b>Step 2: payments.</b> The coupon you receive in year 1 pays the one-year zero you sold. The same holds in every later year.</p>"
             "<p><b>Step 3: the profit.</b> It came on the first day and is not touched.</p>"
             "<p><b>What could go wrong?</b> If you are forced to close one side early, you trade at market prices. Held to maturity, there is no "
             "risk.</p>"
             "<p><b>Remember:</b> matching payments protect you against every move in the curve, not only small ones.</p>")

statisk("oblig-risikofri-s03", tema="oblig", type="tolkning", hjelp=H_RISIKOFRI,
        q="<p>A bank sells savers a risk-free product with fixed payments. It costs clearly more than zero-coupon bonds with the same payments. What "
          "can stop you from earning an arbitrage profit on this?</p>",
        alternativer=[
            R("Only the bank can issue the product, so you cannot sell it short"),
            F("Interest rates can rise after you have set up the trade", "Matching payments cancel at any level of interest rates. That does not stop "
              "the trade."),
            F("The product pays more than its face value over its lifetime", "The sum of the payments says nothing about mispricing. Compare what the "
              "same payments cost."),
            F("The yield curve is not flat, so the zeros have different yields", "The zeros can be priced with any curve. Different yields are no "
              "obstacle to copying."),
        ],
        kort="<p><b>No short sale.</b> The profit requires that you sell the expensive side. Only the bank can issue its product, so an outsider has "
             "nothing to sell.</p>",
        full="<p><b>Two trades are needed.</b> An arbitrage means buying the cheap side <i>and</i> selling the expensive side at the same time. If one of "
             "them is impossible, the price gap can last.</p>"
             "<p><b>Step 1: which side is expensive?</b> The bank's product. The zeros with the same payments cost less.</p>"
             "<p><b>Step 2: can you sell it?</b> You would have to borrow the product and sell it, or issue it yourself. For a savings product that is "
             "not possible.</p>"
             "<p><b>Step 3: what is left?</b> You can avoid the product and buy the zeros instead. That is a better investment, not an arbitrage.</p>"
             "<p><b>Remember:</b> say in the answer what you assume about short sales. A mispricing is only an arbitrage if both sides can be "
             "traded.</p>")

statisk("oblig-risikofri-s04", tema="oblig", type="begrep", hjelp=H_RISIKOFRI,
        q="<p>Why must a risk-free coupon bond cost the same as a portfolio of zero-coupon bonds that pays the same amounts on the same dates?</p>",
        alternativer=[
            R("If not, you could buy the cheap one, sell the other and keep the difference"),
            F("Both have the same duration, so their values react equally to interest rates", "Equal duration is not enough to give an equal price. "
              "What counts is that the payments are identical."),
            F("All risk-free bonds with the same maturity must have the same yield to maturity", "They need not. With a curve that is not flat, the "
              "yield to maturity depends on the coupon."),
            F("The state sets the price of its coupon bonds from the prices of the zeros", "The market sets both prices. What keeps them together is "
              "that traders can move between them."),
        ],
        kort="<p><b>The law of one price.</b> The same payments with two prices would let anyone buy cheap and sell dear without risk. That trading closes "
             "the gap.</p>",
        full="<p><b>One thing, two names.</b> The coupon bond and the portfolio give you the same money on the same days. A buyer has no reason to pay "
             "more for one of them.</p>"
             "<p><b>Step 1: suppose they differ.</b> Say the bond costs 103 and the portfolio 101. Buy the portfolio, sell the bond short and keep 2. "
             "Later the payments cancel.</p>"
             "<p><b>Step 2: everyone does it.</b> Buying pushes the cheap price up. Selling pushes the expensive price down.</p>"
             "<p><b>Step 3: it stops when the prices meet.</b> That is why you can price a coupon bond by adding up zeros.</p>"
             "<p><b>Remember:</b> the pricing formula for coupon bonds <i>is</i> the arbitrage argument. That is also how to explain it on the "
             "exam.</p>")

# ---------------------------------------------------------------------------
# STATISKE · effektiv rente mot faktisk avkastning
# ---------------------------------------------------------------------------
H_AVK = hjelp3(
    "The question is about the difference between the yield you see when you buy a bond and the return you end up with.",
    "The yield to maturity equals your return when three things hold: every promised payment is made, you hold the bond to maturity and "
    "every coupon is reinvested at the same yield.",
    "<p><b>Step 1: list the conditions.</b> What does the yield calculation assume about the payments, about how long you own the bond and about "
    "the coupons?</p>"
    "<p><b>Step 2: find the one that breaks.</b> Check the story in the question against the list.</p>"
    "<p><b>Step 3: find the direction.</b> Ask whether you end up with more or less money than the yield calculation counts on.</p>"
    "<p><b>Watch out:</b> price moves along the way do not matter to someone who holds the bond to maturity.</p>")

statisk("oblig-avkastning-s01", tema="oblig", type="begrep", hjelp=H_AVK,
        q="<p>You buy a ten-year risk-free bond with a yield to maturity of 4%. You plan to sell it after one year. Can you count on earning 4% that "
          "year?</p>",
        alternativer=[
            R("No: the return depends on the bond's yield on the day you sell"),
            F("Yes: the yield is locked in on the day you buy the bond", "It is locked in only for those who hold the bond to maturity. After one year "
              "you get the market price."),
            F("Yes: a risk-free bond cannot give a return below its yield", "Risk-free means that the payments are certain. The price before maturity is "
              "not."),
            F("No: you earn the coupon rate, since you sell before maturity", "The coupon is only a part of the return. You also gain or lose on the "
              "price during the year."),
        ],
        kort="<p><b>No.</b> After one year you sell at the market price. If yields have risen, the price is lower and you earn less than 4%. If they have "
             "fallen, you earn more.</p>",
        full="<p><b>Safe payments, uncertain price.</b> The state pays every coupon and the face value. But you will not be there to collect them. You "
             "sell nine years of payments to someone else.</p>"
             "<p><b>Step 1: what you get after one year.</b> One coupon plus the price on that day.</p>"
             "<p><b>Step 2: what decides the price.</b> The yield the market demands then for a nine-year bond.</p>"
             "<p><b>Step 3: the cases.</b> If that yield is still 4%, you earn 4%. If it is higher, you earn less. With nine years left even a small move "
             "matters a lot.</p>"
             "<p><b>Remember:</b> the yield to maturity is a promise about the whole life of the bond, not about each single year.</p>")

statisk("oblig-avkastning-s02", tema="oblig", type="tolkning", hjelp=H_AVK,
        q="<p>A bond from a weak company has a yield to maturity of 9%. There is a clear chance that the company defaults. What is the expected return on "
          "the bond?</p>",
        alternativer=[
            R("Below 9%, because the yield treats the promised payments as certain"),
            F("Exactly 9%, because the yield already includes the risk of default", "The yield is high because of the risk, but it is still calculated "
              "from what the company promises."),
            F("Above 9%, because investors want a premium on top of the yield", "The premium is a part of the yield. The yield is the best case, not the "
              "average."),
            F("Equal to the risk-free rate, because defaults can be diversified away", "Defaults cluster in bad times, so investors demand a premium. The "
              "expected return is above the risk-free rate."),
        ],
        kort="<p><b>Below 9%.</b> You earn 9% only if everything is paid. In some cases you get less and in no case more, so the average is lower.</p>",
        full="<p><b>Promised against expected.</b> The yield to maturity compares the price with the payments in the contract. The expected return compares "
             "the price with the payments you get on average.</p>"
             "<p><b>Step 1: the best case.</b> No default. You get every payment and earn 9%.</p>"
             "<p><b>Step 2: the other cases.</b> In default you get only a part. You earn less than 9% and maybe lose money.</p>"
             "<p><b>Step 3: the average.</b> A mix of 9% and lower numbers is below 9%.</p>"
             "<p><b>Example.</b> A one-year zero promises 100 and costs 91.743, a yield of 9%. With a 5% chance of getting only 40, the expected payment is "
             "97. The expected return is 97/91.743 − 1 = 5.730%.</p>"
             "<p><b>Remember:</b> for a bond that can default, the yield is the most you can earn by holding it to maturity, not what you should "
             "expect.</p>")

statisk("oblig-avkastning-s03", tema="oblig", type="begrep", hjelp=H_AVK,
        q="<p>You buy a ten-year risk-free coupon bond with a yield to maturity of 4% and hold it to maturity. What must also be true if your money is to "
          "grow by exactly 4% a year for ten years?</p>",
        alternativer=[
            R("You can reinvest every coupon at 4% until year 10"),
            F("You must have bought the bond at its face value", "The price is already in the yield. A bond bought above or below par can also give 4% a "
              "year."),
            F("The market yield must stay below 4% after you buy", "A lower yield afterwards makes your bond more valuable, but you do not sell it. It "
              "also makes the coupons harder to reinvest."),
            F("Nothing more, since every payment is certain", "The payments are certain, but the coupons come early. What they earn until year 10 is not "
              "decided when you buy."),
        ],
        kort="<p><b>The coupons must be reinvested at 4%.</b> The yield calculation counts interest on every coupon from the day it is paid until maturity, at "
             "the same rate.</p>",
        full="<p><b>Where the money comes from.</b> After ten years you have the face value, ten coupons and the interest you earned on the coupons along the "
             "way. The last part is not in the contract.</p>"
             "<p><b>Step 1: what the yield assumes.</b> One rate for all dates. A coupon in year 3 is assumed to earn that rate for the seven years that are "
             "left.</p>"
             "<p><b>Step 2: what can happen.</b> If interest rates fall, your coupons earn less and you end below 4% a year. If rates rise, you end above.</p>"
             "<p><b>Step 3: the exception.</b> A zero-coupon bond has no coupons to reinvest. Held to maturity, it gives exactly its yield.</p>"
             "<p><b>Remember:</b> no default, held to maturity, coupons reinvested at the same rate. All three must hold.</p>")

statisk("oblig-avkastning-s04", tema="oblig", type="tolkning", hjelp=H_AVK,
        q="<p>You hold a risk-free coupon bond to maturity. Which event makes your yearly return lower than the yield to maturity you bought it "
          "at?</p>",
        alternativer=[
            R("Interest rates fall, so your coupons earn less when you reinvest them"),
            F("Interest rates rise, so the market price of the bond falls while you own it", "You never sell, so the price on the way does not reach you. "
              "Higher rates help you when you reinvest."),
            F("You paid more than the face value, so you make a loss on the price", "The yield was calculated from the price you paid. The fall to par is "
              "already counted."),
            F("The bond is sold to new investors at a higher yield than you got", "What others earn later does not change your payments."),
        ],
        kort="<p><b>Lower interest rates.</b> The payments come as promised, but each coupon must be placed at the new and lower rate. You end up with less "
             "than the yield counted on.</p>",
        full="<p><b>What is still open after you buy.</b> With a risk-free bond held to maturity, every payment is known. Only one thing is unknown: what the "
             "coupons earn from the day you get them.</p>"
             "<p><b>Step 1: rates fall.</b> Coupons are reinvested at less than the yield. The money at the end is lower than the yield calculation "
             "counted on.</p>"
             "<p><b>Step 2: rates rise.</b> The price of the bond falls, but you do not sell. Your coupons earn more, so you end up above the yield.</p>"
             "<p><b>Step 3: the premium.</b> A loss from a price above par to par is part of the yield from the start.</p>"
             "<p><b>Remember:</b> someone who holds to maturity fears falling rates. Someone who must sell early fears rising rates.</p>")

statisk("oblig-avkastning-s05", tema="oblig", type="tolkning",
        hjelp=hjelp3(
            "The question is about three numbers for a risky bond: its price, its yield and its expected return. Find out which of them "
            "the news can move.",
            "Price = expected payment/(1 + expected return). The market sets the expected return: the risk-free rate plus a premium. The "
            "yield compares the price with the promised payment.",
            "<p><b>Step 1: the expected payment.</b> Does the news change what investors get on average?</p>"
            "<p><b>Step 2: the expected return.</b> Look at what investors demand. Is any part of it different now?</p>"
            "<p><b>Step 3: the price.</b> It must fit the first two steps.</p>"
            "<p><b>Step 4: the yield.</b> Compare the new price with the same promise as before.</p>"
            "<p><b>Watch out:</b> the yield and the expected return are two different numbers for a bond that can default.</p>"),
        q="<p>A company has a one-year zero-coupon bond outstanding. Investors learn that they would get back 40% of the face value in a default, not "
          "60% as they thought. The probability of default, the risk-free rate and the risk premium are unchanged. What happens to the bond?</p>",
        alternativer=[
            R("The price falls, the yield to maturity rises and the expected return is unchanged"),
            F("The price falls, the yield to maturity rises and the expected return rises with it", "The market sets the expected return: the "
              "risk-free rate plus the premium. Neither of them has changed."),
            F("The price falls, the yield to maturity is unchanged and the expected return falls", "The yield compares the price with the promised "
              "payment. The promise is the same and the price is lower, so the yield must move."),
            F("The price, the yield to maturity and the expected return are all unchanged for now", "Investors now expect to get less from the bond. "
              "They will not pay the old price for it."),
        ],
        kort="<p><b>Price down, yield up, same expected return.</b> The expected payment is lower, so the price falls until investors again earn what they "
             "demand. The yield still counts the full promised payment.</p>",
        full="<p><b>Three numbers, three sources.</b> The expected return is what the market demands. The price is the expected payment discounted at that "
             "return. The yield is found last, from the price and the promised payment.</p>"
             "<p><b>Step 1: the expected payment.</b> Say the bond promises 100, the probability of default is 10% and investors demand 5%. Before the news: "
             "0.9 × 100 + 0.1 × 60 = 96. After: 0.9 × 100 + 0.1 × 40 = 94.</p>"
             "<p><b>Step 2: the price.</b> It falls from 96/1.05 = 91.429 to 94/1.05 = 89.524.</p>"
             "<p><b>Step 3: the yield.</b> It rises from 100/91.429 − 1 = 9.375% to 100/89.524 − 1 = 11.702%.</p>"
             "<p><b>Step 4: the expected return.</b> A new buyer pays 89.524 and expects 94, which is 5% as before. The owners from yesterday have taken the "
             "loss.</p>"
             "<p><b>Remember:</b> bad news about default moves the price and the yield. The expected return only moves when investors demand something "
             "else.</p>")
