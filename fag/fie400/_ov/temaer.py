# -*- coding: utf-8 -*-
"""Temaene og delene for Eksamensoppgaver (/ov) i FIE400.

   Temaene er de samme som i Flyt (fag/fie400/_trening/temaer.py), med samme id-er.
   `del` er pakken og styrer fokusknappene. `kjerne` er kjernepensumdelen løsningen
   kan lenke til.

   BARE_OV: øvingen her er hele eksamensoppgaver. Oppgavetypene med nye tall ligger i
   Flyt og Kjerneoppgaver, så de tas ikke med her (motoren: js/bundle-ov.js).

   EKSAMEN er None til datoen for våren 2027 er kjent. Da gjelder vanlige intervaller.
   Sett den til "2027-MM-DD" når den kommer, så går ingen repetisjon forbi eksamen.

   id-ene er lagringsnøkler. De må aldri endres.
"""
SPRAK = "en"
EKSAMEN = None
BARE_OV = True

DELER = [
    {"del": 1, "navn": "Porteføljer, CAPM og APT", "kort": "Porteføljer"},
    {"del": 2, "navn": "Renter og obligasjoner", "kort": "Renter"},
    {"del": 3, "navn": "Aksjer", "kort": "Aksjer"},
    {"del": 4, "navn": "Derivater", "kort": "Derivater"},
]

TEMAER = [
    {"id": "nytte", "navn": "Utility and capital allocation", "kort": "Utility", "vekt": 5, "del": 1, "kjerne": "kj1"},
    {"id": "marko", "navn": "Optimal risky portfolios", "kort": "Portfolios", "vekt": 5, "del": 1, "kjerne": "kj2"},
    {"id": "sim", "navn": "The single-index model", "kort": "Index model", "vekt": 3, "del": 1, "kjerne": "kj3"},
    {"id": "capm", "navn": "CAPM and the security market line", "kort": "CAPM", "vekt": 3, "del": 1, "kjerne": "kj4"},
    {"id": "apt", "navn": "APT, factor models and arbitrage", "kort": "APT", "vekt": 3, "del": 1, "kjerne": "kj5"},
    {"id": "emh", "navn": "Market efficiency and performance", "kort": "Efficiency", "vekt": 1, "del": 1, "kjerne": "kj6"},
    {"id": "oblig", "navn": "Bills, bonds and yields", "kort": "Bonds", "vekt": 3, "del": 2, "kjerne": "kj7"},
    {"id": "kurve", "navn": "Yield curve and forward rates", "kort": "Yield curve", "vekt": 2, "del": 2, "kjerne": "kj8"},
    {"id": "durasjon", "navn": "Duration, convexity and immunisation", "kort": "Duration", "vekt": 5, "del": 2, "kjerne": "kj9"},
    {"id": "aksje", "navn": "Equity valuation", "kort": "Equity", "vekt": 4, "del": 3, "kjerne": "kj10"},
    {"id": "opsjon", "navn": "Option payoffs, strategies and parity", "kort": "Options", "vekt": 5, "del": 4, "kjerne": "kj11"},
    {"id": "tre", "navn": "Binomial trees, exotic options and Black-Scholes", "kort": "Trees", "vekt": 5, "del": 4, "kjerne": "kj12"},
    {"id": "forward", "navn": "Forwards, futures and currency", "kort": "Forwards", "vekt": 2, "del": 4, "kjerne": "kj13"},
]
