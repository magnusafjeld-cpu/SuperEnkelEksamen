# -*- coding: utf-8 -*-
"""Eksamensoppgaver FIE400, del 2: porteføljer i Excel med Solver.

   ov-marko1  minste varians, tangentporteføljen med og uten shortforbud, y* og endelige
              vekter for to investorer. Bygd etter vår 2025 og vår 2026, oppgave 1.
   ov-marko2  effektiv portefølje med gitt avkastning, tangentporteføljen, vektgrenser og
              hva de gjør med Sharpe-raten, «kan disse vektene være optimale?». Bygd etter
              vår 2025, oppgave 1.

   Fasiten regnes fra tallene slik de står i casen, så Solver gir det samme svaret. Uten
   grenser løses porteføljene ved invertering og kontrolleres med parvis søk. Med grenser
   brukes parvis søk. Svaret kontrolleres mot vilkårene for et maksimum (_kkt). Den
   siste kontrollen er et bevis: Sharpe-raten har bare én topp når den er positiv.
"""
from ov_lib import *  # noqa: F401,F403


# ---------------------------------------------------------------------------
# Hjelpere: tallformat, tabeller og former (som i portefolje.py)
# ---------------------------------------------------------------------------
def _et(x, lo=0, hi=4):
    """Tall med så få desimaler som trengs: 0.75, 1.5, 2."""
    for d in range(lo, hi + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, hi)


def _ep(x, hi=3):
    """Brøk til prosent med så få desimaler som trengs: 0.08 gir «8%»."""
    return _et(x * 100, 0, hi) + "%"


def _v(w, d=1):
    """En vekt i prosent med én desimal. Unngår «−0.0%»."""
    return pst(0 if abs(w) < 0.5 * 10 ** -(d + 2) else w, d)


def _A(n):
    return f"A&nbsp;=&nbsp;{_et(n)}"


HR = ' style="text-align:right;text-transform:none"'
HV = ' style="text-transform:none"'


def _tab(hode, rader, klasse="data"):
    h = "".join(f"<th{HR if i else HV}>{c}</th>" for i, c in enumerate(hode))
    b = "".join("<tr>" + "".join(f'<td class="n">{c}</td>' if i else f"<td>{c}</td>" for i, c in enumerate(rad))
                + "</tr>" for rad in rader)
    return f'<table class="{klasse}"><tr>{h}</tr>{b}</table>'


def _lik(a, b, hva, tol=1e-9):
    """To metoder skal gi samme svar. Gjør de ikke det, er det en programfeil, ikke et dårlig trekk."""
    if abs(a - b) > tol * max(1, abs(a), abs(b)):
        raise ValueError(f"to metoder er uenige om {hva}: {a} mot {b}")


def _former(former, forsøk=20000):
    """Formene går på rundgang: variant 1 får den første, variant 2 den neste."""
    teller = [0]

    def dek(lag):
        def fn(r):
            form = former[teller[0] % len(former)]
            for _ in range(forsøk):
                try:
                    ov = lag(r, form)
                except Avvis:
                    continue
                teller[0] += 1
                return ov
            raise Avvis(f"fant ingen gode tall for formen {form}")
        return fn
    return dek


def _liste(ord_, og="and"):
    """«Birch, Cedar and Maple»."""
    ord_ = list(ord_)
    return ord_[0] if len(ord_) == 1 else ", ".join(ord_[:-1]) + f" {og} " + ord_[-1]


FOND = ["Alder", "Aspen", "Birch", "Cedar", "Hazel", "Juniper", "Linden", "Maple", "Rowan", "Willow"]
AKSJER = ["Brattli", "Elvestad", "Fjellvar", "Havstad", "Kvitnes", "Lyngen", "Myrstad", "Nordvik", "Rognli", "Solvang", "Tindra"]
ORD = {3: "three", 4: "four", 5: "five"}


def _fsett(svar, sett):
    """Feller for deler med flere tall. sett = [(ett tall per svar eller None, teksten)]. Et felt får ingen felle
       når feilen gir (nesten) riktig tall der, eller når to ulike feil gir samme tall, for da kan ikke teksten
       si hvilken det var. Hver feil må likevel avsløres i minst ett felt."""
    kand = []
    for verdier, tekst in sett:
        for i, v in enumerate(verdier or []):
            tol = max(svar[i].abs or 0, (svar[i].rel or 0) * abs(svar[i].verdi))
            if v is not None and abs(v - svar[i].verdi) > 2 * tol:
                kand.append((tekst, i, v, tol))
    ut = []
    for tekst, i, v, tol in kand:
        like = [x for x in kand if x[1] == i and abs(x[2] - v) <= 2 * tol]
        if all(x[0] == tekst for x in like) and not any(f.i == i and abs(f.verdi - v) <= 2 * tol for f in ut):
            ut.append(Felle(v, tekst, i))
    if any(verdier and not any(f.tekst == tekst for f in ut) for verdier, tekst in sett):
        raise Avvis("en vanlig feil kan ikke avsløres")
    return ut


# ---------------------------------------------------------------------------
# Porteføljeregning uten numpy
# ---------------------------------------------------------------------------
def _los(M, b):
    """Løser Mx = b med eliminasjon."""
    n = len(b)
    A = [list(rad) + [y] for rad, y in zip(M, b)]
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[p][k]) < 1e-15:
            raise Avvis("systemet har ingen løsning")
        A[k], A[p] = A[p], A[k]
        for i in range(k + 1, n):
            f = A[i][k] / A[k][k]
            for j in range(k, n + 1):
                A[i][j] -= f * A[k][j]
    x = [0.0] * n
    for k in range(n - 1, -1, -1):
        x[k] = (A[k][n] - sum(A[k][j] * x[j] for j in range(k + 1, n))) / A[k][k]
    return x


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _gang(M, w):
    return [_dot(rad, w) for rad in M]


def _var(M, w):
    return _dot(w, _gang(M, w))


def _korr(M, i, j):
    return M[i][j] / sqrt(M[i][i] * M[j][j])


def _gyldig(M):
    """Kovariansmatrisen må være positiv definit med god margin (Cholesky)."""
    n = len(M)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = M[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                if s < 0.12 * M[i][i]:
                    raise Avvis("matrisen er for nær en umulig matrise")
                L[i][i] = sqrt(s)
            else:
                L[i][j] = s / L[j][j]


def _norm(z):
    s = sum(z)
    if s <= 1e-9:
        raise Avvis("porteføljen finnes ikke")
    return [x / s for x in z]


def _parvis(M, mu, lo, hi, mål):
    """Flytter vekt mellom to og to verdipapirer til ingen flytting hjelper. mål er «sharpe» eller «varians».
       Vektene summerer hele tiden til 1 og holder seg mellom lo og hi."""
    n = len(M)
    w = [1 / n] * n
    for _ in range(4000):
        flyttet = 0.0
        for i in range(n):
            for j in range(i):
                Mw = _gang(M, w)
                a, b = _dot(w, mu), mu[i] - mu[j]
                c, e, g = _dot(w, Mw), Mw[i] - Mw[j], M[i][i] + M[j][j] - 2 * M[i][j]
                fra, til = max(lo - w[i], w[j] - hi), min(hi - w[i], w[j] - lo)
                if mål == "varians":
                    f = lambda t: -(c + 2 * e * t + g * t * t)  # noqa: B023,E731
                    t = -e / g
                else:
                    f = lambda t: (a + b * t) / sqrt(c + 2 * e * t + g * t * t)  # noqa: B023,E731
                    nevner = a * g - b * e
                    t = (b * c - a * e) / nevner if abs(nevner) > 1e-18 else 0.0
                t = max((min(max(t, fra), til), fra, til), key=f)
                if f(t) > f(0):
                    w[i], w[j] = w[i] + t, w[j] - t
                    flyttet = max(flyttet, abs(t))
        if flyttet < 1e-11:
            return w
    return w


def _kkt(M, mu, w, lo, hi):
    """Vilkårene for høyeste Sharpe-rate med vektgrenser. Gradienten skal være lik for alle vekter mellom
       grensene, ikke høyere for en vekt på nedre grense og ikke lavere for en på øvre."""
    v, m, Mw = _var(M, w), _dot(w, mu), _gang(M, w)
    g = [(x * v - m * y) / (abs(m) * v) for x, y in zip(mu, Mw)]
    ikke_oppe = [x for x, u in zip(g, w) if u < hi - 1e-7]
    ikke_nede = [x for x, u in zip(g, w) if u > lo + 1e-7]
    if abs(sum(w) - 1) > 1e-9 or min(w) < lo - 1e-9 or max(w) > hi + 1e-9:
        raise ValueError(f"vektene bryter grensene: {w}")
    if ikke_oppe and ikke_nede and max(ikke_oppe) > min(ikke_nede) + 1e-5:
        raise ValueError(f"vektene er ikke et maksimum: {w} {g}")


def _beste(M, mu, lo, hi):
    """Høyeste Sharpe-rate med vekter mellom lo og hi."""
    w = _parvis(M, mu, lo, hi, "sharpe")
    if _dot(w, mu) <= 0:
        raise Avvis("meravkastningen må være positiv")
    _kkt(M, mu, w, lo, hi)
    return [lo if abs(x - lo) < 1e-9 else hi if abs(x - hi) < 1e-9 else 0.0 if abs(x) < 1e-9 else x for x in w]


def _effektiv(M, E, mål):
    """Laveste risiko med forventet avkastning lik mål: vekter fra Lagrange-ligningene."""
    n = len(E)
    L = [list(M[i]) + [E[i], 1.0] for i in range(n)] + [list(E) + [0.0, 0.0], [1.0] * n + [0.0, 0.0]]
    return _los(L, [0.0] * n + [mål, 1.0])[:n]


def _effektiv_uten_short(M, E, mål):
    """Det samme uten shortsalg: prøver alle utvalg av verdipapirer. None når målet ikke kan nås."""
    n, best = len(E), None
    for maske in range(1, 2 ** n):
        i_ = [i for i in range(n) if maske >> i & 1]
        if len(i_) < 2:
            continue
        try:
            x = _effektiv([[M[i][j] for j in i_] for i in i_], [E[i] for i in i_], mål)
        except Avvis:
            continue
        if min(x) < -1e-9:
            continue
        w = [0.0] * n
        for i, y in zip(i_, x):
            w[i] = y
        if best is None or _var(M, w) < _var(M, best):
            best = w
    return best


def _front(M, E, mål=None, risiko=None):
    """Den effektive porteføljen med gitt forventet avkastning eller gitt standardavvik. Alle effektive
       porteføljer er blandinger av to av dem. Kontrolleres mot Lagrange-ligningene."""
    G, K = _norm(_los(M, [1.0] * len(E))), _norm(_los(M, E))
    d = [k - g for k, g in zip(K, G)]
    if risiko is None:
        a = (mål - _dot(G, E)) / _dot(d, E)
    elif risiko ** 2 <= _var(M, G):
        raise Avvis("ingen portefølje har så lav risiko")
    else:
        a = sqrt((risiko ** 2 - _var(M, G)) / _var(M, d)) * (1 if _dot(d, E) > 0 else -1)
    w = [g + a * x for g, x in zip(G, d)]
    for x, y in zip(w, _effektiv(M, E, _dot(w, E))):
        _lik(x, y, "den effektive porteføljen", 1e-7)
    _lik(_dot(w, E) if risiko is None else sqrt(_var(M, w)), mål if risiko is None else risiko, "målet", 1e-9)
    return w


def _risiko_uten_short(M, E, s):
    """Høyest forventet avkastning med standardavvik s uten shortsalg: prøver alle utvalg."""
    n, best = len(E), None
    topp = max(range(n), key=lambda i: E[i])
    if M[topp][topp] <= s * s:                                # da stopper ikke risikoen deg
        return None
    for maske in range(1, 2 ** n):
        i_ = [i for i in range(n) if maske >> i & 1]
        Ms, Es = [[M[i][j] for j in i_] for i in i_], [E[i] for i in i_]
        try:
            if len(i_) < 2:
                continue
            x = _front(Ms, Es, risiko=s)
        except Avvis:
            continue
        if min(x) < -1e-9:
            continue
        w = [0.0] * n
        for i, y in zip(i_, x):
            w[i] = y
        if best is None or _dot(w, E) > _dot(best, E):
            best = w
    return best


# ---------------------------------------------------------------------------
# Tallene i casen
# ---------------------------------------------------------------------------
class Data:
    """Verdipapirene slik de står i casen, med tabellene og oppskriften for regnearket."""

    def __init__(self, r, inn, n):
        self.inn, self.n = inn, n
        self.mnd = inn == "matrise"
        self.navn = r.sample(AKSJER if self.mnd else FOND, n)
        self.hva = "stocks" if self.mnd else "funds"
        self.ett = "stock" if self.mnd else "fund"
        if self.mnd:
            self._matrise(r)
        else:
            self._ar(r)
        _gyldig(self.M)
        self.mu = [e - self.rf for e in self.E]
        if min(self.mu) <= 0.0005 or len(set(self.E)) < n:
            raise Avvis("forventningene er for like eller for lave")

    def _ar(self, r):
        n = self.n
        self.rf = r.choice([0.01, 0.015, 0.02, 0.02, 0.025, 0.03])
        self.sd = [x / 100 for x in r.sample([10, 12, 14, 15, 16, 18, 20, 22, 24, 25, 28, 30, 32, 35], n)]
        self.E = [round((self.rf + s * r.uniform(0.12, 0.5)) * 200) / 200 for s in self.sd]
        if not all(0.03 <= e <= 0.15 for e in self.E):
            raise Avvis("forventningene er urimelige")
        par = [(i, j) for i in range(n) for j in range(i + 1, n)]
        self.par = par
        self.M = [[0.0] * n for _ in range(n)]
        self.R = [[1.0] * n for _ in range(n)]
        for i in range(n):
            self.M[i][i] = self.sd[i] ** 2
        for i, j in par:
            if self.inn == "korr":
                rho = r.randrange(-6, 17) / 20
                c = rho * self.sd[i] * self.sd[j]
            else:
                c = round(r.uniform(-0.35, 0.75) * self.sd[i] * self.sd[j], 3)
                rho = c / (self.sd[i] * self.sd[j])
                if abs(c) < 0.001:
                    raise Avvis("vil ha kovarianser som ikke er null")
            if abs(rho) < 0.04:
                raise Avvis("vil ha korrelasjoner som ikke er null")
            self.M[i][j] = self.M[j][i] = c
            self.R[i][j] = self.R[j][i] = rho

    def _matrise(self, r):
        n = self.n
        self.rf = r.choice([0.002, 0.0025, 0.003, 0.0035])
        sm = r.choice([0.035, 0.04, 0.045])
        beta = [r.uniform(0.5, 1.5) for _ in range(n)]
        eget = [r.uniform(0.03, 0.085) for _ in range(n)]
        self.M = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1):
                c = beta[i] * beta[j] * sm ** 2 * (1 if i == j else r.uniform(0.3, 1.6))
                self.M[i][j] = self.M[j][i] = round(c + (eget[i] ** 2 if i == j else 0), 6)
        self.sd = [round(sqrt(self.M[i][i]), 4) for i in range(n)]
        self.E = [round(self.rf + beta[i] * 0.005 + r.uniform(-0.003, 0.011), 4) for i in range(n)]
        if not all(0.004 <= e <= 0.025 for e in self.E) or not all(0.04 <= s <= 0.125 for s in self.sd):
            raise Avvis("månedstallene er urimelige")

    # ---- tabellene
    def tabeller(self):
        N = self.navn
        if self.mnd:
            rader = [["Expected return"] + [tall(e, 4) for e in self.E], ["Standard deviation"] + [tall(s, 4) for s in self.sd]]
            rader += [[N[i]] + [tall(c, 6) for c in self.M[i]] for i in range(self.n)]
            return _tab([""] + N, rader, "data excel")
        t = _tab(["Fund"] + N, [["Expected return, E(r)"] + [_ep(e) for e in self.E], ["Standard deviation, σ"] + [_ep(s) for s in self.sd]], "data excel")
        if self.inn == "kov":
            return t + _tab(["Funds"] + [f"{N[i]} and {N[j]}" for i, j in self.par], [["Covariance"] + [tall(self.M[i][j], 3) for i, j in self.par]], "data excel")
        return t + _tab(["Correlation"] + N, [[N[i]] + [_et(x) for x in self.R[i]] for i in range(self.n)], "data excel")

    def innledning(self):
        if self.mnd:
            return (f"<p>You have monthly data for {ORD[self.n]} stocks: the expected return, the standard deviation and the covariance matrix. The monthly risk-free rate is "
                    f"r<sub>f</sub> = {_ep(self.rf)}.</p>{self.tabeller()}<p>The last {ORD[self.n]} rows are the covariance matrix, with the variances on the diagonal.</p>")
        return (f"<p>You can invest in {ORD[self.n]} risky funds: {_liste(self.navn)}. All numbers are annual and the risk-free rate is r<sub>f</sub> = {_ep(self.rf)}.</p>{self.tabeller()}")

    # ---- regnearket
    def ark(self):
        n = self.n
        sist, sum_ = "BCDEFG"[n - 1], "BCDEFG"[n]
        r0 = {"kov": 6, "matrise": 4, "korr": 12}[self.inn]
        rw = 17 if self.inn == "korr" else 10
        a = dict(sist=sist, sum=f"{sum_}{rw}", E=f"B2:{sist}2", M=f"B{r0}:{sist}{r0 + n - 1}", w=f"B{rw}:{sist}{rw}", e=f"B{rw + 2}", v=f"B{rw + 3}", s=f"B{rw + 4}",
                 S=f"B{rw + 5}", y=f"B{rw + 7}", rf=_et(self.rf, 0, 4), ny=f"B{rw + 8}:{sist}{rw + 8}", start="0.2" if n == 5 else "0.25" if n == 4 else "1/3", rw=rw)
        kode = lambda x: f"<code>{x}</code>"  # noqa: E731
        if self.inn == "matrise":
            a["lim"] = f"Paste the table in A1. E(r) is then in {a['E']}, σ in B3:{sist}3 and the covariance matrix in {a['M']}."
            a["bygg"] = ""
        elif self.inn == "kov":
            a["lim"] = f"Paste the first table in A1. The expected returns are then in {a['E']} and the standard deviations in B3:{sist}3."
            diag = _liste([kode(f"={k}3^2") for k in "BCDEFG"[:n]])
            a["bygg"] = (f"<li>Build the covariance matrix in {a['M']}. The variances {diag} go on the diagonal. Type each covariance in both triangles:{self.matrisetabell()}</li>")
        else:
            a["lim"] = (f"Paste the first table in A1 and the correlations in A5. The expected returns are then in {a['E']}, the standard deviations in B3:{sist}3 and the correlations in "
                        f"B6:{sist}{5 + n}.")
            f_ = _liste([kode(f"=B{6 + i}*B$3*${'BCDEFG'[i]}$3") + f" in B{12 + i}" for i in range(n)])
            a["bygg"] = (f"<li>Build the covariance matrix in {a['M']}. A covariance is the correlation times the two standard deviations. Type {f_}. Copy each cell to the right:"
                         f"{self.matrisetabell()}</li>")
        a["vekter"] = f"<li>Put the weights in {a['w']}, starting with {a['start']} in each cell. Their sum in {a['sum']} is {kode('=SUM(' + a['w'] + ')')}.</li>"
        a["mål"] = (f"<li>Compute E(r) in {a['e']} with {kode('=SUMPRODUCT(' + a['w'] + ',' + a['E'] + ')')}, the variance in {a['v']} with "
                    f"<code>=SUMPRODUCT(<wbr>MMULT(<wbr>{a['w']},<wbr>{a['M']}),<wbr>{a['w']})</code>, σ in {a['s']} with {kode('=SQRT(' + a['v'] + ')')} and the Sharpe ratio in "
                    f"{a['S']} with {kode('=(' + a['e'] + '-' + a['rf'] + ')/' + a['s'])}.</li>")
        a["hvor"] = f"Use the sheet from (a). It has the weights in {a['w']}, their sum in {a['sum']}, E(r) in {a['e']}, the variance in {a['v']}, σ in {a['s']} and the Sharpe ratio in {a['S']}."
        return a

    def matrisetabell(self):
        return _tab([""] + self.navn, [[self.navn[i]] + [_et(c, 0, 6) for c in self.M[i]] for i in range(self.n)])

    # ---- tekst om en portefølje
    def vekter(self, w, d=1):
        return _liste([f"{_v(x, d)} in {n}" for x, n in zip(w, self.navn)])

    def p(self, w):
        """(E, varians, σ, Sharpe) for vektene w."""
        e, v = _dot(w, self.E), _var(self.M, w)
        return e, v, sqrt(v), (e - self.rf) / sqrt(v)

    def sharpetekst(self, w):
        """«(5.758% − 2%)/9.241% = 0.407». Tallene som vises, må gi den viste raten."""
        e, v, s, S = self.p(w)
        if abs(rund((rund(e * 100, 3) - self.rf * 100) / rund(s * 100, 3), 3) - rund(S, 3)) > 1e-9:
            raise Avvis("viste tall gir en annen Sharpe-rate")
        return f"({pst(e, 3)} − {_ep(self.rf)})/{pst(s, 3)}"

    def halv(self):
        """Matrisen du i praksis bruker når kovariansene bare står på én side av diagonalen."""
        return [[self.M[i][j] / (1 if i == j else 2) for j in range(self.n)] for i in range(self.n)]


NORSK = ("<p>With Norwegian settings you write semicolons between the arguments and a comma in decimal numbers. In Norwegian Excel the functions are called SUMMER, SUMMERPRODUKT, MMULT and ROT.</p>")
BOKS = "Make Unconstrained Variables Non-Negative"


def _to(w, unngå=()):
    """Plassene til de to største vektene i tallverdi, i samme rekkefølge som i tabellen."""
    i_ = sorted((i for i in range(len(w)) if i not in unngå), key=lambda i: -abs(w[i]))[:2]
    return sorted(i_)


# Andelen y* bygger på E(r) og σ. Rundes de til tre desimaler (fire for månedstall), flytter y* seg opptil 1.25 %.
# Det skal godtas, også i delen som bygger på y*.
Y_REL = 0.013
# Sharpe-raten når den regnes av E(r) og σ og ikke er målet i Solver: samme grunn, nøkkelen er månedstall eller ikke.
S_ABS = {True: 0.0015, False: 0.0055}


def _vektsvar(D, w, i_, sist, pp=0.3):
    """Vektene godtas med pp prosentpoengs avvik. Solver er minst nøyaktig på høyest E(r) med gitt σ: der bommet
       det offisielle svaret med 0.47 høsten 2021, så den delen bruker 0.5."""
    return [T(f"Weight of {D.navn[i]}", w[i] * 100, "%", rel=0.005, abs=pp) for i in i_] + [sist]


def _rest(y, rel):
    """Den risikofrie vekten 1 − y, med samme avvik i prosentpoeng som andelen y. Ellers felles en avrundet y to ganger."""
    return T("Final weight of the risk-free asset", (1 - y) * 100, "%", rel=0.005, abs=rund(max(0.3, rel * y * 100), 3))


def _lagsvar(D, i_, w, siste):
    """Verdiene en feil gir i en del som spør om vektene i_ og ett tall til."""
    return None if w is None else [w[i] * 100 for i in i_] + [siste]


def _grunn(D, maksv=1.6):
    """Minste varians og tangentporteføljen, begge kontrollert med parvis søk."""
    G = _norm(_los(D.M, [1.0] * D.n))
    T_ = _norm(_los(D.M, D.mu))
    if max(abs(x) for x in G + T_) > maksv:
        raise Avvis("vektene er for store")
    for a, b in zip(G, _parvis(D.M, D.mu, -9, 9, "varians")):
        _lik(a, b, "minste varians", 1e-6)
    for a, b in zip(T_, _parvis(D.M, D.mu, -9, 9, "sharpe")):
        _lik(a, b, "tangentporteføljen", 1e-6)
    SG, ST = D.p(G)[3], D.p(T_)[3]
    if not (0.16 if D.mnd else 0.25) <= ST <= (0.42 if D.mnd else 0.65) or SG < 0.05 or ST - SG < 0.03:
        raise Avvis("Sharpe-ratene er urimelige eller for like")
    if any(abs(x) < 0.01 for x in G) or any(abs(x) < 0.03 for x in T_):
        raise Avvis("en vekt er nesten null")
    _summerer(G, T_)
    return G, T_


def _oppsett(D, short):
    """Det samme pluss tangentporteføljen uten shortsalg."""
    G, T_ = _grunn(D)
    N = _beste(D.M, D.mu, 0, 1)
    ST, SN = D.p(T_)[3], D.p(N)[3]
    if short:
        if min(T_) > -0.05 or ST - SN < 0.008 or max(N) > 0.93:
            raise Avvis("shortforbudet skal bety noe")
        if any(0 < x < 0.02 for x in N):
            raise Avvis("en vekt er nesten null")
    else:
        if min(T_) < 0.04:
            raise Avvis("alle vektene skal være positive")
        for a, b in zip(T_, N):
            _lik(a, b, "tangentporteføljen uten shortsalg", 1e-6)
    _summerer(N)
    return G, T_, N


def _klipp(T_):
    """Snarveien som ikke virker: sett negative vekter til null og skaler opp resten."""
    return _norm([max(x, 0.0) for x in T_])


def _summerer(*porteføljer):
    """Vektene slik de vises med én desimal, skal summere til 100 %."""
    for w in porteføljer:
        if abs(sum(rund(x * 100, 1) for x in w) - 100) > 1e-9:
            raise Avvis("de viste vektene summerer ikke til 100 %")


def _uten_rf(D, T_):
    """Porteføljen med høyest E(r)/σ, altså Sharpe-raten uten r_f. Raten er None når den er nesten lik
       E(r)/σ for tangentporteføljen T_, som har sin egen felle."""
    w = _norm(_los(D.M, D.E))
    (e, _, s, _), (eT, _, sT, _) = D.p(w), D.p(T_)
    return w, e / s if e / s > 1.03 * eT / sT else None


# ---------------------------------------------------------------------------
# ov-marko1 · Minste varians, tangentporteføljen, shortforbud og to investorer
# ---------------------------------------------------------------------------
# (hva casen gir, antall, shortforbudet binder, spørsmålet i (b), spørsmålet i (f))
# «nytte» i (b) står aldri sammen med «samme» eller «minst» i (f). De spørsmålene røper svaret på (b).
MARKO1 = [
    ("kov", 3, False, "nytte", "svak"), ("matrise", 5, True, "sml", "short"), ("korr", 4, True, "sml", "samme"),
    ("kov", 3, True, "sml", "minst"), ("korr", 3, False, "nytte", "svak"), ("matrise", 4, True, "nytte", "short"),
    ("kov", 3, False, "sml", "samme"), ("korr", 4, True, "nytte", "short"), ("matrise", 5, False, "sml", "minst"),
    ("kov", 3, True, "nytte", "short"), ("korr", 3, True, "sml", "samme"), ("matrise", 4, False, "nytte", "svak"),
]


@oppgave("ov-marko1", tema="marko", tittel="The lowest risk, the best mix and two investors", antall=12, sjanger="excel",
         kilde="Spring 2025 Q1, Spring 2026 Q1")
@_former(MARKO1)
def _(r, form):
    inn, n, short, bsp, fsp = form
    D = Data(r, inn, n)
    G, T_, N = _oppsett(D, short)
    A = r.choice([(4, 8), (5, 10), (3, 6), (4, 10), (6, 12)] if D.mnd else [(2, 4), (2, 5), (3, 6), (3, 5), (4, 8), (2, 6)])
    eG, vG, sG, SG = D.p(G)
    eT, vT, sT, ST = D.p(T_)
    eN, vN, sN, SN = D.p(N)
    y = [(eT - D.rf) / (a * vT) for a in A]
    if not 0.25 <= y[1] < y[0] <= 2.2 or any(abs(q - 1) < 0.04 for q in y) or max(abs(q * x) for q in y for x in T_) > 2.6:
        raise Avvis("andelene er urimelige")
    if short and abs((eN - D.rf) / vN / ((eT - D.rf) / vT) - 1) < 0.027:
        raise Avvis("porteføljen uten shortsalg gir nesten samme andel")
    for a, q in zip(A, y):                                   # y* med rutenett på nyttefunksjonen
        best = max(range(0, 30001), key=lambda m: D.rf + m / 10000 * (eT - D.rf) - 0.5 * a * (m / 10000) ** 2 * vT)
        _lik(best / 10000, q, "y*", 1.5e-4)
    ark = D.ark()
    N_ = D.navn
    hv, ett = D.hva, D.ett
    ord_ = ORD[n]
    høyest = "the highest Sharpe ratio"

    case = (f"{D.innledning()}<p>You can sell short unless a part says otherwise. When a part uses the risk-free asset, you can both borrow and lend at the risk-free rate. Investors have the utility function "
            f"U = E(r) − 0.5Aσ². Give weights in percent and Sharpe ratios with three decimals. Do not round much in the intermediate steps. Solve the parts marked [EXCEL] in Excel and the rest by hand.</p>")

    Hv = D.halv() if inn != "matrise" else None              # bare én trekant av matrisen

    # ---- (a) minste varians
    iA = _to(G)
    svA = _vektsvar(D, G, iA, T("Sharpe ratio", SG, "", rel=0.005, abs=S_ABS[D.mnd]))
    fA = []
    if min(G) < 0:
        w = _parvis(D.M, D.mu, 0, 1, "varians")
        fA.append((_lagsvar(D, iA, w, D.p(w)[3]), f"You left the non-negative box ticked in Solver. Untick it, because you can sell short."))
    if Hv:
        w = _norm(_los(Hv, [1.0] * n))
        fA.append((_lagsvar(D, iA, w, _dot(w, D.mu) / sqrt(_var(Hv, w))), "The covariances are only on one side of the diagonal. Fill in both triangles of the matrix."))
    fA.append((_lagsvar(D, iA, T_, ST), "This portfolio has the highest Sharpe ratio, not the lowest risk. Set σ to Min in Solver."))
    fA.append(([None, None, eG / sG], "You did not subtract the risk-free rate in the Sharpe ratio."))
    felles = _gang(D.M, G)
    for c in felles:
        _lik(c, vG, "kovariansen med porteføljen", 1e-9)
    a = tall_del(
        "a", poeng=4, svar=svA, feller=_fsett(svA, fA),
        q=(f"<p><b>[EXCEL]</b> Find the portfolio of the {ord_} {hv} with the lowest risk. What are the weights of {N_[iA[0]]} and {N_[iA[1]]}? What is the Sharpe ratio of the portfolio?</p>"),
        kort=(f"<p><b>{D.vekter(G)}. The Sharpe ratio is {tall(SG, 3)}.</b> Solver sets σ to Min with weights that sum to 1 and the non-negative box unticked. E(r) = {pst(eG, 3)} and "
              f"σ = {pst(sG, 3)}, so the ratio is {D.sharpetekst(G)}.</p>"),
        losning=(f"<p><b>The sheet.</b> {ark['lim']}</p><ol>{ark['bygg']}{ark['vekter']}{ark['mål']}"
                 f"<li>Solver: set {ark['s']} to Min by changing {ark['w']}, subject to {ark['sum']} = 1. Untick <b>{BOKS}</b>, because you can sell short. Method: GRG Nonlinear. Run it once "
                 f"more from the answer.</li></ol>"
                 f"<p><b>Answer.</b> The weights are <b>{D.vekter(G)}</b>. The Sharpe ratio is {D.sharpetekst(G)} = <b>{tall(SG, 3)}</b>.</p>"
                 f"<p><b>Check.</b> With the lowest risk every {ett} has the same covariance with the portfolio. <code>=MMULT(<wbr>{ark['w']},<wbr>{ark['M']})</code> shows "
                 f"{tall(vG, 6 if D.mnd else 5)} for all {ord_}. That is also the variance.</p>" + NORSK +
                 "<p><b>Remember:</b> the box is ticked in a new Solver model. Look at it every time.</p>"))

    # ---- (b) tangentporteføljen
    iB = _to(T_)
    svB = _vektsvar(D, T_, iB, T("Sharpe ratio", ST, "", rel=0.005, abs=0.0015))
    w0, S0 = _uten_rf(D, T_)
    fB = [(_lagsvar(D, iB, G, SG), "This is the portfolio with the lowest risk. Set the Sharpe ratio to Max in Solver.")]
    if short:
        fB.append((_lagsvar(D, iB, N, SN), "You left the non-negative box ticked in Solver. Untick it, because you can sell short."))
    if Hv:
        w = _norm(_los(Hv, D.mu))
        fB.append((_lagsvar(D, iB, w, _dot(w, D.mu) / sqrt(_var(Hv, w))), "The covariances are only on one side of the diagonal. Fill in both triangles of the matrix."))
    fB.append((_lagsvar(D, iB, w0, S0), "You maximised E(r)/σ. Subtract the risk-free rate from E(r) first."))
    fB.append(([None, None, eT / sT], "You did not subtract the risk-free rate in the Sharpe ratio."))
    per = (eT - D.rf) / vT
    for m, c in zip(D.mu, _gang(D.M, T_)):
        _lik(m / c, per, "meravkastning per kovarians", 1e-7)
    if bsp == "nytte":
        spB = "Does the best mix depend on the Sharpe ratio or on the utility function? Explain briefly why."
        ledd = "Does the best mix depend on the Sharpe ratio or on the utility function? Why?"
        svarB = (f"The best mix depends only on the Sharpe ratio. With the risk-free asset every mix gives a straight line from r<sub>f</sub> with the Sharpe ratio as its slope, so every risk-averse investor wants the "
                 f"steepest one. The utility function only decides how much money goes into the mix.")
        krB = ["Says that the best mix depends only on the Sharpe ratio (1 p)",
               "Explains why: every risk-averse investor wants the steepest line from the risk-free rate, so utility only decides how much goes into the mix (1 p)"]
    else:
        spB = "Is the Sharpe ratio higher or lower than in (a)? Explain briefly why."
        ledd = "Is the Sharpe ratio higher or lower than in (a)? Why?"
        svarB = (f"It is higher than in (a), {tall(ST, 3)} against {tall(SG, 3)}. The portfolio in (a) only looks at risk. The tangent portfolio has the best trade-off between return and risk, so no other "
                 f"mix of the {ord_} {hv} has a higher Sharpe ratio.")
        krB = [f"Says that the Sharpe ratio is higher than in (a) (1 p)",
               "Explains why: the portfolio in (a) only minimises risk, while the tangent portfolio has the best trade-off between return and risk (1 p)"]
    b = blandet_del(
        "b", poeng=5, tall_poeng=3, svar=svB, feller=_fsett(svB, fB), tekst_ledd=ledd, setninger="Answer the text part in at most three sentences.",
        q=(f"<p><b>[EXCEL]</b> You can now combine the {hv} with the risk-free asset. Find the best mix of the {ord_} {hv}, the tangent portfolio. What are the weights of {N_[iB[0]]} and "
           f"{N_[iB[1]]} in the mix? What is its Sharpe ratio? {spB}</p>"),
        gitt=(f"<p>From (a): the portfolio with the lowest risk has a Sharpe ratio of {tall(SG, 3)}.</p>" if bsp == "sml" else None), selvstendig=True,
        kort=f"<p><b>{D.vekter(T_)}. The Sharpe ratio is {tall(ST, 3)}.</b> Solver sets the Sharpe ratio to Max with weights that sum to 1. {svarB}</p>",
        losning=(f"<p>The tangent portfolio is the mix with {høyest}.</p><ol><li>{ark['hvor']} Save the weights from (a) somewhere else, because Solver writes over them. Type {ark['start']} in "
                 f"{ark['w']} again.</li><li>Solver: set {ark['S']} to Max by changing {ark['w']}, subject to {ark['sum']} = 1. Keep the non-negative box unticked.</li>"
                 f"<li>Run Solver once more from the answer to see that nothing moves.</li></ol>"
                 f"<p><b>Answer.</b> The weights are <b>{D.vekter(T_)}</b>. The Sharpe ratio is {D.sharpetekst(T_)} = <b>{tall(ST, 3)}</b>.</p><p><b>Why.</b> {_hel(svarB)}</p>"
                 f"<p><b>Check.</b> In the tangent portfolio every {ett} has the same excess return per unit of covariance with the portfolio. Divide E(r) − r<sub>f</sub> by the numbers from "
                 f"<code>=MMULT(<wbr>{ark['w']},<wbr>{ark['M']})</code>. You get {tall(per, 2)} for all {ord_}.</p>"
                 f"<p><b>Classic error.</b> Leaving r<sub>f</sub> out of the Sharpe ratio. Solver then finds another mix.</p>"
                 "<p><b>Remember:</b> lowest risk means σ to Min. Best mix with a risk-free asset means Sharpe ratio to Max.</p>"),
        kriterier=krB)

    # ---- (c) uten shortsalg
    iC = _to(N)
    svC = _vektsvar(D, N, iC, T("Sharpe ratio", SN, "", rel=0.005, abs=0.0015))
    neg = [N_[i] for i in range(n) if T_[i] < 0]
    nuller = [N_[i] for i in range(n) if N[i] == 0]
    if short:
        kl = _klipp(T_)
        fC = [(_lagsvar(D, iC, T_, ST), "This portfolio still sells short. Tick the non-negative box in Solver."),
              (_lagsvar(D, iC, kl, D.p(kl)[3]), "You set the negative weight to zero and scaled up the rest. The best mix is then a different one, so run Solver again.")]
        svarC = (f"The Sharpe ratio falls from {tall(ST, 3)} to {tall(SN, 3)}. The best mix sells {_liste(neg)} short, which is no longer allowed. A ban removes portfolios and adds none, so it can never "
                 f"raise {høyest}.")
        steg = (f"<ol><li>{ark['hvor']} Type {ark['start']} in {ark['w']} again.</li><li>Solver: set {ark['S']} to Max by changing {ark['w']}, subject to {ark['sum']} = 1. Tick <b>{BOKS}</b>. You can also leave it "
                f"unticked and add the constraint {ark['w']} ≥&nbsp;0.</li></ol>")
        krC = ["Says that the Sharpe ratio falls (1 p)", "Explains why: the best mix has a negative weight, which is no longer allowed. A constraint can never raise the maximum (1 p)"]
        sjekkC = (f"<p><b>Check.</b> {_liste(nuller)} {'has' if len(nuller) == 1 else 'have'} a weight of exactly zero. That is what you expect when the ban binds.</p>")
        feilC = "<p><b>Classic error.</b> Setting the negative weight to zero and scaling up the others. The remaining weights must be chosen again.</p>"
    else:
        fC = [(_lagsvar(D, iC, G, SG), "This is the portfolio with the lowest risk. Set the Sharpe ratio to Max in Solver.")]
        svarC = (f"Nothing happens to the Sharpe ratio, which is still {tall(SN, 3)}. No weight in the tangent portfolio is negative, so the ban does not remove it. A ban only matters when the best mix sells "
                 f"something short.")
        steg = (f"<p>Look at the weights in (b) first. None of them is negative. The best mix is therefore still allowed and you can copy the answer without a new run.</p><p>If you want to run it: use "
                f"Solver as in (b) and tick <b>{BOKS}</b>. You get the same weights.</p>")
        krC = ["Says that the Sharpe ratio does not change (1 p)", "Explains why: no weight in the tangent portfolio is negative, so the ban does not bind (1 p)"]
        sjekkC = "<p><b>Check.</b> With fewer portfolios to choose from the Sharpe ratio can never go up. Here it stays the same, because the best portfolio is still allowed.</p>"
        feilC = "<p><b>Classic error.</b> Thinking that a ban must always cost something. It only does when it binds.</p>"
    c = blandet_del(
        "c", poeng=4, tall_poeng=2, svar=svC, feller=_fsett(svC, fC), tekst_ledd="What does the ban do to the Sharpe ratio? Why?", setninger="Answer the text part in at most three sentences.",
        q=(f"<p><b>[EXCEL]</b> Find the tangent portfolio when short selling is not allowed. What are the weights of {N_[iC[0]]} and {N_[iC[1]]}? What is the Sharpe ratio? Explain briefly what the ban "
           f"does to the highest possible Sharpe ratio.</p>"),
        gitt=f"<p>From (b): with short selling the highest Sharpe ratio is {tall(ST, 3)}.</p>",
        kort=f"<p><b>{D.vekter(N)}. The Sharpe ratio is {tall(SN, 3)}.</b> {svarC}</p>",
        losning=(steg + f"<p><b>Answer.</b> The weights are <b>{D.vekter(N)}</b>. The Sharpe ratio is {D.sharpetekst(N)} = <b>{tall(SN, 3)}</b>.</p><p><b>What the ban does.</b> {svarC}</p>" + sjekkC + feilC +
                 "<p><b>Remember:</b> a constraint leaves the highest Sharpe ratio unchanged or lowers it.</p>"),
        kriterier=krC)

    # ---- (d) andelene
    svD = [T(f"Share in the tangent portfolio, {_A(A[k])}", y[k] * 100, "%", rel=Y_REL, abs=0.2) for k in (0, 1)] + [T(f"Sharpe ratio of the total portfolio, {_A(A[1])}", ST, "", rel=0.005, abs=S_ABS[D.mnd])]
    fD = [([(eT - D.rf) / (q * sT) * 100 for q in A] + [None], "You divided by σ instead of σ². Use the variance cell."),
          ([eT / (q * vT) * 100 for q in A] + [eT / sT], "You did not subtract the risk-free rate."),
          ([2 * y[0] * 100, None if A[1] == 2 * A[0] else 2 * y[1] * 100, None], "You kept the 0.5 from the utility function. It disappears when you maximise."),
          ([None, None, y[1] * ST], "You multiplied the Sharpe ratio by the share. Excess return and σ both change by the same factor, so the ratio stays the same.")]
    if A[1] == 2 * A[0]:                                     # to feil gir samme tall
        fD.append(([None, y[0] * 100, None], f"This is the share with {_A(A[0])}. You used the wrong A, or you kept the 0.5 from the utility function."))
    if short:
        fD.insert(0, ([(eN - D.rf) / (q * vN) * 100 for q in A] + [SN], "You used the portfolio without short sales. Short selling is allowed again."))
    yt = []
    for k in (0, 1):
        vist = (rund(eT * 100, 3) / 100 - D.rf) / (A[k] * (rund(sT * 100, 3) / 100) ** 2)
        if abs(rund(vist * 100, 1) - rund(y[k] * 100, 1)) > 1e-9:
            raise Avvis("viste tall gir en annen andel")
        yt.append(f"({pst(eT, 3)} − {_ep(D.rf)})/({_et(A[k])} × {_et(rund(sT, 5), 0, 5)}²)")
    def rest(q):
        return f"{_v(1 - q)} in the risk-free asset" if q < 1 else f"borrows {_v(q - 1)} at the risk-free rate"
    d = tall_del(
        "d", poeng=4, svar=svD, feller=_fsett(svD, fD),
        q=(f"<p><b>[EXCEL]</b> Short selling is allowed again. How much of their money should an investor with {_A(A[0])} and an investor with {_A(A[1])} put in the tangent portfolio? What is the Sharpe "
           f"ratio of each total portfolio?</p>"),
        gitt=f"<p>From (b): the tangent portfolio has E(r) = {pst(eT, 3)} and σ = {pst(sT, 3)}.</p>",
        kort=(f"<p><b>{_v(y[0])} with {_A(A[0])} and {_v(y[1])} with {_A(A[1])}. The Sharpe ratio is {tall(ST, 3)} for both.</b> y<sup>*</sup> = [E(r<sub>T</sub>) − r<sub>f</sub>]/(Aσ<sub>T</sub>²). Both portfolios "
              f"lie on the line through the tangent portfolio, so they have its Sharpe ratio.</p>"),
        losning=(f"<p>Both investors hold the same mix of {hv}. Only the share in the mix differs. The best share balances the extra return against the extra risk: y<sup>*</sup> = "
                 f"[E(r<sub>T</sub>) − r<sub>f</sub>]/(Aσ<sub>T</sub>²).</p>"
                 f"<ol><li>{ark['hvor']} Put the weights from (b) in it again.</li>"
                 f"<li>{_A(A[0])}: <code>=({ark['e']}-{ark['rf']})/({A[0]}*{ark['v']})</code>. This is {yt[0]} = <b>{_v(y[0])}</b>.</li>"
                 f"<li>{_A(A[1])}: <code>=({ark['e']}-{ark['rf']})/({A[1]}*{ark['v']})</code>. This is {yt[1]} = <b>{_v(y[1])}</b>.</li></ol>"
                 f"<p>The first investor {'puts ' if y[0] < 1 else ''}{rest(y[0])}. The second {'puts ' if y[1] < 1 else ''}{rest(y[1])}.</p>"
                 f"<p><b>The Sharpe ratio.</b> The excess return and σ are both multiplied by y<sup>*</sup>. The ratio does not change, so it is <b>{tall(ST, 3)}</b> for both investors.</p>"
                 f"<p><b>Check.</b> The two shares have the ratio {tall(y[0] / y[1], 2)}, the same as {A[1]}/{A[0]}.</p>"
                 f"<p><b>Classic error.</b> Dividing by σ instead of the variance. In the sheet you must use {ark['v']}, not {ark['s']}.</p>"
                 "<p><b>Remember:</b> risk aversion decides how much you invest, not what you invest in.</p>"))

    # ---- (e) endelige vekter for den ene investoren
    k = r.choice([0, 1])
    q_, W = y[k], [y[k] * x for x in T_]
    _summerer(W + [1 - q_])
    svE = [T(f"Final weight of {N_[i]}", W[i] * 100, "%", rel=Y_REL, abs=0.3) for i in iB] + [_rest(q_, Y_REL)]
    fE = [([T_[i] * 100 for i in iB] + [None], "This is the weight inside the tangent portfolio. Multiply it by the share of the investor."),
          ([None, None, (q_ - 1) * 100], "The sign is wrong. The risk-free weight is 1 minus the share in the tangent portfolio."),
          ([y[1 - k] * T_[i] * 100 for i in iB] + [(1 - y[1 - k]) * 100], f"This is the portfolio of the investor with {_A(A[1 - k])}."),
          ([q_ * G[i] * 100 for i in iB] + [None], "You used the portfolio with the lowest risk. The investor holds the tangent portfolio.")]
    _lik(sum(W) + 1 - q_, 1, "summen av de endelige vektene")
    e = tall_del(
        "e", poeng=4, svar=svE, feller=_fsett(svE, fE),
        q=(f"<p><b>[EXCEL]</b> Look at the investor with {_A(A[k])}. What are the final weights of {N_[iB[0]]}, {N_[iB[1]]} and the risk-free asset in the total portfolio?</p>"),
        gitt=(f"<p>From (b) and (d): the tangent portfolio has {D.vekter(T_)}. The investor with {_A(A[k])} puts {_v(q_)} of the money in it.</p>"),
        kort=(f"<p><b>{_v(W[iB[0]])} in {N_[iB[0]]}, {_v(W[iB[1]])} in {N_[iB[1]]} and {_v(1 - q_)} in the risk-free asset.</b> Multiply each weight in the tangent portfolio by the share {_v(q_)}. The rest, "
              f"100% − {_v(q_)}, is risk-free.</p>"),
        losning=(f"<p>The total portfolio has two parts: the share y<sup>*</sup> in the tangent portfolio and the rest in the risk-free asset. The {hv} keep the proportions from (b).</p>"
                 f"<ol><li>The weights of the tangent portfolio are in {ark['w']}. Put y<sup>*</sup> in {ark['y']}. The final weights in {ark['ny']} are <code>=B{ark['rw']}*$B${ark['rw'] + 7}</code>, copied to the right.</li>"
                 f"<li>The risk-free weight is <code>=1-{ark['y']}</code>.</li></ol>"
                 + _tab([""] + N_ + ["Risk-free"], [["Tangent portfolio"] + [_v(x) for x in T_] + ["0%"], [f"Final weights, {_A(A[k])}"] + [_v(x) for x in W] + [_v(1 - q_)]])
                 + (f"<p>The risk-free weight is negative. The investor borrows {_v(q_ - 1)} of the wealth and puts {_v(q_)} in the {hv}.</p>" if q_ > 1 else
                    f"<p>The risk-free weight is positive. The investor lends {_v(1 - q_)} of the wealth at the risk-free rate.</p>")
                 + "<p><b>Check.</b> The final weights sum to 100%, including the risk-free asset.</p>"
                   "<p><b>Classic error.</b> Giving the weights of the tangent portfolio as the final answer. They only add up to 100% of the risky part.</p>"
                   "<p><b>Remember:</b> final weight = share in the tangent portfolio × weight inside it.</p>"))

    # ---- (f) forståelse
    f = _forstaa(r, D, fsp, G, T_, A, y)
    return ovelse(case, [a, b, c, d, e, f])


def _forstaa(r, D, fsp, G, T_, A, y):
    """Forklaringsleddet i ov-marko1. Hver påstand kontrolleres mot tallene før teksten skrives."""
    N_, n, hv, ett = D.navn, D.n, D.hva, D.ett
    eG, vG, sG, SG = D.p(G)
    eT, vT, sT, ST = D.p(T_)
    egen = [m / sqrt(D.M[i][i]) for i, m in enumerate(D.mu)]  # Sharpe-raten til hvert verdipapir alene
    if fsp == "samme":
        q = f"<p>The two investors do not have the same risk aversion. Explain briefly why they still hold the {ORD[n]} {hv} in the same proportions.</p>"
        g = f"<p>From (d): the investor with {_A(A[0])} puts {_v(y[0])} in the tangent portfolio and the investor with {_A(A[1])} puts {_v(y[1])}.</p>"
        kort = (f"<p>Both can mix a risky portfolio with the risk-free asset. The tangent portfolio gives the highest expected return for any level of risk, because it has the highest Sharpe ratio. Both therefore want "
                f"the same mix. The more risk-averse investor lowers the risk by holding more of the risk-free asset, not by changing the mix.</p>")
        los = (f"<p><b>The two decisions.</b> An investor first chooses the mix of {hv} and then how much money to put in it. Only the second choice depends on risk aversion.</p>"
               f"<p><b>The mix.</b> With the risk-free asset every mix gives a straight line from r<sub>f</sub>. Its slope is the Sharpe ratio. On the steepest line you get more return for the same risk, whatever risk you "
               f"want. All risk-averse investors agree on that, so they choose the tangent portfolio.</p>"
               f"<p><b>The share.</b> The investor with {_A(A[0])} puts {_v(y[0])} in it and has a standard deviation of {pst(y[0] * sT, 2)}. The investor with {_A(A[1])} puts {_v(y[1])} in it and has "
               f"{pst(y[1] * sT, 2)}. They stand at different places on the same line.</p>"
               f"<p><b>Classic error.</b> Giving the careful investor more of the safest {ett}. Then the mix leaves the steepest line and the return falls for the same risk.</p>"
               "<p><b>Remember:</b> the Sharpe ratio decides the mix. Risk aversion decides the amount.</p>")
        kr = ["Says that the best mix is the one with the highest Sharpe ratio for every risk-averse investor (1 p)", "Says that the mix gives the highest return for any level of risk when you can use the risk-free asset (1 p)",
              "Says that the more risk-averse investor only holds more of the risk-free asset (1 p)"]
    elif fsp == "minst":
        ym = sG / sT
        eM = D.rf + ym * (eT - D.rf)
        _lik(eM, D.rf + ST * sG, "forventningen ved samme risiko")
        if eM - eG < (0.0008 if D.mnd else 0.004) or ym > 0.97:
            raise Avvis("forskjellen er for liten til å vises")
        q = (f"<p>An investor is very risk-averse and wants to put all the money in the portfolio from (a). Explain briefly why this is not a good idea when there is a risk-free asset.</p>")
        g = (f"<p>From (a) and (b): the portfolio with the lowest risk has E(r) = {pst(eG, 3)} and σ = {pst(sG, 3)}. The tangent portfolio has E(r) = {pst(eT, 3)} and σ = {pst(sT, 3)}. The risk-free rate is "
             f"{_ep(D.rf)}.</p>")
        kort = (f"<p>A mix of the tangent portfolio and the risk-free asset gives a higher return for the same risk, because its Sharpe ratio is higher ({tall(ST, 3)} against {tall(SG, 3)}). With {_v(ym)} in the tangent "
                f"portfolio σ is also {pst(sG, 3)}, but E(r) is {pst(eM, 2)} instead of {pst(eG, 2)}. An investor who wants less risk should hold more of the risk-free asset.</p>")
        los = (f"<p><b>What the portfolio in (a) is.</b> It has the lowest risk of all mixes of the {ORD[n]} {hv}. It does not look at return. The risk-free asset has even less risk, namely none.</p>"
               f"<p><b>Same risk, more return.</b> Put {pst(sG, 3)}/{pst(sT, 3)} = {_v(ym)} in the tangent portfolio and the rest in the risk-free asset. The standard deviation is then {pst(sG, 3)}, exactly as in (a). "
               f"The expected return is {_ep(D.rf)} + {_v(ym)} × ({pst(eT, 3)} − {_ep(D.rf)}) = {pst(eM, 2)}. The portfolio in (a) only gives {pst(eG, 2)}.</p>"
               f"<p><b>Why.</b> The tangent portfolio has the highest Sharpe ratio, so its line lies above all other mixes. That holds at a low risk too.</p>"
               f"<p><b>Classic error.</b> Thinking that a careful investor should choose careful {hv}. A careful investor chooses the best mix and holds less of it.</p>"
               "<p><b>Remember:</b> you lower risk with the risk-free asset, not with a worse mix.</p>")
        kr = ["Says that the tangent portfolio combined with the risk-free asset gives a higher expected return for the same risk (1 p)", "Says that this is because the tangent portfolio has the highest Sharpe ratio (1 p)",
              "Says that a risk-averse investor lowers the risk by holding more of the risk-free asset (1 p)"]
    elif fsp == "svak":
        i = min(range(n), key=lambda z: egen[z])
        cov = _gang(D.M, T_)
        andre = [z for z in range(n) if z != i]
        lavest = min(range(n), key=lambda z: cov[z])
        snitt = sum(_korr(D.M, i, z) for z in andre) / (n - 1)
        if T_[i] < 0.12 or lavest != i or snitt > 0.3 or sorted(egen)[1] - egen[i] < 0.02:
            raise Avvis("vil ha et svakt fond som sprer risiko")
        q = (f"<p>A {ett} can have the lowest Sharpe ratio of all on its own and still get a clearly positive weight in the tangent portfolio. Explain briefly how this is possible.</p>")
        korr_ = _liste([f"{tall(_korr(D.M, i, z), 2)} with {N_[z]}" for z in andre])
        g = (f"<p>{N_[i]} has a Sharpe ratio of {tall(egen[i], 3)} on its own, the lowest of the {ORD[n]}. From (b): its weight in the tangent portfolio is {_v(T_[i])}.</p>")
        kort = (f"<p>What counts is what the {ett} adds to the portfolio, not how good it is alone. {N_[i]} has low correlations with the other {hv}, so it lowers the risk of the mix a lot. It pays a small excess return, but it "
                f"also adds little risk. That can raise the Sharpe ratio of the whole mix.</p>")
        uten = _norm(_los([[D.M[p][z] for z in andre] for p in andre], [D.mu[z] for z in andre]))
        fullt = [0.0] * n
        for z, x in zip(andre, uten):
            fullt[z] = x
        Su = D.p(fullt)[3]
        if ST - Su < 0.004:
            raise Avvis("det svake fondet betyr for lite")
        los = (f"<p><b>Alone.</b> The Sharpe ratio of a single {ett} uses its own σ. All of its risk counts.</p>"
               f"<p><b>In a portfolio.</b> Only the part of the risk that moves with the rest of the portfolio counts. This is the covariance with the portfolio. {N_[i]} has a correlation of {korr_}. Here are the numbers for "
               f"the tangent portfolio:</p>"
               + _tab([D.ett.capitalize(), "E(r) − r<sub>f</sub>", "Own σ", "Covariance with the portfolio"], [[N_[z], pst(D.mu[z], 2), pst(sqrt(D.M[z][z]), 2), tall(cov[z], 5 if not D.mnd else 6)] for z in range(n)])
               + f"<p>{N_[i]} has the lowest covariance with the portfolio. It therefore needs only a small excess return to be worth holding.</p>"
               f"<p><b>Test.</b> Without {N_[i]} the highest Sharpe ratio is {tall(Su, 3)}. With it the ratio is {tall(ST, 3)}.</p>"
               f"<p><b>Classic error.</b> Ranking the {hv} by their own Sharpe ratio and leaving out the last one. That is right only when you can hold just one of them.</p>"
               "<p><b>Remember:</b> judge an asset by what it does to the portfolio.</p>")
        kr = [f"Says that the contribution to the portfolio counts, not the {ett} on its own (1 p)", "Says that a low correlation or covariance with the others lowers the risk of the mix (1 p)",
              "Says that the Sharpe ratio of the whole mix can rise although the excess return is small (1 p)"]
    else:                                                    # «short»
        i = min(range(n), key=lambda z: T_[z])
        andre = [z for z in range(n) if z != i]
        uten = _norm(_los([[D.M[p][z] for z in andre] for p in andre], [D.mu[z] for z in andre]))
        fullt = [0.0] * n
        for z, x in zip(andre, uten):
            fullt[z] = x
        eU, vU, sU, SU = D.p(fullt)
        beta = _dot(D.M[i], fullt) / vU
        krav = beta * (eU - D.rf)
        # Teorien: vekten er negativ akkurat når verdipapiret betaler mindre enn β mot resten krever.
        if (krav > D.mu[i]) != (T_[i] < 0):
            raise ValueError("fortegnet på vekten stemmer ikke med kravet")
        j = max(andre, key=lambda z: _korr(D.M, i, z))
        if T_[i] > -0.08 or _korr(D.M, i, j) < 0.4 or egen[j] < egen[i] + 0.03 or T_[j] < 0.3 or krav - D.mu[i] < (0.0008 if D.mnd else 0.004):
            raise Avvis("vil ha et tydelig shortsalg")
        q = (f"<p>A {ett} can have an expected return above the risk-free rate and still get a negative weight in the tangent portfolio. Explain briefly how this is possible.</p>")
        g = (f"<p>From (b): the tangent portfolio has {D.vekter(T_)}. {N_[i]} has E(r) = {_ep(D.E[i])}, against a risk-free rate of {_ep(D.rf)}.</p>")
        kort = (f"<p>{N_[i]} tends to move with {N_[j]}, which has a large weight, but {N_[i]} pays less for that risk. By selling {N_[i]} short you remove some of the common risk and can hold more of {N_[j]}. A return above "
                f"r<sub>f</sub> is not enough. It must also be high enough for the risk that the {ett} adds to the mix.</p>")
        los = (f"<p><b>What decides the sign.</b> Take the best mix of the other {hv}. It has an excess return of {pst(eU - D.rf, 2)} and a Sharpe ratio of {tall(SU, 3)}. Then ask whether some {N_[i]} makes it better.</p>"
               f"<p><b>The price of the risk.</b> The beta of {N_[i]} against that mix is {tall(beta, 2)}. To be worth buying, {N_[i]} must pay at least {tall(beta, 2)} × {pst(eU - D.rf, 2)} = {pst(krav, 2)} above "
               f"r<sub>f</sub>. It only pays {_ep(D.E[i])} − {_ep(D.rf)} = {pst(D.mu[i], 2)}. That is too little, so you do the opposite and sell it short.</p>"
               f"<p><b>What the short sale does.</b> {N_[i]} and {N_[j]} have a correlation of {tall(_korr(D.M, i, j), 2)}, but {N_[i]} has a Sharpe ratio of only {tall(egen[i], 3)} on its own, against {tall(egen[j], 3)} for {N_[j]}. A short position in {N_[i]} cancels part of the risk in {N_[j]}. The money you receive goes into the "
               f"{hv} that pay better. The Sharpe ratio rises from {tall(SU, 3)} to {tall(ST, 3)}.</p>"
               f"<p><b>Classic error.</b> Saying that the {ett} must have an expected return below r<sub>f</sub> or a negative correlation. Neither is true here.</p>"
               "<p><b>Remember:</b> the weight is negative when the return is too low for the risk shared with the rest.</p>")
        if abs(rund(rund(beta, 2) * rund((eU - D.rf) * 100, 2), 2) - rund(krav * 100, 2)) > 0.0101 * (1 if D.mnd else 3):
            raise Avvis("viste tall gir et annet krav")
        kr = [f"Says that the {ett} moves with another {ett} in the mix, here {N_[j]}, so they share risk (1 p)", f"Says that it pays too little for that risk compared with {N_[j]} or the rest of the mix (1 p)",
              "Says that the short sale removes common risk or frees money for the better ones, so the Sharpe ratio rises (1 p)"]
    return tekst_del("f", poeng=3, q=q, gitt=g, setninger="Answer in at most four sentences.", kort=kort, losning=los, kriterier=kr)


# ---------------------------------------------------------------------------
# ov-marko2 · Effektiv portefølje, vektgrenser og rådgiverens forslag
# ---------------------------------------------------------------------------
# (hva casen gir, antall, grensene i (c), målet i (a), spørsmålet i (c), nye grenser i (d), investoren i (e), forslaget i (f))
MARKO2 = [
    ("kov", 3, (0.0, 0.5), "mål", "hvorfor", "vid", "A", "ja"), ("matrise", 5, (-0.3, 0.3), "mål", "binder", "trang", "A", "bytt"),
    ("korr", 4, (0.0, 0.4), "risiko", "hvorfor", "mellom", "risiko", "grense"), ("kov", 3, (0.1, 0.5), "mål", "binder", "trang", "A", "minst"),
    ("korr", 4, (-0.1, 0.4), "mål", "hvorfor", "vid", "risiko", "ja"), ("matrise", 4, (-0.2, 0.5), "risiko", "hvorfor", "mellom", "A", "ja"),
    ("kov", 3, (-0.2, 0.6), "risiko", "binder", "mellom", "A", "bytt"), ("korr", 3, (0.0, 0.6), "mål", "hvorfor", "trang", "risiko", "ja"),
    ("matrise", 5, (0.0, 0.3), "mål", "binder", "mellom", "A", "grense"), ("kov", 3, (0.0, 0.6), "risiko", "hvorfor", "vid", "risiko", "minst"),
    ("korr", 4, (0.1, 0.4), "mål", "binder", "trang", "A", "ja"), ("matrise", 5, (-0.2, 0.3), "risiko", "hvorfor", "vid", "A", "bytt"),
]


def _mellom(lo, hi):
    return f"between {_ep(lo)} and {_ep(hi)}"


def _ulik(w, *andre):
    """Sant når w skiller seg tydelig fra alle de andre porteføljene."""
    return all(max(abs(x - y) for x, y in zip(w, v)) > 0.01 for v in andre)


def _hel(svar):
    """Modellsvaret som egen setning i løsningen: «It is lower …» blir «The Sharpe ratio is lower …»."""
    return "The Sharpe ratio" + svar[2:] if svar.startswith("It is ") else svar


def _ved_grensen(D, w, lo, hi):
    """«Rowan is at the upper limit of 50%, while Alder is at the lower limit of 0%.»"""
    ut = []
    for navn, tekst in (([N for N, x in zip(D.navn, w) if x > hi - 1e-7], f"the upper limit of {_ep(hi)}"),
                        ([N for N, x in zip(D.navn, w) if x < lo + 1e-7], f"the lower limit of {_ep(lo)}")):
        if navn:
            ut.append(f"{_liste(navn)} {'is' if len(navn) == 1 else 'are'} at {tekst}")
    return ", while ".join(ut) + "."


def _skyv(T_, lo, hi):
    """Snarveien som ikke virker: flytt vektene til grensene og skaler resten til summen er 1."""
    w = [min(max(x, lo), hi) for x in T_]
    fri = [i for i, x in enumerate(T_) if lo < x < hi]
    rest = 1 - sum(x for i, x in enumerate(w) if i not in fri)
    s = sum(w[i] for i in fri)
    if not fri or abs(s) < 1e-6:
        return None
    w = [w[i] * rest / s if i in fri else w[i] for i in range(len(w))]
    return w if lo - 1e-9 <= min(w) and max(w) <= hi + 1e-9 else None


def _nye_grenser(r, D, slag, lo, hi, C, T_):
    """Grensene i (d) og den beste blandingen under dem. vid: tangentporteføljen er lov igjen. trang: mindre er
       lov enn i (c). mellom: mer er lov enn i (c), men ikke tangentporteføljen."""
    SC, ST = D.p(C)[3], D.p(T_)[3]
    nede = [-1.5, -1, -0.8, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.05, 0.1, 0.15, 0.2]
    oppe = [0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.7, 0.8, 1.0, 1.2, 1.5]
    par = [(a, b) for a in nede for b in oppe if a * D.n < 0.95 and b * D.n > 1.05 and (a, b) != (lo, hi)]
    if slag == "trang":
        par = [(a, b) for a, b in par if lo <= a and b <= hi and any(x < a - 0.01 or x > b + 0.01 for x in C)]
    else:
        par = [(a, b) for a, b in par if a <= lo and b >= hi]
        inne = [(a, b) for a, b in par if all(a + 0.03 <= x <= b - 0.03 for x in T_)]
        ute = [(a, b) for a, b in par if any(x < a - 0.04 or x > b + 0.04 for x in T_)]
        par = sorted(inne, key=lambda g: g[1] - g[0])[:1] if slag == "vid" else ute
    r.shuffle(par)
    for a, b in par:
        w = _beste(D.M, D.mu, a, b)
        S = D.p(w)[3]
        if slag == "vid" and abs(S - ST) < 1e-6:
            return a, b, w, S
        if slag == "trang" and SC - S >= 0.004:
            return a, b, w, S
        if slag == "mellom" and S - SC >= 0.004 and ST - S >= 0.004:
            return a, b, w, S
    raise Avvis("fant ingen gode nye grenser")


@oppgave("ov-marko2", tema="marko", tittel="Limits on the weights and a proposal from an adviser", antall=12, sjanger="tangent",
         kilde="Spring 2025 Q1, Spring 2026 Q1")
@_former(MARKO2)
def _(r, form):
    inn, n, (lo, hi), aform, cform, dform, eform, fform = form
    D = Data(r, inn, n)
    G, T_ = _grunn(D)
    if all(lo <= x <= hi for x in T_):
        raise Avvis("grensene skal bety noe")
    eG, vG, sG, SG = D.p(G)
    eT, vT, sT, ST = D.p(T_)
    C = _beste(D.M, D.mu, lo, hi)
    eC, vC, sC, SC = D.p(C)
    ledig = [i for i, x in enumerate(C) if lo < x < hi]
    if len(ledig) < 2 or any(min(C[i] - lo, hi - C[i]) < 0.02 for i in ledig) or ST - SC < max(0.008, 0.03 * ST):
        raise Avvis("grensene skal bety noe, men ikke bestemme alle vektene")
    _summerer(C)
    ark = D.ark()
    N_, hv, ett, ord_ = D.navn, D.hva, D.ett, ORD[n]
    Hv = D.halv() if inn != "matrise" else None              # bare én trekant av matrisen
    mnd = "monthly " if D.mnd else ""

    case = (f"{D.innledning()}<p>There are no limits on the weights unless a part says so, so you can sell short. When a part uses the risk-free asset, you can both borrow and lend at the risk-free rate. Give weights in "
            f"percent and Sharpe ratios with three decimals. Do not round much in the intermediate steps. Solve the parts marked [EXCEL] in Excel and the rest by hand.</p>")

    # ---- (a) effektiv portefølje
    if aform == "mål":
        steg_ = 0.0005 if D.mnd else 0.005
        kand = [k * steg_ for k in range(1, 60) if eG + (0.001 if D.mnd else 0.01) <= k * steg_ <= max(D.E) + (0.001 if D.mnd else 0.01)
                and abs(k * steg_ - eT) > (0.0004 if D.mnd else 0.005)]
    else:
        steg_ = 0.005 if D.mnd else 0.01
        kand = [k * steg_ for k in range(1, 60) if 1.08 * sG <= k * steg_ <= min(2.2 * sG, max(D.sd)) and abs(k * steg_ / sT - 1) > 0.05]
    if not kand:
        raise Avvis("fant ikke noe godt mål")
    mål = r.choice(kand)
    P = _front(D.M, D.E, **{aform: mål})
    eP, vP, sP, SP = D.p(P)
    if max(abs(x) for x in P) > 1.6:
        raise Avvis("vektene er for store")
    _summerer(P)
    iA = _to(P)
    if aform == "mål":
        sist, siste = T("Standard deviation of the portfolio", sP * 100, "%", rel=0.005, abs=0.051), lambda w, M=D.M: sqrt(_var(M, w)) * 100
        Nb = _effektiv_uten_short(D.M, D.E, mål) if min(P) < 0 else None
        qa = (f"You want an expected {mnd}return of {_ep(mål)}. Find the portfolio of the {ord_} {hv} that gives this return with the lowest risk. What are the weights of {N_[iA[0]]} and {N_[iA[1]]}? What is "
              f"the standard deviation of the portfolio?")
        solver = f"set {ark['s']} to Min by changing {ark['w']}, subject to {ark['sum']} = 1 and {ark['e']} = {_et(mål)}"
        svar = f"The standard deviation is <b>{pst(sP, 2)}</b>."
        kortA = f"σ is {pst(sP, 2)}.</b> Solver sets σ to Min with weights that sum to 1 and E(r) = {_ep(mål)}. The non-negative box is unticked, because you can sell short."
        sjekk = (f"The lowest risk of all is {pst(sG, 2)}, with E(r) = {pst(eG, 2)}. You get more return than that, so the risk must be higher. It is.")
        feilG = f"This is the portfolio with the lowest risk of all. Add the constraint that E(r) equals {_ep(mål)}."
        feilT = f"This portfolio has the highest Sharpe ratio. Here you need the lowest risk with E(r) = {_ep(mål)}."
        husk = "an efficient portfolio has the lowest risk for its expected return."
    else:
        sist, siste = T("Expected return of the portfolio", eP * 100, "%", rel=0.005, abs=0.051), lambda w, M=None: _dot(w, D.E) * 100
        Nb = _risiko_uten_short(D.M, D.E, mål) if min(P) < 0 else None
        qa = (f"You accept a {mnd}standard deviation of {_ep(mål)}. Find the portfolio of the {ord_} {hv} with the highest expected return for this risk. What are the weights of {N_[iA[0]]} and {N_[iA[1]]}? What is "
              f"the expected return of the portfolio?")
        solver = f"set {ark['e']} to Max by changing {ark['w']}, subject to {ark['sum']} = 1 and {ark['s']} = {_et(mål)}"
        svar = f"The expected return is <b>{pst(eP, 2)}</b>."
        kortA = f"E(r) is {pst(eP, 2)}.</b> Solver sets E(r) to Max with weights that sum to 1 and σ = {_ep(mål)}. The non-negative box is unticked, because you can sell short."
        sjekk = (f"The portfolio with the lowest risk has σ = {pst(sG, 2)} and E(r) = {pst(eG, 2)}. You accept more risk than that, so the expected return must be higher. It is.")
        feilG = f"This is the portfolio with the lowest risk of all. Set E(r) to Max with σ equal to {_ep(mål)}."
        feilT = f"This portfolio has the highest Sharpe ratio. Here you need the highest E(r) with σ = {_ep(mål)}."
        husk = "an efficient portfolio has the highest expected return for its risk."
    igjen = "Run it once more from the answer." if aform == "mål" else "Run it again from the answer until the weights stop moving. Solver is less exact with a given σ than in the other parts."
    svA = _vektsvar(D, P, iA, sist, pp=0.3 if aform == "mål" else 0.5)
    fA = [(_lagsvar(D, iA, G, siste(G)), feilG)]
    if Nb:
        fA.append((_lagsvar(D, iA, Nb, siste(Nb)), "You left the non-negative box ticked in Solver. Untick it, because you can sell short."))
    if Hv:
        w = _front(Hv, D.E, **{aform: mål})
        fA.append((_lagsvar(D, iA, w, siste(w, Hv)), "The covariances are only on one side of the diagonal. Fill in both triangles of the matrix."))
    fA.append((_lagsvar(D, iA, T_, siste(T_)), feilT))
    a = tall_del(
        "a", poeng=4, svar=svA, feller=_fsett(svA, fA), q=f"<p><b>[EXCEL]</b> {qa}</p>", kort=f"<p><b>{D.vekter(P)}. {kortA}</p>",
        losning=(f"<p><b>The sheet.</b> {ark['lim']}</p><ol>{ark['bygg']}{ark['vekter']}{ark['mål']}<li>Solver: {solver}. Untick <b>{BOKS}</b>, because you can sell short. Method: GRG Nonlinear. {igjen}</li></ol>"
                 f"<p><b>Answer.</b> The weights are <b>{D.vekter(P)}</b>. {svar}</p><p><b>Check.</b> {sjekk}</p>{NORSK}<p><b>Remember:</b> {husk}</p>"))

    # ---- (b) tangentporteføljen
    iB = _to(T_)
    svB = _vektsvar(D, T_, iB, T("Sharpe ratio", ST, "", rel=0.005, abs=0.0015))
    w0, S0 = _uten_rf(D, T_)
    fB = [(_lagsvar(D, iB, G, SG), "This is the portfolio with the lowest risk. Set the Sharpe ratio to Max in Solver."),
          (_lagsvar(D, iB, P, SP), "These are the weights from (a). Remove the extra constraint and set the Sharpe ratio to Max.")]
    if min(T_) < 0:
        w = _beste(D.M, D.mu, 0, 9)
        fB.append((_lagsvar(D, iB, w, D.p(w)[3]), "You left the non-negative box ticked in Solver. Untick it, because you can sell short."))
    if Hv:
        w = _norm(_los(Hv, D.mu))
        fB.append((_lagsvar(D, iB, w, _dot(w, D.mu) / sqrt(_var(Hv, w))), "The covariances are only on one side of the diagonal. Fill in both triangles of the matrix."))
    fB += [(_lagsvar(D, iB, w0, S0), "You maximised E(r)/σ. Subtract the risk-free rate from E(r) first."),
           ([None, None, eT / sT], "You did not subtract the risk-free rate in the Sharpe ratio.")]
    per = (eT - D.rf) / vT
    for m, c_ in zip(D.mu, _gang(D.M, T_)):
        _lik(m / c_, per, "meravkastning per kovarians", 1e-7)
    b = tall_del(
        "b", poeng=4, svar=svB, feller=_fsett(svB, fB), selvstendig=True,
        q=(f"<p><b>[EXCEL]</b> You can now combine the {hv} with the risk-free asset. Find the mix of the {ord_} {hv} with the highest Sharpe ratio, the tangent portfolio. What are the weights of {N_[iB[0]]} and "
           f"{N_[iB[1]]}? What is the Sharpe ratio?</p>"),
        kort=(f"<p><b>{D.vekter(T_)}. The Sharpe ratio is {tall(ST, 3)}.</b> Solver sets the Sharpe ratio to Max with weights that sum to 1. E(r) = {pst(eT, 3)} and σ = {pst(sT, 3)}, so the ratio is "
              f"{D.sharpetekst(T_)}.</p>"),
        losning=(f"<p>With a risk-free asset every mix of {hv} gives a straight line that starts in r<sub>f</sub>. The Sharpe ratio is its slope. The tangent portfolio gives the steepest line, so every risk-averse investor "
                 f"wants it.</p><ol><li>{ark['hvor']} Save the old weights somewhere else, because Solver writes over them. Type {ark['start']} in {ark['w']} again.</li><li>Remove the extra constraint from "
                 f"(a). Solver: set {ark['S']} to Max by changing {ark['w']}, subject to {ark['sum']} = 1. Keep the non-negative box unticked.</li><li>Run Solver once more from the answer to see that nothing moves.</li></ol>"
                 f"<p><b>Answer.</b> The weights are <b>{D.vekter(T_)}</b>. The Sharpe ratio is {D.sharpetekst(T_)} = <b>{tall(ST, 3)}</b>.</p>"
                 f"<p><b>Check.</b> In the tangent portfolio every {ett} has the same excess return per unit of covariance with the portfolio. Divide E(r) − r<sub>f</sub> by the numbers from "
                 f"<code>=MMULT(<wbr>{ark['w']},<wbr>{ark['M']})</code>. You get {tall(per, 2)} for all {ord_}.</p>"
                 f"<p><b>Classic error.</b> Keeping the constraint from (a). The mix then has the {'return' if aform == 'mål' else 'risk'} from (a), but not the highest Sharpe ratio.</p>"
                 "<p><b>Remember:</b> best mix with a risk-free asset means Sharpe ratio to Max.</p>"))

    # ---- (c) grenser på vektene
    a1 = max(ledig, key=lambda i: abs(C[i]))
    a2 = max((i for i in range(n) if i != a1), key=lambda i: (abs(C[i]), -i))
    iC = sorted([a1, a2])
    svC = _vektsvar(D, C, iC, T("Sharpe ratio", SC, "", rel=0.005, abs=0.0015))
    fC, brukt = [(_lagsvar(D, iC, T_, ST), "This mix breaks the limits. Add both limits as constraints in Solver.")], [C, T_]
    for w, tekst in ((_beste(D.M, D.mu, -9, hi), f"You only used the upper limit. No weight can be below {_ep(lo)} either."),
                     (_beste(D.M, D.mu, lo, 9), f"You only used the lower limit. No weight can be above {_ep(hi)} either."),
                     (_beste(D.M, D.mu, 0, hi) if lo < 0 else None, f"Your weights stop at 0%, but the rule allows weights down to {_ep(lo)}. Add that lower limit in Solver."),
                     (_skyv(T_, lo, hi), "You moved the weights to the limits by hand and scaled the others. The best mix is then a different one, so run Solver with the limits.")):
        if w and _ulik(w, *brukt):
            fC.append((_lagsvar(D, iC, w, D.p(w)[3]), tekst))
            brukt.append(w)
    binder = _ved_grensen(D, C, lo, hi)
    ute = [i for i in range(n) if not lo <= T_[i] <= hi]
    utetekst = _liste([f"{_v(T_[i])} in {N_[i]}" for i in ute])
    if cform == "hvorfor":
        spC = "Is it higher or lower than in (b)? Explain briefly why."
        leddC = "Is the Sharpe ratio higher or lower than in (b)? Why?"
        svarC = (f"It is lower than in (b), {tall(SC, 3)} against {tall(ST, 3)}. The tangent portfolio has {utetekst}, which breaks the limits. Limits take mixes away and add none, so they can never raise the highest Sharpe "
                 f"ratio.")
        krC = ["Says that the Sharpe ratio is lower than in (b) (1 p)", "Explains why: the tangent portfolio breaks the limits. Limits remove mixes and add none, so the maximum cannot rise (1 p)"]
    else:
        spC = f"Which {hv} are at a limit? Explain briefly what limits can do to the highest Sharpe ratio."
        leddC = f"Which {hv} are at a limit? What can limits do to the highest Sharpe ratio?"
        svarC = (f"{binder} Limits take mixes away and add none, so they can lower the highest Sharpe ratio or leave it unchanged, but never raise it. Here it falls from {tall(ST, 3)} to {tall(SC, 3)}, because the "
                 f"tangent portfolio is no longer allowed.")
        krC = [f"Says which {hv} are at a limit: {binder[:-1]} (1 p)", "Explains that limits can only lower the highest Sharpe ratio or leave it unchanged, because they remove mixes and add none (1 p)"]
    c = blandet_del(
        "c", poeng=5, tall_poeng=3, svar=svC, feller=_fsett(svC, fC), tekst_ledd=leddC, setninger="Answer the text part in at most three sentences.",
        q=(f"<p><b>[EXCEL]</b> A new rule says that each weight in the mix of {hv} must be {_mellom(lo, hi)}. Find the mix with the highest Sharpe ratio under this rule. What are the weights of {N_[iC[0]]} and "
           f"{N_[iC[1]]}? What is the Sharpe ratio? {spC}</p>"),
        gitt=f"<p>From (b): without limits the highest Sharpe ratio is {tall(ST, 3)}. The tangent portfolio has {D.vekter(T_)}.</p>",
        kort=f"<p><b>{D.vekter(C)}. The Sharpe ratio is {tall(SC, 3)}.</b> {svarC}</p>",
        losning=(f"<ol><li>{ark['hvor']} Save the weights from (b) somewhere else. Type {ark['start']} in {ark['w']} again.</li><li>Solver: set {ark['S']} to Max by changing {ark['w']}, subject to {ark['sum']} = 1.</li>"
                 f"<li>Add two constraints: {ark['w']} ≤&nbsp;{_et(hi)} and {ark['w']} ≥&nbsp;{_et(lo)}. "
                 + ("The non-negative box does not matter now. It only sets a limit of 0% for weights that have no lower limit of their own." if lo < 0 else "The non-negative box does not matter now, because no weight can be negative anyway.") +
                 f"</li></ol><p><b>Answer.</b> The weights are <b>{D.vekter(C)}</b>. The Sharpe ratio is {D.sharpetekst(C)} = <b>{tall(SC, 3)}</b>.</p>"
                 f"<p><b>What the limits do.</b> {_hel(svarC)}</p>" + (f"<p>{binder}</p>" if cform == "hvorfor" else "") +
                 f"<p><b>Check.</b> No weight is outside the limits and the sum is 100%. Start Solver from other weights too. The answer is the same.</p>"
                 f"<p><b>Classic error.</b> Moving the weights from (b) to the limits by hand. When one weight is stopped, the best values of the others change too.</p>"
                 "<p><b>Remember:</b> a limit lowers the highest Sharpe ratio or leaves it unchanged. It never raises it.</p>"),
        kriterier=krC)

    # ---- (d) nye grenser, uten Solver
    lo2, hi2, W2, S2 = _nye_grenser(r, D, dform, lo, hi, C, T_)
    gittD = (f"<p>From (b): the tangent portfolio has {D.vekter(T_)}. Its Sharpe ratio is {tall(ST, 3)}.</p><p>From (c): with weights {_mellom(lo, hi)} the best mix has {D.vekter(C)}. Its Sharpe ratio is "
             f"{tall(SC, 3)}.</p>")
    brudd = lambda w: _liste([f"{_v(x)} in {N_[i]}" for i, x in enumerate(w) if x < lo2 - 1e-9 or x > hi2 + 1e-9])  # noqa: E731
    if dform == "vid":
        kortD = (f"<p>It is the same as in (b), {tall(ST, 3)}, so it is higher than in (c). All weights in the tangent portfolio are {_mellom(lo2, hi2)}. The best mix of all is therefore allowed again. Limits that do not bind "
                 f"cost nothing.</p>")
        losD = (f"<p><b>Compare with (b).</b> The tangent portfolio has the highest Sharpe ratio of all mixes. Its smallest weight is {_v(min(T_))} and its largest is {_v(max(T_))}. Both are {_mellom(lo2, hi2)}, so the tangent "
                f"portfolio is allowed.</p><p><b>The answer.</b> No mix can beat the tangent portfolio. The highest Sharpe ratio is therefore {tall(ST, 3)}, the same as in (b).</p>"
                f"<p><b>Compare with (c).</b> The old limits stopped {utetekst}. The new ones do not. The ratio rises from {tall(SC, 3)} to {tall(ST, 3)}.</p>")
        krD = ["Says that the highest Sharpe ratio is the same as in (b) and higher than in (c) (1 p)", "Says that all weights of the tangent portfolio are inside the new limits (1 p)", "Explains that limits that do not bind do not change the best mix (1 p)"]
        feilD = "Saying that any limit must cost something. A limit only matters when the best mix breaks it."
        huskD = "first check whether the tangent portfolio is inside the limits."
    elif dform == "trang":
        kortD = (f"<p>It is lower than in (c), so it is also lower than in (b). The new limits are tighter: every mix that is allowed now was allowed in (c) too. The best mix from (c) has {brudd(C)}, which is no longer allowed. "
                 f"With fewer mixes to choose from the maximum cannot rise.</p>")
        losD = (f"<p><b>Compare the limits.</b> Weights {_mellom(lo2, hi2)} are always {_mellom(lo, hi)} too. The new rule therefore only removes mixes.</p>"
                f"<p><b>Does it remove the best one?</b> The best mix from (c) has {brudd(C)}. That breaks the new limits. There is only one best mix, so all the others have a lower Sharpe ratio.</p>"
                f"<p><b>The answer.</b> The highest Sharpe ratio is lower than {tall(SC, 3)}. It is also lower than {tall(ST, 3)} in (b).</p>")
        krD = ["Says that the highest Sharpe ratio is lower than in (c) and therefore also lower than in (b) (1 p)", "Says that the new limits are tighter, so every mix that is allowed now was also allowed in (c) (1 p)", "Says that the best mix from (c) breaks the new limits (1 p)"]
        feilD = "Only comparing with (b). The tangent portfolio was not allowed in (c) either, so it tells you nothing about the change."
        huskD = "tighter limits lower the maximum when they stop the old best mix."
    else:
        kortD = (f"<p>It is higher than in (c) but lower than in (b). The new limits allow every mix from (c) and more, so the maximum cannot fall. The tangent portfolio has {brudd(T_)}, which is still not allowed. The ratio "
                 f"therefore stays below {tall(ST, 3)}.</p>")
        losD = (f"<p><b>Compare with (c).</b> Weights {_mellom(lo, hi)} are always {_mellom(lo2, hi2)} too. Every mix from (c) is still allowed and new ones are added. The highest Sharpe ratio is at least {tall(SC, 3)}. The old "
                f"limits stopped {_liste([N_[i] for i in range(n) if C[i] in (lo, hi)])}. Some of that is now relaxed, so the ratio rises.</p>"
                f"<p><b>Compare with (b).</b> The tangent portfolio has {brudd(T_)}. That still breaks the limits. No other mix is as good, so the ratio is below {tall(ST, 3)}.</p>")
        krD = ["Says that the highest Sharpe ratio is higher than in (c), or at least as high (1 p)", "Says that it is lower than in (b) (1 p)",
               "Explains why: more mixes are allowed than in (c), but the tangent portfolio still breaks the limits (1 p)"]
        feilD = "Saying that wider limits always give the ratio from (b). They only do when the tangent portfolio is inside them."
        huskD = "wider limits can only raise the maximum. It stops at the tangent portfolio."
    d = tekst_del(
        "d", poeng=3, gitt=gittD, setninger="Answer in at most four sentences.", kort=kortD, kriterier=krD,
        q=(f"<p>The rule changes. Each weight in the mix of {hv} must now be {_mellom(lo2, hi2)}. Do not run Solver again. Is the highest possible Sharpe ratio lower than, equal to or higher than in (b) and in (c)? Explain "
           f"briefly why.</p>"),
        losning=(f"<p>You can answer by comparing which mixes are allowed. A larger set of mixes can never have a lower maximum.</p>{losD}<p><b>Check.</b> A new run of Solver gives {D.vekter(W2)}. The Sharpe ratio is "
                 f"{tall(S2, 3)}.</p><p><b>Classic error.</b> {feilD}</p><p><b>Remember:</b> {huskD}</p>"))

    # ---- (e) investoren med grenser
    j = max(range(n), key=lambda i: (abs(C[i]), i in ledig))
    if eform == "A":
        A = r.choice([4, 5, 6, 8, 10] if D.mnd else [3, 4, 5, 6, 8])
        y = (eC - D.rf) / (A * vC)
        best = max(range(0, 30001), key=lambda m: D.rf + m / 10000 * (eC - D.rf) - 0.5 * A * (m / 10000) ** 2 * vC)
        _lik(best / 10000, y, "y*", 1.5e-4)
        yT = (eT - D.rf) / (A * vT)
        vist = (rund(eC * 100, 3) / 100 - D.rf) / (A * (rund(sC * 100, 3) / 100) ** 2)
        ut = f"({pst(eC, 3)} − {_ep(D.rf)})/({A} × {_et(rund(sC, 5), 0, 5)}²)"
        kode = f"<code>=({ark['e']}-{ark['rf']})/({A}*{ark['v']})</code>"
        hvem = f"An investor with the utility function U = E(r) − 0.5Aσ² and {_A(A)} holds the best mix from (c) and the risk-free asset."
        regel = "y<sup>*</sup> = [E(r<sub>C</sub>) − r<sub>f</sub>]/(Aσ<sub>C</sub>²), where C is the mix from (c)"
        egne = [([(eC - D.rf) / (A * sC) * 100, None, None], "You divided by σ instead of σ². Use the variance cell."),
                ([eC / (A * vC) * 100, None, None], "You did not subtract the risk-free rate."),
                ([2 * y * 100, None, None], "You kept the 0.5 from the utility function. It disappears when you maximise.")]
        rel_ = Y_REL
        hvorfor = "This formula works for any risky mix you have decided to hold. The best share is the excess return divided by A times the variance."
        huskE = "y<sup>*</sup> depends on the mix you hold. New limits give a new mix and a new share."
    else:
        kand = [k * (0.005 if D.mnd else 0.01) for k in range(4, 30)]
        kand = [k for k in kand if 0.4 <= k / sC <= 1.5 and abs(k / sC - 1) > 0.05]
        if not kand:
            raise Avvis("fant ingen god risiko")
        sm = r.choice(kand)
        y, yT = sm / sC, sm / sT
        _lik(sqrt(_var(D.M, [y * x for x in C])), sm, "risikoen i den samlede porteføljen")
        vist = sm / (rund(sC * 100, 3) / 100)
        ut = f"{_ep(sm)}/{pst(sC, 3)}"
        kode = f"<code>={_et(sm)}/{ark['s']}</code>"
        hvem = f"An investor holds the best mix from (c) and the risk-free asset. The total portfolio must have a {mnd}standard deviation of {_ep(sm)}."
        regel = f"The risk-free asset has no risk, so the total σ is y × σ<sub>C</sub>, where C is the mix from (c)"
        egne = [([sC / sm * 100, None, None], "You divided the wrong way. Divide the risk that the investor wants by σ of the mix.")]
        rel_ = 0.005
        hvorfor = f"The risk-free asset has no risk and no covariance with the {hv}. The total σ is therefore the share y in the mix times σ of the mix."
        huskE = "total σ = share in the risky mix × σ of the mix."
    if not 0.3 <= y <= 1.9 or abs(y - 1) < 0.04 or abs(rund(vist * 100, 1) - rund(y * 100, 1)) > 1e-9 or abs(yT / y - 1) < 0.027:
        raise Avvis("andelen er urimelig")
    W = [y * x for x in C]
    _summerer(W + [1 - y])
    svE = [T("Share in the mix from (c)", y * 100, "%", rel=rel_, abs=0.2), T(f"Final weight of {N_[j]}", W[j] * 100, "%", rel=rel_, abs=0.3), _rest(y, rel_)]
    fE = [([yT * 100, yT * T_[j] * 100, (1 - yT) * 100], "You used the tangent portfolio from (b). It breaks the limits. Use the mix from (c).")] + egne + [
        ([None, C[j] * 100, None], "This is the weight inside the mix. Multiply it by the share of the investor."),
        ([None, None, (y - 1) * 100], "The sign is wrong. The risk-free weight is 1 minus the share in the mix.")]
    over = [i for i in range(n) if not lo - 1e-9 <= W[i] <= hi + 1e-9]
    e = tall_del(
        "e", poeng=4, svar=svE, feller=_fsett(svE, fE),
        q=(f"<p><b>[EXCEL]</b> {hvem} The limits hold for the mix, not for the total portfolio. What share of the money should go into the mix? What are the final weights of {N_[j]} and the risk-free asset?</p>"),
        gitt=f"<p>From (c): with weights {_mellom(lo, hi)} the best mix has {D.vekter(C)}. It has E(r) = {pst(eC, 3)} and σ = {pst(sC, 3)}.</p>",
        kort=f"<p><b>{_v(y)} in the mix. The final weights are {_v(W[j])} in {N_[j]} and {_v(1 - y)} in the risk-free asset.</b> {regel}. This gives {ut} = {_v(y)}. Multiply {_v(C[j])} by it. The rest is risk-free.</p>",
        losning=(f"<p>{hvorfor}</p><ol><li>{ark['hvor']} Put the weights from (c) in it again.</li><li>The share in {ark['y']}: {kode}. This is {ut} = <b>{_v(y)}</b>.</li>"
                 f"<li>The final weights in {ark['ny']} are <code>=B{ark['rw']}*$B${ark['rw'] + 7}</code>, copied to the right. {N_[j]} gets {_v(y)} × {_v(C[j])} = <b>{_v(W[j])}</b>.</li>"
                 f"<li>The risk-free weight is <code>=1-{ark['y']}</code>, which is <b>{_v(1 - y)}</b>.</li></ol>"
                 + _tab([""] + N_ + ["Risk-free"], [["The mix from (c)"] + [_v(x) for x in C] + ["0%"], ["Final weights"] + [_v(x) for x in W] + [_v(1 - y)]])
                 + (f"<p>The risk-free weight is negative, so the investor borrows {_v(y - 1)} of the wealth.</p>" if y > 1 else f"<p>The risk-free weight is positive, so the investor lends {_v(1 - y)} of the wealth.</p>")
                 + (f"<p>The final {'weight' if len(over) == 1 else 'weights'} of {_liste([N_[i] for i in over])} {'is' if len(over) == 1 else 'are'} outside the limits. That is allowed, because the limits only hold for the "
                    f"mix.</p>" if over else "")
                 + f"<p><b>Check.</b> The final weights sum to 100%. The total σ is {_v(y)} × {pst(sC, 3)} = {pst(y * sC, 2)}."
                 + ("" if eform == "A" else " That is what the investor wants.") + "</p>"
                 f"<p><b>Classic error.</b> Using the tangent portfolio from (b). It breaks the limits, so this investor cannot hold it.</p><p><b>Remember:</b> {huskE}</p>"))

    # ---- (f) rådgiverens forslag
    f = _forslag(r, D, fform, G, T_, C, (lo, hi))
    return ovelse(case, [a, b, c, d, e, f])


def _forslag(r, D, slag, G, T_, C, grenser):
    """Leddet «kan disse vektene være optimale?». Den risikable delen må ha de samme forholdene som tangentporteføljen."""
    N_, n, hv = D.navn, D.n, D.hva
    eT, vT, sT, ST = D.p(T_)
    if slag == "ja":
        mix = T_
    elif slag == "minst":
        mix = G
    elif slag == "grense":
        mix = C
    else:
        par = [(i, j) for i in range(n) for j in range(i) if 0.12 <= abs(T_[i] - T_[j]) <= 0.7 and min(abs(T_[i]), abs(T_[j])) > 0.05]
        if not par:
            raise Avvis("fant ingen vekter å bytte")
        i, j = r.choice(par)
        mix = list(T_)
        mix[i], mix[j] = T_[j], T_[i]
        byttet = _liste([N_[k] for k in sorted((i, j))])
    em, vm, sm, Sm = D.p(mix)
    if slag != "ja" and (max(abs(x - y) for x, y in zip(mix, T_)) < 0.08 or ST - Sm < 0.01 or Sm < 0.03):
        raise Avvis("forslaget er for likt tangentporteføljen")
    ys = [0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 1.2, 1.25, 1.4, 1.5]
    r.shuffle(ys)
    valgt = None
    for y in ys:                                             # helst et forslag der delingen gir nøyaktig de viste vektene
        W = [rund(y * x * 100, 1) for x in mix]
        A = (eT - D.rf) / (y * vT)
        if abs(sum(W) + 100 - y * 100 - 100) > 1e-9 or not 1.5 <= A <= 14 or max(abs(x) for x in W) > 200:
            continue
        avvik = max(abs(rund(x / y, 1) - rund(z * 100, 1)) for x, z in zip(W, mix))
        if valgt is None or avvik < valgt[0] - 1e-9:
            valgt = (avvik, y, W, A)
    if valgt is None:
        raise Avvis("vektene i forslaget summerer ikke til 100 %")
    avvik, y, W, A = valgt
    delt = [rund(x / y, 1) for x in W]
    vis = lambda x: tall(0 if abs(x) < 0.05 else x, 1) + "%"  # noqa: E731
    if avvik > 0.1001 or abs(sum(delt) - 100) > 1e-9:
        raise Avvis("avrundingen gjør forslaget uklart")
    omtrent = ", apart from rounding" if avvik > 1e-9 else ""
    felles = "Without limits every risk-averse investor holds the tangent portfolio and the risk-free asset. The value of A only decides how much goes into each."
    if slag == "ja":
        kort = (f"<p>Yes. Divided by their sum, {_ep(y)}, the weights of the {hv} are {_liste([vis(x) for x in delt])}, which is the tangent portfolio{omtrent}. Without limits every risk-averse investor holds that mix together with "
                f"the risk-free asset. The value of A only decides the share in each, so some investor chooses exactly this portfolio.</p>")
        dom = (f"The proportions are those of the tangent portfolio{omtrent}. The proposal can be optimal. The share {_ep(y)} fits an investor with A = [E(r<sub>T</sub>) − r<sub>f</sub>]/(yσ<sub>T</sub>²) = "
               f"({pst(eT, 3)} − {_ep(D.rf)})/({_et(y)} × {_et(rund(sT, 5), 0, 5)}²) = {tall(A, 1)}.")
        if abs((rund(eT * 100, 3) / 100 - D.rf) / (y * rund(sT, 5) ** 2) - A) > 0.02 or abs(A * 10 - round(A * 10)) > 0.45:
            raise Avvis("viste tall gir en annen A")
        kr1, kr3 = "Says that the proposal can be optimal (1 p)", "Divides the weights by their sum, or compares their proportions. Finds the same proportions as in the tangent portfolio (1 p)"
        feil = "Saying no because the weights are not the ones from (b). You must divide them by their sum first."
        sjekk = f"The Sharpe ratio of the {hv} in the proposal is {tall(Sm, 3)}, the same as in (b)."
    else:
        hvorfra = {"minst": f"It is the mix with the lowest risk. A careful investor should hold less of the best mix, not another mix.",
                   "grense": f"It is the best mix when each weight must be {_mellom(*grenser)}. Without limits there is a better one.",
                   "bytt": None}[slag] or f"The weights of {byttet} have changed places."
        kort = (f"<p>No. Divided by their sum, {_ep(y)}, the weights of the {hv} are {_liste([vis(x) for x in delt])}, but the tangent portfolio has {_liste([_v(x) for x in T_])}. Without limits every risk-averse investor holds the "
                f"tangent portfolio together with the risk-free asset. The value of A only decides the share in each, so no value of A gives these proportions.</p>")
        dom = f"The proportions are not those of the tangent portfolio. No value of A makes the proposal optimal. {hvorfra}"
        kr1, kr3 = "Says that the proposal cannot be optimal (1 p)", "Divides the weights by their sum, or compares their proportions. Finds other proportions than in the tangent portfolio (1 p)"
        feil = "Saying yes because the weights sum to 100%. All portfolios do that. The proportions decide."
        eN = D.rf + ST * y * sm
        sjekk = (f"The Sharpe ratio of the {hv} in the proposal is {tall(Sm, 3)}, against {tall(ST, 3)} for the tangent portfolio. The proposal has σ = {pst(y * sm, 2)} and E(r) = {pst(D.rf + y * (em - D.rf), 2)}. With the same "
                 f"risk the tangent portfolio and the risk-free asset give {pst(eN, 2)}.")
    q = (f"<p>There are no limits on the weights any more. An adviser shows this total portfolio to an investor with the utility function U = E(r) − 0.5Aσ²:</p>"
         + _tab([""] + N_ + ["Risk-free"], [["Weight"] + [vis(x) for x in W] + [_ep(1 - y)]])
         + "<p>Can it be the optimal portfolio for some value of A? Explain why.</p>")
    los = (f"<p><b>The rule.</b> {felles} In an optimal portfolio the {hv} must therefore have the same proportions as in the tangent portfolio.</p>"
           f"<ol><li>The weights of the {hv} sum to 100% − {_ep(1 - y) if y < 1 else '(' + _ep(1 - y) + ')'} = {_ep(y)}.</li><li>Divide each weight by {_ep(y)}. Compare with the tangent portfolio:</li></ol>"
           + _tab([""] + N_, [[f"Proposal, divided by {_ep(y)}"] + [vis(x) for x in delt], ["Tangent portfolio"] + [_v(x) for x in T_]])
           + f"<p><b>Answer.</b> {dom}</p><p><b>Check.</b> {sjekk}</p><p><b>Classic error.</b> {feil}</p><p><b>Remember:</b> A decides the amount in the risk-free asset, not the proportions of the {hv}.</p>")
    return tekst_del("f", poeng=4, q=q, gitt=f"<p>From (b): the tangent portfolio has {D.vekter(T_)}.</p>", setninger="Answer in at most four sentences.", kort=kort, losning=los,
                     kriterier=[kr1, "Says that every risk-averse investor holds the tangent portfolio and the risk-free asset when there are no limits (1 p)", kr3,
                                "Says that the value of A only decides the share in the risk-free asset (1 p)"])
