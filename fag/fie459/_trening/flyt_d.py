# -*- coding: utf-8 -*-
"""Flyt FIE459, pakke D: nye eksamenslike spørsmål som fyller hullene i begrepsdekningen.

   Forelesning 10 (obligasjoner), 11 (bank), 12 (forsikring) og 13 (koalisjoner).
   Flyt trekker bare eksamenslike spørsmål. Denne modulen kommer i tillegg til
   kort_d.py (korte flervalg og ja/nei) og tf_d.py (sant/usant):
     <prefiks>kNN  korte flervalg (stil 2), nummerert videre etter kort_d.py
     <prefiks>jNN  ja/nei (stil 1), nummerert videre etter kort_d.py
     <prefiks>dNN  del III-stil (stil 3): kort scenario eller skille mellom nære begreper
   Begrepet hvert spørsmål tester står i _begrep_d.json.
   Kilder: manualkapitlene k10 til k13, foilteksten til forelesning 10 til 12 og f13.js.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 8."""
from trening_lib import *  # noqa: F401,F403

# ============================================================== obligasjoner
B = "obligasjoner"

# ---- korte flervalg
statisk(
    "bnd-k13", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the chain from bond price to risk in lecture 10.",
        "The price is the present value of the coupons and the face value, each discounted at one rate. The coupon is fixed.",
        "<p>Ask which input in the pricing formula changes when the bond's risk changes.</p>",
    ),
    q="<p>The price of a bond with a fixed coupon moves mainly with its:</p>",
    alternativer=[
        R("Yield to maturity"),
        F("Fixed coupon payments", "The coupon is fixed when the bond is issued, so it cannot drive later price changes."),
        F("Face value", "The face value is the fixed amount repaid at maturity."),
        F("Dividend yield", "Dividends belong to shares, not bonds."),
    ],
    kort="<p><b>Yield to maturity.</b> The coupon is fixed, so the price moves with the yield. The yield reflects risk.</p>",
    full="<p>Schoenmaker and Schramade start from the pricing formula: the price is the present value of the coupons "
         "and the face value, discounted at the yield to maturity. The chain to remember is price, yield, risk, "
         "rating. The coupon and the face value are fixed, so a change in risk shows up as a change in the yield "
         "and hence in the price. Ratings summarise that risk.</p>"
         "<p><b>Remember:</b> fixed coupon, so the price follows the yield and the yield follows risk.</p>",
)

statisk(
    "bnd-k14", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the standards for labelled bonds in lecture 10.",
        "The lecture splits them into voluntary principles from one market association and one regulation from the EU.",
        "<p>Ask which item is a law-based standard and not a market guideline.</p>",
    ),
    q="<p>Which of these labelled bond standards is a regulation rather than voluntary principles?</p>",
    alternativer=[
        R("European Green Bond Standard"),
        F("Sustainability Bond Guidelines", "This is one of ICMA's four voluntary sets."),
        F("Social Bond Principles", "This is one of ICMA's four voluntary sets."),
        F("Sustainability-Linked Bond Principles", "This is one of ICMA's four voluntary sets."),
    ],
    kort="<p><b>European Green Bond Standard.</b> The slide puts the EU standard under «Regulation». ICMA's four sets are voluntary.</p>",
    full="<p>The International Capital Market Association (ICMA) publishes four voluntary sets: the Green Bond "
         "Principles, the Social Bond Principles, the Sustainability Bond Guidelines and the Sustainability-Linked "
         "Bond Principles. On the regulation side the slide lists one item, the EU's European Green Bond Standard. "
         "The usual mix-up is to treat all labels as one family of market rules.</p>"
         "<p><b>Remember:</b> ICMA is voluntary, the EU standard is regulation.</p>",
)

statisk(
    "bnd-k15", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the four components of the Green Bond Principles (GBP).",
        "Each component answers one question: what the money is for, how projects are picked, how the money is handled and what is reported.",
        "<p>Ask which component is about where the cash sits after issuance.</p>",
    ),
    q="<p>Under the Green Bond Principles, placing net proceeds in a sub-account that is tracked and verified is part of:</p>",
    alternativer=[
        R("Management of proceeds"),
        F("Use of proceeds", "This component says what the money may fund: green projects described in the legal documentation."),
        F("Project evaluation and selection", "This component tells investors the objectives and eligibility criteria for projects."),
        F("Reporting", "This component is the mandatory report on how the proceeds were used."),
    ],
    kort="<p><b>Management of proceeds.</b> Net proceeds go to a sub-account and are tracked and verified.</p>",
    full="<p>The GBP (2017) have four components. Use of proceeds: exclusively for green projects. Project evaluation "
         "and selection: the objectives and eligibility criteria. Management of proceeds: a sub-account, tracked and "
         "verified. Reporting: mandatory, on the use of the proceeds. Use of proceeds and management of proceeds "
         "sound alike: one is what the money funds, the other is how it is kept track of.</p>"
         "<p><b>Remember:</b> use, selection, management, reporting.</p>",
)

statisk(
    "bnd-k16", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about the announcement effect in Flammer's study of corporate green bonds.",
        "The reaction is strongest where the signal carries the most new information and is hardest to fake.",
        "<p>Ask which issuers send a signal the market has not seen before or that someone else has checked.</p>",
    ),
    q="<p>Flammer (2021) finds that investors react most positively to green bond announcements by:</p>",
    alternativer=[
        R("First-time issuers and certified bonds"),
        F("Repeat issuers of green bonds", "A repeat issue carries less new information, so the reaction is weaker."),
        F("Issuers without third-party certification", "Uncertified bonds are easier to fake, so the signal is weaker."),
        F("Sovereign issuers", "Flammer studies corporate green bonds, not government bonds."),
    ],
    kort="<p><b>First-time issuers and certified bonds.</b> The signal there is newest and hardest to fake.</p>",
    full="<p>Flammer (2021) finds a positive stock price reaction when a green bond is announced, strongest for "
         "first-time issuers and for bonds certified by third parties. After issuance, environmental ratings rise, "
         "CO2 emissions fall and ownership by long-term and green investors grows. She reads this as signaling. "
         "The trap is to reverse the conditions: repeat and uncertified issues are the weaker signals.</p>"
         "<p><b>Remember:</b> first-time and certified, not repeat and uncertified.</p>",
)

statisk(
    "bnd-k17", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about the study lecture 10 uses to open the part on other asset classes.",
        "The chart sums public equity, bonds, loans, cash, private equity and real estate into one total.",
        "<p>Ask what such a sum across all asset classes is called.</p>",
    ),
    q="<p>Gadzinski, Schuller and Vacchino (2021) estimate:</p>",
    alternativer=[
        R("The global market portfolio"),
        F("The greenium on green bonds", "The greenium is the lower yield on green bonds, covered with asset prices in lecture 9."),
        F("Global green bond issuance", "The issuance figures in lecture 10 come from the World Bank."),
        F("Responsible investment by asset class", "That comparison comes from PRI data shown by Schoenmaker and Schramade."),
    ],
    kort="<p><b>The global market portfolio.</b> They add up all asset classes. Listed shares turn out to be a minority.</p>",
    full="<p>Gadzinski, Schuller and Vacchino (2021) estimate the global market portfolio: public equity, bonds and "
         "money markets, loans, cash, private equity plus real estate and land. Stock markets are only a part of the "
         "total. The point for the course is that sustainable finance that stops at listed shares misses most of "
         "the capital.</p>"
         "<p><b>Remember:</b> most capital is not listed shares.</p>",
)

statisk(
    "bnd-k18", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the ISDA overview of ESG-related derivatives in lecture 10.",
        "ISDA groups the products into sustainability-linked, credit and exchange-traded derivatives, emissions trading, renewable energy and fuels and catastrophe and weather derivatives.",
        "<p>Ask which item is a contract on energy and not a loan, a bond or an insurance policy.</p>",
    ),
    q="<p>Which of these is listed in the ISDA overview of ESG-related derivatives?</p>",
    alternativer=[
        R("Renewable energy certificates"),
        F("Green loans", "A green loan is a bank loan with tracked proceeds, covered in lecture 11."),
        F("Social bonds", "A social bond is a use-of-proceeds bond under ICMA's principles."),
        F("Microinsurance for low-income households", "Microinsurance is an insurance product, covered in lecture 12."),
    ],
    kort="<p><b>Renewable energy certificates.</b> They sit under renewable energy and renewable fuels in the ISDA list.</p>",
    full="<p>The ISDA overview sorts ESG-related derivatives into sustainability-linked derivatives, ESG-related credit "
         "derivatives, ESG-related exchange-traded derivatives, emissions trading, renewable energy and renewable "
         "fuels (power purchase agreements, renewable energy certificates, wind index futures and more) plus "
         "catastrophe and weather derivatives. The wrong options are products from other lectures.</p>"
         "<p><b>Remember:</b> derivatives are contracts on prices, rates and events, not loans or bonds.</p>",
)

statisk(
    "bnd-k19", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about S&amp;P's framework for corporate credit ratings.",
        "S&amp;P starts from country, industry and competitive risk combined with cash flow and leverage, then applies a list of modifiers.",
        "<p>Ask which ESG letter has a named box among the modifiers.</p>",
    ),
    q="<p>In S&amp;P's corporate rating framework, which ESG area appears as a named factor?</p>",
    alternativer=[
        R("Management and governance"),
        F("Environmental performance", "Environmental issues have no box of their own in the framework."),
        F("Social performance", "Social issues have no box of their own, even though Attig et al. find they matter."),
        F("Climate transition plans", "The framework has no climate box."),
    ],
    kort="<p><b>Management and governance.</b> It is a named modifier. E and S have no box of their own.</p>",
    full="<p>S&amp;P builds a rating from country risk, industry risk and competitive position, combined with cash flow "
         "and leverage. It then adjusts for diversification, capital structure, financial policy, liquidity, "
         "management and governance and comparable ratings. E and S do not appear by name, yet S&amp;P says the "
         "question is not if ESG factors affect ratings, but how.</p>"
         "<p><b>Remember:</b> in the S&amp;P framework, only G has its own box.</p>",
)

statisk(
    "bnd-k20", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about who sets the voluntary principles for labelled bonds.",
        "The same body publishes the green, social, sustainability and sustainability-linked sets.",
        "<p>Ask which organisation represents the capital market in the lecture.</p>",
    ),
    q="<p>The Sustainability-Linked Bond Principles are published by:</p>",
    alternativer=[
        R("ICMA"),
        F("The European Union", "The EU's contribution on the slide is the European Green Bond Standard, which is regulation."),
        F("UNEP FI", "UNEP FI is behind the Principles for Responsible Banking and for Sustainable Insurance."),
        F("The European Banking Authority", "The EBA sets the Pillar 3 disclosure rules for banks."),
    ],
    kort="<p><b>ICMA.</b> The International Capital Market Association publishes all four voluntary sets.</p>",
    full="<p>ICMA publishes the Green Bond Principles, the Social Bond Principles, the Sustainability Bond Guidelines "
         "and the Sustainability-Linked Bond Principles. They are voluntary. UNEP FI and the EBA appear in the "
         "banking and insurance lectures. The EU appears with its regulation.</p>"
         "<p><b>Remember:</b> ICMA: four voluntary sets of bond principles.</p>",
)

statisk(
    "bnd-k21", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about why lecture 10 shows an estimate of the global market portfolio.",
        "The estimate shows how large listed shares are compared with bonds, loans, private equity and real estate.",
        "<p>Ask what the size of listed shares in that total implies for where sustainable finance should look.</p>",
    ),
    q="<p>The size of the global market portfolio suggests that sustainable finance should:</p>",
    alternativer=[
        R("Look beyond listed shares"),
        F("Concentrate on listed shares", "Listed shares are only part of the total, so this would miss most capital."),
        F("Leave real estate to governments", "Real estate is one of the large asset classes the lecture goes on to cover."),
        F("Replace bonds with green bonds", "The lecture makes no such claim from the market portfolio."),
    ],
    kort="<p><b>Look beyond listed shares.</b> Most of the world's capital sits in bonds, loans, private equity and real estate.</p>",
    full="<p>Gadzinski, Schuller and Vacchino (2021) estimate the global market portfolio. Stock markets are a minority "
         "of the total, while real estate, private equity and loans are each large. Sustainable finance that stops "
         "at listed shares misses most of the capital. That is why lecture 10 covers bonds, real estate, "
         "infrastructure, commodities and derivatives.</p>"
         "<p><b>Remember:</b> most capital is not listed shares.</p>",
)

# ---- ja/nei
janei(
    "bnd-j05", tema=B,
    q="<p>Do Attig et al. (2013) find that credit rating agencies give lower ratings to firms with good social performance?</p>",
    ja=False,
    felle="<p>The study points the other way: good social performance goes with relatively high ratings.</p>",
    kort="<p><b>No.</b> Rating agencies tend to award relatively high ratings to firms with good social performance.</p>",
    full="<p>Attig, El Ghoul, Guedhami and Suh (2013) show that ESG reaches credit ratings even though S&amp;P's "
         "framework has no E or S box. Firms with good social performance get relatively high ratings. The CSR "
         "components tied to primary stakeholders matter most. The question flips the direction.</p>"
         "<p><b>Remember:</b> Attig et al. (2013): good social performance, higher ratings.</p>",
    hjelp=hjelp3("This is about a named study on CSR and credit ratings.",
                 "The study links one dimension of corporate social responsibility to the level of ratings.",
                 "<p>Check the direction of the link in the question.</p>"),
)

janei(
    "bnd-j06", tema=B,
    q="<p>In the PRI's phases for direct real estate investors, does the ownership phase come before the investment decision?</p>",
    ja=False,
    felle="<p>An investor must decide to buy before it can own and manage the asset.</p>",
    kort="<p><b>No.</b> The order is deal sourcing, investment decision, ownership and sale.</p>",
    full="<p>The PRI follows a direct real estate investor through four phases. Deal sourcing: find material ESG issues "
         "in screening and due diligence. Investment decision: take them to the investment committee and the "
         "valuation. Ownership: manage the asset, the property managers and the tenants. Sale: add value when the "
         "asset is sold.</p>"
         "<p><b>Remember:</b> source, decide, own, sell.</p>",
    hjelp=hjelp3("This is about the order of the PRI's phases for real estate.",
                 "The phases follow the life of one property investment from search to exit.",
                 "<p>Put the two named phases in the order an investor meets them.</p>"),
)

janei(
    "bnd-j07", tema=B,
    q="<p>In ING's sustainability improvement derivative, does SBM Offshore pay a penalty if it misses its ESG target?</p>",
    ja=True,
    felle="<p>The derivative works both ways: meeting the target lowers the fixed rate and missing it costs SBM extra.</p>",
    kort="<p><b>Yes.</b> If SBM misses the target it pays a 5 to 10 basis point penalty. If it meets it, the fixed rate falls.</p>",
    full="<p>In 2019 ING hedged the interest rate risk on SBM Offshore's floating rate credit facility. SBM pays a fixed "
         "rate and receives a floating rate. Each year ING sets a target ESG score, measured by Sustainalytics. "
         "Meeting it lowers the fixed rate. Missing it means a penalty. Compare HSBC's swap with Siemens Gamesa, "
         "where the rate never changes and donations do the work.</p>"
         "<p><b>Remember:</b> ING and SBM: the rate moves with the ESG score, both ways.</p>",
    hjelp=hjelp3("This is about the first sustainability improvement derivative.",
                 "The structure ties the fixed rate in an interest rate hedge to a yearly ESG target.",
                 "<p>Ask whether the link works only as a reward or also as a cost.</p>"),
)

janei(
    "bnd-j08", tema=B,
    q="<p>Does Gadzinski, Schuller and Vacchino's (2021) global market portfolio include loans and real estate as well as public equity?</p>",
    ja=True,
    felle="<p>The estimate covers far more than shares: bonds and money markets, loans, cash, private equity and real estate.</p>",
    kort="<p><b>Yes.</b> The portfolio adds bonds, loans, cash, private equity and real estate and land to public equity.</p>",
    full="<p>The study estimates the global market portfolio across public equity, fixed income (bonds and money "
         "markets), loans, cash, private equity plus real estate and land. Listed shares are only part of it, which "
         "is why lecture 10 moves on to bonds, real estate, infrastructure, commodities and derivatives.</p>"
         "<p><b>Remember:</b> the market portfolio is much more than listed shares.</p>",
    hjelp=hjelp3("This is about what the global market portfolio contains.",
                 "The chart in lecture 10 lists six asset classes.",
                 "<p>Recall whether the chart stops at listed shares and bonds.</p>"),
)

janei(
    "bnd-j09", tema=B,
    q="<p>Does blended finance mean private investors backing government infrastructure projects so that governments face less risk?</p>",
    ja=False,
    felle="<p>The roles are the other way round: governments back the projects so that firms face less risk.</p>",
    kort="<p><b>No.</b> Governments back sustainable infrastructure projects, so private firms can invest with less risk.</p>",
    full="<p>The lecturer linked sustainable infrastructure to public goods: the output is shared by everyone, but the "
         "cost is borne by the investing firm, so firms underinvest. Blended finance addresses this. Governments back "
         "the projects, so firms that invest, for example in developing countries, know they can still get some "
         "return if things go wrong.</p>"
         "<p><b>Remember:</b> blended finance: public backing, private investment.</p>",
    hjelp=hjelp3("This is about blended finance for sustainable infrastructure.",
                 "Blended finance answers an underinvestment problem by sharing risk between the public and the private sector.",
                 "<p>Ask who carries the risk and who invests.</p>"),
)

# ---- del III-stil
statisk(
    "bnd-d01", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about two bond labels that tie different things to sustainability.",
        "Use-of-proceeds bonds earmark the money. A linked bond leaves the money free and ties its financial terms to targets.",
        "<p>For each label, ask what is tied: the money or the terms.</p>",
    ),
    q="<p>Which statement correctly distinguishes a green bond from a sustainability-linked bond?</p>",
    alternativer=[
        R("A green bond earmarks proceeds; an SLB links its coupon to targets"),
        F("A green bond links its coupon to targets; an SLB earmarks proceeds", "This swaps the two labels."),
        F("An SLB funds a combination of green and social projects", "That describes a sustainability bond, a use-of-proceeds bond."),
        F("A green bond is EU regulation; an SLB is a voluntary principle", "Both have voluntary ICMA principles. The EU standard is a separate item."),
    ],
    kort="<p><b>A green bond earmarks proceeds; an SLB links its coupon to targets.</b> The SLB is a general corporate purpose bond.</p>",
    full="<p>Green, social and sustainability bonds are use-of-proceeds bonds: the money goes to eligible projects. A "
         "sustainability-linked bond works differently. The money is not earmarked. Its financial terms, "
         "typically the coupon, are linked to sustainability performance targets. Lecture 11 draws the same line "
         "for loans: green loans against sustainability-linked loans.</p>"
         "<p><b>Remember:</b> green ties the money, linked ties the price.</p>",
)

statisk(
    "bnd-d02", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the five reasons lecture 10 gives for why bonds matter for sustainability.",
        "The reasons are maturity and refinancing, market size, shorting bad bonds, engagement and signaling.",
        "<p>Ask which strategy gains when the bond price falls.</p>",
    ),
    q="<p>An asset manager expects a coal miner's bonds to fall in value as climate risk is priced in. It wants to profit if that happens. Which strategy fits?</p>",
    alternativer=[
        R("Short the miner's bonds"),
        F("Buy the miner's green bonds", "Buying the bonds gains if their price rises, not if it falls."),
        F("Engage with the miner", "Engagement may change the firm, but it earns nothing from a fall in the bond price."),
        F("Hold the bonds to maturity", "A holder loses, or at best is paid face value, when the bond price falls."),
    ],
    kort="<p><b>Short the miner's bonds.</b> Shorting «bad» bonds gains when their price falls. Investors can short the bonds of firms they see as bad, which raises those firms' cost of debt.</p>",
    full="<p>Lecture 10 lists five reasons: maturity (issuers must refinance), market size (larger than equities), "
         "shorting «bad» bonds, engagement and signaling. The FT case was Adani: after a short-seller attack, the "
         "group trimmed capital expenditure and bought back bonds. In this scenario the manager trades against the "
         "issuer without talking to it, so engagement does not fit.</p>"
         "<p><b>Remember:</b> maturity, size, short, engage, signal.</p>",
)

statisk(
    "bnd-d03", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the PRI's four phases for a direct real estate investor.",
        "Each phase has its own ESG task, from finding issues in screening to adding value at exit.",
        "<p>Ask whether the investor has bought anything yet.</p>",
    ),
    q="<p>A property investor screens a planned office development for material ESG issues during due diligence, "
      "before anything is decided or bought. In the PRI's real estate phases, this is:</p>",
    alternativer=[
        R("Deal sourcing"),
        F("Investment decision", "In this phase the material issues go to the investment committee and the valuation."),
        F("Ownership", "Ownership is about managing the asset after the purchase."),
        F("Sale", "Sale is about adding value when the asset is sold."),
    ],
    kort="<p><b>Deal sourcing.</b> Material ESG issues are identified in screening, due diligence and the planning of new developments.</p>",
    full="<p>The PRI phases are deal sourcing (identify material ESG issues in screening, due diligence and planning), "
         "investment decision (communicate them to the investment committee and assess the valuation impact), "
         "ownership (manage the asset, property managers and tenants) and sale (add value at exit). Screening before "
         "any decision is the first phase.</p>"
         "<p><b>Remember:</b> ESG enters real estate before the deal is made.</p>",
)

statisk(
    "bnd-d04", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the two ESG-linked swaps shown in lecture 10.",
        "In one deal the swap rate itself moves with an ESG score. In the other, the rate is fixed and a different payment does the work.",
        "<p>For each deal, ask what happens to the fixed rate when the ESG score changes.</p>",
    ),
    q="<p>Which statement correctly distinguishes ING's derivative for SBM Offshore from HSBC's swap with Siemens Gamesa?</p>",
    alternativer=[
        R("ING's fixed rate moves with the ESG target; HSBC's never changes"),
        F("HSBC's fixed rate falls when Siemens Gamesa's ESG rating improves", "In HSBC's swap the fixed rate never changes."),
        F("SBM donates to non-profit projects if it misses its target", "Donations belong to the HSBC deal. SBM pays a rate penalty."),
        F("Both are green bonds whose proceeds fund wind and solar projects", "Both are interest rate swaps, not bonds."),
    ],
    kort="<p><b>ING's fixed rate moves with the ESG target; HSBC's never changes.</b> In the HSBC deal, donations follow the ESG rating.</p>",
    full="<p>ING's sustainability improvement derivative (2019) cuts SBM's fixed rate by 5 to 10 basis points if SBM "
         "meets its ESG target and adds a penalty if not. HSBC's 2020 swap with Siemens Gamesa keeps the fixed rate "
         "unchanged: if the ESG rating improves, HSBC donates to non-profit projects; if it declines, Siemens Gamesa "
         "donates. Not every ESG-linked structure moves the price.</p>"
         "<p><b>Remember:</b> ING moves the rate, HSBC moves donations.</p>",
)

statisk(
    "bnd-d05", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the payoff diagram for debt and equity at the start of lecture 10.",
        "Debt holders get at most the promised amount D. Equity holders keep everything above D.",
        "<p>Locate the asset value relative to D, then ask whose payoff changes when it rises.</p>",
    ),
    q="<p>A firm's assets are worth far more than its debt. A new ESG programme raises the asset value further. Using the payoffs of debt and equity, who gains from the increase?</p>",
    alternativer=[
        R("Equity holders"),
        F("Debt holders", "Debt holders already receive the full amount D, so a further rise adds nothing for them."),
        F("Debt and equity holders equally", "The payoff to debt is capped at D, so the gain is not shared."),
        F("Credit rating agencies", "Rating agencies assess risk; they hold no claim on the firm's assets."),
    ],
    kort="<p><b>Equity holders.</b> Above D the debt payoff is flat, so the whole increase goes to equity.</p>",
    full="<p>Bonds and loans give the same capped claim. Above D, debt holders get D and equity holders keep the rest. "
         "Below D, debt holders take what is left. An ESG strength far above D therefore helps equity, while an ESG "
         "problem that pushes value below D hurts debt. That is why ESG enters bonds as downside risk: default "
         "risk, loss given default and the rating.</p>"
         "<p><b>Remember:</b> equity shares the upside, debt cares about the downside.</p>",
)

statisk(
    "bnd-d06", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about Schoenmaker and Schramade's table of ESG issues for bonds.",
        "The table has a shared column, a mostly sovereign column and a mostly corporate column. Governance means different things for a state and a firm.",
        "<p>For each item, ask whether a country or a company has it.</p>",
    ),
    q="<p>Which statement correctly distinguishes sovereign from corporate bonds in Schoenmaker and Schramade's table of ESG issues?</p>",
    alternativer=[
        R("Rule of law is mostly sovereign; board expertise is mostly corporate"),
        F("Board expertise is mostly sovereign; rule of law is mostly corporate", "This swaps the two columns."),
        F("Climate change is mostly sovereign; biodiversity is mostly corporate", "Both sit in the shared column for corporate and sovereign bonds."),
        F("Corruption and audit are both mostly sovereign", "Audit belongs to firms and sits in the mostly corporate column."),
    ],
    kort="<p><b>Rule of law is mostly sovereign; board expertise is mostly corporate.</b> States have institutions, firms have boards.</p>",
    full="<p>Mostly sovereign governance issues: institutional strength, corruption, regime stability, civil liberties, "
         "rule of law and regulatory quality. Mostly corporate: shareholder rights, incentives, audit, board "
         "expertise and independent directors. Climate change, biodiversity, energy and human rights are shared. "
         "The trap is a statement that puts a firm's governance under the state or the other way round.</p>"
         "<p><b>Remember:</b> states have institutions, firms have boards and shareholders.</p>",
)

# ============================================================== bank
K = "bank"

# ---- korte flervalg
statisk(
    "bnk-k12", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the funding side of a typical bank's balance sheet.",
        "Lecture 11 says banks provide long-term loans funded by short-term money from customers, with a thin layer of equity.",
        "<p>Ask which liability a bank collects from its customers.</p>",
    ),
    q="<p>On a typical bank's balance sheet, loans are funded mainly by:</p>",
    alternativer=[
        R("Deposits"),
        F("Equity", "Equity is a thin layer on a bank's balance sheet."),
        F("Technical provisions", "Technical provisions are an insurer's liability for expected claims."),
        F("Premium income", "Premiums are an insurer's income, not a bank's funding."),
    ],
    kort="<p><b>Deposits.</b> Banks provide long-term loans funded by short-term deposits.</p>",
    full="<p>A typical bank holds mostly loans and trading assets, funded by deposits, trading liabilities and debt, "
         "with little equity. Profit comes mainly from the spread between the lending rate and the deposit rate. "
         "Technical provisions and premiums belong to the insurer's balance sheet in lecture 12.</p>"
         "<p><b>Remember:</b> long-term loans, short-term deposits.</p>",
)

statisk(
    "bnk-k13", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the types of risk a bank faces in lecture 11.",
        "The list runs macroeconomic and market risk, credit risk, liquidity risk, operational, reputational and political risk.",
        "<p>Ask which risk is about money leaving the bank on short notice.</p>",
    ),
    q="<p>The risk that depositors withdraw their money is a bank's:</p>",
    alternativer=[
        R("Liquidity risk"),
        F("Credit risk", "Credit risk is the risk that a borrower, the counterparty, defaults."),
        F("Operational risk", "Operational risk comes from the bank's own processes and systems."),
        F("Political risk", "Political risk comes from government action."),
    ],
    kort="<p><b>Liquidity risk.</b> The slide defines it as depositors' withdrawals.</p>",
    full="<p>Because long-term loans are funded by short-term deposits, a rush of withdrawals can leave a bank short of "
         "cash. That is liquidity risk. Credit risk is counterparty default risk and, in the lecture's words, "
         "indirectly all risks a counterparty faces. The two are easy to mix up because both can end in losses.</p>"
         "<p><b>Remember:</b> liquidity risk is about depositors, credit risk is about borrowers.</p>",
)

statisk(
    "bnk-k14", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the SASB materiality map for commercial banks.",
        "The bank list covers social capital, business model and innovation and leadership and governance. Insurers have a different list.",
        "<p>Ask which item is about customers getting access to bank services.</p>",
    ),
    q="<p>Which of these is a SASB material issue for commercial banks?</p>",
    alternativer=[
        R("Access and affordability"),
        F("Physical impacts of climate change", "This is on SASB's list for insurers, not for commercial banks."),
        F("Selling practices and product labelling", "This is on SASB's list for insurers."),
        F("Greenhouse gas emissions", "No environmental issue appears on the commercial bank list."),
    ],
    kort="<p><b>Access and affordability.</b> The bank list is data security, access and affordability, product design, business ethics and systemic risk management.</p>",
    full="<p>The SASB map for commercial banks lists data security and access and affordability (social capital), "
         "product design and lifecycle management (business model and innovation) and business ethics and systemic "
         "risk management (leadership and governance). Not one environmental issue appears. The bank's big ESG "
         "issues sit in its credits and investments, which the lecture calls its indirect material issues.</p>"
         "<p><b>Remember:</b> a bank's own SASB list has no E issue.</p>",
)

statisk(
    "bnk-k15", tema=K, type="fakta",
    hjelp=hjelp3(
        "This is about Weber's study of credit risk management, quoted on a lecture 11 slide.",
        "Weber adds sustainability criteria to credit risk management and tests whether they predict a debtor's financial performance.",
        "<p>Ask what a bank's credit rating process is trying to measure.</p>",
    ),
    q="<p>Weber (2010) concludes that the sustainability a firm demonstrates influences its:</p>",
    alternativer=[
        R("Creditworthiness"),
        F("Share price", "Weber studies credit ratings in banks, not stock prices."),
        F("Green bond issuance", "Green bonds are Flammer (2021), lecture 10."),
        F("Dividend policy", "Weber says nothing about payouts to shareholders."),
    ],
    kort="<p><b>Creditworthiness.</b> Sustainability is part of a firm's financial performance and so of its credit quality.</p>",
    full="<p>Weber (2010) finds that sustainability criteria can predict a debtor's financial performance and improve "
         "the predictive validity of the credit rating process. The sustainability a firm demonstrates influences "
         "its creditworthiness. This is the evidence behind risk-based banking, where ESG enters the risk premium.</p>"
         "<p><b>Remember:</b> Weber (2010): sustainability helps predict creditworthiness.</p>",
)

statisk(
    "bnk-k16", tema=K, type="fakta",
    hjelp=hjelp3(
        "This is about the GABV data comparing values-based banks with global systemically important banks.",
        "The table compares balance sheet shares in 2015 and returns and their volatility over 2006 to 2015.",
        "<p>Ask what values-based banks do more of with their balance sheet.</p>",
    ),
    q="<p>In the GABV data, values-based banks had a clearly higher figure than global banks for:</p>",
    alternativer=[
        R("Loans as a share of assets"),
        F("Return on equity", "ROE was similar, slightly lower for values-based banks."),
        F("Volatility of return on equity", "ROE varied much less for values-based banks."),
        F("Leverage", "Values-based banks had more equity per unit of assets, so lower leverage."),
    ],
    kort="<p><b>Loans as a share of assets.</b> About 77% against 42%: values-based banks lend more to the real economy.</p>",
    full="<p>The GABV (2016) data, cited in Schoenmaker and Schramade, show that values-based banks put far more of "
         "their balance sheet into loans and fund it more with deposits. Their ROE is similar, their leverage is "
         "lower and their ROE is much less volatile. The lesson is that value-based banking does not have to cost "
         "return. It also makes banks more stable.</p>"
         "<p><b>Remember:</b> GABV: more lending, similar ROE, lower volatility.</p>",
)

statisk(
    "bnk-k17", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about Schoenmaker and Schramade's four-step sustainability credit score.",
        "The steps move from the broad setting of the firm to a single weighted credit assessment.",
        "<p>Ask which step needs no information about the specific firm yet.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's sustainability credit score, which step comes first?</p>",
    alternativer=[
        R("Analyse the company's industry"),
        F("Determine the material ESG issues", "This is the third step, after the industry and the paths."),
        F("Sketch paths for the average company", "This is the second step, after the industry analysis."),
        F("Weight the issues into an overall assessment", "This is the last step."),
    ],
    kort="<p><b>Analyse the company's industry.</b> Then paths for the average company, material issues and finally the weighting.</p>",
    full="<p>The four steps are (1) analyse the company's industry, (2) sketch paths for the average company: business "
         "as usual, sustainable business and future sustainable business, (3) determine the material ESG issues with "
         "the firm's vulnerabilities and opportunities and (4) weight them into an overall credit assessment.</p>"
         "<p><b>Remember:</b> industry, paths, issues, weights.</p>",
)

statisk(
    "bnk-k18", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the ten Equator Principles.",
        "They follow a financed project from review and categorisation to independent monitoring and public reporting.",
        "<p>Ask which item gives people affected by a project a way to complain.</p>",
    ),
    q="<p>Which of these is one of the Equator Principles?</p>",
    alternativer=[
        R("Grievance mechanism"),
        F("Impact and target setting", "This is one of the UN Principles for Responsible Banking."),
        F("Management of proceeds", "This is a component of the Green Bond Principles."),
        F("Collective-choice arrangements", "This is one of Ostrom's design principles, applied to coalitions in lecture 13."),
    ],
    kort="<p><b>Grievance mechanism.</b> It is one of the ten Equator Principles for managing environmental and social risk in projects.</p>",
    full="<p>The Equator Principles are a financial industry benchmark for environmental and social risk in projects. "
         "The ten principles: review and categorisation, environmental and social assessment, applicable standards, "
         "management system and action plan, stakeholder engagement, grievance mechanism, independent review, "
         "covenants, independent monitoring and reporting and transparency. The wrong options are from other "
         "frameworks in the course.</p>"
         "<p><b>Remember:</b> Equator Principles: projects, from review to reporting.</p>",
)

statisk(
    "bnk-k19", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the six UN Principles for Responsible Banking (UNEP FI, 2019).",
        "The first principle asks banks to line up their strategy with the SDGs and the Paris Agreement.",
        "<p>Ask which item is a bank-wide principle and not a step in financing one project.</p>",
    ),
    q="<p>Which of these is one of the UN Principles for Responsible Banking?</p>",
    alternativer=[
        R("Alignment"),
        F("Independent review", "This is one of the Equator Principles for projects."),
        F("Covenants", "This is one of the Equator Principles for projects."),
        F("Use of proceeds", "This is a component of the Green Bond Principles."),
    ],
    kort="<p><b>Alignment.</b> The six PRB principles are alignment, impact and target setting, clients and customers, stakeholders, governance and culture and transparency.</p>",
    full="<p>The UN Principles for Responsible Banking are six: alignment with the SDGs and the Paris Agreement, impact "
         "and target setting, clients and customers, stakeholders, governance and culture and transparency and "
         "accountability. They cover the whole bank. The Equator Principles cover projects, which is why independent "
         "review and covenants belong there.</p>"
         "<p><b>Remember:</b> PRB: the whole bank; Equator: the project.</p>",
)

statisk(
    "bnk-k20", tema=K, type="fakta",
    hjelp=hjelp3(
        "This is about Østergaard, Schindele and Vale's study of Norwegian savings banks.",
        "Savings banks are governed by their stakeholders. The study looks at which ones survived after deregulation.",
        "<p>Ask what kind of community trait fits stakeholder-governed banks.</p>",
    ),
    q="<p>Østergaard, Schindele and Vale find that Norwegian savings banks were more likely to survive deregulation in communities with high:</p>",
    alternativer=[
        R("Social capital"),
        F("Bank competition", "The finding is about a community trait, not about the number of rival banks."),
        F("Household debt", "The study does not link survival to household debt."),
        F("Stock market participation", "The study does not link survival to share ownership."),
    ],
    kort="<p><b>Social capital.</b> Stakeholder-governed savings banks did better there, while commercial banks showed no such effect.</p>",
    full="<p>Lecture 11 shows the social side of banking with two studies. Cramer finds that more bank branches in India "
         "went with better household outcomes. Østergaard, Schindele and Vale find that Norwegian savings banks, "
         "governed by their stakeholders, were more likely to survive after deregulation in communities with high "
         "social capital. Commercial banks showed no such effect.</p>"
         "<p><b>Remember:</b> savings banks and social capital go together.</p>",
)

statisk(
    "bnk-k21", tema=K, type="begrep",
    hjelp=hjelp3(
        "This is about the second step of Schoenmaker and Schramade's sustainability credit score.",
        "After the industry analysis, the bank sketches how an average company in that industry could develop.",
        "<p>Ask which set of items describes possible futures for a company.</p>",
    ),
    q="<p>In the sustainability credit score, the paths sketched for the average company are:</p>",
    alternativer=[
        R("Business as usual, sustainable and future sustainable business"),
        F("Exclusion, ESG integration and impact lending", "These are the rungs of the typology for bank loans."),
        F("Green, transition and sustainability-linked loans", "These are DNB's three loan types."),
        F("Physical, transition and liability risk", "These are kinds of climate risk, not paths for a company."),
    ],
    kort="<p><b>Business as usual, sustainable and future sustainable business.</b> They come after the industry analysis and before the material issues.</p>",
    full="<p>The four steps of the sustainability credit score are: analyse the company's industry, sketch paths for the "
         "average company (business as usual, sustainable business and future sustainable business), determine the "
         "material ESG issues with the firm's vulnerabilities and opportunities. Last, weight them into an overall "
         "credit assessment.</p>"
         "<p><b>Remember:</b> industry, paths, issues, weights.</p>",
)

# ---- ja/nei
janei(
    "bnk-j05", tema=K,
    q="<p>Can ESG factors reach a credit decision by changing the value of a loan's collateral, such as real estate?</p>",
    ja=True,
    felle="<p>ESG works through two channels in the lecture: the borrower's creditworthiness and the collateral value.</p>",
    kort="<p><b>Yes.</b> ESG changes creditworthiness and the collateral value. Both move the credit risk the bank prices.</p>",
    full="<p>Schoenmaker and Schramade show two routes from ESG to a credit decision. ESG factors change the borrower's "
         "creditworthiness, which moves the credit risk indicators. They also change the collateral value, for "
         "example of a building with poor energy performance. Pillar 3 asks banks to disclose real estate exposures "
         "by the collateral's energy performance for the same reason.</p>"
         "<p><b>Remember:</b> ESG reaches credit through the borrower and through the collateral.</p>",
    hjelp=hjelp3("This is about how ESG enters a bank's credit risk assessment.",
                 "The lecture's diagram has more than one channel from ESG factors to credit risk.",
                 "<p>Ask whether the value of what secures a loan can depend on ESG.</p>"),
)

janei(
    "bnk-j06", tema=K,
    q="<p>In the GABV data, did values-based banks earn a much higher return on equity than global banks?</p>",
    ja=False,
    felle="<p>The ROE was similar. The difference was in volatility, which was much lower for values-based banks.</p>",
    kort="<p><b>No.</b> ROE was similar (8.3% against 8.7%). Values-based banks were more stable, not more profitable.</p>",
    full="<p>The GABV (2016) table compares values-based banks with global systemically important banks over 2006 to "
         "2015. ROE was about the same, ROA was slightly higher and the standard deviation of ROE was much lower for "
         "values-based banks. The point is stability without a cost in return, not higher returns.</p>"
         "<p><b>Remember:</b> GABV: similar ROE, lower volatility.</p>",
    hjelp=hjelp3("This is about the return comparison in the GABV data.",
                 "The table reports both the level of ROE and its standard deviation.",
                 "<p>Recall which of the two differed clearly.</p>"),
)

janei(
    "bnk-j07", tema=K,
    q="<p>Does the SASB materiality map for commercial banks list an environmental issue?</p>",
    ja=False,
    felle="<p>The bank list has social capital, business model and governance issues, but no environmental one.</p>",
    kort="<p><b>No.</b> Not one environmental issue appears. A bank's environmental issues sit in its credits and investments.</p>",
    full="<p>The SASB list for commercial banks is data security, access and affordability, product design and "
         "lifecycle management, business ethics and systemic risk management. The environmental issues are in the "
         "clients the bank lends to, so the lecture calls credits and investments the bank's indirect material "
         "issues. Insurers differ: their SASB list includes physical impacts of climate change.</p>"
         "<p><b>Remember:</b> a bank's E issues are indirect.</p>",
    hjelp=hjelp3("This is about the SASB material issues for commercial banks.",
                 "SASB groups issues into dimensions such as social capital and leadership and governance.",
                 "<p>Recall the five issues on the bank list and check each for an environmental one.</p>"),
)

janei(
    "bnk-j08", tema=K,
    q="<p>Do signatories of the UN Principles for Responsible Banking follow the steps impact analysis, target setting and reporting?</p>",
    ja=True,
    felle="<p>These three steps are how signatories put the principles into practice.</p>",
    kort="<p><b>Yes.</b> Signatories analyse their impact, set targets and report on progress.</p>",
    full="<p>The UN Principles for Responsible Banking (UNEP FI, 2019) are six principles, from alignment with the SDGs "
         "and the Paris Agreement to transparency and accountability. Signatories implement them in three steps: "
         "impact analysis, target setting and reporting. Do not mix them up with the ten Equator Principles, which "
         "follow a single project.</p>"
         "<p><b>Remember:</b> PRB: analyse impact, set targets, report.</p>",
    hjelp=hjelp3("This is about how banks implement the UN Principles for Responsible Banking.",
                 "The lecture lists the steps signatories go through after signing.",
                 "<p>Recall whether the steps start with impact.</p>"),
)

# ---- del III-stil
statisk(
    "bnk-d01", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the types of risk a bank faces and how a client's problems reach the bank.",
        "The lecture describes one bank risk as indirectly all risks a counterparty faces.",
        "<p>Ask whose cash flow is hit first and how that reaches the bank.</p>",
    ),
    q="<p>A bank has lent heavily to a shipping firm. New emissions rules threaten the firm's cash flow and its "
      "ability to repay. For the bank, this is mainly:</p>",
    alternativer=[
        R("Credit risk"),
        F("Liquidity risk", "Liquidity risk is about depositors withdrawing money from the bank."),
        F("Operational risk", "Operational risk comes from the bank's own processes, not from a client's business."),
        F("Interest rate risk", "The problem here is the borrower's ability to repay, not a change in rates."),
    ],
    kort="<p><b>Credit risk.</b> It is counterparty default risk. The lecture calls it indirectly all risks a counterparty faces.</p>",
    full="<p>A bank's ESG exposure sits mostly in its clients. When a borrower's business is hit by regulation, climate "
         "or a scandal, the bank feels it through credit risk: the risk that the counterparty cannot repay. That is "
         "why the lecture says credit risk is indirectly all risks a counterparty faces. It is also why credits and "
         "investments are the bank's indirect material issues.</p>"
         "<p><b>Remember:</b> the client's ESG risk is the bank's credit risk.</p>",
)

statisk(
    "bnk-d02", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about Schoenmaker and Schramade's typology for bank loans.",
        "Schoenmaker and Schramade place each approach to bank loans on the SF ladder and call it either risk-based or value-based.",
        "<p>Ask whether the bank starts from risk or from the value it wants to create.</p>",
    ),
    q="<p>A bank gives small loans to rural entrepreneurs to lift them out of poverty and accepts a return just high "
      "enough to stay viable. In Schoenmaker and Schramade's typology, this is:</p>",
    alternativer=[
        R("SF 3.0, value-based banking"),
        F("SF 2.0, risk-based banking", "SF 2.0 is ESG integration, where ESG enters the risk premium."),
        F("SF 1.0, risk-based banking", "SF 1.0 is exclusion of certain borrowers."),
        F("SF 2.0, value-based banking", "SF 2.0 is ESG integration, which is risk-based."),
    ],
    kort="<p><b>SF 3.0, value-based banking.</b> Microfinance and impact lending create value and need only enough return to stay viable.</p>",
    full="<p>Schoenmaker and Schramade apply the SF ladder to bank loans. Exclusion (SF 1.0) and ESG integration (SF 2.0) "
         "are risk-based: sustainability enters credit risk management and the risk premium. Impact lending and "
         "microfinance (SF 3.0) are value-based: the bank lends to create social and environmental value and needs "
         "only enough financial return to stay viable.</p>"
         "<p><b>Remember:</b> SF 1.0 and 2.0 are risk-based, SF 3.0 is value-based.</p>",
)

statisk(
    "bnk-d03", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the main framework of lecture 11.",
        "One approach treats sustainability as a credit risk factor. The other treats it as the purpose of lending.",
        "<p>For each approach, ask where sustainability shows up in the bank's decision.</p>",
    ),
    q="<p>Which statement correctly distinguishes risk-based from value-based banking?</p>",
    alternativer=[
        R("Risk-based prices ESG into the risk premium; value-based lends to create value"),
        F("Risk-based lends to create value; value-based prices ESG into the risk premium", "This swaps the two approaches."),
        F("Value-based banking means excluding polluting borrowers", "Exclusion is SF 1.0, which is risk-based."),
        F("Risk-based banks accept lower returns to fund impact projects", "Accepting just enough return to stay viable describes value-based banking."),
    ],
    kort="<p><b>Risk-based prices ESG into the risk premium; value-based lends to create value.</b> The first is SF 1.0 and 2.0, the second SF 3.0.</p>",
    full="<p>In risk-based banking, sustainability criteria enter credit risk management: a borrower with poor ESG "
         "management pays a higher risk premium or is excluded. In value-based banking, the bank lends to create "
         "social and environmental value. Financial return is a viability constraint. Triodos is the lecture's "
         "example of a value-based bank.</p>"
         "<p><b>Remember:</b> risk-based protects the bank, value-based serves the purpose.</p>",
)

statisk(
    "bnk-d04", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the monitoring role of banks and two information problems in lending.",
        "Banks screen projects before granting a loan and monitor borrowers after it is granted. Each step targets a different problem.",
        "<p>For each problem, ask whether it arises before or after the loan is granted.</p>",
    ),
    q="<p>Which statement correctly distinguishes adverse selection from moral hazard in bank lending?</p>",
    alternativer=[
        R("Adverse selection arises before the loan; moral hazard during the project"),
        F("Moral hazard arises before the loan; adverse selection during the project", "This swaps the timing of the two problems."),
        F("Costly state verification prevents adverse selection", "Costly state verification is auditing borrowers who fail to pay."),
        F("Screening projects before lending prevents moral hazard", "Screening before the loan targets the other problem."),
    ],
    kort="<p><b>Adverse selection arises before the loan; moral hazard during the project.</b> Screening targets the first, monitoring the second.</p>",
    full="<p>Lecture 11 lists the monitoring role of banks: prevent adverse selection by screening projects ex ante, "
         "prevent moral hazard (opportunistic behaviour of the borrower during the project) by monitoring, reduce "
         "information asymmetries and use costly state verification, auditing borrowers who fail to meet their "
         "obligations.</p>"
         "<p><b>Remember:</b> screening before, monitoring during, verification after a default.</p>",
)

statisk(
    "bnk-d05", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the two sustainable loan products in lecture 11.",
        "One product ties the use of the money. The other ties the price of the loan to the borrower's progress.",
        "<p>For each statement, check whether it holds for one product, both or neither.</p>",
    ),
    q="<p>Which of these is true of a sustainability-linked loan but not of a green loan?</p>",
    alternativer=[
        R("Its interest rate depends on sustainability KPIs"),
        F("Its proceeds are tracked and allocated to green projects", "This describes the green loan."),
        F("It follows principles from the loan market associations", "Both products follow LMA, LSTA and APLMA principles."),
        F("It must fund a project with environmental benefits", "Earmarking describes the green loan. An SLL can fund general purposes."),
    ],
    kort="<p><b>Its interest rate depends on sustainability KPIs.</b> An SLL ties the price, a green loan ties the use of proceeds.</p>",
    full="<p>Green loans: the proceeds are tracked and allocated to green projects. Sustainability-linked loans: the "
         "interest rate is linked to the improvement of the company's ESG score or sustainability KPIs. The "
         "money is not earmarked. Both follow market principles from the loan market associations. They are the loan "
         "versions of green bonds and sustainability-linked bonds.</p>"
         "<p><b>Remember:</b> green ties the money, linked ties the price.</p>",
)

statisk(
    "bnk-d06", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the EBA's Pillar 3 ESG disclosures for banks.",
        "Pillar 3 has four parts: risk disclosures, a measure of taxonomy alignment, support for clients short of alignment and qualitative disclosures.",
        "<p>Ask whether the loans meet taxonomy criteria and whether they are about risk or about helping clients.</p>",
    ),
    q="<p>A bank grants renovation loans that cut clients' energy use, but the loans do not meet taxonomy criteria. "
      "Under Pillar 3, the bank reports them as:</p>",
    alternativer=[
        R("Mitigating actions"),
        F("Green asset ratio", "The GAR counts only exposures that finance taxonomy-aligned activities."),
        F("Exposures to fossil fuel companies", "These loans go to clients renovating buildings, not to fossil fuel companies."),
        F("Physical risk exposures", "Physical risk disclosures cover exposures to chronic and acute climate events."),
    ],
    kort="<p><b>Mitigating actions.</b> They support clients' transition or adaptation without meeting taxonomy criteria.</p>",
    full="<p>The EBA ITS on Pillar 3 asks listed banks for risk disclosures (transition and physical risk), mitigating "
         "actions, the green asset ratio and qualitative disclosures. Mitigating actions are loans that support "
         "clients' transition or adaptation without meeting taxonomy criteria, such as renovation loans or flood "
         "barriers. Only taxonomy-aligned exposures count in the GAR.</p>"
         "<p><b>Remember:</b> aligned goes in the GAR, helpful but not aligned is a mitigating action.</p>",
)

statisk(
    "bnk-d07", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the industry principles for banks in lecture 11.",
        "One set follows a financed project from review to monitoring and reporting. Another sets bank-wide principles.",
        "<p>Ask whether the bank is applying rules to one project or to its whole strategy.</p>",
    ),
    q="<p>Before financing a new mine, a bank requires an independent review, covenants and a grievance mechanism "
      "for local communities. Which framework is it applying?</p>",
    alternativer=[
        R("The Equator Principles"),
        F("The UN Principles for Responsible Banking", "The PRB are bank-wide principles on alignment, targets and reporting."),
        F("The Green Loan Principles", "These govern how the proceeds of a green loan are used and tracked."),
        F("The Principles for Sustainable Insurance", "These are UNEP FI's principles for insurers."),
    ],
    kort="<p><b>The Equator Principles.</b> They are a benchmark for environmental and social risk in projects. These are three of the ten.</p>",
    full="<p>The Equator Principles are «a financial industry benchmark for determining, assessing and managing "
         "environmental and social risk in projects». Their ten principles include review and categorisation, "
         "environmental and social assessment, stakeholder engagement, grievance mechanism, independent review, "
         "covenants and independent monitoring and reporting. The PRB, by contrast, apply to the bank as a "
         "whole.</p>"
         "<p><b>Remember:</b> a project with covenants and a grievance mechanism points to Equator.</p>",
)

statisk(
    "bnk-d08", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the industry principles for banks in lecture 11.",
        "One set covers the whole bank and its strategy. Another follows the environmental and social risk of single projects.",
        "<p>Ask whether the bank is acting on one project or on its whole business.</p>",
    ),
    q="<p>A bank aligns its whole strategy with the SDGs and the Paris Agreement. It analyses the impact of its "
      "lending, sets targets and reports on progress. Which framework is it following?</p>",
    alternativer=[
        R("The UN Principles for Responsible Banking"),
        F("The Equator Principles", "The Equator Principles cover environmental and social risk in single projects."),
        F("The Principles for Sustainable Insurance", "These are UNEP FI's principles for insurers."),
        F("The Green Loan Principles", "These govern how the proceeds of a green loan are used and tracked."),
    ],
    kort="<p><b>The UN Principles for Responsible Banking.</b> Alignment is the first principle; impact analysis, target setting and reporting are the steps.</p>",
    full="<p>The UN Principles for Responsible Banking (UNEP FI, 2019) are six: alignment with the SDGs and the Paris "
         "Agreement, impact and target setting, clients and customers, stakeholders, governance and culture and "
         "transparency and accountability. Signatories follow three steps: impact analysis, target setting and "
         "reporting. The Equator Principles are the project-level benchmark.</p>"
         "<p><b>Remember:</b> whole bank and SDG alignment points to the PRB.</p>",
)

# ============================================================== forsikring
I = "forsikring"

# ---- korte flervalg
statisk(
    "ins-k14", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the two types of insurance in lecture 12.",
        "Life insurance covers risks to a person's life and income. Non-life insurance covers events that damage property or create liability.",
        "<p>Ask which risk belongs to a person rather than to a building.</p>",
    ),
    q="<p>Which of these risks belongs to life insurance?</p>",
    alternativer=[
        R("Disability"),
        F("Natural catastrophes", "Natural catastrophes are non-life insurance."),
        F("Fire", "Fire is non-life insurance."),
        F("Liability", "Liability is non-life insurance."),
    ],
    kort="<p><b>Disability.</b> Life insurance covers death, disability and retirement.</p>",
    full="<p>Lecture 12 splits insurance in two. Life insurance covers death, disability and retirement and is fairly "
         "stable and easier to predict. Non-life insurance covers natural catastrophes, accidents, fire and "
         "liability and is more diverse and more difficult to model. Climate change bites on the non-life side.</p>"
         "<p><b>Remember:</b> life: death, disability, retirement.</p>",
)

statisk(
    "ins-k15", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the value drivers in an insurer's profit and loss account.",
        "Two income lines come in and two cost lines go out. Premiums are collected before claims are paid.",
        "<p>Ask what the insurer does with premiums while it waits for claims.</p>",
    ),
    q="<p>An insurer's income comes from premiums and from:</p>",
    alternativer=[
        R("Investments"),
        F("Deposits", "Deposits fund a bank, they are not an insurer's income."),
        F("Underwriting fees on securities", "Underwriting fees are a bank's fee income in lecture 11."),
        F("Loan interest", "Interest on loans is a bank's main income."),
    ],
    kort="<p><b>Investments.</b> The P&amp;L is premium income plus investment income, minus claims and expenses.</p>",
    full="<p>Premiums come in before claims go out and are invested in the meantime. That is the second role of "
         "insurers, capital accumulation and investment. It makes them large asset managers. The P&amp;L: premium "
         "income plus investment income, minus policyholders' claims and expenses. The wrong options are the bank's "
         "value drivers from lecture 11.</p>"
         "<p><b>Remember:</b> insurers earn on premiums and on investing them.</p>",
)

statisk(
    "ins-k16", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about how SASB groups the material issues for insurers.",
        "SASB sorts issues into dimensions: social capital, business model and innovation and leadership and governance.",
        "<p>Ask which issue is about how the insurer deals with its customers.</p>",
    ),
    q="<p>Which SASB material issue for insurers falls under social capital?</p>",
    alternativer=[
        R("Selling practices and product labelling"),
        F("Systemic risk management", "This falls under leadership and governance."),
        F("Physical impacts of climate change", "This falls under business model and innovation."),
        F("Product design and lifecycle management", "This falls under business model and innovation."),
    ],
    kort="<p><b>Selling practices and product labelling.</b> It is the insurer's only SASB issue under social capital.</p>",
    full="<p>SASB lists four material issues for insurers: selling practices and product labelling (social capital), "
         "product design and lifecycle management and physical impacts of climate change (business model and "
         "innovation) and systemic risk management (leadership and governance). On top come the material issues of "
         "the insurer's investments.</p>"
         "<p><b>Remember:</b> social capital for insurers is how products are sold and labelled.</p>",
)

statisk(
    "ins-k17", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about the barrier a named study of sustainability risks in insurance identifies.",
        "They map sustainability risks and opportunities in insurance and ask what holds insurers back from managing them.",
        "<p>Ask what an insurer needs before it can model a new risk.</p>",
    ),
    q="<p>Gatzert, Reichel and Zitzmann (2020) see a key barrier to managing sustainability risks in insurance as a lack of:</p>",
    alternativer=[
        R("Data and knowledge"),
        F("Capital", "The paper does not name capital as the key barrier."),
        F("Regulation", "The paper does not name missing regulation as the key barrier."),
        F("Reinsurance cover", "The paper does not name reinsurance as the key barrier."),
    ],
    kort="<p><b>Data and knowledge.</b> Without them, insurers cannot model and price sustainability risks.</p>",
    full="<p>Gatzert, Reichel and Zitzmann (2020) map sustainability risks and opportunities on the asset side, the "
         "liability side and from a broader corporate perspective. Climate change is an important factor but by far "
         "not the only one, so insurers should take a broader approach. A key barrier is a lack of data and "
         "knowledge.</p>"
         "<p><b>Remember:</b> Gatzert et al. (2020): both sides of the balance sheet, held back by data.</p>",
)

statisk(
    "ins-k18", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about how a named study maps sustainability risks in insurance.",
        "An insurer's balance sheet has two sides. The paper adds a third, wider view.",
        "<p>Ask what lies beyond the balance sheet of an insurer.</p>",
    ),
    q="<p>Gatzert, Reichel and Zitzmann (2020) map sustainability risks on the asset side, the liability side and from:</p>",
    alternativer=[
        R("A broader corporate perspective"),
        F("The reinsurer's perspective", "The third view is not tied to reinsurers."),
        F("The regulator's perspective", "The third view is not tied to supervisors."),
        F("The policyholder's perspective", "The third view is not tied to customers."),
    ],
    kort="<p><b>A broader corporate perspective.</b> Sustainability issues reach the whole insurer, not just its two balance sheet sides.</p>",
    full="<p>The insurer's assets are the investments behind the provisions. Its liabilities are the claims it has "
         "promised to pay. Sustainability can hit both. Gatzert, Reichel and Zitzmann (2020) add a broader corporate "
         "perspective. Their message is that climate change matters but is not the only sustainability risk.</p>"
         "<p><b>Remember:</b> assets, liabilities and the corporate view.</p>",
)

statisk(
    "ins-k19", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about how catastrophe risk is shared when it is too big for one insurer.",
        "The lecture describes three layers: other insurance companies, the state and the bond market.",
        "<p>Ask who steps in after insurers and reinsurers have reached their limit.</p>",
    ),
    q="<p>When insurance and reinsurance do not suffice in a large catastrophe, part of the risk may be covered by:</p>",
    alternativer=[
        R("Government programmes"),
        F("Microinsurance", "Microinsurance protects low-income people; it is not a layer for large catastrophes."),
        F("Technical provisions", "Provisions cover the insurer's expected claims, not catastrophes beyond its limits."),
        F("Values-based banks", "Banks are not part of the lecture's layers of catastrophe risk sharing."),
    ],
    kort="<p><b>Government programmes.</b> The lecture's example is the US National Flood Insurance Programme.</p>",
    full="<p>Some catastrophes are too big for one insurer. Insurers and reinsurers divide the risk. Government "
         "programmes may cover part of it in large catastrophes when insurance and reinsurance do not suffice, such "
         "as the US NFIP. Catastrophe bonds move part of the risk to bond investors. Governments do not replace "
         "reinsurance; they step in after it.</p>"
         "<p><b>Remember:</b> insurers and reinsurers, then government, plus cat bonds.</p>",
)

statisk(
    "ins-k20", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the risk modelling tools in lecture 12.",
        "The lecture names scenario analysis and catastrophe modelling and uses one study as its example of the first.",
        "<p>Ask what a study comparing 1.5 °C and 3.5 °C futures is doing.</p>",
    ),
    q="<p>The DNB (2017) study of Dutch homeowner's insurance is an example of:</p>",
    alternativer=[
        R("Scenario analysis"),
        F("Value at risk", "VaR is a single loss figure at a confidence level, not a set of warming paths."),
        F("A materiality matrix", "The materiality matrices in lecture 12 are AXA's and Swiss Re's."),
        F("A catastrophe bond", "A cat bond is a way to share risk, not a study."),
    ],
    kort="<p><b>Scenario analysis.</b> It projects climate-related claims to 2085 under a 1.5 °C and a 3.5 °C scenario.</p>",
    full="<p>Scenario analysis evaluates the impact of a range of possible outcomes on an insurer's risk exposure. The "
         "lecture's example is DNB (2017), De Nederlandsche Bank, shown via the NGFS: climate-related claims rise "
         "even at 1.5 °C and much more at 3.5 °C. DNB here is the Dutch central bank, not the Norwegian bank.</p>"
         "<p><b>Remember:</b> DNB (2017) is scenario analysis by the Dutch central bank.</p>",
)

statisk(
    "ins-k21", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the order of UNEP FI's four Principles for Sustainable Insurance.",
        "The principles run outwards from the insurer: its own decisions, its clients and partners, society and then reporting.",
        "<p>Ask which commitment concerns only the insurer itself.</p>",
    ),
    q="<p>The first of the Principles for Sustainable Insurance commits insurers to:</p>",
    alternativer=[
        R("Embed ESG issues in their decision-making"),
        F("Work with clients and business partners on ESG", "This is Principle 2."),
        F("Work with governments and regulators on ESG", "This is Principle 3."),
        F("Disclose their progress publicly", "This is Principle 4."),
    ],
    kort="<p><b>Embed ESG issues in their decision-making.</b> The order runs outwards: own decisions, clients, society, reporting.</p>",
    full="<p>UNEP FI's Principles for Sustainable Insurance are the insurance counterpart to the PRI. Principle 1: embed "
         "ESG issues relevant to the insurance business in decision-making. Principle 2: work with clients and "
         "business partners. Principle 3: work with governments, regulators and other key stakeholders. Principle 4: "
         "demonstrate accountability and transparency by disclosing progress.</p>"
         "<p><b>Remember:</b> PSI: inside, clients, society, report.</p>",
)

statisk(
    "ins-k22", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about what microinsurance does for low-income people.",
        "Schoenmaker and Schramade describe it as financial protection against health and property risks.",
        "<p>Ask what happens to a poor household after an uninsured shock.</p>",
    ),
    q="<p>Microinsurance mainly helps low-income people to:</p>",
    alternativer=[
        R("Avoid the poverty trap after unexpected shocks"),
        F("Borrow money to start a small business", "Small loans are microfinance, a banking product."),
        F("Save for retirement through pension funds", "Retirement saving is not what the lecture says microinsurance is for."),
        F("Access the green bond market", "Bond markets are lecture 10 and play no role here."),
    ],
    kort="<p><b>Avoid the poverty trap after unexpected shocks.</b> It protects against health and property losses that could push people into poverty.</p>",
    full="<p>Microinsurance is financial protection of low-income people and micro-enterprises. It covers health risks "
         "(illness, injury, death) and property risks (damage or loss), for example crop and health insurance. It "
         "helps people deal with unexpected shocks and avoid the poverty trap. The usual mix-up is with "
         "microfinance, which lends rather than insures.</p>"
         "<p><b>Remember:</b> microinsurance protects, microfinance lends.</p>",
)

statisk(
    "ins-k23", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about Schoenmaker and Schramade's list of natural hazards that climate change intensifies.",
        "The list has seven hazards linked to temperature, water and wind.",
        "<p>Ask which hazard has nothing to do with the weather.</p>",
    ),
    q="<p>Which of these is not among the natural hazards that climate change intensifies in Schoenmaker and Schramade?</p>",
    alternativer=[
        R("Earthquakes"),
        F("Droughts", "Droughts are on the list of seven."),
        F("Landslides", "Landslides are on the list of seven."),
        F("Heavy rainfall", "Heavy rainfall is on the list of seven."),
    ],
    kort="<p><b>Earthquakes.</b> They are geological, not climate-driven. The seven are heat waves, sea-level rise, droughts, hurricanes, heavy rainfall, flooding and landslides.</p>",
    full="<p>Schoenmaker and Schramade (2019) list seven hazards that climate change intensifies: temperature change "
         "(heat waves), sea-level rise, droughts, hurricanes, heavy rainfall, flooding and landslides. Earthquakes "
         "appear in lecture 12 only as an example of a catastrophic event in catastrophe modelling.</p>"
         "<p><b>Remember:</b> climate hazards are about heat, water and wind.</p>",
)

# ---- ja/nei
janei(
    "ins-j05", tema=I,
    q="<p>Is data security one of SASB's material issues for insurers?</p>",
    ja=False,
    felle="<p>Data security is on SASB's list for commercial banks. The insurer list is different.</p>",
    kort="<p><b>No.</b> SASB's insurer issues are selling practices, product design, physical impacts of climate change and systemic risk management.</p>",
    full="<p>The two financial institution lectures each show a SASB list. Commercial banks: data security, access and "
         "affordability, product design, business ethics and systemic risk management. Insurers: selling practices "
         "and product labelling, product design and lifecycle management, physical impacts of climate change and "
         "systemic risk management. Data security belongs to the bank list.</p>"
         "<p><b>Remember:</b> insurers have climate on their SASB list, banks have data security.</p>",
    hjelp=hjelp3("This is about SASB's material issues for insurers.",
                 "Lecture 11 and lecture 12 each show a SASB list. The two lists overlap only in part.",
                 "<p>Recall which of the two lists the issue in the question belongs to.</p>"),
)

janei(
    "ins-j06", tema=I,
    q="<p>Does Principle 1 of the Principles for Sustainable Insurance commit insurers to work with governments and regulators?</p>",
    ja=False,
    felle="<p>Working with governments and regulators is Principle 3. Principle 1 is about the insurer's own decisions.</p>",
    kort="<p><b>No.</b> Principle 1 is to embed ESG issues in decision-making. Governments and regulators come in Principle 3.</p>",
    full="<p>The four PSI principles run outwards. Principle 1: embed ESG issues in decision-making. Principle 2: work "
         "with clients and business partners. Principle 3: work with governments, regulators and other key "
         "stakeholders. Principle 4: disclose progress publicly. The question moves Principle 3 to the front.</p>"
         "<p><b>Remember:</b> PSI starts inside the insurer.</p>",
    hjelp=hjelp3("This is about the order of the four PSI principles.",
                 "The principles move from the insurer itself to ever wider circles and then to reporting.",
                 "<p>Place governments and regulators in that order.</p>"),
)

janei(
    "ins-j07", tema=I,
    q="<p>Are microfinance institutions among the suppliers of microinsurance?</p>",
    ja=True,
    felle="<p>Microfinance institutions are one of three supplier groups on the slide.</p>",
    kort="<p><b>Yes.</b> Suppliers are commercial insurers, community-based organisations and cooperatives and microfinance institutions.</p>",
    full="<p>Schoenmaker and Schramade list three types of supplier of microinsurance: commercial insurers, "
         "community-based organisations and cooperatives and microfinance institutions. The economic impact is that "
         "microinsurance firms are hard to make profitable. The social impact is better access to healthcare and "
         "fewer catastrophic expenditures.</p>"
         "<p><b>Remember:</b> three suppliers, hard to make profitable, good social impact.</p>",
    hjelp=hjelp3("This is about who supplies microinsurance.",
                 "The lecture lists three supplier groups, including some outside the insurance industry.",
                 "<p>Recall whether a lender to the poor is among them.</p>"),
)

janei(
    "ins-j08", tema=I,
    q="<p>Do Schoenmaker and Schramade list sea-level rise among the natural hazards that climate change intensifies?</p>",
    ja=True,
    felle="<p>Sea-level rise is one of the seven hazards in the lecture's list.</p>",
    kort="<p><b>Yes.</b> The seven are heat waves, sea-level rise, droughts, hurricanes, heavy rainfall, flooding and landslides.</p>",
    full="<p>Schoenmaker and Schramade (2019) list seven natural hazards that climate change intensifies: temperature "
         "change (heat waves), sea-level rise, droughts, hurricanes, heavy rainfall, flooding and landslides. All "
         "of them raise claims on the non-life side, which is why insurers raise premiums or stop insuring some "
         "activities as claims grow.</p>"
         "<p><b>Remember:</b> climate change makes the non-life side harder still.</p>",
    hjelp=hjelp3("This is about the natural hazards linked to climate change in lecture 12.",
                 "The list has seven weather and water hazards.",
                 "<p>Ask whether the hazard in the question is driven by warming.</p>"),
)

# ---- del III-stil
statisk(
    "ins-d01", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the five components of the catastrophe model.",
        "Hazard is the event, vulnerability the damage to assets, exposure the values in the way, financial loss the money lost and platform ties them together.",
        "<p>Ask what the building code changes: the storm, the damage per house or the number of houses.</p>",
    ),
    q="<p>A region introduces stricter building codes, so the same storm now does less damage to each house. Which "
      "component of the catastrophe model does this change?</p>",
    alternativer=[
        R("Vulnerability"),
        F("Hazard", "Hazard is the extent and intensity of the storm itself, which has not changed."),
        F("Exposure", "Exposure is the value of buildings, contents and business interruption in the way."),
        F("Platform", "The platform integrates the four other components."),
    ],
    kort="<p><b>Vulnerability.</b> It captures the relative damage to the assets. Better buildings reduce it.</p>",
    full="<p>The catastrophe model has five components in order: hazard (extent and intensity), vulnerability (relative "
         "damage to the assets), exposure (building, contents and business interruption values), financial loss "
         "(monetary loss before insurance) and platform (integrates the others). Climate change works on the hazard, "
         "building codes on vulnerability and more homes on a flood plain on exposure.</p>"
         "<p><b>Remember:</b> the event is hazard, the damage per asset is vulnerability.</p>",
)

statisk(
    "ins-d02", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the funding side of a typical insurer's balance sheet.",
        "Pooling makes the average claim predictable. The bad year that hits many clients at once is not predictable.",
        "<p>For each buffer, ask whether it is sized for the average or for the surprise.</p>",
    ),
    q="<p>Which statement correctly distinguishes an insurer's technical provisions from its equity?</p>",
    alternativer=[
        R("Provisions cover expected claims; equity covers unexpected claims"),
        F("Provisions cover unexpected claims; equity covers expected claims", "This swaps the two buffers."),
        F("Provisions are assets; equity is the insurer's investment income", "Provisions sit on the funding side. Equity is not income."),
        F("Both cover expected claims; reinsurance covers the rest", "Equity is the buffer for the unexpected part."),
    ],
    kort="<p><b>Provisions cover expected claims; equity covers unexpected claims.</b> The average is priced in, the bad year needs capital.</p>",
    full="<p>On the lecture's balance sheet, technical provisions cover expected claims and equity covers unexpected "
         "claims. Pooling many clients makes the average claim predictable, so it is priced into premiums and held "
         "as provisions. Pooling cannot remove the year when one storm hits a whole region; equity is there for that. "
         "VaR shows the same split: expected loss plus unexpected loss.</p>"
         "<p><b>Remember:</b> provisions for the expected, equity for the unexpected.</p>",
)

statisk(
    "ins-d03", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the ways catastrophe risk is shared in lecture 12.",
        "Risk can go to other insurance companies, to government programmes or to bond investors.",
        "<p>Ask who takes over the risk in this case.</p>",
    ),
    q="<p>An insurer finds its hurricane exposure too big for its own balance sheet and passes part of the risk to "
      "other insurance companies. This is:</p>",
    alternativer=[
        R("Reinsurance"),
        F("A catastrophe bond", "A cat bond passes risk to bond investors, not to insurance companies."),
        F("Microinsurance", "Microinsurance protects low-income people and micro-enterprises."),
        F("A government programme", "Government programmes step in when insurance and reinsurance do not suffice."),
    ],
    kort="<p><b>Reinsurance.</b> A catastrophe too big for one insurer is divided among insurance and reinsurance companies.</p>",
    full="<p>The lecture's first layer of risk sharing is insurers and reinsurers dividing the risk among several "
         "companies. The lecturer added that reinsurance often happens within one insurance group, where information "
         "flows better. Government programmes such as the US NFIP come in when insurance and reinsurance do not "
         "suffice. Cat bonds move part of the risk to the bond market.</p>"
         "<p><b>Remember:</b> to insurers is reinsurance, to bond investors is a cat bond.</p>",
)

statisk(
    "ins-d04", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about two very different bonds in the course.",
        "One is a corporate bond with a special right for the issuer after a disaster. The other is a labelled bond that earmarks its proceeds.",
        "<p>For each bond, ask what is special about it: the payments or the use of the money.</p>",
    ),
    q="<p>Which statement correctly distinguishes a catastrophe bond from a green bond?</p>",
    alternativer=[
        R("A cat bond lets the issuer skip payments; a green bond earmarks proceeds"),
        F("A cat bond earmarks proceeds for disaster relief projects", "Cat bonds do not earmark proceeds; their feature is about payments."),
        F("A green bond lets the issuer defer payments after a natural disaster", "Skipping or deferring payments is the cat bond's feature."),
        F("Cat bond investors receive extra payments after a catastrophe", "The issuer may skip or defer payments, so investors carry part of the loss."),
    ],
    kort="<p><b>A cat bond lets the issuer skip payments; a green bond earmarks proceeds.</b> The first is about who carries a loss, the second about where the money goes.</p>",
    full="<p>Lecture 12 defines catastrophe bonds as corporate bonds that allow the issuer to skip or defer scheduled "
         "payments if a catastrophic loss occurs. The bond investors absorb part of the loss. A green bond (lecture "
         "10) is a use-of-proceeds bond: the money goes to projects with environmental benefits. One is about who "
         "carries a loss, the other about where the money goes.</p>"
         "<p><b>Remember:</b> a cat bond moves risk, a green bond earmarks money.</p>",
)

statisk(
    "ins-d05", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the two EU insurance rules in lecture 12.",
        "One directive codifies and harmonises EU insurance regulation. The other regulates how insurance products reach customers.",
        "<p>For each rule, ask what its primary focus is.</p>",
    ),
    q="<p>Which statement correctly distinguishes Solvency II from the Insurance Distribution Directive?</p>",
    alternativer=[
        R("Solvency II focuses on capital; the IDD on product design and distribution"),
        F("The IDD focuses on capital; Solvency II on product design and distribution", "This swaps the two directives."),
        F("Solvency II applies only to life insurers", "Solvency II applies to life and non-life insurers. The SFDR is the life-only rule."),
        F("The IDD sets the green asset ratio for insurers", "The GAR is a Pillar 3 metric for banks."),
    ],
    kort="<p><b>Solvency II focuses on capital; the IDD on product design and distribution.</b></p>",
    full="<p>Solvency II codifies and harmonises EU insurance regulation with a primary focus on capital requirements. "
         "The IDD regulates how insurance products are designed and distributed. Since 2 August 2022 both include "
         "sustainability: Solvency II in risk management and product governance, the IDD in product governance and "
         "suitability assessments. In EY's package, the SFDR is the rule that applies only to life insurance.</p>"
         "<p><b>Remember:</b> Solvency II is capital, the IDD is distribution.</p>",
)

statisk(
    "ins-d06", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the split between expected and unexpected losses.",
        "On the lecture's loss distribution, value at risk equals expected loss plus unexpected loss.",
        "<p>Ask which part of the loss is not priced in through premiums.</p>",
    ),
    q="<p>An insurer prices its average yearly flood claims into premiums. It also holds a capital buffer for a rare, "
      "extreme flood year. That buffer is meant to cover:</p>",
    alternativer=[
        R("The unexpected loss"),
        F("The expected loss", "The average yearly claim is the expected loss, already in premiums and provisions."),
        F("The insurer's operating expenses", "Expenses are a cost line in the P&amp;L, not a loss buffer."),
        F("The return on investments", "Investment income is a value driver, not a loss buffer."),
    ],
    kort="<p><b>The unexpected loss.</b> Expected loss is priced in; the gap up to VaR is the unexpected loss, which equity covers.</p>",
    full="<p>On the lecture's loss distribution, VaR at a chosen confidence level equals expected loss plus unexpected "
         "loss. The expected part is the average, priced into premiums and held as technical provisions. The "
         "unexpected part is the extra loss in a bad year, covered by equity or by sharing the risk. A risk that "
         "fattens the tail calls for more capital, not just higher premiums.</p>"
         "<p><b>Remember:</b> VaR = EL + UL; equity is for UL.</p>",
)

# ============================================================== koalisjoner
C = "koalisjoner"

# ---- korte flervalg
statisk(
    "coa-k11", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about Dimson, Karakaş and Li's paper «Active ownership».",
        "The paper studies CSR engagements with US public companies and asks when they succeed.",
        "<p>Ask which firms have the most to lose if they ignore an engagement.</p>",
    ),
    q="<p>Dimson, Karakaş and Li (2015) find that engagements are more likely to succeed when the target firm has:</p>",
    alternativer=[
        R("Reputational concerns"),
        F("Little capacity to implement changes", "This reverses a finding: success is more likely with a higher capacity to implement."),
        F("Low institutional ownership", "The paper finds institutional ownership rises after success; it is not the predictor here."),
        F("No previous engagements", "The paper does not link success to a lack of earlier engagements."),
    ],
    kort="<p><b>Reputational concerns.</b> Success is more likely with reputational concerns and a higher capacity to implement changes.</p>",
    full="<p>Dimson, Karakaş and Li (2015) find that successful engagements are followed by positive abnormal returns "
         "and unsuccessful ones by zero. Success is more likely when the firm has reputational concerns and a higher "
         "capacity to implement changes. Collaboration among activists raises the success rate of E and S "
         "engagements. This is the evidence behind the collective engagement motive.</p>"
         "<p><b>Remember:</b> reputation and capacity make engagements succeed.</p>",
)

statisk(
    "coa-k12", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about Dimson, Karakaş and Li's paper «Coordinated engagements».",
        "The two-tier strategy has lead investors and supporting investors. Success depends on where each comes from.",
        "<p>Ask which lead investor knows the target and its home market best.</p>",
    ),
    q="<p>In Dimson, Karakaş and Li (2020), coordinated engagements succeed most often when the lead investors are:</p>",
    alternativer=[
        R("Domestic"),
        F("International", "International investors work best as supporters, not as leads."),
        F("Government bodies", "The leads in the study are investors, not governments."),
        F("The smallest shareholders", "An investor is more likely to lead when its stake is higher."),
    ],
    kort="<p><b>Domestic.</b> Success is highest with domestic leads, international supporters and an influential coalition.</p>",
    full="<p>Dimson, Karakaş and Li (2020) study a two-tier strategy: lead investors backed by supporting investors. "
         "It achieves the engagement goals and then improves target performance. An investor is more likely to lead "
         "when its stake is higher and the target is domestic. Success rates are highest when the leads are "
         "domestic, the supporters are international and the coalition is influential.</p>"
         "<p><b>Remember:</b> domestic leads, international supporters.</p>",
)

statisk(
    "coa-k13", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the main threat to a coalition in Schoenmaker and Schramade.",
        "Each member bears its own cost of following the rules, while the benefits are shared by all members.",
        "<p>Ask what a self-interested member is tempted to do.</p>",
    ),
    q="<p>Schoenmaker and Schramade call the most obvious risk for a sustainability coalition:</p>",
    alternativer=[
        R("Free riding"),
        F("Collective advocacy", "Collective advocacy is a motive for joining, not a risk."),
        F("The peer effect", "The peer effect is a motive for joining, not a risk."),
        F("Stranded assets", "Avoiding stranded assets is a motive for joining a coalition."),
    ],
    kort="<p><b>Free riding.</b> A member enjoys the benefits of membership without observing the coalition's rules.</p>",
    full="<p>A shared mission is not enough. Free riding is the most obvious risk: a member enjoys (part of) the "
         "benefits without observing the principles and rules. If enough members shirk, the label loses its value. "
         "That is why Schoenmaker and Schramade apply Ostrom's design principles: monitoring makes shirking visible "
         "and sanctions make it costly.</p>"
         "<p><b>Remember:</b> free riding is the risk, Ostrom's design is the cure.</p>",
)

statisk(
    "coa-k14", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the threats in Schoenmaker and Schramade's Table 3.1 of five players.",
        "Each player has a horizon, mechanisms, forums and selected threats. The threats follow from how each player works.",
        "<p>Ask which player has an investment chain and marks assets to market.</p>",
    ),
    q="<p>In Table 3.1, short-termism, a long investment chain and marking to market are threats for:</p>",
    alternativer=[
        R("Investors"),
        F("Government", "Government's threats are a shortfall of efforts, free riding and dealing with future generations."),
        F("Civil society", "Civil society's threats are single-issue focus and fragmentation."),
        F("Households", "Households' threats are lack of trust in government, free riding and aversion to change."),
    ],
    kort="<p><b>Investors.</b> Their mechanisms are investment and lending strategy and engagement.</p>",
    full="<p>Table 3.1 lists five players: government, civil society, corporates, investors and households. Investors "
         "work over the short to long term through investment and lending strategy and engagement, in forums such "
         "as PRI, FCLT Global, GIIN, GABV and the Equator Principles. Their threats are short-termism, a long "
         "investment chain and marking to market.</p>"
         "<p><b>Remember:</b> marking to market is an investor threat.</p>",
)

statisk(
    "coa-k15", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about Bill Gates's seven reasons why government policies matter.",
        "Each reason names a problem that markets alone do not solve, from missing funding to old rules.",
        "<p>Ask which reason is about prices that do not show the full cost of emissions.</p>",
    ),
    q="<p>In Bill Gates's list, “Level the playing field” means:</p>",
    alternativer=[
        R("Raising the carbon price towards its true cost"),
        F("Public financing for new zero-carbon technologies", "That is «Mind the investment gap»."),
        F("Funding and advice for affected communities", "That is «Plan for a just transition»."),
        F("Removing outdated government policies", "That is «Stay up to date»."),
    ],
    kort="<p><b>Raising the carbon price towards its true cost.</b> Prices then nudge producers and consumers to efficient decisions.</p>",
    full="<p>Gates (How to Avoid a Climate Disaster) gives seven reasons: mind the investment gap, level the playing "
         "field, overcome non-market barriers, stay up to date, plan for a just transition, do the hard stuff too "
         "and work on technology, policy and markets at the same time. Levelling the playing field means raising "
         "the carbon price progressively towards its true cost, which also encourages innovation.</p>"
         "<p><b>Remember:</b> level the playing field: price carbon properly.</p>",
)

statisk(
    "coa-k16", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the Bank of England chart of global emission paths to 2100.",
        "Each path brings mainly one kind of climate risk. Physical risks come from climate and weather events; transition risks from adjusting to a low-carbon economy.",
        "<p>Ask what a world that cuts emissions fast has to go through.</p>",
    ),
    q="<p>In the Bank of England (2018) chart, low-emission paths bring mainly:</p>",
    alternativer=[
        R("Transition risks"),
        F("Physical risks", "Physical risks come with high-emission paths."),
        F("Liquidity risks", "Liquidity risk is a bank risk from lecture 11, not one of the chart's two risks."),
        F("Free-rider risks", "Free riding is a coalition problem, not one of the chart's two risks."),
    ],
    kort="<p><b>Transition risks.</b> A fast move to a low-carbon economy brings adjustment costs; high emissions bring physical risks.</p>",
    full="<p>The Bank of England (2018) chart shows emission paths ending from below 2 °C to below 6 °C of warming. "
         "High-emission paths bring physical risks: climate and weather-related events. Low-emission paths bring "
         "transition risks: the adjustment towards a low-carbon economy. The less of one, the more of the other.</p>"
         "<p><b>Remember:</b> high emissions, physical risk; low emissions, transition risk.</p>",
)

statisk(
    "coa-k17", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the three steps of backcasting.",
        "Backcasting goes «from long-term thinking to short-term action».",
        "<p>Put the steps in order from the far future to today and find the middle one.</p>",
    ),
    q="<p>In backcasting, which step comes between describing the vision and formulating concrete actions for now?</p>",
    alternativer=[
        R("Creating pathways with stepping stones"),
        F("Extrapolating current trends", "Extrapolating trends is forecasting, which backcasting is set against."),
        F("Describing the end point", "The end point is the vision itself, the first step."),
        F("Setting a carbon price", "A carbon price is a policy tool, not a step in backcasting."),
    ],
    kort="<p><b>Creating pathways with stepping stones.</b> The order is vision, pathways, actions for now.</p>",
    full="<p>Backcasting (Schoenmaker and Schramade, adapted from Loorbach 2010) has three steps: describe the vision "
         "and ambitions for the end point, create pathways with stepping stones from today to that point and "
         "formulate concrete actions for now. It fixes the destination and works back. The lecture's example is "
         "McKinsey's «Climate math» on a 1.5-degree pathway.</p>"
         "<p><b>Remember:</b> vision, pathways, actions.</p>",
)

statisk(
    "coa-k18", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about how lecture 13 presents transition management.",
        "It is presented through Derk Loorbach of DRIFT at Erasmus University Rotterdam, who works with government, business, civil society and science.",
        "<p>Ask what kind of approach brings all those groups together.</p>",
    ),
    q="<p>Derk Loorbach co-founded transition management as:</p>",
    alternativer=[
        R("A new form of governance for sustainable development"),
        F("A model for pricing transition risk", "Transition risk pricing is not what Loorbach's approach is about."),
        F("A set of design principles for coalitions", "Design principles for coalitions come from Ostrom (1990)."),
        F("A method for rating firms' ESG performance", "Transition management is about governance, not ratings."),
    ],
    kort="<p><b>A new form of governance for sustainable development.</b> He works with government, business, civil society and science on concrete transitions.</p>",
    full="<p>Lecture 13 presents transition management through Derk Loorbach, director of DRIFT and professor of "
         "socio-economic transitions at Erasmus University Rotterdam. He co-founded the approach as a new form of "
         "governance for sustainable development. The backcasting figure in the lecture is adapted from Loorbach "
         "(2010).</p>"
         "<p><b>Remember:</b> Loorbach: transition management as governance.</p>",
)

statisk(
    "coa-k19", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about how lecture 13 groups the main sustainability coalitions.",
        "The groups are corporate coalitions, asset management coalitions and banking coalitions.",
        "<p>Ask which coalition has «banking» in its full name.</p>",
    ),
    q="<p>Which of these is a banking coalition?</p>",
    alternativer=[
        R("GABV"),
        F("PRI", "PRI is in the asset management group."),
        F("WBCSD", "WBCSD is in the corporate group."),
        F("GIIN", "GIIN is in the asset management group."),
    ],
    kort="<p><b>GABV.</b> The Global Alliance for Banking on Values sits with the Equator Principles and the PRB.</p>",
    full="<p>Corporate: WEF, Business Roundtable, UN Global Compact and WBCSD. Asset management: PRI, FCLT Global and "
         "GIIN. Banking: the UNEP FI Principles for Responsible Banking, the Equator Principles and GABV. In Table "
         "4.3, GABV sits between SF 2.0 and 3.0 because it stresses the triple bottom line.</p>"
         "<p><b>Remember:</b> banking coalitions: PRB, Equator, GABV.</p>",
)

statisk(
    "coa-k20", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about the two kinds of climate risk in lecture 13.",
        "One kind comes from the climate itself changing. The other comes from the economy changing to cut emissions.",
        "<p>Ask which item is about the economy rather than the weather.</p>",
    ),
    q="<p>Transition risks arise from:</p>",
    alternativer=[
        R("The adjustment towards a low-carbon economy"),
        F("Climate and weather-related events", "These are physical risks, which come with high-emission paths."),
        F("Depositor withdrawals at banks", "That is a bank's liquidity risk from lecture 11."),
        F("Free riding in coalitions", "Free riding is a coalition problem, not a kind of climate risk."),
    ],
    kort="<p><b>The adjustment towards a low-carbon economy.</b> Low-emission paths bring this kind of risk.</p>",
    full="<p>The Bank of England (2018) chart links emission paths to risk. High-emission paths bring physical risks: "
         "climate and weather-related events. Low-emission paths bring transition risks: the adjustment towards a "
         "low-carbon economy. The less of one, the more of the other.</p>"
         "<p><b>Remember:</b> transition risk is the cost of changing the economy.</p>",
)

# ---- ja/nei
janei(
    "coa-j05", tema=C,
    q="<p>Is outside pressure from consumers, investors and NGOs one of the motives for joining a coalition?</p>",
    ja=True,
    felle="<p>Outside pressure is one of the six motives in the lecture.</p>",
    kort="<p><b>Yes.</b> The six motives are collective advocacy, reputation, peer effect, outside pressure, risk avoidance and collective engagement.</p>",
    full="<p>Schoenmaker and Schramade list six motives for joining a coalition: collective advocacy (lobbying), "
         "reputation (being seen as a leader), the peer effect (rivals are members), outside pressure (consumers, "
         "investors and NGOs push the firm), risk avoidance (stranded assets) and collective engagement. Outside "
         "pressure and the peer effect are easy to mix up: one comes from stakeholders, the other from rivals.</p>"
         "<p><b>Remember:</b> pressure from stakeholders, not from rivals.</p>",
    hjelp=hjelp3("This is about the six motives for joining a coalition.",
                 "Some motives come from inside the firm, others from rivals or stakeholders.",
                 "<p>Recall whether pressure from stakeholders is on the list.</p>"),
)

janei(
    "coa-j06", tema=C,
    q="<p>In Table 3.1, is free-rider behaviour listed as a threat for corporates?</p>",
    ja=False,
    felle="<p>Free riding is listed for government and households. Corporates face short-termism, lobbying and relocation.</p>",
    kort="<p><b>No.</b> Free-rider behaviour is a threat for government and households, not for corporates.</p>",
    full="<p>Table 3.1 gives each player its threats. Government: shortfall of efforts, free riding and dealing with "
         "future generations. Households: lack of trust in government, free riding and aversion to change. "
         "Corporates: short-termism, lobbying for the status quo and relocating production. That is why supranational "
         "agreements and coalitions are needed.</p>"
         "<p><b>Remember:</b> free riding threatens government and households.</p>",
    hjelp=hjelp3("This is about the threats in Table 3.1.",
                 "Two of the five players share free-rider behaviour as a threat.",
                 "<p>Recall which two, then check the player in the question.</p>"),
)

janei(
    "coa-j07", tema=C,
    q="<p>Does a societal transition typically follow an S-curve: slow at first, then steep, then levelling off?</p>",
    ja=True,
    felle="<p>The figure draws the transition as an S-curve, not as a straight line.</p>",
    kort="<p><b>Yes.</b> Change starts slowly, speeds up and then levels off.</p>",
    full="<p>In the backcasting figure (Schoenmaker and Schramade, adapted from Loorbach 2010), the transition follows "
         "an S-curve: slow at first, then steep, then levelling off. The lecture's example of such a pathway is "
         "McKinsey's «Climate math» (2020). Transition management is presented through Derk Loorbach.</p>"
         "<p><b>Remember:</b> transitions are S-curves, not straight lines.</p>",
    hjelp=hjelp3("This is about the shape of a transition in lecture 13.",
                 "The figure plots how far a transition has come over time.",
                 "<p>Recall whether the speed of change is constant.</p>"),
)

janei(
    "coa-j08", tema=C,
    q="<p>In the Bank of England (2018) chart, do high-emission paths bring mainly transition risks?</p>",
    ja=False,
    felle="<p>High emissions mean more warming, so they bring physical risks. Transition risks come with low-emission paths.</p>",
    kort="<p><b>No.</b> High-emission paths bring physical risks; low-emission paths bring transition risks.</p>",
    full="<p>The Bank of England (2018) chart shows global CO2 paths to 2100. High-emission paths bring physical risks, "
         "climate and weather-related events. Low-emission paths bring transition risks, the adjustment towards a "
         "low-carbon economy. The less of one, the more of the other.</p>"
         "<p><b>Remember:</b> more emissions, more physical risk.</p>",
    hjelp=hjelp3("This is about the two kinds of climate risk in the Bank of England chart.",
                 "One risk comes from the climate changing, the other from the economy changing.",
                 "<p>Ask what a high-emission world experiences.</p>"),
)

janei(
    "coa-j09", tema=C,
    q="<p>Can monitoring, one of Ostrom's design principles, make free riding by coalition members visible?</p>",
    ja=True,
    felle="<p>Monitoring asks whether progress towards the rules is reported and assessed, which exposes members that shirk.</p>",
    kort="<p><b>Yes.</b> Monitoring makes shirking visible and sanctions make it costly. Reporting alone already gives incentives.</p>",
    full="<p>Free riding is enjoying the benefits of a coalition without observing its rules. Each member bears its own "
         "cost of complying while the benefits are shared, so signing up and shirking is tempting. Design changes "
         "that: monitoring makes shirking visible, sanctions make it costly and boundaries and membership rules decide "
         "who may use the label.</p>"
         "<p><b>Remember:</b> monitoring sees free riders, sanctions punish them.</p>",
    hjelp=hjelp3("This is about free riding and coalition design.",
                 "Schoenmaker and Schramade use Ostrom's design principles because a shared mission alone does not stop shirking.",
                 "<p>Ask what a member who shirks must hide.</p>"),
)

# ---- del III-stil
statisk(
    "coa-d01", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about Ostrom's design principles applied to coalitions.",
        "The six features are boundaries, membership rules, collective-choice arrangements, monitoring, sanctions and rewards and conflict resolution.",
        "<p>Ask what the panel does: check progress, punish, change rules or settle disputes.</p>",
    ),
    q="<p>A coalition sets up a quick, low-cost panel where members can settle disputes about how its rules apply. "
      "Which of Ostrom's design principles does this put into practice?</p>",
    alternativer=[
        R("Conflict-resolution mechanism"),
        F("Monitoring", "Monitoring asks whether progress towards the rules is reported and assessed."),
        F("Sanctions and rewards", "Sanctions punish violations and rewards honour compliance."),
        F("Collective-choice arrangements", "This lets those affected by the rules help change them."),
    ],
    kort="<p><b>Conflict-resolution mechanism.</b> It asks whether there are rapid, low-cost arenas to resolve conflicts.</p>",
    full="<p>Schoenmaker and Schramade apply Ostrom's (1990) design principles to coalitions: clearly defined "
         "boundaries, membership rules, collective-choice arrangements, monitoring, sanctions and rewards and a "
         "conflict-resolution mechanism. In Table 4.3, only WBCSD has even a partial conflict-resolution mechanism "
         "(crisis management).</p>"
         "<p><b>Remember:</b> disputes need a rapid, low-cost arena.</p>",
)

statisk(
    "coa-d02", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about the six motives for joining a coalition.",
        "Some motives come from the firm's own strategy, some from rivals and some from stakeholders outside the firm.",
        "<p>Ask who pushed the bank to join.</p>",
    ),
    q="<p>A bank joins a climate coalition after consumer groups and NGOs campaign against its fossil fuel lending. "
      "Which motive best explains this?</p>",
    alternativer=[
        R("Outside pressure"),
        F("Peer effect", "The peer effect is joining because rivals are already members."),
        F("Collective advocacy", "Collective advocacy is lobbying governments together."),
        F("Risk avoidance", "Risk avoidance is about the risk of stranded assets."),
    ],
    kort="<p><b>Outside pressure.</b> Consumers, investors and NGOs push the firm to align with the coalition.</p>",
    full="<p>The six motives are collective advocacy, reputation, peer effect, outside pressure, risk avoidance and "
         "collective engagement. Here the push comes from consumer groups and NGOs, which is outside pressure. The "
         "peer effect would need rivals that are already members. Reputation would need the bank to seek "
         "recognition as a leader.</p>"
         "<p><b>Remember:</b> stakeholders push: outside pressure; rivals join: peer effect.</p>",
)

statisk(
    "coa-d03", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about planning tools for long transitions in lecture 13.",
        "One tool starts from a fixed destination and works back to today. Another starts from today's trends and projects them forward.",
        "<p>Ask where the planners start.</p>",
    ),
    q="<p>A city wants a car-free centre by 2045. Planners first describe that end state, then work back to "
      "milestones and this year's first steps. This approach is:</p>",
    alternativer=[
        R("Backcasting"),
        F("Forecasting", "Forecasting extrapolates current trends forward instead of starting from the goal."),
        F("Stress-testing", "Stress-testing asks how a firm would fare in a drastic scenario."),
        F("Catastrophe modelling", "Catastrophe modelling estimates losses from natural disasters."),
    ],
    kort="<p><b>Backcasting.</b> It goes from a vision of the end point to pathways and then to concrete actions for now.</p>",
    full="<p>Backcasting plans «from long-term thinking to short-term action»: describe the vision for the end point, "
         "create pathways with stepping stones and formulate concrete actions for now. Forecasting does the "
         "opposite and extrapolates today's trends. The lecture's figure is adapted from Loorbach (2010).</p>"
         "<p><b>Remember:</b> backcasting starts from the goal.</p>",
)

statisk(
    "coa-d04", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about Table 4.3, Schoenmaker and Schramade's assessment of coalitions.",
        "The table gives each coalition a coverage share, an SF type and an answer on monitoring, sanctions and conflict resolution.",
        "<p>For each statement, check it against both coalitions.</p>",
    ),
    q="<p>In Table 4.3, which of these is true of WBCSD but not of the Equator Principles?</p>",
    alternativer=[
        R("Membership can end on non-adherence"),
        F("Members are required to report", "Both require reporting: Equator members must report and WBCSD reviews members' reports."),
        F("It covers more than a quarter of its sector", "The Equator Principles cover 30%; WBCSD covers 18.9%."),
        F("It is classified as SF 3.0", "Both sit at SF 1.0/2.0."),
    ],
    kort="<p><b>Membership can end on non-adherence.</b> WBCSD is the only coalition in the table that can expel members.</p>",
    full="<p>In Table 4.3, the Equator Principles Association checks that member banks report but does not verify the "
         "content. Sanctions are the members' own responsibility. WBCSD's council reviews members' "
         "sustainability reports and ends membership on non-adherence. It also has a partial conflict-resolution "
         "mechanism. Enforcement is the weak spot of most coalitions.</p>"
         "<p><b>Remember:</b> only WBCSD can expel.</p>",
)

statisk(
    "coa-d05", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about Table 3.1, the five players in sustainable finance.",
        "Each player has a horizon and mechanisms. One player has the strongest tools but a capped horizon.",
        "<p>For each statement, check the horizon and the tools against the right player.</p>",
    ),
    q="<p>Which statement correctly distinguishes government from investors in Table 3.1?</p>",
    alternativer=[
        R("Government's horizon is up to four years; investors' is short to long"),
        F("Investors' horizon is up to four years; government's is short to long", "This swaps the two horizons."),
        F("Investors lead through taxation and regulation", "Taxation and regulation are government's mechanisms."),
        F("Government's threats include marking to market", "Marking to market is an investor threat."),
    ],
    kort="<p><b>Government's horizon is up to four years; investors' is short to long.</b></p>",
    full="<p>Government has a strong leadership role through taxation and regulation, but it is the only player whose "
         "horizon is capped, at up to four years, while climate change plays out over decades. Investors work over "
         "the short to long term through investment and lending strategy and engagement. They face short-termism, a "
         "long investment chain and marking to market.</p>"
         "<p><b>Remember:</b> government has the strongest tools and the shortest horizon.</p>",
)

statisk(
    "coa-d06", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about Bill Gates's seven reasons why government policies matter.",
        "One reason is about barriers that are not prices: missing information, trained personnel or incentives.",
        "<p>Ask what is missing in the case: money, a price, a rule or know-how.</p>",
    ),
    q="<p>Households are slow to install heat pumps because they lack information and there are too few trained "
      "installers. The government funds training and clear product labels. Which of Gates's reasons fits best?</p>",
    alternativer=[
        R("Overcome non-market barriers"),
        F("Level the playing field", "This is about raising the carbon price. Prices are not the problem here."),
        F("Stay up to date", "This is about old government policy being the barrier."),
        F("Mind the investment gap", "This is about public financing for technologies still to be invented."),
    ],
    kort="<p><b>Overcome non-market barriers.</b> Gates names a lack of information, trained personnel or incentives.</p>",
    full="<p>Gates's seven reasons are: mind the investment gap, level the playing field, overcome non-market barriers, "
         "stay up to date, plan for a just transition, do the hard stuff too and work on technology, policy and "
         "markets at the same time. Missing information and trained personnel are non-market barriers: the price may "
         "be right, yet people still do not switch.</p>"
         "<p><b>Remember:</b> non-market barriers: information, people, incentives.</p>",
)
