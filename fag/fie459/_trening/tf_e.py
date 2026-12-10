# -*- coding: utf-8 -*-
"""Eksamensuka FIE459, pakke E: sant/usant for gjesteforelesningene og artiklene.

   gst-tf01 … gst-tf15  PwC, DNB, Folketrygdfondet, Fondsfinans og Heidelberg
                        Materials (7 sanne, 8 usanne). Kilde: foilene.
   art-tf01 … art-tf10  Starks (2023) og Hart og Zingales (2017) (5 sanne,
                        5 usanne). Kilde: artikkelteksten i _tekst/.

   Spesifikasjon: docs/fie459-eksamensuke-spek.md § 3.
"""
from trening_lib import *  # noqa: F401,F403

G = "gjest"
A = "artikler"

# ===========================================================================
# Gjesteforelesningene
# ===========================================================================
sant(
    "gst-tf01", tema=G,
    q="<p>PwC's guest lecture presented a high-quality sustainability statement as the end goal of the company's "
      "sustainability work.</p>",
    sann=False,
    felle="<p>PwC's best-practice slide ended the other way round: a just transition is the common goal, not the "
          "sustainability statement in itself.</p>",
    kort="<p><b>Not so.</b> PwC closed its reflections on best practice with: a just transition is our common "
         "goal, not the sustainability statement in itself.</p>",
    full="<p><b>The slide.</b> PwC's «Reflections on best practice» listed four points: ensure consistency with the "
         "financial reporting, remember the big picture, use digital tools wisely and establish multidisciplinary "
         "teams. Under them stood the reminder that a just transition is the common goal and the statement is "
         "not.</p>"
         "<p><b>Why it matters.</b> PwC also showed four uses of sustainability information: compliance, "
         "transparency, operative and strategic decisions. A report written only for compliance stays at the "
         "bottom of the maturity path.</p>"
         "<p><b>Remember:</b> the report is a tool; the transition is the goal.</p>",
    hjelp=hjelp3("This is about how PwC framed the purpose of sustainability reporting.",
                 "PwC ended its best-practice slide with a reminder of what the common goal is and what it is not.",
                 "<p>Ask whether PwC treated the report as the goal or as a means to something larger.</p>"),
)

sant(
    "gst-tf02", tema=G,
    q="<p>PwC reported that most companies in its survey said both external and internal pressure to provide "
      "sustainability reporting and data had increased, while only a small minority said it had decreased.</p>",
    sann=True,
    felle="<p>The survey shows a majority reporting more pressure from both sides. Only a few per cent reported "
          "less.</p>",
    kort="<p><b>Correct.</b> PwC's survey: 53% reported increased external pressure, 56% increased internal "
         "pressure and only 7% said pressure had decreased.</p>",
    full="<p><b>The context.</b> PwC showed the survey in the middle of the Omnibus debate, when the CSRD scope was "
         "being cut sharply. One might expect pressure to fall when fewer firms must report.</p>"
         "<p><b>The finding.</b> Pressure rose: 53% saw more external pressure, 56% more internal "
         "pressure and only 7% less.</p>"
         "<p><b>The link.</b> DNB made the same point from the bank side: ESG requirements reach small and "
         "medium-sized firms through the credit process, whatever the reporting law says.</p>"
         "<p><b>Remember:</b> less regulation did not mean less pressure.</p>",
    hjelp=hjelp3("This is about PwC's survey of pressure on companies to provide sustainability reporting and "
                 "data.",
                 "PwC asked firms whether external and internal pressure had increased, stayed the same or "
                 "decreased, against the background of the Omnibus cuts.",
                 "<p>Recall the direction of the answers, not the exact figures.</p>"),
)

sant(
    "gst-tf03", tema=G,
    q="<p>PwC showed that outside Europe, companies' climate target-setting has stalled, while Europe has the "
      "fastest growth in science-based targets.</p>",
    sann=False,
    felle="<p>PwC's slide showed the opposite: growth in science-based targets was faster in Asia than in "
          "Europe.</p>",
    kort="<p><b>Not so.</b> PwC showed growth in SBTi targets of 134% in Asia against 83% in Europe. Sustainability "
         "work is growing outside Europe too.</p>",
    full="<p><b>The slide.</b> Looking outside Europe, PwC showed the growth in companies with "
         "science-based targets (SBTi): Asia grew faster than Europe.</p>"
         "<p><b>Why PwC showed it.</b> Cuts to EU rules do not mean that sustainability work has stopped "
         "globally. Companies outside Europe keep setting targets.</p>"
         "<p><b>The usual mix-up.</b> Reading Europe's lead in regulation as a lead in every measure of "
         "activity.</p>"
         "<p><b>Remember:</b> target-setting grew fastest in Asia.</p>",
    hjelp=hjelp3("This is about PwC's comparison of climate target-setting inside and outside Europe.",
                 "PwC compared the growth in companies with science-based targets across regions.",
                 "<p>Ask which region PwC showed growing fastest.</p>"),
)

sant(
    "gst-tf04", tema=G,
    q="<p>PwC reported that a sizeable share of the first CSRD reports were voluntary, from companies in countries "
      "that had not yet transposed the directive.</p>",
    sann=True,
    felle="<p>PwC put the share at around 30%. That is sizeable: many firms reported without a legal duty.</p>",
    kort="<p><b>Correct.</b> Around 30% of the early CSRD reports came voluntarily from companies in countries that "
         "had not yet transposed the CSRD.</p>",
    full="<p><b>The finding.</b> PwC's review of the first wave of CSRD reports found that roughly 30% came from "
         "companies in countries where the directive was not yet national law.</p>"
                  "<p><b>Why it matters.</b> The duty to report is not the only driver.</p>"
         "<p><b>The link.</b> This fits PwC's maturity path: firms beyond compliance report because it is expected "
         "or smart, not because they must.</p>"
         "<p><b>Remember:</b> many first CSRD reports were not legally required.</p>",
    hjelp=hjelp3("This is about who published the first CSRD reports, according to PwC.",
                 "Some EU countries were late in transposing the CSRD. PwC looked at whether companies there "
                 "reported anyway.",
                 "<p>Ask whether firms without a legal duty reported and whether that share was small or "
                 "notable.</p>"),
)

sant(
    "gst-tf05", tema=G,
    q="<p>PwC cited the Norwegian NOU on implementing the CSRD as concluding that reporting would bring only minor "
      "costs for companies.</p>",
    sann=False,
    felle="<p>PwC cited the NOU on significant costs, not minor ones.</p>",
    kort="<p><b>Not so.</b> PwC cited NOU 2023:15 as finding that the CSRD would bring significant costs for the "
         "companies that must report.</p>",
    full="<p><b>The point.</b> PwC did not hide the cost side. The Norwegian official report on implementing the "
         "CSRD (NOU 2023:15) pointed to significant costs for the companies.</p>"
         "<p><b>The other side.</b> PwC argued the value comes when the information is used: for operative "
         "decisions, such as screening suppliers and for strategy. Firms that treat the report as compliance "
         "carry the cost without the benefit.</p>"
                  "<p><b>Remember:</b> significant costs; value only if the data are used.</p>",
    hjelp=hjelp3("This is about the cost of CSRD reporting as PwC presented it.",
                 "PwC cited the Norwegian official report on implementing the CSRD on what reporting would cost "
                 "companies.",
                 "<p>Ask whether the cost was described as small or large.</p>"),
)

sant(
    "gst-tf06", tema=G,
    q="<p>Among its reflections on best practice, PwC advised companies to be critical of new digital tools for "
      "sustainability reporting and aware of their weaknesses.</p>",
    sann=True,
    felle="<p>This is one of PwC's four best-practice points: use digital tools wisely.</p>",
    kort="<p><b>Correct.</b> «Use digital tools wisely»: be critical when using new digital tools and aware of "
         "their weaknesses and shortcomings.</p>",
    full="<p><b>The four points.</b> Ensure consistent reporting with the financial statements, remember the big "
         "picture (do not dive into details before the material matters), use digital tools wisely and establish "
         "multidisciplinary teams.</p>"
         "<p><b>Why digital tools.</b> PwC's list of quality pitfalls included weak system support that led to "
         "manual spreadsheets and documentation too thin to recreate the calculations. Tools help, but only if "
         "their output can be traced and checked.</p>"
         "<p><b>Remember:</b> consistency, big picture, critical use of tools, teams across disciplines.</p>",
    hjelp=hjelp3("This is about PwC's reflections on best practice in sustainability reporting.",
                 "PwC gave four points of advice drawn from the first reporting cycle and its quality pitfalls.",
                 "<p>Recall the four points and whether tools were one of them.</p>"),
)

sant(
    "gst-tf07", tema=G,
    q="<p>In DNB's ESG risk assessment of clients, the subject «responsible business conduct» looks at the level of "
      "controversy around the client and how the client works with and reports on ESG.</p>",
    sann=True,
    felle="<p>That is how DNB's slide defined the subject: controversies plus the client's own ESG work and "
          "reporting.</p>",
    kort="<p><b>Correct.</b> DNB asks: what level of controversy can be observed and how does the client work "
         "with and report on ESG?</p>",
    full="<p><b>The four subjects.</b> DNB assesses each client's inherent ESG risk and how well it is mitigated "
         "under four headings: goal achievement (delivering on ESG targets, against peers), action plans (do they "
         "exist and is there capacity to deliver), responsible business conduct (controversies, ESG work and "
         "reporting) and compliance (current laws and readiness for coming ones).</p>"
         "<p><b>The link.</b> Lecture 11: banks screen clients because ESG risk turns into credit risk.</p>"
         "<p><b>Remember:</b> goals, plans, conduct, compliance.</p>",
    hjelp=hjelp3("This is about the subjects in DNB's ESG risk assessment of its clients.",
                 "DNB assesses clients' inherent ESG risk and how well they mitigate it under four headings.",
                 "<p>Recall what DNB asks under the conduct heading.</p>"),
)

sant(
    "gst-tf08", tema=G,
    q="<p>DNB's guest lecture used the FTSE 100 companies with the highest ESG ratings to show that a high rating "
      "confirms a company's products are sustainable.</p>",
    sann=False,
    felle="<p>The slide made the opposite point: the top five included a tobacco company and a coal-mining "
          "company.</p>",
    kort="<p><b>Not so.</b> The top five by ESG rating were AstraZeneca, GSK, British American Tobacco, Glencore and "
         "Coca-Cola. A high rating does not mean sustainable products.</p>",
    full="<p><b>The slide.</b> DNB borrowed a slide (from Andreas Rasche, CBS) listing the five FTSE 100 companies "
         "with the best ESG ratings in March 2021 (Refinitiv): AstraZeneca, GSK, BAT, Glencore and Coca-Cola.</p>"
         "<p><b>Why.</b> Ratings mostly measure how a firm manages its ESG risks, not whether what it sells is good "
         "for society. A tobacco firm can manage its risks well.</p>"
         "<p><b>The link.</b> Starks: most rating services are built for value investors and look at processes, not "
         "outcomes. Lecture 7 on rating divergence.</p>"
         "<p><b>Remember:</b> a rating measures risk management, not product impact.</p>",
    hjelp=hjelp3("This is about what DNB's slide on top ESG-rated companies was meant to show.",
                 "DNB listed the five FTSE 100 firms with the best ESG ratings in one year. Look at which industries "
                 "they are in.",
                 "<p>Ask whether the list supports or undermines the idea that a high rating means sustainable "
                 "products.</p>"),
)

sant(
    "gst-tf09", tema=G,
    q="<p>In DNB's history of sustainable finance in Norway, the Paris Agreement and Mark Carney's speech opened the "
      "phase of «green competitiveness», when climate risk became a finance issue.</p>",
    sann=True,
    felle="<p>That is how DNB's timeline placed them: 2015 opens phase 3, green competitiveness.</p>",
    kort="<p><b>Correct.</b> Phase 3 (2015 to 2019) began with the Paris Agreement and Carney's speech, which made "
         "climate risk a finance issue.</p>",
    full="<p><b>DNB's phases.</b> Phase 1 exclusion (from 1987), phase 2 ethics and active ownership (2002 to 2014, "
         "with NBIM's Council on Ethics), phase 3 green competitiveness (2015 to 2019: Paris, Carney, the roadmap "
         "for green competitiveness in the financial sector), phase 4 regulation (2020 to 2024: SFDR, CSRD) and "
         "from 2025 «End of ESG?» (Northvolt's bankruptcy, NZAM suspending activities).</p>"
                  "<p><b>Remember:</b> exclusion, ethics, green competitiveness, regulation, recalibration.</p>",
    hjelp=hjelp3("This is about DNB's timeline of sustainable finance in Norway.",
                 "DNB split the history into phases, each opened by events. One phase began when climate risk "
                 "became a matter for the financial sector.",
                 "<p>Place the Paris Agreement and Carney's speech in the right phase.</p>"),
)

sant(
    "gst-tf10", tema=G,
    q="<p>In DNB's ESG risk assessment, a client that complies with existing laws and regulations has thereby passed "
      "the assessment.</p>",
    sann=False,
    felle="<p>Compliance is only one of DNB's four subjects. Goal achievement, action plans and business conduct "
          "are assessed too.</p>",
    kort="<p><b>Not so.</b> Compliance is one of four subjects. DNB also assesses goal achievement, action plans and "
         "responsible business conduct.</p>",
    full="<p><b>Why compliance is not enough.</b> DNB's assessment covers inherent ESG risk and how well the client "
         "mitigates it. A firm can follow the law and still miss its targets, lack a credible action plan or face "
         "serious controversies.</p>"
         "<p><b>The cases.</b> DNB showed Storheia wind park at Fosen and the protests in Oslo in 2023. Its "
         "dilemmas (renewables against biodiversity, democracy against pace) are exactly the cases the law does "
         "not settle. Background, not on DNB's slides: the wind farm had a licence, yet Norway's Supreme Court "
         "found in 2021 that it violated the reindeer herders' rights.</p>"
         "<p><b>Remember:</b> legal is the floor, not the assessment.</p>",
    hjelp=hjelp3("This is about the role of legal compliance in DNB's ESG risk assessment.",
                 "DNB assesses clients under four subjects, of which compliance with laws and readiness for new "
                 "rules is one.",
                 "<p>Ask whether one subject can settle the whole assessment.</p>"),
)

sant(
    "gst-tf11", tema=G,
    q="<p>Folketrygdfondet reported that climate and environment was the most common topic in its 2025 dialogues "
      "with Norwegian companies.</p>",
    sann=False,
    felle="<p>Climate came well behind the topics on strategy, capital structure and operations.</p>",
    kort="<p><b>Not so.</b> In 2025 the top topics were operations and market development and capital structure, "
         "financial targets and strategy, each far ahead of climate and environment.</p>",
    full="<p><b>The chart.</b> Folketrygdfondet's chart of topics in dialogues with Norwegian companies showed, for "
         "2025, around 159 on operations and market development and 158 on capital structure, financial "
         "targets and strategy. Climate and environment came up 73 times.</p>"
         "<p><b>Why.</b> As a large long-term owner, Folketrygdfondet treats sustainability as part of "
         "financial analysis. Most meetings are about the business itself; climate enters where it is "
         "material.</p>"
         "<p><b>Remember:</b> the dialogue is mostly about strategy and capital, then climate.</p>",
    hjelp=hjelp3("This is about the topics in Folketrygdfondet's dialogues with companies.",
                 "Folketrygdfondet showed a chart of how often each topic came up in its dialogue meetings with "
                 "Norwegian companies.",
                 "<p>Ask whether climate topped the chart or came behind financial topics.</p>"),
)

sant(
    "gst-tf12", tema=G,
    q="<p>Folketrygdfondet's expectation document covers anti-corruption and the remuneration of boards and "
      "executives, not only climate, nature and human rights.</p>",
    sann=True,
    felle="<p>The document lists strategy and capital structure, anti-corruption, human and labour rights, climate, "
          "nature, remuneration and bond issuance.</p>",
    kort="<p><b>Correct.</b> The expectations cover strategy, capital structure and financial targets, "
         "anti-corruption, human and labour rights, climate, nature and ecosystems, remuneration and bond "
         "issuance.</p>",
    full="<p><b>Why expectations.</b> Folketrygdfondet is the largest institutional investor on the Oslo Stock "
         "Exchange; companies and other shareholders look for its opinion. The document, updated in December "
         "2025, is one of its six tools, next to dialogue, voting, nomination committees, ethical exclusions and "
         "contributing to well-functioning markets.</p>"
         "<p><b>The point.</b> Responsible ownership is not only E and S. Governance topics such as pay and "
         "corruption and financial topics such as capital structure, sit in the same document.</p>"
         "<p><b>Remember:</b> the expectations span finance, governance, E and S.</p>",
    hjelp=hjelp3("This is about what Folketrygdfondet's expectation document covers.",
                 "Folketrygdfondet publishes expectations to the companies it owns, one of its tools as an owner.",
                 "<p>Ask whether the document is limited to environmental and social topics.</p>"),
)

sant(
    "gst-tf13", tema=G,
    q="<p>Fondsfinans told the class that integrating material ESG factors into company analysis always leads to "
      "outperformance.</p>",
    sann=False,
    felle="<p>The slide was more careful: integration can, but does not always, lead to outperformance.</p>",
    kort="<p><b>Not so.</b> Fondsfinans: there is some evidence that integrating material ESG factors can (but does "
         "not always) lead to outperformance.</p>",
    full="<p><b>The key considerations.</b> Fondsfinans gave three perspectives. Financial: some evidence that ESG "
         "integration can, but does not always, lead to outperformance. Mandate: if the mandate requires ESG, "
         "failing to manage it risks outflows and reputational damage. Regulatory: licence to operate.</p>"
         "<p><b>Why careful.</b> Lecture 9 shows why: higher realised returns on green assets may come from "
         "rising demand, not from higher expected returns.</p>"
         "<p><b>Remember:</b> can, not always.</p>",
    hjelp=hjelp3("This is about what Fondsfinans said about ESG integration and returns.",
                 "Fondsfinans listed key considerations for investment managers, starting with the financial "
                 "perspective.",
                 "<p>Look for a hedge word in how the financial case was put.</p>"),
)

sant(
    "gst-tf14", tema=G,
    q="<p>Fondsfinans cited NBIM's finding that risk-based divestments have slightly increased the return on the "
      "fund's equity management since 2012.</p>",
    sann=True,
    felle="<p>NBIM reports a small positive effect: 0.64 percentage point cumulatively since 2012.</p>",
    kort="<p><b>Correct.</b> NBIM: since 2012, risk-based divestments raised cumulative equity return by 0.64 "
         "percentage point, or 0.02 per year. Climate accounted for 0.30 and human rights for 0.16.</p>",
    full="<p><b>The numbers.</b> NBIM's Responsible Investment Report 2024, as shown by Fondsfinans: risk-based "
         "divestments added 0.64 percentage point to cumulative equity return since 2012, about 0.02 percentage "
         "point a year. Divestments linked to climate change added 0.30 and to human rights 0.16.</p>"
         "<p><b>Read it carefully.</b> The effect is positive but small. It supports divestment as risk "
         "management, not as a source of large excess returns.</p>"
         "<p><b>The link.</b> Starks: risk-based divestment is a value motive, unlike exclusion for "
         "noncomplicity.</p>"
         "<p><b>Remember:</b> positive, but tiny per year.</p>",
    hjelp=hjelp3("This is about NBIM's evidence on risk-based divestment, shown by Fondsfinans.",
                 "NBIM measures how its risk-based divestments have affected the return on equity management, in "
                 "total and by theme.",
                 "<p>Ask about the sign and the size of the effect.</p>"),
)

sant(
    "gst-tf15", tema=G,
    q="<p>Heidelberg Materials told the class that the Norwegian Road Authorities had decided to keep paying a "
      "premium for extra emission cuts in products from sectors covered by the EU ETS.</p>",
    sann=False,
    felle="<p>The decision went the other way: contracting authorities should no longer pay such a premium.</p>",
    kort="<p><b>Not so.</b> On 9 October the Road Authorities decided that contracting authorities should no longer "
         "pay a premium for additional emission reductions from products made in ETS sectors.</p>",
    full="<p><b>Why it matters to Heidelberg.</b> Cement is in the EU ETS. Its low-carbon cement from Brevik "
         "(evoZero) costs more to make. If public buyers will not pay extra for lower emissions, the product "
         "depends on the carbon price alone.</p>"
         "<p><b>Heidelberg's asks.</b> Count overall emissions including indirect ones in procurement, price "
         "emissions in euros per kilo CO2, keep rules technology- and competition-neutral and send a clear market "
         "signal. It also challenged the myth that low-carbon concrete must be more expensive.</p>"
         "<p><b>Remember:</b> no more premium for ETS-sector products, a blow to green lead markets.</p>",
    hjelp=hjelp3("This is about a public procurement decision Heidelberg Materials discussed.",
                 "Heidelberg argued that public buyers should reward low-carbon materials. It showed a decision "
                 "by the Road Authorities on products from sectors already in the EU ETS.",
                 "<p>Ask whether the decision helped or hurt Heidelberg's case.</p>"),
)

# ===========================================================================
# Artiklene
# ===========================================================================
sant(
    "art-tf01", tema=A,
    q="<p>Starks (2023) cites Teoh, Welch and Wazzan, who find little discernible effect on firm values from the "
      "divestments from South Africa.</p>",
    sann=True,
    felle="<p>That is how Starks reports the study, as part of the sceptical evidence on divestment.</p>",
    kort="<p><b>Correct.</b> Teoh, Welch and Wazzan find little discernible effect on firm values from the South "
         "African divestments, one reason to doubt that divestment changes firms.</p>",
    full="<p><b>Starks' survey of the evidence.</b> Research on exclusion gives mixed results. Sin stocks earn risk "
         "premiums because investors avoid them (Hong and Kacperczyk), so excluding them costs the investor. The "
         "costs of exclusion are calculated to be relatively high. Teoh, Welch and Wazzan find little effect on firm "
         "values from South African divestment. On the other side, Gantchev, Giannetti and Li find exclusion may "
         "work under some conditions, such as the presence of environmentally and socially conscious "
         "investors.</p>"
         "<p><b>Remember:</b> the evidence that divestment moves firms is weak and mixed.</p>",
    hjelp=hjelp3("This is about the evidence Starks cites on whether divestment affects firms.",
                 "Starks reviews studies on the costs of exclusion to investors and on its effects on firms.",
                 "<p>Recall what the study of South African divestments found.</p>"),
)

sant(
    "art-tf02", tema=A,
    q="<p>According to Starks (2023), climate risk is easy for investors to hedge, since it is largely "
      "diversifiable.</p>",
    sann=False,
    felle="<p>Starks says the opposite: climate risk is systematic, which makes it hard to price and to hedge.</p>",
    kort="<p><b>Not so.</b> Starks: climate risk is difficult to assess because disclosure is insufficient and "
         "difficult to price and to hedge because it is systematic and suitable hedging instruments are hard to "
         "find.</p>",
    full="<p><b>Starks' wording.</b> Climate risk is difficult to assess, primarily due to insufficient disclosure. "
         "It is therefore difficult to price and to hedge, because it is systematic and suitable instruments are "
         "hard to find. Since climate risk is a focus for policymakers and activists, regulatory and reputational "
         "risks can be significant.</p>"
         "<p><b>Why systematic matters.</b> Diversifiable risk disappears in a broad portfolio. Systematic risk hits "
         "the whole market, so holding many assets does not remove it.</p>"
         "<p><b>The link.</b> Lecture 12 on insurance and climate risk.</p>"
         "<p><b>Remember:</b> climate risk is systematic, hard to price and to hedge.</p>",
    hjelp=hjelp3("This is about how Starks characterises climate risk for investors.",
                 "Starks explains why climate risk is hard to assess, to price and to hedge. Think about the kind "
                 "of risk it is.",
                 "<p>Ask whether climate risk can be diversified away in a broad portfolio.</p>"),
)

sant(
    "art-tf03", tema=A,
    q="<p>Starks (2023) writes that most ESG rating services are designed for investors who use ESG factors to "
      "understand firm risk, since the services mainly examine firm risks tied to ESG activities.</p>",
    sann=True,
    felle="<p>That is Starks' point: ratings serve value investors, while values investors care more about "
          "outcomes.</p>",
    kort="<p><b>Correct.</b> Value investors care most about firms' processes, especially risk management and "
         "those are the investors most rating services are designed for.</p>",
    full="<p><b>Processes against outcomes.</b> Starks: many investors, particularly value investors, are most "
         "interested in business processes such as risk management. «These are the investors for which most ESG "
         "rating services are designed.» Values investors and impact investors in particular, care more about the "
         "outcomes: the effects of firms' decisions on the environment and communities.</p>"
         "<p><b>The consequence.</b> A values investor who picks funds by ratings may not get what she wants.</p>"
         "<p><b>The link.</b> DNB's FTSE 100 slide: high ratings for tobacco and coal mining.</p>"
         "<p><b>Remember:</b> ratings measure processes for value investors.</p>",
    hjelp=hjelp3("This is about whom ESG ratings are built for, according to Starks.",
                 "Starks distinguishes investors interested in firms' business processes from investors interested "
                 "in the outcomes of those processes.",
                 "<p>Ask which group the rating services mainly measure for.</p>"),
)

sant(
    "art-tf04", tema=A,
    q="<p>In her conclusion, Starks (2023) says that ESG value can come through risk management and return "
      "opportunities, including shareholder engagement.</p>",
    sann=True,
    felle="<p>That is Starks' definition of ESG value. ESG values, by contrast, relate to nonpecuniary "
          "factors.</p>",
    kort="<p><b>Correct.</b> ESG value comes through risk management and return opportunities, including shareholder "
         "engagement; ESG values relate to nonpecuniary factors.</p>",
    full="<p><b>The conclusion.</b> Starks: ESG value relates to factors that are value relevant for investors and "
         "«this value can come through risk management and return opportunities, including shareholder engagement "
         "activities». ESG values relates to nonpecuniary factors that matter to the investor.</p>"
         "<p><b>Why it matters.</b> What ESG investing means and how to read the performance evidence, depends on "
         "which motive applies. Engagement can be a value tool, not only a values tool.</p>"
         "<p><b>The link.</b> Folketrygdfondet and Fondsfinans both described engagement as part of managing risk "
         "and return.</p>"
         "<p><b>Remember:</b> engagement can serve value.</p>",
    hjelp=hjelp3("This is about how Starks defines ESG value in her conclusion.",
                 "Starks closes by contrasting ESG value with ESG values. Ask through which channels ESG can add "
                 "value for investors.",
                 "<p>Check whether engagement belongs to value or only to values.</p>"),
)

sant(
    "art-tf05", tema=A,
    q="<p>Starks (2023) reports that empirical research finds the costs of exclusion to investors to be "
      "negligible.</p>",
    sann=False,
    felle="<p>Starks reports that extant research calculates the costs of exclusion to be relatively high.</p>",
    kort="<p><b>Not so.</b> Starks: extant empirical research calculates the costs of exclusion on investors or "
         "beneficiaries to be relatively high.</p>",
    full="<p><b>The evidence.</b> Sin stocks earn risk premiums because investors avoid them (Hong and "
         "Kacperczyk), which implies a cost to those who exclude. Bessembinder finds that excluding fossil fuel "
         "firms can be costly to pension plans and endowments. Starks sums up that the costs are calculated to be "
         "relatively high.</p>"
         "<p><b>Why exclusion still happens.</b> Values investors may accept the cost to avoid complicity. Value "
         "investors may exclude where they judge the risk too high.</p>"
         "<p><b>The link.</b> Edmans, Levit and Schneemeier, cited by Starks, prefer tilting to exclusion.</p>"
         "<p><b>Remember:</b> exclusion has a real cost.</p>",
    hjelp=hjelp3("This is about the cost of exclusion to investors, as Starks reports it.",
                 "Starks reviews studies on sin stocks and fossil fuel exclusion and sums up what they say about "
                 "the cost to investors who exclude.",
                 "<p>Ask whether avoided stocks earned more or less than others.</p>"),
)

sant(
    "art-tf06", tema=A,
    q="<p>Hart and Zingales (2017) argue that US proxy rules have made it easy for shareholders to put moral issues "
      "to a vote.</p>",
    sann=False,
    felle="<p>They argue the opposite: proxy access rules make it difficult for moral issues to be put to a "
          "vote.</p>",
    kort="<p><b>Not so.</b> Hart and Zingales: the existing proxy access rules make it difficult for moral issues to "
         "be put up for a shareholders' vote and law and regulation have not prevented the amoral drift.</p>",
    full="<p><b>The rules.</b> SEC rule 14a-8 limits shareholder proposals to proper subjects for action. General "
         "political, social or economic matters were not such subjects and the 1954 ordinary business exclusion "
         "kept out more. Exceptions for significant policy issues are heavily litigated.</p>"
         "<p><b>The consequence.</b> Funds that would invest and engage on moral issues have not emerged. Existing "
         "ethical funds divest instead.</p>"
         "<p><b>Remember:</b> the proxy rules block moral votes.</p>",
    hjelp=hjelp3("This is about the role of US proxy rules in Hart and Zingales's argument.",
                 "Hart and Zingales want shareholders to vote on moral issues. They discuss whether the rules on "
                 "shareholder proposals help or hinder this.",
                 "<p>Ask why funds that vote on moral issues are rare.</p>"),
)

sant(
    "art-tf07", tema=A,
    q="<p>Hart and Zingales (2017) argue that a prosocial investor who avoids companies with divisive votes can "
      "thereby eliminate her responsibility for their choices.</p>",
    sann=False,
    felle="<p>They write that responsibility cannot be eliminated, only transferred.</p>",
    kort="<p><b>Not so.</b> Hart and Zingales: responsibility cannot be eliminated, it can only be transferred, for "
         "instance to institutional investors who take it on.</p>",
    full="<p><b>The worry.</b> If investors feel responsible only when they face a choice, will they avoid votes "
         "and engagement?</p>"
         "<p><b>Their two answers.</b> First, responsibility cannot be eliminated, only transferred: if some retail "
         "investors avoid companies with divisive votes, prosocial founders will allocate shares to institutions "
         "that take on that responsibility. Second, an investor who buys an index fund cannot avoid being "
         "confronted with the choices companies make.</p>"
         "<p><b>Remember:</b> responsibility moves, it does not vanish.</p>",
    hjelp=hjelp3("This is about whether investors can escape responsibility in Hart and Zingales's argument.",
                 "Hart and Zingales consider whether prosocial investors would avoid votes and engagement and give "
                 "two reasons not to worry.",
                 "<p>Ask what happens to responsibility when one investor steps aside.</p>"),
)

sant(
    "art-tf08", tema=A,
    q="<p>Hart and Zingales (2017) note that a retail investor who buys an index fund cannot avoid being confronted "
      "with the choices that companies make.</p>",
    sann=True,
    felle="<p>That is their second reason why investors cannot escape responsibility.</p>",
    kort="<p><b>Correct.</b> An index fund holds every company, so the investor cannot pick only firms without "
         "divisive votes.</p>",
    full="<p><b>The argument.</b> Hart and Zingales answer the worry that prosocial investors might avoid votes. An "
         "index fund investor owns the whole market, including firms that face moral choices, so she is "
         "confronted with them whether she likes it or not.</p>"
         "<p><b>The policy idea.</b> That is why they propose index funds that vote a certain way on chosen issues, "
         "such as against selling assault weapons to ordinary citizens. Such funds would cost no more than standard "
         "index funds, which pay proxy advisors anyway.</p>"
         "<p><b>Remember:</b> index investors own every choice.</p>",
    hjelp=hjelp3("This is about index fund investors in Hart and Zingales's argument.",
                 "Hart and Zingales discuss whether investors can avoid companies' moral choices by what they "
                 "buy.",
                 "<p>Think about what an index fund holds.</p>"),
)

sant(
    "art-tf09", tema=A,
    q="<p>In Hart and Zingales's own model, the social damage a firm causes enters every shareholder's utility as a "
      "public bad, whether or not the shareholder is responsible for it.</p>",
    sann=False,
    felle="<p>That is the assumption of Morgan and Tumlinson, which Hart and Zingales contrast with their own.</p>",
    kort="<p><b>Not so.</b> In Hart and Zingales's model, a shareholder weighs the damage only if she is responsible "
         "for the decision. The public-bad assumption belongs to Morgan and Tumlinson.</p>",
    full="<p><b>Their assumption.</b> Each prosocial investor puts weight on the social damage, but only if she "
         "feels responsible: she causes it by acting and may be pivotal. Damage she fails to prevent does not "
         "count.</p>"
         "<p><b>The contrast.</b> Morgan and Tumlinson treat damage as a public bad in every consumer's utility, "
         "shareholder or not and responsible or not. That gives different predictions: in Hart and Zingales, "
         "bidders buy clean firms and turn them dirty but not the other way round.</p>"
         "<p><b>Remember:</b> responsibility, not ownership, drives the weight on damage.</p>",
    hjelp=hjelp3("This is about how Hart and Zingales model the damage a firm causes in shareholders' utility.",
                 "Hart and Zingales compare their responsibility assumption with a paper that treats damage "
                 "differently.",
                 "<p>Ask when a shareholder in their model counts the damage.</p>"),
)

sant(
    "art-tf10", tema=A,
    q="<p>Hart and Zingales (2017) note that when Friedman wrote his article, households owned most public equity, "
      "while institutional investors own most of it today.</p>",
    sann=True,
    felle="<p>That is their point: the ownership shares have reversed since Friedman wrote.</p>",
    kort="<p><b>Correct.</b> Households owned 80% and institutions 16% when Friedman wrote; now households own 27% "
         "and institutions 60%.</p>",
    full="<p><b>The numbers.</b> Hart and Zingales, citing Zingales: when Friedman wrote in 1970, 80% of publicly "
         "traded equity was owned by households and only 16% by institutional investors. Now households own 27% "
         "and institutions 60%.</p>"
         "<p><b>Why it matters.</b> If institutions own most shares, what asset managers maximise decides how "
         "companies are run. Hence their discussion of fiduciary duty under ERISA and UPMIFA, the two opposite "
         "risks and the fund-level vote for mandatory plans.</p>"
         "<p><b>Remember:</b> the owners changed, so the asset managers' objective matters.</p>",
    hjelp=hjelp3("This is about how ownership of public equity has changed, as Hart and Zingales describe it.",
                 "Hart and Zingales compare who owned publicly traded equity when Friedman wrote with who owns it "
                 "now.",
                 "<p>Ask whether households or institutions hold the larger share today.</p>"),
)
