# -*- coding: utf-8 -*-
"""Flyt FIE400, tema «aksje» (Equity valuation). Kontrakten er docs/fie400-forfatterspek.md § 7
   og docs/fie402-trening-spek.md.

   Familier (regnespørsmål med tallsvar)
     aksje-krav       r_E fra kursen til et selskap uten vekst
     aksje-gordon     Gordon med riktig første utbytte (D0, D1, E0 eller E1 er gitt)
     aksje-vekst      vekst og utbytte fra utbytteandel og ROE
     aksje-roe        ROE i hver periode fra vekst og utbytteandel
     aksje-pvgo       PVGO fra kursen, fra en plan eller fra ROE
     aksje-implisitt  vekst, ROE eller r_E som ligger i kursen
     aksje-nesteaar   kurs og avkastning om ett år
     aksje-skaper     når tilbakeholdt overskudd skaper eller ødelegger verdi
     aksje-tofase     to veksttakter
     aksje-utsatt     første utbytte eller første vekst i år n
     aksje-trefase    tre og fire faser
     aksje-valg       velg prosjekt etter kurs per aksje
     aksje-avslutt    kursen når prosjektet avsluttes
     aksje-stopp      hva retten til å avslutte er verdt
     aksje-tocapm     to aksjer, CAPM og Gordon
     aksje-pe         P/E og P/B fra ROE, utbytteandel og risiko

   Verbale grupper: aksje-likegyldig, aksje-omstart, aksje-pvgoord, aksje-peord.

   Konvensjoner (Topic 11 og fasitene våren 2023 til høsten 2026)
     - Kursen er rett etter dagens utbytte. E0 er nettopp rapportert, D0 nettopp betalt.
     - Veksten begynner i år 1: E1 = E0(1 + g). Det står i hver oppgave. Er E1 eller D1 gitt,
       vokser den ikke en gang til.
     - d er utbytteandelen, b = 1 − d er plowback, g = ROE × b i samme år.
     - Verdi uten vekst er E0/r_E, så PVGO = P0 − E0/r_E (ikke E1/r_E, den gamle formelen).
     - Avslutter selskapet etter år T, er utbyttet i år T som planlagt og D(T+1) = E(T) for alltid.

   Hver form av en oppgavetype er en egen funksjon. Familien velger form først og trekker tall
   til de er gode (_trekk), så formene fordeler seg jevnt. Rekkefølgen i FORMER er valgt for det.
"""
from trening_lib import *  # noqa: F401,F403

KJERNE = {"aksje-krav", "aksje-roe", "aksje-pvgo", "aksje-trefase", "aksje-valg", "aksje-avslutt"}
TOPP = {"aksje-trefase", "aksje-avslutt"}
NAVN = {
    "aksje-likegyldig": "Explain: when the payout ratio does not matter",
    "aksje-omstart": "Explain: what the right to stop or restart is worth",
    "aksje-pvgoord": "Explain: what PVGO says",
    "aksje-peord": "Explain: what a high P/E means",
}

# Fiktive selskaper.
SELSKAP = ["Stormvik Seafood", "Granlia Timber", "Havtind Robotics", "Ulvheim Energy", "Bekkelund Foods",
           "Kvitvær Shipping", "Tangvik Marine", "Rognli Paper", "Fossgard Power", "Solhaug Dairy",
           "Lyngstrand Media", "Myrvoll Cement", "Steinvåg Subsea", "Brattholm Telecom", "Furulund Furniture",
           "Trollnes Mining", "Skogheim Brewery", "Nordlia Pharma", "Hestvik Aluminium", "Elvebakk Software"]

rE, P0, P1, E0, E1, D0, D1 = ("r<sub>E</sub>", "P<sub>0</sub>", "P<sub>1</sub>", "E<sub>0</sub>", "E<sub>1</sub>",
                              "D<sub>0</sub>", "D<sub>1</sub>")
AAR1 = "Earnings grow already in year 1, even though the firm has paid out everything until now."
DESIMALER = "The numbers are shown rounded, but all decimals are kept."


# ---------------------------------------------------------------- små hjelpere
def _t(x, d=3):
    """tall() uten flyttallsstøy: 7.5 × 1.025 vises som 7.688, ikke 7.687."""
    return tall(round(x, 9), d)


def _p(x, mind=0, maxd=4):
    """Rente som brøk i kortest eksakte prosentform: 0.125 → «12.5%», 0.05 → «5%»."""
    for d in range(mind, maxd + 1):
        if abs(rund(round(x * 100, 9), d) - x * 100) < 1e-7:
            return _t(x * 100, d) + "%"
    return _t(x * 100, maxd) + "%"


def _p2(x):
    """Svar i prosent, alltid to desimaler."""
    return _t(x * 100, 2) + "%"


def _f(x):
    """Faktoren 1 + x i kortest form med minst to desimaler: 0.1 → «1.10», 0.125 → «1.125»."""
    for d in range(2, 7):
        if abs(rund(1 + x, d) - (1 + x)) < 1e-9:
            return _t(1 + x, d)
    return _t(1 + x, 6)


def _a(x):
    """Tall i oppgaveteksten: uten desimaler når det er helt, ellers to."""
    return _t(x, 0 if heltall(x) else 2)


def _m(x, v="NOK"):
    """Beløp i oppgaveteksten: uten desimaler når det er helt, ellers to."""
    return penger(x, 0 if heltall(x) else 2, v)


def _b(x, v="NOK"):
    """Beløp i svar og mellomregning: alltid tre desimaler. Minus står inntil tallet."""
    x = round(x, 9)
    if rund(x, 3) < 0:
        return v + NBSP + tall(x, 3)
    return penger(abs(x), 3, v)


def _pot(n):
    """Potens: tom når n er 1."""
    return "" if n == 1 else f"<sup>{n}</sup>"


def _stor(s):
    return s[0].upper() + s[1:]


def _ar(s, e):
    """«year 4», «years 4 to 9» eller «year 10 on»."""
    if e is None:
        return f"year {s} on"
    return f"year {s}" if s == e else f"years {s} to {e}"


def _i(s, e):
    """Med preposisjon: «in years 4 to 9», «from year 10 on», «every year»."""
    if e is None:
        return "every year" if s == 1 else f"from year {s} on"
    return "in " + _ar(s, e)


def _aar(n):
    return f"{n} year" if n == 1 else f"{n} years"


def _perioder(faser):
    """[(antall år eller None, x, y, …)] → [(første år, siste år eller None, x, y, …)]"""
    ut, t = [], 0
    for n, *v in faser:
        ut.append((t + 1, None if n is None else t + n, *v))
        t += n or 0
    return ut


def _lop(faser, k):
    """Verdi nummer k (0 utbytteandel, 1 vekst eller ROE) over fasene, med like naboer slått sammen:
       «0% in years 1 to 3, 40% in years 4 to 9, 70% from year 10 on»."""
    biter = []
    for s, e, *v in _perioder(faser):
        if biter and abs(biter[-1][2] - v[k]) < 1e-12:
            biter[-1][1] = e
        else:
            biter.append([s, e, v[k]])
    return ", ".join(f"{_p(x)} {_i(s, e)}" for s, e, x in biter)


def _plantabell(faser, tittel="Growth in earnings"):
    """Planen som tabell: år, utbytteandel og vekst (eller ROE)."""
    return (f'<table class="data"><thead><tr><th>Years</th><th>Payout ratio</th><th>{tittel}</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{s} {'to ' + str(e) if e else 'and later'}</td><td class=\"n\">{_p(d)}</td>"
                      f'<td class="n">{_p(g)}</td></tr>' for s, e, d, g in _perioder(faser))
            + "</tbody></table>")


def _planliste(faser, tittel="Growth in earnings"):
    """Planen som to punkter, slik eksamen gir den: hver størrelse med sine egne skifteår."""
    return f"<ul><li>Payout ratio: {_lop(faser, 0)}.</li><li>{tittel}: {_lop(faser, 1)}.</li></ul>"


def _verdi(e0, r, faser):
    """Kursen og verdien av hver fase. faser = [(antall år eller None, d, g)], vekst fra år 1.
       Returnerer (pris, [dict(s, e, n, d, g, E, D, V, m, pv, Em, Ee)]): E og D er første år i fasen, V verdien
       ved starten av fasen (utgangen av år m), pv verdien i dag, Em og Ee overskuddet i år m og i siste år."""
    ut, m, em = [], 0, e0
    for n, d, g in faser:
        x = em * (1 + g)
        D = x * d
        if n is None:
            V = D / (r - g)
        elif abs(r - g) < 1e-12:
            V = n * D / (1 + r)
        else:
            V = D / (r - g) * (1 - ((1 + g) / (1 + r)) ** n)
        ee = None if n is None else em * (1 + g) ** n
        ut.append(dict(s=m + 1, e=None if n is None else m + n, n=n, d=d, g=g, E=x, D=D, V=V, m=m,
                       pv=V / (1 + r) ** m, Em=em, Ee=ee))
        em, m = ee, m + (n or 0)
    return sum(b["pv"] for b in ut), ut


def _pris(e0, r, faser):
    return _verdi(e0, r, faser)[0]


def _steg(bl, e0, k, nr=1, utb=False, gitt=None):
    """Løsningen fase for fase: ett avsnitt per fase i bl (fra _verdi). Returnerer (html, neste stegnummer).
       utb=True: e0 er dagens utbytte, ikke overskuddet. gitt: utbyttet i år 1 når det er oppgitt."""
    ut = []
    navn, S = ("The dividend", "D") if utb else ("Earnings", "E")
    for b in bl:
        m, s, e, n, d, g = b["m"], b["s"], b["e"], b["n"], b["d"], b["g"]
        fra = _t(b["Em"]) if m or e0 is None else _a(e0)
        hode = f"<p><b>Step {nr}: {_ar(s, e)}.</b> "
        if d == 0:
            t = (f"Nothing is paid out, so these years add nothing to the price. Earnings grow to E<sub>{e}</sub> = "
                 f"{fra} × {_f(g)}{_pot(n)} = {_t(b['Ee'])}.")
        else:
            vekst = f" × {_f(g)}" if g else ""
            andel = f" × {_p(d)}" if d != 1 else ""
            if gitt is not None and m == 0:
                t = f"{D1} = {_a(gitt)} is given. "
            else:
                t = f"D<sub>{s}</sub> = " + (f"{fra}{vekst}{andel} = {_t(b['D'])}. " if vekst or andel else
                                             f"{S}<sub>{m}</sub> = {_t(b['D'])}. ")
            if e is None:
                t += f"Perpetuity: {_t(b['D'])}/" + (f"({_p(k)} − {_p(g)})" if g else _p(k)) + f" = {_t(b['V'])}"
            elif g:
                t += (f"Growing annuity with {n} payments: {_t(b['D'])}/({_p(k)} − {_p(g)}) × [1 − "
                      f"({_f(g)}/{_f(k)})<sup>{n}</sup>] = {_t(b['V'])}")
            else:
                t += (f"Annuity with {n} payments: {_t(b['D'])}/{_p(k)} × [1 − 1/{_f(k)}<sup>{n}</sup>] = "
                      f"{_t(b['V'])}")
            t += (f" at the end of year {m}. Today: {_t(b['V'])}/{_f(k)}{_pot(m)} = <b>{_t(b['pv'])}</b>." if m else
                  " today.")
            if e is not None and gitt is not None and m == 0:
                t += f" The dividend reaches D<sub>{e}</sub> = {_a(gitt)} × {_f(g)}{_pot(n - 1)} = {_t(b['Ee'])}."
            elif e is not None:
                verb = "reaches" if utb else "reach"
                t += (f" {navn} {verb} {S}<sub>{e}</sub> = {fra} × {_f(g)}{_pot(n)} = {_t(b['Ee'])}." if g else
                      f" {navn} {'is' if utb else 'are'} still {_t(b['Ee'])}.")
        ut.append(hode + t + "</p>")
        nr += 1
    return "".join(ut), nr


def _summerer(deler, total, d=3):
    """Tallene som vises, skal summere til totalen som vises."""
    if abs(sum(rund(round(x, 9), d) for x in deler) - rund(round(total, 9), d)) > 1e-9:
        raise Avvis("avrundede ledd summerer ikke")


def _trekk(r, lag, forsok=600):
    """Trekk tall med lag(r) til de blir gode. lag kaster Avvis når de ikke er det."""
    siste = None
    for _ in range(forsok):
        try:
            return lag(r)
        except Avvis as e:
            siste = e
    raise Avvis(f"fant ingen gode tall: {siste}")


def _velg(r, svar, kandidater, fast=1, n=3, rel=0.025, abs_=0.0):
    """Velg n feller (tekst, felle, verdi) som ligger minst rel (og abs_) fra svaret og fra hverandre.
       De første `fast` kandidatene prøves først, resten i tilfeldig rekkefølge."""
    forst, rest = list(kandidater[:fast]), list(kandidater[fast:])
    r.shuffle(rest)
    valgt = []
    for k in forst + rest:
        v = k[2]
        if v != v or any(nær(v, w, rel) or abs(v - w) < abs_ for w in [svar] + [x[2] for x in valgt]):
            continue
        valgt.append(k)
        if len(valgt) == n:
            return [F(t, f, w) for t, f, w in valgt]
    raise Avvis("for få feller som skiller seg fra svaret")


def _prosentsvar():
    return tallsvar(skala=100, enhet="%", rel=0.002, abs=0.051)


def _kr(v="NOK", abs_=0.01):
    """Toleransen for beløp: 0,2 prosent, og abs_ når svaret er en liten differanse mellom to kurser."""
    return tallsvar(enhet=v + " per share", rel=0.002, abs=abs_)


# Kjente tall fra eksamen og øvinger, (E0, P0) for selskaper uten vekst. De brukes ikke her.
_KJENT = {(20, 200), (5, 40), (3, 30), (8, 100), (6, 60), (8, 80), (10, 100), (25, 250)}

# Planer med konstant vekst der kursen blir et pent tall: (E0, d, r_E, g, P0, ROE).
_PLANER = []
for _e in (4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20):
    for _d in (0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75):
        for _k in (0.08, 0.09, 0.10, 0.11, 0.12, 0.125):
            for _g in (0.03, 0.04, 0.045, 0.05, 0.06, 0.07, 0.075, 0.08):
                if _k - _g < 0.03 - 1e-9:
                    continue
                _P = _e * _d * (1 + _g) / (_k - _g)
                _roe = _g / (1 - _d)
                if (abs(_P * 2 - round(_P * 2)) < 1e-9 and 25 <= _P <= 260 and 0.055 <= _roe <= 0.26
                        and abs(_roe - _k) > 0.008 and (_e, _d, _k, _g) != (10, 0.60, 0.10, 0.06)):
                    _PLANER.append((_e, _d, _k, _g, round(_P, 6), _roe))


def _planer(i):
    """Hver form får sin sjettedel av planene, så to former aldri viser samme tallsett."""
    return _PLANER[i::6]


# ---------------------------------------------------------------------------
# aksje-krav · r_E fra kursen til et selskap uten vekst (våren 2023 Q3a, våren 2025 Q2a, høsten 2024)
# ---------------------------------------------------------------------------
_KRAV = [(_e, _k, _e / _k) for _e in (4, 6, 7, 9, 11, 12, 14, 15, 18, 21, 24)
         for _k in (0.08, 0.09, 0.105, 0.11, 0.115, 0.12, 0.125, 0.14)
         if abs(_e / _k - round(_e / _k)) < 1e-9 and 40 <= _e / _k <= 220 and (_e, round(_e / _k)) not in _KJENT]


def _plan(r):
    """En plan som bare vurderes: utbytteandel, vekst og teksten."""
    d, g = r.choice([0.40, 0.50, 0.60, 0.70]), r.choice([0.03, 0.04, 0.05, 0.06])
    return d, g, (f"<p>Management is looking at a plan that would cut the payout ratio to {_p(d)} and make earnings "
                  f"grow by {_p(g)} a year. Nothing is decided and the market does not expect it.</p>")


def _krav_kurs(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    e0, k, p = r.choice(_KRAV)
    d, g, plan = _plan(r)
    q = (f"<p>{X} is financed with equity only. It has just reported earnings of {_m(e0, v)} per share and paid all of "
         f"it out as a dividend, as it always does. Earnings do not grow. Right after the dividend the share costs "
         f"{_m(p, v)}.</p>{plan}<p>What is {gen(X)} equity cost of capital {rE} today?</p>")
    feller = [
        (_p2(e0 * (1 + g) / p), f"Earnings were first raised by the {_p(g)} growth of the plan. Today's price belongs to "
         "the firm without the plan, which does not grow.", e0 * (1 + g) / p),
        (_p2(e0 * (1 + g) * d / p + g), "Dividend yield plus growth with the plan's numbers. The market does not expect "
         "the plan, so its payout and growth are not in the price.", e0 * (1 + g) * d / p + g),
        (_p2(e0 * d / p), f"Counted only {_p(d)} of the earnings as dividend. That is the plan's payout ratio. Today "
         "everything is paid out.", e0 * d / p),
        (_p2(e0 / (p + e0)), "Added today's dividend to the price before dividing. The price is quoted after that "
         "dividend.", e0 / (p + e0)),
        (_p2(e0 / p + g), f"Added the {_p(g)} growth of the plan to the return. There is no growth in today's price.",
         e0 / p + g),
    ]
    kort = (f"<p><b>{_p2(k)}.</b> With full payout and no growth the share is a perpetuity: {P0} = {E0}/{rE}. So "
            f"{rE} = {_a(e0)}/{_a(p)} = {_p2(k)}. The plan is not in the price.</p>")
    full = (
        f"<p><b>What the price tells you.</b> {X} reinvests nothing, so earnings stay at {_m(e0, v)} per share. "
        f"Shareholders get the same dividend every year for ever. A stream like that is a perpetuity. Its price is the "
        f"yearly payment divided by the required return.</p>"
        f"<p><b>Step 1: set up the price.</b> {P0} = {E0}/{rE}, so {_a(p)} = {_a(e0)}/{rE}.</p>"
        f"<p><b>Step 2: solve.</b> {rE} = {_a(e0)}/{_a(p)} = <b>{_p2(k)}</b>.</p>"
        f"<p><b>Why the plan is left out.</b> The payout of {_p(d)} and the growth of {_p(g)} belong to a firm that does "
        f"not exist yet. You need them later, when you value the plan. If the plan has the same risk, you then discount "
        f"with the {rE} you just found.</p>"
        f"<p><b>Check:</b> {_a(e0)}/{_p(k)} = {_a(p)}, which is the price.</p>"
        f"<p><b>Remember:</b> no growth and full payout means that {rE} is earnings divided by price. The equity problems "
        f"in spring 2023 and spring 2025 both started with this question.</p>")
    return sporsmal(q, [R(_p2(k), k)] + _velg(r, k, feller), kort, full, tall=_prosentsvar())


def _krav_overskudd(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    k = r.choice([0.075, 0.08, 0.09, 0.11, 0.12, 0.125, 0.13])
    p = r.choice([48, 56, 64, 72, 84, 88, 96, 104, 120, 136, 144, 160])
    d, g, plan = _plan(r)
    svar = p * k
    q = (f"<p>{X} has equity only, pays out all its earnings and does not grow. The share costs {_m(p, v)} right after "
         f"the yearly dividend and shareholders require a return of {_p(k)}.</p>{plan}"
         f"<p>What are {gen(X)} earnings per share today?</p>")
    feller = [
        (_b(p * k * d, v), f"Price times {rE}, then multiplied by the plan's payout ratio. The market does not expect the "
         "plan, so all earnings are still paid out.", p * k * d),
        (_b(p * (k - g), v), f"Price times ({rE} − g) with the growth rate of the plan. The price is set for a firm that "
         "does not grow.", p * (k - g)),
        (_b(p * k / (1 + k), v), f"Price times {rE}, then discounted one year. The perpetuity formula has already "
         "discounted all the payments.", p * k / (1 + k)),
        (_b(p * k * (1 + g), v), f"Price times {rE}, then raised by the {_p(g)} growth of the plan. The firm does not "
         "grow today.", p * k * (1 + g)),
        (_b(p * k * (1 + k), v), f"Price times {rE}, then carried one year forward with {rE}. Earnings stand still, so "
         "they are the same every year.", p * k * (1 + k)),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> The share is a perpetuity: {P0} = {E0}/{rE}. So {E0} = {P0} × {rE} = "
            f"{_a(p)} × {_p(k)} = {_t(svar)}.</p>")
    full = (
        f"<p><b>The idea.</b> With full payout and no growth the dividend equals earnings per share, year after year. "
        f"The price is then a perpetuity: {P0} = {E0}/{rE}. Know two of the three numbers and you have the third.</p>"
        f"<p><b>Step 1: turn the formula around.</b> {E0} = {P0} × {rE}.</p>"
        f"<p><b>Step 2: insert.</b> {E0} = {_a(p)} × {_p(k)} = <b>{_b(svar, v)}</b> per share.</p>"
        f"<p><b>What it means.</b> If you pay {_m(p, v)} for the share and require {_p(k)}, you must receive "
        f"{_b(svar, v)} each year. The price stands still, so the whole return comes as dividend.</p>"
        f"<p><b>Check:</b> {_t(svar)}/{_p(k)} = {_a(p)}. The plan with {_p(g)} growth plays no role, because the market "
        f"does not expect it.</p>"
        f"<p><b>Remember:</b> without growth, one division ties price, earnings and {rE} together. The relation is not on "
        f"the formula sheet.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller), kort, full, tall=_kr(v))


def _krav_ganger(r):
    X = r.choice(SELSKAP)
    n = r.choice([7, 7.5, 8, 9, 12, 12.5, 14, 16])
    d, g, plan = _plan(r)
    svar = 1 / n
    nt = _t(n, 0 if n == int(n) else 1)
    q = (f"<p>The share of {X} trades at {nt} times the earnings per share the firm has just reported. The price is right "
         f"after the yearly dividend. {X} has equity only, pays out all its earnings and does not grow.</p>{plan}"
         f"<p>What return do {gen(X)} shareholders require?</p>")
    feller = [
        (_p2(n / 100), f"Read the multiple as a percentage. A price of {nt} times earnings means that you pay {nt} "
         "kroner for each krone of yearly earnings.", n / 100),
        (_p2(1 / (n + 1)), "Added the dividend just paid to the price before dividing. The price is quoted after that "
         "dividend.", 1 / (n + 1)),
        (_p2(1 / n + g), f"Added the {_p(g)} growth of the plan. The market does not expect the plan, so there is no "
         "growth in today's price.", 1 / n + g),
        (_p2((1 + g) / n), f"Raised earnings by the {_p(g)} growth of the plan first. Without the plan, earnings stand "
         "still.", (1 + g) / n),
    ]
    kort = (f"<p><b>{_p2(svar)}.</b> Without growth {P0} = {E0}/{rE}, so {P0}/{E0} = 1/{rE}. Turned around: "
            f"{rE} = 1/{nt} = {_p2(svar)}.</p>")
    full = (
        f"<p><b>The link between the multiple and the return.</b> A firm that pays out everything and stands still is a "
        f"perpetuity: {P0} = {E0}/{rE}. Divide both sides by {E0} and you get {P0}/{E0} = 1/{rE}. The price-earnings "
        f"ratio is one divided by the required return.</p>"
        f"<p><b>Step 1: turn it around.</b> {rE} = {E0}/{P0}, which is one divided by the multiple.</p>"
        f"<p><b>Step 2: insert.</b> {rE} = 1/{nt} = <b>{_p2(svar)}</b>.</p>"
        f"<p><b>Test it with a number.</b> Say earnings are NOK 10. The price is then NOK {_a(10 * n)}. You pay that once "
        f"and receive NOK 10 every year for ever, which is a return of {_p2(svar)}.</p>"
        f"<p><b>Limits.</b> The shortcut holds only without growth. When growth adds value to the price, one divided by "
        f"P/E falls below {rE}.</p>"
        f"<p><b>Remember:</b> no growth and full payout gives {rE} = earnings/price.</p>")
    return sporsmal(q, [R(_p2(svar), svar)] + _velg(r, svar, feller), kort, full, tall=_prosentsvar())


def _krav_fall(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    k0, ned = r.choice([(0.08, 0.20), (0.09, 0.10), (0.09, 0.25), (0.10, 0.20), (0.12, 0.20), (0.12, 0.25)])
    e0 = r.choice([6, 9, 12, 15, 18, 24])
    p, p2 = e0 / k0, e0 / k0 * (1 - ned)
    if not heltall(p) or not heltall(p2) or (e0, round(p)) in _KJENT:
        raise Avvis("kursene blir ikke pene")
    svar = e0 / p2
    q = (f"<p>{X} has equity only, pays out all its earnings of {_m(e0, v)} per share every year and does not grow. Today "
         f"the share price fell from {_m(p, v)} to {_m(p2, v)}. Expected earnings are unchanged. The only news is that "
         f"shareholders see the firm as riskier.</p><p>What return do they require after the fall?</p>")
    feller = [
        (_p2(k0 * (1 + ned)), f"Raised the old return by {_p(ned)}, the size of the price fall. The return is earnings over "
         "price, so work it out from the new price.", k0 * (1 + ned)),
        (_p2(k0), "This is the required return before the fall: the same earnings over the old price.", k0),
        (_p2(k0 * (1 - ned)), "Let the required return fall in step with the price. The two move in opposite directions: "
         "a higher required return is what pushes the price down.", k0 * (1 - ned)),
        (_p2(k0 + ned), f"Added the price fall of {_p(ned)} to the old return. A one-time loss is not a yearly return.",
         k0 + ned),
    ]
    kort = (f"<p><b>{_p2(svar)}.</b> The share is a perpetuity of {_m(e0, v)}. At the new price {rE} = "
            f"{_a(e0)}/{_a(p2)} = {_p2(svar)}, up from {_p(k0)}.</p>")
    full = (
        f"<p><b>What has changed.</b> The cash is the same: {_m(e0, v)} per share every year for ever. When the price of an "
        f"unchanged stream falls, buyers must be discounting it harder. The new price reveals the new required return.</p>"
        f"<p><b>Step 1: before.</b> {rE} = {_a(e0)}/{_a(p)} = {_p(k0)}.</p>"
        f"<p><b>Step 2: after.</b> {rE} = {_a(e0)}/{_a(p2)} = <b>{_p2(svar)}</b>.</p>"
        f"<p><b>Why the return rises by more than {_p(ned)}.</b> You divide by the price. The new price is {_p(1 - ned)} of "
        f"the old one, so the return becomes 1/{_t(1 - ned, 2)} = {_t(1 / (1 - ned), 4)} times the old one.</p>"
        f"<p><b>Check:</b> {_a(p2)} × {_p2(svar)} = {_a(e0)}, the yearly dividend. Old shareholders lost money today. New "
        f"buyers earn the higher return from now on.</p>"
        f"<p><b>Remember:</b> with unchanged dividends, price and required return always move in opposite directions.</p>")
    return sporsmal(q, [R(_p2(svar), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_prosentsvar())


@familie("aksje-krav", tema="aksje", antall=8, tittel="Required return from the price of a firm without growth",
         hjelp=hjelp3(
             "A firm that pays out everything does not grow. Its share is a perpetuity, so price and earnings together "
             "reveal the return shareholders require.",
             f"With full payout and no growth {P0} = {E0}/{rE}. That gives {rE} = {E0}/{P0} and {E0} = {P0} × {rE}. Not on "
             "the formula sheet.",
             "<p><b>Step 1: check that the firm stands still.</b> A payout ratio of 100% means that nothing is reinvested. "
             "Earnings and dividends then stay the same for ever.</p>"
             f"<p><b>Step 2: use the perpetuity.</b> The price is the yearly dividend divided by {rE}. With full payout the "
             "dividend equals earnings per share. Solve for the number you are asked for.</p>"
             "<p><b>Watch out:</b> data about a plan that is only being considered do not belong here. The market has "
             "priced the firm as it is today.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_krav_kurs, _krav_kurs, _krav_overskudd, _krav_fall, _krav_overskudd, _krav_ganger]))


# ---------------------------------------------------------------------------
# aksje-gordon · Gordons formel med riktig første utbytte
# ---------------------------------------------------------------------------
def _gordon_tall(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    k = r.choice([0.08, 0.085, 0.09, 0.10, 0.11, 0.115, 0.12])
    g = r.choice([0.02, 0.025, 0.03, 0.04, 0.05])
    d = r.choice([0.35, 0.40, 0.55, 0.60, 0.65, 0.70])
    if k - g < 0.045 - 1e-9:
        raise Avvis("for liten avstand mellom r_E og g")
    return X, v, k, g, d


def _gordon_ut(r, q, d1, k, g, v, feller, regn, ide):
    """Felles utregning og kontroll: D1/(r_E − g), og avkastningen neste år er r_E."""
    svar = d1 / (k - g)
    if svar > 320:
        raise Avvis("kursen blir urimelig høy")
    p1 = svar * (1 + g)
    _summerer([p1, d1], p1 + d1)
    n = f"{_p(k)} − {_p(g)}"
    kort = f"<p><b>{_b(svar, v)}.</b> {regn}. {P0} = {D1}/({rE} − g) = {_t(d1)}/({n}) = {_t(svar)}.</p>"
    full = (
        f"<p><b>The model.</b> A share is worth the dividends its owner will receive. When they grow at one constant rate "
        f"for ever, the sum becomes a single division: {P0} = {D1}/({rE} − g). The formula is on the formula sheet. The "
        f"work is to date the dividend.</p>"
        f"<p><b>Step 1: next year's dividend.</b> {ide} {regn}.</p>"
        f"<p><b>Step 2: divide.</b> {P0} = {_t(d1)}/({n}) = {_t(d1)}/{_p(k - g)} = <b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check with next year's return.</b> A year from now the price has grown by {_p(g)} to {_t(p1)}. You then "
        f"hold {_t(p1)} + {_t(d1)} = {_t(p1 + d1)}. Divided by {_t(svar)} this is {_t((p1 + d1) / svar, 3)}, so you earn "
        f"{_p(k)}. That is exactly what shareholders require.</p>"
        f"<p><b>Remember:</b> ask of every number whether it is from today or from next year. Numbers from today grow once "
        f"before they enter the formula. Numbers from next year do not. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller), kort, full, tall=_kr(v))


def _gordon_E0(r):
    X, v, k, g, d = _gordon_tall(r)
    e0 = r.choice([6, 7, 9, 11, 12, 14, 16, 18])
    d1 = e0 * (1 + g) * d
    q = (f"<p>{X} has just reported earnings of {_m(e0, v)} per share and paid out all of it, as it always has. From the "
         f"next dividend on, one year from now, it pays out {_p(d)} of its earnings and reinvests the rest. Earnings then "
         f"grow by {_p(g)} a year for ever. {AAR1} Shareholders require {_p(k)}.</p>"
         f"<p>What is the share price today, right after the dividend?</p>")
    feller = [
        (_b(e0 * d / (k - g), v), f"Used {_a(e0)} × {_p(d)} as next year's dividend. That is this year's earnings. The text "
         "says that earnings grow already in year 1.", e0 * d / (k - g)),
        (_b(e0 * (1 + g) / (k - g), v), f"Discounted earnings instead of dividends. Shareholders only receive the {_p(d)} "
         "that is paid out.", e0 * (1 + g) / (k - g)),
        (_b(e0 * (1 + g) * (1 - d) / (k - g), v), f"Used the {_p(1 - d)} that is held back. The dividend is the part that "
         "is paid out.", e0 * (1 + g) * (1 - d) / (k - g)),
        (_b(e0 + d1 / (k - g), v), "Added the dividend paid today to the value of the future ones. The price is after "
         "that dividend, so a buyer does not get it.", e0 + d1 / (k - g)),
        (_b(e0 / k, v), "This is the price without the change: full payout and no growth.", e0 / k),
    ]
    return _gordon_ut(r, q, d1, k, g, v, feller, f"{D1} = {_a(e0)} × {_f(g)} × {_p(d)} = {_t(d1)}",
                      f"Earnings are {_m(e0, v)} today. A buyer gets the first dividend a year from now. It is paid out of "
                      f"year 1 earnings, which have grown.")


def _gordon_D0(r):
    X, v, k, g, _d = _gordon_tall(r)
    d0 = r.choice([3, 4, 4.5, 5, 6, 7, 7.5, 8, 9])
    d1 = d0 * (1 + g)
    q = (f"<p>{X} has just paid a dividend of {_m(d0, v)} per share. Analysts expect the dividend to grow by {_p(g)} a year "
         f"for ever, starting with next year's payment. Shareholders require {_p(k)}.</p>"
         f"<p>What should one share cost right after today's dividend?</p>")
    feller = [
        (_b(d0 / (k - g), v), "Put the dividend just paid into the formula. A buyer does not get that one. The first "
         "dividend he gets is paid a year later and has grown.", d0 / (k - g)),
        (_b(d0 + d1 / (k - g), v), "Added today's dividend to the value of the future ones. That dividend is already paid "
         "to the seller.", d0 + d1 / (k - g)),
        (_b(d1 / k, v), f"Divided by {rE} alone. That is the value of a dividend that never grows.", d1 / k),
        (_b(d1 * (1 + g) / (k - g), v), "Let the dividend grow twice before dividing. Only one year passes from today to "
         "the next payment.", d1 * (1 + g) / (k - g)),
    ]
    return _gordon_ut(r, q, d1, k, g, v, feller, f"{D1} = {_a(d0)} × {_f(g)} = {_t(d1)}",
                      f"The {_m(d0, v)} is history. A buyer who comes after the payment gets the first dividend a year from "
                      f"now. That one has grown.")


def _gordon_D1(r):
    X, v, k, g, _d = _gordon_tall(r)
    d1 = r.choice([3.6, 4.2, 4.8, 5.4, 6.3, 7.2, 8.4, 9.6])
    q = (f"<p>{X} will pay a dividend of {_m(d1, v)} per share one year from now. After that the dividend grows by {_p(g)} a "
         f"year for ever. The equity cost of capital is {_p(k)}.</p><p>What is the share worth today?</p>")
    feller = [
        (_b(d1 * (1 + g) / (k - g), v), "Let the dividend grow once more before dividing. The number you were given is "
         "already next year's dividend.", d1 * (1 + g) / (k - g)),
        (_b(d1 / k, v), f"Divided by {rE} alone, as if the dividend stood still.", d1 / k),
        (_b(d1 / (k - g) / (1 + k), v), "Discounted the result one more year. The formula already gives the value today "
         "when the first payment is one year away.", d1 / (k - g) / (1 + k)),
        (_b(d1 / (1 + g) / (k - g), v), "Took one year of growth out of the dividend before dividing. The formula wants "
         "next year's dividend as it is.", d1 / (1 + g) / (k - g)),
    ]
    return _gordon_ut(r, q, d1, k, g, v, feller, f"{D1} = {_t(d1)}, as given",
                      f"The {_m(d1, v)} is paid one year from now, so it is already the dividend the formula asks for. "
                      f"Growth starts with the payment after it.")


def _gordon_E1(r):
    X, v, k, g, d = _gordon_tall(r)
    e1 = r.choice([7, 8, 9, 11, 12, 13, 15, 16])
    d1 = e1 * d
    q = (f"<p>Analysts expect {X} to earn {_m(e1, v)} per share next year. The firm pays out {_p(d)} of its earnings every "
         f"year. After next year, earnings grow by {_p(g)} a year for ever. The equity cost of capital is {_p(k)}.</p>"
         f"<p>What is the share price today, if the first dividend comes one year from now?</p>")
    feller = [
        (_b(e1 * (1 + g) * d / (k - g), v), "Let earnings grow once more before taking the payout. The number you were "
         "given is already next year's earnings.", e1 * (1 + g) * d / (k - g)),
        (_b(e1 / (k - g), v), f"Forgot the payout ratio. Only {_p(d)} of earnings reaches shareholders.", e1 / (k - g)),
        (_b(e1 * (1 - d) / (k - g), v), f"Used the {_p(1 - d)} that is reinvested instead of the part that is paid out.",
         e1 * (1 - d) / (k - g)),
        (_b(d1 / k, v), f"Divided by {rE} alone, as if the dividend stood still.", d1 / k),
    ]
    return _gordon_ut(r, q, d1, k, g, v, feller, f"{D1} = {_a(e1)} × {_p(d)} = {_t(d1)}",
                      f"The {_m(e1, v)} is next year's earnings, so no growth is added. Only the payout ratio stands between "
                      f"earnings and the dividend.")


@familie("aksje-gordon", tema="aksje", antall=9, tittel="Price with constant growth: the right first dividend",
         hjelp=hjelp3(
             "This is the constant growth model. The whole exercise is to find the dividend that is paid one year from now. "
             "You need the price right after today's dividend.",
             f"{P0} = {D1}/({rE} − g). If the dividend just paid is given: {D1} = {D0}(1 + g). If earnings just reported "
             f"are given: {D1} = {E0}(1 + g) × payout ratio.",
             "<p><b>Step 1: date the number you are given.</b> Has it just been paid or reported, or does it come a year "
             "from now? Only a number from today must grow one year.</p>"
             "<p><b>Step 2: find the dividend.</b> Earnings times the payout ratio is the dividend. What is held back does "
             "not reach the shareholder this year.</p>"
             f"<p><b>Step 3: divide.</b> Divide next year's dividend by {rE} minus g.</p>"
             "<p><b>Watch out:</b> the dividend just paid goes to the seller. It is not part of the price.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_gordon_E0, _gordon_E0, _gordon_D0, _gordon_D1, _gordon_E0, _gordon_E1]))


# ---------------------------------------------------------------------------
# aksje-vekst · Vekst og utbytte fra utbytteandel og ROE
# ---------------------------------------------------------------------------
_VEKST_TEMA = ("Growth is paid for with retained earnings. What the firm keeps, times the return it earns on it, is the "
               "growth in earnings.")


def _vekst_g(r):
    X = r.choice(SELSKAP)
    T = r.choice([3, 4, 5, 6])
    T2 = r.choice([3, 4, 5])
    faser = [(T, r.choice([0.10, 0.20, 0.25]), r.choice([0.16, 0.18, 0.20, 0.22])),
             (T2, r.choice([0.30, 0.35, 0.40, 0.45]), r.choice([0.12, 0.14, 0.15, 0.16])),
             (None, r.choice([0.60, 0.65, 0.70, 0.75]), r.choice([0.08, 0.09, 0.10]))]
    per = _perioder(faser)
    i = r.choice([0, 1, 2])
    s, e, d, roe = per[i]
    svar = roe * (1 - d)
    nabo = per[i - 1] if i else per[1]
    q = (f"<p>{X} plans the following payout ratios and returns on what it reinvests (ROE). It has no debt and issues no "
         f"shares.</p>{_plantabell(faser, 'ROE')}<p>By how many percent do earnings grow each year {_i(s, e)}?</p>")
    feller = [
        (_p2(roe * d), f"ROE times the payout ratio: {_p(roe)} × {_p(d)}. What is paid out cannot create growth. Use the part "
         "that is kept.", roe * d),
        (_p2(nabo[3] * (1 - d)), f"Used the ROE of another period, {_p(nabo[3])}. Payout and ROE must come from the same row.",
         nabo[3] * (1 - d)),
        (_p2(roe), "This is the ROE itself. Earnings grow that fast only if nothing is paid out.", roe),
        (_p2(roe * (1 - nabo[2])), f"Used the payout ratio of another period, {_p(nabo[2])}. Payout and ROE must come from "
         "the same row.", roe * (1 - nabo[2])),
    ]
    andre = ". ".join(f"{_stor(_ar(a, b))}: {_p(y)} × {_p(1 - x)} = {_p2(y * (1 - x))}"
                      for a, b, x, y in per if (a, b) != (s, e))
    kort = (f"<p><b>{_p2(svar)}.</b> Plowback is 100% − {_p(d)} = {_p(1 - d)}. g = ROE × b = {_p(roe)} × {_p(1 - d)} = "
            f"{_p2(svar)}.</p>")
    full = (
        f"<p><b>Where growth comes from.</b> {X} has no other source of money than its own earnings. If it keeps part of them "
        f"and invests at a return equal to ROE, earnings rise by that return on the part that was kept.</p>"
        f"<p><b>Step 1: find the right row.</b> The question is about {_ar(s, e)}. Payout is {_p(d)} and ROE is "
        f"{_p(roe)}.</p>"
        f"<p><b>Step 2: plowback.</b> b = 1 − {_p(d)} = {_p(1 - d)}.</p>"
        f"<p><b>Step 3: growth.</b> g = ROE × b = {_p(roe)} × {_p(1 - d)} = <b>{_p2(svar)}</b>.</p>"
        f"<p><b>Check with 100 kroner.</b> The firm reinvests NOK {_a(100 * (1 - d))} of every NOK 100 it earns. At "
        f"{_p(roe)} that gives NOK {_a(100 * (1 - d) * roe)} more in earnings, which is {_p2(svar)} of 100.</p>"
        f"<p><b>The other periods.</b> {andre}.</p>"
        f"<p><b>Remember:</b> g = ROE × plowback. Work it out again each time payout or ROE changes. It is not on the "
        f"formula sheet.</p>")
    return sporsmal(q, [R(_p2(svar), svar)] + _velg(r, svar, feller), kort, full, tall=_prosentsvar())


def _vekst_andel(r):
    X = r.choice(SELSKAP)
    roe = r.choice([0.12, 0.125, 0.14, 0.15, 0.16, 0.18, 0.20])
    g = r.choice([0.03, 0.04, 0.045, 0.05, 0.06, 0.07])
    b = g / roe
    if not 0.2 <= b <= 0.75 or abs(b - 0.5) < 0.03:
        raise Avvis("plowback utenfor det rimelige")
    svar = 1 - b
    q = (f"<p>{X} earns a return on equity (ROE) of {_p(roe)} on everything it reinvests. It uses no debt and issues no new "
         f"shares. The board wants earnings per share to grow by {_p(g)} a year.</p>"
         f"<p>What is the highest payout ratio that still gives this growth?</p>")
    feller = [
        (_p2(b), "This is the part the firm must keep, the plowback ratio. The question asks for the part it can pay out.", b),
        (_p2(1 - roe), "One minus ROE. ROE is a return on what is kept, not the part that is kept.", 1 - roe),
        (_p2(1 - g), "One minus the growth rate. That treats growth as the part that is kept, as if ROE were 100%.", 1 - g),
        (_p2(1 - roe - g), "Took both ROE and growth away from one. The two rates are not parts of earnings, so they cannot "
         "be added up like that.", 1 - roe - g),
    ]
    kort = (f"<p><b>{_p2(svar)}.</b> g = ROE × b, so b = {_p(g)}/{_p(roe)} = {_p2(b)}. The rest can be paid out: 1 − "
            f"{_p2(b)} = {_p2(svar)}.</p>")
    full = (
        f"<p><b>The idea.</b> Growth has to be paid for. With no debt and no new shares, the only money for new investment is "
        f"retained earnings. The higher the ROE, the less the firm must keep to reach a given growth rate.</p>"
        f"<p><b>Step 1: plowback.</b> g = ROE × b gives b = g/ROE = {_p(g)}/{_p(roe)} = {_p2(b)}.</p>"
        f"<p><b>Step 2: payout.</b> The payout ratio is 1 − b = <b>{_p2(svar)}</b>.</p>"
        f"<p><b>Check:</b> {_p(roe)} × {_p2(b)} = {_p(g)}, which is the growth the board asked for. If the firm paid out more, "
        f"it would grow more slowly.</p>"
        f"<p><b>What the number does not say.</b> It tells you what growth costs, not whether growth is worth it. That depends "
        f"on ROE compared with {rE}. If ROE is below {rE}, shareholders are better off with a higher payout and less "
        f"growth.</p>"
        f"<p><b>Remember:</b> payout = 1 − g/ROE. It is the same relation as g = ROE × (1 − payout), turned around.</p>")
    hj = hjelp3(
        "Growth is paid for with retained earnings. Here the growth is a goal and the payout ratio is what you solve for.",
        "g = ROE × b, so b = g/ROE. The payout ratio is 1 − b. Not on the formula sheet.",
        "<p><b>Step 1: find what must be kept.</b> Divide the growth rate the board wants by the return on what is "
        "reinvested. That is the plowback ratio.</p>"
        "<p><b>Step 2: the rest can be paid out.</b> The payout ratio is one minus the plowback ratio.</p>"
        "<p><b>Watch out:</b> do not stop at the plowback ratio. Read whether the question asks for the part that is kept or "
        "the part that is paid out. Test your answer by putting it back into the growth formula.</p>")
    return sporsmal(q, [R(_p2(svar), svar)] + _velg(r, svar, feller), kort, full, tall=_prosentsvar(), hjelp=hj)


def _vekst_utbytte(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    T = r.choice([3, 4, 5, 6])
    d1, roe1 = r.choice([0.0, 0.20, 0.30]), r.choice([0.14, 0.15, 0.16, 0.18, 0.20])
    d2, roe2 = r.choice([0.40, 0.60, 0.70]), r.choice([0.08, 0.10, 0.12])
    e0 = r.choice([4, 6, 7, 9, 12, 15])
    kk = r.choice([1, 2, 3])
    t = T + kk
    g1, g2 = roe1 * (1 - d1), roe2 * (1 - d2)
    ET = e0 * (1 + g1) ** T
    Et = ET * (1 + g2) ** kk
    svar = Et * d2
    ug1, ug2 = roe1 * d1, roe2 * d2
    q = (f"<p>{X} has just reported earnings of {_m(e0, v)} per share. It has no debt and issues no shares. From now on it "
         f"follows this plan:</p>{_planliste([(T, d1, roe1), (None, d2, roe2)], 'ROE on what is reinvested')}"
         f"<p>Growth in a year is ROE times the part of earnings that is reinvested in the same year. {AAR1}</p>"
         f"<p>What dividend per share does {X} pay in year {t}?</p>")
    feller = [
        (_b(Et, v), f"This is earnings per share in year {t}. Shareholders receive only the part that is paid out.", Et),
        (_b(e0 * (1 + g1) ** t * d2, v), f"Let earnings grow by {_p(g1)} all the way to year {t}. Payout and ROE change after "
         f"year {T}, so growth changes too.", e0 * (1 + g1) ** t * d2),
        (_b(e0 * (1 + ug1) ** T * (1 + ug2) ** kk * d2, v), "Found growth as ROE times the payout ratio. What is paid out does "
         "not create growth.", e0 * (1 + ug1) ** T * (1 + ug2) ** kk * d2),
        (_b(e0 * (1 + g1) ** (T - 1) * (1 + g2) ** kk * d2, v), "One year of growth is missing in the first period. Earnings "
         "grow already in year 1.", e0 * (1 + g1) ** (T - 1) * (1 + g2) ** kk * d2),
        (_b(Et * (1 - d2), v), "This is the part of earnings that is kept in the firm that year.", Et * (1 - d2)),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> Growth is {_p(roe1)} × {_p(1 - d1)} = {_p(g1)} to year {T} and {_p(roe2)} × "
            f"{_p(1 - d2)} = {_p(g2)} after. E<sub>{t}</sub> = {_a(e0)} × {_f(g1)}{_pot(T)} × {_f(g2)}{_pot(kk)} = {_t(Et)}. "
            f"Times {_p(d2)}: {_t(svar)}.</p>")
    full = (
        f"<p><b>Two rates, one switch.</b> Earnings grow with ROE times what is kept. Both numbers change after year {T}, so "
        f"you need two growth rates. The dividend comes last, with the payout ratio of the year you are asked about.</p>"
        f"<p><b>Step 1: growth.</b> Years 1 to {T}: {_p(roe1)} × (1 − {_p(d1)}) = {_p(g1)}. From year {T + 1}: {_p(roe2)} × "
        f"(1 − {_p(d2)}) = {_p(g2)}.</p>"
        f"<p><b>Step 2: earnings at the switch.</b> E<sub>{T}</sub> = {_a(e0)} × {_f(g1)}{_pot(T)} = {_t(ET)}.</p>"
        f"<p><b>Step 3: earnings in year {t}.</b> E<sub>{t}</sub> = {_t(ET)} × {_f(g2)}{_pot(kk)} = {_t(Et)}. Year {t} is "
        f"{_aar(kk)} into the second period.</p>"
        f"<p><b>Step 4: the dividend.</b> D<sub>{t}</sub> = {_t(Et)} × {_p(d2)} = <b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check the years:</b> {T} years with the first rate plus {kk} with the second makes {t}. That is the year in "
        f"the question.</p>"
        f"<p><b>Remember:</b> grow earnings first, year by year, with the right rate. Multiply by the payout ratio at the "
        f"end. {DESIMALER}</p>")
    hj = hjelp3(
        "Earnings grow by the return on what the firm keeps. You need the dividend in a year after both payout and ROE have "
        "changed.",
        "g = ROE × (1 − payout ratio) in the same year. E<sub>t</sub> = E<sub>t−1</sub>(1 + g). Dividend in year t = "
        "E<sub>t</sub> × payout ratio in year t.",
        "<p><b>Step 1: one growth rate per period.</b> ROE times what is kept, with payout and ROE from the same period.</p>"
        "<p><b>Step 2: bring earnings forward.</b> Start with today's earnings. Use the first rate for every year of the first "
        "period, then the second rate for the years after.</p>"
        "<p><b>Step 3: the dividend.</b> Multiply by the payout ratio that applies in the year you are asked about.</p>"
        "<p><b>Watch out:</b> count the years. The exponents must add up to the year in the question.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_kr(v, 0.005), hjelp=hj)


@familie("aksje-vekst", tema="aksje", antall=9, tittel="Growth and dividends from payout and ROE",
         hjelp=hjelp3(
             _VEKST_TEMA,
             "Plowback b = 1 − payout ratio. g = ROE × b. Neither is on the formula sheet.",
             "<p><b>Step 1: find the row.</b> Use payout and ROE from the years the question asks about.</p>"
             "<p><b>Step 2: turn payout into plowback.</b> What is not paid out is reinvested.</p>"
             "<p><b>Step 3: multiply.</b> ROE times plowback is the growth rate in the same year. If payout or ROE changes, "
             "the growth rate changes too.</p>"
             "<p><b>Watch out:</b> multiplying ROE by the payout ratio is the classic slip. A firm that pays out everything "
             "does not grow.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_vekst_g, _vekst_utbytte, _vekst_utbytte, _vekst_utbytte, _vekst_g, _vekst_utbytte, _vekst_andel]))


# ---------------------------------------------------------------------------
# aksje-roe · ROE i hver periode (våren 2023 Q3b, våren 2025 Q2b)
# ---------------------------------------------------------------------------
def _roe_plan(r):
    """Utbytteandel og vekst som skifter i ulike år, slik eksamen gjør."""
    a, b, c = r.choice([2, 3, 4]), r.choice([2, 3]), r.choice([3, 4, 5])
    d1, d2, d3 = r.choice([0.0, 0.10, 0.20]), r.choice([0.30, 0.35, 0.40, 0.45]), r.choice([0.55, 0.60, 0.65, 0.70])
    g1, g2, g3 = (r.choice([0.11, 0.12, 0.13, 0.14, 0.16]), r.choice([0.06, 0.07, 0.08, 0.09]),
                  r.choice([0.02, 0.025, 0.03, 0.04]))
    if r.random() < 0.5:      # utbytteandelen skifter først, som våren 2023
        return [(a, d1, g1), (b, d2, g1), (c, d2, g2), (None, d3, g3)]
    return [(a, d1, g1), (b, d1, g2), (c, d2, g2), (None, d3, g3)]


def _roe_tabell(per, roer, k):
    rader = "".join(
        f"<tr><td>{a} {'to ' + str(b) if b else 'and later'}</td><td class=\"n\">{_p(x)}</td><td class=\"n\">{_p(1 - x)}</td>"
        f"<td class=\"n\">{_p(y)}</td><td class=\"n\">{_p2(z)}</td><td>{'creates value' if z > k else 'destroys value'}</td>"
        f"</tr>" for (a, b, x, y), z in zip(per, roer))
    return ('<table class="data"><thead><tr><th>Years</th><th>Payout</th><th>Kept</th><th>Growth</th><th>ROE</th>'
            f"<th>Against {_p(k)}</th></tr></thead><tbody>{rader}</tbody></table>")


def _roe_aar(r):
    """Hvor mange av de første N årene skaper planen verdi? Alle ROE-ene må regnes ut."""
    X = r.choice(SELSKAP)
    faser = _roe_plan(r)
    per = _perioder(faser)
    k = r.choice([0.09, 0.10, 0.11, 0.12, 0.125])
    roer = [g / (1 - d) for _, _, d, g in per]
    if any(abs(x - k) < 0.006 or x > 0.30 for x in roer):
        raise Avvis("ROE for nær r_E eller urimelig høy")
    N = per[3][0] + r.choice([1, 2, 3])
    lengde = [e - s + 1 for s, e, *_ in per[:3]] + [N - per[3][0] + 1]
    svar = sum(n for n, z in zip(lengde, roer) if z > k)
    vekst = sum(n for n, (_, _, _, g) in zip(lengde, per) if g > k)
    if not 0 < svar < N or len({svar, vekst, N - svar, N}) < 4 or not vekst:
        raise Avvis("tellingene faller sammen")
    gode = [_ar(s, e if e else N) for (s, e, *_), z in zip(per, roer) if z > k]
    q = (f"<p>{X} has equity only and has paid out all its earnings until now. Shareholders require {_p(k)}. The board "
         f"considers this plan:</p>{_planliste(faser)}<p>Growth in a year is ROE times the part of earnings that is "
         f"reinvested in the same year. Earnings grow already in year 1.</p><p>In how many of the first {N} years does the "
         f"plan reinvest at a return above what shareholders require?</p>")
    feller = [
        (str(vekst), f"Compared the growth rate with {_p(k)}. It is the return on what is reinvested that must beat the "
         "required return.", vekst),
        (str(N - svar), f"These are the years where ROE is below {_p(k)}. The question asks for the opposite.", N - svar),
        (str(N), "Counted every year with growth. Growth alone does not mean that the return is high enough.", N),
    ]
    ledd = ", ".join(f"{_i(s, e)} {_p2(z)}" for (s, e, *_), z in zip(per, roer))
    kort = (f"<p><b>{svar} years.</b> ROE = growth/(1 − payout) is {ledd}. It is above {_p(k)} in {' plus '.join(gode)}: "
            f"{svar} of {N} years.</p>")
    full = (
        f"<p><b>What creates value.</b> A krone kept in the firm is worth more than a krone paid out only if the firm earns "
        f"more on it than shareholders require. So the test is ROE against {rE}, period by period. The growth rate alone says "
        f"nothing about it.</p>"
        f"<p><b>Step 1: split the plan where payout or growth changes.</b> That gives four periods.</p>"
        f"<p><b>Step 2: ROE = growth/(1 − payout).</b></p>{_roe_tabell(per, roer, k)}"
        f"<p><b>Step 3: count the years</b> up to year {N}. ROE is above {_p(k)} in {' plus '.join(gode)}. That is "
        f"<b>{svar} years</b>. The other {N - svar} destroy value.</p>"
        f"<p><b>Why growth misleads.</b> Growth is ROE times what is kept, so a firm that pays out a lot can have low growth "
        f"and still earn a high return on the little it keeps.</p>"
        f"<p><b>Remember:</b> compare ROE with {rE}, never growth with {rE}. In years where ROE is too low, shareholders would "
        f"rather have the money as dividends.</p>")
    hj = hjelp3(
        f"Reinvesting creates value in the years where ROE is above {rE}. You must find ROE in every period of the plan and "
        "count the years.",
        "ROE = g/(1 − payout ratio), with growth and payout from the same year. Not on the formula sheet.",
        "<p><b>Step 1: draw the timeline.</b> A new period starts every time payout or growth changes. The two lists change in "
        "different years.</p>"
        "<p><b>Step 2: ROE in each period.</b> Divide growth by the part of earnings that is kept.</p>"
        f"<p><b>Step 3: compare and count.</b> Mark the periods where ROE is above {rE} and add up their years.</p>"
        "<p><b>Watch out:</b> comparing the growth rate with the required return answers another question.</p>")
    return sporsmal(q, [R(f"{svar}", svar)] + _velg(r, svar, feller, 3, abs_=0.5), kort, full,
                    tall=tallsvar(enhet="years", rel=0.002), hjelp=hj)


def _roe(r, lavest):
    X = r.choice(SELSKAP)
    faser = _roe_plan(r)
    per = _perioder(faser)
    k = r.choice([0.09, 0.10, 0.11, 0.12])
    roer = [g / (1 - d) for _, _, d, g in per]
    if any(abs(x - k) < 0.004 or x > 0.30 for x in roer):
        raise Avvis("ROE for nær r_E eller urimelig høy")
    if lavest:
        i = min(range(4), key=lambda j: roer[j])
        if sorted(roer)[1] / roer[i] < 1.04:
            raise Avvis("to nesten like laveste ROE")
    else:
        i = r.choice([1, 2, 2, 3])
    s, e, d, g = per[i]
    svar = roer[i]
    sporre = ("<p>ROE is not the same in every period. What is the lowest ROE of the plan?</p>" if lavest else
              f"<p>What is the ROE of the plan {_i(s, e)}?</p>")
    q = (f"<p>{X} has equity only and has paid out all its earnings until now. Shareholders require {_p(k)}. The board "
         f"considers this plan:</p>{_planliste(faser)}<p>Growth in a year is ROE times the part of earnings that is "
         f"reinvested in the same year. Earnings grow already in year 1.</p>{sporre}")
    kand = [(_p2(g / d), f"Divided growth by the payout ratio: {_p(g)}/{_p(d)}. Growth comes from the part that is kept, not "
             "the part that is paid out.", g / d)] if d else []
    for j in (i - 1, i + 1):
        if 0 <= j < 4:
            _, _, dj, gj = per[j]
            if lavest:
                kand.append((_p2(roer[j]), f"This is the ROE {_i(per[j][0], per[j][1])}: {_p(gj)}/(1 − {_p(dj)}). Another "
                             "period earns less.", roer[j]))
                continue
            if abs(dj - d) > 1e-9:
                kand.append((_p2(g / (1 - dj)), f"Used the payout ratio of another period, {_p(dj)}. In {_ar(s, e)} a "
                             "different share of earnings is paid out.", g / (1 - dj)))
            if abs(gj - g) > 1e-9:
                kand.append((_p2(gj / (1 - d)), f"Used the growth rate of another period, {_p(gj)}. Growth and payout must "
                             "belong to the same years.", gj / (1 - d)))
    kand.append((_p2(g), "This is the growth rate itself. ROE equals growth only when nothing is paid out.", g))
    if lavest:
        kand.append((_p2(sum(roer) / 4), "This is the average of the four periods. The question asks for the lowest one.",
                     sum(roer) / 4))
    kort = (f"<p><b>{_p2(svar)}.</b> {_stor(_i(s, e))} payout is {_p(d)}, so {_p(1 - d)} is kept. ROE = {_p(g)}/{_p(1 - d)} = "
            f"{_p2(svar)}, which is {'above' if svar > k else 'below'} the required {_p(k)}.</p>")
    full = (
        f"<p><b>The relation.</b> Earnings grow by ROE times the part that is reinvested. Turn it around and ROE is growth "
        f"divided by that part. Payout and growth change in different years, so the plan has four periods, each with its own "
        f"ROE.</p>"
        f"<p><b>Step 1: one row per period.</b></p>{_roe_tabell(per, roer, k)}"
        f"<p><b>Step 2: read off the answer.</b> {_stor(_i(s, e))}: ROE = {_p(g)}/(1 − {_p(d)}) = <b>{_p2(svar)}</b>.</p>"
        f"<p><b>What it means.</b> Reinvesting creates value only while ROE is above {rE}. "
        + ("Here the plan earns more than shareholders require, so keeping money in the firm is worth it in these years."
           if svar > k else
           "Here the plan earns less than shareholders could get elsewhere at the same risk. They would rather have the money "
           "as dividends in these years.")
        + f"</p><p><b>Check:</b> {_p2(svar)} × {_p(1 - d)} = {_p(g)}, the growth in the plan.</p>"
        f"<p><b>Remember:</b> ROE = growth/(1 − payout). Work it out again every time one of the two changes.</p>")
    return sporsmal(q, [R(_p2(svar), svar)] + _velg(r, svar, kand), kort, full, tall=_prosentsvar())


def _roe_periode(r):
    return _roe(r, False)


def _roe_lavest(r):
    return _roe(r, True)


@familie("aksje-roe", tema="aksje", antall=9, tittel="ROE in each period from growth and payout",
         hjelp=hjelp3(
             f"The plan gives growth and payout. You must find the return on equity behind them in one period. Then you can "
             f"compare it with {rE}.",
             "g = ROE × (1 − payout ratio), so ROE = g/(1 − payout ratio). Use growth and payout from the same year. Not on the "
             "formula sheet.",
             "<p><b>Step 1: draw the timeline.</b> Mark every year where payout changes and every year where growth changes. A "
             "new period starts each time one of them does.</p>"
             "<p><b>Step 2: read off the pair.</b> For the period you need, write down its payout ratio and its growth "
             "rate.</p>"
             "<p><b>Step 3: divide.</b> Growth divided by the part of earnings that is kept.</p>"
             "<p><b>Watch out:</b> the two lists change in different years. Combining growth from one period with payout from "
             "another is the most common slip.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_roe_periode, _roe_lavest, _roe_periode, _roe_periode, _roe_periode, _roe_aar, _roe_periode]))


# ---------------------------------------------------------------------------
# aksje-pvgo · Nåverdien av vekstmulighetene (våren 2023 Q3d, våren 2025 Q2d, høsten 2025 og 2026)
# ---------------------------------------------------------------------------
_PVGO_SPM = ("Measure it against the same firm if it paid out all its earnings and never grew.")


def _pvgo_hva(pvgo):
    return (f"PVGO is positive because the firm earns more on what it keeps than shareholders require. Growth adds value."
            if pvgo > 0 else
            f"PVGO is negative because the firm earns less on what it keeps than shareholders require. It grows, but "
            f"shareholders would be better off with the money.")


def _pvgo_kurs(r):
    X = r.choice(SELSKAP)
    e0, d, k, g, p, roe = r.choice(_planer(0))
    v0 = e0 / k
    svar = p - v0
    if abs(svar) < 5:
        raise Avvis("PVGO for liten")
    _summerer([v0, svar], p)
    q = (f"<p>The share of {X} costs {_m(p)} right after today's dividend. The firm has just reported earnings of {_m(e0)} per "
         f"share and pays out {_p(d)} of its earnings every year. Earnings are expected to grow by {_p(g)} a year for ever. "
         f"Shareholders require {_p(k)}.</p><p>How much of the share price is the present value of growth opportunities (PVGO)? "
         f"{_PVGO_SPM}</p>")
    feller = [
        (_b(p - e0 * (1 + g) / k), "Used next year's earnings for the firm without growth. If the firm never grows, earnings "
         "stay at today's level.", p - e0 * (1 + g) / k),
        (_b(p - e0 * d / k), "Used today's dividend for the firm without growth. A firm that does not grow has nothing to "
         "reinvest in, so it pays out all its earnings.", p - e0 * d / k),
        (_b(v0), "This is the value of the firm without growth. PVGO is what comes on top of it.", v0),
        (_b(v0 - p), "Subtracted the price from the value without growth. PVGO is the price minus that value.", v0 - p),
    ]
    kort = (f"<p><b>{_b(svar)}.</b> Without growth the share is worth {E0}/{rE} = {_a(e0)}/{_p(k)} = {_t(v0)}. PVGO = {_a(p)} − "
            f"{_t(v0)} = {_t(svar)}.</p>")
    full = (
        f"<p><b>Two parts of a price.</b> A share price is the value of the firm as it stands today plus the value of what it "
        f"gains by reinvesting. The first part assumes that all earnings are paid out and never grow. The second part is "
        f"PVGO.</p>"
        f"<p><b>Step 1: value without growth.</b> A perpetuity of today's earnings: {E0}/{rE} = {_a(e0)}/{_p(k)} = "
        f"{_t(v0)}.</p>"
        f"<p><b>Step 2: subtract.</b> PVGO = {P0} − {E0}/{rE} = {_a(p)} − {_t(v0)} = <b>{_b(svar)}</b>.</p>"
        f"<p><b>Check the sign.</b> The firm keeps {_p(1 - d)} and grows by {_p(g)}, so ROE = {_p(g)}/{_p(1 - d)} = {_p2(roe)}. "
        f"Shareholders require {_p(k)}. {_pvgo_hva(svar)}</p>"
        f"<p><b>Why today's earnings.</b> Next year's earnings already contain one year of growth. A firm that never grows does "
        f"not have that year, so use {E0}. Older solutions divided {E1} by {rE}. The course now uses {E0}.</p>"
        f"<p><b>Remember:</b> PVGO = {P0} − {E0}/{rE}. It is not on the formula sheet.</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 2, abs_=0.6), kort, full, tall=_kr(abs_=0.05))


def _pvgo_ut(r, q, e0, k, d, g, feller, ledd, roe):
    """Felles for planene: kursen med planen minus verdien uten vekst."""
    d1 = e0 * (1 + g) * d
    p, v0 = d1 / (k - g), e0 / k
    svar = p - v0
    if abs(svar) < 0.06 * v0 or abs(svar) < 4 or p > 300:
        raise Avvis("PVGO for liten eller kursen for høy")
    _summerer([v0, svar], p)
    kort = (f"<p><b>{_b(svar)}.</b> {ledd}With the plan {P0} = {_a(e0)} × {_f(g)} × {_p(d)}/({_p(k)} − {_p(g)}) = {_t(p)}. Without "
            f"growth {_a(e0)}/{_p(k)} = {_t(v0)}. The difference is PVGO.</p>")
    full = (
        f"<p><b>What you compare.</b> PVGO is the price of the firm with the plan minus the price if it paid out everything and "
        f"never grew. The earnings today are the same in both cases.</p>"
        + (f"<p><b>First, growth.</b> {ledd}</p>" if ledd else "")
        + f"<p><b>Step 1: the price with the plan.</b> {D1} = {_a(e0)} × {_f(g)} × {_p(d)} = {_t(d1)}. {P0} = {_t(d1)}/({_p(k)} − "
        f"{_p(g)}) = {_t(p)}.</p>"
        f"<p><b>Step 2: the value without growth.</b> {E0}/{rE} = {_a(e0)}/{_p(k)} = {_t(v0)}.</p>"
        f"<p><b>Step 3: subtract.</b> PVGO = {_t(p)} − {_t(v0)} = <b>{_b(svar)}</b>.</p>"
        f"<p><b>Check the sign.</b> ROE is {_p2(roe)} and shareholders require {_p(k)}. {_pvgo_hva(svar)}</p>"
        f"<p><b>Remember:</b> PVGO = {P0} − {E0}/{rE}, with today's earnings in the last term. Growth alone does not make PVGO "
        f"positive. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 2, abs_=0.6), kort, full, tall=_kr(abs_=0.05))


def _pvgo_feller(e0, k, d, g):
    p, v0 = e0 * (1 + g) * d / (k - g), e0 / k
    return [
        (_b(p - e0 * (1 + g) / k), "Used next year's earnings for the firm without growth. If the firm never grows, earnings "
         "stay at today's level.", p - e0 * (1 + g) / k),
        (_b(e0 * d / (k - g) - v0), "Found the price with the plan from today's earnings. The text says that earnings grow "
         "already in year 1.", e0 * d / (k - g) - v0),
        (_b(p), "This is the share price with the plan. PVGO is only the part that comes from growth.", p),
        (_b(v0 - p), "Subtracted the price from the value without growth. PVGO is the price minus that value.", v0 - p),
    ]


def _pvgo_plan(r):
    X = r.choice(SELSKAP)
    e0 = r.choice([4, 6, 7, 9, 12, 14, 15, 18])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12, 0.125])
    d = r.choice([0.40, 0.50, 0.55, 0.60, 0.65, 0.70])
    g = r.choice([0.02, 0.025, 0.03, 0.04, 0.05, 0.06])
    roe = g / (1 - d)
    if k - g < 0.035 or abs(roe - k) < 0.02 or roe > 0.25:
        raise Avvis("tallene gir en urimelig plan")
    q = (f"<p>{X} has just reported earnings of {_m(e0)} per share and has paid out all of it until now. It now lowers the payout "
         f"ratio to {_p(d)} for good and expects earnings to grow by {_p(g)} a year for ever. {AAR1} Shareholders require "
         f"{_p(k)}.</p><p>What is the present value of growth opportunities (PVGO) per share under the plan? {_PVGO_SPM}</p>")
    return _pvgo_ut(r, q, e0, k, d, g, _pvgo_feller(e0, k, d, g), "", roe)


def _pvgo_roe(r):
    X = r.choice(SELSKAP)
    e0 = r.choice([4, 6, 7, 9, 12, 14, 15, 18])
    k = r.choice([0.09, 0.10, 0.11, 0.12, 0.125])
    d = r.choice([0.40, 0.55, 0.60, 0.65, 0.70])
    roe = r.choice([0.06, 0.07, 0.08, 0.14, 0.15, 0.16, 0.18])
    g = roe * (1 - d)
    if k - g < 0.035 or abs(roe - k) < 0.02:
        raise Avvis("tallene gir en urimelig plan")
    q = (f"<p>{X} has just reported earnings of {_m(e0)} per share and has paid out all of it until now. From now on it pays out "
         f"{_p(d)} of its earnings every year and earns a return (ROE) of {_p(roe)} on the rest, for ever. {AAR1} Shareholders "
         f"require {_p(k)}.</p><p>What is the present value of growth opportunities (PVGO) per share? {_PVGO_SPM}</p>")
    ug = roe * d
    feller = _pvgo_feller(e0, k, d, g)
    if k - ug > 0.02:
        x = e0 * (1 + ug) * d / (k - ug) - e0 / k
        feller.insert(1, (_b(x), "Found growth as ROE times the payout ratio. What is paid out does not create growth.", x))
    return _pvgo_ut(r, q, e0, k, d, g, feller, f"g = {_p(roe)} × (1 − {_p(d)}) = {_p(g)}. ", roe)


def _pvgo_andel(r):
    X = r.choice(SELSKAP)
    e0, d, k, g, p, roe = r.choice(_planer(1))
    v0 = e0 / k
    svar = 1 - v0 / p
    if svar < 0.12:
        raise Avvis("andelen er for liten")
    q = (f"<p>The share of {X} costs {_m(p)} right after today's dividend. The firm has just reported earnings of {_m(e0)} per "
         f"share. Shareholders require {_p(k)}. Earnings are expected to grow by {_p(g)} a year for ever.</p>"
         f"<p>What percentage of the share price comes from growth opportunities (PVGO)? {_PVGO_SPM}</p>")
    feller = [
        (_p2(v0 / p), "This is the part of the price that the firm would have without growth.", v0 / p),
        (_p2(1 - v0 * (1 + g) / p), "Used next year's earnings for the firm without growth. If it never grows, earnings stay at "
         "today's level.", 1 - v0 * (1 + g) / p),
        (_p2(p / v0 - 1), "Divided PVGO by the value without growth. The question asks for its part of the share price.",
         p / v0 - 1),
        (_p2(g / k), "Divided growth by the required return. That ratio says nothing about the price.", g / k),
    ]
    kort = (f"<p><b>{_p2(svar)}.</b> Without growth the share is worth {_a(e0)}/{_p(k)} = {_t(v0)}. PVGO = {_a(p)} − {_t(v0)} = "
            f"{_t(p - v0)}. Divided by {_a(p)} that is {_p2(svar)}.</p>")
    full = (
        f"<p><b>The question behind the question.</b> Part of the price pays for the earnings the firm already has. The rest pays "
        f"for the value it creates by reinvesting. You are asked how big the second part is.</p>"
        f"<p><b>Step 1: value without growth.</b> {E0}/{rE} = {_a(e0)}/{_p(k)} = {_t(v0)}.</p>"
        f"<p><b>Step 2: PVGO.</b> {_a(p)} − {_t(v0)} = {_t(p - v0)}.</p>"
        f"<p><b>Step 3: the share.</b> {_t(p - v0)}/{_a(p)} = <b>{_p2(svar)}</b>.</p>"
        f"<p><b>What it tells you.</b> {_p2(svar)} of what you pay is a bet on future investments. If the market learns that the "
        f"firm will earn less on what it reinvests, this is the part of the price that shrinks. The other {_p2(v0 / p)} "
        f"rests on earnings the firm has today.</p>"
        f"<p><b>Check:</b> the two parts add up to 100%. The growth rate itself is not needed when you know the price, because "
        f"the price already contains it.</p>"
        f"<p><b>Remember:</b> PVGO/{P0} = 1 − ({E0}/{rE})/{P0}.</p>")
    hj = hjelp3(
        "PVGO is the part of the price that comes from reinvesting. You need it as a share of the price.",
        f"PVGO = {P0} − {E0}/{rE}. The share is PVGO/{P0}. Not on the formula sheet.",
        "<p><b>Step 1: value without growth.</b> Treat today's earnings as a perpetuity: everything is paid out and nothing "
        "grows.</p><p><b>Step 2: subtract.</b> What is left of the price is PVGO.</p>"
        "<p><b>Step 3: divide by the price.</b> The question is how large a part of the price comes from growth.</p>"
        "<p><b>Watch out:</b> use today's earnings, not next year's. A growth rate in the text is not needed when the price is "
        "given.</p>")
    return sporsmal(q, [R(_p2(svar), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_prosentsvar(), hjelp=hj)


@familie("aksje-pvgo", tema="aksje", antall=9, tittel="Present value of growth opportunities (PVGO)",
         hjelp=hjelp3(
             "PVGO is the part of the price that comes from reinvesting. You need the price with growth and the value of the same "
             "firm without growth.",
             f"PVGO = {P0} − {E0}/{rE}. If the price is not given: {P0} = {D1}/({rE} − g) with {D1} = {E0}(1 + g) × payout ratio. "
             "PVGO itself is not on the formula sheet.",
             "<p><b>Step 1: the price with growth.</b> Read it from the text or work it out with Gordon's formula. If ROE is given, "
             "growth is ROE times the part that is kept.</p>"
             "<p><b>Step 2: the value without growth.</b> A perpetuity of today's earnings, with everything paid out.</p>"
             "<p><b>Step 3: subtract.</b> The price minus the value without growth.</p>"
             f"<p><b>Watch out:</b> the answer can be negative. That happens when ROE is below {rE}: the firm grows, but each "
             "krone it keeps is worth less than a krone paid out.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_pvgo_kurs, _pvgo_plan, _pvgo_kurs, _pvgo_kurs, _pvgo_roe, _pvgo_andel]))


# ---------------------------------------------------------------------------
# aksje-implisitt · Vekst, ROE eller avkastningskrav som ligger i kursen (høsten 2026 P4a)
# ---------------------------------------------------------------------------
def _impl_tekst(X, e0, d, p, k=None):
    return (f"<p>The share of {X} costs {_m(p)} right after today's dividend. The firm has just reported earnings of {_m(e0)} per "
            f"share and paid out {_p(d)} of it, as it does every year." + (f" Shareholders require {_p(k)}." if k else "")
            + "</p>")


def _impl_g(r):
    X = r.choice(SELSKAP)
    e0, d, k, g, p, roe = r.choice(_planer(2))
    d0 = e0 * d
    q = (_impl_tekst(X, e0, d, p, k) + "<p>The market expects the dividend to grow at a constant rate for ever, starting with next "
         "year's payment. Which growth rate does the share price imply?</p>")
    feller = [
        (_p2(k - d0 / p), "Used the dividend just paid as next year's dividend. The first dividend in the formula has already "
         "grown one year.", k - d0 / p),
        (_p2((p * k - e0) / (p + e0)), "Used earnings as the dividend. Only part of earnings is paid out.",
         (p * k - e0) / (p + e0)),
        (_p2(d0 / p), "This is the dividend yield: the dividend over the price. Growth is the other part of the return.", d0 / p),
        (_p2(k - e0 / p), f"Subtracted earnings over price from {rE}. Shareholders receive dividends, not earnings.", k - e0 / p),
    ]
    kort = (f"<p><b>{_p2(g)}.</b> {D0} = {_a(e0)} × {_p(d)} = {_t(d0)}. From {P0} = {D0}(1 + g)/({rE} − g): g = ({P0}{rE} − {D0})/"
            f"({P0} + {D0}) = ({_t(p * k)} − {_t(d0)})/({_a(p)} + {_t(d0)}) = {_p2(g)}.</p>")
    full = (
        f"<p><b>Reading the price backwards.</b> Usually you know the growth rate and look for the price. Here the price is known, "
        f"so Gordon's formula has one unknown left: g. It appears twice, in next year's dividend and in the "
        f"denominator.</p>"
        f"<p><b>Step 1: today's dividend.</b> {D0} = {_a(e0)} × {_p(d)} = {_t(d0)}.</p>"
        f"<p><b>Step 2: set up the equation.</b> {_a(p)} = {_t(d0)} × (1 + g)/({_p(k)} − g).</p>"
        f"<p><b>Step 3: solve for g.</b> Multiply up: {_a(p)} × {_p(k)} − {_a(p)}g = {_t(d0)} + {_t(d0)}g. Collect g: g = "
        f"({_t(p * k)} − {_t(d0)})/({_a(p)} + {_t(d0)}) = <b>{_p2(g)}</b>.</p>"
        f"<p><b>Check:</b> {_t(d0)} × {_f(g)}/({_p(k)} − {_p(g)}) = {_t(d0 * (1 + g))}/{_p(k - g)} = {_a(p)}, the price in the "
        f"market.</p>"
        f"<p><b>What the number means.</b> It is not a forecast of yours. It is the growth that buyers must believe in to pay "
        f"{_m(p)}. If you expect less, the share is too expensive for you.</p>"
        f"<p><b>Remember:</b> g = ({P0}{rE} − {D0})/({P0} + {D0}) when the dividend just paid is given.</p>")
    return sporsmal(q, [R(_p2(g), g)] + _velg(r, g, feller, 1), kort, full, tall=_prosentsvar())


def _impl_roe(r):
    X = r.choice(SELSKAP)
    e0, d, k, g, p, roe = r.choice(_planer(3))
    d0 = e0 * d
    q = (_impl_tekst(X, e0, d, p, k) + "<p>The market expects earnings and dividends to grow at a constant rate for ever, starting "
         "next year. The growth is paid for with retained earnings only. Which return on equity (ROE) does the share price "
         "imply?</p>")
    feller = [
        (_p2(g), "This is the growth rate in the price. You still have to divide by the part of earnings that is kept.", g),
        (_p2(g / d), f"Divided growth by the payout ratio of {_p(d)}. Growth comes from the part that is kept.", g / d),
        (_p2((k - d0 / p) / (1 - d)), "Used the dividend just paid as next year's dividend when you solved for growth.",
         (k - d0 / p) / (1 - d)),
        (_p2(e0 / p), "This is earnings over price. It equals the return shareholders get only if the firm does not grow.", e0 / p),
        (_p2(k / (1 - d)), f"Divided {rE} by the part that is kept. It is growth that must be divided.", k / (1 - d)),
    ]
    kort = (f"<p><b>{_p2(roe)}.</b> {D0} = {_t(d0)}. Growth in the price: g = ({_t(p * k)} − {_t(d0)})/({_a(p)} + {_t(d0)}) = "
            f"{_p2(g)}. The firm keeps {_p(1 - d)}, so ROE = {_p2(g)}/{_p(1 - d)} = {_p2(roe)}.</p>")
    full = (
        f"<p><b>Two steps back from the price.</b> The price tells you the growth rate. Growth and the part of earnings that is "
        f"kept tell you the return on equity.</p>"
        f"<p><b>Step 1: growth.</b> {D0} = {_a(e0)} × {_p(d)} = {_t(d0)}. Solve {_a(p)} = {_t(d0)} × (1 + g)/({_p(k)} − g) for g: "
        f"g = ({_a(p)} × {_p(k)} − {_t(d0)})/({_a(p)} + {_t(d0)}) = {_t(p * k - d0)}/{_t(p + d0)} = {_p2(g)}.</p>"
        f"<p><b>Step 2: ROE.</b> g = ROE × b with b = 1 − {_p(d)} = {_p(1 - d)}. So ROE = {_p2(g)}/{_p(1 - d)} = "
        f"<b>{_p2(roe)}</b>.</p>"
        f"<p><b>Check:</b> {_p2(roe)} × {_p(1 - d)} = {_p2(g)}. With this growth the formula gives {_t(d0 * (1 + g))}/"
        f"({_p(k)} − {_p(g)}) = {_a(p)}, the price in the market.</p>"
        f"<p><b>What it means.</b> Buyers believe that the firm earns {_p2(roe)} on what it reinvests. Shareholders require "
        f"{_p(k)}. "
        + ("So the market expects reinvestment to create value and PVGO is positive."
           if roe > k else "So the market expects reinvestment to destroy value and PVGO is negative.")
        + "</p><p><b>Remember:</b> the price gives g. Then g gives ROE. Neither step is on the formula sheet.</p>")
    hj = hjelp3(
        "The price contains the market's view of the firm. You need the return on what it reinvests. Growth is the step in "
        "between.",
        f"g = ({P0}{rE} − {D0})/({P0} + {D0}) from Gordon's formula with {D1} = {D0}(1 + g). Then ROE = g/(1 − payout ratio).",
        "<p><b>Step 1: today's dividend.</b> Earnings just reported times the payout ratio.</p>"
        "<p><b>Step 2: growth.</b> Put the price into Gordon's formula. The unknown g stands both in next year's dividend and in "
        "the denominator, so multiply up and collect it on one side.</p>"
        "<p><b>Step 3: ROE.</b> Divide growth by the part of earnings that is kept.</p>"
        "<p><b>Watch out:</b> do not stop at the growth rate. Test your answer: the growth you found must give back the "
        "price.</p>")
    return sporsmal(q, [R(_p2(roe), roe)] + _velg(r, roe, feller, 1), kort, full, tall=_prosentsvar(), hjelp=hj)


def _impl_krav_ut(r, q, e0, d, k, g, p, feller, forst, roe=None):
    d0, d1 = e0 * d, e0 * (1 + g) * d
    kort = (f"<p><b>{_p2(k)}.</b> {forst}{D1} = {_a(e0)} × {_p(d)} × {_f(g)} = {_t(d1)}. {rE} = {D1}/{P0} + g = {_t(d1)}/{_a(p)} + "
            f"{_p(g)} = {_p2(k)}.</p>")
    full = (
        f"<p><b>Two sources of return.</b> A shareholder earns the dividend and the rise in the price. With constant growth the "
        f"price rises by g every year. So the return is next year's dividend over the price, plus g. That is Gordon's formula "
        f"turned around.</p>"
        + (f"<p><b>First, growth.</b> {forst}</p>" if forst else "")
        + f"<p><b>Step 1: next year's dividend.</b> {D1} = {_a(e0)} × {_p(d)} × {_f(g)} = {_t(d1)}.</p>"
        f"<p><b>Step 2: dividend yield.</b> {_t(d1)}/{_a(p)} = {_p2(d1 / p)}.</p>"
        f"<p><b>Step 3: add growth.</b> {rE} = {_p2(d1 / p)} + {_p(g)} = <b>{_p2(k)}</b>.</p>"
        f"<p><b>Check:</b> {_t(d1)}/({_p2(k)} − {_p(g)}) = {_a(p)}, which is the price.</p>"
        f"<p><b>Not earnings over price.</b> {_a(e0)}/{_a(p)} = {_p2(e0 / p)} is {rE} only for a firm that pays out everything and "
        f"does not grow. This firm grows.</p>"
        f"<p><b>Remember:</b> {rE} = {D1}/{P0} + g. The dividend in the formula is next year's, so today's dividend must grow one "
        f"year first.</p>")
    hj = hjelp3(
        "The share is correctly priced and the firm grows at a constant rate. You need the return that shareholders require at "
        "this price.",
        f"{P0} = {D1}/({rE} − g) turned around: {rE} = {D1}/{P0} + g. If ROE is given: g = ROE × (1 − payout ratio).",
        "<p><b>Step 1: growth.</b> Read it from the text. If ROE is given instead, multiply it by the part of earnings that is "
        "kept.</p>"
        "<p><b>Step 2: next year's dividend.</b> Today's earnings times the payout ratio, grown one year.</p>"
        "<p><b>Step 3: add the two parts of the return.</b> The dividend yield is next year's dividend over the price. Growth is "
        "the yearly rise in the price.</p>"
        "<p><b>Watch out:</b> earnings over price is the required return only for a firm without growth.</p>")
    return sporsmal(q, [R(_p2(k), k)] + _velg(r, k, feller, 1), kort, full, tall=_prosentsvar(), hjelp=hj)


def _impl_krav_feller(e0, d, k, g, p):
    d1 = e0 * d * (1 + g)
    return [
        (_p2(e0 / p), "Earnings over price. That is the required return only when the firm pays out everything and does not grow.",
         e0 / p),
        (_p2(e0 * (1 + g) / p + g), "Used all of next year's earnings as the dividend. Only part of them is paid out.",
         e0 * (1 + g) / p + g),
        (_p2(d1 / p), "This is the dividend yield alone. The price also rises every year. That is part of the return.", d1 / p),
        (_p2(e0 * d / p + g), "Used the dividend just paid. The formula needs next year's dividend.", e0 * d / p + g),
        (_p2(e0 / p + g), "Added growth to earnings over price. The first part of the return is the dividend over the price.",
         e0 / p + g),
    ]


def _impl_krav(r):
    X = r.choice(SELSKAP)
    e0, d, k, g, p, roe = r.choice(_planer(4))
    q = (_impl_tekst(X, e0, d, p) + f"<p>Earnings and dividends are expected to grow by {_p(g)} a year for ever, starting next year. "
         f"What return do shareholders require at this price?</p>")
    return _impl_krav_ut(r, q, e0, d, k, g, p, _impl_krav_feller(e0, d, k, g, p), "")


def _impl_kravroe(r):
    X = r.choice(SELSKAP)
    e0, d, k, g, p, roe = r.choice(_planer(5))
    if abs(roe * 1000 - round(roe * 1000)) > 1e-9:
        raise Avvis("ROE blir ikke pen")
    q = (_impl_tekst(X, e0, d, p) + f"<p>What it keeps, it reinvests at a return on equity (ROE) of {_p(roe)}. This goes on for ever. "
         f"Earnings and dividends grow for the first time next year. What return do shareholders require at this price?</p>")
    feller = _impl_krav_feller(e0, d, k, g, p)
    x = e0 * d * (1 + roe * d) / p + roe * d
    feller.insert(1, (_p2(x), "Found growth as ROE times the payout ratio. What is paid out does not create growth.", x))
    return _impl_krav_ut(r, q, e0, d, k, g, p, feller, f"g = {_p(roe)} × (1 − {_p(d)}) = {_p(g)}. ", roe)


@familie("aksje-implisitt", tema="aksje", antall=10, tittel="Growth, ROE or required return implied by the price",
         hjelp=hjelp3(
             "The price contains the market's view of the firm. You know everything in Gordon's formula except one number. Solve "
             "for it.",
             f"{P0} = {D0}(1 + g)/({rE} − g) gives g = ({P0}{rE} − {D0})/({P0} + {D0}), with {D0} = {E0} × payout ratio.",
             "<p><b>Step 1: today's dividend.</b> Earnings just reported times the payout ratio.</p>"
             "<p><b>Step 2: put the price into the formula.</b> The unknown g stands both in next year's dividend and in the "
             "denominator.</p>"
             "<p><b>Step 3: solve.</b> Multiply up, collect the terms with g on one side and divide.</p>"
             "<p><b>Watch out:</b> the dividend just paid is not next year's dividend. Test your answer: the growth you found must "
             "give back the price.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_impl_g, _impl_roe, _impl_roe, _impl_g, _impl_kravroe, _impl_krav, _impl_krav, _impl_roe]))


# ---------------------------------------------------------------------------
# aksje-nesteaar · Kurs og avkastning om ett år (våren 2024 og 2026: forventet kurs neste år)
# ---------------------------------------------------------------------------
def _neste_capm(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    p = r.choice([80, 90, 95, 120, 140, 150, 160, 180, 240])
    d1 = r.choice([3, 4, 5, 6, 7, 8])
    rf, mrp = r.choice([0.02, 0.025, 0.03, 0.035, 0.04]), r.choice([0.05, 0.055, 0.06])
    beta = r.choice([0.80, 0.90, 1.10, 1.20, 1.25, 1.40, 1.50])
    marked = r.random() < 0.5
    k = rf + beta * mrp
    if d1 / p > k - 0.01:
        raise Avvis("utbyttet er for høyt mot avkastningen")
    svar = p * (1 + k) - d1
    kf = rf + beta * (rf + mrp) if marked else rf + beta * (mrp - rf)
    q = (f"<p>The share of {X} costs {_m(p, v)} today and will pay a dividend of {_m(d1, v)} per share one year from now. Its "
         f"beta is {_t(beta, 2)}. The risk-free rate is {_p(rf)} and the "
         + (f"expected return on the market portfolio is {_p(rf + mrp)}." if marked else f"market risk premium is {_p(mrp)}.")
         + f" The share is correctly priced according to the CAPM.</p><p>What do you expect the share to cost one year from now, "
         f"right after the dividend has been paid?</p>")
    feller = [
        (_b(p * (1 + k), v), "Let the whole return come as a higher price. Part of it is paid out as dividend. The question asks "
         "for the price after that payment.", p * (1 + k)),
        (_b(p * (1 + k) + d1, v), "Added the dividend to the price. The price falls when the dividend is paid out.",
         p * (1 + k) + d1),
        (_b(p * (1 + kf) - d1, v), ("Multiplied beta by the whole market return. Beta multiplies the premium, the market return "
         "minus the risk-free rate." if marked else "Subtracted the risk-free rate from the premium. The market risk premium is "
         "already a return in excess of the risk-free rate."), p * (1 + kf) - d1),
        (_b(p * (1 + beta * mrp) - d1, v), "Left out the risk-free rate from the required return.", p * (1 + beta * mrp) - d1),
        (_b(p, v), "Assumed that the price stands still. Then the return would only be the dividend, which is too little.", p),
    ]
    premie = f"({_p(rf + mrp)} − {_p(rf)})" if marked else _p(mrp)
    kort = (f"<p><b>{_b(svar, v)}.</b> {rE} = {_p(rf)} + {_t(beta, 2)} × {premie} = {_p2(k)}. Price plus dividend must grow by that: "
            f"{_a(p)} × {_t(1 + k, 4)} − {_a(d1)} = {_t(svar)}.</p>")
    full = (
        f"<p><b>The return has two parts.</b> Buy the share today and you own a dividend and a share one year from now. Together "
        f"they must give the return that the CAPM requires. The dividend is known, so the rest has to come from the price.</p>"
        f"<p><b>Step 1: required return.</b> {rE} = {_p(rf)} + {_t(beta, 2)} × {premie} = {_p2(k)}.</p>"
        f"<p><b>Step 2: what you must hold in a year.</b> {_a(p)} × {_t(1 + k, 4)} = {_t(p * (1 + k))}. This is price plus "
        f"dividend.</p>"
        f"<p><b>Step 3: take out the dividend.</b> E({P1}) = {_t(p * (1 + k))} − {_a(d1)} = <b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check:</b> the price rises by {_p2(svar / p - 1)} and the dividend yield is {_a(d1)}/{_a(p)} = {_p2(d1 / p)}. "
        f"Together that is {_p2(k)}.</p>"
        f"<p><b>Remember:</b> {P1} = {P0}(1 + {rE}) − {D1}. The price after a dividend is lower than before it, because the money "
        f"has left the firm. The formula sheet gives the CAPM and the holding-period return.</p>")
    hj = hjelp3(
        "The share must give the return that the CAPM requires. You know the dividend and need the expected price after it.",
        f"{rE} = r<sub>f</sub> + β(E(r<sub>M</sub>) − r<sub>f</sub>). The holding-period return is ({P1} − {P0} + {D1})/{P0}. So "
        f"{P1} = {P0}(1 + {rE}) − {D1}.",
        "<p><b>Step 1: the required return.</b> Use the CAPM. Check whether you are given the market return or the premium.</p>"
        "<p><b>Step 2: grow the price.</b> Today's price times one plus the required return is what you must hold in a year.</p>"
        "<p><b>Step 3: subtract the dividend.</b> Part of what you hold is cash. The rest is the price of the share.</p>"
        "<p><b>Watch out:</b> the question asks for the price after the dividend has been paid.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 1), kort, full, tall=_kr(v), hjelp=hj)


def _neste_gordon(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    d0 = r.choice([3, 4, 5, 6, 7, 8, 9])
    k, g = r.choice([0.08, 0.09, 0.10, 0.11, 0.12]), r.choice([0.025, 0.03, 0.04, 0.05])
    if k - g < 0.045 - 1e-9:
        raise Avvis("for liten avstand mellom r_E og g")
    d1, d2 = d0 * (1 + g), d0 * (1 + g) ** 2
    p = d1 / (k - g)
    svar = d2 / (k - g)
    q = (f"<p>{X} has just paid a dividend of {_m(d0, v)} per share. The dividend grows by {_p(g)} a year for ever, starting with "
         f"next year's payment. Shareholders require {_p(k)} and the share is correctly priced.</p><p>What do you expect the share "
         f"to cost one year from now, right after next year's dividend has been paid?</p>")
    feller = [
        (_b(p, v), "This is the price today. A year from now the next dividend is already paid and all later ones are one year "
         "closer.", p),
        (_b(p * (1 + k), v), f"Let the price rise by {_p(k)}. Shareholders get that return in total, but part of it is the "
         "dividend.", p * (1 + k)),
        (_b(svar + d1, v), "Added next year's dividend. The question asks for the price after it has been paid.", svar + d1),
        (_b(d0 * (1 + g) ** 3 / (k - g), v), "Used the dividend three years from now. The price in a year is based on the first "
         "dividend after that date.", d0 * (1 + g) ** 3 / (k - g)),
        (_b(d0 / (k - g), v), "Put the dividend just paid into the formula. That gives the price a year ago. The price a year from now is based "
         "on the dividend in year 2.", d0 / (k - g)),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> The price in a year is based on the dividend one year later: D<sub>2</sub> = {_a(d0)} × "
            f"{_f(g)}<sup>2</sup> = {_t(d2)}. {P1} = {_t(d2)}/({_p(k)} − {_p(g)}) = {_t(svar)}.</p>")
    full = (
        f"<p><b>Move the clock one year.</b> Gordon's formula always gives the price one year before the first dividend in it. "
        f"Put yourself one year from now, right after the dividend has been paid. The next dividend is then the one in "
        f"year 2.</p>"
        f"<p><b>Step 1: the dividend in year 2.</b> D<sub>2</sub> = {_a(d0)} × {_f(g)}<sup>2</sup> = {_t(d2)}.</p>"
        f"<p><b>Step 2: the price in year 1.</b> {P1} = D<sub>2</sub>/({rE} − g) = {_t(d2)}/({_p(k)} − {_p(g)}) = "
        f"<b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Shortcut.</b> Today's price is {_t(d1)}/{_p(k - g)} = {_t(p)}. With constant growth the price rises by g as well: "
        f"{_t(p)} × {_f(g)} = {_t(svar)}. Same answer.</p>"
        f"<p><b>Where the rest of the return comes from.</b> The price rises by only {_p(g)}. The dividend yield is {_t(d1)}/"
        f"{_t(p)} = {_p2(d1 / p)}. Together that is {_p(k)}, the return shareholders require.</p>"
        f"<p><b>Remember:</b> under constant growth {P1} = {P0}(1 + g), not {P0}(1 + {rE}). {DESIMALER}</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_kr(v))


def _neste_deling(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    p, y = r.choice([80, 90, 120, 125, 140, 150, 160, 200, 250]), r.choice([0.02, 0.03, 0.035, 0.04, 0.045, 0.05])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12, 0.125])
    d1 = p * y
    svar = k - y
    if not heltall(d1 * 2) or abs(svar - y) < 0.006:
        raise Avvis("utbyttet blir ikke pent")
    q = (f"<p>The share of {X} costs {_m(p, v)} and will pay a dividend of {_m(d1, v)} per share one year from now. Shareholders "
         f"require {_p(k)} and the share is correctly priced.</p><p>By how many percent do you expect the share price to rise over "
         f"the year, measured right after each dividend?</p>")
    feller = [
        (_p2(k), "This is the whole return. Part of it comes as dividend, so the price does not have to rise that much.", k),
        (_p2(y), "This is the dividend yield: the dividend over the price. The rise in the price is the other part of the "
         "return.", y),
        (_p2(k + y), "Added the dividend yield to the required return. The required return already contains both parts.", k + y),
        (_p2((1 + k) / (1 + y) - 1), "Divided the two returns by each other as if the dividend were inflation. The parts of the "
         "return are added, not multiplied.", (1 + k) / (1 + y) - 1),
    ]
    p1 = p * (1 + svar)
    kort = (f"<p><b>{_p2(svar)}.</b> The dividend yield is {_a(d1)}/{_a(p)} = {_p2(y)}. The total return is {_p(k)}, so the price "
            f"must rise by {_p(k)} − {_p2(y)} = {_p2(svar)}.</p>")
    full = (
        f"<p><b>Two parts of one return.</b> A share pays you in two ways: the dividend and the rise in the price. If the share is "
        f"correctly priced, the two add up to the return shareholders require.</p>"
        f"<p><b>Step 1: the dividend yield.</b> {D1}/{P0} = {_a(d1)}/{_a(p)} = {_p2(y)}.</p>"
        f"<p><b>Step 2: the rest is capital gain.</b> {_p(k)} − {_p2(y)} = <b>{_p2(svar)}</b>.</p>"
        f"<p><b>Check in money.</b> The price goes to {_t(p1)}. Add the dividend of {_a(d1)} and you hold {_t(p1 + d1)}. Divided "
        f"by {_a(p)} that is {_t((p1 + d1) / p)}, a return of {_p(k)}.</p>"
        f"<p><b>The link to Gordon.</b> {rE} = {D1}/{P0} + g is the same sentence. With constant growth, g is both the growth in "
        f"dividends and the yearly rise in the price.</p>"
        f"<p><b>Remember:</b> total return = dividend yield + capital gain. A firm that pays no dividend must give the whole return "
        f"through the price.</p>")
    hj = hjelp3(
        "The return on a share is the dividend plus the rise in the price. You know the total and the dividend.",
        f"{rE} = {D1}/{P0} + ({P1} − {P0})/{P0}. The first part is the dividend yield. The second is the capital gain.",
        "<p><b>Step 1: the dividend yield.</b> Divide next year's dividend by today's price.</p>"
        "<p><b>Step 2: take it away from the required return.</b> What is left must come from a higher price.</p>"
        "<p><b>Watch out:</b> the required return is the total. Do not add the dividend yield to it. Test your answer in money: "
        "next year's price plus the dividend, divided by today's price, must give one plus the required return.</p>")
    return sporsmal(q, [R(_p2(svar), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_prosentsvar(), hjelp=hj)


def _neste_bakover(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    p1, d1 = r.choice([84, 96, 105, 118, 132, 145, 168, 190, 210]), r.choice([4, 5, 6, 7, 8, 9, 10, 12])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12, 0.125])
    if d1 / p1 > k - 0.01 or d1 / p1 < 0.03:
        raise Avvis("utbyttet passer ikke til kursen")
    svar = (p1 + d1) / (1 + k)
    q = (f"<p>You expect {X} to pay a dividend of {_m(d1, v)} per share one year from now. Right after that you expect to sell the "
         f"share for {_m(p1, v)}. Shareholders require {_p(k)}.</p><p>What is the highest price you should pay for the share "
         f"today?</p>")
    feller = [
        (_b(p1 / (1 + k), v), "Discounted only the selling price. You also receive the dividend before you sell.", p1 / (1 + k)),
        (_b((p1 - d1) / (1 + k), v), "Subtracted the dividend from the selling price. The dividend is money you receive on top of "
         "the price.", (p1 - d1) / (1 + k)),
        (_b(d1 + p1 / (1 + k), v), "Discounted the price but not the dividend. Both come one year from now.", d1 + p1 / (1 + k)),
        (_b((p1 + d1) * (1 - k), v), f"Took {_p(k)} off the sum instead of dividing by one plus the return.",
         (p1 + d1) * (1 - k)),
        (_b(p1 + d1, v), "Added the two amounts without discounting. They come a year from now.", p1 + d1),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> In a year you hold {_a(p1)} + {_a(d1)} = {_a(p1 + d1)}. Discounted one year: "
            f"{_a(p1 + d1)}/{_f(k)} = {_t(svar)}.</p>")
    full = (
        f"<p><b>What you buy.</b> The share gives you two amounts one year from now: a dividend and a selling price. Today's price "
        f"is the present value of both, discounted with the return shareholders require.</p>"
        f"<p><b>Step 1: add what you get in a year.</b> {_a(d1)} + {_a(p1)} = {_a(p1 + d1)}.</p>"
        f"<p><b>Step 2: discount one year.</b> {P0} = {_a(p1 + d1)}/{_f(k)} = <b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check the return.</b> The price rises by {_a(p1)} − {_t(svar)} = {_t(p1 - svar)}. Add the dividend of {_a(d1)} and "
        f"divide by {_t(svar)}: {_p2((p1 + d1) / svar - 1)}. That is the required return.</p>"
        f"<p><b>Where Gordon comes from.</b> The buyer next year thinks the same way about the year after. Repeat the step for ever "
        f"and the price becomes the present value of all future dividends. The selling price is only a short way of writing the "
        f"dividends that come later.</p>"
        f"<p><b>Remember:</b> {P0} = ({D1} + {P1})/(1 + {rE}). If you pay more than this, your return falls below {_p(k)}.</p>")
    hj = hjelp3(
        "You hold the share for one year and receive two payments at the end of it. You need their value today.",
        f"{P0} = ({D1} + {P1})/(1 + {rE}). It is the holding-period return on the formula sheet, solved for today's price.",
        "<p><b>Step 1: list what you receive.</b> A dividend and a selling price, both one year from now.</p>"
        "<p><b>Step 2: add and discount.</b> Divide the sum by one plus the required return.</p>"
        "<p><b>Watch out:</b> the selling price is quoted after the dividend, so the dividend comes on top of it. Test your answer: "
        "the rise in the price plus the dividend, divided by what you paid, must equal the required return.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 1), kort, full, tall=_kr(v), hjelp=hj)


def _neste_vekstaksje(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    T, n = r.choice([4, 5, 6, 8]), r.choice([1, 2, 2, 3])
    g, k = r.choice([0.15, 0.16, 0.18, 0.20, 0.22]), r.choice([0.08, 0.09, 0.10, 0.11, 0.12])
    p = r.choice([60, 75, 80, 90, 110, 120, 150])
    svar = p * (1 + k) ** n
    naar = "one year" if n == 1 else f"{n} years"
    q = (f"<p>{X} reinvests all its earnings and pays no dividend for the next {T} years. Earnings grow by {_p(g)} a year in that "
         f"period. The share costs {_m(p, v)} and is correctly priced. Shareholders require {_p(k)}.</p><p>What do you expect the "
         f"share to cost {naar} from now?</p>")
    feller = [
        (_b(p * (1 + g) ** n, v), "Let the price follow earnings. The market already knows about the growth, so it is in today's "
         "price.", p * (1 + g) ** n),
        (_b(p, v), "Assumed that the price stands still when no dividend is paid. Then shareholders would earn nothing.", p),
        (_b(p * ((1 + g) / (1 + k)) ** n, v), f"Let earnings growth raise the price and discounted it with {rE}. You are asked for "
         "a price in the future, not a present value.", p * ((1 + g) / (1 + k)) ** n),
        (_b(p / (1 + k) ** n, v), "Discounted today's price. The price has to grow, not shrink, for shareholders to earn a return.",
         p / (1 + k) ** n),
        (_b(p * (1 + k + g) ** n, v), "Added earnings growth to the required return. The required return is the whole return.",
         p * (1 + k + g) ** n),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> No dividend means that the whole return must come from the price: {_a(p)} × {_f(k)}{_pot(n)} = "
            f"{_t(svar)}. The {_p(g)} growth is already in today's price.</p>")
    full = (
        f"<p><b>Known growth is already paid for.</b> Everybody knows that earnings grow by {_p(g)}. Buyers have therefore bid the "
        f"price up today, until the share gives exactly the return they require. After that the growth in earnings gives no extra "
        f"return.</p>"
        f"<p><b>Step 1: where the return comes from.</b> Total return is dividend yield plus the rise in the price. There is no "
        f"dividend in these years, so the price must rise by {_p(k)} a year.</p>"
        f"<p><b>Step 2: carry the price forward.</b> {_a(p)} × {_f(k)}{_pot(n)} = <b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check:</b> what if the price rose by {_p(g)} a year instead? Then everybody would buy today, because {_p(g)} is more "
        f"than the risk calls for. That would push today's price up until the expected return was back at {_p(k)}.</p>"
        f"<p><b>What earnings growth does.</b> It decides how high the price is today. It does not decide how fast the price "
        f"rises.</p>"
        f"<p><b>Remember:</b> without a dividend {P1} = {P0}(1 + {rE}). A growth stock is not a better investment only because it "
        f"grows.</p>")
    hj = hjelp3(
        "The firm pays no dividend, so shareholders only earn a return if the price rises. Ask how fast it has to rise in a "
        "correctly priced share.",
        f"{P0}(1 + {rE}) = {P1} + {D1}. With no dividend the price itself must grow by {rE}.",
        f"<p><b>Step 1: find the dividend in the period.</b> If it is zero, the whole return is a rise in the price.</p>"
        f"<p><b>Step 2: carry the price forward.</b> Multiply today's price by one plus {rE} for each year.</p>"
        "<p><b>Watch out:</b> growth in earnings is not growth in the price. The market already knows the plan, so the growth is "
        "part of today's price.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_kr(v), hjelp=hj)


@familie("aksje-nesteaar", tema="aksje", antall=9, tittel="Price and return one year from now",
         hjelp=hjelp3(
             "Put yourself one year from now, right after the next dividend. You need the price at that date.",
             f"A price is based on the dividend one year later: {P1} = D<sub>2</sub>/({rE} − g). With constant growth {P1} = "
             f"{P0}(1 + g).",
             "<p><b>Step 1: move the timeline.</b> Next year's dividend has been paid. The first dividend a buyer gets is the one in "
             "year 2.</p>"
             "<p><b>Step 2: grow the dividend to year 2.</b> Start from the dividend just paid and let it grow twice.</p>"
             f"<p><b>Step 3: Gordon again.</b> Divide by {rE} minus g.</p>"
             f"<p><b>Watch out:</b> the price does not rise by {rE}. Part of the return is the dividend, so the price rises by the "
             "rest.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_neste_bakover, _neste_gordon, _neste_vekstaksje, _neste_vekstaksje, _neste_capm, _neste_deling,
                               _neste_capm, _neste_bakover]))


# ---------------------------------------------------------------------------
# aksje-skaper · Når tilbakeholdt overskudd skaper eller ødelegger verdi
# ---------------------------------------------------------------------------
def _skaper_pris(r, tegn):
    """Overskuddet neste år er gitt, så veksten begynner i år 2. tegn: 1 skaper, −1 ødelegger, 0 ROE = r_E."""
    X = r.choice(SELSKAP)
    e1 = r.choice([6, 7, 8, 9, 11, 12, 14, 15])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12, 0.125])
    b = r.choice([0.30, 0.40, 0.45, 0.60])
    roe = k if tegn == 0 else r.choice([0.13, 0.14, 0.15, 0.16] if tegn > 0 else [0.05, 0.06, 0.07, 0.08])
    if tegn and (roe - k) * tegn < 0.02:
        raise Avvis("ROE for nær r_E")
    g = roe * b
    if k - g < 0.03:
        raise Avvis("veksten for nær r_E")
    for0, ny = e1 / k, e1 * (1 - b) / (k - g)
    svar = 0.0 if tegn == 0 else ny - for0
    if tegn and (abs(svar) < 3 or ny > 300):
        raise Avvis("endringen er for liten eller kursen for høy")
    _summerer([for0, svar], ny)
    q = (f"<p>{X} has equity only and has paid out all its earnings until now. Next year's earnings are already fixed at {_m(e1)} per "
         f"share, whatever the firm decides today. Shareholders require {_p(k)}.</p><p>The firm considers keeping {_p(b)} of its "
         f"earnings every year from year 1 on. It would reinvest them at a return (ROE) of {_p(roe)} for ever. Money kept in year 1 "
         f"raises earnings from year 2 on. The risk does not change.</p><p>How much does the share price change if the "
         f"firm does this instead of paying out everything?</p>")
    x_g = e1 / (k - g) - for0
    x_1 = e1 * (1 + g) * (1 - b) / (k - g) - for0
    ug = roe * (1 - b)
    feller = [
        (_b(-b * for0), f"Counted only the lower dividend. The {_p(b)} that is kept also makes later dividends grow.", -b * for0),
        (_b(x_g), "Let dividends grow without lowering the first one. Growth has to be paid for with a smaller dividend.", x_g),
        (_b(x_1), "Let earnings grow already in year 1. The text says that next year's earnings are fixed, so growth starts in "
         "year 2.", x_1),
    ]
    if k - ug > 0.02:
        x = e1 * (1 - b) / (k - ug) - for0
        feller.append((_b(x), "Found growth as ROE times the part that is paid out. Only what is kept can create growth.", x))
    if tegn:
        feller.append((_b(-svar), "Subtracted the new price from the old one. The change is the new price minus the old.", -svar))
        feller.append((_b(ny), "This is the new price. The question asks for the change.", ny))
    vis = {1: (f"ROE is above {rE}, so every krone the firm keeps is worth more than a krone paid out."),
           -1: (f"ROE is below {rE}, so every krone the firm keeps is worth less than a krone paid out. The firm grows and "
                "shareholders lose."),
           0: (f"ROE equals {rE}, so a krone kept in the firm is worth exactly one krone. The payout ratio does not matter.")}[tegn]
    kort = (f"<p><b>{_b(svar)}.</b> Paying out everything: {_a(e1)}/{_p(k)} = {_t(for0)}. Keeping {_p(b)}: g = {_p(roe)} × {_p(b)} = "
            f"{_p(g)} and {P0} = {_t(e1 * (1 - b))}/({_p(k)} − {_p(g)}) = {_t(ny)}. {vis}</p>")
    full = (
        f"<p><b>A trade between now and later.</b> Keeping earnings means a smaller dividend next year and larger dividends "
        f"afterwards. Whether the trade is good depends on what the firm earns on the money compared with what shareholders "
        f"require.</p>"
        f"<p><b>Step 1: pay out everything.</b> No growth, so {P0} = {_a(e1)}/{_p(k)} = {_t(for0)}.</p>"
        f"<p><b>Step 2: keep {_p(b)}.</b> {D1} = {_a(e1)} × {_p(1 - b)} = {_t(e1 * (1 - b))}. Growth from year 2 is ROE × b = "
        f"{_p(roe)} × {_p(b)} = {_p(g)}. {P0} = {_t(e1 * (1 - b))}/({_p(k)} − {_p(g)}) = {_t(ny)}.</p>"
        f"<p><b>Step 3: the change.</b> {_t(ny)} − {_t(for0)} = <b>{_b(svar)}</b>.</p>"
        f"<p><b>Why.</b> {vis}</p>"
        + (f"<p><b>See it in the formula.</b> With ROE = {rE} the price is {E1}(1 − b)/({rE} − {rE}b). The factor (1 − b) cancels and "
           f"{E1}/{rE} is left, whatever b is.</p>" if tegn == 0 else
           f"<p><b>Check:</b> the sign must be the same as the sign of ROE − {rE} = {_p(roe)} − {_p(k)}. It is.</p>")
        + f"<p><b>Remember:</b> growth is not a goal. With next year's earnings fixed, keeping money helps only when ROE is above "
        f"{rE}. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 2, abs_=0.6), kort, full, tall=_kr(abs_=0.05))


def _skaper_pluss(r):
    return _skaper_pris(r, 1)


def _skaper_minus(r):
    return _skaper_pris(r, -1)


def _skaper_null(r):
    return _skaper_pris(r, 0)


def _skaper_plan(r):
    """Beste utbytteplan: behold alt så lenge ROE er godt over r_E, betal ut alt etterpå."""
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    e0 = r.choice([4, 6, 7, 9, 11, 12])
    k = r.choice([0.09, 0.10, 0.11, 0.12])
    T = r.choice([3, 4, 5, 6])
    hoy, lav = r.choice([0.16, 0.18, 0.20, 0.22]), r.choice([0.05, 0.06, 0.07])
    if hoy < 1.4 * k or lav > 0.75 * k:
        raise Avvis("ROE ikke klart over eller under r_E")
    ET = e0 * (1 + hoy) ** T
    VT = ET / k
    svar = VT / (1 + k) ** T
    q = (f"<p>{X} has equity only and has just reported earnings of {_m(e0, v)} per share, all paid out. Shareholders require "
         f"{_p(k)}. The board can choose any payout ratio between 0% and 100% for each year from now on. What it reinvests earns a "
         f"return (ROE) of {_p(hoy)} in years 1 to {T} and {_p(lav)} in every later year.</p><p>Growth in a year is ROE times the "
         f"part of earnings that is reinvested in the same year. {AAR1}</p><p>What is the highest share price the board can "
         f"reach?</p>")
    feller = [
        (_b(e0 / k, v), "Paid out everything from the start. That gives up investments that earn far more than shareholders "
         "require.", e0 / k),
        (_b(svar * (1 + lav), v), f"Let earnings grow by {_p(lav)} in year {T + 1} as well, although everything is paid out from "
         "then on. Without reinvestment there is no growth.", svar * (1 + lav)),
        (_b(svar / (1 + k), v), f"Discounted {T + 1} years. A perpetuity that starts paying in year {T + 1} is valued one year "
         "earlier.", svar / (1 + k)),
        (_b(VT, v), f"This is the value at the end of year {T}. It must be discounted to today.", VT),
        (_b(svar / (1 + hoy), v), "One year of growth is missing. Earnings grow already in year 1.", svar / (1 + hoy)),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> Keep everything while ROE beats {_p(k)}, then pay out everything. E<sub>{T}</sub> = {_a(e0)} × "
            f"{_f(hoy)}{_pot(T)} = {_t(ET)}. From year {T + 1} the dividend is {_t(ET)} for ever: {_t(ET)}/{_p(k)}/{_f(k)}{_pot(T)} = "
            f"{_t(svar)}.</p>")
    full = (
        f"<p><b>The rule for each year.</b> Compare the return on what is reinvested with {rE}. Above it, a krone kept is worth more "
        f"than a krone paid out, so keep everything. Below it, pay out everything.</p>"
        f"<p><b>Step 1: years 1 to {T}.</b> ROE is {_p(hoy)} against {_p(k)}. Payout 0%. Earnings grow by the full ROE: "
        f"E<sub>{T}</sub> = {_a(e0)} × {_f(hoy)}{_pot(T)} = {_t(ET)}.</p>"
        f"<p><b>Step 2: from year {T + 1}.</b> ROE is only {_p(lav)}. Payout 100%, so growth stops and the dividend is {_t(ET)} every "
        f"year.</p>"
        f"<p><b>Step 3: value.</b> At the end of year {T}: {_t(ET)}/{_p(k)} = {_t(VT)}. Today: {_t(VT)}/{_f(k)}{_pot(T)} = "
        f"<b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check:</b> without any plan the share is worth {_a(e0)}/{_p(k)} = {_t(e0 / k)}. Each year of reinvesting multiplies "
        f"the price by {_f(hoy)}/{_f(k)}. After {T} years: {_t(e0 / k)} × ({_f(hoy)}/{_f(k)}){_pot(T)} = {_t(svar)}.</p>"
        f"<p><b>Remember:</b> the best payout ratio is 0% while ROE is well above {rE} and 100% when it is well below. This is why "
        f"the right to stop a project has value. {DESIMALER}</p>")
    hj = hjelp3(
        "The board can choose between paying out and reinvesting every year. Decide which is best in each period before you value "
        "anything.",
        f"Reinvest when ROE is above {rE}. Pay out when it is below. With 0% payout g = ROE. With 100% payout g = 0 and the value is "
        f"earnings/{rE}.",
        f"<p><b>Step 1: choose the payout in each period.</b> Compare ROE with {rE}. The answer is all or nothing here.</p>"
        "<p><b>Step 2: grow earnings</b> through the period where everything is kept.</p>"
        "<p><b>Step 3: value the perpetuity</b> that starts the year after. It is valued one year before its first payment.</p>"
        "<p><b>Step 4: discount to today.</b> Use the number of years in the first period.</p>"
        "<p><b>Watch out:</b> when everything is paid out again, the dividend is all of the earnings the firm has built up, not "
        "today's earnings.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 1), kort, full, tall=_kr(v), hjelp=hj)


def _skaper_engang(r):
    X = r.choice(SELSKAP)
    e = r.choice([8, 9, 10, 12, 14, 15])
    hold = r.choice([2, 3, 4, 5, 6])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12])
    roe = r.choice([0.05, 0.06, 0.07, 0.13, 0.14, 0.15, 0.16, 0.18])
    if hold >= 0.6 * e or abs(roe - k) < 0.025:
        raise Avvis("tallene passer ikke")
    mer = hold * roe
    svar = (mer / k - hold) / (1 + k)
    if abs(svar) < 0.5:
        raise Avvis("endringen er for liten")
    q = (f"<p>{X} has equity only. It pays out all its earnings of {_m(e)} per share every year and does not grow. Now the board wants "
         f"to hold back {_m(hold)} per share of next year's dividend and invest the money at {_p(roe)} a year. It does this only "
         f"once. The extra "
         f"earnings are paid out as dividends every year from year 2 on, for ever. Shareholders require {_p(k)}.</p>"
         f"<p>How much does the share price change today?</p>")
    feller = [
        (_b(mer / k - hold), "This is the gain measured one year from now, when the money is invested. It must be discounted to "
         "today.", mer / k - hold),
        (_b(mer / k / (1 + k)), "Counted the extra dividends but not the dividend that shareholders give up in year 1.",
         mer / k / (1 + k)),
        (_b(mer / k - hold / (1 + k)), "Discounted the dividend that is given up but not the value of the extra ones. The "
         "perpetuity formula gives a value one year from now.", mer / k - hold / (1 + k)),
        (_b(-hold / (1 + k)), "Counted only the dividend that is given up. The money earns extra dividends later.", -hold / (1 + k)),
        (_b(-svar), "The sign is turned around: this is what is given up minus what is gained.", -svar),
    ]
    verdt = roe / k
    kort = (f"<p><b>{_b(svar)}.</b> Shareholders give up {_a(hold)} in year 1 and get {_a(hold)} × {_p(roe)} = {_t(mer)} more every year "
            f"from year 2. Value in year 1: {_t(mer)}/{_p(k)} − {_a(hold)} = {_t(mer / k - hold)}. Today: divided by {_f(k)} = "
            f"{_t(svar)}.</p>")
    full = (
        f"<p><b>One investment decision.</b> This is a plain net present value. Shareholders pay with a smaller dividend in year 1. "
        f"They receive a little more every year after that.</p>"
        f"<p><b>Step 1: the extra dividend.</b> {_a(hold)} × {_p(roe)} = {_t(mer)} per share, every year from year 2 on.</p>"
        f"<p><b>Step 2: its value in year 1.</b> A perpetuity is valued one year before its first payment: {_t(mer)}/{_p(k)} = "
        f"{_t(mer / k)}.</p>"
        f"<p><b>Step 3: subtract the price of it.</b> {_t(mer / k)} − {_a(hold)} = {_t(mer / k - hold)}, still in year 1.</p>"
        f"<p><b>Step 4: today.</b> {_t(mer / k - hold)}/{_f(k)} = <b>{_b(svar)}</b>.</p>"
        f"<p><b>The rule behind it.</b> Each krone that is kept is worth ROE/{rE} = {_p(roe)}/{_p(k)} = {_t(verdt)} kroner. That is "
        f"{'more' if verdt > 1 else 'less'} than one, so the decision {'creates' if verdt > 1 else 'destroys'} value.</p>"
        f"<p><b>Remember:</b> PVGO is the sum of many such decisions. Every krone reinvested adds value when ROE is above {rE} and "
        f"takes value away when it is below. {DESIMALER}</p>")
    hj = hjelp3(
        "The firm skips part of one dividend and pays a little more every year afterwards. You need the net present value of that "
        "trade.",
        f"The value of extra dividends for ever, one year before the first one, is extra dividend/{rE}. The extra dividend is the "
        "amount held back times ROE.",
        "<p><b>Step 1: draw the timeline.</b> A minus in year 1 and a small plus every year from year 2 on.</p>"
        "<p><b>Step 2: value the extra dividends.</b> They are a perpetuity. The formula gives the value one year before the first "
        "payment.</p>"
        "<p><b>Step 3: subtract what is given up</b> in that same year.</p>"
        "<p><b>Step 4: discount to today.</b></p>"
        f"<p><b>Watch out:</b> the change is negative when the money earns less than {rE}.</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 1, abs_=0.08), kort, full, tall=_kr(abs_=0.006), hjelp=hj)


@familie("aksje-skaper", tema="aksje", antall=9, tittel="Pay out or reinvest: ROE against the required return",
         hjelp=hjelp3(
             "The firm can pay out its earnings or reinvest them. Work out the share price both ways and compare.",
             f"Everything paid out: {E1}/{rE}. Part b kept: {E1}(1 − b)/({rE} − g) with g = ROE × b. Reinvesting helps only when ROE is "
             f"above {rE}.",
             "<p><b>Step 1: the price with full payout.</b> A perpetuity of next year's earnings.</p>"
             "<p><b>Step 2: the price when part is kept.</b> The first dividend is smaller. After that it grows by ROE times the "
             "part that is kept.</p>"
             "<p><b>Step 3: the change.</b> New price minus old price.</p>"
             f"<p><b>Watch out:</b> read when growth starts. If next year's earnings are fixed, the first growth comes in year 2. Before "
             f"you calculate, compare ROE with {rE}: that tells you the sign of the answer.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_skaper_plan, _skaper_minus, _skaper_pluss, _skaper_pluss, _skaper_null, _skaper_engang]))


# ---------------------------------------------------------------------------
# Felles for flerfasemodellene: feller, kort svar og løsning
# ---------------------------------------------------------------------------
def _fase_feller(bl, k, v, start=None):
    """De vanlige feilene i en utbyttemodell med flere faser. bl kommer fra _verdi og ender i en evig fase.
       start: teksten til fella der veksten i år 1 mangler (None når utbyttet i år 1 er gitt)."""
    p = sum(b["pv"] for b in bl)
    s, T = bl[-1], bl[-1]["m"]
    d_for = next((b["d"] for b in reversed(bl[:-1]) if b["d"] > 0), None)
    mid = [b for b in bl[:-1] if b["d"] > 0]
    ut = [
        (_b(p - s["pv"] + s["pv"] / (1 + k), v), f"Discounted the last phase {T + 1} years. The perpetuity formula gives the value one "
         f"year before the first dividend, at the end of year {T}.", p - s["pv"] + s["pv"] / (1 + k)),
        (_b(p - s["pv"] + s["V"], v), f"Did not discount the last phase. Its value is measured at the end of year {T}, not today.",
         p - s["pv"] + s["V"]),
    ]
    if s["g"]:
        ut.append((_b(p - s["pv"] + s["pv"] / (1 + s["g"]), v), f"Forgot to let earnings grow in year {T + 1}. The first dividend of the "
                   f"last phase has grown by {_p(s['g'])} once.", p - s["pv"] + s["pv"] / (1 + s["g"])))
    if d_for and abs(d_for - s["d"]) > 1e-9:
        x = p - s["pv"] + s["pv"] * d_for / s["d"]
        ut.append((_b(x, v), f"Kept the old payout ratio of {_p(d_for)} in the last phase. From year {T + 1} the firm pays out "
                   f"{_p(s['d'])}.", x))
    if mid:
        x = p - mid[-1]["pv"]
        ut.append((_b(x, v), f"Left out the dividends {_i(mid[-1]['s'], mid[-1]['e'])}. They are smaller, but shareholders receive them "
                   "before the last phase starts.", x))
    if start:
        ut.append((_b(p / (1 + bl[0]["g"]), v), start, p / (1 + bl[0]["g"])))
    return ut


def _kortfaser(bl, p, v):
    ledd = []
    for b in bl:
        ledd.append(f"{_t(b['pv']) if b['d'] else '0'} from the dividends {_i(b['s'], b['e'])}" if b["d"] else
                    f"nothing {_i(b['s'], b['e'])}")
    return (f"<p><b>{_b(p, v)}.</b> Value each phase one year before its first dividend and discount from there. Today that gives: "
            + ", ".join(ledd) + f". The sum is {_t(p)}.</p>")


INGEN_AAR1 = "Used today's earnings as year 1 earnings. The text says that earnings grow already in year 1."


# ---------------------------------------------------------------------------
# aksje-tofase · To veksttakter (formelarkets «two growth rates», lysbildene med to trinn)
# ---------------------------------------------------------------------------
def _tofase_tall(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12])
    T = r.choice([3, 4, 5, 6])
    g1, g2 = r.choice([0.12, 0.14, 0.15, 0.16, 0.18]), r.choice([0.02, 0.025, 0.03, 0.04])
    if abs(g1 - k) < 0.015 or k - g2 < 0.05 - 1e-9:
        raise Avvis("vekst for nær r_E")
    return X, v, k, T, g1, g2


def _tofase_full(X, p, bl, steg, v, k, g1, innl):
    neg = (f"<p><b>Do not worry about the signs.</b> Growth of {_p(g1)} is above {_p(k)}, so both the denominator and the bracket are "
           f"negative. Their product is positive.</p>" if g1 > k else "")
    return (
        f"<p><b>Two streams.</b> {innl} The first stream ends, so it is a growing annuity. The second never ends, so it is a growing "
        f"perpetuity that starts later.</p>{steg}"
        f"<p><b>Step 3: add.</b> {_t(bl[0]['pv'])} + {_t(bl[1]['pv'])} = <b>{_b(p, v)}</b>.</p>{neg}"
        f"<p><b>Where the value sits.</b> The last phase is {_p2(bl[1]['pv'] / p)} of the price, because it contains all dividends for "
        f"ever. An error in its first dividend or in its discounting costs the most, so check those two first.</p>"
        f"<p><b>Remember:</b> a perpetuity whose first dividend comes in year {bl[1]['s']} is valued at the end of year {bl[1]['m']}. "
        f"Discount {bl[1]['m']} years. {DESIMALER}</p>")


def _tofase_D1(r):
    X, v, k, T, g1, g2 = _tofase_tall(r)
    d1 = r.choice([2, 2.5, 3, 4, 5, 6])
    p, bl = _verdi(d1 / (1 + g1), k, [(T, 1, g1), (None, 1, g2)])
    _summerer([b["pv"] for b in bl], p)
    q = (f"<p>{X} will pay a dividend of {_m(d1, v)} per share one year from now. After that the dividend grows by {_p(g1)} a year up "
         f"to and including year {T}. From year {T + 1} on it grows by {_p(g2)} a year for ever. Shareholders require {_p(k)}.</p>"
         f"<p>What is the share worth today?</p>")
    feller = _fase_feller(bl, k, v)
    feller = [(t, f.replace("Forgot to let earnings grow", "Forgot to let the dividend grow"), w) for t, f, w in feller]
    feller.append((_b(p * (1 + g1), v), "Let the dividend grow already in year 1. The number you were given is next year's dividend as "
                   "it is.", p * (1 + g1)))
    feller.append((_b(d1 / (k - g2), v), f"Used {_p(g2)} growth from the start and ignored the fast years.", d1 / (k - g2)))
    steg, _ = _steg(bl, None, k, 1, utb=True, gitt=d1)
    full = _tofase_full(X, p, bl, steg, v, k, g1, f"The dividend grows fast through year {T} and slowly after that.")
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 0), _kortfaser(bl, p, v), full, tall=_kr(v))


def _tofase_D0(r):
    X, v, k, T, g1, g2 = _tofase_tall(r)
    d0 = r.choice([2, 2.5, 3, 4, 5, 6])
    p, bl = _verdi(d0, k, [(T, 1, g1), (None, 1, g2)])
    _summerer([b["pv"] for b in bl], p)
    q = (f"<p>{X} has just paid a dividend of {_m(d0, v)} per share. The dividend grows by {_p(g1)} a year in years 1 to {T} and by "
         f"{_p(g2)} a year from year {T + 1} on. Next year's dividend is the first one that has grown. Shareholders require "
         f"{_p(k)}.</p><p>What should the share cost today, right after the dividend?</p>")
    feller = _fase_feller(bl, k, v, "Used the dividend just paid as next year's dividend. Next year's dividend has already grown "
                          "once.")
    feller = [(t, f.replace("Forgot to let earnings grow", "Forgot to let the dividend grow"), w) for t, f, w in feller]
    feller.append((_b(p + d0, v), "Added the dividend that has just been paid. A buyer does not get that one.", p + d0))
    steg, _ = _steg(bl, d0, k, 1, utb=True)
    full = _tofase_full(X, p, bl, steg, v, k, g1, f"The dividend grows fast through year {T} and slowly after that.")
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 0), _kortfaser(bl, p, v), full, tall=_kr(v))


def _tofase_E(r, skift):
    X, v, k, T, g1, g2 = _tofase_tall(r)
    e0 = r.choice([4, 5, 6, 7, 9, 11, 12, 14])
    d1 = r.choice([0.30, 0.35, 0.40])
    d2 = r.choice([0.60, 0.65, 0.70, 0.75]) if skift else d1
    p, bl = _verdi(e0, k, [(T, d1, g1), (None, d2, g2)])
    if p > 330:
        raise Avvis("kursen blir urimelig høy")
    _summerer([b["pv"] for b in bl], p)
    if skift:
        plan = _plantabell([(T, d1, g1), (None, d2, g2)])
        q = (f"<p>{X} has equity only. It has just reported earnings of {_m(e0, v)} per share and paid out all of it. Its plan from now "
             f"on is:</p>{plan}<p>{AAR1} Shareholders require {_p(k)}.</p><p>What is the share price today, right after the "
             f"dividend?</p>")
    else:
        q = (f"<p>{X} has equity only. It has just reported earnings of {_m(e0, v)} per share and paid out all of it. From the next "
             f"dividend on it pays out {_p(d1)} of its earnings every year. Earnings grow by {_p(g1)} a year in years 1 to {T} and by "
             f"{_p(g2)} a year after that. {AAR1} Shareholders require {_p(k)}.</p><p>What is the share price today, right after the "
             f"dividend?</p>")
    feller = _fase_feller(bl, k, v, INGEN_AAR1)
    if not skift:
        feller.append((_b(p / d1, v), f"Valued all earnings. Shareholders only receive the {_p(d1)} that is paid out.", p / d1))
    steg, _ = _steg(bl, e0, k, 1)
    innl = (f"Payout and growth both change after year {T}." if skift else
            f"The payout ratio is the same all the time, but growth falls after year {T}.")
    full = _tofase_full(X, p, bl, steg, v, k, g1, innl)
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 0), _kortfaser(bl, p, v), full, tall=_kr(v))


def _tofase_E0(r):
    return _tofase_E(r, False)


def _tofase_skift(r):
    return _tofase_E(r, True)


@familie("aksje-tofase", tema="aksje", antall=9, tittel="Price with two growth rates",
         hjelp=hjelp3(
             "The dividends grow at one rate for some years and at another rate for ever after. Value the two streams one at a time.",
             f"First stream: D<sub>first</sub>/({rE} − g) × [1 − ((1 + g)/(1 + {rE}))<sup>T</sup>]. Last stream: D<sub>first</sub>/({rE} − "
             f"g), discounted to today. Both are on the formula sheet.",
             "<p><b>Step 1: draw the timeline.</b> Mark the year where growth or payout changes.</p>"
             "<p><b>Step 2: the first dividend of each stream.</b> Bring earnings or dividends forward with the right growth rate. Use "
             "the payout ratio of that year.</p>"
             "<p><b>Step 3: value each stream</b> one year before its first dividend. Discount the last stream from there to "
             "today.</p>"
             "<p><b>Step 4: add.</b></p>"
             "<p><b>Watch out:</b> is the number you are given from today or from next year? Only a number from today grows in "
             "year 1.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_tofase_skift, _tofase_D1, _tofase_D0, _tofase_E0, _tofase_skift]))


# ---------------------------------------------------------------------------
# aksje-utsatt · Første utbytte eller første vekst i år n (høsten 2024, 2025 og 2026)
# ---------------------------------------------------------------------------
def _utsatt_null(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    e0 = r.choice([4, 5, 6, 7, 9, 11, 12])
    k = r.choice([0.09, 0.10, 0.11, 0.12, 0.125])
    T = r.choice([3, 4, 5, 6, 7])
    g1, g2 = r.choice([0.12, 0.14, 0.15, 0.16, 0.18]), r.choice([0.02, 0.03, 0.04, 0.05])
    d2 = r.choice([0.40, 0.45, 0.50, 0.60, 0.70])
    if k - g2 < 0.05 - 1e-9 or g2 / (1 - d2) > 0.2 or g1 - k < 0.012:   # forklaringen sier at ROE i første fase er over r_E
        raise Avvis("urimelig plan")
    p, bl = _verdi(e0, k, [(T, 0.0, g1), (None, d2, g2)])
    if p > 300:
        raise Avvis("kursen blir urimelig høy")
    b = bl[1]
    q = (f"<p>{X} has equity only. It has just reported earnings of {_m(e0, v)} per share, all paid out. From now on it reinvests "
         f"everything for {T} years and pays no dividends in years 1 to {T}. Earnings then grow by {_p(g1)} a year. From year {T + 1} "
         f"on it pays out {_p(d2)} of its earnings and growth falls to {_p(g2)} a year for ever. {AAR1} Shareholders require "
         f"{_p(k)}.</p><p>What is the share price today?</p>")
    feller = _fase_feller(bl, k, v, INGEN_AAR1)
    feller.append((_b(p / d2, v), f"Valued all earnings from year {T + 1}. Only {_p(d2)} of them is paid out.", p / d2))
    feller.append((_b(p * (1 - d2) / d2, v), f"Used the {_p(1 - d2)} that is kept. The dividend is the part that is paid out.",
                   p * (1 - d2) / d2))
    steg, _ = _steg(bl, e0, k, 1)
    kort = (f"<p><b>{_b(p, v)}.</b> D<sub>{T + 1}</sub> = {_a(e0)} × {_f(g1)}{_pot(T)} × {_f(g2)} × {_p(d2)} = {_t(b['D'])}. At the end of "
            f"year {T} the share is worth {_t(b['D'])}/({_p(k)} − {_p(g2)}) = {_t(b['V'])}. Today: {_t(b['V'])}/{_f(k)}{_pot(T)} = "
            f"{_t(p)}.</p>")
    full = (
        f"<p><b>Nothing now, more later.</b> A buyer waits {T} years for the first dividend. The whole price is the value of the "
        f"dividends from year {T + 1} on. They are a growing perpetuity that starts late.</p>{steg}"
        f"<p><b>Why {T} years and not {T + 1}.</b> Gordon's formula gives the value one year before the first dividend. The first "
        f"dividend comes in year {T + 1}, so the value is measured at the end of year {T}.</p>"
        f"<p><b>Check:</b> without the plan the share is worth {_a(e0)}/{_p(k)} = {_t(e0 / k)}. The plan "
        f"{'raises' if p > e0 / k else 'lowers'} the price. In the first years ROE is {_p(g1)}, because everything is kept. That is above "
        f"{_p(k)}. Later ROE is {_p(g2)}/{_p(1 - d2)} = {_p2(g2 / (1 - d2))}.</p>"
        f"<p><b>Remember:</b> find the first dividend, use Gordon, then discount to today. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 0), kort, full, tall=_kr(v))


def _utsatt_flat(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    e0 = r.choice([5, 6, 7, 9, 11, 12, 14])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12])
    n = r.choice([2, 3, 4, 5])
    d, g = r.choice([0.40, 0.55, 0.60, 0.65, 0.70]), r.choice([0.02, 0.03, 0.04, 0.05])
    if k - g < 0.045 - 1e-9 or abs(g / (1 - d) - k) < 0.02 or g / (1 - d) > 0.22:
        raise Avvis("urimelig plan")
    p, bl = _verdi(e0, k, [(n, 1.0, 0.0), (None, d, g)])
    if p > 300:
        raise Avvis("kursen blir urimelig høy")
    _summerer([b["pv"] for b in bl], p)
    b = bl[1]
    q = (f"<p>{X} has equity only. It earns {_m(e0, v)} per share a year, pays out everything and does not grow. This continues in years "
         f"1 to {n}. From year {n + 1} on the firm pays out only {_p(d)} of its earnings and reinvests the rest. Earnings then grow by "
         f"{_p(g)} a year for ever, for the first time in year {n + 1}. Shareholders require {_p(k)}.</p><p>What is the share price today, "
         f"right after this year's dividend?</p>")
    x0 = e0 * (1 + g) * d / (k - g)
    feller = [
        (_b(x0, v), f"Valued the firm as if the change came today. It comes in year {n + 1}.", x0),
        (_b(p - b["pv"] + b["pv"] / (1 + k), v), f"Discounted the growth phase {n + 1} years. Gordon's formula gives the value one year before "
         "the first dividend.", p - b["pv"] + b["pv"] / (1 + k)),
        (_b(b["pv"], v), f"Left out the dividends in years 1 to {n}. Shareholders receive all earnings in those years.", b["pv"]),
        (_b(p - b["pv"] + b["pv"] / (1 + g), v), f"Let growth start one year too late. The text says that earnings grow for the first time in "
         f"year {n + 1}.", p - b["pv"] + b["pv"] / (1 + g)),
        (_b(e0 / k + b["pv"], v), f"Valued the first dividends as if they never ended. They stop after year {n}, so they are an annuity.",
         e0 / k + b["pv"]),
        (_b(p - b["pv"] + b["V"], v), f"Did not discount the growth phase. Its value is measured at the end of year {n}.",
         p - b["pv"] + b["V"]),
    ]
    steg, _ = _steg(bl, e0, k, 1)
    kort = _kortfaser(bl, p, v)
    full = (
        f"<p><b>A quiet start, then growth.</b> For {n} years the shareholder receives the same dividend. Then the dividend falls, "
        f"because less is paid out. From that lower level it grows for ever.</p>"
        f"{steg}<p><b>Step 3: add.</b> {_t(bl[0]['pv'])} + {_t(b['pv'])} = <b>{_b(p, v)}</b>.</p>"
        f"<p><b>Check:</b> without the change the share is worth {_a(e0)}/{_p(k)} = {_t(e0 / k)}. ROE in the growth phase is {_p(g)}/"
        f"{_p(1 - d)} = {_p2(g / (1 - d))}, which is {'above' if g / (1 - d) > k else 'below'} {_p(k)}. So the change should "
        f"{'raise' if g / (1 - d) > k else 'lower'} the price. It does.</p>"
        f"<p><b>Remember:</b> ask in which year the first new dividend comes. Discount one year less than that. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 1), kort, full, tall=_kr(v))


def _utsatt_Dn(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    dn, n = r.choice([3, 4, 5, 6, 8, 9]), r.choice([3, 4, 5, 6])
    k, g = r.choice([0.09, 0.10, 0.11, 0.12]), r.choice([0.03, 0.04, 0.05])
    if k - g < 0.05 - 1e-9:
        raise Avvis("vekst for nær r_E")
    V = dn / (k - g)
    svar = V / (1 + k) ** (n - 1)
    q = (f"<p>{X} pays no dividends today. Analysts expect the first dividend {n} years from now, {_m(dn, v)} per share. After that the "
         f"dividend grows by {_p(g)} a year for ever. Shareholders require {_p(k)}.</p><p>What is the share worth today?</p>")
    feller = [
        (_b(V / (1 + k) ** n, v), f"Discounted {n} years. Gordon's formula gives the value one year before the first dividend.",
         V / (1 + k) ** n),
        (_b(V, v), f"Did not discount. This is the value one year before the first dividend, not today.", V),
        (_b(svar * (1 + g), v), "Let the first dividend grow before using it. The amount given is already the first dividend.",
         svar * (1 + g)),
        (_b(dn / k / (1 + k) ** (n - 1), v), f"Divided by {rE} alone, as if the dividend never grew.", dn / k / (1 + k) ** (n - 1)),
        (_b(dn / (1 + g) ** (n - 1) / (k - g), v), "Worked out what the dividend would have been next year at the same growth. The firm pays "
         "nothing in the first years.", dn / (1 + g) ** (n - 1) / (k - g)),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> One year before the first dividend, at the end of year {n - 1}, the share is worth {_a(dn)}/({_p(k)} − "
            f"{_p(g)}) = {_t(V)}. Today: {_t(V)}/{_f(k)}{_pot(n - 1)} = {_t(svar)}.</p>")
    full = (
        f"<p><b>Gordon, but later.</b> From year {n} on this is an ordinary growing perpetuity. The only new thing is that you stand "
        f"several years before it starts.</p>"
        f"<p><b>Step 1: go to the year before the first dividend.</b> The first dividend comes in year {n}. At the end of year {n - 1} it "
        f"is one year away, exactly as in Gordon's formula.</p>"
        f"<p><b>Step 2: value there.</b> {_a(dn)}/({_p(k)} − {_p(g)}) = {_a(dn)}/{_p(k - g)} = {_t(V)}.</p>"
        f"<p><b>Step 3: bring it home.</b> {_t(V)}/{_f(k)}{_pot(n - 1)} = <b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check the first dividend by itself.</b> Its present value is {_a(dn)}/{_f(k)}{_pot(n)} = {_t(dn / (1 + k) ** n)}. The later "
        f"ones form a series where each present value is {_f(g)}/{_f(k)} = {_t((1 + g) / (1 + k), 4)} times the one before. The sum is "
        f"{_t(dn / (1 + k) ** n)}/(1 − {_t((1 + g) / (1 + k), 4)}), which gives the same price.</p>"
        f"<p><b>Remember:</b> first dividend in year n means that you discount n − 1 years. {DESIMALER}</p>")
    hj = hjelp3(
        "The share pays nothing for some years and then becomes a normal growing perpetuity. You need its value today.",
        f"Value one year before the first dividend: D<sub>first</sub>/({rE} − g). Then divide by (1 + {rE}) once for each year back to "
        "today.",
        "<p><b>Step 1: find the year of the first dividend.</b></p>"
        "<p><b>Step 2: stand one year before it.</b> There Gordon's formula works as usual, with the first dividend as it is given.</p>"
        "<p><b>Step 3: discount to today.</b> The number of years is one less than the year of the first dividend.</p>"
        "<p><b>Watch out:</b> do not let the first dividend grow before you use it. Growth starts with the dividend after it.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 1), kort, full, tall=_kr(v), hjelp=hj)


@familie("aksje-utsatt", tema="aksje", antall=8, tittel="First dividend or first growth in year n",
         hjelp=hjelp3(
             "The change comes some years from now. Value the firm at the date of the change and discount to today.",
             f"A perpetuity that pays for the first time in year T + 1 is worth D<sub>T+1</sub>/({rE} − g) at the end of year T. Divide by "
             f"(1 + {rE})<sup>T</sup> to get today's value.",
             "<p><b>Step 1: draw the timeline.</b> Mark the last year of the first period and the first year of the new one.</p>"
             "<p><b>Step 2: the first new dividend.</b> Bring earnings forward to the year it is paid. Let them grow in that year too if "
             "the text says so. Multiply by the new payout ratio.</p>"
             "<p><b>Step 3: value it one year earlier</b> and discount to today.</p>"
             "<p><b>Step 4: add the dividends of the first period,</b> if there are any.</p>"
             "<p><b>Watch out:</b> the number of discount years is one less than the year of the first new dividend.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_utsatt_null, _utsatt_null, _utsatt_flat, _utsatt_flat, _utsatt_Dn]))


# ---------------------------------------------------------------------------
# aksje-trefase · Tre og fire faser (våren 2023 Q3c, våren 2025 Q2c, høsten 2024)
# ---------------------------------------------------------------------------
def _trefase_ut(r, faser, q_plan, vekstledd=None, hjelp=None):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    e0 = r.choice([4, 6, 7, 9, 11, 12, 14, 15])
    k = r.choice([0.09, 0.10, 0.11, 0.115, 0.12, 0.125])
    if any(abs(g - k) < 0.012 for _, _, g in faser) or k - faser[-1][2] < 0.05 - 1e-9:
        raise Avvis("vekst for nær r_E")
    p, bl = _verdi(e0, k, faser)
    if not 20 < p < 320:
        raise Avvis("urimelig kurs")
    betaler = [b for b in bl if b["d"] > 0]
    _summerer([b["pv"] for b in betaler], p)
    if min(b["pv"] for b in betaler) / p < 0.06:
        raise Avvis("en fase betyr for lite")
    q = (f"<p>{X} has equity only. It has just reported earnings of {_m(e0, v)} per share and paid out all of it, as it always has. "
         f"Shareholders require {_p(k)}. The firm now starts a project with this plan:</p>{q_plan}<p>"
         + ("Growth in a year is ROE times the part of earnings that is reinvested in the same year. " if vekstledd else "")
         + f"{AAR1} The project does not change the risk.</p><p>What is the share price today, right after the dividend?</p>")
    feller = _fase_feller(bl, k, v, INGEN_AAR1)
    steg, nr = _steg(bl, e0, k, 1)
    sum_ = " + ".join(_t(b["pv"]) for b in betaler)
    full = (
        f"<p><b>One phase at a time.</b> A new phase starts each time payout or growth changes. Within a phase the dividends grow at one "
        f"rate, so each phase is an annuity or a perpetuity. Value it one year before its first dividend, then discount.</p>"
        + (f"<p><b>First, growth in each phase:</b> {vekstledd}</p>" if vekstledd else "")
        + f"{steg}<p><b>Step {nr}: add.</b> {sum_} = <b>{_b(p, v)}</b>.</p>"
        f"<p><b>Check against no project.</b> Without it the share is worth {_a(e0)}/{_p(k)} = {_t(e0 / k)}. So the project "
        f"{'creates' if p > e0 / k else 'destroys'} {_t(abs(p - e0 / k))} per share, which is its PVGO"
        f"{'' if p > e0 / k else ' with a minus sign'}.</p>"
        f"<p><b>Remember:</b> the exponent in the discounting is the last year of the phase before. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 0), _kortfaser(bl, p, v), full, tall=_kr(v), hjelp=hjelp)


def _trefase_vekst(r):
    """Utbytteandelen skifter én gang og veksten én gang, i ulike år (prosjekt 2 våren 2023 og våren 2025)."""
    a, b = r.choice([2, 3, 4, 5]), r.choice([2, 3, 4, 5])
    d2 = r.choice([0.35, 0.40, 0.45, 0.50, 0.55, 0.60])
    g1, g2 = r.choice([0.12, 0.13, 0.14, 0.15, 0.16, 0.18]), r.choice([0.02, 0.025, 0.03, 0.04, 0.05])
    if g2 / (1 - d2) > 0.16:
        raise Avvis("ROE for høy for alltid")
    faser = [(a, 0.0, g1), (b, d2, g1), (None, d2, g2)]
    return _trefase_ut(r, faser, _planliste(faser))


def _trefase_tabell(r):
    """Både utbytteandel og vekst skifter to ganger, i samme år."""
    a, b = r.choice([2, 3, 4]), r.choice([3, 4, 5])
    d2, d3 = r.choice([0.25, 0.30, 0.35, 0.40]), r.choice([0.55, 0.60, 0.65, 0.70])
    g1, g2, g3 = r.choice([0.14, 0.15, 0.16, 0.18, 0.20]), r.choice([0.06, 0.07, 0.08]), r.choice([0.02, 0.025, 0.03, 0.04])
    if g3 / (1 - d3) > 0.16:
        raise Avvis("ROE for høy for alltid")
    faser = [(a, 0.0, g1), (b, d2, g2), (None, d3, g3)]
    return _trefase_ut(r, faser, _plantabell(faser))


def _trefase_roe(r):
    """ROE er gitt i stedet for vekst."""
    a, b = r.choice([2, 3, 4]), r.choice([3, 4, 5])
    d = [0.0, r.choice([0.30, 0.40, 0.50]), r.choice([0.60, 0.70, 0.75])]
    roe = [r.choice([0.15, 0.16, 0.18, 0.20]), r.choice([0.12, 0.14, 0.15]), r.choice([0.06, 0.08, 0.10])]
    g = [round(x * (1 - y), 10) for x, y in zip(roe, d)]
    faser = [(a, d[0], g[0]), (b, d[1], g[1]), (None, d[2], g[2])]
    vis = [(a, d[0], roe[0]), (b, d[1], roe[1]), (None, d[2], roe[2])]
    ledd = ", ".join(f"{_p(x)} × {_p(1 - y)} = {_p(z)}" for x, y, z in zip(roe, d, g)) + "."
    hj = hjelp3(
        "The project has three phases with different payout and ROE. You need the growth in each phase before you can value the "
        "dividends.",
        f"g = ROE × (1 − payout ratio). Annuity: D/({rE} − g) × [1 − ((1 + g)/(1 + {rE}))<sup>n</sup>]. Perpetuity: D/({rE} − g). Both one "
        f"year before the first dividend D.",
        "<p><b>Step 1: growth in each phase.</b> ROE times the part that is kept.</p>"
        "<p><b>Step 2: bring earnings forward</b> phase by phase, starting with growth in year 1. No dividend means no value in that "
        "phase, but earnings still grow.</p>"
        "<p><b>Step 3: the first dividend of each phase</b> is earnings in that year times the payout ratio of that year.</p>"
        "<p><b>Step 4: value and discount.</b> The formulas give the value one year before the first dividend of the phase.</p>"
        "<p><b>Watch out:</b> ROE times the payout ratio is not growth.</p>")
    return _trefase_ut(r, faser, _plantabell(vis, "ROE on what is reinvested"), ledd, hj)


def _trefase_fire(r):
    """Fire faser: utbytteandel og vekst skifter i ulike år (prosjekt 3 våren 2023 og våren 2025)."""
    a, b, c = r.choice([2, 3]), r.choice([2, 3]), r.choice([2, 3, 4])
    d2, d3 = r.choice([0.30, 0.35, 0.40, 0.45]), r.choice([0.55, 0.60, 0.65, 0.70])
    g1, g2, g3 = r.choice([0.13, 0.14, 0.15, 0.16]), r.choice([0.06, 0.07, 0.08]), r.choice([0.02, 0.025, 0.03])
    faser = [(a, 0.0, g1), (b, d2, g1), (c, d2, g2), (None, d3, g3)]
    return _trefase_ut(r, faser, _planliste(faser))


@familie("aksje-trefase", tema="aksje", antall=10, tittel="Share price of a project with three or four phases",
         hjelp=hjelp3(
             "Payout and growth change during the project. Split the future into phases with one payout ratio and one growth rate each, "
             "then value them one at a time.",
             f"Annuity: D/({rE} − g) × [1 − ((1 + g)/(1 + {rE}))<sup>n</sup>]. Perpetuity: D/({rE} − g). Both give the value one year before "
             "the first dividend D. Discount from there.",
             "<p><b>Step 1: draw the timeline.</b> Start a new phase every time payout or growth changes.</p>"
             "<p><b>Step 2: bring earnings forward</b> phase by phase, starting with growth in year 1. No dividend means no value in that "
             "phase, but earnings still grow.</p>"
             "<p><b>Step 3: the first dividend of each phase</b> is earnings in that year times the payout ratio of that year.</p>"
             "<p><b>Step 4: value and discount.</b> The value is measured at the last year of the phase before. Then add.</p>"
             "<p><b>Watch out:</b> most errors sit in the last phase: the wrong payout ratio, one year of growth missing or one year of "
             "discounting too many.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_trefase_tabell, _trefase_roe, _trefase_vekst, _trefase_vekst, _trefase_vekst, _trefase_fire,
                               _trefase_fire]))


# ---------------------------------------------------------------------------
# aksje-valg · Velg etter kurs per aksje (våren 2023 Q3d, våren 2025 Q2d, høsten 2025, høsten 2026 P4b)
# ---------------------------------------------------------------------------
def _valg_beste(r, vinner):
    """vinner: 0 = ingen av prosjektene, 1 = konstant vekst, 2 = ingen utbytter først."""
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    for _ in range(400):
        e0 = r.choice([4, 6, 7, 9, 11, 12, 14, 15])
        k = r.choice([0.09, 0.10, 0.11, 0.12, 0.125])
        d1, g1 = r.choice([0.40, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75]), r.choice([0.02, 0.025, 0.03, 0.04, 0.05])
        T = r.choice([3, 4, 5, 6])
        G = r.choice([0.12, 0.13, 0.14, 0.15, 0.16, 0.18])
        d2, g2 = r.choice([0.40, 0.50, 0.55, 0.60, 0.65]), r.choice([0.02, 0.025, 0.03, 0.04])
        if k - max(g1, g2) < 0.045 - 1e-9 or abs(G - k) < 0.012 or g1 / (1 - d1) > 0.2 or g2 / (1 - d2) > 0.16:
            continue
        p0 = e0 / k
        p1, b1 = _verdi(e0, k, [(None, d1, g1)])
        p2, b2 = _verdi(e0, k, [(T, 0.0, G), (None, d2, g2)])
        alle = [p0, p1, p2]
        rang = sorted(alle)
        if alle.index(rang[2]) == vinner and rang[2] / rang[1] > 1.03 and rang[1] / rang[0] > 1.03 and rang[2] < 300:
            break
    else:
        raise Avvis("fant ikke tre ulike kurser")
    svar = alle[vinner]
    navn = ["no project", "Project 1", "Project 2"]
    q = (f"<p>{X} has equity only. It has just reported earnings of {_m(e0, v)} per share, pays out everything and does not grow. "
         f"Shareholders require {_p(k)}. The firm can carry out one of two projects or none of them. The risk stays the same.</p>"
         f"<ul><li>Project 1: a payout ratio of {_p(d1)} and growth of {_p(g1)} a year for ever.</li><li>Project 2: no dividends in years "
         f"1 to {T} while earnings grow by {_p(G)} a year. From year {T + 1} on the payout ratio is {_p(d2)} and growth is {_p(g2)} a "
         f"year.</li></ul><p>In both projects earnings grow already in year 1. What is the share price if {X} makes the best choice for "
         f"its shareholders?</p>")
    grunn = {0: "This is the price if nothing changes. One of the projects gives shareholders more.",
             1: "This is the price with Project 1. Another choice gives shareholders more.",
             2: "This is the price with Project 2. Another choice gives shareholders more."}
    feller = [(_b(alle[i], v), grunn[i], alle[i]) for i in (0, 1, 2) if i != vinner]
    if vinner == 0:
        x = e0 * (1 + g1) / k
        feller += [(_b(x, v), f"Let earnings grow by {_p(g1)} without paying for it. A firm that pays out everything does not grow.", x),
                   (_b(p1 * (1 - d1) / d1, v), "Found the price of Project 1 with the part that is kept instead of the part that is paid out.",
                    p1 * (1 - d1) / d1),
                   (_b(e0 * d1 / k, v), "Took the payout ratio of Project 1 without any growth.", e0 * d1 / k)]
    elif vinner == 1:
        feller += [(_b(p1 / (1 + g1), v), "Chose Project 1 but used today's earnings in next year's dividend. Earnings grow already in "
                    "year 1.", p1 / (1 + g1)),
                   (_b(p1 / d1, v), "Chose Project 1 but forgot the payout ratio. Shareholders receive dividends, not earnings.", p1 / d1),
                   (_b(p1 - p0, v), "This is the gain from Project 1, not the share price.", p1 - p0)]
    else:
        feller += [(_b(p2 / (1 + k), v), f"Chose Project 2 but discounted {T + 1} years. Gordon's formula gives the value one year before the "
                    "first dividend.", p2 / (1 + k)),
                   (_b(b2[1]["V"], v), f"Chose Project 2 but did not discount. This is the value at the end of year {T}.", b2[1]["V"]),
                   (_b(p2 / d2, v), "Chose Project 2 but forgot the payout ratio. Shareholders receive dividends, not earnings.", p2 / d2)]
    b = b2[1]
    kort = (f"<p><b>{_b(svar, v)}, with {navn[vinner]}.</b> No project: {_a(e0)}/{_p(k)} = {_t(p0)}. Project 1: {_t(p1)}. Project 2: "
            f"{_t(p2)}. The highest price is the best choice for shareholders.</p>")
    full = (
        f"<p><b>One number decides.</b> Shareholders want the highest share price. Work it out for each choice, also for doing "
        f"nothing.</p>"
        f"<p><b>Step 1: no project.</b> {E0}/{rE} = {_a(e0)}/{_p(k)} = {_t(p0)}.</p>"
        f"<p><b>Step 2: Project 1.</b> {D1} = {_a(e0)} × {_f(g1)} × {_p(d1)} = {_t(b1[0]['D'])}. {P0} = {_t(b1[0]['D'])}/({_p(k)} − "
        f"{_p(g1)}) = {_t(p1)}.</p>"
        f"<p><b>Step 3: Project 2.</b> E<sub>{T}</sub> = {_a(e0)} × {_f(G)}{_pot(T)} = {_t(b['Em'])}. D<sub>{T + 1}</sub> = {_t(b['Em'])} × "
        f"{_f(g2)} × {_p(d2)} = {_t(b['D'])}. Value at the end of year {T}: {_t(b['D'])}/({_p(k)} − {_p(g2)}) = {_t(b['V'])}. Today: "
        f"{_t(b['V'])}/{_f(k)}{_pot(T)} = {_t(p2)}.</p>"
        f"<p><b>Step 4: choose.</b> The highest price is <b>{_b(svar, v)}</b>, with {navn[vinner]}.</p>"
        f"<p><b>The same with PVGO.</b> {E0}/{rE} is equal in all three cases, so the ranking by PVGO is the same: 0, {_t(p1 - p0)} and "
        f"{_t(p2 - p0)}. "
        + ("Both projects have a negative PVGO, so the firm should do nothing." if vinner == 0 else
           f"{navn[vinner]} has the highest PVGO and it is positive.")
        + f"</p><p><b>Remember:</b> do not choose by growth, by ROE in one period or by the first dividend. The price sums up everything. "
        f"{DESIMALER}</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_kr(v))


def _valg_ingen(r):
    return _valg_beste(r, 0)


def _valg_en(r):
    return _valg_beste(r, 1)


def _valg_to(r):
    return _valg_beste(r, 2)


def _valg_program(r, god):
    """Kursen inneholder alt vekst. Nytt program mot dagens kurs, ikke mot E0/r_E (høsten 2026 P4b)."""
    X = r.choice(SELSKAP)
    e0, d, k, g, p, roe = r.choice([x for x in _PLANER if x[2] >= 0.09 and x[4] > x[0] / x[2] * 1.05])
    T = r.choice([3, 4, 5, 6])
    R1 = r.choice([0.15, 0.16, 0.18, 0.20, 0.22])
    d2, R2 = r.choice([0.40, 0.50, 0.60, 0.70]), r.choice([0.06, 0.07, 0.08, 0.10])
    g2 = R2 * (1 - d2)
    ny, bl = _verdi(e0, k, [(T, 0.0, R1), (None, d2, g2)])
    svar = ny - p
    v0 = e0 / k
    if abs(svar) < 0.04 * p or ny > 340 or k - g2 < 0.045 or R1 - k < 0.02 or (svar > 0) != god:
        raise Avvis("endringen er for liten, har feil fortegn, eller planen er urimelig")
    _summerer([p, svar], ny)
    b = bl[1]
    q = (f"<p>The share of {X} costs {_m(p)} right after today's dividend. The firm has just reported earnings of {_m(e0)} per share and "
         f"paid out {_p(d)} of it. The market expects this payout ratio and growth of {_p(g)} a year for ever. Shareholders require "
         f"{_p(k)}.</p><p>The board now considers another plan with the same risk. In years 1 to {T} all earnings are reinvested at a ROE of "
         f"{_p(R1)}. From year {T + 1} on the firm pays out {_p(d2)} and earns a ROE of {_p(R2)} on the rest. Growth in a year is ROE times "
         f"the part reinvested in the same year, also in year 1.</p><p>How much does the share price change if the board adopts the new "
         f"plan?</p>")
    ug = R2 * d2
    feller = [
        (_b(ny - v0), "Compared the new plan with a firm that never grows. Today's price already contains growth, so the change must be "
         "measured from today's price.", ny - v0),
        (_b(p - ny), "Subtracted the new price from the old one. The change is the new price minus today's price.", p - ny),
        (_b(ny / (1 + k) - p), f"Discounted the new plan {T + 1} years. Gordon's formula gives the value one year before the first dividend.",
         ny / (1 + k) - p),
        (_b(ny / (1 + g2) - p), f"Forgot that earnings grow in year {T + 1} as well.", ny / (1 + g2) - p),
        (_b(ny), "This is the share price with the new plan, not the change.", ny),
    ]
    if k - ug > 0.03:
        x = _pris(e0, k, [(T, 0.0, R1), (None, d2, ug)]) - p
        feller.append((_b(x), "Found growth in the last phase as ROE times the payout ratio. What is paid out does not create growth.", x))
    kort = (f"<p><b>{_b(svar)}.</b> New plan: E<sub>{T}</sub> = {_a(e0)} × {_f(R1)}{_pot(T)} = {_t(b['Em'])}, later growth {_p(R2)} × "
            f"{_p(1 - d2)} = {_p(g2)} and {P0} = {_t(ny)}. Today's price is {_a(p)}. The board should "
            f"{'adopt' if svar > 0 else 'reject'} the plan.</p>")
    full = (
        f"<p><b>What to compare with.</b> The share already trades at a price with growth in it. A new plan replaces the old one, so it "
        f"must beat today's price. Beating {E0}/{rE} = {_t(v0)} is not enough.</p>"
        f"<p><b>Step 1: growth in the new plan.</b> Years 1 to {T}: {_p(R1)}, because everything is kept. From year {T + 1}: {_p(R2)} × "
        f"{_p(1 - d2)} = {_p(g2)}.</p>"
        f"<p><b>Step 2: the first dividend.</b> E<sub>{T}</sub> = {_a(e0)} × {_f(R1)}{_pot(T)} = {_t(b['Em'])}. D<sub>{T + 1}</sub> = "
        f"{_t(b['Em'])} × {_f(g2)} × {_p(d2)} = {_t(b['D'])}.</p>"
        f"<p><b>Step 3: the price with the new plan.</b> {_t(b['D'])}/({_p(k)} − {_p(g2)}) = {_t(b['V'])} at the end of year {T}. Today: "
        f"{_t(b['V'])}/{_f(k)}{_pot(T)} = {_t(ny)}.</p>"
        f"<p><b>Step 4: the change.</b> {_t(ny)} − {_a(p)} = <b>{_b(svar)}</b>. The board should {'adopt' if svar > 0 else 'reject'} the "
        f"plan.</p>"
        f"<p><b>Check with PVGO.</b> The old plan has PVGO {_a(p)} − {_t(v0)} = {_t(p - v0)} and the new one {_t(ny - v0)}. The difference is "
        f"the same {_t(svar)}.</p>"
        f"<p><b>Remember:</b> a positive PVGO does not make a plan good enough. It must be higher than the PVGO already in the price. "
        f"{DESIMALER}</p>")
    hj = hjelp3(
        "The share price already contains the old plan. You need the price with the new plan and the difference between the two.",
        f"Price with no dividends for T years: D<sub>T+1</sub>/({rE} − g)/(1 + {rE})<sup>T</sup>. Growth is ROE × (1 − payout ratio). Change = "
        "new price − today's price.",
        "<p><b>Step 1: growth in each phase of the new plan.</b> ROE times the part that is kept.</p>"
        "<p><b>Step 2: the first dividend.</b> Let earnings grow through the years without dividends and once more at the new rate. "
        "Multiply by the payout ratio.</p>"
        "<p><b>Step 3: value and discount</b> to today.</p>"
        "<p><b>Step 4: compare with today's price.</b></p>"
        f"<p><b>Watch out:</b> comparing with {E0}/{rE} is only right when the market expects no growth today.</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 1, abs_=0.8), kort, full, tall=_kr(abs_=0.05), hjelp=hj)


def _valg_ja(r):
    return _valg_program(r, True)


def _valg_nei(r):
    return _valg_program(r, False)


def _valg_risiko(r):
    """Prosjektet hever risikoen: nytt avkastningskrav for prosjektet, gammelt for dagens kurs (høsten 2025 3c)."""
    X = r.choice(SELSKAP)
    e0 = r.choice([4, 6, 7, 9, 11, 12, 14])
    k0 = r.choice([0.08, 0.09, 0.10])
    k1 = k0 + r.choice([0.01, 0.015, 0.02])
    d, g = r.choice([0.40, 0.50, 0.55, 0.60, 0.65, 0.70]), r.choice([0.02, 0.03, 0.04, 0.05])
    roe = g / (1 - d)
    if k0 - g < 0.035 or roe > 0.2:
        raise Avvis("urimelig plan")
    p0, p1, feil = e0 / k0, e0 * (1 + g) * d / (k1 - g), e0 * (1 + g) * d / (k0 - g)
    svar = p1 - p0
    if abs(svar) < 0.05 * p0 or abs(p1 - e0 / k1) < 1 or feil < p0 or roe - k0 < 0.01:   # gevinst ved gammelt krav må stemme med ROE > r_E
        raise Avvis("endringen er for liten")
    _summerer([p0, svar], p1)
    q = (f"<p>{X} has equity only. It has just reported earnings of {_m(e0)} per share, pays out everything and does not grow. Shareholders "
         f"require {_p(k0)}.</p><p>The firm considers a project with a payout ratio of {_p(d)} and growth of {_p(g)} a year for ever. "
         f"Earnings grow already in year 1. The project makes the firm riskier, so shareholders would require {_p(k1)} if it is carried "
         f"out.</p><p>How much would the project change the share price?</p>")
    feller = [
        (_b(feil - p0), f"Discounted the project with the old {_p(k0)}. Shareholders require more when the risk goes up.", feil - p0),
        (_b(p1 - e0 / k1), f"Used {_p(k1)} for the firm without the project as well. Without the project the risk is unchanged.", p1 - e0 / k1),
        (_b(-svar), "Subtracted the new price from the old one. The change is the new price minus the old.", -svar),
        (_b(e0 * d / (k1 - g) - p0), "Used today's earnings in next year's dividend. Earnings grow already in year 1.",
         e0 * d / (k1 - g) - p0),
        (_b(p1), "This is the share price with the project, not the change.", p1),
    ]
    kort = (f"<p><b>{_b(svar)}.</b> Without the project: {_a(e0)}/{_p(k0)} = {_t(p0)}. With it: {_a(e0)} × {_f(g)} × {_p(d)}/({_p(k1)} − "
            f"{_p(g)}) = {_t(p1)}. The firm should {'carry it out' if svar > 0 else 'leave it'}.</p>")
    full = (
        f"<p><b>Each firm has its own rate.</b> The required return follows the risk. With the project the firm is riskier, so all dividends "
        f"from the project are discounted at {_p(k1)}. Without the project nothing has changed and {_p(k0)} still applies.</p>"
        f"<p><b>Step 1: without the project.</b> {_a(e0)}/{_p(k0)} = {_t(p0)}.</p>"
        f"<p><b>Step 2: with the project.</b> {D1} = {_a(e0)} × {_f(g)} × {_p(d)} = {_t(e0 * (1 + g) * d)}. {P0} = "
        f"{_t(e0 * (1 + g) * d)}/({_p(k1)} − {_p(g)}) = {_t(p1)}.</p>"
        f"<p><b>Step 3: the change.</b> {_t(p1)} − {_t(p0)} = <b>{_b(svar)}</b>.</p>"
        f"<p><b>What the risk costs.</b> At the old {_p(k0)} the project would have been worth {_t(feil)} per share, a gain of "
        f"{_t(feil - p0)}. The higher required return "
        + (f"takes away {_t(feil - p1)}, but the project is still good." if svar > 0 else
           f"takes away {_t(feil - p1)}, which is more than the whole gain.")
        + f"</p><p><b>Check:</b> ROE is {_p(g)}/{_p(1 - d)} = {_p2(roe)}, to be compared with the new {_p(k1)}. It must also make up for the "
        f"higher rate on the earnings the firm already has.</p>"
        f"<p><b>Remember:</b> new risk means a new {rE} for the project only. The price without the project keeps the old one. {DESIMALER}</p>")
    hj = hjelp3(
        "The project changes the risk. You must value the firm with and without it, each with its own required return.",
        f"Without: {E0}/{rE} at the old rate. With: {E0}(1 + g) × payout ratio/({rE} − g) at the new rate. Change = with − without.",
        "<p><b>Step 1: the firm as it is.</b> A perpetuity of today's earnings, discounted at the old rate.</p>"
        "<p><b>Step 2: the firm with the project.</b> Gordon's formula with the payout ratio, the growth and the new rate.</p>"
        "<p><b>Step 3: the change.</b></p>"
        "<p><b>Watch out:</b> there are two slips here. One is to forget that the new risk raises the rate. The other is to use the new "
        "rate for the firm without the project too.</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 2, abs_=0.6), kort, full, tall=_kr(abs_=0.05), hjelp=hj)


@familie("aksje-valg", tema="aksje", antall=10, tittel="Choose between projects by share price",
         hjelp=hjelp3(
             "Shareholders want the highest share price. Work it out for each choice, also for doing nothing.",
             f"No project: {E0}/{rE}. Constant growth: {E0}(1 + g) × payout ratio/({rE} − g). No dividends for T years: "
             f"D<sub>T+1</sub>/({rE} − g)/(1 + {rE})<sup>T</sup>.",
             "<p><b>Step 1: the price if nothing changes.</b> Everything is paid out and nothing grows.</p>"
             "<p><b>Step 2: the project with constant growth.</b> Gordon's formula with growth from year 1.</p>"
             "<p><b>Step 3: the project that starts without dividends.</b> Bring earnings forward, find the first dividend, value it one year "
             "earlier and discount to today.</p>"
             "<p><b>Step 4: pick the highest price.</b></p>"
             "<p><b>Watch out:</b> doing nothing is also a choice. If both projects give a lower price than that, the best answer is no "
             "project.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_valg_nei, _valg_en, _valg_risiko, _valg_en, _valg_ingen, _valg_en, _valg_ja, _valg_nei, _valg_ja,
                               _valg_to]))


# ---------------------------------------------------------------------------
# aksje-avslutt · Kursen når prosjektet avsluttes (våren 2023 Q3e, våren 2025 Q2e, høsten 2024, høsten 2026 P4c)
# ---------------------------------------------------------------------------
def _stoppregel(T):
    return (f"Stopping means that the dividend in year {T} is paid as planned. From year {T + 1} on the firm invests nothing, pays out all "
            f"its earnings and does not grow.")


def _avslutt_ut(r, faser, slutt):
    """faser: fasene fram til stoppet. slutt: (d, g) i den siste planfasen, som aldri blir noe av."""
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    e0 = r.choice([4, 6, 7, 9, 11, 12, 14, 15])
    k = r.choice([0.09, 0.10, 0.11, 0.12, 0.125])
    d9, g9 = slutt
    roe9 = g9 / (1 - d9)
    if any(abs(g - k) < 0.012 for _, _, g in faser) or roe9 > k - 0.02:
        raise Avvis("vekst for nær r_E, eller siste fase er for god")
    T = sum(n for n, _, _ in faser)
    p, bl = _verdi(e0, k, faser + [(None, 1.0, 0.0)])
    plan = _pris(e0, k, faser + [(None, d9, g9)])
    if not 20 < p < 300 or p / plan < 1.03:
        raise Avvis("urimelig kurs")
    betaler = [b for b in bl if b["d"] > 0]
    _summerer([b["pv"] for b in betaler], p)
    s = bl[-1]
    q = (f"<p>{X} has equity only. It has just reported earnings of {_m(e0, v)} per share and paid out all of it. Shareholders require "
         f"{_p(k)}. The firm now starts a project with this plan:</p>{_planliste(faser + [(None, d9, g9)])}<p>{AAR1}</p><p>The firm stops the "
         f"project for good at the end of year {T}. {_stoppregel(T)} The market knows this today.</p><p>What is the share price today, right "
         f"after the dividend?</p>")
    feller = _fase_feller(bl, k, v, INGEN_AAR1)
    feller.insert(0, (_b(p - s["pv"] + s["pv"] * d9, v), f"Kept the plan's payout ratio of {_p(d9)} after the stop. When nothing is invested "
                      "any more, the firm pays out everything.", p - s["pv"] + s["pv"] * d9))
    feller.append((_b(p - s["pv"] + s["pv"] * (1 + g9), v), f"Let earnings grow by {_p(g9)} in year {T + 1}. A firm that has stopped investing "
                   "does not grow.", p - s["pv"] + s["pv"] * (1 + g9)))
    feller.append((_b(plan, v), f"This is the price if the project runs for ever. The firm stops at the end of year {T}.", plan))
    x = p - s["pv"] + e0 / k / (1 + k) ** T
    feller.append((_b(x, v), "Went back to today's earnings after the stop. The firm keeps the earnings it has built up.", x))
    steg, nr = _steg(bl, e0, k, 1)
    sum_ = " + ".join(_t(b["pv"]) for b in betaler)
    ET = s["Em"]
    kort = (f"<p><b>{_b(p, v)}.</b> After the stop the dividend is E<sub>{T}</sub> = {_t(ET)} every year: {_t(ET)}/{_p(k)} = {_t(s['V'])} at the "
            f"end of year {T}, worth {_t(s['pv'])} today."
            + (f" Add {_t(p - s['pv'])} for the dividends before the stop." if len(betaler) > 1 else "") + "</p>")
    full = (
        f"<p><b>What the stop does.</b> Up to year {T} everything goes as planned. After that the firm has no use for its earnings, so "
        f"shareholders receive all of them. The plan's last line, a payout of {_p(d9)} and growth of {_p(g9)}, never happens.</p>{steg}"
        + (f"<p><b>Step {nr}: add.</b> {sum_} = <b>{_b(p, v)}</b>.</p>" if len(betaler) > 1 else
           f"<p>The share price is <b>{_b(p, v)}</b>.</p>")
        + f"<p><b>Why stop then?</b> In the last phase ROE would be {_p(g9)}/{_p(1 - d9)} = {_p2(roe9)}, below the required {_p(k)}. Without the "
        f"stop the share would be worth {_t(plan)}. Stopping is worth {_t(p - plan)} per share today.</p>"
        f"<p><b>Remember:</b> after the stop the dividend is the last year's earnings, all of them, with no more growth. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 1), kort, full, tall=_kr(v))


def _avslutt_slutt(r):
    return r.choice([(0.40, 0.03), (0.40, 0.04), (0.50, 0.02), (0.50, 0.03), (0.50, 0.04), (0.60, 0.02), (0.60, 0.03), (0.70, 0.02)])


def _avslutt_null(r):
    return _avslutt_ut(r, [(r.choice([3, 4, 5, 6, 7]), 0.0, r.choice([0.14, 0.15, 0.16, 0.18, 0.20]))], _avslutt_slutt(r))


def _avslutt_betaler(r):
    return _avslutt_ut(r, [(r.choice([4, 5, 6, 8]), r.choice([0.20, 0.25, 0.30, 0.40]), r.choice([0.13, 0.14, 0.15, 0.16, 0.18]))],
                       _avslutt_slutt(r))


def _avslutt_to(r):
    g = r.choice([0.13, 0.14, 0.15, 0.16])
    return _avslutt_ut(r, [(r.choice([2, 3, 4]), 0.0, g), (r.choice([2, 3, 4]), r.choice([0.30, 0.35, 0.40, 0.45]), g)],
                       _avslutt_slutt(r))


@familie("aksje-avslutt", tema="aksje", antall=9, tittel="Share price when the project is stopped",
         hjelp=hjelp3(
             "The firm follows the plan for some years and then stops investing. You need the dividends before the stop and the perpetuity "
             "after it.",
             f"After a stop at the end of year T: D<sub>T+1</sub> = E<sub>T</sub> for ever, worth E<sub>T</sub>/{rE} at the end of year T. Divide "
             f"by (1 + {rE})<sup>T</sup>.",
             "<p><b>Step 1: follow the plan to the stop.</b> Let earnings grow from year 1 to the last year of the project. Value the dividends "
             "that are paid on the way, if any.</p>"
             "<p><b>Step 2: after the stop.</b> Payout is 100% and growth is 0. The yearly dividend is the earnings of the last project "
             "year.</p>"
             "<p><b>Step 3: value the perpetuity</b> at the end of the last project year and discount to today.</p>"
             "<p><b>Step 4: add.</b></p>"
             "<p><b>Watch out:</b> the last line of the plan is there to tempt you. Neither its payout ratio nor its growth applies after a "
             "stop.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_avslutt_null, _avslutt_null, _avslutt_betaler, _avslutt_to, _avslutt_to, _avslutt_betaler,
                               _avslutt_null]))


# ---------------------------------------------------------------------------
# aksje-stopp · Hva retten til å avslutte er verdt (høsten 2024, våren 2025 Q2e)
# ---------------------------------------------------------------------------
_STOPP_HJELP = hjelp3(
    "The right to stop is an option. It is worth the difference between the best the firm can do with it and what it gets without it.",
    f"Price if the firm stops after year T: the dividends to year T plus E<sub>T</sub>/{rE}, discounted T years. Value of the right = the "
    "higher of 0 and stop price − full plan price.",
    "<p><b>Step 1: earnings in the last year before the stop.</b> Let them grow with the plan, from year 1.</p>"
    "<p><b>Step 2: the price if the firm stops.</b> After the stop all earnings are paid out and nothing grows.</p>"
    "<p><b>Step 3: compare</b> with the price if the plan is carried out in full.</p>"
    "<p><b>Step 4: use the right only if it pays.</b></p>"
    "<p><b>Watch out:</b> stopping gives up everything that comes later, also a good last phase. If stopping lowers the price, the firm does "
    "not stop.</p>")


def _stopp_siste(r):
    X, v = r.choice(SELSKAP), "NOK"
    e0 = r.choice([4, 6, 7, 9, 11, 12, 14])
    k = r.choice([0.09, 0.10, 0.11, 0.12])
    T = r.choice([3, 4, 5, 6])
    g1 = r.choice([0.14, 0.15, 0.16, 0.18, 0.20])
    d2, roe2 = r.choice([0.40, 0.50, 0.60]), r.choice([0.04, 0.05, 0.06, 0.07])
    g2 = roe2 * (1 - d2)
    if k - roe2 < 0.025:
        raise Avvis("siste fase er for god")
    C = _pris(e0, k, [(T, 0.0, g1), (None, d2, g2)])
    S, bl = _verdi(e0, k, [(T, 0.0, g1), (None, 1.0, 0.0)])
    svar = S - C
    if svar < 3 or S > 280:
        raise Avvis("retten er verdt for lite")
    _summerer([C, svar], S)
    ET = bl[-1]["Em"]
    q = (f"<p>{X} has equity only and has just reported earnings of {_m(e0)} per share, all paid out. Shareholders require {_p(k)}. A new project "
         f"pays no dividends in years 1 to {T} while earnings grow by {_p(g1)} a year. From year {T + 1} on the payout ratio is {_p(d2)} and ROE "
         f"on the rest is only {_p(roe2)}, for ever. {AAR1} If the project is carried out in full, the share is worth {_b(C)} today.</p>"
         f"<p>Now the firm gets the right to stop the project for good at the end of year {T}. {_stoppregel(T)}</p><p>How much does this right add "
         f"to the share price today?</p>")
    feller = [
        (_b(S), "This is the share price with the right to stop. The question asks what the right adds.", S),
        (_b(S / (1 + k) - C), f"Discounted the value after the stop {T + 1} years. The perpetuity formula gives the value at the end of "
         f"year {T}.", S / (1 + k) - C),
        (_b(S - e0 / k), "Compared with a firm that never starts the project. The right must be measured against the project without the "
         "right.", S - e0 / k),
        (_b(S * (1 + g2) - C), f"Let earnings grow in year {T + 1} although the firm has stopped investing.", S * (1 + g2) - C),
        (_b(S * d2 - C), f"Kept the payout ratio of {_p(d2)} after the stop. Then everything is paid out.", S * d2 - C),
    ]
    kort = (f"<p><b>{_b(svar)}.</b> E<sub>{T}</sub> = {_a(e0)} × {_f(g1)}{_pot(T)} = {_t(ET)}. If the firm stops, the share is worth "
            f"{_t(ET)}/{_p(k)}/{_f(k)}{_pot(T)} = {_t(S)}. The right adds {_t(S)} − {_t(C)} = {_t(svar)}.</p>")
    full = (
        f"<p><b>An option on the firm's own project.</b> With the right the firm can choose at the end of year {T}: go on, or stop and pay out "
        f"everything. It chooses what is best. The right is worth the difference from having to go on.</p>"
        f"<p><b>Step 1: earnings in year {T}.</b> {_a(e0)} × {_f(g1)}{_pot(T)} = {_t(ET)}.</p>"
        f"<p><b>Step 2: the price if the firm stops.</b> From year {T + 1} shareholders receive {_t(ET)} every year. Value at the end of year "
        f"{T}: {_t(ET)}/{_p(k)} = {_t(bl[-1]['V'])}. Today: {_t(bl[-1]['V'])}/{_f(k)}{_pot(T)} = {_t(S)}.</p>"
        f"<p><b>Step 3: compare.</b> {_t(S)} − {_t(C)} = <b>{_b(svar)}</b>. Stopping is better, so the right is used and has value.</p>"
        f"<p><b>Why it has value.</b> The last phase earns a ROE of {_p(roe2)} while shareholders require {_p(k)}. Each krone kept in that phase "
        f"loses value. The right lets the firm keep the good years and skip the bad ones.</p>"
        f"<p><b>Remember:</b> the right to stop has value when a phase with ROE below {rE} comes last. {DESIMALER}</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 1, abs_=0.6), kort, full, tall=_kr(abs_=0.05), hjelp=_STOPP_HJELP)


def _stopp_forskjell(r):
    """Kursen uten retten er ikke gitt. Planene er like til år T, så bare verdien etterpå teller."""
    X, v = r.choice(SELSKAP), "NOK"
    e0 = r.choice([5, 6, 8, 9, 11, 12, 15])
    k = r.choice([0.09, 0.10, 0.11, 0.12, 0.125])
    T = r.choice([2, 3, 4, 5])
    d1, g1 = r.choice([0.20, 0.25, 0.30, 0.40]), r.choice([0.12, 0.14, 0.15, 0.16])
    d2, g2 = r.choice([(0.40, 0.03), (0.50, 0.02), (0.50, 0.025), (0.50, 0.03), (0.60, 0.02)])
    if g2 / (1 - d2) > k - 0.03 or g1 / (1 - d1) < k + 0.02 or g1 / (1 - d1) > 0.26:
        raise Avvis("fasene er ikke klart gode og dårlige")
    ET = e0 * (1 + g1) ** T
    Vs, Vc = ET / k, ET * (1 + g2) * d2 / (k - g2)
    svar = (Vs - Vc) / (1 + k) ** T
    if svar < 3 or Vs > 320:
        raise Avvis("retten er verdt for lite")
    _summerer([Vc, Vs - Vc], Vs)
    q = (f"<p>{X} has equity only and has just reported earnings of {_m(e0)} per share. Shareholders require {_p(k)}. A project gives this "
         f"plan:</p>{_plantabell([(T, d1, g1), (None, d2, g2)])}<p>{AAR1}</p><p>The firm can stop the project for good at the end of year {T}. "
         f"{_stoppregel(T)}</p><p>How much is the right to stop worth per share today?</p>")
    feller = [
        (_b(Vs - Vc), f"This is the gain measured at the end of year {T}. It must be discounted to today.", Vs - Vc),
        (_b((Vs - Vc) / (1 + k) ** (T + 1)), f"Discounted {T + 1} years. Both perpetuities are valued one year before their first dividend, at "
         f"the end of year {T}.", (Vs - Vc) / (1 + k) ** (T + 1)),
        (_b((Vs - Vc / (1 + g2)) / (1 + k) ** T), f"Forgot that earnings grow in year {T + 1} if the project goes on.",
         (Vs - Vc / (1 + g2)) / (1 + k) ** T),
        (_b(Vs / (1 + k) ** T), "This is today's value of the dividends after the stop. You must subtract what the firm would have had by going "
         "on.", Vs / (1 + k) ** T),
        (_b(svar / (1 + g1)), "Used today's earnings as year 1 earnings. Earnings grow already in year 1.", svar / (1 + g1)),
    ]
    kort = (f"<p><b>{_b(svar)}.</b> The two choices are equal up to year {T}. At the end of year {T}, with E<sub>{T}</sub> = {_t(ET)}: stop gives "
            f"{_t(ET)}/{_p(k)} = {_t(Vs)}, going on gives {_t(Vc)}. The difference {_t(Vs - Vc)} is worth {_t(svar)} today.</p>")
    full = (
        f"<p><b>Look only at what differs.</b> The dividends in years 1 to {T} are the same whether the firm stops or not. So you do not need them. "
        f"Compare the two futures at the end of year {T}.</p>"
        f"<p><b>Step 1: earnings in year {T}.</b> {_a(e0)} × {_f(g1)}{_pot(T)} = {_t(ET)}.</p>"
        f"<p><b>Step 2: stop.</b> Everything is paid out and nothing grows: {_t(ET)}/{_p(k)} = {_t(Vs)}.</p>"
        f"<p><b>Step 3: go on.</b> D<sub>{T + 1}</sub> = {_t(ET)} × {_f(g2)} × {_p(d2)} = {_t(ET * (1 + g2) * d2)}. Value: "
        f"{_t(ET * (1 + g2) * d2)}/({_p(k)} − {_p(g2)}) = {_t(Vc)}.</p>"
        f"<p><b>Step 4: difference and discounting.</b> {_t(Vs)} − {_t(Vc)} = {_t(Vs - Vc)}. Today: {_t(Vs - Vc)}/{_f(k)}{_pot(T)} = "
        f"<b>{_b(svar)}</b>.</p>"
        f"<p><b>Check the sign.</b> ROE in the last phase is {_p(g2)}/{_p(1 - d2)} = {_p2(g2 / (1 - d2))}, below {_p(k)}. So stopping should be the "
        f"better choice. It is.</p>"
        f"<p><b>Remember:</b> an option is worth the difference it makes. Everything that is equal in both cases can be left out. "
        f"{DESIMALER}</p>")
    hj = hjelp3(
        "The right to stop is an option. The dividends before the stop are the same either way, so look only at what comes after it.",
        f"At the end of year T: stop gives E<sub>T</sub>/{rE}. Going on gives E<sub>T</sub>(1 + g) × payout ratio/({rE} − g). Discount the "
        "difference T years.",
        "<p><b>Step 1: earnings in the last year before the choice.</b> Let them grow from year 1.</p>"
        "<p><b>Step 2: value both futures at that date.</b> Stop: everything is paid out, no growth. Go on: Gordon's formula with the last line of "
        "the plan.</p>"
        "<p><b>Step 3: take the difference</b> and discount it to today.</p>"
        "<p><b>Watch out:</b> if going on is worth more, the right has no value. It is never negative, because the firm can leave it "
        "unused.</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 1, abs_=0.2), kort, full, tall=_kr(abs_=0.02), hjelp=hj)


def _stopp_midt(r, null):
    """Dårlig midtfase, men god siste fase. null=True: planen er best, så retten er verdiløs (høsten 2024, prosjekt IV)."""
    X, v = r.choice(SELSKAP), "NOK"
    e0 = r.choice([4, 6, 7, 9, 11, 12])
    k = r.choice([0.09, 0.10, 0.11, 0.12])
    T, n2 = r.choice([3, 4, 5]), r.choice([2, 3, 4])
    g1 = r.choice([0.14, 0.15, 0.16, 0.18])
    d2, roe2 = r.choice([0.30, 0.40, 0.50]), r.choice([0.04, 0.05, 0.06])
    d3, roe3 = r.choice([0.50, 0.60]), r.choice([0.125, 0.13, 0.14, 0.15])
    g2, g3 = roe2 * (1 - d2), roe3 * (1 - d3)
    if k - roe2 < 0.03 or roe3 - k < 0.01 or k - g3 < 0.035:
        raise Avvis("fasene er ikke klart gode og dårlige")
    faser = [(T, 0.0, g1), (n2, d2, g2), (None, d3, g3)]
    C = _pris(e0, k, faser)
    S, bl = _verdi(e0, k, [(T, 0.0, g1), (None, 1.0, 0.0)])
    ET = bl[-1]["Em"]
    if S > 280 or abs(S - C) < 2.5 or (S < C) != null:
        raise Avvis("feil fortegn eller for liten forskjell")
    svar = 0.0 if null else S - C
    _summerer([min(S, C), abs(S - C)], max(S, C))
    q = (f"<p>{X} has equity only and has just reported earnings of {_m(e0)} per share, all paid out. Shareholders require {_p(k)}. A project gives "
         f"this plan:</p>{_plantabell([(T, 0.0, g1), (n2, d2, roe2), (None, d3, roe3)], 'ROE on what is reinvested')}<p>{AAR1} If the project is "
         f"carried out in full, the share is worth {_b(C)} today.</p><p>The firm can stop the project for good, but only at the end of year {T}. "
         f"{_stoppregel(T)}</p><p>How much is this right worth per share today?</p>")
    feller = [
        (_b(C - S), "This is what the firm would lose or gain by going on, not the value of a right to stop.", C - S),
        (_b(S - C), "Assumed that the right must be used. If stopping lowers the price, the firm leaves the right unused.", S - C),
        (_b(S), "This is the share price if the firm stops. The question asks what the right to do so is worth.", S),
        (_b(S - e0 / k), "Compared stopping with never starting the project. The right must be measured against carrying out the plan.",
         S - e0 / k),
        (_b(C - e0 / k), "This is what the project adds to the price without the right to stop.", C - e0 / k),
        (_b(S / (1 + k) - C), f"Discounted the value after the stop {T + 1} years. The perpetuity formula gives the value at the end of year {T}.",
         S / (1 + k) - C),
    ]
    if not null:
        feller = [f for i, f in enumerate(feller) if i != 1] + [
            (_b(0.0), "Looked only at the good last phase. The bad years before it cost more than the last phase gives back.", 0.0)]
    hva = (f"Stopping gives {_t(S)}, going on gives {_t(C)}. " + ("The firm goes on, so the right is not used and has no value." if null else
                                                                "The firm stops, so the right is used."))
    kort = (f"<p><b>{_b(svar)}.</b> E<sub>{T}</sub> = {_t(ET)}, so the share is worth {_t(ET)}/{_p(k)}/{_f(k)}{_pot(T)} = {_t(S)} if the firm "
            f"stops. {hva}</p>")
    full = (
        f"<p><b>A bad middle is not enough.</b> In years {T + 1} to {T + n2} ROE is {_p(roe2)}, below the required {_p(k)}. That speaks for stopping. "
        f"But a stop is final, so the firm also gives up the last phase, where ROE is {_p(roe3)}. You must compare the two prices.</p>"
        f"<p><b>Step 1: earnings in year {T}.</b> {_a(e0)} × {_f(g1)}{_pot(T)} = {_t(ET)}.</p>"
        f"<p><b>Step 2: the price if the firm stops.</b> {_t(ET)}/{_p(k)} = {_t(bl[-1]['V'])} at the end of year {T}. Today: "
        f"{_t(bl[-1]['V'])}/{_f(k)}{_pot(T)} = {_t(S)}.</p>"
        f"<p><b>Step 3: compare.</b> The full plan is worth {_t(C)}. "
        + (f"Stopping would cost shareholders {_t(C - S)} per share. The firm does not do that, so the right adds <b>{_b(0.0)}</b>.</p>" if null
           else f"Stopping is better by {_t(S)} − {_t(C)} = <b>{_b(svar)}</b>.</p>")
        + "<p><b>Why it cannot be negative.</b> A right is not a duty. The holder compares and leaves it unused when it does not pay. The lowest "
        "possible value is therefore zero.</p>"
        f"<p><b>Remember:</b> stopping gives up everything that comes later. "
        + ("Here the good last phase makes up for the bad years." if null else "Here the bad years cost more than the last phase gives back.")
        + f" {DESIMALER}</p>")
    return sporsmal(q, [R(_b(svar), svar)] + _velg(r, svar, feller, 0, abs_=0.6), kort, full, tall=_kr(abs_=0.05), hjelp=_STOPP_HJELP)


def _stopp_verdilos(r):
    return _stopp_midt(r, True)


def _stopp_verdifull(r):
    return _stopp_midt(r, False)


@familie("aksje-stopp", tema="aksje", antall=8, tittel="What the right to stop a project is worth", hjelp=_STOPP_HJELP)
def _(r):
    return _trekk(r, r.choice([_stopp_forskjell, _stopp_verdilos, _stopp_siste, _stopp_forskjell, _stopp_verdifull]))


# ---------------------------------------------------------------------------
# aksje-tocapm · CAPM og Gordon sammen (høsten 2026 P4d, høsten 2020)
# ---------------------------------------------------------------------------
# (gX, gY, D0X/D0Y, βX/βY, rf, premie, βY). Betaene går opp med to desimaler.
_TOAKSJER = {
    "beta": [(0.03, 0.04, 2, 1.5, 0.03, 0.04), (0.04, 0.02, 1.2, 1.6, 0.04, 0.05), (0.03, 0.02, 1.2, 1.8, 0.025, 0.04),
             (0.04, 0.02, 1.25, 2.5, 0.04, 0.04)],
    "krav": [(0.05, 0.02, 1.4, 2.5, 0.03, 0.05), (0.04, 0.03, 1.2, 1.6, 0.04, 0.06), (0.03, 0.04, 2, 1.5, 0.04, 0.04)],
    "utbytte": [(0.04, 0.03, 1.5, 2, 0.04, 0.06), (0.05, 0.04, 1.6, 2, 0.04, 0.05), (0.05, 0.04, 2, 2.5, 0.04, 0.04)],
}
_X, _Y = "<sub>X</sub>", "<sub>Y</sub>"


def _k(x):
    """Forholdstall i kortest form: 2, 1.5, 1.25."""
    return _t(x, 0 if heltall(x) else 1 if heltall(x * 10) else 2)


def _ganger(x):
    return "twice" if x == 2 else f"{_k(x)} times"


def _n5(x):
    """Mellomregning med fem desimaler, og «0» når tallet er null."""
    return "0" if abs(x) < 1e-12 else _t(x, 5)


def _tocapm_beta_y(gx, gy, k, m, rf, M):
    """Løs (rf + mβM − gX)/(1 + gX) = k(rf + βM − gY)/(1 + gY) for β."""
    a1, b1 = (rf - gx) / (1 + gx), m * M / (1 + gx)
    a2, b2 = k * (rf - gy) / (1 + gy), k * M / (1 + gy)
    return (a2 - a1) / (b1 - b2), (a1, b1, a2, b2)


def _tocapm_forhold(r, hva):
    """hva: «beta» for Y, «krav» for X eller neste års «utbytte» i X."""
    p = r.choice([80, 90, 125, 140, 150, 160, 180, 200, 240, 250])
    gx, gy, k, m, rf, M = r.choice(_TOAKSJER[hva])
    by, (a1, b1, a2, b2) = _tocapm_beta_y(gx, gy, k, m, rf, M)
    bx = m * by
    rx, ry = rf + bx * M, rf + by * M

    def mal(b):
        """Det oppgaven spør om, regnet med en (gal) beta for Y."""
        return {"beta": b, "krav": rf + m * b * M, "utbytte": p * (rf + m * b * M - gx)}[hva]

    def gyldig(b):
        return 0.1 < b < 4 and rf + m * b * M - gx > 0.005

    vis = {"beta": lambda x: _t(x, 3), "krav": _p2, "utbytte": _b}[hva]
    svar = mal(by)
    q = (f"<p>Firm X and firm Y both have a share price of {_m(p)} right after this year's dividend. The dividend grows by {_p(gx)} a year "
         f"for ever in X and by {_p(gy)} in Y. The dividend X has just paid is {_ganger(k)} the dividend Y has just paid. The beta of X is "
         f"{_ganger(m)} the beta of Y. The risk-free rate is {_p(rf)} and the market risk premium is {_p(M)}. The CAPM and the "
         f"constant-growth dividend model hold for both.</p><p>"
         + {"beta": "What is the beta of Y?", "krav": "What return do shareholders of X require?",
            "utbytte": "What dividend will X pay one year from now?"}[hva] + "</p>")
    feller = []
    bA = (k * (rf - gy) - (rf - gx)) / (m * M - k * M) if abs(m - k) > 1e-9 else -1
    if gyldig(bA):
        feller.append((vis(mal(bA)), "Used the ratio on next year's dividends. The text compares the dividends just paid, so you must take out one "
                       "year of growth in each firm.", mal(bA)))
    if hva == "beta":
        feller.append((vis(bx), "This is the beta of X.", bx))
    elif hva == "krav":
        feller.append((_p2(ry), "This is the required return in Y.", ry))
    else:
        d0x = p * (rx - gx) / (1 + gx)
        feller += [(_b(d0x), "This is the dividend X has just paid. Next year's dividend has grown once.", d0x),
                   (_b(p * (ry - gy)), "This is next year's dividend in Y.", p * (ry - gy))]
    bC = _tocapm_beta_y(gx, gy, 1 / k, m, rf, M)[0]
    if gyldig(bC):
        feller.append((vis(mal(bC)), "Turned the dividend ratio upside down. X is the one that paid the most.", mal(bC)))
    bD = rf * (k - 1) / (M * (m - k)) if m > k else -1
    if gyldig(bD):
        x = p * (rf + m * bD * M) if hva == "utbytte" else mal(bD)
        feller.append((vis(x), "Left out growth, as if the required return were the dividend yield alone.", x))
    # Bare når β er svaret: i r_X og D1 går premien ut igjen, så samme feil hele veien gir riktig tall.
    if hva == "beta" and M - rf > 0.012 and gyldig(by * M / (M - rf)):
        b = by * M / (M - rf)
        feller.append((vis(b), "Subtracted the risk-free rate from the premium. The premium is already the return in excess of the risk-free rate.", b))
    b = by * M / (M + rf)
    if hva == "beta":
        feller.append((vis(b), "Multiplied beta by the whole market return. The CAPM multiplies beta by the premium.", b))
    if hva == "beta" and gyldig(by / m):
        feller.append((vis(by / m), f"Took the β in your equation to be the beta of X and divided by {_k(m)} to get Y. It is already the beta of Y.", by / m))
    elif hva == "utbytte" and gyldig(by / m):
        feller.append((vis(mal(by / m)), f"Used the beta of Y for firm X. The beta of X is {_ganger(m)} as high.", mal(by / m)))
    d0x, d0y = p * (rx - gx) / (1 + gx), p * (ry - gy) / (1 + gy)
    enhet = {"beta": f"β{_Y} = {_t(by, 3)}", "krav": f"{_p2(rx)}", "utbytte": f"{_b(svar)}"}[hva]
    kort = (f"<p><b>{enhet}.</b> From each price: D<sub>0</sub>/P<sub>0</sub> = ({rE} − g)/(1 + g). Set X equal to {_k(k)} × "
            f"Y and put in the CAPM: β{_Y} = {_t(by, 3)}, so {rE} is {_p2(rx)} in X and {_p2(ry)} in Y"
            + (f". Then D<sub>1</sub> = {_a(p)} × ({_p2(rx)} − {_p(gx)}) = {_t(svar)}" if hva == "utbytte" else "") + ".</p>")
    full = (
        f"<p><b>Two models, one unknown.</b> The dividend model turns each price into a required return. The CAPM turns each required return into "
        f"a beta. The two ratios in the text tie the firms together, so only one unknown is left: β{_Y}, written β below.</p>"
        f"<p><b>Step 1: dividend just paid.</b> P<sub>0</sub> = D<sub>0</sub>(1 + g)/({rE} − g) gives D<sub>0</sub>/P<sub>0</sub> = ({rE} − g)/(1 + "
        f"g).</p>"
        f"<p><b>Step 2: use the dividend ratio.</b> The prices are equal, so ({rE}{_X} − {_p(gx)})/{_f(gx)} = {_k(k)} × "
        f"({rE}{_Y} − {_p(gy)})/{_f(gy)}.</p>"
        f"<p><b>Step 3: put in the CAPM.</b> {rE}{_Y} = {_p(rf)} + {_p(M)} × β and {rE}{_X} = {_p(rf)} + {_p(m * M)} × β. The left side becomes "
        f"{_n5(a1)} + {_n5(b1)}β and the right side {_n5(a2)} + {_n5(b2)}β.</p>"
        f"<p><b>Step 4: solve.</b> β = ({_n5(a2)} − {_n5(a1) if a1 >= 0 else '(' + _n5(a1) + ')'})/({_n5(b1)} − {_n5(b2)}) = "
        f"{_t(by, 3)}. So β{_X} = {_t(bx, 3)}, {rE}{_X} = {_p2(rx)} and {rE}{_Y} = {_p2(ry)}.</p>"
        f"<p><b>Check with dividends.</b> X has just paid {_a(p)} × ({_p2(rx)} − {_p(gx)})/{_f(gx)} = {_t(d0x)} and Y {_t(d0y)}. The ratio is "
        f"{_t(d0x / d0y, 2)}, as it should be."
        + (f" Next year X pays {_t(d0x)} × {_f(gx)} = <b>{_b(svar)}</b>." if hva == "utbytte" else f" The answer is <b>{enhet}</b>.") + "</p>"
        f"<p><b>Remember:</b> dividends just paid need one year of growth before they enter Gordon's formula. {DESIMALER}</p>")
    hj = hjelp3(
        "Each price tells you a required return and each required return tells you a beta. Write everything with the beta of Y as the only "
        "unknown.",
        f"{P0} = {D0}(1 + g)/({rE} − g) for each firm. {rE} = r<sub>f</sub> + β × market risk premium. The text gives you the ratio between the two "
        f"dividends and between the two betas.",
        f"<p><b>Step 1: solve Gordon for the dividend just paid.</b> {D0} = {P0}({rE} − g)/(1 + g). Do it for both firms.</p>"
        "<p><b>Step 2: use the dividend ratio.</b> The prices are equal, so they drop out.</p>"
        "<p><b>Step 3: replace each required return</b> with the CAPM. Write the beta of X as its multiple of the beta of Y.</p>"
        "<p><b>Step 4: solve for the beta of Y.</b> It is one equation with one unknown. Then find what the question asks for.</p>"
        "<p><b>Watch out:</b> the ratio is between dividends just paid, not between next year's.</p>")
    tol = {"beta": tallsvar(rel=0.002, abs=0.0011), "krav": _prosentsvar(), "utbytte": _kr()}[hva]
    return sporsmal(q, [R(vis(svar), svar)] + _velg(r, svar, feller, 2), kort, full, tall=tol, hjelp=hj)


def _tocapm_betaY(r):
    return _tocapm_forhold(r, "beta")


def _tocapm_kravX(r):
    return _tocapm_forhold(r, "krav")


def _tocapm_utbytteX(r):
    return _tocapm_forhold(r, "utbytte")


def _tocapm_frakurs(r):
    """Fra kurs til r_E til beta for én aksje."""
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    d0, g = r.choice([2, 3, 4, 5, 6, 7, 8, 9]), r.choice([0.02, 0.03, 0.04, 0.05])
    rf, M = r.choice([0.02, 0.025, 0.03, 0.035, 0.04]), r.choice([0.04, 0.05, 0.06])
    beta = r.choice([0.7, 0.75, 0.8, 0.9, 1.1, 1.2, 1.25, 1.3, 1.4, 1.5, 1.6])
    marked = r.random() < 0.5
    k = rf + beta * M
    d1 = d0 * (1 + g)
    p = d1 / (k - g) if k - g > 0.025 else 0
    if not 30 < p < 260 or not heltall(p * 2):
        raise Avvis("kursen blir ikke pen")
    y0 = d0 / p + g
    q = (f"<p>The share of {X} costs {_m(p, v)} right after a dividend of {_m(d0, v)}. The dividend grows by {_p(g)} a year for ever, starting with "
         f"next year's payment. The risk-free rate is {_p(rf)} and the "
         + (f"expected return on the market portfolio is {_p(rf + M)}." if marked else f"market risk premium is {_p(M)}.")
         + " The CAPM holds.</p><p>What beta does the share price imply?</p>")
    def b(x):
        return (x - rf) / M
    feller = [
        (_t(b(y0), 3), "Used the dividend just paid in the yield. Gordon's formula needs next year's dividend, which has grown once.", b(y0)),
        (_t(k / M, 3), "Divided the whole required return by the premium. Beta explains only the part above the risk-free rate.", k / M),
        (_t((k - rf) / (rf + M), 3), "Divided by the whole market return. Beta is measured against the premium, the market return minus the risk-free "
         "rate.", (k - rf) / (rf + M)),
    ]
    if d1 / p - rf > 0.006:
        feller.append((_t(b(d1 / p), 3), "Used the dividend yield as the required return and forgot growth.", b(d1 / p)))
    if not marked and M - rf > 0.009:
        feller.append((_t((k - rf) / (M - rf), 3), "Subtracted the risk-free rate from the premium. The premium is already the return above the "
                       "risk-free rate.", (k - rf) / (M - rf)))
    premie = f"({_p(rf + M)} − {_p(rf)})" if marked else _p(M)
    kort = (f"<p><b>{_t(beta, 3)}.</b> {rE} = {_a(d0)} × {_f(g)}/{_a(p)} + {_p(g)} = {_p2(k)}. From the CAPM: β = ({_p2(k)} − {_p(rf)})/{premie} = "
            f"{_t(beta, 3)}.</p>")
    full = (
        f"<p><b>Read the price backwards.</b> The price tells you which return shareholders require. The CAPM tells you which beta gives that "
        f"return.</p>"
        f"<p><b>Step 1: next year's dividend.</b> {D1} = {_a(d0)} × {_f(g)} = {_t(d1)}.</p>"
        f"<p><b>Step 2: required return.</b> {rE} = {D1}/{P0} + g = {_t(d1)}/{_a(p)} + {_p(g)} = {_p2(d1 / p)} + {_p(g)} = {_p2(k)}.</p>"
        f"<p><b>Step 3: beta.</b> {rE} = r<sub>f</sub> + β × premium, so β = ({_p2(k)} − {_p(rf)})/{premie} = {_p2(k - rf)}/{_p(M)} = "
        f"<b>{_t(beta, 3)}</b>.</p>"
        f"<p><b>Check forwards.</b> {_p(rf)} + {_t(beta, 2)} × {_p(M)} = {_p2(k)}. The price is then {_t(d1)}/({_p2(k)} − {_p(g)}) = {_t(p)}. It "
        f"matches.</p>"
        f"<p><b>What it means.</b> "
        + (f"A beta of {_t(beta, 2)} is above 1. The share moves more than the market, so shareholders require more than the {_p(rf + M)} the market "
           "gives." if beta > 1 else
           f"A beta of {_t(beta, 2)} is below 1. The share moves less than the market, so shareholders accept less than the {_p(rf + M)} the market "
           "gives.")
        + f"</p><p><b>Remember:</b> {rE} is the bridge between the two models. Gordon gives it from the price and the CAPM gives it from risk.</p>")
    hj = hjelp3(
        "The share price implies a required return. The CAPM links that return to beta.",
        f"Gordon backwards: {rE} = {D1}/{P0} + g. The CAPM backwards: β = ({rE} − r<sub>f</sub>)/(E(r<sub>M</sub>) − r<sub>f</sub>).",
        "<p><b>Step 1: next year's dividend.</b> Let the dividend just paid grow once.</p>"
        "<p><b>Step 2: the required return.</b> Dividend yield plus growth.</p>"
        "<p><b>Step 3: beta.</b> Take away the risk-free rate and divide by the market risk premium.</p>"
        "<p><b>Watch out:</b> are you given the premium or the whole return on the market? If it is the whole return, subtract the risk-free rate first. "
        "Test your answer by going back from beta to the price.</p>")
    return sporsmal(q, [R(_t(beta, 3), beta)] + _velg(r, beta, feller, 1), kort, full, tall=tallsvar(rel=0.002, abs=0.0011), hjelp=hj)


def _tocapm_andre(r):
    """Kursen på X gir premien, som gir kursen på Y."""
    rf, M = r.choice([0.02, 0.025, 0.03, 0.035, 0.04]), r.choice([0.045, 0.05, 0.055, 0.06])
    bx, by = r.choice([0.6, 0.7, 0.75, 0.8, 0.9, 1.1, 1.2, 1.25, 1.4, 1.5]), r.choice([0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.25, 1.4, 1.5])
    gx, gy = r.choice([0.02, 0.03, 0.04, 0.05]), r.choice([0.02, 0.03, 0.04])
    px, d0 = r.choice([80, 100, 125, 140, 150, 160, 180, 200, 250]), r.choice([3, 4, 5, 6, 7, 8, 9])
    rx, ry = rf + bx * M, rf + by * M
    d1x = px * (rx - gx)
    if abs(bx - by) < 0.25 or rx - gx < 0.025 or ry - gy < 0.035 or not heltall(d1x * 2):
        raise Avvis("tallene går ikke opp")
    p = d0 * (1 + gy) / (ry - gy)
    if p > 260:
        raise Avvis("kursen blir for høy")
    q = (f"<p>The CAPM and the constant-growth dividend model hold for two firms. The risk-free rate is {_p(rf)}.</p><ul><li>Firm X: beta "
         f"{_t(bx, 2)}, share price {_m(px)}, dividend next year {_m(d1x)}, dividend growth {_p(gx)} a year for ever.</li><li>Firm Y: beta "
         f"{_t(by, 2)}, dividend just paid {_m(d0)}, dividend growth {_p(gy)} a year for ever, starting with next year's dividend.</li></ul>"
         f"<p>What should the share of firm Y cost today?</p>")

    def pris(k, d=None):
        return (d0 * (1 + gy) if d is None else d) / (k - gy) if k - gy > 0.012 else float("nan")

    kand = [
        (pris(rx), "Used the required return in X for firm Y as well. Y has another beta, so its shareholders require another return."),
        (pris(ry, d0), "Used the dividend Y has just paid. Gordon's formula needs next year's dividend, which has grown once."),
        (pris(by / bx * rx), "Scaled the whole required return with beta. Only the part above the risk-free rate follows beta."),
        (pris(rf + by * rx / bx), f"Found the premium without subtracting the risk-free rate from the return in X."),
        (pris(rf + by * max(d1x / px - rf, -1) / bx), "Left out growth when you found the required return in X."),
        (pris(rf + by * (M - rf)), "Subtracted the risk-free rate from the premium. What you get from X is already the premium."),
    ]
    feller = [(_b(x), t, x) for x, t in kand if x == x and 0 < x < 900]
    kort = (f"<p><b>{_b(p)}.</b> X: {rE} = {_a(d1x)}/{_a(px)} + {_p(gx)} = {_p2(rx)}, so the premium is ({_p2(rx)} − {_p(rf)})/{_t(bx, 2)} = {_p2(M)}. "
            f"Y: {rE} = {_p(rf)} + {_t(by, 2)} × {_p2(M)} = {_p2(ry)} and {P0} = {_a(d0)} × {_f(gy)}/({_p2(ry)} − {_p(gy)}) = {_t(p)}.</p>")
    full = (
        f"<p><b>X tells you the price of risk.</b> You need the market risk premium to find the required return in Y. It is not given. But X has both a "
        f"price and a beta, so X reveals it.</p>"
        f"<p><b>Step 1: required return in X.</b> {rE} = {D1}/{P0} + g = {_a(d1x)}/{_a(px)} + {_p(gx)} = {_p2(rx)}.</p>"
        f"<p><b>Step 2: the premium.</b> {_p2(rx)} = {_p(rf)} + {_t(bx, 2)} × premium. The premium is {_p2(rx - rf)}/{_t(bx, 2)} = {_p2(M)}.</p>"
        f"<p><b>Step 3: required return in Y.</b> {_p(rf)} + {_t(by, 2)} × {_p2(M)} = {_p2(ry)}.</p>"
        f"<p><b>Step 4: price of Y.</b> {D1} = {_a(d0)} × {_f(gy)} = {_t(d0 * (1 + gy))}. {P0} = {_t(d0 * (1 + gy))}/({_p2(ry)} − {_p(gy)}) = "
        f"<b>{_b(p)}</b>.</p>"
        f"<p><b>Check the order.</b> Y has the {'higher' if by > bx else 'lower'} beta, so it must have the {'higher' if by > bx else 'lower'} required "
        f"return. {_p2(ry)} against {_p2(rx)} fits.</p>"
        f"<p><b>Remember:</b> the risk-free rate and the premium are the same for all shares. Beta, dividend and growth belong to each firm. "
        f"{DESIMALER}</p>")
    hj = hjelp3(
        "The market risk premium is missing. Firm X has a price and a beta, so you can find the premium there and use it on firm Y.",
        f"Gordon backwards: {rE} = {D1}/{P0} + g. The CAPM: {rE} = r<sub>f</sub> + β × premium. Then {P0} = {D1}/({rE} − g) for firm Y.",
        "<p><b>Step 1: required return in X.</b> Dividend yield plus growth.</p>"
        "<p><b>Step 2: the premium.</b> Subtract the risk-free rate and divide by the beta of X.</p>"
        "<p><b>Step 3: required return in Y.</b> The CAPM with the beta of Y.</p>"
        "<p><b>Step 4: the price of Y.</b> Let its dividend grow once, then use Gordon's formula.</p>"
        "<p><b>Watch out:</b> for X you are given next year's dividend, but for Y the one just paid.</p>")
    return sporsmal(q, [R(_b(p), p)] + _velg(r, p, feller, 1), kort, full, tall=_kr(), hjelp=hj)


@familie("aksje-tocapm", tema="aksje", antall=8, tittel="The CAPM and the dividend model together",
         hjelp=hjelp3(
             "The share price implies a required return. The CAPM links that return to beta. Use one model to feed the other.",
             f"{rE} = {D1}/{P0} + g and {rE} = r<sub>f</sub> + β(E(r<sub>M</sub>) − r<sub>f</sub>).",
             "<p><b>Step 1: list what you know</b> for each firm: price, dividend, growth and beta.</p>"
             "<p><b>Step 2: find the required return</b> where the price is known. It is the dividend yield plus growth.</p>"
             "<p><b>Step 3: use the CAPM</b> to go from required return to beta or premium, or the other way.</p>"
             "<p><b>Step 4: use the dividend model again</b> if the question asks for a price or a dividend.</p>"
             "<p><b>Watch out:</b> check for each firm whether the dividend is the one just paid or next year's.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_tocapm_betaY, _tocapm_frakurs, _tocapm_frakurs, _tocapm_kravX, _tocapm_andre, _tocapm_betaY,
                               _tocapm_utbytteX]))


# ---------------------------------------------------------------------------
# aksje-pe · P/E og P/B (lysbildene om multipler, formelarkets to P/B-formler)
# ---------------------------------------------------------------------------
_FORHOLD = tallsvar(rel=0.002, abs=0.0011)


def _x3(x):
    return _t(x, 3)


def _pe_plan(r):
    d = r.choice([0.30, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75])
    roe = r.choice([0.06, 0.08, 0.10, 0.12, 0.14, 0.15, 0.16, 0.18, 0.20])
    k = r.choice([0.08, 0.09, 0.10, 0.11, 0.12, 0.125])
    g = roe * (1 - d)
    if k - g < 0.025 or abs(roe - k) < 0.015 or not heltall(g * 1000):
        raise Avvis("ROE for nær r_E eller vekst for nær r_E")
    return d, roe, k, g


def _pe_e(r, neste):
    """P0/E1 (neste=True) eller P0/E0 fra utbytteandel, ROE og r_E."""
    d, roe, k, g = _pe_plan(r)
    X = r.choice(SELSKAP)
    b = 1 - d
    svar = d / (k - g) * (1 if neste else 1 + g)
    annen = d / (k - g) * (1 + g if neste else 1)
    navn = f"{P0}/{E1}" if neste else f"{P0}/{E0}"
    kept = r.random() < 0.5
    q = (f"<p>{X} has equity only. Every year it " + (f"reinvests {_p(b)} of its earnings and pays out the rest" if kept else
                                                    f"pays out {_p(d)} of its earnings and reinvests the rest")
         + f". The ROE on what is reinvested is {_p(roe)} for ever. Shareholders require {_p(k)}. "
         + ("" if neste else "Earnings grow already in year 1. ")
         + "</p><p>" + (f"What is the price-earnings ratio {navn}, today's share price over next year's earnings per share?" if neste else
                        f"What is the price-earnings ratio {navn}, today's share price over the earnings per share just reported?") + "</p>")
    q = q.replace(". </p>", ".</p>")
    ug = roe * d
    mult = 1 if neste else 1 + g
    feller = [
        (_x3(annen), (f"This is {P0}/{E0}. The question asks for the price over next year's earnings, which are higher." if neste else
                      f"This is {P0}/{E1}. The question asks for the price over the earnings just reported, which are lower."), annen),
        (_x3(1 / k), f"Used 1/{rE}. That is the P/E of a firm that does not grow, or that earns exactly what shareholders require.", 1 / k),
        (_x3(b / (k - g) * mult), "Put the part that is kept in the numerator. Shareholders receive the part that is paid out.",
         b / (k - g) * mult),
        (_x3(1 / (k - g) * mult), "Left out the payout ratio. The price is the value of dividends, not of all earnings.", 1 / (k - g) * mult),
    ]
    if k - ug > 0.02:
        feller.append((_x3(d / (k - ug) * (1 if neste else 1 + ug)), "Found growth as ROE times the payout ratio. Growth comes from what is kept.",
                       d / (k - ug) * (1 if neste else 1 + ug)))
    hvilke = "next year's" if neste else "today's"
    brok = f"{_p(d)}/({_p(k)} − {_p(g)})" if neste else f"{_p(d)} × {_f(g)}/({_p(k)} − {_p(g)})"
    kort = (f"<p><b>{_x3(svar)}.</b> g = {_p(roe)} × {_p(b)} = {_p(g)}. Divide Gordon's formula by "
            f"{hvilke} earnings: {navn} = {brok} = {_x3(svar)}.</p>")
    hoy = roe > k
    full = (
        f"<p><b>A price for one krone of earnings.</b> The P/E tells you how many kroner you pay for each krone of yearly earnings. It follows directly "
        f"from the dividend model.</p>"
        f"<p><b>Step 1: growth.</b> g = ROE × (1 − payout ratio) = {_p(roe)} × {_p(b)} = {_p(g)}.</p>"
        f"<p><b>Step 2: Gordon per krone of earnings.</b> {P0} = {D1}/({rE} − g) and {D1} = {_p(d)} × {E1}. So {P0}/{E1} = {_p(d)}/({_p(k)} − {_p(g)}) = "
        f"{_x3(d / (k - g))}.</p>"
        + (f"<p>That is the answer: <b>{_x3(svar)}</b>.</p>" if neste else
           f"<p><b>Step 3: over today's earnings.</b> {E1} = {E0} × {_f(g)}, so {P0}/{E0} = {_x3(d / (k - g))} × {_f(g)} = <b>{_x3(svar)}</b>.</p>")
        + f"<p><b>Compare with no growth.</b> A firm that pays out everything has {P0}/{E1} = 1/{rE} = {_x3(1 / k)}. "
        + (f"Here ROE of {_p(roe)} is above {_p(k)}, so growth creates value and the P/E is higher.</p>" if hoy else
           f"Here ROE of {_p(roe)} is below {_p(k)}, so growth destroys value and the P/E is lower.</p>")
        + f"<p><b>Remember:</b> keeping more earnings raises the P/E only when ROE is above {rE}. The formula is not on the formula sheet, but you get it "
        f"by dividing Gordon by earnings.</p>")
    hj = hjelp3(
        "The P/E ratio is the share price for one krone of earnings. You can get it from the dividend model without knowing the earnings.",
        f"g = ROE × (1 − payout ratio). {P0}/{E1} = payout ratio/({rE} − g). For {P0}/{E0}, multiply by (1 + g).",
        "<p><b>Step 1: growth.</b> ROE times the part of earnings that is kept.</p>"
        "<p><b>Step 2: imagine earnings of one krone next year.</b> The dividend is then the payout ratio. Put it into Gordon's formula.</p>"
        "<p><b>Step 3: check which earnings the question means.</b> Next year's earnings are one step of growth above the earnings just reported.</p>"
        f"<p><b>Watch out:</b> compare your answer with 1/{rE}. It should be higher when ROE is above {rE} and lower when it is below.</p>")
    return sporsmal(q, [R(_x3(svar), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_FORHOLD, hjelp=hj)


def _pe_e1(r):
    return _pe_e(r, True)


def _pe_e0(r):
    return _pe_e(r, False)


# To selskaper i samme bransje.
_NABOER = [("Stormvik Seafood", "Lofthavn Salmon"), ("Fossgard Power", "Ulvheim Energy"), ("Granlia Timber", "Rognli Paper"),
           ("Kvitvær Shipping", "Tangvik Marine"), ("Bekkelund Foods", "Solhaug Dairy"), ("Myrvoll Cement", "Steinbru Concrete")]


def _pe_naboer(r):
    X, Y = r.choice(_NABOER)
    v = r.choice(["NOK", "NOK", "$"])
    ea, eb = r.choice([4, 5, 6, 8, 12, 15]), r.choice([2.5, 3, 3.5, 4.5, 7, 9, 11, 14])
    pe = r.choice([9, 11, 12, 13, 14, 16, 17, 18, 21])
    pa, svar = pe * ea, pe * eb
    if not 0.4 < eb / ea < 2 or abs(eb / ea - 1) < 0.1 or pa > 260 or svar > 260:
        raise Avvis("selskapene er for ulike")
    q = (f"<p>{X} and {Y} are in the same business. They have the same expected growth, the same payout ratio and the same risk. The share of {X} costs "
         f"{_m(pa, v)} and its earnings per share were {_m(ea, v)}. The earnings per share of {Y} were {_m(eb, v)}.</p><p>What should the share of {Y} cost "
         f"when you value it with the P/E of {X}?</p>")
    feller = [
        (_b(pa * ea / eb, v), "Turned the ratio upside down. The firm with higher earnings per share should have the higher price.", pa * ea / eb),
        (_b(pa + eb - ea, v), "Added the difference in earnings to the price. The P/E is a ratio, so the price must be scaled with earnings.",
         pa + eb - ea),
        (_b(pa, v), "Gave both shares the same price. It is the P/E that is the same, not the price.", pa),
        (_b(pe + eb, v), "Added the P/E and the earnings. The price is the P/E times the earnings.", pe + eb),
    ]
    kort = (f"<p><b>{_b(svar, v)}.</b> The P/E of {X} is {_a(pa)}/{_a(ea)} = {_x3(pe)}. Times the earnings of {Y}: {_x3(pe)} × {_a(eb)} = {_t(svar)}.</p>")
    full = (
        f"<p><b>Equal firms, equal multiples.</b> Two firms with the same growth, payout and risk give the same dividends for each krone they earn. Then "
        f"investors pay the same for each krone. This is the law of one price used on earnings.</p>"
        f"<p><b>Step 1: the multiple.</b> P/E = {_a(pa)}/{_a(ea)} = {_x3(pe)}.</p>"
        f"<p><b>Step 2: use it on {Y}.</b> {_x3(pe)} × {_a(eb)} = <b>{_b(svar, v)}</b>.</p>"
        f"<p><b>Check:</b> earnings per share of {Y} are {_t(eb / ea, 3)} times those of {X}. The price should be {_t(eb / ea, 3)} × {_a(pa)} = {_t(svar)}. "
        f"Same answer.</p>"
        f"<p><b>When it goes wrong.</b> The method is quick, but it only works when the firms are alike. A firm with better growth opportunities should have a "
        f"higher P/E. So should a firm with lower risk. And if the whole industry is priced too high, the multiple carries the mistake over to the next "
        f"firm.</p>"
        f"<p><b>Remember:</b> first ask whether growth, payout and risk are alike. Only then can you move the multiple from one firm to the other.</p>")
    hj = hjelp3(
        "The two firms are alike, so investors should pay the same for each krone of earnings. Take the multiple from one and use it on the other.",
        "P/E = share price/earnings per share. Price of the other firm = P/E × its own earnings per share.",
        "<p><b>Step 1: the multiple.</b> Divide the known share price by the earnings per share of the same firm.</p>"
        "<p><b>Step 2: use it.</b> Multiply by the earnings per share of the firm you value.</p>"
        "<p><b>Step 3: check the direction.</b> The firm with the higher earnings per share must get the higher price.</p>"
        "<p><b>Watch out:</b> the method needs firms with the same growth, payout and risk. The text says that they are alike. In real life this is the first "
        "thing to doubt.</p>")
    return sporsmal(q, [R(_b(svar, v), svar)] + _velg(r, svar, feller, 1), kort, full, tall=_kr(v), hjelp=hj)


def _pe_del(r):
    v = r.choice(["NOK", "NOK", "$"])
    e0, k = r.choice([4, 5, 6, 7, 8, 9, 11, 12, 15]), r.choice([0.08, 0.09, 0.10, 0.11, 0.12, 0.125])
    pe = r.choice([14, 15, 16, 17, 18, 19, 21, 22, 24])
    p = pe * e0
    svar = pe - 1 / k
    pvgo = p - e0 / k
    if svar < 2.5 or p > 260:
        raise Avvis("for lite av P/E kommer fra vekst")
    X = r.choice(SELSKAP)
    q = (f"<p>{X} has equity only. The share costs {_m(p, v)} and the firm has just reported earnings of {_m(e0, v)} per share. Shareholders require "
         f"{_p(k)}.</p><p>How much of the price-earnings ratio {P0}/{E0} comes from the firm's growth opportunities?</p>")
    feller = [
        (_x3(pe), "This is the whole P/E. A part of it is there even without growth.", pe),
        (_x3(1 / k), f"This is 1/{rE}, the P/E the firm would have without growth. The question asks for the rest.", 1 / k),
        (_x3(pvgo), "This is PVGO in money per share. Divide it by the earnings to get the part of the P/E.", pvgo),
        (_x3(pvgo / p), "This is PVGO as a part of the price. The question asks for the part of the P/E, measured in times earnings.", pvgo / p),
        (_x3(pe * k), f"Divided the P/E by the P/E without growth. The parts are added, so you should subtract.", pe * k),
    ]
    kort = (f"<p><b>{_x3(svar)}.</b> {P0}/{E0} = {_a(p)}/{_a(e0)} = {_x3(pe)}. Without growth it would be 1/{_p(k)} = {_x3(1 / k)}. The rest, {_x3(svar)}, comes "
            f"from growth.</p>")
    full = (
        f"<p><b>Split the price first.</b> {P0} = {E0}/{rE} + PVGO. The first part is what the firm is worth if it just goes on as today and pays out "
        f"everything. The second is the present value of its growth opportunities.</p>"
        f"<p><b>Step 1: the whole P/E.</b> {_a(p)}/{_a(e0)} = {_x3(pe)}.</p>"
        f"<p><b>Step 2: the part without growth.</b> ({E0}/{rE})/{E0} = 1/{rE} = 1/{_p(k)} = {_x3(1 / k)}.</p>"
        f"<p><b>Step 3: the part from growth.</b> {_x3(pe)} − {_x3(1 / k)} = <b>{_x3(svar)}</b>.</p>"
        f"<p><b>Check with PVGO.</b> PVGO = {_a(p)} − {_a(e0)}/{_p(k)} = {_a(p)} − {_t(e0 / k)} = {_t(pvgo)}. Divided by {_a(e0)} that is {_x3(pvgo / e0)}. Same "
        f"answer.</p>"
        f"<p><b>What it says.</b> Investors pay {_x3(svar)} kroner per krone of earnings for growth that has not come yet. If the growth opportunities "
        f"disappeared, the P/E would fall to {_x3(1 / k)}.</p>"
        f"<p><b>Remember:</b> {P0}/{E0} = 1/{rE} + PVGO/{E0}. A high P/E means a high PVGO, a low {rE} or both.</p>")
    if v == "$":
        full = full.replace("kroner per krone of earnings", "dollars per dollar of earnings")
    hj = hjelp3(
        "The share price has two parts: the value without growth and the value of growth opportunities. The P/E can be split in the same way.",
        f"{P0} = {E0}/{rE} + PVGO. Divide by {E0}: {P0}/{E0} = 1/{rE} + PVGO/{E0}.",
        "<p><b>Step 1: the whole ratio.</b> Share price over the earnings just reported.</p>"
        f"<p><b>Step 2: the part without growth.</b> A firm that never grows has a P/E of 1/{rE}.</p>"
        "<p><b>Step 3: the rest comes from growth.</b> Subtract. You can check it with PVGO divided by earnings.</p>"
        "<p><b>Watch out:</b> the answer is a number of times earnings, not an amount per share and not a percentage of the price.</p>")
    return sporsmal(q, [R(_x3(svar), svar)] + _velg(r, svar, feller, 2), kort, full, tall=_FORHOLD, hjelp=hj)


def _pe_pb(r):
    X, v = r.choice(SELSKAP), r.choice(["NOK", "NOK", "$"])
    b0 = r.choice([30, 45, 50, 60, 70, 75, 80, 90])
    d, roe, k, g = _pe_plan(r)
    good = b0 * (roe - k) / (k - g)
    p = b0 + good
    if not 15 < p < 280:
        raise Avvis("urimelig kurs")
    _summerer([b0, good], p)
    q = (f"<p>{X} has equity only. The book value of equity is {_m(b0, v)} per share. The firm earns a ROE of {_p(roe)} on its book equity every year. It pays "
         f"out {_p(d)} of its earnings and reinvests the rest, for ever. Shareholders require {_p(k)}.</p><p>What is the share worth today?</p>")
    ug = roe * d
    feller = [
        (_b(good, v), "This is only the goodwill, the value above book. Add the book value to get the price.", good),
        (_b(b0 * roe / k, v), "Used the P/B of a firm that does not grow. Here book value grows every year, so the denominator is the required return minus "
         "growth.", b0 * roe / k),
        (_b(b0 * roe / (k - g), v), "Valued all earnings. Shareholders receive only the part that is paid out.", b0 * roe / (k - g)),
        (_b(b0, v), "Used the book value as the price. That is right only when ROE is equal to the required return.", b0),
    ]
    if b0 - good > 5:
        feller.append((_b(b0 - good, v), "Turned the sign of the goodwill. The share is worth more than book when ROE is above the required return and "
                       "less when it is below.", b0 - good))
    if k - ug > 0.02:
        x = b0 + b0 * (roe - k) / (k - ug)
        feller.append((_b(x, v), "Found growth as ROE times the payout ratio. Growth comes from what is kept.", x))
    e1 = roe * b0
    kort = (f"<p><b>{_b(p, v)}.</b> g = {_p(roe)} × {_p(1 - d)} = {_p(g)}. {P0} = {_a(b0)} + {_a(b0)} × ({_p(roe)} − {_p(k)})/({_p(k)} − {_p(g)}) = {_a(b0)} "
            f"{'+' if good > 0 else '−'} {_t(abs(good))} = {_t(p)}.</p>")
    full = (
        f"<p><b>Book value plus goodwill.</b> The first part is the money already in the firm. The second is the value of earning something else than "
        f"shareholders require on that money.</p>"
        f"<p><b>Step 1: growth.</b> g = ROE × (1 − payout ratio) = {_p(roe)} × {_p(1 - d)} = {_p(g)}. Book value grows at the same rate.</p>"
        f"<p><b>Step 2: goodwill.</b> {_a(b0)} × ({_p(roe)} − {_p(k)})/({_p(k)} − {_p(g)}) = {_t(good)}.</p>"
        f"<p><b>Step 3: add the book value.</b> {P0} = {_a(b0)} {'+' if good > 0 else '−'} {_t(abs(good))} = <b>{_b(p, v)}</b>. P/B is {_t(p)}/{_a(b0)} = "
        f"{_x3(p / b0)}.</p>"
        f"<p><b>Check with Gordon.</b> Earnings next year are {_p(roe)} × {_a(b0)} = {_t(e1)} and the dividend is {_p(d)} of that, {_t(e1 * d)}. {_t(e1 * d)}/"
        f"({_p(k)} − {_p(g)}) = {_t(p)}. Same price.</p>"
        f"<p><b>What it says.</b> ROE is {'above' if roe > k else 'below'} {_p(k)}, so the share is worth {'more' if roe > k else 'less'} than the money put "
        f"into the firm.</p>"
        f"<p><b>Remember:</b> P/B is above 1 only when ROE is above {rE}. The formula is on the formula sheet. {DESIMALER}</p>")
    hj = hjelp3(
        "You know the book value and what the firm earns on it. The share is worth the book value plus the value of earning more or less than required.",
        f"{P0} = B<sub>0</sub> + B<sub>0</sub>(ROE − {rE})/({rE} − g), with g = ROE × (1 − payout ratio). The first formula is on the formula sheet.",
        "<p><b>Step 1: growth.</b> ROE times the part of earnings that is kept.</p>"
        "<p><b>Step 2: goodwill.</b> Book value times the difference between ROE and the required return, divided by the required return minus growth.</p>"
        "<p><b>Step 3: add the book value.</b></p>"
        "<p><b>Watch out:</b> if ROE is below the required return, the goodwill is negative and the share is worth less than book. Check with Gordon: next "
        "year's earnings are ROE times today's book value.</p>")
    return sporsmal(q, [R(_b(p, v), p)] + _velg(r, p, feller, 1), kort, full, tall=_kr(v), hjelp=hj)


def _pe_pbT(r):
    X = r.choice(SELSKAP)
    d, roe, k, g = _pe_plan(r)
    T = r.choice([4, 5, 6, 7, 8])
    if roe < k + 0.02:
        raise Avvis("ROE skal ligge over r_E i vekstperioden")
    A = (roe - k) / (k - g)
    q_ = ((1 + g) / (1 + k)) ** T
    svar = 1 + A * (1 - q_)
    q = (f"<p>{X} has equity only. For the next {T} years it earns a ROE of {_p(roe)} on its book equity, pays out {_p(d)} of its earnings and reinvests the "
         f"rest. After year {T} competitors catch up. ROE is then equal to the required return and the firm stops growing. Shareholders require {_p(k)}.</p>"
         f"<p>What is the price-book ratio {P0}/B<sub>0</sub> today?</p>")
    ug = roe * d
    feller = [
        (_x3(1 + A), f"Let the good years last for ever. The advantage ends after year {T}.", 1 + A),
        (_x3(A * (1 - q_)), "This is only the goodwill. The book value itself counts too, so you must add 1.", A * (1 - q_)),
        (_x3(1 + A * q_), "Used the discount factor itself. The value of the good years needs 1 minus that factor.", 1 + A * q_),
        (_x3(1 + (roe - k) / k * (1 - q_)), "Divided by the required return without subtracting growth. Book value grows as long as the firm reinvests.",
         1 + (roe - k) / k * (1 - q_)),
        (_x3(roe / k), "Used ROE over the required return. That is the ratio when the firm never grows and the high ROE lasts for ever.", roe / k),
    ]
    if k - ug > 0.02:
        x = 1 + (roe - k) / (k - ug) * (1 - ((1 + ug) / (1 + k)) ** T)
        feller.append((_x3(x), "Found growth as ROE times the payout ratio. Growth comes from what is kept.", x))
    kort = (f"<p><b>{_x3(svar)}.</b> g = {_p(roe)} × {_p(1 - d)} = {_p(g)}. {P0}/B<sub>0</sub> = 1 + ({_p(roe)} − {_p(k)})/({_p(k)} − {_p(g)}) × [1 − ({_f(g)}/"
            f"{_f(k)})<sup>{T}</sup>] = 1 + {_x3(A)} × {_t(1 - q_, 4)} = {_x3(svar)}.</p>")
    d1 = roe * d
    pvd = d1 / (k - g) * (1 - q_)
    full = (
        f"<p><b>An advantage that ends.</b> For {T} years each krone in the firm earns more than shareholders require. After that new and old money earn exactly "
        f"{_p(k)}, so from then on the firm is worth its book value.</p>"
        f"<p><b>Step 1: growth.</b> g = {_p(roe)} × {_p(1 - d)} = {_p(g)}. Book value grows by that until year {T}.</p>"
        f"<p><b>Step 2: goodwill if it lasted for ever.</b> ({_p(roe)} − {_p(k)})/({_p(k)} − {_p(g)}) = {_x3(A)} per krone of book value.</p>"
        f"<p><b>Step 3: take only {T} years.</b> 1 − ({_f(g)}/{_f(k)})<sup>{T}</sup> = {_t(1 - q_, 4)}. Goodwill is {_x3(A)} × {_t(1 - q_, 4)} = "
        f"{_x3(A * (1 - q_))}.</p>"
        f"<p><b>Step 4: add 1 for the book value.</b> {P0}/B<sub>0</sub> = <b>{_x3(svar)}</b>.</p>"
        f"<p><b>Check with dividends.</b> Start with a book value of 1. The dividends in years 1 to {T} are worth {_t(d1, 4)}/({_p(k)} − {_p(g)}) × "
        f"{_t(1 - q_, 4)} = {_x3(pvd)}. In year {T} the firm is worth its book value, {_f(g)}<sup>{T}</sup> = {_x3((1 + g) ** T)}. Today that is {_x3(q_)}. "
        f"The sum is {_x3(pvd + q_)}.</p>"
        f"<p><b>Remember:</b> only the years with ROE above {rE} give a price above book. The formula is on the formula sheet.</p>")
    hj = hjelp3(
        f"The firm earns more than shareholders require, but only for some years. After that it is worth its book value.",
        f"{P0}/B<sub>0</sub> = 1 + (ROE − {rE})/({rE} − g) × [1 − ((1 + g)/(1 + {rE}))<sup>T</sup>], with g = ROE × (1 − payout ratio). It is on the formula "
        "sheet.",
        "<p><b>Step 1: growth.</b> ROE times the part of earnings that is kept.</p>"
        "<p><b>Step 2: goodwill for ever.</b> The difference between ROE and the required return, divided by the required return minus growth.</p>"
        "<p><b>Step 3: cut it off.</b> Multiply by the bracket, which keeps only the good years.</p>"
        "<p><b>Step 4: add 1.</b></p>"
        "<p><b>Watch out:</b> the bracket must lie between 0 and 1. The answer must be above 1 but below the ratio you get when the advantage lasts for "
        "ever.</p>")
    return sporsmal(q, [R(_x3(svar), svar)] + _velg(r, svar, feller, 1), kort, full, tall=_FORHOLD, hjelp=hj)


@familie("aksje-pe", tema="aksje", antall=10, tittel="Price-earnings and price-book ratios",
         hjelp=hjelp3(
             "A multiple is the share price divided by earnings or book value. It follows from the dividend model.",
             f"{P0}/{E1} = payout ratio/({rE} − g). {P0}/{E0} = 1/{rE} + PVGO/{E0}. {P0} = B<sub>0</sub> + B<sub>0</sub>(ROE − {rE})/({rE} − g).",
             "<p><b>Step 1: find growth.</b> ROE times the part of earnings that is kept.</p>"
             "<p><b>Step 2: choose the ratio.</b> Check whether the question means next year's earnings, the earnings just reported or book value.</p>"
             "<p><b>Step 3: put in the numbers.</b></p>"
             f"<p><b>Step 4: compare with no growth.</b> A firm that does not grow has a P/E of 1/{rE}.</p>"
             "<p><b>Watch out:</b> a high multiple does not mean that the share is expensive. It can also come from good growth opportunities or low risk.</p>",
         ))
def _(r):
    return _trekk(r, r.choice([_pe_e1, _pe_e0, _pe_pb, _pe_e1, _pe_pbT, _pe_e1, _pe_pbT, _pe_pb, _pe_del, _pe_e0, _pe_e0, _pe_naboer,
                               _pe_pbT]))


# ===========================================================================
# Verbale spørsmål: fire grupper med fem formuleringer hver
# ===========================================================================
G = "g = ROE × (1 − payout ratio)"

# ---------------------------------------------------------------- aksje-likegyldig
_like_e, _like_k = 9, 0.10
statisk(
    "aksje-likegyldig-s01", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "The first dividends become smaller and the later ones larger. Compare the two effects in present value.",
        f"{G}. {P0} = {D1}/({rE} − g). Set ROE equal to {rE} and see what happens to the payout ratio.",
        "<p><b>Step 1: write the price.</b> Next year's dividend is next year's earnings times the payout ratio.</p>"
        f"<p><b>Step 2: write growth.</b> With ROE equal to {rE}, growth is {rE} times the part that is kept.</p>"
        "<p><b>Step 3: put growth into the denominator.</b> Simplify and see what cancels.</p>"
        "<p><b>Watch out:</b> smaller dividends now are not bad in themselves. It depends on what the firm earns on the money it keeps.</p>"),
    q="<p>A firm with equity only earns exactly the return its shareholders require on everything it reinvests, for ever. Next year's earnings per "
      "share are already fixed. The board now cuts the payout ratio from 100% to 60%, starting with next year's dividend.</p><p>What happens to the "
      "share price today?</p>",
    alternativer=[
        R("Nothing, because the later dividends rise by as much in present value as the first ones fall"),
        F("It falls, because dividends are all that shareholders receive and the next ones become smaller",
          "The next dividends fall, but the later ones grow. The price is the value of all of them, not only the first."),
        F("It rises, because the firm now grows every year, while it stood still before",
          "Growth alone creates no value. It costs dividends today. A ROE equal to the required return pays back exactly that cost."),
        F("It falls at first and comes back when earnings have had time to grow",
          "Today's price already contains the later growth. There is no fall to come back from."),
    ],
    kort=f"<p><b>Nothing.</b> With ROE = {rE} and payout ratio d, growth is {rE}(1 − d). The price is d × {E1}/({rE} × d) = {E1}/{rE}. The payout ratio "
         "cancels.</p>",
    full="<p><b>Two effects that cancel.</b> Paying out less has a cost and a gain. The cost is smaller dividends in the first years. The gain is growth, "
         "because the money that is kept earns something. The question is which one is larger.</p>"
         f"<p><b>Step 1: the formula.</b> With payout ratio d, {P0} = d × {E1}/({rE} − g) and g = ROE × (1 − d).</p>"
         f"<p><b>Step 2: set ROE = {rE}.</b> The denominator is {rE} − {rE}(1 − d) = {rE} × d. So {P0} = d × {E1}/({rE} × d) = {E1}/{rE}. The payout "
         "ratio is gone.</p>"
         f"<p><b>Step 3: try numbers.</b> Let next year's earnings be NOK {_like_e} and the required return {_p(_like_k)}. With a payout of 100% the price "
         f"is {_like_e}/{_p(_like_k)} = {_t(_like_e / _like_k, 0)}. With a payout of 60% growth is {_p(_like_k)} × 40% = {_p(_like_k * 0.4)} and the price "
         f"is {_t(_like_e * 0.6, 1)}/({_p(_like_k)} − {_p(_like_k * 0.4)}) = {_t(_like_e * 0.6 / (_like_k - _like_k * 0.4), 0)}.</p>"
         "<p><b>Why next year's earnings must be fixed.</b> If a lower payout also raised next year's earnings, shareholders would get one year of growth "
         "too early. Then the price would rise a little.</p>"
         "<p><b>Remember:</b> when ROE is equal to the required return, the payout ratio does not matter. Above it, keep more. Below it, pay out more.</p>",
)

statisk(
    "aksje-likegyldig-s02", tema="aksje", type="begrep",
    hjelp=hjelp3(
        "Follow one krone. What does it give each year? What is that stream worth today?",
        f"A perpetuity is worth the yearly payment divided by {rE}. The yearly payment here is ROE times one krone.",
        "<p><b>Step 1: the yearly payment.</b> One krone invested at a given ROE earns ROE kroner a year.</p>"
        f"<p><b>Step 2: its present value.</b> It is a perpetuity, so divide by {rE}.</p>"
        "<p><b>Step 3: compare</b> with the krone shareholders could have had today.</p>"
        "<p><b>Watch out:</b> both arguments, that the payments last for ever and that shareholders must wait, are already inside the present value. You "
        "cannot count them once more.</p>"),
    q="<p>A firm keeps one krone of earnings that it could have paid out as a dividend today. It invests the krone for ever at a ROE equal to the return "
      "shareholders require. Every year it pays out what the krone has earned.</p><p>What is this krone worth to shareholders today?</p>",
    alternativer=[
        R("One krone, exactly as much as if it had been paid out"),
        F("More than one krone, because it gives a payment every year for ever",
          "The payments go on for ever, but each of them is small. Together their present value is one krone."),
        F("Less than one krone, because shareholders have to wait for the money",
          "The waiting is paid for. Each year the krone earns the return shareholders require for waiting."),
        F("It depends on how large a part of its earnings the firm keeps",
          "Look at one krone at a time. Its value depends on ROE against the required return, not on how many other kroner are kept."),
    ],
    kort=f"<p><b>One krone.</b> It pays {rE} kroner a year for ever. The present value of that perpetuity is {rE}/{rE} = 1.</p>",
    full="<p><b>Follow one krone.</b> This is the quickest way to see when reinvesting is good. Take one krone out of the dividend, put it to work and value "
         "what it gives back.</p>"
         f"<p><b>Step 1: what it gives.</b> With ROE equal to {rE}, one krone earns {rE} kroner a year. If shareholders require 9%, that is 0.09 kroner every "
         "year.</p>"
         "<p><b>Step 2: what that is worth.</b> A perpetuity of 0.09 discounted at 9% is worth 0.09/9% = 1 krone. Shareholders gave up one krone and got one "
         "krone back in present value.</p>"
         f"<p><b>Step 3: change ROE.</b> With a ROE of 12% the krone is worth 0.12/9% = {_t(0.12 / 0.09)}. With a ROE of 6% it is worth 0.06/9% = "
         f"{_t(0.06 / 0.09)}. In general one krone kept is worth ROE/{rE}.</p>"
         "<p><b>What it means for the firm.</b> Add up all the kroner a firm keeps. If each of them is worth exactly one krone, the total value does not depend "
         "on how many there are. That is why the payout ratio does not matter when ROE is equal to the required return.</p>"
         f"<p><b>Remember:</b> one krone kept is worth ROE/{rE} kroner. Compare that with the krone shareholders give up.</p>",
)

statisk(
    "aksje-likegyldig-s03", tema="aksje", type="paastand",
    hjelp=hjelp3(
        "Stand at the end of year 8 and value the share there. Does the payout ratio enter?",
        f"At the end of year 8 the value is E<sub>9</sub> × payout ratio/({rE} − g), with {G}. Set ROE equal to {rE}.",
        "<p><b>Step 1: split today's price.</b> Dividends up to year 8 plus the value of the share at the end of year 8, discounted.</p>"
        "<p><b>Step 2: ask what the later payout can change.</b> The first part is the same whatever happens later.</p>"
        "<p><b>Step 3: look at the second part.</b> Put growth into the formula and see whether the payout ratio cancels.</p>"
        "<p><b>Watch out:</b> a true claim can come with a wrong reason. Read the reason in each answer as carefully as the yes or no.</p>"),
    q="<p>A firm has good projects until year 8. After that it will earn a ROE equal to the required return on everything it reinvests. The earnings in year 9 "
      "do not depend on the payout.</p><p>The CFO says that today's share price does not depend on how much the firm pays out after year 8. Is she right?</p>",
    alternativer=[
        R("Yes, because each krone kept after year 8 is worth exactly the krone shareholders give up"),
        F("Yes, because dividends so far ahead are worth almost nothing today",
          "They are worth a lot. The years after the last change are usually most of today's price. The reason is ROE, not the distance."),
        F("No, because a higher payout gives larger dividends and therefore a higher share price today",
          "The dividends are larger at first, but then they grow more slowly. When ROE is equal to the required return, the two effects cancel."),
        F("No, because the firm should keep as much as possible to make the dividends grow faster",
          "Faster growth is paid for with dividends given up. With ROE equal to the required return, the growth is worth exactly that."),
    ],
    kort=f"<p><b>Yes.</b> At the end of year 8 the share is worth E<sub>9</sub>/{rE}, whatever the payout ratio is from then on. So today's price does not "
         "change either.</p>",
    full="<p><b>Stand at the end of year 8.</b> Today's price is the value of the dividends in years 1 to 8 plus the value of the share at the end of year 8, "
         "discounted 8 years. The first part is the same whatever the firm does later. So look only at the second.</p>"
         f"<p><b>Step 1: the value at the end of year 8.</b> With payout ratio d from year 9 on it is d × E<sub>9</sub>/({rE} − g), where g = {rE} × (1 − "
         "d).</p>"
         f"<p><b>Step 2: simplify.</b> The denominator is {rE} × d. The payout ratio cancels and the value is E<sub>9</sub>/{rE}.</p>"
         f"<p><b>Step 3: try numbers.</b> Let earnings in year 9 be 12 and the required return 8%. A payout of 100% gives 12/8% = {_t(12 / 0.08, 0)}. A payout "
         f"of 25% gives growth of 8% × 75% = 6% and a value of 3/(8% − 6%) = {_t(3 / 0.02, 0)}.</p>"
         "<p><b>What still matters.</b> The years before are different. There ROE is above the required return, so the payout in those years does change the "
         "price.</p>"
         "<p><b>Remember:</b> this is why many valuations let the firm pay out everything after the good years. It gives the right price without a guess about "
         "the later payout ratio.</p>",
)

statisk(
    "aksje-likegyldig-s04", tema="aksje", type="paastand",
    hjelp=hjelp3(
        "The firms earn the required return on new investment. First compare the prices today, then how fast they rise.",
        f"{P0} = {D1}/({rE} − g) and {G}. The return on a share is the dividend yield plus growth in the price.",
        "<p><b>Step 1: the price today.</b> Write Gordon's formula for each firm and see whether the payout ratio cancels.</p>"
        "<p><b>Step 2: growth.</b> With constant growth the share price rises at the same rate as earnings. Which firm keeps more?</p>"
        "<p><b>Step 3: the return.</b> Dividend yield plus growth must be the same in both firms, since shareholders require the same.</p>"
        "<p><b>Watch out:</b> equal prices today do not mean equal prices later.</p>"),
    q="<p>Firm X and firm Y will have the same earnings per share next year. Their shareholders require the same return. Both firms earn exactly that return on "
      "what they reinvest, for ever. X pays out 90% of its earnings every year and Y pays out 30%.</p><p>Which statement is right?</p>",
    alternativer=[
        R("The shares cost the same today, but later the price of Y rises faster"),
        F("X costs more today, because its dividend next year is three times as large",
          "Next year's dividend is larger, but the dividends of X hardly grow. Those of Y grow fast. The present values are equal."),
        F("Y costs more today, because its earnings and dividends grow faster for ever",
          "The faster growth is paid for with smaller dividends. With ROE equal to the required return it is worth exactly what it costs."),
        F("The shares cost the same today and the two prices will rise equally fast",
          "The prices are equal today. But Y keeps more, so its earnings and its price grow faster. Shareholders in X get the same return through larger "
          "dividends."),
    ],
    kort=f"<p><b>Same price today, faster rise in Y.</b> Both are worth {E1}/{rE}. The return is also the same. X gives it mostly as dividend and Y mostly as a "
         "higher price.</p>",
    full="<p><b>One price, two ways to pay.</b> When new investment earns exactly the required return, the payout ratio does not change the value. It only decides "
         "how shareholders get their return: as cash or as a higher price.</p>"
         "<p><b>Step 1: put numbers on it.</b> Let next year's earnings be NOK 7 and the required return 10%.</p>"
         f"<p><b>Step 2: firm X.</b> The dividend is 7 × 90% = 6.3. Growth is 10% × 10% = 1%. The price is 6.3/(10% − 1%) = {_t(6.3 / 0.09, 0)}.</p>"
         f"<p><b>Step 3: firm Y.</b> The dividend is 7 × 30% = 2.1. Growth is 10% × 70% = 7%. The price is 2.1/(10% − 7%) = {_t(2.1 / 0.03, 0)}.</p>"
         f"<p><b>Step 4: one year later.</b> X costs 70 × 1.01 = {_t(70.7, 1)} and Y costs 70 × 1.07 = {_t(74.9, 1)}. But X has paid 6.3 and Y only 2.1. In both "
         "cases you hold 77, a return of 10%.</p>"
         "<p><b>Why the prices drift apart.</b> Y keeps more money, so there is more money in the firm that earns something. Its shareholders have paid for this "
         "with smaller dividends.</p>"
         "<p><b>Remember:</b> the payout ratio decides how you get your return. Only ROE against the required return decides how much the share is worth.</p>",
)

statisk(
    "aksje-likegyldig-s05", tema="aksje", type="begrep",
    hjelp=hjelp3(
        "Think of one krone that is kept. Two numbers decide whether it is worth more or less than one krone.",
        f"One krone kept for ever is worth ROE/{rE} kroner. Shareholders give up one krone to get it.",
        "<p><b>Step 1: what do shareholders give up?</b> One krone of dividend today.</p>"
        "<p><b>Step 2: what do they get?</b> The yearly earnings on that krone for ever, discounted.</p>"
        "<p><b>Step 3: when is the second larger than the first?</b> Write the condition. It holds two rates. Find them in the answers.</p>"
        "<p><b>Watch out:</b> growth is a result of reinvesting. It is not proof that reinvesting was a good idea. A firm can grow every year and still become "
        "worth less than it would have been without growth.</p>"),
    q="<p>A board discusses whether the firm should pay out less and reinvest more. Which comparison decides whether this raises the share price?</p>",
    alternativer=[
        R("The ROE on the new investment against the return shareholders require"),
        F("The growth rate of earnings against the growth rate of the whole economy",
          "Growth can be bought with bad investments. What counts is what each krone earns, not how fast the firm grows."),
        F("The ROE on the new investment against the ROE the firm has had until now",
          "A lower ROE than before can still be good. As long as it is above the required return, each krone kept creates value."),
        F("The dividend yield against the risk-free rate",
          "The dividend yield only shows how the return is split between cash and price. It says nothing about the new investment."),
    ],
    kort=f"<p><b>ROE against {rE}.</b> One krone kept for ever is worth ROE/{rE} kroner. That is more than the krone given up only when ROE is above the "
         "required return.</p>",
    full="<p><b>The price of keeping money.</b> Money that stays in the firm is money shareholders do not get. They accept it only if the firm earns at least what "
         "they could earn elsewhere at the same risk. That is the required return.</p>"
         f"<p><b>Step 1: value one krone.</b> Kept for ever at a given ROE, one krone gives ROE kroner a year. Today that is worth ROE/{rE}.</p>"
         f"<p><b>Step 2: a good firm with falling ROE.</b> Let the required return be 10%. The firm has earned 18% until now and can earn 13% on new investment. One "
         f"krone kept is worth 0.13/10% = {_t(1.3, 1)}. The firm should reinvest, although ROE has fallen.</p>"
         f"<p><b>Step 3: a weak firm that improves.</b> Another firm has earned 4% and can now earn 7%. One krone kept is worth 0.07/10% = {_t(0.7, 1)}. The firm "
         "should pay out, although ROE has risen.</p>"
         "<p><b>What about growth?</b> Both firms grow when they reinvest. In the first one growth creates value and in the second it destroys value. So the growth "
         "rate alone cannot decide.</p>"
         f"<p><b>Remember:</b> ROE above {rE}: keep and grow. ROE below {rE}: pay out. ROE equal to {rE}: it does not matter.</p>",
)

# ---------------------------------------------------------------- aksje-omstart
statisk(
    "aksje-omstart-s01", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "An option is worth something only if the owner would use it. Would the firm start this project again?",
        f"One krone invested for ever is worth ROE/{rE} kroner. A right that is never used is worth zero.",
        "<p><b>Step 1: find out when the firm would use the right.</b> Compare ROE in the project with the required return.</p>"
        "<p><b>Step 2: ask whether that can happen.</b> The terms are the same as before.</p>"
        "<p><b>Step 3: value the right.</b> If it is used, it is worth the gain. If it is never used, it is worth nothing.</p>"
        "<p><b>Watch out:</b> a right cannot have a negative value, because the firm can leave it alone. That does not mean that every right has a positive "
        "value.</p>"),
    q="<p>A firm stops a project at the end of year 6. The ROE on further investment would be 5% for ever, while shareholders require 10%. From then on it pays out "
      "all its earnings. Someone offers the firm the right to start the same project again later, on the same terms.</p><p>How much does this right add to the share "
      "price?</p>",
    alternativer=[
        R("Nothing, because the firm would never use it"),
        F("Something, because an option can never hurt and therefore always has a value",
          "An option cannot be worth less than zero, but it can be worth exactly zero. It has value only if the firm would use it in some situation."),
        F("A negative amount, because starting the project again would lower the share price",
          "Starting again would lower it, but the firm does not have to. It leaves the right unused."),
        F("As much as the right to stop was worth, because the one turns the other around",
          "The right to stop has value because it saves the firm from bad years. A right to go back to the same bad years saves nothing."),
    ],
    kort="<p><b>Nothing.</b> Each krone put into the project earns 5%, while shareholders require 10%. The firm stays away, so the right is never used.</p>",
    full="<p><b>Value comes from use.</b> A right is worth something because it lets you do something you want to do. If you already know that you will never want it, "
         "it is worth nothing.</p>"
         f"<p><b>Step 1: would the firm start again?</b> One krone put into the project gives 0.05 kroner a year for ever. At a required return of 10% that is worth "
         f"0.05/10% = {_t(0.5, 1)} krone. Nobody swaps one krone for half a krone.</p>"
         "<p><b>Step 2: can this change?</b> The terms are the same. ROE is still 5% and shareholders still require 10%. There is no future date where starting again "
         "pays.</p>"
         "<p><b>Step 3: the value.</b> The right is never used, so it adds zero.</p>"
         "<p><b>When would it have value?</b> If ROE could rise above 10% in some later years. Or if the project first had a few bad years and then good ones again. "
         "Then the firm would like to come back.</p>"
         "<p><b>Compare with the right to stop.</b> That one is used, because it replaces a ROE of 5% with paying out the money. So it has a positive value.</p>"
         "<p><b>Remember:</b> a right to restart is worth zero when ROE never comes above the required return again.</p>",
)

_o2_go, _o2_bl = _verdi(10, 0.10, [(2, 0.5, 0.02), (None, 0.5, 0.07)])
_o2_svak = _pris(10, 0.10, [(6, 0.5, 0.01), (None, 0.5, 0.055)])
statisk(
    "aksje-omstart-s02", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "Stopping saves the firm from the bad years, but it also gives up everything that comes later.",
        f"At the end of year 4: stop gives E<sub>4</sub>/{rE}. Going on gives the value of all dividends in the plan from year 5. Compare the two.",
        "<p><b>Step 1: list what a stop changes.</b> The firm avoids the bad years. It also loses the good years after them.</p>"
        "<p><b>Step 2: value both futures</b> at the end of year 4.</p>"
        "<p><b>Step 3: choose the higher one.</b> Which of the answers describes this comparison?</p>"
        "<p><b>Watch out:</b> a rule that looks only at the next year is right when the bad years last for ever. It can be wrong when good years come back.</p>"),
    q="<p>A project earns more than shareholders require in years 1 to 4, less in years 5 to 6 and more again from year 7 on, for ever. The firm may stop the project "
      "at the end of year 4. A stop is final.</p><p>Should it stop?</p>",
    alternativer=[
        R("Only if the bad years cost more in present value than the good years after them are worth"),
        F("Yes, because each krone kept in year 5 earns less than shareholders require",
          "That is a reason to think about it. But a final stop also gives up the good years from year 7 on."),
        F("No, because the project earns more than shareholders require in most of the years",
          "The number of years says nothing about value. Compare present values at the end of year 4."),
        F("No, because a project that still gives a positive ROE should never be stopped",
          "A positive ROE is not enough. Below the required return each krone kept loses value."),
    ],
    kort="<p><b>It depends on the present values.</b> At the end of year 4, compare stopping and paying out everything with going on through the bad years to the good "
         "ones. Choose the higher.</p>",
    full="<p><b>A final stop has a price.</b> The firm avoids the bad years, but it can never come back. So it also loses the good years from year 7 on. You must weigh the "
         "two against each other.</p>"
         "<p><b>Step 1: stop.</b> Say that earnings are 10 per share in year 4 and shareholders require 10%. After a stop the firm pays out 10 every year. That is worth "
         "10/10% = 100 at the end of year 4.</p>"
         f"<p><b>Step 2: go on.</b> Let the payout ratio be 50%. ROE is 4% in years 5 to 6 and 14% after that, so growth is 2% and then 7%. The two small dividends are "
         f"worth {_t(_o2_bl[0]['pv'])} and the dividends from year 7 on {_t(_o2_bl[1]['pv'])}. Together that is {_t(_o2_go)}, so the firm should go on.</p>"
         f"<p><b>Step 3: change the numbers.</b> Let the bad period last six years with a ROE of 2% and let ROE be only 11% afterwards. Then going on is worth "
         f"{_t(_o2_svak)}. Now the firm should stop.</p>"
         "<p><b>The lesson.</b> The pattern bad, then good does not give one answer. The present values do.</p>"
         "<p><b>Remember:</b> when the bad phase comes last, stop. When good years follow, compare the two prices first.</p>",
)

_o3_pause = _verdi(10, 0.10, [(3, 1.0, 0.0), (None, 0.5, 0.07)])[0]
_o3_go = _verdi(10, 0.10, [(3, 0.5, 0.02), (None, 0.5, 0.07)])[0]
statisk(
    "aksje-omstart-s03", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "Compare what the firm does in the bad years and in the good years after them, with each of the two rights.",
        f"Pay out when ROE is below {rE}. Reinvest when ROE is above {rE}. Which right lets the firm do both?",
        "<p><b>Step 1: write the best policy without limits.</b> Reinvest in the good years and pay out everything in the bad ones.</p>"
        "<p><b>Step 2: check each right.</b> Which parts of that policy does it allow?</p>"
        "<p><b>Step 3: the right that comes closer to the best policy is worth more.</b></p>"
        "<p><b>Watch out:</b> the two rights look the same in the first bad year. The difference comes later, so do not stop thinking there.</p>"),
    q="<p>A project is good in years 1 to 5, bad in years 6 to 8 and good again from year 9 on, for ever. Good means that ROE is above the required return. The firm can "
      "choose between two rights. One lets it stop for good after year 5. The other lets it pause after year 5 and start again in year 9 on the same terms.</p><p>Which "
      "right is worth more?</p>",
    alternativer=[
        R("The right to pause, because the firm skips the bad years and still gets the good ones"),
        F("They are worth the same, because the firm stops investing at the same time in both cases",
          "They start in the same way. The difference comes from year 9 on, when only the firm that paused gets good investments again."),
        F("The right to stop for good, because shareholders then receive all earnings for ever",
          "Receiving all earnings is best only when the firm has nothing better to do with them. From year 9 on it has."),
        F("Neither, because a right to stop is worth zero when the project ends with good years",
          "The right to stop for good may be worth zero here. The right to pause is not, because it removes only the bad years."),
    ],
    kort="<p><b>The right to pause.</b> It lets the firm pay out in the bad years and invest in the good ones. A final stop gives up the good years too.</p>",
    full="<p><b>The best policy.</b> Shareholders want the firm to reinvest when ROE is above the required return and to pay out when it is below. In this project that means "
         "invest, pause and invest again. Only one of the two rights allows it.</p>"
         "<p><b>Step 1: numbers at the end of year 5.</b> Let earnings be 10 per share and the required return 10%. If the firm reinvests, it keeps half of its earnings. ROE is "
         "4% in the bad years and 14% in the good ones.</p>"
         "<p><b>Step 2: stop for good.</b> 10 a year for ever is worth 10/10% = 100.</p>"
         f"<p><b>Step 3: pause.</b> 10 a year for three years, then growth of 14% × 50% = 7% from year 9 on. That is worth {_t(_o3_pause)}.</p>"
         f"<p><b>Step 4: no right at all.</b> Going on through the bad years is worth {_t(_o3_go)}. So the right to pause adds {_t(_o3_pause - _o3_go)}. The right to stop for "
         "good adds nothing, because the firm would not use it.</p>"
         "<p><b>Why pause can never be worth less.</b> A firm that can pause can also stay paused. So it can do everything the other one can do, plus something more.</p>"
         "<p><b>Remember:</b> more freedom is worth at least as much as less freedom. The right to restart has value when good years come back.</p>",
)

statisk(
    "aksje-omstart-s04", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "The right has value only if there is a phase where the firm would rather pay out its earnings than reinvest them.",
        f"Compare ROE with {rE} in each phase. Reinvesting is better as long as ROE is above {rE}.",
        "<p><b>Step 1: write down ROE in every phase.</b></p>"
        "<p><b>Step 2: compare each one with the required return.</b> Not with the phase before.</p>"
        "<p><b>Step 3: is there a phase where stopping pays?</b> If there is none, the firm never uses the right.</p>"
        "<p><b>Watch out:</b> a falling ROE is not a reason to stop. What counts is the level, not the direction. A right that is never used is worth nothing, also when it is "
        "free.</p>"),
    q="<p>A project earns a ROE of 20% in the first years, then 15% and finally 12% for ever. Shareholders require 10%. The firm gets a free right to stop the project for good "
      "at any time.</p><p>What is this right worth?</p>",
    alternativer=[
        R("Nothing, because every krone kept earns more than shareholders require"),
        F("Something, because ROE is falling and the best years come first",
          "Falling is not the same as bad. The last ROE is still above the required return, so a stop would give up value."),
        F("Something, because the firm could then pay out all its earnings to shareholders",
          "Paying out everything is worth less than reinvesting when ROE is above the required return."),
        F("It is impossible to say without knowing the earnings per share",
          "The earnings would decide the size of a positive value. But the right is never used here, so it is worth zero whatever the earnings are."),
    ],
    kort="<p><b>Nothing.</b> ROE is above the required 10% in every phase. Stopping would always lower the share price, so the firm never uses the right.</p>",
    full="<p><b>Look for a bad phase.</b> The right to stop is worth something when there is a phase where money kept in the firm loses value. So go through the phases one by "
         "one.</p>"
         f"<p><b>Step 1: value one krone in each phase.</b> A krone kept for ever at a given ROE is worth ROE/{rE}. That gives {_t(2.0, 1)} in the first phase, {_t(1.5, 1)} in the "
         f"second and {_t(1.2, 1)} in the last.</p>"
         "<p><b>Step 2: compare with one krone paid out.</b> All three are above 1. Reinvesting is best in every phase, although it becomes less and less attractive.</p>"
         "<p><b>Step 3: the value of the right.</b> The firm never stops, so the right changes nothing. It is worth zero.</p>"
         "<p><b>What would give it value?</b> A last ROE below 10%. Then the firm would stop just before that phase and the right would be worth the loss it avoids.</p>"
         "<p><b>Why ROE usually falls.</b> The best ideas are used first and competitors arrive. That is normal. The firm should go on investing until ROE reaches the required "
         "return.</p>"
         "<p><b>Remember:</b> compare ROE with what shareholders require, not with what it was last year.</p>",
)

statisk(
    "aksje-omstart-s05", tema="aksje", type="paastand",
    hjelp=hjelp3(
        "The firm compares the two prices and picks the best one. What does it do here?",
        "Value of a right = the price when the firm can choose freely, minus the price when it cannot.",
        "<p><b>Step 1: what does the firm do without the right?</b> It carries out the plan.</p>"
        "<p><b>Step 2: what does it do with the right?</b> It chooses the higher of the two prices.</p>"
        "<p><b>Step 3: subtract.</b> The difference between the two situations is the value of the right.</p>"
        "<p><b>Watch out:</b> the price if the firm stops is not the same as the price if the firm may stop. A right is not a duty.</p>"),
    q="<p>An analyst values the right to stop a project for good. The share is worth NOK 71 if the firm stops and NOK 76 if it carries out the plan. He reports that the right is "
      "worth NOK −5.</p><p>What is the right worth?</p>",
    alternativer=[
        R("Zero, because the firm carries out the plan and leaves the right unused"),
        F("NOK −5, because stopping would cost shareholders that much",
          "It would, but nobody makes the firm stop. It uses the right only when that pays."),
        F("NOK 5, because the analyst has turned the subtraction around",
          "NOK 5 is what the firm would lose by stopping. It is not a gain from having the right."),
        F("NOK 71, because that is what shareholders are left with when the firm stops",
          "That is the price of the whole share after a stop, not the value of having the choice."),
    ],
    kort="<p><b>Zero.</b> With the right the firm picks the higher of 71 and 76, which is 76. Without it the share is also worth 76. The right changes nothing.</p>",
    full="<p><b>With and without the choice.</b> The value of a right is the difference it makes. Work out the price with the right and the price without it.</p>"
         "<p><b>Step 1: without the right.</b> The firm must carry out the plan. The share is worth 76.</p>"
         "<p><b>Step 2: with the right.</b> The firm compares 71 and 76 and carries out the plan. The share is still worth 76.</p>"
         "<p><b>Step 3: the difference.</b> 76 − 76 = 0. The right is worth nothing, but it does no harm either.</p>"
         "<p><b>Where the analyst went wrong.</b> He assumed that the firm must stop. That turns the right into a duty. A duty to stop would indeed cost 5 per share.</p>"
         "<p><b>The same in one formula.</b> Value of the right = the higher of 0 and (price if the firm stops − price if it goes on). It works like the payoff of an option at "
         "expiry: you never use it when you lose by it.</p>"
         "<p><b>Turn it around.</b> If stopping gave 80 and going on 76, the firm would stop. Then the right would be worth 4.</p>"
         "<p><b>Remember:</b> a right to stop, pause or restart can be worthless, but it can never have a negative value.</p>",
)

# ---------------------------------------------------------------- aksje-pvgoord
statisk(
    "aksje-pvgoord-s01", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "PVGO stands for the present value of growth opportunities. Think about what the firm pays for growth and what it gets.",
        f"PVGO = {P0} − {E0}/{rE}. Reinvesting costs dividends today. PVGO is what is left after that cost.",
        "<p><b>Step 1: the part without growth.</b> The firm pays out everything and earns the same every year.</p>"
        "<p><b>Step 2: what growth adds.</b> The firm gives up dividends and gets higher earnings later. The price already contains both.</p>"
        "<p><b>Step 3: say it in words.</b> Is the number a cost, a gain or a forecast? Today's money or later?</p>"
        "<p><b>Watch out:</b> everything the market expects is already in today's price. So PVGO is not a price rise that will come.</p>"),
    q="<p>The share of a firm with equity only costs NOK 130. Without growth it would be worth NOK 100, so PVGO is NOK 30.</p><p>What does this PVGO tell you?</p>",
    alternativer=[
        R("The firm's future investments are worth NOK 30 per share more today than they cost"),
        F("The share price will rise by NOK 30 when the firm starts to grow",
          "The growth is already in today's price. That is why the share costs more than it would without growth."),
        F("The share costs NOK 30 more than it should, given what the firm earns today",
          "PVGO is not a pricing mistake. Investors pay for investments that are expected to earn more than they require."),
        F("The firm plans to reinvest NOK 30 per share in the years to come",
          "That would be the cost of the investments. PVGO is what they are worth beyond the cost."),
    ],
    kort=f"<p><b>Value beyond the cost.</b> {E0}/{rE} is the firm without growth. The rest of the price is what the market pays for future investments, after the dividends they "
         "cost.</p>",
    full="<p><b>Two parts of a price.</b> The first part is the firm as it is today. It pays out all its earnings and never grows. The second part, PVGO, is what the chance to invest "
         "is worth.</p>"
         f"<p><b>Step 1: the part without growth.</b> {E0}/{rE} = 100. You could get this by never investing.</p>"
         "<p><b>Step 2: the rest.</b> 130 − 100 = 30. The market pays this because it expects the firm to invest at a ROE above the required return.</p>"
         "<p><b>Step 3: why it is net of cost.</b> To grow, the firm must pay out less. The price is the value of the dividends that are left, so the cost is already taken out.</p>"
         "<p><b>An example of one investment.</b> The firm keeps NOK 10 and earns 13% on it for ever. Shareholders require 10%. The yearly gain is 1.3, worth 1.3/10% = 13 when the "
         "investment is made. The cost was 10. The investment adds 3. PVGO is the sum of all such gains, discounted to today.</p>"
         "<p><b>What it does not say.</b> It does not promise a price rise. If the investments turn out as expected, shareholders just earn the return they require.</p>"
         "<p><b>Remember:</b> PVGO is the value today of what future investments give beyond what they cost.</p>",
)

_v2_u, _v2_p = 12 / 0.08, 12 * 1.03 * 0.4 / (0.08 - 0.03)
statisk(
    "aksje-pvgoord-s02", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "Growth is not free. The firm pays for it with dividends it does not pay out.",
        f"{G}. PVGO is positive when ROE is above {rE} and negative when it is clearly below.",
        "<p><b>Step 1: where does growth come from?</b> From money the firm keeps and invests.</p>"
        "<p><b>Step 2: what does it cost?</b> The dividends shareholders would have had.</p>"
        "<p><b>Step 3: when is the cost larger than the gain?</b> Compare what the money earns with what shareholders require.</p>"
        "<p><b>Watch out:</b> a firm can grow every single year and still destroy value. Higher earnings are not enough. They must be high enough compared with the money that was "
        "put in.</p>"),
    q="<p>The earnings of a firm grow by 3% a year for ever. Still its PVGO is negative.</p><p>What explains this?</p>",
    alternativer=[
        R("The firm earns less on what it reinvests than its shareholders require"),
        F("The market expects the growth to stop within a few years",
          "If growth stopped, the firm could pay out everything and PVGO would be zero. Here the growth itself pulls the price down."),
        F("The growth rate is lower than the return that shareholders require",
          "It is always lower in Gordon's formula, also in good firms. The comparison that matters is ROE against the required return."),
        F("The firm pays out more in dividends every year than it earns",
          "Then it could not grow. Growth means that the firm keeps a part of its earnings."),
    ],
    kort=f"<p><b>ROE is below {rE}.</b> The firm grows by investing at a return its shareholders find too low. The dividends it gives up are worth more than the growth it gets.</p>",
    full="<p><b>Growth has a cost.</b> A firm that grows must keep money. Shareholders lose those dividends. If the money earns too little, the loss is larger than the gain and the share is "
         "worth less than without growth.</p>"
         f"<p><b>Step 1: without growth.</b> Let earnings be NOK 12 and the required return 8%. If the firm pays out everything, the share is worth 12/8% = {_t(_v2_u, 0)}.</p>"
         f"<p><b>Step 2: with growth.</b> The firm keeps 60% and earns a ROE of 5% on it. Growth is 5% × 60% = 3%. Next year's dividend is 12 × 1.03 × 40% = {_t(12 * 1.03 * 0.4)}. "
         f"The share is worth {_t(12 * 1.03 * 0.4)}/(8% − 3%) = {_t(_v2_p)}.</p>"
         f"<p><b>Step 3: PVGO.</b> {_t(_v2_p)} − {_t(_v2_u, 0)} = {_t(_v2_p - _v2_u)}. The firm grows every year and is worth a third less because of it.</p>"
         "<p><b>What the board should do.</b> Pay out everything. The share price would jump to the value without growth. Earnings would stand still, but shareholders would be "
         "richer.</p>"
         "<p><b>Remember:</b> the sign of PVGO shows whether growth is worth its cost. Growth in earnings alone does not tell you.</p>",
)

statisk(
    "aksje-pvgoord-s03", tema="aksje", type="paastand",
    hjelp=hjelp3(
        "What do shareholders have today and what would they have with the new plan?",
        f"Share price = {E0}/{rE} + PVGO. Only PVGO changes when one plan replaces another and the risk stays the same.",
        "<p><b>Step 1: write today's price</b> as the value without growth plus today's PVGO.</p>"
        "<p><b>Step 2: write the new price</b> with the new PVGO.</p>"
        "<p><b>Step 3: subtract.</b> The value without growth cancels, since earnings and required return are the same.</p>"
        "<p><b>Watch out:</b> compare with what the new plan replaces. A positive PVGO shows that a plan is better than no growth at all. That is a different question.</p>"),
    q="<p>The share price of a firm contains a PVGO of NOK 40. The board considers a new plan that would replace the present one, with the same risk. With the new plan PVGO would be "
      "NOK 25. The chair says that the plan creates value, since its PVGO is positive.</p><p>What do you answer?</p>",
    alternativer=[
        R("The share price would fall by NOK 15, so the board should keep the present plan"),
        F("The chair is right. The share price would rise by NOK 25",
          "That would be right if the market expected no growth today. But the price already contains a better plan."),
        F("The chair is right, because a positive PVGO always means that shareholders gain",
          "Compared with no growth, yes. But shareholders already own a plan with a higher PVGO."),
        F("The chair is wrong, because PVGO must be higher than the value of the firm without growth",
          "There is no such rule. Compare the PVGO of the new plan with the PVGO of the plan it replaces."),
    ],
    kort="<p><b>Keep the present plan.</b> The value without growth is the same in both cases. PVGO goes from 40 to 25, so the share price falls by 15.</p>",
    full=f"<p><b>Compared with what?</b> PVGO compares a plan with a firm that never grows. The board has another question. It must compare the new plan with the one it already "
         "has.</p>"
         f"<p><b>Step 1: today's price.</b> {E0}/{rE} + 40.</p>"
         f"<p><b>Step 2: the price with the new plan.</b> {E0}/{rE} + 25. Earnings today and the required return are the same, so the first part does not change.</p>"
         "<p><b>Step 3: the change.</b> 25 − 40 = −15. Shareholders lose NOK 15 per share.</p>"
         "<p><b>When the chair would be right.</b> If the share price today contained no growth, PVGO would be 0. Then a plan with a PVGO of 25 would raise the price by 25. Always check "
         f"what the market expects now. A share price above {E0}/{rE} tells you that growth is already in it.</p>"
         "<p><b>How the exam asks.</b> You get today's share price, find the growth in it and then value a new plan. The last step is to compare the new price with today's price, not with "
         f"{E0}/{rE}.</p>"
         "<p><b>Remember:</b> a plan must beat the plan it replaces. A positive PVGO only shows that it beats doing nothing.</p>",
)

_v4 = [6 * (1 + g) * 0.7 / (0.09 - g) for g in (0.054, 0.036)]
statisk(
    "aksje-pvgoord-s04", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "There are two questions. What did the market pay for before the news? Is a new investment still worth its cost?",
        f"A lower ROE gives lower growth, so PVGO falls. A new investment is still good as long as ROE is above {rE}.",
        "<p><b>Step 1: the share price.</b> The old price was built on the old ROE. What happens to growth and PVGO when ROE falls?</p>"
        "<p><b>Step 2: the decision.</b> Look forward only. Compare the new ROE with the required return.</p>"
        "<p><b>Step 3: put the two together.</b></p>"
        "<p><b>Watch out:</b> bad news and a bad investment are two different things. The price reacts to the change in ROE. The decision depends on its level.</p>"),
    q="<p>News arrives. A firm can earn only 12% on its future investments and not 18%, as the market believed. Shareholders require 9%. The firm keeps the same part of its earnings as "
      "before.</p><p>What happens to the share price? Should the firm go on investing?</p>",
    alternativer=[
        R("The price falls, but the firm should go on investing"),
        F("The price falls and the firm should stop investing",
          "Worse than before is not the same as bad. The new ROE is still above what shareholders require."),
        F("The price does not change and the firm should go on investing",
          "The old price was built on a higher ROE. With the new one growth is lower, so PVGO falls."),
        F("The price does not change, but the firm should stop investing",
          "The price does react, because the market expected more. And the new ROE is still above the required return, so investing is right."),
    ],
    kort="<p><b>Lower price, same decision.</b> PVGO falls because each krone reinvested gives less than expected. But 12% is still above 9%, so each krone kept is worth more than one krone.</p>",
    full="<p><b>The price looks at changes, the decision looks at levels.</b> The share price already contained what the market expected. When the expectation falls, so does the price. "
         "The decision about new investment does not care about old hopes. It asks only whether the next krone earns enough.</p>"
         f"<p><b>Step 1: before the news.</b> Let earnings be NOK 6 and let the firm keep 30%. Growth is 18% × 30% = 5.4%. The price is 6 × 1.054 × 70%/(9% − 5.4%) = {_t(_v4[0])}.</p>"
         f"<p><b>Step 2: after the news.</b> Growth is 12% × 30% = 3.6%. The price is 6 × 1.036 × 70%/(9% − 3.6%) = {_t(_v4[1])}.</p>"
         f"<p><b>Step 3: should the firm stop?</b> Then the share would be worth 6/9% = {_t(6 / 0.09)}. That is lower still. So the firm should go on.</p>"
         f"<p><b>In terms of PVGO.</b> It falls from {_t(_v4[0] - 6 / 0.09)} to {_t(_v4[1] - 6 / 0.09)}, but it is still positive.</p>"
         "<p><b>Remember:</b> a falling share price does not prove that a firm invests badly. It proves that the market expected more.</p>",
)

statisk(
    "aksje-pvgoord-s05", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "Split each share price into the value without growth and the value of growth. Which part can differ here?",
        f"{P0} = {E0}/{rE} + PVGO. Earnings and risk are the same in both firms.",
        f"<p><b>Step 1: the part without growth.</b> {E0}/{rE}. Is it the same in both firms?</p>"
        "<p><b>Step 2: the rest of the price.</b> It must explain the whole difference.</p>"
        "<p><b>Step 3: what drives that part?</b> How much the firm can invest and what it earns on it, compared with what shareholders require.</p>"
        "<p><b>Watch out:</b> the price is the value of all future dividends, not only of the next one. A firm that keeps more to grow may well pay less next year.</p>"),
    q="<p>Firm X and firm Y have just reported the same earnings per share and have the same risk. Both have equity only. The share of X costs NOK 150 and the share of Y costs NOK 90.</p>"
      "<p>What explains the difference?</p>",
    alternativer=[
        R("The market expects X to find better investments, so its PVGO is NOK 60 higher"),
        F("X must pay the larger dividend next year, because a share price is the value of dividends",
          "It is the value of all future dividends. X may well pay less next year if it keeps more to grow."),
        F("Y is a bargain, because you get exactly the same earnings for a lower price",
          "You get the same earnings today, but not the same earnings later. A lower price is fair when there is less growth to pay for."),
        F("X is worth more without growth, because its share price is higher",
          "The value without growth depends on earnings and required return. Both are the same, so this part is equal in the two firms."),
    ],
    kort=f"<p><b>Growth opportunities.</b> {E0}/{rE} is the same in both firms. The whole gap of 60 must therefore be a difference in PVGO.</p>",
    full="<p><b>Find the part that differs.</b> A share price has two parts. The first depends on earnings today and the required return. The second depends on future investments.</p>"
         f"<p><b>Step 1: the part without growth.</b> {E0} is the same. The risk is the same, so {rE} is too. Then {E0}/{rE} is equal in the two firms.</p>"
         "<p><b>Step 2: the rest.</b> 150 − 90 = 60 must be the difference in PVGO. If the required return is 10% and earnings are 7.5, the part without growth is 75. Then PVGO is 75 in "
         "X and 15 in Y.</p>"
         "<p><b>Step 3: what it means.</b> The market expects X to invest more, to earn more on it or both. It does not say that X is a better buy. You pay for the better prospects. If they "
         "come true, both shares give the return shareholders require.</p>"
         "<p><b>The same with P/E.</b> With earnings of 7.5 the P/E is 20 in X and 12 in Y. The higher P/E comes from the higher PVGO.</p>"
         "<p><b>Remember:</b> same earnings and same risk, but different prices. Then the difference is what the market believes about future investments.</p>",
)

# ---------------------------------------------------------------- aksje-peord
statisk(
    "aksje-peord-s01", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "Arbitrage means a sure profit without any money of your own. Can your friend lose money on this?",
        f"{P0}/{E1} = payout ratio/({rE} − g). Growth is only one of three things that decide the P/E.",
        "<p><b>Step 1: recall what arbitrage requires.</b> No money down, no risk of a loss and a chance of a gain.</p>"
        "<p><b>Step 2: can the P/E ratios differ for a good reason?</b> Look at the formula. What else than growth is in it?</p>"
        "<p><b>Step 3: what happens if the prices do not move the way he hopes?</b></p>"
        "<p><b>Watch out:</b> two answers can agree on the conclusion and still give different reasons. Only one reason is right.</p>"),
    q="<p>Two breweries have a P/E of 24 and 17. Analysts expect the same growth in earnings for both. A friend wants to buy the one with the low P/E and sell the other one short. He calls "
      "it arbitrage.</p><p>What do you answer?</p>",
    alternativer=[
        R("It is a bet with risk. The firms can differ in payout and required return"),
        F("It is arbitrage. Equal growth means that the two P/E ratios must become equal",
          "Equal growth is not enough. A firm that has higher risk, or that must keep more to get the same growth, should have a lower P/E."),
        F("It is arbitrage. The short sale pays for the shares he buys, so it costs nothing",
          "That only makes it free to set up. Arbitrage also requires that you can never lose."),
        F("It is a bet with risk. P/E ratios are based on last year's earnings, which are out of date",
          "Newer earnings would not turn it into arbitrage. The two shares still give different and uncertain cash flows."),
    ],
    kort="<p><b>No arbitrage.</b> The two shares give different and uncertain dividends. The P/E can differ for good reasons and nothing forces the two ratios to meet. He can lose money.</p>",
    full="<p><b>What arbitrage is.</b> You buy and sell things that give exactly the same cash flows, at different prices. Then the gain is certain. Two breweries do not give the same cash "
         "flows, even if they look alike.</p>"
         f"<p><b>Step 1: what decides the P/E.</b> {P0}/{E1} = payout ratio/({rE} − g). Growth is only one of three numbers.</p>"
         f"<p><b>Step 2: same growth, different payout.</b> Let growth be 4% and the required return 9% in both. One firm has a ROE of 16% and must keep 25%. Its P/E is 75%/5% = {_t(15.0, 0)}. "
         f"The other has a ROE of 8% and must keep 50%. Its P/E is 50%/5% = {_t(10.0, 0)}.</p>"
         f"<p><b>Step 3: same growth, different risk.</b> With a payout of 75% and a required return of 10%, the P/E is 75%/6% = {_t(12.5, 1)} and not 15.</p>"
         "<p><b>Step 4: what can go wrong.</b> The expensive share can become even more expensive. The cheap one can get bad news. Then your friend loses on both sides.</p>"
         "<p><b>Is it a stupid trade?</b> Not necessarily. If he knows something the market does not, he may earn money. But that is a bet on his analysis.</p>"
         "<p><b>Remember:</b> a difference in P/E is a question, not an answer. Ask about ROE, payout and risk before you trade.</p>",
)

statisk(
    "aksje-peord-s02", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "A high P/E means a high price for each krone of earnings. Which reasons can investors have to pay that?",
        f"{P0}/{E0} = 1/{rE} + PVGO/{E0}. Which changes make the right side large?",
        f"<p><b>Step 1: the first part.</b> 1/{rE} is large when shareholders accept a low return.</p>"
        "<p><b>Step 2: the second part.</b> PVGO is large when the firm can invest much at a high ROE.</p>"
        "<p><b>Step 3: test each answer.</b> Would it raise the price compared with earnings, or lower it?</p>"
        "<p><b>Watch out:</b> earnings stand in the denominator. A year with very high earnings pulls the P/E down. And a ratio alone cannot tell you whether the price is wrong.</p>"),
    q="<p>A share has a P/E of 35. Most other shares have a P/E of around 15.</p><p>What can you say from this alone?</p>",
    alternativer=[
        R("The market expects valuable growth, accepts a low return on the share or both"),
        F("The share is too expensive compared with its earnings and should be sold",
          "A high price per krone of earnings can be fair. You must first compare growth and risk."),
        F("The firm pays out an unusually large part of its earnings to shareholders",
          "A firm that pays out everything has no growth to pay for. That gives a low P/E unless the required return is very low."),
        F("The firm had an unusually good year and reported very high earnings",
          "Earnings stand in the denominator, so high earnings give a low P/E. A bad year could explain it."),
    ],
    kort=f"<p><b>Growth, low required return or both.</b> {P0}/{E0} = 1/{rE} + PVGO/{E0}. The number alone does not tell you whether the share is too expensive.</p>",
    full=f"<p><b>Split the ratio.</b> {P0} = {E0}/{rE} + PVGO. Divide by {E0} and you get {P0}/{E0} = 1/{rE} + PVGO/{E0}. So a high P/E has two possible sources.</p>"
         f"<p><b>Source 1: a low required return.</b> With a required return of 10% the first part is 10. With 5% it is 20. Safe firms can therefore have a high P/E without much growth.</p>"
         "<p><b>Source 2: valuable growth.</b> If the first part is 10 and the P/E is 35, the remaining 25 must come from growth opportunities. The market then expects the firm to invest a lot at "
         "a ROE well above the required return.</p>"
         "<p><b>A trap: unusual earnings.</b> The P/E uses the earnings of one year. After a very bad year earnings are small and the P/E is high, although nothing good is expected. After a very "
         "good year it is low.</p>"
         "<p><b>Is the share too expensive?</b> Maybe, but the ratio cannot show it. You would have to believe that growth will be lower or that the risk is higher than the market thinks.</p>"
         "<p><b>Remember:</b> a high P/E says that the market expects a lot. It does not say that the market is wrong.</p>",
)

statisk(
    "aksje-peord-s03", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "Write the P/E formula and strike out everything that is equal in the two firms. What is left?",
        f"{P0}/{E1} = payout ratio/({rE} − g), with {G}.",
        "<p><b>Step 1: growth.</b> It follows from ROE and the payout ratio. Is it the same in the two firms?</p>"
        "<p><b>Step 2: the numerator.</b> The payout ratio is given.</p>"
        "<p><b>Step 3: what is left in the formula?</b> Find out in which direction it must differ to give the lower P/E.</p>"
        "<p><b>Watch out:</b> only one kind of risk raises the required return. Investors get no extra pay for risk they can diversify away. This is where the CAPM comes in.</p>"),
    q="<p>Firm X and firm Y have the same ROE and the same payout ratio, for ever. Both have equity only. X has a P/E of 11 and Y has a P/E of 16, both measured with next year's earnings.</p>"
      "<p>What explains the difference?</p>",
    alternativer=[
        R("X has higher systematic risk, so its shareholders require a higher return"),
        F("X grows more slowly, so investors pay less for each krone it earns",
          "Growth is ROE times the part that is kept. Both are the same in the two firms, so growth is too."),
        F("X has lower earnings per share, so each of its shares costs less than a share in Y",
          "Lower earnings give a lower price, but the ratio between them stays the same."),
        F("X has more risk of its own kind, which investors can remove by diversifying",
          "Investors are not paid for risk they can diversify away. Only systematic risk raises the required return."),
    ],
    kort=f"<p><b>Higher systematic risk in X.</b> {P0}/{E1} = payout ratio/({rE} − g). Payout and growth are equal, so only {rE} can differ. The CAPM says that it is higher when beta is higher.</p>",
    full=f"<p><b>Strike out what is equal.</b> {P0}/{E1} = payout ratio/({rE} − g). The payout ratio is the same. Growth is ROE times the part that is kept, so it is the same too. Only {rE} is "
         "left.</p>"
         f"<p><b>Step 1: the direction.</b> A higher {rE} makes the denominator larger and the P/E lower. X has the lower P/E, so X has the higher required return.</p>"
         "<p><b>Step 2: numbers.</b> Let ROE be 12% and the payout ratio 60% in both firms. Growth is 12% × 40% = 4.8%. A P/E of 11 means a required return of 60%/11 + 4.8% = "
         f"{_p2(0.6 / 11 + 0.048)}. A P/E of 16 means 60%/16 + 4.8% = {_p2(0.6 / 16 + 0.048)}.</p>"
         "<p><b>Step 3: where a higher required return comes from.</b> In the CAPM only beta makes a difference between firms. So X must have the higher beta, which means more systematic risk.</p>"
         "<p><b>Why not all risk?</b> A fire at one factory is bad for that firm, but it disappears in a large portfolio. Investors get no extra return for it.</p>"
         "<p><b>Remember:</b> three things decide the P/E: payout, growth and required return. When two of them are equal, the third explains the difference.</p>",
)

statisk(
    "aksje-peord-s04", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "The firm reinvests more, but at a ROE below what shareholders require. Is each extra krone worth keeping?",
        f"{P0}/{E1} = (1 − b)/({rE} − ROE × b), where b is the part that is reinvested.",
        "<p><b>Step 1: value one extra krone.</b> Kept for ever it is worth ROE divided by the required return.</p>"
        "<p><b>Step 2: compare with one krone paid out.</b> Does the share price rise or fall?</p>"
        "<p><b>Step 3: earnings next year are unchanged,</b> so the P/E moves with the price.</p>"
        "<p><b>Watch out:</b> check the reason as well. A smaller dividend next year follows from any increase in reinvestment, also a good one. So it cannot be what decides the direction.</p>"),
    q="<p>A firm earns a ROE of 8% on what it reinvests, while shareholders require 11%. The board raises the part of earnings it reinvests from 30% to 60%, for ever. Next year's earnings do not "
      "change.</p><p>What happens to the P/E, measured with next year's earnings?</p>",
    alternativer=[
        R("It falls, because each extra krone kept earns less than shareholders require"),
        F("It rises, because earnings will now grow twice as fast as before",
          "Growth does double, but it costs more than it gives. Investors pay less for each krone of earnings, not more."),
        F("It stays the same, because the payout ratio does not affect the value of a share",
          "That is true only when ROE is equal to the required return. Here it is lower."),
        F("It falls, because next year's dividend becomes smaller when the firm keeps more",
          "The direction is right, but not the reason. With a high ROE next year's dividend would also become smaller and the P/E would still rise."),
    ],
    kort=f"<p><b>It falls.</b> {P0}/{E1} goes from 70%/(11% − 2.4%) = {_t(0.7 / 0.086, 2)} to 40%/(11% − 4.8%) = {_t(0.4 / 0.062, 2)}. The firm grows faster, but at a ROE below what "
         "shareholders require.</p>",
    full="<p><b>Growth bought too dearly.</b> The firm takes money shareholders could have had and invests it at 8%. They require 11%. The more it does this, the less the share is worth.</p>"
         f"<p><b>Step 1: before.</b> Growth is 8% × 30% = 2.4%. {P0}/{E1} = 70%/(11% − 2.4%) = {_t(0.7 / 0.086)}.</p>"
         f"<p><b>Step 2: after.</b> Growth is 8% × 60% = 4.8%. {P0}/{E1} = 40%/(11% − 4.8%) = {_t(0.4 / 0.062)}.</p>"
         f"<p><b>Step 3: the best this firm can do.</b> Pay out everything. Then {P0}/{E1} = 1/11% = {_t(1 / 0.11)}. Each krone kept pulls the ratio down from there.</p>"
         f"<p><b>Turn ROE around.</b> With a ROE of 14% the same change would give 70%/(11% − 4.2%) = {_t(0.7 / 0.068)} before and 40%/(11% − 8.4%) = {_t(0.4 / 0.026)} after. Now the P/E rises, "
         "although next year's dividend falls just as much.</p>"
         "<p><b>What this shows.</b> The size of the next dividend does not decide the direction. ROE against the required return does.</p>"
         f"<p><b>Remember:</b> more reinvestment raises the P/E when ROE is above {rE} and lowers it when ROE is below. When they are equal, {P0}/{E1} = 1/{rE} whatever the firm keeps.</p>",
)

statisk(
    "aksje-peord-s05", tema="aksje", type="tolkning",
    hjelp=hjelp3(
        "Book value is the money put into the firm. The price is what investors think that money will earn.",
        f"{P0} = B<sub>0</sub> + B<sub>0</sub>(ROE − {rE})/({rE} − g). When is the second term negative?",
        "<p><b>Step 1: use the price-book formula</b> on the formula sheet. The price is below book when the second term is negative.</p>"
        "<p><b>Step 2: which part of it gives the sign?</b> The denominator is positive.</p>"
        "<p><b>Step 3: say it in words.</b> What does the market believe about the return on the money in the firm?</p>"
        "<p><b>Watch out:</b> book value is not a floor under the share price. It tells you what was paid, not what the assets are worth today. A firm can be profitable and still cost less than "
        "book.</p>"),
    q="<p>The share of a firm costs 70% of its book value per share.</p><p>What does this price tell you about what the market believes?</p>",
    alternativer=[
        R("The firm will earn less on its equity than shareholders require"),
        F("The firm will lose money every year from now on",
          "A loss is not needed. A small profit is enough to give a price below book when shareholders require more."),
        F("The assets are worth more than the share price, so the share is a bargain",
          "Book value is what was put into the firm. What it is worth depends on what it will earn."),
        F("The firm will stop growing and pay out all its earnings from now on",
          "That alone does not give a low price. A firm without growth that earns the required return is worth exactly its book value."),
    ],
    kort=f"<p><b>ROE below {rE}.</b> {P0} − B<sub>0</sub> = B<sub>0</sub>(ROE − {rE})/({rE} − g). The left side is negative, so the market expects ROE to be below the required return.</p>",
    full="<p><b>Book value plus goodwill.</b> The first part of the price is the money already in the firm. The second is goodwill: the value of earning more or less than shareholders require on that "
         "money. Here the goodwill is negative.</p>"
         f"<p><b>Step 1: the formula.</b> {P0}/B<sub>0</sub> = 1 + (ROE − {rE})/({rE} − g). It is below 1 only when ROE is below {rE}.</p>"
         f"<p><b>Step 2: an example.</b> Let the firm pay out everything, so g is 0. Then {P0}/B<sub>0</sub> = ROE/{rE}. With a required return of 10% a ratio of 0.7 means a ROE of 7%. The firm makes "
         "a profit every year. It is just too small.</p>"
         "<p><b>Step 3: what the firm should do.</b> Stop reinvesting at this ROE and pay out the money. If the assets can be sold for their book value, selling them would even give shareholders "
         "more.</p>"
         "<p><b>The opposite case.</b> Firms with strong brands or patents often cost several times their book value. The market expects a ROE far above the required return.</p>"
         "<p><b>Remember:</b> P/B above 1 means ROE above what shareholders require. P/B below 1 means ROE below it. The ratio says nothing about whether the share is a good buy.</p>",
)
