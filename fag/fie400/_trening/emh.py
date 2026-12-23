# -*- coding: utf-8 -*-
"""Flyt for FIE400, tema «emh»: markedseffisiens, hendelsesstudier og prestasjonsmål.
   Kontrakten er docs/fie400-forfatterspek.md § 7 og docs/fie402-trening-spek.md § 1 til 3.

   Familier, én per oppgavetype
     emh-alfa       Jensens alfa for et fond, også i et fallende marked og i kroner
     emh-sharpe     Sharpe- og Treynor-raten, avkastningen som skal til for å matche indeksen
     emh-ir         informasjonsraten, med σ(e) fra variansdelingen eller fra R²
     emh-ranger     hvilket fond passer for hvilken investor (Sharpe mot alfa)
     emh-hendelse   unormal avkastning, CAR og verdien av nyheten
     emh-regresjon  forventet avkastning, alfa per år og t-verdi fra en fondsregresjon
     emh-nyhet      hvor mye en nyhet flytter kursen når noe alt er priset inn
     emh-kostnad    alfa etter handelskostnader og honorar

   Grupper av verbale spørsmål
     emh-form       hvilken form for effisiens som er brutt
     emh-sti        lese kursbanen rundt en kunngjøring
     emh-bevis      hva som er og ikke er et bevis mot effisiens
     emh-anomali    kjente anomalier og hvorfor de kan bestå
     emh-passiv     aktiv eller passiv forvaltning når markedet er effisient

   Konvensjoner (Topic 7 og forelesningen 29. september 2026): normalavkastningen kommer fra CAPM
   eller FF3F, r_f over én dag settes til null, månedlig alfa ganges med 12, og |t| > 1.96 er
   signifikant. Temaet er lett på våreksamen, så tallene er pene og stegene få. t-verdi for en
   unormal avkastning er ikke pensum og er utelatt med vilje.
"""
from trening_lib import *  # noqa: F401,F403

KJERNE = {"emh-form", "emh-ranger"}
TOPP = set()
NAVN = {
    "emh-form": "Which form of market efficiency is violated?",
    "emh-sti": "Reading a price path around an announcement",
    "emh-bevis": "What counts as evidence against efficiency",
    "emh-anomali": "Anomalies and why they can last",
    "emh-passiv": "Active or passive when the market is efficient",
}

FOND = ["Bjørkheim Equity", "Tverrvik Growth", "Lyngstad Value", "Grønnfjell Select", "Havnsund Nordic",
        "Steinvåg Active", "Ulvedal Capital", "Rognlia Dynamic", "Myrhaug Global", "Skjelvik Focus"]
FIRMA = ["Rimstad Pharma", "Kvalnes Robotics", "Fjellheim Batteries", "Torsnes Offshore", "Hellevik Seafood",
         "Brattøy Energy", "Grindal Solar", "Myrdal Medical", "Vikane Software", "Sandnes Turbines"]

# Slik formelarket skriver symbolene. Indeksen P er fondet eller porteføljen.
RF, RM, RP = "r<sub>f</sub>", "r<sub>M</sub>", "r<sub>P</sub>"
BP, SP, AP, SGP, SGM = "β<sub>P</sub>", "S<sub>P</sub>", "α<sub>P</sub>", "σ<sub>P</sub>", "σ<sub>M</sub>"
SE, SE2 = "σ(e<sub>P</sub>)", "σ<sup>2</sup>(e<sub>P</sub>)"
# Treynor, alfa, informasjonsraten og ×12-regelen sto på arket til og med våren 2026. Resten har aldri stått der.
IKKE = "Not on the formula sheet."
IKKE26 = "is not on the autumn 2026 sheet."


# ---------------------------------------------------------------- hjelpere
def _fam(id, former, tittel, hjelp, type="regne"):
    """Som @familie, men hver variant får sin egen form fra listen, i rekkefølge. Da varierer
       spørsmålet, ikke bare tallene. fn(r, form) returnerer sporsmal(...)."""
    def dek(fn):
        nr, sett = [0], set()

        def variant(r):
            for _ in range(800):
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
        familie(id, tema="emh", antall=len(former), tittel=tittel, type=type, hjelp=hjelp)(variant)
        return fn
    return dek


def _et(x, mind=2, maxd=6):
    """Kortest eksakte form med minst mind desimaler: 1.2 → «1.20», 1.325 → «1.325»."""
    for d in range(mind, maxd + 1):
        if abs(rund(x, d) - x) < 1e-9:
            return tall(x, d)
    return tall(x, maxd)


def _pt(p, mind=1, maxd=4):
    """Prosenttall i kortest form: 3.5 → «3.5%», −0.42 → «−0.42%»."""
    return _et(p, mind, maxd) + "%"


def _par(p, mind=1):
    """Prosenttall inne i et regnestykke: negative tall får parentes."""
    return f"({_pt(p, mind)})" if p < 0 else _pt(p, mind)


def _pf(p, mind=1):
    """Prosenttall med fortegn, til tabeller og hendelser: «+4.2%», «−1.1%»."""
    return ("+" if p > 0 else "") + _pt(p, mind)


def _nok(x, d=0):
    """Beløp med minustegnet inntil tallet: «NOK −2 400»."""
    return "NOK" + NBSP + tall(x, d)


def _pen(x, d=2):
    """Avvis tall som trenger mer enn d desimaler, så regnestykket går opp slik det vises."""
    if abs(rund(x, d) - x) > 1e-9:
        raise Avvis("for mange desimaler")
    return x


def _tabell(hode, rader):
    """Tabell der første kolonne er tekst og resten er tall."""
    h = "".join(f"<th>{c}</th>" if i == 0 else f'<th class="n">{c}</th>' for i, c in enumerate(hode))
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" if i == 0 else f'<td class="n">{c}</td>' for i, c in enumerate(rad))
                + "</tr>" for rad in rader)
    return f'<table class="data"><tr>{h}</tr>{b}</table>'


def _velg(r, svar, kand, n=3, minst=0.0, rel=0.02, fast=1):
    """n feller (verdi, felletekst), minst 2 % og minst `minst` fra svaret og fra hverandre. De
       `fast` første er alltid med: den vanligste feilen i oppgavetypen. Resten trekkes. Ingen gal metode
       får ligge nær svaret, heller ikke en som ikke vises: da ville den gitt rett svar av feil grunn."""
    if any(abs(v - svar) <= max(minst, rel * max(abs(v), abs(svar))) for v, _ in kand):
        raise Avvis("en gal metode ligger for nær svaret")
    forst, rest = list(kand[:fast]), list(kand[fast:])
    r.shuffle(rest)
    valgt = []
    for i, (v, t) in enumerate(forst + rest):
        if all(abs(v - u) > max(minst, rel * max(abs(v), abs(u))) for u in [svar] + [x for x, _ in valgt]):
            valgt.append((v, t))
        elif i < fast:
            raise Avvis("den viktigste fella ligger for nær svaret")
        if len(valgt) == n:
            return valgt
    raise Avvis("for få feller som skiller seg fra svaret")


def _tolp(v):
    """Toleransen i prosentpoeng: 0.051 som i resten av faget, men strammere for små tall som en alfa."""
    a = abs(v)
    return 0.051 if a >= 2.5 else 0.021 if a >= 1 else 0.011 if a >= 0.3 else 0.0021


def _pros(r, q, v, kand, kort, full, hjelp=None, d=2, fast=1, tol=None):
    """Svaret er et prosenttall v (6.4 betyr 6.4 %). tol: større avvik når flere ledd rundes til tre desimaler som brøk."""
    t = tol or _tolp(v)
    alt = [R(prosent_tekst(v, d), v)] + [F(prosent_tekst(x, d), tx, x) for x, tx in _velg(r, v, kand, minst=2.2 * t, fast=fast)]
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(enhet="%", rel=0.002, abs=t))


def _rate(r, q, v, kand, kort, full, hjelp=None, d=3, abs_=0.0006, fast=1):
    """Svaret er et rent tall: Sharpe-rate, informasjonsrate eller t-verdi."""
    alt = [R(tall(v, d), v)] + [F(tall(x, d), tx, x) for x, tx in _velg(r, v, kand, minst=4 * abs_, fast=fast)]
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(rel=0.002, abs=abs_))


def _kron(r, q, v, kand, kort, full, hjelp=None, d=0, enhet="NOK", fast=1, rel=0.002):
    """Svaret er et beløp. enhet er «NOK», «NOK million» eller «NOK per share»."""
    etter = {"NOK": "", "NOK million": NBSP + "million", "NOK per share": " per share"}[enhet]
    alt = [R(_nok(v, d) + etter, v)] + [F(_nok(x, d) + etter, tx, x) for x, tx in _velg(r, v, kand, fast=fast)]
    return sporsmal(q, alt, kort, full, hjelp=hjelp, tall=tallsvar(enhet=enhet, rel=rel, abs=0.0051 if d > 1 else None))


def _marked(r):
    """Risikofri rente og markedspremie i prosent, som på eksamen."""
    return r.choice([2.0, 2.5, 3.0, 3.5, 4.0]), r.choice([5.0, 5.5, 6.0, 6.5, 7.0])


def _tvilling(b, rm, rf):
    """Kontrollen av den påkrevde avkastningen: en passiv blanding av indeks og statssertifikater."""
    krav = b * rm + (1 - b) * rf
    if b > 1:
        blanding = f"{_et(b)} of the money in the index, with {_et(b - 1)} borrowed at {RF}"
        regn = f"{_et(b)} × {_par(rm)} − {_et(b - 1)} × {_pt(rf)}"
    else:
        blanding = f"{_et(b)} of the money in the index and {_et(1 - b)} in bills"
        regn = f"{_et(b)} × {_par(rm)} + {_et(1 - b)} × {_pt(rf)}"
    return f"the passive twin with the same beta holds {blanding}. It earned {regn} = {_pt(krav)}"


# ---------------------------------------------------------------------------
# emh-alfa · Jensens alfa for et fond
# ---------------------------------------------------------------------------
@_fam("emh-alfa", ["slo", "premie", "fall", "kor", "kroner"], tittel="Jensen's alpha of a fund",
      hjelp=hjelp3(
          "Jensen's alpha is the part of the return that the fund's market risk does not explain. Compare what the fund earned "
          "with what the CAPM requires for the same beta.",
          f"{AP} = {RP} − [{RF} + {BP}({RM} − {RF})], with the average return of the fund and of the market over the same period. "
          f"The part in brackets is the CAPM return, which is on the formula sheet. Alpha itself is not on the autumn 2026 sheet.",
          f"<p><b>Step 1: find the premium.</b> Were you given the return on the market or the market risk premium? Only the return "
          f"needs {RF} taken away.</p>"
          f"<p><b>Step 2: the required return.</b> Multiply beta by the premium and add {RF}. If you are given a correlation "
          f"instead of beta, start with {BP} = ρ{SGP}/{SGM}, which is not on the autumn 2026 sheet.</p>"
          f"<p><b>Step 3: alpha.</b> Take what the fund earned minus what was required. Keep the sign: below zero means that the "
          f"manager destroyed value.</p>"
          f"<p><b>Watch out:</b> beating the market is not the same as a positive alpha.</p>"))
def _alfa(r, form):
    fond = r.choice(FOND)
    rf, mrp = _marked(r)
    rm = rf + mrp
    aar = r.choice([5, 6, 8, 10])
    beta_ut = ""

    if form == "slo":
        b = r.choice([1.2, 1.25, 1.3, 1.4, 1.5])
        krav = _pen(rf + b * mrp)
        rp = rund(krav - r.uniform(0.4, 2.4), 1)
        if rp < rm + 0.4:
            raise Avvis("fondet skal slå markedet")
        q = (f"<p>{fond} returned {_pt(rp)} a year on average over the last {aar} years. The market returned {_pt(rm)} a year and the "
             f"risk-free rate was {_pt(rf)}. The fund's beta is {_et(b)}.</p><p>What was the fund's annual alpha (Jensen's alpha)?</p>")
    elif form == "premie":
        b = r.choice([0.6, 0.7, 0.75, 0.8])
        krav = _pen(rf + b * mrp)
        rp = rund(krav + r.uniform(0.6, 2.2), 1)
        if rp > rm - 0.2:
            raise Avvis("fondet skal tape mot markedet")
        q = (f"<p>Over the last {aar} years the risk-free rate averaged {_pt(rf)} a year and the market risk premium averaged "
             f"{_pt(mrp)} a year. {fond} has a beta of {_et(b)} and returned {_pt(rp)} a year.</p>"
             f"<p>What was the fund's annual alpha (Jensen's alpha)?</p>")
    elif form == "fall":
        rm = -r.choice([6.0, 7.0, 8.0, 9.0, 10.0, 12.0])
        mrp = rm - rf
        b = r.choice([0.6, 0.7, 0.8])
        krav = _pen(rf + b * mrp)
        rp = rund(krav - r.uniform(0.4, 2.0), 1)
        if rp < rm + 0.8:
            raise Avvis("fondet skal tape mindre enn markedet")
        q = (f"<p>Last year was a bad year. The market returned {_pt(rm)} while bills returned {_pt(rf)}. {fond} has a beta of "
             f"{_et(b)} and returned {_pt(rp)}, so it lost less than the market.</p>"
             f"<p>What was the fund's alpha for the year (Jensen's alpha)?</p>")
    elif form == "kor":
        rho, sp, sm = r.choice([0.75, 0.8, 0.85, 0.9]), r.choice([18, 20, 21, 24, 25, 27]), r.choice([15, 16, 17, 18, 20])
        b = _pen(rho * sp / sm)
        if not (0.85 <= b <= 1.4) or abs(b - 1) < 0.05:
            raise Avvis("beta utenfor området")
        krav = _pen(rf + b * mrp, 1)  # alfa med én desimal, så et avrundet svar ikke avvises
        rp = rund(krav + r.choice([-1, 1]) * r.uniform(0.5, 2.4), 1)
        beta_ut = (f"<p><b>Step 1: beta.</b> {BP} = ρ{SGP}/{SGM} = {_et(rho)} × {sp}%/{sm}% = <b>{_et(b)}</b>. The correlation says how "
                   f"tightly the fund follows the market. The ratio of the standard deviations says how strongly.</p>")
        q = (f"<p>{fond} returned {_pt(rp)} a year on average. Its standard deviation is {sp}% and its correlation with the market is "
             f"{_et(rho)}. The market returned {_pt(rm)} a year with a standard deviation of {sm}%. The risk-free rate was "
             f"{_pt(rf)}.</p><p>What was the fund's annual alpha (Jensen's alpha)?</p>")
    else:
        b = r.choice([0.8, 0.9, 1.1, 1.2, 1.3])
        krav = _pen(rf + b * mrp)
        rp = rund(krav + r.uniform(0.5, 1.9), 1)
        kap = r.choice([400, 500, 600, 800, 1200, 1500, 2000])

    a = rp - krav
    d = 2 if abs(rund(a, 2) - a) < 1e-9 else 3
    n0 = 1 if beta_ut else 0
    krav_regn = f"{_pt(rf)} + {_et(b)} × {_par(mrp)} = {_pt(krav)}"

    if form == "kroner":
        v = _pen(kap * a / 100, 1)
        q = (f"<p>Investors had NOK{NBSP}{tall(kap)} million in {fond} at the start of last year. The fund returned {_pt(rp)} with a beta of "
             f"{_et(b)}. The market returned {_pt(rm)} and the risk-free rate was {_pt(rf)}.</p>"
             f"<p>How much did the manager earn for the investors beyond what a passive mix of an index fund and bills with the same "
             f"beta would have earned? Answer in NOK million.</p>")
        kand = [
            (kap * (rp - rm) / 100, f"The fund is compared with the market itself. An index fund alone has a beta of 1, not {_et(b)}."),
            (kap * (rp - rf) / 100, "This is everything the fund earned above bills. Most of that is pay for market risk, which the "
                                    "passive mix earns too."),
            (kap * (rp - b * rm) / 100, f"The passive mix is credited with β × {RM} only. The mix also earns or pays {RF} on the money "
                                        f"that is not in the index."),
            (kap * (rp - rf - b * rm) / 100, f"Beta is multiplied by the whole market return and {RF} comes on top. Beta belongs to the "
                                             f"premium {RM} − {RF}."),
        ]
        kort = (f"<p><b>{_nok(v, 1)} million.</b> The mix earned {krav_regn}. Alpha is {_pt(rp)} − {_pt(krav)} = {_pt(a)}. "
                f"{tall(kap)} × {_pt(a)} = {tall(v, 1)}.</p>")
        full = (f"<p><b>What the manager is paid for.</b> Anyone can buy market risk cheaply with an index fund and set the beta with "
                f"bills or a loan. Only the return above that passive mix comes from the manager. In percent it is alpha. In NOK it is "
                f"alpha times the money invested.</p>"
                f"<p><b>Step 1: the market premium.</b> {_pt(rm)} − {_pt(rf)} = {_pt(mrp)}.</p>"
                f"<p><b>Step 2: the passive mix.</b> {krav_regn}.</p>"
                f"<p><b>Step 3: alpha.</b> {_pt(rp)} − {_pt(krav)} = {_pt(a)}.</p>"
                f"<p><b>Step 4: in NOK.</b> {tall(kap)} million × {_pt(a)} = <b>NOK{NBSP}{tall(v, 1)} million</b>.</p>"
                f"<p><b>Check:</b> {_tvilling(b, rm, rf)}, the same as in step 2.</p>"
                f"<p><b>Remember:</b> value added in NOK = alpha × money invested. The fee is only worth paying if it is smaller.</p>")
        return _kron(r, q, v, kand, kort, full, d=1, enhet="NOK million")

    motsatt = (-a, "The sign is turned around. This is the required return minus what the fund earned.")
    mot_markedet = (rp - rm, "The fund is compared with the market, as if its beta were 1. The CAPM requires more of a high beta and "
                             "less of a low beta.")
    kand = {
        "slo": [mot_markedet, motsatt,
                (rp - rf - b * rm, f"Beta is multiplied by the whole market return and {RF} is added on top. Beta belongs to the premium "
                                   f"{RM} − {RF}."),
                (rp - b * rm, f"The required return is set to β × {RM}. The CAPM starts at {RF} and adds beta times the premium."),
                (rp - rf, f"This is the fund's excess return over {RF}. Nothing is charged for market risk yet.")],
        "premie": [mot_markedet, motsatt,
                   (rp - rf - b * (mrp - rf), f"{RF} is taken away from a number that is already a premium."),
                   (rp - b * mrp, f"The required return lacks {RF}. Beta times the premium is only the pay for risk."),
                   (rp - mrp, "The fund is measured against the premium. That is the pay for a beta of 1 on top of bills, not a return.")],
        # Premien er negativ her, så en lav beta gir et høyere krav. Den felles teksten ville vært feil.
        "fall": [(rp - rm, "The fund is compared with the market, as if its beta were 1. When the market falls, a fund with a low beta "
                           "should fall less."), motsatt,
                 (rp - rf - b * rm, f"Beta is multiplied by {RM} alone. The premium is {RM} − {RF}, also when the market falls."),
                 (rp - b * rm, f"The required return is set to β × {RM}. The CAPM starts at {RF} and adds beta times the premium."),
                 (rp - rf + b * mrp, f"The minus of the premium is lost. When the market returns less than {RF}, the premium is negative and "
                                     f"pulls the required return down.")],
        "kor": [(rp - rf - (sp / sm if form == "kor" else 1) * mrp, f"Beta is set to {SGP}/{SGM}. The correlation is left out, so all of "
                                                                     f"the fund's risk is treated as market risk."),
                mot_markedet, motsatt,
                (rp - rf - (rho if form == "kor" else 1) * mrp, "The correlation is used as beta. The two are equal only when both standard "
                                                                "deviations are the same."),
                (rp - rf - (rho * sm / sp if form == "kor" else 1) * mrp, "The two standard deviations have changed places in beta. The "
                                                                           "market belongs in the denominator.")],
    }[form]
    poeng = {
        "slo": "The fund beat the market and still destroyed value. Its high beta alone should have given more.",
        "premie": "The fund earned less than the market and still created value. Its low beta required much less.",
        "fall": "Losing less than the market was not skill. The low beta alone should have given a smaller loss.",
        "kor": "The fund " + ("created value: it earned more than its market risk required." if a > 0 else
                              "destroyed value: its market risk alone should have given more."),
    }[form]
    steg1 = (f"<p><b>Step {1 + n0}: the market premium.</b> " + (
        f"You were given the premium directly: {_pt(mrp)}. Do not take {RF} away again." if form == "premie" else
        f"{RM} − {RF} = {_par(rm)} − {_pt(rf)} = {_pt(mrp)}.") + "</p>")
    kort = (f"<p><b>{_pt(a, d)}.</b> " + (f"{BP} = {_et(rho)} × {sp}/{sm} = {_et(b)}. " if form == "kor" else "")
            + f"Required: {krav_regn}. Alpha: {_par(rp)} − {_par(krav)} = {_pt(a, d)}. {poeng.split('. ')[0].rstrip('.')}.</p>")
    full = (f"<p><b>What alpha measures.</b> The CAPM says what a fund should earn for the market risk it carries. Alpha is what it "
            f"earned beyond that. You can get the required return on your own with an index fund and bills, so only alpha is the "
            f"manager's work.</p>" + beta_ut + steg1
            + f"<p><b>Step {2 + n0}: the required return.</b> {krav_regn}.</p>"
            f"<p><b>Step {3 + n0}: alpha.</b> {_par(rp)} − {_par(krav)} = <b>{_pt(a, d)}</b>. {poeng}</p>"
            f"<p><b>Check:</b> {_tvilling(b, rm, rf)}. The fund did {'better' if a > 0 else 'worse'} than that.</p>"
            f"<p><b>Remember:</b> compare a fund with the return its beta requires, not with the market.</p>")
    return _pros(r, q, a, kand, kort, full, d=d)


# ---------------------------------------------------------------------------
# emh-sharpe · Sharpe- og Treynor-raten
# ---------------------------------------------------------------------------
H_SHARPE = hjelp3(
    "Both ratios divide the excess return by risk. The Sharpe ratio charges for all the risk of the fund. The Treynor ratio "
    "charges only for the risk that follows the market.",
    f"Sharpe: {SP} = ({RP} − {RF})/{SGP}, on the formula sheet. Treynor: T<sub>P</sub> = ({RP} − {RF})/{BP}, not on the autumn "
    f"2026 sheet. The index has a beta of 1, so its Treynor ratio is the market risk premium.",
    f"<p><b>Step 1: the excess return.</b> Take {RF} away from the average return of the fund.</p>"
    f"<p><b>Step 2: the right kind of risk.</b> Divide by the standard deviation for Sharpe and by beta for Treynor.</p>"
    f"<p><b>Step 3: compare.</b> A ratio means nothing alone. Put it next to the ratio of the index, computed the same way.</p>"
    f"<p><b>Watch out:</b> forgetting {RF} flatters every fund. The safest funds gain the most from it.</p>")


H_INDEKSMODELL = hjelp3(
    "A regression on the market splits both the return and the risk of the fund into two parts. The Sharpe ratio needs the whole return and the whole "
    "risk.",
    f"Expected excess return: {AP} + {BP} × market risk premium. Variance: {SGP}<sup>2</sup> = {BP}<sup>2</sup>{SGM}<sup>2</sup> + {SE2}. Both are on the "
    f"formula sheet, under the single-index model. The Sharpe ratio is the first divided by the root of the second.",
    f"<p><b>Step 1: the excess return.</b> Add alpha to the pay for market risk. The sum is already above {RF}.</p>"
    f"<p><b>Step 2: the total risk.</b> Add the market part and the firm-specific part as variances. Then take the square root.</p>"
    f"<p><b>Step 3: divide.</b> Excess return over total risk.</p>"
    f"<p><b>Watch out:</b> standard deviations cannot be added.</p>")
H_MAANED = hjelp3(
    "The size of a Sharpe ratio depends on the length of the period. You have monthly numbers and need the ratio for a year.",
    f"Sharpe: {SP} = ({RP} − {RF})/{SGP}, on the formula sheet. From months to a year: averages × 12, variances × 12 and standard deviations × √12. "
    f"This rule is not on the autumn 2026 sheet.",
    f"<p><b>Step 1: the monthly excess return.</b> Take {RF} per month away from the average monthly return.</p>"
    f"<p><b>Step 2: to a year.</b> Scale the return and the standard deviation, each with its own factor.</p>"
    f"<p><b>Step 3: divide.</b> Yearly excess return over yearly standard deviation.</p>"
    f"<p><b>Watch out:</b> return and standard deviation do not grow at the same speed.</p>")


@_fam("emh-sharpe", ["sharpe", "treynor", "matche", "alfabeta", "maaned"], tittel="Sharpe and Treynor ratio of a fund",
      hjelp=H_SHARPE)
def _sharpe(r, form):
    fond = r.choice(FOND)
    rf, mrp = _marked(r)
    rm, sm = rf + mrp, r.choice([14, 15, 16, 17, 18])
    b = r.choice([0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4])

    if form in ("sharpe", "treynor", "matche"):
        s = r.choice([v for v in range(12, 29) if v >= b * sm + 1.5])
        rp = rund(rf + b * mrp + r.choice([-1, 1]) * r.uniform(0.4, 2.2), 1)
        S, T, SM_, u = (rp - rf) / s, (rp - rf) / b, mrp / sm, rp - rf
        if s == sm or abs(rp - rm) < 0.3 or not (0.15 < S < 0.75):
            raise Avvis("tallene skiller ikke fondet fra indeksen")
        data = _tabell(["", "Average return", "Std. deviation", "Beta"],
                       [[fond, _pt(rp), f"{s}%", _et(b)], ["Market index", _pt(rm), f"{sm}%", "1.00"]])

    if form == "sharpe":
        if abs(S - SM_) < 0.02:
            raise Avvis("for likt indeksen")
        q = f"<p>The risk-free rate is {_pt(rf)}. Annual figures for a fund and the market index:</p>{data}<p>What is the Sharpe ratio of {fond}?</p>"
        kand = [
            (rp / s, f"{RF} is missing. The Sharpe ratio pays you for the return above the risk-free rate."),
            (u / sm, "The excess return of the fund is divided by the risk of the index."),
            (u / b / 100, "The excess return is divided by beta. That is another ratio, which charges for market risk only."),
            ((rp - rm) / s, "The fund is measured against the index. The ratio measures it against the risk-free rate."),
            (mrp / sm, "This is the ratio of the index."),
        ]
        bedre = S > SM_
        kort = (f"<p><b>{tall(S, 3)}.</b> ({_pt(rp)} − {_pt(rf)})/{s}% = {_pt(u)}/{s}%. The index has {_pt(mrp)}/{sm}% = {tall(SM_, 3)}, so the "
                f"fund paid {'more' if bedre else 'less'} per unit of total risk.</p>")
        full = (f"<p><b>What the Sharpe ratio says.</b> It is the return above {RF} that you get for each percentage point of standard "
                f"deviation. It charges for all the risk of the fund, so it is the right number for someone who puts all the risky money in "
                f"this one fund.</p>"
                f"<p><b>Step 1: the excess return.</b> {_pt(rp)} − {_pt(rf)} = {_pt(u)}.</p>"
                f"<p><b>Step 2: divide by the standard deviation.</b> {_pt(u)}/{s}% = <b>{tall(S, 3)}</b>. The unit cancels, so the answer is a "
                f"plain number.</p>"
                f"<p><b>Step 3: compare.</b> The index has {_pt(mrp)}/{sm}% = {tall(SM_, 3)}. Alone, the fund is {'better' if bedre else 'worse'} "
                f"than the index.</p>"
                f"<p><b>Check:</b> mix the index with bills until the standard deviation is {s}%. That mix earns {_pt(rf)} + {tall(SM_, 3)} × {s}% = "
                f"{prosent_tekst(rf + SM_ * s, 2)}. The fund earned {_pt(rp)}, which is {'more' if bedre else 'less'}, as the ratios said.</p>"
                f"<p><b>Remember:</b> Sharpe = excess return divided by total risk.</p>")
        return _rate(r, q, S, kand, kort, full)

    if form == "treynor":
        a = u - b * mrp
        q = f"<p>The risk-free rate is {_pt(rf)}. Annual figures for a fund and the market index:</p>{data}<p>What is the Treynor ratio of {fond}, in percent?</p>"
        kand = [
            (rp / b, f"{RF} is missing. The ratio uses the return above the risk-free rate."),
            (100 * S, "The excess return is divided by the standard deviation. That is the Sharpe ratio, which charges for all the risk."),
            (a / b, "Alpha is divided by beta. The ratio starts from the whole excess return."),
            ((rp - rm) / b, "The fund is measured against the index. The ratio measures it against the risk-free rate."),
            (u * b, "The excess return is multiplied by beta instead of divided by it."),
        ]
        bedre = T > mrp
        if abs(T - mrp) < 0.25:
            raise Avvis("for likt indeksen")
        kort = (f"<p><b>{prosent_tekst(T, 2)}.</b> ({_pt(rp)} − {_pt(rf)})/{_et(b)} = {_pt(u)}/{_et(b)}. The index has {_pt(mrp)}, so the fund paid "
                f"{'more' if bedre else 'less'} per unit of market risk.</p>")
        full = (f"<p><b>What the Treynor ratio says.</b> It is the return above {RF} for each unit of beta. It ignores the firm-specific risk of "
                f"the fund, since that risk disappears when the fund is a small part of a diversified portfolio.</p>"
                f"<p><b>Step 1: the excess return.</b> {_pt(rp)} − {_pt(rf)} = {_pt(u)}.</p>"
                f"<p><b>Step 2: divide by beta.</b> {_pt(u)}/{_et(b)} = <b>{prosent_tekst(T, 2)}</b>. Beta has no unit, so the answer stays in "
                f"percent.</p>"
                f"<p><b>Step 3: compare.</b> The index has a beta of 1, so its ratio is the premium {_pt(rm)} − {_pt(rf)} = {_pt(mrp)}.</p>"
                f"<p><b>Check:</b> the ratio is {'above' if bedre else 'below'} the premium exactly when alpha is {'above' if bedre else 'below'} zero. "
                f"Alpha is {_pt(u)} − {_et(b)} × {_pt(mrp)} = {_pt(a, 2)}, so the two agree.</p>"
                f"<p><b>Remember:</b> Treynor divides by beta, Sharpe by the standard deviation. The Treynor ratio {IKKE26}</p>")
        return _pros(r, q, T, kand, kort, full)

    if form == "matche":
        v = rf + SM_ * s
        q = (f"<p>The risk-free rate is {_pt(rf)}. Annual figures for a fund and the market index:</p>{data}"
             f"<p>What average return would {fond} have needed to get the same Sharpe ratio as the index?</p>")
        kand = [
            (rf + b * mrp, "This return would give an alpha of zero. Beta charges for market risk only, while the Sharpe ratio charges for all "
                           "the risk."),
            (SM_ * s, f"This is only the excess return. {RF} must be added to get the return itself."),
            (rm * s / sm, f"The whole return is scaled up with the risk. {RF} is earned without risk, so only the part above it scales."),
            (rm / sm * s + rf, f"The ratio of the index is computed without taking {RF} away."),
            (rf + mrp * sm / s, "The two standard deviations have changed places."),
        ]
        kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> The index has {_pt(mrp)}/{sm}% = {_et(SM_, 3, 4)}. With a standard deviation of {s}% the fund needs "
                f"{_pt(rf)} + {_et(SM_, 3, 4)} × {s}%. It earned {_pt(rp)}.</p>")
        full = (f"<p><b>The idea.</b> Every mix of the index and bills has the same Sharpe ratio. They all lie on the capital allocation line of "
                f"the index. So ask what that line pays at the risk of the fund.</p>"
                f"<p><b>Step 1: the Sharpe ratio of the index.</b> ({_pt(rm)} − {_pt(rf)})/{sm}% = {_et(SM_, 3, 4)}.</p>"
                f"<p><b>Step 2: the excess return needed.</b> {_et(SM_, 3, 4)} × {s}% = {prosent_tekst(SM_ * s, 2)}.</p>"
                f"<p><b>Step 3: add {RF}.</b> {_pt(rf)} + {prosent_tekst(SM_ * s, 2)} = <b>{prosent_tekst(v, 2)}</b>.</p>"
                f"<p><b>Step 4: judge the fund.</b> It earned {_pt(rp)}, which is {'more' if rp > v else 'less'}. As the whole risky portfolio it is "
                f"{'better' if rp > v else 'worse'} than the index.</p>"
                f"<p><b>Check:</b> put {_et(s / sm, 2, 4)} of the money in the index and {'borrow the rest' if s > sm else 'the rest in bills'}. The standard "
                f"deviation is {_et(s / sm, 2, 4)} × {sm}% = {s}% and the return is the one you found.</p>"
                f"<p><b>Remember:</b> same Sharpe ratio means {RF} plus the ratio times the standard deviation.</p>")
        return _pros(r, q, v, kand, kort, full)

    if form == "alfabeta":
        a = r.choice([0.6, 0.8, 0.9, 1.2, 1.5, 2.0])
        se = r.choice([5, 6, 7, 8, 9, 10, 12])
        u, var = a + b * mrp, (b * sm) ** 2 + se ** 2
        s = sqrt(var)
        S = u / s
        _pen(u, 1), _pen(b * sm, 1)  # én desimal i prosent, så tre desimaler som brøk er nok
        if abs(S - mrp / sm) < 0.02 or (a > 0) == (S > mrp / sm):
            raise Avvis("alfa over null, men lavere Sharpe-rate enn markedet, er poenget her")
        q = (f"<p>A regression of the annual excess returns of {fond} on those of the market gives {AP} = {_pt(a)}, {BP} = {_et(b)} and a "
             f"firm-specific standard deviation {SE} = {se}%. The market has a risk premium of {_pt(mrp)} and a standard deviation of {sm}%.</p>"
             f"<p>If the estimates hold in the future, what is the Sharpe ratio of the fund?</p>")
        kand = [
            (u / (b * sm + se), "The two standard deviations are added. Only variances can be added."),
            (b * mrp / s, f"{AP} is left out of the excess return. The fund is expected to earn it on top of the pay for market risk."),
            (u / (b * sm), "Only the market risk is in the denominator. The Sharpe ratio charges for the firm-specific risk too."),
            (u / se, "Only the firm-specific risk is in the denominator. The market risk is missing."),
            (u / sm, "The risk of the market is used instead of the risk of the fund."),
        ]
        kort = (f"<p><b>{tall(S, 3)}.</b> Excess return: {_par(a)} + {_et(b)} × {_pt(mrp)} = {_pt(u)}. Risk: √({_et(b * sm, 1)}<sup>2</sup> + "
                f"{se}<sup>2</sup>) = {prosent_tekst(s, 3)}. The market has {tall(mrp / sm, 3)}.</p>")
        full = (f"<p><b>The regression holds everything you need.</b> In the single-index model the excess return is alpha plus beta times the premium. "
                f"The risk is a market part and a firm-specific part.</p>"
                f"<p><b>Step 1: the expected excess return.</b> {AP} + {BP} × premium = {_par(a)} + {_et(b)} × {_pt(mrp)} = {_pt(u)}. It is already "
                f"above {RF}, so there is nothing to take away.</p>"
                f"<p><b>Step 2: the total risk.</b> {SGP}<sup>2</sup> = ({_et(b)} × {sm}%)<sup>2</sup> + ({se}%)<sup>2</sup>. In percent that is "
                f"{_et(b * sm, 1)}<sup>2</sup> + {se}<sup>2</sup> = {tall(var, 2)}, so {SGP} = {prosent_tekst(s, 3)}.</p>"
                f"<p><b>Step 3: divide.</b> {_pt(u)}/{prosent_tekst(s, 3)} = <b>{tall(S, 3)}</b>. The market has {_pt(mrp)}/{sm}% = {tall(mrp / sm, 3)}, so "
                f"alone the fund is {'better' if S > mrp / sm else 'worse'}"
                + (", although alpha is positive" if a > 0 and S < mrp / sm else "") + ".</p>"
                f"<p><b>Check:</b> the total risk must be above {_et(b * sm, 1)}% and above {se}%, but below their sum. It is.</p>"
                f"<p><b>Remember:</b> add variances, never standard deviations.</p>")
        return _rate(r, q, S, kand, kort, full, hjelp=H_INDEKSMODELL, abs_=0.0041)  # godtar varianser rundet til tre desimaler

    # maaned: fra månedstall til årlig Sharpe-rate
    n = r.choice([36, 48, 60])
    # Hele tideler av en prosent: 0.75 % blir 0.008 med tre desimaler og flytter svaret 7 %.
    rfm = r.choice([0.2, 0.3])
    um, s = r.choice([0.4, 0.5, 0.6, 0.7, 0.8]), r.choice([3.2, 3.5, 3.8, 4.0, 4.4, 4.8, 5.0, 5.5])
    rpm = um + rfm
    Sm = um / s
    S = Sm * sqrt(12)
    q = (f"<p>You have {n} months of returns for {fond}. The average monthly return is {_pt(rpm, 2)} and the monthly standard deviation is {_pt(s)}. "
         f"The risk-free rate is {_pt(rfm, 2)} per month.</p><p>What is the annual Sharpe ratio of the fund? Annualise without compounding.</p>")
    kand = [
        (Sm, "This is the ratio for one month. It must be scaled up to a year."),
        (Sm * 12, "The return is scaled to a year while the standard deviation is still monthly."),
        (rpm / s * sqrt(12), f"{RF} is missing. The ratio uses the return above the risk-free rate."),
        (Sm / sqrt(12), "The standard deviation is multiplied by 12 and the return by √12. It is the other way around."),
    ]
    kort = (f"<p><b>{tall(S, 3)}.</b> Per year: excess return {_pt(um, 2)} × 12 = {_pt(12 * um)} and standard deviation {_pt(s)} × √12 = "
            f"{prosent_tekst(s * sqrt(12), 3)}. The ratio is {_pt(12 * um)}/{prosent_tekst(s * sqrt(12), 3)}.</p>")
    full = (f"<p><b>Why the two parts scale differently.</b> Returns add up over the months, so the average grows by 12. When returns are "
            f"independent from month to month, the variance also grows by 12. The standard deviation is the root of the variance, so it grows by √12 "
            f"only.</p>"
            f"<p><b>Step 1: the monthly excess return.</b> {_pt(rpm, 2)} − {_pt(rfm, 2)} = {_pt(um, 2)}.</p>"
            f"<p><b>Step 2: to a year.</b> Return: {_pt(um, 2)} × 12 = {_pt(12 * um)}. Standard deviation: {_pt(s)} × √12 = {prosent_tekst(s * sqrt(12), 3)}.</p>"
            f"<p><b>Step 3: divide.</b> {_pt(12 * um)}/{prosent_tekst(s * sqrt(12), 3)} = <b>{tall(S, 3)}</b>.</p>"
            f"<p><b>Check:</b> the monthly ratio is {tall(Sm, 3)}. Times √12 = {tall(sqrt(12), 3)} it gives the same answer.</p>"
            f"<p><b>Remember:</b> averages and alphas × 12, standard deviations and Sharpe ratios × √12. This rule {IKKE26}</p>")
    return _rate(r, q, S, kand, kort, full, hjelp=H_MAANED, abs_=0.0026)


# ---------------------------------------------------------------------------
# emh-ir · Informasjonsraten
# ---------------------------------------------------------------------------
@_fam("emh-ir", ["gitt", "varians", "r2", "full"], tittel="Information ratio of an active fund",
      hjelp=hjelp3(
          "The information ratio measures how much alpha a fund delivers per unit of the risk it takes by being different from the index. "
          "That risk is the firm-specific one.",
          f"IR<sub>P</sub> = {AP}/{SE}. The firm-specific risk comes from the variance split {SGP}<sup>2</sup> = "
          f"{BP}<sup>2</sup>{SGM}<sup>2</sup> + {SE2}, which is on the formula sheet. The information ratio is not on the autumn 2026 sheet. R<sup>2</sup> is the share "
          f"of the variance that follows the market.",
          f"<p><b>Step 1: alpha.</b> If it is not given, take the return of the fund minus the CAPM return for its beta.</p>"
          f"<p><b>Step 2: the firm-specific variance.</b> Take the market part away from the total variance. Do it in variances, then take the "
          f"square root.</p>"
          f"<p><b>Step 3: divide.</b> Alpha over the firm-specific standard deviation.</p>"
          f"<p><b>Watch out:</b> standard deviations cannot be subtracted from each other. Total risk belongs in the Sharpe ratio, not here.</p>"))
def _ir(r, form):
    fond = r.choice(FOND)
    rf, mrp = _marked(r)
    rm, sm = rf + mrp, r.choice([14, 15, 16, 18, 20])
    b = r.choice([0.8, 0.9, 1.1, 1.15, 1.2, 1.25])
    a = r.choice([0.9, 1.2, 1.4, 1.5, 1.8, 2.0, 2.1, 2.4, 2.7, 3.0])
    krav = rf + b * mrp
    rp = krav + a
    hva = (f"<p><b>What it measures.</b> To earn alpha the fund must hold something other than the index. That brings firm-specific risk, which the "
           f"index investor does not have. The information ratio is the alpha you get for each unit of that extra risk.</p>")

    if form == "gitt":
        _pen(krav), _pen(rp, 1)
        se = r.choice([4, 5, 6, 7, 8, 9])
        v = a / se
        q = (f"<p>{fond} returned {_pt(rp)} a year on average. Its beta is {_et(b)} and its firm-specific standard deviation is {SE} = {se}%. The "
             f"market returned {_pt(rm)} a year and the risk-free rate was {_pt(rf)}.</p><p>What is the information ratio of the fund?</p>")
        kand = [((rp - rm) / se, "The return above the market is used instead of alpha. A beta different from 1 must be charged for first."),
                ((rp - rf) / se, "The whole excess return is in the numerator. Most of it is pay for market risk."),
                ((rp - b * rm) / se, f"The CAPM return is computed as β × {RM}. It starts at {RF}."),
                ((rp - rf - b * rm) / se, f"Beta is multiplied by {RM} instead of by the premium {RM} − {RF}.")]
        kort = (f"<p><b>{tall(v, 3)}.</b> Alpha: {_pt(rp)} − ({_pt(rf)} + {_et(b)} × {_pt(mrp)}) = {_pt(a)}. Divided by {se}% it gives "
                f"{tall(v, 3)}.</p>")
        full = (hva + f"<p><b>Step 1: the CAPM return.</b> {_pt(rf)} + {_et(b)} × ({_pt(rm)} − {_pt(rf)}) = {_pt(krav)}.</p>"
                f"<p><b>Step 2: alpha.</b> {_pt(rp)} − {_pt(krav)} = {_pt(a)}.</p>"
                f"<p><b>Step 3: divide by the firm-specific risk.</b> {_pt(a)}/{se}% = <b>{tall(v, 3)}</b>.</p>"
                f"<p><b>Check:</b> alpha is small next to the extra risk. On average the fund beats its passive twin by {tall(a, 1)} percentage points a "
                f"year, but a single year can easily land {se} points above or below that. A ratio far above 1 would be hard to believe.</p>"
                f"<p><b>Remember:</b> alpha over firm-specific risk. Total risk belongs in the Sharpe ratio. The information ratio {IKKE26}</p>")
        return _rate(r, q, v, kand, kort, full)

    if form == "varians":
        s = r.choice(range(16, 31))
        var = s ** 2 - (b * sm) ** 2
        _pen(b * sm, 1)
        if not 16 <= var <= 170 or s - b * sm < 0.6 or s <= sm:
            raise Avvis("firmaspesifikk risiko utenfor området")
        se = sqrt(var)
        v = a / se
        q = (f"<p>{fond} has an alpha of {_pt(a)} a year, a beta of {_et(b)} and a standard deviation of {s}%. The standard deviation of the "
             f"market is {sm}%.</p><p>What is the information ratio of the fund?</p>")
        kand = [(a / s, "Alpha is divided by the total risk of the fund. Only the risk that does not follow the market belongs here."),
                (a / (s - b * sm), "The market part is subtracted from the standard deviation. Only variances can be subtracted."),
                (a / sqrt(s ** 2 - sm ** 2), "Beta is left out when the market part is removed."),
                (a / (b * sm), "Alpha is divided by the market risk of the fund. That part is what the ratio should leave out.")]
        kort = (f"<p><b>{tall(v, 3)}.</b> {SE2} = {s}<sup>2</sup> − ({_et(b)} × {sm})<sup>2</sup> = {_et(var, 0, 2)}, so {SE} = {prosent_tekst(se, 3)}. "
                f"{_pt(a)}/{prosent_tekst(se, 3)} = {tall(v, 3)}.</p>")
        full = (hva + f"<p><b>Step 1: the market part of the risk.</b> {_et(b)} × {sm}% = {_pt(b * sm)}.</p>"
                f"<p><b>Step 2: the rest, in variances.</b> {s}<sup>2</sup> − {_et(b * sm, 1)}<sup>2</sup> = {s * s} − {_et((b * sm) ** 2, 0, 2)} = "
                f"{_et(var, 0, 2)}. The square root is {prosent_tekst(se, 3)}.</p>"
                f"<p><b>Step 3: divide.</b> {_pt(a)}/{prosent_tekst(se, 3)} = <b>{tall(v, 3)}</b>.</p>"
                f"<p><b>Check:</b> {_et(b * sm, 1)}<sup>2</sup> + {tall(se, 3)}<sup>2</sup> = {s * s}, the total variance. The two standard deviations add "
                f"up to more than {s}%, as they should.</p>"
                f"<p><b>Remember:</b> split the variance first, then take the root. The information ratio {IKKE26}</p>")
        return _rate(r, q, v, kand, kort, full, abs_=0.0041)  # godtar varianser rundet til tre desimaler

    if form == "r2":
        R2, s = r.choice([0.64, 0.75, 0.84, 0.91, 0.8, 0.88]), r.choice([16, 18, 20, 21, 22, 24, 25])
        se = s * sqrt(1 - R2)
        v = a / se
        q = (f"<p>You regress the annual excess returns of {fond} on those of the market. Alpha is {_pt(a)} a year and R<sup>2</sup> is {_et(R2)}. The "
             f"standard deviation of the fund is {s}%.</p><p>What is the information ratio of the fund?</p>")
        kand = [(a / (s * (1 - R2)), "The share 1 − R<sup>2</sup> is used directly on the standard deviation. It is a share of the variance."),
                (a / (s * sqrt(R2)), "This is the risk that follows the market. The ratio uses the other part."),
                (a / s, "Alpha is divided by the total risk of the fund. Only the risk that does not follow the market belongs here."),
                (a / (s * R2), "R<sup>2</sup> is used directly on the standard deviation. It is a share of the variance and it is the market part.")]
        kort = (f"<p><b>{tall(v, 3)}.</b> The firm-specific share of the variance is 1 − {_et(R2)} = {_et(1 - R2)}. {SE} = {s}% × √{_et(1 - R2)} = "
                f"{prosent_tekst(se, 3)}. {_pt(a)}/{prosent_tekst(se, 3)} = {tall(v, 3)}.</p>")
        full = (hva + f"<p><b>What R<sup>2</sup> tells you.</b> It is the share of the fund's variance that follows the market. The rest is "
                f"firm-specific.</p>"
                f"<p><b>Step 1: the firm-specific share.</b> 1 − {_et(R2)} = {_et(1 - R2)} of the variance.</p>"
                f"<p><b>Step 2: the firm-specific risk.</b> {SE} = {SGP}√(1 − R<sup>2</sup>) = {s}% × {_et(sqrt(1 - R2), 2, 4)} = {prosent_tekst(se, 3)}.</p>"
                f"<p><b>Step 3: divide.</b> {_pt(a)}/{prosent_tekst(se, 3)} = <b>{tall(v, 3)}</b>.</p>"
                f"<p><b>Check:</b> with R<sup>2</sup> equal to 1 the fund is just the index with some borrowing or bills. Then there is no extra risk and no "
                f"way to earn alpha.</p>"
                f"<p><b>Remember:</b> R<sup>2</sup> splits the variance, so take the square root of the share. The information ratio {IKKE26}</p>")
        return _rate(r, q, v, kand, kort, full)

    # full: alt må regnes ut fra avkastningene
    _pen(krav), _pen(rp, 1), _pen(b * sm, 1)
    s = r.choice(range(16, 31))
    var = s ** 2 - (b * sm) ** 2
    if not 16 <= var <= 170 or s - b * sm < 0.6 or s == sm:
        raise Avvis("firmaspesifikk risiko utenfor området")
    se = sqrt(var)
    v = a / se
    data = _tabell(["", "Average return", "Std. deviation", "Beta"],
                   [[fond, _pt(rp), f"{s}%", _et(b)], ["Market index", _pt(rm), f"{sm}%", "1.00"]])
    q = f"<p>The risk-free rate is {_pt(rf)}. Annual figures for a fund and the market index:</p>{data}<p>What is the information ratio of {fond}?</p>"
    kand = [(a / s, "Alpha is divided by the total risk of the fund. Only the risk that does not follow the market belongs here."),
            ((rp - rm) / se, "The return above the market is used instead of alpha. A beta different from 1 must be charged for first."),
            (a / (s - b * sm), "The market part is subtracted from the standard deviation. Only variances can be subtracted."),
            ((rp - rf) / s, "This is the Sharpe ratio: the whole excess return over the total risk.")]
    kort = (f"<p><b>{tall(v, 3)}.</b> Alpha: {_pt(rp)} − ({_pt(rf)} + {_et(b)} × {_pt(mrp)}) = {_pt(a)}. {SE} = √({s}<sup>2</sup> − "
            f"{_et(b * sm, 1)}<sup>2</sup>) = {prosent_tekst(se, 3)}. The ratio is {tall(v, 3)}.</p>")
    full = (hva + f"<p><b>Step 1: alpha.</b> The CAPM return is {_pt(rf)} + {_et(b)} × ({_pt(rm)} − {_pt(rf)}) = {_pt(krav)}. The fund earned "
            f"{_pt(rp)}, so alpha is {_pt(a)}.</p>"
            f"<p><b>Step 2: the firm-specific risk.</b> The market part is {_et(b)} × {sm}% = {_pt(b * sm)}. In variances: {s * s} − "
            f"{_et((b * sm) ** 2, 0, 2)} = {_et(var, 0, 2)}. The square root is {prosent_tekst(se, 3)}.</p>"
            f"<p><b>Step 3: divide.</b> {_pt(a)}/{prosent_tekst(se, 3)} = <b>{tall(v, 3)}</b>.</p>"
            f"<p><b>Check:</b> the best mix of the fund and the index has a squared Sharpe ratio of {tall(mrp / sm, 4)}<sup>2</sup> + "
            f"{tall(v, 4)}<sup>2</sup>. The square root is {tall(sqrt((mrp / sm) ** 2 + v ** 2), 3)}. The index alone has {tall(mrp / sm, 3)}. A positive alpha "
            f"always helps.</p>"
            f"<p><b>Remember:</b> alpha for the numerator, firm-specific risk for the denominator. The information ratio {IKKE26}</p>")
    return _rate(r, q, v, kand, kort, full, abs_=0.0041)  # godtar varianser rundet til tre desimaler


# ---------------------------------------------------------------------------
# emh-ranger · Hvilket fond for hvilken investor?
# ---------------------------------------------------------------------------
H_RANGER = hjelp3(
    "The best fund depends on what else the investor owns. Is it all she has, or a small part of a diversified portfolio? That decides "
    "which risk she really carries.",
    f"All the risky money in one fund: the highest Sharpe ratio ({RP} − {RF})/{SGP}. A small part of a diversified portfolio: the highest "
    f"alpha, {RP} − [{RF} + {BP}({RM} − {RF})]. Only the Sharpe ratio is on the autumn 2026 sheet.",
    "<p><b>Step 1: read the investor, not the table.</b> Does she put all her risky money in one fund or does she own the market "
    "already?</p>"
    "<p><b>Step 2: choose the measure.</b> All the risk counts for the first investor. For the second, firm-specific risk disappears "
    "in the rest of the portfolio, so only beta is charged for.</p>"
    "<p><b>Step 3: compute the measure for every fund</b> and include the index as an alternative. The index has an alpha of zero. If the table gives "
    "alpha instead of the return, the excess return is alpha plus beta times the market risk premium.</p>"
    "<p><b>Watch out:</b> the highest average return answers neither question.</p>")

H_MODELL = hjelp3(
    "Alpha is measured against a model. If the model misses a source of return, pay for that exposure is mistaken for skill.",
    "An alpha counts only when it is significant: |t| above 1.96. Use the model with the most factors. An alpha that disappears when "
    "size, value or momentum is added was pay for that exposure. These rules are not on the formula sheet.",
    "<p><b>Step 1: throw out noise.</b> Look at the t-values. An alpha that is not significant cannot be told from zero, however "
    "large it is.</p>"
    "<p><b>Step 2: choose the model.</b> Compare the alpha in the small model with the alpha in the large one. What happens when the "
    "factors come in?</p>"
    "<p><b>Step 3: decide.</b> Skill needs an alpha above zero that is significant after all the factors.</p>"
    "<p><b>Watch out:</b> you can buy exposure to small firms or winners with a cheap index product, so it is not worth an active "
    "fee.</p>")

INVESTOR = ["Ingrid", "Mari", "Kaja", "Silje", "Nora", "Hedda"]
INVESTOR2 = ["Jonas", "Nils", "Emil", "Sander", "Oskar", "Vegard"]


def _fondsett(r, n, krav):
    """n fond og en indeks med tall som er mulige (σ er minst β·σ_M) og som oppfyller krav(fond, indeks)."""
    for _ in range(3000):
        rf, mrp = _marked(r)
        sm = r.choice([14, 15, 16, 17, 18])
        ind = dict(navn="The index fund", r=rf + mrp, s=sm, b=1.0, a=0.0, S=mrp / sm, T=mrp, IR=0.0, rf=rf, mrp=mrp, sm=sm)
        fond = []
        for navn in r.sample(FOND, n):
            b = r.choice([0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.3, 1.4])
            s = r.choice(range(9, 33))
            if s < b * sm + 0.8 or s > b * sm + 14:
                break
            rp = rund(rf + b * mrp + r.uniform(-2.0, 3.2), 1)
            f = dict(navn=navn, r=rp, s=s, b=b, a=rp - rf - b * mrp, S=(rp - rf) / s, T=(rp - rf) / b)
            f["IR"] = f["a"] / sqrt(s ** 2 - (b * sm) ** 2)
            if f["S"] <= 0.1:
                break
            fond.append(f)
        if len(fond) < n or len({f["b"] for f in fond}) < n or len({f["s"] for f in fond}) < n:
            continue
        if any(abs(f["r"] - g["r"]) < 0.3 for i, f in enumerate(fond + [ind]) for g in (fond + [ind])[:i]):
            continue
        if krav(fond, ind):
            return fond, ind
    raise Avvis("fant ikke et sett der rangeringene er uenige")


def _liten(f, ind, w=0.03):
    """Sharpe-raten til indeksen med w av pengene flyttet til fondet. Skal være høyest for fondet med høyest alfa."""
    u = (1 - w) * ind["mrp"] + w * (f["r"] - ind["rf"])
    return u / sqrt((1 - w) ** 2 * ind["s"] ** 2 + 2 * w * (1 - w) * f["b"] * ind["s"] ** 2 + w ** 2 * f["s"] ** 2)


def _best(liste, k):
    """Den beste på målet k og avstanden ned til nummer to."""
    o = sorted(liste, key=lambda f: -f[k])
    return o[0], o[0][k] - o[1][k]


def _datatab(fond, ind):
    return _tabell(["", "Return", "Std. dev.", "Beta"],
                   [[f["navn"], _pt(f["r"]), f"{f['s']}%", _et(f["b"])] for f in fond]
                   + [["Market index", _pt(ind["r"]), f"{ind['s']}%", "1.00"]])


def _maaltab(fond, ind):
    return _tabell(["", "Sharpe", "Alpha", "Treynor"],
                   [[f["navn"], tall(f["S"], 3), prosent_tekst(f["a"], 2), prosent_tekst(f["T"], 2)] for f in fond]
                   + [["Market index", tall(ind["S"], 3), "0.00%", prosent_tekst(ind["T"], 2)]])


def _hvorfor_ikke(f, fond, ind, mål):
    """Fella for et galt fond: hva som lokker med det, og dets eget tall på målet som teller."""
    alle = fond + [ind]
    eget = (f"Its Sharpe ratio is {tall(f['S'], 3)}." if mål == "S" else f"Its alpha is {prosent_tekst(f['a'], 2)}.")
    if f is ind:
        return ("The index has no firm-specific risk, but that alone does not make it best. Which one pays most per unit of total risk? "
                + eget)
    if mål == "S" and f is _best(alle, "a")[0]:
        return ("It has the highest alpha. Alpha charges only for beta, while this investor carries the firm-specific risk too. " + eget)
    if mål == "a" and f is _best(fond, "S")[0]:
        return ("It has the highest " + ("return and the highest " if f is _best(alle, "r")[0] else "") + "Sharpe ratio of the active funds. That ratio "
                "charges for risk that disappears next to everything else in the portfolio. " + eget)
    if f is _best(alle, "r")[0]:
        return "It has the highest return. That says nothing before you have charged for the risk behind it. " + eget
    if f["s"] == min(g["s"] for g in alle):
        return "It has the lowest standard deviation. Low risk is only good if the return does not fall even more. " + eget
    if f["b"] == min(g["b"] for g in alle):
        return "It has the lowest beta. That lowers the required return, but it is no reason to buy on its own. " + eget
    return "It looks balanced, but another choice pays more for the risk that counts here. " + eget


@_fam("emh-ranger", ["hele", "del", "to", "indeks", "modell", "ingen", "plukker", "alfatabell"],
      tittel="Which fund for which investor?", hjelp=H_RANGER)
def _ranger(r, form):
    kvinne, mann = r.choice(INVESTOR), r.choice(INVESTOR2)

    if form == "hele":
        def krav(fond, ind):
            (s1, ds), (a1, da), (r1, _) = _best(fond + [ind], "S"), _best(fond, "a"), _best(fond, "r")
            return s1 is not ind and ds > 0.03 and s1 is not a1 and s1 is not r1 and da > 0.3
        fond, ind = _fondsett(r, 3, krav)
        rett = _best(fond, "S")[0]
        q = (f"<p>{kvinne} will put all her risky money in one of the funds below and combine it with bills. She owns nothing else. The "
             f"figures are annual and are expected to hold in the future. She can borrow and lend at the risk-free rate of {_pt(ind['rf'])}.</p>"
             f"{_datatab(fond, ind)}<p>Which one should she choose?</p>")
        alt = [R(rett["navn"])] + [F(f["navn"], _hvorfor_ikke(f, fond, ind, "S")) for f in fond + [ind] if f is not rett]
        kort = (f"<p><b>{rett['navn']}.</b> She carries all the risk of the fund, so the Sharpe ratio decides: ({_pt(rett['r'])} − {_pt(ind['rf'])})/"
                f"{rett['s']}% = {tall(rett['S'], 3)}. The index has {tall(ind['S'], 3)}. Her risk aversion only decides how much she puts in it.</p>")
        aa = _best(fond, "a")[0]
        full = (f"<p><b>Start with the investor.</b> {kvinne} holds one fund and bills. Nothing else in her portfolio can remove the firm-specific "
                f"risk of the fund, so all of its standard deviation counts. The right charge is the Sharpe ratio.</p>"
                f"<p><b>Step 1: the Sharpe ratios.</b> Return minus {_pt(ind['rf'])}, divided by the standard deviation.</p>{_maaltab(fond, ind)}"
                f"<p><b>Step 2: pick the highest.</b> {rett['navn']} pays {tall(rett['S'], 3)} per unit of risk.</p>"
                f"<p><b>Step 3: see why alpha misleads here.</b> {aa['navn']} has the highest alpha, {prosent_tekst(aa['a'], 2)}. With a standard "
                f"deviation of {aa['s']}% and a beta of {_et(aa['b'])}, much of its risk is firm-specific and she would carry it.</p>"
                f"<p><b>Check:</b> mix {rett['navn']} with bills or a loan until the risk is {aa['s']}%. That gives {_pt(ind['rf'])} + "
                f"{_et(rett['S'], 3, 4)} × {aa['s']}% = {prosent_tekst(ind['rf'] + rett['S'] * aa['s'], 2)}, more than the {_pt(aa['r'])} from "
                f"{aa['navn']}.</p>"
                f"<p><b>Remember:</b> the whole portfolio means Sharpe. A small part of a diversified portfolio means alpha.</p>")
        return sporsmal(q, alt, kort, full)

    if form in ("del", "ingen"):
        ingen = form == "ingen"

        def krav(fond, ind):
            (a1, da), (t1, _), (s1, ds), (r1, _) = (_best(fond, k) for k in "aTSr")
            if ingen:
                return a1["a"] < -0.25 and sum(f["r"] > ind["r"] for f in fond) >= 2 and a1 is not r1
            return (a1["a"] > 0.7 and da > 0.4 and a1 is t1 and a1 is _best(fond, "IR")[0] and a1 is not s1 and ds > 0.02 and a1 is not r1
                    and a1 is max(fond, key=lambda f: _liten(f, ind)) and _liten(a1, ind) > ind["S"])
        fond, ind = _fondsett(r, 3, krav)
        a1, s1, r1 = (_best(fond, k)[0] for k in "aSr")
        ALT0 = "None of them, he should stay in the index fund"
        q = (f"<p>{mann} has almost all his money in a broad index fund. He thinks about moving {r.choice(['2%', '3%', '4%'])} of it to one of the "
             f"funds below. The figures are annual and are expected to hold in the future. The risk-free rate is {_pt(ind['rf'])} and the CAPM "
             f"gives the fair return.</p>{_datatab(fond, ind)}<p>Which fund should he choose?</p>")
        if ingen:
            alt = [R(ALT0)]
            for f in fond:
                alt.append(F(f["navn"], (
                    "It has the highest return, but its beta requires even more. " if f is r1 else
                    "It has the highest Sharpe ratio of the three, but he does not carry the total risk. The question is what the fund earns beyond "
                    "its beta. " if f is s1 else "It has the lowest beta, so it needs to earn less than the others. It earns even less than that. "
                    if f["b"] == min(g["b"] for g in fond) else "Compare its return with what its beta requires before you buy. ")
                    + f"Its alpha is {prosent_tekst(f['a'], 2)}."))
            kort = ("<p><b>None of them.</b> For a small part of a diversified portfolio alpha decides. All three are below zero: "
                    + ", ".join(prosent_tekst(f["a"], 2) for f in fond[:2]) + f" and {prosent_tekst(fond[2]['a'], 2)}. The index has zero.</p>")
        else:
            alt = ([R(a1["navn"])] + [F(f["navn"], _hvorfor_ikke(f, fond, ind, "a")) for f in fond if f is not a1]
                   + [F(ALT0, "Staying put is right only when no fund earns more than its beta requires. Work out the alpha of all three.")])
            kort = (f"<p><b>{a1['navn']}.</b> Next to the index fund only beta counts, so alpha decides: {_pt(a1['r'])} − ({_pt(ind['rf'])} + "
                    f"{_et(a1['b'])} × {_pt(ind['mrp'])}) = {prosent_tekst(a1['a'], 2)}. No other fund has more.</p>")
        full = (f"<p><b>Start with the investor.</b> {mann} already owns the whole market. When he adds a little of a fund, its firm-specific risk almost "
                f"disappears among all the other shares. Only its beta stays. So he should charge the fund for beta and look at what is left, which is "
                f"alpha.</p>"
                f"<p><b>Step 1: the required returns.</b> {_pt(ind['rf'])} + β × {_pt(ind['mrp'])}. "
                + ". ".join(f"{f['navn']}: {_pt(ind['rf'] + f['b'] * ind['mrp'])}" for f in fond) + ".</p>"
                f"<p><b>Step 2: the alphas.</b> Actual return minus required return.</p>{_maaltab(fond, ind)}"
                + (f"<p><b>Step 3: decide.</b> Every alpha is below zero. {r1['navn']} earned more than the index, but only because it carries more "
                   f"market risk. He gets that risk cheaper from the index fund and a loan.</p>" if ingen else
                   f"<p><b>Step 3: decide.</b> {a1['navn']} has the highest alpha. {s1['navn']} has the highest Sharpe ratio of the three, but that number "
                   f"charges for risk he will not notice.</p>")
                + f"<p><b>Check:</b> the Treynor ratio gives the same verdict. {'No fund is above the' if ingen else a1['navn'] + ' has the highest and it is above the'} "
                  f"{_pt(ind['mrp'])} of the index.</p>"
                  f"<p><b>Remember:</b> a small part of a diversified portfolio means alpha. The index is always an alternative and its alpha is zero.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "to":
        def krav(fond, ind):
            (s1, ds), (a1, da), (t1, _) = _best(fond, "S"), _best(fond, "a"), _best(fond, "T")
            return (s1 is not a1 and a1 is t1 and a1 is _best(fond, "IR")[0] and ds > 0.04 and da > 0.6 and a1["a"] > 0.7 and s1["S"] > ind["S"] + 0.02 and s1["a"] > 0
                    and a1 is max(fond, key=lambda f: _liten(f, ind)))
        fond, ind = _fondsett(r, 2, krav)
        s1, a1 = _best(fond, "S")[0], _best(fond, "a")[0]
        q = (f"<p>{kvinne} will put all her risky money in one fund and the rest in bills. {mann} has nearly all his money in a broad index fund and will "
             f"move a small part of it to one fund. Both can choose between the two funds below. They can borrow and lend at the risk-free rate of "
             f"{_pt(ind['rf'])}. The CAPM gives the fair return.</p>{_datatab(fond, ind)}<p>Which fund suits each of them?</p>")
        par = lambda x, y: f"{x['navn']} for {kvinne}, {y['navn']} for {mann}"
        alt = [R(par(s1, a1)),
               F(par(a1, s1), "The two measures have changed places. Who carries all the risk of the fund and who carries only its beta?"),
               F(f"{a1['navn']} for both", f"This fund earns most beyond its beta. But one of the two carries the whole standard deviation of {a1['s']}% and "
                                          f"should charge for that."),
               F(f"{s1['navn']} for both", "This fund pays most per unit of total risk. But one of the two owns the market already and does not carry the "
                                          "total risk.")]
        kort = (f"<p><b>{par(s1, a1)}.</b> She carries all the risk: Sharpe {tall(s1['S'], 3)} against {tall(a1['S'], 3)}. He carries only the beta: "
                f"alpha {prosent_tekst(a1['a'], 2)} against {prosent_tekst(s1['a'], 2)}.</p>")
        full = (f"<p><b>Two investors, two charges for risk.</b> {kvinne} owns nothing but the fund and bills, so every bit of its standard deviation is hers. "
                f"{mann} owns the market already, so the firm-specific part disappears and only beta is left.</p>"
                f"<p><b>Step 1: the measures.</b></p>{_maaltab(fond, ind)}"
                f"<p><b>Step 2: {kvinne}.</b> The highest Sharpe ratio is ({_pt(s1['r'])} − {_pt(ind['rf'])})/{s1['s']}% = {tall(s1['S'], 3)}. That is "
                f"{s1['navn']}.</p>"
                f"<p><b>Step 3: {mann}.</b> The highest alpha is {_pt(a1['r'])} − ({_pt(ind['rf'])} + {_et(a1['b'])} × {_pt(ind['mrp'])}) = "
                f"{prosent_tekst(a1['a'], 2)}. That is {a1['navn']}.</p>"
                f"<p><b>Check:</b> the market part of the risk in {a1['navn']} is {_et(a1['b'])} × {ind['s']}% = {_pt(a1['b'] * ind['s'])} out of {a1['s']}%. The "
                f"rest is firm-specific. She would carry all of it and he would hardly notice it.</p>"
                f"<p><b>Remember:</b> the same table gives two answers. Read the investor first.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "indeks":
        def krav(fond, ind):
            (s1, ds), (a1, _), (r1, _) = _best(fond + [ind], "S"), _best(fond, "a"), _best(fond, "r")
            return s1 is ind and ds > 0.03 and a1["a"] > 0.6 and a1 is not r1 and r1["r"] > ind["r"] + 0.5
        fond, ind = _fondsett(r, 3, krav)
        a1, r1 = _best(fond, "a")[0], _best(fond, "r")[0]
        q = (f"<p>{kvinne} is about to start saving. Her adviser has found three active funds and an index fund. She will choose one of the four and hold "
             f"it together with bills. The figures are annual, after fees and are expected to hold in the future. She can borrow and lend at the risk-free rate of "
             f"{_pt(ind['rf'])}.</p>{_datatab(fond, ind)}<p>Which one gives her the best portfolio?</p>")
        alt = [R("The index fund")] + [F(f["navn"], _hvorfor_ikke(f, fond, ind, "S")) for f in fond]
        kort = (f"<p><b>The index fund.</b> She holds one fund only, so the Sharpe ratio decides. The index has ({_pt(ind['r'])} − {_pt(ind['rf'])})/{ind['s']}% = "
                f"{tall(ind['S'], 3)}. The best active fund has {tall(_best(fond, 'S')[0]['S'], 3)}.</p>")
        full = (f"<p><b>Start with the investor.</b> She holds one fund and bills. All the standard deviation of that fund is hers, so she should have the "
                f"most excess return per unit of it.</p>"
                f"<p><b>Step 1: the Sharpe ratios.</b></p>{_maaltab(fond, ind)}"
                f"<p><b>Step 2: pick the highest.</b> No active fund reaches the {tall(ind['S'], 3)} of the index.</p>"
                f"<p><b>Step 3: what about the alpha of {a1['navn']}?</b> It is {prosent_tekst(a1['a'], 2)}, so the manager does something right. But the fund is "
                f"poorly diversified on its own. That alpha is worth buying only as a small addition to the index fund.</p>"
                f"<p><b>Check:</b> to get a return of {_pt(r1['r'])}, as in {r1['navn']}, she can borrow and put {_et((r1['r'] - ind['rf']) / ind['mrp'], 2, 2)} of "
                f"her money in the index. The risk is then {prosent_tekst((r1['r'] - ind['rf']) / ind['S'], 1)}, below the {r1['s']}% of that "
                f"fund.</p>"
                f"<p><b>Remember:</b> a high return and even a positive alpha can come with too much risk for someone who owns nothing else.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "plukker":
        def krav(fond, ind):
            (s1, _), (a1, da), (r1, _) = _best(fond, "S"), _best(fond, "a"), _best(fond, "r")
            # Informasjonsraten og Treynor-raten er pensum her. De må peke på samme forvalter som alfa, ellers har spørsmålet to svar.
            return (s1 is not a1 and r1 is not a1 and s1 is not r1 and a1["a"] > 0.9 and da > 0.4
                    and a1 is _best(fond, "T")[0] and a1 is _best(fond, "IR")[0]
                    and a1 is max(fond, key=lambda f: _liten(f, ind)))
        fond, ind = _fondsett(r, 4, krav)
        a1, s1 = _best(fond, "a")[0], _best(fond, "S")[0]
        q = (f"<p>A pension fund evaluates its four managers for the last ten years. Each runs a small part of the money. The figures are annual averages "
             f"and the risk-free rate was {_pt(ind['rf'])}. The CAPM gives the fair return.</p>{_datatab(fond, ind)}<p>Which manager was best at picking "
             f"shares?</p>")
        alt = [R(a1["navn"])] + [F(f["navn"], _hvorfor_ikke(f, fond, ind, "a")) for f in fond if f is not a1]
        kort = (f"<p><b>{a1['navn']}.</b> Picking shares well means earning more than the beta requires: {_pt(a1['r'])} − ({_pt(ind['rf'])} + {_et(a1['b'])} × "
                f"{_pt(ind['mrp'])}) = {prosent_tekst(a1['a'], 2)}. No other manager has a higher alpha.</p>")
        full = (f"<p><b>What good picking looks like.</b> A manager can always raise the return by taking more market risk. That is not picking. Picking is what is "
                f"left when the pay for beta is taken away: alpha.</p>"
                f"<p><b>Step 1: the required returns.</b> {_pt(ind['rf'])} + β × ({_pt(ind['r'])} − {_pt(ind['rf'])}).</p>"
                f"<p><b>Step 2: the alphas.</b> Actual minus required.</p>{_maaltab(fond, ind)}"
                f"<p><b>Step 3: decide.</b> {a1['navn']} added {prosent_tekst(a1['a'], 2)} a year. {_best(fond, 'r')[0]['navn']} had the highest return, but with a beta of "
                f"{_et(_best(fond, 'r')[0]['b'])}.</p>"
                f"<p><b>Check:</b> why not the Sharpe ratio? {s1['navn']} has the highest one of the four. But each manager runs a small part of the money, so the "
                f"firm-specific risk disappears in the total. The ratio would punish a manager for something the pension fund does not feel.</p>"
                f"<p><b>Remember:</b> skill in picking shares is alpha. Ten years is still a short time, so ask if it is significant too.</p>")
        return sporsmal(q, alt, kort, full)

    if form == "alfatabell":
        def krav(fond, ind):
            (s1, ds), (a1, da), (b1, _) = _best(fond + [ind], "S"), _best(fond, "a"), _best(fond, "b")
            return (s1 is not ind and s1 is not a1 and s1 is not b1 and ds > 0.03 and da > 0.3
                    and all(abs(rund(f["a"], 1) - f["a"]) < 1e-9 for f in fond))
        fond, ind = _fondsett(r, 3, krav)
        rett = _best(fond, "S")[0]
        u = lambda f: f["a"] + f["b"] * ind["mrp"]
        data = _tabell(["", "Alpha", "Beta", "Total std. dev."],
                       [[f["navn"], _pt(f["a"]), _et(f["b"]), f"{f['s']}%"] for f in fond] + [["Market index", "0.0%", "1.00", f"{ind['s']}%"]])
        q = (f"<p>You have regressed the annual excess returns of three funds on those of the market. The market risk premium is {_pt(ind['mrp'])}.</p>{data}"
             f"<p>You will hold only one of the four and can borrow and lend at the risk-free rate. Which one is best?</p>")
        alt = [R(rett["navn"])]
        for f in fond + [ind]:
            if f is rett:
                continue
            grunn = ("The index has no firm-specific risk, but that alone does not make it best. Which one pays most per unit of total risk? " if f is ind else
                     "It has the highest alpha. Alone, the fund also makes you carry its firm-specific risk. " if f is _best(fond, "a")[0] else
                     "It has the highest beta and so the largest pay for market risk. The risk is large too. " if f is _best(fond, "b")[0] else
                     "It has the lowest standard deviation, but the excess return is low as well. " if f["s"] == min(g["s"] for g in fond) else
                     "It does not come first on excess return per unit of risk. ")
            alt.append(F("The index fund" if f is ind else f["navn"], grunn + f"Its Sharpe ratio is {tall(f['S'], 3)}."))
        kort = (f"<p><b>{rett['navn']}.</b> Held alone, the Sharpe ratio decides. Excess return: {_par(rett['a'])} + {_et(rett['b'])} × {_pt(ind['mrp'])} = "
                f"{_pt(u(rett))}. Divided by {rett['s']}% it is {tall(rett['S'], 3)}, against {tall(ind['S'], 3)} for the index.</p>")
        full = (f"<p><b>From a regression to a Sharpe ratio.</b> The regression splits the excess return into alpha and pay for beta. Put the two back together, then "
                f"divide by the total risk.</p>"
                f"<p><b>Step 1: the excess returns.</b> α + β × {_pt(ind['mrp'])}. " + ". ".join(
                    f"{f['navn']}: {_pt(u(f))}" for f in fond) + f". Index: {_pt(ind['mrp'])}.</p>"
                f"<p><b>Step 2: the Sharpe ratios.</b> Divide by the standard deviation.</p>{_maaltab(fond, ind)}"
                f"<p><b>Step 3: decide.</b> {rett['navn']} has the highest Sharpe ratio, although {_best(fond, 'a')[0]['navn']} has the highest alpha.</p>"
                f"<p><b>Check:</b> you did not need {RF}. The regression is in excess returns, so it has already been taken away.</p>"
                f"<p><b>Remember:</b> hold one fund only: Sharpe. Add a little to the index: alpha.</p>")
        return sporsmal(q, alt, kort, full)

    # modell: alfa i en liten og en stor modell (S14 oppg. 3, F20 1e, F22 oppg. 2)
    navn = r.sample(FOND, 3)
    t1, t2, t3 = r.uniform(2.6, 4.4), r.uniform(0.9, 1.6), r.uniform(2.2, 3.4)
    a1, a2, a3 = r.choice([2.4, 2.8, 3.1, 3.4]), r.choice([3.9, 4.3, 4.8, 5.2]), r.choice([1.1, 1.3, 1.5, 1.7])
    b1 = r.choice([-0.6, -0.4, 0.2, 0.3, 0.5])
    b2, b3 = rund(a2 - r.uniform(0.2, 0.8), 1), rund(a3 + r.choice([-0.2, -0.1, 0.1, 0.2]), 1)
    T = [t1, b1 / (a1 / t1) * r.uniform(0.95, 1.15), t2, b2 / (a2 / t2), t3, b3 / (a3 / t3) * r.uniform(1.0, 1.1)]
    T = [rund(x, 1) for x in T]
    if abs(T[1]) > 1.4 or T[2] > 1.7 or T[3] > 1.7 or T[5] < 2.2 or T[0] < 2.5:
        raise Avvis("t-verdiene er ikke tydelige")
    fak = r.choice(["size, value and momentum", "size and value", "momentum"])
    rader = [[navn[0], f"{_pt(a1)} ({tall(T[0], 1)})", f"{_pt(b1)} ({tall(T[1], 1)})"],
             [navn[1], f"{_pt(a2)} ({tall(T[2], 1)})", f"{_pt(b2)} ({tall(T[3], 1)})"],
             [navn[2], f"{_pt(a3)} ({tall(T[4], 1)})", f"{_pt(b3)} ({tall(T[5], 1)})"]]
    r.shuffle(rader)
    data = _tabell(["Alpha per year (t)", "CAPM", "With factors"], rader)
    q = (f"<p>You hold a well-diversified portfolio and look for one active fund to add. For each fund you have two regressions: one on the market only and one "
         f"where {fak} {'are' if ' and ' in fak else 'is'} added. The table shows alpha per year with the t-value in parentheses.</p>{data}"
         f"<p>Which fund gives the best evidence that its manager has skill?</p>")
    alt = [R(navn[2]),
           F(navn[0], "Its alpha looks strong in the CAPM regression. Look at what is left of it when the factors are added."),
           F(navn[1], "It has the largest alpha in both columns. Look at the t-values: an estimate this uncertain cannot be told from zero."),
           F("None of them", "You are right to be strict, but one alpha is both above zero and significant after the factors are added.")]
    kort = (f"<p><b>{navn[2]}.</b> Only its alpha is significant (|t| above 1.96) with all the factors in: {_pt(b3)} with t = {tall(T[5], 1)}. The alpha of "
            f"{navn[0]} was pay for the factors. That of {navn[1]} is noise.</p>")
    full = (f"<p><b>What you are looking for.</b> Skill is an alpha that is above zero, significant and still there when the model charges for all known sources of "
            f"return.</p>"
            f"<p><b>Step 1: {navn[1]}.</b> The alpha is large, but t is {tall(T[2], 1)} and {tall(T[3], 1)}. Below 1.96 it cannot be told from zero. The fund swings so "
            f"much that luck explains it.</p>"
            f"<p><b>Step 2: {navn[0]}.</b> The CAPM alpha is {_pt(a1)} and significant. With {fak} in the model it falls to {_pt(b1)} with t = {tall(T[1], 1)}. The first alpha "
            f"was pay for the factor exposure. You can buy that without an active manager.</p>"
            f"<p><b>Step 3: {navn[2]}.</b> The alpha is modest, but it is significant in both regressions and hardly changes: <b>{_pt(b3)}, t = {tall(T[5], 1)}</b>.</p>"
            f"<p><b>Check:</b> could it still be something other than skill? Yes. The larger model may miss a factor too, for example liquidity. That is why the question "
            f"says evidence, not proof.</p>"
            f"<p><b>Remember:</b> read the t-value first, then the model with the most factors. Size and sign come last.</p>")
    return sporsmal(q, alt, kort, full, hjelp=H_MODELL)


# ---------------------------------------------------------------------------
# emh-hendelse · Unormal avkastning rundt en kunngjøring
# ---------------------------------------------------------------------------
# Ulike nyheter i de to like formene, så de ikke ser ut som samme oppgave.
GOD = {"dag": ["reports earnings above the forecasts", "announces a cost cut that nobody expected"], "verdi": ["wins a large contract", "finds a cheaper way to produce"]}


@_fam("emh-hendelse", ["dag", "ned", "car", "verdi", "aar", "ff3"], tittel="Abnormal return around an event",
      hjelp=hjelp3(
          "An event study asks how much of a price move belongs to the news. Take away the return the share would have had without the event.",
          f"AR<sub>t</sub> = r<sub>t</sub> − [{RF} + β(r<sub>M,t</sub> − {RF})]. The brackets hold the normal return, from the CAPM or a factor model. "
          f"CAR is the sum of the daily abnormal returns. For a single day {RF} is close to zero. The CAPM is on the formula sheet, AR and CAR are not.",
          f"<p><b>Step 1: the normal return.</b> For a single day, multiply beta by the return of the market. For a year you need the whole CAPM return, {RF} included. Keep the "
          f"sign of the market.</p>"
          "<p><b>Step 2: the abnormal return.</b> Take the actual return minus the normal return, day by day.</p>"
          "<p><b>Step 3: finish.</b> Add the days if you are asked for CAR. Multiply by the value of the company before the news if you are asked for "
          "money.</p>"
          "<p><b>Watch out:</b> when the market falls, the normal return of a share with a positive beta is negative.</p>"))
def _hendelse(r, form):
    firma = r.choice(FIRMA)
    b = r.choice([0.8, 0.9, 1.1, 1.2, 1.3, 1.4, 1.5])
    hva = ("<p><b>What it measures.</b> On the day of the news the share also moved with the market. The abnormal return is what is left when that part is "
           "taken away. It is the market's own estimate of what the news is worth.</p>")
    NULL = f"Set {RF} for a single day to zero."

    if form in ("dag", "verdi"):
        m, x = r.choice([0.5, 0.8, 1.0, 1.2, 1.5, -0.6, -0.8]), r.choice([3.6, 4.2, 4.8, 5.4, 6.1, 6.8, 7.5, 8.2])
        n = _pen(b * m)
        ar = x - n
        nyhet = r.choice(GOD[form])
        fakta = (f"<p>{firma} {nyhet}. The same day the share price rises {_pt(x)} and the market {'rises' if m > 0 else 'falls'} {_pt(abs(m))}. The beta of the "
                 f"share is {_et(b)}. {NULL}</p>")
        kand0 = [(x - m, "The market return is taken away without beta. Beta says how much the share normally moves when the market moves."),
                 (x, "This is the whole move. Part of it is what the share does on any day when the market moves like this."),
                 (x + n, "The normal return is added instead of taken away."),
                 (x / b, "The return is divided by beta. The normal return should be subtracted."),
                 (b * (x - m), "Beta is multiplied by the gap to the market. Beta belongs to the market return only.")]
        if form == "dag":
            q = fakta + "<p>What is the abnormal return of the share on the day of the news?</p>"
            kort = (f"<p><b>{prosent_tekst(ar, 2)}.</b> Normal return: {_et(b)} × {_par(m)} = {_pt(n)}. Abnormal return: {_pt(x)} − {_par(n)} = "
                    f"{prosent_tekst(ar, 2)}.</p>")
            full = (hva + f"<p><b>Step 1: the normal return.</b> With {RF} = 0 for one day the CAPM gives {_et(b)} × {_par(m)} = {_pt(n)}.</p>"
                    f"<p><b>Step 2: the abnormal return.</b> {_pt(x)} − {_par(n)} = <b>{prosent_tekst(ar, 2)}</b>.</p>"
                    f"<p><b>Step 3: read it.</b> The market thinks the news raised the value of the company by about {prosent_tekst(ar, 1)}. In an efficient "
                    f"market this happens at once and the abnormal return is zero on average on the days that follow.</p>"
                    f"<p><b>Check:</b> normal plus abnormal return is {_pt(n)} + {prosent_tekst(ar, 2)} = {_pt(x)}, the move you saw. Then ask if there was other news "
                    f"about the company that day.</p>"
                    f"<p><b>Remember:</b> abnormal = actual minus β × market. {IKKE}</p>")
            return _pros(r, q, ar, kand0, kort, full)
        V = r.choice([800, 1200, 1500, 2000, 2400, 3600, 4000, 5000])
        v = _pen(V * ar / 100, 1)
        q = (fakta + f"<p>The company was worth NOK{NBSP}{tall(V)} million the evening before. How much value did the news add, in NOK million?</p>")
        kand = [(V * y / 100, t) for y, t in kand0]
        kort = (f"<p><b>{_nok(v, 1)} million.</b> The abnormal return is {_pt(x)} − {_et(b)} × {_par(m)} = {prosent_tekst(ar, 2)}. Of {tall(V)} million "
                f"that is {tall(v, 1)} million.</p>")
        full = (hva + f"<p><b>Step 1: the normal return.</b> {_et(b)} × {_par(m)} = {_pt(n)}. The share would have moved this much without the news.</p>"
                f"<p><b>Step 2: the abnormal return.</b> {_pt(x)} − {_par(n)} = {prosent_tekst(ar, 2)}.</p>"
                f"<p><b>Step 3: in NOK.</b> {tall(V)} million × {prosent_tekst(ar, 2)} = <b>{_nok(v, 1)} million</b>. Use the value before the news, since the return is "
                f"measured from there.</p>"
                f"<p><b>Check:</b> the total change is {tall(V)} × {_pt(x)} = {tall(V * x / 100, 1)} million. The market explains {tall(V * n / 100, 1)} million of it. The "
                f"rest is the news.</p>"
                f"<p><b>Remember:</b> the value of the news = value before × abnormal return. {IKKE}</p>")
        # 0.0096 rundet til 0.010 flytter svaret 0.6 %. Nærmeste gale metode ligger minst 2 % unna.
        return _kron(r, q, v, kand, kort, full, d=1, enhet="NOK million", rel=0.0075)

    if form == "ned":
        m, x = -r.choice([1.5, 1.8, 2.0, 2.4, 2.5, 3.0]), -r.choice([0.4, 0.6, 0.8, 0.9, 1.1, 1.2])
        n = _pen(b * m)
        ar = x - n
        if ar < 0.6 or x - m < 0.3:
            raise Avvis("nyheten skal være god selv om kursen falt")
        q = (f"<p>The market falls {_pt(-m)} on the day {firma} reports its earnings. The share price falls {_pt(-x)}. The beta of the share is {_et(b)}. {NULL}</p>"
             f"<p>What is the abnormal return of the share that day?</p>")
        kand = [(x - m, "The market return is taken away without beta. A share with a high beta should fall more than the market and one with a low beta less."),
                (x + n, "The loss in the market is counted twice. Taking away a negative normal return makes the answer larger, not smaller."),
                (x, "This is the whole move. Ask first what the share does on a normal day when the market falls this much."),
                (-ar, "The sign is turned around. This is the normal return minus the actual return.")]
        kort = (f"<p><b>{prosent_tekst(ar, 2)}.</b> Normal return: {_et(b)} × {_par(m)} = {_pt(n)}. Abnormal return: {_par(x)} − {_par(n)} = "
                f"{prosent_tekst(ar, 2)}. The report was good news.</p>")
        full = (hva + f"<p><b>Step 1: the normal return.</b> {_et(b)} × {_par(m)} = {_pt(n)}. On a day like this the share should have lost that much.</p>"
                f"<p><b>Step 2: the abnormal return.</b> {_par(x)} − {_par(n)} = {_pt(x)} + {_pt(-n)} = <b>{prosent_tekst(ar, 2)}</b>.</p>"
                f"<p><b>Step 3: read it.</b> The price fell, but less than the market explains. The report was good news, hidden behind a bad day.</p>"
                f"<p><b>Check:</b> normal plus abnormal return is {_pt(n)} + {prosent_tekst(ar, 2)} = {_pt(x)}, the move you saw.</p>"
                f"<p><b>Remember:</b> a falling price can hide good news. Always take the market away first. {IKKE}</p>")
        return _pros(r, q, ar, kand, kort, full)

    if form == "car":
        ms = [r.choice([-0.6, -0.4, 0.2, 0.5, 0.8, 1.0]) for _ in range(3)]
        xs = [r.choice([0.8, 1.2, 1.5, 1.9, 2.2]), r.choice([13.5, 15.2, 16.4, 18.1, 21.0]), r.choice([-0.5, -0.2, 0.1, 0.3, 0.6])]
        if sum(ms) == 0 or len(set(ms)) < 3 or abs(sum(ms)) < 0.4:
            raise Avvis("markedet må bevege seg")
        ns = [_pen(b * m) for m in ms]
        ars = [x - n for x, n in zip(xs, ns)]
        v = sum(ars)
        data = _tabell(["Day", "−1", "0", "+1"], [[firma] + [_pf(x) for x in xs], ["Market"] + [_pf(m) for m in ms]])
        q = (f"<p>{firma} receives a takeover bid on day 0. You have the returns for the day before, the day itself and the day after. The beta of the share is {_et(b)}. "
             f"{NULL}</p>{data}<p>What is the cumulative abnormal return (CAR) over the three days?</p>")
        kand = [(sum(xs) - sum(ms), "The market return is taken away without beta."),
                (ars[1], "This is the abnormal return on day 0 only. The window has three days."),
                (sum(xs), "This is the sum of the raw returns. The part that follows the market is still in it."),
                (v / 3, "This is the average per day. CAR is the sum."),
                (sum(xs) + sum(ns), "The normal returns are added instead of taken away.")]
        kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> Take {_et(b)} × market away each day: " + ", ".join(_pf(a, 2) for a in ars[:2]) + f" and {_pf(ars[2], 2)}. The sum is "
                f"{prosent_tekst(v, 2)}.</p>")
        full = (hva + f"<p><b>Why more than one day.</b> Some of the news may leak out before the announcement and some may arrive late in the day. The sum over a few days "
                f"catches all of it.</p>"
                f"<p><b>Step 1: the abnormal return each day.</b> Actual minus {_et(b)} × market.</p>"
                + _tabell(["Day", "−1", "0", "+1"], [["Actual"] + [_pf(x) for x in xs], ["Normal"] + [_pf(n, 2) for n in ns],
                                                     ["Abnormal"] + [_pf(a, 2) for a in ars]])
                + f"<p><b>Step 2: add them.</b> " + " + ".join(_par(a, 2) for a in ars) + f" = <b>{prosent_tekst(v, 2)}</b>.</p>"
                f"<p><b>Step 3: read it.</b> The abnormal return on day −1 is {_pf(ars[0], 2)}. "
                + ("Someone seems to have known or guessed. " if ars[0] > 0.6 else "That is small. ")
                + f"The day after the bid it is {_pf(ars[2], 2)}{', so the price settled almost at once' if abs(ars[2]) < 0.8 else ''}.</p>"
                f"<p><b>Check:</b> the raw returns sum to {_pt(sum(xs))} and beta times the market to {_et(b)} × {_par(rund(sum(ms), 1))} = {_pt(sum(ns))}. The difference "
                f"is {prosent_tekst(v, 2)}.</p>"
                f"<p><b>Remember:</b> CAR = the sum of actual minus normal returns over the window. {IKKE}</p>")
        return _pros(r, q, v, kand, kort, full, tol=0.101)  # tre ledd rundet til tre desimaler som brøk

    if form == "aar":
        rf, mrp = _marked(r)
        n = _pen(rf + b * mrp)
        x = rund(n + r.uniform(2.5, 9.0), 0)
        ar = x - n
        q = (f"<p>Last year {firma} opened a new plant that surprised the market. The share returned {_pt(x)} over the year. Its beta is {_et(b)}, the risk-free rate was "
             f"{_pt(rf)} and the market risk premium was {_pt(mrp)}.</p><p>What was the abnormal return of the share over the year?</p>")
        kand = [(x - rf - mrp, f"The share is compared with the market return, {RF} plus the premium. That is the normal return for a beta of 1."),
                (x - b * mrp, f"{RF} is missing from the normal return. Over a year it cannot be set to zero."),
                (x - rf - b * (mrp - rf), f"{RF} is taken away from a number that is already a premium."),
                (x - rf, "This is the return above bills. No charge has been made for market risk."),
                (x - mrp, "Only the premium is taken away. The normal return is the risk-free rate plus beta times the premium.")]
        kort = (f"<p><b>{prosent_tekst(ar, 2)}.</b> Normal return: {_pt(rf)} + {_et(b)} × {_pt(mrp)} = {_pt(n)}. Abnormal return: {_pt(x)} − {_pt(n)} = "
                f"{prosent_tekst(ar, 2)}.</p>")
        full = (f"<p><b>The question behind the number.</b> What would the share have returned without the event? The CAPM gives an estimate. The rest is put down to the "
                f"event.</p>"
                f"<p><b>Step 1: the normal return.</b> {_pt(rf)} + {_et(b)} × {_pt(mrp)} = {_pt(n)}. You were given the premium, so do not take {RF} away from it.</p>"
                f"<p><b>Step 2: the abnormal return.</b> {_pt(x)} − {_pt(n)} = <b>{prosent_tekst(ar, 2)}</b>.</p>"
                f"<p><b>Step 3: how much to trust it.</b> A year is a long window. Other news about the company is in the same number, so event studies prefer a few "
                f"days.</p>"
                f"<p><b>Check:</b> normal plus abnormal return is {_pt(n)} + {prosent_tekst(ar, 2)} = {_pt(x)}, the return you were given.</p>"
                f"<p><b>Remember:</b> abnormal return = actual return minus the CAPM return for the same period. {IKKE}</p>")
        return _pros(r, q, ar, kand, kort, full)

    # ff3: normalavkastningen fra trefaktormodellen
    bm, bs, bh = r.choice([0.9, 1.1, 1.2, 1.3]), r.choice([0.4, 0.5, 0.6, 0.8]), r.choice([-0.6, -0.5, -0.4, 0.3, 0.5])
    m, smb, hml = r.choice([0.8, 1.0, -0.5, -1.0]), r.choice([-0.4, -0.3, 0.3, 0.5]), r.choice([-0.5, -0.4, 0.4, 0.5])
    x = r.choice([2.8, 3.2, 3.6, 4.1, 4.7, 5.3])
    ledd = [_pen(bm * m), _pen(bs * smb), _pen(bh * hml)]
    n = sum(ledd)
    ar = x - n
    if abs(ledd[1] + ledd[2]) < 0.15:
        raise Avvis("faktorene opphever hverandre")
    data = _tabell(["", "Market", "SMB", "HML"], [["Loading of the share", _et(bm), _et(bs), _et(bh)], ["Factor return that day", _pf(m), _pf(smb), _pf(hml)]])
    q = (f"<p>{firma} reports earnings above the forecasts and the share price rises {_pt(x)} the same day. You use the Fama-French three-factor model as the benchmark. {NULL}</p>{data}"
         f"<p>What is the abnormal return of the share that day?</p>")
    kand = [(x - ledd[0], "Only the market factor is used. That is the CAPM, while the benchmark here has three factors."),
            (x - sum(abs(k) for k in ledd), "The signs are lost. A factor that falls, or a negative loading, pulls the other way."),
            (x - (m + smb + hml), "The factor returns are added without the loadings."),
            (x + n, "The normal return is added instead of taken away."),
            (x, "This is the whole move. The factors explain part of it.")]
    kort = (f"<p><b>{prosent_tekst(ar, 2)}.</b> Normal return: {_et(bm)} × {_par(m)} + {_et(bs)} × {_par(smb)} + {'(' + _et(bh) + ')' if bh < 0 else _et(bh)} × {_par(hml)} = "
            f"{_pt(n, 2)}. {_pt(x)} − {_par(n, 2)} = {prosent_tekst(ar, 2)}.</p>")
    full = (hva + f"<p><b>Why three factors.</b> Small shares and value shares move together. If such a group had a good day, the share would have gained without any news of "
            f"its own.</p>"
            f"<p><b>Step 1: the normal return, factor by factor.</b> Market: {_et(bm)} × {_par(m)} = {_pt(ledd[0], 2)}. SMB: {_et(bs)} × {_par(smb)} = {_pt(ledd[1], 2)}. "
            f"HML: {'(' + _et(bh) + ')' if bh < 0 else _et(bh)} × {_par(hml)} = {_pt(ledd[2], 2)}. The sum is {_pt(n, 2)}.</p>"
            f"<p><b>Step 2: the abnormal return.</b> {_pt(x)} − {_par(n, 2)} = <b>{prosent_tekst(ar, 2)}</b>.</p>"
            f"<p><b>Check:</b> with the CAPM alone you would have found {prosent_tekst(x - ledd[0], 2)}. The gap is what size and value explain. The answer depends on the "
            f"benchmark, which is the joint hypothesis problem in practice.</p>"
            f"<p><b>Remember:</b> abnormal return = actual minus all loadings times factor returns. {IKKE}</p>")
    return _pros(r, q, ar, kand, kort, full, tol=0.101)  # tre ledd rundet til tre desimaler som brøk


# ---------------------------------------------------------------------------
# emh-regresjon · Alfa og forventet avkastning fra en fondsregresjon
# ---------------------------------------------------------------------------
H_REGR = hjelp3(
    "A regression of a fund's excess returns splits the return into pay for exposure and alpha. You use the estimates to say what the "
    "fund should return from now on.",
    f"E({RP}) = {RF} + {AP} + {BP} × market risk premium, with everything per year. This is the index model on the formula sheet with {RF} added. An "
    f"alpha from monthly data is per month: multiply by 12. An alpha that is not significant counts as zero.",
    f"<p><b>Step 1: is alpha significant?</b> t is the estimate divided by its standard error. Compare |t| with the limit you are given.</p>"
    f"<p><b>Step 2: same period for everything.</b> Turn the monthly alpha into a yearly one. Beta has no time unit, so leave it alone.</p>"
    f"<p><b>Step 3: add the parts.</b> {RF}, alpha if it counts and beta times the premium.</p>"
    f"<p><b>Watch out:</b> the regression explains excess returns, so {RF} must be added at the end.</p>")
H_T = hjelp3(
    "A t-value tells you how many standard errors the estimate lies from the value you test against. You must know which value that is.",
    "t = (estimate − value under the hypothesis)/standard error. The estimate is significantly different when |t| is above 1.96, at the 5% "
    "level. Not on the formula sheet.",
    "<p><b>Step 1: write down the hypothesis.</b> For alpha it is almost always zero. For beta it depends on the question: zero asks if the fund "
    "follows the market at all, while one asks if it has the same market risk as the index.</p>"
    "<p><b>Step 2: the distance.</b> Take the estimate minus that value.</p>"
    "<p><b>Step 3: divide by the standard error.</b> The number of observations is already inside it.</p>"
    "<p><b>Watch out:</b> regression output prints the t-value for zero. That number does not answer every question.</p>")
H_FAKTOR = hjelp3(
    "Alpha is what is left of the average excess return when every exposure has been paid for. More factors mean more to pay for before "
    "anything is called skill.",
    "Average excess return = α + β<sub>M</sub> × average market premium + loading × average factor return. Solve for α. A regression line always "
    "goes through the averages. Monthly alpha × 12 is alpha per year. The last rule is not on the autumn 2026 sheet.",
    "<p><b>Step 1: the pay for market risk.</b> Beta times the average market premium.</p>"
    "<p><b>Step 2: the pay for the other exposure.</b> The loading times the average return of the factor.</p>"
    "<p><b>Step 3: alpha.</b> Take both away from the average excess return of the fund.</p>"
    "<p><b>Step 4: per year.</b> Scale up from months at the end.</p>"
    "<p><b>Watch out:</b> stopping after the market factor gives the CAPM view, where pay for the other factor looks like skill.</p>")


@_fam("emh-regresjon", ["forventet", "tbeta", "faktor", "usikker", "talfa"], tittel="Alpha, expected return and t-values from a fund regression",
      hjelp=H_REGR)
def _regresjon(r, form):
    fond = r.choice(FOND)
    n = r.choice([60, 84, 120])
    b, seb = r.choice([0.85, 0.9, 1.1, 1.15, 1.2, 1.25]), r.choice([0.03, 0.04, 0.05])
    rf, mrp = _marked(r)

    if form in ("forventet", "usikker"):
        # Høyst 0.25: da godtas også den som regner renters rente på alfaen i stedet for × 12.
        am = r.choice([0.15, 0.2, 0.25]) if form == "forventet" else r.choice([0.08, 0.1, 0.12, 0.15])
        se = rund(am / (r.uniform(2.3, 3.6) if form == "forventet" else r.uniform(0.7, 1.5)), 2)
        t = am / se if se else 0
        if (form == "forventet") != (t > 2.05) or (form == "usikker" and t > 1.6):
            raise Avvis("t-verdien er ikke tydelig")
        bm = _pen(b * mrp, 3)
        v = rf + bm + (12 * am if form == "forventet" else 0)
        d = 2 if abs(rund(v, 2) - v) < 1e-9 else 3
        data = _tabell(["", "Estimate", "Standard error"], [["Alpha, per month", _pt(am, 2), _pt(se, 2)], ["Market excess return", _et(b), _et(seb)]])
        q = (f"<p>You regress {n} monthly excess returns of {fond} on those of the market:</p>{data}<p>The risk-free rate is {_pt(rf)} a year and the market risk "
             f"premium is {_pt(mrp)} a year. Estimates with |t| below 1.96 count as zero. If the pattern holds, what return do you expect from the fund per "
             f"year?</p>")
        med12, med1, uten = rf + bm + 12 * am, rf + bm + am, rf + bm
        kand = ([(med1, "The alpha comes from monthly data and is added as if it were a yearly number."),
                 (uten, "Alpha is left out. Check its t-value: estimate divided by standard error."),
                 (bm + 12 * am, f"This is the excess return. {RF} must be added to get the return itself."),
                 (rf + 12 * am + b * (mrp - rf), f"{RF} is taken away from a number that is already a premium.")]
                if form == "forventet" else
                [(med12, "Alpha is included although its t-value is too low. Estimate divided by standard error decides if it counts."),
                 (bm, f"This is the excess return. {RF} must be added to get the return itself."),
                 (rf + mrp, "Beta is left out. This is the return on the market, not on the fund."),
                 (bm + 12 * am, f"Alpha is included although it is not significant and {RF} is missing."),
                 (rf + b * (mrp - rf), f"{RF} is taken away from a number that is already a premium.")])
        if form == "forventet":
            kort = (f"<p><b>{prosent_tekst(v, d)}.</b> Alpha has t = {tall(am, 2)}/{tall(se, 2)} = {tall(t, 2)}, so it counts: {_pt(am, 2)} × 12 = {_pt(12 * am)}. "
                    f"{_pt(rf)} + {_pt(12 * am)} + {_et(b)} × {_pt(mrp)} = {prosent_tekst(v, d)}.</p>")
            steg = (f"<p><b>Step 1: does alpha count?</b> t = {tall(am, 2)}/{tall(se, 2)} = {tall(t, 2)}. That is above 1.96, so yes.</p>"
                    f"<p><b>Step 2: alpha per year.</b> The data are monthly: {_pt(am, 2)} × 12 = {_pt(12 * am)}.</p>"
                    f"<p><b>Step 3: pay for market risk.</b> {_et(b)} × {_pt(mrp)} = {_pt(bm)}. The premium is already per year and beta has no time unit.</p>"
                    f"<p><b>Step 4: add up.</b> {_pt(rf)} + {_pt(12 * am)} + {_pt(bm)} = <b>{prosent_tekst(v, d)}</b>.</p>")
            slutt = ("<p><b>Remember:</b> monthly alpha × 12, beta as it is and the risk-free rate at the end.</p>")
        else:
            kort = (f"<p><b>{prosent_tekst(v, d)}.</b> Alpha has t = {tall(am, 2)}/{tall(se, 2)} = {tall(t, 2)}, below 1.96, so it counts as zero. What is left is the CAPM "
                    f"return: {_pt(rf)} + {_et(b)} × {_pt(mrp)}.</p>")
            steg = (f"<p><b>Step 1: does alpha count?</b> t = {tall(am, 2)}/{tall(se, 2)} = {tall(t, 2)}. That is below 1.96. A true alpha of zero could easily give "
                    f"this estimate, so you set it to zero.</p>"
                    f"<p><b>Step 2: does beta count?</b> t = {_et(b)}/{_et(seb)} = {tall(b / seb, 1)}. Yes, without doubt.</p>"
                    f"<p><b>Step 3: add up.</b> {_pt(rf)} + {_et(b)} × {_pt(mrp)} = {_pt(rf)} + {_pt(bm)} = <b>{prosent_tekst(v, d)}</b>.</p>")
            slutt = ("<p><b>Remember:</b> read the t-value before you use an estimate. An alpha that is not significant is no reason to expect more.</p>")
        full = (f"<p><b>What the regression tells you.</b> The fund earns {RF}, plus pay for the market risk it takes, plus alpha if there is one. The estimates are "
                f"uncertain, so you use only those that differ clearly from zero.</p>" + steg
                + f"<p><b>Check:</b> with alpha at zero and the same beta an index fund with {'a loan' if b > 1 else 'some bills'} gives {_pt(rf + bm)}. "
                + ("The rest of your answer is the alpha.</p>" if form == "forventet" else "Your answer is the same number, as it should be when alpha is zero.</p>")
                + slutt)
        return _pros(r, q, v, kand, kort, full, d=d)

    if form in ("talfa", "tbeta"):
        if form == "talfa":
            est, se = r.choice([0.12, 0.18, 0.22, 0.24, 0.28, 0.32, 0.35]), r.choice([0.09, 0.1, 0.11, 0.13, 0.14, 0.16])
            h0 = 0.0
            vis, visse = _pt(est, 2), _pt(se, 2)
        else:
            est, se = r.choice([1.08, 1.12, 1.14, 1.18, 0.88, 0.84]), r.choice([0.04, 0.05, 0.06, 0.07, 0.08])
            h0 = 1.0
            vis, visse = _et(est), _et(se)
        t = (est - h0) / se
        if not 0.7 < abs(t) < 3.4 or 1.8 < abs(t) < 2.1:
            raise Avvis("for nær grensen")
        sig = abs(t) > 1.96
        if form == "talfa":
            q = (f"<p>A regression of {n} monthly excess returns of {fond} on those of the market gives an alpha of {vis} per month with a standard error of {visse}. You "
                 f"want to know if the alpha is significantly different from zero.</p><p>What is the t-value?</p>")
            kand = [(12 * est / se, "Alpha is turned into a yearly number while the standard error is still monthly. Scale both or none."),
                    (est / se * sqrt(n), f"The standard error is divided by √{n} first. The number of months is already inside it."),
                    (se / est, "The fraction is upside down. The estimate belongs in the numerator."),
                    ((est - se) / se, "The standard error is subtracted from the estimate first. Only the hypothesised value is subtracted.")]
            dom = ("Alpha is significant: a true alpha of zero would rarely give an estimate this far away." if sig else
                   "Alpha is not significant: a true alpha of zero could easily give this estimate.")
            regn = f"{tall(est, 2)}/{tall(se, 2)}"
            hyp = "The hypothesis is that the true alpha is zero, so nothing is subtracted."
            husk = "a t-value is the distance from the hypothesis, counted in standard errors."
        else:
            q = (f"<p>A regression of {n} monthly excess returns of {fond} on those of the market gives a beta of {vis} with a standard error of {visse}. The manager says the "
                 f"fund has the same market risk as the index.</p><p>What is the t-value for a test of that claim? Keep the sign.</p>")
            kand = [(est / se, "This tests if beta is zero. The claim is about another value."),
                    (-t, "The sign is turned around. Take the estimate minus the value in the claim."),
                    (t * sqrt(n), f"The standard error is divided by √{n} first. The number of months is already inside it."),
                    (1 / se, "The value in the claim is divided by the standard error. The estimate is missing.")]
            dom = ("The claim is rejected: the market risk differs from that of the index." if sig else
                   "The claim cannot be rejected: an estimate this close to 1 may be chance.")
            regn = f"({vis} − 1)/{visse}"
            hyp = "The same market risk as the index means a beta of 1. So the hypothesis is 1, not 0."
            husk = "ask which value you test against. For the same risk as the index it is 1."
        kort = f"<p><b>{tall(t, 2)}.</b> {regn} = {tall(t, 2)}. |t| is {'above' if sig else 'below'} 1.96. {dom}</p>"
        full = (f"<p><b>What a t-value is.</b> The estimate would come out a little different in another sample. The standard error says how much. The t-value counts how many "
                f"standard errors there are between the estimate and the value you test.</p>"
                f"<p><b>Step 1: the hypothesis.</b> {hyp}</p>"
                f"<p><b>Step 2: divide by the standard error.</b> {regn} = <b>{tall(t, 2)}</b>.</p>"
                f"<p><b>Step 3: compare with 1.96.</b> {dom}</p>"
                f"<p><b>Check:</b> two standard errors around the estimate give the range from {_et(rund(est - 2 * se, 2))}{'%' if form == 'talfa' else ''} to "
                f"{_et(rund(est + 2 * se, 2))}{'%' if form == 'talfa' else ''}. {'Zero' if form == 'talfa' else 'The value 1'} is {'outside' if sig else 'inside'} that range, which "
                f"gives the same verdict.</p>"
                f"<p><b>Remember:</b> {husk} {IKKE}</p>")
        return _rate(r, q, t, kand, kort, full, hjelp=H_T, d=2, abs_=0.0101)

    # faktor: alfa når momentum eller størrelse er tatt med
    fn, ord_, kort_ord = r.choice([("WML", "momentum factor WML (winners minus losers)", "winners"), ("SMB", "size factor SMB (small minus big)", "small firms")])
    # Hele tideler av en prosent i hvert ledd: 0.54 % blir 0.005 med tre desimaler, og da forsvinner alfaen i avrundingen.
    m, f = r.choice([0.4, 0.5, 0.6]), r.choice([0.3, 0.4, 0.5, 0.6])
    s = r.choice([0.3, 0.4, 0.5, 0.6])
    am = r.choice([-0.1, 0.1])
    betalt = _pen(b * m, 1), _pen(s * f, 1)
    u = am + sum(betalt)
    if abs(rund(u, 2) - u) > 1e-9:
        u = rund(u, 2)
        am = u - sum(betalt)
    if abs(am) < 0.015 or not 0.5 < u < 1.4:
        raise Avvis("alfa for nær null")
    v = 12 * am
    d = 2 if abs(rund(v, 2) - v) < 1e-9 else 3
    capm = u - betalt[0]
    data = _tabell(["", "Market excess return", fn], [["Loading", _et(b), _et(s)], ["Average per month", _pt(m, 2), _pt(f, 2)]])
    q = (f"<p>{fond} earned an average excess return of {_pt(u, 2)} per month. You regress its excess returns on those of the market and on the {ord_}:</p>{data}"
         f"<p>What is the fund's alpha per year in this model?</p>")
    kand = [(12 * capm, f"Only the pay for market risk is taken away. The exposure to {kort_ord} has earned something too."),
            (am, "This is alpha per month. The question asks for a year."),
            (12 * (u - m - f), "The factor returns are taken away without the loadings."),
            (12 * u, "This is the whole excess return for a year. Nothing has been taken away for the exposures."),
            (12 * (u - betalt[1]), "Only the second factor is taken away. The pay for market risk is still in the number.")]
    kort = (f"<p><b>{prosent_tekst(v, d)}.</b> Per month: {_pt(u, 2)} − {_et(b)} × {_pt(m, 2)} − {_et(s)} × {_pt(f, 2)} = {_pt(am, 2)}. Times 12 it is "
            f"{prosent_tekst(v, d)}. With the market alone it looked like {prosent_tekst(12 * capm, 2)}.</p>")
    full = (f"<p><b>Alpha is what the exposures cannot explain.</b> The fund leans towards {kort_ord}. Anyone can do that with a cheap index product, so the pay for it is not "
            f"skill. Take it away together with the pay for market risk.</p>"
            f"<p><b>Step 1: the pay for market risk.</b> {_et(b)} × {_pt(m, 2)} = {_pt(betalt[0], 2)} per month.</p>"
            f"<p><b>Step 2: the pay for the {fn} exposure.</b> {_et(s)} × {_pt(f, 2)} = {_pt(betalt[1], 2)} per month.</p>"
            f"<p><b>Step 3: alpha.</b> {_pt(u, 2)} − {_pt(betalt[0], 2)} − {_pt(betalt[1], 2)} = {_pt(am, 2)} per month.</p>"
            f"<p><b>Step 4: per year.</b> {_pt(am, 2)} × 12 = <b>{prosent_tekst(v, d)}</b>.</p>"
            f"<p><b>Check:</b> if you charge for the market only, you find {prosent_tekst(12 * capm, 2)} a year and may call it skill. {'More than all' if am < 0 else 'Most'} of it was the tilt "
            f"towards {kort_ord}.</p>"
            f"<p><b>Remember:</b> an alpha that shrinks when a factor comes in was pay for that factor. {IKKE}</p>")
    return _pros(r, q, v, kand, kort, full, hjelp=H_FAKTOR, d=d)


# ---------------------------------------------------------------------------
# emh-nyhet · Hvor mye flytter nyheten kursen?
# ---------------------------------------------------------------------------
@_fam("emh-nyhet", ["godkjent", "prosjekt", "kontrakt", "resultat", "avslag", "sjanse"], tittel="How far should the price move on the news?",
      hjelp=hjelp3(
          "In an efficient market the price already holds what investors expect. Only the surprise moves it: the gap between what happens and what was "
          "expected.",
          "Price before the news = Σ probability × value in each outcome. Price change = value after the news − price before the news. For a company, the "
          "surprise is what the news is worth minus what investors had counted on. Not on the formula sheet.",
          "<p><b>Step 1: what did the market believe?</b> Find the price that fits the beliefs before the news. That is your starting point. If you are given the price "
          "instead, solve for the belief.</p>"
          "<p><b>Step 2: what is the company worth now?</b> Use the same method with the new information.</p>"
          "<p><b>Step 3: compare.</b> The difference is the reaction. In percent you divide by the price before the news.</p>"
          "<p><b>Watch out:</b> good news can lower the price if investors had hoped for more.</p>"))
def _nyhet(r, form):
    firma = r.choice(["Rimstad Pharma", "Myrdal Medical", "Solhaug Bio", "Tveita Diagnostics"] if form in ("godkjent", "avslag", "sjanse") else
                     ["Kvalnes Robotics", "Fjellheim Batteries", "Torsnes Offshore", "Hellevik Seafood", "Brattøy Energy", "Grindal Solar", "Vikane Software"])
    hva = ("<p><b>What is in the price already.</b> Investors do not wait for the news. They weigh the outcomes by how likely they are and pay for the average. When the "
           "news comes, the price moves from that average to the outcome.</p>")

    if form in ("godkjent", "avslag", "sjanse"):
        vu, vd, p = r.choice([160, 180, 200, 240, 260, 300]), r.choice([60, 70, 80, 90, 100, 110, 120]), r.choice([0.3, 0.4, 0.6, 0.7, 0.75, 0.8])
        if vu < 1.7 * vd:
            raise Avvis("utfallene ligger for nær hverandre")
        P0 = _pen(p * vu + (1 - p) * vd, 1)
        ramme = (f"<p>{firma} has one drug and waits for the decision of the authorities. The share is worth NOK{NBSP}{vu} if the drug is approved and NOK{NBSP}{vd} if it is "
                 f"refused.")
        regn0 = f"{_et(p)} × {vu} + {_et(1 - p)} × {vd} = {_et(P0, 0, 2)}"
        if form == "godkjent":
            v = 100 * (vu / P0 - 1)
            q = (ramme + f" The market puts the chance of approval at {tall(100 * p)}%. The decision comes tomorrow, so ignore the time value of money and any reward for "
                         f"risk.</p><p>By how many percent should the price rise if the drug is approved?</p>")
            kand = [(100 * (vu / vd - 1), "The new price is compared with the value after a refusal. The price today is not that low."),
                    (100 * (vu / ((vu + vd) / 2) - 1), "The two outcomes get the same weight. The market thinks one is more likely than the other."),
                    (100 * (vu - P0) / vu, "The change is divided by the new price. A return is measured from the price before the news."),
                    (100 * (vu / (p * vd + (1 - p) * vu) - 1), "The two probabilities have changed places.")]
            kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> The price before the news is {regn0}. It jumps to {vu}: {vu}/{_et(P0, 0, 2)} − 1.</p>")
            full = (hva + f"<p><b>Step 1: the price today.</b> {regn0}.</p>"
                    f"<p><b>Step 2: the price after approval.</b> The doubt is gone, so the share is worth {vu}.</p>"
                    f"<p><b>Step 3: the reaction.</b> {vu}/{_et(P0, 0, 2)} − 1 = <b>{prosent_tekst(v, 2)}</b>.</p>"
                    f"<p><b>Check:</b> a refusal gives {vd}/{_et(P0, 0, 2)} − 1 = {prosent_tekst(100 * (vd / P0 - 1), 2)}. Weighted by the chances, {_et(p)} × {prosent_tekst(v, 2)} + "
                    f"{_et(1 - p)} × ({prosent_tekst(100 * (vd / P0 - 1), 2)}) = 0. You cannot expect to earn anything by buying today.</p>"
                    f"<p><b>Remember:</b> the more certain investors were, the smaller the jump. {IKKE}</p>")
            return _pros(r, q, v, kand, kort, full)
        if form == "avslag":
            v = P0 - vd
            q = (ramme + f" The market puts the chance of approval at {tall(100 * p)}%. The decision comes tomorrow, so ignore the time value of money and any reward for "
                         f"risk.</p><p>How many NOK per share should the price fall if the drug is refused?</p>")
            kand = [(vu - vd, "This is the gap between the two outcomes. The price today is not as high as after an approval."),
                    ((1 - p) * (vu - vd), "This is how much the price rises after an approval. A refusal takes away the other part."),
                    ((vu + vd) / 2 - vd, "The two outcomes get the same weight. The market thinks one is more likely than the other."),
                    (p * vu, "The price is set to the approved value times its chance. A refused drug still leaves something.")]
            kort = (f"<p><b>NOK{NBSP}{_et(v, 0, 2)}.</b> The price before the news is {regn0}. It falls to {vd}, so the loss is {_et(P0, 0, 2)} − {vd}.</p>")
            full = (hva + f"<p><b>Step 1: the price today.</b> {regn0}.</p>"
                    f"<p><b>Step 2: the price after a refusal.</b> {vd}.</p>"
                    f"<p><b>Step 3: the fall.</b> {_et(P0, 0, 2)} − {vd} = <b>{_et(v, 0, 2)}</b>.</p>"
                    f"<p><b>Check:</b> the hope of approval was worth {_et(p)} × ({vu} − {vd}) = {_et(v, 0, 2)} per share. A refusal takes away exactly that. It is a large "
                    f"fall, but it does not mean that the price was wrong the day before.</p>"
                    f"<p><b>Remember:</b> the likelier the good outcome was, the harder the fall when it fails. {IKKE}</p>")
            return _kron(r, q, v, kand, kort, full, d=2, enhet="NOK per share")
        P = _pen(P0, 0)
        v = 100 * (P - vd) / (vu - vd)
        q = (ramme + f" The share trades at NOK{NBSP}{_et(P, 0)}. The decision comes tomorrow, so ignore the time value of money and any reward for risk.</p>"
                     f"<p>What chance of approval does the price imply, in percent?</p>")
        kand = [(100 * (vu - P) / (vu - vd), "This is the chance of the other outcome. Test your number: does it give the price?"),
                (100 * P / vu, "The price is divided by the approved value. That treats a refused drug as worthless."),
                (100 * (P - vd) / P, "This is how much you lose in percent if the drug is refused."),
                (100 * (P - vd) / vu, "The denominator should be the gap between the two outcomes, not the approved value.")]
        kort = (f"<p><b>{tall(v)}%.</b> The price has covered {_et(P, 0)} − {vd} = {_et(P - vd, 0)} of the {vu} − {vd} = {vu - vd} between the two outcomes.</p>")
        full = (hva + f"<p><b>Step 1: write the price as an average.</b> With p as the chance of approval, {_et(P, 0)} = p × {vu} + (1 − p) × {vd}.</p>"
                f"<p><b>Step 2: solve.</b> {_et(P, 0)} − {vd} = p × ({vu} − {vd}), so p = {_et(P - vd, 0)}/{vu - vd} = <b>{tall(v)}%</b>.</p>"
                f"<p><b>Step 3: use it.</b> If you have no better information than the market, this is your best estimate. Buying the share pays only if you have good reason to "
                f"believe that the chance is higher.</p>"
                f"<p><b>Check:</b> {_et(v / 100)} × {vu} + {_et(1 - v / 100)} × {vd} = {_et(P, 0)}, the price you were given.</p>"
                f"<p><b>Remember:</b> a price between two outcomes tells you what the market believes. {IKKE}</p>")
        return _pros(r, q, v, kand, kort, full, d=0)

    if form == "prosjekt":
        I, n = r.choice([30, 40, 50, 60, 80]), r.choice([4, 5, 8, 10])
        g, ny, k = r.choice([25, 30, 35, 40]), r.choice([14, 15, 16, 18, 20]), r.choice([7, 8, 9, 10])
        if g - ny < 8 or ny - k < 4:
            raise Avvis("avkastningene ligger for nær hverandre")
        d_npv = I * (ny - g) / 100 / (1 + k / 100)
        v = -d_npv / n
        npv_g, npv_n = I * ((1 + g / 100) / (1 + k / 100) - 1), I * ((1 + ny / 100) / (1 + k / 100) - 1)
        q = (f"<p>{firma} has {n} million shares and will invest NOK{NBSP}{I} million in a project that pays back everything after one year. The market has counted on a return of "
             f"{g}% on the project. Today the company says that it will be {ny}%. The cost of capital is {k}% and nothing else is new.</p>"
             f"<p>How many NOK per share should the price fall?</p>")
        kand = [(npv_g / n, "This is the whole value the market had put on the project, as if it were cancelled today. It will still be carried out."),
                (I * (g - ny) / 100 / n, "The loss comes in one year. It must be discounted to today."),
                (npv_n / n, "This is what the project is still worth per share. The question is how much was lost."),
                (-d_npv, "This is the loss for the whole company, in NOK million. Divide it by the number of shares."),
                (I * (g - k) / 100 / n, "The old return is compared with the cost of capital. The price reacts to the gap between the old and the new return.")]
        kort = (f"<p><b>NOK{NBSP}{tall(v, 3)}.</b> The payment in one year is {I} × ({g}% − {ny}%) = {_et(I * (g - ny) / 100, 1)} million lower than expected. Today that is "
                f"{_et(I * (g - ny) / 100, 1)}/{_et(1 + k / 100)} = {tall(-d_npv, 3)} million, over {n} million shares.</p>")
        full = (f"<p><b>Why the price falls although the project is good.</b> A return of {ny}% is above the cost of capital of {k}%, so the project still adds value. But the price "
                f"held an even better project. The price reacts to the difference.</p>"
                f"<p><b>Step 1: what is lost.</b> The company expected {I} × {_et(1 + g / 100)} = {_et(I * (1 + g / 100), 1)} million back and now expects {I} × {_et(1 + ny / 100)} = "
                f"{_et(I * (1 + ny / 100), 1)} million. The gap is {_et(I * (g - ny) / 100, 1)} million.</p>"
                f"<p><b>Step 2: today's value.</b> {_et(I * (g - ny) / 100, 1)}/{_et(1 + k / 100)} = {tall(-d_npv, 3)} million.</p>"
                f"<p><b>Step 3: per share.</b> {tall(-d_npv, 3)}/{n} = <b>{tall(v, 3)}</b>.</p>"
                f"<p><b>Check:</b> the net present value falls from {tall(npv_g, 3)} to {tall(npv_n, 3)} million. It is still above zero, so the company should invest. Dropping the "
                f"project would cost the owners another {tall(npv_n / n, 3)} per share.</p>"
                f"<p><b>Remember:</b> the price reacts to news against expectations. The investment decision looks at the cost of capital only. {IKKE}</p>")
        return _kron(r, q, v, kand, kort, full, d=3, enhet="NOK per share")

    if form == "kontrakt":
        V, nv, p = r.choice([1800, 2400, 3000, 3600, 4500, 5000]), r.choice([90, 120, 150, 180, 240, 270, 300]), r.choice([0.25, 0.3, 0.4, 0.6, 0.7])
        sur = (1 - p) * nv
        v = 100 * sur / V
        if not 2 <= v <= 9 or abs(p - 0.5) < 0.05:
            raise Avvis("virkningen er for liten eller for stor")
        q = (f"<p>{firma} is worth NOK{NBSP}{tall(V)} million in the market. It has made an offer for a contract with a net present value of NOK{NBSP}{nv} million. Investors know "
             f"about the offer and have put the chance of winning at {tall(100 * p)}%. Today the company wins.</p><p>By how many percent should the share price rise?</p>")
        kand = [(100 * nv / V, "The whole contract is counted as news. Part of it was in the price already."),
                (100 * p * nv / V, "This is the part investors had counted on. It is already in the price."),
                (100 * sur / (V + sur), "The change is divided by the value after the news. A return is measured from the value before."),
                (100 * sur / (V - p * nv), "The change is divided by the value without the contract. The company was worth more than that before the news.")]
        kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> {_et(p)} × {nv} = {_et(p * nv, 0, 1)} million was priced in. The news is worth {nv} − {_et(p * nv, 0, 1)} = {_et(sur, 0, 1)} million, "
                f"which is {_et(sur, 0, 1)}/{tall(V)} of the company.</p>")
        full = (hva + f"<p><b>Step 1: what was in the price.</b> {_et(p)} × {nv} = {_et(p * nv, 0, 1)} million.</p>"
                f"<p><b>Step 2: the surprise.</b> The contract is now certain, so the company gains {nv} − {_et(p * nv, 0, 1)} = {_et(sur, 0, 1)} million.</p>"
                f"<p><b>Step 3: in percent.</b> {_et(sur, 0, 1)}/{tall(V)} = <b>{prosent_tekst(v, 2)}</b>.</p>"
                f"<p><b>Check:</b> if it had lost, the price would have fallen by {_et(p * nv, 0, 1)}/{tall(V)} = {prosent_tekst(100 * p * nv / V, 2)}. Weighted by the chances the two "
                f"moves cancel: {_et(p)} × {prosent_tekst(v, 2)} − {_et(1 - p)} × {prosent_tekst(100 * p * nv / V, 2)} = 0.</p>"
                f"<p><b>Remember:</b> news = what it is worth minus what investors had counted on. {IKKE}</p>")
        return _pros(r, q, v, kand, kort, full)

    # resultat: resultatet er bedre enn i fjor, men dårligere enn ventet
    pe = r.choice([12, 14, 15, 16, 18, 20])
    fjor, ventet = r.choice([4.0, 5.0, 6.0, 8.0, 10.0]), 0
    ventet = rund(fjor * r.choice([1.15, 1.2, 1.25, 1.3, 1.4]), 2)
    fakt = rund(ventet * r.choice([0.92, 0.94, 0.95, 0.96]), 2)
    if fakt < fjor * 1.05:
        raise Avvis("resultatet skal være klart bedre enn i fjor")
    P0, P1 = pe * ventet, pe * fakt
    v = 100 * (fakt / ventet - 1)
    q = (f"<p>{firma} reports earnings of NOK{NBSP}{tall(fakt, 2)} per share, up from NOK{NBSP}{tall(fjor, 2)} last year. Investors had expected NOK{NBSP}{tall(ventet, 2)}. They "
         f"value the share at {pe} times the earnings they expect to last and take this year's number as the new level. The market did not move.</p>"
         f"<p>By how many percent should the share price change?</p>")
    kand = [(100 * (fakt / fjor - 1), "The new number is compared with last year. The price before the report was built on what investors expected."),
            (100 * (fakt - ventet) / fjor, "The surprise is divided by last year's earnings. The price before the report was built on the expected ones."),
            (-v, "The sign is turned around. Were investors pleased or disappointed?"),
            (100 * (fjor / ventet - 1), "Last year's earnings are compared with the forecast. The new number is not used.")]
    kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> The price was {pe} × {tall(ventet, 2)} = {_et(P0, 0, 2)} and becomes {pe} × {tall(fakt, 2)} = {_et(P1, 0, 2)}. Earnings grew, but less "
            f"than expected.</p>")
    full = (f"<p><b>Good results can be bad news.</b> The price before the report already held the growth investors expected. What counts is the earnings surprise: released minus "
            f"expected earnings.</p>"
            f"<p><b>Step 1: the surprise.</b> {tall(fakt, 2)} − {tall(ventet, 2)} = {tall(fakt - ventet, 2)} per share.</p>"
            f"<p><b>Step 2: the price before the report.</b> {pe} × {tall(ventet, 2)} = {_et(P0, 0, 2)}.</p>"
            f"<p><b>Step 3: the price after it.</b> {pe} × {tall(fakt, 2)} = {_et(P1, 0, 2)}. The change is {_et(P1, 0, 2)}/{_et(P0, 0, 2)} − 1 = <b>{prosent_tekst(v, 2)}</b>.</p>"
            f"<p><b>Check:</b> the multiple does not matter when it stays the same: {tall(fakt, 2)}/{tall(ventet, 2)} − 1 gives the same number.</p>"
            f"<p><b>Remember:</b> compare with what was expected, never with last year. {IKKE}</p>")
    return _pros(r, q, v, kand, kort, full)


# ---------------------------------------------------------------------------
# emh-kostnad · Slår strategien markedet etter kostnader?
# ---------------------------------------------------------------------------
H_GEBYR = hjelp3(
    "A fee is a certain cost that comes every year. An active fund must earn it back before its investors are better off than in an index fund.",
    "Return after fees = return before fees − fee. The index fund has a fee too, so compare the two funds after fees. Over many years each fund grows by its "
    "own factor (1 + return after fees)<sup>T</sup>. Not on the formula sheet.",
    "<p><b>Step 1: before fees.</b> What does each fund earn? In an efficient market funds with the same beta earn the same.</p>"
    "<p><b>Step 2: after fees.</b> Take each fund's own fee away from its own return.</p>"
    "<p><b>Step 3: compare.</b> For one year, take the difference in percent. For an amount after many years, let each fund grow on its own and subtract at the "
    "end.</p>"
    "<p><b>Watch out:</b> the money you lose to fees early would have grown too.</p>")


@_fam("emh-kostnad", ["netto", "grense", "gebyr", "aar", "kroner"], tittel="Does the strategy beat the market after costs?",
      hjelp=hjelp3(
          "A pattern in returns is worth something only if it survives the cost of trading on it. Compare the return after costs with what the "
          "market pays for the same beta.",
          f"Net alpha = return of the strategy − costs − [{RF} + β({RM} − {RF})]. Trading cost per year = round trips per year × (cost of buying + cost "
          f"of selling). Not on the formula sheet.",
          "<p><b>Step 1: the fair return.</b> Use the CAPM with the beta of the strategy.</p>"
          "<p><b>Step 2: the costs per year.</b> Replacing the whole portfolio once means selling everything and buying everything, so you pay twice.</p>"
          "<p><b>Step 3: what is left.</b> Take both away from the return. Only what is left can count as beating the market.</p>"
          "<p><b>Watch out:</b> beating the market is not enough. The strategy must earn more than its beta requires, after every trade is paid for.</p>"))
def _kostnad(r, form):
    rf, mrp = _marked(r)
    rm = rf + mrp
    b = r.choice([0.9, 1.1, 1.2, 1.3])

    if form in ("netto", "grense", "kroner"):
        n, c = r.choice([4, 6, 12]), r.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.4])
        krav = _pen(rf + b * mrp)
        a = r.choice([1.8, 2.4, 3.0, 3.6, 4.2, 4.8])
        rp = krav + a
        _pen(rp, 1)
        kost = _pen(2 * n * c)
        v = a - kost
        hvor = {4: "every quarter", 6: "every second month", 12: "every month"}[n]
        if form == "netto":
            if abs(v) < 0.4 or v > 3 or v < -3 or abs(rp - kost - rm) < 0.3:
                raise Avvis("resultatet er ikke tydelig")
            q = (f"<p>A strategy buys the winners of the last {'quarter' if n == 4 else 'month' if n == 12 else 'two months'} and replaces the whole portfolio {hvor}. Before costs it has "
                 f"returned {_pt(rp)} a year with a beta of {_et(b)}. The market has returned {_pt(rm)} and the risk-free rate was {_pt(rf)}. Buying costs {_pt(c, 2)} of the "
                 f"amount and selling costs the same. Take the costs straight from the yearly return.</p><p>What is the alpha of the strategy per year after trading "
                 f"costs?</p>")
            kand = [(a, "This is alpha before costs. The strategy trades a lot, so ask what that takes away."),
                    (a - n * c, "Only one of the two trades is charged for. Replacing a portfolio means both selling and buying."),
                    (rp - kost - rm, "The return after costs is compared with the market, as if beta were 1."),
                    (a - 2 * c, f"The cost of a single round trip is used. The portfolio is replaced {n} times a year."),
                    (rp - kost - rf, f"This is what is left above {RF}. No charge has been made for market risk.")]
            kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> Before costs: {_pt(rp)} − ({_pt(rf)} + {_et(b)} × {_pt(mrp)}) = {_pt(a)}. Costs: {n} × 2 × {_pt(c, 2)} = {_pt(kost)}. "
                    f"{'Something is left.' if v > 0 else 'The costs eat all of it.'}</p>")
            full = (f"<p><b>A pattern is not a profit.</b> Momentum shows up in the data, but you must trade often to follow it. If the costs are as large as the gain, "
                    f"prices can keep the pattern and the market can still be efficient in practice.</p>"
                    f"<p><b>Step 1: the fair return.</b> {_pt(rf)} + {_et(b)} × {_pt(mrp)} = {_pt(krav)}.</p>"
                    f"<p><b>Step 2: alpha before costs.</b> {_pt(rp)} − {_pt(krav)} = {_pt(a)}.</p>"
                    f"<p><b>Step 3: the costs.</b> {n} replacements a year, each with one sale and one purchase: {n} × 2 × {_pt(c, 2)} = {_pt(kost)}.</p>"
                    f"<p><b>Step 4: alpha after costs.</b> {_pt(a)} − {_pt(kost)} = <b>{prosent_tekst(v, 2)}</b>.</p>"
                    f"<p><b>Check:</b> the strategy keeps {_pt(rp)} − {_pt(kost)} = {_pt(rp - kost)} while a passive portfolio with the same beta gives {_pt(krav)}. "
                    f"{'The strategy is ahead, before tax and your own time.' if v > 0 else 'You are better off doing nothing.'}</p>"
                    f"<p><b>Remember:</b> count both trades and every replacement. {IKKE}</p>")
            return _pros(r, q, v, kand, kort, full)
        if form == "grense":
            v = a / n
            if abs(rund(v, 3) - v) > 1e-9:
                raise Avvis("grensen skal være et pent tall")
            q = (f"<p>A strategy replaces its whole portfolio {hvor}. Before costs it returns {_pt(rp)} a year with a beta of {_et(b)}. The market returns {_pt(rm)} and the "
                 f"risk-free rate is {_pt(rf)}. Take the costs straight from the yearly return.</p><p>How much can one round trip (selling and buying the whole portfolio "
                 f"once) cost, in percent of the amount, before the alpha is gone?</p>")
            kand = [(a / (2 * n), "This is the limit for each single trade. A round trip is a sale and a purchase together."),
                    ((rp - rm) / n, "The return is compared with the market, as if beta were 1."),
                    (a, "This is what all the trades of a year can cost together. Spread it over the round trips."),
                    ((rp - rf) / n, "The whole excess return is spread over the trades. Most of it is pay for market risk, which you get without trading.")]
            kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> Alpha before costs is {_pt(rp)} − ({_pt(rf)} + {_et(b)} × {_pt(mrp)}) = {_pt(a)} a year. Spread over {n} round trips it is "
                    f"{_pt(a)}/{n}.</p>")
            full = (f"<p><b>What you are solving for.</b> The strategy is worth following as long as alpha is above zero after costs. So find the cost that brings it to exactly "
                    f"zero.</p>"
                    f"<p><b>Step 1: the fair return.</b> {_pt(rf)} + {_et(b)} × {_pt(mrp)} = {_pt(krav)}.</p>"
                    f"<p><b>Step 2: alpha before costs.</b> {_pt(rp)} − {_pt(krav)} = {_pt(a)} a year.</p>"
                    f"<p><b>Step 3: per round trip.</b> {_pt(a)}/{n} = <b>{prosent_tekst(v, 2)}</b>.</p>"
                    f"<p><b>Step 4: judge it.</b> Large, liquid shares are cheaper than this to trade in most cases. Small, illiquid shares can cost several percent. That is where "
                    f"many patterns are strongest and why they can last.</p>"
                    f"<p><b>Check:</b> {n} × {prosent_tekst(v, 2)} = {_pt(a)}, so nothing is left.</p>"
                    f"<p><b>Remember:</b> the more often you trade, the less each trade may cost. {IKKE}</p>")
            return _pros(r, q, v, kand, kort, full)
        # kroner
        kap = r.choice([200_000, 300_000, 400_000, 500_000, 750_000, 1_000_000])
        x = v * kap / 100
        if abs(v) < 0.4 or abs(v) > 3 or v > 0:
            raise Avvis("strategien skal tape etter kostnader")
        fast = r.choice(["momentum", "news", "chart"])
        q = (f"<p>A friend shows you a {fast} strategy that returned {_pt(rp)} last year before costs, with a beta of {_et(b)}. The market returned {_pt(rm)} and bills returned "
             f"{_pt(rf)}. The strategy replaces the whole portfolio {hvor}. Buying costs {_pt(c, 2)} of the amount and selling costs the same. Take the "
             f"costs straight from the yearly return.</p>"
             f"<p>You would have put in NOK{NBSP}{tall(kap)}. How much more or less than a passive portfolio with the same beta would you have earned after costs? Write less "
             f"with a minus.</p>")
        kand = [(a * kap / 100, "The trading costs are missing."),
                ((a - n * c) * kap / 100, "Only one of the two trades is charged for. Replacing a portfolio means both selling and buying."),
                ((rp - kost - rm) * kap / 100, "The strategy is compared with the market itself, as if beta were 1."),
                (-kost * kap / 100, "These are the costs alone. The strategy also earned something before costs."),
                (-x, "The sign is turned around. Which of the two is larger, the gain before costs or the costs?")]
        kort = (f"<p><b>{_nok(x)}.</b> Alpha before costs is {_pt(rp)} − {_pt(krav)} = {_pt(a)}. The costs are {n} × 2 × {_pt(c, 2)} = {_pt(kost)}. "
                f"{tall(kap)} × ({_pt(a)} − {_pt(kost)}) = {tall(x)}.</p>")
        full = (f"<p><b>Compare with the right alternative.</b> The passive portfolio is a mix of an index fund and bills with the same beta. It earns the CAPM return without "
                f"trading.</p>"
                f"<p><b>Step 1: the passive return.</b> {_pt(rf)} + {_et(b)} × {_pt(mrp)} = {_pt(krav)}.</p>"
                f"<p><b>Step 2: the strategy after costs.</b> {n} × 2 × {_pt(c, 2)} = {_pt(kost)} in costs, so {_pt(rp)} − {_pt(kost)} = {_pt(rp - kost)} is left.</p>"
                f"<p><b>Step 3: the difference.</b> {_pt(rp - kost)} − {_pt(krav)} = {_pt(v)}.</p>"
                f"<p><b>Step 4: in NOK.</b> {tall(kap)} × ({_pt(v)}) = <b>{tall(x)}</b>.</p>"
                f"<p><b>Check:</b> the gain before costs is {tall(a * kap / 100)} and the costs are {tall(kost * kap / 100)}. The broker earned more on the strategy than you "
                f"did.</p>"
                f"<p><b>Remember:</b> a strategy must pay for its trades before it can beat the market. {IKKE}</p>")
        return _kron(r, q, x, kand, kort, full)

    if form == "gebyr":
        a, fa, fi = r.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8]), r.choice([1.2, 1.4, 1.5, 1.6, 1.8]), r.choice([0.1, 0.2, 0.3])
        v = a - fa + fi
        fond = r.choice(FOND)
        q = (f"<p>{fond} has a beta of 1. Its manager is skilled: before fees the alpha is {_pt(a)} a year. The fund charges {_pt(fa)} a year. An index fund with the same beta "
             f"charges {_pt(fi)}.</p><p>How many percentage points more or less than the index fund does {fond} give its investors per year, after fees? Write less with a "
             f"minus.</p>")
        kand = [(a - fa, "The index fund is treated as free. It has a fee too, which you do not pay if you choose the active fund."),
                (a - fa - fi, "The fee of the index fund is added to the bill. You pay one of the two fees, not both."),
                (fi - fa, "The skill of the manager is left out. This is only the gap between the fees."),
                (a + fi, "The fee of the active fund is left out."),
                (-v, "The sign is turned around.")]
        kort = (f"<p><b>{prosent_tekst(v, 2)}.</b> The manager adds {_pt(a)}, but the fee is {_pt(fa)} − {_pt(fi)} = {_pt(fa - fi)} higher. The skill is real and the investors still "
                f"lose.</p>")
        full = (f"<p><b>Who gets the alpha?</b> A skilled manager can beat the market before fees. What reaches you is alpha after fees and the alternative is a cheap index "
                f"fund, not a free one.</p>"
                f"<p><b>Step 1: the active fund.</b> Compared with the market it gives {_pt(a)} − {_pt(fa)} = {_pt(a - fa)}.</p>"
                f"<p><b>Step 2: the index fund.</b> Compared with the market it gives −{_pt(fi)}.</p>"
                f"<p><b>Step 3: the difference.</b> {_pt(a - fa)} − ({_pt(-fi)}) = <b>{prosent_tekst(v, 2)}</b>.</p>"
                f"<p><b>Check:</b> to break even the manager needs an alpha of {_pt(fa - fi)} before fees, the gap between the two fees. This one has {_pt(a)}.</p>"
                f"<p><b>Remember:</b> in an efficient market alpha before fees is zero on average, so the extra fee is what you lose. {IKKE}</p>")
        return _pros(r, q, v, kand, kort, full, hjelp=H_GEBYR)

    # aar: forskjellen i honorar over mange år
    kap, T = r.choice([100_000, 200_000, 300_000, 500_000]), r.choice([10, 15, 20, 25, 30])
    g, fa, fi = r.choice([6.0, 7.0, 8.0]), r.choice([1.2, 1.4, 1.5, 1.7]), r.choice([0.2, 0.3])
    A, B = kap * (1 + (g - fi) / 100) ** T, kap * (1 + (g - fa) / 100) ** T
    v = A - B
    fond = r.choice(FOND)
    q = (f"<p>You save NOK{NBSP}{tall(kap)} for {T} years. Suppose the market is efficient, so that both an index fund and {fond} earn {_pt(g)} a year before fees. The index fund charges "
         f"{_pt(fi)} a year and {fond} charges {_pt(fa)}. Take the fee straight from the yearly return.</p>"
         f"<p>How many NOK less do you have after {T} years with {fond}?</p>")
    kand = [(kap * (fa - fi) / 100 * T, "The fees are added year by year without interest. The money you lose early would have grown too."),
            (kap * ((1 + (fa - fi) / 100) ** T - 1), "The gap between the fees is compounded on its own. Compound each fund at its own return and compare the two amounts."),
            (kap * (1 + g / 100) ** T - B, "The index fund is treated as free. It charges a small fee too."),
            (kap * (fa - fi) / 100, "This is the difference after one year only.")]
    kort = (f"<p><b>{_nok(v)}.</b> Index fund: {tall(kap)} × {_et(1 + (g - fi) / 100, 3)}<sup>{T}</sup> = {tall(A)}. {fond}: {tall(kap)} × {_et(1 + (g - fa) / 100, 3)}<sup>{T}</sup> = "
            f"{tall(B)}.</p>")
    full = (f"<p><b>Why a small fee matters.</b> If the market is efficient, the manager cannot expect to earn more than the index before fees. The higher fee is then a sure loss. It "
            f"comes every year and takes a share of everything you have saved.</p>"
            f"<p><b>Step 1: the index fund.</b> {_pt(g)} − {_pt(fi)} = {_pt(g - fi)} a year. {tall(kap)} × {_et(1 + (g - fi) / 100, 3)}<sup>{T}</sup> = {tall(A)}.</p>"
            f"<p><b>Step 2: the active fund.</b> {_pt(g)} − {_pt(fa)} = {_pt(g - fa)} a year. {tall(kap)} × {_et(1 + (g - fa) / 100, 3)}<sup>{T}</sup> = {tall(B)}.</p>"
            f"<p><b>Step 3: the difference.</b> {tall(A)} − {tall(B)} = <b>{tall(rund(A) - rund(B))}</b>.</p>"
            f"<p><b>Check:</b> the simple sum of the fee gap is {tall(kap)} × {_pt(fa - fi)} × {T} = {tall(kap * (fa - fi) / 100 * T)}. The answer must be larger, since the lost money "
            f"would have grown.</p>"
            f"<p><b>Remember:</b> in an efficient market you choose the cheap fund. {IKKE}</p>")
    if abs((rund(A) - rund(B)) - rund(v)) > 0.5:
        raise Avvis("avrundingen går ikke opp")
    return _kron(r, q, v, kand, kort, full, hjelp=H_GEBYR)


# ===========================================================================
# Verbale spørsmål
# ===========================================================================
# ---------------------------------------------------------------------------
# emh-form · Hvilken form er brutt? (S12, S13 II, F15, S18, S21)
# ---------------------------------------------------------------------------
H_FORM = hjelp3(
    "The three forms of market efficiency differ in one thing only: how much information the price already holds.",
    "Weak form: past prices and trading volumes. Semi-strong form: all public information as well. Strong form: private information too. Each form "
    "contains the narrower one, so when a narrow form fails, the wider ones fail with it.",
    "<p><b>Step 1: name the information.</b> What must the trader know to follow the strategy? Past prices, public news or a secret?</p>"
    "<p><b>Step 2: ask for an abnormal return.</b> If the strategy earns only what its risk requires, nothing has failed.</p>"
    "<p><b>Step 3: count outwards.</b> Find the narrowest form that says this information is in the price already. Then think about the forms that "
    "contain it.</p>"
    "<p><b>Watch out:</b> evidence about a wide form says nothing about the narrower ones.</p>")

statisk("emh-form-s01", tema="emh", type="tolkning", hjelp=H_FORM,
        q="<p>Companies that report better earnings than expected keep beating the market for nine months after the report, by 0.8% a month after "
          "adjusting for risk. Assume that the adjustment for risk is right.</p><p>Which forms of market efficiency are violated?</p>",
        alternativer=[
            R("The semi-strong and the strong form"),
            F("The semi-strong form only", "The strong form says that the price holds public information and more. Can it survive when public information is "
                                           "missing from the price?"),
            F("The weak, the semi-strong and the strong form", "The weak form is about past prices and volumes. The buyer here uses an earnings report, so "
                                                               "nothing is said about that form."),
            F("None of them, since the price moves in the right direction", "The direction is right, but the reaction takes nine months. Everyone who buys after the "
                                                                            "report earns more than the risk requires."),
        ],
        kort="<p><b>Semi-strong and strong.</b> The report is public, so the price should have reacted at once. The strong form contains the semi-strong one and "
             "fails with it. Nothing is said about the weak form.</p>",
        full="<p><b>What each form promises.</b> The weak form promises that past prices are of no use. The semi-strong form promises the same for all public "
             "information. The strong form promises it for everything, also secrets.</p>"
             "<p><b>Step 1: the information.</b> You buy after an earnings report. That is public news, not a past price and not a secret.</p>"
             "<p><b>Step 2: the return.</b> It is 0.8% a month beyond the pay for risk. You could have earned it by reading the paper.</p>"
             "<p><b>Step 3: count outwards.</b> The semi-strong form fails, since public news was not in the price. The strong form claims even more, so it fails too. "
             "The weak form is untouched: you did not use past prices.</p>"
             "<p><b>Check:</b> what would an efficient price have done? It would have jumped on the day of the report and then moved only on new information.</p>"
             "<p><b>Remember:</b> public news that pays afterwards breaks semi-strong and strong. Add one line about the risk model: if it is wrong, the return may be "
             "pay for risk.</p>")

statisk("emh-form-s02", tema="emh", type="tolkning", hjelp=H_FORM,
        q="<p>A student tests a rule on 40 years of data. Buy every share that has risen by more than 10% in the last month, hold it for a month and start again. "
          "After costs the rule earns 4% a year more than its risk requires.</p><p>If the result holds, which forms of market efficiency are violated?</p>",
        alternativer=[
            R("All three forms"),
            F("The weak form only", "The rule uses past prices, so this form fails. But past prices are also part of the information that the wider forms talk "
                                    "about."),
            F("The semi-strong form only, since share prices are public", "Prices are public, but past prices also belong to a narrower form. Start there and count "
                                                                          "outwards."),
            F("The weak and the semi-strong form, since no secret was used", "No secret was needed. But the strong form says that everything is in the price, secrets "
                                                                             "and public information alike."),
        ],
        kort="<p><b>All three.</b> The rule needs past prices only, so the weak form fails. The semi-strong and the strong form contain the weak one, so they fail "
             "with it.</p>",
        full="<p><b>Think of three boxes inside each other.</b> The smallest holds past prices. The next holds all public information, past prices included. The largest "
             "holds everything, secrets included. A form is true only if everything in its box is in the price.</p>"
             "<p><b>Step 1: the information.</b> The rule looks at the return of the last month. That lies in the smallest box.</p>"
             "<p><b>Step 2: the return.</b> 4% a year after costs and risk is abnormal. So something in the smallest box was not in the price.</p>"
             "<p><b>Step 3: count outwards.</b> The same piece of information lies in all three boxes. All three claims are false.</p>"
             "<p><b>Check:</b> turn it around. If the strong form were true, no information at all could give an abnormal return. A rule that anybody can compute from "
             "a price chart would be impossible.</p>"
             "<p><b>Remember:</b> a rule that works on past prices breaks everything. A common mistake is to stop at the weak form.</p>")

statisk("emh-form-s03", tema="emh", type="tolkning", hjelp=H_FORM,
        q="<p>Engineers in a mining company find a large deposit. They buy shares in the company before the find is announced and earn large abnormal returns.</p>"
          "<p>What can you conclude about the three forms of market efficiency?</p>",
        alternativer=[
            R("The strong form is violated, but you learn nothing about the other two"),
            F("All three forms are violated, since somebody has beaten the market", "Beating the market counts against a form only if the information used is of the kind "
                                                                                    "that form talks about."),
            F("The semi-strong form is violated, since the price rose when the find was announced", "A jump on the day of the announcement is what this form predicts. "
                                                                                                    "The engineers traded before that day."),
            F("No form is violated, since insider trading is against the law", "The law decides who may trade. Efficiency is about what the price holds, legal or not."),
        ],
        kort="<p><b>Only the strong form is violated.</b> The engineers used private information that was not in the price. Whether past prices and public news are priced "
             "correctly is another question.</p>",
        full="<p><b>What the strong form claims.</b> The price holds everything that anyone knows, also what only insiders know. Then not even an engineer who has seen the find "
             "could gain from it.</p>"
             "<p><b>Step 1: the information.</b> The find was a secret when the engineers bought. It was neither a past price nor public.</p>"
             "<p><b>Step 2: the return.</b> They earned far more than the risk of the share requires, so the secret was not in the price. The strong form fails.</p>"
             "<p><b>Step 3: the narrower forms.</b> They say nothing about secrets. When the find was announced, the price may have jumped to the right level within minutes. "
             "That would be exactly what the semi-strong form expects.</p>"
             "<p><b>Check:</b> compare with a case that looks alike. Suppose all you know is that the price rose before the announcement. Then private information was on its way "
             "into the price, which is consistent with the strong form. Here you know more: who traded and what they earned.</p>"
             "<p><b>Remember:</b> insiders who earn: strong form broken. Nothing more.</p>")

statisk("emh-form-s04", tema="emh", type="tolkning", hjelp=H_FORM,
        q="<p>Three studies of the same stock market:</p><ul><li>Rules based on price charts earn nothing after costs.</li><li>Funds that study annual reports earn what their "
          "risk requires.</li><li>Directors who trade in their own company earn 6% a year more than their risk requires.</li></ul><p>What is the strongest form of efficiency "
          "that fits all three?</p>",
        alternativer=[
            R("The semi-strong form"),
            F("The weak form", "The first study supports this form. What does the second study add?"),
            F("The strong form", "This form leaves nothing for the directors to earn. Look at the third study."),
            F("None of them, since the directors earn too much", "Directors know more than the public. Their gains say nothing about how public information is "
                                                                 "priced."),
        ],
        kort="<p><b>Semi-strong.</b> Charts and annual reports give nothing extra, so past prices and public information are in the price. The directors gain from private "
             "information, so the strong form does not fit.</p>",
        full="<p><b>Test one form at a time, from the narrowest.</b> Stop at the last one that survives.</p>"
             "<p><b>Step 1: the weak form.</b> It says that past prices are useless. The first study agrees.</p>"
             "<p><b>Step 2: the semi-strong form.</b> It says that public information is useless too. Annual reports are public and the funds that study them earn a normal "
             "return. The second study agrees.</p>"
             "<p><b>Step 3: the strong form.</b> It says that private information is useless as well. The directors know their company from the inside and earn 6% too much. The "
             "third study disagrees.</p>"
             "<p><b>Check:</b> could the 6% be pay for risk? The study has adjusted for risk. If its model is wrong, the verdict on the strong form is open again. That is the "
             "joint hypothesis problem.</p>"
             "<p><b>Remember:</b> this is close to how many economists see large stock markets: public information is priced, secrets are not.</p>")

statisk("emh-form-s05", tema="emh", type="paastand", hjelp=H_FORM,
        q="<p>Which of these observations contradicts the weak form of market efficiency?</p>",
        alternativer=[
            R("Selling after a 5% fall and buying back after a 5% rise beats buy and hold, after risk and costs"),
            F("Half of all active funds earned more than the market index last year, before their fees were paid", "Chance alone puts about half of them above the "
                                                                                                                "index and half below. No rule is described."),
            F("Shares with a low dividend yield have had larger price gains than shares with a high dividend yield", "The return is price gain plus dividend. A company "
                                                                                                                    "that pays out less grows more in price."),
            F("One share rose by 400% last year while the market as a whole rose by 8%", "This is hindsight. Good surprises give large gains. Could past prices have "
                                                                                       "picked that share in advance?"),
        ],
        kort="<p><b>The trading rule.</b> It uses past prices only and still earns more than the risk requires. The other three are what chance, dividends and surprises give in "
             "an efficient market.</p>",
        full="<p><b>What would break the weak form?</b> A rule that uses nothing but past prices or volumes, can be followed in advance and earns an abnormal return after "
             "costs.</p>"
             "<p><b>Step 1: the rule with 5% moves.</b> It needs only the price history. You can follow it in real time. It beats buy and hold after risk and costs. All the "
             "conditions hold, so the weak form fails.</p>"
             "<p><b>Step 2: half of the funds.</b> Before fees the average active fund holds the market. Some must be above and some below.</p>"
             "<p><b>Step 3: low dividend yield.</b> A share gives its return as dividend and as price gain. Less of one means more of the other. The total return is what "
             "matters.</p>"
             "<p><b>Step 4: one great share.</b> Some share is always the best one. An efficient market moves on surprises and some surprises are huge.</p>"
             "<p><b>Remember:</b> look for a rule you could have followed beforehand. A result you can only see afterwards proves nothing.</p>")


# ---------------------------------------------------------------------------
# emh-sti · Lese kursbanen rundt en kunngjøring (S13 II 2c, Topic 7)
# ---------------------------------------------------------------------------
def _sti(pkt, topp, alt):
    """CAR rundt dag 0 som inline-SVG. pkt: [(dag, prosent)], topp: øverste tall på aksen."""
    X = lambda d: 44 + (d + 30) * 262 / 70
    Y = lambda v: 158 - v * 118 / topp
    f = lambda v: f"{v:.1f}"
    linje = " L".join(f"{f(X(d))},{f(Y(v))}" for d, v in pkt)
    ut = [f'<figure><svg viewBox="0 0 320 204" width="380" role="img" aria-label="{alt}">',
          '<text x="4" y="16" font-size="13" fill="#6e6e73">Cumulative abnormal return</text>']
    for v in (0, topp // 2, topp):
        ut.append(f'<line x1="44" y1="{f(Y(v))}" x2="306" y2="{f(Y(v))}" stroke="#d2d2d7" stroke-width="1"/>')
        ut.append(f'<text x="38" y="{f(Y(v) + 4.5)}" text-anchor="end" font-size="13" fill="#1d1d1f">{v}%</text>')
    ut.append(f'<line x1="{f(X(0))}" y1="30" x2="{f(X(0))}" y2="164" stroke="#6e6e73" stroke-width="1.2" stroke-dasharray="4 4"/>')
    for d in (-30, -15, 0, 20, 40):
        ut.append(f'<text x="{f(X(d))}" y="180" text-anchor="middle" font-size="13" fill="#1d1d1f">{tall(d)}</text>')
    ut.append('<text x="306" y="198" text-anchor="end" font-size="13" fill="#6e6e73">Days from the announcement</text>')
    ut.append(f'<path d="M{linje}" stroke="#1f63c4" stroke-width="2.6" stroke-linejoin="round" fill="none"/></svg></figure>')
    return "".join(ut)


H_STI = hjelp3(
    "The path shows how fast the news reached the price. You read three parts: before day 0, on day 0 and after day 0.",
    "An efficient price jumps when news becomes public and is flat afterwards, unless more news arrives. A rise before the day means that somebody knew or "
    "guessed. A drift after the day means that the reaction was not finished at once.",
    "<p><b>Step 1: before the announcement.</b> Is the path flat or does it move? Only private information or good guesses can move it here.</p>"
    "<p><b>Step 2: on the day.</b> The size of the jump is the part of the news that was still a surprise.</p>"
    "<p><b>Step 3: afterwards.</b> Could somebody who only reads the news have earned an abnormal return from here on? If so, the semi-strong form is in "
    "trouble.</p>"
    "<p><b>Watch out:</b> a jump is not a sign of inefficiency. It is what new information looks like.</p>")

statisk("emh-sti-s01", tema="emh", type="tolkning", hjelp=H_STI,
        q="<p>The figure shows the average for companies that received a takeover bid. Day 0 is the day the bid was announced.</p>"
          + _sti([(-30, 0), (-26, 0.4), (-22, -0.2), (-18, 0.6), (-14, 1.8), (-10, 3.4), (-6, 6.1), (-3, 8.6), (-1, 11), (0, 26), (5, 26.5), (10, 25.8), (16, 26.4),
                  (22, 25.9), (28, 26.3), (34, 25.8), (40, 26.1)], 30,
                 "Cumulative abnormal return: near 0% until day −18, rising to 11% on day −1, 26% on day 0 and about 26% until day 40.")
          + "<p>What does the path say about market efficiency?</p>",
        alternativer=[
            R("Part of the news reached the price early and the rest on day 0, which fits the semi-strong form"),
            F("The jump on day 0 breaks the semi-strong form, since an efficient price does not move by 15% in a day", "New information of this size should move the "
                                                                                                                      "price a lot. What counts is what happens after the jump."),
            F("The rise before day 0 breaks the semi-strong form, since the price moved without public news", "That rise seems to come from people who knew or guessed. The "
                                                                                                             "semi-strong form makes no promise about private information."),
            F("The flat part after day 0 shows that investors have stopped caring about the bid", "The bid is in the price already. Without more news there is nothing to "
                                                                                                 "react to."),
        ],
        kort="<p><b>An early rise, then an immediate reaction.</b> The rise before day 0 looks like private information on its way into the price. After day 0 the path is flat, "
             "so nobody could earn anything extra on the public news.</p>",
        full="<p><b>Read the three parts one by one.</b></p>"
             "<p><b>Step 1: before day 0.</b> The path starts to climb about two weeks before the bid. Nothing was public yet. It looks as if some people knew or guessed and their "
             "trades pulled the price up.</p>"
             "<p><b>Step 2: day 0.</b> The path jumps by about 15 percentage points. This is the part of the bid that was still a surprise.</p>"
             "<p><b>Step 3: after day 0.</b> The path is flat. If you bought when you read about the bid, you earned no abnormal return. That is what the semi-strong form "
             "promises.</p>"
             "<p><b>Check:</b> what about the strong form? The bidder knew about the bid before day 0, but the price held only part of it. The jump shows what was missing. So the path "
             "does not fit the strong form in full. It does not tell you who traded or what they earned.</p>"
             "<p><b>Remember:</b> a rise before = leaks, rumours or insider trading. A jump and then flat = public news is priced at once.</p>")

statisk("emh-sti-s02", tema="emh", type="tolkning", hjelp=H_STI,
        q="<p>The figure shows the average for companies that reported much better earnings than expected. Day 0 is the day of the report. The adjustment for risk is "
          "right.</p>"
          + _sti([(-30, 0), (-24, 0.1), (-18, -0.1), (-12, 0.1), (-6, 0), (-1, 0.1), (0, 5), (5, 5.7), (10, 6.2), (16, 6.9), (22, 7.4), (28, 8.0), (34, 8.5), (40, 8.9)], 10,
                 "Cumulative abnormal return: 0% until day −1, 5% on day 0 and then rising slowly to about 9% on day 40.")
          + "<p>What does the path say about market efficiency?</p>",
        alternativer=[
            R("The reaction was too slow, so the semi-strong form is violated"),
            F("The market is efficient, since the price jumped the same day", "The jump was a good start. Look at what a buyer on day 1 earned."),
            F("Only the strong form is violated, since the news came from the company", "Once the report is out, the news is public. A buyer after day 0 needs no "
                                                                                       "secret."),
            F("Only the weak form is violated, since the price keeps rising", "The buyer acts on an earnings report, not on the price history. And this form cannot fail "
                                                                             "alone, since the wider forms contain it."),
        ],
        kort="<p><b>Too slow.</b> The path should be flat after day 0. Here you could read the report, buy on day 1 and still earn about 4% beyond the pay for risk.</p>",
        full="<p><b>This pattern has a name.</b> It is the post-earnings announcement drift. Prices move at once in the right direction, but not all the way.</p>"
             "<p><b>Step 1: before day 0.</b> The path is flat. Nothing seems to have leaked and the report was a surprise.</p>"
             "<p><b>Step 2: day 0.</b> The path jumps by 5%. Investors understand that the news is good.</p>"
             "<p><b>Step 3: after day 0.</b> It climbs by about 4 percentage points more in 40 days. The report was public the whole time. Whoever bought after reading it earned an "
             "abnormal return.</p>"
             "<p><b>Step 4: the forms.</b> Public information was not fully in the price, so the semi-strong form fails. The strong form contains it and fails too.</p>"
             "<p><b>Check:</b> is the drift pay for risk? Then the market could still be efficient. The question says that the adjustment for risk is right, so this way out is "
             "closed. On the exam you should mention it.</p>"
             "<p><b>Remember:</b> drift after public news = slow reaction. Ask about risk before you conclude.</p>")

statisk("emh-sti-s03", tema="emh", type="tolkning", hjelp=H_STI,
        q="<p>On day 0 a company told the market about a huge new project. The plans had grown inside the company during the twenty days before. Nobody outside had been told and "
          "there was no other news in the period.</p>"
          + _sti([(-30, 0), (-26, 0.3), (-22, -0.3), (-20, 0), (-18, 7), (-15, 11), (-11, 14.5), (-7, 17), (-3, 19), (-1, 19.8), (0, 20), (6, 20.2), (12, 19.8), (18, 20.1),
                  (24, 19.9), (30, 20.2), (40, 20)], 24,
                 "Cumulative abnormal return: 0% until day −20, then rising to 20% on day −1 and flat at 20% from day 0 to day 40.")
          + "<p>What does the path suggest?</p>",
        alternativer=[
            R("Private information was in the price before the announcement, which is consistent with the strong form"),
            F("The market ignored the project on day 0, which goes against the semi-strong form of market efficiency", "Look at the level on the day before. What was left "
                                                                                                                      "to react to?"),
            F("The price rose for twenty days in a row, which goes against the weak form of market efficiency", "You see the rise afterwards. The weak form asks if past "
                                                                                                               "prices could have told you in advance that it would go on."),
            F("The announcement was a disappointment, since a good project should have lifted the price that day", "The path has gained 20% in all. When the news comes, the "
                                                                                                                  "price does not fall."),
        ],
        kort="<p><b>The secret was already priced.</b> The whole rise came before day 0, while the project was known inside the company only. On the day itself nothing was left to "
             "learn.</p>",
        full="<p><b>An odd path.</b> The price moves when nothing is public. It stands still when the news comes.</p>"
             "<p><b>Step 1: before day 0.</b> The path climbs by 20% from day −20. The only news in the period is the project and only insiders knew it. So private "
               "information must have found its way into the price, through leaks or insider trades.</p>"
               "<p><b>Step 2: day 0.</b> No jump. The price already held the news.</p>"
               "<p><b>Step 3: the forms.</b> The strong form says that prices hold private information too. The price rose while the plans grew, so the path is consistent with that. Nothing here goes against the weak or the "
               "semi-strong form.</p>"
               "<p><b>Check:</b> does the path prove the strong form? No. It does not show who traded. If insiders bought while the price climbed and earned an abnormal return, that would go "
               "against the strong form. To say so you must know who traded and what they earned.</p>"
               "<p><b>Remember:</b> a rise before the news is consistent with the strong form. Insiders who earn abnormal returns break it. Say which of the two you know.</p>")

statisk("emh-sti-s04", tema="emh", type="tolkning", hjelp=H_STI,
        q="<p>A popular newspaper praised a small company on day 0. The company had published all the facts in the article months before. The figure shows the share.</p>"
          + _sti([(-30, 0), (-24, 0.4), (-18, -0.3), (-12, 0.3), (-6, 0), (-1, 0.2), (0, 16), (3, 14), (7, 11), (12, 7.5), (17, 4.5), (22, 2.2), (28, 0.8), (34, 0.3), (40, 0.1)], 20,
                 "Cumulative abnormal return: 0% until day −1, 16% on day 0 and then falling back to about 0% on day 40.")
          + "<p>What does the path say about market efficiency?</p>",
        alternativer=[
            R("The price moved without new information, which goes against the semi-strong form"),
            F("The market is efficient, since the price ended where it started", "The end point is right. But a price is supposed to be right on every day in between "
                                                                                "too."),
            F("The market is efficient, since the price reacted on the day of the article", "A fast reaction is a good sign only when there is something new to react to. "
                                                                                           "What was new in the article?"),
            F("The strong form is violated, but the semi-strong form is not", "All the facts were public. No secret is involved here."),
        ],
        kort="<p><b>No new information, so no reason to move.</b> The facts were public months before. The jump was an overreaction and whoever sold on day 0 earned an abnormal "
             "return.</p>",
        full="<p><b>Prices should move on new information only.</b> The date a newspaper writes about something is not the date it became known.</p>"
             "<p><b>Step 1: what was new?</b> Nothing. The company had published the facts long before. In a semi-strong efficient market they were in the price already.</p>"
             "<p><b>Step 2: day 0.</b> The path jumps by 16%. Many readers bought because of the attention, not because of news.</p>"
             "<p><b>Step 3: after day 0.</b> The path slides back to zero. Whoever sold on day 0, or sold short, earned about 16% beyond the pay for risk. Public information was "
             "enough to do it.</p>"
             "<p><b>Step 4: why did nobody stop it?</b> Selling short a small company is costly and risky. Nobody could know how high the price would go before it turned.</p>"
             "<p><b>Check:</b> compare with an efficient path. With new information the jump would have stayed. Without new information there would have been no jump.</p>"
             "<p><b>Remember:</b> a jump that fades is an overreaction. A drift that continues is a reaction that came too slowly. Both go against the semi-strong form.</p>")


# ---------------------------------------------------------------------------
# emh-bevis · Hva er og er ikke et bevis mot effisiens?
# ---------------------------------------------------------------------------
H_BEVIS = hjelp3(
    "A surprising return is not yet evidence against efficient markets. First you must rule out luck, pay for risk and costs.",
    "Abnormal return = actual return − normal return (not on the formula sheet). The normal return comes from a model such as the CAPM, so every test checks the market and the "
    "model at the same time. That is the joint hypothesis problem.",
    "<p><b>Step 1: could it be luck?</b> Count how many tried. With many funds, some do very well by chance.</p>"
    "<p><b>Step 2: could it be pay for risk?</b> The model that says what is normal may miss a source of risk.</p>"
    "<p><b>Step 3: could you have earned it?</b> The rule must use information you had at the time and survive the costs.</p>"
    "<p><b>Step 4: turn it around.</b> Not finding a gain does not prove that there is none. Is the test strong enough to see it?</p>")

statisk("emh-bevis-s01", tema="emh", type="tolkning", hjelp=H_BEVIS,
        q="<p>Over 25 years a portfolio of small companies has had a CAPM alpha of 3% a year with a t-value of 3.1. A friend says that this proves that the market is "
          "inefficient.</p><p>What is the best reply?</p>",
        alternativer=[
            R("He is wrong, since the alpha may also mean that the CAPM is the wrong model"),
            F("He is right, since a t-value of 3.1 rules out that the alpha is chance", "Chance is ruled out, but chance is only one explanation. What else is an alpha "
                                                                                        "measured against?"),
            F("He is wrong, since the alpha of a portfolio is always zero in an efficient market", "That is what you expect if the model is right too. These data show an "
                                                                                                   "alpha that is not zero."),
            F("He is wrong, since no conclusion can be drawn from only 25 years of returns", "The t-value takes the length of the period into account. The alpha is clearly "
                                                                                             "different from zero."),
        ],
        kort="<p><b>The joint hypothesis problem.</b> Alpha is the return beyond what the CAPM calls normal. If the CAPM misses a risk, the alpha is pay for that risk and the market can "
             "still be efficient.</p>",
        full="<p><b>An alpha has two parents.</b> One is the return you observe. The other is the model that says what the return should have been. When the two disagree, either of them "
             "can be to blame.</p>"
             "<p><b>Step 1: is it chance?</b> A t-value of 3.1 is well above 1.96. So chance is a poor explanation.</p>"
             "<p><b>Step 2: explanation one.</b> The CAPM is right and small companies were too cheap. Then investors made a mistake for 25 years and the market is inefficient.</p>"
             "<p><b>Step 3: explanation two.</b> The market is right and the CAPM is not. Small companies may carry a risk that beta does not see, for example that they suffer more in bad "
             "times. Then 3% is fair pay.</p>"
             "<p><b>Step 4: can the test choose?</b> No. Both explanations give the same alpha.</p>"
             "<p><b>Check:</b> this is why the factor SMB was added to the CAPM. In the larger model much of such an alpha disappears.</p>"
             "<p><b>Remember:</b> an alpha that is not zero means an inefficient market or a wrong model. You never learn which from the alpha alone.</p>")

statisk("emh-bevis-s02", tema="emh", type="tolkning", hjelp=H_BEVIS,
        q="<p>When the dividend yield of the stock market is high, the market tends to return more over the next years. The yield is public. Does this pattern show that the market is "
          "inefficient?</p>",
        alternativer=[
            R("No, prices are low in risky times, so the high return can be pay for risk"),
            F("Yes, since a public number can be used to predict the return", "Being able to predict a return is not enough. It must be higher than the risk at the time requires."),
            F("Yes, since you can earn the high return without extra risk", "Think of when the yield is high. Would you call those calm years?"),
            F("No, since companies decide their dividends and the market does not", "The yield is the dividend divided by the price. Dividends change slowly. It is mostly the price that "
                                                                                    "moves the yield."),
        ],
        kort="<p><b>Not evidence of inefficiency.</b> In bad times investors demand a higher risk premium. Prices fall, dividends hardly change and the yield goes up. The high return "
             "that follows can be that premium.</p>",
        full="<p><b>The yield is a thermometer for fear.</b> It is the dividend divided by the price.</p>"
             "<p><b>Step 1: bad times come.</b> Risk goes up. Investors demand more pay for holding shares, so the expected return rises.</p>"
             "<p><b>Step 2: the price.</b> A higher required return lowers today's price. Companies do not like to cut dividends, so the dividend stays about the same. The yield rises.</p>"
             "<p><b>Step 3: the years after.</b> On average investors get the higher return they demanded. The pattern is there, but it is the risk premium that varies over time.</p>"
             "<p><b>Step 4: the verdict.</b> E(r<sub>M</sub>) = r<sub>f</sub> + pay for risk. When the pay for risk goes up, a higher return is normal and not abnormal. Nothing goes against "
             "efficiency.</p>"
             "<p><b>Check:</b> was it easy to earn? You had to buy when everyone was afraid and hold on through the losses. That is risk, not a free lunch.</p>"
             "<p><b>Remember:</b> a predictable return breaks efficiency only if it is more than the risk requires.</p>")

statisk("emh-bevis-s03", tema="emh", type="tolkning", hjelp=H_BEVIS,
        q="<p>There are 1" + NBSP + "600 active funds in a market. A fund without skill has a 50% chance of beating the index each year. 50 of the funds have now beaten it five years in a "
          "row. A newspaper writes that this shows that some managers have skill.</p><p>What do you say?</p>",
        alternativer=[
            R("Luck alone would give about 50 such funds, so it shows nothing"),
            F("It is right, since five wins in a row have a chance of only 3%", "3% is the chance for one fund that you picked in advance. Here the winners are picked afterwards from a large "
                                                                                "crowd."),
            F("It is right, since nobody beats the market five times without better information", "Somebody always does when enough people try. How many would you expect from coin tosses?"),
            F("It is wrong, since an active fund cannot beat the index in an efficient market", "It can, in any single year and even several years in a row. The question is whether there are "
                                                                                                 "more winners than chance gives."),
        ],
        kort="<p><b>Luck is enough.</b> If each year is a coin toss, the chance of five wins is 0.5<sup>5</sup> = 1/32. Of 1" + NBSP + "600 funds that is 50.</p>",
        full="<p><b>The lucky ones are always visible.</b> Put enough people in a room and let them toss coins. Someone will get heads five times in a row. Nobody would call it skill.</p>"
             "<p><b>Step 1: the chance for one fund.</b> Without skill each year is a coin toss. Five wins in a row: 0.5<sup>5</sup> = 0.03125, "
             "or 1/32.</p>"
             "<p><b>Step 2: the number to expect.</b> 1" + NBSP + "600/32 = 50 funds.</p>"
             "<p><b>Step 3: compare.</b> There are 50. That is just what luck predicts.</p>"
             "<p><b>Step 4: what would count?</b> Clearly more than 50 such funds. Or that the same funds went on to win in the years after the list was made.</p>"
             "<p><b>Check:</b> the test does not prove that nobody has skill. A few skilled managers may hide among the lucky ones. You cannot see who they are.</p>"
             "<p><b>Remember:</b> before you admire a record, ask how many tried.</p>")

statisk("emh-bevis-s04", tema="emh", type="tolkning", hjelp=H_BEVIS,
        q="<p>A manager runs NOK" + NBSP + "40 billion and truly adds 0.1% a year. The yearly return of the fund has a standard deviation of 20%. You test the alpha on 20 years of "
          "data.</p><p>What will you most likely find?</p>",
        alternativer=[
            R("Nothing significant, although the skill is real and worth a lot of money"),
            F("A significant alpha, since the manager adds NOK" + NBSP + "40 million every single year",
              "The amount is large because the fund is large. The test compares 0.1% with the swings in the return."),
            F("A significant alpha, since 20 years are enough to remove the noise", "The noise shrinks slowly with time. With a standard deviation of 20% a year it is still several percent "
                                                                                    "after 20 years."),
            F("An alpha of zero, which proves that the manager has no skill", "Not seeing something in noisy data is not the same as proving that it is not there."),
        ],
        kort="<p><b>The skill drowns in noise.</b> 0.1% a year is tiny next to swings of 20%. The manager earns NOK" + NBSP + "40 million a year for the investors and no test can show it.</p>",
        full="<p><b>Why skill is hard to prove.</b> A test asks whether the alpha is large compared with its uncertainty. It does not ask whether it is large in NOK.</p>"
             "<p><b>Step 1: what the manager adds.</b> 0.1% of NOK" + NBSP + "40 billion is NOK" + NBSP + "40 million a year. Nobody would call that unimportant.</p>"
             "<p><b>Step 2: the noise.</b> The return swings by 20% a year. The average over 20 years still has an uncertainty of about 20%/√20 = 4.5%.</p>"
             "<p><b>Step 3: compare.</b> 0.1% against 4.5%. The t-value is around 0.02. You cannot tell this manager from one without skill.</p>"
             "<p><b>Step 4: what it means for the debate.</b> Those who believe in efficiency say that no skill has been proven. Those who do not say that the tests are too weak. Both are "
             "right.</p>"
             "<p><b>Check:</b> a risk model removes some of the noise, since the market part of the swings can be taken away. It helps, but not nearly enough here.</p>"
             "<p><b>Remember:</b> no significant alpha is not proof of an efficient market.</p>")

statisk("emh-bevis-s05", tema="emh", type="tolkning", hjelp=H_BEVIS,
        q="<p>You test every trading rule that has been published in the last 30 years. None of them beats the market after risk and costs. Why does this not prove that no rule can "
          "beat the market?</p>",
        alternativer=[
            R("Whoever finds a rule that works has good reason to keep it secret"),
            F("Rules that did not work in the data are never published", "If this were the problem, the published rules would look better than they are. You found that none of "
                                                                         "them works."),
            F("The joint hypothesis problem makes every test of a trading rule useless", "That problem is about the model for the normal return. It makes conclusions weaker, but the "
                                                                                       "tests are not useless."),
            F("The costs should be left out when you judge if a rule beats the market", "Then the rules would look better than they are. What counts is what is left after costs."),
        ],
        kort="<p><b>Selection bias.</b> You only see the rules that people chose to tell about. A rule that works is worth more in use than in print.</p>",
        full="<p><b>Ask how the rules ended up on your list.</b> Somebody had to publish them. That is a choice and it is not random.</p>"
             "<p><b>Step 1: a rule that works.</b> Its owner can earn on it every year. If it is published, others follow it, prices adjust and the gain is gone. So the owner says "
             "nothing.</p>"
             "<p><b>Step 2: a rule that no longer works.</b> It costs nothing to give it away. It may even sell a book.</p>"
             "<p><b>Step 3: your sample.</b> It holds mostly rules of the second kind. That none of them works tells you little about the rules you cannot see.</p>"
             "<p><b>Step 4: the conclusion.</b> The result fits an efficient market. It fits a market with a few quiet winners as well.</p>"
             "<p><b>Check:</b> try it on a friend. If he offers you a rule that has always worked, ask why he is giving it away instead of using it.</p>"
             "<p><b>Remember:</b> before you trust a test, ask who decided what you got to see.</p>")


# ---------------------------------------------------------------------------
# emh-anomali · Kjente anomalier og hvorfor de kan bestå
# ---------------------------------------------------------------------------
H_ANOMALI = hjelp3(
    "An anomaly is a pattern in returns that is hard to fit with an efficient market. The question is always why nobody has traded it away.",
    "Two camps. Risk: the pattern is pay for a risk the model misses, so the market is efficient. Behaviour: investors react too slowly, too strongly or "
    "with too little attention. In both cases trading costs can keep the pattern alive.",
    "<p><b>Step 1: describe the pattern.</b> Who earns more than the model says and over which horizon?</p>"
    "<p><b>Step 2: ask what a believer in efficiency would say.</b> Is there a risk that could earn this return?</p>"
    "<p><b>Step 3: ask what a sceptic would say.</b> Which mistake would investors have to make again and again?</p>"
    "<p><b>Step 4: count the costs.</b> Can the gain be earned after trading?</p>"
    "<p><b>Watch out:</b> do not mix the two camps. A premium for risk and a mistake by investors are opposite explanations.</p>")

statisk("emh-anomali-s01", tema="emh", type="begrep", hjelp=H_ANOMALI,
        q="<p>Small companies and companies with a high book-to-market ratio have returned more than the CAPM says. How would someone who believes in efficient markets explain it?</p>",
        alternativer=[
            R("They carry risk that beta misses, so the extra return is fair pay"),
            F("Analysts have made the same mistakes about them again and again", "This is what the sceptics say. It means that the prices were wrong."),
            F("Most investors have not yet discovered that these companies return more", "The pattern has been public for decades. In an efficient market a known free gain disappears."),
            F("They are cheap to trade, so investors keep more of what they earn", "Small companies are expensive to trade. And the pattern is measured before costs."),
        ],
        kort="<p><b>A risk premium.</b> Small companies feel a downturn harder and companies with a high book-to-market ratio are closer to financial distress. Beta does not capture this. "
             "Fama and French read the pattern this way.</p>",
        full="<p><b>Two readings of the same numbers.</b> Everybody agrees that the returns were high. They disagree on why.</p>"
             "<p><b>Step 1: the efficient reading.</b> The CAPM has one source of risk. In real life investors also fear other things. Small companies suffer more when business conditions get "
             "worse. A high book-to-market ratio is common among companies in trouble. Investors want pay for both.</p>"
             "<p><b>Step 2: what follows.</b> The alpha in the CAPM is a sign that the model is too small. Add the factors SMB and HML and most of the pattern is explained.</p>"
             "<p><b>Step 3: the other reading.</b> Lakonishok, Shleifer and Vishny say that analysts are too gloomy about companies that have done badly and too optimistic about the stars. Then "
             "prices are wrong and the market is not efficient.</p>"
             "<p><b>Check:</b> can the data choose? Not easily. It is the joint hypothesis problem again. There is no agreement.</p>"
             "<p><b>Remember:</b> risk premium = efficient. Forecast errors = inefficient. Know both and say which is which.</p>")

statisk("emh-anomali-s02", tema="emh", type="tolkning", hjelp=H_ANOMALI,
        q="<p>A group of small, illiquid shares earns 3% a year more than the model says. The shares in the group change every year, so each January you must sell the old ones and buy the new "
          "ones. That costs 4% of the amount. The pattern has been known for many years.</p><p>Why has nobody traded it away?</p>",
        alternativer=[
            R("Following the pattern costs more every year than it gives"),
            F("Large investors are not allowed to own shares in small companies", "Some have such rules, but many do not. The numbers in the question give a better reason."),
            F("The gain is too small to be seen in the data by anyone", "It has been seen. The question is whether it can be earned."),
            F("A pattern that everyone knows about can never give a gain", "That is what you would expect of a free gain. This one is not free to collect."),
        ],
        kort="<p><b>The costs eat it.</b> Every year you gain 3% and pay 4%. Nobody has a reason to push the prices until the pattern is gone.</p>",
        full="<p><b>What removes a pattern?</b> Traders who earn money on it. They buy what is too cheap until it no longer is. If they cannot earn, they stay away and the pattern "
             "stays.</p>"
             "<p><b>Step 1: the gain.</b> 3% a year beyond what the model calls normal.</p>"
             "<p><b>Step 2: the cost.</b> 4% a year for selling the old shares and buying the new ones. Illiquid shares have few buyers and sellers, so the gap between the buying and the "
             "selling price is large.</p>"
             "<p><b>Step 3: the net result.</b> Every year you end 1% behind.</p>"
             "<p><b>Step 4: what about efficiency?</b> No trader can earn an abnormal return after costs. So the pattern can live in a market that is efficient in practice.</p>"
             "<p><b>Check:</b> what if the same shares stayed in the group? Then you could hold them for many years and pay the 4% only once. You would earn more than the model says. That can be "
             "seen as a premium: pay for owning something that is hard to sell.</p>"
             "<p><b>Remember:</b> always compare the size of a pattern with the cost of trading on it.</p>")

statisk("emh-anomali-s03", tema="emh", type="fakta", hjelp=H_ANOMALI,
        q="<p>What do studies of past returns say about winners and losers in the stock market?</p>",
        alternativer=[
            R("Winners of the last months tend to go on winning, but over several years the pattern turns"),
            F("Winners of the last five years tend to go on winning, but winners of the last months soon fall back", "The two horizons have changed places. Which of them is momentum?"),
            F("Winners tend to go on winning at every horizon, from a few months to many years", "This holds for one of the horizons. Extreme winners over many years have done worse than the "
                                                                                                "losers afterwards."),
            F("There is no pattern at any horizon, which is why the weak form is widely accepted", "No pattern is what the weak form predicts. The data show two."),
        ],
        kort="<p><b>Momentum first, reversal later.</b> Over some months winners beat losers. After about five extreme years the losers have beaten the winners. Both patterns use past prices, so both "
             "challenge the weak form.</p>",
        full="<p><b>Two patterns that pull in opposite directions.</b> The horizon decides which one you see.</p>"
             "<p><b>Step 1: some months.</b> Rank all shares by their return over the last months. The best ones go on beating the worst ones, for up to about a year. This is momentum. The factor is "
             "called UMD or WML: winners minus losers.</p>"
             "<p><b>Step 2: several years.</b> Rank them by their return over the last five years instead. Now the extreme losers beat the extreme winners in the years after. This is reversal.</p>"
             "<p><b>Step 3: possible reasons.</b> Investors may be slow to react to news, which gives momentum. Then they may go too far, which gives reversal. Those who believe in efficiency look for "
             "a risk premium instead, but no good explanation of which risk momentum pays for has been found.</p>"
             "<p><b>Step 4: can you earn it?</b> Momentum needs frequent trading, so costs take much of the gain.</p>"
             "<p><b>Check:</b> both use past prices only. If they survive risk and costs, they go against the weak form and so against all three forms.</p>"
             "<p><b>Remember:</b> months = momentum, years = reversal.</p>")

statisk("emh-anomali-s04", tema="emh", type="tolkning", hjelp=H_ANOMALI,
        q="<p>When companies report their earnings on a Friday, the price reacts less on the day and drifts more in the weeks after than for reports on other days. The drift goes up after good "
          "news and down after bad news.</p><p>Which explanation fits best?</p>",
        alternativer=[
            R("Investors pay less attention before the weekend, so the price needs more time to take in the news"),
            F("Reports on Fridays make the company riskier, so investors demand a higher return in the weeks after", "The weekday changes nothing in the business. And the drift goes down after bad "
                                                                                                                     "news, which is no reward."),
            F("Companies choose Fridays for good news only, so the price has to rise for some weeks", "The drift goes both ways: up after good news and down after bad news."),
            F("The news has already leaked before a Friday, so the price has nothing to react to", "Then the price would be flat after the report. Here it keeps moving."),
        ],
        kort="<p><b>Too little attention.</b> The news is the same, but fewer people read it on a Friday. The reaction comes later. That goes against the semi-strong form.</p>",
        full="<p><b>What an efficient market would do.</b> The weekday should not matter. The report is public the moment it is out and the price should take it in at once.</p>"
             "<p><b>Step 1: the day itself.</b> The reaction is weaker on Fridays. Part of the news is not in the price in the evening.</p>"
             "<p><b>Step 2: the weeks after.</b> The drift is stronger. The missing part comes later, in the same direction as the first reaction.</p>"
             "<p><b>Step 3: find an explanation that covers both.</b> If investors are on their way home, they read the report on Monday or later. That gives a small reaction first and a longer drift "
             "after. A risk story does not cover both, since the drift is negative after bad news.</p>"
             "<p><b>Step 4: the verdict.</b> Somebody who reads carefully on Friday evening can earn on public information. That goes against the semi-strong form.</p>"
             "<p><b>Check:</b> the gain is small and must be collected in many trades. Costs can explain why the pattern lives on.</p>"
             "<p><b>Remember:</b> attention is limited. News that few people read reaches the price slowly.</p>")


# ---------------------------------------------------------------------------
# emh-passiv · Aktiv eller passiv når markedet er effisient?
# ---------------------------------------------------------------------------
H_PASSIV = hjelp3(
    "If prices already hold all public information, looking for cheap shares gives nothing back. What is left for an investor to decide?",
    "In an efficient market every share has an alpha of zero. You expect a fair return for the market risk and nothing for firm-specific risk. Fees and trading "
    "costs come off in any case.",
    "<p><b>Step 1: what does public information give you?</b> If it is in the price already, nothing beyond the fair return.</p>"
    "<p><b>Step 2: what still matters?</b> Diversification, costs, tax and how much risk you can live with.</p>"
    "<p><b>Step 3: test each suggestion.</b> Does it need prices to be wrong? If so, it does not belong in an efficient market.</p>"
    "<p><b>Watch out:</b> a fair price is not the same as a safe share and a good company is not the same as a good share.</p>")

statisk("emh-passiv-s01", tema="emh", type="tolkning", hjelp=H_PASSIV,
        q="<p>You believe that the stock market is efficient in the semi-strong form. You have no inside information. How should you invest your savings?</p>",
        alternativer=[
            R("Buy a cheap, broad index fund and use bills to set the risk"),
            F("Pick the fund that has beaten the market by most in five years", "If prices are right, that record is luck or more risk. It says little about the next five years."),
            F("Read the annual reports and buy the companies with the best news", "The reports are public. The price has moved before you finish reading."),
            F("Stay in bills, since no share gives more than its risk requires", "A fair return still includes pay for market risk. You would give up that pay."),
        ],
        kort="<p><b>Passive.</b> You cannot find cheap shares with public information, so do not pay for the attempt. Diversify, keep costs low and choose the share of bills after your risk "
             "aversion.</p>",
        full="<p><b>What the belief rules out.</b> Semi-strong efficiency means that charts, news and annual reports are in the price already. Every share has an expected alpha of zero.</p>"
             "<p><b>Step 1: choose the risky part.</b> Firm-specific risk gives no extra return, so get rid of it. A broad index fund does that in one trade.</p>"
             "<p><b>Step 2: keep the costs down.</b> Fees and trading costs are certain. Without an alpha there is nothing to pay them with. Buy and hold.</p>"
             "<p><b>Step 3: choose how much.</b> How much you put in the index fund and how much in bills depends on your risk aversion. This is the only decision left that is about you.</p>"
             "<p><b>Check:</b> are you giving something up? In an efficient market, no. You still earn the market risk premium, only without extra costs.</p>"
             "<p><b>Remember:</b> efficient market = diversify, hold and pay little. It does not mean that shares are a bad investment.</p>")

statisk("emh-passiv-s02", tema="emh", type="tolkning", hjelp=H_PASSIV,
        q="<p>Suppose that all shares are priced correctly. Is there anything left for a portfolio manager to do?</p>",
        alternativer=[
            R("Yes, she can diversify, limit tax and match the risk to the age and wealth of the client"),
            F("No, a handful of shares picked at random is then just as good as any other portfolio", "Each share is fairly priced, but a handful of them leaves firm-specific risk that nobody pays "
                                                                                                    "for."),
            F("Yes, she can look for the shares that the other investors have priced too low", "That is the one task that disappears when all prices are right."),
            F("No, all investors should then hold exactly the same mix of shares and bills", "They can hold the same shares. How much each should have in bills is another question."),
        ],
        kort="<p><b>Yes.</b> Correct prices remove one task only: finding cheap shares. Diversification, tax and the right level of risk for the client still matter.</p>",
        full="<p><b>Correct prices do not build a portfolio.</b> They only tell you that no share is a bargain.</p>"
             "<p><b>Step 1: diversification.</b> A price can be right for a share that is very risky on its own. The price pays you for market risk only. Someone must make sure that the "
             "firm-specific risk is gone.</p>"
             "<p><b>Step 2: tax.</b> Two investors with different tax should not always hold the same securities. The market price cannot take care of that.</p>"
             "<p><b>Step 3: the right risk.</b> A person of 30 with a steady job can live with more risk than a person of 70 who lives on her savings. Someone who works in an oil company should not "
             "hold many oil shares.</p>"
             "<p><b>Step 4: what falls away.</b> Searching for shares that are too cheap. If all prices are right, there are none.</p>"
             "<p><b>Check:</b> picking shares at random with darts is a popular joke about efficient markets. It is right about the price and wrong about the risk: a few darts give poor "
             "diversification.</p>"
             "<p><b>Remember:</b> efficiency takes away the search for alpha, not the need for a portfolio.</p>")

statisk("emh-passiv-s03", tema="emh", type="tolkning", hjelp=H_PASSIV,
        q="<p>Lyngmo Paper has falling sales, thin margins and a weak management. Tindra Foods grows fast, has high margins and the best manager in its industry. All of this is well known. You "
          "believe in the semi-strong form of market efficiency.</p><p>Which share is the better buy?</p>",
        alternativer=[
            R("Neither of them, since both prices reflect what is known"),
            F("Tindra Foods, since a better company gives a better return", "You also pay more for the better company. What is left for the buyer?"),
            F("Lyngmo Paper, since the market always punishes weak companies too hard", "That would be a rule based on public information. In this market no such rule works."),
            F("Tindra Foods, since a safer company has a higher expected return", "Less market risk lowers the required return. And what is known about the company is in the price."),
        ],
        kort="<p><b>Neither.</b> Tindra Foods is the better company and costs more for that reason. At the right price both give the return their market risk requires.</p>",
        full="<p><b>A good company is not the same as a good share.</b> The return depends on what you get and on what you pay for it.</p>"
             "<p><b>Step 1: what is known.</b> Sales, margins and the quality of the management are public. In the semi-strong form they are in the price.</p>"
             "<p><b>Step 2: the prices.</b> The price of Tindra Foods is high compared with its earnings, since investors expect growth. The price of Lyngmo Paper is low, since they expect "
             "trouble.</p>"
             "<p><b>Step 3: the return from here.</b> If both companies do as expected, both shares give a fair return for their beta. Neither has an alpha.</p>"
             "<p><b>Step 4: what would change it?</b> A surprise. If the weak company does a little less badly than expected, its share rises. You cannot know this in advance from public "
             "facts.</p>"
             "<p><b>Check:</b> if one of them were clearly the better buy, everyone would buy it until it was not.</p>"
             "<p><b>Remember:</b> known quality is paid for. Only news gives an abnormal return.</p>")

statisk("emh-passiv-s04", tema="emh", type="tolkning", hjelp=H_PASSIV,
        q="<p>Suppose that the market is efficient and that no manager has special information. What do you expect of the average active fund with the same beta as the index, after "
          "costs?</p>",
        alternativer=[
            R("It ends below the index, by about its extra fees and trading costs"),
            F("It ends at the index, since all the shares it buys are fairly priced", "Fair prices give the same return as the index before costs. What happens after costs?"),
            F("It ends above the index in bad years, since the manager can sell in time", "To sell in time she must see the fall coming. With public information only she cannot."),
            F("It ends below the index, since picking shares gives a loss before costs", "With fair prices her picks are neither good nor bad on average. The gap has another source."),
        ],
        kort="<p><b>Below, by the extra costs.</b> Before costs the shares give a fair return whoever picks them. After costs the more expensive fund is behind.</p>",
        full="<p><b>Two steps: before costs and after costs.</b></p>"
             "<p><b>Step 1: before costs.</b> Every share has an alpha of zero. Any mix of them has an alpha of zero too. With the same beta as the index the average active fund earns the same as the "
             "index.</p>"
             "<p><b>Step 2: the costs.</b> The active fund pays analysts and trades more often. Its fee is higher. All of it is taken from the return of the investors.</p>"
             "<p><b>Step 3: after costs.</b> The gap to the index is the extra cost. With 1.5% against 0.2% the fund ends 1.3 percentage points below on average.</p>"
             "<p><b>Step 4: single funds.</b> Some end far above and some far below in a given year. That is luck when nobody has special information. The average is still behind.</p>"
             "<p><b>Check:</b> it holds without an efficient market as well. Active investors together own the market, so before costs they earn the market return on average.</p>"
             "<p><b>Remember:</b> active management must first earn back its costs. In an efficient market it cannot expect to.</p>")
