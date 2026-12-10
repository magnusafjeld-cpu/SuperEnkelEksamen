# -*- coding: utf-8 -*-
"""Nye formuleringer FIE459, skribent 5: esg-priser (forelesning 9) og obligasjoner (forelesning 10).

   Skrevet 10. desember 2026 etter docs/fie459-eksempelstil-spek.md § 9. Samme begreper som
   før, spurt fra nye vinkler (definisjon til begrep, begrep til definisjon, kategori, skille,
   anvendelse, konsekvens, snudd ja/nei), så Flyt kan spørre om et begrep på en ny måte.
   Nye begreper der foilene eller tekstingen har noe eksaminerbart uten begrep: greenium,
   byggeklossene i porteføljestyring, impact investing (GIIN), gjeld og egenkapital som opsjoner
   (hun sa i timen at hun kan spørre om det), grønnvasking i bærekraftskoblede obligasjoner og
   ansvarlige investeringer på tvers av aktivaklasser. Begrepene står i _begrep_var5.json.

   id-er: esg-vj01 …, esg-vk01 …, esg-vd01 …, bnd-vj01 …, bnd-vk01 …, bnd-vd01 ….
   Ingen spørsmål har både «cash flow channel» og «cost of capital channel» som alternativer.
"""
from trening_lib import *  # noqa: F401,F403


# ======================================================================
# ESG-PRISER (forelesning 9)
# ======================================================================

# ---------------------------------------------------------------- APT

janei(
    "esg-vj01", tema="esg-priser",
    q="<p>Does the APT assume that market risk is the only systematic risk priced in expected returns?</p>",
    ja=False,
    felle="<p>One priced source of systematic risk, the market, is the CAPM. The APT opens up for several.</p>",
    kort="<p><b>No.</b> The APT allows several systematic risk factors, each with its own premium. A single "
         "market factor is the CAPM.</p>",
    full="<p>The CAPM has one systematic risk, market risk, measured by beta. The arbitrage pricing theory "
         "generalises this: expected return is the risk-free rate plus, for each systematic factor, the asset's "
         "sensitivity (β) times the factor premium (λ). The Fama-French and Carhart models are examples, with size, "
         "value and momentum as extra factors. Lecture 9.</p>"
         "<p><b>Remember:</b> CAPM one factor, APT many.</p>",
    hjelp=hjelp3("How the APT differs from the CAPM.",
                 "One model prices exposure to the market alone. The other sums over several undiversifiable factors.",
                 "<p>Ask which of the two models the question describes.</p>"),
)

statisk(
    "esg-vk01", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The arbitrage pricing theory compared with the CAPM.",
        "Both price only undiversifiable risk. They differ in how many sources of that risk they allow.",
        "<p>Count the risk sources in each model.</p>",
    ),
    q="<p>The arbitrage pricing theory differs from the CAPM in that it:</p>",
    alternativer=[
        R("Allows several systematic risk factors"),
        F("Also prices firm-specific risk", "Neither model pays a premium for risk that can be diversified away."),
        F("Drops the risk-free rate", "The APT still starts from the risk-free rate."),
        F("Assumes investors have green tastes", "Green tastes are the taste premium in Pástor, Stambaugh and Taylor, "
          "not part of the APT."),
    ],
    kort="<p><b>Several systematic factors.</b> Expected return is Rf plus β times λ summed over the factors.</p>",
    full="<p>In the CAPM, the market is the only systematic risk. The APT adds other systematic factors, such as "
         "size, value or momentum in the Fama-French and Carhart models. For each factor, β is the asset's "
         "sensitivity and λ the premium. Firm-specific risk still earns nothing, because it can be diversified away. "
         "Lecture 9.</p>"
         "<p><b>Remember:</b> the APT widens the number of factors, not the kind of risk that is paid.</p>",
)

statisk(
    "esg-vd01", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Which ESG risks could be a priced factor in the APT.",
        "Only undiversifiable risk earns a premium. A risk you can avoid by holding other firms is not systematic.",
        "<p>Ask for each risk whether a broad portfolio can get rid of it.</p>",
    ),
    q="<p>An analyst notes that child labour risk can be avoided by holding a broad portfolio without the firms "
      "involved, while climate change affects all firms to some degree. In APT terms, which risk is the better "
      "candidate for a priced factor?</p>",
    alternativer=[
        R("Climate change, because it is hard to diversify away"),
        F("Child labour, because it is firm-specific", "Firm-specific risk can be diversified away, so it earns "
          "no premium."),
        F("Both, because each is an ESG risk", "Being an ESG issue does not make a risk systematic."),
        F("Neither, because ESG risks are never priced", "The question is open. Hard-to-diversify ESG risks could be "
          "priced."),
    ],
    kort="<p><b>Climate change.</b> Every firm is exposed to it, only to different degrees, so it cannot be "
         "diversified away.</p>",
    full="<p>A factor in the APT must be systematic: you cannot get rid of it by diversifying. Social issues such as "
         "child labour or human rights abuse are tied to specific firms, so a portfolio can avoid them. Climate change "
         "touches all firms, with different severity, so it may act as a risk factor. The lecturer stressed that the "
         "debate is still open. Lecture 9.</p>"
         "<p><b>Remember:</b> diversifiable means no premium.</p>",
)

# ---------------------------------------------------------------- Amel-Zadeh og Serafeim (2018)

statisk(
    "esg-vk02", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Investors' beliefs about ESG and stock pricing in a global survey.",
        "The answers split into risk views (beta, risk premium) and mispricing views (alpha). One risk view was far "
        "more common than the rest.",
        "<p>Recall which answer nearly half the respondents chose.</p>",
    ),
    q="<p>In Amel-Zadeh and Serafeim's survey, the most common view was that companies with high ESG "
      "performance:</p>",
    alternativer=[
        R("Have a lower market beta"),
        F("Are overpriced, with lower alpha", "Few respondents held this mispricing view."),
        F("Have a higher market beta", "Only a small share expected more market risk."),
        F("Attract a negative risk premium", "A negative risk premium was a minority view."),
    ],
    kort="<p><b>A lower market beta.</b> Most often, investors saw high-ESG firms as less exposed to market risk.</p>",
    full="<p>The survey asked how ESG performance relates to investment properties. The most frequent answer was a "
         "lower market beta, a risk view that does not need ESG to be a factor. Others thought high-ESG firms earn a "
         "positive risk premium not captured by beta, or are underpriced (higher alpha). About a quarter thought ESG "
         "information does not affect investment properties, close to the efficient market view. Lecture 9.</p>"
         "<p><b>Remember:</b> the top answer was less market risk.</p>",
)

janei(
    "esg-vj02", tema="esg-priser",
    q="<p>Did most respondents in Amel-Zadeh and Serafeim's survey believe ESG information leaves investment "
      "properties unaffected?</p>",
    ja=False,
    felle="<p>That answer was a minority view, held by roughly a quarter of the respondents.</p>",
    kort="<p><b>No.</b> Most respondents expected ESG to matter, through lower beta, a risk premium or "
         "mispricing.</p>",
    full="<p>Roughly a quarter answered that ESG information does not affect investment properties. The lecturer "
         "linked that to the efficient market hypothesis: if ESG matters, it is already in the price. Under the "
         "adaptive markets hypothesis, only some investors use the information yet, so prices may not fully reflect "
         "it. The most common answer was a lower market beta. Lecture 9.</p>"
         "<p><b>Remember:</b> most investors in the survey thought ESG matters for prices.</p>",
    hjelp=hjelp3("The investor survey on ESG and stock pricing.",
                 "Respondents chose between risk views, mispricing views and a no-effect view.",
                 "<p>Ask whether the no-effect view was the majority or a minority.</p>"),
)

statisk(
    "esg-vd02", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Risk views versus mispricing views of ESG in the investor survey.",
        "A risk view says ESG changes exposure or earns a premium for bearing risk. A mispricing view says the "
        "market has not priced ESG correctly, which shows up in alpha.",
        "<p>Ask whether the investor's reason is about risk or about prices being wrong.</p>",
    ),
    q="<p>A respondent thinks the market overlooks firms' ESG strengths when setting prices. In the survey's "
      "categories, this respondent believes high-ESG companies:</p>",
    alternativer=[
        R("Are underpriced, with higher alpha"),
        F("Attract a positive risk premium", "A risk premium pays for bearing risk, which the respondent rules out."),
        F("Have a higher market beta", "Higher beta means more market risk, which the respondent rules out."),
        F("Are unaffected by ESG information", "The respondent expects higher returns from ESG."),
    ],
    kort="<p><b>Underpriced, higher alpha.</b> Extra return without extra risk is a mispricing view.</p>",
    full="<p>The survey's answers fall into two groups. Risk: high-ESG firms have a lower or higher beta, or earn a "
         "positive or negative premium not captured by beta. Mispricing: high-ESG firms are underpriced (α &gt; 0) or "
         "overpriced (α &lt; 0). A belief that the market has not priced ESG strengths is a mispricing view, so the "
         "expected excess return shows up as positive alpha. Lecture 9.</p>"
         "<p><b>Remember:</b> not yet priced means alpha, not risk.</p>",
)

# ---------------------------------------------------------------- CAPM og alfa

janei(
    "esg-vj03", tema="esg-priser",
    q="<p>Does an asset that lies below the security market line have a negative alpha?</p>",
    ja=True,
    felle="<p>Below the line, the expected return is too low for the beta. That gap is the alpha and it is "
          "negative.</p>",
    kort="<p><b>Yes.</b> Below the SML, expected return is too low for the risk, so α &lt; 0 and the asset is "
         "overpriced.</p>",
    full="<p>The SML gives the expected return the CAPM requires for each beta. An asset below it offers less than "
         "that: its alpha is negative and it is overpriced. Investors sell it, the price falls and the expected "
         "return rises back to the line. Read α &lt; 0 as overpriced; the slide's formula has the sign of α the wrong "
         "way. Lecture 9.</p>"
         "<p><b>Remember:</b> below the line, negative alpha.</p>",
    hjelp=hjelp3("Alpha and the security market line in the CAPM.",
                 "Alpha is the gap between an asset's expected return and the return the SML requires for its beta.",
                 "<p>Ask whether the asset offers more or less than the line requires.</p>"),
)

statisk(
    "esg-vk03", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "What beta measures in the CAPM.",
        "Diversification removes idiosyncratic risk. What is left is exposure to the market portfolio.",
        "<p>Ask which risk remains in a well-diversified portfolio.</p>",
    ),
    q="<p>In the CAPM, beta measures an asset's:</p>",
    alternativer=[
        R("Exposure to market risk"),
        F("Firm-specific risk", "Firm-specific (idiosyncratic) risk is what diversification removes."),
        F("Distance from the security market line", "The distance from the line is alpha."),
        F("Premium for ESG risk", "The CAPM has no separate ESG premium."),
    ],
    kort="<p><b>Exposure to market risk.</b> Beta is the systematic risk of the asset relative to the market "
         "portfolio.</p>",
    full="<p>In the CAPM, expected return is Rf + β(E(Rm) − Rf). Beta measures how risky the asset is compared with "
         "the market portfolio, which is the only systematic risk in the model. Idiosyncratic risk can be "
         "diversified away and earns nothing. Alpha is something else: the gap between expected return and the SML. "
         "Lecture 9.</p>"
         "<p><b>Remember:</b> beta is market exposure, alpha is mispricing.</p>",
)

statisk(
    "esg-vk04", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Why asset pricing models matter for investment decisions.",
        "An NPV discounts a project's cash flows. Asset pricing models supply one of the two inputs.",
        "<p>Separate the numerator of an NPV from its denominator.</p>",
    ),
    q="<p>For a firm's investment decisions, asset pricing models provide:</p>",
    alternativer=[
        R("The discount rate for the project's NPV"),
        F("The project's expected cash flows", "Cash flows come from the forecast, not from the pricing model."),
        F("The firm's ESG score", "ESG scores come from rating providers."),
        F("The project's tax rate", "Tax rates are set by the tax system."),
    ],
    kort="<p><b>The discount rate.</b> The model gives the cost of capital used to discount the project's cash "
         "flows.</p>",
    full="<p>Asset pricing models help in two kinds of decisions. Investment decisions: they give the discount rate, "
         "the cost of capital, for a project's NPV. Financing and valuation: they give the expected return used to "
         "discount future dividends and price a share. The CAPM and the APT are the two models in the lecture. "
         "Lecture 9.</p>"
         "<p><b>Remember:</b> pricing models give the rate, forecasts give the cash flows.</p>",
)

# ---------------------------------------------------------------- Cohen, Gurun og Nguyen (2020)

janei(
    "esg-vj04", tema="esg-priser",
    q="<p>Do Cohen, Gurun and Nguyen find that firms with high ESG scores produce most of the high-quality green "
      "patents?</p>",
    ja=False,
    felle="<p>The paper's point is a disconnect: the firms behind much green innovation score low on ESG.</p>",
    kort="<p><b>No.</b> Low-ESG firms, often excluded from ESG funds, produce more and better green patents.</p>",
    full="<p>Cohen, Gurun and Nguyen (2020), “The ESG-Innovation Disconnect”, find that firms with low ESG scores, "
         "often excluded from ESG funds, are key green innovators: they produce more and higher-quality green "
         "patents. That is the disconnect. It questions blanket exclusion, which may cut capital from the firms doing "
         "the most green innovation. Lecture 9, under “Divestment: does it work?”.</p>"
         "<p><b>Remember:</b> low ESG score, high green innovation.</p>",
    hjelp=hjelp3("The ESG-innovation disconnect.",
                 "The paper compares ESG scores with green patenting.",
                 "<p>Recall which firms the title says are disconnected from their ESG scores.</p>"),
)

statisk(
    "esg-vk05", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "How Cohen, Gurun and Nguyen measure green innovation.",
        "The study looks at an output of research and development that can be counted and rated for quality.",
        "<p>Ask what an innovator files to protect a new technology.</p>",
    ),
    q="<p>Cohen, Gurun and Nguyen measure firms' green innovation using:</p>",
    alternativer=[
        R("Patents"),
        F("ESG ratings", "ESG ratings are what the paper compares innovation with."),
        F("Green bond issuance", "Green bonds are the topic of Flammer (2021)."),
        F("Carbon emission cuts", "Emissions are an outcome, not the paper's innovation measure."),
    ],
    kort="<p><b>Patents.</b> They count and rate green patents and find that low-ESG energy firms produce many "
         "of them.</p>",
    full="<p>The paper measures green innovation through patents: how many green patents a firm files and how good "
         "they are. Comparing that with ESG scores shows a disconnect: oil, gas and energy firms with low scores are "
         "among the key green innovators. The other studies in the lecture use other data: a survey (Amel-Zadeh and "
         "Serafeim), green bond announcements (Flammer) and a theory model (Gollier and Pouget). Lecture 9.</p>"
         "<p><b>Remember:</b> the disconnect is between scores and patents.</p>",
)

statisk(
    "esg-vd03", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "What the ESG-innovation disconnect means for divestment.",
        "If low-score firms do much of the green innovation, cutting their capital may slow it. The paper points "
        "to another kind of incentive.",
        "<p>Ask which approach keeps capital flowing to firms that innovate.</p>",
    ),
    q="<p>A fund plans to exclude every firm with a low ESG score. In light of Cohen, Gurun and Nguyen (2020), "
      "which approach may serve green innovation better?</p>",
    alternativer=[
        R("Reward-based incentives for innovating firms"),
        F("Excluding a wider set of sectors", "Wider exclusion cuts even more capital from low-score innovators."),
        F("Selling to raise polluters' cost of capital", "That is voting with your feet, the logic of exclusion."),
        F("Relying more on broad ESG scores", "Broad scores are what miss the green innovators."),
    ],
    kort="<p><b>Reward-based incentives.</b> Blanket exclusion may punish the firms producing the most green "
         "patents.</p>",
    full="<p>Cohen, Gurun and Nguyen find that oil, gas and energy firms with low ESG scores produce more and "
         "higher-quality green patents. Excluding them on scores may cut capital from the firms that do the most "
         "green innovation. The paper suggests reward-based incentives may work better. It sits next to Gollier and "
         "Pouget's washing machine in the case against blanket divestment. Lecture 9.</p>"
         "<p><b>Remember:</b> reward innovation instead of excluding on scores.</p>",
)

# ---------------------------------------------------------------- kontantstrømkanalen

janei(
    "esg-vj05", tema="esg-priser",
    q="<p>Can a flood that leaves a firm's plant permanently unusable reduce firm value through the cash flow "
      "channel?</p>",
    ja=True,
    felle="<p>A plant that can no longer be used stops producing the cash flows it was valued for.</p>",
    kort="<p><b>Yes.</b> The plant becomes a stranded asset through physical risk and lost cash flows cut firm "
         "value.</p>",
    full="<p>The cash flow channel runs through revenues, costs (including litigation), capital expenditures and "
         "stranded assets. A stranded asset has lost its value though it still exists. Physical risk can strand an "
         "asset, as with a flooded plant. Transition risk can too, as with a coal plant closed early by new policy. "
         "Either way the expected free cash flows fall. Lecture 9.</p>"
         "<p><b>Remember:</b> flooded or banned, a stranded asset hits cash flows.</p>",
    hjelp=hjelp3("How physical climate risk reaches firm value.",
                 "The cash flow channel includes revenues, costs, capital expenditures and assets that lose their value.",
                 "<p>Ask what happens to the plant's future cash flows.</p>"),
)

statisk(
    "esg-vk06", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The meaning of a stranded asset.",
        "An asset can stay on site and still lose its economic value, for example after new rules or damage.",
        "<p>Ask what has happened to the asset's ability to earn money.</p>",
    ),
    q="<p>A stranded asset is best described as an asset that:</p>",
    alternativer=[
        R("Has lost its value though it still exists"),
        F("Is held off the balance sheet", "Off-balance-sheet items are an accounting matter, not stranding."),
        F("Earns a taste premium from investors", "The taste premium is about investors' green preferences."),
        F("Has been sold to a private buyer", "Selling polluting assets to private firms is a different issue."),
    ],
    kort="<p><b>Lost its value though it still exists.</b> The firm can no longer use it as planned.</p>",
    full="<p>The lecturer defined a stranded asset as an asset the firm owns that has lost its value even though it "
         "is still there. A coal plant expected to run 40 years but shut after 20 by new policy is stranded by "
         "transition risk. A flooded plant is stranded by physical risk. Stranded assets are one of the four items in "
         "the cash flow channel. Lecture 9.</p>"
         "<p><b>Remember:</b> still there, no longer worth what it was.</p>",
)

statisk(
    "esg-vk07", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The two kinds of climate risk that can strand an asset.",
        "One kind is damage from the climate itself. The other comes from the shift to a low-carbon economy.",
        "<p>Name the risk that comes from policy and regulation.</p>",
    ),
    q="<p>Stranded assets can arise from physical risk and from:</p>",
    alternativer=[
        R("Transition risk"),
        F("Liquidity risk", "Liquidity risk is about how easily an asset can be traded."),
        F("Credit migration risk", "Credit migration risk is a rating change on a bond."),
        F("Idiosyncratic risk", "Idiosyncratic risk is firm-specific noise that diversification removes."),
    ],
    kort="<p><b>Transition risk.</b> Policy changes can shut assets early, as physical damage can.</p>",
    full="<p>Physical risk: extreme weather damages or destroys assets, such as a flooded plant. Transition risk: "
         "the move to a low-carbon economy changes policy, technology or demand, so that a coal plant must close "
         "years before the end of its life. Both make assets stranded and cut the firm's expected free cash flows. "
         "Lecture 9.</p>"
         "<p><b>Remember:</b> physical damage or transition policy.</p>",
)

statisk(
    "esg-vd04", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Where consumer demand for green products enters firm value.",
        "In a DCF, some ESG effects change what the firm earns, others the rate used to discount it.",
        "<p>Follow the money from the customer to the valuation.</p>",
    ),
    q="<p>Customers start paying more for a firm's green products, which lifts its revenues and margins. Which part "
      "of the firm's valuation does this change?</p>",
    alternativer=[
        R("Expected free cash flows"),
        F("The firm's market beta", "Beta is exposure to market risk, not the level of sales."),
        F("The risk-free rate", "The risk-free rate is the same for all firms."),
        F("Investors' taste premium", "The taste premium comes from investors' demand for green shares, not "
          "customers' demand for products."),
    ],
    kort="<p><b>Expected free cash flows.</b> Higher revenues and margins mean more cash, the cash flow "
         "channel.</p>",
    full="<p>In a DCF, value is free cash flow discounted at the cost of capital. Green products that customers pay "
         "more for raise revenues and gross margin, which signals pricing power. That runs through the cash flow "
         "channel. Pástor, Stambaugh and Taylor use the same idea: stronger consumer demand for green products raises "
         "green firms' profits and so their prices. Lecture 9.</p>"
         "<p><b>Remember:</b> customers change cash flows, investors change the discount rate.</p>",
)

# ---------------------------------------------------------------- kapitalkostnadskanalen

janei(
    "esg-vj06", tema="esg-priser",
    q="<p>Do Sharfman and Fernando find that firms with better environmental risk management shift from debt "
      "towards equity financing?</p>",
    ja=False,
    felle="<p>The direction is the other way: the lower cost of capital lets them carry more debt.</p>",
    kort="<p><b>No.</b> They shift from equity to debt and gain larger tax benefits from the extra debt.</p>",
    full="<p>Sharfman and Fernando (2008) find that firms with better environmental risk management have a lower cost "
         "of capital, shift from equity to debt financing and get higher tax benefits because they can add more "
         "debt. It is one of four studies on the cost of capital channel, with El Ghoul et al. (2011), Dhaliwal et "
         "al. (2011) and Cheng, Ioannou and Serafeim (2014). Lecture 9.</p>"
         "<p><b>Remember:</b> better environmental risk management, more debt.</p>",
    hjelp=hjelp3("Environmental risk management and financing choices.",
                 "A lower cost of capital and a lower risk profile change how much debt a firm can carry.",
                 "<p>Ask which way the financing mix moves when risk falls.</p>"),
)

janei(
    "esg-vj07", tema="esg-priser",
    q="<p>Do El Ghoul and co-authors find a lower implied cost of capital for firms with better CSR scores?</p>",
    ja=True,
    felle="<p>This study is one of the pieces of evidence for the cost of capital channel and it points to a lower "
          "cost.</p>",
    kort="<p><b>Yes.</b> Better CSR scores go with a lower implied cost of capital (El Ghoul et al., 2011).</p>",
    full="<p>The evidence on the cost of capital channel points one way: better CSR scores, lower implied cost of "
         "capital (El Ghoul, Guedhami, Kwok and Mishra, 2011); lower cost after starting CSR disclosure (Dhaliwal et "
         "al., 2011); better access to finance (Cheng, Ioannou and Serafeim, 2014). Still, the lecturer advised "
         "against adjusting the WACC in a valuation, since there is no consensus. Lecture 9.</p>"
         "<p><b>Remember:</b> the studies say lower, the lecturer says do not adjust the WACC.</p>",
    hjelp=hjelp3("Evidence on CSR and the cost of capital.",
                 "Several studies compare firms' CSR with how much investors require from them.",
                 "<p>Recall the direction the cost of capital studies found.</p>"),
)

statisk(
    "esg-vk08", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The cost of capital seen from the investor's side.",
        "What the firm pays for its capital is what investors expect to earn on it.",
        "<p>Translate a lower cost for the firm into the investor's return.</p>",
    ),
    q="<p>If good ESG performance lowers a firm's cost of capital, investors in that firm should expect:</p>",
    alternativer=[
        R("A lower expected return"),
        F("A higher realised return every year", "A lower cost of capital means investors require less, not more."),
        F("A larger dividend payout", "Dividend payout is not what the cost of capital measures."),
        F("More exposure to market risk", "A lower cost of capital fits lower risk, not more."),
    ],
    kort="<p><b>A lower expected return.</b> The firm's cost of capital is the investors' expected return.</p>",
    full="<p>The lecturer stressed that the cost of capital and the investor's return are the same thing seen from "
         "two sides. If ESG lowers the cost of capital, investors expect lower returns from ESG firms. That is the "
         "puzzle behind Pástor, Stambaugh and Taylor: how can green stocks then beat the market? The answer is that "
         "realised and expected returns differ. Lecture 9.</p>"
         "<p><b>Remember:</b> cheaper capital for the firm, lower expected return for the investor.</p>",
)

statisk(
    "esg-vd05", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Where an ESG effect on investors' required return enters a DCF.",
        "A DCF has cash flow lines and a discount rate. Required returns belong to one of them.",
        "<p>Ask whether the change is in what the firm earns or in what investors demand.</p>",
    ),
    q="<p>An analyst expects lenders and shareholders to accept a lower return from a firm because of its superior "
      "CSR performance. In a DCF, which input would this change?</p>",
    alternativer=[
        R("The discount rate"),
        F("Capital expenditures", "Capex is investment spending, a cash flow line."),
        F("Revenue growth", "Revenue growth is about sales, a cash flow line."),
        F("The tax payments", "Taxes are a cash flow line."),
    ],
    kort="<p><b>The discount rate.</b> A lower required return is a lower cost of capital, the WACC.</p>",
    full="<p>ESG can reach firm value through the cash flows or through the cost of capital. Investors who accept a "
         "lower return lower the WACC, the rate used to discount the cash flows. The evidence (El Ghoul et al., "
         "Dhaliwal et al., Cheng, Ioannou and Serafeim) points that way. In practice the lecturer advised putting ESG "
         "into the cash flows and leaving the WACC alone, since there is no consensus. Lecture 9.</p>"
         "<p><b>Remember:</b> required return is the discount rate.</p>",
)

# ---------------------------------------------------------------- forventet mot realisert avkastning

janei(
    "esg-vj08", tema="esg-priser",
    q="<p>If green stocks have beaten brown stocks over the past decade, does that show green stocks have higher "
      "expected returns?</p>",
    ja=False,
    felle="<p>A high past return can come from a surprise, such as a repricing, not from a high expected return.</p>",
    kort="<p><b>No.</b> Realised return is expected return plus a surprise. The outperformance came from "
         "surprises.</p>",
    full="<p>Green assets should have lower expected returns, because of the taste premium and because they hedge "
         "climate risk. They can still have higher realised returns when demand shifts unexpectedly towards green. "
         "The repricing raises today's price, which lowers future expected returns. So high past returns say little "
         "about expected returns. This is the key distinction of lecture 9 and part 5 of the group project.</p>"
         "<p><b>Remember:</b> high past returns are not high expected returns.</p>",
    hjelp=hjelp3("Expected versus realised returns.",
                 "Realised return is expected return plus an unexpected part.",
                 "<p>Ask what could have produced the past outperformance.</p>"),
)

statisk(
    "esg-vk09", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "How a realised return breaks down.",
        "Investors price an asset on what they expect. What actually happens can differ.",
        "<p>Name what is added to the expected return to get the actual one.</p>",
    ),
    q="<p>A stock's realised return equals its expected return plus:</p>",
    alternativer=[
        R("An unanticipated shock"),
        F("The risk-free rate", "The risk-free rate is already inside the expected return."),
        F("The taste premium", "The taste premium lowers expected returns; it is not the gap between expected and "
          "realised."),
        F("The factor premium λ", "λ is the premium on a factor in the APT, part of the expected return."),
    ],
    kort="<p><b>An unanticipated shock.</b> The surprise is what separates what you got from what you "
         "expected.</p>",
    full="<p>Realised return = expected return + surprise. Pástor, Stambaugh and Taylor use this to explain green "
         "returns: green stocks beat brown because climate concerns strengthened unexpectedly. Purging those shocks "
         "from the realised return gives an estimate of the expected return, which was essentially flat for green "
         "minus brown. Lecture 9.</p>"
         "<p><b>Remember:</b> realised = expected + surprise.</p>",
)

statisk(
    "esg-vk10", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The two ways green demand can shift.",
        "Demand can shift on the investor side or on the product side. Either can make green stocks outperform.",
        "<p>Find the shift that works through the firms' profits.</p>",
    ),
    q="<p>Besides investors wanting more green assets, which shift can make green stocks outperform?</p>",
    alternativer=[
        R("Stronger consumer demand for green products"),
        F("A rise in green firms' market beta", "A higher beta is more risk, not a demand shift."),
        F("Lower dividends paid by brown firms", "Brown dividend policy is not one of the two shifts."),
        F("A fall in the risk-free rate", "The risk-free rate affects all assets, green and brown."),
    ],
    kort="<p><b>Consumer demand for green products.</b> It raises green firms' profits and so their stock "
         "prices.</p>",
    full="<p>Pástor, Stambaugh and Taylor name two shifts. Investors' demand for green assets can rise and push up "
         "their prices directly. Consumers' demand for green products can strengthen, for example because of "
         "regulation, which raises green firms' profits and stock prices. Weaker demand for brown assets or products "
         "works the same way. Eventually a correction happens. Lecture 9.</p>"
         "<p><b>Remember:</b> investor demand or consumer demand.</p>",
)

statisk(
    "esg-vd06", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "What a repricing does to future expected returns.",
        "Expected return depends on the price you pay for given cash flows.",
        "<p>Ask what happens to the return per krone invested when the price jumps but the cash flows stay.</p>",
    ),
    q="<p>Climate concerns rise unexpectedly and a green stock's price jumps, while its expected cash flows stay the "
      "same. For an investor buying after the jump, the expected return is now:</p>",
    alternativer=[
        R("Lower than before the jump"),
        F("Higher, since the stock has momentum", "Momentum is not in the argument. The same cash flows now cost "
          "more."),
        F("Unchanged, since the cash flows are unchanged", "Paying more for the same cash flows changes the return."),
        F("Equal to the return earned during the jump", "That return was a one-off surprise."),
    ],
    kort="<p><b>Lower.</b> The same cash flows now cost more, so the expected return falls.</p>",
    full="<p>The jump gives existing holders a high realised return. But it also raises the price of the same cash "
         "flows, so a new buyer gets a lower expected return. This is why green outperformance does not make green a "
         "free lunch and why the lecturer asked in the group project whether the sustainability story is already "
         "priced. Lecture 9.</p>"
         "<p><b>Remember:</b> high realised return today, lower expected return tomorrow.</p>",
)

# ---------------------------------------------------------------- green-minus-brown

janei(
    "esg-vj09", tema="esg-priser",
    q="<p>Do Pástor, Stambaugh and Taylor estimate green stocks' expected return by removing unanticipated shocks "
      "from realised returns?</p>",
    ja=True,
    felle="<p>Removing the surprises from what actually happened is exactly how they get an ex-post estimate of what "
          "was expected.</p>",
    kort="<p><b>Yes.</b> They purge unanticipated shocks to climate concerns from the average realised return.</p>",
    full="<p>The green-minus-brown portfolio had a high realised return. To find what was expected, the authors "
         "computed an ex-post estimate of its expected return by purging unanticipated shocks to climate concerns "
         "from the average realised return. The lecturer described it as tracking climate-related news and attention "
         "and removing its effect. Lecture 9.</p>"
         "<p><b>Remember:</b> realised minus surprises gives an estimate of expected.</p>",
    hjelp=hjelp3("The method in “Dissecting green returns”.",
                 "Realised return is expected return plus a surprise. The authors want the first part.",
                 "<p>Ask how you get the expected part if you know the surprises.</p>"),
)

janei(
    "esg-vj10", tema="esg-priser",
    q="<p>Did the green-minus-brown portfolio in Pástor, Stambaugh and Taylor have a lower Sharpe ratio than the "
      "stock market?</p>",
    ja=False,
    felle="<p>Its monthly Sharpe ratio was 0.33, above the market's 0.30 in the same bull market.</p>",
    kort="<p><b>No.</b> Its Sharpe ratio was higher than the market's, which is what made the result puzzling.</p>",
    full="<p>The green-minus-brown portfolio had a cumulative realised return difference of 174% and a monthly "
         "Sharpe ratio, (Ri − Rf)/σi, of 0.33, larger than the stock market's 0.30 in the same bull market. That "
         "clashed with the evidence that green firms have a lower cost of capital. The paper resolves it with "
         "unexpected shifts in climate concerns. Lecture 9.</p>"
         "<p><b>Remember:</b> green beat brown and the market on Sharpe, by surprise.</p>",
    hjelp=hjelp3("How well the green-minus-brown portfolio did.",
                 "The Sharpe ratio is excess return per unit of volatility.",
                 "<p>Recall whether green outperformance was weak or strong in that period.</p>"),
)

statisk(
    "esg-vk11", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "What a green-minus-brown portfolio is.",
        "The name says what is held long and what is held short.",
        "<p>Read the name as a difference between two returns.</p>",
    ),
    q="<p>A green-minus-brown portfolio measures:</p>",
    alternativer=[
        R("How green stocks do relative to brown stocks"),
        F("How green bonds do relative to green stocks", "Bonds are not part of the portfolio."),
        F("The gap in ESG ratings between sectors", "It is a return difference, not a rating difference."),
        F("The cost of capital of brown firms alone", "It compares two groups of stocks."),
    ],
    kort="<p><b>Green relative to brown.</b> It is long green stocks and short brown stocks.</p>",
    full="<p>The green-minus-brown (GMB) portfolio returns the difference between green and brown stocks. Pástor, "
         "Stambaugh and Taylor found a cumulative realised difference of 174% in recent years. Once unexpected "
         "climate-concern shocks are removed, the counterfactual GMB is essentially flat. Lecture 9.</p>"
         "<p><b>Remember:</b> GMB = green return minus brown return.</p>",
)

statisk(
    "esg-vd07", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Reading the green-minus-brown evidence correctly.",
        "A strong realised return can come from expected return or from a surprise. The paper separates the two.",
        "<p>Ask what the counterfactual says about the expected part.</p>",
    ),
    q="<p>A fund manager points to green stocks' strong cumulative outperformance of brown as proof that green "
      "investing earns a premium. Based on Pástor, Stambaugh and Taylor, the best reply is that:</p>",
    alternativer=[
        R("Realised outperformance is not a higher expected return"),
        F("Green stocks carry more market risk", "The paper argues green assets are a better hedge, so safer."),
        F("The gain came from higher green dividends", "Dividends are not the paper's explanation."),
        F("Brown stocks were overpriced by design", "The paper explains the gap with surprises, not with brown "
          "mispricing."),
    ],
    kort="<p><b>Realised is not expected.</b> Without the climate-concern surprises, green and brown did about the "
         "same.</p>",
    full="<p>The outperformance was real but came from unexpected shifts in climate concerns. Purged of those shocks, "
         "the counterfactual green-minus-brown return is essentially flat. Green assets should in fact have lower "
         "expected returns, because of the taste premium and their value as a climate hedge. Past outperformance is "
         "therefore no evidence of a premium. Lecture 9.</p>"
         "<p><b>Remember:</b> a surprise is not a premium.</p>",
)

# ---------------------------------------------------------------- investormål (Schoenmaker og Schramade)

janei(
    "esg-vj11", tema="esg-priser",
    q="<p>In Schoenmaker and Schramade's objectives, does exclusionary screening maximise social-environmental value "
      "subject to a minimum financial value?</p>",
    ja=False,
    felle="<p>That objective puts social-environmental value first. Screening still puts financial value first.</p>",
    kort="<p><b>No.</b> Screening maximises financial value subject to a minimum social-environmental value. The "
         "reverse is impact investing.</p>",
    full="<p>The four objectives: Max FV (risk/return optimisation); Max FV subject to a minimum SEV (exclusionary "
         "screening, SF 1.0); Max IV = FV + SEV (ESG integration, SF 2.0); Max SEV subject to a minimum FV (impact "
         "investing, SF 3.0). Screening and impact investing are mirror images: what is the goal in one is the "
         "constraint in the other. Lecture 9.</p>"
         "<p><b>Remember:</b> screening keeps money as the goal.</p>",
    hjelp=hjelp3("Schoenmaker and Schramade's four portfolio objectives.",
                 "Each strategy maximises one thing and may set a floor on another. Check which is which.",
                 "<p>Ask what an investor who screens out firms is still trying to maximise.</p>"),
)

janei(
    "esg-vj12", tema="esg-priser",
    q="<p>Can an investor who maximises integrated value under SF 2.0 accept a portfolio that underperforms the "
      "market financially?</p>",
    ja=True,
    felle="<p>Under SF 2.0, financial value is one term in the sum, not the whole goal.</p>",
    kort="<p><b>Yes.</b> Integrated value adds financial and social-environmental value, so lower financial return "
         "can be fine.</p>",
    full="<p>SF 2.0 maximises IV = FV + SEV, the ESG integration objective. Financial value is no longer the only "
         "goal, so a portfolio with more social and environmental value can be preferred even if it earns less. The "
         "lecturer told the groups it is equally fine to expect underperformance if that follows from their chosen "
         "objective. Lecture 9.</p>"
         "<p><b>Remember:</b> SF 2.0 trades some money for integrated value.</p>",
    hjelp=hjelp3("What integrated value means for financial returns.",
                 "Integrated value is the sum of financial and social-environmental value.",
                 "<p>Ask whether a lower financial term can be made up by the other term.</p>"),
)

statisk(
    "esg-vk12", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Matching Schoenmaker and Schramade's objectives to the SF typology.",
        "The ladder runs from finance as usual through the three SF stages, as social and environmental value "
        "gains weight.",
        "<p>Ask how much weight social and environmental value gets in pure risk/return optimisation.</p>",
    ),
    q="<p>Risk/return optimisation in Schoenmaker and Schramade's portfolio objectives corresponds to:</p>",
    alternativer=[
        R("Finance as usual"),
        F("SF 1.0", "SF 1.0 is exclusionary screening: financial value with a social-environmental floor."),
        F("SF 2.0", "SF 2.0 is ESG integration: integrated value."),
        F("SF 3.0", "SF 3.0 is impact investing: social-environmental value first."),
    ],
    kort="<p><b>Finance as usual.</b> It maximises financial value alone, with no social-environmental term.</p>",
    full="<p>Max FV is risk/return optimisation, finance as usual. Max FV subject to a minimum SEV is exclusionary "
         "screening (SF 1.0). Max IV = FV + SEV is ESG integration (SF 2.0). Max SEV subject to a minimum FV is "
         "impact investing (SF 3.0). It is the chapter 1 typology applied to a portfolio. Lecture 9.</p>"
         "<p><b>Remember:</b> Max FV alone is finance as usual.</p>",
)

statisk(
    "esg-vk13", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The symbols in Schoenmaker and Schramade's portfolio objectives.",
        "FV and SEV are the two parts. A third symbol is their sum.",
        "<p>Ask what you call financial and social-environmental value added together.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's portfolio objectives, IV stands for:</p>",
    alternativer=[
        R("Integrated value"),
        F("Impact value", "Impact investing maximises SEV, not a quantity called impact value."),
        F("Investment value", "The framework does not use a separate investment value."),
        F("Intrinsic value", "Intrinsic value is the DCF value of a firm, not the objective's sum."),
    ],
    kort="<p><b>Integrated value.</b> IV = FV + SEV, maximised by ESG integration.</p>",
    full="<p>FV is financial value, SEV social-environmental value and IV integrated value, their sum. ESG "
         "integration maximises IV, which matches SF 2.0 and its I = F + S + E. Screening and impact investing set "
         "one of the two parts as a constraint instead. Lecture 9.</p>"
         "<p><b>Remember:</b> IV = FV + SEV.</p>",
)

statisk(
    "esg-vd08", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Writing an investor's goal as one of Schoenmaker and Schramade's objectives.",
        "Find what the investor maximises and what only has to clear a floor.",
        "<p>Put the goal after “Max” and the floor after “subject to”.</p>",
    ),
    q="<p>A foundation wants its portfolio to cut as much carbon as possible and accepts any portfolio that still "
      "earns at least inflation. Which objective describes it?</p>",
    alternativer=[
        R("Max SEV subject to a minimum FV"),
        F("Max FV subject to a minimum SEV", "Here money is the goal and impact the floor, the reverse of the "
          "foundation."),
        F("Max IV = FV + SEV", "The foundation does not weigh money and impact equally; money is only a floor."),
        F("Max FV", "The foundation does not maximise financial value."),
    ],
    kort="<p><b>Max SEV subject to a minimum FV.</b> Impact is the goal, a minimum return the constraint.</p>",
    full="<p>The foundation maximises social-environmental value (carbon cut) and treats financial value as a floor "
         "(at least inflation). That is impact investing, SF 3.0. Exclusionary screening is the mirror image: Max FV "
         "subject to a minimum SEV. ESG integration maximises the sum. Lecture 9.</p>"
         "<p><b>Remember:</b> what is maximised is the goal, the floor is the constraint.</p>",
)

# ---------------------------------------------------------------- er ESG en faktor

statisk(
    "esg-vk14", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Research Affiliates' long-short ESG strategies in Europe.",
        "They formed long-short portfolios on ESG and on each of E, S and G and tested the average returns.",
        "<p>Recall whether any of the results passed a significance test.</p>",
    ),
    q="<p>Research Affiliates' long-short ESG strategy in Europe earned an average return that was:</p>",
    alternativer=[
        R("Not statistically significant"),
        F("Significantly positive", "None of the long-short strategies was significant."),
        F("Significantly negative", "None of the long-short strategies was significant."),
        F("Higher than the market's Sharpe ratio", "That comparison is from the green-minus-brown study."),
    ],
    kort="<p><b>Not significant.</b> The ESG long-short return was about zero and E, S and G were not significant "
         "either.</p>",
    full="<p>Research Affiliates tested long-short strategies in Europe from July 2009 to June 2020: ESG −0.1% a "
         "year, environmental 2.2%, social −0.9%, governance −1.9%. None was statistically significant. With mixed "
         "academic evidence and no agreed risk-based or behavioural explanation, ESG does not clearly pass as a "
         "factor. The debate is still open. Lecture 9.</p>"
         "<p><b>Remember:</b> no significant ESG premium.</p>",
)

statisk(
    "esg-vk15", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Why ESG fails one of Research Affiliates' factor tests.",
        "The three tests are a deep literature, robustness across definitions and robustness across geographies.",
        "<p>Ask what goes wrong when different providers measure ESG differently.</p>",
    ),
    q="<p>Why does ESG struggle with the test of robustness across definitions?</p>",
    alternativer=[
        R("There is no coherent agreed measure of it"),
        F("Its returns differ from country to country", "That is the test of robustness across geographies."),
        F("Too few papers have studied it", "That is the test of a long and deep literature."),
        F("Its risk is fully diversifiable", "Diversifiability is about whether a risk is systematic, not about "
          "definitions."),
    ],
    kort="<p><b>No agreed measure.</b> ESG scores disagree, so results change with the definition used.</p>",
    full="<p>A factor should be grounded in a long and deep literature, robust across definitions and robust across "
         "geographies. The lecturer said ESG “definitely fails” on definitions: there is no coherent definition or "
         "measurement and ESG scores combine hundreds of indicators in different ways. It also struggles across "
         "geographies, since countries and industries face different ESG issues. Lecture 9.</p>"
         "<p><b>Remember:</b> no agreed measure, no robust factor.</p>",
)

# ---------------------------------------------------------------- metode etter investortype

janei(
    "esg-vj13", tema="esg-priser",
    q="<p>In Schoenmaker and Schramade's table, does active ownership need fundamental analysis of each firm?</p>",
    ja=True,
    felle="<p>Engaging with a company on its material issues requires knowing the company well.</p>",
    kort="<p><b>Yes.</b> Active ownership needs fundamental analysis; it can be bought in externally, with a loss of "
         "quality.</p>",
    full="<p>Only screening can run on scores. Thematic investing, active ownership, impact investing and ESG "
         "integration need fundamental analysis. For active ownership the table adds that it can be bought "
         "externally, with loss of quality. So it rates high for fundamental investors and low for quant and passive "
         "investors. Lecture 9.</p>"
         "<p><b>Remember:</b> everything but screening needs fundamentals.</p>",
    hjelp=hjelp3("Which ESG methods need fundamental analysis.",
                 "Some methods can run on ESG scores; the rest need knowledge of each firm.",
                 "<p>Ask whether you can engage with a firm without knowing it.</p>"),
)

statisk(
    "esg-vk16", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The three types of public equity investor.",
        "One type chooses on business fundamentals, one follows an index and one uses numbers and models.",
        "<p>Name the type that builds stock selection on quantitative factors.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's table, the three types of public equity investor are fundamental, passive "
      "and:</p>",
    alternativer=[
        R("Quant"),
        F("Activist", "Activism is a way of engaging, not one of the three investor types."),
        F("Impact", "Impact investing is one of the six methods, not an investor type."),
        F("Thematic", "Thematic investing is one of the six methods, not an investor type."),
    ],
    kort="<p><b>Quant.</b> Quant investors choose stocks on quantitative factors.</p>",
    full="<p>Fundamental investors choose on business fundamentals, quant investors on quantitative factors and "
         "passive investors follow an index. The table rates six methods for each type: screening, best in class, "
         "thematic, active ownership, impact investing and ESG integration. Fundamental investors can use all six; "
         "passive investors are essentially limited to screening. Lecture 9.</p>"
         "<p><b>Remember:</b> fundamental, quant, passive.</p>",
)

# ---------------------------------------------------------------- portefølje-tilting

janei(
    "esg-vj14", tema="esg-priser",
    q="<p>Is portfolio tilting usually less active than thematic investing?</p>",
    ja=True,
    felle="<p>Tilting adjusts weights a little around an index, with less of the active touch.</p>",
    kort="<p><b>Yes.</b> Tilting is very similar to thematic investing but with less of the active touch.</p>",
    full="<p>Both adjust exposure to pre-defined ESG criteria and keep a link to an underlying index. In thematic "
         "investing the manager has more power to adjust the weights. Overlay or portfolio tilt, listed as a variant "
         "of thematic investing, shifts weights slightly and is the more passive of the two. Lecture 9.</p>"
         "<p><b>Remember:</b> tilt is thematic with a lighter hand.</p>",
    hjelp=hjelp3("How active tilting is compared with thematic investing.",
                 "Both shift exposure towards ESG criteria. They differ in how far the manager moves from the index.",
                 "<p>Ask which of the two changes the weights less.</p>"),
)

statisk(
    "esg-vk17", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Investors' expectations for ESG methods over the next five years.",
        "The survey asked how important each method would become. The more passive methods did worse.",
        "<p>Recall where the most passive variant of thematic investing ended up.</p>",
    ),
    q="<p>Asked how important ESG methods would become in five years, Amel-Zadeh and Serafeim's respondents rated "
      "portfolio tilting:</p>",
    alternativer=[
        R("Among the less important methods"),
        F("As the most important method", "Engagement and screening were seen as very important; tilting was not."),
        F("As required by regulation", "The survey asked about importance, not regulation."),
        F("As a replacement for screening", "The survey did not frame tilting as replacing screening."),
    ],
    kort="<p><b>Among the less important.</b> Tilting, on the passive side, was not expected to matter much.</p>",
    full="<p>Amel-Zadeh and Serafeim asked which methods would become more important within five years. Positive "
         "screening and engagement were seen as very important. Portfolio tilting, which sits on the passive side, "
         "was not expected to become very important. Lecture 9.</p>"
         "<p><b>Remember:</b> the passive tilt was rated low for the future.</p>",
)

# ---------------------------------------------------------------- stewardship

janei(
    "esg-vj15", tema="esg-priser",
    q="<p>Can large institutional investors use proxy fights and shareholder proposals to push firms on ESG "
      "issues?</p>",
    ja=True,
    felle="<p>Proxy fights, proposals and votes are exactly the tools of engagement.</p>",
    kort="<p><b>Yes.</b> These are the tools of engagement or active ownership.</p>",
    full="<p>Engagement, also called active ownership or stewardship, means working with companies to improve ESG "
         "performance. Large institutional investors can pressure firms through proxy fights, shareholder proposals "
         "and votes. The lecturer warned that in the US, proposal votes are not binding even above the majority "
         "threshold. Lecture 9.</p>"
         "<p><b>Remember:</b> voice comes through proposals, votes and proxy fights.</p>",
    hjelp=hjelp3("The tools of engagement.",
                 "Engagement uses shareholder rights to change a company instead of selling its shares.",
                 "<p>Ask whether the tools named use shareholder rights.</p>"),
)

statisk(
    "esg-vk18", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Engagement compared with screening and thematic investing.",
        "Engagement uses shareholder rights to change a company. Screening and tilting only decide what to hold.",
        "<p>Find the action that tries to change the company itself.</p>",
    ),
    q="<p>Which of these is a tool of engagement rather than of screening or thematic investing?</p>",
    alternativer=[
        R("Filing a shareholder proposal"),
        F("Excluding tobacco producers", "Excluding firms is negative screening."),
        F("Picking best-in-class firms", "Best in class is positive screening."),
        F("Tilting index weights towards low emitters", "Tilting is a variant of thematic investing."),
    ],
    kort="<p><b>A shareholder proposal.</b> It uses ownership rights to push the firm to change.</p>",
    full="<p>Screening decides which firms meet pre-defined criteria (negative or best in class). Thematic investing "
         "adjusts exposure, with overlay or tilt as a variant. Engagement or active ownership works with the firm: "
         "dialogue, votes, shareholder proposals and proxy fights. Lecture 9.</p>"
         "<p><b>Remember:</b> engagement changes the firm, screening changes the portfolio.</p>",
)

statisk(
    "esg-vd09", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Recognising engagement in practice.",
        "Some strategies change what the investor holds. One works through the investor's rights as an owner.",
        "<p>Ask whether the investor keeps the shares and tries to change the firm.</p>",
    ),
    q="<p>An asset manager keeps its shares in a cement producer. It meets the board, votes against the chair and "
      "co-files a resolution asking for an emissions target. Which strategy is this?</p>",
    alternativer=[
        R("Engagement"),
        F("Thematic investing", "Thematic investing adjusts exposure to ESG themes, without working with the firm."),
        F("Best-in-class screening", "Screening picks firms; it does not push them to change."),
        F("Impact investing", "Impact investing aims for measured ESG value creation, mostly in private markets."),
    ],
    kort="<p><b>Engagement.</b> Meetings, votes and resolutions are active ownership.</p>",
    full="<p>Engagement, or active ownership, means engaging with companies to improve their ESG performance. Large "
         "institutional investors use dialogue, votes, shareholder proposals and proxy fights. In Amel-Zadeh and "
         "Serafeim's survey it was the most used strategy, partly because the respondents were institutional "
         "investors. Lecture 9.</p>"
         "<p><b>Remember:</b> stay, talk, vote.</p>",
)

# ---------------------------------------------------------------- taste og risk premium

janei(
    "esg-vj16", tema="esg-priser",
    q="<p>According to Pástor, Stambaugh and Taylor, should green assets be riskier than brown assets?</p>",
    ja=False,
    felle="<p>Green assets hedge climate risk, so they should be safer, not riskier.</p>",
    kort="<p><b>No.</b> Green assets should be safer, as a hedge against climate risk, so their expected returns are "
         "lower.</p>",
    full="<p>Pástor, Stambaugh and Taylor give two reasons why green assets should have lower expected returns. The "
         "taste premium: investors like green assets, which pushes prices up and returns down. The risk premium: "
         "greener assets are a better hedge against climate risk, so they are safer and earn less. Both point the "
         "same way. Lecture 9.</p>"
         "<p><b>Remember:</b> green is safer, so green expects less.</p>",
    hjelp=hjelp3("The risk argument in “Dissecting green returns”.",
                 "Higher risk should earn higher expected returns. The paper says green assets earn lower ones.",
                 "<p>Ask what green assets do when climate risk hits.</p>"),
)

statisk(
    "esg-vk19", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The mechanism behind the taste premium.",
        "Investors who like an asset buy more of it. Price and expected return move in opposite directions.",
        "<p>Trace demand to price, then price to return.</p>",
    ),
    q="<p>The taste premium lowers green assets' expected returns because:</p>",
    alternativer=[
        R("Investor demand pushes their prices up"),
        F("Green firms pay smaller dividends", "Dividend policy is not part of the argument."),
        F("Green firms carry more debt", "Leverage is not part of the argument."),
        F("Consumers pay less for green products", "Consumer demand works on profits and stronger demand raises "
          "them."),
    ],
    kort="<p><b>Higher prices.</b> Green tastes raise demand and prices, so the same cash flows earn less.</p>",
    full="<p>Taste premium: investors have green tastes. Higher demand for green assets raises their prices and a "
         "higher price for the same cash flows means a lower return. The risk premium is the second reason: green "
         "assets hedge climate risk and should be safer. Lecture 9.</p>"
         "<p><b>Remember:</b> demand up, price up, return down.</p>",
)

statisk(
    "esg-vd10", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "What hedging climate risk implies for expected returns.",
        "An asset that holds up when a risk hits is safer and safer assets earn less.",
        "<p>Ask whether the investor is paying for protection or being paid for risk.</p>",
    ),
    q="<p>An investor holds green utilities partly because their profits should hold up better than brown utilities' "
      "if carbon rules tighten sharply. What does this motive imply for the green utilities' expected returns?</p>",
    alternativer=[
        R("Lower than for brown utilities"),
        F("Higher than for brown utilities", "Safer assets earn less, not more."),
        F("Equal, since the risk is diversifiable", "Climate risk is hard to diversify away."),
        F("Higher, but only in bull markets", "The argument does not depend on the market cycle."),
    ],
    kort="<p><b>Lower.</b> The investor values the green utilities as a hedge, so they are safer and earn "
         "less.</p>",
    full="<p>This is the risk premium argument in Pástor, Stambaugh and Taylor: greener assets are a better hedge "
         "against climate risk, so they should be safer and their returns lower. Together with the taste premium, it "
         "means green assets should have lower expected returns than brown. Realised returns can still be higher "
         "if climate concerns rise unexpectedly. Lecture 9.</p>"
         "<p><b>Remember:</b> a hedge costs return.</p>",
)

# ---------------------------------------------------------------- verdidrivere og DCF

statisk(
    "esg-vk20", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "From enterprise value to equity value in a DCF.",
        "Enterprise value belongs to all capital providers. Shareholders get what is left after lenders, adjusted "
        "for cash.",
        "<p>Ask which claims must be taken out before dividing by the number of shares.</p>",
    ),
    q="<p>In a DCF, enterprise value becomes equity value after:</p>",
    alternativer=[
        R("Subtracting debt and adding cash"),
        F("Dividing by the number of shares", "That gives a value per share, but only after going to equity value."),
        F("Adding the terminal value", "The terminal value is already part of enterprise value."),
        F("Discounting again at the cost of equity", "The cash flows are already discounted."),
    ],
    kort="<p><b>Subtract debt, add cash.</b> Then divide equity value by shares outstanding.</p>",
    full="<p>Discounting free cash flows (including the terminal value) at the WACC gives enterprise value. That "
         "belongs to debt and equity holders together, so you cannot divide it by the number of shares directly. "
         "Subtract debt and add cash to get equity value, then divide by shares outstanding and compare with the "
         "market price. Lecture 9.</p>"
         "<p><b>Remember:</b> EV, minus debt, plus cash, equals equity value.</p>",
)

statisk(
    "esg-vd11", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Using an ESG-adjusted valuation for an investment decision.",
        "Compare your value per share with the market price. A price above your value means the market overvalues "
        "the stock in your eyes.",
        "<p>Ask whether the market price is above or below your valuation.</p>",
    ),
    q="<p>An analyst's ESG-adjusted DCF gives a value per share below the current market price. If she trusts her "
      "valuation, she should:</p>",
    alternativer=[
        R("Sell or avoid the stock"),
        F("Buy, because the stock is underpriced", "A price above your value means overpriced in your eyes."),
        F("Hold, because ESG adjustments rarely matter", "The adjustments are what changed the value."),
        F("Raise the WACC until the values match", "The valuation should not be forced to fit the price."),
    ],
    kort="<p><b>Sell or avoid.</b> The market price is above her estimate, so she sees the stock as "
         "overvalued.</p>",
    full="<p>In the lecture's example, ESG adjustments to revenues (litigation, then better products), taxes (tax "
         "avoidance) and capex (better electric batteries) gave 16 per share against a market price of 20. The "
         "lecturer's conclusion: if you believe in ESG, sell rather than buy, because the firm is overvalued. This is "
         "how ESG integration feeds an investment decision. Lecture 9.</p>"
         "<p><b>Remember:</b> value below price, sell.</p>",
)

# ---------------------------------------------------------------- vaskemaskinen (Gollier og Pouget)

statisk(
    "esg-vk21", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Voting with your feet in Gollier and Pouget.",
        "Responsible investors can avoid polluters or own them. Avoiding them changes the price at which polluters "
        "raise money.",
        "<p>Ask what happens to a polluter's financing when many investors refuse to hold it.</p>",
    ),
    q="<p>In Gollier and Pouget's analysis, voting with your feet puts pressure on polluters by:</p>",
    alternativer=[
        R("Raising their cost of capital"),
        F("Buying them and changing them", "Buying and changing polluters is the washing machine."),
        F("Filing shareholder proposals", "Proposals require owning the shares, which feet-voters avoid."),
        F("Cutting their access to green patents", "Patents are Cohen, Gurun and Nguyen's topic."),
    ],
    kort="<p><b>A higher cost of capital.</b> When responsible investors avoid polluters, polluters pay more for "
         "capital.</p>",
    full="<p>Gollier and Pouget (2014) contrast two ways investors can change firms. Voting with your feet: "
         "responsible investors avoid polluters, which raises the polluters' cost of capital. Activism: the washing "
         "machine, where a large activist buys non-responsible firms and turns them responsible, earning abnormal "
         "returns. Lecture 9.</p>"
         "<p><b>Remember:</b> feet raise the cost of capital, the washing machine changes the firm.</p>",
)

statisk(
    "esg-vk22", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Where the activist's gain in the washing machine comes from.",
        "A polluter trades cheaply because investors demand more from it. Change the firm and the reason for the "
        "discount goes.",
        "<p>Ask what happens to the price once the firm becomes responsible.</p>",
    ),
    q="<p>In Gollier and Pouget's washing machine, the activist investor's abnormal return comes from:</p>",
    alternativer=[
        R("The repricing as the firm becomes responsible"),
        F("Dividends paid out of the polluter's cash flows", "Dividends are a normal return, not the abnormal part."),
        F("A taste premium on green stocks", "A taste premium lowers returns on green stocks."),
        F("Shorting the polluter's bonds", "The activist buys the firm's shares, not short its bonds."),
    ],
    kort="<p><b>The repricing.</b> The polluter's discount disappears when it is cleaned up and the price "
         "rises.</p>",
    full="<p>A polluter has a higher cost of capital, so it is cheap relative to its cash flows. A large activist who "
         "buys it and makes it responsible removes the reason for the discount and the price rises. That is a "
         "realised return from a repricing, the same mechanism as in Pástor, Stambaugh and Taylor, except that the "
         "investor causes the shift. It needs a long horizon and credibility. Lecture 9.</p>"
         "<p><b>Remember:</b> buy dirty, clean it, earn the repricing.</p>",
)

# ---------------------------------------------------------------- NYTT: greenium

janei(
    "esg-vj17", tema="esg-priser",
    q="<p>Is the greenium the bond market's counterpart to lower expected returns on green stocks?</p>",
    ja=True,
    felle="<p>Investors accept less on green bonds for the same reasons they expect less from green stocks.</p>",
    kort="<p><b>Yes.</b> A lower yield on green bonds is the bond version of a lower expected return on green "
         "assets.</p>",
    full="<p>Pástor, Stambaugh and Taylor argue that green assets should have lower expected returns, through the "
         "taste premium and their value as a climate hedge. In bonds, this shows up as the greenium: green bonds "
         "yield less than comparable conventional bonds. It widened as climate concerns grew, just as green stocks "
         "were repriced. Lecture 9, with the green bonds of lecture 10.</p>"
         "<p><b>Remember:</b> greenium = green bonds expect less.</p>",
    hjelp=hjelp3("The greenium and green expected returns.",
                 "In stocks, green tastes and hedging lower expected returns. Ask what the same forces do to a bond's "
                 "yield.",
                 "<p>Translate a lower expected return into bond terms.</p>"),
)

janei(
    "esg-vj18", tema="esg-priser",
    q="<p>Did the greenium narrow as climate concerns grew stronger?</p>",
    ja=False,
    felle="<p>Stronger climate concerns raised demand for green bonds, so the yield gap grew.</p>",
    kort="<p><b>No.</b> The greenium widened, the bond version of the green repricing in stocks.</p>",
    full="<p>When climate concerns strengthened, investors wanted more green assets. Green stocks were repriced "
         "upwards and green bonds' yields fell further below those of conventional bonds: the greenium widened. "
         "This is the same mechanism as in “Dissecting green returns”: a shift in demand gives a realised gain, then "
         "lower expected returns. Lecture 9.</p>"
         "<p><b>Remember:</b> more climate concern, wider greenium.</p>",
    hjelp=hjelp3("How the greenium moved with climate concerns.",
                 "More demand for an asset raises its price and lowers its yield.",
                 "<p>Ask what stronger climate concerns did to demand for green bonds.</p>"),
)

statisk(
    "esg-vk23", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The definition of the greenium.",
        "It compares a green bond with an otherwise similar conventional bond, in yield terms.",
        "<p>Ask which of the two bonds investors accept less from.</p>",
    ),
    q="<p>The greenium refers to:</p>",
    alternativer=[
        R("The lower yield on green bonds"),
        F("The coupon step-up on sustainability-linked bonds", "A step-up is a penalty for missing a target."),
        F("The higher realised return on green stocks", "That is green outperformance, a stock result."),
        F("The fee paid for green bond certification", "Certification is a cost to the issuer, not a yield gap."),
    ],
    kort="<p><b>The lower yield on green bonds</b> compared with similar conventional bonds.</p>",
    full="<p>Green bonds trade at a lower yield than otherwise similar conventional bonds from the same issuer. The "
         "difference is the greenium. It reflects the same forces that lower expected returns on green stocks: green "
         "tastes and hedging of climate risk. It widened as climate concerns grew. Lecture 9.</p>"
         "<p><b>Remember:</b> greenium = lower green yield.</p>",
)

statisk(
    "esg-vk24", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "What a wider greenium does to green bond prices.",
        "A bond's price is its coupons and face value discounted at its yield. Lower yield, higher price.",
        "<p>Ask what a lower yield does to the price of fixed cash flows.</p>",
    ),
    q="<p>A wider greenium means that, compared with similar conventional bonds, green bonds have:</p>",
    alternativer=[
        R("Higher prices"),
        F("Higher coupons", "Coupons are fixed at issue; the greenium is about yields."),
        F("Higher default risk", "The yield gap reflects green demand, not more default risk."),
        F("Longer maturities", "The comparison is with otherwise similar bonds."),
    ],
    kort="<p><b>Higher prices.</b> A lower yield on the same fixed payments means a higher price.</p>",
    full="<p>Bond price = coupons and face value discounted at the yield to maturity. With the same coupon, maturity "
         "and issuer, a lower yield gives a higher price. A wider greenium means green bonds' yields have fallen "
         "further below conventional yields, so their prices are higher. Lectures 9 and 10.</p>"
         "<p><b>Remember:</b> yield down, price up.</p>",
)

statisk(
    "esg-vd12", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Why investors accept a lower yield on green bonds.",
        "The two reasons that lower green stocks' expected returns apply to bonds too.",
        "<p>Rule out the alternatives that would make the green bond riskier or pay more.</p>",
    ),
    q="<p>Two bonds from the same issuer have the same coupon, maturity and seniority. The one labelled green trades "
      "at a lower yield. Investors accept the lower yield mainly because of:</p>",
    alternativer=[
        R("Green preferences and the hedge against climate risk"),
        F("Higher default risk on the green bond", "More default risk would raise the yield, not lower it."),
        F("A coupon step-up in the green bond", "The two bonds have the same coupon and green bonds have no "
          "step-up."),
        F("Lower liquidity of the green bond", "Lower liquidity would raise the yield, not lower it."),
    ],
    kort="<p><b>Green preferences and hedging.</b> The same taste and risk reasons that lower green stocks' expected "
         "returns.</p>",
    full="<p>This is the greenium. Pástor, Stambaugh and Taylor's two reasons for lower green expected returns carry "
         "over: investors have green tastes, which raises demand and prices and green assets are a better hedge "
         "against climate risk, so they are safer. Both lower the return investors require. More default risk or "
         "lower liquidity would push the yield the other way. Lecture 9.</p>"
         "<p><b>Remember:</b> taste and hedging make green bonds cheaper for the issuer.</p>",
)

statisk(
    "esg-vd13", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "The greenium compared with a coupon step-up.",
        "One is a market price difference. The other is a contract term triggered by the issuer's performance.",
        "<p>Ask for each whether it is set by the market or written into the bond.</p>",
    ),
    q="<p>Which statement correctly distinguishes a greenium from a coupon step-up?</p>",
    alternativer=[
        R("Greenium: lower market yield; step-up: contract penalty"),
        F("Greenium: contract penalty; step-up: lower market yield", "It is the other way round. The greenium comes "
          "from market prices."),
        F("Greenium: higher coupon; step-up: lower coupon", "A greenium means a lower yield. A step-up raises the "
          "coupon after a missed target."),
        F("Both: lower yields set by investor demand", "Only the greenium comes from demand. The step-up is a contract term."),
    ],
    kort="<p><b>Market yield against contract penalty.</b> The greenium comes from investor demand; the step-up from "
         "a missed target.</p>",
    full="<p>The greenium is a market outcome: green bonds trade at a lower yield because investors want them. A "
         "coupon step-up is a term in a sustainability-linked bond: if the issuer misses its sustainability "
         "performance target, the coupon rises. One is priced by investors, the other written into the contract. "
         "Lectures 9 and 10.</p>"
         "<p><b>Remember:</b> greenium from the market, step-up from the contract.</p>",
)

# ---------------------------------------------------------------- NYTT: byggeklossene i porteføljestyring

janei(
    "esg-vj19", tema="esg-priser",
    q="<p>Are ESG ratings one of the three building blocks of ESG integration in portfolio management?</p>",
    ja=False,
    felle="<p>The three building blocks are investor preferences, asset pricing models and ESG strategies.</p>",
    kort="<p><b>No.</b> The building blocks are investor preferences, asset pricing models and ESG "
         "strategies.</p>",
    full="<p>ESG portfolio management combines three building blocks: investor preferences (do investors prefer "
         "green or responsible firms?), asset pricing models (CAPM, APT and whether ESG is priced) and ESG "
         "strategies (screening, thematic, integration, engagement, impact). ESG ratings are a data input and the "
         "lecturer warned against relying on broad scores. Lecture 9.</p>"
         "<p><b>Remember:</b> preferences, pricing models, strategies.</p>",
    hjelp=hjelp3("The building blocks of ESG portfolio management.",
                 "There are three: one about what investors want, one about how prices are set and one about what "
                 "investors do.",
                 "<p>Check whether a data source counts as one of these.</p>"),
)

janei(
    "esg-vj20", tema="esg-priser",
    q="<p>If an investor fully believes the CAPM, does passive investing follow as the consistent strategy?</p>",
    ja=True,
    felle="<p>In a CAPM world there is no alpha to find, so active stock picking cannot pay.</p>",
    kort="<p><b>Yes.</b> In a CAPM world any alpha is traded away, so the consistent choice is passive.</p>",
    full="<p>The choice of asset pricing model is one of the building blocks. If you fully believe the CAPM, "
         "mispricing is quickly traded away and there is no alpha, so you should invest passively. The lecturer "
         "added that you cannot claim ESG is not priced and then track a broad index that ignores it. An investor "
         "who sees an ESG factor in the APT could trade it with a quant strategy. Lecture 9.</p>"
         "<p><b>Remember:</b> CAPM believer, passive investor.</p>",
    hjelp=hjelp3("How the asset pricing model shapes the strategy.",
                 "If the model says prices are right, there is nothing to gain from picking stocks.",
                 "<p>Ask what the CAPM says about alpha.</p>"),
)

statisk(
    "esg-vk25", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The three building blocks of ESG portfolio management.",
        "One block is what investors want, one is what investors do. The third is about how prices and returns are "
        "set.",
        "<p>Find the block that tells you whether ESG is priced.</p>",
    ),
    q="<p>Besides investor preferences and ESG strategies, the third building block of ESG portfolio management "
      "is:</p>",
    alternativer=[
        R("Asset pricing models"),
        F("Credit ratings", "Credit ratings belong to bond analysis, not the three building blocks."),
        F("Reporting standards", "Reporting standards are company disclosure, not a portfolio building block."),
        F("Stakeholder maps", "Stakeholder maps are a business model tool."),
    ],
    kort="<p><b>Asset pricing models.</b> Whether you believe the CAPM or the APT shapes which strategy makes "
         "sense.</p>",
    full="<p>The three building blocks are investor preferences, asset pricing models and ESG strategies. The pricing "
         "model matters because it says whether ESG can earn alpha or a factor premium. A CAPM believer should be "
         "passive; someone who sees an ESG factor in the APT could trade it quantitatively. Lecture 9.</p>"
         "<p><b>Remember:</b> preferences, pricing models, strategies.</p>",
)

statisk(
    "esg-vk26", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "What follows from believing ESG is a priced factor.",
        "A factor in the APT is a systematic risk with a premium. Quant investors build strategies on factors.",
        "<p>Ask which investor type trades on factors.</p>",
    ),
    q="<p>An investor who believes some ESG indicator is a priced risk factor in the APT could:</p>",
    alternativer=[
        R("Trade the factor with a quant strategy"),
        F("Hold the market index passively", "A passive index ignores the factor the investor believes in."),
        F("Ignore ESG in portfolio choice", "That contradicts the belief that ESG is priced."),
        F("Divest from all brown firms", "Blanket exclusion is screening, not trading a factor."),
    ],
    kort="<p><b>A quant strategy.</b> A priced factor can be picked up with an algorithm, as with other "
         "factors.</p>",
    full="<p>Under the APT, systematic factors earn a premium. If some part of ESG is such a factor, a quant investor "
         "can design an algorithm to take on the factor exposure, as with size, value or momentum. A CAPM believer "
         "would invest passively instead. The evidence on ESG as a factor is still mixed. Lecture 9.</p>"
         "<p><b>Remember:</b> factor belief, quant strategy.</p>",
)

statisk(
    "esg-vk27", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Why stock picking cannot earn alpha in a CAPM world.",
        "Investors trade on any mispricing. Their trading moves prices.",
        "<p>Ask what trading does to an overpriced or underpriced asset.</p>",
    ),
    q="<p>In a frictionless CAPM world, why can ESG stock picking not earn alpha?</p>",
    alternativer=[
        R("Trading pushes prices back to the SML"),
        F("ESG risk is fully diversifiable", "Diversifiability is about premiums, not about why alpha vanishes."),
        F("Green stocks have higher betas", "Beta changes required return, not alpha."),
        F("Taxes absorb any excess return", "Taxes are not part of the CAPM argument."),
    ],
    kort="<p><b>Prices adjust.</b> Selling the overpriced and buying the underpriced moves every asset back to the "
         "SML.</p>",
    full="<p>If asset A is overpriced, everyone sells it, its price falls and its expected return rises back to the "
         "security market line. Alpha is quickly driven to zero. That is why a CAPM believer should invest "
         "passively. In the real world frictions exist, which is why many managers still seek alpha. Lecture 9.</p>"
         "<p><b>Remember:</b> no frictions, no alpha.</p>",
)

statisk(
    "esg-vd14", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Consistency between the building blocks.",
        "The asset pricing view says whether ESG is priced. The strategy should fit that view.",
        "<p>Ask which two beliefs or choices clash.</p>",
    ),
    q="<p>An investor says ESG issues are not yet priced, yet runs a passive index fund that ignores ESG. Which two "
      "building blocks clash?</p>",
    alternativer=[
        R("The asset pricing view and the strategy"),
        F("Investor preferences and reporting standards", "Reporting standards are not a building block."),
        F("Credit ratings and the benchmark", "Neither is a building block."),
        F("Market beta and alpha", "These are terms in the CAPM, not building blocks."),
    ],
    kort="<p><b>Pricing view and strategy.</b> If ESG is not priced, a passive fund that ignores it leaves the gain "
         "unused.</p>",
    full="<p>The three building blocks must fit together: investor preferences, asset pricing models and ESG "
         "strategies. The lecturer: you cannot say you believe in the whole ESG issue and then invest passively, "
         "because passive investing does not bring ESG into the portfolio. A view that ESG is not yet priced fits an "
         "active strategy, such as ESG integration. Lecture 9.</p>"
         "<p><b>Remember:</b> the strategy must match the pricing view.</p>",
)

# ---------------------------------------------------------------- NYTT: impact investing (GIIN)

janei(
    "esg-vj21", tema="esg-priser",
    q="<p>Does impact investing, as GIIN describes it, mean giving up any expectation of a financial return?</p>",
    ja=False,
    felle="<p>Impact investors still expect a return. It enters as a constraint, not as the goal.</p>",
    kort="<p><b>No.</b> Impact investing is not charity: financial return is a constraint, not the objective.</p>",
    full="<p>The lecturer stressed four features of impact investing, with reference to the Global Impact Investing "
         "Network (GIIN): the intention to create positive social or environmental impact, a range of asset classes "
         "(mostly private equity), return expectations and measurement of the impact. In Schoenmaker and "
         "Schramade's terms it maximises SEV subject to a minimum FV. Lecture 9.</p>"
         "<p><b>Remember:</b> impact first, but not charity.</p>",
    hjelp=hjelp3("The role of financial return in impact investing.",
                 "Impact investing puts social and environmental value first. Ask where financial return goes.",
                 "<p>Separate the goal from the constraint.</p>"),
)

janei(
    "esg-vj22", tema="esg-priser",
    q="<p>Is measuring the social or environmental results one of the core features of impact investing?</p>",
    ja=True,
    felle="<p>Without measurement, an impact claim cannot be shown. GIIN treats measurement as a core feature.</p>",
    kort="<p><b>Yes.</b> Impact investing aims for ESG value creation and its measurement.</p>",
    full="<p>Impact investing aims for ESG value creation and its measurement. The lecturer warned against vague "
         "impact claims: you need a proper measure, not a broad ESG score. The other features are intention, a "
         "range of asset classes and return expectations. GIIN, the Global Impact Investing Network, is the "
         "reference. Lecture 9.</p>"
         "<p><b>Remember:</b> no measurement, no impact claim.</p>",
    hjelp=hjelp3("The core features of impact investing.",
                 "Impact investing is defined by what it aims for and how it proves it.",
                 "<p>Ask how an impact investor shows that the impact happened.</p>"),
)

statisk(
    "esg-vk28", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The core features of impact investing.",
        "Four features: intention, return expectations, a range of asset classes and measurement. One alternative "
        "belongs to another strategy.",
        "<p>Find the alternative that describes a different strategy.</p>",
    ),
    q="<p>Which of these is not a core feature of impact investing?</p>",
    alternativer=[
        R("Excluding firms below an ESG score"),
        F("Intention to create positive impact", "Intention is a core feature."),
        F("Expecting some financial return", "Return expectations are a core feature."),
        F("Measuring the impact achieved", "Measurement is a core feature."),
    ],
    kort="<p><b>Excluding firms below a score.</b> That is negative screening.</p>",
    full="<p>Impact investing: intention to create positive social or environmental impact, investment across a "
         "range of asset classes (mostly private equity), return expectations (it is not charity) and measurement "
         "of the impact. Excluding firms below an ESG score is negative screening, the SF 1.0 strategy. Lecture 9, "
         "with GIIN.</p>"
         "<p><b>Remember:</b> intention, return, asset classes, measurement.</p>",
)

statisk(
    "esg-vk29", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Where impact investing mostly takes place.",
        "Impact investing needs close knowledge of each investment and influence over it. Public scores are not "
        "enough.",
        "<p>Ask which asset class gives the investor that closeness.</p>",
    ),
    q="<p>Impact investing is mainly carried out through:</p>",
    alternativer=[
        R("Private equity"),
        F("Passive index funds", "Passive investors rate very low on impact investing."),
        F("Government bonds", "Sovereign bonds are not the main route for impact investing."),
        F("Exchange-traded derivatives", "Derivatives are not the main route for impact investing."),
    ],
    kort="<p><b>Private equity.</b> It can also use public equity and other asset classes, but mostly private.</p>",
    full="<p>Impact investing can span a range of assets, including public equity and commodities, but it is mainly "
         "carried out through private equity. It needs fundamental analysis, which is why Schoenmaker and Schramade "
         "rate it very low for quant and passive investors. Lecture 9.</p>"
         "<p><b>Remember:</b> impact mostly happens in private markets.</p>",
)

statisk(
    "esg-vd15", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Recognising impact investing in practice.",
        "Look for intention, a measured outcome and a return that is expected but not the main goal.",
        "<p>Check the scenario against the features of each strategy.</p>",
    ),
    q="<p>A fund buys a stake in an unlisted firm that brings clean water to rural villages. It sets targets for "
      "households served, reports on them yearly and expects a modest return. This is best described as:</p>",
    alternativer=[
        R("Impact investing"),
        F("Best-in-class screening", "Screening picks listed leaders on criteria; it does not set and measure "
          "outcome targets."),
        F("Portfolio tilting", "Tilting shifts index weights slightly."),
        F("ESG integration", "ESG integration builds ESG into a valuation to maximise integrated value."),
    ],
    kort="<p><b>Impact investing.</b> Intention, measured outcomes, private equity and a modest return.</p>",
    full="<p>The fund intends a positive social outcome, measures it (households served), invests through private "
         "equity and expects a return without making it the goal. Those are the core features of impact investing, "
         "SF 3.0: Max SEV subject to a minimum FV. GIIN is the network for this kind of investing. Lecture 9.</p>"
         "<p><b>Remember:</b> intention plus measurement equals impact investing.</p>",
)

statisk(
    "esg-vd16", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Impact investing compared with ESG integration.",
        "Schoenmaker and Schramade write each strategy as an objective: what is maximised and what is a floor.",
        "<p>Write both objectives and compare them.</p>",
    ),
    q="<p>Which statement correctly distinguishes impact investing from ESG integration?</p>",
    alternativer=[
        R("Impact: SEV first, FV a floor; integration: FV + SEV"),
        F("Impact investing ignores financial return, unlike integration", "Impact investors still expect a return; it is a "
          "constraint."),
        F("ESG integration needs no fundamental analysis of firms", "ESG integration needs fundamental analysis of each firm."),
        F("Impact investing runs mostly through passive index funds", "Impact investing runs mostly through private equity."),
    ],
    kort="<p><b>Goal and floor differ.</b> Impact puts social-environmental value first; integration weighs both "
         "equally.</p>",
    full="<p>In Schoenmaker and Schramade's objectives, ESG integration maximises integrated value, IV = FV + SEV "
         "(SF 2.0). Impact investing maximises SEV subject to a minimum FV (SF 3.0): financial return enters as a "
         "constraint, not as the goal, but it is still expected. Both need fundamental analysis and impact "
         "investing mostly happens in private equity. Lecture 9.</p>"
         "<p><b>Remember:</b> integration adds, impact puts impact first.</p>",
)


# ======================================================================
# OBLIGASJONER (forelesning 10)
# ======================================================================

# ---------------------------------------------------------------- ESG-relaterte derivater

janei(
    "bnd-vj01", tema="obligasjoner",
    q="<p>In HSBC's ESG-linked swap with Siemens Gamesa, does the fixed rate fall when Siemens Gamesa's ESG rating "
      "improves?</p>",
    ja=False,
    felle="<p>In this swap the rate does not move. The ESG link works through donations instead.</p>",
    kort="<p><b>No.</b> The fixed rate never changes; the parties donate to non-profit projects instead.</p>",
    full="<p>In HSBC's 2020 swap with Siemens Gamesa, the fixed rate is the same whatever happens to the ESG rating. "
         "If the rating improves, HSBC donates to non-profit projects; if it declines, Siemens Gamesa donates. That "
         "differs from ING's sustainability improvement derivative for SBM Offshore, where the fixed rate falls when "
         "SBM meets its ESG target. Lecture 10.</p>"
         "<p><b>Remember:</b> ING moves the rate, HSBC moves donations.</p>",
    hjelp=hjelp3("How an ESG-linked swap can reward ESG progress.",
                 "Some structures change the interest rate with ESG performance. Others leave it fixed and use another "
                 "payment.",
                 "<p>Recall what happens in this swap when the rating improves.</p>"),
)

statisk(
    "bnd-vk01", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "What sustainability-linked derivatives have in common with sustainability-linked bonds.",
        "Both give the firm a financial incentive tied to its ESG performance.",
        "<p>Ask what changes in both instruments when the firm hits or misses its ESG goal.</p>",
    ),
    q="<p>A sustainability-linked interest rate swap resembles a sustainability-linked bond because both:</p>",
    alternativer=[
        R("Tie the rate paid to ESG targets"),
        F("Earmark proceeds for green projects", "Earmarking is what green bonds do."),
        F("Require a green building certificate", "Building certificates belong to real estate."),
        F("Transfer catastrophe risk to investors", "That is what catastrophe and weather derivatives do."),
    ],
    kort="<p><b>The rate is tied to ESG targets.</b> Meet the target, pay less; miss it, pay more.</p>",
    full="<p>The lecturer compared the sustainability-linked derivative with the sustainability-linked bond: in ING's "
         "swap for SBM Offshore, the fixed rate falls by 5 to 10 basis points if SBM meets its ESG target and rises "
         "by the same if it misses. The core idea is the same in both: give firms a financial incentive to improve. "
         "She said she would not test how the products are designed. Lecture 10.</p>"
         "<p><b>Remember:</b> linked means the price follows the target.</p>",
)

# ---------------------------------------------------------------- Flammer (2021)

janei(
    "bnd-vj02", tema="obligasjoner",
    q="<p>Does Flammer (2021) find that the stock market reacts negatively when firms announce green bonds?</p>",
    ja=False,
    felle="<p>The announcement reaction is positive, not negative.</p>",
    kort="<p><b>No.</b> Investors respond positively, most of all for first-time issuers and certified bonds.</p>",
    full="<p>Flammer (2021), “Corporate green bonds”, finds a positive stock market reaction to green bond "
         "announcements, strongest for first-time issuers and bonds certified by third parties. After issuance, "
         "environmental ratings rise and CO2 emissions fall and ownership by long-term and green investors grows. "
         "She reads it as signaling. Lecture 10.</p>"
         "<p><b>Remember:</b> green bond news is good news for the stock.</p>",
    hjelp=hjelp3("The announcement effect of corporate green bonds.",
                 "The study measures how share prices respond when a firm announces a green bond.",
                 "<p>Recall the sign of the reaction.</p>"),
)

statisk(
    "bnd-vk02", tema="obligasjoner", type="fakta",
    hjelp=hjelp3(
        "How Flammer measures environmental performance after green bond issuance.",
        "She looks at outcomes outside the bond market: what rating providers say and what the firm emits.",
        "<p>Pick the alternative that measures the firm's environmental footprint.</p>",
    ),
    q="<p>Flammer (2021) finds that environmental performance improves after green bond issuance, measured by:</p>",
    alternativer=[
        R("Higher environmental ratings and lower CO2 emissions"),
        F("Lower bond yields and higher bond prices", "That would be a pricing result, not environmental "
          "performance."),
        F("More shareholder proposals on climate", "Proposals are an engagement tool, not her measure."),
        F("More green patents filed", "Green patents are Cohen, Gurun and Nguyen's measure."),
    ],
    kort="<p><b>Ratings up, emissions down.</b> Issuers improve on both after issuing green bonds.</p>",
    full="<p>Flammer finds that after issuing green bonds, firms get higher environmental ratings and lower CO2 "
         "emissions. Ownership by long-term and green investors also rises. Together with the positive announcement "
         "effect, this supports signaling: firms credibly show commitment to the environment. Lecture 10.</p>"
         "<p><b>Remember:</b> after the green bond: better ratings, fewer emissions.</p>",
)

statisk(
    "bnd-vd01", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "What Flammer's green bond study does and does not claim.",
        "Her evidence covers stock price reactions, later environmental performance and who owns the firm.",
        "<p>Check whether the CFO's claim is one of those three.</p>",
    ),
    q="<p>A CFO says green bonds are worth issuing because Flammer (2021) shows they cut a firm's borrowing costs. "
      "What is wrong with this claim?</p>",
    alternativer=[
        R("Her evidence is about signaling, not cheaper funding"),
        F("She finds green bonds raise borrowing costs", "She does not report higher borrowing costs either."),
        F("She studies sovereign bonds, not corporate ones", "The paper is “Corporate green bonds”."),
        F("She finds no market reaction at all", "She finds a positive reaction."),
    ],
    kort="<p><b>Signaling, not cheaper funding.</b> Her results are about stock reactions, environmental performance "
         "and investors.</p>",
    full="<p>Flammer finds a positive announcement reaction (strongest for first-time and certified issuers), better "
         "environmental performance after issuance and more long-term and green owners. She interprets this as "
         "signaling: firms credibly show environmental commitment. Her evidence is not a claim that green bonds give "
         "cheaper funding. Lecture 10.</p>"
         "<p><b>Remember:</b> Flammer = signal, not subsidy.</p>",
)

# ---------------------------------------------------------------- Green Bond Principles

janei(
    "bnd-vj03", tema="obligasjoner",
    q="<p>Do the Green Bond Principles include a component on the issuer's credit rating?</p>",
    ja=False,
    felle="<p>The four components are about the proceeds and the projects, not about credit quality.</p>",
    kort="<p><b>No.</b> The four components are use of proceeds, project evaluation and selection, management of "
         "proceeds and reporting.</p>",
    full="<p>The Green Bond Principles (ICMA) have four components. Use of proceeds: exclusively for green projects, "
         "described in the legal documentation. Project evaluation and selection: the environmental objectives and "
         "eligibility criteria. Management of proceeds: net proceeds in a sub-account, tracked and verified. "
         "Reporting: mandatory, on the use of proceeds. Credit ratings are a separate topic. Lecture 10.</p>"
         "<p><b>Remember:</b> the GBP are about the money's use, not the issuer's rating.</p>",
    hjelp=hjelp3("The four components of the Green Bond Principles.",
                 "All four concern where the money goes, how projects are chosen, how the money is held and what is "
                 "reported.",
                 "<p>Check whether a credit rating fits any of these.</p>"),
)

statisk(
    "bnd-vk03", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The Green Bond Principles component about choosing projects.",
        "One component is about telling investors what the projects aim for and how they qualify.",
        "<p>Ask which component covers objectives and eligibility.</p>",
    ),
    q="<p>Under the Green Bond Principles, telling investors the environmental objectives and the eligibility criteria "
      "belongs to:</p>",
    alternativer=[
        R("Project evaluation and selection"),
        F("Management of proceeds", "Management of proceeds is about the sub-account and tracking of the money."),
        F("Reporting", "Reporting is about how the proceeds have been used, after issuance."),
        F("Use of proceeds", "Use of proceeds says the money goes exclusively to green projects."),
    ],
    kort="<p><b>Project evaluation and selection.</b> Objectives, how projects fit eligible categories and the "
         "criteria.</p>",
    full="<p>Project evaluation and selection requires the issuer to communicate the environmental objectives, the "
         "process to determine how projects fit the eligible green categories and the eligibility criteria. The "
         "lecturer: issuers cannot just vaguely call a project green. The other components are use of proceeds, "
         "management of proceeds and reporting. Lecture 10.</p>"
         "<p><b>Remember:</b> objectives and criteria = evaluation and selection.</p>",
)

statisk(
    "bnd-vd02", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Spotting which Green Bond Principles component a bond breaks.",
        "One component requires the money to go exclusively to green projects, stated in the legal documents.",
        "<p>Ask what the legal documentation should say about the money.</p>",
    ),
    q="<p>A firm labels a bond green, but its legal documentation lets it spend the money on any project it likes. "
      "Which Green Bond Principles component does this break?</p>",
    alternativer=[
        R("Use of proceeds"),
        F("Reporting", "Reporting comes after issuance; the problem is in the documentation itself."),
        F("Management of proceeds", "Management of proceeds is about the sub-account and tracking."),
        F("Project evaluation and selection", "That is about objectives and criteria for chosen projects."),
    ],
    kort="<p><b>Use of proceeds.</b> The money must go exclusively to green projects, described in the legal "
         "documentation.</p>",
    full="<p>The first GBP component, use of proceeds, requires the proceeds to go exclusively to green projects, "
         "described in the bond's legal documentation. A bond that can fund anything is in effect a conventional bond "
         "with a green label. The other components are project evaluation and selection, management of proceeds and "
         "reporting. Lecture 10.</p>"
         "<p><b>Remember:</b> green bond money is earmarked in the documents.</p>",
)

# ---------------------------------------------------------------- ICMA og EU-standarden

janei(
    "bnd-vj04", tema="obligasjoner",
    q="<p>Are the Social Bond Principles published by the same body as the Green Bond Principles?</p>",
    ja=True,
    felle="<p>Both are among the four voluntary sets from the International Capital Market Association.</p>",
    kort="<p><b>Yes.</b> ICMA publishes the GBP, the SBP, the Sustainability Bond Guidelines and the SLBP.</p>",
    full="<p>The International Capital Market Association (ICMA) publishes four voluntary sets: the Green Bond "
         "Principles, the Social Bond Principles, the Sustainability Bond Guidelines and the Sustainability-Linked "
         "Bond Principles. On the regulation side stands the EU's European Green Bond Standard. Lecture 10.</p>"
         "<p><b>Remember:</b> four voluntary ICMA sets, one EU regulation.</p>",
    hjelp=hjelp3("Who publishes the labelled bond principles.",
                 "The voluntary principles for green, social, sustainability and sustainability-linked bonds come "
                 "from one market association.",
                 "<p>Ask whether the social and green principles have different authors.</p>"),
)

statisk(
    "bnd-vk04", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "ICMA's four voluntary sets for labelled bonds.",
        "ICMA covers green, social, sustainability and sustainability-linked bonds. One alternative comes from "
        "banking.",
        "<p>Find the set that is not about bonds.</p>",
    ),
    q="<p>Which of these is not one of ICMA's voluntary sets for labelled bonds?</p>",
    alternativer=[
        R("Equator Principles"),
        F("Social Bond Principles", "The SBP are one of ICMA's four sets."),
        F("Sustainability Bond Guidelines", "The SBG are one of ICMA's four sets."),
        F("Sustainability-Linked Bond Principles", "The SLBP are one of ICMA's four sets."),
    ],
    kort="<p><b>The Equator Principles.</b> They are a banking framework for project finance, not an ICMA bond "
         "set.</p>",
    full="<p>ICMA publishes the Green Bond Principles, the Social Bond Principles, the Sustainability Bond Guidelines "
         "and the Sustainability-Linked Bond Principles, all voluntary. The European Green Bond Standard is EU "
         "regulation. The Equator Principles belong to banking (lecture 11), as a risk framework for project finance. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> ICMA: GBP, SBP, SBG, SLBP.</p>",
)

statisk(
    "bnd-vk05", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "How the rules for labelled bonds have developed.",
        "Greenwashing concerns pushed the bond market along the same path as company reporting.",
        "<p>Ask whether the rules started voluntary or mandatory.</p>",
    ),
    q="<p>In response to greenwashing concerns, the rules for labelled bonds have moved:</p>",
    alternativer=[
        R("From voluntary principles towards regulation"),
        F("From regulation towards voluntary principles", "The voluntary ICMA principles came first."),
        F("From certification towards self-labelling", "Third-party certification grew, not self-labelling."),
        F("From EU rules towards national rules", "The new regulation is the EU's own standard."),
    ],
    kort="<p><b>Voluntary to regulation.</b> ICMA's principles came first; the EU then set the European Green Bond "
         "Standard.</p>",
    full="<p>The lecturer described a development like that in reporting: the bond market started with voluntary "
         "principles (ICMA's four sets) and certification agents that stamp a bond as green and later got mandatory "
         "regulation, the EU's European Green Bond Standard. The trigger was greenwashing in the bond market. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> voluntary first, regulation later.</p>",
)

# ---------------------------------------------------------------- verdidrivere for obligasjoner

janei(
    "bnd-vj05", tema="obligasjoner",
    q="<p>Can credit migration risk cause a loss for a bondholder who sells the bond before maturity?</p>",
    ja=True,
    felle="<p>A downgrade lowers the market price. Selling before maturity turns that into a realised loss.</p>",
    kort="<p><b>Yes.</b> A downgrade lowers the price and a holder who sells early takes the loss.</p>",
    full="<p>Credit migration risk is the risk of a rating change. After a downgrade, default risk is higher, so "
         "investors want a higher yield. With a fixed coupon, the price falls. A holder who keeps the bond to "
         "maturity and is paid in full is unaffected, but one who sells before maturity takes the lower price. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> migration loss bites when you sell early.</p>",
    hjelp=hjelp3("When credit migration risk becomes a loss.",
                 "A rating change moves the market price of a fixed-coupon bond. It matters if you need that price.",
                 "<p>Ask whether the holder sells at the new market price.</p>"),
)

statisk(
    "bnd-vk06", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Valuation drivers of corporate versus sovereign bonds.",
        "Sovereign drivers are country-level economics. Corporate drivers are about the firm's own credit risk.",
        "<p>Find the driver that describes one issuer's losses in default.</p>",
    ),
    q="<p>Which of these is a valuation driver of corporate bonds rather than of sovereign bonds?</p>",
    alternativer=[
        R("Loss given default"),
        F("Inflation", "Inflation is listed as a sovereign driver."),
        F("GDP per capita", "GDP per capita is listed as a sovereign driver."),
        F("GDP growth", "GDP growth is listed as a sovereign driver."),
    ],
    kort="<p><b>Loss given default.</b> With default risk, liquidity risk and credit migration risk, a corporate "
         "driver.</p>",
    full="<p>Sovereign bonds: GDP, GDP growth, GDP per capita, inflation, external debt and default history. "
         "Corporate bonds: default risk, loss given default, liquidity risk and credit migration risk. The price "
         "moves with the yield, the yield reflects risk and risk is summarised in ratings. Lecture 10.</p>"
         "<p><b>Remember:</b> countries are judged on the economy, firms on credit risk.</p>",
)

statisk(
    "bnd-vk07", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The meaning of credit migration risk.",
        "Corporate bond risks include default, loss given default, liquidity and migration. Each is a different "
        "event.",
        "<p>Ask what “migrates” in credit migration.</p>",
    ),
    q="<p>Credit migration risk refers to the risk of:</p>",
    alternativer=[
        R("A change in the issuer's credit rating"),
        F("The issuer failing to pay coupons", "Failing to pay is default risk."),
        F("Not finding a buyer at a fair price", "That is liquidity risk."),
        F("Losing much of the claim in default", "That is loss given default."),
    ],
    kort="<p><b>A rating change.</b> A downgrade lowers the bond's price before anything is missed.</p>",
    full="<p>The four corporate bond risks: default risk (the issuer fails to pay), loss given default (how much is "
         "lost when it does), liquidity risk (the bond is hard to trade) and credit migration risk (the rating moves, "
         "usually a downgrade). Migration leads to an unrealised loss, which is realised if the bond is sold before "
         "maturity. Lecture 10.</p>"
         "<p><b>Remember:</b> migration = rating moves.</p>",
)

statisk(
    "bnd-vd03", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "How a downgrade reaches the price of a fixed-coupon bond.",
        "The coupon is fixed. Investors now want a higher yield for the higher risk.",
        "<p>Ask what must happen to the price for a fixed coupon to give a higher yield.</p>",
    ),
    q="<p>A firm's credit rating is cut after an environmental scandal. Its bonds pay a fixed coupon. What happens to "
      "the bonds' market price?</p>",
    alternativer=[
        R("It falls, as investors demand a higher yield"),
        F("It rises, as the coupon now looks generous", "A riskier bond is worth less for the same coupon."),
        F("It stays put, as the coupon is fixed", "The fixed coupon is why the price must adjust."),
        F("It falls, as the face value is cut", "The face value is set in the contract and is not cut by a "
          "downgrade."),
    ],
    kort="<p><b>It falls.</b> Higher risk means a higher required yield and with a fixed coupon only the price can "
         "adjust.</p>",
    full="<p>The bond price is the coupons and face value discounted at the yield to maturity. A downgrade signals "
         "higher default risk, so investors require a higher yield. With the coupon fixed, the price falls. That is "
         "credit migration risk and it shows how an ESG problem reaches a bond: through risk, the yield and the "
         "rating. Lecture 10.</p>"
         "<p><b>Remember:</b> risk up, yield up, price down.</p>",
)

# ---------------------------------------------------------------- kredittrating og ESG

statisk(
    "bnd-vk08", tema="obligasjoner", type="fakta",
    hjelp=hjelp3(
        "Which CSR components matter most for credit ratings in Attig and co-authors.",
        "The components that count most are tied to the groups the firm depends on directly.",
        "<p>Ask which stakeholders a firm's operations rely on most.</p>",
    ),
    q="<p>In Attig et al. (2013), which CSR components matter most for credit ratings?</p>",
    alternativer=[
        R("Those tied to primary stakeholders"),
        F("Those tied to political donations", "Political donations are not among the components that matter "
          "most."),
        F("Those tied to executive pay", "Executive pay is not among the components that matter most."),
        F("Those tied to charitable giving", "Charitable giving is not among the components that matter most."),
    ],
    kort="<p><b>Primary stakeholders.</b> Community, diversity, employees, environment and product "
         "characteristics.</p>",
    full="<p>Attig, El Ghoul, Guedhami and Suh (2013) find that rating agencies award relatively high ratings to firms "
         "with good social performance. The components tied to primary stakeholders matter most: community "
         "relations, diversity, employee relations, environmental performance and product characteristics. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> primary stakeholders drive the rating effect.</p>",
)

statisk(
    "bnd-vk09", tema="obligasjoner", type="fakta",
    hjelp=hjelp3(
        "S&amp;P's view on ESG and credit ratings.",
        "S&amp;P says one question is already settled and another is still open.",
        "<p>Ask which question S&amp;P treats as answered.</p>",
    ),
    q="<p>According to S&amp;P, the open question about ESG and credit ratings is:</p>",
    alternativer=[
        R("How ESG factors affect ratings"),
        F("Whether ESG factors affect ratings", "S&amp;P treats that as settled: they do."),
        F("Whether ratings should replace ESG scores", "S&amp;P does not frame the issue this way."),
        F("Whether governance belongs in ratings", "Governance is already a named factor in S&amp;P's framework."),
    ],
    kort="<p><b>How, not if.</b> S&amp;P takes it as given that ESG affects ratings.</p>",
    full="<p>S&amp;P: “The question isn't if ESG factors affect credit ratings, but how.” The academic evidence agrees: "
         "Attig et al. (2013) find higher ratings for firms with good social performance. S&amp;P's corporate "
         "framework names management and governance as a factor, while environmental and social issues have no box "
         "of their own. Lecture 10.</p>"
         "<p><b>Remember:</b> not if, but how.</p>",
)

# ---------------------------------------------------------------- gjeldens utbetaling og ESG-nedside

janei(
    "bnd-vj06", tema="obligasjoner",
    q="<p>If an ESG scandal pushes a firm's asset value below the face value of its debt, do the debt holders lose?</p>",
    ja=True,
    felle="<p>Below the face value, the firm cannot pay in full, so debt holders take what is left.</p>",
    kort="<p><b>Yes.</b> Below D the firm defaults and debt holders get only the asset value.</p>",
    full="<p>If the asset value ends above the debt D, debt holders get D. If it ends below D, the firm defaults and "
         "debt holders take what is left. So debt holders lose when an ESG problem pushes the asset value below D, "
         "but gain nothing when an ESG strength pushes it far above. That is why ESG matters for bonds mainly "
         "through the downside. Lecture 10.</p>"
         "<p><b>Remember:</b> below D, debt holders bear the loss.</p>",
    hjelp=hjelp3("The debt holder's payoff at maturity.",
                 "Debt holders are promised the face value. What they get depends on whether the assets cover it.",
                 "<p>Compare the asset value with the face value of debt.</p>"),
)

statisk(
    "bnd-vk10", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The equity holder's payoff at maturity.",
        "Equity holders get what is left after the debt is paid. Below the face value of debt they get nothing.",
        "<p>Ask what equity holders get for each extra krone of assets above the debt.</p>",
    ),
    q="<p>Above the face value of debt, the equity holders' payoff at maturity:</p>",
    alternativer=[
        R("Rises one for one with asset value"),
        F("Stays flat at the face value", "Staying flat at the face value is the debt holders' payoff."),
        F("Falls as asset value rises", "Equity holders keep the residual, which grows with assets."),
        F("Is zero", "Equity gets zero below the face value, not above it."),
    ],
    kort="<p><b>Rises one for one.</b> Equity holders keep everything above what is owed.</p>",
    full="<p>At maturity, equity holders get max(V − D, 0): nothing if assets V are below the debt D and V − D "
         "above it. Debt holders get min(V, D): capped at D. So equity holders share in the upside from ESG "
         "strengths, while debt holders care mainly about the downside. Lecture 10.</p>"
         "<p><b>Remember:</b> equity keeps the upside, debt is capped.</p>",
)

# ---------------------------------------------------------------- den globale markedsporteføljen

statisk(
    "bnd-vk11", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The market portfolio and tests of the CAPM.",
        "The CAPM's market portfolio holds every asset in the world. Researchers have to work with what they can "
        "measure.",
        "<p>Ask whether anyone can actually observe the portfolio the CAPM needs.</p>",
    ),
    q="<p>One reason the CAPM may seem not to hold in practice is that researchers:</p>",
    alternativer=[
        R("Cannot observe the true market portfolio"),
        F("Use too many risk factors", "Several factors is the APT, not a reason the CAPM fails tests."),
        F("Leave out the risk-free rate", "The risk-free rate is easy to include."),
        F("Measure beta with bond data", "Beta is measured against the market portfolio proxy."),
    ],
    kort="<p><b>The true market portfolio is unobservable.</b> It would include all assets, also real estate and "
         "land.</p>",
    full="<p>In theory the market portfolio contains every asset. In practice even listed equity is hard to cover "
         "across more than 100 stock exchanges and real estate, land, loans and private equity are harder. The "
         "lecturer suggested that tests may fail because they do not use the real market portfolio. Gadzinski, "
         "Schuller and Vacchino (2021) try to estimate it. Lecture 10.</p>"
         "<p><b>Remember:</b> the true market portfolio cannot be fully measured.</p>",
)

statisk(
    "bnd-vd04", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "NBIM's holdings compared with the global market portfolio.",
        "In the global market portfolio, listed equity is a small part; real estate, private equity and loans are "
        "each larger.",
        "<p>Compare NBIM's mix with the global mix.</p>",
    ),
    q="<p>NBIM describes its strategy as close to passive. Compared with the global market portfolio estimated by "
      "Gadzinski, Schuller and Vacchino, NBIM's asset allocation is:</p>",
    alternativer=[
        R("Tilted towards listed equity"),
        F("A close copy of it", "The lecturer said it is nothing like the market portfolio."),
        F("Tilted towards real estate", "Real estate is a small part of NBIM's fund."),
        F("Tilted towards loans", "NBIM holds no large loan portfolio."),
    ],
    kort="<p><b>Tilted towards listed equity.</b> Globally, listed equity is a small share of all capital.</p>",
    full="<p>Gadzinski, Schuller and Vacchino (2021) estimate the global market portfolio: real estate and land, "
         "private equity and loans each outweigh listed equity. NBIM held mostly equity, then fixed income, with small "
         "real estate and renewable energy infrastructure portfolios. A quasi-passive investor would be expected to "
         "look like the market portfolio, but NBIM does not. Lecture 10.</p>"
         "<p><b>Remember:</b> quasi-passive, yet heavy in listed equity.</p>",
)

# ---------------------------------------------------------------- eiendom og grønne bygg

janei(
    "bnd-vj07", tema="obligasjoner",
    q="<p>In the PRI's phases for direct real estate investors, does engaging with tenants belong to the ownership "
      "phase?</p>",
    ja=True,
    felle="<p>Tenants are there while the investor owns and manages the building.</p>",
    kort="<p><b>Yes.</b> Ownership covers managing the asset, external property managers and engagement with "
         "tenants.</p>",
    full="<p>The PRI follows a direct real estate investor through four phases. Deal sourcing: identify material ESG "
         "issues in screening, due diligence and planning. Investment decision: communicate them to the investment "
         "committee and assess their impact on valuation. Ownership: include ESG in managing the asset, use of "
         "external property managers and engagement with tenants. Sale: add value when the asset is sold. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> tenants are an ownership matter.</p>",
    hjelp=hjelp3("The PRI's phases for direct real estate.",
                 "Four phases run from finding a deal to selling the asset.",
                 "<p>Ask when the investor deals with the people using the building.</p>"),
)

statisk(
    "bnd-vk12", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The PRI's real estate phases.",
        "Each phase has its own ESG task. One phase is about bringing material issues to the people who approve "
        "the deal.",
        "<p>Ask when the investment committee sees the ESG issues.</p>",
    ),
    q="<p>In the PRI's real estate phases, assessing how material ESG issues affect valuation for the investment "
      "committee belongs to:</p>",
    alternativer=[
        R("The investment decision"),
        F("Deal sourcing", "Deal sourcing identifies the issues in screening and due diligence."),
        F("Ownership", "Ownership is about managing the asset after purchase."),
        F("Sale", "Sale is about adding value when the asset is sold."),
    ],
    kort="<p><b>The investment decision.</b> Material issues go to the committee with their valuation "
         "impact.</p>",
    full="<p>Deal sourcing: identify material ESG issues during screening, due diligence and planning of new "
         "developments and major renovations. Investment decision: communicate material issues to the investment "
         "committee and assess their impact on valuation. Ownership: manage the asset with ESG in mind. Sale: add "
         "value at exit. Lecture 10.</p>"
         "<p><b>Remember:</b> find, decide, own, sell.</p>",
)

statisk(
    "bnd-vk13", tema="obligasjoner", type="fakta",
    hjelp=hjelp3(
        "The World Green Building Council's view of green buildings.",
        "The council argues that green buildings matter for more than emissions, from health to partnerships.",
        "<p>Pick the alternative that covers a broad set of global goals.</p>",
    ),
    q="<p>The World Green Building Council links green buildings to:</p>",
    alternativer=[
        R("Nine of the Sustainable Development Goals"),
        F("The six EU Taxonomy objectives", "The Taxonomy is EU regulation, not the council's framing."),
        F("The four TCFD pillars", "The TCFD pillars are a reporting framework."),
        F("Climate action alone", "The council's point is that buildings matter for more than climate."),
    ],
    kort="<p><b>Nine SDGs.</b> From health and clean energy to climate action and partnerships.</p>",
    full="<p>The World Green Building Council links green buildings to nine of the Sustainable Development Goals, "
         "including good health and well-being, affordable and clean energy, decent work, industry and "
         "infrastructure, responsible consumption, climate action and partnerships. The lecturer used it to show "
         "that real estate matters for the social side too, such as affordable housing. Lecture 10.</p>"
         "<p><b>Remember:</b> green buildings touch many SDGs, not only climate.</p>",
)

statisk(
    "bnd-vd05", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Recognising the PRI's real estate phases in practice.",
        "The last phase is about getting paid for the ESG work when the investor exits.",
        "<p>Ask at which point a buyer pays for the building's qualities.</p>",
    ),
    q="<p>A property fund expects buyers to pay more for its office building because of its strong energy rating and "
      "a green certificate. In the PRI's real estate phases, this value is captured at:</p>",
    alternativer=[
        R("Sale"),
        F("Deal sourcing", "Deal sourcing is before the purchase, when issues are identified."),
        F("Investment decision", "The investment decision is when the committee approves the purchase."),
        F("Ownership", "Ownership is when the asset is managed; the buyer pays at exit."),
    ],
    kort="<p><b>Sale.</b> The last phase adds value when the asset is sold.</p>",
    full="<p>The PRI's four phases for direct real estate investors are deal sourcing, investment decision, ownership "
         "and sale. ESG work during ownership, such as energy efficiency and certification with BREEAM or LEED, pays "
         "off at sale if buyers value it. The lecturer noted that energy ratings already affect property deals and "
         "mortgages. Lecture 10.</p>"
         "<p><b>Remember:</b> the ESG premium is collected at sale.</p>",
)

# ---------------------------------------------------------------- stat mot selskap

janei(
    "bnd-vj08", tema="obligasjoner",
    q="<p>In Schoenmaker and Schramade's table, are shareholder rights a governance issue that matters mostly for "
      "corporate bonds?</p>",
    ja=True,
    felle="<p>States have no shareholders. Shareholder rights are a firm-level governance issue.</p>",
    kort="<p><b>Yes.</b> Shareholder rights sit with incentives, audit and board issues under mostly corporate.</p>",
    full="<p>Schoenmaker and Schramade sort ESG issues for bonds into three groups. Governance mostly for sovereigns: "
         "institutional strength, corruption, regime stability, civil liberties, rule of law, regulatory quality. "
         "Governance mostly for corporates: shareholder rights, incentives, audit, board expertise, independent "
         "directors, business integrity. Shared: financial policy and accounting standards. Lecture 10.</p>"
         "<p><b>Remember:</b> governance of a firm is boards and owners; of a state, institutions.</p>",
    hjelp=hjelp3("Sovereign versus corporate governance issues for bonds.",
                 "Governance means different things for a state and for a firm.",
                 "<p>Ask whether a country has shareholders.</p>"),
)

statisk(
    "bnd-vk14", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Social issues for sovereign versus corporate bonds.",
        "Sovereign social issues are about the population as a whole. Corporate ones are about the firm's own "
        "relations.",
        "<p>Find the issue that describes a whole country's people.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's table, which social issue matters mostly for sovereign bonds?</p>",
    alternativer=[
        R("Demographic change"),
        F("Diversity", "Diversity is listed as mostly corporate."),
        F("Consumer relations", "Consumer relations are listed as mostly corporate."),
        F("Employee relations", "Employee relations are listed as mostly corporate."),
    ],
    kort="<p><b>Demographic change.</b> An ageing population is a risk for a country's bonds.</p>",
    full="<p>Social issues mostly for sovereigns: political freedoms, demographic change, employment, poverty, crime "
         "and food security. Mostly for corporates: product responsibility, diversity and relations with employees, "
         "community and consumers. Shared: human rights, education and human capital, health and safety. The "
         "lecturer used ageing populations as an example of sovereign risk. Lecture 10.</p>"
         "<p><b>Remember:</b> demographics are a country's issue.</p>",
)

statisk(
    "bnd-vk15", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The shared column in Schoenmaker and Schramade's table.",
        "Some ESG issues are listed as mostly sovereign, some as mostly corporate and some as relevant to both.",
        "<p>Ask whether human rights concern states, firms or both.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's table of ESG issues for bonds, human rights are listed as relevant for:</p>",
    alternativer=[
        R("Both corporate and sovereign bonds"),
        F("Mostly sovereign bonds", "Human rights are in the shared column, not the sovereign one."),
        F("Mostly corporate bonds", "Human rights are in the shared column, not the corporate one."),
        F("Neither, being a matter for equity", "The table is about bonds and human rights are on it."),
    ],
    kort="<p><b>Both.</b> Human rights sit in the shared social column with education and health and "
         "safety.</p>",
    full="<p>The shared column has climate change, biodiversity, energy, pollution and natural resources (E), human "
         "rights, education and human capital, health and safety (S) and financial policy and accounting standards "
         "(G). The lecturer linked human rights and child labour to corporate bonds through earlier cases; for "
         "states they are a matter of policy. Lecture 10.</p>"
         "<p><b>Remember:</b> human rights matter to firms and to states.</p>",
)

# ---------------------------------------------------------------- bærekraftig infrastruktur

janei(
    "bnd-vj09", tema="obligasjoner",
    q="<p>Is a social licence to operate among the ESG considerations for infrastructure investments?</p>",
    ja=True,
    felle="<p>Infrastructure depends on acceptance from local communities, which is what a social licence means.</p>",
    kort="<p><b>Yes.</b> The social licence to operate is listed with health and safety standards.</p>",
    full="<p>Infrastructure was covered by a video on the sustainable infrastructure imperative. The textbook page on "
         "the slides lists a social licence to operate and health and safety standards among the ESG considerations. "
         "Sustainable infrastructure is underinvested because it works like a public good, which blended finance "
         "tries to fix. Lecture 10.</p>"
         "<p><b>Remember:</b> infrastructure needs the community's acceptance.</p>",
    hjelp=hjelp3("ESG considerations in infrastructure.",
                 "Large projects affect local communities and workers directly.",
                 "<p>Ask whether acceptance by local communities is an ESG issue.</p>"),
)

statisk(
    "bnd-vk16", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Why private firms underinvest in sustainable infrastructure.",
        "Some goods benefit everyone while the investor pays alone.",
        "<p>Compare who gets the benefits with who pays.</p>",
    ),
    q="<p>The benefits of sustainable infrastructure are shared widely, while:</p>",
    alternativer=[
        R("The extra cost falls on the investor"),
        F("The cost is shared by all users", "If users shared the cost, there would be no underinvestment."),
        F("The returns beat those of brown projects", "Higher returns would attract private money."),
        F("The risks are lower than elsewhere", "Developing-country projects carry high perceived risk."),
    ],
    kort="<p><b>The investor bears the cost.</b> Shared benefits and private costs lead to underinvestment.</p>",
    full="<p>The lecturer linked sustainable infrastructure to public goods: everyone shares the output, but the firm "
         "bears the cost and building sustainably costs more. So private firms invest too little. In developing "
         "countries the perceived physical, legal and institutional risks add to this. Blended finance, with "
         "governments backing projects, addresses the gap. Lecture 10.</p>"
         "<p><b>Remember:</b> public benefits, private costs.</p>",
)

statisk(
    "bnd-vd06", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Recognising blended finance in practice.",
        "Public money takes on part of the risk so that private money will come in.",
        "<p>Ask who carries the first losses and who is drawn in.</p>",
    ),
    q="<p>A development bank guarantees part of the losses on a solar park in a low-income country, so that pension "
      "funds will invest alongside it. This is an example of:</p>",
    alternativer=[
        R("Blended finance"),
        F("A sustainability-linked loan", "A sustainability-linked loan ties the margin to the borrower's targets."),
        F("A green bond", "A green bond earmarks bond proceeds; here the key is a public guarantee."),
        F("A catastrophe bond", "A catastrophe bond transfers disaster risk to investors."),
    ],
    kort="<p><b>Blended finance.</b> Public backing lowers the risk private investors face.</p>",
    full="<p>Blended finance means governments or public bodies backing projects so private investors face less risk. "
         "It addresses the underinvestment in sustainable infrastructure, which works like a public good and the "
         "high perceived risk in developing countries. If everything goes wrong, private investors still get some "
         "return, which makes them willing to invest. Lecture 10.</p>"
         "<p><b>Remember:</b> public money takes risk, private money follows.</p>",
)

# ---------------------------------------------------------------- use of proceeds mot SLB

janei(
    "bnd-vj10", tema="obligasjoner",
    q="<p>Can a sustainability-linked bond's coupon fall if the issuer meets its sustainability targets?</p>",
    ja=True,
    felle="<p>The link can run both ways: a higher coupon after a miss or a lower coupon after a hit.</p>",
    kort="<p><b>Yes.</b> The coupon is tied to the targets: missing raises it, meeting can lower it.</p>",
    full="<p>A sustainability-linked bond is a general purpose bond whose financial terms, typically the coupon, are "
         "linked to sustainability performance targets. The lecturer described two ways it functions: a higher "
         "coupon if the firm misses the target, or a lower coupon if it meets it. The money itself is not "
         "earmarked. Lecture 10.</p>"
         "<p><b>Remember:</b> SLB: the coupon follows the targets.</p>",
    hjelp=hjelp3("How a sustainability-linked bond rewards or penalises.",
                 "The bond's financial terms move with the issuer's sustainability performance.",
                 "<p>Ask whether the incentive can be a reward as well as a penalty.</p>"),
)

statisk(
    "bnd-vk17", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Green bonds compared with social bonds.",
        "Both are use-of-proceeds bonds with the same mechanics. They differ in what the money funds.",
        "<p>Ask what changes when “green” is replaced by “social”.</p>",
    ),
    q="<p>Under ICMA's principles, a social bond and a green bond differ mainly in:</p>",
    alternativer=[
        R("The kind of project the proceeds fund"),
        F("Whether the coupon is tied to targets", "Neither ties its coupon to targets; that is an SLB."),
        F("Whether reporting is required", "Both are use-of-proceeds bonds with reporting."),
        F("Whether the EU regulates them", "Both fall under ICMA's voluntary principles."),
    ],
    kort="<p><b>The kind of project.</b> Environmental benefits for green, positive social outcomes for "
         "social.</p>",
    full="<p>Green, social and sustainability bonds are all use-of-proceeds bonds. Green bonds fund new and existing "
         "projects with environmental benefits, social bonds projects with positive social outcomes and "
         "sustainability bonds a combination of the two. The sustainability-linked bond is the odd one out: no "
         "earmarking, coupon tied to targets. The lecturer said these bond types will definitely be on the exam. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> same mechanics, different projects.</p>",
)

statisk(
    "bnd-vk18", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "What a labelled bond tells investors that a conventional bond does not.",
        "A conventional issuer need not say what the money is for. A green bond issuer must.",
        "<p>Ask what investors learn about the money in a green bond.</p>",
    ),
    q="<p>Compared with a conventional bond, a green bond lowers information asymmetry because investors know:</p>",
    alternativer=[
        R("How the money will be spent"),
        F("The issuer's future share price", "No bond tells investors the future share price."),
        F("The bond's future credit rating", "Ratings can change over the bond's life."),
        F("Who else holds the bond", "The investor base is not disclosed by the label."),
    ],
    kort="<p><b>How the money is spent.</b> The issuer names the projects and keeps the proceeds separate.</p>",
    full="<p>For a conventional bond, the issuer need not tell investors what the money is for. For green, social and "
         "sustainability bonds, the issuer must specify the projects and keep the proceeds in a separate account. "
         "The lecturer said this means less information asymmetry, because investors know how the money is spent. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> a label tells investors where the money goes.</p>",
)

statisk(
    "bnd-vd07", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Classifying a labelled bond from its description.",
        "Ask whether the money is earmarked and, if so, for what kind of project.",
        "<p>Match the projects funded to the bond types.</p>",
    ),
    q="<p>A hospital group issues a bond, commits all of the money to new clinics in underserved areas and reports "
      "yearly on patients treated. This is a:</p>",
    alternativer=[
        R("Social bond"),
        F("Green bond", "A green bond funds projects with environmental benefits."),
        F("Sustainability-linked bond", "An SLB does not earmark the money; its coupon follows targets."),
        F("Sustainability bond", "A sustainability bond funds a combination of green and social projects."),
    ],
    kort="<p><b>A social bond.</b> Earmarked proceeds for projects with positive social outcomes.</p>",
    full="<p>Use-of-proceeds bonds are classified by what they fund: green bonds environmental projects, social bonds "
         "projects with positive social outcomes, sustainability bonds a mix of both. Clinics for underserved areas "
         "are a social project and the money is earmarked, so it is a social bond under ICMA's Social Bond "
         "Principles. Lecture 10.</p>"
         "<p><b>Remember:</b> earmarked for social outcomes = social bond.</p>",
)

# ---------------------------------------------------------------- hvorfor obligasjoner betyr noe

janei(
    "bnd-vj11", tema="obligasjoner",
    q="<p>Is engagement with issuers on ESG issues reserved for shareholders?</p>",
    ja=False,
    felle="<p>Engagement is one of the reasons bonds matter for sustainability: bondholders can engage too.</p>",
    kort="<p><b>No.</b> Bondholders can engage with issuers as well.</p>",
    full="<p>The five reasons bonds matter for sustainability: maturity (issuers must refinance), market size (larger "
         "than equities), shorting “bad” bonds, engagement and signaling. Large bond investors can engage with "
         "issuers just as shareholders can, even without voting rights. Lecture 10.</p>"
         "<p><b>Remember:</b> bondholders engage too.</p>",
    hjelp=hjelp3("Who can engage with companies on ESG.",
                 "Engagement is listed as one of the reasons bonds matter for sustainability.",
                 "<p>Ask whether bond investors are on that list.</p>"),
)

statisk(
    "bnd-vk19", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Why bond maturity gives investors leverage.",
        "Bonds expire. Shares do not.",
        "<p>Ask what an issuer must do when a bond expires.</p>",
    ),
    q="<p>Bond maturity gives investors leverage over issuers on ESG because:</p>",
    alternativer=[
        R("Issuers must come back to refinance"),
        F("Bondholders vote at each annual meeting", "Bondholders do not have shareholder votes."),
        F("Coupons rise automatically with ESG scores", "Coupons are fixed unless the bond is sustainability-linked."),
        F("Maturity lets investors short the bonds", "Shorting is a separate reason, not tied to maturity."),
    ],
    kort="<p><b>Refinancing.</b> At each new issue, investors can set terms or refuse to buy.</p>",
    full="<p>Bonds expire, so issuers have to refinance. If a firm has not done a good enough job, it may struggle to "
         "get refinanced, which disciplines it. The lecturer contrasted this with passive equity investors, who "
         "track indexes and have few disciplinary tools. The other reasons are market size, shorting, engagement and "
         "signaling. Lecture 10.</p>"
         "<p><b>Remember:</b> maturity means a new negotiation.</p>",
)

statisk(
    "bnd-vd08", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "The five reasons bonds matter for sustainability, in practice.",
        "Maturity, market size, shorting bad bonds, engagement and signaling. One is about what issuing tells the "
        "market.",
        "<p>Ask what the firm wants investors to infer.</p>",
    ),
    q="<p>A firm with no green record issues its first green bond and its share price rises on the announcement. "
      "Which reason why bonds matter for sustainability does this illustrate?</p>",
    alternativer=[
        R("Signaling"),
        F("Market size", "Market size is about the bond market being larger than equities."),
        F("Shorting bad bonds", "Shorting is what investors do to firms they see as bad."),
        F("Refinancing at maturity", "Refinancing is about investors setting terms when bonds expire."),
    ],
    kort="<p><b>Signaling.</b> Issuing a green bond tells the market the firm is committed.</p>",
    full="<p>Signaling is the fifth reason bonds matter for sustainability. Flammer (2021) supports it: the stock "
         "reaction to green bond announcements is positive, strongest for first-time issuers and certified bonds "
         "and issuers then improve their environmental performance. The other reasons are maturity, market size, "
         "shorting bad bonds and engagement. Lecture 10.</p>"
         "<p><b>Remember:</b> a first green bond is a signal.</p>",
)

# ---------------------------------------------------------------- NYTT: gjeld og egenkapital som opsjoner

janei(
    "bnd-vj12", tema="obligasjoner",
    q="<p>Does a debt holder's payoff stop rising once the firm's asset value exceeds the face value of debt?</p>",
    ja=True,
    felle="<p>Above the face value, the debt holder is simply paid in full. Extra asset value goes to equity.</p>",
    kort="<p><b>Yes.</b> The payoff is capped at the face value, like a safe claim minus a put.</p>",
    full="<p>The debt holder's payoff is min(V, D): the asset value V below the face value D and D above it. In "
         "option terms, debt is like a safe claim on D plus a short put on the firm's assets with strike D. Equity is "
         "like a call on the assets with strike D. The lecturer said she might ask which instrument each payoff "
         "looks like. Lecture 10.</p>"
         "<p><b>Remember:</b> debt is capped at D.</p>",
    hjelp=hjelp3("The shape of the debt holder's payoff.",
                 "Debt holders are promised the face value and get less only if the assets fall short.",
                 "<p>Ask what extra asset value above the face value does for them.</p>"),
)

janei(
    "bnd-vj13", tema="obligasjoner",
    q="<p>Is holding a firm's debt like buying a put option on the firm's assets?</p>",
    ja=False,
    felle="<p>The debt holder loses when assets fall, so the put sits on the other side: it is sold, not "
          "bought.</p>",
    kort="<p><b>No.</b> Debt is like a safe claim on the face value plus a short (sold) put.</p>",
    full="<p>A bought put gains when the asset value falls. A debt holder loses when it falls below the face value. "
         "So debt equals a safe claim on D minus a put on the assets with strike D: the debt holder has in effect "
         "sold the put to the equity holders. Equity is like a call. The lecturer flagged this as a possible exam "
         "question on general finance terms. Lecture 10.</p>"
         "<p><b>Remember:</b> debt = safe claim + short put.</p>",
    hjelp=hjelp3("Debt in option terms.",
                 "A bought put gains when the underlying falls. Check what happens to debt holders when assets fall.",
                 "<p>Compare the direction of the two payoffs.</p>"),
)

statisk(
    "bnd-vk20", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The face value of debt in the option view of the firm.",
        "Equity pays off only when assets exceed what is owed. Every option has a level that decides whether it "
        "pays.",
        "<p>Ask which option term marks the point where the payoff starts.</p>",
    ),
    q="<p>In the option view of debt and equity, the face value of debt plays the role of:</p>",
    alternativer=[
        R("The strike price"),
        F("The option premium", "The premium is the price paid for an option."),
        F("The underlying asset", "The underlying is the firm's asset value."),
        F("The maturity date", "The maturity is when the debt falls due, not its amount."),
    ],
    kort="<p><b>The strike price.</b> Equity pays off only above D, as a call pays off only above its "
         "strike.</p>",
    full="<p>Equity at maturity is max(V − D, 0), the payoff of a call on the firm's assets V with strike D. Debt is "
         "min(V, D), a safe claim on D minus a put with the same strike. The firm's assets are the underlying and the "
         "debt's maturity is the expiry. Lecture 10.</p>"
         "<p><b>Remember:</b> D is the strike.</p>",
)

statisk(
    "bnd-vk21", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Debt as a combination of instruments.",
        "Debt pays the face value unless the assets fall short. Write that shortfall as an option.",
        "<p>Ask which option pays out when assets fall below the face value and who is on the losing side.</p>",
    ),
    q="<p>In option terms, a debt holder's position equals a safe claim on the face value plus:</p>",
    alternativer=[
        R("A short put on the firm's assets"),
        F("A long call on the firm's assets", "A long call on the assets is the equity holders' position."),
        F("A long put on the firm's assets", "A long put gains when assets fall, while debt holders lose."),
        F("A short call on the firm's shares", "The option is on the firm's assets and it is a put."),
    ],
    kort="<p><b>A short put.</b> When assets fall below D, the debt holder bears the shortfall, like a put "
         "writer.</p>",
    full="<p>Debt pays min(V, D) = D − max(D − V, 0): the face value minus the payoff of a put with strike D. The "
         "debt holder has sold that put. Equity is max(V − D, 0), a call. This is why ESG matters for bonds through "
         "the downside: the debt holder bears losses below D but gains nothing above it. Lecture 10.</p>"
         "<p><b>Remember:</b> debt = D minus a put.</p>",
)

statisk(
    "bnd-vd09", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Choosing the claim that matches an investor's wish, in option terms.",
        "One claim shares in all the upside and can lose everything. The other is capped.",
        "<p>Ask which claim has unlimited upside and which option has that shape.</p>",
    ),
    q="<p>An investor wants full exposure to the upside if a firm's green transition succeeds and accepts losing "
      "everything if the firm fails. In option terms, which claim fits?</p>",
    alternativer=[
        R("Equity, which is like a call option"),
        F("Debt, which is like a long put", "Debt is capped at the face value and is like a short put."),
        F("Debt, which is like a call option", "Debt has no unlimited upside, so it is not a call."),
        F("Equity, which is like a short put", "A short put has a capped upside, the shape of debt."),
    ],
    kort="<p><b>Equity, a call.</b> Equity keeps all value above the debt and is worth zero below it.</p>",
    full="<p>Equity pays max(V − D, 0): zero if the firm fails and everything above D if it succeeds. That is a call "
         "on the firm's assets with strike D. Debt pays min(V, D), capped at D, which is a safe claim minus a put. "
         "An investor who wants the upside from a successful transition should hold equity. Lecture 10.</p>"
         "<p><b>Remember:</b> upside lovers hold the call.</p>",
)

# ---------------------------------------------------------------- NYTT: grønnvasking i SLB

janei(
    "bnd-vj14", tema="obligasjoner",
    q="<p>Can a sustainability-linked bond be greenwashed by setting targets the issuer would meet anyway?</p>",
    ja=True,
    felle="<p>An easy target triggers no penalty, so the label promises more than it delivers.</p>",
    kort="<p><b>Yes.</b> The issuer sets the target, so it can choose one it would hit without the bond.</p>",
    full="<p>The lecturer warned about sustainability-linked bonds: the company sets the target and the company "
         "measures it. A firm could set a 5% emissions cut it would make anyway and still call the bond "
         "sustainable. Discipline comes from the market (investors may refuse easy targets), certification agents "
         "and, in the EU, regulation. Lecture 10.</p>"
         "<p><b>Remember:</b> self-set targets leave room for greenwashing.</p>",
    hjelp=hjelp3("Greenwashing risk in sustainability-linked bonds.",
                 "The bond's incentive works only if the target is demanding.",
                 "<p>Ask what an easy target does to the incentive.</p>"),
)

janei(
    "bnd-vj15", tema="obligasjoner",
    q="<p>In a sustainability-linked bond, are the sustainability performance targets typically set by the "
      "investors?</p>",
    ja=False,
    felle="<p>The issuer sets the targets, which is the source of the greenwashing worry.</p>",
    kort="<p><b>No.</b> The issuer sets its own targets and also measures them.</p>",
    full="<p>In a sustainability-linked bond, the issuer chooses its sustainability performance targets and the "
         "issuer measures progress. The lecturer called this the room for greenwashing. Investors discipline it by "
         "not buying bonds with targets that are too easy and third-party certification adds an outside check. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> the issuer sets the bar.</p>",
    hjelp=hjelp3("Who sets the targets in a sustainability-linked bond.",
                 "Think about who designs and issues the bond.",
                 "<p>Ask who writes the bond's terms before investors buy it.</p>"),
)

statisk(
    "bnd-vk22", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Market discipline on sustainability-linked bond targets.",
        "Issuers need buyers. Investors decide whether the targets are credible.",
        "<p>Ask what investors can do if the targets look too easy.</p>",
    ),
    q="<p>Which force can discipline an issuer that sets sustainability-linked targets that are too easy to "
      "meet?</p>",
    alternativer=[
        R("Investors refusing to buy the bonds"),
        F("Shareholder votes on the coupon", "Shareholders do not vote on bond coupons."),
        F("Higher credit ratings for easy targets", "Ratings do not reward easy targets."),
        F("Use-of-proceeds reporting rules", "An SLB does not earmark proceeds, so these rules do not bite."),
    ],
    kort="<p><b>Investors refusing to buy.</b> The market can sense easy targets and make issuance hard.</p>",
    full="<p>The lecturer: “the market is not stupid”. If targets are set so easy to meet, investors may not buy and "
         "issuance becomes difficult. That gives issuers an incentive to set reasonable targets. Certification "
         "agents and later regulation add further checks. Lecture 10.</p>"
         "<p><b>Remember:</b> easy targets, few buyers.</p>",
)

statisk(
    "bnd-vk23", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "Why sustainability-linked bonds are open to greenwashing.",
        "The bond's incentive depends on targets. Ask who controls them.",
        "<p>Find the alternative about how the targets are set and checked.</p>",
    ),
    q="<p>Why is a sustainability-linked bond especially open to greenwashing?</p>",
    alternativer=[
        R("The issuer sets and measures its own targets"),
        F("Its proceeds go to unverified green projects", "An SLB does not earmark proceeds at all."),
        F("Its coupon can never change", "The coupon changes with the targets."),
        F("It is banned under EU regulation", "SLBs are not banned; the EU standard is for green bonds."),
    ],
    kort="<p><b>Self-set, self-measured targets.</b> The issuer controls both the bar and the measurement.</p>",
    full="<p>In a sustainability-linked bond, the money is not earmarked; the coupon follows sustainability "
         "performance targets. The issuer sets those targets and measures them, so it can pick easy ones. Market "
         "discipline, certification agents and regulation are the counterweights. Lecture 10.</p>"
         "<p><b>Remember:</b> who sets the target controls the label.</p>",
)

statisk(
    "bnd-vd10", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Outside checks on labelled bonds.",
        "Investors cannot check every project or target themselves. The market relies on someone else.",
        "<p>Ask which alternative brings in an independent party.</p>",
    ),
    q="<p>An issuer sets its own sustainability target, measures it itself and calls the bond sustainable. Investors "
      "doubt the claim and want assurance before buying. Which tool addresses this?</p>",
    alternativer=[
        R("Third-party certification of the bond"),
        F("A higher coupon at issue", "A higher coupon pays investors more but checks nothing."),
        F("A credit rating upgrade", "A credit rating measures default risk, not the target."),
        F("A longer maturity", "Maturity does not verify the target."),
    ],
    kort="<p><b>Third-party certification.</b> An outside agent stamps the bond, so it is not only the issuer's "
         "claim.</p>",
    full="<p>The lecturer described certification agents that put a stamp on a bond saying it is green, so it is not "
         "only the company's claim. Flammer (2021) found the strongest stock reaction for green bonds certified by "
         "third parties, since such a signal is harder to fake. Investors do not have time to check every project or "
         "target themselves. Lecture 10.</p>"
         "<p><b>Remember:</b> certification replaces trust with a check.</p>",
)

statisk(
    "bnd-vd11", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Where greenwashing can hide in each kind of labelled bond.",
        "A green bond earmarks money for projects. A sustainability-linked bond ties the coupon to targets.",
        "<p>Ask what the issuer could fake in each design.</p>",
    ),
    q="<p>Which statement correctly distinguishes greenwashing risk in a sustainability-linked bond from that in a "
      "green bond?</p>",
    alternativer=[
        R("SLB: easy self-set targets; green bond: projects not truly green"),
        F("SLB: misused earmarked proceeds; green bond: easy coupon targets", "This swaps the two designs."),
        F("Neither can be greenwashed once listed", "Listing does not remove greenwashing risk."),
        F("Both are fully protected by EU regulation", "ICMA's principles are voluntary; the EU standard covers green "
          "bonds."),
    ],
    kort="<p><b>Targets for SLBs, projects for green bonds.</b> Each can be faked where its promise lies.</p>",
    full="<p>A green bond promises that the money goes to green projects, so greenwashing means projects that are not "
         "really green; the GBP and certification guard against that. A sustainability-linked bond promises "
         "performance against targets, so greenwashing means targets that are too easy, set and measured by the "
         "issuer. Lecture 10.</p>"
         "<p><b>Remember:</b> green bonds can fake projects, SLBs can fake ambition.</p>",
)

# ---------------------------------------------------------------- NYTT: ansvarlige investeringer på tvers av aktivaklasser

janei(
    "bnd-vj16", tema="obligasjoner",
    q="<p>In the PRI's 2016 data, was responsible investment more widespread in listed equity than in sovereign, "
      "supranational and agency bonds?</p>",
    ja=True,
    felle="<p>Listed equity was in the top band, SSA bonds in a lower band.</p>",
    kort="<p><b>Yes.</b> 75 to 100% of managers did some in listed equity, against 50 to 75% in SSA bonds.</p>",
    full="<p>In PRI data from 2016, shown by Schoenmaker and Schramade, 75 to 100% of reporting managers did some "
         "responsible investment in listed equity, corporate fixed income and private equity. For property, "
         "securitised fixed income and sovereign, supranational and agency (SSA) bonds the share was 50 to 75%. "
         "Integration was uneven across asset classes. Lecture 10.</p>"
         "<p><b>Remember:</b> equity led, SSA bonds and property lagged.</p>",
    hjelp=hjelp3("Responsible investment across asset classes in PRI data.",
                 "The data sort asset classes into bands by how many managers do some responsible investment.",
                 "<p>Recall which band listed equity was in.</p>"),
)

janei(
    "bnd-vj17", tema="obligasjoner",
    q="<p>In the PRI's 2018 progress data, did listed equity show the largest rise in responsible investment?</p>",
    ja=False,
    felle="<p>Listed equity was flat. The largest rise was in a real asset class.</p>",
    kort="<p><b>No.</b> Listed equity was flat; farmland rose most and SSA and securitised bonds also rose.</p>",
    full="<p>The 2018 chart shows year-on-year progress in responsible investment for directly managed assets. SSA "
         "bonds rose 11.0 percentage points and securitised fixed income 9.2, while listed equity was flat. Farmland "
         "rose most, by 52.7 points. Listed equity was already high, so the catching up happened elsewhere. "
         "Lecture 10.</p>"
         "<p><b>Remember:</b> in 2018 the other classes caught up; equity stood still.</p>",
    hjelp=hjelp3("Progress in responsible investment by asset class.",
                 "An asset class that is already near the top has less room to rise.",
                 "<p>Recall where listed equity stood and how it moved.</p>"),
)

statisk(
    "bnd-vk24", tema="obligasjoner", type="fakta",
    hjelp=hjelp3(
        "Where responsible investment was less common in the earlier PRI data.",
        "Listed equity, corporate fixed income and private equity were in the top band. Three other classes were "
        "lower.",
        "<p>Find the class that was not in the top band.</p>",
    ),
    q="<p>In the PRI's 2016 data, responsible investment was least widespread in which of these?</p>",
    alternativer=[
        R("Property"),
        F("Listed equity", "Listed equity was in the top band, 75 to 100%."),
        F("Corporate fixed income", "Corporate fixed income was in the top band, 75 to 100%."),
        F("Private equity", "Private equity was in the top band, 75 to 100%."),
    ],
    kort="<p><b>Property.</b> It was in the lower band with securitised fixed income and SSA bonds.</p>",
    full="<p>PRI data from 2016: listed equity, corporate fixed income and private equity had responsible investment "
         "among 75 to 100% of reporting managers. Property, securitised fixed income and SSA bonds were at 50 to "
         "75%. By 2018 the lagging classes were catching up. Lecture 10.</p>"
         "<p><b>Remember:</b> property lagged equity in 2016.</p>",
)

statisk(
    "bnd-vk25", tema="obligasjoner", type="fakta",
    hjelp=hjelp3(
        "The largest rise in responsible investment in the later PRI progress data.",
        "The rises were measured in percentage points for directly managed assets. One real asset class stood "
        "out.",
        "<p>Recall which class jumped by far the most.</p>",
    ),
    q="<p>In the PRI's 2018 data on directly managed assets, which asset class saw the largest rise in responsible "
      "investment?</p>",
    alternativer=[
        R("Farmland"),
        F("Listed equity", "Listed equity was flat."),
        F("SSA bonds", "SSA bonds rose, but far less."),
        F("Securitised fixed income", "Securitised fixed income rose, but far less."),
    ],
    kort="<p><b>Farmland.</b> It rose by about 53 percentage points.</p>",
    full="<p>Year-on-year progress in 2018: farmland rose by 52.7 percentage points, SSA bonds by 11.0 and "
         "securitised fixed income by 9.2, while listed equity was flat. Asset classes that started low had the "
         "most room to catch up. Lecture 10.</p>"
         "<p><b>Remember:</b> farmland jumped, equity stood still.</p>",
)

statisk(
    "bnd-vk26", tema="obligasjoner", type="fakta",
    hjelp=hjelp3(
        "Asset classes where ESG integration was still small.",
        "Most large asset classes were close to fully integrating ESG. A few smaller ones lagged.",
        "<p>Pick the pair of smaller, specialised asset classes.</p>",
    ),
    q="<p>In the PRI data, which asset classes still showed little ESG integration?</p>",
    alternativer=[
        R("Commodities and hedge funds"),
        F("Listed equity and corporate bonds", "These were among the most integrated."),
        F("Private equity and listed equity", "These were in the top band."),
        F("Corporate bonds and private equity", "These were in the top band."),
    ],
    kort="<p><b>Commodities and hedge funds.</b> Integration there was small, but they are a small share of "
         "assets.</p>",
    full="<p>The lecturer read the PRI data as good news: most asset classes were already close to fully integrating "
         "ESG. Commodities and hedge funds were the exceptions, with very little integration, but they do not "
         "represent a large part of the asset base. Lecture 10.</p>"
         "<p><b>Remember:</b> commodities and hedge funds lag.</p>",
)

statisk(
    "bnd-vd12", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "What uneven responsible investment across asset classes means.",
        "The PRI data show different levels of ESG practice in different asset classes.",
        "<p>Pick the conclusion the data support and rule out claims about other things.</p>",
    ),
    q="<p>An investor sees that responsible investment is common in listed equity and corporate bonds but less so in "
      "property and sovereign bonds. What does this suggest?</p>",
    alternativer=[
        R("ESG integration is uneven across asset classes"),
        F("Listed equity holds most of global capital", "Real estate, private equity and loans each outweigh listed "
          "equity."),
        F("Sovereign bonds carry no ESG risk", "Sovereign bonds have their own ESG issues, such as rule of law."),
        F("Property lacks any ESG certification", "Property has BREEAM and LEED."),
    ],
    kort="<p><b>Uneven integration.</b> Responsible investment has spread further in some classes than others.</p>",
    full="<p>PRI data from 2016 show responsible investment by most managers in listed equity, corporate fixed income "
         "and private equity and less in property, securitised fixed income and SSA bonds. Since most capital is "
         "outside listed equity (Gadzinski, Schuller and Vacchino), sustainable finance has to reach these classes "
         "too. Lecture 10.</p>"
         "<p><b>Remember:</b> ESG has spread unevenly across asset classes.</p>",
)

# ---------------------------------------------------------------- tillegg

statisk(
    "bnd-vk27", tema="obligasjoner", type="begrep",
    hjelp=hjelp3(
        "The basic option terms behind the payoffs of debt and equity.",
        "A call and a put differ in which way the holder can trade the underlying at the strike.",
        "<p>Ask whether the holder of a call gains when the asset's value rises or falls.</p>",
    ),
    q="<p>A call option gives its holder the right to:</p>",
    alternativer=[
        R("Buy the underlying at the strike price"),
        F("Sell the underlying at the strike price", "The right to sell is a put option."),
        F("Receive a fixed coupon each year", "A fixed coupon is what a bond pays."),
        F("Vote at the annual general meeting", "Voting rights come with shares, not with options."),
    ],
    kort="<p><b>Buy at the strike.</b> A call pays off when the asset ends above the strike, like equity above the "
         "debt.</p>",
    full="<p>A call gives the right to buy the underlying at the strike price, so it pays off when the value ends "
         "above the strike. A put gives the right to sell at the strike and pays off when the value ends below it. "
         "Equity in a levered firm looks like a call on the firm's assets with the face value of debt as the strike. "
         "The lecturer said she may test such general finance terms. Lecture 10.</p>"
         "<p><b>Remember:</b> call = right to buy, put = right to sell.</p>",
)

statisk(
    "bnd-vd13", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "Matching a bond's purpose to ICMA's four voluntary sets.",
        "ICMA has separate sets for green projects, social projects, a mix of the two and bonds tied to targets.",
        "<p>Ask whether the money is earmarked and for which kinds of project.</p>",
    ),
    q="<p>An issuer wants one bond to fund both affordable housing and renewable energy, with all proceeds "
      "earmarked. Which of ICMA's voluntary sets fits?</p>",
    alternativer=[
        R("Sustainability Bond Guidelines"),
        F("Green Bond Principles", "The GBP cover environmental projects; housing is a social project."),
        F("Social Bond Principles", "The SBP cover social projects; renewable energy is environmental."),
        F("Sustainability-Linked Bond Principles", "An SLB does not earmark its proceeds."),
    ],
    kort="<p><b>The Sustainability Bond Guidelines.</b> Sustainability bonds fund a combination of green and social "
         "projects.</p>",
    full="<p>ICMA's four voluntary sets: the Green Bond Principles (environmental projects), the Social Bond "
         "Principles (projects with positive social outcomes), the Sustainability Bond Guidelines (a combination of "
         "green and social projects) and the Sustainability-Linked Bond Principles (no earmarking, coupon tied to "
         "targets). The EU's European Green Bond Standard is regulation. Lecture 10.</p>"
         "<p><b>Remember:</b> green plus social, earmarked = sustainability bond.</p>",
)

statisk(
    "bnd-vd14", tema="obligasjoner", type="tolkning",
    hjelp=hjelp3(
        "The last step in S&amp;P's corporate rating framework.",
        "After the anchor and the modifiers, S&amp;P adjusts for support the firm can expect from outside.",
        "<p>Ask who could step in if the subsidiary ran into trouble.</p>",
    ),
    q="<p>A small subsidiary of a large, cash-rich business group gets a better rating than its stand-alone figures "
      "suggest. In S&amp;P's corporate rating framework, this comes from:</p>",
    alternativer=[
        R("Group or government influence"),
        F("Country risk", "Country risk is about where the firm operates."),
        F("Comparable rating analysis", "Comparable ratings compare the firm with peers."),
        F("Liquidity", "Liquidity is the firm's own access to cash."),
    ],
    kort="<p><b>Group or government influence.</b> A parent with deep pockets can help, so the rating is "
         "adjusted.</p>",
    full="<p>S&amp;P builds the anchor from country risk, industry risk and competitive position, combined with cash "
         "flow and leverage. Modifiers follow: diversification, capital structure, financial policy, liquidity, "
         "management and governance, comparable ratings. Last comes group or government influence: a parent group or "
         "a state can support a firm in trouble. Lecture 10.</p>"
         "<p><b>Remember:</b> deep-pocketed parents lift the rating at the last step.</p>",
)
