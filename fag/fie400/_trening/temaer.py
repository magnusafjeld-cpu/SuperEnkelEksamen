# -*- coding: utf-8 -*-
"""Temaene i Flyt og Kjerneoppgaver for FIE400 Investments (våren 2027).

   Temaene følger oppgavetypene på eksamen, ikke forelesningene. `vekt` er eksamensvekten
   1–5 og styrer hvor ofte Flyt trekker temaet. `kjerne` er delen i kjernepensum og `kap`
   podkastkapitlet. id-ene er lagringsnøkler og må aldri endres.

   Hver oppgavetype er én familie, eller en gruppe statiske spørsmål som heter
   <tema>-<navn>-s01, -s02 … Familien er også delemnet i «Hva mangler jeg?», så
   du ser nøyaktig hvilken oppgavetype som svikter og kan øve på bare den.

   Modulene sier selv hva som er kjerne (og derfor er med i Kjerneoppgaver) og hva som
   har tyngst eksamensvekt:
     KJERNE = {"capm-krav", …}   oppgavetyper som kommer på nesten hver eksamen
     TOPP   = {"capm-krav"}      de aller tyngste blant dem (høyst to eller tre per tema)
     NAVN   = {"capm-beta": "What beta measures"}   navn på grupper av statiske spørsmål
   De leses herfra uten å kjøre modulen (ast), så rekkefølgen modulene lastes i er likegyldig.
"""
import ast as _ast, glob as _glob, os as _os, re as _re

SPRAK = "en"
POENG = {"rett": 1, "feil": 0, "blank": 0}   # åpne regneoppgaver, ingen minuspoeng
REGN_SELV = True

TEMAER = [
    dict(id="nytte", navn="Utility and capital allocation", kort="Utility", vekt=5, kap=[1], kjerne="kj1", mal=100,
         beskrivelse="Mean-variance utility, the CAL, the optimal share in the risky portfolio and the complete portfolio."),
    dict(id="marko", navn="Optimal risky portfolios", kort="Portfolios", vekt=5, kap=[2], kjerne="kj2", mal=100,
         beskrivelse="Two and more risky assets: minimum variance, maximum Sharpe ratio and maximum utility."),
    dict(id="sim", navn="The single-index model", kort="Index model", vekt=3, kap=[3], kjerne="kj3", mal=90,
         beskrivelse="Excess-return regressions, risk decomposition, covariances and the optimal active portfolio."),
    dict(id="capm", navn="CAPM and the security market line", kort="CAPM", vekt=3, kap=[4], kjerne="kj4", mal=100,
         beskrivelse="Beta, required return, alpha, the SML and the CML, mispricing and portfolio betas."),
    dict(id="apt", navn="APT, factor models and arbitrage", kort="APT", vekt=3, kap=[5], kjerne="kj5", mal=90,
         beskrivelse="Factor surprises, the multifactor SML, factor risk premiums and building the arbitrage portfolio."),
    dict(id="emh", navn="Market efficiency and performance", kort="Efficiency", vekt=1, kap=[6], kjerne="kj6", mal=60,
         beskrivelse="The forms of market efficiency, event studies, regressions and performance measures."),
    dict(id="oblig", navn="Bills, bonds and yields", kort="Bonds", vekt=3, kap=[7], kjerne="kj7", mal=100,
         beskrivelse="Pricing bills and bonds, yield to maturity, clean and dirty prices, bootstrapping zeros and replication arbitrage."),
    dict(id="kurve", navn="Yield curve and forward rates", kort="Yield curve", vekt=2, kap=[8], kjerne="kj8", mal=90,
         beskrivelse="Reading the yield curve, forward rates, locking in a future loan and holding-period returns."),
    dict(id="durasjon", navn="Duration, convexity and immunisation", kort="Duration", vekt=5, kap=[9], kjerne="kj9", mal=100,
         beskrivelse="Macaulay and modified duration, convexity, price changes and immunising a liability."),
    dict(id="aksje", navn="Equity valuation", kort="Equity", vekt=4, kap=[10], kjerne="kj10", mal=130,
         beskrivelse="Gordon growth, two-stage growth, ROE and plowback, growth opportunities, projects and P/B."),
    dict(id="opsjon", navn="Option payoffs, strategies and parity", kort="Options", vekt=5, kap=[11], kjerne="kj11", mal=110,
         beskrivelse="Payoff and profit, strategies, put-call parity, bounds and arbitrage."),
    dict(id="tre", navn="Binomial trees, exotic options and Black-Scholes", kort="Trees", vekt=5, kap=[12], kjerne="kj12", mal=120,
         beskrivelse="Replication, risk-neutral pricing, two periods, American and exotic options and Black-Scholes."),
    dict(id="forward", navn="Forwards, futures and currency", kort="Forwards", vekt=2, kap=[13], kjerne="kj13", mal=80,
         beskrivelse="Forward prices, the value of a forward, covered interest parity, futures and hedging."),
]

PAKKER = [("pf", "Porteføljer", ["nytte", "marko", "sim"]),
          ("lik", "Likevekt", ["capm", "apt", "emh"]),
          ("rente", "Renter", ["oblig", "kurve", "durasjon"]),
          ("aks", "Aksjer", ["aksje"]),
          ("der", "Derivater", ["opsjon", "tre", "forward"])]
# skjulType: navnet på oppgavetypen røper metoden, så Flyt viser det først etter svaret.
# delErType: hvert «delemne» er én oppgavetype, så appen kaller det det.
# temavekt: de tilfeldige oppgavene trekkes også etter temaets eksamensvekt.
# Vektene følger poengene på våreksamenene 2023 til 2026: tre 15, durasjon 15, opsjoner og paritet 14,
# nytte 12, marko 11, aksje 11, sim 6, oblig 5, capm 5, apt 5, forward 1, kurve 0, emh 0.
FLYT = dict(pakker=[dict(id=i, navn=n, temaer=t) for i, n, t in PAKKER], deler={}, skjulType=True, temavekt=True, delErType=True)

# ---------- det modulene selv sier ----------
_KJERNE, _TOPP, _NAVN = set(), set(), {}
for _f in sorted(_glob.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "*.py"))):
    if _os.path.basename(_f).startswith("_") or _os.path.basename(_f) == "temaer.py":
        continue
    for _n in _ast.parse(open(_f, encoding="utf-8").read()).body:
        if isinstance(_n, _ast.Assign) and len(_n.targets) == 1 and getattr(_n.targets[0], "id", "") in ("KJERNE", "TOPP", "NAVN"):
            _v = _ast.literal_eval(_n.value)
            {"KJERNE": _KJERNE, "TOPP": _TOPP, "NAVN": _NAVN}[_n.targets[0].id].update(_v)


def _type(sp):
    return sp.get("fam") or _re.sub(r"-s\d+$", "", sp["id"])


def STIL(sp):
    return 2


def BEGREP(sp):
    return _type(sp)


def DEL(sp):
    """Oppgavetypen er delemnet. Navnene legges i FLYT["deler"] første gang typen møtes."""
    import trening_lib as L
    t = _type(sp)
    liste = FLYT["deler"].setdefault(sp["tema"], [])
    if all(d["id"] != t for d in liste):
        fam = next((f for f in L.FAMILIER if f["id"] == t), None)
        liste.append(dict(id=t, navn=(fam or {}).get("tittel") or _NAVN.get(t) or t))
    return t


def KJERNE(sp):
    return _type(sp) in _KJERNE


def TOPP(sp):
    return _type(sp) in _TOPP
