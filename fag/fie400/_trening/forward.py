# -*- coding: utf-8 -*-
"""Flyt for FIE400, tema «forward»: terminkontrakter, futures og valuta.
   Kontrakten er docs/fie400-forfatterspek.md § 7 og docs/fie402-trening-spek.md § 1 til 3.

   Familier, én per oppgavetype
     forward-pris        terminpris på aksje og indeks (formelarket), også med to renter
     forward-vare        vare med lagringskostnad
     forward-utbytte     aksje med kjente utbytter i kroner
     forward-handel      hvilke handler utnytter en feil terminpris (tekstsvar)
     forward-arbitrasje  gevinsten i dag eller ved levering
     forward-verdi       verdien av en kontrakt inngått tidligere
     forward-valuta      terminkurs fra to renter (dekket renteparitet)
     forward-valutaarb   valutaarbitrasje: handlene og gevinsten
     forward-sikring     sikring av et beløp i utenlandsk valuta
     forward-futures     daglig oppgjør og marginkonto
     forward-basis       basis og resultatet av en sikring som lukkes før levering

   Grupper av verbale spørsmål
     forward-future      forward mot future mot opsjon
     forward-nullverdi   hvorfor kontrakten er gratis og ikke en prognose
     forward-spekulasjon sikring mot veddemål

   Konvensjoner (Topic 13 og formelarket): årlig rentesregning, F0 = S0((1 + rf)/(1 + d))^T
   og F0 = x0((1 + rh)/(1 + ru))^T med x0 i hjemmevaluta per enhet utenlandsk. «EUR/NOK 12»
   er 12 NOK per euro. Lysbildet skriver F0 = S0(1 + rf − d)^T for en indeks. Tallene er trukket
   slik at også den versjonen godtas. For valuta godtas den ikke, for der bruker fasitene brøken.
   Avviket skal godta mellomledd med tre desimaler og avvise enkel rente over flere år.
   I arbitrasjer med utbytte er utbyttet et beløp i kroner, så kontantstrømmene er entydige.
   Lagringskostnaden betales ved levering. Basis er terminpris minus spotpris. Marginkontoen
   fylles opp til startmarginen.
"""
import re

import trening_lib
from trening_lib import *  # noqa: F401,F403

KJERNE = {"forward-arbitrasje", "forward-valuta", "forward-valutaarb"}
TOPP = {"forward-valutaarb"}
NAVN = {
    "forward-future": "Forward, future or option",
    "forward-nullverdi": "Why a forward is free and not a forecast",
    "forward-spekulasjon": "Hedge or bet",
}

AKSJER = ["Tinderud Steel", "Havgløtt Marine", "Fjellro Hotels", "Skoglia Paper", "Ravnkloa Robotics", "Solbrygga Foods",
          "Storvik Medical", "Lyngmo Energy"]
EKSPORT = ["Sjøglimt Seafood", "Kvitberg Skis", "Lyngmo Software", "Sundvik Yachts"]
IMPORT = ["Elveli Wine", "Bakkehaug Cars", "Storvik Medical", "Fjellro Hotels"]
# Så mange tilfeldige tall kastes før formen velges, så hver familie får med alle formene sine.
KAST = {"forward-pris": 796, "forward-vare": 1646, "forward-utbytte": 206, "forward-handel": 1231,
        "forward-arbitrasje": 1224, "forward-verdi": 107, "forward-valuta": 458, "forward-valutaarb": 2871,
        "forward-sikring": 874, "forward-futures": 18, "forward-basis": 193}
TID = {0.25: ("three months", "three-month"), 0.5: ("six months", "six-month"), 0.75: ("nine months", "nine-month"),
       1: ("one year", "one-year"), 2: ("two years", "two-year"), 3: ("three years", "three-year")}
S_T = "S<sub>T</sub>"
F_0 = "F<sub>0</sub>"


# ---------------------------------------------------------------- hjelpere
def _fast(s):
    """Valutakoden og beløpet og tusengruppene i et tall holdes på samme linje."""
    if not s:
        return s
    s = re.sub(r"\b(NOK|EUR|USD|GBP|CHF) (?=[\d−])", lambda m: m.group(1) + NBSP, s)
    return re.sub(r"(?<=\d) (?=\d{3}(?!\d))", NBSP, s)


def sporsmal(q, alternativer, kort, full, **kw):
    """Som i biblioteket, med harde mellomrom i beløpene."""
    for a in alternativer:
        a.tekst, a.felle = _fast(a.tekst), _fast(a.felle)
    return trening_lib.sporsmal(_fast(q), alternativer, _fast(kort), _fast(full), **kw)


def statisk(id, q, alternativer, kort, full, **kw):
    """Som i biblioteket, med harde mellomrom i beløpene."""
    for a in alternativer:
        a.tekst, a.felle = _fast(a.tekst), _fast(a.felle)
    trening_lib.statisk(id, q=_fast(q), alternativer=alternativer, kort=_fast(kort), full=_fast(full), **kw)


def _et(x, mind=2, maxd=6):
    """Kortest eksakte form med minst mind desimaler: 1.035 → «1.035», 1.03 → «1.03»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _pt(p):
    """Prosenttall i kortest form med minst én desimal: 3.5 → «3.5%», 4.25 → «4.25%»."""
    return _et(p, 1, 4) + "%"


def _pr(x):
    """En pris: «240», «212.50» eller «257.094»."""
    if abs(x - round(x)) < 1e-9:
        return tall(x)
    return tall(x, 2) if abs(rund(x, 2) - x) < 1e-9 else tall(x, 3)


def _des(x):
    """Et svar vises med to desimaler når det er eksakt, ellers med tre."""
    return 2 if abs(rund(x, 2) - x) < 1e-7 else 3


def _vis(x):
    """Et svar eller et beløp i en tabell: «12.54» når det er eksakt med to desimaler, ellers «12.546»."""
    return tall(x, _des(x))


def _kurs(x):
    """En valutakurs: «11.60» eller «11.826»."""
    return tall(x, 2) if abs(rund(x, 2) - x) < 1e-9 else tall(x, 3)


def _opp(g, T):
    """«1.035<sup>2</sup>», eller bare «1.035» når eksponenten er 1."""
    return _et(g) + (f"<sup>{_et(T, 0)}</sup>" if T != 1 else "")


def _bel(x, d=None):
    """Beløp til en kontantstrømtabell, med fortegn."""
    s = _pr(abs(x)) if d is None else tall(abs(x), d)
    return ("+" if x > 0 else MINUS) + s if s.strip("0.") else "0"


def _mel(x):
    """Et mellomresultat som skal ganges videre: to desimaler når det ikke er et helt tall, så stykket stemmer på kronen."""
    return tall(x) if abs(rund(x) - x) < 1e-6 else tall(x, 2)


def _par(x, d=0):
    """Et tall inne i et regnestykke: «15.00», men «(−3.00)» når det er negativt."""
    return f"({tall(x, d)})" if rund(x, d) < 0 else tall(x, d)


def _tabell(hode, rader, excel=False):
    """Første kolonne er tekst og resten er tall."""
    h = "".join(f"<th>{c}</th>" if i == 0 else f'<th class="n">{c}</th>' for i, c in enumerate(hode))
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" if i == 0 else f'<td class="n">{c}</td>' for i, c in enumerate(rad))
                + "</tr>" for rad in rader)
    return f'<table class="data{" excel" if excel else ""}"><tr>{h}</tr>{b}</table>'


def _velg(r, svar, kand, n=3, minst=0.0, rel=0.02, fast=0):
    """n feller (verdi, felletekst) i tilfeldig rekkefølge, minst 2 % fra svaret og fra hverandre og aldri
       nærmere enn minst. De første `fast` skal alltid med: den vanligste feilen i oppgavetypen."""
    rest = [k for k in kand if k is not None]
    forst, rest = rest[:fast], rest[fast:]
    r.shuffle(rest)
    valgt = []
    for i, (v, t) in enumerate(forst + rest):
        if all(abs(v - u) > max(minst, rel * max(abs(v), abs(u))) for u in [svar] + [x for x, _ in valgt]):
            valgt.append((v, t))
        elif i < fast:
            raise Avvis("den faste fella ligger for nær svaret")
        if len(valgt) == n:
            return valgt
    raise Avvis("for få feller som skiller seg fra svaret")


def _godta(eksakt, avrundet, rel=0.002, abs_=0.0):
    """Et svar regnet med avrundede mellomledd skal godtas. Trekk på nytt når det ikke gjør det."""
    if abs(eksakt - avrundet) > max(abs_, rel * abs(eksakt)) * 0.95:
        raise Avvis("avrundede mellomledd gir et svar utenfor toleransen")


def _skill(eksakt, gal, rel=0.002, abs_=0.0):
    """En vanlig gal metode som ligger nær svaret, skal ikke godtas. Trekk på nytt når den gjør det."""
    if abs(eksakt - gal) < max(abs_, rel * abs(eksakt)) * 1.05:
        raise Avvis("en gal metode gir et svar innenfor toleransen")


def _sum(delene, summen, d=3):
    """Tallene som vises i en utregning, må summere til totalen som vises."""
    if abs(sum(rund(x, d) for x in delene) - rund(summen, d)) > 1e-9:
        raise Avvis("de viste tallene summerer ikke")


def _former(fam, former):
    """Velger formen først og trekker tall til de er gode, så formene som ofte gir Avvis, ikke forsvinner.
       Samme form flere ganger i listen gir den større vekt."""
    def dek(lag):
        def fn(r):
            for _ in range(KAST.get(fam, 0)):
                r.random()
            form = r.choice(former)
            for _ in range(300):
                try:
                    return lag(r, form)
                except Avvis:
                    continue
            raise Avvis(f"fant ingen gode tall for formen {form}")
        fn.lag, fn.former = lag, former
        return fn
    return dek


def _pris(r, q, x, kand, kort, full, enhet="NOK", hjelp=None, rel=0.002, fast=0):
    """Svaret er en pris eller en kurs."""
    d = _des(x)
    foran = enhet + NBSP if re.fullmatch(r"[A-Z]{3}", enhet) else ""
    alt = [R(foran + tall(x, d), x)] + [F(foran + tall(v, d), t, v) for v, t in _velg(r, x, kand, fast=fast)]
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(enhet=enhet, rel=rel))


FRITT = "You can borrow and lend at the risk-free rate and sell the share short. There are no costs."


# ---------------------------------------------------------------------------
# forward-pris · Terminpris på aksje og indeks
# ---------------------------------------------------------------------------
@familie("forward-pris", tema="forward", antall=8, tittel="Fair forward price of a share or an index",
         hjelp=hjelp3(
             "A forward fixes today the price you pay later for an asset. You find the price that makes the contract fair, so that "
             "nobody can earn a free profit.",
             "F<sub>0</sub> = S<sub>0</sub>[(1 + r<sub>f</sub>)/(1 + d)]<sup>T</sup>. S<sub>0</sub> is the price today, r<sub>f</sub> "
             "the risk-free rate, d the dividend yield and T the number of years to delivery. It is on the formula sheet. "
             "Without dividends d = 0.",
             "<p><b>Step 1: today's price.</b> Start with what the asset costs now. Forecasts do not enter.</p>"
             "<p><b>Step 2: the financing.</b> Let the price grow at the risk-free rate until delivery. If the rate differs from year "
             "to year, use each year's own rate.</p>"
             "<p><b>Step 3: the income.</b> The owner of the asset collects the dividends and the forward buyer does not. Decide which "
             "way that moves the price.</p>"
             "<p><b>Step 4: turn it around</b> if the forward price is given and something else is missing.</p>"
             "<p><b>Watch out:</b> the exponent is the time to delivery in years.</p>",
         ))
@_former("forward-pris", ["aksje", "aksje", "to", "zcb", "indeks", "indeks", "indeks", "implisitt"])
def _(r, form):
    ide = ("<p><b>What makes a forward price fair.</b> You can get the share on the delivery day in two ways. Buy it forward and pay "
           f"{F_0} then. Or buy it today with borrowed money and repay the loan then. Both give you the same share on the same day, "
           "so they must cost the same.</p>")
    if form == "aksje":
        navn = r.choice(AKSJER)
        S = r.choice([60, 75, 80, 90, 120, 150, 160, 180, 240, 250, 320, 400, 450])
        T = r.choice([0.5, 0.5, 2, 2, 3, 3])
        p = r.choice([2.5, 3.0, 3.5, 4.0, 4.5, 5.0])
        e = r.choice([7, 8, 9, 10, 11])
        rf, tid, adj = p / 100, *TID[T]
        F0 = S * (1 + rf) ** T
        q = (f"<p>The share of {navn} trades at NOK {S}. It pays no dividends for the next {tid}. The risk-free rate is {_pt(p)} a "
             f"year with annual compounding. Analysts expect the share to return {e}% a year.</p>"
             f"<p>What is the fair {adj} forward price?</p>")
        kand = [
            (S * (1 + e / 100) ** T, f"The price is grown with the expected return of {e}%. The seller can finance the share with a "
                                     f"risk-free loan, so the expected return does not enter."),
            (S, "This is what the share costs today. The forward buyer pays later, so the seller must also be paid for the interest "
                "until delivery."),
            (S / (1 + rf) ** T, "Today's price is discounted. The forward price is paid at delivery, so today's price must be moved "
                                "forward in time and not back."),
            (S * (1 + rf), "Interest for one full year. Count the time to delivery once more." if T < 1 else
                           f"Interest for one year only. Delivery is {tid} away."),
        ]
        vekst = (1 + rf) ** T
        rel = 0.001 if T > 1 else 0.002
        _godta(F0, S * rund(vekst, 3), rel=rel)
        if T > 1:
            _skill(F0, S * (1 + rf * T), rel=rel)        # renter uten rentes rente
        kort = (f"<p><b>NOK {_vis(F0)}.</b> {F_0} = {S} × {_opp(1 + rf, T)}. There are no dividends, so d = 0. The expected return "
                f"plays no role.</p>")
        full = (ide
                + f"<p><b>Step 1: the loan.</b> Borrow NOK {S} and buy the share. In {tid} the debt is {S} × {_opp(1 + rf, T)} = {S} × "
                  f"{tall(vekst, 6)} = {_vis(F0)}.</p>"
                  f"<p><b>Step 2: the dividends.</b> There are none, so nothing is deducted.</p>"
                  f"<p><b>Step 3: the price.</b> The forward must cost the same: {F_0} = <b>NOK {_vis(F0)}</b>.</p>"
                  f"<p><b>Why {e}% is not used.</b> The expected return is the reward for the risk of owning the share. The seller who "
                  f"holds the share for you takes no risk, because your price is already fixed. The interest is all the seller needs.</p>"
                  f"<p><b>Check:</b> {_vis(F0)} − {S} = {tall(F0 - S, 3)}. That is the interest on the loan and nothing else.</p>"
                  f"<p><b>Remember:</b> today's price plus interest until delivery.</p>")
        return _pris(r, q, F0, kand, kort, full, rel=rel)

    if form == "to":
        S = r.choice([600, 800, 1200, 1400, 1600, 2400])
        p1 = r.choice([1.5, 2.0, 2.5, 3.0])
        p2 = round(p1 + r.choice([1.0, 1.25, 1.5, 2.25, 2.5]), 2)
        a, b = p1 / 100, p2 / 100
        F0 = S * (1 + a) * (1 + b)
        q = (f"<p>A stock index stands at {tall(S)} and pays no dividends. The risk-free rate is {_pt(p1)} in the first year and "
             f"{_pt(p2)} in the second year.</p><p>You sign a contract today. In two years you receive the value of the index in "
             f"cash and pay a fixed price. Which fixed price makes the contract worth zero today?</p>")
        kand = [
            (S, "This is the index today. You pay the fixed price in two years, so two years of interest are missing."),
            (S * (1 + a), "Only the first year's interest is included. You pay in two years."),
            (S / ((1 + a) * (1 + b)), "This is the index discounted for two years. Your payment comes at the end, so move today's value "
                                      "forward."),
            (S * (1 + b) ** 2, f"The second year's rate of {_pt(p2)} is used in both years. The first year has its own rate."),
        ]
        _godta(F0, S * rund((1 + a) * (1 + b), 3), rel=0.0005)
        _skill(F0, S * (1 + a + b), rel=0.0005)          # rentene lagt sammen
        kort = (f"<p><b>{_vis(F0)}.</b> {F_0} = {tall(S)} × {_et(1 + a)} × {_et(1 + b)}. The contract is a forward and the fixed "
                f"price is the forward price.</p>")
        full = (
            "<p><b>What this contract is.</b> You receive an uncertain value later and pay a price that is fixed today. That is a "
            "forward contract. The fixed price that makes it worth zero is the forward price.</p>"
            f"<p><b>Step 1: what you receive.</b> The value of the index in two years. You can get exactly that by buying the index "
            f"today, so it is worth {tall(S)} now.</p>"
            f"<p><b>Step 2: what you pay.</b> A fixed amount {F_0} in two years. Today it is worth {F_0}/({_et(1 + a)} × "
            f"{_et(1 + b)}).</p>"
            f"<p><b>Step 3: make them equal.</b> {F_0} = {tall(S)} × {_et(1 + a)} × {_et(1 + b)} = {tall(S)} × "
            f"{_et((1 + a) * (1 + b), 4)} = <b>{_vis(F0)}</b>.</p>"
            f"<p><b>Check:</b> buy the index for {tall(S)} with a loan that is rolled over after one year. The debt is "
            f"{_pr(S * (1 + a))} after year 1 and {_vis(F0)} after year 2.</p>"
            "<p><b>Remember:</b> each year grows with its own rate.</p>")
        return _pris(r, q, F0, kand, kort, full, enhet="", rel=0.0005)

    if form == "zcb":
        navn = r.choice(AKSJER)
        S = r.choice([80, 120, 150, 160, 180, 250, 320, 400])
        T = r.choice([2, 3])
        y = r.choice([2.6, 2.9, 3.2, 3.7, 4.1, 4.4]) / 100
        tid, adj = TID[T]
        P = rund(100 / (1 + y) ** T, 2)
        F0 = S * 100 / P
        yt = (100 / P) ** (1 / T) - 1
        q = (f"<p>The share of {navn} trades at NOK {S} and pays no dividends. A risk-free zero-coupon bond that pays NOK 100 in "
             f"{tid} costs NOK {tall(P, 2)} today.</p><p>What is the fair {adj} forward price of the share?</p>")
        kand = [
            (S * P / 100, "The ratio is upside down. It discounts the share price, but the forward price is an amount paid at the end."),
            (S, "This is the price for delivery today. The bond price shows that money now is worth more than money later."),
            (S + 100 - P, f"The bond's discount of NOK {tall(100 - P, 2)} is added in kroner. That is the interest on "
                          f"NOK {tall(P, 2)}, not on the price of the share."),
            (S * (1 + yt), f"This is interest for one year. The bond price covers {'both' if T == 2 else 'all three'} years."),
        ]
        _godta(F0, S * (1 + rund(yt, 3)) ** T, rel=0.001)
        _skill(F0, S * (1 + yt * T), rel=0.001)          # renter uten rentes rente
        kort = (f"<p><b>NOK {_vis(F0)}.</b> The bond turns {tall(P, 2)} into 100. So {F_0} = {S} × 100/{tall(P, 2)}.</p>")
        full = (ide
                + f"<p><b>Step 1: read the interest from the bond.</b> NOK {tall(P, 2)} today becomes NOK 100 in {tid}. Every krone grows by "
                  f"the factor 100/{tall(P, 2)} = {tall(100 / P, 6)}. That factor is (1 + r<sub>f</sub>)<sup>{T}</sup>.</p>"
                  f"<p><b>Step 2: the loan for the share.</b> {S} × {tall(100 / P, 6)} = <b>NOK {_vis(F0)}</b>. That is the forward "
                  f"price.</p>"
                  f"<p><b>Check:</b> the bond yields {pst(yt, 3)} a year and {S} × {tall(1 + yt, 5)}<sup>{T}</sup> gives the same. You "
                  f"never need the yield itself.</p>"
                  f"<p><b>Remember:</b> dividing by the price of a zero is the same as adding interest for the whole period.</p>")
        return _pris(r, q, F0, kand, kort, full, rel=0.001)

    # indeks og implisitt: utbytterente
    S = r.choice([700, 800, 900, 1100, 1200, 1250, 1400, 1600, 1800, 2200])
    d = r.choice([1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5])
    p = r.choice([2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
    if abs(p - d) < 0.9:
        raise Avvis("rente og utbytterente for like")
    a, b = p / 100, d / 100
    if form == "indeks":
        T = r.choice([1, 2, 2, 3])
        tid, adj = TID[T]
        F0 = S * ((1 + a) / (1 + b)) ** T
        _godta(F0, S * (1 + a - b) ** T)                 # lysbildets versjon
        _godta(F0, S * rund((1 + a) / (1 + b), 3) ** T)
        q = (f"<p>A stock index stands at {tall(S)}. Its dividend yield is {_pt(d)} a year and the risk-free rate is {_pt(p)} a year, both "
             f"with annual compounding.</p><p>What is the fair price of a future on the index with delivery in {tid}?</p>")
        kand = [
            (S * (1 + a) ** T, "The dividends are forgotten. The buyer of the future does not receive them, so the price must be below the "
                               "full loan with interest."),
            (S * ((1 + a) * (1 + b)) ** T, "The dividends are added on top of the interest. They are income for the owner of the index, "
                                           "so they pull the other way."),
            (S * ((1 + b) / (1 + a)) ** T, "The two rates have changed places. Interest makes it more expensive to hold the index and "
                                           "dividends make it cheaper."),
            (S / (1 + b) ** T, "Only the dividends are taken into account. The interest on the money tied up in the index is missing."),
            (S * (1 + a) / (1 + b), f"This is the price for delivery in one year. Here delivery is {tid} away.") if T > 1 else None,
        ]
        opp = a > b
        kort = (f"<p><b>{_vis(F0)}.</b> {F_0} = {tall(S)} × "
                + (f"({_et(1 + a)}/{_et(1 + b)})<sup>{T}</sup>" if T > 1 else f"{_et(1 + a)}/{_et(1 + b)}") + ". Interest pulls the "
                f"price up and dividends pull it down.</p>")
        full = (
            "<p><b>What makes the price fair.</b> You can own the index on the delivery day in two ways: buy the future, or buy the index "
            "today with borrowed money. The second way costs interest, but it also gives you the dividends. The two must cost the same.</p>"
            f"<p><b>Step 1: how much index you need.</b> Put the dividends back into the index and your holding grows by {_pt(d)} a year. "
            f"To own one unit at delivery you buy 1/{_opp(1 + b, T)} = {tall((1 + b) ** -T, 6)} units today. They cost "
            f"{tall(S * (1 + b) ** -T, 3)}.</p>"
            f"<p><b>Step 2: the loan.</b> It grows to {tall(S * (1 + b) ** -T, 3)} × {_opp(1 + a, T)} = <b>{_vis(F0)}</b>. That is the "
            f"fair price of the future.</p>"
            f"<p><b>In one line, as on the formula sheet:</b> {F_0} = {tall(S)} × ({_et(1 + a)}/{_et(1 + b)})"
            + (f"<sup>{T}</sup>" if T > 1 else "") + f" = {_vis(F0)}.</p>"
            f"<p><b>Check:</b> the interest rate is {'higher' if opp else 'lower'} than the dividend yield, so the future must be priced "
            f"{'above' if opp else 'below'} the index. It is. The slides use the shortcut (1 + r<sub>f</sub> − d)<sup>T</sup>, which gives "
            f"{tall(S * (1 + a - b) ** T, 3)}. The formula sheet is exact.</p>"
            "<p><b>Remember:</b> interest on top, dividends below.</p>")
        return _pris(r, q, F0, kand, kort, full, enhet="", fast=1)

    # implisitt: utbytterenten som ligger i futuresprisen
    F0 = rund(S * (1 + a) / (1 + b), 0)
    dd = (1 + a) * S / F0 - 1
    if abs(a - b) < 0.012 or not 0.012 < dd < 0.05:
        raise Avvis("for liten forskjell")
    snarvei = 1 + a - F0 / S
    if abs(snarvei - dd) > 0.0007:
        raise Avvis("lysbildets versjon gir et annet svar")
    q = (f"<p>A stock index stands at {tall(S)}. A future on the index with delivery in one year trades at {tall(F0)}. The risk-free rate "
         f"is {_pt(p)}. There is no arbitrage.</p><p>Which dividend yield on the index is built into the price of the future?</p>")
    gap = abs(F0 / S - 1)
    kand = [
        (gap, "This is how much the future differs from the index. It is interest and dividends together, not the dividends alone."),
        (a, "This is the risk-free rate. It would be the dividend yield only if the future cost the same as the index."),
        (a + gap, "The gap between the two prices is added to the interest rate. Ask first which way dividends move the future.")
        if F0 > S else
        (a - gap, "The gap between the two prices is deducted from the interest rate. Ask first which way dividends move the future."),
    ]
    alt = [R(pst(dd, 3), dd)] + [F(pst(v, 3), t, v) for v, t in _velg(r, dd, kand, minst=0.002)]
    kort = (f"<p><b>{pst(dd, 3)}.</b> {F_0} = S<sub>0</sub>(1 + r<sub>f</sub>)/(1 + d), so 1 + d = {tall(S)} × {_et(1 + a)}/{tall(F0)} = "
            f"{tall(1 + dd, 5)}.</p>")
    full = (
        "<p><b>What the price of the future tells you.</b> The future is the index plus interest minus dividends. You know the index, the "
        "future and the interest rate. The dividends are what is left.</p>"
        f"<p><b>Step 1: the price without dividends.</b> {tall(S)} × {_et(1 + a)} = {_pr(S * (1 + a))}.</p>"
        f"<p><b>Step 2: compare.</b> The future trades at only {tall(F0)}. The gap is there because the buyer of the future misses the "
        f"dividends.</p>"
        f"<p><b>Step 3: solve.</b> 1 + d = {_pr(S * (1 + a))}/{tall(F0)} = {tall(1 + dd, 5)}, so d = <b>{pst(dd, 3)}</b>.</p>"
        f"<p><b>Check:</b> the future is {'above' if F0 > S else 'below'} the index, so the interest rate must be "
        f"{'above' if F0 > S else 'below'} the dividend yield. {_pt(p)} is {'above' if F0 > S else 'below'} {pst(dd, 3)}.</p>"
        "<p><b>Remember:</b> three of the four numbers in the formula always give the last one.</p>")
    return sporsmal(q, alt, kort, full, tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.07))


# ---------------------------------------------------------------------------
# forward-vare · Vare med lagringskostnad
# ---------------------------------------------------------------------------
# (ubestemt form, enhet, flertall, valuta, priser i dag, kjøper, mengder)
VARER = [
    ("a barrel of crude oil", "barrel", "barrels", "USD", [64, 72, 78, 84, 92, 96], "A refinery", [20_000, 40_000, 50_000]),
    ("a tonne of wheat", "tonne", "tonnes", "EUR", [190, 210, 220, 240, 260], "A flour mill", [4_000, 6_000, 8_000]),
    ("a tonne of copper", "tonne", "tonnes", "USD", [8200, 8600, 9000, 9400], "A cable maker", [150, 200, 300]),
    ("a tonne of aluminium", "tonne", "tonnes", "USD", [2200, 2300, 2400, 2600], "A window factory", [400, 500, 800]),
    ("a cubic metre of timber", "cubic metre", "cubic metres", "NOK", [640, 700, 760, 820], "A house builder", [2_000, 3_000, 5_000]),
]


@familie("forward-vare", tema="forward", antall=6, tittel="Forward on a commodity with storage costs",
         hjelp=hjelp3(
             "A commodity must be stored until delivery. Somebody pays for the storage and for the money tied up. You find how that "
             "shows up in the forward price.",
             "Forward price = price today + interest + storage. If the owner has some income or benefit from holding the good, deduct it. "
             "This is the cost of carry. It is not on the formula sheet, which only has the version with a dividend yield.",
             "<p><b>Step 1: the loan.</b> Think of buying the good today with borrowed money. What is the debt at delivery?</p>"
             "<p><b>Step 2: the storage.</b> Find what it costs until delivery and when it is paid. Count every year.</p>"
             "<p><b>Step 3: add up.</b> The forward price covers the debt and the storage.</p>"
             "<p><b>Step 4: turn it around</b> if the forward price is given and the storage or the benefit is missing.</p>"
             "<p><b>Watch out:</b> storage is a cost for the owner, so it works the opposite way of a dividend.</p>",
         ))
@_former("forward-vare", ["prosent", "belop", "toar", "mengde", "balanse", "fordel"])
def _(r, form):
    ubest, en, fl, val, priser, kjoper, mengder = r.choice(VARER)
    S = r.choice(priser)
    p = r.choice([3.0, 3.5, 4.0, 4.5, 5.0])
    a = p / 100
    Vare = ubest[0].upper() + ubest[1:]
    ide = (f"<p><b>Where the price comes from.</b> The seller of the forward can secure the delivery today: buy the good with "
           f"borrowed money, store it and hand it over at delivery. The forward price must cover exactly what that costs.</p>")
    ark = "<p>The formula sheet has only the version with a dividend yield. Storage is the opposite of a dividend, so it is added.</p>"

    if form == "prosent":
        c = r.choice([2.0, 2.5, 3.0, 3.5, 4.0])
        if abs(c - p) < 0.4:
            raise Avvis("rente og lagring for like")
        F0 = S * (1 + a + c / 100)
        _skill(F0, S * (1 + a) * (1 + c / 100), rel=0.001)      # renter også på lagringen
        q = (f"<p>{Vare} costs {val} {tall(S)} today. Storage and insurance for one year cost {_pt(c)} of today's price and are paid at "
             f"the end of the year. The risk-free rate is {_pt(p)} a year.</p><p>What is the fair one-year forward price?</p>")
        kand = [
            (S * (1 + a), "The storage is missing. Whoever delivers in a year must keep the good until then."),
            (S * (1 + a - c / 100), "The storage is deducted. It is a cost for the owner, so it moves the price the same way as interest."),
            (S * (1 + c / 100), "The interest is missing. Money is tied up in the good for a year."),
            (S, "This is the price for delivery today. Holding the good for a year costs both interest and storage."),
        ]
        kort = (f"<p><b>{val} {_vis(F0)}.</b> {F_0} = {tall(S)} × (1 + {_pt(p)} + {_pt(c)}) = {tall(S)} × "
                f"{_et(1 + a + c / 100, 3)}. Interest and storage are both costs.</p>")
        full = (ide
                + f"<p><b>Step 1: the loan.</b> Borrow {val} {tall(S)} and buy the good. In one year the debt is {tall(S)} × {_et(1 + a)} = "
                  f"{_pr(S * (1 + a))}.</p>"
                  f"<p><b>Step 2: the storage.</b> {_pt(c)} of {tall(S)} is {_pr(S * c / 100)}, paid at the end of the year.</p>"
                  f"<p><b>Step 3: add up.</b> {F_0} = {_pr(S * (1 + a))} + {_pr(S * c / 100)} = <b>{val} {_vis(F0)}</b>.</p>"
                + ark +
                f"<p><b>Check:</b> the forward price is {_pt(p + c)} above today's price. That is {_pt(p)} interest plus {_pt(c)} storage.</p>"
                "<p><b>Remember:</b> costs of holding the asset are added and income is deducted.</p>")
        return _pris(r, q, F0, kand, kort, full, enhet=val, rel=0.001)

    if form == "belop":
        u = rund(S * r.choice([0.024, 0.028, 0.032, 0.036]), 1 if S < 150 else 0)
        if p < 4.5:
            raise Avvis("for lite mellom et halvt og et helt års rente")
        F0 = S * (1 + a) ** 0.5 + u
        _godta(F0, S * rund((1 + a) ** 0.5, 3) + u, rel=0.0005)
        _skill(F0, (S + u) * (1 + a) ** 0.5, rel=0.0005)        # renter også på lagringen
        q = (f"<p>{Vare} costs {val} {tall(S)} today. Storage until delivery costs {val} {_pr(u)} per {en} and is paid at delivery. The "
             f"risk-free rate is {_pt(p)} a year with annual compounding.</p><p>What is the fair six-month forward price?</p>")
        kand = [
            (S * (1 + a) ** 0.5, "The storage is missing. The seller must keep the good for six months and pay for it."),
            (S * (1 + a) + u, "Interest for a full year. The money is tied up for six months only."),
            (S + u, "The interest is missing. The seller ties up money in the good until delivery."),
            (S * (1 + a) ** 0.5 - u, "The storage is deducted. It is a cost for the owner and not an income."),
        ]
        kort = (f"<p><b>{val} {_vis(F0)}.</b> {F_0} = {tall(S)} × {_opp(1 + a, 0.5)} + {_pr(u)} = {tall(S * (1 + a) ** 0.5, 3)} + "
                f"{_pr(u)}.</p>")
        _sum([S * (1 + a) ** 0.5, u], F0)
        full = (ide
                + f"<p><b>Step 1: the loan.</b> Six months is half a year, so the exponent is 0.5. The debt at delivery is {tall(S)} × "
                  f"{_opp(1 + a, 0.5)} = {tall(S)} × {tall((1 + a) ** 0.5, 6)} = {tall(S * (1 + a) ** 0.5, 3)}.</p>"
                  f"<p><b>Step 2: the storage.</b> {_pr(u)} is already the cost for the whole period. It is paid at delivery, so it carries "
                  f"no interest.</p>"
                  f"<p><b>Step 3: add up.</b> {F_0} = {tall(S * (1 + a) ** 0.5, 3)} + {_pr(u)} = <b>{val} {_vis(F0)}</b>.</p>"
                + ark +
                f"<p><b>Check:</b> the forward price exceeds today's price by {tall(F0 - S, 3)}. Interest is {tall(S * (1 + a) ** 0.5 - S, 3)} "
                f"and storage is {_pr(u)}.</p>"
                "<p><b>Remember:</b> move every amount to the delivery day, then add.</p>")
        return _pris(r, q, F0, kand, kort, full, enhet=val, rel=0.0005)

    if form == "toar":
        u = rund(S * r.choice([0.026, 0.03, 0.034, 0.038]), 1 if S < 150 else 0)
        F0 = S * (1 + a) ** 2 + u * (1 + a) + u
        q = (f"<p>{Vare} costs {val} {tall(S)} today. Storage costs {val} {_pr(u)} per {en} a year and is paid at the end of each year. The "
             f"risk-free rate is {_pt(p)} a year.</p><p>What is the fair two-year forward price?</p>")
        kand = [
            (S * (1 + a) ** 2 + u, "Storage is counted for one year only. The good lies in storage for two."),
            (S * (1 + a) ** 2, "The storage is missing. It is paid twice before delivery."),
            (S * (1 + a) + u, "This is the one-year forward price. Delivery is two years away."),
            (S * (1 + a) ** 2 - u * (1 + a) - u, "The storage is deducted. It is a cost for the owner and not an income."),
            (S + 2 * u, "The interest is missing. Money is tied up in the good for two years."),
        ]
        ledd = [S * (1 + a) ** 2, u * (1 + a), u]
        _sum(ledd, F0)
        _godta(F0, S * rund((1 + a) ** 2, 3) + u * (1 + a) + u, rel=0.0005)
        _skill(F0, S * (1 + a) ** 2 + 2 * u, rel=0.0005)        # ingen renter på den første regningen
        _skill(F0, S * (1 + 2 * a) + u * (1 + a) + u, rel=0.0005)
        kort = (f"<p><b>{val} {_vis(F0)}.</b> {F_0} = {tall(S)} × {_opp(1 + a, 2)} + {_pr(u)} × {_et(1 + a)} + {_pr(u)}.</p>")
        full = (ide
                + f"<p><b>Step 1: the loan for the good.</b> {tall(S)} × {_opp(1 + a, 2)} = {_pr(ledd[0])}.</p>"
                  f"<p><b>Step 2: the first storage bill.</b> It is paid after one year with borrowed money, so it grows with one year of "
                  f"interest: {_pr(u)} × {_et(1 + a)} = {_pr(ledd[1])}.</p>"
                  f"<p><b>Step 3: the second storage bill.</b> It is paid at delivery: {_pr(u)}.</p>"
                  f"<p><b>Step 4: add up.</b> {F_0} = {_pr(ledd[0])} + {_pr(ledd[1])} + {_pr(u)} = <b>{val} {_vis(F0)}</b>.</p>"
                + ark +
                f"<p><b>Check:</b> one year at a time gives the same. After year 1 the debt is {tall(S)} × {_et(1 + a)} + {_pr(u)} = "
                f"{_pr(S * (1 + a) + u)}. After year 2 it is {_pr(S * (1 + a) + u)} × {_et(1 + a)} + {_pr(u)} = {_vis(F0)}.</p>"
                "<p><b>Remember:</b> a cost paid before delivery also grows with interest until delivery.</p>")
        return _pris(r, q, F0, kand, kort, full, enhet=val, rel=0.0005)

    if form == "mengde":
        Q = r.choice(mengder)
        L = rund(S * Q * r.choice([0.024, 0.028, 0.032, 0.036]), -3)
        X = Q * S * (1 + a) + L
        _skill(X, (Q * S + L) * (1 + a), rel=0.001)             # renter også på lagringen
        q = (f"<p>{kjoper} needs {tall(Q)} {fl} of {ubest.split(' of ')[1]} in one year and buys all of it forward today at the fair price. One {en} "
             f"costs {val} {tall(S)} now. Storing the whole quantity for a year costs {val} {tall(L)}, paid at the end of the year. The "
             f"risk-free rate is {_pt(p)}.</p><p>How much does the buyer pay in total at delivery?</p>")
        kand = [
            (Q * S * (1 + a), "The storage is missing. The buyer of the forward avoids the storage and pays for it through the price."),
            (Q * S + L, "The interest is missing. The seller ties up money in the good for a year."),
            (Q * S * (1 + a) - L, "The storage is deducted. It is a cost for the owner and not an income."),
            (Q * S, "This is what the quantity costs for delivery today. Both interest and storage are missing."),
        ]
        alt = [R(f"{val} {tall(X)}", X)] + [F(f"{val} {tall(v)}", t, v) for v, t in _velg(r, X, kand)]
        kort = (f"<p><b>{val} {tall(X)}.</b> {tall(Q)} × {tall(S)} × {_et(1 + a)} + {tall(L)}. The fair forward price covers interest and "
                f"storage.</p>")
        full = (ide
                + f"<p><b>Step 1: the value today.</b> {tall(Q)} × {tall(S)} = {tall(Q * S)}.</p>"
                  f"<p><b>Step 2: the interest.</b> {tall(Q * S)} × {_et(1 + a)} = {tall(Q * S * (1 + a))}.</p>"
                  f"<p><b>Step 3: the storage.</b> {tall(Q * S * (1 + a))} + {tall(L)} = <b>{val} {tall(X)}</b>.</p>"
                  f"<p><b>Check:</b> per {en} that is {_pr(X / Q)}. Today's price is {tall(S)}, so the buyer pays {_pr(X / Q - S)} more. "
                  f"That is {_pr(S * a)} in interest and {_pr(L / Q)} in storage.</p>"
                  "<p><b>Why it is still fair.</b> The buyer could have bought and stored the good. That would have cost exactly the "
                  "same.</p>"
                  "<p><b>Remember:</b> a forward price above today's price is not a loss for the buyer.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=val, rel=0.001))

    if form == "balanse":
        andel = r.choice([0.018, 0.024, 0.03, 0.036, 0.042])
        F0 = rund(S * (1 + a + andel), 0 if S >= 150 else 1)
        u = F0 - S * (1 + a)
        q = (f"<p>{Vare} costs {val} {tall(S)} today and the one-year forward price is {val} {_pr(F0)}. The risk-free rate is {_pt(p)}. A "
             f"trader wants to buy the good with a loan, store it and sell it forward.</p><p>How much can the storage cost per {en}, paid at "
             f"the end of the year, before the trader loses money?</p>")
        kand = [
            (F0 - S, "The interest is forgotten. The trader must also repay the loan with interest at the end of the year."),
            (u / (1 + a), "This is the limit measured in today's money. The storage is paid at the end of the year."),
            (S * a, "This is the interest on the loan. It is a cost next to the storage."),
            (F0 - S + S * a, "The interest is added to the price gap. It is a cost for the trader and leaves less room for storage."),
        ]
        alt = [R(f"{val} {_vis(u)}", u)] + [F(f"{val} {tall(v, _des(u))}", t, v) for v, t in _velg(r, u, kand, fast=1)]
        kort = (f"<p><b>{val} {_vis(u)}.</b> {_pr(F0)} − {tall(S)} × {_et(1 + a)} = {_pr(F0)} − {_pr(S * (1 + a))}.</p>")
        full = ("<p><b>What you look for.</b> The trader buys now, sells at a price that is fixed today and has two costs on the way: "
                "interest and storage. At the limit the two costs use up the whole gap between the prices.</p>"
                f"<p><b>Step 1: the debt.</b> {tall(S)} × {_et(1 + a)} = {_pr(S * (1 + a))} is repaid at the end of the year.</p>"
                f"<p><b>Step 2: the income.</b> The forward sale brings in {_pr(F0)}, whatever the good costs then.</p>"
                f"<p><b>Step 3: what is left for storage.</b> {_pr(F0)} − {_pr(S * (1 + a))} = <b>{val} {_vis(u)}</b> per {en}.</p>"
                "<p><b>What it means.</b> With cheaper storage the trader earns a certain profit. With more expensive storage the trade loses money. "
                "At exactly this cost the forward price is fair.</p>"
                f"<p><b>Check:</b> {tall(S)} + {_pr(S * a)} interest + {_vis(u)} storage = {_pr(F0)}.</p>"
                "<p><b>Remember:</b> the forward price minus the debt is the room for storage.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=val, rel=0.002, abs=0.006))

    # fordel: nytten av å ha varen på lager (convenience yield)
    c = r.choice([2.0, 2.5, 3.0, 3.5])
    y0 = r.choice([1.6, 2.4, 3.2, 4.6, 5.4])
    F0 = rund(S * (1 + a + c / 100 - y0 / 100), 0 if S >= 150 else 1)
    vekst = F0 / S - 1
    y = a + c / 100 - vekst
    if abs(vekst) < 0.004:
        raise Avvis("terminprisen er nesten lik dagens pris")
    ulike(y, a, rel=0.03)
    q = (f"<p>{Vare} costs {val} {tall(S)} today. The risk-free rate is {_pt(p)} and storage costs {_pt(c)} of today's price a year, paid at "
         f"the end of the year. The one-year forward price is {val} {_pr(F0)}. That is less than interest and storage alone would give. The "
         f"gap is there because firms that hold the good benefit from having it at hand.</p>"
         f"<p>How large is this benefit for the year, in percent of today's price?</p>")
    kand = [
        (a - vekst, "The storage is forgotten. The owner carries both interest and storage."),
        (abs(vekst), "This is only the gap between the forward price and today's price. Interest and storage are missing."),
        (a + c / 100, "This is what it costs to hold the good. The benefit is the part that is not covered by the forward price."),
        (a + c / 100 + vekst, "The gap between the two prices has the wrong sign."),
        (c / 100 - vekst, "The interest is forgotten. The owner carries both interest and storage."),
    ]
    kand = [k for k in kand if k[0] > 0.002]
    alt = [R(pst(y, 3), y)] + [F(pst(v, 3), t, v) for v, t in _velg(r, y, kand, minst=0.0015)]
    kort = (f"<p><b>{pst(y, 3)}.</b> Interest and storage are {_pt(p + c)}. The forward price is only {pst(vekst, 3)} "
            f"{'above' if vekst > 0 else 'relative to'} today's price. The benefit covers the rest.</p>")
    full = ("<p><b>What the benefit is.</b> A firm with the good in its own store can keep going when deliveries fail. Owning the good is "
            "therefore worth something beyond its price. The buyer of a forward does not get this benefit, so the forward price is lower. It "
            "is called the convenience yield and works like a dividend.</p>"
            f"<p><b>Step 1: the price with only costs.</b> {tall(S)} × (1 + {_pt(p)} + {_pt(c)}) = {_pr(S * (1 + a + c / 100))}.</p>"
            f"<p><b>Step 2: the gap.</b> {_pr(S * (1 + a + c / 100))} − {_pr(F0)} = {_pr(S * (1 + a + c / 100) - F0)}.</p>"
            f"<p><b>Step 3: in percent.</b> {_pr(S * (1 + a + c / 100) - F0)}/{tall(S)} = <b>{pst(y, 3)}</b>.</p>"
            f"<p><b>Check:</b> {_pt(p)} + {_pt(c)} − {pst(y, 3)} = {pst(vekst, 3)}. That is how much the forward price differs from today's "
            f"price of {tall(S)}.</p>"
            "<p><b>Remember:</b> add costs, deduct income and benefits.</p>")
    return sporsmal(q, alt, kort, full,
                    tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.051))


# ---------------------------------------------------------------------------
# forward-utbytte · Aksje med kjente utbytter i kroner
# ---------------------------------------------------------------------------
@familie("forward-utbytte", tema="forward", antall=6, tittel="Forward on a share with known dividends",
         hjelp=hjelp3(
             "The owner of the share receives dividends before delivery. The buyer of the forward does not. You find what that does to the "
             "forward price.",
             "Forward price = share price with interest until delivery − dividends with interest until delivery. Only dividends paid before "
             "delivery count. This version with dividends in kroner is not on the formula sheet.",
             "<p><b>Step 1: the loan.</b> Buy the share with borrowed money. What is the debt at delivery?</p>"
             "<p><b>Step 2: which dividends count.</b> Mark on a time line the dividends that are paid before delivery.</p>"
             "<p><b>Step 3: move them.</b> Put each dividend in the bank from the day it is paid until delivery.</p>"
             "<p><b>Step 4: subtract.</b> The dividends pay part of the debt. The forward price covers the rest.</p>"
             "<p><b>Watch out:</b> a dividend paid after delivery goes to the buyer.</p>",
         ))
@_former("forward-utbytte", ["slutt", "midt", "to", "to", "etter", "implisitt"])
def _(r, form):
    navn = r.choice(AKSJER)
    S = r.choice([160, 180, 200, 240, 250, 300, 320, 360, 400, 450])
    p = r.choice([4.0, 4.5, 5.0, 5.5, 6.0])
    a = p / 100
    D = rund(S * r.choice([0.04, 0.045, 0.05, 0.055, 0.06, 0.065]))
    ide = ("<p><b>Why dividends lower the forward price.</b> The seller can buy the share today with a loan and keep it for you until "
           "delivery. Meanwhile the seller collects the dividends. They pay part of the loan, so you pay less at delivery.</p>")
    husk = ("<p><b>Remember:</b> the share with interest minus the dividends with interest. For an index the formula sheet does the same with "
            "a dividend yield.</p>")

    if form == "slutt":
        T = 0.5
        if p < 4.5:
            raise Avvis("for lite mellom et halvt og et helt års rente")
        G = S * (1 + a) ** T
        F0 = G - D
        _godta(F0, S * rund((1 + a) ** T, 3) - D, rel=0.001)
        q = (f"<p>The share of {navn} trades at NOK {S}. It pays a dividend of NOK {tall(D)} per share the day before delivery. The risk-free "
             f"rate is {_pt(p)} a year with annual compounding.</p><p>What is the fair six-month forward price?</p>")
        kand = [
            (G, "The dividend is forgotten. The buyer of the forward does not receive it and will not pay for it."),
            (G + D, "The dividend is added. It is income for the seller who holds the share, so it works against the interest."),
            (S - D, "The interest is missing. The seller ties up the price of the share for six months."),
            (S * (1 + a) - D, "Interest for a full year. Delivery is in six months."),
        ]
        kort = (f"<p><b>NOK {_vis(F0)}.</b> {F_0} = {S} × {_opp(1 + a, T)} − {tall(D)} = {tall(G, 3)} − {tall(D)}.</p>")
        full = (ide
                + f"<p><b>Step 1: the loan.</b> {S} × {_opp(1 + a, T)} = {S} × {tall((1 + a) ** T, 6)} = {tall(G, 3)}.</p>"
                  f"<p><b>Step 2: the dividend.</b> NOK {tall(D)} arrives the day before delivery, so it earns no interest worth counting.</p>"
                  f"<p><b>Step 3: subtract.</b> {F_0} = {tall(G, 3)} − {tall(D)} = <b>NOK {_vis(F0)}</b>.</p>"
                  f"<p><b>Check:</b> the forward price is below today's price of {S}. The interest is only {tall(G - S, 3)} and the dividend "
                  f"is {tall(D)}. When the dividend is larger than the interest, the forward price falls below the share price.</p>" + husk)
        if F0 > S:
            raise Avvis("sjekksetningen gjelder når utbyttet er større enn renten")
        return _pris(r, q, F0, kand, kort, full, rel=0.001)

    if form == "midt":
        t, naar, igjen = r.choice([(0.5, "six months", "six months"), (0.25, "three months", "nine months")])
        G, DD = S * (1 + a), D * (1 + a) ** (1 - t)
        F0 = G - DD
        if (DD - D) / F0 < 0.0013:
            raise Avvis("rentene på utbyttet drukner i toleransen")
        _godta(F0, G - D * rund((1 + a) ** (1 - t), 3), rel=0.001)
        _sum([G, -DD], F0)
        q = (f"<p>The share of {navn} trades at NOK {S}. It pays a dividend of NOK {tall(D)} per share in {naar}. The risk-free rate is "
             f"{_pt(p)} a year with annual compounding.</p><p>What is the fair one-year forward price?</p>")
        kand = [
            (G, "The dividend is forgotten. The buyer of the forward does not receive it and will not pay for it."),
            (G + DD, "The dividend is added. It is income for the seller who holds the share, so it works against the interest."),
            (S - D, "The interest is missing. The seller ties up the price of the share for a year."),
            (S, "This is the price for delivery today. Interest and dividend must both be included."),
        ]
        kort = (f"<p><b>NOK {_vis(F0)}.</b> {F_0} = {S} × {_et(1 + a)} − {tall(D)} × {_opp(1 + a, 1 - t)} = {_pr(G)} − "
                f"{tall(DD, 3)}.</p>")
        full = (ide
                + f"<p><b>Step 1: the loan.</b> {S} × {_et(1 + a)} = {_pr(G)} at delivery.</p>"
                  f"<p><b>Step 2: the dividend.</b> NOK {tall(D)} arrives in {naar}. It stays in the bank for the last {igjen}: {tall(D)} × "
                  f"{_opp(1 + a, 1 - t)} = {tall(DD, 3)}.</p>"
                  f"<p><b>Step 3: subtract.</b> {F_0} = {_pr(G)} − {tall(DD, 3)} = <b>NOK {_vis(F0)}</b>.</p>"
                  f"<p><b>Check in today's money:</b> the dividend is worth {tall(D)}/{_opp(1 + a, t)} = {tall(D / (1 + a) ** t, 3)} now. The "
                  f"share without it is worth {tall(S - D / (1 + a) ** t, 3)}. One year of interest gives {_vis(F0)}.</p>" + husk)
        return _pris(r, q, F0, kand, kort, full, rel=0.001)

    if form == "to":
        D2 = D + r.choice([1, 2, 3, 4])
        G, DD = S * (1 + a) ** 2, D * (1 + a)
        F0 = G - DD - D2
        _sum([G, -DD, -D2], F0)
        q = (f"<p>The share of {navn} trades at NOK {S}. It pays NOK {tall(D)} per share in one year and NOK {tall(D2)} per share in two "
             f"years. The risk-free rate is {_pt(p)} a year.</p><p>What is the fair price of a forward with delivery in two years, right "
             f"after the second dividend?</p>")
        kand = [
            (G, "Both dividends are forgotten. The buyer of the forward receives neither of them."),
            (G - D2, "Only the second dividend is deducted. The first one is also paid before delivery."),
            (S * (1 + a) - D, "This is the forward price for delivery in one year. Here you wait for two."),
            (G + DD + D2, "The dividends are added. They are income for the seller who holds the share, so they work against the interest."),
            (S - D - D2, "The interest is missing. The seller ties up the price of the share for two years."),
        ]
        kort = (f"<p><b>NOK {_vis(F0)}.</b> {F_0} = {S} × {_opp(1 + a, 2)} − {tall(D)} × {_et(1 + a)} − {tall(D2)} = {_pr(G)} − "
                f"{_pr(DD)} − {tall(D2)}.</p>")
        full = (ide
                + f"<p><b>Step 1: the loan.</b> {S} × {_opp(1 + a, 2)} = {_pr(G)} at delivery.</p>"
                  f"<p><b>Step 2: the first dividend.</b> It arrives after one year and earns interest for one more: {tall(D)} × "
                  f"{_et(1 + a)} = {_pr(DD)}.</p>"
                  f"<p><b>Step 3: the second dividend.</b> It arrives just before delivery: {tall(D2)}.</p>"
                  f"<p><b>Step 4: subtract.</b> {F_0} = {_pr(G)} − {_pr(DD)} − {tall(D2)} = <b>NOK {_vis(F0)}</b>.</p>"
                  f"<p><b>Check, one year at a time:</b> after year 1 the debt is {_pr(S * (1 + a))} − {tall(D)} = "
                  f"{_pr(S * (1 + a) - D)}. After year 2 it is {_pr(S * (1 + a) - D)} × {_et(1 + a)} − {tall(D2)} = {_vis(F0)}.</p>"
                + husk)
        return _pris(r, q, F0, kand, kort, full, rel=0.001)

    if form == "etter":
        D2 = D + r.choice([2, 3, 4, 5])
        G, DD = S * (1 + a), D * (1 + a) ** 0.5
        F0 = G - DD
        if (DD - D) / F0 < 0.0013:
            raise Avvis("rentene på utbyttet drukner i toleransen")
        _godta(F0, G - D * rund((1 + a) ** 0.5, 3), rel=0.001)
        _sum([G, -DD], F0)
        q = (f"<p>The share of {navn} trades at NOK {S}. It pays dividends of NOK {tall(D)} in six months and NOK {tall(D2)} in fifteen "
             f"months. The risk-free rate is {_pt(p)} a year with annual compounding.</p><p>What is the fair one-year forward price?</p>")
        kand = [
            (G - DD - D2, "Both dividends are deducted. Check who owns the share when the second one is paid."),
            (G, "No dividend is deducted. One of them is paid while the seller still holds the share."),
            (G - D2, "The wrong dividend is deducted. Put the two payment dates and the delivery on a time line."),
            (S - D, "The interest is missing. The seller ties up the price of the share for a year."),
        ]
        kort = (f"<p><b>NOK {_vis(F0)}.</b> Only the first dividend is paid before delivery. {F_0} = {S} × {_et(1 + a)} − {tall(D)} × "
                f"{_opp(1 + a, 0.5)} = {_pr(G)} − {tall(DD, 3)}.</p>")
        full = (ide
                + f"<p><b>Step 1: which dividends count.</b> Delivery is after twelve months. The dividend in six months goes to the seller who "
                  f"holds the share. The dividend in fifteen months goes to you, because you own the share by then. Leave it out.</p>"
                  f"<p><b>Step 2: the loan.</b> {S} × {_et(1 + a)} = {_pr(G)}.</p>"
                  f"<p><b>Step 3: the first dividend with six months of interest.</b> {tall(D)} × {_opp(1 + a, 0.5)} = {tall(DD, 3)}.</p>"
                  f"<p><b>Step 4: subtract.</b> {F_0} = {_pr(G)} − {tall(DD, 3)} = <b>NOK {_vis(F0)}</b>.</p>"
                  f"<p><b>Check:</b> the later dividend of NOK {tall(D2)} is part of what you buy. It is already in the share price today "
                  f"and in the share you receive.</p>" + husk)
        return _pris(r, q, F0, kand, kort, full, rel=0.001, fast=1)

    # implisitt: utbyttet som ligger i terminprisen
    F0 = rund(S * (1 + a) - D - r.choice([0, 0.5]), 1)
    U = S * (1 + a) - F0
    if abs(F0 - S) < 1.5:
        raise Avvis("terminprisen er nesten lik aksjekursen")
    q = (f"<p>The share of {navn} trades at NOK {S} and its one-year forward price is NOK {_pr(F0)}. The risk-free rate is {_pt(p)}. The share "
         f"pays one dividend, the day before delivery. There is no arbitrage.</p><p>How large is the dividend per share that the market "
         f"has built into the forward price?</p>")
    kand = [
        (S * a, "This is one year of interest on the share price. It pulls the forward price up."),
        (abs(F0 - S), "This is the gap between the two prices. Interest and dividend are mixed together in it."),
        (U / (1 + a), "This is the value of the dividend today. The question asks for the amount paid at delivery."),
        (abs(U - 2 * S * a), "The interest has the wrong sign. Without dividends the forward price would be above the share price."),
    ]
    alt = [R(f"NOK {_vis(U)}", U)] + [F(f"NOK {tall(v, _des(U))}", t, v) for v, t in _velg(r, U, kand)]
    kort = (f"<p><b>NOK {_vis(U)}.</b> Without a dividend the forward price would be {S} × {_et(1 + a)} = {_pr(S * (1 + a))}. It is "
            f"{_pr(F0)}. The dividend is the difference.</p>")
    full = (ide
            + f"<p><b>Step 1: the price without a dividend.</b> {S} × {_et(1 + a)} = {_pr(S * (1 + a))}.</p>"
              f"<p><b>Step 2: the actual price.</b> {_pr(F0)}. It is lower because the buyer misses the dividend.</p>"
              f"<p><b>Step 3: the difference.</b> {_pr(S * (1 + a))} − {_pr(F0)} = <b>NOK {_vis(U)}</b>.</p>"
              f"<p><b>Check:</b> the interest of {_pr(S * a)} lifts the price and the dividend of {_pr(U)} lowers it. Together the forward "
              f"price ends {_pr(abs(F0 - S))} {'above' if F0 > S else 'below'} the share price of {S}.</p>" + husk)
    return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK", rel=0.002, abs=0.01))


# ---------------------------------------------------------------------------
# forward-handel · Hvilke handler utnytter en feil terminpris
# ---------------------------------------------------------------------------
def _kjopstabell(S, G, F, pluss=0, minus=0, ting="share", hode="At delivery"):
    """Kjøp i dag med lån og salg på termin. G er gjelden ved levering, pluss er utbyttet du får og minus
       lagringen du betaler. Gevinsten er F − G + pluss − minus."""
    rader = [(f"Borrow {_pr(S)}", _bel(S), _bel(-G)), (f"Buy the {ting}", _bel(-S), f"+{S_T}")]
    if pluss:
        rader.append(("Receive the dividend", "0", _bel(pluss)))
    if minus:
        rader.append(("Pay for storage", "0", _bel(-minus)))
    rader += [(f"Sell the {ting} forward at {_pr(F)}", "0", f"{_pr(F)} − {S_T}"),
              ("<b>Total</b>", "<b>0</b>", f"<b>{_bel(F - G + pluss - minus)}</b>")]
    return _tabell(["Trade", "Today", hode], rader)


def _salgstabell(S, G, F, utbytte=0, spart=0, ting="share", hode="At delivery"):
    """Salg i dag, plassering til risikofri rente og kjøp på termin. Gevinsten er G − utbytte + spart − F."""
    forste = f"Sell the {ting} short" if not spart else f"Sell the {ting} from your own store"
    siste = f"−{S_T}".replace("−", MINUS)
    rader = [(forste, _bel(S), siste if not spart else f"{MINUS}{S_T} (what you gave up)"), (f"Lend {_pr(S)}", _bel(-S), _bel(G))]
    if utbytte:
        rader.append(("Pay the dividend to the lender of the share", "0", _bel(-utbytte)))
    if spart:
        rader.append(("Saved storage", "0", _bel(spart)))
    rader += [(f"Buy the {ting} forward at {_pr(F)}", "0", f"{S_T} − {_pr(F)}"),
              ("<b>Total</b>", "<b>0</b>", f"<b>{_bel(G - utbytte + spart - F)}</b>")]
    return _tabell(["Trade", "Today", hode], rader)


@familie("forward-handel", tema="forward", antall=6, tittel="Which trades exploit a wrong forward price", type="begrep",
         hjelp=hjelp3(
             "The forward price in the market may differ from the fair one. You decide which side is too cheap and which trades use it "
             "without risk.",
             "Compare the forward price with the cost of getting the asset today and keeping it until delivery. Buy the cheap side and sell "
             "the expensive side. The asset itself must cancel at delivery, so that no price risk is left.",
             "<p><b>Step 1: the fair price.</b> Today's price with interest until delivery. Add storage and deduct dividends.</p>"
             "<p><b>Step 2: compare</b> with the forward price in the market. Today's price alone tells you nothing.</p>"
             "<p><b>Step 3: pick the trades.</b> What is too expensive must be sold. The opposite trade today makes the risk disappear.</p>"
             "<p><b>Step 4: test them.</b> Let the price at delivery double. Your profit must stay the same.</p>"
             "<p><b>Watch out:</b> if the two prices are equal, no trade earns anything.</p>",
         ))
@_former("forward-handel", ["hoy", "lav", "utb_hoy", "utb_lik", "eier", "vare_lik"])
def _(r, form):
    navn = r.choice(AKSJER)
    p = r.choice([3.0, 3.5, 4.0, 4.5, 5.0])
    a = p / 100
    vare = form in ("eier", "vare_lik")
    ting = r.choice(["oil", "copper", "wheat"]) if vare else "share"
    kjop = f"Borrow money, buy the {ting} today and sell it forward"
    salg = (f"Sell the {ting} short, lend the money and buy it forward" if form != "eier" else
            f"Sell the {ting} today, lend the money and buy it back forward")
    ingen = "No trades do, because the forward price is fair"
    begge = f"Buy the {ting} today and buy it forward as well"
    lager = f"Keep the {ting} in the store and sell it forward today"
    motsatt = "This buys the expensive side and sells the cheap side. It locks in a certain loss."
    veddemal = "Both positions gain when the price rises and lose when it falls. That is a bet and not an arbitrage."
    husk = "<p><b>Remember:</b> find the fair price first. Then buy the cheap side and sell the expensive side.</p>"

    if not vare:
        S = r.choice([120, 150, 180, 200, 240, 250, 300, 320, 400])
        T = r.choice([1, 2]) if form in ("hoy", "lav") else 1
        tid, adj = TID[T]
        G = S * (1 + a) ** T
        D = rund(S * r.choice([0.04, 0.05, 0.06])) if form.startswith("utb") else 0
        fair = G - D
        if form == "hoy":
            F0 = rund(fair * r.choice([1.02, 1.025, 1.03, 1.04]))
        elif form == "lav":
            F0 = rund(S + (G - S) * r.choice([0.2, 0.3, 0.4, 0.5]))
        elif form == "utb_hoy":
            F0 = rund(fair + D * r.choice([0.3, 0.4, 0.5, 0.6]))
        else:
            F0 = fair
        if form == "utb_lik" and abs(fair - rund(fair, 1)) > 1e-9:
            raise Avvis("den rettferdige prisen har for mange desimaler til å bli notert")
        if form in ("hoy", "lav", "utb_hoy") and abs(F0 - fair) < 0.008 * S:
            raise Avvis("for liten feilprising")
        if form in ("lav", "utb_hoy") and F0 <= S and form == "lav":
            raise Avvis("terminprisen skal ligge over dagens kurs")
        utb = (f"pays a dividend of NOK {tall(D)} per share the day before delivery" if D else f"pays no dividends for the next {tid}")
        q = (f"<p>The share of {navn} trades at NOK {S} and {utb}. The {adj} forward price is NOK {_pr(F0)}. The risk-free rate is {_pt(p)} "
             f"a year. {FRITT}</p><p>Which trades give you a certain profit at delivery?</p>")
        steg1 = (f"<p><b>Step 1: the fair price.</b> {S} × {_opp(1 + a, T)}" + (f" − {tall(D)}" if D else "") + f" = {_pr(fair)}."
                 + (" The dividend is deducted because the buyer of the forward does not receive it." if D else "") + "</p>")
        if form in ("hoy", "utb_hoy"):
            alt = [R(kjop),
                   F(salg, motsatt if form == "hoy" else "This follows when the dividend is forgotten. A short seller must pay the dividend "
                                                         "to the lender of the share. Then the trade loses money."),
                   F(ingen, "The price you compare with is not the fair one. Move today's price to the delivery day" +
                     (" and treat the dividend correctly." if D else " with interest.")),
                   F(begge, veddemal)]
            kort = (f"<p><b>Buy today and sell forward.</b> The fair price is {_pr(fair)}. The market pays {_pr(F0)}, so the forward is the "
                    f"expensive side.</p>")
            full = (steg1
                    + f"<p><b>Step 2: compare.</b> The forward trades at {_pr(F0)}, which is {_pr(F0 - fair)} too much. Sell it forward."
                    + (f" Without the dividend you would compare with {_pr(G)} and think that the forward is cheap." if D else "") + "</p>"
                    + "<p><b>Step 3: remove the risk.</b> You have promised to deliver a share. Buy it today with a loan, so that you have "
                      "it ready.</p>" + _kjopstabell(S, G, F0, pluss=D)
                    + f"<p><b>Check:</b> {S_T} appears once with plus and once with minus. The profit of {_pr(F0 - fair)} per share does not "
                      f"depend on the share price at delivery.</p>" + husk)
        elif form == "lav":
            alt = [R(salg), F(kjop, "This follows when the forward price is compared with today's price. The loan also costs interest and "
                                    "that eats up more than the gap."),
                   F(ingen, "The price you compare with is not the fair one. Move today's price to the delivery day with interest."),
                   F(begge, veddemal)]
            kort = (f"<p><b>Sell short, lend and buy forward.</b> The fair price is {_pr(fair)}. The market asks only {_pr(F0)}, so the "
                    f"forward is the cheap side.</p>")
            full = (steg1
                    + f"<p><b>Step 2: compare.</b> The forward trades at {_pr(F0)}. That is above today's price of {S} but {_pr(fair - F0)} "
                      f"below the fair price. Buy it forward.</p>"
                      "<p><b>Step 3: remove the risk.</b> Buying forward alone is a bet on the share. Sell the share short today and lend the "
                      "money. At delivery you use the forward to give the share back.</p>" + _salgstabell(S, G, F0)
                    + f"<p><b>Check:</b> {S_T} cancels. The profit of {_pr(fair - F0)} per share is certain.</p>" + husk)
        else:
            alt = [R(ingen), F(salg, "This follows when the dividend is forgotten. A short seller must pay it to the lender of the share."),
                   F(kjop, "Add up the loan, the dividend and the forward price at delivery. Nothing is left."),
                   F(begge, veddemal)]
            kort = (f"<p><b>There is no arbitrage.</b> The fair price is {S} × {_et(1 + a)} − {tall(D)} = {_pr(fair)}. That is exactly the "
                    f"price in the market.</p>")
            full = (steg1
                    + f"<p><b>Step 2: compare.</b> The forward trades at exactly {_pr(F0)}. Neither side is cheap.</p>"
                      f"<p><b>Why it looks wrong.</b> Without the dividend you would compare with {_pr(G)} and think that the forward is too "
                      f"cheap by {tall(D)}. But the buyer of the forward misses the dividend of {tall(D)}. That is the whole gap.</p>"
                      "<p><b>Step 3: test the trades.</b> Buying today and selling forward gives nothing:</p>"
                    + _kjopstabell(S, G, F0, pluss=D)
                    + "<p>The opposite trades give zero too.</p>" + husk)
        return sporsmal(q, alt, kort, full)

    # varer: eieren kan spare lagringen og en rettferdig pris med lagring
    tall_ = {"oil": ("barrel", "barrels", "USD", [70, 80, 90], 1), "copper": ("tonne", "tonnes", "USD", [8000, 9000], 0),
             "wheat": ("tonne", "tonnes", "EUR", [200, 220, 250], 1)}[ting]
    en, fl, val, priser, des = tall_
    S = r.choice(priser)
    G = S * (1 + a)
    u = rund(S * r.choice([0.02, 0.025, 0.03, 0.035]), des)
    fair = G + u
    if form == "eier":
        F0 = rund(G + u * r.choice([0.3, 0.4, 0.5]), des)
        q = (f"<p>A trading firm has a store full of {ting}. One {en} costs {val} {tall(S)} today and the one-year forward price is {val} "
             f"{_pr(F0)}. Keeping a {en} in the store for a year costs {val} {_pr(u)}, paid at the end of the year. The risk-free rate is "
             f"{_pt(p)}. The firm needs the {ting} only in a year.</p><p>Which trades give the firm a certain profit at delivery?</p>")
        if fair - F0 < 0.007 * S:
            raise Avvis("for liten feilprising")
        alt = [R(salg),
               F(kjop, "This follows when the storage is forgotten. The firm must store what it buys. That costs more than the gap."),
               F(lager, "The firm then keeps paying for storage and gets too little for it in the forward price."),
               F(ingen, "Compare with the full cost of having the good in a year. It has more than one part.")]
        kort = (f"<p><b>Sell today, lend and buy back forward.</b> Holding a {en} for a year costs {_pr(G)} + {_pr(u)} = {_pr(fair)}. The "
                f"forward costs only {_pr(F0)}.</p>")
        full = (f"<p><b>Step 1: what it costs to hold the good.</b> The money tied up grows to {tall(S)} × {_et(1 + a)} = {_pr(G)}. Storage "
                f"adds {_pr(u)}. A {en} in the store therefore costs {_pr(fair)} at the end of the year. That is the fair forward price.</p>"
                f"<p><b>Step 2: compare.</b> The market delivers a {en} in a year for {_pr(F0)}. That is {_pr(fair - F0)} cheaper than keeping "
                f"it.</p><p><b>Step 3: the trades.</b> Let the market do the storing. Sell the {ting} now, lend the money and buy the {ting} "
                f"back forward.</p>"
                + _tabell(["Trade, per " + en, "Today", "In one year"], [
                    (f"Sell from the store", _bel(S), "0"), (f"Lend {_pr(S)}", _bel(-S), _bel(G)),
                    ("Storage you avoid", "0", _bel(u)), (f"Take delivery at {_pr(F0)}", "0", _bel(-F0)),
                    ("<b>Total</b>", "<b>0</b>", f"<b>{_bel(fair - F0)}</b>")])
                + f"<p><b>Check:</b> in a year the firm has its {ting} again and {_pr(fair - F0)} more per {en} than if it had kept it.</p>"
                + "<p><b>Remember:</b> only someone who owns the good can use a forward price that is too low. The saved storage is part of "
                  "the profit.</p>")
        return sporsmal(q, alt, kort, full)

    F0 = fair
    if abs(fair - rund(fair, 2)) > 1e-9:
        raise Avvis("den rettferdige prisen har for mange desimaler til å bli notert")
    q = (f"<p>One {en} of {ting} costs {val} {tall(S)} today. Storage for a year costs {val} {_pr(u)} per {en}, paid at the end of the year. The "
         f"one-year forward price is {val} {_pr(F0)} and the risk-free rate is {_pt(p)}. You can borrow and lend at this rate.</p>"
         f"<p>Which trades give you a certain profit at delivery?</p>")
    alt = [R(ingen),
           F(kjop, "This follows when the storage is forgotten. You must keep the good for a year and pay for it."),
           F(salg, "This buys at a price that covers interest and storage in full. Nothing is left for you."),
           F(begge, veddemal)]
    kort = (f"<p><b>There is no arbitrage.</b> The fair price is {tall(S)} × {_et(1 + a)} + {_pr(u)} = {_pr(fair)}. That is exactly the price "
            f"in the market.</p>")
    full = (f"<p><b>Step 1: the fair price.</b> The loan grows to {tall(S)} × {_et(1 + a)} = {_pr(G)}. Storage adds {_pr(u)}. Together "
            f"{_pr(fair)}.</p><p><b>Step 2: compare.</b> The forward trades at exactly {_pr(F0)}. Neither side is cheap.</p>"
            f"<p><b>Why it looks wrong.</b> The forward price is {_pr(F0 - G)} above the debt on the loan, so buying today and selling forward "
            f"looks like free money. But that amount is the bill for the storage.</p>"
            "<p><b>Step 3: test the trades.</b></p>" + _kjopstabell(S, G, F0, minus=u, ting=ting)
            + "<p><b>Remember:</b> for a commodity the fair price has two costs, interest and storage.</p>")
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# forward-arbitrasje · Gevinsten når terminprisen er feil
# ---------------------------------------------------------------------------
@familie("forward-arbitrasje", tema="forward", antall=8, tittel="Arbitrage profit when the forward price is wrong",
         hjelp=hjelp3(
             "The forward trades at the wrong price. You set up trades that cost nothing and carry no risk. You find what they earn.",
             "Profit at delivery = the gap between the forward price and the fair price. The fair price is today's price with interest, plus "
             "storage and minus dividends. The profit taken today is the same amount discounted at the risk-free rate.",
             "<p><b>Step 1: the fair price.</b> Move today's price to the delivery day. Remember what the owner pays or receives on the "
             "way.</p>"
             "<p><b>Step 2: which side is cheap?</b> If the forward is too expensive, sell it and buy the asset with a loan. If it is too "
             "cheap, buy it, sell the asset and lend the money.</p>"
             "<p><b>Step 3: write the table.</b> One row per trade, one column for today and one for delivery. The asset must cancel.</p>"
             "<p><b>Step 4: when is the profit paid?</b> Read whether the question wants it today or at delivery.</p>"
             "<p><b>Watch out:</b> the gap between the forward price and today's price is not the profit. Interest is missing.</p>",
         ))
@_former("forward-arbitrasje", ["hoy", "lav", "idag_lav", "idag_hoy", "utb_hoy", "utb_lav", "lager", "eier"])
def _(r, form):
    navn = r.choice(AKSJER)
    p = r.choice([3.0, 3.5, 4.0, 4.5, 5.0])
    a = p / 100
    T = r.choice([1, 2]) if form in ("hoy", "lav", "idag_hoy") else 1
    tid, adj = TID[T]
    diskont = (1 + a) ** T
    husk = "<p><b>Remember:</b> the profit is the gap to the fair price, not the gap to today's price.</p>"

    def ferdig(q, x, kand, kort, full, val="NOK", d=None, fast=1, slingring=0.0):
        """slingring er avviket som følger av en vekstfaktor rundet til tre desimaler."""
        d = _des(x) if d is None else d
        alt = [R(f"{val} {tall(x, d)}", x)] + [F(f"{val} {tall(v, d)}", t, v) for v, t in _velg(r, x, kand, fast=fast)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=val, rel=0.003, abs=max(slingring, 0.011 if d else 0) or None))

    if form in ("hoy", "lav"):
        S = r.choice([80, 120, 150, 160, 180, 200, 240, 250, 300, 320])
        G = S * diskont
        N = r.choice([1000, 2000, 5000])
        gir = 0.0006 * S if T == 2 else 0.0         # rundes 1.0816 til 1.082, flytter gevinsten seg inntil 0.0005 × S
        if form == "hoy":
            F0 = rund(G * r.choice([1.02, 1.03, 1.04, 1.05]))
            m = F0 - G
            _godta(m, F0 - S * rund(diskont, 3), rel=0.003, abs_=max(gir, 0.01))
            if T == 2:
                _skill(m, F0 - S * (1 + 2 * a), rel=0.003, abs_=gir)        # renter uten rentes rente
            if m < 0.012 * S:
                raise Avvis("for liten feilprising")
            q = (f"<p>The share of {navn} trades at NOK {S} and pays no dividends. The {adj} forward price is NOK {_pr(F0)}. The risk-free rate "
                 f"is {_pt(p)} a year. {FRITT}</p><p>You exploit the wrong forward price on {tall(N)} shares without any money of your own. How much do you "
                 f"earn at delivery?</p>")
            kand = [
                (N * (F0 - S), "The interest is forgotten. The loan for the shares must be repaid with interest."),
                (N * m / diskont, "This is the profit in today's money. The trades here pay out at delivery."),
                (N * (G - S), "This is the interest on the loan. It is a cost and not your profit."),
                (N * (F0 - S * (1 + a)), "The loan carries only one year of interest. It runs for two.") if T == 2 else None,
            ]
            kort = (f"<p><b>NOK {tall(N * m)}.</b> The fair price is {S} × {_opp(1 + a, T)} = {_pr(G)}. The forward pays {_pr(F0)}. The gap is "
                    f"{_pr(m)} per share.</p>")
            full = (f"<p><b>Step 1: the fair price.</b> {S} × {_opp(1 + a, T)} = {_pr(G)}.</p>"
                    f"<p><b>Step 2: which side is cheap?</b> The market pays {_pr(F0)} at delivery. That is too much. Sell forward and buy the "
                    f"share today with a loan.</p><p><b>Step 3: the table, per share.</b></p>" + _kjopstabell(S, G, F0)
                    + f"<p><b>Step 4: all shares.</b> {tall(N)} × {_pr(m)} = <b>NOK {tall(N * m)}</b>.</p>"
                      f"<p><b>Check:</b> let the share end at {S * 2} instead of {S}. Your share is worth more and your forward loses the same "
                      f"amount. The profit does not move.</p>" + husk)
            return ferdig(q, N * m, kand, kort, full, d=0, slingring=rund(gir * N, 2))
        F0 = rund(S + (G - S) * r.choice([0.1, 0.2, 0.3, 0.4]) + r.choice([-6, -4, -3, 0, 0]) * S / 100)
        m = G - F0
        _godta(m, S * rund(diskont, 3) - F0, rel=0.003, abs_=max(gir, 0.01))
        if T == 2:
            _skill(m, S * (1 + 2 * a) - F0, rel=0.003, abs_=gir)            # renter uten rentes rente
        if m < 0.015 * S or F0 == S:
            raise Avvis("for liten feilprising")
        q = (f"<p>The share of {navn} trades at NOK {S} and pays no dividends. The {adj} forward price is NOK {_pr(F0)}. The risk-free rate is "
             f"{_pt(p)} a year. {FRITT}</p><p>You set up an arbitrage that costs nothing today. How much do you earn per share at "
             f"delivery?</p>")
        kand = [
            (abs(F0 - S), "This is the gap between the forward price and today's price. You also earn interest on the money from the short "
                          "sale."),
            (m / diskont, "This is the profit in today's money. The trades here pay out at delivery."),
            (G - S, "This is only the interest you earn. Compare also what you sell the share for and what you pay to get it back."),
            (S * (1 + a) - F0, "The money is lent for one year only. Delivery is two years away.") if T == 2 and S * (1 + a) - F0 > 0 else None,
            (F0 - S / diskont, "Today's price is discounted. Your money grows until delivery, so move the price forward and not back.")
            if F0 - S / diskont > 0 else None,
        ]
        kort = (f"<p><b>NOK {_vis(m)}.</b> The money from the short sale grows to {S} × {_opp(1 + a, T)} = {_pr(G)}. You pay {_pr(F0)} for "
                f"the share at delivery.</p>")
        full = (f"<p><b>Step 1: the fair price.</b> {S} × {_opp(1 + a, T)} = {_pr(G)}.</p>"
                f"<p><b>Step 2: which side is cheap?</b> The forward costs {_pr(F0)}. That is too little. Buy forward, sell the share short today "
                f"and lend the money.</p><p><b>Step 3: the table, per share.</b></p>" + _salgstabell(S, G, F0)
                + f"<p><b>Result:</b> <b>NOK {_vis(m)}</b> per share. At delivery you receive the share through the forward and give it back "
                  f"to the lender.</p>"
                  f"<p><b>Check:</b> {S_T} appears once with minus and once with plus, so the share price does not matter.</p>" + husk)
        return ferdig(q, m, kand, kort, full, slingring=rund(gir, 4))

    if form in ("idag_lav", "idag_hoy"):
        S = r.choice([900, 1100, 1250, 1300, 1400, 1500, 1600])
        G = S * diskont
        F0 = rund(S * r.choice([0.84, 0.86, 0.88, 0.9, 0.92]), -1) if form == "idag_lav" else rund(G * r.choice([1.05, 1.07, 1.09, 1.12]), -1)
        P = F0 / diskont
        v = abs(S - P)
        m = abs(G - F0)
        _godta(v, abs(S - F0 * rund(1 / diskont, 3)), rel=0.003, abs_=0.01)
        q = (f"<p>A stock index stands at {tall(S)} and pays no dividends. A future on the index with delivery in {tid} trades at {tall(F0)}. The "
             f"risk-free rate is {_pt(p)} a year. You can borrow and lend at this rate and sell the index short.</p>"
             f"<p>Arrange an arbitrage where all cash flows at delivery cancel. How much do you earn today per unit of the index?</p>")
        kand = [
            (m, "This is the profit when it is paid at delivery. Here everything cancels then and you take the money today."),
            (abs(F0 - S), "The interest is forgotten. The futures price is paid at delivery and is worth less today."),
            (m * diskont, "The profit is moved forward in time. Money at delivery is worth less today and not more."),
            (S - S / diskont, "This is the interest on the index. The price of the future does not enter at all."),
        ]
        lavt = form == "idag_lav"
        siste = f"−{S_T}".replace("−", MINUS)
        if lavt:
            tab = _tabell(["Trade", "Today", "At delivery"], [
                ("Sell the index short", _bel(S), siste), (f"Lend {tall(P, 3)}", _bel(-P, 3), _bel(F0)),
                (f"Buy the future at {tall(F0)}", "0", f"{S_T} − {tall(F0)}"), ("<b>Total</b>", f"<b>{_bel(v, 3)}</b>", "<b>0</b>")])
        else:
            tab = _tabell(["Trade", "Today", "At delivery"], [
                (f"Borrow {tall(P, 3)}", _bel(P, 3), _bel(-F0)), ("Buy the index", _bel(-S), f"+{S_T}"),
                (f"Sell the future at {tall(F0)}", "0", f"{tall(F0)} − {S_T}"), ("<b>Total</b>", f"<b>{_bel(v, 3)}</b>", "<b>0</b>")])
        kort = (f"<p><b>{_vis(v)}.</b> " + (f"Sell the index for {tall(S)} and put aside {tall(F0)}/{_opp(1 + a, T)} = {tall(P, 3)}." if lavt else
                f"Borrow {tall(F0)}/{_opp(1 + a, T)} = {tall(P, 3)} and buy the index for {tall(S)}.") + " The rest is yours today.</p>")
        full = (f"<p><b>Step 1: the fair price.</b> {tall(S)} × {_opp(1 + a, T)} = {_pr(G)}. The future trades at {tall(F0)}, so it is too "
                f"{'cheap' if lavt else 'expensive'}. {'Buy' if lavt else 'Sell'} it and {'sell the index short' if lavt else 'buy the index'}.</p>"
                + (f"<p><b>Step 2: how much to lend.</b> At delivery you pay {tall(F0)} for the index. Lend exactly the amount that grows to that: "
                   f"{tall(F0)}/{_opp(1 + a, T)} = {tall(P, 3)}.</p>" if lavt else
                   f"<p><b>Step 2: how much to borrow.</b> At delivery you receive {tall(F0)} for the index. Borrow exactly the amount that you can "
                   f"repay with that: {tall(F0)}/{_opp(1 + a, T)} = {tall(P, 3)}.</p>")
                + "<p><b>Step 3: the table.</b></p>" + tab
                + f"<p><b>Result:</b> <b>{_vis(v)}</b> today and nothing to pay later.</p>"
                  f"<p><b>Check:</b> with the usual set-up the profit comes at delivery and is {_pr(m)}. Discounted: {_pr(m)}/{_opp(1 + a, T)} = "
                  f"{_vis(v)}.</p>"
                  "<p><b>Remember:</b> decide first when the profit is paid. Then choose the size of the loan.</p>")
        alt = [R(_vis(v), v)] + [F(tall(x, _des(v)), t, x) for x, t in _velg(r, v, kand, fast=1)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(rel=0.003, abs=0.011))

    if form in ("utb_hoy", "utb_lav"):
        S = r.choice([150, 160, 180, 200, 240, 250, 300, 320])
        G = S * (1 + a)
        D = rund(S * r.choice([0.03, 0.04, 0.05, 0.06]))
        fair = G - D
        if form == "utb_hoy":
            F0 = rund(fair + S * r.choice([0.02, 0.03, 0.04]))
            m = F0 - fair
            q = (f"<p>The share of {navn} trades at NOK {S}. It pays a dividend of NOK {tall(D)} per share the day before the forward is "
                 f"delivered. The one-year forward price is NOK {_pr(F0)} and the risk-free rate is {_pt(p)}. {FRITT}</p>"
                 f"<p>You set up an arbitrage that costs nothing today. How much do you earn per share at delivery?</p>")
            kand = [
                (abs(F0 - G), "The dividend is left out. Whoever holds the share until delivery receives it."),
                (F0 - S + D, "The interest is forgotten. The loan for the share must be repaid with interest."),
                (m / (1 + a), "This is the profit in today's money. The trades here pay out at delivery."),
                (abs(F0 - G - D), "The dividend has the wrong sign. The owner of the share receives it."),
                (abs(F0 - S), "Only the two prices are compared. Both interest and dividend are missing."),
            ]
            tab = _kjopstabell(S, G, F0, pluss=D)
            kort = (f"<p><b>NOK {_vis(m)}.</b> The fair price is {S} × {_et(1 + a)} − {tall(D)} = {_pr(fair)}. The forward pays "
                    f"{_pr(F0)}.</p>")
            tekst = (f"The market pays {_pr(F0)}. That is too much. Sell forward, buy the share with a loan and keep the dividend.")
            sjekk = (f"without the dividend the trade would give {_pr(F0)} − {_pr(G)} = {_pr(F0 - G)}. The dividend of {tall(D)} belongs to you "
                     f"as owner and makes the difference.")
        else:
            F0 = rund(fair - S * r.choice([0.02, 0.03, 0.04]))
            m = fair - F0
            q = (f"<p>The share of {navn} trades at NOK {S}. It pays a dividend of NOK {tall(D)} per share the day before the forward is "
                 f"delivered. The one-year forward price is NOK {_pr(F0)} and the risk-free rate is {_pt(p)}. {FRITT}</p>"
                 f"<p>You sell the share short, lend the money and buy forward. How much do you earn per share at delivery?</p>")
            kand = [
                (G - F0, "The dividend is left out. You have borrowed the share, so you must pay the dividend to its owner."),
                (G + D - F0, "The dividend is counted as income. You have sold the share short and must pay it."),
                (m / (1 + a), "This is the profit in today's money. The trades here pay out at delivery."),
                (abs(S - F0), "Only the two prices are compared. Both interest and dividend are missing."),
                (abs(S - D - F0), "The interest is forgotten. The money from the short sale earns interest for a year."),
            ]
            tab = _salgstabell(S, G, F0, utbytte=D)
            kort = (f"<p><b>NOK {_vis(m)}.</b> You have {_pr(G)} from the deposit. You pay the dividend of {tall(D)} and {_pr(F0)} for the "
                    f"share.</p>")
            tekst = (f"The forward costs only {_pr(F0)}. That is too little. Buy forward, sell the share short and lend the money.")
            sjekk = (f"without the dividend it would look like {_pr(G)} − {_pr(F0)} = {_pr(G - F0)}. The lender of the share wants the dividend, "
                     f"so {tall(D)} disappears.")
        full = (f"<p><b>Step 1: the fair price.</b> {S} × {_et(1 + a)} − {tall(D)} = {_pr(G)} − {tall(D)} = {_pr(fair)}.</p>"
                f"<p><b>Step 2: which side is cheap?</b> {tekst}</p><p><b>Step 3: the table, per share.</b></p>" + tab
                + f"<p><b>Result:</b> <b>NOK {_vis(m)}</b> per share, whatever the share costs at delivery.</p>"
                  f"<p><b>Check:</b> {sjekk}</p>" + husk)
        return ferdig(q, m, kand, kort, full)

    # varer
    ubest, en, fl, val, priser, _k, mengder = r.choice(VARER[:4])
    S = r.choice(priser)
    des = 1 if S < 150 else 0
    G = S * (1 + a)
    u = rund(S * r.choice([0.02, 0.025, 0.03, 0.035]), des)
    fair = G + u
    Q = r.choice(mengder)
    gode = ubest.split(" of ")[1]
    if form == "lager":
        F0 = rund(fair + S * r.choice([0.02, 0.03, 0.04]), des)
        m = F0 - fair
        q = (f"<p>One {en} of {gode} costs {val} {tall(S)} today. Storage costs {val} {_pr(u)} per {en} a year, paid at the end of the year. "
             f"The one-year forward price is {val} {_pr(F0)} and the risk-free rate is {_pt(p)}. You can borrow and lend at this rate.</p>"
             f"<p>You exploit the wrong forward price on {tall(Q)} {fl}, with no money of your own. How much do you earn in total at delivery?</p>")
        kand = [
            (Q * (F0 - G), "The storage is forgotten. You must keep the good for a year before you can deliver it."),
            (Q * (F0 - S - u), "The interest is forgotten. The loan must be repaid with interest."),
            (Q * m / (1 + a), "This is the profit in today's money. The trades here pay out at delivery."),
            (Q * (F0 - S), "Only the two prices are compared. Both interest and storage are missing."),
        ]
        tab = _kjopstabell(S, G, F0, minus=u, ting=gode)
        kort = (f"<p><b>{val} {tall(Q * m)}.</b> Holding one {en} for a year costs {_pr(G)} + {_pr(u)} = {_pr(fair)}. The forward pays "
                f"{_pr(F0)}. The gap is {_pr(m)} per {en}.</p>")
        full = (f"<p><b>Step 1: the fair price.</b> {tall(S)} × {_et(1 + a)} + {_pr(u)} = {_pr(G)} + {_pr(u)} = {_pr(fair)}.</p>"
                f"<p><b>Step 2: which side is cheap?</b> The market pays {_pr(F0)}. That is too much. Sell forward, buy the {gode} today with a "
                f"loan and store it.</p><p><b>Step 3: the table, per {en}.</b></p>" + tab
                + f"<p><b>Step 4: the whole quantity.</b> {tall(Q)} × {_pr(m)} = <b>{val} {tall(Q * m)}</b>.</p>"
                  f"<p><b>Check:</b> the {gode} goes in and out of the store, so its price in a year does not matter. Only the forward price, the "
                  f"loan and the storage count.</p>" + husk)
        return ferdig(q, Q * m, kand, kort, full, val=val, d=0)

    F0 = rund(fair - S * r.choice([0.02, 0.03, 0.04]), des)
    m = fair - F0
    q = (f"<p>A firm has {tall(Q)} {fl} of {gode} in its own store. It needs the {gode} only in a year. One {en} costs {val} {tall(S)} today and "
         f"the one-year forward price is {val} {_pr(F0)}. Storage costs {val} {_pr(u)} per {en} a year, paid at the end of the year. The "
         f"risk-free rate is {_pt(p)}.</p><p>The firm sells the {gode} today and buys it back forward. How much better off is it per {en} in one "
         f"year than if it keeps the {gode}?</p>")
    kand = [
        (abs(G - F0), "The saved storage is left out. The firm avoids that bill when the store is empty."),
        (abs(S + u - F0), "The interest is forgotten. The money from the sale earns interest for a year."),
        (m / (1 + a), "This is the gain in today's money. The question asks for the gain in one year."),
        (u, "This is only the saved storage. Compare also the money from the sale with the forward price."),
        (abs(S - F0), "Only the two prices are compared. Both interest and saved storage are missing."),
    ]
    if abs(G - F0) < 0.003 * S:
        raise Avvis("uten lagring er gevinsten nesten null")
    tab = _tabell(["Trade, per " + en, "Today", "In one year"], [
        ("Sell from the store", _bel(S), "0"), (f"Lend {_pr(S)}", _bel(-S), _bel(G)), ("Storage you avoid", "0", _bel(u)),
        (f"Take delivery at {_pr(F0)}", "0", _bel(-F0)), ("<b>Total</b>", "<b>0</b>", f"<b>{_bel(m)}</b>")])
    kort = (f"<p><b>{val} {_vis(m)}.</b> The sale grows to {_pr(G)} and the firm saves {_pr(u)} in storage. It pays {_pr(F0)} to get the "
            f"{gode} back.</p>")
    full = (f"<p><b>Step 1: what it costs to keep the good.</b> Money tied up: {tall(S)} × {_et(1 + a)} = {_pr(G)}. Storage: {_pr(u)}. Together "
            f"{_pr(fair)} at the end of the year. That is the fair forward price.</p>"
            f"<p><b>Step 2: which side is cheap?</b> The forward costs {_pr(F0)}. It is cheaper to let others do the storing.</p>"
            f"<p><b>Step 3: the table.</b></p>" + tab
            + f"<p><b>Result:</b> <b>{val} {_vis(m)}</b> per {en}. In a year the firm has its {gode} either way.</p>"
              f"<p><b>Check:</b> the price in a year does not matter, because the firm ends up with the same {gode} in both cases.</p>"
              "<p><b>Remember:</b> for the owner, saved storage is part of the profit.</p>")
    return ferdig(q, m, kand, kort, full, val=val)


# ---------------------------------------------------------------------------
# forward-verdi · Verdien av en kontrakt inngått tidligere
# ---------------------------------------------------------------------------
@familie("forward-verdi", tema="forward", antall=6, tittel="Value today of a forward you signed earlier",
         hjelp=hjelp3(
             "A forward is worth zero on the day it is signed. Later the price moves and the contract gets a value. You find it for the buyer "
             "or the seller.",
             "Value for the buyer = the asset's price now − the old forward price discounted from delivery. The same with a new forward price: "
             "(new forward price − old forward price), discounted. The seller has the opposite value. This is not on the formula sheet.",
             "<p><b>Step 1: how long is left?</b> Count from today to delivery, not from the day the contract was signed.</p>"
             "<p><b>Step 2: what do you receive and pay?</b> The buyer receives the asset and pays the old price at delivery.</p>"
             "<p><b>Step 3: bring both to today.</b> The price of the asset is already a value today. The old forward price must be "
             "discounted.</p>"
             "<p><b>Step 4: whose side?</b> The buyer gains when prices have risen. The seller gains when they have fallen.</p>"
             "<p><b>Watch out:</b> if you are given a new forward price, both prices are paid at delivery. Then discount the difference.</p>",
         ))
@_former("forward-verdi", ["spot_lang", "spot_kort", "ny_lang", "ny_kort", "valuta", "start"])
def _(r, form):
    navn = r.choice(AKSJER)
    p = r.choice([3.0, 3.5, 4.0, 4.5, 5.0])
    a = p / 100
    N = r.choice([1000, 2000, 3000, 5000])

    def ferdig(q, V, avr, kand, kort, full, per, rel=0.004, gal=None):
        """V er verdien i kroner, avr det samme med avrundede mellomledd og per verdien i forhold til prisen.
           gal er svaret med enkel rente når det er to år igjen."""
        if abs(per) < 0.025:
            raise Avvis("verdien er for nær null")
        _godta(V, avr, rel=rel, abs_=1)
        if gal is not None:
            _skill(V, gal, rel=rel, abs_=1)
        alt = [R("NOK " + tall(V), V)] + [F("NOK " + tall(v), t, v) for v, t in _velg(r, V, kand)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK", rel=rel, abs=1))

    if form in ("spot_lang", "spot_kort"):
        t = r.choice([1, 2])
        F0 = r.choice([140, 160, 180, 210, 240, 260, 310, 350])
        St = rund(F0 * r.choice([0.86, 0.9, 0.94, 1.03, 1.06, 1.1, 1.14]))
        lang = form == "spot_lang"
        disk = (1 + a) ** t
        P = F0 / disk
        V = N * (St - P) * (1 if lang else -1)
        side = "bought" if lang else "sold"
        tid = TID[t][0]
        q = (f"<p>Some time ago you {side} {tall(N)} shares of {navn} forward at NOK {F0} per share. Delivery is in {tid} from now. The share "
             f"trades at NOK {tall(St)} today and pays no dividends before delivery. The risk-free rate is {_pt(p)} a year.</p>"
             f"<p>What is the contract worth to you today? Give a loss as a negative number.</p>")
        f = 1 if lang else -1
        kand = [
            (f * N * (St - F0), "The two prices are compared directly. The old forward price is paid at delivery, so bring it back to today "
                                "first."),
            (f * N * (St * disk - F0), "This is the value at delivery. The question asks for the value today."),
            (-V, f"The sign is turned. This is the value for the {'seller' if lang else 'buyer'}."),
            (f * N * (St - F0) / disk, "The whole difference is discounted. The share price is already a value today. Only the old forward price "
                                       "is paid later."),
        ]
        avr = f * N * (St - F0 * rund(1 / disk, 3))
        gevinst = V > 0
        kort = (f"<p><b>NOK {tall(V)}.</b> Per share: " + (f"{tall(St)} − {F0}/{_opp(1 + a, t)}" if lang else f"{F0}/{_opp(1 + a, t)} − {tall(St)}")
                + f" = {tall(V / N, 3)}. Times {tall(N)} shares.</p>")
        full = (
            "<p><b>Why the contract has a value now.</b> When you signed, the forward price was fair and the contract was worth zero. The "
            "price in the contract is fixed, but the share price has moved.</p>"
            f"<p><b>Step 1: the share.</b> You will {'receive' if lang else 'deliver'} a share. It is worth {tall(St)} today, because it pays no "
            f"dividends on the way.</p>"
            f"<p><b>Step 2: the price in the contract.</b> You will {'pay' if lang else 'receive'} {F0} in {tid}. Today that is "
            f"{F0}/{_opp(1 + a, t)} = {tall(P, 3)}.</p>"
            f"<p><b>Step 3: the difference per share.</b> " + (f"{tall(St)} − {tall(P, 3)}" if lang else f"{tall(P, 3)} − {tall(St)}")
            + f" = {tall(V / N, 3)}. Times {tall(N)}: <b>NOK {tall(V)}</b>.</p>"
            f"<p><b>Check:</b> the fair forward price today is {tall(St)} × {_opp(1 + a, t)} = {tall(St * disk, 3)}. You {'pay' if lang else 'get'} "
            f"{F0}. That is {'good' if gevinst else 'bad'} for you, so the value must be {'positive' if gevinst else 'negative'}.</p>"
            f"<p><b>Remember:</b> the other side of the contract has exactly the opposite value.</p>")
        return ferdig(q, V, avr, kand, kort, full, V / N / F0, gal=f * N * (St - F0 / (1 + a * t)) if t > 1 else None)

    if form in ("ny_lang", "ny_kort"):
        ubest, en, fl, val, priser, _k, mengder = VARER[4]
        t = r.choice([1, 2])
        F0 = r.choice([690, 740, 780, 830, 860])
        Ft = rund(F0 * r.choice([0.88, 0.91, 0.94, 1.05, 1.08, 1.12]))
        Q = r.choice(mengder)
        lang = form == "ny_lang"
        f = 1 if lang else -1
        disk = (1 + a) ** t
        V = f * Q * (Ft - F0) / disk
        tid = TID[t][0]
        hvem = "a sawmill" if lang else "a forest owner"
        q = (f"<p>Some time ago {hvem} {'bought' if lang else 'sold'} {tall(Q)} cubic metres of timber forward at NOK {F0} per cubic metre. "
             f"Delivery is in {tid} from now. New forward contracts with the same delivery date are signed today at NOK {tall(Ft)}. Timber for "
             f"delivery now costs NOK {tall(rund(Ft / (disk * 1.02), -1))}. The risk-free rate is {_pt(p)} a year.</p>"
             f"<p>What is the old contract worth to the {'sawmill' if lang else 'forest owner'} today? Give a loss as a negative number.</p>")
        kand = [
            (f * Q * (Ft - F0), "This is the difference at delivery. Bring it back to today."),
            (-V, f"The sign is turned. This is the value for the {'seller' if lang else 'buyer'}."),
            (f * Q * (rund(Ft / (disk * 1.02), -1) - F0), "The price for delivery now is compared with a price for delivery later. Use the two "
                                                          "forward prices."),
            (f * Q * (Ft - F0) * disk, "The difference is moved forward in time. Money at delivery is worth less today."),
        ]
        kort = (f"<p><b>NOK {tall(V)}.</b> {tall(Q)} × " + (f"({tall(Ft)} − {F0})" if lang else f"({F0} − {tall(Ft)})")
                + f"/{_opp(1 + a, t)}. Both prices are paid at delivery, so discount the difference.</p>")
        gevinst = V > 0
        full = (
            f"<p><b>Idea: close the contract.</b> Sign a new forward the other way. The timber then cancels and only the two prices are left. "
            f"The {'sawmill' if lang else 'forest owner'} buys at {F0 if lang else tall(Ft)} and sells at {tall(Ft) if lang else F0} on the same "
            f"day.</p>"
            f"<p><b>Step 1: per cubic metre at delivery.</b> " + (f"{tall(Ft)} − {F0}" if lang else f"{F0} − {tall(Ft)}")
            + f" = {tall(f * (Ft - F0))}.</p>"
            f"<p><b>Step 2: the whole quantity.</b> {tall(Q)} × {_par(f * (Ft - F0))} = {tall(f * Q * (Ft - F0))}, paid in {tid}.</p>"
            f"<p><b>Step 3: today.</b> {tall(f * Q * (Ft - F0))}/{_opp(1 + a, t)} = <b>NOK {tall(V)}</b>.</p>"
            f"<p><b>What you do not need.</b> The price for delivery now. It includes neither the interest nor the storage until delivery.</p>"
            f"<p><b>Check:</b> prices have {'risen' if Ft > F0 else 'fallen'} and that is {'good' if gevinst else 'bad'} for a "
            f"{'buyer' if lang else 'seller'} with a fixed price. The sign is right.</p>"
            "<p><b>Remember:</b> new forward price minus old forward price, discounted, for the buyer.</p>")
        return ferdig(q, V, f * Q * (Ft - F0) * rund(1 / disk, 3), kand, kort, full, V / Q / F0, rel=0.001,
                      gal=f * Q * (Ft - F0) / (1 + a * t) if t > 1 else None)

    if form == "valuta":
        A = r.choice([500_000, 800_000, 1_000_000, 2_000_000])
        x = r.choice([11.2, 11.4, 11.6, 11.8, 12.1])
        ru = r.choice([1.5, 2.0, 2.5]) / 100
        F0 = r.choice([10.9, 11.1, 11.3, 11.5, 12.3, 12.5, 12.8])
        Ft = rund(x * (1 + a) / (1 + ru), 2)
        V = A * (Ft - F0) / (1 + a)
        q = (f"<p>A year ago an importer bought EUR {tall(A)} forward at {tall(F0, 2)} NOK per euro. Delivery is one year from now. Today one euro "
             f"costs {tall(x, 2)} NOK and the one-year forward rate is {tall(Ft, 2)}. The one-year interest rate is {_pt(p)} in NOK and "
             f"{_pt(ru * 100)} in euros.</p><p>What is the old contract worth to the importer today, in NOK? Give a loss as a negative "
             f"number.</p>")
        kand = [
            (A * (Ft - F0), "This is the difference at delivery. Bring it back to today."),
            (A * (x - F0), "The spot rate is compared with a price for delivery in a year. Use the two forward rates."),
            (-V, "The sign is turned. This is the value for the bank on the other side."),
            (A * (Ft - F0) * (1 + a), "The difference is moved forward in time. Money at delivery is worth less today."),
        ]
        gevinst = V > 0
        kort = (f"<p><b>NOK {tall(V)}.</b> {tall(A)} × ({tall(Ft, 2)} − {tall(F0, 2)})/{_et(1 + a)}. The difference is paid in NOK in a year, so "
                f"use the NOK rate.</p>")
        full = (
            "<p><b>Idea: close the contract.</b> The importer can sell the same euros forward today at the new rate. The euros cancel and only "
            "the difference in kroner is left.</p>"
            f"<p><b>Step 1: per euro at delivery.</b> {tall(Ft, 2)} − {tall(F0, 2)} = {tall(Ft - F0, 2)} NOK.</p>"
            f"<p><b>Step 2: the whole amount.</b> {tall(A)} × {_par(Ft - F0, 2)} = {tall(A * (Ft - F0))} NOK in one year.</p>"
            f"<p><b>Step 3: today.</b> {tall(A * (Ft - F0))}/{_et(1 + a)} = <b>NOK {tall(V)}</b>. The amount is in kroner, so it is discounted "
            f"with the NOK rate.</p>"
            f"<p><b>Check:</b> the importer has locked in {tall(F0, 2)}. New contracts cost {tall(Ft, 2)}. The old one is "
            f"{'cheaper, so it has a positive value' if gevinst else 'more expensive, so it has a negative value'}.</p>"
            f"<p><b>What you do not need.</b> The euro rate. It is already inside the new forward rate.</p>"
            "<p><b>Remember:</b> compare forward with forward, then discount in the currency of the payment.</p>")
        if not 0.02 < abs(V) / A / x:
            raise Avvis("for liten verdi")
        return ferdig(q, V, A * rund((Ft - F0) / (1 + a), 4), kand, kort, full, V / A / x * 2)

    # start: den gamle terminprisen må regnes ut først
    S0 = r.choice([150, 180, 200, 240, 250, 300, 320])
    S1 = rund(S0 * r.choice([0.88, 0.92, 0.96, 1.1, 1.14, 1.18, 1.22]))
    F0 = S0 * (1 + a) ** 2
    V = N * (S1 - F0 / (1 + a))
    q = (f"<p>A year ago the share of {navn} cost NOK {S0}. You bought {tall(N)} shares forward at the fair price, with delivery in two years. "
         f"Now one year has passed and the share costs NOK {tall(S1)}. It pays no dividends. The risk-free rate has been {_pt(p)} the whole "
         f"time.</p><p>What is the contract worth to you today? Give a loss as a negative number.</p>")
    kand = [
        (N * (S1 - S0), "This is the change in the share price. You have not tied up money in the share, so interest must be included."),
        (N * (S1 - F0), "The forward price is not discounted. You pay it in a year and not today."),
        (N * (S1 * (1 + a) - F0), "This is the value at delivery. The question asks for the value today."),
        (-V, "The sign is turned. This is the value for the seller."),
    ]
    gevinst = V > 0
    kort = (f"<p><b>NOK {tall(V)}.</b> The old forward price is {S0} × {_opp(1 + a, 2)} = {_pr(F0)}. Per share the value is {tall(S1)} − "
            f"{_pr(F0)}/{_et(1 + a)} = {tall(V / N, 3)}.</p>")
    full = (
        f"<p><b>Step 1: the price in the contract.</b> It was fair a year ago with two years left: {S0} × {_opp(1 + a, 2)} = {_pr(F0)}.</p>"
        f"<p><b>Step 2: today's value of that price.</b> One year is left: {_pr(F0)}/{_et(1 + a)} = {_pr(F0 / (1 + a))}.</p>"
        f"<p><b>Step 3: per share.</b> You will receive a share that is worth {tall(S1)} today: {tall(S1)} − {_pr(F0 / (1 + a))} = "
        f"{tall(V / N, 3)}.</p>"
        f"<p><b>Step 4: all shares.</b> {tall(N)} × {tall(V / N, 3)} = <b>NOK {tall(V)}</b>.</p>"
        f"<p><b>Shortcut:</b> {_pr(F0 / (1 + a))} is last year's price with one year of interest. The contract earns what the share earns above "
        f"the risk-free rate.</p>"
        f"<p><b>Check:</b> the share rose by {tall(S1 - S0)} and the interest is {_pr(S0 * a)}. The difference is {_pr(V / N)}.</p>"
        "<p><b>Remember:</b> the value starts at zero and follows the share price minus interest.</p>")
    if V < 0:
        full = full.replace(f"the share rose by {tall(S1 - S0)}", f"the share changed by {tall(S1 - S0)}")
    return ferdig(q, V, N * (S1 - rund(F0 / (1 + a), 2)), kand, kort, full, V / N / S0)


# ---------------------------------------------------------------------------
# forward-valuta · Terminkurs fra to renter
# ---------------------------------------------------------------------------
# (kode, entall, flertall, området, kurser i NOK, renter i prosent)
VALUTA = [
    ("EUR", "euro", "euros", "the euro area", [11.2, 11.4, 11.6, 11.8, 12.1], [1.5, 2.0, 2.5, 3.0]),
    ("USD", "dollar", "dollars", "the US", [9.6, 9.8, 10.2, 10.4, 10.6], [3.5, 4.0, 4.5, 5.0]),
    ("GBP", "pound", "pounds", "the UK", [13.1, 13.4, 13.6, 13.9], [3.5, 4.0, 4.5, 5.0]),
    ("CHF", "Swiss franc", "Swiss francs", "Switzerland", [12.1, 12.4, 12.6, 12.8], [0.5, 1.0, 1.5]),
]
KURS = "x<sub>0</sub>"
RH, RU = "r<sub>h</sub>", "r<sub>u</sub>"


def _valutapar(r, gap=(0, 9), nivaa=(1.0, 6.0), T=1):
    """Et valutapar med norsk rente ph og utenlandsk rente pu (i prosent). gap er intervallet for ph − pu."""
    kode, en, fl, omr, kurser, renter = r.choice(VALUTA)
    pu = r.choice(renter)
    ph = r.choice([2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5])
    if not (gap[0] <= ph - pu <= gap[1]) or not nivaa[0] <= ph <= nivaa[1]:
        raise Avvis("renteforskjellen passer ikke til formen")
    return kode, en, fl, omr, r.choice(kurser), ph, pu


def _kurstoleranse(F0, x, h, u, T):
    """Toleransen for en terminkurs. Den slipper gjennom et forhold rundet til tre desimaler, men ikke snarveien med
       renteforskjellen, x0(1 + rh − ru)^T."""
    rel = 0.001 if T < 3 else 0.0015
    _godta(F0, x * rund(h / u, 3) ** T, rel=rel)
    _skill(F0, x * (1 + h - u) ** T, rel=rel)
    return rel


@familie("forward-valuta", tema="forward", antall=6, tittel="Forward exchange rate from two interest rates",
         hjelp=hjelp3(
             "A currency forward fixes the exchange rate for a later exchange. Two interest rates decide the fair rate. This is covered interest "
             "parity.",
             "F<sub>0</sub> = x<sub>0</sub>[(1 + r<sub>h</sub>)/(1 + r<sub>u</sub>)]<sup>T</sup>. x<sub>0</sub> is the price of one unit of "
             "foreign currency in home currency, r<sub>h</sub> the home rate and r<sub>u</sub> the foreign rate. It is on the formula sheet.",
             "<p><b>Step 1: what is priced in what?</b> The currency you pay with is the home currency. The currency you buy is the foreign "
             "one.</p>"
             "<p><b>Step 2: place the rates.</b> The home rate goes on top and the foreign rate below.</p>"
             "<p><b>Step 3: count the years.</b> Both rates run until delivery.</p>"
             "<p><b>Step 4: check the direction.</b> The currency with the lower interest rate is worth more in the forward market than "
             "today.</p>"
             "<p><b>Watch out:</b> home does not always mean Norway. It is the currency the price is written in.</p>",
         ))
@_former("forward-valuta", ["ett", "flere", "flere", "utland", "implisitt", "omvendt"])
def _(r, form):
    ide = ("<p><b>Why two interest rates decide the forward rate.</b> You can get foreign currency on a later date in two ways. Buy it forward. "
           "Or borrow at home, change the money today and keep it in a foreign bank until then. Both give the same currency on the same day, so "
           "they must cost the same.</p>")

    def feller(x, h, u, T, fl, hj, rente):
        """Vanlige feil, felles for formene. h og u er vekstfaktorene, hj er hjemmevalutaen og rente adjektivet til renten."""
        tid = TID[T][0]
        return [
            (x * (u / h) ** T, f"The two interest rates have changed places. The price is written in {hj}, so the {rente} rate belongs on top."),
            (x * h ** T, f"Only the interest on the loan is included. The {fl} you buy today also earn interest until delivery."),
            (x, "This is today's rate. It would be the fair forward rate only if the two interest rates were equal."),
            (x * h / u, f"This is the rate for delivery in one year. Delivery is {tid} away.") if T > 1 else None,
            (x / u ** T, f"Only the interest on the {fl} is included. The loan that pays for them also costs interest."),
        ]

    if form in ("ett", "flere"):
        T = 1 if form == "ett" else r.choice([2, 3])
        kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(-9, 9))
        if abs(ph - pu) < (2.4 if T == 1 else 1.4):
            raise Avvis("for liten renteforskjell")
        tid, adj = TID[T]
        h, u = 1 + ph / 100, 1 + pu / 100
        F0 = x * (h / u) ** T
        tol = _kurstoleranse(F0, x, h, u, T)
        q = (f"<p>One {en} costs {tall(x, 2)} NOK today. The risk-free interest rate is {_pt(ph)} a year in Norway and {_pt(pu)} a year in {omr}"
             + (f", for all maturities" if T > 1 else "") + f".</p><p>What is the fair {adj} forward rate, in NOK per {en}?</p>")
        opp = ph > pu
        kort = (f"<p><b>{_vis(F0)} NOK per {en}.</b> {F_0} = {tall(x, 2)} × " + (f"({_et(h)}/{_et(u)})<sup>{T}</sup>" if T > 1 else
                f"{_et(h)}/{_et(u)}") + ". The home rate is on top.</p>")
        full = (ide
                + f"<p><b>Step 1: borrow.</b> Borrow {tall(x, 2)} NOK and buy 1 {en} today. In {tid} the debt is {tall(x, 2)} × {_opp(h, T)} = "
                  f"{_et(x * h ** T, 2, 4)} NOK.</p>"
                  f"<p><b>Step 2: deposit.</b> The {en} earns {_pt(pu)} a year. In {tid} you have {_opp(u, T)}"
                + (f" = {_et(u ** T)}" if T > 1 else "") + f" {fl}.</p>"
                  f"<p><b>Step 3: the price per {en}.</b> {_et(x * h ** T, 2, 4)}/{_et(u ** T)} = <b>{_vis(F0)} NOK</b>.</p>"
                  f"<p><b>In one line, as on the formula sheet:</b> {F_0} = {tall(x, 2)} × ({_et(h)}/{_et(u)})"
                + (f"<sup>{T}</sup>" if T > 1 else "") + ".</p>"
                  f"<p><b>Check:</b> the interest rate is {'higher' if opp else 'lower'} in Norway, so the {en} must be "
                  f"{'more expensive' if opp else 'cheaper'} forward than today. {_vis(F0)} is {'above' if opp else 'below'} {tall(x, 2)}.</p>"
                  "<p><b>Remember:</b> home rate on top, foreign rate below.</p>")
        return _pris(r, q, F0, feller(x, h, u, T, fl, "NOK", "Norwegian"), kort, full, enhet="NOK per " + en, rel=tol, fast=1)

    if form == "utland":
        T = r.choice([1, 2])
        x = r.choice([1.06, 1.08, 1.12, 1.15, 1.18])
        ph, pu = r.choice([4.0, 4.5, 5.0, 5.5]), r.choice([1.5, 2.0, 2.5])
        if ph - pu < (2.4 if T == 1 else 1.4):
            raise Avvis("for liten renteforskjell")
        tid, adj = TID[T]
        h, u = 1 + ph / 100, 1 + pu / 100
        F0 = x * (h / u) ** T
        tol = _kurstoleranse(F0, x, h, u, T)
        q = (f"<p>One euro costs {tall(x, 2)} dollars today. The risk-free interest rate is {_pt(pu)} a year in the euro area and {_pt(ph)} a year "
             f"in the US{', for all maturities' if T > 1 else ''}.</p><p>What is the fair {adj} forward rate, in dollars per euro?</p>")
        kort = (f"<p><b>{_vis(F0)} dollars per euro.</b> The price is written in dollars, so the dollar is the home currency. {F_0} = "
                f"{tall(x, 2)} × " + (f"({_et(h)}/{_et(u)})<sup>{T}</sup>" if T > 1 else f"{_et(h)}/{_et(u)}") + ".</p>")
        full = (ide
                + f"<p><b>Step 1: which currency is home?</b> The rate says how many dollars one euro costs. You pay with dollars, so the dollar is "
                  f"the home currency here. The US rate goes on top, even if it is mentioned last.</p>"
                  f"<p><b>Step 2: insert.</b> {F_0} = {tall(x, 2)} × ({_et(h)}/{_et(u)})" + (f"<sup>{T}</sup>" if T > 1 else "")
                + f" = <b>{_vis(F0)}</b>.</p>"
                  f"<p><b>Step 3: see it as trades.</b> Borrow {tall(x, 2)} dollars and buy 1 euro. In {tid} you owe {_et(x * h ** T, 2, 5)} dollars and "
                  f"have {_et(u ** T)} euros. That is {_vis(F0)} dollars per euro.</p>"
                  f"<p><b>Check:</b> the euro has the lower interest rate, so it must cost more forward than today. It does.</p>"
                  "<p><b>Remember:</b> home is the currency the price is written in.</p>")
        return _pris(r, q, F0, feller(x, h, u, T, "euros", "dollars", "US"), kort, full, enhet="dollars per euro", rel=tol, fast=1)

    if form == "omvendt":
        T = r.choice([1, 2])
        x = r.choice([8.2, 8.4, 8.6, 8.8, 9.2]) / 100
        ph, pu = r.choice([1.5, 2.0, 2.5]), r.choice([4.0, 4.5, 5.0, 5.5])
        if pu - ph < (2.4 if T == 1 else 1.4):
            raise Avvis("for liten renteforskjell")
        tid, adj = TID[T]
        h, u = 1 + ph / 100, 1 + pu / 100
        F0 = 100 * x * (h / u) ** T
        tol = _kurstoleranse(F0, 100 * x, h, u, T)
        q = (f"<p>A German firm wants to buy Norwegian kroner forward. Today 100 kroner cost {tall(100 * x, 2)} euros. The risk-free interest rate is "
             f"{_pt(pu)} a year in Norway and {_pt(ph)} a year in the euro area{', for all maturities' if T > 1 else ''}.</p>"
             f"<p>What is the fair {adj} forward price of 100 kroner, in euros?</p>")
        kort = (f"<p><b>{_vis(F0)} euros.</b> The price is written in euros, so the euro is the home currency. {F_0} = {tall(100 * x, 2)} × "
                + (f"({_et(h)}/{_et(u)})<sup>{T}</sup>" if T > 1 else f"{_et(h)}/{_et(u)}") + ".</p>")
        full = (ide
                + "<p><b>Step 1: which currency is home?</b> The firm pays euros and buys kroner. The price is written in euros. So the euro is the "
                  "home currency and the krone is the foreign one.</p>"
                  f"<p><b>Step 2: insert.</b> {F_0} = {tall(100 * x, 2)} × ({_et(h)}/{_et(u)})" + (f"<sup>{T}</sup>" if T > 1 else "")
                + f" = <b>{_vis(F0)} euros</b> per 100 kroner.</p>"
                  f"<p><b>Step 3: see it as trades.</b> Borrow {tall(100 * x, 2)} euros and buy 100 kroner. In {tid} you owe "
                  f"{_et(100 * x * h ** T, 2, 4)} euros and have {_et(100 * u ** T, 2, 4)} kroner. Per 100 kroner that is {_vis(F0)} euros.</p>"
                  f"<p><b>Check:</b> the krone has the higher interest rate, so it must be cheaper forward than today. It is.</p>"
                  "<p><b>Remember:</b> the answer does not depend on who you are. It depends on which currency the price is written in.</p>")
        return _pris(r, q, F0, feller(100 * x, h, u, T, "kroner", "euros", "euro"), kort, full, enhet="euros", rel=tol, fast=1)

    # implisitt: den utenlandske renten som ligger i terminkursen
    kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(-9, 9))
    if abs(ph - pu) < 1.4:
        raise Avvis("for liten renteforskjell")
    h = 1 + ph / 100
    F0 = rund(x * h / (1 + pu / 100), 3)
    ru = x * h / F0 - 1
    q = (f"<p>One {en} costs {tall(x, 2)} NOK today and {_kurs(F0)} NOK in the one-year forward market. The one-year risk-free rate in Norway is "
         f"{_pt(ph)}. There is no arbitrage.</p><p>What is the one-year risk-free rate in {omr}?</p>")
    gap = F0 / x - 1
    _godta(ru * 100, (h / rund(F0 / x, 3) - 1) * 100, rel=0.002, abs_=0.051)
    _skill(ru * 100, ph - gap * 100, rel=0.002, abs_=0.051)                 # renteforskjellen i stedet for forholdet
    kand = [
        (h * F0 / x - 1, "The two exchange rates have changed places. Check that a foreign deposit covered forward gives the Norwegian rate."),
        (abs(gap), "This is the gap between the forward rate and today's rate. It shows the difference between the two interest rates and not "
                   "the foreign one."),
        (ph / 100, "This is the Norwegian rate. The two rates are equal only when the forward rate equals today's rate."),
    ]
    alt = [R(pst(ru, 3), ru)] + [F(pst(v, 3), t, v) for v, t in _velg(r, ru, kand, minst=0.0015)]
    kort = (f"<p><b>{pst(ru, 3)}.</b> 1 + {RU} = {KURS}(1 + {RH})/{F_0} = {tall(x, 2)} × {_et(h)}/{_vis(F0)} = {tall(1 + ru, 5)}.</p>")
    full = ("<p><b>What the forward rate reveals.</b> A Norwegian deposit and a foreign deposit that is sold forward are both free of risk. They must "
            "give the same number of kroner. That ties the foreign rate to the other three numbers.</p>"
            f"<p><b>Step 1: the Norwegian deposit.</b> {tall(x, 2)} NOK becomes {tall(x, 2)} × {_et(h)} = {_pr(x * h)} NOK.</p>"
            f"<p><b>Step 2: the foreign deposit.</b> {tall(x, 2)} NOK buys 1 {en}. It becomes 1 + {RU} {fl}, sold forward at {_vis(F0)}.</p>"
            f"<p><b>Step 3: make them equal.</b> 1 + {RU} = {_pr(x * h)}/{_vis(F0)} = {tall(1 + ru, 5)}. So {RU} = <b>{pst(ru, 3)}</b>.</p>"
            f"<p><b>Check:</b> the {en} is {'more expensive' if F0 > x else 'cheaper'} forward than today. Then its interest rate must be "
            f"{'lower' if F0 > x else 'higher'} than the Norwegian one. {pst(ru, 3)} is {'below' if F0 > x else 'above'} {_pt(ph)}.</p>"
            "<p><b>Remember:</b> the currency with the lower rate has the forward premium.</p>")
    return sporsmal(q, alt, kort, full, tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.051))


# ---------------------------------------------------------------------------
# forward-valutaarb · Valutaarbitrasje: handlene og gevinsten
# ---------------------------------------------------------------------------
@familie("forward-valutaarb", tema="forward", antall=9, tittel="Currency arbitrage: trades and profit",
         hjelp=hjelp3(
             "The forward rate does not fit the two interest rates. You find the trades that use this without risk and what they earn.",
             "Fair rate: F<sub>0</sub> = x<sub>0</sub>[(1 + r<sub>h</sub>)/(1 + r<sub>u</sub>)]<sup>T</sup>. Forward too high: borrow at home, buy "
             "foreign currency, deposit it and sell it forward. Forward too low: borrow foreign currency, change it, deposit at home and buy "
             "forward.",
             "<p><b>Step 1: the fair forward rate.</b> Home rate on top, foreign rate below, for the right number of years.</p>"
             "<p><b>Step 2: too high or too low?</b> Compare the forward rate in the market with the fair one and not with today's rate.</p>"
             "<p><b>Step 3: start with a loan</b> of one unit in the currency you should borrow. Change it, deposit it and let everything grow with "
             "interest.</p>"
             "<p><b>Step 4: cover with the forward.</b> The amount is what the deposit has become, with interest.</p>"
             "<p><b>Step 5: repay the loan.</b> What is left is the profit.</p>"
             "<p><b>Watch out:</b> a contract over several years needs interest for every year, on both sides.</p>",
         ))
@_former("forward-valutaarb", ["hoy", "laan", "lav_u", "lav_nok", "to_hoy", "to_lav", "handler_lav", "handler_hoy", "handler_lik"])
def _(r, form):
    if form.startswith("handler"):
        lik, lav = form == "handler_lik", form == "handler_lav"
        kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(1.0, 9) if form != "handler_hoy" else (-9, -1.0))
        h, u = 1 + ph / 100, 1 + pu / 100
        fair = x * h / u
        if lik:
            F0 = rund(fair, 3)
        elif lav:      # over dagens kurs, men under den rettferdige
            F0 = rund(x + (fair - x) * r.choice([0.25, 0.35, 0.45]), 2)
        else:          # under dagens kurs, men over den rettferdige
            F0 = rund(x - (x - fair) * r.choice([0.25, 0.35, 0.45]), 2)
        if not lik and (abs(F0 - fair) < 0.06 or abs(F0 - x) < 0.02):
            raise Avvis("for liten feilprising")
        q = (f"<p>One {en} costs {tall(x, 2)} NOK today and {_kurs(F0)} NOK in the one-year forward market. The one-year risk-free rate is "
             f"{_pt(ph)} in Norway and {_pt(pu)} in {omr}. You can borrow and lend at these rates.</p>"
             f"<p>Which trades give you a certain profit in one year?</p>")
        kj = f"Borrow kroner, buy {fl} today and sell {fl} forward"
        sa = f"Borrow {fl}, change them into kroner today and buy {fl} forward"
        no = "No trades do, because the forward rate is fair"
        be = f"Borrow kroner and buy {fl} both today and forward"
        naiv = "This follows when the forward rate is compared with today's rate. Compare with the fair forward rate."
        bet = f"Both positions gain when the {en} gets stronger and lose when it gets weaker. That is a bet and not an arbitrage."
        steg1 = (f"<p><b>Step 1: the fair rate.</b> {tall(x, 2)} × {_et(h)}/{_et(u)} = {tall(fair, 3)} NOK per {en}.</p>")
        G, U = x * h, u
        if lik:
            alt = [R(no), F(kj, f"The {en} costs more forward than today, but the loan in kroner also costs more than the deposit gives." if F0 > x else naiv),
                   F(sa, f"You must buy back more {fl} than you borrowed, because the loan carries interest. Work out what is left."),
                   F(be, bet)]
            kort = (f"<p><b>There is no arbitrage.</b> {tall(x, 2)} × {_et(h)}/{_et(u)} = {tall(fair, 3)}. That is exactly the rate in the "
                    f"market.</p>")
            full = (steg1 + f"<p><b>Step 2: compare.</b> The market rate is {tall(F0, 3)}. The two are equal.</p>"
                    f"<p><b>Why it looks like free money.</b> The {en} is sold forward for more than it costs today. But you pay {_pt(ph)} on the "
                    f"loan in kroner and earn only {_pt(pu)} on the deposit. The gain on the exchange rate covers exactly this gap.</p>"
                    "<p><b>Step 3: test the trades.</b></p>"
                    + _tabell(["Trade", "Today", "In one year"], [
                        (f"Borrow {tall(x, 2)} NOK", f"+{tall(x, 2)} NOK", f"{MINUS}{tall(G, 3)} NOK"),
                        (f"Buy 1 {en} and deposit it", f"{MINUS}{tall(x, 2)} NOK", f"+{_et(U)} {kode}"),
                        (f"Sell {_et(U)} {kode} forward", "0", f"{MINUS}{_et(U)} {kode}<br>+{tall(rund(U * F0, 3), 3)} NOK"),
                        ("<b>Total</b>", "<b>0</b>", "<b>0</b>")])
                    + "<p><b>Remember:</b> a forward rate above today's rate is no sign of a mistake. It reflects the two interest rates.</p>")
            if abs(rund(U * F0, 3) - rund(G, 3)) > 1e-9:
                raise Avvis("tabellen går ikke i null med tre desimaler")
        elif lav:
            alt = [R(sa), F(kj, naiv), F(no, "Work out the fair rate from the two interest rates. The market rate is not equal to it."), F(be, bet)]
            K = x * h / F0
            kort = (f"<p><b>Borrow {fl}, change them, deposit kroner and buy {fl} forward.</b> The fair rate is {tall(fair, 3)}. The market "
                    f"asks only {tall(F0, 2)}, so {fl} are cheap forward.</p>")
            full = (steg1 + f"<p><b>Step 2: compare.</b> The market rate {tall(F0, 2)} is above today's {tall(x, 2)} but below the fair rate. So "
                    f"{fl} are too cheap forward. Buy them there.</p>"
                    f"<p><b>Step 3: remove the risk.</b> Sell {fl} today. You get them with a loan in {fl}.</p>"
                    + _tabell(["Trade", "Today", "In one year"], [
                        (f"Borrow 1 {en}", f"+1 {kode}", f"{MINUS}{_et(U)} {kode}"),
                        (f"Change it and deposit {tall(x, 2)} NOK", f"{MINUS}1 {kode}", f"+{tall(G, 3)} NOK"),
                        (f"Buy {tall(K, 4)} {kode} forward at {tall(F0, 2)}", "0", f"+{tall(K, 4)} {kode}<br>{MINUS}{tall(G, 3)} NOK"),
                        ("<b>Total</b>", "<b>0</b>", f"<b>+{tall(K - U, 4)} {kode}</b>")])
                    + f"<p><b>Check:</b> no kroner are left in the last row and the profit is known today.</p>"
                      "<p><b>Remember:</b> compare the market rate with the fair forward rate and never with today's rate.</p>")
        else:
            alt = [R(kj), F(sa, naiv), F(no, "Work out the fair rate from the two interest rates. The market rate is not equal to it."), F(be, bet)]
            kort = (f"<p><b>Borrow kroner, buy {fl}, deposit them and sell them forward.</b> The fair rate is {tall(fair, 3)}. The market pays "
                    f"{tall(F0, 2)}, so {fl} are expensive forward.</p>")
            P = rund(U * F0, 3) - rund(G, 3)
            full = (steg1 + f"<p><b>Step 2: compare.</b> The market rate {tall(F0, 2)} is below today's {tall(x, 2)} but above the fair rate. So "
                    f"{fl} are too expensive forward. Sell them there.</p>"
                    f"<p><b>Step 3: remove the risk.</b> Get the {fl} today with a loan in kroner.</p>"
                    + _tabell(["Trade", "Today", "In one year"], [
                        (f"Borrow {tall(x, 2)} NOK", f"+{tall(x, 2)} NOK", f"{MINUS}{tall(G, 3)} NOK"),
                        (f"Buy 1 {en} and deposit it", f"{MINUS}{tall(x, 2)} NOK", f"+{_et(U)} {kode}"),
                        (f"Sell {_et(U)} {kode} forward at {tall(F0, 2)}", "0", f"{MINUS}{_et(U)} {kode}<br>+{tall(U * F0, 3)} NOK"),
                        ("<b>Total</b>", "<b>0</b>", f"<b>+{tall(P, 3)} NOK</b>")])
                    + f"<p><b>Check:</b> no {fl} are left in the last row and the profit is known today.</p>"
                      "<p><b>Remember:</b> compare the market rate with the fair forward rate and never with today's rate.</p>")
        return sporsmal(q, alt, kort, full)

    T = 2 if form.startswith("to") else 1
    if form == "to_hoy":            # lavere rente hjemme: ettårskursen er for høy for to år
        kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(-9, -1.0))
    elif form == "to_lav":          # høyere rente hjemme: ettårskursen er for lav for to år
        kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(1.0, 9))
    else:
        kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(-2.0, 9))
    h, u = 1 + ph / 100, 1 + pu / 100
    fair = x * (h / u) ** T
    aar = "one year" if T == 1 else "two years"
    G, U = x * h ** T, u ** T
    renter = (f"The {'one-year ' if T == 1 else ''}risk-free rate is {_pt(ph)}{' a year' if T > 1 else ''} in Norway and {_pt(pu)}"
              f"{' a year' if T > 1 else ''} in {omr}{', for all maturities' if T > 1 else ''}. You can borrow and lend at these rates.")

    def hoytabell(F0):
        return _tabell(["Trade", "Today", f"In {aar}"], [
            (f"Borrow {tall(x, 2)} NOK at {_pt(ph)}", f"+{tall(x, 2)} NOK", f"{MINUS}{_vis(G)} NOK"),
            (f"Buy 1 {en} and deposit it at {_pt(pu)}", f"{MINUS}{tall(x, 2)} NOK", f"+{_et(U)} {kode}"),
            (f"Sell {_et(U)} {kode} forward at {_kurs(F0)}", "0", f"{MINUS}{_et(U)} {kode}<br>+{_vis(U * F0)} NOK"),
            ("<b>Total</b>", "<b>0</b>", f"<b>+{_vis(U * F0 - G)} NOK</b>")])

    if form in ("hoy", "laan", "to_hoy"):
        if form == "to_hoy":
            F0 = rund(x * h / u, 3)
        else:
            F0 = rund(fair * r.choice([1.02, 1.03, 1.04, 1.05, 1.06]), 1 if form == "hoy" else 2)
        P = U * F0 - G
        abs_ = 0.0011 if T == 1 else 0.005          # over to år rundes 1.092025 til 1.092, og det flytter gevinsten
        _godta(P, U * F0 - rund(G, 3), rel=0.004, abs_=abs_)
        if T == 2:
            _godta(P, rund(rund(U, 3) * F0, 3) - rund(x * rund(h ** T, 3), 3), rel=0.004, abs_=abs_)
            _skill(P, P / h ** T, rel=0.004, abs_=abs_)
        if abs(abs(P) * 1000 % 1 - 0.5) < 1e-3:
            raise Avvis("gevinsten ligger midt mellom to avrundinger")
        if P < 0.009 * x:
            raise Avvis("for liten feilprising")
        steg = (f"<p><b>Step 1: the fair rate.</b> {tall(x, 2)} × " + (f"({_et(h)}/{_et(u)})<sup>2</sup>" if T == 2 else f"{_et(h)}/{_et(u)}")
                + f" = {tall(fair, 3)} NOK per {en}.</p>")
        if form == "laan":
            L = r.choice([5, 10, 20, 50]) * 1_000_000
            X = L * (U * F0 / x - h)
            q = (f"<p>One {en} costs {tall(x, 2)} NOK today and {_kurs(F0)} NOK in the one-year forward market. {renter}</p>"
                 f"<p>A hedge fund borrows NOK {tall(L)} and exploits the wrong forward rate. How much does it earn in NOK after one year, when the loan "
                 f"is repaid?</p>")
            kand = [
                (L * (F0 / x - h), f"The interest on the {fl} is forgotten. The fund sells the deposit forward with interest."),
                (L * (U * F0 / x - 1), "The interest on the loan in kroner is forgotten. The bank wants it before anything is left."),
                (X / h, "This is the profit in today's money. The profit is paid after one year."),
                (L * (F0 / x - 1), "Both interest rates are forgotten. Only the two exchange rates are used."),
            ]
            _godta(X, L / 1e6 * rund(1e6 / x, 0) * U * F0 - L * h, rel=0.004)
            alt = [R(f"NOK {tall(X)}", X)] + [F(f"NOK {tall(v)}", t, v) for v, t in _velg(r, X, kand, fast=1)]
            B = L / x
            kort = (f"<p><b>NOK {tall(X)}.</b> The loan buys {tall(L)}/{tall(x, 2)} = {_mel(B)} {fl}. With interest and sold forward they bring "
                    f"{tall(B * U * F0)} NOK. The debt is {tall(L * h)}.</p>")
            full = (steg
                    + f"<p><b>Step 2: too high or too low?</b> The market pays {_kurs(F0)}, which is too much. Sell {fl} forward and get them today "
                      f"with a loan in kroner.</p>"
                      f"<p><b>Step 3: today.</b> NOK {tall(L)} buys {tall(L)}/{tall(x, 2)} = {_mel(B)} {fl}. Deposit them at {_pt(pu)}.</p>"
                      f"<p><b>Step 4: in one year.</b> The deposit is {_mel(B)} × {_et(u)} = {_mel(B * U)} {fl}. It was sold forward today, so it "
                      f"brings {_mel(B * U)} × {_kurs(F0)} = {tall(B * U * F0)} NOK.</p>"
                      f"<p><b>Step 5: repay.</b> {tall(L)} × {_et(h)} = {tall(L * h)}. The profit is <b>NOK {tall(X)}</b>.</p>"
                      f"<p><b>Check:</b> per {en} the profit is {_kurs(F0)} × {_et(u)} − {tall(x, 2)} × {_et(h)} = {tall(P, 3)} NOK. Times "
                      f"{tall(B)} {fl} gives the same, apart from rounding.</p>"
                      f"<p><b>Remember:</b> sell the deposit forward with interest, not only the {fl} you bought.</p>")
            return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK", rel=0.004))
        ett = U * F0 - G if T == 1 else None
        q = (f"<p>One {en} costs {tall(x, 2)} NOK today and {_kurs(F0)} NOK in the {TID[T][1]} forward market. {renter}</p>"
             f"<p>You exploit the wrong forward rate with no money of your own. How much do you earn in {aar}, in NOK for each {en} you buy today?</p>")
        kand = [
            (F0 - G if F0 > G else None, f"The interest on the {fl} is forgotten. The deposit has grown when you sell it."),
            (U * F0 - x, "The interest on the loan in kroner is forgotten. The bank wants it before anything is left."),
            (P / h ** T, "This is the profit in today's money. The profit is paid at delivery."),
            (abs(F0 - x), "Only the two exchange rates are compared. Both interest rates are missing."),
            (F0 - fair, f"This is the gap per {en} delivered. You deliver more than one {en}, because the deposit earns interest."),
        ] if form == "hoy" else [
            (0.0, "One year of interest makes this forward rate look fair. The contract runs for two years."),
            (U * F0 - x, "The interest on the loan in kroner is forgotten. The bank wants it before anything is left."),
            (P / h ** T, "This is the profit in today's money. The profit is paid at delivery."),
            (abs(F0 - x), "Only the two exchange rates are compared. Both interest rates are missing."),
            (abs(U * F0 - x * h), "The loan carries one year of interest and the deposit two. Both run for two years."),
        ]
        kand = [k for k in kand if k[0] is not None]
        kort = (f"<p><b>{tall(P, 3)} NOK per {en}.</b> {_et(U)} {fl} sold at {_kurs(F0)} bring {_vis(U * F0)}. The debt is {tall(x, 2)} × "
                f"{_opp(h, T)} = {_vis(G)}.</p>")
        full = (steg
                + f"<p><b>Step 2: too high or too low?</b> The market pays {_kurs(F0)}. That is too much. Sell {fl} forward and get them today with a "
                  f"loan in kroner.</p>"
                + (f"<p><b>The catch.</b> {_kurs(F0)} is the fair rate for <i>one</i> year. This contract runs for two, so the interest counts "
                   f"twice.</p>" if T == 2 else "")
                + "<p><b>Step 3: the table.</b></p>" + hoytabell(F0)
                + f"<p><b>Result:</b> <b>{tall(P, 3)} NOK</b> in {aar} for each {en} you buy. The {fl} cancel, so no currency risk is left.</p>"
                  f"<p><b>Check:</b> the gap to the fair rate is {_kurs(F0)} − {tall(fair, 3)} per {en} delivered. You deliver {_et(U)}, so the profit is a "
                  f"little larger than the gap.</p>"
                  "<p><b>Remember:</b> forward too high: borrow at home. Forward too low: borrow abroad.</p>")
        _sum([U * F0, -G], P)
        alt = [R(f"{tall(P, 3)} NOK", P)] + [F(f"{tall(v, 3)} NOK", t, v) for v, t in _velg(r, P, kand, fast=1)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK", rel=0.004, abs=abs_))

    # terminkursen er for lav: lån utenlandsk valuta
    if form == "to_lav":
        F0 = rund(x * h / u, 3)
    else:
        F0 = rund(fair * r.choice([0.94, 0.95, 0.96, 0.97, 0.98]), 2)
    if fair - F0 < 0.008 * x:
        raise Avvis("for liten feilprising")
    A = r.choice([100_000, 500_000, 1_000_000, 2_000_000])
    NOKs = A * x * h ** T
    steg = (f"<p><b>Step 1: the fair rate.</b> {tall(x, 2)} × " + (f"({_et(h)}/{_et(u)})<sup>2</sup>" if T == 2 else f"{_et(h)}/{_et(u)}")
            + f" = {tall(fair, 3)} NOK per {en}.</p>"
            f"<p><b>Step 2: too high or too low?</b> The market asks only {_kurs(F0)}. That is too little, so {fl} are cheap forward. Buy them "
            f"there and sell {fl} today. You get them with a loan in {fl}.</p>"
            + (f"<p><b>The catch.</b> {_kurs(F0)} is the fair rate for <i>one</i> year. This contract runs for two, so the interest counts "
               f"twice.</p>" if T == 2 else ""))
    innledning = (f"<p>One {en} costs {tall(x, 2)} NOK today and {_kurs(F0)} NOK in the {TID[T][1]} forward market. {renter}</p>")
    if form == "lav_nok":
        X = NOKs - A * U * F0
        q = (innledning + f"<p>You borrow {kode} {tall(A)} and exploit the wrong forward rate. You buy forward exactly the {fl} you need to repay the "
             f"loan. How many kroner are left after one year?</p>")
        kand = [
            (NOKs - A * F0, f"You buy back only what you borrowed. The loan in {fl} also carries interest."),
            (abs(A * x - A * U * F0), "The interest on the deposit in kroner is forgotten."),
            (X / h, "This is the profit in today's money. The question asks for the amount after one year."),
            (A * abs(x - F0), "Only the two exchange rates are compared. Both interest rates are missing."),
        ]
        _godta(X, NOKs - A * U * F0, rel=0.004)
        kort = (f"<p><b>NOK {tall(X)}.</b> The deposit grows to {tall(NOKs)}. Repaying the loan takes {tall(A * U)} {fl}, which cost "
                f"{tall(A * U * F0)} NOK forward.</p>")
        full = (steg
                + "<p><b>Step 3: the table.</b></p>"
                + _tabell(["Trade", "Today", "In one year"], [
                    (f"Borrow at {_pt(pu)}", f"+{tall(A)} {kode}", f"{MINUS}{tall(A * U)} {kode}"),
                    (f"Change at {tall(x, 2)} and deposit {tall(A * x)} NOK at {_pt(ph)}", f"{MINUS}{tall(A)} {kode}", f"+{tall(NOKs)} NOK"),
                    (f"Buy {tall(A * U)} {kode} forward at {_kurs(F0)}", "0", f"+{tall(A * U)} {kode}<br>{MINUS}{tall(A * U * F0)} NOK"),
                    ("<b>Total</b>", "<b>0</b>", f"<b>+{tall(X)} NOK</b>")])
                + f"<p><b>Result:</b> <b>NOK {tall(X)}</b>. The {fl} from the forward repay the loan and the rest of the kroner is yours.</p>"
                  f"<p><b>Check:</b> the gap to the fair rate is {tall(fair - F0, 4)} NOK per {en}. Times {tall(A * U)} {fl} gives the same amount, "
                  f"apart from rounding.</p>"
                  "<p><b>Remember:</b> forward too high: borrow at home. Forward too low: borrow abroad.</p>")
        alt = [R(f"NOK {tall(X)}", X)] + [F(f"NOK {tall(v)}", t, v) for v, t in _velg(r, X, kand, fast=1)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK", rel=0.004))

    X = NOKs / F0 - A * U
    q = (innledning + f"<p>You borrow {kode} {tall(A)} and exploit the wrong forward rate. All the kroner you have in {aar} are changed back at the forward "
         f"rate. How many {fl} are left when the loan is repaid?</p>")
    kand = [
        (NOKs / F0 - A, f"Only the amount you borrowed is repaid. The loan in {fl} also carries interest."),
        (X / U, f"This is the profit in today's money. The question asks for the amount in {aar}."),
        (A * abs(x / F0 - 1), "Only the two exchange rates are compared. Both interest rates are missing."),
        (X * F0, f"This is what is left in kroner. The question asks for {fl}."),
    ]
    if T == 2:
        kand = [(0.0, "One year of interest makes this forward rate look fair. The contract runs for two years.")] + kand
    abs_ = 1 if T == 1 else rund(0.0006 * A)              # som over: vekstfaktorene kan være rundet til tre desimaler
    _godta(X, A * (x * rund(h ** T, 3) / F0 - rund(U, 3)), rel=0.004, abs_=abs_)
    if T == 2:
        _skill(X, X / U, rel=0.004, abs_=abs_)
    kort = (f"<p><b>{kode} {tall(X)}.</b> The kroner grow to {tall(NOKs)} and buy {tall(NOKs / F0)} {fl} at {_kurs(F0)}. The loan is "
            f"{tall(A * U)} with interest.</p>")
    full = (steg
            + "<p><b>Step 3: the table.</b></p>"
            + _tabell(["Trade", "Today", f"In {aar}"], [
                (f"Borrow at {_pt(pu)}", f"+{tall(A)} {kode}", f"{MINUS}{tall(A * U)} {kode}"),
                (f"Change at {tall(x, 2)} and deposit {tall(A * x)} NOK at {_pt(ph)}", f"{MINUS}{tall(A)} {kode}", f"+{tall(NOKs)} NOK"),
                (f"Buy {kode} forward for NOK {tall(NOKs)} at {_kurs(F0)}", "0",
                 f"+{tall(NOKs / F0)} {kode}<br>{MINUS}{tall(NOKs)} NOK"),
                ("<b>Total</b>", "<b>0</b>", f"<b>+{tall(rund(NOKs / F0) - rund(A * U))} {kode}</b>")])
            + f"<p><b>Result:</b> <b>{kode} {tall(X)}</b> in {aar}. The kroner cancel, so no currency risk is left.</p>"
              f"<p><b>Check:</b> each {en} becomes {tall(x, 2)} × {_opp(h, T)}/{_kurs(F0)} = {tall(x * h ** T / F0, 5)} {fl} through Norway. The loan "
              f"grows to only {_et(U)}.</p>"
              "<p><b>Remember:</b> forward too high: borrow at home. Forward too low: borrow abroad.</p>")
    if abs(rund(NOKs / F0) - rund(A * U) - rund(X)) > 1e-9:
        raise Avvis("tabellen summerer ikke")
    alt = [R(f"{kode} {tall(X)}", X)] + [F(f"{kode} {tall(v)}", t, v) for v, t in _velg(r, X, kand, fast=1)]
    return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=kode, rel=0.004, abs=abs_))


# ---------------------------------------------------------------------------
# forward-sikring · Sikring av et beløp i utenlandsk valuta
# ---------------------------------------------------------------------------
@familie("forward-sikring", tema="forward", antall=6, tittel="Hedge an amount in foreign currency",
         hjelp=hjelp3(
             "A firm will pay or receive foreign currency later. A forward fixes the amount in kroner today. You find what the firm ends up "
             "with.",
             "With the hedge the firm exchanges at the forward rate, whatever the rate becomes. Without it the firm exchanges at the rate on that "
             "day. A receiver of foreign currency sells it forward. A payer buys it forward.",
             "<p><b>Step 1: receive or pay?</b> Decide whether the firm must sell or buy the foreign currency.</p>"
             "<p><b>Step 2: the locked amount.</b> Multiply the foreign amount by the forward rate. If the forward rate is not given, find it from "
             "the two interest rates.</p>"
             "<p><b>Step 3: compare.</b> What would the same amount have been at the rate that actually came?</p>"
             "<p><b>Step 4: the sign.</b> A seller gains on the forward when the currency falls. A buyer gains when it rises.</p>"
             "<p><b>Watch out:</b> the rate on the day you signed does not matter for the result.</p>",
         ))
@_former("forward-sikring", ["eksport", "renter", "import", "pengemarked", "veddemal", "over"])
def _(r, form):
    if form in ("eksport", "veddemal", "over"):
        kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(-2.0, 3.5))
    else:
        kode, en, fl, omr, x, ph, pu = _valutapar(r, gap=(-9, 9))
    h, u = 1 + ph / 100, 1 + pu / 100
    A = r.choice([1, 2, 3, 4, 5]) * 1_000_000

    def ferdig(q, X, kand, kort, full, fast=1, rel=0.002):
        alt = [R("NOK " + tall(X), X)] + [F("NOK " + tall(v), t, v) for v, t in _velg(r, X, kand, fast=fast)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK", rel=rel))

    if form == "eksport":
        navn = r.choice(EKSPORT)
        F0 = rund(x * h / u, 2)
        xT = rund(F0 * r.choice([0.92, 0.94, 0.96, 1.04, 1.06, 1.08]), 2)
        X = A * (F0 - xT)
        if abs(x - F0) < 0.05 or abs(xT - x) < 0.1:
            raise Avvis("dagens kurs skiller seg ikke fra de andre")
        q = (f"<p>{navn} will receive {kode} {tall(A)} from a customer in one year. One {en} costs {tall(x, 2)} NOK today. The firm sells the whole "
             f"amount forward at {tall(F0, 2)}. A year later one {en} costs {tall(xT, 2)} NOK.</p>"
             f"<p>How much more did the firm get than without the forward contract? Give a worse result as a negative number.</p>")
        kand = [
            (-X, f"The sign is turned. The firm sells {fl}, so it gains on the forward when the {en} becomes cheaper."),
            (A * (x - xT), f"The rate on the day of signing is used. The firm sells at the forward rate."),
            (A * (F0 - x), "This compares the forward rate with the rate on the day of signing. Compare with the rate when the money comes."),
            (A * (xT - x), "This is the change in the exchange rate. The firm did not sell at today's rate."),
        ]
        bra = X > 0
        kort = (f"<p><b>NOK {tall(X)}.</b> {tall(A)} × ({tall(F0, 2)} − {tall(xT, 2)}). The firm gets {tall(F0, 2)} per {en} instead of "
                f"{tall(xT, 2)}.</p>")
        full = (f"<p><b>Step 1: with the forward.</b> {tall(A)} × {tall(F0, 2)} = NOK {tall(A * F0)}. This was certain from the first day.</p>"
                f"<p><b>Step 2: without the forward.</b> {tall(A)} × {tall(xT, 2)} = NOK {tall(A * xT)}.</p>"
                f"<p><b>Step 3: the difference.</b> {tall(A * F0)} − {tall(A * xT)} = <b>NOK {tall(X)}</b>.</p>"
                f"<p><b>What it means.</b> " + (f"The {en} became cheaper and the forward protected the firm." if bra else
                f"The {en} became more expensive and the firm missed that gain. The hedge was still no mistake. It removed the risk and nobody "
                f"knew the outcome in advance.") + "</p>"
                f"<p><b>What you do not need.</b> The rate of {tall(x, 2)} on the day of signing.</p>"
                f"<p><b>Check:</b> the sum of what the customer pays and the result on the forward is always NOK {tall(A * F0)}.</p>"
                "<p><b>Remember:</b> a hedge gives certainty. It does not give the best possible outcome.</p>")
        return ferdig(q, X, kand, kort, full)

    if form == "renter":
        navn = r.choice(EKSPORT)
        T = r.choice([1, 2])
        if abs(ph - pu) < (2.4 if T == 1 else 1.4):
            raise Avvis("for liten renteforskjell")
        tid, adj = TID[T]
        F0 = x * (h / u) ** T
        X = A * F0
        _godta(X, A * rund(F0, 2), rel=0.001)
        _godta(X, A * x * rund(h / u, 3) ** T, rel=0.001)
        _skill(X, A * x * (1 + h - u) ** T, rel=0.001)          # renteforskjellen i stedet for forholdet
        q = (f"<p>{navn} will receive {kode} {tall(A)} in {tid}. One {en} costs {tall(x, 2)} NOK today. The risk-free rate is {_pt(ph)} a year in Norway "
             f"and {_pt(pu)} a year in {omr}{', for all maturities' if T > 1 else ''}. The firm sells the amount forward at the fair rate.</p>"
             f"<p>How many kroner does the firm receive in {tid}?</p>")
        kand = [
            (A * x, "Today's rate is used. The forward rate differs from it because the two interest rates differ."),
            (A * x * (u / h) ** T, "The two interest rates have changed places. The price is written in kroner, so the Norwegian rate belongs on "
                                   "top."),
            (A * x * h ** T, f"Only the Norwegian interest is included. The {fl} also have an interest rate."),
            (A * x * h / u, f"The rate for one year is used. The money comes in {tid}.") if T > 1 else None,
        ]
        brok = f"({_et(h)}/{_et(u)})<sup>2</sup>" if T == 2 else f"{_et(h)}/{_et(u)}"
        kort = (f"<p><b>NOK {tall(X)}.</b> The forward rate is {tall(x, 2)} × {brok} = {tall(F0, 4)}. Times {tall(A)} {fl}.</p>")
        full = (f"<p><b>Step 1: sell or buy?</b> The firm receives {fl} and needs kroner. It sells {fl} forward.</p>"
                f"<p><b>Step 2: the fair forward rate.</b> {F_0} = {tall(x, 2)} × {brok} = {tall(F0, 4)} NOK per {en}. This formula is on the "
                f"formula sheet.</p>"
                f"<p><b>Step 3: the amount.</b> {tall(A)} × {tall(F0, 4)} = <b>NOK {tall(X)}</b>, with the unrounded rate. The firm knows this today, "
                f"whatever happens to the {en}.</p>"
                f"<p><b>The same without a forward.</b> The firm can borrow {tall(A)}/{_opp(u, T)} = {tall(A / u ** T)} {fl} today, change them into "
                f"kroner and deposit the money. The customer's payment repays the loan. In {tid} the firm has {tall(A / u ** T)} × {tall(x, 2)} × "
                f"{_opp(h, T)} kroner, which is the same amount.</p>"
                f"<p><b>Check:</b> the rate is {'higher' if ph > pu else 'lower'} in Norway, so the forward rate must be {'above' if ph > pu else 'below'} "
                f"{tall(x, 2)}.</p>"
                "<p><b>Remember:</b> find the forward rate first, then multiply.</p>")
        return ferdig(q, X, kand, kort, full, rel=0.001)

    if form == "import":
        navn = r.choice(IMPORT)
        fair = x * h / u
        F0 = rund(fair * r.choice([0.97, 0.98, 1.02, 1.03]), 2)
        X = A * abs(F0 - fair)
        _godta(X, abs(A * F0 - rund(A / u) * x * h), rel=0.004)
        if abs(F0 - x) < 0.03 or abs(abs(F0 - x) - abs(F0 - fair)) < 0.02:
            raise Avvis("for like tall")
        dyr = F0 > fair
        q = (f"<p>{navn} must pay {kode} {tall(A)} in one year. The bank sells {fl} forward at {tall(F0, 2)} NOK. The firm can also buy {fl} today at "
             f"{tall(x, 2)} with a loan in kroner and keep them in a deposit until the bill is due. The one-year interest rate is {_pt(ph)} in NOK and "
             f"{_pt(pu)} in {kode}.</p><p>How many kroner does the firm save in one year by choosing the cheaper way?</p>")
        kand = [
            (A * abs(F0 - x), f"The interest is left out. Buying {fl} today costs interest on the loan and gives interest on the deposit."),
            (A * abs(F0 - x * h), f"The deposit is forgotten. The firm needs to buy fewer {fl} today, because they earn interest."),
            (X / h, "This is the saving in today's money. The question asks for the amount in one year."),
            (A * abs(F0 - x * u / h), "The two interest rates have changed places. The loan is in kroner and the deposit in foreign currency."),
        ]
        B = A / u
        kort = (f"<p><b>NOK {tall(X)}.</b> The forward costs {tall(A * F0)}. Buying today costs {tall(A)}/{_et(u)} × {tall(x, 2)} × {_et(h)} = "
                f"{tall(A * fair)}.</p>")
        full = (f"<p><b>Step 1: the forward.</b> {tall(A)} × {tall(F0, 2)} = NOK {tall(A * F0)} in one year.</p>"
                f"<p><b>Step 2: buy today.</b> The deposit must grow to {tall(A)}. So the firm needs {tall(A)}/{_et(u)} = {_mel(B)} {fl} now. They cost "
                f"{_mel(B)} × {tall(x, 2)} = NOK {tall(B * x)}.</p>"
                f"<p><b>Step 3: the loan.</b> After one year the debt is {tall(B * x)} × {_et(h)} = NOK {tall(A * fair)}.</p>"
                f"<p><b>Step 4: compare.</b> The {'loan and the deposit are' if dyr else 'forward is'} cheaper by <b>NOK {tall(X)}</b>.</p>"
                f"<p><b>Why they differ.</b> The fair forward rate is {tall(x, 2)} × {_et(h)}/{_et(u)} = {tall(fair, 4)}. The bank asks "
                f"{tall(F0, 2)}. The gap times {tall(A)} is the saving.</p>"
                "<p><b>Check:</b> both ways remove all currency risk. Only the price differs, so this is also an arbitrage opportunity.</p>"
                "<p><b>Remember:</b> a loan at home plus a deposit abroad is a home-made forward.</p>")
        return ferdig(q, X, kand, kort, full, rel=0.004)

    if form == "pengemarked":
        navn = r.choice(IMPORT)
        T = r.choice([1, 2])
        tid, adj = TID[T]
        if pu < (2.4 if T == 1 else 1.4):
            raise Avvis("for lav utenlandsk rente")
        X = A * x / u ** T
        F0 = rund(x * (h / u) ** T, 2)
        q = (f"<p>{navn} must pay {kode} {tall(A)} in {tid}. One {en} costs {tall(x, 2)} NOK today and {tall(F0, 2)} NOK in the {adj} forward market. The "
             f"risk-free rate is {_pt(ph)} a year in Norway and {_pt(pu)} a year in {omr}. The firm has the kroner already and wants to remove the "
             f"risk today without a forward. It buys {fl} now and deposits them.</p><p>How many kroner does it need today?</p>")
        kand = [
            (A * x, f"The firm then has too many {fl}. The deposit earns interest until the bill is due."),
            (A * x / h ** T, f"The Norwegian rate is used. The deposit is in {fl} and earns the foreign rate."),
            (A * F0, "This is what the firm would pay at delivery with a forward. The question asks for kroner today."),
            (A * x * u ** T, "The interest works the wrong way. The deposit grows, so the firm needs less today and not more."),
        ]
        kort = (f"<p><b>NOK {tall(X)}.</b> The firm needs {tall(A)}/{_opp(u, T)} = {_mel(A / u ** T)} {fl} today. They cost {tall(x, 2)} NOK "
                f"each.</p>")
        full = (f"<p><b>Step 1: how many {fl} today?</b> The deposit must become {tall(A)} in {tid}. It earns {_pt(pu)} a year. The firm needs "
                f"{tall(A)}/{_opp(u, T)} = {_mel(A / u ** T)} {fl}.</p>"
                f"<p><b>Step 2: what do they cost?</b> {_mel(A / u ** T)} × {tall(x, 2)} = <b>NOK {tall(X)}</b>.</p>"
                f"<p><b>Compare with a forward.</b> The firm could keep the kroner in a Norwegian deposit and buy {fl} forward at {tall(F0, 2)}. Then it "
                f"needs {tall(A)} × {tall(F0, 2)}/{_opp(h, T)} = NOK {tall(A * F0 / h ** T)} today. That is the same, apart from the rounding of the "
                f"forward rate.</p>"
                f"<p><b>Check:</b> the amount is below {tall(A)} × {tall(x, 2)} = {tall(A * x)}, because the deposit earns interest.</p>"
                "<p><b>Remember:</b> a fair forward and a foreign deposit cost the same. Both remove the currency risk.</p>")
        return ferdig(q, X, kand, kort, full)

    if form == "veddemal":
        F0 = rund(x * h / u, 2)
        xT = rund(F0 * r.choice([0.93, 0.95, 0.97, 1.03, 1.05, 1.07]), 2)
        kjoper = r.choice([True, False])
        f = 1 if kjoper else -1
        X = f * A * (xT - F0)
        if abs(x - F0) < 0.05 or abs(xT - x) < 0.05:
            raise Avvis("dagens kurs skiller seg ikke fra de andre")
        q = (f"<p>A fund believes that the {en} will become {'stronger' if kjoper else 'weaker'}. It has no income or bills in {fl}. The {en} costs "
             f"{tall(x, 2)} NOK today and {tall(F0, 2)} NOK in the one-year forward market. The fund {'buys' if kjoper else 'sells'} {kode} {tall(A)} "
             f"forward. A year later one {en} costs {tall(xT, 2)} NOK.</p><p>What is the fund's result at delivery? Give a loss as a negative "
             f"number.</p>")
        kand = [
            (-X, f"The sign is turned. A {'buyer' if kjoper else 'seller'} gains when the {en} costs {'more' if kjoper else 'less'} than the forward "
                 f"rate."),
            (f * A * (xT - x), "The rate on the day of signing is used. The fund trades at the forward rate."),
            (0.0, "The fund cannot walk away. A forward is an obligation and not an option.") if X < 0 else None,
            (f * A * (F0 - x), "This compares two rates that were known on the first day. The result depends on the rate at delivery."),
        ]
        vant = X > 0
        kort = (f"<p><b>NOK {tall(X)}.</b> {tall(A)} × " + (f"({tall(xT, 2)} − {tall(F0, 2)})" if kjoper else f"({tall(F0, 2)} − {tall(xT, 2)})")
                + f". The fund {'buys' if kjoper else 'sells'} at {tall(F0, 2)} and {'sells' if kjoper else 'buys'} at {tall(xT, 2)}.</p>")
        full = (f"<p><b>Step 1: the forward.</b> The fund {'pays' if kjoper else 'receives'} {tall(F0, 2)} NOK per {en}, whatever the {en} costs.</p>"
                f"<p><b>Step 2: the market.</b> It {'sells' if kjoper else 'buys'} the {fl} at {tall(xT, 2)} on the same day.</p>"
                f"<p><b>Step 3: the result.</b> " + (f"{tall(xT, 2)} − {tall(F0, 2)}" if kjoper else f"{tall(F0, 2)} − {tall(xT, 2)}")
                + f" = {tall(X / A, 2)} per {en}. Times {tall(A)}: <b>NOK {tall(X)}</b>.</p>"
                + (f"<p><b>Why the loss cannot be avoided.</b> A forward binds both sides. Only an option lets you walk away. An option costs a "
                   f"premium.</p>" if not vant else
                   f"<p><b>Why this is a bet.</b> The fund had no {fl} to protect. If the {en} had moved the other way, it would have lost the same "
                   f"way.</p>")
                + f"<p><b>What you do not need.</b> The rate of {tall(x, 2)}. The fund never traded at it.</p>"
                  f"<p><b>Check:</b> the bank on the other side has exactly the opposite result.</p>"
                  "<p><b>Remember:</b> the same contract is a hedge for a firm with foreign income and a bet for a fund without.</p>")
        return ferdig(q, X, kand, kort, full)

    # over: solgt mer på termin enn det som faktisk kom inn
    navn = r.choice(EKSPORT)
    A = r.choice([4, 5, 6, 8]) * 1_000_000
    B = A - r.choice([1, 2, 3]) * 1_000_000
    F0 = rund(x * h / u, 2)
    xT = rund(F0 * r.choice([0.92, 0.95, 1.05, 1.08, 1.1]), 2)
    X = A * F0 - (A - B) * xT
    mangler = A - B
    q = (f"<p>{navn} expected to receive {kode} {tall(A)} in one year and sold all of it forward at {tall(F0, 2)} NOK. A customer went bankrupt and only "
         f"{kode} {tall(B)} came in. On the delivery day one {en} costs {tall(xT, 2)} NOK.</p>"
         f"<p>How many kroner is the firm left with when the forward contract is fulfilled?</p>")
    kand = [
        (B * F0, "The contract is cut down to what came in. A forward is an obligation, so the whole amount must be delivered."),
        (A * F0, f"The firm does not have all these {fl}. It must buy the missing ones first."),
        (B * xT, "The forward is ignored. The firm must deliver at the agreed rate."),
        (B * F0 + mangler * xT, f"The missing {fl} are counted as income. The firm must buy them and pay for them."),
    ]
    tap = xT > F0
    kort = (f"<p><b>NOK {tall(X)}.</b> The bank pays {tall(A)} × {tall(F0, 2)}. The firm must buy {tall(mangler)} {fl} at {tall(xT, 2)} to deliver "
            f"enough.</p>")
    full = (f"<p><b>Step 1: the promise.</b> The firm must deliver {tall(A)} {fl}. The bank pays {tall(A)} × {tall(F0, 2)} = NOK {tall(A * F0)}.</p>"
            f"<p><b>Step 2: the missing {fl}.</b> {tall(A)} − {tall(B)} = {tall(mangler)}. The firm buys them in the market for {tall(mangler)} × "
            f"{tall(xT, 2)} = NOK {tall(mangler * xT)}.</p>"
            f"<p><b>Step 3: what is left.</b> {tall(A * F0)} − {tall(mangler * xT)} = <b>NOK {tall(X)}</b>.</p>"
            f"<p><b>Check:</b> the {tall(B)} {fl} that came in are worth {tall(B * F0)} at the forward rate. On the missing {tall(mangler)} the firm "
            f"{'loses' if tap else 'gains'} {tall(max(xT, F0), 2)} − {tall(min(xT, F0), 2)} per {en}, in total {tall(mangler * abs(xT - F0))}. "
            f"{tall(B * F0)} {MINUS if tap else '+'} {tall(mangler * abs(xT - F0))} = {tall(X)}.</p>"
            "<p><b>What it means.</b> The part of the forward without income behind it was a bet and not a hedge. An uncertain income should "
            "therefore not be sold forward in full.</p>"
            "<p><b>Remember:</b> a forward must be fulfilled, also when the reason for it has disappeared.</p>")
    return ferdig(q, X, kand, kort, full)


# ---------------------------------------------------------------------------
# forward-futures · Daglig oppgjør og marginkonto
# ---------------------------------------------------------------------------
# (vare, kontraktens størrelse med ord, størrelse, valuta, startpriser, steg i prisen, desimaler, startmargin i prosent)
FUTURES = [
    ("oil", "1 000 barrels", 1000, "USD", [72, 78, 84, 90], 0.5, 2),
    ("wheat", "50 tonnes", 50, "EUR", [210, 225, 240], 1, 0),
    ("copper", "25 tonnes", 25, "USD", [8600, 9000, 9400], 25, 0),
    ("aluminium", "25 tonnes", 25, "USD", [2300, 2400, 2600], 5, 0),
]


def _marginrader(F0, dager, stk, retning, start):
    """Rader (dag, pris, gevinst, saldo) for marginkontoen. Én rad per dag, uten påfyll."""
    rader, saldo, forrige = [], start, F0
    for i, F in enumerate(dager, 1):
        g = retning * stk * (F - forrige)
        saldo += g
        rader.append((i, F, g, saldo))
        forrige = F
    return rader


@familie("forward-futures", tema="forward", antall=6, tittel="Daily settlement and margin in a futures contract",
         hjelp=hjelp3(
             "A futures contract is settled every day through a margin account. You follow the account from day to day.",
             "Gain on one day = number of units × (today's settlement price − yesterday's), for a buyer. A seller has the opposite sign. If the "
             "balance falls below the maintenance margin, you must fill it up to the initial margin.",
             "<p><b>Step 1: how many units?</b> Multiply the number of contracts by the size of one contract.</p>"
             "<p><b>Step 2: the change each day.</b> On the first day, compare with the price at which you traded. After that, compare with the "
             "day before.</p>"
             "<p><b>Step 3: the balance.</b> Start with the initial margin and add the gains and losses.</p>"
             "<p><b>Step 4: margin call?</b> Compare the balance each day with the maintenance margin.</p>"
             "<p><b>Watch out:</b> a margin call asks for enough to reach the initial margin and not only the maintenance margin.</p>",
         ))
@_former("forward-futures", ["saldo", "saldo_kort", "dag", "krav", "pafyll", "utloser"])
def _(r, form):
    vare, str_, enh, val, priser, steg, d = r.choice(FUTURES)
    F0 = r.choice(priser)
    n = r.choice([2, 3, 4, 5])
    stk = n * enh
    kort_ = form == "saldo_kort" or (form in ("dag", "krav", "utloser") and r.random() < 0.5)
    ret = -1 if kort_ else 1
    # Startmarginen er 6 til 9 % av verdien og vedlikeholdsmarginen 75 til 80 % av den, i runde tall per kontrakt.
    IM = rund(F0 * enh * r.choice([0.06, 0.07, 0.08, 0.09]), -2)
    MM = rund(IM * r.choice([0.75, 0.8]), -2)
    handel = f"{'sell' if kort_ else 'buy'} {n} futures contracts on {vare} at {val} {tall(F0, d)}"
    pris_ = lambda x: tall(x, d)                                                                      # noqa: E731
    per = {"oil": "barrel", "wheat": "tonne", "copper": "tonne", "aluminium": "tonne"}[vare]

    def dager_(k, lengde):
        """Prisene ved oppgjøret, trukket som steg på inntil k steg om dagen."""
        ut, F = [], F0
        for _ in range(lengde):
            F += steg * r.choice([i for i in range(-k, k + 1) if i])
            ut.append(rund(F, 2))
        return ut

    def pristabell(dager):
        return _tabell(["", *[f"Day {i}" for i in range(1, len(dager) + 1)]], [["Settlement price", *[pris_(x) for x in dager]]])

    def kontotabell(rader, start):
        return _tabell(["Day", "Settlement price", "Gain that day", "Balance"],
                       [("Start", pris_(F0), "", tall(start))] +
                       [(f"Day {i}", pris_(F), _bel(g, 0), tall(s)) for i, F, g, s in rader])

    def ferdig(q, X, kand, kort, full, fast=1, d=0):
        alt = [R(f"{val} {tall(X, d)}", X)] + [F(f"{val} {tall(v, d)}", t, v) for v, t in _velg(r, X, kand, fast=fast)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=val, rel=0.002))

    start = n * IM
    marked = (f"One contract covers {str_}. ")
    maks = max(3, int(IM / (enh * steg) * 0.5))         # største bevegelse per dag, i steg
    husk = "<p><b>Remember:</b> every day the futures price moves, the money moves the same day.</p>"

    if form in ("saldo", "saldo_kort"):
        dager = dager_(maks, 4)
        rader = _marginrader(F0, dager, stk, ret, start)
        if min(s for *_x, s in rader) < n * MM or abs(dager[-1] - F0) < 1.5 * steg or dager[-1] in dager[:-1]:
            raise Avvis("kontoen faller under vedlikeholdsmarginen eller ender der den begynte")
        X = rader[-1][3]
        q = (f"<p>You {handel} per {per}. {marked}The initial margin is {val} {tall(IM)} per contract. These are the settlement prices on the next "
             f"four days:</p>" + pristabell(dager)
             + "<p>The balance stays above the maintenance margin and you take nothing out. What is the balance on your margin account after day "
               "4?</p>")
        siste = rader[-1][2]
        kand = [
            (start - (X - start), f"The sign is turned. A {'seller' if kort_ else 'buyer'} gains when the futures price "
                                  f"{'falls' if kort_ else 'rises'}."),
            (start + siste, "Only the last day is counted. The account is settled every day from the start."),
            (start + (X - start) / n, "The gain is counted for one contract only."),
            (start + ret * stk * (max(dager) - F0), "The highest price is used. The account follows the last settlement price."),
            (start, "The gains and losses are not booked. A futures contract is settled every day."),
        ]
        kort = (f"<p><b>{val} {tall(X)}.</b> Start {tall(start)}. The price went from {pris_(F0)} to {pris_(dager[-1])}. With {tall(stk)} units "
                f"{'sold' if kort_ else 'bought'} that is {_bel(X - start, 0)}.</p>")
        full = (f"<p><b>Step 1: units and starting balance.</b> {n} × {tall(enh)} = {tall(stk)} units. The account starts at {n} × {tall(IM)} = "
                f"{tall(start)}.</p><p><b>Step 2: settle day by day.</b> A {'seller' if kort_ else 'buyer'} gets {tall(stk)} × the "
                f"{'fall' if kort_ else 'rise'} in the price.</p>" + kontotabell(rader, start)
                + f"<p><b>Shortcut:</b> the days in between cancel. {tall(stk)} × "
                + (f"({pris_(F0)} − {pris_(dager[-1])})" if kort_ else f"({pris_(dager[-1])} − {pris_(F0)})")
                + f" = {tall(X - start)}. Add it to {tall(start)} and get <b>{val} {tall(X)}</b>.</p>"
                  f"<p><b>Compared with a forward.</b> A forward would give the same total of {tall(X - start)}, but all of it at delivery.</p>"
                + husk)
        return ferdig(q, X, kand, kort, full)

    if form == "dag":
        dager = dager_(maks, 4)
        rader = _marginrader(F0, dager, stk, ret, start)
        X = rader[2][2]
        q = (f"<p>You {handel} per {per}. {marked}These are the settlement prices on the next four days:</p>" + pristabell(dager)
             + "<p>How much is booked on your margin account on day 3? Give a withdrawal as a negative number.</p>")
        kand = [
            (ret * stk * (dager[2] - F0), "This is the total since you signed. The first two days are already settled."),
            (-X, f"The sign is turned. A {'seller' if kort_ else 'buyer'} gains when the futures price {'falls' if kort_ else 'rises'}."),
            (X / n, "This is for one contract only."),
            (rader[1][2], "This is what was booked on day 2."),
            (rader[3][2], "This is what is booked on day 4."),
        ]
        kort = (f"<p><b>{val} {tall(X)}.</b> {tall(stk)} units × " + (f"({pris_(dager[1])} − {pris_(dager[2])})" if kort_ else
                f"({pris_(dager[2])} − {pris_(dager[1])})") + ". Only the change since day 2 counts.</p>")
        full = (f"<p><b>Step 1: units.</b> {n} × {tall(enh)} = {tall(stk)}.</p>"
                f"<p><b>Step 2: the change on day 3.</b> From {pris_(dager[1])} to {pris_(dager[2])}. That is {tall(dager[2] - dager[1], d)} per "
                f"{per}.</p>"
                f"<p><b>Step 3: your side.</b> You {'sold, so you gain when the price falls' if kort_ else 'bought, so you gain when the price rises'}. "
                f"The booking is <b>{val} {tall(X)}</b>.</p>"
                "<p><b>All four days:</b></p>"
                + _tabell(["Day", "Settlement price", "Booked that day"], [(f"Day {i}", pris_(F), _bel(g, 0)) for i, F, g, _s in rader])
                + f"<p><b>Check:</b> the four bookings add up to {tall(sum(g for _i, _f, g, _s in rader))}. That is {tall(stk)} units times the change "
                  f"from {pris_(F0)} to {pris_(dager[3])}{', with the sign of a seller' if kort_ else ''}.</p>" + husk)
        return ferdig(q, X, kand, kort, full)

    if form in ("krav", "pafyll"):
        dager = dager_(maks, 4)
        rader = _marginrader(F0, dager, stk, ret, start)
        under = [i for i, *_x, s in rader if s < n * MM]
        if not under or under[0] not in (2, 3) or (form == "pafyll" and under[0] == 4):
            raise Avvis("første krav kommer på feil dag")
        k = under[0]
        saldo = rader[k - 1][3]
        if saldo < 0.35 * start:
            raise Avvis("for stort fall")
        krav = start - saldo
        if form == "krav":
            X = krav
            q = (f"<p>You {handel} per {per}. {marked}The initial margin is {val} {tall(IM)} per contract and the maintenance margin is {val} "
                 f"{tall(MM)}. When the balance falls below the maintenance margin, you must bring it back to the initial margin. "
                 f"These are the settlement prices on the next four days:</p>" + pristabell(dager) + "<p>How much must you pay in at the first margin call?</p>")
            kand = [
                (n * MM - saldo, "This only reaches the maintenance margin. The rule in the question asks for more."),
                (abs(rader[k - 1][2]), "This is the loss on the day of the margin call. Earlier days also count."),
                (start, "This is the whole initial margin. There is still money left on the account."),
                (krav / n, "This is for one contract only."),
                (start - n * MM, "This is the distance between the two margins. The balance has fallen further than that."),
            ]
            kort = (f"<p><b>{val} {tall(X)}.</b> After day {k} the balance is {tall(saldo)}. That is below {tall(n * MM)}, so it must be filled up to "
                    f"{tall(start)}.</p>")
            full = (f"<p><b>Step 1: the limits.</b> Initial margin {n} × {tall(IM)} = {tall(start)}. Maintenance margin {n} × {tall(MM)} = "
                    f"{tall(n * MM)}. You hold {tall(stk)} units.</p>"
                    "<p><b>Step 2: settle day by day</b> until the balance is too low.</p>" + kontotabell(rader[:k], start)
                    + f"<p><b>Step 3: the margin call.</b> On day {k} the balance {tall(saldo)} is below {tall(n * MM)}. You pay in {tall(start)} − "
                      f"{tall(saldo)} = <b>{val} {tall(X)}</b>.</p>"
                      f"<p><b>Check:</b> the amount equals everything you have lost since the start: {tall(stk)} × "
                      f"{tall(abs(dager[k - 1] - F0), d)} = {tall(X)}. A margin call makes you pay the loss now and not at delivery.</p>"
                      "<p><b>Remember:</b> below the maintenance margin, fill up to the initial margin.</p>")
            return ferdig(q, X, kand, kort, full)
        etter = _marginrader(dager[k - 1], dager[k:], stk, ret, start)
        X = etter[-1][3]
        if min(s for *_x, s in etter) < n * MM or abs(X - start) < 1:
            raise Avvis("nytt krav etter påfyllet, eller ingen endring")
        q = (f"<p>You {handel} per {per}. {marked}The initial margin is {val} {tall(IM)} per contract and the maintenance margin is {val} {tall(MM)}. "
             f"When the balance falls below the maintenance margin at the end of a day, you fill it up to the initial margin at once. You take "
             f"nothing out. These are the settlement prices on the next four days:</p>" + pristabell(dager) + "<p>What is the balance on your margin account after day 4?</p>")
        kand = [
            (rader[-1][3], "The margin call is missed. Compare the balance with the maintenance margin at the end of each day."),
            (X - start + n * MM, "The account is filled up only to the maintenance margin. The rule asks for more."),
            (start, "This is the balance right after the margin call. The price has moved since then."),
            (start - (X - start), "The sign is turned on the last days."),
        ]
        rad = [("Start", pris_(F0), "", "", tall(start))]
        for i, F_, g, s in rader[:k - 1]:
            rad.append((f"Day {i}", pris_(F_), _bel(g, 0), "0", tall(s)))
        rad.append((f"Day {k}", pris_(dager[k - 1]), _bel(rader[k - 1][2], 0), _bel(krav, 0), tall(start)))
        for i, F_, g, s in etter:
            rad.append((f"Day {k + i}", pris_(F_), _bel(g, 0), "0", tall(s)))
        kort = (f"<p><b>{val} {tall(X)}.</b> On day {k} the balance falls to {tall(saldo)} and is filled up to {tall(start)}. After that only the "
                f"later price changes count: {_bel(X - start, 0)}.</p>")
        full = (f"<p><b>Step 1: the limits.</b> Initial margin {n} × {tall(IM)} = {tall(start)}. Maintenance margin {n} × {tall(MM)} = "
                f"{tall(n * MM)}. You hold {tall(stk)} units.</p><p><b>Step 2: follow the account.</b></p>"
                + _tabell(["Day", "Price", "Gain that day", "Paid in", "Balance"], rad)
                + f"<p><b>Step 3: read the last line.</b> <b>{val} {tall(X)}</b>.</p>"
                  f"<p><b>Check:</b> you have put in {tall(start)} + {tall(krav)} = {tall(start + krav)}. The total result is {tall(stk)} × "
                  f"{_par(ret * (dager[-1] - F0), d)} = {tall(ret * stk * (dager[-1] - F0))}. The sum is {tall(X)}.</p>"
                  "<p><b>Remember:</b> check for a margin call every day before you go on.</p>")
        return ferdig(q, X, kand, kort, full)

    # utloser: prisen som utløser det første kravet
    X = F0 - ret * (IM - MM) / enh
    q = (f"<p>You {handel} per {per}. {marked}The initial margin is {val} {tall(IM)} per contract and the maintenance margin is {val} {tall(MM)}. You "
         f"take nothing out of the account.</p><p>At which futures price is the balance exactly at the maintenance margin, so that any further loss "
         f"gives a margin call?</p>")
    kand = [
        (F0 + ret * (IM - MM) / enh, f"This is the wrong direction. A {'seller' if kort_ else 'buyer'} loses when the price "
                                     f"{'rises' if kort_ else 'falls'}."),
        (F0 - ret * IM / enh, "Here the whole initial margin is lost. The margin call comes earlier."),
        (F0 - ret * MM / enh, "The balance has then fallen by the maintenance margin. It may only fall by the distance between the two margins."),
        (F0, "At this price nothing has been lost yet."),
        (F0 - ret * (IM - MM) / enh / n, "The loss per contract is divided by the number of contracts. Each contract has its own margin."),
    ]
    alt = [R(f"{val} {tall(X, 2)}", X)] + [F(f"{val} {tall(v, 2)}", t, v) for v, t in _velg(r, X, kand, fast=1)]
    tap = (IM - MM) / enh
    kort = (f"<p><b>{val} {tall(X, 2)}.</b> Each contract can lose {tall(IM)} − {tall(MM)} = {tall(IM - MM)}. That is {_pr(tap)} per {per}.</p>")
    full = (f"<p><b>Step 1: how much can be lost?</b> The balance starts at the initial margin. It reaches the maintenance margin when a contract has "
            f"lost {tall(IM)} − {tall(MM)} = {tall(IM - MM)}.</p>"
            f"<p><b>Step 2: per {per}.</b> One contract covers {str_}: {tall(IM - MM)}/{tall(enh)} = {_pr(tap)}.</p>"
            f"<p><b>Step 3: which way?</b> You {'sold, so you lose when the price rises' if kort_ else 'bought, so you lose when the price falls'}: "
            f"{pris_(F0)} {'+' if kort_ else MINUS} {_pr(tap)} = <b>{val} {tall(X, 2)}</b>.</p>"
            f"<p><b>What you do not need.</b> The number of contracts. With {n} contracts both the margins and the loss are {n} times as large.</p>"
            f"<p><b>Check:</b> the price moves by {pst(tap / F0, 1)} and the account loses {pst(1 - MM / IM, 0)} of its balance. Futures have high "
            f"leverage, because the margin is a small part of the value.</p>"
            "<p><b>Remember:</b> the room for losses is initial margin minus maintenance margin.</p>")
    return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=val, rel=0.002))


# ---------------------------------------------------------------------------
# forward-basis · Basis og resultatet av en sikring
# ---------------------------------------------------------------------------
# (vare, enhet, valuta, spotpriser, basis i dag, produsent, kjøper, mengde i enheter, mengde med ord)
SIKRET = [
    ("salmon", "kilo", "NOK", [82, 86, 90, 95], [2, 3, 4], "A salmon farmer", "A smokehouse", 200_000, "200 000 kilos"),
    ("oil", "barrel", "USD", [76, 81, 88, 94], [2, 3, 4], "An oil producer", "A refinery", 50_000, "50 000 barrels"),
    ("wheat", "tonne", "EUR", [205, 220, 236], [5, 7, 9], "A farm", "A flour mill", 3_000, "3 000 tonnes"),
    ("aluminium", "tonne", "USD", [2250, 2380, 2520], [50, 60, 80], "A smelter", "A window factory", 500, "500 tonnes"),
]


@familie("forward-basis", tema="forward", antall=6, tittel="Basis and the result of a futures hedge",
         hjelp=hjelp3(
             "A firm hedges with futures but trades the good itself in the ordinary market. You find the price it ends up with and what is left "
             "of the risk.",
             "Result = the price in the ordinary market + the gain on the futures. A seller of futures gains the old futures price − the new one. "
             "Basis = futures price − spot price. On the delivery day the basis is zero.",
             "<p><b>Step 1: the ordinary trade.</b> What does the firm get or pay for the good on the day it trades?</p>"
             "<p><b>Step 2: the futures.</b> Compare the futures price when the hedge starts with the futures price when it is closed. Decide who "
             "gains.</p>"
             "<p><b>Step 3: add the two.</b> For a buyer, a gain on the futures lowers the price paid.</p>"
             "<p><b>Step 4: look at the basis.</b> What remains uncertain is only the gap between the two prices when the hedge is closed.</p>"
             "<p><b>Watch out:</b> the result is the old futures price only if the hedge runs until the delivery day.</p>",
         ))
@_former("forward-basis", ["selger", "kjoper", "endring", "slutt", "inntekt", "del"])
def _(r, form):
    vare, en, val, spot, basiser, prod, kjoper, Q, Qord = r.choice(SIKRET)
    S0 = r.choice(spot)
    b0 = r.choice(basiser)
    F0 = S0 + b0
    grov = S0 > 1000
    trinn = 10 if grov else 1
    S1 = rund(S0 * r.choice([0.86, 0.9, 0.93, 1.07, 1.1, 1.14]) / trinn) * trinn
    b1 = r.choice([b for b in ([10, 20, 30, 90, 110] if grov else [1, 2, 5, 6] if S0 < 150 else [2, 3, 11, 13]) if b != b0])
    F1 = S1 + b1
    d = 0 if grov else 2
    P = lambda x: tall(x, d)                                                                          # noqa: E731
    husk = ("<p><b>Remember:</b> hedged price = old futures price minus the basis when the hedge is closed. The price level no longer matters. Only the "
            "basis does.</p>")

    def ferdig(q, X, kand, kort, full, des=None, fast=2):
        des = d if des is None else des
        alt = [R(f"{val} {tall(X, des)}", X)] + [F(f"{val} {tall(v, des)}", t, v) for v, t in _velg(r, X, kand, fast=fast)]
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=val, rel=0.002))

    tabell = _tabell(["Price per " + en, "Today", "In four months"], [("Spot price", P(S0), P(S1)), ("Futures price", P(F0), P(F1))])

    if form in ("selger", "kjoper"):
        selger = form == "selger"
        X = S1 + F0 - F1
        gev = (F0 - F1) if selger else (F1 - F0)
        hvem = prod if selger else kjoper
        q = (f"<p>{hvem} will {'sell' if selger else 'buy'} {vare} in four months and hedges today with futures that are delivered later. After four "
             f"months it {'sells' if selger else 'buys'} the {vare} in the spot market and closes the futures position.</p>" + tabell
             + f"<p>Which price per {en} does the firm end up with, including the result on the futures?</p>")
        kand = [
            (S1 - F0 + F1, f"The futures result has the wrong sign. Decide whether this firm {'sold' if selger else 'bought'} or "
                           f"{'bought' if selger else 'sold'} futures."),
            (S1, "The futures are left out. This is the result without a hedge."),
            (F0, "This would be the price only if the hedge ran until the delivery day. Here the futures are closed earlier."),
            (S0, "This is the spot price today. The firm trades in four months."),
        ]
        X_ = P(X)
        kort = (f"<p><b>{val} {X_}.</b> {'Sale' if selger else 'Purchase'} at {P(S1)}. The futures give {P(F0) if selger else P(F1)} − "
                f"{P(F1) if selger else P(F0)} = {P(gev)}, which is {'added' if selger else 'deducted from the price paid'}.</p>")
        full = (f"<p><b>Step 1: which side?</b> The firm {'loses when the price falls. It sells futures' if selger else 'loses when the price rises. It buys futures'}"
                f" to gain in that case.</p>"
                f"<p><b>Step 2: the spot market.</b> The firm {'gets' if selger else 'pays'} {P(S1)} per {en}.</p>"
                f"<p><b>Step 3: the futures.</b> {'Sold' if selger else 'Bought'} at {P(F0)} and closed at {P(F1)}. The result is {P(gev)} per {en}.</p>"
                f"<p><b>Step 4: together.</b> {P(S1)} {'+' if selger else MINUS} {_par(gev, d)} = <b>{val} {X_}</b>.</p>"
                f"<p><b>Why it is not exactly {P(F0)}.</b> The basis is the futures price minus the spot price. When the hedge is closed it is {P(F1)} − "
                f"{P(S1)} = {P(b1)}. The firm ends at {P(F0)} − {P(b1)} = {X_}.</p>"
                f"<p><b>Check:</b> without a hedge the firm would have {'got' if selger else 'paid'} {P(S1)}. The spot price moved by {P(S1 - S0)}, but the "
                f"hedged price differs from today's spot price by only {P(X - S0)}.</p>" + husk)
        if abs(X - S0) >= abs(S1 - S0):
            raise Avvis("sikringen skal gi mindre utslag enn uten")
        return ferdig(q, X, kand, kort, full)

    if form == "endring":
        if vare == "salmon":
            raise Avvis("laks ligger ikke på lager i fire måneder")
        X = Q * (b0 - b1)
        q = (f"<p>A trading firm owns {Qord} of {vare} and sells futures on the same quantity. The basis is the futures price minus the spot price. It is "
             f"{val} {tall(b0)} per {en} today. When the firm sells the {vare} and closes the futures, the spot price has "
             f"{'fallen' if S1 < S0 else 'risen'} by {val} {tall(abs(S1 - S0))} and the basis is {val} {tall(b1)}.</p>"
             f"<p>What is the total result on the {vare} and the futures together? Give a loss as a negative number.</p>")
        kand = [
            (-X, "The sign is turned. The firm has sold the expensive side of the basis and gains when the gap closes."),
            (Q * (S1 - S0), "This is the result on the goods alone. The futures offset nearly all of it."),
            (Q * b0, "The basis today is counted in full. The hedge is closed before the basis has disappeared."),
            (Q * (S1 - S0 + b0 - b1), "The change in the spot price is still included. It cancels against the futures."),
        ]
        kort = (f"<p><b>{val} {tall(X)}.</b> The change in the spot price cancels. The firm earns the fall in the basis: {tall(Q)} × ({tall(b0)} − "
                f"{tall(b1)}).</p>")
        full = (f"<p><b>Step 1: the good.</b> The {vare} changes by {tall(S1 - S0)} per {en}.</p>"
                f"<p><b>Step 2: the futures.</b> The futures price is spot plus basis. It changes by {tall(S1 - S0)} + {tall(b1)} − {tall(b0)} = "
                f"{tall(F1 - F0)}. The firm has sold, so its result is {tall(F0 - F1)}.</p>"
                f"<p><b>Step 3: together.</b> {tall(S1 - S0)} + {_par(F0 - F1)} = {tall(b0 - b1)} per {en}. That is the old basis minus the new "
                f"one.</p>"
                f"<p><b>Step 4: the whole quantity.</b> {tall(Q)} × {_par(b0 - b1)} = <b>{val} {tall(X)}</b>.</p>"
                f"<p><b>Check:</b> try a completely different spot price. Both the good and the futures change by the same amount and the sum stays "
                f"put.</p>"
                "<p><b>Remember:</b> a hedge swaps the risk of the price for the much smaller risk of the basis.</p>")
        return ferdig(q, X, kand, kort, full, des=0)

    if form == "slutt":
        X = Q * F0
        q = (f"<p>{prod} will sell {Qord} of {vare} on the delivery day of a futures contract. The futures price is {val} {P(F0)} per {en} today and the spot "
             f"price is {val} {P(S0)}. The firm sells futures on the whole quantity and keeps them until delivery. On the delivery day the spot price is "
             f"{val} {P(S1)}.</p><p>How much does the firm end up with in total, including the result on the futures?</p>")
        kand = [
            (Q * S1, "The futures are left out. This is the result without a hedge."),
            (Q * (2 * S1 - F0), "The futures result has the wrong sign. The firm sold futures."),
            (Q * S0, "This is the value at today's spot price. The firm sells on the delivery day and has hedged at the futures price."),
        ]
        kort = (f"<p><b>{val} {tall(X)}.</b> On the delivery day the futures price equals the spot price. The firm ends at the old futures price: "
                f"{tall(Q)} × {P(F0)}.</p>")
        full = (f"<p><b>Step 1: the futures price at the end.</b> On the delivery day a future is the same as buying now. So the futures price is also "
                f"{P(S1)} and the basis is zero.</p>"
                f"<p><b>Step 2: the spot market.</b> {tall(Q)} × {P(S1)} = {tall(Q * S1)}.</p>"
                f"<p><b>Step 3: the futures.</b> Sold at {P(F0)} and settled at {P(S1)}: {tall(Q)} × {_par(F0 - S1, d)} = {tall(Q * (F0 - S1))}.</p>"
                f"<p><b>Step 4: together.</b> {tall(Q * S1)} + {_par(Q * (F0 - S1))} = <b>{val} {tall(X)}</b>.</p>"
                f"<p><b>Check:</b> the spot price of {P(S1)} appears twice with opposite signs. Any other price gives the same total.</p>"
                "<p><b>Remember:</b> held until delivery, a full hedge locks in the futures price from the first day.</p>")
        return ferdig(q, X, kand, kort, full, des=0)

    if form == "inntekt":
        X = Q * (S1 + F0 - F1)
        q = (f"<p>{prod} will sell {Qord} of {vare} in four months. It sells futures on the same quantity today. After four months it sells the {vare} in the "
             f"spot market and buys the futures back.</p>" + tabell
             + "<p>How much does the firm receive in total, including the result on the futures?</p>")
        kand = [
            (Q * S1, "The futures are left out. This is the result without a hedge."),
            (Q * F0, "This would be the result only if the hedge ran until the delivery day. Here the futures are bought back earlier."),
            (Q * (S1 - F0 + F1), "The futures result has the wrong sign. The firm sold futures."),
            (Q * S0, "This is the value at today's spot price."),
        ]
        kort = (f"<p><b>{val} {tall(X)}.</b> The spot sale gives {tall(Q)} × {P(S1)} and the futures give {tall(Q)} × ({P(F0)} − {P(F1)}).</p>")
        full = (f"<p><b>Step 1: the spot market.</b> {tall(Q)} × {P(S1)} = {tall(Q * S1)}.</p>"
                f"<p><b>Step 2: the futures.</b> Sold at {P(F0)} and bought back at {P(F1)}: {tall(Q)} × {_par(F0 - F1, d)} = {tall(Q * (F0 - F1))}.</p>"
                f"<p><b>Step 3: together.</b> {tall(Q * S1)} + {_par(Q * (F0 - F1))} = <b>{val} {tall(X)}</b>.</p>"
                f"<p><b>Per {en}:</b> {P(S1 + F0 - F1)}. That is the old futures price {P(F0)} minus the basis of {P(b1)} when the hedge is closed. The basis "
                f"is the futures price minus the spot price.</p>"
                f"<p><b>Check:</b> without a hedge the firm would have {tall(Q * S1)}. The futures {'add' if F0 > F1 else 'take away'} "
                f"{tall(Q * abs(F0 - F1))}, because the price has {'fallen' if F0 > F1 else 'risen'}.</p>" + husk)
        return ferdig(q, X, kand, kort, full, des=0)

    # del: bare en del av mengden er sikret og sikringen holdes til levering
    andel = r.choice([0.25, 0.4, 0.5, 0.6, 0.75, 0.8])
    X = andel * F0 + (1 - andel) * S1
    q = (f"<p>{prod} will sell {vare} on the delivery day of a futures contract. The futures price is {val} {P(F0)} per {en} today. The firm sells futures on "
         f"{pst(andel, 0)} of the quantity and leaves the rest unhedged. On the delivery day the spot price is {val} {P(S1)}.</p>"
         f"<p>Which average price per {en} does the firm get, including the result on the futures?</p>")
    kand = [
        ((1 - andel) * F0 + andel * S1, "The two parts have changed places. Check again which part is hedged."),
        (F0, "This is the price for the hedged part alone."),
        (S1, "This is the price for the unhedged part alone."),
        (S1 - andel * (F0 - S1), "The futures result has the wrong sign. The firm sold futures."),
    ]
    kort = (f"<p><b>{val} {tall(X, 2)}.</b> The hedged part gets {P(F0)} and the rest gets {P(S1)}: {_et(andel)} × {P(F0)} + {_et(1 - andel)} × "
            f"{P(S1)}.</p>")
    full = (f"<p><b>Step 1: the hedged part.</b> The futures end at the spot price on the delivery day. Spot sale and futures together give {P(F0)} for "
            f"this part.</p>"
            f"<p><b>Step 2: the unhedged part.</b> It is sold at {P(S1)}.</p>"
            f"<p><b>Step 3: the average.</b> {_et(andel)} × {P(F0)} + {_et(1 - andel)} × {P(S1)} = <b>{val} {tall(X, 2)}</b>.</p>"
            f"<p><b>Check with the futures result:</b> everything is sold at {P(S1)}. The futures give {_et(andel)} × ({P(F0)} − {P(S1)}) = "
            f"{tall(andel * (F0 - S1), 2)} per {en} on average. The sum is {tall(X, 2)}.</p>"
            f"<p><b>What it means.</b> The firm keeps {pst(1 - andel, 0)} of the price risk. It chooses the size of the hedge itself.</p>"
            "<p><b>Remember:</b> weigh the locked price and the market price with their shares.</p>")
    alt = [R(f"{val} {tall(X, 2)}", X)] + [F(f"{val} {tall(v, 2)}", t, v) for v, t in _velg(r, X, kand, fast=1)]
    return sporsmal(q, alt, kort, full, tall=tallsvar(enhet=val, rel=0.002))


# ---------------------------------------------------------------------------
# forward-future · Forward mot future mot opsjon
# ---------------------------------------------------------------------------
H_FUTURE = hjelp3(
    "Forwards, futures and options all fix a price for later. You decide who is bound, when money moves and who carries the credit risk.",
    "A forward is a private agreement and binds both sides. All money moves at delivery. A future is a standard contract on an exchange and is "
    "settled every day. An option gives its owner a right and costs a premium.",
    "<p><b>Step 1: who is bound?</b> Ask what each side must do at the end if the price has moved against it.</p>"
    "<p><b>Step 2: when does money move?</b> Today, every day or only at delivery.</p>"
    "<p><b>Step 3: who can fail to pay?</b> Look for a clearing house and a margin account.</p>"
    "<p><b>Step 4: is the contract standard or made to measure?</b> Think of the amount and the date.</p>")

statisk("forward-future-s01", tema="forward", type="begrep", hjelp=H_FUTURE,
        q="<p>A buyer can lock in the price of oil for next June with a forward or with a future. What is different for the buyer between now and "
          "June?</p>",
        alternativer=[
            R("Gains and losses on the future are paid in cash every day"),
            F("The future can be dropped if the price of oil falls below it", "That describes an option. The buyer of a future is bound just as "
              "much as the buyer of a forward."),
            F("The buyer of the future pays the full price of the oil at once", "The buyer only puts up a margin. It is a security deposit and not a "
              "payment for the oil."),
            F("Only the forward protects the buyer against a higher oil price", "Both contracts gain when the oil price rises. Both therefore "
              "protect the buyer."),
        ],
        kort="<p><b>Daily settlement.</b> A future is settled every day through a margin account. A forward moves no money before delivery. The "
             "protection is the same.</p>",
        full="<p><b>What they share.</b> Both fix the price today for delivery later. Both sides are bound. Nobody pays for entering.</p>"
             "<p><b>What differs.</b></p>"
             + _tabell(["", "Forward", "Future"], [("Where", "Between two parties", "On an exchange"), ("Terms", "Made to measure", "Standard"),
                                                   ("Money moves", "At delivery", "Every day"), ("Credit risk", "On the other side", "Clearing house")])
             + "<p><b>Example.</b> The futures price falls from 80 to 78 on the first day. The buyer pays 2 per barrel that evening. The buyer of a "
               "forward has lost just as much in value but pays nothing yet.</p>"
               "<p><b>Remember:</b> same bet on the price, different timing of the payments.</p>")

statisk("forward-future-s02", tema="forward", type="begrep", hjelp=H_FUTURE,
        q="<p>A firm must pay 3.7 million Swiss francs on 14 May next year. It wants to lock in the exact cost in kroner. Why does it choose a "
          "forward from its bank and not futures?</p>",
        alternativer=[
            R("The bank can match the exact amount and date, while futures are standard"),
            F("The forward is safer because the bank can never go bankrupt", "The credit risk is in fact larger in a forward. No clearing house stands "
              "between the two sides."),
            F("The forward lets the firm wait and choose the better rate later", "A forward binds the firm to the agreed rate. Choosing later is what an "
              "option offers."),
            F("The forward has a lower price since the firm pays no premium", "A future costs no premium either. The two contracts have practically the "
              "same price."),
        ],
        kort="<p><b>A forward is made to measure.</b> Futures come in fixed sizes with fixed delivery dates. They would leave a small part of the bill "
             "unprotected.</p>",
        full="<p><b>The problem with futures.</b> A futures contract covers a fixed amount and is delivered on a few fixed dates a year. The firm would have to "
             "round the amount and close the hedge on another day than the delivery day.</p>"
             "<p><b>What the forward does.</b> The bank agrees on exactly 3.7 million francs on exactly 14 May. The cost in kroner is then known to the last "
             "krone.</p>"
             "<p><b>The price for this.</b> The firm must trust that the bank delivers. The bank must trust the firm. In a futures market the clearing house "
             "takes that risk and protects itself with margins.</p>"
             "<p><b>Another drawback:</b> a forward is hard to sell to others. A future can be closed any day on the exchange.</p>"
             "<p><b>Remember:</b> forward for a perfect fit, future for low credit risk and easy trading.</p>")

statisk("forward-future-s03", tema="forward", type="begrep", hjelp=H_FUTURE,
        q="<p>Anna buys a share forward at NOK 200. Bjørn buys a European call on the same share with a strike price of NOK 200. At the end the share costs "
          "NOK 150. What must they do?</p>",
        alternativer=[
            R("Anna must pay NOK 200 and Bjørn can let his contract lapse"),
            F("Both can walk away since the share is cheaper in the market", "Only one of the two contracts contains a choice. The other is a "
              "binding agreement."),
            F("Both must pay NOK 200 because they agreed on the price", "That holds for one of them. The other paid a premium to avoid exactly this "
              "duty."),
            F("Bjørn must pay NOK 200 and Anna loses only what she paid at the start", "Anna paid nothing at the start. Ask why one of them had to pay a "
              "premium."),
        ],
        kort="<p><b>A forward is an obligation and an option is a right.</b> Anna loses 50 on the share. Bjørn loses only the premium he paid.</p>",
        full="<p><b>Anna.</b> She has promised to buy at 200. The share is worth 150. She must go through with it and loses 200 − 150 = 50.</p>"
             "<p><b>Bjørn.</b> He has the right to buy at 200. Nobody uses such a right when the share costs 150. The option expires and he loses only the "
             "premium.</p>"
             "<p><b>If the share ends at 260 instead.</b> Both gain 60 at the end. Bjørn must deduct his premium. Anna has nothing to deduct.</p>"
             "<p><b>Why the prices differ.</b> The call has only a good side at the end, so it must cost something. The forward has a good and a bad side, which "
             "are worth the same today. Therefore it is free.</p>"
             "<p><b>Remember:</b> at delivery the forward pays the share price minus 200, also when that is negative.</p>")

statisk("forward-future-s04", tema="forward", type="begrep", hjelp=H_FUTURE,
        q="<p>An oil producer has sold futures to protect next year's income. In the first month the futures price rises sharply. The producer sells "
          "its oil only in a year. What is the problem right now?</p>",
        alternativer=[
            R("It must pay margin calls now but gets the higher oil income later"),
            F("The hedge has failed, since the futures lose money when oil rises", "The futures lose, but the oil in the ground gains as much. The hedge "
              "does what it should."),
            F("It has to deliver the oil at once, since the exchange demands it", "Delivery takes place on the delivery date. Before that, only money moves on "
              "the margin account."),
            F("It must buy back the futures, since a loss closes the contract", "The contract stays open as long as the margin account is filled up."),
        ],
        kort="<p><b>A liquidity problem.</b> The loss on the futures is paid in cash every day. The gain on the oil comes only when it is sold.</p>",
        full="<p><b>Over the whole year the hedge works.</b> A higher oil price gives a loss on the futures and a higher income from the oil. The two cancel.</p>"
             "<p><b>But the timing differs.</b> The futures are settled every day. Say the price rises by USD 10 and the producer has sold 100 000 barrels. It "
             "must pay in USD 1 million this month. The oil income is a year away.</p>"
             "<p><b>What can happen.</b> A firm without cash or credit may have to close its futures at a bad time. Then the hedge is gone.</p>"
             "<p><b>With a forward</b> the same loss would come at delivery, on the same day as the income. The price of that comfort is credit risk.</p>"
             "<p><b>Remember:</b> daily settlement changes when you pay and not how much.</p>")

statisk("forward-future-s05", tema="forward", type="begrep", hjelp=H_FUTURE,
        q="<p>You sell 10 000 shares forward at NOK 80 and do not own any. What are the largest possible gain and the largest possible loss at "
          "delivery?</p>",
        alternativer=[
            R("The gain is at most NOK 800 000 and the loss has no limit"),
            F("The gain has no limit and the loss is at most NOK 800 000", "This is the position of the buyer. You are the seller."),
            F("Both the gain and the loss are at most NOK 800 000", "One side is limited because a share price cannot fall below zero. Ask if there "
              "is a limit upwards."),
            F("The gain is at most NOK 800 000 and the loss is zero", "You cannot walk away when the price rises. A forward is not an option."),
        ],
        kort="<p><b>The seller gets 80 minus the share price.</b> The best case is a share price of zero. There is no worst case, because the price can rise "
             "without limit.</p>",
        full="<p><b>What you get at the end.</b> You buy the share in the market at S<sub>T</sub> and deliver it for 80. Per share that is 80 − S<sub>T</sub>.</p>"
             "<p><b>Best case.</b> The share is worthless: 80 − 0 = 80 per share, or 10 000 × 80 = NOK 800 000.</p>"
             "<p><b>Worst case.</b> The share can cost 200, 500 or more. At 200 you lose 120 per share. No price is the highest possible one, so the loss has no "
             "limit.</p>"
             "<p><b>If you owned the shares</b> it would look different. Then you would deliver your own shares and be sure of 80 whatever happens.</p>"
             "<p><b>The buyer is the mirror image:</b> a loss of at most NOK 800 000 and a gain without limit.</p>"
             "<p><b>Remember:</b> short forward = agreed price minus the price at delivery.</p>")


# ---------------------------------------------------------------------------
# forward-nullverdi · Gratis å inngå og ingen prognose
# ---------------------------------------------------------------------------
H_NULL = hjelp3(
    "The forward price is not somebody's opinion about the future. You explain where it comes from and what the contract is worth.",
    "The forward price is what it costs to get the asset today and hold it until delivery. It follows from the price today, interest and income. At "
    "that price the contract is worth zero. Expectations matter only through today's price.",
    "<p><b>Step 1: what goes into the formula?</b> List the ingredients. Look for expectations among them.</p>"
    "<p><b>Step 2: has any ingredient changed?</b> Only then does the forward price change.</p>"
    "<p><b>Step 3: an existing contract.</b> Its price is fixed. Compare it with the price of a new contract to see who gains.</p>"
    "<p><b>Step 4: what if the market disagreed?</b> Think of the arbitrage somebody could make.</p>")

statisk("forward-nullverdi-s01", tema="forward", type="begrep", hjelp=H_NULL,
        q="<p>An option costs money on the day you buy it. A forward costs nothing on the day you sign it. Why?</p>",
        alternativer=[
            R("The agreed price is set so that both sides are equally well off"),
            F("Both sides expect that the price will not change until delivery", "Nobody has to expect that. The price can move a lot and the contract is "
              "still free today."),
            F("The buyer pays the premium at delivery, when the asset arrives", "There is no hidden premium. The buyer pays the agreed price and nothing "
              "else."),
            F("A forward carries no risk, so there is nothing to pay for", "The contract can give a large gain or a large loss. It is free although it is "
              "risky."),
        ],
        kort="<p><b>The forward price does the job.</b> What you receive at delivery is worth just as much today as what you pay. So the contract is worth "
             "zero.</p>",
        full="<p><b>Two values that meet.</b> At delivery you receive the asset. That is worth S<sub>0</sub> today when the asset pays no income. In return "
             "you pay F<sub>0</sub>. That is worth F<sub>0</sub>/(1 + r<sub>f</sub>)<sup>T</sup> today.</p>"
             "<p><b>Only one price makes them equal:</b> F<sub>0</sub> = S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup>.</p>"
             "<p><b>Example.</b> A share costs 100 and the risk-free rate is 4%. With a one-year forward price of 104, you receive something worth 100 and pay "
             "something worth 104/1.04 = 100. The contract is worth zero.</p>"
             "<p><b>What if the agreed price were 102?</b> Then the contract would be worth 100 − 102/1.04 = 1.923 to the buyer. The seller would demand that "
             "amount today.</p>"
             "<p><b>Why an option is different.</b> Its owner can only gain at the end, so it must have a price.</p>"
             "<p><b>Remember:</b> the forward price is chosen so that the value is zero.</p>")

statisk("forward-nullverdi-s02", tema="forward", type="begrep", hjelp=H_NULL,
        q="<p>A share costs NOK 100 and pays no dividends. Investors expect it to return 9% next year. The risk-free rate is 4%. Is the one-year forward "
          "price the price that investors expect?</p>",
        alternativer=[
            R("No, it is lower, since it leaves out the risk premium"),
            F("Yes, otherwise investors would trade until the two were equal", "Trading makes the forward price fit today's price and the interest rate. The "
              "expected price does not enter that trade."),
            F("No, it is higher, since the buyer gets the share without paying", "Paying later does raise the forward price, but only by the interest. Compare "
              "that with the expected return."),
            F("Yes, because a contract worth zero must be a fair forecast", "Zero value means that nobody can earn without risk. It does not mean that the "
              "expected gain is zero."),
        ],
        kort="<p><b>The forward price is 104. The expected price is 109.</b> The buyer of the forward carries the risk of the share and earns the risk premium for "
             "that.</p>",
        full="<p><b>Step 1: the forward price.</b> 100 × 1.04 = 104. Anybody can borrow 100, buy the share and deliver it, so no other price is possible.</p>"
             "<p><b>Step 2: the expected price.</b> 100 × 1.09 = 109.</p>"
             "<p><b>Step 3: the gap of 5.</b> The buyer of the forward expects to pay 104 for something worth 109. That is no gift. It is the reward for "
             "carrying the risk of the share for a year.</p>"
             "<p><b>Compare with buying the share with a loan.</b> It has the same risk and the same expected gain: 109 − 104 = 5. The two must be alike, because they give "
             "the same share for the same payment.</p>"
             "<p><b>When are the two equal?</b> When the asset has no risk premium, that is when its expected return equals the risk-free rate.</p>"
             "<p><b>Remember:</b> the forward price grows with the risk-free rate and the expected price with the expected return.</p>")

statisk("forward-nullverdi-s03", tema="forward", type="begrep", hjelp=H_NULL,
        q="<p>Analysts suddenly expect a much higher share price in one year. The share price today and the risk-free rate do not move. The share pays no "
          "dividends. What happens to the fair one-year forward price?</p>",
        alternativer=[
            R("Nothing, since none of its ingredients has changed"),
            F("It rises to the new share price that analysts expect", "A seller can still buy the share today and deliver it in a year at the same cost as "
              "before."),
            F("It rises, but only by the part that is discounted to today", "No part of the forecast enters. The cost of buying today and waiting is the "
              "same as before."),
            F("It falls, since the buyer now demands a higher return", "The buyer has no say here. A lower forward price would let others earn without "
              "risk."),
        ],
        kort="<p><b>Nothing happens.</b> The forward price is today's price plus interest. Neither has moved.</p>",
        full="<p><b>What decides the forward price.</b> F<sub>0</sub> = S<sub>0</sub>(1 + r<sub>f</sub>)<sup>T</sup>. The ingredients are the price today, the "
             "risk-free rate and the time.</p>"
             "<p><b>Test it with a trade.</b> Say the share costs 100 and the rate is 4%. Buy the share with a loan and you can deliver it for 104 in a year. If "
             "somebody pays 110 forward because of the good forecast, you sell forward and earn 6 for certain. Many will do that until the price is back at "
             "104.</p>"
             "<p><b>What usually happens in practice.</b> Better forecasts make investors buy the share, so the price rises today. Then the forward price rises "
             "too, but only because of today's price.</p>"
             "<p><b>What has changed here?</b> The share price stood still, so the expected return on the share has gone up. The risk or the caution of investors "
             "must have increased as well.</p>"
             "<p><b>Remember:</b> expectations work through today's price and never directly.</p>")

statisk("forward-nullverdi-s04", tema="forward", type="begrep", hjelp=H_NULL,
        q="<p>The interest rate is 4.5% in Norway and 2.5% in the euro area. The one-year forward rate has more kroner per euro than today's rate. A newspaper "
          "writes: “The market expects a weaker krone.” What do you say?</p>",
        alternativer=[
            R("Wrong, the forward rate only reflects the gap between the two interest rates"),
            F("Right, a forward rate above today's rate is a forecast", "Try to earn on a forward rate without a premium. You find an arbitrage and not a "
              "disagreement about the future."),
            F("Wrong, a higher interest rate makes the krone stronger", "The forward rate does not say anything about that either. Look at what "
              "forces it to its level."),
            F("Right, since Norway pays a higher rate to cover the fall", "That is a theory about why rates differ. The forward rate would be the same "
              "if nobody believed in it."),
        ],
        kort="<p><b>It is arbitrage and not a forecast.</b> Whoever keeps euros loses interest compared with kroner. The forward rate must pay for exactly that "
             "loss.</p>",
        full="<p><b>Two safe ways to have kroner in a year.</b> Keep kroner at 4.5%. Or buy euros, earn 2.5% and sell them forward today. Both are free of risk, so "
             "they must give the same.</p>"
             "<p><b>What that means.</b> The euro deposit earns 2 percentage points less. The euros must therefore be sold forward at a price that is about 2% "
             "higher than today.</p>"
             "<p><b>With numbers.</b> At 11.50 today the forward rate is 11.50 × 1.045/1.025 = 11.724. This holds whether people expect a stronger or a weaker "
             "krone.</p>"
             "<p><b>What if the forward rate were 11.50?</b> Then you would borrow euros, change them into kroner, earn 4.5% and buy the euros back forward. That is a "
             "certain profit.</p>"
             "<p><b>Remember:</b> the currency with the higher interest rate is cheaper forward. That follows from the rates alone.</p>")

statisk("forward-nullverdi-s05", tema="forward", type="begrep", hjelp=H_NULL,
        q="<p>You bought a share forward yesterday at the fair price. Today the risk-free rate falls for all maturities. The share price does not move and the "
          "share pays no dividends. What happens to your contract?</p>",
        alternativer=[
            R("It gets a negative value, because new contracts are cheaper"),
            F("Nothing, because the forward price in it was agreed yesterday", "The price in the contract is fixed. What the contract is worth is another "
              "question."),
            F("It gets a positive value, because a lower rate helps a buyer", "You have a fixed amount to pay in the future. Ask what a lower rate does to the "
              "value of that amount today."),
            F("Nothing, because only the share price can change its value", "The value also depends on what your later payment is worth today."),
        ],
        kort="<p><b>You are locked in at yesterday's price.</b> The amount you must pay later is worth more today when rates fall. What you receive is worth the "
             "same.</p>",
        full="<p><b>What you receive.</b> A share at delivery. It is worth today's share price, which has not moved.</p>"
             "<p><b>What you pay.</b> The agreed price at delivery. A fixed later payment is worth more today when the interest rate is lower.</p>"
             "<p><b>Together:</b> the contract started at zero and is now negative for you. The seller has gained the same amount.</p>"
             "<p><b>With numbers.</b> The share costs 100 and the rate was 5%. You agreed on 105 in one year. Now the rate is 3%. Your payment is worth 105/1.03 = "
             "101.942 today. The contract is worth 100 − 101.942 = −1.942.</p>"
             "<p><b>Check with new contracts:</b> the fair price is now 100 × 1.03 = 103. You are bound to 105. The gap of 2 at delivery is worth 2/1.03 = 1.942 "
             "today.</p>"
             "<p><b>Remember:</b> the buyer of a forward gains when the share price rises and when interest rates rise.</p>")


# ---------------------------------------------------------------------------
# forward-spekulasjon · Sikring eller veddemål
# ---------------------------------------------------------------------------
H_VEDDE = hjelp3(
    "The same forward can remove risk for one party and create risk for another. You decide which it is.",
    "Look at what the party already has. A contract that gains when the business loses is a hedge. A contract without anything to protect is a bet. "
    "Hedging removes risk and does not promise the best outcome.",
    "<p><b>Step 1: the business without the contract.</b> Does it gain or lose when the price or the currency rises?</p>"
    "<p><b>Step 2: the contract alone.</b> A buyer gains when the price rises and a seller gains when it falls.</p>"
    "<p><b>Step 3: put them together.</b> Do they pull in opposite directions? Then the risk falls.</p>"
    "<p><b>Step 4: compare the amounts.</b> A contract that is larger than the business turns the risk around.</p>")

statisk("forward-spekulasjon-s01", tema="forward", type="begrep", hjelp=H_VEDDE,
        q="<p>A shipyard will receive euros in a year and sold them forward at 11.60 NOK. When the money arrives, a euro costs 12.40. The chairman says that the "
          "hedge was a mistake. What is the best answer?</p>",
        alternativer=[
            R("The hedge did its job, because the income was certain all year"),
            F("The chairman is right: the yard lost 0.80 NOK on every euro", "The yard got what it had planned with. The 0.80 is a gain that nobody could count "
              "on beforehand."),
            F("The yard should have dropped the contract when the euro rose", "A forward cannot be dropped. Only an option gives such a choice, for a "
              "premium."),
            F("The chairman is right: a firm should hedge only when prices fall", "Nobody knows in advance which way the euro will move. A hedge must be chosen "
              "before that."),
        ],
        kort="<p><b>Judge a hedge by the risk it removed.</b> The yard knew its income from the first day. A better exchange rate afterwards does not make that "
             "wrong.</p>",
        full="<p><b>What the yard wanted.</b> It has costs in kroner and income in euros. A weak euro could have made the whole contract a loss. The forward removed "
             "this danger.</p>"
             "<p><b>What it gave up.</b> The chance of a better rate. That is the price of certainty, since the forward itself is free.</p>"
             "<p><b>Two outcomes per euro:</b></p>"
             + _tabell(["Euro in one year", "Without hedge", "Forward result", "With hedge"],
                       [("12.40", "12.40", "−0.80", "11.60"), ("10.80", "10.80", "+0.80", "11.60")])
             + "<p><b>What the table shows.</b> The last column is the same in both cases. The yard would have been grateful at 10.80. The decision was the same.</p>"
               "<p><b>If the yard wants both</b> protection and the chance of a gain, it can buy a put on euros. That costs a premium.</p>"
               "<p><b>Remember:</b> hedging means removing risk and not guaranteeing the best outcome.</p>")

statisk("forward-spekulasjon-s02", tema="forward", type="begrep", hjelp=H_VEDDE,
        q="<p>A Norwegian importer has ordered machines and must pay in dollars in six months. All its income is in kroner. Which forward contract reduces its "
          "risk?</p>",
        alternativer=[
            R("Buy dollars forward for the amount of the bill"),
            F("Sell dollars forward for the amount of the bill", "The importer already loses when the dollar rises. This contract loses in the same case, so the "
              "risk doubles."),
            F("Buy dollars forward for twice the bill, to be safe", "Half of this contract protects nothing. It is a bet on a stronger dollar."),
            F("None, since a forward always adds risk to a business", "A forward alone is risky. Together with a bill that pulls the other way, it is "
              "not."),
        ],
        kort="<p><b>The importer needs dollars, so it buys dollars forward.</b> The bill in kroner is then known today.</p>",
        full="<p><b>Step 1: the business alone.</b> The importer must buy dollars in six months. If the dollar becomes more expensive, the machines cost more kroner.</p>"
             "<p><b>Step 2: the contract that pulls the other way.</b> A buyer of dollars forward gains when the dollar rises. The gain pays for the more expensive "
             "machines.</p>"
             "<p><b>Step 3: the amount.</b> The two must be equally large. Then they cancel, whatever the dollar does.</p>"
             "<p><b>Example.</b> The bill is USD 1 million and the forward rate is 10.20. The importer pays NOK 10 200 000 in every case. If the dollar rises to 11, it "
             "saves 800 000. If the dollar falls to 9.40, it pays 800 000 more than needed.</p>"
             "<p><b>An exporter does the opposite.</b> It receives dollars and sells them forward.</p>"
             "<p><b>Remember:</b> buy forward what you must pay with and sell forward what you will receive.</p>")

statisk("forward-spekulasjon-s03", tema="forward", type="begrep", hjelp=H_VEDDE,
        q="<p>A bank signs two identical forwards today. In both, the customer sells euros for delivery in one year. One customer is a fish exporter paid in euros. "
          "The other is a fund with no euros. What is right?</p>",
        alternativer=[
            R("The contract lowers the exporter's risk and raises the fund's"),
            F("The contract lowers the risk of both, since the rate is fixed", "A fixed rate helps only somebody who has euros to sell. The fund must first buy them "
              "at an unknown price."),
            F("The contract is a bet for both, since its result is uncertain", "The result of the contract alone is uncertain. The exporter has an income that pulls the "
              "other way."),
            F("The fund takes less risk, since it can drop the contract", "Neither can drop it. A forward binds both sides."),
        ],
        kort="<p><b>The same contract is a hedge for one and a bet for the other.</b> What counts is what the customer already has.</p>",
        full="<p><b>The contract alone.</b> The seller of euros gains when the euro falls and loses when it rises. This is the same for both customers.</p>"
             "<p><b>The exporter.</b> Its income in kroner falls when the euro falls. The contract gains in exactly that case. Together the amount in kroner is "
             "certain.</p>"
             "<p><b>The fund.</b> It has nothing that pulls the other way. If the euro rises, it must buy expensive euros and deliver them at the low agreed rate. It bets "
             "on a weaker euro.</p>"
             "<p><b>How to tell on the exam.</b> Write down the result without the contract, the result of the contract and the sum, for a high and a low rate. If the "
             "sum is the same in both cases, it is a hedge.</p>"
             "<p><b>Remember:</b> ask what the party would have had without the contract.</p>")

statisk("forward-spekulasjon-s04", tema="forward", type="begrep", hjelp=H_VEDDE,
        q="<p>An exporter will receive 4 million euros in a year. It has sold 8 million euros forward. What happens to its total income in kroner if the euro "
          "becomes more expensive?</p>",
        alternativer=[
            R("It falls, because the contract is larger than the income"),
            F("It rises, because the exporter is paid in a stronger currency", "The payment does become worth more. But the contract loses on twice as many euros."),
            F("It stays the same, because the income is hedged forward", "It would stay the same if the two amounts were equal. Here one is twice as large as the "
              "other."),
            F("It rises, because a larger hedge gives more protection", "Protection is complete when the amounts are equal. Beyond that a new risk begins."),
        ],
        kort="<p><b>The exporter has gone too far.</b> Half of the contract protects the income. The other half is a bet on a weaker euro, so a stronger euro "
             "hurts.</p>",
        full="<p><b>Split the contract in two.</b></p>"
             "<p><b>The first 4 million</b> are delivered with the euros from the customer. This part is a perfect hedge and gives a fixed amount in kroner.</p>"
             "<p><b>The other 4 million</b> the exporter does not have. It must buy them in the market and deliver them at the agreed rate. If the euro has become more "
             "expensive, it loses on every one of them.</p>"
             "<p><b>With numbers.</b> The forward rate is 11.50 and the euro ends at 12. The contract brings in 8 × 11.50 = 92 million kroner. The missing euros cost 4 × 12 = "
             "48 million. The exporter is left with 44 million. A full hedge of 4 million euros would have given 46 million.</p>"
             "<p><b>Without any contract</b> it would have gained from a stronger euro. Now it loses. The risk has changed direction.</p>"
             "<p><b>Remember:</b> hedge the amount you have and no more.</p>")
