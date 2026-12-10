# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 8: nye formuleringer om gjesteforelesningene (tema «gjest»).
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9.

   gst-vjNN ja/nei (stil 1), gst-vkNN korte flervalg (stil 2) og gst-vdNN del III-stil
   (stil 3). Hvert spørsmål er merket med begrepet i _begrep_var8.json. Nye begreper
   (seks) står i _deler_var8.json med delemnet de hører til.

   Kilder: foilene til PwC (16.9), Folketrygdfondet (29.9), Fondsfinans (Melanie Brooks,
   oktober), DNB (13.10) og Heidelberg Materials (27.10). Gjesteforelesningene ble ikke
   tatt opp, så spørsmålene holder seg til ideene foilene selv gjør tydelige. Stammene
   viser ikke til gjesten eller kurset.

   Skrevet 10. desember 2026.
"""
from trening_lib import *  # noqa: F401,F403

G = "gjest"

# ===========================================================================
# CSRD og rapportering (PwC)
# ===========================================================================

# Begrep: CSRD scope and reporting pressure
statisk(
    "gst-vk01", tema=G, type="begrep",
    hjelp=hjelp3(
        "What CSRD asks a company to declare about its route to lower emissions.",
        "CSRD did more than standardize the sustainability statement. It made the requirements for one forward-looking "
        "climate document more explicit, so that vague long-term targets are no longer enough.",
        "<p>Ask which document shows how a firm gets from its base year to its long-term climate target.</p>",
    ),
    q="<p>CSRD has made the requirements more explicit for which forward-looking disclosure?</p>",
    alternativer=[
        R("A climate transition plan"),
        F("A green bond framework", "A green bond framework sets out how bond proceeds are used. It is an issuer's choice, not a CSRD disclosure."),
        F("A product disclosure under SFDR", "SFDR disclosures are made by financial market participants about funds, not by companies under CSRD."),
        F("A natural catastrophe model", "Catastrophe models are tools insurers use to price risk. CSRD does not require them."),
    ],
    kort="<p><b>A climate transition plan.</b> Under CSRD, fluffy targets no longer stand: the firm must show the path from "
         "base year to long-term target.</p>",
    full="<p>PwC showed that the requirements for declaring a climate transition plan have been made more explicit in "
         "CSRD, under the heading «Fluffy sustainability targets no longer stands». A transition plan links a base year, "
         "interim steps and a long-term target state to concrete actions. It is easy to confuse with SFDR disclosures, "
         "which are for funds, or with a green bond framework, which governs the use of proceeds.</p>"
         "<p><b>Remember:</b> CSRD wants a credible transition plan, not just a distant target.</p>",
)

statisk(
    "gst-vd01", tema=G, type="tolkning",
    hjelp=hjelp3(
        "How the EU Omnibus package changes which companies must report under CSRD.",
        "Before the Omnibus, CSRD was phased in over three waves that reached down to listed small and medium-sized firms. "
        "After it, only groups with many employees and a high net turnover must report.",
        "<p>Compare the firm in the scenario with the new size thresholds, then ask what follows for its reporting duty.</p>",
    ),
    q="<p>A listed firm with 600 employees and turnover well below 450 MEUR was preparing to report under CSRD's original "
      "waves. After the EU Omnibus package, this firm most likely:</p>",
    alternativer=[
        R("Falls outside the reporting duty"),
        F("Reports under ESRS from its next financial year", "This was the plan under the original waves. The Omnibus raised the thresholds above this firm's size."),
        F("Switches to SFDR product disclosures instead", "SFDR applies to financial market participants and their funds, not to an industrial firm's own reporting."),
        F("Gets a longer deadline but the same duty", "The Omnibus did more than delay: it changed which firms are in scope at all."),
    ],
    kort="<p><b>Falls outside the reporting duty.</b> After the Omnibus, CSRD applies to groups with at least 1000 "
         "employees and turnover above 450 MEUR.</p>",
    full="<p>PwC showed the scope before and after the Omnibus. Before: wave 1 (large public-interest companies), wave 2 "
         "(large companies meeting two of three size criteria) and wave 3 (listed SMEs). After: groups with at least 1000 "
         "employees and net turnover above 450 MEUR, effective from financial year 2027. The Commission estimates that 80 "
         "percent of the firms once covered fall outside. A firm can still report voluntarily. Stakeholders may still "
         "ask for data.</p><p><b>Remember:</b> Omnibus = fewer firms in scope, not a delay of the same duty.</p>",
)

# Begrep: reporting quality and best practice
janei(
    "gst-vj01", tema=G,
    q="<p>Is a high degree of standardization across national borders a pitfall for the quality of sustainability reporting?</p>",
    ja=False,
    felle="<p>The pitfall is the opposite: a low degree of standardization and different measurement methods across borders "
          "make the data harder to compare and check.</p>",
    kort="<p><b>No.</b> The pitfall is a low degree of standardization across borders, not a high one.</p>",
    full="<p>Sustainability reporting carries a high inherent risk because processes are immature and system support is "
         "weak. The pitfalls include unclear indicator definitions, a low degree of standardization across borders, many "
         "contributors with decentralized responsibility, fragmented systems, weak control of master data, manual "
         "spreadsheets and thin documentation. More standardization would reduce the risk.</p>"
         "<p><b>Remember:</b> low standardization is the problem, not high.</p>",
    hjelp=hjelp3(
        "The factors that may weaken the quality of sustainability reporting.",
        "Immature processes and weak technology support raise the inherent risk of sustainability data. The pitfalls are "
        "things that make the numbers hard to define, compare, control or recreate.",
        "<p>Ask whether more common standards would make the numbers easier or harder to compare.</p>",
    ),
)

statisk(
    "gst-vk02", tema=G, type="begrep",
    hjelp=hjelp3(
        "The four reflections on best practice in sustainability reporting.",
        "The four points each come with a short warning: consistency with financial reporting, focus on what is material, "
        "critical use of new tools and a team that combines several disciplines.",
        "<p>Find the option that goes against the idea of a shared language across disciplines.</p>",
    ),
    q="<p>Which of these is not a reflection on best practice in sustainability reporting?</p>",
    alternativer=[
        R("Leave reporting to one specialist"),
        F("Ensure consistency with financial reporting", "This is a best-practice point: consistency between financial and sustainability reporting is crucial from the start."),
        F("Remember the big picture", "This is a best-practice point: companies tend to dive into details and lose sight of the material matters."),
        F("Establish multidisciplinary teams", "This is a best-practice point: multidisciplinarity is a prerequisite for a common understanding and language."),
    ],
    kort="<p><b>Leave reporting to one specialist.</b> Best practice calls for multidisciplinary teams, not a single "
         "owner.</p>",
    full="<p>PwC's reflections on best practice: ensure consistent reporting (financial and sustainability numbers must fit "
         "from the start), remember the big picture (start with the material matters), use digital tools wisely (be critical "
         "of their weaknesses) and establish multidisciplinary teams (a common understanding and language). Handing the "
         "whole report to one specialist is the opposite of the last point.</p>"
         "<p><b>Remember:</b> consistency, big picture, wise tools, multidisciplinary teams.</p>",
)

statisk(
    "gst-vd02", tema=G, type="tolkning",
    hjelp=hjelp3(
        "What makes sustainability data unreliable inside a company.",
        "Sustainability reporting has a high inherent risk when processes are immature: unclear indicator definitions, many "
        "contributors, fragmented systems, manual spreadsheets and documentation too thin to recreate the numbers.",
        "<p>Ask whether the problem in the scenario is about what the firm claims or about how its numbers are produced.</p>",
    ),
    q="<p>A group collects energy data from 40 subsidiaries. Each site uses its own spreadsheet and its own definition of "
      "energy use. The auditor cannot recalculate the totals. This illustrates:</p>",
    alternativer=[
        R("Weak reporting processes and controls"),
        F("Greenhushing about climate performance", "Greenhushing is saying less than you do to avoid scrutiny. Here the firm reports, but its process is weak."),
        F("Greenwashing through unsupported claims", "Greenwashing is about misleading claims. The scenario describes how the data are produced, not what is claimed."),
        F("A financial materiality assessment", "A materiality assessment decides which topics to report. The problem here is the quality of the numbers."),
    ],
    kort="<p><b>Weak reporting processes and controls.</b> Unclear definitions, manual spreadsheets and "
         "poor traceability raise the inherent risk.</p>",
    full="<p>PwC listed the factors that may affect the quality of sustainability reporting: unclear definitions for each "
         "indicator, low standardization, many contributors with decentralized responsibility, fragmented systems, weak "
         "control of master data, manual spreadsheets and missing documentation that makes it hard to recreate and validate "
         "the calculations. All of them are in the scenario. Nothing suggests the firm is misleading anyone on purpose.</p>"
         "<p><b>Remember:</b> weak process = weak data, even without bad intent.</p>",
)

# Begrep: double materiality
janei(
    "gst-vj02", tema=G,
    q="<p>Can an ESG issue that does not affect a firm's finances today become financially material later?</p>",
    ja=True,
    felle="<p>Materiality is not fixed. The firm's impact on society or nature can come back to it through regulation, "
          "customers or physical change. New factors also emerge as material over time.</p>",
    kort="<p><b>Yes.</b> Dynamic materiality: impacts on society can turn into financial effects. New issues also "
         "become material over time.</p>",
    full="<p>Fondsfinans described double and dynamic materiality. Double: how ESG factors affect the company and how the "
         "company affects the environment and society. Dynamic: the external impact «could in turn impact the company». "
         "What counts as material also changes over time as new factors emerge. Water use is a typical example: first a local "
         "impact, later a cost or a licence problem.</p>"
         "<p><b>Remember:</b> today's impact can be tomorrow's financial risk.</p>",
    hjelp=hjelp3(
        "Whether materiality can change over time.",
        "Double materiality looks both ways: from the world to the firm and from the firm to the world. A dynamic view adds "
        "that the two directions are linked and shift over time.",
        "<p>Ask how a firm's impact on others could come back to the firm itself.</p>",
    ),
)

janei(
    "gst-vj03", tema=G,
    q="<p>Does CSRD ask companies to assess materiality from the investor's financial side only?</p>",
    ja=False,
    felle="<p>CSRD rests on double materiality. A topic is reported if it is material from the financial side or from the "
          "impact side, so impacts on people and nature count even when they do not affect profits.</p>",
    kort="<p><b>No.</b> CSRD uses double materiality: financial materiality and impact materiality both decide what is "
         "reported.</p>",
    full="<p>PwC's overview of CSRD puts double materiality at the centre, with the handling of impacts, risks and "
         "opportunities (IRO). Risks and opportunities are the financial side. Impacts are the firm's effects on people and "
         "the environment. A financial-only lens is closer to ISSB, which serves investors.</p>"
         "<p><b>Remember:</b> CSRD = double materiality, not financial materiality alone.</p>",
    hjelp=hjelp3(
        "The materiality principle behind CSRD reporting.",
        "Materiality can be judged from the investor's side (how sustainability affects the firm) or from society's side "
        "(how the firm affects people and nature). Reporting standards differ in which sides they require.",
        "<p>Recall which of the two sides CSRD asks for.</p>",
    ),
)

statisk(
    "gst-vk03", tema=G, type="begrep",
    hjelp=hjelp3(
        "The difference between the two sides of double materiality.",
        "The financial side asks how ESG factors create risks and opportunities for the business. The other side asks what "
        "consequences the company's activities have for the environment and society.",
        "<p>For each option, ask who is affected: the firm or someone outside it.</p>",
    ),
    q="<p>Which question belongs to financial materiality rather than impact materiality?</p>",
    alternativer=[
        R("How could a carbon tax raise our costs?"),
        F("How do our emissions affect local air quality?", "This asks what the firm does to its surroundings. That is the impact side."),
        F("How does our water use affect nearby farmers?", "This asks how the firm affects others. That is the impact side."),
        F("How do our wages affect workers' living standards?", "This asks about the firm's effect on people. That is the impact side."),
    ],
    kort="<p><b>How could a carbon tax raise our costs?</b> It asks how an ESG factor affects the firm, which is the financial "
         "side.</p>",
    full="<p>Fondsfinans set out several ways to think about materiality. Financial materiality: how ESG factors affect the "
         "company, creating risks and opportunities needed to understand its financial position and valuation. Material or "
         "salient for the environment or society: what the company's activities do to others, which may not be directly "
         "financially material. Double materiality covers both.</p>"
         "<p><b>Remember:</b> outside-in = financial; inside-out = impact.</p>",
)

statisk(
    "gst-vk04", tema=G, type="begrep",
    hjelp=hjelp3(
        "The role of the double materiality assessment in CSRD reporting.",
        "The first CSRD reports showed that material topics differ across sectors. The materiality assessment also helped "
        "make each report relevant for its sector.",
        "<p>Ask what would differ between a bank's report and a cement maker's report.</p>",
    ),
    q="<p>In CSRD reporting, the double materiality assessment is used to decide:</p>",
    alternativer=[
        R("Which sustainability topics are disclosed"),
        F("Which SFDR article the firm belongs to", "SFDR articles classify funds, not companies reporting under CSRD."),
        F("The ESG rating that external data providers assign", "Ratings are set by external providers with their own methods, not by the firm's CSRD assessment."),
        F("How much assurance the auditor must give", "The level of assurance follows from the rules, not from the materiality assessment."),
    ],
    kort="<p><b>Which sustainability topics are disclosed.</b> The assessment picks the material topics, so reports differ "
         "by sector.</p>",
    full="<p>PwC: the first 250 CSRD reports show a distinction between material topics across sectors. The materiality "
         "assessment has also helped make the reports relevant for their sector. Under ESRS, the general disclosures are always "
         "given, while topical standards such as climate, own workforce or business conduct are reported where the "
         "assessment finds them material from the financial or the impact side.</p>"
         "<p><b>Remember:</b> the materiality assessment decides the content of the statement.</p>",
)

statisk(
    "gst-vd03", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Recognising when both directions of materiality are present.",
        "An issue can be material because it affects the firm's cash flows or licence to operate, because the firm's activity "
        "affects people or nature, or both at once.",
        "<p>Check the scenario for an effect on the firm and an effect by the firm, then pick the concept that covers what you "
         "find.</p>",
    ),
    q="<p>A brewery in a dry region faces stricter water permits that could cut output. Its own water use also lowers "
      "groundwater for nearby farms. Considering both effects together is:</p>",
    alternativer=[
        R("Double materiality"),
        F("Financial materiality alone", "Financial materiality covers the permit risk to the brewery, but not its effect on the farms."),
        F("Societal salience alone", "Salience for society covers the effect on the farms, but not the risk to the brewery's output."),
        F("Transition risk", "Transition risk is a financial risk from policy, technology or market shifts. It is one side of the picture only."),
    ],
    kort="<p><b>Double materiality.</b> The permit risk is financial; the harm to farms is the impact side. Both together is "
         "double materiality.</p>",
    full="<p>Fondsfinans used water as an example of a (double) material ESG risk. Financial materiality asks how an ESG factor "
         "affects the firm: here stricter permits threaten output. The impact side asks what the firm's activity does to "
         "the environment and society: here lower groundwater for farmers. Double materiality looks at both. Dynamic "
         "materiality adds that the second can feed back into the first.</p>"
         "<p><b>Remember:</b> both directions at once = double materiality.</p>",
)

# Begrep: beyond compliance reporting
janei(
    "gst-vj04", tema=G,
    q="<p>Is it better to build sustainability into the core business strategy than to run a separate sustainability "
      "strategy beside it?</p>",
    ja=True,
    felle="<p>A separate sustainability strategy tends to sit with “other activities” that get less focus. The aim is a "
          "sustainable strategy for the core business.</p>",
    kort="<p><b>Yes.</b> The goal is a sustainable strategy, with sustainability inside the core business, not a side "
         "strategy that gets little focus.</p>",
    full="<p>PwC contrasted two pictures. In one, the core business strategy gets high focus and a separate sustainability "
         "strategy sits among other activities with less focus. In the other, sustainability is integrated into the strategy "
         "itself. Stakeholders want specific goals and actions, not «we have a focus on sustainability».</p>"
         "<p><b>Remember:</b> sustainable strategy, not a sustainability strategy on the side.</p>",
    hjelp=hjelp3(
        "Where sustainability should sit in a company's strategy.",
        "Activities with high focus are the core business. Other activities get less focus. The question is where "
        "sustainability ends up.",
        "<p>Ask which placement gives sustainability management attention.</p>",
    ),
)

janei(
    "gst-vj05", tema=G,
    q="<p>Is ESG reporting mainly a compliance exercise, kept separate from how the business is steered?</p>",
    ja=False,
    felle="<p>ESG reporting and steering is more than compliance. The same data can support monitoring, operational decisions "
          "and strategy.</p>",
    kort="<p><b>No.</b> «You cannot manage what you don't measure»: ESG data should also support monitoring and steering.</p>",
    full="<p>PwC drew a ladder from compliance with regulatory requirements (looking back: what has happened?) to transparency "
         "and insights (monitoring: what happens right now?) to operative decision support and strategic decision-making "
         "(steering: what will happen?). The added value grows up the ladder. Surveys showed that firms which use the "
         "reporting process to inform other operations value it most.</p>"
         "<p><b>Remember:</b> report, monitor, steer.</p>",
    hjelp=hjelp3(
        "What sustainability data can be used for beyond meeting the rules.",
        "Reporting looks back. Monitoring looks at the present. Steering looks forward and uses the data in operational and "
        "strategic decisions.",
        "<p>Ask whether the data stop at the report or feed into decisions.</p>",
    ),
)

statisk(
    "gst-vk05", tema=G, type="begrep",
    hjelp=hjelp3(
        "The time perspective of each stage when ESG data move from reporting to steering.",
        "Reporting is retrospective. Monitoring follows what is going on now. Steering is a forecast that feeds decisions.",
        "<p>Match steering to the time it looks at.</p>",
    ),
    q="<p>When ESG data are used for steering rather than reporting, they mainly answer:</p>",
    alternativer=[
        R("What will happen?"),
        F("What has happened?", "This is the retrospective question of reporting, the starting point of the ladder."),
        F("What happens right now?", "This is the question of monitoring, the middle step."),
        F("Who is to blame?", "None of the stages is about blame. The ladder runs from past to present to future."),
    ],
    kort="<p><b>What will happen?</b> Steering is forward-looking: forecasts that support operational and strategic "
         "decisions.</p>",
    full="<p>PwC's ladder: compliance reporting is retrospective (what has happened?), transparency and monitoring track the "
         "present (what happens right now?). Operative and strategic decision support look ahead (what will happen?). "
         "Examples of steering are supplier screening, portfolio simulations and re-evaluating the product portfolio on ESG "
         "value drivers.</p><p><b>Remember:</b> report = past, monitor = now, steer = future.</p>",
)

statisk(
    "gst-vd04", tema=G, type="tolkning",
    hjelp=hjelp3(
        "The level on the ladder from ESG compliance to ESG steering.",
        "The ladder runs from regulatory compliance, through transparency and insights, to operative decision support and "
        "finally to decisions on the firm's long-term direction and portfolio.",
        "<p>Ask whether the decision in the scenario is a day-to-day choice or a choice about the firm's direction.</p>",
    ),
    q="<p>A shipping firm uses its emissions data to simulate how different fleet investments would change future margins "
      "and emissions. It then reshapes its route portfolio. This use of ESG data is:</p>",
    alternativer=[
        R("Strategic decision-making"),
        F("Compliance with regulatory requirements", "Compliance is regular external reporting of what has happened. The scenario looks forward."),
        F("Transparency and insights", "Transparency tracks targets against actuals as they happen. It does not reshape the portfolio."),
        F("Operative decision support", "Operative support puts ESG into day-to-day choices, such as screening suppliers. This is a long-term portfolio choice."),
    ],
    kort="<p><b>Strategic decision-making.</b> Portfolio simulations and reshaping the long-term direction are the top step "
         "of the ladder.</p>",
    full="<p>PwC: strategic decision-making means integrating ESG into decisions on initiatives and long-term business "
         "direction, with portfolio simulations of the impact of actions. It also means re-evaluating the product portfolio or supply "
         "chain on ESG value drivers. Operative decision support is one step below: ESG in operational decisions such as "
         "supplier screening. Both go beyond compliance.</p>"
         "<p><b>Remember:</b> simulations of future portfolios = strategic steering.</p>",
)

# ===========================================================================
# ESG og avkastning (Folketrygdfondet, Fondsfinans, Heidelberg Materials)
# ===========================================================================

# Begrep: active ownership tools
janei(
    "gst-vj06", tema=G,
    q="<p>Does a shareholder seat on a company's nomination committee let the investor appoint the chief executive?</p>",
    ja=False,
    felle="<p>A nomination committee proposes candidates for the board, which the general meeting elects. The board, not the "
          "nomination committee, hires the chief executive.</p>",
    kort="<p><b>No.</b> The nomination committee shapes the board's composition. The board appoints the chief executive.</p>",
    full="<p>Nomination committees are one of six active ownership tools a large Norwegian investor uses, next to "
         "expectations, company dialogue, voting, ethical exclusions and contributing to well-functioning markets. Its "
         "message was that boards need strong expertise and composition. The investor influences who sits on the board. "
         "Running the company, including choosing the chief executive, is the board's job.</p>"
         "<p><b>Remember:</b> nomination committee → board; board → chief executive.</p>",
    hjelp=hjelp3(
        "What an investor can influence through a nomination committee.",
        "In Norwegian companies, the nomination committee proposes board members to the general meeting. The division of "
        "roles between owners, board and management still applies.",
        "<p>Follow the chain: who elects the board and who hires the management?</p>",
    ),
)

statisk(
    "gst-vk06", tema=G, type="begrep",
    hjelp=hjelp3(
        "The difference between active ownership and portfolio choices.",
        "Active ownership means using the rights and position of an owner to influence the company: expectations, dialogue, "
        "voting, board nominations and, as a last step, exclusion. Choosing how much to hold is a different decision.",
        "<p>Find the option that changes the investor's own portfolio but says nothing to the company.</p>",
    ),
    q="<p>Which of these is not an active ownership tool?</p>",
    alternativer=[
        R("Overweighting the stock in the portfolio"),
        F("Voting at the company's general meetings", "Voting is a core ownership tool: the owner uses its rights to shape decisions."),
        F("Regular dialogue with company management", "Company dialogue is an ownership tool: the owner raises issues directly with the firm."),
        F("Proposing board candidates", "Proposing board members through a nomination committee is an ownership tool."),
    ],
    kort="<p><b>Overweighting the stock in the portfolio.</b> It is a position-sizing choice in the portfolio, not a way "
         "to influence the company.</p>",
    full="<p>A large Norwegian investor lists six active ownership tools: expectations, company dialogue, voting, nomination "
         "committees, ethical exclusions and contribution to well-functioning markets. They are integrated into its "
         "management because its return depends on good company results and on efficient markets. Overweighting a stock is "
         "an investment decision. It sends no message to the company.</p>"
         "<p><b>Remember:</b> ownership tools act on the company; weights act on the portfolio.</p>",
)

statisk(
    "gst-vd05", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Recognising which active ownership tools an investor is using.",
        "A large owner has six tools: expectations, company dialogue, voting, nomination committees, ethical exclusions and "
        "contribution to well-functioning markets. Each works in a different way.",
        "<p>Ask what the fund actually does in the scenario: write, meet, vote, nominate or exclude?</p>",
    ),
    q="<p>A pension fund that is a top-three owner in many listed firms sends each firm a written statement of its views on "
      "capital structure, anti-corruption, climate and executive pay. It then follows up in meetings. Which tools is it using?</p>",
    alternativer=[
        R("Expectations and company dialogue"),
        F("Voting and shareholder proposals", "No vote or proposal is mentioned. The fund writes to the firms and meets them."),
        F("Nomination committee work", "Nomination committees shape the board. The scenario is about written views and meetings."),
        F("Ethical exclusion and divestment", "Exclusion removes a firm from the portfolio. Here the fund keeps its stakes."),
    ],
    kort="<p><b>Expectations and company dialogue.</b> A written expectation document, followed up in meetings with the "
         "companies.</p>",
    full="<p>Folketrygdfondet, the largest institutional investor on Oslo Børs, publishes an expectation document covering "
         "strategy, capital structure and financial targets, anti-corruption, human and labour rights, climate, nature and "
         "remuneration. Companies and other shareholders look for its opinion. It then holds hundreds of meetings a year. "
         "Its approach: prioritize engagement, since «we know the companies and they know us».</p>"
         "<p><b>Remember:</b> written expectations plus meetings = expectations and dialogue.</p>",
)

# Begrep: from ESG issue to valuation
janei(
    "gst-vj07", tema=G,
    q="<p>Is an ESG issue financially material to investors if it touches only the firm's reputation, not its cash flows, "
      "assets or licence to operate?</p>",
    ja=False,
    felle="<p>Reputation alone is not enough. The test is whether the issue touches the business model's cash flows, assets "
          "or licence to operate.</p>",
    kort="<p><b>No.</b> An issue is material when it touches cash flows, assets or the licence to operate, not just "
         "reputation.</p>",
    full="<p>The first of four questions from ESG issue to investment decision is «Is it material?», with the test: «Does the "
         "issue touch this business model's cash flows, assets or licence to operate, not just its reputation?» Only then "
         "does the analyst ask which channel, whether it is priced and what to do. A reputational issue can of course turn "
         "into a cash flow issue, for example through lost customers.</p>"
         "<p><b>Remember:</b> material = touches cash flows, assets or licence to operate.</p>",
    hjelp=hjelp3(
        "The test for whether an ESG issue matters to an investor.",
        "The test asks whether the issue reaches the business model itself: the money coming in and going out, what the firm "
        "owns, or its right to operate.",
        "<p>Ask whether the issue in the stem reaches any of these.</p>",
    ),
)

statisk(
    "gst-vk07", tema=G, type="begrep",
    hjelp=hjelp3(
        "The second step in the four questions from ESG issue to investment decision.",
        "Once an issue is found to be material, the analyst traces it to a specific line in the financial model: revenue, "
        "margins, capex, working capital, cost of capital or market access.",
        "<p>Pick the option that is about the financial model, not about ratings or labels.</p>",
    ),
    q="<p>In the step “Which channel?”, an analyst works out:</p>",
    alternativer=[
        R("Which financial line the issue moves"),
        F("Which ESG data provider to trust", "Choosing a data provider is not one of the four questions. The step is about the financial model."),
        F("Which stakeholder raised the issue", "Who raised the issue matters little here. The step asks where it hits the numbers."),
        F("Which SFDR article the fund falls under", "The fund's SFDR article is a regulatory label, not a channel into the company's value."),
    ],
    kort="<p><b>Which financial line the issue moves.</b> Revenue, margins, capex, working capital, cost of capital or "
         "regulatory and market access.</p>",
    full="<p>The four questions: Is it material? Which channel? Is it priced? What do we do? The channel step links the ESG "
         "issue to the valuation: revenue, margins, capex, working capital, cost of capital or regulatory and market access. "
         "In the Darling case, heat lowered yields (revenue) and raised cooling costs (margins). This is the cash flow and "
         "cost of capital logic of ESG integration.</p>"
         "<p><b>Remember:</b> channel = where in the numbers the issue lands.</p>",
)

statisk(
    "gst-vk08", tema=G, type="begrep",
    hjelp=hjelp3(
        "The last of the four questions from ESG issue to investment decision.",
        "When an issue is material and not fully priced, the investor chooses among responses that change its exposure or "
        "the company's behaviour.",
        "<p>Find the option that is an action an investor can take in its own portfolio or with management.</p>",
    ),
    q="<p>An analyst finds that an ESG risk is material and not yet priced. Which response fits the step “What do we do?”</p>",
    alternativer=[
        R("Cut the position size"),
        F("Ask the rating agency to rescore it", "Ratings are set by the providers. Asking for a new score does not change the exposure."),
        F("Move the fund to Article 9", "A fund's SFDR article follows its objective, not a single holding's risk."),
        F("Treat it as reputational noise", "The analyst has already found the risk material. Ignoring it contradicts that finding."),
    ],
    kort="<p><b>Cut the position size.</b> The responses are position size, engagement, diversification, a watch trigger or "
         "exit.</p>",
    full="<p>Step four, «What do we do?», lists position size, engage with management, diversify the exposure, set a watch "
         "trigger, or exit. Step three, «Is it priced?», comes first: hidden risks are cheap to own until they are not. Only "
         "a risk that is material and not priced calls for action. The portfolio takeaways add «engage before you exit».</p>"
         "<p><b>Remember:</b> size, engage, diversify, watch or exit.</p>",
)

statisk(
    "gst-vd06", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Why a small physical climate shock can hit earnings hard.",
        "When a large part of the cost base is fixed, a drop in sales falls almost straight through to EBITDA. The effect on "
        "profit is then larger in percentage terms than the effect on sales.",
        "<p>Look at what stays the same in the scenario when sales fall.</p>",
    ),
    q="<p>Heat waves spoil a collector's raw material, so it sells less fat and protein from the same intake. Its fleet and "
      "plants make costs largely fixed. Why does EBITDA fall more than sales?</p>",
    alternativer=[
        R("Operating leverage"),
        F("A higher cost of capital", "The cost of capital affects the discount rate, not EBITDA in a given year."),
        F("Formula-based procurement prices", "Formula-based procurement shares some risk with suppliers. It softens the hit."),
        F("Double materiality of the heat", "Double materiality is about what to report. It does not explain the size of the profit drop."),
    ],
    kort="<p><b>Operating leverage.</b> With fixed costs, small yield losses hit EBITDA "
         "disproportionately.</p>",
    full="<p>In the Darling Ingredients case, warm weather lowers raw material quality and yields. The firm has a large "
         "collection fleet and a substantial fixed cost base. In the illustrative numbers, a 3% yield loss plus one point of "
         "extra cost cut EBITDA by about a quarter. This is how a physical climate risk reaches the investment case through "
         "the margin channel. Formula-based procurement is a mitigant.</p>"
         "<p><b>Remember:</b> high fixed costs magnify small sales losses.</p>",
)

# Begrep: ESG and financial return
janei(
    "gst-vj08", tema=G,
    q="<p>Does investing in ESG issues create financial value whether or not those issues are material to the firm?</p>",
    ja=False,
    felle="<p>Materiality is the prerequisite. The outperformance was found for firms investing in material ESG issues.</p>",
    kort="<p><b>No.</b> Materiality is a prerequisite for financial value creation: the evidence is about material issues.</p>",
    full="<p>A slide titled «Materiality: prerequisite for financial value creation» quoted Serafeim and co-authors: firms "
         "making investments on material ESG issues outperform their peers in risk-adjusted stock returns, sales growth and "
         "margin growth. Spending on issues that do not matter for the business model has no such support. This is why "
         "financial investors start by asking whether an issue is material.</p>"
         "<p><b>Remember:</b> material ESG, not any ESG.</p>",
    hjelp=hjelp3(
        "The link between ESG investment and financial performance.",
        "The evidence used to justify ESG integration on financial grounds is not about ESG in general. It is about a "
        "particular kind of ESG issue.",
        "<p>Ask what kind of ESG issue the evidence covers.</p>",
    ),
)

statisk(
    "gst-vk09", tema=G, type="begrep",
    hjelp=hjelp3(
        "What separates a financial approach to ESG from a values-based one.",
        "An investor whose objective is the highest possible return over time uses ESG because it affects risk and return. "
        "A values-based investor acts on ethical views, even at some cost.",
        "<p>Ask which option still makes sense if the investor cared only about money.</p>",
    ),
    q="<p>A financial approach to ESG differs from a values-based approach in that it:</p>",
    alternativer=[
        R("Treats ESG as a driver of risk and return"),
        F("Excludes firms that break ethical norms", "Exclusion on ethical norms is a values-based tool. A financial investor uses ESG for its effect on risk and return."),
        F("Accepts lower returns in exchange for social impact", "Accepting lower returns for impact is the values side."),
        F("Follows the beneficiaries' moral views", "Following owners' moral views is the values side."),
    ],
    kort="<p><b>Treats ESG as a driver of risk and return.</b> ESG matters because it affects value, not because of values.</p>",
    full="<p>Folketrygdfondet described its approach as a financial approach to ESG with the objective of the highest possible "
         "return over time. ESG is integrated into the investment process because material issues affect cash flows and "
         "risk. This is Starks' «value» side. Exclusion on ethical grounds and accepting lower returns are the «values» side. "
         "Edmans makes the same point: considering long-term factors is simply investing.</p>"
         "<p><b>Remember:</b> financial approach = ESG for value, not for values.</p>",
)

statisk(
    "gst-vd07", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Telling apart two reasons for selling a stock on ESG grounds.",
        "An investor can sell because a firm breaks an ethical norm, whatever the price. Or it can sell because the firm "
        "carries an ESG risk that the market has not priced and that may hurt returns.",
        "<p>Read the motive in the scenario: ethics or expected return?</p>",
    ),
    q="<p>A fund sells stocks whose climate and human rights exposure it judges unpriced and likely to hurt returns. Years later "
      "it finds the sales slightly raised its equity return. This is:</p>",
    alternativer=[
        R("Risk-based divestment"),
        F("Ethical exclusion", "Ethical exclusion removes firms for breaking norms, whatever the return. The motive here is financial risk."),
        F("Thematic investing", "Thematic investing buys exposure to a theme. The fund is selling, not buying a theme."),
        F("Best-in-class selection", "Best-in-class picks the top ESG scorers in each sector. The scenario is about selling specific risks."),
    ],
    kort="<p><b>Risk-based divestment.</b> The fund sells for financial risk reasons and the effect on return can be "
         "measured.</p>",
    full="<p>Fondsfinans showed NBIM's numbers: since 2012, risk-based divestments raised the cumulative return on equity "
         "management by 0.64 percentage points (about 0.02 per year). Those linked to climate change and human rights "
         "added 0.30 and 0.16. The effect is small but positive. Ethical exclusions differ: they follow norms, not expected "
         "returns.</p><p><b>Remember:</b> risk-based divestment = sell unpriced ESG risk for return reasons.</p>",
)

# Begrep: green premium
janei(
    "gst-vj09", tema=G,
    q="<p>Is the green premium the lower return investors accept for holding green assets?</p>",
    ja=False,
    felle="<p>That is the greenium. The green premium is the extra cost of a lower-carbon product or material compared with "
          "the conventional one.</p>",
    kort="<p><b>No.</b> That is the greenium. The green premium is the extra cost of lower-carbon materials and products.</p>",
    full="<p>Two terms that are easy to mix up. The greenium is a pricing effect in capital markets: investors accept a lower "
         "yield on green bonds or green assets. The green premium is a product cost: low-carbon steel, recycled copper or "
         "near-zero cement cost more to make. The question for investors is who pays it: customer, regulator or "
         "shareholder.</p><p><b>Remember:</b> greenium = lower return; green premium = higher product cost.</p>",
    hjelp=hjelp3(
        "The meaning of the green premium.",
        "One green term belongs to capital markets and the required return on green assets. The other belongs to the real "
        "economy and what low-carbon products cost to make.",
        "<p>Ask whether the green premium is about investors or about products.</p>",
    ),
)

janei(
    "gst-vj34", tema=G,
    q="<p>Besides cutting emissions, can recycled metal inputs help a firm secure supply and set its products apart?</p>",
    ja=True,
    felle="<p>Material choices are more than a cost question. Recycled inputs and long-term contracts can protect supply "
          "and low-carbon products can earn a premium from customers who value them.</p>",
    kort="<p><b>Yes.</b> Material intensity is a margin, supply-security and product-differentiation issue at once.</p>",
    full="<p>In the Prysmian and Vestas case, copper and steel were framed as a margin, supply-security and "
         "product-differentiation issue. Long-term scrap and cathode contracts protect volumes. Low-carbon products "
         "can earn a premium if someone pays for it. The green premium is a cost today that may buy security of supply "
         "and a stronger product tomorrow.</p><p><b>Remember:</b> the green premium is weighed against supply and "
         "differentiation.</p>",
    hjelp=hjelp3(
        "Whether paying extra for lower-carbon materials can pay off for a firm.",
        "The extra cost of lower-carbon materials hits margins. The same choice can affect how secure the firm's supply is "
        "and how its products compare with rivals'.",
        "<p>List what the firm gets in return for the higher cost.</p>",
    ),
)

statisk(
    "gst-vk10", tema=G, type="begrep",
    hjelp=hjelp3(
        "Who bears the extra cost of lower-carbon materials.",
        "Low-carbon products can earn a premium if someone pays for it: the customer, a regulator or public fund, or the "
        "shareholder.",
        "<p>Remove the two payers named in the stem and ask who is left inside the firm.</p>",
    ),
    q="<p>If neither customers nor regulators pay the green premium, who bears it?</p>",
    alternativer=[
        R("Shareholders, through lower margins"),
        F("Bondholders, through higher coupons", "Higher coupons are paid by the firm to bondholders. They do not carry the product cost."),
        F("Suppliers, through lower metal prices", "Metal prices are set in the market. Low-carbon inputs usually cost the firm more, not less."),
        F("Rating agencies, through better scores", "Rating agencies do not pay any part of a firm's costs."),
    ],
    kort="<p><b>Shareholders, through lower margins.</b> If the price cannot be raised, the firm absorbs the extra cost.</p>",
    full="<p>In the Prysmian and Vestas case the question was: «Should a company accept lower margins today for lower-carbon "
         "materials? Who should pay the green premium: customer, regulator or shareholder?» On one cable link a regulator's "
         "innovation fund paid. Vestas offered low-emission steel towers as a customer option. When no one else pays, the "
         "cost lands in the margin.</p><p><b>Remember:</b> customer, regulator or shareholder pays.</p>",
)

statisk(
    "gst-vd08", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Recognising who pays the extra cost of a low-carbon product.",
        "Low-carbon materials such as recycled copper usually cost more than conventional ones. The extra cost can be "
        "passed to the customer, covered by public money or absorbed by the producer.",
        "<p>Identify who covers the extra cost in the scenario.</p>",
    ),
    q="<p>A public energy authority's innovation fund covers the extra cost of a power cable made from certified recycled "
      "copper. This is an example of:</p>",
    alternativer=[
        R("A regulator paying the green premium"),
        F("The greenium lowering the cost of debt", "The greenium is a lower required return on green assets. No debt is involved here."),
        F("The customer paying the green premium", "The customer is not the payer here. A public fund covers the extra cost."),
        F("Bondholders paying the green premium", "Bondholders lend money and receive coupons. They do not cover product costs."),
    ],
    kort="<p><b>A regulator paying the green premium.</b> The low-carbon cable costs more and public money covers the "
         "difference.</p>",
    full="<p>Prysmian's EGL2 link uses fully recycled copper, certified by EPD rather than mass balance. The green premium was "
         "paid by Ofgem's innovation fund. This is one of three possible payers: the customer, the regulator or the "
         "shareholder through lower margins. Investors look for who pays, because a premium nobody pays erodes margins.</p>"
         "<p><b>Remember:</b> green premium = extra cost; ask who pays.</p>",
)

# Begrep (nytt): investor motivations for ESG
janei(
    "gst-vj10", tema=G,
    q="<p>Can a fund manager lose clients and face legal risk by ignoring ESG risks it has promised to manage?</p>",
    ja=True,
    felle="<p>If the client's terms require ESG integration, failing to manage ESG risks breaks the agreement, whatever the "
          "effect on returns.</p>",
    kort="<p><b>Yes.</b> From the asset owner's side, failing to manage promised ESG risks can lead to outflows, reputational "
         "damage and legal consequences.</p>",
    full="<p>Fondsfinans listed three perspectives for investment managers. Financial: material ESG factors can, but do not "
         "always, lead to outperformance. Asset owner or mandate: if the mandate requires ESG integration, failing to manage "
         "ESG risks and opportunities could lead to outflows, reputational damage and legal consequences. Regulatory: rules "
         "make ESG part of the licence to operate.</p>"
         "<p><b>Remember:</b> the mandate itself can make ESG necessary.</p>",
    hjelp=hjelp3(
        "Why investment managers work with ESG even apart from returns.",
        "Managers face pressure from three sides: the financial case, the terms set by their clients and the rules set by "
        "regulators.",
        "<p>Ask what happens when a manager does not do what its client agreement says.</p>",
    ),
)

janei(
    "gst-vj11", tema=G,
    q="<p>From the financial perspective, is ESG integration justified mainly by the investor's own ethical values?</p>",
    ja=False,
    felle="<p>The financial perspective is about value, not values: material ESG factors can affect risk and return.</p>",
    kort="<p><b>No.</b> The financial perspective rests on material ESG factors affecting risk and return.</p>",
    full="<p>The financial perspective says that integrating material ESG factors in company analysis can, but does not "
         "always, lead to outperformance. At company level, ESG can raise operational efficiency, innovation and access to "
         "capital and reduce resource costs, supply chain risk and fines. Ethical values are a separate motive. In Starks' "
         "terms this is value, not values.</p><p><b>Remember:</b> financial perspective = ESG for value.</p>",
    hjelp=hjelp3(
        "The financial reason for an investor to consider ESG.",
        "Investors can have several motives for ESG: return and risk, client mandates, regulation or ethics. The financial "
        "perspective is only one of them.",
        "<p>Ask what the financial perspective cares about.</p>",
    ),
)

statisk(
    "gst-vk11", tema=G, type="begrep",
    hjelp=hjelp3(
        "The company-level effects that explain why financial investors care about ESG.",
        "Good ESG management can increase some things, such as efficiency, innovation and access to capital. It can reduce "
        "others, such as resource costs, supply chain risk, reputational damage and fines.",
        "<p>Sort the options into those ESG raises and those it lowers.</p>",
    ),
    q="<p>At the company level, good ESG management is expected to reduce:</p>",
    alternativer=[
        R("Employee turnover"),
        F("Access to capital", "Good ESG management is expected to increase access to capital, customers and markets."),
        F("Brand value", "Brand value is on the list of things ESG can increase."),
        F("Operational efficiency", "Operational efficiency is on the list of things ESG can increase."),
    ],
    kort="<p><b>Employee turnover.</b> ESG can reduce turnover, resource costs, supply chain risk and fines and raise "
         "efficiency and access to capital.</p>",
    full="<p>Fondsfinans split the material impacts of ESG into two lists. Increased: operational efficiency, risk mitigation, "
         "innovation, brand value, employee attraction and retention, access to capital, customers and markets. Reduced: "
         "costs of resource use, risk of the business model becoming obsolete, reputational damage, supply chain risk, "
         "employee turnover and risk of fines. Both lists are channels to cash flows and risk.</p>"
         "<p><b>Remember:</b> ESG raises efficiency and access; it lowers costs, risks and turnover.</p>",
)

statisk(
    "gst-vk12", tema=G, type="begrep",
    hjelp=hjelp3(
        "The difference between two non-financial pressures on investment managers.",
        "One pressure comes from the people whose money is managed and the terms they set. The other comes from public "
        "authorities and the rules they make.",
        "<p>Ask where the asset owner's pressure is written down.</p>",
    ),
    q="<p>Under the asset owner perspective, the pressure on a fund manager to manage ESG comes from:</p>",
    alternativer=[
        R("The client's investment mandate"),
        F("New disclosure laws", "Disclosure laws are the regulatory perspective."),
        F("ESG rating providers' scores", "Rating providers are data sources, not one of the three perspectives."),
        F("Competing fund managers' marketing claims", "Competitors are not one of the three perspectives on why managers consider ESG."),
    ],
    kort="<p><b>The client's investment mandate.</b> If the mandate stipulates ESG integration, the manager must deliver it.</p>",
    full="<p>The three perspectives: financial (ESG can improve risk-adjusted returns), asset owner or mandate (the client's "
         "mandate stipulates ESG integration and failing it brings outflows and legal risk) and regulatory (rules make ESG "
         "part of the licence to operate and add complexity and cost). The asset owner perspective is contractual. The "
         "regulatory one is legal.</p><p><b>Remember:</b> asset owner = mandate; regulator = law.</p>",
)

statisk(
    "gst-vk13", tema=G, type="begrep",
    hjelp=hjelp3(
        "Which of the three perspectives makes ESG part of an investor's licence to operate.",
        "The three perspectives are financial, asset owner or mandate and regulatory. One of them turns ESG from a "
        "nice-to-have into a requirement for doing business at all, while raising costs.",
        "<p>Ask which source of pressure applies to every manager, whatever its clients want.</p>",
    ),
    q="<p>The view that ESG has become part of an investment manager's licence to operate, not a nice-to-have, comes from the:</p>",
    alternativer=[
        R("Regulatory perspective"),
        F("Financial perspective", "The financial perspective is about outperformance, which may or may not happen."),
        F("Asset owner perspective", "The asset owner perspective depends on what a client's mandate says, so it does not apply to every manager."),
        F("Impact perspective", "Impact, or making a difference, is a desired outcome, not one of the three perspectives."),
    ],
    kort="<p><b>Regulatory perspective.</b> Growing ESG regulation makes it part of investors' licence to operate.</p>",
    full="<p>Fondsfinans: «Increasing regulation on ESG and sustainability are making this part of investors' license to "
         "operate rather than a nice-to-have». It also increases operational and analytical complexity and costs. Around "
         "868 ESG regulations existed globally by 2022, most of them in Europe. SFDR is the main example for fund "
         "managers.</p><p><b>Remember:</b> regulation turns ESG into a licence to operate.</p>",
)

statisk(
    "gst-vd09", tema=G, type="tolkning",
    hjelp=hjelp3(
        "How an investor's ESG strategy follows from its goals.",
        "There is no one-size-fits-all way to integrate ESG. The starting question is what the investor is trying to "
        "achieve: compliance, higher returns, lower risk, thematic exposure, positive impact or a mix.",
        "<p>Compare what the two funds want, then ask what that says about ESG strategies.</p>",
    ),
    q="<p>Two funds both say they integrate ESG. One wants to cut downside risk in a broad index portfolio. The other wants "
      "exposure to firms whose products drive the energy transition. This shows that:</p>",
    alternativer=[
        R("ESG strategy follows the investor's goal"),
        F("One of the two is not really integrating ESG", "Both goals are legitimate reasons to integrate ESG."),
        F("Both must be classified as Article 9 funds", "Article 9 requires a sustainable investment objective, which neither goal implies by itself."),
        F("Their ESG ratings will rank firms the same way", "Ratings diverge across providers. And the two funds ask different questions."),
    ],
    kort="<p><b>ESG strategy follows the investor's goal.</b> No one-size-fits-all: start with the goal and "
         "the resources.</p>",
    full="<p>Fondsfinans: «No one-size-fits-all approach (SORRY!)». Start with the question «What are you trying to achieve?»: "
         "regulatory or mandate compliance, increased returns, risk reduction, thematic exposure, positive impact or several "
         "at once and what resources you have. The strategy then depends on the organization and its mandate. Risk "
         "reduction points towards integration; thematic exposure towards thematic funds.</p>"
         "<p><b>Remember:</b> goal first, then strategy.</p>",
)

# Begrep (nytt): passive investor, active owner
janei(
    "gst-vj12", tema=G,
    q="<p>Before engaging with a company on an ESG issue, should an investor decide whether it seeks information or "
      "change?</p>",
    ja=True,
    felle="<p>This is the first consideration when choosing active ownership. Engaging for information and engaging to "
          "promote change call for different effort and follow-up.</p>",
    kort="<p><b>Yes.</b> The first consideration is whether you engage for information or to promote change.</p>",
    full="<p>The considerations when choosing active ownership: (1) for information or to promote change? (2) Does the market "
         "allow meaningful shareholder engagement? (3) Do you have access to management, alone or in a group? (4) Are you "
         "realistic about your ability to bring change, or is it box-checking? (5) Do you have the knowledge? (6) Is the "
         "company receptive? (7) What are the markers of success and can you follow up?</p>"
         "<p><b>Remember:</b> know why you engage before you start.</p>",
    hjelp=hjelp3(
        "The considerations when choosing engagement as an approach to ESG.",
        "Engagement takes time and access. The considerations start with the purpose of the engagement and end with how "
        "success is measured.",
        "<p>Ask whether the purpose of engagement affects how it should be done.</p>",
    ),
)

janei(
    "gst-vj13", tema=G,
    q="<p>Is a company's willingness to change irrelevant when an investor decides whether to engage with it?</p>",
    ja=False,
    felle="<p>Whether the company is receptive to dialogue and interested in changing is one of the considerations. Without "
          "it, engagement may be box-checking.</p>",
    kort="<p><b>No.</b> A receptive company that is interested in changing is a condition for meaningful engagement.</p>",
    full="<p>Among the considerations for choosing active ownership: is the company receptive to the dialogue and interested "
         "in changing? Is the investor honest about its ability to bring change, or is the engagement aspirational or "
         "box-checking? If the company will not listen, the investor may need allies, other tools or an exit.</p>"
         "<p><b>Remember:</b> engagement needs a counterpart willing to listen.</p>",
    hjelp=hjelp3(
        "When engagement is likely to work.",
        "Engagement is a dialogue. Its success depends on the investor's access and knowledge and on the company's side of "
        "the table.",
        "<p>Ask what happens to a dialogue if one side will not take part.</p>",
    ),
)

statisk(
    "gst-vk14", tema=G, type="begrep",
    hjelp=hjelp3(
        "What it means to be a passive investor but an active owner.",
        "Passive refers to how the portfolio is built: following an index rather than picking stocks. Active ownership "
        "refers to how the investor uses its rights as an owner.",
        "<p>Combine the two meanings into one description.</p>",
    ),
    q="<p>Being a “passive investor but active owner” means:</p>",
    alternativer=[
        R("Tracking an index while voting and engaging"),
        F("Picking stocks actively but not voting", "This is the reverse: active selection, passive ownership."),
        F("Selling any stock as soon as ESG risk appears", "Selling is a portfolio decision. It is neither passive investing nor active ownership."),
        F("Letting the index provider cast the votes", "Handing votes to someone else is passive ownership, not active."),
    ],
    kort="<p><b>Tracking an index while voting and engaging.</b> An index investor cannot sell, but it can still use its "
         "voice.</p>",
    full="<p>Fondsfinans' overview of ESG activities showed which tools are used by active investors, passive investors or "
         "both. Voting, engagement, shareholder proposals and collaboration with other investors are open to passive "
         "investors too. Hence the reminder: «you can be a passive investor but active owner». For an index fund, voice "
         "replaces exit.</p><p><b>Remember:</b> passive in selection, active in ownership.</p>",
)

statisk(
    "gst-vk15", tema=G, type="begrep",
    hjelp=hjelp3(
        "The difference between meaningful engagement and box-checking.",
        "Meaningful engagement is realistic about what it can change, builds on knowledge and access and defines what "
        "success looks like with resources to follow up over time.",
        "<p>Pick the option that makes it possible to tell later whether the engagement worked.</p>",
    ),
    q="<p>Which of these marks a meaningful engagement rather than box-checking?</p>",
    alternativer=[
        R("Clear success markers and follow-up over time"),
        F("A single letter to the board chair", "One letter with no follow-up is close to box-checking."),
        F("Counting the number of meetings held each year", "Counting meetings measures activity, not whether anything changed."),
        F("A public statement of concern about the issue", "A statement alone does not show that the company changes or that the investor follows up."),
    ],
    kort="<p><b>Clear success markers and follow-up over time.</b> Meaningful engagement knows what success looks like and "
         "has the resources to follow up.</p>",
    full="<p>The seventh consideration when choosing active ownership is: «What are the markers of a successful engagement and "
         "do you have the resources to follow up over time?» The fourth warns against engagement that is aspirational or "
         "box-checking. Fondsfinans followed its own net zero dialogue by measuring inquiries made and the share of the "
         "portfolio covered.</p><p><b>Remember:</b> define success, then follow up.</p>",
)

statisk(
    "gst-vk16", tema=G, type="begrep",
    hjelp=hjelp3(
        "The difference between engaging for information and engaging to promote change.",
        "Some engagements aim to make the firm act differently. Others aim to help the investor understand the firm's "
        "handling of ESG issues better.",
        "<p>Pick the option where the investor does not try to make the firm change.</p>",
    ),
    q="<p>Engaging with a company “for information” means the investor mainly wants to:</p>",
    alternativer=[
        R("Understand how the firm handles ESG risks"),
        F("Force a change in the board", "Forcing a board change is engagement to promote change."),
        F("Prepare a shareholder proposal for the AGM", "A shareholder proposal aims to change company policy."),
        F("Signal that it will sell the stock", "A threat to sell is used to push for change."),
    ],
    kort="<p><b>Understand how the firm handles ESG risks.</b> Information-seeking engagement feeds the analysis; it does not "
         "push for change.</p>",
    full="<p>The first consideration for active ownership: «Are you engaging for information or to promote change?» "
         "Information-seeking dialogue feeds the ESG risk assessment, which asks how management handles relevant ESG risks and "
         "opportunities. Engagement for change needs more: access to management, knowledge, a receptive company and clear "
         "markers of success.</p><p><b>Remember:</b> information = understand; change = influence.</p>",
)

statisk(
    "gst-vd10", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Applying the considerations for choosing engagement as an ESG approach.",
        "Engagement needs access to management, alone or as part of a group and a company that is receptive. Without them "
        "an investor should be honest that engagement alone is unlikely to bring change.",
        "<p>Check which conditions are missing and what an investor can do about them.</p>",
    ),
    q="<p>A small fund owns a tiny stake in a large foreign firm facing a labour controversy. It has no access to management "
      "and the firm has shown no interest in dialogue. What fits best?</p>",
    alternativer=[
        R("Join other investors or weigh other tools, including exit"),
        F("Engage alone, since any dialogue with management brings change", "Engaging alone without access or a receptive company risks box-checking."),
        F("Keep holding and treat the issue as priced", "Nothing in the scenario says the market has priced the controversy."),
        F("Raise its stake to make the fund Article 9", "A fund's SFDR article depends on its objective, not on the size of one stake."),
    ],
    kort="<p><b>Join other investors or weigh other tools, including exit.</b> Access can come through a group. Without a "
         "receptive company, other tools may be needed.</p>",
    full="<p>The considerations: do you have access to management, alone or as part of a group? Is the company receptive? Are "
         "you realistic about your ability to bring change, or is it box-checking? Collaborating with other investors is one "
         "of the ESG activities open to both active and passive investors. If engagement cannot work, the remaining "
         "responses are reducing exposure or exit.</p>"
         "<p><b>Remember:</b> no access and no receptiveness: find allies or change tools.</p>",
)

# Begrep (nytt): ESG in portfolio construction
janei(
    "gst-vj14", tema=G,
    q="<p>Can a simple sensitivity, such as a yield loss or a metal price change, turn a vague ESG risk into a position-sizing "
      "decision?</p>",
    ja=True,
    felle="<p>Quantifying where you can is a portfolio takeaway: simple sensitivities turn vague risks into concrete sizing "
          "choices.</p>",
    kort="<p><b>Yes.</b> «Quantify where you can»: simple sensitivities turn vague risks into position-sizing decisions.</p>",
    full="<p>The five portfolio construction takeaways: translate ESG into cash flows, quantify where you can, watch hidden "
         "correlation, know your hard constraints and engage before you exit. The Darling case showed how a small yield loss "
         "in heat waves can be run through a simple profit model. The result tells the manager how much of the stock to "
         "hold.</p><p><b>Remember:</b> quantify, then size the position.</p>",
    hjelp=hjelp3(
        "How an ESG risk reaches the size of a holding.",
        "An ESG risk becomes useful for portfolio decisions when it is expressed in the numbers an investor already uses: "
        "sales, costs and earnings.",
        "<p>Ask whether a rough number is better than no number for sizing a position.</p>",
    ),
)

janei(
    "gst-vj15", tema=G,
    q="<p>Can an attractive valuation justify holding a stock that breaks an Article 9 fund's hard constraints?</p>",
    ja=False,
    felle="<p>Article 9 rules (contribution, do no significant harm, good governance) can override an attractive valuation. "
          "A cheap stock is still ineligible.</p>",
    kort="<p><b>No.</b> «Know your hard constraints»: Article 9 rules can override an attractive valuation.</p>",
    full="<p>An Article 9 fund has sustainable investment as its objective. Every holding must contribute to the objective, "
         "do no significant harm and follow good governance. These are hard constraints, not inputs to the valuation. A "
         "severe controversy can make a stock ineligible whatever its climate contribution and whatever its price.</p>"
         "<p><b>Remember:</b> hard constraints come before valuation.</p>",
    hjelp=hjelp3(
        "The role of hard constraints in an Article 9 fund.",
        "Some fund rules are trade-offs that a good price can outweigh. Others are hard constraints that decide whether a "
        "stock can be held at all.",
        "<p>Ask whether a hard constraint can be traded against price.</p>",
    ),
)

janei(
    "gst-vj16", tema=G,
    q="<p>Can contract terms such as take-or-pay or cancellation fees reduce the risk that delayed customer projects pose to "
      "a supplier's backlog?</p>",
    ja=True,
    felle="<p>Terms that make the customer pay even if a project is delayed or cancelled protect the supplier's revenue.</p>",
    kort="<p><b>Yes.</b> Take-or-pay and cancellation fees protect revenue when customer projects stall.</p>",
    full="<p>In the AI backlash case, local opposition delayed or blocked many data-centre projects. Delays push orders and "
         "revenue to the right. Investors in grid and renewables suppliers look at how much backlog depends on data centres "
         "and at contract terms: take-or-pay, cancellation fees and PPA tenor. Good terms shift the risk back to the "
         "customer.</p><p><b>Remember:</b> contract terms decide who carries the delay.</p>",
    hjelp=hjelp3(
        "How a supplier can protect itself when customers' projects face opposition.",
        "When projects are delayed, revenue moves into the future or disappears. Contract terms decide whether the supplier "
        "or the customer carries that risk.",
        "<p>Ask who pays under a take-or-pay contract if the project stalls.</p>",
    ),
)

statisk(
    "gst-vk17", tema=G, type="begrep",
    hjelp=hjelp3(
        "The portfolio takeaway about engagement and exit.",
        "Shareholders can push for change on contract terms, recycling, disclosure and supplier audits. The takeaway sets "
        "an order between voice and selling.",
        "<p>Ask which comes first in the takeaway.</p>",
    ),
    q="<p>“Engage before you exit” means an investor should:</p>",
    alternativer=[
        R("Push for change before selling the stock"),
        F("Sell first, then explain why to the firm", "This reverses the order: exit comes after engagement."),
        F("Exclude whole sectors before any analysis", "Sector exclusion is a screen, not an order between voice and exit."),
        F("Wait until the risk is priced in", "Waiting for the price says nothing about engaging with the company."),
    ],
    kort="<p><b>Push for change before selling the stock.</b> Voice first: contract terms, recycling, disclosure and audits are "
         "areas where shareholders can push.</p>",
    full="<p>The fifth portfolio takeaway: «Engage before you exit. Contract terms, recycling, disclosure and supplier audits "
         "are areas where shareholders can push for change». Selling hands the stock to someone who may care less. "
         "Engagement keeps the investor's influence. Exit remains an option if engagement fails, as with a watchlist with "
         "clear exit triggers.</p><p><b>Remember:</b> voice first, exit second.</p>",
)

statisk(
    "gst-vk18", tema=G, type="begrep",
    hjelp=hjelp3(
        "When an ESG issue is financially material to investors.",
        "The first portfolio takeaway is to translate ESG into cash flows. An issue matters when it moves the numbers that "
        "drive value or threatens the firm's right to operate.",
        "<p>Find the option that reaches the valuation model.</p>",
    ),
    q="<p>Translating ESG into cash flows means an issue matters to investors when it:</p>",
    alternativer=[
        R("Reaches revenue, margins or capital costs"),
        F("Lowers the firm's ESG rating", "A rating change by itself does not move cash flows."),
        F("Draws negative media coverage", "Media coverage alone touches reputation, not necessarily cash flows."),
        F("Breaks a voluntary industry climate pledge", "A broken pledge matters only if it reaches the firm's numbers or licence."),
    ],
    kort="<p><b>Reaches revenue, margins or capital costs.</b> Or capex, or threatens the licence to operate.</p>",
    full="<p>Takeaway 1: «An issue is financially material to investors when it moves revenue, margins, capex or cost of "
         "capital, or threatens the licence to operate.» This links to the cash flow channel and the cost of capital channel "
         "of ESG integration. Ratings, press coverage and pledges matter only if they lead to one of these.</p>"
         "<p><b>Remember:</b> no effect on the numbers or the licence, no financial materiality.</p>",
)

statisk(
    "gst-vd11", tema=G, type="tolkning",
    hjelp=hjelp3(
        "A risk that sits underneath holdings which look diversified.",
        "Holdings in different sectors can still depend on the same driver, such as one source of demand or one commodity "
        "price. Diversification by sector label then gives less protection than it seems.",
        "<p>Look for what the four holdings have in common.</p>",
    ),
    q="<p>A fund holds a grid contractor, a solar maker, a utility and a cable maker. Each looks cheap, but all their growth "
      "depends on new data centres that face local opposition. The key risk is:</p>",
    alternativer=[
        R("Hidden correlation"),
        F("Greenwashing in the firms' reports", "Nothing suggests the firms make misleading claims."),
        F("Double materiality of water use", "Water is one local concern about data centres, but the portfolio risk is the shared dependence."),
        F("High scope 3 emissions in the portfolio", "Emissions are not the issue. The issue is that one demand driver sits under all four."),
    ],
    kort="<p><b>Hidden correlation.</b> One demand driver sits under four sectors.</p>",
    full="<p>The AI backlash case: data-centre projects worth many billions were blocked or delayed by local opposition over "
         "power bills, water, noise and land use. Suppliers re-rated on AI demand can de-rate fast. Takeaway 3: «Watch "
         "hidden correlation. AI demand and copper prices can sit underneath many holdings that look diversified by sector.» "
         "The discussion question: if five holdings depend on the same boom, how diversified is the portfolio?</p>"
         "<p><b>Remember:</b> different sectors, same bet = hidden correlation.</p>",
)

# ===========================================================================
# DNB og klimarisiko
# ===========================================================================

# Begrep: sustainable loan labels
janei(
    "gst-vj17", tema=G,
    q="<p>Are green loans and transition loans both earmarked for specific investments?</p>",
    ja=True,
    felle="<p>Both are use-of-proceeds loans: green loans fund investments with an environmental benefit, transition loans "
          "fund investments that aim to cut emissions.</p>",
    kort="<p><b>Yes.</b> Both are earmarked. The sustainability-linked loan is the one for general operations.</p>",
    full="<p>DNB split sustainable loans into two groups. Financing earmarked for specific investments: green loans (LMA Green "
         "Loan Principles) and transition loans (LMA guide for transition loans), each with a potential margin benefit as "
         "long as the criteria are met. Financing for general operations: sustainability-linked loans, with the margin tied "
         "to targets.</p><p><b>Remember:</b> green and transition = earmarked; linked = general purpose.</p>",
    hjelp=hjelp3(
        "How sustainable loan labels differ in what the money can be used for.",
        "Sustainable loans fall into two groups: those where the proceeds must go to specific investments and those that can "
        "fund the borrower's general operations.",
        "<p>Place each of the two loan types in one of the groups.</p>",
    ),
)

statisk(
    "gst-vk19", tema=G, type="begrep",
    hjelp=hjelp3(
        "How the pricing of a sustainability-linked loan works.",
        "In a sustainability-linked loan the money can be used freely. What is tied to sustainability is the price: the "
        "margin moves with the borrower's performance against targets set in advance.",
        "<p>Ask in which direction the price moves when performance is poor.</p>",
    ),
    q="<p>If a sustainability-linked borrower's emissions rise instead of falling, its loan margin:</p>",
    alternativer=[
        R("Rises"),
        F("Falls", "A lower margin is the reward for meeting the targets, not for missing them."),
        F("Stays fixed, since the proceeds are unrestricted", "Free use of proceeds does not fix the margin. The margin is the part linked to performance."),
        F("Turns into a green loan margin", "A loan does not change label because of performance."),
    ],
    kort="<p><b>Rises.</b> The margin rises or falls with performance against the pre-agreed sustainability targets.</p>",
    full="<p>Sustainability-linked loans have no specific requirements on the use of proceeds, so they can fund general "
         "corporate purposes. They follow the LMA Sustainability-Linked Loan Principles. The margin is tied to pre-agreed "
         "sustainability targets and rises or falls with performance. That gives the borrower a financial incentive across "
         "the whole firm, not just one project.</p><p><b>Remember:</b> miss the target, pay more.</p>",
)

statisk(
    "gst-vk20", tema=G, type="begrep",
    hjelp=hjelp3(
        "The labels in the sustainable bond market.",
        "Green bonds fund environmental projects. Social bonds fund projects with social benefits. A third label combines "
        "the two sets of principles. Linked bonds are general corporate purpose bonds.",
        "<p>Ask what a bond aligned with both the green and the social principles can fund.</p>",
    ),
    q="<p>Sustainability bonds differ from green bonds in that their proceeds can fund:</p>",
    alternativer=[
        R("Environmental and social projects"),
        F("General corporate purposes", "General corporate purpose bonds with targets are sustainability-linked bonds."),
        F("Transition projects in heavy industry", "Earmarked transition investments are the domain of transition bonds."),
        F("Share buybacks tied to ESG targets", "No sustainable bond label funds share buybacks."),
    ],
    kort="<p><b>Environmental and social projects.</b> Sustainability bonds follow both the ICMA Green and Social Bond "
         "Principles.</p>",
    full="<p>DNB's label definitions: green bonds follow the ICMA Green Bond Principles with proceeds for environmental "
         "benefits; social bonds the Social Bond Principles; sustainability bonds both, with proceeds for environmental and/or "
         "social benefits. Transition bonds fund transition investments. Sustainability-linked bonds are general corporate "
         "purpose bonds with financial terms linked to targets. Green bonds are by far the largest.</p>"
         "<p><b>Remember:</b> sustainability bond = green plus social use of proceeds.</p>",
)

statisk(
    "gst-vd12", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Choosing the right sustainable loan label from how the money is used and priced.",
        "Earmarked loans fund a specific investment and may carry a margin benefit as long as the criteria are met. Linked "
        "loans fund general operations with a margin tied to targets for the whole firm.",
        "<p>Ask first what the money pays for, then what kind of benefit the investment has.</p>",
    ),
    q="<p>A property company borrows to build a certified energy-efficient office. The bank gives a lower margin as long as "
      "the building meets the agreed environmental criteria. Which loan label fits?</p>",
    alternativer=[
        R("Green loan"),
        F("Sustainability-linked loan", "A linked loan funds general operations with a margin tied to firm-wide targets. This loan funds one building."),
        F("Transition loan", "A transition loan funds investments that cut emissions in a carbon-heavy business on a path to lower emissions."),
        F("Social bond", "A social bond is a bond and it funds projects with social benefits."),
    ],
    kort="<p><b>Green loan.</b> Proceeds are earmarked for an investment with an environmental benefit, with a margin benefit "
         "while the criteria are met.</p>",
    full="<p>Green loans: proceeds earmarked for investments with an environmental benefit, in line with the LMA Green Loan "
         "Principles, with a potential margin benefit as long as the green loan criteria are met. The office is a specific "
         "investment with an environmental benefit. A sustainability-linked loan would have no earmarking and a margin tied "
         "to targets.</p><p><b>Remember:</b> earmarked plus environmental benefit = green loan.</p>",
)

# Begrep: DNB ESG risk assessment
janei(
    "gst-vj18", tema=G,
    q="<p>In a bank's ESG risk assessment of clients, is preparedness for upcoming regulation part of goal achievement?</p>",
    ja=False,
    felle="<p>Preparedness for upcoming regulation belongs under compliance, next to adherence to existing laws. Goal "
          "achievement asks whether the client delivers on its ESG targets.</p>",
    kort="<p><b>No.</b> It belongs under compliance. Goal achievement is about delivering on ESG targets compared with "
         "peers.</p>",
    full="<p>DNB assesses customers' inherent ESG risks and how well they mitigate them under four subjects. Goal achievement: "
         "delivery on ESG targets, compared with peers and best practice. Action plans: what plans exist and whether there is "
         "knowledge and capacity to deliver. Responsible business conduct: controversy and how the client works with and "
         "reports on ESG. Compliance: adherence to existing laws, plus awareness of and preparedness for upcoming "
         "regulation.</p><p><b>Remember:</b> regulation, today and tomorrow = compliance.</p>",
    hjelp=hjelp3(
        "The four subjects in a bank's ESG risk assessment of corporate clients.",
        "The four subjects are goal achievement, action plans, responsible business conduct and compliance. Each has its own "
        "questions about the client.",
        "<p>Ask which subject is about laws and regulations.</p>",
    ),
)

statisk(
    "gst-vk21", tema=G, type="begrep",
    hjelp=hjelp3(
        "The content of the subjects in a bank's ESG risk assessment.",
        "One subject asks to what degree the client delivers on its ESG targets and how that compares with others. Another "
        "asks about plans and capacity, a third about controversies and a fourth about laws.",
        "<p>Ask which subject needs a benchmark to judge performance.</p>",
    ),
    q="<p>In a bank's ESG risk assessment of clients, comparing the client with peers and industry best practice belongs to:</p>",
    alternativer=[
        R("Goal achievement"),
        F("Action plans", "Action plans ask what plans exist and whether the client has the knowledge and capacity to deliver."),
        F("Compliance", "Compliance asks about adherence to laws and preparedness for new regulation."),
        F("Responsible business conduct", "This subject asks about controversies and how the client works with and reports on ESG."),
    ],
    kort="<p><b>Goal achievement.</b> To what degree the client delivers on its ESG targets, compared with peers and best "
         "practice.</p>",
    full="<p>Goal achievement is backward-looking performance: is the client delivering on its targets and how does it "
         "compare with peers and industry best practice? Action plans look forward: what will the client do and can it? "
         "Responsible business conduct looks at controversies and ESG work. Compliance looks at laws now and ahead.</p>"
         "<p><b>Remember:</b> targets and peers = goal achievement.</p>",
)

statisk(
    "gst-vd13", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Placing a finding in the right subject of a bank's ESG risk assessment.",
        "The four subjects look at delivery on targets, plans and the capacity to carry them out, controversies and ESG "
        "work and adherence to laws.",
        "<p>Ask whether the weakness in the scenario is about results, plans, conduct or law.</p>",
    ),
    q="<p>A bank finds that a client has ambitious ESG goals on paper but too few staff and too little expertise to deliver them. "
      "Which subject of its ESG risk assessment flags this?</p>",
    alternativer=[
        R("Action plans"),
        F("Goal achievement", "Goal achievement looks at delivery on targets so far. The weakness here is the capacity to deliver the plans."),
        F("Compliance", "Nothing in the scenario concerns laws or upcoming regulation."),
        F("Responsible business conduct", "Nothing in the scenario concerns controversies or how the client reports."),
    ],
    kort="<p><b>Action plans.</b> The subject asks what plans exist and whether there is adequate knowledge and capacity to "
         "deliver.</p>",
    full="<p>Under action plans, DNB asks: what ESG-related action plans exist and is there adequate knowledge and capacity to "
         "deliver on them? A client with good plans and no capacity is a risk even if its past results are fine. The bank's "
         "assessment covers inherent ESG risks and how well the client mitigates them.</p>"
         "<p><b>Remember:</b> plans plus capacity = action plans.</p>",
)

# Begrep: climate risk as a finance issue
janei(
    "gst-vj19", tema=G,
    q="<p>Does a firm with a small carbon footprint have little exposure to physical climate risk?</p>",
    ja=False,
    felle="<p>A firm's carbon footprint says nothing about its exposure to physical risk. Floods and heat can hit its sites, "
          "suppliers and customers whatever it emits.</p>",
    kort="<p><b>No.</b> A carbon footprint is irrelevant to physical risk exposure, which runs through operations, supply "
         "chains and customer markets.</p>",
    full="<p>PwC: «A client's carbon footprint is irrelevant to exposure to risks. Exposure to physical climate risk can arise "
         "through owned operations, supply chains and customer markets.» The footprint matters for transition risk, such "
         "as carbon prices. Physical risk depends on where the firm and its partners are located and what they depend on.</p>"
         "<p><b>Remember:</b> low emissions do not protect against floods.</p>",
    hjelp=hjelp3(
        "What determines a firm's exposure to physical climate risk.",
        "Physical climate risk comes from extreme weather and long-term changes in climate. Transition risk comes from "
        "policy, technology and markets.",
        "<p>Ask whether a storm checks a firm's emissions before it hits.</p>",
    ),
)

statisk(
    "gst-vk22", tema=G, type="begrep",
    hjelp=hjelp3(
        "The routes through which physical climate risk reaches a firm.",
        "Physical climate risk is not limited to the firm's own buildings and plants. It also travels along the value chain.",
        "<p>Pick the option that describes parts of the value chain.</p>",
    ),
    q="<p>Besides its own operations, physical climate risk can reach a firm through its:</p>",
    alternativer=[
        R("Supply chains and customer markets"),
        F("Scope 1 emission targets and pledges", "Emission targets matter for transition risk, not physical exposure."),
        F("ESG rating provider", "A rating provider measures risk but is not a route by which weather damage reaches the firm."),
        F("SFDR fund classification", "SFDR classifies funds, not a company's exposure to physical climate risk."),
    ],
    kort="<p><b>Supply chains and customer markets.</b> Physical risk can arise through owned operations, supply chains and "
         "customer markets.</p>",
    full="<p>Physical impacts hit both the balance sheet (assets) and the P&amp;L (supply chains). Clients are already "
         "experiencing significant business disruption and the deterioration will be exponential rather than linear. Global "
         "losses from natural disasters were estimated at USD 417 billion in 2024. A firm can be hit when a supplier floods "
         "or when its customers' markets suffer.</p><p><b>Remember:</b> own sites, suppliers, customers.</p>",
)

statisk(
    "gst-vd14", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Common myths about climate change as a business risk.",
        "Many firms treat climate change as a distant, medium-term risk. The counterpoint is that the climate has already "
        "changed, impacts will worsen for decades and the conditions for bigger events are in place now.",
        "<p>Ask which belief the facts in the scenario contradict.</p>",
    ),
    q="<p>A manufacturer deals with climate change only in its long-term strategy. Floods have already hit two of its key "
      "suppliers and the losses grow each year. Which belief does this challenge?</p>",
    alternativer=[
        R("That the risk is decades away"),
        F("That supply chains carry physical risk", "The scenario confirms this belief: the floods hit the suppliers."),
        F("That technology will solve the problem first", "This is a climate myth too, but nothing in the scenario is about technology."),
        F("That reaching net zero is the whole task", "This is a climate myth too, but the scenario is about timing, not about net zero."),
    ],
    kort="<p><b>That the risk is decades away.</b> «It is ages away, I think I heard 2050» is a climate myth to "
         "bust.</p>",
    full="<p>PwC's climate myths to bust included «It is ages away, I think I heard 2050», «It will happen somewhere else» and "
         "«Financial impact on business will be immaterial». The counterpoint: the climate has already changed, impacts will "
         "deteriorate for several decades whatever the pace of decarbonisation and the deterioration will be exponential "
         "rather than linear. Many businesses wrongly consider climate change a medium-term risk.</p>"
         "<p><b>Remember:</b> this is a today issue, not 2050.</p>",
)

# Begrep (nytt): sustainable finance dilemmas
janei(
    "gst-vj20", tema=G,
    q="<p>Can lowering greenhouse gas emissions conflict with keeping the energy supply secure?</p>",
    ja=True,
    felle="<p>Security of supply versus lower emissions is one of the dilemmas sustainable finance has to address. Phasing "
          "out fossil energy can leave less reliable supply in the short run.</p>",
    kort="<p><b>Yes.</b> Security of supply versus lower GHG emissions is a classic sustainable finance dilemma.</p>",
    full="<p>DNB listed dilemmas to address responsibly: renewable energy versus biodiversity and preserving land, democracy "
         "versus pace, affordable energy or social unrest, build new or retrofit, security of supply versus lower GHG "
         "emissions and local mineral extraction versus imports from countries with no human rights protection. In each, "
         "two goals that both matter pull in different directions.</p>"
         "<p><b>Remember:</b> sustainability goals can conflict with each other.</p>",
    hjelp=hjelp3(
        "Trade-offs between goals in the energy transition.",
        "A dilemma arises when two goals that both matter cannot be fully met at once. Banks financing the transition meet "
        "such trade-offs in their lending.",
        "<p>Ask what happens to supply if fossil energy is phased out faster than replacements are built.</p>",
    ),
)

janei(
    "gst-vj21", tema=G,
    q="<p>Does speeding up the energy transition ease the tension with democratic processes such as local consent?</p>",
    ja=False,
    felle="<p>The dilemma is democracy versus pace: a faster transition leaves less time for consultation and local consent, "
          "so the tension grows.</p>",
    kort="<p><b>No.</b> Democracy versus pace: the faster the transition, the harder it is to give time to local consent.</p>",
    full="<p>Among the dilemmas: democracy versus pace. Large projects such as wind farms or power lines need permits and local "
         "acceptance, which takes time. Pushing them through faster can cut emissions sooner but risks protests and conflict "
         "with affected groups. Banks financing the projects carry part of this "
         "risk.</p><p><b>Remember:</b> more speed, more tension with democracy.</p>",
    hjelp=hjelp3(
        "The trade-off between the pace of the transition and democratic processes.",
        "Democratic processes such as hearings and local consent take time. The transition is urgent.",
        "<p>Ask what happens to the time available for consent when the pace goes up.</p>",
    ),
)

statisk(
    "gst-vk23", tema=G, type="begrep",
    hjelp=hjelp3(
        "The dilemmas a bank faces when financing the transition.",
        "The dilemmas pair two goals that both matter, such as climate, nature, affordability, human rights or democratic "
        "legitimacy. Financial choices without a sustainability conflict are not on the list.",
        "<p>Find the option where both sides are sustainability goals.</p>",
    ),
    q="<p>Which of these is a sustainable finance dilemma, where two sustainability goals pull apart?</p>",
    alternativer=[
        R("Local mining or imports from abusive regimes"),
        F("Green bonds or green loans for the same project", "This is a choice of financing instrument, not a conflict between sustainability goals."),
        F("Scope 2 or scope 3 targets in loan pricing", "This is a reporting choice, not a dilemma between goals."),
        F("Active or passive management of the bank's funds", "This is an investment style, not a conflict between sustainability goals."),
    ],
    kort="<p><b>Local mining or imports from abusive regimes.</b> Local nature and land against human rights in the "
         "supply chain.</p>",
    full="<p>DNB's dilemmas: renewable energy versus biodiversity and land, democracy versus pace, affordable energy or social "
         "unrest, build new or retrofit, security of supply versus lower emissions and local mineral extraction or imports "
         "from countries with no human rights protection. The transition needs minerals. Mining them at home hurts local "
         "nature; importing them may support human rights abuses.</p>"
         "<p><b>Remember:</b> a dilemma has a sustainability cost on both sides.</p>",
)

statisk(
    "gst-vk24", tema=G, type="begrep",
    hjelp=hjelp3(
        "Why banks say they care about ESG.",
        "Banks give reasons such as attracting talent and capital, new growth opportunities, risk mitigation and keeping "
        "the right to operate in society.",
        "<p>Find the option that is a business reason, not a ban or a replacement for credit analysis.</p>",
    ),
    q="<p>Which of these is a reason banks give for caring about ESG?</p>",
    alternativer=[
        R("Keeping their licence to operate"),
        F("Avoiding all lending to heavy industry", "Banks finance heavy industry's transition. Blanket avoidance is not a stated reason."),
        F("Replacing credit analysis with ESG scores", "ESG is added to the credit process, not a replacement for it."),
        F("Earning fees from ESG ratings", "Banks do not sell ESG ratings as a reason to care about ESG."),
    ],
    kort="<p><b>Keeping their licence to operate.</b> With talent and capital, growth opportunities and risk mitigation.</p>",
    full="<p>DNB asked why banks should care about ESG and gave four answers: attract talent and capital, new growth "
         "opportunities, risk mitigation and licence to operate. ESG requirements now reach even small firms through the "
         "credit process. A bank that ignored ESG would lose trust from society, investors and employees.</p>"
         "<p><b>Remember:</b> talent and capital, growth, risk, licence to operate.</p>",
)

statisk(
    "gst-vk25", tema=G, type="begrep",
    hjelp=hjelp3(
        "The dilemma between affordable energy and social stability.",
        "Climate policy and the transition can raise the price of energy. When households cannot afford energy, support for "
        "the transition and social peace are at risk.",
        "<p>Ask what climate policy can do to household energy bills.</p>",
    ),
    q="<p>The dilemma “affordable energy or social unrest” arises because climate policy can:</p>",
    alternativer=[
        R("Raise household heating and power bills"),
        F("Cut emissions too slowly", "Slow cuts are a climate problem, but not what links energy prices to unrest."),
        F("Shrink the green bond market", "The bond market is not the link between energy prices and social unrest."),
        F("Reduce biodiversity on land and at sea", "Land use is a different dilemma: renewable energy versus biodiversity."),
    ],
    kort="<p><b>Raise household heating and power bills.</b> Expensive energy can undermine support for the transition and cause "
         "unrest.</p>",
    full="<p>A transition that makes energy expensive hits households, especially poorer ones. That can lead to protests and "
         "political backlash, which may slow climate policy. The same logic appeared in the AI backlash case, where local "
         "anger over household power bills turned against data centres and utilities. This is the social side of the "
         "transition.</p><p><b>Remember:</b> unaffordable energy undermines the transition.</p>",
)

statisk(
    "gst-vd15", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Recognising a conflict between sustainability goals in a financing decision.",
        "Projects that help the climate can harm other sustainability goals, such as nature or the rights of affected "
        "people. A bank then faces a trade-off, not a simple green or brown choice.",
        "<p>Name the two goals in the scenario and see whether they point the same way.</p>",
    ),
    q="<p>A bank's client plans a wind farm on land used by Indigenous reindeer herders. The project cuts emissions, but the "
      "herders protest that it threatens their reindeer grazing and culture. The bank faces:</p>",
    alternativer=[
        R("A dilemma between climate and human rights goals"),
        F("Greenwashing by the client", "The emission cuts are real. The problem is a conflict with another goal, not misleading claims."),
        F("A breach of a sustainability-linked loan's targets", "Nothing in the scenario concerns loan targets or margins."),
        F("A stranded asset problem in oil and gas", "The project is renewable energy, not fossil assets losing value."),
    ],
    kort="<p><b>A dilemma between climate and human rights goals.</b> Renewable energy can conflict with land, nature and the "
         "rights of affected people.</p>",
    full="<p>DNB showed the Storheia wind park at Fosen and the protests in Oslo in 2023 under the heading «Human rights and the "
         "bank's responsibility», with two questions: how far does a bank's responsibility go and should we hold customers "
         "to higher standards than the law requires? Renewable energy versus biodiversity and land is on DNB's list of "
         "dilemmas.</p><p><b>Remember:</b> green for climate can still be a problem for people.</p>",
)

# ===========================================================================
# ESG-merking og ratinger (Fondsfinans, Folketrygdfondet, DNB, PwC)
# ===========================================================================

# Begrep: ESG versus sustainability
janei(
    "gst-vj22", tema=G,
    q="<p>Can a company whose products harm health still earn a high ESG score?</p>",
    ja=True,
    felle="<p>ESG mostly measures how a company is run and is scored against its industry. A well-run firm in a harmful "
          "industry can score well.</p>",
    kort="<p><b>Yes.</b> ESG scores how the firm is run, relative to its industry. Whether its products are sustainable is a "
         "separate question.</p>",
    full="<p>Fondsfinans: ESG relates more to how a company is run: resource consumption, HSE, governance. ESG performance is "
         "usually scored relative to other companies in the same industry. Whether a company is sustainable also depends on "
         "whether its products or services contribute to sustainable outcomes. So «ESG» and «sustainability» are not "
         "necessarily the same thing.</p><p><b>Remember:</b> high ESG score ≠ sustainable products.</p>",
    hjelp=hjelp3(
        "The difference between an ESG score and the sustainability of what a firm sells.",
        "ESG scores mostly look at how a company is run and compare it with its own industry. The effect of its products on "
        "society is a separate question.",
        "<p>Ask whether the score looks at the products at all.</p>",
    ),
)

statisk(
    "gst-vk26", tema=G, type="begrep",
    hjelp=hjelp3(
        "Why it makes little sense to call a firm an “ESG company”.",
        "ESG covers how any company is run: its resource use, health and safety, governance and so on. These issues are "
        "present in every business, whatever it sells.",
        "<p>Ask whether some firms have no ESG issues at all.</p>",
    ),
    q="<p>There is no such thing as an “ESG company” because:</p>",
    alternativer=[
        R("Every firm has ESG considerations"),
        F("ESG ratings exclude unlisted firms", "Rating coverage is a data issue. It does not explain the point."),
        F("ESG matters mainly in heavy industry", "ESG issues are present in every industry, not mainly in heavy industry."),
        F("ESG is a fund label, not a firm trait", "ESG describes how a firm is run, so it is a firm trait. Fund labels are an SFDR matter."),
    ],
    kort="<p><b>Every firm has ESG considerations.</b> ESG is about how a firm is run, which applies to all firms.</p>",
    full="<p>Fondsfinans: «Every company has ESG considerations and there is no such thing as an ‘ESG company’». ESG is "
         "about how a company is run, scored relative to its industry. Sustainability is a different question: whether the "
         "firm's products or services contribute to sustainable outcomes, often measured against the SDGs, the Paris "
         "Agreement or the EU Taxonomy.</p><p><b>Remember:</b> all firms have ESG issues; only some sell sustainable "
         "solutions.</p>",
)

statisk(
    "gst-vk27", tema=G, type="begrep",
    hjelp=hjelp3(
        "How the sustainability of a company is measured, as distinct from its ESG score.",
        "Whether a firm is sustainable depends on whether its products or services contribute to sustainable outcomes. That "
        "contribution is measured against goal frameworks, not against peers.",
        "<p>Pick the option that is a set of goals for society.</p>",
    ),
    q="<p>Whether a company is sustainable, not merely well run on ESG, is often measured against:</p>",
    alternativer=[
        R("The SDGs, Paris Agreement or EU Taxonomy"),
        F("Its credit rating from the agencies", "A credit rating measures default risk, not contribution to sustainable outcomes."),
        F("Its board's gender balance and independence", "Board composition is a governance (G) issue in an ESG score."),
        F("Its share price return", "Returns say nothing about contribution to sustainable outcomes."),
    ],
    kort="<p><b>The SDGs, Paris Agreement or EU Taxonomy.</b> Sustainability is about the contribution of products and "
         "services to society and the environment.</p>",
    full="<p>Fondsfinans: whether a company can be considered sustainable depends on whether its products or services "
         "contribute to sustainable outcomes or impacts, often measured as contribution to the goals in frameworks such as "
         "the SDGs, the Paris Agreement or the EU Taxonomy. Its Article 9 fund reports the share of holdings contributing to "
         "selected SDGs.</p><p><b>Remember:</b> ESG = how you run; sustainability = what you contribute.</p>",
)

# Begrep: ESG rating divergence
janei(
    "gst-vj23", tema=G,
    q="<p>Are ESG ratings largely based on data the companies report about themselves?</p>",
    ja=True,
    felle="<p>One weakness of off-the-shelf ratings is that the data are mostly self-reported, not standardized and "
          "backward-looking.</p>",
    kort="<p><b>Yes.</b> The data are mostly self-reported, not standardized and backward-looking.</p>",
    full="<p>Fondsfinans' list of weaknesses of off-the-shelf ESG ratings: data mostly self-reported, not standardized and "
         "backward-looking; opaque methods that rely on models and estimates; limited coverage and a positive bias towards "
         "large firms and developed markets; low or inconsistent correlations between providers; and a weak link between "
         "ESG scores and sustainability. More granular sources include filings, media, regulators, NGOs and specialists.</p>"
         "<p><b>Remember:</b> ratings rest on what firms say about themselves.</p>",
    hjelp=hjelp3(
        "Where the data behind ESG ratings come from.",
        "Off-the-shelf ESG ratings are built by external providers from the information they can get. The quality of the "
        "rating depends on that information.",
        "<p>Ask who has most of the information about a company's ESG practices.</p>",
    ),
)

statisk(
    "gst-vk28", tema=G, type="begrep",
    hjelp=hjelp3(
        "The weaknesses of off-the-shelf ESG ratings.",
        "The weaknesses concern the data (self-reported, not standardized, backward-looking), the methods (opaque), the "
        "coverage and bias, the disagreement between providers and the link to sustainability.",
        "<p>Find the option that would be a strength if it were true.</p>",
    ),
    q="<p>Which of these is not a weakness of off-the-shelf ESG ratings?</p>",
    alternativer=[
        R("Audited, forward-looking company data"),
        F("Mostly self-reported, unstandardized data", "Self-reported data are a listed weakness."),
        F("Weak link between scores and sustainability", "An insufficient link between ESG scores and sustainability is a listed weakness."),
        F("Backward-looking data", "Backward-looking data are a listed weakness."),
    ],
    kort="<p><b>Audited, forward-looking company data.</b> The ratings rely on the opposite: self-reported, backward-looking "
         "data.</p>",
    full="<p>The weaknesses of off-the-shelf ratings: data mostly self-reported, not standardized and backward-looking; rating "
         "methodologies opaque and reliant on models and estimates; limited coverage and positive scoring bias towards large "
         "companies and developed markets; low or inconsistent correlations between providers; insufficient link between "
         "company ESG scores and sustainability.</p><p><b>Remember:</b> the data are the weak point.</p>",
)

statisk(
    "gst-vk29", tema=G, type="begrep",
    hjelp=hjelp3(
        "What an investor should conclude from disagreement between ESG rating providers.",
        "When providers measure different things with different weights and methods, their ratings of the same firm differ. "
        "No single rating is then an objective measure.",
        "<p>Ask what low agreement between measures means for trusting any one of them.</p>",
    ),
    q="<p>Low correlation between ESG rating providers implies that an investor should:</p>",
    alternativer=[
        R("Not treat one rating as the truth"),
        F("Average all ratings to remove the error", "Averaging does not fix ratings that measure different things."),
        F("Use the highest rating available", "Picking the best score is cherry-picking, not a response to divergence."),
        F("Stop using company-level data", "Divergence calls for more granular data and own analysis, not less data."),
    ],
    kort="<p><b>Not treat one rating as the truth.</b> Divergent ratings call for understanding what each measures and for own "
         "analysis.</p>",
    full="<p>Berg, Koelbel and Rigobon's «Aggregate Confusion» documents the divergence of ESG ratings. Fondsfinans listed «low "
         "or inconsistent correlations between data providers (and what this tells us)» among the weaknesses. The response "
         "is to understand what each provider measures and to use more granular sources: filings, media, regulators, NGOs, "
         "sell-side and specialists.</p><p><b>Remember:</b> divergence = no single objective ESG score.</p>",
)

statisk(
    "gst-vd16", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Recognising a weakness of off-the-shelf ESG ratings.",
        "The weaknesses concern the data behind the ratings, how the providers turn data into scores, coverage and bias, "
        "disagreement between providers and the link to sustainability.",
        "<p>Ask what the fund cannot see in the scenario and which weakness that is.</p>",
    ),
    q="<p>A fund asks its ESG data provider why a firm's score fell. The provider cannot show which data or weights drove the "
      "change and much of the input is estimated. This reflects:</p>",
    alternativer=[
        R("Opaque, model-based rating methods"),
        F("A positive bias towards small firms", "The known bias runs the other way: towards large firms and developed markets."),
        F("Too much forward-looking company data", "Rating data are mostly backward-looking, not forward-looking."),
        F("High agreement between rating providers", "Agreement between providers is low and inconsistent and it is not the issue here."),
    ],
    kort="<p><b>Opaque, model-based rating methods.</b> Rating methodologies are opaque and rely on models and estimates.</p>",
    full="<p>Fondsfinans listed the weaknesses of off-the-shelf ESG ratings: data mostly self-reported, not standardized and "
         "backward-looking; rating methodologies opaque and reliant on models and estimations; limited coverage and positive "
         "scoring bias towards large companies and developed markets; low or inconsistent correlations between providers; "
         "and an insufficient link between ESG scores and sustainability. Opacity makes it hard to know what a score change "
         "means.</p><p><b>Remember:</b> you often cannot see how the score is made.</p>",
)

# Begrep: SFDR fund categories
janei(
    "gst-vj24", tema=G,
    q="<p>Is Article 8 the SFDR category for funds whose objective is sustainable investment?</p>",
    ja=False,
    felle="<p>A sustainable investment objective is Article 9. Article 8 funds integrate sustainability risk and promote "
          "environmental or social characteristics.</p>",
    kort="<p><b>No.</b> That is Article 9. Article 8 promotes environmental or social characteristics.</p>",
    full="<p>SFDR's three categories: Article 6 funds integrate sustainability risk without promoting environmental or social "
         "characteristics. Article 8 funds also promote such characteristics. Article 9 funds have sustainable investments "
         "as their objective, which brings hard constraints: contribution, do no significant harm and good governance for "
         "every holding.</p><p><b>Remember:</b> 6 = risk, 8 = characteristics, 9 = objective.</p>",
    hjelp=hjelp3(
        "The three SFDR fund categories.",
        "All three categories integrate sustainability risk. They differ in what the fund promotes or aims for.",
        "<p>Recall which category has sustainable investment as its objective.</p>",
    ),
)

statisk(
    "gst-vk30", tema=G, type="begrep",
    hjelp=hjelp3(
        "The hard constraints that apply to holdings in a fund with a sustainable investment objective.",
        "Under SFDR, the strictest category requires each holding to contribute to the objective, to avoid significant harm "
        "to other objectives and to follow good governance.",
        "<p>Find the option that is a rule each holding must pass, not a score.</p>",
    ),
    q="<p>Which hard constraint applies to each holding in an SFDR Article 9 fund?</p>",
    alternativer=[
        R("Do no significant harm"),
        F("Rising ESG rating momentum", "Rating momentum is a strategy some funds use, not an SFDR constraint."),
        F("Membership of a net zero alliance", "Alliance membership is voluntary and not an Article 9 rule."),
        F("A listing on an EU exchange", "SFDR does not limit holdings to EU-listed firms."),
    ],
    kort="<p><b>Do no significant harm.</b> Along with contribution to the objective and good governance.</p>",
    full="<p>Article 9 adds hard constraints: every holding must contribute to the sustainable objective, do no significant "
         "harm and follow good governance. A severe controversy can make a stock ineligible, whatever its climate "
         "contribution. In the BYD case, forced labour allegations at a contractor raised exactly this question for an "
         "Article 9 fund.</p><p><b>Remember:</b> contribute, do no significant harm, good governance.</p>",
)

statisk(
    "gst-vk31", tema=G, type="begrep",
    hjelp=hjelp3(
        "The lightest SFDR fund category.",
        "All SFDR funds deal with sustainability risk. The categories above the lightest one add either promoted "
        "characteristics or a sustainable investment objective.",
        "<p>Ask what remains when you take away promotion and objective.</p>",
    ),
    q="<p>Under SFDR, an Article 6 fund:</p>",
    alternativer=[
        R("Integrates sustainability risk only"),
        F("Has sustainable investment as its objective", "A sustainable investment objective is Article 9."),
        F("Excludes all fossil fuel companies", "SFDR categories do not prescribe exclusions. Article 6 has no such rule."),
        F("Is exempt from sustainability disclosures", "Article 6 funds still disclose how they integrate sustainability risk."),
    ],
    kort="<p><b>Integrates sustainability risk only.</b> It promotes no characteristics and has no sustainable objective.</p>",
    full="<p>Fondsfinans: «Funds regulated by Article 6 integrate sustainability risk without promoting environmental or "
         "social characteristics. Funds regulated by Article 8 both integrate sustainability risk and promote environmental "
         "and social characteristics. Funds regulated by Article 9 integrate sustainability risk and have sustainable "
         "investments as their objective.»</p><p><b>Remember:</b> Article 6 = risk only.</p>",
)

statisk(
    "gst-vd17", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Placing a fund in the right SFDR category.",
        "Article 6 integrates sustainability risk. Article 8 also promotes environmental or social characteristics, for "
        "example through exclusions and reported indicators. Article 9 has sustainable investment as its objective.",
        "<p>Check whether the fund has an objective, promotes characteristics or does neither.</p>",
    ),
    q="<p>A bond fund markets its exclusion of thermal coal as an environmental feature and reports indicators on it. "
      "It has no sustainable investment objective. Under SFDR it is most likely:</p>",
    alternativer=[
        R("An Article 8 fund"),
        F("An Article 9 fund", "Article 9 requires a sustainable investment objective, which the fund lacks."),
        F("An Article 6 fund", "Article 6 funds do not promote environmental or social characteristics. This fund does."),
        F("Outside SFDR altogether", "SFDR covers funds offered in the EU and EEA, including bond funds."),
    ],
    kort="<p><b>An Article 8 fund.</b> It promotes characteristics but has no sustainable investment objective.</p>",
    full="<p>Fondsfinans' bond funds (Obligasjon, Kreditt, High Yield) are Article 8 funds. Their sustainability indicators "
         "under SFDR level 2 are exclusions, including fossil fuels. Its renewable energy fund, with a sustainable investment "
         "objective and contributions to the SDGs, is the only Article 9 fund.</p>"
         "<p><b>Remember:</b> promotes characteristics, no objective = Article 8.</p>",
)

# Begrep: greenwashing and greenhushing
janei(
    "gst-vj25", tema=G,
    q="<p>Does stricter EU regulation of sustainability claims remove the risk that firms say too little about their "
      "sustainability work?</p>",
    ja=False,
    felle="<p>Stricter rules can push firms the other way: greenhushing, where they say less than they do to avoid scrutiny.</p>",
    kort="<p><b>No.</b> The market moved from greenwashing to greenwishing to greenhushing: saying too little is a new risk.</p>",
    full="<p>Fondsfinans showed how the market responded to the new era of ESG regulation: from «greenwashing» to "
         "«greenwishing» to «greenhushing». When claims are policed, some firms and funds stay quiet about real sustainability "
         "work rather than risk being accused of overclaiming. Investors then get less information, not better "
         "information.</p><p><b>Remember:</b> regulation can turn overclaiming into underclaiming.</p>",
    hjelp=hjelp3(
        "How firms and funds respond to stricter rules on sustainability claims.",
        "Rules on sustainability claims make overclaiming risky. Firms can respond by claiming accurately, or by saying as "
        "little as possible.",
        "<p>Ask what a cautious firm might do if every claim could be challenged.</p>",
    ),
)

statisk(
    "gst-vk32", tema=G, type="begrep",
    hjelp=hjelp3(
        "The difference between two responses to sustainability disclosure.",
        "One term means saying more about sustainability than the evidence supports. The other means saying less than the "
        "firm actually does.",
        "<p>Ask which direction the gap between words and deeds runs for greenwashing.</p>",
    ),
    q="<p>Greenwashing differs from greenhushing in that greenwashing:</p>",
    alternativer=[
        R("Claims more than the evidence supports"),
        F("Discloses less than the firm actually does", "Saying less than you do is greenhushing."),
        F("Applies to funds but not to firms", "Both terms apply to firms and funds."),
        F("Is allowed under EU rules", "EU rules aim to stop greenwashing."),
    ],
    kort="<p><b>Claims more than the evidence supports.</b> Greenhushing is the reverse gap: saying less than you do.</p>",
    full="<p>Greenwashing is making unsupported sustainability claims: 94% of investors in PwC's survey thought corporate "
         "reporting contains them. Greenhushing is the opposite gap: firms and funds downplay their sustainability work to "
         "avoid scrutiny. Both distort the information investors get, in opposite directions.</p>"
         "<p><b>Remember:</b> washing overclaims; hushing underclaims.</p>",
)

statisk(
    "gst-vd18", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Naming a firm's or fund's response to scrutiny of sustainability claims.",
        "There are several green terms: overclaiming, well-meant but over-optimistic ambition, saying less than you do and "
        "the lower return investors accept on green assets.",
        "<p>Compare what the manager says with what it does.</p>",
    ),
    q="<p>A fund manager quietly drops “sustainable” from its fund names and cuts ESG reporting to the legal minimum, although "
      "its investment process is unchanged, to avoid scrutiny. This is:</p>",
    alternativer=[
        R("Greenhushing"),
        F("Greenwashing", "Greenwashing claims more than is true. Here the manager says less than it does."),
        F("The greenium", "The greenium is a lower required return on green assets, not a disclosure choice."),
        F("Negative screening", "Negative screening excludes firms from the portfolio. The portfolio here is unchanged."),
    ],
    kort="<p><b>Greenhushing.</b> The manager says less than it does to avoid scrutiny.</p>",
    full="<p>Greenhushing followed greenwashing and greenwishing as the market's response to the new era of ESG regulation. "
         "When labels and claims are policed, some managers drop them even if their process has not changed. The result is "
         "less useful information for investors.</p><p><b>Remember:</b> same process, less said = greenhushing.</p>",
)

# Begrep (nytt): ESG hype cycle and the end of ESG
janei(
    "gst-vj26", tema=G,
    q="<p>Did the regulation phase, with SFDR and CSRD, come before the Paris Agreement made climate risk a finance issue?</p>",
    ja=False,
    felle="<p>The order is the other way: Paris and Carney's speech in 2015 opened the phase of green competitiveness. The "
          "regulation phase came after, from 2020.</p>",
    kort="<p><b>No.</b> Green competitiveness (2015 to 2019) came first; regulation (2020 to 2024) followed.</p>",
    full="<p>DNB's history of sustainable finance in Norway: phase 1 (1987 to 2001) exclusion; phase 2 (2002 to 2014) ethics "
         "and active ownership; phase 3 (2015 to 2019) green competitiveness, opened by the Paris Agreement and Carney's "
         "speech; phase 4 (2020 to 2024) regulation, with SFDR passed in 2021 and CSRD entering the Accounting Act in 2024. "
         "From 2025: the end of ESG?</p><p><b>Remember:</b> markets and climate risk first, regulation after.</p>",
    hjelp=hjelp3(
        "The order of the phases in the history of sustainable finance.",
        "The history runs from screening out firms, through ownership and ethics, to climate risk as a finance issue, then "
        "binding rules and finally a questioning of ESG.",
        "<p>Place the two events in the stem on that timeline.</p>",
    ),
)

janei(
    "gst-vj27", tema=G,
    q="<p>Does Edmans argue that weighing long-term factors when valuing a firm is simply investing, not a special ESG "
      "style?</p>",
    ja=True,
    felle="<p>Edmans: «Considering long-term factors when valuing a company isn't ESG investing; it's investing.»</p>",
    kort="<p><b>Yes.</b> «Considering long-term factors when valuing a company isn't ESG investing; it's investing.»</p>",
    full="<p>In «The end of ESG» (2023), Alex Edmans argues that ESG should not be a separate niche. Material long-term "
         "factors belong in any good valuation. Folketrygdfondet used the quote to sum up its financial approach to ESG "
         "and DNB's timeline asks whether 2025 marks the end of ESG. The end of the label is not the end of the "
         "analysis.</p><p><b>Remember:</b> ESG done right is just investing.</p>",
    hjelp=hjelp3(
        "Edmans' view on whether ESG investing is a separate activity.",
        "In «The end of ESG», Edmans asks whether ESG should be treated as a special category or as part of ordinary "
        "valuation.",
        "<p>Ask whether long-term risks matter to any investor who wants a correct value.</p>",
    ),
)

statisk(
    "gst-vk33", tema=G, type="begrep",
    hjelp=hjelp3(
        "The first phase in the history of sustainable finance in Norway.",
        "The phases move from simply keeping some firms out of portfolios, to ethics and ownership, to climate risk as a "
        "finance issue, to binding rules.",
        "<p>Pick the simplest tool, the one that needs no engagement or regulation.</p>",
    ),
    q="<p>Which phase came first in the history of sustainable finance in Norway?</p>",
    alternativer=[
        R("Exclusion"),
        F("Regulation", "Regulation is phase 4, from 2020, with SFDR and CSRD."),
        F("Green competitiveness", "Green competitiveness is phase 3, opened by the Paris Agreement in 2015."),
        F("Ethics and active ownership", "Ethics and active ownership is phase 2, with NBIM's ethical guidelines from 2004."),
    ],
    kort="<p><b>Exclusion.</b> Phase 1 (1987 to 2001), before ethics and active ownership, green competitiveness and "
         "regulation.</p>",
    full="<p>DNB's timeline: exclusion (1987 to 2001, with Storebrand's early initiatives), ethics and active ownership (2002 "
         "to 2014, with NBIM's ethical guidelines and Council on Ethics), green competitiveness (2015 to 2019, Paris and "
         "Carney), regulation (2020 to 2024, SFDR and CSRD) and from 2025 «End of ESG?». The tools grow from screening out to "
         "engaging to pricing risk to rules.</p><p><b>Remember:</b> exclusion, ethics, competitiveness, regulation.</p>",
)

statisk(
    "gst-vk34", tema=G, type="begrep",
    hjelp=hjelp3(
        "What follows the ESG hype in the hype cycle.",
        "After the hype and the low point come harder questions. The recalibration is about what really matters for value "
        "and how a firm will actually change.",
        "<p>Find the question that is about substance, not about volume or labels.</p>",
    ),
    q="<p>In the ESG hype cycle, which of these belongs to the healthy recalibration?</p>",
    alternativer=[
        R("Asking what is financially material"),
        F("A rush of new ESG funds", "The rush of ESG funds is the run-up to the peak."),
        F("“Sustainability is in our DNA” claims", "Such claims mark the peak of inflated expectations."),
        F("A disclosure tsunami", "The disclosure tsunami leads down to the low point."),
    ],
    kort="<p><b>What is financially material?</b> Together with «What is our transition plan?».</p>",
    full="<p>DNB's ESG hype cycle: a trigger (ESG as risk management), a run-up (ESG as a value driver, a rush of ESG funds), "
         "the peak of inflated expectations (ESG hype: «sustainability is in our DNA», net zero by 2050 the norm), greenwashing and a disclosure "
         "tsunami, the low point of disillusionment (war, rate hikes), then a healthy recalibration around two questions: "
         "what is financially material and what is our transition plan?</p>"
         "<p><b>Remember:</b> after the hype, materiality and transition plans.</p>",
)

statisk(
    "gst-vk35", tema=G, type="begrep",
    hjelp=hjelp3(
        "Where greenwashing and the flood of disclosure rules lead in the ESG hype cycle.",
        "The hype cycle runs from a trigger to a peak of inflated expectations, then down to a low point, before a possible "
        "recalibration.",
        "<p>Ask whether greenwashing and disclosure overload push expectations up or down.</p>",
    ),
    q="<p>In the ESG hype cycle, greenwashing and a “disclosure tsunami” lead towards:</p>",
    alternativer=[
        R("The low point of disillusionment"),
        F("The peak of inflated expectations", "The peak comes before: it is the ESG hype, with big claims and net zero pledges."),
        F("The trigger of the cycle", "The trigger is the start: ESG seen as risk management and a value driver."),
        F("Green competitiveness", "Green competitiveness is a phase on the historical timeline, not a point on the hype cycle."),
    ],
    kort="<p><b>The low point of disillusionment.</b> After the peak, greenwashing and disclosure overload bring "
         "disappointment.</p>",
    full="<p>The cycle: trigger, peak of inflated expectations, then greenwashing and a disclosure tsunami (CSRD, SFDR, "
         "Taxonomy, ISSB) as markets meet war in Ukraine and rate hikes, down to the low point of disillusionment. Fund flows "
         "showed the same roller coaster. From there a healthy recalibration may follow.</p>"
         "<p><b>Remember:</b> hype, then washing and overload, then disillusionment.</p>",
)

statisk(
    "gst-vd19", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Placing a market mood on the ESG hype cycle.",
        "The hype cycle has a trigger, a peak of inflated expectations, a low point of disillusionment and a possible "
        "recalibration. Each phase has typical signs in fund launches, corporate claims and standards.",
        "<p>Ask whether the signs in the scenario show rising or falling enthusiasm.</p>",
    ),
    q="<p>Many firms say “sustainability is in our DNA” and net zero by 2050 becomes the norm, after a rush of new ESG funds "
      "with few standards behind them. In the ESG hype cycle, this is:</p>",
    alternativer=[
        R("The peak of inflated expectations"),
        F("The low point of disillusionment", "The low point comes after, when greenwashing and disappointment set in."),
        F("The healthy recalibration", "Recalibration asks hard questions about materiality and plans. The scenario shows the opposite."),
        F("The trigger of the cycle", "The trigger is the first insight that ESG matters for risk and value, before the rush."),
    ],
    kort="<p><b>The peak of inflated expectations.</b> The ESG hype: big claims and net zero pledges everywhere.</p>",
    full="<p>On DNB's hype cycle, «Rush of ESG funds and ‘green’ companies; few standards» is the run-up and the ESG hype, "
         "«‘Sustainability is in our DNA’; net zero by 2050 the norm», is the peak of inflated expectations. Folketrygdfondet's observations told the "
         "same story, from ESG outperformance to greenwashing, a disclosure avalanche and «End of ESG?».</p>"
         "<p><b>Remember:</b> big claims, few standards = the peak.</p>",
)

# ===========================================================================
# Sement og CCS (Heidelberg Materials, DNB)
# ===========================================================================

# Begrep: Brevik CCS and Longship
janei(
    "gst-vj28", tema=G,
    q="<p>Is the share of CO2 that Brevik CCS can capture limited mainly by the size of the offshore storage site?</p>",
    ja=False,
    felle="<p>The limit is energy, not storage: the capture process runs on the plant's waste heat and there is only enough "
          "for about half of the emissions.</p>",
    kort="<p><b>No.</b> Capture is limited by available waste heat from the plant, not by storage capacity.</p>",
    full="<p>Brevik CCS captures about 400 000 tonnes of CO2 a year, around half of the plant's emissions. The share is "
         "limited by available waste heat: about 46 MW is recovered from the kiln and the CO2 compressor. The storage site "
         "in the North Sea (Northern Lights) also takes CO2 from other emitters, so storage is not the bottleneck.</p>"
         "<p><b>Remember:</b> capture needs energy; at Brevik the energy is waste heat.</p>",
    hjelp=hjelp3(
        "What limits how much CO2 a cement plant's capture unit can take out.",
        "Carbon capture needs a lot of energy to separate CO2 from the flue gas. At a cement plant this energy can come from "
        "heat the plant would otherwise waste.",
        "<p>Ask whether the bottleneck is at the plant or at the storage end.</p>",
    ),
)

janei(
    "gst-vj29", tema=G,
    q="<p>Can carbon capture at a cement plant let the producer sell a near-zero cement product?</p>",
    ja=True,
    felle="<p>Capture turns the plant's output into a new product: Heidelberg Materials sells captured volumes as near-zero "
          "cement (evoZero).</p>",
    kort="<p><b>Yes.</b> CCS brings new products to market, such as the world's first near-zero cement at scale.</p>",
    full="<p>Heidelberg Materials: «CCS brings new and unique products to market», with evoZero as the world's first near-zero "
         "cement at scale. The question is who pays for it: the green premium. Public procurement rules that count indirect "
         "emissions would let buyers reward such products.</p><p><b>Remember:</b> capture creates a low-carbon product to "
         "sell.</p>",
    hjelp=hjelp3(
        "The commercial side of carbon capture in cement.",
        "Carbon capture lowers the emissions tied to each tonne of cement produced at the plant. That can be marketed to "
        "buyers who care about the climate footprint of their materials.",
        "<p>Ask what a buyer gets when the plant's CO2 is captured and stored.</p>",
    ),
)

statisk(
    "gst-vk36", tema=G, type="begrep",
    hjelp=hjelp3(
        "The links in the Norwegian CCS chain.",
        "The chain has three steps: capture at industrial sources, transport of the CO2 and permanent storage under the "
        "seabed.",
        "<p>Pick the option that is a real step in moving CO2 from the plant to storage.</p>",
    ),
    q="<p>Which of these is a link in the Longship CCS chain?</p>",
    alternativer=[
        R("Transport to a receiving terminal"),
        F("Direct air capture in cities", "Longship captures CO2 from industrial sources, not from the air."),
        F("Storage in disused coal mines", "The CO2 goes by pipeline to storage under the North Sea."),
        F("Turning the CO2 into fuel", "Longship stores the CO2 permanently. It does not convert it."),
    ],
    kort="<p><b>Transport to a receiving terminal.</b> Capture, transport to Øygarden, then pipeline to storage under the North "
         "Sea.</p>",
    full="<p>Longship: (1) carbon capture from industrial sources, including the Brevik cement plant, (2) transport to the "
         "receiving terminal at Øygarden, (3) pipeline to storage in the North Sea (Northern Lights). The state funds the "
         "installation and ten years of operation. Other emitters, such as Yara Sluiskil, are commercial customers of "
         "Northern Lights.</p><p><b>Remember:</b> capture, transport, pipe, store.</p>",
)

statisk(
    "gst-vd20", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Why carbon capture matters more for cement than cleaner fuel alone.",
        "Most of cement's CO2 comes from the chemistry of turning limestone into lime. The rest comes from burning fuel to heat "
        "the kiln. A measure that only changes the fuel leaves the first part untouched.",
        "<p>Ask which of the two sources each measure can reach.</p>",
    ),
    q="<p>Which statement correctly distinguishes carbon capture at a cement plant from switching the kiln to cleaner fuel?</p>",
    alternativer=[
        R("Capture can also tackle CO2 released from the limestone itself"),
        F("Fuel switching removes the process emissions too", "Fuel switching reaches only the fuel share, not the CO2 the limestone gives off."),
        F("Capture needs no extra energy, unlike switching to cleaner fuel", "Capture needs a lot of energy. At Brevik it is limited by waste heat."),
        F("Both cut the same share of the emissions", "They reach different sources: capture can take process CO2, fuel switching cannot."),
    ],
    kort="<p><b>Capture can also tackle CO2 released from the limestone itself.</b> Calcination is the largest source and fuel "
         "switching cannot touch it.</p>",
    full="<p>Calcination (CaCO<sub>3</sub> → CaO + CO<sub>2</sub>) causes about 64% of the CO2 from cement production, fuel "
         "about 34%. Cleaner fuel can only cut the fuel part. Carbon capture takes CO2 from the flue gas whatever its source, "
         "which is why Brevik CCS is seen as a breakthrough for a hard-to-abate industry.</p>"
         "<p><b>Remember:</b> process emissions need capture.</p>",
)

# Begrep: cement and concrete footprint
janei(
    "gst-vj30", tema=G,
    q="<p>Is cement the main source of the CO2 emissions from concrete?</p>",
    ja=True,
    felle="<p>Cement is a small part of concrete by weight, but it causes the large majority of concrete's CO2 emissions.</p>",
    kort="<p><b>Yes.</b> Cement is about 14% of concrete by weight but about 91% of its CO2 emissions.</p>",
    full="<p>Concrete is sand and gravel (about 78% of the weight), cement or binder (about 14%), water and additives. By CO2 "
         "emissions the picture flips: cement causes about 91%, sand and gravel about 7%. Within cement production, "
         "calcination causes about 64% of the CO2. Cutting cement emissions is the key to low-carbon concrete.</p>"
         "<p><b>Remember:</b> small by weight, large by emissions.</p>",
    hjelp=hjelp3(
        "Where the CO2 in concrete comes from.",
        "Concrete is mostly sand and gravel by weight. The emissions depend on how energy- and process-intensive each "
        "ingredient is, not on its weight.",
        "<p>Ask which ingredient requires heating limestone in a kiln.</p>",
    ),
)

statisk(
    "gst-vk37", tema=G, type="begrep",
    hjelp=hjelp3(
        "Why cement is a hard-to-abate industry.",
        "Cement's CO2 comes from two sources: burning fuel to heat the kiln and a chemical reaction in the raw material. "
        "Only one of them depends on the energy source.",
        "<p>Ask what would remain if the kiln ran on clean energy.</p>",
    ),
    q="<p>Why can clean energy alone not remove the bulk of cement production's CO2 emissions?</p>",
    alternativer=[
        R("Most CO2 is released by the raw material itself"),
        F("Cement kilns cannot run on renewable electricity", "This is not the reason given. Even with clean fuel, the chemistry still releases CO2."),
        F("Concrete is mostly made of cement", "Concrete is mostly sand and gravel. Cement is a small share by weight."),
        F("Clean energy is not sold to industry", "Industry can buy clean energy. The problem lies in the chemistry."),
    ],
    kort="<p><b>Most CO2 is released by the raw material itself.</b> Calcination releases CO2 from limestone whatever the "
         "fuel.</p>",
    full="<p>In cement production, calcination (limestone CaCO<sub>3</sub> heated to CaO, releasing CO<sub>2</sub>) causes "
         "about 64% of the CO2, fuel about 34%. Clean energy can at best cut the fuel part. This is why Heidelberg Materials "
         "invests in carbon capture, which can take the process CO2 as well.</p>"
         "<p><b>Remember:</b> the chemistry, not the fuel, is the main source.</p>",
)

statisk(
    "gst-vk38", tema=G, type="begrep",
    hjelp=hjelp3(
        "Why low-carbon cement is seen as a cost-effective climate measure for society.",
        "In the construction industry's footprint, one material stands out as the largest single emission source. Cutting "
        "its emissions moves large volumes at once.",
        "<p>Ask what makes a measure cost-effective: the size of the source it reaches.</p>",
    ),
    q="<p>Using lower-carbon cement is called one of society's most cost-effective climate measures because concrete is:</p>",
    alternativer=[
        R("The biggest emission source in buildings"),
        F("The most expensive material in a new building", "Concrete is cheap per tonne. The point is the size of its emissions."),
        F("Exempt from carbon pricing", "Cement is covered by the EU ETS."),
        F("Mostly imported into Europe", "Most cement is produced locally. Imports are not the argument."),
    ],
    kort="<p><b>The biggest emission source in buildings.</b> Concrete is about a quarter of the construction industry's "
         "CO2 footprint.</p>",
    full="<p>A SINTEF note found that concrete alone accounts for about 25% of the construction industry's CO2 footprint, more "
         "than steel. Using CO2-reduced cement or concrete therefore reduces the single largest source of emissions from "
         "buildings and is one of the most cost-effective ways for society to cut large volumes of CO2. Concrete is by far "
         "the most produced material in the world.</p><p><b>Remember:</b> biggest source, biggest lever.</p>",
)

# Begrep: avoided emissions
janei(
    "gst-vj31", tema=G,
    q="<p>Can a growing firm report avoided emissions even while its own emissions rise?</p>",
    ja=True,
    felle="<p>Avoided emissions compare a solution with a reference scenario. They are not a cut in the firm's own emissions, "
          "so the two can move in different directions.</p>",
    kort="<p><b>Yes.</b> Avoided emissions measure what a solution saves against a reference scenario, not the firm's own "
         "emissions.</p>",
    full="<p>WBCSD defines avoided emissions as the estimated difference in full life-cycle GHG emissions between a scenario "
         "where a solution is used and a reference scenario where it is not. A heat pump maker can avoid emissions in "
         "customers' buildings while its own factory emissions grow with sales. That is why avoided emissions must be "
         "reported separately from scope 1 to 3.</p><p><b>Remember:</b> avoided emissions ≠ own emissions.</p>",
    hjelp=hjelp3(
        "What avoided emissions measure.",
        "Avoided emissions are an estimate of what happens when a solution is used instead of the most likely alternative. "
        "They are a different measure from the firm's own emission inventory.",
        "<p>Ask whether the two measures look at the same emissions.</p>",
    ),
)

statisk(
    "gst-vk39", tema=G, type="begrep",
    hjelp=hjelp3(
        "Which activities can give rise to avoided emissions.",
        "Avoided emissions come from a solution that, when used, leads to lower life-cycle emissions than the most likely "
        "alternative. Cutting your own emissions, buying offsets or selling assets is something else.",
        "<p>Find the option where a product replaces a higher-emitting alternative for its users.</p>",
    ),
    q="<p>For which of these could a firm most credibly claim avoided emissions?</p>",
    alternativer=[
        R("Insulation that cuts its customers' heating needs"),
        F("Offset certificates bought for its offices", "Offsets compensate for emissions elsewhere. They are not a solution that replaces a higher-emitting alternative."),
        F("Less business travel by its own staff", "This cuts the firm's own emissions, which are counted in its scope inventory."),
        F("Selling a high-emitting subsidiary to another owner", "Divesting moves emissions to a new owner. Nothing is avoided."),
    ],
    kort="<p><b>Insulation that cuts its customers' heating needs.</b> A solution in use, compared with the most likely "
         "alternative without it.</p>",
    full="<p>Avoided emissions need a solution and a reference scenario: the most likely alternative without the solution. "
         "Insulation lowers heating needs compared with buildings without it. Offsets, own cuts and divestment are not "
         "solutions used by others, so they do not give avoided emissions. DNB uses the concept when assessing clients' "
         "low-carbon products.</p><p><b>Remember:</b> a solution, used by others, against a likely alternative.</p>",
)

statisk(
    "gst-vd21", tema=G, type="tolkning",
    hjelp=hjelp3(
        "The difference between avoided emissions and a firm's emission inventory.",
        "A firm's scope 1, 2 and 3 emissions are its own inventory of emissions that actually occur. Avoided emissions are an "
        "estimate based on a comparison with a hypothetical alternative.",
        "<p>Ask which of the two measures needs a scenario that did not happen.</p>",
    ),
    q="<p>Which statement correctly distinguishes avoided emissions from a firm's scope 1 to 3 emissions?</p>",
    alternativer=[
        R("Avoided emissions are counterfactual; scopes are actual"),
        F("Avoided emissions are actual; scopes are counterfactual", "It is the other way round. Scopes record emissions that occur."),
        F("Avoided emissions: own sites; scopes: value chain", "Own sites are scope 1 and 2. Avoided emissions arise where the solution is used."),
        F("Both are actual; avoided emissions reduce scope 3", "Avoided emissions are an estimate and are reported separately."),
    ],
    kort="<p><b>Avoided emissions are counterfactual; scopes are actual.</b> One is a "
         "counterfactual estimate, the other an inventory.</p>",
    full="<p>WBCSD: avoided emissions are the estimated difference in life-cycle emissions between a solution scenario and a "
         "reference scenario, the most likely alternative without the solution. Scope 1, 2 and 3 record emissions that occur "
         "in the firm's own operations, energy purchases and value chain. The first depends on the choice of reference; the "
         "second does not.</p><p><b>Remember:</b> avoided = counterfactual; scopes = inventory.</p>",
)

# Begrep (nytt): public procurement and indirect emissions
janei(
    "gst-vj32", tema=G,
    q="<p>Under Norway's amended public procurement law, must contracting authorities take climate and environment into "
      "account in their purchases?</p>",
    ja=True,
    felle="<p>The new § 5b says the contracting authority «shall» take climate and environmental considerations into account "
          "in all procurements.</p>",
    kort="<p><b>Yes.</b> Climate and environmental weighting moved from decree to law, with a minimum weight in tenders.</p>",
    full="<p>The Public Procurement Law got a new § 5b, «Climate and environmental considerations»: the contracting authority "
         "shall take climate and environmental considerations into account in all procurements to reduce the overall climate "
         "footprint and environmental impact. A mandatory weighting of at least 30% moved from decree to law, in force from 1 "
         "July 2026. Heidelberg Materials called it a success in Parliament that still needs operationalisation.</p>"
         "<p><b>Remember:</b> public buyers shall weigh climate.</p>",
    hjelp=hjelp3(
        "How public procurement can create demand for low-carbon products.",
        "Public buyers are large customers of building materials. The law can make climate considerations voluntary or "
        "mandatory in their tenders.",
        "<p>Recall whether the new rule uses “may” or “shall”.</p>",
    ),
)

janei(
    "gst-vj33", tema=G,
    q="<p>Did the parliamentary majority want public buyers to consider only the direct emissions of a purchase?</p>",
    ja=False,
    felle="<p>The majority found the inclusion of indirect emissions, such as those from material use, «absolutely "
          "essential» to sustainable procurement.</p>",
    kort="<p><b>No.</b> The majority called including indirect emissions, for example from material use, absolutely "
         "essential.</p>",
    full="<p>The Parliamentary Committee's recommendation: procurements should not take into account only the direct "
         "emissions of an acquisition. Environmental requirements should also cover indirect emissions, for example those "
         "related to material use. This ensures equal treatment and real emission reductions. For a road or railway, the "
         "steel and concrete are the largest sources.</p><p><b>Remember:</b> procurement must count the materials.</p>",
    hjelp=hjelp3(
        "Which emissions public procurement should count.",
        "Direct emissions come from the purchased activity itself, such as machines on site. Indirect emissions come from "
        "producing the materials that go into it.",
        "<p>Ask where most of a building project's emissions arise.</p>",
    ),
)

statisk(
    "gst-vk40", tema=G, type="begrep",
    hjelp=hjelp3(
        "The emission category for materials a buyer purchases.",
        "Scope 1 is the firm's own direct emissions. Scope 2 is purchased energy. Scope 3 covers the rest of the value chain, "
        "upstream and downstream.",
        "<p>Place emissions from producing purchased materials in one of the three scopes.</p>",
    ),
    q="<p>For a public infrastructure owner, the emissions from producing the steel and concrete it buys fall under:</p>",
    alternativer=[
        R("Scope 3"),
        F("Scope 1", "Scope 1 is the owner's own direct emissions, such as its vehicles and machines."),
        F("Scope 2", "Scope 2 is emissions from purchased electricity and heat."),
        F("Avoided emissions", "Avoided emissions compare a solution with a reference scenario. They are not an inventory category."),
    ],
    kort="<p><b>Scope 3.</b> Purchased goods and services are upstream value chain emissions.</p>",
    full="<p>In Bane NOR's 2025 greenhouse gas inventory, procurement of goods and services made up about 90% of emissions, "
         "while its targets focused on direct emissions. Steel and concrete are the largest sources. These are scope 3 "
         "emissions: they occur at the producers but are caused by the buyer's purchases.</p>"
         "<p><b>Remember:</b> what you buy = scope 3.</p>",
)

statisk(
    "gst-vk41", tema=G, type="begrep",
    hjelp=hjelp3(
        "What a mandatory climate weighting in public tenders is meant to achieve.",
        "Low-carbon materials often cost more. Producers need to know that buyers will reward them before they invest in new "
        "technology.",
        "<p>Ask what a producer needs to see from buyers before it invests.</p>",
    ),
    q="<p>A mandatory minimum weight on climate in public tenders mainly aims to:</p>",
    alternativer=[
        R("Send a clear market signal to producers"),
        F("Raise the carbon price in the EU ETS", "Tender rules do not set the EU carbon price."),
        F("Fund carbon capture plants with state grants", "Grants are a separate tool, as in Longship. Tender rules work through demand."),
        F("Exempt public buyers from their scope 3 reporting", "Tender rules say nothing about exempting buyers from reporting."),
    ],
    kort="<p><b>Send a clear market signal to producers.</b> Producers invest when large buyers reward lower "
         "emissions.</p>",
    full="<p>Heidelberg Materials' key political actions: measure overall project emissions with indirect emissions included, "
         "judge cost efficiency in euros per kilo CO2, keep technology and competition neutrality and give a clear market "
         "signal. Public procurement is a large share of construction demand, so a binding climate weight tells producers "
         "that low-carbon products will be rewarded.</p><p><b>Remember:</b> procurement creates demand for green products.</p>",
)

statisk(
    "gst-vk42", tema=G, type="begrep",
    hjelp=hjelp3(
        "The political actions a cement producer asks for to reach climate targets at least cost.",
        "The chain of reasoning: political obligations under Paris and EU rules and the need to reach the targets in time "
        "for the least amount of public money. That points to measures that compare cost per unit of CO2 cut.",
        "<p>Find the option that compares measures by their cost per unit of CO2.</p>",
    ),
    q="<p>Which of these is a key political action to reach climate targets at least cost, seen from the cement industry?</p>",
    alternativer=[
        R("Judging measures by euros per kilo CO2"),
        F("Free emission allowances for all producers", "Free allowances weaken the carbon price signal. They are not on the list."),
        F("Lower carbon prices in the EU ETS", "Lower carbon prices would weaken the incentive to cut emissions."),
        F("Exempting cement from public tenders", "The aim is to include cement's emissions in tenders, not exempt it."),
    ],
    kort="<p><b>Judging measures by euros per kilo CO2.</b> Cost efficiency means getting the most CO2 cut per euro spent.</p>",
    full="<p>Under «Main challenges», Heidelberg Materials listed key political actions: measuring overall project emissions "
         "(indirect emissions must be included), cost efficiency in euros per CO2 kilo, technology and competition "
         "neutrality and a clear market signal. The myth to bust: that low-carbon concrete is more expensive, when measured "
         "per kilo of CO2 cut it can be among the cheapest measures.</p>"
         "<p><b>Remember:</b> compare climate measures by cost per kilo CO2.</p>",
)

statisk(
    "gst-vd22", tema=G, type="tolkning",
    hjelp=hjelp3(
        "What happens when a buyer's climate targets cover only its direct emissions.",
        "A public builder's own machines and vehicles are a small part of its footprint. Most emissions come from the "
        "materials it buys.",
        "<p>Compare the share the targets cover with the share that comes from purchases.</p>",
    ),
    q="<p>A rail infrastructure owner sets its climate targets on direct emissions, a small share of its footprint, while "
      "purchased goods and services make up about nine-tenths. This shows that:</p>",
    alternativer=[
        R("It overlooks its largest emission source"),
        F("Its scope 2 emissions are underreported each year", "Scope 2 is purchased energy. The scenario is about purchased goods."),
        F("It benefits from avoided emissions", "Avoided emissions compare solutions with a reference. They play no role here."),
        F("Its suppliers are outside the EU ETS", "Steel and cement are covered by the EU ETS. That is not the point here."),
    ],
    kort="<p><b>It overlooks its largest emission source.</b> Steel and concrete purchases dominate, but the targets "
         "cover direct emissions.</p>",
    full="<p>Bane NOR adopted a target to cut direct and indirect emissions by 50% by 2030, but direct emissions got the highest "
         "priority. Its inventory shows procurement of goods and services at about 90%. Heidelberg Materials' point: «Bane NOR "
         "measured on 1% of emissions … but steel and concrete largest emission sources». This is why procurement rules "
         "should include indirect emissions.</p><p><b>Remember:</b> what you measure decides what you cut.</p>",
)
