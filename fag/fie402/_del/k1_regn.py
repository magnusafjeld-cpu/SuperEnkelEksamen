# Skribent K1 (1. desember 2026): kortsvar som tekstdelen i en regneoppgave, pluss
# kapitalstruktur verbalt. Kildesettene del1-k1, del2-k1 og del3-k1 lånes i sin helhet
# av kortsvarsettene (kort-f7, kort-t1 til kort-t4), så de vises aldri selv.
# Alle tall i casene regnes her. Studenten regner ingenting.
# Kjør: python3 -I fag/fie402/_del/k1_regn.py
import json, os

MAPPE = os.path.dirname(os.path.abspath(__file__))
f1 = lambda x: f"{x:,.1f}"
f2 = lambda x: f"{x:,.2f}"
f4 = lambda x: f"{x:.4f}"
pct = lambda x, d=2: f"{100 * x:.{d}f}%"

BUDSJETT = "<p>(No calculations are needed. 2-3 sentences per question should be enough.)</p>"

# ---------------- T1 Myers-Majluf: Fjordlys Medtech ----------------
N1, GOD1, DÅRLIG1, P1, I1, V1 = 10.0, 800.0, 200.0, 0.5, 100.0, 130.0
npv1 = V1 - I1
pre1 = (P1 * GOD1 + (1 - P1) * DÅRLIG1) / N1                    # kurs før kunngjøring
pool1 = (P1 * GOD1 + (1 - P1) * DÅRLIG1 + V1 - I1) / N1          # (10 + n)P = E + 130, nP = 100
n1 = I1 / pool1
andel1 = N1 / (N1 + n1)
god_etter = andel1 * (GOD1 + V1)
dårlig_etter = andel1 * (DÅRLIG1 + V1)
overføring1 = (GOD1 + V1) * (1 - andel1) - I1
bare_dårlig1 = (DÅRLIG1 + V1 - I1) / N1
fall1 = bare_dårlig1 / pre1 - 1
assert abs(pool1 - 53) < 1e-9 and abs(pre1 - 50) < 1e-9 and abs(bare_dårlig1 - 23) < 1e-9
assert overføring1 > npv1 and god_etter < GOD1 and dårlig_etter > DÅRLIG1

T1 = {
    "title": "Equity issue with private information",
    "points": 12, "topic": "Security issues, asymmetric information", "chapters": [12, 13],
    "merke": "Tekstdel: hvorfor den gode firmaen dropper prosjektet og hvorfor risikofri gjeld løser det · ny runde fra prediksjon 2 og 4",
    "body": (
        f"<p>Fjordlys Medtech ASA has 10 million shares, no debt and no cash. Its managers know whether its existing "
        f"assets are worth NOK {GOD1:.0f} million (good) or NOK {DÅRLIG1:.0f} million (bad); outside investors think each is "
        f"equally likely, so the share trades at NOK {pre1:.0f}. A new project costs NOK {I1:.0f} million and is worth NOK "
        f"{V1:.0f} million in either type (NPV {npv1:.0f}). It can only be financed by selling new shares at a fair price "
        f"given what investors believe. The managers act for the existing shareholders.</p>"
        f"<p>An analyst has worked out the numbers. If investors expect both types to issue, the shares sell at NOK "
        f"{pool1:.0f} and the existing shareholders keep {pct(andel1)} of the firm. Their stake is then worth NOK "
        f"{f1(god_etter)} million in a good firm (against {GOD1:.0f} without the issue) and NOK {f1(dårlig_etter)} million "
        f"in a bad firm (against {DÅRLIG1:.0f}). If only a bad firm issues, the shares sell at NOK {bare_dårlig1:.0f}.</p>"
        f"<p>a) Why does a good firm pass up a project with a positive NPV of {npv1:.0f}? (4 points)</p>"
        f"<p>b) Use the case to explain why a firm's share price falls when it announces an equity issue. (4 points)</p>"
        f"<p>c) Would the good firm invest if it could borrow NOK {I1:.0f} million risk-free or had the cash itself? "
        f"Why? (4 points)</p>" + BUDSJETT),
    "solution": (
        f"<p><b>a) The issue transfers more than the NPV to the new shareholders.</b> At NOK {pool1:.0f} a good firm's "
        f"shares are underpriced, since the price averages in the bad firm. New shareholders pay {I1:.0f} for a stake "
        f"worth {f2(overføring1 + I1)}, a wealth transfer of {f2(overføring1)} from the old shareholders, which is more "
        f"than the NPV of {npv1:.0f}. The old shareholders would end up with {f1(god_etter)} instead of {GOD1:.0f}, so "
        f"the managers <b>forgo a positive-NPV project</b> (underinvestment).</p>"
        f"<p><b>b) Only the bad firm wants to issue, so an issue reveals the bad type.</b> A bad firm gains "
        f"({f1(dårlig_etter)} against {DÅRLIG1:.0f}) because its shares are overpriced. Rational investors anticipate "
        f"this (adverse selection, «lemons»), so they treat an announced issue as news that the firm is bad and value it "
        f"as such: the price falls from {pre1:.0f} to {bare_dårlig1:.0f} ({pct(fall1, 0)}). The fall is not about the "
        f"project, which has a positive NPV; it is about what the decision to issue reveals.</p>"
        f"<p><b>c) Yes.</b> Risk-free debt is worth {I1:.0f} whatever the firm's type, so its price cannot be wrong: "
        f"nothing is transferred and the good firm keeps the full NPV. Cash needs no outside investor at all and reveals "
        f"nothing. This is the <b>pecking order</b>: internal funds first, then (safe) debt, then equity as a last "
        f"resort, because the less a security's value depends on the managers' private information, the less it can be "
        f"mispriced (recording 18, 48:05; recording 04, 1:31:05).</p>"),
    "criteria": [
        "a) 4 points: the pooled price makes a good firm's shares underpriced (2); the transfer to new shareholders exceeds the NPV, so the good firm forgoes a positive-NPV project (2). «It loses money» without why earns 1.",
        "b) 4 points: only the bad firm wants to issue because its shares are overpriced (2); rational investors anticipate this and read the issue as a signal of the bad type, so the price falls (here 50 to 23) (2). Saying the project is bad is wrong.",
        "c) 4 points: risk-free debt is worth the same for both types, so it cannot be mispriced and nothing is transferred (2); cash needs no outside investor and reveals nothing, so the good firm invests (1); names the pecking order (1). The name alone earns at most 1.",
    ],
}

# ---------------- T2 Gjeldsoverheng: Kvitfjell Hotell ----------------
F2, GODT2, DÅRLIG2, I2, X2 = 100.0, 150.0, 60.0, 16.0, 20.0
eq0 = 0.5 * max(GODT2 - F2, 0) + 0.5 * max(DÅRLIG2 - F2, 0)
d0 = 0.5 * min(GODT2, F2) + 0.5 * min(DÅRLIG2, F2)
eq1 = 0.5 * max(GODT2 + X2 - F2, 0) + 0.5 * max(DÅRLIG2 + X2 - F2, 0)
d1 = 0.5 * min(GODT2 + X2, F2) + 0.5 * min(DÅRLIG2 + X2, F2)
npv2 = X2 - I2
gevinst_eq = eq1 - eq0 - I2
gevinst_d = d1 - d0
assert abs(gevinst_eq + gevinst_d - npv2) < 1e-9 and gevinst_eq < 0 < npv2
# Reforhandling: pålydende F' med prosjektet. Aksjonærene: 0.5(170 - F') - 16 >= 25. Kreditorene: 0.5F' + 40 >= 80.
f_maks = (GODT2 + X2) - 2 * (eq0 + I2)
f_min = 2 * (d0 - 0.5 * (DÅRLIG2 + X2))
assert abs(f_maks - 88) < 1e-9 and abs(f_min - 80) < 1e-9
# Uten konkursrisiko (dårlig tilstand 110): aksjonærene får hele prosjektet.
eq0b = 0.5 * (GODT2 - F2) + 0.5 * (110 - F2)
eq1b = 0.5 * (GODT2 + X2 - F2) + 0.5 * (110 + X2 - F2)
assert abs(eq1b - eq0b - I2 - npv2) < 1e-9

T2 = {
    "title": "Debt overhang",
    "points": 12, "topic": "Agency costs of debt", "chapters": [10],
    "merke": "Tekstdel: gjeldsoverheng med nøkkelsetningen og reforhandling · navngitt kandidat i opptak 04",
    "body": (
        f"<p>Kvitfjell Hotell AS has a bond with face value NOK {F2:.0f} million due next year. Next year its hotel will be "
        f"worth NOK {GODT2:.0f} million if tourism recovers and NOK {DÅRLIG2:.0f} million if it does not, each with "
        f"probability 50%. Ignore discounting and taxes. The hotel can build a spa for NOK {I2:.0f} million today, paid by "
        f"the shareholders, that adds NOK {X2:.0f} million to the hotel's value next year in both states (NPV +{npv2:.0f}).</p>"
        f"<p>The CFO has done the numbers: with the spa the equity rises from {f1(eq0)} to {f1(eq1)} and the bond from "
        f"{f1(d0)} to {f1(d1)}.</p>"
        f"<p>a) Will the shareholders pay for the spa? Use the numbers to explain. (4 points)</p>"
        f"<p>b) Would your answer change if the hotel were worth NOK 110 million in the bad state instead of {DÅRLIG2:.0f}? "
        f"Why? (4 points)</p>"
        f"<p>c) How could the bondholders and shareholders agree to build the spa? Why would the bondholders accept? "
        f"(4 points)</p>" + BUDSJETT),
    "solution": (
        f"<p><b>a) No.</b> The shareholders pay {I2:.0f} but their equity rises by only {f1(eq1 - eq0)}, a loss of "
        f"{f1(-gevinst_eq)}. In the bad state the hotel is in default, so the extra {X2:.0f} goes to the bondholders, "
        f"whose bond rises by {f1(gevinst_d)}. The firm <b>forgoes a positive-NPV project</b> because the existing debt "
        f"captures most of the gain: debt overhang (recording 04, 44:31). Check: {f1(gevinst_eq)} + {f1(gevinst_d)} = "
        f"+{npv2:.0f} = NPV.</p>"
        f"<p><b>b) Yes, they would build it.</b> At 110 the bond is paid in full in both states, so it is risk-free and "
        f"gains nothing from the spa. The shareholders receive the whole {X2:.0f} in both states and earn the NPV of "
        f"+{npv2:.0f}. Debt overhang needs default risk: the project's payoff must partly go to the creditors.</p>"
        f"<p><b>c) Renegotiate the debt.</b> The bondholders can write the face value down so that the shareholders keep "
        f"enough of the gain. Any face value between {f_min:.0f} and {f_maks:.0f} works: the bondholders still get at "
        f"least the {f1(d0)} they have today and the shareholders at least break even. The bondholders accept because "
        f"without the spa they get {f1(d0)}; sharing a positive NPV beats leaving it unused. Also accepted: new senior "
        f"or secured debt for the project, a debt-for-equity swap. Renegotiation is harder with many dispersed "
        f"bondholders (holdout problem).</p>"),
    "criteria": [
        "a) 4 points: no, the shareholders pay 16 but gain only 10 (1); in the bad state the gain goes to the bondholders (+10) (1); the key sentence that the firm forgoes a positive-NPV project because existing debt captures the gain (2).",
        "b) 4 points: yes (1); with 110 the debt is risk-free, so the bondholders gain nothing and the shareholders get the whole 20, NPV +4 (2); debt overhang requires default risk (1).",
        "c) 4 points: renegotiate or write down the debt so the shareholders keep enough of the gain (2); the bondholders accept because a share of the positive NPV beats the status quo (2). Not required, but good: the range 80 to 88, senior or secured debt (recording 04, 45:12), a debt-for-equity swap or the holdout problem.",
    ],
}

# ---------------- T3 IPO-underprising: vinnerens forbannelse ----------------
PRIS3, GOD3, DÅRLIG3, TILDELT3, BESTILT3 = 20.0, 24.0, 18.0, 0.40, 1000.0
r_god, r_dårlig = GOD3 / PRIS3 - 1, DÅRLIG3 / PRIS3 - 1
snitt3 = 0.5 * r_god + 0.5 * r_dårlig
inv_god, inv_dårlig = TILDELT3 * BESTILT3, BESTILT3
gevinst3 = 0.5 * inv_god * r_god + 0.5 * inv_dårlig * r_dårlig
avkastning3 = gevinst3 / (0.5 * inv_god + 0.5 * inv_dårlig)
assert abs(snitt3 - 0.05) < 1e-12 and avkastning3 < 0

T3 = {
    "title": "IPO underpricing",
    "points": 12, "topic": "Security issues, IPO", "chapters": [14],
    "merke": "Tekstdel: vinnerens forbannelse og hvem som betaler underprisingen · ny runde fra prediksjon 3",
    "body": (
        f"<p>Over the years, half of all IPOs on a small exchange have been priced at NOK {PRIS3:.0f} and closed their first "
        f"day at NOK {GOD3:.0f} (+{pct(r_god, 0)}); the other half closed at NOK {DÅRLIG3:.0f} ({pct(r_dårlig, 0)}). The "
        f"average first-day return is thus +{pct(snitt3, 0)}. Informed investors know which IPOs are good and order only "
        f"those, so good IPOs are oversubscribed and uninformed investors receive {pct(TILDELT3, 0)} of the shares they "
        f"order. In bad IPOs they receive everything they order.</p>"
        f"<p>An uninformed investor who orders NOK {BESTILT3:,.0f} in every IPO earns on average {pct(avkastning3)} on the "
        f"money actually invested.</p>"
        f"<p>a) Why does the uninformed investor lose money although the average IPO rises {pct(snitt3, 0)} on the first "
        f"day? (4 points)</p>"
        f"<p>b) What must issuers do to keep uninformed investors buying? Why does the market need them? (4 points)</p>"
        f"<p>c) Who bears the cost of underpricing? Is it a sign that the underwriter is cheating the firm? (4 points)</p>"
        + BUDSJETT),
    "solution": (
        f"<p><b>a) The winner's curse.</b> The uninformed investor gets few shares when the IPO is good (it is "
        f"oversubscribed by the informed) and all the shares when it is bad. The allocation is therefore weighted toward "
        f"bad IPOs: NOK {inv_god:,.0f} invested at +{pct(r_god, 0)} against NOK {inv_dårlig:,.0f} at {pct(r_dårlig, 0)}, "
        f"which gives {pct(avkastning3)} on the money invested. The average first-day return weights each IPO equally; "
        f"the uninformed investor's return weights them by what was actually allocated.</p>"
        f"<p><b>b) Underprice more.</b> The issue price must be low enough that uninformed investors break even after "
        f"the rationing, otherwise they stop buying. The informed investors alone do not have enough capital to buy "
        f"whole issues, so without the uninformed many IPOs would fail. Underpricing is the price of keeping them in the "
        f"market (Rock's model).</p>"
        f"<p><b>c) The firm's old owners.</b> They sell shares below what the market pays a day later: money left on "
        f"the table, which comes out of their wealth. It is not cheating: underpricing is a cost of the information gap "
        f"between investors and is needed for the IPO to succeed. Also accepted: underpricing as the underwriter's "
        f"insurance premium under a firm commitment (recording 07, 1:22:06). Kurbatov rejects conflicts of interest as "
        f"the main explanation (recording 07, 1:05:12): the main reason is the winner's curse.</p>"),
    "criteria": [
        "a) 4 points: names the winner's curse (1); the uninformed get a small allocation in good IPOs and a full one in bad IPOs, because the informed crowd them out of the good ones (2); so their return weights bad IPOs more than the simple average does (1).",
        "b) 4 points: issuers must underprice enough that the uninformed break even after rationing (2); the informed cannot buy whole issues alone, or without the uninformed many IPOs, especially of good firms, would not happen (recording 07, 1:13:51) (2).",
        "c) 4 points: the old owners bear it, money left on the table (2); it is a cost of asymmetric information needed to keep the uninformed in, not cheating (2). A conflict of interest with the underwriter as the main reason earns at most 1.",
    ],
}

# ---------------- T4 ρ mot reell sannsynlighet: Sørvik Ferjer ----------------
F4, OPP4, NED4, V04, RF4, REELL4 = 300.0, 420.0, 240.0, 345.0, 0.05, 0.15
rho_opp = (V04 * (1 + RF4) - NED4) / (OPP4 - NED4)
rho_def = 1 - rho_opp
D4 = (rho_opp * F4 + rho_def * NED4) / (1 + RF4)
put4 = rho_def * (F4 - NED4) / (1 + RF4)
safe4 = F4 / (1 + RF4)
assert abs(D4 + put4 - safe4) < 1e-9 and rho_def > REELL4

T4 = {
    "title": "Risk-neutral and real probabilities",
    "points": 12, "topic": "Credit risk, risk-neutral valuation", "chapters": [22, 24],
    "merke": "Tekstdel: hvorfor ρ er høyere enn den reelle sannsynligheten · ny runde fra prediksjon 2 og 4 (tapt begge ganger)",
    "body": (
        f"<p>Sørvik Ferjer ASA has one zero-coupon bond with face value NOK {F4:.0f} million due in one year. Its assets "
        f"trade at NOK {V04:.0f} million today and will be worth NOK {OPP4:.0f} million next year if the economy grows and "
        f"NOK {NED4:.0f} million in a recession, when the bond defaults. The risk-free rate is {pct(RF4, 0)}.</p>"
        f"<p>From the asset price you have found a risk-neutral probability of default of {pct(rho_def)}, a bond value of "
        f"NOK {f2(D4)} million and a value of NOK {f2(put4)} million for a put on the assets with strike {F4:.0f}. "
        f"Economists put the probability of a recession at {pct(REELL4, 0)}.</p>"
        f"<p>a) Why is the risk-neutral probability of default so much higher than {pct(REELL4, 0)}? (4 points)</p>"
        f"<p>b) A pension fund holds all the bonds and buys the put. Why is its position worth NOK {f2(safe4)} million "
        f"whatever anyone believes about a recession? (4 points)</p>"
        f"<p>c) Suppose instead that Sørvik would default only if a ferry sank, an accident unrelated to the state of "
        f"the economy. Would you then expect the risk-neutral probability of default to be far from "
        f"the real one? Why? (4 points)</p>" + BUDSJETT),
    "solution": (
        f"<p><b>a) ρ is not a forecast; it contains a risk premium.</b> Default happens in a recession, a bad state for "
        f"the whole economy when an extra krone is worth the most to investors. Investors pay more for payoffs in that "
        f"state and demand compensation for losing money in it. Pricing with r<sub>f</sub> therefore puts extra weight "
        f"on the bad state: {pct(rho_def)} is the probability under which the market prices look fair when discounted "
        f"at r<sub>f</sub>, not the economists' {pct(REELL4, 0)} (recording 13, 40:46 to 41:52).</p>"
        f"<p><b>b) The position is risk-free.</b> The bonds pay {F4:.0f} or {NED4:.0f} and the put pays 0 or "
        f"{F4 - NED4:.0f}, so together they pay {F4:.0f} in both states. The same payoff can be bought as a government "
        f"bond for {F4:.0f}/{1 + RF4:.2f} = {f2(safe4)}, so <b>no arbitrage</b> fixes the price "
        f"({f2(D4)} + {f2(put4)} = {f2(safe4)}). Beliefs and risk preferences never enter, just as a risky bond plus a "
        f"CDS is a riskless bond (recording 13, 32:35 to 33:03; risky debt = risk-free debt plus a written put, "
        f"recording 18, 1:03:55).</p>"
        f"<p><b>c) No, ρ would be close to the real probability.</b> A sinking ferry is idiosyncratic: it does not "
        f"happen in bad times for the economy. Investors can diversify it away, so they demand no risk premium for "
        f"it. With no premium, the risk-neutral and real probabilities coincide (approximately). The credit spread "
        f"only covers expected default losses. Only systematic risk is priced, the same logic as in CAPM.</p>"),
    "criteria": [
        "a) 4 points: bond prices contain a risk premium, so the probability that makes them fair at r_f exceeds the real one; ρ is not a forecast (2); default happens in a recession, when money is worth the most, so that state gets extra weight (2). «Investors are risk-averse» alone earns 1.",
        "b) 4 points: bonds plus put pay 300 in both states, so the position is risk-free (2); no arbitrage gives 300/1.05 = 285.71, independent of beliefs and risk preferences (2). Saying the put alone is risk-free is wrong.",
        "c) 4 points: ρ is close to the real probability (1); the risk is idiosyncratic and diversifiable, not linked to bad times (2); so investors demand no risk premium and only systematic risk is priced (1).",
    ],
}

# ---------------- T5 Gjeld og egenkapital som opsjoner: Granitt Bygg ----------------
F5, V05 = 500.0, 600.0
T5 = {
    "title": "Debt and equity as options",
    "points": 12, "topic": "Options, capital structure", "chapters": [23, 24],
    "merke": "Tekstdel: egenkapital som call og gjeld som put og hva mer risiko gjør · ny runde fra prediksjon 4",
    "body": (
        f"<p>Granitt Bygg ASA has one zero-coupon bond with face value NOK {F5:.0f} million due in one year and pays no "
        f"dividends before then. Its assets are worth NOK {V05:.0f} million today. If the assets are worth less than "
        f"{F5:.0f} next year, the bondholders take them over.</p>"
        f"<p>a) Write Granitt's equity and its bond as positions in options on the firm's assets and a risk-free bond. "
        f"(4 points)</p>"
        f"<p>b) Management replaces some safe contracts with risky ones. The market value of the assets stays at NOK "
        f"{V05:.0f} million, but their volatility rises sharply. What happens to the value of the equity and of the bond? "
        f"Use the option view. (4 points)</p>"
        f"<p>c) Why do shareholders of a firm close to default welcome risk more than shareholders of a firm with little "
        f"debt? (4 points)</p>" + BUDSJETT),
    "solution": (
        f"<p><b>a) Equity is a call; debt is risk-free debt plus a written put.</b> At maturity the shareholders get "
        f"max(V − {F5:.0f}, 0): a European call on the assets with strike {F5:.0f}. The bondholders get "
        f"min(V, {F5:.0f}) = {F5:.0f} − max({F5:.0f} − V, 0): a risk-free bond with face {F5:.0f} minus a put on the "
        f"assets. They have in effect written the put to the shareholders, who can hand over the assets instead of "
        f"paying (limited liability). Equivalently D = V − C. Put-call parity ties it together: "
        f"V = C + PV({F5:.0f}) − P.</p>"
        f"<p><b>b) Equity rises and the bond falls by the same amount.</b> Higher volatility raises the value of both the "
        f"call and the put. The shareholders hold the call and gain; the bondholders are short the put and lose. Since "
        f"the assets are still worth {V05:.0f}, nothing is created: it is a <b>wealth transfer from bondholders to "
        f"shareholders</b> (risk-shifting or asset substitution).</p>"
        f"<p><b>c) Their call is near or out of the money.</b> Near default the shareholders get the upside of a risky bet "
        f"while the bondholders bear most of the downside, so more risk raises the equity's value: gambling for "
        f"resurrection. With little debt the call is deep in the money, equity behaves like the assets themselves "
        f"(E ≈ V − PV(F)) and the shareholders bear almost all of the downside, so extra risk adds little or nothing. "
        f"This is why bondholders demand covenants that restrict risk-taking.</p>"),
    "criteria": [
        "a) 4 points: equity is a call on the assets with strike 500 (2); debt is a risk-free bond minus a put, that is risk-free debt plus a written put (or V − C) (2). «Risk-free debt minus a written put» gets the sign wrong.",
        "b) 4 points: higher volatility raises the call and the put (1); equity rises and the bond falls (1); with the asset value unchanged it is a wealth transfer from bondholders to shareholders, risk-shifting (2).",
        "c) 4 points: near default the call is at or out of the money, so shareholders keep the upside and bondholders bear the downside (2); with little debt equity is like the assets and shareholders bear the downside themselves (1); names gambling for resurrection or covenants (1).",
    ],
}

# ---------------- T6 Realopsjon: Solberg Datasenter ----------------
NÅ6, VENT6, CF6 = 12.0, 18.0, 25.0
T6 = {
    "title": "The option to wait",
    "points": 12, "topic": "Real options", "chapters": [25],
    "merke": "Tekstdel: hvor verdien av å vente kommer fra, lav σ og en konkurrent · ny runde fra prediksjon 3",
    "body": (
        f"<p>Solberg Datasenter AS can build a data centre today. Demand will become known in one year. Using "
        f"risk-neutral probabilities from a traded company with the same demand risk, the CFO finds an NPV of "
        f"+{NÅ6:.0f} million NOK for building today. If Solberg instead waits a year and builds only if demand turns out "
        f"high, the NPV measured today is +{VENT6:.0f} million. By waiting, Solberg gives up the first year's cash flow of "
        f"NOK {CF6:.0f} million.</p>"
        f"<p>a) Where does the extra value of waiting come from, given that waiting costs NOK {CF6:.0f} million? "
        f"Should Solberg build now or wait? (4 points)</p>"
        f"<p>b) What would happen to the value of waiting if there were almost no uncertainty about demand? (4 points)</p>"
        f"<p>c) A competitor announces that it may build a data centre in the same region next year. How could that "
        f"change Solberg's decision? (4 points)</p>" + BUDSJETT),
    "solution": (
        f"<p><b>a) From the right to decide after the uncertainty is resolved.</b> If Solberg waits, it invests only "
        f"when demand is high and avoids the loss in the low state. The option gives the right but not the obligation to "
        f"invest, so the bad outcome is cut off. The source of the value is the uncertainty itself: building today locks "
        f"in the investment in both states. Here the value of avoiding the bad state outweighs the {CF6:.0f} lost, so "
        f"waiting is worth {VENT6:.0f} − {NÅ6:.0f} = {VENT6 - NÅ6:.0f} more: wait, even though NPV today is "
        f"positive. The right test is NPV now against the value of waiting, not NPV &gt; 0.</p>"
        f"<p><b>b) It would shrink toward zero.</b> With little uncertainty there is little news to wait for: both "
        f"states lead to the same decision, so the option has (almost) no value. Waiting then only delays the cash flows "
        f"and loses the {CF6:.0f}, so Solberg should build now if the NPV is positive (recording 14, 46:24).</p>"
        f"<p><b>c) It raises the cost of waiting.</b> If the competitor builds, Solberg may lose part of the high-demand "
        f"market, so the payoff from waiting falls. The value of waiting can then drop below +{NÅ6:.0f} and Solberg "
        f"should build now to pre-empt the rival (recording 14, 8:39). Options are worth most when the firm keeps them exclusively; a shared "
        f"option can be lost.</p>"),
    "criteria": [
        "a) 4 points: the firm decides after demand is known and invests only in the high state (2); right but not obligation, so the bad state is cut off and uncertainty is the source of the value (1); compares 18 with 12 and concludes wait, not just NPV > 0 (1).",
        "b) 4 points: the option value goes to (near) zero because both states give the same decision (2); waiting then only costs the first cash flow, so build now if NPV > 0 (2).",
        "c) 4 points: the competitor raises the cost of waiting or lowers the payoff from waiting (2); the value of waiting can fall below 12, so build now to pre-empt (2).",
    ],
}

# ---------------- T7 Coinsurance: Nordvik Fisk og Sørvik Olje ----------------
F7, HØY7, LAV7 = 100.0, 200.0, 50.0
d_hver = 0.5 * F7 + 0.5 * LAV7
e_hver = 0.5 * (HØY7 - F7)
tilst = [(0.25, 2 * HØY7), (0.5, HØY7 + LAV7), (0.25, 2 * LAV7)]
d_fus = sum(p * min(v, 2 * F7) for p, v in tilst)
e_fus = sum(p * max(v - 2 * F7, 0) for p, v in tilst)
assert abs(d_fus + e_fus - 2 * (d_hver + e_hver)) < 1e-9
endring7 = d_fus - 2 * d_hver

T7 = {
    "title": "A merger without synergies",
    "points": 12, "topic": "Mergers and acquisitions, coinsurance", "chapters": [26],
    "merke": "Tekstdel: coinsurance og hvem som vinner når to firma med gjeld slås sammen · hintet i opptak 16",
    "body": (
        f"<p>Nordvik Fisk ASA and Sørvik Olje ASA each have a zero-coupon bond with face value NOK {F7:.0f} million due "
        f"next year. Each firm will be worth NOK {HØY7:.0f} million or NOK {LAV7:.0f} million next year with probability 50%, "
        f"independently of the other. Ignore discounting and taxes and assume investors are risk-neutral. The two firms "
        f"merge; the merged firm takes over both bonds (total face value {2 * F7:.0f}). There are no synergies.</p>"
        f"<p>Before the merger each bond is worth {f1(d_hver)} and each firm's equity {f1(e_hver)}. After the merger the "
        f"bonds are worth {f1(d_fus)} together and the equity {f1(e_fus)}.</p>"
        f"<p>a) Who gains and who loses from the merger? Why? (4 points)</p>"
        f"<p>b) Why might the CEOs still push for this merger? (4 points)</p>"
        f"<p>c) How could the shareholders of the merged firm win back what they lost? (4 points)</p>" + BUDSJETT),
    "solution": (
        f"<p><b>a) The bondholders gain {f1(endring7)} and the shareholders lose the same.</b> Total value is unchanged "
        f"({f1(d_fus + e_fus)}), since there are no synergies. Before, each bond defaulted whenever its own firm was "
        f"worth {LAV7:.0f}. After the merger one firm's surplus covers the other's shortfall, so the bonds default only "
        f"when both firms do badly: <b>coinsurance</b>. The debt becomes safer. That value comes from the "
        f"shareholders: a wealth transfer (recording 16, 1:28:43 to 1:31:43).</p>"
        f"<p><b>b) Diversification helps the managers, not the shareholders.</b> A larger, less risky firm protects the "
        f"CEOs' jobs, pay and prestige (empire building) and lowers the risk on their undiversified human capital. The "
        f"shareholders can diversify by holding both stocks at no cost, so the merger gives them nothing and here costs "
        f"them {f1(endring7)}.</p>"
        f"<p><b>c) Increase the debt after the merger.</b> The merged firm is safer and can carry more debt. Issuing new "
        f"debt and paying the proceeds out (dividend or buyback) makes the existing bonds riskier again and moves the "
        f"value back to the shareholders. With corporate taxes the extra debt also adds tax shields. Note: covenants in "
        f"the old bonds that restrict new debt would block this.</p>"),
    "criteria": [
        "a) 4 points: bondholders gain 25 and shareholders lose 25, total value unchanged (1); explains coinsurance, the term is not required: default only when both firms do badly, so the debt is safer (2); the gain to bondholders is a transfer from shareholders, no value created (1).",
        "b) 4 points: diversification or size benefits the managers: job security, pay, empire building, undiversified human capital (2); shareholders can diversify themselves, so they gain nothing (2).",
        "c) 4 points: issue more debt after the merger (2); paying it out makes the old bonds riskier and transfers value back, plus tax shields with taxes (2).",
    ],
}

# ---------------- T8 Tolkning av WACC og APV: Lyngdal Vind ----------------
RU8, RD8, TAU8, DV8, FCF8 = 0.09, 0.05, 0.25, 0.40, 85.0
RE8 = RU8 + DV8 / (1 - DV8) * (RU8 - RD8)
WACC8 = (1 - DV8) * RE8 + DV8 * RD8 * (1 - TAU8)
VL8, VU8 = FCF8 / WACC8, FCF8 / RU8
TS8 = VL8 - VU8
assert abs(WACC8 - 0.085) < 1e-12 and abs(VL8 - 1000) < 1e-9

T8 = {
    "title": "Interpreting the cost of capital",
    "points": 12, "topic": "Valuation with leverage", "chapters": [17, 18, 19],
    "merke": "Tekstdel: halen etter WACC og APV («interpret») · verdsetting i noen form 90 %",
    "body": (
        f"<p>Lyngdal Vind AS values a wind farm that generates a free cash flow of NOK {FCF8:.0f} million a year forever. "
        f"It keeps debt at {pct(DV8, 0)} of the project's value. The unlevered cost of capital is {pct(RU8, 0)}, the cost "
        f"of debt {pct(RD8, 0)} and the tax rate {pct(TAU8, 0)}. The analyst finds r<sub>E</sub> = {pct(RE8)}, "
        f"r<sub>wacc</sub> = {pct(WACC8, 1)}, V<sup>L</sup> = {VL8:,.0f} with the WACC method and V<sup>U</sup> = "
        f"{f2(VU8)} plus PV(tax shields) = {f2(TS8)} with APV, also {VL8:,.0f}.</p>"
        f"<p>a) Why is r<sub>wacc</sub> below r<sub>U</sub> while r<sub>E</sub> is above it? (4 points)</p>"
        f"<p>b) The CFO says: «The project will be financed with debt, so we should discount its cash flows at the "
        f"{pct(RD8, 0)} borrowing rate.» Why is that wrong? (4 points)</p>"
        f"<p>c) In the APV, why are the tax shields discounted at r<sub>U</sub> and not at r<sub>D</sub>? What would "
        f"change if the debt were instead fixed at NOK 400 million forever? (4 points)</p>" + BUDSJETT),
    "solution": (
        f"<p><b>a) Only the tax shield lowers the WACC.</b> Without taxes the WACC equals r<sub>U</sub> = "
        f"{pct(RU8, 0)} (MM II): leverage moves risk from the firm to the equity, so r<sub>E</sub> rises to "
        f"{pct(RE8)} because the shareholders bear more risk per krone. The cheaper debt exactly offsets it. With "
        f"taxes the interest is deductible, so the after-tax cost of debt is {pct(RD8 * (1 - TAU8), 2)} and "
        f"r<sub>wacc</sub> falls to {pct(WACC8, 1)}: the gap to r<sub>U</sub> is the value of the tax shield "
        f"(PV {f2(TS8)}).</p>"
        f"<p><b>b) The discount rate reflects the risk of the cash flows, not how they are financed.</b> The wind farm's "
        f"cash flows are risky whatever the financing, so they must be discounted at a rate for that risk "
        f"(r<sub>U</sub>, or r<sub>wacc</sub> with the tax effect). Cheap debt raises the risk and the required return "
        f"of the equity; it does not make the project safer. The financing matters only through the tax shield, which "
        f"WACC and APV already include.</p>"
        f"<p><b>c) With constant D/V the debt moves with the project's value,</b> so the tax shields have the same risk "
        f"as the assets and are discounted at r<sub>U</sub>. If the debt were fixed at 400 forever, the tax shields "
        f"would be as safe as the debt payments and discounted at r<sub>D</sub>: PV = τD = {TAU8 * 400:.0f}, so "
        f"V<sup>L</sup> = {f2(VU8 + TAU8 * 400)}. D/V then changes with the project's value, so the formula-sheet WACC "
        f"with r<sub>E</sub> from the constant-D/E formula no longer applies directly. A WACC exists only through the "
        f"special permanent-debt formula, so APV is the natural method (recording 08, 1:19:40 «make sure they match "
        f"and interpret»; recording 10, 51:26; recording 09, 1:11:04).</p>"),
    "criteria": [
        "a) 4 points: leverage makes equity riskier, so r_E > r_U (MM II) (2); r_wacc < r_U only because of the interest tax shield, after-tax r_D (2). Saying «debt is cheap» without the tax effect earns 1.",
        "b) 4 points: the discount rate depends on the risk of the cash flows, not on the financing (2); debt raises r_E, so the financing matters only through the tax shield already in WACC or APV (2).",
        "c) 4 points: with constant D/V the debt and the tax shields move with firm value, so they have asset risk, r_U (2); with fixed debt they are as safe as the debt, discount at r_D, PV = τD = 100; the standard constant-D/V WACC no longer applies directly (2). Do not deduct for saying a special WACC exists.",
    ],
}

# ---------------- K1 Hakkeorden, teorioppgave ----------------
K1 = {
    "title": "Capital Structure",
    "points": 12, "topic": "Capital structure, pecking order", "chapters": [12, 13],
    "merke": "Som den andre teorioppgaven: kapitalstruktur verbalt, hakkeorden (25 %, opptak 04, 1:31:05) · ny runde fra prediksjon 2 og 4",
    "body": (
        "<p>The CFO of Hammerfest Havbruk ASA, a fish farmer, explains the firm's financing policy to the board: «We pay "
        "for new projects with retained earnings first, then with bank loans. We issue new shares only as a last "
        "resort. That is simply because share issues cost more in fees to the banks.»</p>"
        "<p>a) Give the main reason in the course why firms follow this order. Explain the mechanism. (4 points)</p>"
        "<p>b) Why is debt less affected by this problem than equity? Why is risk-free debt not affected at all? "
        "(4 points)</p>"
        "<p>c) Give two predictions of this theory that we observe in the data. (4 points)</p>" + BUDSJETT),
    "solution": (
        "<p><b>a) Asymmetric information, not fees.</b> Managers know more about the firm's value than outside "
        "investors. They prefer to issue shares when the shares are overvalued, so investors read an issue as bad news "
        "and pay less (adverse selection). A firm whose shares are undervalued would then sell them too cheaply and "
        "transfer value to the new shareholders; it may even forgo positive-NPV projects. Internal funds avoid the "
        "problem entirely, so they come first (Myers and Majluf; recording 04, 1:31:05).</p>"
        "<p><b>b) The value of debt depends less on the private information.</b> Debt has a fixed payoff and only loses "
        "in default, so it is less information-sensitive than equity, which bears all of the upside and downside. "
        "Risk-free debt is worth the same whatever the managers know, so it cannot be mispriced and nothing is "
        "transferred. Hence debt before equity.</p>"
        "<p><b>c) Two predictions:</b> (1) the share price falls when a firm announces an equity issue, "
        "while debt issues cause a small or even positive reaction (recording 04, 1:30:24); (2) profitable firms with plenty of internal cash use "
        "less debt, the opposite of what the trade-off theory predicts from their tax shields. Also accepted: firms "
        "hold cash (financial slack) to avoid issuing; equity issues are rare and concentrated after price run-ups.</p>"),
    "criteria": [
        "a) 4 points: asymmetric information between managers and investors (1); managers issue when shares are overvalued, so investors discount any issue (adverse selection) (2); an undervalued firm would transfer value to new shareholders or forgo good projects (1). Fees alone earn 0.",
        "b) 4 points: debt is less information-sensitive because its payoff is fixed (2); risk-free debt is worth the same for any type, so it cannot be mispriced and nothing is transferred (2).",
        "c) 4 points, 2 per prediction with its link to the theory: price fall on equity announcements; profitable firms have less debt; cash hoarding or financial slack; few equity issues. A prediction without the link earns 1.",
    ],
}

# ---------------- K2 Kostnader ved gjeld, teorioppgave ----------------
K2 = {
    "title": "The Costs of Debt",
    "points": 12, "topic": "Capital structure, costs of financial distress", "chapters": [8, 10, 11],
    "merke": "Som den andre teorioppgaven: ulemper ved gjeld (opptak 04, 4:56 og 26:24) · kapitalstruktur verbalt 25 %",
    "body": (
        "<p>The board of Vestland Verft ASA, a shipyard that builds specialised offshore vessels, wants to raise its "
        "debt from 10% to 60% of firm value to capture the interest tax shield.</p>"
        "<p>a) Name one direct and one indirect cost of financial distress. Why could the indirect costs be "
        "especially large for Vestland Verft? (4 points)</p>"
        "<p>b) Explain debt overhang. Why is it a cost of debt even if the firm never goes bankrupt? (4 points)</p>"
        "<p>c) Give one way in which more debt can make managers act in the shareholders' interest. Say what "
        "determines the optimal amount of debt. (4 points)</p>" + BUDSJETT),
    "solution": (
        "<p><b>a) Direct:</b> legal, court and adviser fees in bankruptcy or restructuring. <b>Indirect:</b> customers, "
        "suppliers and employees act on the risk of default. A shipyard sells long contracts with warranties, so "
        "customers will not order a vessel from a yard that may not finish it or honour the warranty; suppliers demand "
        "cash up front and skilled workers leave. Its specialised assets are worth little to others, so a fire sale "
        "recovers little. Indirect costs start before any default.</p>"
        "<p><b>b) With risky debt, part of the payoff from a new project goes to the creditors,</b> so shareholders who "
        "must pay for it refuse projects with a positive NPV. The key point: <b>the firm forgoes positive-NPV "
        "projects</b> (recording 04, 44:31). It is a cost even without bankruptcy, because the value of the lost "
        "projects disappears while the firm is merely in distress. Rational creditors price it in when the debt is "
        "issued, so the shareholders bear it.</p>"
        "<p><b>c) Debt disciplines managers:</b> interest payments commit the firm to pay out cash, leaving less free cash "
        "flow for empire building or perks (Jensen's free cash flow theory). The optimal debt balances the tax shield "
        "and the discipline against the costs of financial distress and the agency costs of debt (debt overhang, "
        "risk-shifting): the <b>trade-off theory</b>. For a shipyard with high distress costs the optimum is "
        "likely below 60%.</p>"),
    "criteria": [
        "a) 4 points: one direct cost (1) and one indirect cost (1); why indirect costs are large here: customers fear unfinished vessels or warranties, suppliers or workers leave, specialised assets sell cheaply (2).",
        "b) 4 points: the key sentence that the firm forgoes positive-NPV projects (2); because shareholders pay but part of the gain goes to existing creditors (1); the value is lost while the firm is merely in distress, without bankruptcy (1). Ex-ante pricing is a plus, not required.",
        "c) 4 points: debt commits the firm to pay out cash and reduces free cash flow for empire building (2); the optimum trades the tax shield and discipline against distress and agency costs (2).",
    ],
}

# ---------------- Sett og svar ----------------
SETT = {
    "del1-k1": [T8],
    "del2-k1": [K1, K2, T1, T2, T3],
    "del3-k1": [T4, T5, T6, T7],
}
SVAR = {}
for sid, liste in SETT.items():
    for i, ex in enumerate(liste, 1):
        ex["n"] = i
        SVAR[f"{sid}:{i}:"] = {"type": "tekst"}
        assert ex["points"] == 12
SETT = {sid: [{"n": e["n"], **{k: v for k, v in e.items() if k != "n"}} for e in l] for sid, l in SETT.items()}
json.dump(SETT, open(os.path.join(MAPPE, "k1.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(SVAR, open(os.path.join(MAPPE, "k1_svar.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("k1:", {s: len(l) for s, l in SETT.items()}, "svar", len(SVAR))
print(f"T1 pool {pool1:.4f} andel {andel1:.6f} god {god_etter:.4f} dårlig {dårlig_etter:.4f} overføring {overføring1:.4f} fall {fall1:.4f}")
print(f"T2 eq {eq0}->{eq1} d {d0}->{d1} F' {f_min}-{f_maks}")
print(f"T3 avkastning {avkastning3:.6f}")
print(f"T4 rho {rho_def:.6f} D {D4:.4f} put {put4:.4f} safe {safe4:.4f}")
print(f"T7 d {d_hver}/{d_fus} e {e_hver}/{e_fus}")
print(f"T8 rE {RE8:.6f} wacc {WACC8:.6f} VU {VU8:.4f} TS {TS8:.4f}")
