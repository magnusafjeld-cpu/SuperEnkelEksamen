# -*- coding: utf-8 -*-
"""FIE400 Investments, eksamensoppgavene om opsjoner (/ov).

   ov-tre1     to utbetalinger tegnet hver for seg, så i ett diagram med summen, navnet på
               strategien og formålet, prisen i et toårs tre og et ekstra trekk ved kontrakten.
               Bygd etter siste oppgave i vår 2024, vår 2025 og vår 2026.
   ov-tre2     les strategien av et diagram, innløsningskurs som følger den høyeste kursen eller
               gjennomsnittet, prisen i treet og en amerikansk put med samme regel. Bygd etter vår
               2025 og vår 2026 (siste oppgave) og høst 2025.
   ov-opsjon1  put-call-paritet, arbitrasje med kontantstrømtabell, en brutt grense, et intervall
               for prisen og tidlig innløsning. Bygd etter vår 2025, vår 2024, vår 2023 og høst 2024.

   Konvensjoner (kursets): årlig rente, 1 + r per steg i treet og d < 1 + r < u i hver node.
   Δ og B og de risikonøytrale sannsynlighetene regnes om igjen i hver node. Stiene opp-ned og
   ned-opp er to ulike stier selv om sluttkursen er den samme. Avkastningen i et ekstra trekk
   er fra år til år, og «strictly below −30%» tar ikke med nøyaktig −30%. Høyeste kurs og
   gjennomsnitt tar med år 0. En amerikansk opsjon er verdt det største av å vente og å innløse.
"""
from math import ceil, erf, log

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
    """Beløp med valuta: «$2.334», «−$5.000», «NOK 2.334»."""
    return penger(x, d, "$") if v == "$" else v + NBSP + tall(x, d)


def _x(x, d=3):
    """Korteste form: 25, 0.5, 13.039."""
    for k in range(d + 1):
        if abs(x - rund(x, k)) < 1e-9:
            return tall(x, k)
    return tall(x, d)


def _z(x):
    """Verdier i treet: hele tall som de er, ellers tre desimaler. 90, 94.020."""
    return tall(x, 0) if abs(x - round(x)) < 1e-9 else tall(x, 3)


def _zp(x):
    return f"({_z(x)})" if rund(x, 3) < 0 else _z(x)


def _k(x, v):
    """Kurser og andre gitte beløp: «$125», «NOK 7.50»."""
    d = 0 if abs(x - round(x)) < 1e-9 else 2 if abs(x * 100 - round(x * 100)) < 1e-7 else 3
    return _b(x, v, d)


def _p(x, d=3):
    """Som _x, med parentes rundt negative tall inne i et regnestykke."""
    return f"({_x(x, d)})" if rund(x, d) < 0 else _x(x, d)


def _q(x, d=1):
    """Brøk til prosent: 0.02 → «2%», −0.2857 → «−28.6%»."""
    return _x(rund(x * 100, d), d) + "%"


def _og(xs, ord_="and"):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {ord_} " + xs[-1]


def _tab(hode, rader):
    ut = f'<table class="data"><tr><th>{hode[0]}</th>'
    ut += "".join(f'<th style="text-align:right">{h}</th>' for h in hode[1:]) + "</tr>"
    for rad in rader:
        ut += f"<tr><td>{rad[0]}</td>" + "".join(f'<td class="n">{c}</td>' for c in rad[1:]) + "</tr>"
    return ut + "</table>"


ST = "S<sub>T</sub>"
T_ = T   # svarklassen fra ov_lib. Inne i oppgavene heter treet T.


# ---------------------------------------------------------------- kontroll
def _stem(regnet, svar, d=3):
    if abs(rund(regnet, d) - rund(svar, d)) > 0.4 * 10 ** -d:
        raise Avvis("de viste tallene gir ikke svaret")


def _lik(a, b, tol=1e-7):
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise ValueError(f"kontrollen stemmer ikke: {a} mot {b}")


def _tol(t):
    return STD_REL * abs(t.verdi) if t.rel is None and t.abs is None else max((t.rel or 0) * abs(t.verdi), t.abs or 0)


def _rydd(svar, feller, pos=False):
    """Fjern None, feller som er lik svaret (da er de ikke feil) og to feller med samme tall. pos fjerner negative tall.
       En felle som ligger nær svaret uten å være lik, avviser varianten."""
    ut = []
    for f in feller:
        if f is None or pos and f.verdi < 0:
            continue
        s = svar[f.i]
        t = _tol(s)
        if abs(f.verdi - s.verdi) < 1e-9:
            continue
        if abs(f.verdi - s.verdi) <= 1.6 * t:
            raise Avvis("felle for nær svaret: " + str(f.tekst)[:40])
        if any(g.i == f.i and abs(g.verdi - f.verdi) <= 2 * t for g in ut):
            continue
        ut.append(f)
    return ut


# ---------------------------------------------------------------- posisjoner og utbetalinger
# Ett ben er (antall med fortegn, type, innløsningskurs): (1, "P", 100) er en kjøpt put, (1, "S", None) en aksje.
def _ut(b, S, K=None):
    n, typ, K0 = b
    K = K0 if K is None else K
    return n * (S if typ == "S" else max(S - K, 0.0) if typ == "C" else max(K - S, 0.0))


def _sum(ben, S):
    return sum(_ut(b, S) for b in ben)


def _benord(b, v, navn, tall_=True):
    """«one bought put with a strike price of $175» og «one share of Havbris»."""
    n, typ, K = b
    if typ == "S":
        return f"one share of {navn}"
    return f"one {'bought' if n > 0 else 'sold'} {'call' if typ == 'C' else 'put'}" + (f" with a strike price of {_k(K, v)}" if tall_ else "")


def _form(b, v):
    """Diagrammet i ord, til modellsvarene: «starts at $175, falls to zero …»."""
    n, typ, K = b
    k = _k(K, v)
    return {(1, "C"): f"is zero up to a stock price of {k} and rises one for one after that",
            (-1, "C"): f"is zero up to a stock price of {k} and falls one for one after that",
            (1, "P"): f"starts at {k}, falls to zero at a stock price of {k} and stays there",
            (-1, "P"): f"starts at {_k(-K, v)}, rises to zero at a stock price of {k} and stays there"}[(n, typ)]


# ---------------------------------------------------------------- figurene
BLA, ORANSJE, GRONN = "#257de0", "#f47230", "#00b894"


def _pk(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def _diagram(v, serier, xmaks, hoyde, aria, forklar=True, ekstra=()):
    """Utbetalinger som inline-SVG, 330 px bred. serier er [(navn, ben, slag)] med slag «sum», «a», «b» eller
       «en» (den eneste linjen). Tallene på aksene er knekkpunktene. ekstra er flere kurser som skal stå på x-aksen."""
    X0, X1 = 46, 314
    Ks = sorted({b[2] for _, ben, _ in serier for b in ben if b[2]})
    pkt = [0] + Ks + [xmaks]
    linjer = [(navn, ben, slag, [(s, _sum(ben, s)) for s in pkt]) for navn, ben, slag in serier]
    lo = min([0] + [y for *_, l in linjer for _, y in l])
    hi = max([0] + [y for *_, l in linjer for _, y in l])
    rader = 0 if not forklar or len(serier) == 1 else 1 + (len(serier) > 1)
    topp = 30 + 19 * rader
    bunn = topp + hoyde
    fx = lambda s: X0 + (X1 - X0) * s / xmaks
    fy = lambda y: topp + (hi - y) / (hi - lo) * hoyde
    H = round(bunn + (44 if lo > -1e-9 else 30))
    s = (f'<svg viewBox="0 0 330 {H}" width="330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}" font-size="13">')
    # tall på y-aksen: knekkpunktene i linjene, den viktigste først
    ymerker = [0.0]
    for navn, ben, slag, l in sorted(linjer, key=lambda z: {"sum": 0, "en": 0, "a": 1, "b": 2}[z[2]]):
        for (x, y) in l[:-1]:
            if all(abs(fy(y) - fy(m)) > 14 for m in ymerker):
                ymerker.append(y)
    for m in ymerker:
        if abs(m) > 1e-9:
            s += f'<line x1="{X0}" y1="{_pk(fy(m))}" x2="{X1}" y2="{_pk(fy(m))}" stroke="#e6e6ea" stroke-width="1"/>'
    s += (f'<line x1="{X0}" y1="{topp - 8}" x2="{X0}" y2="{_pk(bunn)}" stroke="#8a8a92" stroke-width="1"/>'
          f'<line x1="{X0}" y1="{_pk(fy(0))}" x2="{X1}" y2="{_pk(fy(0))}" stroke="#8a8a92" stroke-width="1"/>')
    for m in ymerker:
        s += f'<text x="{X0 - 6}" y="{_pk(fy(m) + 4.5)}" text-anchor="end" fill="#6e6e76">{_x(m)}</text>'
    # linjene: summen bred og lys under, delene smale over
    stil = {"sum": (BLA, 8, ' stroke-opacity="0.4"'), "a": (ORANSJE, 2, ""), "b": (GRONN, 2, ""), "en": (BLA, 2.5, "")}
    for navn, ben, slag, l in sorted(linjer, key=lambda z: z[2] != "sum"):
        farge, br, op = stil[slag]
        s += (f'<polyline points="{" ".join(_pk(fx(a)) + "," + _pk(fy(b)) for a, b in l)}" fill="none" stroke="{farge}" stroke-width="{br}" '
              f'stroke-linejoin="round" stroke-linecap="round"{op}/>')
    for navn, ben, slag, l in linjer:
        if slag in ("sum", "en"):
            for a, b in l[1:-1] + ([l[0]] if abs(l[0][1]) > 1e-9 else []):
                s += f'<circle cx="{_pk(fx(a))}" cy="{_pk(fy(b))}" r="4.5" fill="{BLA}" stroke="#fff" stroke-width="2"/>'
    # kursene på x-aksen. De står over aksen når alt ligger under den.
    over = hi < 1e-9
    for K in sorted(set(Ks) | set(ekstra)):
        y0 = fy(0)
        s += f'<line x1="{_pk(fx(K))}" y1="{_pk(y0 - 4)}" x2="{_pk(fx(K))}" y2="{_pk(y0 + 4)}" stroke="#8a8a92" stroke-width="1"/>'
        s += (f'<text x="{_pk(fx(K))}" y="{_pk(y0 - 9 if over else y0 + 18)}" text-anchor="middle" fill="#6e6e76" stroke="#fff" stroke-width="3" '
              f'paint-order="stroke">{_x(K)}</text>')
    s += f'<text x="8" y="14" fill="#6e6e76">Payoff ({v})</text>'
    s += (f'<text x="{X1}" y="{H - 8}" text-anchor="end" fill="#6e6e76">Stock price at maturity, S<tspan dy="3" font-size="10">T</tspan>'
          f'<tspan dy="-3"> ({v})</tspan></text>')
    if rader:
        plass = [(50, 33)] + [(50, 52), (190, 52)]
        for (navn, ben, slag, l), (x, y) in zip(sorted(linjer, key=lambda z: z[2] != "sum"), plass):
            farge, br, op = stil[slag]
            s += (f'<line x1="{x}" y1="{y}" x2="{x + 20}" y2="{y}" stroke="{farge}" stroke-width="{br}" stroke-linecap="round"{op}/>'
                  f'<text x="{x + 27}" y="{y + 4.5}" fill="#1d1d1f">{navn}</text>')
    return s + "</svg>"


def _figur(*svg, tekst=None):
    return "<figure>" + "".join(svg) + (f"<figcaption>{tekst}</figcaption>" if tekst else "") + "</figure>"


def _legnavn(b):
    n, typ, K = b
    return "Share" if typ == "S" else f"{'Bought' if n > 0 else 'Sold'} {'call' if typ == 'C' else 'put'}, {_x(K)}"


def _kolonne(b):
    """Kort kolonnehode: «Share», «Put 145», «−Call 120» for en solgt call."""
    n, typ, K = b
    return "Share" if typ == "S" else ("" if n > 0 else "Sold ") + ("call" if typ == "C" else "put").capitalize() * (n > 0) + ("call" if typ == "C" else "put") * (n < 0) + NBSP + _x(K)


def _trefig(T, v, verdi=None, hva="portfolio"):
    """Treet som inline-SVG, 340 px bredt. Med verdi={node: tall} står verdien i blått under kursen, og
       opp-ned og ned-opp får hver sin boks."""
    fire = verdi is not None or abs(T.Sud - T.Sdu) > 1e-9
    h, B2 = (42, 32) if verdi else (30, 28)
    if fire:
        y = {"0": 120, "u": 66, "d": 174, "uu": 28, "ud": 90, "du": 150, "dd": 212} if verdi else \
            {"0": 108, "u": 58, "d": 158, "uu": 24, "ud": 80, "du": 136, "dd": 192}
    else:
        y = {"0": 108, "u": 64, "d": 152, "uu": 24, "ud": 108, "du": 108, "dd": 192}
    x = {"0": 44, "u": 170, "d": 170, "uu": 296, "ud": 296, "du": 296, "dd": 296}
    kurs = dict(zip(T.NAVN, T.t))
    H = 258 if verdi else 236
    aria = (f"Stock price {_x(T.S0)} today, {_x(T.Su)} or {_x(T.Sd)} in year 1, then {_x(T.Suu)} or {_x(T.Sud)} from {_x(T.Su)} "
            f"and {_x(T.Sdu)} or {_x(T.Sdd)} from {_x(T.Sd)}")
    if verdi:
        aria += f". The value of the {hva} is written below each price"
    s = f'<svg viewBox="0 0 340 {H}" width="340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}" font-size="13">'
    for a, b in (("0", "u"), ("0", "d"), ("u", "uu"), ("u", "ud"), ("d", "du"), ("d", "dd")):
        s += f'<line x1="{x[a] + B2}" y1="{y[a]}" x2="{x[b] - B2}" y2="{y[b]}" stroke="#8a8a92" stroke-width="1.4"/>'
    for n in T.NAVN:
        if n == "du" and not fire:
            continue
        s += f'<rect x="{x[n] - B2}" y="{y[n] - h // 2}" width="{2 * B2}" height="{h}" rx="7" fill="#f6f8ff" stroke="#b9c7ea"/>'
        s += (f'<text x="{x[n]}" y="{y[n] + (-3 if verdi else 5)}" text-anchor="middle" font-size="14" font-weight="600" fill="#1d1d1f">{_x(kurs[n])}</text>')
        if verdi:
            s += f'<text x="{x[n]}" y="{y[n] + 14}" text-anchor="middle" font-size="12.5" fill="#0b57d0">{verdi[n]}</text>'
    for i, a in enumerate((44, 170, 296)):
        s += f'<text x="{a}" y="{H - 6}" text-anchor="middle" fill="#6e6e76">Year {i}</text>'
    return s + "</svg>"


def _treq(T, v, navn):
    """Treet i spørsmålet, med en tekst under."""
    return _figur(_trefig(T, v), tekst=f"Stock price of {navn} in {'dollars' if v == '$' else 'NOK'}")


# ---------------------------------------------------------------- noder og trær
class _N:
    """Ett steg i treet. Verdien regnes både med Δ og B og med π, og de to må være like."""

    def __init__(self, S, Su, Sd, Zu, Zd, r):
        self.S, self.Su, self.Sd, self.Zu, self.Zd, self.r, self.q = S, Su, Sd, Zu, Zd, r, 1 + r
        self.D = (Zu - Zd) / (Su - Sd)
        self.B = (Zd - Sd * self.D) / self.q
        self.Z = S * self.D + self.B
        self.pi = (self.q * S - Sd) / (Su - Sd)
        if not 0.02 < self.pi < 0.98:
            raise Avvis("arbitrasje i noden")
        _lik(self.Z, (self.pi * Zu + (1 - self.pi) * Zd) / self.q)
        _lik((Zu - Su * self.D) / self.q, self.B)


class _T:
    """Toårs tre med de sju kursene."""
    NAVN = ("0", "u", "d", "uu", "ud", "du", "dd")
    SLUTT = ("uu", "ud", "du", "dd")

    def __init__(self, t):
        self.t = t
        self.S0, self.Su, self.Sd, self.Suu, self.Sud, self.Sdu, self.Sdd = t
        self.slutt = t[3:]
        self.stier = [(self.S0, self.Su, self.Suu), (self.S0, self.Su, self.Sud), (self.S0, self.Sd, self.Sdu), (self.S0, self.Sd, self.Sdd)]

    def avk(self):
        """Avkastningen i de seks stegene, fra år til år."""
        return {"u": self.Su / self.S0 - 1, "d": self.Sd / self.S0 - 1, "uu": self.Suu / self.Su - 1, "ud": self.Sud / self.Su - 1,
                "du": self.Sdu / self.Sd - 1, "dd": self.Sdd / self.Sd - 1}

    def steg(self, n):
        a, b = {"u": (self.S0, self.Su), "d": (self.S0, self.Sd), "uu": (self.Su, self.Suu), "ud": (self.Su, self.Sud),
                "du": (self.Sd, self.Sdu), "dd": (self.Sd, self.Sdd)}[n]
        return f"{_x(a)} to {_x(b)}"


class _L:
    """Prisen baklengs. Z er verdien i år 2 på stiene uu, ud, du og dd. k1 er kontanter i år 1 (opp, ned).
       inn = (opp, ned) er verdien av å innløse i år 1, for amerikanske opsjoner."""

    def __init__(self, T, Z, r, k1=(0, 0), inn=None):
        self.T, self.Zs, self.r, self.k1, self.inn = T, list(Z), r, k1, inn
        self.u = _N(T.Su, T.Suu, T.Sud, Z[0], Z[1], r)
        self.d = _N(T.Sd, T.Sdu, T.Sdd, Z[2], Z[3], r)
        self.Zu = (max(self.u.Z, inn[0]) if inn else self.u.Z) + k1[0]
        self.Zd = (max(self.d.Z, inn[1]) if inn else self.d.Z) + k1[1]
        self.o = _N(T.S0, T.Su, T.Sd, self.Zu, self.Zd, r)
        self.Z = self.o.Z
        if not inn:   # samme pris med sannsynligheten for hver sti
            p, a, b = self.o.pi, self.u.pi, self.d.pi
            sti = (p * a * Z[0] + p * (1 - a) * Z[1] + (1 - p) * b * Z[2] + (1 - p) * (1 - b) * Z[3]) / (1 + r) ** 2
            _lik(sti + (p * k1[0] + (1 - p) * k1[1]) / (1 + r), self.Z)


def _avrundet(L, m):
    """Verdiene i år 1 (opp, ned) og i dag når alt på veien rundes til tre desimaler. m er regnemåten: «pi», «kvote» (u og d
       rundes også), «hver» (Δ og B rundes hver for seg), «ned» og «opp» (B regnes fra den avrundede Δ i den noden)."""
    T, q, R = L.T, 1 + L.r, lambda x: rund(x, 3)

    def node(S, Su, Sd, Zu, Zd):
        if m in ("pi", "kvote"):
            u, d = (Su / S, Sd / S) if m == "pi" else (R(Su / S), R(Sd / S))
            p = R((q - d) / (u - d))
            return R((p * Zu + (1 - p) * Zd) / q)
        D = (Zu - Zd) / (Su - Sd)
        return R(S * R(D) + R({"hver": Zd - Sd * D, "ned": Zd - Sd * R(D), "opp": Zu - Su * R(D)}[m] / q))
    Z = [R(z) for z in L.Zs]
    u, d = node(T.Su, T.Suu, T.Sud, Z[0], Z[1]), node(T.Sd, T.Sdu, T.Sdd, Z[2], Z[3])
    if L.inn:
        u, d = max(u, R(L.inn[0])), max(d, R(L.inn[1]))
    u, d = R(u + L.k1[0]), R(d + L.k1[1])
    return u, d, node(T.S0, T.Su, T.Sd, u, d)


def _slingring(*veier, felt=(0, 1, 2)):
    """Toleransen: et svar der Δ, B, π og nodene er rundet til tre desimaler, skal godtas. En vei er en liste av deler som
       prises hver for seg og legges sammen, for eksempel de to opsjonene."""
    verst = 0.0
    for vei in veier:
        rett = [sum(x) for x in zip(*((L.Zu, L.Zd, L.Z) for L in vei))]
        for m in ("pi", "kvote", "hver", "ned", "opp"):
            fikk = [sum(x) for x in zip(*(_avrundet(L, m) for L in vei))]
            verst = max([verst] + [abs(fikk[i] - rett[i]) for i in felt])
    tol = max(0.03, ceil((verst + 0.004) * 100) / 100)
    if tol > 0.12:
        raise Avvis("avrundingen slår for mye ut")
    return tol


def _gale(L, tol):
    """Verdien i dag med de to vanligste gale metodene, til fellene: sannsynligheten fra år 0 i alle nodene og 50 % i hvert steg.
       Avviser treet når en av dem eller en annen vanlig feil gir nesten riktig svar."""
    T, q, uten = L.T, 1 + L.r, lambda n: (n.S - n.Sd) / (n.Su - n.Sd)
    p0, pu, pd = L.o.pi, L.u.pi, L.d.pi

    def verdi(p0, pu, pd, Z=L.Zs):
        u, d = (pu * Z[0] + (1 - pu) * Z[1]) / q, (pd * Z[2] + (1 - pd) * Z[3]) / q
        if L.inn:
            u, d = max(u, L.inn[0]), max(d, L.inn[1])
        return (p0 * (u + L.k1[0]) + (1 - p0) * (d + L.k1[1])) / q
    _lik(verdi(p0, pu, pd), L.Z)
    samme, halv = verdi(p0, p0, p0), verdi(.5, .5, .5)
    andre = [verdi(1 - p0, 1 - pu, 1 - pd), verdi(uten(L.o), uten(L.u), uten(L.d))]      # opp og ned byttet, π uten rente
    if abs(L.Zs[1] - L.Zs[2]) > 1e-9:
        andre.append(verdi(p0, pu, pd, [L.Zs[0], L.Zs[2], L.Zs[1], L.Zs[3]]))            # de to midterste stiene byttet
    if min(abs(x - L.Z) for x in [samme, halv] + andre) <= 1.6 * tol:
        raise Avvis("en gal metode gir nesten riktig svar")
    return samme, halv


SAMME_PI = "You used the same probabilities in every node. Up and down are different in each node, so find Δ and B again."
HALV_PI = "You gave every path the same probability. Use Δ and B or the risk-neutral probabilities."

# Trærne som har stått på en eksamen. De brukes aldri her.
_EKSAMEN = {(115, 130, 80, 150, 100, 100, 50), (125, 170, 110, 200, 150, 150, 100), (100, 120, 70, 150, 90, 90, 50),
            (80, 100, 60, 120, 70, 70, 30), (100, 150, 80, 300, 100, 96, 32), (100, 150, 75, 350, 20, 89, 35), (50, 60, 40, 72, 48, 48, 32),
            (1000, 1200, 900, 1440, 1080, 1080, 810), (100, 120, 80, 144, 96, 96, 64), (100, 125, 75, 156.25, 93.75, 93.75, 56.25)}
_PENE = (20, 25, 40, 50, 80, 100)     # avstander som gir Δ med få desimaler
_TRE = (30, 45, 60, 75, 90, 120)      # avstander som gir hele gjennomsnitt over tre år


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


def _pool(rente, avst=_PENE):
    """Alle trær med pene tall for renten: (de der opp-ned og ned-opp ender likt, de andre)."""
    a = round(rente * 1000)
    if (a, avst) not in _POOL:
        like, andre = [], []
        for S0 in (80, 90, 100, 110, 120, 125, 130, 140, 150, 160):
            for Su, Sd in _steg(S0, a, 5 if S0 == 125 else 10, (1.1, 1.4), (.6, .92)):
                U = _steg(Su, a, 10 if Su % 10 == 0 else 5, (1.1, 1.45), (.5, .92), diff=avst)
                D = _steg(Sd, a, 10 if Sd % 10 == 0 else 5, (1.1, 1.5), (.5, .92), diff=avst)
                for Suu, Sud in U:
                    for Sdu, Sdd in D:
                        t = (S0, Su, Sd, Suu, Sud, Sdu, Sdd)
                        if Suu > Sdu and Sud > Sdd and Suu > S0 > Sdd and t not in _EKSAMEN:
                            (like if Sud == Sdu else andre).append(_T(t))
        _POOL[a, avst] = (like, andre)
    return _POOL[a, avst]


def _tre(r, rente, lik=True, avst=_PENE):
    """Et tilfeldig tre. S0 trekkes først, så alle størrelsene er like vanlige."""
    P = _pool(rente, avst)[0 if lik else 1]
    if not P:
        raise Avvis("ingen trær for renten")
    S0 = r.choice(sorted({T.S0 for T in P}))
    return r.choice([T for T in P if T.S0 == S0])


# ---------------------------------------------------------------- regnestykket i en node
def _nodetekst(n, hva, nu, nd, d=3):
    """Δ, B og verdien i en node, med tallene som står i treet. Avviser når de viste tallene ikke gir svaret."""
    D5 = rund(n.D, 5)
    zu, zd = rund(n.Zu, 3), rund(n.Zd, 3)
    _stem((zu - zd) / (n.Su - n.Sd), n.D, 4)
    _stem((zd - n.Sd * D5) / n.q, n.B, d)
    _stem(n.S * D5 + rund(n.B, d), n.Z, d)
    # Regn som for hånd, med tallene som vises. Siste desimal i Δ stemmer da med regnestykket foran likhetstegnet.
    D = rund((zu - zd) / (n.Su - n.Sd), 5)
    B = rund((zd - n.Sd * D) / n.q, d)
    if abs(rund(n.S * D + B, d) - rund(n.Z, d)) > 0.4 * 10 ** -d:
        D, B = D5, rund(n.B, d)
    return (f"Δ = ({_z(n.Zu)} − {_zp(n.Zd)})/({_x(n.Su)} − {_x(n.Sd)}) = {_x(D, 5)}. "
            f"B = ({_z(n.Zd)} − {_x(n.Sd)} × {_p(D, 5)})/{_x(n.q, 4)} = {_z(B)}. "
            f"{hva}: {_x(n.S)} × {_p(D, 5)} {'+' if B >= 0 else '−'} {_z(abs(B))} = <b>{_z(n.Z)}</b>.")


AKSJER = ["Havbris", "Fjellrype", "Steinkobbe", "Vindholmen", "Kvernfoss", "Tareskog", "Sandnebb", "Skogheim", "Brattlia", "Myrull", "Lomvi", "Tyrihjelm",
          "Grønnvika", "Ramslia", "Nordlysa", "Havørna"]
RENTER = [.02, .03, .04, .05]


# =====================================================================================
#   ov-tre1
# =====================================================================================
class _Strategi:
    """Navnet, formålet og hva posisjon 2 gjør, i ord. K er innløsningskursene, lavest først."""

    def __init__(self, slag, K, v, navn):
        self.slag, self.K = slag, K
        a, b = _k(K[0], v), _k(K[-1], v)
        if slag == "vern":
            self.ben = [(1, "S", None), (1, "P", K[0])]
            self.navn = "Protective put"
            self.formal = "You use it to protect the value of the share if the price falls, while you keep the gain if it rises"
            self.to = f"The put gives you at least {a} at maturity. It costs its price today, like an insurance"
            self.krit = [f"Name: protective put (1 p)", "Purpose: you own the share and want protection if the price falls, while you keep the gain if it rises (1 p)",
                         f"Position 2: the put makes sure that the sum is at least {a}. You pay the price of the put for it (1 p)"]
            self.ordform = f"is flat at {a} up to a stock price of {a}. After that it rises one for one"
        elif slag == "dekket":
            self.ben = [(1, "S", None), (-1, "C", K[0])]
            self.navn = "Covered call"
            self.formal = f"You use it to earn the price of the call today when you do not expect the stock to rise much above {a}"
            self.to = f"The sold call gives you money today. You give up all gains above {a}"
            self.krit = ["Name: covered call (1 p)", f"Purpose: earn the price of the call when you do not expect the stock to rise much above {a} (or: own the share so that the sold call is covered) (1 p)",
                         f"Position 2: the sold call brings in money today, but you give up all gains above {a} (1 p)"]
            self.ordform = f"rises one for one up to {a}. After that it is flat at {a}"
        elif slag == "straddle":
            self.ben = [(1, "C", K[0]), (1, "P", K[0])]
            self.navn = "Long straddle"
            self.formal = "It is a bet on a large price move (or protection against one) when you do not know the direction"
            self.to = "The put pays when the price falls. It costs its price today, so you need a larger move to earn money"
            self.krit = ["Name: long straddle (straddle is enough) (1 p)", "Purpose: a bet on (or protection against) a large price move when you do not know the direction (1 p)",
                         "Position 2: the put pays when the price falls. You pay for a second option, so the move must be larger before you earn money (1 p)"]
            self.ordform = f"is a V that touches zero at {a}"
        elif slag == "strangle":
            self.ben = [(1, "C", K[1]), (1, "P", K[0])]
            self.navn = "Strangle"
            self.formal = "It is a bet on a very large price move (or protection against one) when you do not know the direction"
            self.to = "The put pays when the price falls a lot. It costs its price today, so you need a larger move to earn money"
            self.krit = ["Name: strangle (long strangle) (1 p)", "Purpose: a bet on (or protection against) a very large price move when you do not know the direction (1 p)",
                         "Position 2: the put pays when the price falls a lot. You pay for a second option, so the move must be larger before you earn money (1 p)"]
            self.ordform = f"falls one for one to zero at {a}, is zero up to {b} and then rises one for one"
        elif slag == "okse":
            self.ben = [(1, "C", K[0]), (-1, "C", K[1])]
            self.navn = "Bull spread"
            self.formal = f"It is a bet on a moderate rise in the stock price, up to about {b}"
            self.to = f"The sold call makes the strategy cheaper. You give up all gains above {b}"
            self.krit = ["Name: bull spread (1 p)", f"Purpose: a bet on a moderate rise in the stock price, up to about {b} (1 p)",
                         f"Position 2: the sold call makes the strategy cheaper, but you give up all gains above {b} (1 p)"]
            self.ordform = f"is zero up to {a}, rises one for one to {_k(K[1] - K[0], v)} at {b} and is flat after that"
        else:
            self.ben = [(1, "P", K[1]), (-1, "P", K[0])]
            self.navn = "Bear spread"
            self.formal = f"It is a bet on a moderate fall in the stock price, down to about {a}"
            self.to = f"The sold put makes the strategy cheaper. You give up all gains below {a}"
            self.krit = ["Name: bear spread (1 p)", f"Purpose: a bet on a moderate fall in the stock price, down to about {a} (1 p)",
                         f"Position 2: the sold put makes the strategy cheaper, but you give up all gains below {a} (1 p)"]
            self.ordform = f"is flat at {_k(K[1] - K[0], v)} up to {a}, falls one for one to zero at {b} and stays at zero"
        self.liste = f"<ol><li>{_benord(self.ben[0], v, navn)}</li><li>{_benord(self.ben[1], v, navn)}</li></ol>"
        self.kort = f"{_benord(self.ben[0], v, navn)} and {_benord(self.ben[1], v, navn)}"


# strategi, ender opp-ned og ned-opp likt, paret i (a), hva som utløses i (d), vinkelen i (e), valuta
_TRE1 = [
    ("vern", True, "pp", "lav", "ekte", "$"),
    ("bjorn", True, "pp", "aar1", "tak", "NOK"),
    ("straddle", False, "cp", "hoy", "risiko", "$"),
    ("dekket", True, "cc", "begge", "hedge", "NOK"),
    ("okse", True, "cc", "lav", "ekte", "$"),
    ("strangle", True, "ss", "ingen", "billig", "NOK"),
    ("vern", False, "cp", "hoy", "risiko", "NOK"),
    ("bjorn", True, "ss", "lav", "hedge", "$"),
    ("straddle", True, "cp", "aar1", "ekte", "NOK"),
    ("dekket", True, "pp", "hoy", "risiko", "$"),
    ("okse", False, "cp", "ingen", "tak", "NOK"),
    ("strangle", True, "cc", "begge", "hedge", "$"),
]


@oppgave("ov-tre1", tema="tre", tittel="An option strategy: payoff, name, price in a tree and an extra feature",
         antall=12, sjanger="tre", kilde="Spring 2024 Q4, Spring 2025 Q4, Spring 2026 Q4")
def _(r):
    i = _NR.get("ov-tre1", 0)
    return _levert("ov-tre1", _trekk(r, lambda q: _tre1(q, AKSJER[i % len(AKSJER)], *_plan("ov-tre1", _TRE1))))


def _kurser(r, slag, T):
    """Innløsningskurser som gjør at treet gir noe å regne på."""
    S0, M1, M2 = T.S0, min(T.Sud, T.Sdu), max(T.Sud, T.Sdu)
    rund5 = lambda x: 5 * round(x / 5)
    if slag in ("vern", "straddle", "dekket"):
        K = (rund5(S0 * r.choice([1, 1.05, 1.1, 1.15, 1.2] if slag == "dekket" else [.9, .95, 1, 1.05, 1.1])),)
        if K[0] in T.slutt or slag == "dekket" and K[0] < S0:
            raise Avvis("innløsningskursen er lik en sluttkurs")
        return K
    lav = rund5(S0 * r.choice([.85, .9, .95, 1] if slag == "okse" else [.7, .75, .8, .85, .9]))
    hoy = rund5(S0 * r.choice([1, 1.05, 1.1, 1.15] if slag == "bjorn" else [1.1, 1.15, 1.2, 1.25, 1.3]))
    if hoy - lav < 15 or lav in T.slutt or hoy in T.slutt:
        raise Avvis("innløsningskursene er for nære")
    if slag in ("okse", "bjorn") and not (lav < M1 and M2 < hoy or lav < M2 < hoy):
        raise Avvis("ingen sluttkurs mellom innløsningskursene")
    return (lav, hoy)


class _Regel:
    """Et ekstra trekk: «strictly below −30%» eller «strictly above 40%». belop > 0 betyr at du får pengene."""

    def __init__(self, slag, grense, belop):
        self.slag, self.g, self.belop = slag, grense, belop

    def treff(self, a, likt=False):
        d = (-a if self.slag == "lav" else a) * 100 - self.g
        return d > 1e-9 or (likt and abs(d) < 1e-9)

    def paa_grensen(self, a):
        return abs((-a if self.slag == "lav" else a) * 100 - self.g) < 1e-9

    def tekst(self, v):
        naar = f"strictly below −{_x(self.g)}%" if self.slag == "lav" else f"strictly above {_x(self.g)}%"
        return f"If the return is {naar} in a year, you {'receive' if self.belop > 0 else 'pay'} {_k(abs(self.belop), v)} at the end of that year."


def _kontant(T, regler, likt=(), fra0=False):
    """Kontantene i hvert steg: {steg: beløp}. likt er reglene der en avkastning nøyaktig på grensen telles med (feil)."""
    a = T.avk()
    if fra0:
        a = dict(a, **{n: s / T.S0 - 1 for n, s in zip(T.SLUTT, T.slutt)})
    return {n: sum(R.belop for R in regler if R.treff(x, R in likt)) for n, x in a.items()}


def _ikke(R, pst):
    """«−20% is not strictly below −20%», til fellene."""
    return f"{pst} is not strictly {'below' if R.slag == 'lav' else 'above'} {pst}"


def _medtrekk(T, Z, rente, k):
    return _L(T, [z + k[n] for z, n in zip(Z, T.SLUTT)], rente, k1=(k["u"], k["d"]))


def _tre1(r, navn, slag, lik, par, monster, vinkel, v):
    rente = r.choice(RENTER)
    T = _tre(r, rente, lik)
    K = _kurser(r, slag, T)
    st = _Strategi(slag, K, v, navn)
    Z = [_sum(st.ben, s) for s in T.slutt]
    L = _L(T, Z, rente)
    opsj = [b for b in st.ben if b[1] != "S"]
    Zo = [_sum(opsj, s) for s in T.slutt]
    if Zo[0] == Zo[1] and Zo[2] == Zo[3]:
        raise Avvis("begge nodene er uten risiko")
    if Zo[:2] == [0, 0] and Zo[2:].count(0) or Zo[2:] == [0, 0] and Zo[:2].count(0):
        raise Avvis("for mange tomme stier")
    if slag == "straddle" and min(Z) < 5 or slag == "strangle" and sum(z > 0 for z in Z) < 2:
        raise Avvis("strategien betaler for lite")
    if min(abs(L.Zu - L.Zd), abs(L.Zu - L.Z), abs(L.Zd - L.Z)) < 0.5 or min(L.Zu, L.Zd, L.Z) < 0.5:
        raise Avvis("verdiene er for like")

    # ================= (a) to posisjoner hver for seg
    Ka = K[0] if slag in ("bjorn", "vern", "dekket", "straddle") else K[-1]
    begge = {"pp": [(1, "P", Ka), (-1, "P", Ka)], "cc": [(1, "C", Ka), (-1, "C", Ka)], "cp": [(1, "C", Ka), (1, "P", Ka)],
             "ss": [(-1, "C", Ka), (-1, "P", Ka)]}[par]
    over, under = 10 * round(Ka * r.choice([1.2, 1.3, 1.4]) / 10), 10 * round(Ka * r.choice([.5, .6, .7, .8]) / 10)
    xs = [(over if b[1] == "C" else under) for b in begge]
    if min(abs(x - Ka) for x in xs) < 10:
        raise Avvis("kursen i (a) er for nær innløsningskursen")
    navn_a = [("bought" if b[0] > 0 else "sold") + (" call" if b[1] == "C" else " put") for b in begge]
    sv_a = [T_(f"Payoff of the {n} when {ST} = {_x(x)}", _ut(b, x), v, abs=0.01) for n, b, x in zip(navn_a, begge, xs)]
    xm = 10 * round(1.9 * Ka / 10)
    ekstra = {"pp": ("What is the sum of the two payoffs for every stock price? Why?",
                     "The sum is always zero: what the buyer gets, the seller pays",
                     "Says that the sum is always zero, because the buyer and the seller are the two sides of the same contract (1 p)"),
              "cp": ("Which of the two has no upper limit on what it can pay? What is the most the other one can pay?",
                     f"The call has no upper limit, because the stock price has none. The put pays at most {_k(Ka, v)}",
                     f"Says that the call has no upper limit, while the put pays at most {_k(Ka, v)} (when the stock is worth zero) (1 p)"),
              "ss": ("On which of the two can you lose without limit? What is the most you can lose on the other one?",
                     f"The loss on the sold call has no limit, because the stock price has none. The sold put costs you at most {_k(Ka, v)}",
                     f"Says that the loss on the sold call has no limit, while the sold put costs at most {_k(Ka, v)} (when the stock is worth zero) (1 p)")}
    ekstra["cc"] = ekstra["pp"]
    sp, sv, kr = ekstra[par]
    fe_a = []
    for i, (b, x) in enumerate(zip(begge, xs)):
        u = _ut(b, x)
        fe_a.append(Felle(-u, "Wrong sign. The seller pays what the buyer receives." if b[0] < 0 else "Wrong sign. A bought option never has a negative payoff.", i))
        fe_a.append(Felle(0.0, f"The {'call' if b[1] == 'C' else 'put'} is exercised at this price, because the stock is worth {'more' if b[1] == 'C' else 'less'} than the strike price.", i))
        fe_a.append(Felle(b[0] * x, "This is the stock price. The payoff is the difference from the strike price.", i))
    del_a = blandet_del(
        "a", poeng=5, tall_poeng=2,
        q=(f"<p>Draw the payoff at maturity of these two positions in two separate charts on paper. Label the axes and the points where the payoff meets them.</p>"
           f"<ol><li>{_benord(begge[0], v, navn)}</li><li>{_benord(begge[1], v, navn)}</li></ol>"
           f"<p>What does {'each position pay when ' + ST + ' = ' + _x(xs[0]) if xs[0] == xs[1] else 'position 1 pay when ' + ST + ' = ' + _x(xs[0]) + '? What does position 2 pay when ' + ST + ' = ' + _x(xs[1])}?</p>"
           f"<p>Then describe both charts in words. {sp}</p>"),
        svar=sv_a, tekst_ledd=f"Describe both charts in words. {sp}",
        kort=(f"<p><b>{_k(_ut(begge[0], xs[0]), v)} and {_k(_ut(begge[1], xs[1]), v)}.</b> The {navn_a[0]} {_form(begge[0], v)}. The {navn_a[1]} "
              + (f"is its mirror image below the axis" if par in ("pp", "cc") else _form(begge[1], v)) + f". {sv}.</p>"),
        losning=(f"<p>The payoff is the cash flow at maturity. You leave out the price paid today.</p>"
                 f"<p><b>Step 1: the formulas.</b> A bought call pays max(S<sub>T</sub> − K, 0) and a bought put pays max(K − S<sub>T</sub>, 0), where K is the strike price. The seller has the same payoff with a minus sign.</p>"
                 f"<p><b>Step 2: the numbers.</b> " + " ".join(
                     f"The {n} at {ST} = {_x(x)}: {f'{_x(x)} − {_x(Ka)}' if b[0] > 0 else f'−({_x(x)} − {_x(Ka)})'} = {_x(_ut(b, x))}." if b[1] == "C" else
                     f"The {n} at {ST} = {_x(x)}: {f'{_x(Ka)} − {_x(x)}' if b[0] > 0 else f'−({_x(Ka)} − {_x(x)})'} = {_x(_ut(b, x))}." for n, b, x in zip(navn_a, begge, xs)) + "</p>"
                 f"<p><b>Step 3: the charts.</b></p>"
                 + _figur(*[_diagram(v, [(_legnavn(b), [b], "en")], xm, 128, f"{_legnavn(b)}: the payoff {_form(b, v)}") for b in begge],
                          tekst=f"First the {navn_a[0]}, then the {navn_a[1]}")
                 + f"<p><b>Step 4: compare.</b> {sv}.</p>"
                 f"<p><b>Remember:</b> a bought option never has a negative payoff. A sold option never has a positive one.</p>"),
        kriterier=[f"Position 1: the {navn_a[0]} {_form(begge[0], v)} (1 p)", f"Position 2: the {navn_a[1]} {_form(begge[1], v)} (1 p)", kr],
        feller=_rydd(sv_a, fe_a))

    # ================= (b) summen, navnet og formålet
    lavest, hoyest = K[0], K[-1]
    if len(K) == 1:
        xb = sorted({10 * round(K[0] * f / 10) for f in (r.choice([.4, .5, .6]), r.choice([.7, .8, .9]))} | {10 * round(K[0] * r.choice([1.2, 1.3, 1.4, 1.5]) / 10)})
    else:
        midt = [s for s in range(5 * round((lavest + 5) / 5), hoyest, 5) if s != (lavest + hoyest) / 2]
        if not midt:
            raise Avvis("ingen kurs mellom")
        xb = [10 * round(lavest * r.choice([.5, .6, .7, .8]) / 10), r.choice(midt), 10 * round(hoyest * r.choice([1.2, 1.3, 1.4]) / 10)]
    if len(xb) != 3 or min(abs(x - k) for x in xb for k in K) < 5:
        raise Avvis("kursene i (b) er for nær innløsningskursene")
    yb = [_sum(st.ben, x) for x in xb]
    sv_b = [T_(f"Sum when {ST} = {_x(x)}", y, v, abs=0.01) for x, y in zip(xb, yb)]
    en, to = st.ben
    fe_b = []
    for i, x in enumerate(xb):
        a_, b_ = _ut(en, x), _ut(to, x)
        fe_b.append(Felle(a_, "This is position 1 alone. Add position 2.", i))
        fe_b.append(Felle(a_ - b_, "Wrong sign on position 2. " + ("You sold the option, so its payoff counts with a minus." if to[0] < 0 else "You bought the option, so its payoff counts with a plus."), i))
        rett = sum(n * (x if typ == "S" else x - k_ if typ == "C" else k_ - x) for n, typ, k_ in st.ben)
        fe_b.append(Felle(float(rett), "You counted an option that nobody exercises at this stock price. Its payoff is zero.", i))
    rader_b = [[_x(x), _x(_ut(en, x)), _x(_ut(to, x)), f"<b>{_x(y)}</b>"] for x, y in zip(xb, yb)]
    navn_b = [_legnavn(b) for b in st.ben]
    kol_b = [_kolonne(b) for b in st.ben]
    xmb = 10 * round(hoyest * (2 if len(K) == 1 else 1.6) / 10)
    del_b = blandet_del(
        "b", poeng=6, tall_poeng=3,
        q=(f"<p>Now you hold both of these positions:</p>{st.liste}"
           f"<p>Draw them in one chart on paper, together with their sum. What is the sum when {ST} is {_x(xb[0])}, {_x(xb[1])} and {_x(xb[2])}?</p>"
           f"<p>What is the name of this strategy? What is its purpose? What does position 2 add and what do you pay or give up for it?</p>"),
        selvstendig=True, svar=sv_b, tekst_ledd="Name of the strategy? Purpose? What does position 2 add and what do you pay or give up for it?",
        kort=(f"<p><b>{_og([_k(y, v) for y in yb])}. {st.navn}.</b> {st.formal}. {st.to}.</p>"),
        losning=(f"<p>Find the payoff of each position first. Then add the two for every stock price.</p>"
                 f"<p><b>Step 1: add.</b></p>{_tab([ST] + kol_b + ['Sum'], rader_b)}"
                 f"<p><b>Step 2: draw.</b> The sum {st.ordform}.</p>"
                 + _figur(_diagram(v, [("Sum", st.ben, "sum"), (navn_b[0], [en], "a"), (navn_b[1], [to], "b")], xmb, 170,
                                   f"{st.navn}. {navn_b[0]}, {navn_b[1]} and their sum. The sum {st.ordform}"))
                 + f"<p><b>Step 3: name and purpose.</b> This is a <b>{st.navn.lower()}</b>. {st.formal}. {st.to}.</p>"
                 f"<p><b>Typical mistake:</b> {'counting the sold option with a plus. The seller pays.' if to[0] < 0 else 'talking about profit. The chart shows the payoff at maturity, before the price you paid today.'}</p>"
                 f"<p><b>Remember:</b> name, purpose and one sentence about the second position. That is what the exam asks for.</p>"),
        kriterier=st.krit, feller=_rydd(sv_b, fe_b))

    # ================= (c) prisen i treet
    p0, pu, pd = L.o.pi, L.u.pi, L.d.pi
    tol = _slingring([L], [_L(T, [_ut(b, s) for s in T.slutt], rente) for b in st.ben])
    sv_c = [T_("Value in year 1 after an up move", L.Zu, v, abs=tol), T_("Value in year 1 after a down move", L.Zd, v, abs=tol), T_("Value today", L.Z, v, abs=tol)]
    n_u, n_d, n_0 = _nodetekst(L.u, "Value", 0, 0), _nodetekst(L.d, "Value", 0, 0), _nodetekst(L.o, "Value", 0, 0)
    samme, halv = _gale(L, tol)
    alene = _L(T, Zo, rente)
    ordo = "put" if slag == "vern" else "sold call"
    fe_c = [
        Felle(T.S0 * L.u.D + L.u.B, f"You used today's stock price {_x(T.S0)} in the up node. The stock costs {_x(T.Su)} there.", 0),
        Felle(T.Su * L.u.D + L.u.B * (1 + rente), "You did not discount B. The bond pays in year 2, so divide by 1 + r.", 0),
        Felle(T.S0 * L.d.D + L.d.B, f"You used today's stock price {_x(T.S0)} in the down node. The stock costs {_x(T.Sd)} there.", 1),
        Felle(T.Sd * L.d.D + L.d.B * (1 + rente), "You did not discount B. The bond pays in year 2, so divide by 1 + r.", 1),
        Felle(samme, SAMME_PI, 2),
        Felle(L.Z * (1 + rente), "You discounted one year only. The payoff comes in year 2.", 2),
        Felle(halv, HALV_PI, 2),
    ]
    if slag in ("vern", "dekket"):
        fe_c += [Felle(alene.u.Z, f"This is the value of the {ordo} alone. The portfolio includes the share.", 0),
                 Felle(alene.d.Z, f"This is the value of the {ordo} alone. The portfolio includes the share.", 1),
                 Felle(alene.Z, f"This is the value of the {ordo} alone. The portfolio includes the share.", 2)]
    fe_c = [f for f in fe_c if abs(f.verdi - sv_c[f.i].verdi) > 1e-9]
    rader_c = [[_vei(sti), _x(_ut(en, s)), _x(_ut(to, s)), f"<b>{_x(z)}</b>"] for sti, s, z in zip(T.stier, T.slutt, Z)]
    hode_c = ["Path"] + kol_b + ["Sum"]
    verdier = dict(zip(T.NAVN, [_z(L.Z), _z(L.Zu), _z(L.Zd)] + [_x(z) for z in Z]))
    _stem((p0 * rund(L.Zu, 3) + (1 - p0) * rund(L.Zd, 3)) / (1 + rente), L.Z)
    tre_q = _treq(T, v, navn)
    aksjesjekk = ""
    if slag in ("vern", "dekket"):
        _stem(T.S0 + rund(alene.Z, 3), L.Z)
        aksjesjekk = (f"<p><b>Shortcut.</b> The share is worth its own price in every node, so you can price the option alone and add the share: {_x(T.S0)} {'+' if alene.Z > 0 else '−'} "
                      f"{_z(abs(alene.Z))} = {_z(L.Z)}.</p>")
    del_c = tall_del(
        "c", poeng=9,
        q=(f"<p>The stock price of {navn} can move like this over the next two years:</p>{tre_q}"
           f"<p>You hold both positions from (b). What is this portfolio worth in year 1 after an up move, in year 1 after a down move and today?</p>"),
        gitt=f"<p>From (b): the portfolio is {st.kort}.</p>", svar=sv_c,
        kort=(f"<p><b>{_b(L.Zu, v)} (up), {_b(L.Zd, v)} (down) and {_b(L.Z, v)} today.</b> The portfolio pays {_x(Z[0])}, {_x(Z[1])}, {_x(Z[2])} and {_x(Z[3])} on the four paths. Go backwards with a new Δ and B in each node.</p>"),
        losning=(f"<p>Find what the portfolio pays on each path. Then go backwards: in each node, find the Δ shares and the amount B in bonds that give the same payoff.</p>"
                 f"<p><b>Step 1: payoffs in year 2.</b> The first column shows the stock price in years 1 and 2.</p>{_tab(hode_c, rader_c)}"
                 f"<p><b>Step 2: up node ({_x(T.Su)}).</b> {n_u}</p>"
                 f"<p><b>Step 3: down node ({_x(T.Sd)}).</b> {n_d}</p>"
                 f"<p><b>Step 4: today.</b> {n_0}</p>"
                 + _figur(_trefig(T, v, verdier), tekst="Stock price on top, value of the portfolio below")
                 + f"<p><b>Check.</b> The risk-neutral probability of an up move today is ({_x(T.S0)} × {_x(1 + rente, 4)} − {_x(T.Sd)})/({_x(T.Su)} − {_x(T.Sd)}) = {_x(p0)}. "
                 f"({_x(p0)} × {_z(L.Zu)} + {_x(1 - p0)} × {_zp(L.Zd)})/{_x(1 + rente, 4)} = {_z(L.Z)}.</p>{aksjesjekk}"
                 f"<p><b>Remember:</b> up and down are different in each node. Find a new Δ and B every time.</p>"),
        feller=_rydd(sv_c, fe_c))

    # ================= (d) det ekstra trekket
    regler, k = _trekkregler(r, T, monster)
    M = _medtrekk(T, Z, rente, k)
    truffet = [n for n in ("u", "d") + T.SLUTT if k[n]]
    grense = [n for n, a in T.avk().items() if any(R.paa_grensen(a) for R in regler)]
    diff = M.Z - L.Z
    if truffet and abs(diff) < 0.15:
        raise Avvis("trekket betyr for lite")
    # Kontroll: verdien av trekket er kontantene ganget med sannsynligheten for stien, diskontert.
    pr = {"u": p0, "d": 1 - p0, "uu": p0 * pu, "ud": p0 * (1 - pu), "du": (1 - p0) * pd, "dd": (1 - p0) * (1 - pd)}
    _lik(diff, sum(k[n] * pr[n] / (1 + rente) ** len(n) for n in k))
    tol_d = _slingring([M], [L, _medtrekk(T, [0] * 4, rente, k)], felt=(2,))
    sv_d = [T_("Value today with the feature", M.Z, v, abs=tol_d)]
    samme_d, halv_d = _gale(M, tol_d)
    fra0 = _medtrekk(T, Z, rente, _kontant(T, regler, fra0=True))
    avk = T.avk()
    paa = lambda R: list(dict.fromkeys(_q(a) for a in avk.values() if R.paa_grensen(a)))      # avkastningene som ligger på grensen
    fe_likt = []
    for valg in ([R] for R in regler if paa(R)):
        fe_likt.append(Felle(_medtrekk(T, Z, rente, _kontant(T, regler, likt=valg)).Z, f"You counted a return that is exactly at the limit. {_ikke(valg[0], paa(valg[0])[0])}.", 0))
    if len(fe_likt) == 2:
        fe_likt.append(Felle(_medtrekk(T, Z, rente, _kontant(T, regler, likt=regler)).Z, f"You counted returns that are exactly at the limits. {' and '.join(_ikke(R, paa(R)[0]) for R in regler)}.", 0))
    fe_d = [
        Felle(L.Z, "This is the value without the feature. At least one step in the tree triggers a payment.", 0) if truffet else None,
        *fe_likt,
        Felle(fra0.Z, "You measured the return in year 2 from today's price. The feature uses the return from year 1 to year 2.", 0),
        Felle(L.Z - diff, "Wrong direction. Check who pays and who receives.", 0) if truffet else None,
        Felle(L.Z + sum(k.values()), ("You added the payment itself. It comes only on one path and later, so it is worth less today." if len(truffet) == 1 else
                                      "You added the payments themselves. They come only on some paths and later, so they are worth less today."), 0) if truffet else None,
        Felle(M.Z - (k["u"] * p0 + k["d"] * (1 - p0)) / (1 + rente), "You forgot the payment in year 1. It comes on top of the value in that node.", 0) if k["u"] or k["d"] else None,
        Felle(samme_d, SAMME_PI, 0),
        Felle(halv_d, HALV_PI, 0),
    ]
    rader_d = [[f"Year {len(n)}: {T.steg(n)}".replace(" ", NBSP), _q(avk[n]), "0, at the limit" if n in grense and not k[n] else "0" if not k[n] else f"<b>{'+' if k[n] > 0 else ''}{_x(k[n])}</b>"] for n in ("u", "d") + T.SLUTT]
    beskriv = lambda n: f"the step from {T.steg(n)} ({_q(avk[n])})"
    paa_gr = list(dict.fromkeys(_q(avk[n]) for n in grense))
    gr = "" if not grense else f" A return of exactly {paa_gr[0]} does not count." if len(paa_gr) == 1 else f" Returns of exactly {_og(paa_gr)} do not count."
    kr_gr = "" if not grense else f"Says that {_og(paa_gr)} {'is exactly at the limit, so it does' if len(paa_gr) == 1 else 'are exactly at the limits, so they do'} not count (1 p)"
    if not truffet:
        utfall = f"<p><b>{_b(M.Z, v)}, the same as in (c).</b> None of the six year-to-year returns is beyond a limit, so nobody ever pays anything.{gr}</p>"
        hvorfor = "No payoff changes in any state, so the value cannot change."
        krit_d = ["Compares the year-to-year returns in all six steps with the two limits (1 p)",
                  kr_gr,
                  "Concludes that the value is the same, because no payoff changes on any path (1 p)"]
    else:
        faar, gir = [n for n in truffet if k[n] > 0], [n for n in truffet if k[n] < 0]
        deler_ = []
        for verb, steg_ in (("receive", faar), ("pay", gir)):      # ett ledd per beløp: «you pay $15 on … and $5 on …»
            if steg_:
                deler_.append(f"you {verb} " + _og([f"{_k(abs(b), v)} on {_og([beskriv(n) for n in steg_ if k[n] == b])}" for b in dict.fromkeys(k[n] for n in steg_)]))
        s1 = _og(deler_)
        s1 = s1[0].upper() + s1[1:]
        if faar and gir:
            hvorfor = f"What you may {'receive' if diff > 0 else 'pay'} is worth more today than what you may {'pay' if diff > 0 else 'receive'}, so the portfolio is worth {'more' if diff > 0 else 'less'}."
        else:
            hvorfor = "The feature can only give you money, so the portfolio is worth more." if faar else "The feature can only cost you money, so the portfolio is worth less."
        utfall = f"<p><b>{_b(M.Z, v)}, {'more' if diff > 0 else 'less'} than {_b(L.Z, v)} in (c).</b> {s1}. {hvorfor}{gr}</p>"
        krit_d = [f"Finds that {'only ' if len(truffet) == 1 else ''}{_og([beskriv(n) for n in truffet])} trigger{'s' if len(truffet) == 1 else ''} a payment (1 p)",
                  (kr_gr if grense else
                   "Uses the return from one year to the next in every step, not the return since today (1 p)"),
                  f"Says that the value is {'higher' if diff > 0 else 'lower'} and why: {'the money you may receive is worth more than what you may pay' if faar and gir and diff > 0 else 'the money you may pay is worth more than what you may receive' if faar and gir else 'the feature can only give you money' if faar else 'the feature can only cost you money'} (1 p)"]
    nye = []
    if truffet:
        if k["uu"] or k["ud"] or k["u"]:
            nye.append(f"<b>Up node.</b> {_nodetekst(M.u, 'Value', 0, 0) if k['uu'] or k['ud'] else f'The payoffs in year 2 are the same as in (c), so the portfolio is worth {_z(L.u.Z)}.'}"
                       + (f" Add the payment in year 1: {_z(M.u.Z)} {'+' if k['u'] > 0 else '−'} {_x(abs(k['u']))} = <b>{_z(M.Zu)}</b>." if k["u"] else ""))
        if k["du"] or k["dd"] or k["d"]:
            nye.append(f"<b>Down node.</b> {_nodetekst(M.d, 'Value', 0, 0) if k['du'] or k['dd'] else f'The payoffs in year 2 are the same as in (c), so the portfolio is worth {_z(L.d.Z)}.'}"
                       + (f" Add the payment in year 1: {_z(M.d.Z)} {'+' if k['d'] > 0 else '−'} {_x(abs(k['d']))} = <b>{_z(M.Zd)}</b>." if k["d"] else ""))
        nye.append(f"<b>Today.</b> {_nodetekst(M.o, 'Value', 0, 0)}")
        steg2 = "<p><b>Step 2: price again.</b> Only the nodes with a payment change.</p>" + "".join(f"<p>{x}</p>" for x in nye)
    else:
        steg2 = f"<p><b>Step 2: price again.</b> No payment is triggered, so all payoffs are as before. The value is still <b>{_z(M.Z)}</b>.</p>"
    sjekk = ""
    if truffet:
        # nok desimaler i sannsynligheten til at regnestykket gir det viste svaret
        des = next((x for x in (4, 5, 6) if abs(rund(sum(k[n] * rund(pr[n], x) / (1 + rente) ** len(n) for n in truffet), 3) - rund(diff, 3)) < 4e-4), 6)
        ledd = "".join((("" if i == 0 else " + ") if k[n] > 0 else ("−" if i == 0 else " − ")) + f"{_x(abs(k[n]))} × {_x(pr[n], des)}/{_x(1 + rente, 4)}{'' if len(n) == 1 else '<sup>2</sup>'}"
                       for i, n in enumerate(truffet))
        sjekk = (f"<p><b>Check.</b> The feature alone is worth its payment times the risk-neutral probability of the path, discounted: {ledd} = {_x(diff)}. "
                 f"That is the difference from (c){'' if abs(rund(M.Z, 3) - rund(L.Z, 3) - rund(diff, 3)) < 4e-4 else ', apart from rounding'}.</p>")
    del_d = blandet_del(
        "d", poeng=6, tall_poeng=3,
        q=(f"<p>The contract now has an extra feature. Each year you compare the stock price with the price one year earlier (the year-to-year return).</p>"
           f"<ul>{''.join(f'<li>{R.tekst(v)}</li>' for R in regler)}</ul>"
           f"<p>The feature holds for the portfolio as a whole. What is the portfolio worth today? Is it worth more, less or the same as in (c)? Explain which steps in the tree matter and why the value changes or not.</p>"),
        gitt=(f"<p>From (b): the portfolio is {st.kort}. From (c): it pays {_x(Z[0])} (up, up), {_x(Z[1])} (up, down), {_x(Z[2])} (down, up) and {_x(Z[3])} (down, down) in year 2. "
              f"Without the feature it is worth {_b(L.Zu, v)} in year 1 after an up move, {_b(L.Zd, v)} after a down move and {_b(L.Z, v)} today.</p>{tre_q}"),
        svar=sv_d, tekst_ledd="More, less or the same as in (c)? Which steps matter and why does the value change or not?",
        kort=utfall,
        losning=(f"<p>The feature only matters on steps where the return is beyond a limit. So find all six returns first.</p>"
                 f"<p><b>Step 1: year-to-year returns.</b></p>{_tab(['Step', 'Return', 'Payment'], rader_d)}"
                 f"{steg2}{sjekk}"
                 f"<p><b>Step 3: why?</b> {hvorfor}{gr}</p>"
                 f"<p><b>Remember:</b> test all six steps. A payment in year 1 is added to the value in that node.</p>"),
        kriterier=krit_d, feller=_rydd(sv_d, fe_d))

    # ================= (e) forklar
    del_e = _vinkel1(vinkel, dict(st=st, L=L, T=T, v=v, navn=navn, rente=rente, slag=slag, K=K, tre_q=tre_q, Z=Z))
    case = (f"<p>All options in this problem are European. They are written on one share of {navn} and mature in two years. The stock pays no dividends. "
            f"The risk-free rate is {_q(rente)} a year with annual compounding. {ST} is the stock price at maturity.</p><p>Give answers with three decimals. Do not round much in the intermediate steps.</p>")
    return ovelse(case, [del_a, del_b, del_c, del_d, del_e])


def _trekkregler(r, T, monster):
    """To regler som gir det mønsteret planen ber om. Med «lav» og «ingen» ligger en avkastning nøyaktig på grensen."""
    for _ in range(60):
        lav, hoy = r.choice([10, 15, 20, 25, 30, 35, 40]), r.choice([15, 20, 25, 30, 35, 40, 45])
        a, b = r.choice([5, 10, 15, 20]), r.choice([5, 10, 15, 20])
        f1, f2 = r.choice([(-1, 1), (1, -1), (-1, 1), (1, 1), (-1, -1)])
        regler = [_Regel("lav", lav, f1 * a), _Regel("hoy", hoy, f2 * b)]
        k = _kontant(T, regler)
        t = [n for n in k if k[n]]
        paa = [n for n, x in T.avk().items() if any(R.paa_grensen(x) for R in regler)]
        ar1, ar2 = [n for n in t if len(n) == 1], [n for n in t if len(n) == 2]
        lavt = [n for n in t if T.avk()[n] < 0]
        ok = {"lav": len(t) == 1 and len(ar2) == 1 and len(lavt) == 1 and paa,
              "hoy": len(t) == 1 and len(ar2) == 1 and not lavt,
              "aar1": len(ar1) == 1 and len(ar2) == 1,
              "begge": len(ar2) == 2 and not ar1 and len(lavt) == 1,
              "ingen": not t and paa}[monster]
        if ok:
            return regler, k
    raise Avvis("ingen grenser gir mønsteret")


def _vinkel1(vinkel, z):
    """Del (e) i ov-tre1: 3 poeng med forklaring og ingen regning."""
    st, L, T, v, navn, rente, slag, K = z["st"], z["L"], z["T"], z["v"], z["navn"], z["rente"], z["slag"], z["K"]
    fra = f"From (b): the portfolio is {st.kort}. From (c): it is worth {_b(L.Z, v)} today"
    lite = st.navn.lower()
    if vinkel == "ekte":
        return tekst_del(
            "e", poeng=3, setninger="Answer in at most four sentences.",
            q=(f"<p>A friend has studied {navn} and is sure that an up move is far more likely than a down move in both years. Does this change the price of the portfolio "
               f"from (c)? Explain intuitively why the probabilities do or do not matter.</p>"),
            gitt=f"<p>{fra}.</p>",
            kort=(f"<p>No, the price is still {_b(L.Z, v)}. You can copy the portfolio with Δ shares and B in bonds. The copy pays the same after an up move and after a down move, so it does not matter how likely each of them is. "
                  f"What people believe is already in today's stock price: if more investors expect a rise, the stock price moves first.</p>"),
            losning=(f"<p><b>The copy.</b> In each node you can buy Δ shares and put B in bonds, so that you get exactly what the portfolio pays in both states. The same payoffs must have the same price. Otherwise there is arbitrage.</p>"
                     f"<p><b>Where are the probabilities?</b> You never used them to find Δ and B. You only used the stock prices, the payoffs and the interest rate.</p>"
                     f"<p><b>Do they never matter?</b> They matter through the stock price. If the market gets more optimistic, {_x(T.S0)} is no longer the right price today. When the stock price changes, the option prices change too.</p>"
                     f"<p><b>Typical mistake:</b> finding the expected payoff with the real probabilities and discounting it at the risk-free rate. That mixes real odds with a rate for safe money.</p>"
                     f"<p><b>Remember:</b> the risk-neutral probability is a tool for pricing. It is not a forecast.</p>"),
            kriterier=[f"Says that the price does not change (1 p)",
                       "Explains the copy: Δ shares and B in bonds pay the same as the portfolio in both states, so the odds do not matter (1 p)",
                       "Says that beliefs about the stock are already in today's stock price (1 p)"])
    if vinkel == "tak":
        topp = max(K) - min(K)
        pv = topp / (1 + rente) ** 2
        return tekst_del(
            "e", poeng=3, setninger="Answer in at most four sentences.",
            q=(f"<p>Without using the tree: why must the portfolio from (c) have a positive price today? Why can it never cost more than the present value of its highest payoff?</p>"),
            gitt=f"<p>{fra}. The highest payoff is {_k(topp, v)}. Its present value is {_b(pv, v)}.</p>",
            kort=(f"<p>The payoff is never negative and sometimes positive. If the price was zero or less, you would get a chance to win for free, which is arbitrage. The payoff is never above {_k(topp, v)}. "
                  f"A bond that pays {_k(topp, v)} for sure in two years costs {_b(pv, v)}, so nobody pays more than that for a payoff that is at most as good.</p>"),
            losning=(f"<p><b>The floor.</b> Look at the chart in (b). The sum is never below zero, because the option you bought always pays at least as much as the one you sold costs you. A lottery ticket without a losing side must cost something. "
                     f"Otherwise everybody would take it for free.</p>"
                     f"<p><b>The ceiling.</b> The best you can get is the distance between the two strike prices, {_x(max(K))} − {_x(min(K))} = {_x(topp)}. A risk-free bond gives you {_k(topp, v)} in every state and costs {_x(topp)}/{_x(1 + rente, 4)}<sup>2</sup> = {_b(pv, v)}. "
                     f"If the spread cost more, you would sell the spread and buy the bond. You would have money left today and never owe anything net later.</p>"
                     f"<p><b>Check.</b> {_b(L.Z, v)} from (c) lies between 0 and {_b(pv, v)}.</p>"
                     f"<p><b>Remember:</b> you can bound a price by comparing payoffs state by state. You do not need a model for that.</p>"),
            kriterier=["Says that the payoff is never negative and positive in some states (1 p)",
                       "Concludes that a price of zero or less would be arbitrage (something for nothing) (1 p)",
                       f"Explains the ceiling: the payoff is at most {_k(topp, v)}, so the spread cannot cost more than a risk-free bond that pays {_k(topp, v)} for sure (1 p)"])
    if vinkel == "hedge":
        D, B = L.o.D, L.o.B
        kjop = f"{'buy' if D > 0 else 'sell short'} {_x(abs(D))} shares"
        lan = f"{'put' if B > 0 else 'borrow'} {_b(abs(B), v)}{' in risk-free bonds' if B > 0 else ' at the risk-free rate'}"
        if abs(D) < 0.02 or abs(L.u.D - L.d.D) < 0.05:
            raise Avvis("Δ sier for lite")
        return tekst_del(
            "e", poeng=3, setninger="Answer in at most four sentences.",
            q=(f"<p>A bank sells you the portfolio at the price from (c). The bank does not want any risk. What should it do today with the money it gets? Why can it not lose money in year 1? "
               f"Why must it trade again in year 1?</p>"),
            gitt=f"<p>{fra} and {_b(L.Zu, v)} or {_b(L.Zd, v)} in year 1. The copy today has Δ = {_x(D)} shares and B = {_b(B, v)} in risk-free bonds (a negative number means short or borrowed).</p>",
            kort=(f"<p>The bank should {kjop} and {lan}. Together this costs exactly {_b(L.Z, v)}. In year 1 the copy is worth {_b(L.Zu, v)} after an up move and {_b(L.Zd, v)} after a down move, the same as the bank owes you. "
                  f"The two nodes have different Δ, so the bank must adjust the number of shares in year 1 to be safe until year 2.</p>"),
            losning=(f"<p><b>The copy.</b> The bank has sold a payoff. It protects itself by owning the same payoff: Δ = {_x(D)} shares and B = {_b(B, v)}. The cost is {_x(T.S0)} × {_p(D)} {'+' if B >= 0 else '−'} {_x(abs(B))}, about {_b(L.Z, v)}. "
                     f"That is what you paid.</p>"
                     f"<p><b>Year 1.</b> The copy was built to be worth {_x(L.Zu)} or {_x(L.Zd)}. What the bank owns equals what it owes in both cases.</p>"
                     f"<p><b>Why trade again?</b> From year 1 to year 2 the portfolio reacts to the stock price in another way: Δ is {_x(L.u.D)} after an up move and {_x(L.d.D)} after a down move. The bank buys or sells shares to match. "
                     f"No new money is needed, because the copy is worth exactly what the new copy costs.</p>"
                     f"<p><b>Remember:</b> hedging means owning a copy of what you owe. The copy must be adjusted when Δ changes.</p>"),
            kriterier=[f"Says that the bank should buy the copy: {kjop} and {lan} (1 p)",
                       "Explains that the copy is worth the same as what the bank owes after an up move and after a down move (1 p)",
                       "Explains that Δ is different in each node in year 1, so the number of shares must be adjusted (1 p)"])
    if vinkel == "billig":
        return tekst_del(
            "e", poeng=3, setninger="Answer in at most four sentences.",
            q=(f"<p>Compare your portfolio from (b) with one where both options have a strike price of {_k(T.S0, v)}, today's stock price. Which one costs more today? Explain intuitively, without calculations. When would you still choose the more expensive one?</p>"),
            gitt=f"<p>{fra}.</p>",
            kort=(f"<p>The other portfolio, a straddle, costs more. Its call has a lower strike price and its put has a higher strike price, so it pays more at almost every stock price. Your strangle pays nothing between {_k(K[0], v)} and {_k(K[1], v)}. "
                  f"Choose the straddle when you expect a move that may not be large enough for the strangle to pay.</p>"),
            losning=(f"<p><b>Compare the charts.</b> With the same strike price for both options you have a straddle. It is a V that touches zero only at {_k(T.S0, v)}. The strangle is zero between {_k(K[0], v)} and {_k(K[1], v)}. For every stock price the straddle pays at least as much and usually more.</p>"
                     f"<p><b>Compare the options one by one.</b> A call with strike {_x(T.S0)} is worth more than a call with strike {_x(K[1])}. A put with strike {_x(T.S0)} is worth more than a put with strike {_x(K[0])}.</p>"
                     f"<p><b>So which one?</b> The strangle is cheaper, but needs a larger move. It is for someone who is very sure that something big will happen. If the move may be smaller, the straddle is the better choice.</p>"
                     f"<p><b>Remember:</b> a payoff that is never worse and sometimes better must cost more.</p>"),
            kriterier=["Says that the portfolio with equal strike prices (the straddle) costs more (1 p)",
                       "Explains why: it pays more at (almost) every stock price, because its strike prices are closer to today's price (1 p)",
                       "Says when to choose it: when you expect a move that may be too small for the strangle to pay (1 p)"])
    # risiko: kursen kan bevege seg mer
    opp = slag != "dekket"
    s0 = _k(T.S0, v)
    hvorfor, slutt, krit2, krit3 = {
        "vern": (f"The put makes sure that you never get less than {_k(K[0], v)}. A larger fall costs you nothing more, while a larger rise gives you more",
                 f"The share itself still costs {s0}, so the extra value comes from the put",
                 "Explains the payoff: the put limits the loss, so a larger fall does not hurt, while a larger rise gives more (1 p)",
                 "Says that the extra value comes from the put: the owner of an option has a limited loss, while the share costs the same as before (1 p)"),
        "straddle": ("The straddle pays the distance between the stock price and the strike price. Larger moves in either direction give a larger payoff",
                     "You can never lose more than the price you paid, however large the moves are",
                     "Explains the payoff: larger moves in both directions give larger payoffs (1 p)",
                     "Says that the owner of the options has a limited loss: the payoff is never negative (1 p)"),
        "dekket": (f"You never get more than {_k(K[0], v)}, so a larger rise gives you nothing extra. A larger fall costs you more",
                   f"The share itself still costs {s0}, so the loss comes from the sold call: it is now worth more to the buyer and you owe it",
                   f"Explains the payoff: the gain stops at {_k(K[0], v)}, so a larger rise gives nothing, while a larger fall costs more (1 p)",
                   "Says that the loss comes from the sold call: it is worth more when the stock can move more, which hurts the seller (1 p)")}[slag]
    return tekst_del(
        "e", poeng=3, setninger="Answer in at most four sentences.",
        q=(f"<p>Suppose that the stock price of {navn} can move much more in both directions, while today's price and the interest rate are the same. Is the portfolio from (c) worth more or less today? Explain intuitively why.</p>"),
        gitt=f"<p>{fra}.</p>",
        kort=(f"<p>It is worth {'more' if opp else 'less'}. {hvorfor}. {slutt}.</p>"),
        losning=(f"<p><b>Think about the chart in (b).</b> Larger moves push the stock price out to both sides of the chart.</p>"
                 f"<p><b>What happens to the payoff?</b> {hvorfor}.</p>"
                 f"<p><b>Where does the change come from?</b> {slutt}. {'An owner of an option likes risk, because the loss is limited.' if opp else 'The seller of an option dislikes risk, because it is the buyer who has the limited loss.'}</p>"
                 f"<p><b>Typical mistake:</b> saying that more risk always lowers the value. That holds for investors who hold the risk. The owner of an option only gets the good side of it.</p>"
                 f"<p><b>Remember:</b> more risk raises the value of a bought option and hurts the one who sold it.</p>"),
        kriterier=[f"Says that the {lite} is worth {'more' if opp else 'less'} (1 p)", krit2, krit3])


# =====================================================================================
#   ov-tre2
# =====================================================================================
# strategi, regelen for innløsningskursen, om putten i (d) innløses tidlig, vinkelen i (e), valuta
_TRE2 = [
    ("straddle", "maks", True, "regel", "$"),
    ("bjorn", "snitt", True, "amerikansk", "NOK"),
    ("strangle", "maks", False, "call", "$"),
    ("okse", "maks", True, "regel", "NOK"),
    ("straddle", "snitt", True, "fast", "NOK"),
    ("bjorn", "maks", True, "regel", "$"),
    ("okse", "snitt", True, "call", "$"),
    ("strangle", "snitt", False, "amerikansk", "NOK"),
    ("straddle", "maks", True, "call", "NOK"),
    ("bjorn", "maks", False, "amerikansk", "$"),
    ("strangle", "maks", True, "regel", "NOK"),
    ("straddle", "snitt", False, "fast", "$"),
]
# Prosentene for posisjon 1, posisjon 2 og putten i (d). 75 % (2025) og 75 og 50 % (2026) er brukt på eksamen.
_PROSENT = {
    ("straddle", "maks"): [(p, p, p) for p in (70, 80, 85, 90)],
    ("straddle", "snitt"): [(100, 100, 100)],
    ("strangle", "maks"): [(a, c, a) for a in (80, 85, 90) for c in (60, 65, 70, 75) if a - c >= 10],
    ("strangle", "snitt"): [(a, c, c) for a in (110, 120) for c in (80, 90)],
    ("bjorn", "maks"): [(a, c, a) for a in (80, 85, 90, 95) for c in (60, 65, 70) if a - c >= 15],
    ("bjorn", "snitt"): [(a, c, a) for a in (100, 110, 120) for c in (80, 90) if a - c >= 20],
    ("okse", "maks"): [(a, c, c) for a in (50, 60, 65, 70) for c in (80, 85, 90) if c - a >= 15],
    ("okse", "snitt"): [(a, c, c) for a in (80, 90) for c in (100, 110, 120) if c - a >= 20],
}


@oppgave("ov-tre2", tema="tre", tittel="Exotic strike prices in a tree and an American put",
         antall=12, sjanger="eksotisk", kilde="Spring 2025 Q4, Spring 2026 Q4, Fall 2025 Q4")
def _(r):
    i = _NR.get("ov-tre2", 0)
    return _levert("ov-tre2", _trekk(r, lambda q: _tre2(q, AKSJER[(i + 9) % len(AKSJER)], *_plan("ov-tre2", _TRE2))))


def _maal(regel, sti):
    """Tallet innløsningskursen er en andel av: høyeste kurs eller gjennomsnittet så langt."""
    return max(sti) if regel == "maks" else sum(sti) / len(sti)


def _andel(p, regel, ar="in years 0, 1 and 2"):
    """«80% of the highest stock price in years 0, 1 and 2»."""
    hva = "highest stock price" if regel == "maks" else "average stock price"
    return f"equal to the {hva} {ar}" if p == 100 else f"of {p}% of the {hva} {ar}"


def _eksord(b, p, regel, ar="in years 0, 1 and 2"):
    n, typ, _ = b
    return f"one {'bought' if n > 0 else 'sold'} {'call' if typ == 'C' else 'put'} with a strike price {_andel(p, regel, ar)}"


_SNITT = {}


def _snittre(r, rente):
    """Et tre der gjennomsnittet av de tre kursene er et helt tall på alle fire stiene. π i dag har høyst tre desimaler."""
    a = round(rente * 1000)
    if a not in _SNITT:
        ut = []
        for S0 in range(80, 165, 5):
            for Su, Sd in _steg(S0, a, 5, (1.1, 1.45), (.6, .92), diff=(30, 45, 60, 75)):
                for M in range(5 * -(-S0 * 85 // 500), S0 * 115 // 100 + 1, 5):
                    if (S0 + Su + M) % 3 or not Sd * 1.08 <= M <= Su * .92:
                        continue
                    for Suu in range(M + 30, int(Su * 1.5) + 1, 15):
                        for Sdd in range(M - 30, int(Sd * .5), -15):
                            pu, pd = ((1000 + a) * Su / 1000 - M) / (Suu - M), ((1000 + a) * Sd / 1000 - Sdd) / (M - Sdd)
                            if Suu >= Su * 1.08 and Sdd <= Sd * .92 and .2 <= pu <= .8 and .2 <= pd <= .8:
                                ut.append(_T((S0, Su, Sd, Suu, M, M, Sdd)))
        _SNITT[a] = ut
    P = _SNITT[a]
    S0 = r.choice(sorted({T.S0 for T in P}))
    return r.choice([T for T in P if T.S0 == S0])


def _tre2(r, navn, slag, regel, tidlig, vinkel, v):
    rente = r.choice(RENTER)
    p1, p2, pp = r.choice(_PROSENT[slag, regel])
    T = _tre(r, rente, True) if regel == "maks" else _snittre(r, rente)
    S0, Su, Sd, M = T.S0, T.Su, T.Sd, T.Sud
    if any(sum(s) % 3 for s in T.stier) and regel == "snitt" or T.t in _EKSAMEN:
        raise Avvis("gjennomsnittet er ikke et helt tall")
    # ---------- strategien med vanlige innløsningskurser, til diagrammet i (a)
    K = (5 * round(S0 * r.choice([.9, 1, 1.1]) / 5),) if slag == "straddle" else \
        tuple(5 * round(S0 * f / 5) for f in r.choice([(.8, 1.1), (.85, 1.15), (.9, 1.1), (.8, 1.2), (.9, 1.2)]))
    st = _Strategi(slag, K, v, navn)
    bn = [st.ben[0][:2], st.ben[1][:2]]                # fortegn og type
    ps = (p1 / 100, p2 / 100)
    maal = [_maal(regel, s) for s in T.stier]
    if regel == "maks" and len({maal[1], maal[2]}) < 2:
        raise Avvis("samme høyeste kurs på de to midterste stiene")
    kk = [[p * m for m in maal] for p in ps]           # innløsningskursene per posisjon og sti
    for x in kk[0] + kk[1]:
        if abs(x * 10 - round(x * 10)) > 1e-7:
            raise Avvis("innløsningskursen har for mange desimaler")
    delz = [[_ut((n, typ, None), s, K_) for s, K_ in zip(T.slutt, kk[i])] for i, (n, typ) in enumerate(bn)]
    Z = [a + b for a, b in zip(*delz)]
    if not all(any(d) for d in delz):
        raise Avvis("en av opsjonene betaler aldri")
    if abs(Z[1] - Z[2]) < 4 or sum(abs(z) > 1e-9 for z in Z) < 2 or Z[0] == Z[1] or Z[2] == Z[3]:
        raise Avvis("utbetalingene er for like")
    if any(abs(s - K_) < 1e-9 for i in (0, 1) for s, K_ in zip(T.slutt, kk[i])):
        raise Avvis("sluttkurs lik innløsningskurs")
    L = _L(T, Z, rente)
    if min(abs(L.Zu - L.Zd), abs(L.Zu - L.Z), abs(L.Zd - L.Z)) < 0.5 or min(L.Zu, L.Zd, L.Z) < 0.5:
        raise Avvis("verdiene er for like")
    maalnavn = "highest" if regel == "maks" else "average"
    lik_kurs = p1 == p2

    # ================= (a) les diagrammet
    en, to = st.ben
    xm = 10 * round(K[-1] * (2 if len(K) == 1 else 1.6) / 10)
    kv = [_k(x, v) for x in K]
    linje = {"straddle": f"falls from {_x(K[0])} at a stock price of 0 to 0 at {_x(K[0])} and then rises",
             "strangle": f"falls from {_x(K[0])} at a stock price of 0 to 0 at {_x(K[0])}, is 0 up to {_x(K[-1])} and then rises",
             "okse": f"is 0 up to a stock price of {_x(K[0])}, rises to {_x(K[-1] - K[0])} at {_x(K[-1])} and stays there",
             "bjorn": f"is {_x(K[-1] - K[0])} up to a stock price of {_x(K[0])}, falls to 0 at {_x(K[-1])} and stays there"}[slag]
    fig_a = _figur(_diagram(v, [("", st.ben, "en")], xm, 170, f"Payoff at maturity. The line {linje}"))
    lest = {
        "straddle": (f"The line touches zero at one point, {kv[0]}. To the right it rises like a bought call. To the left it rises like a bought put. So both options have the strike price {kv[0]}",
                     [["Call", "0", f"{ST} − {_x(K[0])}"], ["Put", f"{_x(K[0])} − {ST}", "0"], ["Sum", f"{_x(K[0])} − {ST}", f"{ST} − {_x(K[0])}"]],
                     ["", f"Below {_x(K[0])}", f"Above {_x(K[0])}"]),
        "strangle": (f"The line is zero between {kv[0]} and {kv[-1]}. To the right it rises like a call bought with strike {kv[-1]}. To the left it rises like a put bought with strike {kv[0]}",
                     [[f"Call {_x(K[-1])}", "0", "0", f"{ST} − {_x(K[-1])}"], [f"Put {_x(K[0])}", f"{_x(K[0])} − {ST}", "0", "0"], ["Sum", f"{_x(K[0])} − {ST}", "0", f"{ST} − {_x(K[-1])}"]],
                     ["", f"Below {_x(K[0])}", "Between", f"Above {_x(K[-1])}"]),
        "okse": (f"The line starts at zero and starts to rise at {kv[0]}: that is a bought call. At {kv[-1]} it goes flat. Something must cancel the rise from there, which is a sold call with strike {kv[-1]}",
                 [[f"Call {_x(K[0])}", "0", f"{ST} − {_x(K[0])}", f"{ST} − {_x(K[0])}"], [f"Sold call {_x(K[-1])}", "0", "0", f"−({ST} − {_x(K[-1])})"], ["Sum", "0", f"{ST} − {_x(K[0])}", _x(K[-1] - K[0])]],
                 ["", f"Below {_x(K[0])}", "Between", f"Above {_x(K[-1])}"]),
        "bjorn": (f"Read from the right. The line is zero above {kv[-1]} and rises when the stock falls below it: that is a bought put. At {kv[0]} it goes flat. Something must cancel the rise from there, which is a sold put with strike {kv[0]}",
                  [[f"Put {_x(K[-1])}", f"{_x(K[-1])} − {ST}", f"{_x(K[-1])} − {ST}", "0"], [f"Sold put {_x(K[0])}", f"−({_x(K[0])} − {ST})", "0", "0"], ["Sum", _x(K[-1] - K[0]), f"{_x(K[-1])} − {ST}", "0"]],
                  ["", f"Below {_x(K[0])}", "Between", f"Above {_x(K[-1])}"])}[slag]
    par_ord = (f"one bought call and one bought put, both with a strike price of {kv[0]}" if slag == "straddle" else st.kort)
    del_a = tekst_del(
        "a", poeng=5,
        q=(f"<p>The chart shows the payoff at maturity of a portfolio of two options on {navn}. All sloping lines go up or down by 1 when the stock price changes by 1.</p>{fig_a}"
           f"<p>Which two options are in the portfolio? Say for each if it is a call or a put, if it is bought or sold and what the strike price is. What is this strategy called and what is its purpose?</p>"),
        kort=f"<p>The portfolio is <b>{par_ord}</b>. This is a <b>{st.navn.lower()}</b>. {st.formal}.</p>",
        losning=(f"<p>Read the chart piece by piece. Every kink is a strike price.</p>"
                 f"<p><b>Step 1: read the kinks.</b> {lest[0]}.</p>"
                 f"<p><b>Step 2: check by adding.</b></p>{_tab(lest[2], lest[1])}"
                 f"<p><b>Step 3: name and purpose.</b> This is a <b>{st.navn.lower()}</b>. {st.formal}. {st.to}.</p>"
                 f"<p><b>Remember:</b> calls change the slope to the right of their strike price, puts to the left of it.</p>"),
        kriterier=[f"Finds {_benord(en, v, navn, False)} (1 p)", f"Finds {_benord(to, v, navn, False)} (1 p)",
                   (f"Reads the strike price {kv[0]} for both options (1 p)" if len(K) == 1 else
                    f"Reads the strike prices: {_x(en[2])} for the {'bought ' if en[0] > 0 else 'sold '}{'call' if en[1] == 'C' else 'put'} and {_x(to[2])} for the {'bought ' if to[0] > 0 else 'sold '}{'call' if to[1] == 'C' else 'put'} (1 p)")] + st.krit[:2])

    # ================= (b) to stier til samme kurs
    kontrakt = f"<ol><li>{_eksord(st.ben[0], p1, regel)}</li><li>{_eksord(st.ben[1], p2, regel)}</li></ol>"
    kontrakt_kort = f"{_eksord(st.ben[0], p1, regel)} and {_eksord(st.ben[1], p2, regel)}"
    tre_q = _treq(T, v, navn)
    sv_b = [T_("Payoff after up and then down", Z[1], v, abs=0.01), T_("Payoff after down and then up", Z[2], v, abs=0.01)]

    def med(m):   # utbetalingen på hver sti når målet er et annet tall
        return [sum(_ut((n, typ, None), s, p * x) for (n, typ), p in zip(bn, ps)) for s, x in zip(T.slutt, m)]
    uten0 = med([_maal(regel, s[1:]) for s in T.stier])
    uten2 = med([_maal(regel, s[:2]) for s in T.stier])
    hele = med([m / 1 for m in maal]) if p1 == p2 == 100 else [sum(_ut((n, typ, None), s, m) for n, typ in bn) for s, m in zip(T.slutt, maal)]
    hel_feil = not p1 == p2 == 100 and any(hele)   # to like opsjonstyper nuller hverandre ut ved 100 %, og det svaret gir ingen
    fe_b = []
    for i, j in ((0, 1), (1, 2)):
        fe_b += [Felle(Z[3 - j], f"This is the payoff on the other path. Find the {maalnavn} price on each path separately.", i),
                 Felle(uten0[j], f"You left out today's stock price. The {maalnavn} price uses years 0, 1 and 2.", i),
                 Felle(uten2[j], f"You left out the stock price in year 2. The {maalnavn} price uses years 0, 1 and 2.", i),
                 Felle(hele[j], f"You used 100% of the {maalnavn} price as the strike price.", i) if hel_feil else None]
        fe_b.append(Felle(delz[0][j], "This is position 1 alone. Add position 2.", i))
    regntall = lambda s: f"the highest of {_x(s[0])}, {_x(s[1])} and {_x(s[2])}" if regel == "maks" else f"({_x(s[0])} + {_x(s[1])} + {_x(s[2])})/3"
    kurslinje = lambda j: (f"{'the strike price is' if lik_kurs else 'the strike prices are'} " +
                           (_x(kk[0][j]) if lik_kurs else f"{_x(kk[0][j])} and {_x(kk[1][j])}"))
    stitekst = lambda j: (f"{regntall(T.stier[j])}{' is' if regel == 'maks' else ' ='} {_x(maal[j])}, so {kurslinje(j)}. "
                          f"With a stock price of {_x(T.slutt[j])}, position 1 pays {_x(delz[0][j])} and position 2 pays {_x(delz[1][j])}. The sum is <b>{_x(Z[j])}</b>.")
    stor = lambda s: s[0].upper() + s[1:]
    del_b = blandet_del(
        "b", poeng=5, tall_poeng=3,
        q=(f"<p>Now look at another portfolio. It has two European options with exotic strike prices:</p>{kontrakt}"
           f"<p>The stock price of {navn} can move like this over the next two years:</p>{tre_q}"
           f"<p>What does the portfolio pay in year 2 if the stock first goes up and then down? What does it pay if the stock first goes down and then up?</p>"
           f"<p>The stock ends at {_x(M)} both times. Why is the payoff not the same?</p>"),
        selvstendig=True, svar=sv_b, tekst_ledd=f"The stock ends at {_x(M)} both times. Why is the payoff not the same?",
        kort=(f"<p><b>{_k(Z[1], v)} (up, down) and {_k(Z[2], v)} (down, up).</b> The strike price depends on the whole path, not only on the last price. "
              f"The {maalnavn} price is {_x(maal[1])} on the first path and {_x(maal[2])} on the second, so the same final price is compared with different strike prices.</p>"),
        losning=(f"<p>The strike price is not known today. It follows the path of the stock price. So take one path at a time.</p>"
                 f"<p><b>Up, then down.</b> The prices are {_x(S0)}, {_x(Su)} and {_x(M)}. {stor(stitekst(1))}</p>"
                 f"<p><b>Down, then up.</b> The prices are {_x(S0)}, {_x(Sd)} and {_x(M)}. {stor(stitekst(2))}</p>"
                 f"<p><b>Why are they different?</b> The final price is {_x(M)} both times. But on the first path the stock has been at {_x(Su)}, which lifts the {maalnavn} price and with it the strike price"
                 f"{'' if lik_kurs else 's'}. Such options are called path dependent.</p>"
                 f"<p><b>Typical mistake:</b> forgetting that today's price counts too.</p>"
                 f"<p><b>Remember:</b> never merge the up-down path and the down-up path when the contract looks at the whole path.</p>"),
        kriterier=[f"Says that the strike price depends on the whole path (the {maalnavn} price), not only on the final price (1 p)",
                   f"Compares the two paths: the {maalnavn} price is {_x(maal[1])} on one and {_x(maal[2])} on the other, so the strike price{'' if lik_kurs else 's'} and the payoff differ (1 p)"],
        feller=_rydd(sv_b, fe_b))

    # ================= (c) prisen
    p0, pu, pd = L.o.pi, L.u.pi, L.d.pi
    tol = _slingring([L], [_L(T, z, rente) for z in delz])
    samme, halv = _gale(L, tol)
    sv_c = [T_("Value in year 1 after an up move", L.Zu, v, abs=tol), T_("Value in year 1 after a down move", L.Zd, v, abs=tol), T_("Value today", L.Z, v, abs=tol)]
    n_u, n_d, n_0 = (_nodetekst(n, "Value", 0, 0) for n in (L.u, L.d, L.o))
    likt = lambda z: _L(T, z, rente)
    m1, m2 = likt([Z[0], Z[1], Z[1], Z[3]]), likt([Z[0], Z[2], Z[2], Z[3]])
    l0, l2, lb = likt(uten0), likt(uten2), likt([Z[0], Z[2], Z[1], Z[3]])
    fe_c = [
        Felle(m2.Zu, f"You used the payoff of the down-up path after an up move. The stock ends at {_x(M)} on both paths, but the strike price is not the same.", 0),
        Felle(m1.Zd, f"You used the payoff of the up-down path after a down move. The stock ends at {_x(M)} on both paths, but the strike price is not the same.", 1),
        Felle(m1.Z, f"You used the payoff of the up-down path on both paths that end at {_x(M)}. The strike price is not the same.", 2),
        Felle(m2.Z, f"You used the payoff of the down-up path on both paths that end at {_x(M)}. The strike price is not the same.", 2)]
    for i, k in enumerate(("Zu", "Zd", "Z")):
        fe_c += [Felle(getattr(l2, k), f"You left the stock price in year 2 out of the {maalnavn} price.", i),
                 Felle(getattr(l0, k), f"You left today's stock price out of the {maalnavn} price.", i)]
        if hel_feil:
            fe_c.append(Felle(getattr(likt(hele), k), f"You used 100% of the {maalnavn} price as the strike price.", i))
    fe_c.append(Felle(L.Z * (1 + rente), "You discounted one year only. The payoff comes in year 2.", 2))
    fe_c += [Felle(lb.Z, f"You swapped the up-down path and the down-up path. Both end at {_x(M)}, but the strike price is not the same.", 2), Felle(samme, SAMME_PI, 2), Felle(halv, HALV_PI, 2)]
    fe_c.append(Felle(L.Zu + L.u.B * rente, "You did not discount B. The bond pays in year 2, so divide by 1 + r.", 0))
    fe_c.append(Felle(L.Zd + L.d.B * rente, "You did not discount B. The bond pays in year 2, so divide by 1 + r.", 1))
    fe_c = [f for f in fe_c if abs(f.verdi - sv_c[f.i].verdi) > 1e-9]
    vei = [_vei(st_) for st_ in T.stier]
    tab1 = _tab(["Path", "Highest" if regel == "maks" else "Average", "Strike" if lik_kurs else "Strikes"],
                [[vei[j], _x(maal[j]), _x(kk[0][j]) if lik_kurs else f"{_x(kk[0][j])},{NBSP}{_x(kk[1][j])}"] for j in range(4)])
    tab2 = _tab(["Path", _pos(bn[0]), _pos(bn[1]), "Sum"], [[vei[j], _x(delz[0][j]), _x(delz[1][j]), f"<b>{_x(Z[j])}</b>"] for j in range(4)])
    verdier = dict(zip(T.NAVN, [_z(L.Z), _z(L.Zu), _z(L.Zd)] + [_x(z) for z in Z]))
    _stem((p0 * rund(L.Zu, 3) + (1 - p0) * rund(L.Zd, 3)) / (1 + rente), L.Z)
    del_c = tall_del(
        "c", poeng=8,
        q=(f"<p>What is the portfolio with the exotic strike prices worth in year 1 after an up move, in year 1 after a down move and today? You do not need to price each option on its own.</p>"),
        gitt=(f"<p>From (b): the portfolio is {kontrakt_kort}. It pays {_k(Z[1], v)} on the up-down path and {_k(Z[2], v)} on the down-up path.</p>{tre_q}"), svar=sv_c,
        kort=(f"<p><b>{_b(L.Zu, v)} (up), {_b(L.Zd, v)} (down) and {_b(L.Z, v)} today.</b> The portfolio pays {_x(Z[0])}, {_x(Z[1])}, {_x(Z[2])} and {_x(Z[3])} on the four paths. Go backwards with a new Δ and B in each node.</p>"),
        losning=(f"<p>First one row for each path. After that it is an ordinary tree. The first column shows the stock price in years 1 and 2.</p>"
                 f"<p><b>Step 1: the strike price{'' if lik_kurs else 's'}.</b> The {maalnavn} price uses years 0, 1 and 2. The price in year 0 is {_x(S0)}.{'' if lik_kurs else ' The last column shows the strike prices of position 1 and position 2.'}</p>{tab1}"
                 f"<p><b>Step 2: the payoffs in year 2.</b></p>{tab2}"
                 f"<p><b>Step 3: up node ({_x(Su)}).</b> {n_u}</p><p><b>Step 4: down node ({_x(Sd)}).</b> {n_d}</p><p><b>Step 5: today.</b> {n_0}</p>"
                 + _figur(_trefig(T, v, verdier), tekst="Stock price on top, value of the portfolio below")
                 + f"<p><b>Check.</b> The risk-neutral probability of an up move today is ({_x(S0)} × {_x(1 + rente, 4)} − {_x(Sd)})/({_x(Su)} − {_x(Sd)}) = {_x(p0)}. "
                 f"({_x(p0)} × {_z(L.Zu)} + {_x(1 - p0)} × {_zp(L.Zd)})/{_x(1 + rente, 4)} = {_z(L.Z)}.</p>"
                 f"<p><b>Remember:</b> an exotic option only changes the payoffs in the last column. The pricing is the same as always.</p>"),
        feller=_rydd(sv_c, fe_c))

    # ================= (d) amerikansk put med samme regel
    del_d, E, A, info = _amput(r, T, v, navn, rente, regel, pp / 100, tidlig, tre_q)

    # ================= (e) forklar
    del_e = _vinkel2(vinkel, dict(st=st, T=T, v=v, navn=navn, rente=rente, regel=regel, pp=pp, E=E, A=A, L=L, info=info, bn=bn, slag=slag, maalnavn=maalnavn, kontrakt_kort=kontrakt_kort))
    case = (f"<p>All options in this problem are written on one share of {navn} and mature in two years. The stock pays no dividends. The risk-free rate is {_q(rente)} a year with annual compounding. "
            f"{ST} is the stock price at maturity.</p><p>Give answers with three decimals. Do not round much in the intermediate steps.</p>")
    return ovelse(case, [del_a, del_b, del_c, del_d, del_e])


def _vei(sti):
    """Stien som kursene i år 1 og 2, til første kolonne i tabellene: «150, 115»."""
    return f"{_x(sti[1])},{NBSP}{_x(sti[2])}"


def _pos(b):
    n, typ = b
    return ("Call" if typ == "C" else "Put") if n > 0 else ("Sold call" if typ == "C" else "Sold put")


def _amput(r, T, v, navn, rente, regel, p, tidlig, tre_q):
    """Del (d) i ov-tre2: en put med samme regel, som europeisk og som amerikansk."""
    maalnavn = "highest" if regel == "maks" else "average"
    K2 = [p * _maal(regel, s) for s in T.stier]
    K1 = [p * _maal(regel, s) for s in ((T.S0, T.Su), (T.S0, T.Sd))]
    if any(abs(x * 100 - round(x * 100)) > 1e-7 for x in K1 + K2):
        raise Avvis("innløsningskursen har for mange desimaler")
    Z = [max(k - s, 0.0) for k, s in zip(K2, T.slutt)]
    inn = (max(K1[0] - T.Su, 0.0), max(K1[1] - T.Sd, 0.0))
    E = _L(T, Z, rente)
    A = _L(T, Z, rente, inn=inn)
    if sum(z > 0 for z in Z) < 2 or E.Z < 1:
        raise Avvis("putten er nesten verdiløs")
    if inn[0] > E.u.Z - 0.3 and inn[0] > 0:
        raise Avvis("innløsning etter oppgang")
    if tidlig and not inn[1] > E.d.Z + 0.6 or not tidlig and not (0 < inn[1] < E.d.Z - 0.6):
        raise Avvis("innløsningen passer ikke planen")
    if tidlig and A.Z - E.Z < 0.2:
        raise Avvis("retten er for lite verdt")
    tol = _slingring([E], [A], felt=(2,))
    samme, halv = _gale(E, tol)
    _gale(A, tol)
    sv = [T_("Value today, European put", E.Z, v, abs=tol), T_("Value today, American put", A.Z, v, abs=tol)]
    n_u, n_d, n_0 = _nodetekst(E.u, "Value", 0, 0), _nodetekst(E.d, "Value", 0, 0), _nodetekst(E.o, "Value", 0, 0)
    n_a = _nodetekst(A.o, "Value", 0, 0)
    pst_ = _x(p * 100)
    regeltekst = (f"{pst_}% of the {maalnavn} stock price so far" if p != 1 else f"the {maalnavn} stock price so far")
    begge = _L(T, Z, rente, k1=inn)
    feilK = p * _maal(regel, T.stier[3]) - T.Sd                  # innløsning i år 1 med innløsningskursen fra år 2
    feilA = _L(T, Z, rente, inn=(0, max(feilK, 0.0))) if abs(feilK - inn[1]) > 1e-9 else None
    alltid = _N(T.S0, T.Su, T.Sd, inn[0], inn[1], rente).Z
    fe = [Felle(A.Z, "This is the American put. The European put can only be exercised in year 2.", 0) if tidlig else None,
          Felle(E.Z * (1 + rente), "You discounted one year only. The payoff comes in year 2.", 0),
          Felle(samme, SAMME_PI, 0), Felle(halv, HALV_PI, 0),
          Felle(E.Z, "This is the European put. Check in each node in year 1 if it is better to exercise.", 1) if tidlig else None,
          Felle(begge.Z, "You added the exercise value to the value of waiting. You can only do one of the two, so take the larger one.", 1),
          Felle(alltid, "You always exercised in year 1. Compare with the value of waiting in each node.", 1),
          Felle(feilA.Z, "In year 1 the strike price only uses the prices in years 0 and 1.", 1) if feilA else None]
    fe = [f for f in fe if f is None or abs(f.verdi - sv[f.i].verdi) > 1e-9]
    kol = ["Path", maalnavn.capitalize(), "Strike", "Put"]
    rad = [[_vei(sti), _x(k / p), _x(k), f"<b>{_x(z)}</b>"] for sti, k, z in zip(T.stier, K2, Z)]
    regn1 = lambda a, b: f"the highest of {_x(a)} and {_x(b)} is {_x(max(a, b))}" if regel == "maks" else f"({_x(a)} + {_x(b)})/2 = {_x((a + b) / 2)}"
    k1tekst = lambda a, b, k: regn1(a, b) + (f", so the strike price is {pst_}% of that: {_x(k)}" if p != 1 else ". That is the strike price")
    opp = (f"Up node: {k1tekst(T.S0, T.Su, K1[0])}. " + (f"The stock costs {_x(T.Su)}, so exercising gives {_x(inn[0])}. Waiting is worth {_z(E.u.Z)}. Wait." if inn[0] > 0 else
                                                          f"The stock costs {_x(T.Su)}, more than the strike price, so exercising gives nothing. Wait."))
    ned = (f"Down node: {k1tekst(T.S0, T.Sd, K1[1])}. Exercising gives {_x(K1[1])} − {_x(T.Sd)} = {_x(inn[1])}. Waiting is worth {_z(E.d.Z)}. "
           + ("<b>Exercise.</b>" if tidlig else "<b>Wait.</b>"))
    vent = "If the stock falls more, you gain more. If it rises, you lose at most what you have now. That chance is worth more than getting the money one year earlier"
    hvorfor = {(True, "maks"): "The put is far in the money, so there is little more to gain by waiting, while exercising gives you the money one year earlier",
               (True, "snitt"): "Exercising gives you the money one year earlier. If you wait and the stock falls more, the average falls too, which lowers your strike price"}.get((tidlig, regel), vent)
    kort = (f"<p><b>European: {_b(E.Z, v)}. American: {_b(A.Z, v)}.</b> " +
            (f"Exercise after a down move: {_x(K1[1])} − {_x(T.Sd)} = {_x(inn[1])} now is more than the {_z(E.d.Z)} from waiting. Wait after an up move. {hvorfor}.</p>" if tidlig else
             f"Never exercise early. After a down move you would get {_x(K1[1])} − {_x(T.Sd)} = {_x(inn[1])}, but waiting is worth {_z(E.d.Z)}. After an up move you would get {_x(inn[0]) if inn[0] else 'nothing'}. {hvorfor}.</p>"))
    d = blandet_del(
        "d", poeng=7, tall_poeng=4,
        q=(f"<p>Now look at one put on its own. The strike price is {regeltekst}, with today's price included. So in year 1 it uses the prices in years 0 and 1. In year 2 it uses all three.</p>"
           f"<p>What is this put worth today if it is European (you can exercise in year 2 only)? What is it worth today if it is American (you can exercise in year 1 or in year 2)?</p>"
           f"<p>Do you exercise the American put in year 1? Answer for both nodes and explain why.</p>"),
        gitt=f"<p>The stock price moves as in the tree from (b).</p>{tre_q}", svar=sv,
        tekst_ledd="Do you exercise the American put in year 1? Answer for both nodes and explain why.",
        kort=kort,
        losning=(f"<p>Price the European put first. That gives the value of waiting in each node. Then compare it with what you get if you exercise.</p>"
                 f"<p><b>Step 1: payoffs in year 2.</b> The first column shows the stock price in years 1 and 2. The price in year 0 is {_x(T.S0)}.</p>{_tab(kol, rad)}"
                 f"<p><b>Step 2: the value of waiting.</b></p><p>Up node ({_x(T.Su)}). {n_u}</p><p>Down node ({_x(T.Sd)}). {n_d}</p>"
                 f"<p><b>Step 3: the European put today.</b> {n_0}</p>"
                 f"<p><b>Step 4: exercise in year 1?</b></p><p>{opp}</p><p>{ned}</p>"
                 + (f"<p><b>Step 5: the American put today.</b> Use {_x(inn[1])} in the down node. {n_a}</p>" if tidlig else
                    f"<p><b>Step 5: the American put today.</b> You wait in both nodes, so the American put is worth the same as the European one: <b>{_z(A.Z)}</b>.</p>")
                 + f"<p><b>Why?</b> {hvorfor}.</p>"
                 f"<p><b>Typical mistake:</b> using the strike price from year 2 in year 1, or adding the two values. In each node you either exercise or wait.</p>"
                 f"<p><b>Remember:</b> the value in a node is the larger of exercising now and waiting.</p>"),
        kriterier=[(f"Down move: exercise, because {_x(inn[1])} now is more than the {_z(E.d.Z)} that waiting is worth (1 p)" if tidlig else
                    f"Down move: wait, because waiting is worth {_z(E.d.Z)} and exercising only gives {_x(inn[1])} (1 p)"),
                   (f"Up move: wait, because the stock price is above the strike price in year 1 (1 p)" if inn[0] == 0 else
                    f"Up move: wait, because waiting is worth {_z(E.u.Z)} and exercising only gives {_x(inn[0])} (1 p)"),
                   ("Explains why early exercise pays: you get the money one year earlier, while waiting gives little more"
                    + (" (the strike price falls with the average) (1 p)" if regel == "snitt" else " (the put is far in the money) (1 p)") if tidlig else
                    "Explains why waiting pays: the put can gain more if the stock falls further, while the loss is limited if it rises (1 p)")],
        feller=_rydd(sv, fe))
    return d, E, A, dict(K1=K1, K2=K2, inn=inn, tidlig=tidlig)


def _vinkel2(vinkel, z):
    """Del (e) i ov-tre2: 3 poeng med forklaring og ingen regning."""
    st, T, v, navn, rente, regel, pp, L = z["st"], z["T"], z["v"], z["navn"], z["rente"], z["regel"], z["pp"], z["L"]
    E, A, info = z["E"], z["A"], z["info"]
    if vinkel == "regel":
        fast = pp / 100 * T.S0
        return tekst_del(
            "e", poeng=3, setninger="Answer in at most four sentences.", selvstendig=True,
            q=(f"<p>Compare two European puts on {navn} with the same maturity. One has a strike price of {pp}% of the highest stock price in years 0, 1 and 2. The other has a fixed strike price of {pp}% of today's stock price. "
               f"Which one is worth more today? What would the answer be for two calls with the same strike rules? Explain intuitively, without calculations.</p>"),
            kort=(f"<p>The put that follows the highest price is worth more. The highest price is never below today's price, so its strike price is at least as high and sometimes higher. A put pays more with a higher strike price. "
                  f"For calls it is the other way round: a higher strike price means a lower payoff, so the call with the fixed strike price is worth more.</p>"),
            losning=(f"<p><b>Compare the strike prices.</b> Today's price is one of the prices in the highest price. So the highest price can never be lower than today's price. The rule gives a strike price of {_x(fast)} or more, never less.</p>"
                     f"<p><b>Put.</b> The put pays the strike price minus the stock price. A higher strike price is never bad and sometimes good. That is worth paying for.</p>"
                     f"<p><b>Call.</b> The call pays the stock price minus the strike price. The rule moves the strike price up when the stock goes up, which takes away a part of your gain.</p>"
                     f"<p><b>Typical mistake:</b> saying that more flexibility must be good for the holder. The holder has no choice here. The rule moves the strike price automatically.</p>"
                     f"<p><b>Remember:</b> compare the payoffs path by path. Never worse and sometimes better means a higher price.</p>"),
            kriterier=["Says that the put with the highest-price rule is worth more (1 p)",
                       "Explains why: the highest price is never below today's price, so the strike price is at least as high on every path (1 p)",
                       "Says that it is the opposite for calls, because a higher strike price lowers the payoff of a call (1 p)"])
    if vinkel == "fast":
        K0 = T.S0
        Zf = [abs(s - K0) for s in T.slutt]
        F = _L(T, Zf, rente)
        ulik = [a - b for a, b in zip(Zf, L.Zs)]
        if F.Z - L.Z < 1.5 or max(abs(ulik[1]), abs(ulik[2])) >= min(ulik[0], ulik[3]):
            raise Avvis("gjennomsnittet gjør ikke porteføljen klart billigere")
        return tekst_del(
            "e", poeng=3, setninger="Answer in at most four sentences.",
            q=(f"<p>Suppose that both options in the portfolio from (c) had a fixed strike price of {_k(K0, v)}, today's stock price. The portfolio would then cost {_b(F.Z, v)} today. Why is it cheaper with the average strike price? Explain intuitively, without calculations.</p>"),
            gitt=f"<p>From (c): the portfolio is {z['kontrakt_kort']}. It is worth {_b(L.Z, v)} today.</p>",
            kort=(f"<p>The portfolio is a straddle, which pays the distance between the final stock price and the strike price. The average moves in the same direction as the stock, so your strike price follows the stock when it rises or falls a lot. "
                  f"The distance at maturity becomes smaller than with a fixed strike price. A smaller payoff is worth less today.</p>"),
            losning=(f"<p><b>What does a straddle pay?</b> It pays the distance between the final price and the strike price. The larger the distance, the better.</p>"
                     f"<p><b>What does the average do?</b> After two rises the final price is {_x(T.Suu)}. The fixed strike price is still {_x(K0)}, but the average has risen to {_x(sum(T.stier[0]) / 3)}. The distance falls from {_x(T.Suu - K0)} to {_x(T.Suu - sum(T.stier[0]) / 3)}. "
                     f"After two falls the final price is {_x(T.Sdd)} and the average is {_x(sum(T.stier[3]) / 3)}, so the distance falls from {_x(K0 - T.Sdd)} to {_x(sum(T.stier[3]) / 3 - T.Sdd)}.</p>"
                     f"<p><b>What about the two paths in the middle?</b> There the stock ends at {_x(T.Sud)}. The fixed straddle pays {_x(abs(T.Sud - K0))} on both, while yours pays {_x(abs(T.Sud - sum(T.stier[1]) / 3))} and {_x(abs(T.Sud - sum(T.stier[2]) / 3))}. These differences are smaller, so the large moves decide.</p>"
                     f"<p><b>Remember:</b> a strike price that follows the stock takes away a part of the payoff. That makes the option cheaper.</p>"),
            kriterier=["Says that a straddle pays the distance between the final stock price and the strike price (1 p)",
                       "Says that the average moves in the same direction as the stock, so the strike price follows the stock when the moves are large (1 p)",
                       "Concludes that the distance (the payoff) is smaller after large moves, so the option is worth less today (1 p)"])
    if vinkel == "amerikansk":
        lik = abs(A.Z - E.Z) < 1e-9
        return tekst_del(
            "e", poeng=3, setninger="Answer in at most four sentences.",
            q=("<p>Why can an American option never be worth less than a European option with the same terms? When are the two worth exactly the same? "
               "Use your answer in (d) as an example.</p>"),
            gitt=(f"<p>From (d): the European put is worth {_b(E.Z, v)} and the American put is worth {_b(A.Z, v)} today. " +
                  (f"After a down move you exercise and get {_x(info['inn'][1])}, while waiting is worth {_z(E.d.Z)}.</p>" if not lik else
                   f"After a down move exercising gives {_x(info['inn'][1])}, while waiting is worth {_z(E.d.Z)}.</p>")),
            kort=(f"<p>The owner of the American option can wait until maturity and get the same as the owner of the European one. The right to exercise early comes on top and she uses it only when it pays. "
                  + (f"So the two are worth the same only when early exercise never pays. In (d) it pays after a down move ({_x(info['inn'][1])} against {_z(E.d.Z)}), so the American put costs more.</p>" if not lik else
                     f"So the two are worth the same when early exercise never pays. That is the case in (d): waiting is always worth more, so both puts cost {_b(E.Z, v)}.</p>")),
            losning=(f"<p><b>Copy the European option.</b> Buy the American option and promise yourself never to exercise early. Then you get exactly the same as with the European one. So the American one cannot be worth less.</p>"
                     f"<p><b>When does the extra right have a value?</b> When there is at least one node where exercising gives more than waiting. " +
                     (f"In (d) that is after a down move: {_x(info['inn'][1])} against {_z(E.d.Z)}. The difference makes the American put worth {_b(A.Z - E.Z, v)} more today.</p>" if not lik else
                      f"In (d) there is no such node. After a down move you would get {_x(info['inn'][1])}, but waiting is worth {_z(E.d.Z)}.</p>")
                     + f"<p><b>Another example.</b> An American call with a fixed strike price on a stock without dividends is never exercised early. It costs the same as the European one.</p>"
                     f"<p><b>Remember:</b> more rights for the owner can never lower the price.</p>"),
            kriterier=["Says that the owner of the American option can always wait until maturity and get the same as with the European one (1 p)",
                       "Says that the extra right to exercise early can only add value, because you use it only when it pays (1 p)",
                       (f"Says that they are worth the same only when early exercise never pays and uses (d): it pays after a down move, so the American put costs more (1 p)" if not lik else
                        "Says that they are worth the same when early exercise never pays and uses (d): waiting is worth more in both nodes (1 p)")])
    # call: en vanlig amerikansk call mot en put
    K0 = T.S0
    return tekst_del(
        "e", poeng=3, setninger="Answer in at most four sentences.", selvstendig=True,
        q=(f"<p>Now take a plain American call on {navn} with a fixed strike price of {_k(K0, v)}. The stock has gone up to {_x(T.Su)} in year 1. Should you exercise the call then? "
           f"Would you give the same answer for an American put after a large fall in the stock price? Explain both answers intuitively.</p>"),
        kort=(f"<p>No, because if you wait, you pay the strike price of {_k(K0, v)} one year later and earn interest on the money. You also keep the protection if the stock falls below {_x(K0)}. If you want out, sell the call instead. "
              f"For a put the answer can be yes: exercising early means that you receive the strike price earlier.</p>"),
        losning=(f"<p><b>What do you get by exercising?</b> {_x(T.Su)} − {_x(K0)} = {_x(T.Su - K0)} today.</p>"
                 f"<p><b>What do you give up?</b> Two things. First, the interest: you pay {_x(K0)} now instead of in one year. {_x(K0)}/{_x(1 + rente, 4)} = {_x(K0 / (1 + rente))} today is enough to pay {_x(K0)} in one year, so you lose about {_x(K0 - K0 / (1 + rente), 1)}. "
                 f"Second, the protection: if the stock ends below {_x(K0)}, you would rather not own it.</p>"
                 f"<p><b>The stock pays no dividends,</b> so there is nothing to gain by owning it earlier. The call is worth at least {_x(T.Su)} − {_x(K0 / (1 + rente))} = {_x(T.Su - K0 / (1 + rente))}, more than {_x(T.Su - K0)}.</p>"
                 f"<p><b>The put.</b> When you exercise a put, you receive the strike price. Earlier is better. If the stock has fallen a lot, this can be worth more than waiting.</p>"
                 f"<p><b>Remember:</b> a call pays the strike price and wants to wait. A put receives it and may want it now.</p>"),
        kriterier=["Says that you should not exercise the call early (wait or sell it instead) (1 p)",
                   "Explains why: you pay the strike price later and keep the protection if the stock falls (there are no dividends to gain) (1 p)",
                   "Explains the put: you receive the strike price, so getting it earlier can be worth more than waiting (1 p)"])


# =====================================================================================
#   ov-opsjon1
# =====================================================================================
# hva som mangler på skjermen, løpetiden, om renten er gitt som rente (r) eller som en nullkupongobligasjon (z),
# det som er feil priset i (b), retningen (+1 = kjøp aksjen), vinkelen i (c), den brutte grensen i (d),
# opsjonen i (e), vinkelen i (f), valuta
_OPS = [
    ("put", 1, "r", "call", 1, "sikker", "kallgrense", "put", "paritet", "$"),
    ("call", .5, "z", "syn", -1, "venn", "ordenP", "call", "put", "NOK"),
    ("aksje", 1, "z", "put", 1, "marked", "amerikansk", "put", "venn", "$"),
    ("put", 2, "z", "call", -1, "bare", "putgrense", "call", "call", "NOK"),
    ("obl", 1, "z", "syn", 1, "sikker", "ordenC", "call", "venn", "$"),
    ("call", 2, "r", "put", -1, "venn", "kallgrense", "put", "put", "NOK"),
    ("put", .25, "r", "syn", 1, "marked", "putgrense", "call", "paritet", "$"),
    ("call", 1, "r", "call", 1, "bare", "amerikansk", "call", "call", "NOK"),
    ("aksje", 2, "z", "syn", -1, "sikker", "kallgrense", "put", "call", "$"),
    ("put", .5, "r", "put", 1, "venn", "ordenC", "put", "put", "NOK"),
    ("obl", .5, "z", "call", -1, "marked", "ordenP", "put", "venn", "$"),
    ("call", .25, "r", "put", -1, "bare", "putgrense", "call", "paritet", "NOK"),
]
_TID = {.25: "three months", .5: "six months", 1: "one year", 2: "two years"}


@oppgave("ov-opsjon1", tema="opsjon", tittel="Put-call parity: a missing price, arbitrage and price limits",
         antall=12, sjanger="paritet", kilde="Spring 2025 Q2, Spring 2024 Q4, Spring 2023 Q6, Fall 2024 Q5")
def _(r):
    i = _NR.get("ov-opsjon1", 0)
    return _levert("ov-opsjon1", _trekk(r, lambda q: _opsjon(q, AKSJER[(i + 4) % len(AKSJER)], *_plan("ov-opsjon1", _OPS))))


def _phi(x):
    return .5 * (1 + erf(x / 2 ** .5))


def _bs(S, pvK, sT):
    """Call etter Black-Scholes med σ√T = sT. Brukes bare for å få priser som kunne stått på en skjerm."""
    d1 = log(S / pvK) / sT + sT / 2
    return S * _phi(d1) - pvK * _phi(d1 - sT)


def _f(x):
    """Beløp med fortegn til kontantstrømtabellen: «+4.55», «−100», «0»."""
    return "0" if abs(x) < 1e-9 else ("+" if x > 0 else "−") + (_z(abs(x)) if abs(x * 100 - round(x * 100)) > 1e-7 or abs(x - round(x)) < 1e-9 else tall(abs(x), 2))


def _null(ben, lan, topp, krav="null"):
    """Kontroll: posisjonene ben og en sikker betaling lan ved forfall, for hver sluttkurs fra 0 til topp."""
    verdier = [_sum(ben, x / 4) + lan for x in range(0, int(topp * 4) + 1)]
    if krav == "null" and max(abs(x) for x in verdier) > 1e-9 or min(verdier) < -1e-9:
        raise ValueError("posisjonen er ikke sikret ved forfall")
    return max(verdier)


class _M:
    """Markedet: kurs, renten i den formen den er gitt og nåverdien av innløsningskursene."""

    def __init__(self, S, t, form, rente, v):
        self.S, self.t, self.form, self.v = S, t, form, v
        self.rente = rente
        self.Z = rund(100 / (1 + rente) ** t, 1) if form == "z" else 100 / (1 + rente) ** t

    def pv(self, K):
        return K * self.Z / 100

    def enkel(self, K):
        """Nåverdien med enkel rente (feil), eller None når den er lik eller renten er gitt som en obligasjonspris."""
        return K / (1 + self.rente * self.t) if self.form == "r" and self.t != 1 else None

    def enkelt(self):
        opp = f"1 + r to the power {_x(self.t, 2)}"
        if self.t < 1 and abs(self.faktor3() - 1 - self.rente * self.t) < 1e-9:      # avrundet faktor gir samme tall
            return f"You used simple interest or rounded {self.potens()} to {_x(self.faktor3())} too early. With annual compounding you raise {opp} and keep more decimals."
        return f"You used simple interest. With annual compounding you raise {opp}."

    def faktor3(self):
        return rund((1 + self.rente) ** self.t, 3)

    def potens(self):
        return f"{_x(1 + self.rente, 4)}<sup>{_x(self.t, 2)}</sup>"

    def grov(self, K):
        """Nåverdien når rentefaktoren er rundet til tre desimaler, eller None når det ikke er noe å runde eller det gir enkel rente."""
        if self.form != "r" or self.t >= 1 or abs(self.faktor3() - 1 - self.rente * self.t) < 1e-9:
            return None
        return K / self.faktor3()

    def grovt(self):
        return f"You rounded {self.potens()} to {_x(self.faktor3())} too early. Keep more decimals until the end."

    def pvt(self, K):
        """«105/1.04² = 97.078» eller «105 × 0.962 = 101.010»."""
        if self.form == "z":
            return f"{_x(K)} × {_x(self.Z / 100, 3)} = {_z(self.pv(K))}"
        opp = "" if self.t == 1 else f"<sup>{_x(self.t, 2)}</sup>"
        return f"{_x(K)}/{_x(1 + self.rente, 4)}{opp} = {_z(self.pv(K))}"


def _opsjon(r, navn, mangler, t, form, feil, ret, vc, grense, typ, vf, v):
    u = r.choice([2, 5, 5] if v == "$" else [5, 10, 10])
    k1 = r.choice({2: range(40, 66, 2), 5: range(80, 151, 5), 10: range(160, 321, 10)}[u])
    S = k1 + r.choice({2: [-1.5, -1, -.5, .5, 1, 1.5], 5: [-4, -3, -2, -1, 1, 2, 3, 4], 10: [-7, -5, -4, -3, 3, 4, 5, 7]}[u])
    m = _M(S, t, form, r.choice([.025, .03, .035, .04, .045, .05, .055]) if form == "z" else r.choice(RENTER), v)
    if form == "r" and t < 1 and m.rente < .04:
        raise Avvis("enkel rente gir nesten samme svar")
    pv, sT = m.pv, r.choice([.25, .3, .35, .4]) * t ** .5
    KK = [k1 - 3 * u, k1, k1 + 3 * u]
    c = r.choice([0, 2])                                       # raden som er feil priset, ytterst
    a, bb = r.sample([i for i in range(3) if i != c], 2)       # raden i (a) og den andre
    KA, KB, KC = KK[a], KK[bb], KK[c]
    C, P = {}, {}
    vis = {}                                                   # det som står på skjermen
    for K in (KA, KB, KC):
        rett = _bs(S, pv(K), sT)
        kall = {KA: mangler != "call", KB: typ == "put", KC: feil != "call"}[K]
        if kall:
            C[K] = rund(rett, 2)
            P[K] = C[K] - S + pv(K)
        else:
            P[K] = rund(rett - S + pv(K), 2)
            C[K] = P[K] + S - pv(K)
        vis[K] = [C[K] if kall else None, None if kall else P[K]]
    if mangler in ("aksje", "obl"):
        if abs(pv(KA) * 100 - round(pv(KA) * 100)) > 1e-7:
            raise Avvis("nåverdien har for mange desimaler")
        vis[KA] = [C[KA], P[KA]]
    # ---------- raden som er feil priset
    skift = rund(S * r.uniform(.008, .022), 2)
    if feil == "put" or feil == "syn" and vis[KC][1] is None:
        qC, qP = vis[KC][0], rund(P[KC] - ret * skift, 2)
        if qC is None:
            qC = rund(C[KC], 2)
    else:
        qC, qP = rund(C[KC] + ret * skift, 2), vis[KC][1]
    vis[KC] = [qC, qP]
    syn = qC - qP + pv(KC)
    gev = ret * (syn - S)
    lave, hoye = sorted(KK), None
    if gev < .45 or min(x for w in vis.values() for x in w if x is not None) < 1 or abs(gev * 100 - round(gev * 100, 0)) < 1e-7 and form == "r":
        raise Avvis("prisene er for små")
    alleC = [qC if K == KC else C[K] for K in KK]
    alleP = [qP if K == KC else P[K] for K in KK]
    if not (alleC[0] > alleC[1] > alleC[2] and alleP[0] < alleP[1] < alleP[2]):
        raise Avvis("rekkefølgen er brutt")
    if any(x <= max(S - pv(K), 0) + .1 for x, K in zip(alleC, KK)) or any(x <= max(pv(K) - S, 0) + .1 for x, K in zip(alleP, KK)):
        raise Avvis("en enkel grense er brutt i tabellen")
    tid, S_, ka, kb, kc = _TID[t], _k(S, v), _k(KA, v), _k(KB, v), _k(KC, v)
    tol = .012

    # ================= casen
    sp = lambda x: "?" if x is None else tall(x, 2)
    case = (f"<p>{navn} {'pays' if mangler == 'aksje' else f'trades at {S_} today and pays'} no dividends. The table shows today's prices in {'dollars' if v == '$' else 'NOK'} of European options on one share. They all mature in {tid}. "
            f"A question mark means that the price is not on your screen.{' Neither is the stock price.' if mangler == 'aksje' else ''}</p>"
            + _tab(["Strike price", "Call", "Put"], [[_x(K), sp(vis[K][0]), sp(vis[K][1])] for K in KK])
            + (f"<p>The risk-free rate is {_q(m.rente)} a year with annual compounding. " if form == "r" else
               f"<p>A zero-coupon bond with a face value of {_k(100, v)} that matures on the same day costs {_b(m.Z, v, 2)} today. " if mangler != "obl" else
               f"<p>There is also a zero-coupon bond with a face value of {_k(100, v)} that matures on the same day. Its price is not on your screen. ")
            + f"You can buy and sell everything at these prices, also short. You can borrow and lend at the risk-free rate and there are no trading costs. {ST} is the stock price at maturity.</p><p>Give answers with three decimals. Do not round much in the intermediate steps.</p>")
    gitt_a = {"aksje": f"<p>From (a): the stock price is {S_} today.</p>",
              "obl": f"<p>From (a): a zero-coupon bond with a face value of {_k(100, v)} that matures on the same day as the options costs {_b(m.Z, v, 2)} today.</p>"}.get(mangler)
    fri = dict(gitt=gitt_a, selvstendig=gitt_a is None)

    # ================= (a) prisen som mangler
    cA, pA = C[KA], P[KA]
    n2 = lambda x: tall(x, 2) if abs(x * 100 - round(x * 100)) < 1e-7 and abs(x - round(x)) > 1e-9 else _z(x)
    feil_t = {.25: 1, .5: 1, 1: None, 2: 1}[t]
    galt = KA / (1 + m.rente) ** feil_t if feil_t and form == "r" else None      # nåverdien med feil antall år
    enk, grov = m.enkel(KA), m.grov(KA)
    q_a, navn_a, svar_a, enh, steg, sjekk, bom, fe = {
        "put": lambda: (f"<p>What must the put with a strike price of {ka} cost if there is no arbitrage?</p>", "Price of the put", pA,
                        v, f"Put = call − share + present value of the strike price = {n2(cA)} − {_x(S)} + {_z(pv(KA))} = <b>{_z(pA)}</b>",
                        f"{n2(cA)} − {_z(pA)} + {_z(pv(KA))} = {_x(S)}, which is the stock price",
                        f"using {_x(KA)} instead of its present value. Then the put costs {_z(cA - S + KA)}, which is too much",
                        [Felle(cA - S + KA, "You did not discount the strike price. It is paid at maturity, so use its present value."),
                         Felle(cA + S - pv(KA), "The signs are wrong. Put = call − share + present value of the strike price."),
                         Felle(cA - S + m.Z, f"You used the bond that pays 100. The strike price is {_x(KA)}, so scale the bond.") if form == "z" else None,
                         Felle(cA - S + galt, f"You discounted for one year. The options mature in {tid}.") if galt else None,
                         Felle(cA - S + enk, m.enkelt()) if enk else None,
                         Felle(cA - S + grov, m.grovt()) if grov else None]),
        "call": lambda: (f"<p>What must the call with a strike price of {ka} cost if there is no arbitrage?</p>", "Price of the call", cA,
                         v, f"Call = share + put − present value of the strike price = {_x(S)} + {n2(pA)} − {_z(pv(KA))} = <b>{_z(cA)}</b>",
                         f"{_z(cA)} − {n2(pA)} + {_z(pv(KA))} = {_x(S)}, which is the stock price",
                         f"using {_x(KA)} instead of its present value. Then the call costs {_z(S + pA - KA)}, which is too little",
                         [Felle(S + pA - KA, "You did not discount the strike price. It is paid at maturity, so use its present value."),
                          Felle(pA - S + pv(KA), "The signs are wrong. Call = share + put − present value of the strike price."),
                          Felle(S + pA - m.Z, f"You used the bond that pays 100. The strike price is {_x(KA)}, so scale the bond.") if form == "z" else None,
                          Felle(S + pA - galt, f"You discounted for one year. The options mature in {tid}.") if galt else None,
                          Felle(S + pA - enk, m.enkelt()) if enk else None,
                          Felle(S + pA - grov, m.grovt()) if grov else None]),
        "aksje": lambda: (f"<p>What must the stock price be today if there is no arbitrage? Use the options with a strike price of {ka}.</p>", "Stock price today", S,
                          v, f"Share = call − put + present value of the strike price = {n2(cA)} − {n2(pA)} + {n2(pv(KA))} = <b>{n2(S)}</b>",
                          f"the share and the put cost {_x(S)} + {n2(pA)} = {n2(S + pA)}. The call and the bond cost {n2(cA)} + {n2(pv(KA))} = {n2(cA + pv(KA))}. The two are equal",
                          f"using {_x(KA)} instead of its present value. Then the stock price is {n2(cA - pA + KA)}, which is too much",
                          [Felle(cA - pA + KA, "You did not discount the strike price. It is paid at maturity, so use its present value."),
                           Felle(pA - cA + pv(KA), "You swapped the call and the put. Share = call − put + present value of the strike price."),
                           Felle(cA - pA + m.Z, f"You used the bond that pays 100. The strike price is {_x(KA)}, so scale the bond.")]),
        "obl": lambda: (f"<p>What must the zero-coupon bond cost today if there is no arbitrage? Use the options with a strike price of {ka}.</p>", "Price of the bond", m.Z,
                        v, f"A bond that pays {_x(KA)} costs share − call + put = {_x(S)} − {n2(cA)} + {n2(pA)} = {n2(pv(KA))}. A bond that pays 100 costs {n2(pv(KA))} × 100/{_x(KA)} = <b>{n2(m.Z)}</b>",
                        f"{n2(cA)} − {n2(pA)} + {_x(KA)} × {_x(m.Z / 100, 3)} = {_x(S)}, which is the stock price",
                        f"stopping at {n2(pv(KA))}. That is the price of a bond that pays {_x(KA)}, not 100",
                        [Felle(pv(KA), f"This is the price of a bond that pays {_x(KA)}. The face value is 100, so scale it."),
                         Felle((S + cA - pA) * 100 / KA, "You swapped the call and the put. The bond costs share − call + put."),
                         Felle((S - cA) * 100 / KA, "You left out the put. The bond costs share − call + put.")]),
    }[mangler]()
    sv_a = [T_(navn_a, svar_a, enh, abs=tol)]
    if form == "r" or mangler in ("put", "call"):
        _stem(rund(cA, 3) - S + rund(pv(KA), 3), pA)
    fast = v == "$"
    del_a = tall_del(
        "a", poeng=3, q=q_a, svar=sv_a,
        kort=(f"<p><b>{_b(svar_a, v, 2 if mangler in ('aksje', 'obl') else 3)}.</b> A call, a sold put and a bond that pays {_x(KA)} give you one share at maturity, so they cost the same as the share. "
              + {"put": f"Put = {n2(cA)} − {_x(S)} + {_z(pv(KA))} = {_z(pA)}.", "call": f"Call = {_x(S)} + {n2(pA)} − {_z(pv(KA))} = {_z(cA)}.",
                 "aksje": f"Share = {n2(cA)} − {n2(pA)} + {n2(pv(KA))} = {n2(S)}.",
                 "obl": f"The bond that pays {_x(KA)} costs {_x(S)} − {n2(cA)} + {n2(pA)} = {n2(pv(KA))}. Multiply by 100/{_x(KA)}."}[mangler] + "</p>"),
        losning=(f"<p>Put-call parity gives the answer. Buy a call, sell a put with the same strike price and buy a bond that pays the strike price. At maturity you use the {_x(KA)} from the bond to buy the share, either because you want to (call) or because you have to (put). "
                 f"So you always end up with one share. The package must cost the same as the share today.</p>"
                 + ("" if mangler == "obl" else f"<p><b>Step 1: the present value of the strike price.</b> {m.pvt(KA)}.</p>")
                 + f"<p><b>{'Step 1: solve for the bond' if mangler == 'obl' else 'Step 2: solve for the missing price'}.</b> {steg}.</p>"
                 f"<p><b>Check.</b> {sjekk[0].upper() + sjekk[1:]}.</p>"
                 f"<p><b>Typical mistake:</b> {bom}.</p>"
                 f"<p><b>Remember:</b> share = call − put + present value of the strike price. It needs the same strike price, the same maturity, European options and no dividends.</p>"),
        feller=_rydd(sv_a, fe, pos=True))

    # ================= (b) arbitrasje
    fairC, fairP = qP + S - pv(KC), qC - S + pv(KC)
    dyr = ret > 0 if feil == "call" else ret < 0                    # er det feilprisede for dyrt?
    pvC = pv(KC)
    _stem(ret * (rund(qC - qP + rund(pvC, 3), 3) - S), gev)
    if feil == "syn":
        fair, navn_b = syn, "Price of the synthetic share"
        q1 = f"What does a synthetic share cost if you build it from the two options with a strike price of {kc} and a bond?"
        regn = f"Synthetic share = call − put + present value of the strike price = {n2(qC)} − {n2(qP)} + {_z(pvC)} = {_z(syn)}"
        dom = f"The real share costs {_x(S)}, so it is too {'expensive' if dyr else 'cheap'} by {_z(gev)}"
        fe1 = [Felle(qC - qP + KC, "You did not discount the strike price.", 0), Felle(qP - qC + pvC, "You swapped the call and the put.", 0),
               Felle(abs(qC - qP + KC - S), "You did not discount the strike price. Use its present value.", 1),
               Felle(abs(qP - qC + pvC - S), "You swapped the call and the put.", 1)]
    elif feil == "call":
        fair, navn_b = fairC, "Fair price of the call"
        q1 = f"Look at the options with a strike price of {kc}. What should the call cost, given the price of the put?"
        regn = f"Call = share + put − present value of the strike price = {_x(S)} + {n2(qP)} − {_z(pvC)} = {_z(fairC)}"
        dom = f"It trades at {n2(qC)}, so it is too {'expensive' if dyr else 'cheap'} by {_z(gev)}"
        fe1 = [Felle(qP + S - KC, "You did not discount the strike price.", 0), Felle(qP - S + pvC, "The signs are wrong. Call = share + put − present value of the strike price.", 0),
               Felle(abs(qP + S - KC - qC), "You did not discount the strike price. Use its present value.", 1)]
    else:
        fair, navn_b = fairP, "Fair price of the put"
        q1 = f"Look at the options with a strike price of {kc}. What should the put cost, given the price of the call?"
        regn = f"Put = call − share + present value of the strike price = {n2(qC)} − {_x(S)} + {_z(pvC)} = {_z(fairP)}"
        dom = f"It trades at {n2(qP)}, so it is too {'expensive' if dyr else 'cheap'} by {_z(gev)}"
        fe1 = [Felle(qC - S + KC, "You did not discount the strike price.", 0), Felle(qC + S - pvC, "The signs are wrong. Put = call − share + present value of the strike price.", 0),
               Felle(abs(qC - S + KC - qP), "You did not discount the strike price. Use its present value.", 1)]
    fe1 += [Felle({"syn": S, "call": qC, "put": qP}[feil], "This is the price in the market. Use put-call parity to find what it should be.", 0)]
    if form == "z":
        fe1.append(Felle({"syn": qC - qP + m.Z, "call": qP + S - m.Z, "put": qC - S + m.Z}[feil], f"You used the bond that pays 100. The strike price is {_x(KC)}, so scale the bond.", 0))
    if form == "r" and feil_t:
        g = KC / (1 + m.rente) ** feil_t
        fe1.append(Felle({"syn": qC - qP + g, "call": qP + S - g, "put": qC - S + g}[feil], f"You discounted for one year. The options mature in {tid}.", 0))
    for g, tekst in ((m.enkel(KC), m.enkelt()), (m.grov(KC), m.grovt())):
        if g:
            fe1.append(Felle({"syn": qC - qP + g, "call": qP + S - g, "put": qC - S + g}[feil], tekst, 0))
    ben = [(ret, "S", None), (ret, "P", KC), (-ret, "C", KC)]
    _null(ben, -ret * KC, 3 * S)
    _lik(-ret * (S + qP - qC - pvC), gev)
    sv_b = [T_(navn_b, fair, v, abs=tol), T_("Arbitrage profit today", gev, v, abs=tol)]
    obl_n = f" ({_x(KC / 100)} zero-coupon bonds)" if form == "z" else ""
    ks = _x(KC)
    if ret > 0:
        handler = f"buy the share and the put, sell the call and borrow {_z(pvC)}"
        rader = [["Buy share", _f(-S), ST, ST], ["Buy put", _f(-qP), f"{ks} − {ST}", "0"], ["Sell call", _f(qC), "0", f"−({ST} − {ks})"], ["Borrow", _f(pvC), f"−{ks}", f"−{ks}"]]
        under, over = f"{ST} + ({ks} − {ST}) − {ks} = 0", f"{ST} − ({ST} − {ks}) − {ks} = 0"
        krit_b = ["Buys the put and sells the call (1 p)", f"Buys the share and borrows the present value of the strike price, {_z(pvC)} (or sells bonds with a face value of {ks}) (1 p)"]
        lanetekst = f"Borrow the present value of {ks}{f' by selling {_x(KC / 100)} zero-coupon bonds' if form == 'z' else ''}, so that you owe {ks} at maturity"
    else:
        handler = f"sell the share short, sell the put, buy the call and lend {_z(pvC)}"
        rader = [["Short share", _f(S), f"−{ST}", f"−{ST}"], ["Sell put", _f(qP), f"−({ks} − {ST})", "0"], ["Buy call", _f(-qC), "0", f"{ST} − {ks}"], ["Lend", _f(-pvC), f"+{ks}", f"+{ks}"]]
        under, over = f"−{ST} − ({ks} − {ST}) + {ks} = 0", f"−{ST} + ({ST} − {ks}) + {ks} = 0"
        krit_b = ["Buys the call and sells the put (1 p)", f"Sells the share short and lends the present value of the strike price, {_z(pvC)} (or buys bonds with a face value of {ks}) (1 p)"]
        lanetekst = f"Lend the present value of {ks}{f' by buying {_x(KC / 100)} zero-coupon bonds' if form == 'z' else ''}, so that you get {ks} at maturity"
    rader.append(["<b>Sum</b>", f"<b>{_f(gev)}</b>", "<b>0</b>", "<b>0</b>"])
    ting = {"syn": "real share", "call": "call", "put": "put"}[feil]
    start = f"The {ting} is too {'expensive' if dyr else 'cheap'}, so {'sell' if dyr else 'buy'} it"
    kopi = f"a {'bought' if dyr else 'sold'} {ting.split()[-1]}"
    del_b = blandet_del(
        "b", poeng=7, tall_poeng=3,
        q=(f"<p>{q1} How much can you earn today, without any risk, with one call and one put with this strike price?</p>"
           f"<p>Which trades do you make today? Show for each trade the cash flow today and at maturity, both when the stock price ends below the strike price and when it ends above.</p>"),
        svar=sv_b, tekst_ledd="Which trades do you make today? Show for each trade the cash flow today and at maturity, both when the stock price ends below the strike price and when it ends above.",
        setninger="Write one line per trade.",
        kort=(f"<p><b>{_b(fair, v)}. You earn {_b(gev, v)}.</b> {start}: {handler}. "
              f"Below {ks} you get {under}. Above {ks} you get {over}.</p>"),
        losning=(f"<p>A bought call, a sold put and a bond that pays {ks} give you one share at maturity. This is a synthetic share. It must cost the same as the real one.</p>"
                 f"<p><b>Step 1: the present value of the strike price.</b> {m.pvt(KC)}.</p>"
                 f"<p><b>Step 2: the fair price.</b> {regn}. {dom}.</p>"
                 f"<p><b>Step 3: buy the cheap side and sell the expensive side.</b> {start}. The other three trades are together the same as {kopi}, so they cancel it at maturity. {lanetekst}.</p>"
                 + _tab(["Trade", "Today", f"{ST} &lt; {ks}", f"{ST} ≥ {ks}"], rader)
                 + f"<p><b>Check.</b> Both columns for maturity sum to zero. So the {_z(gev)} from today is yours, whatever the stock price is.</p>"
                 f"<p><b>Typical mistake:</b> forgetting the {'loan' if ret > 0 else 'bond'}. Without it you are left with {'+' if ret > 0 else '−'}{ks} at maturity and the trades do not cancel.</p>"
                 f"<p><b>Remember:</b> find the odd price and trade against it. The other three trades cancel the risk.</p>"),
        kriterier=krit_b + [f"Shows that the trades sum to zero when {ST} is below {ks} (1 p)", f"Shows that the trades sum to zero when {ST} is above {ks} (1 p)"],
        feller=_rydd(sv_b, fe1, pos=True), **fri)

    # ================= (c) forklar arbitrasjen
    z = dict(m=m, navn=navn, v=v, ret=ret, feil=feil, dyr=dyr, kc=kc, ks=ks, gev=gev, handler=handler, qC=qC, qP=qP, pvC=pvC, tid=tid, S=S)
    del_c = _vinkel3(vc, z)

    # ================= (d) en brutt grense
    del_d, brukt = _grense(r, grense, m, KK, sT, navn, u, tid, tol, fri)

    # ================= (e) et intervall
    lo, hi = sorted((KA, KB))
    KM = lo + r.choice([1, 2]) * u
    if KM in brukt:
        raise Avvis("innløsningskursen er brukt")
    CL, CH, PL, PH, pvM = C[lo], C[hi], P[lo], P[hi], pv(KM)
    if typ == "put":
        g1, g2, t1, t2 = PL, CH - S + pvM, PH, CL - S + pvM          # gulv fra puttene og kallene, tak fra puttene og kallene
    else:
        g1, g2, t1, t2 = CH, PL + S - pvM, CL, PH + S - pvM
    gulv, tak = max(g1, g2), min(t1, t2)
    if (g2 > g1) == (t2 < t1) or min(abs(g1 - g2), abs(t1 - t2)) < .05 or tak - gulv < .15:
        raise Avvis("begge grensene kommer fra samme rekkefølge")
    # kontroll: prøv alle priser med steg på 0.001 og se hvilke som er lov
    ok = []
    for j in range(int(gulv * 1000) - 400, int(tak * 1000) + 400):
        x = j / 1000
        pr, kr = (x, x + S - pvM) if typ == "put" else (x - S + pvM, x)
        if PL <= pr <= PH and CH <= kr <= CL:
            ok.append(x)
    if not ok or abs(ok[0] - gulv) > .0021 or abs(ok[-1] - tak) > .0021:
        raise ValueError("intervallet stemmer ikke med prøvingen")
    if not gulv - .02 <= _bs(S, pvM, sT) - (S - pvM if typ == "put" else 0) <= tak + .02:
        raise Avvis("modellprisen ligger utenfor intervallet")
    egne, andre = ("put", "call") if typ == "put" else ("call", "put")
    # prisen på opsjonen av samme type i rad B, fra paritet
    eB, aB = (P[KB], C[KB]) if typ == "put" else (C[KB], P[KB])
    tekB = (f"Put = {n2(aB)} − {_x(S)} + {_z(pv(KB))} = {_z(eB)}" if typ == "put" else f"Call = {_x(S)} + {n2(aB)} − {_z(pv(KB))} = {_z(eB)}")
    _stem((aB - S + rund(pv(KB), 3)) if typ == "put" else (aB + S - rund(pv(KB), 3)), eB)
    aLo, aHi = (C[lo], C[hi]) if typ == "put" else (P[lo], P[hi])
    mA = None      # den andre typen i rad A når den ikke står i tabellen
    if mangler == andre:
        mA = f"From (a): the {andre} with a strike price of {ka} is worth {_b(C[KA] if andre == 'call' else P[KA], v)}."
    elif mangler == egne:
        mA = f"From (a): the {egne} with a strike price of {ka} is worth {_b(P[KA] if egne == 'put' else C[KA], v)}."
    g_e = "".join(x for x in (gitt_a, f"<p>{mA}</p>" if mA else None) if x)
    ox = lambda x: _z(x)
    if typ == "put":
        rekke_e = f"Puts get more expensive when the strike price rises. So the put costs more than {ox(PL)} and less than {ox(PH)}"
        rekke_a = (f"Calls get cheaper when the strike price rises. So the call with a strike price of {_x(KM)} costs more than {ox(CH)} and less than {ox(CL)}. Parity turns this into prices of the put: "
                   f"{ox(CH)} − {_x(S)} + {_z(pvM)} = {ox(g2)} and {ox(CL)} − {_x(S)} + {_z(pvM)} = {ox(t2)}")
        _stem(rund(CH, 3) - S + rund(pvM, 3), g2)
        _stem(rund(CL, 3) - S + rund(pvM, 3), t2)
    else:
        rekke_e = f"Calls get cheaper when the strike price rises. So the call costs more than {ox(CH)} and less than {ox(CL)}"
        rekke_a = (f"Puts get more expensive when the strike price rises. So the put with a strike price of {_x(KM)} costs more than {ox(PL)} and less than {ox(PH)}. Parity turns this into prices of the call: "
                   f"{ox(PL)} + {_x(S)} − {_z(pvM)} = {ox(g2)} and {ox(PH)} + {_x(S)} − {_z(pvM)} = {ox(t2)}")
        _stem(rund(PL, 3) + S - rund(pvM, 3), g2)
        _stem(rund(PH, 3) + S - rund(pvM, 3), t2)
    fra_g, fra_t = (andre, egne) if g2 > g1 else (egne, andre)
    sv_e = [T_("Lowest price", gulv, v, abs=tol), T_("Highest price", tak, v, abs=tol)]
    ud = (lambda k, x: x - S + k) if typ == "put" else (lambda k, x: x + S - k)
    nabo = (CH, CL) if typ == "put" else (PL, PH)
    fe_e = [Felle(min(g1, g2), f"This is also a lower limit, but the other rule gives a higher one. Both must hold.", 0),
            Felle(max(t1, t2), f"This is also an upper limit, but the other rule gives a lower one. Both must hold.", 1),
            Felle(ud(KM, nabo[0]), "You did not discount the strike price in the parity.", 0) if g2 > g1 else None,
            Felle(ud(KM, nabo[1]), "You did not discount the strike price in the parity.", 1) if t2 < t1 else None,
            Felle(tak, "This is the highest price. You swapped the two limits.", 0), Felle(gulv, "This is the lowest price. You swapped the two limits.", 1)]
    trinn1 = f"The table has the {andre} with a strike price of {kb}, but you also need the {egne}. {tekB}."
    if mangler == andre:
        trinn1 += f" The {andre} with a strike price of {ka} is {ox(C[KA] if andre == 'call' else P[KA])} from (a)."
    elif mangler == egne:
        trinn1 += f" The {egne} with a strike price of {ka} is {ox(P[KA] if egne == 'put' else C[KA])} from (a)."
    pvB, pvMt = m.pvt(KB), m.pvt(KM)
    del_e = tall_del(
        "e", poeng=4,
        q=(f"<p>A European {typ} with a strike price of {_k(KM, v)} and the same maturity is not in the table. Between which two prices must it lie? Use the options with strike prices of {_k(lo, v)} and {_k(hi, v)} and only two facts: "
           f"put-call parity holds and a higher strike price makes calls cheaper and puts more expensive.</p>"),
        svar=sv_e, gitt=g_e or None, selvstendig=not g_e,
        kort=(f"<p><b>Between {_b(gulv, v)} and {_b(tak, v)}.</b> The {egne}s alone say {ox(g1)} to {ox(t1)}. The {andre}s and parity say {ox(g2)} to {ox(t2)}. Both must hold, so take the higher floor and the lower ceiling.</p>"),
        losning=(f"<p>The strike price {_x(KM)} lies between {_x(lo)} and {_x(hi)}. So its call and its put must lie between the prices at these two strike prices. Parity links the call and the put.</p>"
                 f"<p><b>Step 1: find the missing price.</b> The present value of {_x(KB)} is {pvB}. {trinn1}</p>"
                 f"<p><b>Step 2: use the {egne}s.</b> {rekke_e}.</p>"
                 f"<p><b>Step 3: use the {andre}s.</b> The present value of {_x(KM)} is {pvMt}. {rekke_a}.</p>"
                 f"<p><b>Step 4: combine.</b> Both must hold. The higher floor is <b>{ox(gulv)}</b> (from the {fra_g}s) and the lower ceiling is <b>{ox(tak)}</b> (from the {fra_t}s).</p>"
                 f"<p><b>What if the price is outside?</b> Then you buy the option that is too cheap, sell the one that is too expensive and earn money without risk.</p>"
                 f"<p><b>Typical mistake:</b> using only the {egne}s. Then you accept prices that break the order of the {andre}s.</p>"
                 f"<p><b>Remember:</b> order of the strike prices first, then the same thing for the other option type through parity.</p>"),
        feller=_rydd(sv_e, fe_e))

    # ================= (f) amerikanske opsjoner
    del_f = _vinkel4(vf, r, m, KK, brukt + [KM], navn, u, tid, gitt_a, KA, KB, KC)
    return ovelse(case, [del_a, del_b, del_c, del_d, del_e, del_f])


def _vinkel3(vinkel, z):
    """Del (c) i ov-opsjon1: 3 poeng med forklaring av arbitrasjen."""
    ret, feil, dyr, v, ks, kc, gev, tid, S = z["ret"], z["feil"], z["dyr"], z["v"], z["ks"], z["kc"], z["gev"], z["tid"], z["S"]
    gitt = f"<p>From (b): with the strike price {kc} you {z['handler']}. You get {_b(gev, v)} today and zero at maturity.</p>"
    if vinkel == "sikker":
        en, to, tre = (("own the share", "The sold call, the bought put and the loan are together the same as a sold share", "bought the real share and sold the synthetic one") if ret > 0 else
                       ("have sold the share", "The bought call, the sold put and the bond are together the same as a bought share", "sold the real share and bought the synthetic one"))
        return tekst_del(
            "c", poeng=3, setninger="Answer in at most four sentences.", gitt=gitt,
            q=f"<p>You do not know what the stock price will be in {tid}. Why is the profit from (b) still certain? Explain intuitively.</p>",
            kort=(f"<p>You {en}. {to}, so the two cancel at maturity for every stock price. "
                  f"In other words, you have {tre}. What is left is the price difference, which you get today.</p>"),
            losning=(f"<p><b>What do the options do?</b> Take a call and a put with the same strike price, {ks}. {'You sold the call and bought the put' if ret > 0 else 'You bought the call and sold the put'}. "
                     + (f"If the stock ends above {ks}, the owner of the call buys your share for {ks}. If it ends below, you use your put and sell the share for {ks}. Either way your share is sold for {ks}.</p>"
                        f"<p><b>What does the loan do?</b> You owe {ks} at maturity. That is exactly what you get for the share.</p>" if ret > 0 else
                        f"If the stock ends above {ks}, you use your call and buy a share for {ks}. If it ends below, the owner of the put sells you a share for {ks}. Either way you buy a share for {ks} and give back the one that you borrowed.</p>"
                        f"<p><b>What does the bond do?</b> It pays {ks} at maturity. That is exactly what you pay for the share.</p>")
                     + f"<p><b>What is left?</b> Nothing at maturity. The {_b(gev, v)} comes today, because one side was cheaper than the other.</p>"
                     f"<p><b>Remember:</b> an arbitrage buys and sells the same payoff at two different prices.</p>"),
            kriterier=["Says that you have bought and sold the same payoff: the share on one side and the call, the put and the loan or bond on the other (1 p)",
                       "Says that the two sides cancel for every stock price, so the cash flow at maturity is zero (1 p)",
                       "Says that the profit is the price difference and that you get it today (1 p)"])
    if vinkel == "venn":
        slag = "call" if ret > 0 else "put" if feil == "put" else "share"
        sitat, kort, l1, k2 = {
            "call": ("One of your trades loses a lot of money if the stock price doubles, so this can end in a large loss.",
                     f"No, because you own the share that covers the sold call. If the stock price ends above {ks}, the owner of the call pays you {ks} and gets your share. You use the {ks} to repay the loan",
                     f"Say that the stock ends at {_x(2 * S)}. The sold call costs you {_x(2 * S)} − {ks} = {_x(2 * S - float(ks))}. But you own a share that is worth {_x(2 * S)}. You also owe {ks} on the loan. "
                     f"{_x(2 * S)} − {_x(2 * S - float(ks))} − {ks} = 0. The put is worth nothing",
                     "Explains that you own the share: what you lose on the call, you gain on the share (or: you deliver your own share) (1 p)"),
            "share": ("One of your trades loses a lot of money if the stock price doubles, so this can end in a large loss.",
                      f"No, because the call that you bought covers the short share. If the stock price ends above {ks}, you use it to buy a share for {ks} and give the share back. The {ks} comes from the bond",
                      f"Say that the stock ends at {_x(2 * S)}. The short share costs you {_x(2 * S)}. But your call pays {_x(2 * S)} − {ks} = {_x(2 * S - float(ks))} and the bond pays {ks}. "
                      f"−{_x(2 * S)} + {_x(2 * S - float(ks))} + {ks} = 0. The put is worth nothing",
                      "Explains that you own the call: you can always buy the share back for the strike price (or: the call gains what the short share loses) (1 p)"),
            "put": ("One of your trades loses a lot of money if the stock price falls to almost zero, so this can end in a large loss.",
                    f"No, because the short share covers the sold put. If the stock price ends below {ks}, the owner of the put sells you a share for {ks}. You pay with the {ks} from the bond and use the share to close your short position",
                    f"Say that the stock ends at 1. The sold put costs you {ks} − 1 = {_x(float(ks) - 1)}. The short share costs you only 1 and the bond pays {ks}. "
                    f"−{_x(float(ks) - 1)} − 1 + {ks} = 0. The call is worth nothing",
                    "Explains that you are short the share: you need a share anyway, so what you lose on the put, you gain on the short share (1 p)")}[slag]
        lan = "repays the loan" if slag == "call" else "comes from the bond"
        return tekst_del(
            "c", poeng=3, setninger="Answer in at most four sentences.", gitt=gitt,
            q=f"<p>A friend looks at your trades and says: “{sitat}” Is your friend right? Explain what happens at maturity.</p>",
            kort=f"<p>{kort}. So the cash flow at maturity is zero and you keep the {_b(gev, v)} from today.</p>",
            losning=(f"<p>Your friend looks at one trade alone: the {'sold ' if slag != 'share' else 'short '}{slag}. An arbitrage is four trades that belong together.</p>"
                     f"<p><b>Try a number.</b> {l1}.</p>"
                     f"<p><b>Why does it always work?</b> The other three trades copy the opposite of the one that your friend fears. They move just as much, the other way.</p>"
                     f"<p><b>Remember:</b> judge the risk of the whole position and not of one leg.</p>"),
            kriterier=[f"No: the loss on the {'sold ' if slag != 'share' else 'short '}{slag} is covered by the other trades (1 p)", k2,
                       f"Says that the strike price, {ks}, {'that you receive ' if slag == 'call' else ''}{lan}, so the cash flow at maturity is zero (1 p)"])
    if vinkel == "marked":
        opp, ned = ("the share and the put", "the call") if ret > 0 else ("the call", "the share and the put")
        a, c = ("prices rise", "price falls") if ret > 0 else ("price rises", "prices fall")
        mot = "The real share gets more expensive and the synthetic one gets cheaper" if ret > 0 else "The real share gets cheaper and the synthetic one gets more expensive"
        return tekst_del(
            "c", poeng=3, setninger="Answer in at most four sentences.", gitt=gitt,
            q="<p>Many other traders see the same prices and do the same as you. What happens to the prices of the share, the call and the put? When does it stop?</p>",
            kort=(f"<p>Everybody buys {opp}, so {'these' if ret > 0 else 'its'} {a}. Everybody sells {ned}, so {'its' if ret > 0 else 'these'} {c}. "
                  f"{mot}, until they cost the same. Then put-call parity holds and there is no more profit to earn.</p>"),
            losning=(f"<p><b>Buying pressure.</b> All the traders want to buy {opp}. More buyers push {'these prices' if ret > 0 else 'this price'} up.</p>"
                     f"<p><b>Selling pressure.</b> All the traders want to sell {ned}. More sellers push {'this price' if ret > 0 else 'these prices'} down.</p>"
                     f"<p><b>When does it stop?</b> Every trade makes the gap of {_b(gev, v)} a little smaller. When the gap is zero, the real and the synthetic share cost the same and nobody has a reason to trade.</p>"
                     f"<p>That is why put-call parity holds so well in real markets. The mistakes disappear because somebody earns money on them.</p>"
                     f"<p><b>Remember:</b> buying pushes a price up and selling pushes it down. Arbitrage removes itself.</p>"),
            kriterier=[f"Says that the {'prices' if ret > 0 else 'price'} of {opp} {'rise' if ret > 0 else 'rises'}, because everybody buys (1 p)",
                       f"Says that the {'price' if ret > 0 else 'prices'} of {ned} {'falls' if ret > 0 else 'fall'}, because everybody sells (1 p)",
                       "Says that it stops when put-call parity holds, because then the profit is gone (1 p)"])
    # bare: hvorfor ikke bare den ene handelen
    gjor = "sell" if dyr else "buy"
    risiko, r_kort, kopi, motsatt = {
        ("call", True): ("If the stock price rises a lot, you lose much more than you got for the call", "there is no limit to the loss if the stock price rises", "the bought share, the bought put and the loan", "a bought call"),
        ("call", False): (f"If the stock price ends below {ks}, the call is worthless and you lose all that you paid", f"the call is worthless if the stock price ends below {ks}", "the short share, the sold put and the bond", "a sold call"),
        ("put", True): ("If the stock price falls a lot, you lose much more than you got for the put", "the loss is large if the stock price falls a lot", "the short share, the bought call and the bond", "a bought put"),
        ("put", False): (f"If the stock price ends above {ks}, the put is worthless and you lose all that you paid", f"the put is worthless if the stock price ends above {ks}", "the bought share, the sold call and the loan", "a sold put")}[feil, dyr]
    return tekst_del(
        "c", poeng=3, setninger="Answer in at most four sentences.", gitt=gitt.replace("From (b): with", f"From (b): the {feil} is too {'expensive' if dyr else 'cheap'}. With"),
        q=f"<p>In (b) the market price of the {feil} is wrong. Why do you not just trade the {feil} and skip the other three trades? Explain intuitively.</p>",
        kort=(f"<p>Then you have a bet and not an arbitrage. {risiko}. The other three trades are together the same as {motsatt}, so they cancel the {feil} at maturity. "
              f"What is left is the price difference, which is certain.</p>"),
        losning=(f"<p><b>One trade alone.</b> The {feil} is too {'expensive' if dyr else 'cheap'} compared with the other prices. That does not mean that you earn money every time. {risiko}.</p>"
                 f"<p><b>The other three.</b> Look at {kopi}. Together they pay the same as {motsatt} with a strike price of {ks}. So you {'sell the expensive one and buy a cheap copy' if dyr else 'buy the cheap one and sell an expensive copy'}.</p>"
                 f"<p><b>What is left?</b> At maturity the two cancel. You keep the price difference of {_b(gev, v)}.</p>"
                 f"<p><b>Remember:</b> a good price is not enough. An arbitrage has no risk, so every payoff that you {gjor} must also be {'bought' if dyr else 'sold'}.</p>"),
        kriterier=[f"Says that one trade alone is risky: {r_kort} (1 p)",
                   f"Says that the other three trades copy {motsatt}, so everything cancels at maturity (1 p)",
                   "Says that an arbitrage gives a certain profit, without risk (1 p)"])


def _grense(r, slag, m, KK, sT, navn, u, tid, tol, fri):
    """Del (d) i ov-opsjon1: et tilbud som bryter en grense. Gir delen og innløsningskursene som er brukt."""
    S, v, pv = m.S, m.v, m.pv
    femdel = lambda x: u * round(x / u)
    x = rund(S * r.uniform(.007, .02), 2)
    ingen = "Explain why you can never lose money at maturity."
    if slag in ("kallgrense", "putgrense"):
        kall = slag == "kallgrense"
        K = femdel(S * (r.uniform(.6, .8) if kall else r.uniform(1.25, 1.45)))
        if kall and K > KK[0] - u or not kall and K < KK[2] + u:
            raise Avvis("innløsningskursen er for nær tabellen")
        grense = S - pv(K) if kall else pv(K) - S
        pris = rund(grense - x, 2)
        gev = grense - pris
        naiv = S - K if kall else K - S
        if m.t >= 1 and kall and not naiv + .1 < pris:
            raise Avvis("grensen uten diskontering avslører tilbudet")
        if gev < .4 or pris < 2:
            raise Avvis("for liten gevinst")
        k, ks, typ = _k(K, v), _x(K), "call" if kall else "put"
        ben = [(1, "C", K), (-1, "S", None)] if kall else [(1, "P", K), (1, "S", None)]
        _null(ben, K if kall else -K, 3 * S, krav="minst")
        _lik(-pris + S - pv(K) if kall else -pris - S + pv(K), gev)
        _stem((S - rund(pv(K), 3)) if kall else (rund(pv(K), 3) - S), grense)
        _stem(rund(grense, 3) - pris, gev)
        sv = [T_("Lowest price without arbitrage", grense, v, abs=tol), T_("Arbitrage profit today", gev, v, abs=tol)]
        fe = [Felle(naiv, "You did not discount the strike price. It is paid at maturity, so use its present value.", 0),
              Felle(pris, "This is the price that the broker asks. Compare it with the stock price and the present value of the strike price.", 0),
              Felle(naiv - pris, "You did not discount the strike price. Use its present value.", 1) if naiv - pris > .1 else None,
              Felle(naiv, f"This is what you get if you exercise at once. A European option can only be exercised at maturity.", 1),
              Felle((S - m.enkel(K)) * (1 if kall else -1), m.enkelt(), 0) if m.enkel(K) else None,
              Felle((S - m.grov(K)) * (1 if kall else -1), m.grovt(), 0) if m.grov(K) else None]
        t2 = tall(pris, 2)
        if kall:
            tab = [["Buy call", _f(-pris), "0", f"{ST} − {ks}"], ["Short share", _f(S), f"−{ST}", f"−{ST}"], ["Lend", _f(-pv(K)), f"+{ks}", f"+{ks}"],
                   ["<b>Sum</b>", f"<b>{_f(gev)}</b>", f"<b>{ks} − {ST}</b>", "<b>0</b>"]]
            handel = f"Buy the call, sell the share short and lend {_z(pv(K))}"
            hvorfor = f"The bond pays {ks} at maturity. If the stock price is above {ks}, you use the call and buy the share back for {ks}. If it is below {ks}, you buy the share in the market for less and keep the rest"
            formel = f"stock price − present value of the strike price = {_x(S)} − {_z(pv(K))} = {_z(grense)}"
            krit = [f"Buys the call, sells the share short and lends the present value of the strike price ({_z(pv(K))}) (1 p)",
                    f"{ST} above {ks}: you use the call and pay with the {ks} from the bond, so the sum is zero (1 p)",
                    f"{ST} below {ks}: you buy the share back for less than {ks}, so you keep {ks} − {ST} (1 p)"]
            ekstra = f"the call is worthless, but you get {ks} from the bond and pay less than that for the share. So the sum is positive"
            huske = "a call costs at least the stock price minus the present value of the strike price"
            naivt = f"{_x(S)} − {ks} = {_x(naiv)}"
        else:
            tab = [["Buy put", _f(-pris), f"{ks} − {ST}", "0"], ["Buy share", _f(-S), ST, ST], ["Borrow", _f(pv(K)), f"−{ks}", f"−{ks}"],
                   ["<b>Sum</b>", f"<b>{_f(gev)}</b>", "<b>0</b>", f"<b>{ST} − {ks}</b>"]]
            handel = f"Buy the put, buy the share and borrow {_z(pv(K))}"
            hvorfor = f"You owe {ks} at maturity. If the stock price is below {ks}, you use the put and sell the share for {ks}. If it is above {ks}, you sell the share in the market for more and keep the rest"
            formel = f"present value of the strike price − stock price = {_z(pv(K))} − {_x(S)} = {_z(grense)}"
            krit = [f"Buys the put, buys the share and borrows the present value of the strike price ({_z(pv(K))}) (1 p)",
                    f"{ST} below {ks}: you use the put and repay the loan with the {ks}, so the sum is zero (1 p)",
                    f"{ST} above {ks}: the share is worth more than the loan, so you keep {ST} − {ks} (1 p)"]
            ekstra = f"the put is worthless, but the share is worth more than the {ks} that you owe. So the sum is positive"
            huske = "a European put costs at least the present value of the strike price minus the stock price"
            naivt = f"{ks} − {_x(S)} = {_x(naiv)}"
        return blandet_del(
            "d", poeng=5, tall_poeng=2,
            q=(f"<p>A broker also sells a European {typ} on {navn} with a strike price of {k} and the same maturity. She asks {_b(pris, v, 2)}. What is the lowest price that this {typ} can have if there is no arbitrage? "
               f"Use only the stock price, the strike price and the {'risk-free rate' if m.form == 'r' else 'price of the zero-coupon bond'}. How much can you earn today with one {typ}?</p><p>Which trades do you make today? {ingen}</p>"),
            svar=sv, tekst_ledd=f"Which trades do you make today? {ingen}", setninger="Answer in at most four sentences.",
            kort=f"<p><b>Lowest price: {_b(grense, v)}. You earn {_b(gev, v)}.</b> {handel}. {hvorfor}.</p>",
            losning=(f"<p>The {typ} is so far in the money that it is almost the same as {'owning the share and paying the strike price later' if kall else 'a sale of the share at the strike price later'}. That gives a floor for its price.</p>"
                     f"<p><b>Step 1: the present value of the strike price.</b> {m.pvt(K)}.</p>"
                     f"<p><b>Step 2: the floor.</b> The {typ} costs at least {formel}. The broker asks {t2}, so it is {_z(gev)} too cheap.</p>"
                     f"<p><b>Step 3: the trades.</b> {handel}.</p>"
                     + _tab(["Trade", "Today", f"{ST} &lt; {ks}", f"{ST} ≥ {ks}"], tab)
                     + f"<p><b>Why can you never lose?</b> In one case everything cancels. In the other case {ekstra}.</p>"
                     f"<p><b>Typical mistake:</b> using {naivt} as the floor. {'Then the price of the broker looks fine' if kall and naiv < pris else 'You only trade at the strike price at maturity, so it must be discounted'}.</p>"
                     f"<p><b>Remember:</b> {huske}.</p>"),
            kriterier=krit, feller=_rydd(sv, fe), **fri), [K]
    if slag in ("ordenC", "ordenP"):
        kall = slag == "ordenC"
        a = KK[2] + r.choice([1, 2]) * u if kall else KK[0] - r.choice([3, 4]) * u
        b = a + 2 * u
        Ca, Cb = _bs(S, pv(a), sT), _bs(S, pv(b), sT)
        x = rund(S * r.uniform(.003, .009), 2)
        if kall:
            pa = rund(Ca, 2)
            pb = rund(pa + x, 2)
        else:
            pb = rund(Cb - S + pv(b), 2)
            pa = rund(pb + x, 2)
        if min(pa, pb) < .8 or x < .2:
            raise Avvis("prisene er for små")
        kjop, selg = (a, b) if kall else (b, a)
        pk, ps = (pa, pb) if kall else (pb, pa)
        typ = "call" if kall else "put"
        topp = _null([(1, "C" if kall else "P", kjop), (-1, "C" if kall else "P", selg)], 0, 3 * S, krav="minst")
        _lik(topp, b - a)
        idag = ps - pk
        sv = [T_("Cash flow today", idag, v, abs=tol), T_("Largest cash flow at maturity", b - a, v, abs=tol)]
        fe = [Felle(-idag, "The sign is wrong. You sell the expensive option and buy the cheap one, so you receive money today.", 0),
              Felle(ps, "This is only what you get for the option that you sell. You also buy the other one.", 0),
              Felle(ps + pk, "You buy one option and sell the other. Subtract what you pay.", 0),
              Felle(b - a + idag, "This includes the money from today. The question is about maturity.", 1),
              Felle(pv(b - a), "This is the value today. The question is what you get at maturity.", 1)]
        A, B = _x(a), _x(b)
        if kall:
            tab = [[f"Buy {A}", "0", f"{ST} − {A}", f"{ST} − {A}"], [f"Sell {B}", "0", "0", f"−({ST} − {B})"], ["<b>Sum</b>", "<b>0</b>", f"<b>{ST} − {A}</b>", f"<b>{B} − {A} = {_x(b - a)}</b>"]]
            hvorfor = f"A call with a lower strike price always pays at least as much as one with a higher strike price. So your call covers the one that you sold"
            regel = "calls must get cheaper when the strike price rises"
            krit = [f"Buys the call with the strike price {A} and sells the one with {B} (1 p)",
                    f"Says that the call with the lower strike price always pays at least as much as the other one (1 p)",
                    f"Concludes that the sum at maturity is never negative: zero below {A} and up to {_x(b - a)} above it (1 p)"]
            topptekst = f"above {B}, where your call pays {_x(b - a)} more than the one that you sold"
        else:
            tab = [[f"Buy {B}", f"{B} − {ST}", f"{B} − {ST}", "0"], [f"Sell {A}", f"−({A} − {ST})", "0", "0"], ["<b>Sum</b>", f"<b>{B} − {A} = {_x(b - a)}</b>", f"<b>{B} − {ST}</b>", "<b>0</b>"]]
            hvorfor = f"A put with a higher strike price always pays at least as much as one with a lower strike price. So your put covers the one that you sold"
            regel = "puts must get more expensive when the strike price rises"
            krit = [f"Buys the put with the strike price {B} and sells the one with {A} (1 p)",
                    f"Says that the put with the higher strike price always pays at least as much as the other one (1 p)",
                    f"Concludes that the sum at maturity is never negative: zero above {B} and up to {_x(b - a)} below it (1 p)"]
            topptekst = f"below {A}, where your put pays {_x(b - a)} more than the one that you sold"
        return blandet_del(
            "d", poeng=5, tall_poeng=2,
            q=(f"<p>A broker also trades two other European {typ}s on {navn} with the same maturity. The {typ} with a strike price of {_k(a, v)} costs {_b(pa, v, 2)}. The {typ} with a strike price of {_k(b, v)} costs {_b(pb, v, 2)}. "
               f"You buy one of them and sell the other. How much do you get today? How much can you get at most at maturity, on top of that?</p><p>Which one do you buy and which one do you sell? {ingen}</p>"),
            svar=sv, tekst_ledd=f"Which one do you buy and which one do you sell? {ingen}", setninger="Answer in at most four sentences.", selvstendig=True,
            kort=(f"<p><b>You get {_b(idag, v)} today and at most {_k(b - a, v)} at maturity.</b> Buy the {typ} with the strike price {_x(kjop)} and sell the one with {_x(selg)}. {hvorfor}. You can never lose.</p>"),
            losning=(f"<p>Compare the two {typ}s. {hvorfor.split('. ')[0]}. So it must cost at least as much. Here it is the cheaper one.</p>"
                     f"<p><b>Step 1: today.</b> Sell the expensive one for {tall(ps, 2)} and buy the cheap one for {tall(pk, 2)}. You get {tall(ps, 2)} − {tall(pk, 2)} = <b>{tall(idag, 2)}</b>.</p>"
                     f"<p><b>Step 2: maturity.</b> There are three cases.</p>" + _tab(["Trade", f"Below {A}", "Between", f"Above {B}"], tab)
                     + f"<p>The sum is never negative. It is largest {topptekst}.</p>"
                     f"<p><b>Typical mistake:</b> thinking that the {typ} with the higher price must be the better one. Here you get less for more money.</p>"
                     f"<p><b>Remember:</b> {regel}. If not, buy the better one, sell the other and keep the difference.</p>"),
            kriterier=krit, feller=_rydd(sv, fe)), [a, b]
    # en amerikansk put under det du får ved å innløse med en gang
    K = femdel(S * r.uniform(1.2, 1.4))
    if K < KK[2] + u:
        raise Avvis("innløsningskursen er for nær tabellen")
    utov, gulv = K - S, pv(K) - S
    pris = rund(utov - x, 2)
    gev = utov - pris
    if not gulv + .35 < pris or gev < .4:
        raise Avvis("prisen må ligge mellom de to grensene")
    k, ks, t2 = _k(K, v), _x(K), tall(pris, 2)
    _stem(rund(pv(K), 3) - S, gulv)
    sv = [T_("Profit if you exercise at once", gev, v, abs=tol), T_("Lowest price of the European put", gulv, v, abs=tol)]
    fe = [Felle(utov, "This is what you get when you exercise. You must also pay for the put.", 0),
          Felle(utov, "This is the limit for the American put. The European put pays the strike price at maturity, so discount it.", 1),
          Felle(pris - gulv, "This compares with the European put. The American put can be exercised today.", 0)]
    return blandet_del(
        "d", poeng=5, tall_poeng=2,
        q=(f"<p>A broker also sells an American put on {navn} with a strike price of {k} and the same maturity. She asks {_b(pris, v, 2)}. How much do you earn if you buy the put and exercise it at once? "
           f"What is the lowest price that a European put with the same strike price and maturity can have?</p>"
           f"<p>Why is the lowest price not the same for the two puts? Is {_b(pris, v, 2)} too cheap for the European put as well?</p>"),
        svar=sv, tekst_ledd=f"Why is the lowest price not the same for the two puts? Is {_b(pris, v, 2)} too cheap for the European put as well?", setninger="Answer in at most four sentences.",
        kort=(f"<p><b>You earn {_b(gev, v)}. The European put costs at least {_b(gulv, v)}.</b> The American put gives you {k} for a share right away. With the European put you must wait for the {ks}, so only its present value counts. "
              f"{_b(pris, v, 2)} is above {_z(gulv)}, so it is not too cheap for the European put.</p>"),
        losning=(f"<p>An American option can be used today. A European one cannot. That gives two different floors.</p>"
                 f"<p><b>Step 1: the American put.</b> Buy the put for {t2} and a share for {_x(S)}. Exercise at once and get {ks}. You earn {ks} − {_x(S)} − {t2} = <b>{_z(gev)}</b>, without any risk. So an American put can never cost less than {ks} − {_x(S)} = {_x(utov)}.</p>"
                 f"<p><b>Step 2: the European put.</b> The present value of the strike price is {m.pvt(K)}. The floor is {_z(pv(K))} − {_x(S)} = <b>{_z(gulv)}</b>. If the put costs less, you buy the put and the share and borrow {_z(pv(K))}. At maturity you sell the share for at least {ks} and repay the loan.</p>"
                 f"<p><b>Step 3: compare.</b> {t2} is below {_x(utov)}, but above {_z(gulv)}. So it is too cheap for the American put, but not for the European one.</p>"
                 f"<p><b>Typical mistake:</b> using {_x(utov)} as the floor for both. A European put that is deep in the money can cost less than that, because you cannot get the strike price now.</p>"
                 f"<p><b>Remember:</b> American put: strike price − stock price. European put: present value of the strike price − stock price.</p>"),
        kriterier=[f"Says that the American put can be exercised now, so it can never cost less than {_x(utov)} (1 p)",
                   "Says that the European put pays the strike price only at maturity, so the floor uses its present value (1 p)",
                   f"Says that {t2} is not too cheap for the European put, because it is above {_z(gulv)} (1 p)"],
        feller=_rydd(sv, fe), **fri), [K]


def _vinkel4(vinkel, r, m, KK, brukt, navn, u, tid, gitt_a, KA, KB, KC):
    """Del (f) i ov-opsjon1: 3 poeng om amerikanske opsjoner."""
    S, v, pv = m.S, m.v, m.pv
    fire = "Answer in at most four sentences."
    if vinkel == "call":
        k, ks = _k(KA, v), _x(KA)
        return tekst_del(
            "f", poeng=3, setninger=fire, selvstendig=True,
            q=f"<p>An American call on {navn} has a strike price of {k} and the same maturity as the European call with this strike price. Which of the two calls is worth more? Explain intuitively.</p>",
            kort=(f"<p>They are worth the same, because it never pays to exercise a call early when the stock pays no dividends. If you wait, you pay the {ks} later and earn interest on the money. You also keep the protection if the stock price falls. "
                  f"If you want your money now, you should sell the call instead.</p>"),
            losning=(f"<p><b>What is the extra right worth?</b> The American call can be exercised before maturity. This is only worth something if you would use it.</p>"
                     f"<p><b>Would you use it?</b> Early exercise means that you pay {ks} now instead of later, so you lose the interest. You also give up the right to say no if the stock price falls below {ks}. "
                     f"What you gain is the share earlier. But a share without dividends gives you nothing before maturity.</p>"
                     f"<p><b>What if you want out?</b> Sell the call. Its price is always higher than what you get by exercising, because it is at least the stock price minus the present value of {ks}.</p>"
                     f"<p><b>Typical mistake:</b> saying that American options always cost more. They never cost less, but the extra right can be worth zero.</p>"
                     f"<p><b>Remember:</b> no dividends means no early exercise of a call.</p>"),
            kriterier=["Says that the two calls are worth the same (1 p)",
                       "Says that early exercise never pays, because the stock pays no dividends and you pay the strike price earlier (lost interest) (1 p)",
                       "Says that you also give up the protection if the stock price falls (or: selling the call is always better than exercising it) (1 p)"])
    if vinkel == "put":
        k, ks = _k(KB, v), _x(KB)
        return tekst_del(
            "f", poeng=3, setninger=fire, selvstendig=True,
            q=f"<p>An American put on {navn} has a strike price of {k} and the same maturity as the European put with this strike price. Can the American put be worth more? When would you exercise it before maturity? Explain intuitively.</p>",
            kort=(f"<p>Yes, because the owner of the European put cannot choose to exercise early. If the stock price falls a lot, the put is deep in the money. Then you can exercise, get the {ks} now and earn interest on it. "
                  f"There is little more to gain by waiting, because the stock price cannot fall below zero.</p>"),
            losning=(f"<p><b>What do you gain by exercising early?</b> You get {ks} now instead of at maturity. You can lend the money and earn interest.</p>"
                     f"<p><b>What do you give up?</b> The chance of an even larger payoff. When the stock price is close to zero, this chance is worth almost nothing, because the price cannot fall much more.</p>"
                     f"<p><b>An extreme example.</b> The stock price falls to 1. Exercising gives {ks} − 1 = {_x(KB - 1)} today. The most that you can ever get by waiting is {ks} and it comes later. So you exercise.</p>"
                     f"<p><b>Typical mistake:</b> copying the rule for calls. A call pays the strike price and wants to wait. A put receives it and may want it now.</p>"
                     f"<p><b>Remember:</b> exercise a put early when it is deep in the money.</p>"),
            kriterier=["Says yes: the American put can be worth more and never less (1 p)",
                       "Says when: the put is deep in the money, after a large fall in the stock price (1 p)",
                       "Explains why: you get the strike price earlier and earn interest, while there is little more to gain by waiting (1 p)"])
    if vinkel == "venn":
        K = u * round(S * r.uniform(.6, .78) / u)
        if K in brukt or K >= KK[0] or K - pv(K) < .5:
            raise Avvis("innløsningskursen passer ikke")
        k, ks, gulv = _k(K, v), _x(K), S - pv(K)
        _stem(S - rund(pv(K), 3), gulv)
        return tekst_del(
            "f", poeng=3, setninger=fire, gitt=gitt_a, selvstendig=gitt_a is None,
            q=(f"<p>A friend owns an American call on {navn} with a strike price of {k} and the same maturity. She thinks that the stock price will fall, so she wants to exercise the call today. "
               f"What do you tell her to do? Explain why.</p>"),
            kort=(f"<p>She should sell the call and not exercise it. Exercising gives her {_x(S)} − {ks} = {_x(S - K)}. The call is worth at least {_x(S)} − {_z(pv(K))} = {_z(gulv)}, because the owner can wait with paying the {ks}. "
                  f"So she gets more if she sells it and she is out of the stock either way.</p>"),
            losning=(f"<p><b>What does exercising give?</b> She pays {ks} for a share worth {_x(S)}. That is {_x(S - K)}.</p>"
                     f"<p><b>What is the call worth?</b> The present value of the strike price is {m.pvt(K)}. A call costs at least {_x(S)} − {_z(pv(K))} = {_z(gulv)}, or there is an arbitrage. So the market price is higher than {_x(S - K)}.</p>"
                     f"<p><b>Why?</b> The buyer of the call pays the {ks} later and earns interest in the meantime. She also has protection if the stock price falls below {ks}. Exercising throws both away.</p>"
                     f"<p><b>Typical mistake:</b> thinking that a belief about the stock price is a reason to exercise. It is a reason to sell.</p>"
                     f"<p><b>Remember:</b> without dividends, sell the call and never exercise it early.</p>"),
            kriterier=["Says that she should sell the call and not exercise it (1 p)",
                       f"Says that exercising only gives {_x(S - K)}, the stock price minus the strike price (1 p)",
                       f"Says that the call is worth more: at least {_z(gulv)}, or because she loses the interest on the strike price and the protection (1 p)"])
    k = _k(KB, v)
    return tekst_del(
        "f", poeng=3, setninger=fire, selvstendig=True,
        q=(f"<p>You know the price of an American call on {navn} with a strike price of {k}. Can you use put-call parity to find the price of the American put with the same strike price and maturity? Explain intuitively.</p>"),
        kort=(f"<p>No, because put-call parity compares positions that you hold until maturity. The owner of an American put can exercise it earlier, which can pay when the stock price has fallen a lot. "
              f"So the American put is worth at least as much as parity says and often more. The call is no problem: without dividends the American and the European call are worth the same.</p>"),
        losning=(f"<p><b>Why does parity hold for European options?</b> At maturity the call, the put and the bond always give you one share. This only works if nobody can stop before maturity.</p>"
                 f"<p><b>What goes wrong with an American put?</b> The owner can exercise early. If the stock price falls a lot, she takes the strike price now and earns interest on it. Then the position is broken before maturity.</p>"
                 f"<p><b>What does parity tell you?</b> It gives the price of the European put. That is a floor for the American put, because more rights never make an option cheaper.</p>"
                 f"<p><b>And the call?</b> Without dividends it never pays to exercise it early. So you can use the price of the American call as the price of the European one.</p>"
                 f"<p><b>Remember:</b> put-call parity is for European options.</p>"),
        kriterier=["Says no: put-call parity holds for European options, which you hold until maturity (1 p)",
                   "Says that the American put can be exercised early, so it is worth at least as much as parity says (1 p)",
                   "Says that the American call is worth the same as the European one, because the stock pays no dividends (1 p)"])
