"""Prediksjon 5 for FIE402: ny runde etter prediksjon 2 og 4, pluss temaer som ikke er gått.

Kjør fra hvor som helst:  python3 -I fag/fie402/_pred/pred5_regn.py

Oppdraget står i docs/fie402-prediksjon-spek.md («Pred3 og videre»). Seks oppgaver,
10 · 10 · 20 · 20 · 20 · 20 poeng, 180 minutter (samme fordeling som pred1 og pred3):

- E1 (10) Governance med ny vinkel: aksjonærtiltak. En pensjonsfondspost på 2,5 % i et spredt eid
  amerikansk selskap, et aktivistfond med to forslag (styreplasser og et ekstraordinært utbytte),
  en stemmerådgiver med en standardregel og en say-on-pay-avstemning. Halen fra H2025 E6c («how
  would you vote? How will the market react to the vote results?»). Et navn alene gir høyst 1.
- E2 (10) Kapitalstruktur verbalt: belånt rekapitalisering i et modent, kontantrikt bryggeri.
  To fordeler, to kostnader og kursreaksjonen. NY RUNDE på begrunnelsen for hakkeordenen
  (pred2 E2 og pred4 E4 e): risikofri gjeld har samme verdi uansett hva ledelsen vet.
- E3 (20) Utbytte mot tilbakekjøp regnet under MM (A3 45 %): kurs cum og ex, tilbakekjøp til
  riktig kurs, hjemmelaget utbytte, utbytte finansiert med emisjon, hale om friksjoner.
- E4 (20) Verdsetting over tre år med konstant D/V: FCF med ΔNWC og avskrivning, r_U fra en
  sammenlignbar med gjeldsbeta fra CAPM, r_E, r_wacc, V^L, gjeldskapasitet, FTE og APV.
  Alle tre metodene gir samme verdi.
- E5 (20) Realopsjon: legge ned en flyrute etter ett år mot et gebyr. ρ fra en notert aksje som
  betaler utbytte ved t = 1 (kursene ved t = 1 er oppgitt etter utbyttet: fellen fra pred1).
  NY RUNDE på ρ mot reell sannsynlighet (pred2 E5 e og pred4 E5 e): halen krever risikopremien.
- E6 (20) Fusjon uten synergier: coinsurance med uavhengige tilstander (opptak 16, 1:28:43),
  kontroll av at ny senior gjeld med pålydende 70 henter verdien tilbake. NY RUNDE på egenkapital
  som call (pred4 E5 c): halen er opsjonsvisningen.

Skriptet regner hvert tall, asserter sjekkene (WACC = APV = FTE, summer, ρ mellom 0 og 1, at hver
kjent felle faller utenfor toleransen og at riktige svar med avrundede mellomtall faller innenfor)
og skriver pred5.json og pred5_svar.json i samme mappe. Er noe galt, skrives ingenting.
"""
import json
import os
import re
import sys

HER = os.path.dirname(os.path.abspath(__file__))
UT = os.path.join(HER, "pred5.json")
UT_SVAR = os.path.join(HER, "pred5_svar.json")
SID = "pred5"


# ------------------------------------------------------------------ hjelpere
def f(x, d=4):
    """Engelsk tallformat: tusenskille med komma, desimalpunktum, ekte minustegn."""
    r = round(x, d)
    if r == 0:
        r = 0.0
    s = f"{abs(r):,.{d}f}"
    return ("−" if r < 0 else "") + s


def sg(x, d=4):
    """Med fortegn: +1.2345 eller −1.2345."""
    return ("+" if round(x, d) > 0 else "") + f(x, d)


def pc(x, d=4):
    """Andel som prosent: 0.078067 -> 7.8067%."""
    return f(100 * x, d) + "%"


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol


def P(*avsnitt):
    return "".join(f"<p>{a}</p>" for a in avsnitt)


def tabell(hode, rader):
    h = "".join(f"<th>{x}</th>" for x in hode)
    r = ""
    for rad in rader:
        celler = []
        for i, x in enumerate(rad):
            celler.append(f'<td class="n">{x}</td>' if i > 0 else f"<td>{x}</td>")
        r += "<tr>" + "".join(celler) + "</tr>"
    return f'<table class="data"><tr>{h}</tr>{r}</table>'


def tall(navn, verdi, enhet, **kw):
    d = {"navn": navn, "verdi": verdi, "enhet": enhet}
    d.update(kw)
    return d


SVAR = {}


def svar(n, label, d):
    SVAR[f"{SID}:{n}:{label}"] = d


# feltnavn med fortegnsregel
N6C_D = "Change in the value of the bonds (negative for a fall)"
N6C_E = "Change in the value of the equity (negative for a fall)"
N5A_L = "Value at t = 1, weak demand (negative if below zero)"
N5C = "NPV today without the option (negative if below zero)"

# ================================================================== E3: utbytte mot tilbakekjøp under MM
N3 = 25.0                                # millioner aksjer
FCF3, R3 = 91.0, 0.065                   # driftsmidlene: evig FCF fra t = 1
CASH3 = 350.0                            # overskuddslikviditet
VOP3 = FCF3 / R3
E3V = VOP3 + CASH3
P0_3 = E3V / N3
assert near(VOP3, 1400) and near(P0_3, 70)
DIV3 = CASH3 / N3                        # ekstraordinært utbytte per aksje
PEX3 = (E3V - CASH3) / N3
assert near(PEX3, P0_3 - DIV3)
NREP3 = CASH3 / P0_3                     # tilbakekjøp til riktig kurs
NIGJEN3 = N3 - NREP3
PREP3 = (E3V - CASH3) / NIGJEN3
assert near(PREP3, P0_3)                 # kursen er uendret
HOLD3 = 40000.0                          # investorens aksjer
CASHONSKE3 = HOLD3 * DIV3                # kontanter som utbyttet ville gitt
SELG3 = CASHONSKE3 / P0_3
FORM3 = (HOLD3 - SELG3) * PREP3 + CASHONSKE3
FORM3_UTB = HOLD3 * PEX3 + CASHONSKE3
assert near(FORM3, FORM3_UTB) and near(FORM3, HOLD3 * P0_3)
assert near((HOLD3 - SELG3) / NIGJEN3, HOLD3 / N3)       # samme eierandel
DIV3E = 5.0                              # utbytte finansiert med emisjon
UTB3E = DIV3E * N3
PEX3E = (E3V - UTB3E) / N3               # emisjon til kurs etter utbyttet
NNY3 = UTB3E / PEX3E
assert near((N3 + NNY3) * PEX3E, E3V)    # kontantene er tilbake
assert near(PEX3E + DIV3E, P0_3)         # eksisterende aksjonærer har samme formue
# feller
NREP3_FELLE = CASH3 / PEX3               # tilbakekjøp delt på ex-kurs
SELG3_FELLE = CASHONSKE3 / PEX3
NNY3_FELLE = UTB3E / P0_3                # emisjon til gammel kurs
PEX3_FELLE_CASH = VOP3 / N3              # kontantene glemt
assert abs(NREP3_FELLE - NREP3) / NREP3 > 0.05

# ================================================================== E4: verdsetting over tre år
RF4, RM4 = 0.04, 0.09
MRP4 = RM4 - RF4
BE_C, DE_C, RD_C = 1.36, 0.6, 0.055      # Hedegaard Fiber
BD_C = (RD_C - RF4) / MRP4
WD_C = DE_C / (1 + DE_C)
BU4 = (1 - WD_C) * BE_C + WD_C * BD_C
RU4 = RF4 + BU4 * MRP4
assert near(BD_C, 0.3) and near(RU4, 0.088125)
assert near((1 - WD_C) * (RF4 + BE_C * MRP4) + WD_C * RD_C, RU4)   # samme r_U med avkastninger
DV4, RD4, TAU4 = 0.30, 0.05, 0.22
CAP4 = 360.0
DEP4 = CAP4 / 3
EBITDA4 = [170.0, 190.0, 150.0]
NWC4 = [24.0, 30.0, 27.0, 0.0]           # ved t = 0, 1, 2, 3
DNWC4 = [NWC4[t + 1] - NWC4[t] for t in range(3)]
UTLEGG4 = CAP4 + NWC4[0]


def fcf(ebitda, dep, dnwc):
    return (ebitda - dep) * (1 - TAU4) + dep - dnwc


FCF4 = [fcf(EBITDA4[t], DEP4, DNWC4[t]) for t in range(3)]
assert near(FCF4[0], 153) and near(FCF4[1], 177.6) and near(FCF4[2], 170.4)


def kjede(ru, rd=RD4, d=DV4):
    re_ = ru + d / (1 - d) * (ru - rd)
    rw = (1 - d) * re_ + d * rd * (1 - TAU4)
    assert near(rw, ru - d * TAU4 * rd)
    v = [0.0] * 4
    for t in (2, 1, 0):
        v[t] = (FCF4[t] + v[t + 1]) / (1 + rw)
    dd = [d * x for x in v]
    fcfe = [FCF4[t] - (1 - TAU4) * rd * dd[t] + dd[t + 1] - dd[t] for t in range(3)]
    e0 = sum(fcfe[t] / (1 + re_) ** (t + 1) for t in range(3))
    vu = sum(FCF4[t] / (1 + ru) ** (t + 1) for t in range(3))
    ts = [TAU4 * rd * dd[t] for t in range(3)]
    pvts = sum(ts[t] / (1 + ru) ** (t + 1) for t in range(3))
    return dict(re=re_, rw=rw, v=v, d=dd, fcfe=fcfe, e0=e0, vu=vu, ts=ts, pvts=pvts)


K4 = kjede(RU4)
RE4, RW4, VL4, D4, FCFE4, E04 = K4["re"], K4["rw"], K4["v"], K4["d"], K4["fcfe"], K4["e0"]
VU4, TS4, PVTS4 = K4["vu"], K4["ts"], K4["pvts"]
NPV4 = VL4[0] - UTLEGG4
assert NPV4 > 0
assert near(VU4 + PVTS4, VL4[0], 1e-9)                    # WACC = APV
assert near(E04, VL4[0] - D4[0], 1e-9)                    # FTE = WACC
assert near(E04 + D4[0], VU4 + PVTS4, 1e-9)               # FTE = APV
assert RW4 < RU4 < RE4
# FTE år for år: E_{t-1}(1 + r_E) = FCFE_t + E_t
E4T = [VL4[t] - D4[t] for t in range(4)]
for t in range(3):
    assert near(E4T[t] * (1 + RE4), FCFE4[t] + E4T[t + 1], 1e-9)
# feller
FCF4_FELLE_EBITDA = [EBITDA4[t] * (1 - TAU4) - DNWC4[t] for t in range(3)]
FCF4_FELLE_UTEN_NWC = [fcf(EBITDA4[t], DEP4, 0) for t in range(3)]
FCF4_FELLE_NIVAA = [fcf(EBITDA4[t], DEP4, NWC4[t + 1]) for t in range(3)]
BU4_FELLE_BD0 = (1 - WD_C) * BE_C
RU4_FELLE_BD0 = RF4 + BU4_FELLE_BD0 * MRP4
RU4_FELLE_DE = RF4 + ((1 - DE_C) * BE_C + DE_C * BD_C) * MRP4   # D/E brukt som vekt
RE4_FELLE_DE = RU4 + DE_C * (RU4 - RD4)                          # tvillingens D/E
RE4_FELLE_DV = RU4 + DV4 * (RU4 - RD4)                           # D/V i stedet for D/E
RW4_FELLE_PRE = (1 - DV4) * RE4 + DV4 * RD4                      # uten (1 − τ)
_v = 0.0
for t in (2, 1, 0):
    _v = (FCF4[t] + _v) / (1 + RW4_FELLE_PRE)
VL4_FELLE_PRE = _v
FCFE4_FELLE_SKATT = [FCF4[t] - RD4 * D4[t] + D4[t + 1] - D4[t] for t in range(3)]   # renter uten skatteskjold
FCFE4_FELLE_UTENLAAN = [FCF4[t] - (1 - TAU4) * RD4 * D4[t] for t in range(3)]      # netto opplåning glemt
E04_FELLE_RU = sum(FCFE4[t] / (1 + RU4) ** (t + 1) for t in range(3))
E04_FELLE_UTENLAAN = sum(FCFE4_FELLE_UTENLAAN[t] / (1 + RE4) ** (t + 1) for t in range(3))
PVTS4_ME = sum(TS4[t] / ((1 + RU4) ** t * (1 + RD4)) for t in range(3))   # Miles-Ezzell
assert near(PVTS4_ME, 2.6450, 5e-5)
PVTS4_FELLE_RD = sum(TS4[t] / (1 + RD4) ** (t + 1) for t in range(3))
PVTS4_FELLE_TAUD = TAU4 * D4[0]
VU4_FELLE_RW = VL4[0]
D4_FELLE_NPV = DV4 * NPV4
# riktige svar med avrundede mellomtall
K4_RUND = kjede(round(RU4, 4))

# ================================================================== E5: legge ned en flyrute
RF5 = 0.04
I5 = 150.0
CH5, CL5 = 18.0, -5.0                    # netto kontantstrøm per år fra t = 1
GEB5 = 15.0                              # gebyr for å legge ned ved t = 1
P_REELL5 = 0.65                          # analytikernes sannsynlighet for sterk etterspørsel
FAKT5 = 1 + 1 / RF5                      # verdien ved t = 1 av 1 per år fra og med t = 1
VH5 = CH5 * FAKT5
VL5 = CL5 * FAKT5
assert near(VH5, 468) and near(VL5, -130)
S0_5, DH5, DL5, PH5, PL5 = 38.0, 2.5, 1.0, 52.0, 28.0
SU5, SD5 = DH5 + PH5, DL5 + PL5
RHO5 = ((1 + RF5) * S0_5 - SD5) / (SU5 - SD5)
assert 0 < RHO5 < 1 and RHO5 < P_REELL5
assert near((RHO5 * SU5 + (1 - RHO5) * SD5) / (1 + RF5), S0_5)
LUKK5 = CL5 - GEB5                       # svak etterspørsel, lagt ned: kontantstrøm ved t = 1 minus gebyr
FORTS5 = CL5 / RF5                       # verdien ved t = 1 av å fortsette fra t = 2
assert -GEB5 > FORTS5                    # å legge ned er riktig i svak tilstand
assert CH5 / RF5 > -GEB5                 # og feil i sterk


def rute(rho, geb=GEB5, cl_lukk=None):
    lav = CL5 - geb if cl_lukk is None else cl_lukk
    uten = -I5 + (rho * VH5 + (1 - rho) * VL5) / (1 + RF5)
    med = -I5 + (rho * VH5 + (1 - rho) * max(lav, VL5)) / (1 + RF5)
    return uten, med


NPV5_UTEN, NPV5_MED = rute(RHO5)
OPS5 = NPV5_MED - NPV5_UTEN
assert NPV5_UTEN < 0 < NPV5_MED
assert near(OPS5, (1 - RHO5) * (LUKK5 - VL5) / (1 + RF5))


def geb_maks(rho):
    # −I + [ρ VH + (1 − ρ)(CL − K)]/(1 + r_f) = 0
    k = (rho * VH5 - I5 * (1 + RF5)) / (1 - rho) + CL5
    assert -k > FORTS5                   # å legge ned er fortsatt riktig ved dette gebyret
    assert near(rute(rho, k)[1], 0, 1e-9)
    return k


GEBMAX5 = geb_maks(RHO5)
GEB_GRENSE5 = -FORTS5                    # over dette gebyret blir ruten aldri lagt ned
assert GEBMAX5 < GEB_GRENSE5
# feller
RHO5_FELLE_EX = ((1 + RF5) * S0_5 - PL5) / (PH5 - PL5)   # kursene uten utbyttet ved t = 1
RHO5_FELLE_CE = (S0_5 - SD5) / (SU5 - SD5)               # uten sikkerhetsekvivalent
assert abs(RHO5_FELLE_EX - RHO5) > 0.05 and abs(RHO5 - (1 - RHO5)) > 0.15
VH5_FELLE = CH5 / RF5                                    # kontantstrømmen ved t = 1 glemt
VL5_FELLE = CL5 / RF5
NPV5_UTEN_FELLE_REELL = -I5 + (P_REELL5 * VH5 + (1 - P_REELL5) * VL5) / (1 + RF5)
NPV5_MED_FELLE_REELL = -I5 + (P_REELL5 * VH5 + (1 - P_REELL5) * LUKK5) / (1 + RF5)
NPV5_MED_FELLE_NULL = rute(RHO5, cl_lukk=0.0)[1]          # svak tilstand satt til 0
NPV5_MED_FELLE_UTENCF = rute(RHO5, cl_lukk=-GEB5)[1]      # kontantstrømmen ved t = 1 glemt
NPV5_MED_FELLE_EXRHO = rute(RHO5_FELLE_EX)[1]
GEB5_FELLE_UTENCF = (RHO5 * VH5 - I5 * (1 + RF5)) / (1 - RHO5)
RHO5_RUND = round(RHO5, 4)

# ================================================================== E6: coinsurance
RF6 = 0.05
PA6, PB6 = 0.6, 0.5                      # sannsynlighet for god tilstand (uavhengige)
AH, AL, FA6 = 260.0, 90.0, 150.0         # Kalvøya
BH, BL, FB6 = 180.0, 50.0, 100.0         # Granfoss
assert AL < FA6 < AH and BL < FB6 < BH
DA6 = (PA6 * FA6 + (1 - PA6) * AL) / (1 + RF6)
EA6 = PA6 * (AH - FA6) / (1 + RF6)
DB6 = (PB6 * FB6 + (1 - PB6) * BL) / (1 + RF6)
EB6 = PB6 * (BH - FB6) / (1 + RF6)
VA6 = (PA6 * AH + (1 - PA6) * AL) / (1 + RF6)
VB6 = (PB6 * BH + (1 - PB6) * BL) / (1 + RF6)
assert near(DA6 + EA6, VA6) and near(DB6 + EB6, VB6)
F6 = FA6 + FB6
TILST = [  # (navn, sannsynlighet, verdi)
    ("Both good", PA6 * PB6, AH + BH),
    ("Kalvøya good, Granfoss bad", PA6 * (1 - PB6), AH + BL),
    ("Kalvøya bad, Granfoss good", (1 - PA6) * PB6, AL + BH),
    ("Both bad", (1 - PA6) * (1 - PB6), AL + BL),
]
assert near(sum(p for _, p, _ in TILST), 1)
DM6 = sum(p * min(F6, v) for _, p, v in TILST) / (1 + RF6)
EM6 = sum(p * max(v - F6, 0) for _, p, v in TILST) / (1 + RF6)
VM6 = sum(p * v for _, p, v in TILST) / (1 + RF6)
assert near(DM6 + EM6, VM6) and near(VM6, VA6 + VB6)     # ingen synergier
assert [v >= F6 for _, _, v in TILST] == [True, True, True, False]   # bare begge dårlige misligholder
DD6 = DM6 - (DA6 + DB6)
DE6 = EM6 - (EA6 + EB6)
assert DD6 > 0 and near(DD6, -DE6)
# put-visningen
PUTA6 = (1 - PA6) * (FA6 - AL) / (1 + RF6)
PUTB6 = (1 - PB6) * (FB6 - BL) / (1 + RF6)
PUTM6 = sum(p * max(F6 - v, 0) for _, p, v in TILST) / (1 + RF6)
assert near(DA6, FA6 / (1 + RF6) - PUTA6) and near(DM6, F6 / (1 + RF6) - PUTM6)
assert near(DD6, PUTA6 + PUTB6 - PUTM6)
MAAL6 = (DA6 + DB6) * (1 + RF6)          # gamle obligasjoners forventede betaling ved t = 1 som gir verdien før


def gamle(x):
    """Verdien ved t = 1 (forventet) av de gamle obligasjonene når ny senior gjeld har pålydende x."""
    return sum(p * min(F6, max(v - x, 0)) for _, p, v in TILST)


# stykkevis: knekkpunktene der en ny tilstand begynner å misligholde
KNEKK6 = sorted(v - F6 for _, _, v in TILST if v - F6 > 0)       # 20, 60, 190
assert KNEKK6 == [20.0, 60.0, 190.0]
lo, hi = 0.0, min(v for _, _, v in TILST)                        # ny gjeld risikofri: x ≤ 140
for _ in range(200):
    mid = (lo + hi) / 2
    if gamle(mid) > MAAL6:
        lo = mid
    else:
        hi = mid
X6 = (lo + hi) / 2
assert near(X6, 70, 1e-7)
X6 = 70.0
assert near(gamle(X6), MAAL6, 1e-9)
assert X6 <= min(v for _, _, v in TILST)                         # den nye obligasjonen er risikofri
PROV6 = X6 / (1 + RF6)
EKX6 = sum(p * max(v - X6 - F6, 0) for _, p, v in TILST) / (1 + RF6)
assert near(EKX6 + PROV6, EA6 + EB6)                             # aksjonærene har verdien tilbake
GAMLE_20 = gamle(20.0)
GAMLE_60 = gamle(60.0)
assert near(GAMLE_20, 224) and near(GAMLE_60, 208)
# feller
X6_FELLE_LL = (gamle(0) - MAAL6) / (1 - PA6) / (1 - PB6)         # bare «begge dårlige» med
X6_FELLE_TO = 20 + (GAMLE_20 - MAAL6) / 0.4                      # to tilstander med
assert near(X6_FELLE_LL, 135) and near(X6_FELLE_TO, 77.5)
DA6_FELLE_UDISK = DA6 * (1 + RF6)
DM6_FELLE_ENKEL = ((1 - (1 - PA6) * (1 - PB6)) * F6 + (1 - PA6) * (1 - PB6) * (AL + BL)) / (1 + RF6) + 1e-9
EM6_FELLE_SUM = EA6 + EB6

# ================================================================== tekstene
# ---------------------------------------------------------------- E1
e1 = {
    "n": 1,
    "title": "Governance",
    "points": 10,
    "topic": "Corporate governance",
    "chapters": [27],
    "merke": "Ny vinkel: aksjonærenes stemme på generalforsamlingen, med halen fra H2025 E6c · "
             "governance som teori 90 %, denne vinkelen 10 %",
    "body": P(
        "You manage a 2.5% stake in Quenby Home Goods Inc., a widely held US retailer, for "
        "Vestholm Pension, a Swedish pension fund. No shareholder owns more than 5%. Quenby holds "
        "$1.1 billion of cash it has no good use for, its share price has fallen 30% behind its "
        "peers over three years and the CEO, who also chairs the board, has proposed two "
        "acquisitions outside the core business.",
        "At the coming annual meeting Pembroke Hill Capital, an activist hedge fund with 4%, asks "
        "the shareholders to (i) elect two of its nominees as independent directors and (ii) pay "
        "out $800 million as a special dividend. A leading proxy advisor recommends voting for "
        "the two directors and against the dividend, since its standard policy opposes payouts "
        "that cut cash below a fixed share of sales. The meeting also holds a say-on-pay vote on "
        "a package that raises the CEO's pay by 40%, with a bonus tied to revenue growth.",
        "Answer in 2–3 sentences per question and use Quenby's facts.",
    ) + (
        "<ol><li>Why do most of Quenby's small shareholders not monitor the CEO and why does "
        "it pay more for Vestholm to do so? (2 points)</li>"
        "<li>How would you vote on each of Pembroke Hill's two proposals? How will the market "
        "react to the vote results if most shareholders vote like you and why might the "
        "reaction be small? (4 points)</li>"
        "<li>What does the proxy advisor do for investors and what is one weakness of "
        "following its advice here? (2 points)</li>"
        "<li>How would you vote on the CEO's pay and what can a say-on-pay vote achieve? "
        "(2 points)</li></ol>"
    ),
    "solution": P(
        "<b>Model answer (2–3 sentences per question).</b>",
        "<b>1. Free riding.</b> A small shareholder bears the whole cost of studying Quenby and "
        "voting but gets only a tiny fraction of any gain, which all owners share, so it is "
        "rational to free-ride on others or to vote «by the vibe» (recording 17, 24:14 to "
        "26:20). Vestholm's 2.5% means it captures 2.5% of every dollar of value it helps "
        "create, enough to pay an analyst to follow Quenby, but still too little to run a "
        "campaign alone; that is why it matters that an activist with 4% bears that cost.",
        "<b>2. The vote.</b> Vote <b>for both proposals</b>. Quenby holds $1.1 billion it cannot "
        "invest well and a CEO who also chairs the board is proposing acquisitions outside the "
        "core business: that is the free cash flow problem, where idle cash is spent on empire "
        "building. Two independent directors improve monitoring of the CEO and paying out "
        "$800 million takes the cash away before it is wasted. If the proposals pass, the share "
        "price should <b>rise</b>, because the market expects less of the cash to be wasted and "
        "the CEO to be watched more closely. The rise is only the surprise part: much of it is "
        "already in the price once the proxy advisor's recommendation and the activist's stake "
        "are known. If they fail, the price falls back. On the payment date the share drops by "
        "the dividend per share, which is not a loss.",
        "<b>3. The proxy advisor.</b> Firms such as ISS and Glass Lewis study the meeting agenda "
        "and recommend how to vote, which saves each investor the cost of analysing thousands of "
        "meetings; many investors follow them (recording 17, 55:52 to 56:30). The weakness is "
        "«one size fits all» (recording 17, 59:58 to 1:01:19): the advisor applies a fixed rule to "
        "every firm, so it opposes the dividend without asking whether Quenby can use the cash; "
        "investors who follow it blindly would vote against the payout that would protect "
        "them.",
        "<b>4. Say-on-pay.</b> Vote <b>against</b>: the pay rises by 40% while the shares lag the "
        "peers by 30%; a bonus tied to revenue growth rewards exactly the acquisitions that "
        "destroy value, since buying firms raises revenue. The vote is advisory, but a large "
        "vote against is a public signal that pushes the compensation committee to tie pay to "
        "long-term shareholder returns; directors who ignore it risk losing their seats "
        "next year.",
        "<b>Also accepted.</b> For 1: institutions have analyst teams and can afford monitoring. "
        "For 2: voting for the directors but against the dividend, if the answer argues that the "
        "new directors can stop the acquisitions and decide the payout; a fall in the price if "
        "the market had expected the proposals to pass; noting that the payout is irrelevant in "
        "a perfect market and helps only because of the agency problem. For 3: advisors may cater "
        "to large clients; investors outsource their judgement. For 4: a bonus on total "
        "shareholder return relative to peers or on return on capital instead of revenue.",
    ),
    "criteria": [
        "Points per question as stated. In each question a label alone («free riding», «agency "
        "problem», «one size fits all», «say-on-pay») earns at most 1 point; the rest needs the "
        "mechanism and a link to Quenby's facts (the idle cash, the 30% lag, the CEO as chair, "
        "the acquisitions, the 40% pay rise or the revenue bonus).",
        "Question 1 (2): small owners bear the full cost of monitoring but share the gain with "
        "everyone, so they free-ride (1); Vestholm captures 2.5% of the gain, which can cover "
        "the cost (1). That 2.5% is still small, so Vestholm relies on the activist or other "
        "institutions, is a plus, not required.",
        "Question 2 (4): a vote on each proposal with a reason tied to the idle cash, the "
        "acquisitions or the CEO as chair (2); market reaction: the price rises if the proposals "
        "pass because less cash will be wasted and monitoring improves; it falls back if they "
        "fail (1); why it may be small: the price already reflects the expected result (the "
        "proxy advisor's advice and the activist's stake are public), or the ex-dividend "
        "drop is not a loss (1). A vote without a reason from the case earns at most 1 of the "
        "first 2.",
        "Question 3 (2): what the advisor does and why investors use it (cheap research and "
        "recommendations) (1); one weakness with its consequence here: a fixed rule ignores "
        "Quenby's facts, investors follow blindly, or advice tilted to large clients (1).",
        "Question 4 (2): a vote with a reason from the case, for example a revenue bonus rewards "
        "the acquisitions (1); what the vote achieves: advisory, but a public signal that "
        "pressures the board to change pay (1).",
        "Each answer is 2–3 sentences. Length is not rewarded.",
    ],
}
svar(1, "", {"type": "tekst"})

# ---------------------------------------------------------------- E2
e2 = {
    "n": 2,
    "title": "Capital Structure",
    "points": 10,
    "topic": "Leverage and payout",
    "chapters": [8, 9, 10, 11],
    "merke": "Ny runde: begrunnelsen for alternativet fra prediksjon 2 og 4 · teorispørsmålet "
             "varslet i forelesning 4 (4:56 og 1:31:05) · kapitalstruktur verbalt 25 %",
    "body": P(
        "Eskdale Breweries plc is a mature UK brewer with stable cash flows, no debt, a large "
        "cash balance and few profitable investment opportunities. Its board proposes a leveraged "
        "recapitalisation: borrow an amount equal to about 40% of the firm's value and pay all of "
        "it out to the shareholders through a share repurchase.",
    ) + (
        "<ol><li>Give two benefits of the recapitalisation for Eskdale's shareholders "
        "(1–2 sentences each, 3 points).</li>"
        "<li>Give two costs: the costs of financial distress, with one direct and one indirect "
        "example, plus the agency costs of debt (1–2 sentences each, 3 points).</li>"
        "<li>What will probably happen to Eskdale's share price when the plan is announced and "
        "why? How would the market react if a similar firm announced an issue of new shares "
        "instead? Why do managers who need outside money prefer debt to equity? "
        "(4–5 sentences, 4 points)</li></ol>"
    ),
    "solution": P(
        "<b>Model answer.</b>",
        "<b>1a. Interest tax shield.</b> Interest is deductible, so the debt lowers Eskdale's "
        "taxes every year; with permanent debt D the shield is worth τ<sub>c</sub>D; in a "
        "recapitalisation that gain goes to the shareholders.",
        "<b>1b. Discipline (free cash flow).</b> A mature firm with spare cash and few good "
        "projects is tempted to spend it on empire building or negative-NPV acquisitions; "
        "interest payments are a hard commitment that takes the free cash flow out of the "
        "managers' hands (recording 04, 1:15:01 to 1:16:57 and 1:21:30 to 1:21:50).",
        "<b>2a. Costs of financial distress.</b> Direct: legal, court and adviser fees in "
        "bankruptcy, which can reach a large share of a small firm's value (recording 04, 27:14 "
        "to 27:32). Indirect: customers, suppliers and key staff leave a firm that may fail and "
        "assets may have to be sold in a fire sale below their value. Eskdale's stable cash flows "
        "keep the probability of distress low, so these costs are modest here.",
        "<b>2b. Agency costs of debt.</b> Once debt is risky, managers acting for the shareholders "
        "may pass up positive-NPV projects because most of the gain goes to the creditors (debt "
        "overhang: the firm forgoes positive-NPV projects), or take on risky projects that "
        "transfer wealth from creditors (risk shifting). Creditors foresee this and charge for "
        "it, so the shareholders bear the cost.",
        "<b>3. Announcement.</b> The price will probably <b>rise</b>: the tax shield is "
        "capitalised at once, the cash is less likely to be wasted and the plan sends a good "
        "signal, since managers commit to fixed interest payments only if they trust the "
        "future cash flows and buy back shares when they think the shares are cheap. An equity "
        "issue sends the opposite signal: managers who know more sell shares when they are "
        "overvalued, so investors cut the price on the announcement (recording 18, 47:55 to "
        "48:29). Managers prefer debt because risk-free debt is worth the same whatever the "
        "managers know, so investors cannot be overpaying for it and its issue reveals nothing; "
        "the value of equity depends most on the private information. Hence the pecking order: "
        "internal cash first, then debt, then equity (recording 04, 1:30:08 to 1:31:46).",
        "<b>Also accepted.</b> For 1: the signal that the managers trust the future cash flows "
        "and see the shares as cheap, which lifts the price; a higher return on equity alone is "
        "not a benefit (MM); a "
        "buyback avoids dividend taxes for some shareholders. For 2: lost flexibility for future "
        "projects; covenants. For 3: in a perfect market there would be no reaction (MM), so the "
        "rise comes from the frictions; debt that is safe has little sensitivity to the "
        "managers' information.",
    ),
    "criteria": [
        "Question 1 (3 points, 1.5 per benefit): the interest tax shield with why (interest is "
        "deductible; τ_c D for permanent debt; the gain goes to the shareholders) (1.5); "
        "discipline with the free cash flow mechanism (fixed interest takes cash away from "
        "managers who would otherwise waste it on empire building) and why it fits a mature, "
        "cash-rich firm (1.5). A label alone earns 0.5 of the 1.5.",
        "Question 2 (3 points, 1.5 per cost): financial distress with one direct (legal and "
        "administrative fees) and one indirect example (lost customers, suppliers or staff, fire "
        "sales) (1.5); an agency cost of debt with its mechanism (debt overhang: the firm "
        "forgoes positive-NPV projects; or risk shifting) (1.5). A label alone earns 0.5.",
        "Question 3 (4 points): the price probably rises (1); why: tax shield, less wasted free "
        "cash flow or the signal of confidence and undervaluation (1); an equity issue lowers "
        "the price because investors infer that managers sell overvalued shares (1); the reason "
        "for the pecking order: risk-free debt has the same value whatever the managers know, "
        "so it cannot be mispriced and its issue reveals nothing (1).",
        "Naming «the pecking order» or «less information-sensitive» without the reason in the "
        "last criterion earns nothing for that point.",
        "Each answer keeps to its sentence budget. Length is not rewarded.",
    ],
}
svar(2, "", {"type": "tekst"})

# ---------------------------------------------------------------- E3
e3_body = P(
    f"Merrion Instruments Inc. has {f(N3, 0)} million shares and no debt. Its operating assets "
    f"will produce a free cash flow of ${f(FCF3, 0)} million a year forever, the first one year "
    f"from now. Their cost of capital is {pc(R3, 1)}. In addition, Merrion holds "
    f"${f(CASH3, 0)} million of excess cash that it does not need for the business. Capital "
    "markets are perfect: there are no taxes, transaction costs or other frictions and all "
    "trades happen at fair prices.",
)

e3a = {
    "label": "a", "points": 3,
    "body": P("What is Merrion's equity worth today and what is the share price?"),
    "solution": P(
        f"<b>Operating assets.</b> A perpetuity: {f(FCF3, 0)}/{f(R3, 3)} = {f(VOP3, 0)}.",
        f"<b>Equity.</b> With no debt, equity = operating assets + cash = {f(VOP3, 0)} + "
        f"{f(CASH3, 0)} = <b>${f(E3V, 0)} million</b>.",
        f"<b>Share price.</b> {f(E3V, 0)}/{f(N3, 0)} = <b>${f(P0_3, 2)}</b>.",
    ),
    "criteria": [
        f"Equity {f(E3V, 0)} = {f(VOP3, 0)} + {f(CASH3, 0)} (1.5 points). Leaving out the cash "
        f"gives {f(VOP3, 0)}.",
        f"Price {f(P0_3, 2)} (1.5 points).",
    ],
}
svar(3, "a", {"type": "tall", "tall": [
    tall("Value of the equity", E3V, "$ m"),
    tall("Share price", P0_3, "$"),
]})

e3b = {
    "label": "b", "points": 3,
    "body": P("Merrion pays out all its excess cash as a special dividend right now. What is the "
              "dividend per share and what is the share price right after the dividend is "
              "paid?"),
    "solution": P(
        f"<b>Dividend.</b> {f(CASH3, 0)}/{f(N3, 0)} = <b>${f(DIV3, 2)}</b> per share.",
        f"<b>Ex-dividend price.</b> The cash has left the firm, so the equity is worth the "
        f"operating assets, {f(VOP3, 0)}: {f(VOP3, 0)}/{f(N3, 0)} = <b>${f(PEX3, 2)}</b>. The "
        f"price falls from {f(P0_3, 2)} (cum-dividend) by exactly the dividend.",
        f"<b>Check.</b> A shareholder has {f(PEX3, 2)} + {f(DIV3, 2)} = {f(P0_3, 2)} per share, "
        "as before: the dividend moves cash from the firm to the shareholders and creates "
        "nothing.",
    ),
    "criteria": [
        f"Dividend {f(DIV3, 2)} per share (1 point).",
        f"Ex-dividend price {f(PEX3, 2)} = cum-dividend price minus the dividend (2 points).",
    ],
}
svar(3, "b", {"type": "tall", "tall": [
    tall("Dividend per share", DIV3, "$"),
    tall("Share price right after the dividend", PEX3, "$"),
]})

e3c = {
    "label": "c", "points": 4,
    "body": P("Instead of the dividend, Merrion uses all its excess cash to repurchase shares in "
              "the market right now. How many shares does it repurchase and what is the share "
              "price right after?"),
    "solution": P(
        f"<b>Price at which it buys.</b> The repurchase is announced and done at the market "
        f"price. In a perfect market it creates no value, so the price stays at "
        f"{f(P0_3, 2)}.",
        f"<b>Shares.</b> {f(CASH3, 0)}/{f(P0_3, 2)} = <b>{f(NREP3)} million shares</b>, leaving "
        f"{f(N3, 0)} − {f(NREP3, 0)} = {f(NIGJEN3, 0)} million.",
        f"<b>Price after.</b> The equity is now the operating assets, {f(VOP3, 0)}, over "
        f"{f(NIGJEN3, 0)} million shares: {f(VOP3, 0)}/{f(NIGJEN3, 0)} = <b>${f(PREP3, 2)}</b>, "
        "unchanged (recording 05, 1:13:58 to 1:14:19).",
        f"<b>The trap.</b> Dividing by the ex-dividend price, {f(CASH3, 0)}/{f(PEX3, 2)} = "
        f"{f(NREP3_FELLE, 2)} million, buys more shares than the cash can pay for at the market "
        "price. The lecture calls dividing by the wrong price «the biggest mistake that people "
        "make» (recording 05, 1:09:12).",
    ),
    "criteria": [
        f"Shares repurchased at the market price: {f(CASH3, 0)}/{f(P0_3, 2)} = {f(NREP3, 0)} "
        f"million (2 points). {f(NREP3_FELLE, 2)} million (ex-dividend price) is the error.",
        f"Price after the repurchase {f(PREP3, 2)}, unchanged, with the reason (2 points).",
    ],
}
svar(3, "c", {"type": "tall", "tall": [
    tall("Number of shares repurchased", NREP3, "m shares", alt=[NREP3 * 1e6]),
    tall("Share price right after the repurchase", PREP3, "$"),
], "merknad": f"Fellen med ex-kursen ({NREP3_FELLE:.4f}) faller utenfor. alt godtar antallet skrevet "
              "ut. Kursen er lik (a): det er poenget med deloppgaven."})

e3d = {
    "label": "d", "points": 3,
    "body": P(f"An investor owns {f(HOLD3, 0)} shares of Merrion and wants the same cash as the "
              "dividend in (b) would have paid. With the repurchase in (c) and no dividend, how "
              "many shares must the investor sell? What is the investor's total wealth (cash "
              "plus shares) right after?"),
    "solution": P(
        f"<b>Cash wanted.</b> {f(HOLD3, 0)} × {f(DIV3, 2)} = ${f(CASHONSKE3, 0)}.",
        f"<b>Homemade dividend.</b> Sell shares at the market price: {f(CASHONSKE3, 0)}/"
        f"{f(P0_3, 2)} = <b>{f(SELG3, 0)} shares</b>.",
        f"<b>Wealth.</b> {f(HOLD3 - SELG3, 0)} × {f(PREP3, 2)} + {f(CASHONSKE3, 0)} = "
        f"<b>${f(FORM3, 0)}</b>. With the dividend the investor would have {f(HOLD3, 0)} × "
        f"{f(PEX3, 2)} + {f(CASHONSKE3, 0)} = {f(FORM3_UTB, 0)}: the same. The stake is also the "
        f"same, {f(HOLD3 - SELG3, 0)}/{f(NIGJEN3, 0)} million = {f(HOLD3, 0)}/{f(N3, 0)} million "
        f"= {pc(HOLD3 / N3 / 1e6, 2)}.",
    ),
    "criteria": [
        f"Sells {f(SELG3, 0)} shares at {f(P0_3, 2)} (1.5 points). Selling at the ex-dividend "
        f"price ({f(SELG3_FELLE, 0)} shares) is the error.",
        f"Total wealth {f(FORM3, 0)}, the same as with the dividend (1.5 points).",
    ],
}
svar(3, "d", {"type": "tall", "tall": [
    tall("Number of shares sold", SELG3, "shares"),
    tall("Total wealth of the investor", FORM3, "$", alt=[FORM3 / 1e6]),
], "merknad": f"Fellen med ex-kursen ({SELG3_FELLE:.0f} aksjer) faller utenfor. alt godtar formuen i "
              "millioner."})

e3e = {
    "label": "e", "points": 4,
    "body": P(f"Suppose instead that Merrion keeps all its cash and pays a dividend of "
              f"${f(DIV3E, 2)} per share right now, financed by selling new shares at a fair price "
              "right after the dividend. At what price are the new shares sold and how many are "
              "issued? Are the existing shareholders better or worse off?"),
    "solution": P(
        f"<b>Two equations.</b> The dividend costs {f(DIV3E, 2)} × {f(N3, 0)} = {f(UTB3E, 0)} and "
        f"the issue raises the same, so the firm still holds its {f(CASH3, 0)} and is worth "
        f"{f(E3V, 0)} after both. With n new shares at price P: n × P = {f(UTB3E, 0)} and "
        f"({f(N3, 0)} + n) × P = {f(E3V, 0)}. Subtracting gives {f(N3, 0)} × P = "
        f"{f(E3V - UTB3E, 0)}, so <b>P = ${f(PEX3E, 2)}</b> and <b>n = {f(UTB3E, 0)}/"
        f"{f(PEX3E, 2)} = {f(NNY3)} million</b> new shares.",
        f"<b>Existing shareholders.</b> Each has a share worth {f(PEX3E, 2)} plus {f(DIV3E, 2)} in "
        f"cash = {f(P0_3, 2)}, as before: <b>neither better nor worse off</b>. They are paid with "
        "their own money, since the new shareholders buy a claim on the firm at a fair price.",
        f"<b>The trap.</b> Selling at the old price ({f(UTB3E, 0)}/{f(P0_3, 2)} = "
        f"{f(NNY3_FELLE)} million) would give the new shareholders too few shares.",
    ),
    "criteria": [
        f"Issue price {f(PEX3E, 2)} (the ex-dividend price) (1.5 points).",
        f"New shares {f(NNY3)} million (1.5 points). {f(NNY3_FELLE)} million (old price) is "
        "the error.",
        f"Neither better nor worse off: {f(PEX3E, 2)} + {f(DIV3E, 2)} = {f(P0_3, 2)} (1 point).",
    ],
}
svar(3, "e", {"type": "blandet", "tall": [
    tall("Price of the new shares", PEX3E, "$"),
    tall("Number of new shares", NNY3, "m shares", alt=[NNY3 * 1e6]),
], "tallPoeng": 3, "tekstLedd": "Are the existing shareholders better or worse off?",
    "merknad": f"Fellen med gammel kurs ({NNY3_FELLE:.4f}) faller utenfor. alt godtar antallet "
               "skrevet ut."})

e3f = {
    "label": "f", "points": 3,
    "body": P("Why does it not matter to Merrion's shareholders whether the cash is paid out as a "
              "dividend, used for a repurchase or kept while a dividend is financed with new "
              "shares? Name one friction that would change this and say which policy it "
              "favours. Explain briefly."),
    "solution": P(
        "<b>Why it does not matter.</b> The value of the firm comes from its operating assets "
        "and its cash; no payout policy changes either, since every trade happens at a fair "
        "price. Each shareholder can also create any payout pattern alone: sell shares for "
        "cash, as in (d), or reinvest a dividend in new shares. So the firm cannot offer the "
        "shareholders anything they cannot do themselves at no cost (MM payout irrelevance; "
        "recording 05, 1:13:58 to 1:14:19).",
        "<b>A friction.</b> Taxes: if dividends are taxed more heavily than capital gains, or "
        "the gains are taxed only when the shares are sold, a repurchase is better than a "
        "dividend and a dividend financed with new shares is the worst, since the shareholders "
        "pay tax on cash that comes back to the firm (recording 05, 1:14:36 to 1:15:59). Also "
        "accepted: issue costs (the equity-financed dividend loses them), transaction costs of "
        "homemade dividends (a dividend suits investors who want cash), asymmetric information "
        "(a repurchase signals undervaluation, an issue overvaluation) or agency costs of free "
        "cash flow (paying out the idle cash stops it being wasted).",
    ),
    "criteria": [
        "Irrelevance (1.5 points): fair prices mean no value is created or destroyed; "
        "shareholders can make their own payout by selling or reinvesting (homemade dividends). "
        "«MM says so» without the mechanism earns 0.5.",
        "One friction with the policy it favours and why (1.5 points): taxes, issue costs, "
        "transaction costs, signalling or agency costs of free cash flow.",
    ],
}
svar(3, "f", {"type": "tekst"})

e3 = {
    "n": 3, "title": "Payout Policy", "points": 20, "topic": "Payout policy in perfect markets",
    "chapters": [6, 15, 16],
    "merke": "Som H2024 E3 og H2025 E3, med ny historie og et utbytte finansiert med emisjon · "
             "utbytte mot tilbakekjøp regnet 45 %",
    "body": e3_body, "parts": [e3a, e3b, e3c, e3d, e3e, e3f],
}

# ---------------------------------------------------------------- E4
e4_body = P(
    f"Tollund Emballage A/S, a Danish packaging firm, is evaluating a new line for moulded-fibre "
    f"trays. The line costs DKK {f(CAP4, 0)} million today (t = 0), is depreciated straight-line "
    "to zero over three years and is worth nothing after Year 3. It needs net working capital "
    f"of DKK {f(NWC4[0], 0)} million at t = 0, {f(NWC4[1], 0)} million at the end of Year 1 and "
    f"{f(NWC4[2], 0)} million at the end of Year 2; all of it is recovered at the end of Year 3. "
    f"EBITDA is DKK {f(EBITDA4[0], 0)}, {f(EBITDA4[1], 0)} and {f(EBITDA4[2], 0)} million in "
    f"Years 1, 2 and 3. The tax rate is {pc(TAU4, 0)}. All cash flows come at the end of each "
    "year.",
    f"The line keeps a constant debt-to-value ratio of {pc(DV4, 0)} at a cost "
    f"of debt of {pc(RD4, 0)}. Hedegaard Fiber A/S, a listed firm with the same business risk, "
    f"has an equity beta of {f(BE_C, 2)}, a debt-to-equity ratio of {f(DE_C, 1)} and a cost of "
    f"debt of {pc(RD_C, 1)}. The risk-free rate is {pc(RF4, 0)} and the expected market return "
    f"is {pc(RM4, 0)}. The CAPM holds for debt as well as equity.",
)

e4a = {
    "label": "a", "points": 3,
    "body": P("What is the line's free cash flow in each of Years 1 to 3?"),
    "solution": P(
        f"FCF = (EBITDA − Dep)(1 − τ<sub>c</sub>) + Dep − ΔNWC, with Dep = {f(CAP4, 0)}/3 = "
        f"{f(DEP4, 0)} each year:",
        tabell(["DKK million", "Year 1", "Year 2", "Year 3"],
               [["EBITDA", *[f(x, 1) for x in EBITDA4]],
                ["− Depreciation", *[f(-DEP4, 1)] * 3],
                ["EBIT", *[f(x - DEP4, 1) for x in EBITDA4]],
                [f"EBIT × (1 − {f(TAU4, 2)})", *[f((x - DEP4) * (1 - TAU4), 1) for x in EBITDA4]],
                ["+ Depreciation", *[f(DEP4, 1)] * 3],
                ["− ΔNWC", *[f(-x, 1) for x in DNWC4]],
                ["<b>FCF</b>", *[f"<b>{f(x, 1)}</b>" for x in FCF4]]]),
        f"ΔNWC is the change in the level: {f(NWC4[1], 0)} − {f(NWC4[0], 0)} = "
        f"{f(DNWC4[0], 0)} in Year 1, {f(NWC4[2], 0)} − {f(NWC4[1], 0)} = {f(DNWC4[1], 0)} in "
        f"Year 2 (cash released) and 0 − {f(NWC4[2], 0)} = {f(DNWC4[2], 0)} in Year 3 (all "
        f"recovered). The outlay at t = 0 is {f(CAP4, 0)} + {f(NWC4[0], 0)} = {f(UTLEGG4, 0)}.",
    ),
    "criteria": [
        f"FCF = {f(FCF4[0], 1)}, {f(FCF4[1], 1)} and {f(FCF4[2], 1)} (1 point each).",
        f"Depreciation is deducted for tax and added back. EBITDA(1 − τ) − ΔNWC (Year 1: "
        f"{f(FCF4_FELLE_EBITDA[0], 1)}) loses the tax saving on depreciation; using the level of "
        f"NWC (Year 1: {f(FCF4_FELLE_NIVAA[0], 1)}) or forgetting the recovery in Year 3 "
        f"({f(FCF4_FELLE_NIVAA[2], 1)}) is the error.",
    ],
}
svar(4, "a", {"type": "tall", "tall": [
    tall("FCF<sub>1</sub>", FCF4[0], "DKK m"),
    tall("FCF<sub>2</sub>", FCF4[1], "DKK m"),
    tall("FCF<sub>3</sub>", FCF4[2], "DKK m"),
], "merknad": f"Fellene EBITDA(1 − τ) − ΔNWC ({FCF4_FELLE_EBITDA}) og NWC-nivået faller utenfor."})

e4b = {
    "label": "b", "points": 3,
    "body": P("Find Hedegaard's debt beta and the unlevered cost of capital r<sub>U</sub>."),
    "solution": P(
        f"<b>Debt beta from the CAPM.</b> β<sub>D</sub> = ({pc(RD_C, 1)} − {pc(RF4, 0)})/"
        f"({pc(RM4, 0)} − {pc(RF4, 0)}) = {f(RD_C - RF4, 3)}/{f(MRP4, 2)} = <b>{f(BD_C, 2)}</b>.",
        f"<b>Weights.</b> D/E = {f(DE_C, 1)} gives D/V = {f(DE_C, 1)}/{f(1 + DE_C, 1)} = "
        f"{f(WD_C, 3)} and E/V = {f(1 - WD_C, 3)}.",
        f"<b>Unlever.</b> β<sub>U</sub> = {f(1 - WD_C, 3)} × {f(BE_C, 2)} + {f(WD_C, 3)} × "
        f"{f(BD_C, 2)} = {f((1 - WD_C) * BE_C, 4)} + {f(WD_C * BD_C, 4)} = {f(BU4)}, so "
        f"r<sub>U</sub> = {pc(RF4, 0)} + {f(BU4)} × {pc(MRP4, 0)} = <b>{pc(RU4)}</b>.",
        f"Also accepted: r<sub>E</sub> = {pc(RF4, 0)} + {f(BE_C, 2)} × {pc(MRP4, 0)} = "
        f"{pc(RF4 + BE_C * MRP4, 2)}, then r<sub>U</sub> = {f(1 - WD_C, 3)} × "
        f"{pc(RF4 + BE_C * MRP4, 2)} + {f(WD_C, 3)} × {pc(RD_C, 1)} = {pc(RU4)}.",
    ),
    "criteria": [
        f"β_D = {f(BD_C, 2)} from the CAPM (1 point).",
        f"Weights from D/E = {f(DE_C, 1)}: D/V = {f(WD_C, 3)} (1 point); r_U = {pc(RU4)} "
        "(1 point).",
        f"Setting β_D = 0 (r_U = {pc(RU4_FELLE_BD0, 2)}) or using D/E as the weight "
        f"({pc(RU4_FELLE_DE, 2)}) is the error.",
    ],
}
svar(4, "b", {"type": "tall", "tall": [
    tall("β<sub>D</sub> of Hedegaard", BD_C, ""),
    tall("r<sub>U</sub>", 100 * RU4, "%", abs=0.03),
], "merknad": "Fellene β_D = 0 og D/E som vekt faller utenfor."})

e4c = {
    "label": "c", "points": 3,
    "body": P("What are the line's cost of equity r<sub>E</sub> and its after-tax WACC? What is "
              "the line worth at t = 0 with the WACC method and what is its NPV?"),
    "solution": P(
        f"<b>Cost of equity.</b> The line's D/E = {f(DV4, 2)}/{f(1 - DV4, 2)} = "
        f"{f(DV4 / (1 - DV4), 4)}: r<sub>E</sub> = {pc(RU4)} + {f(DV4 / (1 - DV4), 4)} × "
        f"({pc(RU4)} − {pc(RD4, 0)}) = <b>{pc(RE4)}</b>.",
        f"<b>WACC.</b> {f(1 - DV4, 2)} × {pc(RE4)} + {f(DV4, 2)} × {pc(RD4, 0)} × "
        f"{f(1 - TAU4, 2)} = <b>{pc(RW4)}</b> (= r<sub>U</sub> − d·τ<sub>c</sub>·r<sub>D</sub> = "
        f"{pc(RU4)} − {pc(DV4 * TAU4 * RD4)}).",
        f"<b>Value, backwards.</b> V<sup>L</sup><sub>2</sub> = {f(FCF4[2], 1)}/{f(1 + RW4, 6)} = "
        f"{f(VL4[2])}; V<sup>L</sup><sub>1</sub> = ({f(FCF4[1], 1)} + {f(VL4[2])})/"
        f"{f(1 + RW4, 6)} = {f(VL4[1])}; <b>V<sup>L</sup><sub>0</sub> = ({f(FCF4[0], 1)} + "
        f"{f(VL4[1])})/{f(1 + RW4, 6)} = DKK {f(VL4[0])} million</b>.",
        f"<b>NPV.</b> {f(VL4[0])} − {f(UTLEGG4, 0)} = <b>DKK {f(NPV4)} million</b>: accept. The "
        "question asks for the project's NPV, not its value.",
    ),
    "criteria": [
        f"r_E = {pc(RE4)} with the line's D/E of {f(DV4 / (1 - DV4), 4)}, not Hedegaard's "
        f"(which gives {pc(RE4_FELLE_DE, 2)}) and not D/V ({pc(RE4_FELLE_DV, 2)}) (0.75 points).",
        f"r_wacc = {pc(RW4)} with the (1 − τ) on debt (0.75 points). The pre-tax "
        f"{pc(RW4_FELLE_PRE, 2)} is the error.",
        f"V^L_0 = {f(VL4[0])} by discounting backwards (0.75 points) and NPV = {f(NPV4)} "
        f"after the outlay of {f(UTLEGG4, 0)} (0.75 points).",
    ],
}
svar(4, "c", {"type": "tall", "tall": [
    tall("r<sub>E</sub> of the line", 100 * RE4, "%", abs=0.03),
    tall("r<sub>wacc</sub> of the line", 100 * RW4, "%", abs=0.02),
    tall("V<sup>L</sup><sub>0</sub>", VL4[0], "DKK m", tol=0.004),
    tall("NPV", NPV4, "DKK m", tol=0.02),
], "merknad": "Toleransen for V^L_0 er 0,4 % og for NPV 2 % (NPV er en liten differanse). Fellene: "
              f"før-skatt-WACC (V^L_0 = {VL4_FELLE_PRE:.4f}), tvillingens D/E og D/V som D/E "
              "faller utenfor."})

e4d = {
    "label": "d", "points": 2,
    "body": P("How much debt does the line support at t = 0, 1 and 2?"),
    "solution": P(
        f"D<sub>t</sub> = {f(DV4, 2)} × V<sup>L</sup><sub>t</sub>: D<sub>0</sub> = {f(DV4, 2)} × "
        f"{f(VL4[0])} = <b>{f(D4[0])}</b>, D<sub>1</sub> = {f(DV4, 2)} × {f(VL4[1])} = "
        f"<b>{f(D4[1])}</b>, D<sub>2</sub> = {f(DV4, 2)} × {f(VL4[2])} = <b>{f(D4[2])}</b> "
        "(DKK million). D<sub>3</sub> = 0: the line is worth nothing after Year 3, so the debt "
        "is repaid.",
    ),
    "criteria": [
        f"D_t = {f(DV4, 2)} × V^L_t with V^L at each date: {f(D4[0])}, {f(D4[1])} and "
        f"{f(D4[2])} (2 points). {f(DV4, 2)} × NPV ({f(D4_FELLE_NPV)}) is the error.",
    ],
}
svar(4, "d", {"type": "tall", "tall": [
    tall("D<sub>0</sub>", D4[0], "DKK m", tol=0.004),
    tall("D<sub>1</sub>", D4[1], "DKK m", tol=0.004),
    tall("D<sub>2</sub>", D4[2], "DKK m", tol=0.004),
]})

fcfe_rader = []
for t in range(3):
    fcfe_rader.append([f"Year {t + 1}", f(FCF4[t], 4), f(-(1 - TAU4) * RD4 * D4[t]),
                       f(D4[t + 1] - D4[t]), f"<b>{f(FCFE4[t])}</b>"])
e4e = {
    "label": "e", "points": 3,
    "body": P("Use the flow-to-equity method: what is the free cash flow to equity in Years 1 "
              "to 3 and what is the value of the equity, E<sub>0</sub> (before the shareholders' "
              "outlay at t = 0)? Compare it with the WACC method."),
    "solution": P(
        "<b>Free cash flow to equity.</b> FCFE<sub>t</sub> = FCF<sub>t</sub> − (1 − "
        "τ<sub>c</sub>) × r<sub>D</sub> × D<sub>t−1</sub> + (D<sub>t</sub> − D<sub>t−1</sub>): "
        "the after-tax interest goes to the lenders and net borrowing comes to the "
        "shareholders (recording 18, 54:56 to 55:20).",
        tabell(["DKK million", "FCF", "− after-tax interest", "+ net borrowing", "FCFE"],
               fcfe_rader),
        f"The debt is repaid as the line winds down, so net borrowing is negative every year "
        f"(in Year 3 the whole {f(D4[2])} is repaid).",
        f"<b>Value of the equity.</b> Discount at r<sub>E</sub> = {pc(RE4)}:<br>"
        f"E<sub>0</sub> = {f(FCFE4[0])}/{f(1 + RE4, 6)} + {f(FCFE4[1])}/{f(1 + RE4, 6)}<sup>2</sup> "
        f"+ {f(FCFE4[2])}/{f(1 + RE4, 6)}<sup>3</sup> = {f(FCFE4[0] / (1 + RE4))} + "
        f"{f(FCFE4[1] / (1 + RE4) ** 2)} + {f(FCFE4[2] / (1 + RE4) ** 3)} = "
        f"<b>DKK {f(E04)} million</b>.",
        f"<b>Comparison.</b> V<sup>L</sup><sub>0</sub> − D<sub>0</sub> = {f(VL4[0])} − "
        f"{f(D4[0])} = {f(VL4[0] - D4[0])}: the same. The shareholders put in {f(UTLEGG4, 0)} − "
        f"{f(D4[0])} = {f(UTLEGG4 - D4[0])} at t = 0, so their NPV is {f(E04)} − "
        f"{f(UTLEGG4 - D4[0])} = {f(NPV4)}, as in (c). Since D<sub>t</sub> came from the WACC "
        "values, this check catches slips and a wrong rate, not a wrong method.",
    ),
    "criteria": [
        f"FCFE with after-tax interest on last year's debt and net borrowing: {f(FCFE4[0])}, "
        f"{f(FCFE4[1])} and {f(FCFE4[2])} (0.5 points each).",
        f"E_0 = {f(E04)} discounted at r_E and equal to V^L_0 − D_0 (1.5 points).",
        f"Leaving out net borrowing (Year 1: {f(FCFE4_FELLE_UTENLAAN[0])}), interest without the "
        f"tax saving (Year 1: {f(FCFE4_FELLE_SKATT[0])}) or discounting FCFE at r_U "
        f"({f(E04_FELLE_RU)}) is the error.",
    ],
}
svar(4, "e", {"type": "tall", "tall": [
    tall("FCFE<sub>1</sub>", FCFE4[0], "DKK m", tol=0.004),
    tall("FCFE<sub>2</sub>", FCFE4[1], "DKK m", tol=0.004),
    tall("FCFE<sub>3</sub>", FCFE4[2], "DKK m", tol=0.004),
    tall("E<sub>0</sub>", E04, "DKK m", tol=0.004),
], "merknad": "Toleransen er 0,4 % så renter uten skatteskjold (1,2 % unna i år 1) faller utenfor."})

e4f = {
    "label": "f", "points": 3,
    "body": P("Use the APV method: what is the line worth at t = 0 without debt and what is "
              "the present value of its interest tax shields?"),
    "solution": P(
        f"<b>Unlevered value.</b> Discount FCF at r<sub>U</sub> = {pc(RU4)}: "
        f"V<sup>U</sup><sub>0</sub> = {f(FCF4[0], 1)}/{f(1 + RU4, 6)} + {f(FCF4[1], 1)}/"
        f"{f(1 + RU4, 6)}<sup>2</sup> + {f(FCF4[2], 1)}/{f(1 + RU4, 6)}<sup>3</sup> = "
        f"<b>{f(VU4)}</b>.",
        "<b>Tax shields.</b> TS<sub>t</sub> = τ<sub>c</sub> × r<sub>D</sub> × D<sub>t−1</sub>: "
        + ", ".join(f"TS<sub>{t + 1}</sub> = {f(TAU4, 2)} × {f(RD4, 2)} × {f(D4[t])} = "
                    f"{f(TS4[t])}" for t in range(3)) + ".",
        f"With a constant D/V the debt and so the shields move with the value of the line, so "
        f"they are as risky as its FCF: discount at r<sub>U</sub>. PV(TS) = {f(TS4[0])}/"
        f"{f(1 + RU4, 6)} + {f(TS4[1])}/{f(1 + RU4, 6)}<sup>2</sup> + {f(TS4[2])}/"
        f"{f(1 + RU4, 6)}<sup>3</sup> = <b>{f(PVTS4)}</b>.",
        f"<b>Check.</b> V<sup>L</sup><sub>0</sub> = {f(VU4)} + {f(PVTS4)} = {f(VU4 + PVTS4)}, "
        "the WACC value. The debt came from the WACC values, so this is a fixed point: it "
        "catches slips and the wrong rate on the shield, not the method itself.",
    ),
    "criteria": [
        f"V^U_0 = {f(VU4)} with r_U (1.5 points). Discounting at r_wacc gives the levered value "
        f"{f(VU4_FELLE_RW)}.",
        f"Shields on last year's debt, discounted at r_U: PV(TS) = {f(PVTS4)} (1.5 points). "
        f"Discounting at r_D ({f(PVTS4_FELLE_RD)}) or using τD ({f(PVTS4_FELLE_TAUD)}) is the "
        "error.",
    ],
}
svar(4, "f", {"type": "tall", "tall": [
    tall("V<sup>U</sup><sub>0</sub>", VU4, "DKK m", tol=0.002),
    tall("PV(TS)", PVTS4, "DKK m", tol=0.005, alt=[PVTS4_ME]),
], "merknad": "V^U har toleranse 0,2 % fordi V^L (diskontert med r_wacc) bare ligger 0,6 % unna. "
              f"PV(TS) med r_D ({PVTS4_FELLE_RD:.4f}) ligger "
              f"{100 * (PVTS4_FELLE_RD / PVTS4 - 1):.1f} % unna. alt godtar Miles-Ezzell "
              f"({PVTS4_ME:.4f}): gjelden justeres én gang i året, så skjoldet ved t er kjent ved "
              "t − 1 og siste periode kan diskonteres med r_D."})

e4g = {
    "label": "g", "points": 3,
    "body": P("Explain briefly why r<sub>wacc</sub> &lt; r<sub>U</sub> &lt; r<sub>E</sub> for the "
              "line and why the three methods, each with a single constant discount rate, give "
              "the same value here."),
    "solution": P(
        f"<b>r<sub>E</sub> above r<sub>U</sub>.</b> The shareholders bear all the business risk "
        f"of the line on a smaller base, since debt is paid first, so they demand more: MM II, "
        f"{pc(RE4, 2)} against {pc(RU4, 2)}.",
        f"<b>r<sub>wacc</sub> below r<sub>U</sub>.</b> Without taxes the weighted average of "
        f"r<sub>E</sub> and r<sub>D</sub> is r<sub>U</sub>. The WACC puts the interest tax "
        f"shield into the rate through r<sub>D</sub>(1 − τ<sub>c</sub>): «the only difference "
        f"between the two is 1 minus τ» (recording 08, 1:24:02). So r<sub>wacc</sub> = "
        f"r<sub>U</sub> − d·τ<sub>c</sub>·r<sub>D</sub> = {pc(RW4, 2)}.",
        "<b>Why the methods agree.</b> Used consistently, the three methods always give the same "
        "value; what needs a constant D/V is using one fixed rate for each. With a constant D/V "
        "the weights do not change, so r<sub>E</sub> and r<sub>wacc</sub> are the same every "
        "year; the debt and its tax "
        "shields rise and fall with the value of the line, so the shields carry the risk of the "
        "FCF and are discounted at r<sub>U</sub>. If the line instead repaid a fixed loan on a "
        "set schedule, D/V would drift, r<sub>E</sub> and r<sub>wacc</sub> would change every "
        "year and no single rate would be right; the methods would still agree with year-by-year "
        "rates, but APV with the shields at r<sub>D</sub> is the easy route.",
    ),
    "criteria": [
        "r_E above r_U: equity carries the business risk on a smaller base, MM II (1 point).",
        "r_wacc below r_U: the tax shield enters through r_D(1 − τ); without it the average is "
        "r_U (1 point).",
        "Agreement: the methods agree whenever they are used consistently; a single constant "
        "rate per method works because a constant D/V keeps r_E and r_wacc constant and makes the "
        "shields as risky as the FCF (discounted at r_U); with a fixed schedule D/V drifts and one "
        "rate per method fails (1 point). Saying the methods can only agree with a constant D/V "
        "is too strong but earns the point if the reason is given.",
    ],
}
svar(4, "g", {"type": "tekst"})

e4 = {
    "n": 4, "title": "Valuation", "points": 20, "topic": "Valuation with leverage",
    "chapters": [2, 3, 4, 17, 18, 19],
    "merke": "Som H2024 E5 og H2025 E4, over tre år og med tre metoder (opptak 08, 1:19:30) · "
             "verdsetting 90 %, WACC og APV 80 %, FTE 15 %",
    "body": e4_body, "parts": [e4a, e4b, e4c, e4d, e4e, e4f, e4g],
}

# ---------------------------------------------------------------- E5
e5_body = P(
    f"Vireo Air AS, an Estonian airline, can open a new route between two Baltic capitals. "
    f"Opening costs EUR {f(I5, 0)} million today (t = 0). From t = 1 on, the route earns a net "
    "cash flow every year forever, the first at t = 1. Demand settles at t = 1 in one of two "
    f"states for good: strong demand gives EUR {f(CH5, 0)} million a year and weak demand "
    f"−EUR {f(-CL5, 0)} million a year (an operating loss). The state becomes known just before "
    "the cash flow at t = 1; after that all cash flows are certain. The risk-free rate is "
    f"{pc(RF5, 0)} a year and does not change.",
    "Right after the cash flow at t = 1, Vireo may close the route. Closing costs a fee of "
    f"EUR {f(GEB5, 0)} million paid at t = 1 and ends all later cash flows. The route cannot be "
    "closed at any other time.",
    f"Nobody knows the probabilities of the two states. Shares in Skyrova Airlines, a listed "
    f"airline exposed to the same demand, trade at EUR {f(S0_5, 2)} today, just after this "
    f"year's dividend. At t = 1 Skyrova pays a dividend of EUR {f(DH5, 2)} per share if demand "
    f"is strong and EUR {f(DL5, 2)} if it is weak. Right after that dividend its share will "
    f"trade at EUR {f(PH5, 2)} (strong) or EUR {f(PL5, 2)} (weak).",
)

e5a = {
    "label": "a", "points": 3,
    "body": P("Suppose the route can never be closed. What is it worth at t = 1 in each state, "
              "including the cash flow at t = 1?"),
    "solution": P(
        "The cash flow at t = 1 plus a perpetuity from t = 2, valued at t = 1:",
        tabell(["State", "Value at t = 1 (EUR million)"],
               [["Strong", f"{f(CH5, 0)} + {f(CH5, 0)}/{f(RF5, 2)} = <b>{f(VH5, 0)}</b>"],
                ["Weak", f"{f(CL5, 0)} + ({f(CL5, 0)})/{f(RF5, 2)} = <b>{f(VL5, 0)}</b>"]]),
        "Once the state is known, the cash flows are certain, so r<sub>f</sub> is the right "
        f"rate. Leaving out the cash flow at t = 1 gives {f(VH5_FELLE, 0)} and "
        f"{f(VL5_FELLE, 0)}.",
    ),
    "criteria": [
        f"Strong {f(VH5, 0)} and weak {f(VL5, 0)}, each the t = 1 cash flow plus C/{f(RF5, 2)} "
        "(1.5 points each).",
        f"Leaving out the cash flow at t = 1 ({f(VH5_FELLE, 0)} and {f(VL5_FELLE, 0)}) is the "
        "error.",
    ],
}
svar(5, "a", {"type": "tall", "tall": [
    tall("Value at t = 1, strong demand", VH5, "EUR m"),
    tall(N5A_L, VL5, "EUR m"),
]})

e5b = {
    "label": "b", "points": 4,
    "body": P("What is the risk-neutral probability of strong demand?"),
    "solution": P(
        "<b>Step 1. One traded claim, three values.</b> The Skyrova share is a claim on the same "
        f"two states. Its price today, S<sub>0</sub> = {f(S0_5, 2)}, buys the dividend at t = 1 "
        "and the share after it. At t = 1 the holder receives the dividend and still owns the "
        "share, so the values at t = 1 include the dividend:",
        f"S<sub>u</sub> = {f(DH5, 2)} + {f(PH5, 2)} = <b>{f(SU5, 2)}</b> and S<sub>d</sub> = "
        f"{f(DL5, 2)} + {f(PL5, 2)} = <b>{f(SD5, 2)}</b>",
        f"<b>Step 2. The formula sheet.</b> ρ = [(1 + r<sub>f</sub>)S<sub>0</sub> − "
        f"S<sub>d</sub>]/(S<sub>u</sub> − S<sub>d</sub>) = ({f(1 + RF5, 2)} × {f(S0_5, 2)} − "
        f"{f(SD5, 2)})/({f(SU5, 2)} − {f(SD5, 2)}) = {f((1 + RF5) * S0_5 - SD5, 2)}/"
        f"{f(SU5 - SD5, 2)} = <b>{f(RHO5)}</b>, so 1 − ρ = {f(1 - RHO5)}.",
        f"<b>Check.</b> ρ lies between 0 and 1. Also [{f(RHO5)} × {f(SU5, 2)} + {f(1 - RHO5)} × "
        f"{f(SD5, 2)}]/{f(1 + RF5, 2)} = {f(S0_5, 2)}. This check cannot fail once ρ came from "
        "the same share; the real safeguard is step 1.",
        f"<b>The trap.</b> Using the prices after the dividend, {f(PH5, 2)} and {f(PL5, 2)}, with "
        f"(1 + r<sub>f</sub>)S<sub>0</sub> gives ({f((1 + RF5) * S0_5, 2)} − {f(PL5, 2)})/"
        f"{f(PH5 - PL5, 2)} = {f(RHO5_FELLE_EX)}. It lies between 0 and 1, so only the rule "
        "catches it: the price today pays for the dividend at t = 1, so the values at t = 1 "
        "must include it (recording 14, 1:10:26).",
    ),
    "criteria": [
        f"S_u = {f(SU5, 2)} and S_d = {f(SD5, 2)}, including the dividend at t = 1 (2 points).",
        f"ρ = ({f(1 + RF5, 2)} × {f(S0_5, 2)} − {f(SD5, 2)})/({f(SU5, 2)} − {f(SD5, 2)}) = "
        f"{f(RHO5)} (2 points).",
        f"{f(RHO5_FELLE_EX)} (prices without the dividend), {f(RHO5_FELLE_CE)} (S_0 without "
        f"1 + r_f) and {f(1 - RHO5)} (1 − ρ) are wrong.",
    ],
}
svar(5, "b", {"type": "tall", "tall": [
    tall("ρ (strong demand)", 100 * RHO5, "%", abs=0.1),
], "merknad": f"Fellene: kursene uten utbyttet ({RHO5_FELLE_EX:.4f}), uten 1 + r_f "
              f"({RHO5_FELLE_CE:.4f}) og 1 − ρ ({1 - RHO5:.4f}) faller utenfor."})

e5c = {
    "label": "c", "points": 2,
    "body": P("What is the NPV today of opening the route if it can never be closed?"),
    "solution": P(
        f"NPV = −{f(I5, 0)} + [{f(RHO5)} × {f(VH5, 0)} + {f(1 - RHO5)} × ({f(VL5, 0)})]/"
        f"{f(1 + RF5, 2)} = −{f(I5, 0)} + ({f(RHO5 * VH5)} − {f(-(1 - RHO5) * VL5)})/"
        f"{f(1 + RF5, 2)} = −{f(I5, 0)} + {f((RHO5 * VH5 + (1 - RHO5) * VL5) / (1 + RF5))} = "
        f"<b>{f(NPV5_UTEN)}</b> (EUR million). Without the option Vireo would not open the "
        "route.",
    ),
    "criteria": [
        f"Risk-neutral expectation of the t = 1 values discounted at r_f: {f(NPV5_UTEN)} "
        f"(2 points). Using a probability of 0.5 or another guess is the error.",
    ],
}
svar(5, "c", {"type": "tall", "tall": [
    tall(N5C, NPV5_UTEN, "EUR m", tol=0.01),
], "merknad": f"Fellen med reelle sannsynligheter ({NPV5_UTEN_FELLE_REELL:.4f}) faller utenfor."})

e5d = {
    "label": "d", "points": 4,
    "body": P("What is the NPV today of opening the route with the option to close it? What is "
              "the option worth?"),
    "solution": P(
        f"<b>Decision at t = 1.</b> Strong demand: keeping the route is worth {f(CH5, 0)}/"
        f"{f(RF5, 2)} = {f(CH5 / RF5, 0)} from t = 2 against −{f(GEB5, 0)} for closing, so keep "
        f"it. Weak demand: keeping it is worth {f(CL5, 0)}/{f(RF5, 2)} = {f(FORTS5, 0)} against "
        f"−{f(GEB5, 0)}, so close it. Closing is worth −{f(GEB5, 0)} rather than 0 only "
        f"because of the fee; the cash flow at t = 1 is received either way. The comparison "
        f"is not with the whole −{f(-VL5, 0)}.",
        f"<b>Value at t = 1, weak demand.</b> The cash flow at t = 1 and the fee: {f(CL5, 0)} − "
        f"{f(GEB5, 0)} = {f(LUKK5, 0)} instead of {f(VL5, 0)}.",
        f"<b>NPV with the option.</b> −{f(I5, 0)} + [{f(RHO5)} × {f(VH5, 0)} + {f(1 - RHO5)} × "
        f"({f(LUKK5, 0)})]/{f(1 + RF5, 2)} = −{f(I5, 0)} + "
        f"{f((RHO5 * VH5 + (1 - RHO5) * LUKK5) / (1 + RF5))} = <b>{sg(NPV5_MED)}</b>: open the "
        "route.",
        f"<b>Option.</b> {sg(NPV5_MED)} − ({f(NPV5_UTEN)}) = <b>{f(OPS5)}</b> = {f(1 - RHO5)} × "
        f"({f(LUKK5, 0)} − ({f(VL5, 0)}))/{f(1 + RF5, 2)}: the losses avoided in the weak state, "
        "net of the fee.",
    ),
    "criteria": [
        f"Close only with weak demand, comparing the fee with the value of continuing "
        f"({f(FORTS5, 0)}); keep the t = 1 cash flow: {f(LUKK5, 0)} (1 point).",
        f"NPV with the option {sg(NPV5_MED)} (1.5 points); option {f(OPS5)} (1.5 points).",
        f"Setting the weak state to 0 ({f(NPV5_MED_FELLE_NULL)}) or forgetting the t = 1 cash "
        f"flow ({f(NPV5_MED_FELLE_UTENCF)}) is the error.",
    ],
}
svar(5, "d", {"type": "tall", "tall": [
    tall("NPV today with the option", NPV5_MED, "EUR m", tol=0.02),
    tall("Value of the option", OPS5, "EUR m"),
], "merknad": "NPV har 2 % toleranse (liten differanse). Fellene med svak tilstand 0 og uten "
              "kontantstrømmen ved t = 1 faller utenfor."})

e5e = {
    "label": "e", "points": 3,
    "body": P("What is the highest closing fee at which Vireo would still open the route "
              "today?"),
    "solution": P(
        "<b>Indifference.</b> With a fee K the weak state is worth −5 − K at t = 1 (as long as "
        "closing still beats keeping the route). Set the NPV with the option to 0:",
        f"−{f(I5, 0)} + [{f(RHO5)} × {f(VH5, 0)} + {f(1 - RHO5)} × (−5 − K)]/{f(1 + RF5, 2)} = 0 "
        f"⇒ {f(1 - RHO5)} × (5 + K) = {f(RHO5 * VH5)} − {f(I5 * (1 + RF5), 2)} = "
        f"{f(RHO5 * VH5 - I5 * (1 + RF5))}",
        f"⇒ 5 + K = {f(RHO5 * VH5 - I5 * (1 + RF5))}/{f(1 - RHO5)} = "
        f"{f((RHO5 * VH5 - I5 * (1 + RF5)) / (1 - RHO5))} ⇒ <b>K = EUR {f(GEBMAX5)} million</b>.",
        f"<b>Check.</b> At this fee closing still beats keeping the route: −{f(GEBMAX5, 2)} &gt; "
        f"{f(FORTS5, 0)}. Above {f(GEB_GRENSE5, 0)} Vireo would never close; the NPV would be "
        f"{f(NPV5_UTEN)} from (c).",
    ),
    "criteria": [
        f"Sets the NPV with the option to 0 with the fee as the unknown and keeps the −5 at t = 1: "
        f"K = {f(GEBMAX5)} (3 points). Leaving out the t = 1 cash flow gives "
        f"{f(GEB5_FELLE_UTENCF)}.",
        "Checking that closing still beats keeping the route at that fee is a bonus.",
    ],
}
svar(5, "e", {"type": "tall", "tall": [
    tall("Highest closing fee", GEBMAX5, "EUR m"),
], "merknad": f"Fellen uten kontantstrømmen ved t = 1 ({GEB5_FELLE_UTENCF:.4f}) faller utenfor."})

e5f = {
    "label": "f", "points": 4,
    "body": P(f"Analysts put the probability of strong demand at {pc(P_REELL5, 0)}. Why does ρ "
              "differ from it? What would go wrong if Vireo valued the route with "
              f"{pc(P_REELL5, 0)} and the risk-free rate? Explain briefly."),
    "solution": P(
        f"<b>ρ is not a forecast.</b> ρ = {f(RHO5, 4)} is the probability under which Skyrova's "
        "price is fair when its payoffs are discounted at r<sub>f</sub>; the analysts' "
        f"{pc(P_REELL5, 0)} is a forecast of what will happen.",
        f"<b>Why it is lower.</b> Weak demand for air travel comes with a weak economy, in bad "
        "times when investors' other income is low and an extra euro is worth the most. "
        "Investors pay more for payoffs in that state and demand a risk premium for losing money "
        f"in it, so the risk-neutral probability puts extra weight on weak demand: 1 − ρ = "
        f"{pc(1 - RHO5, 2)} against the analysts' {pc(1 - P_REELL5, 0)}. The same premium is why "
        "Skyrova's expected return is above r<sub>f</sub> (recording 13, 40:46 to 41:52).",
        f"<b>What goes wrong.</b> The real probability with r<sub>f</sub> ignores the risk premium "
        f"and overvalues the route: the NPV with the option would be "
        f"{f(NPV5_MED_FELLE_REELL, 2)} instead of {f(NPV5_MED, 2)}. Real probabilities need a "
        "risk-adjusted rate, which is not known here; ρ with r<sub>f</sub> prices the route "
        "consistently with traded prices.",
    ),
    "criteria": [
        "ρ is not a forecast but the probability that makes traded prices fair at r_f (1 point).",
        "Risk premium (2 points): weak demand comes in bad times, when money is worth the most, "
        "so the weak state gets more weight and ρ for strong demand is lower. «Investors are "
        "risk-averse» without saying why the weak state weighs more earns 1 of 2.",
        f"Consequence: 65% with r_f overvalues the route ({f(NPV5_MED_FELLE_REELL, 2)}); real "
        "probabilities need a risk-adjusted rate (1 point).",
    ],
}
svar(5, "f", {"type": "tekst"})

e5 = {
    "n": 5, "title": "Real Options", "points": 20, "topic": "Real options, risk-neutral valuation",
    "chapters": [22, 25],
    "merke": "Ny runde fra prediksjon 2 og 4 · som butikken i forelesning 14 (1:16:17), med et "
             "gebyr for å gå ut (opptak 18, 1:06:47) · realopsjon med exit, ikke gitt før · "
             "realopsjon 85 %, denne typen 30 %",
    "body": e5_body, "parts": [e5a, e5b, e5c, e5d, e5e, e5f],
}

# ---------------------------------------------------------------- E6
e6_body = P(
    "Kalvøya Salmon ASA and Granfoss Timber ASA are two Norwegian firms with no business ties. "
    "At t = 1 each firm's assets are worth one of two values. The two firms' outcomes are "
    "independent:",
) + tabell(["NOK million", "Good state", "Bad state", "Probability of the good state",
            "Face value of its zero-coupon bond due at t = 1"],
           [["Kalvøya", f(AH, 0), f(AL, 0), pc(PA6, 0), f(FA6, 0)],
            ["Granfoss", f(BH, 0), f(BL, 0), pc(PB6, 0), f(FB6, 0)]]) + P(
    f"Investors are risk-neutral and the risk-free rate is {pc(RF6, 0)}. Neither firm pays "
    "anything before t = 1. In default the bondholders take the assets, with no other costs.",
)

e6a = {
    "label": "a", "points": 3,
    "body": P("What are each firm's debt and equity worth today?"),
    "solution": P(
        tabell(["NOK million", "Bond pays (good, bad)", "Equity gets (good, bad)", "Debt today",
                "Equity today"],
               [["Kalvøya", f"{f(FA6, 0)}, {f(AL, 0)}", f"{f(AH - FA6, 0)}, 0",
                 f"<b>{f(DA6)}</b>", f"<b>{f(EA6)}</b>"],
                ["Granfoss", f"{f(FB6, 0)}, {f(BL, 0)}", f"{f(BH - FB6, 0)}, 0",
                 f"<b>{f(DB6)}</b>", f"<b>{f(EB6)}</b>"]]),
        f"Kalvøya: debt ({f(PA6, 1)} × {f(FA6, 0)} + {f(1 - PA6, 1)} × {f(AL, 0)})/{f(1 + RF6, 2)} = "
        f"{f(DA6 * (1 + RF6), 0)}/{f(1 + RF6, 2)}, equity {f(PA6, 1)} × {f(AH - FA6, 0)}/"
        f"{f(1 + RF6, 2)}. Granfoss: debt ({f(PB6, 1)} × {f(FB6, 0)} + {f(1 - PB6, 1)} × "
        f"{f(BL, 0)})/{f(1 + RF6, 2)}, equity {f(PB6, 1)} × {f(BH - FB6, 0)}/{f(1 + RF6, 2)}. Both "
        "firms default in their bad state.",
    ),
    "criteria": [
        f"Kalvøya {f(DA6)} and {f(EA6)}, Granfoss {f(DB6)} and {f(EB6)}, each discounted at "
        f"{pc(RF6, 0)} (0.75 points each). Not discounting is the error.",
    ],
}
svar(6, "a", {"type": "tall", "tall": [
    tall("Debt, Kalvøya", DA6, "NOK m"),
    tall("Equity, Kalvøya", EA6, "NOK m"),
    tall("Debt, Granfoss", DB6, "NOK m"),
    tall("Equity, Granfoss", EB6, "NOK m"),
]})

rader6 = []
for navn, p, v in TILST:
    rader6.append([navn, f(p, 2), f(v, 0), f(min(F6, v), 0), f(max(v - F6, 0), 0)])
e6b = {
    "label": "b", "points": 6,
    "body": P("The two firms merge, with no synergies and no other costs. The merged firm takes "
              "over both bonds, which rank equally. What are the merged firm's debt and equity "
              "worth today?"),
    "solution": P(
        f"<b>Four states.</b> With independent outcomes each pair has the product probability. "
        f"The merged firm owes {f(FA6, 0)} + {f(FB6, 0)} = {f(F6, 0)}:",
        tabell(["State at t = 1", "Probability", "Assets", "Bonds get", "Equity gets"], rader6),
        f"<b>Debt.</b> ({f(1 - TILST[3][1], 1)} × {f(F6, 0)} + {f(TILST[3][1], 1)} × "
        f"{f(TILST[3][2], 0)})/{f(1 + RF6, 2)} = {f(DM6 * (1 + RF6), 0)}/{f(1 + RF6, 2)} = "
        f"<b>NOK {f(DM6)} million</b>.",
        "<b>Equity.</b> (" + " + ".join(f"{f(p, 1)} × {f(max(v - F6, 0), 0)}" for _, p, v in TILST[:3])
        + f")/{f(1 + RF6, 2)} = {f(EM6 * (1 + RF6), 0)}/{f(1 + RF6, 2)} = <b>NOK {f(EM6)} "
        "million</b>.",
        f"<b>Check.</b> {f(DM6)} + {f(EM6)} = {f(VM6)} = {f(VA6)} + {f(VB6)}: without synergies "
        "the merger leaves total value unchanged. The merged firm defaults only when both "
        "firms do badly.",
    ),
    "criteria": [
        f"Four states with product probabilities; default only in «both bad» (2 points).",
        f"Debt {f(DM6)} (2 points) and equity {f(EM6)} (2 points).",
        "Treating the two firms as one asset with two states (perfectly correlated) is the "
        "error.",
    ],
}
svar(6, "b", {"type": "tall", "tall": [
    tall("Debt of the merged firm", DM6, "NOK m"),
    tall("Equity of the merged firm", EM6, "NOK m"),
]})

e6c = {
    "label": "c", "points": 3,
    "body": P("How much does the merger change the value of the bonds and of the equity? Why, "
              "when the merger creates no value?"),
    "solution": P(
        f"<b>Bonds.</b> {f(DM6)} − ({f(DA6)} + {f(DB6)}) = <b>{sg(DD6)}</b>. <b>Equity.</b> "
        f"{f(EM6)} − ({f(EA6)} + {f(EB6)}) = <b>{f(DE6)}</b> (NOK million).",
        "<b>Why.</b> In the merged firm each firm's assets back the other firm's debt: when one "
        "firm does badly, the other's surplus pays its bond (coinsurance). The bonds become "
        f"safer, but total value is unchanged, so their gain is a <b>wealth transfer</b> from the "
        f"shareholders (recording 16, 1:28:10 to 1:31:43).",
    ),
    "criteria": [
        f"Bonds {sg(DD6)} (1 point) and equity {f(DE6)} (1 point).",
        "Why: coinsurance makes the debt safer; with no synergies the bondholders' gain is a "
        "wealth transfer from the shareholders (1 point).",
    ],
}
svar(6, "c", {"type": "blandet", "tall": [
    tall(N6C_D, DD6, "NOK m"),
], "tallPoeng": 1, "tekstLedd": "What happens to the equity and why, when the merger creates no value?",
    "merknad": "Fortegnet teller."})

rader6d = []
for navn, p, v in TILST:
    rader6d.append([navn, f(v, 0), f(min(X6, v), 0), f(min(F6, max(v - X6, 0)), 0),
                    f(max(v - X6 - F6, 0), 0)])
e6d = {
    "label": "d", "points": 4,
    "body": P("To win the value back, the merged firm can issue a new zero-coupon bond due at "
              "t = 1 that ranks ahead of the two old bonds (they have no covenant against it) "
              "and pay the proceeds to its shareholders right away. Show that a new bond with "
              f"face value NOK {f(X6, 0)} million, sold at a fair price, restores the "
              "shareholders' combined value (equity plus payout) from before the merger. What "
              "is the equity worth after the issue and how much does the new bond raise?"),
    "solution": P(
        f"<b>State by state.</b> The new bond is paid first, then the old bonds up to "
        f"{f(F6, 0)}, then the equity:",
        tabell(["State at t = 1", "Assets", "New bond", "Old bonds", "Equity"], rader6d),
        f"The old bonds now default in three states. The new bond gets {f(X6, 0)} in every "
        f"state ({f(X6, 0)} ≤ {f(TILST[3][2], 0)}), so it is risk-free.",
        f"<b>Values.</b> Equity = {f(TILST[0][1], 1)} × {f(TILST[0][2] - X6 - F6, 0)}/"
        f"{f(1 + RF6, 2)} = <b>NOK {f(EKX6)} million</b>. The new bond raises {f(X6, 0)}/"
        f"{f(1 + RF6, 2)} = <b>NOK {f(PROV6)} million</b>.",
        f"<b>Check.</b> Equity plus payout: {f(EKX6)} + {f(PROV6)} = {f(EKX6 + PROV6)} = "
        f"{f(EA6)} + {f(EB6)}, the value before the merger. Equivalently, the old bonds are back "
        f"at ({' + '.join(f'{f(p, 1)} × {f(min(F6, max(v - X6, 0)), 0)}' for _, p, v in TILST)})/"
        f"{f(1 + RF6, 2)} = {f(gamle(X6), 0)}/{f(1 + RF6, 2)} = {f(DA6 + DB6)} = {f(DA6)} + "
        f"{f(DB6)}: the senior bond takes back from the old bondholders exactly what the merger "
        "gave them.",
    ),
    "criteria": [
        "Payoffs state by state with the new bond paid first: the old bonds default in three "
        "states and the new bond is risk-free (2 points).",
        f"Equity {f(EKX6)} (0.5 points) and proceeds {f(PROV6)} (0.5 points), discounted at "
        f"{pc(RF6, 0)}.",
        f"The check: {f(EKX6)} + {f(PROV6)} = {f(EA6 + EB6)}, or the old bonds back at "
        f"{f(DA6 + DB6)} (1 point).",
    ],
}
svar(6, "d", {"type": "tall", "tall": [
    tall("Equity of the merged firm after the new bond", EKX6, "NOK m"),
    tall("Amount raised by the new bond", PROV6, "NOK m"),
], "merknad": "Fellene udiskontert og egenkapitalen uendret fra (b) faller utenfor."})

e6e = {
    "label": "e", "points": 4,
    "body": P("Use the view of equity as an option on the firm's assets to explain why the "
              "shareholders lose in the merger. What happens to the debt, seen as risk-free debt "
              "plus a written put? Explain briefly."),
    "solution": P(
        f"<b>Equity as calls.</b> Before the merger the shareholders hold two calls: one on "
        f"Kalvøya's assets with strike {f(FA6, 0)} and one on Granfoss's with strike "
        f"{f(FB6, 0)}. After it they hold one call on the combined assets with strike "
        f"{f(F6, 0)}.",
        f"<b>Why the one call is worth less.</b> A portfolio of options is worth at least as "
        "much as an option on the portfolio. With two calls, a good outcome in one firm pays off "
        "even when the other firm fails; in the merged firm the loss in the bad firm is netted "
        "against the gain in the good one before the shareholders get anything. The combined "
        "assets are less volatile; a call is worth less when volatility is lower: "
        f"{f(EA6)} + {f(EB6)} = {f(EA6 + EB6)} against {f(EM6)}.",
        f"<b>Debt.</b> Each bond is risk-free debt plus a written put on its firm's assets (D = "
        f"PV(F) − put): the shareholders can hand over the assets instead of paying. The two "
        f"puts are worth {f(PUTA6)} + {f(PUTB6)} = {f(PUTA6 + PUTB6)}; after the merger the "
        f"bondholders have written one put on the combined assets, worth {f(PUTM6)}. The put the "
        f"bondholders have written loses {f(DD6)} of value, so the debt gains exactly what the "
        "equity loses.",
    ),
    "criteria": [
        "Equity before: two calls on each firm's assets with the face values as strikes (1 point).",
        "Equity after: one call on the combined assets with the sum of face values as strike "
        "(1 point).",
        "Why it is worth less: a portfolio of options is worth more than an option on the "
        "portfolio, because one firm's losses now offset the other's gains (lower volatility) "
        "(1 point).",
        "Debt: risk-free debt plus a written put; the put on the combined assets is worth less "
        "than the two puts, so the debt gains what the equity loses (1 point). «Risk-free debt "
        "minus a written put» gets the sign wrong.",
    ],
}
svar(6, "e", {"type": "tekst"})

e6 = {
    "n": 6, "title": "M&A", "points": 20, "topic": "Mergers and debt",
    "chapters": [24, 26],
    "merke": "Ny runde: egenkapital som opsjon fra prediksjon 4 · som eksemplet i forelesning 16 "
             "(1:28:43, «It's like a hint from me»), med uavhengige tilstander · fusjon av belånte firma 35 %",
    "body": e6_body, "parts": [e6a, e6b, e6c, e6d, e6e],
}

SETT = {
    "id": SID,
    "kind": "mock",
    "fane": "pred",
    "nr": 5,
    "label": "Prediksjon 5",
    "minutes": 180,
    "points": 100,
    "format": "6 oppgaver · 100 poeng · ingen flervalg",
    "note": ("Ny runde på tre forklaringer fra prediksjon 2 og 4, pluss temaer som ikke er gått i "
             "de fire første settene: aksjonærenes stemme, utbytte mot tilbakekjøp regnet, FTE, "
             "nedlegging med gebyr og en fusjon uten synergier. Ta den på tid med penn og papir."),
    "facts": [
        "Prediction exam in Kurbatov's format: 6 exercises, 100 points, 180 minutes, no multiple "
        "choice, calculator and one bilingual dictionary permitted.",
        "Points per exercise: 10 · 10 · 20 · 20 · 20 · 20. Two verbal exercises with sentence "
        "budgets, then four computational exercises.",
        "The formula sheet is handed out.",
        "Recommended precision: 4 decimal places. An error carried forward is not penalised again "
        "in later parts.",
        "Written for this app from the prediction of the 2026 exam. Every number in the solutions "
        "is computed in a script.",
    ],
    "exercises": [e1, e2, e3, e4, e5, e6],
}


# kriteriene vises som ren tekst (feltet escapes): r<sub>U</sub> blir r_U
def ren_kriterium(c):
    c = re.sub(r"<sub>(.*?)</sub>", r"_\1", c)
    c = re.sub(r"<sup>(.*?)</sup>", r"^\1", c)
    return c.replace("&lt;", "<").replace("&gt;", ">")


for e in SETT["exercises"]:
    for o in [e, *e.get("parts", [])]:
        if "criteria" in o:
            o["criteria"] = [ren_kriterium(c) for c in o["criteria"]]

# ================================================================== kontroller
feil = []


def ren(t):
    return re.sub(r"</?(sub|sup|b|i|em|strong)>", "", str(t))


def regler(hvor, t):
    r = ren(t)
    if "—" in r:
        feil.append(f"{hvor}: tankestrek")
    if re.search(r",\s+and\b", r):
        m = re.search(r",\s+and\b", r)
        feil.append(f"{hvor}: komma før and: …{r[max(0, m.start() - 50):m.end() + 10]}…")
    if re.search(r",\s+og\b", r):
        feil.append(f"{hvor}: komma før og")
    if re.search(r"Kurbatov[^.!?]*\b(he|his|him|himself|she|her|hers)\b", r):
        feil.append(f"{hvor}: pronomen om Kurbatov")
    if re.search(r"\b(he|his|him|himself|she|her|hers)\b", re.sub(r"<[^>]+>", " ", r)):
        feil.append(f"{hvor}: kjønnet pronomen")
    if re.search(r"\d\s-\s\d|\(-\d|=\s-\d", re.sub(r"<[^>]+>", " ", r)):
        feil.append(f"{hvor}: bindestrek brukt som minus")
    if re.search(r"decimal places", r) and hvor != "sett":
        feil.append(f"{hvor}: «decimal places» i oppgaveteksten")


for t in [SETT["note"], SETT["label"], *SETT["facts"]]:
    regler("sett", t)
assert sum(e["points"] for e in SETT["exercises"]) == 100
assert [e["points"] for e in SETT["exercises"]] == [10, 10, 20, 20, 20, 20]
for e in SETT["exercises"]:
    hvor = f"E{e['n']}"
    for k in ("title", "body", "solution", "merke"):
        if k in e:
            regler(hvor, e[k])
    for c in e.get("criteria", []):
        regler(hvor, c)
    for o in [e, *e.get("parts", [])]:
        for c in o.get("criteria", []):
            if re.search(r"<[a-zA-Z/]", c):
                feil.append(f"{hvor}: markup i kriteriene")
    if re.search(r"<[a-zA-Z/]", e["merke"]):
        feil.append(f"{hvor}: markup i merke")
    if e.get("parts"):
        assert sum(p["points"] for p in e["parts"]) == e["points"], hvor
        assert 4 <= len(e["parts"]) <= 9, hvor
        for p in e["parts"]:
            for k in ("body", "solution"):
                assert isinstance(p[k], str), (hvor, p["label"], k)
                regler(f"{hvor}{p['label']}", p[k])
            for c in p["criteria"]:
                regler(f"{hvor}{p['label']}", c)
        siste = e["parts"][-1]
        assert SVAR[f"{SID}:{e['n']}:{siste['label']}"]["type"] == "tekst", hvor
        assert 3 <= siste["points"] <= 5, hvor
        assert e["parts"][0]["points"] <= 3, hvor          # del a er lett
    else:
        assert e["points"] == 10 and e.get("solution") and e.get("criteria"), hvor

# tallene i svar-dataene skal stå i løsningsteksten (samme logikk som tools/sjekk-svar.js)


def tall_i(tekst):
    t = re.sub(r"<[^>]*>", " ", str(tekst)).replace("&minus;", "−").replace("&nbsp;", " ")
    t = re.sub(r"&[a-z]+;", " ", t).replace("−", "-").replace("–", "-")
    ut = []
    for m in re.finditer(r"-?\d{1,3}(?:[, ]\d{3})+(?:\.\d+)?|-?\d*\.\d+|-?\d+", t):
        s = re.sub(r"[, ](?=\d{3}\b)", "", m.group(0))
        try:
            n = float(s)
        except ValueError:
            continue
        ut += [n, abs(n)]
    return ut


def innenfor(n, v, t):
    return abs(n - v) <= max(t.get("abs", 0), t.get("tol", 0.01) * abs(v), 1e-9)


for e in SETT["exercises"]:
    deler = e.get("parts") or [dict(e, label="")]
    for p in deler:
        k = f"{SID}:{e['n']}:{p['label']}"
        if k not in SVAR:
            feil.append(f"{k}: mangler svar-data")
            continue
        d = SVAR[k]
        if d["type"] == "blandet":
            assert 0 < d["tallPoeng"] < p["points"], k
        if d["type"] in ("tall", "blandet"):
            kilde = " ".join([p.get("solution", ""), " ".join(p.get("criteria", []))])
            nums = tall_i(kilde)
            for t in d["tall"]:
                if not any(innenfor(n, t["verdi"], t) or (t["enhet"] == "%" and innenfor(n * 100, t["verdi"], t))
                           for n in nums):
                    feil.append(f"{k} {t['navn']}: hovedverdien {t['verdi']} står ikke i løsningen")
for k in SVAR:
    if not any(k == f"{SID}:{e['n']}:{p['label']}" for e in SETT["exercises"]
               for p in (e.get("parts") or [dict(e, label="")])):
        feil.append(f"{k}: svar-data uten oppgave")

# feller og avrunding mot den effektive toleransen max(abs, tol × |v|) (prediksjon-spek, «Toleranser»)


def godtas(nokkel, navn, v):
    t = next(x for x in SVAR[nokkel]["tall"] if x["navn"] == navn)
    return any(abs(v - c) <= max(t.get("abs", 0), t.get("tol", 0.01) * abs(c))
               for c in [t["verdi"], *t.get("alt", [])])


K3, K4_, K5, K6 = f"{SID}:3:", f"{SID}:4:", f"{SID}:5:", f"{SID}:6:"
FELLER = [  # (nøkkel, felt, galt svar)
    # E3
    (K3 + "a", "Value of the equity", VOP3),
    (K3 + "a", "Share price", VOP3 / N3),
    (K3 + "b", "Share price right after the dividend", P0_3),
    (K3 + "c", "Number of shares repurchased", NREP3_FELLE),
    (K3 + "c", "Share price right after the repurchase", PEX3),
    (K3 + "d", "Number of shares sold", SELG3_FELLE),
    (K3 + "d", "Total wealth of the investor", HOLD3 * PEX3),
    (K3 + "e", "Number of new shares", NNY3_FELLE),
    (K3 + "e", "Price of the new shares", P0_3),
    (K3 + "e", "Price of the new shares", PEX3),
    # E4
    (K4_ + "a", "FCF<sub>1</sub>", FCF4_FELLE_EBITDA[0]),
    (K4_ + "a", "FCF<sub>2</sub>", FCF4_FELLE_EBITDA[1]),
    (K4_ + "a", "FCF<sub>3</sub>", FCF4_FELLE_EBITDA[2]),
    (K4_ + "a", "FCF<sub>1</sub>", FCF4_FELLE_NIVAA[0]),
    (K4_ + "a", "FCF<sub>1</sub>", FCF4_FELLE_UTEN_NWC[0]),
    (K4_ + "a", "FCF<sub>2</sub>", FCF4_FELLE_UTEN_NWC[1]),
    (K4_ + "a", "FCF<sub>3</sub>", FCF4_FELLE_NIVAA[2]),
    (K4_ + "b", "r<sub>U</sub>", 100 * RU4_FELLE_BD0),
    (K4_ + "b", "r<sub>U</sub>", 100 * RU4_FELLE_DE),
    (K4_ + "b", "β<sub>D</sub> of Hedegaard", 0.0),
    (K4_ + "c", "r<sub>E</sub> of the line", 100 * RE4_FELLE_DE),
    (K4_ + "c", "r<sub>E</sub> of the line", 100 * RE4_FELLE_DV),
    (K4_ + "c", "r<sub>E</sub> of the line", 100 * (RF4 + BE_C * MRP4)),
    (K4_ + "c", "r<sub>wacc</sub> of the line", 100 * RW4_FELLE_PRE),
    (K4_ + "c", "r<sub>wacc</sub> of the line", 100 * RU4),
    (K4_ + "c", "V<sup>L</sup><sub>0</sub>", VL4_FELLE_PRE),
    (K4_ + "c", "V<sup>L</sup><sub>0</sub>", VU4),
    (K4_ + "c", "NPV", VL4_FELLE_PRE - UTLEGG4),
    (K4_ + "c", "NPV", VL4[0] - CAP4),
    (K4_ + "d", "D<sub>0</sub>", D4_FELLE_NPV),
    (K4_ + "e", "FCFE<sub>1</sub>", FCFE4_FELLE_SKATT[0]),
    (K4_ + "e", "FCFE<sub>1</sub>", FCFE4_FELLE_UTENLAAN[0]),
    (K4_ + "e", "FCFE<sub>2</sub>", FCFE4_FELLE_SKATT[1]),
    (K4_ + "e", "FCFE<sub>3</sub>", FCFE4_FELLE_UTENLAAN[2]),
    (K4_ + "e", "E<sub>0</sub>", E04_FELLE_RU),
    (K4_ + "e", "E<sub>0</sub>", E04_FELLE_UTENLAAN),
    (K4_ + "e", "E<sub>0</sub>", VL4[0]),
    (K4_ + "f", "V<sup>U</sup><sub>0</sub>", VU4_FELLE_RW),
    (K4_ + "f", "PV(TS)", PVTS4_FELLE_RD),
    (K4_ + "f", "PV(TS)", PVTS4_FELLE_TAUD),
    # E5
    (K5 + "a", "Value at t = 1, strong demand", VH5_FELLE),
    (K5 + "a", N5A_L, VL5_FELLE),
    (K5 + "b", "ρ (strong demand)", 100 * RHO5_FELLE_EX),
    (K5 + "b", "ρ (strong demand)", 100 * RHO5_FELLE_CE),
    (K5 + "b", "ρ (strong demand)", 100 * (1 - RHO5)),
    (K5 + "b", "ρ (strong demand)", 100 * P_REELL5),
    (K5 + "c", N5C, NPV5_UTEN_FELLE_REELL),
    (K5 + "c", N5C, -I5 + (0.5 * VH5 + 0.5 * VL5) / (1 + RF5)),
    (K5 + "c", N5C, rute(RHO5_FELLE_EX)[0]),
    (K5 + "d", "NPV today with the option", NPV5_MED_FELLE_NULL),
    (K5 + "d", "NPV today with the option", NPV5_MED_FELLE_UTENCF),
    (K5 + "d", "NPV today with the option", NPV5_MED_FELLE_REELL),
    (K5 + "d", "NPV today with the option", NPV5_MED_FELLE_EXRHO),
    (K5 + "d", "Value of the option", NPV5_MED),
    (K5 + "d", "Value of the option", NPV5_MED_FELLE_NULL - NPV5_UTEN),
    (K5 + "e", "Highest closing fee", GEB5_FELLE_UTENCF),
    (K5 + "e", "Highest closing fee", (RHO5_FELLE_EX * VH5 - I5 * (1 + RF5)) / (1 - RHO5_FELLE_EX) + CL5),
    # E6
    (K6 + "a", "Debt, Kalvøya", DA6_FELLE_UDISK),
    (K6 + "a", "Equity, Kalvøya", EA6 * (1 + RF6)),
    (K6 + "a", "Debt, Granfoss", DB6 * (1 + RF6)),
    (K6 + "b", "Debt of the merged firm", DA6 + DB6),
    (K6 + "b", "Debt of the merged firm", DM6 * (1 + RF6)),
    (K6 + "b", "Equity of the merged firm", EM6_FELLE_SUM),
    (K6 + "c", N6C_D, -DD6),
    (K6 + "d", "Equity of the merged firm after the new bond", EM6),
    (K6 + "d", "Equity of the merged firm after the new bond", EKX6 * (1 + RF6)),
    (K6 + "d", "Amount raised by the new bond", X6),
    (K6 + "d", "Amount raised by the new bond", DD6),
]
RIKTIGE = [  # (nøkkel, felt, riktig svar med avrundede mellomtall)
    (K4_ + "b", "r<sub>U</sub>", 100 * (RF4 + round(BU4, 4) * MRP4)),
    (K4_ + "c", "r<sub>E</sub> of the line", 100 * K4_RUND["re"]),
    (K4_ + "c", "r<sub>wacc</sub> of the line", 100 * round(RW4, 4)),
    (K4_ + "c", "V<sup>L</sup><sub>0</sub>", K4_RUND["v"][0]),
    (K4_ + "c", "NPV", K4_RUND["v"][0] - UTLEGG4),
    (K4_ + "d", "D<sub>0</sub>", round(VL4[0], 2) * DV4),
    (K4_ + "e", "FCFE<sub>1</sub>", K4_RUND["fcfe"][0]),
    (K4_ + "e", "E<sub>0</sub>", K4_RUND["e0"]),
    (K4_ + "e", "E<sub>0</sub>", sum(round(FCFE4[t], 2) / (1 + round(RE4, 4)) ** (t + 1) for t in range(3))),
    (K4_ + "f", "V<sup>U</sup><sub>0</sub>", K4_RUND["vu"]),
    (K4_ + "f", "PV(TS)", K4_RUND["pvts"]),
    (K4_ + "f", "PV(TS)", sum(round(TS4[t], 4) / (1 + round(RU4, 4)) ** (t + 1) for t in range(3))),
    (K5 + "b", "ρ (strong demand)", 100 * RHO5_RUND),
    (K5 + "c", N5C, rute(RHO5_RUND)[0]),
    (K5 + "d", "NPV today with the option", rute(RHO5_RUND)[1]),
    (K5 + "d", "Value of the option", rute(RHO5_RUND)[1] - rute(RHO5_RUND)[0]),
    (K5 + "e", "Highest closing fee", geb_maks(RHO5_RUND)),
    (K5 + "e", "Highest closing fee", geb_maks(round(RHO5, 3))),
    (K6 + "a", "Equity, Kalvøya", round(EA6, 2)),
    (K6 + "c", N6C_D, round(DM6, 2) - round(DA6, 2) - round(DB6, 2)),
    (K6 + "d", "Amount raised by the new bond", round(PROV6, 2)),
]
for k, navn, v in FELLER:
    if godtas(k, navn, v):
        feil.append(f"{k} {navn}: fellen {v:.4f} godtas")
for k, navn, v in RIKTIGE:
    if not godtas(k, navn, v):
        feil.append(f"{k} {navn}: riktig svar {v:.4f} avvises")
# hovedfellene i de nye rundene skal ligge godt utenfor
assert abs(RHO5_FELLE_EX - RHO5) / RHO5 > 0.1
assert abs(NPV5_MED_FELLE_REELL - NPV5_MED) > 50
assert abs(EM6 - (EA6 + EB6)) / EM6 > 0.2

# ingen reserveverdier (prediksjon-spek, «Ingen reserveverdier»)
for e in SETT["exercises"]:
    for p in [e, *e.get("parts", [])]:
        for felt in ("body", "solution"):
            if re.search(r"could not solve|reserve", str(p.get(felt, "")), re.I):
                feil.append(f"E{e['n']}{p.get('label', '')}: reserveverdi i {felt}")
        if any(re.search(r"reserve", c, re.I) for c in p.get("criteria", [])):
            feil.append(f"E{e['n']}{p.get('label', '')}: reserveverdi i kriteriene")
for k, d in SVAR.items():
    if "reserve" in d.get("merknad", ""):
        feil.append(f"{k}: reserve i merknad")

# svar som lekker: hovedverdien skal ikke stå i oppgaveteksten eller i en tidligere del
for e in SETT["exercises"]:
    tekst_for = re.sub(r"<[^>]+>", " ", e["body"])
    for p in e.get("parts", []):
        tekst_for += " " + re.sub(r"<[^>]+>", " ", p["body"])
        d = SVAR[f"{SID}:{e['n']}:{p['label']}"]
        for t in d.get("tall", []):
            v = t["verdi"]
            if abs(v) < 10 and abs(v - round(v)) < 1e-9:
                continue
            for s in {f"{abs(v):.2f}", f"{abs(v):.4f}", f"{abs(v):,.2f}"} | ({f"{abs(v):.0f}", f"{abs(v):,.0f}"} if abs(v - round(v)) < 1e-9 else set()):
                if re.search(r"(?<![\d.,])" + re.escape(s) + r"(?![\d])", tekst_for):
                    feil.append(f"{SID}:{e['n']}:{p['label']} {t['navn']}: {s} står i oppgaveteksten")

# feltnavnene røper ikke retningen (mk-spek, lærdommer)
for k, d in SVAR.items():
    for t in d.get("tall", []):
        if (re.search(r"\b(gain|loss|saving|benefit|fall|rise)\b",
                      re.sub(r"\((negative for a fall|negative if below zero|as a positive amount)\)", "", t["navn"]), re.I)
                and "(+) or" not in t["navn"]):
            feil.append(f"{k}: feltnavnet «{t['navn']}» røper retningen")

# ingen to felt i samme oppgave med samme verdi (et senere felt skal ikke være gratis)
# Unntak: kursen etter tilbakekjøpet er uendret; det er MM-poenget i E3 c (som H2024 E3e).
SAMME_LOV = {("Share price", "Share price right after the repurchase")}
for e in SETT["exercises"]:
    sett_verdier = []
    for p in e.get("parts", []):
        for t in SVAR[f"{SID}:{e['n']}:{p['label']}"].get("tall", []):
            sett_verdier.append((p["label"], t["navn"], t["verdi"]))
    for i, (l1, n1, v1) in enumerate(sett_verdier):
        for l2, n2, v2 in sett_verdier[i + 1:]:
            if abs(v1 - v2) <= 1e-6 * max(1, abs(v1)) and (n1, n2) not in SAMME_LOV:
                feil.append(f"E{e['n']}: {l1} {n1} og {l2} {n2} har samme verdi {v1}")

if feil:
    for x in feil:
        print("FEIL", x)
    sys.exit("skriver ingenting")

# ord i oppgaveteksten og antall leveranser
ord_ = 0
lev = 0
for e in SETT["exercises"]:
    ord_ += len(re.sub(r"<[^>]+>", " ", e["body"]).split())
    for p in e.get("parts", []):
        ord_ += len(re.sub(r"<[^>]+>", " ", p["body"]).split())
for k, d in SVAR.items():
    lev += len(d.get("tall", [])) + (1 if d["type"] in ("tekst", "blandet") else 0)
assert lev <= 52, lev

json.dump(SETT, open(UT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(SVAR, open(UT_SVAR, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print(f"Skrev {UT} og {UT_SVAR}")
print(f"Ord i oppgaveteksten: {ord_}, leveranser: {lev}, svar-oppføringer: {len(SVAR)}")
print(f"E3: E {E3V:.4f}, P0 {P0_3:.4f}, div {DIV3:.4f}, ex {PEX3:.4f}, tilbakekjøp {NREP3:.4f} m, "
      f"selg {SELG3:.4f}, formue {FORM3:.2f}, emisjon P {PEX3E:.4f} n {NNY3:.6f}")
print(f"E4: FCF {[round(x, 4) for x in FCF4]}, β_D {BD_C:.4f}, β_U {BU4:.4f}, r_U {RU4:.6f}, "
      f"r_E {RE4:.6f}, r_wacc {RW4:.6f}, V^L {[round(x, 4) for x in VL4]}, NPV {NPV4:.4f}, "
      f"D {[round(x, 4) for x in D4]}, FCFE {[round(x, 4) for x in FCFE4]}, E0 {E04:.4f}, "
      f"V^U {VU4:.4f}, PV(TS) {PVTS4:.4f}")
print(f"E5: V_H {VH5:.4f}, V_L {VL5:.4f}, ρ {RHO5:.6f}, NPV uten {NPV5_UTEN:.4f}, med {NPV5_MED:.4f}, "
      f"opsjon {OPS5:.4f}, maks gebyr {GEBMAX5:.4f} (reell-felle {NPV5_MED_FELLE_REELL:.4f})")
print(f"E6: D_A {DA6:.4f}, E_A {EA6:.4f}, D_B {DB6:.4f}, E_B {EB6:.4f}, D_M {DM6:.4f}, E_M {EM6:.4f}, "
      f"ΔD {DD6:.4f}, X {X6:.4f}, proveny {PROV6:.4f}, put {PUTA6:.4f}+{PUTB6:.4f} mot {PUTM6:.4f}")
