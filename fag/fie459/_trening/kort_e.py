# -*- coding: utf-8 -*-
"""Eksamensstil FIE459, pakke E: korte spørsmål etter foreleserens eksempler.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md.

   gjest (gst-k01 … gst-k17, gst-j01 … gst-j07): PwC, Folketrygdfondet,
   Fondsfinans, DNB og Heidelberg Materials. Bare det lysbildeteksten selv sier.
   artikler (art-k01 … art-k14, art-j01 … art-j04): Starks (2023) og Hart og
   Zingales (2017). Alt er sjekket mot artikkelteksten.
   gst-k15 … k17, gst-j07 og art-k11 … k14 kom til 9. desember 2026 for å tette
   hull som kontrollen fant.
"""
from trening_lib import *  # noqa: F401,F403

G = "gjest"
A = "artikler"

# ===========================================================================
# GJEST: PwC
# ===========================================================================

statisk(
    "gst-k01", tema=G, type="begrep",
    hjelp=hjelp3(
        "PwC's three approaches to sustainability work and the slogan attached to each.",
        "PwC's pyramid has reporting and attestation at the base, operations and innovation in the middle and "
        "strategy at the top. Each layer has its own driver and its own slogan.",
        "<p>Ask which slogan is about being honest in what you report, not about changing the firm.</p>",
    ),
    q="<p>In PwC's three approaches to sustainability, the reporting- and compliance-driven approach carries the "
      "slogan:</p>",
    alternativer=[
        R("«Keep it real»"),
        F("«Make it a reality»", "This slogan belongs to the transformation-driven layer, operations and innovation."),
        F("«Design the new reality»", "This slogan belongs to the strategy-driven layer at the top."),
        F("«Greenwashing is over»", "This is a quote from Bruno Le Maire on another PwC slide, not one of the three slogans."),
    ],
    kort="<p><b>«Keep it real».</b> Reporting and attestation is about telling the truth about what the firm "
         "does.</p>",
    full="<p>PwC showed three approaches, «all equally important». Reporting and attestation is reporting- and "
         "compliance-driven: «keep it real». Operations and innovation is transformation-driven: «make it a "
         "reality». Strategy is strategy-driven: «design the new reality». The usual mix-up is to swap the two "
         "slogans that contain «reality».</p><p><b>Remember:</b> report = keep it real, operate = make it a "
         "reality, strategy = design the new reality.</p>",
)

statisk(
    "gst-k02", tema=G, type="begrep",
    hjelp=hjelp3(
        "The abbreviation IRO in sustainability reporting under CSRD, as PwC presented it.",
        "PwC's CSRD slide lists strategy and business model, double materiality, governance and the handling of "
        "IRO. The letters name the three things a company must identify and manage for each material topic.",
        "<p>Think of the two directions of double materiality: what the firm does to the world and what the world "
        "does to the firm.</p>",
    ),
    q="<p>In CSRD reporting, as PwC presented it, the abbreviation IRO stands for:</p>",
    alternativer=[
        R("Impacts, risks and opportunities"),
        F("Indicators, reporting and oversight", "These are parts of a reporting process, but they are not what the letters stand for."),
        F("Investments, returns and outcomes", "These are investor terms. IRO is about what a company must identify for each sustainability topic."),
        F("Impacts, regulation and obligations", "Only the first word is right. The other two letters are not about legal duties."),
    ],
    kort="<p><b>Impacts, risks and opportunities.</b> PwC's CSRD slide says «Handling IRO (impact, risk, "
         "opportunities)».</p>",
    full="<p>Under CSRD and the ESRS a company reports on its material impacts, risks and opportunities. Impacts "
         "are what the company does to people and the environment. Risks and opportunities are what sustainability "
         "matters do to the company's finances. Together they mirror double materiality, which stood on the same "
         "PwC slide.</p><p><b>Remember:</b> IRO = impacts, risks and opportunities.</p>",
)

statisk(
    "gst-k03", tema=G, type="fakta",
    hjelp=hjelp3(
        "A quote on measurement that PwC used to argue that ESG reporting is more than compliance.",
        "PwC showed the quote on a slide of its own and repeated it above the ladder from reporting to monitoring "
        "to steering.",
        "<p>The author is a management thinker, not a finance professor or a politician.</p>",
    ),
    q="<p>PwC quoted «You can't manage what you don't measure». The slide attributes the quote to:</p>",
    alternativer=[
        R("Peter Drucker"),
        F("Bruno Le Maire", "PwC quoted the French minister on another slide, saying that greenwashing is over."),
        F("Milton Friedman", "Friedman is known in this course for the 1970 article on the social responsibility of business."),
        F("Alex Edmans", "Edmans wrote «The end of ESG», quoted by Folketrygdfondet."),
    ],
    kort="<p><b>Peter Drucker.</b> PwC's slide gives his name under the quote.</p>",
    full="<p>PwC used the Drucker quote to say that ESG data should be used for monitoring and steering, not only "
         "for the external report. The other names appear in the course with other messages: Le Maire on "
         "greenwashing, Friedman on profits and Edmans on the end of ESG.</p><p><b>Remember:</b> «You can't manage "
         "what you don't measure» = Drucker, on PwC's slides.</p>",
)

janei(
    "gst-j01", tema=G,
    q="<p>Did the EU's Omnibus package widen the group of companies required to report under CSRD, according to "
      "PwC?</p>",
    ja=False,
    felle="<p>PwC's slide shows higher thresholds after the Omnibus, not lower ones. Check the direction of the "
          "change.</p>",
    kort="<p><b>No.</b> The Omnibus narrows the scope drastically: the thresholds rise to at least 1000 employees "
         "and net turnover above 450 MEUR.</p>",
    full="<p>PwC's slide is titled «EU's Omnibus package drastically change the scope of entities required to "
         "report according to CSRD». Before the Omnibus there were three waves with lower thresholds. After it, "
         "only companies with at least 1000 employees and net turnover above 450 MEUR are covered. The Commission "
         "estimates that 80 percent of the companies covered fall outside the scope.</p><p><b>Remember:</b> "
         "Omnibus = fewer companies report.</p>",
    hjelp=hjelp3(
        "The EU Omnibus package and the scope of CSRD, from PwC's guest lecture.",
        "PwC compared the scope «pre Omnibus» (three waves with their own size criteria) with the scope «post "
        "Omnibus» (one set of size criteria).",
        "<p>Ask whether the size thresholds went up or down.</p>",
    ),
)

# ===========================================================================
# GJEST: Folketrygdfondet
# ===========================================================================

statisk(
    "gst-k04", tema=G, type="begrep",
    hjelp=hjelp3(
        "The single goal that Folketrygdfondet states for its management.",
        "Folketrygdfondet said it has one goal and that ESG integration and active ownership are means to reach "
        "it. The approach to ESG is financial.",
        "<p>Ask what a manager with a financial approach to ESG would name as its goal.</p>",
    ),
    q="<p>Folketrygdfondet states that the objective of its management is the:</p>",
    alternativer=[
        R("Highest possible return over time"),
        F("Lowest possible portfolio emissions", "Climate is one topic in its expectations, but it is not the stated objective."),
        F("Largest possible real-world impact", "That is the aim of an impact investor. Folketrygdfondet describes its approach as financial."),
        F("Same return as the benchmark index", "The fund is an active manager and reports excess return against its benchmark."),
    ],
    kort="<p><b>Highest possible return over time.</b> ESG integration and active ownership serve that one goal.</p>",
    full="<p>The slide says «We have one goal: highest possible return over time». The fund reaches it through "
         "active management and by being a responsible owner and creditor. In Starks' terms this is a value "
         "motivation, not a values motivation.</p><p><b>Remember:</b> Folketrygdfondet = one financial goal, with "
         "responsible ownership as the means.</p>",
)

statisk(
    "gst-k05", tema=G, type="begrep",
    hjelp=hjelp3(
        "The six tools Folketrygdfondet uses in its exercise of ownership.",
        "The slide lists six tools that are integrated into the management. They are tools of an owner who "
        "stays invested and talks to the companies.",
        "<p>Rule out tools that belong to hedge funds, bidders or courts.</p>",
    ),
    q="<p>Which of these is one of Folketrygdfondet's six active ownership tools?</p>",
    alternativer=[
        R("Nomination committees"),
        F("Hostile takeover bids", "A takeover bid is a tool of the market for corporate control, not of a minority owner."),
        F("Short selling", "Short selling is a trading position, not an ownership tool on the slide."),
        F("Class action lawsuits", "Litigation is not among the six tools on the slide."),
    ],
    kort="<p><b>Nomination committees.</b> The six tools are expectations, company dialogue, voting, nomination "
         "committees, ethical exclusions and contribution to well-functioning markets.</p>",
    full="<p>Folketrygdfondet is the largest institutional investor on the Oslo Stock Exchange and sits on 16 "
         "nomination committees. Through them it influences the composition and expertise of boards. The other "
         "five tools are expectations, company dialogue, voting, ethical exclusions and contribution to "
         "well-functioning markets.</p><p><b>Remember:</b> six tools, all for an owner who engages.</p>",
)

statisk(
    "gst-k06", tema=G, type="fakta",
    hjelp=hjelp3(
        "A quote that Folketrygdfondet showed under the heading «The end of ESG?».",
        "The author argues that ESG factors are long-term value drivers like any others, so they belong in "
        "ordinary investment analysis.",
        "<p>The source is an article titled «The end of ESG».</p>",
    ),
    q="<p>Who wrote that considering long-term factors when valuing a company «isn't ESG investing; it's "
      "investing»?</p>",
    alternativer=[
        R("Alex Edmans"),
        F("George Serafeim", "Folketrygdfondet quoted Serafeim on firms that invest in material ESG issues, a different quote."),
        F("Milton Friedman", "Friedman wrote about the social responsibility of business in 1970, not about ESG investing."),
        F("Laura Starks", "Starks wrote about value versus values motivations."),
    ],
    kort="<p><b>Alex Edmans</b>, in «The end of ESG» (2023).</p>",
    full="<p>Edmans' point is that ESG is neither special nor to be ignored: it is one set of long-term factors "
         "that affect company value. Folketrygdfondet used the quote to sum up its financial approach to ESG. The "
         "Serafeim quote in the same lecture is about materiality.</p><p><b>Remember:</b> «it's investing» = "
         "Edmans (2023).</p>",
)

janei(
    "gst-j02", tema=G,
    q="<p>Did the Serafeim study quoted by Folketrygdfondet find that firms investing in material ESG issues "
      "outperform their peers?</p>",
    ja=True,
    felle="<p>The quote says the results are «very consistent» and names stock performance, sales growth and "
          "margin growth.</p>",
    kort="<p><b>Yes.</b> Firms that invest in material ESG issues outperform their peers, according to the "
         "quote.</p>",
    full="<p>Folketrygdfondet's slide is titled «Materiality: prerequisite for financial value creation». The "
         "quote says that firms making investments on material ESG issues outperform their peers in risk-adjusted "
         "stock price performance, sales growth and profitability margin growth. The key word is material.</p>"
         "<p><b>Remember:</b> material ESG issues are the ones tied to value.</p>",
    hjelp=hjelp3(
        "The materiality study that Folketrygdfondet quoted.",
        "The slide links materiality to financial value creation and quotes Serafeim and co-authors on firms that "
        "invest in material ESG issues.",
        "<p>Ask what the slide title says materiality is a prerequisite for.</p>",
    ),
)

# ===========================================================================
# GJEST: Fondsfinans
# ===========================================================================

statisk(
    "gst-k07", tema=G, type="begrep",
    hjelp=hjelp3(
        "The fund categories in SFDR, as Fondsfinans presented them.",
        "All three categories integrate sustainability risk. They differ in whether the fund also promotes "
        "environmental or social characteristics or has sustainable investments as its objective.",
        "<p>The higher the article number, the stronger the sustainability claim.</p>",
    ),
    q="<p>Under SFDR, a fund that has sustainable investments as its objective is an:</p>",
    alternativer=[
        R("Article 9 fund"),
        F("Article 8 fund", "An Article 8 fund promotes environmental and social characteristics. That is a weaker claim."),
        F("Article 6 fund", "An Article 6 fund integrates sustainability risk without promoting such characteristics."),
        F("Article 7 fund", "This is not one of the three fund categories on the slide."),
    ],
    kort="<p><b>Article 9.</b> Article 6 integrates sustainability risk, Article 8 also promotes characteristics "
         "and Article 9 has sustainable investments as its objective.</p>",
    full="<p>Fondsfinans sorted its own funds by SFDR. Article 6 funds integrate sustainability risk only. Article "
         "8 funds also promote environmental and social characteristics. Article 9 funds have sustainable "
         "investments as their objective. Every holding must contribute, do no significant harm and follow "
         "good governance.</p><p><b>Remember:</b> 6 = risk only, 8 = promotes, 9 = objective.</p>",
)

statisk(
    "gst-k08", tema=G, type="begrep",
    hjelp=hjelp3(
        "Financial materiality against double materiality, as Fondsfinans presented them.",
        "Financial materiality asks how ESG factors affect the company. Double materiality looks in two "
        "directions.",
        "<p>Ask what the second direction is.</p>",
    ),
    q="<p>Double materiality differs from financial materiality in that it also covers:</p>",
    alternativer=[
        R("The company's impact on environment and society"),
        F("ESG effects on the company's cost of capital", "Cost of capital is a financial effect on the company, so it is already inside financial materiality."),
        F("Ratings of the company by ESG data providers", "A rating is a score from a data provider, not a direction of materiality."),
        F("ESG risks that the market has already priced", "Whether a risk is priced is a separate question from which direction of materiality it belongs to."),
    ],
    kort="<p><b>The company's impact on environment and society.</b> Double materiality adds the outward "
         "direction to the financial one.</p>",
    full="<p>Fondsfinans listed several ways to think about materiality. Financial materiality: how ESG factors "
         "affect the company's position, outlook and valuation. Double materiality: that, plus how the company "
         "affects the external environment and society. Dynamic materiality adds that this changes over time.</p>"
         "<p><b>Remember:</b> double = inward and outward.</p>",
)

statisk(
    "gst-k09", tema=G, type="fakta",
    hjelp=hjelp3(
        "The study «Aggregate Confusion» by Berg, Koelbel and Rigobon, cited by Fondsfinans.",
        "Fondsfinans used the study when it listed the weaknesses of off-the-shelf ESG data from external "
        "providers.",
        "<p>Ask what is being aggregated and who is confused: the data providers do not agree.</p>",
    ),
    q="<p>«Aggregate Confusion» by Berg, Koelbel and Rigobon, cited by Fondsfinans, is a study of:</p>",
    alternativer=[
        R("The divergence of ESG ratings"),
        F("The pricing of carbon risk", "Carbon risk pricing is a topic in the lecture on asset prices, not the subject of this study."),
        F("Greenwashing in fund names", "Greenwashing was on another Fondsfinans slide and is not what this study measures."),
        F("The returns of divestment", "Fondsfinans used NBIM's report for divestment returns, not this study."),
    ],
    kort="<p><b>The divergence of ESG ratings.</b> The full title is «Aggregate Confusion: The Divergence of ESG "
         "Ratings».</p>",
    full="<p>Berg, Koelbel and Rigobon show that ESG ratings from different providers differ a lot. Fondsfinans "
         "listed this among the weaknesses of off-the-shelf ratings: low and inconsistent correlations between "
         "data providers, self-reported data and opaque methods. Starks (2023) cites the same study.</p>"
         "<p><b>Remember:</b> Aggregate Confusion = raters disagree.</p>",
)

janei(
    "gst-j03", tema=G,
    q="<p>According to Fondsfinans, does a high ESG score by itself make a company sustainable?</p>",
    ja=False,
    felle="<p>This treats «ESG» and «sustainability» as the same thing. Fondsfinans said they are not "
          "necessarily the same.</p>",
    kort="<p><b>No.</b> ESG is about how a company is run. Sustainability also depends on what its products or "
         "services contribute.</p>",
    full="<p>Fondsfinans said the two terms are often used interchangeably but are not necessarily the same. ESG "
         "relates to how a company is run and is usually scored relative to others in the same industry. Whether a "
         "company is sustainable also depends on whether its products or services contribute to sustainable "
         "outcomes. There is no such thing as an «ESG company».</p><p><b>Remember:</b> ESG = how it is run, "
         "sustainability = also what it makes.</p>",
    hjelp=hjelp3(
        "The difference between «ESG» and «sustainability» in the Fondsfinans guest lecture.",
        "One term is about how a company is run. The other also asks what its products or services contribute "
        "to society or the environment.",
        "<p>Ask whether a well-run company can still sell a product with harmful outcomes.</p>",
    ),
)

# ===========================================================================
# GJEST: DNB
# ===========================================================================

statisk(
    "gst-k10", tema=G, type="begrep",
    hjelp=hjelp3(
        "The loan labels on DNB's slide: green loans, transition loans and sustainability-linked loans.",
        "DNB split the labels in two groups: financing earmarked for specific investments and financing for "
        "general operations.",
        "<p>Ask which group each loan type belongs to.</p>",
    ),
    q="<p>A sustainability-linked loan differs from a green loan in that its proceeds:</p>",
    alternativer=[
        R("Can fund general corporate purposes"),
        F("Are earmarked for environmental investments", "This describes the green loan itself."),
        F("Are earmarked for emission-cutting investments", "This describes a transition loan on DNB's slide."),
        F("Are earmarked for social investments", "Earmarking for social benefits is the mark of a social bond."),
    ],
    kort="<p><b>Can fund general corporate purposes.</b> A sustainability-linked loan has no use-of-proceeds "
         "requirement. Its margin is tied to sustainability targets.</p>",
    full="<p>DNB's slide puts green loans and transition loans under «financing earmarked for specific "
         "investments». Sustainability-linked loans stand under «financing for general operations»: no specific "
         "requirements on the use of proceeds and a margin that rises or falls with performance against "
         "pre-agreed sustainability targets.</p><p><b>Remember:</b> green = earmarked proceeds, linked = "
         "target-based margin.</p>",
)

statisk(
    "gst-k11", tema=G, type="begrep",
    hjelp=hjelp3(
        "The definition of avoided emissions on DNB's slide (from WBCSD).",
        "Avoided emissions are an estimated difference in full life-cycle greenhouse gas emissions between two "
        "scenarios. One is the scenario where the solution is used.",
        "<p>Ask what the world would most likely look like without the solution.</p>",
    ),
    q="<p>Avoided emissions compare a scenario where a solution is used with a:</p>",
    alternativer=[
        R("Reference scenario without the solution"),
        F("Net zero pathway for the solution's sector", "A net zero pathway is a target, not the comparison used in the definition."),
        F("Stress scenario in which the solution fails", "Stress-testing asks how a firm fares when everything goes wrong. It is not part of this definition."),
        F("Base year of the firm's own emissions", "Comparing with a base year measures cuts in the firm's own emissions. Avoided emissions compare with a world without the solution."),
    ],
    kort="<p><b>A reference scenario without the solution.</b> Avoided emissions are the difference in life-cycle "
         "emissions between the two.</p>",
    full="<p>DNB showed the WBCSD definition: the estimated difference in full life-cycle greenhouse gas emissions "
         "between a scenario where a solution is used and a reference scenario where it is not. The reference "
         "scenario is the most likely alternative without the solution. The number is an estimate against a "
         "counterfactual, not a measured cut in the firm's own emissions.</p><p><b>Remember:</b> avoided = "
         "reference minus solution.</p>",
)

statisk(
    "gst-k12", tema=G, type="begrep",
    hjelp=hjelp3(
        "The four subjects in DNB's ESG risk assessment of its customers.",
        "DNB assesses the customer's inherent ESG risks and how well it mitigates them. Four subjects are of key "
        "importance. All are about the customer's handling of ESG.",
        "<p>Rule out ordinary credit and market measures.</p>",
    ),
    q="<p>Which of these is one of the four key subjects in DNB's ESG risk assessment of customers?</p>",
    alternativer=[
        R("Compliance"),
        F("Dividend policy", "Dividend policy is a financial policy, not one of the four ESG subjects."),
        F("Market share", "Market share is a commercial measure, not one of the four ESG subjects."),
        F("Share price volatility", "Volatility is a market risk measure, not one of the four ESG subjects."),
    ],
    kort="<p><b>Compliance.</b> The four subjects are goal achievement, action plans, responsible business conduct "
         "and compliance.</p>",
    full="<p>As part of its risk management, DNB assesses each customer on four subjects. Goal achievement: does "
         "the client deliver on its ESG targets? Action plans: do they exist and can the client deliver? "
         "Responsible business conduct: what level of controversy is there? Compliance: does the client follow "
         "the law and prepare for coming regulation?</p><p><b>Remember:</b> goals, plans, conduct, compliance.</p>",
)

janei(
    "gst-j04", tema=G,
    q="<p>In the WEF Global Risks Report 2026 shown by DNB, are extreme weather events ranked first over ten "
      "years?</p>",
    ja=True,
    felle="<p>Check which horizon the question asks about. The two-year and ten-year lists have different top "
          "risks.</p>",
    kort="<p><b>Yes.</b> Extreme weather events top the ten-year list. Geoeconomic confrontation tops the two-year "
         "list.</p>",
    full="<p>DNB showed the WEF ranking of global risks by severity. Over two years the top risk is geoeconomic "
         "confrontation and extreme weather is number 4. Over ten years extreme weather events are number 1, "
         "followed by biodiversity loss and ecosystem collapse and critical change to Earth systems.</p>"
         "<p><b>Remember:</b> the long horizon is led by environmental risks.</p>",
    hjelp=hjelp3(
        "The World Economic Forum's ranking of global risks over two and ten years.",
        "The report ranks risks by severity over a short horizon and a long horizon. The two lists differ.",
        "<p>Ask which kind of risk grows in importance as the horizon gets longer.</p>",
    ),
)

# ===========================================================================
# GJEST: Heidelberg Materials
# ===========================================================================

statisk(
    "gst-k13", tema=G, type="begrep",
    hjelp=hjelp3(
        "Why cement production is CO<sub>2</sub> intense, from the Heidelberg Materials lecture.",
        "The slide splits the emissions from cement production into three sources. One of them is a chemical "
        "reaction in the raw material: CaCO<sub>3</sub> becomes CaO and CO<sub>2</sub>.",
        "<p>Ask which source would remain even with emission-free energy.</p>",
    ),
    q="<p>In cement production, the largest share of the CO<sub>2</sub> emissions comes from:</p>",
    alternativer=[
        R("Calcination"),
        F("Fuel", "Fuel is the second-largest source on the slide, about a third."),
        F("Transport", "Transport is not shown as a main source on the slide."),
        F("Electricity use", "Electricity is not shown as a main source on the slide."),
    ],
    kort="<p><b>Calcination</b>, 64%. Fuel is 34% and other sources 2%.</p>",
    full="<p>When limestone is heated, CaCO<sub>3</sub> splits into CaO and CO<sub>2</sub>. This process, "
         "calcination, gives 64% of the emissions from cement production. Fuel gives 34%. Because most of the "
         "CO<sub>2</sub> comes from the raw material itself, switching fuel is not enough. That is the case for "
         "carbon capture.</p><p><b>Remember:</b> calcination about two thirds, fuel about one third.</p>",
)

statisk(
    "gst-k14", tema=G, type="fakta",
    hjelp=hjelp3(
        "Brevik CCS, the carbon capture facility Heidelberg Materials presented.",
        "Brevik CCS is part of the Longship project. The lecture title called it the world's first "
        "CO<sub>2</sub>-capture facility in one particular industry.",
        "<p>Ask what Heidelberg Materials produces.</p>",
    ),
    q="<p>Brevik CCS is the world's first industrial-scale carbon capture facility at a:</p>",
    alternativer=[
        R("Cement plant"),
        F("Steel mill", "Steel is another hard-to-abate industry, but Heidelberg Materials does not make steel."),
        F("Gas power plant", "Brevik is an industrial plant for building materials, not a power plant."),
        F("Fertiliser plant", "Yara's plant is a commercial customer of Northern Lights. It is not Brevik."),
    ],
    kort="<p><b>A cement plant.</b> Brevik CCS captures 400,000 tonnes of CO<sub>2</sub> per year at Heidelberg "
         "Materials' cement plant.</p>",
    full="<p>Heidelberg Materials is one of the world's largest building materials companies. Its Brevik plant "
         "has the world's first and only industrial-scale carbon capture facility in a cement plant. It captures "
         "50% of the plant's emissions, limited by available waste heat. The CO<sub>2</sub> goes through the "
         "Longship chain to storage in the North Sea.</p><p><b>Remember:</b> Brevik = cement, 400,000 tonnes a "
         "year, half of the plant's CO<sub>2</sub>.</p>",
)

janei(
    "gst-j05", tema=G,
    q="<p>Does cement make up most of the weight of concrete, according to Heidelberg Materials?</p>",
    ja=False,
    felle="<p>This mixes up the share of weight with the share of CO<sub>2</sub> emissions. The two pie charts on "
          "the slide look very different.</p>",
    kort="<p><b>No.</b> Cement is about 14% of the weight of concrete but about 91% of its CO<sub>2</sub> "
         "emissions.</p>",
    full="<p>The slide shows two pie charts for concrete. By weight, sand and gravel are 78% and cement or binder "
         "14%. By CO<sub>2</sub> emissions, cement or binder is 91% and sand and gravel 7%. A small ingredient by "
         "weight therefore causes almost the whole footprint.</p><p><b>Remember:</b> cement = small in weight, "
         "large in CO<sub>2</sub>.</p>",
    hjelp=hjelp3(
        "What concrete is made of and what causes its CO<sub>2</sub> footprint.",
        "Heidelberg Materials showed the ingredients of concrete twice: once by weight and once by CO<sub>2</sub> "
        "emissions.",
        "<p>Ask which chart the question is about.</p>",
    ),
)

janei(
    "gst-j06", tema=G,
    q="<p>Is Brevik CCS part of the Longship project, which stores captured CO<sub>2</sub> in the North Sea?</p>",
    ja=True,
    felle="<p>The Longship slide names Brevik cement plant as a capture site in the chain.</p>",
    kort="<p><b>Yes.</b> Longship covers capture at industrial sources including Brevik, transport to Øygarden and "
         "a pipeline to storage in the North Sea.</p>",
    full="<p>The Longship slide shows three steps: carbon capture from industrial sources including the Brevik "
         "cement plant, transport to Øygarden and a pipeline to storage in the North Sea. The project is supported "
         "by state funding for installation and 10 years of operation.</p><p><b>Remember:</b> Longship = capture, "
         "transport, storage, with state support.</p>",
    hjelp=hjelp3(
        "The Longship project and Brevik's place in it.",
        "Longship is a chain with three steps, from capture to transport to storage.",
        "<p>Ask where in the chain a cement plant fits.</p>",
    ),
)

# ===========================================================================
# GJEST: tillegg 9. desember 2026 (hull fra kontrollen)
# ===========================================================================

statisk(
    "gst-k15", tema=G, type="begrep",
    hjelp=hjelp3(
        "The investor survey PwC cited on trust in corporate sustainability reporting.",
        "PwC's slide said investors do not trust corporate sustainability reporting and gave the share of investors "
        "who think reports contain unsupported sustainability claims.",
        "<p>Ask which term means claiming more than you can support.</p>",
    ),
    q="<p>PwC cited a survey in which 94% of investors said corporate reporting contains unsupported sustainability "
      "claims. This is:</p>",
    alternativer=[
        R("Greenwashing"),
        F("Greenhushing", "Greenhushing is saying less about green efforts to avoid scrutiny, the opposite of overclaiming."),
        F("Limited assurance", "Limited assurance is a level of attestation of a sustainability report. It is not a claim in the report."),
        F("Rating divergence", "Rating divergence is about ESG raters disagreeing with each other (Berg, Koelbel and Rigobon), not about what companies claim."),
    ],
    kort="<p><b>Greenwashing.</b> PwC's slide: 94% of investors think corporate reporting contains unsupported "
         "sustainability claims, «i.e., greenwashing».</p>",
    full="<p>PwC's slide «Investors do not trust corporate sustainability reporting» cited PwC's Global Investor "
         "Survey 2023: 94% of investors think corporate reporting contains unsupported sustainability claims, that "
         "is greenwashing. PwC followed with Bruno Le Maire's line that «greenwashing is over» with the new EU "
         "legislation. Greenhushing, also on the slide, is the opposite: saying less than you do.</p>"
         "<p><b>Remember:</b> PwC: 94% of investors suspect greenwashing.</p>",
)

statisk(
    "gst-k16", tema=G, type="begrep",
    hjelp=hjelp3(
        "The green premium in Fondsfinans' case on Prysmian and Vestas.",
        "The case treated copper and steel as a margin and supply issue. Low-carbon products can earn a premium, "
        "if someone pays for it. The slide asked who should pay.",
        "<p>Ask what the customer, regulator or shareholder would be paying extra for.</p>",
    ),
    q="<p>In Fondsfinans' Prysmian and Vestas case, «the green premium» is the extra cost of:</p>",
    alternativer=[
        R("Lower-carbon materials and products"),
        F("Emission allowances under the EU ETS", "Allowances are the price of emitting. The green premium is the higher cost of the low-carbon option."),
        F("Holding green rather than brown stocks", "Lower expected returns on green stocks are a pricing effect for investors (lecture 9), not the cost of low-carbon materials."),
        F("Obtaining a better ESG rating", "A rating is a score from a data provider. The case is about who pays for cleaner copper and steel."),
    ],
    kort="<p><b>Lower-carbon materials and products.</b> Fondsfinans asked who should pay that extra cost: "
         "customer, regulator or shareholder.</p>",
    full="<p>Fondsfinans' case «Prysmian & Vestas: built on copper and steel» treated material intensity as a "
         "margin, supply and product issue. Low-carbon products «can earn a premium, if someone pays for it». On "
         "Prysmian's EGL2 link, built with 100% recycled copper, Ofgem's innovation fund paid. Vestas offers "
         "low-emission steel towers as a customer option. The discussion question: «Who should pay the green "
         "premium: customer, regulator or shareholder?» Lecture 13 (Gates) uses the same term: a rising carbon "
         "price encourages innovation that reduces Green Premiums.</p>"
         "<p><b>Remember:</b> green premium = extra cost of the low-carbon option; someone must pay it.</p>",
)

statisk(
    "gst-k17", tema=G, type="fakta",
    hjelp=hjelp3(
        "The myth Heidelberg Materials named on its slide «Main challenges».",
        "Heidelberg's other slides state facts about concrete and cement: how much is produced, what causes the "
        "emissions and where in concrete they sit. One belief it called a myth among all stakeholders.",
        "<p>Rule out the statements that appear as facts on Heidelberg's own slides.</p>",
    ),
    q="<p>Under «Main challenges», Heidelberg Materials called which belief held by all stakeholders a myth?</p>",
    alternativer=[
        R("Low-carbon concrete is more expensive"),
        F("Concrete is the world's most produced material", "This is a fact on Heidelberg's own slide: concrete is by far the most produced material."),
        F("Calcination causes most of cement's CO<sub>2</sub>", "This is a fact on the slide: calcination gives 64% of the emissions from cement production."),
        F("Cement causes most of concrete's CO<sub>2</sub>", "This is a fact on the slide: cement is 14% of concrete's weight but 91% of its CO<sub>2</sub>."),
    ],
    kort="<p><b>Low-carbon concrete is more expensive.</b> Heidelberg called this a myth and asked that solutions "
         "be compared by euros per kilo of CO<sub>2</sub>.</p>",
    full="<p>On the slide «Main challenges» Heidelberg Materials wrote: «All stakeholders: Myth: Low-Carbon "
         "concrete is more expensive». Its chain of reasoning ran from political obligations (Paris Agreement and "
         "EU) to reaching the targets in time for the least budget. The political actions it asked for: count "
         "indirect emissions, compare cost efficiency in euros per CO<sub>2</sub> kilo, technology and competition "
         "neutrality and a clear market signal. The SINTEF slide made the same point: CO<sub>2</sub>-reduced "
         "concrete is one of the most cost-effective ways for society to cut emissions.</p>"
         "<p><b>Remember:</b> Heidelberg's myth: low-carbon concrete costs more.</p>",
)

janei(
    "gst-j07", tema=G,
    q="<p>Did Heidelberg Materials put the cement industry's share of global CO<sub>2</sub>e emissions at about "
      "25%?</p>",
    ja=False,
    felle="<p>This mixes up two slides. About 25% is concrete's share of the construction industry's "
          "CO<sub>2</sub> footprint. The cement industry is about 8% of global emissions.</p>",
    kort="<p><b>No.</b> The cement industry is about 8% of global emissions: 4.24 of 53 Gt CO<sub>2</sub>e in "
         "2023.</p>",
    full="<p>Heidelberg's slide «Our global footprint» showed 53 Gt CO<sub>2</sub>e in 2023, about 10 Gt from the "
         "construction sector and 8% (4.24 Gt) from the cement industry. Heidelberg Materials' own share is 1.4% "
         "of global emissions from cement. The figure of about 25% comes from another slide (SINTEF): concrete's "
         "share of the construction industry's CO<sub>2</sub> footprint.</p>"
         "<p><b>Remember:</b> cement about 8% of global emissions; concrete about 25% of construction's.</p>",
    hjelp=hjelp3(
        "The size of the cement industry's emissions, from the Heidelberg Materials lecture.",
        "Heidelberg showed global emissions split into the construction sector and the cement industry. Another "
        "slide showed concrete's share within construction.",
        "<p>Ask which slide the 25% belongs to.</p>",
    ),
)

# ===========================================================================
# ARTIKLER: Starks (2023)
# ===========================================================================

statisk(
    "art-k01", tema=A, type="begrep",
    hjelp=hjelp3(
        "The two motivations in Starks: value and values.",
        "Starks argues that confusion about ESG comes from two different motivations. One treats ESG as "
        "important to financial value. The other treats it as a matter of what the investor believes in.",
        "<p>Ask which of the two is not about money.</p>",
    ),
    q="<p>In Starks (2023), a «values» motivation for ESG investing is driven by:</p>",
    alternativer=[
        R("Nonpecuniary preferences"),
        F("Expected risk and return", "This is the value motivation: ESG as information that matters for financial value."),
        F("Stranded asset risk", "Fear that assets become stranded is a financial concern, so it is a value motive."),
        F("Portfolio diversification", "Diversification is a financial concern, so it is a value motive."),
    ],
    kort="<p><b>Nonpecuniary preferences.</b> Values investors do not want to supply capital to or profit from "
         "firms they find objectionable.</p>",
    full="<p>Starks separates value from values. Value: the ESG qualities of an investment matter for its "
         "financial value, risk and return. Values: decisions are driven by preferences, in particular "
         "nonpecuniary preferences, such as not wanting to support objectionable products or conduct. The same "
         "action, like divestment, can come from either.</p><p><b>Remember:</b> value = money, values = "
         "preferences.</p>",
)

statisk(
    "art-k02", tema=A, type="fakta",
    hjelp=hjelp3(
        "The studies Starks cites on whether divestment can change firms.",
        "One study argues that divestment's effect on the cost of capital is too low to matter. It estimates "
        "how large a share of investable wealth values investors would need.",
        "<p>Match each author group to its argument: cost of capital, tilting or political banners.</p>",
    ),
    q="<p>Who estimated that values investors need over 80% of investable wealth to move a firm's cost of capital "
      "by 1%?</p>",
    alternativer=[
        R("Berk and van Binsbergen"),
        F("Edmans, Levit and Schneemeier", "Their model is about exclusion against portfolio tilting and managers' incentives."),
        F("Hart and Zingales", "Their paper is about shareholder welfare and voting, not this estimate."),
        F("Berg, Koelbel and Rigobon", "Their study is about the divergence of ESG ratings."),
    ],
    kort="<p><b>Berk and van Binsbergen (2022).</b> They argue that divestment's effect on the cost of capital is "
         "too low to make a difference.</p>",
    full="<p>Starks reports their estimate: to change a firm's cost of capital by more than 1%, the values "
         "investors would have to make up more than 80% of all investable wealth. So divestment does little "
         "through the cost of capital. Starks adds that a values investor who wants noncomplicity may not be moved "
         "by this.</p><p><b>Remember:</b> Berk and van Binsbergen = 80% for 1%.</p>",
)

statisk(
    "art-k03", tema=A, type="fakta",
    hjelp=hjelp3(
        "Edmans, Levit and Schneemeier on exclusion, as cited by Starks.",
        "Their model says that a firm which is excluded regardless has no incentive to take corrective action.",
        "<p>Ask which approach keeps the investor at the table and the manager's incentive alive.</p>",
    ),
    q="<p>According to Edmans, Levit and Schneemeier (2022), a better approach than excluding firms is:</p>",
    alternativer=[
        R("Portfolio tilting"),
        F("Negative screening", "Negative screening is exclusion under another name."),
        F("Full divestment", "Divestment removes the firm from the portfolio, which is the approach they criticise."),
        F("Short selling", "Short selling is not the approach their model points to."),
    ],
    kort="<p><b>Portfolio tilting.</b> Tilting lets investors engage management, while an excluded firm has no "
         "incentive to improve.</p>",
    full="<p>Exclusion can minimise negative externalities in a portfolio. But if a firm is excluded regardless "
         "of what it does, management has no incentive to make corrective changes. Edmans, Levit and Schneemeier "
         "show this theoretically. Tilting, holding more of the better firms and less of the worse, keeps the "
         "incentive.</p><p><b>Remember:</b> tilt, do not exclude.</p>",
)

statisk(
    "art-k04", tema=A, type="fakta",
    hjelp=hjelp3(
        "Statman on how divestment may work, as cited by Starks.",
        "Starks notes that divestment movements may be designed to exert social pressure for change, not to move "
        "prices.",
        "<p>Ask what a campaign can lead to outside the financial market.</p>",
    ),
    q="<p>According to Statman (2000), divestments are most likely to effect change by:</p>",
    alternativer=[
        R("Serving as banners for later political action"),
        F("Raising the firm's cost of capital", "This is the price channel, which Berk and van Binsbergen find too weak."),
        F("Cutting managers' short-run pay", "Starks notes that pay is designed for the long run, so divestment hardly affects it."),
        F("Improving the investor's diversification", "Diversification is a motive for the investor, not a way to change the firm."),
    ],
    kort="<p><b>Serving as banners for later political action.</b> The effect comes through politics, not "
         "through the sale itself.</p>",
    full="<p>Starks cites Statman: investment actions such as divestments are more likely to effect change by "
         "serving as banners for subsequent political actions than through the action itself. This answers the "
         "critique that divestment barely moves the cost of capital. The goal of the movement matters.</p>"
         "<p><b>Remember:</b> Statman = divestment as a banner.</p>",
)

statisk(
    "art-k05", tema=A, type="fakta",
    hjelp=hjelp3(
        "Agreement between ESG rating providers on E, S and G, as reported in Starks.",
        "Starks cites Berg, Koelbel and Rigobon (2022) on the average correlation across ratings services for "
        "each pillar. One pillar stands out as much lower.",
        "<p>Ask for which pillar there is still disagreement on what «good» means.</p>",
    ),
    q="<p>According to Starks (2023), the correlation across ESG rating providers is lowest for which pillar?</p>",
    alternativer=[
        R("Governance"),
        F("Environmental", "The correlation for environmental ratings is higher than for one of the other pillars."),
        F("Social", "The correlation for social ratings is higher than for one of the other pillars."),
        F("It is equal for all three", "Starks reports that one pillar is much lower than the other two."),
    ],
    kort="<p><b>Governance.</b> The average correlation is around 30%, much lower than for environmental or social "
         "ratings.</p>",
    full="<p>Starks writes that there is still disagreement on what constitutes good corporate governance. In "
         "Berg, Koelbel and Rigobon (2022) the average correlation across ratings services for governance is "
         "around 30%, much lower than for E or S. Either governance is hard to measure or people disagree on "
         "what good governance is. Many expect G to be the easy pillar.</p><p><b>Remember:</b> raters agree least "
         "on G.</p>",
)

statisk(
    "art-k06", tema=A, type="begrep",
    hjelp=hjelp3(
        "The spectrum of investment approaches in Starks, figure 1.",
        "The spectrum runs from impact investing through SRI and ESG investing to traditional investing. Each "
        "has its own main intent.",
        "<p>Ask which group wants to cause an outcome, not only avoid or price something.</p>",
    ),
    q="<p>In Starks (2023), investors with an intentional focus on environmental and social outcomes are:</p>",
    alternativer=[
        R("Impact investors"),
        F("SRI investors", "Their main intent is to avoid supporting companies that do not reflect their values."),
        F("Traditional investors", "Their interest is in risk and return alone."),
        F("Index investors", "Indexing is a way to build a portfolio, not a place on Starks' spectrum."),
    ],
    kort="<p><b>Impact investors.</b> They focus intentionally on the environmental and social outcomes of an "
         "investment.</p>",
    full="<p>Starks' spectrum: impact investors focus intentionally on outcomes. SRI investors mainly want to "
         "avoid companies that do not reflect their values, so negative screening is their primary tool. ESG "
         "investing can have both pecuniary and nonpecuniary motivations. Traditional investing looks at risk and "
         "return alone.</p><p><b>Remember:</b> impact = intended outcomes, SRI = avoid.</p>",
)

janei(
    "art-j01", tema=A,
    q="<p>In Starks (2023), is a sovereign wealth fund that divests to diversify from its source of funds acting "
      "on values?</p>",
    ja=False,
    felle="<p>This classifies divestment by the act and not by the reason. Starks sorts by motivation.</p>",
    kort="<p><b>No.</b> Diversification is a financial concern, so this is a value motivation.</p>",
    full="<p>Starks stresses that the same divestment can come from value or values. A value investor may fear "
         "stranded assets. A sovereign wealth fund may worry about its portfolio's diversification from its "
         "source of funds. A values investor divests because it will not provide capital to or profit from such "
         "companies, or to force change.</p><p><b>Remember:</b> ask why they sell, not what they sell.</p>",
    hjelp=hjelp3(
        "Divestment motives in Starks.",
        "Value: the ESG qualities matter for financial value. Values: the decision follows from nonpecuniary "
        "preferences.",
        "<p>Ask whether the stated reason is about risk and return or about beliefs.</p>",
    ),
)

janei(
    "art-j02", tema=A,
    q="<p>Does Starks (2023) argue that misunderstandings about ESG arise from differences between value and "
      "values motivations?</p>",
    ja=True,
    felle="<p>This is the main thesis of the address, stated in the title «Value versus Values».</p>",
    kort="<p><b>Yes.</b> Starks argues that much of the confusion comes from whether the motivation is value or "
         "values.</p>",
    full="<p>Starks notes that there is no clear consensus on the meaning of sustainable finance, ESG, SRI or "
         "CSR. She argues that the misunderstandings arise from differences in investors' and managers' "
         "motivations: seeing ESG qualities as important to financial value, or as consistent with one's "
         "values.</p><p><b>Remember:</b> Starks = value versus values.</p>",
    hjelp=hjelp3(
        "The main argument of Starks' presidential address.",
        "The address is about why investors, managers and politicians mean different things by ESG.",
        "<p>Read the title of the address again.</p>",
    ),
)

# ===========================================================================
# ARTIKLER: Hart og Zingales (2017)
# ===========================================================================

statisk(
    "art-k07", tema=A, type="fakta",
    hjelp=hjelp3(
        "The objective Hart and Zingales propose for a company.",
        "They follow Friedman in letting the company serve its owners. But they argue that owners are ordinary "
        "people who care about more than money.",
        "<p>The answer is in the title of their paper.</p>",
    ),
    q="<p>According to Hart and Zingales (2017), companies should maximize:</p>",
    alternativer=[
        R("Shareholder welfare"),
        F("Market value", "This is the objective they argue against in the title of the paper."),
        F("Stakeholder welfare", "They keep the shareholders as the group the company serves."),
        F("Short-run profits", "Profit is the money side only. They argue that owners care about more than money."),
    ],
    kort="<p><b>Shareholder welfare.</b> The title is «Companies Should Maximize Shareholder Welfare Not Market "
         "Value».</p>",
    full="<p>Hart and Zingales agree with Friedman that shareholder welfare is an appropriate objective. But "
         "they say it is too narrow to identify shareholder welfare with market value. Shareholders are prosocial: "
         "they care about money and about ethical and social concerns. This is not stakeholder theory, since the "
         "owners are still the ones who count.</p><p><b>Remember:</b> welfare of shareholders, not market "
         "value.</p>",
)

statisk(
    "art-k08", tema=A, type="begrep",
    hjelp=hjelp3(
        "The term «amoral drift» in Hart and Zingales.",
        "A board wants to choose clean. A bidder who cares only about money offers a price above the clean value "
        "and plans to switch to dirty. Each small shareholder tenders, since she is very unlikely to be pivotal.",
        "<p>Ask which mechanism lets a bidder buy the shares without a vote.</p>",
    ),
    q="<p>In Hart and Zingales (2017), «amoral drift» pushes a board from clean to dirty through:</p>",
    alternativer=[
        R("The market for corporate control"),
        F("Shareholder voting on policy", "Voting is their remedy. A vote makes shareholders feel responsible."),
        F("Government regulation", "The drift is a market mechanism, not a rule set by government."),
        F("Executive pay contracts", "Pay contracts are not the mechanism in their model."),
    ],
    kort="<p><b>The market for corporate control.</b> A bidder buys the clean firm in a tender offer and turns it "
         "dirty.</p>",
    full="<p>In a tender offer each small shareholder is extremely unlikely to be pivotal, so she barely feels "
         "responsible for the outcome and tenders. A bidder who cares only about money can therefore take over a "
         "clean company and make it dirty. Hart and Zingales call this push «amoral drift». A vote works "
         "differently, since voters act as if they are pivotal.</p><p><b>Remember:</b> amoral drift = takeovers "
         "push clean to dirty.</p>",
)

statisk(
    "art-k09", tema=A, type="fakta",
    hjelp=hjelp3(
        "How companies can learn and follow their investors' preferences, in Hart and Zingales.",
        "They propose that company and asset managers should pursue policies consistent with the preferences of "
        "their investors. The abstract names one way to achieve this.",
        "<p>Ask in which setting a small shareholder feels responsible for the outcome.</p>",
    ),
    q="<p>Hart and Zingales (2017) propose which way to make companies follow their investors' preferences?</p>",
    alternativer=[
        R("Shareholder voting on corporate policy"),
        F("An unfettered takeover market", "They show that an unfettered market for corporate control can imperil clean companies."),
        F("Maximizing the share price", "That is market value maximization, the objective they reject."),
        F("Larger corporate charity budgets", "Charity is the separable case where they say Friedman is right."),
    ],
    kort="<p><b>Shareholder voting on corporate policy.</b> The abstract says voting is one way to achieve "
         "this.</p>",
    full="<p>If shareholders care about more than money, managers must find out what they want. Hart and "
         "Zingales propose voting by shareholders on corporate policy. A shareholder votes as if she is pivotal "
         "and then feels responsible for the outcome, so her vote reflects her prosocial preferences. In a tender "
         "offer it does not.</p><p><b>Remember:</b> voting reveals shareholder welfare.</p>",
)

statisk(
    "art-k10", tema=A, type="begrep",
    hjelp=hjelp3(
        "When Friedman's argument holds, according to Hart and Zingales.",
        "Friedman says: let companies make money and let individuals and governments deal with externalities. "
        "Hart and Zingales test this against two kinds of activities, with charity and Walmart's sale of "
        "high-capacity magazines as examples.",
        "<p>Ask whether shareholders could undo the damage themselves with the money.</p>",
    ),
    q="<p>Hart and Zingales (2017) say Friedman's argument is correct when the externality is:</p>",
    alternativer=[
        R("Separable from money-making"),
        F("Inseparable from production", "This is the case where they say Friedman's conclusions do not hold."),
        F("Larger than the firm's profit", "Size is not their criterion."),
        F("Caused by a hostile bidder", "The bidder belongs to the amoral drift argument, not to this test."),
    ],
    kort="<p><b>Separable from money-making</b>, as with corporate charitable giving.</p>",
    full="<p>With charity, a company can pay out the money and let each shareholder give as she likes. Then "
         "Friedman is right. But money-making and ethical activities are often inseparable. Their example is "
         "Walmart selling high-capacity magazines: giving shareholders the profit to spend on gun control may "
         "be less efficient than not selling. Then shareholder welfare is not the same as market value.</p>"
         "<p><b>Remember:</b> separable = Friedman holds, inseparable = he does not.</p>",
)

janei(
    "art-j03", tema=A,
    q="<p>Do Hart and Zingales (2017) argue that maximizing shareholder welfare is the same as maximizing market "
      "value?</p>",
    ja=False,
    felle="<p>This is the view they write against. Read the title of the paper.</p>",
    kort="<p><b>No.</b> They argue the two differ when shareholders are prosocial and externalities are not "
         "separable from production.</p>",
    full="<p>The abstract says that maximization of shareholder welfare is not the same as maximization of market "
         "value. Shareholders care about money and about social concerns. When the damage cannot be separated "
         "from production, the policy that gives the highest share price need not be the one the owners "
         "want.</p><p><b>Remember:</b> welfare is wider than market value.</p>",
    hjelp=hjelp3(
        "Shareholder welfare against market value in Hart and Zingales.",
        "They assume shareholders are prosocial and that externalities are not perfectly separable from "
        "production decisions.",
        "<p>Ask whether owners who care about more than money want the highest share price at any cost.</p>",
    ),
)

janei(
    "art-j04", tema=A,
    q="<p>In Hart and Zingales's (2017) model, does a shareholder voting on corporate policy act as if he is pivotal?</p>",
    ja=True,
    felle="<p>This mixes up voting with tendering. In a tender offer the shareholder is very unlikely to be "
          "pivotal, but the question is about a vote.</p>",
    kort="<p><b>Yes.</b> A vote matters only when it is pivotal, so he votes as if it is and feels responsible for "
         "the outcome.</p>",
    full="<p>Hart and Zingales take the view that a shareholder votes as if he is pivotal, since that is the only "
         "time his vote matters. If he is pivotal he feels responsible for the outcome, so he weighs the damage. "
         "In a tender offer he barely feels responsible and tenders. This contrast explains why voting protects "
         "clean choices and takeovers do not.</p><p><b>Remember:</b> vote = responsible, tender = not.</p>",
    hjelp=hjelp3(
        "How shareholders decide in a vote in Hart and Zingales.",
        "The model separates two settings: a vote on the firm's policy and a tender offer from a bidder. The "
        "shareholder's sense of responsibility differs between them.",
        "<p>Ask when a single vote changes anything.</p>",
    ),
)

# ===========================================================================
# ARTIKLER: tillegg 9. desember 2026 (hull fra kontrollen)
# ===========================================================================

statisk(
    "art-k11", tema=A, type="begrep",
    hjelp=hjelp3(
        "What the social returns of impact investing rest on, in Starks.",
        "Starks' footnote to the spectrum of approaches says impact investing usually expects both financial and "
        "social returns. The social returns rest on two concepts; one of them is intentionality.",
        "<p>Rule out tools and financial motives; look for the second «-ality».</p>",
    ),
    q="<p>In Starks (2023), the social returns of impact investing are based on intentionality and:</p>",
    alternativer=[
        R("Additionality"),
        F("Materiality", "Materiality is about which ESG issues matter. It is not one of the two bases Starks names for impact."),
        F("Negative screening", "Negative screening is the primary tool of SRI investors, who want to avoid firms."),
        F("Diversification", "Diversification is a financial concern, so it belongs to the value motive."),
    ],
    kort="<p><b>Additionality.</b> Starks: impact investing usually expects financial and social returns, «where "
         "the social returns are based on both intentionality and additionality».</p>",
    full="<p>In figure 1 impact investors sit at the values end of Starks' spectrum: they have an intentional focus "
         "on environmental and social outcomes. Footnote 5 adds that the social returns rest on intentionality "
         "and additionality. Starks does not define additionality further; in general use it means the outcome "
         "would not have happened without the investment (background, not from the article).</p>"
         "<p><b>Remember:</b> impact = intentionality + additionality.</p>",
)

statisk(
    "art-k12", tema=A, type="fakta",
    hjelp=hjelp3(
        "Where the term ESG comes from, according to Starks.",
        "Starks asks whether it makes sense to keep aggregating E, S and G. She notes that the terminology came "
        "from a report from a meeting requested by a UN figure.",
        "<p>Ask which of the four led the United Nations.</p>",
    ),
    q="<p>According to Starks (2023), the ESG terminology arose from a report from a meeting requested by:</p>",
    alternativer=[
        R("Kofi Annan"),
        F("Milton Friedman", "Friedman (1970) argued that business should increase its profits. He did not coin ESG."),
        F("Mark Carney", "Carney's 2015 speech made climate risk a finance issue on DNB's timeline, long after the ESG term."),
        F("Larry Fink", "BlackRock's chief executive appears in lectures 4 and 8. He did not start the term."),
    ],
    kort="<p><b>Kofi Annan.</b> Starks: «the ESG terminology arose because of a report from a meeting requested by "
         "Kofi Annan».</p>",
    full="<p>Starks notes that academics and the media focus on aggregate ESG, although the term arose from a "
         "report from a meeting requested by Kofi Annan, then UN Secretary-General (her footnote cites the 2004 "
         "«Who Cares Wins» report). She asks whether to keep the term and suggests treating E, S and G as separate "
         "risk factors or preference points.</p>"
         "<p><b>Remember:</b> ESG came from a UN report, not from finance theory.</p>",
)

statisk(
    "art-k13", tema=A, type="fakta",
    hjelp=hjelp3(
        "Hart and Zingales' reply to Friedman's argument that externalities should be left to government.",
        "Hart and Zingales give three reasons to doubt that government will deal with externalities: one about the "
        "political process, one about writing rules and one about US court rulings.",
        "<p>Rule out claims that contradict their own assumptions.</p>",
    ),
    q="<p>Hart and Zingales (2017) doubt that externalities can simply be left to government, partly because:</p>",
    alternativer=[
        R("Political processes are often inefficient"),
        F("Shareholders are not prosocial", "Their model assumes the opposite: shareholders care about money and social concerns."),
        F("Charity can offset the damage", "That is Friedman's separability argument, which they accept only for separable cases such as charity."),
        F("Regulation would lower market value", "Market value is not their yardstick. They argue that firms should maximize shareholder welfare."),
    ],
    kort="<p><b>Political processes are often inefficient.</b> They are «not that sanguine» about it, some goals are "
         "hard to write into regulation and US Supreme Court rulings make some political action very difficult.</p>",
    full="<p>Friedman's second argument is that externalities should be left to government. Hart and Zingales are "
         "not sanguine about the efficiency of the political process. Even an efficient process may find it hard "
         "to write a regulation that makes companies treat workers with dignity. In the US the Supreme Court has "
         "made political intervention difficult, for example with the right to own a gun and corporations' right "
         "to support political campaigns. If political change is hard, action at the corporate level is a "
         "reasonable substitute, such as Walmart shareholders' proxy proposal on products that endanger public "
         "safety.</p>"
         "<p><b>Remember:</b> when government falls short, shareholders can act through the company.</p>",
)

statisk(
    "art-k14", tema=A, type="begrep",
    hjelp=hjelp3(
        "Hart and Zingales' Walmart example: the sale of high-capacity magazines.",
        "They test Friedman's claim that firms should make money and leave externalities to individuals. It holds "
        "when shareholders can undo the damage themselves with the money.",
        "<p>Ask whether gun control paid for by dividends undoes the damage as well as not selling.</p>",
    ),
    q="<p>Hart and Zingales (2017) use Walmart's sale of high-capacity magazines as an example of:</p>",
    alternativer=[
        R("Damage inseparable from money-making"),
        F("Amoral drift in a takeover", "Amoral drift is about tender offers pushing clean firms to dirty. No takeover is involved here."),
        F("Separable corporate charity", "Charity is their example of the separable case, where Friedman is right."),
        F("Greenwashing by a retailer", "Greenwashing is about false sustainability claims. The case is about a product that causes harm."),
    ],
    kort="<p><b>Damage inseparable from money-making.</b> Paying out the profit for shareholders to spend on gun "
         "control may be less efficient than not selling the magazines.</p>",
    full="<p>Friedman says: let companies make money and let individuals and governments deal with externalities. "
         "Hart and Zingales accept this when activities are separable, as with charity. Walmart is their "
         "counterexample: if shareholders care about mass killings, transferring profit to them to spend on gun "
         "control might not be as efficient as banning the sales in the first place. Profit and damage come from "
         "the same sale. They also name this decision as the kind of issue to put to a shareholder vote.</p>"
         "<p><b>Remember:</b> Walmart = non-separable, so shareholder welfare is not market value.</p>",
)
