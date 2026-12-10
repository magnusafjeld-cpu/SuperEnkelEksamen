# -*- coding: utf-8 -*-
"""Regnespørsmål FIE459, pakke D og E: enkle beregninger i eksamensstil.

   Foreleseren på Canvas: «Simple calculation may be required, you are allowed
   to bring a calculator.» Banken hadde ingen regnespørsmål. Disse er flervalg
   med fire tall, ett riktig, og hvert har tallsvar(...) så «Regn selv først»
   virker. Ett til tre regnesteg, runde tall, bare formler og definisjoner som
   står i kildene.

     obligasjoner  bnd-r01 … bnd-r03  gjeldens utbetaling, greenium og pris, SLB-kupong
     bank          bnk-r01 … bnk-r03  bankens resultat, pantets verdi, green asset ratio
     forsikring    ins-r01 … ins-r04  AAL, returperiode, VaR = EL + UL, DNB (2017)
     koalisjoner   coa-r01            gratispassasjeren i en koalisjon
     gjest         gst-r01 … gst-r03  kalsinering i betong, avoided emissions, EBITDA-følsomhet
     artikler      art-r01 … art-r02  Hart og Zingales (2017): terskelen for λ og budgiverens tap

   Stil 3 i Flyt (-rNN, se temaer.py): stammen ≤ 45 ord, alternativene ≤ 12.
   Begrepet hvert spørsmål tester står i _begrep_d.json og _begrep_e.json.
   Kilder: manualkapitlene k10 til k13, foilteksten til forelesning 10 til 12,
   gjestefoilene (Heidelberg Materials, DNB, Fondsfinans), Panopto-tekstingen
   og Hart og Zingales (2017). Spesifikasjon: docs/fie459-eksempelstil-spek.md § 8.

   Skrevet 10. desember 2026.
"""
from trening_lib import *  # noqa: F401,F403

B = "obligasjoner"
K = "bank"
I = "forsikring"
C = "koalisjoner"
G = "gjest"
A = "artikler"

# ============================================================== obligasjoner

statisk(
    "bnd-r01", tema=B, type="regne",
    hjelp=hjelp3(
        "This is the payoff to debt holders against equity holders at maturity. You need how much an ESG shock "
        "costs the debt holders.",
        "Debt holders get min(V, D), equity holders get max(V − D, 0), where V is the asset value and D the debt.",
        "<p><b>Step 1:</b> find the debt holders' payoff before the shock.</p>"
        "<p><b>Step 2:</b> find it after the shock.</p>"
        "<p><b>Step 3:</b> take the difference.</p>",
    ),
    q="<p>A firm owes debt with face value 100 at maturity. An environmental scandal cuts the firm's asset value "
      "at maturity from 130 to 80. By how much does the debt holders' payoff fall?</p>",
    alternativer=[
        R("20", 20),
        F("50", "This is the whole fall in asset value. The first 30 of it is borne by the equity holders, "
                "whose payoff falls from 30 to 0.", 50),
        F("30", "This is the equity holders' loss, 30 − 0. The debt holders lose only what the asset value falls "
                "below 100.", 30),
        F("0", "Debt is a fixed claim only while the asset value stays above the face value. At 80 the firm "
               "defaults and the debt holders get 80, not 100.", 0),
    ],
    tall=tallsvar(),
    kort="<p><b>20.</b> Before: min(130, 100) = 100. After: min(80, 100) = 80. Fall: 100 − 80 = 20.</p>",
    full="<p><b>Step 1: before the shock.</b> The asset value 130 is above the face value 100, so the debt holders "
         "get 100 and the equity holders the rest, 30.</p>"
         "<p><b>Step 2: after the shock.</b> The asset value 80 is below 100, so the firm defaults. The debt "
         "holders take what is left, 80. The equity holders get 0.</p>"
         "<p><b>Step 3: the fall.</b> 100 − 80 = 20.</p>"
         "<p><b>Check.</b> The asset value fell by 50. Equity lost 30 and debt lost 20: 30 + 20 = 50. Had the "
         "asset value risen instead, say to 160, the debt holders would still get 100: they gain nothing from the "
         "upside.</p>"
         "<p><b>Remember:</b> debt holders have a capped upside, so ESG matters to them through the downside: "
         "default and the loss given default.</p>",
)

statisk(
    "bnd-r02", tema=B, type="regne",
    hjelp=hjelp3(
        "This is the greenium: the lower yield on a green bond than on an otherwise identical conventional bond. "
        "You need what the lower yield does to the green bond's price.",
        "P = (CPN + FV)/(1 + YTM) for a bond with one year left. Green yield = conventional yield − greenium.",
        "<p><b>Step 1:</b> find the green bond's yield from the conventional yield and the greenium.</p>"
        "<p><b>Step 2:</b> discount the coupon and the face value at that yield.</p>"
        "<p><b>Step 3:</b> compare with the conventional bond's price as a check.</p>",
    ),
    q="<p>A conventional bond pays a 3% coupon and its face value of 100 in one year. It yields 3.0%. The issuer's "
      "otherwise identical green bond trades at a greenium of 20 basis points. What is the green bond's price?</p>",
    alternativer=[
        R("100.19", 103 / 1.028),
        F("100.00", "This discounts at the conventional yield of 3.0%, so it is the conventional bond's price. "
                    "The greenium lowers the green bond's yield.", 100.0),
        F("99.81", "This adds the greenium to the yield, 103/1.032. A greenium means investors accept a lower "
                   "yield on the green bond, not a higher one.", 103 / 1.032),
        F("97.28", "This discounts only the face value, 100/1.028. It forgets the coupon of 3.", 100 / 1.028),
    ],
    tall=tallsvar(),
    kort="<p><b>100.19.</b> Green yield 3.0% − 0.20% = 2.8%. P = 103/1.028 = 100.19.</p>",
    full="<p><b>Step 1: the yield.</b> 20 basis points are 0.20 percentage points, so the green bond yields "
         "3.0% − 0.2% = 2.8%.</p>"
         "<p><b>Step 2: the price.</b> In one year the bond pays the coupon 3 and the face value 100. "
         "P = 103/1.028 = 100.19.</p>"
         "<p><b>Step 3: check.</b> The conventional bond: 103/1.030 = 100.00, at par because the coupon equals the "
         "yield. The green bond costs 0.19 more. A lower yield always means a higher price, because the coupon "
         "and the face value are fixed.</p>"
         "<p><b>Remember:</b> greenium = conventional yield − green yield. The green investor pays more for the "
         "same cash flows.</p>",
)

statisk(
    "bnd-r03", tema=B, type="regne",
    hjelp=hjelp3(
        "This is a sustainability-linked bond (SLB). The proceeds are not earmarked; the coupon is tied to a "
        "sustainability performance target.",
        "Missed target: coupon = base coupon + step-up. Annual coupon payment = face value × coupon rate.",
        "<p><b>Step 1:</b> decide whether the coupon steps up or down.</p>"
        "<p><b>Step 2:</b> add the step to the base coupon rate.</p>"
        "<p><b>Step 3:</b> multiply by the face value.</p>",
    ),
    q="<p>A firm issues a sustainability-linked bond with face value EUR 500 million and a 3.00% coupon. The coupon "
      "steps up by 25 basis points if the firm misses its 2030 emission target. It misses. What is the annual "
      "coupon payment afterwards?</p>",
    alternativer=[
        R("EUR 16.25 million", 16.25),
        F("EUR 15.00 million", "This is the coupon before the step-up, 500 × 3.00%. Missing the target raises "
                               "the coupon.", 15.0),
        F("EUR 13.75 million", "This subtracts the step, 500 × 2.75%. The coupon falls when the target is met, "
                               "not when it is missed.", 13.75),
        F("EUR 1.25 million", "This is only the extra cost of missing, 500 × 0.25%. The question asks for the "
                              "whole coupon payment.", 1.25),
    ],
    tall=tallsvar(enhet="EUR million"),
    kort="<p><b>EUR 16.25 million.</b> 3.00% + 0.25% = 3.25%; 500 × 3.25% = 16.25.</p>",
    full="<p><b>Step 1: direction.</b> In a sustainability-linked bond the financial terms, typically the coupon, "
         "are linked to sustainability performance targets. If the firm misses the target it pays a higher "
         "coupon; that is the incentive.</p>"
         "<p><b>Step 2: the rate.</b> 25 basis points are 0.25 percentage points: 3.00% + 0.25% = 3.25%.</p>"
         "<p><b>Step 3: the payment.</b> 500 × 0.0325 = EUR 16.25 million a year.</p>"
         "<p><b>Check.</b> The penalty is 500 × 0.0025 = 1.25. Then 15.00 + 1.25 = 16.25. Compare a green bond: "
         "its coupon does not move with targets, but its proceeds must fund green projects.</p>"
         "<p><b>Remember:</b> SLB: the money is free, the price is tied to targets. Missed target, higher coupon.</p>",
)

# ============================================================== bank

statisk(
    "bnk-r01", tema=K, type="regne",
    hjelp=hjelp3(
        "This is a bank's profit and loss account. You need the profit after all the items, not only the interest "
        "spread.",
        "Profit = interest income + fee income − interest paid − loan losses − expenses. Interest = volume × rate.",
        "<p><b>Step 1:</b> interest income on the loans and interest paid on the deposits.</p>"
        "<p><b>Step 2:</b> add the fees.</p>"
        "<p><b>Step 3:</b> subtract the loan losses and the expenses.</p>",
    ),
    q="<p>A bank has loans of NOK 1 000 million at 5% and deposits of NOK 900 million at 2%. Fee income is 6, loan "
      "losses 4 and expenses 14 (NOK million). What is the bank's profit, in NOK million?</p>",
    alternativer=[
        R("NOK 20 million", 20),
        F("NOK 32 million", "This is net interest income only, 50 − 18. It leaves out the fees, the loan losses "
                            "and the expenses.", 32),
        F("NOK 18 million", "This applies the rate spread, 5% − 2%, to all 1 000 of loans: 30 + 6 − 4 − 14. The "
                            "deposits are only 900, so interest paid is 900 × 2% = 18.", 18),
        F("NOK 38 million", "This adds the fees but forgets the loan losses and the expenses: 50 + 6 − 18.", 38),
    ],
    tall=tallsvar(enhet="NOK million"),
    kort="<p><b>NOK 20 million.</b> 1 000 × 5% = 50; 900 × 2% = 18; 50 + 6 − 18 − 4 − 14 = 20.</p>",
    full="<p><b>Step 1: interest.</b> Interest income 1 000 × 0.05 = 50. Interest paid 900 × 0.02 = 18. Net "
         "interest income 32. This spread between lending and deposit rates is the bank's main source of "
         "profit.</p>"
         "<p><b>Step 2: fees.</b> 32 + 6 = 38.</p>"
         "<p><b>Step 3: losses and costs.</b> 38 − 4 − 14 = 20.</p>"
         "<p><b>Check.</b> Add up the plus items (50 + 6 = 56) and the minus items (18 + 4 + 14 = 36): "
         "56 − 36 = 20. Loan losses are where ESG enters: a client hit by an ESG risk may default and the loss "
         "lands on this line.</p>"
         "<p><b>Remember:</b> + interest income + fees − interest paid − loan losses − expenses.</p>",
)

statisk(
    "bnk-r02", tema=K, type="regne",
    hjelp=hjelp3(
        "This is how an ESG factor reaches a credit decision through the value of the collateral. You need the "
        "bank's loss if the borrower defaults.",
        "Loss on default = max(loan − collateral value, 0). New collateral value = old value × (1 − fall).",
        "<p><b>Step 1:</b> find the building's value after the fall.</p>"
        "<p><b>Step 2:</b> compare it with the loan.</p>"
        "<p><b>Step 3:</b> the shortfall, if any, is the loss.</p>",
    ),
    q="<p>A bank lends NOK 80 million against an office building worth NOK 100 million. Weak energy performance "
      "cuts the building's value by 30%. If the borrower defaults and the bank sells the building, what is the "
      "bank's loss?</p>",
    alternativer=[
        R("NOK 10 million", 10),
        F("NOK 30 million", "This is the fall in the building's value, 100 × 30%. The bank loses only the part "
                            "of the loan the building no longer covers.", 30),
        F("NOK 24 million", "This applies the 30% to the loan, 80 × 30%. The fall hits the collateral, not the "
                            "loan.", 24),
        F("NOK 0", "This uses the old value of 100, which covers the loan. After the fall the building is worth "
                   "only 70.", 0),
    ],
    tall=tallsvar(enhet="NOK million"),
    kort="<p><b>NOK 10 million.</b> 100 × (1 − 0.30) = 70; 80 − 70 = 10.</p>",
    full="<p><b>Step 1: the new value.</b> 100 × 0.70 = 70.</p>"
         "<p><b>Step 2: compare.</b> The loan is 80 and the building now covers 70.</p>"
         "<p><b>Step 3: the loss.</b> 80 − 70 = 10. Before the fall the loss on default would have been "
         "max(80 − 100, 0) = 0.</p>"
         "<p><b>Check.</b> The building could lose 20 of its value before the bank lost anything. The fall was 30, "
         "so 30 − 20 = 10 reaches the bank. This is why ESG factors move credit risk through two channels: the "
         "borrower's creditworthiness and the value of the collateral, for example real estate.</p>"
         "<p><b>Remember:</b> a falling collateral value raises the loss given default, so ESG risk in the "
         "collateral is credit risk for the bank.</p>",
)

statisk(
    "bnk-r03", tema=K, type="regne",
    hjelp=hjelp3(
        "This is the green asset ratio (GAR) in the EBA Pillar 3 disclosures. You need the right numerator and "
        "the right denominator.",
        "GAR = exposures financing taxonomy-aligned activities / covered exposures (large NFRD corporates and "
        "retail).",
        "<p><b>Step 1:</b> pick the taxonomy-aligned exposures as the numerator.</p>"
        "<p><b>Step 2:</b> pick the covered exposures as the denominator.</p>"
        "<p><b>Step 3:</b> divide.</p>",
    ),
    q="<p>A bank's covered exposures to large NFRD corporates and retail are EUR 300 billion. EUR 60 billion "
      "finance taxonomy-eligible activities. EUR 24 billion of those are taxonomy-aligned. What is its "
      "green asset ratio?</p>",
    alternativer=[
        R("8%", 0.08),
        F("40%", "This divides aligned by eligible, 24/60. The GAR measures alignment against all covered "
                 "exposures.", 0.40),
        F("92%", "This is the share that is not taxonomy-aligned, 1 − 24/300.", 0.92),
        F("20%", "This is the eligible share, 60/300. Eligible means the activity is covered by the "
                 "taxonomy, not that it meets the criteria.", 0.20),
    ],
    tall=tallsvar(skala=100, enhet="%"),
    kort="<p><b>8%.</b> GAR = 24/300 = 0.08.</p>",
    full="<p><b>Step 1: numerator.</b> The exposures that finance taxonomy-aligned activities: 24. Eligible (60) "
         "only means the activity is covered by the taxonomy.</p>"
         "<p><b>Step 2: denominator.</b> The GAR is the share of exposures to large (NFRD) corporates and retail "
         "that is aligned: 300.</p>"
         "<p><b>Step 3: divide.</b> 24/300 = 8%.</p>"
         "<p><b>Check.</b> 8% of 300 = 24 ✓. The banking book taxonomy alignment ratio (BTAR) extends the same "
         "idea to exposures to non-NFRD corporates.</p>"
         "<p><b>Remember:</b> GAR = taxonomy-aligned / covered exposures, part of the EBA Pillar 3 ESG "
         "disclosures.</p>",
)

# ============================================================== forsikring

statisk(
    "ins-r01", tema=I, type="regne",
    hjelp=hjelp3(
        "This is the average annual loss (AAL), the first measure of catastrophe risk. You need the expected loss "
        "per year from two events.",
        "AAL = Σ p<sub>i</sub> × L<sub>i</sub>: each event's annual probability times its loss, summed.",
        "<p><b>Step 1:</b> probability times loss for the first event.</p>"
        "<p><b>Step 2:</b> the same for the second.</p>"
        "<p><b>Step 3:</b> add them.</p>",
    ),
    q="<p>An insurer's portfolio can suffer a flood costing 300 with annual probability 2% and a storm costing "
      "1 000 with annual probability 0.5%. No other losses occur. What is the average annual loss?</p>",
    alternativer=[
        R("11", 11),
        F("32.5", "This adds the probabilities and the losses first, 2.5% × 1 300. Each loss must be weighted "
                  "by its own probability.", 32.5),
        F("5.5", "This averages the two expected losses, (6 + 5)/2. Expected losses from different events "
                 "add up.", 5.5),
        F("1 300", "This adds the losses and ignores the probabilities. Both events in one year is very "
                   "unlikely.", 1300),
    ],
    tall=tallsvar(),
    kort="<p><b>11.</b> 0.02 × 300 + 0.005 × 1 000 = 6 + 5 = 11.</p>",
    full="<p><b>Step 1: flood.</b> 0.02 × 300 = 6.</p>"
         "<p><b>Step 2: storm.</b> 0.005 × 1 000 = 5.</p>"
         "<p><b>Step 3: AAL.</b> 6 + 5 = 11 a year.</p>"
         "<p><b>Check.</b> The storm is four times rarer but over three times larger, so it adds almost as much "
         "to the AAL as the flood. Yet a storm year costs 1 000, about 90 years of AAL. The AAL belongs in "
         "premiums and technical provisions; the tail is the job of equity and risk sharing.</p>"
         "<p><b>Remember:</b> AAL = probability × loss, summed over events. It says nothing about how bad a "
         "single year can be.</p>",
)

statisk(
    "ins-r02", tema=I, type="regne",
    hjelp=hjelp3(
        "This is the return period loss and the exceedance frequency. You need the annual probability behind a "
        "return period.",
        "Return period = 1 / annual exceedance probability, so the probability = 1 / return period.",
        "<p><b>Step 1:</b> take one over the return period.</p>"
        "<p><b>Step 2:</b> write it as a percentage.</p>"
        "<p><b>Step 3:</b> check that it is a small number: a rare event.</p>",
    ),
    q="<p>An insurer's 250-year return period loss is NOK 2 billion. What is the annual probability that losses "
      "exceed NOK 2 billion?</p>",
    alternativer=[
        R("0.4%", 0.004),
        F("4%", "This slips a decimal. A 4% chance gives a 25-year return period, ten times too "
                "short.", 0.04),
        F("0.04%", "This slips a decimal the other way. It gives a 2 500-year return period.", 0.0004),
        F("99.6%", "This is the chance that losses stay below NOK 2 billion: the confidence level, not the "
                   "exceedance probability.", 0.996),
    ],
    tall=tallsvar(skala=100, enhet="%"),
    kort="<p><b>0.4%.</b> 1/250 = 0.004 = 0.4% a year.</p>",
    full="<p><b>Step 1: invert.</b> The return period is the inverse of the annual exceedance probability: "
         "1/250 = 0.004.</p>"
         "<p><b>Step 2: percentage.</b> 0.004 = 0.4%.</p>"
         "<p><b>Step 3: check.</b> 250 × 0.004 = 1: on average one exceedance in 250 years. That does not mean "
         "one every 250 years; two can come in a row.</p>"
         "<p><b>Remember:</b> a 1-in-N-year loss has an annual exceedance probability of 1/N. Its complement, "
         "1 − 1/N, is a confidence level, the language of VaR.</p>",
)

statisk(
    "ins-r03", tema=I, type="regne",
    hjelp=hjelp3(
        "This is value at risk (VaR) on a loss distribution and the two buffers on an insurer's balance sheet. "
        "You need the part equity must cover.",
        "VaR = EL + UL. Technical provisions cover expected claims (EL), equity covers unexpected claims (UL).",
        "<p><b>Step 1:</b> write VaR as expected plus unexpected loss.</p>"
        "<p><b>Step 2:</b> solve for the unexpected loss.</p>"
        "<p><b>Step 3:</b> match each part to its buffer.</p>",
    ),
    q="<p>An insurer's annual loss distribution has an expected loss of 150 and a 99.5% value at risk of 900. "
      "Technical provisions cover the expected loss. How much equity is needed to cover losses up to the "
      "VaR?</p>",
    alternativer=[
        R("750", 750),
        F("900", "This is the whole VaR. The expected part, 150, is already covered by technical provisions.",
          900),
        F("1 050", "This adds the expected loss to the VaR. The VaR already includes it: VaR = EL + UL.", 1050),
        F("150", "This is the expected loss, covered by technical provisions. Equity is for the unexpected "
                 "part.", 150),
    ],
    tall=tallsvar(),
    kort="<p><b>750.</b> UL = VaR − EL = 900 − 150 = 750.</p>",
    full="<p><b>Step 1: split the VaR.</b> On the loss distribution, VaR = EL + UL.</p>"
         "<p><b>Step 2: the unexpected loss.</b> UL = 900 − 150 = 750.</p>"
         "<p><b>Step 3: the buffers.</b> Technical provisions cover the expected claims, 150. Equity covers the "
         "unexpected claims, 750.</p>"
         "<p><b>Check.</b> 150 + 750 = 900 = VaR ✓. Losses beyond 900 still happen, with probability 0.5% a "
         "year: VaR is not the largest possible loss.</p>"
         "<p><b>Remember:</b> VaR = EL + UL. Provisions for the expected, equity for the unexpected.</p>",
)

statisk(
    "ins-r04", tema=I, type="regne",
    hjelp=hjelp3(
        "This is the Dutch central bank's (DNB, 2017) scenario analysis of climate-related claims on homeowner's "
        "insurance. You need the future claims as a share of today's premiums.",
        "Share = climate-related claims / premiums. Use the base the question names.",
        "<p><b>Step 1:</b> take the projected climate-related claims.</p>"
        "<p><b>Step 2:</b> divide by the premiums, not by the claims.</p>"
        "<p><b>Step 3:</b> compare with today's share.</p>",
    ),
    q="<p>Homeowner's insurance brings in premiums of EUR 3 096 million. Total claims are 1 858, of which 409 are "
      "climate-related. A 3.5 °C scenario lifts climate-related claims to 945. With premiums unchanged, what "
      "share of premiums would they take?</p>",
    alternativer=[
        R("30.5%", 945 / 3096),
        F("13.2%", "This is today's share, 409/3 096. The question asks about the scenario.", 409 / 3096),
        F("131%", "This is the increase in climate-related claims, 945/409 − 1, not a share of premiums.",
          945 / 409 - 1),
        F("50.9%", "This divides by today's total claims, 945/1 858. The question asks for a share of "
                   "premiums.", 945 / 1858),
    ],
    tall=tallsvar(skala=100, enhet="%"),
    kort="<p><b>30.5%.</b> 945/3 096 = 0.305.</p>",
    full="<p><b>Step 1: the claims.</b> In the higher estimate for 3.5 °C, climate-related claims in 2085 are "
         "EUR 945 million.</p>"
         "<p><b>Step 2: the share.</b> 945/3 096 = 30.5%.</p>"
         "<p><b>Step 3: compare.</b> Today: 409/3 096 = 13.2%. The share more than doubles, because the claims "
         "rise by 945/409 − 1 = 131%.</p>"
         "<p><b>Check.</b> 30.5% of 3 096 ≈ 945 ✓. The rise comes from rain and hail; storm claims stay at 187. "
         "With premiums unchanged, the other costs and the profit margin (1 238 today) would have to absorb it, "
         "so premiums must rise or margins shrink.</p>"
         "<p><b>Remember:</b> climate change raises expected claims, which belong in premiums and provisions.</p>",
)

# ============================================================== koalisjoner

statisk(
    "coa-r01", tema=C, type="regne",
    hjelp=hjelp3(
        "This is free riding in a coalition. Each member bears its own cost of complying, while the benefit is "
        "shared by all.",
        "Own net gain from complying = own share of the benefit created − own cost. Share = benefit / number of "
        "members.",
        "<p><b>Step 1:</b> find the part of the benefit the member itself receives.</p>"
        "<p><b>Step 2:</b> subtract its own cost.</p>"
        "<p><b>Step 3:</b> read the sign: negative means shirking pays.</p>",
    ),
    q="<p>A coalition has 10 members. Complying with its principles costs a member 6. Each member that complies "
      "creates a benefit of 20, shared equally by all 10 members. What is one member's own net gain from "
      "complying?</p>",
    alternativer=[
        R("−4", -4),
        F("+14", "This is the gain for the coalition as a whole, 20 − 6. The member itself receives only a "
                 "tenth of the benefit.", 14),
        F("+2", "This is the member's share of the benefit, 20/10, before its own cost of 6.", 2),
        F("−6", "This counts the cost but forgets that the member also receives its own share of 2.", -6),
    ],
    tall=tallsvar(),
    kort="<p><b>−4.</b> 20/10 − 6 = 2 − 6 = −4.</p>",
    full="<p><b>Step 1: own share.</b> The benefit of 20 is split over 10 members: 2 each.</p>"
         "<p><b>Step 2: net gain.</b> 2 − 6 = −4.</p>"
         "<p><b>Step 3: read it.</b> Complying costs the member 4 net, so the individually rational move is to "
         "sign up and then shirk. Yet each compliance adds 20 − 6 = 14 for the group, so the coalition is better "
         "off if all comply.</p>"
         "<p><b>Check.</b> If all 10 comply, each member gets 10 × 2 − 6 = 14. If one shirks while the others "
         "comply, it gets 9 × 2 = 18 &gt; 14. That gap is the free-rider problem. Ostrom's design principles, "
         "monitoring and sanctions, close it by making shirking visible and costly: here a sanction above 4 "
         "would do.</p>"
         "<p><b>Remember:</b> private cost, shared benefit: that is why coalitions need monitoring and "
         "sanctions.</p>",
)

# ============================================================== gjest

statisk(
    "gst-r01", tema=G, type="regne",
    hjelp=hjelp3(
        "This is why concrete's CO2 footprint is mostly a cement problem and cement's mostly a calcination "
        "problem. You need calcination's share of concrete's CO2.",
        "Share of the whole = share of the part × the part's share of the whole. Use CO2 shares, not weight.",
        "<p><b>Step 1:</b> cement's share of concrete's CO2.</p>"
        "<p><b>Step 2:</b> calcination's share of cement's CO2.</p>"
        "<p><b>Step 3:</b> multiply.</p>",
    ),
    q="<p>Cement is 14% of concrete by weight but causes 91% of its CO2 emissions. Calcination causes 64% of the "
      "CO2 from cement production. What share of concrete's CO2 emissions comes from calcination?</p>",
    alternativer=[
        R("58%", 0.91 * 0.64),
        F("64%", "This is calcination's share of cement's CO2. It must be scaled by cement's 91% share of "
                 "concrete's CO2.", 0.64),
        F("9%", "This uses cement's share of the weight, 14% × 64%. The question is about CO2, where cement's "
                "share is 91%.", 0.14 * 0.64),
        F("91%", "This is cement's whole share of concrete's CO2, fuel and other sources included.", 0.91),
    ],
    tall=tallsvar(skala=100, enhet="%", rel=0.01),
    kort="<p><b>58%.</b> 0.91 × 0.64 = 0.582.</p>",
    full="<p><b>Step 1: cement in concrete.</b> 91% of concrete's CO2 comes from cement, although cement is only "
         "14% of the weight.</p>"
         "<p><b>Step 2: calcination in cement.</b> 64% of cement's CO2 comes from calcination, the chemical "
         "reaction CaCO<sub>3</sub> → CaO + CO<sub>2</sub>. Fuel is 34% and other sources 2%.</p>"
         "<p><b>Step 3: multiply.</b> 0.91 × 0.64 = 0.582, about 58%.</p>"
         "<p><b>Check.</b> Fuel gives 0.91 × 0.34 = 31% and other 0.91 × 0.02 = 2%; with the 9% from sand, "
         "gravel and additives the total is 58 + 31 + 2 + 9 = 100 ✓. Calcination releases CO2 whatever the "
         "fuel, so cleaner energy cannot remove most of it: that is the case for carbon capture.</p>"
         "<p><b>Remember:</b> concrete's CO2 is mostly cement's. Cement's is mostly process CO2 from "
         "calcination.</p>",
)

statisk(
    "gst-r02", tema=G, type="regne",
    hjelp=hjelp3(
        "This is avoided emissions as WBCSD defines them. You need the right reference scenario.",
        "Avoided emissions = life-cycle emissions in the reference scenario (the most likely alternative without "
        "the solution) − life-cycle emissions with the solution.",
        "<p><b>Step 1:</b> pick the most likely alternative as the reference, not the worst one.</p>"
        "<p><b>Step 2:</b> take the solution's own life-cycle emissions.</p>"
        "<p><b>Step 3:</b> subtract.</p>",
    ),
    q="<p>An electric ferry emits 3 000 t CO2e over its life cycle. Without it, the operator would most likely "
      "buy a new diesel ferry emitting 10 000 t. The oldest diesel ferry on the market would emit 14 000 t. What "
      "are the avoided emissions?</p>",
    alternativer=[
        R("7 000 t CO2e", 7000),
        F("11 000 t CO2e", "This compares with the oldest ferry, 14 000 − 3 000. The reference scenario is the "
                           "most likely alternative, not the dirtiest.", 11000),
        F("3 000 t CO2e", "This is the electric ferry's own life-cycle emissions, not what it avoids.", 3000),
        F("4 000 t CO2e", "This is the gap between the two diesel ferries, 14 000 − 10 000. The solution is "
                          "the electric ferry.", 4000),
    ],
    tall=tallsvar(enhet="t CO2e"),
    kort="<p><b>7 000 t CO2e.</b> 10 000 − 3 000 = 7 000.</p>",
    full="<p><b>Step 1: the reference.</b> WBCSD defines avoided emissions as the estimated difference in full "
         "life-cycle emissions between a scenario where a solution is used and a reference scenario where it is "
         "not, the most likely alternative. Here that is the new diesel ferry: 10 000 t.</p>"
         "<p><b>Step 2: the solution.</b> 3 000 t.</p>"
         "<p><b>Step 3: subtract.</b> 10 000 − 3 000 = 7 000 t.</p>"
         "<p><b>Check.</b> 3 000 + 7 000 = 10 000 ✓. Choosing the oldest ferry would inflate the figure by "
         "4 000 t, which is exactly why the reference must be the most likely alternative. Avoided emissions are "
         "an estimate against a world without the solution, not a cut in the maker's own emissions.</p>"
         "<p><b>Remember:</b> avoided = most likely alternative − solution, both over the full life cycle.</p>",
)

statisk(
    "gst-r03", tema=G, type="regne",
    hjelp=hjelp3(
        "This is how a physical climate risk reaches valuation through margins. With high fixed costs, a small "
        "loss in sales hits EBITDA hard.",
        "EBITDA = sales − variable costs − extra costs − fixed costs. Change = new EBITDA / old EBITDA − 1.",
        "<p><b>Step 1:</b> EBITDA before the heat.</p>"
        "<p><b>Step 2:</b> EBITDA after the heat: lower sales, the same costs plus the extra cost.</p>"
        "<p><b>Step 3:</b> the percentage change, measured on EBITDA.</p>",
    ),
    q="<p>A feedstock collector has sales of 100, variable costs of 55 and fixed costs of 30. A heat wave cuts "
      "the yield, so sales fall 4% from the same intake and costs. Extra cooling costs 2. By how much does EBITDA "
      "fall?</p>",
    alternativer=[
        R("40%", 0.40),
        F("4%", "This is the fall in sales. With high fixed costs, EBITDA falls by much more.", 0.04),
        F("27%", "This forgets the extra cooling cost: (15 − 11)/15. The cooling adds 2 more.", 4 / 15),
        F("6%", "This is the fall of 6 measured against sales of 100. The change in EBITDA is measured on "
                "EBITDA, 15.", 0.06),
    ],
    tall=tallsvar(skala=100, enhet="%"),
    kort="<p><b>40%.</b> Before: 100 − 55 − 30 = 15. After: 96 − 55 − 2 − 30 = 9. 9/15 − 1 = −40%.</p>",
    full="<p><b>Step 1: before.</b> 100 − 55 − 30 = 15.</p>"
         "<p><b>Step 2: after.</b> Sales 100 × 0.96 = 96. The intake is the same, so variable costs stay 55. "
         "EBITDA = 96 − 55 − 2 − 30 = 9.</p>"
         "<p><b>Step 3: the change.</b> 9/15 − 1 = −0.40, a fall of 40%.</p>"
         "<p><b>Check.</b> The fall is 4 from lost sales plus 2 from cooling, 6 in all: 6/15 = 40% ✓. "
         "Operating leverage turns a 4% yield loss into a 40% EBITDA loss. This is the investor's question: which "
         "channel does an ESG issue hit (here margins) and is it priced?</p>"
         "<p><b>Remember:</b> with high fixed costs, a small hit to sales or costs is a large hit to EBITDA.</p>",
)

# ============================================================== artikler

statisk(
    "art-r01", tema=A, type="regne",
    hjelp=hjelp3(
        "This is Hart and Zingales' prosocial shareholder, who puts weight λ on the damage a decision causes "
        "when she feels responsible for it. You need the λ at which she switches to clean.",
        "Vote clean if and only if λ × d &gt; π<sub>dirty</sub> − π<sub>clean</sub>, so the threshold is "
        "λ = (π<sub>dirty</sub> − π<sub>clean</sub>)/d. Her stake cancels.",
        "<p><b>Step 1:</b> the profit she gives up by choosing clean.</p>"
        "<p><b>Step 2:</b> the damage clean avoids.</p>"
        "<p><b>Step 3:</b> divide the first by the second.</p>",
    ),
    q="<p>In Hart and Zingales' model, a shareholder weighs damage by λ when she votes. The clean action earns "
      "profit 90 with no damage. The dirty action earns 120 and causes damage 40. Above which λ does she vote "
      "clean?</p>",
    alternativer=[
        R("0.75", 0.75),
        F("0.33", "This divides the profit gap by the clean profit, 30/90. The gap must be weighed against the "
                 "damage.", 30 / 90),
        F("0.25", "This divides the profit gap by the dirty profit, 30/120.", 0.25),
        F("1.33", "This turns the ratio upside down, 40/30. λ cannot exceed 1, so this cannot be the "
                  "threshold.", 40 / 30),
    ],
    tall=tallsvar(),
    kort="<p><b>0.75.</b> She votes clean if λ × 40 &gt; 120 − 90 = 30, so λ &gt; 30/40 = 0.75.</p>",
    full="<p><b>Step 1: the profit gap.</b> 120 − 90 = 30.</p>"
         "<p><b>Step 2: the damage.</b> 40.</p>"
         "<p><b>Step 3: the threshold.</b> λ × 40 &gt; 30 gives λ &gt; 0.75.</p>"
         "<p><b>Check.</b> At λ = 0.75 the dirty action is worth 120 − 0.75 × 40 = 90 in her decision payoff, the "
         "same as clean ✓. Her stake does not matter: it multiplies both sides. Hart and Zingales' own example "
         "has profit 100 clean against 150 dirty with damage 60. Its threshold is 50/60 = 5/6. Society, which "
         "counts damage fully (λ = 1), prefers clean here, since 90 &gt; 120 − 40 = 80.</p>"
         "<p><b>Remember:</b> vote clean if λd &gt; π<sub>dirty</sub> − π<sub>clean</sub>. Shareholder welfare "
         "is not market value: a less profitable action can win the vote.</p>",
)

statisk(
    "art-r02", tema=A, type="regne",
    hjelp=hjelp3(
        "This is why, in Hart and Zingales' model, no prosocial bidder buys a dirty firm to make it clean. You "
        "need the bidder's final payoff.",
        "Final payoff = what the bidder ends up owning − what it paid. Damage enters the decision payoff only: "
        "no warm glow and no cold glow in the final payoff.",
        "<p><b>Step 1:</b> the price paid: the dirty firm's market value.</p>"
        "<p><b>Step 2:</b> the value owned afterwards: the clean profit.</p>"
        "<p><b>Step 3:</b> subtract, leaving the damage out.</p>",
    ),
    q="<p>In Hart and Zingales' model, a prosocial bidder buys all shares of a dirty firm at its market value of "
      "200 and switches it to clean. Clean profit is 140; the dirty action caused damage of 90. What is the "
      "bidder's final payoff?</p>",
    alternativer=[
        R("−60", -60),
        F("+30", "This adds the avoided damage as a warm glow, 140 − 200 + 90. In the final payoff there is no "
                 "warm glow.", 30),
        F("+140", "This forgets the price paid for the shares.", 140),
        F("−150", "This subtracts the damage of 90 as well, but the clean firm causes none and damage never "
                  "enters the final payoff.", -150),
    ],
    tall=tallsvar(),
    kort="<p><b>−60.</b> −200 + 140 = −60.</p>",
    full="<p><b>Step 1: the price.</b> To get the shareholders to tender, the bidder must pay at least the market "
         "value of the dirty firm, 200.</p>"
         "<p><b>Step 2: what it owns.</b> Once in control it feels responsible and chooses clean, worth 140.</p>"
         "<p><b>Step 3: the payoff.</b> −200 + 140 = −60, a loss.</p>"
         "<p><b>Check.</b> Hart and Zingales write the payoff as −π<sub>dirty</sub> + π<sub>clean</sub> &lt; 0; "
         "their numbers, −150 + 100, give −50. Removing the damage would raise social surplus (140 &gt; 200 − 90 "
         "= 110), yet no single bidder will pay for it. Each prosocial investor prefers someone else to take the "
         "loss: a collective action problem.</p>"
         "<p><b>Remember:</b> a bidder can profit by turning clean into dirty, but loses by turning dirty into "
         "clean. That asymmetry drives the amoral drift.</p>",
)
