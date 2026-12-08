# -*- coding: utf-8 -*-
"""Eksamenstrening FIE459, eksamensuka pakke D: sant/usant.

   Forelesning 10 (obligasjoner), 11 (bank), 12 (forsikring) og 13 (koalisjoner).
   bnd-tf01 … bnd-tf12, bnk-tf01 … bnk-tf12, ins-tf01 … ins-tf12, coa-tf01 … coa-tf12.
   Seks sanne og seks usanne per tema. Hver usann påstand er usann på én konkret
   måte (byttet retning, feil kobling, for sterk påstand).

   Kilder: manualkapitlene k10 til k13, foilene og tekstingen av opptak 10 til 12.
   Spesifikasjon: docs/fie459-eksamensuke-spek.md § 3.
"""
from trening_lib import *  # noqa: F401,F403

# ============================================================== obligasjoner
B = "obligasjoner"

sant(
    "bnd-tf01", tema=B,
    q="<p>For a bondholder, an ESG strength that lifts the firm's asset value far above the face value of its debt "
      "adds little, because the bondholder's payoff is capped at what it was promised.</p>",
    sann=True,
    felle="<p>The bondholder gets the face value whether the assets end a little or far above it. Only the "
          "downside, falling below D, changes what it receives.</p>",
    kort="<p><b>True.</b> Debt pays at most D. ESG matters for bonds mainly through the downside: default risk, loss "
         "given default and the rating.</p>",
    full="<p><b>The payoff.</b> Lecture 10 starts from the payoff of debt and equity. Above D, debt holders get D "
         "and equity holders keep the rest. Below D, the firm defaults and debt holders take what is left.</p>"
         "<p><b>Why the statement holds.</b> An ESG strength that pushes asset value higher above D benefits equity, "
         "not debt. An ESG problem that pushes asset value below D hurts debt. That is why ESG enters bonds as "
         "risk.</p>"
         "<p><b>The usual mix-up.</b> Assuming bondholders and shareholders care about ESG in the same way.</p>"
         "<p><b>Remember:</b> for bonds, ESG is a downside story.</p>",
    hjelp=hjelp3("This is about how a bondholder's payoff depends on the firm's asset value.",
                 "Debt holders receive at most the face value D. Equity holders keep everything above D.",
                 "<p><b>Step 1: what does the bondholder receive when assets end well above D?</b></p>"
                 "<p><b>Step 2: does a further rise change that?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf02", tema=B,
    q="<p>In a levered firm, the shareholders' payoff at maturity has the same shape as a put option on the "
      "firm's assets with a strike equal to the face value of debt.</p>",
    sann=False,
    felle="<p>A put pays more the further the asset value falls. Shareholders get nothing below D and everything "
          "above it, which is the opposite shape.</p>",
    kort="<p><b>False.</b> Equity has the shape of a call option: zero below D and rising one for one above it. The "
         "lender is the one who has in effect written a put.</p>",
    full="<p><b>The shapes.</b> In lecture 10 the lecturer compared the payoffs with options and said this could "
         "come up on the exam. Equity holders get nothing if assets end below D and the excess above D otherwise: "
         "the payoff of a call with strike D. Debt holders get D minus the shortfall below D: the face value plus "
         "a short put.</p>"
         "<p><b>Why the statement fails.</b> It gives equity the put. A put gains when the asset value falls, while "
         "shareholders lose everything then.</p>"
         "<p><b>Remember:</b> equity is the call; debt carries the short put.</p>",
    hjelp=hjelp3("This is about which option shape matches the payoff to shareholders.",
                 "A call pays the excess of the underlying over the strike. A put pays the shortfall below the strike.",
                 "<p><b>Step 1: sketch what shareholders get below and above D.</b></p>"
                 "<p><b>Step 2: compare with the payoff of a call and of a put.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf03", tema=B,
    q="<p>Credit migration risk causes a loss for a bondholder who keeps the bond to maturity and receives every "
      "coupon and the face value in full.</p>",
    sann=False,
    felle="<p>A downgrade lowers the price, but a holder who never sells and is paid in full never has to accept "
          "that price.</p>",
    kort="<p><b>False.</b> Migration risk is a price risk. It becomes a realised loss when the bond is sold before "
         "maturity at the lower price.</p>",
    full="<p><b>The risk.</b> Credit migration risk is the risk of a rating change. After a downgrade the yield "
         "investors demand rises and since the coupon is fixed the price falls.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer said this is not something a bondholder should worry "
         "about if the firm stays sound and the bondholder does not sell: holding to maturity, you still get the "
         "coupons and the face value. The loss bites when you must sell before maturity.</p>"
         "<p><b>Why the statement fails.</b> It assigns a realised loss to the holder who is paid in full.</p>"
         "<p><b>Remember:</b> a downgrade hurts the seller, not the holder who is paid in full.</p>",
    hjelp=hjelp3("This is about when a downgrade turns into a loss for a bondholder.",
                 "A rating change moves the market price of a fixed-coupon bond. The promised payments stay the same.",
                 "<p><b>Step 1: what does a downgrade change: the payments or the price?</b></p>"
                 "<p><b>Step 2: does this holder ever trade at the new price?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf04", tema=B,
    q="<p>In S&amp;P's corporate rating framework shown in lecture 10, management and governance is a named factor, "
      "while environmental and social issues have no box of their own.</p>",
    sann=True,
    felle="<p>Look at the list of modifiers: governance is named among them, but no box is labelled environmental "
          "or social.</p>",
    kort="<p><b>True.</b> Governance appears among the modifiers. E and S reach the rating indirectly, through the "
         "other factors.</p>",
    full="<p><b>The framework.</b> S&amp;P builds a corporate rating from country risk, industry risk and "
         "competitive position, combined with cash flow and leverage. It adjusts for diversification, capital "
         "structure, financial policy, liquidity, management and governance and comparable ratings and finally "
         "for group or government influence.</p>"
         "<p><b>What she said.</b> The lecturer said governance is often neglected by students but not by "
         "practitioners: ill-governed firms are more prone to moral hazard.</p>"
         "<p><b>E and S.</b> They have no box, but S&amp;P says the question is not if ESG factors affect ratings, "
         "but how. They work through cash flows, competitive position and risk.</p>"
         "<p><b>Remember:</b> in the S&amp;P chart, only the G has its own box.</p>",
    hjelp=hjelp3("This is about which ESG pillar appears by name in S&amp;P's rating chart.",
                 "S&amp;P lists building blocks, then modifiers, then a final adjustment. Check which of the three "
                 "pillars is named among them.",
                 "<p><b>Step 1: list the modifiers.</b></p><p><b>Step 2: look for E, S and G among them.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf05", tema=B,
    q="<p>Unlike a green bond, a sustainability-linked bond requires the issuer to tell investors which projects "
      "the money will fund.</p>",
    sann=False,
    felle="<p>Naming the projects is what a use-of-proceeds bond requires. A sustainability-linked bond leaves the "
          "money free and sets targets instead.</p>",
    kort="<p><b>False.</b> It is the other way round. A green bond earmarks the money; a sustainability-linked bond "
         "ties the coupon to performance targets.</p>",
    full="<p><b>Two logics.</b> Green, social and sustainability bonds are use-of-proceeds bonds: the issuer must "
         "describe the projects and track the money in a separate account. In lecture 10 the lecturer described "
         "the sustainability-linked bond as different: the issuer does not need to tell investors the project but "
         "must set a performance target, such as a 30% cut in emissions. Miss it and the coupon rises; meet it and "
         "the coupon falls.</p>"
         "<p><b>Why the statement fails.</b> It swaps the two families.</p>"
         "<p><b>Remember:</b> green bonds tie the use; sustainability-linked bonds tie the price.</p>",
    hjelp=hjelp3("This is about what each family of labelled bond ties down.",
                 "One family earmarks the proceeds for eligible projects. The other leaves the money free and links "
                 "its terms to targets.",
                 "<p><b>Step 1: which family earmarks the money?</b></p>"
                 "<p><b>Step 2: does the statement give that feature to the right bond?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf06", tema=B,
    q="<p>Under the Green Bond Principles, the issuer must report on how the proceeds have been used.</p>",
    sann=True,
    felle="<p>Reporting is one of the four components of the Green Bond Principles and on the use of proceeds it "
          "is mandatory.</p>",
    kort="<p><b>True.</b> The four components are use of proceeds, project evaluation and selection, management of "
         "proceeds and reporting and reporting on the use of proceeds is mandatory.</p>",
    full="<p><b>The four components.</b> Use of proceeds (exclusively for green projects, described in the legal "
         "documentation), project evaluation and selection (environmental objectives, the process and the "
         "eligibility criteria), management of proceeds (a sub-account, tracked and verified) and reporting.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer walked through the four aspects and said these bonds "
         "will be covered on the final exam. The point of all four is that investors know how their money is "
         "spent.</p>"
         "<p><b>The usual mix-up.</b> Thinking the principles are mandatory law. They are voluntary ICMA "
         "principles, but an issuer that follows them must report.</p>"
         "<p><b>Remember:</b> use, selection, management, reporting.</p>",
    hjelp=hjelp3("This is about the four components of the Green Bond Principles.",
                 "The components cover what the money is for, how projects are chosen, how the money is held and what "
                 "is disclosed afterwards.",
                 "<p><b>Step 1: list the four components.</b></p>"
                 "<p><b>Step 2: check whether disclosure afterwards is among them.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf07", tema=B,
    q="<p>In Schoenmaker &amp; Schramade's table of ESG issues for bonds, climate change and biodiversity "
      "are listed among the issues that matter mostly for sovereign bonds.</p>",
    sann=False,
    felle="<p>Climate change and biodiversity sit in the shared column, relevant to both corporate and "
          "sovereign bonds. The mostly sovereign environmental issues are natural disasters and land system "
          "change.</p>",
    kort="<p><b>False.</b> Climate change and biodiversity matter for corporate and sovereign bonds alike. "
         "Natural disasters and land system change are the mostly sovereign E issues.</p>",
    full="<p><b>The table.</b> Schoenmaker &amp; Schramade sort the ESG issues relevant to bonds into three "
         "columns: corporate and sovereign, mostly sovereign and mostly corporate. In the E row, climate "
         "change, biodiversity, energy, pollution and natural resources are shared. Natural disasters and land"
         " system change lean sovereign; product stewardship and redemption of used products lean "
         "corporate.</p><p><b>What she said.</b> In lecture 10 the lecturer went through the table and singled"
         " out corruption as more of an issue at the sovereign debt level. An issue lands in a one-sided "
         "column when it attaches to a state or to a firm.</p><p><b>Remember:</b> climate change is a shared "
         "issue; natural disasters lean sovereign.</p>",
    hjelp=hjelp3("This is about where environmental issues sit in the table of ESG issues for bonds.",
                 "The table has three columns: issues for both kinds of bond, issues mostly for sovereigns and issues "
                 "mostly for corporates. Ask whether an issue affects firms and states alike.",
                 "<p><b>Step 1: does climate change affect firms as well as states?</b></p><p><b>Step 2: which E "
                 "issues are tied to a country's territory?</b></p><p><b>Step 3: decide.</b> If every part of the "
                 "statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does "
                 "not.</p>"),
)

sant(
    "bnd-tf08", tema=B,
    q="<p>Lecture 10 described the bond market as larger than the equity market, even though shares are easier for "
      "individual investors to buy and sell.</p>",
    sann=True,
    felle="<p>Ease of trading and market size are different things. The lecture lists market size as a reason why "
          "bonds matter.</p>",
    kort="<p><b>True.</b> Market size is one of the five reasons bonds matter for sustainability. Equity gets more "
         "attention because it is easier to enter, not because it is bigger.</p>",
    full="<p><b>The five reasons.</b> Lecture 10 lists maturity, market size, shorting bad bonds, engagement and "
         "signaling.</p>"
         "<p><b>What she said.</b> The lecturer said debt overall is an even larger market than equity, although "
         "equity is easier to trade and easier to enter for individual investors. People talk more about stocks "
         "because buying and selling them is easy, but the bond market is larger. She also showed that listed "
         "equity is only a small part of the global market portfolio.</p>"
         "<p><b>The usual mix-up.</b> Equating what is visible with what is large.</p>"
         "<p><b>Remember:</b> bonds are the bigger market, so sustainable finance cannot stop at shares.</p>",
    hjelp=hjelp3("This is about the market size argument for why bonds matter.",
                 "Separate how easy a market is to trade in from how much capital it holds.",
                 "<p><b>Step 1: which market did the lecture call larger?</b></p>"
                 "<p><b>Step 2: which one did it call easier to trade?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf09", tema=B,
    q="<p>Flammer (2021) finds that firms improve their environmental performance after issuing green bonds and "
      "attract more long-term and green investors.</p>",
    sann=True,
    felle="<p>Both results are in the paper: higher environmental ratings and lower CO2 emissions after issuance and "
          "more ownership by long-term and green investors.</p>",
    kort="<p><b>True.</b> Flammer reads these results as signaling: by issuing green bonds firms credibly signal their "
         "commitment to the environment.</p>",
    full="<p><b>The paper.</b> Flammer (2021), «Corporate green bonds», finds that investors respond positively to "
         "green bond announcements, most of all for first-time issuers and certified bonds. After issuance, "
         "issuers improve their environmental performance, with higher environmental ratings and lower CO2 "
         "emissions and ownership by long-term and green investors rises.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer noted that the author is also an adjunct professor at "
         "NHH and said the results are mainly consistent with a signaling mechanism.</p>"
         "<p><b>The usual mix-up.</b> Reading Flammer as evidence of cheaper funding. The paper is about the market "
         "reaction, performance and the investor base.</p>"
         "<p><b>Remember:</b> green bonds work as a credible signal.</p>",
    hjelp=hjelp3("This is about the main findings of Flammer's study of corporate green bonds.",
                 "Flammer looks at the stock market reaction, the issuer's environmental performance afterwards and who "
                 "owns the firm afterwards.",
                 "<p><b>Step 1: what happens to environmental performance after issuance?</b></p>"
                 "<p><b>Step 2: what happens to the investor base?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf10", tema=B,
    q="<p>In Gadzinski, Schuller &amp; Vacchino's (2021) estimate of the global market portfolio, listed equity is "
      "the largest asset class.</p>",
    sann=False,
    felle="<p>In the estimate, real estate, private equity and non-securitised loans are each larger than listed "
          "equity.</p>",
    kort="<p><b>False.</b> Listed equity is only a small part. Real estate, private equity and loans are each "
         "larger.</p>",
    full="<p><b>The estimate.</b> Gadzinski, Schuller &amp; Vacchino (2021) estimate the global market portfolio: "
         "public equity, bonds and money markets, loans, cash, private equity and real estate plus land. Stock "
         "markets were about USD 95 trillion in 2019 out of roughly USD 670 trillion, behind real estate, private "
         "equity and non-securitised loans.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer used the chart to show that the asset class we talk "
         "about most is only a small proportion of the global asset market. Not using the real market portfolio "
         "may be one reason CAPM fails.</p>"
         "<p><b>Remember:</b> most of the world's capital is not listed shares.</p>",
    hjelp=hjelp3("This is about the composition of the global market portfolio shown in lecture 10.",
                 "The estimate covers public equity, bonds, loans, cash, private equity and real estate plus land. "
                 "Compare listed equity with the others.",
                 "<p><b>Step 1: recall the lecture's point about listed equity.</b></p>"
                 "<p><b>Step 2: is any other class larger?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf11", tema=B,
    q="<p>Under ICMA's principles, a sustainability bond is a bond whose coupon is linked to the issuer's "
      "sustainability performance targets.</p>",
    sann=False,
    felle="<p>A sustainability bond is a use-of-proceeds bond: the money goes to a combination of green and "
          "social projects. A coupon linked to targets is the mark of the sustainability-linked bond.</p>",
    kort="<p><b>False.</b> The statement describes a sustainability-linked bond. A sustainability bond applies"
         " its proceeds exclusively to a mix of green and social projects.</p>",
    full="<p><b>The families.</b> ICMA publishes four voluntary sets: the Green Bond Principles, the Social "
         "Bond Principles, the Sustainability Bond Guidelines and the Sustainability-Linked Bond Principles. "
         "Following Sustainalytics (2019), the first three are use-of-proceeds bonds. A sustainability bond "
         "applies the proceeds exclusively to a combination of green and social projects. The sustainability-"
         "linked bond is a general purpose bond whose coupon is tied to targets.</p><p><b>What she said.</b> "
         "In lecture 10 the lecturer described the sustainability-linked bond as the different one: the issuer"
         " need not tell investors the project but must set a performance target.</p><p><b>Remember:</b> "
         "«sustainability» names the projects; «sustainability-linked» names the targets.</p>",
    hjelp=hjelp3("This is about the difference between two bond labels that sound alike.",
                 "One label belongs to the use-of-proceeds family. The other leaves the money free and ties the "
                 "financial terms to targets.",
                 "<p><b>Step 1: what does a sustainability bond do with its proceeds?</b></p><p><b>Step 2: which bond "
                 "ties the coupon to targets?</b></p><p><b>Step 3: decide.</b> If every part of the statement matches "
                 "the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnd-tf12", tema=B,
    q="<p>In ING's sustainability improvement derivative for SBM Offshore, the fixed rate SBM pays falls when SBM "
      "meets its ESG target.</p>",
    sann=True,
    felle="<p>The swap rewards meeting the target with a lower fixed rate and punishes missing it with a penalty.</p>",
    kort="<p><b>True.</b> Meet the target and the fixed rate falls by 5 to 10 basis points; miss it and SBM pays a "
         "penalty of the same size.</p>",
    full="<p><b>The case.</b> In 2019 ING hedged the interest rate risk on SBM Offshore's floating rate credit "
         "facility with a swap in which SBM pays fixed and receives floating. Each year ING sets a target ESG "
         "score, measured by Sustainalytics. Meeting it lowers the fixed rate; missing it adds a penalty.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer said she would not test how derivative products are "
         "designed, but explained the idea: it works very much like a sustainability-linked bond, giving the firm "
         "a financial incentive to meet ESG targets.</p>"
         "<p><b>Contrast.</b> In HSBC's swap with Siemens Gamesa the rate never changes; donations move instead.</p>"
         "<p><b>Remember:</b> a sustainability-linked derivative rewards meeting the target with a lower rate.</p>",
    hjelp=hjelp3("This is about how a sustainability-linked interest rate swap rewards the client.",
                 "The idea is the same as in a sustainability-linked bond: the client's financial terms move with an "
                 "ESG target.",
                 "<p><b>Step 1: what does the client pay in the swap?</b></p>"
                 "<p><b>Step 2: in which direction does that payment move when the target is met?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

# ============================================================== bank
K = "bank"

sant(
    "bnk-tf01", tema=K,
    q="<p>Adverse selection in lending arises after a loan has been granted, when the borrower switches to riskier "
      "behaviour.</p>",
    sann=False,
    felle="<p>Riskier behaviour after the loan is moral hazard. Adverse selection is about hidden information "
          "before the contract.</p>",
    kort="<p><b>False.</b> Adverse selection happens before the contract and is countered by screening. Behaviour "
         "after the loan is moral hazard, countered by monitoring.</p>",
    full="<p><b>The timing.</b> Lecture 11 lists the bank's monitoring role: prevent adverse selection by screening "
         "projects ex ante; prevent moral hazard, the borrower's opportunistic behaviour during the project.</p>"
         "<p><b>What she said.</b> The lecturer recalled that adverse selection happens before a contract is "
         "signed, illustrated by Akerlof's lemons and said she will definitely cover it in the exam. Moral "
         "hazard, such as debt overhang or asset substitution, comes after.</p>"
         "<p><b>Why the statement fails.</b> It describes moral hazard and calls it adverse selection.</p>"
         "<p><b>Remember:</b> before the contract, adverse selection; after it, moral hazard.</p>",
    hjelp=hjelp3("This is about the difference between adverse selection and moral hazard.",
                 "The two are told apart by timing: one concerns hidden information before the contract, the other "
                 "hidden action after it.",
                 "<p><b>Step 1: when does the problem in the statement arise?</b></p>"
                 "<p><b>Step 2: which concept belongs to that moment?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf02", tema=K,
    q="<p>On a bank's own balance sheet, customer deposits are liabilities and the loans it grants "
      "are always assets.</p>",
    sann=True,
    felle="<p>The bank owes depositors their money back and is owed the money it has lent. That makes deposits "
          "liabilities and loans assets.</p>",
    kort="<p><b>True.</b> It is the reverse of an ordinary firm's view, where a bank loan is debt and money in the "
         "bank is an asset.</p>",
    full="<p><b>The flip.</b> In lecture 11 the lecturer set an ordinary firm's balance sheet next to a bank's. For "
         "the bank, the loans it extends enter the asset side because they are the bank's assets. The deposits "
         "enter the liability side because the bank does not own that money and must repay depositors who "
         "withdraw.</p>"
         "<p><b>The consequence.</b> Banks provide long-term loans funded by short-term deposits, which is why a "
         "bank run is dangerous and why regulators focus on the equity cushion.</p>"
         "<p><b>Remember:</b> the bank owns the loans and owes the deposits.</p>",
    hjelp=hjelp3("This is about how a bank's balance sheet differs from an ordinary firm's.",
                 "An asset is something the holder owns or is owed. A liability is something it owes. Take the bank's "
                 "point of view.",
                 "<p><b>Step 1: who owes whom for a loan the bank grants?</b></p>"
                 "<p><b>Step 2: who owes whom for a deposit?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf03", tema=K,
    q="<p>A traditional bank's profit comes mainly from the spread between the rate it charges on loans and the "
      "rate it pays on deposits.</p>",
    sann=True,
    felle="<p>Fee income exists, but for a traditional commercial bank the lending and deposit spread is the main "
          "source of profit.</p>",
    kort="<p><b>True.</b> Loans are funded with deposits and the bank's profitability is set by the spread between "
         "lending and borrowing rates. Fee-earning activities come on top.</p>",
    full="<p><b>The business model.</b> Lecture 11 says loans are funded with deposits and the bank's profitability "
         "is determined by the spread between the lending and borrowing rate. Other fee-earning activities include "
         "underwriting and securities transactions.</p>"
         "<p><b>What she said.</b> The lecturer explained it with a mortgage: the mortgage rate is always higher "
         "than the deposit rate and that spread is how banks make money. She added that the weight of fees varies: "
         "for investment banks the spread is not the main source.</p>"
         "<p><b>Remember:</b> a commercial bank lives on the spread.</p>",
    hjelp=hjelp3("This is about the value drivers of a typical bank.",
                 "A bank's P&amp;L has interest income and fee-based income, minus interest paid, loan losses and "
                 "expenses.",
                 "<p><b>Step 1: what funds a bank's loans?</b></p>"
                 "<p><b>Step 2: what is the gap between what it earns and pays on these?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf04", tema=K,
    q="<p>In Schoenmaker &amp; Schramade's typology for bank loans, exclusion and ESG integration are forms of "
      "value-based banking.</p>",
    sann=False,
    felle="<p>Exclusion (SF 1.0) and ESG integration (SF 2.0) are risk-based. Only impact lending and microfinance "
          "(SF 3.0) are value-based.</p>",
    kort="<p><b>False.</b> Both are risk-based: sustainability enters credit risk management. Value-based banking is "
         "impact lending and microfinance.</p>",
    full="<p><b>The ladder.</b> Schoenmaker &amp; Schramade apply SF 1.0 to 3.0 to bank loans: exclusion (SF 1.0) "
         "and ESG integration (SF 2.0) are risk-based; impact lending and microfinance (SF 3.0) are value-based.</p>"
         "<p><b>What she said.</b> In lecture 11 the lecturer said most banks today still use the risk-based "
         "approach, while microfinance typically runs through specific institutions. Her example of a value bank "
         "was a Dutch bank shown in a video.</p>"
         "<p><b>Why the statement fails.</b> Acting on values in the label is not the test. The test is whether "
         "sustainability is used to manage risk or to create value.</p>"
         "<p><b>Remember:</b> SF 1.0 and 2.0 lending are risk-based; SF 3.0 is value-based.</p>",
    hjelp=hjelp3("This is about placing bank lending strategies on the SF ladder.",
                 "Risk-based banking puts sustainability into credit risk management. Value-based banking lends to "
                 "create social and environmental value with enough return to stay viable.",
                 "<p><b>Step 1: which SF level is exclusion and which is integration?</b></p>"
                 "<p><b>Step 2: which approach do those levels belong to?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf05", tema=K,
    q="<p>Lecture 11 described a bank's most important ESG issues as indirect, arising through its credits and "
      "investments.</p>",
    sann=True,
    felle="<p>The lecture's slide says it outright: the bank's indirect material issues are its credits and "
          "investments.</p>",
    kort="<p><b>True.</b> A bank's own offices emit little. Its big ESG exposure sits in the clients it lends to and "
         "the assets it invests in.</p>",
    full="<p><b>The point.</b> Lecture 11's slide reads: the bank's indirect material issues, credits and "
         "investments. Schoenmaker &amp; Schramade contrast an ordinary firm, whose ESG issues sit in its products "
         "and processes, with a financial institution, whose ESG issues sit primarily in its clients' "
         "activities.</p>"
         "<p><b>What she said.</b> The lecturer said that if there is one sentence she would like the class to take "
         "home on banks' material issues, it is to remember the indirect ones: through lending, which we call "
         "credit and through investment.</p>"
         "<p><b>Remember:</b> look at what a bank finances, not at its own footprint.</p>",
    hjelp=hjelp3("This is about where a bank's material ESG issues sit.",
                 "An ordinary firm's ESG issues sit in its own products and processes. Ask where they sit for an "
                 "institution whose main assets are loans.",
                 "<p><b>Step 1: what are most of a bank's assets?</b></p>"
                 "<p><b>Step 2: whose activities stand behind them?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf06", tema=K,
    q="<p>Of the three loan types DNB presented, the green loan is the one whose margin rises or falls with"
      " pre-agreed sustainability targets, while its proceeds can go to general corporate purposes.</p>",
    sann=False,
    felle="<p>Both features belong to the sustainability-linked loan. DNB's green loan is earmarked for "
          "investments with an environmental benefit and offers at most a possible margin benefit while its "
          "criteria are met.</p>",
    kort="<p><b>False.</b> That is DNB's sustainability-linked loan. The green loan is earmarked for "
         "investments with an environmental benefit.</p>",
    full="<p><b>DNB's three loans.</b> In the DNB guest lecture the green loan is earmarked for investments "
         "with an environmental benefit under the LMA Green Loan Principles, with a possible margin benefit "
         "while the criteria are met. The transition loan is earmarked for investments that aim to cut "
         "emissions. The sustainability-linked loan funds general corporate purposes and its margin rises or "
         "falls with pre-agreed targets.</p><p><b>What she said.</b> In lecture 11 the lecturer said the loans"
         " work like the bonds: for green loans you show how the proceeds are used; for sustainability-linked "
         "loans a target is set and the rate is lower if it is met and higher if not.</p><p><b>Remember:</b> "
         "the green loan ties the use; the sustainability-linked loan ties the price to targets.</p>",
    hjelp=hjelp3("This is about what separates DNB's green loan from its sustainability-linked loan.",
                 "Each loan type ties down something different: where the money goes or how the price moves.",
                 "<p><b>Step 1: which loan type leaves the money free?</b></p><p><b>Step 2: which one moves its margin"
                 " with targets in both directions?</b></p><p><b>Step 3: decide.</b> If every part of the statement "
                 "matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf07", tema=K,
    q="<p>A sustainability-linked loan can finance general corporate purposes, since its interest rate rather than "
      "its use of proceeds is tied to sustainability targets.</p>",
    sann=True,
    felle="<p>The money from a sustainability-linked loan is not earmarked. DNB describes its use as general corporate "
          "purposes.</p>",
    kort="<p><b>True.</b> The rate moves with pre-agreed targets; the money can be used for anything. That is why an "
         "oil company with credible targets can take one.</p>",
    full="<p><b>The loan.</b> Lecture 11 defines sustainability-linked loans as loans that link the interest rate to "
         "the improvement of the company's ESG score or sustainability KPIs. The money is not earmarked. In the "
         "DNB guest lecture the use of proceeds is general corporate purposes and the margin rises or falls with "
         "pre-agreed targets.</p>"
         "<p><b>What she said.</b> The lecturer drew the parallel to sustainability-linked bonds: you do not need to "
         "say which project you are working on, but a target is set and the rate follows it.</p>"
         "<p><b>Remember:</b> a sustainability-linked loan ties the price, not the use.</p>",
    hjelp=hjelp3("This is about what a sustainability-linked loan ties to targets.",
                 "A loan can tie its use of proceeds, its price or both. Check which one this loan ties.",
                 "<p><b>Step 1: is the money earmarked?</b></p>"
                 "<p><b>Step 2: what moves with the targets?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf08", tema=K,
    q="<p>Weber (2010) finds that adding sustainability criteria to a bank's credit rating process makes it worse at "
      "predicting a debtor's financial performance.</p>",
    sann=False,
    felle="<p>Weber finds the opposite: sustainability criteria improve the predictive validity of the credit "
          "rating.</p>",
    kort="<p><b>False.</b> Sustainability criteria help predict a debtor's financial performance and improve the "
         "credit rating process.</p>",
    full="<p><b>The finding.</b> Weber (2010): sustainability criteria can be used to predict the financial "
         "performance of a debtor and improve the predictive validity of the credit rating process. The "
         "sustainability a firm demonstrates influences its creditworthiness.</p>"
         "<p><b>What she said.</b> In lecture 11 the lecturer used the paper to answer the question whether ESG "
         "risks should not already be in a bank's assessment. The answer is no: they were not yet priced in or "
         "used.</p>"
         "<p><b>Why the statement fails.</b> It reverses the direction of the finding.</p>"
         "<p><b>Remember:</b> ESG improves credit forecasts.</p>",
    hjelp=hjelp3("This is about the direction of Weber's finding on sustainability and credit risk.",
                 "Weber tests whether sustainability criteria add predictive power to a bank's credit rating "
                 "process.",
                 "<p><b>Step 1: recall what the slide quoted from Weber.</b></p>"
                 "<p><b>Step 2: compare the direction with the statement.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf09", tema=K,
    q="<p>In the GABV data shown in lecture 11, the return on equity of values-based banks varied less over 2006 to "
      "2015 than that of global systemically important banks.</p>",
    sann=True,
    felle="<p>The standard deviation of ROE was 4.9% for values-based banks against 7.7% for global banks: the "
          "values-based banks were more stable.</p>",
    kort="<p><b>True.</b> Their ROE was similar and their ROE much less volatile, with a higher ROA. They were the "
         "more stable banks.</p>",
    full="<p><b>The data.</b> GABV (2016), cited by Schoenmaker &amp; Schramade: values-based banks had ROA of 0.65% "
         "against 0.53%, ROE of 8.3% against 8.7% and a standard deviation of ROE of 4.9% against 7.7%.</p>"
         "<p><b>What she said.</b> In lecture 11 the lecturer said value banks are actually doing much better. Look "
         "at the return on assets, she said, because ROE depends on leverage. The lower standard deviation is "
         "what we would like to see, because it means lower risk. She added that these are summary statistics "
         "that other factors may drive.</p>"
         "<p><b>Remember:</b> values-based banks: similar ROE, higher ROA, lower volatility.</p>",
    hjelp=hjelp3("This is about the GABV comparison of values-based banks with global banks.",
                 "The comparison covers balance sheet shares, return on assets, return on equity and the variability "
                 "of return on equity.",
                 "<p><b>Step 1: find the measure of variability in the data.</b></p>"
                 "<p><b>Step 2: which group had the lower value?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf10", tema=K,
    q="<p>The Equator Principles are a financial industry benchmark for determining, assessing and managing "
      "environmental and social risk in projects.</p>",
    sann=True,
    felle="<p>That is the Equator Principles' own definition, quoted on the lecture slide.</p>",
    kort="<p><b>True.</b> The ten principles follow a project from review and categorisation to independent "
         "monitoring and reporting.</p>",
    full="<p><b>The principles.</b> Lecture 11 quotes the Equator Principles as «a financial industry benchmark for "
         "determining, assessing and managing environmental and social risk in projects». Ten principles cover "
         "the project cycle: review and categorisation, environmental and social assessment, standards, a "
         "management system and action plan, stakeholder engagement, a grievance mechanism, independent review, "
         "covenants, independent monitoring and reporting and transparency.</p>"
         "<p><b>What she said.</b> The lecturer said she would not test the details of such policies, since they "
         "change fast, but that she may ask about the Equator Principles as the key voluntary banking "
         "principles.</p>"
         "<p><b>Remember:</b> Equator Principles: environmental and social risk in project finance.</p>",
    hjelp=hjelp3("This is about what the Equator Principles are for.",
                 "The Equator Principles are a voluntary banking framework. Ask what kind of financing and what kind "
                 "of risk they deal with.",
                 "<p><b>Step 1: what does a bank use them for?</b></p>"
                 "<p><b>Step 2: compare with the statement.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf11", tema=K,
    q="<p>The Basel capital requirements recalled in lecture 11 require a bank to hold a minimum share of green "
      "assets.</p>",
    sann=False,
    felle="<p>Capital requirements concern how much equity a bank keeps as a cushion. A share of green assets is the "
          "idea behind the green asset ratio.</p>",
    kort="<p><b>False.</b> Basel rules set how much capital or equity a bank must hold. The green asset ratio is a "
         "separate measure of how green its assets are.</p>",
    full="<p><b>Capital requirements.</b> In lecture 11 the lecturer explained them through the bank run: if loans "
         "default and depositors panic, equity serves as a cushion that can stabilise the system. Basel I, II and "
         "III set how much capital a bank must keep.</p>"
         "<p><b>The green asset ratio.</b> She then turned to the green asset ratio: what share of a bank's assets "
         "finances taxonomy-aligned activities, intended to push lending in a green direction. It is reported "
         "under the EBA's Pillar 3 disclosures.</p>"
         "<p><b>Why the statement fails.</b> It gives the capital rules the job of the green asset ratio.</p>"
         "<p><b>Remember:</b> capital rules are about the equity buffer.</p>",
    hjelp=hjelp3("This is about what Basel capital requirements regulate.",
                 "Capital requirements concern a bank's buffer against losses. A different measure looks at the "
                 "greenness of its assets.",
                 "<p><b>Step 1: what part of the balance sheet do capital rules target?</b></p>"
                 "<p><b>Step 2: which measure looks at green assets?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "bnk-tf12", tema=K,
    q="<p>Lecture 11 named large listed companies as the firms for which bank funding is particularly "
      "important.</p>",
    sann=False,
    felle="<p>The lecture names small and medium-sized enterprises. Large listed firms can raise capital by "
          "selling shares.</p>",
    kort="<p><b>False.</b> Banks matter most for SMEs. Large, often listed firms can raise capital by selling shares; "
         "small firms lack that access.</p>",
    full="<p><b>The role.</b> Lecture 11: banks finance the economy and allow businesses to develop, "
         "particularly small and medium-sized enterprises. They screen before granting loans and monitor "
         "afterwards.</p><p><b>What she said.</b> The lecturer explained that large firms are relatively "
         "mature and many are already listed, so they can raise capital fairly easily by selling shares. Small"
         " firms do not have that access and that is where banks come in.</p><p><b>Why the statement "
         "fails.</b> It names the wrong group of firms.</p><p><b>Remember:</b> banks matter most for firms "
         "that cannot reach the stock market.</p>",
    hjelp=hjelp3("This is about which firms depend most on bank funding.",
                 "Ask which firms have access to capital markets and which do not.",
                 "<p><b>Step 1: can a small unlisted firm sell shares easily?</b></p>"
                 "<p><b>Step 2: who then screens and finances it?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

# ============================================================== forsikring
I = "forsikring"

sant(
    "ins-tf01", tema=I,
    q="<p>On an insurer's balance sheet, technical provisions cover unexpected claims while equity covers expected "
      "claims.</p>",
    sann=False,
    felle="<p>The statement swaps the buffers. Provisions are set aside for the claims the insurer expects; equity "
          "absorbs what it did not expect.</p>",
    kort="<p><b>False.</b> Technical provisions cover expected claims; equity covers unexpected claims.</p>",
    full="<p><b>The balance sheet.</b> Lecture 12 shows a typical insurer: assets on one side, technical provisions "
         "and equity on the other. Technical provisions cover expected claims; equity covers unexpected "
         "claims.</p>"
         "<p><b>What she said.</b> The lecturer described provisions as the money set aside to pay clients who "
         "claim, for example after a burst water pipe. When claims rise beyond what was set aside, the gap squeezes "
         "into equity and in the worst case equity goes to zero and the insurer goes bust.</p>"
         "<p><b>Why the statement fails.</b> It swaps the two buffers.</p>"
         "<p><b>Remember:</b> provisions for the expected, equity for the unexpected.</p>",
    hjelp=hjelp3("This is about the two buffers on the funding side of an insurer's balance sheet.",
                 "Pooling makes the average claim predictable. Something else must absorb the bad year.",
                 "<p><b>Step 1: which buffer is planned for the average?</b></p>"
                 "<p><b>Step 2: which absorbs the surprise?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf02", tema=I,
    q="<p>Lecture 12 described non-life insurance as harder to model than life insurance, because its "
      "risks, from natural catastrophes to liability, are more diverse.</p>",
    sann=True,
    felle="<p>The slide calls life insurance fairly stable and easier to predict and non-life insurance more diverse "
          "and more difficult to model.</p>",
    kort="<p><b>True.</b> Natural catastrophes, accidents, fire and liability are more diverse and harder to model than "
         "death, disability and retirement.</p>",
    full="<p><b>The two types.</b> Lecture 12: life insurance covers death, disability and retirement and is fairly "
         "stable and easier to predict. Non-life insurance covers natural catastrophes, accidents, fire and "
         "liability and is more diverse and more difficult to model.</p>"
         "<p><b>Why it matters.</b> Natural catastrophes, where climate change bites hardest, sit on the side that is "
         "already the harder one to model. The lecturer gave car insurance and D&amp;O insurance as non-life "
         "examples.</p>"
         "<p><b>Remember:</b> climate risk lands on the harder-to-model, non-life side.</p>",
    hjelp=hjelp3("This is about the difference between life and non-life insurance.",
                 "Life insurance covers events tied to people's lives. Non-life covers losses from events such as "
                 "catastrophes, accidents, fire and liability.",
                 "<p><b>Step 1: which events are more regular across a large population?</b></p>"
                 "<p><b>Step 2: which are more diverse?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf03", tema=I,
    q="<p>An insurer's one-year value at risk at a 95% confidence level will be exceeded, on average, once "
      "every twenty years.</p>",
    sann=True,
    felle="<p>At 95% confidence, 5% of outcomes lie beyond the VaR and 5% is one year in twenty.</p>",
    kort="<p><b>True.</b> VaR at 95% leaves a 5% chance each year that losses exceed it. It is a threshold, not the "
         "worst case.</p>",
    full="<p><b>VaR.</b> In lecture 12 the lecturer called value at risk the most important of the catastrophe "
         "measures used by practitioners. On the loss distribution, the average is the expected loss, anything "
         "above it the unexpected loss and VaR sits at a confidence level. Her example: if the 95% VaR is 10 "
         "million kroner, there is a 5% chance the loss exceeds 10 million in that year.</p>"
         "<p><b>The usual mix-up.</b> Reading VaR as the largest possible loss. Losses beyond it still happen, with "
         "probability 100% minus the confidence level.</p>"
         "<p><b>Remember:</b> VaR is a threshold with a known chance of being exceeded.</p>",
    hjelp=hjelp3("This is about how to read a value at risk figure.",
                 "VaR at a confidence level is the loss that is exceeded only with the remaining probability.",
                 "<p><b>Step 1: what probability is left beyond the VaR?</b></p>"
                 "<p><b>Step 2: turn that probability into years.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf04", tema=I,
    q="<p>A catastrophe bond allows the issuer to skip or defer scheduled payments to investors if a catastrophic "
      "loss occurs.</p>",
    sann=True,
    felle="<p>That is the lecture's definition: corporate bonds that let the issuer skip or defer payments after a "
          "catastrophic loss.</p>",
    kort="<p><b>True.</b> That is how a cat bond moves part of the tail risk to bond investors, who are paid a higher "
         "coupon for carrying it.</p>",
    full="<p><b>The definition.</b> Lecture 12: catastrophe bonds are corporate bonds that allow the issuer to skip "
         "or defer scheduled payments if a catastrophic loss occurs.</p>"
         "<p><b>What she said.</b> The lecturer explained that cat bonds pay a higher coupon than plain vanilla "
         "bonds because higher returns come with higher risk: after a catastrophe investors may lose part of their "
         "principal or, in a milder case, the coupons.</p>"
         "<p><b>The usual mix-up.</b> Thinking investors receive more after a disaster. They receive less.</p>"
         "<p><b>Remember:</b> after the catastrophe, the cat bond investor pays.</p>",
    hjelp=hjelp3("This is about how a catastrophe bond shares risk.",
                 "A cat bond moves part of an insurer's catastrophe risk to bond investors. Ask what happens to their "
                 "payments when the catastrophe hits.",
                 "<p><b>Step 1: who carries the loss after a catastrophe?</b></p>"
                 "<p><b>Step 2: how does that show in the payments?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf05", tema=I,
    q="<p>In lecture 12's layers of catastrophe risk sharing, government programmes such as the US National"
      " Flood Insurance Programme take the first part of the risk, before insurers and reinsurers share the"
      " rest.</p>",
    sann=False,
    felle="<p>Government programmes come in when insurance and reinsurance do not suffice. They back up the private "
          "layers; they do not replace them.</p>",
    kort="<p><b>False.</b> Insurers and reinsurers share the risk first. Government programmes may cover part of it in "
         "large catastrophes when that does not suffice.</p>",
    full="<p><b>The layers.</b> Lecture 12: a catastrophe can be too big for one insurer, so it is divided "
         "among insurers and reinsurers. Government programmes may cover part of the risk in large "
         "catastrophes when insurance and reinsurance do not suffice. Cat bonds move part of it to "
         "investors.</p><p><b>What she said.</b> The lecturer said government programmes use taxpayers' money:"
         " if a huge catastrophe happens and insurers do not have enough money, the government backs it "
         "up.</p><p><b>Why the statement fails.</b> It puts the backstop first.</p><p><b>Remember:</b> the "
         "state comes in behind insurance and reinsurance.</p>",
    hjelp=hjelp3("This is about the order of the layers that share catastrophe risk.",
                 "The lecture describes risk shared among insurers and reinsurers, government programmes and cat "
                 "bonds. Ask when the government layer comes in.",
                 "<p><b>Step 1: who shares the risk first?</b></p>"
                 "<p><b>Step 2: when does the state step in?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf06", tema=I,
    q="<p>A parametric insurance policy pays when a measured trigger such as wind speed or rainfall is reached, so a "
      "policyholder can suffer heavy damage and still receive nothing.</p>",
    sann=True,
    felle="<p>The payout follows the parameter, not the actual loss. The FT video in lecture 12 showed a hurricane "
          "that narrowly missed its air pressure trigger.</p>",
    kort="<p><b>True.</b> Parametric cover is fast and cheap because it skips loss assessment, but if the trigger is "
         "just missed, a damaged policyholder gets nothing.</p>",
    full="<p><b>The product.</b> The two videos in lecture 12 described parametric insurance: the insurer monitors a "
         "parameter such as rainfall, temperature or wind speed and pays a lump sum once it passes an agreed "
         "threshold. It can be cheaper and pays out immediately.</p>"
         "<p><b>The other side.</b> When a Caribbean hurricane left hundreds of thousands of homes without power but "
         "narrowly missed an air pressure threshold, no payout was triggered.</p>"
         "<p><b>What she said.</b> The lecturer used the two videos to show that every product has two sides.</p>"
         "<p><b>Remember:</b> parametric insurance pays on the trigger, not on the damage.</p>",
    hjelp=hjelp3("This is about what triggers a payment under parametric insurance.",
                 "A parametric policy pays a preset sum when a measured parameter passes a threshold. It does not "
                 "assess the actual loss.",
                 "<p><b>Step 1: what decides whether the policy pays?</b></p>"
                 "<p><b>Step 2: can damage occur without that condition being met?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf07", tema=I,
    q="<p>The components of the catastrophe model in Schoenmaker &amp; Schramade run in the order exposure, hazard, "
      "vulnerability, financial loss and platform.</p>",
    sann=False,
    felle="<p>The model starts with the hazard, the event itself. Exposure comes third, after vulnerability.</p>",
    kort="<p><b>False.</b> The order is hazard, vulnerability, exposure, financial loss and platform.</p>",
    full="<p><b>The model.</b> Hazard is the extent and intensity of the catastrophe. Vulnerability is the relative "
         "damage to the assets. Exposure splits values into buildings, contents and business interruption. "
         "Financial loss turns the physical damage into a total monetary loss before insurance. The platform "
         "integrates the four components.</p>"
         "<p><b>Where changes enter.</b> Climate change works on the hazard, stricter building codes on vulnerability "
         "and more homes on a flood plain on exposure.</p>"
         "<p><b>Why the statement fails.</b> It moves exposure to the front.</p>"
         "<p><b>Remember:</b> event, damage rate, values at risk, money, platform.</p>",
    hjelp=hjelp3("This is about the order of the five components of the catastrophe model.",
                 "The model follows the logic of a disaster: the event, how badly assets are hurt, how much value "
                 "stands in the way, the loss in money and a platform tying it together.",
                 "<p><b>Step 1: which component describes the event itself?</b></p>"
                 "<p><b>Step 2: is that the one the statement lists first?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf08", tema=I,
    q="<p>Gatzert, Reichel &amp; Zitzmann (2020) name a lack of capital as the key barrier to managing "
      "sustainability risks in insurance.</p>",
    sann=False,
    felle="<p>The key barrier in the paper is a lack of data and knowledge, not a lack of capital.</p>",
    kort="<p><b>False.</b> The paper names a lack of data and knowledge as the key barrier. It also calls "
         "climate change important but by far not the only factor.</p>",
    full="<p><b>The paper.</b> Gatzert, Reichel &amp; Zitzmann (2020) map sustainability risks and "
         "opportunities in insurance on the asset side, the liability side and from a broader corporate "
         "perspective. Climate change is important but by far not the only factor, so insurers should take a "
         "broader approach. A key barrier is a lack of data and knowledge.</p><p><b>What she said.</b> In "
         "lecture 12 the lecturer said the class had so far focused on climate change and natural disasters; "
         "the paper's message is that other issues, such as social ones, matter too.</p><p><b>Why the "
         "statement fails.</b> It names the wrong barrier.</p><p><b>Remember:</b> the barrier is data and "
         "knowledge; climate is important but not the only issue.</p>",
    hjelp=hjelp3("This is about the paper on sustainability in insurance shown in lecture 12.",
                 "The paper maps risks and opportunities on the asset side, the liability side and the firm as a "
                 "whole. It then names one key barrier.",
                 "<p><b>Step 1: what do insurers need in order to model sustainability risks?</b></p><p><b>Step 2: "
                 "what does the paper say is missing?</b></p><p><b>Step 3: decide.</b> If every part of the statement "
                 "matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf09", tema=I,
    q="<p>In the DNB (2017) scenario analysis of Dutch homeowner's insurance, projected climate-related claims rise "
      "even when warming is limited to 1.5 °C.</p>",
    sann=True,
    felle="<p>Both 1.5 °C estimates for 2085 lie above the 2016 level of climate-related claims. The rise is much "
          "larger at 3.5 °C.</p>",
    kort="<p><b>True.</b> Claims rise at 1.5 °C and far more at 3.5 °C. DNB here is De Nederlandsche Bank, the Dutch "
         "central bank.</p>",
    full="<p><b>The analysis.</b> Lecture 12's scenario analysis is DNB (2017), De Nederlandsche Bank. In 2016, "
         "climate-related claims (storm, hail and rain) were 409 million euros of 3,096 million in premiums. "
         "Projected for 2085 they reach 450 to 623 million at 1.5 °C and 513 to 945 million at 3.5 °C.</p>"
         "<p><b>What she said.</b> The lecturer read the high estimate as a warning: if the extra claims eat into "
         "other costs and the profit margin, the insurer could make a loss.</p>"
         "<p><b>The usual mix-up.</b> «DNB» is not the Norwegian bank here.</p>"
         "<p><b>Remember:</b> even the mild scenario raises claims.</p>",
    hjelp=hjelp3("This is about the direction of the projected claims in the scenario analysis of lecture 12.",
                 "The analysis compares climate-related claims in a base year with projections under a lower and a "
                 "higher warming scenario.",
                 "<p><b>Step 1: compare the lower warming projections with the base year.</b></p>"
                 "<p><b>Step 2: are they above or below it?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf10", tema=I,
    q="<p>The Insurance Distribution Directive integrates sustainability into how insurance products are designed "
      "and distributed, while Solvency II focuses mainly on capital requirements.</p>",
    sann=True,
    felle="<p>The slide describes Solvency II as having a primary focus on capital requirements and the IDD as "
          "regulating product design and distribution.</p>",
    kort="<p><b>True.</b> Solvency II is about capital and, since August 2022, sustainability in risk management. The "
         "IDD is about product design, distribution and suitability.</p>",
    full="<p><b>Solvency II.</b> An EU directive that codifies and harmonises insurance regulation, with a primary "
         "focus on capital requirements. Since 2 August 2022 delegated acts integrate sustainability risks into "
         "risk management, rules of conduct and product governance.</p>"
         "<p><b>The IDD.</b> It regulates how insurance products are designed and distributed. It now integrates "
         "sustainability into product governance and suitability assessments.</p>"
         "<p><b>What she said.</b> In lecture 12 the lecturer put it simply: Solvency II requires insurers to "
         "integrate sustainability risks into risk management and the IDD into how they distribute and market "
         "their products. Both target only insurers.</p>"
         "<p><b>Remember:</b> Solvency II is capital; the IDD is products and sales.</p>",
    hjelp=hjelp3("This is about the two EU rules aimed at insurers.",
                 "One rule focuses on how much capital an insurer must hold. The other on how products are designed "
                 "and sold.",
                 "<p><b>Step 1: which rule is about capital?</b></p>"
                 "<p><b>Step 2: which one is about products and distribution?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf11", tema=I,
    q="<p>In EY's sustainable finance package for insurers shown in lecture 12, the SFDR applies to non-"
      "life insurers as well as to life insurers.</p>",
    sann=False,
    felle="<p>The SFDR applies only to life insurance, the savings and investment side. Solvency II, the IDD "
          "and the Taxonomy apply to both.</p>",
    kort="<p><b>False.</b> In EY's package the SFDR covers life insurance only, where policies work as savings"
         " and investments. Solvency II, the IDD and the Taxonomy apply to life and non-life insurers.</p>",
    full="<p><b>The package.</b> EY groups four EU rules into a sustainable finance package for insurers. "
         "Solvency II, the Insurance Distribution Directive and the EU Taxonomy apply to life and non-life "
         "insurers. The SFDR applies only to life insurance, where policies work as savings and "
         "investments.</p><p><b>What she said.</b> In lecture 12 the lecturer covered this slide together with"
         " the two insurance rules: Solvency II focuses on capital requirements, while the IDD governs how "
         "products are designed and distributed. Since 2 August 2022 both integrate "
         "sustainability.</p><p><b>Why the statement fails.</b> It extends the SFDR to non-life "
         "insurance.</p><p><b>Remember:</b> the SFDR is for life insurance; the other three cover both.</p>",
    hjelp=hjelp3("This is about which EU rules apply to which kind of insurer.",
                 "The SFDR is a disclosure regulation for financial products that work as savings or investments. Ask "
                 "which kind of insurance policy fits that description.",
                 "<p><b>Step 1: which policies work as savings or investments?</b></p><p><b>Step 2: does a home or car"
                 " policy do that?</b></p><p><b>Step 3: decide.</b> If every part of the statement matches the "
                 "lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "ins-tf12", tema=I,
    q="<p>Lecture 12 listed better access to healthcare as the economic impact of microinsurance and the "
      "difficulty of making the firms profitable as its social impact.</p>",
    sann=False,
    felle="<p>The two are swapped. Better access to healthcare is the social impact; the struggle to be "
          "profitable is the economic one.</p>",
    kort="<p><b>False.</b> Socially, microinsurance improves access to healthcare and reduces catastrophic "
         "expenditures. Economically, the firms are difficult to sustain and make profitable.</p>",
    full="<p><b>Microinsurance.</b> Financial protection of low-income people and micro-enterprises against "
         "health and property risks (Schoenmaker &amp; Schramade 2019). Suppliers are commercial insurers, "
         "community-based organisations and cooperatives and microfinance institutions.</p><p><b>Impact.</b> "
         "Social: better access to healthcare and fewer catastrophic expenditures. Economic: the firms are "
         "difficult to sustain and make profitable.</p><p><b>What she said.</b> In lecture 12 the lecturer "
         "stressed the target group: low-income people who could not afford insurance even before premiums "
         "rose with climate change.</p><p><b>Why the statement fails.</b> It swaps the two "
         "headings.</p><p><b>Remember:</b> microinsurance does social good but struggles to pay its way.</p>",
    hjelp=hjelp3("This is about how the lecture assessed the impact of microinsurance.",
                 "The lecture assesses microinsurance on its suppliers, its economic impact and its social impact.",
                 "<p><b>Step 1: which effect concerns the firms' own finances?</b></p><p><b>Step 2: which concerns the"
                 " clients' lives?</b></p><p><b>Step 3: decide.</b> If every part of the statement matches the "
                 "lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

# ============================================================== koalisjoner
C = "koalisjoner"

sant(
    "coa-tf01", tema=C,
    q="<p>In Schoenmaker &amp; Schramade's Table 4.3, PRI is the only coalition that can end a membership "
      "when a member does not follow its principles.</p>",
    sann=False,
    felle="<p>That power belongs to WBCSD. PRI has sanctions only for its board.</p>",
    kort="<p><b>False.</b> Only WBCSD ends membership on non-adherence. PRI monitors through assessment "
         "reports but has sanctions only for its board.</p>",
    full="<p><b>The table.</b> Table 4.3 scores each coalition on coverage, SF type, monitoring, sanctions and"
         " conflict resolution. Enforcement is the weak spot: most coalitions have no graduated sanctions. "
         "WBCSD alone ends membership on non-adherence and alone has a partial conflict-resolution mechanism. "
         "PRI monitors through assessment reports and has sanctions only for the board.</p><p><b>What she "
         "said.</b> In lecture 13 the lecturer said most coalitions have no sanctions, because membership is "
         "voluntary.</p><p><b>Why the statement fails.</b> It gives WBCSD's sanction to "
         "PRI.</p><p><b>Remember:</b> only WBCSD can expel.</p>",
    hjelp=hjelp3("This is about sanctions in the coalitions of Table 4.3.",
                 "The table records for each coalition whether violations of its principles are sanctioned and how.",
                 "<p><b>Step 1: which coalition has a full «Yes» under sanctions?</b></p><p><b>Step 2: what does PRI's"
                 " sanctions column say?</b></p><p><b>Step 3: decide.</b> If every part of the statement matches the "
                 "lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf02", tema=C,
    q="<p>In Table 4.3, PRI covers a far larger share of its sector than GIIN does, but GIIN sits higher on the SF "
      "ladder.</p>",
    sann=True,
    felle="<p>PRI covers about 38% of global assets under management at SF 1.0/2.0. GIIN covers 0.05% at SF 3.0.</p>",
    kort="<p><b>True.</b> PRI is broad and moderate; GIIN is tiny and ambitious. That is the inverse relation between "
         "size and ambition.</p>",
    full="<p><b>The two coalitions.</b> PRI covers 38.0% of global AUM, is rated SF 1.0/2.0 and has assessment "
         "reports as monitoring. GIIN, the Global Impact Investing Network, covers 0.05% and is rated SF 3.0, with "
         "no monitoring or sanctions.</p>"
         "<p><b>What she said.</b> In lecture 13 the lecturer drew attention to GIIN and said: every time you see "
         "the word impact, we know that it is about Sustainable Finance 3.0. She added that a cynic cannot be sure "
         "they really do impact investing, but they are trying.</p>"
         "<p><b>Remember:</b> big and moderate, or small and ambitious.</p>",
    hjelp=hjelp3("This is about comparing two investor coalitions in Table 4.3.",
                 "Table 4.3 gives each coalition a coverage share and an SF type. Impact investing sits at the top of "
                 "the ladder.",
                 "<p><b>Step 1: which of the two is larger?</b></p>"
                 "<p><b>Step 2: which has the higher SF type?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf03", tema=C,
    q="<p>Ostrom's monitoring principle, applied to coalitions, asks whether progress towards the coalition's rules "
      "is reported and assessed.</p>",
    sann=True,
    felle="<p>That is how Schoenmaker &amp; Schramade phrase the monitoring principle. Punishing violations is a "
          "separate principle.</p>",
    kort="<p><b>True.</b> Monitoring is about reporting and assessing progress. Sanctions and rewards come under "
         "their own principle.</p>",
    full="<p><b>The six features.</b> Clearly defined boundaries, membership rules restricting the use of the common "
         "good, collective-choice arrangements, monitoring (is progress reported and assessed?), sanctions and "
         "rewards and a conflict-resolution mechanism.</p>"
         "<p><b>In Table 4.3.</b> PRI monitors through assessment reports; the Equator Principles require reporting "
         "but do not verify content; GABV uses a scorecard; WBCSD's council reviews members' reports.</p>"
         "<p><b>Why it matters.</b> Monitoring makes shirking visible, which already gives incentives even without "
         "sanctions.</p>"
         "<p><b>Remember:</b> monitoring sees; sanctions punish.</p>",
    hjelp=hjelp3("This is about what the monitoring principle checks.",
                 "Ostrom's principles separate seeing what members do from punishing what they do wrong.",
                 "<p><b>Step 1: what does monitoring do?</b></p>"
                 "<p><b>Step 2: does the statement describe that?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf04", tema=C,
    q="<p>Table 4.3 places GABV between SF 2.0 and SF 3.0, because it stresses the triple bottom line of people, "
      "planet and profit.</p>",
    sann=True,
    felle="<p>Table 4.3 gives GABV the type 2.0/3.0. Its stress on the triple bottom line keeps it from a pure SF 3.0 "
          "rating.</p>",
    kort="<p><b>True.</b> GABV is rated 2.0/3.0: it stresses social and environmental challenges but also the triple "
         "bottom line.</p>",
    full="<p><b>The rating.</b> In Table 4.3 the Global Alliance for Banking on Values covers 0.07% of global banking "
         "assets and sits at SF 2.0/3.0, with a scorecard of economic, social and environmental impact as "
         "monitoring and no sanctions.</p>"
         "<p><b>What she said.</b> In lecture 13 the lecturer called GABV «basically» sustainable finance 3.0 and "
         "linked it to the Dutch value bank from the banking lecture. For the exam, keep the table's rating: "
         "between 2.0 and 3.0.</p>"
         "<p><b>The usual mix-up.</b> Putting every values-based coalition at pure SF 3.0.</p>"
         "<p><b>Remember:</b> GABV is 2.0/3.0; GIIN is the pure 3.0 case.</p>",
    hjelp=hjelp3("This is about the SF rating of the banking coalition for values-based banks.",
                 "Table 4.3 places coalitions on the SF ladder and sometimes between two rungs.",
                 "<p><b>Step 1: recall the type given to GABV.</b></p>"
                 "<p><b>Step 2: why is it not placed on a single rung?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf05", tema=C,
    q="<p>The Equator Principles Association verifies the content of the reports its member banks submit.</p>",
    sann=False,
    felle="<p>The association checks that members report, not whether what they report is true. Compliance is the "
          "members' own responsibility.</p>",
    kort="<p><b>False.</b> Members must report and compliance with reporting is assessed, but the content is not "
         "verified.</p>",
    full="<p><b>The row in Table 4.3.</b> Equator Principles: coverage 30.0%, SF 1.0/2.0, monitoring «yes: must "
         "report; compliance with reporting assessed, content not verified», sanctions «no: members' own "
         "responsibility», no conflict resolution.</p>"
         "<p><b>Why it matters.</b> Joining a coalition does not guarantee compliance. A bank can report without "
         "anyone checking what it says. That gap is the free-rider risk.</p>"
         "<p><b>Link.</b> In lecture 11 the lecturer named the Equator Principles as the key voluntary principles in "
         "banking.</p>"
         "<p><b>Remember:</b> reporting is checked; content is not.</p>",
    hjelp=hjelp3("This is about how far monitoring goes in the Equator Principles.",
                 "Table 4.3 separates checking that members report from checking what they report.",
                 "<p><b>Step 1: what does the association check?</b></p>"
                 "<p><b>Step 2: does that include the content?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf06", tema=C,
    q="<p>Backcasting starts from today's trends and extrapolates them forward to see where the world will end "
      "up.</p>",
    sann=False,
    felle="<p>Extrapolating trends forward is forecasting. Backcasting fixes the end point first and works back.</p>",
    kort="<p><b>False.</b> Backcasting describes the vision for the end point, creates pathways with stepping stones "
         "and then sets concrete actions for now.</p>",
    full="<p><b>Backcasting.</b> Lecture 13 presents it as planning «from long-term thinking to short-term action»: "
         "describe the vision for the end point, create pathways with stepping stones, formulate concrete actions "
         "for now.</p>"
         "<p><b>What she said.</b> The lecturer compared it to backward induction in game theory: you see something "
         "in the future and work backwards to time zero.</p>"
         "<p><b>Why the statement fails.</b> It describes forecasting.</p>"
         "<p><b>Remember:</b> backcasting starts at the destination.</p>",
    hjelp=hjelp3("This is about the direction in which backcasting plans.",
                 "One method runs from today forward. The other fixes the goal first.",
                 "<p><b>Step 1: where does backcasting start?</b></p>"
                 "<p><b>Step 2: which method does the statement describe?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf07", tema=C,
    q="<p>In Schoenmaker &amp; Schramade's Table 3.1, government has the strongest tools of the five players but is "
      "the only one whose horizon is capped, at up to four years.</p>",
    sann=True,
    felle="<p>The table gives government a strong leadership role through taxation and regulation and a horizon of "
          "up to four years. Every other player has a horizon that reaches the medium or long term.</p>",
    kort="<p><b>True.</b> Taxation and regulation are the strongest tools, yet elections cap government's horizon at "
         "up to four years while climate change plays out over decades.</p>",
    full="<p><b>Table 3.1.</b> Government: up to four years, strong leadership through taxation and regulation, threats "
         "of shortfall of efforts, free riding and dealing with future generations. Civil society and corporates: "
         "medium to long term. Investors and households: short to long term.</p>"
         "<p><b>Why it matters.</b> The player with the strongest tools is the only one held to an election cycle, "
         "while climate change plays out over decades. That is why "
         "supranational agreements, coalitions and the other players are needed.</p>"
         "<p><b>Remember:</b> strongest tools, capped horizon.</p>",
    hjelp=hjelp3("This is about government's place among the five players in the lecture's table.",
                 "The table gives each player a horizon, mechanisms, forums and threats.",
                 "<p><b>Step 1: what are government's mechanisms?</b></p>"
                 "<p><b>Step 2: is its horizon capped while the others reach further?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf08", tema=C,
    q="<p>Dimson, Karakaş &amp; Li (2015) find that collaboration among activists lowers the success rate of "
      "environmental and social engagements.</p>",
    sann=False,
    felle="<p>The paper finds the opposite: collaboration among activists is instrumental in raising the success "
          "rate.</p>",
    kort="<p><b>False.</b> Collaboration raises the success rate. That is the evidence behind collective engagement as "
         "a motive for joining a coalition.</p>",
    full="<p><b>The paper.</b> Dimson, Karakaş &amp; Li (2015), «Active ownership», study CSR engagements with US "
         "public companies. Successful engagements are followed by positive abnormal returns. Success is more "
         "likely when the firm has reputational concerns and a higher capacity to change. Collaboration among "
         "activists is instrumental in raising the success rate.</p>"
         "<p><b>What she said.</b> In lecture 13 the lecturer told the class to connect collective advocacy and "
         "engagement to the active ownership and coordinated engagement papers.</p>"
         "<p><b>Why the statement fails.</b> It reverses the finding.</p>"
         "<p><b>Remember:</b> investors engage more successfully together.</p>",
    hjelp=hjelp3("This is about the effect of collaboration in the active ownership paper.",
                 "The paper studies which engagements succeed and what success brings.",
                 "<p><b>Step 1: recall the role of collaboration in the paper.</b></p>"
                 "<p><b>Step 2: compare the direction with the statement.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf09", tema=C,
    q="<p>In coordinated engagements, success rates are highest when the lead investors are international and the "
      "supporting investors are domestic.</p>",
    sann=False,
    felle="<p>The statement swaps the roles: success is highest with domestic leads and international supporters.</p>",
    kort="<p><b>False.</b> Dimson, Karakaş &amp; Li (2020) find success highest when the leads are domestic, the "
         "supporters international and the coalition influential.</p>",
    full="<p><b>The paper.</b> Dimson, Karakaş &amp; Li (2020), «Coordinated engagements», describe a two-tier "
         "strategy: lead investors backed by supporting investors. It achieves the engagement goals and then "
         "improves target performance. An investor is more likely to lead when its stake is higher and the target "
         "is domestic. Success rates are highest when the leads are domestic, the supporters international and the "
         "coalition influential.</p>"
         "<p><b>Why the statement fails.</b> It swaps domestic and international.</p>"
         "<p><b>Remember:</b> domestic leads, international support.</p>",
    hjelp=hjelp3("This is about the roles in a successful coordinated engagement.",
                 "Coordinated engagements have lead investors and supporting investors. Ask which role local "
                 "knowledge suits.",
                 "<p><b>Step 1: who is better placed to lead talks with a firm at home?</b></p>"
                 "<p><b>Step 2: compare with the statement.</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf10", tema=C,
    q="<p>Lecture 13 linked high-emission paths to physical risks and low-emission paths to transition "
      "risks, so a path with less of one risk brings more of the other.</p>",
    sann=True,
    felle="<p>High emissions bring more climate and weather events; low emissions require a faster adjustment of the "
          "economy.</p>",
    kort="<p><b>True.</b> The Bank of England chart shows the trade-off: the less of one risk, the more of the "
         "other.</p>",
    full="<p><b>The chart.</b> The Bank of England (2018) chart shows global CO2 emission paths ending anywhere from "
         "below 2 °C to below 6 °C. High-emission paths bring physical risks, from climate and weather events. "
         "Low-emission paths bring transition risks, from the adjustment towards a low-carbon economy.</p>"
         "<p><b>What she said.</b> In lecture 13 the lecturer recalled the chart from lecture 1 and the two risks: "
         "physical risks if nothing is done, transition risks once new laws and policies force firms to adapt. "
         "She tied the latter to Gates's «plan for a just transition».</p>"
         "<p><b>Remember:</b> more emissions, more physical risk; fewer emissions, more transition risk.</p>",
    hjelp=hjelp3("This is about which climate risk dominates on which emission path.",
                 "Physical risks come from the climate itself. Transition risks come from the adjustment to a "
                 "low-carbon economy.",
                 "<p><b>Step 1: which path brings more extreme weather?</b></p>"
                 "<p><b>Step 2: which path requires faster change in rules and strategy?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf11", tema=C,
    q="<p>Collective-choice arrangements, one of Ostrom's principles, mean that those affected by a coalition's rules "
      "can take part in changing them.</p>",
    sann=True,
    felle="<p>That is the principle as Schoenmaker &amp; Schramade apply it: can those affected by the rules help "
          "change them?</p>",
    kort="<p><b>True.</b> Members bound by the rules have a say in revising them, which makes the rules more "
         "legitimate and easier to follow.</p>",
    full="<p><b>The principle.</b> Among the six design features, collective-choice arrangements ask whether those "
         "affected by the rules can help change them.</p>"
         "<p><b>In Table 4.3.</b> PRI (six principles, mandatory reporting), the Equator Principles, GABV and WBCSD "
         "have formal principles; GIIN partly; FCLT Global and WEF have only a collective goal or mission.</p>"
         "<p><b>Why it matters.</b> Rules that members help shape are more likely to be followed and principles "
         "tend to tighten over time as members strengthen them.</p>"
         "<p><b>Remember:</b> collective choice means members help write the rules.</p>",
    hjelp=hjelp3("This is about one of Ostrom's design features for coalitions.",
                 "The six features cover who is in, what the rules demand, who sets the rules, how progress is "
                 "checked, how breaches are handled and how disputes are settled.",
                 "<p><b>Step 1: which feature concerns who sets the rules?</b></p>"
                 "<p><b>Step 2: does the statement describe it?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)

sant(
    "coa-tf12", tema=C,
    q="<p>In Bill Gates's list of why government policies matter, «Stay up to date» refers to consumers who lack "
      "information about green products.</p>",
    sann=False,
    felle="<p>Missing information is part of «Overcome non-market barriers». «Stay up to date» is about old "
          "government policies that themselves block decarbonisation.</p>",
    kort="<p><b>False.</b> «Stay up to date» says that sometimes government policy itself is the barrier. A lack of "
         "information is a non-market barrier.</p>",
    full="<p><b>Gates's seven reasons.</b> Mind the investment gap; level the playing field; overcome non-market "
         "barriers (lack of information, trained personnel or incentives); stay up to date (sometimes government "
         "policies themselves make it hard to decarbonise); plan for a just transition; do the hard stuff too; work "
         "on technology, policy and markets at the same time.</p>"
         "<p><b>Why the statement fails.</b> It gives «Stay up to date» the content of «Overcome non-market "
         "barriers».</p>"
         "<p><b>Remember:</b> «Stay up to date» points at old policy as the obstacle.</p>",
    hjelp=hjelp3("This is about telling apart two of Gates's reasons why government policies matter.",
                 "One reason is about barriers such as missing information or skills. Another is about outdated "
                 "rules.",
                 "<p><b>Step 1: what is the barrier in «Stay up to date»?</b></p>"
                 "<p><b>Step 2: where does missing information belong?</b></p>"
        "<p><b>Step 3: decide.</b> If every part of the statement matches the lecture, it holds. If one part is swapped, reversed or overstated, it does not.</p>"),
)
