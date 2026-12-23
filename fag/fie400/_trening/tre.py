# -*- coding: utf-8 -*-
"""FIE400 Investments, tema «tre»: binomiske trær, eksotiske opsjoner og Black-Scholes.

   Et toårs tre kommer på nesten hver våreksamen (15 poeng i snitt 2023 til 2026): først prisen
   baklengs med ulike opp og ned i hver node, så en vri på kontrakten (innløsningskurs som andel av
   høyeste kurs, betaling ved store kursfall) og spørsmålet «what is the impact of this feature?».

   Familier
     tre-delta        Δ og B i ett steg
     tre-ettsteg      opsjonsprisen i ett steg
     tre-pi           risikonøytral sannsynlighet, i én node og langs en sti
     tre-toaar        toårs tre, europeisk opsjon
     tre-node         verdien, Δ eller B i én node
     tre-toaksjer     replikere med to aksjer når det ikke finnes noen risikofri obligasjon
     tre-amerikansk   amerikansk put: innløse eller vente
     tre-maks         innløsningskurs som andel av høyeste kurs
     tre-snitt        gjennomsnittskurs som innløsningskurs eller som sluttkurs
     tre-trigger      betaling som utløses av årsavkastningen eller en grense
     tre-virkning     hva et ekstra trekk gjør med prisen
     tre-korrelert    to perfekt korrelerte aksjer
     tre-sikring      justere replikeringsporteføljen etter år 1
     tre-arbitrasje   opsjonen er feilpriset i treet
     tre-trepapirer   tre papirer i to tilstander
     tre-bs           Black-Scholes

   Konvensjoner (kursets): årlig rente, ett steg er ett år, ingen utbytter. u og d er ulike i hver
   node, så π er det også. Høyeste kurs og gjennomsnitt tar med år 0, 1 og 2. «Strictly lower than»
   teller ikke når avkastningen er nøyaktig på grensen. Kontanter i år 1 legges til verdien i noden.
   Fasiten er det uavrundede tallet. Hver node prises både med Δ og B og med π (se _N).
"""
from math import erf, exp, log

from trening_lib import *  # noqa: F401,F403

KJERNE = {"tre-toaar", "tre-node", "tre-maks", "tre-trigger", "tre-virkning", "tre-amerikansk", "tre-snitt", "tre-toaksjer", "tre-sannsynlig"}
TOPP = {"tre-toaar", "tre-maks", "tre-trigger"}
NAVN = {"tre-sannsynlig": "Why the real probabilities do not matter",
        "tre-tolkning": "What Δ and B mean",
        "tre-tidlig": "When early exercise pays",
        "tre-dyrere": "Why a change in the contract moves the price"}

AKSJE = ["Havbris", "Fjellrype", "Nordlysa", "Steinkobbe", "Vindholmen", "Grønnvika", "Kvernfoss", "Tareskog",
         "Ramslia", "Sandnebb", "Skogheim", "Lomvi", "Brattlia", "Myrull", "Havørna", "Tyrihjelm"]
BANK = ["Haugvik Bank", "Fagerdal Bank", "Solberget Markets", "Eidsøy Securities", "Rognli Bank", "Mjelde Markets"]


# ---------------------------------------------------------------- tall som tekst
def _x(x, d=3):
    """Korteste skrivemåte: 25, 0.5, 13.039. Høyst d desimaler."""
    for k in range(d + 1):
        if abs(x - rund(x, k)) < 1e-9:
            return tall(x, k)
    return tall(x, d)


def _p(x, d=3):
    """Som _x, men med parentes rundt negative tall inne i et regnestykke."""
    return f"({_x(x, d)})" if rund(x, d) < 0 else _x(x, d)


def _nok(x, d=3):
    """Minustegnet står rett foran tallet: «NOK −2.812»."""
    return "NOK" + NBSP + tall(x, d)


def _k(x, d=3):
    """Kurser og andre gitte beløp uten unødige desimaler: «NOK 125»."""
    return "NOK" + NBSP + _x(x, d)


def _pr(x):
    """Prosent uten unødige desimaler: 0.02 → «2%», 0.035 → «3.5%»."""
    return _x(x * 100, 2) + "%"


def _og(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _stem(regnet, vist, d=3):
    """Regnestykket slik det står i teksten skal gi sifrene som står i svaret."""
    if abs(rund(regnet, d) - rund(vist, d)) > 0.4 * 10 ** -d:
        raise Avvis("avrundede tall gir ikke svaret")


def _tab(hode, rader):
    """Første kolonne er tekst, resten er tall."""
    return ("<table class=\"data\"><tr>" + "".join(f"<th>{h}</th>" for h in hode) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" if i == 0 else f"<td class=\"n\">{c}</td>" for i, c in enumerate(rad)) + "</tr>"
                      for rad in rader) + "</table>")


# ---------------------------------------------------------------- noder og trær
class _N:
    """Ett steg i treet. Verdien regnes både med Δ og B og med π. De to må være like."""

    def __init__(self, S, Su, Sd, Zu, Zd, r):
        self.S, self.Su, self.Sd, self.Zu, self.Zd, self.r, self.q = S, Su, Sd, Zu, Zd, r, 1 + r
        self.D = (Zu - Zd) / (Su - Sd)
        self.B = (Zd - Sd * self.D) / self.q
        self.Z = S * self.D + self.B
        self.pi = (self.q * S - Sd) / (Su - Sd)
        if not 0.02 < self.pi < 0.98:
            raise Avvis("arbitrasje i noden")
        assert abs(self.Z - (self.pi * Zu + (1 - self.pi) * Zd) / self.q) < 1e-8, "Δ og B gir ikke det samme som π"
        assert abs((Zu - Su * self.D) / self.q - self.B) < 1e-8


class _T:
    """Toårs tre med de sju kursene."""
    NAVN = ("0", "u", "d", "uu", "ud", "du", "dd")

    def __init__(self, t):
        self.t = t
        self.S0, self.Su, self.Sd, self.Suu, self.Sud, self.Sdu, self.Sdd = t
        self.slutt = t[3:]
        self.stier = [(self.S0, self.Su, self.Suu), (self.S0, self.Su, self.Sud), (self.S0, self.Sd, self.Sdu), (self.S0, self.Sd, self.Sdd)]

    def avk1(self):
        return [self.Su / self.S0 - 1, self.Sd / self.S0 - 1]

    def avk2(self):
        return [self.Suu / self.Su - 1, self.Sud / self.Su - 1, self.Sdu / self.Sd - 1, self.Sdd / self.Sd - 1]

    def feil_år(self, c, fra=0):
        """True når «strictly lower than c» slår ut på andre stier hvis avkastningen i år 2 måles fra år 0.
           Ellers gir den vanligste feilen riktig svar. fra=2 ser bare på stiene etter et fall."""
        return ([x < c - 1e-9 for x in self.avk2()] != [s / self.S0 - 1 < c - 1e-9 for s in self.slutt] if not fra else
                [x < c - 1e-9 for x in self.avk2()[fra:]] != [s / self.S0 - 1 < c - 1e-9 for s in self.slutt[fra:]])


class _L:
    """Prisen baklengs. Z er verdien i år 2 på stiene uu, ud, du og dd. k1 er kontanter i år 1 (u, d).
       inn(S) er verdien ved innløsning i år 1 og i dag, for amerikanske opsjoner."""

    def __init__(self, T, Z, r1, r2=None, k1=(0, 0), inn=None):
        r2 = r1 if r2 is None else r2
        self.T, self.Zs, self.r1, self.r2, self.k1 = T, Z, r1, r2, k1
        self.u = _N(T.Su, T.Suu, T.Sud, Z[0], Z[1], r2)
        self.d = _N(T.Sd, T.Sdu, T.Sdd, Z[2], Z[3], r2)
        self.iu, self.id, self.i0 = (inn(T.Su), inn(T.Sd), inn(T.S0)) if inn else (None, None, None)
        self.Zu = max(self.u.Z, self.iu or 0) + k1[0] if inn else self.u.Z + k1[0]
        self.Zd = max(self.d.Z, self.id or 0) + k1[1] if inn else self.d.Z + k1[1]
        self.o = _N(T.S0, T.Su, T.Sd, self.Zu, self.Zd, r1)
        self.Z = max(self.o.Z, self.i0) if inn else self.o.Z
        # samme pris med sannsynlighetene for hver sti
        if not inn:
            p, pu, pd = self.o.pi, self.u.pi, self.d.pi
            sti = (p * pu * Z[0] + p * (1 - pu) * Z[1] + (1 - p) * pd * Z[2] + (1 - p) * (1 - pd) * Z[3]) / (1 + r1) / (1 + r2)
            sti += (p * k1[0] + (1 - p) * k1[1]) / (1 + r1)
            assert abs(sti - self.Z) < 1e-8


# Trærne som har stått på eksamen. De brukes aldri som egne oppgaver.
_EKSAMEN = {(115, 130, 80, 150, 100, 100, 50), (125, 170, 110, 200, 150, 150, 100), (100, 120, 70, 150, 90, 90, 50),
            (80, 100, 60, 120, 70, 70, 30), (100, 150, 80, 300, 100, 96, 32), (100, 150, 75, 350, 20, 89, 35),
            (1000, 1200, 900, 1440, 1080, 1080, 810), (100, 120, 80, 144, 96, 96, 64), (100, 125, 75, 156.25, 93.75, 93.75, 56.25)}


def _steg(S, r1000, trinn, opp, ned, pl=(200, 800), diff=None):
    """Kursene ett steg fram der π har høyst tre desimaler."""
    ut, q = [], 1000 + r1000
    for Su in range(trinn, int(S * opp[1]) + 1, trinn):
        if Su < S * opp[0]:
            continue
        for Sd in range(trinn, int(S * ned[1]) + 1, trinn):
            if Sd < S * ned[0] or (diff and Su - Sd not in diff):
                continue
            t = q * S - 1000 * Sd
            if t % (Su - Sd) == 0 and pl[0] <= t // (Su - Sd) <= pl[1]:
                ut.append((Su, Sd))
    return ut


_POOL = {}
_PENE = (20, 25, 40, 50, 80, 100)   # avstander som gir Δ med få desimaler
_TRE = (30, 45, 60, 75, 90, 120)      # avstander som gir hele gjennomsnitt over tre år


def _pool(r1, r2=None, avst=_PENE):
    """Alle trær med pene tall for renten: (de med samme kurs på de to midterste stiene, de andre)."""
    a, b = round(r1 * 1000), round((r1 if r2 is None else r2) * 1000)
    if (a, b, avst) not in _POOL:
        like, ulike_ = [], []
        for S0 in (80, 90, 100, 110, 120, 125, 130, 140, 150, 160):
            for Su, Sd in _steg(S0, a, 5 if S0 == 125 else 10, (1.1, 1.4), (.6, .92)):
                U = _steg(Su, b, 10 if Su % 10 == 0 else 5, (1.1, 1.4), (.5, .92), diff=avst)
                D = _steg(Sd, b, 10 if Sd % 10 == 0 else 5, (1.1, 1.5), (.5, .92), diff=avst)
                for Suu, Sud in U:
                    for Sdu, Sdd in D:
                        t = (S0, Su, Sd, Suu, Sud, Sdu, Sdd)
                        if Suu > Sdu and Sud > Sdd and Suu > S0 > Sdd and t not in _EKSAMEN:
                            (like if Sud == Sdu else ulike_).append(_T(t))
        _POOL[a, b, avst] = (like, ulike_)
    return _POOL[a, b, avst]


def _tre(r, r1, r2=None, lik=True, filt=None, avst=_PENE):
    """Et tilfeldig tre. S0 trekkes først, så alle størrelsene er like vanlige."""
    P = _pool(r1, r2, avst)[0 if lik else 1]
    S0 = r.choice(sorted({T.S0 for T in P}))
    P = [T for T in P if T.S0 == S0 and (filt is None or filt(T))]
    if not P:
        raise Avvis("ingen trær oppfyller kravet")
    return r.choice(P)


def _ettsteg(r, rente, S0=None, pl=(250, 750)):
    """Ett steg med pene tall: (S0, Su, Sd)."""
    S0 = S0 or r.choice([80, 90, 100, 110, 120, 140, 150, 160, 180, 200])
    kand = _steg(S0, round(rente * 1000), 10, (1.1, 1.45), (.55, .92), pl=pl, diff=_PENE)
    if not kand:
        raise Avvis("ingen kurser for renten")
    return (S0,) + r.choice(kand)


def _rente(r):
    return r.choice([.02, .03, .04, .05])


# ---------------------------------------------------------------- figuren
def _fig(T, Z=None):
    """Treet som inline-SVG, lesbart når figuren er 320 px bred. T er et tre eller sju tekster.
       Z = {node: tekst} skriver opsjonsverdien i blått under kursen."""
    P = [_x(s) for s in T.t] if isinstance(T, _T) else list(T)
    Y = (112, 72, 152, 50, 92, 132, 174) if Z else (94, 60, 128, 42, 76, 112, 146)
    X = (26, 148, 148, 268, 268, 268, 268)
    vei = "".join(f"M{X[a] + 25} {Y[a] - 5}L{X[b] - 25} {Y[b] - 5}" for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)))
    navn = f"Share price today {P[0]}. Year 1: {P[1]} or {P[2]}. Year 2: {P[3]} or {P[4]} after {P[1]}, {P[5]} or {P[6]} after {P[2]}."
    s = (f"<svg viewBox=\"0 0 296 {196 if Z else 158}\" width=\"330\" role=\"img\" aria-label=\"{navn}\">"
         "<g font-size=\"12\" fill=\"#6e6e73\" text-anchor=\"middle\"><text x=\"26\" y=\"12\">Today</text><text x=\"148\" y=\"12\">Year 1</text>"
         f"<text x=\"268\" y=\"12\">Year 2</text></g><path d=\"{vei}\" stroke=\"#a1a1a6\" stroke-width=\"1.4\" fill=\"none\"/>"
         "<g font-size=\"16\" font-weight=\"600\" fill=\"#1d1d1f\" text-anchor=\"middle\">"
         + "".join(f"<text x=\"{X[i]}\" y=\"{Y[i]}\">{P[i]}</text>" for i in range(7)) + "</g>")
    if Z:
        s += ("<g font-size=\"13\" fill=\"#0b57d0\" text-anchor=\"middle\">"
              + "".join(f"<text x=\"{X[i]}\" y=\"{Y[i] + 15}\">{Z[k]}</text>" for i, k in enumerate(_T.NAVN) if k in Z) + "</g>")
    return "<figure>" + s + "</svg></figure>"


def _figL(L):
    """Treet med verdiene under kursene, til gjennomgangen."""
    z = {"0": _x(L.Z), "u": _x(L.Zu), "d": _x(L.Zd)}
    z.update({k: _x(v) for k, v in zip(("uu", "ud", "du", "dd"), L.Zs)})
    return _fig(L.T, z)


# ---------------------------------------------------------------- svar og feller
KR_TOL = dict(enhet="NOK", rel=0.002, abs=0.051)
AND_TOL = dict(rel=0.002, abs=0.0006)


def _alt(r, svar, fmt, feller, fast=0, forst=0, rel=0.021, avst=0.0):
    """Fasiten og tre feller. feller: [(felletekst, verdi)]. De `fast` første er alltid med, de `forst`
       neste er med når de skiller seg nok ut. Resten trekkes. Alle ligger minst rel (og avst) fra
       fasiten og fra hverandre."""
    ok = lambda v, valgt: v is not None and all(
        not nær(v, x, rel) and abs(v - x) > avst and fmt(v) != fmt(x) for x in [svar] + [w for _, w in valgt])
    valgt = []
    for tekst, v in feller[:fast]:
        if not ok(v, valgt):
            raise Avvis("den viktigste fella ligger for nær")
        valgt.append((tekst, v))
    rest = list(feller[fast + forst:])
    r.shuffle(rest)
    for tekst, v in list(feller[fast:fast + forst]) + rest:
        if len(valgt) == 3:
            break
        if ok(v, valgt):
            valgt.append((tekst, v))
    if len(valgt) < 3:
        raise Avvis("for få feller som skiller seg fra svaret")
    return [R(fmt(svar), svar)] + [F(fmt(v), tekst, v) for tekst, v in valgt]


def _midt(v, d=3):
    """Avvis tall som ligger midt mellom to avrundinger: 0.2115 kan bli både 0.211 og 0.212."""
    x = abs(v) * 10 ** d
    if abs(x - int(x) - .5) < 1e-6:
        raise Avvis("svaret ligger midt mellom to avrundinger")


def _kr(r, svar, feller, fast=0, forst=0):
    """Alternativer i kroner, minst 0.15 fra hverandre så toleransen aldri godtar en felle."""
    _midt(svar)
    return _alt(r, svar, _nok, feller, fast, forst, avst=0.15)


def _andel(r, svar, feller, fast=0, forst=0):
    """Δ, π og andre andeler med tre desimaler."""
    _midt(svar)
    return _alt(r, svar, lambda v: tall(v, 3), feller, fast, forst, avst=0.004)


def _fam(id, former, tittel, hjelp, type="regne"):
    """Som @familie, men hver variant har sin egen form: funksjonen får (r, form), og former[n] er formen
       til variant n + 1. Spørsmål med samme tekst avvises her, så formene fordeler seg slik listen sier."""
    def dek(fn):
        nr, sett = [0], set()

        def variant(r):
            for _ in range(400):
                try:
                    sp = fn(r, former[nr[0] % len(former)])
                except Avvis:
                    continue
                tekst = sp["q"]
                if tekst in sett:
                    continue
                sett.add(tekst)
                nr[0] += 1
                return sp
            raise Avvis(f"fant ingen gode tall for formen «{former[nr[0] % len(former)]}»")
        familie(id, tema="tre", antall=len(former), tittel=tittel, type=type, hjelp=hjelp)(variant)
        return fn
    return dek


# ---------------------------------------------------------------- vanlige feil
FELLE = {
    "udisk": "You did not discount. The payoffs come in year 2, so bring the expected payoff back two years.",
    "en": "You discounted one year only. The payoffs come in year 2, so divide by 1 + r<sub>f</sub> in both steps.",
    "bytt": "You swapped π and 1 − π. π belongs to the state where the share price rises.",
    "samme": "You used today's π in every node. The moves after a rise and after a fall are different, so each node has its own π.",
    "likt": "You gave all four outcomes the same weight. The weights come from π in each node.",
    "S0": "You used today's share price in the year-1 nodes. Each node has its own share price.",
    "Bf": "You got the sign of B wrong. A loan reduces the cost of the copy. Money in the risk-free asset adds to it.",
    "call": "You used the payoff of a call. A put pays the strike minus the share price.",
    "put": "You used the payoff of a put. A call pays the share price minus the strike.",
    "reell": "You weighted the payoffs with the real probabilities. They play no role in the price. Use π in each node.",
}


def _gal(L, feil, reell=None):
    """Prisen i dag når nøyaktig én ting gjøres galt."""
    T, Z, r1, r2 = L.T, L.Zs, L.r1, L.r2
    p, pu, pd = L.o.pi, L.u.pi, L.d.pi
    q1, q2 = 1 + r1, 1 + r2
    if feil == "S0":
        a, b = T.S0 * L.u.D + L.u.B, T.S0 * L.d.D + L.d.B
        return (p * a + (1 - p) * b) / q1
    if feil == "Bf":
        a, b = T.Su * L.u.D - L.u.B, T.Sd * L.d.D - L.d.B
        n = _N(T.S0, T.Su, T.Sd, a, b, r1)
        return T.S0 * n.D - n.B
    if feil == "Bf0":
        return T.S0 * L.o.D - L.o.B
    if feil == "bytt":
        p, pu, pd = 1 - p, 1 - pu, 1 - pd
    elif feil == "samme":
        pu = pd = p
    elif feil == "likt":
        p = pu = pd = .5
    elif feil == "reell":
        p, pu, pd = reell
    ev = p * pu * Z[0] + p * (1 - pu) * Z[1] + (1 - p) * pd * Z[2] + (1 - p) * (1 - pd) * Z[3]
    return ev if feil == "udisk" else ev / q1 if feil == "en" else ev / q1 / q2


def _vanlige(L, *navn, reell=None):
    """[(felletekst, gal pris)] for feilene med disse navnene."""
    return [(FELLE[n], _gal(L, n, reell)) for n in navn]


def _call(S, K):
    return max(S - K, 0)


def _put(S, K):
    return max(K - S, 0)


# ---------------------------------------------------------------- gjennomgangen
def _pilinje(n):
    """«π = (1.02 × 170 − 150)/(200 − 150) = 0.468»."""
    return f"π = ({_x(n.q)} × {_x(n.S)} − {_x(n.Sd)})/({_x(n.Su)} − {_x(n.Sd)}) = {_x(n.pi, 4)}"


def _verdilinje(n):
    """«(0.468 × 0 + 0.532 × 25)/1.02 = 13.039», med tallene slik de vises."""
    Zu, Zd = rund(n.Zu, 3), rund(n.Zd, 3)
    p = rund(n.pi, 4)
    _stem((p * Zu + rund(1 - p, 4) * Zd) / n.q, n.Z)
    return f"({_x(p, 4)} × {_p(n.Zu)} + {_x(1 - p, 4)} × {_p(n.Zd)})/{_x(n.q)} = {_x(n.Z)}"


def _nodetekst(n):
    """Verdien i én node med π."""
    if n.Zu == 0 and n.Zd == 0:
        return "Both payoffs are 0, so the value is 0."
    return f"{_pilinje(n)}. Value: {_verdilinje(n)}."


def _dlinje(n, d=4):
    """«Δ = (0 − 25)/(200 − 150) = −0.5». Med d = 5 vises en Δ som ikke går opp, med fem desimaler."""
    if d == 4 and abs(n.D - rund(n.D, 4)) > 1e-9:
        raise Avvis("Δ har for mange desimaler")
    _stem((rund(n.Zu, 3) - rund(n.Zd, 3)) / (n.Su - n.Sd), n.D, d)
    return f"Δ = ({_x(n.Zu)} − {_p(n.Zd)})/({_x(n.Su)} − {_x(n.Sd)}) = {_x(n.D, d)}"


def _blinje(n, d=4):
    """«B = (25 − 150 × (−0.5))/1.02 = 98.039»."""
    _stem((rund(n.Zd, 3) - n.Sd * rund(n.D, d)) / n.q, n.B)
    return f"B = ({_x(n.Zd)} − {_x(n.Sd)} × {_p(n.D, d)})/{_x(n.q)} = {_x(n.B)}"


def _zlinje(n, d=4):
    """«170 × (−0.5) + 98.039 = 13.039»."""
    _stem(n.S * rund(n.D, d) + rund(n.B, 3), n.Z)
    return f"{_x(n.S)} × {_p(n.D, d)} {'+' if n.B >= 0 else '−'} {_x(abs(n.B))} = {_x(n.Z)}"


def _tabell3(L, ekstra=""):
    """Δ, B og verdien i alle tre nodene."""
    rad = lambda navn, n: [navn, _x(n.D, 4), _x(n.B), _x(n.Z)]
    return (f"<p><b>Check with Δ and B.</b> The replicating portfolio gives the same values in every node{ekstra}:</p>"
            + _tab(["Node", "Δ", "B", "Value"], [rad("Up", L.u), rad("Down", L.d), rad("Today", L.o)]))


def _steg3(L, start=2):
    """De tre stegene baklengs med π."""
    T = L.T
    return (f"<p><b>Step {start}: after a rise</b> (share price {_x(T.Su)}). {_nodetekst(L.u)}</p>"
            f"<p><b>Step {start + 1}: after a fall</b> (share price {_x(T.Sd)}). {_nodetekst(L.d)}</p>"
            f"<p><b>Step {start + 2}: today.</b> {_nodetekst(L.o)}</p>")


def _kortpris(L):
    """Kortversjonen: svaret og det siste regnestykket."""
    return (f"<p><b>{_nok(L.Z)}.</b> The option is worth {_x(L.Zu)} after a rise and {_x(L.Zd)} after a fall. "
            f"Today: {_verdilinje(L.o)}.</p>")


def _intro(navn, T, r1, r2=None, utbytte=True):
    """Kursene i en figur og renten."""
    rente = (f"The risk-free rate is {_pr(r1)} per year." if r2 is None or r2 == r1 else
             f"The risk-free rate is {_pr(r1)} in the first year and {_pr(r2)} in the second.")
    return (f"<p>The figure shows the price of {navn} shares today and in the next two years. "
            + ("The shares pay no dividends. " if utbytte else "") + rente + "</p>" + _fig(T))


# ---------------------------------------------------------------------------
# tre-delta · Δ og B i ett steg
# ---------------------------------------------------------------------------
def _kopitabell(n):
    """Kontrollen: kopien betaler det samme som opsjonen i begge tilstandene."""
    rad = lambda navn, S, Z: [navn, _x(n.D * S), _x(n.B * n.q), _x(Z)]
    for S, Z in ((n.Su, n.Zu), (n.Sd, n.Zd)):
        _stem(rund(n.D * S, 3) + rund(n.B * n.q, 3), Z)
    return _tab(["State", "Shares", "Risk-free", "Sum"], [rad("Up", n.Su, n.Zu), rad("Down", n.Sd, n.Zd)])


def _utfall(navn, S, Su, Sd, rente):
    return (f"<p>A {navn} share costs {_k(S)} today. In one year it costs {_k(Su)} or {_k(Sd)}. "
            f"The risk-free rate is {_pr(rente)} per year.</p>")


@_fam("tre-delta", ["call delta", "put B", "put delta", "call B", "utsteder", "kontrakt delta", "put prosent", "straddle",
                    "kontrakt B", "mange"],
      tittel="Hedge ratio Δ and loan B",
      hjelp=hjelp3(
          "This is about copying an option with shares and risk-free money. Δ is the number of shares and B is the amount in the "
          "risk-free asset.",
          "Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>) and B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>). "
          "Z is the payoff and S is the share price in each state.",
          "<p><b>Step 1: find the two payoffs.</b> Z<sub>u</sub> is the payoff when the share price rises and Z<sub>d</sub> when it falls.</p>"
          "<p><b>Step 2: find Δ.</b> Divide the difference between the payoffs by the difference between the two future share prices.</p>"
          "<p><b>Step 3: find B.</b> Look at one state. Take the payoff minus what the shares are worth there. Then discount one year.</p>"
          "<p><b>Check the sign:</b> the copy of a call is shares bought with a loan, so B is negative. The copy of a put is a short "
          "position plus money in the risk-free asset, so B is positive.</p>",
      ))
def _(r, form):
    rente, navn = _rente(r), r.choice(AKSJE)
    S, Su, Sd = _ettsteg(r, rente)
    slag = form.split()[0]
    K = r.randrange(Sd + 10, Su, 10)
    if slag in ("call", "utsteder", "mange"):
        Zu, Zd = Su - K, 0
        hva = f"a European call with a strike of {_k(K)}"
        utb = f"The call pays {_x(Su)} − {_x(K)} = {_x(Zu)} after a rise and 0 after a fall."
    elif slag == "put":
        Zu, Zd = 0, K - Sd
        hva = f"a European put with a strike of {_k(K)}"
        utb = f"The put pays 0 after a rise and {_x(K)} − {_x(Sd)} = {_x(Zd)} after a fall."
    elif slag == "straddle":
        Zu, Zd = Su - K, K - Sd
        if abs(Zu - Zd) < 10:
            raise Avvis("Δ for nær null")
        hva = f"one European call and one European put on the share. Both have a strike of {_k(K)}"
        utb = f"After a rise only the call pays: {_x(Su)} − {_x(K)} = {_x(Zu)}. After a fall only the put pays: {_x(K)} − {_x(Sd)} = {_x(Zd)}."
    else:
        Zu, Zd = r.choice([20, 24, 30, 36, 40]), -r.choice([4, 6, 10, 12])
        hva = "the contract"
        utb = f"The contract pays {_x(Zu)} after a rise and {_x(Zd)} after a fall. The minus sign means that you pay."
    n = _N(S, Su, Sd, Zu, Zd, rente)
    D, B = n.D, n.B
    if form == "put prosent":
        if (Su - S) * 100 % S or (S - Sd) * 100 % S:
            raise Avvis("prosentene er ikke hele")
        q = (f"<p>A {navn} share costs {_k(S)} today. In one year the price has either risen by {_pr(Su / S - 1)} or fallen by "
             f"{_pr(1 - Sd / S)}. The risk-free rate is {_pr(rente)} per year.</p>")
    else:
        q = _utfall(navn, S, Su, Sd, rente)

    if slag == "utsteder":
        N = r.choice([1000, 2000, 3000, 4000, 5000])
        bank = r.choice(BANK)
        q += (f"<p>{bank} has sold {tall(N)} European calls with a strike of {_k(K)} that expire in one year.</p><p>How many shares must the "
              "bank hold today to be fully hedged?</p>")
        svar, fmt, tol = D * N, lambda v: tall(v) + NBSP + "shares", tallsvar(enhet="shares", rel=0.002)
        if abs(svar - round(svar)) > 1e-9:
            raise Avvis("ikke helt antall aksjer")
        feller = [("You held one share for each call. The call moves less than the share, so you need fewer shares.", N),
                  ("You used the risk-neutral probability of a rise. The hedge needs the number of shares per call, Δ.", n.pi * N),
                  ("You divided by today's share price. Divide by the difference between the two future share prices.", Zu / S * N),
                  ("You divided by the rise from today's price. Both future prices belong below the line.", Zu / (Su - S) * N),
                  ("You divided the payoff after a rise by the share price after a rise. Δ compares the two states.", Zu / Su * N)]
        kort = f"<p><b>{fmt(svar)}.</b> Δ = ({_x(Zu)} − 0)/({_x(Su)} − {_x(Sd)}) = {_x(D, 4)} shares per call, times {tall(N)} calls.</p>"
        slutt = (f"<p><b>Step 3: scale up.</b> {tall(N)} × {_x(D, 4)} = {fmt(svar)}. The bank pays for them with the money from the calls and a loan of "
                 f"{_x(-B)} per call.</p>"
                 "<p><b>Remember:</b> the seller of a call buys Δ shares, not one share. Then the gain on the shares covers the payout.</p>")
    elif slag == "mange":
        N = r.choice([200, 400, 500, 800])
        q += (f"<p>You want to replicate {tall(N)} European calls with a strike of {_k(K)} that expire in one year.</p><p>How much must you borrow "
              "in total today?</p>")
        svar, fmt, tol = -B * N, lambda v: _nok(v, 0), tallsvar(enhet="NOK", rel=0.002, abs=0.03 * N)
        feller = [("You did not discount. This is what you owe in one year. The loan you take today is smaller.", -B * N * n.q),
                  ("That is the value of the shares you buy. The loan covers only a part of it.", S * D * N),
                  ("That is what the copy costs you: the shares minus the loan.", n.Z * N),
                  ("You used today's share price. The loan is what the shares are worth after a fall, discounted.", S * D * N / n.q),
                  ("You borrowed against whole shares. The copy holds only Δ shares per call.", Sd / n.q * N)]
        kort = (f"<p><b>{fmt(svar)}.</b> Δ = {_x(Zu)}/{_x(Su - Sd)} = {_x(D, 4)}. The loan per call is {_x(Sd)} × {_x(D, 4)}/{_x(n.q)} = "
                f"{_x(-B)}, times {tall(N)}.</p>")
        slutt = (f"<p><b>Step 4: scale up.</b> {tall(N)} calls need a loan of {tall(N)} × {_x(-B)} = {tall(-B * N)}. You buy {tall(D * N)} shares for "
                 f"{tall(S * D * N)} and put in the rest, {tall(n.Z * N)}, yourself. That is the price of the calls.</p>"
                 "<p><b>Remember:</b> after a fall the call pays nothing. The shares are then worth exactly what you owe on the loan.</p>")
        _stem(rund(-B, 3) * N, svar, 0)
    elif form.endswith("delta") or form in ("put prosent", "straddle"):
        hvem = {"call": "each call", "put": "each put", "straddle": "the two options together", "kontrakt": "each contract"}[slag]
        if slag == "kontrakt":
            q += (f"<p>A contract pays you {_k(Zu)} in one year if the share price rises. If it falls, you must pay {_k(-Zd)}.</p>")
        fortegn = " Use a minus sign if the shares are sold short." if D < 0 or slag == "straddle" else ""
        q += (f"<p>You want to replicate {hva} that {'expire' if slag == 'straddle' else 'expires'} in one year.</p><p>" if slag != "kontrakt" else "<p>")
        q += f"How many shares does the replicating portfolio hold for {hvem}?{fortegn}</p>"
        if slag == "straddle":
            q = q.replace("one European call and one European put on the share. Both have a strike of " + _k(K) + " that expire in one year.",
                          f"one European call and one European put. Both have a strike of {_k(K)} and expire in one year.")
        svar, fmt = D, lambda v: tall(v, 3)
        tol = tallsvar(enhet="shares", **AND_TOL)
        feller = [("That is the risk-neutral probability of a rise, not a number of shares.", n.pi),
                  ("You divided by today's share price. Divide by the difference between the two future share prices.", (Zu - Zd) / S),
                  ("You divided by the rise from today's price. Both future prices belong below the line.", (Zu - Zd) / (Su - S))]
        if slag == "put":
            feller = [("You lost the minus sign. A put gains when the share price falls, so the copy is short shares.", -D),
                      ("You divided the payoff by the share price after a fall. Δ compares the two states.", -Zd / Sd),
                      ("You divided by the fall from today's price. Both future prices belong below the line.", -Zd / (S - Sd))] + feller[:2]
        elif slag == "straddle":
            feller = [("You added the two payoffs. Δ uses the payoff after a rise minus the payoff after a fall.", (Zu + Zd) / (Su - Sd)),
                      ("You turned the signs around. It is the payoff after a rise minus the payoff after a fall.", -D),
                      ("You looked at the call alone. After a fall the put pays too.", Zu / (Su - Sd)),
                      ("You looked at the put alone. After a rise the call pays too.", -Zd / (Su - Sd))] + feller[1:2]
        elif slag == "kontrakt":
            feller = [("You forgot that you pay after a fall. The payoff there is negative, so the difference is larger.", (Zu + Zd) / (Su - Sd)),
                      ("You ignored the payment after a fall. It belongs in the difference between the payoffs.", Zu / (Su - Sd))] + feller
        else:
            feller = [("You divided the payoff after a rise by the share price after a rise. Δ compares the two states.", Zu / Su)] + feller
        kort = f"<p><b>{tall(D, 3)} shares.</b> {_dlinje(n)}.</p>"
        tegn = (f"The number is {'negative' if D < 0 else 'positive'}, because the two options together pay more after a {'fall' if D < 0 else 'rise'}."
                if slag == "straddle" else "The number is negative, so the copy sells shares short. It gains when the share price falls, like the put."
                if D < 0 else "The number is positive, so the copy owns shares. It gains when the share price rises.")
        slutt = (f"<p><b>Step 3: read the sign.</b> {tegn}</p>"
                 f"<p><b>Check:</b> the copy also needs {_blinje(n)}. Then it pays the same as the {'contract' if slag == 'kontrakt' else 'option' if slag != 'straddle' else 'two options'} "
                 "in both states:</p>" + _kopitabell(n)
                 + "<p><b>Remember:</b> Δ is a slope: how much the payoff changes when the share price changes by one krone.</p>")
    else:
        if slag == "kontrakt":
            q += (f"<p>A contract pays you {_k(Zu)} in one year if the share price rises. If it falls, you must pay {_k(-Zd)}.</p><p>")
        else:
            q += f"<p>You want to replicate {hva} that expires in one year.</p><p>"
        q += "How much does the replicating portfolio place in the risk-free asset today? Use a minus sign if it borrows.</p>"
        svar, fmt, tol = B, _nok, tallsvar(**KR_TOL)
        feller = [("You did not discount. This amount is reached in one year, so today it is smaller.", B * n.q),
                  ("You turned the sign around. Money in the risk-free asset is positive and a loan is negative.", -B),
                  ("That is the value of the shares in the copy. B is the other part.", S * D),
                  ("That is the price of the option: the shares plus B. The question asks for B alone." if slag != "kontrakt" else
                   "That is the price of the contract: the shares plus B. The question asks for B alone.", n.Z),
                  ("You mixed the two states. The payoff after a rise belongs with the share price after a rise.", (Zu - Sd * D) / n.q)]
        kort = f"<p><b>{_nok(B)}.</b> {_dlinje(n)}. {_blinje(n)}.</p>"
        slutt = (f"<p><b>Step 3: find B.</b> After a fall the shares in the copy are worth {_x(Sd)} × {_p(D, 4)} = {_x(Sd * D)}. "
                 f"The copy must pay {_x(Zd)}, so the risk-free part must be worth {_x(Zd - Sd * D)} in one year. Today: {_blinje(n)}.</p>"
                 "<p><b>Check:</b> the copy pays the same in both states:</p>" + _kopitabell(n)
                 + f"<p><b>Remember:</b> {'a negative B is a loan. A positive B is a deposit.' if slag != 'put' else 'the copy of a put is short shares plus a deposit. The deposit covers the payout and the purchase of the shares.'}</p>")
    full = ("<p>The replicating portfolio is a copy: Δ shares and the amount B in the risk-free asset. It must pay the same as the "
            f"{'contract' if slag == 'kontrakt' else 'option' if slag != 'straddle' else 'two options'} whether the share price rises or falls.</p>"
            f"<p><b>Step 1: the payoffs.</b> {utb}</p>"
            f"<p><b>Step 2: find Δ.</b> {_dlinje(n)}.</p>"
            + (f"<p><b>Step 3: find the loan.</b> {_blinje(n)} per call.</p>" if slag == "mange" else "") + slutt)
    return sporsmal(q, _alt(r, svar, fmt, feller, fast=1, avst=0.004 if fmt(0.5) == "0.500" else 0.15), kort, full, tall=tol)


# ---------------------------------------------------------------------------
# tre-ettsteg · opsjonsprisen i ett steg
# ---------------------------------------------------------------------------
@_fam("tre-ettsteg", ["call", "put prosent", "straddle", "put", "call reell", "digital", "kontrakt", "put reell", "posisjon"],
      tittel="Option price in one step",
      hjelp=hjelp3(
          "This is about the price of an option when the share price can take two values in one year. The price is the cost of a portfolio "
          "that pays the same.",
          "Z<sub>0</sub> = S<sub>0</sub>Δ + B. The same number comes from Z<sub>0</sub> = (πZ<sub>u</sub> + (1 − π)Z<sub>d</sub>)/(1 + r<sub>f</sub>) with "
          "π = ((1 + r<sub>f</sub>) − d)/(u − d). Here u and d are the future prices divided by today's price.",
          "<p><b>Step 1: find the payoff in each state,</b> Z<sub>u</sub> and Z<sub>d</sub>.</p>"
          "<p><b>Step 2: find π.</b> It is the probability that makes the share earn the risk-free rate.</p>"
          "<p><b>Step 3: find the price.</b> Weight the payoffs with π and 1 − π and discount one year.</p>"
          "<p><b>Check with Δ and B:</b> the cost of the shares plus the risk-free amount gives the same price.</p>"
          "<p><b>Watch out:</b> real probabilities and expected returns play no role in the price.</p>",
      ))
def _(r, form):
    rente, navn = _rente(r), r.choice(AKSJE)
    S, Su, Sd = _ettsteg(r, rente)
    slag = form.split()[0]
    K = r.randrange(Sd + 10, Su, 10)
    q = _utfall(navn, S, Su, Sd, rente)
    reell = None
    if form == "put prosent":
        if (Su - S) * 100 % S or (S - Sd) * 100 % S:
            raise Avvis("prosentene er ikke hele")
        q = (f"<p>A {navn} share costs {_k(S)} today. In one year the price has either risen by {_pr(Su / S - 1)} or fallen by "
             f"{_pr(1 - Sd / S)}. The risk-free rate is {_pr(rente)} per year.</p>")
    if slag == "call":
        Zu, Zd = Su - K, 0
        utb = f"The call pays {_x(Su)} − {_x(K)} = {_x(Zu)} after a rise and 0 after a fall."
        sp = f"What is the price today of a European call with a strike of {_k(K)} that expires in one year?"
    elif slag == "put":
        Zu, Zd = 0, K - Sd
        utb = f"The put pays 0 after a rise and {_x(K)} − {_x(Sd)} = {_x(Zd)} after a fall."
        sp = f"What is the price today of a European put with a strike of {_k(K)} that expires in one year?"
    elif slag == "straddle":
        Zu, Zd = Su - K, K - Sd
        if Zu == Zd:
            raise Avvis("lik utbetaling i begge tilstandene")
        utb = f"After a rise the call pays {_x(Su)} − {_x(K)} = {_x(Zu)}. After a fall the put pays {_x(K)} − {_x(Sd)} = {_x(Zd)}."
        sp = f"You buy one European call and one European put. Both have a strike of {_k(K)} and expire in one year.</p><p>What do they cost together today?"
    elif slag == "digital":
        X = r.choice([20, 25, 40, 50, 60, 75, 80])
        opp = r.random() < .5
        Zu, Zd = (X, 0) if opp else (0, X)
        utb = f"The contract pays {_x(X)} after a {'rise' if opp else 'fall'} and 0 after a {'fall' if opp else 'rise'}."
        sp = (f"A contract pays {_k(X)} in one year if the share price is then {'above' if opp else 'below'} {_k(K)}. Otherwise it pays nothing.</p>"
              "<p>What is the contract worth today?")
    elif slag == "kontrakt":
        Zu, Zd = r.choice([30, 36, 40, 45, 50]), -r.choice([5, 8, 10, 12, 15])
        utb = f"The contract pays {_x(Zu)} after a rise and {_x(Zd)} after a fall. The minus sign means that you pay."
        sp = f"A contract pays you {_k(Zu)} in one year if the share price rises. If it falls, you must pay {_k(-Zd)}.</p><p>What is the contract worth today?"
    else:
        Zu, Zd = Su - K, 0
    n = _N(S, Su, Sd, Zu, Zd, rente)
    if slag == "posisjon":
        gjeld = rund(-n.B * n.q, 6)
        q += (f"<p>The replicating portfolio of a European call holds {_x(n.D, 4)} shares. On its loan you owe {_k(gjeld)} in one year, with interest.</p>"
              "<p>What is the price of the call today?</p>")
        feller = [("You subtracted what you owe in one year. The loan you take today is smaller, because interest is added.", S * n.D - gjeld),
                  ("You added the loan. Borrowed money pays for a part of the shares, so it reduces what you put in yourself.", S * n.D - n.B),
                  ("That is the value of the shares. A part of it is paid with the loan.", S * n.D),
                  ("That is the loan, not what you put in yourself.", -n.B),
                  ("You added a year of interest to the loan. To go back to today you divide by 1 + r<sub>f</sub>.", S * n.D - gjeld * n.q)]
        if not rund(n.D, 4) == rund(n.D, 8):
            raise Avvis("Δ har for mange desimaler")
        _stem(S * n.D - rund(-n.B, 3), n.Z)
        kort = f"<p><b>{_nok(n.Z)}.</b> {_x(S)} × {_x(n.D, 4)} − {_x(gjeld)}/{_x(n.q)}.</p>"
        full = ("<p>An option costs the same as the portfolio that replicates it. If it did not, you could buy the cheap one, sell the dear one and keep the "
                "difference without risk.</p>"
                f"<p><b>Step 1: the shares.</b> {_x(n.D, 4)} shares cost {_x(S)} × {_x(n.D, 4)} = {_x(S * n.D)} today.</p>"
                f"<p><b>Step 2: the loan.</b> You owe {_x(gjeld)} in one year, so you borrow {_x(gjeld)}/{_x(n.q)} = {_x(-n.B)} today.</p>"
                f"<p><b>Step 3: the price.</b> {_x(S * n.D)} − {_x(-n.B)} = {_x(n.Z)}.</p>"
                f"<p><b>Check:</b> the strike of this call is {_x(K)}, so it pays {_x(Zu)} after a rise and 0 after a fall. The portfolio does the same:</p>" + _kopitabell(n)
                + "<p><b>Remember:</b> Z<sub>0</sub> = S<sub>0</sub>Δ + B. B is a present value and a loan makes it negative.</p>")
        return sporsmal(q, _kr(r, n.Z, feller, fast=1), kort, full, tall=tallsvar(**KR_TOL))
    if form.endswith("reell"):
        reell = r.choice([.55, .6, .65, .7, .75, .8])
        if abs(reell - n.pi) < .06:
            raise Avvis("den virkelige sannsynligheten er for lik π")
        q = q[:-4] + f" Analysts think that the price rises with a probability of {_pr(reell)}.</p>"
    q += f"<p>{sp}</p>"
    ev = lambda p: p * Zu + (1 - p) * Zd
    ting = "contract" if slag in ("digital", "kontrakt") else "pair" if slag == "straddle" else "option"
    feller = []
    if reell:
        feller.append(("You weighted the payoffs with the analysts' probability. The replicating portfolio pays the same in both states, so that number does not "
                       "matter.", ev(reell) / n.q))
    feller += [("You did not discount. The payoff comes in one year.", ev(n.pi)),
               ("You swapped π and 1 − π. π belongs to the state where the share price rises.", ev(1 - n.pi) / n.q),
               ("You gave the two states the same weight. The weights are π and 1 − π.", ev(.5) / n.q),
               ("You left the interest out of π. The share price must first grow with the risk-free rate.", ev((S - Sd) / (Su - Sd)) / n.q),
               ("That is the value of the shares in the replicating portfolio. The risk-free part is missing.", S * n.D),
               ("You got the sign of B wrong. A loan reduces the cost. Money in the risk-free asset adds to it.", S * n.D - n.B)]
    if slag in ("call", "put") and (S - K if slag == "call" else K - S) > 0:
        feller.append(("That is what you would get by exercising today. A European option can only be exercised when it expires.", abs(S - K)))
    if slag == "put":
        feller.append((FELLE["call"], n.pi * (Su - K) / n.q))
    if slag == "kontrakt":
        feller[0:0] = [("You ignored the payment you must make after a fall. It belongs in the calculation with a minus sign.", n.pi * Zu / n.q)]
    if slag == "straddle":
        feller[0:0] = [("You priced the call alone. After a fall the put pays.", n.pi * Zu / n.q),
                       ("You priced the put alone. After a rise the call pays.", (1 - n.pi) * Zd / n.q)]
    kort = f"<p><b>{_nok(n.Z)}.</b> {_pilinje(n)}. {_verdilinje(n)}.</p>"
    full = (f"<p>The {ting} costs the same as a portfolio of shares and risk-free money that pays the same in both states. The probability π gives that cost directly.</p>"
            f"<p><b>Step 1: the payoffs.</b> {utb}</p>"
            f"<p><b>Step 2: find π.</b> With share prices in place of u and d: {_pilinje(n)}.</p>"
            f"<p><b>Step 3: the price.</b> {_verdilinje(n)}.</p>"
            f"<p><b>Check with Δ and B.</b> {_dlinje(n)}. {_blinje(n)}. Price: {_zlinje(n)}.</p>"
            + (f"<p><b>What about the {_pr(reell)}?</b> The portfolio gives the right payoff whether the price rises or falls. How likely each state is does not change its "
               "cost. What the market believes is already in today's share price.</p>" if reell else "")
            + "<p><b>Remember:</b> " + ("the price of the pair is the sum of the two prices. You can price both in one step because they share the same tree."
                                        if slag == "straddle" else
                                        "π is not a forecast. It is the weight that makes the share itself earn the risk-free rate."
                                        if slag != "kontrakt" else
                                        "a payment you must make is a negative payoff. The method is the same, only the sign changes.") + "</p>")
    feller = [(t, v) for t, v in feller if v > 0]   # en negativ pris ser ingen på som et svar
    return sporsmal(q, _kr(r, n.Z, feller, forst=2 if (reell or slag in ("kontrakt", "straddle")) else 1), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-pi · risikonøytral sannsynlighet
# ---------------------------------------------------------------------------
PI_REGEL = ("π = ((1 + r<sub>f</sub>) − d)/(u − d), where u = S<sub>u</sub>/S<sub>0</sub> and d = S<sub>d</sub>/S<sub>0</sub>. With prices the same number is "
            "((1 + r<sub>f</sub>)S<sub>0</sub> − S<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>).")


@_fam("tre-pi", ["priser", "prosent", "node u", "reell", "sti dd", "ned", "node d", "rente", "sti ud"],
      tittel="Risk-neutral probability",
      hjelp=hjelp3(
          "This is about π, the risk-neutral probability that the share price rises. It is a weight for pricing, not a forecast.",
          PI_REGEL,
          "<p><b>Step 1: find the node.</b> Use the share price in that node and the two prices that can follow it.</p>"
          "<p><b>Step 2: find π.</b> Let the share price grow with the risk-free rate, subtract the price after a fall and divide by the distance between the two "
          "future prices.</p>"
          "<p><b>Step 3: the other state</b> has the probability 1 − π.</p>"
          "<p><b>Two years:</b> multiply the probabilities along the path. Each node has its own π.</p>"
          "<p><b>Check:</b> π must lie between 0 and 1. With π as weight, the share must be worth today's price times 1 + r<sub>f</sub>.</p>",
      ))
def _(r, form):
    rente, navn = _rente(r), r.choice(AKSJE)
    TOL = tallsvar(**AND_TOL)
    if form in ("priser", "prosent", "reell", "ned", "rente"):
        S, Su, Sd = _ettsteg(r, rente)
        n = _N(S, Su, Sd, 0, 0, rente)
        p = n.pi
        uten = (S - Sd) / (Su - Sd)
        q = _utfall(navn, S, Su, Sd, rente)
        kontroll = (f"<p><b>Check:</b> with this weight the share is worth {_x(p)} × {_x(Su)} + {_x(1 - p)} × {_x(Sd)} = {_x(p * Su + (1 - p) * Sd)} in one year. "
                    f"That is {_x(S)} × {_x(n.q)}, so the share earns exactly the risk-free rate.</p>")
        if form == "rente":
            q = (f"<p>A {navn} share costs {_k(S)} today. In one year it costs {_k(Su)} or {_k(Sd)}. The risk-neutral probability of a rise is {_x(p)}.</p>"
                 "<p>What is the risk-free rate per year?</p>")
            e = p * Su + (1 - p) * Sd
            byt = ((1 - p) * Su + p * Sd) / S - 1
            halv = (Su + Sd) / 2 / S - 1
            feller = [("You swapped the weights. π belongs to the state where the share price rises.", byt),
                      ("You gave the two states the same weight. Use π and 1 − π.", halv),
                      ("You divided the gain by the expected price. The return is measured on today's share price.", (e - S) / e),
                      ("That is the return if the share price rises. The risk-free rate is the average return under π.", Su / S - 1),
                      ("You weighted only the price after a rise with π and forgot to weight the price after a fall.", None)]
            kort = f"<p><b>{pst(rente)}.</b> ({_x(p)} × {_x(Su)} + {_x(1 - p)} × {_x(Sd)})/{_x(S)} − 1.</p>"
            full = ("<p>π is the probability that makes the share earn the risk-free rate. So if you know π, you can find the rate: it is the expected return of the share with "
                    "these weights.</p>"
                    f"<p><b>Step 1: the expected share price under π.</b> {_x(p)} × {_x(Su)} + {_x(1 - p)} × {_x(Sd)} = {_x(e)}.</p>"
                    f"<p><b>Step 2: the return.</b> {_x(e)}/{_x(S)} − 1 = {pst(rente)}.</p>"
                    f"<p><b>Check with the formula:</b> {_pilinje(n)}.</p>"
                    "<p><b>Remember:</b> under π every asset earns the risk-free rate, the share as well as the options on it. That is why you may discount with "
                    "r<sub>f</sub>.</p>")
            return sporsmal(q, _alt(r, rente, lambda v: pst(v, 1), feller, forst=2, avst=.004), kort, full, tall=tallsvar(skala=100, enhet="%", rel=.002, abs=.051))
        svar = p
        feller = [("You left out the interest. Today's share price must first grow with the risk-free rate.", uten),
                  ("That is the probability of a fall, 1 − π.", 1 - p),
                  ("You assumed that both states are equally likely. π follows from the prices and the interest rate.", .5),
                  ("You discounted π. It is a probability, so only money is discounted.", p / n.q),
                  ("You let the share price grow for two years. The step is one year.", (S * n.q ** 2 - Sd) / (Su - Sd))]
        hode = "What is the risk-neutral probability that the share price rises?"
        if form == "prosent":
            if (Su - S) * 100 % S or (S - Sd) * 100 % S:
                raise Avvis("prosentene er ikke hele")
            u, d = Su / S, Sd / S
            q = f"<p>The price of a {navn} share rises by {_pr(u - 1)} or falls by {_pr(1 - d)} in one year. The risk-free rate is {_pr(rente)} per year.</p>"
            feller = [("You used the fall itself as d. d is the share price after a fall divided by today's price.", (n.q - (1 - d)) / (u - (1 - d)))] + feller
        elif form == "reell":
            reell = r.choice([.55, .6, .65, .7, .75])
            if abs(reell - p) < .05:
                raise Avvis("for lik π")
            q += f"<p>Most analysts think that the price rises with a probability of {_pr(reell)}.</p>"
            feller = [("That is what the analysts believe. π comes only from the share prices and the risk-free rate.", reell)] + feller
            hode = "Which probability of a rise do you use when you price an option on the share?"
        elif form == "ned":
            svar = 1 - p
            hode = "What is the risk-neutral probability that the share price falls?"
            feller = [("That is π, the probability that the share price rises.", p),
                      ("You left out the interest. Today's share price must first grow with the risk-free rate.", 1 - uten),
                      ("You assumed that both states are equally likely. The probability follows from the prices and the interest rate.", .5),
                      ("You discounted the probability. Only money is discounted.", (1 - p) / n.q),
                      ("You added the interest twice. The step is one year.", 1 - (S * n.q ** 2 - Sd) / (Su - Sd))]
        q += f"<p>{hode}</p>"
        if form == "prosent":
            regn = f"π = ({_x(n.q)} − {_x(d)})/({_x(u)} − {_x(d)}) = {_x(p, 4)}"
            sett = f"The factors are u = {_x(u)} and d = {_x(d)}. Each is the future price divided by today's price."
            kontroll = (f"<p><b>Check:</b> the average return under π is {_x(p)} × {_pr(u - 1)} − {_x(1 - p)} × {_pr(1 - d)} = {pst(rente, 1)}. That is the risk-free rate.</p>")
        else:
            regn = _pilinje(n)
            sett = f"The share price would grow from {_x(S)} to {_x(S)} × {_x(n.q)} = {_x(S * n.q)} if it earned the risk-free rate."
        kort = f"<p><b>{tall(svar, 3)}.</b> {regn}{f' and 1 − π = {_x(1 - p, 4)}' if form == 'ned' else ''}.</p>"
        full = ("<p>π is the probability of a rise that makes the share earn exactly the risk-free rate. With this weight you can price every option on the share as an "
                "expected payoff discounted with r<sub>f</sub>.</p>"
                f"<p><b>Step 1: set up.</b> {sett}</p>"
                f"<p><b>Step 2: find π.</b> {regn}.</p>"
                + (f"<p><b>Step 3: the other state.</b> The probability of a fall is 1 − {_x(p, 4)} = {_x(1 - p, 4)}.</p>" if form == "ned" else "") + kontroll
                + (f"<p><b>What about the {_pr(reell)}?</b> You can replicate the option whatever the real probability is, so its price does not depend on it. The analysts' view is "
                   "already in today's share price.</p>" if form == "reell" else "")
                + "<p><b>Remember:</b> π must lie between 0 and 1. If it does not, either the share or the risk-free asset is better in both states. That is an arbitrage.</p>")
        return sporsmal(q, _andel(r, svar, feller, forst=2), kort, full, tall=TOL)

    # to år: π i én node, eller sannsynligheten for en sti
    T = _tre(r, rente, lik=r.random() < .7)
    L = _L(T, [0, 0, 0, 0], rente)
    p, pu, pd = L.o.pi, L.u.pi, L.d.pi
    if min(abs(p - pu), abs(p - pd), abs(pu - pd)) < .02:
        raise Avvis("sannsynlighetene er for like")
    q = _intro(navn, T, rente)
    if form.startswith("node"):
        n, annen, hv, Sn = (L.u, L.d, "rise", T.Su) if form == "node u" else (L.d, L.u, "fall", T.Sd)
        svar = n.pi
        q += (f"<p>The share price {'rises' if hv == 'rise' else 'falls'} to {_k(Sn)} in year 1.</p><p>What is then the risk-neutral probability that it rises in year 2?</p>")
        feller = [("That is π for the first year. The moves in this node are different, so you need a new π.", p),
                  (f"That is π in the other year-1 node, after a {'fall' if hv == 'rise' else 'rise'}.", annen.pi),
                  ("You left out the interest. The share price in the node must first grow with the risk-free rate.", (n.S - n.Sd) / (n.Su - n.Sd)),
                  ("That is the probability of a fall from this node, 1 − π.", 1 - n.pi),
                  ("You used today's share price. Use the share price in the node.", (n.q * T.S0 - n.Sd) / (n.Su - n.Sd))]
        feller = [(t, v) for t, v in feller if 0 < v < 1]
        kort = f"<p><b>{tall(svar, 3)}.</b> {_pilinje(n)}.</p>"
        full = ("<p>Each node is a small one-year tree of its own. π depends on the share price in the node and on the two prices that can follow it.</p>"
                f"<p><b>Step 1: find the prices.</b> After a {hv} the share costs {_x(Sn)}. In year 2 it costs {_x(n.Su)} or {_x(n.Sd)}.</p>"
                f"<p><b>Step 2: find π.</b> {_pilinje(n)}.</p>"
                f"<p><b>Check:</b> {_x(n.pi)} × {_x(n.Su)} + {_x(1 - n.pi)} × {_x(n.Sd)} = {_x(n.q * Sn)}. That equals {_x(Sn)} × {_x(n.q)}, so the share earns the risk-free rate.</p>"
                f"<p><b>Compare:</b> π is {_x(p)} in the first year, {_x(pu)} after a rise and {_x(pd)} after a fall. On the exam the up and down moves usually change from node to node, "
                "so you cannot reuse one π.</p>"
                "<p><b>Remember:</b> new prices in the node mean a new π.</p>")
        return sporsmal(q, _andel(r, svar, feller, fast=1, forst=2), kort, full, tall=TOL)
    if form == "sti dd":
        svar, a, b = (1 - p) * (1 - pd), 1 - p, 1 - pd
        hode = "What is the risk-neutral probability that the share price falls in both years?"
        feller = [("You used the first year's probability twice. After a fall the node has its own π.", (1 - p) ** 2),
                  ("That is the probability of a fall in the second year alone. The first fall must happen too.", 1 - pd),
                  ("That is the probability of a fall in the first year alone. A second fall must follow.", 1 - p),
                  ("You multiplied the probabilities of a rise.", p * pd),
                  ("You used the π after a rise. This path goes through the node after a fall.", (1 - p) * (1 - pu)),
                  ("You took the average of the two probabilities. Both falls must happen, so you multiply.", (1 - p + 1 - pd) / 2)]
        steg = (f"<p><b>Step 1: the first year.</b> {_pilinje(L.o)}, so a fall has the probability {_x(a, 4)}.</p>"
                f"<p><b>Step 2: after a fall.</b> {_pilinje(L.d)}, so a new fall has the probability {_x(b, 4)}.</p>")
        X = f"{_x(a, 4)} × {_x(b, 4)}"
    else:
        svar, a, b = p * (1 - pu), p, 1 - pu
        hode = "What is the risk-neutral probability that the share price first rises and then falls?"
        feller = [("You used the first year's π in both years. After a rise the node has its own π.", p * (1 - p)),
                  ("You used the π after a fall. This path goes through the node after a rise.", p * (1 - pd)),
                  ("You multiplied the probabilities of two rises.", p * pu),
                  ("That is the probability of a fall in the second year alone. The rise in the first year must happen too.", 1 - pu),
                  ("You turned the path around: first a fall, then a rise.", (1 - p) * pd),
                  ("You took the average of the two probabilities. Both moves must happen, so you multiply.", (p + 1 - pu) / 2)]
        steg = (f"<p><b>Step 1: the first year.</b> {_pilinje(L.o)}. This is the probability of a rise.</p>"
                f"<p><b>Step 2: after a rise.</b> {_pilinje(L.u)}, so a fall has the probability {_x(b, 4)}.</p>")
        X = f"{_x(a, 4)} × {_x(b, 4)}"
    q += f"<p>{hode}</p>"
    kort = f"<p><b>{tall(svar, 3)}.</b> {X}, the two probabilities along the path.</p>"
    Q = r.choice([10, 20, 100])
    full = ("<p>A path is a chain of moves. Its probability is the product of the probabilities along the way. Each node has its own π.</p>" + steg
            + f"<p><b>Step 3: multiply.</b> {X} = {_x(svar, 4)}.</p>"
            f"<p><b>What you use it for:</b> a payment of {_x(Q)} in year 2 on this path only is worth {_x(svar, 4)} × {_x(Q)}/{_x(1 + rente)}<sup>2</sup> = {_x(rund(svar, 4) * Q / (1 + rente) ** 2)} today. "
            "This is the fast way to answer “What is the impact of this feature?”.</p>"
            "<p><b>Remember:</b> multiply along the path. If two paths give the payment, add their probabilities.</p>")
    return sporsmal(q, _andel(r, svar, feller, fast=1, forst=1), kort, full, tall=TOL)


# ---------------------------------------------------------------------------
# tre-toaar · toårs tre, europeisk opsjon
# ---------------------------------------------------------------------------
def _utbetalinger(T, slag, K, K2=None):
    """Utbetalingene i år 2 med en setning som viser dem."""
    if slag == "call":
        Z = [_call(s, K) for s in T.slutt]
        return Z, f"max(S − {_x(K)}, 0) gives " + _og(_x(z) for z in Z) + ", from the top of the tree to the bottom."
    if slag == "put":
        Z = [_put(s, K) for s in T.slutt]
        return Z, f"max({_x(K)} − S, 0) gives " + _og(_x(z) for z in Z) + ", from the top of the tree to the bottom."
    if slag == "straddle":
        Z = [abs(s - K) for s in T.slutt]
        return Z, (f"Above {_x(K)} the call pays and below {_x(K)} the put pays, so the pair pays the distance to {_x(K)}: "
                   + _og(_x(z) for z in Z) + ", from the top of the tree to the bottom.")
    Z = [_call(s, K) - _call(s, K2) for s in T.slutt]
    return Z, (f"You receive max(S − {_x(K)}, 0) and pay max(S − {_x(K2)}, 0). The sum is " + _og(_x(z) for z in Z)
               + ", from the top of the tree to the bottom.")


HJELP_TOAAR = hjelp3(
    "This is about pricing a European option in a two-year tree. The payoffs in year 2 are known, so you start there and work backwards.",
    "In each node: Z = SΔ + B with Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>) and B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>). "
    "Or Z = (πZ<sub>u</sub> + (1 − π)Z<sub>d</sub>)/(1 + r<sub>f</sub>).",
    "<p><b>Step 1: write the payoff</b> under each of the four prices in year 2.</p>"
    "<p><b>Step 2: price the node after a rise.</b> Use the share price in that node and the two payoffs that can follow.</p>"
    "<p><b>Step 3: price the node after a fall</b> in the same way. The moves are different, so Δ, B and π are new.</p>"
    "<p><b>Step 4: price today.</b> The two node values now play the role of payoffs. Discount one more year.</p>"
    "<p><b>Watch out:</b> never use one π for the whole tree. Discount in both steps.</p>",
)


@_fam("tre-toaar", ["put", "call", "put renter", "straddle", "call ulik", "put prosent", "callspread", "put delta", "call lån", "put reell"],
      tittel="Two-year tree: European option", hjelp=HJELP_TOAAR)
def _(r, form):
    navn = r.choice(AKSJE)
    r1 = _rente(r)
    r2 = r1
    if form == "put renter":
        r1, r2 = r.choice([(.02, .03), (.02, .035), (.03, .04), (.03, .02), (.04, .03), (.02, .04)])
    slag = form.split()[0]
    hel = lambda T: all(abs(a * 100 - round(a * 100)) < 1e-9 for a in T.avk1() + T.avk2())
    T = _tre(r, r1, r2, lik=form != "call ulik", filt=hel if form == "put prosent" else None)
    lav, hoy, midt = T.Sdd, T.Suu, min(T.Sud, T.Sdu)
    K2 = None
    if slag == "put":
        K = r.randrange(midt + 10, hoy + 1, 10) if form in ("put", "put renter", "put delta") else r.randrange(lav + 10, hoy, 10)
    elif slag == "call":
        K = r.randrange(lav, midt, 10) if form in ("call", "call lån") else r.randrange(lav + 10, hoy - 9, 10)
    elif slag == "straddle":
        K = r.randrange(lav + 10, hoy, 10)
    else:
        K, K2 = sorted(r.sample(range(lav + 10, hoy, 10), 2))
        if K2 - K < 20:
            raise Avvis("for liten avstand mellom kursene")
    Z, utb = _utbetalinger(T, slag, K, K2)
    if sum(z > 0 for z in Z) < 2:
        raise Avvis("for få utbetalinger")
    L = _L(T, Z, r1, r2)
    if L.Z < 4 or abs(L.o.D) > .97:
        raise Avvis("prisen er for liten eller opsjonen er alltid i pengene")

    if form == "put prosent":
        o, u = T.avk1(), T.avk2()
        q = (f"<p>A {navn} share costs {_k(T.S0)} today. In year 1 the price rises by {_pr(o[0])} or falls by {_pr(-o[1])}.</p>"
             f"<p>After a rise, it rises by {_pr(u[0])} or falls by {_pr(-u[1])} in year 2. After a fall, it rises by {_pr(u[2])} or falls by {_pr(-u[3])}. "
             f"The share pays no dividends and the risk-free rate is {_pr(r1)} per year.</p>")
    else:
        q = _intro(navn, T, r1, r2)
    reell = None
    if form == "put reell":
        p = r.choice([.6, .65, .7, .75, .8])
        reell = (p, p, p)
        q = q.replace("</p>", f" Analysts think that the price rises with a probability of {_pr(p)} each year.</p>", 1)
    navn2 = {"call": f"a European call with a strike of {_k(K)}", "put": f"a European put with a strike of {_k(K)}"}.get(slag)

    if form in ("put delta", "call lån"):
        n = L.o
        steg = (f"<p>Today's portfolio must be worth the same as the {slag} in both year-1 nodes. So you first need the {slag} price in the two nodes.</p>"
                f"<p><b>Step 1: the payoffs in year 2.</b> {utb}</p>"
                f"<p><b>Step 2: after a rise</b> (share price {_x(T.Su)}). {_nodetekst(L.u)}</p>"
                f"<p><b>Step 3: after a fall</b> (share price {_x(T.Sd)}). {_nodetekst(L.d)}</p>")
        if form == "put delta":
            q += (f"<p>You want to replicate {navn2} that expires in year 2.</p><p>How many shares does the replicating portfolio hold today for each put? "
                  "Use a minus sign if the shares are sold short.</p>")
            feller = [("That is Δ in the node after a fall. Today's Δ uses the two node values in year 1.", L.d.D),
                      ("That is Δ in the node after a rise. Today's Δ uses the two node values in year 1.", L.u.D),
                      ("You lost the minus sign. A put gains when the share price falls, so the portfolio is short shares.", -n.D),
                      ("You divided by today's share price. Divide by the difference between the two prices in year 1.", (n.Zu - n.Zd) / T.S0),
                      ("You used the payoffs you would get by exercising in year 1. A European put is worth its price in the node, not the exercise value.",
                       (_put(T.Su, K) - _put(T.Sd, K)) / (T.Su - T.Sd))]
            kort = f"<p><b>{tall(n.D, 3)} shares.</b> The put is worth {_x(n.Zu)} after a rise and {_x(n.Zd)} after a fall. {_dlinje(n, 5)}.</p>"
            full = steg + (f"<p><b>Step 4: today's Δ.</b> {_dlinje(n, 5)}. The portfolio is short {tall(-n.D, 3)} shares for each put.</p>"
                           f"<p><b>Check:</b> {_blinje(n, 5)}. The price is {_zlinje(n, 5)}, the same as with π.</p>{_figL(L)}"
                           "<p><b>Remember:</b> the portfolio must be adjusted in year 1. Δ is "
                           f"{_x(L.u.D, 4)} after a rise and {_x(L.d.D, 4)} after a fall.</p>")
            return sporsmal(q, _andel(r, n.D, feller, forst=2), kort, full, tall=tallsvar(enhet="shares", **AND_TOL),
                            hjelp=hjelp3("This is about today's Δ in a two-year tree. It is the number of shares in the replicating portfolio before the first move.",
                                         "Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>). Today Z<sub>u</sub> and Z<sub>d</sub> are the option prices in the two "
                                         "year-1 nodes.", HJELP_TOAAR[2]))
        q += f"<p>You want to replicate {navn2} that expires in year 2.</p><p>How much does the replicating portfolio borrow today for each call?</p>"
        if n.B >= -5:
            raise Avvis("for lite lån")
        feller = [("You did not discount. That is what you owe in year 1, not what you borrow today.", -n.B * n.q),
                  ("That is the value of the shares in the portfolio. The loan pays for only a part of it.", T.S0 * n.D),
                  ("That is the loan in the node after a rise. The portfolio is adjusted there, so today's loan is different.", -L.u.B),
                  ("That is what the call costs. The loan is the value of the shares minus this price.", n.Z),
                  ("You used today's share price. The loan is the value of the shares after a fall minus the call price there, discounted.",
                   (T.S0 * n.D - n.Zd) / n.q)]
        kort = f"<p><b>{_nok(-n.B)}.</b> {_dlinje(n, 5)}. {_blinje(n, 5)}.</p>"
        full = steg + (f"<p><b>Step 4: today.</b> {_dlinje(n, 5)}. {_blinje(n, 5)}. The minus sign means that you borrow {_x(-n.B)}.</p>"
                       f"<p><b>Check:</b> the price is {_zlinje(n, 5)}. With π: {_verdilinje(n)}.</p>{_figL(L)}"
                       "<p><b>Remember:</b> the replicating portfolio of a call is shares bought partly with a loan. That is why a call is riskier than the share.</p>")
        return sporsmal(q, _kr(r, -n.B, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL),
                        hjelp=hjelp3("This is about today's loan in the portfolio that replicates a call over two years.",
                                     "B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>). Today Z<sub>d</sub> is the option price in the node after a fall. A negative B is a loan.",
                                     HJELP_TOAAR[2]))

    if slag == "straddle":
        q += f"<p>You buy one European call and one European put. Both have a strike of {_k(K)} and expire in year 2.</p><p>What do they cost together today?</p>"
    elif slag == "callspread":
        q += (f"<p>You buy a European call with a strike of {_k(K)} and sell a European call with a strike of {_k(K2)}. Both expire in year 2.</p>"
              "<p>What does the position cost today?</p>")
    else:
        q += f"<p>What is the price today of {navn2} that expires in year 2?</p>"
    feller = []
    if reell:
        feller += _vanlige(L, "reell", reell=reell)
    if form == "put renter":
        feller += [("You used the first year's rate in both years. π and the discounting in year 2 need the second year's rate.", _L(T, Z, r1, r1).Z),
                   ("You used the second year's rate in both years. The step from year 1 to today needs the first year's rate.", _L(T, Z, r2, r2).Z)]
    if slag == "callspread":
        feller += [("You priced only the call you bought. The sold call takes away part of the payoff.", _L(T, [_call(s, K) for s in T.slutt], r1, r2).Z),
                   ("You added the price of the sold call. You receive money for it, so subtract it.",
                    _L(T, [_call(s, K) + _call(s, K2) for s in T.slutt], r1, r2).Z)]
    if slag == "straddle":
        feller += [("You priced the call alone. The put pays when the share price ends below the strike.", _L(T, [_call(s, K) for s in T.slutt], r1, r2).Z),
                   ("You priced the put alone. The call pays when the share price ends above the strike.", _L(T, [_put(s, K) for s in T.slutt], r1, r2).Z)]
    n_forst = len(feller) if feller else 2
    feller += _vanlige(L, "samme", "udisk", "en", "bytt", "likt", "S0")
    if slag in ("put", "call"):
        feller.append((FELLE["call" if slag == "put" else "put"], _L(T, [(_call if slag == "put" else _put)(s, K) for s in T.slutt], r1, r2).Z))
    feller = [(t, v) for t, v in feller if v > 0]
    start = ""
    if form == "put prosent":
        start = (f"<p><b>First the tree.</b> Year 1: {_x(T.S0)} × {_x(T.Su / T.S0)} = {_x(T.Su)} and {_x(T.S0)} × {_x(T.Sd / T.S0)} = {_x(T.Sd)}. "
                 f"Year 2: {_x(T.Suu)} and {_x(T.Sud)} after a rise, {_x(T.Sdu)} and {_x(T.Sdd)} after a fall.</p>")
    husk = {"put": "work backwards, one node at a time. Each node has its own share price and its own π.",
            "call": "work backwards, one node at a time. Each node has its own share price and its own π.",
            "put renter": "use the rate of the year you step back through, both in π and in the discounting.",
            "call ulik": "up then down does not have to end at the same price as down then up. Keep the four payoffs apart.",
            "straddle": "you can price a portfolio of options in one go. Add the payoffs in each state first.",
            "put prosent": "build the tree first. The percentages in year 2 apply to the price in the node, not to today's price.",
            "callspread": "a sold option is a negative payoff. Put it into the payoffs and price the sum once.",
            "put reell": "the replicating portfolio pays the same as the option in every state, so the real probabilities do not change its cost."}[form]
    full = ("<p>Start in year 2, where the payoffs are known. Then work backwards.</p>" + start
            + f"<p><b>Step 1: the payoffs in year 2.</b> {utb}</p>" + _steg3(L) + _figL(L) + _tabell3(L) + f"<p><b>Remember:</b> {husk}</p>")
    kort = _kortpris(L)
    if slag in ("straddle", "callspread"):
        kort = kort.replace("The option is worth", "The pair is worth")
    return sporsmal(q, _kr(r, L.Z, feller, forst=n_forst), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-node · verdien, Δ eller B i én bestemt node
# ---------------------------------------------------------------------------
def _nodesteg(n, hv, Sn):
    """Noden løst med Δ og B, kontrollert med π."""
    return (f"<p><b>Step 2: replicate from this node.</b> {_dlinje(n)}. {_blinje(n)}.</p>"
            f"<p><b>Step 3: the value.</b> {_zlinje(n)}.</p>"
            f"<p><b>Check with π.</b> {_nodetekst(n)}</p>")


HJELP_NODE = hjelp3(
    "This is about one node in the tree. Treat it as a one-year problem that starts from the share price in that node.",
    "Z = SΔ + B with Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>) and B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>). S is the share price in "
    "the node. S<sub>u</sub> and S<sub>d</sub> are the two prices that can follow it.",
    "<p><b>Step 1: find the node.</b> Mark the share price in the node and the two branches that leave it. Ignore the rest of the tree.</p>"
    "<p><b>Step 2: find the two payoffs</b> (or option values) at the end of these branches.</p>"
    "<p><b>Step 3: find Δ and B</b> for this step only.</p>"
    "<p><b>Step 4: find the value</b> with the share price in the node, or find π for the node and discount one year.</p>"
    "<p><b>Watch out:</b> today's share price and today's π do not belong in a year-1 node.</p>",
)


@_fam("tre-node", ["call u", "put d", "gitt pris", "put u delta", "put d itm", "call u lån", "gitt delta", "call u itm", "straddle d", "put d gevinst"],
      tittel="Value, Δ or B in one node", hjelp=HJELP_NODE)
def _(r, form):
    navn, rente = r.choice(AKSJE), _rente(r)
    T = _tre(r, rente, lik=r.random() < .8)
    slag, *rest = form.split()
    lav, hoy = T.Sdd, T.Suu
    if slag == "gitt":
        slag2 = r.choice(["call", "put"])
        K = r.randrange(lav + 10, hoy, 10)
        Z, _u = _utbetalinger(T, slag2, K)
        L0 = _L(T, Z, rente)
        a, b_ = rund(L0.Zu, 3), rund(L0.Zd, 3)
        if min(a, b_) < 3 or abs(a - b_) < 6:
            raise Avvis("nodeverdiene er for like eller for små")
        n = _N(T.S0, T.Su, T.Sd, a, b_, rente)
        q = (f"<p>A {navn} share costs {_k(T.S0)} today. In year 1 it costs {_k(T.Su)} or {_k(T.Sd)}. The risk-free rate is {_pr(rente)} per year.</p>"
             f"<p>A European {slag2} on the share expires in year 2. You have found that it is worth {_k(a)} in year 1 after a rise and {_k(b_)} after a fall.</p>")
        steg = ("<p>The last step backwards is a one-year problem. The two values in year 1 play the role of payoffs. You do not need the prices in year 2 any more.</p>")
        if rest[0] == "pris":
            q += f"<p>What is the {slag2} worth today?</p>"
            uten = (T.S0 - T.Sd) / (T.Su - T.Sd)
            feller = [("You discounted two years. The values are already in year 1, so one year remains.", n.Z / n.q),
                      ("You did not discount. The two values are amounts in year 1.", n.Z * n.q),
                      ("You swapped π and 1 − π. π belongs to the state where the share price rises.", ((1 - n.pi) * a + n.pi * b_) / n.q),
                      ("You gave the two nodes the same weight. The weights are π and 1 − π.", (a + b_) / 2 / n.q),
                      ("You left the interest out of π. The share price must first grow with the risk-free rate.", (uten * a + (1 - uten) * b_) / n.q)]
            kort = f"<p><b>{_nok(n.Z)}.</b> {_pilinje(n)}. {_verdilinje(n)}.</p>"
            full = steg + (f"<p><b>Step 1: find π for the first year.</b> {_pilinje(n)}.</p><p><b>Step 2: the price.</b> {_verdilinje(n)}.</p>"
                           f"<p><b>Check with Δ and B.</b> {_dlinje(n, 5)}. {_blinje(n, 5)}. Price: {_zlinje(n, 5)}.</p>"
                           "<p><b>Remember:</b> each step back is one discounting. The year-1 values are already discounted from year 2.</p>")
            return sporsmal(q, _kr(r, n.Z, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))
        minus = " Use a minus sign if the shares are sold short." if n.D < 0 else ""
        q += f"<p>How many shares does the replicating portfolio hold today for each {slag2}?{minus}</p>"
        feller = [("You divided by today's share price. Divide by the difference between the two share prices in year 1.", (a - b_) / T.S0),
                  ("That is the risk-neutral probability of a rise, not a number of shares.", n.pi),
                  ("You used the payoffs you would get by exercising in year 1. A European option is worth its price in the node.",
                   ((_call if slag2 == "call" else _put)(T.Su, K) - (_call if slag2 == "call" else _put)(T.Sd, K)) / (T.Su - T.Sd))]
        if n.D < 0:
            feller = [("You lost the minus sign. A put gains when the share price falls, so the portfolio is short shares.", -n.D)] + feller
        else:
            feller = [("You added the two values. Δ uses the difference between them.", (a + b_) / (T.Su - T.Sd)),
                      ("You divided the value after a rise by the share price after a rise. Δ compares the two states.", a / T.Su)] + feller
        kort = f"<p><b>{tall(n.D, 3)} shares.</b> {_dlinje(n, 5)}.</p>"
        full = steg + (f"<p><b>Step 1: find Δ.</b> {_dlinje(n, 5)}.</p>"
                       f"<p><b>Step 2: find B.</b> {_blinje(n, 5)}.</p><p><b>Step 3: the price today.</b> {_zlinje(n, 5)}.</p>"
                       f"<p><b>Check with π.</b> {_nodetekst(n)}</p>"
                       "<p><b>Remember:</b> today's Δ uses the option values and the share prices in year 1. The Δ values in the year-1 nodes are other numbers.</p>")
        return sporsmal(q, _andel(r, n.D, feller, forst=2), kort, full, tall=tallsvar(enhet="shares", **AND_TOL))

    opp = rest[0] == "u"
    a, b_ = (T.Suu, T.Sud) if opp else (T.Sdu, T.Sdd)
    if form in ("put d itm", "call u itm"):
        K = r.randrange(a + 10, a + 51, 10) if slag == "put" else r.randrange(max(20, b_ - 50), b_, 10)
    elif slag == "put":
        K = r.randrange(b_ + 10, a + 1, 10)
    else:
        K = r.randrange(b_ + (10 if slag == "straddle" else 0), a, 10)
    Z, utb = _utbetalinger(T, slag, K)
    L = _L(T, Z, rente)
    n, annen = (L.u, L.d) if opp else (L.d, L.u)
    hv, Sn = ("rises", T.Su) if opp else ("falls", T.Sd)
    if n.Z < 3:
        raise Avvis("for liten verdi")
    q = _intro(navn, T, rente)
    ting = {"call": f"A European call with a strike of {_k(K)} expires in year 2.", "put": f"A European put with a strike of {_k(K)} expires in year 2.",
            "straddle": f"You hold a European call and a European put. Both have a strike of {_k(K)} and expire in year 2."}[slag]
    zu, zd = (Z[0], Z[1]) if opp else (Z[2], Z[3])
    if slag == "straddle":
        utb1 = f"At {_x(a)} the call pays {_x(a - K)}. At {_x(b_)} the put pays {_x(K - b_)}."
    elif slag == "call":
        utb1 = f"The call pays {_x(zu)} at a share price of {_x(a)} and {_x(zd)} at {_x(b_)}."
    else:
        utb1 = f"The put pays {_x(zu)} at a share price of {_x(a)} and {_x(zd)} at {_x(b_)}."
    steg1 = (f"<p>Treat the node as a one-year problem that starts at a share price of {_x(Sn)}. The rest of the tree does not matter.</p>"
             f"<p><b>Step 1: the two payoffs that can follow.</b> {utb1}</p>")
    vv = lambda p: (p * zu + (1 - p) * zd) / n.q
    if rest[-1] == "delta":
        q += (f"<p>{ting} The share price {hv} to {_k(Sn)} in year 1.</p><p>How many shares must the replicating portfolio hold then for each {slag}? "
              "Use a minus sign if the shares are sold short.</p>")
        if abs(n.D) > .99 or abs(n.D) < .05:
            raise Avvis("for lett Δ")
        feller = [("That is Δ today, before the first move. The portfolio is adjusted in year 1.", L.o.D),
                  (f"That is Δ in the other year-1 node, after a {'fall' if opp else 'rise'}.", annen.D),
                  ("You lost the minus sign. A put gains when the share price falls, so the portfolio is short shares.", -n.D),
                  ("You divided by the share price in the node. Divide by the difference between the two prices that can follow.", (zu - zd) / Sn),
                  ("You divided by today's share price. Divide by the difference between the two prices that can follow.", (zu - zd) / T.S0)]
        kort = f"<p><b>{tall(n.D, 3)} shares.</b> {_dlinje(n)}, with the payoffs and prices that can follow {_x(Sn)}.</p>"
        full = steg1 + _nodesteg(n, hv, Sn) + (f"<p><b>Compare:</b> today Δ is {_x(L.o.D, 4)}. After a {'fall' if opp else 'rise'} it is {_x(annen.D, 4)}. The portfolio must be adjusted "
                                               "after every move.</p><p><b>Remember:</b> Δ belongs to a node. A new node gives a new Δ.</p>")
        return sporsmal(q, _andel(r, n.D, feller, forst=2), kort, full, tall=tallsvar(enhet="shares", **AND_TOL))
    if rest[-1] == "lån":
        if n.B > -5 or abs(n.D) > .99:
            raise Avvis("for lite lån")
        q += f"<p>{ting} The share price {hv} to {_k(Sn)} in year 1.</p><p>How large is the loan in the replicating portfolio then, for each call?</p>"
        feller = [("You did not discount. That is what you owe in year 2.", -n.B * n.q),
                  ("That is the loan today, before the first move. The portfolio is adjusted in year 1.", -L.o.B),
                  ("That is the value of the shares in the portfolio. The loan pays for only a part of it.", Sn * n.D),
                  ("That is the value of the call in this node: the shares minus the loan.", n.Z),
                  ("You used the share price in the node. The loan is repaid with the shares after a fall, so use the lower price in year 2.", Sn * n.D / n.q)]
        kort = f"<p><b>{_nok(-n.B)}.</b> {_dlinje(n)}. {_blinje(n)}.</p>"
        full = steg1 + _nodesteg(n, hv, Sn) + ("<p><b>Read the sign:</b> B is negative, so the portfolio has borrowed that amount.</p>"
                                               f"<p><b>Remember:</b> if the share price ends at {_x(b_)}, "
                                               + ("the call pays nothing and the shares are worth exactly what you owe." if zd == 0 else
                                                  "the shares are worth what you owe plus the payoff of the call.") + "</p>")
        return sporsmal(q, _kr(r, -n.B, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))
    feller = [("You used today's π. The moves from this node are different, so the node has its own π.", vv(L.o.pi)),
              ("You used today's share price. Use the share price in the node.", T.S0 * n.D + n.B),
              ("You did not discount. The payoffs come one year after this node.", n.Z * n.q),
              ("You swapped π and 1 − π. π belongs to the state where the share price rises.", vv(1 - n.pi)),
              ("You gave the two payoffs the same weight. The weights are π and 1 − π in this node.", vv(.5)),
              (f"That is the value in the other year-1 node, after a {'fall' if opp else 'rise'}.", annen.Z)]
    if slag != "straddle" and (Sn - K if slag == "call" else K - Sn) > 0:
        feller[1:1] = [("That is what you would get by exercising in year 1. A European option can only be exercised when it expires.", abs(Sn - K))]
    if form == "put d gevinst":
        pris = rund(L.Z, 3)
        q += (f"<p>{ting} You buy it today for {_k(pris)}, which is its fair price. The share price then {hv} to {_k(Sn)} in year 1 and you sell the put at its fair price.</p>"
              "<p>What is your profit?</p>")
        svar = n.Z - pris
        if svar < 3:
            raise Avvis("for liten gevinst")
        feller = [("That is what you sell the put for. Subtract what you paid.", n.Z),
                  ("You used the exercise value in year 1. A European put is sold at its price in the node.", _put(Sn, K) - pris),
                  ("You did not discount the payoffs in year 2 back to year 1.", n.Z * n.q - pris),
                  ("You used today's π in the node. The moves from this node are different.", vv(L.o.pi) - pris),
                  ("You used the average of the two payoffs that can follow. The weights are π and 1 − π. The result is also discounted.", (zu + zd) / 2 - pris)]
        feller = [(t, v) for t, v in feller if v > 0]
        _stem(rund(n.Z, 3) - pris, svar)
        kort = f"<p><b>{_nok(svar)}.</b> In the node the put is worth {_x(n.Z)}. You paid {_x(pris)}.</p>"
        full = steg1 + _nodesteg(n, hv, Sn) + (f"<p><b>Step 4: the profit.</b> {_x(n.Z)} − {_x(pris)} = {_x(svar)}.</p>"
                                               f"<p><b>Remember:</b> before it expires, an option is worth its price in the node. For a European put that is not the same as the strike minus "
                                               "the share price.</p>")
        return sporsmal(q, _kr(r, svar, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))
    q += f"<p>{ting} The share price {hv} to {_k(Sn)} in year 1.</p><p>What {f'is the {slag}' if slag != 'straddle' else 'are the two options together'} worth then?</p>"
    kort = f"<p><b>{_nok(n.Z)}.</b> {_dlinje(n)}. {_blinje(n)}. {_zlinje(n)}.</p>"
    if form == "put d itm":
        slutt = (f"<p><b>Shortcut:</b> the put is exercised in both states, so it is a sure sale at {_x(K)} in one year. Its value is {_x(K)}/{_x(n.q)} − {_x(Sn)} = {_x(n.Z)}.</p>"
                 "<p><b>Remember:</b> a put that is sure to be exercised has Δ = −1. It is worth the present value of the strike minus the share price.</p>")
        _stem(K / n.q - Sn, n.Z)
    elif form == "call u itm":
        slutt = (f"<p><b>Shortcut:</b> the call is exercised in both states, so you own the share and owe {_x(K)} in one year. Its value is {_x(Sn)} − {_x(K)}/{_x(n.q)} = {_x(n.Z)}.</p>"
                 "<p><b>Remember:</b> a call that is sure to be exercised has Δ = 1. It is worth the share price minus the present value of the strike.</p>")
        _stem(Sn - K / n.q, n.Z)
    else:
        slutt = "<p><b>Remember:</b> a node is a small one-year tree. Use its own share price, its own two payoffs and one year of discounting.</p>"
    full = steg1 + _nodesteg(n, hv, Sn) + slutt
    return sporsmal(q, _kr(r, n.Z, [(t, v) for t, v in feller if v > 0], forst=2), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# baneavhengige kontrakter: felles hjelpere
# ---------------------------------------------------------------------------
STI = ["Up, up", "Up, down", "Down, up", "Down, down"]
STIORD = ["rises in both years", "rises in year 1 and falls in year 2", "falls in year 1 and rises in year 2", "falls in both years"]


def _tilstand(kol):
    """Tilstandstabellen: én rad per sti. kol = [(overskrift, [fire verdier])]."""
    return _tab(["Path"] + [h for h, _ in kol], [[STI[i]] + [v[i] if isinstance(v[i], str) else _x(v[i]) for _, v in kol] for i in range(4)])


def _pluss(a, b):
    """To ledd som skal legges sammen, slik de står på papiret: 30 + 15 eller 0 − 5."""
    return f"{_x(a)} + {_x(b)}" if b >= 0 else f"{_x(a)} − {_x(-b)}"


def _maks(sti):
    return max(sti)


def _snitt(sti):
    return sum(sti) / len(sti)


def _stiZ(T, regel, slag):
    """Utbetalingen på de fire stiene når innløsningskursen er regel(sti)."""
    f = {"call": _call, "put": _put, "straddle": lambda S, K: abs(S - K)}[slag]
    return [f(s[2], regel(s)) for s in T.stier]


def _pene(xs, d=3):
    if any(abs(x - rund(x, d)) > 1e-9 for x in xs):
        raise Avvis("for mange desimaler")


HJELP_MAKS = hjelp3(
    "This is about an option whose strike depends on the highest share price along the way. The pricing is the same as before. Only the payoffs are new.",
    "The strike is a fixed percentage of the highest price in years 0, 1 and 2. Call: max(S − K, 0). Put: max(K − S, 0). Then Z = (πZ<sub>u</sub> + (1 − π)Z<sub>d</sub>)/(1 + r<sub>f</sub>) "
    "in each node, or Δ and B.",
    "<p><b>Step 1: write down the four paths.</b> Up then down and down then up are different paths, even when they end at the same price.</p>"
    "<p><b>Step 2: find the highest price on each path.</b> Include today, year 1 and year 2.</p>"
    "<p><b>Step 3: find the strike and the payoff</b> on each path.</p>"
    "<p><b>Step 4: price backwards,</b> one node at a time.</p>"
    "<p><b>Watch out:</b> the highest price belongs to a path, not to the whole tree.</p>",
)


# ---------------------------------------------------------------------------
# tre-maks · innløsningskursen er en andel av høyeste kurs
# ---------------------------------------------------------------------------
@_fam("tre-maks", ["put pris", "put sti", "call node", "put node", "straddle pris", "call pris", "spread node", "lookback pris", "put pris2", "spread pris"],
      tittel="Strike as a percentage of the highest price", hjelp=HJELP_MAKS)
def _(r, form):
    navn, rente = r.choice(AKSJE), _rente(r)
    slag, hva = form.split()
    a = 1.0 if slag == "lookback" else r.choice([.75, .8, .85, .9] if slag in ("put",) else [.75, .75, .8, .7] if slag in ("call", "straddle") else [.75, .8, .85])
    a2 = r.choice([.5, .6]) if slag == "spread" else None
    T = _tre(r, rente, lik=r.random() < .75)
    typ = {"spread": "put", "lookback": "put"}.get(slag, slag)
    M = [_maks(s) for s in T.stier]
    K = [a * m for m in M]
    Z = _stiZ(T, lambda s: a * _maks(s), typ)
    if a2:
        Z2 = _stiZ(T, lambda s: a2 * _maks(s), "put")
        Z = [x - y for x, y in zip(Z, Z2)]
        if sum(z > 0 for z in Z2) < 1:
            raise Avvis("den solgte opsjonen betaler aldri")
    _pene(K + Z, 2)
    if len(set(M)) < 3:
        raise Avvis("for lik høyeste kurs på stiene")
    L = _L(T, Z, rente)
    pr = _pr(a) if slag != "lookback" else ""
    q = _intro(navn, T, rente)
    regel = {"lookback": "A European put expires in year 2. Its strike is the highest share price in years 0, 1 and 2.",
             "straddle": f"You buy a European call and a European put that expire in year 2. The strike of both is {pr} of the highest share price in years 0, 1 and 2.",
             "spread": (f"You buy one European put and sell another. Both expire in year 2. The strike is {pr} of the highest share price in years 0, 1 and 2 for the put you buy "
                        f"and {_pr(a2) if a2 else ''} for the put you sell.")}.get(
                 slag, f"A European {slag} expires in year 2. Its strike is {pr} of the highest share price in years 0, 1 and 2.")
    ting = {"straddle": "the two options", "spread": "the position", "lookback": "the put"}.get(slag, f"the {slag}")
    bare = lambda regel_: _stiZ(T, regel_, typ)      # samme kontrakt med en gal innløsningskurs

    # ---------- utbetalingen på én sti ----------
    if hva == "sti":
        i = r.choice([1, 2, 3])
        s, m = T.stier[i], M[i]
        svar = K[i] - s[2]
        if svar < 4:
            raise Avvis("puten betaler ikke på stien")
        q += f"<p>{regel}</p><p>How much does the put pay in year 2 if the share price {STIORD[i]}?</p>"
        kand = [("You left the highest price as the strike. The strike is only a percentage of it.", m - s[2]),
                ("You used a percentage of today's price. The highest price on the path is higher.", a * s[0] - s[2] if m > s[0] else None),
                ("You used the highest price in the whole tree. Only the prices on this path count.", a * T.Suu - s[2]),
                ("You used a percentage of the price in year 1. The highest price on the path is another one.", a * s[1] - s[2] if m > s[1] else None),
                ("You left out today's price. The highest price includes year 0.", a * max(s[1:]) - s[2] if m == s[0] and max(s[1:]) < m else None),
                ("You took the average price instead of the highest price.", a * _snitt(s) - s[2]),
                ("That is the strike. The put pays the strike minus the share price in year 2.", K[i]),
                ("You used the share price in year 1. The put pays the strike minus the share price in year 2.", K[i] - s[1])]
        kand = [(t, v) for t, v in kand if v is not None and v > 0]
        kort = f"<p><b>{_nok(svar)}.</b> The highest price on the path is {_x(m)}. {_x(a)} × {_x(m)} − {_x(s[2])}.</p>"
        full = ("<p>The strike is decided by the path. Two paths can end at the same share price and still pay different amounts.</p>"
                f"<p><b>Step 1: follow the path.</b> The prices are {_x(s[0])}, {_x(s[1])} and {_x(s[2])}. The highest is {_x(m)}.</p>"
                f"<p><b>Step 2: find the strike.</b> {_x(a)} × {_x(m)} = {_x(K[i])}.</p>"
                f"<p><b>Step 3: find the payoff.</b> {_x(K[i])} − {_x(s[2])} = {_x(svar)}.</p>"
                "<p><b>All four paths:</b> this is the table you should start with on the exam.</p>" + _tilstand([("Highest", M), ("Strike", K), ("Payoff", Z)])
                + "<p><b>Remember:</b> include year 0. After a fall in year 1, today's price is often the highest one.</p>")
        return sporsmal(q, _kr(r, svar, kand, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    kol = [("Highest", M), ("Strike", K), ("Payoff", Z)]
    if slag == "spread":
        kol = [("Strikes", [f"{_x(k)} / {_x(a2 * m)}" for k, m in zip(K, M)]), ("Payoffs", [f"{_x(z + y)} − {_x(y)}" for z, y in zip(Z, Z2)]), ("Sum", Z)]
        utb = ("<p><b>Step 1: the state table.</b> The highest prices are " + _og(_x(m) for m in M) + ". The put you sell counts with a minus sign.</p>")
    elif slag == "straddle":
        utb = "<p><b>Step 1: the state table.</b> Above the strike the call pays. Below it the put pays.</p>"
    else:
        utb = "<p><b>Step 1: the state table.</b> Find the highest price on each path, then the strike and the payoff.</p>"
    utb += _tilstand(kol)

    # ---------- verdien i én node ----------
    if hva == "node":
        opp = slag == "call"
        n, annen, i = (L.u, L.d, 0) if opp else (L.d, L.u, 2)
        Sn, hv = (T.Su, "rises") if opp else (T.Sd, "falls")
        if n.Z < 3 or min(n.Zu, n.Zd) == max(n.Zu, n.Zd) or abs(n.D) > .99:
            raise Avvis("for lett node")
        if slag == "spread" and Z2[2] == Z2[3] == 0:
            raise Avvis("den solgte opsjonen betaler ikke her")
        q += f"<p>{regel} The share price {hv} to {_k(Sn)} in year 1.</p><p>What {'is' if slag != 'straddle' else 'are'} {ting} worth then?</p>"

        def med(regel_, regel2=None):
            z = bare(regel_)
            if a2:
                z = [x - y for x, y in zip(z, _stiZ(T, regel2, "put"))]
            m = _N(n.S, n.Su, n.Sd, z[i], z[i + 1], rente)
            return m.Z
        feller = []
        if slag == "spread":
            feller.append(("You priced only the put you bought. The put you sold takes away part of the payoff.", _N(n.S, n.Su, n.Sd, Z[2] + Z2[2], Z[3] + Z2[3], rente).Z))
            feller.append(("You added the put you sold. Its payoff is something you pay, so subtract it.", _N(n.S, n.Su, n.Sd, Z[2] + 2 * Z2[2], Z[3] + 2 * Z2[3], rente).Z))
        feller += [("You used the same strike on both paths, a percentage of today's price. The highest price can be another one.", med(lambda s: a * s[0], lambda s: (a2 or 0) * s[0])),
                   ("You left out today's price when you looked for the highest one. Year 0 counts too.", med(lambda s: a * max(s[1:]), lambda s: (a2 or 0) * max(s[1:]))),
                   ("You stopped in year 1 when you looked for the highest price. Year 2 counts too.", med(lambda s: a * max(s[:2]), lambda s: (a2 or 0) * max(s[:2]))),
                   ("You used the highest price in the whole tree. Only the prices on each path count.", med(lambda s: a * T.Suu, lambda s: (a2 or 0) * T.Suu)),
                   ("You used the highest price itself as the strike. The strike is only a percentage of it.", med(_maks, lambda s: (a2 or 0) * max(s)) if not a2 else None),
                   ("You used today's π. The moves from this node are different, so the node has its own π.", (L.o.pi * n.Zu + (1 - L.o.pi) * n.Zd) / n.q),
                   ("You did not discount. The payoffs come one year after this node.", n.Z * n.q),
                   (f"That is the value in the other year-1 node, after a {'fall' if opp else 'rise'}.", annen.Z)]
        feller = [(t, v) for t, v in feller if v is not None and v > 0]
        kort = (f"<p><b>{_nok(n.Z)}.</b> From this node the payoffs are {_x(n.Zu)} and {_x(n.Zd)}. {_pilinje(n)}. {_verdilinje(n)}.</p>")
        full = ("<p>The rule changes only the payoffs. Once you have them, the node is an ordinary one-year problem.</p>" + utb
                + f"<p><b>Step 2: the node.</b> After a {'rise' if opp else 'fall'} only the {'first' if opp else 'last'} two paths are left. Their payoffs are {_x(n.Zu)} and {_x(n.Zd)}.</p>"
                f"<p><b>Step 3: Δ and B.</b> {_dlinje(n)}. {_blinje(n)}. Value: {_zlinje(n)}.</p>"
                f"<p><b>Check with π.</b> {_nodetekst(n)}</p>"
                "<p><b>Remember:</b> year 0, year 1 and year 2 all count when you look for the highest price.</p>")
        return sporsmal(q, _kr(r, n.Z, feller, forst=2 if slag == "spread" else 1), kort, full, tall=tallsvar(**KR_TOL))

    # ---------- prisen i dag ----------
    if L.Z < 4 or max(Z) < 10 or sum(z != 0 for z in Z) < 2 or L.u.Zu == L.u.Zd != 0 or Z[1] == Z[2] or abs(L.Zu - L.Zd) < 1:
        raise Avvis("for lett eller for liten pris")
    if slag in ("put", "lookback", "spread") and Z.count(0) < 2:
        raise Avvis("for mange utbetalinger til fire minutter")
    q += f"<p>{regel}</p><p>What {'do' if slag == 'straddle' else 'does'} {ting} cost {'together ' if slag == 'straddle' else ''}today?</p>"

    def pris(regel_, regel2=None):
        z = bare(regel_)
        if a2:
            z = [x - y for x, y in zip(z, _stiZ(T, regel2, "put"))]
        return _L(T, z, rente).Z
    feller = []
    if slag == "spread":
        feller += [("You priced only the put you bought. The put you sold takes away part of the payoff.", _L(T, [x + y for x, y in zip(Z, Z2)], rente).Z)]
    if slag == "straddle":
        feller += [("You priced the call alone. The put pays when the share price ends below the strike.", _L(T, _stiZ(T, lambda s: a * max(s), "call"), rente).Z)]
    fast_ = "today's price" if slag != "lookback" else "today's price, which is an ordinary put"
    feller += [(f"You used one strike on all paths, {'a percentage of ' if slag != 'lookback' else ''}{fast_}. The strike follows the highest price on each path.",
                pris(lambda s: a * s[0], lambda s: (a2 or 0) * s[0])),
               ("You left out today's price when you looked for the highest one. Year 0 counts too.", pris(lambda s: a * max(s[1:]), lambda s: (a2 or 0) * max(s[1:]))),
               ("You stopped in year 1 when you looked for the highest price. Year 2 counts too.", pris(lambda s: a * max(s[:2]), lambda s: (a2 or 0) * max(s[:2]))),
               ("You gave the two middle paths the same payoff. They end at the same price, but their highest prices are different.", _L(T, [Z[0], Z[1], Z[1], Z[3]], rente).Z),
               ("You used the highest price in the whole tree on every path. Only the prices on each path count.", pris(lambda s: a * T.Suu, lambda s: (a2 or 0) * T.Suu))]
    feller += _vanlige(L, "samme", "en", "udisk", "bytt")
    if slag == "put":
        feller.append(("You used the highest price itself as the strike. The strike is only a percentage of it.", pris(_maks)))
    feller = [(t, v) for t, v in feller if v > 0]
    if T.Sud != T.Sdu:
        feller = [(t, v) for t, v in feller if "two middle paths" not in t]
    kort = _kortpris(L).replace("The option is", {"straddle": "The pair is", "spread": "The position is"}.get(slag, f"The {typ} is"))
    husk = {"put": "the rule only decides the payoffs. After the state table, the tree is priced as always.",
            "call": "a high price along the way lifts the strike, so the rule makes the call cheaper than one with a strike fixed at the same percentage of today's price.",
            "straddle": "one of the two options pays on almost every path. Add the payoffs first and price the sum once.",
            "spread": "a sold option is a negative payoff. The two strikes follow the same highest price.",
            "lookback": "this put pays the distance down from the highest price. The strike is never below today's price, so the put costs more than an ordinary put with today's price as the strike."}[slag]
    full = ("<p>The rule changes only the payoffs. Write one row per path, then price backwards as usual.</p>" + utb + _steg3(L) + _figL(L)
            + _tabell3(L) + f"<p><b>Remember:</b> {husk}</p>")
    return sporsmal(q, _kr(r, L.Z, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-snitt · gjennomsnittskursen som innløsningskurs eller sluttkurs
# ---------------------------------------------------------------------------
HJELP_SNITT = hjelp3(
    "This is about an option that uses the average share price along the way. The average replaces either the strike or the final share price.",
    "The average from year 0 to year 2 is (S<sub>0</sub> + S<sub>1</sub> + S<sub>2</sub>)/3. Average as strike: a call pays S<sub>2</sub> minus the average and a put pays the average "
    "minus S<sub>2</sub>, never below 0.",
    "<p><b>Step 1: read the rule.</b> Is the average the strike, or does it replace the share price in year 2?</p>"
    "<p><b>Step 2: find the average on each path.</b> Add the prices in years 0, 1 and 2 and divide by three.</p>"
    "<p><b>Step 3: find the payoff on each path.</b> It is never below 0.</p>"
    "<p><b>Step 4: price backwards,</b> one node at a time.</p>"
    "<p><b>Watch out:</b> the average belongs to a path. Up then down and down then up have different averages.</p>",
)


@_fam("tre-snitt", ["put sti", "call node", "put node", "fast node", "call sti", "put pris", "fast pris", "call pris"],
      tittel="Average price as strike", hjelp=HJELP_SNITT)
def _(r, form):
    navn, rente = r.choice(AKSJE), _rente(r)
    slag, hva = form.split()
    hele = lambda T: all(sum(s) % 3 == 0 for s in T.stier)
    T = _tre(r, rente, lik=r.random() < .5, filt=hele, avst=_TRE)
    A = [_snitt(s) for s in T.stier]
    fast = None
    if slag == "fast":
        fast = r.randrange(T.Sdd + 20, T.Suu - 20, 10)
        Z = [_call(a, fast) for a in A]
    else:
        Z = _stiZ(T, _snitt, slag)
    q = _intro(navn, T, rente)
    regel = (f"An Asian option pays the average share price in years 0, 1 and 2 minus {_k(fast or 0)}, but never less than 0. The payment comes in year 2." if fast else
             f"A European {slag} expires in year 2. Its strike is the average share price in years 0, 1 and 2.")
    pay = lambda snitt: [_call(snitt(s), fast) if fast else (_call if slag == "call" else _put)(s[2], snitt(s)) for s in T.stier]
    gale = [("You left year 0 out of the average. Today's price counts too.", lambda s: (s[1] + s[2]) / 2),
            ("You left year 1 out of the average. All three prices count.", lambda s: (s[0] + s[2]) / 2),
            ("You stopped the average in year 1. The price in year 2 counts too.", lambda s: (s[0] + s[1]) / 2)]

    if hva == "sti":
        i = r.choice([1, 2, 3]) if slag == "put" else r.choice([0, 2])
        s = T.stier[i]
        if Z[i] < 5:
            raise Avvis("betalingen er for liten")
        svar = Z[i]
        q += f"<p>{regel}</p><p>How much does the {slag} pay in year 2 if the share price {STIORD[i]}?</p>"
        feller = [(t, pay(g)[i]) for t, g in gale]
        if any(abs(v - svar) < .15 for _t, v in feller):
            raise Avvis("et feil snitt gir samme svar")
        feller += [("That is the average, which is the strike. The payoff is the difference between the strike and the share price in year 2.", A[i]),
                   ("You used today's price as the strike. The strike is the average along the path.", abs(s[2] - s[0])),
                   ("You used the price in year 1 as the strike. The strike is the average along the path.", abs(s[2] - s[1])),
                   ("You used the highest price as the strike. This contract uses the average.", abs(s[2] - max(s)) if max(s) != s[2] else None)]
        feller = [(t, v) for t, v in feller if v is not None and v > 0]
        regn = f"{_x(A[i])} − {_x(s[2])}" if slag == "put" else f"{_x(s[2])} − {_x(A[i])}"
        kort = f"<p><b>{_nok(svar)}.</b> The average is ({_x(s[0])} + {_x(s[1])} + {_x(s[2])})/3 = {_x(A[i])}. {regn}.</p>"
        full = ("<p>The strike is not known today. It is decided by the whole path, so first follow the path and then find the payoff.</p>"
                f"<p><b>Step 1: the prices on the path.</b> {_x(s[0])}, {_x(s[1])} and {_x(s[2])}.</p>"
                f"<p><b>Step 2: the average.</b> ({_x(s[0])} + {_x(s[1])} + {_x(s[2])})/3 = {_x(A[i])}. This is the strike.</p>"
                f"<p><b>Step 3: the payoff.</b> A {slag} pays {'the share price minus the strike' if slag == 'call' else 'the strike minus the share price'}: {regn} = {_x(svar)}.</p>"
                "<p><b>All four paths:</b></p>" + _tilstand([("Average", A), ("Payoff", Z)])
                + "<p><b>Remember:</b> three prices, so divide by three. Year 0 is one of them.</p>")
        return sporsmal(q, _kr(r, svar, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    L = _L(T, Z, rente)
    ting = "option" if fast else slag
    tab = _tilstand([("Average", A), ("Payoff", Z)])
    if fast:
        tekst1 = f"The average replaces the share price in year 2. The payoff is the average minus {_x(fast)}, or 0."
    else:
        tekst1 = "The average is the strike. The payoff is " + ("the share price in year 2 minus the average, or 0." if slag == "call" else "the average minus the share price in year 2, or 0.")

    if hva == "node":
        opp = form in ("call node", "fast node")
        n, annen, i = (L.u, L.d, 0) if opp else (L.d, L.u, 2)
        Sn, hv = (T.Su, "rises") if opp else (T.Sd, "falls")
        if n.Z < 4 or abs(n.D) > .99 or abs(n.D) < .05:
            raise Avvis("for lett node")
        _pene([n.Zu, n.Zd])
        q += f"<p>{regel} The share price {hv} to {_k(Sn)} in year 1.</p><p>What is the {ting} worth then?</p>"
        med = lambda g: _N(n.S, n.Su, n.Sd, pay(g)[i], pay(g)[i + 1], rente).Z
        feller = [(t, med(g)) for t, g in gale]
        if any(abs(v - n.Z) < .15 for _t, v in feller):
            raise Avvis("et feil snitt gir samme svar")
        feller += [("You used today's π. The moves from this node are different, so the node has its own π.", (L.o.pi * n.Zu + (1 - L.o.pi) * n.Zd) / n.q),
                   ("You did not discount. The payoffs come one year after this node.", n.Z * n.q),
                   ("You used today's price as the strike. The strike is the average along the path.", med(lambda s: s[0])) if not fast else
                   ("You used the share price in year 2 instead of the average. This is an ordinary call.", _N(n.S, n.Su, n.Sd, _call(n.Su, fast), _call(n.Sd, fast), rente).Z)]
        feller = [(t, v) for t, v in feller if v > 0]
        kort = f"<p><b>{_nok(n.Z)}.</b> From this node the payoffs are {_x(n.Zu)} and {_x(n.Zd)}. {_pilinje(n)}. {_verdilinje(n)}.</p>"
        s1, s2 = T.stier[i], T.stier[i + 1]
        full = (f"<p>{tekst1} After that, the node is an ordinary one-year problem.</p>"
                f"<p><b>Step 1: the two paths from this node.</b> ({_x(s1[0])} + {_x(s1[1])} + {_x(s1[2])})/3 = {_x(A[i])} and ({_x(s2[0])} + {_x(s2[1])} + {_x(s2[2])})/3 = {_x(A[i + 1])}. "
                f"The payoffs are {_x(n.Zu)} and {_x(n.Zd)}.</p>"
                f"<p><b>Step 2: find π in the node.</b> {_pilinje(n)}.</p>"
                f"<p><b>Step 3: the value.</b> {_verdilinje(n)}.</p>"
                f"<p><b>Check with Δ and B.</b> The replicating portfolio holds {_x(n.D, 4)} shares and has {_x(n.B)} in the risk-free asset. At a share price of {_x(Sn)} it costs the same.</p>"
                "<p><b>Remember:</b> the average changes the payoffs only. Δ, B and π are found as always.</p>")
        return sporsmal(q, _kr(r, n.Z, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    if L.Z < 4 or sum(z > 0 for z in Z) < 2 or L.u.Zu == L.u.Zd or Z[1] == Z[2]:
        raise Avvis("for lett pris")
    if Z.count(0) < 1:
        raise Avvis("for mange utbetalinger")
    q += f"<p>{regel}</p><p>What does the {ting} cost today?</p>"
    feller = [(t, _L(T, pay(g), rente).Z) for t, g in gale]
    if any(abs(v - L.Z) < .15 for _t, v in feller):
        raise Avvis("et feil snitt gir samme svar")
    feller += _vanlige(L, "samme", "en", "udisk", "bytt")
    feller.append(("You used today's price as the strike on every path. The strike is the average along the path.", _L(T, pay(lambda s: s[0]), rente).Z) if not fast else
                  ("You used the share price in year 2 instead of the average. This is an ordinary call.", _L(T, [_call(x, fast) for x in T.slutt], rente).Z))
    feller = [(t, v) for t, v in feller if v > 0]
    full = ("<p>The rule changes only the payoffs. Write one row per path, then price backwards as usual.</p>"
            f"<p><b>Step 1: the state table.</b> {tekst1}</p>" + tab + _steg3(L) + _figL(L) + _tabell3(L)
            + "<p><b>Remember:</b> " + ("averages move less than the final share price, so an option on the average is usually cheaper than an ordinary one." if fast else
                                        "the average belongs to the path. Year 0 counts, so there are three prices to add.") + "</p>")
    return sporsmal(q, _kr(r, L.Z, feller, forst=2), _kortpris(L).replace("The option is", f"The {ting} is"), full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-trigger · betaling som utløses av årsavkastningen eller en grense
# ---------------------------------------------------------------------------
def _av(x):
    """Avkastning med høyst én desimal: «−22.2%», «25%»."""
    return _x(x * 100, 1) + "%"


HJELP_TRIGGER = hjelp3(
    "This is about a contract with an extra payment when the share price makes a large move. The question is in which nodes the payment comes and in which year.",
    "Return in year t = S<sub>t</sub>/S<sub>t−1</sub> − 1, measured from the year before. “Strictly lower than” means that the limit itself does not count. A payment in year 1 is "
    "added to the value of the year-1 node.",
    "<p><b>Step 1: find the yearly returns.</b> There are two in year 1 and four in year 2.</p>"
    "<p><b>Step 2: mark the nodes</b> where the rule is triggered.</p>"
    "<p><b>Step 3: write the total payment</b> in each node in year 2. A payment you must make has a minus sign.</p>"
    "<p><b>Step 4: price backwards.</b> When you reach year 1, add the cash that is paid in that node.</p>"
    "<p><b>Watch out:</b> the return in year 2 is measured from the price in year 1, not from today's price.</p>",
)


@_fam("tre-trigger", ["alene", "put ekstra", "år1", "sti", "grense", "gitt år1", "kupong", "node betal", "bånd", "opp"],
      tittel="Extra payment after a large move", hjelp=HJELP_TRIGGER)
def _(r, form):
    navn, rente = r.choice(AKSJE), _rente(r)
    grenser = [.15, .2, .25, .3, .35, .4]

    # ---------- nodeverdiene er gitt og det betales kontant i år 1 ----------
    if form == "gitt år1":
        T = _tre(r, rente)
        slag = r.choice(["call", "put"])
        K = r.randrange(T.Sdd + 10, T.Suu, 10)
        Z, _u = _utbetalinger(T, slag, K)
        L0 = _L(T, Z, rente)
        a, b_ = rund(L0.Zu, 3), rund(L0.Zd, 3)
        opp, ned = T.avk1()
        X = r.choice([5, 8, 10, 12, 15])
        får = r.random() < .5
        c = r.choice([g for g in grenser if g < -ned - .02] or [0])
        if not c or min(a, b_) < 3 or b_ < X + 2:
            raise Avvis("grensen passer ikke")
        x = X if får else -X
        n = _N(T.S0, T.Su, T.Sd, a, b_ + x, rente)
        uten = _N(T.S0, T.Su, T.Sd, a, b_, rente)
        q = (f"<p>A {navn} share costs {_k(T.S0)} today. In year 1 it costs {_k(T.Su)} or {_k(T.Sd)}. The share pays no dividends. The risk-free rate is {_pr(rente)} per year.</p>"
             f"<p>A contract includes a European {slag} that expires in year 2. In year 1 the {slag} is worth {_k(a)} after a rise and {_k(b_)} after a fall. "
             f"The contract also says that you {'receive' if får else 'must pay'} {_k(X)} in year 1 if the return that year is strictly lower than {_av(-c)}.</p>"
             "<p>What is the contract worth today?</p>")
        feller = [(f"You forgot the payment in year 1. The return after a fall is {_av(ned)}, so the rule is triggered.", uten.Z),
                  ("You got the sign wrong. " + ("The payment comes to you, so it adds to the value." if får else "You are the one who pays, so the payment reduces the value."),
                   _N(T.S0, T.Su, T.Sd, a, b_ - x, rente).Z),
                  ("You put the whole payment on today's price. It comes in year 1 and only after a fall.", uten.Z + x),
                  ("You added the payment in both nodes. After a rise the rule is not triggered.", _N(T.S0, T.Su, T.Sd, a + x, b_ + x, rente).Z),
                  ("You discounted the payment two years. It comes in year 1.", uten.Z + (1 - uten.pi) * x / (1 + rente) ** 2),
                  ("You did not discount. Both the option values and the payment are amounts in year 1.", n.Z * n.q)]
        kort = f"<p><b>{_nok(n.Z)}.</b> After a fall the contract is worth {_x(b_)} {'+' if får else '−'} {X} = {_x(b_ + x)}. {_verdilinje(n)}.</p>"
        full = ("<p>Cash that is paid in a node belongs to that node. Add it to the value of the option there, before you take the last step back to today.</p>"
                f"<p><b>Step 1: the returns in year 1.</b> {_x(T.Su)}/{_x(T.S0)} − 1 = {_av(opp)} and {_x(T.Sd)}/{_x(T.S0)} − 1 = {_av(ned)}. Only the fall is below {_av(-c)}.</p>"
                f"<p><b>Step 2: the value after a fall.</b> {_x(b_)} {'+' if får else '−'} {X} = {_x(b_ + x)}. After a rise it is still {_x(a)}.</p>"
                f"<p><b>Step 3: today.</b> {_nodetekst(n)}</p>"
                f"<p><b>Check:</b> without the rule the contract is worth {_x(uten.Z)}. The payment is worth {_x(1 - n.pi, 4)} × {_x(x)}/{_x(n.q)} = {_x((1 - n.pi) * x / n.q)} today. "
                f"The sum is the same.</p><p><b>Remember:</b> cash in year 1 is discounted one year only.</p>")
        return sporsmal(q, _kr(r, n.Z, feller, fast=1, forst=1), kort, full, tall=tallsvar(**KR_TOL))

    # ---------- sertifikat med kupong og grenser ----------
    if form == "kupong":
        T = _tre(r, rente, filt=lambda T: T.S0 == 100) if r.random() < .5 else _T(r.choice([U for U in _pool(rente)[0] if U.S0 == 100]).t)
        C = r.choice([6, 8, 10, 12])
        G = r.choice([85, 90, 95, 105, 110])
        H = r.choice([65, 70, 75, 80])
        kup = [C if s >= G else 0 for s in T.slutt]
        til = [100 if s >= H else s for s in T.slutt]
        Z = [x + y for x, y in zip(kup, til)]
        k1 = (C if T.Su >= G else 0, C if T.Sd >= G else 0)
        if sum(k > 0 for k in kup) in (0, 4) or til.count(100) != 3 or k1[0] == k1[1]:
            raise Avvis("grensene skiller ikke tilstandene")
        L = _L(T, Z, rente, k1=k1)
        q = _intro(navn, T, rente)
        q += (f"<p>A certificate runs for two years and has a face value of {_k(100)}. It pays a coupon of {_k(C)} in each year that ends with a share price of {_k(G)} or more. In year 2 it also "
              f"pays the face value if the share price is {_k(H)} or more. If the share price is lower, it pays the share price instead.</p><p>What is the certificate worth today?</p>")
        feller = [("You forgot the coupon in year 1. It is cash in the node, on top of the value of what remains.", _L(T, Z, rente).Z),
                  ("You moved the coupon from year 1 to year 2. It is paid one year earlier, so it is discounted only once.", _L(T, [Z[0] + k1[0], Z[1] + k1[0], Z[2], Z[3]], rente).Z),
                  ("You let the certificate always pay back the face value. Below the lower limit you get the share price.", _L(T, [100 + k for k in kup], rente, k1=k1).Z),
                  ("You paid the coupon in every node. It depends on the share price at the end of the year.", _L(T, [t + C for t in til], rente, k1=(C, C)).Z),
                  ("You left out the coupons in year 2.", _L(T, til, rente, k1=k1).Z)] + [
                      ("You did not discount. The payments come in years 1 and 2.", L.Z * (1 + rente) ** 2)]
        kort = (f"<p><b>{_nok(L.Z)}.</b> After a rise: {_x(L.u.Z)} + {_x(k1[0])} = {_x(L.Zu)}. After a fall: {_x(L.d.Z)}. Today: {_verdilinje(L.o)}.</p>")
        _stem(rund(L.u.Z, 3) + k1[0], L.Zu)
        full = ("<p>Find the payment in every node first. The certificate pays in year 1 too, so that cash is added to the node value.</p>"
                "<p><b>Step 1: the payments in year 2.</b></p>" + _tilstand([("Price", list(T.slutt)), ("Coupon + repaid", [_pluss(k, t) for k, t in zip(kup, til)]), ("Sum", Z)])
                + f"<p><b>Step 2: after a rise.</b> {_nodetekst(L.u)} The share price {_x(T.Su)} is at least {_x(G)}, so add the coupon: {_x(L.u.Z)} + {_x(k1[0])} = {_x(L.Zu)}.</p>"
                f"<p><b>Step 3: after a fall.</b> {_nodetekst(L.d)} The share price {_x(T.Sd)} is below {_x(G)}, so there is no coupon.</p>"
                f"<p><b>Step 4: today.</b> {_nodetekst(L.o)}</p>"
                "<p><b>Remember:</b> two different limits, two different payments. Test each limit in each node. Then place each payment in its own year.</p>")
        return sporsmal(q, _kr(r, L.Z, feller, fast=1, forst=1), kort, full, tall=tallsvar(**KR_TOL),
                        hjelp=hjelp3("This is about a certificate with coupons and two limits. The payments depend on the share price in each year.",
                                     "Test each limit in each node. A payment in year 1 is added to the value of that node. Then Z = (πZ<sub>u</sub> + (1 − π)Z<sub>d</sub>)/(1 + r<sub>f</sub>).",
                                     "<p><b>Step 1: year 2.</b> For each path: is there a coupon? Is the face value or the share price paid back? Add the two.</p>"
                                     "<p><b>Step 2: value the two year-1 nodes</b> from the payments in year 2.</p>"
                                     "<p><b>Step 3: add the coupon in year 1</b> in the node where the share price is high enough.</p>"
                                     "<p><b>Step 4: price today</b> from the two totals.</p>"
                                     "<p><b>Watch out:</b> the coupon in year 1 is discounted one year only.</p>"))

    # ---------- resten: finn et tre der regelen skiller nodene ----------
    X = r.choice([10, 15, 20, 25]) if form in ("put ekstra", "bånd", "node betal", "sti") else r.choice([20, 25, 30, 40, 50])
    if form == "opp":
        c = r.choice([.2, .25, .3])
        ok = lambda T: sum(x > c + .001 for x in T.avk2()) in (1, 2) and sum(x > 0 for x in T.avk2()) > sum(x > c + .001 for x in T.avk2())
    else:
        c = -r.choice(grenser[1:])
        fall = lambda T: [T.avk2()[1], T.avk2()[3]]
        if form == "grense":
            ok = lambda T: sum(abs(x - c) < 1e-9 for x in fall(T)) == 1 and sum(x < c - .005 for x in fall(T)) == 1
        elif form == "år1":
            ok = lambda T: T.avk1()[1] < c - .005 and sum(x < c - .005 for x in fall(T)) == 1 and all(abs(x - c) > .005 for x in fall(T)) and T.feil_år(c)
        elif form == "node betal":
            ok = lambda T: fall(T)[1] < c - .005 and T.feil_år(c, 2)
        elif form == "sti":
            ok = lambda T: fall(T)[1] < c - .005
        else:
            ok = lambda T: sum(x < c - .005 for x in fall(T)) == 1 and all(abs(x - c) > .005 for x in fall(T))
    T = _tre(r, rente, lik=r.random() < .7, filt=ok)
    a1, a2 = T.avk1(), T.avk2()
    utl = [(x > c + 1e-9) if form == "opp" else (x < c - 1e-9) for x in a2]
    siden0 = [(s / T.S0 - 1 > c) if form == "opp" else (s / T.S0 - 1 < c) for s in T.slutt]
    med_grense = [(x >= c - 1e-9) if form == "opp" else (x <= c + 1e-9) for x in a2]
    ordet = f"strictly {'higher' if form == 'opp' else 'lower'} than {_av(c)}"
    q = _intro(navn, T, rente)
    avktab = lambda kol: _tilstand([("Return", [_av(x) for x in a2])] + kol)
    ganger = lambda S: f"{_x(S)}"

    if form in ("alene", "grense", "opp"):
        Z = [X if t else 0 for t in utl]
        L = _L(T, Z, rente)
        if L.Z < 2.5:
            raise Avvis("for liten pris")
        q += (f"<p>A contract pays {_k(X)} in year 2 if the share's return in year 2 is {ordet}. Otherwise it pays nothing.</p><p>What is the contract worth today?</p>")
        pris = lambda flagg: _L(T, [X if t else 0 for t in flagg], rente).Z if any(flagg) and flagg != utl else None
        i = utl.index(True)
        n = L.u if i < 2 else L.d
        feller = []
        if form == "grense":
            feller.append((f"You counted a return of exactly {_av(c)}. The contract says strictly lower, so the limit itself does not count.", pris(med_grense)))
        feller += [("You measured the return from today's price. The return in year 2 is measured from the price in year 1.", pris(siden0)),
                   ("You let every " + ("rise" if form == "opp" else "fall") + " in year 2 trigger the payment. Compare each return with the limit.",
                    pris([True, False, True, False] if form == "opp" else [False, True, False, True])),
                   ("You stopped in year 1. That is the value in the node before the payment, so one more step back remains.", n.Z if utl.count(True) == 1 else None)]
        feller += _vanlige(L, "en", "samme", "bytt", "likt", "udisk")
        feller = [(t, v) for t, v in feller if v is not None and v > 0]
        veier = [STI[k].lower() for k in range(4) if utl[k]]
        ps = []
        for k in range(4):
            if utl[k]:
                m = L.u if k < 2 else L.d
                ps.append((L.o.pi if k < 2 else 1 - L.o.pi, m.pi if k % 2 == 0 else 1 - m.pi))
        psum = sum(x * y for x, y in ps)
        _stem(rund(psum, 6) * X / (1 + rente) ** 2, L.Z)
        ledd = " + ".join(f"{_x(x, 4)} × {_x(y, 4)}" for x, y in ps)
        kort = f"<p><b>{_nok(L.Z)}.</b> The rule is triggered on the path {_og(veier)}. ({ledd}) × {X}/{_x(1 + rente)}<sup>2</sup>.</p>"
        if len(veier) > 1:
            kort = kort.replace("on the path", "on the paths")
        full = ("<p>First find where the payment comes. Then the contract is priced like any other payoff in the tree.</p>"
                "<p><b>Step 1: the returns in year 2.</b> Measure each from the price in year 1.</p>" + avktab([("Payment", Z)])
                + (f"<p>One return is exactly {_av(c)}. It is not strictly lower, so there is no payment.</p>" if form == "grense" else "")
                + _steg3(L) + f"<p><b>Check along the path.</b> The risk-neutral probability of the payment is {ledd} = {_x(psum, 4)}. {_x(psum, 6)} × {X}/{_x(1 + rente)}<sup>2</sup> = {_x(L.Z)}.</p>"
                "<p><b>Remember:</b> " + ("read the limit word by word. “Strictly lower” excludes the limit, “or lower” includes it." if form == "grense" else
                                          "the return in a year is measured from the price one year earlier.") + "</p>")
        return sporsmal(q, _kr(r, L.Z, feller, fast=1 if form == "grense" else 0, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    if form == "år1":
        Z = [X if t else 0 for t in utl]
        k1 = (0, X)
        L = _L(T, Z, rente, k1=k1)
        q += (f"<p>A contract pays {_k(X)} at the end of each year in which the share's return is {ordet}. In other years it pays nothing.</p><p>What is the contract worth today?</p>")
        feller = [("You forgot year 1. After a fall the return is below the limit there too. The cash comes at once.", _L(T, Z, rente).Z),
                  ("You counted only the payment in year 1. There can be a payment in year 2 as well.", _L(T, [0] * 4, rente, k1=k1).Z),
                  ("You moved the payment in year 1 to year 2. It is discounted one year only.", _L(T, [Z[0], Z[1], Z[2] + X, Z[3] + X], rente).Z),
                  ("You let every fall trigger the payment. Compare each return with the limit.", _L(T, [0, X, 0, X], rente, k1=k1).Z),
                  ("You measured the returns in year 2 from today's price. They are measured from the price in year 1.", _L(T, [X if t else 0 for t in siden0], rente, k1=k1).Z),
                  ("You did not discount the payments.", L.o.pi * (L.u.pi * Z[0] + (1 - L.u.pi) * Z[1]) + (1 - L.o.pi) * (L.d.pi * Z[2] + (1 - L.d.pi) * Z[3] + X))]
        kort = f"<p><b>{_nok(L.Z)}.</b> After a rise the contract is worth {_x(L.Zu)}. After a fall it is worth {_x(L.d.Z)} plus the payment {X}. Today: {_verdilinje(L.o)}.</p>"
        full = (f"<p>The rule applies in both years, so test the returns in year 1 and in year 2.</p>"
                f"<p><b>Step 1: year 1.</b> The returns are {_av(a1[0])} and {_av(a1[1])}. After a fall you receive {X} at once.</p>"
                "<p><b>Step 2: year 2.</b> Measure each return from the price in year 1.</p>" + avktab([("Payment", Z)])
                + f"<p><b>Step 3: the node after a rise.</b> {_nodetekst(L.u)}</p>"
                f"<p><b>Step 4: the node after a fall.</b> {_nodetekst(L.d)} Add the payment in year 1: {_x(L.d.Z)} + {X} = {_x(L.Zd)}.</p>"
                f"<p><b>Step 5: today.</b> {_nodetekst(L.o)}</p>"
                "<p><b>Remember:</b> cash that comes in year 1 is added to the node value in year 1. Do not carry it to year 2.</p>")
        return sporsmal(q, _kr(r, L.Z, [(t, v) for t, v in feller if v > 0], fast=1, forst=1), kort, full, tall=tallsvar(**KR_TOL))

    # ---------- en put med et ekstra trekk ----------
    if form == "sti":
        a = r.choice([.75, .8, .85])
        i = r.choice([1, 3]) if utl[1] else 3
        s = T.stier[i]
        k = a * max(s)
        _pene([k], 2)
        basis = k - s[2]
        får = r.random() < .5
        x = X if får else -X
        if basis < 5 or basis + x < 3:
            raise Avvis("puten betaler for lite på stien")
        q += (f"<p>A contract includes a European put that expires in year 2. The strike is {_pr(a)} of the highest share price in years 0, 1 and 2. {'You also receive' if får else 'You must also pay'} "
              f"{_k(X)} in year 2 if the return that year is {ordet}.</p><p>What does the contract pay in total in year 2 if the share price {STIORD[i]}?</p>")
        svar = basis + x
        feller = [(f"You forgot the extra payment. The return in year 2 is below the limit.", basis),
                  ("You got the sign of the extra payment wrong. " + ("You receive it, so add it." if får else "You must pay it, so subtract it."), basis - x),
                  ("You used today's price instead of the highest price.", a * s[0] - s[2] + x if max(s) != s[0] else None),
                  ("You used the highest price itself as the strike. The strike is only a percentage of it.", max(s) - s[2] + x),
                  ("You left out today's price when you looked for the highest one.", a * max(s[1:]) - s[2] + x if max(s) == s[0] else None),
                  ("That is the extra payment alone. The put pays as well.", x)]
        feller = [(t, v) for t, v in feller if v is not None and v > 0]
        kort = f"<p><b>{_nok(svar)}.</b> The put pays {_x(a)} × {_x(max(s))} − {_x(s[2])} = {_x(basis)}. The return in year 2 is {_av(a2[i])}, so {'add' if får else 'subtract'} {X}.</p>"
        full = ("<p>The contract has two rules. Handle them one at a time and add the results.</p>"
                f"<p><b>Step 1: the strike.</b> The prices on the path are {_x(s[0])}, {_x(s[1])} and {_x(s[2])}. The highest is {_x(max(s))}, so the strike is {_x(a)} × {_x(max(s))} = {_x(k)}.</p>"
                f"<p><b>Step 2: the put.</b> {_x(k)} − {_x(s[2])} = {_x(basis)}.</p>"
                f"<p><b>Step 3: the return in year 2.</b> {_x(s[2])}/{_x(s[1])} − 1 = {_av(a2[i])}. That is strictly lower than {_av(c)}, so the rule is triggered.</p>"
                f"<p><b>Step 4: the sum.</b> {_x(basis)} {'+' if får else '−'} {X} = {_x(svar)}.</p>"
                "<p><b>Remember:</b> on the exam you fill in one such row for each of the four paths before you price anything.</p>")
        return sporsmal(q, _kr(r, svar, feller, fast=1, forst=1), kort, full, tall=tallsvar(**KR_TOL))

    K = r.randrange(T.Sdd + 10, max(T.Sud, T.Sdu) + 11, 10)
    P = [_put(s, K) for s in T.slutt]
    if form == "bånd":
        lo, hi = r.choice([(-.2, -.1), (-.25, -.1), (-.3, -.15)])
        if c > lo - 1e-9:
            raise Avvis("båndene overlapper")
        i_b = [lo - 1e-9 <= x <= hi + 1e-9 for x in a2]
        Y = r.choice([5, 8, 10])
        E = [(X if b else 0) - (Y if t else 0) for b, t in zip(i_b, utl)]
        if sum(i_b) != 1 or sum(utl) != 1 or any(abs(x - g) < .003 for x in a2 for g in (lo, hi, c)):
            raise Avvis("begge reglene må utløses én gang og ingen avkastning kan ligge på en grense")
        regel = (f"You also receive {_k(X)} in year 2 if the return that year is between {_av(lo)} and {_av(hi)}. You must pay {_k(Y)} if it is {ordet}.")
    else:
        får = form == "put ekstra"
        E = [(X if får else -X) if t else 0 for t in utl]
        regel = f"{'You also receive' if får else 'You must also pay'} {_k(X)} in year 2 if the return that year is {ordet}."
    Z = [x + y for x, y in zip(P, E)]
    if sum(x > 0 for x in P) < 1 or P.count(0) < 1 or min(Z) < -25:
        raise Avvis("putene passer ikke")
    L, uten = _L(T, Z, rente), _L(T, P, rente)
    q += f"<p>A contract includes a European put with a strike of {_k(K)} that expires in year 2. {regel}"
    tab = avktab([("Put + extra", [_pluss(p, e) for p, e in zip(P, E)]), ("Sum", Z)])
    if form == "node betal":
        n, n0 = L.d, uten.d
        if n.Z < 4 or min(Z[2:]) < 0:
            raise Avvis("for liten verdi i noden")
        q += f" The share price falls to {_k(T.Sd)} in year 1.</p><p>What is the contract worth then?</p>"
        plus = _N(n.S, n.Su, n.Sd, P[2] - E[2], P[3] - E[3], rente)
        siden0 = _N(n.S, n.Su, n.Sd, *[P[k] - (X if T.slutt[k] / T.S0 - 1 < c - 1e-9 else 0) for k in (2, 3)], rente)
        feller = [("You forgot the extra payment. Test the two returns that can follow this node.", n0.Z),
                  ("You measured the return in year 2 from today's price. It is measured from the price in year 1.", siden0.Z),
                  ("You added the extra payment. You are the one who pays, so subtract it.", plus.Z),
                  ("You subtracted the whole payment from the node value. It comes one year later and only after a new fall.", n0.Z + E[3]),
                  ("You used today's π. The moves from this node are different, so the node has its own π.", (L.o.pi * n.Zu + (1 - L.o.pi) * n.Zd) / n.q),
                  ("You did not discount. The payments come one year after this node.", n.Z * n.q)]
        feller = [(t, v) for t, v in feller if v > 0]
        kort = f"<p><b>{_nok(n.Z)}.</b> From this node the contract pays {_x(n.Zu)} or {_x(P[3])} − {X} = {_x(n.Zd)}. {_verdilinje(n)}.</p>"
        full = ("<p>Put the extra payment into the payoffs. Then the node is an ordinary one-year problem.</p>"
                f"<p><b>Step 1: the returns after the node.</b> {_x(T.Sdu)}/{_x(T.Sd)} − 1 = {_av(a2[2])} and {_x(T.Sdd)}/{_x(T.Sd)} − 1 = {_av(a2[3])}. Only the last one is below {_av(c)}.</p>"
                f"<p><b>Step 2: the payments.</b> At {_x(T.Sdu)} the contract pays {_x(Z[2])}. At {_x(T.Sdd)} the put pays {_x(P[3])} and you pay {X}, so the sum is {_x(Z[3])}.</p>"
                f"<p><b>Step 3: Δ and B.</b> {_dlinje(n)}. {_blinje(n)}. Value: {_zlinje(n)}.</p>"
                f"<p><b>Check with π.</b> {_nodetekst(n)}</p>"
                f"<p><b>Remember:</b> without the rule the put is worth {_x(n0.Z)} here. The rule can only cost you money, so the contract must be worth less.</p>")
        return sporsmal(q, _kr(r, n.Z, feller, fast=1, forst=2), kort, full, tall=tallsvar(**KR_TOL))
    if L.Z < 3.5 or L.u.Zu == L.u.Zd != 0:
        raise Avvis("for liten pris")
    q += "</p><p>What is the contract worth today?</p>"
    since0 = [p + (X if form == "put ekstra" else -Y) * t for p, t in zip(P, siden0)]
    if form == "bånd":
        since0 = [p + (X if lo - 1e-9 <= s / T.S0 - 1 <= hi + 1e-9 else 0) - (Y if s / T.S0 - 1 < c else 0) for p, s in zip(P, T.slutt)]
    feller = [("You priced only the put. The extra payments belong in the payoffs in year 2.", uten.Z),
              ("You measured the returns from today's price. The return in year 2 is measured from the price in year 1.", _L(T, since0, rente).Z)]
    if form == "bånd":
        feller += [("You got the sign of the payment you must make wrong. Subtract it.", _L(T, [p + abs(e) for p, e in zip(P, E)], rente).Z),
                   ("You forgot the payment you receive.", _L(T, [p + min(e, 0) for p, e in zip(P, E)], rente).Z)]
    else:
        feller += [("You added the whole payment to the price today. It comes in year 2 and only on some paths.", uten.Z + X),
                   ("You let every fall in year 2 trigger the payment. Compare each return with the limit.", _L(T, [p + X * k for p, k in zip(P, (0, 1, 0, 1))], rente).Z)]
    feller += _vanlige(L, "samme", "en", "bytt")
    feller = [(t, v) for t, v in feller if v > 0]
    kort = _kortpris(L).replace("The option is", "The contract is")
    full = ("<p>Put every payment in year 2 into one table. Then price the sum as one contract.</p>"
            "<p><b>Step 1: returns and payments in year 2.</b> Measure each return from the price in year 1.</p>" + tab + _steg3(L)
            + f"<p><b>Check:</b> the put alone is worth {_x(uten.Z)} today, so the extra rule is worth {_x(rund(L.Z, 3) - rund(uten.Z, 3))}.</p>" + _figL(L)
            + "<p><b>Remember:</b> the rule only changes the payoffs. Fill in the table row by row, then price backwards as always.</p>")
    return sporsmal(q, _kr(r, L.Z, feller, fast=1, forst=2), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-virkning · hva et ekstra trekk gjør med prisen
# ---------------------------------------------------------------------------
HJELP_VIRK = hjelp3(
    "This is about how an extra rule changes the price of a contract. Only the nodes where the cash changes matter.",
    "Change in price = change in the cash × the risk-neutral probability of reaching that node, discounted from the year when the cash is paid. Multiply the probabilities along the path.",
    "<p><b>Step 1: test the rule in every node.</b> Yearly returns are measured from the year before.</p>"
    "<p><b>Step 2: find the change in cash</b> in each node where the rule matters. More cash to you is positive. Less cash is negative.</p>"
    "<p><b>Step 3: find the risk-neutral probability</b> of each of these nodes.</p>"
    "<p><b>Step 4: discount.</b> One year for cash in year 1 and two years for cash in year 2. Add up.</p>"
    "<p><b>Check:</b> price the whole contract again and compare. If the rule is never triggered, the price does not change at all.</p>",
)


@_fam("tre-virkning", ["ekstra", "aldri", "betal", "tak", "år1", "prosent", "knockout", "grense", "to stier", "barriere"],
      tittel="What is the impact of this feature?", hjelp=HJELP_VIRK)
def _(r, form):
    navn, rente = r.choice(AKSJE), _rente(r)
    q1 = 1 + rente
    grenser = [.2, .25, .3, .35, .4]
    sporsm = "<p>By how much does this rule change the price today? Use a minus sign if the price falls.</p>"
    fallene = lambda T: [T.avk2()[1], T.avk2()[3]]

    # ---------- velg tre og regel ----------
    c = None
    if form in ("ekstra", "betal", "to stier", "aldri", "grense"):
        c = -r.choice(grenser)
        if form == "aldri":
            ok = lambda T: min(T.avk1() + T.avk2()) > c + .004 and max(T.avk1() + T.avk2()) < -c - .004 and min(T.avk2()) < c + .13
        elif form == "grense":
            ok = lambda T: abs(min(T.avk2()) - c) < 1e-9
        elif form == "to stier":
            ok = lambda T: all(x < c - .005 for x in fallene(T))
        else:
            ok = lambda T: sum(x < c - .005 for x in fallene(T)) == 1 and all(abs(x - c) > .005 for x in fallene(T)) and T.feil_år(c)
        T = _tre(r, rente, lik=r.random() < .8, filt=ok)
    elif form == "år1":
        c = -r.choice([.15, .2, .25, .3])
        T = _tre(r, rente, filt=lambda T: T.avk1()[1] < c - .005)
    elif form == "barriere":
        T = r.choice([U for U in _pool(rente)[0] if U.S0 == 100])
    else:
        T = _tre(r, rente, lik=r.random() < .8)
    p = lambda i: (L.o.pi if i < 2 else 1 - L.o.pi) * ((L.u if i < 2 else L.d).pi if i % 2 == 0 else 1 - (L.u if i < 2 else L.d).pi)
    L = _L(T, [0, 0, 0, 0], rente)
    a1, a2 = T.avk1(), T.avk2()
    X = r.choice([5, 10, 15, 20, 25])
    q = _intro(navn, T, rente)

    def psti(i):
        n = L.u if i < 2 else L.d
        return f"{_x(L.o.pi if i < 2 else 1 - L.o.pi, 4)} × {_x(n.pi if i % 2 == 0 else 1 - n.pi, 4)}"

    def pris_av(i, belop):
        return p(i) * belop / q1 ** 2

    # ---------- kontrakten før endringen ----------
    slag = {"tak": "put", "prosent": "put", "knockout": "put", "barriere": "sert"}.get(form) or r.choice(["call", "put", "straddle"])
    K = r.randrange(T.Sdd + 10, T.Suu, 10)
    if slag == "sert":
        C, H = r.choice([6, 8, 10, 12]), r.choice([65, 70, 75])
        G1 = r.choice([85, 90, 95])
        G2 = r.choice([105, 110, 115])
        til = [100 if s >= H else s for s in T.slutt]
        kup = lambda G: [C if s >= G else 0 for s in T.slutt]
        kup1 = lambda G: (C if T.Su >= G else 0, C if T.Sd >= G else 0)
        for_ = _L(T, [x + y for x, y in zip(til, kup(G1))], rente, k1=kup1(G1))
        etter = _L(T, [x + y for x, y in zip(til, kup(G2))], rente, k1=kup1(G2))
        d2, d1 = [y - x for x, y in zip(kup(G1), kup(G2))], [y - x for x, y in zip(kup1(G1), kup1(G2))]
        if sum(x != 0 for x in d2) not in (1, 2) or til.count(100) != 3:
            raise Avvis("grensen endrer for mye eller for lite")
        grunn = (f"<p>A certificate runs for two years. It pays a coupon of {_k(C)} in each year that ends with a share price of {_k(G1)} or more. In year 2 it also pays {_k(100)} if the share "
                 f"price is {_k(H)} or more. If the share price is lower, it pays the share price instead.</p>")
        regel = f"The limit for the coupon is raised from {_k(G1)} to {_k(G2)}. Everything else is unchanged."
        sporsm = "<p>By how much does this change the price today? Use a minus sign if the price falls.</p>"
    elif form == "prosent":
        a, a_ny = r.choice([(.75, .8), (.8, .85), (.75, .85), (.8, .9), (.85, .8), (.85, .75), (.8, .75)])
        Z0 = _stiZ(T, lambda s: a * max(s), "put")
        Z1 = _stiZ(T, lambda s: a_ny * max(s), "put")
        _pene(Z0 + Z1, 2)
        for_, etter = _L(T, Z0, rente), _L(T, Z1, rente)
        d2, d1 = [y - x for x, y in zip(Z0, Z1)], (0, 0)
        if sum(x != 0 for x in d2) not in (1, 2) or for_.Z < 3:
            raise Avvis("endringen treffer for mange stier")
        grunn = f"<p>A European put expires in year 2. Its strike is {_pr(a)} of the highest share price in years 0, 1 and 2.</p>"
        regel = f"The strike is changed to {_pr(a_ny)} of the highest share price."
        sporsm = "<p>By how much does this change the price of the put today? Use a minus sign if the price falls.</p>"
    else:
        Z0, _u = _utbetalinger(T, slag, K)
        for_ = _L(T, Z0, rente)
        if for_.Z < 4:
            raise Avvis("for liten pris")
        hva = {"call": f"A European call with a strike of {_k(K)} expires in year 2.", "put": f"A European put with a strike of {_k(K)} expires in year 2.",
               "straddle": f"A contract consists of a European call and a European put. Both have a strike of {_k(K)} and expire in year 2."}[slag]
        grunn = f"<p>{hva} It costs {_k(rund(for_.Z, 3))} today.</p>"
        d1, d2 = (0, 0), [0, 0, 0, 0]
        if form in ("ekstra", "to stier", "betal"):
            x = -X if form == "betal" else X
            d2 = [x if v < c - 1e-9 else 0 for v in a2]
            regel = f"A new rule says that you {'must pay' if x < 0 else 'receive'} {_k(X)} in year 2 if the share's return in year 2 is strictly lower than {_av(c)}."
        elif form == "aldri":
            regel = f"A new rule says that you receive {_k(X)} in any year in which the share's return is strictly lower than {_av(c)} or strictly higher than {_av(-c)}."
        elif form == "grense":
            regel = f"A new rule says that you must pay {_k(X)} in year 2 if the share's return in year 2 is strictly lower than {_av(c)}."
        elif form == "år1":
            x = r.choice([-X, X])
            d1 = (0, x)
            regel = f"A new rule says that you {'must pay' if x < 0 else 'receive'} {_k(X)} in year 1 if the share's return in year 1 is strictly lower than {_av(c)}."
        elif form == "tak":
            M = r.choice([20, 25, 30, 40, 50])
            if not (Z0[3] > M + 4 and max(Z0[:3]) <= M):
                raise Avvis("taket skal bare treffe den laveste kursen")
            d2 = [min(z, M) - z for z in Z0]
            regel = f"A new rule says that the put never pays more than {_k(M)}."
        elif form == "knockout":
            G = r.choice([g for g in range(T.Sd + 5, min(T.S0, T.Su, 200), 5)] or [0])
            if not G or for_.Zd < 5 or for_.Zu < 1:
                raise Avvis("barrieren passer ikke")
            regel = f"A new rule says that the put is cancelled without payment if the share price in year 1 is below {_k(G)}."
            d1 = (0, -for_.Zd)
        etter = _L(T, [x + y for x, y in zip(Z0, d2)], rente, k1=d1)
    svar = etter.Z - for_.Z
    q += grunn + f"<p>{regel}</p>" + sporsm
    if form not in ("aldri", "grense") and (abs(svar) < .6 or abs(svar) * rente < .06):
        raise Avvis("for liten virkning, eller et glemt år med diskontering blir godtatt")

    # ---------- uavhengig regning langs stiene ----------
    sum_ = sum(pris_av(i, d2[i]) for i in range(4)) + (L.o.pi * d1[0] + (1 - L.o.pi) * d1[1]) / q1
    assert abs(sum_ - svar) < 1e-8
    ledd = [f"{psti(i)} × {_p(d2[i])}/{_x(q1)}<sup>2</sup>" for i in range(4) if abs(d2[i]) > 1e-9]
    if d1[0]:
        ledd.append(f"{_x(L.o.pi, 4)} × {_p(d1[0])}/{_x(q1)}")
    if d1[1]:
        ledd.append(f"{_x(1 - L.o.pi, 4)} × {_p(d1[1])}/{_x(q1)}")
    retning = "higher" if svar > 0 else "lower"

    # ---------- feller ----------
    verste = min(range(4), key=lambda i: a2[i])
    siden0 = [s / T.S0 - 1 for s in T.slutt]
    feller = []
    if form == "aldri":
        treff0 = [i for i in range(4) if siden0[i] < c or siden0[i] > -c]
        feller = [("You added the whole payment to the price. First test whether any return crosses a limit.", X),
                  ("You counted the largest fall. Test it against the limit: it is not large enough.", pris_av(verste, X)),
                  ("You measured the returns from today's price. A yearly return is measured from the year before.", sum(pris_av(i, X) for i in treff0) if treff0 else None),
                  ("You discounted a payment that is certain. This payment comes only if a limit is crossed.", X / q1 ** 2),
                  ("You assumed that both falls trigger the payment. Test each return against the limit.", pris_av(1, X) + pris_av(3, X))]
    elif form == "grense":
        i = min(range(4), key=lambda k: abs(a2[k] - c))
        feller = [(f"You counted the return of exactly {_av(c)}. The rule says strictly lower, so the limit itself does not count.", -pris_av(i, X)),
                  ("You subtracted the whole payment from the price. First test whether the rule is triggered at all.", -X),
                  ("You measured the return from today's price. It is measured from the price in year 1.", -sum(pris_av(k, X) for k in range(4) if siden0[k] < c) or None),
                  ("You assumed that both falls trigger the payment. Test each return against the limit.", -pris_av(1, X) - pris_av(3, X))]
    elif form in ("ekstra", "betal", "to stier"):
        x = -X if form == "betal" else X
        i = [k for k in range(4) if d2[k]][0]
        n = L.u if i < 2 else L.d
        feller = [("You added the whole payment to today's price. It comes in year 2 and only on some paths." if x > 0 else
                   "You subtracted the whole payment from today's price. It comes in year 2 and only on some paths.", x),
                  ("You got the sign wrong. " + ("The payment comes to you, so the contract is worth more." if x > 0 else "You are the one who pays, so the contract is worth less."), -svar),
                  ("You measured the return from today's price. It is measured from the price in year 1.", sum(pris_av(k, x) for k in range(4) if siden0[k] < c) or None),
                  ("You did not discount. The payment comes in year 2.", svar * q1 ** 2)]
        if form == "to stier":
            feller += [("You counted only the path with two falls. The fall after a rise is also large enough.", pris_av(3, x)),
                       ("You counted only the fall after a rise. The path with two falls triggers the rule too.", pris_av(1, x))]
        else:
            feller += [("You stopped in year 1. One more step back to today remains.", (1 - n.pi) * x / q1),
                       ("You let every fall in year 2 trigger the rule. Compare each return with the limit.", pris_av(1, x) + pris_av(3, x))]
    elif form == "år1":
        x = d1[1]
        feller = [("You put the whole payment on today's price. It comes only if the share price falls.", x),
                  ("You discounted two years. The payment comes in year 1.", svar / q1),
                  ("You got the sign wrong. " + ("The payment comes to you, so the contract is worth more." if x > 0 else "You are the one who pays, so the contract is worth less."), -svar),
                  ("You used the probability of a rise. The payment comes after a fall.", L.o.pi * x / q1),
                  ("You did not discount. The payment comes in year 1.", svar * q1)]
    elif form == "tak":
        feller = [("You subtracted the full reduction. It matters only after two falls and only in year 2.", d2[3]),
                  ("You took away the whole payoff on the lowest path. The put still pays up to the cap.", -pris_av(3, Z0[3])),
                  ("You added the reduction. A cap takes money from the buyer, so the price falls.", -svar),
                  ("You stopped in year 1. One more step back to today remains.", (1 - L.d.pi) * d2[3] / q1),
                  ("That is the value of the payment that is left on the lowest path, not the change.", pris_av(3, Z0[3] + d2[3])),
                  ("You did not discount. The reduction comes in year 2.", svar * q1 ** 2)]
    elif form == "knockout":
        feller = [("You took away the value in the node without going back to today. It is reached with the probability 1 − π and one year from now.", -for_.Zd),
                  ("You took away the value after a rise. The put is cancelled after a fall.", -L.o.pi * for_.Zu / q1),
                  ("That is the new price, not the change.", etter.Z),
                  ("You did not discount. The value is lost in year 1.", svar * q1),
                  ("You cancelled only the payoff on the lowest path. After a fall in year 1 both payoffs are lost.", -pris_av(3, Z0[3])),
                  ("That is the price before the rule. The put can still pay after a rise.", -for_.Z)]
    elif form == "prosent":
        feller = [("You moved the strike on all paths. Where the put does not pay before or after the change, nothing happens.", sum(pris_av(i, (a_ny - a) * max(T.stier[i])) for i in range(4))),
                  ("You changed the strike by a percentage of today's price. The strike is a percentage of the highest price on each path.", sum(pris_av(i, (a_ny - a) * T.S0) for i in range(4) if d2[i])),
                  ("You got the sign wrong. A put with a higher strike is worth more.", -svar),
                  ("That is the new price, not the change.", etter.Z),
                  ("You did not discount. The payoffs come in year 2.", svar * q1 ** 2),
                  ("You added the changes in the payoffs without the probabilities.", sum(d2))]
    else:
        feller = [("You counted only the coupons in year 2. Test the new limit in year 1 too.", sum(pris_av(i, d2[i]) for i in range(4)) if any(d1) else None),
                  ("You took away one full coupon today. A coupon is lost only in some nodes.", -C),
                  ("You got the sign wrong. The buyer gets fewer coupons, so the price falls.", -svar),
                  ("You took away the coupon on every path in year 2. Where the share price is above the new limit, it is still paid.", -C / q1 ** 2),
                  ("You counted only one of the two middle paths. Both end below the new limit.", pris_av(1, d2[1]) if d2[1] and d2[2] else None),
                  ("You did not discount. The coupons come in year 2.", svar * q1 ** 2 if not any(d1) else None)]
    feller = [(t, v) for t, v in feller if v is not None and abs(v) > .15]

    # ---------- tekstene ----------
    if form in ("aldri", "grense"):
        alle = [x for x in a1 + a2] if form == "aldri" else a2
        kort = (f"<p><b>{_nok(0)}.</b> The largest yearly fall is {_av(min(alle))} and the largest rise is {_av(max(alle))}, so no limit is crossed. No payment changes.</p>" if form == "aldri" else
                f"<p><b>{_nok(0)}.</b> The largest fall in year 2 is exactly {_av(c)}. That is not strictly lower, so the rule is never triggered.</p>")
        full = ("<p>A rule can only change the price if it changes a payment in at least one node. So test the rule first, before you calculate anything.</p>"
                + (f"<p><b>Step 1: the returns in year 1.</b> {_av(a1[0])} and {_av(a1[1])}. Neither crosses a limit.</p>" if form == "aldri" else "")
                + f"<p><b>Step {2 if form == 'aldri' else 1}: the returns in year 2.</b> Measure each from the price in year 1.</p>" + _tilstand([("Return", [_av(x) for x in a2]), ("Extra", [0] * 4)])
                + (f"<p><b>Step 3: compare.</b> All six returns lie between {_av(c)} and {_av(-c)}. The rule is never triggered.</p>" if form == "aldri" else
                   f"<p><b>Step 2: compare.</b> The largest fall is exactly {_av(c)}. The rule needs a return that is strictly lower, so it is never triggered.</p>")
                + f"<p><b>The answer:</b> every payment is the same as before, so Δ, B and the price in every node are the same too. The contract still costs {_x(for_.Z)}.</p>"
                "<p><b>Remember:</b> the examiner likes this twist. Zero is a full answer when you show the returns and say why the rule is never triggered.</p>")
        return sporsmal(q, _kr(r, 0.0, feller, fast=1), kort, full, tall=tallsvar(**KR_TOL))
    _stem(sum(rund(p(i), 6) * d2[i] for i in range(4)) / q1 ** 2 + (L.o.pi * rund(d1[0], 3) + (1 - L.o.pi) * rund(d1[1], 3)) / q1, svar)
    kort = f"<p><b>{_nok(svar)}.</b> " + (" + ".join(ledd)).replace("+ −", "− ") + ".</p>"
    if form in ("ekstra", "betal", "to stier"):
        steg1 = ("<p><b>Step 1: where is the rule triggered?</b> Measure each return from the price in year 1.</p>" + _tilstand([("Return", [_av(x) for x in a2]), ("Extra", d2)]))
    elif form == "år1":
        steg1 = (f"<p><b>Step 1: where is the rule triggered?</b> The returns in year 1 are {_av(a1[0])} and {_av(a1[1])}. Only the fall is below {_av(c)}, so the cash changes by {_x(d1[1])} in that node.</p>")
    elif form == "tak":
        steg1 = (f"<p><b>Step 1: where does the cap matter?</b> The put pays {_og(_x(z) for z in Z0)}, from the top of the tree to the bottom. Only the last one is above {_x(M)}. "
                 f"It is cut from {_x(Z0[3])} to {_x(M)}, a change of {_x(d2[3])}.</p>")
    elif form == "knockout":
        steg1 = (f"<p><b>Step 1: where is the put cancelled?</b> After a fall the share price is {_x(T.Sd)}, which is below {_x(G)}. After a rise it is {_x(T.Su)}, so the put lives on.</p>"
                 f"<p><b>Step 2: what is lost?</b> The value of the put after a fall. {_nodetekst(for_.d)}</p>")
    elif form == "prosent":
        steg1 = (f"<p><b>Step 1: the payoffs before and after.</b> The highest prices on the four paths are {_og(_x(max(t)) for t in T.stier)}. "
                 f"The strikes are {_pr(a)} of these prices before the change and {_pr(a_ny)} after it.</p>" + _tilstand([("Before", Z0), ("After", Z1), ("Change", d2)]))
    else:
        steg1 = (f"<p><b>Step 1: which coupons disappear?</b> A coupon is lost where the share price is at least {_x(G1)} but below {_x(G2)}. "
                 f"In year 1 the prices are {_x(T.Su)} and {_x(T.Sd)}" + (": the coupon after a " + ("rise" if d1[0] else "fall") + " is lost." if any(d1) else ", so no coupon is lost there.")
                 + "</p>" + _tilstand([("Price, year 2", list(T.slutt)), ("Change", d2)]))
    nr = 3 if form == "knockout" else 2
    husk = {"ekstra": "a rule that only gives you money in some states always makes the contract more expensive.",
            "to stier": "find the value of the payment on each path and add them.",
            "betal": "a rule that only takes money from you in some states always makes the contract cheaper.",
            "tak": "a cap takes money from the buyer in the best states, so the price falls. It never falls by the full reduction.",
            "år1": "cash in year 1 is discounted one year and weighted with one probability.",
            "prosent": "only paths where the payoff changes matter. A higher strike makes a put more expensive and a lower strike makes it cheaper.",
            "knockout": "when a contract can be cancelled, you lose the value it has in that node, not the payoff itself.",
            "barriere": "a higher limit can only take coupons away, so the certificate must become cheaper."}[form]
    forklar = {"ekstra": "You get more money in some states and never less, so the price rises.", "to stier": "You get more money in some states and never less, so the price rises.",
               "betal": "You get less money in some states and never more, so the price falls."}.get(form, "")
    full = ("<p>The price changes only through the nodes where the cash changes. You do not have to start again from zero.</p>" + steg1
            + f"<p><b>Step {nr}: probabilities.</b> {_pilinje(L.o)}." + (f" After a rise: {_pilinje(L.u)}." if d2[0] or d2[1] else "") + (f" After a fall: {_pilinje(L.d)}." if (d2[2] or d2[3]) else "") + "</p>"
            + f"<p><b>Step {nr + 1}: the value of the change.</b> " + (" + ".join(ledd)).replace("+ −", "− ") + f" = {_x(svar)}.</p>"
            + (f"<p><b>Higher or lower?</b> {forklar}</p>" if forklar else "")
            + f"<p><b>Check:</b> price the whole contract again. It is worth {_x(etter.Zu)} after a rise and {_x(etter.Zd)} after a fall, so the new price is {_x(etter.Z)}. Before the change it was {_x(for_.Z)}.</p>"
            f"<p><b>Remember:</b> {husk}</p>")
    return sporsmal(q, _kr(r, svar, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-amerikansk · innløse nå eller vente
# ---------------------------------------------------------------------------
HJELP_AM = hjelp3(
    "This is about an American option. In every node the owner can exercise at once or wait. You must find the better choice in each node.",
    "Value in a node = the larger of the value alive and the value of exercising now. Value alive = (πZ<sub>u</sub> + (1 − π)Z<sub>d</sub>)/(1 + r<sub>f</sub>). "
    "A put that is exercised now pays the strike minus the share price in the node.",
    "<p><b>Step 1: find the payoffs in year 2.</b></p>"
    "<p><b>Step 2: find the value alive</b> in each year-1 node, as for a European option.</p>"
    "<p><b>Step 3: find the exercise value</b> in the same node. Keep the larger of the two.</p>"
    "<p><b>Step 4: do the same today.</b> Use the values you kept in year 1, not the European ones.</p>"
    "<p><b>Write one sentence per node:</b> the value alive, the value if exercised and what you choose.</p>",
)


def _amnode(n, i):
    """«Waiting is worth 5.075. Exercising gives 12.5. Exercise.»"""
    return (f"{_nodetekst(n)} Exercising gives {_x(i)}. " + ("Exercise at once." if i > n.Z + 1e-9 else "Wait." if i > 0 else "The put is out of the money, so wait."))


@_fam("tre-amerikansk", ["pris", "node vent", "premie", "hvor d", "straks", "call", "gevinst", "hvor straks", "to renter", "hvor ingen"],
      tittel="American option: exercise or wait", hjelp=HJELP_AM)
def _(r, form):
    navn, r1 = r.choice(AKSJE), _rente(r)
    r2 = r.choice([x for x in (.02, .03, .04, .05) if x != r1]) if form == "to renter" else r1
    T = _tre(r, r1, r2, lik=r.random() < .75)
    K = r.randrange(T.Sdd + 10, T.Suu + 1, 10)
    put = lambda S: _put(S, K)
    P = [put(s) for s in T.slutt]
    L, E = _L(T, P, r1, r2, inn=put), _L(T, P, r1, r2)
    d_nå, u_nå, o_nå = L.id > L.d.Z + .4, L.iu > L.u.Z + .4, L.i0 > L.o.Z + .4
    for a, b_ in ((L.id, L.d.Z), (L.iu, L.u.Z), (L.i0, L.o.Z)):
        if b_ > 0 and abs(a - b_) <= .4:
            raise Avvis("for nær likt")
    q = _intro(navn, T, r1, r2)
    q += f"<p>An American put with a strike of {_k(K)} expires in year 2. It can be exercised today, in year 1 and in year 2."
    tabell = lambda: _tab(["Node", "Alive", "Exercise", "Value"], [["Up", _x(L.u.Z), _x(L.iu), _x(L.Zu)], ["Down", _x(L.d.Z), _x(L.id), _x(L.Zd)], ["Today", _x(L.o.Z), _x(L.i0), _x(L.Z)]])
    felles = (f"<p><b>Step 1: the payoffs in year 2.</b> {_og(_x(z) for z in P)}, from the top of the tree to the bottom.</p>"
              f"<p><b>Step 2: after a rise</b> (share price {_x(T.Su)}). {_amnode(L.u, L.iu)}</p>"
              f"<p><b>Step 3: after a fall</b> (share price {_x(T.Sd)}). {_amnode(L.d, L.id)}</p>"
              f"<p><b>Step 4: today.</b> Use the values you kept in year 1. {_amnode(L.o, L.i0)}</p>")
    start = "<p>An American option gives you a choice in every node: exercise now or wait. The value is the larger of the two.</p>"

    if form.startswith("hvor"):
        q += "</p><p>When should you exercise it before year 2, if at all?</p>"
        ja = {"hvor d": d_nå and not u_nå and not o_nå, "hvor straks": o_nå and T.S0 < K, "hvor ingen": not (d_nå or u_nå or o_nå) and L.id > 0 and L.i0 >= 0}[form]
        if not ja or (form == "hvor ingen" and max(P[:2]) == 0 and L.id < 8):
            raise Avvis("feil innløsningsmønster")
        t = {"straks": "Today", "d": "In year 1, but only if the share price falls", "begge": "In year 1, whether the share price rises or falls", "u": "In year 1, but only if the share price rises",
             "aldri": "Never. Wait until year 2 in every state"}
        idag = f"Today exercising gives {_x(L.i0)}. Waiting is worth {_x(L.o.Z)}."
        opp = f"After a rise exercising gives {_x(L.iu)}. Waiting is worth {_x(L.u.Z)}."
        ned = f"After a fall exercising gives {_x(L.id)}. Waiting is worth {_x(L.d.Z)}."
        if form == "hvor d":
            alt = [R(t["d"]), F(t["straks"], idag), F(t["begge"], opp), F(t["aldri"], ned)]
            svaret = f"After a fall the exercise value {_x(L.id)} is higher than the value alive, {_x(L.d.Z)}. In the other nodes waiting is worth more."
            husk = "a put is exercised early when the share price is so low that the interest on the strike is worth more than the chance of a larger payoff."
        elif form == "hvor straks":
            alt = [R(t["straks"]), F(t["d"], idag + " Do not wait for year 1."), F(t["aldri"], idag), F(t["begge"], idag + " If you wait, you give up value.")]
            svaret = f"Today the exercise value {_x(L.i0)} is higher than the value alive, {_x(L.o.Z)}."
            husk = "compare today as well. If you stop in year 1, you miss that the best choice is to exercise at once."
        else:
            alt = [R(t["aldri"]), F(t["d"], ned), F(t["straks"], idag), F(t["begge"], ned + " " + opp)]
            svaret = f"In every node waiting is worth more. After a fall: {_x(L.d.Z)} against {_x(L.id)}. Today: {_x(L.o.Z)} against {_x(L.i0)}."
            husk = "an option that is in the money should not always be exercised. It can still become worth more."
        kort = f"<p><b>{alt[0].tekst.rstrip('.')}.</b> {svaret}</p>"
        full = start + felles + "<p><b>All nodes:</b></p>" + tabell() + f"<p><b>Remember:</b> {husk}</p>"
        return sporsmal(q, alt, kort, full)

    if form == "call":
        K = r.randrange(T.Sdd + 10, T.S0 + 1, 10)
        cal = lambda S: _call(S, K)
        C = [cal(s) for s in T.slutt]
        A, Eu = _L(T, C, r1, inn=cal), _L(T, C, r1)
        PA, PE = _L(T, [put(s) for s in T.slutt], r1, inn=put), E
        assert abs(A.Z - Eu.Z) < 1e-9 and A.iu <= A.u.Z + 1e-9
        if A.iu < 10 or T.S0 - K < 5:
            raise Avvis("callen må være i pengene")
        tapt = K - K / (1 + r1) ** 2
        q = _intro(navn, T, r1) + (f"<p>An American call with a strike of {_k(K)} expires in year 2. It can be exercised today, in year 1 and in year 2. A European call has the same strike "
                                   "and the same expiry.</p><p>How much more is the American call worth today?</p>")
        feller = [("That is what you would get by exercising today. It is not the difference between the two prices.", A.i0),
                  ("That is the interest you save by paying the strike later. It is the reason to wait, not a premium.", tapt),
                  ("That is what you would lose by exercising after a rise. Nobody does that, so it adds no value.", A.u.Z - A.iu),
                  ("That is the value of the American call itself. Compare it with the European one.", A.Z),
                  ("That is what you would lose by exercising today.", A.o.Z - A.i0)]
        kort = (f"<p><b>{_nok(0)}.</b> Exercising early is never the better choice. After a rise the call is worth {_x(A.u.Z)} alive and only {_x(A.iu)} if you exercise.</p>")
        full = ("<p>The right to exercise early has a value only if you would use it. So compare exercising and waiting in each node.</p>"
                f"<p><b>Step 1: after a rise</b> (share price {_x(T.Su)}). {_nodetekst(A.u)} Exercising gives {_x(T.Su)} − {_x(K)} = {_x(A.iu)}. Waiting is better.</p>"
                f"<p><b>Step 2: after a fall</b> (share price {_x(T.Sd)}). {_nodetekst(A.d)} Exercising gives {_x(A.id)}, which is not more.</p>"
                f"<p><b>Step 3: today.</b> {_nodetekst(A.o)} Exercising gives {_x(T.S0)} − {_x(K)} = {_x(A.i0)}. Waiting is better.</p>"
                f"<p><b>The answer:</b> the owner never exercises early, so both calls are worth {_x(A.Z)}. The difference is 0.</p>"
                "<p><b>Why:</b> without dividends you lose nothing by waiting for the share. You keep the interest on the strike and you keep the protection if the share price falls. If you want out, sell the call.</p>")
        return sporsmal(q, _kr(r, 0.0, feller), kort, full, tall=tallsvar(**KR_TOL),
                        hjelp=hjelp3("This is about the right to exercise a call early. You must find out if the owner would ever use that right.",
                                     "The share pays no dividends. Then the call is worth at least S − PV(K). Exercising gives S − K.",
                                     "<p><b>Step 1: price the European call</b> backwards in the tree.</p><p><b>Step 2: compare in each node.</b> What do you get by exercising now? What is the call worth if you keep it?</p>"
                                     "<p><b>Step 3: count only the nodes where exercising is better.</b> Only they can make the American call more expensive.</p>"))

    if form == "node vent":
        if d_nå or L.id < 8 or P[2] > 0 and P[3] > 0:
            raise Avvis("venting skal være best")
        n = L.d
        q += f" The share price falls to {_k(T.Sd)} in year 1.</p><p>What is the put worth then?</p>"
        feller = [(f"That is what you get by exercising at once. Compare it with the value of waiting before you choose.", L.id),
                  ("You added the exercise value and the value alive. You can only do one of the two, so take the larger.", L.id + n.Z),
                  ("You used today's π. The moves from this node are different, so the node has its own π.", (L.o.pi * n.Zu + (1 - L.o.pi) * n.Zd) / n.q),
                  ("You did not discount the value of waiting. The payoffs come one year later.", n.Z * n.q),
                  ("That is the payoff if the share price falls again. It comes only in one of the two states.", n.Zd)]
        kort = f"<p><b>{_nok(n.Z)}.</b> Alive: {_verdilinje(n)}. Exercising gives only {_x(K)} − {_x(T.Sd)} = {_x(L.id)}.</p>"
        full = (start + f"<p><b>Step 1: exercise now.</b> {_x(K)} − {_x(T.Sd)} = {_x(L.id)}.</p>"
                f"<p><b>Step 2: wait.</b> In year 2 the put pays {_x(n.Zu)} at a share price of {_x(T.Sdu)} and {_x(n.Zd)} at {_x(T.Sdd)}. {_nodetekst(n)}</p>"
                f"<p><b>Step 3: compare.</b> {_x(n.Z)} is more than {_x(L.id)}, so the owner waits. The put is worth {_x(n.Z)}.</p>"
                f"<p><b>Check with Δ and B.</b> The replicating portfolio holds {_x(n.D, 4)} shares and has {_x(n.B)} in the risk-free asset. At a share price of {_x(T.Sd)} it is worth the same.</p>"
                "<p><b>Remember:</b> being in the money is not enough. Exercise only when it gives more than the value alive.</p>")
        return sporsmal(q, _kr(r, n.Z, [(t, v) for t, v in feller if v > 0], fast=1), kort, full, tall=tallsvar(**KR_TOL))

    if form == "gevinst":
        if not d_nå:
            raise Avvis("innløsning skal være best")
        n, svar = L.d, L.id - L.d.Z
        if svar < 1 or L.id < 10:
            raise Avvis("for liten gevinst")
        q += f" The share price falls to {_k(T.Sd)} in year 1.</p><p>How much do you gain by exercising at once instead of waiting until year 2?</p>"
        begge = n.Zu > 0
        feller = [("That is all you get by exercising. Subtract what the put is worth if you wait.", L.id),
                  ("That is what the put is worth if you wait. Compare it with the exercise value.", n.Z),
                  ("You did not discount the value of waiting. The payoffs come one year later.", abs(L.id - n.Z * n.q)),
                  ("You compared with the payoff after one more fall. That state is not certain.", abs(n.Zd - L.id)),
                  ("You took one year of interest on the exercise value.", L.id * r2),
                  ("You took one year of interest on the share price. It is the strike you receive early.", T.Sd * r2),
                  ("You discounted the gain to today. The question is about the value in year 1.", svar / (1 + r1))]
        kort = f"<p><b>{_nok(svar)}.</b> Exercising gives {_x(K)} − {_x(T.Sd)} = {_x(L.id)}. Waiting is worth {_x(n.Z)}.</p>"
        full = (start + f"<p><b>Step 1: exercise now.</b> {_x(K)} − {_x(T.Sd)} = {_x(L.id)}.</p>"
                f"<p><b>Step 2: wait.</b> In year 2 the put pays {_x(n.Zu)} at a share price of {_x(T.Sdu)} and {_x(n.Zd)} at {_x(T.Sdd)}. {_nodetekst(n)}</p>"
                f"<p><b>Step 3: the difference.</b> {_x(L.id)} − {_x(n.Z)} = {_x(svar)}.</p>"
                + (f"<p><b>Why this number:</b> the put pays in both states, so you will sell the share for {_x(K)} in any case. If you do it now, you earn interest on {_x(K)} for one year. That is worth "
                   f"{_x(K)} − {_x(K)}/{_x(n.q)} = {_x(K - K / n.q)}.</p>" if begge else
                   "<p><b>Why:</b> you get the strike one year earlier and earn interest on it. Here that is worth more than the chance of a larger payoff.</p>")
                + "<p><b>Remember:</b> a low share price and a high interest rate make early exercise of a put more attractive.</p>")
        _stem(rund(L.id, 3) - rund(n.Z, 3), svar)
        return sporsmal(q, _kr(r, svar, [(t, v) for t, v in feller if v > 0], forst=2), kort, full, tall=tallsvar(**KR_TOL))

    # ---------- prisen i dag og forskjellen fra en europeisk put ----------
    if form == "straks":
        if not o_nå or L.i0 < 10:
            raise Avvis("den skal innløses straks")
    elif not d_nå or o_nå:
        raise Avvis("den skal innløses etter et fall")
    if form == "premie":
        svar = L.Z - E.Z
        if svar < .8:
            raise Avvis("for liten forskjell")
        q += " A European put has the same strike and the same expiry.</p><p>How much more is the American put worth today?</p>"
        g = L.id - L.d.Z
        gu = max(L.iu - L.u.Z, 0)
        if gu:
            raise Avvis("innløsning bare etter et fall")
        feller = [("That is the gain in year 1. It comes only after a fall and one year from now, so bring it back to today.", g),
                  ("You multiplied the gain with the probability of a fall but did not discount it.", (1 - L.o.pi) * g),
                  ("You used the probability of a rise. The gain comes after a fall.", L.o.pi * g / (1 + r1)),
                  ("That is the price of the American put. Subtract the price of the European one.", L.Z),
                  ("You compared the exercise value today with the European price.", abs(L.i0 - E.Z)),
                  ("You assumed that early exercise has no value. After a fall it is worth more than waiting.", 0)]
        kort = f"<p><b>{_nok(svar)}.</b> After a fall you gain {_x(L.id)} − {_x(L.d.Z)} = {_x(g)} by exercising. Today that is worth {_x(1 - L.o.pi, 4)} × {_x(g)}/{_x(1 + r1)}.</p>"
        _stem(rund(1 - L.o.pi, 4) * rund(g, 3) / (1 + r1), svar)
        _stem(rund(L.id, 3) - rund(L.d.Z, 3), g)
        full = (start + felles + f"<p><b>Step 5: compare.</b> The European put must wait in every node. It is worth {_x(E.Z)} today. The American put is worth {_x(L.Z)}, which is {_x(svar)} more.</p>"
                f"<p><b>Check:</b> the only difference is the gain of {_x(g)} after a fall. Today it is worth {_x(1 - L.o.pi, 4)} × {_x(g)}/{_x(1 + r1)} = {_x(svar)}.</p>"
                "<p><b>Remember:</b> an American option is never worth less than a European one. The extra value comes only from nodes where you exercise early.</p>")
        _stem(rund(L.Z, 3) - rund(E.Z, 3), svar)
        return sporsmal(q, _kr(r, svar, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    q += "</p><p>What is the put worth today?</p>"
    p = L.o.pi
    pu = max(_N(T.S0, T.Su, T.Sd, 0, 0, r1).Z, 0)
    sm_u, sm_d = max((p * P[0] + (1 - p) * P[1]) / (1 + r2), L.iu), max((p * P[2] + (1 - p) * P[3]) / (1 + r2), L.id)
    if form != "straks" and abs((p * sm_u + (1 - p) * sm_d) / (1 + r1) - L.Z) < .15:
        raise Avvis("dagens π i alle noder gir samme pris")
    feller = [("You priced a European put. " + ("Exercising today gives more than waiting." if form == "straks" else "After a fall it is better to exercise at once than to wait."), E.Z)]
    if form == "straks":
        feller += [("You stopped comparing in year 1. Exercising today gives more than waiting.", L.o.Z),
                   ("You discounted the exercise value. If you exercise today, you get it today.", L.i0 / (1 + r1)),
                   ("That is the exercise value after a fall. The question is about today.", L.id),
                   ("You added the exercise value and the value alive. You can only do one of the two, so take the larger.", L.i0 + L.o.Z)]
        kort = f"<p><b>{_nok(L.Z)}.</b> Waiting is worth {_x(L.o.Z)} today. Exercising gives {_x(K)} − {_x(T.S0)} = {_x(L.i0)}, which is more.</p>"
        slutt = "<p><b>Remember:</b> the comparison must be made today too. When exercising at once is best, the price is simply the strike minus the share price.</p>"
    else:
        feller += [("You used the exercise value in both year-1 nodes. After a rise waiting is worth more.", _N(T.S0, T.Su, T.Sd, L.iu, L.id, r1).Z if L.u.Z > L.iu else None),
                   ("You used today's π in every node. The moves after a rise and after a fall are different, so each node has its own π.", (p * sm_u + (1 - p) * sm_d) / (1 + r1)),
                   ("You did not discount the last step. The values in year 1 must be brought back to today.", L.Z * (1 + r1)),
                   ("That is what you get by exercising today. Waiting is worth more.", L.i0 or None),
                   ("You swapped π and 1 − π in the last step. π belongs to the state where the share price rises.", ((1 - p) * L.Zu + p * L.Zd) / (1 + r1))]
        kort = f"<p><b>{_nok(L.Z)}.</b> After a fall you exercise: {_x(K)} − {_x(T.Sd)} = {_x(L.id)}, against {_x(L.d.Z)} alive. Today: {_verdilinje(L.o)}.</p>"
        slutt = (f"<p><b>Check:</b> the European put is worth {_x(E.Z)}. The American put must be worth at least as much.</p>"
                 "<p><b>Remember:</b> when you exercise in a node, the exercise value replaces the value alive in the next step back.</p>")
        if form == "to renter":
            slutt = slutt.replace("<p><b>Remember:</b>", f"<p><b>Two rates:</b> use {_pr(r1)} from today to year 1 and {_pr(r2)} from year 1 to year 2.</p><p><b>Remember:</b>")
    full = start + felles + "<p><b>All nodes:</b></p>" + tabell() + slutt
    return sporsmal(q, _kr(r, L.Z, [(t, v) for t, v in feller if v is not None and v > 0], fast=1, forst=1), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-toaksjer · replikere uten risikofri obligasjon
# ---------------------------------------------------------------------------
class _To:
    """To aksjer, to tilstander, ingen obligasjon. a av den første og b av den andre betaler (Zu, Zd).
       Prisen regnes med antallene, med tilstandsprisene og med Δ og B til den renten aksjene gir."""

    def __init__(self, t, Zu, Zd):
        S, Su, Sd, M, Mu, Md = self.t = t
        self.Zu, self.Zd = Zu, Zd
        det = Mu * Sd - Md * Su
        self.b = (Zu * Sd - Zd * Su) / det
        self.a = (Zu - self.b * Mu) / Su
        self.Z = self.a * S + self.b * M
        self.qu, self.qd = (M * Sd - S * Md) / det, (S * Mu - M * Su) / det
        self.r = 1 / (self.qu + self.qd) - 1
        self.n = _N(S, Su, Sd, Zu, Zd, self.r)
        assert abs(self.a * Sd + self.b * Md - Zd) < 1e-8
        assert abs(self.Z - self.qu * Zu - self.qd * Zd) < 1e-8
        assert abs(self.Z - self.n.Z) < 1e-8 and abs(self.n.pi - (((1 + self.r) * M - Md) / (Mu - Md))) < 1e-8


_PAR = []


def _par():
    """Par av aksjer som gir en rente mellom 1.5% og 5.5% uten at renten er kjent."""
    if not _PAR:
        en = [(S, Su, Sd) for S in (80, 90, 100, 110, 120, 140, 150, 160, 180, 200) for Su in range(90, 300, 10) for Sd in range(40, 190, 10)
              if 1.1 * S <= Su <= 1.45 * S and .55 * S <= Sd <= .92 * S]
        for S, Su, Sd in en:
            for M, Mu, Md in en:
                det = Mu * Sd - Md * Su
                if det == 0 or S == M or Sd == Md or Su == Mu:
                    continue
                qu, qd = (M * Sd - S * Md) / det, (S * Mu - M * Su) / det
                if qu > .25 and qd > .25 and .015 <= 1 / (qu + qd) - 1 <= .055:
                    _PAR.append((S, Su, Sd, M, Mu, Md))
    return _PAR


HJELP_TO = hjelp3(
    "This is about replicating without a risk-free asset. With two states you need two assets, so the two shares do the whole job.",
    "Find the two numbers of shares that give the right payment in both states. That is two equations with two unknowns. The price is the cost of the portfolio today.",
    "<p><b>Step 1: find the payoff in each state.</b></p>"
    "<p><b>Step 2: write one equation per state.</b> Number of the first share × its price + number of the second share × its price = payoff.</p>"
    "<p><b>Step 3: solve</b> for the two numbers. A negative number means that you sell the share short.</p>"
    "<p><b>Step 4: find the cost today</b> with today's two share prices.</p>"
    "<p><b>Check:</b> put the numbers back into both equations.</p>",
)


def _losning(P, n1, n2, d=4):
    """De to likningene og løsningen."""
    S, Su, Sd, M, Mu, Md = P.t
    a, b = rund(P.a, d), rund(P.b, d)
    _stem((rund(P.Zu, 3) * Sd - rund(P.Zd, 3) * Su) / (Mu * Sd - Md * Su), P.b, d)
    _stem((rund(P.Zu, 3) - b * Mu) / Su, P.a, d)
    _stem(a * S + b * M, P.Z)
    return (f"<p><b>Step 2: one equation per state.</b> Let x be the number of {n1} shares and y the number of {n2} shares.</p>"
            f"<ul><li>Rise: {_x(Su)}x + {_x(Mu)}y = {_x(P.Zu)}</li><li>Fall: {_x(Sd)}x + {_x(Md)}y = {_x(P.Zd)}</li></ul>"
            f"<p><b>Step 3: solve.</b> Multiply the first equation by {_x(Sd)} and the second by {_x(Su)}. Subtract, so that x disappears: "
            f"y = ({_x(P.Zu)} × {_x(Sd)} − {_p(P.Zd)} × {_x(Su)})/({_x(Mu)} × {_x(Sd)} − {_x(Md)} × {_x(Su)}) = {_x(P.b, d)}. "
            f"Then x = ({_x(P.Zu)} − {_p(P.b, d)} × {_x(Mu)})/{_x(Su)} = {_x(P.a, d)}.</p>")


def _kost(P, d=4):
    S, Su, Sd, M, Mu, Md = P.t
    return f"{_x(S)} × {_p(P.a, d)} + {_x(M)} × {_p(P.b, d)} = {_x(P.Z)}"


@_fam("tre-toaksjer", ["call pris", "call andre", "put pris", "rente", "node", "call første", "mange", "kontrakt"],
      tittel="Two shares and no risk-free asset", hjelp=HJELP_TO)
def _(r, form):
    n1, n2 = r.sample(AKSJE, 2)
    slag = form.split()[0]
    par = _par()
    pen = lambda x, d=3: abs(x - rund(x, d)) < 1e-9
    for _i in range(3000):
        t = r.choice(par)
        S, Su, Sd, M, Mu, Md = t
        K = r.randrange(Sd + 10, Su, 10)
        if slag in ("call", "mange"):
            Zu, Zd = Su - K, 0
        elif slag == "put":
            Zu, Zd = 0, K - Sd
        elif slag == "kontrakt":
            Zu, Zd = r.choice([(30, 10), (40, 15), (10, 30), (15, 40), (30, -10), (40, -10), (-10, 30), (-10, 40)])
        elif slag == "node":
            Zu, Zd = r.choice([(rund(r.uniform(30, 55), 3), rund(r.uniform(4, 15), 3)), (rund(r.uniform(3, 12), 3), rund(r.uniform(25, 50), 3))])
        else:
            Zu, Zd = 1, 1
        P = _To(t, Zu, Zd)
        if form == "rente":
            h = (Su - Sd) / (Mu - Md)
            if pen(h) and h not in (1, 0) and S - h * M > 15 and pen(P.r, 4):
                break
        elif form == "node":
            if .1 < abs(P.a) < 2 and .1 < abs(P.b) < 2 and P.Z > 5:
                break
        elif pen(P.a) and pen(P.b) and .05 < abs(P.a) < 3 and .05 < abs(P.b) < 3 and abs(abs(P.a) - abs(P.b)) > .04 and P.Z > 2:
            if form == "mange" and (abs(P.b * 1000 - round(P.b * 1000)) > 1e-9 or P.b > 0):
                continue
            break
    else:
        raise Avvis("fant ikke to aksjer som passer")
    q = (f"<p>The table shows the prices of {n1} and {n2} shares today and in one year. The two shares always rise and fall together. There is no risk-free asset, so you can trade only the two shares.</p>"
         + _tab(["Share", "Today", "Rise", "Fall"], [[n1, _x(S), _x(Su), _x(Sd)], [n2, _x(M), _x(Mu), _x(Md)]]))
    D1 = (Zu - Zd) / (Su - Sd)

    if form == "rente":
        q += "<p>You want an investment that pays the same whether the shares rise or fall.</p><p>What yearly risk-free return can you earn by combining the two shares?</p>"
        v1, v0 = Su - h * Mu, S - h * M
        svar = v1 / v0 - 1
        assert abs(svar - P.r) < 1e-9 and abs(v1 - (Sd - h * Md)) < 1e-9
        _stem(rund(v1, 4) / rund(v0, 4) - 1, svar, 5)
        fmt = lambda v: pst(v, 2)
        feller = [("You divided the gain by the price of the first share. The portfolio costs less, because the short sale pays for a part of it.", (v1 - v0) / S),
                  ("You divided the gain by the value in one year. A return is measured from what you pay today.", 1 - v0 / v1),
                  (f"You took the average return on {n1}. That is an uncertain return with made-up probabilities.", (Su + Sd) / 2 / S - 1),
                  (f"You took the average return on {n2}. That is an uncertain return with made-up probabilities.", (Mu + Md) / 2 / M - 1),
                  ("You concluded that a safe return is impossible without a risk-free asset. The two shares can be combined into one.", 0.0),
                  ("You held as many shares of the second share as of the first. Then the value still depends on the state.", ((Su + Mu) + (Sd + Md)) / 2 / (S + M) - 1)]
        kort = f"<p><b>{fmt(svar)}.</b> Buy one {n1} share and sell {_x(h)} {n2} shares short. It costs {_x(v0)} and pays {_x(v1)} in both states.</p>"
        full = ("<p>Two shares that move together can cancel each other's risk. Buy one and sell the right number of the other. Then you have made your own risk-free asset.</p>"
                f"<p><b>Step 1: how many to sell short?</b> The {n1} share moves by {_x(Su)} − {_x(Sd)} = {_x(Su - Sd)} between the states. The {n2} share moves by {_x(Mu)} − {_x(Md)} = {_x(Mu - Md)}. "
                f"Sell {_x(Su - Sd)}/{_x(Mu - Md)} = {_x(h)} {n2} shares for each {n1} share.</p>"
                f"<p><b>Step 2: the value in one year.</b> After a rise {_x(Su)} − {_x(h)} × {_x(Mu)} = {_x(v1)}. After a fall {_x(Sd)} − {_x(h)} × {_x(Md)} = {_x(v1)}.</p>"
                + f"<p><b>Step 3: the cost today.</b> {_x(S)} − {_x(h)} × {_x(M)} = {_x(v0)}.</p>"
                f"<p><b>Step 4: the return.</b> {_x(v1)}/{_x(v0)} − 1 = {fmt(svar)}.</p>"
                f"<p><b>Check:</b> with this rate both shares give the same risk-neutral probability of a rise, {_x(P.n.pi, 4)}. So the prices fit together.</p>"
                "<p><b>Remember:</b> if someone offers another risk-free rate, there is an arbitrage.</p>")
        return sporsmal(q, _alt(r, svar, fmt, feller, avst=.0015), kort, full, tall=tallsvar(enhet="%", skala=100, rel=.002, abs=.012),
                        hjelp=hjelp3("This is about making a risk-free investment out of two shares that move together.",
                                     "Buy one share and sell short so many of the other that the total value is the same in both states. Return = value in one year/cost today − 1.",
                                     "<p><b>Step 1: how much does each share move</b> between the two states?</p><p><b>Step 2: find the number to sell short.</b> Divide the first difference by the second.</p>"
                                     "<p><b>Step 3: check the value in both states.</b> It must be the same number.</p><p><b>Step 4: find the cost today</b> and then the return.</p>"
                                     "<p><b>Watch out:</b> the money from the short sale reduces what you pay today.</p>"))

    if slag in ("call", "mange"):
        utb = f"The call pays {_x(Su)} − {_x(K)} = {_x(Zu)} after a rise and 0 after a fall."
        kontrakt, ting = f"A European call on {n1} has a strike of {_k(K)} and expires in one year.", "call"
    elif slag == "put":
        utb = f"The put pays 0 after a rise and {_x(K)} − {_x(Sd)} = {_x(Zd)} after a fall."
        kontrakt, ting = f"A European put on {n1} has a strike of {_k(K)} and expires in one year.", "put"
    elif slag == "node":
        put_ = Zd > Zu
        utb = f"In year 1 the {'put' if put_ else 'call'} is worth {_x(Zu)} after a rise and {_x(Zd)} after a fall. These values play the role of the payoffs."
        kontrakt = f"A European {'put' if put_ else 'call'} on {n1} expires in year 2. You have found that in year 1 it is worth {_k(Zu)} after a rise and {_k(Zd)} after a fall."
        ting = "put" if put_ else "call"
    else:
        a_, b_ = (f"pays you {_k(Zu)}" if Zu > 0 else f"costs you {_k(-Zu)}"), (f"pays you {_k(Zd)}" if Zd > 0 else f"costs you {_k(-Zd)}")
        utb = f"The contract gives {_x(Zu)} after a rise and {_x(Zd)} after a fall."
        if Zu > 0 and Zd > 0:
            b_ = _k(Zd)
        kontrakt, ting = f"A contract {a_} in one year after a rise and {b_} after a fall.", "contract"
    q += f"<p>{kontrakt}</p>"
    kontroll = f"After a rise {_pluss(rund(P.a * Su, 3), rund(P.b * Mu, 3))} = {_x(P.Zu)}. After a fall {_pluss(rund(P.a * Sd, 3), rund(P.b * Md, 3))} = {_x(P.Zd)}.</p>"
    for x, y, z in ((P.a * Su, P.b * Mu, P.Zu), (P.a * Sd, P.b * Md, P.Zd)):
        _stem(rund(x, 3) + rund(y, 3), z)
    start = ("<p>With a risk-free asset you would use Δ shares and the amount B. Here the second share takes the place of the risk-free asset.</p>"
             f"<p><b>Step 1: the payoffs.</b> {utb}</p>" + _losning(P, n1, n2))
    slutt = ("<p><b>Check:</b> the portfolio pays the right amount in both states. " + kontroll
             + f"<p><b>Second check:</b> together the two shares imply a risk-free rate of {_x(P.r * 100, 2)}%. Δ and B with that rate give the same price, {_x(P.n.Z)}.</p>"
             "<p><b>Remember:</b> two states need two assets. It does not matter whether one of them is risk-free.</p>")

    if slag in ("put", "kontrakt", "node") or form == "call pris":
        q += f"<p>What does the {ting} cost today?</p>"
        p0 = (S - Sd) / (Su - Sd)
        feller = [("You got the sign of the second share wrong. A short sale brings in money today.", P.a * S - P.b * M),
                  ("You assumed that the risk-free rate is 0. The two shares together imply another rate.", p0 * Zu + (1 - p0) * Zd),
                  ("You swapped the two numbers of shares. Each number belongs to its own share price.", P.b * S + P.a * M),
                  ("You held only the first share and matched one state. The portfolio must pay the right amount in both states.", max(Zu / Su, Zd / Sd) * S),
                  ("You gave both states the same weight and did not discount.", (Zu + Zd) / 2),
                  ("You used Δ shares and forgot the rest of the portfolio.", abs(D1) * S)]
        feller = [(t, v) for t, v in feller if 0 < v < 3.5 * P.Z]
        kort = f"<p><b>{_nok(P.Z)}.</b> The replicating portfolio has {_x(P.a, 4)} {n1} shares and {_x(P.b, 4)} {n2} shares. Cost: {_kost(P)}.</p>"
        full = start + f"<p><b>Step 4: the cost today.</b> {_kost(P)}.</p>" + slutt
        return sporsmal(q, _kr(r, P.Z, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    if form == "mange":
        N = r.choice([1000, 2000, 3000])
        svar = -P.b * N
        q += f"<p>You have sold {tall(N)} of these calls. You hedge by holding the portfolio that replicates them.</p><p>How many {n2} shares must you sell short?</p>"
        fmt = lambda v: tall(v) + NBSP + "shares"
        if abs(svar - round(svar)) > 1e-9:
            raise Avvis("ikke helt antall")
        feller = [(f"That is the number of {n1} shares you buy. The question is about the other share.", P.a * N),
                  ("You used the one-share formula for Δ. It assumes that the rest of the portfolio is risk-free.", D1 * N),
                  (f"You divided the payoff by the movement in the {n2} share. That ignores the first share.", Zu / (Mu - Md) * N),
                  ("You sold one share for each call.", N),
                  ("You matched only the state after a rise.", Zu / Mu * N)]
        kort = f"<p><b>{fmt(svar)}.</b> Per call you need {_x(P.a, 4)} {n1} shares and {_x(P.b, 4)} {n2} shares. Times {tall(N)} calls.</p>"
        full = start + f"<p><b>Step 4: scale up.</b> {tall(N)} × {_x(-P.b, 4)} = {fmt(svar)} sold short. You also buy {tall(N)} × {_x(P.a, 4)} = {fmt(P.a * N)} of {n1}.</p>" + slutt
        return sporsmal(q, _alt(r, svar, fmt, [(t, v) for t, v in feller if v > 0]), kort, full, tall=tallsvar(enhet="shares", rel=.002, abs=.6))

    andre = form.endswith("andre")
    svar, navnet = (P.b, n2) if andre else (P.a, n1)
    q += f"<p>How many {navnet} shares does the replicating portfolio hold for each call? Use a minus sign for a short sale.</p>"
    feller = [(f"You lost the sign. {'A negative' if svar < 0 else 'A positive'} number is needed so that the two positions give 0 after a fall.", -svar),
              (f"That is the number of {n1 if andre else n2} shares. The question is about the other share.", P.a if andre else P.b),
              ("You used the one-share formula for Δ. It assumes that the rest of the portfolio is risk-free.", D1),
              ("You matched only the state after a rise and forgot the state after a fall.", Zu / (Mu if andre else Su)),
              ("You divided the payoff by the movement in the second share. That ignores the first share.", Zu / (Mu - Md)),
              ("You mixed the two states when you solved the equations.", (Zu * Su) / (Mu * Sd - Md * Su) if andre else Zu * Mu / (Mu * Sd - Md * Su))]
    kort = f"<p><b>{tall(svar, 3)} shares.</b> The two equations are {_x(Su)}x + {_x(Mu)}y = {_x(Zu)} and {_x(Sd)}x + {_x(Md)}y = 0. They give x = {_x(P.a, 4)} and y = {_x(P.b, 4)}.</p>"
    full = start + f"<p><b>Step 4: read the signs.</b> You {'buy' if P.a > 0 else 'sell short'} {_x(abs(P.a), 4)} {n1} shares and {'buy' if P.b > 0 else 'sell short'} {_x(abs(P.b), 4)} {n2} shares. The cost is {_kost(P)}.</p>" + slutt
    return sporsmal(q, _andel(r, svar, feller, forst=2), kort, full, tall=tallsvar(enhet="shares", **AND_TOL))


# ---------------------------------------------------------------------------
# tre-korrelert · to aksjer som alltid går samme vei
# ---------------------------------------------------------------------------
HJELP_KORR = hjelp3(
    "This is about two shares that always rise and fall together. There are still only two states, so one share and the risk-free asset can replicate the other share and any contract on it.",
    "Perfectly correlated shares have the same π in the same node. Δ = (Z<sub>u</sub> − Z<sub>d</sub>)/(S<sub>u</sub> − S<sub>d</sub>) and B = (Z<sub>d</sub> − S<sub>d</sub>Δ)/(1 + r<sub>f</sub>), "
    "where Z is what you want to replicate.",
    "<p><b>Step 1: find what the contract pays</b> in each state. Use the price of the right share in each rule.</p>"
    "<p><b>Step 2: choose the share you replicate with.</b> Find Δ and B, or find π from that share.</p>"
    "<p><b>Step 3: find the value today.</b></p>"
    "<p><b>Check:</b> the other share must give the same π. If it does not, one of the shares is mispriced and there is an arbitrage.</p>",
)


@_fam("tre-korrelert", ["pris", "antall", "bytte", "gevinst", "forbud", "best", "callput", "lån", "kurs"],
      tittel="Two perfectly correlated shares", hjelp=HJELP_KORR)
def _(r, form):
    n1, n2 = r.sample(AKSJE, 2)
    rente = _rente(r)
    q1 = 1 + rente
    par = lambda S: [(S, a, b_) for a, b_ in _steg(S, round(rente * 1000), 10, (1.1, 1.5), (.5, .92), pl=(300, 700))]
    S, Su, Sd = r.choice(par(r.choice([80, 100, 120, 140, 150, 160, 180, 200])) or [(0, 0, 0)])
    if not S:
        raise Avvis("ingen kurser")
    pi = (q1 * S - Sd) / (Su - Sd)
    M, Mu, Md = r.choice(par(r.choice([x for x in (80, 100, 120, 140, 150, 160, 180, 200, 250) if x != S])) or [(0, 0, 0)])
    if not M or abs((q1 * M - Md) / (Mu - Md) - pi) > 1e-9 or abs(Mu / M - Su / S) < .02:
        raise Avvis("π er ikke lik")
    rad = lambda m=_x(M), mu=_x(Mu), md=_x(Md): _tab(["Share", "Today", "Rise", "Fall"], [[n1, _x(S), _x(Su), _x(Sd)], [n2, m, mu, md]])
    q = (f"<p>The table shows the prices of {n1} and {n2} shares today and in one year. The two shares always rise and fall together. The risk-free rate is {_pr(rente)} per year.</p>")
    pris = lambda u, d: (pi * u + (1 - pi) * d) / q1
    lik = lambda u, d: (u + d) / 2 / q1
    likt = "You gave both states the same weight. The weights are π and 1 − π."
    udisk = "You did not discount. The payoffs come in one year."
    bytt = FELLE["bytt"]
    piS = f"π = ({_x(q1)} × {_x(S)} − {_x(Sd)})/({_x(Su)} − {_x(Sd)}) = {_x(pi, 4)}"

    if form in ("pris", "antall", "lån"):
        n = _N(S, Su, Sd, Mu, Md, rente)          # kopien av den andre aksjen
        if abs(n.D - rund(n.D, 3)) > 1e-9 or n.D == 1 or abs(n.Z - M) > 1e-8:
            raise Avvis("Δ er ikke pen")
        ledd = (f"<p><b>Step 1: how much do the two shares move?</b> {n2} moves by {_x(Mu)} − {_x(Md)} = {_x(Mu - Md)} between the states. {n1} moves by {_x(Su)} − {_x(Sd)} = {_x(Su - Sd)}.</p>"
                f"<p><b>Step 2: the number of shares.</b> {_dlinje(n)}.</p><p><b>Step 3: the risk-free part.</b> {_blinje(n)}.</p>")
        start = f"<p>The two shares move together, so {_x(n.D, 4)} {n1} shares carry the same risk as one {n2} share. The risk-free asset takes care of the rest.</p>"
        kontroll = _tab(["State", f"{n1} shares", "Risk-free", "Sum"], [["Rise", _x(n.D * Su), _x(n.B * q1), _x(Mu)], ["Fall", _x(n.D * Sd), _x(n.B * q1), _x(Md)]])
        for a, z in ((Su, Mu), (Sd, Md)):
            _stem(rund(n.D * a, 3) + rund(n.B * q1, 3), z)
        slutt = f"<p><b>Check:</b> the portfolio pays the same as one {n2} share in both states.</p>" + kontroll
        if form == "pris":
            q += rad(m="?") + f"<p>What must one {n2} share cost today?</p>"
            feller = [(likt, lik(Mu, Md)), (udisk, M * q1), (f"You used the growth in {n1}. The two shares move in the same direction but not by the same percentage.", Mu * S / Su),
                      (f"You used the fall in {n1}. The two shares move in the same direction but not by the same percentage.", Md * S / Sd),
                      (bytt, pris(Md, Mu)), ("You took the average of the two future prices.", (Mu + Md) / 2)]
            kort = f"<p><b>{_nok(M)}.</b> {n1} gives {piS}. ({_x(pi, 4)} × {_x(Mu)} + {_x(1 - pi, 4)} × {_x(Md)})/{_x(q1)}.</p>"
            full = start + ledd + f"<p><b>Step 4: the cost today.</b> {_zlinje(n)}. The {n2} share pays the same, so it must cost the same.</p>" + slutt + (
                f"<p><b>Check with π.</b> {piS}. ({_x(pi, 4)} × {_x(Mu)} + {_x(1 - pi, 4)} × {_x(Md)})/{_x(q1)} = {_x(M)}.</p><p><b>Remember:</b> perfectly correlated shares have the same π in the same node.</p>")
            return sporsmal(q, _kr(r, M, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))
        q += rad()
        if form == "antall":
            q += f"<p>You want to replicate one {n2} share with {n1} shares and the risk-free asset.</p><p>How many {n1} shares do you need?</p>"
            feller = [("You divided the two prices today. Compare how much the shares move between the states.", M / S),
                      ("You divided the two prices after a rise. Compare how much the shares move between the states.", Mu / Su),
                      ("You turned the fraction around. The movement in the share you want to replicate stands on top.", 1 / n.D),
                      ("You divided the two prices after a fall. Compare how much the shares move between the states.", Md / Sd), ("That is π, not a number of shares.", pi)]
            kort = f"<p><b>{tall(n.D, 3)} shares.</b> {_dlinje(n)}.</p>"
            full = start + ledd + slutt + "<p><b>Remember:</b> Δ is always the difference in what you want to replicate divided by the difference in the share you use.</p>"
            return sporsmal(q, _andel(r, n.D, feller, forst=2), kort, full, tall=tallsvar(enhet="shares", **AND_TOL))
        if abs(n.B) < 5:
            raise Avvis("for liten B")
        q += f"<p>You want to replicate one {n2} share with {n1} shares and the risk-free asset.</p><p>How much do you place in the risk-free asset today? Use a minus sign if you borrow.</p>"
        feller = [("You did not discount. This amount is reached in one year.", n.B * q1), ("You turned the sign around. Money you place is positive and a loan is negative.", -n.B),
                  ("That is the difference between the two share prices today. You do not hold exactly one share.", M - S), (f"That is the value of the {n1} shares. The risk-free part is the rest.", S * n.D),
                  ("You mixed the two states. Prices after a fall belong together.", (Md - Su * n.D) / q1)]
        kort = f"<p><b>{_nok(n.B)}.</b> {_dlinje(n)}. {_blinje(n)}.</p>"
        full = start + ledd + slutt + f"<p><b>The cost:</b> {_zlinje(n)}, which is the price of one {n2} share.</p><p><b>Remember:</b> {'a positive B is a deposit. It makes the portfolio calmer than the share you use.' if n.B > 0 else 'a negative B is a loan. It makes the portfolio more risky than the share you use.'}</p>"
        return sporsmal(q, _kr(r, n.B, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    if form == "gevinst":
        x = r.choice([-6, -5, -4, -3, -2.5, 2.5, 3, 4, 5, 6])
        mark = M + x
        n = _N(S, Su, Sd, Mu, Md, rente)
        if abs(n.D - rund(n.D, 3)) > 1e-9 or not .05 < (q1 * mark - Md) / (Mu - Md) < .95:
            raise Avvis("Δ er ikke pen")
        dyr, svar = x > 0, abs(x)
        q += rad(m=_x(mark)) + f"<p>The {n1} share is correctly priced. You trade one {n2} share and replicate it with {n1} shares and the risk-free asset.</p><p>What riskless profit do you make today?</p>"
        feller = [("You did not discount the profit. This is what it grows to in one year.", svar * q1), (f"You found π from the {n2} share itself. Then you only get its own price back and see no mispricing.", 0),
                  ("You compared the price today with an amount that was not discounted.", abs(mark - M * q1)), ("You gave both states the same weight. The weights are π and 1 − π.", abs(mark - lik(Mu, Md))),
                  ("That is the difference between the two share prices. Compare the share with its replicating portfolio.", abs(mark - S)),
                  (f"You compared with Δ shares of {n1} and forgot the risk-free part.", abs(mark - S * n.D))]
        kort = f"<p><b>{_nok(svar)}.</b> The replicating portfolio costs {_zlinje(n)}. The share costs {_x(mark)}, so it is too {'expensive' if dyr else 'cheap'}.</p>"
        lån = n.B < 0
        rader = ([[f"Sell 1 {n2} short", _x(mark), _x(-Mu), _x(-Md)], [f"Buy {_x(n.D, 4)} {n1}", _x(-n.D * S), _x(n.D * Su), _x(n.D * Sd)],
                  ["Borrow" if lån else "Deposit", _x(-n.B), _x(n.B * q1), _x(n.B * q1)]] if dyr else
                 [[f"Buy 1 {n2}", _x(-mark), _x(Mu), _x(Md)], [f"Sell {_x(n.D, 4)} {n1} short", _x(n.D * S), _x(-n.D * Su), _x(-n.D * Sd)],
                  ["Deposit" if lån else "Borrow", _x(n.B), _x(-n.B * q1), _x(-n.B * q1)]])
        full = (f"<p>One {n2} share can be made from {n1} shares and the risk-free asset. If the two ways cost different amounts, buy the cheap one and sell the expensive one.</p>"
                f"<p><b>Step 1: the number of shares.</b> {_dlinje(n)}.</p><p><b>Step 2: the risk-free part.</b> {_blinje(n)}.</p>"
                f"<p><b>Step 3: the correct price.</b> {_zlinje(n)}. The market price is {_x(mark)}, so the share is too {'expensive' if dyr else 'cheap'}.</p>"
                "<p><b>Step 4: the trades today and what they give in one year.</b></p>" + _tab(["Trade", "Today", "Rise", "Fall"], rader + [["Sum", _x(svar), "0", "0"]])
                + "<p><b>Remember:</b> show that the sum is 0 in both states. That is what makes the profit riskless.</p>")
        return sporsmal(q, _kr(r, float(svar), feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    if form == "forbud":
        K = r.randrange(Sd + 10, Su, 10)
        Zd = K - Sd
        svar = Zd / (Mu - Md)
        if abs(svar - rund(svar, 3)) > 1e-9 or abs(svar - Zd / (Su - Sd)) < .03:
            raise Avvis("ikke pent antall")
        n = _N(M, Mu, Md, 0, Zd, rente)
        assert abs(n.Z - _N(S, Su, Sd, 0, Zd, rente).Z) < 1e-9
        q += rad() + (f"<p>You want to replicate one European put on {n1} with a strike of {_k(K)} that expires in one year. You are not allowed to sell {n1} shares short.</p>"
                      f"<p>How many {n2} shares do you sell short instead?</p>")
        feller = [(f"That is the number of {n1} shares you would have sold. The {n2} share moves by another amount.", Zd / (Su - Sd)),
                  (f"You divided by the price of {n2} today. Divide by the difference between its two future prices.", Zd / M),
                  (f"You divided by the price of {n2} after a fall. Δ compares the two states.", Zd / Md),
                  ("You sold one share for each put.", 1.0), (f"You divided by the fall in {n2} from today's price. Both future prices belong below the line.", Zd / (M - Md)),
                  ("You concluded that the put cannot be replicated. The other share does the same job.", 0.0)]
        kort = f"<p><b>{tall(svar, 3)} shares.</b> The put pays 0 or {_x(Zd)}. {n2} moves by {_x(Mu)} − {_x(Md)} = {_x(Mu - Md)}, so sell {_x(Zd)}/{_x(Mu - Md)}.</p>"
        full = (f"<p>The put on {n1} pays when {n1} falls. But {n2} falls in the same state, so a short position in {n2} gains at the same time.</p>"
                f"<p><b>Step 1: the payoffs.</b> 0 after a rise and {_x(K)} − {_x(Sd)} = {_x(Zd)} after a fall. They depend on {n1}.</p>"
                f"<p><b>Step 2: Δ with {n2}.</b> {_dlinje(n)}. Sell {_x(svar, 4)} shares short.</p>"
                f"<p><b>Step 3: the risk-free part.</b> {_blinje(n)}. This is a deposit.</p>"
                f"<p><b>Check:</b> the portfolio costs {_zlinje(n)}. Replicating with {n1} would have cost the same, {_x(_N(S, Su, Sd, 0, Zd, rente).Z)}.</p>"
                "<p><b>Remember:</b> with two perfectly correlated shares, a ban on short sales of one of them does not stop you. Use the other one.</p>")
        return sporsmal(q, _andel(r, svar, feller, forst=2), kort, full, tall=tallsvar(enhet="shares", **AND_TOL))

    if form == "kurs":
        q += rad(mu="?") + f"<p>There is no arbitrage.</p><p>What does one {n2} share cost in one year if the shares rise?</p>"
        feller = [(f"You used the percentage rise in {n1}. The two shares move in the same direction but not by the same percentage.", M * Su / S),
                  ("You gave both states the same weight. The weights are π and 1 − π.", 2 * q1 * M - Md), ("You forgot the interest. The share must earn the risk-free rate when you weight with π.", (M - (1 - pi) * Md) / pi),
                  ("You swapped π and 1 − π.", (q1 * M - pi * Md) / (1 - pi)),
                  (f"You added the rise in kroner from {n1}. The two shares do not rise by the same amount.", M + Su - S)]
        kort = f"<p><b>{_nok(Mu)}.</b> {n1} gives {piS}. Then ({_x(q1)} × {_x(M)} − {_x(1 - pi, 4)} × {_x(Md)})/{_x(pi, 4)}.</p>"
        full = (f"<p>The shares rise and fall together, so they share the same π. Find it from {n1} and use it on {n2}.</p>"
                f"<p><b>Step 1: π from {n1}.</b> {piS}.</p>"
                f"<p><b>Step 2: write the price of {n2} with π.</b> {_x(M)} = ({_x(pi, 4)} × the price after a rise + {_x(1 - pi, 4)} × {_x(Md)})/{_x(q1)}.</p>"
                f"<p><b>Step 3: solve for the unknown price.</b> ({_x(q1 * M)} − {_x((1 - pi) * Md)})/{_x(pi, 4)} = {_x(Mu)}.</p>"
                f"<p><b>Check with replication:</b> {n2} moves by {_x(Mu - Md)} and {n1} by {_x(Su - Sd)}, so hold {_x((Mu - Md) / (Su - Sd), 4)} {n1} shares. "
                f"With {_x((Md - Sd * (Mu - Md) / (Su - Sd)) / q1)} in the risk-free asset this costs {_x(M)}, exactly like {n2}.</p>"
                "<p><b>Remember:</b> the same state must have the same risk-neutral probability, whichever share you use.</p>")
        _stem((rund(q1 * M, 3) - rund((1 - pi) * Md, 3)) / rund(pi, 4), Mu)
        return sporsmal(q, _kr(r, float(Mu), feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    # ---------- kontrakter på begge aksjene ----------
    q += rad()
    if form == "bytte":
        u, d = max(Mu - Su, 0), max(Md - Sd, 0)
        if min(u, d) > 0 or max(u, d) < 10:
            raise Avvis("skal betale i nøyaktig én tilstand")
        q += f"<p>A contract gives you the right to exchange one {n1} share for one {n2} share in one year.</p><p>What does the contract cost today?</p>"
        gir = lambda hv, a, c: f"{hv} you gain {_x(a)} − {_x(c)} = {_x(a - c)}." if a > c else f"{hv} the exchange would give {_x(a)} − {_x(c)} = {_x(a - c)}. You do not exchange, so the payoff is 0."
        utb = gir("After a rise", Mu, Su) + " " + gir("After a fall", Md, Sd)
        ekstra = [("That is the difference between the two prices today. You exchange in one year and only if it pays off.", abs(M - S)),
                  ("You let the contract cost you money in the bad state. You have a right, not an obligation.", abs(pris(Mu - Su, Md - Sd)))]
        ting = "contract"
    elif form == "best":
        u, d = max(Su, Mu), max(Sd, Md)
        if (Su > Mu) == (Sd > Md):
            raise Avvis("samme aksje er best i begge tilstander")
        q += "<p>A contract pays you the higher of the two share prices in one year.</p><p>What does the contract cost today?</p>"
        utb = f"After a rise the higher price is {_x(u)}. After a fall it is {_x(d)}."
        ekstra = [("That is the higher of the two prices today. The best share is different in the two states.", max(S, M)), ("You added half of each share. The contract pays the better one, not the average.", (S + M) / 2)]
        ting = "contract"
    else:
        K1, K2 = r.randrange(Sd + 10, Su, 10), r.randrange(Md + 10, Mu, 10)
        u, d = Su - K1, K2 - Md
        q += f"<p>A contract consists of a European call on {n1} with a strike of {_k(K1)} and a European put on {n2} with a strike of {_k(K2)}. Both expire in one year.</p><p>What does the contract cost today?</p>"
        utb = f"After a rise only the call pays: {_x(Su)} − {_x(K1)} = {_x(u)}. After a fall only the put pays: {_x(K2)} − {_x(Md)} = {_x(d)}."
        ekstra = [("You left out the put. After a fall it pays.", pris(u, 0)), ("You left out the call. After a rise it pays.", pris(0, d)),
                  (f"You used the price of {n1} for the put as well. Each option has its own share.", pris(u, max(K2 - Sd, 0)))]
        ting = "contract"
    n = _N(S, Su, Sd, u, d, rente)
    m = _N(M, Mu, Md, u, d, rente)
    assert abs(n.Z - m.Z) < 1e-9
    if n.Z < 3 or abs(n.pi - .5) < .03:
        raise Avvis("for liten pris")
    feller = ekstra + [(udisk, n.Z * q1), (likt, lik(u, d)), (bytt, pris(d, u))]
    feller = [(t, v) for t, v in feller if v > 0]
    kort = f"<p><b>{_nok(n.Z)}.</b> The payoffs are {_x(u)} after a rise and {_x(d)} after a fall. {piS}. {_verdilinje(n)}.</p>"
    full = ("<p>The contract depends on two shares, but there are only two states. So treat it like any contract with one payoff after a rise and one after a fall.</p>"
            f"<p><b>Step 1: the payoffs.</b> {utb}</p><p><b>Step 2: π.</b> From {n1}: {piS}. From {n2}: ({_x(q1)} × {_x(M)} − {_x(Md)})/({_x(Mu)} − {_x(Md)}) = {_x(m.pi, 4)}. They agree.</p>"
            f"<p><b>Step 3: the price.</b> {_verdilinje(n)}.</p>"
            f"<p><b>Check with Δ and B.</b> With {n1}: Δ = {_x(n.D, 4)} and B = {_x(n.B)}. With {n2}: Δ = {_x(m.D, 4)} and B = {_x(m.B)}. Both portfolios cost {_x(n.Z)}.</p>"
            "<p><b>Remember:</b> you need only one of the shares and the risk-free asset. Choose the share with the easier numbers.</p>")
    return sporsmal(q, _kr(r, n.Z, feller, forst=1), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-sikring · justere porteføljen etter år 1
# ---------------------------------------------------------------------------
HJELP_SIK = hjelp3(
    "This is about keeping a hedge up to date. The replicating portfolio of today is no longer right in year 1, because Δ has changed.",
    "New trade = Δ in the node − Δ from the year before. Find the new Δ from the two payoffs that can follow the node. The trade is paid with the loan, not with new money.",
    "<p><b>Step 1: find the two payoffs</b> that can follow the node you stand in.</p>"
    "<p><b>Step 2: find the new Δ</b> with these payoffs and the two share prices in year 2.</p>"
    "<p><b>Step 3: compare with what you hold.</b> Buy the difference if the new number is higher. Sell it if the new number is lower.</p>"
    "<p><b>Step 4: follow the money.</b> Shares you buy increase the loan. Shares you sell reduce it.</p>"
    "<p><b>Rule:</b> the seller of an option buys after a rise and sells after a fall.</p>",
)


@_fam("tre-sikring", ["kjøp", "put ned", "lån opp", "selg", "nytt lån", "put opp", "verdi", "null"],
      tittel="Adjusting the hedge in year 1", hjelp=HJELP_SIK)
def _(r, form):
    navn, bank, rente = r.choice(AKSJE), r.choice(BANK), _rente(r)
    T = _tre(r, rente, lik=r.random() < .7)
    slag = "put" if form.startswith("put") else r.choice(["call", "put"]) if form == "null" else "call"
    K = r.randrange(T.Sdd + 10, T.Suu, 10)
    Z, _u = _utbetalinger(T, slag, K)
    L = _L(T, Z, rente)
    ned = form in ("selg", "put ned") or (form == "null" and r.random() < .5)
    n, i = (L.d, 2) if ned else (L.u, 0)
    N = 10000
    H0 = int(rund(L.o.D * N))                    # aksjer i dag, negativt når de er solgt short
    H1 = n.D * N
    if abs(H1 - round(H1)) > 1e-6 or abs(n.D) > .999 or abs(n.D) < .05 or abs(L.o.D) > .95 or abs(L.o.D) < .06 or abs(H1 - H0) < 400:
        raise Avvis("for liten eller for enkel handel")
    H1 = round(H1)
    handel = H1 - H0                             # positivt er kjøp
    hv, Sn = ("falls", T.Sd) if ned else ("rises", T.Su)
    lån0 = int(rund(-L.o.B * N, -1))
    aks = lambda v: tall(v) + NBSP + "shares"
    AKS = tallsvar(enhet="shares", rel=.002, abs=1.1)
    holder = (f"holds {tall(H0)} shares and has a loan of {_k(lån0)}" if slag == "call" else f"has sold {tall(-H0)} shares short and has {_k(-lån0)} in the risk-free asset")
    q = _intro(navn, T, rente) + (f"<p>{bank} has sold {tall(N)} European {slag}s with a strike of {_k(K)} that expire in year 2. It hedges with the replicating portfolio. Today the bank {holder}. "
                                  f"The share price {hv} to {_k(Sn)} in year 1.</p>")
    Zu, Zd = n.Zu, n.Zd
    før = f"{'holds' if H0 > 0 else 'is short'} {tall(abs(H0))} shares"
    allerede = f"The bank already holds {tall(H0)} shares." if H0 > 0 else f"The bank is already short {tall(-H0)} shares."
    trenger = f"needs {tall(H1)} shares" if H1 > 0 else f"must be short {tall(-H1)} shares"
    steg = (f"<p><b>Step 1: the payoffs that can follow.</b> From {_x(Sn)} the share price goes to {_x(n.Su)} or {_x(n.Sd)}. The {slag} then pays {_x(Zu)} or {_x(Zd)}.</p>"
            f"<p><b>Step 2: the new Δ.</b> {_dlinje(n)}. For {tall(N)} {slag}s the bank {trenger}.</p>")
    sum0 = (L.o.D * Sn, L.o.B * n.q)
    sum1 = (n.D * Sn, n.B)
    _stem(rund(sum0[0], 3) + rund(sum0[1], 3), n.Z)
    _stem(rund(sum1[0], 3) + rund(sum1[1], 3), n.Z)
    tab = _tab(["Per option", "Shares", "Risk-free", "Sum"], [["Before", _x(sum0[0]), _x(sum0[1]), _x(n.Z)], ["After", _x(sum1[0]), _x(sum1[1]), _x(n.Z)]])
    slutt = "<p><b>Check per option:</b> the portfolio is worth the same before and after the trade, so no new money is needed.</p>" + tab
    regel = ("<p><b>Remember:</b> the seller of an option buys shares after a rise and sells shares after a fall. "
             + ("The call moves more like the share when the share price is high." if slag == "call" else "The put reacts more to the share price when the share price is low.") + "</p>")
    ut = ("<p>A replicating portfolio fits for one step only. In year 1 you find a new Δ and trade the difference.</p>" + steg)

    if form in ("kjøp", "selg", "put opp", "put ned"):
        kjøp = handel > 0
        sp = {"kjøp": "How many shares must the bank buy?", "selg": "How many shares must the bank sell?", "put opp": "How many shares must the bank buy back?",
              "put ned": "How many more shares must the bank sell short?"}[form]
        q += f"<p>{sp}</p>"
        svar = abs(handel)
        an = L.u if ned else L.d
        feller = [(f"That is the total {'short position' if slag == 'put' else 'number of shares'} after the trade. {allerede}", abs(H1)),
                  (f"You used Δ after a {'rise' if ned else 'fall'}. The share price went the other way.", abs(an.D * N - H0)),
                  ("You kept one share per option. The hedge needs only Δ shares per option.", abs(N - abs(H0))),
                  ("You used π in the node instead of Δ.", abs(n.pi * N - abs(H0))),
                  (f"You divided the payoff by the share price in the node. Δ compares the two prices that can follow.", abs(max(Zu, Zd) / Sn * N - abs(H0))),
                  ("You added the old and the new position. You trade only the difference.", abs(H1) + abs(H0))]
        verb = {"kjøp": "buy", "selg": "sell", "put opp": "buy back", "put ned": "sell short another"}[form]
        kort = f"<p><b>{aks(svar)}.</b> The new Δ is {_x(n.D, 4)}, so the bank {trenger}. It {før} from before.</p>"
        full = (ut + f"<p><b>Step 3: the trade.</b> The bank {før} from before. It must {verb} {tall(max(abs(H1), abs(H0)))} − {tall(min(abs(H1), abs(H0)))} = {aks(svar)}.</p>"
                f"<p><b>Step 4: the money.</b> The trade is worth {tall(svar)} × {_x(Sn)} = {_k(svar * Sn)}. "
                + ("The bank borrows this amount." if kjøp and slag == "call" else "The bank takes it from the risk-free asset." if kjøp else "The bank uses it to pay down the loan." if slag == "call" else "The bank puts it in the risk-free asset.")
                + "</p>" + slutt + regel)
        return sporsmal(q, _alt(r, svar, aks, [(t, v) for t, v in feller if v > 0], forst=2), kort, full, tall=AKS)

    kr0 = lambda v: _nok(v, 0)
    if form == "verdi":
        d0, b0 = rund(L.o.D, 4), rund(-L.o.B, 3)
        svar = d0 * T.Su - b0 * n.q
        q = _intro(navn, T, rente) + (f"<p>Today the replicating portfolio for one European call that expires in year 2 holds {_x(d0, 4)} shares and has a loan of {_k(b0)}. The share price rises to {_k(T.Su)} in year 1.</p>"
                                      "<p>What is this portfolio worth then?</p>")
        feller = [("You forgot the interest on the loan. After one year you owe more than you borrowed.", d0 * T.Su - b0), ("You used today's share price. The shares are worth more after a rise.", d0 * T.S0 - b0 * n.q),
                  ("That is the value of the shares. Subtract the loan with interest.", d0 * T.Su), ("You added the loan. It is money you owe.", d0 * T.Su + b0 * n.q),
                  ("That is what the portfolio cost today.", L.Z)]
        kort = f"<p><b>{_nok(svar)}.</b> The shares are worth {_x(d0, 4)} × {_x(T.Su)} = {_x(d0 * T.Su)}. The loan has grown to {_x(b0)} × {_x(n.q)} = {_x(b0 * n.q)}.</p>"
        _stem(rund(d0 * T.Su, 3) - rund(b0 * n.q, 3), svar)
        if abs(svar - n.Z) > .02:
            raise Avvis("avrundingen flytter svaret")
        full = ("<p>The replicating portfolio must be worth exactly what the call is worth, in every node. So its value tells you the call price in year 1.</p>"
                f"<p><b>Step 1: the shares.</b> {_x(d0, 4)} × {_x(T.Su)} = {_x(d0 * T.Su)}.</p>"
                f"<p><b>Step 2: the loan with interest.</b> {_x(b0)} × {_x(n.q)} = {_x(b0 * n.q)}.</p>"
                f"<p><b>Step 3: the value.</b> {_x(d0 * T.Su)} − {_x(b0 * n.q)} = {_x(svar)}.</p>"
                f"<p><b>Check:</b> the strike is {_k(K)}, so the call pays {_x(Z[0])} or {_x(Z[1])} from this node. {_nodetekst(n)}" + (" The small difference is rounding." if rund(n.Z, 3) != rund(svar, 3) else "") + "</p>"
                f"<p><b>What happens next:</b> the new Δ is {_x(n.D, 4)}. You buy {_x(n.D - d0, 4)} more shares and borrow the money.</p>"
                "<p><b>Remember:</b> the value just before the trade equals the value just after it.</p>")
        return sporsmal(q, _kr(r, svar, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL),
                        hjelp=hjelp3("This is about following a replicating portfolio one year ahead, before anything is traded.",
                                     "Value in year 1 = number of shares × the new share price − loan × (1 + r<sub>f</sub>).",
                                     "<p><b>Step 1: value the shares</b> at the share price in the node.</p><p><b>Step 2: let the loan grow</b> with one year of interest.</p>"
                                     "<p><b>Step 3: subtract.</b> The result is also the value of the option in that node.</p>"))
    if form == "lån opp":
        svar = handel * Sn
        q += "<p>How much more must the bank borrow when it adjusts the hedge?</p>"
        feller = [("You used today's share price. The bank buys in year 1, at the new price.", handel * T.S0), ("That is the price of all the shares after the trade. The bank already owns most of them.", H1 * Sn),
                  ("That is the whole loan after the trade. The question is about the extra amount.", -n.B * N), ("That is the interest on the old loan.", lån0 * rente),
                  ("You bought one share per option.", (N - H0) * Sn)]
        kort = f"<p><b>{kr0(svar)}.</b> The new Δ is {_x(n.D, 4)}, so the bank buys {tall(H1)} − {tall(H0)} = {tall(handel)} shares at {_k(Sn)}.</p>"
        full = (ut + f"<p><b>Step 3: the trade.</b> {tall(H1)} − {tall(H0)} = {tall(handel)} shares to buy.</p><p><b>Step 4: the money.</b> {tall(handel)} × {_x(Sn)} = {kr0(svar)}. The bank borrows it.</p>"
                f"<p><b>Check with the loan:</b> the old loan with interest is {_k(lån0)} × {_x(n.q)} = {kr0(lån0 * n.q)}. The new loan should be {tall(N)} × {_x(-n.B, 4)} = {kr0(-n.B * N)}. "
                "The difference is the amount above, apart from rounding.</p>" + slutt + regel)
        return sporsmal(q, _alt(r, svar, kr0, feller, forst=2), kort, full, tall=tallsvar(enhet="NOK", rel=.004, abs=Sn * 2))
    if form == "nytt lån":
        svar = -n.B * N
        q += "<p>How large is the bank's loan just after it has adjusted the hedge?</p>"
        feller = [("That is the old loan with interest. The bank also borrows to buy more shares.", lån0 * n.q), ("You did not discount. This is what the bank owes in year 2.", svar * n.q),
                  ("That is only the new borrowing. The old loan with interest comes in addition.", handel * Sn), ("You forgot the interest on the old loan.", lån0 + handel * Sn),
                  ("That is the value of all the shares. The loan covers only a part of it.", H1 * Sn)]
        kort = f"<p><b>{kr0(svar)}.</b> Per call: {_dlinje(n)} and {_blinje(n)}. Times {tall(N)} calls.</p>"
        _stem(rund(-n.B, 3) * N / 10, svar / 10, 0)
        full = (ut + f"<p><b>Step 3: the new loan.</b> {_blinje(n)} per call. Times {tall(N)} calls: {kr0(rund(-n.B, 3) * N)}.</p>"
                f"<p><b>Check by following the money:</b> the old loan with interest is {_k(lån0)} × {_x(n.q)} = {kr0(lån0 * n.q)}. The bank buys {tall(H1)} − {tall(H0)} = {tall(handel)} shares for "
                f"{kr0(handel * Sn)}. Together: {kr0(lån0 * n.q + handel * Sn)}. The difference is rounding.</p>" + slutt + regel)
        return sporsmal(q, _alt(r, svar, kr0, feller, forst=2), kort, full, tall=tallsvar(enhet="NOK", rel=.003))
    # form == "null"
    verb = "buys" if handel > 0 else "sells"
    q += "<p>The bank adjusts the hedge so that it is fully hedged for the next year.</p><p>How much new money must the bank put in from outside?</p>"
    feller = [(f"That is what the bank {verb} shares for. {'The loan or the risk-free asset pays for them.' if handel > 0 else 'It goes into the risk-free part of the portfolio.'}", abs(handel) * Sn),
              ("That is the change in the value of the options. The portfolio has already changed by the same amount.", abs(n.Z - L.Z) * N),
              ("That is the value of all the options in the node. The portfolio is already worth this much.", n.Z * N),
              ("That is the interest for one year. It is already included in the portfolio.", abs(lån0) * rente)]
    kort = f"<p><b>{kr0(0)}.</b> The bank {verb} {tall(abs(handel))} shares, but the money {'comes from' if handel > 0 else 'goes to'} the risk-free part of the portfolio.</p>"
    full = (ut + f"<p><b>Step 3: the trade.</b> The bank goes from {tall(H0)} to {tall(H1)} shares. It {verb} {tall(abs(handel))} shares for {kr0(abs(handel) * Sn)}.</p>"
            f"<p><b>Step 4: where does the money go?</b> The bank {'borrows it or takes it from the risk-free asset' if handel > 0 else 'puts it in the risk-free asset or pays down the loan'}. The total value of the portfolio does not change.</p>"
            + slutt + "<p><b>Remember:</b> a replicating portfolio is self-financing. You pay the price today and nothing more until the option expires.</p>")
    return sporsmal(q, _alt(r, 0.0, kr0, feller), kort, full, tall=tallsvar(enhet="NOK", rel=.002, abs=60))


# ---------------------------------------------------------------------------
# tre-arbitrasje · opsjonen er feilpriset i treet
# ---------------------------------------------------------------------------
HJELP_ARB = hjelp3(
    "This is about an option whose market price differs from the cost of its replicating portfolio. You buy the cheap one, sell the expensive one and keep the difference.",
    "Riskless profit today = the difference between the market price and S<sub>0</sub>Δ + B. If the option is too expensive, sell it and buy Δ shares and B. If it is too cheap, do the opposite.",
    "<p><b>Step 1: find Δ and B</b> for the option.</p>"
    "<p><b>Step 2: find the correct price,</b> the cost of the replicating portfolio.</p>"
    "<p><b>Step 3: compare with the market price.</b> Decide which one is too expensive.</p>"
    "<p><b>Step 4: list the trades.</b> One line for the option, one for the shares and one for the risk-free asset.</p>"
    "<p><b>Check:</b> the sum of the payments must be 0 in both states. The profit is what is left today.</p>",
)


def _handler(n, mark, slag, antall=1):
    """Arbitrasjen linje for linje: hva du gjør og kontantstrømmen i dag, opp og ned."""
    dyr = mark > n.Z
    f = 1 if dyr else -1                          # 1: selg opsjonen og kjøp kopien
    aks = f * n.D
    rf = f * n.B
    rader = [[f"{'Sell' if dyr else 'Buy'} the {slag}", _x(f * mark), _x(-f * n.Zu), _x(-f * n.Zd)],
             [f"{'Buy' if aks > 0 else 'Short'} {_x(abs(n.D), 4)} shares", _x(-aks * n.S), _x(aks * n.Su), _x(aks * n.Sd)],
             ["Deposit" if rf > 0 else "Borrow", _x(-rf), _x(rf * n.q), _x(rf * n.q)]]
    for a, b_, c in ((f * mark, -aks * n.S, -rf), (-f * n.Zu, aks * n.Su, rf * n.q), (-f * n.Zd, aks * n.Sd, rf * n.q)):
        _stem(rund(a, 3) + rund(b_, 3) + rund(c, 3), a + b_ + c)
    assert abs(-f * n.Zu + aks * n.Su + rf * n.q) < 1e-9 and abs(-f * n.Zd + aks * n.Sd + rf * n.q) < 1e-9
    return _tab(["Trade", "Today", "Rise", "Fall"], rader + [["Sum", _x(abs(mark - n.Z)), "0", "0"]])


@_fam("tre-arbitrasje", ["dyr call", "handler call", "billig put", "aksjer", "år1", "handler put", "slutt", "toår"],
      tittel="Arbitrage when the option is mispriced", hjelp=HJELP_ARB)
def _(r, form):
    navn, rente = r.choice(AKSJE), _rente(r)
    q1 = 1 + rente
    if form in ("år1", "toår"):
        T = _tre(r, rente, lik=r.random() < .75)
        slag = r.choice(["call", "put"])
        K = r.randrange(T.Sdd + 10, T.Suu, 10)
        Z, _u = _utbetalinger(T, slag, K)
        L = _L(T, Z, rente)
        opp = r.random() < .5
        n = L.o if form == "toår" else L.u if opp else L.d
    else:
        S, Su, Sd = _ettsteg(r, rente)
        slag = "put" if "put" in form else "call" if "call" in form else r.choice(["call", "put"])
        K = r.randrange(Sd + 10, Su, 10)
        n = _N(S, Su, Sd, _call(Su, K) if slag == "call" else _put(Su, K), _call(Sd, K) if slag == "call" else _put(Sd, K), rente)
    if n.Z < 6 or abs(n.D) > .97 or abs(n.D) < .1:
        raise Avvis("for lett opsjon")
    dyr = {"dyr call": True, "billig put": False}.get(form, r.random() < .5)
    mark = rund(n.Z + (1 if dyr else -1) * r.uniform(1.2, 4.5), 0)
    gev = abs(mark - n.Z)
    if (mark > n.Z) != dyr or gev < .8 or mark < 3 or not min(n.Zu, n.Zd) / q1 < mark < max(n.Zu, n.Zd) / q1:
        raise Avvis("markedsprisen passer ikke")
    hva = "too expensive" if dyr else "too cheap"
    kopi = (f"<p><b>Step 1: the payoffs.</b> {_x(n.Zu)} after a rise and {_x(n.Zd)} after a fall.</p>" if form != "toår" else
            f"<p><b>Step 1: the values in year 1.</b> After a rise: {_nodetekst(L.u)} After a fall: {_nodetekst(L.d)}</p>")
    d = 5
    kopi += f"<p><b>Step 2: Δ and B.</b> {_dlinje(n, d)}. {_blinje(n, d)}.</p><p><b>Step 3: the correct price.</b> {_zlinje(n, d)}. The market price is {_x(mark)}, so the {slag} is {hva}.</p>"
    start = "<p>The option and its replicating portfolio give the same payments. If they cost different amounts today, you buy the cheap one and sell the expensive one.</p>"
    feller = [("You did not discount when you found the correct price.", abs(mark - n.Z * n.q)),
              ("You gave both states the same weight. The weights are π and 1 − π.", abs(mark - (n.Zu + n.Zd) / 2 / n.q)),
              ("You swapped π and 1 − π when you found the correct price.", abs(mark - ((1 - n.pi) * n.Zu + n.pi * n.Zd) / n.q)),
              ("That is the correct price. The profit is the difference from the market price.", n.Z),
              ("That is the whole market price. You must also pay for the replicating portfolio.", mark),
              ("You added interest. The question is about the profit today.", gev * n.q)]
    if form in ("år1", "toår"):
        q = _intro(navn, T, rente) + f"<p>A European {slag} with a strike of {_k(K)} expires in year 2."
    else:
        q = _utfall(navn, S, Su, Sd, rente) + f"<p>A European {slag} with a strike of {_k(K)} expires in one year."

    if form.startswith("handler"):
        q += f" It trades at {_k(mark)}.</p><p>Which trades give a riskless profit today?</p>"
        D, Bx = _x(abs(n.D), 4), _k(abs(n.B))
        if abs(n.D - rund(n.D, 4)) > 1e-9:
            raise Avvis("Δ er ikke pen")
        kj, sg, ln_, inn = f"buy {D} shares", f"short {D} shares", f"borrow {Bx}", f"deposit {Bx}"
        S_, B_ = f"Sell the {slag}", f"Buy the {slag}"
        # kopien av en call er aksjer og lån, kopien av en put er short aksjer og innskudd
        kopikjøp, kopisalg = ((kj, ln_), (sg, inn)) if slag == "call" else ((sg, inn), (kj, ln_))
        riktig = f"{S_}, {kopikjøp[0]} and {kopikjøp[1]}" if dyr else f"{B_}, {kopisalg[0]} and {kopisalg[1]}"
        motsatt = f"{B_}, {kopisalg[0]} and {kopisalg[1]}" if dyr else f"{S_}, {kopikjøp[0]} and {kopikjøp[1]}"
        samme = f"{S_}, {kopisalg[0]} and {kopisalg[1]}" if dyr else f"{B_}, {kopikjøp[0]} and {kopikjøp[1]}"
        en = (f"{S_}, {'buy' if slag == 'call' else 'short'} one share and {'borrow' if slag == 'call' else 'deposit'} {Bx}" if dyr else f"{B_}, {'short' if slag == 'call' else 'buy'} one share and {'deposit' if slag == 'call' else 'borrow'} {Bx}")
        alt = [R(riktig),
               F(motsatt, f"These are the opposite trades. They lose money today, because the {slag} is {hva}."),
               F(samme, "The shares do not protect you here. They lose money in the same state as the option position."),
               F(en, f"One share is too much. The hedge needs {D} shares per {slag}.")]
        kort = f"<p><b>{riktig}.</b> The replicating portfolio costs {_x(n.Z)} and the {slag} costs {_x(mark)}. The profit today is {_x(gev)}.</p>"
        full = start + kopi + "<p><b>Step 4: the trades and the payments.</b></p>" + _handler(n, mark, slag) + "<p><b>Remember:</b> the sum is 0 in both states, so the money you get today is riskless.</p>"
        return sporsmal(q, alt, kort, full)

    if form == "år1":
        hv = "rises" if opp else "falls"
        q += f" The share price {hv} to {_k(n.S)} in year 1. The {slag} then trades at {_k(mark)}.</p><p>How large a riskless profit can you make in year 1 on one {slag}?</p>"
        feller += [("You used today's π. The moves from this node are different, so the node has its own π.", abs(mark - (L.o.pi * n.Zu + (1 - L.o.pi) * n.Zd) / n.q))]
    elif form == "toår":
        N = r.choice([100, 200, 500])
        q += f" It trades at {_k(mark)} today.</p><p>How large a riskless profit can you make today if you trade {tall(N)} {slag}s?</p>"
        svar = gev * N
        fmt = lambda v: _nok(v, 0)
        feller = [("You used today's π in every node. Each node has its own π.", abs(mark - _gal(L, "samme")) * N), ("You priced the option with equal weights on all outcomes.", abs(mark - _gal(L, "likt")) * N),
                  ("You discounted one year only when you found the correct price.", abs(mark - _gal(L, "en")) * N), ("You swapped π and 1 − π when you found the correct price.", abs(mark - _gal(L, "bytt")) * N),
                  ("That is the value of the options, not the profit.", n.Z * N), ("You did not discount when you found the correct price.", abs(mark - _gal(L, "udisk")) * N)]
        kort = f"<p><b>{fmt(svar)}.</b> The {slag} should cost {_x(n.Z)} and trades at {_x(mark)}. That is {_x(gev)} per {slag}, times {tall(N)}.</p>"
        if svar < 100 or rund(svar, 0) != rund(rund(gev, 3) * N, 0):
            raise Avvis("for liten gevinst")
        full = (start + kopi + f"<p><b>Step 4: the trades today, per {slag}.</b> The payments in year 1 are the values you found in step 1.</p>" + _handler(n, mark, slag)
                + f"<p><b>Step 5: scale up.</b> {tall(N)} × {_x(gev)} = {fmt(svar)}.</p>"
                "<p><b>Remember:</b> in year 1 you must adjust the number of shares to the new Δ. Then the hedge also holds in year 2, with no new money.</p>")
        return sporsmal(q, _alt(r, svar, fmt, feller, forst=2), kort, full, tall=tallsvar(enhet="NOK", rel=.002, abs=.06 * N))
    elif form == "aksjer":
        N = r.choice([1000, 2000, 5000])
        svar = abs(n.D) * N
        if abs(svar - round(svar)) > 1e-9:
            raise Avvis("ikke helt antall")
        kjøper = (n.D > 0) == dyr
        q += f" It trades at {_k(mark)}. You {'sell' if dyr else 'buy'} {tall(N)} {slag}s and want a riskless profit.</p><p>How many shares must you {'buy' if kjøper else 'sell short'} at the same time?</p>"
        fmt = lambda v: tall(v) + NBSP + "shares"
        Zx = max(n.Zu, n.Zd)
        feller = [("You traded one share per option. The option moves less than the share.", N), ("You used π instead of Δ. π is a probability, not a number of shares.", n.pi * N),
                  ("You divided the payoff by today's share price. Divide by the difference between the two future prices.", Zx / n.S * N),
                  ("You used the price of the option divided by the share price. The hedge depends on how much the prices move.", mark / n.S * N),
                  ("You divided by the change in the share price in one direction only. Both future prices belong below the line.", Zx / (n.Su - n.S if n.Zu > n.Zd else n.S - n.Sd) * N)]
        kort = f"<p><b>{fmt(svar)}.</b> {_dlinje(n, d)} per {slag}, times {tall(N)}.</p>"
        full = (start + kopi + f"<p><b>Step 4: scale up.</b> {tall(N)} × {_x(abs(n.D), 5)} = {fmt(svar)}. You {'sell' if dyr else 'buy'} the {slag}s, so the shares must {'gain when the ' + slag + 's cost you money' if dyr else 'lose when the ' + slag + 's pay'}.</p>"
                f"<p><b>The trades per {slag}:</b></p>" + _handler(n, mark, slag) + "<p><b>Remember:</b> without the shares you only have a bet on the share price.</p>")
        return sporsmal(q, _alt(r, svar, fmt, feller, forst=2), kort, full, tall=tallsvar(enhet="shares", rel=.002, abs=.6))
    elif form == "slutt":
        svar = gev * q1
        q += f" It trades at {_k(mark)}. You trade one {slag} and its replicating portfolio. You place the profit in the risk-free asset.</p><p>How much do you have in one year?</p>"
        feller = [("That is the profit today. It earns interest for one year.", gev), ("You discounted the profit. It grows with the interest rate.", gev / q1),
                  ("You did not discount when you found the correct price.", abs(mark - n.Z * n.q)), ("You gave both states the same weight. The weights are π and 1 − π.", abs(mark - (n.Zu + n.Zd) / 2 / n.q) * q1),
                  ("That is the interest alone.", gev * rente), ("You swapped π and 1 − π when you found the correct price.", abs(mark - ((1 - n.pi) * n.Zu + n.pi * n.Zd) / n.q) * q1)]
        kort = f"<p><b>{_nok(svar)}.</b> The correct price is {_x(n.Z)}, so the profit today is {_x(gev)}. In one year it is {_x(gev)} × {_x(q1)}.</p>"
        _stem(rund(gev, 3) * q1, svar)
        full = (start + kopi + "<p><b>Step 4: the trades.</b></p>" + _handler(n, mark, slag) + f"<p><b>Step 5: one year later.</b> The three positions cancel in both states. You are left with {_x(gev)} × {_x(q1)} = {_x(svar)}.</p>"
                "<p><b>Remember:</b> you may take the profit today or at expiry. The two amounts differ only by the interest.</p>")
        return sporsmal(q, _kr(r, svar, [(t, v) for t, v in feller if v > .1], forst=1), kort, full, tall=tallsvar(**KR_TOL))
    else:
        q += f" It trades at {_k(mark)}.</p><p>How large a riskless profit can you make today on one {slag}?</p>"
    kort = f"<p><b>{_nok(gev)}.</b> The replicating portfolio costs {_zlinje(n, d)}. The {slag} costs {_x(mark)}, so {'sell the ' + slag + ' and buy' if dyr else 'buy the ' + slag + ' and sell'} the portfolio.</p>"
    full = (start + kopi + f"<p><b>Step 4: the trades{' in year 1' if form == 'år1' else ' today'}.</b></p>" + _handler(n, mark, slag).replace("<th>Today</th>", "<th>Now</th>" if form == "år1" else "<th>Today</th>")
            + f"<p><b>Check with π.</b> {_nodetekst(n)}</p><p><b>Remember:</b> on the exam you show all three trades and that the sum is 0 in both states.</p>")
    return sporsmal(q, _kr(r, gev, [(t, v) for t, v in feller if v > .1], forst=2), kort, full, tall=tallsvar(**KR_TOL))


# ---------------------------------------------------------------------------
# tre-trepapirer · tre papirer i to tilstander
# ---------------------------------------------------------------------------
HJELP_TRE = hjelp3(
    "This is about three securities and two possible states. Any two of the securities can replicate the third.",
    "Find the numbers x and y of two securities that give the right payment in both states. The price of what you replicate is x times the first price plus y times the second price.",
    "<p><b>Step 1: write one equation per state</b> for the two securities you use.</p>"
    "<p><b>Step 2: solve for the two numbers.</b> A negative number means a short sale.</p>"
    "<p><b>Step 3: find the cost today.</b> This is the correct price of the third security.</p>"
    "<p><b>Step 4: compare with the market price</b> if there is one. Buy what is cheap and sell what is expensive.</p>"
    "<p><b>Check:</b> put the numbers back into both states.</p>",
)

_TREPAR = []


def _trepar():
    """To papirer som går hver sin vei, med heltallige priser og en rimelig rente: (S, Su, Sd, M, Mu, Md)."""
    if not _TREPAR:
        for Su in range(110, 200, 10):
            for Sd in range(40, 100, 10):
                for Mu in range(40, 110, 10):
                    for Md in range(110, 190, 10):
                        for S in range(90, 131, 5):
                            for M in range(80, 131, 5):
                                det = Mu * Sd - Md * Su
                                qu, qd = (M * Sd - S * Md) / det, (S * Mu - M * Su) / det
                                if qu > .3 and qd > .3 and .015 <= 1 / (qu + qd) - 1 <= .055:
                                    _TREPAR.append((S, Su, Sd, M, Mu, Md))
    return _TREPAR


@_fam("tre-trepapirer", ["pris", "gevinst", "antall", "tilstand", "rente", "opsjon", "mange", "tilstand ned"],
      tittel="Three securities and two states", hjelp=HJELP_TRE)
def _(r, form):
    pen = lambda x, d=3: abs(x - rund(x, d)) < 1e-9
    a_, b_, c_ = "Nord", "Sør", "Vest"
    for _i in range(800):
        t = r.choice(_trepar())
        S, Su, Sd, M, Mu, Md = t
        if form.startswith("tilstand"):
            Zu, Zd = (0, 1) if form.endswith("ned") else (1, 0)
            P = _To(t, Zu, Zd)
            if pen(P.a) and pen(P.b) and pen(P.qu) and pen(P.qd) and abs(P.Z - .5) > .03:
                break
        elif form == "rente":
            P = _To(t, 100, 100)
            if pen(P.a) and pen(P.b) and pen(P.Z) and abs(P.r - rund(P.r, 2)) > .0005:
                break
        elif form == "opsjon":
            K = r.randrange(Sd + 10, Su, 10)
            P = _To(t, Su - K, 0)
            if pen(P.a) and pen(P.b) and P.Z > 5 and max(abs(P.a), abs(P.b)) < 3:
                break
        else:
            Zu, Zd = r.choice([(130, 100), (100, 130), (150, 90), (90, 150), (120, 80), (80, 120), (60, 140), (140, 60), (110, 60), (60, 110), (200, 80), (80, 200)])
            P = _To(t, Zu, Zd)
            if pen(P.a) and pen(P.b) and .1 < abs(P.a) < 3 and .1 < abs(P.b) < 3 and abs(P.a - P.b) > .05 and abs(abs(P.a) - 1) > .01 and abs(abs(P.b) - 1) > .01:
                if form == "mange" and P.b > 0:
                    continue
                break
    else:
        raise Avvis("fant ikke papirer som passer")
    a, b, Zu, Zd = P.a, P.b, P.Zu, P.Zd
    rad3 = lambda pris: [c_, pris, _x(Zu), _x(Zd)]
    to = [[a_, _x(S), _x(Su), _x(Sd)], [b_, _x(M), _x(Mu), _x(Md)]]
    hode = ["Asset", "Today", "Boom", "Recession"]
    likn = (f"<ul><li>Boom: {_x(Su)}x + {_x(Mu)}y = {_x(Zu)}</li><li>Recession: {_x(Sd)}x + {_x(Md)}y = {_x(Zd)}</li></ul>")
    los = (f"Multiply the first equation by {_x(Sd)} and the second by {_x(Su)}. Subtract, so that x disappears: y = ({_x(Zu)} × {_x(Sd)} − {_x(Zd)} × {_x(Su)})/({_x(Mu)} × {_x(Sd)} − {_x(Md)} × {_x(Su)}) = {_x(b, 4)}. "
           f"Then x = ({_x(Zu)} − {_p(b, 4)} × {_x(Mu)})/{_x(Su)} = {_x(a, 4)}.")
    kost = f"{_x(a, 4)} × {_x(S)} + {_p(b, 4)} × {_x(M)} = {_x(P.Z, 4 if form.startswith('tilstand') else 3)}"
    kontroll = _tab(["State", a_, b_, "Sum"], [["Boom", _x(a * Su), _x(b * Mu), _x(Zu)], ["Recession", _x(a * Sd), _x(b * Md), _x(Zd)]])
    for x, y, z in ((a * Su, b * Mu, Zu), (a * Sd, b * Md, Zd)):
        _stem(rund(x, 3) + rund(y, 3), z)
    avr = "" if abs(rund(rund(P.qu, 4) * Zu + rund(P.qd, 4) * Zd, 3) - rund(P.Z, 3)) < 1e-9 else ", apart from rounding"
    tilst = f"<p><b>Second check:</b> NOK 1 in the boom costs {_x(P.qu, 4)} today and NOK 1 in the recession costs {_x(P.qd, 4)}. {_x(P.qu, 4)} × {_x(Zu)} + {_x(P.qd, 4)} × {_x(Zd)} = {_x(P.Z)}{avr}.</p>".replace("NOK 1", "NOK" + NBSP + "1")
    innl = "<p>In one year the economy is either in a boom or in a recession. The table shows {} securities and what they pay.</p>"

    if form in ("tilstand", "tilstand ned", "rente"):
        q = innl.format("two") + _tab(hode, to)
        if form == "rente":
            svar = P.r
            q += "<p>There is no other security, but you can combine these two.</p><p>What yearly risk-free return can you earn?</p>"
            fmt = lambda v: pst(v, 2)
            _stem(100 / rund(P.Z, 3) - 1, svar, 5)
            feller = [(f"You took the average return on {a_}. That is an uncertain return with made-up probabilities.", (Su + Sd) / 2 / S - 1), (f"You took the average return on {b_}. That is an uncertain return with made-up probabilities.", (Mu + Md) / 2 / M - 1),
                      ("You divided the gain by the payment in one year. A return is measured from what you pay today.", 1 - P.Z / 100), ("You bought one of each. The sum still depends on the state.", ((Su + Mu) + (Sd + Md)) / 2 / (S + M) - 1),
                      ("You concluded that no safe return exists. The two securities can be combined into one.", 0.0)]
            kort = f"<p><b>{fmt(svar)}.</b> {_x(a, 4)} {a_} and {_x(b, 4)} {b_} pay 100 in both states. They cost {_x(P.Z)} today.</p>"
            full = ("<p>A risk-free investment pays the same in both states. You can build it from the two securities.</p>"
                    f"<p><b>Step 1: one equation per state.</b> Let x be the units of {a_} and y the units of {b_}. Let the portfolio pay 100 in both states.</p>" + likn + f"<p><b>Step 2: solve.</b> {los}</p>"
                    f"<p><b>Step 3: the cost today.</b> {kost}.</p><p><b>Step 4: the return.</b> 100/{_x(P.Z)} − 1 = {fmt(svar)}.</p><p><b>Check:</b> the payments are safe.</p>" + kontroll
                    + "<p><b>Remember:</b> you may choose any safe payment, for example 1 or 100. The return is the same.</p>")
            return sporsmal(q, _alt(r, svar, fmt, feller, avst=.0015), kort, full, tall=tallsvar(enhet="%", skala=100, rel=.002, abs=.012),
                            hjelp=hjelp3("This is about building a risk-free investment out of two risky securities.", "Find x and y so that the portfolio pays the same amount in both states. Return = payment/cost today − 1.",
                                         "<p><b>Step 1: choose a safe payment,</b> for example 100.</p><p><b>Step 2: write one equation per state</b> and solve for the two numbers.</p>"
                                         "<p><b>Step 3: find the cost today.</b></p><p><b>Step 4: find the return</b> from the cost to the payment.</p>"))
        svar, annen = P.Z, (P.qd if form == "tilstand" else P.qu)
        i = "boom" if form == "tilstand" else "recession"
        q += f"<p>A new contract pays {_k(1)} in the {i} and nothing in the {'recession' if i == 'boom' else 'boom'}.</p><p>What does the contract cost today? Use three decimals.</p>"
        pi = svar / (P.qu + P.qd)
        fmt = lambda v: _nok(v, 3)
        feller = [("That is the price of the contract that pays in the other state.", annen), ("That is the risk-neutral probability. You must also discount it one year.", pi), ("You gave both states the same weight and discounted.", (P.qu + P.qd) / 2),
                  ("You gave both states the same weight. The prices of the two securities decide the weights.", .5), ("That is the price of a payment in both states.", P.qu + P.qd)]
        _midt(svar)
        kort = f"<p><b>{fmt(svar)}.</b> Hold {_x(a, 4)} {a_} and {_x(b, 4)} {b_}. The cost is {kost}.</p>"
        full = ("<p>Replicate the contract with the two securities. The portfolio must pay 1 in one state and 0 in the other.</p>"
                f"<p><b>Step 1: one equation per state.</b> Let x be the units of {a_} and y the units of {b_}.</p>" + likn + f"<p><b>Step 2: solve.</b> {los}</p><p><b>Step 3: the cost today.</b> {kost}.</p><p><b>Check:</b> the payments are right.</p>" + kontroll
                + f"<p><b>Second check:</b> the price for the other state is {_x(annen, 4)}. Then {a_} should cost {_x(P.qu, 4)} × {_x(Su)} + {_x(P.qd, 4)} × {_x(Sd)} = {_x(S)}, which is right.</p>"
                "<p><b>Remember:</b> such a price is called a state price. With the two state prices you can price any contract in one line.</p>")
        return sporsmal(q, _alt(r, svar, fmt, feller, forst=2, avst=.012), kort, full, tall=tallsvar(enhet="NOK", rel=.002, abs=.0011))

    start = f"<p>Two states need two securities. {a_} and {b_} can replicate anything that pays in these two states.</p>"
    if form == "opsjon":
        q = innl.format("two") + _tab(hode, to) + f"<p>A European call on {a_} has a strike of {_k(K)} and expires in one year.</p><p>What does the call cost today?</p>"
        feller = [("You gave both states the same weight.", Zu / 2), ("That is the discounted payoff in the boom. The call pays nothing in the recession.", Zu * (P.qu + P.qd)), (f"You used the price for a payment in the recession. The call pays in the boom.", P.qd * Zu),
                  (f"You divided the payoff by the price of {a_} in the boom and held that many. Then the recession does not fit.", Zu / Su * S), ("You swapped the two numbers. Each number belongs to its own price.", a * M + b * S), ("That is what you would earn by using the call today.", S - K if S > K else None),
                  (f"You got the sign of {b_} wrong. A short sale brings in money today.", a * S - b * M)]
        ting, sis = "call", f"<p><b>Step 1: the payoffs.</b> {_x(Su)} − {_x(K)} = {_x(Zu)} in the boom and 0 in the recession.</p>"
    else:
        ting, sis = c_, ""
    if form in ("pris", "opsjon"):
        if form == "pris":
            q = innl.format("three") + _tab(hode, to + [rad3("?")]) + f"<p>What must {c_} cost today?</p>"
            feller = [(f"You took the average of the prices of {a_} and {b_}. The payments decide the price.", (S + M) / 2), ("You swapped the two numbers. Each number belongs to its own price.", a * M + b * S), ("You gave both states the same weight and did not discount.", (Zu + Zd) / 2),
                      ("You did not discount. The payments come in one year.", P.Z * (1 + P.r)), ("You gave both states the same weight. The prices of the two other securities decide the weights.", (Zu + Zd) / 2 * (P.qu + P.qd)), (("You subtracted one of the two positions. Both numbers are positive, so you buy both.", abs(a * S - b * M)) if a > 0 and b > 0 else
                       ("You got the sign of the short position wrong. A short sale brings in money today.", abs(a) * S + abs(b) * M))]
        nr = 2 if form == "opsjon" else 1
        kort = f"<p><b>{_nok(P.Z)}.</b> {_x(a, 4)} {a_} and {_x(b, 4)} {b_} pay the same as {'the call' if form == 'opsjon' else c_} in both states. Cost: {kost}.</p>"
        full = (start + sis + f"<p><b>Step {nr}: one equation per state.</b> Let x be the units of {a_} and y the units of {b_}.</p>" + likn + f"<p><b>Step {nr + 1}: solve.</b> {los}</p><p><b>Step {nr + 2}: the cost today.</b> {kost}.</p>"
                "<p><b>Check:</b> the payments are right.</p>" + kontroll + tilst + "<p><b>Remember:</b> you did not need a probability or a risk-free rate. The two known prices contain all you need.</p>")
        return sporsmal(q, _kr(r, P.Z, [(t, v) for t, v in feller if v is not None and v > 0], forst=1), kort, full, tall=tallsvar(**KR_TOL))

    if form == "gevinst":
        mark = rund(P.Z + r.choice([-1, 1]) * r.uniform(1.5, 6), 0)
        svar = abs(mark - P.Z)
        if svar < 1 or not min(Zu, Zd) * (P.qu + P.qd) < mark < max(Zu, Zd) * (P.qu + P.qd):
            raise Avvis("markedsprisen passer ikke")
        dyr = mark > P.Z
        q = innl.format("three") + _tab(hode, to + [rad3(_x(mark))]) + f"<p>{a_} and {b_} are correctly priced. You trade one unit of {c_} and replicate it with the other two.</p><p>What riskless profit do you make today?</p>"
        feller = [("You gave both states the same weight and did not discount.", abs(mark - (Zu + Zd) / 2)), (f"You compared {c_} with the average of the two other prices.", abs(mark - (S + M) / 2)), ("You did not discount when you found the correct price.", abs(mark - P.Z * (1 + P.r))),
                  ("You swapped the two numbers in the replicating portfolio.", abs(mark - a * M - b * S)), ("That is what the profit grows to in one year. The question is about today.", svar * (1 + P.r)), ("You assumed that three market prices always fit together. Here they do not.", 0.0),
                  ("That is the correct price, not the profit.", P.Z)]
        f = 1 if dyr else -1
        ord_ = lambda x: "Buy" if x > 0 else "Short"
        tab = _tab(["Trade", "Today", "Boom", "Recession"], [[f"{'Short' if dyr else 'Buy'} 1 {c_}", _x(f * mark), _x(-f * Zu), _x(-f * Zd)], [f"{ord_(f * a)} {_x(abs(a), 4)} {a_}", _x(-f * a * S), _x(f * a * Su), _x(f * a * Sd)],
                                                               [f"{ord_(f * b)} {_x(abs(b), 4)} {b_}", _x(-f * b * M), _x(f * b * Mu), _x(f * b * Md)], ["Sum", _x(svar), "0", "0"]])
        _stem(rund(f * mark, 3) + rund(-f * a * S, 3) + rund(-f * b * M, 3), svar)
        kort = f"<p><b>{_nok(svar)}.</b> {c_} should cost {kost}. It costs {_x(mark)}, so it is too {'expensive' if dyr else 'cheap'}.</p>"
        full = (start + f"<p><b>Step 1: one equation per state.</b> Let x be the units of {a_} and y the units of {b_}.</p>" + likn + f"<p><b>Step 2: solve.</b> {los}</p><p><b>Step 3: the correct price.</b> {kost}. The market price is {_x(mark)}, so {c_} is too {'expensive' if dyr else 'cheap'}.</p>"
                "<p><b>Step 4: the trades.</b></p>" + tab + "<p><b>Remember:</b> the sum is 0 in both states. The money you get today is riskless.</p>")
        return sporsmal(q, _kr(r, svar, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    q = innl.format("three") + _tab(hode, to + [rad3(_x(P.Z))])
    if form == "antall":
        q += f"<p>You want to replicate one unit of {c_} with {a_} and {b_}.</p><p>How many units of {a_} do you hold? Use a minus sign for a short sale.</p>"
        feller = [(f"That is the number of {b_}. The question is about {a_}.", b), ("You matched only the boom and forgot the recession.", Zu / Su), ("You matched only the recession and forgot the boom.", Zd / Sd), ("You lost the sign.", -a),
                  (f"You used the one-share formula for Δ. It assumes that the other security is risk-free.", (Zu - Zd) / (Su - Sd)), ("You divided the two prices today. The payments decide the numbers.", P.Z / S)]
        kort = f"<p><b>{tall(a, 3)} units.</b> The equations are {_x(Su)}x + {_x(Mu)}y = {_x(Zu)} and {_x(Sd)}x + {_x(Md)}y = {_x(Zd)}. They give x = {_x(a, 4)} and y = {_x(b, 4)}.</p>"
        full = (start + f"<p><b>Step 1: one equation per state.</b> Let x be the units of {a_} and y the units of {b_}.</p>" + likn + f"<p><b>Step 2: solve.</b> {los}</p><p><b>Check:</b> the payments are right.</p>" + kontroll
                + f"<p><b>The cost:</b> {kost}. That is the price of {c_}, so the three prices fit together.</p><p><b>Remember:</b> always put the numbers back into both states. It takes ten seconds and finds most errors.</p>")
        return sporsmal(q, _andel(r, a, feller, forst=2), kort, full, tall=tallsvar(enhet="units", **AND_TOL))
    N = r.choice([100, 200, 400, 500])
    svar = -b * N
    if not pen(svar, 0):
        raise Avvis("ikke helt antall")
    q += f"<p>You sell {N} units of {c_}. You want a hedge that pays exactly what you owe in both states, using only {a_} and {b_}.</p><p>How many units of {b_} must you sell short?</p>"
    fmt = lambda v: tall(v) + NBSP + "units"
    feller = [(f"That is the number of {a_} you buy. The question is about {b_}.", a * N), (f"You sold one {b_} for each {c_}.", N), ("You matched only the boom and forgot the recession.", Zu / Mu * N), ("You matched only the recession and forgot the boom.", Zd / Md * N),
              (f"You divided the prices of {c_} and {b_} today. The payments decide the numbers.", P.Z / M * N)]
    kort = f"<p><b>{fmt(svar)}.</b> One unit of {c_} equals {_x(a, 4)} {a_} and {_x(b, 4)} {b_}. Times {N} units.</p>"
    full = (start + f"<p><b>Step 1: one equation per state.</b> Let x be the units of {a_} and y the units of {b_}, per unit of {c_}.</p>" + likn + f"<p><b>Step 2: solve.</b> {los}</p>"
            f"<p><b>Step 3: scale up.</b> {N} × {_x(-b, 4)} = {fmt(svar)} of {b_} sold short. You also buy {N} × {_x(a, 4)} = {fmt(a * N)} of {a_}.</p><p><b>Check per unit:</b> the payments are right.</p>" + kontroll
            + "<p><b>Remember:</b> a negative number in the solution is a short sale. You receive money today and pay in both states.</p>")
    return sporsmal(q, _alt(r, svar, fmt, [(t, v) for t, v in feller if v > 0], forst=1), kort, full, tall=tallsvar(enhet="units", rel=.002, abs=.6))


# ---------------------------------------------------------------------------
# tre-bs · Black-Scholes (formelen står på formelarket)
# ---------------------------------------------------------------------------
def _Nd(x):
    """Standard normalfordeling."""
    return .5 * (1 + erf(x / 2 ** .5))


HJELP_BS = hjelp3(
    "This is about the Black-Scholes formula. It prices a European option on a share without dividends when the share price can change all the time.",
    "C<sub>0</sub> = S<sub>0</sub>N(d<sub>1</sub>) − Ke<sup>−r<sub>f</sub>T</sup>N(d<sub>2</sub>). d<sub>1</sub> = (ln(S<sub>0</sub>/K) + r<sub>f</sub>T)/(σ√T) + ½σ√T and d<sub>2</sub> = d<sub>1</sub> − σ√T. "
    "T is in years and r<sub>f</sub> is a continuous rate.",
    "<p><b>Step 1: write down</b> S<sub>0</sub>, K, r<sub>f</sub>, σ and T. Turn months into years.</p>"
    "<p><b>Step 2: find σ√T.</b> You need it twice.</p>"
    "<p><b>Step 3: find d<sub>1</sub>,</b> then d<sub>2</sub>.</p>"
    "<p><b>Step 4: find the present value of the strike,</b> Ke<sup>−r<sub>f</sub>T</sup>.</p>"
    "<p><b>Step 5: put the numbers into the formula.</b> For a put, find the call first and use put-call parity.</p>",
)


@_fam("tre-bs", ["call", "d1", "put", "sikring", "d2", "paritet", "lån", "rente"], tittel="Black-Scholes", hjelp=HJELP_BS)
def _(r, form):
    navn = r.choice(AKSJE)
    S = r.choice([60, 75, 80, 90, 100, 110, 120, 140, 150, 160, 180, 200, 240, 250])
    K = S + r.choice([-20, -15, -10, -5, 5, 10, 15, 20])
    sig, rf = r.choice([.2, .25, .3, .35, .4]), r.choice([.02, .03, .04, .05])
    T, ttekst = r.choice([(.25, "three months"), (.5, "six months"), (1, "one year"), (2, "two years")])
    if K < 50 or abs(K / S - 1) > .2:
        raise Avvis("for langt unna pengene")
    st = sig * T ** .5
    d1 = (log(S / K) + rf * T) / st + st / 2
    d2 = d1 - st
    pv = K * exp(-rf * T)
    n1, n2 = rund(_Nd(d1), 4), rund(_Nd(d2), 4)
    C = S * n1 - pv * n2                            # med de fire desimalene leseren får oppgitt
    P = C - S + pv
    nøyaktig = S * _Nd(d1) - pv * _Nd(d2)
    P2 = pv * (1 - _Nd(d2)) - S * (1 - _Nd(d1))      # puten direkte, uavhengig av pariteten
    assert abs(P2 - (nøyaktig - S + pv)) < 1e-9
    if abs(C - nøyaktig) > .02 or C < 3 or P < 3:
        raise Avvis("for liten pris eller for grov tabell")
    if form == "rente":
        a = r.choice([.02, .025, .03, .035, .04, .045, .05, .06])
        svar = log(1 + a)
        q = f"<p>The risk-free rate is {_pr(a)} per year with annual compounding. You want to use it in the Black-Scholes formula.</p><p>Which continuous rate do you use?</p>"
        fmt = lambda v: pst(v, 3)
        feller = [("You used the annual rate directly. The formula uses e, so the rate must be continuous.", a), ("You went the wrong way. This turns a continuous rate into an annual one.", exp(a) - 1),
                  ("You divided the rate by one plus the rate. That is a discount rate.", a / (1 + a)), ("You doubled the rate and took the logarithm of two years, but forgot to divide by two.", log((1 + a) ** 2))]
        kort = f"<p><b>{fmt(svar)}.</b> ln(1 + {_x(a, 4)}) = {tall(svar, 5)}.</p>"
        full = ("<p>With a continuous rate, NOK 1 grows to e<sup>r<sub>f</sub>T</sup>. The two rates must give the same amount after one year.</p>"
                f"<p><b>Step 1: set the two equal.</b> e<sup>r<sub>f</sub></sup> = {_x(1 + a, 4)}.</p><p><b>Step 2: take the logarithm.</b> r<sub>f</sub> = ln({_x(1 + a, 4)}) = {tall(svar, 5)}, which is {fmt(svar)}.</p>"
                f"<p><b>Check:</b> e<sup>{tall(svar, 5)}</sup> = {_x(rund(exp(rund(svar, 5)), 4), 4)}. The continuous rate is always a little lower than the annual one, because it earns interest on interest all the time.</p>"
                "<p><b>Remember:</b> trees use 1 + r<sub>f</sub> per year. Black-Scholes uses e. Do not mix them.</p>").replace("NOK 1 ", "NOK" + NBSP + "1 ")
        return sporsmal(q, _alt(r, svar, fmt, feller, fast=1, rel=.008), kort, full, tall=tallsvar(enhet="%", skala=100, rel=.001, abs=.0025),
                        hjelp=hjelp3("This is about the interest rate that belongs in the Black-Scholes formula. The formula discounts with e.", "e<sup>r</sup> = 1 + annual rate. Take the natural logarithm on both sides.",
                                     "<p><b>Step 1: write 1 + the annual rate.</b></p><p><b>Step 2: take ln</b> of it.</p><p><b>Check:</b> the continuous rate should be slightly lower than the annual rate.</p>"))

    fakta = f"<p>A {navn} share costs {_k(S)} and pays no dividends. The volatility is {_pr(sig)} per year. The continuous risk-free rate is {_pr(rf)} per year.</p>"
    ops = lambda slag: f"A European {slag} has a strike of {_k(K)} and expires in {ttekst}."
    dline = f"d<sub>1</sub> = {_x(d1)} and d<sub>2</sub> = {_x(d2)}"
    Tt = _x(T)
    dreg = (f"σ√T = {_x(sig)} × √{Tt} = {_x(st, 4)}. d<sub>1</sub> = (ln({_x(S)}/{_x(K)}) + {_x(rf)} × {Tt})/{_x(st, 4)} + ½ × {_x(st, 4)} = {_x(d1)}. d<sub>2</sub> = {_x(d1)} − {_x(st, 4)} = {_x(d2)}.")
    _stem(rund(d1, 3) - rund(st, 4), d2)
    _stem((log(S / K) + rf * T) / rund(st, 4) + rund(st, 4) / 2, d1)
    pvt = f"{_x(K)} × e<sup>−{_x(rf)} × {Tt}</sup> = {_x(pv)}"
    tabN = f"N(d<sub>1</sub>) = {tall(n1, 4)} and N(d<sub>2</sub>) = {tall(n2, 4)}"

    if form in ("d1", "d2"):
        svar = d1 if form == "d1" else d2
        if abs(svar) < .06 or abs(d1 - d2) < .05:
            raise Avvis("for nær null")
        ln_ = log(S / K)
        q = fakta + f"<p>{ops('call')}</p><p>What is {'d<sub>1</sub>' if form == 'd1' else 'd<sub>2</sub>'} in the Black-Scholes formula?</p>"
        if form == "d1":
            feller = [("That is d<sub>2</sub>. You subtracted the last term instead of adding it.", d2), ("You left out the last term, ½σ√T.", d1 - st / 2), ("You turned the fraction around. It is the share price divided by the strike.", (log(K / S) + rf * T) / st + st / 2),
                      ("You left out the interest rate in the first term.", ln_ / st + st / 2), ("You used S<sub>0</sub>/K without the logarithm.", (S / K + rf * T) / st + st / 2), ("You used σT instead of σ√T.", (ln_ + rf * T) / (sig * T) + sig * T / 2 if T != 1 else None)]
        else:
            feller = [("That is d<sub>1</sub>. Subtract σ√T to get d<sub>2</sub>.", d1), ("You added σ√T. It must be subtracted from d<sub>1</sub>.", d1 + st), ("You subtracted only half of σ√T.", d1 - st / 2), ("You turned the fraction around. It is the share price divided by the strike.", (log(K / S) + rf * T) / st - st / 2),
                      ("You left out the interest rate in the first term.", ln_ / st - st / 2), ("You subtracted σT instead of σ√T.", d1 - sig * T if T != 1 else None)]
        feller = [(t, v) for t, v in feller if v is not None]
        kort = f"<p><b>{tall(svar, 3)}.</b> {dreg}</p>"
        full = ("<p>The formula looks heavy, but it has only two parts. Find σ√T first, because you use it several times.</p>"
                f"<p><b>Step 1: the time.</b> {ttekst.capitalize()} is T = {Tt}.</p><p><b>Step 2: σ√T.</b> {_x(sig)} × √{Tt} = {_x(st, 4)}.</p>"
                f"<p><b>Step 3: the first part.</b> ln({_x(S)}/{_x(K)}) = {_x(ln_, 5)}. Add {_x(rf)} × {Tt} = {_x(rf * T, 4)} and divide by {_x(st, 4)}. That gives {_x((ln_ + rf * T) / st, 4)}.</p>"
                f"<p><b>Step 4: d<sub>1</sub>.</b> Add ½ × {_x(st, 4)}: d<sub>1</sub> = {_x(d1)}.</p><p><b>Step 5: d<sub>2</sub>.</b> {_x(d1)} − {_x(st, 4)} = {_x(d2)}.</p>"
                "<p><b>Remember:</b> d<sub>2</sub> is always the smaller of the two. A strike above the share price pulls both of them down.</p>")
        return sporsmal(q, _alt(r, svar, lambda v: tall(v, 3), feller, forst=1, avst=.012), kort, full, tall=tallsvar(rel=.002, abs=.0025))

    if form == "sikring":
        N = r.choice([1000, 5000, 10000, 20000])
        svar = n1 * N
        q = f"<p>A European call on {navn} shares has {tabN}. A bank has sold {tall(N)} of these calls.</p><p>How many shares must the bank hold to be hedged today?</p>"
        q = f"<p>A bank has sold {tall(N)} European calls on {navn} shares. {ops('call')[:-1].replace('A European call has a', 'They have a').replace('and expires', 'and expire')}. You have found {tabN}.</p><p>How many shares must the bank hold to be hedged today?</p>"
        fmt = lambda v: tall(v) + NBSP + "shares"
        feller = [("You used N(d<sub>2</sub>). It belongs to the loan, not to the shares.", n2 * N), ("You used one share per call. The call moves less than the share.", N), ("That is the difference between the two numbers. Δ is N(d<sub>1</sub>) alone.", (n1 - n2) * N),
                  ("You used 1 − N(d<sub>1</sub>). That is the short position that belongs to the put.", (1 - n1) * N), ("You multiplied by the present value of the strike divided by the share price.", n2 * pv / S * N)]
        kort = f"<p><b>{fmt(svar)}.</b> Δ = N(d<sub>1</sub>) = {tall(n1, 4)} shares per call, times {tall(N)} calls.</p>"
        full = ("<p>Black-Scholes has the same structure as the tree: price = shares minus a loan.</p>"
                f"<p><b>Step 1: read the formula.</b> C<sub>0</sub> = S<sub>0</sub>N(d<sub>1</sub>) − Ke<sup>−r<sub>f</sub>T</sup>N(d<sub>2</sub>). The first term is N(d<sub>1</sub>) shares. The second term is the loan.</p>"
                f"<p><b>Step 2: Δ.</b> N(d<sub>1</sub>) = {tall(n1, 4)} shares per call.</p><p><b>Step 3: scale up.</b> {tall(N)} × {tall(n1, 4)} = {fmt(svar)}.</p>"
                "<p><b>Remember:</b> the hedge is right only for a moment. When the share price moves, d<sub>1</sub> changes and the bank must trade again. It buys after a rise and sells after a fall.</p>")
        return sporsmal(q, _alt(r, svar, fmt, feller, forst=1), kort, full, tall=tallsvar(enhet="shares", rel=.002, abs=1.1),
                        hjelp=hjelp3("This is about hedging a sold call with shares. You must find the number of shares in the replicating portfolio.",
                                     "In the Black-Scholes formula, Δ of a call = N(d<sub>1</sub>). The second term of the formula is the loan.",
                                     "<p><b>Step 1: compare the formula with the tree.</b> Price = Δ shares plus B. Which part of the formula is multiplied by the share price?</p><p><b>Step 2: read Δ</b> per call.</p>"
                                     "<p><b>Step 3: multiply</b> with the number of calls.</p>"))
    if form == "lån":
        svar = pv * n2
        q = fakta + f"<p>{ops('call')} You have found {tabN}. You want to replicate one call.</p><p>How much do you borrow today?</p>"
        feller = [("You did not discount the strike.", K * n2), ("You used N(d<sub>1</sub>). It belongs to the shares, not to the loan.", pv * n1), ("That is the value of the shares you buy.", S * n1), ("That is the whole present value of the strike. Multiply it by N(d<sub>2</sub>).", pv),
                  ("That is the price of the call. The loan is the part you subtract in the formula.", C)]
        kort = f"<p><b>{_nok(svar)}.</b> {pvt}. Times N(d<sub>2</sub>) = {tall(n2, 4)}.</p>"
        _stem(rund(pv, 3) * n2, svar)
        full = ("<p>Black-Scholes has the same structure as the tree: price = shares minus a loan. The second term is the loan.</p>"
                f"<p><b>Step 1: the present value of the strike.</b> {pvt}.</p><p><b>Step 2: the loan.</b> {_x(pv)} × {tall(n2, 4)} = {_x(svar)}.</p>"
                f"<p><b>Check:</b> the shares cost {_x(S)} × {tall(n1, 4)} = {_x(S * n1)}. Shares minus loan is {_x(S * n1)} − {_x(svar)} = {_x(S * n1 - svar)}, which is the price of the call.</p>"
                "<p><b>Remember:</b> N(d<sub>1</sub>) belongs to the shares and N(d<sub>2</sub>) belongs to the loan.</p>")
        _stem(rund(S * n1, 3) - rund(svar, 3), S * n1 - svar)
        return sporsmal(q, _kr(r, svar, feller, forst=2), kort, full, tall=tallsvar(**KR_TOL))

    ledd1, ledd2 = S * n1, pv * n2
    _stem(rund(ledd1, 3) - rund(ledd2, 3), C)
    if form == "call":
        q = fakta + f"<p>{ops('call')} You have found {tabN}.</p><p>What does the call cost?</p>"
        feller = [("You did not discount the strike.", S * n1 - K * n2), ("You swapped N(d<sub>1</sub>) and N(d<sub>2</sub>). N(d<sub>1</sub>) belongs to the share price.", S * n2 - pv * n1), ("You used N(d<sub>1</sub>) in both terms.", (S - pv) * n1),
                  ("That is the price of the put with the same strike.", P), ("You used N(d<sub>2</sub>) in both terms.", (S - pv) * n2), ("You discounted the share price as well. It is already a value today.", S * exp(-rf * T) * n1 - pv * n2)]
        kort = f"<p><b>{_nok(C)}.</b> {pvt}. Then {_x(S)} × {tall(n1, 4)} − {_x(pv)} × {tall(n2, 4)}.</p>"
        full = (f"<p>The call price is the value of the shares in the replicating portfolio minus the loan.</p><p><b>Step 1: the present value of the strike.</b> {pvt}.</p>"
                f"<p><b>Step 2: the share term.</b> {_x(S)} × {tall(n1, 4)} = {_x(ledd1)}.</p><p><b>Step 3: the loan term.</b> {_x(pv)} × {tall(n2, 4)} = {_x(ledd2)}.</p><p><b>Step 4: the price.</b> {_x(ledd1)} − {_x(ledd2)} = {_x(C)}.</p>"
                f"<p><b>Where the two numbers come from:</b> {dreg}</p>"
                f"<p><b>Check:</b> a call must cost at least S<sub>0</sub> − PV(K) = {_x(S - pv)} and never less than 0. {_x(C)} is above both.</p><p><b>Remember:</b> only the strike is discounted.</p>")
        return sporsmal(q, _kr(r, C, [(t, v) for t, v in feller if v > .5], forst=2), kort, full, tall=tallsvar(enhet="NOK", rel=.002, abs=.06))
    if form == "paritet":
        q = fakta + f"<p>{ops('call')} It costs {_k(rund(C, 3))}.</p><p>What does a European put with the same strike and the same expiry cost?</p>"
        C_ = rund(C, 3)
        P_ = C_ - S + pv
    else:
        q = fakta + f"<p>{ops('put')} You have found {tabN}.</p><p>What does the put cost?</p>"
        C_, P_ = C, P
    feller = [("You did not discount the strike.", C_ - S + K), ("You turned the parity around. The put is the call minus the share price plus the present value of the strike.", C_ + S - pv), ("You discounted with one plus the rate. The rate is continuous, so use e.", None),
              ("That is the price of the call.", C_), ("You used the difference between the present value of the strike and the share price alone.", abs(pv - S)), ("You discounted the call price as well. It is already a value today.", C_ * exp(-rf * T) - S + pv)]
    feller = [(t, v) for t, v in feller if v is not None and v > .5]
    _stem(rund(C_, 3) - S + rund(pv, 3), P_)
    kort = f"<p><b>{_nok(P_)}.</b> {pvt}. " + (f"The call costs {_x(C_)}. " if form == "put" else "") + f"Parity: {_x(C_)} − {_x(S)} + {_x(pv)}.</p>"
    full = ("<p>The formula sheet gives only the call. Put-call parity turns the call price into the put price.</p>"
            f"<p><b>Step 1: the present value of the strike.</b> {pvt}.</p>"
            + (f"<p><b>Step 2: the call.</b> {_x(S)} × {tall(n1, 4)} − {_x(pv)} × {tall(n2, 4)} = {_x(ledd1)} − {_x(ledd2)} = {_x(C_)}.</p>" if form == "put" else f"<p><b>Step 2: the call</b> is given: {_x(C_)}.</p>")
            + f"<p><b>Step 3: parity.</b> The rule is C + PV(K) = P + S, so P = C − S + PV(K). That gives {_x(C_)} − {_x(S)} + {_x(pv)} = {_x(P_)}.</p>"
            + (f"<p><b>Check without parity:</b> PV(K) × (1 − N(d<sub>2</sub>)) − S<sub>0</sub> × (1 − N(d<sub>1</sub>)) = {_x(pv)} × {tall(1 - n2, 4)} − {_x(S)} × {tall(1 - n1, 4)} = {_x(pv * (1 - n2) - S * (1 - n1))}.</p>" if form == "put" else
               f"<p><b>Check:</b> the call plus the present value of the strike is {_x(C_ + rund(pv, 3))}. The put plus the share is {_x(rund(P_, 3) + S)}. They are equal.</p>")
            + "<p><b>Remember:</b> parity holds for European options on the same share with the same strike and expiry. In Black-Scholes, PV(K) = Ke<sup>−r<sub>f</sub>T</sup>.</p>")
    return sporsmal(q, _kr(r, P_, feller, forst=2), kort, full, tall=tallsvar(enhet="NOK", rel=.002, abs=.06))


# ===========================================================================
# Verbale spørsmål. Samme innsikt i hver gruppe, ulike ordlyder og distraktorer.
# ===========================================================================
def _verbal(gruppe, hjelp, sporsmalene):
    """[(q, riktig, [(galt, felle) × 3], kort, full)] blir tre-<gruppe>-s01, -s02 osv."""
    for i, (q, riktig, gale, kort, full) in enumerate(sporsmalene, 1):
        statisk(f"tre-{gruppe}-s{i:02d}", tema="tre", q=q, alternativer=[R(riktig)] + [F(t, f) for t, f in gale], kort=kort, full=full, type="begrep", hjelp=hjelp)


# ---------------------------------------------------------------- hvorfor de virkelige sannsynlighetene ikke betyr noe
_verbal("sannsynlig", hjelp3(
    "This is about what an option price depends on when the option can be replicated.",
    "The price is the cost of the replicating portfolio, S<sub>0</sub>Δ + B. Look at what goes into Δ and B.",
    "<p><b>Step 1: write the formulas for Δ and B.</b> Which numbers do they use?</p>"
    "<p><b>Step 2: ask if the change in the question touches any of these numbers.</b></p>"
    "<p><b>Step 3: remember today's share price.</b> What investors believe about the future is already in it.</p>",
), [
    ("<p>The true probability that a share price rises next year goes from 60% to 80%. Today's share price, the two possible prices next year and the risk-free rate do not change.</p><p>What happens to the price of a call on the share in a one-step tree?</p>",
     "Nothing, because Δ and B do not use the probability",
     [("It rises, because the call now pays off more often", "The call pays off more often. But so does the replicating portfolio. Its cost today has not changed."),
      ("It falls, because a more certain rise means less volatility", "In a tree the volatility is the distance between the two future prices. That distance has not changed."),
      ("It rises, but only if investors are risk averse", "Risk aversion is already in today's share price. The replicating portfolio costs the same for everybody.")],
     "<p><b>Nothing happens.</b> The replicating portfolio pays the same as the call in both states. Its cost depends on the two future prices, today's share price and the risk-free rate.</p>",
     "<p>Think of the call as a package of Δ shares and a loan. The package pays the same as the call after a rise and after a fall. So it does not matter which state is more likely.</p>"
     "<p><b>An example.</b> A share costs 100 and goes to 120 or 90. A call with a strike of 105 pays 15 or 0, so Δ = 15/30 = 0.5. No probability was needed.</p>"
     "<p><b>Why it feels wrong:</b> a higher chance of a rise makes the call look better. But it makes the share look better too. If today's share price still is 100, the market has not changed its view of the value.</p>"
     "<p><b>Remember:</b> the option is priced relative to the share.</p>"),
    ("<p>You have priced an exotic option in a two-year tree. The question gave no probabilities for a rise or a fall. A classmate asks if something is missing.</p><p>What is the best answer?</p>",
     "No. The option is priced relative to the share, so the tree and the rate are enough",
     [("No. When no probabilities are given, you use 50% for each outcome", "Equal weights give a wrong price. The weights are π and 1 − π, which come from the tree and the interest rate."),
      ("Yes. Without them you cannot find the expected payoff, so you cannot find a price", "You do not need the true expected payoff. A portfolio that pays the same in every state has a known cost."),
      ("Yes, but you can estimate them from the historical returns on the share", "Historical returns say something about risk and expected return. They are not used in the price of the option.")],
     "<p><b>Nothing is missing.</b> In every node you can build a portfolio of shares and the risk-free asset that pays the same as the option. Its cost is the price.</p>",
     "<p>This is a common exam question: “Does your answer depend on the probability of a rise?” The full answer has three parts.</p>"
     "<p><b>Part 1: replication.</b> Δ shares and the amount B pay the same as the option in both states.</p>"
     "<p><b>Part 2: no arbitrage.</b> Two investments with the same payments must cost the same. So the price is S<sub>0</sub>Δ + B.</p>"
     "<p><b>Part 3: where the odds went.</b> The true probabilities affect today's share price. Once you know that price, they add nothing.</p>"
     "<p><b>Remember:</b> on the exam, write one sentence for each part.</p>"),
    ("<p>Ada believes that a share rises with a probability of 70%. Bo believes 40%. Both can trade the share at the same price and borrow at the same risk-free rate.</p><p>What are they willing to pay for a call on the share?</p>",
     "The same amount, the cost of the replicating portfolio",
     [("Ada pays more, because she expects a higher payoff", "Ada is optimistic about the share. She can buy shares with a loan at the same cost, so she will not pay more for the call."),
      ("Bo pays more, because a pessimist needs protection", "A call does not protect against a fall. Both can also copy the call at the same cost."),
      ("Each pays the payoff weighted with his or her own probability", "Then the same payments would have two prices. A third person could buy from one, sell to the other and earn a riskless profit.")],
     "<p><b>They agree on the price.</b> Both can buy Δ shares with a loan and get the same payments as the call. None of them pays more than this costs or sells for less.</p>",
     "<p>Two investors may disagree about the future and still agree on the price of an option. What they must agree on is the possible future prices, today's share price and the interest rate.</p>"
     "<p><b>Look at Ada.</b> She thinks the call is a bargain. But if the seller asks for more than S<sub>0</sub>Δ + B, she builds the same payments herself and pays less.</p>"
     "<p><b>Look at Bo.</b> He thinks the call is a bad bet. But if somebody will sell it below S<sub>0</sub>Δ + B, he buys it, sells the replicating portfolio and keeps the difference without risk.</p>"
     "<p><b>Remember:</b> the price comes from no arbitrage, not from opinions about the share.</p>"),
    ("<p>You find π = 0.55 in a node of the tree.</p><p>What does this number tell you?</p>",
     "It is the weight that makes the share earn the risk-free rate",
     [("It is the chance of a rise that investors expect", "Investors want a reward for risk, so they expect more than the risk-free rate. π is lower than their probability when the share has a risk premium."),
      ("It is the chance that the option ends in the money", "π depends on the share prices and the interest rate. It is the same for every option in the node, whatever its strike is."),
      ("It is the number of shares you need in the replicating portfolio", "That is Δ. It uses the payoffs of the option, while π does not.")],
     "<p><b>π is a pricing tool.</b> With the weights π and 1 − π, the share earns exactly the risk-free rate. Then every contract on the share can be priced as a discounted average.</p>",
     "<p>The formula for π contains only the two future share prices, today's share price and the interest rate. No forecast goes in, so no forecast comes out.</p>"
     "<p><b>Test it.</b> A share costs 100 and goes to 120 or 90. With an interest rate of 5%, π = (105 − 90)/(120 − 90) = 0.5. The weighted average is 0.5 × 120 + 0.5 × 90 = 105. That is 100 plus 5% interest.</p>"
     "<p><b>Why it works:</b> the same weights that price the share also price everything that can be replicated with it.</p>"
     "<p><b>Remember:</b> π is not a prediction. It is a short way to do the replication.</p>"),
    ("<p>Good news makes a rise in a share more likely. The same day the call on the share becomes more expensive. A friend says: “So the probabilities matter after all.”</p><p>What is the best reply?</p>",
     "The news raised today's share price. The call followed the share",
     [("You are right. A call costs its expected payoff with the true probabilities", "The expected payoff ignores the risk in the call. The price is the cost of the replicating portfolio."),
      ("The call should not have moved. The market made a mistake", "The call should move when today's share price moves. Only a change in the odds alone would leave it unchanged."),
      ("The news raised the volatility. That is the only thing that moves a call", "The share price itself moves the call. Here it rose, so the call is worth more even with the same volatility.")],
     "<p><b>The effect goes through the share price.</b> Better odds make investors pay more for the share today. A higher S<sub>0</sub> gives a higher call price.</p>",
     "<p>The true probabilities do not enter the option formula directly. They enter through one door only: today's share price.</p>"
     "<p><b>Case 1: the share price moves.</b> Good news makes investors pay more for the share. S<sub>0</sub> rises, so the replicating portfolio and the call cost more.</p>"
     "<p><b>Case 2: the share price does not move.</b> If the odds change but S<sub>0</sub>, the two future prices and the interest rate are the same, the call price is the same.</p>"
     "<p><b>Remember:</b> on the exam, say both things. The price does not depend on the probabilities given today's share price. New information can still move the option by moving the share.</p>"),
])


# ---------------------------------------------------------------- hva Δ og B betyr
_verbal("tolkning", hjelp3(
    "This is about reading a replicating portfolio in words. One number belongs to the shares and one to the risk-free asset.",
    "Z<sub>0</sub> = S<sub>0</sub>Δ + B. Look at the sign of each number. A share position can be long or short. The risk-free part can be a deposit or a loan.",
    "<p><b>Step 1: read the sign of Δ.</b> Does the contract gain when the share price rises or when it falls?</p>"
    "<p><b>Step 2: read the sign of B.</b> Do you owe money or do you have money in the risk-free asset?</p>"
    "<p><b>Step 3: compare Δ with 1.</b> That tells you if the contract moves less or more than the share.</p>",
), [
    ("<p>The replicating portfolio of a contract has Δ = 0.6 and B = −45.</p><p>What do you hold when you replicate it?</p>",
     "0.6 shares, partly paid for with a loan of 45",
     [("0.6 shares and 45 in the risk-free asset", "Money in the risk-free asset gives a positive B. Here B is negative, so you owe the money."),
      ("A short position in 0.6 shares and a deposit of 45", "A short position gives a negative Δ. That is the pattern of a put."),
      ("Shares and a loan, where the loan covers 60% of the shares", "Δ is a number of shares. It says nothing about how large a part of them the loan covers.")],
     "<p><b>Shares bought with a loan.</b> A positive Δ is a number of shares you own. A negative B is money you owe.</p>",
     "<p>Read the two numbers one at a time.</p><p><b>Δ = 0.6:</b> you own 0.6 shares. When the share price moves by 1, the contract moves by 0.6 in the same direction.</p>"
     "<p><b>B = −45:</b> you have borrowed 45 at the risk-free rate. You must pay it back with interest at the end of the period.</p>"
     "<p><b>Together:</b> the contract costs S<sub>0</sub> × 0.6 − 45. At a share price of 100 that is 15. You control shares worth 60 with only 15 of your own money.</p>"
     "<p><b>Remember:</b> this is the pattern of a call. It explains why a call moves more than the share in percent.</p>"),
    ("<p>You replicate a European put in a one-step tree. The put pays only if the share price falls.</p><p>Which signs do Δ and B have?</p>",
     "Δ is negative and B is positive",
     [("Δ is positive and B is negative", "These are the signs of a call. A call gains when the share price rises and is financed with a loan."),
      ("Both of them are negative", "With short shares and a loan you would owe money in both states. The put never costs its owner anything at expiry."),
      ("Both of them are positive", "With shares and a deposit you gain when the share price rises. The put gains when it falls.")],
     "<p><b>Short shares plus a deposit.</b> The put gains when the share price falls, so Δ is negative. The money from the short sale and the price of the put go into the risk-free asset.</p>",
     "<p>You can find the signs without any calculation.</p><p><b>Δ:</b> the payoff after a rise is 0 and the payoff after a fall is positive. So Z<sub>u</sub> − Z<sub>d</sub> is negative and Δ is negative.</p>"
     "<p><b>B:</b> after a rise the put pays 0, but the short shares must be bought back. The deposit must cover exactly that. So B is positive.</p>"
     "<p><b>The size:</b> Δ of a put lies between −1 and 0. Δ of a call lies between 0 and 1.</p>"
     "<p><b>Remember:</b> call = shares and a loan. Put = short shares and a deposit. If your signs are different, look for an error.</p>"),
    ("<p>An index stands at 2 000. A certificate on the index is replicated with Δ = 3 and B = −4 000.</p><p>Which description fits the certificate?</p>",
     "Three times the exposure to the index, financed with a loan",
     [("One third of the exposure to the index and the rest in the risk-free asset", "Then Δ would be about 0.33 and B would be positive."),
      ("A bet against the index that gains when the index falls", "Then Δ would be negative. Here the certificate gains when the index rises."),
      ("The same exposure as the index with a guarantee against losses", "The certificate moves three times as much as the index. Nothing in the numbers protects you against a loss.")],
     "<p><b>Leverage.</b> You own three units of the index and owe 4 000. When the index moves by 1, the certificate moves by 3.</p>",
     "<p>The numbers describe a leveraged position.</p><p><b>The cost:</b> 3 × 2 000 − 4 000 = 2 000. You pay the price of one unit of the index and hold three.</p>"
     "<p><b>The movement:</b> if the index rises by 10%, the three units gain 600. That is 30% of what you paid. If the index falls by 10%, you lose 30%.</p>"
     "<p><b>The next year:</b> the index has moved, so Δ and B in the new node are different. The seller must buy after a rise and sell after a fall to keep the exposure.</p>"
     "<p><b>Remember:</b> Δ above 1 means leverage. A negative B is where the extra money comes from.</p>"),
    ("<p>A bank has sold call options and holds the replicating portfolio. The share price rises. Each call now has a higher Δ than before.</p><p>What must the bank do to stay hedged?</p>",
     "Buy more shares and finance them with a larger loan",
     [("Sell some shares and use the money to pay down the loan", "That is what the bank does after a fall, when Δ becomes lower."),
      ("Do nothing, because the hedge was correct when the calls were sold", "The old number of shares was right for the first step only. In the new node Δ is different."),
      ("Buy more shares with new money from the owners of the bank", "No new money is needed. The portfolio has gained as much as the calls have. The loan pays for the new shares.")],
     "<p><b>Buy after a rise.</b> The hedge must hold Δ shares per call. When Δ goes up, the bank buys the difference. The loan grows by the same amount.</p>",
     "<p>A hedge with shares must be adjusted in every node. This is called dynamic hedging.</p><p><b>After a rise:</b> the call moves more like the share, so Δ is higher. The bank buys shares and borrows the money.</p>"
     "<p><b>After a fall:</b> Δ is lower. The bank sells shares and pays down the loan.</p>"
     "<p><b>The money:</b> nothing goes in or out. The portfolio is worth the same before and after the trade. This is what self-financing means.</p>"
     "<p><b>Remember:</b> buy after a rise and sell after a fall. When many banks do this at once, it can make large market moves even larger.</p>"),
    ("<p>The Black-Scholes formula is C<sub>0</sub> = S<sub>0</sub>N(d<sub>1</sub>) − Ke<sup>−r<sub>f</sub>T</sup>N(d<sub>2</sub>). In a tree you use Z<sub>0</sub> = S<sub>0</sub>Δ + B.</p><p>How do the two formulas fit together?</p>",
     "N(d<sub>1</sub>) is Δ. The second term with its minus sign is B",
     [("N(d<sub>1</sub>) is π. The second term is the discounted strike", "N(d<sub>1</sub>) is multiplied by the share price, so it is a number of shares. The second term is only a part of the discounted strike."),
      ("N(d<sub>2</sub>) is Δ. The first term is the loan", "The first term contains the share price, so it is the value of the shares. The loan is the term with the strike."),
      ("They do not fit together. Black-Scholes does not use replication", "Black-Scholes is replication in very many small steps. The formula has the same two parts as the tree.")],
     "<p><b>Same structure.</b> The first term is the value of N(d<sub>1</sub>) shares. The second term is a loan, so it is subtracted.</p>",
     "<p>Black-Scholes is a tree with very many small steps. That is why the price still has two parts.</p>"
     "<p><b>Part 1: the shares.</b> S<sub>0</sub> is multiplied by N(d<sub>1</sub>). In the tree S<sub>0</sub> is multiplied by Δ. So N(d<sub>1</sub>) is the number of shares per call.</p>"
     "<p><b>Part 2: the loan.</b> The rest is −Ke<sup>−r<sub>f</sub>T</sup>N(d<sub>2</sub>). It is negative, just like B for a call.</p>"
     "<p><b>Use it:</b> a bank that has sold 1 000 calls with N(d<sub>1</sub>) = 0.62 holds 620 shares.</p>"
     "<p><b>Remember:</b> the numbers N(d<sub>1</sub>) and N(d<sub>2</sub>) lie between 0 and 1. That is another way to see that Δ of a call lies between 0 and 1.</p>"),
])


# ---------------------------------------------------------------- når det lønner seg å innløse tidlig
_verbal("tidlig", hjelp3(
    "This is about the choice between exercising an American option now and keeping it alive.",
    "Compare what you get now with what the option is worth alive. Ask who holds the strike in the meantime. Interest on the strike is the key.",
    "<p><b>Step 1: what do you get by exercising now?</b></p><p><b>Step 2: what do you give up?</b> Think of interest on the strike and of the protection against a bad share price.</p>"
    "<p><b>Step 3: remember the third way out.</b> An option can also be sold.</p>",
), [
    ("<p>You own an American call that expires in one year. The share pays no dividends and the share price is far above the strike. You need cash today.</p><p>What should you do?</p>",
     "Sell the call in the market",
     [("Exercise the call and sell the share", "You get only the share price minus the strike. The call is worth more alive, because the strike is paid later."),
      ("Exercise half of the calls and keep the rest", "Every call you exercise early is worth less than the same call sold in the market."),
      ("Wait, because an American call can be used at expiry only", "That is a European call. An American call can be exercised at any time, but it does not pay to do it here.")],
     "<p><b>Sell it.</b> Without dividends a call is always worth more alive than exercised. If you want the money, let somebody else pay for the remaining time.</p>",
     "<p>Compare two ways to get cash today.</p><p><b>Exercise:</b> you pay K and get a share worth S. You are left with S − K.</p>"
     "<p><b>Sell:</b> the buyer pays at least S − PV(K). The strike is paid in one year, so it costs less in today's money. That is more than S − K.</p>"
     "<p><b>With numbers:</b> S = 150, K = 100 and an interest rate of 5% give 50 when you exercise. The call is worth at least 150 − 100/1.05 = 54.762.</p>"
     "<p><b>Remember:</b> never exercise an American call early when the share pays no dividends. That is why it costs the same as a European call.</p>"),
    ("<p>An American put costs more than a European put with the same strike and expiry. The share pays no dividends.</p><p>What makes the difference?</p>",
     "After a large fall it can be better to take the strike now and earn interest on it",
     [("The American put pays more at expiry", "At expiry the two puts pay the same: the strike minus the share price, or 0."),
      ("The American put has a higher volatility, since it can be used on more days", "The volatility belongs to the share. It is the same for both puts."),
      ("The seller of an American put must hold the share until expiry", "The seller does not have to hold the share. The extra price is paid for a right that the buyer may use.")],
     "<p><b>The right to stop early.</b> A put owner receives the strike. After a large fall there is little more to gain by waiting, while the interest on the strike is lost.</p>",
     "<p>An American put gives everything a European put gives and one more right. The right has a price because it is sometimes used.</p>"
     "<p><b>When?</b> Think of a share that has fallen to almost nothing. The put can hardly become more valuable. If you exercise now, you get the strike and earn interest on it.</p>"
     "<p><b>With numbers:</b> the strike is 100, the share price is 5 and the interest rate is 4%. Exercising gives 95 now. If you wait one year and the share price is still 5, you get the same 95 one year later. Today that is worth only 95/1.04 = 91.346.</p>"
     "<p><b>In the tree:</b> compare the value alive with the strike minus the share price in every node and keep the larger number.</p>"
     "<p><b>Remember:</b> early exercise can pay for a put, even without dividends. For a call without dividends it cannot.</p>"),
    ("<p>The share pays no dividends.</p><p>In which situation is it most likely that an American put should be exercised early?</p>",
     "The share price is near zero and the interest rate is high",
     [("The share price is near zero and the interest rate is zero", "With an interest rate of zero there is nothing to earn by getting the strike early. Then you can just as well wait."),
      ("The share price is just below the strike and the volatility is high", "Then the put can still become much more valuable. You give up this chance if you exercise."),
      ("The share price is just above the strike and the interest rate is high", "Then the put is out of the money. Exercising would cost you money.")],
     "<p><b>Little left to gain and much interest to earn.</b> Near zero the put is worth almost the full strike. A high rate makes it valuable to get the strike now.</p>",
     "<p>Early exercise of a put is a trade. You gain interest on the strike and you give up the chance of a better payoff later.</p>"
     "<p><b>The gain</b> is large when the interest rate is high. With an interest rate of zero there is no gain at all.</p>"
     "<p><b>What you give up</b> is small when the share price is near zero. The put cannot pay more than the strike. Near the strike the picture is different: the put may still become much more valuable, or you may be glad that you kept the share.</p>"
     "<p><b>Remember:</b> on the exam you show it with numbers. In each node, write the value alive, the value if exercised and which one is larger.</p>"),
    ("<p>You price an American put backwards in a tree. In one node the value alive is 8.4. The strike minus the share price is 12 in the same node.</p><p>Which value do you take with you one step back?</p>",
     "12, because the owner exercises in this node",
     [("8.4, because there is still time left before expiry", "The owner chooses the better of the two. Here exercising gives more than waiting."),
      ("20.4, because the owner has both values", "The owner can either exercise or wait, not both."),
      ("3.6, because that is the gain from exercising", "The gain shows how much better it is to exercise. The option itself is worth what the owner gets.")],
     "<p><b>The larger number.</b> An American option is worth the higher of the value alive and the value if exercised. That number replaces the old one in the next step back.</p>",
     "<p>In a tree with an American option every node has one extra line: compare.</p>"
     "<p><b>Step 1:</b> find the value alive with Δ and B or with π.</p><p><b>Step 2:</b> find the value if exercised: the strike minus the share price in that node.</p>"
     "<p><b>Step 3:</b> keep the larger number. Here that is 12.</p><p><b>Step 4:</b> use this number as the payoff when you price the node before.</p>"
     "<p><b>On the exam</b> you write one sentence per node, for example “alive 8.4 is less than 12, so exercise”. The examiner wants to see the comparison, also in the nodes where you wait.</p>"
     "<p><b>Remember:</b> make the comparison today as well.</p>"),
    ("<p>A share pays no dividends. An American call on it then costs the same as a European call with the same strike and expiry.</p><p>Why is the right to exercise early worth nothing?</p>",
     "The owner never wants to use it, since waiting is always worth more",
     [("The seller can refuse early exercise when no dividends are paid", "The seller cannot refuse. The owner of an American option decides when it is exercised."),
      ("The call cannot be in the money before expiry", "It can be far in the money. Still it is better to keep it or sell it than to exercise it."),
      ("The two calls are priced with different interest rates, which cancels the right", "Both calls are priced with the same interest rate.")],
     "<p><b>A right you never use has no value.</b> By waiting you keep the interest on the strike and the protection against a fall. You lose nothing, because there are no dividends.</p>",
     "<p>Ask what the owner gains and loses by exercising a call early.</p>"
     "<p><b>Loses:</b> the interest on the strike, because it is paid today instead of at expiry. She also loses the protection. If the share price falls below the strike, the owner of the call loses less than the owner of the share.</p>"
     "<p><b>Gains:</b> the share a little earlier. But a share without dividends gives nothing extra before expiry.</p>"
     "<p><b>With dividends</b> this can change. Just before a large dividend it may pay to exercise in order to receive it.</p>"
     "<p><b>Remember:</b> a call without dividends is worth at least S − PV(K) alive. That is more than S − K.</p>"),
])


# ---------------------------------------------------------------- hvorfor en endring i kontrakten gjør den dyrere eller billigere
_verbal("dyrere", hjelp3(
    "This is about how a change in the rules moves the price of a contract. You can find the direction without calculating the price.",
    "Compare the payments node by node, before and after the change. More money in some nodes and less in none makes the contract more expensive. The opposite makes it cheaper.",
    "<p><b>Step 1: list the nodes</b> where the change can matter.</p><p><b>Step 2: find the sign.</b> Does the owner get more or less money there?</p>"
    "<p><b>Step 3: check if the rule is ever used.</b> If no payment changes, the price does not change.</p><p><b>Step 4: say why in one sentence.</b></p>",
), [
    ("<p>A certificate pays a coupon in each year that ends with a share price of 90 or more. The limit is raised to 110. Everything else is unchanged.</p><p>What happens to the price of the certificate?</p>",
     "It falls or stays the same, because coupons can only be lost",
     [("It rises, because a higher limit makes the certificate safer", "The limit does not protect the buyer. It decides when the coupon is paid. A higher limit makes that harder."),
      ("It rises, because the coupons are then paid in better years", "The buyer gets the same coupon as before, but in fewer states."),
      ("It can go either way, depending on the probability of a rise", "In every state the buyer gets the same coupon or no coupon. Then the direction is clear without any probabilities.")],
     "<p><b>Cheaper, or unchanged.</b> Coupons disappear in the states where the share price ends between the two limits. In no state does the buyer get more than before.</p>",
     "<p>Go through the nodes and compare the coupon before and after the change.</p>"
     "<p><b>Share price below 90:</b> no coupon before and no coupon after.</p><p><b>Between 90 and 110:</b> a coupon before but no coupon after.</p><p><b>110 or more:</b> a coupon before and after.</p>"
     "<p>So the buyer loses something in some states and gains in none. If no node in the tree lies between 90 and 110, nothing changes and the price is the same.</p>"
     "<p><b>Remember:</b> this is the whole argument. State which nodes change and in which direction. Then you do not even need the new price.</p>"),
    ("<p>The strike of a put is 75% of the highest share price in years 0, 1 and 2. The rule is changed to 75% of the average share price in the same years.</p><p>What happens to the price of the put?</p>",
     "It falls or stays the same, because an average is never above the highest price",
     [("It rises, because an average is less risky than a single price", "What matters is the payoff on each path. A lower strike gives the owner of the put less."),
      ("It does not change, because the percentage is the same", "The percentage is the same, but it is taken of a lower number."),
      ("It can go either way, depending on how the share price moves along the path", "On every path the new strike is lower or equal. So the payoff can never become higher.")],
     "<p><b>Cheaper.</b> On every path the average is lower than or equal to the highest price. A lower strike means a lower payoff for a put.</p>",
     "<p>Compare the two rules on one path. Say that the share price goes from 100 to 140 and then to 90.</p>"
     "<p><b>Old rule:</b> the highest price is 140, so the strike is 105. The put pays 15.</p><p><b>New rule:</b> the average is 110, so the strike is 82.5. The put pays 0.</p>"
     "<p>This holds on every path, because an average can never be higher than the highest number in it. The owner gets less in some states and more in none.</p>"
     "<p><b>For a call</b> it would be the opposite. A lower strike is good for the owner of a call, so the call would become more expensive.</p>"
     "<p><b>Remember:</b> first find what happens to the strike. Then ask if the option is a put or a call.</p>"),
    ("<p>A contract gets a new rule. You must pay 10 in any year in which the return on the share is strictly lower than −40%. The largest yearly fall in the tree is 35%.</p><p>What is the impact of this rule on the price?</p>",
     "None, because no payment in the tree changes",
     [("A small fall, because you take on more risk", "In the tree the rule is never used. A risk that cannot occur has no price."),
      ("A fall of 10, discounted from the year of the payment", "The payment comes only if the return is below the limit. That never happens here."),
      ("A small rise, because you are paid for taking the risk", "Nothing changes in any state. So there is nothing to be paid for.")],
     "<p><b>No impact.</b> The rule needs a return below −40%. No yearly return in the tree is that low, so all payments are the same as before.</p>",
     "<p>The examiner has used this twist. It tests if you check the rule before you start to calculate.</p>"
     "<p><b>Step 1:</b> find all six yearly returns in the two-year tree. Two in year 1 and four in year 2.</p><p><b>Step 2:</b> compare each of them with the limit.</p>"
     "<p><b>Step 3:</b> no return is below the limit, so the payments, Δ, B and the prices are the same as before.</p>"
     "<p><b>How to write it:</b> “The lowest yearly return is −35%. The rule is never triggered, so the price does not change.” Show the returns, because they are the proof.</p>"
     "<p><b>Remember:</b> also check what happens when a return is exactly at the limit. “Strictly lower” does not include it.</p>"),
    ("<p>The owner of a European put gets a new right. In year 1 she may exchange the put for a call with the same strike and expiry.</p><p>What happens to the value of her contract today?</p>",
     "It rises or stays the same, because she exchanges only when the call is worth more",
     [("It falls, because the call is worth little when the share price has fallen", "After a fall she keeps the put. Nobody forces her to exchange."),
      ("It does not change, because a put and a call with the same strike have the same price", "They have the same price only when the share price equals the present value of the strike."),
      ("It rises by the full price of the call, because she now owns both options", "She must give up the put to get the call. She gains only the difference and only in some nodes.")],
     "<p><b>A right never hurts.</b> In each node in year 1 the contract is worth the higher of the put and the call. That is at least as much as the put alone.</p>",
     "<p>Treat it like an American option: in year 1 the owner chooses the better of two values.</p>"
     "<p><b>After a rise</b> the call is probably worth more than the put, so she exchanges. The value in the node goes up.</p><p><b>After a fall</b> the put is probably worth more. She keeps it and the value is unchanged.</p>"
     "<p><b>Today:</b> one of the two values in year 1 is higher and the other is the same. So the contract costs more.</p>"
     "<p><b>If she is forced to exchange,</b> the answer is different. Then the value can fall, because she may have to give up the better option.</p>"
     "<p><b>Remember:</b> “may” is a right and “must” is an obligation. A right adds value or nothing. An obligation can go both ways.</p>"),
    ("<p>A European put gets a cap on its payoff. In the lowest node of the tree the old payoff is higher than the cap. In all other nodes it is lower.</p><p>What happens to the price today?</p>",
     "It falls, but by less than the cut in the payoff",
     [("It falls by exactly the cut in the payoff", "The cut comes in one state only and at expiry. Today it counts with the probability of that state and is discounted."),
      ("It rises, because the seller can no longer lose large amounts", "The cap is good for the seller. So the buyer pays less for the put."),
      ("It does not change, because the lowest node is unlikely", "The lowest node has a positive risk-neutral probability. A smaller payment there makes the put cheaper.")],
     "<p><b>A small fall.</b> The buyer gets less in one state. The change in price is the cut times the risk-neutral probability of that state, discounted to today.</p>",
     "<p>There is a short way to find the effect of a rule that changes one payment.</p>"
     "<p><b>The rule:</b> change in price = change in the payment × risk-neutral probability of the path, discounted from the year of the payment.</p>"
     "<p><b>With numbers:</b> the payoff in the lowest node is cut by 20. The path has the probability 0.4 × 0.3 = 0.12 and the interest rate is 2%. The price falls by 20 × 0.12/1.02<sup>2</sup> = 2.307.</p>"
     "<p>So the price falls by much less than 20. The probability and the discounting both make the effect smaller.</p>"
     "<p><b>Remember:</b> this short way is a good check. It fails only if the change makes the owner of an American option change a decision.</p>"),
])
