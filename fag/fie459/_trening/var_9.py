# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 9: hull fra dekningskontrollen. Nye begreper i sf (forelesning 1),
   eksternaliteter (forelesning 3) og forretningsmodell (forelesning 6), og to flervalg om
   trinn 2 og trinn 5 i kognitiv moralsk utvikling (forelesning 2).
   Ja/nei (-vjNN), korte flervalg (-vkNN) og del III-stil (-vdNN), nummerert fra 81.
   Begrepet hvert spørsmål tester står i _begrep_var9.json, nye begreper i _deler_var9.json.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9."""
from trening_lib import *  # noqa: F401,F403

# ============================================================ SF (forelesning 1)

# ---------------------------------------------------------------- EU sustainable finance regulations

janei(
    "sf-vj81", tema="sf",
    q="<p>Is the Green Asset Ratio (GAR) based on the EU Taxonomy?</p>",
    ja=True,
    felle="<p>The Taxonomy supplies the criteria for what counts as green. The ratio needs that definition to be calculated.</p>",
    kort="<p><b>Yes.</b> The Taxonomy gives the technical criteria for green activities. The templates and the Green Asset Ratio build on it.</p>",
    full="<p>The four main EU ESG regulations are linked. The EU Taxonomy is a grid of technical criteria that determines whether an activity is sustainable from an environmental view. The other regulations use it: it is the basis for green activities in the SFDR and the Green Asset Ratio is based on it. A ratio of green assets cannot be computed without a definition of green.</p>"
         "<p><b>Remember:</b> the Taxonomy defines green, the other regulations use the definition.</p>",
    hjelp=hjelp3(
        "The question is about how the main EU ESG regulations build on each other.",
        "One regulation is a grid of technical criteria for judging whether an activity is environmentally sustainable. The disclosure regulations draw on it.",
        "<p>Ask what a ratio of green assets needs before it can be calculated.</p>",
    ),
)

janei(
    "sf-vj82", tema="sf",
    q="<p>Does the amendment to MiFID II oblige companies to publish extra-financial reports on their environmental and social impact?</p>",
    ja=False,
    felle="<p>Extra-financial reports by companies belong to another regulation. The MiFID II amendment is aimed at financial advisers.</p>",
    kort="<p><b>No.</b> The MiFID II amendment obliges financial advisers to integrate their clients' ESG preferences. Extra-financial company reports come from the CSRD.</p>",
    full="<p>Around the four main EU ESG regulations there are other regulatory adaptations. One is the amendment to MiFID II, which obliges financial advisers to integrate their clients' ESG preferences. Extra-financial reports, in which companies communicate the impact of their activity on their environment, come from the CSRD, the revision of the NFRD. The question swaps the two.</p>"
         "<p><b>Remember:</b> MiFID II amendment is for advisers and client preferences, CSRD is for company reports.</p>",
    hjelp=hjelp3(
        "The question is about which EU rule does what and whom it is aimed at.",
        "Some EU rules are aimed at companies and what they report. Others are aimed at financial advisers and how they treat their clients.",
        "<p>Decide who the MiFID II amendment addresses before you look at what is reported.</p>",
    ),
)

statisk(
    "sf-vk81", tema="sf", type="begrep",
    hjelp=hjelp3(
        "The question is about which rules make up the four main EU ESG regulations.",
        "The four pillar regulations are EU law. They cover a classification of activities, disclosure by financial market players, company reporting and bank disclosures.",
        "<p>Look for the alternative that is a voluntary set of recommendations rather than an EU regulation.</p>",
    ),
    q="<p>Which of these is not one of the four main EU ESG regulations?</p>",
    alternativer=[
        F("EU Taxonomy", "This is one of the four. It gathers the technical criteria for sustainable activities."),
        F("SFDR", "This is one of the four. It requests indicators from financial market players and advisers."),
        R("TCFD recommendations"),
        F("CSRD", "This is one of the four. It covers companies' extra-financial reports."),
    ],
    kort="<p><b>TCFD recommendations.</b> The four are the EU Taxonomy, the SFDR, the CSRD and the EBA's Pillar 3 disclosures. The TCFD is a voluntary framework.</p>",
    full="<p>The regulatory framework around ESG issues in the EU is based on four pillar regulations: the European Green Taxonomy, the Sustainable Finance Disclosure Regulation (SFDR), the Corporate Sustainability Reporting Directive (CSRD, the revision of the NFRD) and the EBA's Pillar 3 disclosures for banks. The TCFD recommendations are a voluntary framework for climate-related disclosure, not an EU regulation.</p>"
         "<p><b>Remember:</b> Taxonomy, SFDR, CSRD and EBA Pillar 3.</p>",
)

statisk(
    "sf-vk82", tema="sf", type="begrep",
    hjelp=hjelp3(
        "The question describes one of the main EU ESG regulations. Identify which one.",
        "One regulation classifies activities, one covers companies' extra-financial reports, one covers banks and one covers financial market players and advisers.",
        "<p>Ask who is being asked for information: companies in general, banks or financial market players.</p>",
    ),
    q="<p>A set of indicators requested from financial market players on their investment policies and ESG products describes the:</p>",
    alternativer=[
        R("SFDR"),
        F("CSRD", "The CSRD covers extra-financial reports communicated by companies on the impact of their activity."),
        F("EU Taxonomy", "The Taxonomy is a grid of technical criteria for activities. It is not a set of indicators from investors."),
        F("EU Green Bond Standard", "This standard is meant to develop the green bond market."),
    ],
    kort="<p><b>SFDR.</b> The Sustainable Finance Disclosure Regulation requests indicators from financial market players and advisers on their investment policies and ESG products.</p>",
    full="<p>The SFDR is the disclosure regulation for the financial sector. It requests a set of indicators from financial market players and advisers about their investment policies and ESG products. It is often mixed up with the CSRD, which is about the extra-financial reports of companies. It is also mixed up with the Taxonomy, which defines what counts as an environmentally sustainable activity.</p>"
         "<p><b>Remember:</b> SFDR is for financial market players, CSRD is for companies.</p>",
)

statisk(
    "sf-vk83", tema="sf", type="begrep",
    hjelp=hjelp3(
        "The question is about whom the EBA's Pillar 3 ESG disclosures are aimed at.",
        "The EBA is the European Banking Authority. Its Pillar 3 rules are prudential disclosures with templates and a Green Asset Ratio.",
        "<p>Ask which kind of institution a banking authority supervises.</p>",
    ),
    q="<p>The EBA's Pillar 3 disclosures on ESG risks apply to:</p>",
    alternativer=[
        F("Financial advisers", "Advisers are addressed by the SFDR and by the amendment to MiFID II."),
        R("Listed banks"),
        F("All large companies", "Company reporting on impact is the field of the CSRD."),
        F("ESG rating providers", "Raters are not the target of the Pillar 3 disclosures."),
    ],
    kort="<p><b>Listed banks.</b> Pillar 3 is a prudential disclosure on the ESG risks banks incur, with templates and the Green Asset Ratio.</p>",
    full="<p>The fourth of the main EU ESG regulations comes from the European Banking Authority (EBA). Its Pillar 3 rules are prudential disclosures on ESG risks incurred by listed banks. The banks complete templates (10 quantitative and 3 qualitative) and report the Green Asset Ratio. The other three regulations have other targets: activities (Taxonomy), financial market players (SFDR) and companies (CSRD).</p>"
         "<p><b>Remember:</b> EBA Pillar 3 is the banks' ESG disclosure.</p>",
)

statisk(
    "sf-vd81", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "The scenario has two actors: a company that reports and a financial market player that uses the data.",
        "One EU regulation covers extra-financial reports by companies. Another requests ESG indicators from financial market players and advisers.",
        "<p>Match the manufacturer to one regulation and the fund manager to another, in that order.</p>",
    ),
    q="<p>A manufacturer publishes an extra-financial report on its environmental and social impact. A fund manager uses that data in its own ESG disclosures. The two EU rules at work are, in order:</p>",
    alternativer=[
        F("EU Taxonomy, then SFDR", "The Taxonomy is a classification of activities. It is not the rule for the manufacturer's report."),
        F("CSRD, then EBA Pillar 3", "Pillar 3 is a disclosure for banks. A fund manager is a financial market player."),
        R("CSRD, then SFDR"),
        F("SFDR, then EU Taxonomy", "The SFDR is not aimed at a manufacturer. It is aimed at financial market players."),
    ],
    kort="<p><b>CSRD, then SFDR.</b> Companies report on their impact under the CSRD. Financial market players disclose under the SFDR and need the companies' data to do so.</p>",
    full="<p>The EU regulations feed each other. Under the CSRD, companies communicate extra-financial reports on the impact of their activity (environmental and social components). Financial market players need comparable ESG data from those companies to produce the indicators the SFDR requests from them. So the manufacturer's report is CSRD and the fund manager's disclosure is SFDR. Pillar 3 would apply if the user were a bank.</p>"
         "<p><b>Remember:</b> company data (CSRD) flows into investor disclosure (SFDR).</p>",
)

# ---------------------------------------------------------------- standards, frameworks and raters

janei(
    "sf-vj83", tema="sf",
    q="<p>In the split between ESG standards and frameworks, is the CDP placed among the frameworks?</p>",
    ja=True,
    felle="<p>The CDP sits on the framework side together with the TCFD, the PRI and the Equator Principles.</p>",
    kort="<p><b>Yes.</b> The CDP is grouped with the frameworks, next to the TCFD, the PRI, the UN Global Compact and the Equator Principles.</p>",
    full="<p>ESG organisations can be sorted into standards, frameworks and rankers and raters. The standards side holds GRI, the ISSB, the SASB Standards, the IASB, the FASB and EFRAG. The framework side holds the TCFD, the CDP, the PRI, the UN Global Compact, PCAF, the SDGs, UNEP FI, the Equator Principles and the WBCSD. The OECD and the IFC sit in the overlap.</p>"
         "<p><b>Remember:</b> CDP, TCFD and PRI are frameworks.</p>",
    hjelp=hjelp3(
        "The question is about sorting ESG organisations into standards and frameworks.",
        "Bodies that write reporting standards, often next to accounting boards, sit on one side. Initiatives and principles that guide disclosure and investment sit on the other.",
        "<p>Ask whether the CDP is closer to an accounting-style standard setter or to initiatives such as the TCFD.</p>",
    ),
)

janei(
    "sf-vj84", tema="sf",
    q="<p>Is the ISSB an ESG rater?</p>",
    ja=False,
    felle="<p>The ISSB does not score companies. It belongs to another of the three groups.</p>",
    kort="<p><b>No.</b> The ISSB is a standard setter. Rankers and raters are firms such as MSCI, Refinitiv and Morningstar.</p>",
    full="<p>The ISSB writes sustainability reporting standards and sits on the standards side together with GRI, the SASB Standards and the IASB. Rankers and raters are a separate group: providers such as MSCI, Refinitiv, ISS, Moody's and Morningstar that rank and rate companies. A standard says what to report. A rating is a score someone else gives the company.</p>"
         "<p><b>Remember:</b> the ISSB sets standards, it does not rate.</p>",
    hjelp=hjelp3(
        "The question is about which of three groups the ISSB belongs to: standards, frameworks or rankers and raters.",
        "The last letters of ISSB stand for Standards Board.",
        "<p>Ask whether the body writes reporting rules or scores companies.</p>",
    ),
)

statisk(
    "sf-vk84", tema="sf", type="begrep",
    hjelp=hjelp3(
        "The question is about sorting ESG organisations into three groups.",
        "One group writes what companies should report, one group gives guidance and principles and one group scores companies.",
        "<p>Think about what GRI and the ISSB produce.</p>",
    ),
    q="<p>In the split between ESG standards, frameworks and raters, GRI and the ISSB are:</p>",
    alternativer=[
        F("Frameworks", "The framework side holds initiatives such as the TCFD, the CDP and the PRI."),
        F("Rankers and raters", "Rankers and raters score companies. Examples are MSCI and Refinitiv."),
        F("Regulations", "Neither is a regulation. EU regulations are rules such as the SFDR and the CSRD."),
        R("Standards"),
    ],
    kort="<p><b>Standards.</b> GRI and the ISSB sit on the standards side together with the SASB Standards, the IASB, the FASB and EFRAG.</p>",
    full="<p>GRI and the ISSB are standard setters: they write reporting standards for sustainability information. They are grouped with the SASB Standards, the IASB, the FASB and EFRAG. Frameworks are a different group (TCFD, CDP, PRI, UN Global Compact, Equator Principles) and rankers and raters a third (MSCI, Refinitiv, Morningstar). The usual mistake is to call everything a framework.</p>"
         "<p><b>Remember:</b> GRI and ISSB are standards, TCFD and PRI are frameworks.</p>",
)

statisk(
    "sf-vk85", tema="sf", type="begrep",
    hjelp=hjelp3(
        "The question is about which group of ESG organisations three named firms belong to.",
        "These firms sell scores and rankings of companies' ESG performance to investors.",
        "<p>Ask whether the firms write reporting rules or judge the companies that report.</p>",
    ),
    q="<p>MSCI, Refinitiv and Morningstar belong to which group of ESG organisations?</p>",
    alternativer=[
        F("Standard setters", "Standard setters are bodies such as GRI, the ISSB and the IASB."),
        R("Rankers and raters"),
        F("Frameworks", "Frameworks are initiatives such as the TCFD, the CDP and the PRI."),
        F("Supervisors", "Supervisors are public authorities. These are commercial data providers."),
    ],
    kort="<p><b>Rankers and raters.</b> They score and rank companies on ESG. They do not write the reporting rules.</p>",
    full="<p>Rankers and raters are the third group next to standards and frameworks. They include MSCI, Refinitiv, Morningstar, ISS, Moody's, S&amp;P Global, FTSE Russell and RepRisk. They take company information and turn it into ratings and rankings. The ratings from different providers are not highly correlated, which is one of the measurement problems of ESG.</p>"
         "<p><b>Remember:</b> standards and frameworks guide reporting, raters score the result.</p>",
)

statisk(
    "sf-vk86", tema="sf", type="begrep",
    hjelp=hjelp3(
        "The question compares a tool of sustainable finance with its counterpart in traditional finance.",
        "Outside assessments of a firm help deal with information asymmetry between the firm and its investors. Traditional finance has one for the firm's ability to repay.",
        "<p>Ask which traditional tool is also a grade given by an outside provider.</p>",
    ),
    q="<p>In traditional finance, the tool that corresponds to an ESG score from MSCI is a:</p>",
    alternativer=[
        R("Credit rating"),
        F("Audit opinion", "Auditing checks the accounts. It does not grade the firm against other firms."),
        F("Governance code", "Corporate governance is another way to deal with the principal-agent problem."),
        F("Disclosure requirement", "A disclosure requirement makes the firm publish information. It is not an outside grade."),
    ],
    kort="<p><b>Credit rating.</b> Traditional finance talks about a firm's credit rating. Sustainable finance talks about its ESG rating.</p>",
    full="<p>Corporate governance, disclosure requirements, regulations, auditing and credit ratings are ways to deal with the principal-agent problem. In sustainable finance the ESG rating plays the role of the credit rating: an outside provider grades the firm so that investors with less information can compare firms. Unlike credit ratings, ESG ratings from different providers show a lot of discrepancy.</p>"
         "<p><b>Remember:</b> credit rating in traditional finance, ESG rating in sustainable finance.</p>",
)

statisk(
    "sf-vd82", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes what an investor needs. Decide which group of ESG organisations supplies it.",
        "Standards and frameworks guide what companies report. A third group takes that information and turns it into a grade.",
        "<p>Ask who produces a comparison of firms rather than guidance for firms.</p>",
    ),
    q="<p>An investor wants one score that compares firms' ESG performance. She does not want rules on what firms must report. She should turn to:</p>",
    alternativer=[
        F("A standard setter", "A standard setter writes what firms should report. It does not score them."),
        F("A reporting framework", "A framework guides disclosure. It gives no score per firm."),
        R("An ESG rater"),
        F("An accounting board", "An accounting board writes financial reporting standards."),
    ],
    kort="<p><b>An ESG rater.</b> Rankers and raters score and rank firms. Standards and frameworks tell firms what and how to report.</p>",
    full="<p>The ESG landscape has three groups. Standards (GRI, ISSB) and frameworks (TCFD, PRI) are about what companies report and commit to. Rankers and raters (MSCI, Refinitiv, Morningstar) use that information to score companies. An investor who wants a ready comparison therefore goes to a rater. She should know that scores from different raters often disagree.</p>"
         "<p><b>Remember:</b> standards and frameworks guide, raters score.</p>",
)

# ============================================================ ETIKK (forelesning 2)

# ---------------------------------------------------------------- cognitive moral development

statisk(
    "eti-vk81", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "The question asks you to place a piece of reasoning on one of the six stages of cognitive moral development.",
        "The six stages run from punishment and own interests (pre-conventional) through others' expectations (conventional) to rights and principles (post-conventional).",
        "<p>Ask what the employee wants out of the act: to avoid punishment, to make a fair deal, to fit in or to uphold a principle.</p>",
    ),
    q="<p>An employee covers a colleague's absence to get the same favour back. Which stage of cognitive moral development is this?</p>",
    alternativer=[
        F("Obedience and punishment", "At this stage right is defined by expected rewards and punishments from authority figures."),
        F("Interpersonal accord, conformity and mutual expectations", "At this stage people live up to what peers expect. Here the employee is making a deal for her own benefit."),
        R("Instrumental purpose and exchange"),
        F("Social contract and individual rights", "This post-conventional stage rests on basic rights and values of society, not on a personal deal."),
    ],
    kort="<p><b>Instrumental purpose and exchange.</b> Stage 2: right is what is fair in the deals you make to serve your own interests. You scratch my back, I scratch yours.</p>",
    full="<p>Stage 2 is the second pre-conventional stage. Individuals are concerned with their own immediate interests and define right according to whether there is fairness in the exchanges or deals they make to achieve those interests. Covering for a colleague so that your own absences are covered later is the standard illustration. It differs from stage 3, where the driver is what your peers expect of you.</p>"
         "<p><b>Remember:</b> stage 2 is reciprocity for your own benefit.</p>",
)

statisk(
    "eti-vk82", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "The question asks you to place a piece of reasoning on one of the six stages of cognitive moral development.",
        "At the post-conventional level individuals go beyond what others expect of them. One stage rests on what society's members are entitled to, the other on self-chosen principles.",
        "<p>Note that neither law nor pressure drives the decision, then ask what the manager appeals to.</p>",
    ),
    q="<p>With no law or pressure requiring it, a manager discloses GM ingredients because consumers are entitled to know. Which stage?</p>",
    alternativer=[
        R("Social contract and individual rights"),
        F("Social accord and system maintenance", "At this stage the driver is what society at large expects. Here nobody pressures the manager."),
        F("Instrumental purpose and exchange", "This stage is about deals that serve the person's own immediate interests."),
        F("Obedience and punishment", "No authority rewards or punishes the manager in this case."),
    ],
    kort="<p><b>Social contract and individual rights.</b> Stage 5: the manager goes beyond others' expectations and upholds the basic rights of consumers.</p>",
    full="<p>Stage 5 is the first post-conventional stage. Individuals go beyond identifying with others' expectations and assess right and wrong according to the upholding of basic rights, values and contracts of society. Revealing genetically modified ingredients out of respect for consumers' right to know, without legal obligation or pressure, is the standard illustration. At stage 4 the manager would act because society expects it.</p>"
         "<p><b>Remember:</b> stage 5 upholds basic rights even when nobody demands it.</p>",
)

# ============================================================ EKSTERNALITETER (forelesning 3)

# ---------------------------------------------------------------- NGFS scenarios

janei(
    "ext-vj81", tema="eksternaliteter",
    q="<p>Can two NGFS scenarios reach the same temperature outcome yet carry different transition risk?</p>",
    ja=True,
    felle="<p>The temperature outcome says something about physical risk. Transition risk also depends on how the policy arrives.</p>",
    kort="<p><b>Yes.</b> Net Zero 2050 and Divergent Net Zero both end at 1.5°C, but divergent policies make the second one costlier.</p>",
    full="<p>NGFS scenarios are characterised by their level of physical and transition risk, driven by policy ambition, policy timing, coordination and technology levers. Net Zero 2050 (orderly) and Divergent Net Zero (disorderly) share the 1.5°C ambition, so physical risk is similar. But in the first the policy reaction is immediate and smooth, in the second immediate but divergent across sectors, which raises transition risk.</p>"
         "<p><b>Remember:</b> ambition sets physical risk, the way policy arrives sets transition risk.</p>",
    hjelp=hjelp3(
        "The question is about what drives transition risk in the NGFS scenarios.",
        "Scenarios differ in policy ambition (the temperature outcome) and also in policy timing, coordination and technology.",
        "<p>Ask whether the same target can be reached smoothly or in a messy way.</p>",
    ),
)

janei(
    "ext-vj82", tema="eksternaliteter",
    q="<p>Are consumer preferences a source of physical risk rather than transition risk?</p>",
    ja=False,
    felle="<p>Physical risk comes from the climate itself. A shift in what consumers want is part of the adjustment to a low-carbon economy.</p>",
    kort="<p><b>No.</b> Transition risk comes from policy and regulation, technology development and consumer preferences. Physical risk is chronic or acute climate impact.</p>",
    full="<p>Climate risks are split in two. Transition risks arise from the process of adjustment towards a low-carbon economy: policy and regulation, technology development and consumer preferences. Physical risks arise from climate and weather-related events and are either chronic (temperature, precipitation, sea levels) or acute (heatwaves, floods, cyclones, wildfires). Changing consumer preferences belong to the first group.</p>"
         "<p><b>Remember:</b> policy, technology and consumer preferences are transition risk.</p>",
    hjelp=hjelp3(
        "The question is about the two kinds of climate risk and where their sources belong.",
        "One kind arises from climate and weather-related events. The other arises from the process of adjustment towards a low-carbon economy.",
        "<p>Ask whether a change in what consumers want is weather or adjustment.</p>",
    ),
)

statisk(
    "ext-vk81", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "The question is about the three categories of NGFS climate scenarios.",
        "The categories differ in whether climate policy comes early and smoothly, comes late or unevenly, or does not go beyond what exists today.",
        "<p>Both scenarios named in the question have stringent policies that start at once and increase gradually.</p>",
    ),
    q="<p>Net Zero 2050 and Below 2°C are the two scenarios in which NGFS category?</p>",
    alternativer=[
        F("Disorderly", "The disorderly scenarios are Divergent Net Zero and Delayed transition."),
        F("Hot house world", "The hot house world scenarios are NDCs and Current Policies."),
        R("Orderly"),
        F("Delayed transition", "This is one scenario, not a category. It belongs to another category than the two named."),
    ],
    kort="<p><b>Orderly.</b> In both, the policy reaction is immediate and smooth. Warming is held to 1.5°C or below 2°C.</p>",
    full="<p>The NGFS groups six scenarios into three categories. Orderly: Net Zero 2050 and Below 2°C, with immediate and smooth policy. Disorderly: Divergent Net Zero and Delayed transition, with divergent or late policy. Hot house world: Nationally Determined Contributions (NDCs) and Current Policies, where policy is too weak and physical risk is high.</p>"
         "<p><b>Remember:</b> orderly means early and smooth policy.</p>",
)

statisk(
    "ext-vk82", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "The question is about telling the sources of transition risk from the sources of physical risk.",
        "Transition risks arise from the adjustment towards a low-carbon economy. Physical risks are chronic or acute effects of the climate itself.",
        "<p>Pick the alternative that is not weather or climate.</p>",
    ),
    q="<p>Which of these is a source of transition risk?</p>",
    alternativer=[
        F("Rising sea levels", "This is a chronic physical risk."),
        R("Technology development"),
        F("Heatwaves and floods", "These are acute physical risks."),
        F("Lower agricultural productivity", "This is a chronic physical risk from a changing climate."),
    ],
    kort="<p><b>Technology development.</b> Transition risks come from policy and regulation, technology development and consumer preferences.</p>",
    full="<p>Transition risk is the risk from the process of adjusting to a low-carbon economy. Its sources are policy and regulation, technology development and consumer preferences. A fast change in technology can make existing assets and products obsolete. Sea levels, agricultural productivity, heatwaves and floods are physical risks, chronic or acute, that come from the climate itself.</p>"
         "<p><b>Remember:</b> transition risk is about policy, technology and preferences.</p>",
)

statisk(
    "ext-vk83", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "The question is about what separates two of the three NGFS categories.",
        "Both categories can limit warming. They differ in the timing and coordination of climate policy.",
        "<p>Ask what could make the same climate target more costly to reach.</p>",
    ),
    q="<p>In the NGFS scenarios, a disorderly path differs from an orderly one in that climate policy is:</p>",
    alternativer=[
        F("Immediate and smooth", "This describes the orderly scenarios."),
        F("Kept at current policies", "This describes a hot house world scenario."),
        F("Abandoned in all regions", "No NGFS category assumes that climate policy is given up everywhere."),
        R("Delayed or divergent"),
    ],
    kort="<p><b>Delayed or divergent.</b> Policy comes late or differs across sectors and countries, which raises transition risk.</p>",
    full="<p>In the orderly scenarios the policy reaction is immediate and smooth. In the disorderly scenarios it is either immediate but divergent (Divergent Net Zero, with higher costs due to divergent policies across sectors) or delayed (Delayed transition, where emissions do not fall until 2030 and strong policies are then needed). Both raise transition risk compared with an orderly path to a similar temperature.</p>"
         "<p><b>Remember:</b> disorderly means late or uncoordinated policy and higher transition risk.</p>",
)

statisk(
    "ext-vd81", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a path for emissions and policy. Place it in one of the NGFS categories.",
        "The categories differ in when and how climate policy arrives: early and smooth, late or uneven, or not beyond today's level.",
        "<p>Note that the target is still met, then look at the timing of the policy.</p>",
    ),
    q="<p>Emissions do not fall until 2030. Governments then bring in strong policies to keep warming below 2°C. In the NGFS framework, this path is:</p>",
    alternativer=[
        F("Orderly", "An orderly path has an immediate and smooth policy reaction, not a late one."),
        R("Disorderly"),
        F("A hot house world", "In a hot house world policy stays too weak and warming goes well beyond 2°C."),
        F("Current Policies", "Under Current Policies only implemented policies are kept. Here strong new policies arrive."),
    ],
    kort="<p><b>Disorderly.</b> This is the Delayed transition scenario: the target is met, but late and abrupt policy gives high transition risk.</p>",
    full="<p>Delayed transition assumes annual emissions do not decrease until 2030. Strong policies are then needed to limit warming to below 2°C. Because the policy reaction is delayed, the adjustment is abrupt and transition risk is high. That places the path in the disorderly category. It is not a hot house world, because the temperature target is still reached.</p>"
         "<p><b>Remember:</b> target met late and abruptly is disorderly.</p>",
)

# ============================================================ FORRETNINGSMODELL (forelesning 6)

# ---------------------------------------------------------------- creating shared value

janei(
    "bm-vj81", tema="forretningsmodell",
    q="<p>Does creating shared value aim at economic value and social value at the same time?</p>",
    ja=True,
    felle="<p>The two kinds of value are pursued together. Neither is left out.</p>",
    kort="<p><b>Yes.</b> The aim is to create economic value through business growth while delivering social value by addressing societal issues.</p>",
    full="<p>Creating Shared Value (CSV) is the foundation of the sustainability strategy of the Coca-Cola bottler CCBJH. The aim is to create economic value through business growth while delivering social value by addressing societal issues. The word shared points to value for both the company and society. It is the business itself, not a side activity, that is meant to deliver both.</p>"
         "<p><b>Remember:</b> CSV is economic value plus social value.</p>",
    hjelp=hjelp3(
        "The question is about what kinds of value creating shared value is meant to produce.",
        "The idea links the company's own growth to the societal issues it addresses.",
        "<p>Ask who the value is shared between.</p>",
    ),
)

janei(
    "bm-vj82", tema="forretningsmodell",
    q="<p>Is creating shared value the same as maximising shareholder value alone?</p>",
    ja=False,
    felle="<p>Shareholder value alone has one beneficiary. Shared value adds a second kind of value.</p>",
    kort="<p><b>No.</b> Creating shared value combines economic value for the company with social value for society.</p>",
    full="<p>Maximising shareholder value looks at financial value for the owners. Creating shared value has two parts: economic value through business growth and social value by addressing societal issues. A company that uses it as the foundation of its sustainability strategy identifies its material issues and works on the ones that matter both to the business and to its stakeholders.</p>"
         "<p><b>Remember:</b> shared value is for the company and for society.</p>",
    hjelp=hjelp3(
        "The question is about how creating shared value relates to the shareholder view of the firm.",
        "The shareholder view has one goal. Creating shared value names two kinds of value.",
        "<p>Count the kinds of value in each idea.</p>",
    ),
)

statisk(
    "bm-vk81", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the social side of creating shared value.",
        "The company creates economic value through business growth. The social value comes from what the business does about problems in society.",
        "<p>Look for the alternative that is part of the business rather than a gift or a payout.</p>",
    ),
    q="<p>In creating shared value, social value is delivered by:</p>",
    alternativer=[
        F("Donating a share of profits", "Donations are philanthropy next to the business. Shared value comes through the business itself."),
        F("Paying higher dividends", "Dividends are a payout to shareholders, not social value."),
        R("Addressing societal issues"),
        F("Lobbying for lighter regulation", "Lobbying for lighter rules serves the firm and can work against society."),
    ],
    kort="<p><b>Addressing societal issues.</b> The company delivers social value by addressing societal issues while it grows the business.</p>",
    full="<p>In creating shared value the aim is to create economic value through business growth while delivering social value by addressing societal issues. For CCBJH the issues come from its materiality analysis, for example packaging and recycling, climate change and employee well-being. The idea is often confused with donations. The difference is that the societal issues are addressed through the business.</p>"
         "<p><b>Remember:</b> social value comes from addressing societal issues through the business.</p>",
)

statisk(
    "bm-vk82", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the economic side of creating shared value.",
        "The idea has two parts. One is social value from addressing societal issues. The other is about how the company itself does well.",
        "<p>Ask what makes the company's own value larger over time.</p>",
    ),
    q="<p>A firm that sees creating shared value as its foundation creates economic value through:</p>",
    alternativer=[
        R("Business growth"),
        F("Charitable donations", "Donations cost the firm money. They are not its source of economic value."),
        F("Share buybacks", "A buyback returns cash to shareholders. It is not the source named in creating shared value."),
        F("Higher financial leverage", "Leverage changes how the firm is financed, not the value its business creates for society."),
    ],
    kort="<p><b>Business growth.</b> Economic value comes through business growth, social value by addressing societal issues.</p>",
    full="<p>Creating shared value pairs two aims: economic value through business growth and social value by addressing societal issues. The company does not treat sustainability as a cost on the side. It looks for the societal issues that are material to its business, so that working on them supports growth. Buybacks, donations and leverage are financial choices and not part of the idea.</p>"
         "<p><b>Remember:</b> growth gives the economic value, societal issues give the social value.</p>",
)

statisk(
    "bm-vk83", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "The question is about the materiality analysis of the Coca-Cola bottler CCBJH.",
        "CCBJH scored 13 material issues on a social axis and a business axis. The issue closest to its main business came out as particularly important.",
        "<p>Think about what a bottler produces in very large numbers.</p>",
    ),
    q="<p>In the CCBJH case, which material issue was ranked as particularly important for both business and stakeholders?</p>",
    alternativer=[
        F("Farm animal welfare", "This is not among the bottler's top issues. It matters for food companies with animal supply chains."),
        F("Selling practices", "This is a material issue for asset managers, not the bottler's top issue."),
        F("Anti-bribery policy", "This is a typical governance topic, not the issue the bottler ranked highest."),
        R("Packaging and recycling"),
    ],
    kort="<p><b>Packaging and recycling.</b> Bottling is the main business, so packaging is crucial for the company's profit and for its stakeholders.</p>",
    full="<p>CCBJH identified 13 material issues across environmental, social and governance areas and scored them on a social axis and a business axis. Packaging and recycling (circular economy) came out as particularly important, together with climate change and employee development and well-being. For a bottler, packaging is the core of the business, so the issue is high on both axes. Material issues differ between companies and industries.</p>"
         "<p><b>Remember:</b> for the bottler, packaging is the top material issue.</p>",
)

statisk(
    "bm-vd81", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a business decision with effects on both the company and society. Name the concept.",
        "One concept in the course is about creating economic value through business growth while delivering social value by addressing societal issues.",
        "<p>Check whether the company gains, whether society gains and whether the gains are real.</p>",
    ),
    q="<p>A beverage company redesigns its bottles to use less plastic. The change lowers its costs, helps it grow and reduces waste in local communities. This is an example of:</p>",
    alternativer=[
        F("Greenwashing", "Greenwashing is claiming to be greener than you are. Here the reduction in waste is real."),
        R("Creating shared value"),
        F("Business stealing", "Business stealing is when rivals win customers by using an innovator's technology."),
        F("A stranded asset", "A stranded asset is an asset that loses its value early, for example because of climate policy."),
    ],
    kort="<p><b>Creating shared value.</b> The same change creates economic value for the company and social value for the communities.</p>",
    full="<p>Creating shared value means creating economic value through business growth while delivering social value by addressing societal issues. The lighter bottle does both: lower costs and growth for the company and less waste for local communities. This is how a bottler such as CCBJH works on packaging and recycling, its most important material issue. It is not greenwashing, because the effect is real.</p>"
         "<p><b>Remember:</b> one action, value for the company and for society.</p>",
)

# ---------------------------------------------------------------- value drivers

janei(
    "bm-vj83", tema="forretningsmodell",
    q="<p>Can a company deliver strong sales growth and still have low margins?</p>",
    ja=True,
    felle="<p>Sales growth and margins are separate value drivers. One can be strong while the other is weak.</p>",
    kort="<p><b>Yes.</b> Growth in revenue says nothing about what is left after costs. Margins must be analysed on their own.</p>",
    full="<p>The value drivers are sales growth, margins, capital and return on capital and cash flows and investment. A company can deliver revenue growth while its margin stays low or negative, as a loss-making growth company shows. That is why the analysis asks about each driver in turn: how fast sales grow, how profitable the company is, how much capital it ties up and how much cash it generates.</p>"
         "<p><b>Remember:</b> growth is not the same as profitability.</p>",
    hjelp=hjelp3(
        "The question is about how two of the value drivers relate to each other.",
        "Sales growth looks at the top line. Margins look at what is left of each unit of sales after costs.",
        "<p>Ask whether selling more guarantees earning more per unit sold.</p>",
    ),
)

janei(
    "bm-vj84", tema="forretningsmodell",
    q="<p>Is the cost of capital one of the items analysed under the margins value driver?</p>",
    ja=False,
    felle="<p>Margins are about profitability and the cost base. The cost of capital belongs with invested capital and the return on it.</p>",
    kort="<p><b>No.</b> The cost of capital is analysed under capital and return on capital, together with invested capital and the debt in the capital structure.</p>",
    full="<p>Each value driver has its own questions. Margins: how profitable the company has been (gross profit, EBIT, EBITDA, net income), what its main costs are and how flexible or fixed the cost base is. Capital and return on capital: how much invested capital the company has, what its return on capital has been, what its cost of capital is and how much debt it carries.</p>"
         "<p><b>Remember:</b> the cost of capital sits with capital, not with margins.</p>",
    hjelp=hjelp3(
        "The question is about which value driver the cost of capital is analysed under.",
        "The value drivers are sales growth, margins, capital and return on capital and cash flows and investment. Each has its own set of questions.",
        "<p>Ask whether the cost of capital is an operating cost or a required return on the money invested.</p>",
    ),
)

statisk(
    "bm-vk84", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about which items make up the value drivers in business model analysis.",
        "The value drivers are financial: how fast the top line grows, how profitable the firm is, how much capital it uses and how much cash it generates.",
        "<p>Look for the alternative that describes the business model rather than a financial driver.</p>",
    ),
    q="<p>Which of these is not one of the four value drivers?</p>",
    alternativer=[
        F("Sales growth", "This is one of the four value drivers."),
        F("Margins", "This is one of the four value drivers."),
        R("Customer value proposition"),
        F("Return on capital", "Capital and return on capital is one of the four value drivers."),
    ],
    kort="<p><b>Customer value proposition.</b> It is a component of the business model. The value drivers are sales growth, margins, capital and return on capital and cash flows and investment.</p>",
    full="<p>The four value drivers are sales growth, margins, capital and return on capital and cash flows and investment. They are the financial levers through which a business model or a sustainability issue ends up in the value of the company. The customer value proposition belongs to the description of the business model itself. It explains why customers buy, not how value shows up in the numbers.</p>"
         "<p><b>Remember:</b> sales growth, margins, capital and return on capital, cash flows.</p>",
)

statisk(
    "bm-vk85", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question gives an analyst's question and asks which value driver it belongs to.",
        "Revenue can rise because the firm sells more units or because it charges more per unit.",
        "<p>Ask which line of the income statement volume and pricing explain.</p>",
    ),
    q="<p>Asking how much comes from volume and how much from pricing belongs to which value driver?</p>",
    alternativer=[
        F("Margins", "Margins are about profitability and the cost base."),
        F("Return on capital", "Return on capital relates profit to the capital invested."),
        F("Cash flows and investment", "This driver is about operating and free cash flow."),
        R("Sales growth"),
    ],
    kort="<p><b>Sales growth.</b> Volume and pricing are the two components of growth in sales.</p>",
    full="<p>On sales growth the analyst asks what the historical growth has been and how important volume and pricing are as components. Volume growth means the company is good at boosting demand or at taking market share from competitors. Growth that comes mainly from price increases is weaker evidence and can be a warning sign. The analyst also separates long-term from short-term drivers of growth.</p>"
         "<p><b>Remember:</b> sales growth is volume plus price.</p>",
)

statisk(
    "bm-vk86", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question names a value driver and asks which analyst's question belongs to it.",
        "Margins measure how much of sales is left after costs, for example gross profit, EBIT or net income relative to sales.",
        "<p>Pick the question that is about costs.</p>",
    ),
    q="<p>Under the margins value driver, an analyst asks:</p>",
    alternativer=[
        F("How much invested capital the firm has", "This belongs to capital and return on capital."),
        R("How flexible or fixed the cost base is"),
        F("What the firm does with its free cash flow", "This belongs to cash flows and investment."),
        F("What a realistic growth rate is", "This belongs to sales growth."),
    ],
    kort="<p><b>How flexible or fixed the cost base is.</b> Margins depend on the main costs and on how they move with sales.</p>",
    full="<p>On margins the analyst asks how profitable the company has been measured by gross profit, EBIT, EBITDA and net income, which of these metrics is most meaningful for this company, what the main costs are, how flexible or fixed the cost base is and what realistic margins are going forward. Questions on invested capital, growth rates and the use of free cash flow belong to the other three value drivers.</p>"
         "<p><b>Remember:</b> margins are about profitability and the cost base.</p>",
)

statisk(
    "bm-vd82", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a company that is strong on some value drivers and weak on one. Find the weak one.",
        "There are four value drivers. One looks at the top line, one at profitability, one at the capital tied up and one at how much of profit ends up as cash once investment is paid.",
        "<p>Go through the drivers one by one: is revenue growing, is there a profit and what is left after investment?</p>",
    ),
    q="<p>A firm's sales grow 15% a year on higher volumes and it reports a profit. Heavy spending on new plants leaves almost nothing for investors. The weak value driver is:</p>",
    alternativer=[
        F("Sales growth", "Sales grow 15% a year and the growth comes from volume. This driver is strong."),
        F("Margins", "The firm reports a profit, so the scenario does not point to margins."),
        R("Cash flows and investment"),
        F("Customer value proposition", "This is a business model component, not a value driver. Rising volumes suggest it works."),
    ],
    kort="<p><b>Cash flows and investment.</b> Little of the profit is converted to free cash flow because the investment the growth needs eats it up.</p>",
    full="<p>On cash flows and investment the analyst asks to what extent profits have been converted to free cash flow, what explains the conversion rate and what the company does with its free cash flow. Free cash flow is operating cash flow after the investment the business needs. A firm can grow and be profitable and still convert little to free cash flow if growth demands heavy investment.</p>"
         "<p><b>Remember:</b> profit is not cash until the investment is paid.</p>",
)
