"""Prediksjon 6 for FIE402: toppvalget i den endelige prediksjonen (2. desember 2026).

Kjør fra hvor som helst:  python3 -I fag/fie402/_pred/pred6_regn.py

Oppdraget står i docs/fie402-prediksjon-spek.md («Pred6 og pred7: den endelige prediksjonen»,
tabellen «Pred6: toppvalget»). Seks oppgaver, 10 · 10 · 20 · 20 · 20 · 20 poeng, 180 minutter.
Settet er ikke en ny runde: temaene er valgt etter sannsynlighet.

- E1 (10) Governance: eierens verktøykasse. En familie med 30 % i et forskningstungt selskap
  som har fått sin første leder utenfra. Tre tiltak à 3 poeng (mekanisme, kobling til casen,
  kostnad eller grense) og én setning om hvordan pakken holder lederen villig til å ta risiko.
- E2 (10) Kursfall på 12 % ved en emisjon: signalet, én annen grunn og et bedre alternativ med
  begrunnelsen (risikofri gjeld er verdt det samme uansett hva ledelsen vet).
- E3 (20) MM-rekapitalisering fra en evigvarende kontantstrøm: verdi, kurs og r_U, tilbakekjøp
  finansiert med ny gjeld (to likninger), ny r_E og utbytte per aksje, selger mot den som blir.
  Så selskapsskatt og permanent gjeld: kurs før, PV(TS) = τD, kurs ved kunngjøring, antall aksjer
  til ny kurs. Hale: hvem får gevinsten og to friksjoner som stopper 100 % gjeld.
- E4 (20) Prosjekt i et firma med detaljerte firmatall som felle: FCF i år 1 fra EBIT,
  avskrivning, investering og ΔNWC, r_U fra to sammenlignbare (gjeldsbeta 0 og gjeldsbeta fra
  CAPM), D/E som må gjøres om til D/V, r_E, r_wacc, NPV over tre år, gjeldskapasitet og APV.
- E5 (20) Realopsjon uten oppgitte sannsynligheter: ρ fra en notert aksje, NPV nå, verdien av å
  vente, den replikerende porteføljen (Δ og lån) med formelarkets nye linje, investeringskostnaden
  som gir likegyldighet og en hale om amerikansk opsjon.
- E6 (20) Dealsannsynlighet med seks måneder: long-short med egne penger, den selvfinansierte
  varianten fra opptak 16 (1:14:18), markedsverdiene og et motiv utenom synergier, hale om et år
  ekstra ventetid.

Skriptet regner hvert tall, asserter sjekkene (WACC = APV, summer, ρ mellom 0 og 1, at hver kjent
felle faller utenfor toleransen og at riktige svar med avrundede mellomtall faller innenfor) og
skriver pred6.json og pred6_svar.json i samme mappe. Er noe galt, skrives ingenting.
"""
import json
import os
import re
import sys

HER = os.path.dirname(os.path.abspath(__file__))
UT = os.path.join(HER, "pred6.json")
UT_SVAR = os.path.join(HER, "pred6_svar.json")
SID = "pred6"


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


# feltnavn (vises før studenten svarer: nøytrale, med fortegnsregel der det trengs)
N3A_E = "Value of the equity"
N3A_P = "Share price"
N3B_P = "Share price right after the announcement"
N3B_N = "Number of shares repurchased"
N3C_RE = "r<sub>E</sub> after the repurchase"
N3C_DIV = "Expected dividend per share"
N3E_P0 = "Share price before the announcement"
N3E_TS = "PV of the tax shield on the new debt"
N3E_P1 = "Share price right after the announcement"
N3E_N = "Number of shares repurchased"
N4A_FCF = "FCF<sub>1</sub>"
N4A_UT = "Total outlay at t = 0"
N4B_G = "r<sub>U</sub> of Gjesdal Lading"
N4B_K = "r<sub>U</sub> of Karmsund Energi"
N4B_P = "r<sub>U</sub> of the project"
N4C_RE = "r<sub>E</sub> of the project"
N4C_RW = "r<sub>wacc</sub> of the project"
N4D = "NPV of the project (negative if below zero)"
N4E = ["D<sub>0</sub>", "D<sub>1</sub>", "D<sub>2</sub>"]
N4F_VU = "Unlevered value of the free cash flows"
N4F_TS = "PV of the interest tax shields"
N5A = "ρ (high state)"
N5B = "NPV of building today (negative if below zero)"
N5C_H = "NPV at t = 1, high state (negative if below zero)"
N5C_L = "NPV at t = 1, low state (negative if below zero)"
N5C_W = "Value today of the option to wait"
N5D_D = "Δ: number of Fennmark shares (negative for a short position)"
N5D_B = "Risk-free position today (negative for borrowing)"
N5E = "I (if it exists)"
N6A_V = "Offer value per Brunnen share"
N6A_G = "Offer value minus Brunnen's share price today"
N6B_S = "Value in six months if the deal is completed"
N6B_F = "Value in six months if the deal is blocked"
N6B_P = "Implied probability of completion"
N6C_C = "Amount deposited today"
N6C_S = "Value in six months if the deal is completed (negative if below zero)"
N6C_F = "Value in six months if the deal is blocked (negative if below zero)"
N6D_K = "Change in Kronberg's market value (negative if it is lower)"
N6D_B = "Change in Brunnen's market value (negative if it is lower)"

# ================================================================== E3: MM-rekapitalisering, så skatt
FCF3 = 72.0                              # evig fri kontantstrøm fra t = 1 (EUR m)
N3 = 24.0                                # millioner aksjer
D3, RD3, RE3 = 300.0, 0.04, 0.10         # risikofri, permanent gjeld
DIVTOT3 = FCF3 - RD3 * D3                # til aksjonærene hvert år
E3V = DIVTOT3 / RE3
P3 = E3V / N3
V3 = E3V + D3
RU3 = E3V / V3 * RE3 + D3 / V3 * RD3
assert near(DIVTOT3, 60) and near(E3V, 600) and near(P3, 25) and near(V3, 900)
assert near(RU3, 0.08) and near(FCF3 / V3, RU3)
NY3 = 120.0                              # ny gjeld, alt til tilbakekjøp
DNY3 = D3 + NY3
# to likninger: n·P = NY3 og (N − n)·P = V − D_ny  =>  N·P = V − D
P3B = (V3 - D3) / N3
NREP3 = NY3 / P3B
NIGJEN3 = N3 - NREP3
ENY3 = V3 - DNY3
assert near(P3B, P3) and near(NREP3, 4.8) and near(NIGJEN3 * P3B, ENY3)
RE3NY = RU3 + DNY3 / ENY3 * (RU3 - RD3)
DIV3NY = (FCF3 - RD3 * DNY3) / NIGJEN3
DIV3FOR = DIVTOT3 / N3
assert near(RE3NY, 0.115) and near(DIV3NY, 2.875) and near(DIV3FOR, 2.5)
assert near(DIV3NY / RE3NY, P3B)         # aksjen er fortsatt verdt 25
assert near(ENY3 / V3 * RE3NY + DNY3 / V3 * RD3, RU3)
# med skatt og permanent gjeld
TAU3 = 0.25
VU3 = FCF3 / RU3
VL3 = VU3 + TAU3 * D3
E3T = VL3 - D3
P3T = E3T / N3
PVTS3 = TAU3 * NY3
E3T_KUNNGJ = E3T + PVTS3                 # egenkapitalen rett etter kunngjøringen, før tilbakekjøpet
P3T1 = E3T_KUNNGJ / N3
NREP3T = NY3 / P3T1
E3T_ETTER = VU3 + TAU3 * DNY3 - DNY3
assert near(VU3, 900) and near(VL3, 975) and near(P3T, 28.125) and near(PVTS3, 30)
assert near(P3T1, 29.375)
assert near((N3 - NREP3T) * P3T1, E3T_ETTER)      # kursen holder seg etter tilbakekjøpet
assert near(P3T1 - P3T, PVTS3 / N3)               # hoppet er skatteskjoldet per aksje
# feller
E3_FELLE_HELE = FCF3 / RE3                        # hele FCF diskontert med r_E
RU3_FELLE_BYTTET = D3 / V3 * RE3 + E3V / V3 * RD3
RU3_FELLE_DE = (1 - D3 / E3V) * RE3 + D3 / E3V * RD3   # D/E brukt som D/V
P3B_FELLE = (E3V - NY3) / N3                      # «kursen faller»
RE3NY_FELLE_DV = RU3 + DNY3 / V3 * (RU3 - RD3)
RE3NY_FELLE_GAMMEL_E = RU3 + DNY3 / E3V * (RU3 - RD3)
RE3NY_FELLE_BARE_NY = RU3 + NY3 / ENY3 * (RU3 - RD3)
DIV3NY_FELLE_N = (FCF3 - RD3 * DNY3) / N3
DIV3NY_FELLE_RENTE = DIVTOT3 / NIGJEN3
P3T_FELLE_ETTAAR = (VU3 + TAU3 * RD3 * D3 - D3) / N3
PVTS3_FELLE_ALT = TAU3 * DNY3
PVTS3_FELLE_ETTAAR = TAU3 * RD3 * NY3
P3T1_FELLE_UTEN_GAMMEL = (V3 - D3 + PVTS3) / N3   # skatteskjoldet på gammel gjeld glemt
NREP3T_FELLE_GAMMEL = NY3 / P3T                   # delt på kursen før kunngjøringen
NREP3T_FELLE_MM = NY3 / P3                        # delt på kursen uten skatt
assert abs(NREP3T_FELLE_GAMMEL - NREP3T) / NREP3T > 0.04

# ================================================================== E4: prosjekt med WACC og APV
RF4, RM4 = 0.03, 0.09
MRP4 = RM4 - RF4
# Hagland (firmaet, fellen)
H_EBIT, H_DEP, H_E, H_D, H_BETA = 900.0, 260.0, 7200.0, 1800.0, 0.60
# sammenlignbare
BE_G, DE_G, BD_G = 1.26, 0.40, 0.0
BE_K, DE_K, RD_K = 1.35, 0.50, 0.048
WD_G = DE_G / (1 + DE_G)
WD_K = DE_K / (1 + DE_K)
BU_G = (1 - WD_G) * BE_G + WD_G * BD_G
BD_K = (RD_K - RF4) / MRP4
BU_K = (1 - WD_K) * BE_K + WD_K * BD_K
RU_G = RF4 + BU_G * MRP4
RU_K = RF4 + BU_K * MRP4
RU4 = (RU_G + RU_K) / 2
assert near(BU_G, 0.9) and near(BD_K, 0.3) and near(BU_K, 1.0)
assert near(RU_G, 0.084) and near(RU_K, 0.09) and near(RU4, 0.087)
# samme r_U med avkastninger i stedet for betaer
assert near((1 - WD_K) * (RF4 + BE_K * MRP4) + WD_K * RD_K, RU_K)
# prosjektet
TAU4, DE4, RD4 = 0.28, 0.60, 0.045
DV4 = DE4 / (1 + DE4)
assert near(DV4, 0.375)
CAP4, YEARS4 = 270.0, 3
DEP4 = CAP4 / YEARS4
NWC0, NWC1 = 24.0, 36.0
EBIT1, CAPEX1 = 75.0, 20.0
FCF1 = EBIT1 * (1 - TAU4) + DEP4 - CAPEX1 - (NWC1 - NWC0)
FCF4 = [FCF1, 130.0, 165.0]
UTLEGG4 = CAP4 + NWC0
assert near(FCF1, 112) and near(UTLEGG4, 294)


def kjede(ru, rd=RD4, d=DV4, de=DE4):
    re_ = ru + de * (ru - rd)
    rw = (1 - d) * re_ + d * rd * (1 - TAU4)
    assert near(rw, ru - d * TAU4 * rd)
    v = [0.0] * 4
    for t in (2, 1, 0):
        v[t] = (FCF4[t] + v[t + 1]) / (1 + rw)
    dd = [d * x for x in v]
    ts = [TAU4 * rd * dd[t] for t in range(3)]
    vu = sum(FCF4[t] / (1 + ru) ** (t + 1) for t in range(3))
    pvts = sum(ts[t] / (1 + ru) ** (t + 1) for t in range(3))
    return dict(re=re_, rw=rw, v=v, d=dd, ts=ts, vu=vu, pvts=pvts)


K4 = kjede(RU4)
RE4, RW4, VL4, D4, TS4, VU4, PVTS4 = (K4[k] for k in ("re", "rw", "v", "d", "ts", "vu", "pvts"))
NPV4 = VL4[0] - UTLEGG4
assert near(RE4, 0.1122) and near(RW4, 0.082275)
assert NPV4 > 0 and RW4 < RU4 < RE4
assert near(VU4 + PVTS4, VL4[0], 1e-9)            # WACC = APV
GAP4 = RU4 - RW4
assert near(GAP4, TAU4 * RD4 * DV4)
# feller
FCF1_FELLE_NIVAA = EBIT1 * (1 - TAU4) + DEP4 - CAPEX1 - NWC1
FCF1_FELLE_UTEN_NWC = EBIT1 * (1 - TAU4) + DEP4 - CAPEX1
FCF1_FELLE_UTEN_AVSKR = EBIT1 * (1 - TAU4) - CAPEX1 - (NWC1 - NWC0)
FCF1_FELLE_SKATT_ALT = (EBIT1 + DEP4) * (1 - TAU4) - CAPEX1 - (NWC1 - NWC0)
FCF1_FELLE_UTEN_CAPEX = EBIT1 * (1 - TAU4) + DEP4 - (NWC1 - NWC0)
RU_G_FELLE_DE = RF4 + (1 - DE_G) * BE_G * MRP4                   # D/E brukt som D/V
RU_G_FELLE_INGEN = RF4 + BE_G * MRP4                             # ikke unlevered
RU_K_FELLE_BD0 = RF4 + (1 - WD_K) * BE_K * MRP4                  # gjeldsbeta 0
RU_K_FELLE_DE = RF4 + ((1 - DE_K) * BE_K + DE_K * BD_K) * MRP4   # D/E brukt som D/V
RU4_FELLE_BD0 = (RU_G + RU_K_FELLE_BD0) / 2
RU4_FELLE_DE = (RU_G_FELLE_DE + RU_K_FELLE_DE) / 2
RU4_FELLE_HAGLAND = RF4 + H_BETA * MRP4
RU4_FELLE_HAGLAND_U = RF4 + H_E / (H_E + H_D) * H_BETA * MRP4
RE4_FELLE_DV = RU4 + DV4 * (RU4 - RD4)                           # D/V i stedet for D/E
RW4_FELLE_DE = (1 - DE4) * RE4 + DE4 * RD4 * (1 - TAU4)          # D/E brukt som D/V
RW4_FELLE_TAU = (1 - DV4) * RE4 + DV4 * RD4 * TAU4               # τ i stedet for 1 − τ
RW4_FELLE_PRE = (1 - DV4) * RE4 + DV4 * RD4                      # uten skatt
RW4_FELLE_REDV = (1 - DV4) * RE4_FELLE_DV + DV4 * RD4 * (1 - TAU4)


def pv3(r):
    return sum(FCF4[t] / (1 + r) ** (t + 1) for t in range(3))


NPV4_FELLE_PV = VL4[0]                                           # verdien, ikke NPV
NPV4_FELLE_FIRMA = H_E + H_D + NPV4                              # firmaets verdi
NPV4_FELLE_RU = pv3(RU4) - UTLEGG4
NPV4_FELLE_DE = pv3(RW4_FELLE_DE) - UTLEGG4
NPV4_FELLE_TAU = pv3(RW4_FELLE_TAU) - UTLEGG4
NPV4_FELLE_CAP = VL4[0] - CAP4                                   # arbeidskapitalen glemt i utlegget
D40_FELLE_DE = DE4 * VL4[0]
D40_FELLE_NPV = DV4 * NPV4
D40_FELLE_UTLEGG = DV4 * UTLEGG4
PVTS4_FELLE_RD = sum(TS4[t] / (1 + RD4) ** (t + 1) for t in range(3))
PVTS4_FELLE_RW = sum(TS4[t] / (1 + RW4) ** (t + 1) for t in range(3))
PVTS4_FELLE_TAUD = TAU4 * D4[0]
VU4_FELLE_RW = VL4[0]
K4_RUND = kjede(round(RU4, 4))

# ================================================================== E5: bygge nå eller vente
RF5 = 0.05
I5 = 640.0
CH5, CL5 = 48.0, 26.0                    # kontantstrøm per år, første ett år etter bygging
S0_5, SU5, SD5 = 42.0, 56.0, 36.0        # Fennmark-aksjen, ingen utbytte før t = 1
RHO5 = ((1 + RF5) * S0_5 - SD5) / (SU5 - SD5)
assert 0 < RHO5 < 1 and near(RHO5, 0.405)
assert near((RHO5 * SU5 + (1 - RHO5) * SD5) / (1 + RF5), S0_5)
VH5 = CH5 + CH5 / RF5                    # verdien ved t = 1 av et anlegg bygd i dag
VL5 = CL5 + CL5 / RF5
assert near(VH5, 1008) and near(VL5, 546)


def naa(rho, i=I5, vh=VH5, vl=VL5):
    return -i + (rho * vh + (1 - rho) * vl) / (1 + RF5)


NPV5_NAA = naa(RHO5)
N1H5 = -I5 + CH5 / RF5                   # bygd ved t = 1: første kontantstrøm ved t = 2
N1L5 = -I5 + CL5 / RF5
assert near(NPV5_NAA, 58.2) and near(N1H5, 320) and near(N1L5, -120)


def vente(rho, i=I5):
    return (rho * max(-i + CH5 / RF5, 0) + (1 - rho) * max(-i + CL5 / RF5, 0)) / (1 + RF5)


VENT5 = vente(RHO5)
assert VENT5 > NPV5_NAA > 0
CU5, CD5 = max(N1H5, 0), max(N1L5, 0)
DELTA5 = (CU5 - CD5) / (SU5 - SD5)
B5 = (CD5 - SD5 * DELTA5) / (1 + RF5)
assert near(DELTA5, 16) and near(DELTA5 * S0_5 + B5, VENT5)      # porteføljen koster det opsjonen er verdt
assert near(DELTA5 * SU5 + B5 * (1 + RF5), CU5) and near(DELTA5 * SD5 + B5 * (1 + RF5), CD5)


def likegyldig(rho):
    # −I + PV = ρ(C_H/r_f − I)/(1 + r_f), lav tilstand forkastes
    pv = naa(rho, i=0.0)
    k = rho / (1 + RF5)
    i = (pv - k * CH5 / RF5) / (1 - k)
    assert CL5 / RF5 < i < CH5 / RF5     # lav tilstand bygges ikke, høy bygges
    assert near(naa(rho, i=i), vente(rho, i=i), 1e-9)
    return i


ISTAR5 = likegyldig(RHO5)
assert near(ISTAR5, 533.8139534883721, 1e-9)
# under 520 bygges begge tilstander ved t = 1, og da er «nå» alltid best: ingen ny likegyldighet
for _i in (300.0, 400.0, 519.0):
    assert naa(RHO5, i=_i) > vente(RHO5, i=_i)
# feller
RHO5_FELLE_CE = (S0_5 - SD5) / (SU5 - SD5)                       # uten sikkerhetsekvivalent
RHO5_FELLE_ANLEGG = ((1 + RF5) * I5 - VL5) / (VH5 - VL5)         # anleggets verdier og kostnaden som «kurs»
RHO5_FELLE_BLANDET = ((1 + RF5) * S0_5 - CL5) / (CH5 - CL5)      # aksjekursen mot anleggets kontantstrømmer
RHO5_FELLE_KS = ((1 + RF5) * CL5 - CL5) / (CH5 - CL5)            # tull, men ligger langt unna
assert abs(RHO5_FELLE_ANLEGG - RHO5) > 0.1 and abs(RHO5 - (1 - RHO5)) > 0.15
NPV5_FELLE_UTEN_CF1 = naa(RHO5, vh=CH5 / RF5, vl=CL5 / RF5)      # kontantstrømmen ved t = 1 glemt
NPV5_FELLE_CF0 = naa(RHO5) + (RHO5 * CH5 + (1 - RHO5) * CL5)     # en ekstra kontantstrøm «i dag»
NPV5_FELLE_HALV = naa(0.5)
NPV5_FELLE_OMVENDT = naa(1 - RHO5)
NPV5_FELLE_ANLEGGRHO = naa(RHO5_FELLE_ANLEGG)
N1H5_FELLE = -I5 + VH5                                           # kontantstrøm allerede ved t = 1
N1L5_FELLE = -I5 + VL5
VENT5_FELLE_UDISK = RHO5 * CU5
VENT5_FELLE_NEG = (RHO5 * N1H5 + (1 - RHO5) * N1L5) / (1 + RF5)  # lav tilstand ikke satt til 0
VENT5_FELLE_HALV = vente(0.5)
VENT5_FELLE_OMVENDT = vente(1 - RHO5)
VENT5_FELLE_TILLEGG = VENT5 - NPV5_NAA                           # merverdien, ikke opsjonens verdi
DELTA5_FELLE_ANLEGG = (CU5 - CD5) / (VH5 - VL5)                  # anleggets verdier i nevneren
DELTA5_FELLE_NEG = (N1H5 - N1L5) / (SU5 - SD5)                   # lav tilstand ikke satt til 0
B5_FELLE_UDISK = CD5 - SD5 * DELTA5
B5_FELLE_S0 = -(DELTA5 * S0_5)
ISTAR5_FELLE_UTEN_CF1 = (naa(RHO5, i=0.0, vh=CH5 / RF5, vl=CL5 / RF5) - RHO5 / (1 + RF5) * CH5 / RF5) / (1 - RHO5 / (1 + RF5))
ISTAR5_FELLE_NULL = naa(RHO5, i=0.0)                             # NPV nå = 0
ISTAR5_FELLE_HALV = (naa(0.5, i=0.0) - 0.5 / (1 + RF5) * CH5 / RF5) / (1 - 0.5 / (1 + RF5))
RHO5_RUND = round(RHO5, 4)

# ================================================================== E6: dealsannsynlighet, seks måneder
RF6, T6 = 0.04, 0.5
G6 = (1 + RF6) ** T6
ER6_K, ER6_B = 2, 5                      # 2 Kronberg-aksjer for 5 Brunnen-aksjer
ER6 = ER6_K / ER6_B
PK0, PB0 = 150.0, 48.0                   # før kunngjøringen
PK1, PB1 = 153.0, 58.0                   # i dag
NK6, NB6 = 100.0, 36.0                   # millioner aksjer
TILBUD6 = ER6 * PK1
GAP6 = TILBUD6 - PB1
assert near(TILBUD6, 61.2) and near(GAP6, 3.2)
UT6 = ER6_B * PB1                        # 5 Brunnen-aksjer
KORT6 = ER6_K * PK1                      # 2 Kronberg-aksjer solgt short
VS6 = KORT6 * G6
VF6 = KORT6 * G6 + ER6_B * PB0 - ER6_K * PK0
CE6 = UT6 * G6
PROB6 = (CE6 - VF6) / (VS6 - VF6)
assert near(UT6, 290) and near(KORT6, 306) and 0 < PROB6 < 1
assert near(PROB6 * VS6 + (1 - PROB6) * VF6, CE6)
# selvfinansiert: betal aksjene med short-inntekten og sett resten i banken
REST6 = KORT6 - UT6
WS6 = REST6 * G6
WF6 = REST6 * G6 + ER6_B * PB0 - ER6_K * PK0
PROB6_SELV = -WF6 / (WS6 - WF6)
assert near(REST6, 16) and near(PROB6_SELV, PROB6) and WF6 < 0 < WS6
assert near(VS6 - VF6, 60) and near(WS6 - WF6, 60)
DK6 = (PK1 - PK0) * NK6
DB6 = (PB1 - PB0) * NB6
assert near(DK6, 300) and near(DB6, 360)
PREMIE6 = TILBUD6 / PB0 - 1
MK0, MB0 = PK0 * NK6, PB0 * NB6
# ett år senere (T = 1,5) med samme kurser: bare som sidebemerkning i løsningen
G6_SEN = (1 + RF6) ** (T6 + 1)
PROB6_SEN = (UT6 * G6_SEN - (KORT6 * G6_SEN + ER6_B * PB0 - ER6_K * PK0)) / 60
assert PROB6_SEN < PROB6
# feller
TILBUD6_FELLE_GAMMEL = ER6 * PK0
VS6_FELLE_UTEN = KORT6                                           # ingen rente
VS6_FELLE_AAR = KORT6 * (1 + RF6)                                # helt år
VF6_FELLE_UTEN = KORT6 + ER6_B * PB0 - ER6_K * PK0
VF6_FELLE_AAR = KORT6 * (1 + RF6) + ER6_B * PB0 - ER6_K * PK0
VF6_FELLE_IDAG = KORT6 * G6 + ER6_B * PB1 - ER6_K * PK1          # kursene går ikke tilbake
PROB6_FELLE_100 = (UT6 - VF6) / (VS6 - VF6)                      # utlegget uten (1 + r_f)^T
PROB6_FELLE_AAR = (UT6 * (1 + RF6) - VF6_FELLE_AAR) / 60
PROB6_FELLE_UTEN = (UT6 - VF6_FELLE_UTEN) / 60
PROB6_FELLE_HALV = (CE6 - VF6_FELLE_UTEN) / 60                   # rente på utlegget, ikke på innskuddet
WS6_FELLE_UTEN = REST6
WS6_FELLE_AAR = REST6 * (1 + RF6)
WF6_FELLE_UTEN = REST6 + ER6_B * PB0 - ER6_K * PK0
WF6_FELLE_AAR = REST6 * (1 + RF6) + ER6_B * PB0 - ER6_K * PK0
# enkel rente over seks måneder skiller seg mindre enn avrunding og godtas (prediksjon-spek)
PROB6_ENKEL = (UT6 * (1 + RF6 * T6) - (KORT6 * (1 + RF6 * T6) - 60)) / 60
assert abs(PROB6_ENKEL - PROB6) < 1e-4

# ================================================================== tekstene
# ---------------------------------------------------------------- E1
e1 = {
    "n": 1,
    "title": "Governance",
    "points": 10,
    "topic": "Corporate governance",
    "chapters": [27],
    "merke": "Formen Kurbatov skisserte i forelesning 17 (1:18:44), med en case svaret må bruke · "
             "governance som teori 90 %, denne vinkelen 40 %",
    "body": P(
        "You speak for the Ellesmere family, which owns 30% of Ellesmere Biosensors Inc., a "
        "US-listed medical technology company. Funds (the largest with 4%) and thousands of "
        "small investors own the rest. The board has just hired the first CEO from outside the "
        "family.",
    ) + (
        "<ul><li>The board has nine directors: three family members, four current or former "
        "executives and two independents.</li>"
        "<li>Ellesmere spends 19% of its sales on research. A new sensor takes about seven "
        "years to develop and most projects fail.</li>"
        "<li>The draft contract gives the CEO a fixed salary and a cash bonus on this year's "
        "earnings per share, with dismissal without compensation if earnings fall two years "
        "in a row.</li>"
        "<li>Ellesmere reports once a year and says nothing about its research. Only 35% of "
        "the shares outside the family were voted at the last annual meeting.</li></ul>"
    ) + P(
        "You want the CEO to act in the owners' interest without being scared away from the "
        "risks the research needs. Select three measures (about three sentences each: how it "
        "works, why it fits Ellesmere and its cost or limit; 3 points each). Add one sentence "
        "on how they together keep the CEO willing to take risk (1 point).",
    ),
    "solution": P(
        "<b>Model answer (three measures, about three sentences each).</b>",
        "<b>1. A board with a majority of independent directors.</b> The family uses its 30% to "
        "replace three of the executives, so that five of the nine directors are independent "
        "and they alone sit on the pay and audit committees. Today seven of nine are family or "
        "executives: they know the business, but executives will not question a CEO who is "
        "their boss, while independent directors have no ties to protect (an independent board "
        "is «one of the first check marks», recording 17, 1:19:39). The cost is knowledge: "
        "outsiders understand sensors less well, so the family keeps its three seats and one "
        "executive on a board that stays at nine.",
        "<b>2. Long-term shares instead of the bonus on this year's earnings per share.</b> The "
        "cash bonus is replaced by Ellesmere shares that the CEO cannot sell for about seven "
        "years, the length of a sensor project. A bonus on this year's earnings pays the CEO to "
        "cut the research budget of 19% of sales, which lifts earnings now and destroys value "
        "later; shares pay only when the owners gain. The cost is that the CEO carries risk "
        "the CEO cannot control and will ask for higher pay; with options instead of shares "
        "the CEO could even be paid for gambles.",
        "<b>3. Protection against bad luck.</b> The rule that allows dismissal without "
        "compensation after two years of falling earnings is removed and the CEO gets a "
        "severance payment (a golden parachute) if dismissed for results, not for misconduct. "
        "Most projects fail and take seven years, so a CEO who can lose everything after two "
        "weak years will stop funding risky research and do only the safe minimum "
        "(recording 17, 1:16:34 to 1:17:27). The limit: the parachute also pays a CEO who is "
        "simply bad, so it is capped and the board keeps the right to dismiss.",
        "<b>Closing sentence (1 point).</b> The independent board judges the CEO's decisions "
        "instead of two years of earnings, the shares reward the long-run value and the "
        "severance removes the fear of being punished for an honest failure, so the CEO is "
        "watched closely but is still willing to bet on new sensors.",
        "<b>Also accepted.</b> More transparency: quarterly reports and a yearly update on the "
        "research projects make it harder to hide poor decisions; the cost is the work and "
        "that competitors read the same reports. Getting the other owners to vote: only with a "
        "how, for example meetings with the largest funds; thousands of small investors cannot "
        "be made to study the company and vote, since each bears the whole cost and gets a "
        "tiny share of the gain (recording 17, 1:20:33 to 1:21:51). A chair who is not the CEO, "
        "a clawback, proxy access in the bylaws. Keeping one share class: it limits "
        "entrenchment, but two classes let a family raise capital and keep control. As in "
        "Kurbatov's H2025 key, any reasonable measure with an explanation earns points.",
    ),
    "criteria": [
        "Three distinct measures, about three sentences each, 3 points each: 1 for how the "
        "measure makes the CEO act for the owners (the mechanism), 1 for the link to "
        "Ellesmere's facts and 1 for the cost or limit of the measure.",
        "A label alone («independent board», «stock options», «more monitoring») earns at most "
        "1 of the 3 points for that measure.",
        "Facts that count as a link: seven of nine directors are family or executives, the "
        "family's 30%, research at 19% of sales with a seven-year cycle and many failures, the "
        "bonus on this year's earnings per share, dismissal after two years of falling "
        "earnings, one report a year, 35% turnout.",
        "An independent board is the first check mark (recording 17, 1:19:39), but full points "
        "need why insiders monitor this CEO poorly. An argument for 7 to 11 directors is "
        "accepted; «a smaller board works better» alone is not.",
        "Measures with two sides need both sides for the third point: long-term shares or "
        "options (tie pay to value, but load risk on the CEO or reward gambles), a golden "
        "parachute (protects risk-taking, but also pays for failure), one share class (limits "
        "entrenchment, but two classes let founders raise capital and keep control).",
        "«Make the shareholders vote» earns points only with a how (meetings and direct contact "
        "with the largest funds); small investors cannot be forced to do research and vote "
        "(recording 17, 1:20:33 to 1:21:51).",
        "Closing sentence (1 point): monitoring or pay that punishes every failure makes the "
        "CEO do only the safe minimum; the answer says how its own measures avoid this.",
        "Two versions of the same tool with the same argument count once. Any reasonable "
        "measure with an explanation is accepted, as in Kurbatov's H2025 key. Length is not "
        "rewarded.",
    ],
}
svar(1, "", {"type": "tekst"})

# ---------------------------------------------------------------- E2
e2 = {
    "n": 2,
    "title": "Security Issues",
    "points": 10,
    "topic": "Equity issues",
    "chapters": [11, 13, 14],
    "merke": "Teorispørsmålet Kurbatov skisserte i oppsummeringen (opptak 18, 48:05), med ny "
             "bedrift · navngitt som mulig teorioppgave · emisjon som teori 40 %",
    "body": P(
        "Falkirk Cold Storage plc owns refrigerated warehouses that it lets to supermarket "
        "chains on ten-year contracts. It has £140 million in cash, debt of 10% of its "
        "firm value and a share price that has risen 60% in a year. Falkirk announces a "
        "seasoned equity offering (SEO) of £300 million to build four new warehouses. On the "
        "announcement the share price falls by 12%.",
        "What are the potential reasons for the fall? Explain the negative signal that the "
        "issue sends (4 points) and give one other possible reason (2 points). What would have "
        "been a better way to raise the £300 million and why (4 points)? Five to six sentences "
        "in total are enough. Use Falkirk's facts.",
    ),
    "solution": P(
        "<b>Model answer (six sentences).</b>",
        "<b>The signal.</b> (1) Falkirk's managers know more about the true value of the "
        "warehouses and the contracts than outside investors do. (2) Managers who act for the "
        "existing shareholders sell new shares when they think the price is too high, because "
        "the new investors then overpay, so investors read the SEO as news that the shares are "
        "overvalued and cut the price at once. (3) The signal is strong here: the price is up "
        "60% in a year and Falkirk had £140 million in cash and almost no debt, yet it chose "
        "equity.",
        "<b>One other reason.</b> (4) £300 million on top of £140 million in cash puts more "
        "money in the managers' hands than four warehouses may need, so investors fear that "
        "part of it is spent on empire building or on warehouses with a negative NPV (the "
        "free cash flow problem).",
        "<b>A better way.</b> (5) Follow the pecking order: first use the £140 million of "
        "cash, since internal money is not sold to anyone and reveals nothing about what the "
        "managers think the shares are worth. (6) Then borrow the remaining £160 million: with "
        "ten-year contracts with supermarket chains and debt of only 10% of firm value the "
        "new debt is close to risk-free and a risk-free claim is worth the same whether the "
        "managers hold good or bad news, so investors cannot overpay for it and the issue "
        "sends no signal; equity comes last (recording 18, 37:50 to 38:40 and 47:55 to 48:38).",
        "<b>Also accepted.</b> As the other reason: the need for outside money shows that the "
        "cash flows from the warehouses are weaker than investors thought; the market doubts "
        "the four new warehouses; with so little debt the market had expected a loan, so "
        "equity gives up the expected tax shields; price pressure, since demand for the shares "
        "slopes downwards. <b>Not accepted on its own:</b> «dilution». New shares sold at a "
        "fair price do not lower the value of the old shares, so the fall must come from what "
        "the issue tells investors. Issue costs are far too small to explain 12% of the value "
        "of all the shares.",
    ),
    "criteria": [
        "The signal (4 points): managers know more than investors (1); they prefer to issue "
        "shares when the shares are overvalued, because new investors then overpay to the "
        "benefit of the old shareholders (1); investors understand this, read the issue as bad "
        "news and cut the price at the announcement (1); a link to Falkirk: the 60% rise, or "
        "that it had £140 million in cash and little debt and still chose equity (1).",
        "A label alone («asymmetric information», «adverse selection», «Myers-Majluf», «negative "
        "signal») earns at most 1 of the 4 points.",
        "One other reason (2 points): 1 for a distinct reason and 1 for its mechanism. Typical: "
        "free cash flow (more cash for managers to spend on empire building or negative-NPV "
        "projects). Also accepted with a mechanism: internal cash flows are weaker than "
        "expected, the market doubts the warehouses, lost expected tax shields, price pressure. "
        "A second version of overvaluation does not count. «Dilution» alone earns nothing.",
        "A better way (4 points): the order cash first, then debt, equity last (1); why cash: "
        "no securities are sold, so nothing is revealed (1); why debt: the value of safe debt "
        "does not depend on what the managers know, so it cannot be mispriced and issuing it "
        "sends no signal (1); a link to Falkirk: £140 million covers almost half or the "
        "ten-year contracts and the low debt make new debt close to risk-free (1).",
        "Naming «the pecking order» or «debt is less information-sensitive» without the reason "
        "(the value does not depend on the managers' information) earns nothing for that point.",
        "Five to six sentences in total. Length is not rewarded.",
    ],
}
svar(2, "", {"type": "tekst"})

# ---------------------------------------------------------------- E3
e3_body = P(
    "Assume perfect capital markets: no taxes, no transaction costs and all trades at fair "
    f"prices. Lindau Wasserwerke AG, a water utility, produces a free cash flow of "
    f"EUR {f(FCF3, 0)} million a year forever, the first one year from now. It has {f(N3, 0)} "
    f"million shares and EUR {f(D3, 0)} million of risk-free, permanent debt at the risk-free "
    f"rate of {pc(RD3, 0)}. Each year Lindau pays the interest and pays out the rest as a "
    f"dividend. Its equity cost of capital is {pc(RE3, 0)}.",
)

e3a = {
    "label": "a", "points": 3,
    "body": P("What is Lindau's equity worth, what is the share price and what is the "
              "unlevered cost of capital (r<sub>U</sub>)?"),
    "solution": P(
        "<b>Cash flow to the shareholders.</b> Dividend = FCF − r<sub>D</sub> × D = "
        f"{f(FCF3, 0)} − {f(RD3, 2)} × {f(D3, 0)} = {f(DIVTOT3, 0)} a year.",
        f"<b>Equity.</b> E = dividend/r<sub>E</sub> = {f(DIVTOT3, 0)}/{f(RE3, 2)} = "
        f"<b>EUR {f(E3V, 0)} million</b>.",
        f"<b>Share price.</b> P = E/N = {f(E3V, 0)}/{f(N3, 0)} = <b>EUR {f(P3, 2)}</b>.",
        f"<b>Unlevered cost of capital.</b> V = E + D = {f(E3V, 0)} + {f(D3, 0)} = {f(V3, 0)}. "
        "r<sub>U</sub> = (E/V) × r<sub>E</sub> + (D/V) × r<sub>D</sub> = "
        f"({f(E3V, 0)}/{f(V3, 0)}) × {pc(RE3, 0)} + ({f(D3, 0)}/{f(V3, 0)}) × {pc(RD3, 0)} = "
        f"<b>{pc(RU3, 2)}</b>.",
        f"<b>Check.</b> FCF/V = {f(FCF3, 0)}/{f(V3, 0)} = {pc(FCF3 / V3, 2)}.",
    ),
    "criteria": [
        f"Equity {f(E3V, 0)}: the dividend {f(DIVTOT3, 0)} (free cash flow minus interest) "
        f"discounted at r_E (1 point). {f(E3_FELLE_HELE, 0)} discounts the whole free cash "
        "flow at r_E.",
        f"Share price {f(P3, 2)} (1 point).",
        f"r_U = {pc(RU3, 2)}, from the weighted average or from FCF/V (1 point). The weights "
        "are E/V and D/V, not D/E.",
    ],
}
svar(3, "a", {"type": "tall", "tall": [
    tall(N3A_E, E3V, "EUR m"),
    tall(N3A_P, P3, "EUR"),
    tall("r<sub>U</sub>", 100 * RU3, "%"),
]})

e3b = {
    "label": "b", "points": 4,
    "body": P(
        f"Lindau announces that it will borrow EUR {f(NY3, 0)} million more (also risk-free "
        f"and permanent at {pc(RD3, 0)}) and use all of it to repurchase shares.",
        "What is the share price right after the announcement? How many shares are "
        "repurchased?",
    ),
    "solution": P(
        "<b>No value is created.</b> In a perfect market the mix of debt and equity does not "
        f"change the value of the firm: V stays at {f(V3, 0)}.",
        "<b>Two equations.</b> Let P be the price at which the shares are bought and n the "
        "number repurchased (million).",
        f"n × P = {f(NY3, 0)} (the new debt pays for the repurchase)",
        f"({f(N3, 0)} − n) × P = V − D<sub>new</sub> = {f(V3, 0)} − {f(DNY3, 0)} = {f(ENY3, 0)} "
        "(the equity that remains)",
        f"<b>Sum.</b> {f(N3, 0)} × P = {f(NY3 + ENY3, 0)}, so P = <b>EUR {f(P3B, 2)}</b>: the "
        "price does not move at the announcement.",
        f"<b>Shares.</b> n = {f(NY3, 0)}/{f(P3B, 2)} = <b>{f(NREP3, 1)} million shares</b>; "
        f"{f(NIGJEN3, 1)} million remain.",
    ),
    "criteria": [
        f"Price right after the announcement {f(P3B, 2)}, unchanged, with the reason: the "
        "firm value does not depend on the financing in a perfect market (2 points).",
        f"Shares repurchased {f(NREP3, 1)} million, from the two equations or directly as "
        f"{f(NY3, 0)}/{f(P3B, 2)} (2 points).",
        f"A price of {f(P3B_FELLE, 2)} subtracts the new debt from the equity before the "
        "repurchase: the cash raised is still in the firm at that moment.",
    ],
}
svar(3, "b", {"type": "tall", "tall": [
    tall(N3B_P, P3B, "EUR"),
    tall(N3B_N, NREP3, "m shares", alt=[NREP3 * 1e6]),
], "merknad": "Kursen er lik (a): det er MM-poenget i deloppgaven. alt godtar antallet skrevet ut."})

e3c = {
    "label": "c", "points": 3,
    "body": P("What is the equity cost of capital after the repurchase? What dividend per "
              "share do the remaining shareholders expect each year?"),
    "solution": P(
        "<b>Equity cost of capital.</b> r<sub>E</sub> = r<sub>U</sub> + (D/E) × "
        f"(r<sub>U</sub> − r<sub>D</sub>), with D = {f(DNY3, 0)} and E = {f(ENY3, 0)}.",
        f"r<sub>E</sub> = {pc(RU3, 0)} + ({f(DNY3, 0)}/{f(ENY3, 0)}) × ({pc(RU3, 0)} − "
        f"{pc(RD3, 0)}) = <b>{pc(RE3NY, 2)}</b>.",
        "<b>Dividend per share.</b> (FCF − r<sub>D</sub> × D)/shares = "
        f"({f(FCF3, 0)} − {f(RD3, 2)} × {f(DNY3, 0)})/{f(NIGJEN3, 1)} = "
        f"{f(FCF3 - RD3 * DNY3, 1)}/{f(NIGJEN3, 1)} = <b>EUR {f(DIV3NY, 4)}</b> "
        f"(before: {f(DIVTOT3, 0)}/{f(N3, 0)} = {f(DIV3FOR, 2)}).",
        f"<b>Check.</b> {f(DIV3NY, 4)}/{f(RE3NY, 3)} = {f(DIV3NY / RE3NY, 2)}: the share is "
        "still worth the same.",
    ),
    "criteria": [
        f"r_E = {pc(RE3NY, 2)} with D/E = {f(DNY3, 0)}/{f(ENY3, 0)} (1.5 points). "
        f"{pc(RE3NY_FELLE_DV, 2)} uses D/V; {pc(RE3NY_FELLE_GAMMEL_E, 2)} uses the equity "
        "before the repurchase.",
        f"Dividend per share {f(DIV3NY, 4)}: the higher interest and the lower number of "
        f"shares (1.5 points). {f(DIV3NY_FELLE_N, 2)} divides by {f(N3, 0)} million shares.",
    ],
}
svar(3, "c", {"type": "tall", "tall": [
    tall(N3C_RE, 100 * RE3NY, "%"),
    tall(N3C_DIV, DIV3NY, "EUR"),
]})

e3d = {
    "label": "d", "points": 3,
    "body": P("Compare a shareholder who sells in the repurchase with one who keeps the "
              "shares. Is either better off than before the announcement? Explain briefly."),
    "solution": P(
        f"<b>The seller</b> receives EUR {f(P3B, 2)} in cash per share, exactly what the share "
        "was worth before the announcement.",
        f"<b>The one who stays</b> expects a higher dividend, {f(DIV3NY, 4)} instead of "
        f"{f(DIV3FOR, 2)}, but the equity is riskier with more debt ahead of it, so the "
        f"required return rises from {pc(RE3, 0)} to {pc(RE3NY, 1)}. The share is worth "
        f"{f(DIV3NY, 4)}/{f(RE3NY, 3)} = {f(P3B, 2)}, as before.",
        "<b>Conclusion.</b> Neither is better or worse off. In a perfect market the "
        "repurchase is a zero-NPV trade at a fair price: it only changes how the same free "
        "cash flow is split between lenders and shareholders (MM). A shareholder who dislikes "
        "the higher risk can sell some shares and lend the money.",
    ),
    "criteria": [
        f"The seller gets {f(P3B, 2)} per share, the value before the announcement (1 point).",
        "The one who stays: a higher expected dividend is offset by higher risk and a higher "
        f"r_E, so the share is still worth {f(P3B, 2)} (1 point).",
        "Conclusion with the reason: neither is better or worse off, because in a perfect "
        "market the financing does not change the firm value and the shares are bought at a "
        "fair price (1 point). «MM holds» without the reason earns half.",
    ],
}
svar(3, "d", {"type": "tekst"})

e3e = {
    "label": "e", "points": 4,
    "body": P(
        f"Now assume instead that Lindau pays {pc(TAU3, 0)} corporate tax. The free cash flow "
        f"of EUR {f(FCF3, 0)} million is after tax (computed as if Lindau had no debt) and "
        "r<sub>U</sub> is as in (a). Ignore the equity "
        f"cost of capital of {pc(RE3, 0)}.",
        "What is the share price before any announcement? Lindau then announces, as a "
        f"surprise, the EUR {f(NY3, 0)} million of new permanent debt and the repurchase. What "
        "is the present value of the tax shield on the new debt, the share price right after "
        "the announcement and the number of shares repurchased?",
    ),
    "solution": P(
        f"<b>Unlevered value.</b> V<sup>U</sup> = FCF/r<sub>U</sub> = {f(FCF3, 0)}/{f(RU3, 2)} "
        f"= {f(VU3, 0)}.",
        "<b>Levered value before the announcement.</b> V<sup>L</sup> = V<sup>U</sup> + "
        f"τ<sub>c</sub> × D = {f(VU3, 0)} + {f(TAU3, 2)} × {f(D3, 0)} = {f(VL3, 0)}.",
        f"<b>Share price before.</b> E = V<sup>L</sup> − D = {f(VL3, 0)} − {f(D3, 0)} = "
        f"{f(E3T, 0)}; P = {f(E3T, 0)}/{f(N3, 0)} = <b>EUR {f(P3T, 4)}</b>.",
        "<b>Tax shield on the new debt.</b> PV(TS) = τ<sub>c</sub> × D<sub>new</sub> = "
        f"{f(TAU3, 2)} × {f(NY3, 0)} = <b>EUR {f(PVTS3, 0)} million</b> (permanent debt).",
        "<b>Share price right after the announcement.</b> The market adds the tax shield at "
        f"once: E = {f(E3T, 0)} + {f(PVTS3, 0)} = {f(E3T_KUNNGJ, 0)}; P = "
        f"{f(E3T_KUNNGJ, 0)}/{f(N3, 0)} = <b>EUR {f(P3T1, 4)}</b>.",
        f"<b>Shares repurchased.</b> At the new price: {f(NY3, 0)}/{f(P3T1, 4)} = "
        f"<b>{f(NREP3T, 4)} million shares</b>.",
        f"<b>Check.</b> After the repurchase E = {f(VU3, 0)} + {f(TAU3, 2)} × {f(DNY3, 0)} − "
        f"{f(DNY3, 0)} = {f(E3T_ETTER, 0)} and {f(E3T_ETTER, 0)}/({f(N3, 0)} − "
        f"{f(NREP3T, 4)}) = {f(E3T_ETTER / (N3 - NREP3T), 4)}.",
        f"<b>The trap.</b> Dividing by the price before the announcement, {f(NY3, 0)}/"
        f"{f(P3T, 4)} = {f(NREP3T_FELLE_GAMMEL, 4)} million, is «the biggest mistake that "
        "people make» (recording 03, 1:00:59): the price jumps as soon as the debt is "
        "announced, so nobody sells at the old price.",
    ),
    "criteria": [
        f"Share price before the announcement {f(P3T, 4)}: V^L = V^U + τ_c D = {f(VL3, 0)} and "
        f"E = {f(E3T, 0)} (1 point).",
        f"PV(TS) on the new debt = τ_c × D_new = {f(PVTS3, 0)} (1 point).",
        f"Share price right after the announcement {f(P3T1, 4)}: the whole tax shield is in "
        "the price before any share is bought (1 point).",
        f"Shares repurchased {f(NREP3T, 4)} million, at the new price (1 point). "
        f"{f(NREP3T_FELLE_GAMMEL, 4)} million (the price before the announcement) and "
        f"{f(NREP3T_FELLE_MM, 1)} million (the price without taxes) are the classic error.",
    ],
}
svar(3, "e", {"type": "tall", "tall": [
    tall(N3E_P0, P3T, "EUR"),
    tall(N3E_TS, PVTS3, "EUR m"),
    tall(N3E_P1, P3T1, "EUR", tol=0.005),
    tall(N3E_N, NREP3T, "m shares", tol=0.005, alt=[NREP3T * 1e6]),
], "merknad": f"Fellene med gammel kurs ({NREP3T_FELLE_GAMMEL:.4f} og {NREP3T_FELLE_MM:.1f}) faller utenfor. "
              "alt godtar antallet skrevet ut."})

e3f = {
    "label": "f", "points": 3,
    "body": P("Who captures the value of the new tax shield: the shareholders who sell, those "
              "who stay or the lenders? In this model more debt always adds value. Give two "
              "reasons why real firms stay far below 100% debt (one sentence each)."),
    "solution": P(
        "<b>Who captures it.</b> All the shareholders, in equal measure. The price rises by "
        f"{f(PVTS3, 0)}/{f(N3, 0)} = EUR {f(PVTS3 / N3, 2)} per share at the announcement, "
        f"before anyone sells: the sellers are paid {f(P3T1, 4)} and those who stay hold "
        f"shares worth {f(P3T1, 4)}. The lenders buy risk-free debt at a fair price and gain "
        "nothing; the loser is the tax authority.",
        "<b>Reason 1: costs of financial distress.</b> More debt makes default more likely "
        "and default is costly: legal fees, lost customers and suppliers, assets sold in a "
        "fire sale below their value.",
        "<b>Reason 2: agency costs of debt.</b> When the debt is risky, managers who act for "
        "the shareholders may pass up positive-NPV projects whose gain goes to the lenders "
        "(debt overhang) or take excessive risk at the lenders' expense; lenders price this "
        "in, so the shareholders bear the cost.",
        "<b>In this model</b> the only friction is the tax, so 100% debt would be optimal "
        "(recording 03, 1:18:26). <b>Also accepted</b> as a reason: the tax shield is worth "
        "nothing in years without taxable profit; lost flexibility to finance future "
        "projects.",
    ),
    "criteria": [
        "All the shareholders share the gain equally, because the price rises at the "
        "announcement before the shares are bought back; the lenders get nothing (1 point).",
        "First reason with its mechanism, for example costs of financial distress (direct "
        "costs, lost customers or fire sales) (1 point).",
        "Second, distinct reason with its mechanism, for example agency costs of debt (the "
        "firm forgoes positive-NPV projects, or risk shifting) (1 point).",
        "A label alone («bankruptcy costs», «agency costs») earns half of that point. Two "
        "versions of the same cost count once.",
    ],
}
svar(3, "f", {"type": "tekst"})

e3 = {
    "n": 3, "title": "Capital Structure", "points": 20, "topic": "Recapitalisation",
    "chapters": [6, 7, 15],
    "merke": "«Assume perfect capital markets» (opptak 18, 21:07), som H2025 E3 fra en evigvarende "
             "kontantstrøm, med en ny forutsetning midt i oppgaven · rekapitalisering 70 %",
    "body": e3_body, "parts": [e3a, e3b, e3c, e3d, e3e, e3f],
}

# ---------------------------------------------------------------- E4
e4_body = P(
    "Hagland Dagligvare ASA is a Norwegian grocery wholesaler (NOK million):",
) + tabell(["", "Hagland today"], [
    ["EBIT a year", f(H_EBIT, 0)],
    ["Depreciation a year", f(H_DEP, 0)],
    ["Market value of equity", f(H_E, 0)],
    ["Debt", f(H_D, 0)],
    ["Equity beta", f(H_BETA, 2)],
]) + P(
    "Hagland is evaluating a project in a business that is new to it: fast chargers for "
    "electric lorries, run for three years and then closed. The project does not affect "
    "Hagland's other cash flows.",
) + (
    f"<ul><li>At t = 0 the chargers cost NOK {f(CAP4, 0)} million. Net working capital is "
    f"NOK {f(NWC0, 0)} million from t = 0 and NOK {f(NWC1, 0)} million from t = 1.</li>"
    f"<li>In Year 1 the project has an EBIT of NOK {f(EBIT1, 0)} million, depreciation of "
    f"NOK {f(DEP4, 0)} million and capital expenditure of NOK {f(CAPEX1, 0)} million.</li>"
    f"<li>The free cash flows in Years 2 and 3 are NOK {f(FCF4[1], 0)} million and "
    f"NOK {f(FCF4[2], 0)} million.</li>"
    f"<li>The tax rate is {pc(TAU4, 0)}. The project keeps a constant debt-to-equity ratio of "
    f"{f(DE4, 2)} at a cost of debt of {pc(RD4, 1)}.</li></ul>"
) + P(
    "Two listed charging companies have the same business risk as the project:",
) + tabell(["", "Gjesdal Lading", "Karmsund Energi"], [
    ["Equity beta", f(BE_G, 2), f(BE_K, 2)],
    ["Debt-to-equity ratio", f(DE_G, 2), f(DE_K, 2)],
    ["Debt", "debt beta 0", f"cost of debt {pc(RD_K, 1)}"],
]) + P(
    f"The risk-free rate is {pc(RF4, 0)} and the expected return on the market is "
    f"{pc(RM4, 0)}.",
)

e4a = {
    "label": "a", "points": 3,
    "body": P("What is the project's free cash flow in Year 1 and the total outlay at "
              "t = 0?"),
    "solution": P(
        "<b>Formula sheet.</b> FCF = EBIT × (1 − τ<sub>c</sub>) + Depreciation − CapEx − ΔNWC.",
        f"<b>Change in net working capital.</b> ΔNWC = {f(NWC1, 0)} − {f(NWC0, 0)} = "
        f"{f(NWC1 - NWC0, 0)}.",
        f"<b>Year 1.</b> FCF<sub>1</sub> = {f(EBIT1, 0)} × {f(1 - TAU4, 2)} + {f(DEP4, 0)} − "
        f"{f(CAPEX1, 0)} − {f(NWC1 - NWC0, 0)} = {f(EBIT1 * (1 - TAU4), 0)} + {f(DEP4, 0)} − "
        f"{f(CAPEX1, 0)} − {f(NWC1 - NWC0, 0)} = <b>NOK {f(FCF1, 0)} million</b>.",
        f"<b>Outlay at t = 0.</b> Chargers + net working capital = {f(CAP4, 0)} + {f(NWC0, 0)} "
        f"= <b>NOK {f(UTLEGG4, 0)} million</b>.",
        "<b>Not used.</b> Hagland's own EBIT and depreciation: only the project's incremental "
        "cash flows count.",
    ),
    "criteria": [
        f"FCF_1 = {f(FCF1, 0)}: tax on EBIT, depreciation of {f(DEP4, 0)} added back, capital "
        f"expenditure and the change in net working capital of {f(NWC1 - NWC0, 0)} subtracted "
        "(1.5 points).",
        f"{f(FCF1_FELLE_NIVAA, 0)} subtracts the level of net working capital instead of the "
        f"change («forgetting the delta»); {f(FCF1_FELLE_UTEN_AVSKR, 0)} does not add back the "
        "depreciation.",
        f"Outlay {f(UTLEGG4, 0)}, including the net working capital at t = 0 (1.5 points).",
        "Hagland's own figures are not used: only the project's cash flows count.",
    ],
}
svar(4, "a", {"type": "tall", "tall": [
    tall(N4A_FCF, FCF1, "NOK m"),
    tall(N4A_UT, UTLEGG4, "NOK m", alt=[-UTLEGG4]),
], "merknad": "alt godtar utlegget skrevet med minus."})

e4b = {
    "label": "b", "points": 3,
    "body": P("Find the unlevered cost of capital of each comparable firm. Use the average "
              "as the project's r<sub>U</sub>."),
    "solution": P(
        "<b>From D/E to D/V.</b> D/V = (D/E)/(1 + D/E). Gjesdal: "
        f"{f(DE_G, 2)}/{f(1 + DE_G, 2)} = {f(WD_G, 4)}. Karmsund: {f(DE_K, 2)}/{f(1 + DE_K, 2)} "
        f"= {f(WD_K, 4)}.",
        "<b>Formula sheet.</b> β<sub>U</sub> = (E/V) × β<sub>E</sub> + (D/V) × β<sub>D</sub> "
        "and r = r<sub>f</sub> + β × (E[R<sub>Mkt</sub>] − r<sub>f</sub>), with a market risk "
        f"premium of {pc(RM4, 0)} − {pc(RF4, 0)} = {pc(MRP4, 0)}.",
        f"<b>Gjesdal.</b> β<sub>U</sub> = {f(1 - WD_G, 4)} × {f(BE_G, 2)} + {f(WD_G, 4)} × 0 = "
        f"{f(BU_G, 4)}; r<sub>U</sub> = {pc(RF4, 0)} + {f(BU_G, 4)} × {pc(MRP4, 0)} = "
        f"<b>{pc(RU_G, 2)}</b>.",
        f"<b>Karmsund, debt beta.</b> β<sub>D</sub> = ({pc(RD_K, 1)} − {pc(RF4, 0)})/"
        f"{pc(MRP4, 0)} = {f(BD_K, 2)}.",
        f"<b>Karmsund.</b> β<sub>U</sub> = {f(1 - WD_K, 4)} × {f(BE_K, 2)} + {f(WD_K, 4)} × "
        f"{f(BD_K, 2)} = {f(BU_K, 4)}; r<sub>U</sub> = {pc(RF4, 0)} + {f(BU_K, 4)} × "
        f"{pc(MRP4, 0)} = <b>{pc(RU_K, 2)}</b>.",
        f"<b>The project.</b> r<sub>U</sub> = ({pc(RU_G, 2)} + {pc(RU_K, 2)})/2 = "
        f"<b>{pc(RU4, 2)}</b>.",
        f"<b>Not used.</b> Hagland's equity beta of {f(H_BETA, 2)} belongs to the grocery "
        "business, which has a different risk.",
    ),
    "criteria": [
        f"Gjesdal: r_U = {pc(RU_G, 2)}, with D/V = {f(WD_G, 4)} as the weight (1 point). "
        f"{pc(RU_G_FELLE_DE, 3)} uses D/E as if it were D/V.",
        f"Karmsund: debt beta {f(BD_K, 2)} from the CAPM and r_U = {pc(RU_K, 2)} (1 point). "
        f"A debt beta of 0 gives {pc(RU_K_FELLE_BD0, 2)}. The same answer through returns "
        "(r_E from the CAPM, then the weighted average with r_D) is accepted.",
        f"The project: the average, {pc(RU4, 2)} (1 point). Hagland's own beta is not used.",
    ],
}
svar(4, "b", {"type": "tall", "tall": [
    tall(N4B_G, 100 * RU_G, "%"),
    tall(N4B_K, 100 * RU_K, "%"),
    tall(N4B_P, 100 * RU4, "%"),
], "merknad": f"Fellene D/E brukt som D/V ({100 * RU_G_FELLE_DE:.3f} og {100 * RU_K_FELLE_DE:.2f}), "
              f"gjeldsbeta 0 for Karmsund ({100 * RU_K_FELLE_BD0:.2f}) og Haglands beta "
              f"({100 * RU4_FELLE_HAGLAND:.2f}) faller utenfor."})

e4c = {
    "label": "c", "points": 3,
    "body": P("Find the project's equity cost of capital and its after-tax WACC "
              "(r<sub>wacc</sub>)."),
    "solution": P(
        "<b>Equity cost of capital.</b> r<sub>E</sub> = r<sub>U</sub> + (D/E) × "
        f"(r<sub>U</sub> − r<sub>D</sub>) = {pc(RU4, 2)} + {f(DE4, 2)} × ({pc(RU4, 2)} − "
        f"{pc(RD4, 1)}) = <b>{pc(RE4, 2)}</b>.",
        f"<b>From D/E to D/V.</b> D/V = {f(DE4, 2)}/{f(1 + DE4, 2)} = {f(DV4, 3)} and "
        f"E/V = {f(1 - DV4, 3)}.",
        "<b>After-tax WACC.</b> r<sub>wacc</sub> = (E/V) × r<sub>E</sub> + (D/V) × "
        f"r<sub>D</sub> × (1 − τ<sub>c</sub>) = {f(1 - DV4, 3)} × {pc(RE4, 2)} + {f(DV4, 3)} × "
        f"{pc(RD4, 1)} × {f(1 - TAU4, 2)} = {pc((1 - DV4) * RE4, 4)} + "
        f"{pc(DV4 * RD4 * (1 - TAU4), 4)} = <b>{pc(RW4, 4)}</b>.",
        "<b>Check.</b> r<sub>U</sub> − (D/V) × τ<sub>c</sub> × r<sub>D</sub> = "
        f"{pc(RU4, 2)} − {f(DV4, 3)} × {f(TAU4, 2)} × {pc(RD4, 1)} = {pc(RW4, 4)}.",
    ),
    "criteria": [
        f"r_E = {pc(RE4, 2)}, with D/E = {f(DE4, 2)} in the formula (1.5 points). "
        f"{pc(RE4_FELLE_DV, 3)} uses D/V.",
        f"r_wacc = {pc(RW4, 4)}, with the weights E/V = {f(1 - DV4, 3)} and D/V = "
        f"{f(DV4, 3)} and the factor (1 − τ_c) on the debt (1.5 points).",
        f"{pc(RW4_FELLE_DE, 3)} uses {f(1 - DE4, 2)} and {f(DE4, 2)} as weights (D/E used as "
        f"D/V); {pc(RW4_FELLE_TAU, 3)} multiplies by τ_c instead of (1 − τ_c). The lecture "
        "warns about both (recording 09, 51:10).",
    ],
}
svar(4, "c", {"type": "tall", "tall": [
    tall(N4C_RE, 100 * RE4, "%"),
    tall(N4C_RW, 100 * RW4, "%"),
], "merknad": f"Fellene D/E som vekter ({100 * RW4_FELLE_DE:.3f}), τ i stedet for 1 − τ "
              f"({100 * RW4_FELLE_TAU:.3f}) og uten skatt ({100 * RW4_FELLE_PRE:.2f}) faller utenfor."})

e4d = {
    "label": "d", "points": 2,
    "body": P("What is the NPV of the project with the WACC method?"),
    "solution": P(
        "<b>Value of the free cash flows.</b> V<sup>L</sup><sub>0</sub> = Σ "
        "FCF<sub>t</sub>/(1 + r<sub>wacc</sub>)<sup>t</sup>.",
        f"V<sup>L</sup><sub>0</sub> = {f(FCF4[0], 0)}/{f(1 + RW4, 6)} + {f(FCF4[1], 0)}/"
        f"{f(1 + RW4, 6)}<sup>2</sup> + {f(FCF4[2], 0)}/{f(1 + RW4, 6)}<sup>3</sup> = "
        f"{f(FCF4[0] / (1 + RW4), 4)} + {f(FCF4[1] / (1 + RW4) ** 2, 4)} + "
        f"{f(FCF4[2] / (1 + RW4) ** 3, 4)} = {f(VL4[0], 4)}.",
        f"<b>NPV.</b> V<sup>L</sup><sub>0</sub> − outlay = {f(VL4[0], 4)} − {f(UTLEGG4, 0)} = "
        f"<b>NOK {f(NPV4, 4)} million</b>. Positive: accept.",
    ),
    "criteria": [
        f"The three free cash flows discounted at r_wacc: {f(VL4[0], 4)} (1 point).",
        f"NPV = {f(NPV4, 4)} after subtracting the outlay of {f(UTLEGG4, 0)} (1 point). "
        f"Stopping at {f(VL4[0], 2)} answers a different question: the task asks for the NPV "
        "of the project (recording 18, 6:41).",
        f"Discounting at r_U gives {f(NPV4_FELLE_RU, 2)}: that leaves out the tax shield.",
    ],
}
svar(4, "d", {"type": "tall", "tall": [
    tall(N4D, NPV4, "NOK m"),
], "merknad": f"Verdien {VL4[0]:.2f} (ikke NPV), firmaets verdi og diskontering med r_U "
              f"({NPV4_FELLE_RU:.2f}) faller utenfor."})

e4e = {
    "label": "e", "points": 3,
    "body": P("How much debt does the project support at t = 0, t = 1 and t = 2?"),
    "solution": P(
        "<b>Rule.</b> D<sub>t</sub> = (D/V) × V<sup>L</sup><sub>t</sub>, where "
        "V<sup>L</sup><sub>t</sub> is the value of the remaining free cash flows at "
        "r<sub>wacc</sub>.",
        f"<b>Values.</b> V<sup>L</sup><sub>2</sub> = {f(FCF4[2], 0)}/{f(1 + RW4, 6)} = "
        f"{f(VL4[2], 4)}; V<sup>L</sup><sub>1</sub> = ({f(FCF4[1], 0)} + {f(VL4[2], 4)})/"
        f"{f(1 + RW4, 6)} = {f(VL4[1], 4)}; V<sup>L</sup><sub>0</sub> = {f(VL4[0], 4)}.",
        f"<b>Debt.</b> D<sub>0</sub> = {f(DV4, 3)} × {f(VL4[0], 4)} = <b>{f(D4[0], 4)}</b>; "
        f"D<sub>1</sub> = {f(DV4, 3)} × {f(VL4[1], 4)} = <b>{f(D4[1], 4)}</b>; "
        f"D<sub>2</sub> = {f(DV4, 3)} × {f(VL4[2], 4)} = <b>{f(D4[2], 4)}</b> (NOK million).",
        "The debt is repaid as the project runs down, so that it stays at "
        f"{pc(DV4, 1)} of the value.",
    ),
    "criteria": [
        f"D_0 = {f(D4[0], 4)}, D_1 = {f(D4[1], 4)}, D_2 = {f(D4[2], 4)} (1 point each): "
        f"{pc(DV4, 1)} of the value of the remaining free cash flows.",
        f"The base is the value V^L, not the NPV and not the outlay; the ratio is D/V = "
        f"{f(DV4, 3)}, not D/E = {f(DE4, 2)} ({f(D40_FELLE_DE, 2)} at t = 0).",
    ],
}
svar(4, "e", {"type": "tall", "tall": [
    tall(N4E[t], D4[t], "NOK m", tol=0.003) for t in range(3)
]})

e4f = {
    "label": "f", "points": 3,
    "body": P("Use this debt to value the project with the APV method: find the unlevered "
              "value of the free cash flows and the present value of the interest tax "
              "shields."),
    "solution": P(
        "<b>Unlevered value.</b> V<sup>U</sup> = Σ FCF<sub>t</sub>/(1 + r<sub>U</sub>)"
        f"<sup>t</sup> = {f(FCF4[0], 0)}/{f(1 + RU4, 3)} + {f(FCF4[1], 0)}/{f(1 + RU4, 3)}"
        f"<sup>2</sup> + {f(FCF4[2], 0)}/{f(1 + RU4, 3)}<sup>3</sup> = "
        f"<b>{f(VU4, 4)}</b>.",
        "<b>Tax shields.</b> TS<sub>t</sub> = τ<sub>c</sub> × r<sub>D</sub> × "
        f"D<sub>t−1</sub>: {f(TAU4, 2)} × {f(RD4, 3)} × {f(D4[0], 4)} = {f(TS4[0], 4)}; "
        f"{f(TAU4, 2)} × {f(RD4, 3)} × {f(D4[1], 4)} = {f(TS4[1], 4)}; {f(TAU4, 2)} × "
        f"{f(RD4, 3)} × {f(D4[2], 4)} = {f(TS4[2], 4)}.",
        "<b>Present value.</b> With a constant debt-to-value ratio the shields are as risky "
        f"as the project and are discounted at r<sub>U</sub>: PV(TS) = {f(TS4[0], 4)}/"
        f"{f(1 + RU4, 3)} + {f(TS4[1], 4)}/{f(1 + RU4, 3)}<sup>2</sup> + {f(TS4[2], 4)}/"
        f"{f(1 + RU4, 3)}<sup>3</sup> = <b>{f(PVTS4, 4)}</b>.",
        f"<b>APV.</b> V<sup>L</sup> = V<sup>U</sup> + PV(TS) = {f(VU4, 4)} + {f(PVTS4, 4)} = "
        f"{f(VU4 + PVTS4, 4)}, the same as in (d). NPV = {f(VU4 + PVTS4, 4)} − "
        f"{f(UTLEGG4, 0)} = {f(NPV4, 4)}.",
    ),
    "criteria": [
        f"V^U = {f(VU4, 4)}: the free cash flows discounted at r_U (1.5 points).",
        f"PV(TS) = {f(PVTS4, 4)}: the three shields {f(TS4[0], 4)}, {f(TS4[1], 4)} and "
        f"{f(TS4[2], 4)}, discounted at r_U (1.5 points). Discounting at r_D gives "
        f"{f(PVTS4_FELLE_RD, 4)}; τ_c × D_0 = {f(PVTS4_FELLE_TAUD, 2)} is for permanent debt.",
        f"The sum {f(VU4 + PVTS4, 4)} equals the WACC value and the NPV is the same. A small "
        "rounding difference is fine.",
    ],
}
svar(4, "f", {"type": "tall", "tall": [
    tall(N4F_VU, VU4, "NOK m", tol=0.003),
    tall(N4F_TS, PVTS4, "NOK m", tol=0.004),
], "merknad": f"tol 0,3 % på V^U: V^L ({VL4[0]:.2f}) avvises. tol 0,4 % på PV(TS): diskontering med "
              f"r_wacc ({PVTS4_FELLE_RW:.4f}) og r_D ({PVTS4_FELLE_RD:.4f}) avvises."})

e4g = {
    "label": "g", "points": 3,
    "body": P("Is r<sub>wacc</sub> higher or lower than r<sub>U</sub> and what does the "
              "difference capture? Why do the two methods give the same value here? Explain "
              "briefly."),
    "solution": P(
        f"<b>Lower.</b> r<sub>wacc</sub> = {pc(RW4, 4)} against r<sub>U</sub> = {pc(RU4, 2)}. "
        "The difference is (D/V) × τ<sub>c</sub> × r<sub>D</sub> = "
        f"{f(DV4, 3)} × {f(TAU4, 2)} × {pc(RD4, 1)} = {f(100 * GAP4, 4)} percentage points: interest is deducted "
        "before tax, so debt is cheaper after tax. The only difference between the two rates "
        "is the factor (1 − τ<sub>c</sub>) on the cost of debt (recording 08, 1:24:02).",
        "<b>Same value.</b> Both methods value the same free cash flows and the same tax "
        "shields. The WACC method puts the shield into a lower discount rate; the APV method "
        "discounts at r<sub>U</sub> and adds the shields as a separate present value.",
        "<b>The condition.</b> They agree because the debt is kept at a constant share of the "
        "project's value: the shields then rise and fall with the value, are as risky as the "
        "project and are discounted at r<sub>U</sub>. With that policy one constant "
        "r<sub>wacc</sub> works for every year.",
    ),
    "criteria": [
        "r_wacc is lower than r_U, because interest is tax deductible: the difference is "
        "τ_c × r_D × D/V, or «the only difference is 1 − τ_c» (1 point).",
        "The two methods count the same tax shield once each: in the rate (WACC) or as a "
        "separate PV(TS) (APV) (1 point).",
        "The condition: a constant debt-to-value ratio, so the shields have the risk of the "
        "project and are discounted at r_U (1 point).",
        "«WACC includes taxes» without saying what the tax effect is earns half of the first "
        "point.",
    ],
}
svar(4, "g", {"type": "tekst"})

e4 = {
    "n": 4, "title": "Valuation", "points": 20, "topic": "WACC and APV",
    "chapters": [2, 3, 4, 17, 18],
    "merke": "Som H2024 E5 og H2025 E4, for et prosjekt over tre år med to sammenlignbare firmaer "
             "(opptak 09, 44:22) · verdsetting 90 %, WACC og APV 80 %",
    "body": e4_body, "parts": [e4a, e4b, e4c, e4d, e4e, e4f, e4g],
}

# ---------------------------------------------------------------- E5
e5_body = P(
    f"Holmsund Biogas AB can build a biogas plant for SEK {f(I5, 0)} million. The plant "
    "produces a cash flow every year forever, the first one year after it is built (built at "
    "t = 0: from t = 1; built at t = 1: from t = 2).",
    "At t = 1 the government decides for good whether fuel suppliers must blend in biogas. "
    f"With the rule (high state) a plant earns SEK {f(CH5, 0)} million a year from t = 1 on, "
    f"without it (low state) SEK {f(CL5, 0)} million a year. Once the decision is known, the "
    f"cash flows are certain. The risk-free rate is {pc(RF5, 0)} a year.",
    "The probabilities of the two states are unknown, but shares in Fennmark Energi AB, a listed "
    f"biogas producer, trade at SEK {f(S0_5, 2)} today. At t = 1 a share will be worth "
    f"SEK {f(SU5, 2)} in the high state and SEK {f(SD5, 2)} in the low state. Fennmark pays "
    "no dividend before t = 1.",
    "Holmsund can build today or wait and decide at t = 1, at the same cost.",
)

e5a = {
    "label": "a", "points": 3,
    "body": P("What is the risk-neutral probability of the high state?"),
    "solution": P(
        "<b>Formula sheet.</b> ρ = [(1 + r<sub>f</sub>) × S<sub>0</sub> − S<sub>d</sub>]/"
        "(S<sub>u</sub> − S<sub>d</sub>), with all three prices taken from the same traded "
        "asset: the Fennmark share.",
        f"ρ = ({f(1 + RF5, 2)} × {f(S0_5, 2)} − {f(SD5, 2)})/({f(SU5, 2)} − {f(SD5, 2)}) = "
        f"({f((1 + RF5) * S0_5, 2)} − {f(SD5, 2)})/{f(SU5 - SD5, 2)} = <b>{f(RHO5, 4)}</b>.",
        f"<b>Check.</b> ({f(RHO5, 3)} × {f(SU5, 0)} + {f(1 - RHO5, 3)} × {f(SD5, 0)})/"
        f"{f(1 + RF5, 2)} = {f((RHO5 * SU5 + (1 - RHO5) * SD5) / (1 + RF5), 2)}, today's "
        "price.",
        "<b>The traps.</b> Today's price must be moved one year forward "
        f"({f((1 + RF5) * S0_5, 2)}, not {f(S0_5, 2)}). The plant is not traded, so its values "
        "and its cost cannot stand in for S<sub>0</sub>, S<sub>u</sub> and S<sub>d</sub>.",
    ),
    "criteria": [
        f"ρ = {f(RHO5, 4)} from the three Fennmark prices (3 points; 1.5 for the formula with "
        "the right three prices and a slip in the arithmetic).",
        f"{f(RHO5_FELLE_CE, 2)} leaves out (1 + r_f) on today's price. "
        f"{f(1 - RHO5, 3)} is the probability of the low state.",
        f"{f(RHO5_FELLE_ANLEGG, 4)} uses the plant's cost and values: the three numbers in the "
        "formula must belong to the same traded asset.",
    ],
}
svar(5, "a", {"type": "tall", "tall": [
    tall(N5A, 100 * RHO5, "%"),
], "merknad": f"Fellene uten sikkerhetsekvivalent ({RHO5_FELLE_CE:.2f}), 1 − ρ ({1 - RHO5:.3f}) og "
              f"anleggets tall i stedet for aksjens ({RHO5_FELLE_ANLEGG:.4f}) faller utenfor."})

e5b = {
    "label": "b", "points": 3,
    "body": P("What is the NPV of building the plant today?"),
    "solution": P(
        "<b>Value at t = 1 of a plant built today.</b> The cash flow at t = 1 plus the "
        "perpetuity of the later ones: V<sub>1</sub> = C + C/r<sub>f</sub>.",
        f"High: {f(CH5, 0)} + {f(CH5, 0)}/{f(RF5, 2)} = {f(VH5, 0)}. Low: {f(CL5, 0)} + "
        f"{f(CL5, 0)}/{f(RF5, 2)} = {f(VL5, 0)}.",
        "<b>NPV today.</b> NPV<sub>0</sub> = −I + [ρ × V<sub>1,high</sub> + (1 − ρ) × "
        "V<sub>1,low</sub>]/(1 + r<sub>f</sub>).",
        f"NPV<sub>0</sub> = −{f(I5, 0)} + ({f(RHO5, 3)} × {f(VH5, 0)} + {f(1 - RHO5, 3)} × "
        f"{f(VL5, 0)})/{f(1 + RF5, 2)} = −{f(I5, 0)} + "
        f"{f(RHO5 * VH5 + (1 - RHO5) * VL5, 2)}/{f(1 + RF5, 2)} = −{f(I5, 0)} + "
        f"{f((RHO5 * VH5 + (1 - RHO5) * VL5) / (1 + RF5), 2)} = "
        f"<b>SEK {f(NPV5_NAA, 2)} million</b>.",
    ),
    "criteria": [
        f"Values at t = 1 including the cash flow at t = 1: {f(VH5, 0)} and {f(VL5, 0)} "
        "(1.5 points).",
        f"NPV today {f(NPV5_NAA, 2)}: the risk-neutral probabilities, one year of discounting "
        "at r_f and the cost subtracted (1.5 points).",
        f"{f(NPV5_FELLE_UTEN_CF1, 2)} leaves out the cash flow at t = 1. "
        f"{f(NPV5_FELLE_HALV, 2)} uses 50/50: the true probabilities are unknown and are not "
        "needed.",
    ],
}
svar(5, "b", {"type": "tall", "tall": [
    tall(N5B, NPV5_NAA, "SEK m"),
], "merknad": f"Fellene uten kontantstrømmen ved t = 1 ({NPV5_FELLE_UTEN_CF1:.2f}), 50/50 "
              f"({NPV5_FELLE_HALV:.2f}) og 1 − ρ ({NPV5_FELLE_OMVENDT:.2f}) faller utenfor."})

e5c = {
    "label": "c", "points": 4,
    "body": P("Suppose Holmsund waits. What is the NPV at t = 1 of building then, in each "
              "state? What is the right to build at t = 1 (the option to wait) worth today? "
              "Build today or wait? Briefly "
              "comment."),
    "solution": P(
        "<b>NPV at t = 1.</b> Built at t = 1, the first cash flow comes at t = 2: "
        "NPV<sub>1</sub> = −I + C/r<sub>f</sub>.",
        f"High: −{f(I5, 0)} + {f(CH5, 0)}/{f(RF5, 2)} = <b>{f(N1H5, 0)}</b>. Low: "
        f"−{f(I5, 0)} + {f(CL5, 0)}/{f(RF5, 2)} = <b>{f(N1L5, 0)}</b>.",
        "<b>The option.</b> Holmsund is not forced to build, so the low state counts as 0, "
        f"not as {f(N1L5, 0)}.",
        "Value today = [ρ × max(NPV<sub>1,high</sub>, 0) + (1 − ρ) × max(NPV<sub>1,low</sub>, "
        f"0)]/(1 + r<sub>f</sub>) = ({f(RHO5, 3)} × {f(N1H5, 0)} + {f(1 - RHO5, 3)} × 0)/"
        f"{f(1 + RF5, 2)} = {f(RHO5 * N1H5, 2)}/{f(1 + RF5, 2)} = "
        f"<b>SEK {f(VENT5, 4)} million</b>.",
        f"<b>Decision.</b> Wait: {f(VENT5, 2)} is more than {f(NPV5_NAA, 2)}. By waiting "
        "Holmsund gives up the cash flow at t = 1 and gains the right to stay out if the "
        f"rule is not adopted, where the plant would lose {f(-N1L5, 0)}. Here the protection "
        "is worth more than the lost year.",
    ),
    "criteria": [
        f"NPV at t = 1: {f(N1H5, 0)} in the high state and {f(N1L5, 0)} in the low state "
        "(1 point each). The cash flow starts one year after the plant is built.",
        f"The option to wait is worth {f(VENT5, 4)} today: the low state is replaced by 0 "
        "and the high state is weighted by ρ and discounted one year (1 point). "
        f"{f(VENT5_FELLE_NEG, 2)} keeps the negative NPV in the low state.",
        "Decision (1 point): wait, with the comparison to the NPV of building today and one "
        "reason (waiting avoids the loss in the low state; the cost is the cash flow of the "
        "first year).",
    ],
}
svar(5, "c", {"type": "blandet", "tall": [
    tall(N5C_H, N1H5, "SEK m"),
    tall(N5C_L, N1L5, "SEK m"),
    tall(N5C_W, VENT5, "SEK m"),
], "tallPoeng": 3, "tekstLedd": "Build today or wait? Briefly comment.",
    "merknad": f"Fellene lav tilstand ikke satt til 0 ({VENT5_FELLE_NEG:.2f}), udiskontert "
               f"({VENT5_FELLE_UDISK:.1f}) og merverdien over NPV i dag ({VENT5_FELLE_TILLEGG:.2f}) "
               "faller utenfor."})

e5d = {
    "label": "d", "points": 3,
    "body": P("Which portfolio of Fennmark shares and risk-free borrowing or lending gives "
              "the same payoff at t = 1 as the option to wait? State the number of shares and "
              "the amount borrowed or lent today and compare the cost with (c)."),
    "solution": P(
        f"<b>Payoffs to match.</b> C<sub>u</sub> = {f(CU5, 0)} in the high state and "
        f"C<sub>d</sub> = {f(CD5, 0)} in the low state (SEK million).",
        "<b>Formula sheet.</b> Δ = (C<sub>u</sub> − C<sub>d</sub>)/(S<sub>u</sub> − "
        f"S<sub>d</sub>) = ({f(CU5, 0)} − {f(CD5, 0)})/({f(SU5, 2)} − {f(SD5, 2)}) = "
        f"<b>{f(DELTA5, 0)} million shares</b> (bought).",
        "<b>Risk-free position.</b> B = (C<sub>d</sub> − S<sub>d</sub> × Δ)/(1 + "
        f"r<sub>f</sub>) = ({f(CD5, 0)} − {f(SD5, 2)} × {f(DELTA5, 0)})/{f(1 + RF5, 2)} = "
        f"−{f(SD5 * DELTA5, 0)}/{f(1 + RF5, 2)} = <b>{f(B5, 4)}</b>: borrow SEK "
        f"{f(-B5, 2)} million.",
        f"<b>Cost.</b> Δ × S<sub>0</sub> + B = {f(DELTA5, 0)} × {f(S0_5, 2)} − {f(-B5, 4)} = "
        f"{f(DELTA5 * S0_5, 0)} − {f(-B5, 4)} = {f(DELTA5 * S0_5 + B5, 4)}, the same as in "
        "(c).",
        f"<b>Check.</b> High: {f(DELTA5, 0)} × {f(SU5, 0)} − {f(SD5 * DELTA5, 0)} = "
        f"{f(DELTA5 * SU5 - SD5 * DELTA5, 0)}. Low: {f(DELTA5, 0)} × {f(SD5, 0)} − "
        f"{f(SD5 * DELTA5, 0)} = {f(DELTA5 * SD5 - SD5 * DELTA5, 0)}.",
    ),
    "criteria": [
        f"Δ = {f(DELTA5, 0)} million Fennmark shares bought, from the option's payoffs "
        f"{f(CU5, 0)} and {f(CD5, 0)} over the difference in the share price (1.5 points).",
        f"Borrowing of {f(-B5, 2)} today, so that the loan repays {f(SD5 * DELTA5, 0)} at "
        f"t = 1 (1.5 points, of which 0.5 for seeing that the portfolio costs {f(VENT5, 2)}, "
        "the value of the option in (c)).",
        f"Δ = {f(DELTA5_FELLE_ANLEGG, 4)} divides by the plant's values instead of the share "
        "prices: the hedge is built with the traded share.",
    ],
}
svar(5, "d", {"type": "tall", "tall": [
    tall(N5D_D, DELTA5, "m shares", alt=[DELTA5 * 1e6]),
    tall(N5D_B, B5, "SEK m"),
], "merknad": f"Fellene Δ med anleggets verdier ({DELTA5_FELLE_ANLEGG:.4f}), lånet uten diskontering "
              f"({B5_FELLE_UDISK:.0f}) og utlån i stedet for lån (+{-B5:.2f}) faller utenfor. "
              "alt godtar antallet skrevet ut."})

e5e = {
    "label": "e", "points": 4,
    "body": P("Let I be the cost of the plant (the same today and at t = 1), all else "
              "unchanged. For which I is Holmsund indifferent between building today and "
              "waiting?"),
    "solution": P(
        "<b>Building today.</b> NPV<sub>0</sub> = −I + "
        f"{f((RHO5 * VH5 + (1 - RHO5) * VL5) / (1 + RF5), 2)} (the present value from (b)).",
        "<b>Waiting.</b> Suppose Holmsund still builds only in the high state: value = ρ × "
        f"({f(CH5, 0)}/{f(RF5, 2)} − I)/(1 + r<sub>f</sub>) = {f(RHO5, 3)} × "
        f"({f(CH5 / RF5, 0)} − I)/{f(1 + RF5, 2)}.",
        f"<b>Indifference.</b> −I + {f(naa(RHO5, i=0.0), 2)} = {f(RHO5 / (1 + RF5), 6)} × "
        f"({f(CH5 / RF5, 0)} − I).",
        f"{f(naa(RHO5, i=0.0), 2)} − {f(RHO5 / (1 + RF5) * CH5 / RF5, 4)} = "
        f"(1 − {f(RHO5 / (1 + RF5), 6)}) × I, so I = "
        f"{f(naa(RHO5, i=0.0) - RHO5 / (1 + RF5) * CH5 / RF5, 4)}/"
        f"{f(1 - RHO5 / (1 + RF5), 6)} = <b>SEK {f(ISTAR5, 2)} million</b>.",
        f"<b>Check of the assumption.</b> {f(ISTAR5, 2)} is above {f(CL5 / RF5, 0)}, the value "
        "at t = 1 of the plant in the low state, so Holmsund would indeed stay out in the "
        f"low state. At this cost both choices are worth {f(naa(RHO5, i=ISTAR5), 2)}. Below "
        "it Holmsund builds today; above it Holmsund waits.",
    ),
    "criteria": [
        "The indifference equation: the NPV of building today equals the value of waiting, "
        "with the low state at 0 (2 points).",
        f"I = {f(ISTAR5, 2)} (2 points).",
        f"The check that the low state is still rejected at this cost (I above "
        f"{f(CL5 / RF5, 0)}) is good practice and carries no points of its own.",
        f"{f(ISTAR5_FELLE_NULL, 2)} sets the NPV of building today to zero: that is a "
        "break-even cost, not indifference between the two choices.",
    ],
}
svar(5, "e", {"type": "tall", "tall": [
    tall(N5E, ISTAR5, "SEK m"),
], "merknad": f"Fellene NPV i dag = 0 ({ISTAR5_FELLE_NULL:.2f}) og uten kontantstrømmen ved t = 1 "
              f"({ISTAR5_FELLE_UTEN_CF1:.2f}) faller utenfor."})

e5f = {
    "label": "f", "points": 3,
    "body": P("Suppose Holmsund could build at any time up to t = 1 (an American instead of "
              "a European option), with the government's decision still at t = 1. Is the "
              "right to build worth more, less or the same? Explain briefly."),
    "solution": P(
        "<b>At least as much, never less.</b> An American option gives everything the "
        "European one gives (Holmsund can still wait until t = 1) plus the choice to "
        "exercise earlier. An extra choice cannot have a negative value, so the price goes "
        "up or stays the same.",
        "<b>When early exercise is worth something.</b> A plant that is built starts to pay "
        "cash flows, which the holder of the option does not get, like the dividend on a "
        "share. Building early wins when the cash flow lost by waiting is large compared "
        "with the loss that waiting avoids in the low state.",
        f"<b>Here</b> the extra right adds nothing: building at once is worth {f(NPV5_NAA, 2)} "
        f"against {f(VENT5, 2)} for waiting, because nothing is learned before t = 1 and the "
        "loss in the low state is large. Holmsund would never build early, so the American "
        "right is worth exactly the same as the European one.",
        "<b>Kurbatov's version of the question:</b> «what if the option was American? Do you "
        "expect the price would go up and down?» (recording 18, 58:09). Only the direction "
        "is asked for.",
    ),
    "criteria": [
        "Direction: never less. In general more or the same (1 point).",
        "Reason: the American option contains the European one plus the right to exercise "
        "early (1 point).",
        "A link to the case: early building is attractive only if the cash flow lost by "
        "waiting outweighs the protection against the low state; here it does not, so the "
        "two rights are worth the same (1 point).",
        "No calculation is required.",
    ],
}
svar(5, "f", {"type": "tekst"})

e5 = {
    "n": 5, "title": "Real Options", "points": 20,
    "topic": "Real options, risk-neutral valuation", "chapters": [22, 25],
    "merke": "Som H2024 E6, uten oppgitte sannsynligheter (opptak 14, 1:07:34) og med et ledd "
             "på formelarkets nye linje · realopsjon 85 %",
    "body": e5_body, "parts": [e5a, e5b, e5c, e5d, e5e, e5f],
}

# ---------------------------------------------------------------- E6
e6_body = P(
    "Kronberg Labor AG, the largest chain of medical laboratories in Switzerland, has "
    "announced a share offer for Brunnen Diagnostik AG, the second largest: if the deal is "
    f"completed, Brunnen's shareholders receive {ER6_K} Kronberg shares for every {ER6_B} "
    "Brunnen shares. The news came as a surprise. The competition authority will approve or "
    "block the deal in exactly six months (T = 0.5 years). If the deal is blocked, both share "
    "prices return to their levels before the announcement.",
) + tabell(["", "Kronberg", "Brunnen"], [
    ["Share price before the announcement (CHF)", f(PK0, 2), f(PB0, 2)],
    ["Share price today (CHF)", f(PK1, 2), f(PB1, 2)],
    ["Shares outstanding (million)", f(NK6, 0), f(NB6, 0)],
]) + P(
    f"The risk-free rate is {pc(RF6, 0)} a year (annual compounding). Neither firm pays a "
    "dividend before T and short selling is allowed.",
)

e6a = {
    "label": "a", "points": 3,
    "body": P("What is the offer worth per Brunnen share at today's prices? How many CHF higher "
              "is that than Brunnen's share price today?"),
    "solution": P(
        f"<b>Exchange ratio.</b> {ER6_K}/{ER6_B} = {f(ER6, 1)} Kronberg share per Brunnen "
        "share.",
        f"<b>Offer value.</b> {f(ER6, 1)} × {f(PK1, 2)} = <b>CHF {f(TILBUD6, 2)}</b>.",
        f"<b>Gap.</b> {f(TILBUD6, 2)} − {f(PB1, 2)} = <b>CHF {f(GAP6, 2)}</b>. Brunnen trades "
        "below the offer because the deal may be blocked and the payment comes in six "
        "months.",
    ),
    "criteria": [
        f"Offer value {f(TILBUD6, 2)} at Kronberg's price today (1.5 points). "
        f"{f(TILBUD6_FELLE_GAMMEL, 2)} uses Kronberg's price before the announcement.",
        f"Gap to Brunnen's price today {f(GAP6, 2)} (1.5 points).",
    ],
}
svar(6, "a", {"type": "tall", "tall": [
    tall(N6A_V, TILBUD6, "CHF"),
    tall(N6A_G, GAP6, "CHF"),
]})

e6b = {
    "label": "b", "points": 6,
    "body": P(f"You buy {ER6_B} Brunnen shares with your own money, short-sell the Kronberg "
              "shares they would be exchanged for and deposit the short-sale proceeds at the "
              "risk-free rate. What is the position worth in six months if the deal is "
              "completed and if it is blocked? What probability of completion do today's "
              "prices imply?"),
    "solution": P(
        f"<b>Today.</b> Buy {ER6_B} Brunnen shares: {ER6_B} × {f(PB1, 2)} = {f(UT6, 0)} of "
        f"your own money. Short-sell {ER6_K} Kronberg shares: {ER6_K} × {f(PK1, 2)} = "
        f"{f(KORT6, 0)}, deposited.",
        f"<b>Six months of interest.</b> (1 + r<sub>f</sub>)<sup>T</sup> = "
        f"{f(1 + RF6, 2)}<sup>0.5</sup> = {f(G6, 6)}. The deposit grows to {f(KORT6, 0)} × "
        f"{f(G6, 6)} = {f(VS6, 4)}.",
        f"<b>Completed.</b> The {ER6_B} Brunnen shares become {ER6_K} Kronberg shares, which "
        f"close the short position. Left: the deposit, <b>CHF {f(VS6, 4)}</b>.",
        f"<b>Blocked.</b> Prices go back: sell {ER6_B} Brunnen shares at {f(PB0, 2)} and buy "
        f"back {ER6_K} Kronberg shares at {f(PK0, 2)}. Value = {f(VS6, 4)} + {f(ER6_B * PB0, 0)} "
        f"− {f(ER6_K * PK0, 0)} = <b>CHF {f(VF6, 4)}</b>.",
        f"<b>Certainty equivalent.</b> The {f(UT6, 0)} paid today must be compared at T: "
        f"{f(UT6, 0)} × {f(G6, 6)} = {f(CE6, 4)}, not {f(UT6, 0)}.",
        "<b>Probability.</b> p × V<sub>completed</sub> + (1 − p) × V<sub>blocked</sub> = "
        f"outlay × (1 + r<sub>f</sub>)<sup>T</sup>: p × {f(VS6, 4)} + (1 − p) × {f(VF6, 4)} = "
        f"{f(CE6, 4)}.",
        f"p = ({f(CE6, 4)} − {f(VF6, 4)})/({f(VS6, 4)} − {f(VF6, 4)}) = "
        f"{f(CE6 - VF6, 4)}/{f(VS6 - VF6, 0)} = <b>{f(PROB6, 4)}</b>, about "
        f"{pc(PROB6, 1)}.",
    ),
    "criteria": [
        f"Value if completed {f(VS6, 4)} (2 points): {ER6_B} Brunnen shares bought for "
        f"{f(UT6, 0)}, {ER6_K} Kronberg shares sold short for {f(KORT6, 0)}; the shares cancel "
        "and the deposit with six months of interest is left.",
        f"Value if blocked {f(VF6, 4)} (2 points): the same deposit, with both prices back at "
        "the old levels.",
        f"The outlay moved to T ({f(UT6, 0)} × 1.04^0.5 = {f(CE6, 4)}) and p = "
        f"{pc(PROB6, 2)} (2 points). Plugging in {f(UT6, 0)} gives {pc(PROB6_FELLE_100, 2)}: "
        "«very important to not just plug» the outlay (Kurbatov's H2025 key).",
        f"A full year of interest gives {pc(PROB6_FELLE_AAR, 2)} and no interest "
        f"{pc(PROB6_FELLE_UTEN, 2)}. Simple interest for half a year (1.02) is accepted. Other "
        "correct long-short positions that give the same probability earn full points.",
    ],
}
svar(6, "b", {"type": "tall", "tall": [
    tall(N6B_S, VS6, "CHF"),
    tall(N6B_F, VF6, "CHF"),
    tall(N6B_P, 100 * PROB6, "%", tol=0.002, abs=0.25),
], "merknad": f"tol 0,2 % på p: «plug {UT6:.0f}» ({100 * PROB6_FELLE_100:.2f} %), helt år "
              f"({100 * PROB6_FELLE_AAR:.2f} %) og ingen rente ({100 * PROB6_FELLE_UTEN:.2f} %) avvises. "
              "Enkel rente (1 + 0,04 × 0,5) skiller seg med under 0,01 prosentpoeng og godtas. "
              "Verdiene har standard 1 %: uten rente og helt år avvises."})

e6c = {
    "label": "c", "points": 3,
    "body": P(f"Now pay for the {ER6_B} Brunnen shares with the short-sale proceeds and "
              "deposit only the rest. How much do you deposit? What is the position "
              "worth in six months in each case? Check that the probability is the same."),
    "solution": P(
        f"<b>Today.</b> Short sale {f(KORT6, 0)} − purchase {f(UT6, 0)} = "
        f"<b>CHF {f(REST6, 0)}</b> deposited. You pay nothing out of your own pocket.",
        f"<b>Completed.</b> The shares cancel; left: {f(REST6, 0)} × {f(G6, 6)} = "
        f"<b>CHF {f(WS6, 4)}</b>.",
        f"<b>Blocked.</b> {f(WS6, 4)} + {f(ER6_B * PB0, 0)} − {f(ER6_K * PK0, 0)} = "
        f"<b>CHF {f(WF6, 4)}</b>.",
        "<b>Probability.</b> The position costs nothing today, so its certainty equivalent "
        f"is 0: p × {f(WS6, 4)} + (1 − p) × ({f(WF6, 4)}) = 0.",
        f"p = {f(-WF6, 4)}/({f(WS6, 4)} + {f(-WF6, 4)}) = {f(-WF6, 4)}/{f(WS6 - WF6, 0)} = "
        f"{f(PROB6_SELV, 4)}, the same as in (b). This is the variant from the lecture "
        "(recording 16, 1:14:18).",
    ),
    "criteria": [
        f"Deposit today {f(REST6, 0)}, with no money of your own (1 point).",
        f"Value if completed {f(WS6, 4)} (1 point) and if blocked {f(WF6, 4)} (1 point).",
        f"The check gives {pc(PROB6, 2)} again, because a position that costs nothing today "
        "has a certainty equivalent of zero. It confirms the numbers and carries no points of "
        "its own.",
    ],
}
svar(6, "c", {"type": "tall", "tall": [
    tall(N6C_C, REST6, "CHF"),
    tall(N6C_S, WS6, "CHF"),
    tall(N6C_F, WF6, "CHF", tol=0.003),
], "merknad": f"tol 0,3 % på verdien ved blokkering: uten rente ({WF6_FELLE_UTEN:.2f}) og helt år "
              f"({WF6_FELLE_AAR:.2f}) avvises, enkel rente godtas."})

e6d = {
    "label": "d", "points": 5,
    "body": P("By how much has the market value of each firm changed since before the "
              "announcement? Does the market expect the deal to create value and who gets "
              "most of it? Give one reason for the deal, other than synergies, that "
              "fits these price reactions (2–3 sentences)."),
    "solution": P(
        f"<b>Kronberg.</b> ({f(PK1, 2)} − {f(PK0, 2)}) × {f(NK6, 0)} million = "
        f"<b>{sg(DK6, 0)}</b> (CHF million).",
        f"<b>Brunnen.</b> ({f(PB1, 2)} − {f(PB0, 2)}) × {f(NB6, 0)} million = "
        f"<b>{sg(DB6, 0)}</b> (CHF million).",
        f"<b>Value creation.</b> Both values rose, {f(DK6 + DB6, 0)} in total, so the market "
        "expects the deal to create value. Brunnen's shareholders get more than half of it "
        f"({f(DB6, 0)} of {f(DK6 + DB6, 0)}), although Brunnen was worth only "
        f"{f(MB0, 0)} against Kronberg's {f(MK0, 0)}: the offer is {pc(PREMIE6, 1)} above "
        f"the old price of {f(PB0, 2)}, because the target's shareholders must be paid to "
        "accept.",
        "<b>A reason other than synergies.</b> Market power: the largest laboratory chain "
        "buys the second largest, so hospitals and insurers have fewer suppliers to choose "
        "between and the merged firm can charge more. That raises the profit of both firms' "
        "owners without any saving in costs, which fits a higher price for both shares. It "
        "also explains why the competition authority may block the deal.",
        "<b>Also accepted</b> (as in Kurbatov's H2024 key): better management of Brunnen "
        "(the market for corporate control replaces an inefficient management), access to "
        "larger markets, supply chain reasons. <b>Does not fit:</b> empire building, since "
        "Kronberg's own price rose. Tax losses are not a motive: they are erased on a change "
        "of owner (recording 17, 1:14:01).",
    ),
    "criteria": [
        f"Change in market value: Kronberg {sg(DK6, 0)} and Brunnen {sg(DB6, 0)} (1 point "
        "each).",
        "The market expects value creation (both values rose) and Brunnen's "
        f"shareholders get most of it ({f(DB6, 0)} of {f(DK6 + DB6, 0)}, through the premium) "
        "(1 point).",
        "One reason other than synergies with its mechanism, for example market power or "
        "better management of the target (1 point). «Value creation» or a label alone earns "
        "half.",
        "Why the reason fits the price reactions: both prices rise, the target's more "
        "(1 point). A reason that needs a fall in Kronberg's price, such as empire building, "
        "does not earn this point.",
    ],
}
svar(6, "d", {"type": "blandet", "tall": [
    tall(N6D_K, DK6, "CHF m", alt=[DK6 * 1e6]),
    tall(N6D_B, DB6, "CHF m", alt=[DB6 * 1e6]),
], "tallPoeng": 2,
    "tekstLedd": "Does the market expect value creation and who gets most of it? One reason "
                 "other than synergies that fits (2–3 sentences)."})

e6e = {
    "label": "e", "points": 3,
    "body": P("The authority now says its review will take one year longer: the "
              "outcome comes in 18 months. How would you change the calculation in (b)? Would "
              "you expect Brunnen's share price to be higher or lower after this news? "
              "Explain briefly."),
    "solution": P(
        "<b>The calculation.</b> Set T = 1.5: both the deposit and the outlay are moved "
        f"forward with {f(1 + RF6, 2)}<sup>1.5</sup> = {f(G6_SEN, 4)} instead of "
        f"{f(1 + RF6, 2)}<sup>0.5</sup>. Everything else in (b) is unchanged.",
        "<b>Brunnen's price.</b> Lower. A longer review gives more time for the deal to fail "
        "and is itself a sign of doubt, so the probability of completion falls and the price "
        f"moves towards the stand-alone {f(PB0, 2)}.",
        "<b>What the wait alone does.</b> With unchanged prices and T = 1.5 the implied "
        f"probability is {pc(PROB6_SEN, 2)} instead of {pc(PROB6, 2)}: the same prices now "
        "say the deal is less likely. Time value alone does not widen the gap in a share "
        "offer, because the short-sale proceeds earn interest for the extra year too.",
    ),
    "criteria": [
        "T = 1.5 in the interest factor for both the deposit and the certainty equivalent of "
        "the outlay (1 point).",
        "Lower price, because more time and more doubt mean a lower probability of "
        "completion, which pulls the price towards the level before the announcement "
        "(1 point).",
        "What the wait does in the calculation: with unchanged prices the implied "
        "probability is lower, or the interest on the short-sale proceeds offsets the "
        "longer wait so time value alone does not move the price (1 point).",
        "No number is required.",
    ],
}
svar(6, "e", {"type": "tekst"})

e6 = {
    "n": 6, "title": "M&A", "points": 20, "topic": "Mergers and acquisitions",
    "chapters": [26],
    "merke": "Som H2025 E6 og eksemplet i forelesning 16, med seks måneder og varianten Kurbatov "
             "viste i 2026 (1:14:18) · M&A med regning 65 %",
    "body": e6_body, "parts": [e6a, e6b, e6c, e6d, e6e],
}

SETT = {
    "id": SID,
    "kind": "mock",
    "fane": "pred",
    "nr": 6,
    "label": "Prediksjon 6",
    "minutes": 180,
    "points": 100,
    "format": "6 oppgaver · 100 poeng · ingen flervalg",
    "note": ("Toppvalget etter en ny gjennomgang av forelesningene 2. desember: de seks temaene "
             "som hver for seg er mest sannsynlige, med ny historie og nye tall. Ta den på tid "
             "med penn og papir."),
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
    (K3 + "a", N3A_E, E3_FELLE_HELE),
    (K3 + "a", N3A_E, V3),
    (K3 + "a", N3A_P, E3_FELLE_HELE / N3),
    (K3 + "a", N3A_P, V3 / N3),
    (K3 + "a", "r<sub>U</sub>", 100 * RE3),
    (K3 + "a", "r<sub>U</sub>", 100 * RU3_FELLE_BYTTET),
    (K3 + "a", "r<sub>U</sub>", 100 * RU3_FELLE_DE),
    (K3 + "b", N3B_P, P3B_FELLE),
    (K3 + "b", N3B_N, NY3 / P3B_FELLE),
    (K3 + "b", N3B_N, NREP3T),
    (K3 + "c", N3C_RE, 100 * RE3NY_FELLE_DV),
    (K3 + "c", N3C_RE, 100 * RE3NY_FELLE_GAMMEL_E),
    (K3 + "c", N3C_RE, 100 * RE3NY_FELLE_BARE_NY),
    (K3 + "c", N3C_RE, 100 * RE3),
    (K3 + "c", N3C_DIV, DIV3NY_FELLE_N),
    (K3 + "c", N3C_DIV, DIV3NY_FELLE_RENTE),
    (K3 + "c", N3C_DIV, DIV3FOR),
    (K3 + "e", N3E_P0, P3),
    (K3 + "e", N3E_P0, P3T_FELLE_ETTAAR),
    (K3 + "e", N3E_P0, VL3 / N3),
    (K3 + "e", N3E_TS, PVTS3_FELLE_ALT),
    (K3 + "e", N3E_TS, PVTS3_FELLE_ETTAAR),
    (K3 + "e", N3E_P1, P3T),
    (K3 + "e", N3E_P1, P3T1_FELLE_UTEN_GAMMEL),
    (K3 + "e", N3E_P1, (E3T + PVTS3_FELLE_ALT) / N3),
    (K3 + "e", N3E_N, NREP3T_FELLE_GAMMEL),          # tilbakekjøp delt på gammel kurs
    (K3 + "e", N3E_N, NREP3T_FELLE_MM),
    (K3 + "e", N3E_N, NY3 / P3T1_FELLE_UTEN_GAMMEL),
    # E4
    (K4_ + "a", N4A_FCF, FCF1_FELLE_NIVAA),
    (K4_ + "a", N4A_FCF, FCF1_FELLE_UTEN_NWC),
    (K4_ + "a", N4A_FCF, FCF1_FELLE_UTEN_AVSKR),
    (K4_ + "a", N4A_FCF, FCF1_FELLE_SKATT_ALT),
    (K4_ + "a", N4A_FCF, FCF1_FELLE_UTEN_CAPEX),
    (K4_ + "a", N4A_UT, CAP4),
    (K4_ + "a", N4A_UT, CAP4 + NWC1),
    (K4_ + "b", N4B_G, 100 * RU_G_FELLE_DE),
    (K4_ + "b", N4B_G, 100 * RU_G_FELLE_INGEN),
    (K4_ + "b", N4B_K, 100 * RU_K_FELLE_BD0),
    (K4_ + "b", N4B_K, 100 * RU_K_FELLE_DE),
    (K4_ + "b", N4B_K, 100 * (RF4 + BE_K * MRP4)),
    (K4_ + "b", N4B_P, 100 * RU4_FELLE_BD0),
    (K4_ + "b", N4B_P, 100 * RU4_FELLE_DE),
    (K4_ + "b", N4B_P, 100 * RU4_FELLE_HAGLAND),
    (K4_ + "b", N4B_P, 100 * RU4_FELLE_HAGLAND_U),
    (K4_ + "c", N4C_RE, 100 * RE4_FELLE_DV),
    (K4_ + "c", N4C_RE, 100 * RU4),
    (K4_ + "c", N4C_RW, 100 * RW4_FELLE_DE),          # D/E brukt som D/V
    (K4_ + "c", N4C_RW, 100 * RW4_FELLE_TAU),         # τ mot 1 − τ
    (K4_ + "c", N4C_RW, 100 * RW4_FELLE_PRE),
    (K4_ + "c", N4C_RW, 100 * RW4_FELLE_REDV),
    (K4_ + "c", N4C_RW, 100 * RU4),
    (K4_ + "d", N4D, NPV4_FELLE_PV),                  # verdien, ikke NPV
    (K4_ + "d", N4D, NPV4_FELLE_FIRMA),               # firmaets verdi
    (K4_ + "d", N4D, H_E + H_D),
    (K4_ + "d", N4D, NPV4_FELLE_RU),
    (K4_ + "d", N4D, NPV4_FELLE_DE),
    (K4_ + "d", N4D, NPV4_FELLE_TAU),
    (K4_ + "d", N4D, NPV4_FELLE_CAP),
    (K4_ + "e", N4E[0], D40_FELLE_DE),
    (K4_ + "e", N4E[0], D40_FELLE_NPV),
    (K4_ + "e", N4E[0], D40_FELLE_UTLEGG),
    (K4_ + "e", N4E[1], DE4 * VL4[1]),
    (K4_ + "e", N4E[1], D4[0]),
    (K4_ + "e", N4E[2], DE4 * VL4[2]),
    (K4_ + "f", N4F_VU, VU4_FELLE_RW),
    (K4_ + "f", N4F_VU, VU4 - UTLEGG4),
    (K4_ + "f", N4F_TS, PVTS4_FELLE_RD),
    (K4_ + "f", N4F_TS, PVTS4_FELLE_RW),
    (K4_ + "f", N4F_TS, PVTS4_FELLE_TAUD),
    (K4_ + "f", N4F_TS, sum(TS4)),
    # E5
    (K5 + "a", N5A, 100 * RHO5_FELLE_CE),
    (K5 + "a", N5A, 100 * (1 - RHO5)),                # ρ mot 1 − ρ
    (K5 + "a", N5A, 100 * RHO5_FELLE_ANLEGG),         # S0, Su og Sd fra ulike eiendeler
    (K5 + "a", N5A, 100 * RHO5_FELLE_BLANDET),
    (K5 + "a", N5A, 100 * RHO5_FELLE_KS),
    (K5 + "a", N5A, 50.0),
    (K5 + "b", N5B, NPV5_FELLE_UTEN_CF1),
    (K5 + "b", N5B, NPV5_FELLE_CF0),
    (K5 + "b", N5B, NPV5_FELLE_HALV),
    (K5 + "b", N5B, NPV5_FELLE_OMVENDT),
    (K5 + "b", N5B, NPV5_FELLE_ANLEGGRHO),
    (K5 + "b", N5B, NPV5_NAA + I5),
    (K5 + "c", N5C_H, N1H5_FELLE),
    (K5 + "c", N5C_L, N1L5_FELLE),
    (K5 + "c", N5C_L, 0.0),
    (K5 + "c", N5C_W, VENT5_FELLE_UDISK),
    (K5 + "c", N5C_W, VENT5_FELLE_NEG),
    (K5 + "c", N5C_W, VENT5_FELLE_HALV),
    (K5 + "c", N5C_W, VENT5_FELLE_OMVENDT),
    (K5 + "c", N5C_W, VENT5_FELLE_TILLEGG),
    (K5 + "c", N5C_W, vente(RHO5_FELLE_ANLEGG)),
    (K5 + "d", N5D_D, DELTA5_FELLE_ANLEGG),
    (K5 + "d", N5D_D, DELTA5_FELLE_NEG),
    (K5 + "d", N5D_B, B5_FELLE_UDISK),
    (K5 + "d", N5D_B, B5_FELLE_S0),
    (K5 + "d", N5D_B, -B5),
    (K5 + "e", N5E, ISTAR5_FELLE_UTEN_CF1),
    (K5 + "e", N5E, ISTAR5_FELLE_NULL),
    (K5 + "e", N5E, ISTAR5_FELLE_HALV),
    (K5 + "e", N5E, CL5 / RF5),
    # E6
    (K6 + "a", N6A_V, TILBUD6_FELLE_GAMMEL),
    (K6 + "a", N6A_V, PK1 / ER6),
    (K6 + "a", N6A_G, TILBUD6 - PB0),
    (K6 + "b", N6B_S, VS6_FELLE_UTEN),
    (K6 + "b", N6B_S, VS6_FELLE_AAR),
    (K6 + "b", N6B_F, VF6_FELLE_UTEN),
    (K6 + "b", N6B_F, VF6_FELLE_AAR),
    (K6 + "b", N6B_F, VF6_FELLE_IDAG),
    (K6 + "b", N6B_P, 100 * PROB6_FELLE_100),         # utlegget i stedet for sikkerhetsekvivalenten
    (K6 + "b", N6B_P, 100 * PROB6_FELLE_AAR),
    (K6 + "b", N6B_P, 100 * PROB6_FELLE_UTEN),
    (K6 + "b", N6B_P, 100 * PROB6_FELLE_HALV),
    (K6 + "b", N6B_P, 100 * (1 - PROB6)),
    (K6 + "c", N6C_C, KORT6),
    (K6 + "c", N6C_S, WS6_FELLE_UTEN),
    (K6 + "c", N6C_S, WS6_FELLE_AAR),
    (K6 + "c", N6C_F, WF6_FELLE_UTEN),
    (K6 + "c", N6C_F, WF6_FELLE_AAR),
    (K6 + "c", N6C_F, -WF6),
    (K6 + "d", N6D_K, PK1 - PK0),
    (K6 + "d", N6D_B, PB1 - PB0),
    (K6 + "d", N6D_B, (PB1 - PB0) * NK6),
]
RIKTIGE = [  # (nøkkel, felt, riktig svar med avrundede mellomtall)
    (K3 + "e", N3E_N, NY3 / round(P3T1, 2)),
    (K3 + "e", N3E_N, round(NREP3T, 2)),
    (K3 + "c", N3C_DIV, round(DIV3NY, 2)),
    (K4_ + "b", N4B_G, 100 * (RF4 + round(BU_G, 4) * MRP4)),
    (K4_ + "b", N4B_G, 100 * (RF4 + (1 - round(WD_G, 4)) * BE_G * MRP4)),
    (K4_ + "b", N4B_K, 100 * (RF4 + ((1 - round(WD_K, 4)) * BE_K + round(WD_K, 4) * BD_K) * MRP4)),
    (K4_ + "c", N4C_RW, 100 * round(RW4, 4)),
    (K4_ + "d", N4D, pv3(round(RW4, 4)) - UTLEGG4),
    (K4_ + "d", N4D, round(pv3(round(RW4, 4)), 2) - UTLEGG4),
    (K4_ + "e", N4E[0], DV4 * round(VL4[0], 2)),
    (K4_ + "e", N4E[1], DV4 * round(pv3(round(RW4, 4)) * 0 + VL4[1], 2)),
    (K4_ + "e", N4E[2], DV4 * round(VL4[2], 2)),
    (K4_ + "f", N4F_VU, round(VU4, 2)),
    (K4_ + "f", N4F_VU, sum(round(FCF4[t] / (1 + RU4) ** (t + 1), 2) for t in range(3))),
    (K4_ + "f", N4F_TS, sum(round(TAU4 * RD4 * round(D4[t], 2), 4) / (1 + RU4) ** (t + 1) for t in range(3))),
    (K4_ + "f", N4F_TS, sum(round(TS4[t], 2) / (1 + RU4) ** (t + 1) for t in range(3))),
    (K4_ + "f", N4F_TS, round(PVTS4, 2)),
    (K5 + "a", N5A, 100 * RHO5_RUND),
    (K5 + "b", N5B, naa(RHO5_RUND)),
    (K5 + "c", N5C_W, vente(RHO5_RUND)),
    (K5 + "c", N5C_W, round(VENT5, 2)),
    (K5 + "d", N5D_B, round(B5, 2)),
    (K5 + "e", N5E, likegyldig(RHO5_RUND)),
    (K5 + "e", N5E, round(ISTAR5, 2)),
    (K5 + "e", N5E, (698.2 - 0.3857 * 960) / (1 - 0.3857)),
    (K6 + "b", N6B_S, KORT6 * round(G6, 4)),
    (K6 + "b", N6B_S, KORT6 * (1 + RF6 * T6)),        # enkel rente godtas
    (K6 + "b", N6B_F, KORT6 * round(G6, 4) - 60),
    (K6 + "b", N6B_P, 100 * (UT6 * round(G6, 4) - (KORT6 * round(G6, 4) - 60)) / 60),
    (K6 + "b", N6B_P, 100 * (round(CE6, 2) - round(VF6, 2)) / 60),
    (K6 + "b", N6B_P, 100 * round(PROB6, 4)),
    (K6 + "b", N6B_P, 100 * round(PROB6, 3)),
    (K6 + "b", N6B_P, 100 * PROB6_ENKEL),
    (K6 + "c", N6C_S, REST6 * round(G6, 4)),
    (K6 + "c", N6C_S, REST6 * (1 + RF6 * T6)),
    (K6 + "c", N6C_F, REST6 * round(G6, 4) - 60),
    (K6 + "c", N6C_F, round(WF6, 2)),
    (K6 + "c", N6C_F, REST6 * (1 + RF6 * T6) - 60),
]
for k, navn, v in FELLER:
    if godtas(k, navn, v):
        feil.append(f"{k} {navn}: fellen {v:.4f} godtas")
for k, navn, v in RIKTIGE:
    if not godtas(k, navn, v):
        feil.append(f"{k} {navn}: riktig svar {v:.4f} avvises")
# hovedfellene skal ligge godt utenfor
assert abs(NREP3T_FELLE_GAMMEL - NREP3T) / NREP3T > 0.04
assert abs(RW4_FELLE_DE - RW4) / RW4 > 0.1 and abs(RW4_FELLE_TAU - RW4) / RW4 > 0.05
assert abs(NPV4_FELLE_PV - NPV4) > 200
assert abs(RHO5_FELLE_ANLEGG - RHO5) / RHO5 > 0.2
assert abs(PROB6_FELLE_100 - PROB6) > 0.05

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
        if re.search(r"\b(gain|loss|saving|benefit|fall|rise|premium|discount)\b",
                     re.sub(r"\((negative [^)]*)\)", "", t["navn"]), re.I):
            feil.append(f"{k}: feltnavnet «{t['navn']}» røper retningen")

# ingen to felt i samme oppgave med samme verdi (et senere felt skal ikke være gratis)
# Unntak: kursen rett etter kunngjøringen er uendret i perfekt marked; det er MM-poenget i E3 b.
SAMME_LOV = {(N3A_P, N3B_P)}
for e in SETT["exercises"]:
    sett_verdier = []
    for p in e.get("parts", []):
        for t in SVAR[f"{SID}:{e['n']}:{p['label']}"].get("tall", []):
            sett_verdier.append((p["label"], t["navn"], t["verdi"]))
    for i, (l1, n1, v1) in enumerate(sett_verdier):
        for l2, n2, v2 in sett_verdier[i + 1:]:
            if abs(v1 - v2) <= 1e-6 * max(1, abs(v1)) and (n1, n2) not in SAMME_LOV:
                feil.append(f"E{e['n']}: {l1} {n1} og {l2} {n2} har samme verdi {v1}")

# merke og topic navngir ikke mekanismen oppgaven spør etter
for e in SETT["exercises"]:
    for ordet in ("pecking", "hakkeorden", "signal", "Myers", "tax shield", "skatteskjold", "replik",
                  "long-short", "arbitrasje", "certainty", "sikkerhetsekvivalent", "market power"):
        if ordet.lower() in (e["merke"] + " " + e["topic"] + " " + SETT["note"]).lower():
            feil.append(f"E{e['n']}: «{ordet}» i merke, topic eller note")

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
assert 40 <= lev <= 52, lev
assert 1400 <= ord_ <= 1650, ord_

json.dump(SETT, open(UT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(SVAR, open(UT_SVAR, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print(f"Skrev {UT} og {UT_SVAR}")
print(f"Ord i oppgaveteksten: {ord_}, leveranser: {lev}, svar-oppføringer: {len(SVAR)}")
print(f"E3: E {E3V:.2f}, P {P3:.2f}, r_U {RU3:.4f}, tilbakekjøp {NREP3:.4f} m, r_E {RE3NY:.4f}, "
      f"utbytte {DIV3NY:.4f}; skatt: P før {P3T:.4f}, PV(TS) {PVTS3:.2f}, P etter {P3T1:.4f}, "
      f"tilbakekjøp {NREP3T:.4f} m (gammel kurs {NREP3T_FELLE_GAMMEL:.4f})")
print(f"E4: FCF1 {FCF1:.2f}, utlegg {UTLEGG4:.0f}, r_U {RU_G:.4f}/{RU_K:.4f}/{RU4:.4f}, "
      f"r_E {RE4:.6f}, r_wacc {RW4:.6f}, V^L {[round(x, 4) for x in VL4[:3]]}, NPV {NPV4:.4f}, "
      f"D {[round(x, 4) for x in D4[:3]]}, TS {[round(x, 4) for x in TS4]}, V^U {VU4:.4f}, "
      f"PV(TS) {PVTS4:.4f}")
print(f"E5: ρ {RHO5:.4f}, NPV nå {NPV5_NAA:.4f}, NPV1 {N1H5:.0f}/{N1L5:.0f}, vente {VENT5:.4f}, "
      f"Δ {DELTA5:.4f}, B {B5:.4f}, I* {ISTAR5:.4f}")
print(f"E6: tilbud {TILBUD6:.2f}, gap {GAP6:.2f}, verdi {VS6:.4f}/{VF6:.4f}, CE {CE6:.4f}, "
      f"p {PROB6:.6f} (plug {PROB6_FELLE_100:.4f}, helt år {PROB6_FELLE_AAR:.4f}), selvfinansiert "
      f"{REST6:.0f} → {WS6:.4f}/{WF6:.4f}, ΔV {DK6:.0f}/{DB6:.0f}, p ved T = 1,5: {PROB6_SEN:.4f}")
