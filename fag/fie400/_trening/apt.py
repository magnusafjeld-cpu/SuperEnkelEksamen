# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «apt» (prefiks apt-): faktormodeller, APT og arbitrasje.
   Kontrakten er docs/fie400-forfatterspek.md § 7.

   Tofaktoroppgaven er samme oppgave hver gang (øvingssett 2, vår 2023, høst 2026): finn r_f fra
   tre porteføljer, bygg de to rene faktorporteføljene, finn premiene, sjekk en fjerde portefølje,
   beskriv arbitrasjen og vis at gevinsten ikke avhenger av faktorene. Enfaktorsjekken kom våren
   2019, 2021 og 2025.

   Familier med tallsvar
     apt-portefolje    faktorbeta og forventet avkastning for en portefølje
     apt-enfaktor      r_f og premien fra to porteføljer i en enfaktormodell
     apt-nullbeta      vektene som tar bort faktorrisikoen
     apt-rf            r_f fra tre porteføljer i en tofaktormodell
     apt-rene          vektene i en ren faktorportefølje
     apt-premie        faktorpremiene
     apt-forventet     forventet avkastning på en veldiversifisert portefølje
     apt-fjerde        er en ny portefølje riktig priset
     apt-gevinst       sikker gevinst i kroner
     apt-overraskelse  faktisk avkastning etter faktoroverraskelser
     apt-utfall        gevinsten når faktorene slår ut
   Familier med tekstsvar
     apt-enarb         én faktor: er det arbitrasje, og hvordan
     apt-handel        arbitrasjen ben for ben, med beløp
     apt-regresjon     lese en faktorregresjon

   Statiske grupper: apt-enkeltaksje, apt-capm, apt-faktorpremie.

   Konvensjoner (kart/pensum-capm-apt.md): F er en overraskelse med forventning null, λ0 = r_f,
   λ_j = E(ren faktorportefølje j) − r_f. Porteføljen som kopierer, summerer til 100 %, arbitrasjen til 0.
   Kjøp den siden som har høyest forventet avkastning. Shortsalg er gratis og lån koster r_f.
   Alt regnes med eksakte brøker, så fasiten er uavrundet.
"""
from fractions import Fraction as Fr
from trening_lib import *  # noqa: F401,F403

KJERNE = {"apt-enarb", "apt-rf", "apt-rene", "apt-premie", "apt-handel"}
TOPP = {"apt-rf", "apt-rene", "apt-handel"}
NAVN = {
    "apt-enkeltaksje": "Single stock or well-diversified portfolio",
    "apt-capm": "APT against the CAPM",
    "apt-faktorpremie": "What a factor premium is",
}

PST = dict(skala=100, enhet="%", rel=0.002, abs=0.051)     # brøk i koden, prosent i feltet
NOKTOL = dict(enhet="NOK", rel=0.002)

# Beta i tideler for tre porteføljer. RENE er valgt slik at alle vektene (r_f-porteføljen og de to rene
# faktorporteføljene) blir korte desimaler. EKS gir brøker som 24/11, slik eksamen gjør.
RENE = [
    ((20, 5), (16, -2), (8, 9)), ((2, 6), (4, -6), (6, 2)), ((16, 15), (20, 5), (4, -5)), ((5, 10), (14, -6), (9, 14)),
    ((6, -2), (20, 15), (10, 10)), ((14, -5), (8, 15), (16, 5)), ((4, -4), (20, 10), (8, 12)), ((2, 8), (10, -4), (8, 4)),
    ((15, 10), (4, -2), (14, 18)), ((20, 8), (15, -3), (10, 6)), ((20, 10), (9, -4), (16, 14)), ((14, 12), (18, -6), (10, 5)),
    ((4, -5), (6, 10), (2, 5)), ((15, 15), (8, 12), (4, -4)), ((6, -6), (4, 11), (8, 2)), ((12, -2), (16, 6), (8, 10)),
    ((8, 3), (2, 7), (3, -2)), ((9, 4), (6, -4), (5, 10)), ((8, 14), (11, -2), (15, 10)), ((12, 7), (13, -2), (18, 3)),
    ((12, -2), (16, 2), (10, 6)), ((6, 6), (12, -2), (4, 2)), ((4, -4), (2, 2), (8, 4)), ((10, 5), (16, -3), (3, 6)),
    ((14, 3), (2, 5), (10, -3)), ((8, 4), (16, -4), (4, 3)), ((10, 8), (12, 14), (2, 4)), ((13, 18), (6, 16), (14, 4)),
    ((4, 12), (2, 8), (10, 4)), ((12, 12), (18, 10), (10, 6)), ((10, 12), (8, 6), (2, 8)), ((10, 9), (15, 3), (20, 7)),
    ((2, 18), (12, 8), (8, 2)),
]
EKS = [
    ((12, 16), (4, -3), (6, 18)), ((9, 8), (12, -6), (14, 3)), ((14, 3), (5, 5), (13, -4)), ((11, 3), (14, -2), (4, 2)),
    ((6, 4), (12, -4), (4, 2)), ((6, 2), (20, -2), (4, 8)), ((12, -4), (16, 18), (5, 5)), ((8, -6), (13, 14), (6, 8)),
    ((16, 4), (14, -6), (10, 8)), ((10, 2), (12, 12), (2, -4)), ((13, 3), (6, 6), (11, -4)), ((16, -5), (2, 10), (13, 5)),
    ((6, 9), (2, -2), (20, 5)), ((20, 10), (8, 12), (14, -4)), ((5, -5), (13, 16), (4, 3)), ((3, 6), (14, 3), (15, -5)),
    ((10, 10), (8, 18), (4, 12)), ((4, 7), (8, 6), (2, 4)),
]


# ---------------------------------------------------------------- tall som tekst
def _et(x, maxd=4, mind=0):
    """Tallet i korteste eksakte form: 1.20 → «1.2», 3 → «3». Ellers maxd desimaler."""
    x = float(x)
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _p(x, maxd=3, mind=0):
    """Brøk til prosent i korteste eksakte form: 0.028 → «2.8%», 25/17 → «147.059%»."""
    return _et(float(Fr(x) * 100) if isinstance(x, Fr) else round(x * 100, 9), maxd, mind) + "%"


def _pe(x, maxd=3):
    """Som _p, men uten prosenttegnet, til regnestykker i prosent."""
    return _p(x, maxd)[:-1]


def _par(x, maxd=4):
    """«(−0.2)» når tallet er negativt, ellers tallet. Til bruk inne i et regnestykke."""
    return f"({_et(x, maxd)})" if x < 0 else _et(x, maxd)


def _nok(x, d=0):
    """Minustegnet står rett foran tallet: «NOK −120 000»."""
    return "NOK" + NBSP + tall(float(x), d)


def _mill(x):
    return _et(x, 3) + NBSP + "million"


def _ledd(b, sym):
    """« + 1.2F», « − 0.2F», « + F»: ett ledd i en likning. Tomt når koeffisienten er null."""
    if b == 0:
        return ""
    return (" − " if b < 0 else " + ") + ("" if abs(b) == 1 else _et(abs(b))) + sym


def _sum(koeff, symboler):
    """«0.7λ1 − 1.2λ2» uten pluss foran det første leddet."""
    s = "".join(_ledd(b, y) for b, y in zip(koeff, symboler))
    return s[3:] if s.startswith(" + ") else "−" + s[3:]


L1, L2, L3 = "λ<sub>1</sub>", "λ<sub>2</sub>", "λ<sub>3</sub>"
RF = "r<sub>f</sub>"
W = {n: f"w<sub>{n}</sub>" for n in "ABCDPQ"}


def _og(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


# ---------------------------------------------------------------- oppgavetekst
def _likninger(navn, E, B, en=False):
    """Porteføljene slik eksamen skriver dem: r_A = 0.028 + 1.2F1 − 0.2F2 + e_A."""
    ut = []
    for n, m, b in zip(navn, E, B):
        s = f"r<sub>{n}</sub> = {_et(m, 4, 2)}"
        for j, x in enumerate(b, 1):
            s += _ledd(x, "F" if en else f"F<sub>{j}</sub>")
        ut.append(s + f" + e<sub>{n}</sub>")
    return "<p>" + "<br>".join(ut) + "</p>"


def _des(verdier, mind=1, maxd=3):
    """Minste antall desimaler (minst mind) som viser alle tallene i en kolonne eksakt."""
    return next((d for d in range(mind, maxd + 1) if all(abs(rund(float(v), d) - float(v)) < 1e-9 for v in verdier)), maxd)


def _tabell(navn, E, B, en=False):
    """De samme opplysningene som tabell i prosent. Like mange desimaler nedover i hver kolonne."""
    k = len(B[0])
    hode = "<th>Portfolio</th>" + ('<th class="n">Expected return</th>' if E else "") + "".join(
        f'<th class="n">{"Factor beta" if en else f"Beta on factor {j}"}</th>' for j in range(1, k + 1))
    dE = _des([Fr(e) * 100 for e in E]) if E else 0
    dB = [_des([b[j] for b in B]) for j in range(k)]
    rader = "".join(
        f"<tr><td>{n}</td>" + (f'<td class="n">{tall(float(Fr(E[i]) * 100), dE)}%</td>' if E else "")
        + "".join(f'<td class="n">{tall(float(x), dB[j])}</td>' for j, x in enumerate(b)) + "</tr>"
        for i, (n, b) in enumerate(zip(navn, B)))
    klasse = "data excel" if k >= 2 and len(navn) >= 3 else "data"
    return f'<table class="{klasse}"><thead><tr>{hode}</tr></thead><tbody>{rader}</tbody></table>'


def _data(r, navn, E, B, en=False, form=None):
    """Likninger eller tabell, trukket når form ikke er gitt."""
    form = form or r.choice(["lik", "tab"])
    return _likninger(navn, E, B, en) if form == "lik" else _tabell(navn, E, B, en)


MODELL2 = ("Realised returns follow a two-factor model: r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + "
           "β<sub>i2</sub>F<sub>2</sub> + e<sub>i</sub>.")


# ---------------------------------------------------------------- regning
def _vekter(B, mål):
    """Vektene i tre porteføljer som summerer til 1 og gir eksponeringene i mål. Eksakte brøker."""
    (a1, a2), (b1, b2), (c1, c2) = B
    D = (a1 - c1) * (b2 - c2) - (b1 - c1) * (a2 - c2)
    if D == 0:
        raise Avvis("porteføljene ligger på linje")
    m1, m2 = mål
    wa = ((m1 - c1) * (b2 - c2) - (b1 - c1) * (m2 - c2)) / D
    wb = ((a1 - c1) * (m2 - c2) - (a2 - c2) * (m1 - c1)) / D
    return wa, wb, 1 - wa - wb


def _snitt(w, x):
    return sum(a * b for a, b in zip(w, x))


def _to(a, b, c, d, e, f):
    """Løser ax + by = c og dx + ey = f."""
    D = a * e - d * b
    if D == 0:
        raise Avvis("likningene er avhengige")
    return (c * e - f * b) / D, (a * f - d * c) / D


def _brøk(t1, t2, n1, n2, maxd=4):
    """Regnestykket bak én ukjent: «(2.6 × 0.3 − 1.4 × (−0.5))/(…)» for (t1 − t2)/(n1 − n2)."""
    g = lambda x, y: f"{_par(x, maxd)} × {_par(y, maxd)}"
    return f"({g(*t1)} − {g(*t2)})/({g(*n1)} − {g(*n2)})"


def _sett(r, liste, lav=5, hoy=200, rf=None):
    """Et tofaktorsett: beta, r_f, premier og forventet avkastning som brøker. Rekkefølgen på porteføljene stokkes."""
    B = [tuple(Fr(x, 10) for x in p) for p in r.choice(liste)]
    r.shuffle(B)
    rf = rf or Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
    l1, l2 = (Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], 2))
    E = [rf + b1 * l1 + b2 * l2 for b1, b2 in B]
    if not all(Fr(lav, 1000) <= e <= Fr(hoy, 1000) for e in E) or len(set(E)) < 3:
        raise Avvis("urimelig forventet avkastning")
    return B, rf, l1, l2, E


# ---------------------------------------------------------------- alternativer og familier
def _alt(r, svar, vis, feller, fast=1, rel=0.02, avst=0.0, lav=None, hoy=None):
    """Fasiten og tre feller. feller: [(verdi, tekst)]. De `fast` første er alltid med, resten trekkes.
       Alle ligger minst rel og avst fra fasiten og fra hverandre. Feller utenfor [lav, hoy] brukes ikke."""
    svar = float(svar)
    valgt = []

    def ok(v):
        if v is None or (lav is not None and v < lav) or (hoy is not None and v > hoy):
            return False
        return all(not nær(v, u, rel) and abs(v - u) > avst and vis(v) != vis(u) for u in [svar] + [x for x, _ in valgt])
    feller = [(None if v is None else float(v), t) for v, t in feller]
    for v, t in feller[:fast]:
        if not ok(v):
            raise Avvis("den viktigste fella ligger for nær svaret")
        valgt.append((v, t))
    rest = list(feller[fast:])
    r.shuffle(rest)
    for v, t in rest:
        if len(valgt) == 3:
            break
        if ok(v):
            valgt.append((v, t))
    if len(valgt) < 3:
        raise Avvis("for få feller som skiller seg fra svaret")
    return [R(vis(svar), svar)] + [F(vis(v), t, v) for v, t in valgt]


def _fam(id, former, tittel, hjelp, type="regne"):
    """Som @familie, men hver variant har sin egen form: funksjonen får (r, form), og former[n] er formen til
       variant n + 1. En avvist trekning prøver samme form på nytt, så formene fordeler seg slik listen sier."""
    def dek(fn):
        nr, sett = [0], set()

        def variant(r):
            for _ in range(500):
                try:
                    sp = fn(r, former[nr[0] % len(former)])
                except Avvis:
                    continue
                if sp["q"] in sett or len({a.tekst for a in sp["alternativer"]}) < 4:
                    continue
                sett.add(sp["q"])
                nr[0] += 1
                return sp
            raise Avvis("fant ingen gode tall for formen")
        familie(id, tema="apt", antall=len(former), tittel=tittel, type=type, hjelp=hjelp)(variant)
        return fn
    return dek


# ---------------------------------------------------------------------------
# apt-portefolje · Faktorbeta og forventet avkastning for en portefølje
# ---------------------------------------------------------------------------
HVA_PF = ("<p><b>What this is about.</b> A portfolio takes over the exposures of what it holds. If half your money follows a "
          "factor one for one and the other half ignores it, your wealth moves half as much. Factor betas and expected returns "
          "are therefore weighted averages.</p>")


@_fam("apt-portefolje", ["beta-lån", "avk-rest", "beta-kort", "avk-lån", "beta-tre", "avk-kort", "mål", "beta-rest", "avk-tre"],
      tittel="Factor beta and expected return of a portfolio",
      hjelp=hjelp3(
          "The question is about a portfolio of portfolios. You find its exposure to a factor or its expected return from the parts "
          "it is built of.",
          "β<sub>Pj</sub> = Σ w<sub>i</sub>β<sub>ij</sub> and E(r<sub>P</sub>) = Σ w<sub>i</sub>E(r<sub>i</sub>). The weights are "
          "shares of your own money and sum to 1. The risk-free asset has a beta of zero on every factor. Loans and short positions "
          "have negative weights.",
          "<p><b>Step 1: the weights.</b> Divide each amount by your own money. What you borrow or sell short gets a minus sign. Check "
          "that the weights sum to 1.</p>"
          "<p><b>Step 2: the right column.</b> Use the betas on the factor you are asked about, or the expected returns.</p>"
          "<p><b>Step 3: multiply and add.</b></p>"
          "<p><b>Watch out:</b> the risk-free asset adds nothing to a beta, but its interest counts in the expected return.</p>"))
def _(r, form):
    if form == "mål":
        V, b, m = r.choice([(12, 15, 9), (20, 16, 12), (30, 12, 8), (8, 14, 7), (15, 18, 12), (40, 13, 78), (25, 11, 88)])
        b, m = Fr(b, 10), Fr(m, 10) if m < 20 else Fr(m, 100)
        svar = V * (1 - m / b)
        alt = _alt(r, svar, lambda v: "NOK" + NBSP + _mill(v), [
            (V * m / b, "This is the amount that stays in the portfolio. You were asked how much to move."),
            (V * (b - m), "You multiplied the amount by the fall in beta. Moving one krone lowers the exposure by the whole beta of the "
                          "portfolio, so divide by that beta."),
            (V * (1 - m), "You compared the target with a beta of 1. The portfolio starts from its own beta."),
            (V * (b - m) / m, "You divided by the target beta. The share left in the portfolio is the target over the old beta."),
        ])
        q = (f"<p>A foundation has NOK {_mill(V)} in a well-diversified portfolio. Returns follow a one-factor model and the portfolio "
             f"has a factor beta of {_et(b)}. The board wants a factor beta of {_et(m)}.</p>"
             f"<p>How many NOK million must be moved from the portfolio to the risk-free asset?</p>")
        kort = (f"<p><b>NOK {_mill(svar)}.</b> The share left in the portfolio is {_et(m)}/{_et(b)} = {_p(m / b)}, since the risk-free "
                f"asset has a beta of zero. The rest, {_p(1 - m / b)} of {V} million, is moved.</p>")
        full = (HVA_PF
                + f"<p><b>Step 1: the equation.</b> Let w be the share that stays in the portfolio. The risk-free asset has a beta of zero, so "
                  f"the new beta is w × {_et(b)} + (1 − w) × 0 = {_et(m)}.</p>"
                  f"<p><b>Step 2: solve.</b> w = {_et(m)}/{_et(b)} = {_p(m / b)}.</p>"
                  f"<p><b>Step 3: the amount.</b> {_p(1 - m / b)} of NOK {V} million is <b>NOK {_mill(svar)}</b>.</p>"
                  f"<p><b>Check.</b> The foundation now holds {_mill(V - svar)} in the portfolio. {_et(V - svar, 3)} × {_et(b)}/{V} = {_et(m)}.</p>"
                  "<p><b>Remember:</b> mixing with the risk-free asset scales every factor beta by the share you keep. This is how you copy a "
                  "portfolio with a lower beta.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK million", rel=0.002, abs=0.006))

    hva, slag = form.split("-")
    B, rf, l1, l2, E = _sett(r, RENE)
    j = r.choice([0, 1])
    beta = hva == "beta"
    x = [b[j] for b in B] if beta else E
    annen = [b[1 - j] for b in B]
    vis = (lambda v: _et(v, 3)) if beta else (lambda v: _p(v))
    kol = f"beta on factor {j + 1}" if beta else "expected return"
    if slag == "tre":
        w = [Fr(k, 100) for k in r.choice([(40, 90, -30), (70, 50, -20), (-25, 75, 50), (120, -50, 30), (60, -40, 80), (-10, 80, 30)])]
        svar = _snitt(w, x)
        k = next(i for i in range(3) if w[i] < 0)
        n = "ABC"[k]
        feller = [
            (_snitt([abs(v) for v in w], x), f"You counted the short position in {n} with a plus sign. What you sell short pulls the other way."),
            (sum(x) / 3, "This is the plain average of the three. The weights are not equal."),
            (_snitt([v if v > 0 else 0 for v in w], x), f"You left the short position in {n} out. Then the weights do not sum to 1."),
            (_snitt(w, annen) if beta else None, "You used the betas on the other factor."),
            (_snitt([v if v > 0 else 0 for v in w], x) / sum(v for v in w if v > 0), f"You left {n} out and scaled the other weights up. The "
                                                                                     "short position is part of the portfolio."),
        ]
        q = (f"<p>Returns follow a two-factor model. A fund holds three well-diversified portfolios with weights of {_p(w[0])} in A, "
             f"{_p(w[1])} in B and {_p(w[2])} in C.</p>" + _tabell("ABC", E, B)
             + ("<p>What is the fund's beta on factor " + str(j + 1) + "?</p>" if beta else "<p>What is the fund's expected return?</p>"))
        steg1 = (f"<p><b>Step 1: the weights.</b> They are given and sum to 100%. The minus on {n} means that the fund has sold it short and "
                 "used the money to buy more of the others.</p>")
        ledd = " + ".join(f"{_par(a)} × {_par(b) if beta else _p(b)}" for a, b in zip(w, x))
        vekttekst = f"{_p(w[0])}, {_p(w[1])} and {_p(w[2])}"
        kontroll = (f"<p><b>Check.</b> A short position can take the result outside the range of the three portfolios. Selling {n} short "
                    f"{'lowers' if x[k] > 0 else 'raises'} the total, since its {kol} is {_et(x[k]) if beta else _p(x[k])}.</p>")
    else:
        eg, a, b = r.choice({"lån": [(5, 4, 3), (4, 3, 2), (10, 9, 3), (20, 18, 8), (8, 6, 4)],
                             "rest": [(10, 5, 2), (8, 4, 2), (20, 12, 3), (5, 2, 1), (4, 1, 2)],
                             "kort": [(10, 12, 4), (5, 6, 2), (8, 10, 4), (20, 22, 8), (4, 5, 2)]}[slag])
        if slag == "kort":
            b = -b
        c = eg - a - b                                      # risikofritt: negativt er lån
        w = [Fr(a, eg), Fr(b, eg), Fr(c, eg)]
        x = x[:2]
        rente = Fr(0) if beta else rf
        svar = w[0] * x[0] + w[1] * x[1] + w[2] * rente
        risk = w[0] * x[0] + w[1] * x[1]
        if beta:
            feller = [(risk / (w[0] + w[1]), {
                "lån": "You divided by everything you bought. Part of it is paid with borrowed money. The weights are measured on your own money.",
                "rest": "You left the risk-free money out of the weights. It has no factor beta, but it is part of your portfolio.",
                "kort": "You divided by the net amount in the two portfolios. Part of your own money sits in the risk-free asset."}[slag])]
            if slag == "kort":
                feller.insert(0, (w[0] * x[0] - w[1] * x[1], "You counted the short position with a plus sign. What you sell short pulls the "
                                                             "other way."))
            feller += [(risk + w[2], "You gave the risk-free asset a beta of 1. It does not move with any factor."),
                       (w[0] * annen[0] + w[1] * annen[1], "You used the betas on the other factor."),
                       ((x[0] + x[1]) / 2, "This is the plain average of the two betas. The amounts are not equal and the risk-free asset is "
                                           "missing.")]
        else:
            feller = [(risk, {"lån": "You left out the interest on the loan.",
                              "rest": "You left out the interest on the risk-free part of the portfolio.",
                              "kort": "You left out the interest on the money in the risk-free asset."}[slag])]
            if slag == "kort":
                feller.append((w[0] * x[0] - w[1] * x[1] + w[2] * rente, "You added the return on what you sold short. You pay that return, so it "
                                                                         "has a minus sign."))
            feller += [(risk - w[2] * rente if slag == "lån" else None, "You added the interest on the loan. A borrower pays interest."),
                       (risk / (w[0] + w[1]), {"lån": "This is the average return on everything you bought. You were asked about your own money.",
                                               "rest": "This is the return on the money in the two portfolios only.",
                                               "kort": "You divided by the net amount in the two portfolios. Your own money is larger."}[slag]),
                       ((x[0] + x[1]) / 2, "This is the plain average of the two portfolios. The amounts are not equal."),
                       ((x[0] + x[1] + rf) / 3, "This is the plain average of the three assets. The amounts are not equal.")]
        start = {"lån": f"You have NOK {_mill(eg)} of your own. You borrow NOK {_mill(-c)} at the risk-free rate of {_p(rf)}. You buy "
                        f"portfolio A for {_mill(a)} and portfolio B for {_mill(b)}.",
                 "rest": f"You have NOK {_mill(eg)}. You put {_mill(a)} in portfolio A, {_mill(b)} in portfolio B and the rest in the "
                         f"risk-free asset, which pays {_p(rf)}.",
                 "kort": f"You have NOK {_mill(eg)}. You sell portfolio B short for {_mill(-b)} and buy portfolio A for {_mill(a)}. The "
                         f"money that is left goes into the risk-free asset, which pays {_p(rf)}."}[slag]
        q = (f"<p>Returns follow a two-factor model. {start}</p>" + _tabell("AB", E[:2], B[:2])
             + (f"<p>What is the beta of your total position on factor {j + 1}, measured on your own money?</p>" if beta
                else "<p>What is the expected return on your own money?</p>"))
        steg1 = (f"<p><b>Step 1: the weights.</b> Divide by your own NOK {_mill(eg)}: {a}/{eg} = {_et(w[0])} in A, "
                 f"{'−' if b < 0 else ''}{abs(b)}/{eg} = {_et(w[1])} in B and {'−' if c < 0 else ''}{abs(c)}/{eg} = {_et(w[2])} in the risk-free "
                 f"asset. They sum to 1.</p>")
        ledd = (f"{_et(w[0])} × {_par(x[0]) if beta else _p(x[0])} + {_par(w[1])} × {_par(x[1]) if beta else _p(x[1])}"
                + (f" + {_par(w[2])} × 0" if beta else f" + {_par(w[2])} × {_p(rf)}"))
        vekttekst = f"{_et(w[0])} in A, {_et(w[1])} in B and {_et(w[2])} risk-free"
        kontroll = {
            "lån": "<p><b>Check.</b> With borrowed money you own more than 100% of risky portfolios. That is why the result can lie above both "
                   "of them. " + ("The loan itself has no factor beta.</p>" if beta else "The interest on the loan pulls it down again.</p>"),
            "rest": "<p><b>Check.</b> Money in the risk-free asset dampens everything. "
                    + ("Every factor beta is scaled down by the share you keep outside.</p>" if beta else
                       "The result lies between the interest rate and the return on the two portfolios.</p>"),
            "kort": "<p><b>Check.</b> The proceeds of the short sale pay for part of A. The three amounts still sum to your own money: "
                    f"{a} − {abs(b)} + {c} = {eg}.</p>"}[slag]
    alt = _alt(r, svar, vis, feller, avst=0.012 if beta else 0.0011, lav=-3 if beta else -0.05, hoy=4 if beta else 0.35)
    kort = (f"<p><b>{vis(svar)}.</b> The weights are {vekttekst}. "
            + (f"β<sub>P{j + 1}</sub>" if beta else "E(r<sub>P</sub>)") + f" = {ledd} = {vis(svar)}.</p>")
    full = (HVA_PF + steg1
            + f"<p><b>Step 2: the right column.</b> You need the {kol}"
            + (". The risk-free asset has a beta of zero" if beta and slag != "tre" else "") + ".</p>"
            + f"<p><b>Step 3: multiply and add.</b> {ledd} = <b>{vis(svar)}</b>.</p>" + kontroll
            + "<p><b>Remember:</b> weights are shares of your own money. They sum to 1 with the risk-free asset included.</p>")
    return sporsmal(q, alt, kort, full, tall=tallsvar(rel=0.002, abs=0.0006) if beta else tallsvar(**PST))


# ---------------------------------------------------------------------------
# apt-enfaktor · r_f og premien fra to porteføljer
# ---------------------------------------------------------------------------
HVA_EN = ("<p><b>What this is about.</b> With one factor, all well-diversified portfolios lie on a straight line: E(r) = r<sub>f</sub> + "
          "βλ. The slope λ is the premium for one unit of factor beta. The line starts at r<sub>f</sub>, where beta is zero. Two "
          "portfolios give you two points and two points fix the line.</p>")


@_fam("apt-enfaktor", ["rf", "premie", "tredje", "rf", "beta", "premie", "rf", "tredje", "premie"],
      tittel="One factor: risk-free rate and premium from two portfolios",
      hjelp=hjelp3(
          "Two correctly priced portfolios in a one-factor model lie on the same line. The question asks for a point on that line or for "
          "its slope.",
          "E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>λ for every well-diversified portfolio. The formula sheet writes r<sub>f</sub> as "
          "λ<sub>0</sub>. The slope is λ = (difference in expected return)/(difference in beta).",
          "<p><b>Step 1: the slope.</b> Subtract one pricing equation from the other. The risk-free rate drops out. Divide the gap in expected "
          "return by the gap in beta.</p>"
          "<p><b>Step 2: the start of the line.</b> Take one portfolio and subtract its beta times the slope from its expected return.</p>"
          "<p><b>Step 3: use the line.</b> With the start and the slope you can price any beta or find the beta behind a return.</p>"
          "<p><b>Watch out:</b> the premium belongs to one unit of beta. A portfolio's own risk premium is beta times as large.</p>"))
def _(r, form):
    rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40, 45]), 1000)
    lam = Fr(r.choice([30, 40, 45, 50, 55, 60, 65, 70, 80]), 1000)
    ba, bb = r.choice([(14, 6), (12, 5), (15, 8), (16, 4), (13, 9), (18, 6), (11, 4), (9, 3), (17, 12), (12, -4), (8, -2), (15, 3)])
    ba, bb = Fr(ba, 10), Fr(bb, 10)
    if r.random() < 0.5:
        ba, bb = bb, ba
    Ea, Eb = rf + ba * lam, rf + bb * lam
    if min(Ea, Eb) < 0 or max(Ea, Eb) > Fr(17, 100) or lam == rf:
        raise Avvis("urimelige tall")
    navn = r.choice(["AB", "AB", "PQ"])
    a, b = navn
    hoy, lav = ((a, Ea, ba), (b, Eb, bb)) if ba > bb else ((b, Eb, bb), (a, Ea, ba))
    db, dE = hoy[2] - lav[2], hoy[1] - lav[1]
    q0 = ("<p>Returns follow a one-factor model. Two well-diversified portfolios are correctly priced.</p>"
          + _data(r, navn, [Ea, Eb], [(ba,), (bb,)], en=True))
    steg1 = (f"<p><b>Step 1: the slope.</b> {hoy[0]} has {_et(db)} more beta than {lav[0]} and earns {_pe(dE)} percentage points more. One "
             f"unit of beta pays λ = {_pe(dE)}/{_et(db)} = {_p(lam)}.</p>")
    steg2 = (f"<p><b>Step 2: the start of the line.</b> r<sub>f</sub> = E(r<sub>{hoy[0]}</sub>) − β<sub>{hoy[0]}</sub>λ = {_p(hoy[1])} − "
             f"{_et(hoy[2])} × {_p(lam)} = {_p(rf)}.</p>")
    wh = -lav[2] / db
    husk = "<p><b>Remember:</b> slope first, then the start of the line. Always divide by the gap in beta.</p>"
    if form == "rf":
        svar = rf
        feller = [
            (hoy[1] - lam, f"You subtracted the premium once. {hoy[0]} does not have a beta of 1, so its own risk premium is not the factor "
                           "premium."),
            (hoy[1] - hoy[2] * dE, "You used the gap in expected return as the premium. The two betas are not one unit apart."),
            (lam, "This is the premium for one unit of beta, the slope of the line. The question asks where the line starts."),
            ((Ea + Eb) / 2, "This is the average of the two returns. An equal mix still has factor risk."),
            (rf * db, "The weights in your zero-beta mix do not sum to 1. Divide by their sum."),
            ((hoy[2] * hoy[1] - lav[2] * lav[1]) / db, "The weights in the zero-beta mix are swapped. Your mix has a large beta."),
        ]
        q = q0 + "<p>What must the risk-free rate be if there is no arbitrage?</p>"
        kort = (f"<p><b>{_p(rf)}.</b> λ = {_pe(dE)}/{_et(db)} = {_p(lam)}. Then r<sub>f</sub> = {_p(hoy[1])} − {_et(hoy[2])} × {_p(lam)} = "
                f"{_p(rf)}.</p>")
        full = (HVA_EN + steg1 + steg2.replace(_p(rf) + ".</p>", f"<b>{_p(rf)}</b>.</p>")
                + f"<p><b>Check with a riskless mix.</b> {_p(wh)} in {hoy[0]} and {_p(1 - wh)} in {lav[0]} has a beta of {_par(wh)} × {_et(hoy[2])} + "
                  f"{_par(1 - wh)} × {_par(lav[2])} = 0. It earns {_par(wh)} × {_p(hoy[1])} + {_par(1 - wh)} × {_p(lav[1])} = {_p(rf)}. The exam accepts "
                  "both ways.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.03, hoy=0.25), kort, full, tall=tallsvar(**PST))
    if form == "premie":
        svar = lam
        feller = [
            (dE, "This is the gap in expected return. The two portfolios do not lie one unit of beta apart."),
            (hoy[1] / hoy[2], "You divided the whole expected return by beta. Part of the return is the risk-free rate, which is not pay for risk."),
            (rf, "This is the risk-free rate, where the line starts. The question asks for the slope."),
            (hoy[2] * lam, f"This is the risk premium on portfolio {hoy[0]}. The factor premium is for one unit of beta."),
            (rf + lam, "This is the expected return of a portfolio with a beta of 1. Subtract the risk-free rate to get the premium."),
        ]
        q = q0 + "<p>What is the risk premium of the factor, that is λ for one unit of beta?</p>"
        kort = (f"<p><b>{_p(lam)}.</b> {hoy[0]} earns {_pe(dE)} percentage points more for {_et(db)} more beta: {_pe(dE)}/{_et(db)} = "
                f"{_pe(lam)}.</p>")
        full = (HVA_EN + steg1.replace(f"= {_p(lam)}.</p>", f"= <b>{_p(lam)}</b>.</p>") + steg2
                + f"<p><b>Check.</b> Price {lav[0]} with the line: {_p(rf)} + {_par(lav[2])} × {_p(lam)} = {_p(lav[1])}, which is what the "
                  f"question gives.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.03, hoy=0.25), kort, full, tall=tallsvar(**PST))
    n = {"AB": "C", "PQ": "S"}[navn]
    bc = Fr(r.choice([2, 5, 7, 10, 11, 14, 16, 19, 20]), 10)
    if bc in (ba, bb):
        raise Avvis("samme beta som en av de to")
    Ec = rf + bc * lam
    if form == "tredje":
        feller = [
            (hoy[1] * bc / hoy[2], f"You scaled the return on {hoy[0]} with beta. Only the part above the risk-free rate grows with beta."),
            (bc * lam, "You left out the risk-free rate. This is only the risk premium."),
            (rf + bc * dE, "You used the gap in expected return as the premium. The two betas are not one unit apart."),
            (hoy[1] + (bc - hoy[2]) * dE, "You used the gap in expected return as the premium. The two betas are not one unit apart."),
            ((Ea + Eb) / 2, "This is the average of the two portfolios. It is right only for a beta halfway between them."),
            (rf + lam, "This is the return for a beta of 1."),
        ]
        q = q0 + (f"<p>A third well-diversified portfolio, {n}, has a factor beta of {_et(bc)}. What expected return leaves no arbitrage?</p>")
        kort = (f"<p><b>{_p(Ec)}.</b> λ = {_pe(dE)}/{_et(db)} = {_p(lam)} and r<sub>f</sub> = {_p(hoy[1])} − {_et(hoy[2])} × {_p(lam)} = "
                f"{_p(rf)}. So E(r<sub>{n}</sub>) = {_p(rf)} + {_et(bc)} × {_p(lam)}.</p>")
        full = (HVA_EN + steg1 + steg2
                + f"<p><b>Step 3: price {n}.</b> E(r<sub>{n}</sub>) = {_p(rf)} + {_et(bc)} × {_p(lam)} = <b>{_p(Ec)}</b>.</p>"
                  f"<p><b>Check without the line.</b> Mix the two portfolios to a beta of {_et(bc)}: {_p((bc - lav[2]) / db)} in {hoy[0]} and "
                  f"{_p((hoy[2] - bc) / db)} in {lav[0]}. The mix has the same factor risk as {n} and must earn the same.</p>"
                + husk)
        return sporsmal(q, _alt(r, Ec, _p, feller, avst=0.0011, lav=-0.03, hoy=0.3), kort, full, tall=tallsvar(**PST))
    if Ec > Fr(18, 100):
        raise Avvis("for høy avkastning")
    feller = [
        (Ec / lam, "You divided the whole expected return by the premium. Take the risk-free rate off first."),
        (Ec / hoy[1] * hoy[2], f"You scaled the beta of {hoy[0]} with the ratio of the returns. The risk-free rate is part of both returns, so the "
                               "ratio is misleading."),
        ((Ec - rf) / dE, "You used the gap in expected return as the premium. The two betas are not one unit apart."),
        ((ba + bb) / 2, "This is the average beta of the two portfolios."),
        ((Ec - rf) / rf if rf != lam else None, "You divided by the risk-free rate. Divide by the premium for one unit of beta."),
    ]
    q = q0 + (f"<p>A third well-diversified portfolio, {n}, is also correctly priced. Its expected return is {_p(Ec)}. What is its factor beta?</p>")
    kort = (f"<p><b>{_et(bc)}.</b> λ = {_pe(dE)}/{_et(db)} = {_p(lam)} and r<sub>f</sub> = {_p(rf)}. Beta is the risk premium over λ: ({_pe(Ec)} − "
            f"{_pe(rf)})/{_pe(lam)} = {_et(bc)}.</p>")
    full = (HVA_EN + steg1 + steg2
            + f"<p><b>Step 3: read the line backwards.</b> {n} earns {_pe(Ec)} − {_pe(rf)} = {_pe(Ec - rf)} percentage points above the risk-free "
              f"rate. One unit of beta pays {_pe(lam)}. So β<sub>{n}</sub> = {_pe(Ec - rf)}/{_pe(lam)} = <b>{_et(bc)}</b>.</p>"
              f"<p><b>Check.</b> {_p(rf)} + {_et(bc)} × {_p(lam)} = {_p(Ec)}.</p>" + husk)
    return sporsmal(q, _alt(r, bc, lambda v: _et(v, 3), feller, avst=0.02, lav=0, hoy=8), kort, full, tall=tallsvar(rel=0.002, abs=0.0006))


# ---------------------------------------------------------------- regnestykker som brukes flere steder
def _prissteg(navn, E, B, l1, l2):
    """De to første stegene når r_f er ukjent: prislikningene, differansene og løsningen for premiene."""
    a, b, c = navn
    (a1, a2), (b1, b2), (c1, c2) = B
    p1, q1, h1 = a1 - c1, a2 - c2, (E[0] - E[2]) * 100
    p2, q2, h2 = b1 - c1, b2 - c2, (E[1] - E[2]) * 100
    t, n = h1 * q2 - h2 * q1, p1 * q2 - p2 * q1
    likn = "<br>".join(f"{x}: {_pe(e)} = {RF}{_ledd(b_[0], L1)}{_ledd(b_[1], L2)}" for x, e, b_ in zip(navn, E, B))
    return (f"<p><b>Step 1: one pricing equation per portfolio, in percent.</b><br>{likn}</p>"
            f"<p><b>Step 2: remove r<sub>f</sub>.</b> Subtract the line for {c} from the other two:<br>"
            f"{a} minus {c}: {_et(h1)} = {_sum((p1, q1), (L1, L2))}<br>{b} minus {c}: {_et(h2)} = {_sum((p2, q2), (L1, L2))}</p>"
            f"<p><b>Step 3: solve.</b> Multiply each line by the other line's coefficient on {L2} and subtract. Then {L2} drops out:<br>"
            f"{L1} = {_brøk((h1, q2), (h2, q1), (p1, q2), (p2, q1))} = {_et(t)}/{_par(n)} = {_p(l1)}.<br>"
            f"The first line then gives {L2} = ({_et(h1)} − {_par(p1)} × {_pe(l1)})/{_par(q1)} = {_p(l2)}.</p>")


def _vektsteg(navn, B, mål, nr=1):
    """Likningene for vektene, innsetting av den siste vekten og løsningen."""
    a, b, c = navn
    (a1, a2), (b1, b2), (c1, c2) = B
    m1, m2 = mål
    wa, wb, wc = _vekter(B, mål)
    p1, q1, h1 = a1 - c1, b1 - c1, m1 - c1
    p2, q2, h2 = a2 - c2, b2 - c2, m2 - c2
    t, n = h1 * q2 - h2 * q1, p1 * q2 - p2 * q1
    v = [W[a], W[b], W[c]]
    return (f"<p><b>Step {nr}: three conditions.</b> Exposure to factor 1, exposure to factor 2 and the sum of the weights:<br>"
            f"{_sum((a1, b1, c1), v)} = {_et(m1)}<br>{_sum((a2, b2, c2), v)} = {_et(m2)}<br>{v[0]} + {v[1]} + {v[2]} = 1</p>"
            f"<p><b>Step {nr + 1}: put {v[2]} = 1 − {v[0]} − {v[1]} into the first two.</b><br>"
            f"{_sum((p1, q1), v)} = {_et(h1)}<br>{_sum((p2, q2), v)} = {_et(h2)}</p>"
            f"<p><b>Step {nr + 2}: solve.</b> Multiply each line by the other line's coefficient on {v[1]} and subtract:<br>"
            f"{v[0]} = {_brøk((h1, q2), (h2, q1), (p1, q2), (p2, q1))} = {_et(t)}/{_par(n)} = {_p(wa)}.<br>"
            f"The first line gives {v[1]} = {_p(wb)} and the last condition gives {v[2]} = {_p(wc)}.</p>")


def _absB(B):
    return [tuple(abs(x) for x in b) for b in B]


def _kanskje(fn):
    """Verdien av en feil regnemåte, eller None når den ikke går opp."""
    try:
        return fn()
    except (Avvis, ZeroDivisionError):
        return None


# ---------------------------------------------------------------------------
# apt-nullbeta · Vektene som tar bort faktorrisikoen
# ---------------------------------------------------------------------------
HVA_NULL = ("<p><b>What this is about.</b> A factor hits every portfolio in proportion to its beta. Hold two portfolios in the right "
            "proportions, one of them short if both betas are positive, and the hits cancel. Both are well diversified, so no "
            "firm-specific risk is left either. The mix is riskless.</p>").replace("positive, and the hits", "positive. Then the hits")


@_fam("apt-nullbeta", ["en", "to", "sikring", "en", "to-eks", "en-neg", "sikring", "to", "en"],
      tittel="Weights that remove the factor risk",
      hjelp=hjelp3(
          "You are looking for a mix that the factors cannot touch. The question asks how much of one portfolio you need in it.",
          "The mix has no factor risk when Σ w<sub>i</sub>β<sub>ij</sub> = 0 for every factor j. The weights sum to 1. One condition per "
          "factor plus the sum gives as many equations as unknown weights. Not on the formula sheet.",
          "<p><b>Step 1: write the conditions.</b> One line per factor with zero on the right-hand side, plus the line where the weights sum "
          "to one.</p>"
          "<p><b>Step 2: get rid of the last weight.</b> Replace it with one minus the others.</p>"
          "<p><b>Step 3: solve and check.</b> Put the weights back. Every exposure must be zero.</p>"
          "<p><b>Watch out:</b> two positive betas only cancel when one position is short. If you work with amounts, it is amount times beta "
          "that must match, not the amounts.</p>"))
def _(r, form):
    if form == "sikring":
        V, ba, bb = r.choice([(30, 12, 8), (20, 9, 6), (12, 15, 9), (40, 7, 14), (18, 10, 12), (25, 16, 10), (50, 6, 15), (24, 11, 8), (16, 5, 8)])
        ba, bb = Fr(ba, 10), Fr(bb, 10)
        svar = V * ba / bb
        hvem = r.choice(["A pension fund", "An insurance company", "A family office", "A university endowment"])
        q = (f"<p>{hvem} holds NOK {_mill(V)} in portfolio A. It wants no factor risk next year, but it cannot sell A. It can sell portfolio "
             f"B short and place the money in the risk-free asset. Both portfolios are well diversified and returns follow a one-factor "
             f"model.</p>" + _tabell("AB", None, [(ba,), (bb,)], en=True) + "<p>How many NOK million of B must be sold short?</p>")
        alt = _alt(r, svar, lambda v: "NOK" + NBSP + _mill(v), [
            (V, "Equal amounts cancel only when the betas are equal. Here some factor risk is left."),
            (V * bb / ba, "The ratio of the betas is upside down. The portfolio with the lower beta needs the larger amount."),
            (V * ba, "This is the exposure of A in NOK million per unit of the factor. The betas of the two portfolios differ, so it is not the amount "
                     "of B."),
            (V * (ba + bb) / bb, "You added the amount in A. The question asks only for the short position in B."),
        ])
        kort = (f"<p><b>NOK {_mill(svar)}.</b> The exposure of A is {V} × {_et(ba)} = {_et(V * ba)} million. Each krone of B carries {_et(bb)}, so sell "
                f"{_et(V * ba)}/{_et(bb)} = {_et(svar, 3)} million.</p>")
        f = Fr(-5, 100)
        full = (HVA_NULL
                + f"<p><b>Step 1: the exposure you have.</b> NOK {_mill(V)} with a beta of {_et(ba)} moves by {V} × {_et(ba)} = {_et(V * ba)} million per "
                  f"unit of the factor.</p>"
                  f"<p><b>Step 2: the exposure you sell.</b> A short position of X million in B moves by −X × {_et(bb)}. Set the sum to zero: X = "
                  f"{_et(V * ba)}/{_et(bb)} = <b>{_et(svar, 3)}</b>.</p>"
                  f"<p><b>Check with a bad year.</b> Let F = −5%. A loses {V} × {_et(ba)} × 5% = {_et(-V * ba * f, 3)} million because of the factor. The short "
                  f"position in B gains {_et(svar, 3)} × {_et(bb)} × 5% = {_et(-svar * bb * f, 3)} million. They cancel.</p>"
                  "<p><b>What is left?</b> The hedged position earns the risk-free rate if both portfolios are correctly priced. You cannot remove the risk "
                  "and keep the premium.</p>"
                  "<p><b>Remember:</b> match amount times beta, not the amounts.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK million", rel=0.002, abs=0.006))
    rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
    if form in ("en", "en-neg"):
        ba, bb = r.choice([(12, -8), (15, -5), (9, -6), (14, -6), (7, -3), (11, -9), (6, -4), (13, -7)] if form == "en-neg" else
                          [(14, 6), (12, 4), (15, 9), (16, 6), (18, 8), (11, 6), (9, 4), (20, 12), (13, 8), (10, 3), (17, 7), (8, 5)])
        ba, bb = Fr(ba, 10), Fr(bb, 10)
        if r.random() < 0.5:
            ba, bb = bb, ba
        lam = Fr(r.choice([30, 40, 50, 60, 70]), 1000)
        E = [rf + ba * lam, rf + bb * lam]
        if min(E) < Fr(-4, 100):
            raise Avvis("for lav avkastning")
        w = [-bb / (ba - bb), ba / (ba - bb)]
        k = r.choice([0, 1])
        n, annen = "AB"[k], "AB"[1 - k]
        pos = form == "en"
        feller = [
            (w[1 - k], f"This is the weight on {annen}. You were asked about {n}."),
            (-w[k], "You lost a minus sign. Two positive betas only cancel when one of the positions is short." if pos else
                    "You added a minus sign. The betas already have opposite signs, so both positions are long."),
            ([bb, ba][k] / (ba + bb) if ba + bb != 0 else None, "You divided by the sum of the betas. The mix you get is still exposed to the factor."),
            (-[bb, ba][k] / [ba, bb][k], f"This is right for a position of 100% in {annen}. The two weights then do not sum to 1."),
            (Fr(1, 2), "An equal mix has the average of the two betas. That is not zero."),
        ]
        q = ("<p>Returns follow a one-factor model. You combine two well-diversified portfolios so that the factor risk disappears.</p>"
             + _data(r, "AB", E, [(ba,), (bb,)], en=True)
             + f"<p>The weights sum to 1. What weight does portfolio {n} get?</p>")
        d = ba - bb
        kort = (f"<p><b>{_p(w[k])}.</b> {_sum((ba, bb), (W['A'], W['B']))} = 0 with {W['B']} = 1 − {W['A']} gives {W['A']} = {_et(-bb)}/{_par(d)} = "
                f"{_p(w[0])} and {W['B']} = {_p(w[1])}.</p>")
        full = (HVA_NULL
                + f"<p><b>Step 1: two conditions.</b><br>{_sum((ba, bb), (W['A'], W['B']))} = 0<br>{W['A']} + {W['B']} = 1</p>"
                  f"<p><b>Step 2: put {W['B']} = 1 − {W['A']} into the first one.</b> {_et(ba)}{W['A']} + {_par(bb)} × (1 − {W['A']}) = 0. Collect the terms: "
                  f"{_sum((d,), (W['A'],))} = {_et(-bb)}.</p>"
                  f"<p><b>Step 3: solve.</b> {W['A']} = {_et(-bb)}/{_par(d)} = {_p(w[0])} and {W['B']} = {_p(w[1])}. The answer is <b>{_p(w[k])}</b>.</p>"
                  f"<p><b>Check.</b> The beta is {_par(w[0])} × {_par(ba)} + {_par(w[1])} × {_par(bb)} = 0. The mix earns {_par(w[0])} × {_p(E[0])} + "
                  f"{_par(w[1])} × {_p(E[1])} = {_p(rf)}. A riskless mix must earn the risk-free rate, so this is also how you find r<sub>f</sub>.</p>"
                  "<p><b>Remember:</b> zero beta and weights that sum to 1. Two conditions, two weights.</p>")
        return sporsmal(q, _alt(r, w[k], _p, feller, avst=0.011, lav=-4, hoy=5), kort, full, tall=tallsvar(**PST))
    B, rf, l1, l2, E = _sett(r, EKS if form == "to-eks" else RENE, rf=rf)
    w0, w1, w2 = (_vekter(B, m) for m in ((0, 0), (1, 0), (0, 1)))
    k = r.choice([0, 1, 2])
    n = "ABC"[k]
    andre = [i for i in range(3) if i != k]
    feil = _kanskje(lambda: _vekter(_absB(B), (0, 0))[k])
    feller = [
        (w1[k], "This mix has a beta of 1 on factor 1. You were asked for a mix without exposure to any factor."),
        (w2[k], "This mix has a beta of 1 on factor 2. You were asked for a mix without exposure to any factor."),
        (w0[andre[0]], f"This is the weight on {'ABC'[andre[0]]}. You were asked about {n}."),
        (w0[andre[1]], f"This is the weight on {'ABC'[andre[1]]}. You were asked about {n}."),
        (feil, "You lost the minus sign on a factor beta in one of the equations."),
    ]
    q = (f"<p>{MODELL2} You combine three well-diversified portfolios so that neither factor affects the mix.</p>"
         + _data(r, "ABC", E, B) + f"<p>The weights sum to 1. What weight does portfolio {n} get?</p>")
    kort = (f"<p><b>{_p(w0[k])}.</b> Both exposures must be zero and the weights sum to 1. The solution is {_p(w0[0])} in A, {_p(w0[1])} in B and "
            f"{_p(w0[2])} in C.</p>")
    full = ("<p><b>What this is about.</b> With two factors you need three portfolios: one condition for each factor and one for the sum of the "
            "weights. What comes out is a portfolio without risk.</p>" + _vektsteg("ABC", B, (0, 0))
            + f"<p><b>Check.</b> The mix earns {_par(w0[0])} × {_p(E[0])} + {_par(w0[1])} × {_p(E[1])} + {_par(w0[2])} × {_p(E[2])} = {_p(rf)}. That is "
              "the risk-free rate if there is no arbitrage.</p>"
              f"<p><b>Remember:</b> zero, zero and one on the right-hand side. The weight on {n} is <b>{_p(w0[k])}</b>.</p>")
    return sporsmal(q, _alt(r, w0[k], _p, feller, fast=0, avst=0.011, lav=-6, hoy=6), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# apt-rf · r_f fra tre porteføljer (to faktorer)
# ---------------------------------------------------------------------------
HVA_RF = ("<p><b>What this is about.</b> Mix the portfolios so that every factor exposure disappears. They are well diversified, so the mix has no "
          "risk at all. A riskless mix must earn r<sub>f</sub>. If it earned more, everybody would borrow and buy it.</p>")


@_fam("apt-rf", ["lik", "tab", "par", "lik", "eks", "par", "tab", "eks", "lik"],
      tittel="Two factors: risk-free rate from three portfolios",
      hjelp=hjelp3(
          "Correctly priced portfolios tell you what a riskless mix of them must earn. The question asks for that return.",
          "Every well-diversified portfolio satisfies E(r<sub>i</sub>) = r<sub>f</sub> + Σ β<sub>ij</sub>λ<sub>j</sub>. The formula sheet calls "
          "r<sub>f</sub> λ<sub>0</sub>. The same number is the expected return of a mix with weights that sum to 1 and a beta of zero on every "
          "factor.",
          "<p><b>Step 1: write one pricing equation per portfolio.</b> The unknowns are the risk-free rate and the premiums.</p>"
          "<p><b>Step 2: subtract.</b> Take one equation away from the others. The risk-free rate drops out.</p>"
          "<p><b>Step 3: solve for the premiums</b> and put them back into one equation.</p>"
          "<p><b>Shortcut:</b> if two portfolios load on the same single factor with opposite signs, they are enough.</p>"
          "<p><b>Watch out:</b> keep the minus signs. A rate far outside the normal range means that you lost one.</p>"))
def _(r, form):
    if form == "par":
        rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
        l1, l2, l3 = (Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6], 3))
        a, b = r.choice([(12, 8), (10, 10), (15, 5), (12, 12), (9, 6), (14, 6), (8, 8), (6, 14)])
        rad = [(Fr(a, 10), Fr(0), Fr(0)), (Fr(-b, 10), Fr(0), Fr(0)),
               (Fr(r.choice([5, 8, 11]), 10), Fr(r.choice([6, 12, 15]), 10), Fr(0)),
               (Fr(r.choice([4, 9, 13]), 10), Fr(r.choice([5, 7, 10]), 10), Fr(r.choice([6, 8, 14]), 10))]
        r.shuffle(rad)
        E = [rf + x * l1 + y * l2 + z * l3 for x, y, z in rad]
        if max(E) > Fr(22, 100) or min(E) < Fr(-6, 100) or rf in (l1, l2, l3):
            raise Avvis("urimelige tall")
        i = next(k for k in range(4) if rad[k][0] > 0 and rad[k][1] == 0)
        j = next(k for k in range(4) if rad[k][0] < 0)
        a, b = rad[i][0], -rad[j][0]
        wi, wj = b / (a + b), a / (a + b)
        ni, nj = "ABCD"[i], "ABCD"[j]
        feller = [
            (l1, "This is the premium on factor 1. The question asks what a portfolio without any exposure earns."),
            ((E[i] + E[j]) / 2 if a != b else None, f"An equal mix of {ni} and {nj} still has some exposure to factor 1."),
            (E[i] - l1 if a != 1 else None, f"You subtracted the premium once from {ni}. Its beta is not 1."),
            (sum(E) / 4, "This is the average of all four. It still has exposure to all three factors."),
            (wj * E[i] + wi * E[j] if a != b else None, f"The weights on {ni} and {nj} are swapped. The mix still has exposure to factor 1."),
            (E[i] + E[j], f"You added the two returns. The weights must sum to 1, not to 2."),
        ]
        q = ("<p>Returns follow a three-factor model. Four well-diversified portfolios are correctly priced.</p>" + _tabell("ABCD", E, rad)
             + "<p>What must the risk-free rate be if there is no arbitrage?</p>")
        mix = f"{_par(wi)} × {_p(E[i])} + {_par(wj)} × {'(' + _p(E[j]) + ')' if E[j] < 0 else _p(E[j])}"
        kort = (f"<p><b>{_p(rf)}.</b> Only {ni} and {nj} are needed. {_p(wi)} in {ni} and {_p(wj)} in {nj} has a beta of zero on all three factors. It earns "
                f"{mix} = {_p(rf)}.</p>")
        full = (HVA_RF
                + f"<p><b>Step 1: look for a short way.</b> Four portfolios and four unknowns (r<sub>f</sub> and three premiums) could give a large system. But "
                  f"{ni} and {nj} load on factor 1 only, with opposite signs. Together they can cancel.</p>"
                  f"<p><b>Step 2: the weights.</b> {_et(a)}w − {_et(b)}(1 − w) = 0 gives w = {_et(b)}/({_et(a)} + {_et(b)}) = {_p(wi)} in {ni} and {_p(wj)} in "
                  f"{nj}.</p>"
                  f"<p><b>Step 3: what the mix earns.</b> {mix} = <b>{_p(rf)}</b>.</p>"
                  f"<p><b>Check.</b> The premium on factor 1 is then ({_pe(E[i])} − {_pe(rf)})/{_et(a)} = {_p(l1)}. For {nj}: {_p(rf)} − {_et(b)} × {_p(l1)} = "
                  f"{_p(E[j])}, as in the table.</p>"
                  "<p><b>Remember:</b> look for a pair that cancels before you set up a large system. The exam builds its three-factor problems this way.</p>")
        return sporsmal(q, _alt(r, rf, _p, feller, fast=0, avst=0.0011, lav=-0.06, hoy=0.3), kort, full, tall=tallsvar(**PST))
    B, rf, l1, l2, E = _sett(r, EKS if form == "eks" else RENE)
    if rf in (l1, l2) or rf in E:
        raise Avvis("r_f står allerede i oppgaven")
    w0 = _vekter(B, (0, 0))
    (a1, a2), (b1, b2), (c1, c2) = B
    feller = [
        (l1, "This is the premium on factor 1. The question asks what a portfolio without any exposure earns."),
        (rf + l1, "This is the return on a mix with a beta of 1 on factor 1. Both exposures must be zero."),
        (rf + l2, "This is the return on a mix with a beta of 1 on factor 2. Both exposures must be zero."),
        (sum(E) / 3, "This is the average of the three returns. An equal mix still has exposure to both factors."),
        (_kanskje(lambda: (a1 * E[1] - b1 * E[0]) / (a1 - b1)), "You mixed A and B so that factor 1 cancels. The mix still has exposure to factor 2."),
        (_kanskje(lambda: _snitt(_vekter(_absB(B), (0, 0)), E)), "You lost the minus sign on a factor beta in one of the equations."),
        (rf / w0[2] if w0[2] not in (0, 1) else None, "You set the weight on C to 1 and did not scale the weights afterwards. They must sum to 1."),
    ]
    q = (f"<p>{MODELL2} Three well-diversified portfolios are correctly priced.</p>" + _data(r, "ABC", E, B, form="tab" if form == "tab" else "lik")
         + "<p>There is also a risk-free asset. What must r<sub>f</sub> be if there is no arbitrage?</p>")
    a, b, c = B[0]  + (E[0],)
    kort = (f"<p><b>{_p(rf)}.</b> The three pricing equations E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub> give "
            f"λ<sub>1</sub> = {_p(l1)}, λ<sub>2</sub> = {_p(l2)} and r<sub>f</sub> = {_p(rf)}.</p>")
    full = (HVA_RF
            + "<p>You can solve for the weights of that mix or go straight to the pricing equations. The second way is faster. It also gives you both "
              "premiums.</p>" + _prissteg("ABC", E, B, l1, l2)
            + f"<p><b>Step 4: put them back.</b> From A: r<sub>f</sub> = {_pe(c)} − {_par(a)} × {_pe(l1)} − {_par(b)} × {_pe(l2)} = <b>{_p(rf)}</b>.</p>"
              f"<p><b>Check with the riskless mix.</b> {_p(w0[0])} in A, {_p(w0[1])} in B and {_p(w0[2])} in C has no exposure to either factor. It earns "
              f"{_par(w0[0])} × {_p(E[0])} + {_par(w0[1])} × {_p(E[1])} + {_par(w0[2])} × {_p(E[2])} = {_p(rf)}.</p>"
              "<p><b>Remember:</b> no exposure, no risk, so the return must be r<sub>f</sub>. The exam accepts both ways.</p>")
    return sporsmal(q, _alt(r, rf, _p, feller, fast=0, avst=0.0011, lav=-0.06, hoy=0.3), kort, full, tall=tallsvar(**PST))


# Beta i tideler for to porteføljer som sammen med risikofritt gir rene faktorporteføljer med korte desimaler.
PAR = [
    ((14, 12), (16, 8)), ((9, -2), (5, 10)), ((5, -5), (8, 2)), ((15, 10), (4, -4)), ((5, 5), (10, 2)), ((16, 12), (10, -5)),
    ((6, 8), (20, 10)), ((2, 12), (18, 8)), ((11, -3), (2, 4)), ((5, 12), (20, 8)), ((10, 4), (5, -3)), ((18, 2), (14, 6)),
    ((8, 12), (4, 16)), ((8, 4), (5, 15)), ((5, 14), (10, 8)), ((20, 16), (15, 2)), ((15, 5), (8, 16)), ((6, 16), (4, -6)),
    ((5, 9), (20, -4)), ((11, 16), (9, 4)), ((4, 14), (6, -4)), ((8, 8), (10, 5)), ((20, 15), (12, 4)), ((16, 14), (12, -2)),
    ((15, 14), (10, -4)), ((14, 8), (16, 2)), ((6, -2), (8, 14)), ((8, 10), (14, 5)), ((4, 9), (20, -5)), ((20, 4), (15, 8)),
    ((16, -2), (4, 12)), ((10, 16), (5, -2)), ((14, -6), (4, 4)), ((11, 3), (15, -5)), ((18, 4), (11, 8)),
]


def _parsett(r, lav=5, hoy=180):
    """To porteføljer og en kjent r_f: beta, r_f, premier og forventet avkastning som brøker."""
    B = [tuple(Fr(x, 10) for x in p) for p in r.choice(PAR)]
    r.shuffle(B)
    rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
    l1, l2 = (Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], 2))
    E = [rf + b1 * l1 + b2 * l2 for b1, b2 in B]
    if not all(Fr(lav, 1000) <= e <= Fr(hoy, 1000) for e in E) or E[0] == E[1] or rf in E:
        raise Avvis("urimelig forventet avkastning")
    return B, rf, l1, l2, E


def _prisledd(rf, b, lam):
    """«4% + 1.5 × 5% − 0.2 × 8%»: prislikningen med tall."""
    return _p(rf) + "".join(f" {'−' if x < 0 else '+'} {_et(abs(x))} × {_p(l)}" for x, l in zip(b, lam) if x != 0)


def _kontroll(B, w, mål, navn="ABC"):
    """Eksponeringene satt inn med tall: «Factor 1: 1.4 × 0.2 + … = 1»."""
    return "<br>".join(f"Factor {j + 1}: " + " + ".join(f"{_par(x)} × {_par(b[j])}" for x, b in zip(w, B)) + f" = {_et(mål[j])}" for j in (0, 1))


# ---------------------------------------------------------------------------
# apt-rene · Vektene i en ren faktorportefølje
# ---------------------------------------------------------------------------
HVA_REN = ("<p><b>What this is about.</b> A pure factor portfolio moves one for one with one factor and ignores the other. What it earns above "
           "r<sub>f</sub> is therefore the pay for that one risk. You build it by choosing weights that hit several targets at once.</p>")


@_fam("apt-rene", ["tre", "par-rf", "tre-navn", "eks", "par-w", "tre", "eks-navn", "par-rf", "tre-navn", "tre"],
      tittel="Two factors: weights in a pure factor portfolio",
      hjelp=hjelp3(
          "A pure factor portfolio has exposure to one factor only. The question asks how much of one asset you need to build it.",
          "The pure factor portfolio for factor 1 has β<sub>P1</sub> = 1 and β<sub>P2</sub> = 0. For factor 2 it is the other way round. The "
          "weights sum to 1. Each β<sub>Pj</sub> is Σ w<sub>i</sub>β<sub>ij</sub>. The risk-free asset has a beta of zero on both factors.",
          "<p><b>Step 1: write the conditions.</b> One line per factor with the target on the right-hand side, plus the line where the weights "
          "sum to one.</p>"
          "<p><b>Step 2: remove one unknown.</b> Write the last weight as one minus the others. With a risk-free asset you skip this step, since it "
          "adds no beta.</p>"
          "<p><b>Step 3: solve and check.</b> Put the weights back into both factor lines.</p>"
          "<p><b>Watch out:</b> the expected returns play no role for the weights. You need them later, when you find the premium.</p>"))
def _(r, form):
    j = r.choice([0, 1])
    mål = (Fr(1), Fr(0)) if j == 0 else (Fr(0), Fr(1))
    anti = (mål[1], mål[0])
    slag = form.split("-")[0]
    if slag == "par":
        B, rf, l1, l2, E = _parsett(r)
        (a1, a2), (b1, b2) = B
        wa, wb = _to(a1, b1, mål[0], a2, b2, mål[1])
        va, vb = _to(a1, b1, anti[0], a2, b2, anti[1])
        w, v = [wa, wb, 1 - wa - wb], [va, vb, 1 - va - vb]
        k = 2 if form == "par-rf" else r.choice([0, 1])
        n = ["portfolio A", "portfolio B", "the risk-free asset"][k]
        if k == 2:
            feller = [
                (wa + wb, "This is the sum of the weights in A and B. The risk-free asset gets what is missing up to 1."),
                (v[2], f"This is right for the pure factor portfolio of factor {2 - j}."),
                (-w[2], "The sign is reversed. A positive weight means that you lend and a negative weight means that you borrow."),
                (w[0], "This is the weight on A."), (w[1], "This is the weight on B."),
            ]
        else:
            feil = _kanskje(lambda: _to(abs(a1), abs(b1), mål[0], abs(a2), abs(b2), mål[1])[k])
            feller = [
                (w[k] / (wa + wb) if wa + wb not in (0, 1) else None, "You scaled the weights so that A and B alone sum to 1. That moves the exposure away "
                                                                      "from the target. The risk-free asset takes the rest."),
                (w[1 - k], f"This is the weight on {'AB'[1 - k]}. You were asked about {'AB'[k]}."),
                (v[k], f"This is right for the pure factor portfolio of factor {2 - j}."),
                (feil, "You lost the minus sign on a factor beta in one of the equations."),
                (1 / B[k][j], f"This gives a beta of 1 with {'AB'[k]} alone. The other factor is then not at zero."),
            ]
        q = (f"<p>{MODELL2} A and B are well diversified. There is also a risk-free asset.</p>"
             + (_tabell("AB", None, B) if r.random() < 0.5 else _data(r, "AB", E, B))
             + f"<p>You build the pure factor portfolio for factor {j + 1} from A, B and the risk-free asset. What weight does {n} get?</p>")
        kort = (f"<p><b>{_p(w[k])}.</b> A and B must give a beta of 1 on factor {j + 1} and 0 on factor {2 - j}: {_p(wa)} in A and {_p(wb)} in B. "
                f"The risk-free asset takes the rest, {_p(w[2])}.</p>")
        full = (HVA_REN
                + f"<p><b>Step 1: two conditions.</b> The risk-free asset has no factor beta, so only A and B count:<br>{_sum((a1, b1), (W['A'], W['B']))} = "
                  f"{_et(mål[0])}<br>{_sum((a2, b2), (W['A'], W['B']))} = {_et(mål[1])}</p>"
                  f"<p><b>Step 2: solve.</b> Multiply each line by the other line's coefficient on {W['B']} and subtract:<br>"
                  f"{W['A']} = {_brøk((mål[0], b2), (mål[1], b1), (a1, b2), (a2, b1))} = {_et(mål[0] * b2 - mål[1] * b1)}/{_par(a1 * b2 - a2 * b1)} = "
                  f"{_p(wa)}.<br>The first line then gives {W['B']} = {_p(wb)}.</p>"
                  f"<p><b>Step 3: the rest is risk-free.</b> 1 − {_par(wa)} − {_par(wb)} = {_et(w[2])}, that is {_p(w[2])}. "
                + ("You lend this part." if w[2] > 0 else "You borrow this part.") + f" The answer is <b>{_p(w[k])}</b>.</p>"
                + f"<p><b>Check.</b><br>{_kontroll(B, w[:2], mål)}</p>"
                  "<p><b>Remember:</b> with a risk-free asset, solve for the two betas first. The risk-free weight closes the sum.</p>")
        return sporsmal(q, _alt(r, w[k], _p, feller, avst=0.011, lav=-3.5, hoy=4), kort, full, tall=tallsvar(**PST))
    B, rf, l1, l2, E = _sett(r, EKS if slag == "eks" else RENE)
    w, v, w0 = _vekter(B, mål), _vekter(B, anti), _vekter(B, (0, 0))
    k = r.choice([0, 1, 2])
    n = "ABC"[k]
    andre = [i for i in range(3) if i != k]
    feller = [
        (v[k], f"This mix has a beta of 1 on factor {2 - j} and 0 on factor {j + 1}. The targets are swapped."),
        (w0[k], "This mix has no exposure at all. It earns the risk-free rate and is not a factor portfolio."),
        (w[andre[0]], f"This is the weight on {'ABC'[andre[0]]}. You were asked about {n}."),
        (w[andre[1]], f"This is the weight on {'ABC'[andre[1]]}. You were asked about {n}."),
        (_kanskje(lambda: _vekter(_absB(B), mål)[k]), "You lost the minus sign on a factor beta in one of the equations."),
    ]
    spm = (f"<p>Build the pure factor portfolio for factor {j + 1} from A, B and C. What weight does {n} get?</p>" if "navn" in form else
           f"<p>You combine A, B and C into a portfolio with β<sub>1</sub> = {_et(mål[0])} and β<sub>2</sub> = {_et(mål[1])}. What weight does {n} "
           "get?</p>")
    q = f"<p>{MODELL2} A, B and C are well diversified.</p>" + (_tabell("ABC", None, B) if r.random() < 0.3 else _data(r, "ABC", E, B)) + spm
    kort = (f"<p><b>{_p(w[k])}.</b> The beta on factor {j + 1} must be 1, the beta on factor {2 - j} must be 0 and the weights sum to 1. The solution "
            f"is {_p(w[0])} in A, {_p(w[1])} in B and {_p(w[2])} in C.</p>")
    full = (HVA_REN + _vektsteg("ABC", B, mål)
            + f"<p><b>Check.</b><br>{_kontroll(B, w, mål)}</p>"
              f"<p>The weight on {n} is <b>{_p(w[k])}</b>. " + ("A minus sign means that you sell it short.</p>" if w[k] < 0 else "It is a long position.</p>")
            + "<p><b>Remember:</b> three portfolios give three conditions: two betas and the sum. On the exam the equations and the final weights "
              "are enough.</p>")
    return sporsmal(q, _alt(r, w[k], _p, feller, fast=0, avst=0.011, lav=-6, hoy=6), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# apt-premie · Faktorpremiene
# ---------------------------------------------------------------------------
HVA_PREMIE = ("<p><b>What this is about.</b> A factor premium is the extra expected return for one unit of exposure to that factor. It is the "
              "price tag on the risk. Every well-diversified portfolio carries the same tags, so you can read them from portfolios that are "
              "correctly priced.</p>")


@_fam("apt-premie", ["kjent", "vekter", "ukjent", "tre2", "kjent", "ukjent", "vekter", "tre3", "ukjent"],
      tittel="Factor premiums",
      hjelp=hjelp3(
          "The question asks what one unit of exposure to a factor pays. You read it from portfolios that are correctly priced.",
          "λ<sub>j</sub> = E(pure factor portfolio j) − r<sub>f</sub>. The same number solves the pricing equations E(r<sub>i</sub>) = "
          "r<sub>f</sub> + Σ β<sub>ij</sub>λ<sub>j</sub>. The first form is not on the formula sheet.",
          "<p><b>If you know the pure factor portfolio:</b> find its expected return and subtract the risk-free rate.</p>"
          "<p><b>If you only know some portfolios:</b> write one pricing equation each. Subtract the risk-free rate, or one of the equations if "
          "the rate is unknown. Then solve for the premiums.</p>"
          "<p><b>If one portfolio loads on a single factor:</b> start there. Use its premium in the next equation.</p>"
          "<p><b>Watch out:</b> an expected return is not a premium. The risk-free part is pay for waiting and must be taken out.</p>"))
def _(r, form):
    j = r.choice([0, 1])
    LJ = [L1, L2][j]
    husk = "<p><b>Remember:</b> premium = expected return − r<sub>f</sub>, for one unit of beta on one factor and none on the others.</p>"
    if form == "kjent":
        B, rf, l1, l2, E = _parsett(r)
        (a1, a2), (b1, b2) = B
        lam = (l1, l2)
        svar = lam[j]
        X = [e - rf for e in E]
        feller = [
            (_kanskje(lambda: _to(a1, a2, E[0], b1, b2, E[1])[j]), "You put the whole expected returns into the equations. Only the part above the "
                                                                   "risk-free rate is pay for factor risk."),
            (lam[1 - j], f"This is the premium on factor {2 - j}."),
            (rf + svar, "This is the expected return on the pure factor portfolio. Subtract the risk-free rate."),
            (X[0] / B[0][j], f"You explained the whole risk premium of A with factor {j + 1}. A also has exposure to the other factor."),
            (_kanskje(lambda: _to(abs(a1), abs(a2), X[0], abs(b1), abs(b2), X[1])[j]), "You lost the minus sign on a factor beta."),
            (sum(X) / 2, "This is the average risk premium of the two portfolios. Their exposures are not one unit of a single factor."),
        ]
        q = (f"<p>{MODELL2} Two well-diversified portfolios are correctly priced and the risk-free rate is {_p(rf)}.</p>" + _data(r, "AB", E, B)
             + f"<p>What is the risk premium on factor {j + 1}?</p>")
        kort = (f"<p><b>{_p(svar)}.</b> Subtract r<sub>f</sub>: {_pe(X[0])} = {_sum((a1, a2), (L1, L2))} and {_pe(X[1])} = {_sum((b1, b2), (L1, L2))}. "
                f"The solution is λ<sub>1</sub> = {_p(l1)} and λ<sub>2</sub> = {_p(l2)}.</p>")
        h1, h2 = X[0] * 100, X[1] * 100
        full = (HVA_PREMIE
                + f"<p><b>Step 1: take out the risk-free rate.</b> What is left is pay for factor risk, in percent:<br>"
                  f"A: {_pe(E[0])} − {_pe(rf)} = {_et(h1)} = {_sum((a1, a2), (L1, L2))}<br>B: {_pe(E[1])} − {_pe(rf)} = {_et(h2)} = {_sum((b1, b2), (L1, L2))}</p>"
                  f"<p><b>Step 2: solve.</b> Multiply each line by the other line's coefficient on {L2} and subtract. Then {L2} drops out:<br>"
                  f"{L1} = {_brøk((h1, b2), (h2, a2), (a1, b2), (b1, a2))} = {_et(h1 * b2 - h2 * a2)}/{_par(a1 * b2 - b1 * a2)} = {_p(l1)}.<br>"
                  f"The first line then gives {L2} = ({_et(h1)} − {_par(a1)} × {_pe(l1)})/{_par(a2)} = {_p(l2)}.</p>"
                  f"<p><b>Check with B.</b> {_prisledd(rf, B[1], lam)} = {_p(E[1])}, as given. The answer is <b>{_p(svar)}</b>.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.06, hoy=0.25), kort, full, tall=tallsvar(**PST))
    if form[:3] == "tre":
        rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
        lam = [Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], 3)]
        a = (Fr(r.choice([5, 8, 14, 15, -5, -8]), 10), Fr(0), Fr(0))
        b = (Fr(r.choice([4, 6, 9, 11, -4]), 10), Fr(r.choice([5, 7, 13, 15, -5]), 10), Fr(0))
        c = (Fr(r.choice([3, 7, 9, 12]), 10), Fr(r.choice([4, 6, 11, -3]), 10), Fr(r.choice([5, 8, 14, 16]), 10))
        rad = [a, b, c]
        E = [rf + _snitt(x, lam) for x in rad]
        if max(E) > Fr(20, 100) or min(E) < Fr(-3, 100) or rf in lam or rf in E or len(set(E)) < 3:
            raise Avvis("urimelige tall")
        k = int(form[3]) - 1
        svar = lam[k]
        rest = E[k] - rf - sum(rad[k][i] * lam[i] for i in range(k))
        n = "ABC"[k]
        feller = [
            (rest, f"This is what factor {k + 1} pays {n} in total. Its beta is not 1, so divide by the beta."),
            ((E[k] - rf) / rad[k][k], f"You gave factor {k + 1} the credit for the whole risk premium of {n}. The other factors pay part of it."),
            (rf + svar, "This is the expected return on the pure factor portfolio. Subtract the risk-free rate."),
            ((rest + rf) / rad[k][k], "You forgot to subtract the risk-free rate."),
            (lam[0], "This is the premium on factor 1."), (lam[3 - k], f"This is the premium on factor {4 - k}."),
        ]
        q = (f"<p>Returns follow a three-factor model. Three well-diversified portfolios are correctly priced and the risk-free rate is {_p(rf)}.</p>"
             + _tabell("ABC", E, rad) + f"<p>What is the risk premium on factor {k + 1}?</p>")
        LL = (L1, L2, L3)
        steg = []
        for i in range(k + 1):
            tid = "".join(f" − {_par(rad[i][m])} × {_pe(lam[m])}" for m in range(i))
            steg.append(f"<p><b>Step {i + 1}: {'ABC'[i]} gives factor {i + 1}.</b> {_pe(E[i])} = {_pe(rf)}{''.join(_ledd(rad[i][m], LL[m]) for m in range(i + 1))}, so "
                        f"{LL[i]} = ({_pe(E[i])} − {_pe(rf)}{tid})/{_par(rad[i][i])} = " + (f"<b>{_p(lam[i])}</b>" if i == k else _p(lam[i])) + ".</p>")
        kort = (f"<p><b>{_p(svar)}.</b> Take one factor at a time. A gives λ<sub>1</sub> = {_p(lam[0])}. B then gives λ<sub>2</sub> = {_p(lam[1])}."
                + (f" C gives λ<sub>3</sub> = {_p(lam[2])}." if k == 2 else "") + "</p>")
        full = (HVA_PREMIE + "<p>The table is built like a staircase. A loads on one factor, B on two and C on three. Start at the bottom step and use "
                             "each answer in the next line.</p>" + "".join(steg)
                + f"<p><b>Check.</b> Price {n} with the premiums: {_prisledd(rf, rad[k], lam)} = {_p(E[k])}, as in the table.</p>"
                + ("<p>You did not need C here. It is there for factor 3.</p>" if k == 1 else "")
                + "<p><b>Remember:</b> start with the portfolio that has only one exposure. You never need a large system.</p>")
        return sporsmal(q, _alt(r, svar, _p, feller, fast=0, avst=0.0011, lav=-0.06, hoy=0.25), kort, full, tall=tallsvar(**PST))
    B, rf, l1, l2, E = _sett(r, RENE)
    lam = (l1, l2)
    svar = lam[j]
    if rf in lam or rf in E:
        raise Avvis("r_f lik en premie")
    mål = ((1, 0), (0, 1))[j]
    w, v = _vekter(B, mål), _vekter(B, mål[::-1])
    if form == "vekter":
        if any(abs(x) > 3 for x in w):
            raise Avvis("ekstreme vekter")
        feller = [
            (rf + svar, "This is the expected return on the mix. Part of it is the risk-free rate, which is not pay for risk."),
            (_snitt([abs(x) for x in w], E) - rf, "You counted a short position with a plus sign."),
            (sum(E) / 3 - rf, "You used equal weights. The mix is then not a pure factor portfolio."),
            (lam[1 - j], f"This is the premium on factor {2 - j}."),
            (rf + svar + rf, "You added the risk-free rate. The premium is what the portfolio earns above it."),
        ]
        q = (f"<p>{MODELL2} The risk-free rate is {_p(rf)} and A, B and C are correctly priced.</p>" + _data(r, "ABC", E, B)
             + f"<p>A portfolio with {_p(w[0])} in A, {_p(w[1])} in B and {_p(w[2])} in C has a beta of 1 on factor {j + 1} and 0 on factor {2 - j}. What is "
               f"the risk premium on factor {j + 1}?</p>")
        mix = " + ".join(f"{_par(x)} × {_p(e)}" for x, e in zip(w, E))
        kort = (f"<p><b>{_p(svar)}.</b> The mix is the pure factor portfolio for factor {j + 1}. It earns {mix} = {_p(rf + svar)}. Subtract r<sub>f</sub>: "
                f"{_pe(rf + svar)} − {_pe(rf)} = {_p(svar)}.</p>")
        full = (HVA_PREMIE
                + f"<p><b>Step 1: see what the mix is.</b> A beta of 1 on factor {j + 1} and 0 on factor {2 - j} makes it the pure factor portfolio for factor "
                  f"{j + 1}. You can check it:<br>{_kontroll(B, w, mål)}</p>"
                  f"<p><b>Step 2: its expected return.</b> {mix} = {_p(rf + svar)}.</p>"
                  f"<p><b>Step 3: take out the risk-free rate.</b> {_p(rf + svar)} − {_p(rf)} = <b>{_p(svar)}</b>.</p>"
                  "<p><b>Why subtract?</b> You can earn r<sub>f</sub> without any risk. Only what comes on top is pay for the factor.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.06, hoy=0.3), kort, full, tall=tallsvar(**PST))
    (a1, a2), (b1, b2), _c = B
    feller = [
        (rf + svar, "This is the expected return on the pure factor portfolio. Subtract the risk-free rate."),
        (lam[1 - j], f"This is the premium on factor {2 - j}."),
        (rf, "This is the risk-free rate, the return with no exposure at all."),
        (_kanskje(lambda: _to(a1, a2, E[0], b1, b2, E[1])[j]), "You used only A and B and set the risk-free rate to zero. Its value is one of the "
                                                               "unknowns."),
        (_kanskje(lambda: _snitt(_vekter(_absB(B), mål), E) - _snitt(_vekter(_absB(B), (0, 0)), E)), "You lost the minus sign on a factor beta in one of "
                                                                                                     "the equations."),
    ]
    q = (f"<p>{MODELL2} Three well-diversified portfolios are correctly priced.</p>" + _data(r, "ABC", E, B)
         + f"<p>There is also a risk-free asset, but you do not know its rate. What is the risk premium on factor {j + 1}?</p>")
    kort = (f"<p><b>{_p(svar)}.</b> The three pricing equations E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub> give "
            f"λ<sub>1</sub> = {_p(l1)}, λ<sub>2</sub> = {_p(l2)} and r<sub>f</sub> = {_p(rf)}.</p>")
    mix = " + ".join(f"{_par(x)} × {_p(e)}" for x, e in zip(w, E))
    full = (HVA_PREMIE + _prissteg("ABC", E, B, l1, l2)
            + f"<p>The premium on factor {j + 1} is <b>{_p(svar)}</b>. From A you also get r<sub>f</sub> = {_pe(E[0])} − {_par(a1)} × {_pe(l1)} − {_par(a2)} × {_pe(l2)} = "
              f"{_p(rf)}.</p>"
              f"<p><b>Check with the pure factor portfolio.</b> {_p(w[0])} in A, {_p(w[1])} in B and {_p(w[2])} in C has a beta of 1 on factor {j + 1} and 0 on factor "
              f"{2 - j}. It earns {mix} = {_p(rf + svar)}. Minus {_p(rf)} this is {_p(svar)}.</p>" + husk)
    return sporsmal(q, _alt(r, svar, _p, feller, fast=0, avst=0.0011, lav=-0.06, hoy=0.25), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# apt-forventet · Forventet avkastning på en veldiversifisert portefølje
# ---------------------------------------------------------------------------
HVA_FAIR = ("<p><b>What this is about.</b> Two well-diversified portfolios with the same factor exposures move in step. They must therefore earn the "
            "same. So you can price a new portfolio with the tags the others already carry: the risk-free rate, plus beta times premium for each "
            "factor.</p>")


@_fam("apt-forventet", ["pfp", "lam", "tre", "omvendt", "pfp-neg", "blanding", "lam-neg", "omvendt", "tre", "blanding"],
      tittel="Expected return on a well-diversified portfolio",
      hjelp=hjelp3(
          "The APT fixes the expected return of a well-diversified portfolio once you know its exposures. The question uses that link.",
          "E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i1</sub>λ<sub>1</sub> + β<sub>i2</sub>λ<sub>2</sub>, one term per factor. The formula sheet writes "
          "r<sub>f</sub> as λ<sub>0</sub>. The premium λ<sub>j</sub> is the expected return of the pure factor portfolio minus r<sub>f</sub>.",
          "<p><b>Step 1: get the premiums.</b> If the question gives returns on pure factor portfolios, subtract the risk-free rate from each.</p>"
          "<p><b>Step 2: multiply each premium by the beta</b> on the same factor.</p>"
          "<p><b>Step 3: add the risk-free rate.</b></p>"
          "<p><b>If the beta is unknown:</b> put in what you know and solve the same equation for it.</p>"
          "<p><b>If you only see other portfolios:</b> look for a mix of them with the same exposures. It has the same expected return.</p>"
          "<p><b>Watch out:</b> a negative beta lowers the required return.</p>"))
def _(r, form):
    rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
    navn = r.choice(["X", "Y", "Z"])
    husk = "<p><b>Remember:</b> r<sub>f</sub> once, then beta times premium for each factor. Premiums, not returns.</p>"
    if form == "blanding":
        B = [tuple(Fr(x, 10) for x in p) for p in r.sample([(14, 4), (6, 12), (2, 8), (18, -2), (10, 14), (4, -4), (12, 2), (8, 16), (16, 6)], 2)]
        w = Fr(r.choice([20, 25, 30, 40, 60, 70, 75, 80]), 100)
        z = [w * B[0][m] + (1 - w) * B[1][m] for m in (0, 1)]
        l1, l2 = (Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], 2))
        E = [rf + b[0] * l1 + b[1] * l2 for b in B]
        svar = w * E[0] + (1 - w) * E[1]
        if (B[0][0] == B[1][0] or B[0][1] == B[1][1] or any((x * 100).denominator != 1 for x in z) or not all(Fr(1, 100) <= e <= Fr(16, 100) for e in E)
                or abs(E[0] - E[1]) < Fr(3, 100) or (svar * 10000).denominator != 1):
            raise Avvis("dårlig blanding")
        feller = [
            ((1 - w) * E[0] + w * E[1], f"The two weights are swapped. {navn} is closer to the other portfolio."),
            ((E[0] + E[1]) / 2, "This is the plain average. An equal mix does not have the exposures you need."),
            (E[0] * z[0] / B[0][0] if B[0][0] else None, "You scaled the return on P with the beta on factor 1. That ignores the risk-free rate and factor 2."),
            (E[1] * z[1] / B[1][1] if B[1][1] > 0 else None, "You scaled the return on Q with the beta on factor 2. That ignores the risk-free rate and "
                                                             "factor 1."),
            (E[0] + E[1], "You added the two returns. The weights must sum to 1."),
        ]
        q = (f"<p>{MODELL2} P, Q and {navn} are well diversified. P and Q are correctly priced.</p>"
             + _tabell("PQ" + navn, None, [B[0], B[1], tuple(z)]) + f"<p>P has an expected return of {_p(E[0])} and Q of {_p(E[1])}. You know neither the "
             f"risk-free rate nor the premiums. What must the expected return on {navn} be if there is no arbitrage?</p>")
        kort = (f"<p><b>{_p(svar)}.</b> {_p(w)} in P and {_p(1 - w)} in Q has the same betas as {navn}: {_et(z[0])} and {_et(z[1])}. It earns {_et(w)} × "
                f"{_p(E[0])} + {_et(1 - w)} × {_p(E[1])} = {_p(svar)}. {navn} must earn the same.</p>")
        full = (HVA_FAIR
                + f"<p>You cannot find three unknowns (r<sub>f</sub> and two premiums) from two portfolios. You do not need them. It is enough that a mix of P "
                  f"and Q copies {navn}.</p>"
                  f"<p><b>Step 1: match factor 1.</b> {_et(B[0][0])}w + {_par(B[1][0])}(1 − w) = {_et(z[0])} gives w = ({_et(z[0])} − {_par(B[1][0])})/({_et(B[0][0])} − "
                  f"{_par(B[1][0])}) = {_p(w)} in P.</p>"
                  f"<p><b>Step 2: check factor 2.</b> {_et(w)} × {_par(B[0][1])} + {_et(1 - w)} × {_par(B[1][1])} = {_et(z[1])}. It matches, so the mix is a copy of "
                  f"{navn}.</p>"
                  f"<p><b>Step 3: price the copy.</b> {_et(w)} × {_p(E[0])} + {_et(1 - w)} × {_p(E[1])} = <b>{_p(svar)}</b>.</p>"
                  "<p><b>Why must they be equal?</b> If they differ, buy the one with the higher expected return and sell the other. The exposures cancel and "
                  "you keep the gap.</p>"
                  "<p><b>Remember:</b> when the numbers are too few, look for a mix with the same betas.</p>")
        return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.03, hoy=0.3), kort, full, tall=tallsvar(**PST))
    if form == "tre":
        lam = [Fr(x, 100) for x in r.sample([1, 2, 3, 4, 5, 6, 7], 3)]
        b = [Fr(r.choice([6, 9, 11, 12, 14]), 10), Fr(r.choice([5, 8, 13, 15]), 10), Fr(r.choice([-2, -3, -4, -5, -6]), 10)]
        r.shuffle(b)
    else:
        lam = [Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], 2)]
        b = [Fr(r.choice([5, 7, 8, 9, 11, 12, 13, 14, 15, 16]), 10), Fr(r.choice([3, 4, 6, 8, 9, 12, 15]), 10)]
        if form in ("pfp-neg", "lam-neg") or (form == "omvendt" and r.random() < 0.5):
            b[1] = -Fr(r.choice([2, 3, 4, 5, 6, 8]), 10)
        if form != "omvendt":
            r.shuffle(b)
    E = rf + _snitt(b, lam)
    if not Fr(1, 100) <= E <= Fr(20, 100) or rf in lam or E in lam or len(set(b)) < len(b) or sum(b) == 1:
        raise Avvis("urimelige tall")
    F_ = [rf + x for x in lam]
    neg = any(x < 0 for x in b)
    if form == "omvendt":
        svar = b[1]
        feller = [
            ((E - b[0] * lam[0]) / lam[1], "You left the risk-free rate in the numerator. It is not pay for factor risk."),
            ((E - rf) / lam[1], "You gave factor 2 the credit for the whole risk premium. Factor 1 explains part of it."),
            ((E - rf - b[0] * lam[0]) / F_[1], "You divided by the return on the pure factor portfolio. Divide by the premium."),
            ((E - rf - lam[0]) / lam[1], "You used a beta of 1 on factor 1. Multiply the premium by the beta that is given."),
            (-svar, "The sign is reversed. Compare what factor 1 alone gives with the expected return."),
            (E / F_[1], "You divided one return by another. The beta belongs to the part above the risk-free rate."),
        ]
        q = (f"<p>Returns follow a two-factor model. The risk-free rate is {_p(rf)} and the factor premiums are {_p(lam[0])} for factor 1 and {_p(lam[1])} for "
             f"factor 2.</p><p>Portfolio {navn} is well diversified and correctly priced. Its expected return is {_p(E)} and its beta on factor 1 is "
             f"{_et(b[0])}. What is its beta on factor 2?</p>")
        kort = (f"<p><b>{_et(svar)}.</b> {_pe(E)} = {_pe(rf)} + {_et(b[0])} × {_pe(lam[0])} + β<sub>2</sub> × {_pe(lam[1])}. So β<sub>2</sub> = ({_pe(E)} − "
                f"{_pe(rf + b[0] * lam[0])})/{_pe(lam[1])} = {_et(svar)}.</p>")
        full = (HVA_FAIR
                + f"<p><b>Step 1: write the pricing equation with one unknown</b>, in percent: {_pe(E)} = {_pe(rf)} + {_et(b[0])} × {_pe(lam[0])} + β<sub>2</sub> × "
                  f"{_pe(lam[1])}.</p>"
                  f"<p><b>Step 2: what the known parts give.</b> {_pe(rf)} + {_et(b[0])} × {_pe(lam[0])} = {_pe(rf + b[0] * lam[0])}.</p>"
                  f"<p><b>Step 3: the rest comes from factor 2.</b> {_pe(E)} − {_pe(rf + b[0] * lam[0])} = {_pe(E - rf - b[0] * lam[0])}. Divide by the premium: "
                  f"{_pe(E - rf - b[0] * lam[0])}/{_pe(lam[1])} = <b>{_et(svar)}</b>.</p>"
                + ("<p><b>What the minus means.</b> The portfolio does well when factor 2 surprises on the downside. Investors like that and accept a lower "
                   "expected return.</p>" if svar < 0 else
                   "<p><b>What the number means.</b> Each percentage point of surprise in factor 2 moves the return by this many percentage points.</p>")
                + f"<p><b>Check.</b> {_prisledd(rf, b, lam)} = {_p(E)}.</p>"
                  "<p><b>Remember:</b> one equation finds one unknown. It can be a return, a premium, a beta or r<sub>f</sub>.</p>")
        return sporsmal(q, _alt(r, svar, lambda v: _et(v, 3), feller, fast=0, avst=0.012, lav=-3, hoy=5), kort, full,
                        tall=tallsvar(rel=0.002, abs=0.0006))
    svar = E
    minus = [(rf + _snitt([abs(x) for x in b], lam), "You counted the negative beta with a plus sign.")] if neg else []
    if form.startswith("pfp"):
        q = (f"<p>Returns follow a two-factor model. The risk-free rate is {_p(rf)}. The pure factor portfolio for factor 1 has an expected return of "
             f"{_p(F_[0])} and the one for factor 2 has {_p(F_[1])}.</p>"
             f"<p>Portfolio {navn} is well diversified. It has a beta of {_et(b[0])} on factor 1 and {_et(b[1])} on factor 2. What must its expected return be if "
             "there is no arbitrage?</p>")
        feller = [(rf + _snitt(b, F_), "You used the returns on the pure factor portfolios as premiums. Subtract the risk-free rate from each of them "
                                       "first."),
                  (_snitt(b, F_), "You put the betas on the pure factor portfolios and stopped. The weights must sum to 1, so the rest is held risk-free or is "
                                  "borrowed."),
                  (_snitt(b, lam), "You left out the risk-free rate. This is only the risk premium."),
                  (sum(F_) / 2, "This is the average of the two pure factor portfolios. Use the betas.")] + minus
        steg1 = (f"<p><b>Step 1: from returns to premiums.</b> λ<sub>1</sub> = {_p(F_[0])} − {_p(rf)} = {_p(lam[0])} and λ<sub>2</sub> = {_p(F_[1])} − {_p(rf)} = "
                 f"{_p(lam[1])}.</p>")
    else:
        k = len(b)
        prem = _og([f"{_p(x)} for factor {m}" for m, x in enumerate(lam, 1)]) if k == 2 else \
            f"{_p(lam[0])}, {_p(lam[1])} and {_p(lam[2])} for factors 1, 2 and 3"
        bt = f"{_et(b[0])} on factor 1 and {_et(b[1])} on factor 2" if k == 2 else \
            f"{_et(b[0])}, {_et(b[1])} and {_et(b[2])} on the three factors, in the same order"
        q = (f"<p>Returns follow a {'two' if k == 2 else 'three'}-factor model. The risk-free rate is {_p(rf)} and the factor premiums are {prem}.</p>"
             f"<p>Portfolio {navn} is well diversified and has betas of {bt}. What must its expected return be if there is no arbitrage?</p>")
        feller = ([] if not neg else minus) + [
            (_snitt(b, lam), "You left out the risk-free rate. This is only the risk premium."),
            (rf + sum(lam), "You used a beta of 1 on every factor. Multiply each premium by its beta."),
            (rf + _snitt(b[1:] + b[:1], lam), "The betas are matched with the wrong factors."),
            (rf + b[0] * lam[0], "You priced the exposure to factor 1 only. Every factor with a premium counts."),
            (_snitt(b, [x - rf for x in lam]) + rf, "You subtracted the risk-free rate from the premiums. They are already measured above it."),
        ]
        steg1 = "<p><b>Step 1: the premiums are given.</b> They are already measured above the risk-free rate, so nothing is subtracted.</p>"
    ledd = _prisledd(rf, b, lam)
    kort = f"<p><b>{_p(svar)}.</b> E(r<sub>{navn}</sub>) = r<sub>f</sub> + Σ β<sub>j</sub>λ<sub>j</sub> = {ledd} = {_p(svar)}.</p>"
    full = (HVA_FAIR + steg1
            + "<p><b>Step 2: beta times premium for each factor.</b> " + _og([f"{_par(x)} × {_p(y)} = {_p(x * y)}" for x, y in zip(b, lam)]) + ".</p>"
            + f"<p><b>Step 3: add the risk-free rate.</b> {ledd} = <b>{_p(svar)}</b>.</p>"
            + (f"<p><b>The minus sign.</b> {navn} moves against one of the factors. It works as insurance against that risk, so investors accept a lower "
               "expected return.</p>" if neg else "")
            + (f"<p><b>The copy.</b> Hold {_p(b[0])} in the first pure factor portfolio, {_p(b[1])} in the second and {_p(1 - b[0] - b[1])} risk-free. It has the "
               f"betas of {navn} and earns {_par(b[0])} × {_p(F_[0])} + {_par(b[1])} × {_p(F_[1])} + {_par(1 - b[0] - b[1])} × {_p(rf)} = {_p(svar)}.</p>"
               if len(b) == 2 else "")
            + husk)
    return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.03, hoy=0.35), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# apt-fjerde · Er en ny portefølje riktig priset?
# ---------------------------------------------------------------------------
HVA_GAP = ("<p><b>What this is about.</b> Compare two numbers for the same portfolio. One is what the market expects it to earn. The other is what its "
           "factor exposures deserve. If the two differ for a well-diversified portfolio, there is an arbitrage.</p>")


@_fam("apt-fjerde", ["pfp", "lam", "blanding", "pfp-null", "lam", "pfp", "en", "blanding", "tre"],
      tittel="Is a new portfolio correctly priced",
      hjelp=hjelp3(
          "You check whether the market's expected return on a portfolio fits its factor exposures. The question asks for the gap between the two.",
          "Gap = E(r) in the market − [r<sub>f</sub> + Σ β<sub>j</sub>λ<sub>j</sub>]. The bracket is the fair expected return. The premium λ<sub>j</sub> is "
          "the return on the pure factor portfolio minus r<sub>f</sub>. The gap is not on the formula sheet.",
          "<p><b>Step 1: the fair return.</b> Risk-free rate plus beta times premium for each factor. If you only see other portfolios, find the mix with the "
          "same betas and take its return.</p>"
          "<p><b>Step 2: subtract it from the market's number.</b></p>"
          "<p><b>Step 3: read the sign.</b> A positive gap means that the portfolio is too cheap. Buy it and sell the copy. A negative gap means the "
          "opposite. No gap means no arbitrage.</p>"
          "<p><b>Watch out:</b> a high expected return alone says nothing. It must be compared with the betas.</p>"))
def _(r, form):
    slag = form.split("-")[0]
    navn = r.choice(["X", "Y", "Z"])
    rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
    gap = Fr(0) if form.endswith("null") else Fr(r.choice([-15, -12, -10, -8, -6, -5, -4, 4, 5, 6, 8, 10, 12, 15]), 1000)
    spm = (f"<p>By how many percentage points does the market's expected return on {navn} exceed the fair one? Use a minus sign if it is lower.</p>")
    vis = lambda v: _p(v)
    if slag in ("blanding", "en"):
        if slag == "en":
            ba, bb = r.choice([(14, 6), (15, 5), (12, 4), (16, 8), (18, 10), (11, 3), (13, 5)])
            w = Fr(r.choice([25, 50, 75, 120, 150, -25]), 100)
            B = [(Fr(ba, 10),), (Fr(bb, 10),)]
        else:
            B = [tuple(Fr(x, 10) for x in p) for p in r.sample([(14, 4), (6, 12), (2, 8), (18, -2), (10, 14), (4, -4), (12, 2), (8, 16), (16, 6)], 2)]
            w = Fr(r.choice([20, 25, 30, 40, 60, 70, 75, 80]), 100)
        lam = [Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], len(B[0]))]
        z = tuple(w * x + (1 - w) * y for x, y in zip(*B))
        E = [rf + _snitt(b, lam) for b in B]
        fair = w * E[0] + (1 - w) * E[1]
        marked = fair + gap
        if (any(x == y for x, y in zip(*B)) or any((x * 100).denominator != 1 for x in z) or z[0] in (B[0][0], B[1][0])
                or not all(Fr(1, 100) <= e <= Fr(18, 100) for e in E + [marked]) or abs(E[0] - E[1]) < Fr(3, 100) or (marked * 10000).denominator != 1):
            raise Avvis("dårlig blanding")
        q = (f"<p>Returns follow a {'one' if slag == 'en' else 'two'}-factor model. P, Q and {navn} are well diversified. P and Q are correctly priced.</p>"
             + _tabell("PQ" + navn, E + [marked], [B[0], B[1], z], en=slag == "en")
             + f"<p>Returns in the table are the market's expectations.</p>" + spm)
        bord, andre = ("beta", "another beta") if slag == "en" else ("betas", "other betas")
        feller = [
            (marked - ((1 - w) * E[0] + w * E[1]), f"The weights in your mix are swapped. It does not have the {bord} of {navn}."),
            (-gap if gap else None, "The sign is reversed. You subtracted the market's number from the fair one."),
            (marked - (E[0] + E[1]) / 2, f"You compared with an equal mix of P and Q. It does not have the same {bord}."),
            (marked - E[0], f"You compared {navn} with P directly. P has {andre}."), (marked - E[1], f"You compared {navn} with Q directly. Q has {andre}."),
            (Fr(0) if gap else None, f"{navn} does not lie where a mix with the same {bord} lies."),
        ]
        steg = (f"<p><b>Step 1: a mix with the same {bord}.</b> {_et(B[0][0])}w + {_par(B[1][0])}(1 − w) = {_et(z[0])} gives w = {_p(w)} in P and {_p(1 - w)} in Q."
                + ("" if slag == "en" else f" Factor 2 fits as well: {_et(w)} × {_par(B[0][1])} + {_et(1 - w)} × {_par(B[1][1])} = {_et(z[1])}.") + "</p>"
                f"<p><b>Step 2: the fair return.</b> The mix earns {_par(w)} × {_p(E[0])} + {_par(1 - w)} × {_p(E[1])} = {_p(fair)}. {navn} deserves the same.</p>")
        kopi = f"{_p(w)} P and {_p(1 - w)} Q"
        kortfair = f"{_p(w)} in P and {_p(1 - w)} in Q has the {bord} of {navn} and earns {_p(fair)}."
    else:
        k = 3 if slag == "tre" else 2
        lam = [Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], k)]
        b = [Fr(x, 10) for x in r.sample([4, 5, 7, 8, 9, 11, 12, 13, 15, 16], k)]
        if r.random() < 0.6:
            b[r.randrange(k)] = -Fr(r.choice([2, 3, 4, 5, 6]), 10)
        F_ = [rf + x for x in lam]
        fair = rf + _snitt(b, lam)
        marked = fair + gap
        if not Fr(2, 100) <= fair <= Fr(20, 100) or marked < Fr(1, 100) or rf in lam or marked in F_:
            raise Avvis("urimelige tall")
        bt = f"{_et(b[0])} on factor 1 and {_et(b[1])} on factor 2" if k == 2 else f"{_et(b[0])}, {_et(b[1])} and {_et(b[2])} on factors 1, 2 and 3"
        if slag == "pfp":
            gitt = (f"The pure factor portfolio for factor 1 has an expected return of {_p(F_[0])} and the one for factor 2 has {_p(F_[1])}.")
        else:
            gitt = "The factor premiums are " + (f"{_p(lam[0])} for factor 1 and {_p(lam[1])} for factor 2." if k == 2 else
                                                 f"{_p(lam[0])}, {_p(lam[1])} and {_p(lam[2])} for factors 1, 2 and 3.")
        q = (f"<p>Returns follow a {'two' if k == 2 else 'three'}-factor model and the risk-free rate is {_p(rf)}. {gitt}</p>"
             f"<p>Portfolio {navn} is well diversified and has betas of {bt}. The market expects it to earn {_p(marked)}.</p>" + spm)
        feller = [
            (marked - (rf + _snitt(b, F_)) if slag == "pfp" else None, "Your fair return uses the returns on the pure factor portfolios as premiums. Subtract the "
                                                                       "risk-free rate from them first."),
            (marked - _snitt(b, F_) if slag == "pfp" else None, "You put the betas on the pure factor portfolios and stopped. The copy also needs a risk-free "
                                                                "position so that the weights sum to 1."),
            (-gap if gap else None, "The sign is reversed. You subtracted the market's number from the fair one."),
            (marked - _snitt(b, lam), "You left the risk-free rate out of the fair return."),
            (marked - rf - _snitt([abs(x) for x in b], lam) if min(b) < 0 else None, "You counted the negative beta with a plus sign."),
            (marked - rf - sum(lam), "You used a beta of 1 on every factor."),
            (Fr(0) if gap else None, "The two numbers are close but not equal. A well-diversified portfolio must match exactly."),
            (gap + rf, "You left the risk-free rate out of the fair return."),
        ]
        steg = ((f"<p><b>Step 1: the premiums.</b> λ<sub>1</sub> = {_p(F_[0])} − {_p(rf)} = {_p(lam[0])} and λ<sub>2</sub> = {_p(F_[1])} − {_p(rf)} = {_p(lam[1])}.</p>"
                 if slag == "pfp" else "<p><b>Step 1: the premiums are given.</b> They are measured above the risk-free rate.</p>")
                + f"<p><b>Step 2: the fair return.</b> {_prisledd(rf, b, lam)} = {_p(fair)}.</p>")
        kopi = (_og([f"{_p(x)} in the pure portfolio for factor {m}" for m, x in enumerate(b, 1)] + [f"{_p(1 - sum(b))} risk-free"]) if k == 2 else
                "the three pure factor portfolios and the risk-free asset")
        kortfair = f"The fair return is {_prisledd(rf, b, lam)} = {_p(fair)}."
    kjop, selg = (navn, "the copy") if gap > 0 else ("the copy", navn)
    kort = (f"<p><b>{vis(gap)}.</b> {kortfair} The market expects {_p(marked)}. "
            + ("They are equal, so there is no arbitrage.</p>" if not gap else f"{navn} is too {'cheap' if gap > 0 else 'expensive'}.</p>"))
    full = (HVA_GAP + steg
            + f"<p><b>Step 3: the gap.</b> {_p(marked)} − {_p(fair)} = <b>{vis(gap)}</b>.</p>"
            + ("<p><b>What it means.</b> The portfolio earns exactly what its betas deserve. No trade gives a sure profit. On the exam you must show this "
               "calculation before you write «no arbitrage».</p>".replace("«", "“").replace("»", "”") if not gap else
               f"<p><b>What it means.</b> {navn} earns {'more' if gap > 0 else 'less'} than its betas deserve, so it is too {'cheap' if gap > 0 else 'expensive'} today. Buy "
               f"{kjop} and sell {selg}. The copy is {kopi}. The factor exposures cancel and you keep {_p(abs(gap))} of the amount you trade.</p>")
            + "<p><b>Remember:</b> buy the side with the higher expected return. The gap is your profit per krone traded.</p>")
    return sporsmal(q, _alt(r, gap, vis, feller, fast=0, avst=0.0011, lav=-0.12, hoy=0.12), kort, full, tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.011))


# ---------------------------------------------------------------- arbitrasjen: tallene som gevinst, utfall og handel deler
def _handelssett(r, gap=None, faktorer=2, hele=False):
    """r_f, premier, beta og markedets avkastning for en ny portefølje, med avkastningen på de rene faktorporteføljene."""
    rf = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000)
    lam = [Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], faktorer)]
    b = [Fr(x, 10) for x in r.sample([4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16], faktorer)]
    if faktorer == 2 and r.random() < 0.6:
        b[r.choice([0, 1])] = -Fr(r.choice([2, 3, 4, 5, 6]), 10)
    gap = gap if gap is not None else Fr(r.choice([-12, -10, -8, -6, -5, -4, -3, -2, 2, 3, 4, 5, 6, 8, 10, 12]), 1000)
    fair = rf + _snitt(b, lam)
    marked = fair + gap
    if not Fr(2, 100) <= fair <= Fr(20, 100) or marked < Fr(1, 100) or rf in lam or marked == rf or sum(b) == 1:
        raise Avvis("urimelige tall")
    return rf, lam, b, [rf + x for x in lam], fair, marked, gap


def _kopitekst(b):
    """«110% PFP1, −20% PFP2 and 10% risk-free»: porteføljen som kopierer, med vekter som summerer til 1."""
    ledd = [f"{_p(x)} in the pure portfolio for factor {m}" for m, x in enumerate(b, 1)]
    return _og(ledd + [f"{_p(1 - sum(b))} risk-free"])


# ---------------------------------------------------------------------------
# apt-gevinst · Sikker gevinst i kroner
# ---------------------------------------------------------------------------
HVA_GEV = ("<p><b>What this is about.</b> You buy one portfolio and sell another with the same factor exposures for the same amount. The factors hit both sides "
           "equally. What is left is the difference in expected return. That difference is your profit and it is the same in every state of the "
           "world.</p>")


@_fam("apt-gevinst", ["to", "en", "krav", "lik", "to", "tre", "en", "to", "krav"],
      tittel="Sure profit in NOK",
      hjelp=hjelp3(
          "You trade a mispriced portfolio against a copy of it. The question is about the money you earn for sure, or how large the trade must be.",
          "Profit = amount on each side × [E(r) on the side you buy − E(r) on the side you sell]. The copy has the same factor betas and weights that sum to 1. "
          "Its expected return is r<sub>f</sub> + Σ β<sub>j</sub>λ<sub>j</sub>. Not on the formula sheet.",
          "<p><b>Step 1: price the copy.</b> Use the factor premiums, or mix the other assets so that the exposures match. The risk-free asset fills the weights up "
          "to 1.</p>"
          "<p><b>Step 2: the gap.</b> Take the difference in expected return between the two sides.</p>"
          "<p><b>Step 3: multiply by the amount on one side.</b> For a target profit, divide the target by the gap instead.</p>"
          "<p><b>Watch out:</b> count zeros. One tenth of a percent of one million is one thousand.</p>"))
def _(r, form):
    navn = r.choice(["X", "Y", "Z"])
    husk = "<p><b>Remember:</b> amount × gap. The factors do not appear in the answer.</p>"
    if form in ("to", "krav"):
        rf, lam, b, F_, fair, marked, gap = _handelssett(r)
        V = r.choice([5, 8, 10, 12, 15, 20, 25, 30, 40, 50])
        svar = V * 1_000_000 * abs(gap)
        kjop, selg, eL, eS = (navn, "the copy", marked, fair) if gap > 0 else ("the copy", navn, fair, marked)
        intro = (f"<p>Returns follow a two-factor model and the risk-free rate is {_p(rf)}. The pure factor portfolio for factor 1 has an expected return of "
                 f"{_p(F_[0])} and the one for factor 2 has {_p(F_[1])}.</p>"
                 f"<p>Portfolio {navn} is well diversified. It has betas of {_et(b[0])} on factor 1 and {_et(b[1])} on factor 2. The market expects it to earn "
                 f"{_p(marked)}.</p>")
        feil = abs(marked - (rf + _snitt(b, F_)))
        uten = abs(marked - _snitt(b, F_))
        steg12 = (HVA_GEV
                  + f"<p><b>Step 1: price the copy.</b> The premiums are {_p(F_[0])} − {_p(rf)} = {_p(lam[0])} and {_p(F_[1])} − {_p(rf)} = {_p(lam[1])}. The fair return is "
                    f"{_prisledd(rf, b, lam)} = {_p(fair)}. The copy holds {_kopitekst(b)}.</p>"
                    f"<p><b>Step 2: the gap.</b> The market expects {_p(marked)} from {navn}. Buy {kjop} and sell {selg}: {_p(eL)} − {_p(eS)} = {_p(abs(gap))}.</p>")
        if form == "krav":
            svar_m = Fr(V)
            mål = svar
            q = intro + (f"<p>You want a sure profit of NOK {tall(float(mål))} in one year. How many NOK million must you trade on each side?</p>")
            alt = _alt(r, svar_m, lambda v: "NOK" + NBSP + _mill(v), [
                (mål / uten / 1_000_000 if uten else None, "Your copy lacks the risk-free position. Its weights do not sum to 1."),
                (mål / feil / 1_000_000 if feil else None, "You used the returns on the pure factor portfolios as premiums."),
                (svar_m / 10, "You are one zero off. Check the percentage before you divide."), (svar_m * 10, "You are one zero off. Check the percentage before you divide."),
                (svar_m / 2, "You split the trade in two. The full amount must stand on each side."),
                (svar_m * 2, "You counted both sides together. The question asks for the amount on each side."),
                (mål / marked / 1_000_000, f"You divided by the whole expected return on {navn}. Only the gap is profit."),
            ], fast=0)
            kort = (f"<p><b>NOK {_mill(svar_m)}.</b> The copy earns {_p(fair)} and {navn} earns {_p(marked)}. The gap is {_p(abs(gap))}, so you need {tall(float(mål))}/"
                    f"{_et(abs(gap), 5)} = {tall(V * 1_000_000)} on each side.</p>")
            full = (steg12 + f"<p><b>Step 3: turn it round.</b> Profit = amount × gap, so amount = {tall(float(mål))}/{_et(abs(gap), 5)} = {tall(V * 1_000_000)}. That is "
                             f"<b>NOK {_mill(svar_m)}</b> bought and the same amount sold.</p>"
                             "<p><b>In practice</b> arbitrageurs trade until the prices move. The gap then closes, so the profit cannot be scaled without limit.</p>" + husk)
            return sporsmal(q, alt, kort, full, tall=tallsvar(enhet="NOK million", rel=0.002, abs=0.006))
        q = intro + (f"<p>You buy the cheap side for NOK {V} million and sell the same amount of the other side. What is your sure profit after one year?</p>")
        alt = _alt(r, svar, _nok, [
            (svar * 10, "You are one zero off. Check the percentage before you multiply."), (svar / 10, "You are one zero off. Check the percentage before you multiply."),
            (V * 1_000_000 * feil, "You used the returns on the pure factor portfolios as premiums. Subtract the risk-free rate first."),
            (V * 1_000_000 * uten, "Your copy lacks the risk-free position. Its weights do not sum to 1."),
            (V * 1_000_000 * eL, "This is what the side you bought earns. You must also pay the return on the side you sold."),
            (svar * 2, "You counted the gap once for each side. It is the difference between the two sides, so it counts once."),
        ], fast=0)
        kort = (f"<p><b>{_nok(svar)}.</b> The copy earns {_prisledd(rf, b, lam)} = {_p(fair)} and {navn} earns {_p(marked)}. {_p(abs(gap))} of NOK {V} million is "
                f"{_nok(svar)}.</p>")
        full = (steg12 + f"<p><b>Step 3: in money.</b> {tall(V * 1_000_000)} × {_et(abs(gap), 5)} = <b>{_nok(svar)}</b>.</p>"
                         "<p><b>Why is it sure?</b> Both sides have the same betas, so any factor surprise adds the same amount to the asset and to the debt. There is "
                         "no firm-specific risk in well-diversified portfolios.</p>" + husk)
        return sporsmal(q, alt, kort, full, tall=tallsvar(**NOKTOL))
    if form == "lik":
        b = [Fr(r.choice([6, 8, 9, 11, 12, 14]), 10), Fr(r.choice([-4, -3, 3, 5, 7, 10]), 10)]
        e1 = Fr(r.randrange(60, 121, 2), 1000)
        d = Fr(r.choice([2, 3, 4, 5, 6, 8]), 1000) * r.choice([1, -1])
        e2 = e1 + d
        V = r.choice([10, 15, 20, 25, 30, 40, 60])
        svar = V * 1_000_000 * abs(d)
        dyr, billig = ("P", "Q") if d > 0 else ("Q", "P")
        q = (f"<p>{MODELL2} P and Q are well diversified.</p>" + _tabell("PQ", [e1, e2], [b, b])
             + f"<p>You buy one of them for NOK {V} million and sell the same amount of the other short. What is the most you can earn for sure in one year?</p>")
        eL, eS = max(e1, e2), min(e1, e2)
        alt = _alt(r, svar, _nok, [
            (0, "The factor risk cancels, but the returns are not equal. The gap is left over."),
            (svar * 10, "You are one zero off. Check the percentage before you multiply."), (svar / 10, "You are one zero off. Check the percentage before you multiply."),
            (V * 1_000_000 * eL, f"This is what {billig} earns. You must also pay the return on what you sold short."),
            (svar * 2, "You counted the gap once for each side. It is the difference between the two sides, so it counts once."),
        ], fast=0)
        kort = (f"<p><b>{_nok(svar)}.</b> P and Q have the same betas. Buy {billig} and sell {dyr}: {_p(eL)} − {_p(eS)} = {_p(abs(d))} of NOK {V} million.</p>")
        full = (HVA_GEV
                + "<p><b>Step 1: compare the betas.</b> P and Q have the same beta on both factors. They are already copies of each other, so you need no other asset.</p>"
                  f"<p><b>Step 2: choose the sides.</b> Same risk and different expected return cannot last. Buy {billig}, which earns more. Sell {dyr}.</p>"
                  f"<p><b>Step 3: the profit.</b> {tall(V * 1_000_000)} × ({_p(eL)} − {_p(eS)}) = {tall(V * 1_000_000)} × {_et(abs(d), 5)} = <b>{_nok(svar)}</b>.</p>"
                  "<p><b>You put in nothing.</b> The short sale pays for the purchase. A sure profit with no money down is what arbitrage means.</p>" + husk)
        return sporsmal(q, alt, kort, full, tall=tallsvar(**NOKTOL))
    if form == "en":
        rf = Fr(r.choice([20, 25, 30, 35, 40]), 1000)
        lam = Fr(r.choice([40, 50, 60, 70]), 1000)
        bp = Fr(r.choice([8, 10, 12, 15, 16, 20]), 10)
        bz = Fr(r.choice([4, 6, 9, 12, 15, 18]), 10)
        w = bz / bp
        gap = Fr(r.choice([-10, -8, -6, -5, -4, 4, 5, 6, 8, 10]), 1000)
        V = r.choice([10, 12, 15, 20, 25, 30, 40])
        if w == 1 or (w * 100).denominator != 1 or w == Fr(1, 2) and r.random() < 0.7:
            raise Avvis("uegnede vekter")
        ep, fair = rf + bp * lam, rf + bz * lam
        marked = fair + gap
        if marked < rf or ep > Fr(18, 100) or marked == ep:
            raise Avvis("urimelige tall")
        svar = V * 1_000_000 * abs(gap)
        kjop, selg, eL, eS = (navn, "the copy", marked, fair) if gap > 0 else ("the copy", navn, fair, marked)
        rest = 1 - w
        q = (f"<p>Returns follow a one-factor model and the risk-free rate is {_p(rf)}. P and {navn} are well diversified.</p>"
             + _tabell("P" + navn, [ep, marked], [(bp,), (bz,)], en=True)
             + f"<p>You trade {navn} against a copy of it made of P and the risk-free asset. Each side is NOK {V} million and you buy the cheap side. What is your sure "
               "profit after one year?</p>")
        alt = _alt(r, svar, _nok, [
            (V * 1_000_000 * abs(marked - w * ep), "You left the risk-free position out of the copy. Its interest belongs in the calculation."),
            (V * 1_000_000 * abs(marked - ep), f"You traded {navn} against the same amount of P. The betas differ, so this is not a copy."),
            (svar * 10, "You are one zero off. Check the percentage before you multiply."), (svar / 10, "You are one zero off. Check the percentage before you multiply."),
            (svar * 2, "You counted the gap once for each side. It is the difference between the two sides, so it counts once."),
            (V * 1_000_000 * abs(marked / bz - ep / bp), "You compared expected return per unit of beta without subtracting the risk-free rate."),
        ], fast=1)
        kort = (f"<p><b>{_nok(svar)}.</b> The copy is {_p(w)} in P and {_p(rest)} risk-free. It earns {_et(w)} × {_p(ep)} + {_par(rest)} × {_p(rf)} = {_p(fair)}. {navn} earns "
                f"{_p(marked)}. The gap is {_p(abs(gap))} of NOK {V} million.</p>")
        full = (HVA_GEV
                + f"<p><b>Step 1: build the copy.</b> It needs the beta of {navn}: w × {_et(bp)} = {_et(bz)}, so w = {_p(w)} in P. The other {_p(rest)} is risk-free"
                + (", which means that you borrow.</p>" if rest < 0 else ".</p>")
                + f"<p><b>Step 2: price it.</b> {_et(w)} × {_p(ep)} + {_par(rest)} × {_p(rf)} = {_p(fair)}.</p>"
                  f"<p><b>Step 3: the gap.</b> {navn} earns {_p(marked)}. Buy {kjop} and sell {selg}: {_p(eL)} − {_p(eS)} = {_p(abs(gap))}.</p>"
                  f"<p><b>Step 4: in money.</b> {tall(V * 1_000_000)} × {_et(abs(gap), 5)} = <b>{_nok(svar)}</b>.</p>"
                  f"<p><b>Check with the slope.</b> P pays ({_pe(ep)} − {_pe(rf)})/{_et(bp)} = {_p(lam)} per unit of beta. {navn} pays ({_pe(marked)} − {_pe(rf)})/{_et(bz)} = "
                  f"{_p((marked - rf) / bz)}. They must be equal when there is no arbitrage.</p>" + husk)
        return sporsmal(q, alt, kort, full, tall=tallsvar(**NOKTOL))
    # tre porteføljer i en enfaktormodell, uten kjent r_f
    b1, b2, w = r.choice([(12, 4, Fr(3, 2)), (10, 6, Fr(2)), (8, 14, Fr(-1, 2)), (15, 5, Fr(1, 2)), (16, 6, Fr(3, 10)), (9, 14, Fr(3, 5)), (18, 8, Fr(5, 4)), (6, 11, Fr(9, 5))])
    b1, b2 = Fr(b1, 10), Fr(b2, 10)
    b3 = w * b1 + (1 - w) * b2
    rf, lam = Fr(r.choice([15, 20, 25, 30, 35]), 1000), Fr(r.choice([40, 50, 60, 70]), 1000)
    gap = Fr(r.choice([-8, -6, -5, -4, 4, 5, 6, 8]), 1000)
    V = r.choice([10, 20, 25, 30, 40])
    e1, e2 = rf + b1 * lam, rf + b2 * lam
    fair = rf + b3 * lam
    e3 = fair + gap
    if (b3 * 100).denominator != 1 or max(e1, e2, e3) > Fr(18, 100) or len({e1, e2, e3}) < 3:
        raise Avvis("urimelige tall")
    svar = V * 1_000_000 * abs(gap)
    q = (f"<p>Returns follow a one-factor model. P, Q and {navn} are well diversified. You do not know the risk-free rate.</p>"
         + _tabell("PQ" + navn, [e1, e2, e3], [(b1,), (b2,), (b3,)], en=True)
         + f"<p>You trade {navn} against a mix of P and Q with the same beta. Each side is NOK {V} million and you buy the side with the higher expected return. What is "
           "your sure profit after one year?</p>")
    alt = _alt(r, svar, _nok, [
        (V * 1_000_000 * abs(e3 - ((1 - w) * e1 + w * e2)), f"The weights on P and Q are swapped. Your mix does not have the beta of {navn}."),
        (V * 1_000_000 * abs(e3 - (e1 + e2) / 2), f"You used an equal mix of P and Q. It does not have the beta of {navn}."),
        (svar * 10, "You are one zero off. Check the percentage before you multiply."), (svar / 10, "You are one zero off. Check the percentage before you multiply."),
        (svar * 2, "You counted the gap once for each side. It is the difference between the two sides, so it counts once."),
        (V * 1_000_000 * abs(e3 - e1), f"You traded {navn} against P alone. The betas differ."),
    ], fast=0)
    eL, eS = max(e3, fair), min(e3, fair)
    kjop, selg = (navn, "the mix") if gap > 0 else ("the mix", navn)
    kort = (f"<p><b>{_nok(svar)}.</b> {_p(w)} in P and {_p(1 - w)} in Q has a beta of {_et(b3)} and earns {_p(fair)}. {navn} earns {_p(e3)}. The gap is {_p(abs(gap))} of NOK {V} "
            "million.</p>")
    full = (HVA_GEV
            + f"<p><b>Step 1: a mix with the same beta.</b> {_et(b1)}w + {_et(b2)}(1 − w) = {_et(b3)} gives w = {_p(w)} in P and {_p(1 - w)} in Q.</p>"
              f"<p><b>Step 2: price the mix.</b> {_par(w)} × {_p(e1)} + {_par(1 - w)} × {_p(e2)} = {_p(fair)}.</p>"
              f"<p><b>Step 3: the gap.</b> {navn} earns {_p(e3)}. Buy {kjop} and sell {selg}: {_p(eL)} − {_p(eS)} = {_p(abs(gap))}.</p>"
              f"<p><b>Step 4: in money.</b> {tall(V * 1_000_000)} × {_et(abs(gap), 5)} = <b>{_nok(svar)}</b>.</p>"
              "<p><b>You never needed r<sub>f</sub>.</b> Two of the portfolios fix the line and the third is not on it. You cannot say which of the three is "
              "mispriced, but the trade works anyway.</p>" + husk)
    return sporsmal(q, alt, kort, full, tall=tallsvar(**NOKTOL))


# ---------------------------------------------------------------------------
# apt-overraskelse · Faktisk avkastning etter faktoroverraskelser
# ---------------------------------------------------------------------------
HVA_OVER = ("<p><b>What this is about.</b> The expected return already contains everything investors foresee. A factor F is only the news: the actual value minus "
            "what was expected. The return you end up with is the expected return plus the news, scaled by the betas.</p>")
AKSJER = ["Skarvik", "Tindra", "Orevo", "Lumeno", "Brattvær", "Nordlo"]


def _virkning(b, F):
    """«1.2 × (−3%) − 0.5 × 2%»: betaene ganget med overraskelsene."""
    s = ""
    for i, (x, f) in enumerate(zip(b, F)):
        fs = f"({_p(f)})" if f < 0 else _p(f)
        s += (f"{_et(x)} × {fs}" if i == 0 else f" {'−' if x < 0 else '+'} {_et(abs(x))} × {fs}")
    return s


def _plussvirkning(b, F):
    """Som _virkning, men med fortegn foran det første leddet også: « + 1.2 × (−3%) − 0.5 × 2%»."""
    return "".join(f" {'−' if x < 0 else '+'} {_et(abs(x))} × {'(' + _p(f) + ')' if f < 0 else _p(f)}" for x, f in zip(b, F))


@_fam("apt-overraskelse", ["to", "nivå", "aksje", "finn-e", "lambda", "to", "finn-F", "nivå", "lambda"],
      tittel="Realised return after factor surprises",
      hjelp=hjelp3(
          "The year is over and the factors did not turn out as expected. The question links the realised return to that news.",
          "r<sub>i</sub> = E(r<sub>i</sub>) + β<sub>i1</sub>F<sub>1</sub> + β<sub>i2</sub>F<sub>2</sub> + e<sub>i</sub>. F is the surprise: actual value − expected value. "
          "Its expected value is zero. A well-diversified portfolio has e = 0. A single stock does not.",
          "<p><b>Step 1: the expected return.</b> It is given, or you build it from the risk-free rate and the premiums.</p>"
          "<p><b>Step 2: the surprises.</b> If you see levels, subtract the expected level from the actual one.</p>"
          "<p><b>Step 3: beta times surprise for each factor.</b> Keep both signs. Add firm-specific news for a single stock.</p>"
          "<p><b>If something else is unknown:</b> put the rest into the same equation and solve.</p>"
          "<p><b>Watch out:</b> a premium is not a surprise. The premium is paid on average and sits inside the expected return.</p>"))
def _(r, form):
    navn = r.choice(["X", "Y", "Z"])
    b = [Fr(r.choice([5, 6, 8, 9, 11, 12, 14, 15, 16]), 10), Fr(r.choice([-8, -6, -5, -4, 4, 5, 7, 8, 10, 12]), 10)]
    F0 = [Fr(x, 1000) for x in (r.choice([-60, -50, -40, -30, -25, -20, 20, 30, 40, 50]), r.choice([-40, -30, -20, -15, 10, 15, 20, 30, 40]))]
    E = Fr(r.randrange(50, 131, 5), 1000)
    if b[0] == abs(b[1]) or abs(F0[0]) == abs(F0[1]):
        raise Avvis("like tall skjuler feil")
    fak = _snitt(b, F0)
    if abs(fak) < Fr(5, 1000):
        raise Avvis("overraskelsene opphever hverandre")
    husk = "<p><b>Remember:</b> expected return first, then beta times news. News is measured against what was expected.</p>"
    betaer = f"{_et(b[0])} on factor 1 and {_et(b[1])} on factor 2"
    nyhet = f"Factor 1 surprises with {_p(F0[0])} and factor 2 with {_p(F0[1])}."
    if form in ("to", "aksje"):
        e = Fr(r.choice([-60, -50, -40, -30, 30, 40, 50, 60]), 1000) if form == "aksje" else Fr(0)
        svar = E + fak + e
        n = r.choice(AKSJER) if form == "aksje" else navn
        if form == "aksje":
            q = (f"<p>Returns follow a two-factor model. The stock of {n} has an expected return of {_p(E)} and betas of {betaer}.</p>"
                 f"<p>{nyhet} News about the company itself moves the stock by {_p(e)}. What is the realised return on the stock?</p>")
        else:
            q = (f"<p>Returns follow a two-factor model. Portfolio {n} is well diversified. It has an expected return of {_p(E)} and betas of {betaer}.</p>"
                 f"<p>{nyhet} What is the realised return on {n}?</p>")
        feller = [
            (E + fak if e else None, "You left out the news about the company. A single stock is not diversified, so it counts in full."),
            (fak + e, "This is only the surprise. Add the expected return."),
            (E - fak + e, "You subtracted the factor effects. A positive beta times a positive surprise raises the return."),
            (E + _snitt([abs(x) for x in b], F0) + e if b[1] < 0 else None, "You lost the minus sign on a beta."),
            (E + _snitt(b, [abs(x) for x in F0]) + e if min(F0) < 0 else None, "You lost the minus sign on a surprise."),
            (E + sum(F0) + e, "You added the surprises without the betas."),
            (E + fak - e if e else None, "You turned the sign of the news about the company."),
            (E, "This is the return investors expected. The surprises came on top."),
        ]
        reg = f"{_p(E)}{_plussvirkning(b, F0)}" + (f" {'−' if e < 0 else '+'} {_p(abs(e))}" if e else "")
        kort = f"<p><b>{_p(svar)}.</b> r = E(r) + β<sub>1</sub>F<sub>1</sub> + β<sub>2</sub>F<sub>2</sub>{' + e' if e else ''} = {reg} = {_p(svar)}.</p>"
        full = (HVA_OVER
                + f"<p><b>Step 1: the expected return.</b> It is {_p(E)}. This is what you earn when nothing surprises.</p>"
                  f"<p><b>Step 2: beta times surprise.</b> Factor 1: {_et(b[0])} × {'(' + _p(F0[0]) + ')' if F0[0] < 0 else _p(F0[0])} = {_p(b[0] * F0[0])}. Factor 2: "
                  f"{_par(b[1])} × {'(' + _p(F0[1]) + ')' if F0[1] < 0 else _p(F0[1])} = {_p(b[1] * F0[1])}.</p>"
                + (f"<p><b>Step 3: the company's own news.</b> It adds {_p(e)}. No beta multiplies it.</p>" if e else "")
                + f"<p><b>Add it all.</b> {reg} = <b>{_p(svar)}</b>.</p>"
                + ("<p><b>Why the last part matters.</b> A well-diversified portfolio holds so many stocks that such news cancels out. One stock keeps it all. That is why the APT "
                   "is exact only for well-diversified portfolios.</p>" if e else
                   "<p><b>Where is e?</b> The portfolio is well diversified. Good and bad news about single firms cancel out, so e is zero.</p>") + husk)
        return sporsmal(q, _alt(r, svar, _p, feller, fast=0, avst=0.0011, lav=-0.35, hoy=0.4), kort, full, tall=tallsvar(**PST))
    if form == "nivå":
        fakt = r.choice([("GDP growth", [15, 20, 25, 30]), ("the growth in industrial production", [10, 20, 30, 35])])
        fakt2 = r.choice([("inflation", [20, 25, 30, 35]), ("the change in the oil price", [30, 40, 50, 60])])
        f1 = Fr(r.choice([-30, -25, -20, -15, -10, 10, 15, 20]), 1000)
        f2 = Fr(r.choice([-20, -15, -10, 10, 15, 20, 25, 30]), 1000)
        m1, m2 = Fr(r.choice(fakt[1]), 1000), Fr(r.choice(fakt2[1]), 1000)
        a1, a2 = m1 + f1, m2 + f2
        svar = E + b[0] * f1 + b[1] * f2
        if abs(f1) == abs(f2) or a1 == 0 or a2 == 0 or abs(svar - E) < Fr(5, 1000):
            raise Avvis("uheldige nivåer")
        q = (f"<p>Returns follow a two-factor model. Factor 1 is the surprise in {fakt[0]} and factor 2 the surprise in {fakt2[0]}. Portfolio {navn} is well diversified with an "
             f"expected return of {_p(E)}.</p>"
             '<table class="data"><thead><tr><th></th><th class="n">Expected</th><th class="n">Actual</th><th class="n">Beta of ' + navn + "</th></tr></thead><tbody>"
             f'<tr><td>{fakt[0][0].upper() + fakt[0][1:]}</td><td class="n">{_p(m1)}</td><td class="n">{_p(a1)}</td><td class="n">{_et(b[0])}</td></tr>'
             f'<tr><td>{fakt2[0][0].upper() + fakt2[0][1:]}</td><td class="n">{_p(m2)}</td><td class="n">{_p(a2)}</td><td class="n">{_et(b[1])}</td></tr></tbody></table>'
             f"<p>What is the realised return on {navn}?</p>")
        feller = [
            (E + b[0] * a1 + b[1] * a2, "You used the actual values as factors. The part that was expected is already in the expected return."),
            (E - b[0] * f1 - b[1] * f2, "You took expected minus actual. The surprise is actual minus expected."),
            (b[0] * f1 + b[1] * f2, "This is only the surprise. Add the expected return."),
            (E + b[0] * f1 + abs(b[1]) * f2 if b[1] < 0 else None, "You lost the minus sign on a beta."),
            (E + f1 + f2, "You added the surprises without the betas."),
            (E + b[1] * f1 + b[0] * f2, "The betas are matched with the wrong factors."),
        ]
        F1 = [f1, f2]
        reg = f"{_p(E)}{_plussvirkning(b, F1)}"
        kort = (f"<p><b>{_p(svar)}.</b> The surprises are {_p(a1)} − {_p(m1)} = {_p(f1)} and {_p(a2)} − {_p(m2)} = {_p(f2)}. Then {reg} = {_p(svar)}.</p>")
        full = (HVA_OVER
                + f"<p><b>Step 1: from levels to surprises.</b> Actual minus expected. Factor 1: {_p(a1)} − {_p(m1)} = {_p(f1)}. Factor 2: {_p(a2)} − {_p(m2)} = {_p(f2)}.</p>"
                  f"<p><b>Step 2: beta times surprise.</b> {_virkning(b, F1)} = {_p(b[0] * f1 + b[1] * f2)}.</p>"
                  f"<p><b>Step 3: add the expected return.</b> {reg} = <b>{_p(svar)}</b>.</p>"
                  "<p><b>Why not the level?</b> Prices already reflect the forecast. If everything turns out as forecast, the return is the expected return and both factors are "
                  "zero.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.35, hoy=0.4), kort, full, tall=tallsvar(**PST))
    if form == "lambda":
        rf, lam = Fr(r.choice([10, 15, 20, 25, 30, 35, 40]), 1000), [Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], 2)]
        E = rf + _snitt(b, lam)
        svar = E + fak
        if not Fr(2, 100) <= E <= Fr(17, 100):
            raise Avvis("urimelig forventning")
        q = (f"<p>Returns follow a two-factor model. The risk-free rate is {_p(rf)} and the factor premiums are {_p(lam[0])} for factor 1 and {_p(lam[1])} for factor 2. Portfolio "
             f"{navn} is well diversified and correctly priced, with betas of {betaer}.</p><p>{nyhet} What is the realised return on {navn}?</p>")
        feller = [
            (E, "This is the expected return. The surprises come on top."),
            (rf + fak, "You used the surprises in place of the premiums. The premiums are earned on average and belong in the expected return."),
            (E - rf + fak, "You left out the risk-free rate."),
            (E - fak, "You subtracted the factor effects. A positive beta times a positive surprise raises the return."),
            (E + sum(F0), "You added the surprises without the betas."),
            (rf + _snitt([abs(x) for x in b], lam) + _snitt([abs(x) for x in b], F0) if b[1] < 0 else None, "You lost the minus sign on a beta."),
        ]
        reg = f"{_p(E)}{_plussvirkning(b, F0)}"
        kort = (f"<p><b>{_p(svar)}.</b> E(r) = {_prisledd(rf, b, lam)} = {_p(E)}. The news adds {_virkning(b, F0)} = {_p(fak)}.</p>")
        full = (HVA_OVER
                + f"<p><b>Step 1: the expected return.</b> The portfolio is correctly priced, so E(r) = {_prisledd(rf, b, lam)} = {_p(E)}.</p>"
                  f"<p><b>Step 2: the news.</b> {_virkning(b, F0)} = {_p(fak)}.</p>"
                  f"<p><b>Step 3: add.</b> {reg} = <b>{_p(svar)}</b>.</p>"
                  "<p><b>Two different numbers for each factor.</b> The premium is what you are paid on average for carrying the factor. The surprise is what the factor did this "
                  "year. The same beta multiplies both.</p>" + husk)
        return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.35, hoy=0.4), kort, full, tall=tallsvar(**PST))
    if form == "finn-e":
        e = Fr(r.choice([-70, -55, -45, -35, 35, 45, 55, 70]), 1000)
        R_ = E + fak + e
        n = r.choice(AKSJER)
        q = (f"<p>Returns follow a two-factor model. The stock of {n} had an expected return of {_p(E)} and betas of {betaer}.</p>"
             f"<p>{nyhet} The stock ended the year with a return of {_p(R_)}. How much of the return came from news about the company itself?</p>")
        feller = [
            (R_ - E, "This is the whole surprise. Part of it comes from the factors."),
            (fak, "This is what the factors did. The question asks for the rest."),
            (R_ - fak, "You did not subtract the expected return."),
            (-e, "The sign is reversed. Take the realised return minus the part the model explains."),
            (R_ - E - sum(F0), "You subtracted the surprises without the betas."),
            (R_ - E + fak, "You added the factor effects back. They must be subtracted."),
        ]
        kort = (f"<p><b>{_p(e)}.</b> The model explains {_p(E)}{_plussvirkning(b, F0)} = {_p(E + fak)}. The stock returned {_p(R_)}, so e = {_p(R_)} − {'(' + _p(E + fak) + ')' if E + fak < 0 else _p(E + fak)} = "
                f"{_p(e)}.</p>")
        full = (HVA_OVER
                + f"<p><b>Step 1: what the factors explain.</b> {_virkning(b, F0)} = {_p(fak)}.</p>"
                  f"<p><b>Step 2: what a diversified portfolio with the same betas earned.</b> {_p(E)} plus the factor effects is {_p(E + fak)}.</p>"
                  f"<p><b>Step 3: the rest.</b> {_p(R_)} − {'(' + _p(E + fak) + ')' if E + fak < 0 else _p(E + fak)} = <b>{_p(e)}</b>. The model calls it e, the firm-specific return.</p>"
                  "<p><b>Why it matters.</b> This part would have been zero in a well-diversified portfolio. It is also why a trade in one single stock is never free of risk, "
                  "even when both factor exposures are hedged.</p>"
                  "<p><b>Remember:</b> realised = expected + factors + own news. Any one of them can be the unknown.</p>")
        return sporsmal(q, _alt(r, e, _p, feller, fast=1, avst=0.0011, lav=-0.35, hoy=0.4), kort, full, tall=tallsvar(**PST))
    R_ = E + fak
    svar = F0[0]
    q = (f"<p>Returns follow a two-factor model. Portfolio {navn} is well diversified. It has an expected return of {_p(E)} and betas of {betaer}.</p>"
         f"<p>{navn} ended the year with a return of {_p(R_)}. Factor 2 surprised with {_p(F0[1])}. What was the surprise in factor 1?</p>")
    feller = [
        (svar * b[0], "This is the effect on the portfolio. Divide by the beta to get the factor itself."),
        ((R_ - E) / b[0], "You ignored factor 2. It explains part of the surprise."),
        ((R_ - b[1] * F0[1]) / b[0], "You did not subtract the expected return."),
        (-svar, "The sign is reversed."),
        ((R_ - E - F0[1]) / b[0], "You used a beta of 1 on factor 2."),
        ((R_ - E + b[1] * F0[1]) / b[0], "You added the effect of factor 2. It must be subtracted."),
    ]
    rest = R_ - E - b[1] * F0[1]
    f2s = "(" + _p(F0[1]) + ")" if F0[1] < 0 else _p(F0[1])
    kort = (f"<p><b>{_p(svar)}.</b> The surprise in the return is {_p(R_)} − {_p(E)} = {_p(R_ - E)}. Factor 2 explains {_par(b[1])} × {f2s} = {_p(b[1] * F0[1])}. The rest, "
            f"{_p(rest)}, is {_et(b[0])} × F<sub>1</sub>.</p>")
    full = (HVA_OVER
            + f"<p><b>Step 1: the whole surprise.</b> {_p(R_)} − {_p(E)} = {_p(R_ - E)}.</p>"
              f"<p><b>Step 2: take out factor 2.</b> It explains {_par(b[1])} × {f2s} = {_p(b[1] * F0[1])}. What is left is {_p(rest)}.</p>"
              f"<p><b>Step 3: divide by the beta on factor 1.</b> {_pe(rest)}/{_et(b[0])} = {_pe(svar)}, so F<sub>1</sub> = <b>{_p(svar)}</b>.</p>"
              "<p><b>Why this works.</b> The portfolio is well diversified, so there is no news about single firms to hide behind. With a single stock you could not separate the "
              "factor from the company.</p>"
              f"<p><b>Check.</b> {_p(E)}{_plussvirkning(b, F0)} = {_p(R_)}.</p>" + husk)
    return sporsmal(q, _alt(r, svar, _p, feller, avst=0.0011, lav=-0.35, hoy=0.4), kort, full, tall=tallsvar(**PST))


# ---------------------------------------------------------------------------
# apt-utfall · Gevinsten når faktorene slår ut
# ---------------------------------------------------------------------------
HVA_UTF = ("<p><b>What this is about.</b> This is how you test whether a trade is an arbitrage. Pick any factor outcome, compute what each side earns and subtract. If the "
           "exposures are equal, the factors drop out and the result is the same whatever happens.</p>")


@_fam("apt-utfall", ["uendret", "skjev", "ben", "aksje", "uendret", "ben", "skjev", "aksje", "uendret"],
      tittel="Profit when the factors move",
      hjelp=hjelp3(
          "The trade is set up and the year has passed with surprises. The question asks what you earned or lost in money.",
          "Each side earns amount × [E(r) + Σ β<sub>j</sub>F<sub>j</sub> + e]. What you bought counts with a plus sign and what you sold short with a minus sign. The risk-free asset earns "
          "r<sub>f</sub> whatever happens. A well-diversified portfolio has e = 0.",
          "<p><b>Step 1: compare the exposures of the two sides.</b> Equal betas and equal amounts make the factors cancel.</p>"
          "<p><b>Step 2: what is left?</b> Always the gap in expected return. Any difference in beta times the surprise is added. For a single stock its own news comes on top.</p>"
          "<p><b>Step 3: multiply by the amount.</b></p>"
          "<p><b>If the question asks for one side only:</b> add up the positions one by one. Each pure factor portfolio moves one for one with its own factor.</p>"
          "<p><b>Watch out:</b> a loss is possible as soon as the betas differ or one side is a single stock.</p>"))
def _(r, form):
    navn = r.choice(["X", "Y", "Z"])
    V = r.choice([5, 8, 10, 12, 15, 20, 25, 30, 40])
    M = V * 1_000_000
    F0 = [Fr(x, 1000) for x in (r.choice([-80, -60, -50, -40, -30, 30, 40, 50]), r.choice([-60, -40, -30, -20, 10, 20, 30]))]
    fs = lambda f: "(" + _p(f) + ")" if f < 0 else _p(f)
    husk = "<p><b>Remember:</b> equal betas and equal amounts. Then the outcome of the factors does not matter.</p>"
    if form == "skjev":
        lam = Fr(r.choice([40, 50, 60, 70]), 1000)
        rf = Fr(r.choice([15, 20, 25, 30, 35, 40]), 1000)
        bz, bp = r.choice([(14, 10), (16, 8), (15, 9), (12, 6), (18, 12), (13, 8), (11, 5)])
        bz, bp = Fr(bz, 10), Fr(bp, 10)
        ez, ep = rf + bz * lam, rf + bp * lam
        f = Fr(r.choice([-120, -100, -90, -80, -70, -60, -50, 30, 40]), 1000)
        svar = M * ((ez - ep) + (bz - bp) * f)
        if abs(svar) < M * Fr(2, 1000) or ez > Fr(17, 100):
            raise Avvis("for liten gevinst")
        q = (f"<p>Returns follow a one-factor model. P and {navn} are well diversified.</p>" + _tabell("P" + navn, [ep, ez], [(bp,), (bz,)], en=True)
             + f"<p>A trader sees that {navn} has the higher expected return. She buys {navn} for NOK {V} million and sells P short for the same amount. She calls it an arbitrage. The factor "
               f"then surprises with {_p(f)}. What does she earn? A minus sign means a loss.</p>")
        alt = _alt(r, svar, _nok, [
            (M * (ez - ep), "You assumed that the factor cancels. The betas of the two sides differ, so part of it is left."),
            (M * ((ez - ep) + bz * f), f"You let the factor hit {navn} only. It also hits what she sold short."),
            (M * ((ez - ep) - (bz - bp) * f), "You turned the sign of the surprise."),
            (M * (bz - bp) * f, "You left out the gap in expected return."),
            (M * (ez + bz * f), f"This is what {navn} earns. She also owes the return on P."), (Fr(0), "The two sides are not copies of each other, so they do not cancel."),
        ], fast=1)
        kort = (f"<p><b>{_nok(svar)}.</b> The gap in expected return is {_p(ez - ep)}. The gap in beta is {_et(bz - bp)}, so the factor adds {_et(bz - bp)} × {fs(f)} = "
                f"{_p((bz - bp) * f)}. Together {_p((ez - ep) + (bz - bp) * f)} of NOK {V} million.</p>")
        full = (HVA_UTF
                + f"<p><b>Step 1: the exposures.</b> {navn} has a beta of {_et(bz)} and P has {_et(bp)}. With equal amounts a beta of {_et(bz - bp)} is left. This is a bet on the "
                  "factor.</p>"
                  f"<p><b>Step 2: each side.</b> {navn} earns {_p(ez)} + {_et(bz)} × {fs(f)} = {_p(ez + bz * f)}. P earns {_p(ep)} + {_et(bp)} × {fs(f)} = {_p(ep + bp * f)}.</p>"
                  f"<p><b>Step 3: subtract.</b> {_p(ez + bz * f)} − {fs(ep + bp * f)} = {_p((ez - ep) + (bz - bp) * f)}. In money: {tall(M)} × {fs((ez - ep) + (bz - bp) * f)} = "
                  f"<b>{_nok(svar)}</b>.</p>"
                  f"<p><b>Was it an arbitrage?</b> No. {navn} earns more because it has more beta. Both portfolios pay ({_pe(ez)} − {_pe(rf)})/{_et(bz)} = ({_pe(ep)} − {_pe(rf)})/{_et(bp)} = "
                  f"{_p(lam)} per unit of beta when r<sub>f</sub> is {_p(rf)}. She was paid for risk and the risk showed up"
                + (".</p>" if svar < 0 else " as a gain this time.</p>")
                + "<p><b>Remember:</b> before you call it an arbitrage, check that the betas of the two sides are equal.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(**NOKTOL))
    rf, lam, b, F_, fair, marked, gap = _handelssett(r)
    fak = _snitt(b, F0)
    if abs(F0[0]) == abs(F0[1]) or abs(fak) < Fr(5, 1000) or abs(fak) == abs(gap):
        raise Avvis("uheldige utfall")
    if form == "ben":
        vekter = [b[0], b[1], 1 - b[0] - b[1]]
        belop = [V * w for w in vekter]
        ut = [F_[0] + F0[0], F_[1] + F0[1], rf]
        svar = M * (fair + fak)
        if any((x * 10).denominator != 1 for x in belop) or svar == 0:
            raise Avvis("stygge beløp")
        navnene = ["the pure portfolio for factor 1", "the pure portfolio for factor 2", "the risk-free asset"]
        rader = "".join(f'<tr><td>{n[0].upper() + n[1:]}</td><td class="n">{_et(x, 3)}</td><td class="n">{_p(e)}</td></tr>'.replace("The pure portfolio", "Pure portfolio").replace("The risk", "Risk")
                        for n, x, e in zip(navnene, belop, F_ + [rf]))
        q = (f"<p>Returns follow a two-factor model. You hold a copy of portfolio {navn} worth NOK {V} million. A minus sign means a short position or a loan.</p>"
             '<table class="data"><thead><tr><th>Position</th><th class="n">NOK million</th><th class="n">Expected return</th></tr></thead><tbody>' + rader + "</tbody></table>"
             f"<p>Factor 1 surprises with {_p(F0[0])} and factor 2 with {_p(F0[1])}. How much does the copy earn in NOK? A minus sign means a loss.</p>")
        alt = _alt(r, svar, _nok, [
            (M * fair, "This is what the copy was expected to earn. The surprises moved the two pure portfolios."),
            (M * (vekter[0] * ut[0] + vekter[1] * ut[1]), "You left out the interest on the risk-free position."),
            (M * _snitt([abs(x) for x in vekter], ut), "You counted a negative position with a plus sign."),
            (M * (fair + fak + vekter[2] * F0[0]), "You let a factor hit the risk-free position. It earns its rate whatever happens."),
            (M * (fair - fak), "You turned the signs of the surprises."),
            (M * fak, "You left out the expected returns. These are only the surprises."),
        ], fast=0)
        linjer = "<br>".join(f"{n[0].upper() + n[1:]}: {_par(x, 3)} million × {fs(u)} = {tall(float(x * 1_000_000 * u))}" for n, x, u in zip(navnene, belop, ut))
        kort = (f"<p><b>{_nok(svar)}.</b> The pure portfolios earn {_p(F_[0])} {'−' if F0[0] < 0 else '+'} {_p(abs(F0[0]))} = {_p(ut[0])} and {_p(F_[1])} {'−' if F0[1] < 0 else '+'} "
                f"{_p(abs(F0[1]))} = {_p(ut[1])}. The risk-free asset earns {_p(rf)}. Multiply by the amounts and add.</p>")
        full = (HVA_UTF
                + f"<p><b>Step 1: what each asset earned.</b> A pure factor portfolio has a beta of 1 on its own factor. Factor 1: {_p(F_[0])} + {fs(F0[0])} = {_p(ut[0])}. Factor 2: "
                  f"{_p(F_[1])} + {fs(F0[1])} = {_p(ut[1])}. The risk-free asset earns {_p(rf)}.</p>"
                  f"<p><b>Step 2: multiply by the amounts.</b><br>{linjer}</p>"
                  f"<p><b>Step 3: add.</b> The sum is <b>{_nok(svar)}</b>.</p>"
                  f"<p><b>Check with the betas.</b> The copy has betas of {_et(b[0])} and {_et(b[1])}. It should earn {_prisledd(rf, b, lam)} = {_p(fair)} plus {_virkning(b, F0)} = "
                  f"{_p(fak)}. That is {_p(fair + fak)} of NOK {V} million, the same amount.</p>"
                  "<p><b>Remember:</b> a negative position earns the opposite. What falls in value makes money for the one who sold it short.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(**NOKTOL))
    e = Fr(0)
    kjopZ = gap > 0
    if form == "aksje":
        e = Fr(r.choice([-60, -50, -40, -30, -20, 20, 30, 40, 50]), 1000)
        if abs(e) <= abs(gap) or abs(e) == abs(fak):
            raise Avvis("for lite selskapsnytt")
    brutto = abs(gap)
    svar = M * (brutto + (e if kjopZ else -e))
    ting = f"the stock of {r.choice(AKSJER)}" if form == "aksje" else f"portfolio {navn}"
    kn = "the stock" if form == "aksje" else navn
    Ting = ting[0].upper() + ting[1:]
    handel = (f"You buy {'the stock' if form == 'aksje' else navn} for NOK {V} million and sell the copy short for the same amount." if kjopZ else
              f"You buy the copy for NOK {V} million and sell {'the stock' if form == 'aksje' else navn} short for the same amount.")
    q = (f"<p>Returns follow a two-factor model. {Ting}{'' if form == 'aksje' else ' is well diversified and'} has betas of {_et(b[0])} on factor 1 and {_et(b[1])} on factor 2. The market "
         f"expects it to earn {_p(marked)}. A copy with the same betas, made of well-diversified portfolios and the risk-free asset, is expected to earn {_p(fair)}.</p>"
         f"<p>{handel} Then factor 1 surprises with {_p(F0[0])} and factor 2 with {_p(F0[1])}."
         + (f" News about the company itself moves the stock by {_p(e)}." if e else "") + " What do you earn? A minus sign means a loss.</p>")
    tegn = 1 if kjopZ else -1
    alt = _alt(r, svar, _nok, ([
        (M * brutto, "You left out the news about the company. The copy does not have it, so nothing on the other side cancels it."),
        (M * (brutto - tegn * e), f"You turned the sign of the news about the company. {'You own the stock' if kjopZ else 'You have sold the stock short'}, so {'good' if e > 0 else 'bad'} news "
                                  f"{'helps' if tegn * e > 0 else 'hurts'} you."),
        (M * tegn * e, "You left out the gap in expected return."),
        (M * (brutto + tegn * e + tegn * fak), "You let the factors hit the stock but not the copy. They have the same betas."),
        (Fr(0), "The factors cancel, but neither the gap in expected return nor the company's own news does."),
    ] if form == "aksje" else [
        (M * (brutto + tegn * fak), f"You let the factors hit {navn} but not the copy. They have the same betas."),
        (M * tegn * (marked + fak), f"This is the result on {navn} alone. The copy stands on the other side of the trade."),
        (Fr(0), "The factors cancel, but the gap in expected return does not."),
        (M * (brutto + 2 * tegn * fak), "You added the factor effects of the two sides. One side is sold short, so they cancel."),
        (M * tegn * fak, "You counted only the factor effects on one side."),
        (M * brutto * 10, "You are one zero off. Check the percentage before you multiply."),
    ]), fast=1)
    eL, eS = max(marked, fair), min(marked, fair)
    L_, S_ = (kn, "the copy") if kjopZ else ("the copy", kn)
    rL = eL + fak + (e if kjopZ else 0)
    rS = eS + fak + (0 if kjopZ else e)
    Kn = kn[0].upper() + kn[1:]
    if form == "aksje":
        kort = (f"<p><b>{_nok(svar)}.</b> The factors cancel, since both sides have the same betas. The gap of {_p(brutto)} is left, but so is the company's own news. The return is "
                f"{_p(brutto)} {'−' if tegn * e < 0 else '+'} {_p(abs(e))} = {_p(brutto + tegn * e)} of NOK {V} million.</p>")
    else:
        kort = (f"<p><b>{_nok(svar)}.</b> Both sides move by {_p(fak)} because of the factors. That cancels. The gap {_p(eL)} − {_p(eS)} = {_p(brutto)} is left and {_p(brutto)} of NOK {V} million is "
                f"{_nok(M * brutto)}.</p>")
    full = (HVA_UTF
            + f"<p><b>Step 1: what the factors do.</b> {_virkning(b, F0)} = {_p(fak)}. This hits {kn} and the copy alike, since they have the same betas.</p>"
              f"<p><b>Step 2: each side.</b><br>You bought {L_}: {_p(eL)} + {fs(fak)}" + (f" + {fs(e)}" if e and kjopZ else "") + f" = {_p(rL)}<br>You sold {S_}: {_p(eS)} + {fs(fak)}"
            + (f" + {fs(e)}" if e and not kjopZ else "") + f" = {_p(rS)}</p>"
              f"<p><b>Step 3: subtract.</b> {_p(rL)} − {fs(rS)} = {_p(rL - rS)}. In money: {tall(M)} × {fs(rL - rS)} = <b>{_nok(svar)}</b>.</p>"
            + ("<p><b>Not an arbitrage.</b> A single stock has news of its own. The copy cannot hedge it. The gap may be a fair guess on average, but you can lose far more than you gain. The APT "
               "does not fix the return on one single stock.</p>" if form == "aksje" else
               "<p><b>Any other outcome gives the same.</b> Replace the two surprises with any numbers. They hit both sides equally, so the profit does not change. On the exam, show it for one or two "
               "outcomes.</p>")
            + (husk if form != "aksje" else "<p><b>Remember:</b> the factors can be hedged. The company's own news cannot.</p>"))
    return sporsmal(q, alt, kort, full, tall=tallsvar(**NOKTOL))


def _tekstalt(r, riktig, feller, fast=1):
    """Tekstalternativer: feller er [(tekst, felle)] eller None. De `fast` første er alltid med."""
    ok = [x for x in feller if x and x[0] != riktig]
    if len(ok) < 3:
        raise Avvis("for få feller")
    valgt, rest = ok[:fast], ok[fast:]
    r.shuffle(rest)
    for x in rest:
        if len(valgt) == 3:
            break
        if x[0] not in [y[0] for y in valgt]:
            valgt.append(x)
    if len({x[0] for x in valgt}) < 3:
        raise Avvis("like feller")
    return [R(riktig)] + [F(a, b) for a, b in valgt]


# ---------------------------------------------------------------------------
# apt-enarb · Én faktor: er det arbitrasje, og hvordan
# ---------------------------------------------------------------------------
HVA_ENARB = ("<p><b>What this is about.</b> With one factor, every well-diversified portfolio must lie on one line that starts at the risk-free rate. The slope is the pay for one "
             "unit of beta. A portfolio off the line can be traded against a mix with the same beta. Then the factor cancels and the gap is yours.</p>")


@_fam("apt-enarb", ["to", "ingen", "tre", "null-ned", "to", "ingen-tre", "to", "null-opp", "tre", "ingen"], type="valg",
      tittel="One factor: is there an arbitrage",
      hjelp=hjelp3(
          "All well-diversified portfolios in a one-factor model must lie on the same line. You check whether they do and find the trade if one of them does not.",
          "Compare λ = [E(r<sub>i</sub>) − r<sub>f</sub>]/β<sub>i</sub> for each portfolio. The slopes must be equal. A mix has the weighted average of the betas and of the expected "
          "returns. Not on the formula sheet as a test.",
          "<p><b>Step 1: the slope for each portfolio.</b> Subtract the risk-free rate first and divide by beta. Without a risk-free rate, compare one portfolio with a mix of the "
          "two others.</p>"
          "<p><b>Step 2: equal slopes mean no arbitrage.</b> Then you stop.</p>"
          "<p><b>Step 3: if they differ, build a copy.</b> The mix must have the same beta as the portfolio you trade against. The weights sum to one.</p>"
          "<p><b>Step 4: buy the side with the higher expected return</b> and sell the other.</p>"
          "<p><b>Watch out:</b> a higher return alone proves nothing. It can be pay for a higher beta.</p>"))
def _(r, form):
    rf = Fr(r.choice([20, 25, 30, 35, 40, 45]), 1000)
    lam = Fr(r.choice([30, 40, 50, 60, 70, 80]), 1000)
    gap = Fr(r.choice([-15, -12, -10, -8, -6, -5, 5, 6, 8, 10, 12, 15]), 1000)
    husk = "<p><b>Remember:</b> same beta on both sides, buy the higher expected return. Equal slopes mean no arbitrage.</p>"
    if form in ("to", "ingen"):
        bx, by = r.choice([(10, 5), (12, 9), (15, 6), (8, 12), (16, 4), (20, 15), (5, 8), (10, 15), (12, 6), (16, 12), (15, 9), (10, 7), (5, 11), (14, 7)])
        bx, by = Fr(bx, 10), Fr(by, 10)
        w = by / bx
        ex, fair = rf + bx * lam, rf + by * lam
        ey = fair + (gap if form == "to" else 0)
        if not (Fr(2, 100) <= ey <= Fr(18, 100)) or ex > Fr(18, 100) or ex == ey:
            raise Avvis("urimelige tall")
        mix = f"{_p(w)} P and {_p(1 - w)} risk-free"
        naiv_y = ey / by > ex / bx                          # E/β uten å trekke fra r_f sier «kjøp Q»
        q = (f"<p>Returns follow a one-factor model and the risk-free rate is {_p(rf)}. P and Q are well diversified.</p>" + _data(r, "PQ", [ex, ey], [(bx,), (by,)], en=True)
             + "<p>Is there an arbitrage opportunity? If so, which trade exploits it?</p>")
        sx, sy = (ex - rf) / bx, (ey - rf) / by
        steg1 = (f"<p><b>Step 1: the slopes.</b> P pays ({_pe(ex)} − {_pe(rf)})/{_et(bx)} = {_p(sx)} per unit of beta. Q pays ({_pe(ey)} − {_pe(rf)})/{_et(by)} = {_p(sy)}.</p>")
        hoy, lav = ("P", "Q") if ex > ey else ("Q", "P")
        if form == "ingen":
            riktig = "There is no arbitrage. P and Q lie on the same line."
            ry = "Q" if naiv_y else "P"
            feller = [
                (f"Buy {hoy}. Sell the same amount of {lav}.", f"{hoy} earns more because it has more beta. The trade leaves you with factor risk, so the profit is not sure."
                 if (bx > by) == (ex > ey) else "The betas differ, so the trade leaves you with factor risk."),
                (f"Buy Q. Sell a mix of {mix}.", "The mix has the right beta, but it earns exactly what Q earns. The trade gives nothing."),
                (f"Buy a mix of {mix}. Sell Q.", "The mix has the right beta, but it earns exactly what Q earns. The trade gives nothing."),
                (f"Buy {ry}. Sell the same amount of {'P' if ry == 'Q' else 'Q'}.", "You compared expected return per unit of beta without subtracting the risk-free rate. The "
                                                                                     "risk-free rate is not pay for risk.") if ry != hoy else None,
            ]
            alt = _tekstalt(r, riktig, feller, fast=1)
            kort = (f"<p><b>No arbitrage.</b> Both pay {_p(sx)} per unit of beta above the risk-free rate. A mix of {mix} has the beta of Q and earns {_p(fair)}, the same as Q.</p>")
            full = (HVA_ENARB + steg1
                    + f"<p><b>Step 2: check with a copy.</b> {_p(w)} in P and {_p(1 - w)} risk-free has a beta of {_et(w)} × {_et(bx)} = {_et(by)}, the same as Q. It earns {_et(w)} × "
                      f"{_p(ex)} + {_par(1 - w)} × {_p(rf)} = {_p(fair)}. Q earns the same.</p>"
                      f"<p><b>Step 3: the answer.</b> The slopes are equal. The gap in expected return between P and Q is exact pay for the gap in beta. Nothing is mispriced.</p>"
                      f"<p><b>The mistake to avoid.</b> Return divided by beta is {_p(ex / bx, 2)} for P and {_p(ey / by, 2)} for Q. That comparison is wrong, since part of the return is the "
                      "risk-free rate, which you get without any beta.</p>"
                      "<p><b>Remember:</b> on the exam, show the two slopes or the copy. The words “no arbitrage” alone give few points.</p>")
            return sporsmal(q, alt, kort, full)
        if naiv_y == (gap > 0) and r.random() < 0.75:
            raise Avvis("den naive sammenlikningen gir riktig retning")
        kjopQ = gap > 0
        riktig = f"Buy Q. Sell a mix of {mix}." if kjopQ else f"Buy a mix of {mix}. Sell Q."
        omvendt = f"Buy a mix of {mix}. Sell Q." if kjopQ else f"Buy Q. Sell a mix of {mix}."
        feller = [
            (omvendt, "The direction is reversed. " + ("You may have compared return per unit of beta without subtracting the risk-free rate." if naiv_y != kjopQ else
                                                       "The side you sell has the higher expected return.")),
            ("There is no arbitrage. More beta gives more return.", "More beta should give more return, but the pay per unit of beta must be the same. Here it is not."),
            (f"Buy {hoy}. Sell the same amount of {lav}.", "The betas differ. The factor does not cancel, so the profit is not sure."),
            (f"Buy {lav}. Sell the same amount of {hoy}.", "The betas differ. The factor does not cancel, so the profit is not sure."),
        ]
        alt = _tekstalt(r, riktig, feller, fast=2)
        kort = (f"<p><b>{'Q is too cheap' if kjopQ else 'Q is too expensive'} against P.</b> A mix of {mix} has the beta of Q and earns {_p(fair)}. Q earns {_p(ey)}. Buy the side that earns "
                f"more: {_p(abs(gap))} for sure.</p>")
        full = (HVA_ENARB + steg1
                + f"<p>The slopes differ, so the two cannot both be right.</p>"
                  f"<p><b>Step 2: copy Q.</b> Put w in P and the rest in the risk-free asset. w × {_et(bx)} = {_et(by)} gives w = {_p(w)}. "
                + (f"The weight on the risk-free asset is {_p(1 - w)}, so you borrow.</p>" if w > 1 else f"The other {_p(1 - w)} is lent.</p>")
                + f"<p><b>Step 3: compare.</b> The copy earns {_et(w)} × {_p(ex)} + {_par(1 - w)} × {_p(rf)} = {_p(fair)}. Q earns {_p(ey)}.</p>"
                  f"<p><b>Step 4: trade.</b> {riktig} The factor hits both sides equally. You earn {_p(abs(gap))} of the amount on each side, whatever the factor does.</p>"
                  "<p><b>Is it Q or P that is wrong?</b> You cannot tell from two portfolios. Copying P with Q instead gives the same trade.</p>" + husk)
        return sporsmal(q, alt, kort, full)
    if form.startswith("null"):
        gap = abs(gap) if form == "null-opp" else -abs(gap)
        bp, bq = r.choice([(12, 4), (9, 5), (15, 5), (18, 12), (4, 9), (7, 2), (11, 6), (13, 8), (16, 6), (5, 15), (6, 14)])
        bp, bq = Fr(bp, 10), Fr(bq, 10)
        z = rf + gap                                         # det risikofrie sammensatte gir
        ep, eq = z + bp * lam, z + bq * lam
        w = -bq / (bp - bq)
        if (w * 100).denominator != 1 or max(ep, eq) > Fr(18, 100) or z < Fr(5, 1000) or z in (ep, eq):
            raise Avvis("uegnede vekter")
        mix, bytt = f"{_p(w)} P and {_p(1 - w)} Q", f"{_p(1 - w)} P and {_p(w)} Q"
        riktig = f"Buy a mix of {mix}. Borrow to pay for it." if gap > 0 else f"Sell a mix of {mix}. Lend the money."
        feller = [
            (f"Sell a mix of {mix}. Lend the money." if gap > 0 else f"Buy a mix of {mix}. Borrow to pay for it.",
             "The direction is reversed. " + ("The mix earns more than the loan costs, so you want to own it." if gap > 0 else "The mix earns less than the risk-free rate, so you want to have sold it.")),
            (f"Buy a mix of {bytt}. Borrow to pay for it." if gap > 0 else f"Sell a mix of {bytt}. Lend the money.",
             "The weights are swapped. This mix has a large beta, so the trade is not free of risk."),
            ("There is no arbitrage. More beta gives more return.", "A mix of P and Q can be made riskless. It must then earn the risk-free rate and here it does not."),
            ("Buy the one with the higher beta. Sell the same amount of the other.", "The betas differ. The factor does not cancel, so the profit is not sure."),
        ]
        q = (f"<p>Returns follow a one-factor model. P and Q are well diversified. You can borrow and lend at {_p(rf)}.</p>" + _data(r, "PQ", [ep, eq], [(bp,), (bq,)], en=True)
             + "<p>Is there an arbitrage opportunity? If so, which trade exploits it?</p>")
        kort = (f"<p><b>Yes.</b> {_p(w)} in P and {_p(1 - w)} in Q has a beta of zero and earns {_p(z)} without risk. The risk-free rate is {_p(rf)}. The gap of {_p(abs(gap))} is sure "
                "profit.</p>")
        full = (HVA_ENARB
                + f"<p><b>Step 1: a riskless mix.</b> {_et(bp)}w + {_et(bq)}(1 − w) = 0 gives w = −{_et(bq)}/({_et(bp)} − {_et(bq)}) = {_p(w)} in P and {_p(1 - w)} in Q.</p>"
                  f"<p><b>Step 2: what it earns.</b> {_par(w)} × {_p(ep)} + {_par(1 - w)} × {_p(eq)} = {_p(z)}. No factor risk and no firm-specific risk is left, so this is certain.</p>"
                  f"<p><b>Step 3: compare with the bank.</b> The risk-free rate is {_p(rf)}. Two riskless returns must be equal and these are not.</p>"
                  f"<p><b>Step 4: trade.</b> {riktig} Leg by leg for an amount of 100: "
                + _og([("buy " if (x > 0) == (gap > 0) else "sell ") + f"{_et(abs(x) * 100)} {n}" for x, n in ((w, "P"), (1 - w, "Q"))] + ["borrow 100" if gap > 0 else "lend 100"])
                + f". You earn {_p(max(z, rf))} − {_p(min(z, rf))} = {_p(abs(gap))} of the amount and use no money of your own.</p>"
                  f"<p><b>Check with the slopes.</b> P pays ({_pe(ep)} − {_pe(rf)})/{_et(bp)} = {_p((ep - rf) / bp)} per unit of beta. Q pays ({_pe(eq)} − {_pe(rf)})/{_et(bq)} = {_p((eq - rf) / bq)}. "
                  "They differ, which says the same thing.</p>"
                  "<p><b>Remember:</b> a riskless mix is a private bank account. If it pays another rate than the bank, use both.</p>")
        return sporsmal(q, _tekstalt(r, riktig, feller, fast=2), kort, full)
    b1, b2, w = r.choice([(12, 4, Fr(3, 4)), (10, 6, Fr(3, 2)), (15, 5, Fr(7, 10)), (16, 6, Fr(3, 10)), (4, 14, Fr(3, 5)), (18, 8, Fr(5, 4)), (6, 11, Fr(2, 5)), (9, 5, Fr(-1, 2)), (8, 12, Fr(1, 4))])
    b1, b2 = Fr(b1, 10), Fr(b2, 10)
    bz = w * b1 + (1 - w) * b2
    e1, e2, fair = (rf + b * lam for b in (b1, b2, bz))
    ez = fair + (gap if form == "tre" else 0)
    if max(e1, e2, ez) > Fr(18, 100) or len({e1, e2, ez}) < 3 or min(e1, e2, ez) < Fr(1, 100):
        raise Avvis("urimelige tall")
    mix, bytt = f"{_p(w)} P and {_p(1 - w)} Q", f"{_p(1 - w)} P and {_p(w)} Q"
    q = ("<p>Returns follow a one-factor model. P, Q and Z are well diversified. You do not know the risk-free rate.</p>" + _data(r, "PQZ", [e1, e2, ez], [(b1,), (b2,), (bz,)], en=True)
         + "<p>Is there an arbitrage opportunity? If so, which trade exploits it?</p>")
    steg = (f"<p><b>Step 1: a mix with the beta of Z.</b> {_et(b1)}w + {_et(b2)}(1 − w) = {_et(bz)} gives w = {_p(w)} in P and {_p(1 - w)} in Q.</p>"
            f"<p><b>Step 2: price it.</b> {_par(w)} × {_p(e1)} + {_par(1 - w)} × {_p(e2)} = {_p(fair)}. Z earns {_p(ez)}.</p>")
    if form == "ingen-tre":
        riktig = "There is no arbitrage. P, Q and Z lie on one line."
        topp = max((e1, "P"), (e2, "Q"), (ez, "Z"))[1]
        bunn = min((e1, "P"), (e2, "Q"), (ez, "Z"))[1]
        feller = [
            (f"Buy Z. Sell a mix of {mix}.", "The mix has the right beta, but it earns exactly what Z earns. The trade gives nothing."),
            (f"Buy a mix of {mix}. Sell Z.", "The mix has the right beta, but it earns exactly what Z earns. The trade gives nothing."),
            (f"Buy {topp}. Sell the same amount of {bunn}.", f"{topp} earns more because it has more beta. The trade leaves you with factor risk."),
            (f"Buy a mix of {bytt}. Sell Z.", "The weights are swapped. The mix has another beta than Z, so the trade has factor risk."),
        ]
        kort = f"<p><b>No arbitrage.</b> A mix of {mix} has the beta of Z and earns {_p(fair)}, exactly what Z earns.</p>"
        full = (HVA_ENARB + steg
                + "<p><b>Step 3: compare.</b> They are equal, so there is nothing to trade.</p>"
                  f"<p><b>Check with the slope.</b> P against Q gives ({_pe(e1)} − {_pe(e2)})/({_et(b1)} − {_et(b2)}) = {_p(lam)} per unit of beta. Z against Q gives ({_pe(ez)} − {_pe(e2)})/({_et(bz)} − "
                  f"{_et(b2)}) = {_p((ez - e2) / (bz - b2))}. One line goes through all three. It starts at {_p(rf)}, so that must be the risk-free rate.</p>"
                  "<p><b>What about the highest return?</b> The portfolio that earns most also has the largest beta. That is pay for risk, not a bargain.</p>"
                  "<p><b>Remember:</b> three points, one line. You need no risk-free rate to check it.</p>")
        return sporsmal(q, _tekstalt(r, riktig, feller, fast=0), kort, full)
    kjopZ = gap > 0
    riktig = f"Buy Z. Sell a mix of {mix}." if kjopZ else f"Buy a mix of {mix}. Sell Z."
    feller = [
        (f"Buy a mix of {mix}. Sell Z." if kjopZ else f"Buy Z. Sell a mix of {mix}.", "The direction is reversed. The side you sell has the higher expected return."),
        (f"Buy Z. Sell a mix of {bytt}." if kjopZ else f"Buy a mix of {bytt}. Sell Z.", "The weights are swapped. The mix has another beta than Z, so the trade has factor risk."),
        ("There is no arbitrage. More beta gives more return.", "Z does not lie on the line through P and Q. A mix with the same beta earns something else."),
    ]
    kort = (f"<p><b>Z is too {'cheap' if kjopZ else 'expensive'}.</b> A mix of {mix} has the beta of Z and earns {_p(fair)}. Z earns {_p(ez)}. Buy the side that earns more: {_p(abs(gap))} for "
            "sure.</p>")
    full = (HVA_ENARB + steg
            + f"<p><b>Step 3: trade.</b> {riktig} The betas are equal, so the factor cancels. You keep {_p(max(ez, fair))} − {_p(min(ez, fair))} = {_p(abs(gap))} of the amount on each side.</p>"
              "<p><b>You need no risk-free rate.</b> Two portfolios fix the line. The third shows whether all of them can be right.</p>"
              "<p><b>What happens next.</b> Everybody makes the same trade. Prices move until the three lie on one line again.</p>" + husk)
    return sporsmal(q, _tekstalt(r, riktig, feller, fast=0), kort, full)


# ---------------------------------------------------------------------------
# apt-handel · Arbitrasjen ben for ben, med beløp
# ---------------------------------------------------------------------------
HVA_HANDEL = ("<p><b>What this is about.</b> An arbitrage has three marks: no money down, no risk and a sure profit. You get them by trading a mispriced portfolio against its copy. The copy "
              "needs the right betas and weights that sum to 1. The risk-free asset makes the sum work.</p>")


def _hand(deler):
    """[(10, 'Z'), (−15, 'P1'), (3, None)] → «Buy 10 Z, sell 15 P1, lend 3». None er risikofritt."""
    ut = []
    for x, n in deler:
        if x == 0:
            continue
        ut.append((("lend " if x > 0 else "borrow ") if n is None else ("buy " if x > 0 else "sell ")) + _et(abs(x), 2) + (f" {n}" if n else ""))
    s = ", ".join(ut)
    return s[0].upper() + s[1:]


@_fam("apt-handel", ["pfp-snu", "rf", "pfp-neg", "kopi", "ingen", "pfp", "rf", "lam", "kopi", "lam"], type="valg",
      tittel="Describe the arbitrage with amounts",
      hjelp=hjelp3(
          "A portfolio may be mispriced against its factor exposures. You choose the full set of positions that turns this into a sure profit.",
          "The copy holds β<sub>1</sub> in the pure portfolio for factor 1, β<sub>2</sub> in the one for factor 2 and 1 − β<sub>1</sub> − β<sub>2</sub> in the risk-free asset. The arbitrage is one "
          "side minus the other, so all amounts sum to zero. Not on the formula sheet.",
          "<p><b>Step 1: the fair return.</b> Risk-free rate plus beta times premium. If you see returns on pure factor portfolios, subtract the risk-free rate first.</p>"
          "<p><b>Step 2: the direction.</b> Buy the side with the higher expected return.</p>"
          "<p><b>Step 3: the copy in amounts.</b> Multiply each weight by the amount you trade. Turn all signs if the copy is sold.</p>"
          "<p><b>Step 4: check the sum.</b> What you buy and lend equals what you sell and borrow.</p>"
          "<p><b>Watch out:</b> selling a negative weight means buying.</p>"))
def _(r, form):
    navn = r.choice(["X", "Y", "Z"])
    husk = "<p><b>Remember:</b> all amounts sum to zero, all betas sum to zero and the expected returns do not.</p>"
    if form == "kopi":
        w = Fr(r.choice([20, 25, 30, 40, 60, 70, 75, 80]), 100)
        B = [tuple(Fr(x, 10) for x in p) for p in r.sample([(14, 4), (6, 12), (2, 8), (18, -2), (10, 14), (4, -4), (12, 2), (8, 16), (16, 6)], 2)]
        z = tuple(w * x + (1 - w) * y for x, y in zip(*B))
        rf, lam = Fr(r.choice([15, 20, 25, 30, 35, 40]), 1000), [Fr(x, 100) for x in r.sample([2, 3, 4, 5, 6, 7], 2)]
        E = [rf + _snitt(b, lam) for b in B]
        gap = Fr(r.choice([-10, -8, -6, -5, -4, 4, 5, 6, 8, 10]), 1000)
        fair = w * E[0] + (1 - w) * E[1]
        ez = fair + gap
        V = r.choice([10, 20, 30, 40, 50])
        d = 1 if gap > 0 else -1
        p, s = w * V, (1 - w) * V
        if (any(x == y for x, y in zip(*B)) or any((x * 100).denominator != 1 for x in z) or not all(Fr(1, 100) <= e <= Fr(18, 100) for e in E + [ez]) or abs(E[0] - E[1]) < Fr(2, 100)
                or p.denominator != 1 or s.denominator != 1 or (ez * 10000).denominator != 1 or p == s):
            raise Avvis("dårlig blanding")
        q = (f"<p>Returns follow a two-factor model. P, Q and {navn} are well diversified. P and Q are correctly priced. You do not know the risk-free rate.</p>"
             + _tabell("PQ" + navn, E + [ez], [B[0], B[1], z]) + f"<p>You want to trade {navn} for NOK {V} million. Which set of trades gives a sure profit? Amounts are in NOK million.</p>")
        riktig = _hand([(d * V, navn), (-d * p, "P"), (-d * s, "Q")])
        feller = [
            (_hand([(-d * V, navn), (d * p, "P"), (d * s, "Q")]), "The direction is reversed. The side you sell has the higher expected return."),
            (_hand([(d * V, navn), (-d * s, "P"), (-d * p, "Q")]), f"The amounts in P and Q are swapped. The mix does not have the betas of {navn}."),
            (_hand([(d * V, navn), (-d * Fr(V, 2), "P"), (-d * Fr(V, 2), "Q")]), f"An equal mix of P and Q does not have the betas of {navn}. Factor risk is left."),
            (_hand([(d * V, navn), (-d * V, "P"), (-d * V, "Q")]), "The amounts do not sum to zero. You trade twice as much on one side as on the other."),
        ]
        side = (navn, "the copy") if gap > 0 else ("the copy", navn)
        kort = (f"<p><b>{riktig}.</b> {_p(w)} in P and {_p(1 - w)} in Q has the betas of {navn} and earns {_p(fair)}. {navn} earns {_p(ez)}. The profit is {_p(abs(gap))} of NOK {V} million, or "
                f"{_nok(abs(gap) * V * 1_000_000)}.</p>")
        full = (HVA_HANDEL
                + f"<p><b>Step 1: the copy.</b> Factor 1: {_et(B[0][0])}w + {_par(B[1][0])}(1 − w) = {_et(z[0])} gives w = {_p(w)}. Factor 2 fits as well: {_et(w)} × {_par(B[0][1])} + {_et(1 - w)} × "
                  f"{_par(B[1][1])} = {_et(z[1])}.</p>"
                  f"<p><b>Step 2: the direction.</b> The copy earns {_et(w)} × {_p(E[0])} + {_et(1 - w)} × {_p(E[1])} = {_p(fair)} and {navn} earns {_p(ez)}. Buy {side[0]} and sell {side[1]}.</p>"
                  f"<p><b>Step 3: the amounts.</b> {_p(w)} of {V} is {_et(p)} in P and {_p(1 - w)} of {V} is {_et(s)} in Q. {riktig}.</p>"
                  f"<p><b>Step 4: check.</b> The amounts sum to zero, so you use no money of your own. The betas cancel. You earn {V} million × {_p(abs(gap))} = {_nok(abs(gap) * V * 1_000_000)}.</p>"
                  "<p><b>No risk-free position is needed here.</b> The two weights already sum to 1.</p>" + husk)
        return sporsmal(q, _tekstalt(r, riktig, feller, fast=2), kort, full)
    rf, lam, b, F_, fair, marked, gap = _handelssett(r, gap=Fr(0) if form == "ingen" else None)
    if form == "pfp-neg" and min(b) > 0 or form == "pfp-snu" and (gap < 0 or marked > rf + _snitt(b, F_)):
        raise Avvis("skal ha negativ beta, eller en handel som snur når avkastning brukes som premie")
    V = r.choice([10, 20, 30, 40, 50])
    d = 1 if gap > 0 else -1
    x1, x2, x0 = b[0] * V, b[1] * V, (1 - b[0] - b[1]) * V
    if any((x * 2).denominator != 1 for x in (x1, x2, x0)) or x0 == 0 or abs(x1) == abs(x2):
        raise Avvis("stygge beløp")
    if form == "lam":
        gitt = (f"The factor premiums are {_p(lam[0])} for factor 1 and {_p(lam[1])} for factor 2. P1 and P2 are the pure portfolios for the two factors and are correctly priced.")
    else:
        gitt = f"P1 is the pure portfolio for factor 1 and has an expected return of {_p(F_[0])}. P2 is the pure portfolio for factor 2 and has {_p(F_[1])}."
    q0 = (f"<p>Returns follow a two-factor model and the risk-free rate is {_p(rf)}. {gitt}</p>"
          f"<p>Portfolio {navn} is well diversified and has betas of {_et(b[0])} on factor 1 and {_et(b[1])} on factor 2. The market expects it to earn {_p(marked)}.</p>")
    riktig = _hand([(d * V, navn), (-d * x1, "P1"), (-d * x2, "P2"), (-d * x0, None)])
    snu = marked - rf - _snitt(b, F_)                        # retningen når avkastningen på de rene brukes som premie
    omv = "The direction is reversed. " + ("You may have used the returns on P1 and P2 as premiums." if form != "lam" and (snu > 0) != (gap > 0) else
                                           "The side you sell has the higher expected return.")
    steg12 = (HVA_HANDEL
              + ("<p><b>Step 1: the fair return.</b> " + (f"The premiums are {_p(F_[0])} − {_p(rf)} = {_p(lam[0])} and {_p(F_[1])} − {_p(rf)} = {_p(lam[1])}. " if form != "lam" else "")
                 + f"{_prisledd(rf, b, lam)} = {_p(fair)}. The market expects {_p(marked)}.</p>"))
    sum_ = (f"<p><b>The copy for NOK {V} million:</b> {_et(b[0])} × {V} = {_et(x1)} in P1, {_par(b[1])} × {V} = {_et(x2)} in P2 and the rest, {V} − {_par(x1)} − {_par(x2)} = {_et(x0)}, risk-free.</p>")
    if form == "ingen":
        riktig = f"No trade. {navn} is correctly priced."
        a = _hand([(V, navn), (-x1, "P1"), (-x2, "P2"), (-x0, None)])
        c = _hand([(-V, navn), (x1, "P1"), (x2, "P2"), (x0, None)])
        f_ = _hand([(V, navn), (-x1, "P1"), (-x2, "P2"), (x0, None)])
        lik = f"The hedge is right, but {navn} already earns what its betas deserve. The profit is zero."
        alt = [R(riktig), F(a, lik), F(c, lik), F(f_, f"The amounts do not sum to zero. {navn} is also correctly priced, so there is nothing to win.")]
        q = q0 + f"<p>You can trade {navn} for NOK {V} million. Which set of trades gives a sure profit? Amounts are in NOK million.</p>"
        kort = f"<p><b>{riktig}</b> The fair return is {_prisledd(rf, b, lam)} = {_p(fair)}, exactly what the market expects.</p>"
        full = (steg12
                + "<p><b>Step 2: compare.</b> They are equal. The portfolio lies where the no-arbitrage equation says it should.</p>" + sum_
                + f"<p><b>Step 3: test it anyway.</b> Buy {navn} and sell the copy. The betas cancel and the amounts sum to zero. The expected returns also cancel, so the trade earns nothing.</p>"
                  "<p><b>The trap here.</b> If you use the returns on P1 and P2 as premiums, the fair return comes out too high or too low and you see an arbitrage that is not there.</p>"
                  "<p><b>Remember:</b> always compute the fair return before you choose a side. Sometimes the answer is that nothing is wrong.</p>")
        return sporsmal(q, alt, kort, full)
    side = (navn, "the copy") if gap > 0 else ("the copy", navn)
    if form == "rf":
        belop = -d * x0
        ord_ = lambda x: ("Lend" if x > 0 else "Borrow") + " NOK" + NBSP + _mill(abs(x))
        riktig_r = ord_(belop)
        feller = [
            (ord_(-belop), "The sign is reversed. Look at the whole trade: what you buy and lend must equal what you sell and borrow."),
            ("Nothing. P1 and P2 are enough.", "The weights on P1 and P2 do not sum to 1. Without the risk-free leg the trade costs money or leaves money over."),
            (ord_(d * (b[0] + b[1]) * V) if b[0] + b[1] != 0 else None, "This is the amount in P1 and P2 together. The risk-free leg is what is missing up to the full amount."),
            (ord_(-d * (1 - abs(b[0]) - abs(b[1])) * V) if min(b) < 0 and abs(b[0]) + abs(b[1]) != 1 else None, "You lost the minus sign on a beta when you added the weights."),
            (ord_(d * V), f"This is the amount you trade in {navn}. The pure portfolios cover part of it."),
        ]
        q = q0 + (f"<p>You trade {navn} for NOK {V} million against a copy made of P1, P2 and the risk-free asset. What do you do with the risk-free asset in the arbitrage?</p>")
        kort = (f"<p><b>{riktig_r}.</b> The fair return is {_p(fair)} and the market expects {_p(marked)}, so buy {side[0]} and sell {side[1]}. The full trade is: {riktig[0].lower() + riktig[1:]}.</p>")
        full = (steg12
                + f"<p><b>Step 2: the direction.</b> Buy {side[0]} and sell {side[1]}.</p>" + sum_
                + f"<p><b>Step 3: the risk-free leg.</b> You {'sell' if d > 0 else 'buy'} the copy, so "
                + (f"its {_et(x0)} risk-free changes sign" if d > 0 else f"its {_et(x0)} risk-free keeps its sign") + f": <b>{riktig_r[0].lower() + riktig_r[1:].replace('NOK', 'NOK')}</b>.</p>"
                  f"<p><b>Step 4: check the sum.</b> {riktig}. What you buy and lend equals what you sell and borrow.</p>"
                  f"<p>The profit is {_p(abs(gap))} of NOK {V} million, or {_nok(abs(gap) * V * 1_000_000)}.</p>" + husk)
        return sporsmal(q, _tekstalt(r, riktig_r, feller, fast=2), kort, full)
    neg = [i for i in (0, 1) if b[i] < 0]
    ab = [abs(x1), abs(x2)]
    feller = [
        (_hand([(-d * V, navn), (d * x1, "P1"), (d * x2, "P2"), (d * x0, None)]), omv),
        (_hand([(d * V, navn), (-d * x1, "P1"), (-d * x2, "P2"), (d * x0, None)]), "The amounts do not sum to zero. The risk-free leg has the wrong sign."),
        (_hand([(d * V, navn), (-d * ab[0], "P1"), (-d * ab[1], "P2"), (-d * x0, None)]), f"You lost the minus sign on a beta. {navn} moves against that factor, so the hedge must go the "
                                                                                          "same way as " + navn + ".") if neg else None,
        (_hand([(d * V, navn), (-d * x2, "P1"), (-d * x1, "P2"), (-d * x0, None)]), f"The amounts in P1 and P2 are swapped. The copy does not have the betas of {navn}."),
        (_hand([(d * V, navn), (-d * x1, "P1"), (-d * x2, "P2")]), "The risk-free leg is missing. The amounts do not sum to zero, so the trade needs money or leaves money over."),
    ]
    q = q0 + f"<p>You want to trade {navn} for NOK {V} million. Which set of trades gives a sure profit? Amounts are in NOK million.</p>"
    kort = (f"<p><b>{riktig}.</b> The fair return is {_p(fair)} and the market expects {_p(marked)}, so {navn} is too {'cheap' if gap > 0 else 'expensive'}. The profit is {_p(abs(gap))} of NOK {V} "
            f"million, or {_nok(abs(gap) * V * 1_000_000)}.</p>")
    linjer = "<br>".join(f"Factor {i + 1}: {_par(d * V)} × {_par(b[i])} + {_par(-d * [x1, x2][i])} × 1 = 0" for i in (0, 1))
    full = (steg12
            + f"<p><b>Step 2: the direction.</b> Buy {side[0]} and sell {side[1]}.</p>" + sum_
            + f"<p><b>Step 3: all positions.</b> {riktig}. " + ("Selling the copy turns every sign in it.</p>" if d > 0 else "You buy the copy as it is.</p>")
            + f"<p><b>Step 4: check.</b><br>Amounts: {' + '.join(_par(x) for x in (d * V, -d * x1, -d * x2, -d * x0))} = 0<br>{linjer}</p>"
              f"<p><b>Profit.</b> {V} million × {_p(abs(gap))} = {_nok(abs(gap) * V * 1_000_000)}, whatever the factors do.</p>" + husk)
    return sporsmal(q, _tekstalt(r, riktig, feller, fast=2), kort, full)


# ---------------------------------------------------------------------------
# apt-regresjon · Lese en faktorregresjon
# ---------------------------------------------------------------------------
HVA_REG = ("<p><b>What this is about.</b> The regression splits the fund's return into parts. Each loading says how much of a known strategy the fund follows. Alpha is what is left when "
           "those strategies are paid for. The t-value tells you whether a number can be told apart from zero.</p>")
FOND = ["Heron", "Puffin", "Osprey", "Plover", "Curlew", "Dunlin", "Gannet", "Avocet"]
STIL = {"SMB": ("small firms", "big firms"), "HML": ("value stocks", "growth stocks"), "WML": ("recent winners", "recent losers")}
LANGT = {"SMB": "small minus big", "HML": "high minus low book-to-market", "WML": "winners minus losers"}


def _last(r, tegn):
    """Ladning og t-verdi. tegn: +1/−1 signifikant, 0 stor men ikke signifikant."""
    if tegn == 0:
        t = r.randrange(6, 18) / 10
        return r.randrange(24, 52) / 100 * r.choice([1, 1, -1]), t
    return tegn * r.randrange(16, 58) / 100, r.randrange(25, 78) / 10


def _celle(x, t, d=2):
    return f"{tall(x, d)} ({tall(abs(t) * (1 if x >= 0 else -1), 1)})"


@_fam("apt-regresjon", ["profil-HML", "velg-1", "borte-HML", "alfa", "profil-WML", "velg-2", "negativ-WML", "beta1", "blir-SMB", "profil-SMB"], type="tolkning",
      tittel="Read a factor regression",
      hjelp=hjelp3(
          "A fund's excess return is regressed on factor portfolios. You read what the fund leans on and whether anything is left for the manager.",
          "r − r<sub>f</sub> = α + β<sub>MKT</sub>(r<sub>M</sub> − r<sub>f</sub>) + β<sub>SMB</sub>SMB + β<sub>HML</sub>HML + β<sub>WML</sub>WML + e. SMB is small minus big, HML is high minus "
          "low book-to-market and WML is winners minus losers. t = (estimate − the value you test)/standard error.",
          "<p><b>Step 1: the t-values first.</b> Skip every loading that cannot be told apart from zero, even if it looks large.</p>"
          "<p><b>Step 2: the signs.</b> A positive loading leans on the first group in the factor name. A negative one leans on the second group. High book-to-market means value.</p>"
          "<p><b>Step 3: alpha last.</b> It is pay beyond the factors in the model. Compare models: an alpha that disappears when a factor is added was pay for that factor.</p>"
          "<p><b>Watch out:</b> alpha depends on the model. A missing factor ends up in it.</p>"))
def _(r, form):
    fond = r.choice(FOND)
    regel = "Treat a t-value above 2 in absolute value as significant."
    form, _s, valg = form.partition("-")
    if form == "profil":
        fak = ["SMB", "HML", "WML"]
        tegn = [0 if f == valg else {"HML": {"SMB": -1, "WML": 1}, "WML": {"SMB": 1, "HML": -1}, "SMB": {"HML": 1, "WML": -1}}[valg][f] for f in fak]
        last = {f: _last(r, t) for f, t in zip(fak, tegn)}
        at = {"HML": 0, "WML": 1, "SMB": -1}[valg]
        a, ta = (r.randrange(8, 26) / 100, r.randrange(5, 17) / 10) if at == 0 else (at * r.randrange(18, 38) / 100, r.randrange(23, 41) / 10)
        m, tm = r.randrange(82, 122) / 100, r.randrange(180, 340) / 10
        sig = [f for f, t in zip(fak, tegn) if t]
        nul = fak[tegn.index(0)]
        navn = lambda f, t: STIL[f][0 if t > 0 else 1]
        d = dict(zip(fak, tegn))
        alfa = {0: "No significant alpha.", 1: "Positive alpha.", -1: "Negative alpha."}
        lag = lambda xs, al: f"Leans on {_og(xs)}. {alfa[al]}"
        ekte = [navn(f, d[f]) for f in sig]
        riktig = lag(ekte, at)
        snu = r.choice(sig)
        annen = sig[1 - sig.index(snu)]
        feller = [
            (lag([navn(f, -d[f] if f == snu else d[f]) for f in sig], at), f"The sign on {snu} is read the wrong way. {snu} is {LANGT[snu]}, so a {'positive' if d[snu] > 0 else 'negative'} loading "
                                                                            f"means {navn(snu, d[snu])}."),
            (lag([navn(f, d[f] or (1 if last[f][0] > 0 else -1)) for f in fak], at), f"The loading on {nul} looks large, but its t-value is below 2. You cannot say that the fund leans on it."),
            (lag(ekte, 1 if at <= 0 else 0), "The t-value of alpha is below 2 in absolute value, so you cannot tell it apart from zero." if at == 0 else
             ("Alpha is significant but the sign is negative. The fund loses value against the factors." if at < 0 else "The t-value of alpha is above 2, so it counts.")),
            (lag([navn(f, -d[f] if f == annen else d[f]) for f in sig], at), f"The sign on {annen} is read the wrong way. {annen} is {LANGT[annen]}, so a "
                                                                              f"{'positive' if d[annen] > 0 else 'negative'} loading means {navn(annen, d[annen])}."),
        ]
        rader = [("Alpha, % per month", a, ta), ("MKT", m, tm)] + [(f, *last[f]) for f in fak]
        tab = ('<table class="data"><thead><tr><th></th><th class="n">Estimate</th><th class="n">t-value</th></tr></thead><tbody>'
               + "".join(f'<tr><td>{n}</td><td class="n">{tall(x, 2)}</td><td class="n">{tall(abs(t) * (1 if x >= 0 else -1), 1)}</td></tr>' for n, x, t in rader) + "</tbody></table>")
        q = (f"<p>You regress the monthly excess returns of the fund {fond} on the market and three style factors. {regel}</p>" + tab + "<p>Which description fits the fund?</p>")
        kort = (f"<p><b>{riktig}</b> " + f"{_og(sig)} have t-values above 2 in absolute value. {nul} does not, even though the loading of {tall(last[nul][0], 2)} looks large.</p>")
        linjer = "".join(
            f"<li><b>{f}</b> ({LANGT[f]}): {tall(last[f][0], 2)} with t = {tall(abs(last[f][1]) * (1 if last[f][0] >= 0 else -1), 1)}. "
            + (f"Significant and {'positive' if d[f] > 0 else 'negative'}: {navn(f, d[f])}." if d[f] else "Not significant. You say nothing about it.") + "</li>" for f in fak)
        full = (HVA_REG + "<p><b>Step 1: the market.</b> A loading of " + tall(m, 2) + " with a very high t-value. Almost every stock fund has that, so it does not separate this fund from others.</p>"
                + f"<p><b>Step 2: the style factors.</b></p><ul>{linjer}</ul>"
                + f"<p><b>Step 3: alpha.</b> {tall(a, 2)}% per month is about {tall(a * 12, 1)}% per year, with t = {tall(abs(ta) * (1 if a >= 0 else -1), 1)}. "
                + {0: "It is not significant. You cannot rule out that the true alpha is zero, so there is no evidence of skill.",
                   1: "It is significant. Either the manager adds value or the model misses a factor that the fund is paid for.",
                   -1: "It is significant and negative. You could get the same exposures cheaper by buying the factors."}[at] + "</p>"
                + "<p><b>Remember:</b> t-value first, sign second, size last.</p>")
        return sporsmal(q, _tekstalt(r, riktig, feller, fast=3), kort, full)
    if form == "velg":
        navn4 = r.sample(FOND, 4)
        onske = dict(zip(("SMB", "HML", "WML"), {"1": (1, -1, 1), "2": (-1, -1, 1)}[valg]))
        vil = _og([STIL[f][0 if t > 0 else 1] for f, t in onske.items()])
        kol = {}
        for n in navn4:
            kol[n] = {f: _last(r, t) for f, t in onske.items()}
            kol[n]["A"] = (r.randrange(18, 36) / 100, r.randrange(23, 40) / 10)
            kol[n]["M"] = (r.randrange(85, 118) / 100, r.randrange(180, 340) / 10)
        god, feil_t, feil_s, feil_a = navn4
        ft, fs_ = r.sample(["SMB", "HML", "WML"], 2)
        kol[feil_t][ft] = (onske[ft] * r.randrange(30, 55) / 100, r.randrange(6, 17) / 10)
        x, t = kol[feil_s][fs_]
        kol[feil_s][fs_] = (-x, t)
        kol[feil_a]["A"] = (r.randrange(20, 32) / 100, r.randrange(7, 17) / 10)
        vis_ = sorted(navn4)
        navnrad = {"A": "Alpha, % per month", "M": "MKT", "SMB": "SMB", "HML": "HML", "WML": "WML"}
        tab = ('<table class="data"><thead><tr><th></th>' + "".join(f'<th class="n">{n}</th>' for n in vis_) + "</tr></thead><tbody>"
               + "".join(f"<tr><td>{navnrad[f]}</td>" + "".join(f'<td class="n">{_celle(*kol[n][f])}</td>' for n in vis_) + "</tr>" for f in ("A", "M", "SMB", "HML", "WML")) + "</tbody></table>")
        kunde = r.choice(["Ingrid", "Omar", "Sofie", "Leah", "Jonas", "Amira"])
        q = (f"<p>{kunde} wants a stock fund that leans on {vil}. The fund must also have a positive alpha. {regel} The table shows estimates with t-values in brackets.</p>" + tab
             + f"<p>Which fund fits?</p>")
        alt = [R(god),
               F(feil_t, f"The loading on {ft} has the right sign and looks large, but the t-value is below 2. The exposure is not established."),
               F(feil_s, f"The loading on {fs_} has the wrong sign. {fs_} is {LANGT[fs_]}, so this fund leans on {STIL[fs_][1 if onske[fs_] > 0 else 0]}."),
               F(feil_a, "All loadings fit, but the t-value of alpha is below 2. You cannot tell the alpha apart from zero.")]
        krav = "".join(f"<li>{STIL[f][0 if t > 0 else 1][0].upper() + STIL[f][0 if t > 0 else 1][1:]}: {f} must be significant and {'positive' if t > 0 else 'negative'}.</li>" for f, t in onske.items())
        kort = (f"<p><b>{god}.</b> It is the only fund where all three loadings have the right sign and a t-value above 2, together with a significant positive alpha.</p>")
        full = (HVA_REG + f"<p><b>Step 1: turn the wish into signs.</b></p><ul>{krav}<li>Alpha must be significant and positive.</li></ul>"
                + f"<p><b>Step 2: strike out.</b></p><ul><li><b>{feil_s}</b> has {_celle(*kol[feil_s][fs_])} on {fs_}. That is the wrong sign.</li>"
                  f"<li><b>{feil_t}</b> has {_celle(*kol[feil_t][ft])} on {ft}. The t-value is too low.</li>"
                  f"<li><b>{feil_a}</b> has an alpha of {_celle(*kol[feil_a]['A'])}. It is not significant.</li></ul>"
                + f"<p><b>Step 3: check the one that is left.</b> {god}: SMB {_celle(*kol[god]['SMB'])}, HML {_celle(*kol[god]['HML'])}, WML {_celle(*kol[god]['WML'])} and alpha {_celle(*kol[god]['A'])}. Everything "
                  "fits.</p>"
                  "<p><b>A word on alpha.</b> A positive alpha is measured on past returns. It may also be pay for a factor the model leaves out.</p>"
                  "<p><b>Remember:</b> check the t-value before the size. The exam hides one fund that looks right with a t-value close to zero.</p>")
        return sporsmal(q, alt, kort, full)
    if form == "alfa":
        m = {"MKT": r.randrange(45, 80, 5) / 100, "SMB": r.randrange(10, 35, 5) / 100, "HML": r.randrange(15, 40, 5) / 100, "WML": r.randrange(40, 75, 5) / 100}
        b = {"MKT": r.randrange(8, 13) / 10, "SMB": r.choice([-4, -3, 2, 3, 5, 6]) / 10, "HML": r.choice([-5, -4, -2, 3, 4, 6]) / 10, "WML": r.choice([-3, -2, 2, 3, 4]) / 10}
        if min(b.values()) > 0:
            raise Avvis("skal ha en negativ ladning")
        a = r.choice([-20, -15, -12, -8, 8, 12, 15, 20, 25]) / 100
        deler = sum(b[f] * m[f] for f in m)
        snitt = deler + a
        if snitt < 0.2:
            raise Avvis("for lav avkastning")
        P = lambda v: _et(v, 3) + "%"
        q = (f"<p>Over ten years the fund {fond} earned {P(snitt)} per month on average above the risk-free rate. The table shows its loadings and the average monthly return on each factor.</p>"
             '<table class="data"><thead><tr><th>Factor</th><th class="n">Loading</th><th class="n">Average per month</th></tr></thead><tbody>'
             + "".join(f'<tr><td>{f}</td><td class="n">{tall(b[f], 1)}</td><td class="n">{tall(m[f], 2)}%</td></tr>' for f in m) + "</tbody></table><p>What is the fund's alpha per month?</p>")
        alt = _alt(r, a / 100, lambda v: P(v * 100), [
            ((snitt - b["MKT"] * m["MKT"]) / 100, "You corrected for the market only. The style factors also paid the fund."),
            ((snitt - sum(abs(b[f]) * m[f] for f in m)) / 100, "You counted a negative loading with a plus sign."),
            (deler / 100, "This is what the factors paid. Alpha is what is left of the return."),
            (-a / 100, "The sign is reversed. Alpha is the return minus the pay for the factors."),
            ((snitt - m["MKT"]) / 100, "You compared with the market return. Use the loadings on all factors."),
            ((snitt - sum(m.values())) / 100, "You used a loading of 1 on every factor."),
        ], fast=1, avst=0.0002)
        reg = " + ".join(f"{_par(b[f])} × {_et(m[f])}" for f in m)
        kort = f"<p><b>{P(a)}.</b> The factors paid {reg} = {_et(deler)}. The fund earned {_et(snitt)}, so alpha is {_et(snitt)} − {_et(deler)} = {_et(a)}% per month.</p>"
        full = (HVA_REG
                + "<p><b>Step 1: the equation in averages.</b> The error term is zero on average. So average excess return = α + the sum of loading times average factor return.</p>"
                  f"<p><b>Step 2: the pay for the factors.</b> {reg} = {_et(deler)}% per month.</p>"
                  f"<p><b>Step 3: what is left.</b> α = {_et(snitt)} − {_et(deler)} = <b>{P(a)}</b> per month, about {_et(a * 12, 1)}% per year.</p>"
                + ("<p><b>What it says.</b> The fund earned more than a mix of cheap factor portfolios with the same loadings. You still need the t-value before you call it skill.</p>" if a > 0 else
                   "<p><b>What it says.</b> The fund looks fine on its own, but a mix of factor portfolios with the same loadings earned more. The manager did not add anything.</p>")
                + "<p><b>Remember:</b> alpha is measured against all the factors in the model, not against the market alone.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(skala=100, enhet="%", rel=0.002, abs=0.0026))
    if form == "beta1":
        b, se = r.choice([(1.24, 0.08), (0.79, 0.07), (1.18, 0.12), (0.88, 0.04), (1.35, 0.14), (0.82, 0.12), (1.15, 0.05)])
        t = (b - 1) / se
        sig = abs(t) > 2
        q = (f"<p>A regression gives the fund {fond} a market beta of {tall(b, 2)} with a standard error of {tall(se, 2)}. The manager claims that the fund has the same market risk as the market itself.</p>"
             "<p>What is the t-value for the test of this claim?</p>")
        alt = _alt(r, t, lambda v: _et(v, 3), [
            (b / se, "This tests whether beta is zero. The claim is that beta is 1."),
            (b - 1, "This is the distance from 1. Divide it by the standard error."),
            (-t, "The sign is reversed. Take the estimate minus the value you test."),
            ((b - 1) / se ** 2, "You divided by the squared standard error."),
            (1 / se, "You left out the estimate."),
        ], avst=0.02)
        kort = f"<p><b>{_et(t, 3)}.</b> t = ({tall(b, 2)} − 1)/{tall(se, 2)}. {'Above' if sig else 'Below'} 2 in absolute value, so the claim is {'rejected' if sig else 'not rejected'}.</p>"
        full = (HVA_REG
                + "<p><b>Step 1: what is the claim?</b> The same market risk as the market means a beta of 1. A regression printout usually shows the t-value for a beta of zero, which answers another question.</p>"
                  f"<p><b>Step 2: the test.</b> t = (estimate − claimed value)/standard error = ({tall(b, 2)} − 1)/{tall(se, 2)} = {_et(b - 1)}/{tall(se, 2)} = <b>{_et(t, 3)}</b>.</p>"
                  f"<p><b>Step 3: read it.</b> " + (f"The absolute value is above 2. Beta is significantly {'higher' if t > 0 else 'lower'} than 1, so the claim does not hold.</p>" if sig else
                                                       "The absolute value is below 2. You cannot tell beta apart from 1, so the claim may hold. That is not proof that it does.</p>")
                + "<p>For alpha and the style factors you test against zero. There the printed t-value is the right one.</p>"
                  "<p><b>Remember:</b> subtract the value in the claim first. Only then divide by the standard error.</p>")
        return sporsmal(q, alt, kort, full, tall=tallsvar(rel=0.002, abs=0.006))
    # to modeller for samme fond
    f = valg
    slag = {"SMB": "small-firm", "WML": "momentum", "HML": "value"}[f]
    kjoper = {"SMB": "small firms", "WML": "recent winners", "HML": "value stocks"}[f]
    b2 = r.randrange(50, 76) / 100, r.randrange(45, 90) / 10
    m1, m2 = (r.randrange(95, 118) / 100, r.randrange(180, 260) / 10), (r.randrange(90, 110) / 100, r.randrange(220, 320) / 10)
    if form == "borte":
        a1, a2 = (r.randrange(22, 33) / 100, r.randrange(25, 42) / 10), (r.choice([-1, 1]) * r.randrange(2, 7) / 100, r.randrange(2, 9) / 10)
    elif form == "blir":
        a1, a2 = (r.randrange(32, 42) / 100, r.randrange(34, 48) / 10), (r.randrange(20, 28) / 100, r.randrange(23, 32) / 10)
    else:
        a1, a2 = (r.randrange(3, 8) / 100, r.randrange(3, 9) / 10), (-r.randrange(20, 32) / 100, r.randrange(26, 42) / 10)
    tab = ('<table class="data"><thead><tr><th></th><th class="n">Model 1</th><th class="n">Model 2</th></tr></thead><tbody>'
           f'<tr><td>Alpha, % per month</td><td class="n">{_celle(*a1)}</td><td class="n">{_celle(*a2)}</td></tr><tr><td>MKT</td><td class="n">{_celle(*m1)}</td><td class="n">{_celle(*m2)}</td></tr>'
           f'<tr><td>{f}</td><td class="n"></td><td class="n">{_celle(*b2)}</td></tr></tbody></table>')
    q = (f"<p>You run two regressions of the monthly excess returns of the fund {fond}. Both use the same ten years. The t-values are in brackets. {regel}</p>" + tab
         + "<p>What do the two regressions tell you together?</p>")
    steg = (f"<p><b>Step 1: model 1.</b> Alpha is {_celle(*a1)}. " + ("It is significant, so the fund seems to beat the market." if a1[1] > 2 else "It is not significant. The fund looks neutral.") + "</p>"
            f"<p><b>Step 2: the new factor.</b> The loading on {f} is {_celle(*b2)}. {f} is {LANGT[f]}, so the fund buys {kjoper}.</p>"
            f"<p><b>Step 3: model 2.</b> Alpha is {_celle(*a2)}. " + {"borte": "It is no longer significant.", "blir": "It is smaller but still significant.", "negativ": "It is significant and negative."}[form] + "</p>")
    if form == "borte":
        riktig = f"The first alpha was pay for the {slag} exposure, not for skill."
        feller = [
            ("The manager has skill, since the first alpha is significant.", "The first model leaves out a factor that the fund leans on. The pay for it then lands in alpha."),
            ("The manager had skill at first and lost it later.", "Both regressions use the same ten years. Only the model has changed."),
            (f"The second model is wrong, since the fund does not follow {f}.", f"The loading on {f} has a t-value far above 2. The fund clearly follows it."),
        ]
        kort = f"<p><b>{riktig}</b> Alpha disappears once {f} is in the model. What looked like skill was the average return on {kjoper}.</p>"
        slutt = (f"<p><b>What it means.</b> {kjoper[0].upper() + kjoper[1:]} have earned more on average. A fund that holds them gets that pay. Model 1 has no place for it, so it ends up in alpha. You could buy the "
                 "same exposure in a cheap index fund.</p><p><b>Remember:</b> an alpha is only as good as the model behind it.</p>")
    elif form == "blir":
        riktig = "Alpha survives. The manager adds value, or a factor is still missing."
        feller = [
            ("Alpha survives. That proves that the manager has skill.", "It is one of two explanations. The model may still miss a factor that pays the fund."),
            (f"Alpha is pay for the {slag} exposure, since it fell.", f"The pay for that exposure is now in the {f} term. Alpha is what is left after it."),
            ("Alpha is noise, since it is smaller in the second model.", "It is smaller, but the t-value is still above 2."),
        ]
        kort = f"<p><b>{riktig}</b> Part of the first alpha was pay for {kjoper}. The rest is still significant. One regression cannot tell which of the two explanations is true.</p>"
        slutt = (f"<p><b>What it means.</b> {f} explains part of the first alpha. Something remains. It can be skill. It can also be pay for a risk that neither model contains, such as poor liquidity.</p>"
                 "<p><b>What you would do next.</b> Add more factors and check whether alpha holds.</p><p><b>Remember:</b> a significant alpha has two explanations. Name both on the exam.</p>")
    else:
        riktig = f"The fund was paid for its {slag} exposure and lost value beyond it."
        feller = [
            ("The fund is neutral, since the first alpha is not significant.", "The first model misses a factor. Good pay for that exposure hid a poor result."),
            ("The fund turned bad in the second half of the period.", "Both regressions use the same ten years. Only the model has changed."),
            (f"The fund loses money on its {slag} exposure.", f"The loading on {f} gives what the exposure adds. The loss lies in alpha, which is what remains after it."),
        ]
        kort = f"<p><b>{riktig}</b> Buying {kjoper} covered up the loss in model 1. With {f} in the model alpha is significantly negative.</p>"
        slutt = (f"<p><b>What it means.</b> The fund looked average because two things cancelled: good pay for holding {kjoper} and a loss from everything else, such as fees and trading. Someone who wants the exposure can buy "
                 "it without that loss.</p><p><b>Remember:</b> a flat alpha in a small model can hide a negative one in a better model.</p>")
    return sporsmal(q, _tekstalt(r, riktig, feller, fast=0), kort, HVA_REG + steg + slutt)


# ---------------------------------------------------------------------------
# STATISKE · enkeltaksje mot veldiversifisert portefølje
# ---------------------------------------------------------------------------
H_ENKEL = hjelp3(
    "The question is about what the APT can say about one stock and what it can say about a well-diversified portfolio. Think about which risk is left when the factors are "
    "hedged.",
    "r<sub>i</sub> = E(r<sub>i</sub>) + Σ β<sub>ij</sub>F<sub>j</sub> + e<sub>i</sub>. A trade against a copy with the same betas removes the F terms. The term e<sub>i</sub> is zero for a "
    "well-diversified portfolio and not for a stock.",
    "<p><b>Step 1: set up the trade.</b> Buy one side and sell a copy with the same betas. The factor terms cancel.</p>"
    "<p><b>Step 2: ask what is left.</b> Look at the last term in the return equation for each side.</p>"
    "<p><b>Step 3: decide whether the profit is certain.</b> The argument behind the APT needs a trade without any risk.</p>"
    "<p><b>Watch out:</b> risk that nobody is paid for is still risk for the one who holds the trade.</p>")

statisk("apt-enkeltaksje-s01", tema="apt", type="begrep", hjelp=H_ENKEL,
        q="<p>Well-diversified portfolios show that the risk-free rate is 3% and that the factor premiums are 4% and 6%. The stock of Orevo has betas of 0.5 and 1.5 on the two factors. What must "
          "its expected return be if there is no arbitrage?</p>",
        alternativer=[
            R("It cannot be determined from this information"),
            F("14%, the risk-free rate plus beta times premium for each factor", "This would be right for a well-diversified portfolio with these betas. A stock also has firm-specific risk, so a "
              "different return cannot be exploited without risk."),
            F("More than 14%, since the stock also has firm-specific risk", "Firm-specific risk disappears in a diversified portfolio, so it is not paid. The no-arbitrage argument gives no lower limit "
              "either."),
            F("3%, since firm-specific risk is not paid", "It is true that firm-specific risk is not paid. The stock also has exposure to two factors that are."),
        ],
        kort="<p><b>The APT cannot say.</b> The equation E(r) = r<sub>f</sub> + Σβλ is exact only for well-diversified portfolios. One stock can deviate from it, since nobody can turn the deviation "
             "into a sure profit.</p>",
        full="<p><b>Why the equation holds for portfolios.</b> If a well-diversified portfolio earns too much for its betas, you buy it and sell a copy. The factors cancel, there is no other risk and "
             "the gap is certain. Many investors do this until the gap is gone.</p>"
             "<p><b>What changes with one stock.</b> The same trade leaves you with the company's own news: a lost contract, a new product, a lawsuit. The gap is then no longer certain. No arbitrage "
             "forces the price into line.</p>"
             "<p><b>What you may say.</b> 3% + 0.5 × 4% + 1.5 × 6% = 14% is a reasonable guess. Most stocks must lie close to it, or you could combine the ones that do not. But for one given stock the "
             "answer is that it cannot be determined.</p>"
             "<p><b>On the exam.</b> This was a question of its own in autumn 2026. The answer was no, with this reason.</p>"
             "<p><b>Remember:</b> check whether the text says stock or well-diversified portfolio before you use the equation.</p>")

statisk("apt-enkeltaksje-s02", tema="apt", type="paastand", hjelp=H_ENKEL,
        q="<p>Portfolio W is well diversified. The stock S has exactly the same betas as W on every factor. Which claim follows from the APT?</p>",
        alternativer=[
            R("The betas pin down the expected return of W, but not that of S"),
            F("W and S must have the same expected return, since they have the same betas", "They have the same factor risk. S also has risk of its own, so a gap between them cannot be locked in."),
            F("S must have a higher expected return than W, since it has more risk", "The extra risk in S can be diversified away. Nobody pays you for carrying it."),
            F("Neither can be determined without the market portfolio", "That is the CAPM way of thinking. The APT needs only the factor model and no arbitrage."),
        ],
        kort="<p><b>Only W is pinned down.</b> A gap between W and other well-diversified portfolios is an arbitrage. A gap in S is not, since a trade in S carries the firm's own risk.</p>",
        full="<p><b>Two kinds of risk.</b> Both W and S move with the factors in the same way. On top of that S moves with news about one company. In W such news is spread over so many stocks that it "
             "disappears.</p>"
             "<p><b>Why it matters for pricing.</b> The APT builds on a threat: if a price is wrong, somebody earns a sure profit until it is right. The threat works for W. For S it does not, since "
             "the trade can lose money.</p>"
             "<p><b>A common mix-up.</b> More total risk does not mean more pay. Firm-specific risk costs nothing to remove, so it earns nothing. Therefore you cannot claim that S must earn more.</p>"
             "<p><b>Remember:</b> same betas and well diversified gives the same expected return. Same betas alone does not.</p>")

statisk("apt-enkeltaksje-s03", tema="apt", type="tolkning", hjelp=H_ENKEL,
        q="<p>The stock of Lumeno is expected to earn two percentage points more than a portfolio copy with the same factor betas. You buy the stock and sell the copy for the same amount. Which risk is "
          "left?</p>",
        alternativer=[
            F("None: the factor exposures cancel and the gap is certain", "The factor exposures do cancel. The company's own news does not, since the copy is well diversified and has nothing to set "
              "against it."),
            F("Factor risk, since the weights in the copy differ from the stock", "The weights do not matter. The copy has the same betas, so the factors hit both sides equally."),
            R("The risk that something happens to the company itself"),
            F("Interest rate risk on the money you borrow", "The two sides have the same amount, so you borrow nothing net. The risk-free rate is also known in advance."),
        ],
        kort="<p><b>The firm-specific risk.</b> The return on the trade is the gap plus e, the news about Lumeno. The gap is two points on average, but e can easily be minus thirty.</p>",
        full="<p><b>Write down the two sides.</b> The stock earns its expected return, the factor effects and e. The copy earns its expected return and the same factor effects. Subtract and you get the "
             "gap in expected return plus e.</p>"
             "<p><b>How large is e?</b> A single stock can easily have firm-specific volatility of 30% per year. Against that a gap of 2% is small. In a bad year you lose far more than you hoped to earn.</p>"
             "<p><b>Is it a good trade?</b> It may be, as a small part of a portfolio with many such trades. It is not an arbitrage, since the profit is not sure.</p>"
             "<p><b>Remember:</b> hedging the betas removes the factors and nothing else.</p>")

statisk("apt-enkeltaksje-s04", tema="apt", type="begrep", hjelp=H_ENKEL,
        q="<p>Two well-diversified portfolios have the same factor betas but different expected returns. You buy one and sell the other. Why is the profit riskless?</p>",
        alternativer=[
            F("A well-diversified portfolio has no risk", "It still has factor risk. A broad stock portfolio falls when the whole economy does."),
            R("Equal betas cancel the factors and diversification has already removed the rest"),
            F("The factors have an expected value of zero, so they do not matter", "A surprise is zero on average, but not in each year. It is the equal betas that make it harmless."),
            F("Short selling protects you when prices fall", "A short position alone loses money when prices rise. It only helps because the other side moves with it."),
        ],
        kort="<p><b>Two sources of risk, both gone.</b> The factor terms cancel because the betas are equal. The firm-specific terms are zero because both portfolios are well diversified.</p>",
        full="<p><b>Start with the return equation.</b> A return has three parts: the expected return, the factor effects and the firm-specific news. The first part is known. The other two are risk.</p>"
             "<p><b>The factor effects.</b> Beta times surprise is the same number for both portfolios. You own it on one side and owe it on the other.</p>"
             "<p><b>The firm-specific news.</b> In a portfolio of very many stocks, good and bad news even out. This part is zero on both sides.</p>"
             "<p><b>What is left?</b> The difference in expected return. It is known today, so the profit is certain. This is why all well-diversified portfolios with the same betas must have the same "
             "expected return.</p>"
             "<p><b>Remember:</b> the hedge takes care of the factors. Diversification takes care of the firms. You need both.</p>")

statisk("apt-enkeltaksje-s05", tema="apt", type="tolkning", hjelp=H_ENKEL,
        q="<p>You find not one but three hundred unrelated stocks that all seem to earn more than copies with the same betas. You buy a little of each and sell the copies. How does this differ from the "
          "trade in one stock?</p>",
        alternativer=[
            F("Not at all: the APT says nothing about stocks", "It says nothing certain about one given stock. Many deviations in the same direction can be put together into a portfolio."),
            F("It is riskier, since there are more stocks that can go wrong", "There are more pieces, but each of them is small and their news is unrelated. The risk per krone falls."),
            F("The factors no longer matter when there are so many stocks", "They matter for all three hundred at the same time. They are removed by the sale of the copies, not by the number of stocks."),
            R("Their own news evens out, so the trade comes close to an arbitrage"),
        ],
        kort="<p><b>The many small risks even out.</b> The stocks form a well-diversified portfolio that lies off the line. Therefore only a few stocks can deviate much from the APT at the same time.</p>",
        full="<p><b>One stock.</b> You earn the gap plus the news about one company. The news is much larger than the gap.</p>"
             "<p><b>Three hundred stocks.</b> You earn the average gap plus the average of three hundred unrelated pieces of news. With equal amounts and a volatility of 30% each, the volatility of the "
             "average is 30%/√300 = 1.732%. The gap is still there and the risk is almost gone.</p>"
             "<p><b>What follows for pricing.</b> If many stocks deviated, there would be an arbitrage. So the APT equation must hold approximately for nearly all stocks. It can still fail for a few and "
             "you cannot tell which.</p>"
             "<p><b>Remember:</b> exact for well-diversified portfolios, approximately right for most stocks, no promise for one given stock.</p>")


# ---------------------------------------------------------------------------
# STATISKE · APT mot CAPM
# ---------------------------------------------------------------------------
H_CAPM = hjelp3(
    "Both models link expected return to beta. The question asks what separates them. Think about what each model has to assume about investors and markets.",
    "CAPM: E(r<sub>i</sub>) = r<sub>f</sub> + β<sub>i</sub>[E(r<sub>M</sub>) − r<sub>f</sub>]. APT: E(r<sub>i</sub>) = r<sub>f</sub> + Σ β<sub>ij</sub>λ<sub>j</sub>. The first comes from all investors "
    "choosing portfolios by mean and variance. The second comes from traders who exploit price gaps.",
    "<p><b>Step 1: where does the equation come from?</b> Ask who enforces it in each model.</p>"
    "<p><b>Step 2: what do you need to observe?</b> One model points to one specific portfolio.</p>"
    "<p><b>Step 3: how far does it reach?</b> One model covers every asset. The other needs that small risks have been removed first.</p>"
    "<p><b>Watch out:</b> neither model pays for risk that you can diversify away.</p>")

statisk("apt-capm-s01", tema="apt", type="begrep", hjelp=H_CAPM,
        q="<p>Which of these does the pricing equation in the APT build on?</p>",
        alternativer=[
            F("All investors choose portfolios by mean and variance", "This is an assumption in the CAPM. The APT does not say how investors in general behave."),
            F("All investors hold the market portfolio", "This is a result in the CAPM. In the APT nobody has to hold any given portfolio."),
            R("Returns follow a factor model and there is no arbitrage"),
            F("The market index is the only factor", "The APT allows several factors and does not say what they are."),
        ],
        kort="<p><b>A factor model and no arbitrage.</b> It takes only a few alert traders to remove price gaps between well-diversified portfolios. How all others behave does not matter. Enough stocks to "
             "diversify is also needed.</p>",
        full="<p><b>What the APT needs.</b> First, returns are driven by a few common factors plus firm-specific news. Second, there are enough stocks to diversify the news away. Third, arbitrage "
             "opportunities do not last.</p>"
             "<p><b>What the CAPM needs.</b> All investors look only at mean and variance, plan for the same single period and agree on all expected returns, volatilities and correlations. There are no taxes "
             "or trading costs. Then all of them hold the same risky portfolio.</p>"
             "<p><b>Why the APT is seen as the milder theory.</b> A few big traders are enough to enforce it. The CAPM needs everybody to behave as the model says.</p>"
             "<p><b>What you pay for it.</b> The APT does not tell you which factors matter or how large the premiums are.</p>"
             "<p><b>Remember:</b> the CAPM is about equilibrium, the APT about the absence of free lunches.</p>")

statisk("apt-capm-s02", tema="apt", type="begrep", hjelp=H_CAPM,
        q="<p>Nobody can observe the true market portfolio, with all houses, private firms and human capital in it. Why is this a smaller problem for the APT than for the CAPM?</p>",
        alternativer=[
            R("The APT can use any well-diversified portfolio as its benchmark"),
            F("The APT has no benchmark, since it does not use beta", "The APT uses betas too, one for each factor. It also needs portfolios to measure the premiums with."),
            F("The APT uses the stock index, which is the true market portfolio", "A stock index is not the true market portfolio. The point is that the APT does not need it to be."),
            F("The APT holds even if no portfolio is well diversified", "It is the other way round. Without well-diversified portfolios the argument breaks down."),
        ],
        kort="<p><b>Any well-diversified portfolio will do.</b> All of them must lie on the same line, so each can price the others. The CAPM points to one specific portfolio that nobody can see.</p>",
        full="<p><b>The CAPM problem.</b> The model says that beta must be measured against the portfolio of all risky assets. A stock index is only a piece of it. If a test fails, you do not know whether "
             "the model is wrong or whether the index was a bad stand-in.</p>"
             "<p><b>The APT way out.</b> The no-arbitrage argument compares well-diversified portfolios with each other. None of them has a special role. A broad stock index is well diversified, so it can "
             "serve as a benchmark for the others.</p>"
             "<p><b>What remains.</b> You must still find the right factors. If one is missing, its pay shows up as alpha.</p>"
             "<p><b>Remember:</b> the CAPM needs the market portfolio. The APT needs a well-diversified portfolio.</p>")

statisk("apt-capm-s03", tema="apt", type="paastand", hjelp=H_CAPM,
        q="<p>For which assets do the two models give an exact expected return, if their assumptions hold?</p>",
        alternativer=[
            F("Both for every asset", "The APT argument needs a trade without risk. With one single stock the firm's own news remains."),
            F("The CAPM for well-diversified portfolios only and the APT for every asset", "It is the other way round. The CAPM also prices single stocks."),
            F("Both for well-diversified portfolios only", "The CAPM looks at what each stock adds to the risk of the market portfolio. That works for single stocks too."),
            R("The CAPM for every asset and the APT for well-diversified portfolios only"),
        ],
        kort="<p><b>The CAPM reaches further.</b> It prices every asset, also single stocks. The APT is exact for well-diversified portfolios and only approximately right for single stocks.</p>",
        full="<p><b>Why the CAPM covers everything.</b> Everyone holds the market portfolio. Each asset is judged by what it adds to the risk of that portfolio, its beta. If one stock paid too much for its "
             "beta, everyone would want more of it until the price rose. This works for a single stock as well.</p>"
             "<p><b>Why the APT stops earlier.</b> Its only force is arbitrage. That needs a trade without any risk and one stock always brings its own news.</p>"
             "<p><b>The trade-off.</b> The CAPM gives a stronger result and pays for it with stronger assumptions. The APT assumes less and promises less.</p>"
             "<p><b>In the exam.</b> If the text says CAPM, you may price a stock. If it says APT or factor model, look for the words well diversified.</p>"
             "<p><b>Remember:</b> strong assumptions, all assets. Mild assumptions, only well-diversified portfolios.</p>")

statisk("apt-capm-s04", tema="apt", type="tolkning", hjelp=H_CAPM,
        q="<p>Suppose the only factor is the market return. The APT and the CAPM then give the same line: E(r) = r<sub>f</sub> + β × premium. What is still different?</p>",
        alternativer=[
            F("The slope: the APT premium is lower than the CAPM premium", "With the market as the only factor both premiums are the expected market return minus the risk-free rate."),
            F("The risk: the CAPM pays for total risk and the APT for factor risk", "Both pay only for risk that cannot be diversified away."),
            R("The reason: equilibrium in the CAPM and no arbitrage in the APT"),
            F("Nothing: with one factor they are the same theory", "The equation is the same. The assumptions behind it and the assets it covers are not."),
        ],
        kort="<p><b>The reason behind the line.</b> In the CAPM it comes from all investors choosing the best mix. In the APT it comes from traders who close gaps between well-diversified portfolios.</p>",
        full="<p><b>Same picture.</b> A straight line that starts at the risk-free rate. The slope is the pay for one unit of beta. A portfolio above the line is too cheap and one below it is too expensive "
             "in both models.</p>"
             "<p><b>Different engine.</b> In the CAPM, a stock above the line is bought by everyone a little, since it improves their portfolio. In the APT, a few traders buy a portfolio above the line and "
             "sell a copy for as much as they can.</p>"
             "<p><b>Different reach.</b> The CAPM line holds for single stocks. The APT line holds for well-diversified portfolios.</p>"
             "<p><b>Why it matters.</b> The numbers in an exam problem may be the same. The explanation you write is not. Say no arbitrage in an APT problem and say equilibrium in a CAPM problem.</p>"
             "<p><b>Remember:</b> same line, different reasons.</p>")


# ---------------------------------------------------------------------------
# STATISKE · hva en faktorpremie er
# ---------------------------------------------------------------------------
H_PREMIE = hjelp3(
    "The question is about the pay for carrying a factor. Keep three things apart: what the factor does this year, what you earn on average for carrying it and what you earn without any risk.",
    "λ<sub>j</sub> = E(pure factor portfolio j) − r<sub>f</sub>. The factor F<sub>j</sub> is a surprise with an expected value of zero. The effect on the expected return of a portfolio is "
    "β<sub>ij</sub>λ<sub>j</sub>.",
    "<p><b>Step 1: average or this year?</b> The premium belongs to the average. The surprise belongs to one year.</p>"
    "<p><b>Step 2: which beta?</b> The premium is quoted for one unit. The portfolio gets beta times as much. A negative beta turns the sign.</p>"
    "<p><b>Step 3: why would investors demand it?</b> A factor pays when it hurts at a bad time for most investors.</p>"
    "<p><b>Watch out:</b> risk that disappears by diversification is never paid.</p>")

statisk("apt-faktorpremie-s01", tema="apt", type="begrep", hjelp=H_PREMIE,
        q="<p>The risk premium on factor 2 is 3%. What does this mean?</p>",
        alternativer=[
            F("Factor 2 is expected to rise by 3% next year", "The factor is a surprise. Its expected value is zero. The premium is not a forecast for the factor."),
            F("The pure factor portfolio for factor 2 has an expected return of 3%", "That portfolio also earns the risk-free rate. The premium is what comes on top."),
            R("One more unit of beta on factor 2 adds 3 percentage points to the expected return"),
            F("Every portfolio earns 3 percentage points extra because of factor 2", "Only a portfolio with a beta of 1 does. The extra return is beta times the premium."),
        ],
        kort="<p><b>Price per unit of exposure.</b> A well-diversified portfolio with a beta of 0.5 on factor 2 gets 1.5 percentage points for it. One with a beta of 2 gets 6.</p>",
        full="<p><b>Think of a price tag.</b> The premium is the price of one unit of risk. The beta tells you how many units a portfolio carries. The pay is the product.</p>"
             "<p><b>How it is measured.</b> The pure factor portfolio has exactly one unit of factor 2 and nothing of the others. What it earns above the risk-free rate is the premium.</p>"
             "<p><b>What it is not.</b> It says nothing about what factor 2 will do next year. The factor F is the surprise and it is zero on average. In a given year it can be −5% or +4% while the premium "
             "stays at 3%.</p>"
             "<p><b>Remember:</b> beta × λ goes into the expected return. Beta × F goes into this year's result.</p>")

statisk("apt-faktorpremie-s02", tema="apt", type="begrep", hjelp=H_PREMIE,
        q="<p>You have found the expected return on the pure factor portfolio. Why do you subtract the risk-free rate to get the factor premium?</p>",
        alternativer=[
            R("The risk-free rate is earned without any exposure, so only the rest is pay for the factor"),
            F("The portfolio is paid for with borrowed money, so the interest is a cost", "Your own money is in it: the weights sum to 1. The point is what you could have earned without risk."),
            F("Expected returns must be corrected for inflation", "The risk-free rate also contains pay for expected inflation, but that is not the reason. Both returns are nominal."),
            F("The pure factor portfolio has a beta of r<sub>f</sub> on the other factors", "Its beta on the other factors is zero. That is what makes it pure."),
        ],
        kort="<p><b>Pay for waiting and pay for risk.</b> A portfolio with no exposure earns r<sub>f</sub>. The pure factor portfolio has one unit of one factor. The difference between them is due to that "
             "unit.</p>",
        full="<p><b>Compare two portfolios.</b> One has a beta of zero on everything and earns the risk-free rate. The other has a beta of 1 on factor 1 and zero on the rest. The only difference is one unit "
             "of factor 1. So the gap in expected return is the pay for that unit.</p>"
             "<p><b>With numbers.</b> If the pure portfolio is expected to earn 9% and the risk-free rate is 4%, the premium is 5%.</p>"
             "<p><b>What happens if you forget.</b> Take a portfolio with betas 1 and 1, pure portfolios at 9% and 12% and a risk-free rate of 4%. The right answer is 4% + 5% + 8% = 17%. With the full "
             "returns you get 4% + 9% + 12% = 25% and see an arbitrage that is not there.</p>"
             "<p><b>Remember:</b> r<sub>f</sub> enters the pricing equation once, never inside a premium.</p>")

statisk("apt-faktorpremie-s03", tema="apt", type="tolkning", hjelp=H_PREMIE,
        q="<p>A well-diversified portfolio has an expected return below the risk-free rate. Can this be right in the APT?</p>",
        alternativer=[
            F("No: nobody would hold a risky portfolio that earns less than the bank", "Some investors would. The portfolio pays off when the rest of their wealth falls, so they accept a low return for the "
              "protection."),
            F("No: you can sell it short, lend the money and earn a sure profit", "The profit is not sure. You take over the opposite factor exposure and lose when that factor falls."),
            F("Yes, if it has a lot of firm-specific risk", "A well-diversified portfolio has no firm-specific risk. Such risk would not change the expected return anyway."),
            R("Yes, if it has a negative beta on a factor with a positive premium"),
        ],
        kort="<p><b>Yes, it works as insurance.</b> A negative beta times a positive premium lowers the expected return. The portfolio rises when the factor falls and that protection has a price.</p>",
        full="<p><b>The equation.</b> E(r) = r<sub>f</sub> + βλ. With r<sub>f</sub> = 2%, λ = 5% and β = −0.8 you get 2% − 4% = −2%. The expected return can even be negative.</p>"
             "<p><b>Why somebody holds it.</b> Most investors lose when the factor falls, for example in a recession. This portfolio gains at that moment. It is like fire insurance: you lose money on it in "
             "most years and buy it all the same.</p>"
             "<p><b>Why it is not an arbitrage.</b> If you sell it short and put the money in the bank, you own the opposite exposure. You earn on average and lose when the factor falls. That is pay for risk "
             "and not a free lunch.</p>"
             "<p><b>On the exam.</b> A table may contain a portfolio with a negative expected return. Look for the negative beta before you call it an error.</p>"
             "<p><b>Remember:</b> negative beta, return below the risk-free rate, insurance.</p>")

statisk("apt-faktorpremie-s04", tema="apt", type="tolkning", hjelp=H_PREMIE,
        q="<p>The pure factor portfolio for factor 2 has an expected return equal to the risk-free rate. What does this tell you?</p>",
        alternativer=[
            F("Factor 2 does not affect any returns", "The premium is zero, not the betas. Surprises in the factor still move portfolios that are exposed to it."),
            R("Factor 2 is a risk that investors are not paid to carry"),
            F("The pure factor portfolio is free of risk", "It has a beta of 1 on factor 2. It moves one for one with the surprises in that factor."),
            F("There is an arbitrage between the portfolio and the risk-free asset", "They have the same expected return but not the same risk. No trade between them gives a sure profit."),
        ],
        kort="<p><b>A risk without pay.</b> The premium is E(r) − r<sub>f</sub> = 0. The factor still creates volatility, but it does not raise the expected return.</p>",
        full="<p><b>Read the equation.</b> λ<sub>2</sub> = E(pure portfolio for factor 2) − r<sub>f</sub>. If the two are equal, the premium is zero. Beta on factor 2 then drops out of the expected return.</p>"
             "<p><b>It does not drop out of the realised return.</b> A portfolio with a beta of 1.2 on factor 2 still gains or loses when the factor surprises. You still have to hedge it in an arbitrage.</p>"
             "<p><b>When can this happen?</b> If the factor hits at moments when investors do not care more than usual. As many gain as lose. Then nobody demands pay for it.</p>"
             "<p><b>What you do with it.</b> Avoid the exposure if you can. It adds risk and gives nothing on average.</p>"
             "<p><b>Remember:</b> a factor can move returns without being paid. Beta tells you about the first, λ about the second.</p>")

statisk("apt-faktorpremie-s05", tema="apt", type="tolkning", hjelp=H_PREMIE,
        q="<p>Small firms have earned more than big firms on average for long periods. Which explanation treats this as a factor premium, that is as pay for risk?</p>",
        alternativer=[
            F("Small firms have more firm-specific risk than big ones", "Such risk disappears in a portfolio of many small firms. Nobody has to be paid for it."),
            F("Investors overlook small firms, so they are too cheap", "This is a story about mispricing. If it is true, the extra return is a gift and not pay for risk."),
            F("Small firms have a lower market beta than big ones", "A lower beta would call for a lower return. It is also about the market factor and not about size."),
            R("Small firms suffer more when business conditions turn bad"),
        ],
        kort="<p><b>They fall at the worst moment.</b> If small firms are hit harder in bad times, holding them hurts just when investors can least afford it. They demand extra pay for that.</p>",
        full="<p><b>What a risk story needs.</b> First, the risk must be common to many firms, so that it cannot be diversified away. Second, it must hurt when investors are already having a hard time.</p>"
             "<p><b>Small firms.</b> They have fewer products, weaker access to loans and thinner margins. In a downturn many of them get into trouble at the same time. A portfolio of small firms then falls "
             "together. SMB, small minus big, picks up that difference.</p>"
             "<p><b>The other stories.</b> Mispricing could also give a high return, but then clever investors should have removed it. Firm-specific risk cannot explain it, since it costs nothing to remove.</p>"
             "<p><b>Same thinking for value stocks.</b> A firm with high book-to-market is often close to financial distress. That is the usual risk story for HML.</p>"
             "<p><b>Remember:</b> a premium needs a risk that is common and comes at a bad time.</p>")
