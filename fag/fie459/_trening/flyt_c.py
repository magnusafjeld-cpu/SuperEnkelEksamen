# -*- coding: utf-8 -*-
"""Flyt FIE459, pakke C: hullene i de eksamenslike spørsmålene for forelesning 7 til 9.
   Temaene rapportering (k7), investering (k8) og esg-priser (k9).

   Skrevet 10. desember 2026 etter docs/fie459-eksempelstil-spek.md § 8. Hvert begrep i
   _begrep_c.json skal ha minst ett ja/nei eller sant/usant og to flervalg (stil 2 eller 3).
   Ekstra vekt på det Magnus bommer mest på i pakken: rapporteringsrammeverkene (ISSB,
   TCFD-pilarene, CDP, minimumsgarantiene i taksonomien, CSRD, Kotsantonis og Serafeim),
   dobbel materialitet og hvor aktive investeringsstrategiene er (screening, tilting, tematisk).

   id-er: rep-k15 … rep-k28, rep-j06 … rep-j12, rep-d01 … rep-d09,
          inv-k14 … inv-k23, inv-j07 … inv-j11, inv-d01 … inv-d08,
          esg-k15 … esg-k26, esg-j07 … esg-j10, esg-d01 … esg-d08.
   Del III-stil (-dNN): halvparten kort scenario, halvparten skille mellom nære begreper.
"""
from trening_lib import *  # noqa: F401,F403


# ======================================================================
# RAPPORTERING (forelesning 7, pluss materialitet og SFDR fra forelesning 8)
# ======================================================================

# ---------------------------------------------------------------- korte flervalg

statisk(
    "rep-k15", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The materiality concept behind the EU's mandatory company reporting.",
        "Materiality can look outside-in (world on firm), inside-out (firm on world) or both ways at once.",
        "<p>Ask whether the EU wants the investor lens, the stakeholder lens or both.</p>",
    ),
    q="<p>Reporting under the CSRD and the ESRS is based on which materiality concept?</p>",
    alternativer=[
        R("Double materiality"),
        F("Financial materiality", "Financial materiality is the investor lens used by SASB, ISSB and TCFD. It is one "
          "half of what the EU asks for."),
        F("Impact materiality", "Impact materiality is the stakeholder lens used by GRI. It is one half of what the EU "
          "asks for."),
        F("The SASB Materiality Map", "The SASB Materiality Map lists financially material issues by industry, the "
          "investor lens."),
    ],
    kort="<p><b>Double materiality.</b> CSRD companies report under the ESRS on both how sustainability affects the "
         "firm and how the firm affects people and planet.</p>",
    full="<p>The Corporate Sustainability Reporting Directive (CSRD) replaced the NFRD and makes companies report "
         "under the European Sustainability Reporting Standards (ESRS). The ESRS rest on double materiality and on the "
         "firm's IROs: impacts, risks and opportunities. Double materiality combines the financial lens (outside-in) "
         "with the impact lens (inside-out). The lecturer called it one of the most important concepts in the course "
         "and said it will definitely be on the exam. Lectures 6 and 7.</p>"
         "<p><b>Remember:</b> CSRD means double, GRI means impact, ISSB means financial.</p>",
)

statisk(
    "rep-k16", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "What the Carbon Disclosure Project collects data on.",
        "CDP is a carbon disclosure framework. Its topics are environmental and run through its online platform.",
        "<p>Go through the alternatives and keep the one that is not an environmental topic.</p>",
    ),
    q="<p>Which of these is not one of the topics CDP collects disclosure on?</p>",
    alternativer=[
        R("Executive pay"),
        F("Water", "Water is one of CDP's topics, next to GHG emissions, forests and supply chain."),
        F("Forests", "Forests are one of CDP's topics, next to GHG emissions, water and supply chain."),
        F("Supply chain", "Supply chain is one of CDP's topics, next to GHG emissions, water and forests."),
    ],
    kort="<p><b>Executive pay.</b> CDP covers carbon disclosure: GHG emissions, water, forests and supply chain.</p>",
    full="<p>The Carbon Disclosure Project (CDP) collects environmental data through its own online reporting "
         "platform. Its topics are GHG emissions, water, forests and supply chain. It is aligned with the TCFD and, "
         "unlike the TCFD, also covers cities, states and regions. Executive pay is a governance topic that none of "
         "the lecture 7 frameworks lists as a CDP topic.</p>"
         "<p><b>Remember:</b> CDP = emissions, water, forests and supply chain, on CDP's own platform.</p>",
)

statisk(
    "rep-k17", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The six environmental objectives of the EU Taxonomy.",
        "The Taxonomy names six environmental objectives. Many green themes in lecture 8 sound similar but are "
        "investment themes or policy tools, not Taxonomy objectives.",
        "<p>Recall the six names and check which alternative is on the list.</p>",
    ),
    q="<p>Which of these is one of the six environmental objectives in the EU Taxonomy?</p>",
    alternativer=[
        R("Circular economy"),
        F("Sustainable agriculture", "Sustainable agriculture is a theme for thematic investing in lecture 8, not a "
          "Taxonomy objective."),
        F("Clean technology", "Clean technology is a theme for thematic investing in lecture 8, not a Taxonomy "
          "objective."),
        F("Carbon pricing", "Carbon pricing is a policy tool from lecture 3, not a Taxonomy objective."),
    ],
    kort="<p><b>Circular economy.</b> It is one of the six, with climate change mitigation, adaptation, water and "
         "marine resources, pollution prevention and biodiversity.</p>",
    full="<p>The six environmental objectives are climate change mitigation, climate change adaptation, water and "
         "marine resources, the circular economy, pollution prevention and control plus biodiversity and "
         "ecosystems. An activity must contribute substantially to at least one of them and do no significant harm "
         "to the other five. Clean technology and sustainable agriculture are examples of themes in thematic "
         "investing (lecture 8); carbon pricing is a policy tool (lecture 3). Lecture 7.</p>"
         "<p><b>Remember:</b> learn the six names; green themes are not objectives.</p>",
)

statisk(
    "rep-k18", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The three tests an activity must pass to be taxonomy-aligned.",
        "One test is about contribution, one about harm to the other environmental objectives and one about "
        "international standards of business conduct.",
        "<p>Match the topic in the question to the test that is not about the environment.</p>",
    ),
    q="<p>Which EU Taxonomy test checks that an activity respects international guidelines on business and human "
      "rights?</p>",
    alternativer=[
        R("Minimum safeguards"),
        F("Substantial contribution", "Substantial contribution asks whether the activity helps at least one of the "
          "six environmental objectives."),
        F("Do no significant harm", "DNSH asks whether the activity harms any of the other environmental "
          "objectives."),
        F("Technical screening criteria", "Technical screening criteria are the thresholds used to measure the tests "
          "per activity, not a test of their own."),
    ],
    kort="<p><b>Minimum safeguards.</b> They refer to the OECD Guidelines for Multinational Enterprises and the UN "
         "Guiding Principles on Business and Human Rights.</p>",
    full="<p>An activity is taxonomy-aligned only if it passes all three tests: (1) substantial contribution to at "
         "least one of six environmental objectives, (2) do no significant harm to the other five and (3) minimum "
         "safeguards. The first two are environmental. The third is social: the OECD Guidelines for Multinational "
         "Enterprises and the UN Guiding Principles on Business and Human Rights. Technical screening criteria are "
         "how the tests are measured. Lecture 7.</p>"
         "<p><b>Remember:</b> contribute, no harm, safeguards; the safeguards are OECD and UN guidelines.</p>",
)

statisk(
    "rep-k19", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "What CSRD companies report on under the ESRS.",
        "The ESRS rest on double materiality. Companies report the three things that connect sustainability and the "
        "firm in both directions.",
        "<p>Think of the two lenses: what the firm does to the world and what the world can do to the firm.</p>",
    ),
    q="<p>Under the CSRD, companies report on their IROs. IROs stands for:</p>",
    alternativer=[
        R("Impacts, risks and opportunities"),
        F("Inputs, results and outcomes", "This sounds like an impact chain, but it is not what the ESRS ask for."),
        F("Investments, revenues and obligations", "These are financial statement items, not the ESRS reporting "
          "basis."),
        F("Issues, ratings and objectives", "Ratings come from ESG data providers, not from the company's own "
          "CSRD report."),
    ],
    kort="<p><b>Impacts, risks and opportunities.</b> Impacts are the inside-out lens, risks and opportunities the "
         "outside-in lens.</p>",
    full="<p>CSRD companies report under the European Sustainability Reporting Standards (ESRS), based on double "
         "materiality and on their IROs: impacts, risks and opportunities. Impacts are what the firm does to people "
         "and planet (impact materiality). Risks and opportunities are what sustainability can do to the firm "
         "(financial materiality). PwC showed the structure: general disclosures (ESRS 2), then E, S and G standards, "
         "plus the Taxonomy disclosures. Lecture 7 and the PwC guest lecture.</p>"
         "<p><b>Remember:</b> IROs = impacts, risks and opportunities, the two lenses of double materiality.</p>",
)

statisk(
    "rep-k20", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The review of greenwashing research in lecture 7.",
        "The review finds that one type of reporting regime makes greenwashing easier and proposes a remedy.",
        "<p>Ask what the review says about leaving CSR entirely to firms, then what it proposes instead.</p>",
    ),
    q="<p>A review of greenwashing research proposes that greenwashing is best prevented by:</p>",
    alternativer=[
        R("Combining voluntary and mandatory aspects"),
        F("An entirely voluntary CSR approach", "The review finds that an entirely voluntary approach facilitates "
          "greenwashing."),
        F("Relying on ESG ratings from data providers", "Lecture 7 shows ESG ratings disagree a lot, so they are no "
          "cure here."),
        F("Banning green claims in marketing", "The review does not propose a ban. It is about the reporting regime."),
    ],
    kort="<p><b>A combination of voluntary and mandatory aspects.</b> Purely voluntary CSR facilitates "
         "greenwashing.</p>",
    full="<p>Lecture 7 shows a review of greenwashing research. Its finding: an entirely voluntary CSR approach "
         "facilitates the spread of greenwashing. Its proposal: combine voluntary and mandatory aspects. Krueger, "
         "Sautner, Tang and Zhong (2021) point the same way: mandatory ESG disclosure leads to fewer negative ESG "
         "incidents. The common trap is to think voluntary reporting is the best defence.</p>"
         "<p><b>Remember:</b> purely voluntary reporting helps greenwashing; mix in mandatory rules.</p>",
)

statisk(
    "rep-k21", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "The remedy in the HBR article «Overselling Sustainability Reporting».",
        "The article finds the current plethora of frameworks unwieldy, confusing and burdensome for companies.",
        "<p>Pick the slogan that answers too many frameworks and too little auditing.</p>",
    ),
    q="<p>The HBR article “Overselling Sustainability Reporting” sums up where to focus first as:</p>",
    alternativer=[
        R("Measure less, better"),
        F("Measure more, faster", "The article argues the opposite: there are already too many frameworks."),
        F("Let markets set the standards", "The article wants reports mandated and audited, not left to the market."),
        F("Report to investors first", "The article does not rank readers. Its point is fewer, better measures."),
    ],
    kort="<p><b>Measure less, better.</b> Fewer frameworks, with reports mandated and audited by an empowered "
         "referee.</p>",
    full="<p>The HBR article lists problems with reporting (no mandates or auditing, specious targets, opaque supply "
         "chains, complexity, confusing information, inattention to developing countries) and with sustainable "
         "investing (unhelpful definitions, unreliable ratings, lack of comparability, hard to judge and scale "
         "impact). Where to focus: measure less, better; mobilize; spend government funds on the right things; change "
         "the system. Lecture 7.</p>"
         "<p><b>Remember:</b> HBR = measure less, better.</p>",
)

statisk(
    "rep-k22", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "Who the HBR article «Overselling Sustainability Reporting» wants to check sustainability reports.",
        "The article says reports must be mandated and audited, not left to the firm or to the market.",
        "<p>Look for an independent party with power to enforce.</p>",
    ),
    q="<p>An HBR article on ESG measurement argues that sustainability reports must be mandated and audited by:</p>",
    alternativer=[
        R("An empowered referee"),
        F("The companies themselves", "Self-checking is the problem the article points to: lack of mandates and "
          "auditing."),
        F("ESG rating agencies", "The article lists unreliable ratings as a problem, so raters are not its referee."),
        F("The firm's largest investors", "Investors use reports. The article wants an independent referee."),
    ],
    kort="<p><b>An empowered referee.</b> Lack of mandates and auditing is the first problem the article lists.</p>",
    full="<p>Under «measure less, better», the HBR article says the plethora of ESG frameworks is unwieldy and that "
         "sustainability reports must be mandated and audited by an empowered referee. This links to the greenwashing "
         "review and to CSRD, which makes reporting mandatory and assured. Lecture 7.</p>"
         "<p><b>Remember:</b> mandated and audited by an empowered referee.</p>",
)

statisk(
    "rep-k23", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "Kotsantonis and Serafeim on what goes wrong with ESG data.",
        "They list three problems: inconsistent company reporting, a choice that decides the ranking and large "
        "disagreement among providers.",
        "<p>Ask which choice by the rater decides who a company is compared with.</p>",
    ),
    q="<p>According to Kotsantonis and Serafeim (2019), what is crucial in determining a company's ESG performance "
      "ranking?</p>",
    alternativer=[
        R("Benchmarking, the choice of peers"),
        F("The company's market value", "Size can matter for ratings, but the paper points to the peer group as "
          "crucial."),
        F("The auditor's opinion", "ESG reports are often unaudited. The paper's point is about how raters compare "
          "firms."),
        F("The firm's CDP score", "CDP collects data. The paper's point is about the peer group raters choose."),
    ],
    kort="<p><b>Benchmarking.</b> The peers a rater compares a company with largely decide its ranking.</p>",
    full="<p>Kotsantonis and Serafeim (2019), «Four Things No One Will Tell You About ESG Data» (the slide says only "
         "«Kotsantonis»), list: companies report in varied and inconsistent ways; benchmarking, the choice of peers, "
         "is crucial for the ranking; ESG data providers disagree a lot; and the disagreement increases with the "
         "quantity of publicly available information. Lecture 7.</p>"
         "<p><b>Remember:</b> peers decide the rank; more public information, more disagreement.</p>",
)

statisk(
    "rep-k24", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "SASB's direct material issues for asset managers.",
        "An asset manager's own issues come from what it sells and how it runs itself, not from heavy industry.",
        "<p>Ask which issue an asset manager has even before you look at its holdings.</p>",
    ),
    q="<p>Which of these does SASB list as a direct material issue for asset managers?</p>",
    alternativer=[
        R("Selling practices and product labelling"),
        F("Greenhouse gas emissions from operations", "GHG emissions are a SASB topic for emitting industries, not a direct issue "
          "for asset managers."),
        F("Water and wastewater management", "Water management is a SASB topic for resource-heavy industries, not for "
          "asset managers."),
        F("Ecological impacts of land use", "Ecological impacts are a SASB topic for firms with land or resource use, not "
          "for asset managers."),
    ],
    kort="<p><b>Selling practices and product labelling.</b> Is a fund sold as green what its label says?</p>",
    full="<p>SASB lists direct material issues for asset managers: selling practices and product labelling, human "
         "capital (employee engagement, diversity and inclusion), product design and lifecycle management, business "
         "ethics and systemic risk management. On top come the material issues of every company the manager holds, "
         "so its materiality depends on its portfolio. Lecture 8.</p>"
         "<p><b>Remember:</b> own issues plus the issues of everything it owns.</p>",
)

statisk(
    "rep-k25", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "Where the ISSB sits among the reporting bodies in lecture 7.",
        "The ISSB writes investor-focused sustainability standards. It sits with an accounting standard-setter, "
        "not with a regulator or a stakeholder framework.",
        "<p>Ask which organisation already writes accounting standards for investors.</p>",
    ),
    q="<p>The International Sustainability Standards Board (ISSB) sets its standards within:</p>",
    alternativer=[
        R("IFRS"),
        F("GRI", "GRI is a separate framework with the impact lens for all stakeholders."),
        F("The European Commission", "The Commission adopts EU rules such as CSRD and the Taxonomy, not ISSB "
          "standards."),
        F("CDP", "CDP is a separate disclosure platform for emissions, water, forests and supply chain."),
    ],
    kort="<p><b>IFRS.</b> The ISSB writes investor-focused sustainability standards under the International "
         "Financial Reporting Standards.</p>",
    full="<p>Lecture 7 lists the ISSB under IFRS (International Financial Reporting Standards). Because it sits with "
         "the accounting standard-setter, its standards are written for investors and use financial materiality, "
         "aligned with the TCFD. GRI is the other main framework: impact materiality for all stakeholders.</p>"
         "<p><b>Remember:</b> ISSB = IFRS = investors = financial materiality.</p>",
)

statisk(
    "rep-k26", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The four pillars of the TCFD.",
        "Governance is about who oversees, strategy about impact and resilience, one pillar about processes and one "
        "about numbers.",
        "<p>Ask which pillar describes a process rather than people, plans or figures.</p>",
    ),
    q="<p>In the TCFD, how a firm identifies, assesses and manages climate-related risks is disclosed under:</p>",
    alternativer=[
        R("Risk management"),
        F("Governance", "Governance covers the board's oversight and management's role."),
        F("Strategy", "Strategy covers the impact on business and financial planning and resilience under "
          "scenarios."),
        F("Metrics and targets", "Metrics and targets covers the numbers, such as Scope 1 and 2 emissions and "
          "targets."),
    ],
    kort="<p><b>Risk management.</b> This pillar covers the processes for climate risk and how they fit overall risk "
         "management.</p>",
    full="<p>The TCFD (2017) has four pillars. Governance: the board's oversight and management's role. Strategy: "
         "actual and potential impact on the business, strategy and financial planning plus resilience under climate "
         "scenarios. Risk management: how climate risks are identified, assessed and managed and how that fits "
         "overall risk management. Metrics and targets: Scope 1, 2 and if appropriate 3 emissions and targets. The "
         "slides spell it «TFCD». Lecture 7.</p>"
         "<p><b>Remember:</b> who (governance), what it means (strategy), how (risk management), how much (metrics).</p>",
)

statisk(
    "rep-k27", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The three SFDR fund categories.",
        "The articles rise in disclosure requirements. The lecturer said the lowest category is also the largest "
        "group of funds.",
        "<p>Ask which article sits below the light green and dark green funds.</p>",
    ),
    q="<p>Under the SFDR, funds that do not consider sustainability relevant, the largest group, fall under:</p>",
    alternativer=[
        R("Article 6"),
        F("Article 8", "Article 8 funds promote environmental or social characteristics among others."),
        F("Article 9", "Article 9 funds have sustainable investment as their objective."),
        F("No SFDR article at all", "The SFDR sorts all these funds into three articles, the lowest included."),
    ],
    kort="<p><b>Article 6.</b> The largest group: funds that do not treat sustainability as relevant.</p>",
    full="<p>The lecturer sorted SFDR funds into three groups. Article 6: any fund that does not consider "
         "sustainability relevant; the largest group. Article 8 (light green): promotes environmental or social "
         "characteristics among others. Article 9 (dark green): sustainable investment as the objective. Disclosure "
         "requirements rise from 6 to 8 to 9. In lecture 12 she added that Article 6 funds still need to disclose "
         "risks related to sustainability. Lecture 8.</p>"
         "<p><b>Remember:</b> 6 = not relevant, 8 = characteristics, 9 = objective.</p>",
)

statisk(
    "rep-k28", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The colour labels the lecturer used for SFDR funds.",
        "She described one article as light green and another as deep or dark green, matching how strong the "
        "sustainability claim is.",
        "<p>Ask which article makes sustainability the fund's objective.</p>",
    ),
    q="<p>Under the SFDR, which fund category is often called dark green?</p>",
    alternativer=[
        R("Article 9"),
        F("Article 8", "The lecturer called Article 8 light green: it promotes characteristics among others."),
        F("Article 6", "Article 6 funds do not promote sustainability at all."),
        F("Taxonomy-aligned funds", "The EU Taxonomy classifies activities, not funds. It has no colour labels."),
    ],
    kort="<p><b>Article 9.</b> Funds with sustainable investment as their objective; impact funds sit here.</p>",
    full="<p>In lecture 8 the lecturer described Article 8 funds as light green, promoting some environmental or social "
         "characteristics. Article 9 funds she called deep or dark green, with sustainable investment as the objective. "
         "Impact funds, for instance, are Article 9. Only a small share of the fund universe is Article 9. Many "
         "funds have moved from 9 to 8 to avoid accusations of greenwashing.</p>"
         "<p><b>Remember:</b> 8 light green, 9 dark green.</p>",
)

# ---------------------------------------------------------------- ja/nei

janei(
    "rep-j06", tema="rapportering",
    q="<p>Does natural capital in &lt;IR&gt; exclude non-renewable environmental resources?</p>",
    ja=False,
    felle="<p>Natural capital covers both renewable and non-renewable environmental resources and processes.</p>",
    kort="<p><b>No.</b> Natural capital is renewable and non-renewable environmental resources and processes.</p>",
    full="<p>The six capitals in Integrated Reporting are financial, manufactured, intellectual, human, social and "
         "relationship plus natural. Natural capital covers renewable and non-renewable environmental resources "
         "and processes. Lecture 7.</p>"
         "<p><b>Remember:</b> natural capital = renewable and non-renewable.</p>",
    hjelp=hjelp3("The six capitals in Integrated Reporting.",
                 "Each capital has a short definition in the &lt;IR&gt; framework.",
                 "<p>Recall the definition of natural capital and check what it includes.</p>"),
)

janei(
    "rep-j07", tema="rapportering",
    q="<p>Is &lt;IR&gt; superior to having no ESG reporting?</p>",
    ja=True,
    felle="<p>The evidence says &lt;IR&gt; beats both no ESG reporting and ESG reporting in the annual report.</p>",
    kort="<p><b>Yes.</b> &lt;IR&gt; is superior to no ESG reporting. Only the switch from a stand-alone ESG report "
         "brings no benefit.</p>",
    full="<p>Lecture 7 sorts firms into four groups: no ESG reporting, stand-alone ESG reporting, ESG reporting in the "
         "annual report and &lt;IR&gt;. &lt;IR&gt; is superior to no ESG reporting and to ESG reporting in the "
         "annual report, but firms do not benefit from switching from a stand-alone ESG report to &lt;IR&gt;.</p>"
         "<p><b>Remember:</b> &lt;IR&gt; beats none and annual report; not stand-alone.</p>",
    hjelp=hjelp3("The evidence on Integrated Reporting in lecture 7.",
                 "The lecture compares four reporting categories and says which comparisons favour &lt;IR&gt;.",
                 "<p>Find no ESG reporting among the four and recall how it compares.</p>"),
)

janei(
    "rep-j08", tema="rapportering",
    q="<p>In the TCFD, are Scope 1 and Scope 2 emissions disclosed under the risk management pillar?</p>",
    ja=False,
    felle="<p>Emissions are numbers. The TCFD puts the numbers in a different pillar from the processes.</p>",
    kort="<p><b>No.</b> Scope 1, 2 and if appropriate 3 emissions go under metrics and targets.</p>",
    full="<p>Risk management describes how climate risks are identified, assessed and managed. The emission figures "
         "and the targets go under metrics and targets. Governance is oversight, strategy is impact and resilience. "
         "Lecture 7.</p>"
         "<p><b>Remember:</b> emissions belong under metrics and targets.</p>",
    hjelp=hjelp3("The four TCFD pillars.",
                 "Each pillar answers one question: who oversees, what it means, how risks are handled and how much.",
                 "<p>Ask whether emission figures are a process or a number.</p>"),
)

janei(
    "rep-j09", tema="rapportering",
    q="<p>Is CDP's disclosure framework aligned with the TCFD?</p>",
    ja=True,
    felle="<p>Lecture 7 states that CDP is aligned with TCFD, even though it uses its own platform.</p>",
    kort="<p><b>Yes.</b> CDP is aligned with the TCFD but collects data on its own online platform.</p>",
    full="<p>The lecture 7 table: TCFD covers climate-related disclosure and governance in annual financial filings, "
         "for investors and companies. CDP covers GHG emissions, water, forests and supply chain on CDP's online "
         "platform, for investors, companies, cities, states and regions. It is aligned with TCFD. The ISSB is also "
         "aligned with TCFD.</p>"
         "<p><b>Remember:</b> CDP is aligned with TCFD, but has its own channel and a wider audience.</p>",
    hjelp=hjelp3("CDP compared with the TCFD.",
                 "The lecture 7 table lists coverage, readers, materiality and channel for each framework.",
                 "<p>Recall the materiality row for CDP.</p>"),
)

janei(
    "rep-j10", tema="rapportering",
    q="<p>Can an activity that contributes substantially and does no significant harm still fail to be "
      "taxonomy-aligned?</p>",
    ja=True,
    felle="<p>Two tests are not enough. All three must be passed. The third is social.</p>",
    kort="<p><b>Yes.</b> It must also meet the minimum safeguards, the OECD and UN guidelines on business conduct and "
         "human rights.</p>",
    full="<p>Taxonomy alignment needs all three tests: substantial contribution to at least one environmental "
         "objective, do no significant harm to the other five and minimum safeguards (OECD Guidelines for "
         "Multinational Enterprises, UN Guiding Principles on Business and Human Rights). An activity that breaches "
         "these guidelines fails, however green it is. Lecture 7.</p>"
         "<p><b>Remember:</b> three tests, all must pass.</p>",
    hjelp=hjelp3("The tests for taxonomy alignment.",
                 "The EU Taxonomy has more than two tests. An activity must pass every one of them.",
                 "<p>Count the tests and ask which one the question leaves out.</p>"),
)

janei(
    "rep-j11", tema="rapportering",
    q="<p>Does disagreement among ESG data providers shrink as more information about a company becomes "
      "public?</p>",
    ja=False,
    felle="<p>More public information gives raters more to interpret differently, so it works the other way.</p>",
    kort="<p><b>No.</b> Kotsantonis and Serafeim (2019): disagreement increases with the quantity of publicly "
         "available information.</p>",
    full="<p>A natural guess is that more disclosure makes ratings converge. Lecture 7 shows the opposite: the "
         "disagreements among ESG data providers increase with the quantity of publicly available information "
         "(Kotsantonis and Serafeim 2019). Benchmarking, the choice of peers, also drives the ranking.</p>"
         "<p><b>Remember:</b> more information, more disagreement.</p>",
    hjelp=hjelp3("Why ESG ratings disagree (Kotsantonis and Serafeim 2019).",
                 "The paper links the size of rater disagreement to how much information is publicly available.",
                 "<p>Recall the direction of that link.</p>"),
)

janei(
    "rep-j12", tema="rapportering",
    q="<p>Does financial materiality ask how a firm's activities affect the environment and society?</p>",
    ja=False,
    felle="<p>That direction, from the firm to the world, is the other half of double materiality.</p>",
    kort="<p><b>No.</b> Financial materiality is outside-in: how sustainability issues affect the firm. The firm's "
         "effect on the world is impact materiality.</p>",
    full="<p>Double materiality has two directions. Financial materiality (SASB, ISSB, TCFD) asks how sustainability "
         "issues affect the firm's cash flows and risk: outside-in, for investors. Impact materiality (GRI) asks how "
         "the firm affects people and planet: inside-out, for all stakeholders. CSRD requires both. Lectures 1, 6 "
         "and 7.</p>"
         "<p><b>Remember:</b> financial = world on firm, impact = firm on world.</p>",
    hjelp=hjelp3("The two directions of double materiality.",
                 "One direction runs from the firm to the world, the other from the world to the firm.",
                 "<p>Match the direction in the question to the name of each lens.</p>"),
)

# ---------------------------------------------------------------- del III-stil

statisk(
    "rep-d01", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "The two lenses of double materiality.",
        "Each lens has its own reader. Lecture 7 sorts the frameworks by reader. CSRD asks for both lenses.",
        "<p>Check the reader, the framework and the scope in each statement.</p>",
    ),
    q="<p>Which statement correctly distinguishes financial materiality from impact materiality?</p>",
    alternativer=[
        R("Financial serves investors, impact serves all stakeholders"),
        F("Financial is required by the CSRD, impact by the ISSB", "The CSRD requires both lenses. The ISSB uses the "
          "financial one."),
        F("Financial is GRI's lens, impact is SASB's lens", "The frameworks are swapped."),
        F("Financial covers only climate, impact only social issues", "Both lenses cover environmental and social "
          "issues. They differ in reader and direction."),
    ],
    kort="<p><b>Investors versus all stakeholders.</b> Financial materiality serves investors (SASB, ISSB, TCFD); "
         "impact materiality serves all stakeholders (GRI).</p>",
    full="<p>Financial materiality (SASB: information reasonably likely to be important to investors) serves investors "
         "and is used by SASB, ISSB and TCFD. Impact materiality (GRI: the organisation's ability to create, preserve "
         "or erode economic, environmental and social value) serves all stakeholders. The two also differ in "
         "direction. Double materiality is both, as CSRD requires. The lecturer said double materiality will "
         "definitely be on the exam.</p>"
         "<p><b>Remember:</b> financial = investors, impact = all stakeholders, CSRD = both.</p>",
)

statisk(
    "rep-d02", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "Materiality applied to a company's report.",
        "Ask in which direction each issue runs: from the world to the firm, from the firm to the world, or both.",
        "<p>Sort the two issues in the case by direction, then name the concept that covers what you found.</p>",
    ),
    q="<p>A food producer reports how droughts could cut its crop supply and raise its costs. It also reports how its "
      "water use harms local rivers. Covering both is an example of:</p>",
    alternativer=[
        R("Double materiality"),
        F("Financial materiality", "Droughts raising costs is financial materiality, but the river harm runs the other "
          "way."),
        F("Impact materiality", "Harm to rivers is impact materiality, but the drought risk runs the other way."),
        F("Do no significant harm", "DNSH is a test for single activities under the EU Taxonomy, not a reporting "
          "lens."),
    ],
    kort="<p><b>Double materiality.</b> Droughts hitting costs is outside-in, harm to rivers is inside-out; both "
         "together is double.</p>",
    full="<p>The drought risk is financial materiality: an environmental issue affects the firm's costs and cash "
         "flows. The river harm is impact materiality: the firm's activity affects the environment. A report that "
         "covers both lenses applies double materiality, which is what CSRD and the ESRS require. The lecturer "
         "stressed that the two layers are linked: the firm's impact can come back and hit its own financial "
         "performance.</p>"
         "<p><b>Remember:</b> one direction is single materiality; both is double.</p>",
)

statisk(
    "rep-d03", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "Placing a disclosure in the right TCFD pillar.",
        "Governance is oversight. Strategy is the impact on the business and how well the strategy holds up. Risk "
        "management is the process. Metrics and targets are the numbers.",
        "<p>Ask whether the disclosure is about people, plans, processes or figures.</p>",
    ),
    q="<p>A utility explains in its annual report how its business plan would hold up under a 2°C or lower climate "
      "scenario. Under which TCFD pillar does this disclosure belong?</p>",
    alternativer=[
        R("Strategy"),
        F("Governance", "Governance is about the board's oversight and management's role, not scenario resilience."),
        F("Risk management", "Risk management is the process for identifying, assessing and managing climate risks."),
        F("Metrics and targets", "Metrics and targets are emission figures and targets, not scenario resilience."),
    ],
    kort="<p><b>Strategy.</b> The strategy pillar includes the resilience of the strategy under climate scenarios, "
         "including a 2°C or lower scenario.</p>",
    full="<p>The TCFD strategy pillar covers the actual and potential impact of climate-related risks and "
         "opportunities on the business, strategy and financial planning over the short, medium and long term plus "
         "the resilience of the strategy under different climate scenarios, including a 2°C or lower scenario. A "
         "common mix-up is risk management, which is about the process, not about how the plan holds up. "
         "Lecture 7.</p>"
         "<p><b>Remember:</b> scenarios and resilience sit under strategy.</p>",
)

statisk(
    "rep-d04", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "The three tests for taxonomy alignment applied to a case.",
        "All three tests must be passed. A strong contribution to one objective cannot make up for failing another "
        "test.",
        "<p>Check the case against each test in turn and stop at the first one it fails.</p>",
    ),
    q="<p>A hydropower plant contributes substantially to climate change mitigation and meets the minimum "
      "safeguards. But its dam destroys a protected river ecosystem. Under the EU Taxonomy, the plant:</p>",
    alternativer=[
        R("Is not aligned, because it fails do no significant harm"),
        F("Is aligned, because one objective is enough", "One objective is enough for the first test, but all three "
          "tests must be passed."),
        F("Is not aligned, because it fails the minimum safeguards", "The case says the plant meets the minimum "
          "safeguards."),
        F("Is aligned if the owner reports under the CSRD", "Reporting under CSRD does not replace any of the "
          "Taxonomy tests."),
    ],
    kort="<p><b>Not aligned: it fails do no significant harm.</b> Destroying a river ecosystem is significant harm to "
         "biodiversity and ecosystems.</p>",
    full="<p>Test 1, substantial contribution to at least one objective: passed (climate change mitigation). Test 2, "
         "do no significant harm to the other five: failed, since destroying a protected river ecosystem harms "
         "biodiversity and ecosystems. Test 3, minimum safeguards: passed. One failed test is enough to fall "
         "outside. Lecture 7.</p>"
         "<p><b>Remember:</b> one strong contribution cannot buy off harm elsewhere.</p>",
)

statisk(
    "rep-d05", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "The ISSB and GRI compared.",
        "Every framework answers who the reader is. That decides its materiality lens. Lecture 7 lists both among "
        "the voluntary reporting standards.",
        "<p>Check reader, lens and legal status in each statement.</p>",
    ),
    q="<p>Which statement correctly distinguishes the ISSB from GRI?</p>",
    alternativer=[
        R("The ISSB writes for investors, GRI for all stakeholders"),
        F("The ISSB uses impact materiality, GRI financial materiality", "The two lenses are swapped."),
        F("The ISSB is EU law, GRI is a voluntary standard", "Lecture 7 lists both as voluntary standards. EU law is "
          "CSRD, the Taxonomy and SFDR."),
        F("The ISSB covers only climate, GRI only social topics", "GRI covers impacts on economy, environment and "
          "people. The ISSB is not limited to climate either."),
    ],
    kort="<p><b>ISSB for investors, GRI for all stakeholders.</b> So the ISSB uses financial materiality and GRI "
         "impact materiality.</p>",
    full="<p>The ISSB, under IFRS, writes investor-focused sustainability standards aligned with the TCFD, using "
         "financial materiality. GRI covers the firm's impacts on the economy, environment and people, topic by topic "
         "(for example GRI 305 Emissions), for all stakeholders, using impact materiality. Both are voluntary "
         "standards in lecture 7. CSRD, which is mandatory in the EU, asks for both lenses at once.</p>"
         "<p><b>Remember:</b> ISSB = investors = financial; GRI = stakeholders = impact.</p>",
)

statisk(
    "rep-d06", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "Why ESG data providers disagree.",
        "Kotsantonis and Serafeim link the size of the disagreement to the amount of public information about a "
        "company.",
        "<p>Recall the direction of that link, then apply it to the investor's plan.</p>",
    ),
    q="<p>Two ESG data providers rate the same firm very differently. An investor asks the firm to publish much more "
      "ESG information so the ratings converge. According to Kotsantonis and Serafeim (2019), the extra "
      "information will most likely:</p>",
    alternativer=[
        R("Increase the disagreement"),
        F("Make the ratings converge", "The paper finds the link runs the other way."),
        F("Leave the disagreement unchanged", "The paper finds that the amount of public information does matter."),
        F("Settle which provider is right", "Raters interpret the data differently; more data does not pick a "
          "winner."),
    ],
    kort="<p><b>More disagreement.</b> Disagreement increases with the quantity of publicly available "
         "information.</p>",
    full="<p>Kotsantonis and Serafeim (2019) list four things about ESG data: firms report in varied and inconsistent "
         "ways; benchmarking (the choice of peers) is crucial for the ranking; providers disagree a lot; and the "
         "disagreement increases with the quantity of publicly available information. More information gives raters "
         "more to interpret differently, so the investor's plan is likely to backfire. Lecture 7.</p>"
         "<p><b>Remember:</b> more disclosure does not make ratings converge.</p>",
)

statisk(
    "rep-d07", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "Materiality for an investment company.",
        "An asset manager has direct material issues of its own. Lecture 8 adds a second layer that depends on what "
        "it holds.",
        "<p>Ask whether owning a firm's shares exposes the owner to that firm's problems.</p>",
    ),
    q="<p>An asset manager holds a large stake in a cement producer that faces strict new carbon rules. The producer's carbon risk is:</p>",
    alternativer=[
        R("Also a material issue for the asset manager"),
        F("Irrelevant to the manager, which only holds securities", "The manager's returns and reputation depend on "
          "what it holds."),
        F("Material for the producer but not for the manager", "Lecture 8 says the issues of the companies held pass "
          "on to the investor."),
        F("A matter for the manager's selling practices", "Selling practices are a direct issue about how funds are "
          "labelled, not about holdings."),
    ],
    kort="<p><b>Also material for the asset manager.</b> Its materiality depends on the composition of its "
         "portfolio.</p>",
    full="<p>SASB lists direct issues for asset managers, such as selling practices and product labelling and systemic "
         "risk management. Lecture 8 adds: any material issue of the companies the manager has invested in is its "
         "own issue too, so materiality depends on the composition of the portfolio. The lecturer said people in "
         "many cases forget this.</p>"
         "<p><b>Remember:</b> an investor inherits the material issues of what it owns.</p>",
)

statisk(
    "rep-d08", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "The EU's two disclosure rules, CSRD and SFDR.",
        "One rule is for companies, the other for asset managers, pension funds and insurers. A third instrument, "
        "the Taxonomy, defines sustainable activities.",
        "<p>Check who each rule applies to and whether each statement mixes in the Taxonomy.</p>",
    ),
    q="<p>Which statement correctly distinguishes the CSRD from the SFDR?</p>",
    alternativer=[
        R("The CSRD covers company reporting, the SFDR asset managers and funds"),
        F("The CSRD covers funds, the SFDR covers listed companies", "The two scopes are swapped."),
        F("The CSRD defines sustainable activities, the SFDR sets reporting standards", "Defining sustainable "
          "activities is the EU Taxonomy's job."),
        F("The CSRD is voluntary, the SFDR is mandatory", "Both are mandatory EU rules. The voluntary ones are GRI, "
          "&lt;IR&gt;, ISSB, TCFD and CDP."),
    ],
    kort="<p><b>CSRD for companies, SFDR for asset managers and their funds.</b> The Taxonomy defines what counts as "
         "sustainable.</p>",
    full="<p>The EU has three instruments. The Taxonomy defines which economic activities are environmentally "
         "sustainable. CSRD (replacing NFRD) sets sustainability reporting rules for companies, under the ESRS and "
         "double materiality. SFDR sets disclosure rules for asset managers, pension funds and insurers and their "
         "products (Article 6, 8 and 9). Lectures 7 and 8.</p>"
         "<p><b>Remember:</b> Taxonomy = activities, CSRD = companies, SFDR = funds.</p>",
)

statisk(
    "rep-d09", tema="rapportering", type="tolkning",
    hjelp=hjelp3(
        "How the EU Taxonomy is built.",
        "An activity must pass three tests. The tests are measured with thresholds set per activity and per "
        "objective.",
        "<p>Ask which of the two is a test and which is a way of measuring.</p>",
    ),
    q="<p>Which statement correctly distinguishes the minimum safeguards from the technical screening criteria in "
      "the EU Taxonomy?</p>",
    alternativer=[
        R("The safeguards are a test, the criteria measure tests per activity"),
        F("The criteria are a fourth test that comes after the safeguards", "There are three tests. The criteria are "
          "how they are measured."),
        F("The safeguards are set per activity, the criteria per company", "The Taxonomy works on activities. The "
          "criteria are set per activity and objective."),
        F("The safeguards apply to funds, the criteria to companies", "Both apply to economic activities. Funds are "
          "covered by the SFDR."),
    ],
    kort="<p><b>The safeguards are the third test; the criteria are the thresholds.</b> Technical screening criteria "
         "measure the tests per activity and objective.</p>",
    full="<p>An activity is taxonomy-aligned only if it passes three tests: substantial contribution to at least one "
         "of six environmental objectives, do no significant harm to the other five and the minimum safeguards. "
         "Whether an activity passes is measured by technical screening criteria, set per activity and objective. "
         "The Taxonomy classifies activities, not whole companies or funds. Lecture 7.</p>"
         "<p><b>Remember:</b> three tests, measured by screening criteria.</p>",
)


# ======================================================================
# INVESTERING (forelesning 8)
# ======================================================================

# ---------------------------------------------------------------- korte flervalg

statisk(
    "inv-k14", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The screening strategies in lecture 8.",
        "One screen applies rules on undesirable criteria to decide what is not permitted. Another admits only firms "
        "above a ranking hurdle within each sector.",
        "<p>Ask whether the rule in the question removes firms or ranks them against peers.</p>",
    ),
    q="<p>Excluding any company that earns 5% or more of its revenue from fossil fuel mining is:</p>",
    alternativer=[
        R("Negative screening"),
        F("Best-in-class screening", "Best-in-class ranks firms against peers within each sector. This rule simply "
          "removes firms."),
        F("Thematic investing", "Thematic investing builds a portfolio top-down around a trend such as clean water."),
        F("Stewardship", "Stewardship uses voting and engagement to change firms, not a rule that removes them."),
    ],
    kort="<p><b>Negative screening.</b> A rule on an undesirable criterion decides that the investment is not "
         "permitted.</p>",
    full="<p>Negative (exclusionary) screening applies rules based on defined «undesirable» ESG criteria that decide "
         "whether an investment is not permitted. It can work at sector level (no tobacco) or within a sector (no "
         "firms above a revenue threshold). The lecture's example, a BlackRock fund, excludes issuers with 5% or more "
         "of revenue from fossil fuel mining. Best-in-class instead ranks firms within each sector. Lecture 8.</p>"
         "<p><b>Remember:</b> negative screening removes; best-in-class ranks.</p>",
)

statisk(
    "inv-k15", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The definition of ESG integration in lecture 8.",
        "ESG integration has three steps: seek out ESG information, assess something about it, then feed part of it "
        "into investment analysis.",
        "<p>Ask which filter decides what goes into the analysis.</p>",
    ),
    q="<p>In ESG integration, which ESG information is fed into investment analysis and decisions?</p>",
    alternativer=[
        R("Information judged to be material"),
        F("All available ESG ratings", "Lecture 8 warns that ratings are unreliable. The filter is materiality, not "
          "availability."),
        F("Information the firm has had audited", "Auditing is not the filter in the definition."),
        F("Information requested by the fund's clients", "Client wishes shape a mandate, not the integration step."),
    ],
    kort="<p><b>Material information.</b> Seek out ESG information, assess its materiality, integrate the material "
         "part.</p>",
    full="<p>ESG integration involves seeking out ESG information, assessing the materiality of that information and "
         "integrating information judged to be material into investment analysis and decisions, for example as "
         "inputs into cash-flow forecasts or cost-of-capital estimates. It is the most widely used strategy and "
         "BlackRock is the lecture's example. Lecture 8.</p>"
         "<p><b>Remember:</b> integration filters on materiality.</p>",
)

statisk(
    "inv-k16", tema="investering", type="fakta",
    hjelp=hjelp3(
        "Dimson, Karakaş and Li, «Active ownership».",
        "The paper compares what happens to returns after successful and after unsuccessful engagements.",
        "<p>Recall the result for successful engagements, then check it is not the one for failures.</p>",
    ),
    q="<p>Dimson, Karakaş and Li (2015) find that successful engagements are followed by:</p>",
    alternativer=[
        R("Positive abnormal returns"),
        F("Zero abnormal returns", "Zero abnormal returns follow unsuccessful engagements in the study."),
        F("Negative abnormal returns", "The study does not find that successful engagement destroys value."),
        F("A higher cost of capital", "The study measures abnormal returns after engagement, not the cost of "
          "capital."),
    ],
    kort="<p><b>Positive abnormal returns.</b> Unsuccessful engagements are followed by zero abnormal returns.</p>",
    full="<p>Dimson, Karakaş and Li (2015) show that active ownership can create value: successful engagements are "
         "followed by positive abnormal returns, unsuccessful ones by zero. Firms with inferior governance and "
         "socially conscious institutional investors are more likely to be involved. Collaboration among "
         "activists raises the success rate. Lecture 8.</p>"
         "<p><b>Remember:</b> success pays; failure costs nothing extra.</p>",
)

statisk(
    "inv-k17", tema="investering", type="fakta",
    hjelp=hjelp3(
        "Dimson, Karakaş and Li, «Coordinated engagements», the follow-up paper.",
        "The follow-up paper describes a two-tier structure for engagement among institutional investors.",
        "<p>Ask who leads and who supports in a two-tier engagement.</p>",
    ),
    q="<p>Dimson, Karakaş and Li (2020) describe a two-tier coordinated engagement as:</p>",
    alternativer=[
        R("A lead investor backed by supporting investors"),
        F("A regulator backed by investor groups", "The paper is about investors coordinating with each other, not "
          "regulators."),
        F("Retail investors acting one by one", "Coordination means investors act together, not one by one."),
        F("ESG raters scoring the target firm", "Raters are not part of the engagement in the paper."),
    ],
    kort="<p><b>A lead investor with supporting investors.</b> Both this and a flat collaboration improve firm "
         "value.</p>",
    full="<p>The 2015 paper showed that collaboration among activists raises the success rate. The 2020 follow-up "
         "studies coordinated engagements with two tiers: a large lead institutional investor leads, backed by a "
         "group of supporting investors. Even huge managers own a small slice of each firm, so coordination gives "
         "engagement more weight. Lecture 8.</p>"
         "<p><b>Remember:</b> one leads, others support.</p>",
)

statisk(
    "inv-k18", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The definition of impact investing.",
        "Impact investing intends positive social or environmental impact alongside a financial return. One feature "
        "sets it apart from the other strategies.",
        "<p>Ask what the impact investor must do with the impact once it has intended it.</p>",
    ),
    q="<p>Impact investing differs from the other SRI strategies in that its social or environmental impact is:</p>",
    alternativer=[
        R("Actively measured"),
        F("Inferred from ESG scores", "Inferring impact from scores is what impact investing tries to move beyond."),
        F("Left to the investee to judge", "The investor itself must show the impact is measurable."),
        F("Reported to regulators but not measured", "The key word in the definition is measurable."),
    ],
    kort="<p><b>Actively measured.</b> The key word in the definition is measurable impact.</p>",
    full="<p>Impact investing is investing with the intention to generate positive, measurable social or environmental "
         "impact alongside a financial return. The impact is actively measured. It is usually made through private "
         "equity, with concentrated ownership and a longer horizon, but can also use fixed income, real assets or "
         "public equity. The lecturer stressed: you are not running a charity. Lecture 8.</p>"
         "<p><b>Remember:</b> intended, measured, alongside a return.</p>",
)

statisk(
    "inv-k19", tema="investering", type="begrep",
    hjelp=hjelp3(
        "How active each SRI strategy is.",
        "The lecturer placed the strategies on a scale from passive to active. Strategies that run on ESG scores sit "
        "at the passive end.",
        "<p>Ask which strategy can be run by selecting on an ESG score alone.</p>",
    ),
    q="<p>Which ESG strategy is still fairly passive, often selecting firms on their ESG scores?</p>",
    alternativer=[
        R("Positive screening"),
        F("Impact investing", "She called impact investing extremely active investing."),
        F("Stewardship", "Stewardship means engaging and voting, which a passive score-based rule does not do."),
        F("Thematic investing", "She said thematic investing moves from passive towards partly active."),
    ],
    kort="<p><b>Positive screening.</b> Selecting on ESG or carbon scores is handy, so most such funds are "
         "passive.</p>",
    full="<p>In lecture 8 the lecturer said positive screening is still fairly passive investing: you select companies "
         "on their ESG or carbon emission scores. Most such funds follow a passive strategy because the scores "
         "are handy. Thematic investing shifts towards partly active. Impact investing is extremely active and the "
         "least used. In lecture 9 she called screening «highly passive» with some active touch.</p>"
         "<p><b>Remember:</b> screening passive, thematic partly active, impact extremely active.</p>",
)

statisk(
    "inv-k20", tema="investering", type="begrep",
    hjelp=hjelp3(
        "How active each SRI strategy is.",
        "The lecture moves from strategies that can run on scores to strategies that need deep work with each "
        "investment and measurement of impact.",
        "<p>Place each of the three strategies on the scale, then pick the order that matches.</p>",
    ),
    q="<p>Ordered from most passive to most active, which sequence is correct?</p>",
    alternativer=[
        R("Screening, thematic investing, impact investing"),
        F("Impact investing, thematic investing, screening", "This is the order from most active to most passive."),
        F("Thematic investing, screening, impact investing", "Screening is more passive than thematic investing."),
        F("Screening, impact investing, thematic investing", "Impact investing is the most active of the three."),
    ],
    kort="<p><b>Screening, thematic, impact.</b> Screening is fairly passive, thematic partly active, impact extremely "
         "active.</p>",
    full="<p>The lecturer called positive screening fairly passive, said thematic investing is where we shift from "
         "passive to partly active and called impact investing extremely active investing, which is why it is the "
         "least used. The strategy chart also shows impact intent, measurement and reporting increasing down the "
         "list of strategies. Lecture 8.</p>"
         "<p><b>Remember:</b> passive to active: screening, thematic, impact.</p>",
)

statisk(
    "inv-k21", tema="investering", type="begrep",
    hjelp=hjelp3(
        "BlackRock's avoid and advance chart in lecture 8.",
        "BlackRock groups the sustainable styles in two: styles that screen out and styles that push for better "
        "outcomes. Strategies with no ESG content are in neither group.",
        "<p>Drop the alternatives that screen out or that ignore ESG, then check what is left.</p>",
    ),
    q="<p>Which of these falls under “advance” in BlackRock's avoid and advance chart?</p>",
    alternativer=[
        R("Thematic investing"),
        F("Negative screening", "Negative screening removes firms, which is avoid."),
        F("Risk/return optimisation", "Risk/return optimisation is finance as usual with no ESG goal, so it is in "
          "neither group."),
        F("Passive market index tracking", "Tracking a broad index with no ESG input is in neither group."),
    ],
    kort="<p><b>Thematic investing.</b> ESG integration, thematic and impact investing are advance; screening out is "
         "avoid.</p>",
    full="<p>BlackRock's chart groups sustainable investing styles into avoid (screen out) and advance (ESG "
         "integration, thematic and impact investing). Conventional strategies without an ESG goal, such as pure "
         "risk/return optimisation or plain index tracking, are not on the chart. The lecturer found it interesting "
         "that BlackRock, mainly a passive manager, suggested against screening. Lecture 8.</p>"
         "<p><b>Remember:</b> avoid = screen out; advance = integration, thematic, impact.</p>",
)

statisk(
    "inv-k22", tema="investering", type="fakta",
    hjelp=hjelp3(
        "Hartzmark and Sussman, «Do investors value sustainability?».",
        "The study uses the launch of a set of fund sustainability ratings as a natural experiment and looks at fund "
        "flows.",
        "<p>Recall which rating provider's fund ratings the study uses.</p>",
    ),
    q="<p>Hartzmark and Sussman (2019) study how fund flows respond to which ratings?</p>",
    alternativer=[
        R("Morningstar sustainability ratings"),
        F("MSCI ESG ratings", "MSCI's rating calculation is the lecture 7 example, not this study's experiment."),
        F("CDP climate scores", "CDP collects company disclosure. It is not the study's rating."),
        F("SFDR article labels", "SFDR labels are a regulation, not the ratings in this study."),
    ],
    kort="<p><b>Morningstar sustainability ratings.</b> Fund flows respond to them: investors value "
         "sustainability.</p>",
    full="<p>Hartzmark and Sussman (2019) use Morningstar's sustainability ratings for funds as a natural experiment "
         "and find that fund flows respond to the ratings. With Riedl and Smeets (2017), social preferences and "
         "signalling and Amel-Zadeh and Serafeim (2018) on ESG use, it is one of the lecture's forces "
         "driving the growth of responsible investment. Lecture 8.</p>"
         "<p><b>Remember:</b> Hartzmark and Sussman = Morningstar ratings and fund flows.</p>",
)

statisk(
    "inv-k23", tema="investering", type="begrep",
    hjelp=hjelp3(
        "What a move between SFDR articles means.",
        "Article 9 has sustainable investment as its objective. Article 8 promotes environmental or social "
        "characteristics among others.",
        "<p>Ask which article makes the stronger sustainability claim, then read the move.</p>",
    ),
    q="<p>A fund that is reclassified from Article 9 to Article 8 under the SFDR:</p>",
    alternativer=[
        R("Makes a weaker sustainability claim"),
        F("Raises its sustainability ambition", "Article 9 is the stricter article, so this move goes the other way."),
        F("Leaves the scope of the SFDR", "Article 8 is still under the SFDR. Article 6 is the lowest category."),
        F("Becomes taxonomy-aligned", "Taxonomy alignment is about activities and is not decided by the SFDR "
          "article."),
    ],
    kort="<p><b>A weaker claim.</b> Many funds did this to avoid accusations of greenwashing.</p>",
    full="<p>Article 9 funds have sustainable investment as their objective (dark green); Article 8 funds promote "
         "environmental or social characteristics among others (light green). Disclosure requirements rise from "
         "Article 6 to 8 to 9. SFDR is a disclosure rule, so the article reflects what the fund claims. The recent "
         "mass reclassification from 9 to 8 was done to avoid accusations of greenwashing. Lecture 8.</p>"
         "<p><b>Remember:</b> from 9 to 8 lowers the claim.</p>",
)

# ---------------------------------------------------------------- ja/nei

janei(
    "inv-j07", tema="investering",
    q="<p>Does ESG integration by itself exclude companies with low ESG scores from the portfolio?</p>",
    ja=False,
    felle="<p>Integration changes the forecasts and the valuation. Removing firms is what screening does.</p>",
    kort="<p><b>No.</b> ESG integration feeds material ESG information into cash flows and the discount rate. A "
         "low-ESG firm can still be bought if its price is low enough.</p>",
    full="<p>Screening includes or excludes firms by rule. ESG integration instead puts material ESG issues into the "
         "analysis, for example as lower cash-flow forecasts or a different cost of capital. The result is a value, "
         "not a yes or no. If the market price is below that value, the analyst can still buy. Lectures 8 and 9.</p>"
         "<p><b>Remember:</b> integration adjusts value; screening removes.</p>",
    hjelp=hjelp3("ESG integration compared with screening.",
                 "One strategy works through rules on what is permitted, the other through the valuation.",
                 "<p>Ask what ESG integration changes in the analyst's work.</p>"),
)

janei(
    "inv-j08", tema="investering",
    q="<p>Is impact investing the least used SRI strategy partly because it requires extremely active investing?</p>",
    ja=True,
    felle="<p>The lecturer said exactly this when she showed how widely each strategy is used.</p>",
    kort="<p><b>Yes.</b> Impact investing has the lowest share because it takes a lot of effort: extremely active "
         "investing.</p>",
    full="<p>Showing the Global Sustainable Investment Review figures in lecture 8, the lecturer said impact investing "
         "has the lowest proportion, as expected, because it requires a lot of effort and extremely active investing. "
         "ESG integration was the most widely used and negative screening the second, most common in Europe.</p>"
         "<p><b>Remember:</b> impact investing is the most active and the least used.</p>",
    hjelp=hjelp3("How active and how widely used the SRI strategies are.",
                 "The lecture links the effort a strategy takes to how widely it is used.",
                 "<p>Recall where impact investing sits on the passive to active scale.</p>"),
)

janei(
    "inv-j09", tema="investering",
    q="<p>Does thematic investing usually track an underlying index and adjust the weights within it?</p>",
    ja=True,
    felle="<p>The lecturer said thematic funds typically track an index and adjust weights, rather than pick stocks "
          "one by one.</p>",
    kort="<p><b>Yes.</b> Thematic investing typically tracks an existing index and adjusts the capital allocation "
         "within the fund.</p>",
    full="<p>Thematic investing builds a portfolio top-down around a medium- to long-term trend such as clean water or "
         "clean technology. The lecturer said it is typically not about picking specific stocks: the fund tracks an "
         "index and adjusts weights within it, which is why it is similar to screening and portfolio tilting. The "
         "lecture's example tracks an SDG 6 clean water index. Lecture 8.</p>"
         "<p><b>Remember:</b> theme first, index underneath, weights adjusted.</p>",
    hjelp=hjelp3("How thematic funds are built.",
                 "Thematic investing is top-down from a trend. The lecture's ETF examples show the mechanics.",
                 "<p>Recall how the clean water ETF chose its holdings.</p>"),
)

janei(
    "inv-j10", tema="investering",
    q="<p>Can a passive investor that tracks an index use exit, the “Wall Street Walk”, as a governance tool?</p>",
    ja=False,
    felle="<p>A passive investor must hold the index, so selling a firm is not a real choice for it.</p>",
    kort="<p><b>No.</b> Active and passive investors can both vote, but only an active investor can exit.</p>",
    full="<p>The lecture's table of governance mechanisms: voting is open to both active and passive investors; "
         "engagement is yes for active and uncertain for passive; exit, voting with your feet or the «Wall Street "
         "Walk», is yes for active and no for passive, because the passive investor must hold the index. This is "
         "part of the barrier «overreliance on market metrics». Lecture 8.</p>"
         "<p><b>Remember:</b> passive investors can vote but cannot walk.</p>",
    hjelp=hjelp3("Governance tools for active and passive investors.",
                 "The lecture compares voice (voting, engagement) and exit for the two investor types.",
                 "<p>Ask what a passive investor is committed to hold.</p>"),
)

janei(
    "inv-j11", tema="investering",
    q="<p>Were many funds recently reclassified from Article 9 to Article 8 to avoid accusations of greenwashing?</p>",
    ja=True,
    felle="<p>Lecture 8 says exactly this about the recent mass reclassification.</p>",
    kort="<p><b>Yes.</b> The claims behind Article 9 became hard to defend, so funds lowered their claim to "
         "Article 8.</p>",
    full="<p>SFDR is a disclosure regulation, so the article reflects what the fund claims about itself. Article 9 "
         "means sustainable investment is the objective, with no significant harm and good governance. When those "
         "claims became hard to back up, many funds moved down to Article 8, which only promotes characteristics. "
         "Lecture 8.</p>"
         "<p><b>Remember:</b> 9 to 8 was a retreat to avoid greenwashing charges.</p>",
    hjelp=hjelp3("The mass reclassification of SFDR funds.",
                 "Article 9 makes a stronger claim than Article 8. The claim must be backed up.",
                 "<p>Ask why a fund would choose to make a weaker claim.</p>"),
)

# ---------------------------------------------------------------- del III-stil

statisk(
    "inv-d01", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Portfolio optimisation with and without an ESG constraint.",
        "Markowitz's frontier maximises return for each level of risk. Pedersen, Fitzgibbons and Pomorski add "
        "portfolio ESG as a further dimension.",
        "<p>Check each statement against what each frontier plots and who introduced it.</p>",
    ),
    q="<p>Which statement correctly distinguishes the ESG-efficient frontier from Markowitz's efficient "
      "frontier?</p>",
    alternativer=[
        R("It shows the best Sharpe ratio for each level of portfolio ESG"),
        F("It always lies above the ordinary frontier in risk-return space", "A constraint can never raise the best attainable "
          "Sharpe ratio."),
        F("It ignores risk and maximises portfolio ESG at any cost", "It still trades off return and risk, now for each ESG level."),
        F("It was introduced by Markowitz in his 1952 portfolio paper", "Markowitz (1952) introduced the ordinary frontier."),
    ],
    kort="<p><b>Best Sharpe ratio for each ESG level.</b> Pedersen, Fitzgibbons and Pomorski (2021) trace it out.</p>",
    full="<p>Markowitz (1952) shows the maximum expected return for each level of risk. Adding an emission or ESG "
         "constraint gives one more condition in the same problem. Pedersen, Fitzgibbons and Pomorski (2021) trace "
         "out the ESG-efficient frontier: the best attainable Sharpe ratio for each level of portfolio ESG. A "
         "constrained investor chooses from a smaller menu, so the best Sharpe ratio cannot rise. Lecture 8.</p>"
         "<p><b>Remember:</b> one more constraint, never a better Sharpe ratio.</p>",
)

statisk(
    "inv-d02", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Negative and best-in-class screening compared.",
        "Both apply rules based on ESG criteria. They differ in what the rule does and at which level it works.",
        "<p>For each statement, ask whether it holds for best-in-class, for negative screening or for neither.</p>",
    ),
    q="<p>Which of these is true of best-in-class screening but not of negative screening?</p>",
    alternativer=[
        R("It ranks firms against peers within each sector"),
        F("It can exclude whole sectors such as tobacco", "Excluding whole sectors is what negative screening can do."),
        F("It picks assets top-down from a long-term trend", "Picking assets top-down from a trend is thematic "
          "investing."),
        F("It relies on engagement with management", "Neither screen relies on engagement. That is stewardship."),
    ],
    kort="<p><b>It ranks within each sector.</b> The best oil producer can make the cut; no sector is excluded as "
         "such.</p>",
    full="<p>Negative screening applies rules on «undesirable» criteria that decide whether an investment is not "
         "permitted, at sector level or within a sector. Best-in-class (positive) screening admits only firms that "
         "clear a ranking hurdle set with ESG criteria within each sector or industry, often using ESG ratings. The "
         "lecturer stressed that you cannot claim one sector is better and include all of it. Lecture 8.</p>"
         "<p><b>Remember:</b> best-in-class is within sector.</p>",
)

statisk(
    "inv-d03", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Identifying an SRI strategy from a fund description.",
        "One strategy works top-down from a trend. Another intends and measures impact. Screening applies rules "
        "on ESG criteria.",
        "<p>Note how the fund chooses its assets and whether it measures impact.</p>",
    ),
    q="<p>A fund holds firms expected to benefit from the long-term trend towards clean water and sanitation. It does not measure its own impact. Which strategy is this?</p>",
    alternativer=[
        R("Thematic investing"),
        F("Impact investing", "Impact investing requires actively measured impact, which this fund does not do."),
        F("Best-in-class screening", "The fund starts from a theme, not from a ranking within each sector."),
        F("Stewardship", "The case says nothing about voting or engagement."),
    ],
    kort="<p><b>Thematic investing.</b> A top-down theme and assets expected to benefit from the trend.</p>",
    full="<p>Thematic investing constructs a portfolio top-down from a medium- to long-term trend, such as clean water, "
         "clean technology or sustainable agriculture. The lecture's example is the Xtrackers MSCI Global SDG 6 Clean "
         "Water and Sanitation ETF. A link to an SDG does not make it impact investing: that needs intended and "
         "measured impact. Lecture 8.</p>"
         "<p><b>Remember:</b> theme without measured impact is thematic.</p>",
)

statisk(
    "inv-d04", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Identifying an SRI strategy from what an analyst does.",
        "Some strategies decide by rule what is allowed. One works through the cash-flow forecasts and the "
        "valuation.",
        "<p>Ask where the ESG issue ends up: in a rule, in a vote or in the numbers of a valuation.</p>",
    ),
    q="<p>An analyst expects a rule forcing ships to run on electricity. She lowers a shipping firm's forecast cash "
      "flows and DCF value, but buys the stock because its price is low enough. This is:</p>",
    alternativer=[
        R("ESG integration"),
        F("Negative screening", "A screen would remove the firm by rule. She values it and buys."),
        F("Stewardship", "She does not vote or engage. She changes her forecasts."),
        F("Impact investing", "Nothing in the case is about intended or measured impact."),
    ],
    kort="<p><b>ESG integration.</b> A material ESG issue enters the cash-flow forecast. The decision follows the "
         "valuation.</p>",
    full="<p>ESG integration seeks out ESG information, assesses its materiality and integrates material information "
         "into the analysis, for example as inputs into cash-flow forecasts or cost-of-capital estimates. The "
         "lecturer used a shipping firm facing a possible all-electric rule as her example: different scenarios give "
         "different cash flows and a different DCF value. Integration excludes nothing by itself. Lecture 8.</p>"
         "<p><b>Remember:</b> integration changes the numbers, not the investable universe.</p>",
)

statisk(
    "inv-d05", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Stewardship and its escalation steps.",
        "Stewardship uses investor rights and influence to protect long-term value. The lecture's example moves from "
        "dialogue to formal rights and then to a final step.",
        "<p>Follow the sequence in the case and name the strategy it belongs to.</p>",
    ),
    q="<p>An asset manager engages a mining company on thermal coal for years, then files a shareholder resolution. "
      "When progress stalls, it divests from the miner in selected funds. This sequence illustrates:</p>",
    alternativer=[
        R("Stewardship with exit as the final escalation"),
        F("Negative screening from the outset", "A screen would have excluded the miner at the start, without years of "
          "engagement."),
        F("Best-in-class screening within mining", "Nothing in the case ranks the miner against its peers."),
        F("Thematic investing in clean energy", "The case starts from engagement with one firm, not from a theme."),
    ],
    kort="<p><b>Stewardship, ending in exit.</b> Voice first, then a resolution, then divestment when progress "
         "stalls.</p>",
    full="<p>This mirrors the lecture's LGIM and Glencore case: engagement on climate from 2016, a shareholder "
         "resolution in 2023 on how thermal-coal production aligned with Paris. In 2024 Glencore went on the "
         "divestment list for selected funds. Stewardship is the use of investor rights and influence to protect and "
         "enhance long-term value. A passive investor would not go through this process. Lecture 8.</p>"
         "<p><b>Remember:</b> engage, escalate, exit as the last resort.</p>",
)

statisk(
    "inv-d06", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Impact investing and thematic investing compared.",
        "Both can start from a sustainability theme. The lecture 8 slide on impact investing also describes how the "
        "ownership and horizon usually look.",
        "<p>For each statement, ask whether it holds for impact investing, for thematic investing or for both.</p>",
    ),
    q="<p>Which of these is true of impact investing but not of thematic investing?</p>",
    alternativer=[
        R("It typically has concentrated ownership and a long horizon"),
        F("It selects assets linked to a sustainability theme", "Thematic investing also selects assets by a "
          "sustainability theme."),
        F("It excludes sectors by fixed rules on ESG criteria", "Excluding by fixed rules is negative screening."),
        F("It ignores financial return", "Impact investing still requires a financial return; it is not charity."),
    ],
    kort="<p><b>Concentrated ownership and a long horizon.</b> Impact investing is mostly private equity; thematic "
         "funds bet on a trend in listed markets.</p>",
    full="<p>Thematic investing picks assets expected to benefit from a medium- to long-term trend. Impact investing "
         "intends positive, measurable social or environmental impact alongside a financial return. The slide adds "
         "that it is usually made through private equity, with concentrated ownership and a longer investment "
         "horizon, though fixed income, real assets and public equity are possible. Lecture 8.</p>"
         "<p><b>Remember:</b> thematic = trend; impact = intended, measured, concentrated, long.</p>",
)


statisk(
    "inv-d07", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Schoenmaker and Schramade's comparison of traditional investing and investing for long-term value creation.",
        "The table compares market framework, portfolio, dialogue with companies, performance horizon and investment "
        "chain.",
        "<p>Check each statement against the LTVC column, one row at a time.</p>",
    ),
    q="<p>Which statement correctly distinguishes investing for long-term value creation (LTVC) from traditional "
      "investing?</p>",
    alternativer=[
        R("LTVC holds a concentrated portfolio and engages deeply"),
        F("LTVC builds on the efficient markets hypothesis", "LTVC builds on the adaptive markets hypothesis."),
        F("LTVC judges performance over 12 months", "Twelve months is traditional; LTVC looks at years or a decade."),
        F("LTVC prefers long, complicated investment chains", "LTVC wants the chain short and simple."),
    ],
    kort="<p><b>Concentrated portfolio and deep dialogue.</b> Traditional investing is extremely diversified with "
         "limited dialogue.</p>",
    full="<p>Traditional investing (SF 1.0): efficient markets, Max F, Sharpe and alpha, long chains, extremely "
         "diversified, limited dialogue, 12 months. LTVC (SF 2.0): adaptive markets, Max IV = F + S + E, DCF with "
         "scenarios, short chains, more concentrated, deep dialogue, years or a decade. The six conditions for LTVC "
         "include active management in a concentrated portfolio and effective engagement. Lecture 8.</p>"
         "<p><b>Remember:</b> LTVC = concentrated, deep dialogue, long horizon, short chain.</p>",
)

statisk(
    "inv-d08", tema="investering", type="tolkning",
    hjelp=hjelp3(
        "Classifying a fund under the SFDR.",
        "Article 6 funds do not promote sustainability. Article 8 funds promote environmental or social "
        "characteristics among others. Article 9 funds have sustainable investment as their objective.",
        "<p>Ask whether sustainability is one characteristic of the fund or its objective.</p>",
    ),
    q="<p>A fund excludes weapons makers, integrates ESG into its analysis and engages with firms. It promotes "
      "environmental characteristics but has no sustainable investment objective. Under the SFDR, it is most "
      "likely:</p>",
    alternativer=[
        R("An Article 8 fund"),
        F("An Article 9 fund", "Article 9 requires sustainable investment as the fund's objective."),
        F("An Article 6 fund", "The fund promotes environmental characteristics, which Article 6 funds do not."),
        F("Taxonomy-aligned by default", "Taxonomy alignment is about activities, not an SFDR fund category."),
    ],
    kort="<p><b>Article 8.</b> Promotes characteristics among others, typically with exclusions, ESG integration and "
         "engagement.</p>",
    full="<p>Lecture 8: Article 8 funds promote, «among other characteristics, environmental or social "
         "characteristics», typically through exclusions, ESG integration and engagement (light green). Article 9 "
         "funds have sustainable investment as their objective, mostly with a thematic or impact focus (dark green). "
         "Article 6 funds do not integrate sustainability but must disclose sustainability risks.</p>"
         "<p><b>Remember:</b> characteristic = 8, objective = 9.</p>",
)


# ======================================================================
# ESG-PRISER (forelesning 9)
# ======================================================================

# ---------------------------------------------------------------- korte flervalg

statisk(
    "esg-k15", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Schoenmaker and Schramade's value drivers in an ESG-adjusted DCF.",
        "Each material ESG issue should land in one specific line of the valuation: sales growth, margins, "
        "investment or the discount rate.",
        "<p>Ask what kind of spending developing a new technology is.</p>",
    ),
    q="<p>In an ESG-adjusted DCF, investing to develop better electric batteries mainly raises:</p>",
    alternativer=[
        R("Capital expenditures"),
        F("The cost of capital", "The cost of capital is the discount rate. Spending on new technology is a cash "
          "outflow."),
        F("The dividend payout", "Dividend payout is not one of the four value drivers."),
        F("Tax payments", "In the lecture's example, higher taxes came from tax avoidance, a governance issue."),
    ],
    kort="<p><b>Capital expenditures.</b> Developing better batteries is investment spending.</p>",
    full="<p>Schoenmaker and Schramade's value drivers are sales growth, margins, capital expenditures and the cost of "
         "capital. The lecture's DCF example corrects three lines: revenues (litigation, then better products), taxes "
         "(tax avoidance) and capex (better electric batteries). The ESG-adjusted value was lower than the "
         "unadjusted one. Integration means each issue lands in a specific line. Lecture 9.</p>"
         "<p><b>Remember:</b> new technology spending is capex.</p>",
)

statisk(
    "esg-k16", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Pástor, Stambaugh and Taylor, «Dissecting green returns».",
        "Realised return is expected return plus a surprise. The paper asks which of the two explains green "
        "stocks beating brown.",
        "<p>Recall what the authors purged from the realised returns and what was left.</p>",
    ),
    q="<p>According to Pástor, Stambaugh and Taylor (2022), green stocks outperformed brown in recent years mainly "
      "because:</p>",
    alternativer=[
        R("Climate concerns strengthened unexpectedly"),
        F("Green stocks carry more systematic risk", "The paper argues green assets are a better hedge, so safer."),
        F("Brown firms paid out less in dividends", "Dividend policy is not the paper's explanation."),
        F("Green stocks earn a permanent risk premium", "Green assets should have lower expected returns, not a "
          "premium."),
    ],
    kort="<p><b>Unexpected stronger climate concerns.</b> Without those shocks, green-minus-brown is essentially "
         "flat.</p>",
    full="<p>The green-minus-brown portfolio had a high cumulative realised return and a Sharpe ratio above the stock "
         "market's in the same bull market. After purging unanticipated shocks to climate concerns, the "
         "counterfactual performance is essentially flat. Green outperformed because demand shifted unexpectedly in "
         "the green direction, not because green has a higher expected return. Lecture 9.</p>"
         "<p><b>Remember:</b> high realised returns came from a surprise.</p>",
)

statisk(
    "esg-k17", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The CAPM and the security market line (SML).",
        "An asset whose expected return is too low for its beta lies off the SML. Prices adjust until expected "
        "return matches the risk again.",
        "<p>Ask what must happen to the price for the expected return to rise.</p>",
    ),
    q="<p>In the CAPM, an overpriced asset moves back to the security market line because:</p>",
    alternativer=[
        R("Its price falls, so its expected return rises"),
        F("Its price rises, so its expected return falls", "That moves an overpriced asset further from the line."),
        F("Its beta rises to match its return", "Beta measures risk exposure. The adjustment comes through the "
          "price."),
        F("The risk-free rate falls", "The risk-free rate is common to all assets and does not fix one mispricing."),
    ],
    kort="<p><b>The price falls.</b> A lower price raises the expected return until it fits the beta again.</p>",
    full="<p>The CAPM gives expected return as Rf + β(E(Rm) − Rf), the SML. An asset whose expected return is too low "
         "for its risk is overpriced (α &lt; 0). Its price falls, which raises its expected return back to the SML. "
         "Note that the slide's formula has the sign of α the wrong way; read α &lt; 0 as overpriced. Lectures 8 "
         "and 9.</p>"
         "<p><b>Remember:</b> overpriced, price falls, expected return rises.</p>",
)

statisk(
    "esg-k18", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The symbols in the arbitrage pricing theory (APT).",
        "Expected return is the risk-free rate plus, for each factor, a sensitivity times a premium.",
        "<p>Separate the asset's sensitivity from the reward for bearing the factor.</p>",
    ),
    q="<p>In the APT, λ stands for:</p>",
    alternativer=[
        R("The premium on a systematic risk factor"),
        F("The asset's sensitivity to a factor", "The sensitivity is β, not λ."),
        F("The risk-free rate", "The risk-free rate is Rf, the starting point of the formula."),
        F("The asset's firm-specific risk", "Firm-specific risk can be diversified away and earns no premium."),
    ],
    kort="<p><b>The factor premium.</b> Expected return is Rf plus β times λ for each systematic factor.</p>",
    full="<p>The APT generalises the CAPM to several systematic risk factors. For each factor, β is the asset's "
         "sensitivity («Sensitivity» on the slide) and λ is the factor's premium. Only undiversifiable risk earns a "
         "premium. The Fama-French models are examples. Lecture 9.</p>"
         "<p><b>Remember:</b> β is exposure, λ is the price of the risk.</p>",
)

statisk(
    "esg-k19", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Research Affiliates' tests for whether something is a factor.",
        "There are three tests. Two are about robustness. The third is about where the factor comes from.",
        "<p>Recall the test that is not about robustness.</p>",
    ),
    q="<p>Besides robustness across definitions and geographies, Research Affiliates require that a factor be:</p>",
    alternativer=[
        R("Grounded in a long and deep academic literature"),
        F("Approved by financial regulators in major markets", "Regulatory approval is not one of the three tests."),
        F("Used by most ESG funds around the world", "Popularity is not one of the three tests."),
        F("Positive in every single year of the sample", "The tests are about robustness and grounding, not a premium every year."),
    ],
    kort="<p><b>Grounded in a long and deep academic literature.</b> ESG does not clearly pass the tests.</p>",
    full="<p>Research Affiliates set three tests: a factor should be grounded in a long and deep academic literature, "
         "robust across definitions and robust across geographies. For ESG there is little agreement: some studies "
         "find it adds to returns, others that it detracts, with no agreed risk-based or behavioural explanation. "
         "The debate is still open. Lecture 9.</p>"
         "<p><b>Remember:</b> literature, definitions, geographies.</p>",
)

statisk(
    "esg-k20", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Cohen, Gurun and Nguyen, «The ESG-Innovation Disconnect».",
        "The paper looks at which firms produce green patents and what that means for one common ESG strategy.",
        "<p>Ask which strategy would cut capital from the firms the paper highlights.</p>",
    ),
    q="<p>The findings of Cohen, Gurun and Nguyen (2020) question:</p>",
    alternativer=[
        R("Blanket exclusion of energy firms"),
        F("Engagement with energy firms", "Engagement keeps capital and influence in the firms, which fits the "
          "findings."),
        F("The use of the CAPM", "The paper is about green innovation, not about asset pricing models."),
        F("Mandatory CSRD reporting", "The paper says nothing about the CSRD."),
    ],
    kort="<p><b>Blanket exclusion.</b> Oil, gas and energy firms are key green innovators, so excluding them may cut "
         "capital from green innovation.</p>",
    full="<p>Cohen, Gurun and Nguyen (2020) find that oil, gas and energy firms, with low ESG scores and often excluded "
         "from ESG funds, produce more and higher-quality green patents. Lecture 9 uses this under «Divestment: does "
         "it work?»: blanket exclusion may punish the firms doing the most green innovation. It sits next to the "
         "washing machine of Gollier and Pouget.</p>"
         "<p><b>Remember:</b> brown firms can be green innovators.</p>",
)

statisk(
    "esg-k21", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Which ESG methods suit which type of equity investor.",
        "Schoenmaker and Schramade rate six methods for three investor types. Only screening can run on scores; the "
        "rest needs fundamental analysis.",
        "<p>Ask which investor type does fundamental analysis anyway.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's table, which type of equity investor can use all six ESG methods?</p>",
    alternativer=[
        R("Fundamental investors"),
        F("Quant investors", "Quant investors rate very low on impact investing and ESG integration."),
        F("Passive investors", "Passive investors are essentially limited to screening."),
        F("High-frequency traders", "High-frequency traders are not one of the three types in the table."),
    ],
    kort="<p><b>Fundamental investors.</b> They rate high on every method; passive investors are limited to "
         "screening.</p>",
    full="<p>Public equity investors come in three types: fundamental (business fundamentals), quant (quantitative "
         "factors) and passive (an index). Fundamental investors rate high on all six methods. Quant investors rate "
         "medium on screening and very low on impact and integration. Passive investors rate low or not at all on "
         "everything but screening, which can run on scores. Lecture 9.</p>"
         "<p><b>Remember:</b> fundamental can do all; passive can only screen.</p>",
)

statisk(
    "esg-k22", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Amel-Zadeh and Serafeim on how investors use ESG information.",
        "Their respondents were institutional investors, which shaped which strategy came out on top.",
        "<p>Recall which strategy large institutional investors can use through their voting rights.</p>",
    ),
    q="<p>In Amel-Zadeh and Serafeim (2018), which ESG strategy did the investors use most?</p>",
    alternativer=[
        R("Engagement"),
        F("Impact investing", "Impact investing was not near the top."),
        F("Negative screening", "Negative screening came after engagement and full integration."),
        F("Thematic investment", "Thematic investment came after engagement, integration and screening."),
    ],
    kort="<p><b>Engagement.</b> It ranked first, partly because the respondents were institutional investors.</p>",
    full="<p>Engagement was the most used strategy, then full integration into stock valuation, negative screening "
         "and thematic investment; some respondents did not use ESG information at all. The lecturer said engagement "
         "ranked high partly because the study was addressed to institutional investors. Lecture 9.</p>"
         "<p><b>Remember:</b> institutional respondents, so engagement on top.</p>",
)

statisk(
    "esg-k23", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "The method behind the Amel-Zadeh and Serafeim study.",
        "The lecture's studies use different methods: fund flows, patents, a theoretical model and one other.",
        "<p>Recall the title: why and how investors use ESG information, with evidence from what?</p>",
    ),
    q="<p>Amel-Zadeh and Serafeim (2018) gather their evidence on why and how investors use ESG information "
      "from:</p>",
    alternativer=[
        R("A global survey of investors"),
        F("Fund flows after a rating launch", "Fund flows after Morningstar ratings is Hartzmark and Sussman (2019)."),
        F("Green patent filings", "Green patents are Cohen, Gurun and Nguyen (2020)."),
        F("A purely theoretical model", "The theory paper in lecture 9 is the washing machine of Gollier and Pouget."),
    ],
    kort="<p><b>A global survey.</b> «Evidence from a global survey», in the Financial Analysts Journal.</p>",
    full="<p>Amel-Zadeh and Serafeim (2018), «Why and how investors use ESG information: Evidence from a global "
         "survey», ask investors whether and how they use ESG information. Lecture 8 uses it for the share that "
         "considers ESG information; lecture 9 for the strategies used and which methods respondents expected to "
         "matter in five years.</p>"
         "<p><b>Remember:</b> Amel-Zadeh and Serafeim = survey.</p>",
)

statisk(
    "esg-k24", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The list of ESG strategies on the lecture 9 slide.",
        "Thematic investing adjusts exposure to pre-defined ESG criteria and has three variants under it.",
        "<p>Ask which alternative adjusts exposure rather than excluding, engaging or measuring impact.</p>",
    ),
    q="<p>Which of these is a variant of thematic investing?</p>",
    alternativer=[
        R("Overlay or portfolio tilt"),
        F("Best-in-class screening", "Best-in-class is listed under screening, next to negative screening."),
        F("Active ownership", "Active ownership is listed as engagement, a strategy of its own."),
        F("Impact investing", "Impact investing is listed on its own: ESG value creation and its measurement."),
    ],
    kort="<p><b>Overlay or portfolio tilt.</b> With risk factor investing, it sits under thematic investing.</p>",
    full="<p>The lecture 9 slide: screening (negative or best-in-class); thematic investing, which adjusts exposure to "
         "pre-defined ESG criteria (thematic investing, overlay or portfolio tilt, risk factor or risk premium "
         "investing); ESG integration; engagement or active ownership; and impact investing. The lecturer said "
         "tilting is very similar to thematic investing but with less of the active touch.</p>"
         "<p><b>Remember:</b> tilt sits under thematic.</p>",
)

statisk(
    "esg-k25", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Shareholder proposals as an engagement tool in lecture 9.",
        "Large institutional investors can pressure firms through proxy fights, shareholder proposals and votes. "
        "The lecturer added a warning about US proposal votes.",
        "<p>Ask whether a winning vote forces the managers to act.</p>",
    ),
    q="<p>In the US, a shareholder proposal that wins a majority of the votes is:</p>",
    alternativer=[
        R("Not binding on the managers"),
        F("Binding on the managers", "The lecturer warned that US proposal votes do not force managers to act."),
        F("Automatically turned into law", "A shareholder vote is not legislation."),
        F("Sent to the regulator for approval", "Nothing in the lecture says the regulator must approve the result."),
    ],
    kort="<p><b>Not binding.</b> Even above the majority threshold, managers are not required to act on it.</p>",
    full="<p>In lecture 9 the lecturer recapped stewardship (engagement or active ownership): large institutional "
         "investors can pressure firms through proxy fights, shareholder proposals and votes. But in the US, "
         "shareholder proposal votes are not binding: even if they pass the majority threshold, managers are not "
         "required to act. That is one reason escalation and the threat of exit matter.</p>"
         "<p><b>Remember:</b> a winning US proposal is advice, not an order.</p>",
)

statisk(
    "esg-k26", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The names of the ESG strategies on the lecture 9 slide.",
        "The slide lists screening, thematic investing, ESG integration, one strategy about working with companies "
        "and impact investing.",
        "<p>Find the other name for the strategy where investors use their rights to change companies.</p>",
    ),
    q="<p>Among ESG strategies, engagement is also known as:</p>",
    alternativer=[
        R("Active ownership"),
        F("Exclusionary screening", "Screening decides which firms meet pre-defined criteria, without working with "
          "them."),
        F("Portfolio tilt", "Portfolio tilt is listed as a variant of thematic investing."),
        F("Risk factor investing", "Risk factor investing is listed as a variant of thematic investing."),
    ],
    kort="<p><b>Active ownership.</b> Engagement or active ownership: engage with companies to improve ESG "
         "performance.</p>",
    full="<p>The lecture 9 slide lists screening (negative or best-in-class), thematic investing (with overlay or "
         "portfolio tilt and risk factor investing), ESG integration, engagement or active ownership (engage with "
         "companies to improve ESG performance) and impact investing. Lecture 8 calls the same strategy stewardship. "
         "In the Amel-Zadeh and Serafeim survey it was the most used.</p>"
         "<p><b>Remember:</b> engagement = active ownership = stewardship.</p>",
)

# ---------------------------------------------------------------- ja/nei

janei(
    "esg-j07", tema="esg-priser",
    q="<p>Do stranded assets work through the cost of capital channel?</p>",
    ja=False,
    felle="<p>Stranded assets are written-off assets, which hit what the firm will earn, not the discount rate.</p>",
    kort="<p><b>No.</b> Stranded assets are in the cash flow channel, with revenues, costs and capital "
         "expenditures.</p>",
    full="<p>Lecture 9 shows two channels from ESG to firm value. The cash flow channel: revenues, costs (including "
         "litigation), capital expenditures and stranded assets. The cost of capital channel: the discount rate. "
         "When a question names only one channel, the lecturer's own sample answer was the cash flow channel.</p>"
         "<p><b>Remember:</b> stranded assets hit cash flows.</p>",
    hjelp=hjelp3("The two channels from ESG to firm value.",
                 "One channel runs through the lines of the cash-flow forecast, the other through the discount rate.",
                 "<p>Ask whether a written-off asset changes future cash flows or the rate used to discount them.</p>"),
)

janei(
    "esg-j08", tema="esg-priser",
    q="<p>According to Schoenmaker and Schramade's table, does ESG integration suit a passive investor?</p>",
    ja=False,
    felle="<p>ESG integration needs fundamental analysis of each firm, which a passive investor does not do.</p>",
    kort="<p><b>No.</b> The table rates ESG integration «not at all» for passive investors.</p>",
    full="<p>Only screening can run on scores, so it suits passive investors to a degree. Thematic investing, active "
         "ownership, impact investing and ESG integration need fundamental analysis. ESG integration is rated high "
         "for fundamental investors, very low for quant and not at all for passive. Lecture 9.</p>"
         "<p><b>Remember:</b> integration needs fundamentals.</p>",
    hjelp=hjelp3("Which ESG methods suit which investor type.",
                 "Some methods can run on scores; others need fundamental analysis of each firm.",
                 "<p>Ask what ESG integration requires and whether a passive investor does it.</p>"),
)

janei(
    "esg-j09", tema="esg-priser",
    q="<p>Does Gollier and Pouget's washing machine need a long horizon and a credible pro-social orientation to "
      "work?</p>",
    ja=True,
    felle="<p>Turning a polluter into a responsible firm takes time and credibility. The model builds that in.</p>",
    kort="<p><b>Yes.</b> The activist must stay long enough and be believed for the repricing to happen.</p>",
    full="<p>Gollier and Pouget (2014): a large activist investor can earn positive abnormal returns by buying "
         "non-responsible companies and turning them into responsible ones. It works only with a long horizon and a "
         "credible pro-social orientation. It is a theory paper, with no large empirical sample behind it. "
         "Lecture 9.</p>"
         "<p><b>Remember:</b> washing takes time and credibility.</p>",
    hjelp=hjelp3("The conditions behind the washing machine result.",
                 "The activist buys polluters, changes them and earns the repricing.",
                 "<p>Ask what the activist needs for the change and the repricing to happen.</p>"),
)

janei(
    "esg-j10", tema="esg-priser",
    q="<p>Is the cost of capital one of the four value drivers in Schoenmaker and Schramade's equity valuation?</p>",
    ja=True,
    felle="<p>The four value drivers include the discount rate as well as three cash-flow drivers.</p>",
    kort="<p><b>Yes.</b> The four are sales growth, margins, capital expenditures and the cost of capital.</p>",
    full="<p>Schoenmaker and Schramade's value drivers are sales growth, margins, capital expenditures and the cost of "
         "capital. ESG integration asks which driver each material issue moves. Dividend payout is not one of "
         "them. Lecture 9.</p>"
         "<p><b>Remember:</b> growth, margins, capex, cost of capital.</p>",
    hjelp=hjelp3("The value drivers in Schoenmaker and Schramade's valuation.",
                 "There are four drivers: three move the cash flows and one moves the discounting.",
                 "<p>List the four and check the question against them.</p>"),
)

# ---------------------------------------------------------------- del III-stil

statisk(
    "esg-d01", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "How an ESG issue reaches firm value.",
        "The cash flow channel runs through revenues, costs, capital expenditures and one more item. Other "
        "alternatives belong to asset pricing.",
        "<p>Ask what happens to a plant that must close years before the end of its life.</p>",
    ),
    q="<p>New climate rules force a utility to close its coal plants years early and write them off. This hits firm value mainly through:</p>",
    alternativer=[
        R("Stranded assets"),
        F("A taste premium", "A taste premium is about investors' green preferences, not about the firm's assets."),
        F("A lower market beta", "Beta measures exposure to market risk, not a write-off."),
        F("A higher risk-free rate", "The risk-free rate is common to all assets and not driven by one firm's rules."),
    ],
    kort="<p><b>Stranded assets.</b> Assets written off early cut future cash flows, part of the cash flow "
         "channel.</p>",
    full="<p>Lecture 9's cash flow channel lists revenues, costs (including litigation), capital expenditures and "
         "stranded assets. Coal plants closed early by regulation become stranded: they no longer produce the cash "
         "flows they were valued for. Lecture 8 also mentions fossil fuel stranded assets as a reason for negative "
         "screening.</p>"
         "<p><b>Remember:</b> stranded assets are a cash-flow hit.</p>",
)

statisk(
    "esg-d02", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "The two reasons green assets should have lower expected returns in Pástor, Stambaugh and Taylor.",
        "One reason comes from what investors like. The other comes from what the asset does when climate risk "
        "hits.",
        "<p>Check the direction of the return effect and the source of each premium in every statement.</p>",
    ),
    q="<p>Which statement correctly distinguishes the taste premium from the risk premium in Pástor, Stambaugh and "
      "Taylor (2022)?</p>",
    alternativer=[
        R("Taste comes from green preferences, risk from hedging climate risk"),
        F("Taste gives green assets higher expected returns", "Higher demand raises prices and lowers expected "
          "returns."),
        F("Risk premium means green assets are riskier", "Green assets are a better hedge against climate risk, so "
          "safer."),
        F("Taste applies to brown assets, risk to green", "Both reasons apply to green assets."),
    ],
    kort="<p><b>Taste is preference, risk is hedging.</b> Both give green assets lower expected returns.</p>",
    full="<p>Taste premium: investors have green tastes, so higher demand for green assets raises their prices and "
         "lowers their returns. Risk premium: greener assets are a better hedge against climate risk, so they are "
         "safer and earn less. Both point to lower expected returns for green. Realised returns can still be higher "
         "when demand shifts unexpectedly in the green direction. Lecture 9.</p>"
         "<p><b>Remember:</b> two reasons, one direction: green expects less.</p>",
)

statisk(
    "esg-d03", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Schoenmaker and Schramade's four investor objectives.",
        "The objectives differ in what is maximised and what enters as a constraint: financial value, "
        "social-environmental value or a sum of the two.",
        "<p>Write the investor's objective in symbols, then match it to a strategy.</p>",
    ),
    q="<p>An investor adds financial value and social-environmental value into one sum and maximises it, with "
      "neither part set as a constraint. In Schoenmaker and Schramade's framework, which strategy fits?</p>",
    alternativer=[
        R("ESG integration"),
        F("Exclusionary screening", "Screening maximises financial value subject to a minimum social-environmental "
          "value."),
        F("Impact investing", "Impact investing maximises social-environmental value subject to a minimum financial "
          "value."),
        F("Risk/return optimisation", "Risk/return optimisation maximises financial value alone."),
    ],
    kort="<p><b>ESG integration.</b> Max IV = FV + SEV, which is SF 2.0.</p>",
    full="<p>The four objectives: Max FV (risk/return optimisation, finance as usual); Max FV subject to a minimum SEV "
         "(exclusionary screening, SF 1.0); Max IV = FV + SEV (ESG integration, SF 2.0); Max SEV subject to a minimum "
         "FV (impact investing, SF 3.0). Down the ladder, social and environmental value moves from a constraint to "
         "an equal term to the goal. Lecture 9.</p>"
         "<p><b>Remember:</b> one sum with no constraint = integration.</p>",
)

statisk(
    "esg-d04", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Gollier and Pouget (2014): two ways responsible investors can change firms.",
        "One way is to avoid polluters. The other is to own them and push for change.",
        "<p>Check what the investor does with the polluter's shares in each statement.</p>",
    ),
    q="<p>Which statement correctly distinguishes Gollier and Pouget's washing machine from voting with your "
      "feet?</p>",
    alternativer=[
        R("In the washing machine, activists buy polluters and make them responsible"),
        F("In the washing machine, activists sell polluters to raise their cost of capital", "Selling to raise the "
          "cost of capital is voting with your feet."),
        F("The washing machine rests on a large empirical sample", "It is a pure theory paper with no empirical "
          "evidence."),
        F("Voting with your feet needs a long horizon to pay", "The long horizon is a condition for the washing "
          "machine."),
    ],
    kort="<p><b>Buy and clean.</b> Voting with your feet avoids polluters; the washing machine owns and changes "
         "them.</p>",
    full="<p>Voting with your feet: responsible investors avoid polluters, which raises the polluters' cost of "
         "capital. The washing machine: a large activist investor buys non-responsible companies and turns them "
         "responsible, earning positive abnormal returns as the discount disappears. It needs a long horizon and a "
         "credible pro-social orientation. It is a theory paper. Lecture 9.</p>"
         "<p><b>Remember:</b> exit avoids the dirt; the washing machine cleans it.</p>",
)

statisk(
    "esg-d05", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Two ways ESG could affect stock prices in lecture 9.",
        "Under risk, better-ESG stocks differ in their exposure to systematic risk. Under mispricing, they are "
        "priced wrongly given their risk.",
        "<p>Ask which statement is about alpha rather than beta or factors.</p>",
    ),
    q="<p>ESG can affect stock prices through risk or through mispricing. Which question is about mispricing?</p>",
    alternativer=[
        R("Are better-ESG stocks underpriced, with positive alpha?"),
        F("Do better-ESG stocks have lower market risk?", "Lower market risk is about beta, which is the risk "
          "question."),
        F("Is ESG a separate systematic risk factor?", "A systematic factor is also part of the risk question."),
        F("Do ESG raters disagree more with more information?", "Rater disagreement is lecture 7, not a pricing "
          "channel."),
    ],
    kort="<p><b>Underpriced with positive alpha.</b> Mispricing is about alpha; risk is about beta and factors.</p>",
    full="<p>Lecture 9 splits the question. Risk: are better-ESG stocks less risky, for example less market risk, or is "
         "ESG a separate systematic risk factor? Mispricing: are better-ESG stocks overpriced (α &lt; 0) or "
         "underpriced (α &gt; 0)? The shared challenge is how to measure ESG. The evidence on ESG as a factor is "
         "mixed.</p>"
         "<p><b>Remember:</b> beta and factors = risk; alpha = mispricing.</p>",
)

statisk(
    "esg-d06", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Which ESG methods suit which type of equity investor.",
        "Schoenmaker and Schramade rate six methods for fundamental, quant and passive investors. Screening can run "
        "on scores; the rest needs fundamental analysis to some degree.",
        "<p>Ask which method needs the most firm-by-firm analysis that a quant model cannot do.</p>",
    ),
    q="<p>A quant fund chooses stocks only on quantitative factors. In Schoenmaker and Schramade's table, which of "
      "these ESG methods suits it worst?</p>",
    alternativer=[
        R("Impact investing"),
        F("Exclusionary screening", "Screening can run on scores, so it rates medium to high for quant investors."),
        F("Best-in-class screening", "Best-in-class can run on scores to a degree and rates medium for quant "
          "investors."),
        F("Thematic investing", "Thematic investing rates medium for quant investors."),
    ],
    kort="<p><b>Impact investing.</b> It needs fundamental analysis and rates very low for quant investors.</p>",
    full="<p>The table rates methods for fundamental, quant and passive investors. For quant investors: exclusionary "
         "screening medium to high, best-in-class medium, thematic investing medium, active ownership low, impact "
         "investing and ESG integration very low. Methods that need fundamental analysis of each firm fit a model "
         "built on quantitative factors poorly. Lecture 9.</p>"
         "<p><b>Remember:</b> quant can screen; it cannot do impact or integration well.</p>",
)

statisk(
    "esg-d07", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Portfolio tilting and thematic investing compared.",
        "The lecturer called the two very similar. She separated them by how much active touch each has.",
        "<p>Check which statement gets the direction of activeness right without overstating it.</p>",
    ),
    q="<p>Which statement correctly distinguishes portfolio tilting from thematic investing?</p>",
    alternativer=[
        R("Tilting is similar but has less of the active touch"),
        F("Tilting requires deep engagement with management at each company", "Deep engagement is stewardship. Tilting is towards "
          "the passive side."),
        F("Thematic investing never uses an underlying index to track", "Thematic funds typically track an index and adjust "
          "weights."),
        F("Tilting is the most active ESG strategy", "Impact investing is the most active. Tilting is on the passive "
          "side."),
    ],
    kort="<p><b>Tilting has less of the active touch.</b> Thematic investing gives more power to adjust weights.</p>",
    full="<p>Lecture 9 lists overlay or portfolio tilt and risk factor investing as variants of thematic investing, "
         "which adjusts exposure to pre-defined ESG criteria. The lecturer said thematic investing gives you more "
         "power to adjust the weights, while tilting is very similar but has less of the active touch. In the "
         "survey on the next five years, tilting sat on the passive side and was not expected to become very "
         "important.</p>"
         "<p><b>Remember:</b> tilting is thematic with a lighter hand.</p>",
)

statisk(
    "esg-d08", tema="esg-priser", type="tolkning",
    hjelp=hjelp3(
        "Identifying a passive ESG strategy from a fund description.",
        "Screening removes or admits firms. Stewardship engages. Impact investing measures impact. One strategy only "
        "shifts weights.",
        "<p>Check whether any firm is removed, engaged with or measured, then name what is left.</p>",
    ),
    q="<p>A passive fund keeps every stock in its index but shifts the weights slightly towards firms with lower "
      "emissions. It neither engages nor measures impact. This is best described as:</p>",
    alternativer=[
        R("Portfolio tilting"),
        F("Negative screening", "No firm is excluded: the fund keeps every stock in the index."),
        F("Stewardship", "The fund does not engage, so there is no use of investor rights."),
        F("Impact investing", "The fund does not measure impact."),
    ],
    kort="<p><b>Portfolio tilting.</b> A slight shift of weights within the index, with little active touch.</p>",
    full="<p>Portfolio tilting (overlay) keeps the index but tilts weights towards a pre-defined ESG criterion, here "
         "low emissions. Lecture 9 lists it as a variant of thematic investing with less of the active touch. It "
         "removes no firm, unlike negative screening. It does not engage, unlike stewardship. It measures no impact, "
         "unlike impact investing.</p>"
         "<p><b>Remember:</b> keep everything, shift the weights: tilting.</p>",
)
