# -*- coding: utf-8 -*-
"""Eksamensstil FIE459, pakke C: korte spørsmål etter foreleserens eksempler.
   Temaene rapportering (k7), investering (k8) og esg-priser (k9).
   Spesifikasjon: docs/fie459-eksempelstil-spek.md."""
from trening_lib import *  # noqa: F401,F403


# ======================================================================
# RAPPORTERING (forelesning 7)
# ======================================================================

statisk(
    "rep-k01", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The voluntary reporting frameworks and the reader each one writes for.",
        "Ask who the report is for. Investor-focused frameworks ask how sustainability affects the firm. "
        "Stakeholder-focused frameworks ask how the firm affects people and planet.",
        "<p>Sort the four names by reader first. Three of them write for investors.</p>",
    ),
    q="<p>Which reporting framework uses impact materiality and addresses all stakeholders?</p>",
    alternativer=[
        R("GRI"),
        F("TCFD", "TCFD covers climate-related risks and opportunities for investors and uses financial materiality."),
        F("ISSB", "The ISSB writes investor-focused standards under IFRS and uses financial materiality."),
        F("SASB", "SASB looks at issues that affect the firm's financial performance, the investor lens."),
    ],
    kort="<p><b>GRI.</b> The Global Reporting Initiative covers the firm's impacts on the economy, environment "
         "and people, for all stakeholders.</p>",
    full="<p>Every framework first answers one question: who is the reader? If it is investors, the framework "
         "asks how sustainability issues affect the firm's cash flows and risk. That is financial materiality "
         "(outside-in), used by SASB, ISSB and TCFD. If the reader is all stakeholders, the framework asks how "
         "the firm affects people and planet. That is impact materiality (inside-out), used by GRI. The EU's "
         "CSRD asks for both lenses at once, which is double materiality. This is from lecture 7.</p>"
         "<p><b>Remember:</b> GRI is impact, SASB, ISSB and TCFD are financial, CSRD is double.</p>",
)

statisk(
    "rep-k02", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The six capitals and the framework they come from.",
        "The six capitals are financial, manufactured, intellectual, human, natural and a sixth on relationships. "
        "One framework uses them to show how a firm creates value in one report.",
        "<p>Look for the framework that links financial and sustainability information in a single report.</p>",
    ),
    q="<p>The six capitals belong to which reporting framework?</p>",
    alternativer=[
        R("Integrated Reporting (&lt;IR&gt;)"),
        F("Global Reporting Initiative (GRI)", "GRI reports impacts topic by topic, for example GRI 305 on emissions."),
        F("TCFD", "TCFD is built on four pillars for climate-related disclosure, not on capitals."),
        F("Carbon Disclosure Project (CDP)", "CDP collects data on emissions, water, forests and supply chains "
          "through an online platform."),
    ],
    kort="<p><b>Integrated Reporting.</b> &lt;IR&gt; shows how the firm creates value using six capitals in one "
         "report.</p>",
    full="<p>Integrated Reporting widens the view from the two capitals firms usually report on, financial and "
         "manufactured, to six. The four added ones are intellectual, human and natural capital plus social and relationship "
         "capital. The idea is one report that links financial and sustainability information. Do not confuse it "
         "with GRI, which reports impacts topic by topic, or with the TCFD, which has four pillars for climate "
         "disclosure. This is from lecture 7.</p>"
         "<p><b>Remember:</b> six capitals means &lt;IR&gt;, four pillars means TCFD.</p>",
)

statisk(
    "rep-k03", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The list of the six capitals in Integrated Reporting.",
        "Firms usually report on two capitals. &lt;IR&gt; adds four more that cover knowledge, people, "
        "relationships and the environment.",
        "<p>Go through the list of six and tick off each alternative. One is not on it.</p>",
    ),
    q="<p>Which of these is not one of the six capitals in &lt;IR&gt;?</p>",
    alternativer=[
        R("Political capital"),
        F("Natural capital", "Natural capital is on the list: renewable and non-renewable environmental resources."),
        F("Intellectual capital", "Intellectual capital is on the list: patents, software, systems and procedures."),
        F("Manufactured capital", "Manufactured capital is on the list: buildings, equipment and infrastructure."),
    ],
    kort="<p><b>Political capital.</b> The six are financial, manufactured, intellectual, human and natural capital plus social "
         "and relationship capital.</p>",
    full="<p>The six capitals in Integrated Reporting are financial (funds available to the firm), manufactured "
         "(physical objects used in production), intellectual (knowledge-based intangibles), human (people's "
         "competencies and motivation), social and relationship (relationships with communities and stakeholders) "
         "and natural (environmental resources and processes). Political capital is not among them. The closest "
         "real one is social and relationship capital. This is from lecture 7.</p>"
         "<p><b>Remember:</b> financial, manufactured, intellectual, human, social and relationship, natural.</p>",
)

statisk(
    "rep-k04", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The four pillars of the TCFD and what goes under each.",
        "The TCFD asks for disclosure on four areas: governance, strategy, risk management plus metrics and targets. "
        "Each pillar answers a different question about climate-related risks and opportunities.",
        "<p>Ask which pillar is about who oversees the issue, not about plans, processes or numbers.</p>",
    ),
    q="<p>In the TCFD, the board's oversight of climate-related risks and opportunities is disclosed under:</p>",
    alternativer=[
        R("Governance"),
        F("Strategy", "Strategy covers the impact on the business and financial planning and the resilience "
          "under climate scenarios."),
        F("Risk management", "Risk management covers how climate risks are identified, assessed and managed."),
        F("Metrics and targets", "Metrics and targets covers the numbers, such as Scope 1, 2 and 3 emissions."),
    ],
    kort="<p><b>Governance.</b> This pillar covers the board's oversight and management's role.</p>",
    full="<p>The Task Force on Climate-related Financial Disclosures (2017) has four pillars. Governance: the "
         "board's oversight and management's role. Strategy: the actual and potential impact on the business, "
         "strategy and financial planning and resilience under climate scenarios. Risk management: how climate "
         "risks are identified, assessed and managed. Metrics and targets: the metrics used, Scope 1, 2 and if "
         "appropriate 3 emissions and targets. Note that the lecture 7 slides misspell the name as «TFCD».</p>"
         "<p><b>Remember:</b> board and management means governance.</p>",
)

statisk(
    "rep-k05", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "Where TCFD disclosures are published, compared with CDP.",
        "TCFD treats climate information the way companies treat the materiality of other financial information. "
        "CDP uses a different channel of its own.",
        "<p>Ask where an investor would normally look for material financial information about a firm.</p>",
    ),
    q="<p>TCFD disclosures are meant to appear in:</p>",
    alternativer=[
        R("Annual financial filings"),
        F("CDP's online reporting platform", "The online platform is how the Carbon Disclosure Project collects data."),
        F("A stand-alone impact report", "A separate impact report fits the stakeholder lens, not TCFD's investor lens."),
        F("The fund's SFDR prospectus", "SFDR applies to asset managers and their funds, not to company climate "
          "disclosure."),
    ],
    kort="<p><b>Annual financial filings.</b> TCFD places climate disclosure in the annual report, in line with "
         "other material information.</p>",
    full="<p>The TCFD covers climate-related risks and opportunities and their governance. Its readers are "
         "investors and companies and its materiality is «consistent with how companies determine the "
         "materiality of other information». That is why the disclosures belong in annual financial filings, "
         "for example the annual report. CDP is aligned with TCFD but collects its data on emissions, water, "
         "forests and supply chains through its own online platform. This is from lecture 7.</p>"
         "<p><b>Remember:</b> TCFD in the annual filings, CDP on the online platform.</p>",
)

statisk(
    "rep-k06", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "Who discloses through CDP compared with TCFD.",
        "TCFD is aimed at investors and companies. CDP has a wider group of users and reporters.",
        "<p>Look for the group that is neither an investor nor a company.</p>",
    ),
    q="<p>Unlike the TCFD, the CDP also covers:</p>",
    alternativer=[
        R("Cities, states and regions"),
        F("ESG rating agencies", "Rating agencies use disclosed data. The lecture does not list them as CDP reporters."),
        F("Audit firms", "Auditors assure reports. They are not a group the lecture lists for CDP."),
        F("Central banks", "Central banks are not on the lecture's list for either framework."),
    ],
    kort="<p><b>Cities, states and regions.</b> TCFD is for investors and companies. CDP adds cities, states "
         "and regions.</p>",
    full="<p>The lecture 7 overview gives the audience of each framework. For TCFD it is investors and companies. "
         "For the Carbon Disclosure Project it is investors, companies, cities, states and regions. CDP covers "
         "GHG emissions, water, forests and supply chains, it is aligned with TCFD and it collects the data "
         "through its own online reporting platform. So the two differ in who reports and where, not in whether "
         "climate matters.</p>"
         "<p><b>Remember:</b> CDP is carbon, water and forests, also for cities, states and regions.</p>",
)

statisk(
    "rep-k07", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The first of the three tests in the EU Taxonomy.",
        "An activity is taxonomy-aligned only if it passes three tests: substantial contribution, do no "
        "significant harm and minimum safeguards. There are six environmental objectives.",
        "<p>Separate the contribution test from the harm test. They apply to different numbers of objectives.</p>",
    ),
    q="<p>Under the EU Taxonomy, an activity must contribute substantially to how many of the six "
      "environmental objectives?</p>",
    alternativer=[
        R("At least one"),
        F("All six", "No activity is asked to contribute to every objective. The harm test covers the rest."),
        F("At least three", "There is no rule about half of the objectives."),
        F("At least two", "There is no rule about two objectives."),
    ],
    kort="<p><b>At least one.</b> The activity must then do no significant harm to any of the other five.</p>",
    full="<p>The EU Taxonomy defines which economic activities count as environmentally sustainable. An activity "
         "is aligned only if it passes three tests. First, a substantial contribution to at least one of six "
         "environmental objectives, such as climate change mitigation or adaptation. Second, do no significant "
         "harm (DNSH) to any of the other five. Third, minimum safeguards. A common trap is to think the "
         "activity must contribute to all six. This is from lecture 7.</p>"
         "<p><b>Remember:</b> contribute to one, harm none, meet the safeguards.</p>",
)

statisk(
    "rep-k08", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The third test of the EU Taxonomy.",
        "The three tests are substantial contribution, do no significant harm and minimum safeguards. "
        "The first two are about the environment. The third is about how the business is conducted.",
        "<p>Look for the alternative about conduct and people, not about environmental measurement.</p>",
    ),
    q="<p>The minimum safeguards in the EU Taxonomy refer to:</p>",
    alternativer=[
        R("OECD Guidelines and UN Guiding Principles on human rights"),
        F("The six environmental objectives", "The objectives are what the contribution and harm tests are measured against."),
        F("Technical screening criteria", "The screening criteria measure contribution and harm per activity and objective."),
        F("The seven TCFD disclosure principles", "Those principles belong to the TCFD, a voluntary climate framework."),
    ],
    kort="<p><b>The OECD Guidelines and the UN Guiding Principles.</b> The third test is about responsible "
         "business conduct and human rights.</p>",
    full="<p>The third Taxonomy test is the minimum safeguards: the OECD Guidelines for Multinational Enterprises "
         "and the UN Guiding Principles on Business and Human Rights. It makes sure an environmentally sound "
         "activity is not carried out in a way that breaks basic standards of conduct. The first two tests, "
         "substantial contribution and do no significant harm, are about the six environmental objectives and "
         "are measured with technical screening criteria. This is from lecture 7.</p>"
         "<p><b>Remember:</b> safeguards are OECD and UN standards, not environmental criteria.</p>",
)

statisk(
    "rep-k09", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The EU's mandatory reporting instruments.",
        "The EU has three instruments: the Taxonomy, a corporate reporting directive and a disclosure "
        "regulation for the financial sector. The corporate directive was replaced by a wider one.",
        "<p>Pick the instrument that sets reporting rules for companies, not for funds or activities.</p>",
    ),
    q="<p>Which directive replaced the Non-Financial Reporting Directive (NFRD)?</p>",
    alternativer=[
        R("CSRD"),
        F("SFDR", "SFDR is the disclosure regulation for asset managers, pension funds and insurers."),
        F("The EU Taxonomy", "The Taxonomy defines which economic activities are environmentally sustainable."),
        F("TCFD", "TCFD is a voluntary climate disclosure framework, not an EU directive."),
    ],
    kort="<p><b>CSRD.</b> The Corporate Sustainability Reporting Directive replaced the NFRD and widened the "
         "scope.</p>",
    full="<p>Lecture 7 lists three EU instruments. The EU Taxonomy defines sustainable activities. The NFRD, "
         "covering about 12,000 companies, was replaced by the Corporate Sustainability Reporting Directive "
         "(CSRD), covering about 50,000. The SFDR sets disclosure rules for asset managers, pension funds and "
         "insurers. The names are easy to mix up: CSRD is for companies, SFDR is for the financial sector. "
         "The Omnibus package of 2025 later narrowed the CSRD scope again.</p>"
         "<p><b>Remember:</b> NFRD became CSRD. SFDR is for funds.</p>",
)

statisk(
    "rep-k10", tema="rapportering", type="begrep",
    hjelp=hjelp3(
        "The standards that companies under the CSRD report by.",
        "The CSRD is the directive. The detailed content sits in a set of European standards with general, "
        "environmental, social and governance parts, built on double materiality.",
        "<p>Three of the names are global or voluntary. One is the EU's own set.</p>",
    ),
    q="<p>Companies under the CSRD report according to the:</p>",
    alternativer=[
        R("ESRS"),
        F("ISSB standards", "The ISSB standards are global and investor-focused, with financial materiality only."),
        F("SASB standards", "SASB is a voluntary investor-focused standard on financially material issues."),
        F("TCFD recommendations", "The TCFD is a voluntary climate framework with four pillars."),
    ],
    kort="<p><b>ESRS.</b> The European Sustainability Reporting Standards are the mandatory standards under "
         "the CSRD.</p>",
    full="<p>CSRD companies report under the European Sustainability Reporting Standards (ESRS). They are based "
         "on double materiality and on the firm's impacts, risks and opportunities (IROs). The PwC guest "
         "lecture showed the structure: general disclosures (ESRS 2), environmental standards such as E1 "
         "Climate change, social standards such as S1 Own workforce and governance (G1 Business conduct), "
         "plus the Taxonomy disclosures. ISSB, SASB and TCFD are investor-focused and not the CSRD's "
         "standards.</p>"
         "<p><b>Remember:</b> CSRD is the directive, ESRS are the standards.</p>",
)

statisk(
    "rep-k11", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "Why ESG ratings from different providers disagree.",
        "The article lists problems with ESG data: companies report inconsistently, the "
        "choice of peers drives rankings and providers disagree a lot.",
        "<p>Ask what gives raters more material to interpret differently.</p>",
    ),
    q="<p>According to Kotsantonis and Serafeim (2019), disagreement among ESG data providers increases with:</p>",
    alternativer=[
        R("The quantity of publicly available information"),
        F("The age of the company", "Company age is not one of the points in the article as the lecture presents it."),
        F("Mandatory auditing of reports", "The lecture presents mandates and auditing as a remedy, not as a "
          "source of disagreement."),
        F("The firm's share price", "The share price is not part of the argument about ESG data."),
    ],
    kort="<p><b>The quantity of public information.</b> More disclosure gives raters more to interpret "
         "differently, so they disagree more.</p>",
    full="<p>The article «Four Things No One Will Tell You About ESG Data» makes these points: companies report "
         "in varied and inconsistent ways, benchmarking (the choice of peers) largely decides a company's "
         "ranking and ESG data providers disagree a lot. The surprising part is that the disagreement "
         "increases with the quantity of publicly available information. So «more disclosure makes ratings "
         "converge» is false. The lecture 7 slide names only Kotsantonis. The article is by Kotsantonis and "
         "Serafeim (2019).</p>"
         "<p><b>Remember:</b> more public information, more disagreement.</p>",
)

statisk(
    "rep-k12", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "The evidence on Integrated Reporting compared with other ways of reporting ESG.",
        "The lecture sorts firms into four groups by how they report ESG, from not at all to a fully "
        "integrated report. &lt;IR&gt; beats some of the other groups but not all.",
        "<p>Ask which group already puts the ESG information clearly in front of users.</p>",
    ),
    q="<p>According to lecture 7, companies do not benefit from switching to &lt;IR&gt; from:</p>",
    alternativer=[
        R("Stand-alone ESG reporting"),
        F("No ESG reporting", "The lecture says &lt;IR&gt; is superior to no ESG reporting."),
        F("ESG reporting in the annual report", "The lecture says &lt;IR&gt; is superior to ESG reporting in the "
          "annual report."),
        F("TCFD reporting", "TCFD reporting is not one of the four categories in this comparison."),
    ],
    kort="<p><b>Stand-alone ESG reporting.</b> &lt;IR&gt; beats no ESG reporting and ESG reporting in the "
         "annual report, but not a stand-alone ESG report.</p>",
    full="<p>The evidence in lecture 7 sorts firms into four categories: no ESG reporting, stand-alone ESG "
         "reporting, ESG reporting in the annual report and &lt;IR&gt;. Integrated Reporting is superior to no "
         "ESG reporting and to ESG reporting in the annual report. But companies do not benefit from a switch "
         "from stand-alone ESG reporting to &lt;IR&gt;. One reading is that a dedicated ESG report already puts "
         "the information in front of users, so repackaging it adds little.</p>"
         "<p><b>Remember:</b> &lt;IR&gt; beats two of the three other categories, not the stand-alone report.</p>",
)

statisk(
    "rep-k13", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "The evidence on what happens when ESG disclosure becomes mandatory.",
        "The study compares firms before and after their countries made ESG reporting "
        "mandatory. They look at reporting, analysts, ESG incidents and stock prices.",
        "<p>Ask whether the study finds good or bad effects of mandatory disclosure.</p>",
    ),
    q="<p>Krueger, Sautner, Tang and Zhong (2021) find that mandatory ESG disclosure leads to:</p>",
    alternativer=[
        R("Fewer negative ESG incidents"),
        F("Higher stock price crash risk", "The study finds the opposite: crash risk declines after disclosure "
          "becomes mandatory."),
        F("Less accurate analyst forecasts", "The study finds the opposite: forecasts become more accurate and "
          "less dispersed."),
        F("Lower-quality ESG reporting", "The study finds the opposite: more and better ESG reporting, "
          "especially among firms with low ESG performance."),
    ],
    kort="<p><b>Fewer negative ESG incidents.</b> Mandatory disclosure also brings more and better ESG reporting, "
         "more accurate analyst forecasts and lower crash risk.</p>",
    full="<p>Krueger, Sautner, Tang and Zhong (2021), «The Effects of Mandatory ESG Disclosure around the World», "
         "use countries that made ESG reporting mandatory. Lecture 7, slides 27 to 29. Mandatory disclosure "
         "increases the availability and quality of ESG reporting, especially among firms with low ESG "
         "performance. Analysts' earnings forecasts become more accurate and less dispersed. Negative ESG incidents "
         "become less likely and stock price crash risk declines. The lesson matches the greenwashing review: a "
         "purely voluntary approach is not enough.</p>"
         "<p><b>Remember:</b> mandatory disclosure has good effects on information and on the real side.</p>",
)

statisk(
    "rep-k14", tema="rapportering", type="fakta",
    hjelp=hjelp3(
        "EY's survey of global investors on sources of nonfinancial information.",
        "Investors rated how useful each source is when they make an investment decision. Two kinds of "
        "company reports came out on top.",
        "<p>Ask which source links financial and sustainability information in one place.</p>",
    ),
    q="<p>In EY's 2018 survey of 260 investors, which source of ESG information did most rate very useful?</p>",
    alternativer=[
        R("Integrated reports"),
        F("ESG ratings from data providers", "Only 34% found ESG ratings very useful. Most called them somewhat "
          "useful."),
        F("Corporate websites", "Corporate websites scored low: 15% very useful."),
        F("Third-party CSR index rankings", "These came last: 12% very useful."),
    ],
    kort="<p><b>Integrated reports.</b> 89% rated them very useful, ahead of annual reports at 82%. ESG ratings "
         "scored far lower.</p>",
    full="<p>Lecture 7, slides 14 and 15, shows EY's survey of 260 global investors from 2018. Integrated reports "
         "(89% very useful) and annual reports (82%) emerge as the preferred sources of ESG information. CSR "
         "reports and broker research follow at about half. ESG ratings from data providers score low (34%). Corporate "
         "websites and third-party index rankings lower still. The second figure shows that investors "
         "call for prescriptive accounting standards for nonfinancial information.</p>"
         "<p><b>Remember:</b> investors prefer the integrated report and trust ESG ratings much less.</p>",
)

janei(
    "rep-j01", tema="rapportering",
    q="<p>Does an entirely voluntary CSR approach prevent greenwashing according to the research reviewed in "
      "lecture 7?</p>",
    ja=False,
    felle="<p>The review found the opposite direction: without mandatory elements firms can choose what to "
          "show.</p>",
    kort="<p><b>No.</b> The review finds that an entirely voluntary approach facilitates the diffusion of "
         "greenwashing.</p>",
    full="<p>The review of greenwashing research shown in lecture 7 has two findings. The entirely voluntary CSR "
         "approach facilitates the diffusion of greenwashing. And greenwashing could be better prevented with a "
         "combination of voluntary and mandatory aspects. This fits the HBR critique that reports should be "
         "mandated and audited.</p><p><b>Remember:</b> purely voluntary reporting facilitates greenwashing.</p>",
    hjelp=hjelp3(
        "The effects of reporting and the link to greenwashing.",
        "The review compares voluntary and mandatory approaches to CSR reporting and asks which setup limits "
        "greenwashing.",
        "<p>Ask what a firm can do when nobody requires or checks its disclosures.</p>",
    ),
)

janei(
    "rep-j02", tema="rapportering",
    q="<p>Does the EU Taxonomy define which economic activities can be considered environmentally sustainable?</p>",
    ja=True,
    felle="<p>This is the Taxonomy's stated purpose in lecture 7. It classifies activities, not whole "
          "companies.</p>",
    kort="<p><b>Yes.</b> The Taxonomy gives companies, investors and policymakers definitions of environmentally "
         "sustainable economic activities.</p>",
    full="<p>The EU Taxonomy provides companies, investors and policymakers with definitions for which economic "
         "activities can be considered environmentally sustainable. Its goals include meeting the EU's 2030 "
         "climate and energy targets, protecting investors from greenwashing and shifting investments to where "
         "they are most needed. The unit is the activity, so one company can have both aligned and non-aligned "
         "activities.</p><p><b>Remember:</b> the Taxonomy classifies activities.</p>",
    hjelp=hjelp3(
        "What the EU Taxonomy is.",
        "The EU has three instruments: the Taxonomy, the CSRD and the SFDR. Each has its own job.",
        "<p>Match the description to the instrument: classification, company reporting or fund disclosure.</p>",
    ),
)

janei(
    "rep-j03", tema="rapportering",
    q="<p>Does the ISSB write investor-focused sustainability standards based on financial materiality?</p>",
    ja=True,
    felle="<p>The ISSB sits under IFRS and writes for investors. The stakeholder lens belongs to GRI.</p>",
    kort="<p><b>Yes.</b> The International Sustainability Standards Board is investor-focused and aligned with "
         "TCFD.</p>",
    full="<p>The International Sustainability Standards Board (ISSB) belongs to IFRS. Its standards are "
         "investor-focused, aligned with TCFD and built on financial materiality: how sustainability issues "
         "affect the firm. That places it with SASB and TCFD. GRI is the framework with impact materiality "
         "for all stakeholders and the CSRD requires both lenses.</p>"
         "<p><b>Remember:</b> ISSB, SASB and TCFD are for investors.</p>",
    hjelp=hjelp3(
        "The reader and lens of the ISSB.",
        "Frameworks for investors use financial materiality. Frameworks for all stakeholders use impact "
        "materiality.",
        "<p>Ask which organisation the ISSB belongs to and who reads its parent's standards.</p>",
    ),
)

janei(
    "rep-j04", tema="rapportering",
    q="<p>Does the HBR article «Overselling Sustainability Reporting» recommend more frameworks and more "
      "measurement?</p>",
    ja=False,
    felle="<p>The article sees the plethora of frameworks as unwieldy, confusing and burdensome for "
          "companies.</p>",
    kort="<p><b>No.</b> Its first remedy is «measure less, better», with reports mandated and audited.</p>",
    full="<p>The HBR article lists problems with reporting: lack of mandates and auditing, specious targets, "
         "opaque supply chains, complexity, confusing information and inattention to developing countries. "
         "Its remedy starts with «measure less, better». The current plethora of authorities and frameworks is "
         "unwieldy and sustainability reports must be mandated and audited by an empowered referee.</p>"
         "<p><b>Remember:</b> measure less, better.</p>",
    hjelp=hjelp3(
        "The HBR critique of sustainability reporting from lecture 7.",
        "The article lists problems with reporting and with sustainable investing, then says where to focus.",
        "<p>Ask whether the article sees the number of frameworks as a strength or a problem.</p>",
    ),
)

janei(
    "rep-j05", tema="rapportering",
    q="<p>Did the Omnibus package proposed in February 2025 widen the group of companies covered by the CSRD?</p>",
    ja=False,
    felle="<p>The direction is reversed. PwC described the Omnibus as a drastic change in scope the other "
          "way.</p>",
    kort="<p><b>No.</b> The Omnibus narrowed the scope to firms with at least 1,000 employees and net turnover "
         "above EUR 450m.</p>",
    full="<p>The CSRD first widened reporting from about 12,000 companies under the NFRD to about 50,000. The "
         "Omnibus simplification package, which the Commission proposed on 26 February 2025, then narrowed it. After the Omnibus the rules "
         "cover companies with at least 1,000 employees and net turnover above EUR 450m. The Commission "
         "estimates that 80% of the companies previously covered fall outside.</p>"
         "<p><b>Remember:</b> NFRD to CSRD widened, the Omnibus narrowed.</p>",
    hjelp=hjelp3(
        "The Omnibus package and the scope of the CSRD.",
        "The Omnibus is a simplification package. PwC showed the reporting thresholds before and after it.",
        "<p>Ask what a simplification package does to the number of firms that must report.</p>",
    ),
)


# ======================================================================
# INVESTERING (forelesning 8)
# ======================================================================

statisk(
    "inv-k01", tema="investering", type="fakta",
    hjelp=hjelp3(
        "Portfolio optimisation with an ESG dimension and the paper behind it.",
        "Markowitz (1952) gives the efficient frontier: maximum expected return for a given risk. A later "
        "paper adds ESG and shows the best attainable Sharpe ratio for each level of portfolio ESG.",
        "<p>Match each author group to its topic: portfolio theory, green returns, fund flows or investor motives.</p>",
    ),
    q="<p>Who introduced the ESG-efficient frontier?</p>",
    alternativer=[
        R("Pedersen, Fitzgibbons and Pomorski (2021)"),
        F("Pástor, Stambaugh and Taylor (2022)", "They wrote about expected and realised returns on green and "
          "brown assets."),
        F("Riedl and Smeets (2017)", "They asked why investors hold socially responsible mutual funds."),
        F("Hartzmark and Sussman (2019)", "They studied how fund flows respond to sustainability ratings."),
    ],
    kort="<p><b>Pedersen, Fitzgibbons and Pomorski (2021).</b> Their paper is «Responsible Investing: The "
         "ESG-Efficient Frontier».</p>",
    full="<p>Lecture 8 starts from Markowitz (1952): maximise expected return for a given level of risk. Adding "
         "an emission limit is one more constraint in the same problem. Pedersen, Fitzgibbons and Pomorski "
         "(2021) trace out the result as the ESG-efficient frontier, the best attainable Sharpe ratio for each "
         "level of portfolio ESG. Do not mix them up with Pástor, Stambaugh and Taylor (2022), who explain why "
         "green stocks can outperform despite lower expected returns.</p>"
         "<p><b>Remember:</b> Pedersen is the frontier, Pástor is green returns.</p>",
)

statisk(
    "inv-k02", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The parties in the stylised investment chain.",
        "Money flows from beneficiaries or clients to asset owners and on to the party the owners hire, "
        "which buys the shares and bonds of companies.",
        "<p>Follow the chain link by link and find the one that acts on behalf of the owner.</p>",
    ),
    q="<p>In the investment chain, the party that manages a portfolio on behalf of the asset owner is the:</p>",
    alternativer=[
        R("Asset manager"),
        F("Beneficiary", "The beneficiary owns a proportionate share of the assets held by the asset owner."),
        F("Investee company", "The company issues the shares and bonds. It sits at the end of the chain."),
        F("Rating agency", "A rating agency supplies data and scores. It manages no portfolio."),
    ],
    kort="<p><b>Asset manager.</b> The asset owner hires the asset manager to manage and oversee the "
         "portfolio.</p>",
    full="<p>Lecture 8 defines the links. Beneficiaries or clients own a proportionate share of the financial "
         "assets held by the asset owner. The asset owner, for example a pension fund or insurer, owns the "
         "assets. The asset manager is the individual or firm that manages and oversees a portfolio on behalf "
         "of the asset owner. Every link is a principal-agent relationship, which is why long investment chains "
         "are a barrier to sustainability.</p>"
         "<p><b>Remember:</b> beneficiary, asset owner, asset manager, company.</p>",
)

statisk(
    "inv-k03", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The business model of a typical investment company.",
        "The lecture compares the profit and loss account of an investment company with a typical firm. "
        "Its costs are mainly staff, distribution, marketing and technology.",
        "<p>Ask what the company charges its clients for managing their money.</p>",
    ),
    q="<p>A typical investment company earns its income mainly from:</p>",
    alternativer=[
        R("Fees"),
        F("Net interest margins", "Interest margins are the income of a bank that lends and takes deposits."),
        F("Insurance premiums", "Premiums are the income of an insurer."),
        F("Sales of manufactured goods", "An investment company sells a service, not goods."),
    ],
    kort="<p><b>Fees.</b> Management, performance, distribution, transaction and advisory fees make up the "
         "income.</p>",
    full="<p>An investment company lives on fee-based income: management fees, performance fees, distribution "
         "fees, transaction fees, advisory fees and others. Its costs are mainly employee compensation, "
         "distribution, sales and marketing and technology. Income grows with assets under management, not "
         "with what the investments achieve in the real economy. That explains material issues such as selling "
         "practices and product labelling. This is from lecture 8.</p>"
         "<p><b>Remember:</b> an asset manager earns fees on assets under management.</p>",
)

statisk(
    "inv-k04", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The fund categories in the EU's SFDR.",
        "One article covers funds that promote environmental or social characteristics among other "
        "characteristics. Another covers funds where sustainability is the goal itself.",
        "<p>Separate «one characteristic among others» from «the objective of the fund».</p>",
    ),
    q="<p>Under the SFDR, a fund that has sustainable investment as its objective is an:</p>",
    alternativer=[
        R("Article 9 fund"),
        F("Article 8 fund", "This article is for funds that promote environmental or social characteristics "
          "among other characteristics."),
        F("Article 6 fund", "This article is for funds that make no sustainability claim."),
        F("Article 2 fund", "The lecture uses no such fund category."),
    ],
    kort="<p><b>Article 9.</b> Sustainability is the fund's objective, not one characteristic among others.</p>",
    full="<p>The Sustainable Finance Disclosure Regulation sorts funds by what they claim. Article 8 funds "
         "promote «among other characteristics, environmental or social characteristics», typically with "
         "exclusions, ESG integration and engagement. Article 9 funds have sustainable investment as their "
         "objective: companies that contribute positively, do no significant harm and follow good governance. "
         "Most have a thematic or impact focus. Article 9 is the stricter one. This is from lecture 8.</p>"
         "<p><b>Remember:</b> Article 8 promotes, Article 9 has it as the objective.</p>",
)

statisk(
    "inv-k05", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The recent mass reclassification of SFDR funds.",
        "Article 9 makes the stronger claim: sustainable investment is the objective. The SFDR is a disclosure "
        "regulation, so the article reflects what a fund says about itself.",
        "<p>Ask what risk a fund runs when its claim is stronger than it can defend.</p>",
    ),
    q="<p>Many funds were recently reclassified from Article 9 to Article 8 in order to:</p>",
    alternativer=[
        R("Avoid accusations of greenwashing"),
        F("Raise their sustainability ambition", "Moving from 9 to 8 lowers the claim. It does not raise it."),
        F("Enter the EU Taxonomy", "The Taxonomy classifies economic activities. Funds do not enter it."),
        F("Stop engaging with companies", "Engagement is a typical strategy in both fund categories."),
    ],
    kort="<p><b>To avoid accusations of greenwashing.</b> Funds lowered their claim when the Article 9 label "
         "became hard to defend.</p>",
    full="<p>Lecture 8 notes a mass reclassification from Article 9 to Article 8 to avoid accusations of "
         "greenwashing. Article 9 means sustainable investment is the fund's objective. Article 8 only means "
         "the fund promotes environmental or social characteristics among others. A fund that moves from 9 to "
         "8 lowers its claim. The common mistake is to read the move as higher ambition or to think Article 8 "
         "is the stricter category.</p>"
         "<p><b>Remember:</b> 9 to 8 is a downgrade of the claim, made to avoid greenwashing accusations.</p>",
)

statisk(
    "inv-k06", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The six SRI strategies and their definitions.",
        "Screening uses rules on ESG criteria. Negative screening applies «undesirable» criteria. Positive "
        "screening applies «desirable» criteria, usually scored with ESG ratings for peer comparison.",
        "<p>Look at the phrase «within each sector». Which strategy compares firms with their own peers?</p>",
    ),
    q="<p>Selecting only companies that clear an ESG ranking hurdle within each sector is:</p>",
    alternativer=[
        R("Best-in-class screening"),
        F("Negative screening", "Negative screening removes investments that meet undesirable criteria, often "
          "whole sectors."),
        F("Thematic investing", "Thematic investing works top-down from a trend, not from a ranking."),
        F("Impact investing", "Impact investing targets measurable impact alongside a financial return."),
    ],
    kort="<p><b>Best-in-class screening.</b> It ranks firms inside each sector and keeps those above the "
         "hurdle.</p>",
    full="<p>Positive or best-in-class screening applies rules based on «desirable» ESG criteria. It selects "
         "only companies that overcome a defined ranking hurdle, established with ESG criteria within each "
         "sector or industry. ESG ratings are made for this kind of peer comparison. Because the ranking is "
         "within sectors, the best oil producer can make the cut. That is the difference from negative "
         "screening, which excludes on undesirable criteria. This is from lecture 8.</p>"
         "<p><b>Remember:</b> best-in-class ranks within sectors and excludes no sector.</p>",
)

statisk(
    "inv-k07", tema="investering", type="begrep",
    hjelp=hjelp3(
        "How thematic investing selects its assets.",
        "Thematic investing builds a portfolio around a sustainability-related theme such as clean technology "
        "or sustainable agriculture. The lecture calls it similar to but different from screening.",
        "<p>Ask whether the starting point is a single company, a ranking or a broad development.</p>",
    ),
    q="<p>Thematic investing chooses its assets through:</p>",
    alternativer=[
        R("A top-down process based on medium- to long-term trends"),
        F("An ESG ranking within each sector", "A within-sector ranking is how best-in-class screening works."),
        F("Rules on undesirable ESG criteria", "Rules on undesirable criteria define negative screening."),
        F("Voting and dialogue with management", "Voting and dialogue are stewardship. They select no assets."),
    ],
    kort="<p><b>A top-down process.</b> The assets are expected to benefit from specific medium- to long-term "
         "trends.</p>",
    full="<p>The CFA Institute definition used in lecture 8: thematic investing constructs a portfolio of "
         "assets, chosen via a top-down process, that are expected to benefit from specific medium- to "
         "long-term trends. Examples of themes are clean technology, sustainable agriculture, health care and "
         "climate change mitigation. The lecture example is the Xtrackers MSCI Global SDG 6 Clean Water &amp; "
         "Sanitation ETF. Screening instead starts from ESG criteria that firms meet or fail.</p>"
         "<p><b>Remember:</b> thematic is top-down from a trend.</p>",
)

statisk(
    "inv-k08", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The definitions of the SRI strategies.",
        "Four strategies decide which assets to hold or how to value them. One works through the investor's "
        "role as owner after the assets are bought.",
        "<p>Look for the strategy that is about voice, not about selection.</p>",
    ),
    q="<p>Using investor rights and influence to protect and enhance long-term value is the definition of:</p>",
    alternativer=[
        R("Stewardship"),
        F("ESG integration", "ESG integration feeds material ESG information into the investment analysis."),
        F("Impact investing", "Impact investing intends measurable impact alongside a financial return."),
        F("Positive screening", "Positive screening selects firms that meet desirable ESG criteria."),
    ],
    kort="<p><b>Stewardship.</b> Also called active ownership: engagement and voting on behalf of clients and "
         "beneficiaries.</p>",
    full="<p>Stewardship is the use of investor rights and influence to protect and enhance overall long-term "
         "value for clients and beneficiaries, including the common economic, social and environmental assets "
         "on which their interests depend. The tools are engagement and voting. The lecture 8 example is LGIM "
         "and Glencore: engagement from 2016, a shareholder resolution in 2023 and divestment in 2024 as the "
         "final escalation. Dimson, Karakaş and Li study active ownership (2015).</p>"
         "<p><b>Remember:</b> stewardship is voice, the other strategies are selection or valuation.</p>",
)

statisk(
    "inv-k09", tema="investering", type="begrep",
    hjelp=hjelp3(
        "Governance mechanisms for active and passive investors.",
        "Investors can use voice (voting and engagement) or exit. The lecture's table shows which of these "
        "are open to an active investor and to a passive investor.",
        "<p>Think of what «walking» away from a company means for a shareholder.</p>",
    ),
    q="<p>The «Wall Street Walk» refers to:</p>",
    alternativer=[
        R("Exit by selling the shares"),
        F("Voting against management", "Voting is a form of voice and passive investors can do it too."),
        F("Filing a shareholder resolution", "A resolution is a form of voice used at the general meeting."),
        F("Private dialogue with the board", "Dialogue is engagement, the other form of voice."),
    ],
    kort="<p><b>Exit.</b> The investor votes with the feet and sells. A passive investor cannot, since it must "
         "hold the index.</p>",
    full="<p>Lecture 8 lists the governance mechanisms. Voice is voting and engagement. Exit is voting with the "
         "feet, the «Wall Street Walk»: selling the shares. Active investors have all of them. Passive "
         "investors can vote and cannot exit, because they must hold the index. Engagement has a question mark "
         "on the slide, but she said it is something only active investors can do. This is one reason why the move from active to passive funds sidelines sustainability.</p>"
         "<p><b>Remember:</b> Wall Street Walk is exit and passive investors cannot walk.</p>",
)

statisk(
    "inv-k10", tema="investering", type="begrep",
    hjelp=hjelp3(
        "Traditional investing against long-term value creation (LTVC).",
        "Schoenmaker and Schramade compare the two on market framework, pricing of S and E, value indicator, "
        "investment chain, portfolio, dialogue and horizon.",
        "<p>Ask which view of markets lets S and E be priced gradually as participants learn.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's comparison, long-term value creation builds on which market framework?</p>",
    alternativer=[
        R("Adaptive markets hypothesis"),
        F("Efficient markets hypothesis", "This is the framework of traditional investing, where S and E are "
          "irrelevant or already priced."),
        F("Arbitrage pricing theory", "The APT is an asset pricing model with several factors, not a row in "
          "this comparison."),
        F("Modern portfolio theory", "Portfolio theory belongs to the market metrics that traditional investing "
          "relies on."),
    ],
    kort="<p><b>The adaptive markets hypothesis.</b> S and E are priced as market participants learn.</p>",
    full="<p>Schoenmaker and Schramade contrast traditional investing (SF 1.0) with investing for long-term "
         "value creation (SF 2.0). Traditional investing rests on the efficient markets hypothesis: S and E "
         "are irrelevant or already priced. LTVC rests on the adaptive markets hypothesis: S and E are priced "
         "as market participants learn. The other rows follow: a short chain, a more concentrated portfolio, "
         "deep dialogue with companies and a horizon of years. This is from lecture 8.</p>"
         "<p><b>Remember:</b> traditional is efficient markets, LTVC is adaptive markets.</p>",
)

statisk(
    "inv-k11", tema="investering", type="begrep",
    hjelp=hjelp3(
        "The three barriers to integrating sustainability in investing.",
        "Schoenmaker and Schramade name three barriers. One is about how prices and performance are measured, "
        "one is about the links between saver and company and one is about ESG ratings and indices.",
        "<p>Match each alternative to one of the three areas. Only one fits.</p>",
    ),
    q="<p>Which of these is one of the three barriers to integrating sustainability in lecture 8?</p>",
    alternativer=[
        R("Long investment chains"),
        F("Concentrated portfolios", "A concentrated portfolio is a condition for long-term value creation, "
          "not a barrier."),
        F("Deep dialogue with companies", "Deep dialogue is part of the long-term value creation profile."),
        F("Mandatory corporate reporting", "The lecture does not list reporting rules as a barrier."),
    ],
    kort="<p><b>Long investment chains.</b> The three barriers are overreliance on market metrics, long "
         "investment chains and the limits of ESG tools.</p>",
    full="<p>Lecture 8 gives three barriers. First, overreliance on market metrics: the efficient market "
         "hypothesis, portfolio theory and benchmarking leave no role for E and S. Second, long investment "
         "chains: every link is a principal-agent relationship with its own horizon and incentives. NBIM "
         "alone has 111 external mandates. Third, the limits of ESG ratings and indices, which are add-ons. "
         "Concentrated portfolios and deep dialogue are answers to the barriers.</p>"
         "<p><b>Remember:</b> market metrics, long chains, limits of ESG tools.</p>",
)

statisk(
    "inv-k12", tema="investering", type="fakta",
    hjelp=hjelp3(
        "The forces behind the growth of responsible investment.",
        "Lecture 8 cites three studies on investor demand: one on why investors hold SRI funds, one on fund "
        "flows and ratings and one survey of how investors use ESG information.",
        "<p>Ask whether the explanation is about money or about what investors care about and show.</p>",
    ),
    q="<p>Riedl and Smeets (2017) explain why investors hold socially responsible funds mainly by:</p>",
    alternativer=[
        R("Social preferences and signalling"),
        F("Higher expected returns", "The study points to non-financial motives, not to a return advantage."),
        F("Lower management fees", "Fees are not the explanation the study gives."),
        F("Legal requirements", "The study is about investors' own motives, not about rules."),
    ],
    kort="<p><b>Social preferences and signalling.</b> Much of the demand is about values, not only value.</p>",
    full="<p>Lecture 8 asks why investors buy sustainable funds. Riedl and Smeets (2017), «Why do investors "
         "hold socially responsible mutual funds?», point to social preferences and signalling. Hartzmark and "
         "Sussman (2019) find that fund flows respond to Morningstar's sustainability ratings. In the survey "
         "of Amel-Zadeh and Serafeim (2018), 82.1% of investors consider ESG information. Together they show "
         "that demand is driven by values as well as value.</p>"
         "<p><b>Remember:</b> Riedl and Smeets means social preferences and signalling.</p>",
)

statisk(
    "inv-k13", tema="investering", type="begrep",
    hjelp=hjelp3(
        "BlackRock's chart «Avoid and advance» comparing sustainable investing styles.",
        "The chart splits four styles into two groups. One group removes companies. The other invests in "
        "companies or outcomes it wants to support.",
        "<p>Ask which style works by taking companies out of the portfolio.</p>",
    ),
    q="<p>In BlackRock's «avoid and advance» chart, which investing style falls under «avoid»?</p>",
    alternativer=[
        R("Screening"),
        F("ESG integration", "ESG investing based on scores and rating systems is under «advance»."),
        F("Thematic investing", "Thematic investing focuses on particular E, S or G issues and is under "
          "«advance»."),
        F("Impact investing", "Impact investing targets non-financial outcomes and is under «advance»."),
    ],
    kort="<p><b>Screening.</b> It removes companies or industries tied to objectionable activities. ESG, thematic "
         "and impact investing are «advance».</p>",
    full="<p>Lecture 8 ends the strategies with BlackRock's comparison (slide 65). «Avoid» is screening: remove "
         "specific companies or industries associated with objectionable activities, such as producers of weapons, "
         "fossil fuels or tobacco. «Advance» covers ESG investing on scores, thematic investing and impact "
         "investing. She found it interesting that BlackRock, mainly a passive investor, argued against screening: "
         "excluding stocks may not contribute much when not everyone excludes, which calls for more active "
         "investing.</p>"
         "<p><b>Remember:</b> avoid means screening out, advance means ESG, thematic and impact.</p>",
)

janei(
    "inv-j01", tema="investering",
    q="<p>Can adding an emission constraint raise the best attainable Sharpe ratio of a portfolio?</p>",
    ja=False,
    felle="<p>A constraint shrinks the set of portfolios to choose from. The best choice from a smaller set "
          "cannot beat the best from the full set.</p>",
    kort="<p><b>No.</b> A constraint that does not bind costs nothing. One that binds costs return or adds "
         "risk.</p>",
    full="<p>The ESG portfolio problem in lecture 8 is the Markowitz problem with one more constraint: weighted "
         "emissions below an emission tolerance. A constrained investor chooses from a smaller menu, so the "
         "best attainable Sharpe ratio can stay the same or fall, never rise. Pedersen, Fitzgibbons and "
         "Pomorski (2021) show this as the ESG-efficient frontier.</p>"
         "<p><b>Remember:</b> a constraint can never improve the optimum.</p>",
    hjelp=hjelp3(
        "Portfolio optimisation with an ESG constraint.",
        "The investor maximises expected return subject to a risk tolerance. The ESG version adds a limit on "
        "the portfolio's weighted emissions.",
        "<p>Compare the menu of portfolios before and after the extra limit.</p>",
    ),
)

janei(
    "inv-j02", tema="investering",
    q="<p>Does an Article 8 fund under the SFDR promote environmental or social characteristics among other "
      "characteristics?</p>",
    ja=True,
    felle="<p>This is the wording for Article 8. The article where sustainable investment is the objective is "
          "a different one.</p>",
    kort="<p><b>Yes.</b> Article 8 funds promote «among other characteristics, environmental or social "
         "characteristics».</p>",
    full="<p>Article 8 funds are financial products that promote, among other characteristics, environmental "
         "or social characteristics. Typical strategies are exclusions, ESG integration and engagement. "
         "Article 9 funds go further and have sustainable investment as their objective. Article 8 and 9 "
         "funds together held EUR 7.1 trillion, 58.8% of the EU fund universe (Morningstar, December 2025).</p>"
         "<p><b>Remember:</b> Article 8 promotes, Article 9 has it as the objective.</p>",
    hjelp=hjelp3(
        "The SFDR fund categories.",
        "The SFDR sorts funds by the sustainability claim they make. One article is about promoting "
        "characteristics and one is about the fund's objective.",
        "<p>Check whether the wording describes a characteristic or an objective.</p>",
    ),
)

janei(
    "inv-j03", tema="investering",
    q="<p>Did Hartzmark and Sussman (2019) find that fund flows respond to Morningstar's sustainability "
      "ratings?</p>",
    ja=True,
    felle="<p>This is the finding the lecture attaches to this study: investors moved money after the ratings "
          "appeared.</p>",
    kort="<p><b>Yes.</b> Their natural experiment shows that investors value sustainability: flows follow the "
         "ratings.</p>",
    full="<p>Hartzmark and Sussman (2019), «Do investors value sustainability? A natural experiment examining "
         "ranking and fund flows», use the introduction of Morningstar's sustainability ratings. Fund flows "
         "respond to the ratings. In lecture 8 the study stands next to Riedl and Smeets (2017) on social "
         "preferences and Amel-Zadeh and Serafeim (2018) on how investors use ESG information.</p>"
         "<p><b>Remember:</b> Hartzmark and Sussman means ratings move fund flows.</p>",
    hjelp=hjelp3(
        "The studies on why responsible investment grows.",
        "Three studies are cited: one by Riedl and Smeets, one by Hartzmark and Sussman and one by Amel-Zadeh "
        "and Serafeim. Each has its own topic.",
        "<p>Match the study with its topic: motives, fund flows or a survey.</p>",
    ),
)

janei(
    "inv-j04", tema="investering",
    q="<p>Is an extremely diversified portfolio part of investing for long-term value creation in Schoenmaker "
      "and Schramade's comparison?</p>",
    ja=False,
    felle="<p>Extreme diversification sits in the other column of the comparison, with traditional "
          "investing.</p>",
    kort="<p><b>No.</b> Long-term value creation uses a more concentrated portfolio. Extreme diversification "
         "is traditional investing.</p>",
    full="<p>Schoenmaker and Schramade describe traditional investing as extremely diversified, with limited "
         "dialogue with companies and a 12-month horizon. Investing for long-term value creation is the "
         "reverse: a more concentrated portfolio, deep dialogue and a horizon of years or a decade. Active "
         "management in a concentrated portfolio is one of the six conditions for LTVC.</p>"
         "<p><b>Remember:</b> LTVC is concentrated, deep and long.</p>",
    hjelp=hjelp3(
        "The portfolio row in the comparison of traditional investing and LTVC.",
        "The two approaches differ on market framework, value indicator, chain, portfolio, dialogue and "
        "performance horizon.",
        "<p>Ask how many companies an investor can know well enough for deep dialogue.</p>",
    ),
)

janei(
    "inv-j05", tema="investering",
    q="<p>Is impact investing usually made through private equity?</p>",
    ja=True,
    felle="<p>The lecture says exactly this. Other asset classes are possible but are not the usual "
          "route.</p>",
    kort="<p><b>Yes.</b> Impact investing is usually private equity, with concentrated ownership and a longer "
         "horizon.</p>",
    full="<p>Impact investing means investing with the intention to generate positive, measurable social or "
         "environmental impact alongside a financial return. The impact is actively measured. Lecture 8 says "
         "it is usually made through private equity, with concentrated ownership and a longer investment "
         "horizon. It can also be made through fixed income, real assets and public equity. The example is "
         "Vital Capital.</p><p><b>Remember:</b> impact is intended, measured and mostly private.</p>",
    hjelp=hjelp3(
        "The typical form of impact investing.",
        "Impact investing aims at measurable impact alongside a financial return. It needs concentrated "
        "ownership and a long horizon.",
        "<p>Ask which asset class gives an investor concentrated ownership and patience.</p>",
    ),
)

janei(
    "inv-j06", tema="investering",
    q="<p>Did the lecturer find LGIM's claim of engaging over 2,800 companies more trustworthy than Schroders' 24?</p>",
    ja=False,
    felle="<p>She said the reverse. She found Schroders' figure of 24 more trustworthy, because engagement is "
          "costly and time-consuming.</p>",
    kort="<p><b>No.</b> She doubted the 2,800 because engagement is extremely costly and time-consuming and found "
         "Schroders' 24 more trustworthy.</p>",
    full="<p>In lecture 8 (recording of 22 September, 57:38 to 1:01:40) she showed LGIM's claim that it engaged over 2,800 "
         "companies in the 2024 proxy season. She said she did not know how they could do that, since engagement "
         "is extremely costly and time-consuming. A Schroders fund engaged with 24 companies by the end of 2025, a "
         "number she found more trustworthy. She allowed that big firms may have procedures that cut the cost.</p>"
         "<p><b>Remember:</b> engagement is costly, so very large engagement counts deserve scepticism.</p>",
    hjelp=hjelp3(
        "The stewardship examples from LGIM and Schroders in lecture 8.",
        "Engagement means active dialogue with each company. Ask what that costs per company.",
        "<p>Ask which number fits how costly engagement is.</p>",
    ),
)



# ======================================================================
# ESG-PRISER (forelesning 9)
# ======================================================================

statisk(
    "esg-k01", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The two channels from ESG to firm value in lecture 9.",
        "One channel works through the amounts the firm earns and spends. The other works through the rate "
        "used to discount those amounts.",
        "<p>For each alternative, ask whether it is an amount of money or a rate.</p>",
    ),
    q="<p>Which of these does lecture 9 list under the cash flow channel?</p>",
    alternativer=[
        R("Stranded assets"),
        F("The discount rate", "The discount rate is how the other channel works."),
        F("The equity beta", "Beta is an input to the required return, which is a rate."),
        F("The risk-free rate", "The risk-free rate is part of the required return, which is a rate."),
    ],
    kort="<p><b>Stranded assets.</b> The cash flow channel runs through revenues, costs, capital expenditures "
         "and stranded assets.</p>",
    full="<p>Lecture 9 shows two channels from externalities, intangibles and material ESG issues to firm value. "
         "The cash flow channel runs through revenues, costs (including litigation), capital expenditures and "
         "stranded assets. The cost of capital channel runs through the discount rate. In a DCF, value is the "
         "present value of free cash flows discounted at the cost of capital, so each ESG issue moves either "
         "the cash flows on top or the rate below.</p>"
         "<p><b>Remember:</b> amounts are the cash flow channel, the rate is the cost of capital channel.</p>",
)

statisk(
    "esg-k02", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The value drivers in equity valuation.",
        "Schoenmaker and Schramade use four value drivers. ESG integration asks which driver each material "
        "issue moves.",
        "<p>Think of what a DCF needs: how fast sales grow, how much is left, what is invested and the rate.</p>",
    ),
    q="<p>Which of these is not one of the four value drivers in Schoenmaker and Schramade's equity valuation?</p>",
    alternativer=[
        R("Dividend payout"),
        F("Sales growth", "Sales growth is one of the four value drivers."),
        F("Margins", "Margins are one of the four value drivers."),
        F("Capital expenditures", "Capital expenditures are one of the four value drivers."),
    ],
    kort="<p><b>Dividend payout.</b> The four value drivers are sales growth, margins, capital expenditures "
         "and cost of capital.</p>",
    full="<p>In lecture 9 the value drivers are sales growth, margins, capital expenditures and the cost of "
         "capital. ESG integration means asking which driver each material ESG issue moves. The materiality "
         "table does this issue by issue: how the company performs on it, whether it gives a competitive "
         "advantage or disadvantage and which value driver it affects. Dividend payout is how value is "
         "distributed, not a driver of value in this framework.</p>"
         "<p><b>Remember:</b> sales growth, margins, capex, cost of capital.</p>",
)

statisk(
    "esg-k03", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "The studies on CSR and the cost of capital.",
        "Lecture 9 cites four studies. They link a lower cost of capital to CSR scores, CSR disclosure, CSR "
        "performance and environmental risk management.",
        "<p>Match the author group with the event that their study looks at.</p>",
    ),
    q="<p>Dhaliwal, Li, Tsang and Yang (2011) find that the cost of capital falls after firms:</p>",
    alternativer=[
        R("Start disclosing their CSR activities"),
        F("Shift from equity to debt", "The shift to debt financing is part of Sharfman and Fernando (2008)."),
        F("Are excluded from ESG funds", "Exclusion raises a firm's cost of capital in the lecture's logic."),
        F("Join the UN PRI", "The PRI is for investors and is not part of this study."),
    ],
    kort="<p><b>Start disclosing CSR activities.</b> Firms with better CSR performance see their cost of "
         "capital fall after they initiate disclosure.</p>",
    full="<p>Four studies in lecture 9 point the same way. El Ghoul, Guedhami, Kwok and Mishra (2011): better "
         "CSR scores go with a lower implied cost of capital. Dhaliwal, Li, Tsang and Yang (2011): firms with "
         "better CSR performance get a lower cost of capital after initiating disclosure of CSR activities. "
         "Cheng, Ioannou and Serafeim (2014): better access to finance. Sharfman and Fernando (2008): better "
         "environmental risk management, a shift from equity to debt and higher tax benefits.</p>"
         "<p><b>Remember:</b> Dhaliwal is disclosure.</p>",
)

statisk(
    "esg-k04", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Expected returns on green and brown assets.",
        "The paper gives two reasons: investors have green tastes and greener assets "
        "are a better hedge against climate risk.",
        "<p>Ask what higher demand and lower risk each do to the return investors require.</p>",
    ),
    q="<p>According to Pástor, Stambaugh and Taylor (2022), green assets should have, compared with brown "
      "assets:</p>",
    alternativer=[
        R("Lower expected returns"),
        F("Higher expected returns", "This confuses the return green stocks happened to earn with the return "
          "investors require."),
        F("The same expected returns", "The two reasons in the paper drive a wedge between green and brown."),
        F("More exposure to climate risk", "The paper treats greener assets as the better hedge against "
          "climate risk."),
    ],
    kort="<p><b>Lower expected returns.</b> The taste premium and the risk premium both push the expected "
         "return on green assets down.</p>",
    full="<p>Pástor, Stambaugh and Taylor (2022) give two reasons. The taste premium: investors like green "
         "assets, higher demand pushes prices up and returns down. The risk premium: greener assets are a "
         "better hedge against climate risk and safer assets earn lower returns. This matches the evidence "
         "that good ESG firms have a lower cost of capital. The trap is to read high past returns on green "
         "stocks as high expected returns. This is from lecture 9.</p>"
         "<p><b>Remember:</b> green means lower expected return.</p>",
)

statisk(
    "esg-k05", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Why green assets can outperform brown ones.",
        "Realised return is expected return plus a surprise. Pástor, Stambaugh and Taylor (2022) explain "
        "when the surprise favours green.",
        "<p>Look for the alternative that describes a surprise, not a permanent feature.</p>",
    ),
    q="<p>Green assets can earn higher realised returns than brown assets when:</p>",
    alternativer=[
        R("Demand shifts unexpectedly in the green direction"),
        F("Their risk premium is higher", "The paper says greener assets carry the lower risk premium."),
        F("Climate concerns weaken unexpectedly", "Weaker concerns would shift demand away from green."),
        F("Their cost of capital rises", "A higher discount rate lowers the price today."),
    ],
    kort="<p><b>When demand shifts unexpectedly towards green.</b> The surprise pushes green prices up and "
         "gives a high realised return.</p>",
    full="<p>Green assets have lower expected returns, but they can have higher realised returns when agents' "
         "demands shift unexpectedly in the green direction. Two ways: investors want more green assets, which "
         "drives up their prices directly. Or consumers want more green products, for example because of "
         "regulation, which raises green firms' profits and prices. Eventually a correction happens. Once the "
         "shift is in the price, green earns its lower expected return again. This is from lecture 9.</p>"
         "<p><b>Remember:</b> realised return = expected return + surprise.</p>",
)

statisk(
    "esg-k06", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "The green-minus-brown (GMB) portfolio in Pástor, Stambaugh and Taylor (2022).",
        "GMB had a high cumulative realised return. The authors then purge the unanticipated shocks to climate "
        "concerns to estimate what green stocks were expected to earn.",
        "<p>Ask what is left of the outperformance once the surprise is taken out.</p>",
    ),
    q="<p>After purging unanticipated shocks to climate concerns, the counterfactual green-minus-brown "
      "performance was:</p>",
    alternativer=[
        R("Essentially flat"),
        F("Strongly positive", "A strongly positive number is the realised return before the purge."),
        F("Above the market's Sharpe ratio", "This describes the realised GMB return before the purge."),
        F("Equal to the risk-free rate", "The paper makes no such statement about the counterfactual."),
    ],
    kort="<p><b>Essentially flat.</b> Green stocks would not have outperformed brown without strengthened "
         "climate concerns.</p>",
    full="<p>The green-minus-brown portfolio earned a cumulative realised return of 174%, with a monthly Sharpe "
         "ratio of 0.33 against 0.30 for the stock market. The authors then compute an ex-post estimate of "
         "GMB's expected return by purging unanticipated shocks from its average realised return. The "
         "counterfactual performance becomes essentially flat. So the outperformance came from a surprise, "
         "the strengthening of climate concerns, not from a higher expected return. This is from lecture 9.</p>"
         "<p><b>Remember:</b> 174% realised, flat without the climate surprise.</p>",
)

statisk(
    "esg-k07", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The security market line (SML) and mispricing in the CAPM.",
        "The CAPM gives the return an asset should earn for its beta. An asset that offers a different "
        "expected return lies off the line and its price adjusts until it is back on it.",
        "<p>Ask which way the price must move for the expected return to go up.</p>",
    ),
    q="<p>In the CAPM, an asset whose expected return is too low for its beta is:</p>",
    alternativer=[
        R("Overpriced"),
        F("Underpriced", "An underpriced asset offers too much return for its risk, not too little."),
        F("Fairly priced", "A fairly priced asset lies on the security market line."),
        F("Free of systematic risk", "The asset has a beta, so it carries systematic risk."),
    ],
    kort="<p><b>Overpriced.</b> The price must fall, which raises the expected return back to the security "
         "market line.</p>",
    full="<p>The CAPM says expected return is R<sub>f</sub> + β(E(R<sub>m</sub>) − R<sub>f</sub>), the security "
         "market line. An asset whose expected return is too low given its risk lies below the line. It is "
         "overpriced, with α &lt; 0. Its price falls, the expected return increases and the asset moves back "
         "to the line. Note that the formula on the slides in lectures 8 and 9 subtracts α, which gives the "
         "wrong direction. Learn it in words.</p>"
         "<p><b>Remember:</b> below the line, α &lt; 0, overpriced.</p>",
)

statisk(
    "esg-k08", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "The arbitrage pricing theory (APT).",
        "In the APT, expected return is the risk-free rate plus, for each factor, the asset's sensitivity "
        "times the factor's premium.",
        "<p>Ask which kind of risk an investor cannot get rid of by holding many assets.</p>",
    ),
    q="<p>In the APT, which kind of risk earns a premium?</p>",
    alternativer=[
        R("Undiversifiable risk"),
        F("Firm-specific risk", "Firm-specific risk disappears in a well-diversified portfolio."),
        F("Any risk that is large enough", "The size of a risk does not matter if it can be diversified away."),
        F("Risk the firm discloses", "Disclosure does not decide whether a risk is priced."),
    ],
    kort="<p><b>Undiversifiable risk.</b> Only systematic risk factors carry a premium in the APT.</p>",
    full="<p>The APT generalises the CAPM to several systematic risk factors. Expected return is the risk-free "
         "rate plus, for each factor, the asset's sensitivity (β) times the factor's premium (λ). The slide "
         "marks the factors as undiversifiable. Risk that can be diversified away earns nothing, however "
         "large it is. This is why lecture 9 asks whether ESG is a separate systematic risk factor or a sign "
         "of mispricing.</p>"
         "<p><b>Remember:</b> only undiversifiable risk is priced.</p>",
)

statisk(
    "esg-k09", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Schoenmaker and Schramade's four investor objectives and their strategies.",
        "FV is financial value, SEV is social-environmental value and IV is integrated value. Each objective "
        "has its own strategy. The four objectives line up with finance as usual, SF 1.0, SF 2.0 and SF 3.0.",
        "<p>See what is maximised and what is only a floor. A floor on SEV removes the worst firms.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's objectives, «Max FV subject to a minimum SEV» matches which "
      "strategy?</p>",
    alternativer=[
        R("Exclusionary screening"),
        F("ESG integration", "ESG integration goes with maximising integrated value, FV plus SEV."),
        F("Impact investing", "Impact investing maximises SEV and keeps FV as the floor."),
        F("Risk/return optimisation", "Risk/return optimisation maximises FV with no SEV condition."),
    ],
    kort="<p><b>Exclusionary screening.</b> Financial value is the goal and a minimum social-environmental "
         "value is the constraint. That is SF 1.0.</p>",
    full="<p>Lecture 9 links four objectives to four strategies. Max FV: risk/return optimisation (finance as "
         "usual). Max FV subject to a minimum SEV: exclusionary screening (SF 1.0). Max IV = FV + SEV: ESG "
         "integration (SF 2.0). Max SEV subject to a minimum FV: impact investing (SF 3.0). Down the list, "
         "social-environmental value moves from a constraint to an equal term to the goal.</p>"
         "<p><b>Remember:</b> SEV as a floor means screening, SEV as the goal means impact.</p>",
)

statisk(
    "esg-k10", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Gollier and Pouget on how investors can change firms.",
        "Investors can vote with their feet and avoid polluters, or they can use activism. The «washing "
        "machine» is about the second route.",
        "<p>Think of what a washing machine does: dirty goes in and clean comes out.</p>",
    ),
    q="<p>In Gollier and Pouget's (2014) «washing machine», a large activist investor earns abnormal returns "
      "by:</p>",
    alternativer=[
        R("Buying non-responsible companies and making them responsible"),
        F("Divesting from polluting companies", "Divesting is voting with the feet, the other route in the paper."),
        F("Holding only best-in-class companies", "Buying firms that are already responsible leaves nothing "
          "to change."),
        F("Tracking a low-carbon index", "A passive index investor does not transform companies."),
    ],
    kort="<p><b>Buying non-responsible companies and turning them responsible.</b> The repricing after the "
         "change gives the gain.</p>",
    full="<p>Gollier and Pouget (2014): «A large activist investor can generate positive abnormal returns by "
         "investing in non-responsible companies and turning them into responsible». A polluter has a higher "
         "cost of capital and trades cheaply. When the activist makes it responsible, the reason for the "
         "discount goes away and the price rises. It works only with a long horizon and a credible pro-social "
         "orientation. This is from lecture 9.</p>"
         "<p><b>Remember:</b> washing machine means buy dirty, clean up, gain from the repricing.</p>",
)

statisk(
    "esg-k11", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "Whether divestment works and the study «The ESG-Innovation Disconnect».",
        "The authors look at who produces green patents and compare it with who gets "
        "excluded from ESG funds.",
        "<p>Look for the answer that makes blanket exclusion look like a problem.</p>",
    ),
    q="<p>Cohen, Gurun and Nguyen (2020) find that key green innovators are:</p>",
    alternativer=[
        R("Oil, gas and energy firms"),
        F("Firms with the highest ESG scores", "The study's point is a disconnect between ESG scores and "
          "green innovation."),
        F("Article 9 funds", "Funds hold shares. They do not produce patents."),
        F("ESG rating agencies", "Rating agencies score firms. They do not produce green patents."),
    ],
    kort="<p><b>Oil, gas and energy firms.</b> They have low ESG scores yet are among the biggest filers "
         "of green patents.</p>",
    full="<p>Cohen, Gurun and Nguyen (2020), «The ESG-Innovation Disconnect», find that oil, gas and energy "
         "firms are key green innovators. These firms have low ESG scores and are often excluded from ESG "
         "funds, yet in lecture 9 she called them the biggest filers of green patents. She asked whether we "
         "should then exclude them completely and left it to students to form their own belief.</p>"
         "<p><b>Remember:</b> low ESG score does not mean little green innovation.</p>",
)

statisk(
    "esg-k12", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "Which ESG method suits which type of investor.",
        "Public equity investors are fundamental, quant or passive. Schoenmaker and Schramade rate each "
        "method for each type. Most methods need fundamental analysis.",
        "<p>Ask which method can run on ESG scores alone.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's table, which ESG method suits a passive investor best?</p>",
    alternativer=[
        R("Exclusionary screening"),
        F("ESG integration", "ESG integration needs fundamental analysis and is rated «not at all» for "
          "passive investors."),
        F("Impact investing", "Impact investing needs fundamental analysis and is rated very low for passive "
          "investors."),
        F("Thematic investing", "Thematic investing needs fundamental analysis and is rated low for passive "
          "investors."),
    ],
    kort="<p><b>Exclusionary screening.</b> It can be done on scores, so it works for quant and passive "
         "investors too.</p>",
    full="<p>Schoenmaker and Schramade rate each method for fundamental, quant and passive investors. "
         "Exclusionary screening is high for fundamental and medium to high for quant and passive, because it "
         "can be done on scores. Thematic investing, active ownership, impact investing and ESG integration "
         "all need fundamental analysis and score low or lower for passive investors. ESG integration is "
         "«not at all» possible for a passive investor. This is from lecture 9.</p>"
         "<p><b>Remember:</b> the fundamental investor can use every method, the passive one mostly screening.</p>",
)

statisk(
    "esg-k13", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "What Pástor, Stambaugh and Taylor say happens after green stocks outperform.",
        "Green outperformance came from unexpected shifts in investor and consumer demand. Ask what happens "
        "when such shifts stop.",
        "<p>Think of prices returning to equilibrium.</p>",
    ),
    q="<p>According to lecture 9, green stocks that outperform because of unexpected demand shifts will eventually:</p>",
    alternativer=[
        R("Face a correction"),
        F("Earn a permanent risk premium", "Green assets are a hedge against climate risk, so the risk argument "
          "points to lower expected returns, not a premium."),
        F("Keep outperforming at the same pace", "The outperformance rests on surprises. Once demand stops "
          "shifting, it cannot continue."),
        F("Lift brown stocks with them", "Higher green demand makes green stocks beat brown ones, not lift "
          "brown stocks."),
    ],
    kort="<p><b>A correction.</b> The slide says «eventually a correction will happen»: the "
         "green outperformance came from rising prices, not from higher expected returns.</p>",
    full="<p>Pástor, Stambaugh and Taylor explain why green stocks beat brown: green-minus-brown earned a cumulative "
         "174% with a monthly Sharpe ratio of 0.33 against 0.30 for the market (lecture 9, slide 17). The cause was "
         "unexpected shifts in investor and consumer demand towards green. Slide 16 adds: «eventually a correction "
         "will happen». In class (39:12) she said green stocks are no longer outperforming the market.</p>"
         "<p><b>Remember:</b> surprise-driven outperformance does not last.</p>",
)

statisk(
    "esg-k14", tema="esg-priser", type="fakta",
    hjelp=hjelp3(
        "The studies on the cost of capital channel in lecture 9.",
        "Four studies link better CSR or environmental performance to the cost of capital. One of them adds "
        "a finding about how easily firms can raise funds.",
        "<p>Ask what «superior CSR performance» does for a firm that needs money.</p>",
    ),
    q="<p>Cheng, Ioannou and Serafeim (2014) find that superior CSR performance leads to:</p>",
    alternativer=[
        R("Better access to finance"),
        F("A higher implied cost of capital", "El Ghoul et al. (2011) find the opposite: better CSR scores go "
          "with a lower implied cost of capital."),
        F("Higher tax benefits from more debt", "That is Sharfman and Fernando (2008) on environmental risk "
          "management."),
        F("Fewer investors willing to lend", "The study finds the opposite: superior CSR performance makes "
          "funding easier, not harder."),
    ],
    kort="<p><b>Better access to finance.</b> They also find a lower cost of capital, in line with El Ghoul et al. "
         "(2011).</p>",
    full="<p>Lecture 9, slide 12, lists four studies on the cost of capital channel. El Ghoul, Guedhami, Kwok and "
         "Mishra (2011): firms with better CSR scores have a lower implied cost of capital. Dhaliwal, Li, Tsang and "
         "Yang (2011): the cost of capital falls after firms start disclosing CSR. Cheng, Ioannou and Serafeim "
         "(2014): superior CSR performance brings better access to finance and a lower cost of capital. Sharfman "
         "and Fernando (2008): better environmental risk management, lower cost of capital and more debt. She "
         "still advised against adjusting the WACC in valuations.</p>"
         "<p><b>Remember:</b> Cheng and co-authors add access to finance.</p>",
)

janei(
    "esg-j01", tema="esg-priser",
    q="<p>Can green assets have lower expected returns than brown assets and still earn higher realised "
      "returns?</p>",
    ja=True,
    felle="<p>Expected and realised returns are different things. A surprise can push the realised return "
          "above what was expected.</p>",
    kort="<p><b>Yes.</b> An unexpected shift in demand towards green raises green prices and gives a high "
         "realised return.</p>",
    full="<p>This is the main point of Pástor, Stambaugh and Taylor (2022). Green assets should have lower "
         "expected returns because of the taste premium and the risk premium. But realised return is expected "
         "return plus a surprise. When climate concerns strengthen unexpectedly, green assets are repriced "
         "upwards. The green-minus-brown portfolio earned 174% and without the shocks it would have been "
         "flat.</p><p><b>Remember:</b> high past returns are not high expected returns.</p>",
    hjelp=hjelp3(
        "Expected against realised returns on green assets.",
        "The expected return is what investors require in advance. The realised return also contains what "
        "nobody saw coming.",
        "<p>Ask what happens to the price of an asset when demand for it rises by surprise.</p>",
    ),
)

janei(
    "esg-j02", tema="esg-priser",
    q="<p>Does a negative alpha mean that an asset is underpriced?</p>",
    ja=False,
    felle="<p>The two labels are swapped. Think of what a too low expected return says about today's "
          "price.</p>",
    kort="<p><b>No.</b> A negative alpha means the expected return is too low for the risk, so the asset is "
         "overpriced.</p>",
    full="<p>In the CAPM an asset with α &lt; 0 offers too little expected return for its beta and lies below "
         "the security market line. It is overpriced. The price falls until the expected return is back on "
         "the line. An underpriced asset has α &gt; 0. Lecture 9 uses this to ask whether better ESG stocks "
         "are overpriced or underpriced. The slide formula has the wrong sign, so learn it in words.</p>"
         "<p><b>Remember:</b> α &lt; 0 overpriced, α &gt; 0 underpriced.</p>",
    hjelp=hjelp3(
        "Alpha and mispricing in the CAPM.",
        "Alpha is the gap between the return an asset offers and the return the security market line says it "
        "should offer for its beta.",
        "<p>Ask whether a price is too high or too low when the asset offers too little return.</p>",
    ),
)

janei(
    "esg-j03", tema="esg-priser",
    q="<p>Does Research Affiliates require a factor to be robust across definitions and across geographies?</p>",
    ja=True,
    felle="<p>Both are among the three tests on the slide, together with a long and deep academic "
          "literature.</p>",
    kort="<p><b>Yes.</b> The three tests are a deep academic literature, robustness across definitions and "
         "robustness across geographies.</p>",
    full="<p>Research Affiliates sets three tests for a factor. It should be grounded in a long and deep "
         "academic literature, it should be robust across definitions and it should be robust across "
         "geographies. ESG does not clearly pass: there is little agreement on whether it earns a return "
         "premium and results change with the ESG measure used. That is why measuring ESG is the first "
         "challenge in lecture 9.</p><p><b>Remember:</b> literature, definitions, geographies.</p>",
    hjelp=hjelp3(
        "The tests for whether something is a factor.",
        "Research Affiliates lists three requirements that a factor should meet before investors rely on it.",
        "<p>Ask what would make you trust that a return pattern is not a one-off result.</p>",
    ),
)

janei(
    "esg-j04", tema="esg-priser",
    q="<p>Has academic research settled that ESG is a factor that adds to returns?</p>",
    ja=False,
    felle="<p>The lecture cites studies in both directions and no agreed explanation.</p>",
    kort="<p><b>No.</b> Some studies find ESG adds to returns and others that it detracts. The debate is still "
         "open.</p>",
    full="<p>Lecture 9 shows little agreement. Clark, Feiner and Viehs (2015), Friede, Busch and Bassen (2015) "
         "and Khan, Serafeim and Yoon (2016) find that ESG is additive to returns. Brammer, Brooks and Pavelin "
         "(2006), Fabozzi, Ma and Oliphant (2008) and Hong and Kacperczyk (2009) find that it detracts. There "
         "is no agreed risk-based or behavioural explanation. The slide says there is still an ongoing debate "
         "in academia.</p><p><b>Remember:</b> the evidence on ESG as a factor is mixed.</p>",
    hjelp=hjelp3(
        "Whether ESG is a systematic risk factor.",
        "The lecture lists two groups of studies on ESG and returns and then sums up the state of the "
        "research.",
        "<p>Ask whether the two groups of studies point in the same direction.</p>",
    ),
)

janei(
    "esg-j05", tema="esg-priser",
    q="<p>Is the «risk premium» argument in Pástor, Stambaugh and Taylor (2022) that greener assets are a "
      "better hedge against climate risk?</p>",
    ja=True,
    felle="<p>This is the risk argument. The other argument, about investors liking green assets, is the "
          "taste premium.</p>",
    kort="<p><b>Yes.</b> Greener assets hedge climate risk, so they are safer and earn lower expected "
         "returns.</p>",
    full="<p>The paper gives two reasons why green assets should have lower expected returns than brown. The "
         "taste premium: investors have green tastes, so demand is higher, prices rise and returns fall. The "
         "risk premium: greener assets are a better hedge against climate risk, so they should be safer and "
         "returns fall. The two are easy to swap. Taste is about preferences and risk is about hedging.</p>"
         "<p><b>Remember:</b> taste is demand, risk is the climate hedge.</p>",
    hjelp=hjelp3(
        "The two reasons for lower expected returns on green assets.",
        "The paper names a taste premium and a risk premium. One is about what "
        "investors like and one is about protection.",
        "<p>Match the word «hedge» with one of the two premiums.</p>",
    ),
)

janei(
    "esg-j06", tema="esg-priser",
    q="<p>Did Pástor, Stambaugh and Taylor's green-minus-brown portfolio have a higher Sharpe ratio than the stock market?</p>",
    ja=True,
    felle="<p>It did: a monthly Sharpe ratio of 0.33 against 0.30 for the market during this bull-market "
          "period.</p>",
    kort="<p><b>Yes.</b> GMB had a monthly Sharpe ratio of 0.33, above the market's 0.30. Its cumulative return "
         "was 174%.</p>",
    full="<p>Lecture 9, slide 17: the green-minus-brown portfolio had a cumulative realised return difference of "
         "174% and a monthly Sharpe ratio of 0.33, larger than the stock market's 0.30. Green stocks strongly "
         "outperformed brown. This is the puzzle, since green assets should have lower expected returns. The "
         "answer is unexpected shifts in green demand. Slide 16 warns that a correction will eventually "
         "happen.</p>"
         "<p><b>Remember:</b> 174% and 0.33 against 0.30, realised, not expected.</p>",
    hjelp=hjelp3(
        "The realised performance of green against brown stocks in Pástor, Stambaugh and Taylor.",
        "The paper reports a cumulative return difference and a monthly Sharpe ratio, compared with the market.",
        "<p>Recall whether green beat brown in the period studied.</p>",
    ),
)
