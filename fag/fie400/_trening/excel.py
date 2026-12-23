# -*- coding: utf-8 -*-
"""Flyt FIE400, Excel-delen av temaene «marko» og «sim» (prefiks marko-xl- og sim-xl-).
   Oppgave 1 på våreksamen løses med Solver. Her øver han på alt som kan tas uten Excel foran seg:
   formelen i cellen, oppsettet i Solver, feilsøking, å lese en utskrift og å regne videre fra vektene.
   Kontrakten er docs/fie400-forfatterspek.md § 7.

   Familier med tekstsvar
     marko-xl-formel   hvilken formel hører hjemme i cellen
     marko-xl-solver   målcelle, endringsceller og bibetingelser for en eksamenstekst
     marko-xl-feil     Solver gir et rart svar: hva er årsaken
     marko-xl-celle    én formel i arket er gal: hvilken celle
     marko-xl-sjekk    kan vektene være optimale (hjelperaden, komplett portefølje)
     sim-xl-formel     de ti stegene i indeksmodellen som formler
   Familier med tallsvar
     marko-xl-videre   fra Solver-vektene til y*, endelige vekter og kroner
     marko-xl-tangent  tangentvekter for to aktiva som fasit på et Solver-svar
     marko-xl-ar       månedstall og årstall, også målet for σ i Solver
     marko-xl-utvalg   utvalgskovarians (n − 1) mot ToolPak og .P-funksjonene (n)
     sim-xl-tall       neste celle i arket for indeksmodellen
   Blandet
     marko-xl-grense   lese kjøringer med og uten vektgrenser

   Arket ser likt ut i alle familiene og i sjangeren 03-excel: navn i rad 2, E(r) i rad 3, σ i rad 4,
   kovariansmatrisen fra rad 5, r_f, vektene, summen, E(r_P), hjelperaden, variansen, σ_P, Sharpe, A og y*.
   Det er rekkefølgen i løsningsfilene fra våren 2025 og 2026. Tabellen har rammen fra Excel rundt seg
   (bokstavene i første rad, radnumrene i første kolonne). Limt inn i celle A1 havner da hvert tall på
   adressen teksten bruker.

   Hintene kan ikke bruke celleadresser fra rad 11 og nedover, for tallene står i alternativene. De sier
   «the weights row» i stedet.
"""
from trening_lib import *  # noqa: F401,F403
from itertools import product as _alle

KJERNE = {"marko-xl-formel", "marko-xl-solver", "marko-xl-videre", "sim-xl-tall"}
TOPP = {"marko-xl-solver"}
NAVN = {}

ORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
AKSJER = ["Alta", "Brim", "Elva", "Fonn", "Lyng", "Mira", "Rein", "Skog", "Tind", "Vard"]
VEKT = dict(rel=0.002, abs=0.0006)                          # andeler, vekter, y* og Sharpe-rater
PROSENT = dict(skala=100, enhet="%", rel=0.002, abs=0.051)  # brøk i koden, prosent i feltet


# ---------------------------------------------------------------- tall og tekst
def _pct(x, d=3):
    """Brøk til prosent uten flyttallsstøy: 0.015861 → «1.586%»."""
    return tall(round(x * 100, 9), d) + "%"


def _ep(x, mind=0, maxd=4):
    """Prosent i korteste eksakte form: 0.05 → «5%», 0.018 → «1.8%»."""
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


def _nok(x, d=0):
    return penger(x, d, "NOK")


def _par(x):
    """Tall inne i et regnestykke: negative tall i parentes."""
    return f"({x})" if x.startswith(MINUS) else x


def _liste(ord_, bind="and"):
    """«Alta, Brim and Elva» uten komma foran det siste."""
    return ord_[0] if len(ord_) == 1 else ", ".join(ord_[:-1]) + f" {bind} " + ord_[-1]


def _xl(formel):
    """Formelen slik den skrives i Excel, i løpende tekst."""
    return f"<code>{formel}</code>"


# ---------------------------------------------------------------- valg av tall og feller
def _velg(svar, kand, rel=0.021, mind=0.0, n=3):
    """De n første fellene (verdi, tekst) som ligger langt nok fra svaret og fra hverandre. Tallene avvises
       når en av de gale metodene gir nesten samme svar, for da ville tallfeltet godtatt den."""
    if any(v is not None and abs(v - svar) <= 0.006 * abs(svar) for v, _ in kand):
        raise Avvis("en gal metode gir samme svar")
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
    if vis(svar * (1 + 1e-9)) != vis(svar * (1 - 1e-9)):
        raise Avvis("svaret ligger midt mellom to avrundinger")
    return [R(vis(svar), svar)] + [F(vis(v), t, v) for v, t in feller]


def _bland(r, fast, rest):
    """Fellene i fast først, så resten i tilfeldig rekkefølge."""
    rest = list(rest)
    r.shuffle(rest)
    return list(fast) + rest


def _former(former):
    """Går gjennom formene i rekkefølge, én per variant, så alle er med omtrent like ofte. Tallene trekkes
       på nytt til formen gir en god oppgave. Byggeren lager variantene i rekkefølge, så utfallet er fast."""
    def dek(lag):
        brukt = [0]

        def fn(r):
            form = former[brukt[0] % len(former)]
            siste = None
            for _ in range(400):
                try:
                    sp = lag(r, form)
                    brukt[0] += 1
                    return sp
                except Avvis as e:
                    siste = e
            raise Avvis(f"fant ingen gode tall for formen {form}: {siste}")
        return fn
    return dek


# ---------------------------------------------------------------- lineær algebra
def _prikk(a, b):
    return sum(x * y for x, y in zip(a, b))


def _mv(S, w):
    return [_prikk(rad, w) for rad in S]


def _los(M, b):
    """Løser Mx = b med Gauss-eliminasjon. Avvis når matrisen er singulær."""
    n = len(M)
    A = [[float(v) for v in M[i]] + [float(b[i])] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(A[i][c]))
        if abs(A[p][c]) < 1e-13:
            raise Avvis("singulær matrise")
        A[c], A[p] = A[p], A[c]
        for i in range(c + 1, n):
            f = A[i][c] / A[c][c]
            for j in range(c, n + 1):
                A[i][j] -= f * A[c][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (A[i][n] - sum(A[i][j] * x[j] for j in range(i + 1, n))) / A[i][i]
    return x


def _positiv(S):
    """Kovariansmatrisen må være positivt definitt med litt margin (Cholesky)."""
    n = len(S)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = S[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            if i == j:
                if s <= 0.12 * S[i][i]:
                    return False
                L[i][i] = s ** 0.5
            else:
                L[i][j] = s / L[j][j]
    return True


def _norm(x):
    s = sum(x)
    if abs(s) < 1e-12:
        raise Avvis("vektene summerer til null")
    return [v / s for v in x]


def _tangent(mu, S, rf):
    return _norm(_los(S, [m - rf for m in mu]))


def _minvar(S):
    return _norm(_los(S, [1.0] * len(S)))


def _medgrense(mu, S, rf, lo, hi):
    """Høyeste Sharpe-rate når alle vektene ligger mellom lo og hi (None = ingen grense på den siden).
       Prøver hvert utvalg av vekter som ligger på en grense, løser resten eksakt og tar den beste."""
    n, m, best = len(mu), [x - rf for x in mu], None
    valg = [None] + [b for b in (lo, hi) if b is not None]
    for låst in _alle(valg, repeat=n):
        fast = [(i, b) for i, b in enumerate(låst) if b is not None]
        if len(fast) == n:
            continue
        # min x'Sx når m'x = 1 og x_i = b_i · sum(x) for de låste. Vektene er x / sum(x).
        k = 1 + len(fast)
        M = [[2 * S[i][j] for j in range(n)] + [0.0] * k for i in range(n)] + [[0.0] * (n + k) for _ in range(k)]
        krav = [m] + [[(1.0 if j == i else 0.0) - b for j in range(n)] for i, b in fast]
        for q, rad in enumerate(krav):
            for j in range(n):
                M[n + q][j] = rad[j]
                M[j][n + q] = rad[j]
        try:
            x = _los(M, [0.0] * n + [1.0] + [0.0] * len(fast))[:n]
        except Avvis:
            continue
        s = sum(x)
        if s <= 1e-9:
            continue
        w = [v / s for v in x]
        if (lo is not None and min(w) < lo - 1e-9) or (hi is not None and max(w) > hi + 1e-9):
            continue
        sh = _stat(w, mu, S, rf)[3]
        if best is None or sh > best[0] + 1e-12:
            best = (sh, w)
    if best is None:
        raise Avvis("ingen lovlig portefølje")
    return best[1]


def _stat(w, mu, S, rf):
    """E(r_P), variansen, σ_P og Sharpe-raten."""
    E, v = _prikk(w, mu), _prikk(w, _mv(S, w))
    return E, v, v ** 0.5, (E - rf) / v ** 0.5


def _avrund(w, d=4):
    """Vektene slik de står i arket: d desimaler og sum nøyaktig 1."""
    u = [rund(x, d) for x in w]
    i = max(range(len(u)), key=lambda k: abs(u[k]))
    u[i] = rund(u[i] + 1 - sum(u), d)
    return u


def _marked(r, n, slag, tmin=-0.6, tmax=1.3, svak=False):
    """Forventet avkastning, σ, kovarianser og r_f for n aktiva, slik de står i arket. slag er «år» eller
       «måned». Matrisen er gyldig og tangentvektene ligger mellom tmin og tmax. Med svak=True tjener ett
       aktivum lite og følger de andre tett, så Solver vil selge det short."""
    for _ in range(300):
        if slag == "år":
            sd = r.sample([0.12, 0.14, 0.15, 0.16, 0.18, 0.2, 0.22, 0.24, 0.25, 0.28, 0.3, 0.32, 0.35, 0.38], n)
            mu = r.sample([v / 200 for v in range(9, 31)], n)
            rf, dk = r.choice([0.02, 0.025, 0.03, 0.035]), 4
        else:
            sd = r.sample([v / 1000 for v in range(48, 121, 3)], n)
            mu = r.sample([v / 10000 for v in range(60, 241, 6)], n)
            rf, dk = r.choice([0.002, 0.0025, 0.003]), 5
        b = [r.uniform(0.25, 0.8) * (1 if r.random() < 0.9 else -0.5) for _ in range(n)]
        if svak:
            k = r.randrange(n)
            b = [r.uniform(0.7, 0.85) if i == k else r.uniform(0.45, 0.75) for i in range(n)]
            mu[k] = rund(rf * 1.4, 3 if slag == "år" else 4)
        S = [[rund(sd[i] ** 2, 6) if i == j else rund(b[i] * b[j] * sd[i] * sd[j], dk) for j in range(n)] for i in range(n)]
        if not _positiv(S) or any(S[i][j] == 0 for i in range(n) for j in range(n)):
            continue
        g = _minvar(S)
        if _prikk(g, mu) < rf * 1.3:
            continue
        t = _tangent(mu, S, rf)
        if min(abs(x) for x in t) < 0.03 or max(t) > tmax or min(t) < tmin:
            continue
        if not (0.28 < _stat(t, mu, S, rf)[3] < 0.72 if slag == "år" else 0.11 < _stat(t, mu, S, rf)[3] < 0.36):
            continue
        return dict(mu=mu, sd=sd, S=S, rf=rf, dk=dk, dm=3 if slag == "år" else 4, navn=sorted(r.sample(AKSJER, n)), slag=slag)
    raise Avvis("fant ikke et marked")


# ---------------------------------------------------------------- arket
class _Ark:
    """Adressene i arket for n aktiva. Navnene står i kolonne B, tallene fra C og utover."""
    def __init__(self, n):
        self.n = n
        self.siste = "BCDEFGHIJ"[n]
        rad = dict(navn=2, mu=3, sd=4, kov=5, rf=5 + n)
        for k, navn in enumerate(["w", "sum", "E", "h", "var", "sdP", "S", "A", "y"], 6 + n):
            rad[navn] = k
        self.rad = rad

    def c(self, navn, kol="C"):
        """Én celle: c("E") → «C11»."""
        return f"{kol}{self.rad[navn]}"

    def r(self, navn):
        """Raden for alle aktiva: r("w") → «C9:E9»."""
        return f"C{self.rad[navn]}:{self.siste}{self.rad[navn]}"

    @property
    def kov(self):
        return f"C5:{self.siste}{4 + self.n}"


ETIKETT = {"navn": "", "mu": "E(r)", "sd": "σ", "rf": "r<sub>f</sub>", "w": "Weights", "sum": "Sum of weights",
           "E": "E(r<sub>P</sub>)", "h": "Helper row", "var": "Variance", "sdP": "σ<sub>P</sub>", "S": "Sharpe ratio",
           "A": "A", "y": "y<sup>*</sup>"}


def _ramme(rader, første=2):
    """Regnearktabell med rammen fra Excel. rader: lister av celletekster fra kolonne B. Den første teksten er
       etiketten, resten er tall eller formler."""
    k = max(len(x) for x in rader)
    ut = ["<tr><th></th>" + "".join(f"<th>{b}</th>" for b in "BCDEFGHIJ"[:k]) + "</tr>"]
    for i, rad in enumerate(rader, første):
        celler = [f"<th>{i}</th>", f"<td>{rad[0]}</td>"]
        celler += [f'<td class="n">{x}</td>' for x in rad[1:]] + ["<td></td>"] * (k - len(rad))
        ut.append("<tr>" + "".join(celler) + "</tr>")
    return '<table class="data excel">' + "".join(ut) + "</table>"


def _arkrader(M, w=None, til="kov", spør=None, A=None):
    """Radene i arket fra navnene og ned til og med raden «til». spør er raden der svaret skal stå («?»).
       Tallene under vektene regnes av vektene slik de vises."""
    n, mu, S, rf, d = len(M["mu"]), M["mu"], M["S"], M["rf"], M["dm"]
    rader = [[""] + M["navn"], [ETIKETT["mu"]] + [tall(x, d) for x in mu], [ETIKETT["sd"]] + [tall(x, 3) for x in M["sd"]]]
    rader += [[f"Cov, {M['navn'][i]}"] + [tall(x, 6 if M["slag"] == "måned" else 4) for x in S[i]] for i in range(n)]
    if til == "kov":
        return rader
    rader.append([ETIKETT["rf"], tall(rf, 4 if M["slag"] == "måned" or abs(rund(rf, 3) - rf) > 1e-9 else 3)])
    if til == "rf":
        return rader
    E, v, sd, sh = _stat(w, mu, S, rf)
    dh = 6 if M["slag"] == "måned" else 5
    resten = [("w", [_vt(x) for x in w]), ("sum", [_et(sum(rund(x, 6) for x in w), 0, 4)]), ("E", [tall(E, 5)]),
              ("h", [tall(x, dh) for x in _mv(S, w)]), ("var", [tall(v, 6)]), ("sdP", [tall(sd, 4)]), ("S", [tall(sh, 4)])]
    if A is not None:
        resten += [("A", [_et(A)]), ("y", [tall((E - rf) / (A * v), 4)])]
    for navn, verdier in resten:
        rader.append([ETIKETT[navn]] + (["?"] + [""] * (len(verdier) - 1) if navn == spør else verdier))
        if navn == til:
            return rader
    return rader


def _vt(x):
    """En vekt i arket: «0.25» når den er rund, ellers fire desimaler."""
    return _et(x, 2, 4)


def _avr(vist, mål=1):
    """Tillegget til «add up to 1» når tallene slik de vises, gir 0.9999 eller 1.0001."""
    s = sum(round(float("".join(c for c in x.replace("−", "-") if c in "-.0123456789")) * 10 ** 6) for x in vist)
    return "" if s == round(mål * 10 ** 6) else ", apart from rounding"


def _tab(hode, rader, klasse="data"):
    """Vanlig tabell: første kolonne er tekst, resten er tall."""
    def rad(celler, tagg):
        return "<tr>" + "".join(f'<{tagg}{" class=" + chr(34) + "n" + chr(34) if i else ""}>{c}</{tagg}>' for i, c in enumerate(celler)) + "</tr>"
    return f'<table class="{klasse}"><thead>' + rad(hode, "th") + "</thead><tbody>" + "".join(rad(x, "td") for x in rader) + "</tbody></table>"


def _snudd(hode, rader):
    """Tabellen på høykant: én rad per aksje og én kolonne per kjøring. Da er den smal nok for telefonen."""
    return _tab([hode[0]] + [x[0] for x in rader], [list(k) for k in zip(hode[1:], *[x[1:] for x in rader])])


def _kart(rader):
    """Hva cellene holder: to kolonner med tekst."""
    return ('<table class="data"><thead><tr><th>Cell</th><th>Holds</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rader) + "</tbody></table>")


# ---------------------------------------------------------------------------
# marko-xl-formel · Hvilken formel hører hjemme i cellen
# ---------------------------------------------------------------------------
H_FORMEL = hjelp3(
    "One cell in the portfolio sheet is empty. Say in words what the cell should hold. Then find the formula that does exactly that.",
    "E(r<sub>P</sub>) = Σ w<sub>i</sub>E(r<sub>i</sub>). Variance = weights × covariance matrix × weights. "
    "Sharpe ratio = (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub>. y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²).",
    "<p><b>Step 1: say it in words.</b> What is the cell called? Which rows does it need? Point at them in the sheet.</p>"
    "<p><b>Step 2: check the shapes.</b> SUMPRODUCT wants two ranges of the same shape and gives one number. MMULT wants a "
    "first range that is as wide as the second one is tall. A row must be turned into a column with TRANSPOSE before it can stand last.</p>"
    "<p><b>Step 3: check the brackets.</b> Excel multiplies and divides from left to right and does both before it adds or "
    "subtracts.</p>"
    "<p><b>Watch out:</b> a formula can return a number and still be wrong. Compare with a rough estimate by hand.</p>")


def _startvekter(r, n):
    """Et første gjett på vektene: ulike, runde og positive."""
    valg = {3: [[0.5, 0.3, 0.2], [0.2, 0.5, 0.3], [0.3, 0.2, 0.5], [0.6, 0.1, 0.3], [0.25, 0.6, 0.15], [0.2, 0.3, 0.5]],
            4: [[0.4, 0.3, 0.2, 0.1], [0.1, 0.4, 0.2, 0.3], [0.3, 0.1, 0.4, 0.2], [0.2, 0.15, 0.25, 0.4]]}
    return r.choice(valg[n])


def _formelsvar(q, riktig, feller, kort, full):
    return sporsmal(q, [R(riktig)] + [F(a, b) for a, b in feller], kort, full)


@familie("marko-xl-formel", tema="marko", antall=10, type="formel", tittel="Excel: which formula goes in the cell", hjelp=H_FORMEL)
@_former(["var", "sharpe", "hjelp", "y", "E", "sd", "kov", "fyll", "var1", "komplett"])
def _(r, form):
    a = _Ark(3)
    slag = r.choice(["år", "måned"])
    M = _marked(r, 3, slag)
    w = _startvekter(r, 3)
    E, v, sd, sh = _stat(w, M["mu"], M["S"], M["rf"])
    h = _mv(M["S"], w)
    d = M["dm"]
    ledd = lambda x, y, dx, dy: " + ".join(f"{_et(p, 0, dx)} × {_par(tall(q_, dy))}" for p, q_ in zip(x, y))
    tid = "The numbers are annual." if slag == "år" else "The numbers are monthly."
    start = f"<p>Three stocks. {tid} The weights are a first guess, so Solver has not run yet.</p>"

    if form == "E":
        snitt = sum(M["mu"]) / 3
        ulike(E, snitt, rel=0.03)
        q = start + _ramme(_arkrader(M, w, "E", "E")) + f"<p>Which formula gives the expected return of the portfolio in {a.c('E')}?</p>"
        riktig = f"=SUMPRODUCT({a.r('w')}, {a.r('mu')})"
        feller = [(f"=MMULT({a.r('w')}, {a.r('mu')})", "Both ranges are rows. MMULT needs the second one as a column, so Excel answers "
                                                      "#VALUE!."),
                  (f"=AVERAGE({a.r('mu')})", "This is the plain average of the three stocks. It would only be right if all the weights were "
                                             "equal."),
                  (f"=SUMPRODUCT({a.r('w')}, {a.r('sd')})", "This uses the row with the standard deviations. You get a weighted σ, not an "
                                                            "expected return.")]
        kort = (f"<p><b>{_xl(riktig)}.</b> Each weight is multiplied by the expected return in the same column and the products are added: "
                f"{tall(E, 5)}.</p>")
        full = ("<p><b>What the cell holds.</b> The expected return of a portfolio is a weighted average of the expected returns. The weights "
                "are the shares of your money in each stock.</p>"
                f"<p><b>Step 1: find the rows.</b> The weights are in {a.r('w')} and the expected returns in {a.r('mu')}. Both are one row "
                "with three cells.</p>"
                f"<p><b>Step 2: multiply and add.</b> SUMPRODUCT does it in one go: {ledd(w, M['mu'], 4, d)} = {tall(E, 5)}.</p>"
                f"<p><b>Step 3: the matrix version.</b> The official solutions write {_xl(f'=MMULT({a.r('w')}, TRANSPOSE({a.r('mu')}))')}. It "
                "gives the same number. TRANSPOSE turns the returns into a column, which is what MMULT needs.</p>"
                "<p><b>Check.</b> With positive weights the answer lies between the lowest and the highest expected return.</p>"
                "<p><b>Remember:</b> a weighted average is SUMPRODUCT of the weights and the row you want the average of.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "hjelp":
        q = (start + _ramme(_arkrader(M, w, "h", "h"))
             + f"<p>The helper row holds the covariance between each stock and the whole portfolio. Which formula in {a.c('h')} fills the "
               "row for all three stocks?</p>")
        riktig = f"=MMULT({a.r('w')}, {a.kov})"
        feller = [(f"=MMULT({a.kov}, {a.r('w')})", "The order is wrong. The matrix is three columns wide and the weights are only one row tall, "
                                                  "so the shapes do not fit and Excel answers #VALUE!."),
                  (f"={a.r('w')}*{a.r('sd')}^2", "This takes each stock's own variance times its weight. The covariances between the stocks "
                                                 "are left out."),
                  (f"=SUMPRODUCT({a.r('w')}, {a.r('sd')})", "SUMPRODUCT gives one number, not a row. The number is a weighted σ, which ignores "
                                                            "how the stocks move together.")]
        kort = (f"<p><b>{_xl(riktig)}.</b> One row of three weights times a matrix with three rows gives one row of three covariances. Excel "
                "fills the two cells to the right by itself.</p>")
        full = ("<p><b>What the helper row is.</b> The solutions call it the auxiliary calculation. Each cell is the covariance between one "
                "stock and the portfolio you hold. The variance and the check of the optimum both build on it.</p>"
                f"<p><b>Step 1: check the shapes.</b> The weights in {a.r('w')} are 1 row × 3 columns. The matrix in {a.kov} is 3 × 3. MMULT "
                "works when the first range is as wide as the second one is tall. The result is 1 × 3, one number per stock.</p>"
                f"<p><b>Step 2: type it once.</b> Write {_xl(riktig)} in {a.c('h')} and press Enter. The result spills into the next two "
                "cells. In an old Excel you mark all three cells first and finish with Ctrl + Shift + Enter.</p>"
                f"<p><b>Step 3: check the first cell by hand.</b> {ledd(w, [x[0] for x in M['S']], 4, 6 if slag == 'måned' else 4)} = "
                f"{tall(h[0], 6)}.</p>"
                "<p><b>Remember:</b> weights first, matrix second. The other way round gives #VALUE!.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form in ("var", "var1"):
        egen = sum((x * s) ** 2 for x, s in zip(w, M["sd"]))
        ulike(v, egen, _prikk(w, M["sd"]) ** 2, rel=0.03)
        if form == "var":
            q = start + _ramme(_arkrader(M, w, "var", "var")) + f"<p>Which formula gives the variance of the portfolio in {a.c('var')}?</p>"
            riktig = f"=SUMPRODUCT({a.r('h')}, {a.r('w')})"
            feller = [(f"=SUM({a.r('h')})", "The helper row has been weighted once. It must be weighted once more before you add it up."),
                      (f"=SUMPRODUCT({a.r('w')}^2, {a.r('sd')}^2)", "This only counts each stock's own variance. All the covariances are left out, so the "
                                                                    "risk is wrong as soon as the stocks move together."),
                      (f"=SUMPRODUCT({a.r('w')}, {a.r('sd')})^2", "This squares the weighted σ. It is only right if every correlation is 1, so it hides "
                                                                  "the gain from diversification.")]
            kort = (f"<p><b>{_xl(riktig)}.</b> The helper row is the covariance of each stock with the portfolio. Weighted with the weights it gives "
                    f"the variance {tall(v, 6)}.</p>")
            steg = (f"<p><b>Step 1: the helper row.</b> {_xl(f'=MMULT({a.r('w')}, {a.kov})')} has already multiplied the weights into the "
                    "matrix once.</p>"
                    f"<p><b>Step 2: weight it again.</b> {ledd(w, h, 4, 6)} = {tall(v, 6)}. That is what SUMPRODUCT does.</p>"
                    f"<p><b>Step 3: the matrix version.</b> {_xl(f'=MMULT({a.r('h')}, TRANSPOSE({a.r('w')}))')} is what the official solutions "
                    "use. Same number.</p>")
        else:
            q = (start + _ramme(_arkrader(M, w, "E")) + "<p>You want the variance of the portfolio in one cell, without a helper row. Which "
                                                        "formula gives it?</p>")
            riktig = f"=MMULT(MMULT({a.r('w')}, {a.kov}), TRANSPOSE({a.r('w')}))"
            feller = [(f"=MMULT(MMULT({a.r('w')}, {a.kov}), {a.r('w')})", "The last range is a row. MMULT needs a column there, so Excel answers #VALUE!."),
                      (f"=MMULT(TRANSPOSE({a.r('w')}), MMULT({a.r('w')}, {a.kov}))", "A column times a row gives a 3 × 3 table, not one number. The column has "
                                                                                    "to stand last."),
                      (f"=SUMPRODUCT({a.r('w')}^2, {a.r('sd')}^2)", "This only counts each stock's own variance. All the covariances are left out.")]
            kort = (f"<p><b>{_xl(riktig)}.</b> Weights as a row, the matrix and the weights as a column. The result is one number, "
                    f"{tall(v, 6)}.</p>")
            steg = (f"<p><b>Step 1: the inner MMULT.</b> 1 × 3 weights times a 3 × 3 matrix gives 1 × 3: {', '.join(tall(x, 6) for x in h)}. This is the "
                    "helper row, just not shown.</p>"
                    "<p><b>Step 2: the outer MMULT.</b> That row must meet a column with three cells. The weights are a row in the sheet, so "
                    "TRANSPOSE turns them. In an old Excel you finish with Ctrl + Shift + Enter, or the cell shows #VALUE!.</p>"
                    f"<p><b>Step 3: the result.</b> {ledd(w, h, 4, 6)} = {tall(v, 6)}.</p>")
        full = ("<p><b>What the variance is.</b> On the formula sheet it is a double sum: every pair of stocks counts, with both weights and the "
                "covariance. In Excel you never write the pairs out. You multiply the weights into the matrix twice.</p>" + steg +
                f"<p><b>Check.</b> σ<sub>P</sub> = √{tall(v, 6)} = {tall(sd, 4)}. It must be below the weighted average of the three σ's, "
                f"{tall(_prikk(w, M['sd']), 4)}, because the stocks do not move in step.</p>"
                "<p><b>Remember:</b> weights, matrix, weights. The formula must use the weights twice.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "sd":
        q = start + _ramme(_arkrader(M, w, "sdP", "sdP")) + f"<p>Which formula gives the standard deviation of the portfolio in {a.c('sdP')}?</p>"
        riktig = f"={a.c('var')}^0.5"
        ulike(sd, _prikk(w, M["sd"]), sum((x * s) ** 2 for x, s in zip(w, M["sd"])) ** 0.5, rel=0.03)
        feller = [(f"={a.c('var')}^2", "This squares the variance. You need the square root."),
                  (f"=SUMPRODUCT({a.r('w')}, {a.r('sd')})", "A weighted average of the three σ's is only right if all correlations are 1. Diversification "
                                                            "is what makes the true number lower."),
                  (f"=STDEV.S({a.r('sd')})", "This measures how much the three σ's differ from each other. It says nothing about the portfolio.")]
        kort = (f"<p><b>{_xl(riktig)}.</b> The standard deviation is the square root of the variance: √{tall(v, 6)} = {tall(sd, 4)}. "
                f"{_xl('=SQRT(' + a.c('var') + ')')} does the same.</p>")
        full = ("<p><b>What the cell holds.</b> The variance is measured in squared returns. The square root brings it back to the same unit as "
                "the expected return, so you can put the two in a Sharpe ratio.</p>"
                f"<p><b>Step 1: find the variance.</b> It is in {a.c('var')} and already contains all the weights and covariances.</p>"
                f"<p><b>Step 2: take the root.</b> The power 0.5 is the square root: {tall(v, 6)}<sup>0.5</sup> = {tall(sd, 4)}.</p>"
                "<p><b>Step 3: do not take a short cut.</b> You may weight expected returns, but never standard deviations. The weighted average is "
                f"{tall(_prikk(w, M['sd']), 4)}, which is too high.</p>"
                "<p><b>Check.</b> The portfolio's σ must be below the weighted average as long as the weights are positive.</p>"
                "<p><b>Remember:</b> first the variance from the matrix, then the root.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "kov":
        # Eget ark: σ og korrelasjoner er gitt, kovariansmatrisen bygges under.
        i, j = r.choice([(0, 1), (0, 2), (1, 2)])
        navn, s = M["navn"], M["sd"]
        ro = [[1.0 if p == q_ else rund(M["S"][p][q_] / (s[p] * s[q_]), 2) for q_ in range(3)] for p in range(3)]
        if min(abs(ro[p][q_]) for p in range(3) for q_ in range(3)) < 0.1 or abs(ro[i][j]) > 0.9:
            raise Avvis("korrelasjonen er for nær null eller én")
        bok = "CDE"
        mål = f"{bok[j]}{7 + i}"
        rader = [[""] + navn, [ETIKETT["sd"]] + [tall(x, 3) for x in s]]
        rader += [[f"Corr, {navn[p]}"] + [tall(x, 2) for x in ro[p]] for p in range(3)]
        rader += [[f"Cov, {navn[p]}"] + ["?" if (p, q_) == (i, j) else "" for q_ in range(3)] for p in range(i + 1)]
        # Tomme celler over spørsmålstegnet er bare plass til resten av matrisen.
        q = ("<p>You are given standard deviations and correlations. The portfolio formulas need covariances, so you build the "
             f"covariance matrix below.</p>{_ramme(rader)}"
             f"<p>Which formula gives the covariance between {navn[i]} and {navn[j]} in {mål}?</p>")
        ci, cj, cr = f"{bok[i]}3", f"{bok[j]}3", f"{bok[j]}{4 + i}"
        kov = ro[i][j] * s[i] * s[j]
        riktig = f"={cr}*{ci}*{cj}"
        feller = [(f"={ci}*{cj}", "The correlation is missing. This would be the covariance of two stocks that move in perfect step."),
                  (f"={cr}/({ci}*{cj})", "Dividing by the two σ's is how you go from a covariance to a correlation. Here you go the other way."),
                  (f"={cr}*{ci}^2*{cj}^2", "The formula uses standard deviations, not variances. With squares the number becomes far too small.")]
        kort = (f"<p><b>{_xl(riktig)}.</b> Covariance = correlation × σ × σ = {_par(tall(ro[i][j], 2))} × {tall(s[i], 3)} × {tall(s[j], 3)} = "
                f"{tall(kov, 6)}.</p>")
        full = ("<p><b>Why you need it.</b> A correlation is a covariance without units, always between −1 and 1. The matrix formulas for the "
                "variance want the covariances themselves. The rule is not on the formula sheet, so learn it: σ<sub>i,j</sub> = "
                "ρ<sub>i,j</sub>σ<sub>i</sub>σ<sub>j</sub>.</p>"
                f"<p><b>Step 1: find the three numbers.</b> The correlation is in {cr}, the two standard deviations in {ci} and {cj}.</p>"
                f"<p><b>Step 2: multiply.</b> {_par(tall(ro[i][j], 2))} × {tall(s[i], 3)} × {tall(s[j], 3)} = {tall(kov, 6)}.</p>"
                "<p><b>Step 3: fill the matrix.</b> The diagonal is σ squared. Every covariance goes in twice, above and below the diagonal. "
                "MMULT does not accept empty cells.</p>"
                "<p><b>Check.</b> The covariance has the same sign as the correlation and is smaller than the product of the two σ's.</p>"
                "<p><b>Remember:</b> put correlations straight into the variance formula and the risk comes out many times too high.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    # Resten bruker et kort svarark: tangentvektene er funnet og kopiert hit.
    t = _avrund(_tangent(M["mu"], M["S"], M["rf"]))
    Et, vt, sdt, sht = _stat(t, M["mu"], M["S"], M["rf"])
    if not 0.15 < sht < 0.75:
        raise Avvis("urimelig Sharpe-rate")
    Aa = r.choice([2, 3, 4, 5, 6])
    y = (Et - M["rf"]) / (Aa * vt)
    if not 0.4 < y < 2.4 or abs(y - 1) < 0.08:
        raise Avvis("urimelig y*")
    drf = 4 if slag == "måned" or abs(rund(M["rf"], 3) - M["rf"]) > 1e-9 else 3
    if form in ("sharpe", "y"):
        rader = [[""] + M["navn"], ["Weights"] + [_vt(x) for x in t], [ETIKETT["E"], tall(Et, 5)], ["Variance", tall(vt, 6)],
                 [ETIKETT["sdP"], tall(sdt, 4)], [ETIKETT["rf"], tall(M["rf"], drf)]]
        # Regnestykkene under bruker tallene slik de står i arket, så kalkulatoren gir det samme.
        Et, vt, sdt = rund(Et, 5), rund(vt, 6), rund(sdt, 4)
        sht, y = (Et - M["rf"]) / sdt, (Et - M["rf"]) / (Aa * vt)
        if form == "sharpe":
            rader.append(["Sharpe ratio", "?"])
            q = (f"<p>Solver needs a cell with the Sharpe ratio. {tid}</p>{_ramme(rader)}<p>Which formula belongs in C8?</p>")
            riktig = "=(C4-C7)/C6"
            feller = [("=C4-C7/C6", "The bracket is missing. Excel divides first, so you get E(r<sub>P</sub>) minus r<sub>f</sub>/σ<sub>P</sub>."),
                      ("=(C4-C7)/C5", "This divides by the variance. The Sharpe ratio is excess return per unit of standard deviation."),
                      ("=C4/C6", "The risk-free rate is not subtracted. The Sharpe ratio is built on the excess return.")]
            kort = (f"<p><b>{_xl(riktig)}.</b> Excess return over standard deviation: ({tall(Et, 5)} − {tall(M['rf'], drf)})/{tall(sdt, 4)} = "
                    f"{tall(sht, 4)}.</p>")
            full = ("<p><b>What the Sharpe ratio measures.</b> How much expected return you get above the risk-free rate for each unit of risk. The "
                    "portfolio with the highest value is the tangent portfolio, so this is the cell Solver should maximise.</p>"
                    f"<p><b>Step 1: the top.</b> E(r<sub>P</sub>) − r<sub>f</sub> = {tall(Et, 5)} − {tall(M['rf'], drf)} = {tall(Et - M['rf'], 5)}. It needs a "
                    "bracket, or Excel divides before it subtracts.</p>"
                    f"<p><b>Step 2: the bottom.</b> The standard deviation in C6, not the variance in C5.</p>"
                    f"<p><b>Step 3: divide.</b> {tall(Et - M['rf'], 5)}/{tall(sdt, 4)} = {tall(sht, 4)}.</p>"
                    f"<p><b>Check.</b> {'Monthly Sharpe ratios are usually between 0.1 and 0.4' if slag == 'måned' else 'Annual Sharpe ratios are usually between 0.2 and 0.7'}. "
                    "A value above 1 or far below zero means that a cell is wrong.</p>"
                    "<p><b>Remember:</b> r<sub>f</sub> must be in the same unit as the returns. Monthly returns need a monthly r<sub>f</sub>.</p>")
        else:
            rader += [["A", _et(Aa)], [ETIKETT["y"], "?"]]
            q = (f"<p>Solver has found the tangent portfolio. {tid} An investor with U = E(r) − ½Aσ² splits her money between this portfolio and "
                 f"the risk-free asset.</p>{_ramme(rader)}<p>Which formula gives her share in the tangent portfolio in C9?</p>")
            riktig = "=(C4-C7)/(C8*C5)"
            feller = [("=(C4-C7)/(C8*C6)", "This divides by the standard deviation. The formula has σ squared, which is the variance."),
                      ("=(C4-C7)/C8*C5", "The bracket around the bottom is missing. Excel divides by A and then multiplies by the variance."),
                      ("=C4/(C8*C5)", "The risk-free rate is not subtracted. Only the excess return rewards you for risk.")]
            kort = (f"<p><b>{_xl(riktig)}.</b> y<sup>*</sup> = ({tall(Et, 5)} − {tall(M['rf'], drf)})/({_et(Aa)} × {tall(vt, 6)}) = {tall(y, 3)}.</p>")
            full = ("<p><b>What y<sup>*</sup> is.</b> The share of her money in the risky portfolio. The rest, 1 − y<sup>*</sup>, goes to the risk-free asset. "
                    "Above 1 means that she borrows.</p>"
                    f"<p><b>Step 1: the top.</b> Excess return: {tall(Et, 5)} − {tall(M['rf'], drf)} = {tall(Et - M['rf'], 5)}.</p>"
                    f"<p><b>Step 2: the bottom.</b> A × variance = {_et(Aa)} × {tall(vt, 6)} = {tall(Aa * vt, 6)}. Both factors stand under the line, so they "
                    "need a bracket in Excel.</p>"
                    f"<p><b>Step 3: divide.</b> {tall(Et - M['rf'], 5)}/{tall(Aa * vt, 6)} = {tall(y, 3)}. "
                    f"{'She borrows ' + _pct(y - 1, 1) + ' of her wealth.' if y > 1 else 'She keeps ' + _pct(1 - y, 1) + ' in the risk-free asset.'}</p>"
                    "<p><b>Check.</b> Twice the risk aversion gives half the share. If your cell does not behave like that, look at the bracket.</p>"
                    "<p><b>Remember:</b> the variance cell, not the σ cell. This is the most common slip in the whole sheet.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "fyll":
        rader = [[""] + M["navn"], ["Tangent weights"] + [_vt(x) for x in t], [ETIKETT["y"], tall(y, 4)], ["Final weights", "?", "", ""]]
        q = (f"<p>Solver has found the tangent portfolio and you have worked out y<sup>*</sup>. Now you want the final weight of each stock.</p>"
             f"{_ramme(rader)}<p>Which formula can you type in C5 and copy to D5 and E5?</p>")
        riktig = "=$C$4*C3"
        feller = [("=C4*C3", "It is right in C5. Copied to the right it becomes D4 and E4, which are empty, so the other weights turn into zero."),
                  ("=C4*$C$3", "The wrong cell is locked. The weight should move with the column and the share y<sup>*</sup> should stay."),
                  ("=$C$4*$C$3", "Both cells are locked, so all three stocks get the weight of the first one.")]
        final = [y * x for x in t]
        kort = (f"<p><b>{_xl(riktig)}.</b> The dollar signs keep y<sup>*</sup> in place while the weight moves to the next stock: "
                f"{', '.join(tall(x, 3) for x in final)}.</p>")
        full = ("<p><b>What the row should hold.</b> Each stock's share of all her money: y<sup>*</sup> times its weight in the tangent portfolio.</p>"
                f"<p><b>Step 1: the first stock.</b> {tall(y, 4)} × {_par(_vt(t[0]))} = {tall(final[0], 4)}.</p>"
                "<p><b>Step 2: what must move.</b> When you copy one cell to the right, Excel moves every address one column. The weights should move "
                "with it: C3, D3, E3.</p>"
                "<p><b>Step 3: what must stay.</b> There is only one y<sup>*</sup>. Dollar signs lock it: $C$4. Type them yourself. The F keys are blocked on the exam, so F4 does not work there.</p>"
                f"<p><b>Check.</b> The three final weights add up to y<sup>*</sup> = {tall(y, 4)}. The rest, {tall(1 - y, 4)}, is the risk-free asset.</p>"
                "<p><b>Remember:</b> one common number for the whole row gets dollar signs. The row of weights does not.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    # komplett: forventet avkastning på hele formuen, regnet av tallene slik de står i arket
    Et, sdt, y = rund(Et, 5), rund(sdt, 4), rund(y, 4)
    Ec = y * Et + (1 - y) * M["rf"]
    rader = [[ETIKETT["E"], tall(Et, 5)], [ETIKETT["sdP"], tall(sdt, 4)], [ETIKETT["rf"], tall(M["rf"], drf)], [ETIKETT["y"], tall(y, 4)],
             ["E(r<sub>C</sub>)", "?"]]
    ulike(Ec, y * Et, Et + (1 - y) * M["rf"], y * Et + (y - 1) * M["rf"], rel=0.01)
    q = (f"<p>An investor puts y<sup>*</sup> of her money in the tangent portfolio and the rest in the risk-free asset. {tid}</p>{_ramme(rader)}"
         "<p>Which formula gives the expected return on all her money in C6?</p>")
    riktig = "=C5*C2+(1-C5)*C4"
    feller = [("=C5*C2+(C5-1)*C4", "The sign on the risk-free part is turned. Borrowing would add to the return instead of costing interest."),
              ("=C5*C2", "The risk-free part is missing. The money that is not in the tangent portfolio earns interest or costs interest."),
              ("=C5*(C2-C4)", "This is the expected excess return. Add the risk-free rate to get the expected return itself.")]
    kort = (f"<p><b>{_xl(riktig)}.</b> {tall(y, 4)} × {tall(Et, 5)} + ({tall(1 - y, 4)}) × {tall(M['rf'], drf)} = {tall(Ec, 5)}.</p>")
    full = ("<p><b>What the cell holds.</b> Her complete portfolio has two parts: the tangent portfolio with weight y<sup>*</sup> and the risk-free asset "
            "with weight 1 − y<sup>*</sup>. The expected return is the weighted average of the two.</p>"
            f"<p><b>Step 1: the risky part.</b> {tall(y, 4)} × {tall(Et, 5)} = {tall(y * Et, 5)}.</p>"
            f"<p><b>Step 2: the risk-free part.</b> 1 − y<sup>*</sup> = {tall(1 - y, 4)}, times {tall(M['rf'], drf)} = {tall((1 - y) * M['rf'], 5)}. "
            f"{'It is negative because she borrows and pays interest.' if y > 1 else 'It is positive because she lends.'}</p>"
            f"<p><b>Step 3: add.</b> E(r<sub>C</sub>) = {tall(Ec, 5)}. The standard deviation is simply y<sup>*</sup> × σ<sub>P</sub> = {tall(y * sdt, 4)}.</p>"
            f"<p><b>Check.</b> The Sharpe ratio of the complete portfolio is ({tall(Ec, 5)} − {tall(M['rf'], drf)})/{tall(y * sdt, 4)} = "
            f"{tall((Ec - M['rf']) / (y * sdt), 3)}, the same as for the tangent portfolio.</p>"
            "<p><b>Remember:</b> the two weights must add up to 1, also when one of them is negative.</p>")
    return _formelsvar(q, riktig, feller, kort, full)


# ---------------------------------------------------------------------------
# marko-xl-solver · Målcelle, endringsceller, bibetingelser og boksen for en eksamenstekst
# ---------------------------------------------------------------------------
H_SOLVER = hjelp3(
    "Solver needs a goal, the cells it may change and the rules it must keep. The exam text gives you all three in words.",
    "Lowest risk: Min σ. Best mix with a risk-free asset: Max Sharpe ratio. Fixed risk: Max E(r) with σ given. Fixed return: Min σ with "
    "E(r) given. The weights must add up to 1. The box gives every weight a floor of zero, so it is ticked only when short sales are "
    "forbidden.",
    "<p><b>Step 1: the goal.</b> Which number should be as high or as low as possible? Find its cell in the list.</p>"
    "<p><b>Step 2: the changing cells.</b> What does the investor choose? Usually the weights. If the risky mix is already found, it is only the "
    "share in it.</p>"
    "<p><b>Step 3: the constraints.</b> All the money must be placed. Then add one line for every limit in the text, in the same unit as the "
    "sheet.</p>"
    "<p><b>Step 4: the box.</b> May a weight be negative? If yes, the box must be empty.</p>"
    "<p><b>Watch out:</b> the box is ticked every time you open Solver on a new sheet.</p>")

HVA_SOLVER = ("<p><b>What Solver does.</b> It tries new numbers in the changing cells, keeps your constraints and stops when the goal cell cannot get "
              "better. It does not know what a portfolio is. Everything you know about the problem must be in the setup.</p>")

BOKS_AV = ("<p><b>Step 4: the box.</b> Short sales are allowed, so it must be empty. If you leave it ticked, Solver turns every short position into "
           "zero and says that it has found a solution.</p>")


def _oppsett(mål, endre, krav, boks):
    """Ett oppsett på tre linjer: mål og endringsceller, bibetingelser, boksen."""
    return (f"<b>{mål}</b>, change {endre}<br>" + (", ".join(krav) if krav else "No constraints")
            + f"<br>Box {'ticked' if boks else 'not ticked'}")


@familie("marko-xl-solver", tema="marko", antall=10, type="formel", tittel="Excel: set up Solver from the exam text", hjelp=H_SOLVER)
@_former(["begge", "minvar", "mål_sd", "ingen_short", "nytte_y", "tangent", "mål_år", "tak", "mål_E", "nytte_w"])
def _(r, form):
    n = r.choice({"begge": [5, 6], "tak": [4, 5], "ingen_short": [3, 4, 5]}.get(form, [3, 4, 5]))
    a = _Ark(n)
    w, sm, E, var, sd, S = a.r("w"), a.c("sum"), a.c("E"), a.c("var"), a.c("sdP"), a.c("S")
    en = f"{sm} = 1"
    hva = r.choice(["stocks", "funds"])
    kart = [(w, "the weights"), (sm, "the sum of the weights"), (E, "E(r<sub>P</sub>)"), (var, "the variance"), (sd, "σ<sub>P</sub>"),
            (S, "the Sharpe ratio")]
    rad16 = a.rad["A"]
    hvem = ""
    if form == "minvar":
        tekst = "Find the portfolio with the lowest possible risk. Short sales are allowed."
        riktig = _oppsett(f"Min {sd}", w, [en], False)
        feller = [(_oppsett(f"Min {sd}", w, [], False), "Nothing says that all the money must be invested. Solver sets every weight to zero, which has no "
                                                        "risk at all but is no portfolio."),
                  (_oppsett(f"Min {sd}", w, [en], True), "The ticked box gives every weight a floor of zero. Short positions disappear without a warning."),
                  (_oppsett(f"Max {S}", w, [en], False), "This is the tangent portfolio. It accepts more risk because it is paid for it.")]
        kort = (f"<p><b>Minimise the σ cell.</b> The weights change, their sum is fixed at 1 and the box is empty because short sales are allowed.</p>")
        steg = (f"<p><b>Step 1: the goal.</b> “Lowest possible risk” means Min {sd}. Min of the variance in {var} gives the same weights, but its numbers "
                "are so small that Solver may stop too early.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraint.</b> {en}. Without it the safest choice is to invest nothing.</p>" + BOKS_AV
                + "<p><b>Check.</b> At the minimum all the cells in the helper row are equal. If one stock had a lower covariance with the portfolio than "
                  "another, moving money to it would cut the risk.</p>")
        husk = "the expected returns play no part in the minimum-variance portfolio."
    elif form == "tangent":
        tekst = ("Investors can also lend and borrow at the risk-free rate. Find the best portfolio of risky assets for all of them. Short sales are "
                 "allowed.")
        riktig = _oppsett(f"Max {S}", w, [en], False)
        feller = [(_oppsett(f"Max {S}", w, [en], True), "The ticked box gives every weight a floor of zero. The text allows short sales, so this can give a "
                                                        "lower Sharpe ratio than necessary."),
                  (_oppsett(f"Max {E}", w, [en], False), "With short sales the expected return can grow without end. Nothing in this setup holds the risk "
                                                         "back, so Solver never finishes."),
                  (_oppsett(f"Min {sd}", w, [en], False), "This is the minimum-variance portfolio. It ignores the expected returns completely.")]
        kort = ("<p><b>Maximise the Sharpe ratio.</b> With a risk-free asset everyone wants the steepest line, which goes through the tangent "
                "portfolio.</p>")
        steg = (f"<p><b>Step 1: the goal.</b> When investors can lend and borrow, only the slope of the line from r<sub>f</sub> matters. That slope is the "
                f"Sharpe ratio, so the goal is Max {S}.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraint.</b> {en}. The amount in the risk-free asset is decided afterwards with y<sup>*</sup>.</p>" + BOKS_AV
                + "<p><b>Check.</b> Divide each asset's excess return by its cell in the helper row. At the tangent portfolio all the answers are "
                  "equal.</p>")
        husk = "risk aversion is not in this setup. It only decides how much each investor puts in the portfolio."
    elif form == "ingen_short":
        tekst = "Find the tangent portfolio when short sales are not allowed."
        riktig = _oppsett(f"Max {S}", w, [en], True)
        feller = [(_oppsett(f"Max {S}", w, [en], False), "Nothing here stops a weight from going negative."),
                  (_oppsett(f"Max {S}", w, [en, f"{w} &lt;= 1"], False), "A ceiling of 1 is not a floor of 0. One weight can still be negative while "
                                                                        "the others fill up the sum."),
                  (_oppsett(f"Min {sd}", w, [en], True), "The rule on short sales is right, but the goal is the lowest risk. The tangent portfolio has the "
                                                         "best trade-off between return and risk.")]
        kort = "<p><b>Same setup as the ordinary tangent portfolio, but with the box ticked.</b> The box gives every weight a floor of zero.</p>"
        steg = (f"<p><b>Step 1: the goal.</b> The tangent portfolio has the highest Sharpe ratio, so Max {S}.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraint.</b> {en}.</p>"
                f"<p><b>Step 4: the box.</b> No short sales means no negative weights. Tick the box, or write the line {w} &gt;= 0. They do the same.</p>"
                "<p><b>Check.</b> The Sharpe ratio must be equal to or lower than in the run where short sales were allowed. A rule can never make the best "
                "choice better.</p>")
        husk = "tick the box only when the text bans short sales. In every other question it must be empty."
    elif form == "tak":
        # Taket må være så høyt at de andre kan fylle porteføljen alene, (n − 1)t > 1. Ellers er negative vekter umulige
        # og boksen uten virkning.
        t = r.choice([40, 45, 50] if n == 4 else [30, 35, 40])
        tekst = f"Find the tangent portfolio. Short sales are not allowed and you can have at most {t}% in any one of the {hva}."
        g = _et(t / 100)
        riktig = _oppsett(f"Max {S}", w, [en, f"{w} &lt;= {g}"], True)
        feller = [(_oppsett(f"Max {S}", w, [en, f"{w} &lt;= {g}"], False), "The ceiling is there, but nothing stops a weight from going negative."),
                  (_oppsett(f"Max {S}", w, [en, f"{w} &lt;= {t}"], True), f"The weights are fractions, so {t} means {tall(t * 100)}%. The limit is there but "
                                                                         "never does anything."),
                  (_oppsett(f"Max {S}", w, [f"{sm} &lt;= {g}"], True), "The limit is put on the sum. It must hold for each weight. All the money must be "
                                                                      "invested.")]
        kort = (f"<p><b>Two rules, two settings.</b> The ceiling is one extra line, {w} &lt;= {g}. The ban on short sales is the box.</p>")
        steg = (f"<p><b>Step 1: the goal.</b> The tangent portfolio is the highest Sharpe ratio: Max {S}.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraints.</b> {en} and {w} &lt;= {g}. One line covers the whole row, because Solver reads it as a limit on each "
                "cell.</p>"
                "<p><b>Step 4: the box.</b> No short sales, so it stays ticked.</p>"
                f"<p><b>Check.</b> {ORD[n].capitalize()} {hva} at {t}% can hold {n * t}%, so the limits leave room for a full portfolio. If the "
                "answer were below 100%, Solver would find no feasible solution.</p>")
        husk = "write limits in the same unit as the weights: fractions, not per cent."
    elif form == "begge":
        # Gulvet må kunne brytes når bare taket er med: 1 − (n − 1)·tak < −gulv.
        lav, t = r.choice([(25, 40), (20, 40), (30, 50), (40, 40)] if n == 5 else [(25, 35), (20, 30), (30, 30), (30, 40)])
        g, gl = _et(t / 100, 2), _et(lav / 100, 2)
        tekst = (f"You run a mutual fund. The rules say that every weight must be between −{lav}% and +{t}%. Find the portfolio of the {ORD[n]} {hva} "
                 "with the highest Sharpe ratio.")
        riktig = _oppsett(f"Max {S}", w, [en, f"{w} &lt;= {g}", f"{w} &gt;= −{gl}"], False)
        feller = [(_oppsett(f"Max {S}", w, [en, f"{w} &lt;= {g}"], True), "The ticked box rules out every short position. The fund may sell short, only not "
                                                                         "too much."),
                  (_oppsett(f"Max {S}", w, [en, f"{w} &lt;= {g}"], False), "There is a ceiling but no floor. A position could be sold short for more than the "
                                                                          "rules allow."),
                  (_oppsett(f"Max {S}", w, [en, f"{w} &gt;= −{gl}"], False), "There is a floor but no ceiling. One weight could be far too large.")]
        kort = (f"<p><b>Between −{lav}% and +{t}% is two lines.</b> One ceiling and one floor for the whole row of weights. The box stays empty because short "
                "positions are allowed.</p>")
        steg = (f"<p><b>Step 1: the goal.</b> Max {S}.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraints.</b> {en}, {w} &lt;= {g} and {w} &gt;= −{gl}. In Solver you type an ordinary minus sign.</p>"
                "<p><b>Step 4: the box.</b> Leave it empty. It only gives a floor of zero to weights without a floor of their own, so with the last line in "
                "place it does no harm. An empty box is still the safe habit.</p>"
                "<p><b>Check.</b> The Sharpe ratio cannot be higher than without limits. Test the limits in your head too: with five stocks and ±25%, four "
                "stocks at the ceiling already fill the portfolio, so no weight can be negative and the floor never matters. Write it anyway, because the text "
                "asks for it.</p>")
        husk = "never cut the weights by hand afterwards. When one weight is limited, the best size of all the others changes too."
    elif form == "mål_E":
        m = r.choice([7, 8, 9, 10, 11])
        tekst = (f"Find a point on the efficient frontier: the portfolio with an expected return of {m}% and as little risk as possible. The numbers are "
                 "annual and short sales are allowed.")
        g = tall(m / 100, 2)
        riktig = _oppsett(f"Min {sd}", w, [en, f"{E} = {g}"], False)
        feller = [(_oppsett(f"Min {sd}", w, [f"{E} = {g}"], False), "The weights can add up to anything. Solver reaches the return with more or less money "
                                                                    "than you have."),
                  (_oppsett(f"Max {E}", w, [en, f"{sd} = {g}"], False), "The number in the text is an expected return. Here it is put on the standard "
                                                                       "deviation."),
                  (_oppsett(f"Min {sd}", w, [en], False), "The required return is not in the setup. You get the minimum-variance portfolio, whatever it earns.")]
        kort = (f"<p><b>Minimise σ with the return held fixed.</b> The number in the text goes in as a constraint on the E(r<sub>P</sub>) cell: {E} = {g}.</p>")
        steg = (f"<p><b>Step 1: the goal.</b> “As little risk as possible” is Min {sd}.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraints.</b> {en} and {E} = {g}. The target is a rule, not the goal.</p>" + BOKS_AV
                + "<p><b>Check.</b> The σ you get must be higher than for the minimum-variance portfolio. If it is equal, the target was the return of that "
                  "portfolio to begin with.</p>")
        husk = "one of E(r) and σ is the goal, the other one is the constraint. For a whole frontier you change the target and run Solver again."
    elif form == "mål_sd":
        m = r.choice([14, 16, 18, 20, 22])
        tekst = (f"Find the portfolio with the highest expected return among all portfolios with a standard deviation of {m}%. The numbers are annual "
                 "and short sales are allowed.")
        g = tall(m / 100, 2)
        riktig = _oppsett(f"Max {E}", w, [en, f"{sd} = {g}"], False)
        feller = [(_oppsett(f"Max {E}", w, [en], False), "With short sales the expected return can grow without end. Solver answers “The Objective Cell values "
                                                         "do not converge”."),
                  (_oppsett(f"Max {E}", w, [en, f"{var} = {g}"], False), "The number in the text is a standard deviation. This puts it on the variance cell, "
                                                                        "which allows far too much risk."),
                  (_oppsett(f"Min {sd}", w, [en, f"{E} = {g}"], False), "Goal and constraint have changed places. The number in the text is the risk, not the "
                                                                       "return.")]
        kort = f"<p><b>Maximise E(r<sub>P</sub>) with σ held fixed.</b> The number in the text goes in as {sd} = {g}.</p>"
        steg = (f"<p><b>Step 1: the goal.</b> “Highest expected return” is Max {E}.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraints.</b> {en} and {sd} = {g}. The risk must be held, or the goal has no top.</p>" + BOKS_AV
                + "<p><b>Check.</b> The target must be above the σ of the minimum-variance portfolio. If it is below, no portfolio can reach it and Solver finds "
                  "no feasible solution.</p>")
        husk = "“the efficient frontier” is this run, repeated for a few values of σ."
    elif form == "mål_år":
        m = r.choice([18, 20, 21, 24, 27])
        tekst = (f"Find the portfolio with the highest expected return and an annual standard deviation of {m}%. Short sales are allowed.")
        hvem = "<p>The sheet is built on monthly returns, so every cell is monthly.</p>"
        mnd = m / 100 / 12 ** 0.5
        g = tall(mnd, 4)
        ulike(mnd, m / 1200, m / 100, rel=0.03)
        riktig = _oppsett(f"Max {E}", w, [en, f"{sd} = {g}"], False)
        feller = [(_oppsett(f"Max {E}", w, [en, f"{sd} = {tall(m / 1200, 4)}"], False), f"This is {m}% divided by 12. Expected returns are scaled that way, "
                                                                                       "standard deviations are not. The target may be too low for any "
                                                                                       "portfolio."),
                  (_oppsett(f"Max {E}", w, [en, f"{sd} = {tall(m / 100, 2)}"], False), "The annual number is put straight into a monthly sheet. The portfolio "
                                                                                      "gets more than three times the risk you wanted."),
                  (_oppsett(f"Max {E}", w, [en, f"{var} = {g}"], False), "The number is right for the σ cell, but here it is put on the variance.")]
        kort = f"<p><b>{m}%/√12 = {g}.</b> The target must be monthly like the rest of the sheet. It belongs on the σ cell.</p>"
        steg = (f"<p><b>Step 1: the goal.</b> Max {E}.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the target in the right unit.</b> Variances add up over months, so the annual variance is 12 times the monthly one. For the "
                f"standard deviation that is √12: {tall(m / 100, 2)}/{tall(12 ** 0.5, 4)} = {g}. The constraints are {en} and {sd} = {g}.</p>" + BOKS_AV
                + f"<p><b>Check.</b> {g} × √12 = {tall(m / 100, 2)}. This rule is not on the formula sheet, so learn it by heart.</p>")
        husk = "returns × 12, standard deviations × √12. When Solver finds no feasible solution, suspect the unit of the target first."
    elif form == "nytte_y":
        Aa = r.choice([2, 3, 4, 5])
        c = [f"C{rad16 + k}" for k in range(1, 5)]
        kart = [(S, "the Sharpe ratio of the tangent portfolio"), (c[0], "y, the share in the tangent portfolio"),
                (c[1], "E(r<sub>C</sub>) = r<sub>f</sub> + y(E(r<sub>P</sub>) − r<sub>f</sub>)"), (c[2], "σ<sub>C</sub> = yσ<sub>P</sub>"),
                (c[3], f"U = E(r<sub>C</sub>) − ½ × {Aa} × σ<sub>C</sub>²")]
        tekst = (f"An investor with U = E(r) − ½Aσ² has A = {Aa}. She splits her money between the tangent portfolio and the risk-free asset. She can lend "
                 "and borrow. Find the split that is best for her.")
        riktig = _oppsett(f"Max {c[3]}", c[0], [], False)
        feller = [(_oppsett(f"Max {c[3]}", c[0], [f"{c[0]} = 1"], False), "This locks the answer before Solver starts. She may lend or borrow, so y can be "
                                                                          "below or above 1."),
                  (_oppsett(f"Max {S}", c[0], [], False), "The Sharpe ratio of the tangent portfolio does not depend on y. Solver changes the cell and nothing "
                                                          "happens."),
                  (_oppsett(f"Min {c[2]}", c[0], [], False), "The lowest risk is y = 0. All the money goes to the risk-free asset, whatever her utility "
                                                             "function is.")]
        kort = ("<p><b>Maximise her utility by changing y.</b> The mix of risky assets is already found, so y is the only choice left. No constraint is needed: "
                "the rest, 1 − y, goes to the risk-free asset by itself.</p>")
        steg = (f"<p><b>Step 1: the goal.</b> “Best for her” means highest utility: Max {c[3]}.</p>"
                f"<p><b>Step 2: the changing cell.</b> Only y in {c[0]}. Everyone holds the same risky mix, so the weights inside it stay as they are.</p>"
                f"<p><b>Step 3: the constraints.</b> None. The formula in {c[1]} already uses y and 1 − y, so all the money is placed.</p>"
                "<p><b>Step 4: the box.</b> Leave it empty. Here y is positive anyway.</p>"
                "<p><b>Check.</b> The answer must equal the formula y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²). Then you do not need "
                "Solver at all. It is the way out when the utility function has another form than the one on the formula sheet.</p>")
        husk = "first the risky mix with the Sharpe ratio, then the split with the utility."
    else:  # nytte_w
        k = r.choice(["0.2", "0.25", "0.3", "0.4", "0.5"])
        U = f"C{rad16}"
        kart.append((U, f"U = {k}E(r<sub>P</sub>) − σ<sub>P</sub>²"))
        tekst = (f"An investor can only buy the {ORD[n]} {hva}. There is no risk-free asset. She wants the highest value of U = {k}E(r) − σ² and can sell "
                 "short.")
        riktig = _oppsett(f"Max {U}", w, [en], False)
        feller = [(_oppsett(f"Max {S}", w, [en], False), "The tangent portfolio is only best for someone who can combine it with a risk-free asset. She "
                                                         "cannot."),
                  (_oppsett(f"Max {U}", w, [], False), "Nothing makes the weights add up to 1. Solver finds the best positions for some other amount of money "
                                                       "than she has."),
                  (_oppsett(f"Max {U}", w, [en], True), "The ticked box gives every weight a floor of zero, but she can sell short.")]
        kort = ("<p><b>Maximise the utility cell with the weights.</b> Without a risk-free asset the Sharpe ratio is not the goal. The weights must still add "
                "up to 1.</p>")
        steg = (f"<p><b>Step 1: the goal.</b> She wants the highest U, so Max {U}. Type her function in the cell exactly as it is written.</p>"
                f"<p><b>Step 2: the changing cells.</b> The weights in {w}.</p>"
                f"<p><b>Step 3: the constraint.</b> {en}. She has nowhere else to put her money.</p>" + BOKS_AV
                + "<p><b>Check.</b> Her portfolio lies on the efficient frontier, between the minimum-variance portfolio and portfolios with more risk. Her U must be "
                  "at least as high as the U of the tangent portfolio.</p>")
        husk = "a risk-free asset in the text means Sharpe ratio first and y afterwards. No risk-free asset means utility straight on the weights."
    intro = (f"<p>Your sheet for {ORD[n]} {hva} is ready. These are the cells you need.</p>{_kart(kart)}{hvem}"
             f"<p><b>Exam text:</b> {tekst}</p>"
             "<p>The method is GRG Nonlinear. “Box” means Make Unconstrained Variables Non-Negative.</p>")
    q = intro + "<p>Which Solver setup is right?</p>"
    full = HVA_SOLVER + steg + f"<p><b>Remember:</b> {husk}</p>"
    return sporsmal(q, [R(riktig)] + [F(x, y) for x, y in feller], kort, full)


# ---------------------------------------------------------------------------
# marko-xl-feil · Solver gir et rart svar eller en feilmelding: hva er årsaken
# ---------------------------------------------------------------------------
H_FEIL = hjelp3(
    "Something in the sheet or in the setup does not match the exam text. Read the printout as a detective: which number could not have come "
    "from a correct run?",
    "The weights must add up to 1. Weights that run away or all end at zero: a constraint is missing. A weight of exactly zero: something set a "
    "floor. “No feasible solution”: the rules ask for something that no portfolio can do. #VALUE!: a formula met a cell it cannot use.",
    "<p><b>Step 1: read the exam text again.</b> Which weights are allowed? Is there a target? In which unit?</p>"
    "<p><b>Step 2: look at the sum of the weights.</b> It must be one.</p>"
    "<p><b>Step 3: go through the setup line by line.</b> For each line, ask what would happen without it. Then ask which line is not there.</p>"
    "<p><b>Step 4: look at the data.</b> Is every cell in the covariance matrix filled? Do the rows come from the same data and the same kind of "
    "formula?</p>"
    "<p><b>Watch out:</b> “Solver found a solution” only means that it solved the problem you typed. It says nothing about the exam text.</p>")

HVA_FEIL = ("<p><b>How to read a Solver answer.</b> Solver solves exactly what you typed. If the setup is wrong, the answer is a perfect solution to another "
            "problem. The printout nearly always shows it, if you know where to look.</p>")


def _utskrift(M, w, siste="S", d=4):
    """Utskriften etter Solver: vektene per aktivum og nøkkeltallene under."""
    E, v, sd, sh = _stat(w, M["mu"], M["S"], M["rf"])
    n = len(w)
    ut = [["Weight"] + [tall(x, d) for x in w], ["Sum of weights", tall(sum(w), d)] + [""] * (n - 1), [ETIKETT["E"], tall(E, 4)] + [""] * (n - 1),
          [ETIKETT["sdP"], tall(sd, 4)] + [""] * (n - 1)]
    if siste == "S":
        ut.append(["Sharpe ratio", tall(sh, 4)] + [""] * (n - 1))
    if n > 4:
        # Den femte kolonnen havner utenfor skjermen på en telefon. Da ser det ut som vektene ikke gir 1.
        return _tab(["The printout", ""], [[a, tall(x, d)] for a, x in zip(M["navn"], w)] + [x[:2] for x in ut[1:]])
    return _tab([""] + M["navn"], ut)


@familie("marko-xl-feil", tema="marko", antall=11, type="tolkning", tittel="Excel: something is wrong with Solver, find the cause", hjelp=H_FEIL)
@_former(["boks", "konvergerer", "enhet", "nullvekter", "halvmatrise", "gulv", "sumstor", "delt_n", "høyere", "trangt", "tillegg"])
def _(r, form):
    if form == "tillegg":
        n = r.choice([3, 4, 5])
        A = _Ark(n)
        q = (f"<p>You have opened the exam file and typed all the formulas for {ORD[n]} stocks. The Sharpe ratio is in {A.c('S')} and the weights are in "
             f"{A.r('w')}. You open the Data tab, but there is no Solver button.</p><p>What do you do?</p>")
        alt = [R("Open File &gt; Options &gt; Add-ins, choose Excel Add-ins, press Go and tick Solver Add-in"),
               F("Open Insert &gt; Get Add-ins and download Solver from the store", "Solver is installed together with Excel. It is only switched off. On the exam you "
                                                                                 "have no access to a store."),
               F("Use Data &gt; What-If Analysis &gt; Goal Seek, which does the same job", "Goal Seek changes one single cell until another cell hits a number you type. It "
                                                                                          "cannot find a maximum with a whole row of weights."),
               F(f"Type =SOLVER({A.c('S')}, {A.r('w')}) in an empty cell below the sheet", "There is no such function. Solver is a tool with a window of its own, not a "
                                                                                          "formula.")]
        kort = ("<p><b>Solver is an add-in that is switched off.</b> File &gt; Options &gt; Add-ins, then Go next to Excel Add-ins. Tick Solver Add-in and Analysis "
                "ToolPak. Both turn up on the Data tab.</p>")
        full = ("<p><b>Why it is missing.</b> Solver comes with Excel, but Excel does not load it by itself. The exam program starts Excel with standard settings, so you must "
                "switch it on every time, also if you have used it at home the day before.</p>"
                "<p><b>Step 1: open the list.</b> File &gt; Options &gt; Add-ins. At the bottom it says Manage: Excel Add-ins. Press Go.</p>"
                "<p><b>Step 2: tick two boxes.</b> Solver Add-in, which finds the best weights. Analysis ToolPak, which gives you Data Analysis with the tool "
                "Covariance. Press OK.</p>"
                "<p><b>Step 3: test it.</b> Type 1 in A1 and =(A1-2)^2 in B1. Let Solver minimise B1 by changing A1. The answer should be 2.</p>"
                "<p><b>On a Mac at home</b> the list is in another place: Tools &gt; Excel Add-ins.</p>"
                "<p><b>Remember:</b> do this in the minutes before the exam starts. Then a missing button never costs you working time.</p>")
        return sporsmal(q, alt, kort, full)
    slag = "måned" if form in ("enhet", "konvergerer", "delt_n", "halvmatrise") else r.choice(["år", "måned"])
    n = {"gulv": 5, "trangt": 3, "halvmatrise": 3, "sumstor": 3, "nullvekter": 4, "delt_n": 3}.get(form, 4)
    M = _marked(r, n, slag, -1.6, 1.6, svak=True) if form == "gulv" else _marked(r, n, slag)
    mu, S, rf, navn = M["mu"], M["S"], M["rf"], M["navn"]
    fri = _tangent(mu, S, rf)
    tid = "monthly" if slag == "måned" else "annual"

    if form in ("boks", "høyere"):
        if not -0.45 < min(fri) < -0.08 or sum(x < 0 for x in fri) != 1:
            raise Avvis("trenger én tydelig shortposisjon")
        uten = _medgrense(mu, S, rf, 0, None)
        if sum(x < 1e-9 for x in uten) != 1 or min(x for x in uten if x > 1e-9) < 0.05:
            raise Avvis("nøyaktig én vekt skal bli null")
        s1, s2 = _stat(fri, mu, S, rf)[3], _stat(uten, mu, S, rf)[3]
        if s2 > 0.985 * s1:
            raise Avvis("for liten forskjell i Sharpe-raten")
        i = min(range(n), key=lambda k: fri[k])
        if form == "boks":
            q = (f"<p><b>Exam text:</b> Find the tangent portfolio of the four stocks. Short sales are allowed.</p><p>You maximise the Sharpe ratio by "
                 f"changing the weights, with their sum equal to 1. Solver says that it has found a solution. The numbers are {tid}.</p>"
                 f"{_utskrift(M, uten)}<p>What should you check before you hand it in?</p>")
            alt = [R("Whether the box that keeps weights from going negative is ticked"),
                   F("Whether the constraint on the sum of the weights is in the list", "The weights do add up to 1, so that constraint is doing its job."),
                   F("Whether the goal should have been the lowest standard deviation", "The tangent portfolio is the one with the highest Sharpe ratio. The goal "
                                                                                        "was right."),
                   F(f"Nothing. {navn[i]} is simply too weak to be in the best portfolio", "With short sales allowed, a weak stock gets a negative weight. Exactly "
                                                                                           "zero means that something stopped it.")]
            kort = (f"<p><b>The box is still ticked.</b> A weight of exactly 0 is the warning sign. With the box empty, {navn[i]} gets "
                    f"{tall(fri[i], 4)} and the Sharpe ratio rises from {tall(s2, 4)} to {tall(s1, 4)}.</p>")
            full = (HVA_FEIL + f"<p><b>Step 1: find the odd number.</b> {navn[i]} has a weight of exactly 0.0000. When Solver may choose freely, a weight lands on "
                    "some small number, not on zero to the last decimal.</p>"
                    "<p><b>Step 2: find the reason.</b> “Make Unconstrained Variables Non-Negative” is ticked when you open Solver. It gives every weight a floor "
                    "of zero. There is no warning.</p>"
                    f"<p><b>Step 3: run again with the box empty.</b> Now {navn[i]} is sold short and the money is moved to the others:</p>"
                    + _tab([""] + navn, [["Box ticked"] + [tall(x, 4) for x in uten], ["Box empty"] + [tall(x, 4) for x in fri]])
                    + f"<p>The Sharpe ratio goes from {tall(s2, 4)} to {tall(s1, 4)}.</p>"
                    "<p><b>Remember:</b> when short sales are allowed, a zero in the weights row means that you should open Solver and look at the box.</p>")
            return sporsmal(q, alt, kort, full)
        # Kjøringen med shortsalg har stoppet for tidlig og er dårligere enn kjøringen uten.
        E0 = [1 / n] * n
        dårlig = [0.75 * a + 0.25 * b for a, b in zip(E0, uten)]
        s0 = _stat(dårlig, mu, S, rf)[3]
        if not 0.80 * s2 < s0 < 0.97 * s2:
            raise Avvis("den dårlige kjøringen skal ligge tydelig under")
        q = (f"<p>You find the tangent portfolio of four stocks twice, on the same sheet. Only the box is changed between the runs. The numbers are "
             f"{tid}.</p>"
             + _tab(["Run", "Sharpe ratio"], [["1: short sales allowed", tall(s0, 4)], ["2: no short sales", tall(s2, 4)]])
             + "<p>What do the two numbers tell you?</p>")
        alt = [R("Run 1 is not finished, since extra freedom can never lower the best Sharpe ratio"),
               F("Short sales make the portfolio worse here, so run 2 is the one to hand in", "Nobody has to use the freedom to sell short. Every portfolio in run 2 "
                                                                                              "is also allowed in run 1."),
               F("The ban on short sales has removed risk, so a higher Sharpe ratio is normal", "A ban takes away choices. It can lower the risk, but not improve "
                                                                                                "the best trade-off."),
               F("The two runs need different risk-free rates before you can compare them", "Both runs read the same cell for r<sub>f</sub>. The comparison is fair.")]
        kort = (f"<p><b>Run 1 stopped too early.</b> Everything you can do without short sales, you can also do with them. The best Sharpe ratio in run 1 must be at "
                f"least {tall(s2, 4)}. The true value is {tall(s1, 4)}.</p>")
        full = (HVA_FEIL + "<p><b>Step 1: compare what is allowed.</b> Run 2 has one rule more than run 1. All its portfolios are open to run 1 too.</p>"
                f"<p><b>Step 2: compare the numbers.</b> The best of a larger set is at least as good. {tall(s0, 4)} against {tall(s2, 4)} is therefore impossible "
                "if both runs are finished.</p>"
                "<p><b>Step 3: repair run 1.</b> Solver walks from the starting weights and stops when the steps give too little. Leave the weights from run 2 in the "
                f"sheet, empty the box and run Solver again. Run it until the number no longer moves. Here it ends at {tall(s1, 4)}.</p>"
                "<p><b>Check.</b> Divide each stock's excess return by its cell in the helper row. When all four answers are equal, you are at the top.</p>"
                "<p><b>Remember:</b> every rule you add gives a Sharpe ratio that is the same or lower. Use it to test your own runs.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "nullvekter":
        g = _minvar(S)
        if min(g) < -0.3 or max(g) > 0.95:
            raise Avvis("urimelige vekter")
        sd = _stat(g, mu, S, rf)[2]
        tom = [["Weight"] + [tall(0, 4)] * n, ["Sum of weights", tall(0, 4), "", "", ""], [ETIKETT["sdP"], tall(0, 4), "", "", ""],
               ["Sharpe ratio", "#DIV/0!", "", "", ""]]
        q = ("<p><b>Exam text:</b> Find the minimum-variance portfolio of the four stocks. Short sales are allowed.</p><p>You choose Min σ<sub>P</sub>, change the "
             f"weights and leave the box empty. This is what you get.</p>{_tab([''] + navn, tom)}<p>What is missing in the setup?</p>")
        alt = [R("A constraint that fixes the sum of the weights at 1"),
               F("A constraint that keeps every weight at zero or more", "Such a rule allows zero, so Solver would still stop there. The text also allows short sales."),
               F("A target for the expected return of the portfolio", "A target belongs to a chosen point on the frontier. The minimum-variance portfolio is found "
                                                                      "without one."),
               F("A better first guess in the row with the weights", "The first guess does not decide where the lowest risk is. Without the missing rule, Solver "
                                                                     "ends here again.")]
        kort = (f"<p><b>The sum is free.</b> The safest thing Solver can do is to invest nothing. With the sum fixed at 1 the lowest σ<sub>P</sub> is "
                f"{tall(sd, 4)}.</p>")
        full = (HVA_FEIL + "<p><b>Step 1: look at the sum.</b> It is 0, but the weights of a portfolio must add up to 1. No money is invested, so there is no risk "
                "either.</p>"
                "<p><b>Step 2: see why Solver likes it.</b> You asked for the lowest σ. Zero is as low as it gets. The Sharpe ratio then divides by zero, which gives "
                "#DIV/0!.</p>"
                "<p><b>Step 3: add the rule.</b> Sum of weights = 1. Type equal weights before you run again, because Solver may get stuck when it starts from "
                "cells with errors.</p>" + _tab([""] + navn, [["Correct weights"] + [tall(x, 4) for x in g]])
                + f"<p>Now σ<sub>P</sub> = {tall(sd, 4)}.</p>"
                "<p><b>Check.</b> The four cells in the helper row should now be equal.</p>"
                "<p><b>Remember:</b> the sum constraint is in every portfolio setup, whatever the goal is.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "sumstor":
        # Retningen Solver går i når summen er fri: vektene som gir høyest E/σ, skalert langt opp.
        ret = _norm(_los(S, mu))
        if min(abs(x) for x in ret) < 0.05 or max(ret) > 1.2 or min(ret) < -0.4:
            raise Avvis("urimelig retning")
        k = r.choice([23.6, 31.4, 38.7, 46.2, 57.9])
        w = [x * k for x in ret]
        sh, st = _stat(w, mu, S, rf)[3], _stat(fri, mu, S, rf)[3]
        q = ("<p><b>Exam text:</b> Find the tangent portfolio of the three stocks. Short sales are allowed.</p><p>You maximise the Sharpe ratio by changing the "
             f"weights, with the box empty. The numbers are {tid}.</p>{_utskrift(M, w, d=2)}<p>What went wrong?</p>")
        alt = [R("Nothing in the setup makes the weights add up to 1"),
               F("The box should have been ticked to keep the weights small", "The box only stops negative weights. Positive ones could still grow without limit."),
               F("There must be a wrong number in the covariance matrix", "The matrix may be fine. Look at the sum of the weights before you search the data."),
               F("The risk-free rate should be left out of the Sharpe ratio", "The Sharpe ratio is built on the excess return, so r<sub>f</sub> belongs there.")]
        kort = (f"<p><b>The sum is {tall(k, 2)}, not 1.</b> The more money Solver puts into the mix, the less r<sub>f</sub> matters in the ratio, so it keeps scaling up. "
                f"Add sum = 1. The true Sharpe ratio is {tall(st, 4)}.</p>")
        full = (HVA_FEIL + f"<p><b>Step 1: look at the sum.</b> {tall(k, 2)} means that you hold {tall(k, 2)} times your own money in stocks. Weights must add up to 1.</p>"
                "<p><b>Step 2: see why it happened.</b> The Sharpe ratio cell is (E(r<sub>P</sub>) − r<sub>f</sub>)/σ<sub>P</sub>. When all the weights double, "
                "E(r<sub>P</sub>) and σ<sub>P</sub> double too, but r<sub>f</sub> is still subtracted only once. The ratio creeps up for every doubling and Solver never "
                "reaches a top.</p>"
                "<p><b>Step 3: add the rule and run again.</b></p>" + _tab([""] + navn, [["Correct weights"] + [tall(x, 4) for x in fri]])
                + f"<p>The Sharpe ratio is {tall(st, 4)}. The mix is also different from the one in the printout, so you cannot just divide by the sum.</p>"
                "<p><b>Check.</b> The cell with the sum shows 1 in every correct run.</p>"
                "<p><b>Remember:</b> before you believe a Solver answer, look at the sum.</p>")
        ulike(sh, st, rel=0.005)
        return sporsmal(q, alt, kort, full)

    if form == "konvergerer":
        g = _minvar(S)
        sg = _stat(g, mu, S, rf)[2]
        mål = next((x / 100 for x in (5, 6, 7, 8) if x / 100 > 1.12 * sg), None)
        if mål is None:
            raise Avvis("ingen rund målverdi")
        k = max(range(n), key=lambda i: mu[i])
        q = (f"<p><b>Exam text:</b> The data are monthly. Find the portfolio with the highest expected return at a monthly standard deviation of {_ep(mål)}. Short sales "
             "are allowed.</p>"
             + _tab(["Your setup", ""], [["Goal", "Max E(r<sub>P</sub>)"], ["Changing cells", "the four weights"], ["Constraint", "sum of weights = 1"], ["Box", "not ticked"]])
             + "<p>Solver answers: “The Objective Cell values do not converge.”</p><p>What is missing?</p>")
        alt = [R("The constraint that holds σ<sub>P</sub> at the level in the text"),
               F("The constraint that makes the weights add up to 1", "That one is already in the list."),
               F("The tick in the box, so that no weight is negative", "Solver would then finish, but with all the money in the stock with the highest expected return. "
                                                                       "Short sales are allowed here."),
               F("More iterations and more time under Options", "More time does not help. In this setup there is always a portfolio with an even higher expected return.")]
        kort = (f"<p><b>Nothing holds the risk back.</b> Solver can sell one stock short, buy another one and earn more for every step. Add σ<sub>P</sub> = "
                f"{_et(mål)}. Then the problem has a top.</p>")
        full = (HVA_FEIL + "<p><b>Step 1: understand the message.</b> “Do not converge” means that the goal cell gets better and better without an end.</p>"
                f"<p><b>Step 2: see how.</b> {navn[k]} has the highest expected return. Sell another stock short, put the money in {navn[k]} and E(r<sub>P</sub>) goes up. "
                "The sum is still 1. You can do it again as many times as you like.</p>"
                f"<p><b>Step 3: find the missing line.</b> The text gives a level for the risk: {_ep(mål)} per month. Add σ<sub>P</sub> = {_et(mål)}. The data are monthly "
                "too, so the number needs no conversion.</p>"
                f"<p><b>Check.</b> The minimum-variance portfolio has σ = {tall(sg, 4)}. The target is above it, so there is a portfolio that reaches it.</p>"
                "<p><b>Remember:</b> maximising the expected return always needs a constraint on the risk. Maximising the Sharpe ratio does not, because the risk is "
                "already in the ratio.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "enhet":
        g = _minvar(S)
        sg = _stat(g, mu, S, rf)[2]
        år = r.choice([18, 20, 21, 22, 24, 25])
        rett, galt = år / 100 / 12 ** 0.5, år / 1200
        if not galt < 0.75 * sg or not rett > 1.12 * sg:
            raise Avvis("det gale målet skal være umulig og det riktige mulig")
        q = (f"<p><b>Exam text:</b> The data are monthly. Find the portfolio with the highest expected return and an annual standard deviation of {år}%. Short sales "
             "are allowed.</p>"
             + _tab(["Your setup", ""], [["Goal", "Max E(r<sub>P</sub>)"], ["Changing cells", "the four weights"],
                                         ["Constraints", f"sum of weights = 1<br>σ<sub>P</sub> = {tall(galt, 4)}"], ["Box", "not ticked"]])
             + f"<p>Solver answers: “Solver could not find a feasible solution.” You know from before that the minimum-variance portfolio has σ = {tall(sg, 4)}.</p>"
               "<p>What is the mistake?</p>")
        alt = [R("The annual σ was divided by 12 instead of √12"),
               F("A target for σ cannot be combined with a sum of 1", "The two rules can hold at once. Every point on the frontier is found that way."),
               F("When σ is given, the goal should be Min σ<sub>P</sub>", "When σ is given, it is a constraint. The goal is what the text wants as high as possible."),
               F("The box must be ticked when there is a target for σ", "Ticking the box takes portfolios away. It can never make an impossible target possible.")]
        kort = (f"<p><b>The target is too low.</b> {_et(år / 100)}/√12 = {tall(rett, 4)}, not {tall(galt, 4)}. No portfolio has less risk than the minimum-variance "
                f"portfolio with {tall(sg, 4)}.</p>")
        full = (HVA_FEIL + "<p><b>Step 1: understand the message.</b> “No feasible solution” means that no set of weights keeps all the rules at the same time.</p>"
                f"<p><b>Step 2: find the impossible rule.</b> The lowest possible σ is {tall(sg, 4)}. You ask for {tall(galt, 4)}, which is lower.</p>"
                f"<p><b>Step 3: find the reason.</b> {_et(år / 100)}/12 = {tall(galt, 4)}. That is how you scale an expected return. The variance grows with the "
                f"number of months, so the standard deviation grows with the square root: {_et(år / 100)}/{tall(12 ** 0.5, 4)} = {tall(rett, 4)}.</p>"
                f"<p><b>Check.</b> {tall(rett, 4)} is above {tall(sg, 4)}, so now there is a solution.</p>"
                "<p><b>Remember:</b> expected return × 12, variance × 12, standard deviation × √12. The rule is not on the formula sheet.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "gulv":
        # Fem aktiva: med tak på 50 % kan én vekt gå ned til 1 − 4 × 0.5 = −1. Med 25 % ville den aldri blitt negativ.
        t = 0.5
        w = _medgrense(mu, S, rf, None, t)
        if not -0.95 < min(w) < -0.57 or sum(x < -t for x in w) != 1:
            raise Avvis("trenger én vekt langt under gulvet")
        rett = _medgrense(mu, S, rf, -t, t)
        s1, s2 = _stat(w, mu, S, rf)[3], _stat(rett, mu, S, rf)[3]
        if tall(s1, 4) == tall(s2, 4) or sum(abs(x - y) > 0.02 for x, y in zip(w, rett)) < 2:
            raise Avvis("for liten forskjell")
        i = min(range(n), key=lambda k: w[k])
        q = ("<p><b>Exam text:</b> A hedge fund wants the highest Sharpe ratio. Every weight must be between −50% and +50%.</p>"
             + _tab(["Your setup", ""], [["Goal", "Max Sharpe ratio"], ["Changing cells", "the five weights"],
                                         ["Constraints", "sum of weights = 1<br>weights &lt;= 0.5"], ["Box", "not ticked"]])
             + _utskrift(M, w) + "<p>What must you change?</p>")
        alt = [R("Add a line that keeps every weight at −0.5 or above"),
               F("Tick the box, because the fund has limits on its weights", "The box would ban every short position. The fund may sell short, only not too much."),
               F("Write the limit as 50 instead of 0.5 in the constraint", "The weights are fractions. A limit of 50 would mean 5 000%."),
               F("Nothing, because no weight in the printout is above 0.5", "That is only half of the rule. “Between −50% and +50%” also has a lower end.")]
        kort = (f"<p><b>The floor is missing.</b> {navn[i]} has a weight of {tall(w[i], 4)}. Add weights &gt;= −0.5 and run again. The Sharpe ratio falls from "
                f"{tall(s1, 4)} to {tall(s2, 4)}.</p>")
        full = (HVA_FEIL + f"<p><b>Step 1: test every weight against the text.</b> None is above 0.5. {navn[i]} has {tall(w[i], 4)}, which is below −0.5.</p>"
                "<p><b>Step 2: find the missing line.</b> The setup has a ceiling. With an empty box there is no floor at all.</p>"
                "<p><b>Step 3: add the floor and run again.</b></p>"
                + _snudd([""] + navn, [["Only a ceiling"] + [tall(x, 4) for x in w], ["Both limits"] + [tall(x, 4) for x in rett]])
                + f"<p>The Sharpe ratio goes from {tall(s1, 4)} to {tall(s2, 4)}. A new rule can only cost something.</p>"
                "<p><b>Check.</b> More than one weight has moved. That is why you cannot just cut the one that is too low.</p>"
                "<p><b>Remember:</b> “between” means two lines in Solver.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "halvmatrise":
        w = _startvekter(r, 3)
        rader = _arkrader(M, w, "E")
        for i in range(3):
            for j in range(i + 1, 3):
                rader[3 + i][1 + j] = ""
        rader.append(["Helper row", "#VALUE!", "", ""])
        a = _Ark(3)
        q = ("<p>You run the ToolPak tool Covariance on monthly returns, scale the output to sample covariances and paste it into the sheet. Then you "
             f"type {_xl(f'=MMULT({a.r('w')}, {a.kov})')} in the helper row.</p>{_ramme(rader)}<p>Why does the helper row show #VALUE!?</p>")
        alt = [R("The ToolPak only fills one half of the covariance matrix"),
               F("MMULT cannot handle more than two stocks at a time", "MMULT works for any number of stocks as long as the shapes fit."),
               F("The weights must be a column when they stand in front", "A row in front of the matrix is the right shape: one row times three rows of covariances."),
               F("Solver has not been run, so the weights are not final", "The helper row is an ordinary formula. It shows a number for any weights, also for a first "
                                                                          "guess.")]
        kort = ("<p><b>There are empty cells in the matrix.</b> MMULT does not read an empty cell as zero, it stops with #VALUE!. Copy each covariance to its mirror cell "
                "above the diagonal.</p>")
        full = (HVA_FEIL + "<p><b>Step 1: read the error.</b> #VALUE! from MMULT means that the shapes do not fit or that a cell in the range is empty or holds "
                "text. The shapes are 1 × 3 and 3 × 3, so they fit.</p>"
                f"<p><b>Step 2: look at the range.</b> D5, E5 and E6 are empty. The covariance between {navn[0]} and {navn[1]} is the same as between {navn[1]} and "
                f"{navn[0]}, so the ToolPak writes it only once.</p>"
                "<p><b>Step 3: fill the upper half.</b> Type <code>=C6</code> in D5, <code>=C7</code> in E5 and <code>=D7</code> in E6. Now the matrix is symmetric.</p>"
                "<p><b>A way around it.</b> COVARIANCE.S, typed cell by cell, fills the whole matrix and divides by n − 1 from the start. The ToolPak divides by n, "
                "which is why you had to scale its output.</p>"
                "<p><b>Remember:</b> never fill the holes with zeros. The error would go away, but every covariance would count only half.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "delt_n":
        N = r.choice([12, 24])
        sdv, i = M["sd"], 0
        pop = [[S[p][q_] * (N - 1) / N for q_ in range(3)] for p in range(3)]
        rader = [[""] + navn, ["σ"] + [tall(x, 3) for x in sdv]] + [[f"Cov, {navn[p]}"] + [tall(x, 6) for x in pop[p]] for p in range(3)]
        q = (f"<p>You have {N} monthly returns for three stocks. The σ row comes from STDEV.S. The covariance matrix comes from the ToolPak tool Covariance. You "
             "have filled in the upper half.</p>"
             + _ramme(rader)
             + f"<p>The variance of {navn[0]} should be {tall(sdv[0], 3)}² = {tall(sdv[0] ** 2, 6)}, but the matrix says {tall(pop[0][0], 6)}. Why?</p>")
        proc = 100 * (1 - (N - 1) / N)
        alt = [R("The ToolPak divides by n while STDEV.S divides by n − 1"),
               F("The σ row is rounded, so the square is not exact", f"Rounding changes the last digit. This gap is about {tall(proc, 0)}%."),
               F("The diagonal holds covariances, not variances", "The covariance of a stock with itself is its variance, so the diagonal should fit."),
               F("One is a monthly number and the other an annual one", "Then one number would be 12 times the other." if N != 12 else "Then one number would be many times "
                                                                                                                                  "as large as the other.")]
        kort = (f"<p><b>Two different divisors.</b> The ratio is {tall(pop[0][0], 6)}/{tall(sdv[0] ** 2, 6)} = {tall((N - 1) / N, 3)} = {N - 1}/{N}. Multiply the whole ToolPak "
                f"matrix by {N}/{N - 1} to get sample covariances.</p>")
        full = (HVA_FEIL + "<p><b>Step 1: test the diagonal.</b> Each diagonal cell should be the σ above it, squared. This is the quickest check of a covariance "
                "matrix.</p>"
                f"<p><b>Step 2: look at the ratio.</b> {tall(pop[0][0], 6)}/{tall(sdv[0] ** 2, 6)} = {tall((N - 1) / N, 3)}, which is {N - 1}/{N}. With {N} months that is "
                "(n − 1)/n.</p>"
                "<p><b>Step 3: name the two formulas.</b> STDEV.S and COVARIANCE.S divide by n − 1. They are the sample versions the course uses. The ToolPak tool and "
                "COVARIANCE.P divide by n.</p>"
                f"<p><b>Step 4: repair it.</b> Multiply every cell in the matrix by {N}/{N - 1}, or build it with COVARIANCE.S.</p>"
                "<p><b>What does it do to the answer?</b> All the covariances are too low by the same factor, so the weights stay right. σ<sub>P</sub> is too low, which "
                "makes the Sharpe ratio and y<sup>*</sup> too high.</p>"
                "<p><b>Remember:</b> the diagonal must equal σ squared. If not, someone divided by n.</p>")
        return sporsmal(q, alt, kort, full)

    # trangt: tre aktiva med et tak som summerer til under 1
    t = r.choice([25, 30])
    if min(fri) < 0.05:
        raise Avvis("vil ha en vanlig portefølje som bakgrunn")
    q = (f"<p>You have the tangent portfolio of three stocks. To see what limits do, you add a rule of your own: at most {t}% in each stock.</p>"
         + _tab(["Your setup", ""], [["Goal", "Max Sharpe ratio"], ["Changing cells", "the three weights"],
                                     ["Constraints", f"sum of weights = 1<br>weights &lt;= {_et(t / 100, 2)}"], ["Box", "not ticked"]])
         + _utskrift(M, fri).replace(">Weight<", ">Weight before<")
         + "<p>Solver answers: “Solver could not find a feasible solution.”</p><p>Why?</p>")
    alt = [R(f"Three stocks with at most {t}% each can only add up to {3 * t}%"),
           F("The box must be ticked when there is an upper limit", "Ticking the box takes even more portfolios away. It cannot create one that keeps the rules."),
           F(f"The limit should be typed as {t}, because it is in per cent", f"The weights are fractions, so {t} would be {tall(t * 100)}%. Then the limit would do "
                                                                           "nothing."),
           F("The starting weights break the limit, so Solver cannot begin", "Solver can start from weights that break a rule. It only needs that some portfolio "
                                                                             "keeps all the rules.")]
    kort = (f"<p><b>The rules cannot all hold.</b> 3 × {_et(t / 100, 2)} = {_et(3 * t / 100, 2)}, but the weights must add up to 1. No portfolio of three stocks can keep "
            "this limit.</p>")
    full = (HVA_FEIL + "<p><b>Step 1: understand the message.</b> “No feasible solution” means that no set of weights keeps all the rules. It is not about the goal, the "
            "starting values or the method.</p>"
            f"<p><b>Step 2: test the rules against each other.</b> The highest possible sum with three weights at {_et(t / 100, 2)} is {_et(3 * t / 100, 2)}. The other rule asks "
            "for 1.</p>"
            "<p><b>Step 3: see what short sales do.</b> A negative weight makes it worse, because the other two would have to be even larger.</p>"
            f"<p><b>Step 4: find a limit that works.</b> With three stocks the ceiling must be at least a third. With n stocks and {t}% each you need n × {_et(t / 100, 2)} "
            "to be 1 or more.</p>"
            "<p><b>Remember:</b> a feasible solution must exist before Solver can look for the best one. Test the limits in your head first.</p>")
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# marko-xl-celle · Én formel i arket er gal: hvilken celle
# ---------------------------------------------------------------------------
H_CELLE = hjelp3(
    "Solver can only be right if every formula under the weights is right. Read each one as a sentence and find the one that does not fit the name of "
    "its cell.",
    "E(r<sub>P</sub>): weights and expected returns. Helper row: weights, then the matrix. Variance: helper row and weights. σ<sub>P</sub>: root of the "
    "variance. Sharpe ratio: excess return over σ<sub>P</sub>. y<sup>*</sup>: excess return over A times the variance.",
    "<p><b>Step 1: start at the top.</b> Each formula builds on the ones above it, so check them in order.</p>"
    "<p><b>Step 2: check where it points.</b> For every address, look up what is in that row. Is it the row the formula needs? Is the last asset included?</p>"
    "<p><b>Step 3: check the arithmetic.</b> Is there a bracket where two things should be subtracted or multiplied first? Is it the variance or the standard "
    "deviation that is needed?</p>"
    "<p><b>Watch out:</b> Excel gives no error for a formula that points at the wrong row. It just gives a wrong number.</p>")

RETT_CELLE = {
    "sum": "This one is right. It covers every weight from the first to the last.",
    "E": "This one is right. It multiplies the weights by the row with the expected returns.",
    "h": "This one is right. The weights come first, then the whole covariance matrix.",
    "var": "This one is right. The helper row is weighted once more with the weights.",
    "sdP": "This one is right. The power 0.5 is the square root, taken of the variance.",
    "S": "This one is right. The bracket makes Excel subtract before it divides.",
    "y": "This one is right. The risk aversion and the variance stand together in a bracket.",
    "rfw": "This one is right. What is not in the tangent portfolio is in the risk-free asset.",
}
NAVN_CELLE = {"sum": "the sum of the weights", "E": "the expected return", "h": "the helper row", "var": "the variance",
              "sdP": "the standard deviation", "S": "the Sharpe ratio", "y": "the share y<sup>*</sup>", "rfw": "the risk-free share"}


@familie("marko-xl-celle", tema="marko", antall=8, type="formel", tittel="Excel: one formula in the sheet is wrong, which cell", hjelp=H_CELLE)
@_former(["y", "h", "S", "var", "E", "sdP", "rfw", "sum"])
def _(r, form):
    n = r.choice([3, 4, 5])
    a = _Ark(n)
    w, mu, sd, h = a.r("w"), a.r("mu"), a.r("sd"), a.r("h")
    rad = dict(a.rad, rfw=a.rad["y"] + 1)
    c = {k: f"C{v}" for k, v in rad.items()}
    nest = "BCDEFGHIJ"[n - 1]
    rett = {"sum": f"=SUM({w})", "E": f"=SUMPRODUCT({w}, {mu})", "h": f"=MMULT({w}, {a.kov})", "var": f"=SUMPRODUCT({h}, {w})", "sdP": f"={c['var']}^0.5",
            "S": f"=({c['E']}-{c['rf']})/{c['sdP']}", "y": f"=({c['E']}-{c['rf']})/({c['A']}*{c['var']})", "rfw": f"=1-{c['y']}"}
    galt, hvorfor, følge = {
        "sum": (f"=SUM(C{rad['w']}:{nest}{rad['w']})", "It stops one column too early, so the last asset is not counted.",
                "Solver would hold this cell at 1 while the true sum is something else. All the numbers below look normal, but the portfolio is not fully invested or "
                "invests more than you have."),
        "E": (f"=SUMPRODUCT({w}, {sd})", "It reads the row with the standard deviations instead of the expected returns.",
              "The cell shows a weighted σ. It is usually much larger than the expected return, so the Sharpe ratio comes out far too high."),
        "h": (f"=MMULT({w}, C4:{a.siste}{3 + n})", "The range for the matrix starts one row too high. It includes the σ row and leaves out the last row of "
                                                  "covariances.",
              "The shapes still fit, so Excel gives no error. The variance becomes far too large, because a σ is much larger than a covariance."),
        "var": (f"=SUM({h})", "It adds up the helper row without weighting it once more.",
                "The number is a sum of covariances, not a variance. The risk is too high and Solver picks the wrong weights."),
        "sdP": (f"={c['h']}^0.5", "It takes the root of the first cell in the helper row, not of the variance.",
                "You get the root of one stock's covariance with the portfolio. The number has the right size, which makes the mistake hard to see."),
        "S": (f"={c['E']}-{c['rf']}/{c['sdP']}", "There is no bracket. Excel divides first and subtracts afterwards.",
              "The cell shows a strange number, often negative. Solver then maximises the wrong thing."),
        "y": (f"=({c['E']}-{c['rf']})/({c['A']}*{c['sdP']})", "It divides by A times the standard deviation. The formula has the variance.",
              "The share comes out far too low, because σ is a larger number than σ². The tangent portfolio itself is still right."),
        "rfw": (f"=1-{c['sum']}", "It points at the sum of the weights in the tangent portfolio, which is always 1.",
                "The risk-free share is always zero, whatever the risk aversion is."),
    }[form]
    formler = dict(rett, **{form: galt})
    rekke = ["sum", "E", "h", "var", "sdP", "S", "y", "rfw"]
    merke = {"sum": "Sum of weights", "E": ETIKETT["E"], "h": "Helper row", "var": "Variance", "sdP": ETIKETT["sdP"], "S": "Sharpe ratio", "y": ETIKETT["y"],
             "rfw": "Risk-free share"}
    andre = [k for k in rekke if k != form]
    r.shuffle(andre)
    # Naboene i arket er de beste gale svarene: de leser de samme radene.
    andre = andre[:3]
    tabell = ('<table class="data"><thead><tr><th>Cell</th><th>Holds</th><th>Formula</th></tr></thead><tbody>'
              + "".join(f"<tr><td>{c[k]}</td><td>{merke[k]}</td><td>{formler[k]}</td></tr>" for k in rekke) + "</tbody></table>")
    q = (f"<p>A sheet for {ORD[n]} stocks. E(r) is in {mu}, σ in {sd}, the covariance matrix in {a.kov}, r<sub>f</sub> in {c['rf']} and the weights in {w}. The risk "
         f"aversion A is typed in {c['A']}. These are the formulas.</p>{tabell}<p>One formula is wrong. Which one?</p>")
    vis = lambda k: f"{c[k]}, {NAVN_CELLE[k]}"
    alt = [R(vis(form))] + [F(vis(k), RETT_CELLE[k]) for k in andre]
    kort = f"<p><b>{vis(form)}.</b> {hvorfor} It should be {_xl(rett[form])}.</p>"
    prøve = {
        "S": "Work out one Sharpe ratio by hand from the three cells above it. Monthly numbers give about 0.1 to 0.4 and annual numbers about 0.2 to 0.7.",
        "y": f"The Sharpe ratio divided by A times σ gives the same share: {_xl(f'={c["S"]}/({c["A"]}*{c["sdP"]})')}. If the two disagree, one of them is wrong.",
        "rfw": "The final weights of the stocks and the risk-free share must add up to 1.",
    }.get(form, "Put all the money in the last stock, with weight 1 there and zeros for the rest. The sheet must then show exactly that stock's own E(r) and σ. Do "
                "this before you open Solver.")
    full = ("<p><b>Why this matters.</b> Solver trusts the sheet. One wrong formula gives a clean answer with “Solver found a solution” and wrong weights. Two minutes "
            "of reading is worth it before you run anything.</p>"
            f"<p><b>Step 1: read the formula as a sentence.</b> {c[form]} is called {merke[form]} and says {_xl(galt)}. {hvorfor}</p>"
            f"<p><b>Step 2: write what it should say.</b> {_xl(rett[form])}</p>"
            f"<p><b>Step 3: see what the mistake does.</b> {følge}</p>"
            f"<p><b>Check.</b> {prøve}</p>"
            "<p><b>Remember:</b> double-click a cell and Excel colours the ranges it reads. A range that is one row off is easy to see.</p>")
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# marko-xl-grense · Lese kjøringer med og uten vektgrenser
# ---------------------------------------------------------------------------
H_GRENSE = hjelp3(
    "You compare runs of Solver with different rules for the weights. Think about which portfolios each rule still allows, not about how the stocks "
    "behave.",
    "Every extra rule removes portfolios and adds none. The best Sharpe ratio then falls or stays the same. It stays the same when the best portfolio "
    "already kept the rule. On the best line, E(r) = r<sub>f</sub> + Sharpe ratio × σ.",
    "<p><b>Step 1: line up the rules.</b> Which run is freest? Which one keeps all the rules of another run plus one more?</p>"
    "<p><b>Step 2: see which limits work.</b> A limit works when a weight sits exactly on it. If no weight touches the limit, it does nothing.</p>"
    "<p><b>Step 3: draw the conclusion.</b> A limit that works costs Sharpe ratio. Moving it gives something back or costs more. A limit that does nothing can be "
    "moved for free, as long as it still touches no weight.</p>"
    "<p><b>Watch out:</b> a limit on one weight changes the best size of all the others. You cannot repair the answer by hand.</p>")

HVA_GRENSE = ("<p><b>What a limit does.</b> Solver looks for the highest Sharpe ratio among the portfolios you allow. A limit takes some of them away and adds none. "
              "The best that is left can be as good as before, never better.</p>")


@familie("marko-xl-grense", tema="marko", antall=10, type="tolkning", tittel="Excel: what weight limits do to weights and Sharpe ratio", hjelp=H_GRENSE)
@_former([("hvilken", 1), "binder", ("kostnad", "E"), "fri", ("hvilken", 2), "strammere", "kutt", ("hvilken", 3), ("kostnad", "sd"), "fortsatt"])
def _(r, form):
    if isinstance(form, tuple) and form[0] == "hvilken":
        M = _marked(r, 4, r.choice(["år", "måned"]), -1.2, 1.4, svak=True)
        mu, S, rf = M["mu"], M["S"], M["rf"]
        gulv, tak, tett = r.choice([(10, 60, 40), (15, 60, 40), (10, 50, 35), (20, 60, 40)])
        par = [(None, None), (-gulv / 100, tak / 100), (0, tak / 100), (0, tett / 100)]
        s = [_stat(_medgrense(mu, S, rf, lo, hi) if hi else _tangent(mu, S, rf), mu, S, rf)[3] for lo, hi in par]
        if not all(rund(x, 4) > rund(y, 4) and x > 1.015 * y for x, y in zip(s, s[1:])) or s[3] < 0.1:
            raise Avvis("hver ny regel skal koste noe")
        navn = ["no limits, short sales allowed", f"every weight between −{gulv}% and +{tak}%", f"no short sales, at most {tak}% in each",
                f"no short sales, at most {tett}% in each"]
        k = form[1]
        liste = s[:]
        r.shuffle(liste)
        if liste[k] == s[k] and k == 1:
            liste.reverse()
        q = (f"<p>You find the portfolio of four stocks with the highest Sharpe ratio four times. The data are the same, but the rules for the weights differ. The four rules "
             f"are the four answers below.</p><p>The Sharpe ratios are, in mixed order, {_liste([tall(x, 4) for x in liste])}.</p><p>Which rule gave {tall(s[k], 4)}?</p>")
        stor = lambda t: t[0].upper() + t[1:]
        feil = {0: "This is the freest run, so nothing can beat it. Its Sharpe ratio must be the highest of the four.",
                1: "This run allows everything the two runs without short sales allow, plus small short positions. Its rank must fit that.",
                2: "This rule bans short positions, but it has the wider ceiling of the two runs that do. Count how many runs are freer.",
                3: "This is the tightest rule. Every other run allows all its portfolios, so its Sharpe ratio must be the lowest."}
        alt = [R(stor(navn[k]))] + [F(stor(navn[i]), feil[i]) for i in range(4) if i != k]
        plass = ["highest", "second highest", "third highest", "lowest"][k]
        kort = (f"<p><b>{stor(navn[k])}.</b> The rules get tighter one by one, so the Sharpe ratios fall in the same order. {tall(s[k], 4)} is the {plass}.</p>")
        full = (HVA_GRENSE + "<p><b>Step 1: line up the rules.</b> Each rule below keeps all the limits of the one above it and adds something.</p>"
                + _tab(["Rule", "Sharpe ratio"], [[stor(a), tall(b, 4)] for a, b in zip(navn, s)])
                + f"<p><b>Step 2: check that they really are inside each other.</b> A portfolio without short sales and at most {tak}% also lies between −{gulv}% and +{tak}%. A "
                  f"portfolio with at most {tett}% also has at most {tak}%.</p>"
                  "<p><b>Step 3: sort the Sharpe ratios.</b> The freest run has the highest one. The tightest run has the lowest one.</p>"
                  "<p><b>Check.</b> You did not need the weights, the covariances or the expected returns. The order follows from the rules alone.</p>"
                  "<p><b>Remember:</b> in the exam, write one sentence for the comparison: the limit removes portfolios, so the best Sharpe ratio can only fall or stay the "
                  "same.</p>")
        return sporsmal(q, alt, kort, full)

    if isinstance(form, tuple):  # kostnaden av en grense, i forventet avkastning eller i risiko
        S1 = r.randrange(420, 621, 5) / 1000
        S2 = rund(S1 * r.choice([0.8, 0.84, 0.86, 0.88, 0.9]), 3)
        rf = r.choice([0.02, 0.025, 0.03, 0.035])
        if form[1] == "E":
            sd = r.choice([0.1, 0.12, 0.15, 0.18, 0.2])
            svar = (S1 - S2) * sd
            q = (f"<p>Solver gives an annual Sharpe ratio of {tall(S1, 3)} for the best portfolio without limits. With at most 25% in each stock it gives {tall(S2, 3)}. The "
                 f"risk-free rate is {_ep(rf)}.</p><p>An investor mixes the risky portfolio with the risk-free asset so that her total standard deviation is {_ep(sd)}.</p>"
                 "<p>How much expected return per year does the limit cost her? Answer in percentage points.</p>")
            feller = _velg(svar, [(S1 - S2, "This is the loss in the Sharpe ratio itself. It must be multiplied by the risk she takes."),
                                  (S2 * sd, "This is the risk premium she still gets with the limit. The question is what she loses."),
                                  (S1 * sd, "This is the risk premium she had without the limit. Subtract what she still gets."),
                                  ((S1 - S2) * sd + rf, "The risk-free rate is the same in both cases, so it drops out of the difference.")], rel=0.03, mind=0.0008)
            kort = (f"<p><b>{_pct(svar)} per year.</b> At σ = {_ep(sd)} she gets r<sub>f</sub> plus Sharpe ratio × σ. The difference is ({tall(S1, 3)} − {tall(S2, 3)}) × "
                    f"{_ep(sd)}.</p>")
            full = (HVA_GRENSE + "<p><b>Step 1: use the line.</b> With a risk-free asset all her choices lie on a straight line: E(r) = r<sub>f</sub> + S × σ. The Sharpe ratio S is the "
                    "slope.</p>"
                    f"<p><b>Step 2: without the limit.</b> {_ep(rf)} + {tall(S1, 3)} × {_ep(sd)} = {_pct(rf + S1 * sd)}.</p>"
                    f"<p><b>Step 3: with the limit.</b> {_ep(rf)} + {tall(S2, 3)} × {_ep(sd)} = {_pct(rf + S2 * sd)}.</p>"
                    f"<p><b>Step 4: compare.</b> The difference is {_pct(svar)}. The risk-free rate drops out.</p>"
                    "<p><b>Check.</b> The loss grows with the risk she takes. An investor who holds only the risk-free asset loses nothing.</p>"
                    "<p><b>Remember:</b> compare two portfolios at the same risk. A lower expected return alone says little.</p>")
            return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**PROSENT))
        Em = r.choice([0.06, 0.07, 0.08, 0.09, 0.1])
        a1, a2 = (Em - rf) / S1, (Em - rf) / S2
        svar = a2 - a1
        if svar < 0.009:
            raise Avvis("for lite svar")
        q = (f"<p>Solver gives an annual Sharpe ratio of {tall(S1, 3)} for the best portfolio when short sales are allowed. Without short sales it gives {tall(S2, 3)}. The "
             f"risk-free rate is {_ep(rf)}.</p><p>An investor mixes the risky portfolio with the risk-free asset and wants an expected return of {_ep(Em)}.</p>"
             "<p>How much higher is her standard deviation when short sales are banned? Answer in percentage points.</p>")
        feller = _velg(svar, [(a2, "This is her whole standard deviation without short sales. Subtract the one she has with short sales."),
                              (Em / S2 - Em / S1, "The risk-free rate is not subtracted. Only the excess return has to be earned with risk."),
                              ((Em - rf) * (S1 - S2), "The excess return is multiplied by the Sharpe ratios. Risk is excess return divided by the Sharpe ratio."),
                              (a1, "This is her standard deviation when short sales are allowed, not the difference.")], rel=0.03, mind=0.0008)
        kort = (f"<p><b>{_pct(svar)}.</b> The risk she needs is excess return over Sharpe ratio: {_pct(Em - rf, 1)}/{tall(S2, 3)} − {_pct(Em - rf, 1)}/{tall(S1, 3)} = "
                f"{_pct(a2)} − {_pct(a1)}.</p>")
        full = (HVA_GRENSE + "<p><b>Step 1: use the line.</b> E(r) = r<sub>f</sub> + S × σ, where S is the Sharpe ratio. Turn it around: σ = (E(r) − r<sub>f</sub>)/S.</p>"
                f"<p><b>Step 2: with short sales.</b> ({_ep(Em)} − {_ep(rf)})/{tall(S1, 3)} = {_pct(a1)}.</p>"
                f"<p><b>Step 3: without short sales.</b> ({_ep(Em)} − {_ep(rf)})/{tall(S2, 3)} = {_pct(a2)}.</p>"
                f"<p><b>Step 4: compare.</b> The same expected return costs {_pct(svar)} more risk.</p>"
                "<p><b>Check.</b> A lower Sharpe ratio is a flatter line. You have to go further to the right to reach the same height.</p>"
                "<p><b>Remember:</b> a limit costs either return at the same risk or risk at the same return.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**PROSENT))

    # En utskrift uten shortsalg med tak. Spørsmålet er hva som skjer når taket flyttes, eller når noen kutter for hånd.
    M = _marked(r, 4, r.choice(["år", "måned"]))
    mu, S, rf, navn = M["mu"], M["S"], M["rf"], M["navn"]
    beste = _medgrense(mu, S, rf, 0, None)
    størst = max(beste)
    tid = "monthly" if M["slag"] == "måned" else "annual"
    if form == "kutt":
        tak = 0.4
        i = beste.index(størst)
        if not 0.52 < størst < 0.85 or min(beste) < 0.03:
            raise Avvis("én vekt skal være tydelig for stor")
        # Begge radene summerer til nøyaktig 1 slik de vises, ellers er «the weights no longer add up to 1» også et riktig svar.
        beste = _avrund(beste)
        hånd = [tak if j == i else rund(beste[j] + (beste[i] - tak) / 3, 4) for j in range(4)]
        k = max((j for j in range(4) if j != i), key=lambda j: hånd[j])
        hånd[k] = rund(hånd[k] + 1 - sum(hånd), 4)
        rett = _medgrense(mu, S, rf, 0, tak)
        if max(hånd) > tak + 1e-9:
            raise Avvis("kuttet for hånd skal holde regelen")
        s0, s1, s2 = (_stat(x, mu, S, rf)[3] for x in (beste, hånd, rett))
        if s1 > 0.985 * s2:
            raise Avvis("for liten forskjell")
        q = (f"<p>Without limits the tangent portfolio of four stocks is the first row below. Now a rule says at most 40% in each stock and no short sales. A friend cuts "
             f"{navn[i]} to 40% and spreads the rest evenly on the other three.</p>"
             + _tab([""] + navn, [["Without limits"] + [tall(x, 4) for x in beste], ["Your friend"] + [tall(x, 4) for x in hånd]])
             + "<p>What do you say to your friend?</p>")
        alt = [R("It keeps the rule, but Solver can find a better mix that also keeps it"),
               F("It is right, because the other three were already in their best proportions", f"The best proportions depend on all the weights. With less {navn[i]}, "
                                                                                              "another split between the other three is better."),
               F("It is wrong, because the weights no longer add up to 1", "They do add up to 1. The friend moved exactly what was cut."),
               F("It is wrong, because the money that is cut must go to the risk-free asset", "The tangent portfolio holds only risky assets. The risk-free asset comes in "
                                                                                             "afterwards, with y<sup>*</sup>.")]
        kort = (f"<p><b>Run Solver again.</b> The friend's portfolio is allowed and has a Sharpe ratio of {tall(s1, 4)}. The best one that keeps the rule has {tall(s2, 4)}.</p>")
        full = (HVA_GRENSE + "<p><b>Step 1: test the rules.</b> The friend has no weight above 0.4, none below zero and a sum of 1. The portfolio is allowed.</p>"
                "<p><b>Step 2: ask if it is the best one.</b> When one weight is held back, the best size of each of the others depends on how it moves together with the rest. "
                "An even split ignores that.</p>"
                "<p><b>Step 3: let Solver do it.</b> Add the line weights &lt;= 0.4 and tick the box.</p>"
                + _snudd([""] + navn + ["Sharpe ratio"], [["Without limits"] + [tall(x, 4) for x in beste + [s0]], ["Your friend"] + [tall(x, 4) for x in hånd + [s1]],
                                                         ["Solver, max 40%"] + [tall(x, 4) for x in rett + [s2]]])
                + "<p><b>Check.</b> The order is as it must be: no limits first, then Solver with the limit, then any other portfolio that keeps the limit.</p>"
                  "<p><b>Remember:</b> a new rule means a new run. Never repair weights by hand.</p>")
        return sporsmal(q, alt, kort, full)

    if form in ("fri", "fortsatt"):
        # Taket rører ingen vekt: samme svar etter at det flyttes.
        fra, til = r.choice([(50, 70), (50, 80), (60, 80), (60, 100)]) if form == "fri" else r.choice([(70, 50), (80, 60), (80, 50), (60, 50)])
        if not 0.3 < størst < min(fra, til) / 100 - 0.03 or min(beste) < 0.02:
            raise Avvis("taket skal ikke røre noen vekt")
        w, ny = beste, beste
    elif form == "binder":
        fra, til = r.choice([(30, 50), (35, 60), (40, 60), (40, 70)])
        w = _medgrense(mu, S, rf, 0, fra / 100)
        ny = _medgrense(mu, S, rf, 0, til / 100)
        if sum(abs(x - fra / 100) < 1e-9 for x in w) != 1 or min(w) < 0.02:
            raise Avvis("nøyaktig én vekt skal ligge i taket")
    else:  # strammere
        fra, til = r.choice([(60, 40), (70, 40), (80, 50), (60, 35)])
        if not til / 100 + 0.06 < størst < fra / 100 - 0.03 or min(beste) < 0.02:
            raise Avvis("den største vekten skal ligge mellom de to takene")
        w, ny = beste, _medgrense(mu, S, rf, 0, til / 100)
    s1, s2 = _stat(w, mu, S, rf)[3], _stat(ny, mu, S, rf)[3]
    if form in ("binder", "strammere") and abs(s1 - s2) < 0.012 * s1:
        raise Avvis("for liten virkning")
    i = max(range(4), key=lambda j: w[j])
    opp = til > fra
    q = (f"<p>You find the tangent portfolio of four stocks without short sales and with at most {fra}% in each stock. The numbers are {tid}.</p>{_utskrift(M, w)}"
         f"<p>Then you {'raise' if opp else 'lower'} the ceiling to {til}% and run Solver again. What happens to the Sharpe ratio?</p>")
    tekst = {"opp": "It goes up, because a weight that was held back is set free", "likt": "It stays the same, because no weight touches either ceiling",
             "ned": "It goes down, because the best mix breaks the new ceiling", "div": "It goes up, because a tighter ceiling spreads the risk better",
             "a": "It depends on how risk averse the investor is"}
    rett = {"fri": "likt", "fortsatt": "likt", "binder": "opp", "strammere": "ned"}[form]
    fell = {"opp": f"Look at the weights. None of them is at {fra}%, so none was held back." if form == "fri" else
                   "The ceiling is lowered. That holds weights back, it does not set any free.",
            "likt": f"Look at the largest weight. It is {'exactly at the old ceiling' if form == 'binder' else 'above the new ceiling'}, so the change matters.",
            "ned": "A higher ceiling takes no portfolios away. The old one is still allowed, so the result cannot be worse." if opp else
                   "Look at the largest weight. It is below the new ceiling too, so the mix is still allowed.",
            "div": "The Sharpe ratio already counts the gain from spreading the risk. Solver would have chosen that mix if it were better.",
            "a": "Risk aversion decides how much goes into the tangent portfolio. It does not decide what the portfolio contains."}
    fast = [k for k in ("opp", "likt", "ned") if k != rett]
    if not opp:
        fast = [k if k != "opp" else "div" for k in fast]
    alt = [R(tekst[rett])] + [F(tekst[k], fell[k]) for k in fast + ["a"]]
    if rett == "likt":
        kort = (f"<p><b>Nothing happens.</b> The largest weight is {navn[i]} with {tall(w[i], 4)}, below both {fra}% and {til}%. The ceiling was never in the way, so the Sharpe "
                f"ratio is still {tall(s1, 4)}.</p>")
        midt = (f"<p><b>Step 1: find the largest weight.</b> {navn[i]} with {tall(w[i], 4)}.</p>"
                f"<p><b>Step 2: compare it with the ceilings.</b> It is below {fra}% and below {til}%. No weight touches a ceiling, neither before nor after.</p>"
                "<p><b>Step 3: draw the conclusion.</b> The portfolio is the best one even without a ceiling. Moving a wall that nobody leans on changes nothing. Same weights, same "
                f"Sharpe ratio: {tall(s1, 4)}.</p>")
    elif rett == "opp":
        kort = (f"<p><b>It goes up.</b> {navn[i]} sits exactly at {fra}%, so the ceiling holds it back. With {til}% the Sharpe ratio rises from {tall(s1, 4)} to {tall(s2, 4)}.</p>")
        midt = (f"<p><b>Step 1: find the largest weight.</b> {navn[i]} with {tall(w[i], 4)}, exactly at the ceiling. That is no accident: Solver wants more of it.</p>"
                f"<p><b>Step 2: move the ceiling.</b> Between {fra}% and {til}% there are now new portfolios. The old one is still allowed, so the result cannot be worse.</p>"
                "<p><b>Step 3: look at the new run.</b></p>" + _snudd([""] + navn + ["Sharpe ratio"], [[f"Max {fra}%"] + [tall(x, 4) for x in w + [s1]],
                                                                                                       [f"Max {til}%"] + [tall(x, 4) for x in ny + [s2]]]))
    else:
        kort = (f"<p><b>It goes down.</b> {navn[i]} has {tall(w[i], 4)} today, which is more than {til}%. The best mix is no longer allowed. The Sharpe ratio falls from "
                f"{tall(s1, 4)} to {tall(s2, 4)}.</p>")
        midt = (f"<p><b>Step 1: find the largest weight.</b> {navn[i]} with {tall(w[i], 4)}. It is below the old ceiling of {fra}%, so the old limit did nothing.</p>"
                f"<p><b>Step 2: compare it with the new ceiling.</b> It is above {til}%. The best portfolio is no longer allowed.</p>"
                "<p><b>Step 3: look at the new run.</b></p>" + _snudd([""] + navn + ["Sharpe ratio"], [[f"Max {fra}%"] + [tall(x, 4) for x in w + [s1]],
                                                                                                       [f"Max {til}%"] + [tall(x, 4) for x in ny + [s2]]]))
    full = (HVA_GRENSE + midt + "<p><b>Check.</b> A higher ceiling can never lower the Sharpe ratio. A lower ceiling can never raise it. In both cases it may stay the same.</p>"
            "<p><b>Remember:</b> a weight exactly at a limit means that the limit costs something.</p>")
    return sporsmal(q, alt, kort, full)


# ---------------------------------------------------------------------------
# marko-xl-videre · Fra Solver-vektene til y*, endelige vekter og kroner
# ---------------------------------------------------------------------------
H_VIDERE = hjelp3(
    "Solver has found the best risky mix, which is the same for all investors. Now you find how much of it this investor holds.",
    "y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²), on the formula sheet. Final weight of a stock = y<sup>*</sup> × its weight in the "
    "tangent portfolio. Risk-free weight = 1 − y<sup>*</sup>. Expected return on everything = r<sub>f</sub> + y<sup>*</sup>(E(r<sub>P</sub>) − r<sub>f</sub>).",
    "<p><b>Step 1: read the right cells.</b> You need the excess return and the variance of the tangent portfolio, not of one stock.</p>"
    "<p><b>Step 2: the share.</b> Divide the excess return by risk aversion times variance. If the text gives a target for σ instead of A, the share is the target "
    "divided by σ<sub>P</sub>.</p>"
    "<p><b>Step 3: spread it.</b> Multiply the share by each weight in the tangent portfolio. For an amount, multiply by her wealth at the end.</p>"
    "<p><b>Watch out:</b> the weights from Solver add up to one, but they are shares of the risky part only.</p>")

HVA_VIDERE = ("<p><b>What comes after Solver.</b> The tangent portfolio is the best risky mix for everyone. Each investor then decides how much of her money to put in it. That "
              "share is y<sup>*</sup>. A stock's final weight is y<sup>*</sup> times its weight in the mix. The rest, 1 − y<sup>*</sup>, is risk-free.</p>")


def _resultatark(M, t, vis, vekter="Tangent weights"):
    """Svararket etter Solver med radene i vis. Verdiene er de avrundede som står i cellene."""
    E, v, sd, sh = _stat(t, M["mu"], M["S"], M["rf"])
    mnd = M["slag"] == "måned"
    u = dict(E=rund(E, 5), var=rund(v, 6), sdP=rund(sd, 4), S=rund(sh, 4), rf=M["rf"], h=[rund(x, 6) for x in _mv(M["S"], t)])
    drf = 4 if mnd or abs(rund(M["rf"], 3) - M["rf"]) > 1e-9 else 3
    tekst = dict(E=[tall(u["E"], 5)], var=[tall(u["var"], 6)], sdP=[tall(u["sdP"], 4)], S=[tall(u["S"], 4)], rf=[tall(u["rf"], drf)], h=[tall(x, 6) for x in u["h"]])
    rader = [[""] + M["navn"], [vekter] + [tall(x, 4) for x in t]] + [[ETIKETT[k]] + tekst[k] for k in vis]
    if len(t) > 3:
        # Fire aksjer i bredden er for mye på en telefon: vektene under hverandre.
        rader = [[vekter]] + [[a, tall(x, 4)] for a, x in zip(M["navn"], t)] + rader[2:]
    u["t"] = {k: v_[0] for k, v_ in tekst.items()}
    return _ramme(rader), u


@familie("marko-xl-videre", tema="marko", antall=10, tittel="Excel: from the Solver weights to y*, final weights and amounts", hjelp=H_VIDERE)
@_former(["vekt", "y", "kroner", "lån", "hjelperad", "sigma", "avkastning", "skaler", "short", "y_sharpe"])
def _(r, form):
    n = 3 if form == "hjelperad" else r.choice([3, 4])
    M = _marked(r, n, r.choice(["år", "måned"]), svak=form == "short", tmin=-0.9 if form == "short" else -0.6, tmax=1.6 if form == "short" else 1.3)
    t = _avrund(_tangent(M["mu"], M["S"], M["rf"]))
    navn, rf = M["navn"], M["rf"]
    tid = "The numbers are monthly." if M["slag"] == "måned" else "The numbers are annual."
    start = f"<p>Solver has found the tangent portfolio of {ORD[n]} stocks. {tid}</p>"
    A = r.choice([2, 3, 4, 5, 6, 8])
    W = r.choice([200, 300, 400, 500, 600, 800, 1000, 1500, 2000]) * 1000
    ark, u = _resultatark(M, t, {"hjelperad": ["h", "E", "rf"], "y_sharpe": ["sdP", "S"], "sigma": ["E", "sdP", "rf"]}.get(form, ["E", "var", "sdP", "rf"]))
    E, v, sd, tx = u["E"], u["var"], u["sdP"], u["t"]
    ex = E - rf
    y = ex / (A * v)
    if form not in ("hjelperad", "sigma", "skaler") and (not 0.3 < y < 2.6 or abs(y - 1) < 0.09):
        raise Avvis("urimelig y*")
    i = max(range(n), key=lambda j: t[j]) if form in ("vekt", "kroner") and r.random() < 0.4 else r.choice(range(n))
    if form == "short":
        i = min(range(n), key=lambda j: t[j])
    wi, ti = t[i], tall(t[i], 4)
    if form in ("vekt", "kroner", "sigma") and not 0.12 < wi < 0.9 or form == "short" and not -0.85 < wi < -0.12:
        raise Avvis("vekten egner seg ikke")
    nytte = f"An investor has U = E(r) − ½Aσ² with A = {A}"
    dy = 5 if form == "avkastning" else 4
    s_y = (f"<p><b>Step 1: the share in the tangent portfolio.</b> y<sup>*</sup> = ({tx.get('E')} − {tx.get('rf')})/({A} × {tx.get('var')}) = {tall(ex, 5)}/{tall(A * v, 6)} = "
           f"{tall(y, dy)}.</p>")
    f_sd = "This divides by A times σ<sub>P</sub>. The formula has the variance."
    f_rf = "The risk-free rate is not subtracted from the expected return before you divide."
    f_halv = "There is an extra ½ in the denominator. It disappears when you maximise the utility function."
    lån = (f"She borrows {_pct(y - 1, 1)} of her own wealth and puts everything in the tangent portfolio." if y > 1 else
           f"The rest, {_pct(1 - y, 1)}, is in the risk-free asset.")

    if form == "y":
        q = start + ark + f"<p>{nytte}. What share of her money should she put in the tangent portfolio?</p>"
        feller = _velg(y, [(ex / (A * sd), f_sd), (E / (A * v), f_rf), (2 * y, f_halv), (ex / v, "The risk aversion is missing in the denominator."),
                           (1 - y, "This is the share in the risk-free asset.")], mind=0.01)
        kort = f"<p><b>{tall(y, 3)}.</b> y<sup>*</sup> = ({tx['E']} − {tx['rf']})/({A} × {tx['var']}). {lån}</p>"
        full = (HVA_VIDERE + f"<p><b>Step 1: the excess return.</b> {tx['E']} − {tx['rf']} = {tall(ex, 5)}.</p>"
                f"<p><b>Step 2: the price of risk for her.</b> A × variance = {A} × {tx['var']} = {tall(A * v, 6)}.</p>"
                f"<p><b>Step 3: divide.</b> {tall(ex, 5)}/{tall(A * v, 6)} = {tall(y, 4)}. {lån}</p>"
                f"<p><b>Check.</b> The Sharpe ratio is {tall(ex, 5)}/{tx['sdP']} = {tall(ex / sd, 4)}. Divided by A × σ<sub>P</sub> it gives the same share: "
                f"{tall(ex / sd, 4)}/({A} × {tx['sdP']}) = {tall(ex / sd / (A * sd), 3)}.</p>"
                "<p><b>Remember:</b> in the sheet the variance and σ<sub>P</sub> stand right above each other. Point at the right one.</p>")
        return sporsmal(q, _alt(y, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0051)))

    if form == "vekt":
        svar = y * wi
        q = start + ark + f"<p>{nytte} and can lend and borrow at r<sub>f</sub>. What share of her total wealth ends up in {navn[i]}?</p>"
        feller = _velg(svar, [(wi, "This is the weight inside the tangent portfolio. Multiply it by the share she puts there."), (ex / (A * sd) * wi, f_sd),
                              (y, "This is the share in all the stocks together. Multiply it by the weight of the one stock."), (wi / y, "The weight is divided by "
                                                                                                                              "y<sup>*</sup>. It should be multiplied."),
                              ((1 - y) * wi, "This uses the risk-free share. The stocks sit in the risky part.")], mind=0.006)
        kort = f"<p><b>{tall(svar, 3)}.</b> y<sup>*</sup> = {tall(y, 4)}, times {gen(navn[i])} weight {ti} in the tangent portfolio. {lån}</p>"
        vist = [tall(y * x, 3) for x in t] + [tall(1 - y, 3)]
        if _avr(vist):
            vist = [tall(y * x, 4) for x in t] + [tall(1 - y, 4)]
        full = (HVA_VIDERE + s_y + f"<p><b>Step 2: the stock.</b> {navn[i]} is {ti} of the tangent portfolio: {tall(y, 4)} × {ti} = {tall(svar, 4)}.</p>"
                f"<p><b>Step 3: the rest.</b> {lån}</p>"
                + _snudd([""] + navn + ["Risk-free"], [["Final weights"] + vist])
                + f"<p><b>Check.</b> The final weights add up to 1, with the risk-free share included{_avr(vist)}.</p>"
                  "<p><b>Remember:</b> hand in the final weights, not the Solver weights. Forgetting the last multiplication costs easy points.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0011)))

    if form in ("kroner", "short"):
        svar = abs(y * wi * W)
        neg = form == "short"
        hva = (f"For how much does she sell {navn[i]} short? Answer with a positive amount." if neg else f"How much money does she invest in {navn[i]}?")
        q = start + ark + f"<p>{nytte}. She has {_nok(W)} and can lend and borrow at r<sub>f</sub>. {hva}</p>"
        feller = _velg(svar, [(abs(wi) * W, "This puts exactly all her money in the tangent portfolio. Find out how much she wants there first."),
                              (abs(ex / (A * sd) * wi * W), f_sd), (y * W, "This is the amount in the tangent portfolio as a whole. The stock is only a part of it."),
                              (abs(wi) * W / y, "Her money is divided by y<sup>*</sup>. It should be multiplied."),
                              (abs((1 - y) * wi * W), "This uses the risk-free share. The stocks sit in the risky part.")], rel=0.03)
        kort = (f"<p><b>{_nok(svar)}.</b> y<sup>*</sup> = {tall(y, 4)}. Then {_nok(W)} × {tall(y, 4)} × {_par(ti)} = {_nok(y * wi * W)}"
                f"{', which is a short position' if neg else ''}.</p>")
        vist = [tall(y * x * W) for x in t] + [tall((1 - y) * W)]
        full = (HVA_VIDERE + s_y
                + f"<p><b>Step 2: the amount in the tangent portfolio.</b> {tall(y, 4)} × {_nok(W)} = {_nok(y * W)}.</p>"
                + f"<p><b>Step 3: the stock.</b> {navn[i]} has weight {ti} in the mix: {_par(ti)} × {_nok(y * W)} = {_nok(y * wi * W)}."
                + (" The minus sign means that she borrows the shares and sells them. The money goes into the other stocks." if neg else "") + "</p>"
                + _snudd([""] + navn + ["Risk-free"], [["Amount in NOK"] + vist])
                + f"<p><b>Check.</b> The amounts add up to {_nok(W)}{_avr(vist, W)}.</p>"
                  "<p><b>Remember:</b> wealth × y<sup>*</sup> × weight in the mix. Three factors, in any order.</p>")
        return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.005))

    if form == "lån":
        svar = abs(1 - y) * W
        låner = y > 1
        q = (start + ark + f"<p>{nytte}. She has {_nok(W)} of her own. How much does she {'borrow at the risk-free rate' if låner else 'put in the risk-free asset'}?</p>")
        feller = _velg(svar, [(y * W, "This is what she has in the tangent portfolio. The question is about the difference to her own money."),
                              (abs(1 - ex / (A * sd)) * W, f_sd), (abs(1 - E / (A * v)) * W, f_rf), (abs(1 - 1 / y) * W, "The share is turned upside down. y<sup>*</sup> is measured in her "
                                                                                                                          "own money, not the other way round."),
                              (abs(1 - 2 * y) * W, f_halv)], rel=0.03)
        kort = (f"<p><b>{_nok(svar)}.</b> y<sup>*</sup> = {tall(y, 4)}, so the risk-free share is 1 − {tall(y, 4)} = {tall(1 - y, 4)}. Times {_nok(W)}.</p>")
        full = (HVA_VIDERE + s_y
                + f"<p><b>Step 2: the risk-free share.</b> 1 − {tall(y, 4)} = {tall(1 - y, 4)}. {'A negative share is a loan.' if låner else 'A positive share is money she lends.'}</p>"
                  f"<p><b>Step 3: the amount.</b> {_par(tall(1 - y, 4))} × {_nok(W)} = {_nok((1 - y) * W)}.</p>"
                  f"<p><b>Check.</b> She holds {_nok(y * W)} in stocks. {'Minus the loan' if låner else 'Plus the risk-free money'} that is {_nok(W)}, what she started with.</p>"
                  "<p><b>Remember:</b> the weights from Solver are not needed here. The size of the loan only depends on y<sup>*</sup>.</p>")
        return sporsmal(q, _alt(svar, feller, _nok), kort, full, tall=tallsvar(enhet="NOK", rel=0.005, abs=0.0006 * W))

    if form == "avkastning":
        svar = rf + y * ex
        per = "month" if M["slag"] == "måned" else "year"
        q = start + ark + f"<p>{nytte} and holds the best mix of the tangent portfolio and the risk-free asset. What is the expected return per {per} on all her money?</p>"
        feller = _velg(svar, [(E, "This is the expected return of the tangent portfolio. She does not have exactly all her money there."),
                              (y * E, "The risk-free part is missing. It costs interest when she borrows and earns interest when she lends."),
                              (y * ex, "This is the expected excess return. Add the risk-free rate."), (rf + ex / (A * sd) * ex, f_sd),
                              (y * E + abs(1 - y) * rf + (0 if y > 1 else 0.5 * rf), "The interest has the wrong sign. When she borrows, she pays.") if y > 1 else (None, "")],
                       rel=0.03, mind=0.0009)
        kort = (f"<p><b>{_pct(svar)}.</b> y<sup>*</sup> = {tall(y, dy)}. Then r<sub>f</sub> + y<sup>*</sup> × excess return = {tx['rf']} + {tall(y, dy)} × {tall(ex, 5)} = "
                f"{tall(svar, 5)}.</p>")
        full = (HVA_VIDERE + s_y
                + f"<p><b>Step 2: the expected return.</b> {tx['rf']} + {tall(y, dy)} × {tall(ex, 5)} = {tall(svar, 5)}, or {_pct(svar)} "
                  f"per {per}.</p>"
                  f"<p><b>Step 3: the risk that comes with it.</b> σ = y<sup>*</sup> × σ<sub>P</sub> = {tall(y, 4)} × {tx['sdP']} = {tall(y * sd, 4)}.</p>"
                  f"<p><b>Check.</b> Weighted the other way: {tall(y, dy)} × {tx['E']} + ({tall(1 - y, dy)}) × {tx['rf']} = {tall(y * E + (1 - y) * rf, 5)}.</p>"
                  "<p><b>Remember:</b> the Sharpe ratio of her total portfolio is the same as for the tangent portfolio. She only moves along the line.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**dict(PROSENT, abs=0.081)))

    if form == "hjelperad":
        h = u["h"]
        v2 = _prikk(t, h)
        svar = ex / v2 ** 0.5
        ledd = " + ".join(f"{_par(tall(a, 4))} × {_par(tall(b, 6))}" for a, b in zip(t, h))
        q = (start + ark + "<p>The helper row is weights × covariance matrix. What Sharpe ratio should the sheet show?</p>")
        egen = sum((a * s) ** 2 for a, s in zip(t, M["sd"])) ** 0.5
        feller = _velg(svar, [(E / v2 ** 0.5, "The risk-free rate is not subtracted from the expected return."),
                              (ex / sum(h) ** 0.5 if sum(h) > 0 else None, "The helper row is added up without the weights. Each cell must be weighted once more."),
                              (ex / v2, "This divides by the variance. Take the square root first."),
                              (ex / (sum(h) / 3) ** 0.5, "This takes the plain average of the helper row. The weights must be used."),
                              (ex / egen, "This counts only the stocks' own variances. The helper row already has the covariances in it.")], mind=0.004)
        kort = (f"<p><b>{tall(svar, 3)}.</b> Weight the helper row once more: the variance is {tall(v2, 6)}, so σ<sub>P</sub> = {tall(v2 ** 0.5, 5)}. Then {tall(ex, 5)}/"
                f"{tall(v2 ** 0.5, 5)}.</p>")
        full = ("<p><b>What the helper row gives you.</b> Each cell is the covariance between one stock and the portfolio. When you weight the cells with the same weights once "
                "more, you get the covariance of the portfolio with itself, which is its variance.</p>"
                f"<p><b>Step 1: the variance.</b> {ledd} = {tall(v2, 6)}.</p>"
                f"<p><b>Step 2: the standard deviation.</b> √{tall(v2, 6)} = {tall(v2 ** 0.5, 5)}.</p>"
                f"<p><b>Step 3: the Sharpe ratio.</b> ({tx['E']} − {tx['rf']})/{tall(v2 ** 0.5, 5)} = {tall(svar, 4)}.</p>"
                "<p><b>Check.</b> At the tangent portfolio each stock's excess return divided by its cell in the helper row gives the same number: excess return over variance, "
                f"{tall(ex / v2, 2)}.</p>"
                "<p><b>Remember:</b> SUMPRODUCT of the helper row and the weights is the variance. This is all that the matrix formula does.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0032)))

    if form == "sigma":
        mål = r.choice([0.04, 0.05, 0.06, 0.08]) if M["slag"] == "måned" else r.choice([0.08, 0.1, 0.12, 0.15, 0.2, 0.25])
        y2 = mål / sd
        svar = y2 * wi
        if not 0.3 < y2 < 2.2 or abs(y2 - 1) < 0.12:
            raise Avvis("urimelig andel")
        q = (start + ark + f"<p>An investor mixes the tangent portfolio with the risk-free asset. She wants a total standard deviation of {_ep(mål)}"
             f"{' per month' if M['slag'] == 'måned' else ''}. What share of her wealth ends up in {navn[i]}?</p>")
        feller = _velg(svar, [(wi, "This is the weight inside the tangent portfolio. Scale it by the share she puts there."),
                              (wi / y2, "The share is turned upside down. More risk than the tangent portfolio means a share above 1, less risk means below 1."),
                              (y2, "This is the share in all the stocks together. Multiply it by the weight of the one stock."),
                              ((mål / sd) ** 2 * wi, "This uses variances. The standard deviation of the mix is proportional to the share itself."),
                              ((1 - y2) * wi, "This uses the risk-free share. The stocks sit in the risky part.")], mind=0.006)
        kort = (f"<p><b>{tall(svar, 3)}.</b> The risk-free asset has no risk, so the share is {_et(mål)}/{tx['sdP']} = {tall(y2, 4)}. Times {gen(navn[i])} weight {ti}.</p>")
        full = (HVA_VIDERE + "<p><b>Step 1: use what the risk-free asset does.</b> It has no variance and no covariance with anything. The total σ is therefore the share in the "
                "tangent portfolio times σ<sub>P</sub>.</p>"
                f"<p><b>Step 2: find the share.</b> {_et(mål)} = y × {tx['sdP']}, so y = {tall(y2, 4)}. No risk aversion is needed, because the text has already chosen the "
                "risk.</p>"
                f"<p><b>Step 3: the stock.</b> {tall(y2, 4)} × {ti} = {tall(svar, 4)}.</p>"
                f"<p><b>Check.</b> {'She takes more risk than the tangent portfolio, so she borrows' if y2 > 1 else 'She takes less risk than the tangent portfolio, so she lends'}: "
                f"the risk-free share is {tall(1 - y2, 4)}.</p>"
                "<p><b>Remember:</b> a target for the total σ replaces the formula with A. Do not run Solver again, the risky mix is unchanged.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0011)))

    if form == "skaler":
        A1, A2 = r.choice([(2, 4), (2, 5), (2, 6), (3, 5), (3, 6), (4, 8), (3, 4), (4, 6), (4, 3), (5, 3), (6, 4)])
        y1 = r.randrange(60, 261, 5) / 100
        y2 = y1 * A1 / A2
        if abs(y1 - 1) < 0.1 or abs(y2 - 1) < 0.08 or not 0.25 < y2 < 2.6:
            raise Avvis("urimelige andeler")
        svar = 1 - y2
        k1 = 1 - y1
        feller = _velg(svar, [(k1 * A1 / A2, "The risk-free weight itself does not scale with A. The share in the risky mix does."),
                              (1 - y1 * A2 / A1, "The scaling goes the wrong way. Higher risk aversion means a smaller risky share."),
                              (y2, "This is the share in the tangent portfolio. The question is about the risk-free part."),
                              (k1, "This is the first investor's weight. The second one has another risk aversion.")], rel=0.03, mind=0.012)
        q = (f"<p>Two investors have U = E(r) − ½Aσ² and use the same sheet, so they agree on the tangent portfolio. The first one has A = {A1}. In her final portfolio the "
             f"risk-free asset has the weight {tall(k1, 2)}.</p><p>The second one has A = {A2}. What weight does the risk-free asset get in her final portfolio?</p>")
        kort = (f"<p><b>{tall(svar, 3)}.</b> The first one has y<sup>*</sup> = 1 − {_par(tall(k1, 2))} = {tall(y1, 2)}. The share is proportional to 1/A, so the second one has "
                f"{tall(y1, 2)} × {A1}/{A2} = {tall(y2, 4)}.</p>")
        full = (HVA_VIDERE + f"<p><b>Step 1: from the risk-free weight to the share.</b> The first one has y<sup>*</sup> = 1 − {_par(tall(k1, 2))} = {tall(y1, 2)} in the tangent "
                "portfolio.</p>"
                "<p><b>Step 2: scale the share.</b> y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²). Only A differs between the two, so A × y<sup>*</sup> is the same "
                f"for both: {A1} × {tall(y1, 2)} = {_et(A1 * y1, 0, 4)}. The second one has {_et(A1 * y1, 0, 4)}/{A2} = {tall(y2, 4)}.</p>"
                f"<p><b>Step 3: back to the risk-free weight.</b> 1 − {tall(y2, 4)} = {tall(svar, 4)}.</p>"
                f"<p><b>Check.</b> {'Higher' if A2 > A1 else 'Lower'} risk aversion gives a {'smaller' if A2 > A1 else 'larger'} risky share and a {'larger' if A2 > A1 else 'smaller'} "
                "risk-free weight.</p>"
                "<p><b>Remember:</b> the exam often has two investors. You do not need a new Solver run for the second one, only a new A.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0011)))

    # y_sharpe: bare Sharpe-raten og σ er kopiert fra arket
    S = u["S"]
    y3 = S / (A * sd)
    if not 0.3 < y3 < 2.6 or abs(y3 - 1) < 0.09:
        raise Avvis("urimelig y*")
    q = start + ark + (f"<p>{nytte}. What share of her money should she put in the tangent portfolio? Everything you need is in the sheet.</p>")
    feller = _velg(y3, [(S / A, "The standard deviation is missing in the denominator."), (S / (A * sd ** 2), "The Sharpe ratio has already been divided by σ<sub>P</sub> once. "
                                                                                                              "Divide by σ<sub>P</sub> once more, not by the variance."),
                        (2 * y3, f_halv), (S * sd / A, "This multiplies by σ<sub>P</sub>. Go back to y<sup>*</sup> = excess return over A times variance."),
                        (1 - y3, "This is the share in the risk-free asset.")], mind=0.01)
    kort = (f"<p><b>{tall(y3, 3)}.</b> The Sharpe ratio is excess return over σ<sub>P</sub>. Divide by A × σ<sub>P</sub> and you have the formula on the sheet: {tx['S']}/({A} × "
            f"{tx['sdP']}).</p>")
    full = (HVA_VIDERE + "<p><b>Step 1: see what is missing.</b> The formula y<sup>*</sup> = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²) needs the excess return. The sheet shows only "
            "the Sharpe ratio and σ<sub>P</sub>.</p>"
            f"<p><b>Step 2: rebuild the excess return.</b> Sharpe ratio × σ<sub>P</sub> = {tx['S']} × {tx['sdP']} = {tall(S * sd, 5)}.</p>"
            f"<p><b>Step 3: divide by A × variance.</b> {tall(S * sd, 5)}/({A} × {tall(sd * sd, 6)}) = {tall(y3, 3)}. One σ<sub>P</sub> cancels, so y<sup>*</sup> = S/(Aσ<sub>P</sub>) "
            "directly.</p>"
            f"<p><b>Check.</b> {'She borrows to buy more than her own money can pay for.' if y3 > 1 else 'She keeps part of her money risk-free.'} The total risk is "
            f"y<sup>*</sup> × σ<sub>P</sub> = {tall(y3 * sd, 4)}, which is also S/A.</p>"
            "<p><b>Remember:</b> y<sup>*</sup> = S/(Aσ<sub>P</sub>) is the quickest way when the Sharpe ratio is on the screen.</p>")
    return sporsmal(q, _alt(y3, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0026)))


# ---------------------------------------------------------------------------
# marko-xl-sjekk · Kan vektene være optimale
# ---------------------------------------------------------------------------
H_SJEKK_T = hjelp3(
    "You test whether a set of weights is the tangent portfolio. At the top no small change helps, so all the stocks must be equally good buys.",
    "A stock's cell in the helper row is the risk it adds to the portfolio. Reward per unit of added risk = its excess return divided by its cell. At the tangent "
    "portfolio this number is the same for every stock.",
    "<p><b>Step 1: the excess returns.</b> Subtract the risk-free rate from each expected return.</p>"
    "<p><b>Step 2: divide.</b> Each excess return over the cell right below in the helper row.</p>"
    "<p><b>Step 3: compare.</b> If the answers are equal, you are done. If not, take weight from the stock with the lowest number and give it to the one with the highest.</p>"
    "<p><b>Watch out:</b> a high expected return is not enough. What counts is the reward for the risk the stock adds here.</p>")
H_SJEKK_V = hjelp3(
    "You test whether a set of weights has the lowest possible risk. At the bottom no small change helps, so all the stocks must add the same risk.",
    "A stock's cell in the helper row is its covariance with the portfolio, which is the risk it adds. At the minimum-variance portfolio all the cells are equal.",
    "<p><b>Step 1: look at the helper row.</b> Are all the cells equal? Then no change can lower the risk.</p>"
    "<p><b>Step 2: find the largest and the smallest cell.</b> The largest one shows the stock that adds most risk.</p>"
    "<p><b>Step 3: move weight.</b> Take from the stock with the largest cell and give to the one with the smallest.</p>"
    "<p><b>Watch out:</b> the expected returns do not matter here. The stock's own σ does not decide either, only its covariance with the portfolio.</p>")
H_SJEKK_K = hjelp3(
    "Everyone holds the same mix of stocks and only the split with the risk-free asset differs. So look at the risky part of her portfolio by itself.",
    "Share in stocks: y = 1 − risk-free weight. Optimal means that every stock weight is y times its weight in the tangent portfolio, where "
    "y = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²).",
    "<p><b>Step 1: the share in stocks.</b> One minus the weight of the risk-free asset.</p>"
    "<p><b>Step 2: the mix.</b> Divide each stock weight by that share. The answers add up to one and can be compared with the tangent portfolio.</p>"
    "<p><b>Step 3: the risk aversion.</b> If the mix is right, turn the formula for y around and solve it for A.</p>"
    "<p><b>Watch out:</b> any portfolio adds up to one. That alone does not make it the best one.</p>")

HVA_SJEKK_T = ("<p><b>The idea.</b> At the best portfolio every stock gives the same excess return for the risk it adds. If one stock paid better than another, you could move a "
               "little money and get a higher Sharpe ratio. The helper row holds the risk each stock adds.</p>")
HVA_SJEKK_V = ("<p><b>The idea.</b> A cell in the helper row is the covariance between one stock and the portfolio. It tells how much the risk grows when you add a little of that "
               "stock. At the lowest risk all the cells are equal. If not, you can move money from a high one to a low one.</p>")
HVA_SJEKK_K = ("<p><b>The idea.</b> All investors with the same data hold the same mix of stocks, the tangent portfolio. Risk aversion only decides how much of the money goes there. "
               "Two people can therefore have different weights, but never different proportions between the stocks.</p>")


@familie("marko-xl-sjekk", tema="marko", antall=9, type="tolkning", tittel="Excel: can these weights be optimal", hjelp=H_SJEKK_T)
@_former(["tang", "kompA", "var", "nei", "tang_ja", "kompA", "var", "ja", "tang"])
def _(r, form):
    M = _marked(r, 3, r.choice(["år", "måned"]))
    mu, S, rf, navn, sdv = M["mu"], M["S"], M["rf"], M["navn"], M["sd"]
    t = _avrund(_tangent(mu, S, rf))
    mnd = M["slag"] == "måned"
    drf = 4 if mnd or abs(rund(rf, 3) - rf) > 1e-9 else 3
    dh = 6 if mnd else 5
    tid = "The numbers are monthly." if mnd else "The numbers are annual."
    flytt = lambda a, b: f"Move some weight from {navn[a]} to {navn[b]}"

    if form in ("tang", "tang_ja"):
        w = t if form == "tang_ja" else _startvekter(r, 3)
        if form == "tang_ja" and min(t) < 0.1:
            raise Avvis("vil ha vanlige vekter")
        h = [rund(x, dh) for x in _mv(S, w)]
        if min(h) <= 0:
            raise Avvis("kovariansen må være positiv")
        m = [x - rf for x in mu]
        q_ = [a / b for a, b in zip(m, h)]
        E, v, sd, sh = _stat(w, mu, S, rf)
        ark = _ramme([[""] + navn, ["E(r)"] + [tall(x, M["dm"]) for x in mu], ["Weights"] + [_vt(x) for x in w], ["Helper row"] + [tall(x, dh) for x in h],
                      [ETIKETT["rf"], tall(rf, drf)]])
        q = (f"<p>You maximise the Sharpe ratio of three stocks. {tid} The helper row is weights × covariance matrix. These are the weights in the sheet now.</p>{ark}"
             "<p>Which change raises the Sharpe ratio?</p>")
        rek = sorted(range(3), key=lambda k: q_[k])
        lav, mid, høy = rek
        ja = "None. This is the tangent portfolio already"
        utregning = _tab([""] + navn, [["Excess return"] + [tall(x, 5) for x in m], ["Helper row"] + [tall(x, dh) for x in h], ["Reward per risk"] + [tall(x, 2) for x in q_]])
        if form == "tang":
            d = [a - (E - rf) / v * b for a, b in zip(m, h)]
            if sorted(range(3), key=lambda k: d[k]) != rek or q_[høy] < 1.15 * q_[mid] or q_[mid] < 1.15 * q_[lav]:
                raise Avvis("rekkefølgen skal være tydelig")
            ny = [x + (0.05 if k == høy else -0.05 if k == lav else 0) for k, x in enumerate(w)]
            s2 = _stat(ny, mu, S, rf)[3]
            if s2 <= sh * 1.004:
                raise Avvis("flyttet skal merkes")
            for a_, b_ in ((høy, lav), (høy, mid), (mid, lav)):
                if _stat([x + (0.01 if k == b_ else -0.01 if k == a_ else 0) for k, x in enumerate(w)], mu, S, rf)[3] >= sh:
                    raise Avvis("de gale flyttene skal senke Sharpe-raten")
            alt = [R(flytt(lav, høy)),
                   F(flytt(høy, lav), "This is the wrong way. It takes weight from the stock that pays best for the risk it adds."),
                   F(flytt(*((høy, mid) if r.random() < 0.5 else (mid, lav))), "The stock you take from pays better for its risk than the stock you give to."),
                   F(ja, "Then all three stocks would give the same excess return per unit of helper row. Work it out for two of them.")]
            kort = (f"<p><b>{flytt(lav, høy)}.</b> Excess return over helper row is {_liste([tall(x, 2) + ' for ' + n_ for x, n_ in zip(q_, navn)])}. {navn[høy]} pays best for the "
                    f"risk it adds and {navn[lav]} pays worst.</p>")
            full = (HVA_SJEKK_T + f"<p><b>Step 1: work out the reward per unit of risk.</b></p>{utregning}"
                    f"<p><b>Step 2: compare.</b> The numbers differ, so this is not the tangent portfolio. {navn[høy]} is highest and {navn[lav]} is lowest.</p>"
                    f"<p><b>Step 3: move weight.</b> Five percentage points from {navn[lav]} to {navn[høy]} raise the Sharpe ratio from {tall(sh, 4)} to {tall(s2, 4)}. Solver keeps "
                    f"doing this until the three numbers are equal, at {_liste([tall(x, 3) for x in t])}.</p>"
                    "<p><b>Check.</b> At the top the common number equals the excess return of the portfolio divided by its variance.</p>"
                    "<p><b>Remember:</b> this is how you test a Solver answer in ten seconds: one extra row, equal numbers or not.</p>")
        else:
            if max(q_) / min(q_) > 1.006:
                raise Avvis("avrundingen gir for ulike tall")
            a_, b_ = max(range(3), key=lambda k: mu[k]), min(range(3), key=lambda k: mu[k])
            c_ = 3 - a_ - b_
            alt = [R(ja), F(flytt(b_, a_), "That moves money to the stock with the highest expected return. It also adds the most risk, exactly in step with the return."),
                   F(flytt(a_, b_), "That moves money to the stock with the lowest helper cell. It also pays the least, exactly in step with the risk."),
                   F(flytt(c_, a_), "Work out excess return over helper row for the two stocks. There is nothing to gain from moving money between them.")]
            if min(range(3), key=lambda k: h[k]) != b_:
                raise Avvis("den laveste avkastningen skal ha den laveste kovariansen")
            kort = (f"<p><b>None.</b> Excess return over helper row is {_liste([tall(x, 2) for x in q_])}. The numbers are equal apart from rounding, so no stock pays better for its risk "
                    "than another.</p>")
            full = (HVA_SJEKK_T + f"<p><b>Step 1: work out the reward per unit of risk.</b></p>{utregning}"
                    "<p><b>Step 2: compare.</b> The three numbers are equal apart from rounding.</p>"
                    f"<p><b>Step 3: draw the conclusion.</b> A small move between any two stocks changes return and risk in the same proportion. The Sharpe ratio, {tall(sh, 4)}, cannot "
                    "get higher.</p>"
                    f"<p><b>Check.</b> The common number equals excess return over variance for the whole portfolio: {tall(E - rf, 5)}/{tall(v, 6)} = {tall((E - rf) / v, 2)}.</p>"
                    "<p><b>Remember:</b> the stock with the highest expected return is not a better buy when it adds correspondingly more risk.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "var":
        w = _startvekter(r, 3)
        h = [rund(x, dh) for x in _mv(S, w)]
        rek = sorted(range(3), key=lambda k: h[k])
        lav, mid, høy = rek
        if min(h) <= 0 or h[mid] < 1.2 * h[lav] or h[høy] < 1.2 * h[mid]:
            raise Avvis("cellene skal være tydelig ulike")
        lavest_sd = min(range(3), key=lambda k: sdv[k])
        if lavest_sd == lav:
            raise Avvis("aksjen med lavest σ skal ikke ha lavest kovarians")
        sd = _stat(w, mu, S, rf)[2]
        ny = [x + (0.05 if k == lav else -0.05 if k == høy else 0) for k, x in enumerate(w)]
        sd2 = _stat(ny, mu, S, rf)[2]
        g = _minvar(S)
        ark = _ramme([[""] + navn, ["σ"] + [tall(x, 3) for x in sdv], ["Weights"] + [_vt(x) for x in w], ["Helper row"] + [tall(x, dh) for x in h],
                      [ETIKETT["sdP"], tall(sd, 4)]])
        q = (f"<p>You want the portfolio of three stocks with the lowest risk. {tid} The helper row is weights × covariance matrix. These are the weights in the sheet now.</p>{ark}"
             "<p>Which change lowers σ<sub>P</sub>?</p>")
        kandidater = [(høy, lav), (lav, høy), (lav, mid), (mid, høy)]
        gale = [(a_, b_) for a_, b_ in kandidater[1:]]
        gale = [gale[0], gale[1] if lavest_sd == mid else gale[2]]
        alt = [R(flytt(høy, lav)),
               F(flytt(*gale[0]), "This is the wrong way. It gives weight to the stock that adds the most risk to the portfolio."),
               F(flytt(*gale[1]), f"{navn[gale[1][1]]} {'has the lowest σ on its own' if gale[1][1] == lavest_sd else 'may look attractive'}, but it adds more risk to this portfolio than "
                                  "the stock you take from."),
               F("None. This is the minimum-variance portfolio already", "Then all the cells in the helper row would be equal. They are not.")]
        kort = (f"<p><b>{flytt(høy, lav)}.</b> In the helper row {navn[høy]} has the largest covariance with the portfolio and {navn[lav]} the smallest. Moving weight that way cuts the "
                "risk.</p>")
        full = (HVA_SJEKK_V + f"<p><b>Step 1: read the helper row.</b> {_liste([tall(x, dh) + ' for ' + n_ for x, n_ in zip(h, navn)])}. They differ, so this is not the minimum.</p>"
                f"<p><b>Step 2: find the ends.</b> {navn[høy]} adds the most risk, {navn[lav]} the least. {navn[lavest_sd]} has the lowest σ of its own, but that is not what counts in a "
                "portfolio.</p>"
                f"<p><b>Step 3: move weight.</b> Five percentage points from {navn[høy]} to {navn[lav]} take σ<sub>P</sub> from {tall(sd, 4)} to {tall(sd2, 4)}. Solver goes on until the cells "
                f"are equal, at {_liste([tall(x, 3) for x in g])}.</p>"
                "<p><b>Check.</b> Weights × helper row gives the variance. When all the cells are equal, each of them is the variance.</p>"
                "<p><b>Remember:</b> equal cells in the helper row means minimum variance. Equal reward per cell means tangent portfolio.</p>")
        if sd2 >= sd * 0.998:
            raise Avvis("flyttet skal merkes")
        return sporsmal(q, alt, kort, full, hjelp=H_SJEKK_V)

    # Komplett portefølje mot tangentporteføljen
    if min(t) < 0.12 or max(t) > 0.62:
        raise Avvis("vil ha vanlige vekter")
    E, v, sd, sh = _stat(t, mu, S, rf)
    E, v = rund(E, 5), rund(v, 6)
    if form == "kompA":
        krf = r.choice([-0.5, -0.4, -0.3, -0.25, -0.2, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5])
        y = 1 - krf
        A = (E - rf) / (y * v)
        if not 1.4 < A < 9.5:
            raise Avvis("urimelig A")
        egne = [y * x for x in t]
        ark = _ramme([[""] + navn, ["Tangent weights"] + [tall(x, 4) for x in t], [ETIKETT["E"], tall(E, 5)], ["Variance", tall(v, 6)], [ETIKETT["rf"], tall(rf, drf)]])
        q = (f"<p>Solver has found the tangent portfolio of three stocks. {tid}</p>{ark}"
             f"<p>An investor with U = E(r) − ½Aσ² holds {_liste([tall(x, 4) + ' in ' + n_ for x, n_ in zip(egne, navn)])}. The risk-free asset has the weight {tall(krf, 2)}. She says that "
             "this is the best portfolio for her.</p><p>What is her risk aversion A?</p>")
        feller = _velg(A, [((E - rf) / v, "This is the risk aversion of someone with exactly all her money in the tangent portfolio."),
                           (y * (E - rf) / v, "The share is multiplied in. It belongs in the denominator, next to the variance."),
                           ((E - rf) / (abs(krf) * v), "This uses the risk-free weight as the share. The share is what she has in stocks."),
                           ((E - rf) / (y * rund(sd, 4)), "This divides by the standard deviation. The formula has the variance."),
                           (E / (y * v), "The risk-free rate is not subtracted from the expected return.")], mind=0.05)
        kort = (f"<p><b>{tall(A, 3)}.</b> She has y = 1 − {_par(tall(krf, 2))} = {tall(y, 2)} in stocks, in the right mix. Then A = ({tall(E, 5)} − {tall(rf, drf)})/({tall(y, 2)} × "
                f"{tall(v, 6)}).</p>")
        full = (HVA_SJEKK_K + f"<p><b>Step 1: the share in stocks.</b> y = 1 − {_par(tall(krf, 2))} = {tall(y, 2)}.</p>"
                f"<p><b>Step 2: test the mix.</b> Divide her weights by {tall(y, 2)}: {', '.join(tall(x / y, 4) for x in egne)}. That is the tangent portfolio, so her claim can be "
                "true.</p>"
                "<p><b>Step 3: turn the formula around.</b> y = (E(r<sub>P</sub>) − r<sub>f</sub>)/(Aσ<sub>P</sub>²) gives A = (E(r<sub>P</sub>) − r<sub>f</sub>)/(yσ<sub>P</sub>²).</p>"
                f"<p><b>Step 4: put in the numbers.</b> {tall(E - rf, 5)}/({tall(y, 2)} × {tall(v, 6)}) = {tall(A, 3)}.</p>"
                f"<p><b>Check.</b> Someone with y = 1 would have A = {tall((E - rf) / v, 3)}. She {'borrows' if y > 1 else 'holds less'}, so her A must be {'lower' if y > 1 else 'higher'}.</p>"
                "<p><b>Remember:</b> a portfolio tells you the risk aversion of the person who chose it, but only if the mix of stocks is right.</p>")
        return sporsmal(q, _alt(A, feller, lambda x: tall(x, 3)), kort, full, hjelp=H_SJEKK_K, tall=tallsvar(**dict(VEKT, abs=0.014)))

    krf = r.choice([0.2, 0.25, 0.3, 0.4, 0.5])
    y = 1 - krf
    vis = [rund(x, 2) for x in t]
    if abs(sum(vis) - 1) > 1e-9 or min(abs(a - b) for a in vis for b in vis if a is not b) < 0.05:
        raise Avvis("tangentvektene skal være runde, ulike og summere til 1")
    egne = [x * y for x in vis]
    if form == "nei":
        a_, b_ = r.sample(range(3), 2)
        flyt = r.choice([0.06, 0.08, 0.1])
        egne = [x + (flyt if k == a_ else -flyt if k == b_ else 0) for k, x in enumerate(egne)]
        if min(egne) < 0.05:
            raise Avvis("vil ha positive vekter")
    ark = _ramme([["", *navn, "Risk-free"], ["Tangent weights"] + [tall(x, 2) for x in vis] + ["0"], ["Her weights"] + [tall(x, 3) for x in egne] + [tall(krf, 2)]])
    q = (f"<p>Solver has found the tangent portfolio of three stocks. An investor who agrees with your data holds the portfolio in the last row.</p>{ark}"
         "<p>Can it be the best portfolio for her?</p>")
    ja_r = "Yes, because the mix of the three stocks is the tangent portfolio"
    ja_f = "Yes, because the weights add up to 1 with the risk-free asset included"
    nei_r = "No, because the mix of the three stocks is not the tangent portfolio"
    nei_f = "No, because each stock has a lower weight than in the tangent portfolio" if all(a < b for a, b in zip(egne, vis)) else \
        "No, because the stock weights do not add up to 1 on their own"
    vet = "You cannot tell without knowing how risk averse she is"
    f_sum = "Every portfolio adds up to 1, good or bad. The sum proves nothing."
    f_lav = "They should be lower. She has only part of her money in stocks, so every weight is scaled down." if "lower" in nei_f else \
        "They should not. The rest of her money is in the risk-free asset."
    f_vet = "Risk aversion decides how much she has in stocks, not how the stocks are mixed. The mix can be tested without it."
    delt = [x / y for x in egne]
    if form == "ja":
        alt = [R(ja_r), F(ja_f, f_sum), F(nei_f, f_lav), F(vet, f_vet)]
        kort = (f"<p><b>Yes.</b> She has {tall(y, 2)} in stocks. Divided by {tall(y, 2)}, her weights are {_liste([tall(x, 2) for x in delt])}, exactly the tangent portfolio.</p>")
        dom = ("The mix is the tangent portfolio. For some risk aversion this is the best she can do, the one that gives y = " + tall(y, 2) + ".")
    else:
        alt = [R(nei_r), F(ja_f, f_sum), F(nei_f, f_lav), F(vet, f_vet)]
        kort = (f"<p><b>No.</b> She has {tall(y, 2)} in stocks. Divided by {tall(y, 2)}, her weights are {_liste([tall(x, 3) for x in delt])}, not "
                f"{_liste([tall(x, 2) for x in vis])}. Nobody should hold this mix.</p>")
        dom = ("The mix is not the tangent portfolio. She could get a higher expected return at the same risk, whatever her risk aversion is.")
    full = (HVA_SJEKK_K + f"<p><b>Step 1: the share in stocks.</b> y = 1 − {tall(krf, 2)} = {tall(y, 2)}.</p>"
            f"<p><b>Step 2: the mix inside the risky part.</b> Divide each stock weight by {tall(y, 2)}.</p>"
            + _tab([""] + navn, [["Her weights"] + [tall(x, 3) for x in egne], [f"Divided by {tall(y, 2)}"] + [tall(x, 3) for x in delt], ["Tangent weights"] + [tall(x, 2) for x in vis]])
            + f"<p><b>Step 3: compare.</b> {dom}</p>"
              "<p><b>Check.</b> You can also go the other way: tangent weight × y must give her weight, stock by stock.</p>"
              "<p><b>Remember:</b> the sum is 1 for every portfolio. What you test is the mix inside the risky part.</p>")
    return sporsmal(q, alt, kort, full, hjelp=H_SJEKK_K)


# ---------------------------------------------------------------------------
# marko-xl-tangent · To aktiva for hånd som fasit på Solver
# ---------------------------------------------------------------------------
H_TANG = hjelp3(
    "With only two risky assets there is an exact formula for the weights that Solver looks for. You use it to check the sheet.",
    "Highest Sharpe ratio: top for D = excess return of D × variance of E − excess return of E × covariance. The top for E is the same with D and E swapped. "
    "Weight of D = top for D/(top for D + top for E). Lowest risk: top for D = variance of E − covariance. Both are on the formula sheet.",
    "<p><b>Step 1: get the inputs right.</b> Subtract the risk-free rate from both expected returns. Square the σ's. If you are given a correlation, multiply it by both σ's to get "
    "the covariance.</p>"
    "<p><b>Step 2: work out the two tops.</b> One for each asset. The bottom of the fraction is simply their sum. The tops are tiny numbers, so do not round them.</p>"
    "<p><b>Step 3: divide.</b> The other weight is one minus the first.</p>"
    "<p><b>Watch out:</b> compare with the settings in Solver before you say that the sheet is wrong. A ticked box or a ceiling gives another answer than the formula.</p>")

HVA_TANG = ("<p><b>Why check by hand.</b> Solver only searches. It can stop too early, start in a bad place or keep an old constraint. With two assets the formula sheet gives the exact "
            "answer, so you can test your sheet in two minutes.</p>")


@familie("marko-xl-tangent", tema="marko", antall=8, tittel="Excel: check a Solver answer with the formula for two assets", hjelp=H_TANG)
@_former(["kov", "minvar", "boks", "korr", "tak", "minkorr", "sharpe", "mnd"])
def _(r, form):
    a = _Ark(2)
    slag = "måned" if form == "mnd" else "år"
    M = _marked(r, 2, slag, -0.75 if form == "boks" else 0.05, 1.75 if form == "boks" else 0.95, svak=form == "boks")
    mu, S, rf, sd, navn, d = M["mu"], M["S"], M["rf"], M["sd"], M["navn"], M["dm"]
    vD, vE, k = S[0][0], S[1][1], S[0][1]
    ro = None
    if form in ("korr", "minkorr"):
        ro = r.choice([-0.3, -0.2, -0.1, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5])
        k = ro * sd[0] * sd[1]
        S = [[vD, k], [k, vE]]
    mD, mE = mu[0] - rf, mu[1] - rf
    tD, tE = mD * vE - mE * k, mE * vD - mD * k
    gD, gE = vE - k, vD - k
    if form in ("minvar", "minkorr"):
        w = [gD / (gD + gE), gE / (gD + gE)]
    else:
        if mD <= 0 or mE <= 0 or tD + tE <= 0:
            raise Avvis("nevneren må være positiv")
        w = [tD / (tD + tE), tE / (tD + tE)]
    if min(abs(x) for x in w) < 0.06 or abs(w[0] - w[1]) < 0.06:
        raise Avvis("vektene må være tydelige")
    if form != "boks" and min(w) < 0:
        raise Avvis("bare formen med boksen har en short posisjon")
    i = r.choice([0, 1])
    drf = 4 if slag == "måned" or abs(rund(rf, 3) - rf) > 1e-9 else 3
    dv = 6 if slag == "måned" else 4
    dt = 9 if slag == "måned" else 6
    tid = "The numbers are monthly." if slag == "måned" else "The numbers are annual."
    ED, EE = navn
    f3 = lambda x: tall(x, 3)
    # Kovariansen med så mange desimaler at regnestykket kan følges.
    tk = _et(k, dv, 6)

    if ro is None:
        ark = _ramme(_arkrader(M, til="rf"))
    else:
        rader = [[""] + navn, [ETIKETT["mu"]] + [tall(x, d) for x in mu], [ETIKETT["sd"]] + [tall(x, 3) for x in sd], ["Correlation", tall(ro, 2)]]
        ark = _ramme(rader + ([[ETIKETT["rf"], tall(rf, drf)]] if form == "korr" else []))
    s_kov = (f"<p><b>Step 1: the covariance.</b> {_par(tall(ro, 2))} × {tall(sd[0], 3)} × {tall(sd[1], 3)} = {tk}. The variances are {tall(vD, 4)} and {tall(vE, 4)}.</p>"
             if ro is not None else "")
    if form in ("minvar", "minkorr"):
        svar = w[i]
        q = (f"<p>You want the mix of two assets with the lowest risk. {tid}</p>{ark}<p>Which weight should Solver show for {navn[i]}? Use the formula sheet.</p>")
        ik = [vE / (vD + vE), vD / (vD + vE)][i]
        pl = [(vE + k) / (vD + vE + 2 * k), (vD + k) / (vD + vE + 2 * k)][i]
        lin = [sd[1] / (sd[0] + sd[1]), sd[0] / (sd[0] + sd[1])][i]
        feller = [(1 - svar, f"This is the weight of {navn[1 - i]}. The top of the fraction holds the variance of the other asset, not of the asset itself."),
                  (ik, "The covariance is left out. It is only right when the two assets do not move together at all."),
                  (pl, "The covariance has the wrong sign. It is subtracted in the top and subtracted twice in the bottom."),
                  (lin, "This uses the standard deviations instead of the variances."),
                  (0.5, "This is an equal split. The asset with the lower risk should have more.")]
        if ro is not None:
            kr = [(vE - ro) / (vD + vE - 2 * ro), (vD - ro) / (vD + vE - 2 * ro)][i]
            feller.insert(1, (kr if abs(kr) < 3 else None, "The correlation is used as if it were the covariance. Multiply it by both σ's first."))
        topp, andre = (gD, gE) if i == 0 else (gE, gD)
        egen, annen = (vD, vE) if i == 0 else (vE, vD)
        kort = (f"<p><b>{f3(svar)}.</b> Variance of {navn[1 - i]} minus the covariance, over the sum of both tops: {tall(topp, dv + 2)}/({tall(topp, dv + 2)} + "
                f"{tall(andre, dv + 2)}).</p>")
        full = (HVA_TANG + s_kov
                + f"<p><b>Step {2 if ro is not None else 1}: the two tops.</b> For {navn[i]}: {tall(annen, 4)} − {_par(tk)} = {tall(topp, dv + 2)}. For {navn[1 - i]}: "
                  f"{tall(egen, 4)} − {_par(tk)} = {tall(andre, dv + 2)}.</p>"
                  f"<p><b>Step {3 if ro is not None else 2}: divide.</b> {tall(topp, dv + 2)}/({tall(topp, dv + 2)} + {tall(andre, dv + 2)}) = {tall(svar, 4)}. The other weight is "
                  f"{tall(1 - svar, 4)}.</p>"
                  "<p>The expected returns are in the sheet, but they do not matter for the lowest risk. The same goes for the risk-free rate.</p>"
                  f"<p><b>Check.</b> Both cells in the helper row must be equal at these weights: {tall(w[0] * vD + w[1] * k, 5)} and {tall(w[0] * k + w[1] * vE, 5)}.</p>"
                  "<p><b>Remember:</b> for the lowest risk, the calm asset gets the large weight. Its weight has the variance of the other asset on top.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, feller, mind=0.012), f3), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0033)))

    # Fellene som er felles for alle spørsmål om tangentvekten
    def feller_t(i):
        x = lambda D, E: [D / (D + E), E / (D + E)][i] if abs(D + E) > 1e-12 else None
        ut = [(x(mu[0] * vE - mu[1] * k, mu[1] * vD - mu[0] * k), "The risk-free rate is not subtracted from the expected returns before they go into the formula."),
              (x(gD, gE), "These are the weights with the lowest risk. The formula for the highest Sharpe ratio also uses the expected returns."),
              (x(mD * vE + mE * k, mE * vD + mD * k), "The covariance part has the wrong sign. It is subtracted."),
              (x(mD * vE, mE * vD), "The covariance is left out. It is only right when the two assets do not move together at all."),
              (x(mD / sd[0], mE / sd[1]), "This splits by the two Sharpe ratios. It ignores how the assets move together."),
              (1 - w[i], f"This is the weight of {navn[1 - i]}.")]
        if ro is not None:
            v = x(mD * vE - mE * ro, mE * vD - mD * ro)
            ut.insert(0, (v if v is not None and abs(v) < 3 else None, "The correlation is used as if it were the covariance. Multiply it by both σ's first."))
        return ut
    steg = 2 if ro is not None else 1
    pr = slag == "måned"                      # månedstall regnes i prosent, så slipper han alle nullene
    if pr:
        tD, tE, dt = tD * 1e6, tE * 1e6, 3
    e_ = (lambda x: tall(x * 100, 2)) if pr else (lambda x: tall(x, max(d, drf)))
    v_ = (lambda x: tall(x * 1e4, 2)) if pr else (lambda x: tall(x, dv))
    k_ = tall(k * 1e4, 2) if pr else tk
    s_topp = (f"<p><b>Step {steg}: the excess returns.</b> {ED}: {tall(mu[0], d)} − {tall(rf, drf)} = {tall(mD, max(d, drf))}. {EE}: {tall(mu[1], d)} − {tall(rf, drf)} = "
              f"{tall(mE, max(d, drf))}.</p>"
              f"<p><b>Step {steg + 1}: the two tops.</b>"
              + (" Use returns in percent and covariances times 10 000. The weights come out the same and you avoid all the zeros." if pr else "") + "</p>"
              f"<p>{ED}: {e_(mD)} × {v_(vE)} − {e_(mE)} × {_par(k_)} = {tall(tD, dt)}</p>"
              f"<p>{EE}: {e_(mE)} × {v_(vD)} − {e_(mD)} × {_par(k_)} = {tall(tE, dt)}</p>")
    s_del = (f"<p><b>Step {steg + 2}: divide.</b> {tall([tD, tE][i], dt)}/{tall(tD + tE, dt)} = {tall(w[i], 4)}. The other weight is {tall(1 - w[i], 4)}.</p>")
    h = _mv(S, w)
    matrise = _xl(f"=MMULT(MINVERSE({a.kov}), TRANSPOSE({a.r('mu')}-{a.c('rf')}))")

    if form in ("kov", "korr", "mnd"):
        svar = w[i]
        q = (f"<p>You use Solver to find the mix of two assets with the highest Sharpe ratio. {tid} Short sales are allowed.</p>{ark}"
             f"<p>Which weight should Solver show for {navn[i]}? Use the formula sheet.</p>")
        kort = (f"<p><b>{f3(svar)}.</b> The top for {navn[i]} is {tall([tD, tE][i], dt)} and the top for {navn[1 - i]} is {tall([tE, tD][i], dt)}"
                f"{', with returns in percent' if pr else ''}. Divide the first one by the sum.</p>")
        slutt = {"kov": f"<p><b>Check.</b> There is also an exact way in Excel, for any number of assets: {matrise}. It gives one number per asset. Divide each by their sum and you have "
                        "the tangent weights without Solver.</p>",
                 "korr": f"<p><b>Check.</b> Excess return over the cell in the helper row must be equal for both assets: {tall(mD / h[0], 3)} and {tall(mE / h[1], 3)}.</p>",
                 "mnd": "<p><b>Check.</b> Annual numbers give the same weights, because all the tops grow by the same factor. What you may not do is mix a monthly return with an annual "
                        "risk-free rate.</p>"}[form]
        full = (HVA_TANG + s_kov + s_topp + s_del + slutt
                + "<p><b>Remember:</b> the bottom of the long fraction on the formula sheet is just the sum of the two tops. Then you never have to type it.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, feller_t(i), mind=0.012), f3), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0033)))

    if form == "boks":
        i = min((0, 1), key=lambda j: w[j])
        if not -0.75 < w[i] < -0.08:
            raise Avvis("vil ha en tydelig short posisjon")
        svar = w[i]
        q = (f"<p>You use Solver to find the mix of two assets with the highest Sharpe ratio. {tid} The box “Make Unconstrained Variables Non-Negative” was ticked. Solver "
             f"answered 0 for {navn[i]} and 1 for {navn[1 - i]}.</p>{ark}<p>Short sales are allowed in the exam text. Which weight should {navn[i]} have had?</p>")
        feller = [(-svar, "The size is right, but the sign is not. The top for this asset is negative, so it should be sold short."),
                  (1 - svar, f"This is the weight of {navn[1 - i]}. The two weights must add up to 1.")] + feller_t(i)[:4]
        kort = (f"<p><b>{f3(svar)}.</b> The top for {navn[i]} is {tall([tD, tE][i], dt)}, which is negative. Divided by the sum of the tops, {tall(tD + tE, dt)}, it gives a short "
                "position. The ticked box turned it into zero.</p>")
        s1, s0 = _stat(w, mu, S, rf)[3], _stat([1.0 if j != i else 0.0 for j in (0, 1)], mu, S, rf)[3]
        full = ("<p><b>What happened.</b> The box is ticked when you open Solver for the first time. It bans negative weights without any warning. A weight of exactly 0 is the sign that "
                "gives it away.</p>" + s_topp + s_del
                + f"<p><b>Check.</b> The Sharpe ratio goes from {tall(s0, 4)} with everything in {navn[1 - i]} to {tall(s1, 4)} with the short position. The box removed the best "
                  "portfolio.</p>"
                  f"<p><b>Remember:</b> untick the box when short sales are allowed. {navn[i]} earns little and moves closely with {navn[1 - i]}. A short "
                  f"position in it removes some of the risk in {navn[1 - i]} and costs little return.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, feller, mind=0.012), f3), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0041)))

    if form == "tak":
        j = max((0, 1), key=lambda n_: w[n_])
        i = 1 - j
        tak = r.choice([0.55, 0.6, 0.65, 0.7])
        if not tak + 0.06 < w[j] < 0.93:
            raise Avvis("taket må være i veien")
        svar = 1 - tak
        q = (f"<p>You use Solver to find the mix of two assets with the highest Sharpe ratio. {tid} No asset may have more than {_ep(tak)} and short sales are not allowed.</p>{ark}"
             f"<p>Which weight does Solver show for {navn[i]}?</p>")
        feller = [(w[i], "This is the weight without the ceiling. Check whether the other asset is still allowed to have the rest."),
                  (tak, "This is the ceiling. The other asset hits it, because it has the larger weight without limits."),
                  (0.5, "This is an equal split. Solver goes as far as the ceiling allows, since the Sharpe ratio rises all the way."),
                  (w[i] / (w[i] + tak), "The weight is scaled up after the cut. The two weights must simply add up to 1.")]
        s0, s1 = _stat(w, mu, S, rf)[3], _stat([tak if n_ == j else svar for n_ in (0, 1)], mu, S, rf)[3]
        kort = (f"<p><b>{f3(svar)}.</b> Without limits {navn[j]} should have {tall(w[j], 3)}. That is above {_ep(tak)}, so it stops at the ceiling and {navn[i]} gets the rest.</p>")
        full = (HVA_TANG + s_topp
                + f"<p><b>Step 3: divide.</b> {navn[j]} should have {tall([tD, tE][j], dt)}/{tall(tD + tE, dt)} = {tall(w[j], 4)} without limits.</p>"
                  f"<p><b>Step 4: use the ceiling.</b> {tall(w[j], 3)} is above {tall(tak, 2)}. The Sharpe ratio rises all the way up to the best mix, so Solver goes as close as it may: "
                  f"{tall(tak, 2)} in {navn[j]} and 1 − {tall(tak, 2)} = {tall(svar, 2)} in {navn[i]}.</p>"
                  f"<p><b>Check.</b> The Sharpe ratio falls from {tall(s0, 4)} to {tall(s1, 4)}. A limit that is in the way always costs something.</p>"
                  "<p><b>Remember:</b> with two assets one ceiling decides everything. With three or more you must run Solver again, because the cut weight can be shared in many ways.</p>")
        return sporsmal(q, _alt(svar, _velg(svar, feller, mind=0.012), f3), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0011)))

    # sharpe: hva skal målcellen vise når vektene er riktige
    wa = _avrund(w)
    E, v, s, sh = _stat(wa, mu, S, rf)
    ark = _ramme(_arkrader(M, wa, til="w") + [[ETIKETT["S"], "?"]])
    q = (f"<p>Solver has found the mix of two assets with the highest Sharpe ratio. {tid} You check the objective cell with your calculator.</p>{ark}"
         "<p>Which Sharpe ratio should the sheet show?</p>")
    egen = (wa[0] ** 2 * vD + wa[1] ** 2 * vE) ** 0.5
    v1 = wa[0] ** 2 * vD + wa[1] ** 2 * vE + wa[0] * wa[1] * k
    feller = [((E - rf) / egen, "The covariance part is missing from the variance."), ((E - rf) / v1 ** 0.5, "The covariance part must be counted twice, once for each order of the two "
                                                                                                             "assets."),
              (E / s, "The risk-free rate is not subtracted from the expected return."), ((E - rf) / (wa[0] * sd[0] + wa[1] * sd[1]), "This divides by the weighted average of the two σ's. The "
                                                                                                                                     "portfolio's σ is lower."),
              (wa[0] * mD / sd[0] + wa[1] * mE / sd[1], "This is the weighted average of the two Sharpe ratios. A mix does better than that.")]
    kort = (f"<p><b>{f3(sh)}.</b> E(r<sub>P</sub>) = {tall(E, 5)} and the variance is {tall(v, 6)}, so σ<sub>P</sub> = {tall(s, 4)}. Then ({tall(E, 5)} − {tall(rf, drf)})/{tall(s, 4)}.</p>")
    full = (HVA_TANG
            + f"<p><b>Step 1: the expected return.</b> {tall(wa[0], 4)} × {tall(mu[0], d)} + {tall(wa[1], 4)} × {tall(mu[1], d)} = {tall(E, 5)}.</p>"
              f"<p><b>Step 2: the variance.</b> {tall(wa[0], 4)}² × {tall(vD, 4)} + {tall(wa[1], 4)}² × {tall(vE, 4)} + 2 × {tall(wa[0], 4)} × {tall(wa[1], 4)} × {_par(tk)} = "
              f"{tall(v, 6)}. The standard deviation is {tall(s, 4)}.</p>"
              f"<p><b>Step 3: the Sharpe ratio.</b> ({tall(E, 5)} − {tall(rf, drf)})/{tall(s, 4)} = {tall(sh, 4)}.</p>"
              f"<p><b>Check.</b> Alone, {ED} has {tall(mD / sd[0], 3)} and {EE} has {tall(mE / sd[1], 3)}. The best mix must be above both.</p>"
              "<p><b>Remember:</b> if the cell shows something else than your calculator, one of the formulas under the weights is wrong. Find it before you run Solver again.</p>")
    return sporsmal(q, _alt(sh, _velg(sh, feller, mind=0.006), f3), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0021)))


# ---------------------------------------------------------------------------
# marko-xl-ar · Månedstall i arket, årstall i teksten
# ---------------------------------------------------------------------------
H_AR = hjelp3(
    "The data in the sheet and the numbers in the text use different periods. Find out which numbers are monthly and which are annual before you calculate.",
    "Expected return and variance grow with time: multiply by the number of months. A standard deviation grows with the square root of the number of months. The Sharpe ratio is return over "
    "σ, so it also grows with the square root. These rules are not on the new formula sheet.",
    "<p><b>Step 1: mark the period.</b> Write “month” or “year” next to every number you use.</p>"
    "<p><b>Step 2: choose one period.</b> The sheet decides. If the data are monthly, turn the numbers from the text into monthly numbers.</p>"
    "<p><b>Step 3: use the right factor.</b> Months in a year for returns and variances. The square root of it for σ and for the Sharpe ratio. Multiply when you go to a year and divide "
    "when you go to a month.</p>"
    "<p><b>Watch out:</b> a constraint in Solver must have the same unit as the cell it points at. Solver does not know that a number is annual.</p>")

HVA_AR = ("<p><b>Two different factors.</b> A year is twelve months. Expected returns add up, so they grow twelve times. With independent months the variances add up too. The standard "
          "deviation is the root of the variance, so it only grows by √12 ≈ 3.464.</p>")
ROT12 = 12 ** 0.5


@familie("marko-xl-ar", tema="marko", antall=9, tittel="Excel: monthly data in the sheet, annual numbers in the text", hjelp=H_AR)
@_former(["mål", "sigma", "rf", "sharpe", "kompl", "variansmål", "y", "premie", "tilbake"])
def _(r, form):
    M = _marked(r, r.choice([3, 4]), "måned", -0.3, 1.05)
    t = _avrund(_tangent(M["mu"], M["S"], M["rf"]))
    ark, u = _resultatark(M, t, {"sigma": ["E", "sdP", "rf"], "sharpe": ["E", "sdP", "rf"], "kompl": ["E", "sdP", "rf"], "y": ["E", "var", "rf"]}.get(form, ["E", "sdP"]),
                          "Weights" if form == "rf" else "Tangent weights")
    E, v, sd, rf, tx = u["E"], u["var"], u["sdP"], M["rf"], u["t"]
    celle = lambda x: tall(x, 4)

    if form == "mål":
        år = r.choice([0.14, 0.15, 0.16, 0.18, 0.2, 0.22, 0.24, 0.25])
        svar = år / ROT12
        q = (f"<p>Your portfolio sheet is built on monthly data.</p><p>The exam text says: “Find the portfolio with the highest expected return "
             f"and an annual standard deviation of {_ep(år)}.”</p><p>Which number do you type in the constraint on the σ<sub>P</sub> cell? Answer as a decimal number.</p>")
        feller = _velg(svar, [(år / 12, "Dividing by 12 is right for returns and variances. A standard deviation is divided by √12."),
                              (år, "This is the annual number. The cell is monthly, so Solver would accept more than three times the risk."),
                              (år * ROT12, "This goes from month to year. You need to go the other way."), (år ** 2 / 12, "This is the monthly variance. The cell holds a standard deviation.")])
        kort = f"<p><b>{celle(svar)}.</b> The cell is monthly, so the annual target must be made monthly: {tall(år, 2)}/√12.</p>"
        full = (HVA_AR + "<p><b>Step 1: mark the periods.</b> The cell: month. The target in the text: year.</p>"
                f"<p><b>Step 2: turn the target into a monthly number.</b> {tall(år, 2)}/√12 = {tall(år, 2)}/{tall(ROT12, 4)} = {celle(svar)}.</p>"
                "<p><b>Step 3: type it.</b> You can write the calculation straight into the constraint box or into a cell next to the sheet: "
                f"{_xl(f'={_et(år)}/12^0.5')}. The objective is the cell with the expected return, set to Max.</p>"
                f"<p><b>Check.</b> With {tall(år / 12, 4)} Solver would usually say that it cannot find a feasible solution, because no mix of stocks is that safe.</p>"
                "<p><b>Remember:</b> the other way is just as good: add a row with annual σ (σ<sub>P</sub> times √12). Then the annual target goes on that cell as it is.</p>")
        return sporsmal(q, _alt(svar, feller, celle), kort, full, tall=tallsvar(rel=0.002, abs=0.00031))

    if form == "sigma":
        svar = sd * ROT12
        q = (f"<p>Solver has found the tangent portfolio from monthly data.</p>{ark}<p>What is the annual standard deviation of the portfolio?</p>")
        feller = _velg(svar, [(sd * 12, "Multiplying by 12 is right for returns and variances. A standard deviation is multiplied by √12."),
                              (sd, "This is still the monthly number."), (sd / ROT12, "This goes from year to month. You need to go the other way."),
                              (((1 + sd) ** 12 - 1), "This compounds σ as if it were a certain return. Good and bad months partly cancel out.")], rel=0.03)
        kort = f"<p><b>{_pct(svar)}.</b> σ grows with the square root of time: {tx['sdP']} × √12.</p>"
        full = (HVA_AR + f"<p><b>Step 1: go through the variance.</b> Monthly variance: {tx['sdP']}² = {tall(sd * sd, 6)}. Times 12 it is {tall(12 * sd * sd, 5)} a year.</p>"
                f"<p><b>Step 2: take the root.</b> √{tall(12 * sd * sd, 5)} = {tall(svar, 4)}. The short way is {tx['sdP']} × √12.</p>"
                f"<p><b>Step 3: the other numbers.</b> Annual expected return: 12 × {tx['E']} = {tall(12 * E, 4)}. Annual risk-free rate: 12 × {tx['rf']} = {tall(12 * rf, 3)}.</p>"
                "<p><b>Check.</b> A mix of stocks usually has an annual σ between 12% and 35%. If yours is far outside, check the factor.</p>"
                "<p><b>Remember:</b> return × 12, variance × 12, σ × √12.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**PROSENT))

    if form == "rf":
        årrf = r.choice([0.024, 0.03, 0.036, 0.042, 0.048])
        rfm = årrf / 12
        svar = (E - rfm) / sd
        q = (f"<p>You have made a portfolio of stocks from monthly data.</p>{ark}<p>The exam text says that the risk-free rate is {_ep(årrf)} per year.</p>"
             "<p>Which monthly Sharpe ratio should the sheet show?</p>")
        feller = _velg(svar, [((E - årrf) / sd, "This subtracts an annual rate from a monthly return. Divide the rate by 12 first."),
                              (E / sd, "The risk-free rate is not subtracted."), ((E - årrf / ROT12) / sd, "The rate is divided by √12. That rule is for standard deviations. A rate is "
                                                                                                        "divided by 12."),
                              ((12 * E - årrf) / sd, "The return is annual here, but the standard deviation is still monthly.")], mind=0.004)
        kort = f"<p><b>{tall(svar, 3)}.</b> The monthly rate is {_ep(årrf)}/12 = {_et(rfm)}. Then ({tx['E']} − {_et(rfm)})/{tx['sdP']}.</p>"
        full = (HVA_AR + f"<p><b>Step 1: mark the periods.</b> Expected return and σ: month. Risk-free rate: year.</p>"
                f"<p><b>Step 2: make the rate monthly.</b> {_et(årrf)}/12 = {_et(rfm)}. Put this number in the r<sub>f</sub> cell.</p>"
                f"<p><b>Step 3: the Sharpe ratio.</b> ({tx['E']} − {_et(rfm)})/{tx['sdP']} = {tall(E - rfm, 5)}/{tx['sdP']} = {tall(svar, 4)}.</p>"
                f"<p><b>Check.</b> With the annual rate in the cell the Sharpe ratio would be {tall((E - årrf) / sd, 2)}. A negative number for a sensible mix of stocks is a sure sign that the "
                "units are mixed.</p>"
                "<p><b>Remember:</b> look at the r<sub>f</sub> cell first when Solver gives strange weights. It is the number that most often has the wrong period.</p>")
        if (E - årrf) / sd > -0.05:
            raise Avvis("den gale raten skal gi negativ Sharpe")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0011)))

    if form == "sharpe":
        S = (E - rf) / sd
        svar = S * ROT12
        q = (f"<p>Solver has found the tangent portfolio from monthly data.</p>{ark}<p>What is the annual Sharpe ratio?</p>")
        feller = _velg(svar, [(S, "This is the monthly Sharpe ratio. Make it annual."), (S * 12, "The excess return grows 12 times, but σ also grows, by √12. The ratio grows by √12."),
                              (S / ROT12, "This goes from year to month."), (E * 12 / (sd * ROT12), "The risk-free rate is not subtracted."),
                              ((12 * E - rf) / (sd * ROT12), "The return is annual here, but the risk-free rate is still monthly.")], mind=0.01)
        kort = f"<p><b>{tall(svar, 3)}.</b> The monthly one is ({tx['E']} − {tx['rf']})/{tx['sdP']} = {tall(S, 4)}. Times √12.</p>"
        full = (HVA_AR + f"<p><b>Step 1: the annual excess return.</b> 12 × ({tx['E']} − {tx['rf']}) = {tall(12 * (E - rf), 4)}.</p>"
                f"<p><b>Step 2: the annual standard deviation.</b> {tx['sdP']} × √12 = {tall(sd * ROT12, 4)}.</p>"
                f"<p><b>Step 3: divide.</b> {tall(12 * (E - rf), 4)}/{tall(sd * ROT12, 4)} = {tall(svar, 3)}.</p>"
                f"<p><b>Check.</b> The short way: {tall(S, 4)} × 12/√12 = {tall(S, 4)} × √12, the same number.</p>"
                "<p><b>Remember:</b> the tangent weights are the same with monthly and annual numbers, because the Sharpe ratio of every mix grows by the same factor. Only the number in the "
                "cell changes.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0026)))

    if form == "kompl":
        år = r.choice([0.08, 0.1, 0.12, 0.15, 0.2])
        svar = år / ROT12 / sd
        if not 0.3 < svar < 1.8 or abs(svar - 1) < 0.1:
            raise Avvis("urimelig andel")
        q = (f"<p>Solver has found the tangent portfolio from monthly data.</p>{ark}<p>An investor splits her money between this portfolio and the risk-free asset. She wants an annual standard "
             f"deviation of {_ep(år)}.</p><p>What share of her money does she put in the tangent portfolio?</p>")
        feller = _velg(svar, [(år / sd, "This divides an annual σ by a monthly one. Make them match first."), (år / 12 / sd, "The annual target is divided by 12. For a standard deviation it is "
                                                                                                                         "√12."),
                              (1 / svar, "The fraction is upside down. Less risk than the tangent portfolio means a share below 1."),
                              (1 - svar, "This is the share in the risk-free asset.")], mind=0.01)
        kort = (f"<p><b>{tall(svar, 3)}.</b> The annual σ of the tangent portfolio is {tx['sdP']} × √12 = {tall(sd * ROT12, 4)}. Her share is {_et(år)}/{tall(sd * ROT12, 4)}.</p>")
        full = (HVA_AR + f"<p><b>Step 1: use one period.</b> The tangent portfolio has σ = {tx['sdP']} per month. Per year that is {tx['sdP']} × √12 = {tall(sd * ROT12, 4)}.</p>"
                "<p><b>Step 2: use what the risk-free asset does.</b> It has no risk, so the total σ is her share times the σ of the tangent portfolio.</p>"
                f"<p><b>Step 3: solve for the share.</b> {_et(år)}/{tall(sd * ROT12, 4)} = {tall(svar, 3)}. "
                f"{'She borrows the part above 1.' if svar > 1 else 'The rest, ' + tall(1 - svar, 3) + ', is risk-free.'}</p>"
                f"<p><b>Check.</b> In monthly numbers: {_et(år)}/√12 = {tall(år / ROT12, 5)} and {tall(år / ROT12, 5)}/{tx['sdP']} = {tall(svar, 3)}. Same share.</p>"
                "<p><b>Remember:</b> a share has no unit. As long as both σ's have the same period, it does not matter which one you choose.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0061)))

    if form == "variansmål":
        år = r.choice([0.15, 0.18, 0.2, 0.21, 0.24, 0.25, 0.27, 0.3])
        svar = år ** 2 / 12
        c5 = lambda x: tall(x, 5)
        q = (f"<p>Your sheet has monthly data. It has a cell with the variance of the portfolio, but no cell with the standard deviation.</p><p>The exam text wants an annual standard deviation "
             f"of {_ep(år)}.</p><p>Which number do you type in the constraint on the variance cell? Answer as a decimal number.</p>")
        feller = _velg(svar, [(år ** 2, "This is the annual variance. The cell is monthly, so divide by 12."), (år / ROT12, "This is the monthly standard deviation. The cell holds a variance."),
                              (år / 12, "This divides σ itself by 12. Square it first."), ((år / 12) ** 2, "The target is divided by 12 before it is squared. It is the variance that you divide by "
                                                                                                           "12.")], rel=0.03)
        kort = f"<p><b>{c5(svar)}.</b> Square first, then go to months: {_et(år)}²/12 = {_et(år ** 2)}/12.</p>"
        full = (HVA_AR + f"<p><b>Step 1: from σ to variance.</b> {_et(år)}² = {_et(år ** 2)} per year.</p>"
                f"<p><b>Step 2: from year to month.</b> Variances add up over time, so divide by 12: {_et(år ** 2)}/12 = {c5(svar)}.</p>"
                f"<p><b>Step 3: type it.</b> {_xl(f'={_et(år)}^2/12')} in a cell next to the sheet, or straight into the constraint box.</p>"
                f"<p><b>Check.</b> The root of {c5(svar)} is {tall(svar ** 0.5, 4)}, a monthly σ. Times √12 it is {_et(år)} again.</p>"
                "<p><b>Remember:</b> a limit on the variance and a limit on σ<sub>P</sub> find the same portfolio, as long as each number has the unit of its own cell.</p>")
        return sporsmal(q, _alt(svar, feller, c5), kort, full, tall=tallsvar(rel=0.002, abs=0.000071))

    if form == "y":
        A = r.choice([3, 4, 5, 6, 8])
        svar = (E - rf) / (A * v)
        if not 0.3 < svar < 2.2 or abs(svar - 1) < 0.08:
            raise Avvis("urimelig y*")
        q = (f"<p>Solver has found the tangent portfolio from monthly data.</p>{ark}<p>A friend first turns all the numbers into annual ones. Then he works out y<sup>*</sup> for an investor with "
             f"U = E(r) − ½Aσ² and A = {A}.</p><p>What does he get if he does it right?</p>")
        feller = _velg(svar, [(12 * svar, "The excess return grows 12 times, but so does the variance. The factor cancels."),
                              (svar * ROT12, "This is how the Sharpe ratio changes. y<sup>*</sup> has the variance below the line, which grows as fast as the return."),
                              (svar / 12, "Only the variance is made annual here. The excess return must follow."),
                              ((E - rf) / (A * v ** 0.5), "This divides by A times σ<sub>P</sub>. The formula has the variance.")], mind=0.01)
        kort = (f"<p><b>{tall(svar, 3)}.</b> The excess return and the variance both grow 12 times, so y<sup>*</sup> is the same as with monthly numbers: {tall(E - rf, 5)}/({A} × {tx['var']}).</p>")
        full = (HVA_AR + f"<p><b>Step 1: annual excess return.</b> 12 × ({tx['E']} − {tx['rf']}) = {tall(12 * (E - rf), 5)}.</p>"
                f"<p><b>Step 2: annual variance.</b> 12 × {tx['var']} = {tall(12 * v, 6)}.</p>"
                f"<p><b>Step 3: y<sup>*</sup>.</b> {tall(12 * (E - rf), 5)}/({A} × {tall(12 * v, 6)}) = {tall(svar, 3)}.</p>"
                f"<p><b>Check.</b> With monthly numbers: {tall(E - rf, 5)}/({A} × {tx['var']}) = {tall(svar, 3)}. The 12 cancels.</p>"
                "<p><b>Remember:</b> weights and y<sup>*</sup> do not depend on the period. Expected returns, σ and the Sharpe ratio do.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0015)))

    if form == "premie":
        p, rfm = r.choice([0.03, 0.036, 0.042, 0.048, 0.054, 0.06, 0.066, 0.072]), r.choice([0.002, 0.0025, 0.003])
        svar = p / 12 + rfm
        c5 = lambda x: tall(x, 5)
        q = (f"<p>Your sheet has monthly data and a monthly risk-free rate of {_et(rfm)}.</p><p>The exam text says: “Find the portfolio with the lowest risk and an expected return of {_ep(p)} per "
             "year above the risk-free rate.”</p><p>Which number do you type in the constraint on the E(r<sub>P</sub>) cell? Answer as a decimal number.</p>")
        feller = _velg(svar, [(p / 12, "This is the monthly excess return. The cell holds the expected return itself, so add the risk-free rate."),
                              (p + rfm, "This adds an annual number to a monthly one. Divide by 12 first."), (p + 12 * rfm, "This is the annual expected return. The cell is monthly."),
                              (p / ROT12 + rfm, "The excess return is divided by √12. That rule is for standard deviations."), ((p + rfm) / 12, "The risk-free rate is already monthly. Only "
                                                                                                                                             "the 12-month number should be divided.")])
        kort = f"<p><b>{c5(svar)}.</b> Make the excess return monthly and add the monthly rate: {_et(p)}/12 + {_et(rfm)}.</p>"
        full = (HVA_AR + f"<p><b>Step 1: mark the periods.</b> The cell and the risk-free rate: month. The excess return of {_ep(p)}: year.</p>"
                f"<p><b>Step 2: make it monthly.</b> {_et(p)}/12 = {_et(p / 12)}.</p>"
                f"<p><b>Step 3: from excess return to expected return.</b> {_et(p / 12)} + {_et(rfm)} = {c5(svar)}.</p>"
                "<p><b>Step 4: the rest of the setup.</b> Minimise σ<sub>P</sub>, with the sum of weights = 1 and this constraint on E(r<sub>P</sub>).</p>"
                f"<p><b>Check.</b> 12 × {c5(svar)} = {_pct(12 * svar, 1)} a year. The annual risk-free rate is 12 × {_et(rfm)} = {_pct(12 * rfm, 1)}, so the difference is {_ep(p)}.</p>"
                "<p><b>Remember:</b> returns are divided by 12, never by √12.</p>")
        return sporsmal(q, _alt(svar, feller, c5), kort, full, tall=tallsvar(rel=0.002, abs=0.000091))

    # tilbake: årstall fra et annet ark skal sammenlignes med månedstallene
    sår = r.randrange(42, 72) / 100
    sm = r.randrange(45, 71) / 1000
    svar = sår / ROT12 * sm
    rfm = r.choice([0.002, 0.0025, 0.003])
    q = (f"<p>A fund reports an annual Sharpe ratio of {tall(sår, 2)}. From monthly data you find that its standard deviation is {tall(sm, 3)} per month. The risk-free rate is {_et(rfm)} per "
         "month.</p><p>Which monthly expected return belongs in your sheet for this fund? Answer as a decimal number.</p>")
    svar = rfm + sår / ROT12 * sm
    c5 = lambda x: tall(x, 5)
    feller = _velg(svar, [(rfm + sår * sm, "This multiplies an annual Sharpe ratio by a monthly σ. Make the Sharpe ratio monthly first."),
                          (sår / ROT12 * sm, "This is the monthly excess return. Add the risk-free rate."),
                          (rfm + sår / 12 * sm, "The Sharpe ratio is divided by 12. It follows σ and is divided by √12."),
                          ((12 * rfm + sår * sm * ROT12), "This is the annual expected return. The sheet is monthly.")])
    kort = (f"<p><b>{c5(svar)}.</b> The monthly Sharpe ratio is {tall(sår, 2)}/√12 = {tall(sår / ROT12, 4)}. Then r<sub>f</sub> + Sharpe ratio × σ = {_et(rfm)} + {tall(sår / ROT12, 4)} × "
            f"{tall(sm, 3)}.</p>")
    full = (HVA_AR + f"<p><b>Step 1: make the Sharpe ratio monthly.</b> {tall(sår, 2)}/√12 = {tall(sår / ROT12, 4)}.</p>"
            f"<p><b>Step 2: the monthly excess return.</b> Sharpe ratio × σ = {tall(sår / ROT12, 4)} × {tall(sm, 3)} = {c5(sår / ROT12 * sm)}.</p>"
            f"<p><b>Step 3: add the risk-free rate.</b> {_et(rfm)} + {c5(sår / ROT12 * sm)} = {c5(svar)}.</p>"
            f"<p><b>Check.</b> All in annual numbers: σ = {tall(sm * ROT12, 5)} and the excess return is {tall(sår, 2)} × {tall(sm * ROT12, 5)} = {tall(sår * sm * ROT12, 4)}. Divided by 12 it is "
            f"{c5(sår * sm * ROT12 / 12)}, the same as in step 2.</p>"
            "<p><b>Remember:</b> the Sharpe ratio has a period too. A monthly and an annual one can never be compared directly.</p>")
    return sporsmal(q, _alt(svar, feller, c5), kort, full, tall=tallsvar(rel=0.002, abs=0.000051))


# ---------------------------------------------------------------------------
# marko-xl-utvalg · Utvalgskovarians (n − 1) mot ToolPak og .P (n)
# ---------------------------------------------------------------------------
H_UTV = hjelp3(
    "Your returns are only a sample of what could have happened. The course therefore uses sample numbers. Find out which kind the sheet or the tool gives you.",
    "Sample covariance = sum of (deviation × deviation), divided by the number of observations minus one. COVARIANCE.S and STDEV.S do this. COVARIANCE.P and the covariance tool in "
    "the ToolPak divide by the number of observations. The formulas are not on the new formula sheet.",
    "<p><b>Step 1: the averages.</b> One for each stock. Subtract them from the returns, so you have the deviations.</p>"
    "<p><b>Step 2: multiply and add.</b> Multiply the two deviations of the same month. Add the products. For a variance you square the deviations of one stock.</p>"
    "<p><b>Step 3: divide.</b> By the number of months minus one. If you start from the ToolPak, undo its division first: multiply by the number of months and divide by one less.</p>"
    "<p><b>Watch out:</b> the scaling is for variances and covariances. For a standard deviation you need the root of it.</p>")

HVA_UTV = ("<p><b>Why n − 1.</b> You measure the deviations from the average of your own few months. That average fits these months a little too well, so the deviations look too small. "
           "Dividing by n − 1 instead of n corrects for it. The course uses this version everywhere.</p>")


def _serier(r, n, neg=False):
    """To avkastningsserier i hele prosent med hele gjennomsnitt. Kovariansen er tydelig positiv, eller negativ."""
    for _ in range(400):
        x = [r.randrange(-8, 13) for _ in range(n)]
        y = [r.randrange(-8, 13) for _ in range(n)]
        if sum(x) % n or sum(y) % n or not 1 <= sum(x) / n <= 4 or not 1 <= sum(y) / n <= 4 or len(set(x)) < n or len(set(y)) < n:
            continue
        mx, my = sum(x) // n, sum(y) // n
        k = sum((a - mx) * (b - my) for a, b in zip(x, y))
        vx, vy = sum((a - mx) ** 2 for a in x), sum((b - my) ** 2 for b in y)
        ro = k / (vx * vy) ** 0.5
        if (0.25 < ro < 0.85) != neg and (not neg or -0.85 < ro < -0.25) and all((v / (n - 1)) ** 0.5 >= 4 for v in (vx, vy)):
            return x, y, mx, my, k, vx, vy
    raise Avvis("fant ingen fin serie")


@familie("marko-xl-utvalg", tema="marko", antall=9, tittel="Excel: sample covariance from returns and from the ToolPak", hjelp=H_UTV)
@_former(["kov", "formel", "toolpak", "sd", "virkning", "skaler", "effekt", "negkov", "diag"])
def _(r, form):
    navn = sorted(r.sample(AKSJER, 2))
    c5 = lambda x: tall(x, 5)
    d2 = lambda x: tall(x / 100, 2)

    if form in ("kov", "negkov", "sd"):
        n = r.choice([4, 5])
        x, y, mx, my, k, vx, vy = _serier(r, n, form == "negkov")
        rader = [[""] + navn] + [[f"Month {i + 1}", d2(a), d2(b)] for i, (a, b) in enumerate(zip(x, y))] + [["Average", d2(mx), d2(my)]]
        ut = 2 + n
        if form == "sd":
            rader = [z[:2] for z in rader]
            svar = (vx / (n - 1)) ** 0.5 / 100
            q = (f"<p>You have {ORD[n]} monthly returns for {navn[0]}. You check the σ in your sheet with a calculator.</p>{_ramme(rader)}"
                 f"<p>What does {_xl(f'=STDEV.S(C3:C{ut})')} show? Answer in percent.</p>")
            feller = _velg(svar, [((vx / n) ** 0.5 / 100, "This divides by the number of months. That is what STDEV.P does. The S stands for sample, which divides by one less."),
                                  (sum(abs(a - mx) for a in x) / n / 100, "This is the average size of the deviations. For σ you square them, take the average and then the root."),
                                  ((sum(a * a for a in x) / (n - 1)) ** 0.5 / 100, "The average is not subtracted before you square."),
                                  ((vx) ** 0.5 / 100, "The sum of squares is not divided by anything before you take the root.")], rel=0.03)
            kort = (f"<p><b>{_pct(svar)}.</b> The squared deviations add up to {tall(vx / 1e4, 4)}. Divided by {n - 1} that is {tall(vx / 1e4 / (n - 1), 6)}. The root is σ.</p>")
            full = (HVA_UTV + "<p><b>Step 1: the deviations.</b> Each return minus the average.</p>"
                    + _snudd(["Month"] + [str(i + 1) for i in range(n)], [["Deviation"] + [d2(a - mx) for a in x], ["Squared"] + [tall((a - mx) ** 2 / 1e4, 4) for a in x]])
                    + f"<p><b>Step 2: add and divide.</b> The sum is {tall(vx / 1e4, 4)}. Divided by {n} − 1 = {n - 1} it is {tall(vx / 1e4 / (n - 1), 6)}, the sample variance.</p>"
                      f"<p><b>Step 3: the root.</b> √{tall(vx / 1e4 / (n - 1), 6)} = {tall(svar, 4)}, which is {_pct(svar)} per month.</p>"
                      f"<p><b>Check.</b> STDEV.P would show {_pct((vx / n) ** 0.5 / 100)}. The sample number is always a little larger.</p>"
                      "<p><b>Remember:</b> the letter after the point decides. S is for sample and is what the course uses.</p>")
            return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**PROSENT))
        svar = k / (n - 1) / 1e4
        snitt = sum(a * b for a, b in zip(x, y)) / (n - 1) / 1e4
        q = (f"<p>You have {ORD[n]} monthly returns for two stocks. You check one cell of the covariance matrix with a calculator.</p>{_ramme(rader)}"
             f"<p>What does {_xl(f'=COVARIANCE.S(C3:C{ut}, D3:D{ut})')} show? Answer as a decimal number.</p>")
        feller = _velg(svar, [(k / n / 1e4, "This divides by the number of months. That is what COVARIANCE.P and the ToolPak do. The S stands for sample, which divides by one less."),
                              (k / 1e4, "This is the sum of the products. Divide it by the number of months minus one."),
                              (snitt, "The averages are not subtracted. A covariance is built on deviations from the average."),
                              (k / (vx * vy) ** 0.5, "This is the correlation. The covariance keeps the units and is much smaller."),
                              ((vx * vy) ** 0.5 / (n - 1) / 1e4, "This is the product of the two σ's. It would be the covariance if the stocks moved in perfect step.")], rel=0.03)
        prod = [(a - mx) * (b - my) for a, b in zip(x, y)]
        kort = (f"<p><b>{c5(svar)}.</b> The products of the deviations add up to {tall(k / 1e4, 4)}. Divide by {n} − 1 = {n - 1}.</p>")
        full = (HVA_UTV + "<p><b>Step 1: the deviations.</b> Each return minus the average of its own stock. Multiply the two in the same month.</p>"
                + _snudd(["Month"] + [str(i + 1) for i in range(n)], [[navn[0]] + [d2(a - mx) for a in x], [navn[1]] + [d2(b - my) for b in y],
                                                                      ["Product"] + [tall(p / 1e4, 4) for p in prod]])
                + f"<p><b>Step 2: add.</b> The products add up to {tall(k / 1e4, 4)}.</p>"
                  f"<p><b>Step 3: divide.</b> {tall(k / 1e4, 4)}/{n - 1} = {c5(svar)}.</p>"
                  f"<p><b>Check.</b> The sign is {'positive, because the two mostly beat their averages in the same months' if k > 0 else 'negative, because one mostly beats its average when the other does not'}. "
                  f"The correlation is {tall(k / (vx * vy) ** 0.5, 2)}, inside −1 and 1.</p>"
                  "<p><b>Remember:</b> three words: deviations, products, n − 1.</p>")
        return sporsmal(q, _alt(svar, feller, c5), kort, full, tall=tallsvar(rel=0.002, abs=0.000036))

    n = r.choice([12, 15, 18, 20]) if form == "diag" else r.choice([12, 15, 18, 20, 24])
    if form == "formel":
        ut = 2 + n
        A, B = f"C3:C{ut}", f"D3:D{ut}"
        q = (f"<p>The monthly returns of {navn[0]} are in {A} and those of {navn[1]} are in {B}. You need their covariance for the covariance matrix. The course uses sample "
             "covariances.</p><p>Which formula do you type?</p>")
        riktig = f"=COVARIANCE.S({A}, {B})"
        kand = [(f"=COVARIANCE.P({A}, {B})", "The P stands for population. It divides by the number of months, so the risk comes out a little too low."),
                (f"=CORREL({A}, {B})", "This is the correlation, a number between −1 and 1. The variance formulas need the covariance, which is far smaller."),
                (f"=STDEV.S({A})*STDEV.S({B})", "The correlation is missing. This would be the covariance of two stocks that move in perfect step."),
                (f"=SUMPRODUCT({A}, {B})/{n - 1}", "The averages are not subtracted first. A covariance is built on deviations from the average.")]
        feller = [F(a, b) for a, b in _bland(r, [kand[0]], kand[1:])[:3]]
        kort = f"<p><b>{_xl(riktig)}.</b> The S stands for sample: it divides by n − 1. {_xl('COVARIANCE.P')} and the covariance tool in the ToolPak divide by n.</p>"
        full = (HVA_UTV + f"<p><b>Step 1: choose the measure.</b> The matrix in the portfolio sheet needs covariances. A correlation would first have to be multiplied by both σ's.</p>"
                f"<p><b>Step 2: choose the version.</b> Two functions give a covariance. The one that ends in S divides by n − 1 = {n - 1}. The one that ends in P divides by n = {n}.</p>"
                "<p><b>Step 3: fill the matrix.</b> Write one formula for each pair. On the diagonal the same function with one stock twice gives the variance, the same as STDEV.S squared.</p>"
                f"<p><b>Check.</b> The square root of a diagonal cell must be exactly {_xl('STDEV.S')} of that stock. If it is a little lower, the matrix is made with the P version.</p>"
                "<p><b>Remember:</b> S on everything: STDEV.S and COVARIANCE.S. Then the numbers fit together.</p>")
        return sporsmal(q, [R(riktig)] + feller, kort, full)

    if form == "toolpak":
        v = r.randrange(120, 480) / 1e5 * (1 if r.random() < 0.75 else -0.5)
        v = rund(v, 5)
        svar = v * n / (n - 1)
        c6 = lambda x: tall(x, 6)
        q = (f"<p>You run Covariance in the Data Analysis ToolPak on {n} months of returns. For {navn[0]} and {navn[1]} the table shows {c5(v)}.</p>"
             "<p>Which number belongs in your covariance matrix when you use sample covariances? Answer as a decimal number.</p>")
        feller = _velg(svar, [(v, "The ToolPak divides by the number of months. The sample version divides by one less, so the number must be scaled up."),
                              (v * (n - 1) / n, "The scaling goes the wrong way. The sample number is always larger in size than the one from the ToolPak."),
                              (v * (n / (n - 1)) ** 0.5, "The square root is for standard deviations. A covariance is scaled by the whole fraction."),
                              (v / (n - 1), "Undo the ToolPak's own division first: multiply by the number of months.")])
        kort = f"<p><b>{c6(svar)}.</b> The ToolPak divides by n. Multiply by n/(n − 1) = {n}/{n - 1}.</p>"
        full = (HVA_UTV + f"<p><b>Step 1: undo the ToolPak.</b> It divided the sum of products by {n}. So the sum is {n} × {_par(c5(v))} = {c5(n * v)}.</p>"
                f"<p><b>Step 2: divide by n − 1.</b> {c5(n * v)}/{n - 1} = {c6(svar)}.</p>"
                f"<p><b>In one go:</b> {_par(c5(v))} × {n}/{n - 1} = {c6(svar)}. Do the same with every cell, also on the diagonal.</p>"
                f"<p><b>Check.</b> The change is {_pct(1 / (n - 1), 1)}. With 60 months it would only be {_pct(1 / 59, 1)}, so the choice matters most when you have few months.</p>"
                "<p><b>Remember:</b> the ToolPak also fills in only the lower half of the matrix. Copy the numbers to the upper half before you use MMULT.</p>")
        return sporsmal(q, _alt(svar, feller, c6), kort, full, tall=tallsvar(rel=0.002, abs=0.0000021))

    if form == "diag":
        v = r.randrange(230, 1200) / 1e5
        svar = (v * n / (n - 1)) ** 0.5
        q = (f"<p>You run Covariance in the Data Analysis ToolPak on {n} months of returns. On the diagonal, {navn[0]} has {c5(v)}. The sheet also has a row where σ is worked out with "
             f"STDEV.S.</p><p>What does the σ row show for {navn[0]}? Answer in percent.</p>")
        feller = _velg(svar, [(v ** 0.5, "The root of the ToolPak number gives STDEV.P. The sample version is a little larger."),
                              ((v * (n - 1) / n) ** 0.5, "The scaling goes the wrong way. The sample number is the larger one."),
                              (v ** 0.5 * n / (n - 1), "The whole fraction is used on σ. It belongs on the variance, before you take the root."),
                              (v * n / (n - 1), "This is the sample variance. Take the root.")])
        kort = f"<p><b>{_pct(svar)}.</b> Scale the variance first: {c5(v)} × {n}/{n - 1} = {tall(v * n / (n - 1), 6)}. Then take the root.</p>"
        full = (HVA_UTV + f"<p><b>Step 1: read the diagonal.</b> A stock's covariance with itself is its variance. So {c5(v)} is a variance, made with n = {n}.</p>"
                f"<p><b>Step 2: make it a sample variance.</b> {c5(v)} × {n}/{n - 1} = {tall(v * n / (n - 1), 6)}.</p>"
                f"<p><b>Step 3: the root.</b> √{tall(v * n / (n - 1), 6)} = {tall(svar, 4)}, or {_pct(svar)}.</p>"
                f"<p><b>Check.</b> Without the scaling you get {_pct(v ** 0.5)}. When the diagonal and the σ row do not match, this is nearly always the reason.</p>"
                "<p><b>Remember:</b> compare the root of the diagonal with the σ row before you use a matrix. It takes ten seconds.</p>")
        return sporsmal(q, _alt(svar, feller, _pct), kort, full, tall=tallsvar(**PROSENT))

    if form == "effekt":
        y0 = r.randrange(55, 190) / 100
        if abs(y0 - 1) < 0.08:
            raise Avvis("for nær én")
        svar = y0 * (n - 1) / n
        q = (f"<p>You have used a covariance matrix straight from the ToolPak, made from {n} months. The expected returns are right. The sheet gives y<sup>*</sup> = {tall(y0, 2)}.</p>"
             "<p>What is y<sup>*</sup> when you use sample covariances instead?</p>")
        feller = _velg(svar, [(y0, "The tangent weights do not change, but the variance does. y<sup>*</sup> has the variance below the line."),
                              (y0 * n / (n - 1), "The scaling goes the wrong way. The sample variance is larger, so she should hold less."),
                              (y0 * ((n - 1) / n) ** 0.5, "This is how the Sharpe ratio changes. y<sup>*</sup> has the variance below the line, not σ."),
                              (1 - y0, "This is the risk-free share in the uncorrected sheet.")])
        kort = f"<p><b>{tall(svar, 3)}.</b> All covariances grow by {n}/{n - 1}. The variance is below the line in y<sup>*</sup>, so y<sup>*</sup> shrinks by {n - 1}/{n}.</p>"
        full = (HVA_UTV + f"<p><b>Step 1: what happens to the matrix.</b> Every cell is multiplied by the same number, {n}/{n - 1} = {tall(n / (n - 1), 4)}.</p>"
                "<p><b>Step 2: what happens to the weights.</b> Nothing. When all the risks grow in step, the best mix is the same. The expected return of the mix is the same too.</p>"
                f"<p><b>Step 3: what happens to y<sup>*</sup>.</b> It is excess return over A × variance. The variance grows by {tall(n / (n - 1), 4)}, so y<sup>*</sup> becomes {tall(y0, 2)}/"
                f"{tall(n / (n - 1), 4)} = {tall(svar, 3)}.</p>"
                "<p><b>Check.</b> More risk for the same reward means less money in stocks. The answer must be below the old one.</p>"
                "<p><b>Remember:</b> σ and the Sharpe ratio change by the root of the factor. The variance and y<sup>*</sup> change by the whole factor.</p>")
        return sporsmal(q, _alt(svar, feller, lambda x: tall(x, 3)), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0011)))

    if form == "virkning":
        q = (f"<p>You find the tangent portfolio with a covariance matrix straight from the ToolPak, made from {n} months. The expected returns are right. Your friend uses sample "
             "covariances.</p><p>How do your results differ from your friend's?</p>")
        alt = [R("Same weights, but your σ<sub>P</sub> is too low and your Sharpe ratio is too high"),
               F("Same weights, but your σ<sub>P</sub> is too high and your Sharpe ratio is too low", "The ToolPak divides by the larger number, n. Its covariances are therefore too small, "
                                                                                                    "not too large."),
               F("Different weights, because the best mix depends on the covariances", "It depends on how they compare with each other. Here all of them are scaled by the same number, so the "
                                                                                    "best mix stays the same."),
               F("No difference at all, because the error cancels in every cell of the sheet", "It cancels in the weights. In the variance, σ<sub>P</sub>, the Sharpe ratio and "
                                                                                             "y<sup>*</sup> it does not.")]
        kort = (f"<p><b>Weights right, risk too low.</b> Every covariance is {n - 1}/{n} of the sample number. The best mix is the same, but σ<sub>P</sub> is too low, so the Sharpe ratio and "
                "y<sup>*</sup> are too high.</p>")
        full = (HVA_UTV + f"<p><b>Step 1: compare the matrices.</b> The ToolPak divides by n = {n}. The sample version divides by {n - 1}. So all your numbers are {n - 1}/{n} = "
                f"{tall((n - 1) / n, 4)} of your friend's.</p>"
                "<p><b>Step 2: the weights.</b> Solver compares mixes. When every risk is scaled by the same number, the ranking of the mixes does not change.</p>"
                f"<p><b>Step 3: the numbers under the weights.</b> The variance is {_pct(1 / n, 1)} too low and σ<sub>P</sub> is {_pct(1 - ((n - 1) / n) ** 0.5, 1)} too low. The Sharpe ratio "
                "has σ<sub>P</sub> below the line, so it is too high. The same goes for y<sup>*</sup>.</p>"
                "<p><b>Check.</b> The minimum-variance weights do not change either, for the same reason.</p>"
                "<p><b>Remember:</b> the mistake is easy to miss, because the weights look right. Compare the diagonal with your σ row squared.</p>")
        return sporsmal(q, alt, kort, full)

    # skaler: formelen som gjør hele ToolPak-tabellen om, kopiert nedover og bortover
    tre = sorted(r.sample(AKSJER, 3))
    M = _marked(r, 3, "måned")
    P = [[rund(M["S"][i][j] * (n - 1) / n, 5) for j in range(3)] for i in range(3)]
    if min(abs(v) for rad in P for v in rad) < 1e-4:
        raise Avvis("kovariansen er for nær null")
    rader = [["Months", str(n)], ["ToolPak"] + tre] + [[tre[i]] + [tall(P[i][j], 5) for j in range(3)] for i in range(3)] + [["Sample"] + tre, [tre[0], "?"]]
    q = (f"<p>The covariance table from the ToolPak is in C4:E6, with the upper half filled in. The number of months is in C2. Below it you build the matrix with sample covariances.</p>"
         f"{_ramme(rader)}<p>Which formula can you type in C8 and copy to all nine cells?</p>")
    riktig = "=C4*$C$2/($C$2-1)"
    feller = [F("=C4*C2/(C2-1)", "It is right in the first cell. When you copy it, C2 moves to empty cells and names, so the other cells are wrong."),
              F("=C4*($C$2-1)/$C$2", "The fraction is upside down. The sample number must be larger than the one from the ToolPak."),
              F("=C4*$C$2/$C$2-1", "The bracket is missing. Excel multiplies and divides by the same number and then subtracts one.")]
    kort = (f"<p><b>{_xl(riktig)}.</b> Multiply by n and divide by n − 1. The dollar signs keep the number of months in place while C4 moves through the table.</p>")
    full = (HVA_UTV + f"<p><b>Step 1: the factor.</b> n/(n − 1) = {n}/{n - 1} = {tall(n / (n - 1), 4)}. The first cell becomes {tall(P[0][0], 5)} × {tall(n / (n - 1), 4)} = "
            f"{tall(P[0][0] * n / (n - 1), 5)}.</p>"
            "<p><b>Step 2: the bracket.</b> Excel subtracts last. Without a bracket you do not divide by n − 1.</p>"
            "<p><b>Step 3: the dollar signs.</b> There is only one cell with the number of months. It must stay when you copy to the right and down. The covariance must move, so it gets no "
            "dollar signs.</p>"
            f"<p><b>Check.</b> The root of the first cell should equal STDEV.S for {tre[0]}, which is {tall(M['S'][0][0] ** 0.5, 4)} here.</p>"
            "<p><b>Remember:</b> the ToolPak only fills in the lower half. Copy the numbers across the diagonal first, or MMULT gives #VALUE!.</p>")
    return sporsmal(q, [R(riktig)] + feller, kort, full)


# ---------------------------------------------------------------------------
# sim-xl-formel · De ti stegene i indeksmodellen som formler
# ---------------------------------------------------------------------------
H_SIMF = hjelp3(
    "The index model sheet follows the ten steps on the formula sheet, with one row for each step. Find the step that belongs to the empty cell and translate it into addresses.",
    "Initial position = α/σ²(e). Scaled position = initial position/sum of them. α<sub>A</sub> and β<sub>A</sub> are weighted averages. In σ²(e<sub>A</sub>) the weights are squared. "
    "w<sup>0</sup><sub>A</sub> compares α<sub>A</sub>/σ²(e<sub>A</sub>) with E(R<sub>M</sub>)/σ<sub>M</sub>². w<sup>*</sup><sub>A</sub> corrects it for β<sub>A</sub>. All the steps are on the formula "
    "sheet.",
    "<p><b>Step 1: read the label.</b> Which of the ten steps is this? Find it on the formula sheet.</p>"
    "<p><b>Step 2: replace symbols by cells.</b> Go through the formula from left to right. Is it σ or σ squared? Is it one stock or the sum in the last column?</p>"
    "<p><b>Step 3: brackets and dollar signs.</b> Everything under a fraction line needs a bracket. A cell that all the stocks share needs dollar signs before you copy.</p>"
    "<p><b>Watch out:</b> the sheet holds σ(e), a standard deviation. The formulas want the variance. A capital R is an excess return, so the risk-free rate is already "
    "subtracted.</p>")

HVA_SIMF = ("<p><b>Where you are.</b> The ten steps combine two things: the market index and an active portfolio, which is a few stocks with an alpha. First you build the active portfolio "
            "(steps 1 to 4 and 6). Then you decide how much of it to hold (steps 5, 7 and 8). In the end you read off return and risk (steps 9 and 10).</p>")

SIM_ETIKETT = {"a": "α", "b": "β", "se": "σ(e)", "EM": "E(R<sub>M</sub>)", "sM": "σ<sub>M</sub>", "w0": "Initial position", "w": "Scaled position", "wa": "w × α", "wv": "w² × σ²(e)",
               "wb": "w × β", "w0A": "w<sup>0</sup><sub>A</sub>", "wA": "w<sup>*</sup><sub>A</sub>", "wM": "w<sup>*</sup><sub>M</sub>", "slutt": "Final weights", "ER": "E(R<sub>P</sub>)",
               "var": "Variance", "S": "Sharpe ratio", "A": "A", "y": "y<sup>*</sup>"}
SIM_RAD = {navn: rad for rad, navn in enumerate(SIM_ETIKETT, 3)}


def _sim(r, n, slag, neg=False):
    """Data til indeksmodellen og alle cellene i arket. Hver celle regnes av cellene over slik de vises, så
       kalkulatoren gir det samme som teksten."""
    for _ in range(500):
        if slag == "år":
            a = r.sample([0.005, 0.008, 0.01, 0.012, 0.015, 0.018, 0.02, 0.025], n)
            se = r.sample([0.08, 0.1, 0.12, 0.14, 0.15, 0.16, 0.18, 0.2, 0.22, 0.25], n)
            EM, sM, d = r.choice([0.04, 0.045, 0.05, 0.055, 0.06, 0.07]), r.choice([0.14, 0.15, 0.16, 0.18, 0.2]), 3
        else:
            a = r.sample([0.001, 0.0015, 0.002, 0.0025, 0.003, 0.004, 0.005, 0.006], n)
            se = r.sample([0.04, 0.045, 0.05, 0.06, 0.065, 0.07, 0.08, 0.09], n)
            EM, sM, d = r.choice([0.005, 0.0055, 0.006, 0.0065, 0.007, 0.0075]), r.choice([0.036, 0.038, 0.04, 0.042, 0.045, 0.048]), 4
        if neg:
            k = r.randrange(n)
            a[k] = -a[k]
        b = [v / 100 for v in r.sample(range(55, 151, 5), n)]
        w0 = [rund(x / s ** 2, 4) for x, s in zip(a, se)]
        sw = rund(sum(w0), 4)
        if sw < 0.2:
            continue
        w = [rund(x / sw, 4) for x in w0]
        if max(w) > 1.35 or min(w) < (-0.45 if neg else 0.1):
            continue
        wa = [rund(x * y, 7) for x, y in zip(w, a)]
        wv = [rund(x * x * s * s, 7) for x, s in zip(w, se)]
        wb = [rund(x * y, 4) for x, y in zip(w, b)]
        aA, vA, bA = rund(sum(wa), 6), rund(sum(wv), 6), rund(sum(wb), 4)
        w0A = rund((aA / vA) / (EM / sM ** 2), 4)
        wA = rund(w0A / (1 + (1 - bA) * w0A), 4)
        if not 0.15 < wA < 1.3 or abs(wA / w0A - 1) < 0.045 or abs(bA - 1) < 0.06:
            continue
        wM = rund(1 - wA, 4)
        if abs(wM) < 0.05:
            continue
        ER = (wM + wA * bA) * EM + wA * aA
        var = (wM + wA * bA) ** 2 * sM ** 2 + wA ** 2 * vA
        return dict(n=n, slag=slag, d=d, navn=sorted(r.sample(AKSJER, n)), a=a, b=b, se=se, EM=EM, sM=sM, w0=w0, sw=sw, w=w, wa=wa, wv=wv, wb=wb, aA=aA, vA=vA, bA=bA, w0A=w0A, wA=wA,
                    wM=wM, slutt=[rund(wA * x, 4) for x in w], ER=rund(ER, 6), var=rund(var, 6), S=rund(rund(ER, 6) / rund(var, 6) ** 0.5, 4), kol="BCDEF"[n + 1])
    raise Avvis("fant ingen fine tall til indeksmodellen")


def _simrader(D, til, spør=None, uten=()):
    """Radene i arket for indeksmodellen fra navnene (rad 2) til og med raden «til». spør er raden der svaret skal stå."""
    n, d = D["n"], D["d"]
    f = lambda k: lambda x: tall(x, k)
    dv = 4 if D["slag"] == "år" else 4
    inn = {"a": ([f(d)(x) for x in D["a"]], ""), "b": ([f(2)(x) for x in D["b"]], ""), "se": ([f(3)(x) for x in D["se"]], ""), "EM": ([f(4)(D["EM"])], None), "sM": ([f(3)(D["sM"])], None),
           "w0": ([f(dv)(x) for x in D["w0"]], f(4)(D["sw"])), "w": ([f(4)(x) for x in D["w"]], "1"), "wa": ([f(6)(x) for x in D["wa"]], f(6)(D["aA"])),
           "wv": ([f(6)(x) for x in D["wv"]], f(6)(D["vA"])), "wb": ([f(4)(x) for x in D["wb"]], f(4)(D["bA"])), "w0A": ([f(4)(D["w0A"])], None), "wA": ([f(4)(D["wA"])], None),
           "wM": ([f(4)(D["wM"])], None), "slutt": ([f(4)(x) for x in D["slutt"]], f(4)(D["wA"])), "ER": ([f(6)(D["ER"])], None), "var": ([f(6)(D["var"])], None),
           "S": ([f(4)(D["S"])], None)}
    ut = [[""] + D["navn"] + ["Sum"]]
    for navn in SIM_ETIKETT:
        verdier, sum_ = inn[navn]
        verdier = verdier + [""] * (n - len(verdier))
        if navn == spør:
            verdier, sum_ = ["?"] + [""] * (n - 1), ""
        if navn in uten:
            verdier, sum_ = [""] * n, ""
        ut.append([SIM_ETIKETT[navn]] + verdier + ([sum_] if sum_ else [""]))
        if navn == til:
            return ut
    return ut


@familie("sim-xl-formel", tema="sim", antall=10, type="formel", tittel="Excel: the ten steps of the index model as formulas", hjelp=H_SIMF)
@_former(["w0", "wA", "skal", "var", "solver", "w0A", "resid", "y", "slutt", "ER"])
def _(r, form):
    slag = r.choice(["år", "måned"])
    n = 3 if form in ("w0", "skal", "resid", "solver") else 2
    D = _sim(r, n, slag)
    s, sist = D["kol"], "CDEF"[n - 1]
    navn, d = D["navn"], D["d"]
    c = lambda x, k="C": f"{k}{SIM_RAD[x]}"
    rk = lambda x: f"C{SIM_RAD[x]}:{sist}{SIM_RAD[x]}"
    tid = "The numbers are annual." if slag == "år" else "The numbers are monthly."
    start = f"<p>You mix {ORD[n]} stocks with the market index in the single-index model. {tid} All returns are excess returns.</p>"
    aA, vA, bA, w0A, wA, wM, EM, sM = (D[k] for k in ("aA", "vA", "bA", "w0A", "wA", "wM", "EM", "sM"))
    f4, f6 = (lambda x: tall(x, 4)), (lambda x: tall(x, 6))
    tEM, tsM = _et(EM, 2, 4), _et(sM, 2, 3)
    a0, s0 = tall(D["a"][0], d), tall(D["se"][0], 3)

    if form == "w0":
        q = (start + _ramme(_simrader(D, "w0", "w0")) + f"<p>Which formula gives the initial position of {navn[0]} in {c('w0')}, so that you can copy it to the right?</p>")
        riktig = f"={c('a')}/{c('se')}^2"
        feller = [(f"={c('a')}/{c('se')}", "This divides by the standard deviation. The formula has σ²(e), the residual variance, so the cell must be squared."),
                  (f"={c('a')}/({c('b')}^2*$C$7^2+{c('se')}^2)", "This divides by the total variance of the stock. Only the residual variance counts, because the market part can be had through "
                                                               "the index."),
                  (f"={c('se')}^2/{c('a')}", "The fraction is upside down. More residual risk should give a smaller position, not a larger one.")]
        kort = f"<p><b>{_xl(riktig)}.</b> Alpha over residual variance: {a0}/{s0}² = {f4(D['w0'][0])}.</p>"
        full = (HVA_SIMF + "<p><b>Step 1 on the formula sheet:</b> w<sup>0</sup><sub>i</sub> = α<sub>i</sub>/σ²(e<sub>i</sub>). A stock gets a large position when it has a high alpha and little "
                "risk of its own.</p>"
                f"<p><b>Find the cells.</b> Alpha is in {c('a')}. The sheet holds σ(e), a standard deviation, in {c('se')}. Square it.</p>"
                f"<p><b>Work it out.</b> {a0}/{s0}² = {a0}/{f6(D['se'][0] ** 2)} = {f4(D['w0'][0])}. The others become {f4(D['w0'][1])} and {f4(D['w0'][2])}.</p>"
                "<p><b>Copy.</b> No dollar signs. Both addresses must move to the next stock.</p>"
                "<p><b>Check.</b> The position has the same sign as alpha. The numbers are not shares yet, so they do not add up to 1.</p>"
                "<p><b>Remember:</b> Excel squares before it divides, so no bracket is needed here.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "skal":
        q = (start + _ramme(_simrader(D, "w", "w")) + f"<p>The scaled positions must add up to 1. Which formula can you type in {c('w')} and copy to the right?</p>")
        riktig = f"={c('w0')}/${s}${SIM_RAD['w0']}"
        feller = [(f"={c('w0')}/{s}{SIM_RAD['w0']}", "It is right in the first cell. Copied to the right the sum moves too, to an empty column, so Excel answers #DIV/0!."),
                  (f"={c('w0')}/SUM({rk('w0')})", "It is right in the first cell. Copied to the right the range drops the first stock and picks up the sum cell instead, so the next shares are too small."),
                  (f"=$C${SIM_RAD['w0']}/${s}${SIM_RAD['w0']}", "Everything is locked, so all the stocks get the share of the first one.")]
        kort = f"<p><b>{_xl(riktig)}.</b> The position moves with the stock and the sum stays. The first share is {f4(D['w0'][0])}/{f4(D['sw'])} = {f4(D['w'][0])}.</p>"
        full = (HVA_SIMF + "<p><b>Step 2 on the formula sheet:</b> divide each initial position by the sum of them. The result is the mix inside the active portfolio.</p>"
                f"<p><b>Find the cells.</b> The position is in {c('w0')} and the sum in {s}{SIM_RAD['w0']}.</p>"
                f"<p><b>Dollar signs.</b> When you copy to the right, {c('w0')} should become D{SIM_RAD['w0']}. The sum should not move, so it is written ${s}${SIM_RAD['w0']}.</p>"
                f"<p><b>Work it out.</b> The shares are {_liste([f4(x) for x in D['w']])}.</p>"
                "<p><b>Check.</b> Put a sum in the last column of this row too. It must show 1. This is how you catch a missing dollar sign at once.</p>"
                "<p><b>Remember:</b> a mistake in the dollar signs gives a right first cell and wrong cells after it. Never check only the first one.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "resid":
        q = (start + _ramme(_simrader(D, "w")) + "<p>You want the residual variance of the active portfolio, σ²(e<sub>A</sub>), in one cell. Which formula gives it?</p>")
        riktig = f"=SUMPRODUCT({rk('w')}^2, {rk('se')}^2)"
        feller = [(f"=SUMPRODUCT({rk('w')}, {rk('se')}^2)", "The weights are not squared. In a variance each weight counts twice."),
                  (f"=SUMPRODUCT({rk('w')}, {rk('se')})^2", "This squares the weighted σ. It would be right if all the residuals moved together, but in this model they are unrelated."),
                  (f"=SUMPRODUCT({rk('w')}^2, {rk('se')})", "The weights are squared, but σ(e) is not. The sheet holds standard deviations and the formula needs variances.")]
        ulike(vA, _prikk(D["w"], [x * x for x in D["se"]]), _prikk(D["w"], D["se"]) ** 2, _prikk([x * x for x in D["w"]], D["se"]), rel=0.03)
        kort = f"<p><b>{_xl(riktig)}.</b> Squared weights times residual variances, added up: {f6(vA)}. There are no covariances, because the residuals are unrelated.</p>"
        full = (HVA_SIMF + "<p><b>Step 4 on the formula sheet:</b> σ²(e<sub>A</sub>) = Σ w<sub>i</sub>²σ²(e<sub>i</sub>). In the index model two stocks only move together through the market. "
                "Their residuals have no covariance, so the double sum becomes a single one.</p>"
                f"<p><b>Work it out.</b> {' + '.join(f'{f4(w_)}² × {tall(x, 3)}²' for w_, x in zip(D['w'], D['se']))} = {f6(vA)}.</p>"
                f"<p><b>The long way.</b> The solutions write {_xl(f'={c('w')}^2*{c('se')}^2')} for each stock and add the cells up. That is easier to check.</p>"
                f"<p><b>Check.</b> The root is {f4(vA ** 0.5)}. It should be below the weighted average of the three σ(e), because unrelated risks partly cancel out.</p>"
                "<p><b>Remember:</b> α<sub>A</sub> and β<sub>A</sub> use the weights once. The residual variance uses them squared.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "w0A":
        q = (start + _ramme(_simrader(D, "w0A", "w0A")) + f"<p>The last column has the sums: α<sub>A</sub>, σ²(e<sub>A</sub>) and β<sub>A</sub>. Which formula gives the initial position in the active "
             f"portfolio in {c('w0A')}?</p>")
        A_, V_ = f"{s}{SIM_RAD['wa']}", f"{s}{SIM_RAD['wv']}"
        riktig = f"=({A_}/{V_})/(C6/C7^2)"
        feller = [(f"=({A_}/{V_})/(C6/C7)", "The market's σ is not squared. Both fractions must be return over variance."),
                  (f"={A_}/{V_}/C6/C7^2", "The bracket around the market is missing. Excel divides by the variance instead of multiplying by it."),
                  (f"=(C6/C7^2)/({A_}/{V_})", "The fraction is upside down. The active portfolio belongs on top.")]
        kort = f"<p><b>{_xl(riktig)}.</b> Reward per unit of variance for the active portfolio, over the same for the market: {f4(w0A)}.</p>"
        full = (HVA_SIMF + "<p><b>Step 5 on the formula sheet:</b> w<sup>0</sup><sub>A</sub> = [α<sub>A</sub>/σ²(e<sub>A</sub>)]/[E(R<sub>M</sub>)/σ<sub>M</sub>²]. It asks how good the active portfolio is "
                "compared with the index.</p>"
                f"<p><b>The top.</b> {f6(aA)}/{f6(vA)} = {tall(aA / vA, 5)}.</p>"
                f"<p><b>The bottom.</b> {tEM}/{tsM}² = {tall(EM / sM ** 2, 5)}. E(R<sub>M</sub>) is already an excess return, so you do not subtract the risk-free rate.</p>"
                f"<p><b>Divide.</b> {tall(aA / vA, 5)}/{tall(EM / sM ** 2, 5)} = {f4(w0A)}.</p>"
                f"<p><b>Check.</b> The top equals the sum of the initial positions, {f4(D['sw'])}, apart from rounding. That is a free test of steps 3 and 4.</p>"
                "<p><b>Remember:</b> two fractions, two brackets.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "wA":
        q = (start + _ramme(_simrader(D, "wA", "wA")) + f"<p>The last column has the sums: α<sub>A</sub>, σ²(e<sub>A</sub>) and β<sub>A</sub>. Which formula gives the adjusted position in the active "
             f"portfolio in {c('wA')}?</p>")
        B_, W_ = f"{s}{SIM_RAD['wb']}", c("w0A")
        riktig = f"={W_}/(1+(1-{B_})*{W_})"
        feller = [(f"={W_}/(1-(1-{B_})*{W_})", "The sign in the bottom is wrong. The formula has a plus after the 1."),
                  (f"={W_}/1+(1-{B_})*{W_}", "The bracket around the bottom is missing. Excel divides by 1 and then adds the rest."),
                  (f"={W_}/(1+(1-{B_}))", "The last factor is missing. (1 − β<sub>A</sub>) must be multiplied by the initial position.")]
        ulike(wA, w0A / (1 - (1 - bA) * w0A), w0A + (1 - bA) * w0A, w0A / (2 - bA), rel=0.004)
        kort = f"<p><b>{_xl(riktig)}.</b> {f4(w0A)}/(1 + (1 − {f4(bA)}) × {f4(w0A)}) = {f4(wA)}.</p>"
        full = (HVA_SIMF + "<p><b>Step 7 on the formula sheet:</b> w<sup>*</sup><sub>A</sub> = w<sup>0</sup><sub>A</sub>/[1 + (1 − β<sub>A</sub>)w<sup>0</sup><sub>A</sub>]. The first position assumed a beta of 1. "
                "This step corrects it.</p>"
                f"<p><b>The bottom.</b> 1 + (1 − {f4(bA)}) × {f4(w0A)} = {tall(1 + (1 - bA) * w0A, 5)}.</p>"
                f"<p><b>Divide.</b> {f4(w0A)}/{tall(1 + (1 - bA) * w0A, 5)} = {f4(wA)}. The market gets the rest, {f4(1 - wA)}.</p>"
                f"<p><b>Check.</b> β<sub>A</sub> is {'above' if bA > 1 else 'below'} 1, so the position should go {'up' if bA > 1 else 'down'} from {f4(w0A)}. "
                f"{'A high beta already brings market risk with it, so you need less of the index.' if bA > 1 else 'A low beta brings little market risk, so you need more of the index.'}</p>"
                "<p><b>Remember:</b> type the whole bottom inside one bracket. The Sharpe ratio hardly shows it if you skip this step, so nobody will warn you.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "slutt":
        q = (start + _ramme(_simrader(D, "slutt", "slutt")) + f"<p>Which formula gives the final weight of {navn[0]} in {c('slutt')}, so that you can copy it to the right?</p>")
        riktig = f"=$C${SIM_RAD['wA']}*{c('w')}"
        feller = [(f"={c('wA')}*{c('w')}", "It is right in the first cell. Copied to the right the first address moves to an empty cell, so the next weight becomes zero."),
                  (f"=$C${SIM_RAD['w0A']}*{c('w')}", "This uses the position before the beta adjustment. Step 7 has not been used."),
                  (f"=$C${SIM_RAD['wA']}*{c('w0')}", "This uses the unscaled position. Only the scaled positions add up to 1.")]
        kort = f"<p><b>{_xl(riktig)}.</b> The share in the active portfolio times the stock's share inside it: {f4(wA)} × {f4(D['w'][0])} = {f4(D['slutt'][0])}.</p>"
        full = (HVA_SIMF + "<p><b>Step 8 on the formula sheet:</b> the market gets 1 − w<sup>*</sup><sub>A</sub>. Each stock gets w<sup>*</sup><sub>A</sub> times its scaled position.</p>"
                f"<p><b>Dollar signs.</b> There is only one w<sup>*</sup><sub>A</sub>, so it is locked: $C${SIM_RAD['wA']}. The scaled position moves with the stock.</p>"
                f"<p><b>Work it out.</b> The stocks get {_liste([f4(x) for x in D['slutt']])}. The market gets {f4(wM)}.</p>"
                "<p><b>Check.</b> The stocks and the market must add up to 1. If they add up to more, you have used the scaled positions as final weights.</p>"
                "<p><b>Remember:</b> three kinds of weights are easy to mix up: initial, scaled and final. Only the final ones go in the answer.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form in ("ER", "var"):
        B_, A_, V_ = f"{s}{SIM_RAD['wb']}", f"{s}{SIM_RAD['wa']}", f"{s}{SIM_RAD['wv']}"
        bP = wM + wA * bA
        if form == "ER":
            q = (start + _ramme(_simrader(D, "ER", "ER")) + f"<p>The last column has the sums: α<sub>A</sub>, σ²(e<sub>A</sub>) and β<sub>A</sub>. Which formula gives the expected excess return of the "
                 f"whole portfolio in {c('ER')}?</p>")
            riktig = f"=(C15+C14*{B_})*C6+C14*{A_}"
            feller = [(f"=C15*C6+C14*{A_}", "The active portfolio also has a beta. The market part of its return is missing."),
                      (f"=(C15+C14*{B_})*C6", "The alpha is missing. It is the reason why you hold the active portfolio at all."),
                      (f"=(C15+C14*{B_})*C6+{A_}", "The alpha is not weighted. Only the share in the active portfolio earns it.")]
            kort = f"<p><b>{_xl(riktig)}.</b> The portfolio's beta times E(R<sub>M</sub>), plus the weighted alpha: {tall(bP, 5)} × {tEM} + {f4(wA)} × {f6(aA)} = {f6(D['ER'])}.</p>"
            full = (HVA_SIMF + "<p><b>Step 9 on the formula sheet:</b> E(R<sub>P</sub>) = (w<sup>*</sup><sub>M</sub> + w<sup>*</sup><sub>A</sub>β<sub>A</sub>)E(R<sub>M</sub>) + w<sup>*</sup><sub>A</sub>α<sub>A</sub>. "
                    "The first bracket is the beta of the whole portfolio, because the index has a beta of 1.</p>"
                    f"<p><b>The beta.</b> {f4(wM)} + {f4(wA)} × {f4(bA)} = {tall(bP, 5)}.</p>"
                    f"<p><b>The return.</b> {tall(bP, 5)} × {tEM} = {f6(bP * EM)} from the market, plus {f4(wA)} × {f6(aA)} = {f6(wA * aA)} from alpha. Together {f6(D['ER'])}.</p>"
                    "<p><b>Check.</b> This is an excess return. Add the risk-free rate only if the text asks for the expected return itself.</p>"
                    "<p><b>Remember:</b> the same bracket comes back in step 10. A cell of its own for the portfolio's beta saves typing.</p>")
        else:
            q = (start + _ramme(_simrader(D, "var", "var")) + f"<p>The last column has the sums: α<sub>A</sub>, σ²(e<sub>A</sub>) and β<sub>A</sub>. Which formula gives the variance of the whole "
                 f"portfolio in {c('var')}?</p>")
            riktig = f"=(C15+C14*{B_})^2*C7^2+C14^2*{V_}"
            feller = [(f"=C15^2*C7^2+C14^2*{V_}", "The active portfolio also has market risk. Its beta must be added to the market weight before you square."),
                      (f"=(C15+C14*{B_})^2*C7^2+C14*{V_}", "The weight in front of the residual variance must be squared."),
                      (f"=(C15+C14*{B_})*C7^2+C14^2*{V_}", "The portfolio's beta must be squared.")]
            alt_ = [wM ** 2 * sM ** 2 + wA ** 2 * vA, bP ** 2 * sM ** 2 + wA * vA, bP * sM ** 2 + wA ** 2 * vA]
            ulike(D["var"], *alt_, rel=0.006)
            kort = f"<p><b>{_xl(riktig)}.</b> Market risk plus residual risk: {f4(bP)}² × {tsM}² + {f4(wA)}² × {f6(vA)} = {f6(D['var'])}.</p>"
            full = (HVA_SIMF + "<p><b>Step 10 on the formula sheet:</b> σ<sub>P</sub>² = (w<sup>*</sup><sub>M</sub> + w<sup>*</sup><sub>A</sub>β<sub>A</sub>)²σ<sub>M</sub>² + [w<sup>*</sup><sub>A</sub>σ(e<sub>A</sub>)]². "
                    "The first part is market risk. The second part is what the few stocks add on their own.</p>"
                    f"<p><b>Market risk.</b> The beta is {f4(wM)} + {f4(wA)} × {f4(bA)} = {f4(bP)}. Squared and times {tsM}² that is {f6(bP ** 2 * sM ** 2)}.</p>"
                    f"<p><b>Residual risk.</b> {f4(wA)}² × {f6(vA)} = {f6(wA ** 2 * vA)}. The cell already holds a variance, so only the weight is squared.</p>"
                    f"<p><b>Add.</b> {f6(D['var'])}. The Sharpe ratio is {f6(D['ER'])}/√{f6(D['var'])} = {f4(D['S'])}.</p>"
                    f"<p><b>Check.</b> The Sharpe ratio must be above that of the market, {tEM}/{tsM} = {f4(EM / sM)}.</p>"
                    "<p><b>Remember:</b> in a variance all weights and betas are squared.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    if form == "y":
        A = r.choice([2, 3, 4, 5, 6])
        rf = r.choice([0.02, 0.025, 0.03]) if slag == "år" else r.choice([0.002, 0.0025, 0.003])
        y = D["ER"] / (A * D["var"])
        if not 0.3 < y < 2.4:
            raise Avvis("urimelig y*")
        rader = [[SIM_ETIKETT["ER"], f6(D["ER"])], ["Variance", f6(D["var"])], ["Sharpe ratio", f4(D["S"])], [ETIKETT["rf"], tall(rf, 3 if slag == "år" else 4)], ["A", str(A)],
                 [ETIKETT["y"], "?"]]
        q = (f"<p>The ten steps give you the best risky portfolio in the index model. {tid} An investor with U = E(r) − ½Aσ² splits her money between this portfolio and the risk-free asset.</p>"
             f"{_ramme(rader)}<p>Which formula gives her share in the risky portfolio in C7?</p>")
        riktig = "=C2/(C6*C3)"
        feller = [("=(C2-C5)/(C6*C3)", "The capital R says that this is an excess return. The risk-free rate has already been subtracted."),
                  ("=C2/(C6*C3^0.5)", "This divides by the standard deviation. The formula has the variance."),
                  ("=C2/C6*C3", "The bracket around the bottom is missing. Excel divides by A and then multiplies by the variance.")]
        kort = f"<p><b>{_xl(riktig)}.</b> {f6(D['ER'])}/({A} × {f6(D['var'])}) = {tall(y, 3)}. The return is already an excess return.</p>"
        full = ("<p><b>What is different here.</b> In the portfolio sheet with E(r<sub>P</sub>) you subtract the risk-free rate. In the index model everything is measured as excess returns, with a capital R. "
                "The subtraction was done before the regressions.</p>"
                f"<p><b>Step 1: the top.</b> E(R<sub>P</sub>) = {f6(D['ER'])}, as it stands.</p>"
                f"<p><b>Step 2: the bottom.</b> A × variance = {A} × {f6(D['var'])} = {f6(A * D['var'])}.</p>"
                f"<p><b>Step 3: divide.</b> {tall(y, 3)}. "
                f"{'She borrows ' + _pct(y - 1, 1) + ' of her wealth.' if y > 1 else 'The rest, ' + _pct(1 - y, 1) + ', is risk-free.'}</p>"
                f"<p><b>Check.</b> The Sharpe ratio over A × σ<sub>P</sub> gives the same: {f4(D['S'])}/({A} × {f4(D['var'] ** 0.5)}) = {tall(y, 3)}.</p>"
                "<p><b>Remember:</b> small r minus r<sub>f</sub>, capital R as it is. Subtracting twice is the classic slip in this problem.</p>")
        return _formelsvar(q, riktig, feller, kort, full)

    # solver: indeksmodellen uten de ti stegene, med Solver på Sharpe-raten
    w = [rund(x, 2) for x in r.choice([[0.2, 0.1, 0.3], [0.1, 0.3, 0.2], [0.3, 0.2, 0.1], [0.25, 0.15, 0.2]])]
    m = rund(1 - sum(w), 2)
    b = D["b"] + [1.0]
    W = w + [m]
    bP = _prikk(W, b)
    var = bP ** 2 * sM ** 2 + sum((x * y) ** 2 for x, y in zip(w, D["se"]))
    rader = [[""] + navn + ["Market"], ["α"] + [tall(x, d) for x in D["a"]] + ["0"], ["β"] + [tall(x, 2) for x in b], ["σ(e)"] + [tall(x, 3) for x in D["se"]] + ["0"],
             [SIM_ETIKETT["EM"], tall(EM, 4)], [SIM_ETIKETT["sM"], tall(sM, 3)], ["Weights"] + [_vt(x) for x in W], ["Variance", "?"]]
    q = (f"<p>The exam wants the index model solved with Solver, without the ten steps. {tid} All returns are excess returns. The weights are a first guess and the market is one of the columns.</p>"
         f"{_ramme(rader)}<p>Which formula gives the variance of the portfolio in C9?</p>")
    riktig = "=SUMPRODUCT(C8:F8, C4:F4)^2*C7^2+SUMPRODUCT(C8:F8^2, C5:F5^2)"
    feller = [("=SUMPRODUCT(C8:F8^2, C4:F4^2)*C7^2+SUMPRODUCT(C8:F8^2, C5:F5^2)", "The betas are squared one by one. The stocks share the same market risk, so the betas must be added up before you "
                                                                                 "square."),
              ("=SUMPRODUCT(C8:F8, C4:F4)^2*C7^2+SUMPRODUCT(C8:F8, C5:F5^2)", "The weights in front of the residual variances are not squared."),
              ("=SUMPRODUCT(C8:F8, C4:F4)*C7^2+SUMPRODUCT(C8:F8^2, C5:F5^2)", "The portfolio's beta is not squared.")]
    ulike(var, sum((x * y) ** 2 for x, y in zip(W, b)) * sM ** 2 + sum((x * y) ** 2 for x, y in zip(w, D["se"])), bP ** 2 * sM ** 2 + sum(x * y * y for x, y in zip(w, D["se"])),
          bP * sM ** 2 + sum((x * y) ** 2 for x, y in zip(w, D["se"])), rel=0.006)
    E = bP * EM + _prikk(w, D["a"])
    kort = (f"<p><b>{_xl(riktig)}.</b> First the beta of the portfolio, {tall(bP, 4)}, squared and times σ<sub>M</sub>². Then squared weights times residual variances. Together {f6(var)}.</p>")
    full = ("<p><b>Two ways to the same answer.</b> The ten steps give the best weights by hand. With Solver you write the return and the variance of any mix and let Solver look for the highest Sharpe "
            "ratio. The spring exam has asked for both.</p>"
            f"<p><b>Step 1: the beta.</b> {' + '.join(f'{_vt(x)} × {tall(y, 2)}' for x, y in zip(W, b))} = {tall(bP, 4)}. The market has a beta of 1, no alpha and no residual risk.</p>"
            f"<p><b>Step 2: the variance.</b> {tall(bP, 4)}² × {tsM}² = {f6(bP ** 2 * sM ** 2)} from the market. The residuals add {f6(var - bP ** 2 * sM ** 2)}.</p>"
            f"<p><b>Step 3: the return.</b> {_xl('=SUMPRODUCT(C8:F8, C4:F4)*C6+SUMPRODUCT(C8:F8, C3:F3)')} gives E(R<sub>P</sub>) = {f6(E)}.</p>"
            "<p><b>Step 4: Solver.</b> Maximise the Sharpe ratio by changing C8:F8, with the sum of the weights = 1. Untick the box if short sales are allowed, since a stock with a negative alpha "
            "should be sold.</p>"
            "<p><b>Check.</b> The answer must match the ten steps in the third decimal.</p>"
            "<p><b>Remember:</b> add up the betas first, then square. The residuals are squared one by one.</p>")
    return _formelsvar(q, riktig, feller, kort, full)


# ---------------------------------------------------------------------------
# sim-xl-tall · Hva viser neste celle i arket for indeksmodellen
# ---------------------------------------------------------------------------
H_SIMT = hjelp3(
    "The sheet for the index model is filled in down to a certain row. You do the next steps with a calculator, so that you know what the empty cell should show.",
    "w<sup>0</sup><sub>A</sub> = [α<sub>A</sub>/σ²(e<sub>A</sub>)]/[E(R<sub>M</sub>)/σ<sub>M</sub>²]. w<sup>*</sup><sub>A</sub> = w<sup>0</sup><sub>A</sub>/[1 + (1 − β<sub>A</sub>)w<sup>0</sup><sub>A</sub>]. "
    "Market weight = 1 − w<sup>*</sup><sub>A</sub>. Final weight of a stock = w<sup>*</sup><sub>A</sub> × its scaled position. All the steps are on the formula sheet.",
    "<p><b>Step 1: find where the sheet stops.</b> Which of the ten steps comes next? How many steps are left to the number you want?</p>"
    "<p><b>Step 2: use the last column.</b> It holds the sums, which are the numbers for the whole active portfolio: its alpha, its residual variance and its beta.</p>"
    "<p><b>Step 3: go one row at a time.</b> Write down each result with four decimals before you use it in the next row.</p>"
    "<p><b>Watch out:</b> initial, scaled and final positions are three different things. Only the final ones add up to one together with the market.</p>")
H_SIMS = hjelp3(
    "There is a short way to the highest Sharpe ratio in the index model. You need no weights at all, only the market and the two rows with alpha and σ(e).",
    "The squared Sharpe ratios add up: S<sub>P</sub>² = S<sub>M</sub>² + Σ [α<sub>i</sub>/σ(e<sub>i</sub>)]². The formula is not on the new formula sheet, so learn it.",
    "<p><b>Step 1: the market.</b> Divide the expected excess return by the standard deviation. Square it.</p>"
    "<p><b>Step 2: the stocks.</b> For each stock, divide alpha by σ(e). Square it. A negative alpha helps just as much as a positive one, because you can sell short.</p>"
    "<p><b>Step 3: add and take the root.</b></p>"
    "<p><b>Watch out:</b> you add the squares, not the ratios themselves. The root comes last.</p>")
H_SIMY = hjelp3(
    "The risky portfolio from the index model is the same for all investors. Now you find how much of it this investor holds and what that means for one part of it.",
    "y<sup>*</sup> = E(R<sub>P</sub>)/(Aσ<sub>P</sub>²). Capital R is an excess return, so you do not subtract the risk-free rate again. Every weight in the risky portfolio is then multiplied by "
    "y<sup>*</sup>.",
    "<p><b>Step 1: the share.</b> Divide the expected excess return by risk aversion times the variance.</p>"
    "<p><b>Step 2: find the right weight.</b> Read the final weight of the stock or of the market in the risky portfolio. The market gets what the active portfolio does not get.</p>"
    "<p><b>Step 3: multiply.</b> Weight × share. For an amount, multiply by her wealth as well.</p>"
    "<p><b>Watch out:</b> the sheet has both σ and variance. The formula needs the variance.</p>")


@familie("sim-xl-tall", tema="sim", antall=9, tittel="Excel: what the next cell in the index model sheet should show", hjelp=H_SIMT)
@_former(["wA", "S", "slutt", "vekt", "sharpe", "y", "neg", "marked", "kroner"])
def _(r, form):
    slag = r.choice(["år", "måned"])
    n = 3 if form in ("S", "vekt") else 2
    D = _sim(r, n, slag, neg=form in ("neg",) or form == "S" and r.random() < 0.6)
    navn, d = D["navn"], D["d"]
    aA, vA, bA, w0A, wA, wM, EM, sM = (D[k] for k in ("aA", "vA", "bA", "w0A", "wA", "wM", "EM", "sM"))
    f3, f4, f6 = (lambda x: tall(x, 3)), (lambda x: tall(x, 4)), (lambda x: tall(x, 6))
    tEM, tsM = _et(EM, 2, 4), _et(sM, 2, 3)
    tid = "The numbers are annual." if slag == "år" else "The numbers are monthly."
    start = f"<p>You mix {ORD[n]} stocks with the market index in the single-index model. {tid} All returns are excess returns.</p>"
    p5 = (f"<p><b>Step 5: the first position.</b> Top: {f6(aA)}/{f6(vA)} = {f4(aA / vA)}. Bottom: {tEM}/{tsM}² = {f4(EM / sM ** 2)}. So w<sup>0</sup><sub>A</sub> = {f4(w0A)}.</p>")
    p7 = (f"<p><b>Step 7: correct for beta.</b> {f4(w0A)}/[1 + (1 − {f4(bA)}) × {f4(w0A)}] = {f4(w0A)}/{f4(1 + (1 - bA) * w0A)} = {f4(wA)}.</p>")
    vekt = tallsvar(**dict(VEKT, abs=0.0011))

    if form == "wA":
        q = (start + _ramme(_simrader(D, "wb")) + "<p>The last column has the sums: α<sub>A</sub>, σ²(e<sub>A</sub>) and β<sub>A</sub>. How much of the risky portfolio should be in the active "
             "portfolio, w<sup>*</sup><sub>A</sub>?</p>")
        w0g = (aA / vA) / (EM / sM)
        feller = _velg(wA, [(w0A, "This is the position before step 7. It assumes that the active portfolio has a beta of 1."), (w0A / (1 - (1 - bA) * w0A), "The sign in the bottom of step 7 is "
                                                                                                                                                       "wrong. It is a plus."),
                            (1 - wA, "This is the weight of the market index."), (w0A * bA, "The position is multiplied by β<sub>A</sub>. Step 7 is a division by a bracket."),
                            (w0g / (1 + (1 - bA) * w0g), "The market's σ is not squared in step 5.")], mind=0.006)
        kort = f"<p><b>{f3(wA)}.</b> Step 5 gives w<sup>0</sup><sub>A</sub> = {f4(w0A)}. Step 7 corrects it for β<sub>A</sub> = {f4(bA)}.</p>"
        full = (HVA_SIMF + p5 + p7 + f"<p>The market index gets the rest: 1 − {f4(wA)} = {f4(wM)}.</p>"
                f"<p><b>Check.</b> β<sub>A</sub> is {'above' if bA > 1 else 'below'} 1, so the position must go {'up' if bA > 1 else 'down'} from step 5 to step 7. It does.</p>"
                "<p><b>Remember:</b> the sums of the rows with α, residual variance and β are all you need. The single stocks come back in step 8.</p>")
        return sporsmal(q, _alt(wA, feller, f3), kort, full, tall=vekt)

    if form in ("slutt", "neg"):
        i = min(range(n), key=lambda k: D["w"][k]) if form == "neg" else r.randrange(n)
        svar = wA * D["w"][i]
        if abs(svar) < 0.06:
            raise Avvis("for liten vekt")
        q = (start + _ramme(_simrader(D, "w0A")) + f"<p>What should the final weight of {navn[i]} be in the best risky portfolio?</p>")
        wi = D["w"][i]
        feller = [(wi, "This is the share inside the active portfolio. Multiply it by the share of the active portfolio."), (w0A * wi, "The beta adjustment in step 7 is skipped."),
                  (wA * D["w0"][i], "This uses the initial position. Only the scaled positions add up to 1."), (w0A / (1 - (1 - bA) * w0A) * wi, "The sign in the bottom of step 7 is wrong. It is "
                                                                                                                                          "a plus.")]
        if form == "neg":
            feller = [(-svar, "The size is right, but the sign is not. A negative alpha gives a short position."),
                      (0.0, "Leaving the stock out wastes information. A stock with a negative alpha is worth selling short.")] + feller
        feller = _velg(svar, feller, mind=0.006)
        kort = f"<p><b>{f3(svar)}.</b> Step 7 gives w<sup>*</sup><sub>A</sub> = {f4(wA)}. Step 8 multiplies it by the scaled position {_par(f4(wi))}.</p>"
        full = (HVA_SIMF + p7 + f"<p><b>Step 8: the final weight.</b> {f4(wA)} × {_par(f4(wi))} = {f4(svar)}.</p>"
                + _tab([""] + navn + ["Market"], [["Final weights"] + [f4(x) for x in D["slutt"]] + [f4(wM)]])
                + f"<p><b>Check.</b> The stocks and the market add up to 1{_avr([f4(x) for x in D['slutt']] + [f4(wM)])}.</p>"
                + ("<p><b>Remember:</b> the final weight has the same sign as alpha. A short position is not a mistake here. In Solver you must untick the box to see it.</p>" if form == "neg" else
                   "<p><b>Remember:</b> scaled positions in the middle, final weights at the end. Hand in the final ones.</p>"))
        return sporsmal(q, _alt(svar, feller, f3), kort, full, tall=vekt)

    if form == "vekt":
        i = r.randrange(n)
        svar = D["w0"][i] / D["sw"]
        q = (start + _ramme(_simrader(D, "sM")) + f"<p>What is the scaled position of {navn[i]} in the active portfolio, so that all three positions add up to 1?</p>")
        andel = lambda x: x[i] / sum(x)
        feller = _velg(svar, [(andel([a / s for a, s in zip(D["a"], D["se"])]), "This divides alpha by σ(e). The formula has the residual variance, so square σ(e)."),
                              (andel(D["a"]), "This splits by alpha alone. A stock with much risk of its own should get less."),
                              (D["w0"][i], "This is the initial position. Divide it by the sum of all three."),
                              (andel([a / (b * b * sM ** 2 + s * s) for a, b, s in zip(D["a"], D["b"], D["se"])]), "This divides by total variance. Only the residual variance counts here."),
                              (1 / 3, "This is an equal split. The positions depend on alpha and residual variance.")], mind=0.006)
        kort = (f"<p><b>{f3(svar)}.</b> The initial positions are {_liste([f4(x) for x in D['w0']])}. Divide {gen(navn[i])} by the sum, {f4(D['sw'])}.</p>")
        full = (HVA_SIMF + "<p><b>Step 1: the initial positions.</b> Alpha divided by σ(e) squared.</p>"
                + "".join(f"<p>{x}: {tall(a, d)}/{tall(s, 3)}² = {tall(a, d)}/{f6(s * s)} = {f4(w_)}</p>" for x, a, s, w_ in zip(navn, D["a"], D["se"], D["w0"]))
                + f"<p><b>Step 2: scale them.</b> The sum is {f4(D['sw'])}. {navn[i]}: {f4(D['w0'][i])}/{f4(D['sw'])} = {f4(svar)}.</p>"
                  f"<p><b>Check.</b> The three are {_liste([f4(x) for x in D['w']])}, which add up to 1{_avr([f4(x) for x in D['w']])}.</p>"
                  "<p><b>Remember:</b> β, E(R<sub>M</sub>) and σ<sub>M</sub> are in the sheet, but you do not need them yet. They come in at step 5.</p>")
        return sporsmal(q, _alt(svar, feller, f3), kort, full, tall=vekt)

    if form == "S":
        sm = EM / sM
        forhold = [a / s for a, s in zip(D["a"], D["se"])]
        svar = (sm ** 2 + sum(x * x for x in forhold)) ** 0.5
        if svar < 1.04 * sm:
            raise Avvis("for liten gevinst")
        uten = (sm ** 2 + sum(x * x for x in forhold if x > 0)) ** 0.5
        if min(forhold) < 0 and svar - uten < max(0.021 * svar, 0.005):
            raise Avvis("det skal merkes at aksjen med negativ alfa blir med")
        q = (start + _ramme(_simrader(D, "sM")) + "<p>You have run Solver on the Sharpe ratio, with the three stocks and the market. Short sales are allowed. Which Sharpe ratio should Solver end "
             "up with?</p>")
        feller = _velg(svar, [(uten if min(forhold) < 0 else None, "The stock with the negative alpha is left out. It counts just as much, because you can sell it short."),
                              (sm, "This is the Sharpe ratio of the market alone. The stocks have alphas, so they add something."),
                              (sm + sum(abs(x) for x in forhold), "The ratios are added directly. It is their squares that add up."),
                              (sm ** 2 + sum(x * x for x in forhold), "This is the squared Sharpe ratio. Take the root."),
                              (sm + sum(x * x for x in forhold), "The market's ratio must be squared too before you add. Then you take the root."),
                              ((sm ** 2 + sum(x * x for x in forhold[:1])) ** 0.5, "Only the first stock is counted.")], mind=0.005)
        kort = (f"<p><b>{f3(svar)}.</b> The squared ratios add up: {tall(sm, 5)}² + {' + '.join(f'{_par(f4(x))}²' for x in forhold)} = {f4(svar ** 2)}. Take the root.</p>")
        full = ("<p><b>A check without weights.</b> The ten steps and Solver give a full set of weights. If you only want to know whether the Sharpe ratio is right, there is a short cut that takes "
                "one minute.</p>"
                f"<p><b>Step 1: the market.</b> {tEM}/{tsM} = {f4(sm)}. Squared: {f6(sm ** 2)}.</p>"
                "<p><b>Step 2: the stocks.</b> Alpha over σ(e), squared.</p>"
                + "".join(f"<p>{x}: {tall(a, d)}/{tall(s, 3)} = {f4(z)}. Squared: {f6(z * z)}.</p>" for x, a, s, z in zip(navn, D["a"], D["se"], forhold))
                + f"<p><b>Step 3: add and take the root.</b> The sum is {f6(svar ** 2)}. The root is {f4(svar)}.</p>"
                  "<p><b>Check.</b> The answer must be above the market's own Sharpe ratio. If Solver shows less than this number, it stopped too early or the box is still ticked.</p>"
                  "<p><b>Remember:</b> beta does not matter for how good the best portfolio is. Only alpha and residual risk do.</p>")
        return sporsmal(q, _alt(svar, feller, f3), kort, full, hjelp=H_SIMS, tall=tallsvar(**dict(VEKT, abs=0.0016)))

    if form == "sharpe":
        bP = wM + wA * bA
        svar = D["ER"] / D["var"] ** 0.5
        q = (start + _ramme(_simrader(D, "wM")) + "<p>The last column has the sums: α<sub>A</sub>, σ²(e<sub>A</sub>) and β<sub>A</sub>. What is the Sharpe ratio of the best risky portfolio?</p>")
        v0 = bP ** 2 * sM ** 2
        feller = _velg(svar, [(EM / sM, "This is the Sharpe ratio of the market index alone."), (D["ER"] / v0 ** 0.5, "The residual risk of the active portfolio is left out of the variance."),
                              ((wM * EM + wA * aA) / (wM ** 2 * sM ** 2 + wA ** 2 * vA) ** 0.5, "The beta of the active portfolio is left out, both in the return and in the risk."),
                              (bP * EM / D["var"] ** 0.5, "The alpha is left out of the expected return."),
                              (D["ER"] / (v0 + wA * vA) ** 0.5, "The weight in front of the residual variance is not squared.")], rel=0.021, mind=0.004)
        kort = (f"<p><b>{f3(svar)}.</b> E(R<sub>P</sub>) = {f6(D['ER'])} and the variance is {f6(D['var'])}, so the ratio is {f6(D['ER'])}/{tall(D['var'] ** 0.5, 5)}.</p>")
        full = (HVA_SIMF + f"<p><b>First the beta of the whole portfolio.</b> {f4(wM)} + {f4(wA)} × {f4(bA)} = {f4(bP)}. The index has a beta of 1.</p>"
                f"<p><b>Step 9: expected excess return.</b> {f4(bP)} × {tEM} + {f4(wA)} × {f6(aA)} = {f6(D['ER'])}.</p>"
                f"<p><b>Step 10: variance.</b> {f4(bP)}² × {tsM}² + {f4(wA)}² × {f6(vA)} = {f6(D['var'])}. The root is {tall(D['var'] ** 0.5, 5)}.</p>"
                f"<p><b>The Sharpe ratio.</b> {f6(D['ER'])}/{tall(D['var'] ** 0.5, 5)} = {f4(svar)}. Nothing is subtracted, because the return is an excess return.</p>"
                f"<p><b>Check.</b> The market alone has {tEM}/{tsM} = {f4(EM / sM)}. The best portfolio must be above that. This is also how you show that you have found a maximum.</p>"
                "<p><b>Remember:</b> work out the portfolio's beta once and use it in both steps.</p>")
        return sporsmal(q, _alt(svar, feller, f3), kort, full, tall=tallsvar(**dict(VEKT, abs=0.0016)))

    # Fra den risikable porteføljen til investoren
    A = r.choice([2, 3, 4, 5, 6])
    rf = r.choice([0.02, 0.025, 0.03]) if slag == "år" else r.choice([0.002, 0.0025, 0.003])
    ER, var = D["ER"], D["var"]
    y = ER / (A * var)
    if not 0.35 < y < 2.4 or abs(y - 1) < 0.09:
        raise Avvis("urimelig y*")
    ygal = (ER - rf) / (A * var)
    f_rf = "The risk-free rate is subtracted once more. Capital R says that it is already done."
    p_y = f"<p><b>Step 1: her share in the risky portfolio.</b> y<sup>*</sup> = {f6(ER)}/({A} × {f6(var)}) = {f4(y)}.</p>"
    rest = (f"She borrows {_pct(y - 1, 1)} of her wealth at the risk-free rate." if y > 1 else f"She keeps {_pct(1 - y, 1)} in the risk-free asset.")
    rader = [[""] + navn + ["Market"], ["Risky portfolio"] + [f4(x) for x in D["slutt"]] + [f4(wM)], [SIM_ETIKETT["ER"], f6(ER)], ["Variance", f6(var)], [ETIKETT["rf"], tall(rf, 3 if slag == "år" else 4)],
             ["A", str(A)]]
    start2 = (f"<p>The index model has given you the best risky portfolio of {ORD[n]} stocks and the market index. {tid} E(R<sub>P</sub>) and the variance come from steps 9 and 10 on the "
              f"formula sheet.</p>{_ramme(rader)}")
    if form == "marked":
        svar = y * wM
        if abs(svar) < 0.05:
            raise Avvis("for liten vekt")
        q = (start2 + "<p>An investor has U = E(r) − ½Aσ² and can lend and borrow at r<sub>f</sub>. What share of her wealth ends up in the market index?</p>")
        feller = _velg(svar, [(wM, "This is the weight inside the risky portfolio. Multiply it by her share in that portfolio."), (ygal * wM, f_rf),
                              (ER / (A * var ** 0.5) * wM, "This divides by A times σ. The formula has the variance."), (y, "This is her share in the whole risky portfolio. The index is only a part "
                                                                                                                        "of it."),
                              (1 - y, "This is the share in the risk-free asset.")], mind=0.006)
        kort = f"<p><b>{f3(svar)}.</b> y<sup>*</sup> = {f6(ER)}/({A} × {f6(var)}) = {f4(y)}. The index is {f4(wM)} of the risky portfolio.</p>"
        full = ("<p><b>From one portfolio to one person.</b> The risky portfolio is the same for everybody. Her risk aversion decides how much of it she buys.</p>" + p_y
                + f"<p><b>Step 2: the market's part.</b> {f4(y)} × {_par(f4(wM))} = {f4(svar)}.</p><p><b>Step 3: the rest.</b> {rest}</p>"
                + _tab([""] + navn + ["Market", "Risk-free"], [["Final weights"] + [f4(y * x) for x in D["slutt"]] + [f4(y * wM), f4(1 - y)]])
                + f"<p><b>Check.</b> All the weights, with the risk-free asset, add up to 1{_avr([f4(y * x) for x in D['slutt']] + [f4(y * wM), f4(1 - y)])}.</p>"
                  "<p><b>Remember:</b> r<sub>f</sub> is in the sheet, but you do not use it for y<sup>*</sup>. E(R<sub>P</sub>) is already an excess return.</p>")
        return sporsmal(q, _alt(svar, feller, f3), kort, full, hjelp=H_SIMY, tall=vekt)
    i = r.randrange(n)
    wi = D["slutt"][i]
    if form == "y":
        svar = y * wi
        if abs(svar) < 0.06:
            raise Avvis("for liten vekt")
        q = (start2 + f"<p>An investor has U = E(r) − ½Aσ² and can lend and borrow at r<sub>f</sub>. What share of her wealth ends up in {navn[i]}?</p>")
        feller = _velg(svar, [(wi, "This is the weight inside the risky portfolio. Multiply it by her share in that portfolio."), (ygal * wi, f_rf),
                              (ER / (A * var ** 0.5) * wi, "This divides by A times σ. The formula has the variance."), (wi / y, "The weight is divided by y<sup>*</sup>. It should be multiplied."),
                              (y, "This is her share in the whole risky portfolio.")], mind=0.006)
        kort = f"<p><b>{f3(svar)}.</b> y<sup>*</sup> = {f6(ER)}/({A} × {f6(var)}) = {f4(y)}, times {f4(wi)} in the risky portfolio.</p>"
        full = ("<p><b>From one portfolio to one person.</b> The risky portfolio is the same for everybody. Her risk aversion decides how much of it she buys.</p>" + p_y
                + f"<p><b>Step 2: the stock.</b> {f4(y)} × {f4(wi)} = {f4(svar)}.</p><p><b>Step 3: the rest.</b> {rest}</p>"
                + _tab([""] + navn + ["Market", "Risk-free"], [["Final weights"] + [f4(y * x) for x in D["slutt"]] + [f4(y * wM), f4(1 - y)]])
                + f"<p><b>Check.</b> All the weights, with the risk-free asset, add up to 1{_avr([f4(y * x) for x in D['slutt']] + [f4(y * wM), f4(1 - y)])}.</p>"
                  "<p><b>Remember:</b> three factors in a row: scaled position × w<sup>*</sup><sub>A</sub> × y<sup>*</sup>. The sheet has already multiplied the first two.</p>")
        return sporsmal(q, _alt(svar, feller, f3), kort, full, hjelp=H_SIMY, tall=vekt)
    W = r.choice([200, 300, 400, 500, 600, 800, 1000, 1500, 2000]) * 1000
    svar = y * wi * W
    if abs(y * wi) < 0.06:
        raise Avvis("for liten vekt")
    q = (start2 + f"<p>An investor has U = E(r) − ½Aσ² and {_nok(W)}. She can lend and borrow at r<sub>f</sub>. How much money does she invest in {navn[i]}?</p>")
    feller = _velg(svar, [(wi * W, "This puts exactly all her money in the risky portfolio. Find out how much she wants there first."), (ygal * wi * W, f_rf),
                          (ER / (A * var ** 0.5) * wi * W, "This divides by A times σ. The formula has the variance."), (y * W, "This is the amount in the whole risky portfolio."),
                          (wi / y * W, "Her money is divided by y<sup>*</sup>. It should be multiplied.")], rel=0.03)
    kort = f"<p><b>{_nok(svar)}.</b> y<sup>*</sup> = {f6(ER)}/({A} × {f6(var)}) = {f4(y)}. Then {_nok(W)} × {f4(y)} × {f4(wi)}.</p>"
    vist = [tall(y * x * W) for x in D["slutt"]] + [tall(y * wM * W), tall((1 - y) * W)]
    full = ("<p><b>From one portfolio to one person.</b> The risky portfolio is the same for everybody. Her risk aversion decides how much of it she buys.</p>" + p_y
            + f"<p><b>Step 2: the amount in the risky portfolio.</b> {f4(y)} × {_nok(W)} = {_nok(y * W)}. {rest}</p>"
              f"<p><b>Step 3: the stock.</b> {f4(wi)} × {_nok(y * W)} = {_nok(svar)}.</p>"
            + _snudd([""] + navn + ["Market", "Risk-free"], [["Amount in NOK"] + vist])
            + f"<p><b>Check.</b> The amounts add up to {_nok(W)}{_avr(vist, W)}.</p>"
              "<p><b>Remember:</b> r<sub>f</sub> is in the sheet, but you do not use it for y<sup>*</sup>. E(R<sub>P</sub>) is already an excess return.</p>")
    return sporsmal(q, _alt(svar, feller, _nok), kort, full, hjelp=H_SIMY, tall=tallsvar(enhet="NOK", rel=0.005))
