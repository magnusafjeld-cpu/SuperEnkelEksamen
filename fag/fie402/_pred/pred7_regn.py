"""Prediksjon 7 for FIE402: det som er sannsynlig på eksamen, men ikke fikk plass i prediksjon 6.

Kjør fra hvor som helst:  python3 -I fag/fie402/_pred/pred7_regn.py

Oppdraget står i docs/fie402-prediksjon-spek.md («Pred6 og pred7: den endelige prediksjonen»,
tabellen «Pred7: det som ikke fikk plass»). Seks oppgaver, 12 · 12 · 18 · 18 · 20 · 20 poeng,
180 minutter (samme fordeling som H2024 og H2025):

- E1 (12) Governance: lederkontrakten (D8). Et styre ansetter en ny CEO i en planteforedler med
  utviklingsløp på åtte til ti år. Tre punkter i kontrakten à 4 poeng: EPS-bonus, aksjer som er
  bundet i seks år og fallskjerm. Annet scenario enn pred2 E1 og mk-governance-2.
- E2 (12) Fire måter å bruke fri kontantstrøm på (A12): rangert for en moden glassprodusent uten
  gode prosjekter, pluss hva som skjer når utbyttet byttes mot tilbakekjøp (opptak 18, 46:08).
- E3 (18) Finansiell nød (A6, A8): brannsalg som bare gir 80 %, forventet nødkostnad og hvem
  som bærer den, så et prosjekt med positiv NPV som aksjonærene må betale: hvem vil ha det?
  Senior banklån som løsning og hvorfor lånevilkår står i veien. Gjelden er fortsatt risikabel
  etter prosjektet (fellen er å behandle den som risikofri).
- E4 (18) Kreditt og opsjoner (C5, C4): risikofri og risikabel obligasjon med seks måneders
  løpetid, lovet mot forventet avkastning, ρ som misligholdssannsynlighet, CDS, antall kontrakter,
  syntetisk risikofri obligasjon. Hale 1: gjeld som risikofri gjeld pluss en skrevet put
  (D = PV(F) − P). Hale 2: hvorfor ρ er høyere enn den reelle sannsynligheten.
- E5 (20) Realopsjon (C7, B6): starte nå med rett til å gå ut etter 12 måneder mot et gebyr.
  Reelle sannsynligheter og risiko som ikke er systematisk (står i teksten). Månedlige
  kontantstrømmer med årsrente oppgitt. Indifferent sannsynlighet og vente seks måneder i stedet.
- E6 (20) Fusjon av to belånte firmaer med speilvendte tilstander (D4) og aksjebytte med
  formlene på formelarket (D2). Synergiene deles med kreditorene, så S i formlene er det
  aksjonærene sitter igjen med.

Skriptet regner hvert tall, asserter sjekkene (summer som skal gå opp, ρ mellom 0 og 1, at hver
kjent felle faller utenfor toleransen og at riktige svar med avrundede mellomtall faller innenfor)
og skriver pred7.json og pred7_svar.json i samme mappe. Er noe galt, skrives ingenting.
"""
import json
import os
import re
import sys

HER = os.path.dirname(os.path.abspath(__file__))
UT = os.path.join(HER, "pred7.json")
UT_SVAR = os.path.join(HER, "pred7_svar.json")
SID = "pred7"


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


# ================================================================== E3: brannsalg og et prosjekt aksjonærene må betale
P3 = 0.75                                # sannsynlighet for sterke ordrer
VS3, VW3 = 220.0, 80.0                   # eiendeler om ett år (SEK millioner)
F3 = 125.0                               # pålydende på nullkupongobligasjonene
REC3 = 0.80                              # brannsalget gir 80 %
RF3 = 0.05
I3, X3 = 34.0, 42.0                      # sandgjenvinning: koster 34 nå, gir 42 i kontanter om ett år
assert VW3 < F3 < VS3
FS3 = REC3 * VW3                         # 64 til kreditorene ved mislighold
D3 = (P3 * F3 + (1 - P3) * FS3) / (1 + RF3)
E3 = P3 * (VS3 - F3) / (1 + RF3)
TAP3 = (1 - P3) * (VW3 - FS3) / (1 + RF3)                # nåverdi av forventet brannsalgstap
VUTEN3 = (P3 * VS3 + (1 - P3) * VW3) / (1 + RF3)         # eiendelene uten brannsalgstap
D3_UTEN = (P3 * F3 + (1 - P3) * VW3) / (1 + RF3)         # obligasjonene uten brannsalg
assert near(D3 + E3, VUTEN3 - TAP3) and near(D3_UTEN - D3, TAP3)
NPV3 = -I3 + X3 / (1 + RF3)
assert near(NPV3, 6)
WK3 = FS3 + X3                           # svak tilstand med enheten: 64 + 42 = 106
assert WK3 < F3                          # fortsatt mislighold: gjelden er IKKE risikofri etter prosjektet
D3P = (P3 * F3 + (1 - P3) * WK3) / (1 + RF3)
E3P = P3 * (VS3 + X3 - F3) / (1 + RF3)
DD3 = D3P - D3                           # kreditorenes gevinst
DE3 = E3P - E3 - I3                      # aksjonærenes endring etter å ha betalt inn 34
assert near(DD3, 10) and near(DE3, -4) and near(DD3 + DE3, NPV3)
assert near(DD3, (1 - P3) * X3 / (1 + RF3))
# senior banklån til rettferdig rente
REPAY3 = I3 * (1 + RF3)                  # 35.7: lånet er risikofritt
assert WK3 >= REPAY3 and VS3 + X3 >= REPAY3
D3S = (P3 * F3 + (1 - P3) * (WK3 - REPAY3)) / (1 + RF3)
E3S = P3 * (VS3 + X3 - REPAY3 - F3) / (1 + RF3)
assert WK3 - REPAY3 < F3                 # fortsatt mislighold i svak tilstand
assert near((D3S - D3) + (E3S - E3), NPV3) and D3S > D3 and E3S > E3
assert near(D3S - D3, 1.5) and near(E3S - E3, 4.5)
# feller
D3_F_UDISK = P3 * F3 + (1 - P3) * FS3
E3_F_UDISK = P3 * (VS3 - F3)
TAP3_F_UDISK = (1 - P3) * (VW3 - FS3)
TAP3_F_UVEKT = (VW3 - FS3) / (1 + RF3)
NPV3_F_UDISK = X3 - I3
D3P_F_RF = F3 / (1 + RF3)                                # gjelden behandlet som risikofri
D3P_F_ALT = (P3 * F3 + (1 - P3) * REC3 * (VW3 + X3)) / (1 + RF3)   # brannsalg også på kontantene
D3P_F_UTEN = (P3 * F3 + (1 - P3) * (VW3 + X3)) / (1 + RF3)         # brannsalget glemt
D3S_F_34 = (P3 * F3 + (1 - P3) * (WK3 - I3)) / (1 + RF3)           # banken får 34, ikke 35.7
E3S_F_34 = P3 * (VS3 + X3 - I3 - F3) / (1 + RF3)

# ================================================================== E4: risikabel obligasjon og CDS, seks måneder
T4 = 0.5
RF4, Y4 = 0.04, 0.12
F4, REC4 = 100.0, 75.0                   # pålydende og verdi ved mislighold per obligasjon
PR4 = 0.08                               # analytikernes misligholdssannsynlighet
FACE4 = 40.0                             # pensjonskassens pålydende (DKK millioner)
G4 = (1 + RF4) ** T4
PG4 = F4 / G4
PM4 = F4 / (1 + Y4) ** T4
EPAY4 = (1 - PR4) * F4 + PR4 * REC4
RET6_4 = EPAY4 / PM4 - 1                 # forventet avkastning over seks måneder
ERET4 = (1 + RET6_4) ** (1 / T4) - 1     # per år
assert RF4 < ERET4 < Y4
LOSS4 = F4 - REC4
RHO4 = (F4 - PM4 * G4) / LOSS4           # ρ = risikonøytral sannsynlighet for mislighold (nedre gren)
assert 0 < RHO4 < 1 and RHO4 > PR4
assert near(((1 - RHO4) * F4 + RHO4 * REC4) / G4, PM4)
CDS4 = RHO4 / G4
NBOND4 = FACE4 / F4                      # millioner obligasjoner
NCDS4 = NBOND4 * LOSS4                   # millioner kontrakter
COST4 = NCDS4 * CDS4
TOT4 = NBOND4 * PM4 + COST4
assert near(TOT4, NBOND4 * PG4)          # syntetisk risikofri obligasjon
PUT4 = RHO4 * LOSS4 / G4
assert near(PUT4, PG4 - PM4) and near(PUT4, LOSS4 * CDS4)    # D = PV(F) − P
# feller
PG4_F_T1, PM4_F_T1 = F4 / (1 + RF4), F4 / (1 + Y4)
ERET4_F_HALV = RET6_4                    # ikke annualisert
ERET4_F_DOBBEL = 2 * RET6_4              # enkel annualisering
RHO4_F_UTEN = (F4 - PM4) / LOSS4         # uten (1 + r_f)^T
RHO4_F_AAR = (F4 - PM4 * (1 + RF4)) / LOSS4
CDS4_F_UDISK = RHO4
CDS4_F_OVERLEV = (1 - RHO4) / G4
CDS4_F_AAR = RHO4 / (1 + RF4)
PUT4_F_UDISK = RHO4 * LOSS4
PUT4_F_REELL = PR4 * LOSS4 / G4

# ================================================================== E5: badstue med rett til å gå ut mot gebyr
RM5 = 0.005                              # månedsrente
RA5 = (1 + RM5) ** 12 - 1                # årsrente, oppgitt som 6.1678 %
RA5_VIST = round(RA5, 6)
assert RA5_VIST == 0.061678 and abs((1 + RA5_VIST) ** (1 / 12) - 1 - RM5) < 2e-8
I5 = 680000.0
COST5, REVH5, REVL5 = 41000.0, 52000.0, 32000.0
P5 = 0.60
CH5, CL5 = REVH5 - COST5, REVL5 - COST5  # +11 000 og −9 000 per måned
PVH5, PVL5 = CH5 / RM5, CL5 / RM5
NPV5_F = -I5 + P5 * PVH5 + (1 - P5) * PVL5               # forpliktet for alltid
N5, K5 = 12, 50000.0                     # rett til å gå ut etter måned 12 mot gebyr
A5 = (1 - (1 + RM5) ** -N5) / RM5
DN5 = (1 + RM5) ** -N5
assert -K5 > CL5 / RM5                   # stille: gå ut (−50 000 mot −1 800 000)
assert CH5 / RM5 > -K5                   # travelt: bli
QUIET5 = CL5 * A5 - K5 * DN5             # nåverdi av stille tilstand med utgang
NPV5_X = -I5 + P5 * PVH5 + (1 - P5) * QUIET5
ADD5 = NPV5_X - NPV5_F
assert NPV5_F < 0 < NPV5_X
assert near(ADD5, (1 - P5) * (QUIET5 - PVL5), 1e-6)


def pstar(quiet):
    return (I5 - quiet) / (PVH5 - quiet)


PSTAR5 = pstar(QUIET5)
assert 0 < PSTAR5 < P5
assert near(-I5 + PSTAR5 * PVH5 + (1 - PSTAR5) * QUIET5, 0, 1e-6)
M5 = 6
DM5 = (1 + RM5) ** -M5
WAIT5 = P5 * (PVH5 - I5) * DM5
assert WAIT5 > NPV5_X
SPART5 = (1 - P5) * (I5 - QUIET5)        # det venting sparer i stille tilstand
KOST5 = P5 * (PVH5 - I5) * (1 - DM5)     # det venting koster i travel tilstand
assert near(WAIT5 - NPV5_X, SPART5 - KOST5, 1e-6)
GRENSE5 = -CL5 / RM5                     # gebyret der utgang ikke lenger lønner seg
# feller
RM5_F_12 = RA5_VIST / 12
NPV5_F_F12 = -I5 + P5 * CH5 / RM5_F_12 + (1 - P5) * CL5 / RM5_F_12
NPV5_F_FAAR = -I5 + P5 * CH5 / RA5_VIST + (1 - P5) * CL5 / RA5_VIST
QUIET5_F_UTENGEB = CL5 * A5              # sammenlignet med 0: gebyret glemt
QUIET5_F_UDISK = CL5 * A5 - K5           # gebyret ikke diskontert
QUIET5_F_BAREGEB = -K5 * DN5             # tolv måneder med tap glemt
NPV5_X_F_UTENGEB = -I5 + P5 * PVH5 + (1 - P5) * QUIET5_F_UTENGEB
NPV5_X_F_NULL = -I5 + P5 * PVH5          # stille tilstand satt til 0
WAIT5_F_UDISK = P5 * (PVH5 - I5)
WAIT5_F_EN = P5 * (PVH5 - I5) / (1 + RM5)
WAIT5_F_UTENP = (PVH5 - I5) * DM5
WAIT5_F_BAREI = P5 * (PVH5 - I5 * DM5)

# ================================================================== E6: kino og badeland, så aksjebytte
PR6 = 0.55                               # regnfull sommer
AR6, AS6, FA6, NA6 = 160.0, 45.0, 75.0, 17.0             # Ravnkloa (kjøper): regn, sol, pålydende, aksjer
TR6, TS6, FT6, NT6 = 35.0, 110.0, 55.0, 15.0             # Vikholmen (mål)
SYN6 = 30.0
ER6 = 0.65
assert AS6 < FA6 < AR6 and TR6 < FT6 < TS6               # hvert firma misligholder i sin dårlige tilstand
DA6 = PR6 * FA6 + (1 - PR6) * AS6
EA6 = PR6 * (AR6 - FA6)
DT6 = PR6 * TR6 + (1 - PR6) * FT6
ET6 = (1 - PR6) * (TS6 - FT6)
VA6 = PR6 * AR6 + (1 - PR6) * AS6
VT6 = PR6 * TR6 + (1 - PR6) * TS6
assert near(DA6 + EA6, VA6) and near(DT6 + ET6, VT6)
FM6 = FA6 + FT6
MR6, MS6 = AR6 + TR6, AS6 + TS6
assert min(MR6, MS6) >= FM6              # det fusjonerte firmaet misligholder aldri
DM6 = FM6
EM6 = PR6 * (MR6 - FM6) + (1 - PR6) * (MS6 - FM6)
assert near(DM6 + EM6, VA6 + VT6)        # ingen synergier
DD6 = DM6 - DA6 - DT6                    # kreditorenes gevinst
assert near(DD6, 24.5) and near(EM6 - EA6 - ET6, -DD6)
EM6S = PR6 * (MR6 + SYN6 - FM6) + (1 - PR6) * (MS6 + SYN6 - FM6)
JOINT6 = EM6S - EA6 - ET6                # det aksjonærene får av synergiene
assert near(JOINT6, SYN6 - DD6) and near(JOINT6, 5.5)
X6 = ER6 * NT6
Y6 = X6 / (NA6 + X6)
A6, T6, S6 = EA6, ET6, JOINT6
assert near(A6 + T6 + S6, EM6S)
NPVA6 = (1 - Y6) * (A6 + T6 + S6) - A6
NPVT6 = Y6 * (A6 + T6 + S6) - T6
assert near(NPVA6 + NPVT6, S6) and NPVA6 > 0 and NPVT6 > 0
ERMAX6 = ((T6 + S6) / A6) * (NA6 / NT6)
XMAX6 = ERMAX6 * NT6
assert near((1 - XMAX6 / (NA6 + XMAX6)) * (A6 + T6 + S6), A6)       # kjøperens NPV er 0 ved grensen
assert ER6 < ERMAX6
PNY6 = EM6S / (NA6 + X6)
# feller
Y6_F_NA = X6 / NA6
Y6_F_ANTALL = NT6 / (NA6 + NT6)
NPVT6_F_S30 = Y6 * (EA6 + ET6 + SYN6) - ET6
NPVA6_F_S30 = (1 - Y6) * (EA6 + ET6 + SYN6) - EA6
ERMAX6_F_S30 = ((ET6 + SYN6) / EA6) * (NA6 / NT6)
ERMAX6_F_UTENN = (T6 + S6) / A6
ERMAX6_F_SNUDD = ((T6 + S6) / A6) * (NT6 / NA6)

# ================================================================== tekstene
# feltnavn (brukes også i fellelistene)
N3A_D, N3A_E = "Bonds", "Equity"
N3B = "Expected fire-sale cost, present value"
N3C = "NPV of the unit"
N3D_D = "Bonds with the unit"
N3D_DD = "Change for the bondholders (negative for a fall)"
N3D_DE = "Change for the shareholders after paying in the 34 (negative for a fall)"
N3E_D, N3E_E = "Bonds with the bank loan", "Equity with the bank loan"
N4A_G, N4A_M = "Government bond", "Møllebro bond"
N4B = "Expected return per year"
N4C_R, N4C_C = "ρ", "Price of one CDS contract"
N4D_N, N4D_C, N4D_T = "Number of CDS contracts", "Cost of the contracts", "Bonds and contracts together"
N4E = "Value of the put per bond"
N5A_R = "Monthly risk-free rate"
N5A_N = "NPV if committed forever (negative if below zero)"
N5B_Q = "Value today of the quiet state's cash flows (negative if below zero)"
N5B_N = "NPV with the right to leave (negative if below zero)"
N5B_A = "Added to the NPV by the right to leave"
N5C = "Probability of a busy quay"
N5D = "NPV today of waiting"
N6A = ["Bonds, Ravnkloa", "Equity, Ravnkloa", "Bonds, Vikholmen", "Equity, Vikholmen"]
N6B_D, N6B_E = "Bonds of the merged firm", "Equity of the merged firm"
N6B_DD = "Change in the total value of the bonds (negative for a fall)"
N6C_E = "Equity of the merged firm with synergies"
N6C_J = "Joint change for the shareholders (negative for a fall)"
N6D_Y = "Fraction owned by Vikholmen's former shareholders"
N6D_A = "NPV for Ravnkloa's shareholders (negative if below zero)"
N6D_T = "NPV for Vikholmen's shareholders (negative if below zero)"
N6E = "Highest exchange ratio"

# ---------------------------------------------------------------- E1
e1 = {
    "n": 1,
    "title": "Governance",
    "points": 12,
    "topic": "Corporate governance",
    "chapters": [27],
    "merke": "Som H2025 E2: tre punkter à 4 poeng med 2–3 setninger hver · governance som teori 90 %, "
             "vinkelen lønn og kontrakt 40 %",
    "body": P(
        "Novaterra Seeds Inc. is a US-listed plant breeder with dispersed ownership. A new crop "
        "variety takes eight to ten years to develop and most candidates fail. R&amp;D is 20% of "
        "sales and the firm holds $700 million of cash. The last CEO was dismissed after two "
        "failed varieties. The board is hiring an outside CEO on a four-year contract. Its "
        "compensation committee must settle three points:",
    ) + (
        "<ol><li>Should the annual cash bonus depend on growth in earnings per share (EPS)?</li>"
        "<li>Should half of the pay come as shares that the CEO cannot sell for six years?</li>"
        "<li>Should the contract promise two years' pay if the CEO is dismissed (a golden "
        "parachute)?</li></ol>"
    ) + P(
        "For each point, explain what it would encourage the CEO to do at Novaterra and what it "
        "costs or risks. Write 2–3 sentences per point and use Novaterra's facts. Each point is "
        "worth 4 points.",
    ),
    "solution": P(
        "<b>Model answer (2–3 sentences per point).</b>",
        "<b>1. An EPS bonus: no.</b> EPS is easy to verify, but the bonus pays for one year's "
        "accounting number, so the CEO becomes myopic. At Novaterra the target can be reached "
        "without creating value: spend part of the $700 million on a share buyback, which cuts "
        "the number of shares so that EPS rises mechanically (recording 17, 37:19; recording 18, "
        "1:13:49 to 1:14:40), or cut R&amp;D (20% of sales, expensed at once), which lifts this "
        "year's earnings. The lost varieties would be missed only in eight to ten years, long "
        "after the four-year contract has ended: the firm forgoes positive-NPV projects.",
        "<b>2. Shares locked for six years: yes.</b> The CEO's wealth then follows the long-run "
        "share price, which reflects the value of the breeding pipeline, so an R&amp;D cut or a "
        "cosmetic buyback no longer pays and the horizon reaches beyond the four-year contract. "
        "The cost is risk: for six years the pay depends on things the CEO cannot control (crop "
        "prices, the stock market, the luck of each breeding programme) and cannot diversify, so "
        "a risk-averse CEO demands more pay in total and may turn too cautious. The shareholders "
        "also give up a slice of the firm.",
        "<b>3. A golden parachute: yes, of moderate size.</b> Most varieties fail and the last "
        "CEO was dismissed after two failures, so a CEO who loses everything on dismissal will "
        "pick safe, short projects and avoid the risky programmes Novaterra lives on. Two years' "
        "pay insures the CEO against bad luck, which makes the good R&amp;D risks acceptable "
        "(recording 17, 16:18). The risk is that it also pays for failure caused by low effort: "
        "it weakens the threat of dismissal and can keep a weak CEO in place too long, so it "
        "should not be paid on dismissal for misconduct.",
        "<b>Also accepted.</b> For 1: keeping an EPS bonus with safeguards (EPS measured with a "
        "fixed number of shares and before R&amp;D, a small weight, several years of "
        "measurement); other ways to hit the number, such as cutting marketing or booking revenue "
        "early. For 2: options with long vesting, with the caveat that options reward risk; "
        "long-term milestones (varieties approved) or ESG targets, which are harder to abuse "
        "than EPS (recording 17, 38:23); that long-term targets are harder to measure (recording "
        "18, 1:14:40). For 3: a guaranteed term of employment instead of a parachute; a parachute "
        "that also stops the CEO from blocking a takeover that is good for the shareholders.",
    ),
    "criteria": [
        "Each point is worth 4: what it encourages, with the mechanism (2), what it costs or risks "
        "(1) and a link to Novaterra's facts: the eight to ten years, R&D at 20% of sales, the "
        "$700 million of cash, the dismissed CEO or the four-year contract (1). A label alone "
        "(«short-termism», «alignment», «risk-taking») earns at most 1 of the 4.",
        "Point 1: a one-year EPS target makes the CEO myopic. Mechanism: a buyback raises EPS "
        "mechanically because the number of shares falls, or an R&D cut raises this year's "
        "earnings while the firm forgoes positive-NPV projects. One of the two actions with its "
        "mechanism is enough for the 2. Cost: long-term value is lost after the bonus has been "
        "paid. That EPS is verifiable and rewards effort is a plus, not required.",
        "Point 2: how it works: the CEO's wealth follows the long-run share price, so short-term "
        "tricks do not pay and the horizon is longer than the contract (2). Cost: the CEO carries "
        "risk outside the CEO's control and wants higher pay for it, may become too cautious, the "
        "shareholders are diluted, or long-term results are harder to measure (1). «It aligns "
        "interests» without a cost earns at most 2 of the 4.",
        "Point 3: why: after a dismissal for failed varieties a new CEO avoids risky R&D; the "
        "parachute insures the CEO against bad luck, so the CEO takes the good risks (2). Risk: "
        "it rewards failure, weakens the threat of dismissal or entrenches the CEO (1). A "
        "parachute explained only as protection in a takeover earns at most 2 of the 4.",
        "A yes or a no to each point is not graded; the reasoning is. An answer that argues "
        "the other way with a mechanism and Novaterra's facts earns full marks.",
        "Each answer is 2–3 sentences. Length is not rewarded.",
    ],
}
svar(1, "", {"type": "tekst"})

# ---------------------------------------------------------------- E2
e2 = {
    "n": 2,
    "title": "Payout Policy",
    "points": 12,
    "topic": "Payout policy",
    "chapters": [11, 15, 16],
    "merke": "Teorispørsmålet Kurbatov skisserte i forelesning 5 (12:17) og i oppsummeringen "
             "(39:15 og 46:08) · utbetaling verbalt 35 %",
    "body": P(
        "Pendrell Glass plc makes glass bottles and jars and has 70% of its regional market. Sales "
        "are flat, there are no positive-NPV projects in its industry and it has little debt. Its "
        "free cash flow is a stable £80 million a year. Pendrell has paid a dividend of 50p per "
        "share for fifteen years. The CEO now proposes to buy a chain of garden centres.",
    ) + (
        "<ol><li>Name the four ways Pendrell can use its free cash flow. Rank them for Pendrell "
        "from best to worst and give a reason for each place (1–2 sentences per use, 2 points "
        "each).</li>"
        "<li>A director proposes to stop the dividend and buy back shares for the same amount "
        "every year instead. What difference does this make in a perfect capital market? How do "
        "you expect the share price to react in practice? (3–4 sentences, 4 points)</li></ol>"
    ),
    "solution": P(
        "<b>Model answer.</b>",
        "<b>1. The four uses, ranked for Pendrell.</b>",
        "<b>First: pay a dividend.</b> Pendrell earns a stable £80 million a year and has no "
        "projects, so the cash belongs with the shareholders. Dividends are sticky, so a regular "
        "dividend fits a stable cash flow. It also takes the cash out of the managers' hands.",
        "<b>Second: buy back shares.</b> A buyback also returns the cash and makes no promise "
        "for next year. It can signal that the managers see the shares as undervalued. It comes "
        "second only because the cash flow is stable and the dividend is established; in a "
        "perfect market the two are equivalent.",
        "<b>Third: keep the cash.</b> A buffer spares the firm costly outside financing in a bad "
        "year, but with a stable cash flow and little debt Pendrell needs only a small one. A "
        "growing pile invites wasteful spending, such as the garden centres.",
        "<b>Last: invest.</b> Investing creates value only if there are good investment "
        "opportunities (recording 05, 14:34 to 14:51). Pendrell has none: sales are flat and it "
        "already holds 70% of its market. Garden centres are empire building: the shareholders "
        "can diversify on their own.",
        "<b>2. A buyback instead of the dividend.</b> In a perfect capital market it makes no "
        "difference: the same £80 million leaves the firm and a shareholder who wants cash can "
        "sell a few shares, so wealth is unchanged. In practice the switch sends two signals "
        "(recording 18, 46:08 to 47:12). Stopping a dividend paid for fifteen years is read as "
        "bad news, because dividends are sticky and managers cut them only when they must: the "
        "price falls. A buyback suggests that the managers find the shares undervalued: the "
        "price rises. Which effect wins depends on how well Pendrell explains the switch; the "
        "broken fifteen-year record probably weighs most at first.",
        "<b>Also accepted.</b> A buyback ranked above the dividend, if the answer argues for "
        "flexibility or deferred tax for holders who do not sell. Keeping the cash ranked above "
        "a payout only with a concrete need. For 2: that a buyback is a weaker commitment than a "
        "dividend, so less cash may be paid out later (free cash flow problem); that holders who "
        "do not sell defer their tax.",
    ),
    "criteria": [
        "Question 1 is worth 8 points, 2 per use: 1 for naming the use with its mechanism and 1 "
        "for a reason for its place that uses Pendrell's facts (flat sales, no positive-NPV "
        "projects, a stable £80 million, little debt, 70% of the market, the fifteen-year "
        "dividend, the garden centres).",
        "Invest: «invest» earns 1 point; the condition «if there are good investment "
        "opportunities» earns the other. Pendrell has none, so investing belongs last; the garden "
        "centres are empire building or diversification the shareholders can do on their own. "
        "Ranking investment first without dealing with the missing projects earns at most 1 for "
        "that use.",
        "Keep the cash: both sides are needed for 2 points: a buffer against costly outside "
        "financing, but idle cash invites wasteful spending.",
        "Dividend and buyback: either order is accepted with a reason (a sticky dividend for a "
        "stable flow; flexibility or an undervaluation signal for the buyback). «Dividends are "
        "taxed more» is not accepted as a general claim.",
        "Paying down debt named as a use earns its point if it is reasoned. The four in the "
        "course are dividend, buyback, keeping the cash and investing.",
        "The ranking is not graded as right or wrong («rank them in terms of your own preference "
        "and elaborate», recording 05, 12:17), but each place needs a reason from the case.",
        "Question 2 is worth 4 points: perfect market: no difference, the same cash is paid out "
        "and a shareholder who wants cash can sell shares (1); stopping a fifteen-year dividend "
        "is a negative signal because dividends are sticky (1); the buyback is a positive signal "
        "that the shares are undervalued (1); the two reactions pull in opposite directions and "
        "the net effect depends on which is stronger (1). Any reasoned view of the net effect is "
        "accepted. A weaker commitment to pay out or the tax deferral for those who do not sell "
        "can replace one of the two signal points.",
    ],
}
svar(2, "", {"type": "tekst"})

# ---------------------------------------------------------------- E3
e3_body = P(
    f"Tallvik Foundry AB, a Swedish iron foundry, has one debt issue: zero-coupon bonds with a "
    f"face value of SEK {f(F3, 0)} million due in one year. Next year its assets will be worth "
    f"SEK {f(VS3, 0)} million if orders are strong (probability {pc(P3, 0)}) and SEK "
    f"{f(VW3, 0)} million if they are weak (probability {pc(1 - P3, 0)}). If Tallvik cannot "
    "repay in full, the bondholders take over and must sell the assets fast: a fire sale brings "
    f"in only {pc(REC3, 0)} of their value. Investors are risk neutral, the risk-free rate is "
    f"{pc(RF3, 0)} and there are no taxes. The CEO owns no shares and acts in the interest of "
    "the existing shareholders.",
)

e3a = {
    "label": "a", "points": 3,
    "body": P("What are Tallvik's bonds and its equity worth today?"),
    "solution": P(
        f"<b>Step 1. Payoffs next year.</b> Strong orders: {f(VS3, 0)} ≥ {f(F3, 0)}, so the "
        f"bondholders get {f(F3, 0)} and the shareholders {f(VS3, 0)} − {f(F3, 0)} = "
        f"{f(VS3 - F3, 0)}. Weak orders: {f(VW3, 0)} &lt; {f(F3, 0)}, so Tallvik defaults. The "
        f"fire sale brings in {f(REC3, 2)} × {f(VW3, 0)} = {f(FS3, 0)} for the bondholders and "
        "the shareholders get 0.",
        "<b>Step 2. Bonds.</b> D = [p × F + (1 − p) × fire-sale value]/(1 + r<sub>f</sub>)",
        f"D = ({f(P3, 2)} × {f(F3, 0)} + {f(1 - P3, 2)} × {f(FS3, 0)})/{f(1 + RF3, 2)} = "
        f"{f(D3_F_UDISK, 2)}/{f(1 + RF3, 2)} = <b>{f(D3)}</b>",
        "<b>Step 3. Equity.</b> E = p × (V<sub>strong</sub> − F)/(1 + r<sub>f</sub>)",
        f"E = {f(P3, 2)} × {f(VS3 - F3, 0)}/{f(1 + RF3, 2)} = {f(E3_F_UDISK, 2)}/"
        f"{f(1 + RF3, 2)} = <b>{f(E3)}</b> (SEK million)",
        f"Without the fire-sale discount the bonds would be worth {f(D3_UTEN)}.",
    ),
    "criteria": [
        f"Bonds {f(D3)}: {f(F3, 0)} in the strong state and the fire-sale value {f(FS3, 0)} in "
        f"the weak state, discounted at {pc(RF3, 0)} (1.5 points).",
        f"Equity {f(E3)}: {f(VS3 - F3, 0)} in the strong state and 0 in the weak state, "
        "discounted (1.5 points).",
        f"Errors: {f(VW3, 0)} instead of {f(FS3, 0)} in default ({f(D3_UTEN)}) or no "
        f"discounting ({f(D3_F_UDISK, 2)} and {f(E3_F_UDISK, 2)}).",
    ],
}
svar(3, "a", {"type": "tall", "tall": [
    tall(N3A_D, D3, "SEK m"),
    tall(N3A_E, E3, "SEK m"),
], "merknad": f"Fellene: uten brannsalg {D3_UTEN:.4f} og udiskontert {D3_F_UDISK:.2f} / "
              f"{E3_F_UDISK:.2f} faller utenfor."})

e3b = {
    "label": "b", "points": 3,
    "body": P("What is the present value of the expected fire-sale loss? Who bears this cost "
              "now that the bonds are outstanding and who bore it when the bonds were sold? "
              "Explain briefly."),
    "solution": P(
        "<b>Step 1. The loss.</b> In default the assets fetch "
        f"{f(FS3, 0)} instead of {f(VW3, 0)}: a loss of {f(VW3 - FS3, 0)} (the fire-sale "
        "example in recording 18, 28:00 to 28:35).",
        "PV = (1 − p) × loss/(1 + r<sub>f</sub>) = "
        f"{f(1 - P3, 2)} × {f(VW3 - FS3, 0)}/{f(1 + RF3, 2)} = <b>{f(TAP3)}</b> (SEK million)",
        f"<b>Check.</b> Assets without the loss: ({f(P3, 2)} × {f(VS3, 0)} + {f(1 - P3, 2)} × "
        f"{f(VW3, 0)})/{f(1 + RF3, 2)} = {f(VUTEN3)}. Bonds plus equity: {f(D3)} + {f(E3)} = "
        f"{f(D3 + E3)}. The difference is {f(TAP3)}.",
        "<b>Step 2. Who bears it.</b> Now that the bonds are outstanding, the bondholders do: "
        f"in default they receive {f(FS3, 0)} instead of {f(VW3, 0)}, while the shareholders get "
        "0 either way. But the bondholders saw this coming when they bought the bonds. They paid "
        f"{f(D3)} instead of {f(D3_UTEN)}, so Tallvik raised {f(TAP3)} less for the same promise. "
        "The shareholders therefore bore the cost when the bonds were sold.",
    ),
    "criteria": [
        f"PV of the expected loss {f(TAP3)} = {f(1 - P3, 2)} × {f(VW3 - FS3, 0)}/"
        f"{f(1 + RF3, 2)} (1 point).",
        f"Now: the bondholders, who get {f(FS3, 0)} instead of {f(VW3, 0)} in default (1 point).",
        "When the bonds were sold: the shareholders, because the bondholders paid less for the "
        "bonds (or asked for a higher yield), so the firm raised less money (1 point).",
        f"Errors: not discounting ({f(TAP3_F_UDISK, 2)}) or not weighting by the probability "
        f"({f(TAP3_F_UVEKT)}).",
    ],
}
svar(3, "b", {"type": "blandet", "tall": [
    tall(N3B, TAP3, "SEK m"),
], "tallPoeng": 1, "tekstLedd": "Who bears this cost now and who bore it when the bonds were sold?",
    "merknad": f"Fellene: udiskontert {TAP3_F_UDISK:.2f} og uvektet {TAP3_F_UVEKT:.4f} faller utenfor."})

e3c = {
    "label": "c", "points": 2,
    "body": P(
        f"A sand-recycling unit costs SEK {f(I3, 0)} million today. It saves SEK {f(X3, 0)} "
        "million in cash next year, whether orders are strong or weak. The cash loses nothing "
        "in a fire sale. Tallvik has no cash today.",
        "What is the NPV of the unit?",
    ),
    "solution": P(
        "The saving is certain, so discount it at r<sub>f</sub>.",
        "NPV = −I + saving/(1 + r<sub>f</sub>) = "
        f"−{f(I3, 0)} + {f(X3, 0)}/{f(1 + RF3, 2)} = −{f(I3, 0)} + {f(X3 / (1 + RF3), 0)} = "
        f"<b>{sg(NPV3, 0)}</b> (SEK million)",
        "The unit creates value, so a firm without debt would install it.",
    ),
    "criteria": [
        f"NPV = −{f(I3, 0)} + {f(X3, 0)}/{f(1 + RF3, 2)} = {f(NPV3, 0)} (2 points). Not "
        f"discounting gives {f(NPV3_F_UDISK, 0)}.",
    ],
}
svar(3, "c", {"type": "tall", "tall": [
    tall(N3C, NPV3, "SEK m", abs=0.05, tol=0.001),
], "merknad": f"Udiskontert {NPV3_F_UDISK:.0f} faller utenfor."})

e3d = {
    "label": "d", "points": 4,
    "body": P(
        f"The existing shareholders can pay for the unit by putting in SEK {f(I3, 0)} million of "
        "new equity. If they do, what are the bonds worth today? How much do the bondholders and "
        "the shareholders each gain or lose compared with (a), counting the money the "
        "shareholders pay in? Do the bondholders want the unit? Do the shareholders? Will the "
        "CEO install it?",
    ),
    "solution": P(
        f"<b>Step 1. Payoffs with the unit.</b> Strong orders: assets {f(VS3, 0)} + {f(X3, 0)} = "
        f"{f(VS3 + X3, 0)}. Weak orders: the fire sale brings in {f(FS3, 0)} and the cash is "
        f"{f(X3, 0)}, in total {f(WK3, 0)}. That is still below {f(F3, 0)}: Tallvik still "
        "defaults in the weak state, so the bonds are not risk-free.",
        "<b>Step 2. Bonds.</b> D = [p × F + (1 − p) × (fire-sale value + cash)]/(1 + r<sub>f</sub>)",
        f"D = ({f(P3, 2)} × {f(F3, 0)} + {f(1 - P3, 2)} × {f(WK3, 0)})/{f(1 + RF3, 2)} = "
        f"{f(D3P * (1 + RF3), 2)}/{f(1 + RF3, 2)} = <b>{f(D3P)}</b>",
        f"Change for the bondholders: {f(D3P)} − {f(D3)} = <b>{sg(DD3)}</b>",
        "<b>Step 3. Equity.</b> E = p × (V<sub>strong</sub> + cash − F)/(1 + r<sub>f</sub>)",
        f"E = {f(P3, 2)} × {f(VS3 + X3 - F3, 0)}/{f(1 + RF3, 2)} = {f(E3P)}",
        f"Change for the shareholders: {f(E3P)} − {f(E3)} − {f(I3, 0)} = {f(E3P - E3, 0)} − "
        f"{f(I3, 0)} = <b>{sg(DE3)}</b>",
        f"<b>Check.</b> {sg(DD3, 0)} + ({f(DE3, 0)}) = {sg(NPV3, 0)}, the NPV of the unit. This "
        f"check can fail: with the bonds valued as risk-free ({f(D3P_F_RF)}) the sum would be "
        f"{f(D3P_F_RF - D3 + DE3)}.",
        f"<b>Step 4. Who wants it.</b> The bondholders do: they gain {f(DD3, 0)}, because the cash "
        f"reaches them in the weak state ({f(1 - P3, 2)} × {f(X3, 0)}/{f(1 + RF3, 2)} = "
        f"{f(DD3, 0)}). The shareholders do not: they pay {f(I3, 0)} and their shares rise by only "
        f"{f(E3P - E3, 0)}. The CEO acts for the shareholders and does not install the unit.",
    ),
    "criteria": [
        f"Bonds {f(D3P)} with {f(WK3, 0)} in the weak state: still a default, the fire-sale "
        f"value plus the cash (1.5 points). Change for the bondholders {sg(DD3, 0)} (0.75 points).",
        f"Change for the shareholders {f(DE3, 0)}: the rise in the equity of {f(E3P - E3, 0)} "
        f"minus the {f(I3, 0)} paid in (0.75 points).",
        "The bondholders want the unit, the shareholders do not and the CEO does not install it "
        "(1 point). A wealth transfer from the shareholders to the bondholders is the "
        "explanation; it is graded in (f).",
        f"Errors: bonds valued as risk-free ({f(D3P_F_RF)}), the fire-sale discount applied to "
        f"the cash as well ({f(D3P_F_ALT)}) or forgotten ({f(D3P_F_UTEN)}), the "
        f"{f(I3, 0)} not subtracted ({sg(E3P - E3, 0)}).",
    ],
}
svar(3, "d", {"type": "blandet", "tall": [
    tall(N3D_D, D3P, "SEK m"),
    tall(N3D_DD, DD3, "SEK m", abs=0.05, tol=0.001),
    tall(N3D_DE, DE3, "SEK m", abs=0.05, tol=0.001),
], "tallPoeng": 3, "tekstLedd": "Do the bondholders want the unit? Do the shareholders? Will the CEO install it?",
    "merknad": f"Fellene: gjelden som risikofri {D3P_F_RF:.4f}, brannsalg også på kontantene "
               f"{D3P_F_ALT:.4f} og uten brannsalg {D3P_F_UTEN:.4f} faller utenfor."})

e3e = {
    "label": "e", "points": 3,
    "body": P(
        f"Instead, a bank offers to lend the SEK {f(I3, 0)} million for one year at a fair "
        "interest rate. The bank loan ranks ahead of the bonds. Suppose the bond terms allow "
        "this. What are the bonds and the equity worth today if the unit is financed this way?",
    ),
    "solution": P(
        f"<b>Step 1. The bank loan.</b> Even in the weak state Tallvik has {f(WK3, 0)}, more than "
        f"the bank is owed, so the loan is risk-free and a fair rate is {pc(RF3, 0)}. The bank "
        f"is repaid {f(I3, 0)} × {f(1 + RF3, 2)} = {f(REPAY3, 1)} first.",
        f"<b>Step 2. Bonds.</b> Strong orders: {f(F3, 0)}. Weak orders: {f(WK3, 0)} − "
        f"{f(REPAY3, 1)} = {f(WK3 - REPAY3, 1)}, still a default.",
        f"D = ({f(P3, 2)} × {f(F3, 0)} + {f(1 - P3, 2)} × {f(WK3 - REPAY3, 1)})/{f(1 + RF3, 2)} "
        f"= {f(D3S * (1 + RF3), 3)}/{f(1 + RF3, 2)} = <b>{f(D3S)}</b>",
        f"<b>Step 3. Equity.</b> Strong orders: {f(VS3 + X3, 0)} − {f(REPAY3, 1)} − {f(F3, 0)} = "
        f"{f(VS3 + X3 - REPAY3 - F3, 1)}.",
        f"E = {f(P3, 2)} × {f(VS3 + X3 - REPAY3 - F3, 1)}/{f(1 + RF3, 2)} = <b>{f(E3S)}</b> "
        "(SEK million)",
        f"<b>Check.</b> Bondholders {sg(D3S - D3, 1)} and shareholders {sg(E3S - E3, 1)} compared "
        f"with (a): together {sg(NPV3, 0)}, the NPV of the unit.",
    ),
    "criteria": [
        f"The bank loan is risk-free ({f(WK3, 0)} in the weak state covers it), so the bank is "
        f"repaid {f(REPAY3, 1)} first (1 point).",
        f"Bonds {f(D3S)}: {f(F3, 0)} or {f(WK3 - REPAY3, 1)} (1 point). Equity {f(E3S)}: "
        f"{f(VS3 + X3 - REPAY3 - F3, 1)} in the strong state (1 point).",
        f"Repaying the bank only {f(I3, 0)} gives {f(D3S_F_34)} and {f(E3S_F_34)}: the interest "
        "is missing.",
    ],
}
svar(3, "e", {"type": "tall", "tall": [
    tall(N3E_D, D3S, "SEK m", tol=0.002),
    tall(N3E_E, E3S, "SEK m"),
], "merknad": f"Obligasjonene har 0,2 % toleranse så fellen uten rente til banken ({D3S_F_34:.4f}) "
              f"faller utenfor; egenkapitalen {E3S_F_34:.4f} faller utenfor med 1 %."})

e3f = {
    "label": "f", "points": 3,
    "body": P("Explain the shareholders' decision in (d). Does the bank loan in (e) change it and "
              "why? Most bond terms forbid new debt that ranks ahead of the bonds. Why? Would "
              "Tallvik's bondholders agree to it here?"),
    "solution": P(
        "<b>The decision in (d): debt overhang.</b> The firm forgoes a positive-NPV project. The "
        f"shareholders would pay the whole {f(I3, 0)}, but in the weak state the cash goes to "
        f"the bondholders, who rank first. Of the {f(X3 / (1 + RF3), 0)} the unit is worth, "
        f"{f(DD3, 0)} is a wealth transfer from the shareholders to the bondholders and only "
        f"{f(E3P - E3, 0)} reaches the shareholders (recording 04, 33:41 to 44:31; recording 18, "
        "29:19 to 30:26).",
        "<b>The bank loan.</b> Yes. The bank ranks first, so the unit's cash repays the lender "
        "who financed it instead of topping up the old bonds. The shareholders put in nothing "
        f"and gain {f(E3S - E3, 1)}; the bondholders still gain {f(D3S - D3, 1)}. The CEO installs "
        "the unit.",
        "<b>Why bond terms forbid it.</b> Debt that ranks ahead takes assets away from the old "
        "bondholders in a default. A firm that could always borrow ahead of its old lenders "
        "could push them further and further down, so nobody would lend to it in the first "
        "place, or only at a high rate (recording 04, 44:31 to 50:13). The covenant protects "
        "them, but it also blocks a loan like this one. Here the bondholders would agree: "
        f"they gain {f(D3S - D3, 1)}, since the unit adds more to the weak state ({f(X3, 0)}) "
        f"than the bank takes out ({f(REPAY3, 1)}).",
    ),
    "criteria": [
        "The decision in (d) (1 point): the firm forgoes positive-NPV projects, because the "
        "shareholders pay the full cost while part of the payoff goes to the bondholders in the "
        "weak state: a wealth transfer from shareholders to bondholders. «Debt overhang» alone "
        "earns 0.5.",
        f"The bank loan (1 point): it changes the decision. The new lender ranks first, so the "
        f"shareholders no longer pay for a gain to the bondholders; they gain {f(E3S - E3, 1)}.",
        "Bond terms (1 point): new debt ranking ahead would dilute the old bondholders, so "
        "without the covenant they would not lend or would ask for a higher rate (0.5); here "
        f"they would agree, because they still gain {f(D3S - D3, 1)} (0.5).",
    ],
}
svar(3, "f", {"type": "tekst"})

e3 = {
    "n": 3, "title": "Debt and risk", "points": 18, "topic": "Risky debt and investment",
    "chapters": [9, 10],
    "merke": "Som talleksemplet i oppsummeringen (opptak 18, 28:13 og 29:40) og eksemplet i "
             "forelesning 04 (33:41) · risikabel gjeld som regning 65 %",
    "body": e3_body, "parts": [e3a, e3b, e3c, e3d, e3e, e3f],
}

# ---------------------------------------------------------------- E4
e4_body = P(
    "Møllebro Kabel A/S, a Danish cable maker, has one debt issue: zero-coupon bonds with a face "
    f"value of DKK {f(F4, 0)} each that mature in six months. They trade at a promised yield of "
    f"{pc(Y4, 0)} a year. Danish government zero-coupon bonds with the same maturity yield "
    f"{pc(RF4, 0)} a year, the risk-free rate. Møllebro can default only at maturity. In a "
    f"default the bondholders take over its assets, worth DKK {f(REC4, 0)} per bond. Analysts "
    f"put the probability of default over the six months at {pc(PR4, 0)}.",
    "A credit default swap (CDS) contract pays DKK 1 at maturity if Møllebro defaults and "
    "nothing otherwise. It is paid for today. Let ρ be the risk-neutral probability that "
    "Møllebro defaults. All rates are annually compounded: use (1 + r)<sup>T</sup> also for a "
    "fraction of a year.",
)

e4a = {
    "label": "a", "points": 2,
    "body": P(f"What are the prices today of a government bond and a Møllebro bond, each with a "
              f"face value of DKK {f(F4, 0)}?"),
    "solution": P(
        "P = face value/(1 + yield)<sup>T</sup> with T = 0.5.",
        f"Government bond: {f(F4, 0)}/{f(1 + RF4, 2)}<sup>0.5</sup> = {f(F4, 0)}/{f(G4, 6)} = "
        f"<b>{f(PG4)}</b>",
        f"Møllebro bond: {f(F4, 0)}/{f(1 + Y4, 2)}<sup>0.5</sup> = {f(F4, 0)}/"
        f"{f((1 + Y4) ** T4, 6)} = <b>{f(PM4)}</b> (DKK)",
        "The promised yield assumes that Møllebro pays in full.",
    ),
    "criteria": [
        f"Government bond {f(PG4)} and Møllebro bond {f(PM4)}, each discounted for half a year "
        "(1 point each).",
        f"Discounting a full year ({f(PG4_F_T1)} and {f(PM4_F_T1)}) is the error.",
    ],
}
svar(4, "a", {"type": "tall", "tall": [
    tall(N4A_G, PG4, "DKK"),
    tall(N4A_M, PM4, "DKK"),
], "merknad": f"Fellen med ett helt år ({PG4_F_T1:.4f} og {PM4_F_T1:.4f}) faller utenfor. Enkel "
              "rente for et halvt år skiller seg mindre enn toleransen og godtas."})

e4b = {
    "label": "b", "points": 3,
    "body": P("Using the analysts' probability, what is the expected return per year on a "
              "Møllebro bond? Compare it with the promised yield and explain the difference "
              "briefly."),
    "solution": P(
        "<b>Step 1. Expected payoff.</b> (1 − p) × face value + p × value in default = "
        f"{f(1 - PR4, 2)} × {f(F4, 0)} + {f(PR4, 2)} × {f(REC4, 0)} = {f(EPAY4, 0)}",
        "<b>Step 2. Expected return over six months.</b> "
        f"{f(EPAY4, 0)}/{f(PM4)} − 1 = {pc(RET6_4)}",
        f"<b>Step 3. Per year.</b> (1 + {f(RET6_4, 6)})<sup>2</sup> − 1 = <b>{pc(ERET4)}</b>",
        f"<b>Comparison.</b> The promised yield of {pc(Y4, 0)} is what the holder earns only if "
        f"Møllebro pays in full. With a probability of {pc(PR4, 0)} the holder gets "
        f"{f(REC4, 0)} instead of {f(F4, 0)}, so the expected return is lower: {pc(ERET4, 2)}. It "
        f"is still above the risk-free {pc(RF4, 0)}, because investors want a premium for "
        "default risk.",
    ),
    "criteria": [
        f"Expected payoff {f(EPAY4, 0)} and the return over six months {pc(RET6_4)} (1 point); "
        f"annualised with (1 + r)^2: {pc(ERET4)} (1 point).",
        "Explanation (1 point): the promised yield assumes full payment; the expected return "
        "takes the loss in default into account and is therefore lower.",
        f"Errors: answering with the promised yield, stopping at {pc(RET6_4, 2)} or doubling it "
        f"({pc(ERET4_F_DOBBEL, 2)}).",
    ],
}
svar(4, "b", {"type": "blandet", "tall": [
    tall(N4B, 100 * ERET4, "%", abs=0.05, tol=0.0001),
], "tallPoeng": 2, "tekstLedd": "Compare it with the promised yield and explain the difference.",
    "merknad": f"Fellene: lovet avkastning {100 * Y4:.0f} %, halvårsavkastningen "
               f"{100 * ERET4_F_HALV:.4f} % og det dobbelte av den {100 * ERET4_F_DOBBEL:.4f} % "
               "faller utenfor (teksten sier årlig rentes rente)."})

e4c = {
    "label": "c", "points": 4,
    "body": P("What risk-neutral probability of default ρ does the price of the Møllebro bond "
              "imply? What is the price of one CDS contract?"),
    "solution": P(
        "<b>Step 1. The tree.</b> With probability 1 − ρ the bond pays "
        f"{f(F4, 0)}; with probability ρ (default, the lower branch) it pays {f(REC4, 0)}.",
        "<b>Step 2. ρ.</b> Price × (1 + r<sub>f</sub>)<sup>T</sup> = (1 − ρ) × "
        f"{f(F4, 0)} + ρ × {f(REC4, 0)}",
        f"{f(PM4)} × {f(G4, 6)} = {f(PM4 * G4)} = {f(F4, 0)} − {f(LOSS4, 0)}ρ",
        f"ρ = ({f(F4, 0)} − {f(PM4 * G4)})/{f(LOSS4, 0)} = <b>{f(RHO4)}</b> ({pc(RHO4, 2)})",
        "<b>Step 3. CDS.</b> Price = [ρ × 1 + (1 − ρ) × 0]/(1 + r<sub>f</sub>)<sup>T</sup> = "
        f"{f(RHO4)}/{f(G4, 6)} = <b>{f(CDS4)}</b> (DKK)",
        f"<b>The trap.</b> ρ is the probability of default. 1 − ρ = {f(1 - RHO4)} is the "
        f"probability that Møllebro survives. Putting it on the payoff of 1 gives "
        f"{f(CDS4_F_OVERLEV)}, far too much for a contract that seldom pays (recording 13, "
        "27:31).",
    ),
    "criteria": [
        f"The bond's price grown at the risk-free rate for half a year equals (1 − ρ) × "
        f"{f(F4, 0)} + ρ × {f(REC4, 0)}: ρ = {f(RHO4)} (2 points).",
        f"CDS price = ρ/(1 + r_f)^0.5 = {f(CDS4)} (2 points).",
        f"Errors: {f(1 - RHO4)} (the probability of survival), {f(RHO4_F_UTEN)} (the price not "
        f"grown at r_f), a CDS price of {f(CDS4_F_OVERLEV)} (1 − ρ on the payoff) or "
        f"{f(CDS4_F_UDISK)} (not discounted).",
        "An answer that defines the upper branch as default and stays consistent earns full "
        "marks.",
    ],
}
svar(4, "c", {"type": "tall", "tall": [
    tall(N4C_R, 100 * RHO4, "%", abs=0.15, tol=0.0001),
    tall(N4C_C, CDS4, "DKK"),
], "merknad": f"Fellene: overlevelse {100 * (1 - RHO4):.2f} %, uten (1 + r_f)^T "
              f"{100 * RHO4_F_UTEN:.2f} %, ett helt år {100 * RHO4_F_AAR:.2f} %; CDS udiskontert "
              f"{CDS4_F_UDISK:.4f}, ett helt år {CDS4_F_AAR:.4f} og 1 − ρ {CDS4_F_OVERLEV:.4f} "
              "faller utenfor."})

e4d = {
    "label": "d", "points": 3,
    "body": P(f"A pension fund holds Møllebro bonds with a total face value of DKK "
              f"{f(FACE4, 0)} million and wants to remove all default risk. How many CDS "
              "contracts must it buy and what do they cost? What are the bonds and the contracts "
              "worth together?"),
    "solution": P(
        f"<b>Step 1. Contracts.</b> The fund holds {f(FACE4, 0)} million/{f(F4, 0)} = "
        f"{f(1e6 * NBOND4, 0)} bonds. Each loses {f(F4, 0)} − {f(REC4, 0)} = {f(LOSS4, 0)} in "
        f"default and one contract pays 1, so it needs {f(LOSS4, 0)} contracts per bond: "
        f"<b>{f(NCDS4, 0)} million</b> contracts.",
        f"<b>Step 2. Cost.</b> {f(NCDS4, 0)} million × {f(CDS4)} = <b>DKK {f(COST4)} million</b>",
        f"<b>Step 3. Together.</b> Bonds: {f(1e6 * NBOND4, 0)} × {f(PM4)} = {f(NBOND4 * PM4)} "
        f"million. With the contracts: {f(NBOND4 * PM4)} + {f(COST4)} = <b>DKK {f(TOT4)} "
        "million</b>",
        f"<b>Check.</b> The position pays DKK {f(FACE4, 0)} million whether or not Møllebro "
        f"defaults, so it must cost the same as government bonds with that face value: "
        f"{f(1e6 * NBOND4, 0)} × {f(PG4)} = {f(NBOND4 * PG4)} million.",
    ),
    "criteria": [
        f"{f(LOSS4, 0)} contracts per bond, {f(NCDS4, 0)} million in total (1 point); cost "
        f"{f(COST4)} million (1 point); bonds plus contracts {f(TOT4)} million (1 point).",
        "Noting that this equals the price of government bonds with the same face value is a "
        "bonus.",
        f"One contract per bond ({f(1e6 * NBOND4, 0)}) or one per krone of face value "
        f"({f(FACE4, 0)} million) is the error.",
    ],
}
svar(4, "d", {"type": "tall", "tall": [
    tall(N4D_N, NCDS4, "million contracts", alt=[1e6 * NCDS4]),
    tall(N4D_C, COST4, "DKK m", alt=[1e6 * COST4]),
    tall(N4D_T, TOT4, "DKK m", alt=[1e6 * TOT4]),
], "merknad": "alt godtar tallene skrevet ut. Fellene faller utenfor: 0.4 og 40 millioner "
              "kontrakter og 40 millioner (udiskontert) for summen."})

e4e = {
    "label": "e", "points": 3,
    "body": P("Explain why a Møllebro bond can be seen as a risk-free bond plus a written put "
              "option on the firm's assets. What is that put worth per bond?"),
    "solution": P(
        f"<b>The payoff.</b> At maturity the holder gets the smaller of the face value "
        f"{f(F4, 0)} and the assets V: min(V, {f(F4, 0)}) = {f(F4, 0)} − max({f(F4, 0)} − V, 0). "
        f"The first term is a risk-free bond. The second is the payoff of a put on the assets "
        f"with strike {f(F4, 0)}, with a minus sign: the holder has written (sold) it.",
        "<b>Who holds the put.</b> The shareholders. Limited liability lets them hand the assets "
        f"to the bondholders instead of paying {f(F4, 0)}, which is the same as selling the "
        f"assets to them for {f(F4, 0)}. In default the put costs the holder {f(F4, 0)} − "
        f"{f(REC4, 0)} = {f(LOSS4, 0)}.",
        "<b>Value.</b> D = PV(F) − P, so P = PV(F) − D = "
        f"{f(PG4)} − {f(PM4)} = <b>{f(PUT4)}</b> (DKK per bond)",
        f"<b>Check.</b> With ρ: {f(RHO4)} × {f(LOSS4, 0)}/{f(G4, 6)} = {f(PUT4)}. That is also "
        f"the price of the {f(LOSS4, 0)} CDS contracts per bond in (d): buying them buys the "
        "put back.",
    ),
    "criteria": [
        f"Payoff: the holder gets {f(F4, 0)} when the assets cover it and the assets otherwise, "
        f"which is {f(F4, 0)} minus the payoff of a put with strike {f(F4, 0)} (1 point).",
        "The bondholders have written the put and the shareholders hold it: they can give up "
        "the assets instead of repaying (1 point). The sign must be right: risk-free debt plus "
        "a written put, D = PV(F) − P. «Risk-free debt minus a written put» earns no credit "
        "for the sign.",
        f"Value {f(PUT4)} = {f(PG4)} − {f(PM4)}, or ρ × {f(LOSS4, 0)} discounted (1 point). "
        f"Not discounting gives {f(PUT4_F_UDISK)}.",
    ],
}
svar(4, "e", {"type": "blandet", "tall": [
    tall(N4E, PUT4, "DKK"),
], "tallPoeng": 1, "tekstLedd": "Why can the bond be seen as a risk-free bond plus a written put on the assets?",
    "merknad": f"Fellene: udiskontert {PUT4_F_UDISK:.4f} og med analytikernes sannsynlighet "
               f"{PUT4_F_REELL:.4f} faller utenfor."})

e4f = {
    "label": "f", "points": 3,
    "body": P(f"Compare ρ with the analysts' {pc(PR4, 0)}. Why do they differ? Explain briefly."),
    "solution": P(
        f"<b>ρ is not a forecast.</b> ρ = {pc(RHO4, 2)} is the probability that makes the bond's "
        f"price fair when its payoffs are discounted at r<sub>f</sub>. The analysts' "
        f"{pc(PR4, 0)} is a forecast of how often Møllebro will in fact default. ρ is the "
        "higher of the two.",
        "<b>Why it is higher.</b> Firms default mostly in bad times: in a recession orders fall "
        "for many firms at once, so default risk is systematic and cannot be diversified away. "
        "In those states investors' other income and wealth are low too, so a krone is worth "
        "the most exactly when the bond fails to pay it. Investors therefore pay less for the "
        "bond than its expected payoff discounted at r<sub>f</sub> (they demand a risk "
        "premium) and pay more for protection that pays in those states. A price that low fits "
        "r<sub>f</sub> only with more weight on default: ρ above the real probability.",
        f"<b>Use.</b> The CDS is priced with ρ and r<sub>f</sub>. The {pc(PR4, 0)} with "
        f"r<sub>f</sub> would give {f(PUT4_F_REELL / LOSS4)}, too cheap: a seller at that price "
        "would not be paid for bearing risk in bad times.",
    ),
    "criteria": [
        "ρ is higher than the real probability and is not a forecast: it is the probability "
        "that makes the traded price fair at r_f (1 point).",
        "Why (2 points): defaults come in bad times (systematic risk), when money is worth the "
        "most, so investors pay less for the bond and more for protection than the real "
        "probability implies. «Investors are risk averse» or «a risk premium» without saying "
        "that default comes in bad times earns at most 1 of the 2.",
        "That the CDS must be priced with ρ, not with the analysts' probability, is a plus.",
    ],
}
svar(4, "f", {"type": "tekst"})

e4 = {
    "n": 4, "title": "Credit risk", "points": 18, "topic": "Risky debt and credit default swaps",
    "chapters": [5, 22, 24],
    "merke": "Som CDS-eksemplet i forelesning 13 (17:42) og V2024 P3, med seks måneders løpetid "
             "(opptak 18, 10:14) · kreditt som regning 40 %",
    "body": e4_body, "parts": [e4a, e4b, e4c, e4d, e4e, e4f],
}

# ---------------------------------------------------------------- E5
e5_body = P(
    "You can buy a licence from Saltwood Sauna AS to run a floating sauna at the quay in "
    f"Svolvær. The raft and the licence cost NOK {f(I5, 0)}, paid today. Running costs are NOK "
    f"{f(COST5, 0)} a month. Bookings bring in either NOK {f(REVH5, 0)} a month forever (a busy "
    f"quay, probability {pc(P5, 0)}) or NOK {f(REVL5, 0)} a month forever (a quiet quay, "
    f"probability {pc(1 - P5, 0)}). You learn which during the first month. All cash flows come "
    "at the end of each month, the first one month from today.",
    "Whether the quay is busy depends on local taste and has nothing to do with the economy: "
    "the risk is not systematic. Discount expected cash flows at the risk-free rate of "
    f"{pc(RA5, 4)} a year (annual compounding).",
)

e5a = {
    "label": "a", "points": 3,
    "body": P("What is the monthly risk-free rate? What is the NPV of buying the licence if it "
              "commits you to run the sauna forever?"),
    "solution": P(
        "<b>Step 1. Monthly rate.</b> (1 + r<sub>m</sub>)<sup>12</sup> = 1 + r, so "
        f"r<sub>m</sub> = {f(1 + RA5, 6)}<sup>1/12</sup> − 1 = <b>{pc(RM5)}</b>. Dividing by 12 "
        f"gives {pc(RM5_F_12)}, which is too high. Using {pc(RA5, 4)} as a monthly rate is the "
        "big error (recording 14, 1:16:17 to 1:23:53; recording 18, 10:14).",
        f"<b>Step 2. Net cash flow per month.</b> Busy: {f(REVH5, 0)} − {f(COST5, 0)} = "
        f"{f(CH5, 0)}. Quiet: {f(REVL5, 0)} − {f(COST5, 0)} = {f(CL5, 0)}.",
        "<b>Step 3. Perpetuities.</b> PV = C/r<sub>m</sub>, first cash flow in one month.",
        f"Busy: {f(CH5, 0)}/{f(RM5, 3)} = {f(PVH5, 0)}. Quiet: {f(CL5, 0)}/{f(RM5, 3)} = "
        f"{f(PVL5, 0)}.",
        "<b>Step 4. NPV.</b> −I + p × PV<sub>busy</sub> + (1 − p) × PV<sub>quiet</sub>",
        f"= −{f(I5, 0)} + {f(P5, 1)} × {f(PVH5, 0)} + {f(1 - P5, 1)} × ({f(PVL5, 0)}) = "
        f"−{f(I5, 0)} + {f(P5 * PVH5, 0)} − {f(-(1 - P5) * PVL5, 0)} = <b>{f(NPV5_F, 0)}</b> (NOK)",
        "Committed forever, you do not buy the licence.",
    ),
    "criteria": [
        f"Monthly rate {pc(RM5)} from (1 + r)^(1/12) − 1 (1.5 points).",
        f"NPV {f(NPV5_F, 0)}: net cash flows {f(CH5, 0)} and {f(CL5, 0)} as perpetuities at the "
        "monthly rate, weighted by the probabilities, minus the cost today (1.5 points).",
        f"Errors: r/12 ({pc(RM5_F_12)}, NPV {f(NPV5_F_F12, 0)}) or the annual rate used as a "
        f"monthly rate (NPV {f(NPV5_F_FAAR, 0)}).",
    ],
}
svar(5, "a", {"type": "tall", "tall": [
    tall(N5A_R, 100 * RM5, "%", abs=0.002, tol=0.0001),
    tall(N5A_N, NPV5_F, "NOK"),
], "merknad": f"Fellene: r/12 = {100 * RM5_F_12:.4f} % (NPV {NPV5_F_F12:.0f}) og årsrenten som "
              f"månedsrente (NPV {NPV5_F_FAAR:.0f}) faller utenfor."})

e5b = {
    "label": "b", "points": 6,
    "body": P(
        f"In fact the licence lets you leave once: right after the cash flow of month {N5}, by "
        f"paying Saltwood a fee of NOK {f(K5, 0)} at that time. After that you pay and receive "
        "nothing. If you stay, you are committed forever.",
        "What are the cash flows after today worth today in the quiet state, including any fee? "
        "What is the NPV of buying the licence with the right to leave? How much does that right "
        "add to the NPV?",
    ),
    "solution": P(
        f"<b>Step 1. The decision at month {N5}.</b> Busy: staying is worth {f(CH5, 0)}/"
        f"{f(RM5, 3)} = {f(PVH5, 0)} against −{f(K5, 0)} for leaving, so you stay. Quiet: "
        f"staying is worth {f(PVL5, 0)} against −{f(K5, 0)}, so you leave. Leaving is compared "
        "with minus the fee: not with 0 and not with the losses already made.",
        f"<b>Step 2. Quiet state.</b> {N5} months of {f(CL5, 0)} and the fee at month {N5}.",
        f"Annuity factor: [1 − (1 + r<sub>m</sub>)<sup>−{N5}</sup>]/r<sub>m</sub> = (1 − "
        f"{f(DN5, 6)})/{f(RM5, 3)} = {f(A5, 6)}. Discount factor: 1/{f(1 + RM5, 3)}<sup>{N5}</sup> "
        f"= {f(DN5, 6)}.",
        f"PV = {f(CL5, 0)} × {f(A5, 6)} − {f(K5, 0)} × {f(DN5, 6)} = {f(CL5 * A5, 1)} − "
        f"{f(K5 * DN5, 1)} = <b>{f(QUIET5, 1)}</b>",
        "<b>Step 3. NPV with the right.</b> −I + p × PV<sub>busy</sub> + (1 − p) × "
        "PV<sub>quiet</sub>",
        f"= −{f(I5, 0)} + {f(P5, 1)} × {f(PVH5, 0)} + {f(1 - P5, 1)} × ({f(QUIET5, 1)}) = "
        f"−{f(I5, 0)} + {f(P5 * PVH5, 0)} − {f(-(1 - P5) * QUIET5, 1)} = <b>{f(NPV5_X, 1)}</b>. "
        "You buy the licence.",
        f"<b>Step 4. What the right adds.</b> {f(NPV5_X, 1)} − ({f(NPV5_F, 0)}) = "
        f"<b>{f(ADD5, 1)}</b> (NOK), which is {f(1 - P5, 1)} × ({f(-PVL5, 0)} − "
        f"{f(-QUIET5, 1)}): the losses you escape in the quiet state, net of the fee.",
    ),
    "criteria": [
        f"Quiet state {f(QUIET5, 1)}: leave at month {N5}, since −{f(K5, 0)} beats "
        f"{f(PVL5, 0)}; {N5} months of {f(CL5, 0)} as an annuity ({f(CL5 * A5, 1)}) plus the "
        f"discounted fee ({f(-K5 * DN5, 1)}) (3 points).",
        f"NPV with the right {f(NPV5_X, 1)} (1.5 points); the right adds {f(ADD5, 1)} "
        "(1.5 points).",
        f"Errors: comparing with 0 and leaving out the fee ({f(QUIET5_F_UTENGEB, 0)}, NPV "
        f"{f(NPV5_X_F_UTENGEB, 0)}), valuing the quiet state at 0 (NPV {f(NPV5_X_F_NULL, 0)}), "
        f"never leaving (NPV {f(NPV5_F, 0)}) or not discounting the fee "
        f"({f(QUIET5_F_UDISK, 0)}).",
    ],
}
svar(5, "b", {"type": "tall", "tall": [
    tall(N5B_Q, QUIET5, "NOK"),
    tall(N5B_N, NPV5_X, "NOK"),
    tall(N5B_A, ADD5, "NOK"),
], "merknad": f"Fellene: gebyret glemt ({QUIET5_F_UTENGEB:.0f}, NPV {NPV5_X_F_UTENGEB:.0f}), stille "
              f"tilstand satt til 0 (NPV {NPV5_X_F_NULL:.0f}) og aldri utgang (NPV {NPV5_F:.0f}) "
              f"faller utenfor. Udiskontert gebyr ({QUIET5_F_UDISK:.0f}) fanges av det første "
              "feltet; i NPV-feltet er forskjellen 0,2 % og godtas."})

e5c = {
    "label": "c", "points": 4,
    "body": P("Keep the right to leave. At which probability of a busy quay are you indifferent "
              "about buying the licence today?"),
    "solution": P(
        "<b>Indifference.</b> Set the NPV with the right to 0 and solve for p:",
        "−I + p × PV<sub>busy</sub> + (1 − p) × PV<sub>quiet</sub> = 0 ⇒ p = (I − "
        "PV<sub>quiet</sub>)/(PV<sub>busy</sub> − PV<sub>quiet</sub>)",
        f"p = ({f(I5, 0)} + {f(-QUIET5, 1)})/({f(PVH5, 0)} + {f(-QUIET5, 1)}) = "
        f"{f(I5 - QUIET5, 1)}/{f(PVH5 - QUIET5, 1)} = <b>{f(PSTAR5, 5)}</b> ({pc(PSTAR5, 3)})",
        f"<b>Check.</b> The actual {pc(P5, 0)} is above {pc(PSTAR5, 3)}, in line with the "
        f"positive NPV in (b). Without the right to leave the answer would be "
        f"{pc(pstar(PVL5), 0)}.",
    ),
    "criteria": [
        "Sets the NPV with the right to leave to 0 with the probability as the unknown "
        f"(2 points) and solves: {pc(PSTAR5, 3)} (2 points).",
        f"Using the quiet state without the right to leave gives {pc(pstar(PVL5), 0)}; leaving "
        f"out the fee gives {pc(pstar(QUIET5_F_UTENGEB), 2)}.",
    ],
}
svar(5, "c", {"type": "tall", "tall": [
    tall(N5C, 100 * PSTAR5, "%"),
], "merknad": f"Fellene: uten utgang {100 * pstar(PVL5):.2f} % og gebyret glemt "
              f"{100 * pstar(QUIET5_F_UTENGEB):.2f} % faller utenfor."})

e5d = {
    "label": "d", "points": 3,
    "body": P(
        f"Return to a probability of {pc(P5, 0)}. Instead of buying today, you can let Saltwood "
        f"run the sauna itself for the first six months. Its bookings will reveal whether the "
        f"quay is busy or quiet. Right after month {M5} you may then buy the raft and the "
        f"licence for NOK {f(I5, 0)}, paid at that time, with your first cash flow one month "
        "later.",
        "What is the NPV today of waiting?",
    ),
    "solution": P(
        f"<b>Step 1. The decision at month {M5}.</b> Busy: −{f(I5, 0)} + {f(PVH5, 0)} = "
        f"{f(PVH5 - I5, 0)}, so you buy. Quiet: even with the right to leave, buying has a "
        "negative value, so you do not buy and get 0.",
        f"<b>Step 2. NPV today.</b> p × {f(PVH5 - I5, 0)}/(1 + r<sub>m</sub>)<sup>{M5}</sup> = "
        f"{f(P5, 1)} × {f(PVH5 - I5, 0)}/{f(1 / DM5, 6)} = <b>{f(WAIT5, 1)}</b> (NOK)",
    ),
    "criteria": [
        f"Buy only if the quay is busy: {f(PVH5 - I5, 0)} at month {M5}, 0 otherwise (1 point).",
        f"Weighted by {pc(P5, 0)} and discounted six months at the monthly rate: "
        f"{f(WAIT5, 1)} (2 points).",
        f"Errors: no discounting ({f(WAIT5_F_UDISK, 0)}), discounting one month "
        f"({f(WAIT5_F_EN, 0)}) or discounting only the cost ({f(WAIT5_F_BAREI, 0)}).",
    ],
}
svar(5, "d", {"type": "tall", "tall": [
    tall(N5D, WAIT5, "NOK"),
], "merknad": f"Fellene: udiskontert {WAIT5_F_UDISK:.0f}, én måned {WAIT5_F_EN:.0f}, uten "
              f"sannsynligheten {WAIT5_F_UTENP:.0f} og bare kostnaden diskontert "
              f"{WAIT5_F_BAREI:.0f} faller utenfor."})

e5e = {
    "label": "e", "points": 4,
    "body": P("Do you buy today or wait? Explain what the right to leave and waiting each "
              "protect you against and what waiting costs you. Why can you discount expected "
              "cash flows at the risk-free rate here? (4–5 sentences)"),
    "solution": P(
        f"<b>Decision.</b> Wait: {f(WAIT5, 1)} against {f(NPV5_X, 1)} for buying today.",
        f"<b>What each protects against.</b> The right to leave only cuts the quiet state short: "
        f"you still pay the {f(I5, 0)} and lose money for {N5} months before you can leave, in "
        f"total {f(I5 - QUIET5, 1)} in present value. Waiting removes the quiet state "
        f"altogether: you never pay for the raft there. That saves {f(1 - P5, 1)} × "
        f"{f(I5 - QUIET5, 1)} = {f(SPART5, 1)}.",
        f"<b>What waiting costs.</b> In the busy state everything comes six months later: "
        f"{f(P5, 1)} × {f(PVH5 - I5, 0)} × (1 − {f(DM5, 6)}) = {f(KOST5, 1)}. The saving is far "
        f"larger: {f(SPART5, 1)} − {f(KOST5, 1)} = {f(SPART5 - KOST5, 1)}, the difference "
        "between the two NPVs.",
        "<b>The discount rate.</b> The risk has nothing to do with the economy, so investors "
        "can diversify it away and ask no risk premium for it. Expected cash flows under the "
        "real probabilities can then be discounted at r<sub>f</sub>. If bookings followed the "
        "economy, the quiet state would come in bad times: you would need risk-neutral "
        "probabilities (from a traded asset with the same risk) or a higher discount rate.",
    ),
    "criteria": [
        f"Wait, because {f(WAIT5, 1)} exceeds {f(NPV5_X, 1)} (0.5 points).",
        "Protection (1.5 points): the right to leave limits the losses in the quiet state after "
        f"month {N5}, but the cost of the raft and {N5} months of losses are still paid; "
        "waiting avoids the quiet state completely.",
        "Cost of waiting (1 point): the busy state's value arrives six months later (or: six "
        "months of profit are lost, partly offset by paying for the raft later).",
        "Discount rate (1 point): the risk is not systematic, so it can be diversified away and "
        "earns no risk premium; real probabilities with r_f are then right. Saying what would "
        "be needed if demand followed the economy is a plus.",
    ],
}
svar(5, "e", {"type": "tekst"})

e5 = {
    "n": 5, "title": "Real Options", "points": 20, "topic": "Real options",
    "chapters": [25],
    "merke": "Som butikken i forelesning 14 (1:16:17) og H2025 E5, med månedlige kontantstrømmer "
             "og et gebyr (opptak 18, 1:06:47 og 10:14) · realopsjon 85 %, denne typen 30 %",
    "body": e5_body, "parts": [e5a, e5b, e5c, e5d, e5e],
}

# ---------------------------------------------------------------- E6
e6_body = P(
    "Ravnkloa Kino ASA runs cinemas and earns most in a rainy summer. Vikholmen Sommerland AS "
    "runs outdoor water parks and earns most in a sunny one. Next summer is rainy with "
    f"probability {pc(PR6, 0)} and sunny with probability {pc(1 - PR6, 0)}. Each firm has "
    "zero-coupon bonds due after the summer:",
) + tabell(["NOK million", "Assets after a rainy summer", "Assets after a sunny summer",
            "Face value of the bonds", "Shares (million)"],
           [["Ravnkloa", f(AR6, 0), f(AS6, 0), f(FA6, 0), f(NA6, 0)],
            ["Vikholmen", f(TR6, 0), f(TS6, 0), f(FT6, 0), f(NT6, 0)]]) + P(
    "Investors are risk neutral, the risk-free rate is 0% and there are no taxes or bankruptcy "
    "costs. In default the bondholders take the assets.",
)

e6a = {
    "label": "a", "points": 3,
    "body": P("What are each firm's bonds and equity worth today?"),
    "solution": P(
        "Bonds pay the smaller of the face value and the assets; the equity gets the rest. With "
        "a risk-free rate of 0% the value is the expected payoff.",
        tabell(["NOK million", "Bonds get (rainy, sunny)", "Equity gets (rainy, sunny)",
                "Bonds today", "Equity today"],
               [["Ravnkloa", f"{f(FA6, 0)}, {f(AS6, 0)}", f"{f(AR6 - FA6, 0)}, 0",
                 f"<b>{f(DA6, 2)}</b>", f"<b>{f(EA6, 2)}</b>"],
                ["Vikholmen", f"{f(TR6, 0)}, {f(FT6, 0)}", f"0, {f(TS6 - FT6, 0)}",
                 f"<b>{f(DT6, 2)}</b>", f"<b>{f(ET6, 2)}</b>"]]),
        f"Ravnkloa: bonds {f(PR6, 2)} × {f(FA6, 0)} + {f(1 - PR6, 2)} × {f(AS6, 0)} = "
        f"{f(DA6, 2)}, equity {f(PR6, 2)} × {f(AR6 - FA6, 0)} = {f(EA6, 2)}.",
        f"Vikholmen: bonds {f(PR6, 2)} × {f(TR6, 0)} + {f(1 - PR6, 2)} × {f(FT6, 0)} = "
        f"{f(DT6, 2)}, equity {f(1 - PR6, 2)} × {f(TS6 - FT6, 0)} = {f(ET6, 2)}.",
        "Each firm defaults in its bad summer.",
    ),
    "criteria": [
        f"Ravnkloa {f(DA6, 2)} and {f(EA6, 2)}, Vikholmen {f(DT6, 2)} and {f(ET6, 2)} "
        "(0.75 points each).",
        f"Valuing the bonds at face value ({f(FA6, 0)} and {f(FT6, 0)}) is the error: each firm "
        "defaults in one state.",
    ],
}
svar(6, "a", {"type": "tall", "tall": [
    tall(N6A[0], DA6, "NOK m"),
    tall(N6A[1], EA6, "NOK m"),
    tall(N6A[2], DT6, "NOK m"),
    tall(N6A[3], ET6, "NOK m"),
]})

e6b = {
    "label": "b", "points": 5,
    "body": P(
        "Ravnkloa acquires Vikholmen. First suppose there are no synergies. The merged firm "
        "takes over both bond issues.",
        "What are the merged firm's bonds and equity worth today? By how much does the total "
        "value of the bonds change? Who gains, who loses and why, when the merger creates no "
        "value?",
    ),
    "solution": P(
        f"<b>Step 1. The merged firm.</b> Assets: {f(AR6, 0)} + {f(TR6, 0)} = {f(MR6, 0)} after "
        f"a rainy summer and {f(AS6, 0)} + {f(TS6, 0)} = {f(MS6, 0)} after a sunny one. Face "
        f"value: {f(FA6, 0)} + {f(FT6, 0)} = {f(FM6, 0)}. The assets cover it in both states.",
        f"<b>Step 2. Values.</b> Bonds: <b>{f(DM6, 0)}</b>, now risk-free. Equity: "
        f"{f(PR6, 2)} × ({f(MR6, 0)} − {f(FM6, 0)}) + {f(1 - PR6, 2)} × ({f(MS6, 0)} − "
        f"{f(FM6, 0)}) = {f(PR6 * (MR6 - FM6), 2)} + {f((1 - PR6) * (MS6 - FM6), 2)} = "
        f"<b>{f(EM6, 0)}</b>",
        f"<b>Step 3. Changes.</b> Bonds: {f(DM6, 0)} − ({f(DA6, 2)} + {f(DT6, 2)}) = "
        f"<b>{sg(DD6, 2)}</b>. Equity: {f(EM6, 0)} − ({f(EA6, 2)} + {f(ET6, 2)}) = "
        f"{sg(EM6 - EA6 - ET6, 2)}. Total value is unchanged at {f(VA6 + VT6, 0)}.",
        "<b>Step 4. Why.</b> The two firms have their good and bad summers in opposite states, "
        "so the merged assets never fall below the debt: each firm's good state now pays the "
        "other firm's bonds. The bondholders lent on risky terms and now hold safe bonds "
        "without paying for it. The shareholders lose the same amount, because the money that "
        "they kept in their own good state now covers the other firm's debt. It is a wealth "
        "transfer from the shareholders to the bondholders (recording 16, 1:27:59 to 1:31:43).",
    ),
    "criteria": [
        f"Bonds {f(DM6, 0)} (risk-free: {f(MR6, 0)} and {f(MS6, 0)} both cover {f(FM6, 0)}) and "
        f"equity {f(EM6, 0)} (2 points); change in the bonds {sg(DD6, 2)} (1 point).",
        "Who and why (2 points): the bondholders gain and the shareholders lose the same amount, "
        "a wealth transfer, since total value is unchanged (1); the reason: the firms' states "
        "offset each other, so the debt becomes safe, while its terms were set when it was "
        "risky (1).",
        f"Adding up the stand-alone values ({f(DA6 + DT6, 2)} and {f(EA6 + ET6, 2)}) is the "
        "error.",
    ],
}
svar(6, "b", {"type": "blandet", "tall": [
    tall(N6B_D, DM6, "NOK m"),
    tall(N6B_E, EM6, "NOK m", abs=0.05, tol=0.001),
    tall(N6B_DD, DD6, "NOK m", abs=0.05, tol=0.001),
], "tallPoeng": 3, "tekstLedd": "Who gains, who loses and why, when the merger creates no value?",
    "merknad": f"Fellene: summen av verdiene hver for seg ({DA6 + DT6:.2f} og {EA6 + ET6:.2f}) "
               "og feil fortegn på endringen faller utenfor."})

e6c = {
    "label": "c", "points": 3,
    "body": P(
        f"Now suppose the merger also creates synergies: the merged firm's assets are worth NOK "
        f"{f(SYN6, 0)} million more in both states.",
        "What is the merged firm's equity worth today? How much do the two firms' shareholders "
        "gain or lose together, compared with (a)?",
    ),
    "solution": P(
        f"<b>Step 1. Equity.</b> Assets: {f(MR6 + SYN6, 0)} or {f(MS6 + SYN6, 0)}. The bonds "
        f"were already safe, so all {f(SYN6, 0)} go to the equity:",
        f"E = {f(PR6, 2)} × ({f(MR6 + SYN6, 0)} − {f(FM6, 0)}) + {f(1 - PR6, 2)} × "
        f"({f(MS6 + SYN6, 0)} − {f(FM6, 0)}) = <b>{f(EM6S, 0)}</b>",
        f"<b>Step 2. Joint change.</b> {f(EM6S, 0)} − ({f(EA6, 2)} + {f(ET6, 2)}) = "
        f"{f(EM6S, 0)} − {f(EA6 + ET6, 2)} = <b>{sg(JOINT6, 2)}</b>",
        f"<b>Check.</b> Synergies {f(SYN6, 0)} minus the {f(DD6, 2)} that the bondholders gained "
        f"in (b) = {f(JOINT6, 2)}. Most of the synergies end up with the bondholders.",
    ),
    "criteria": [
        f"Equity {f(EM6S, 0)} (1.5 points). Joint change {sg(JOINT6, 2)}, measured against the "
        f"stand-alone equity values {f(EA6 + ET6, 2)} (1.5 points).",
        f"Answering {f(SYN6, 0)} forgets the transfer to the bondholders; "
        f"{f(EA6 + ET6 + SYN6, 2)} for the equity is the same error.",
    ],
}
svar(6, "c", {"type": "tall", "tall": [
    tall(N6C_E, EM6S, "NOK m"),
    tall(N6C_J, JOINT6, "NOK m", abs=0.05, tol=0.001),
], "merknad": f"Fellene: {EA6 + ET6 + SYN6:.2f} og {SYN6:.0f} (overføringen til kreditorene glemt) "
              "faller utenfor."})

e6d = {
    "label": "d", "points": 4,
    "body": P(
        f"The deal is a stock swap: each Vikholmen share is exchanged for {f(ER6, 2)} new "
        "Ravnkloa shares. Use the formula sheet with the equity values in (a) as A and T and the "
        "shareholders' joint change from (c) as S.",
        "What fraction of the merged firm will Vikholmen's former shareholders own? What is the "
        "NPV of the deal for Ravnkloa's shareholders and for Vikholmen's?",
    ),
    "solution": P(
        f"<b>Step 1. New shares.</b> x = ER × N<sub>T</sub> = {f(ER6, 2)} × {f(NT6, 0)} = "
        f"{f(X6, 2)} million.",
        f"<b>Step 2. The fraction.</b> y = x/(N<sub>A</sub> + x) = {f(X6, 2)}/({f(NA6, 0)} + "
        f"{f(X6, 2)}) = <b>{f(Y6, 6)}</b> ({pc(Y6)})",
        f"<b>Step 3. The pie.</b> A + T + S = {f(A6, 2)} + {f(T6, 2)} + {f(S6, 2)} = "
        f"{f(A6 + T6 + S6, 0)}, the merged equity from (c).",
        "<b>Step 4. NPVs.</b> Acquiror: (1 − y)(A + T + S) − A = "
        f"{f(1 - Y6, 6)} × {f(A6 + T6 + S6, 0)} − {f(A6, 2)} = {f((1 - Y6) * (A6 + T6 + S6))} − "
        f"{f(A6, 2)} = <b>{sg(NPVA6)}</b>",
        f"Target: y(A + T + S) − T = {f(Y6, 6)} × {f(A6 + T6 + S6, 0)} − {f(T6, 2)} = "
        f"{f(Y6 * (A6 + T6 + S6))} − {f(T6, 2)} = <b>{sg(NPVT6)}</b> (NOK million)",
        f"<b>Check.</b> {f(NPVA6)} + {f(NPVT6)} = {f(S6, 2)} = S. This sum cannot catch a wrong "
        "y. It does catch a wrong S: the formulas split the equity, so S must be what reaches "
        f"the shareholders, not the {f(SYN6, 0)}.",
    ),
    "criteria": [
        f"x = {f(X6, 2)} million new shares and y = {f(X6, 2)}/{f(NA6 + X6, 2)} = {f(Y6)} "
        "(2 points).",
        f"NPV for Ravnkloa's shareholders {sg(NPVA6)} and for Vikholmen's {sg(NPVT6)}, from the "
        f"formula sheet with A + T + S = {f(A6 + T6 + S6, 0)} (1 point each).",
        f"Errors: y = x/N_A ({f(Y6_F_NA)}) or the share of the old share counts "
        f"({f(Y6_F_ANTALL)}); S = {f(SYN6, 0)} (NPVs {f(NPVA6_F_S30)} and {f(NPVT6_F_S30)}).",
    ],
}
svar(6, "d", {"type": "tall", "tall": [
    tall(N6D_Y, 100 * Y6, "%", abs=0.1, tol=0.0001),
    tall(N6D_A, NPVA6, "NOK m", abs=0.05),
    tall(N6D_T, NPVT6, "NOK m", abs=0.05),
], "merknad": f"Fellene: y = x/N_A {100 * Y6_F_NA:.2f} %, andel av gamle aksjer "
              f"{100 * Y6_F_ANTALL:.2f} % og S = 30 ({NPVA6_F_S30:.4f} og {NPVT6_F_S30:.4f}) "
              "faller utenfor."})

e6e = {
    "label": "e", "points": 2,
    "body": P("What is the highest exchange ratio Ravnkloa's shareholders should accept?"),
    "solution": P(
        "From the formula sheet: ER &lt; [(T + S)/A] × (N<sub>A</sub>/N<sub>T</sub>)",
        f"= [({f(T6, 2)} + {f(S6, 2)})/{f(A6, 2)}] × ({f(NA6, 0)}/{f(NT6, 0)}) = "
        f"{f((T6 + S6) / A6, 6)} × {f(NA6 / NT6, 6)} = <b>{f(ERMAX6)}</b> new Ravnkloa shares per "
        "Vikholmen share",
        f"<b>Check.</b> At that ratio x = {f(XMAX6, 2)} million, y = {f(XMAX6 / (NA6 + XMAX6))} "
        f"and (1 − y) × {f(A6 + T6 + S6, 0)} = {f(A6, 2)} = A: the acquiror's NPV is 0. The "
        f"offer of {f(ER6, 2)} is below the limit.",
    ),
    "criteria": [
        f"[(T + S)/A] × (N_A/N_T) = {f(ERMAX6)} (2 points).",
        f"Errors: leaving out the share counts ({f(ERMAX6_F_UTENN)}), turning them upside down "
        f"({f(ERMAX6_F_SNUDD)}) or S = {f(SYN6, 0)} ({f(ERMAX6_F_S30)}).",
    ],
}
svar(6, "e", {"type": "tall", "tall": [
    tall(N6E, ERMAX6, ""),
], "merknad": f"Fellene: uten aksjetallene {ERMAX6_F_UTENN:.4f}, snudd {ERMAX6_F_SNUDD:.4f} og "
              f"S = 30 {ERMAX6_F_S30:.4f} faller utenfor."})

e6f = {
    "label": "f", "points": 3,
    "body": P("Ravnkloa's CEO says the merger would be worth doing even without synergies, "
              "because the merged firm is safer. Is that a good reason from the shareholders' "
              "point of view? Name one way to change the deal's financing so that the split of "
              "value in (b) changes. Explain briefly."),
    "solution": P(
        "<b>Not a good reason.</b> Shareholders can remove this risk themselves at no cost by "
        "holding both shares, so they pay nothing extra for a firm that does it for them. With "
        "debt in place the lower risk is worse than worthless to them: the safety goes to the "
        f"bondholders, who gain {f(DD6, 2)} in (b) at the shareholders' expense. Equity is like "
        "a call option on the assets, which loses value when the assets become less risky.",
        "<b>What they can do.</b> Take the safety back by adding debt: the merged firm can "
        "borrow more against its safer assets and pay the money out to the shareholders, which "
        "makes the old bonds risky again. Alternatives: buy back the old bonds at their low "
        "price before the merger is announced, or make the merger conditional on the "
        "bondholders accepting worse terms (a lower face value).",
    ),
    "criteria": [
        "Not a good reason (1 point): the shareholders can diversify on their own by holding "
        "both shares, so risk reduction in the firm creates nothing for them.",
        "With debt it hurts them (1 point): the lower risk is a wealth transfer to the "
        "bondholders, or equity as a call option loses value when risk falls.",
        "One change with its mechanism (1 point): more debt in the merged firm with a payout to "
        "the shareholders, buying back or refinancing the old bonds before the merger, or "
        "renegotiated bond terms. A label without the mechanism earns 0.5.",
    ],
}
svar(6, "f", {"type": "tekst"})

e6 = {
    "n": 6, "title": "M&A", "points": 20, "topic": "Mergers and debt",
    "chapters": [24, 26],
    "merke": "Som eksemplet sist i forelesning 16 (1:27:59), fulgt av et "
             "aksjebytte med formlene på formelarket · M&A med regning 65 %, denne typen 35 %",
    "body": e6_body, "parts": [e6a, e6b, e6c, e6d, e6e, e6f],
}

SETT = {
    "id": SID,
    "kind": "mock",
    "fane": "pred",
    "nr": 7,
    "label": "Prediksjon 7",
    "minutes": 180,
    "points": 100,
    "format": "6 oppgaver · 100 poeng · ingen flervalg",
    "note": ("Oppgavene som er sannsynlige på eksamen, men som ikke fikk plass i prediksjon 6: to "
             "teorioppgaver og fire regneoppgaver om gjeld, kreditt, en realopsjon og et oppkjøp. "
             "Ta den på tid med penn og papir."),
    "facts": [
        "Prediction exam in Kurbatov's format: 6 exercises, 100 points, 180 minutes, no multiple "
        "choice, calculator and one bilingual dictionary permitted.",
        "Points per exercise: 12 · 12 · 18 · 18 · 20 · 20, as in both of Kurbatov's papers. Two "
        "verbal exercises with sentence budgets, then four computational exercises.",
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
    return c.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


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
assert [e["points"] for e in SETT["exercises"]] == [12, 12, 18, 18, 20, 20]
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
        assert e["points"] == 12 and e.get("solution") and e.get("criteria"), hvor

# nøkkelsetningene sensor ser etter står i kriteriene der de hører hjemme
def krit(n, label=None):
    e = next(x for x in SETT["exercises"] if x["n"] == n)
    o = e if label is None else next(p for p in e["parts"] if p["label"] == label)
    return " ".join(o["criteria"])


assert "if there are good investment opportunities" in krit(2)
assert "forgoes positive-NPV projects" in krit(3, "f") and "wealth transfer" in krit(3, "f")
assert "wealth transfer" in krit(6, "b")
assert "bad times" in krit(4, "f") and "systematic" in krit(4, "f")
assert "D = PV(F) − P" in krit(4, "e")
assert "not systematic" in e5_body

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


KEY3, KEY4, KEY5, KEY6 = f"{SID}:3:", f"{SID}:4:", f"{SID}:5:", f"{SID}:6:"
FELLER = [  # (nøkkel, felt, galt svar)
    # E3
    (KEY3 + "a", N3A_D, D3_UTEN),
    (KEY3 + "a", N3A_D, D3_F_UDISK),
    (KEY3 + "a", N3A_D, F3 / (1 + RF3)),
    (KEY3 + "a", N3A_E, E3_F_UDISK),
    (KEY3 + "a", N3A_E, VUTEN3 - D3),
    (KEY3 + "b", N3B, TAP3_F_UDISK),
    (KEY3 + "b", N3B, TAP3_F_UVEKT),
    (KEY3 + "b", N3B, (1 - P3) * FS3 / (1 + RF3)),
    (KEY3 + "c", N3C, NPV3_F_UDISK),
    (KEY3 + "d", N3D_D, D3P_F_RF),                 # gammel gjeld behandlet som risikofri
    (KEY3 + "d", N3D_D, D3P_F_ALT),
    (KEY3 + "d", N3D_D, D3P_F_UTEN),
    (KEY3 + "d", N3D_D, D3),
    (KEY3 + "d", N3D_DD, D3P_F_RF - D3),
    (KEY3 + "d", N3D_DD, D3P_F_ALT - D3),
    (KEY3 + "d", N3D_DD, (1 - P3) * X3),
    (KEY3 + "d", N3D_DE, E3P - E3),
    (KEY3 + "d", N3D_DE, NPV3),
    (KEY3 + "d", N3D_DE, NPV3 - (D3P_F_RF - D3)),
    (KEY3 + "d", N3D_DE, -DE3),
    (KEY3 + "e", N3E_D, D3S_F_34),
    (KEY3 + "e", N3E_D, D3),
    (KEY3 + "e", N3E_D, D3P),
    (KEY3 + "e", N3E_E, E3S_F_34),
    (KEY3 + "e", N3E_E, E3P),
    (KEY3 + "e", N3E_E, E3 + NPV3),
    # E4
    (KEY4 + "a", N4A_G, PG4_F_T1),
    (KEY4 + "a", N4A_M, PM4_F_T1),
    (KEY4 + "a", N4A_M, PG4),
    (KEY4 + "b", N4B, 100 * Y4),                   # lovet avkastning forvekslet med forventet
    (KEY4 + "b", N4B, 100 * ERET4_F_HALV),
    (KEY4 + "b", N4B, 100 * ERET4_F_DOBBEL),
    (KEY4 + "b", N4B, 100 * RF4),
    (KEY4 + "c", N4C_R, 100 * (1 - RHO4)),         # ρ mot 1 − ρ
    (KEY4 + "c", N4C_R, 100 * RHO4_F_UTEN),
    (KEY4 + "c", N4C_R, 100 * RHO4_F_AAR),
    (KEY4 + "c", N4C_R, 100 * PR4),
    (KEY4 + "c", N4C_C, CDS4_F_OVERLEV),           # 1 − ρ i CDS-prisen
    (KEY4 + "c", N4C_C, CDS4_F_UDISK),
    (KEY4 + "c", N4C_C, CDS4_F_AAR),
    (KEY4 + "c", N4C_C, PR4 / G4),
    (KEY4 + "d", N4D_N, NBOND4),
    (KEY4 + "d", N4D_N, FACE4),
    (KEY4 + "d", N4D_N, 1e6 * NBOND4),
    (KEY4 + "d", N4D_C, NBOND4 * CDS4),
    (KEY4 + "d", N4D_C, FACE4 * CDS4),
    (KEY4 + "d", N4D_C, NCDS4 * CDS4_F_UDISK),
    (KEY4 + "d", N4D_T, FACE4),
    (KEY4 + "d", N4D_T, NBOND4 * PM4),
    (KEY4 + "d", N4D_T, FACE4 + COST4),
    (KEY4 + "e", N4E, PUT4_F_UDISK),
    (KEY4 + "e", N4E, PUT4_F_REELL),
    (KEY4 + "e", N4E, LOSS4),
    (KEY4 + "e", N4E, CDS4),
    # E5
    (KEY5 + "a", N5A_R, 100 * RM5_F_12),           # årsrenten delt på 12
    (KEY5 + "a", N5A_R, 100 * RA5_VIST),           # årsrente brukt som månedsrente
    (KEY5 + "a", N5A_N, NPV5_F_F12),
    (KEY5 + "a", N5A_N, NPV5_F_FAAR),
    (KEY5 + "a", N5A_N, -I5 + 0.5 * PVH5 + 0.5 * PVL5),
    (KEY5 + "a", N5A_N, P5 * PVH5 + (1 - P5) * PVL5),
    (KEY5 + "b", N5B_Q, QUIET5_F_UTENGEB),         # sammenlignet med 0 i stedet for minus gebyret
    (KEY5 + "b", N5B_Q, QUIET5_F_UDISK),
    (KEY5 + "b", N5B_Q, QUIET5_F_BAREGEB),
    (KEY5 + "b", N5B_Q, PVL5),                     # sammenlignet med den negative verdien: aldri utgang
    (KEY5 + "b", N5B_Q, 0.0),
    (KEY5 + "b", N5B_N, NPV5_X_F_UTENGEB),
    (KEY5 + "b", N5B_N, NPV5_X_F_NULL),
    (KEY5 + "b", N5B_N, NPV5_F),
    (KEY5 + "b", N5B_A, NPV5_X),
    (KEY5 + "b", N5B_A, NPV5_X_F_UTENGEB - NPV5_F),
    (KEY5 + "b", N5B_A, NPV5_X_F_NULL - NPV5_F),
    (KEY5 + "c", N5C, 100 * pstar(PVL5)),
    (KEY5 + "c", N5C, 100 * pstar(QUIET5_F_UTENGEB)),
    (KEY5 + "c", N5C, 100 * pstar(0.0)),
    (KEY5 + "c", N5C, 100 * P5),
    (KEY5 + "d", N5D, WAIT5_F_UDISK),
    (KEY5 + "d", N5D, WAIT5_F_EN),
    (KEY5 + "d", N5D, WAIT5_F_UTENP),
    (KEY5 + "d", N5D, WAIT5_F_BAREI),
    (KEY5 + "d", N5D, NPV5_X),
    # E6
    (KEY6 + "a", N6A[0], FA6),
    (KEY6 + "a", N6A[2], FT6),
    (KEY6 + "a", N6A[1], VA6),
    (KEY6 + "a", N6A[3], VT6),
    (KEY6 + "b", N6B_D, DA6 + DT6),
    (KEY6 + "b", N6B_E, EA6 + ET6),
    (KEY6 + "b", N6B_DD, -DD6),
    (KEY6 + "c", N6C_E, EA6 + ET6 + SYN6),
    (KEY6 + "c", N6C_E, EM6),
    (KEY6 + "c", N6C_J, SYN6),
    (KEY6 + "c", N6C_J, EM6S - EM6),
    (KEY6 + "d", N6D_Y, 100 * Y6_F_NA),
    (KEY6 + "d", N6D_Y, 100 * Y6_F_ANTALL),
    (KEY6 + "d", N6D_Y, 100 * ER6),
    (KEY6 + "d", N6D_A, NPVA6_F_S30),
    (KEY6 + "d", N6D_A, NPVT6),
    (KEY6 + "d", N6D_T, NPVT6_F_S30),
    (KEY6 + "d", N6D_T, NPVA6),
    (KEY6 + "e", N6E, ERMAX6_F_UTENN),
    (KEY6 + "e", N6E, ERMAX6_F_SNUDD),
    (KEY6 + "e", N6E, ERMAX6_F_S30),
    (KEY6 + "e", N6E, ER6),
]
# riktige svar med mellomtall rundet til 4 desimaler
PM4_R, G4_R = round(PM4, 2), round(G4, 4)
RHO4_R = round((F4 - PM4_R * G4_R) / LOSS4, 4)
A5_R, DN5_R = round(A5, 4), round(DN5, 4)
QUIET5_R = CL5 * A5_R - K5 * DN5_R
Y6_R = round(Y6, 4)
RIKTIGE = [  # (nøkkel, felt, riktig svar med avrundede mellomtall)
    (KEY3 + "a", N3A_D, round(D3, 2)),
    (KEY3 + "b", N3B, round(TAP3, 2)),
    (KEY3 + "d", N3D_DD, round(D3P, 2) - round(D3, 2)),
    (KEY3 + "d", N3D_DE, round(E3P, 2) - round(E3, 2) - I3),
    (KEY3 + "e", N3E_D, round(D3S, 2)),
    (KEY3 + "e", N3E_E, round(E3S, 2)),
    (KEY4 + "a", N4A_G, round(PG4, 2)),
    (KEY4 + "a", N4A_G, F4 / (1 + RF4 * T4)),              # enkel rente et halvt år: godtas
    (KEY4 + "a", N4A_M, PM4_R),
    (KEY4 + "b", N4B, 100 * ((EPAY4 / PM4_R) ** 2 - 1)),
    (KEY4 + "b", N4B, 100 * ((1 + round(RET6_4, 4)) ** 2 - 1)),
    (KEY4 + "c", N4C_R, 100 * RHO4_R),
    (KEY4 + "c", N4C_R, 100 * (F4 - PM4_R * G4_R) / LOSS4),
    (KEY4 + "c", N4C_C, RHO4_R / G4_R),
    (KEY4 + "c", N4C_C, round(CDS4, 4)),
    (KEY4 + "d", N4D_C, NCDS4 * round(CDS4, 4)),
    (KEY4 + "d", N4D_T, NBOND4 * PM4_R + NCDS4 * round(CDS4, 4)),
    (KEY4 + "d", N4D_T, NBOND4 * round(PG4, 2)),
    (KEY4 + "e", N4E, round(PG4, 2) - PM4_R),
    (KEY4 + "e", N4E, RHO4_R * LOSS4 / G4_R),
    (KEY5 + "a", N5A_R, 100 * round((1 + RA5_VIST) ** (1 / 12) - 1, 4)),
    (KEY5 + "a", N5A_N, -I5 + P5 * PVH5 + (1 - P5) * PVL5),
    (KEY5 + "b", N5B_Q, QUIET5_R),
    (KEY5 + "b", N5B_Q, CL5 * round(A5, 2) - K5 * round(DN5, 2)),
    (KEY5 + "b", N5B_N, -I5 + P5 * PVH5 + (1 - P5) * QUIET5_R),
    (KEY5 + "b", N5B_A, (1 - P5) * (QUIET5_R - PVL5)),
    (KEY5 + "c", N5C, 100 * pstar(QUIET5_R)),
    (KEY5 + "c", N5C, 100 * round(pstar(QUIET5_R), 4)),
    (KEY5 + "d", N5D, P5 * (PVH5 - I5) * round(DM5, 4)),
    (KEY5 + "d", N5D, P5 * (PVH5 - I5) / (1 + RA5_VIST) ** 0.5),
    (KEY6 + "d", N6D_Y, 100 * Y6_R),
    (KEY6 + "d", N6D_A, (1 - Y6_R) * (A6 + T6 + S6) - A6),
    (KEY6 + "d", N6D_T, Y6_R * (A6 + T6 + S6) - T6),
    (KEY6 + "e", N6E, round((T6 + S6) / A6, 4) * round(NA6 / NT6, 4)),
]
for k, navn, v in FELLER:
    if godtas(k, navn, v):
        feil.append(f"{k} {navn}: fellen {v:.4f} godtas")
for k, navn, v in RIKTIGE:
    if not godtas(k, navn, v):
        feil.append(f"{k} {navn}: riktig svar {v:.4f} avvises")
# hovedfellene skal ligge godt utenfor
assert abs((1 - RHO4) - RHO4) > 0.5
assert abs(D3P_F_RF - D3P) / D3P > 0.03
assert abs(NPV5_X_F_UTENGEB - NPV5_X) / NPV5_X > 0.03
assert abs(RM5_F_12 - RM5) / RM5 > 0.02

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

# merke og topic navngir ikke mekanismen oppgaven spør etter
for e in SETT["exercises"]:
    for ord_ in ("overheng", "overhang", "coinsurance", "formuesoverføring", "wealth transfer",
                 "put", "kortsikt", "myop", "signal", "diversif", "sunk"):
        if re.search(r"\b" + ord_, (e["merke"] + " " + e["topic"] + " " + e["title"]).lower()):
            feil.append(f"E{e['n']}: «{ord_}» i merke, topic eller tittel")
for ord_ in ("overheng", "coinsurance", "formuesoverføring", "put", "signal"):
    if re.search(r"\b" + ord_, (SETT["note"] + " " + " ".join(SETT["facts"])).lower()):
        feil.append(f"sett: «{ord_}» i note eller facts")

# feltnavnene røper ikke retningen (mk-spek, lærdommer)
for k, d in SVAR.items():
    for t in d.get("tall", []):
        if (re.search(r"\b(gain|loss|saving|benefit|fall|rise)\b",
                      re.sub(r"\((negative for a fall|negative if below zero|as a positive amount)\)", "", t["navn"]), re.I)
                and "(+) or" not in t["navn"]):
            feil.append(f"{k}: feltnavnet «{t['navn']}» røper retningen")

# ingen to felt i samme oppgave med samme verdi (et senere felt skal ikke være gratis)
for e in SETT["exercises"]:
    sett_verdier = []
    for p in e.get("parts", []):
        for t in SVAR[f"{SID}:{e['n']}:{p['label']}"].get("tall", []):
            sett_verdier.append((p["label"], t["navn"], t["verdi"]))
    for i, (l1, n1, v1) in enumerate(sett_verdier):
        for l2, n2, v2 in sett_verdier[i + 1:]:
            if abs(v1 - v2) <= 1e-6 * max(1, abs(v1)):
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
assert 40 <= lev <= 52, lev
assert 1400 <= ord_ <= 1650, ord_

json.dump(SETT, open(UT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(SVAR, open(UT_SVAR, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print(f"Skrev {UT} og {UT_SVAR}")
print(f"Ord i oppgaveteksten: {ord_}, leveranser: {lev}, svar-oppføringer: {len(SVAR)}")
print(f"E3: D {D3:.4f}, E {E3:.4f}, brannsalgstap {TAP3:.4f}, NPV {NPV3:.4f}, D med enhet {D3P:.4f} "
      f"(ΔD {DD3:+.4f}, ΔE {DE3:+.4f}), banklån: D {D3S:.4f}, E {E3S:.4f} "
      f"(felle risikofri gjeld {D3P_F_RF:.4f})")
print(f"E4: P_stat {PG4:.4f}, P_M {PM4:.4f}, forventet avkastning {100 * ERET4:.4f} %, "
      f"ρ {RHO4:.6f}, CDS {CDS4:.6f}, kontrakter {NCDS4:.1f} mill., kostnad {COST4:.4f}, "
      f"sum {TOT4:.4f}, put {PUT4:.4f}")
print(f"E5: r_m {100 * RM5:.4f} %, NPV forpliktet {NPV5_F:.1f}, stille tilstand {QUIET5:.1f}, "
      f"NPV med rett {NPV5_X:.1f}, tillegg {ADD5:.1f}, p* {100 * PSTAR5:.4f} %, vente {WAIT5:.1f}")
print(f"E6: D_A {DA6:.2f}, E_A {EA6:.2f}, D_T {DT6:.2f}, E_T {ET6:.2f}, fusjonert D {DM6:.1f}, "
      f"E {EM6:.2f}, ΔD {DD6:+.2f}, E med synergier {EM6S:.2f}, S {JOINT6:.2f}, y {Y6:.6f}, "
      f"NPV_A {NPVA6:.4f}, NPV_T {NPVT6:.4f}, ER maks {ERMAX6:.6f}")
