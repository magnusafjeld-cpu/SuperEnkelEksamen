# -*- coding: utf-8 -*-
"""Eksamenstrening FIE459, eksamensuka pakke D: flervalg fra det foreleseren sa i timen.

   Forelesning 10 (obligasjoner), 11 (bank), 12 (forsikring) og 13 (koalisjoner),
   tolket fra tekstingen av opptak 10, 11 og 12 (opptak 11 fra 50:42 og opptak 12
   til 42:10 er forsikring, opptak 12 fra 42:10 er forelesning 13).

   bnd-l01 … bnd-l12, bnk-l01 … bnk-l12, ins-l01 … ins-l12, coa-l01 … coa-l12.
   Hvert svar er støttet av manualen (k10 til k13) eller foilene. Der timen gikk
   lenger enn manualen (videoene om parametrisk forsikring og Loorbach-intervjuet),
   står det i modulteksten under temaet.

   Spesifikasjon: docs/fie459-eksamensuke-spek.md og docs/fie459-trening-spek.md.
"""
from trening_lib import *  # noqa: F401,F403

# ============================================================== obligasjoner
B = "obligasjoner"

statisk(
    "bnd-l01", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the payoff diagrams for debt and equity that opened lecture 10 and the option position "
        "each one resembles.",
        "Plot each payoff against the firm's asset value at maturity, with the face value of debt D as the kink. "
        "A call pays the excess above a strike. A put pays the shortfall below it. Writing an option flips its payoff.",
        "<p><b>Step 1: what does equity get above D and below D?</b></p>"
        "<p><b>Step 2: what does debt get above D and below D?</b></p>"
        "<p><b>Step 3: match each shape with a long or short option position.</b> Which shape rises without a cap "
        "and which one is capped?</p>",
    ),
    q="<p>Lecture 10 opened with the payoffs of a firm's debt and equity at maturity, with the face value of debt "
      "D marked on the axis. The lecturer said the exam may ask which financial instrument each payoff "
      "resembles.</p><p>Which pairing matches what she said?</p>",
    alternativer=[
        R("Equity resembles a call on the firm's assets; debt resembles the face value plus a short put"),
        F("Equity resembles a put on the firm's assets; debt resembles a call with strike D",
          "A put gains when the asset value falls. Equity gains when the asset value rises above D."),
        F("Equity resembles a short call on the firm's assets; debt resembles a long put on those same assets",
          "A long put pays more the further the asset value falls. Debt holders lose when it falls below D."),
        F("Both resemble long calls, since both pay more when the asset value rises",
          "Debt does not pay more above D. Its payoff is capped at what the firm promised."),
    ],
    kort="<p><b>Equity is a call, debt is the face value plus a short put.</b> Equity keeps everything above D. "
         "Debt gets D above the kink and loses more the further the asset value falls below it.</p>",
    full="<p><b>The payoffs.</b> If the firm's assets end above D, debt holders get D and equity holders keep the "
         "rest. If they end below D, the firm defaults, equity gets nothing and debt holders take what is left. "
         "So equity has an open upside and a floor at zero: the shape of a call option with strike D.</p>"
         "<p><b>Debt.</b> The debt holder gets at most D and carries the losses below it. That is the face value "
         "minus the payoff of a put with strike D, so the lender has in effect written (shorted) a put.</p>"
         "<p><b>Why it matters here.</b> In lecture 10 the lecturer said the exam will also have some general "
         "finance questions and named this one: equity as a call, debt as debt outstanding plus a short put. It "
         "also explains why ESG enters bonds as downside risk: the bondholder gains nothing above D.</p>"
         "<p><b>The usual mix-up.</b> Reading the creditor as long the put. The creditor is the one who loses "
         "when assets fall, so the put is written, not bought.</p>"
         "<p><b>Remember:</b> equity is a call on the firm, debt is a capped claim with a short put.</p>",
)

statisk(
    "bnd-l02", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about credit migration risk: what a downgrade does to a fixed-coupon bond and when the holder "
        "feels it.",
        "A bond's coupon and face value are fixed. A downgrade raises the yield investors demand, so the market "
        "price falls. Ask whether each holder ever has to accept that market price.",
        "<p><b>Step 1: what changes after the downgrade, the promised payments or the price?</b></p>"
        "<p><b>Step 2: which fund collects the promised payments?</b></p>"
        "<p><b>Step 3: which fund has to trade at the new price?</b></p>",
    ),
    q="<p>Two pension funds hold the same fixed-coupon bond from Fjordkraft Industri. After a string of safety "
      "incidents, an agency downgrades the bond by one notch. Default is still unlikely. Fund North will hold "
      "the bond to maturity. Fund South must sell its bonds next month to meet payouts.</p>"
      "<p>Following lecture 10, which fund ends up with a realised loss from credit migration risk?</p>",
    alternativer=[
        R("Only Fund South, since it must sell at the lower price that follows the downgrade"),
        F("Fund North, because the downgrade lowers the coupons it receives until maturity",
          "The coupon is fixed by contract. A downgrade moves the price, not the promised payments."),
        F("Both funds, because a downgrade cuts the face value repaid at maturity",
          "The face value does not depend on the rating. What changes is the market price."),
        F("Neither fund, because a downgrade changes the default probability but not the bond's price",
          "A higher default risk raises the yield investors demand. With a fixed coupon, the price has to fall."),
    ],
    kort="<p><b>Fund South.</b> The downgrade lowers the market price. A holder who keeps the bond and is paid in "
         "full gets every coupon and the face value; a holder who must sell turns the price fall into a loss.</p>",
    full="<p><b>Credit migration risk.</b> It is the risk that the issuer's rating changes. In lecture 10 the "
         "lecturer called it very specific to bonds: after a downgrade the default risk is higher, investors "
         "want a higher yield and because the coupon is fixed the only thing that can adjust is the "
         "price.</p><p><b>The case.</b> She stressed that this need not worry a bondholder who holds to "
         "maturity while the firm stays sound: Fund North still receives its coupons and its face value. The "
         "loss is unrealised for North. Fund South has to sell next month at the lower price, so the loss "
         "becomes real.</p><p><b>The usual mix-ups.</b> Thinking a downgrade changes the coupon or the face "
         "value, or that it leaves the price alone. The payments are fixed, so the rating moves the yield and "
         "therefore the price.</p><p><b>Remember:</b> a downgrade hits the price; it becomes a realised loss "
         "for the holder who sells before maturity.</p>",
)

statisk(
    "bnd-l03", tema=B, type="paastand",
    hjelp=hjelp3(
        "This is about how one environmental issue, climate change, reaches both corporate and sovereign bonds in "
        "Schoenmaker &amp; Schramade's table.",
        "For a firm, ESG issues reach the bond through its cash flows, assets and default risk. For a country, they "
        "reach it through the economy that pays the debt: growth, public finances and stability.",
        "<p><b>Step 1: what would climate change do to a firm's assets and future cash flows?</b></p>"
        "<p><b>Step 2: what would it do to a country's economy?</b></p>"
        "<p><b>Step 3: drop options that borrow issues from the governance or social rows.</b></p>",
    ),
    q="<p>In Schoenmaker &amp; Schramade's table of ESG issues relevant to bonds, climate change sits in the column "
      "shared by corporate and sovereign issuers. In lecture 10 the lecturer explained how it reaches each kind of "
      "bond.</p><p>Which explanation matches hers?</p>",
    alternativer=[
        R("Firms: stranded assets and lower cash flows; countries: disasters that hurt growth"),
        F("For a firm through the rule of law; for a country through the board's climate expertise",
          "Rule of law is a sovereign governance issue and board expertise a corporate one. Neither is a climate "
          "channel."),
        F("For both only through reputation, since the payments on a bond are fixed by contract",
          "Fixed coupons do not protect against default. Climate change can hit cash flows and growth, not only "
          "reputation."),
        F("For a firm through demographic change; for a country through product stewardship",
          "Demographic change is a sovereign social issue and product stewardship a corporate one."),
    ],
    kort="<p><b>Stranded assets and cash flows for firms, disasters and growth for countries.</b> The same issue "
         "works through different channels for the two kinds of issuer.</p>",
    full="<p><b>The table.</b> Schoenmaker &amp; Schramade sort the ESG issues relevant to bonds into three groups: "
         "corporate and sovereign, mostly sovereign and mostly corporate. Climate change and biodiversity sit in "
         "the shared group.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer explained the shared entry. For a corporate bond, "
         "climate change can strand assets and cut future cash flows, which is the cash-flow channel from ESG "
         "integration in valuation. For a sovereign bond, it can bring more natural disasters, which hurt "
         "economic growth and so the country's ability to pay. She added that pollution reaches corporate bonds "
         "through operating costs, reputational costs and a weaker competitive position.</p>"
         "<p><b>The usual mix-up.</b> Mixing up the governance columns: rule of law and corruption are sovereign "
         "issues, board expertise and audit are corporate.</p>"
         "<p><b>Remember:</b> one issue can sit in both columns and still reach the two bonds through different "
         "channels.</p>",
)

statisk(
    "bnd-l04", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the steps in S&amp;P's corporate rating framework that the lecturer explained in lecture 10.",
        "S&amp;P starts from country risk, industry risk and competitive position, combines them with cash flow and "
        "leverage, then adjusts with modifiers such as diversification and comparable ratings. A last step "
        "looks at who stands behind the firm.",
        "<p><b>Step 1: list what is the same for the two firms.</b></p>"
        "<p><b>Step 2: find the one thing that differs.</b></p>"
        "<p><b>Step 3: match that difference with the step that captures it.</b></p>",
    ),
    q="<p>Two shipping firms in the same country have the same leverage, cash flow and competitive position. "
      "Havlinje is a stand-alone listed firm. Kystlinje is a subsidiary of a large, cash-rich business group with "
      "close ties to the state. S&amp;P gives Kystlinje the higher rating.</p>"
      "<p>Which step in S&amp;P's framework, as the lecturer explained it, best accounts for the gap?</p>",
    alternativer=[
        R("Group or government influence"),
        F("Comparable rating analysis",
          "Comparable rating analysis benchmarks a firm against its industry peers. Both firms share the same "
          "industry."),
        F("Country risk",
          "Country risk is about where a firm operates and both firms operate in the same country."),
        F("Diversification or portfolio effect",
          "This modifier concerns the spread of the firm's own products and activities, which the case does not "
          "separate."),
    ],
    kort="<p><b>Group or government influence.</b> A firm inside a group with deep pockets, or with close ties to "
         "the state, can get help if it runs into trouble, so its rating is adjusted upwards.</p>",
    full="<p><b>The framework.</b> S&amp;P Global Ratings builds a corporate rating from country risk, industry "
         "risk and competitive position, combined with cash flow and leverage. It then applies modifiers "
         "(diversification, capital structure, financial policy, liquidity, management and governance, "
         "comparable rating analysis) and finally adjusts for group or government influence.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer explained the last step in plain words: a subsidiary "
         "of a large business group can be helped by a parent with a deeper pocket and a state-owned firm or one "
         "close to the government can often get extra funding when it gets into trouble. That support lowers "
         "default risk.</p>"
         "<p><b>The case.</b> Everything else is equal, so only the parent and the state ties separate Kystlinje "
         "from Havlinje.</p>"
         "<p><b>The usual mix-up.</b> Comparable rating analysis also looks outside the firm, but at peers, not at "
         "who stands behind the firm. She also noted that governance is a named factor that students often "
         "neglect and practitioners do not.</p>"
         "<p><b>Remember:</b> a parent or the state behind a firm is the final adjustment in S&amp;P's rating.</p>",
)

statisk(
    "bnd-l05", tema=B, type="paastand",
    hjelp=hjelp3(
        "This is about what makes a green, social or sustainability bond different from an ordinary bond.",
        "Use-of-proceeds bonds earmark the money for eligible projects and track it. A sustainability-linked bond "
        "does not earmark the money; its terms follow targets. A conventional bond does neither.",
        "<p><b>Step 1: what must a conventional bond issuer tell investors about the money?</b></p>"
        "<p><b>Step 2: what changes for a green, social or sustainability bond?</b></p>"
        "<p><b>Step 3: drop options that describe a different family of bond.</b></p>",
    ),
    q="<p>In lecture 10 the lecturer stressed what fundamentally separates green, social and sustainability bonds "
      "from a conventional bond. She added that this part of the lecture will be covered in the final exam.</p>"
      "<p>Which statement captures the difference she described?</p>",
    alternativer=[
        R("The issuer must tell investors which projects the money funds and keep the proceeds apart"),
        F("The issuer pays a coupon that falls once it meets a sustainability target",
          "Terms that move with a target describe a sustainability-linked bond, which does not earmark the money."),
        F("A government guarantees the bond, so it carries less default risk than other bonds",
          "The label involves no government guarantee. It is about how the proceeds are used and reported."),
        F("The issuer may spend the money freely, but it must publish an ESG rating each year",
          "Spending the money freely is what a conventional bond allows. These bonds earmark it."),
    ],
    kort="<p><b>The money is earmarked and tracked.</b> A conventional issuer need not say what it does with the "
         "money; a green, social or sustainability bond issuer must name the projects and manage the proceeds "
         "separately.</p>",
    full="<p><b>Use of proceeds.</b> Following Sustainalytics (2019), green, social and sustainability bonds are "
         "use-of-proceeds bonds. Green bonds fund projects with environmental benefits, social bonds projects "
         "with positive social outcomes and sustainability bonds a combination of the two.</p>"
         "<p><b>What she stressed.</b> In lecture 10 the lecturer put the contrast in plain words. With a "
         "conventional bond the firm can raise money for anything, even to hold more cash and does not need to "
         "tell investors what it does with it. With these bonds the firm must specify the projects and put the "
         "proceeds in a separate account. She said this leaves less information asymmetry, since investors know "
         "how the money is spent. She said the bond types will be on the exam.</p>"
         "<p><b>The usual mix-up.</b> The sustainability-linked bond is the fourth type. It ties the coupon to "
         "targets and leaves the money free, the opposite logic.</p>"
         "<p><b>Remember:</b> use-of-proceeds bonds tie the money; sustainability-linked bonds tie the price.</p>",
)

statisk(
    "bnd-l06", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the weakness of sustainability-linked bonds that the lecturer pointed out and the check she "
        "said the market provides.",
        "In a sustainability-linked bond the issuer sets performance targets and the coupon moves with whether they "
        "are met. Ask who sets the target, who measures it and who can refuse to buy.",
        "<p><b>Step 1: would the coupon ever step up in this case?</b></p>"
        "<p><b>Step 2: what does that say about the incentive?</b></p>"
        "<p><b>Step 3: who outside the firm can still push back?</b></p>",
    ),
    q="<p>Bjørnstad Logistics issues a sustainability-linked bond. It sets its own target, a 5% cut in emissions "
      "over five years that its existing plans would deliver anyway. It also measures progress itself. If the "
      "target is missed, the coupon steps up.</p>"
      "<p>How did the lecturer in lecture 10 assess a bond like this?</p>",
    alternativer=[
        R("Room for greenwashing, though investors who spot an easy target can refuse to buy"),
        F("Little room for greenwashing, because the coupon step-up makes a weak target costly",
          "The step-up only bites if the target is missed. A target the firm meets anyway never triggers it."),
        F("It breaks ICMA's principles, because a sustainability-linked bond must earmark its proceeds",
          "Sustainability-linked bonds are general purpose bonds. Earmarking belongs to use-of-proceeds bonds."),
        F("Investors are protected, because the coupon falls if the target is missed",
          "This reverses the mechanism: missing the target raises the coupon."),
    ],
    kort="<p><b>Room for greenwashing, checked by the market.</b> The firm sets and measures its own target, so it "
         "can make it too easy. Investors who see this can stay away and make the issue hard to place.</p>",
    full="<p><b>The mechanism.</b> A sustainability-linked bond leaves the proceeds free and ties the coupon "
         "to sustainability performance targets: miss the target and the coupon steps up, meet it and the "
         "issuer pays less.</p><p><b>What she said.</b> In lecture 10 the lecturer told the class to think "
         "like a cynic. Who sets the target? The company. Who measures it? The company. So a firm can pick a "
         "target it would hit with or without the bond, which leaves room for greenwashing. But she added a "
         "disciplinary tool: the market is not stupid. If the target is too easy, investors may not buy and "
         "the issue becomes difficult, which pushes firms towards reasonable targets. Voluntary principles and"
         " third-party certifiers grew out of the same greenwashing problem.</p><p><b>The usual mix-ups.</b> "
         "Believing the step-up disciplines a target the firm meets anyway, reversing the step-up, or thinking"
         " these bonds must earmark proceeds.</p><p><b>Remember:</b> a self-set, self-measured target can be "
         "greenwashing; investors are the check.</p>",
)

statisk(
    "bnd-l07", tema=B, type="paastand",
    hjelp=hjelp3(
        "This is about one of the five reasons why bonds matter for sustainability, set against passive equity "
        "investing.",
        "Lecture 10 lists maturity (the need to refinance), market size, shorting bad bonds, engagement and "
        "signaling. Ask which of them gives bond investors a recurring moment of leverage.",
        "<p><b>Step 1: what can an investor who tracks an index do with a firm it dislikes?</b></p>"
        "<p><b>Step 2: what happens to a bond at the end of its life?</b></p>"
        "<p><b>Step 3: check each option against the five reasons.</b></p>",
    ),
    q="<p>In lecture 10 the lecturer asked how investors can discipline firms on sustainability. She contrasted a "
      "passive equity investor with a bond investor.</p><p>Which contrast did she draw?</p>",
    alternativer=[
        R("A passive investor has no tool to discipline with, while a maturing bond forces the firm to "
          "refinance"),
        F("Shareholders vote at general meetings, while bondholders have their say when the coupon is reset "
          "each year",
          "The coupon of a fixed-coupon bond is not reset. The bond investor's moment comes when the bond "
          "matures and the firm must refinance."),
        F("Equity investors engage with management, while bondholders influence firms mainly through credit "
          "ratings",
          "She listed engagement among the reasons bonds matter: bondholders can engage too. Her contrast was "
          "about passive tracking and maturity."),
        F("The bond market is smaller than the equity market, so a bond investor's leverage comes from "
          "signaling",
          "The lecture says the reverse: the bond market is larger than the equity market."),
    ],
    kort="<p><b>Maturity gives bond investors leverage.</b> A passive equity investor tracks the index and has no "
         "real tool. A bond expires and a firm that has done a poor job may struggle to refinance.</p>",
    full="<p><b>The five reasons.</b> Lecture 10 gives five reasons why bonds matter for sustainability: "
         "maturity (the issuer must refinance), market size (larger than equities), shorting bad bonds, "
         "engagement and signaling.</p><p><b>What she said.</b> The lecturer linked this to the active against"
         " passive debate from the equity lectures. Many investors go passive, since a strong believer in CAPM"
         " sees no alpha. But a passive investor tracks a large index, so it has no disciplinary tool. A bond "
         "is different: it matures, the firm must refinance and, if it has not been doing a good enough job, "
         "it will struggle to get the money. Each refinancing is a moment when investors can set "
         "terms.</p><p><b>The usual mix-ups.</b> Thinking the bond market is smaller than equity, that a fixed"
         " coupon is reset, or that bondholders cannot engage. The Adani case showed that bonds can also be "
         "shorted.</p><p><b>Remember:</b> maturity forces the issuer back to the market and that is when bond "
         "investors can discipline it.</p>",
)

statisk(
    "bnd-l08", tema=B, type="paastand",
    hjelp=hjelp3(
        "This is about why the lecturer brought CAPM's market portfolio into the part of lecture 10 on other asset "
        "classes.",
        "In CAPM the market portfolio holds every asset in the world. The estimate shown in the lecture "
        "tries to measure it: public equity, bonds and money markets, loans, cash, private equity and real estate "
        "plus land.",
        "<p><b>Step 1: what does the theory put in the market portfolio?</b></p>"
        "<p><b>Step 2: how large is listed equity in the estimate?</b></p>"
        "<p><b>Step 3: what follows for tests that use a stock index as the market?</b></p>",
    ),
    q="<p>In the second half of lecture 10 the lecturer returned to CAPM's market portfolio before she showed "
      "Gadzinski, Schuller &amp; Vacchino's (2021) estimate of the global market portfolio.</p>"
      "<p>Which point did she make?</p>",
    alternativer=[
        R("The real market portfolio holds all assets and listed equity is a small part, so CAPM tests may fail"),
        F("Stocks and bonds hold most of the world's capital, so a combined index is a fair proxy for the "
          "market portfolio",
          "Real estate, private equity and non-securitised loans are each larger than listed equity and "
          "together make up more than half of the estimate."),
        F("Listed equity is the largest asset class, so a broad stock index is a close proxy for the market "
          "portfolio",
          "In the estimate, real estate, private equity and loans are each larger than listed equity."),
        F("Real estate and land fall outside the market portfolio, since CAPM covers financial assets",
          "She said the market portfolio holds every asset in the world, real estate and land included. They "
          "are hard to track, not excluded."),
    ],
    kort="<p><b>Listed equity is only a small part of the true market portfolio.</b> Since tests use a stock "
         "index instead, not using the real market portfolio is one possible reason CAPM does not hold.</p>",
    full="<p><b>The theory.</b> In CAPM the market portfolio contains all possible assets in the world. That is "
         "easy in theory and very hard in practice.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer said one possible reason CAPM does not hold in "
         "reality is that we are not using the real market portfolio. Even listed equity is hard to track: there "
         "are more than a hundred stock exchanges and small ones are difficult to follow. Real estate and land "
         "across the world are almost impossible to track. Gadzinski, Schuller &amp; Vacchino (2021) show that "
         "public equity is only a small part of global assets: real estate, private equity and non-securitised "
         "loans are each larger.</p>"
         "<p><b>Why it matters for sustainable finance.</b> A sustainability policy that stops at listed shares "
         "misses most of the capital, which is why the lecture moves on to bonds, real estate and other "
         "classes.</p>"
         "<p><b>Remember:</b> the true market portfolio is much more than listed equity.</p>",
)

statisk(
    "bnd-l09", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about how Norway's sovereign wealth fund compares with the global market portfolio shown in "
        "lecture 10.",
        "A passive investor in CAPM holds the market portfolio. In the global estimate, listed equity is a small "
        "part. Compare that with how NBIM splits its own holdings.",
        "<p><b>Step 1: what would a truly passive portfolio look like?</b></p>"
        "<p><b>Step 2: what dominates NBIM's holdings?</b></p>"
        "<p><b>Step 3: do the two match?</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Norges Bank Investment Management (NBIM) describes its strategy as quasi-passive. In lecture 10 the "
      "lecturer showed NBIM's asset allocation right after the estimate of the global market portfolio.</p>"
      "<p>What did she point out?</p>",
    alternativer=[
        R("Its holdings are mostly listed equity, so they look nothing like the market portfolio"),
        F("Its holdings mirror the global market portfolio closely, as quasi-passive implies",
          "Equity dominates NBIM's portfolio, while listed equity is a small part of the global market "
          "portfolio."),
        F("It holds mainly real estate and land, the largest parts of the global market portfolio",
          "NBIM's real estate and renewable infrastructure portfolios are small next to its equity."),
        F("Its holdings are mostly fixed income, with listed equity as the second largest part",
          "It is the other way round: equity is NBIM's largest holding and fixed income comes second."),
    ],
    kort="<p><b>Mostly equity, unlike the market portfolio.</b> NBIM calls itself quasi-passive, yet its "
         "allocation is dominated by listed equity, while the global market portfolio is dominated by other "
         "assets.</p>",
    full="<p><b>The comparison.</b> If an investor were fully passive in the CAPM sense, it would hold the market "
         "portfolio. In Gadzinski, Schuller &amp; Vacchino's (2021) estimate, listed equity is a small part of "
         "global capital, behind real estate, private equity and loans.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer noted that NBIM claims a fairly quasi-passive "
         "strategy, so one would expect its portfolio to largely represent the market portfolio. It does not: "
         "equity is by far the largest part, then fixed income, with small real estate and renewable energy "
         "infrastructure portfolios. In June 2021 NBIM held USD 1,357 billion, of which USD 982 billion was "
         "equity.</p>"
         "<p><b>The point for sustainability.</b> Even a huge, broad investor is concentrated in the asset class "
         "that sustainable finance talks about most, while much of the world's capital sits elsewhere.</p>"
         "<p><b>The usual mix-up.</b> Equating passive with the theoretical market portfolio. In practice passive "
         "means tracking an index, which covers a small slice of all assets.</p>"
         "<p><b>Remember:</b> quasi-passive in practice is far from the market portfolio in theory.</p>",
)

statisk(
    "bnd-l10", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the PRI's four phases for a direct real estate investor, which the lecturer walked through "
        "in lecture 10.",
        "The four phases are deal sourcing, investment decision, ownership and sale. Each phase is defined by where "
        "the investor stands in the life of the asset.",
        "<p><b>Step 1: does the fund already own the building?</b></p>"
        "<p><b>Step 2: is anything being bought or sold?</b></p>"
        "<p><b>Step 3: match the activity with the phase.</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>A property fund owns an apartment block directly. It hires an external property manager, who works with "
      "the tenants to cut the building's energy use and agrees climate targets for the block.</p>"
      "<p>In the PRI's four phases for a direct real estate investor, which phase is this?</p>",
    alternativer=[
        R("Ownership"),
        F("Deal sourcing", "Deal sourcing is screening and due diligence before a purchase. The fund already owns "
                           "the block."),
        F("Investment decision", "This phase is the committee weighing material issues and valuation before the "
                                 "purchase."),
        F("Sale", "The sale phase is about adding value when the asset is sold. Nothing is being sold here."),
    ],
    kort="<p><b>Ownership.</b> Managing the asset, using external property managers and engaging with tenants all "
         "happen while the investor holds the building.</p>",
    full="<p><b>The four phases.</b> The PRI follows a direct real estate investor through deal sourcing "
         "(material ESG issues in screening, due diligence and planning of renovations), the investment decision "
         "(material issues brought to the investment committee and their effect on valuation), ownership (ESG in "
         "managing the asset, the use of external property managers and engagement with tenants) and sale (add "
         "value when the asset is sold).</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer separated buying shares in a REIT, which is like "
         "equity investing, from owning property directly. For the ownership phase she described exactly this: "
         "using external professional property managers to engage with tenants so the whole building becomes more "
         "efficient and setting clear ESG, community and climate targets, such as how much goes to affordable "
         "housing.</p>"
         "<p><b>The case.</b> The fund already owns the block and is managing it, so it is in the ownership "
         "phase.</p>"
         "<p><b>Remember:</b> before purchase is sourcing and decision; while holding is ownership; at exit is "
         "sale.</p>",
)

statisk(
    "bnd-l11", tema=B, type="paastand",
    hjelp=hjelp3(
        "This is about why third-party certification appears both for green bonds and for buildings in lecture 10.",
        "A certifier is an outside party that checks a claim and puts a recognised stamp on it. Ask what an "
        "investor would otherwise have to do alone.",
        "<p><b>Step 1: who makes the green claim in the first place?</b></p>"
        "<p><b>Step 2: what would an investor need to check it?</b></p>"
        "<p><b>Step 3: which option describes that gap?</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In lecture 10 the lecturer pointed to certifiers twice: third parties that put a stamp on green bonds and "
      "rating tools such as BREEAM and LEED for buildings.</p>"
      "<p>Which problem did she say these certifiers solve for investors?</p>",
    alternativer=[
        R("Investors lack the time to check for themselves whether a project is really green"),
        F("Certified projects earn a higher financial return than other projects",
          "A certificate speaks to environmental quality. It promises nothing about financial return."),
        F("Certification lets the issuer skip reporting on how the money is used",
          "Under the Green Bond Principles reporting on the use of proceeds stays mandatory."),
        F("Certification turns a voluntary green label into binding EU law",
          "Certifiers are private parties. EU regulation is a separate track."),
    ],
    kort="<p><b>Investors cannot verify green claims themselves.</b> A trusted third party checks the project and "
         "puts a stamp on it, so investors can take the claim at face value.</p>",
    full="<p><b>The problem.</b> A green claim is made by the party that wants the money. Checking it takes time, "
         "data and expertise that most investors do not have.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer explained that the bond market, like the equity "
         "market, had a lot of greenwashing. That led to voluntary principles and to certification agents that put "
         "a stamp on a bond, so it is not just the company claiming it is green. For real estate she said the same: "
         "as investors we do not have all the time in the world to check whether so-called green projects are "
         "really green, so we rely on certification agencies, the best known being BREEAM and LEED.</p>"
         "<p><b>Link.</b> Flammer (2021) finds the strongest market reaction to green bonds certified by third "
         "parties, which fits: the stamp makes the signal credible.</p>"
         "<p><b>The usual mix-up.</b> Reading certification as a promise of return, or as a replacement for "
         "reporting.</p>"
         "<p><b>Remember:</b> certifiers exist because investors cannot check green claims themselves.</p>",
)

statisk(
    "bnd-l12", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about one of the starting factors in S&amp;P's corporate rating, illustrated in lecture 10 with a "
        "case from lecture 6.",
        "S&amp;P starts a corporate rating from three building blocks about the country, the industry and the firm "
        "itself. Separate what the whole industry faces from how one firm stands against its rivals.",
        "<p><b>Step 1: is the problem in the country, the industry or the firm's standing among rivals?</b></p>"
        "<p><b>Step 2: check whether the industry itself is doing badly.</b></p>"
        "<p><b>Step 3: pick the factor that fits.</b></p>",
    ),
    q="<p>A Nordic maker of oat-based drinks led its market for years. Now large food groups sell similar products "
      "at lower prices and its margins shrink, although demand for plant-based drinks keeps growing.</p>"
      "<p>Which factor in S&amp;P's corporate rating framework, as the lecturer explained it, does this hit "
      "first?</p>",
    alternativer=[
        R("Competitive position"),
        F("Industry risk", "Industry risk concerns the industry as a whole and here demand for the products keeps "
                           "growing."),
        F("Country risk", "Nothing in the case concerns the country the firm operates in."),
        F("Group or government influence", "The case says nothing about a parent group or ties to the state."),
    ],
    kort="<p><b>Competitive position.</b> The industry is fine; the firm's edge over its rivals is gone, which "
         "weakens how stably it can generate profits.</p>",
    full="<p><b>The factor.</b> S&amp;P's corporate rating starts from country risk, industry risk and competitive "
         "position. Competitive position is about how well and how stably a firm can generate profits against its "
         "rivals.</p>"
         "<p><b>What she said.</b> In lecture 10 the lecturer illustrated competitive position with Oatly from "
         "lecture 6 on business models: Oatly first had a huge competitive edge but was quickly surpassed by "
         "other big food companies. A weaker position hurts the value drivers of the firm and so its rating.</p>"
         "<p><b>The case.</b> Demand keeps growing, so the industry is not the problem. The firm's own standing "
         "among rivals is.</p>"
         "<p><b>The usual mix-up.</b> Industry risk and competitive position both concern markets. Industry risk "
         "is the business cycle and the risks the whole industry shares; competitive position is one firm against "
         "its peers. A firm can lose position in a growing industry.</p>"
         "<p><b>Remember:</b> a growing market does not protect a firm whose edge over rivals is gone.</p>",
)

# ============================================================== bank
K = "bank"

statisk(
    "bnk-l01", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about an information problem in lending that the lecturer said she will definitely cover in the "
        "exam and the bank function that counters it.",
        "Adverse selection is hidden information before the contract. Moral hazard is hidden action after it. "
        "Banks screen projects before lending and monitor borrowers after lending.",
        "<p><b>Step 1: does the problem arise before or after the loans are granted?</b></p>"
        "<p><b>Step 2: who leaves the pool when the single rate rises?</b></p>"
        "<p><b>Step 3: which bank function sorts borrowers before the contract?</b></p>",
    ),
    q="<p>Fjordkreditt lends to small firms without examining them and charges every borrower the same rate, set "
      "for average risk. Its sound borrowers find cheaper funding elsewhere and leave. Its losses rise, so it "
      "raises the rate again and more sound borrowers leave.</p>"
      "<p>Which problem is this and which bank function counters it, following lecture 11?</p>",
    alternativer=[
        R("Adverse selection, countered by screening before loans are granted"),
        F("Moral hazard, countered by monitoring after the loans are granted",
          "Moral hazard is about what borrowers do once they have the money. Here the problem is who applies."),
        F("Costly state verification, countered by auditing borrowers who default",
          "Auditing defaulters deals with borrowers who fail to pay, not with who chooses to borrow."),
        F("Liquidity risk, countered by holding more equity as a cushion",
          "Liquidity risk concerns depositors withdrawing money. The case is about the quality of borrowers."),
    ],
    kort="<p><b>Adverse selection, countered by screening.</b> With one average rate, the good borrowers leave and "
         "the pool worsens: the lemons problem in lending. Screening before the loan sorts good borrowers from "
         "bad.</p>",
    full="<p><b>The concept.</b> Adverse selection arises before a contract, when one side has hidden information. "
         "In lecture 11 the lecturer retold Akerlof's lemons problem: buyers who cannot judge used cars offer an "
         "average price, owners of good cars withdraw, prices fall further and the market can fail. She said she "
         "will definitely cover adverse selection in the exam.</p>"
         "<p><b>In banking.</b> She applied it to loans: those most eager to borrow may be firms without good "
         "prospects or people with a bad credit history. A bank that cannot tell them apart faces the same "
         "spiral. Its answer is screening before granting the loan, which separates the lemons from the good "
         "borrowers.</p>"
         "<p><b>The case.</b> Fjordkreditt never looks at its applicants, so the single rate drives out sound firms "
         "and the pool keeps worsening.</p>"
         "<p><b>The usual mix-up.</b> Moral hazard also involves asymmetric information, but it is about behaviour "
         "after the loan (debt overhang, asset substitution), countered by monitoring.</p>"
         "<p><b>Remember:</b> before the contract, adverse selection and screening; after it, moral hazard and "
         "monitoring.</p>",
)

statisk(
    "bnk-l02", tema=K, type="paastand",
    hjelp=hjelp3(
        "This is about why banks are better placed than individual savers to deal with information asymmetry.",
        "Lecture 11 gives banks a monitoring role: screening before the loan, monitoring after it, reducing "
        "information asymmetries and costly state verification. Ask what a bank has that a single saver lacks.",
        "<p><b>Step 1: what does screening and monitoring cost a single saver?</b></p>"
        "<p><b>Step 2: what can a large lender demand that a small one cannot?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>A saver with money to spare wonders why she should deposit it in a bank instead of lending directly to "
      "small firms, for example through a crowdfunding platform.</p>"
      "<p>Which reason did the lecturer in lecture 11 give for why banks handle this better?</p>",
    alternativer=[
        R("A bank's size and bargaining power let it demand information from borrowers and monitor them"),
        F("A bank prevents moral hazard by screening borrowers before it grants the loan",
          "Screening before the loan targets adverse selection. Moral hazard is handled by monitoring after the"
          " loan."),
        F("A bank funds its loans mostly with equity, so depositors are safe when borrowers default",
          "A bank's balance sheet has a thin layer of equity. Its loans are funded mostly by deposits."),
        F("A bank lends mainly to listed firms, whose information is already public",
          "Banks matter most for small and medium-sized firms, which are rarely listed."),
    ],
    kort="<p><b>Size and bargaining power.</b> A bank can press a borrower for information and keep watching it. "
         "For a single saver, searching, screening and monitoring cost too much compared with the sum lent.</p>",
    full="<p><b>The monitoring role.</b> Lecture 11 lists four parts: screening before the loan (against "
         "adverse selection), monitoring after it (against moral hazard), reducing information asymmetries, "
         "including sector-wide analysis of sustainability trends and costly state verification.</p><p><b>What"
         " she said.</b> The lecturer contrasted a bank with an individual who has some savings and thinks of "
         "investing, for example through crowdfunding. For the individual the cost of searching and screening "
         "is huge and the sum is too small for the firm to answer her requests. A bank has the size, the "
         "market power and the bargaining power to say: give me this information or you will not get the loan."
         " She was careful to say banks can mitigate the problem to a large extent, not eliminate "
         "it.</p><p><b>The usual mix-ups.</b> Swapping the two tools: screening works against adverse "
         "selection, monitoring against moral hazard. Also thinking a bank is funded mainly by equity: "
         "deposits fund most of its loans, with a thin equity layer.</p><p><b>Remember:</b> banks reduce "
         "information problems through scale and bargaining power, at a cost.</p>",
)

statisk(
    "bnk-l03", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about how a bank's balance sheet differs from that of an ordinary firm.",
        "An asset is something the holder owns or is owed. A liability is something it owes. Apply this from the "
        "bank's own point of view, not the customer's.",
        "<p><b>Step 1: who owes whom when a firm borrows from the bank?</b></p>"
        "<p><b>Step 2: who owes whom when a saver deposits money in the bank?</b></p>"
        "<p><b>Step 3: place each item on the bank's balance sheet.</b></p>",
    ),
    q="<p>An accountant who has only worked for manufacturing firms joins Sparebanken Nord. In a manufacturing "
      "firm, bank loans are on the liability side and money in the bank is on the asset side.</p>"
      "<p>Where do the loans the bank grants and the deposits it receives belong on Sparebanken Nord's own balance "
      "sheet?</p>",
    alternativer=[
        R("The loans it grants are assets; the deposits it receives are liabilities"),
        F("The loans it grants are liabilities; the deposits it receives are assets",
          "This copies the manufacturing firm's view. The bank is owed the loans and owes the deposits."),
        F("Both are assets, since both are money flowing through the bank",
          "Deposits must be repaid to the depositors whenever they withdraw, so they are owed by the bank."),
        F("Both are liabilities, since the bank answers to its regulator for both",
          "The bank is owed the money it has lent, which makes those loans its assets."),
    ],
    kort="<p><b>Loans are assets, deposits are liabilities.</b> The bank is owed the money it lends and must repay "
         "depositors whenever they withdraw.</p>",
    full="<p><b>The flip.</b> In lecture 11 the lecturer put a typical firm's balance sheet next to a typical "
         "bank's. For a firm, a bank loan is debt and money in the bank is an asset. For the bank it is the other "
         "way round: the loans it extends sit on the asset side, because they are what the bank owns and the "
         "deposits sit on the liability side, because the bank does not own that money and must repay depositors "
         "who withdraw.</p>"
         "<p><b>The rest of the picture.</b> Banks also have trading assets and trading liabilities, plus their own "
         "debt and a thin layer of equity. They provide long-term loans funded by short-term deposits and the "
         "spread between the lending and deposit rate is the main source of profit.</p>"
         "<p><b>Why it matters.</b> This is why a bank's ESG exposure sits on its asset side: in the loans to "
         "clients.</p>"
         "<p><b>Remember:</b> read the bank's balance sheet from the bank's side: it owns the loans and owes the "
         "deposits.</p>",
)

statisk(
    "bnk-l04", tema=K, type="paastand",
    hjelp=hjelp3(
        "This is about why regulators focus on the equity part of a bank's balance sheet.",
        "A bank funds long-term loans with short-term deposits. If loan losses become known, depositors may rush "
        "to withdraw. Ask which part of the balance sheet absorbs losses before depositors are hit.",
        "<p><b>Step 1: what happens to the bank's assets when borrowers default?</b></p>"
        "<p><b>Step 2: what might depositors do when they hear of it?</b></p>"
        "<p><b>Step 3: what role does equity play in that chain?</b></p>",
    ),
    q="<p>In lecture 11 the lecturer said the part of a bank's balance sheet that regulators typically focus on is "
      "the equity.</p><p>Which reason did she give?</p>",
    alternativer=[
        R("Equity is a cushion for loan losses, which helps stop a run on the bank"),
        F("Equity is the bank's main source of funding, so it determines how much it can lend",
          "Deposits and debt fund most of a bank's assets. Equity is a thin layer."),
        F("Equity is where the bank books the deposits it owes its customers",
          "Deposits are liabilities owed to customers, not equity."),
        F("Equity shows how green the loan book is, which supervisors must report",
          "Equity says nothing about the greenness of loans. That is the job of measures such as the green asset "
          "ratio."),
    ],
    kort="<p><b>A cushion against losses and runs.</b> If loans default and depositors panic, a bank run can quickly "
         "sink the bank. Capital requirements make equity absorb losses first and stabilise the system.</p>",
    full="<p><b>The chain.</b> In lecture 11 the lecturer described what happens when a bank has lent too much to "
         "poor quality firms that default: the bank loses part of its assets. If depositors learn of it, they may "
         "race to the bank to withdraw before nothing is left. That bank run drives up liquidity risk and can make "
         "the bank go bust. It has happened many times before.</p>"
         "<p><b>The answer.</b> Policymakers impose a capital requirement on banks (she mentioned Basel I, II and "
         "III). If a loan defaults or depositors withdraw, the equity serves as a cushion, which can stabilise the "
         "whole system.</p>"
         "<p><b>The usual mix-ups.</b> Equity is not the main funding source; deposits and debt are. And capital "
         "requirements are about how much equity a bank holds, not about how green its assets are. The green "
         "asset ratio is a separate measure.</p>"
         "<p><b>Remember:</b> regulators watch bank equity because it absorbs losses before depositors panic.</p>",
)

statisk(
    "bnk-l05", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the types of risk a bank faces, as listed in lecture 11.",
        "The slide lists six kinds of risk. One heading bundles the interest rate environment, inflation, "
        "competition and the equity market. Others cover borrowers, depositors, systems, reputation and politics.",
        "<p><b>Step 1: what drives the bank's problem in the case?</b></p>"
        "<p><b>Step 2: under which heading on the slide does that driver appear?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Two foreign banks open app-based savings accounts in Norway and offer depositors much higher rates than "
      "the local banks. Fjellbanken matches their rates to keep its customers, so the spread between its lending "
      "and deposit rates narrows. No borrower has defaulted and no system has failed.</p>"
      "<p>Under which risk on the lecture's list does this fall?</p>",
    alternativer=[
        R("Macroeconomic and market risk"),
        F("Credit risk", "Credit risk is the risk that borrowers fail to pay. No borrower is in trouble here."),
        F("Operational risk", "Operational risk covers failures of systems and processes, such as cyber attacks. "
                              "Nothing failed here."),
        F("Political risk", "Nothing in the case comes from government decisions."),
    ],
    kort="<p><b>Macroeconomic and market risk.</b> The slide puts competition under this heading, next to interest "
         "rates and inflation. Rivals bidding up deposit rates squeeze the spread that drives the bank's profit.</p>",
    full="<p><b>The list.</b> Lecture 11 lists the risks a bank faces: macroeconomic and market risk (interest rate "
         "environment, inflation, competition, the equity market), credit risk, liquidity risk, operational risk, "
         "reputational risk and political risk.</p>"
         "<p><b>What she said.</b> The lecturer gave examples for the first heading. High inflation leads the "
         "central bank to raise its rate and all bank rates adjust. On competition, she described large banks "
         "entering the UK with online accounts at a very high deposit rate to attract customers and lowering it "
         "once customers were in. Competition shapes how banks design their value drivers.</p>"
         "<p><b>The case.</b> Fjellbanken's problem is rivals' pricing, which narrows the spread between lending "
         "and deposit rates: its main source of profit.</p>"
         "<p><b>The usual mix-ups.</b> Credit risk needs a counterparty in trouble. Operational risk needs a "
         "failure of systems or processes, such as the cyber attacks she mentioned.</p>"
         "<p><b>Remember:</b> competition sits under macroeconomic and market risk on the lecture's list.</p>",
)

statisk(
    "bnk-l06", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the SASB material issues for commercial banks shown in lecture 11.",
        "SASB lists for commercial banks: data security and access and affordability (social capital), product "
        "design and lifecycle management (business model and innovation), business ethics and systemic risk "
        "management (leadership and governance).",
        "<p><b>Step 1: what exactly went wrong at the bank?</b></p>"
        "<p><b>Step 2: which item on the list names that problem?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Hackers break into the app of a digital bank and leak the account details of many customers. The bank's "
      "share price falls and several customers leave.</p>"
      "<p>Which SASB material issue for commercial banks does this hit most directly?</p>",
    alternativer=[
        R("Data security"),
        F("Systemic risk management", "Systemic risk is about one bank's failure spreading to others. One leak at "
                                      "one bank is not that."),
        F("Access and affordability", "This issue concerns who can use the bank's services and on what terms."),
        F("Product design and lifecycle management", "This issue concerns how products are designed and priced, "
                                                     "not how customer data is protected."),
    ],
    kort="<p><b>Data security.</b> A leak of customer data is the social capital issue SASB lists first for banks. "
         "It is also an operational risk.</p>",
    full="<p><b>The list.</b> The SASB materiality map for commercial banks has data security and access and "
         "affordability under social capital, product design and lifecycle management under business model and "
         "innovation and business ethics and systemic risk management under leadership and governance.</p>"
         "<p><b>What she said.</b> In lecture 11 the lecturer tied data security to operational risk in the age of "
         "AI and cyber attacks and mentioned a recent hack at an app-based bank where sensitive information leaked, "
         "a huge blow to the bank's profit and loss. She called systemic risk management probably the most "
         "important issue, because one bank going down can set off a domino effect, as in the financial crisis.</p>"
         "<p><b>The case.</b> A data leak at one bank is data security, not systemic risk.</p>"
         "<p><b>The bigger point.</b> Her one take-home sentence on banks' material issues was different: the big "
         "ESG issues are indirect, through the bank's credits and investments.</p>"
         "<p><b>Remember:</b> a breach of customer data is the data security issue.</p>",
)

statisk(
    "bnk-l07", tema=K, type="paastand",
    hjelp=hjelp3(
        "This is about what ESG integration means for a bank, as opposed to an asset manager.",
        "Schoenmaker &amp; Schramade place bank lending on the ladder: exclusion (SF 1.0) and ESG integration "
        "(SF 2.0) are risk-based; impact lending and microfinance (SF 3.0) are value-based.",
        "<p><b>Step 1: what decision does a bank take when it lends?</b></p>"
        "<p><b>Step 2: where would ESG information enter that decision?</b></p>"
        "<p><b>Step 3: drop options that describe another rung of the ladder.</b></p>",
    ),
    q="<p>In lecture 11 the lecturer said that ESG integration in a bank differs from the ESG integration covered "
      "in the asset management lectures.</p><p>What is the difference she described?</p>",
    alternativer=[
        R("ESG enters the credit assessment, so a borrower with poor ESG management pays a higher risk premium"),
        F("The bank lends to maximise social impact and accepts a minimum financial return",
          "Maximising impact under a return constraint is value-based banking, SF 3.0, not ESG integration."),
        F("The bank stops lending to sectors such as fossil fuels",
          "Cutting off whole sectors is exclusion, the SF 1.0 rung."),
        F("The bank applies ESG integration to the securities in its own investment portfolio rather than to "
          "its loans",
          "It is the other way round: in a bank, integration is about the credit decision on loans."),
    ],
    kort="<p><b>ESG enters the credit decision.</b> The bank uses ESG issues to judge whether the borrower can "
         "repay, so they show up in the risk premium it charges.</p>",
    full="<p><b>The ladder.</b> Schoenmaker &amp; Schramade apply SF 1.0 to 3.0 to bank loans: exclusion "
         "(risk-based), ESG integration (risk-based) and impact lending or microfinance (value-"
         "based).</p><p><b>What she said.</b> In lecture 11 the lecturer explained that integration in banking"
         " means bringing ESG topics into the risk premium. When a bank assesses a firm's capability to pay "
         "back the loan, it builds ESG issues into that whole process. She then showed the four steps for a "
         "sustainability credit score: analyse the industry, sketch paths for the average company, determine "
         "the firm's material issues and weight them into one assessment. She added that most banks today "
         "still use the risk-based approach.</p><p><b>The usual mix-ups.</b> Exclusion is also risk-based but "
         "cruder: it cuts whole sectors. Maximising impact is value-based. ESG scores on the bank's own "
         "securities belong to its investment side. None of these is integration in "
         "lending.</p><p><b>Remember:</b> in a bank, ESG integration lives in the credit assessment and the "
         "risk premium.</p>",
)

statisk(
    "bnk-l08", tema=K, type="paastand",
    hjelp=hjelp3(
        "This is about what Weber's study implies for the question whether ESG risks are already reflected in "
        "banks' credit assessments.",
        "Weber tests whether sustainability criteria add to a bank's credit rating process. Ask what it "
        "would mean if they did add predictive power.",
        "<p><b>Step 1: if all relevant risks were already in the credit models, what should new criteria add?</b></p>"
        "<p><b>Step 2: what did Weber find?</b></p>"
        "<p><b>Step 3: what follows about the old models?</b></p>",
    ),
    q="<p>In lecture 11 a question came up: if banks assess borrowers' risks properly, shouldn't ESG risks already "
      "be part of the assessment, so that adding them changes nothing? The lecturer answered with Weber (2010).</p>"
      "<p>What does Weber's finding imply?</p>",
    alternativer=[
        R("The criteria predict debtor performance better, so these risks were not yet fully used"),
        F("Sustainability criteria add nothing, which shows these risks were already priced in",
          "Weber finds that the criteria do add predictive power. That is the opposite of already priced in."),
        F("Sustainability criteria predict performance worse than financial ratios, so banks should drop them",
          "Weber concludes that the criteria improve the predictive validity of the credit rating process."),
        F("Sustainability criteria matter only for value-based banks, not for risk-based ones",
          "The finding concerns credit risk, which is exactly what risk-based banks manage."),
    ],
    kort="<p><b>The risks were not yet fully used.</b> If adding sustainability criteria predicts financial "
         "performance better, those risks were not already captured in the credit assessment.</p>",
    full="<p><b>The question.</b> In lecture 11 the lecturer raised a natural objection: if a bank or investor "
         "assesses a firm's risk properly, ESG risks are part of that risk and should already be reflected, for "
         "example in the stock price. So why integrate them separately?</p>"
         "<p><b>The answer.</b> According to Weber (2010) the answer is no. Sustainability criteria can be used to "
         "predict the financial performance of a debtor and improve the predictive validity of the credit rating "
         "process. She read this as evidence that sustainability-related risks were not yet priced in or used.</p>"
         "<p><b>Link.</b> She made the same argument for the risk avoidance motive in lecture 13: if risk "
         "management were done properly, E and S issues would already be included, but so far they are not.</p>"
         "<p><b>The usual mix-up.</b> Reading Weber as a value-based result. It is about creditworthiness, the core "
         "of risk-based banking.</p>"
         "<p><b>Remember:</b> if ESG improves the forecast, the old forecast was missing it.</p>",
)

statisk(
    "bnk-l09", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about an effect of sustainable loans that the lecturer carried over from sustainable bonds.",
        "In a sustainability-linked loan the interest rate moves with the borrower's ESG score or KPIs. Beyond the "
        "price incentive, ask what taking such a loan tells outsiders about the borrower.",
        "<p><b>Step 1: who can see that the firm has taken this loan?</b></p>"
        "<p><b>Step 2: what might they conclude about the firm?</b></p>"
        "<p><b>Step 3: which effect from the bond lecture is that?</b></p>",
    ),
    q="<p>Kvitfjell Foods takes a sustainability-linked loan whose margin falls if it cuts food waste. It "
      "announces the loan in a press release.</p>"
      "<p>Besides the price incentive, which effect did the lecturer in lecture 11 point to?</p>",
    alternativer=[
        R("A signal to the market that the firm takes sustainability seriously"),
        F("A legal duty to spend the borrowed money on food waste projects",
          "A sustainability-linked loan does not earmark the money. Its rate, not its use, is tied to targets."),
        F("A lower capital requirement for the bank under the Basel rules",
          "The lecture links nothing about capital requirements to this kind of loan."),
        F("An exemption from reporting on its emissions under the CSRD",
          "Taking a loan exempts no firm from reporting rules."),
    ],
    kort="<p><b>A signal.</b> As with green and sustainability-linked bonds, taking and announcing such a loan "
         "tells the market the firm is serious about sustainability.</p>",
    full="<p><b>The loan.</b> A sustainability-linked loan links the interest rate to improvements in the firm's "
         "ESG score or sustainability KPIs. The money is not earmarked. Green loans, by contrast, track the "
         "proceeds and allocate them to green projects. Both follow principles from the loan market associations "
         "(LMA, LSTA and APLMA).</p>"
         "<p><b>What she said.</b> In lecture 11 the lecturer said the same principle applies to loans as to bonds. "
         "She reminded the class that sustainable bonds may have a signaling effect and said loans have one too: "
         "the market can perceive a firm that takes such a loan as serious about sustainability. She added that "
         "a firm can use it as a kind of advertisement.</p>"
         "<p><b>Link.</b> Flammer (2021) is the evidence for signaling in green bonds; lecture 13 links the "
         "reputation motive for joining coalitions to the same idea.</p>"
         "<p><b>The usual mix-up.</b> Thinking a sustainability-linked loan earmarks the money.</p>"
         "<p><b>Remember:</b> sustainable loans, like sustainable bonds, also work as a signal.</p>",
)

statisk(
    "bnk-l10", tema=K, type="paastand",
    hjelp=hjelp3(
        "This is about two different requirements on banks that the lecturer put side by side in lecture 11.",
        "Capital requirements concern how much equity a bank keeps. The green asset ratio (GAR) is the share of "
        "certain exposures that finance taxonomy-aligned activities.",
        "<p><b>Step 1: which side of the balance sheet does each measure look at?</b></p>"
        "<p><b>Step 2: what question does each answer?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In lecture 11 the lecturer reminded the class of the Basel capital requirements and then turned to the "
      "green asset ratio (GAR).</p><p>Which statement separates the two correctly?</p>",
    alternativer=[
        R("Capital rules set the equity buffer; the GAR is the share of assets financing taxonomy-aligned "
          "activities"),
        F("Capital rules set the equity buffer; the GAR is the share of funding raised through green bonds and "
          "deposits",
          "The GAR looks at the bank's exposures, the asset side, not at how the bank is funded."),
        F("Capital rules concern green lending, while the GAR concerns how much equity a bank must keep as a "
          "buffer against losses",
          "This swaps the two. Capital rules are about the equity buffer."),
        F("The GAR is a capital requirement, so a bank with a low ratio must hold more equity",
          "The GAR is a disclosure under the EBA's Pillar 3 rules. The lecture ties no capital charge to it."),
    ],
    kort="<p><b>Equity buffer versus green share of assets.</b> Basel rules set how much equity a bank must hold. "
         "The GAR shows how much of its lending finances taxonomy-aligned activities, to push lending greener.</p>",
    full="<p><b>Capital requirements.</b> In lecture 11 the lecturer recalled the Basel I, II and III rules on"
         " how much capital or equity a bank must keep, the cushion against loan losses and bank "
         "runs.</p><p><b>The green asset ratio.</b> She then raised the idea of a ratio for how much of a "
         "bank's assets are green. Under the EBA's Pillar 3 disclosures, the GAR is the share of exposures to "
         "large (NFRD) corporates and retail that finances taxonomy-aligned activities. The intention, she "
         "said, is to push banks to make their lending and investment greener. A cynic might say banks could "
         "use it to make more money, but that is not the intention of the policy.</p><p><b>The usual mix-"
         "up.</b> Both are ratios set by regulation, but they look at different sides of the balance sheet. "
         "Capital rules look at equity; the GAR looks at assets. The GAR is a disclosure, not a capital "
         "charge.</p><p><b>Remember:</b> capital rules ask how much equity; the GAR asks how green the assets "
         "are.</p>",
)

statisk(
    "bnk-l11", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the reality check that closed lecture 11.",
        "A bank's main ESG footprint sits in its loans and investments. Its own statements and principles are a "
        "different thing from where the money actually goes.",
        "<p><b>Step 1: what do the bank's statements say?</b></p>"
        "<p><b>Step 2: what does its lending say?</b></p>"
        "<p><b>Step 3: which lesson connects the two?</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Nordvik Bank has signed several sustainability principles and publishes glossy climate reports. A news "
      "article shows that it increased its financing of fossil fuel firms last year.</p>"
      "<p>Which lesson did the lecturer draw from a similar news report at the end of lecture 11?</p>",
    alternativer=[
        R("What banks claim can differ from what they do, so judge them by the lending itself"),
        F("Signing principles guarantees that a bank's lending becomes greener",
          "The news shows lending moving the other way despite the principles."),
        F("Fossil fuel lending is a direct material issue, since it shows up in the bank's own emissions",
          "Lending is the bank's indirect material issue: the emissions sit with its clients."),
        F("The report proves that the green asset ratio already forces banks out of fossil fuels",
          "A rising share of fossil financing shows no such force at work."),
    ],
    kort="<p><b>Claims and lending can diverge.</b> Banks said they were greener but boosted fossil fuel finance, so "
         "check what they finance, not only what they say.</p>",
    full="<p><b>The reality check.</b> Lecture 11 ended with a Financial Times report: banks boosted fossil fuel "
         "finance by more than a fifth in 2024, with US banks and Barclays each increasing it by more than USD 10 "
         "billion.</p>"
         "<p><b>What she said.</b> The lecturer admitted she had talked a lot about how great ESG is and how "
         "everyone incorporates it, but said the status quo may not be as promising. Banks say they are greener "
         "but sometimes do something they do not claim to be doing. Be aware of it, she said.</p>"
         "<p><b>Why lending is the test.</b> Her one take-home sentence on material issues was that a bank's big "
         "ESG issues are indirect: they come through its credits and investments. So the lending book, not the "
         "report, shows where the bank stands.</p>"
         "<p><b>The usual mix-ups.</b> Treating principles as a guarantee, or calling lending a direct issue.</p>"
         "<p><b>Remember:</b> judge a bank by what it finances.</p>",
)

statisk(
    "bnk-l12", tema=K, type="tolkning",
    hjelp=hjelp3(
        "This is about the role of banks in the financial system and for which firms it matters most.",
        "Banks finance the economy and let businesses grow, through screening and monitoring. Ask which firms have "
        "other ways to raise capital.",
        "<p><b>Step 1: how can each firm raise money without a bank?</b></p>"
        "<p><b>Step 2: which firm is harder for outside investors to assess?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Two firms need NOK 50 million to expand. Lerøy Verksted is a small, unlisted engineering firm. Nordic "
      "Grid is a large listed utility.</p>"
      "<p>Following lecture 11, why does bank funding matter more for Lerøy Verksted?</p>",
    alternativer=[
        R("It cannot easily sell shares and outsiders find it costly to assess, which banks can do"),
        F("Banks may lend only to unlisted firms, so the listed utility must issue shares",
          "Banks lend to listed firms too. The point is that large firms have alternatives."),
        F("Small firms pay a lower interest rate than large firms, since they are less risky",
          "Nothing in the lecture says small firms are less risky. They are harder to assess."),
        F("Listed firms must finance all growth with equity, since debt would breach their governance code",
          "Listed firms borrow and issue bonds all the time."),
    ],
    kort="<p><b>Small firms lack other channels.</b> A large listed firm can sell shares; a small firm cannot easily "
         "do so and banks are the ones that can screen and monitor it.</p>",
    full="<p><b>The role.</b> Lecture 11 says banks finance the economy and allow businesses to develop and that "
         "they are particularly important for small and medium-sized enterprises (SMEs).</p>"
         "<p><b>What she said.</b> The lecturer explained why. Large firms are relatively mature and many are "
         "already listed, so they can raise capital fairly easily by selling shares. Small firms do not have that "
         "access. That is where banks come in: they screen and monitor and then decide whether to extend the "
         "loan. She opened with World Bank data showing that bank credit rivals the stock market in size, with the "
         "balance varying across countries.</p>"
         "<p><b>The case.</b> Nordic Grid can go to the stock market. Lerøy Verksted depends on a lender that can "
         "assess it.</p>"
         "<p><b>The usual mix-up.</b> Thinking banks serve only small firms. They lend to all kinds of firms; "
         "they are simply indispensable for the small ones.</p>"
         "<p><b>Remember:</b> banks matter most where capital markets cannot reach: SMEs.</p>",
)

# ============================================================== forsikring
# Opptak 11 fra 50:42 og opptak 12 til 42:10. ins-l08 (parametrisk forsikring) bygger
# på FT- og Economist-videoene som ble vist i timen (foil 17 og 19), ikke på manualen.
I = "forsikring"

statisk(
    "ins-l01", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the two buffers on the funding side of an insurer's balance sheet and who carries a gap "
        "between them.",
        "Technical provisions cover expected claims. Equity covers unexpected claims. Premiums set from an "
        "outdated model fund only the provisions that model expected.",
        "<p><b>Step 1: which claims did the old premiums and provisions plan for?</b></p>"
        "<p><b>Step 2: which buffer absorbs claims above that?</b></p>"
        "<p><b>Step 3: who owns that buffer?</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>For years Vestkyst Forsikring priced home policies on a model with few storms. Storm claims now come in "
      "well above what that model expected. The premiums already collected do not cover them.</p>"
      "<p>Following lecture 12, who bears the gap first?</p>",
    alternativer=[
        R("The shareholders, because claims beyond the provisions are paid out of equity"),
        F("The policyholders, because their claims are cut to fit the provisions",
          "The claims are owed under the contracts. The gap has to be met from the insurer's own funds."),
        F("The government, since state programmes cover home insurers' storm losses",
          "Government programmes may step in for large catastrophes when insurance and reinsurance do not "
          "suffice. They are not the first buffer."),
        F("Nobody yet, because the technical provisions are held for unexpected claims",
          "Provisions are set aside for the claims the insurer expects. Equity is the buffer for unexpected "
          "claims."),
    ],
    kort="<p><b>The shareholders.</b> Provisions covered the expected claims. The excess comes out of equity, so "
         "the owners pay for the risk that was not priced in.</p>",
    full="<p><b>The balance sheet.</b> On the funding side of a typical insurer, technical provisions cover "
         "expected claims and equity covers unexpected claims.</p><p><b>What she said.</b> In lectures 11 and "
         "12 the lecturer walked through this exact story. Suppose an insurer had fewer natural disasters in "
         "earlier years, set aside smaller provisions and did not charge higher premiums. Now it suddenly has "
         "to pay out much more. The gap comes from equity, so the shareholders pay for the increased risk, "
         "which they will not like. If the provisions keep growing, equity can be squeezed to zero and the "
         "insurer goes bust, which can trigger systemic problems.</p><p><b>The two responses.</b> She said "
         "insurers can raise premiums, or stop insuring certain activities, which society does not want to "
         "see.</p><p><b>The usual mix-ups.</b> Swapping the buffers, so that provisions cover unexpected "
         "claims, or thinking the state is the first line. Government programmes come after insurance and "
         "reinsurance.</p><p><b>Remember:</b> claims above what was priced in hit equity first.</p>",
)

statisk(
    "ins-l02", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the drawback of insurers refusing to cover polluters, as raised in the video and lecture.",
        "Exclusion removes the insurer from the client. Engagement keeps a relationship that can be used to push "
        "for change. Ask what the polluter can do once no insurer will cover it.",
        "<p><b>Step 1: what can a coal miner do if no insurer will cover it?</b></p>"
        "<p><b>Step 2: what does the insurer lose by leaving?</b></p>"
        "<p><b>Step 3: which earlier argument about divesting is this like?</b></p>",
    ),
    q="<p>Several insurers announce that they will no longer insure coal mines.</p>"
      "<p>Which drawback did the video and the lecturer raise at the start of the insurance lecture?</p>",
    alternativer=[
        R("The mines may insure themselves and insurers lose the say a provider has to nudge them"),
        F("The mines will have to close at once, which hurts their workers",
          "Losing outside cover does not force a mine to close. It can carry the risk itself."),
        F("Insurers that exclude coal break the Principles for Sustainable Insurance",
          "Nothing in the PSI forbids exclusion. The principles ask insurers to embed ESG issues in decisions."),
        F("Exclusion raises the insurer's own catastrophe risk, since coal mines are low-risk clients",
          "The lecture made no claim that coal mines lower an insurer's catastrophe risk."),
    ],
    kort="<p><b>Self-insurance and lost influence.</b> The mines can find a way to self-insure and the insurer "
         "gives up the leverage that comes with covering them: the washing machine argument.</p>",
    full="<p><b>The case.</b> At the start of the insurance part of lecture 11, the class saw a video on insurers "
         "and climate change. Some insurers said they would not insure coal mining companies.</p>"
         "<p><b>What she said.</b> The lecturer pointed to one direct negative effect from the video: the coal "
         "companies may find a way to self-insure. She then linked it to the washing machine theory from the "
         "investing lectures (Gollier &amp; Pouget): by investing in and here insuring, such companies you may "
         "have some say and can nudge them towards becoming greener. She added that oil and gas companies are "
         "among the largest filers of green patents. Is exclusion then the optimal strategy? She said nobody has "
         "the answer, but it is worth thinking about.</p>"
         "<p><b>The usual mix-up.</b> Treating exclusion as automatically effective. The risk does not disappear; "
         "it may just move outside the insurance market.</p>"
         "<p><b>Remember:</b> exclusion gives up influence; the excluded firm can carry its risk elsewhere.</p>",
)

statisk(
    "ins-l03", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the two types of insurance in lecture 12 and where a corporate example falls.",
        "Life insurance covers death, disability and retirement. Non-life insurance covers natural catastrophes, "
        "accidents, fire and liability.",
        "<p><b>Step 1: what is the insured event in the case?</b></p>"
        "<p><b>Step 2: is it about a person's life and health or about a loss or liability?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Shareholders of Fjordtek file a class action against its directors, claiming they breached their duties. "
      "The directors' legal costs are covered by a directors and officers (D&amp;O) policy that the firm "
      "bought.</p><p>Following lecture 12, which type of insurance is this?</p>",
    alternativer=[
        R("Non-life insurance, as liability cover"),
        F("Life insurance, since it protects named persons",
          "Life insurance covers death, disability and retirement, not lawsuits."),
        F("Reinsurance, since the firm insures its own directors",
          "Reinsurance is insurance bought by insurers for their own risks."),
        F("Microinsurance, since it covers individuals rather than the firm",
          "Microinsurance protects low-income people and micro-enterprises."),
    ],
    kort="<p><b>Non-life, liability cover.</b> D&amp;O insurance pays for claims against directors, a liability "
         "risk, which the lecture places under non-life insurance.</p>",
    full="<p><b>The two types.</b> Lecture 12 splits insurance into life insurance (death, disability and "
         "retirement, fairly stable and easier to predict) and non-life insurance (natural catastrophes, accidents, "
         "fire and liability, more diverse and more difficult to model).</p>"
         "<p><b>What she said.</b> The lecturer gave D&amp;O insurance as the non-life example closest to corporate "
         "finance. She linked it to lecture 4: under corporate law directors should act in shareholders' "
         "interest and can be sued if they do not, while the business judgment rule protects decisions made in "
         "good faith on the information they had. If a class action or derivative suit is filed, the directors can "
         "use their D&amp;O insurance. All board directors have it, she said.</p>"
         "<p><b>The case.</b> The insured event is a lawsuit against the directors: liability.</p>"
         "<p><b>The usual mix-up.</b> Protecting a person is not the same as life insurance. What counts is the "
         "kind of event insured.</p>"
         "<p><b>Remember:</b> liability, including D&amp;O, is non-life insurance.</p>",
)

statisk(
    "ins-l04", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the two risk modelling methods for sustainability in insurance and what each is for.",
        "Scenario analysis evaluates a range of possible outcomes, good and bad. Catastrophe modelling estimates "
        "the losses from catastrophic events such as earthquakes, hurricanes and floods.",
        "<p><b>Step 1: does the question ask about a range of futures or about one extreme event?</b></p>"
        "<p><b>Step 2: which method is built for that question?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Bergen Forsikring's board asks one question: «If a hurricane as strong as the worst we can imagine hit "
      "the west coast next year, how much would we have to pay out and could we survive it?»</p>"
      "<p>Following the lecturer in lecture 12, which tool answers this question?</p>",
    alternativer=[
        R("Catastrophe modelling, which looks at the losses from an extreme event"),
        F("Scenario analysis over a range of warming paths and their probabilities",
          "A range of warming paths answers a different question: how claims develop across possible futures."),
        F("A materiality matrix of the issues that matter most to stakeholders",
          "A materiality matrix ranks issues. It does not estimate losses."),
        F("The average annual loss, which shows the loss in a typical year",
          "The average describes a normal year. The board asks about the extreme one."),
    ],
    kort="<p><b>Catastrophe modelling.</b> It estimates what one extreme event would cost the insurer, much like the "
         "sensitivity analysis of earlier lectures.</p>",
    full="<p><b>Two methods.</b> In lecture 12 the lecturer named two methods for sustainability in insurance. "
         "Scenario analysis needs an understanding of which scenarios are likely and their probabilities; the "
         "lecture's example is DNB (2017), De Nederlandsche Bank, projecting claims at 1.5 °C and 3.5 °C. "
         "Catastrophe modelling, she said, is a bit like the sensitivity analysis from earlier lectures: it looks "
         "at extreme cases and asks how much a catastrophe such as a flood, an earthquake or a hurricane would "
         "cost.</p>"
         "<p><b>The case.</b> The board asks about one extreme event and whether the insurer survives it. That is "
         "the catastrophe model's question. The model runs from hazard through vulnerability, exposure and "
         "financial loss to the platform.</p>"
         "<p><b>The usual mix-up.</b> The average annual loss describes a typical year; catastrophes are low "
         "probability, high impact events in the tail.</p>"
         "<p><b>Remember:</b> a range of futures calls for scenario analysis; one extreme event calls for "
         "catastrophe modelling.</p>",
)

statisk(
    "ins-l05", tema=I, type="paastand",
    hjelp=hjelp3(
        "This is about the limit of reinsurance as a way to share catastrophe risk.",
        "Insurers buy insurance from reinsurers, so the risk is divided among several companies. SASB lists "
        "systemic risk management as a material issue for insurers.",
        "<p><b>Step 1: what links insurers to each other through reinsurance?</b></p>"
        "<p><b>Step 2: what happens to the others if one of them fails?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In lecture 12 the lecturer said reinsurance is not the solution to everything.</p>"
      "<p>Which reason did she give?</p>",
    alternativer=[
        R("Insurers are linked through a reinsurance network, so one failure can spread like dominoes"),
        F("Reinsurance spreads risk across companies, which makes the failure of one insurer less contagious",
          "She said the reverse: the reinsurance network links insurers, so one failure can spread."),
        F("Reinsurers are paid by taxpayers, so the cost lands on the public",
          "Taxpayers fund government programmes, which are a separate layer."),
        F("Reinsurance moves catastrophe risk out of the insurance sector to bond investors",
          "Moving risk to bond investors is what cat bonds do. Reinsurance keeps the risk among insurers."),
    ],
    kort="<p><b>Systemic risk.</b> Reinsurance ties insurers together. If one goes down, the others connected to it "
         "are hit too.</p>",
    full="<p><b>Reinsurance.</b> Insurers buy insurance for themselves, so that a big event they cannot pay "
         "alone is partly covered by their own insurers. It can come from another company or from inside a "
         "large insurance group. The lecturer said much of it happens within groups, where information flows "
         "better and adverse selection is smaller.</p><p><b>The limit.</b> In lecture 12 she warned that "
         "reinsurance is not the solution to everything because of systemic risk: if one company goes down, "
         "every company connected to it through the reinsurance network is affected, a domino effect. That is "
         "why SASB lists systemic risk management as a material issue for insurers.</p><p><b>The three "
         "layers.</b> Risk is shared among insurers and reinsurers; government programmes may cover part when "
         "they do not suffice; cat bonds move part of it to bond investors.</p><p><b>The usual mix-up.</b> "
         "Reading reinsurance as a way to move risk out of the insurance sector. That is what cat bonds "
         "do.</p><p><b>Remember:</b> reinsurance spreads risk but also links insurers, so failures can "
         "spread.</p>",
)

statisk(
    "ins-l06", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the layer of catastrophe risk sharing that sits behind insurers and reinsurers.",
        "Insurers and reinsurers share the risk first. Government programmes may cover part of the risk in large "
        "catastrophes when insurance and reinsurance do not suffice. Cat bonds move risk to bond investors.",
        "<p><b>Step 1: which layer is acting in the case?</b></p>"
        "<p><b>Step 2: whose money stands behind that layer?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In a coastal US state, private insurers raise prices sharply and some stop writing home policies. The "
      "state-backed insurer of last resort sees its number of policies more than double.</p>"
      "<p>Following lecture 12, which layer of risk sharing is this and whose money ultimately stands behind "
      "it?</p>",
    alternativer=[
        R("A government programme, backed in the end by taxpayers"),
        F("Reinsurance, backed in the end by the insurers' own shareholders",
          "A state-backed scheme is not a reinsurer. It steps in when private cover is too costly or gone."),
        F("A catastrophe bond, backed in the end by bond investors",
          "A cat bond is a security sold to investors. The case describes a state scheme selling policies."),
        F("Microinsurance, backed in the end by microfinance institutions",
          "Microinsurance serves low-income people and micro-enterprises, often through community groups."),
    ],
    kort="<p><b>A government programme, paid for by taxpayers.</b> The state backstops the risk when private prices "
         "get too high or insurers withdraw.</p>",
    full="<p><b>The layers.</b> Lecture 12 describes three ways to share catastrophe risk: insurers and reinsurers "
         "divide it; government programmes may cover part of it in large catastrophes when insurance and "
         "reinsurance do not suffice (for example the US National Flood Insurance Programme); and cat bonds move "
         "part of it to bond investors.</p>"
         "<p><b>What she said.</b> The FT video shown in class described state-backed schemes where governments "
         "backstop risks when private market prices get too high or private insurers withdraw. The lecturer put "
         "it plainly: this uses taxpayers' money to limit the risk. If a huge catastrophe happens and insurers do "
         "not have enough money, the government backs it up and that money comes from taxpayers.</p>"
         "<p><b>The case.</b> Private cover becomes too costly or disappears and the state scheme grows.</p>"
         "<p><b>The usual mix-up.</b> Thinking government programmes replace reinsurance. They come in behind "
         "it.</p>"
         "<p><b>Remember:</b> when private cover fails, the state steps in and taxpayers pay.</p>",
)

statisk(
    "ins-l07", tema=I, type="paastand",
    hjelp=hjelp3(
        "This is about why a catastrophe bond pays more than an ordinary bond.",
        "A cat bond is a corporate bond that lets the issuer skip or defer scheduled payments if a catastrophic "
        "loss occurs. In finance, a higher expected return compensates for bearing more risk.",
        "<p><b>Step 1: what can happen to the investor's payments after a catastrophe?</b></p>"
        "<p><b>Step 2: what would an investor demand for bearing that?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>An insurer issues a catastrophe bond with a coupon well above that of its ordinary bonds of the same "
      "maturity.</p><p>Following the lecturer's explanation in lecture 12, why is the coupon higher?</p>",
    alternativer=[
        R("It pays investors for the risk of losing coupons or principal if a catastrophe hits"),
        F("It pays investors extra after a catastrophe, when the insurer needs goodwill",
          "After a catastrophe payments are skipped or deferred. Investors get less, not more."),
        F("It reflects a government guarantee that makes the bond safer than ordinary bonds",
          "Nothing in the definition involves a guarantee and a safer bond would pay less."),
        F("It compensates for lower liquidity only, since the catastrophe risk stays with the insurer",
          "The point of a cat bond is that part of the catastrophe risk moves to the investors."),
    ],
    kort="<p><b>Compensation for catastrophe risk.</b> If a catastrophe hits, investors may lose coupons or part of "
         "their principal. The higher coupon is the price of carrying that risk.</p>",
    full="<p><b>The definition.</b> Catastrophe bonds are corporate bonds that allow the issuer to skip or defer "
         "scheduled payments if a catastrophic loss occurs. They move part of the tail risk from the insurer to "
         "bond investors.</p>"
         "<p><b>What she said.</b> In lecture 12 the lecturer contrasted cat bonds with plain vanilla bonds. They "
         "pay a higher coupon, but higher returns always come with higher risk. If a catastrophe happens, you may "
         "not get all your principal back; in a milder case you stop receiving the coupons but recover all your "
         "principal. The FT video shown in class made the same point: cat bonds can offer higher yields than "
         "government bonds, but investors risk losing their money after a catastrophe.</p>"
         "<p><b>The usual mix-up.</b> Thinking investors gain after a disaster. They lose: that is the risk they "
         "are paid for.</p>"
         "<p><b>Remember:</b> a cat bond's extra coupon pays for the chance that a catastrophe wipes out payments.</p>",
)

statisk(
    "ins-l08", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about parametric insurance, one of the new products in the two videos shown in lecture 12.",
        "A parametric policy pays a preset sum when a measured parameter, such as temperature, rainfall, wind "
        "speed or air pressure, passes an agreed threshold. It does not assess the actual loss.",
        "<p><b>Step 1: what triggers the payment, the loss or the measurement?</b></p>"
        "<p><b>Step 2: what is gained by skipping the loss assessment?</b></p>"
        "<p><b>Step 3: what can go wrong for the policyholder?</b></p>",
    ),
    q="<p>Olive farmers buy a policy that pays a fixed sum per hectare as soon as the official temperature reaches "
      "an agreed level. Nobody inspects the groves.</p>"
      "<p>Which assessment matches the lecturer's «two sides» view in lecture 12?</p>",
    alternativer=[
        R("It pays quickly and cheaply, but a farmer gets nothing if damaging heat stays just below the trigger"),
        F("It pays the farmer's assessed loss, so the payout is exact but slow to arrive",
          "Payment follows the measured parameter, not an assessment of the actual loss."),
        F("It suits farmers, but insurers lose on it because farmers can influence the measured temperature",
          "The trigger is an official temperature reading that no farmer controls. The risk that remains lies "
          "with the farmer."),
        F("It is a catastrophe bond, with the farmers in the role of bond investors",
          "This is an insurance policy sold to farmers, not a security sold to investors."),
    ],
    kort="<p><b>Fast and cheap, but it can miss.</b> Paying on a measured trigger skips loss assessment, which cuts "
         "costs. But if the trigger is narrowly missed, a damaged policyholder gets nothing.</p>",
    full="<p><b>Parametric insurance.</b> Instead of compensating after losses are reported, the insurer "
         "monitors a parameter such as rainfall or temperature and pays a lump sum when it passes a threshold."
         " Both videos in lecture 12 described it: the Economist showed olive farmers paid per hectare once "
         "temperatures reached a set level and the FT showed a Caribbean hurricane that narrowly missed an air"
         " pressure threshold, so no payout was triggered although many homes lost power.</p><p><b>What she "
         "said.</b> The lecturer contrasted the two videos. One showed the bright side: simple, cheap, quick "
         "payment and lower costs that can bring premiums down. The other showed that customers can be left "
         "without cover when the target is just missed. Her take-home point: each product has two sides, so "
         "designing products and policy that improve welfare is hard.</p><p><b>The usual mix-ups.</b> Thinking"
         " the payout follows an assessed loss, or confusing a parametric policy with a cat bond. Both can use"
         " triggers, but one is cover for a client, the other a bond for investors.</p><p><b>Remember:</b> "
         "parametric cover trades accuracy for speed and cost.</p>",
)

statisk(
    "ins-l09", tema=I, type="paastand",
    hjelp=hjelp3(
        "This is about why insurers' risk models struggle with climate change, as the Economist video in lecture 12 "
        "explained.",
        "A model estimated on past data assumes the future looks like the past. The catastrophe model starts from "
        "the hazard: the extent and intensity of the event.",
        "<p><b>Step 1: what data do insurers' models rely on?</b></p>"
        "<p><b>Step 2: what do they assume about that period?</b></p>"
        "<p><b>Step 3: does that assumption still hold?</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>The Economist video shown in lecture 12 explained why insurers find it hard to predict losses from "
      "extreme weather.</p><p>Which reason did it give?</p>",
    alternativer=[
        R("They rely on decades of past data that assume a stable climate"),
        F("Their models ignore past data and rely only on the views of clients",
          "The problem is the reverse: the models lean on past data."),
        F("Their models assume claims fall as climate change slows",
          "The video described losses growing, not models that expect them to fall."),
        F("Regulators forbid insurers to use climate scenarios in their models",
          "Solvency II now asks insurers to integrate sustainability risks into risk management."),
    ],
    kort="<p><b>Outdated data.</b> Models look at 30 to 40 years of history and assume the environment was stable. "
         "They model a world that no longer exists.</p>",
    full="<p><b>The video.</b> In lecture 12 the class watched the Economist on whether one can insure against "
         "climate change. Insurers rely on information that is obsolete: their models look at maybe 30 or 40 "
         "years of data and assume the environment in that period was stable, so they describe a world that does "
         "not really exist anymore. The result is rising premiums and, at some point, premiums that become "
         "unaffordable.</p>"
         "<p><b>Link to the catastrophe model.</b> Climate change works on the hazard component, the extent and "
         "intensity of the event. A hazard estimated on a stable past will understate today's storms and floods.</p>"
         "<p><b>What she added.</b> The lecturer stressed that climate change changes the probability of disasters "
         "and so the risk models and technical provisions of insurers. The video ended by saying the world "
         "cannot be insured against climate change; insurers' crucial role is to help limit losses.</p>"
         "<p><b>Remember:</b> a model calibrated on a stable past understates a changing climate.</p>",
)

statisk(
    "ins-l10", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the four UN Principles for Sustainable Insurance and which one fits a loss-reduction step.",
        "The principles run outwards: embed ESG in decisions (1), work with clients and business partners (2), work "
        "with governments, regulators and other stakeholders (3), disclose progress (4).",
        "<p><b>Step 1: who does the insurer work with in the case?</b></p>"
        "<p><b>Step 2: what is the aim: own decisions, clients, society or reporting?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Sørland Forsikring offers lower premiums to homeowners who install flood-proof doors and storm shutters"
      ". It also advises them on which measures cut damage most.</p>"
      "<p>Which Principle for Sustainable Insurance does this put into practice?</p>",
    alternativer=[
        R("Working with clients to raise awareness, manage risk and develop solutions"),
        F("Embedding ESG issues in the insurer's own decision-making",
          "Principle 1 is internal. Here the insurer works directly with its customers."),
        F("Working with governments and regulators to promote action across society",
          "Principle 3 involves authorities and other key stakeholders. Here only homeowners are involved."),
        F("Disclosing progress on the principles publicly and regularly",
          "Principle 4 is about reporting and nothing is reported in the case."),
    ],
    kort="<p><b>Principle 2.</b> The insurer works with its clients to manage risk and develop solutions: discounts "
         "and advice that limit losses.</p>",
    full="<p><b>The principles.</b> The UNEP FI Principles for Sustainable Insurance, the insurance counterpart to "
         "the PRI, ask insurers to: (1) embed ESG issues in their decision-making; (2) work with clients and "
         "business partners to raise awareness, manage risk and develop solutions; (3) work with governments, "
         "regulators and other key stakeholders to promote action across society; (4) demonstrate accountability "
         "and transparency by disclosing progress.</p>"
         "<p><b>From the lecture.</b> The Economist video in lecture 12 said many insurers already offer discounts "
         "to homeowners who install metallic shutters or flood-proof doors and that insurers, maybe with banks, "
         "could help finance flood defences. Helping to limit losses is the crucial role insurers can play. The "
         "lecturer noted that the major insurers have signed the PSI, as with the banking and investing "
         "principles.</p>"
         "<p><b>The case.</b> Discounts and advice to customers is principle 2.</p>"
         "<p><b>The usual mix-up.</b> A flood barrier built with a city would be principle 3.</p>"
         "<p><b>Remember:</b> own decisions, clients, society, reporting: that is the order.</p>",
)

statisk(
    "ins-l11", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the SASB material issues for insurers and which one a practice towards customers touches.",
        "SASB lists four material issues for insurers, under social capital, business model and innovation and "
        "leadership and governance. Only one of them sits under social capital: it concerns how products reach "
        "customers.",
        "<p><b>Step 1: who is harmed in the case?</b></p>"
        "<p><b>Step 2: is the problem in how the product was sold and described?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Elvedal Forsikring's sales staff told customers that its home policy covered water damage of "
      "every kind. When basements flood, the insurer refuses to pay, pointing to an exception deep in the "
      "contract.</p><p>Which SASB material issue for insurers does this raise, as the lecturer described "
      "it?</p>",
    alternativer=[
        R("Selling practices and product labelling"),
        F("Systemic risk management", "Systemic risk is about failures spreading through the financial system. "
                                      "This is about how customers are treated."),
        F("Physical impacts of climate change", "The floods are physical events, but the issue raised is the "
                                                "refusal and the misleading label."),
        F("Business ethics", "Business ethics is on SASB's list for banks, not on the insurers' list."),
    ],
    kort="<p><b>Selling practices and product labelling.</b> A product sold with a promise that the contract "
         "does not keep is the social capital issue on SASB's insurance list.</p>",
    full="<p><b>The list.</b> SASB lists four material issues for insurers: selling practices and product "
         "labelling; product design and lifecycle management; physical impacts of climate change; systemic "
         "risk management. On top come the material issues of the insurer's investments.</p><p><b>What she "
         "said.</b> In lecture 12 the lecturer called this a social issue: how the company sells its products "
         "and labels them, for example as social or environmentally friendly and whether that is really the "
         "case. She described more and more cases where clients bought insurance, had an incident and were "
         "told that the specific scenario did not fit the contract, so they would not be paid.</p><p><b>The "
         "case.</b> The sales pitch promised more than the contract delivered.</p><p><b>The usual mix-up.</b> "
         "The flood is a physical event, but the material issue here is how the product was sold. Business "
         "ethics belongs to SASB's bank map.</p><p><b>Remember:</b> what the product is called and what it "
         "pays must match.</p>",
)

statisk(
    "ins-l12", tema=I, type="paastand",
    hjelp=hjelp3(
        "This is about microinsurance and why climate change makes it more relevant, as the lecturer framed it.",
        "Microinsurance is financial protection of low-income people and micro-enterprises against health and "
        "property risks. Climate change raises premiums on ordinary insurance.",
        "<p><b>Step 1: who could not afford insurance even before?</b></p>"
        "<p><b>Step 2: what happens to that group when premiums rise?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In lecture 12 the lecturer introduced microinsurance right after discussing how climate change pushes "
      "insurance premiums up.</p><p>Which link did she draw?</p>",
    alternativer=[
        R("Rising premiums price even more people out, so the low-income group it serves grows"),
        F("Rising premiums make microinsurance unnecessary, since states then insure the poor",
          "Government programmes cover large catastrophes behind insurers, not low-income households in general."),
        F("Microinsurance is easy to make profitable, so commercial insurers can absorb the rise",
          "The lecture says microinsurance firms are difficult to sustain and make profitable."),
        F("Microinsurance covers only large firms that can no longer afford catastrophe cover",
          "It targets low-income people and micro-enterprises, not large firms."),
    ],
    kort="<p><b>More people are priced out.</b> Low-income people could not afford insurance before premiums rose "
         "and climate-driven increases push even more out. That is the gap microinsurance targets.</p>",
    full="<p><b>Microinsurance.</b> Schoenmaker &amp; Schramade (2019) define it as financial protection of "
         "low-income people and micro-enterprises. It covers health risks (illness, injury, death) and property "
         "risks, for example through crop and health insurance and helps people absorb shocks and avoid the "
         "poverty trap. Suppliers are commercial insurers, community-based organisations and cooperatives and "
         "microfinance institutions.</p>"
         "<p><b>What she said.</b> In lecture 12 the lecturer tied it to the rest of the lecture: with more natural "
         "disasters, premiums have been rising and fewer people can afford insurance. Low-income people could not "
         "afford it even before premiums rose, not to mention now. These are the people microinsurance targets. "
         "She said it is most often supplied by community-based organisations and microfinance institutions.</p>"
         "<p><b>The usual mix-up.</b> The social impact is clear (better access to healthcare, fewer catastrophic "
         "expenditures), but the economic side is hard: microinsurance firms are difficult to sustain and make "
         "profitable.</p>"
         "<p><b>Remember:</b> as premiums rise, the gap microinsurance fills gets larger.</p>",
)

# ============================================================== koalisjoner
# Opptak 12 fra 42:10 til 1:00:38. coa-l08 og coa-l09 bygger på Loorbach-intervjuet som ble
# vist i timen (foil 16). Manualen k13 støtter frontløpere, eksperimenter og felles visjon.
C = "koalisjoner"

statisk(
    "coa-l01", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about one motive for joining a coalition and the theory from earlier lectures the lecturer tied "
        "it to.",
        "The six motives are collective advocacy, reputation, peer effect, outside pressure, risk avoidance and "
        "collective engagement. The lecturer asked the class to connect each to a theory from the course.",
        "<p><b>Step 1: what does the bank want outsiders to believe?</b></p>"
        "<p><b>Step 2: where in the course did an action serve to convey that belief?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Havbank joins a well-known banking coalition. Its chief executive says the main point is that investors, "
      "clients and rival banks will see that Havbank takes sustainability seriously.</p>"
      "<p>Which theory from earlier in the course did the lecturer tie this kind of motive to?</p>",
    alternativer=[
        R("Signaling, as when a firm issues a green bond"),
        F("The washing machine, as when an activist buys a polluter to clean it up",
          "The washing machine is about changing a firm through ownership, not about showing commitment."),
        F("Free riding, as when a member enjoys the label without following the rules",
          "Free riding is a risk for the coalition, not the motive for a credible member to join."),
        F("Adverse selection, as when only weak borrowers seek bank loans",
          "Adverse selection is about hidden information before a contract."),
    ],
    kort="<p><b>Signaling.</b> The lecturer linked reputation and the peer effect to the signaling story from green "
         "bonds: membership tells the world the firm cares about sustainability.</p>",
    full="<p><b>The motives.</b> Lecture 13 lists six motives to join a coalition: collective advocacy, reputation, "
         "peer effect, outside pressure, risk avoidance and collective engagement.</p>"
         "<p><b>What she said.</b> The lecturer urged the class to connect the motives to theories from the course. "
         "Reputation and the peer effect link to the signaling effect: issuing a green bond signals to society, "
         "investors and peers that the firm takes sustainability seriously (Flammer 2021). Joining a coalition "
         "sends the same kind of signal. Outside pressure works similarly: a firm under fire from consumers or "
         "NGOs signals that it cares. Collective advocacy and engagement link to the active ownership papers on "
         "the governance side.</p>"
         "<p><b>The case.</b> Havbank wants investors, clients and rivals to see it as serious.</p>"
         "<p><b>The usual mix-up.</b> Free riding is what a coalition must guard against. A signal is only "
         "credible if the coalition makes shirking visible.</p>"
         "<p><b>Remember:</b> joining for reputation is sending a signal, like a first green bond.</p>",
)

statisk(
    "coa-l02", tema=C, type="paastand",
    hjelp=hjelp3(
        "This is about the risk avoidance motive for joining a coalition and why the lecturer said it is not "
        "redundant.",
        "Risk avoidance means avoiding the risk of stranded assets. In the banking lecture, Weber (2010) showed "
        "that adding sustainability criteria improves credit risk predictions.",
        "<p><b>Step 1: if risk management were complete, what would already be in it?</b></p>"
        "<p><b>Step 2: what does the evidence say about whether it is?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>A sceptical board member says: «We already manage our risks. If climate and social issues matter "
      "financially, our models include them, so joining a coalition to avoid risk adds nothing.»</p>"
      "<p>How did the lecturer answer this kind of objection in lecture 13?</p>",
    alternativer=[
        R("E and S issues belong in the models in principle, but they are not there yet, so they must be added "
          "actively"),
        F("The board member is right: banks' and investors' models already include E and S issues in the risk "
          "premium",
          "The lecturer said E and S issues are apparently not yet incorporated."),
        F("Risk avoidance is about reputation: joining shows the market that the firm is a sustainability "
          "leader",
          "Being seen as a leader is the reputation motive. Risk avoidance is about stranded assets."),
        F("Risk avoidance is about escaping the coalition's own sanctions against members that miss targets",
          "The motive is avoiding the risk of stranded assets. Most coalitions have no sanctions."),
    ],
    kort="<p><b>They should be, but they are not yet.</b> If risk management were done properly E and S issues would "
         "already be in it, but so far that is not the case, so they must be taken into account actively.</p>",
    full="<p><b>The motive.</b> Risk avoidance as a reason to join a coalition is about avoiding the risk of "
         "stranded assets (Litterman 2015).</p><p><b>What she said.</b> In lecture 13 the lecturer linked it "
         "to incorporating sustainability into risk management. She recalled the discussion from the banking "
         "lecture: if we were doing risk management properly, shouldn't climate or social issues already be in"
         " the valuation or risk management? Apparently not so far. So investors need to actively take E and S"
         " issues into account. The evidence she used then was Weber (2010): adding sustainability criteria "
         "improves the prediction of a debtor's financial performance, which would not happen if those risks "
         "were already captured.</p><p><b>The usual mix-ups.</b> Concluding that what should be priced is "
         "priced, or confusing risk avoidance with the reputation motive. The point of the lecture is the gap "
         "between what should be in the models and what is.</p><p><b>Remember:</b> ESG risks belong in risk "
         "management, but the evidence says they are not fully there yet.</p>",
)

statisk(
    "coa-l03", tema=C, type="paastand",
    hjelp=hjelp3(
        "This is about the first of Ostrom's design principles as applied to sustainability coalitions.",
        "A coalition needs clearly defined boundaries. The lecturer explained them with a trade-off: think about "
        "what happens at both extremes.",
        "<p><b>Step 1: what happens if anyone at all can join?</b></p>"
        "<p><b>Step 2: what happens if almost nobody can meet the bar?</b></p>"
        "<p><b>Step 3: pick the option that covers both.</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In lecture 13 the lecturer explained Ostrom's principle of clearly defined boundaries for a "
      "coalition.</p><p>Which statement matches her explanation?</p>",
    alternativer=[
        R("Too broad and anyone joins, so it means little; too strict and almost nobody qualifies"),
        F("Boundaries set how members vote on changes to the rules, balancing large and small members",
          "Who may help change the rules is collective choice, a separate principle."),
        F("Boundaries refer to the coalition's ambition, scored from SF 1.0 to 3.0",
          "Ambition is scored under membership rules. Boundaries are measured by coverage of the sector."),
        F("Boundaries concern how conflicts between members are resolved",
          "Resolving conflicts is a separate principle: the conflict-resolution mechanism."),
    ],
    kort="<p><b>Both extremes fail.</b> If the boundary is so broad that everyone can enter, the coalition is "
         "pointless. If it is so strict that nobody can meet it, it fails as an incentive.</p>",
    full="<p><b>The principle.</b> Schoenmaker &amp; Schramade apply Ostrom's (1990) principles for governing "
         "common resources to coalitions: clearly defined boundaries, membership rules restricting the use of "
         "the common good, collective-choice arrangements, monitoring, sanctions and rewards and a conflict-"
         "resolution mechanism. In Table 4.3 boundaries are measured by coverage: what share of the relevant "
         "sector the members hold.</p><p><b>What she said.</b> In lecture 13 the lecturer explained the trade-"
         "off. If the boundary is too broad and basically everyone can enter, what is the point of the "
         "coalition? If it is too narrow or strict, so that meeting the requirements is almost impossible, it "
         "is still a poorly designed incentive scheme.</p><p><b>Link to Table 4.3.</b> The same tension shows "
         "in the data: the coalitions with the widest coverage sit at SF 1.0/2.0 and the SF 3.0 ones cover "
         "under 1% of their group.</p><p><b>The usual mix-up.</b> Confusing boundaries with the other "
         "principles: ambition belongs to membership rules, voting on rules to collective choice and disputes "
         "to conflict resolution.</p><p><b>Remember:</b> a coalition's boundary must be neither open to all "
         "nor closed to all.</p>",
)

statisk(
    "coa-l04", tema=C, type="paastand",
    hjelp=hjelp3(
        "This is about the weakest of Ostrom's design features in real sustainability coalitions.",
        "In Table 4.3 most coalitions have no sanctions and only WBCSD can end a membership. Ask what kind of "
        "membership these coalitions are built on.",
        "<p><b>Step 1: can anyone force a firm to join or stay?</b></p>"
        "<p><b>Step 2: what can a firm do if it faces a penalty it dislikes?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Reading Schoenmaker &amp; Schramade's Table 4.3, the lecturer noted that most coalitions have no real "
      "sanction scheme.</p><p>Which reason did she give?</p>",
    alternativer=[
        R("Most coalitions are voluntary, which makes strict sanctions hard to impose"),
        F("Sanctions are banned by EU law for private coalitions",
          "The lecture mentions no such ban. The obstacle lies in how coalitions are built."),
        F("Sanctions are unnecessary, since monitoring alone removes free riding",
          "Monitoring gives some incentive, but free riding remains the coalitions' main risk."),
        F("Sanctions would raise the coalitions' coverage too fast",
          "Sanctions would, if anything, keep some firms out. Coverage is not the reason given."),
    ],
    kort="<p><b>Membership is voluntary.</b> Most coalitions are voluntary rather than mandatory, so imposing strict "
         "sanctions is very challenging.</p>",
    full="<p><b>The data.</b> In Table 4.3 PRI has sanctions only for its board, WEF only for its managing board, "
         "the Equator Principles leave compliance to each member and only WBCSD can end a membership for "
         "non-adherence. None has a full conflict-resolution mechanism.</p>"
         "<p><b>What she said.</b> In lecture 13 the lecturer said that, to be fair, most coalitions do not really "
         "have any sanction scheme, because most of them are voluntary, not mandatory. How can you impose a "
         "strict sanction then? It is really challenging. She went on to say she would like governments and "
         "regulators to get more involved, to move from voluntary to mandatory rules.</p>"
         "<p><b>Why it matters.</b> Without sanctions, a member can sign up for the label and shirk: the "
         "free-rider problem. Monitoring and reporting give some incentive, but enforcement is the weak spot.</p>"
         "<p><b>Remember:</b> voluntary membership is why sanctions are rare and why free riding persists.</p>",
)

statisk(
    "coa-l05", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about an obstacle to moving from voluntary coalitions to mandatory rules, which the lecturer "
        "illustrated with evidence from lecture 3.",
        "Rules apply within a jurisdiction. When one jurisdiction is stricter than its neighbours, firms can move "
        "activity to where the rules are weaker.",
        "<p><b>Step 1: where does the rule apply and where does it not?</b></p>"
        "<p><b>Step 2: what does the firm do in response?</b></p>"
        "<p><b>Step 3: what happens to total emissions?</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Country A imposes a strict carbon tax on its own. Within two years a cement maker moves its kilns across "
      "the border to Country B, which has no such tax. The firm keeps selling into Country A.</p>"
      "<p>Which obstacle to government action did the lecturer illustrate with a case like this?</p>",
    alternativer=[
        R("Unequal rules across jurisdictions let firms relocate, so emissions move rather than fall"),
        F("Government's horizon of up to four years, too short for a cement plant's investment cycle",
          "Table 3.1 does cap government's horizon, but the case is about where production goes, not about "
          "timing."),
        F("Corporate lobbying for the status quo, which delayed the tax",
          "The tax was imposed. The firm responded by moving, not by blocking the rule."),
        F("A missing plan for a just transition for the cement workers",
          "The case says nothing about the workers. It shows production crossing a border."),
    ],
    kort="<p><b>Relocation across jurisdictions.</b> When rules differ, firms move to the laxer place, as after "
         "California's cap-and-trade. Uniform rules across countries are hard to achieve.</p>",
    full="<p><b>What she said.</b> In lecture 13 the lecturer said we would like more governments and regulators "
         "involved, to move from voluntary to mandatory rules, but that there are many obstacles. She recalled "
         "the evidence from lecture 3: when California introduced cap-and-trade, many firms moved their "
         "establishments and factories to states with weaker environmental laws (Bartram, Hou &amp; Kim 2022). "
         "This is likely whenever countries differ in how strict their laws are. She said she personally cannot "
         "think of a way to give all countries the same law, but the obstacle must be acknowledged.</p>"
         "<p><b>The case.</b> Country A's tax applies only in Country A. The kilns move and the emissions move "
         "with them.</p>"
         "<p><b>Link.</b> This is the territoriality limit on internalising externalities (lecture 3) and one "
         "reason supranational agreements matter.</p>"
         "<p><b>Remember:</b> a rule that stops at the border can push emissions across it.</p>",
)

statisk(
    "coa-l06", tema=C, type="paastand",
    hjelp=hjelp3(
        "This is about one of Bill Gates's reasons why government policies matter and the risk the lecturer tied "
        "it to.",
        "Physical risks come from climate change itself if little is done. Transition risks come from the "
        "adjustment towards a low-carbon economy: new rules, policies and changed strategies.",
        "<p><b>Step 1: what does a just transition plan help communities cope with?</b></p>"
        "<p><b>Step 2: is that the climate itself or the shift away from fossil fuels?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Of Bill Gates's seven reasons why government policies matter, the lecturer said she especially liked "
      "«plan for a just transition».</p><p>To which kind of risk did she tie it?</p>",
    alternativer=[
        R("Transition risk: the cost of adjusting to new laws, policies and strategies"),
        F("Physical risk: the damage from storms, floods and heat if nothing is done",
          "A just transition plan helps communities through the shift, not through the weather itself."),
        F("Credit migration risk: the price fall when a bond is downgraded",
          "Credit migration is a bond risk from lecture 10."),
        F("Systemic risk: the failure of one insurer spreading to others",
          "Systemic risk in finance is about contagion between institutions."),
    ],
    kort="<p><b>Transition risk.</b> When measures, laws and policies are introduced, firms and communities must "
         "adapt. A just transition plans for who bears that cost.</p>",
    full="<p><b>The two risks.</b> In lecture 13 the lecturer recalled the distinction from lecture 1. Physical "
         "risks are what firms face if nothing is done and the climate keeps deteriorating. Transition risks "
         "arise when we start taking measures: new regulations, laws and policies, so firms must change their "
         "strategies and adapt to a new regulatory era. The Bank of England chart shows the trade-off: high "
         "emission paths bring physical risk, low emission paths transition risk.</p>"
         "<p><b>What she said.</b> Of Gates's list she liked «plan for a just transition» best and asked: how can "
         "we plan for that adjustment? Gates's answer is funding, technical advice and connecting communities that "
         "face the same problems so they can share what works.</p>"
         "<p><b>The usual mix-up.</b> Physical and transition risk are both climate-related, but one comes from "
         "the climate and the other from the response to it.</p>"
         "<p><b>Remember:</b> a just transition is about managing transition risk fairly.</p>",
)

statisk(
    "coa-l07", tema=C, type="begrep",
    hjelp=hjelp3(
        "This is about backcasting and the method from another field the lecturer compared it with.",
        "Backcasting describes the vision for the end point, creates pathways with stepping stones and then "
        "formulates concrete actions for now. Ask which method also starts at the end.",
        "<p><b>Step 1: where does backcasting start, today or at the goal?</b></p>"
        "<p><b>Step 2: which method from economics or finance solves a problem in the same direction?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In lecture 13 the lecturer asked how many students had taken game theory and compared backcasting with "
      "a method from that field.</p><p>Which method did she compare it with?</p>",
    alternativer=[
        R("Backward induction"),
        F("Forecasting by extrapolating current trends", "Extrapolation starts from today and runs forward; "
                                                        "backcasting runs the other way."),
        F("Monte Carlo simulation of many random paths", "Simulating random paths does not fix an end point "
                                                         "first."),
        F("The Nash equilibrium of a one-shot game", "A one-shot equilibrium has no sequence of steps to work "
                                                     "through."),
    ],
    kort="<p><b>Backward induction.</b> Both start from what is known about the end and work back to the decision "
         "that has to be made now.</p>",
    full="<p><b>Backcasting.</b> Lecture 13 presents backcasting as planning «from long-term thinking to short-term "
         "action» (Schoenmaker &amp; Schramade, adapted from Loorbach 2010): describe the vision and ambitions for "
         "the end point, create pathways with stepping stones and formulate concrete actions for now.</p>"
         "<p><b>What she said.</b> The lecturer compared it to backward induction from game theory. You see "
         "something in the future and work backwards: what pathway and stepping stones get us there and, back at "
         "time zero, which concrete actions to start with. She showed McKinsey's 1.5-degree pathway as an "
         "example.</p>"
         "<p><b>The usual mix-up.</b> Forecasting extrapolates today's trends forward and sees where they end. "
         "Backcasting fixes the destination first.</p>"
         "<p><b>Remember:</b> backcasting, like backward induction, starts at the end.</p>",
)

statisk(
    "coa-l08", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about how transition management organises change, as Derk Loorbach described it in the interview "
        "shown in lecture 13.",
        "Transition management takes the long-term view of a radical change and organises small-scale "
        "interventions towards it. It works through frontrunners, experiments and shared long-term visions.",
        "<p><b>Step 1: who is brought into the process?</b></p>"
        "<p><b>Step 2: how is the long-term goal turned into steps?</b></p>"
        "<p><b>Step 3: how do new practices grow?</b></p>"
        "<p><b>Step 4: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>A city wants to run its energy transition the way Derk Loorbach described transition management in the "
      "interview shown in lecture 13.</p><p>Which approach fits his description?</p>",
    alternativer=[
        R("Gather willing frontrunners, envision the future, backcast pathways and scale up experiments"),
        F("Bring all stakeholders to one table and agree a consensus plan before anything starts",
          "He described selective participation: the willing and able, not consensus with everyone."),
        F("Forecast today's energy trends forward and set policy to follow them",
          "Extrapolating trends is forecasting. His process backcasts from a vision of the future."),
        F("Draw up a detailed national blueprint and roll it out from the top in fixed stages",
          "His approach organises many small interventions and experiments, not a single top-down plan."),
    ],
    kort="<p><b>Frontrunners, visions, backcasting, experiments.</b> Loorbach brings the willing and able together, "
         "lets them envision futures, backcasts pathways and accelerates small experiments that can grow.</p>",
    full="<p><b>Transition management.</b> Lecture 13 presents it through Derk Loorbach, director of DRIFT at "
         "Erasmus University Rotterdam. Manual chapter 13 notes that it works through frontrunners, "
         "experiments and shared long-term visions.</p><p><b>The interview.</b> In the video shown in class "
         "Loorbach said transitions are large-scale, radical changes over a long period. Transition management"
         " tries to organise small-scale interventions focused on that long-term change. New practices start "
         "as experiments, mature, build networks and may institutionalise and scale up, while the dominant "
         "regime (such as the fossil energy regime) is destabilised. His process uses «selective "
         "participation»: only the willing and able, the transformative agents, who reflect on the dynamics, "
         "envision futures and through backcasting develop transition scenarios and pathways.</p><p><b>The "
         "usual mix-up.</b> Thinking a transition needs consensus with everyone, a forecast of current trends "
         "or one central plan first.</p><p><b>Remember:</b> transition management grows the new from "
         "frontrunners and experiments, steered by a long-term vision.</p>",
)

statisk(
    "coa-l09", tema=C, type="fakta",
    hjelp=hjelp3(
        "This is about what Derk Loorbach, in the interview shown in lecture 13, sees as the hardest part of "
        "sustainability transitions.",
        "Loorbach distinguishes technological innovation from changes in institutions, behaviour and culture. Ask "
        "which of the two he says is already largely in place.",
        "<p><b>Step 1: do superior green technologies exist already?</b></p>"
        "<p><b>Step 2: what still has to change for them to be used?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>In the interview shown in lecture 13, Derk Loorbach was asked how technology plays into sustainability "
      "transitions.</p><p>Which view did he give?</p>",
    alternativer=[
        R("The technologies often exist already; changing institutions, behaviour and culture is harder"),
        F("Technology is the main barrier, since the needed solutions have not been invented",
          "He said superior technologies such as electric cars and renewables are already there."),
        F("Technology does not matter, so transitions should avoid new technologies",
          "He said technology should play a role and can enable change, just not alone."),
        F("Technology will deliver the transition on its own once prices fall",
          "He said technological innovation alone will not bring a sustainable future."),
    ],
    kort="<p><b>Technology is the least of the problems.</b> Superior technologies often exist. The bigger "
         "challenge is the institutional, behavioural and cultural context: mindsets, habits and routines.</p>",
    full="<p><b>The interview.</b> Loorbach said that in modern history technological innovation was perhaps the "
         "most dominant driver of progress. In sustainability, he said, technology is the least of our problems: "
         "superior technologies such as electric cars and renewable energy are often already there. The challenge "
         "is to change the institutional, behavioural and cultural context. It is a co-evolution, so technology "
         "plays a role and can enable and accelerate change, but technological innovation alone will not bring a "
         "sustainable future.</p>"
         "<p><b>Why it fits the lecture.</b> Gates's list makes a similar point from the policy side: work on "
         "technology, policy and markets at the same time and overcome non-market barriers such as missing "
         "information, trained personnel or incentives.</p>"
         "<p><b>The usual mix-up.</b> Reading «least of our problems» as «does not matter». He gives technology a "
         "role, just not the leading one.</p>"
         "<p><b>Remember:</b> in transitions, the hard part is people and institutions, not the gadgets.</p>",
)

statisk(
    "coa-l10", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about telling apart the motives for joining a coalition when a case mentions rivals.",
        "Peer effect: membership of peers pushes a firm to join to avoid a competitive disadvantage. Reputation: "
        "being identified as a sustainability leader. Outside pressure: consumers, investors or NGOs push the "
        "firm.",
        "<p><b>Step 1: who prompted the decision?</b></p>"
        "<p><b>Step 2: is the firm trying to lead or trying not to fall behind?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>For years Fjell Kapital, a mid-sized asset manager, stayed out of an investor coalition. After its three "
      "closest rivals join, it signs up within a month. Its chief executive explains: «We cannot be the only one "
      "left outside when clients compare us.»</p><p>Which motive is this?</p>",
    alternativer=[
        R("Peer effect"),
        F("Reputation", "Reputation is about standing out as a leader. Fjell Kapital is joining late to avoid "
                        "falling behind."),
        F("Outside pressure", "No consumer, investor or NGO is pushing Fjell Kapital in the case. Its rivals' "
                              "choices are."),
        F("Collective engagement", "Collective engagement is about pressing companies together, which the case "
                                   "does not mention."),
    ],
    kort="<p><b>Peer effect.</b> Rivals joined and staying out would mean a competitive disadvantage.</p>",
    full="<p><b>The motives.</b> Lecture 13 lists collective advocacy, reputation, peer effect, outside pressure, "
         "risk avoidance and collective engagement. The peer effect is that membership of peers pushes firms to "
         "join, to avoid a competitive disadvantage.</p>"
         "<p><b>What she said.</b> The lecturer linked reputation and the peer effect to signaling: membership "
         "tells clients and rivals the firm takes sustainability seriously. The two differ in direction. "
         "Reputation is about being identified as a leader; the peer effect is about not being left behind once "
         "others have moved.</p>"
         "<p><b>The case.</b> Fjell Kapital moved only after its rivals did, to avoid looking worse when clients "
         "compare. It is not leading and no outside group is pushing.</p>"
         "<p><b>The usual mix-up.</b> Outside pressure comes from consumers, investors and NGOs; the peer effect "
         "comes from competitors' choices.</p>"
         "<p><b>Remember:</b> joining because rivals did is the peer effect.</p>",
)

statisk(
    "coa-l11", tema=C, type="paastand",
    hjelp=hjelp3(
        "This is about the question «Who should fix climate change?» that closed the content of lecture 13.",
        "Schoenmaker &amp; Schramade place five players side by side: government, civil society, "
        "corporates, investors and households, each with its own horizon, mechanisms and threats.",
        "<p><b>Step 1: does any single player have both the tools and the horizon?</b></p>"
        "<p><b>Step 2: what follows for who must act?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>Lecture 13 ended its content with a video titled «Who should fix climate change?».</p>"
      "<p>Which answer fits the lecture?</p>",
    alternativer=[
        R("Everyone: all five players in Table 3.1, from government to households"),
        F("Mainly government and corporates, since households have little influence on emissions",
          "Households act through buying decisions, the sharing economy and elections. All five players have a "
          "part."),
        F("Investors and banks, through their lending and investment strategies",
          "Investors face short-termism and a long investment chain. They are one player among five."),
        F("Government and civil society, which together set the rules and lead the public debate",
          "Corporates, investors and households must act too. No single player or pair can do it alone."),
    ],
    kort="<p><b>All five players.</b> Each has tools and threats and none can do it alone. The lecturer said we "
         "all need to take initiative because we are all in this together.</p>",
    full="<p><b>Table 3.1.</b> Schoenmaker &amp; Schramade place five players side by side. Government has a strong "
         "leadership role through taxation and regulation but a horizon of up to four years and free-rider "
         "behaviour. Civil society has the public voice of NGOs but can be single issue and fragmented. "
         "Corporates are key for transformation but face short-termism and lobbying for the status quo. Investors "
         "act through investment and engagement but face short-termism and a long investment chain. Households "
         "act through buying decisions and elections but face free riding and aversion to change.</p>"
         "<p><b>What she said.</b> In lecture 13 the lecturer asked the class to watch the video at home and said "
         "it is thought-provoking: we all need to and should take initiative in fixing the problem, because we "
         "are all in this together. Gates's last slide made the same point for individuals as citizens, consumers "
         "and employees.</p>"
         "<p><b>Remember:</b> no single player can fix climate change; all five have a part.</p>",
)

statisk(
    "coa-l12", tema=C, type="tolkning",
    hjelp=hjelp3(
        "This is about what the lecturer wanted governments and regulators to add to voluntary coalitions.",
        "Private and public action reinforce each other. Governments decide on laws, regulation, taxation and "
        "carbon pricing and can monitor and sanction deviations. Voluntary coalitions rarely sanction.",
        "<p><b>Step 1: what is missing in the coalition in the case?</b></p>"
        "<p><b>Step 2: who can supply that?</b></p>"
        "<p><b>Step 3: test the other options.</b> Each wrong one fails on one concrete point: a swapped term, a reversed direction or a claim the lecture does not make.</p>",
    ),
    q="<p>For ten years a voluntary climate pledge for banks has grown to many members. Members that miss their "
      "targets face no consequence and lending to fossil fuels has hardly changed.</p>"
      "<p>Which step did the lecturer in lecture 13 say would help move things forward?</p>",
    alternativer=[
        R("More involvement by governments and regulators, moving from voluntary rules to mandatory ones"),
        F("Opening the pledge to more members, so that peer effects pull the laggards along",
          "Table 4.3 shows that broader coalitions are less ambitious. More members add no consequences."),
        F("Adding a conflict-resolution mechanism so that members can settle disputes quickly",
          "The problem in the case is missing consequences, not disputes between members."),
        F("Relying on investors to sell the shares of banks that miss their targets",
          "Ten years without effect is why she looked to government rather than markets."),
    ],
    kort="<p><b>Government involvement.</b> She wanted more governments and regulators involved, because that can "
         "force a move from voluntary rules to mandatory regulation.</p>",
    full="<p><b>The problem.</b> Most coalitions are voluntary and lack sanctions, so members can sign up and shirk. "
         "That is the free-rider problem.</p>"
         "<p><b>What she said.</b> In lecture 13 the lecturer said we would like more and more governments and "
         "regulatory bodies to get involved, because that can really force us to progress from voluntary rules "
         "and disclosures to mandatory regulation. She acknowledged obstacles, such as firms relocating to places "
         "with weaker laws. The same path ran through the whole course: green bonds went from voluntary ICMA "
         "principles to an EU standard and reporting from voluntary frameworks to the CSRD.</p>"
         "<p><b>The government role.</b> Governments decide on laws, regulation, taxation and carbon pricing and "
         "can monitor and sanction deviations. Private and public action reinforce each other.</p>"
         "<p><b>The usual mix-up.</b> Thinking bigger coalitions are more ambitious. Table 4.3 says otherwise.</p>"
         "<p><b>Remember:</b> where voluntary coalitions cannot sanction, government can.</p>",
)
