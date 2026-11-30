"""Prediksjon 4 for FIE402: ny runde på det som gikk galt i prediksjon 2.

Kjør fra hvor som helst:  python3 -I fag/fie402/_pred/pred4_regn.py

Oppdraget står i docs/fie402-prediksjon-spek.md («Pred3 og videre»). Seks oppgaver,
12 · 12 · 18 · 18 · 20 · 20 poeng, 180 minutter (samme fordeling som pred2):

- E1 (12) NY RUNDE på forklaringer med mekanisme (pred2 E1 og E2): governance med ny vinkel,
  styret (sammensetning, CEO som styreleder, størrelse og travle styremedlemmer, nominasjon).
  Fire spørsmål à 3 poeng: et navn alene gir høyst 1, resten krever mekanismen og konsekvensen.
- E2 (12) NY RUNDE på forklaringer med mekanisme: kapitalkostnad for et prosjekt med annen
  risiko enn firmaet (forelesning 9, 40:30). To forslag fra finansdirektøren som skal
  forklares som feil, og en anbefaling som må begrunnes trinn for trinn (4 poeng hver).
- E3 (18) Risikovalg med brannsalg (opptak 04, 55:53 og opptak 18, 28:00): obligasjon utstedt
  for å betale utbytte, bytte til en verre plan etter salget, dekomponering av obligasjonens tap,
  aksjonærenes samlede verdi med og uten lånebetingelse, hale om hvem som betaler på forhånd.
- E4 (18) Emisjon når ledelsen vet mer (PS2 E1, opptak 10): to typer, pooling-pris, nye aksjer,
  hvem som vil utstede, separerende utfall og kursfall ved kunngjøringen. Halen er en ny runde
  på begrunnelsen for hakkeordenen (pred2 E2).
- E5 (20) NY RUNDE på risikonøytral mot reell sannsynlighet (pred2 E5 e): gjeld og egenkapital
  som opsjoner på eiendelene (Merton i to tilstander), ρ fra eiendelene, put og paritet, lovet
  rente, forventet avkastning med analytikernes sannsynlighet og dekomponering av
  kredittspreaden, hale om hvorfor ρ er høyere og hvorfor en sikret posisjon prises med ρ.
- E6 (20) Budkamp der bud avhenger av alternativene (bank D, forelesning 16, 1:25:55):
  makspris uten og med rivaler, åpen auksjon, endring for vinner og mål, samlet endring, hale.

Skriptet regner hvert tall, asserter sjekkene (også at hver kjent felle faller utenfor
toleransen og at riktige svar med avrundede mellomtall faller innenfor) og skriver pred4.json og
pred4_svar.json i samme mappe. Er noe galt, skrives ingenting.
"""
import json
import os
import re
import sys

HER = os.path.dirname(os.path.abspath(__file__))
UT = os.path.join(HER, "pred4.json")
UT_SVAR = os.path.join(HER, "pred4_svar.json")
SID = "pred4"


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
# feltnavn med fortegnsregel
N3C_D = "Change in the value of the bond (negative for a fall)"
N3C_V = "Change in the value of the assets without debt (negative for a fall)"
N3C_B = "Present value of expected fire-sale losses (as a positive amount)"
N4C_G = "Change in the existing shareholders' value, good firm (negative for a fall)"
N4C_B = "Change in the existing shareholders' value, bad firm (negative for a fall)"
N6C_V = "Change in the winner's value (negative for a fall)"
N6C_D = "Change in the value of Delmar's shareholders (negative for a fall)"


def svar(n, label, d):
    SVAR[f"{SID}:{n}:{label}"] = d


# ================================================================== E3: risikovalg med brannsalg
RF3 = 0.04
PS, PW = 0.55, 0.45                      # sterk og svak økonomi
A_S, A_W = 200.0, 130.0                  # dagens plan
B_S, B_W = 216.0, 105.0                  # den nye planen
F3 = 120.0                               # pålydende
REC = 0.60                               # andel obligasjonseierne får ved brannsalg
assert A_W >= F3 > B_W                   # dagens plan misligholder aldri, den nye i svak tilstand
EA = PS * A_S + PW * A_W
EB = PS * B_S + PW * B_W
assert EB < EA                           # den nye planen har lavere forventet verdi
VA = EA / (1 + RF3)                      # eiendelene uten gjeld, dagens plan
VB = EB / (1 + RF3)
DV3 = VB - VA                            # endringen uten gjeld
D_A = F3 / (1 + RF3)                     # risikofri under dagens plan
E_A = (PS * (A_S - F3) + PW * (A_W - F3)) / (1 + RF3)
assert near(D_A + E_A, VA)
REC_W = REC * B_W
TAP_W = B_W - REC_W
D_B = (PS * F3 + PW * REC_W) / (1 + RF3)
E_B = PS * (B_S - F3) / (1 + RF3)
assert E_B > E_A                         # CEO bytter
DD3 = D_B - D_A                          # endringen i obligasjonens verdi
DE3 = E_B - E_A                          # aksjonærenes gevinst
BRANN = PW * TAP_W / (1 + RF3)           # nåverdien av forventet brannsalgstap
assert near(DD3, -DE3 + DV3 - BRANN)     # dekomponeringen går opp
assert near(D_B + E_B, VB - BRANN)
TOT_UTEN = D_B + E_B                     # utbytte + egenkapital når obligasjonen prises riktig
TOT_MED = D_A + E_A                      # med lånebetingelse
assert near(TOT_MED - TOT_UTEN, BRANN - DV3)
assert near(TOT_MED, VA)
# feller
D_B_FELLE_UTENBRANN = (PS * F3 + PW * B_W) / (1 + RF3)
D_B_FELLE_UDISK = PS * F3 + PW * REC_W
D_B_FELLE_FACE = (PS * F3 + PW * REC * F3) / (1 + RF3)   # 60 % av pålydende
E_B_FELLE_UDISK = PS * (B_S - F3)
E_A_FELLE_UDISK = PS * (A_S - F3) + PW * (A_W - F3)
E_A_FELLE_STERK = PS * (A_S - F3) / (1 + RF3)
BRANN_FELLE_UDISK = PW * TAP_W
BRANN_FELLE_REC = PW * REC_W / (1 + RF3)
TOT_FELLE_NAIV = D_A + E_B               # obligasjonen solgt til dagens plan, så bytte
assert abs(abs(DD3) - BRANN_FELLE_REC) / abs(DD3) > 0.05   # ingen tilfeldig likhet

# ================================================================== E4: emisjon når ledelsen vet mer
N4 = 20.0                                # millioner aksjer
VG4, VB4, Q4 = 900.0, 400.0, 0.35        # gode og dårlige eiendeler, sannsynlighet for god
I4, PV4 = 150.0, 190.0                   # investering og verdien av prosjektet
NPV4 = PV4 - I4
EV4 = Q4 * VG4 + (1 - Q4) * VB4
P0_4 = EV4 / N4
# pooling: (N + n)P = EV + PV, nP = I
P_POOL = (EV4 + PV4 - I4) / N4
N_POOL = I4 / P_POOL
assert near((N4 + N_POOL) * P_POOL, EV4 + PV4)
ANDEL = N4 / (N4 + N_POOL)
DG = ANDEL * (VG4 + PV4) - VG4           # endring for eksisterende aksjonærer, god
DB = ANDEL * (VB4 + PV4) - VB4           # endring for eksisterende aksjonærer, dårlig
assert DG < 0 < DB                       # god vil ikke utstede: pooling er ikke en likevekt
assert near(Q4 * DG + (1 - Q4) * DB, NPV4)   # nye investorer går i null i snitt
OVERF_G = (1 - ANDEL) * (VG4 + PV4) - I4  # det den gode gir bort til de nye
assert near(DG, NPV4 - OVERF_G)
# separerende: bare dårlig utsteder
P_SEP = (VB4 + PV4 - I4) / N4
N_SEP = I4 / P_SEP
assert near((N4 + N_SEP) * P_SEP, VB4 + PV4)
REAK = P_SEP / P0_4 - 1
# sjekk at ingen vil avvike
G_AVVIK = N4 / (N4 + N_SEP) * (VG4 + PV4)
assert G_AVVIK < VG4                     # god vil ikke utstede til P_SEP
assert N4 * P_SEP > VB4                  # dårlig vil utstede
TAPT4 = Q4 * NPV4
# feller
N_POOL_FELLE = I4 / P0_4
P_POOL_FELLE = (EV4 + I4) / (N4 + I4 / P0_4)   # prosjektet glemt
DG_FELLE_MARKED = N4 * P_POOL - EV4             # markedets syn: alle vinner NPV
P_SEP_FELLE = VB4 / N4
P_SEP_FELLE2 = (VB4 + PV4) / N4
REAK_FELLE = P_SEP / P_POOL - 1

# ================================================================== E5: gjeld og egenkapital som opsjoner
RF5 = 0.04
V0, VU5, VD5 = 620.0, 700.0, 380.0
F5 = 470.0
PD_REELL = 0.08
assert VD5 < F5 < VU5
RHO = ((1 + RF5) * V0 - VD5) / (VU5 - VD5)   # høy tilstand
RHO_D = 1 - RHO
assert 0 < RHO < 1 and RHO_D > PD_REELL
PVF = F5 / (1 + RF5)
EH = VU5 - F5                                # aksjonærene i høy tilstand
D0 = (RHO * F5 + RHO_D * VD5) / (1 + RF5)
E0 = RHO * EH / (1 + RF5)
assert near(D0 + E0, V0)
PUT = RHO_D * (F5 - VD5) / (1 + RF5)
CALL = E0
assert near(D0, PVF - PUT)
assert near(CALL - PUT, V0 - PVF)            # put-call-paritet
Y5 = F5 / D0 - 1
SPREAD = Y5 - RF5
EPAY = (1 - PD_REELL) * F5 + PD_REELL * VD5
RD5 = EPAY / D0 - 1
EL5 = Y5 - RD5                               # forventet tap
RP5 = RD5 - RF5                              # risikopremie
assert near(EL5, PD_REELL * (F5 - VD5) / D0)
assert near(EL5 + RP5, SPREAD)
assert RP5 > 0 and EL5 > 0
EV5 = (1 - PD_REELL) * VU5 + PD_REELL * VD5
RA5 = EV5 / V0 - 1                           # forventet avkastning på eiendelene
RE5 = (1 - PD_REELL) * EH / E0 - 1
assert RA5 < 0.10 and RE5 < 0.20             # realistisk
assert near((D0 + PUT) * (1 + RF5), F5)      # sikret posisjon er risikofri
# feller
RHO_FELLE_UDISK = (V0 - VD5) / (VU5 - VD5)
D0_FELLE_REELL = EPAY / (1 + RF5)
E0_FELLE_REELL = (1 - PD_REELL) * EH / (1 + RF5)
PUT_FELLE_UDISK = RHO_D * (F5 - VD5)
PUT_FELLE_REELL = PD_REELL * (F5 - VD5) / (1 + RF5)
Y5_FELLE = (F5 - D0) / F5
EL5_FELLE_LGD = PD_REELL * (F5 - VD5) / F5
# avrundede mellomtall
RHO_RUND = round(RHO, 4)
D0_RUND = round(D0, 2)

# ================================================================== E6: budkamp
VAL6 = {"Aurel": 400.0, "Brisk": 350.0, "Corsa": 300.0}
T6 = 120.0                               # Delmar
SYN = {"Aurel": 40.0, "Brisk": 45.0, "Corsa": 30.0}
FALL = {"Aurel": 10.0, "Brisk": 2.0, "Corsa": 30.0}
BUDG = ["Aurel", "Brisk", "Corsa"]
MAX_ALENE = {b: T6 + SYN[b] for b in BUDG}
MAX_RIVAL = {b: T6 + SYN[b] + FALL[b] for b in BUDG}
rang = sorted(BUDG, key=lambda b: MAX_RIVAL[b], reverse=True)
VINNER, NEST = rang[0], rang[1]
assert VINNER == "Corsa" and NEST == "Aurel"
assert max(SYN, key=SYN.get) == "Brisk"           # største synergi vinner ikke
assert max(MAX_ALENE, key=MAX_ALENE.get) == "Brisk"
PRIS6 = MAX_RIVAL[NEST]                           # åpen auksjon: litt over nest høyeste
assert MAX_RIVAL[rang[2]] < PRIS6 and PRIS6 - MAX_RIVAL[rang[2]] > 0.015 * PRIS6
D_VINNER = SYN[VINNER] + T6 - PRIS6               # mot i dag
D_VINNER_ALT = D_VINNER + FALL[VINNER]            # mot at en rival kjøper
assert D_VINNER < 0 < D_VINNER_ALT
D_MAAL = PRIS6 - T6
D_TAP = {b: -FALL[b] for b in BUDG if b != VINNER}
D_TOT = D_VINNER + D_MAAL + sum(D_TAP.values())
assert near(D_TOT, SYN[VINNER] - sum(FALL[b] for b in BUDG if b != VINNER))
D_TOT_BRISK = SYN["Brisk"] - FALL["Aurel"] - FALL["Corsa"]
assert D_TOT_BRISK < D_TOT
# Aurel ville vunnet til Brisks makspris om Corsa ikke var med
ALT_PRIS = MAX_RIVAL["Brisk"]

# ================================================================== tekstene
# ---------------------------------------------------------------- E1
e1 = {
    "n": 1,
    "title": "Governance",
    "points": 12,
    "topic": "Corporate governance",
    "chapters": [27],
    "merke": "Ny runde: forklaringer med mekanisme fra prediksjon 2 · ny vinkel: styret · "
             "governance som teori 90 %, denne vinkelen 15 %",
    "body": P(
        "Quillon Medical Inc., a widely held US-listed maker of hospital equipment, has a "
        "board of 16 chaired by the CEO. Four directors are current or former "
        "executives, three are old friends of the CEO and five others each sit on at least six "
        "other boards. A committee chaired by a friend of the CEO proposes new directors and the "
        "ballot lists only the board's candidates. Last year the board approved, after one short "
        "meeting, an acquisition that cut Quillon's market value by 15%.",
        "Answer in 2–3 sentences each (3 points each). Explain how each feature changes what "
        "the directors do and what it means for the shareholders.",
    ) + (
        "<ol><li>Why does this mix of directors, with the CEO as chair, monitor the CEO "
        "poorly?</li>"
        "<li>Why can 16 directors, many of them busy, monitor less well than a smaller board? "
        "What does a board that is too small cost?</li>"
        "<li>A shareholder proposes a board with no executives, the CEO included. Give one "
        "argument against going that far.</li>"
        "<li>Propose one change in how directors are nominated or elected and explain why it "
        "would make the board more independent.</li></ol>"
    ),
    "solution": P(
        "<b>Model answer (2–3 sentences per question).</b>",
        "<b>1. CEO as chair and a board of insiders and friends.</b> The chair sets the agenda "
        "and decides what information reaches the board, so as chair the CEO is in charge of "
        "monitoring the CEO (recording 17, 40:44 to 41:22). Executives owe their careers to the "
        "CEO and friends have personal ties, so neither group will challenge the CEO's proposals "
        "or vote to replace the CEO; such a captive board waves through decisions like the "
        "acquisition instead of testing whether they create value; the shareholders bear "
        "the 15% loss (recording 17, 32:40 to 32:58).",
        "<b>2. A large board of busy directors.</b> On a board of 16 each director's effort "
        "makes little difference and the work is shared by many, so directors free-ride on "
        "each other and nobody digs into the CEO's plans; directors who sit on six or more other "
        "boards also have little time and attention left for Quillon (recording 17, 33:50 to "
        "34:38). A board that is too small lacks the capacity and the range of expertise to "
        "cover everything, so something around 7 to 11 directors is a reasonable middle "
        "(recording 17, 34:20 to 34:58).",
        "<b>3. Against removing every executive.</b> Executives bring firm-specific "
        "information that outside directors otherwise get only through the CEO, so a board "
        "with no insiders depends even more on the CEO's version of events and advises less "
        "well. A CEO seat on the board is not a problem in itself, since it keeps the CEO "
        "involved in the board's work; the red flag is the CEO as chair (recording 17, 40:34 "
        "to 40:55), so splitting the two roles keeps the information but removes the control.",
        "<b>4. A change in nomination.</b> Let the largest shareholders nominate directors, "
        "through a nomination committee of large owners, as in Norway and Sweden, or through "
        "proxy access in the bylaws that puts shareholders' candidates on the ballot "
        "(recording 17, 26:49 to 27:14 and 30:34 to 31:13). Directors then owe their seat to "
        "the owners rather than to the CEO, so they are more willing to challenge the CEO and "
        "to vote down value-destroying proposals like the acquisition.",
        "<b>Also accepted.</b> For 1: the CEO's influence over the directors' own pay and "
        "re-election; the acquisition as empire building that an independent board would have "
        "stopped. For 2: a larger board can work with strong committees, but then the committees "
        "need independent members with time. For 3: independent directors can lack industry "
        "knowledge; a mix of insiders and a majority of independent directors. For 4: an "
        "independent chair of the nominating committee; majority voting in director "
        "elections; a limit on the number of other boards a director may sit on; requiring "
        "directors to hold Quillon shares.",
    ),
    "criteria": [
        "3 points per question, graded separately: 1 for the claim and 2 for the mechanism "
        "(what the feature makes the directors do or not do) and its consequence for Quillon's "
        "shareholders. A label alone («CEO duality», «captive board», «free riding», «busy "
        "directors», «more independence») earns at most 1.",
        "Question 1: the CEO as chair controls the agenda and the information, so the CEO "
        "monitors the CEO; executives and friends depend on or are tied to the CEO and will not "
        "challenge or replace the CEO. The consequence (value-destroying decisions such as the "
        "acquisition are approved, a poor CEO stays) is needed for full marks.",
        "Question 2: free riding on a large board or the limited time of busy directors, with "
        "the consequence, plus the cost of a board that is too small (too little capacity). "
        "Without the cost of a small board, at most 2. «A smaller board works better» alone is "
        "not accepted; about 7 to 11 directors is.",
        "Question 3: insiders' information and advice, with why it matters (outside directors "
        "otherwise rely on the CEO for information). Saying that the problem is the CEO as "
        "chair, not the CEO as a director, gives full marks when the mechanism is explained.",
        "Question 4: a concrete change in nomination or election (a nomination committee of "
        "large shareholders, proxy access in the bylaws, an independent nominating committee) "
        "with the mechanism: directors owe their seat to the owners, not to the CEO, so they "
        "monitor. «Appoint independent directors» without saying how earns 1.",
        "Each answer is 2–3 sentences. Length is not rewarded.",
    ],
}
svar(1, "", {"type": "tekst"})

# ---------------------------------------------------------------- E2
e2 = {
    "n": 2,
    "title": "Cost of Capital",
    "points": 12,
    "topic": "Cost of capital",
    "chapters": [3, 4, 17],
    "merke": "Ny runde: forklaringer med mekanisme fra prediksjon 2 · verdsetting som "
             "teorioppgave, fra forelesning 9 (40:30) · verdsetting 90 %",
    "body": P(
        "Fenmark Water plc is a UK-listed water utility with stable, regulated cash flows and "
        "a low equity beta. Its after-tax WACC is 5.5%. Fenmark plans to build and run data "
        "centres, whose demand moves much more with the economy than demand for water does. "
        "Listed data-centre firms have higher equity betas and more debt than Fenmark. The CFO "
        "makes two proposals:",
    ) + (
        "<ol><li>Value the data centres with Fenmark's WACC of 5.5%, “since that is the "
        "return our investors require”.</li>"
        "<li>Finance the data centres entirely with a bank loan at 4.5% and discount their "
        "cash flows at 4.5%, “since that is what the money costs us”.</li></ol>"
    ) + P(
        "Explain what is wrong with each proposal. Then recommend how Fenmark should set the "
        "discount rate for the data centres, with a reason for each step (4 points each; 2–3 "
        "sentences per proposal, 3–4 for the recommendation).",
    ),
    "solution": P(
        "<b>Model answer.</b>",
        "<b>Proposal 1.</b> A discount rate is the return investors require on investments "
        "with the same risk as the cash flows being valued, not the return on the firm as a "
        "whole. Fenmark's 5.5% reflects the low systematic risk of its water assets, while the "
        "data centres are a different, riskier business (recording 09, 40:38 to 41:12), so 5.5% "
        "is too low and overstates their NPV. A firm that uses one WACC for everything accepts "
        "risky projects with a negative NPV and turns down safe ones with a positive NPV; over time "
        "its risk and cost of capital drift upwards.",
        "<b>Proposal 2.</b> The cost of capital depends on the risk of the project's cash flows, "
        "not on where the money comes from. Borrowing does not make the data centres safer: it "
        "moves the risk to the equity, whose required return rises with leverage (MM II; "
        "recording 02, 57:26 to 58:04), so the overall cost stays at the unlevered cost of "
        "capital r<sub>U</sub> in a perfect market. The 4.5% is the return on the bank's safe "
        "claim; the only gain from the loan is the interest tax shield, which belongs in "
        "r<sub>wacc</sub> or in APV, so discounting at 4.5% greatly overstates the value.",
        "<b>Recommendation.</b> Take listed data-centre firms as comparables. Their equity "
        "betas include their own leverage, which raises the equity beta without changing the "
        "risk of the assets, so unlever each with its own weights: β<sub>U</sub> = "
        "(E/V)β<sub>E</sub> + (D/V)β<sub>D</sub> and average them; then r<sub>U</sub> = "
        "r<sub>f</sub> + β<sub>U</sub>(E[R<sub>M</sub>] − r<sub>f</sub>). If Fenmark keeps a "
        "constant debt-to-value ratio for the data centres, relever at that ratio, "
        "r<sub>E</sub> = r<sub>U</sub> + (D/E)(r<sub>U</sub> − r<sub>D</sub>) and discount "
        "their free cash flows at r<sub>wacc</sub> = (E/V)r<sub>E</sub> + "
        "(D/V)r<sub>D</sub>(1 − τ<sub>c</sub>); or use APV, free cash flows at r<sub>U</sub> "
        "plus the present value of the tax shield (recording 09, 41:39 to 44:41 and 47:37 to "
        "52:12). The WACC route needs a constant debt-to-value ratio; with a fixed loan, APV is "
        "the method.",
        "<b>Also accepted.</b> For 1: the WACC is right only for projects as risky as the firm's "
        "existing assets. For 2: the loan is also backed by Fenmark's water assets, so its 4.5% "
        "says little about the data centres; “debt is cheaper” ignores the higher cost of "
        "equity. For the recommendation: one comparable instead of several; unlevering with "
        "returns (r<sub>U</sub> = (E/V)r<sub>E</sub> + (D/V)r<sub>D</sub>) instead of betas.",
    ),
    "criteria": [
        "4 points per part: 1 for the claim and 3 for the mechanism and its consequence. A label "
        "alone (“different risk”, “MM”, “use comparables”) earns at most 1.",
        "Proposal 1: the rate must reflect the risk of the project's cash flows, not the "
        "firm's average risk (1); the data centres' asset risk is higher than the water "
        "business's, so 5.5% is too low and the NPV is overstated (2); consequence for "
        "decisions: risky negative-NPV projects are accepted and the firm's risk drifts up (1).",
        "Proposal 2: the source of the money does not change the risk of the cash flows (1); "
        "more debt makes the equity riskier and raises r<sub>E</sub>, so the overall cost is not "
        "4.5% (MM II) (2); the only gain from debt is the tax shield, which belongs in "
        "r<sub>wacc</sub> or APV (1).",
        "Recommendation: comparable data-centre firms (1); unlever because their equity betas "
        "include their own leverage, which does not change asset risk (1); r<sub>U</sub> from "
        "the CAPM, then relever at Fenmark's debt-to-value ratio for the project to "
        "r<sub>wacc</sub>, or APV with r<sub>U</sub> (1); the reason the WACC route needs a "
        "constant debt-to-value ratio, or which rate goes with which method (1).",
        "Each part keeps to its sentence budget. Length is not rewarded.",
    ],
}
svar(2, "", {"type": "tekst"})

# ---------------------------------------------------------------- E3
e3_body = P(
    "Kilbride Cement plc has no debt. Investors are risk-neutral and the risk-free rate is "
    f"{pc(RF3, 0)}. At t = 1 the economy is strong (probability {pc(PS, 0)}) or weak "
    f"({pc(PW, 0)}). Under the current plan Kilbride's assets will then be worth "
    f"£{f(A_S, 0)} million (strong) or £{f(A_W, 0)} million (weak). Apart from the dividend "
    "below, nothing is paid out before t = 1.",
    f"Today Kilbride issues a one-year zero-coupon bond with face value £{f(F3, 0)} million "
    "and pays the proceeds to its shareholders as a dividend. If it cannot repay in full, it "
    "defaults: the assets are sold in a fire sale and the bondholders receive "
    f"{pc(REC, 0)} of the assets' value at t = 1.",
    "Once the bond is sold, the CEO, acting for the shareholders, can switch at no cost to a "
    f"new plan with assets worth £{f(B_S, 0)} million (strong) or £{f(B_W, 0)} million (weak) "
    "at t = 1.",
)

e3a = {
    "label": "a", "points": 3,
    "body": P("If the bondholders expect the current plan, what do they pay for the bond? "
              "What is the equity worth after the dividend?"),
    "solution": P(
        f"<b>Payoffs.</b> Strong economy: the assets are worth {f(A_S, 0)}, the bond is repaid "
        f"{f(F3, 0)} and the equity gets {f(A_S - F3, 0)}. Weak economy: {f(A_W, 0)} ≥ "
        f"{f(F3, 0)}, so the bond is repaid again and the equity gets {f(A_W - F3, 0)}. Under the "
        "current plan the bond is risk-free.",
        f"<b>Values.</b> Bond = {f(F3, 0)}/{1 + RF3:.2f} = <b>£{f(D_A)} million</b>. Equity = "
        f"({PS:.2f} × {f(A_S - F3, 0)} + {PW:.2f} × {f(A_W - F3, 0)})/{1 + RF3:.2f} = "
        f"{f(E_A_FELLE_UDISK, 1)}/{1 + RF3:.2f} = <b>£{f(E_A)} million</b>.",
        f"<b>Check.</b> {f(D_A)} + {f(E_A)} = {f(VA)} = ({PS:.2f} × {f(A_S, 0)} + {PW:.2f} × "
        f"{f(A_W, 0)})/{1 + RF3:.2f}, the value of the assets.",
    ),
    "criteria": [
        f"Bond: risk-free under the current plan, {f(F3, 0)}/{1 + RF3:.2f} = {f(D_A)} "
        "(1.5 points).",
        f"Equity: expected payoff {f(E_A_FELLE_UDISK, 1)} discounted at {pc(RF3, 0)}, "
        f"{f(E_A)} (1.5 points).",
        f"Not discounting ({f(F3, 0)} and {f(E_A_FELLE_UDISK, 1)}) or leaving out the weak "
        f"state for the equity ({f(E_A_FELLE_STERK)}) is the error.",
    ],
}
svar(3, "a", {"type": "tall", "tall": [
    tall("Price of the bond", D_A, "£ m"),
    tall("Value of the equity", E_A, "£ m"),
]})

e3b = {
    "label": "b", "points": 4,
    "body": P("The bond has been sold at that price. What are the bond and the equity worth if "
              "Kilbride switches? Will the CEO switch?"),
    "solution": P(
        f"<b>Payoffs after the switch.</b> Strong economy: {f(B_S, 0)} ≥ {f(F3, 0)}, the bond "
        f"gets {f(F3, 0)} and the equity {f(B_S - F3, 0)}. Weak economy: {f(B_W, 0)} &lt; "
        f"{f(F3, 0)}, so Kilbride defaults; the assets are sold for {REC:.2f} × {f(B_W, 0)} = "
        f"{f(REC_W, 2)}, all to the bondholders; the equity gets 0.",
        f"<b>Values.</b> Bond = ({PS:.2f} × {f(F3, 0)} + {PW:.2f} × {f(REC_W, 2)})/"
        f"{1 + RF3:.2f} = {f(D_B_FELLE_UDISK, 2)}/{1 + RF3:.2f} = <b>£{f(D_B)} million</b>. "
        f"Equity = {PS:.2f} × {f(B_S - F3, 0)}/{1 + RF3:.2f} = <b>£{f(E_B)} million</b>.",
        f"<b>Decision.</b> The equity rises from {f(E_A)} to {f(E_B)}, so the CEO, acting for "
        f"the shareholders, <b>switches</b>, although the new plan has a lower expected value "
        f"of the assets ({f(EB, 2)} against {f(EA, 2)}). The shareholders gain "
        f"{f(B_S - A_S, 0)} in the strong economy and lose only {f(A_W - F3, 0)} in the weak "
        "one, because with limited liability the bondholders bear every loss below "
        f"{f(F3, 0)}.",
    ),
    "criteria": [
        f"Payoffs after the switch with the fire sale in the weak state: {REC:.2f} × "
        f"{f(B_W, 0)} = {f(REC_W, 2)} to the bondholders, 0 to the equity (1 point).",
        f"Bond {f(D_B)} and equity {f(E_B)} (1 point each).",
        "The CEO switches because the equity is worth more (1 point).",
        f"Giving the bondholders the full {f(B_W, 0)} in the weak state (no fire sale) gives "
        f"{f(D_B_FELLE_UTENBRANN)} and loses the first point.",
    ],
}
svar(3, "b", {"type": "blandet", "tall": [
    tall("Value of the bond after the switch", D_B, "£ m"),
    tall("Value of the equity after the switch", E_B, "£ m"),
], "tallPoeng": 3, "tekstLedd": "Will the CEO switch?",
    "merknad": f"Fellen uten brannsalg ({D_B_FELLE_UTENBRANN:.4f}) og udiskontert "
               f"({D_B_FELLE_UDISK:.4f}, {E_B_FELLE_UDISK:.4f}) faller utenfor."})

e3c = {
    "label": "c", "points": 4,
    "body": P("If Kilbride switches, how much does the bond's value change from (a)? Split it "
              "into the change in the equity value, the change in the assets' value without debt "
              "and the present value of expected fire-sale losses."),
    "solution": P(
        f"<b>Bond.</b> {f(D_B)} − {f(D_A)} = <b>{f(DD3)}</b> (£ million).",
        f"<b>Equity.</b> {f(E_B)} − {f(E_A)} = {sg(DE3)}: a wealth transfer from "
        "the bondholders.",
        f"<b>Assets without debt.</b> ({f(EB, 2)} − {f(EA, 2)})/{1 + RF3:.2f} = <b>{f(DV3)}</b>: "
        "the new plan is worse in expectation.",
        f"<b>Fire-sale losses.</b> In the weak economy the fire sale destroys {f(B_W, 0)} − "
        f"{f(REC_W, 2)} = {f(TAP_W, 2)}, so the present value is {PW:.2f} × {f(TAP_W, 2)}/"
        f"{1 + RF3:.2f} = <b>£{f(BRANN)} million</b>. Under the current plan Kilbride never "
        "defaults, so this cost is zero there.",
        f"<b>Check.</b> {f(DD3)} = −{f(DE3)} − {f(-DV3)} − {f(BRANN)}. The bondholders pay for the "
        f"transfer and for the whole loss of value, {f(-DV3 + BRANN)} = {f(-DV3)} + {f(BRANN)}.",
    ),
    "criteria": [
        f"Change in the bond: {f(DD3)} (1 point).",
        f"Shareholders' gain {sg(DE3)} as a transfer (1 point) and the change in the assets "
        f"{f(DV3)} (1 point).",
        f"Fire-sale losses {PW:.2f} × {f(TAP_W, 2)}/{1 + RF3:.2f} = {f(BRANN)} and the three "
        "parts add up to the change in the bond (1 point).",
        f"Using what the bondholders recover ({f(BRANN_FELLE_REC)}) instead of what is lost, or "
        f"not discounting ({f(BRANN_FELLE_UDISK)}), is the error.",
    ],
}
svar(3, "c", {"type": "tall", "tall": [
    tall(N3C_D, DD3, "£ m"),
    tall(N3C_V, DV3, "£ m", abs=0.03),
    tall(N3C_B, BRANN, "£ m", alt=[-BRANN]),
], "merknad": "Fortegnet teller for endringene. Toleransen for eiendelene er 0,03 (1 % av endringen "
              "er for lite til avrunding av de to nåverdiene hver for seg)."})

e3d = {
    "label": "d", "points": 4,
    "body": P("Suppose instead that the bondholders correctly anticipate the CEO's later choice "
              "when they buy. What is the shareholders' total value today (dividend plus equity) "
              "without a covenant and with an enforceable covenant that forbids any change of "
              "plan?"),
    "solution": P(
        f"<b>No covenant.</b> Rational bondholders expect the switch and pay only {f(D_B)}. The "
        f"shareholders get the dividend {f(D_B)} plus the equity {f(E_B)} = "
        f"<b>£{f(TOT_UTEN)} million</b>, which is the value of the assets under the new plan "
        f"after the fire-sale losses: {f(VB)} − {f(BRANN)}.",
        f"<b>Covenant.</b> The plan cannot change, the bond is risk-free and sells for "
        f"{f(D_A)}. The shareholders get {f(D_A)} + {f(E_A)} = <b>£{f(TOT_MED)} million</b>, the "
        "whole value of the assets under the current plan.",
        f"<b>Check.</b> The difference {f(TOT_MED)} − {f(TOT_UTEN)} = {f(TOT_MED - TOT_UTEN)} is "
        f"exactly the value the switch destroys ({f(-DV3)} + {f(BRANN)}). Once the bond is "
        "priced correctly, the shareholders bear the whole cost.",
    ),
    "criteria": [
        f"No covenant: the bond is priced at {f(D_B)} (the switch is expected), total "
        f"{f(TOT_UTEN)} (2 points).",
        f"Covenant: the bond is priced at {f(D_A)}, total {f(TOT_MED)} (2 points).",
        f"Adding the dividend from (a) to the equity after the switch ({f(TOT_FELLE_NAIV)}) "
        "assumes that the bondholders are fooled, which (d) rules out.",
    ],
}
svar(3, "d", {"type": "tall", "tall": [
    tall("Shareholders' total value, no covenant", TOT_UTEN, "£ m"),
    tall("Shareholders' total value, with the covenant", TOT_MED, "£ m"),
], "merknad": f"Fellen der obligasjonen er priset til dagens plan ({TOT_FELLE_NAIV:.4f}) faller "
              "utenfor."})

e3e = {
    "label": "e", "points": 3,
    "body": P("Why would the shareholders want the covenant, although it rules out a switch the "
              "CEO could make later? Who bears the cost of the switch and why does the fire sale "
              "raise it? Explain briefly."),
    "solution": P(
        "<b>Why they want the covenant.</b> Once the bond is sold, the switch moves value from "
        "the bondholders to the shareholders. But rational bondholders anticipate it and pay "
        f"less for the bond, so ex ante the shareholders bear the whole loss of "
        f"{f(TOT_MED - TOT_UTEN)} through a smaller dividend (recording 04, 1:11:48 to "
        "1:12:55). The covenant lets them commit not to switch, so the bond sells at the "
        "risk-free price: ex post it stops a value-destroying plan, ex ante it lowers the cost "
        "of debt.",
        "<b>The fire sale.</b> The switch makes Kilbride default in the weak economy; a "
        f"default destroys {pc(1 - REC, 0)} of the assets ({f(BRANN)} of the loss against "
        f"{f(-DV3)} from the plan itself). Distress costs come on top of the inefficient plan "
        "and they too end up with the shareholders when the bond is priced correctly "
        "(recording 18, 26:35 to 28:00).",
    ),
    "criteria": [
        "Ex post: the switch is a wealth transfer from the bondholders to the shareholders and "
        "it destroys value (1 point).",
        "Ex ante: rational bondholders price in the switch, so the shareholders bear its cost "
        "through a lower bond price; the covenant lets them commit and raise more (1 point). "
        "The basic answer (a covenant stops bad behaviour ex post) earns the first point; full "
        "marks need the ex ante argument.",
        f"Fire sale: the switch creates a default in the weak state in which "
        f"{pc(1 - REC, 0)} of the assets are lost, the largest part of the loss (1 point).",
        "«Shareholders are worse off» without the mechanism earns nothing.",
    ],
}
svar(3, "e", {"type": "tekst"})

e3 = {
    "n": 3, "title": "Capital Structure", "points": 18, "topic": "Risky debt and covenants",
    "chapters": [8, 9],
    "merke": "Som eksemplet i forelesning 4 (55:53), med brannsalg som i wrap-up (opptak 18, "
             "28:00) og en lånebetingelse · byråkostnader ved gjeld 65 %, brannsalg 40 %",
    "body": e3_body, "parts": [e3a, e3b, e3c, e3d, e3e],
}

# ---------------------------------------------------------------- E4
e4_body = P(
    f"Ravnsborg Biotech A/S has {f(N4, 0)} million shares, no debt and no cash. Its managers "
    f"know whether its existing assets are worth DKK {f(VG4, 0)} million (a good firm) or "
    f"DKK {f(VB4, 0)} million (a bad firm). Outside investors cannot tell and believe that "
    f"the firm is good with probability {pc(Q4, 0)}.",
    f"A new project costs DKK {f(I4, 0)} million today and is worth DKK {f(PV4, 0)} million "
    "in either type. It can only be financed by selling new shares to outside investors at a "
    "fair price given what they believe. The managers act for the existing shareholders, who "
    "keep their shares. Investors learn of the project only if the firm announces an issue. "
    "Ignore discounting and taxes.",
)

e4a = {
    "label": "a", "points": 3,
    "body": P("Before anyone knows about the project, what is the price per share?"),
    "solution": P(
        f"Investors value the assets at their expectation: {Q4:.2f} × {f(VG4, 0)} + "
        f"{1 - Q4:.2f} × {f(VB4, 0)} = {f(EV4, 0)}, so the price is {f(EV4, 0)}/{f(N4, 0)} = "
        f"<b>DKK {f(P0_4, 2)}</b> per share.",
    ),
    "criteria": [
        f"Expected value {f(EV4, 0)} over {f(N4, 0)} million shares, DKK {f(P0_4, 2)} "
        "(3 points).",
    ],
}
svar(4, "a", {"type": "tall", "tall": [tall("Price per share", P0_4, "DKK")]})

e4b = {
    "label": "b", "points": 4,
    "body": P("Suppose investors believe that both types announce the issue and invest. What is "
              "the share price after the issue and how many new shares must Ravnsborg sell?"),
    "solution": P(
        f"<b>Value after the issue.</b> The existing assets are worth {f(EV4, 0)} in "
        f"expectation and the project, paid for with the {f(I4, 0)} raised, is worth "
        f"{f(PV4, 0)}: {f(EV4, 0)} + {f(PV4, 0)} = {f(EV4 + PV4, 0)}.",
        f"<b>Two equations.</b> n × P<sub>1</sub> = {f(I4, 0)} and ({f(N4, 0)} + n) × "
        f"P<sub>1</sub> = {f(EV4 + PV4, 0)}. Subtracting gives {f(N4, 0)} × P<sub>1</sub> = "
        f"{f(EV4 + PV4 - I4, 0)}, so <b>P<sub>1</sub> = DKK {f(P_POOL, 2)}</b> and "
        f"<b>n = {f(I4, 0)}/{f(P_POOL, 2)} = {f(N_POOL)} million</b> new shares.",
        f"<b>Check.</b> The price rises by {f(P_POOL - P0_4, 2)} = {f(NPV4, 0)}/{f(N4, 0)}: the "
        "market credits the existing shareholders with the project's NPV.",
    ),
    "criteria": [
        f"Value after the issue {f(EV4 + PV4, 0)}, including the project (1 point).",
        f"P<sub>1</sub> = {f(P_POOL, 2)} from the two equations or from ({f(EV4, 0)} + "
        f"{f(NPV4, 0)})/{f(N4, 0)} (1.5 points).",
        f"n = {f(N_POOL)} million (1.5 points). Dividing by the old price ({f(N_POOL_FELLE)}) "
        "is the classic error.",
    ],
}
svar(4, "b", {"type": "tall", "tall": [
    tall("Share price after the issue", P_POOL, "DKK"),
    tall("Number of new shares", N_POOL, "m shares", alt=[N_POOL * 1e6]),
], "merknad": f"Fellen med gammel kurs ({N_POOL_FELLE:.4f}) faller utenfor. alt godtar antallet "
              "skrevet ut."})

e4c = {
    "label": "c", "points": 4,
    "body": P("At the terms in (b), by how much does issuing change the true value of the "
              "existing shareholders' stake in a good firm and in a bad firm? Is it an "
              "equilibrium that both types issue?"),
    "solution": P(
        f"<b>The existing shareholders' fraction</b> after the issue is {f(N4, 0)}/"
        f"{f(N4 + N_POOL)} = {f(ANDEL, 6)}.",
        f"<b>Good firm.</b> True value after the issue {f(VG4, 0)} + {f(PV4, 0)} = "
        f"{f(VG4 + PV4, 0)}; the existing shareholders hold {f(ANDEL, 6)} × {f(VG4 + PV4, 0)} = "
        f"{f(ANDEL * (VG4 + PV4))} against {f(VG4, 0)} without the issue: "
        f"<b>{f(DG)}</b> (DKK million).",
        f"<b>Bad firm.</b> {f(ANDEL, 6)} × {f(VB4 + PV4, 0)} = {f(ANDEL * (VB4 + PV4))} against "
        f"{f(VB4, 0)}: <b>{sg(DB)}</b>.",
        f"<b>Not an equilibrium.</b> At the pooled price the good firm's shares are underpriced: "
        f"it gives the new shareholders {f(OVERF_G)} more than they pay, which is more than the "
        f"project's NPV of {f(NPV4, 0)}, so its managers would not issue. Only the bad firm "
        "wants to; investors who expect both to issue are wrong.",
        f"<b>Check.</b> {Q4:.2f} × ({f(DG)}) + {1 - Q4:.2f} × {f(DB)} = {f(Q4 * DG + (1 - Q4) * DB)} = "
        "NPV: on average the new shareholders break even.",
    ),
    "criteria": [
        f"Good firm {f(DG)} and bad firm {sg(DB)}, using the true values after the issue and "
        f"the fraction {f(ANDEL, 6)} (1.5 points each).",
        "Not an equilibrium: the good firm would not issue, since the transfer to the new "
        "shareholders exceeds the NPV (1 point).",
        f"Using market values (both gain {f(DG_FELLE_MARKED, 0)}) misses the point of the "
        "question.",
    ],
}
svar(4, "c", {"type": "blandet", "tall": [
    tall(N4C_G, DG, "DKK m"),
    tall(N4C_B, DB, "DKK m"),
], "tallPoeng": 3, "tekstLedd": "Is it an equilibrium that both types issue?",
    "merknad": f"Fortegnet teller. Markedsverdifellen ({DG_FELLE_MARKED:.4f} for begge) faller "
               "utenfor."})

e4d = {
    "label": "d", "points": 4,
    "body": P("Next, consider the case where only a bad firm issues. What is the share price after the "
              "issue and by how much does the price change on the announcement compared with "
              "(a)?"),
    "solution": P(
        f"<b>Price.</b> An issue now reveals a bad firm, worth {f(VB4, 0)} + {f(PV4, 0)} = "
        f"{f(VB4 + PV4, 0)} after the issue. From n × P<sub>1</sub> = {f(I4, 0)} and "
        f"({f(N4, 0)} + n) × P<sub>1</sub> = {f(VB4 + PV4, 0)}: P<sub>1</sub> = "
        f"{f(VB4 + PV4 - I4, 0)}/{f(N4, 0)} = <b>DKK {f(P_SEP, 2)}</b>, with n = "
        f"{f(N_SEP)} million new shares.",
        f"<b>Announcement.</b> {f(P_SEP, 2)}/{f(P0_4, 2)} − 1 = <b>{pc(REAK, 2)}</b>.",
        f"<b>Check (bonus).</b> A good firm that issued at {f(P_SEP, 2)} would leave its existing "
        f"shareholders {f(N4, 0)}/{f(N4 + N_SEP)} × {f(VG4 + PV4, 0)} = {f(G_AVVIK, 2)} &lt; "
        f"{f(VG4, 0)}, so it stays out; a bad firm gets {f(N4 * P_SEP, 0)} &gt; {f(VB4, 0)}, "
        "so it issues. The beliefs are consistent with what the firms do.",
    ),
    "criteria": [
        f"P<sub>1</sub> = {f(P_SEP, 2)}, valuing the issuer as a bad firm with the project "
        "(2 points).",
        f"Change on the announcement {pc(REAK, 2)} against (a) (2 points). Measuring against "
        f"(b) ({pc(REAK_FELLE, 2)}) is wrong: (b) was never the price.",
        f"Forgetting the project ({f(P_SEP_FELLE, 2)}) or the cash paid in "
        f"({f(P_SEP_FELLE2, 2)}) is the error.",
    ],
}
svar(4, "d", {"type": "tall", "tall": [
    tall("Share price after the issue", P_SEP, "DKK"),
    tall("Change in the share price on the announcement", 100 * REAK, "%", abs=0.1),
], "merknad": f"Fellene: {P_SEP_FELLE:.2f}, {P_SEP_FELLE2:.2f} og endring mot (b) "
              f"{100 * REAK_FELLE:.4f}% faller utenfor."})

e4e = {
    "label": "e", "points": 3,
    "body": P("What does a good firm give up in (d)? Why could it avoid this if it could "
              "finance the project with risk-free debt or with cash of its own? Explain "
              "briefly."),
    "solution": P(
        f"<b>What is lost.</b> The good firm passes up a project with a positive NPV of "
        f"{f(NPV4, 0)} million ({f(TAPT4, 0)} million in expectation), because issuing "
        "underpriced shares would transfer more to the new shareholders than the NPV.",
        f"<b>Risk-free debt.</b> A risk-free loan of {f(I4, 0)} is worth the same whichever "
        "type the firm is, so its price does not depend on what the managers know: lenders "
        "cannot be paying too little, nothing is transferred and the good firm invests and "
        "keeps the NPV.",
        "<b>Cash.</b> Internal funds need no outside investor at all and reveal nothing. This is "
        "why firms use internal funds first, then debt, then equity (the pecking order). It is "
        "also why an equity issue is read as bad news, as the price fall in (d) shows "
        "(recording 18, 30:35 to 31:03).",
    ),
    "criteria": [
        "The good firm forgoes a positive-NPV project because the transfer to the new "
        "shareholders exceeds the NPV (1 point).",
        "Risk-free debt: its value does not depend on the firm's type, so its price cannot be "
        "wrong and there is no transfer (1 point).",
        "Cash: internal funds involve no outside investor and reveal nothing (1 point).",
        "Naming «the pecking order» or «less information sensitive» without these reasons "
        "earns at most 1 in total.",
    ],
}
svar(4, "e", {"type": "tekst"})

e4 = {
    "n": 4, "title": "Security Issues", "points": 18, "topic": "Security issues",
    "chapters": [12, 13],
    "merke": "Ny runde: begrunnelsen for alternativet fra prediksjon 2 · som PS2 E1 i opptak 10 "
             "(1:56), med et prosjekt med positiv NPV · emisjon regnet 30 %",
    "body": e4_body, "parts": [e4a, e4b, e4c, e4d, e4e],
}

# ---------------------------------------------------------------- E5
e5_body = P(
    "Vardholm ASA, a Norwegian shipping company, has one zero-coupon bond with face value "
    f"NOK {f(F5, 0)} million due in one year (t = 1) and pays nothing to its shareholders "
    f"before then. Its assets trade at NOK {f(V0, 0)} million today and will be worth NOK "
    f"{f(VU5, 0)} million at t = 1 if freight rates are high and NOK {f(VD5, 0)} million if "
    f"they are low. The risk-free rate is {pc(RF5, 0)}.",
    f"Analysts put the probability of low freight rates at {pc(PD_REELL, 0)}. In default the "
    "bondholders take over the assets, with no other costs.",
)

e5a = {
    "label": "a", "points": 3,
    "body": P("What do the bondholders and the shareholders receive at t = 1 in each state? "
              "What would the bond be worth today if it were risk-free?"),
    "solution": P(
        f"<b>High freight rates.</b> {f(VU5, 0)} ≥ {f(F5, 0)}: the bondholders get {f(F5, 0)} "
        f"and the shareholders {f(EH, 0)}.",
        f"<b>Low freight rates.</b> {f(VD5, 0)} &lt; {f(F5, 0)}: Vardholm defaults, the "
        f"bondholders take the assets worth {f(VD5, 0)} and the shareholders get 0.",
        f"<b>Risk-free bond.</b> {f(F5, 0)}/{1 + RF5:.2f} = <b>NOK {f(PVF)} million</b>.",
    ),
    "criteria": [
        f"Payoffs: bond {f(F5, 0)} and {f(VD5, 0)}, equity {f(EH, 0)} and 0 (1.5 points).",
        f"Risk-free value {f(PVF)} (1.5 points).",
    ],
}
svar(5, "a", {"type": "tall", "tall": [tall("Value of the bond if it were risk-free", PVF, "NOK m")],
              "merknad": "Utbetalingene per tilstand står i løsningen og rettes ved selvvurdering."})

e5b = {
    "label": "b", "points": 5,
    "body": P("Find the risk-neutral probability of default. What are the bond and the equity "
              "worth today?"),
    "solution": P(
        f"<b>ρ from the assets.</b> The assets are traded and pay nothing before t = 1, so "
        f"{f(V0, 0)} × {1 + RF5:.2f} = ρ × {f(VU5, 0)} + (1 − ρ) × {f(VD5, 0)}, which gives "
        f"ρ = ({f((1 + RF5) * V0, 1)} − {f(VD5, 0)})/({f(VU5, 0)} − {f(VD5, 0)}) = "
        f"{f((1 + RF5) * V0 - VD5, 1)}/{f(VU5 - VD5, 0)} = <b>{f(RHO)}</b> for high freight "
        f"rates. Default is the low state: <b>1 − ρ = {f(RHO_D)}</b> ({pc(RHO_D, 2)}).",
        f"<b>Bond.</b> ({f(RHO)} × {f(F5, 0)} + {f(RHO_D)} × {f(VD5, 0)})/{1 + RF5:.2f} = "
        f"{f(RHO * F5 + RHO_D * VD5)}/{1 + RF5:.2f} = <b>NOK {f(D0)} million</b>.",
        f"<b>Equity.</b> {f(RHO)} × {f(EH, 0)}/{1 + RF5:.2f} = <b>NOK {f(E0)} million</b>.",
        f"<b>Check.</b> {f(D0)} + {f(E0)} = {f(D0 + E0)} = {f(V0, 0)}. This is an identity once ρ "
        "comes from the assets; it catches arithmetic slips, not a wrong ρ.",
    ),
    "criteria": [
        f"ρ = {f(RHO)} for high freight rates from the assets with {1 + RF5:.2f} × "
        f"{f(V0, 0)}, so the default probability is 1 − ρ = {f(RHO_D)} (2 points).",
        f"Bond {f(D0)} and equity {f(E0)} with ρ and r<sub>f</sub> (1.5 points each).",
        f"Using the analysts' {pc(PD_REELL, 0)} with r<sub>f</sub> (bond {f(D0_FELLE_REELL)}) or "
        f"forgetting to grow {f(V0, 0)} at r<sub>f</sub> (ρ = {f(RHO_FELLE_UDISK)}) is the "
        "error; so is swapping ρ and 1 − ρ.",
    ],
}
svar(5, "b", {"type": "tall", "tall": [
    tall("Risk-neutral probability of default", 100 * RHO_D, "%", abs=0.1),
    tall("Value of the bond", D0, "NOK m", tol=0.005),
    tall("Value of the equity", E0, "NOK m"),
], "merknad": f"Fellene: ρ og 1 − ρ byttet, ρ uten rente ({100 * RHO_FELLE_UDISK:.2f}%), reelle "
              f"sannsynligheter ({D0_FELLE_REELL:.4f} og {E0_FELLE_REELL:.4f}) faller utenfor. "
              "Obligasjonens toleranse er 0,5 % så den reelle fellen (1,8 % unna) faller "
              "utenfor."})

e5c = {
    "label": "c", "points": 4,
    "body": P(f"What is a European put on Vardholm's assets with strike NOK {f(F5, 0)} million "
              "and maturity t = 1 worth today? Use it to write the bond and the equity as "
              "positions in a risk-free bond and options on the assets."),
    "solution": P(
        f"<b>The put.</b> It pays max({f(F5, 0)} − V<sub>1</sub>, 0): 0 when freight rates are "
        f"high and {f(F5, 0)} − {f(VD5, 0)} = {f(F5 - VD5, 0)} when they are low. Value = "
        f"{f(RHO_D)} × {f(F5 - VD5, 0)}/{1 + RF5:.2f} = <b>NOK {f(PUT)} million</b>.",
        f"<b>The bond</b> is a risk-free bond minus the put: {f(PVF)} − {f(PUT)} = {f(D0)}. The "
        "bondholders hold a safe claim on the face value and have in effect written a put on "
        "the assets to the shareholders, who can hand over the assets instead of paying "
        "(risk-free debt plus a written put; recording 18, 1:03:55).",
        f"<b>The equity</b> is a call on the assets with strike {f(F5, 0)}: it pays "
        f"max(V<sub>1</sub> − {f(F5, 0)}, 0), that is {f(EH, 0)} or 0 and is worth {f(CALL)}.",
        f"<b>Check.</b> Put-call parity: C − P = {f(CALL)} − {f(PUT)} = {f(CALL - PUT)} = "
        f"{f(V0, 0)} − {f(PVF)} = V<sub>0</sub> − PV(F).",
    ),
    "criteria": [
        f"Put = {f(RHO_D)} × {f(F5 - VD5, 0)}/{1 + RF5:.2f} = {f(PUT)} (2 points).",
        f"Bond = PV(F) − P = {f(PVF)} − {f(PUT)} (1 point).",
        "Equity = a call on the assets with strike equal to the face value (1 point).",
        "«Risk-free debt minus a written put» gets the sign wrong; D = PV(F) − P, or risk-free "
        "debt plus a written put.",
    ],
}
svar(5, "c", {"type": "blandet", "tall": [tall("Value of the put", PUT, "NOK m")],
              "tallPoeng": 2,
              "tekstLedd": "Write the bond and the equity as positions in a risk-free bond and "
                           "options on the assets.",
              "merknad": f"Fellene udiskontert ({PUT_FELLE_UDISK:.4f}) og med reell "
                         f"sannsynlighet ({PUT_FELLE_REELL:.4f}) faller utenfor."})

e5d = {
    "label": "d", "points": 4,
    "body": P("What is the bond's promised yield y? Using the analysts' probability, what is the "
              "expected return r<sub>D</sub> on the bond? How large is y − r<sub>D</sub>, the part "
              "of the credit spread that compensates for expected default losses?"),
    "solution": P(
        f"<b>Promised yield.</b> y = {f(F5, 0)}/{f(D0)} − 1 = <b>{pc(Y5)}</b>, a credit spread "
        f"of {pc(Y5)} − {pc(RF5, 0)} = {pc(SPREAD)}.",
        f"<b>Expected return.</b> The expected payoff is {1 - PD_REELL:.2f} × {f(F5, 0)} + "
        f"{PD_REELL:.2f} × {f(VD5, 0)} = {f(EPAY, 1)}, so r<sub>D</sub> = {f(EPAY, 1)}/{f(D0)} "
        f"− 1 = {pc(RD5)}.",
        f"<b>Expected default losses.</b> y − r<sub>D</sub> = {pc(Y5)} − {pc(RD5)} = "
        f"<b>{pc(EL5)}</b> (= {PD_REELL:.2f} × {f(F5 - VD5, 0)}/{f(D0)}). The rest of the spread "
        f"is a risk premium: r<sub>D</sub> − r<sub>f</sub> = {pc(RD5)} − {pc(RF5, 0)} = {pc(RP5)}. "
        f"Together {pc(SPREAD)}. More than half of the spread is a risk premium, not "
        "compensation for expected losses.",
    ),
    "criteria": [
        f"y = {pc(Y5)} (1 point).",
        f"r<sub>D</sub> = {pc(RD5)} with the analysts' {pc(PD_REELL, 0)} (1.5 points).",
        f"y − r<sub>D</sub> = {pc(EL5)} (1.5 points). Noting that the remaining "
        f"{pc(RP5)} is a risk premium is a bonus.",
        f"Using the loss per unit of face value ({PD_REELL:.2f} × {f(F5 - VD5, 0)}/{f(F5, 0)} = "
        f"{pc(EL5_FELLE_LGD)}) is an approximation; the exact split uses the price.",
    ],
}
svar(5, "d", {"type": "tall", "tall": [
    tall("Promised yield", 100 * Y5, "%", abs=0.05),
    tall("Expected return on the bond", 100 * RD5, "%", abs=0.05),
    tall("y − r<sub>D</sub>", 100 * EL5, "%", abs=0.05),
], "merknad": f"Fellene: (F − D)/F = {100 * Y5_FELLE:.4f}%, tap per pålydende "
              f"{100 * EL5_FELLE_LGD:.4f}%, hele spreaden og risikopremien {100 * RP5:.4f}% faller "
              "utenfor."})

e5e = {
    "label": "e", "points": 4,
    "body": P("Why does the risk-neutral probability of default from (b) differ from the "
              f"analysts' {pc(PD_REELL, 0)}? A bank holds all the bonds and buys the put from (c): "
              "why can this position be priced with the risk-neutral probability and "
              "r<sub>f</sub>, whatever the analysts believe? Explain briefly."),
    "solution": P(
        f"<b>Why ρ is higher.</b> The risk-neutral probability of default ({pc(RHO_D, 2)}) is "
        f"not a forecast; the analysts' {pc(PD_REELL, 0)} is. Default happens when freight "
        "rates are low, which is a bad time for the economy and for investors, when an extra "
        "krone is worth the most. Investors pay more for payoffs in that state and demand a "
        "risk premium for losing money in it, so pricing with r<sub>f</sub> puts extra weight on "
        f"the bad state. The same premium shows up as the bond's expected return of {pc(RD5)} "
        f"against r<sub>f</sub> = {pc(RF5, 0)}. The risk-neutral probabilities are those under which "
        "the market prices look fair (recording 13, 40:46 to 41:52).",
        f"<b>The hedged position.</b> The bonds pay {f(F5, 0)} or {f(VD5, 0)} and the put pays 0 "
        f"or {f(F5 - VD5, 0)}, so together they pay {f(F5, 0)} in both states: the position is "
        f"risk-free and worth {f(F5, 0)}/{1 + RF5:.2f} = {f(PVF)} = {f(D0)} + {f(PUT)}. Its price "
        "follows from no arbitrage, since the same payoff can be bought as a government bond; "
        "it does not depend on anyone's beliefs or attitude to risk, just as a risky bond plus a CDS "
        "is a riskless bond (recording 13, 32:35 to 33:03). ρ is simply the probability "
        "that prices every traded claim consistently when payoffs are discounted at "
        "r<sub>f</sub>; with the analysts' probability one would need a risk-adjusted rate "
        "that is not known.",
    ),
    "criteria": [
        "Why ρ is higher (2 points): ρ is not a forecast but contains a risk premium, because "
        "default happens in bad times, when money is worth the most, so that state gets more "
        "weight. «Investors are risk-averse» without saying why the default state weighs more "
        "earns 1. «Investors require a lower chance of default» is the wrong mechanism.",
        f"Hedged position (2 points): bonds plus put pay {f(F5, 0)} in both states, so the "
        f"position is risk-free and worth {f(PVF)} (1); its price follows from no arbitrage, "
        "independent of beliefs and risk preferences; ρ is the probability that prices "
        "traded claims consistently at r<sub>f</sub> (1).",
        "It is the bonds plus the put that are risk-free, not the put on its own.",
    ],
}
svar(5, "e", {"type": "tekst"})

e5 = {
    "n": 5, "title": "Credit Risk", "points": 20, "topic": "Credit risk and options",
    "chapters": [5, 22, 24],
    "merke": "Ny runde: risikonøytral mot reell sannsynlighet fra prediksjon 2 · gjeld og "
             "egenkapital som opsjoner på eiendelene (opptak 18, 1:01:41) · opsjon på firmaet "
             "eller kreditt 55 %",
    "body": e5_body, "parts": [e5a, e5b, e5c, e5d, e5e],
}

# ---------------------------------------------------------------- E6
e6_body = P(
    "Four ferry operators compete on the same Baltic routes. Their market values before the "
    "sale was announced were "
    f"EUR {f(VAL6['Aurel'], 0)} million (Aurel), EUR {f(VAL6['Brisk'], 0)} million (Brisk), "
    f"EUR {f(VAL6['Corsa'], 0)} million (Corsa) and EUR {f(T6, 0)} million (Delmar). Delmar is "
    "for sale and the other three may each bid for it in cash. The table shows each bidder's "
    "synergies from buying Delmar and how much its own value would fall if a rival bought "
    "Delmar instead (whichever rival). Values are fair and there are no taxes.",
) + tabell(["Bidder", "Synergies (EUR m)", "Fall in own value if a rival buys Delmar (EUR m)"],
           [[b, f(SYN[b], 0), f(FALL[b], 0)] for b in BUDG])

e6a = {
    "label": "a", "points": 3,
    "body": P("Suppose that if a bidder does not buy Delmar, nobody else will. What is the "
              "highest price each bidder would pay?"),
    "solution": P(
        "Buying adds Delmar's value plus the synergies, so the highest price is "
        f"{f(T6, 0)} + S: Aurel {f(T6, 0)} + {f(SYN['Aurel'], 0)} = <b>{f(MAX_ALENE['Aurel'], 0)}</b>, "
        f"Brisk {f(T6, 0)} + {f(SYN['Brisk'], 0)} = <b>{f(MAX_ALENE['Brisk'], 0)}</b>, Corsa "
        f"{f(T6, 0)} + {f(SYN['Corsa'], 0)} = <b>{f(MAX_ALENE['Corsa'], 0)}</b> (EUR million).",
    ),
    "criteria": [
        f"Stand-alone value plus synergies for each bidder: {f(MAX_ALENE['Aurel'], 0)}, "
        f"{f(MAX_ALENE['Brisk'], 0)} and {f(MAX_ALENE['Corsa'], 0)} (1 point each).",
    ],
}
svar(6, "a", {"type": "tall", "tall": [
    tall(f"Highest price, {b}", MAX_ALENE[b], "EUR m") for b in BUDG
]})

e6b = {
    "label": "b", "points": 5,
    "body": P("Now each bidder knows that if it does not buy Delmar, a rival will. What is the "
              "highest price each bidder would pay?"),
    "solution": P(
        "<b>Compare with the real alternative.</b> If bidder i wins at price P, its value is "
        f"V<sub>i</sub> + {f(T6, 0)} + S<sub>i</sub> − P. If it loses, its value is "
        "V<sub>i</sub> − L<sub>i</sub>, where L<sub>i</sub> is the fall in its own value. It is "
        f"willing to pay up to P = {f(T6, 0)} + S<sub>i</sub> + L<sub>i</sub>: the gain from "
        "winning plus the loss it avoids (recording 16, 1:25:55 to 1:27:45).",
        tabell(["Bidder", "Delmar + S", "+ L", "Highest price"],
               [[b, f(MAX_ALENE[b], 0), f(FALL[b], 0), f"<b>{f(MAX_RIVAL[b], 0)}</b>"] for b in BUDG]),
        f"Corsa, with the smallest synergies, is willing to pay the most, because it has the "
        f"most to lose if a rival becomes stronger.",
    ),
    "criteria": [
        "The alternative is that a rival wins, so the highest price is Delmar's value plus the "
        "synergies plus the fall in own value that is avoided (2 points).",
        f"Aurel {f(MAX_RIVAL['Aurel'], 0)}, Brisk {f(MAX_RIVAL['Brisk'], 0)}, Corsa "
        f"{f(MAX_RIVAL['Corsa'], 0)} (1 point each).",
        "Subtracting the fall instead of adding it, or comparing with the value before the sale, is the "
        "error.",
    ],
}
svar(6, "b", {"type": "tall", "tall": [
    tall(f"Highest price, {b}", MAX_RIVAL[b], "EUR m", tol=0.005) for b in BUDG
]})

e6c = {
    "label": "c", "points": 5,
    "body": P("Delmar holds an open auction: the price rises until one bidder is left. Who "
              "wins and at about what price? How much do the values of the winner and of "
              "Delmar's shareholders change from before the announcement?"),
    "solution": P(
        f"<b>The auction.</b> Brisk drops out at {f(MAX_RIVAL['Brisk'], 0)} and Aurel at "
        f"{f(MAX_RIVAL['Aurel'], 0)}, so <b>Corsa wins</b> at just above Aurel's limit, about "
        f"<b>EUR {f(PRIS6, 0)} million</b>.",
        f"<b>Corsa.</b> {f(VAL6['Corsa'], 0)} + {f(T6, 0)} + {f(SYN['Corsa'], 0)} − {f(PRIS6, 0)} "
        f"= {f(VAL6['Corsa'] + T6 + SYN['Corsa'] - PRIS6, 0)}, a change of <b>{f(D_VINNER, 0)}</b> "
        f"against before the sale ({f(VAL6['Corsa'], 0)}), but {sg(D_VINNER_ALT, 0)} against letting a rival "
        f"win ({f(VAL6['Corsa'] - FALL['Corsa'], 0)}).",
        f"<b>Delmar's shareholders.</b> {f(PRIS6, 0)} − {f(T6, 0)} = <b>{sg(D_MAAL, 0)}</b>.",
    ),
    "criteria": [
        f"Corsa wins at about {f(PRIS6, 0)}, the second-highest limit (1 point for the winner, "
        "1 point for the price).",
        f"Change for Corsa against before the sale {f(D_VINNER, 0)} (1.5 points).",
        f"Change for Delmar's shareholders {sg(D_MAAL, 0)} (1.5 points).",
        f"A price equal to the winner's own limit ({f(MAX_RIVAL['Corsa'], 0)}) or to Brisk's "
        f"({f(MAX_RIVAL['Brisk'], 0)}) is wrong in an open auction.",
    ],
}
svar(6, "c", {"type": "blandet", "tall": [
    tall("Price paid", PRIS6, "EUR m", tol=0.005),
    tall(N6C_V, D_VINNER, "EUR m", abs=0.5),
    tall(N6C_D, D_MAAL, "EUR m", abs=0.5),
], "tallPoeng": 4, "tekstLedd": "Who wins?",
    "merknad": f"Prisen godtas innenfor 0,5 % ({PRIS6:.0f} pluss en liten margin). Brisks grense "
               f"{MAX_RIVAL['Brisk']:.0f} og Corsas {MAX_RIVAL['Corsa']:.0f} faller utenfor. "
               f"Endringen mot alternativet ({D_VINNER_ALT:+.0f}) faller utenfor."})

e6d = {
    "label": "d", "points": 2,
    "body": P("When the winner in (c) buys Delmar, by how much does the combined value to the "
              "shareholders of all four firms change (Delmar's shareholders keep the cash)?"),
    "solution": P(
        f"Corsa {f(D_VINNER, 0)}, Delmar {sg(D_MAAL, 0)}, Aurel {f(-FALL['Aurel'], 0)} and Brisk "
        f"{f(-FALL['Brisk'], 0)}: in total <b>{sg(D_TOT, 0)}</b> (EUR million), the synergies "
        f"{f(SYN['Corsa'], 0)} minus the rivals' losses {f(FALL['Aurel'] + FALL['Brisk'], 0)}. "
        "The price itself only moves value from Corsa to Delmar.",
    ),
    "criteria": [
        f"Total {sg(D_TOT, 0)} = {f(SYN['Corsa'], 0)} − {f(FALL['Aurel'], 0)} − "
        f"{f(FALL['Brisk'], 0)}, with the rivals' losses included (2 points).",
        f"Giving only the synergies ({f(SYN['Corsa'], 0)}) is the error.",
    ],
}
svar(6, "d", {"type": "tall", "tall": [
    tall("Change in the combined value to the shareholders of all four firms", D_TOT, "EUR m", abs=0.5),
], "merknad": f"Synergiene alene ({SYN['Corsa']:.0f}) og Brisk-alternativet ({D_TOT_BRISK:.0f}) "
              "faller utenfor."})

e6e = {
    "label": "e", "points": 5,
    "body": P("The winner's CFO says the price is too high because it exceeds Delmar's value "
              "plus the synergies. Is the CFO right? What decides who wins such a contest and who "
              "captures most of the gains? Explain briefly."),
    "solution": P(
        f"<b>The CFO is wrong.</b> The right comparison is not the value before the sale but what happens if "
        f"Corsa does not buy: then Aurel buys at about {f(ALT_PRIS, 0)} and Corsa's value falls "
        f"to {f(VAL6['Corsa'] - FALL['Corsa'], 0)}. Winning at {f(PRIS6, 0)} leaves Corsa at "
        f"{f(VAL6['Corsa'] + T6 + SYN['Corsa'] - PRIS6, 0)}, {f(D_VINNER_ALT, 0)} million better. "
        "Paying more than the synergies is rational when it also avoids a loss.",
        "<b>Who wins.</b> The bidder with the highest willingness to pay, which is the synergies "
        "plus the loss avoided, not the synergies alone. Corsa is the most exposed to a stronger "
        f"rival, so it outbids Brisk although Brisk's synergies ({f(SYN['Brisk'], 0)}) are the "
        "largest. Bidding depends on the alternatives (recording 16, 1:25:55).",
        f"<b>Who gains.</b> Delmar's shareholders: competition pushes the price up to the "
        f"second-highest bidder's limit, so they get {sg(D_MAAL, 0)}, more than the total "
        f"gain of {sg(D_TOT, 0)}. The winner pays away all the synergies and more; the "
        "rivals lose. Targets capture most of the gains in contested deals.",
    ),
    "criteria": [
        "The CFO is wrong because the relevant alternative is a rival winning, not the value before the "
        f"value; against that alternative Corsa gains {f(D_VINNER_ALT, 0)} (2 points).",
        "Who wins: the highest willingness to pay = synergies + loss avoided, so the bidder "
        "with the most to lose can win without the largest synergies (2 points).",
        "Who gains: the target's shareholders, because bidders compete the price up to the "
        "second-highest limit (1 point).",
        "«Value creation» or «synergies» without the alternative earns nothing.",
    ],
}
svar(6, "e", {"type": "tekst"})

e6 = {
    "n": 6, "title": "M&A", "points": 20, "topic": "Mergers and acquisitions",
    "chapters": [26],
    "merke": "Som budkampen om bank D i forelesning 16 (1:25:55) · M&A med regning 65 %, "
             "denne typen 35 %",
    "body": e6_body, "parts": [e6a, e6b, e6c, e6d, e6e],
}

SETT = {
    "id": SID,
    "kind": "mock",
    "fane": "pred",
    "nr": 4,
    "label": "Prediksjon 4",
    "minutes": 137,
    "points": 76,
    "format": "4 oppgaver · 76 poeng · ingen flervalg",
    "note": ("Bare regneoppgavene 3 til 6 (30. november): de to ordoppgavene er tatt ut fordi "
             "kortsvarene under Per del dekker dem. Ny runde på kreditt og temaer de tre første "
             "settene ikke dekket: kapitalkostnad for et nytt prosjekt, brannsalg, emisjon når "
             "ledelsen vet mer og en budkamp. Ta den på tid med penn og papir."),
    "facts": [
        "Prediction exam in Kurbatov's format, cut to the four computational exercises: 76 "
        "points, 137 minutes, no multiple choice, calculator and one bilingual dictionary permitted.",
        "Points per exercise: 18 · 18 · 20 · 20. Exercises 1 and 2 (verbal) are left out.",
        "The formula sheet is handed out.",
        "Recommended precision: 4 decimal places. An error carried forward is not penalised again "
        "in later parts.",
        "Written for this app from the prediction of the 2026 exam. Every number in the solutions "
        "is computed in a script.",
    ],
    # 30. november: bare E3 til E6. E1 og E2 står over og kan settes inn igjen her.
    "exercises": [e3, e4, e5, e6],
}
MED = {e["n"] for e in SETT["exercises"]}
SVAR = {k: v for k, v in SVAR.items() if int(k.split(":")[1]) in MED}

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
assert sum(e["points"] for e in SETT["exercises"]) == 76
assert [e["points"] for e in SETT["exercises"]] == [18, 18, 20, 20]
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
                regler(f"{hvor}{p['label']}", p[k])
            for c in p["criteria"]:
                regler(f"{hvor}{p['label']}", c)
        siste = e["parts"][-1]
        assert SVAR[f"{SID}:{e['n']}:{siste['label']}"]["type"] == "tekst", hvor
        assert 3 <= siste["points"] <= 5, hvor
        assert e["parts"][0]["points"] <= 3, hvor          # del a er lett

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


K3, K4, K5, K6 = f"{SID}:3:", f"{SID}:4:", f"{SID}:5:", f"{SID}:6:"
FELLER = [  # (nøkkel, felt, galt svar)
    # E3
    (K3 + "a", "Price of the bond", F3),
    (K3 + "a", "Value of the equity", E_A_FELLE_UDISK),
    (K3 + "a", "Value of the equity", E_A_FELLE_STERK),
    (K3 + "b", "Value of the bond after the switch", D_B_FELLE_UTENBRANN),
    (K3 + "b", "Value of the bond after the switch", D_B_FELLE_UDISK),
    (K3 + "b", "Value of the bond after the switch", D_B_FELLE_FACE),
    (K3 + "b", "Value of the bond after the switch", D_A),
    (K3 + "b", "Value of the equity after the switch", E_B_FELLE_UDISK),
    (K3 + "b", "Value of the equity after the switch", E_A),
    (K3 + "c", N3C_D, -DD3),                     # fortegn
    (K3 + "c", N3C_D, D_B_FELLE_UTENBRANN - D_A),
    (K3 + "c", N3C_V, EB - EA),    # udiskontert
    (K3 + "c", N3C_V, DV3 - BRANN),  # brannsalg med
    (K3 + "c", N3C_B, BRANN_FELLE_UDISK),
    (K3 + "c", N3C_B, BRANN_FELLE_REC),
    (K3 + "c", N3C_B, -DD3),
    (K3 + "d", "Shareholders' total value, no covenant", TOT_FELLE_NAIV),
    (K3 + "d", "Shareholders' total value, no covenant", VB),
    (K3 + "d", "Shareholders' total value, with the covenant", D_A),
    (K3 + "d", "Shareholders' total value, with the covenant", TOT_FELLE_NAIV),
    # E4
    (K4 + "b", "Number of new shares", N_POOL_FELLE),
    (K4 + "b", "Share price after the issue", P0_4),
    (K4 + "b", "Share price after the issue", P_POOL_FELLE),
    (K4 + "c", N4C_G, DG_FELLE_MARKED),
    (K4 + "c", N4C_G, -DG),
    (K4 + "c", N4C_B, DG_FELLE_MARKED),
    (K4 + "d", "Share price after the issue", P_SEP_FELLE),
    (K4 + "d", "Share price after the issue", P_SEP_FELLE2),
    (K4 + "d", "Share price after the issue", P_POOL),
    (K4 + "d", "Change in the share price on the announcement", 100 * REAK_FELLE),
    (K4 + "d", "Change in the share price on the announcement", 100 * (P_SEP_FELLE / P0_4 - 1)),
    # E5 (ny runde)
    (K5 + "a", "Value of the bond if it were risk-free", F5 / 1.0),
    (K5 + "b", "Risk-neutral probability of default", 100 * RHO),
    (K5 + "b", "Risk-neutral probability of default", 100 * PD_REELL),
    (K5 + "b", "Risk-neutral probability of default", 100 * (1 - RHO_FELLE_UDISK)),
    (K5 + "b", "Value of the bond", D0_FELLE_REELL),
    (K5 + "b", "Value of the bond", PVF),
    (K5 + "b", "Value of the equity", E0_FELLE_REELL),
    (K5 + "c", "Value of the put", PUT_FELLE_UDISK),
    (K5 + "c", "Value of the put", PUT_FELLE_REELL),
    (K5 + "d", "Promised yield", 100 * Y5_FELLE),
    (K5 + "d", "Promised yield", 100 * (F5 / D0_FELLE_REELL - 1)),
    (K5 + "d", "Expected return on the bond", 100 * RF5),
    (K5 + "d", "Expected return on the bond", 100 * Y5),
    (K5 + "d", "Expected return on the bond", 100 * (EPAY / F5 - 1)),
    (K5 + "d", "y − r<sub>D</sub>", 100 * EL5_FELLE_LGD),
    (K5 + "d", "y − r<sub>D</sub>", 100 * SPREAD),
    (K5 + "d", "y − r<sub>D</sub>", 100 * RP5),
    # E6
    (K6 + "b", "Highest price, Aurel", MAX_ALENE["Aurel"] - FALL["Aurel"]),
    (K6 + "b", "Highest price, Brisk", MAX_ALENE["Brisk"]),
    (K6 + "b", "Highest price, Corsa", MAX_ALENE["Corsa"]),
    (K6 + "c", "Price paid", MAX_RIVAL["Brisk"]),
    (K6 + "c", "Price paid", MAX_RIVAL["Corsa"]),
    (K6 + "c", "Price paid", MAX_ALENE["Brisk"]),
    (K6 + "c", N6C_V, D_VINNER_ALT),
    (K6 + "c", N6C_V, SYN["Corsa"]),
    (K6 + "c", N6C_D, MAX_RIVAL["Corsa"] - T6),
    (K6 + "d", "Change in the combined value to the shareholders of all four firms", SYN["Corsa"]),
    (K6 + "d", "Change in the combined value to the shareholders of all four firms", D_TOT_BRISK),
]
RIKTIGE = [  # (nøkkel, felt, riktig svar med avrundede mellomtall)
    (K3 + "a", "Value of the equity", round(E_A_FELLE_UDISK / (1 + RF3), 2)),
    (K3 + "b", "Value of the bond after the switch", round(D_B, 2)),
    (K3 + "c", N3C_D, round(D_B, 2) - round(D_A, 2)),
    (K3 + "c", N3C_V, round(VB, 2) - round(VA, 2)),
    (K3 + "c", N3C_V, round(VB, 4) - round(VA, 4)),
    (K3 + "c", N3C_B, round(BRANN, 2)),
    (K3 + "d", "Shareholders' total value, no covenant", round(D_B, 2) + round(E_B, 2)),
    (K4 + "b", "Number of new shares", round(I4 / round(P_POOL, 2), 4)),
    (K4 + "c", N4C_G, round(ANDEL, 4) * (VG4 + PV4) - VG4),
    (K4 + "c", N4C_B, round(ANDEL, 4) * (VB4 + PV4) - VB4),
    (K4 + "d", "Change in the share price on the announcement", round(100 * REAK, 2)),
    (K5 + "b", "Risk-neutral probability of default", 100 * (1 - RHO_RUND)),
    (K5 + "b", "Value of the bond", (RHO_RUND * F5 + (1 - RHO_RUND) * VD5) / (1 + RF5)),
    (K5 + "b", "Value of the equity", RHO_RUND * EH / (1 + RF5)),
    (K5 + "c", "Value of the put", round(1 - RHO_RUND, 4) * (F5 - VD5) / 1.04),
    (K5 + "d", "Promised yield", 100 * (F5 / D0_RUND - 1)),
    (K5 + "d", "Expected return on the bond", 100 * (EPAY / D0_RUND - 1)),
    (K5 + "d", "y − r<sub>D</sub>",
     100 * (F5 / D0_RUND - 1) - 100 * (EPAY / D0_RUND - 1)),
    (K5 + "d", "y − r<sub>D</sub>",
     round(100 * Y5, 2) - round(100 * RD5, 2)),
    (K6 + "c", "Price paid", PRIS6 + 0.5),
    (K6 + "c", N6C_V, D_VINNER - 0.5),
]
for k, navn, v in FELLER:
    if godtas(k, navn, v):
        feil.append(f"{k} {navn}: fellen {v:.4f} godtas")
for k, navn, v in RIKTIGE:
    if not godtas(k, navn, v):
        feil.append(f"{k} {navn}: riktig svar {v:.4f} avvises")
# hovedfellene i den nye runden på kreditt skal ligge godt utenfor (minst 1,5 %)
assert abs(D0_FELLE_REELL - D0) / D0 > 0.015
assert abs(RHO_D - PD_REELL) > 0.05 and abs(RHO - RHO_D) > 0.3
assert abs(BRANN_FELLE_REC - BRANN) / BRANN > 0.05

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
        if (re.search(r"\b(gain|loss|saving|benefit|fall|rise)\b", re.sub(r"\((negative for a fall|as a positive amount)\)", "", t["navn"]), re.I)
                and "(+) or" not in t["navn"]):
            feil.append(f"{k}: feltnavnet «{t['navn']}» røper retningen")

# ingen to felt i samme oppgave med samme verdi (et senere felt skal ikke være gratis)
# Unntak: auksjonsprisen er nest høyeste grense; poenget er å finne hvem som er nest høyest.
SAMME_LOV = {("Highest price, Aurel", "Price paid")}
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
assert lev < 45, lev

json.dump(SETT, open(UT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(SVAR, open(UT_SVAR, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print(f"Skrev {UT} og {UT_SVAR}")
print(f"Ord i oppgaveteksten: {ord_}, leveranser: {lev}, svar-oppføringer: {len(SVAR)}")
print(f"E3: D_A {D_A:.4f}, E_A {E_A:.4f}, D_B {D_B:.4f}, E_B {E_B:.4f}, ΔD {DD3:.4f}, ΔE {DE3:.4f}, "
      f"ΔV {DV3:.4f}, brann {BRANN:.4f}, total uten {TOT_UTEN:.4f}, med {TOT_MED:.4f}")
print(f"E4: P0 {P0_4:.4f}, pool {P_POOL:.4f} n {N_POOL:.4f}, andel {ANDEL:.6f}, ΔG {DG:.4f}, ΔB {DB:.4f}, "
      f"sep {P_SEP:.4f} n {N_SEP:.4f}, reaksjon {REAK:.6f}, avvik {G_AVVIK:.4f}")
print(f"E5: ρ {RHO:.6f}, 1−ρ {RHO_D:.6f}, PV(F) {PVF:.4f}, D0 {D0:.4f}, E0 {E0:.4f}, put {PUT:.4f}, "
      f"y {Y5:.6f}, r_D {RD5:.6f}, EL {EL5:.6f}, RP {RP5:.6f}, r_A {RA5:.6f}, r_E {RE5:.6f}")
print(f"E6: alene {MAX_ALENE}, rival {MAX_RIVAL}, vinner {VINNER} til {PRIS6:.0f}, ΔC {D_VINNER:.0f} "
      f"(mot alt {D_VINNER_ALT:+.0f}), ΔD {D_MAAL:.0f}, total {D_TOT:.0f} (Brisk {D_TOT_BRISK:.0f})")
