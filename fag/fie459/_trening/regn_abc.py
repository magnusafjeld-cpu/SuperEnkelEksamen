# -*- coding: utf-8 -*-
"""Regneoppgaver FIE459, pakke A til C: enkle utregninger i eksamensstil for
   forelesning 1 til 9 (temaene sf, eksternaliteter, stakeholder,
   forretningsmodell, investering og esg-priser).

   Laget 10. desember 2026. Foreleseren på Canvas: «Simple calculation may be
   required, you are allowed to bring a calculator.» Banken hadde ingen
   regneoppgaver. Disse er flervalg med fire tall, og hver har tallsvar, så
   leseren kan regne selv før alternativene vises («Regn selv først»).

     <prefiks>rNN  regneoppgave, stil 3 i Flyt (stammen høyst 45 ord), egen runde

   Bare formler og tall som står i kildene er brukt:
     sf-r01 til r03   S&S-tabellen (k1 § 1.7) og foil 29 i forelesning 9
                      (Max FV s.t. SEVmin, Max IV = FV + SEV, Max SEV s.t. FVmin)
     ext-r01          tofirmaeksempelet, foil 6 og 7 i forelesning 3 (k3 § 3.1)
     ext-r02, r03     Air France-KLM: avgift = karbonpris × utslipp, treff på EBIT
                      = avgift × (1 − videreføring), foil 39 til 42 og teksting
                      1:05 til 1:06 i forelesning 3 (k3 § 3.8)
     ext-r04          integrert verdi I = F + S + E, foil 32 i forelesning 3 (k3 § 3.6)
     stk-r01, r02     Hart og Zingales: stem rent hvis p_clean > p_dirty − λd
                      (artikkelen avsnitt 2, ligning 4 og talleksempelet 100/150/60)
     bm-r01, r02      DuPont og OCF/FCF, foil 33 til 35 i forelesning 6 (k6 § 6.5)
     inv-r01 til r03  porteføljeproblemet med utslipp, foil 4 og 7 i forelesning 8,
                      og Sharpe-raten (Ri − Rf)/σ, foil 17 i forelesning 9 (k8 § 8.1)
     esg-r01, r02     CAPM og alfa, foil 20 i forelesning 9 (k9 § 9.4)
     esg-r03          forventet mot realisert avkastning, foil 15 til 19 (k9 § 9.3)
     esg-r04          kontantstrømkanalen, foil 3 og 19 i forelesning 9 (k9 § 9.1)

   Forelesning 2, 5 og 7 har ingen tall eller formler å regne på, og har derfor
   ingen regneoppgaver.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 8."""
from trening_lib import *  # noqa: F401,F403

# =====================================================================
# sf · forelesning 1 (og foil 29 i forelesning 9)
# =====================================================================

statisk(
    "sf-r01", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: the SF 2.0 objective in the Schoenmaker and Schramade typology. Find the project SF 2.0 "
        "picks and the value of its objective.",
        "SF 2.0 optimises integrated value I = F + S + E. Each unit of S or E counts like a unit of F.",
        "<p><b>Step 1.</b> Compute I for each project.</p>"
        "<p><b>Step 2.</b> Pick the project with the higher I.</p>"
        "<p><b>Step 3.</b> Report that I, not the project's F.</p>",
    ),
    q="<p>Project X: F = 20, S = −4, E = −6. Project Y: F = 14, S = 2, E = −1.</p>"
      "<p>A firm following SF 2.0 picks one of them. What is the value of its objective for the "
      "chosen project?</p>",
    alternativer=[
        R("15, project Y", 15),
        F("20, project X",
          "That maximises F alone, which is finance as usual. SF 2.0 adds S and E to F.", 20),
        F("10, project X",
          "10 is X's integrated value, 20 − 4 − 6. Y's is higher, so SF 2.0 does not pick X.", 10),
        F("16, project Y",
          "That is F + S = 14 + 2 for Y. The environmental value of −1 is left out.", 16),
    ],
    kort="<p><b>15, project Y.</b> I(X) = 20 − 4 − 6 = 10, I(Y) = 14 + 2 − 1 = 15. SF 2.0 picks Y.</p>",
    full="<p><b>The objective.</b> SF 2.0 is stakeholder value, the triple bottom line: optimise "
         "integrated value I = F + S + E.</p>"
         "<p><b>Step 1.</b> I(X) = 20 − 4 − 6 = 10. I(Y) = 14 + 2 − 1 = 15.</p>"
         "<p><b>Step 2.</b> 15 &gt; 10, so the firm picks Y, although X has the higher F (20 against 14).</p>"
         "<p><b>Check.</b> Y gives up 6 of F but gains 6 of S and 5 of E: −6 + 6 + 5 = +5 = 15 − 10 ✓ "
         "Finance as usual and SF 1.0 would pick X on F alone.</p>"
         "<p><b>Remember:</b> SF 2.0 maximises I = F + S + E, so a lower-profit project can win.</p>",
    tall=tallsvar(enhet=""),
)

statisk(
    "sf-r02", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: the SF 1.0 objective, refined shareholder value. Find the project it picks and that "
        "project's financial value.",
        "SF 1.0: Max F subject to S and E. Social and environmental value enter only as a minimum "
        "that must be met (Max FV s.t. SEV ≥ SEVmin).",
        "<p><b>Step 1.</b> Drop every project that breaks the minimum on E.</p>"
        "<p><b>Step 2.</b> Among the rest, pick the highest F.</p>"
        "<p><b>Step 3.</b> Report its F.</p>",
    ),
    q="<p>Projects A, B and C have financial value F of 30, 24 and 18 and environmental value E of "
      "−8, −3 and +2 (S = 0).</p>"
      "<p>An SF 1.0 investor requires E of at least −5. What F does the chosen project deliver?</p>",
    alternativer=[
        R("24, project B", 24),
        F("30, project A",
          "A breaks the minimum (−8 &lt; −5). Ignoring the constraint is finance as usual.", 30),
        F("18, project C",
          "That maximises E. Making S and E the goal is SF 3.0, not SF 1.0.", 18),
        F("22, project A",
          "That maximises F + E (A: 30 − 8 = 22), the SF 2.0 objective.", 22),
    ],
    kort="<p><b>24, project B.</b> A fails the minimum (−8 &lt; −5). Of B and C, B has the higher F: "
         "24.</p>",
    full="<p><b>The objective.</b> SF 1.0 still maximises F. S and E enter only as a constraint, such "
         "as excluding the worst offenders: Max F subject to S and E.</p>"
         "<p><b>Step 1.</b> A has E = −8 &lt; −5 and is excluded. B (−3) and C (+2) pass.</p>"
         "<p><b>Step 2.</b> F<sub>B</sub> = 24 &gt; F<sub>C</sub> = 18, so the investor picks B.</p>"
         "<p><b>Check.</b> The other objectives pick differently: Max F picks A (30), Max F + E picks A "
         "(22 against 21 and 20), Max E picks C. Only SF 1.0 lands on B.</p>"
         "<p><b>Remember:</b> SF 1.0 is profit maximisation with a floor on S and E.</p>",
    tall=tallsvar(enhet=""),
)

statisk(
    "sf-r03", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: the SF 3.0 objective, common good value. Find the project it picks and that project's "
        "social and environmental value.",
        "SF 3.0: optimise S and E subject to F. Financial value becomes the constraint "
        "(Max SEV s.t. FV ≥ FVmin).",
        "<p><b>Step 1.</b> Drop every project with F below the minimum.</p>"
        "<p><b>Step 2.</b> Among the rest, pick the highest S + E.</p>"
        "<p><b>Step 3.</b> Report its S + E.</p>",
    ),
    q="<p>Projects P, Q and R have financial value F of 10, 4 and 7 and social and environmental "
      "value S + E of 12, 20 and 15.</p>"
      "<p>An SF 3.0 investor requires F of at least 5. What S + E does her choice deliver?</p>",
    alternativer=[
        R("15, project R", 15),
        F("20, project Q",
          "Q has F = 4, below the minimum of 5. Under SF 3.0, F is a constraint that must hold.", 20),
        F("12, project P",
          "P has the highest F. Maximising F is finance as usual or SF 1.0.", 12),
        F("24, project Q",
          "That is Q's F + S + E = 4 + 20. Maximising I is SF 2.0.", 24),
    ],
    kort="<p><b>15, project R.</b> Q fails the floor (4 &lt; 5). Of P and R, R has the higher S + E: "
         "15.</p>",
    full="<p><b>The objective.</b> SF 3.0 reverses the ranking of SF 1.0: S and E are the goal and F "
         "is the constraint. The investor needs enough F, not the most.</p>"
         "<p><b>Step 1.</b> Q has F = 4 &lt; 5 and is excluded. P (10) and R (7) pass.</p>"
         "<p><b>Step 2.</b> S + E: P 12, R 15. The investor picks R.</p>"
         "<p><b>Check.</b> I = F + S + E is 22 for P, 24 for Q and 22 for R, so SF 2.0 would pick Q. "
         "Max F picks P. Only SF 3.0 lands on R.</p>"
         "<p><b>Remember:</b> SF 3.0 maximises S and E, subject to earning enough F.</p>",
    tall=tallsvar(enhet=""),
)

# =====================================================================
# ext · forelesning 3
# =====================================================================

statisk(
    "ext-r01", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: the two-firm example of a negative externality. Find the social welfare lost when "
        "both firms maximise profit.",
        "Private profit = revenue − own cost. Social welfare = the sum over both firms of revenue − own "
        "cost − cost imposed on the other firm.",
        "<p><b>Step 1.</b> Find each firm's profit-maximising option.</p>"
        "<p><b>Step 2.</b> Compute social welfare for that choice and for the clean option.</p>"
        "<p><b>Step 3.</b> Subtract.</p>",
    ),
    q="<p>Two firms each choose a technology. Option 1: revenue 120, cost 30 and a cost of 15 to the "
      "other firm. Option 2: revenue 120, cost 40, no cost to others.</p>"
      "<p>How much social welfare is lost when both firms maximise profit?</p>",
    alternativer=[
        R("10", 10),
        F("20",
          "That is what the firms save privately on option 1: 90 − 80 = 10 each, 20 together. It is "
          "their gain, not society's loss.", 20),
        F("30",
          "That is the external cost alone, 15 × 2. It ignores the 10 each firm saves in own cost.", 30),
        F("5",
          "That is the loss per firm, 15 − 10. The question asks for both firms together.", 5),
    ],
    kort="<p><b>10.</b> Both pick option 1 (90 &gt; 80). Welfare: (120 − 30 − 15) × 2 = 150 against "
         "(120 − 40) × 2 = 160. Loss 10.</p>",
    full="<p><b>Step 1: the private choice.</b> Option 1 profit = 120 − 30 = 90. Option 2 profit = "
         "120 − 40 = 80. Both firms choose option 1, because the 15 lands on the other firm.</p>"
         "<p><b>Step 2: social welfare.</b> Option 1: (120 − 30 − 15) × 2 = 150. Option 2: "
         "(120 − 40) × 2 = 160.</p>"
         "<p><b>Step 3.</b> 160 − 150 = <b>10</b>.</p>"
         "<p><b>Check.</b> Per firm, polluting saves 10 in own cost and costs the other firm 15: "
         "−15 + 10 = −5 per firm and 2 × 5 = 10 ✓</p>"
         "<p><b>Remember:</b> the externality is the cost the price leaves out, so the private choice "
         "is not the social optimum.</p>",
    tall=tallsvar(enhet=""),
)

statisk(
    "ext-r02", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: putting a carbon price on emissions, as in the Air France-KLM case. Find EBIT after the "
        "charge.",
        "CO₂ charge = carbon price × emissions. EBIT hit = charge × (1 − pass-on rate). EBIT after = "
        "EBIT before − hit.",
        "<p><b>Step 1.</b> Compute the charge.</p>"
        "<p><b>Step 2.</b> Keep the share that is not passed on.</p>"
        "<p><b>Step 3.</b> Subtract it from EBIT.</p>",
    ),
    q="<p>An airline emits 2 million tonnes of CO₂ and has EBIT of EUR 150 million. A carbon price of "
      "EUR 50 per tonne is applied. The airline passes 40% of the charge on to customers.</p>"
      "<p>What is EBIT after the charge, in EUR million?</p>",
    alternativer=[
        R("90", 90),
        F("50",
          "That assumes no pass-on: 150 − 100. The customers pay 40% of the charge.", 50),
        F("110",
          "That subtracts the passed-on part, 100 × 40% = 40. The airline keeps the other 60%.", 110),
        F("60",
          "60 is the EBIT hit, 100 × 60%. The question asks for EBIT after the hit.", 60),
    ],
    kort="<p><b>90.</b> Charge 2 × 50 = 100. Hit 100 × (1 − 0.40) = 60. EBIT 150 − 60 = 90.</p>",
    full="<p><b>Step 1: the charge.</b> Carbon price × emissions = EUR 50 × 2 million tonnes = "
         "EUR 100 million.</p>"
         "<p><b>Step 2: pass-on.</b> Customers pay 40% through higher fares, so the airline bears "
         "100 × (1 − 0.40) = 60.</p>"
         "<p><b>Step 3.</b> EBIT = 150 − 60 = <b>90</b>.</p>"
         "<p><b>Check.</b> At 0% pass-on EBIT would be 50, at 100% it would stay 150. 90 lies between, "
         "40% of the way: 50 + 0.4 × 100 = 90 ✓</p>"
         "<p><b>Remember:</b> the charge scales with carbon price × emissions while pass-on shrinks the "
         "EBIT hit.</p>",
    tall=tallsvar(enhet="EUR million"),
)

statisk(
    "ext-r03", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: how high a carbon price a firm can bear before EBIT is gone, with partial pass-on.",
        "EBIT hit = carbon price × emissions × (1 − pass-on rate). EBIT is zero when the hit equals "
        "EBIT before the charge.",
        "<p><b>Step 1.</b> Find the emissions the firm bears itself: emissions × (1 − pass-on).</p>"
        "<p><b>Step 2.</b> Divide EBIT by that.</p>"
        "<p><b>Step 3.</b> Check the units: EUR million per million tonnes is EUR per tonne.</p>",
    ),
    q="<p>A firm has EBIT of EUR 600 million and emits 8 million tonnes of CO₂. It can pass 40% of any "
      "carbon charge on to customers.</p>"
      "<p>At what carbon price per tonne does its EBIT fall to zero?</p>",
    alternativer=[
        R("EUR 125", 125),
        F("EUR 75",
          "600 / 8 ignores the pass-on. The firm bears 60% of the charge, so it can stand a higher "
          "price.", 75),
        F("EUR 187.5",
          "600 / (8 × 0.40) uses the passed-on share. The firm bears the other 60%.", 187.5),
        F("EUR 45",
          "75 × 0.60 multiplies by the share borne. Bearing less of the charge raises the break-even "
          "price, so divide.", 45),
    ],
    kort="<p><b>EUR 125.</b> EBIT = 0 when price × 8 × (1 − 0.40) = 600, so price = 600 / 4.8 = "
         "125.</p>",
    full="<p><b>The rule.</b> EBIT after = EBIT − price × emissions × (1 − pass-on). Set it to zero and "
         "solve for the price.</p>"
         "<p><b>Step 1.</b> The firm bears 8 × (1 − 0.40) = 4.8 million tonnes' worth of the charge.</p>"
         "<p><b>Step 2.</b> Price = 600 / 4.8 = <b>EUR 125 per tonne</b>.</p>"
         "<p><b>Check.</b> Charge at EUR 125: 125 × 8 = 1,000. The firm bears 60%: 600 = EBIT ✓</p>"
         "<p><b>Remember:</b> with no pass-on, the break-even price is EBIT / emissions. Pass-on "
         "raises it.</p>",
    tall=tallsvar(enhet="EUR per tonne"),
)

statisk(
    "ext-r04", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: measuring internalisation with integrated value. Find how much integrated value changes "
        "when the firm switches process.",
        "Integrated value I = F + S + E. External costs enter S and E as negative numbers. The change is "
        "I(new) − I(old).",
        "<p><b>Step 1.</b> Compute I for the original process.</p>"
        "<p><b>Step 2.</b> Compute I for the new process.</p>"
        "<p><b>Step 3.</b> Subtract the old from the new.</p>",
    ),
    q="<p>A production process has F = 40, S = −6 and E = −10. A cleaner process would have F = 34, "
      "S = −2 and E = −3.</p>"
      "<p>By how much does integrated value change if the firm switches?</p>",
    alternativer=[
        R("+5", 5),
        F("−6",
          "That is the change in F alone, 34 − 40. Integrated value also counts S and E.", -6),
        F("+11",
          "That is the gain in S and E, 4 + 7. The loss of 6 in F is left out.", 11),
        F("29",
          "29 is the new integrated value, 34 − 2 − 3. The question asks for the change.", 29),
    ],
    kort="<p><b>+5.</b> I = 40 − 6 − 10 = 24 before, 34 − 2 − 3 = 29 after. 29 − 24 = 5.</p>",
    full="<p><b>Step 1.</b> Original: I = 40 − 6 − 10 = 24.</p>"
         "<p><b>Step 2.</b> Cleaner: I = 34 − 2 − 3 = 29.</p>"
         "<p><b>Step 3.</b> 29 − 24 = <b>+5</b>.</p>"
         "<p><b>Check.</b> Line by line: F −6, S +4, E +7. −6 + 4 + 7 = 5 ✓</p>"
         "<p><b>Why a firm would switch.</b> I is roughly what the firm would be worth if every "
         "externality were charged to it. Once taxes, regulation or customers make it pay, the old "
         "process loses value and its assets can become stranded.</p>"
         "<p><b>Remember:</b> integrated value can rise while financial value falls.</p>",
    tall=tallsvar(enhet=""),
)

# =====================================================================
# stk · forelesning 4 (Hart og Zingales)
# =====================================================================

statisk(
    "stk-r01", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "Topic: shareholder welfare, not market value. Find the weight on damage at which a prosocial "
        "shareholder prefers the clean action.",
        "A shareholder who weighs damage d with λ (0 ≤ λ ≤ 1) votes clean if p<sub>clean</sub> &gt; "
        "p<sub>dirty</sub> − λd.",
        "<p><b>Step 1.</b> Find the profit given up by going clean.</p>"
        "<p><b>Step 2.</b> Divide it by the damage avoided.</p>"
        "<p><b>Step 3.</b> λ must be above that ratio.</p>",
    ),
    q="<p>A firm can act clean (profit 80, no damage) or dirty (profit 120, damage 50 to others). A "
      "shareholder counts each unit of damage she feels responsible for as λ units of lost "
      "profit.</p>"
      "<p>Above what λ does she vote clean?</p>",
    alternativer=[
        R("0.80", 0.8),
        F("1.25",
          "50 / 40 is the ratio turned upside down. Divide the profit given up by the damage "
          "avoided.", 1.25),
        F("0.67",
          "80 / 120 compares the two profits. The damage of 50 never enters.", 2 / 3),
        F("0.33",
          "40 / 120 divides the profit given up by the dirty profit, not by the damage avoided.", 1 / 3),
    ],
    kort="<p><b>0.80.</b> Clean if 80 &gt; 120 − 50λ, so 50λ &gt; 40 and λ &gt; 0.80.</p>",
    full="<p><b>The idea.</b> Shareholders care about money, but not only about money. Their welfare "
         "is profit minus the damage they feel responsible for, weighted by λ.</p>"
         "<p><b>Step 1.</b> Going clean costs 120 − 80 = 40 in profit.</p>"
         "<p><b>Step 2.</b> It avoids 50 of damage. Vote clean if 80 &gt; 120 − 50λ, that is "
         "λ &gt; 40 / 50 = <b>0.80</b>.</p>"
         "<p><b>Check.</b> At λ = 0.8: 120 − 0.8 × 50 = 80, exactly the clean profit, so she is "
         "indifferent ✓ A market-value maximiser (λ = 0) always picks dirty.</p>"
         "<p><b>Remember:</b> maximise shareholder welfare, not market value: a prosocial owner can "
         "prefer lower profit.</p>",
    tall=tallsvar(enhet=""),
)

statisk(
    "stk-r02", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "Topic: market value against social surplus. Find what society loses when the board maximises "
        "market value.",
        "Social surplus = profit − damage to others. A market-value maximiser compares profits only.",
        "<p><b>Step 1.</b> Find the action a market-value maximiser picks.</p>"
        "<p><b>Step 2.</b> Compute social surplus for both actions.</p>"
        "<p><b>Step 3.</b> Subtract the chosen action's surplus from the best one.</p>",
    ),
    q="<p>Clean action: profit 70, no damage. Dirty action: profit 100, damage 45 to people outside "
      "the firm.</p>"
      "<p>How much social surplus is lost if the board maximises market value?</p>",
    alternativer=[
        R("15", 15),
        F("30",
          "30 is the extra profit from dirty, 100 − 70. It is the shareholders' gain, not the loss to "
          "society.", 30),
        F("45",
          "45 is the damage. Going dirty also adds 30 in profit, which offsets part of it.", 45),
        F("55",
          "55 is the surplus of the dirty action, 100 − 45. The question asks for the loss.", 55),
    ],
    kort="<p><b>15.</b> The board picks dirty (100 &gt; 70). Surplus: clean 70, dirty 100 − 45 = 55. "
         "Loss 15.</p>",
    full="<p><b>Step 1.</b> A market-value maximiser compares profits: 100 &gt; 70, so it picks "
         "dirty.</p>"
         "<p><b>Step 2.</b> Social surplus = profit − damage. Clean: 70 − 0 = 70. Dirty: "
         "100 − 45 = 55.</p>"
         "<p><b>Step 3.</b> 70 − 55 = <b>15</b>.</p>"
         "<p><b>Check.</b> Dirty adds 30 in profit and 45 in damage: 30 − 45 = −15 ✓</p>"
         "<p><b>Remember:</b> when profit and damage are non-separable, maximising market value is not "
         "the same as maximising shareholder welfare.</p>",
    tall=tallsvar(enhet=""),
)

# =====================================================================
# bm · forelesning 6
# =====================================================================

statisk(
    "bm-r01", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "Topic: the DuPont formula among the value drivers. Find return on equity from its three "
        "parts.",
        "ROE = (net profit / sales) × (sales / assets) × (assets / equity): net profit margin × asset "
        "turnover × financial leverage.",
        "<p><b>Step 1.</b> Compute each of the three ratios.</p>"
        "<p><b>Step 2.</b> Multiply them.</p>"
        "<p><b>Step 3.</b> Check against net profit / equity.</p>",
    ),
    q="<p>A firm has net profit of 30, sales of 300, total assets of 600 and equity of 400.</p>"
      "<p>Using the DuPont formula, what is its return on equity?</p>",
    alternativer=[
        R("7.5%", 0.075),
        F("5%",
          "That is margin × turnover, 10% × 0.5, which is net profit / assets. Financial leverage "
          "(600 / 400 = 1.5) is missing.", 0.05),
        F("10%",
          "10% is the net profit margin alone, 30 / 300.", 0.10),
        F("15%",
          "That is margin × leverage, 10% × 1.5. Asset turnover (300 / 600 = 0.5) is missing.", 0.15),
    ],
    kort="<p><b>7.5%.</b> 30/300 × 300/600 × 600/400 = 10% × 0.5 × 1.5 = 7.5%.</p>",
    full="<p><b>Step 1.</b> Net profit margin = 30 / 300 = 10%. Asset turnover = 300 / 600 = 0.5. "
         "Financial leverage = 600 / 400 = 1.5.</p>"
         "<p><b>Step 2.</b> ROE = 10% × 0.5 × 1.5 = <b>7.5%</b>.</p>"
         "<p><b>Check.</b> Sales and assets cancel, so ROE = net profit / equity = 30 / 400 = 7.5% ✓</p>"
         "<p><b>Reading it.</b> The margin shows profitability, turnover how hard the assets work, "
         "leverage how much of the assets equity funds. With a negative margin, as for Oatly, higher "
         "turnover and leverage make ROE more negative.</p>"
         "<p><b>Remember:</b> ROE = margin × turnover × leverage.</p>",
    tall=tallsvar(skala=100, enhet="%"),
)

statisk(
    "bm-r02", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "Topic: cash flow as a value driver. Find how much of net profit was converted into free cash "
        "flow.",
        "FCF = operating cash flow (OCF) − the investment the business needs. Conversion = FCF / net "
        "profit.",
        "<p><b>Step 1.</b> Compute FCF from OCF and investment.</p>"
        "<p><b>Step 2.</b> Divide by net profit.</p>"
        "<p><b>Step 3.</b> Express it as a percentage.</p>",
    ),
    q="<p>A firm reports net profit of 60 and operating cash flow of 80. It invests 50 in capital "
      "expenditures to keep the business growing.</p>"
      "<p>What share of net profit was converted into free cash flow?</p>",
    alternativer=[
        R("50%", 0.5),
        F("133%",
          "80 / 60 uses operating cash flow. Free cash flow is what is left after the investment.", 4 / 3),
        F("37.5%",
          "30 / 80 divides FCF by OCF. The question asks for the share of net profit.", 0.375),
        F("16.7%",
          "Taking the investment from net profit mixes accounting profit with cash. FCF starts from "
          "operating cash flow.", 1 / 6),
    ],
    kort="<p><b>50%.</b> FCF = 80 − 50 = 30. Conversion = 30 / 60 = 50%.</p>",
    full="<p><b>The difference.</b> Operating cash flow is the cash the operations generate. Free cash "
         "flow is what remains once the investment the business needs is paid.</p>"
         "<p><b>Step 1.</b> FCF = 80 − 50 = 30.</p>"
         "<p><b>Step 2.</b> 30 / 60 = <b>50%</b> of net profit became free cash flow.</p>"
         "<p><b>Check.</b> 50% × 60 = 30 = 80 − 50 ✓</p>"
         "<p><b>Why it matters.</b> The goal of the business analysis is a firm's ability to "
         "sustainably generate free cash flow. High profit with low conversion means the growth eats "
         "the cash.</p>"
         "<p><b>Remember:</b> FCF = OCF − investment; conversion = FCF / net profit.</p>",
    tall=tallsvar(skala=100, enhet="%"),
)

# =====================================================================
# inv · forelesning 8 (og Sharpe-raten fra forelesning 9)
# =====================================================================

statisk(
    "inv-r01", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Topic: portfolio optimisation with an emission constraint. Find the portfolio's weighted "
        "emissions.",
        "Portfolio emissions = w<sub>A</sub> × emission<sub>A</sub> + w<sub>B</sub> × emission<sub>B</sub>, with the weights summing to one.",
        "<p><b>Step 1.</b> Multiply each stock's emissions by its weight.</p>"
        "<p><b>Step 2.</b> Add the two.</p>"
        "<p><b>Step 3.</b> Check that the result lies between the two stocks' emissions.</p>",
    ),
    q="<p>Stock A emits 30 tons and stock B 20 tons. A portfolio holds 60% in A and 40% in B.</p>"
      "<p>What are the portfolio's weighted emissions?</p>",
    alternativer=[
        R("26 tons", 26),
        F("50 tons",
          "30 + 20 adds the two stocks without weights.", 50),
        F("25 tons",
          "25 is the simple average. A has the larger weight, so it pulls the result above 25.", 25),
        F("24 tons",
          "0.4 × 30 + 0.6 × 20 swaps the weights.", 24),
    ],
    kort="<p><b>26 tons.</b> 0.6 × 30 + 0.4 × 20 = 18 + 8 = 26.</p>",
    full="<p><b>The constraint.</b> With ESG, the portfolio problem gets one more constraint: "
         "w<sub>A</sub>emission<sub>A</sub> + w<sub>B</sub>emission<sub>B</sub> ≤ emission tolerance.</p>"
         "<p><b>Step 1.</b> 0.6 × 30 = 18 and 0.4 × 20 = 8.</p>"
         "<p><b>Step 2.</b> 18 + 8 = <b>26 tons</b>.</p>"
         "<p><b>Check.</b> 26 lies between 20 and 30 and closer to A, which has the larger weight ✓</p>"
         "<p><b>Remember:</b> portfolio emissions are the weighted average of the holdings' "
         "emissions.</p>",
    tall=tallsvar(enhet="tons"),
)

statisk(
    "inv-r02", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Topic: what an emission tolerance does to the best attainable return. Find the highest "
        "expected return that meets the cap.",
        "Max w<sub>A</sub>r<sub>A</sub> + w<sub>B</sub>r<sub>B</sub> subject to w<sub>A</sub>emission<sub>A</sub> + w<sub>B</sub>emission<sub>B</sub> ≤ emission tolerance, "
        "with w<sub>A</sub> + w<sub>B</sub> = 1.",
        "<p><b>Step 1.</b> Write emissions as a function of w<sub>A</sub> and set them equal to the cap.</p>"
        "<p><b>Step 2.</b> Solve for the largest w<sub>A</sub>, since A has the higher return.</p>"
        "<p><b>Step 3.</b> Compute the expected return with those weights.</p>",
    ),
    q="<p>Stock A: expected return 10%, emissions 30 tons. Stock B: expected return 5%, emissions 20 "
      "tons. An investor fully invested in A and B needs portfolio emissions of at most 24 tons. "
      "Ignore the risk limit.</p>"
      "<p>What is the highest expected return she can reach?</p>",
    alternativer=[
        R("7%", 0.07),
        F("10%",
          "All in A emits 30 tons, above the cap. That is the unconstrained answer.", 0.10),
        F("9%",
          "w<sub>A</sub> = 24 / 30 = 0.8 forgets that B also emits: 0.8 × 30 + 0.2 × 20 = 28 tons.", 0.09),
        F("5%",
          "All in B meets the cap with room to spare, but it is the lowest return, not the "
          "highest.", 0.05),
    ],
    kort="<p><b>7%.</b> 30w + 20(1 − w) ≤ 24 gives w<sub>A</sub> ≤ 0.4. Return = 0.4 × 10% + 0.6 × 5% = 7%.</p>",
    full="<p><b>Step 1.</b> Emissions = 30w + 20(1 − w) = 20 + 10w, where w is the weight in A.</p>"
         "<p><b>Step 2.</b> 20 + 10w ≤ 24 gives w ≤ 0.4. A has the higher return, so put the most "
         "allowed in A: 40% in A, 60% in B.</p>"
         "<p><b>Step 3.</b> Expected return = 0.4 × 10% + 0.6 × 5% = <b>7%</b>.</p>"
         "<p><b>Check.</b> Emissions 0.4 × 30 + 0.6 × 20 = 24 tons, exactly the cap ✓ Without the cap "
         "the investor could reach 10%, so the binding constraint costs 3 percentage points.</p>"
         "<p><b>Remember:</b> a binding ESG constraint shrinks the menu, so it can never raise the "
         "best attainable return.</p>",
    tall=tallsvar(skala=100, enhet="%"),
)

statisk(
    "inv-r03", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Topic: the Sharpe ratio, the yardstick of the ESG-efficient frontier. Find which portfolio "
        "has the higher Sharpe ratio and its value.",
        "Sharpe ratio = (R<sub>i</sub> − R<sub>f</sub>) / σ<sub>i</sub>: excess return per unit of "
        "volatility.",
        "<p><b>Step 1.</b> Subtract the risk-free rate from each portfolio's return.</p>"
        "<p><b>Step 2.</b> Divide by each portfolio's volatility.</p>"
        "<p><b>Step 3.</b> Pick the larger ratio.</p>",
    ),
    q="<p>An ESG-screened portfolio G returns 8% with volatility 12%. The market portfolio M returns 9% "
      "with volatility 15%. The risk-free rate is 2%.</p>"
      "<p>What is the higher of the two Sharpe ratios?</p>",
    alternativer=[
        R("0.50, portfolio G", 0.5),
        F("0.47, portfolio M",
          "(9 − 2) / 15 = 0.47 is M's Sharpe ratio. M has the higher return, but G earns more per "
          "unit of risk.", 7 / 15),
        F("0.67, portfolio G",
          "8 / 12 leaves out the risk-free rate. The Sharpe ratio uses the excess return.", 2 / 3),
        F("2.14, portfolio M",
          "15 / 7 turns the ratio upside down: risk per unit of excess return.", 15 / 7),
    ],
    kort="<p><b>0.50, portfolio G.</b> G: (8 − 2) / 12 = 0.50. M: (9 − 2) / 15 = 0.47.</p>",
    full="<p><b>Step 1.</b> Excess returns: G 8% − 2% = 6%, M 9% − 2% = 7%.</p>"
         "<p><b>Step 2.</b> Sharpe: G 6 / 12 = 0.50, M 7 / 15 = 0.47.</p>"
         "<p><b>Step 3.</b> G has the higher ratio: <b>0.50</b>.</p>"
         "<p><b>Check.</b> 0.50 × 12% = 6% and 0.47 × 15% = 7% ✓ The higher return does not "
         "mean the higher Sharpe ratio.</p>"
         "<p><b>Remember:</b> Sharpe = (R − R<sub>f</sub>) / σ. The ESG-efficient frontier shows the "
         "best Sharpe ratio for each level of portfolio ESG.</p>",
    tall=tallsvar(enhet=""),
)

# =====================================================================
# esg · forelesning 9
# =====================================================================

statisk(
    "esg-r01", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Topic: the CAPM as the discount rate in an ESG valuation. Find the expected return on the "
        "stock.",
        "E(R<sub>i</sub>) = R<sub>f</sub> + β<sub>i</sub>[E(R<sub>m</sub>) − R<sub>f</sub>]. Beta "
        "multiplies the market risk premium, not the market return.",
        "<p><b>Step 1.</b> Compute the market risk premium.</p>"
        "<p><b>Step 2.</b> Multiply by beta.</p>"
        "<p><b>Step 3.</b> Add the risk-free rate.</p>",
    ),
    q="<p>The risk-free rate is 2% and the expected market return is 7%. A stock has a beta of "
      "1.5.</p>"
      "<p>According to the CAPM, what is its expected return?</p>",
    alternativer=[
        R("9.5%", 0.095),
        F("12.5%",
          "2% + 1.5 × 7% multiplies beta by the market return. Beta multiplies the premium, "
          "7% − 2%.", 0.125),
        F("10.5%",
          "1.5 × 7% leaves out the risk-free rate and uses the market return, not the premium.", 0.105),
        F("7.5%",
          "1.5 × 5% is the stock's risk premium. The risk-free rate must be added.", 0.075),
    ],
    kort="<p><b>9.5%.</b> 2% + 1.5 × (7% − 2%) = 2% + 7.5% = 9.5%.</p>",
    full="<p><b>Step 1.</b> Market risk premium = 7% − 2% = 5%.</p>"
         "<p><b>Step 2.</b> β × premium = 1.5 × 5% = 7.5%.</p>"
         "<p><b>Step 3.</b> E(R) = 2% + 7.5% = <b>9.5%</b>.</p>"
         "<p><b>Check.</b> β = 1.5 &gt; 1, so the stock should earn more than the market's 7%: "
         "9.5% &gt; 7% ✓</p>"
         "<p><b>Why it matters here.</b> Asset pricing models give the discount rate. If ESG changes a "
         "firm's systematic risk, it changes its cost of capital through this formula.</p>"
         "<p><b>Remember:</b> E(R) = R<sub>f</sub> + β × (E(R<sub>m</sub>) − R<sub>f</sub>).</p>",
    tall=tallsvar(skala=100, enhet="%"),
)

statisk(
    "esg-r02", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Topic: alpha and the security market line. Find the alpha of a stock whose expected return "
        "differs from the CAPM.",
        "α = expected return − CAPM return, where the CAPM return is R<sub>f</sub> + β[E(R<sub>m</sub>) "
        "− R<sub>f</sub>]. α &lt; 0: the expected return is too low for the risk, so the asset is "
        "overpriced.",
        "<p><b>Step 1.</b> Compute the CAPM return.</p>"
        "<p><b>Step 2.</b> Subtract it from the expected return.</p>"
        "<p><b>Step 3.</b> Read the sign: below the line is overpriced.</p>",
    ),
    q="<p>Investors' demand for a green stock has pushed its price up, so its expected return is now "
      "5%. Its beta is 0.8, the risk-free rate is 2% and the expected market return is 7%.</p>"
      "<p>What is the stock's alpha?</p>",
    alternativer=[
        R("−1%", -0.01),
        F("+1%",
          "The sign is reversed: CAPM return minus expected return. Expected 5% is below the CAPM's "
          "6%.", 0.01),
        F("−2.6%",
          "2% + 0.8 × 7% = 7.6% multiplies beta by the market return, not the premium.", -0.026),
        F("+3%",
          "5% − 2% is the excess return over the risk-free rate. Alpha compares with the CAPM "
          "return.", 0.03),
    ],
    kort="<p><b>−1%.</b> CAPM: 2% + 0.8 × 5% = 6%. α = 5% − 6% = −1%: overpriced.</p>",
    full="<p><b>Step 1.</b> CAPM return = 2% + 0.8 × (7% − 2%) = 2% + 4% = 6%.</p>"
         "<p><b>Step 2.</b> α = 5% − 6% = <b>−1%</b>.</p>"
         "<p><b>Step 3.</b> α &lt; 0: the stock lies below the security market line. Its expected "
         "return is too low for its risk, so it is overpriced.</p>"
         "<p><b>Check.</b> 6% − 1% = 5%, the expected return given ✓</p>"
         "<p><b>The ESG reading.</b> A taste premium for green stocks raises their price and lowers "
         "their expected return. Whether that shows up as a lower beta or as α &lt; 0 is the open "
         "question of whether ESG is risk or mispricing.</p>"
         "<p><b>Remember:</b> α = expected return − CAPM return. Below the line means overpriced.</p>",
    tall=tallsvar(skala=100, enhet="%"),
)

statisk(
    "esg-r03", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Topic: expected versus realised returns when green demand shifts. Find the realised return in "
        "the year investors reprice a green stock.",
        "Price of a constant payment forever: P = D / r. Realised return = (P<sub>1</sub> − "
        "P<sub>0</sub> + D) / P<sub>0</sub>.",
        "<p><b>Step 1.</b> Price the stock at the old required return.</p>"
        "<p><b>Step 2.</b> Price it at the new required return.</p>"
        "<p><b>Step 3.</b> Add the dividend to the price change and divide by the old price.</p>",
    ),
    q="<p>A green stock pays 6 a year forever. Investors require 12%. Climate concerns then rise "
      "unexpectedly. Investors now require 10%. The stock pays its dividend of 6 the same "
      "year.</p>"
      "<p>What is the stock's realised return that year?</p>",
    alternativer=[
        R("32%", 0.32),
        F("20%",
          "(60 − 50) / 50 is the price gain. The dividend of 6 is part of the return.", 0.20),
        F("10%",
          "10% is the new expected return, what a buyer at 60 can expect from now on.", 0.10),
        F("12%",
          "12% was the expected return before the shift. The surprise adds to it.", 0.12),
    ],
    kort="<p><b>32%.</b> 6 / 0.12 = 50, then 6 / 0.10 = 60. (60 − 50 + 6) / 50 = 32%.</p>",
    full="<p><b>Step 1.</b> Before: P<sub>0</sub> = 6 / 0.12 = 50.</p>"
         "<p><b>Step 2.</b> After: P<sub>1</sub> = 6 / 0.10 = 60.</p>"
         "<p><b>Step 3.</b> Realised return = (60 − 50 + 6) / 50 = 16 / 50 = <b>32%</b>.</p>"
         "<p><b>Check.</b> 12% expected + 20% surprise from repricing = 32% ✓</p>"
         "<p><b>The point.</b> Realised return = expected return + surprise. The green stock beat its "
         "12% because of an unexpected shift in demand. From now on its expected return is 10%, lower "
         "than before. High realised return, lower expected return, same stock.</p>"
         "<p><b>Remember:</b> green can outperform while having the lower expected return.</p>",
    tall=tallsvar(skala=100, enhet="%"),
)

statisk(
    "esg-r04", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Topic: ESG integration through the cash-flow channel. Find firm value once an ESG cost is put "
        "into the forecast.",
        "Value of a constant free cash flow forever: V = FCF / r. In the cash-flow channel the ESG issue "
        "changes FCF while r stays the same.",
        "<p><b>Step 1.</b> Adjust the yearly free cash flow for the ESG cost.</p>"
        "<p><b>Step 2.</b> Discount the adjusted cash flow at the cost of capital.</p>"
        "<p><b>Step 3.</b> Compare with the unadjusted value.</p>",
    ),
    q="<p>A firm's free cash flow is 10 a year forever. Its cost of capital is 8%. Litigation over "
      "poor treatment of employees is expected to cost 1.5 a year, every year. The cost of capital is "
      "unchanged.</p>"
      "<p>What is the ESG-adjusted firm value?</p>",
    alternativer=[
        R("106.25", 106.25),
        F("125",
          "10 / 0.08 is the value before the ESG adjustment.", 125),
        F("123.5",
          "125 − 1.5 subtracts the cost once. It recurs every year, so it is worth 1.5 / 0.08 "
          "= 18.75.", 123.5),
        F("18.75",
          "18.75 is the value lost to the litigation, 1.5 / 0.08. The question asks for the "
          "remaining value.", 18.75),
    ],
    kort="<p><b>106.25.</b> (10 − 1.5) / 0.08 = 8.5 / 0.08 = 106.25.</p>",
    full="<p><b>The channel.</b> Litigation is a cost, so it enters the cash flows, not the discount "
         "rate. Each ESG issue lands in a specific line of the model: that is what integration means.</p>"
         "<p><b>Step 1.</b> Adjusted FCF = 10 − 1.5 = 8.5.</p>"
         "<p><b>Step 2.</b> V = 8.5 / 0.08 = <b>106.25</b>.</p>"
         "<p><b>Check.</b> Unadjusted 10 / 0.08 = 125. The litigation is worth 1.5 / 0.08 = 18.75. "
         "125 − 18.75 = 106.25 ✓</p>"
         "<p><b>Remember:</b> revenues, costs, capex and stranded assets are the cash-flow channel; the "
         "discount rate is the cost-of-capital channel.</p>",
    tall=tallsvar(enhet=""),
)
