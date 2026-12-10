# -*- coding: utf-8 -*-
"""Eksamensuka, pakke E: 30 nye flervalg om gjesteforelesningene (tema «gjest»).

   gst-n01 … gst-n10  PwC (16. september): de tre tilnærmingene, modenhetsstien,
                      CSRD-strukturen (IRO), klimarisiko, attestasjon, vesentlige
                      ESRS-temaer, beste praksis, bruken av ESG-data, omstillingsplan
   gst-n11 … gst-n20  DNB (13. oktober): ESG-risikovurderingen, merkelappene i
                      gjeldsmarkedet, fasene, sosial og miljøregnskap (internt mot
                      eksternt), DAPL, grunner, dilemmaer, WEF, fysisk risiko
   gst-n21 … gst-n24  Folketrygdfondet: kreditor, minoritetsaksjonærer,
                      integrering i analysen, hypekurven på tvers av gjestene
   gst-n25 … gst-n29  Fondsfinans: greenwishing, «hva vil du oppnå», ingen
                      handling når risikoen er priset, vilkår for eierdialog,
                      skjult korrelasjon
   gst-n30            Heidelberg Materials: evoZero

   Gjesteforelesningene ble ikke tatt opp. Alt bygger på foilene (tekst i
   _tekst/ og bildefoilene i PDF-ene, lest side for side). Ingen kopi av gjest.py,
   rapportering.py eller bank.py: nye vinkler på de samme foilene.
"""
from trening_lib import *  # noqa: F401,F403

T = "gjest"

# ===========================================================================
# PwC
# ===========================================================================

statisk(
    "gst-n01", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about PwC's three approaches to sustainability work and the slogan attached to each.",
        "PwC's pyramid has three layers: reporting and attestation at the base, operations and innovation in the "
        "middle and strategy at the top. Each layer has its own driver and its own slogan.",
        "<p><b>Step 1: what does the firm actually change?</b> A report, its daily operations or its long-term "
        "direction?</p><p><b>Step 2: match the layer to its driver and slogan.</b></p>",
    ),
    q="<p>A Norwegian food producer rebuilds its production lines to cut waste and energy use. Nothing changes in "
      "its markets or its long-term direction and no new report is involved. The change is in how the products "
      "are made every day. Which of PwC's three approaches to sustainability is this?</p>",
    alternativer=[
        R("Transformation-driven work, «make it a reality», through operations and innovation"),
        F("Strategy-driven work, «design the new reality», which sets the firm's long-term direction",
          "The strategy layer decides where the firm is going. Here the direction is unchanged."),
        F("Reporting- and compliance-driven work, «keep it real», through reporting and attestation",
          "That layer is about the report and its assurance. The case involves no report."),
        F("Compliance work, «must do», which reduces operational and compliance risk",
          "«Must do» belongs to a different PwC slide, the sustainability maturity path. It is not one of the "
          "three approaches."),
    ],
    kort="<p><b>Transformation-driven, «make it a reality».</b> The firm changes how it operates day to day, which "
         "is PwC's operations and innovation layer.</p>",
    full="<p><b>The framework.</b> PwC showed a pyramid titled «Different approaches to sustainability, all "
         "equally important». At the base: reporting and attestation, driven by reporting and compliance, with the "
         "slogan «keep it real». In the middle: operations and innovation, driven by transformation, «make it a "
         "reality». At the top: strategy, strategy-driven, «design the new reality».</p>"
         "<p><b>Here.</b> The producer rebuilds its production lines. That is a change in operations, so it is the "
         "transformation-driven layer.</p>"
         "<p><b>The usual mix-up.</b> PwC used a second ladder in the same lecture, the sustainability maturity "
         "path (compliance, obligation, efficiency, leadership). Its words «must do» and «smart to do» are not "
         "the names of the three approaches.</p>"
         "<p><b>Why PwC cares.</b> Its message was that all three are needed and must connect: strategy sets the "
         "direction, transformation makes it happen and reporting keeps it honest.</p>"
         "<p><b>Remember:</b> strategy designs, transformation makes it real, reporting keeps it real.</p>",
)

statisk(
    "gst-n02", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about PwC's sustainability maturity path and which stage a firm's motive puts it in.",
        "The path has four stages, each with a short motto and typical gains. Ask why the firm acts: because it must, "
        "because others expect it, because it pays or because it opens new business.",
        "<p><b>Step 1: is there a legal duty or an outside expectation?</b></p>"
        "<p><b>Step 2: what is the gain?</b> Lower risk, lower costs or new growth?</p>",
    ),
    q="<p>A Nordic logistics firm uses route optimisation to cut fuel use and works with its suppliers to cut "
      "packaging. No law or customer demands it. Management does it because both moves lower costs in its own "
      "operations and in its value chain. Where is this on PwC's sustainability maturity path?</p>",
    alternativer=[
        R("Efficiency: «smart to do», through cost savings"),
        F("Compliance: «must do», reducing operational and compliance risk",
          "Compliance is driven by rules. The case says no law requires the changes."),
        F("Obligation: «expected to do», protecting the licence to operate",
          "Obligation is driven by what others expect. The case says no customer demands it."),
        F("Leadership: long-term viability through new business models and brand",
          "Leadership is about innovation and new business opportunities. Cutting fuel and packaging lowers costs "
          "in the existing business."),
    ],
    kort="<p><b>Efficiency, «smart to do».</b> The firm acts because it saves money in its own operations and its "
         "value chain, which is the efficiency stage.</p>",
    full="<p><b>The path.</b> PwC showed sustainability as a «journey» in four stages. Compliance, «must do»: "
         "reduce operational and compliance risk. Obligation, «expected to do»: licence to operate and less "
         "reputational risk. Efficiency, «smart to do»: operational and value chain cost savings. Leadership, "
         "long-term viability: innovation and growth, new business opportunities and models, brand "
         "enhancement.</p>"
         "<p><b>Here.</b> No rule and no customer pushes the firm. It acts because fuel and packaging savings lower "
         "its costs. That is the efficiency stage.</p>"
         "<p><b>The usual mix-up.</b> Any green project can look like «leadership». Leadership means new "
         "products, markets or business models. Doing the old business more cheaply is efficiency.</p>"
         "<p><b>The link to the course.</b> This is the win-win logic from lecture 2: sustainability that pays for "
         "itself.</p>"
         "<p><b>Remember:</b> must do, expected to do, smart to do, then leadership.</p>",
)

statisk(
    "gst-n03", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about how PwC links the stages of its sustainability maturity path to value.",
        "Along PwC's path runs a line with three labels: value protection, value creation and increasing value. "
        "Ask which stages guard against losses and which add gains.",
        "<p><b>Step 1: list the four stages in order.</b></p><p><b>Step 2: for each, ask whether its gains avoid a "
        "loss or add something new.</b></p>",
    ),
    q="<p>Which statement about PwC's sustainability maturity path is correct?</p>",
    alternativer=[
        R("The first stages mainly protect value, while efficiency and leadership create it"),
        F("Compliance is the stage where a firm creates the most new value",
          "Compliance reduces operational and compliance risk. That guards existing value rather than creating "
          "new value."),
        F("Leadership is mainly about reducing reputational and compliance risk",
          "Risk reduction belongs to the first two stages. Leadership is about innovation, new business models and "
          "brand."),
        F("Firms are meant to start at leadership and move down to compliance as they mature",
          "The path runs upwards: from compliance through obligation and efficiency to leadership."),
    ],
    kort="<p><b>Early stages protect value, later stages create it.</b> Compliance and obligation reduce risks; "
         "efficiency saves costs and leadership opens new business, so value rises along the path.</p>",
    full="<p><b>The slide.</b> PwC titled it «Sustainability is a journey and leadership can build increased value "
         "creation». The stages from the bottom: compliance (must do), obligation (expected to do), efficiency "
         "(smart to do) and leadership (long-term viability). A dotted line beside them goes from «value "
         "protection» through «value creation» to «increasing value».</p>"
         "<p><b>Why.</b> Compliance and obligation are defensive: they avoid fines, operational trouble and "
         "reputational damage and keep the licence to operate. Efficiency adds savings. Leadership adds growth from "
         "new products, business models and brand.</p>"
         "<p><b>The usual mix-up.</b> Treating sustainability as only a cost of compliance. PwC's point is the "
         "opposite: firms that move up the path turn sustainability into value creation.</p>"
         "<p><b>Remember:</b> the lower stages protect value, the upper stages create it.</p>",
)

statisk(
    "gst-n04", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the building blocks of CSRD reporting that PwC showed and which block handles what a "
        "company finds in its materiality work.",
        "PwC's CSRD slide puts double materiality on top. Below it are three blocks: governance roles, strategy and "
        "business model and the handling of impacts, risks and opportunities. Metrics and descriptions form the "
        "base.",
        "<p><b>Step 1: sort the three findings.</b> Which is an effect on nature, which a threat to the firm and "
        "which a chance for it?</p><p><b>Step 2: which block covers all three kinds together?</b></p>",
    ),
    q="<p>An EU water utility within the scope of CSRD finds three things. Its pumping stations disturb fish "
      "habitats. Droughts could raise its costs. Its leak-detection know-how could be sold to other cities. In the "
      "CSRD structure PwC showed, which element brings these three findings together?</p>",
    alternativer=[
        R("Handling of impacts, risks and opportunities (IRO)"),
        F("Indicators and descriptions, the data points that close each topic",
          "Indicators measure a topic once it is found material. Identifying the issues comes first."),
        F("Management, control, roles and responsibilities for sustainability",
          "That block is about who oversees the issues, not about what the issues are."),
        F("Alignment with the EU taxonomy's six environmental objectives",
          "The taxonomy says which activities count as sustainable. It does not sort a firm's impacts, risks and "
          "opportunities."),
    ],
    kort="<p><b>Handling IRO.</b> The habitat damage is an impact, drought a risk and leak detection an "
         "opportunity. CSRD asks the firm to identify all three through double materiality.</p>",
    full="<p><b>The structure.</b> PwC summed up CSRD and the ESRS in one picture. Double materiality sits on top, "
         "across environment, social and governance. Under it are three blocks: management, control, roles and "
         "responsibilities; strategy and business model; and handling of IRO, impacts, risks and opportunities. "
         "Indicators and descriptions form the base.</p>"
         "<p><b>Here.</b> The damage to fish habitats is an impact (inside-out). Higher costs from drought are a "
         "risk (outside-in). Selling know-how is an opportunity. All three are IROs, found by asking both "
         "materiality questions.</p>"
         "<p><b>The link to lecture 7.</b> Double materiality means the firm reports a topic if it matters either "
         "for people and planet or for the firm's finances. IRO is how CSRD puts that into practice.</p>"
         "<p><b>The usual mix-up.</b> Jumping straight to indicators. PwC warned that firms dive into details "
         "before deciding what is material.</p>"
         "<p><b>Remember:</b> double materiality finds the IROs; indicators then measure them.</p>",
)

statisk(
    "gst-n05", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about how PwC described physical climate risk for businesses today.",
        "PwC's slide on climate change makes points about timing, about how impacts grow, about where exposure comes "
        "from and about where losses show up in the accounts. It also lists climate myths to bust.",
        "<p><b>Step 1: for each option, ask which of PwC's points it touches.</b></p>"
        "<p><b>Step 2: check whether it agrees with PwC or repeats one of the myths.</b></p>",
    ),
    q="<p>Which statement matches PwC's view of physical climate risk?</p>",
    alternativer=[
        R("Impacts will worsen for decades however fast emissions fall"),
        F("A firm with a small carbon footprint has correspondingly little physical climate risk",
          "PwC said a firm's carbon footprint is irrelevant to its exposure. Risk comes through owned operations, "
          "supply chains and customer markets."),
        F("Physical losses will grow roughly in step with warming, that is in a straight line",
          "PwC said the deterioration in physical impacts and in their financial effects, will be exponential "
          "rather than linear."),
        F("Physical risk hits income through supply chains but leaves the balance sheet untouched",
          "PwC said the financial impacts hit both the balance sheet, through assets and profit and loss, through "
          "supply chains."),
    ],
    kort="<p><b>Impacts keep worsening for decades regardless.</b> PwC: the climate has already changed and impacts "
         "will deteriorate whatever the pace of decarbonisation. That makes it a today issue, not a 2050 one.</p>",
    full="<p><b>PwC's slide.</b> «Climate change has already happened.» Impacts will deteriorate for several decades "
         "regardless of how fast we decarbonise. The conditions for bigger events in more places are already in "
         "place. Deterioration will be exponential and so will the financial impacts, on the balance sheet "
         "(assets) and the P&amp;L (supply chains). A firm's carbon footprint is irrelevant to its exposure.</p>"
         "<p><b>The myths.</b> PwC listed beliefs to bust, among them «it is ages away, I think I heard 2050», "
         "«technology will solve it» and «so this is all about accelerating to get to net zero».</p>"
         "<p><b>Why the last myth matters.</b> Cutting emissions lowers future warming, but the warming already "
         "locked in still hits assets and supply chains. A net zero plan does not remove physical risk.</p>"
         "<p><b>The link to the course.</b> Physical risk and transition risk are separate (lectures 3, 12 and "
         "13). A firm can face both.</p>"
         "<p><b>Remember:</b> physical risk is here, grows exponentially and does not follow your own "
         "footprint.</p>",
)

statisk(
    "gst-n06", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about how the first CSRD sustainability statements were assured, according to PwC's benchmark.",
        "An auditor can give limited assurance, a lighter level of checking, or reasonable assurance, the level of a "
        "financial audit. The conclusion can be unqualified (clean) or qualified.",
        "<p><b>Step 1: which level of assurance did most reports get?</b></p>"
        "<p><b>Step 2: what kind of conclusion did most assured reports receive?</b></p>",
    ),
    q="<p>PwC's CSRD benchmark analysed more than 500 sustainability statements for 2025. Which statement about "
      "their assurance matches what PwC showed?</p>",
    alternativer=[
        R("Most had limited assurance and nearly all assured reports got an unqualified conclusion"),
        F("Most had reasonable assurance, the same level as an audit of the financial statements",
          "PwC's chart showed limited assurance for the large majority. Reasonable assurance was rare."),
        F("Most assured reports got a qualified conclusion because of gaps in the data",
          "PwC showed that almost all companies with external assurance got an unqualified conclusion."),
        F("Most reports were published without any external assurance at all",
          "Only a small number of the reports analysed had no assurance."),
    ],
    kort="<p><b>Mostly limited assurance, almost always unqualified.</b> About nine in ten reports had limited "
         "assurance and almost every assured company got a clean conclusion.</p>",
    full="<p><b>The benchmark.</b> PwC's slides «CSRD benchmark insight: attestation» showed that about 91% of the "
         "reports had limited assurance, a few had none or a mix and 99% of the companies assured by external "
         "providers got an unqualified conclusion. Only a small number of the reports were not assured.</p>"
         "<p><b>Limited against reasonable.</b> Limited assurance is a lighter check than the reasonable assurance "
         "of a financial audit. CSRD starts with limited assurance.</p>"
         "<p><b>Why it matters.</b> PwC opened with the trust gap: investors think sustainability reporting "
         "contains unsupported claims. Mandatory standards plus outside assurance are meant to close it. The "
         "benchmark shows assurance is now the norm, but at the lighter level.</p>"
         "<p><b>A caution.</b> The same slides showed that most companies mentioned limitations in their reports, "
         "such as missing data points. A clean conclusion does not mean complete data.</p>"
         "<p><b>Remember:</b> first-year CSRD reports were assured, mostly at the limited level.</p>",
)

statisk(
    "gst-n07", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about which ESRS topics companies in every sector reported as material in the first CSRD "
        "reports.",
        "PwC's heat map showed, sector by sector, the share of companies that reported each of the ten ESRS topics "
        "as material. Some topics varied a lot across sectors; a few were close to universal.",
        "<p><b>Step 1: ask which topics touch every business, whatever it makes.</b></p>"
        "<p><b>Step 2: ask which topics depend on having factories, water use or local sites.</b></p>",
    ),
    q="<p>PwC analysed the first 250 CSRD reports across six sectors, from financial services to energy and "
      "technology. Which pair of ESRS topics did almost every company in every sector report as material?</p>",
    alternativer=[
        R("Climate change and own workforce"),
        F("Pollution and water and marine resources",
          "These varied widely. Financial services and technology firms rarely reported pollution as material."),
        F("Biodiversity and affected communities",
          "These were reported by around half or fewer of the companies in most sectors."),
        F("Consumers and end-users and circular economy",
          "These varied by sector. Few energy companies reported consumers and end-users as material."),
    ],
    kort="<p><b>Climate change and own workforce.</b> Every sector reported them as material in nearly all "
         "reports, while topics like pollution varied with the business.</p>",
    full="<p><b>The heat map.</b> PwC's slide showed the share of companies reporting each of the ten ESRS topics "
         "as material. Climate change was close to 100% in all six sectors and so was own workforce. Business "
         "conduct was also high everywhere. Pollution ranged from about half or more of industrial and health "
         "companies to almost none of the technology firms.</p>"
         "<p><b>PwC's reading.</b> The materiality assessment made reports relevant for each sector: a bank does "
         "not need to report on pollution like a chemicals firm. But some topics matter for all.</p>"
         "<p><b>Why these two.</b> Every firm has employees and climate change reaches every firm through both "
         "impacts and risks. Pollution or water depend on having heavy operations.</p>"
         "<p><b>The usual mix-up.</b> Thinking CSRD forces all firms to report on everything. Double materiality "
         "filters topics; only those found material are reported.</p>"
         "<p><b>Remember:</b> climate and own workforce were material almost everywhere.</p>",
)

statisk(
    "gst-n08", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about PwC's four reflections on best practice in sustainability reporting.",
        "PwC's four points: keep financial and sustainability reporting consistent, remember the big picture, use "
        "digital tools wisely and build multidisciplinary teams. Match the problem in the case to the point it "
        "breaks.",
        "<p><b>Step 1: what exactly went wrong?</b> The data, the tools, the team or the link between two "
        "reports?</p><p><b>Step 2: which reflection addresses that problem?</b></p>",
    ),
    q="<p>A Nordic group's finance and sustainability staff work together in one joint team. Its sustainability "
      "statement counts emissions from a different set of subsidiaries than the group's financial statements "
      "consolidate. The auditor cannot reconcile the two reports. Which of PwC's best-practice points did the "
      "group ignore?</p>",
    alternativer=[
        R("Ensure consistency with the financial reporting"),
        F("Remember the big picture and focus on the material matters",
          "The problem is not lost focus. Both reports may cover material matters but use different "
          "boundaries."),
        F("Use digital tools wisely and be aware of their weaknesses",
          "Nothing in the case points to a faulty tool. The two reports were built on different scopes."),
        F("Establish multidisciplinary teams with a common language",
          "The case says finance and sustainability staff already work in one team."),
    ],
    kort="<p><b>Consistent reporting.</b> PwC said consistency between financial and sustainability reporting is "
         "crucial from the start. Different boundaries make the two reports impossible to reconcile.</p>",
    full="<p><b>PwC's reflections on best practice.</b> Ensure consistent reporting: consistency between financial "
         "and sustainability reporting is crucial from the start. Remember the big picture: firms dive into details "
         "instead of the material matters. Use digital tools wisely: be critical of new tools. Establish "
         "multidisciplinary teams: a prerequisite for common understanding and language.</p>"
         "<p><b>Here.</b> The team is already joint, so the failure is the mismatch between the scope of the two "
         "reports. That breaks the consistency point.</p>"
         "<p><b>Why it matters.</b> CSRD puts the sustainability statement in the management report, next to the "
         "financial statements and an auditor checks it. Figures that do not tie to the financial accounts "
         "undermine the trust the rules are meant to build.</p>"
         "<p><b>PwC's closing line.</b> «A just transition is our common goal, not the sustainability statement in "
         "itself.»</p>"
         "<p><b>Remember:</b> the sustainability numbers must tie to the financial numbers.</p>",
)

statisk(
    "gst-n09", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the four ways of using ESG data on PwC's slide «You cannot manage what you don't measure».",
        "PwC's four uses run from looking back to looking ahead: compliance with regulatory requirements, "
        "transparency and insights, operative decision support and strategic decision-making.",
        "<p><b>Step 1: is the data used for a report, for monitoring or for a decision?</b></p>"
        "<p><b>Step 2: is the decision a day-to-day operational one or about the long-term direction?</b></p>",
    ),
    q="<p>Before signing each new contract, a retailer's purchasing team screens the candidate suppliers against "
      "the requirements of supply chain due diligence law and picks the one with the lower carbon footprint. "
      "Which use of ESG data on PwC's slide is this?</p>",
    alternativer=[
        R("Operative decision support: ESG built into day-to-day operational decisions"),
        F("Compliance with regulatory requirements: regular external reporting that must be auditable",
          "That use is about the external report. The team uses the data to choose a supplier."),
        F("Transparency and insights: continuous internal reporting on what is happening now",
          "Monitoring tracks incidents and targets. Here the data decides a purchase."),
        F("Strategic decision-making: long-term direction and portfolio simulations",
          "The choice is one contract at a time, not the firm's long-term direction or product portfolio."),
    ],
    kort="<p><b>Operative decision support.</b> PwC's own example of this use is supplier screening under supply "
         "chain due diligence law. The data steers an everyday operational choice.</p>",
    full="<p><b>The slide.</b> «You cannot manage what you don't measure! ESG reporting and steering is more than "
         "compliance with regulatory requirements.» Four uses, from retrospective to forecast: compliance with "
         "regulatory requirements (reporting: what has happened?), transparency and insights (monitoring: what "
         "happens right now?), operative decision support and strategic decision-making (steering: what will "
         "happen?).</p>"
         "<p><b>Here.</b> ESG data decides which supplier gets each contract. PwC lists «supplier screening "
         "according to SCDDA», the supply chain due diligence act, under operative decision support.</p>"
         "<p><b>The usual mix-up.</b> Calling any use of data «reporting». PwC's point is that added value rises "
         "as data moves from the report into decisions.</p>"
         "<p><b>The link.</b> PwC's survey found that firms that use reporting data to inform other business "
         "operations find the reporting process more valuable.</p>"
         "<p><b>Remember:</b> report, monitor, then steer operations and strategy.</p>",
)

statisk(
    "gst-n10", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about what a climate transition plan contains, using the example PwC showed under CSRD.",
        "PwC said CSRD has made the requirements for a climate transition plan more explicit. Its example showed a "
        "baseline, targets for later years and the measures that lead from one to the other.",
        "<p><b>Step 1: what does the pledge leave out?</b></p>"
        "<p><b>Step 2: what would let an outsider check whether the firm is on track?</b></p>",
    ),
    q="<p>A container shipping company announces «net zero by 2050» and says nothing more. PwC said CSRD has made "
      "the requirements for a climate transition plan more explicit and showed Maersk's plan as an example. What "
      "would turn the pledge into a plan of that kind?</p>",
    alternativer=[
        R("A baseline, interim targets and the levers that close the gap"),
        F("A larger purchase of carbon offsets, so that the 2050 target is certain to be met",
          "Maersk's plan builds a path from efficiency measures and energy shifts. Buying offsets does not show how "
          "the firm itself gets there."),
        F("A high ESG rating from an external provider confirming the company's commitment",
          "A rating is someone else's opinion. A transition plan sets out the firm's own baseline, targets and "
          "measures."),
        F("Moving the target forward to 2040, which shows more ambition",
          "An earlier date with no path is still a fluffy target. The plan needs a starting point and the steps in "
          "between."),
    ],
    kort="<p><b>Baseline, interim targets and measures.</b> Maersk's plan starts from a base year, sets targets "
         "for 2030 and 2040 and shows which levers close the gap.</p>",
    full="<p><b>PwC's point.</b> «Fluffy sustainability targets no longer stand.» A credible target needs a base "
         "year and a long-term target state. Under CSRD, the requirements for a climate transition plan have become "
         "more explicit.</p>"
         "<p><b>The Maersk example.</b> The plan shows emissions for 2022 to 2024 (2022 as baseline), science-based "
         "targets for 2030 and 2040 and the levers in between: efficiency measures such as network and asset "
         "efficiency and energy shifts such as fuel shifts. The levers are ordered from those the company controls "
         "most to those it controls least, such as the outcome of IMO regulation.</p>"
         "<p><b>Here.</b> «Net zero by 2050» alone gives no way to check progress. A baseline, interim targets and "
         "named levers do.</p>"
         "<p><b>The link.</b> The hype curves from DNB and Folketrygdfondet ended in the same question: what is "
         "our transition plan?</p>"
         "<p><b>Remember:</b> a transition plan is a path, not just an end date.</p>",
)

# ===========================================================================
# DNB
# ===========================================================================

statisk(
    "gst-n11", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the four subjects in DNB's ESG risk assessment of corporate clients.",
        "DNB looks at goal achievement (delivery on ESG targets against peers), action plans (and the capacity to "
        "deliver them), responsible business conduct (controversies, how the client works with and reports on ESG) "
        "and compliance (current law, readiness for coming rules).",
        "<p><b>Step 1: is the adviser looking back at results or ahead at what the client plans?</b></p>"
        "<p><b>Step 2: does she also ask whether the client can deliver?</b></p>",
    ),
    q="<p>A DNB adviser meets a construction client. She asks whether it has a plan for cutting emissions from its "
      "machinery fleet and whether it has the staff and know-how to carry that plan out. Which subject of DNB's "
      "ESG risk assessment is she working on?</p>",
    alternativer=[
        R("Action plans"),
        F("Goal achievement",
          "Goal achievement compares what the client has delivered on its targets with peers. She asks about a "
          "plan and the capacity to execute it."),
        F("Responsible business conduct",
          "That subject is about controversies and how the client works with and reports on ESG."),
        F("Compliance",
          "Compliance asks whether the client follows the law and prepares for coming rules. No law is mentioned."),
    ],
    kort="<p><b>Action plans.</b> DNB asks what ESG-related action plans exist and whether the client has adequate "
         "knowledge and capacity to deliver them.</p>",
    full="<p><b>The assessment.</b> As part of its risk management, DNB assesses each client's inherent ESG risks "
         "and how well it mitigates them, along four subjects. Goal achievement: is the client delivering on its "
         "ESG targets, compared with peers and best practice? Action plans: what plans exist and is there adequate "
         "knowledge and capacity to deliver? Responsible business conduct: what level of controversy and how does "
         "the client work with and report on ESG? Compliance: does it follow laws and prepare for upcoming "
         "regulation?</p>"
         "<p><b>Here.</b> She asks about a plan and the capacity to execute it. That is action plans.</p>"
         "<p><b>Why a bank asks.</b> A plan without capacity will not lower the client's risk and the client's "
         "risk is the bank's credit risk (lecture 11).</p>"
         "<p><b>The usual mix-up.</b> Goal achievement looks at results so far; action plans look ahead.</p>"
         "<p><b>Remember:</b> results, plans, conduct and law: four subjects.</p>",
)

statisk(
    "gst-n12", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about what DNB's ESG risk assessment of a corporate client actually measures.",
        "DNB described the assessment as part of its risk management. Two things are judged together: the risk that "
        "comes with the client's business and what the client does about it.",
        "<p><b>Step 1: does the assessment rest on one number or on judgement?</b></p>"
        "<p><b>Step 2: does it look only at the industry or also at the client's own handling?</b></p>",
    ),
    q="<p>Two shipping companies with the same fleet size and routes ask DNB for loans. Which statement describes "
      "how DNB's ESG risk assessment treats them?</p>",
    alternativer=[
        R("It weighs each client's inherent ESG risks and its mitigation of them"),
        F("It gives both the same assessment, since their sector and size set the risk",
          "DNB looks at how well each client mitigates its risks. Two firms in the same sector can handle them "
          "very differently."),
        F("It relies on one external ESG rating per client, which sets the result",
          "DNB's assessment covers four subjects judged by the bank. It does not hand the result to a rating "
          "provider."),
        F("It checks only whether each client complies with current environmental law",
          "Compliance is one of four subjects. Goal achievement, action plans and business conduct count too."),
    ],
    kort="<p><b>Inherent risk and mitigation.</b> DNB assesses both the ESG risks that come with a client's "
         "business and how well the client handles them, so two similar firms can score differently.</p>",
    full="<p><b>DNB's wording.</b> «As part of our risk management, we assess our customers' inherent ESG risks "
         "and how well they mitigate them.» The subjects are goal achievement, action plans, responsible business "
         "conduct and compliance.</p>"
         "<p><b>Here.</b> The two shipping firms share inherent risk: same sector, fleet and routes. But one may "
         "have credible targets, a plan with capacity behind it and a clean record, while the other has none. The "
         "assessment separates them.</p>"
         "<p><b>The link to lecture 11.</b> ESG reaches a bank through credit risk: the client's ability to repay "
         "and the value of its collateral. Mitigation lowers both.</p>"
         "<p><b>The usual mix-up.</b> Treating sector as destiny, which is exclusion logic. DNB's approach judges "
         "the client inside the sector.</p>"
         "<p><b>Remember:</b> inherent risk minus mitigation, judged on four subjects.</p>",
)

statisk(
    "gst-n13", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about the labels in the sustainable debt market as DNB defined them.",
        "DNB split the products into two groups: those whose proceeds are earmarked for specific investments and "
        "those that fund general corporate purposes with terms linked to sustainability targets.",
        "<p><b>Step 1: for each label, ask what the money may be used for.</b></p>"
        "<p><b>Step 2: ask what is tied to sustainability: the use of the money or the price?</b></p>",
    ),
    q="<p>Which statement matches DNB's overview of the sustainable debt market?</p>",
    alternativer=[
        R("Sustainability-linked bonds and loans may fund general corporate purposes"),
        F("Social bonds may fund green and social projects in any combination",
          "A bond funding both green and social projects is a sustainability bond. Social bonds earmark the money "
          "for social benefits."),
        F("Transition bonds fund general purposes, with the coupon tied to emission targets",
          "Transition bonds earmark the proceeds for transition investments. A coupon tied to targets describes a "
          "sustainability-linked bond."),
        F("Green loans fund general purposes, with a margin that rises or falls with targets",
          "Green loans earmark the proceeds for investments with environmental benefits. A margin tied to targets "
          "describes a sustainability-linked loan."),
    ],
    kort="<p><b>Linked products fund general purposes.</b> In DNB's definitions, sustainability-linked bonds and "
         "loans tie their financial terms to sustainability performance targets, not the use of the money.</p>",
    full="<p><b>DNB's definitions.</b> Earmarked: green bonds and green loans (environmental benefits), social "
         "bonds (social benefits), sustainability bonds (environmental and/or social benefits) and transition bonds "
         "(transition investments, often inspired by ICMA's Green Bond Principles and Climate Transition Finance "
         "Handbook). General corporate purpose: sustainability-linked bonds, with financial terms linked to "
         "sustainability performance targets and sustainability-linked loans, with the loan margin linked to such "
         "targets.</p>"
         "<p><b>The dividing line.</b> Use of proceeds against performance-linked pricing, the same line lectures "
         "10 and 11 draw between green and sustainability-linked instruments.</p>"
         "<p><b>The market.</b> DNB's chart of global issuance (Bloomberg, DNB Carnegie) showed green bonds as the "
         "largest category.</p>"
         "<p><b>The usual mix-up.</b> Thinking every sustainability label restricts the money. Only the earmarked "
         "group does.</p>"
         "<p><b>Remember:</b> earmarked money or linked price: ask which one the label ties.</p>",
)

statisk(
    "gst-n14", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the phases in DNB's timeline of sustainable finance in Norway.",
        "DNB's timeline has five phases, from screening out firms to a question mark over ESG. Each phase is named "
        "after its main tools and has typical events.",
        "<p><b>Step 1: what tools does the fund use in the case?</b></p>"
        "<p><b>Step 2: which phase is named after those tools?</b></p>",
    ),
    q="<p>A Norwegian state fund adopts ethical guidelines and sets up an independent council that recommends which "
      "companies to exclude. A decade later it publishes a responsible investment strategy for how it votes and "
      "engages with companies. In DNB's timeline, which phase do these steps define?</p>",
    alternativer=[
        R("Ethics and active ownership"),
        F("Exclusion",
          "The first phase is built on screening out firms. The case adds ethical guidelines and voting and "
          "engagement."),
        F("Green competitiveness",
          "That phase starts when the Paris Agreement and Carney's speech make climate risk a finance issue."),
        F("Regulation",
          "That phase is about rules such as SFDR and CSRD. The fund's guidelines and strategy are its own "
          "choices."),
    ],
    kort="<p><b>Ethics and active ownership.</b> DNB placed the ethical guidelines and Council on Ethics for NBIM "
         "and NBIM's responsible investment strategy in this phase.</p>",
    full="<p><b>DNB's timeline.</b> Phase 1, exclusion (1987 to 2001): Storebrand's early steps. Phase 2, ethics "
         "and active ownership (2002 to 2014): ethical guidelines and a Council on Ethics for NBIM (2004), "
         "sustainable value creation initiated by the financial sector (2008), NBIM's responsible investment "
         "strategy (2014). Phase 3, green competitiveness (2015 to 2019): the Paris Agreement and Carney's speech "
         "make climate risk a finance issue. Phase 4, regulation (2020 to 2024): SFDR, CSRD into the Accounting "
         "Act, banks pass ESG requirements to SMEs through credit. From 2025: «End of ESG?»</p>"
         "<p><b>Here.</b> The case describes NBIM's ethical guidelines and Council on Ethics, then its "
         "responsible investment strategy. That is phase 2.</p>"
         "<p><b>The usual mix-up.</b> Exclusions continue in phase 2, but the new element is ethics plus voting "
         "and engagement.</p>"
         "<p><b>Remember:</b> exclusion, ethics and ownership, green competitiveness, regulation, recalibration.</p>",
)

statisk(
    "gst-n15", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the two sides of social and environmental accounting in the PhD project DNB's speaker "
        "presented.",
        "The project studies how social and environmental accounting becomes institutionalised, a taken-for-granted "
        "practice. It has an external side, disclosure and reporting and an internal side, management accounting.",
        "<p><b>Step 1: who uses the information in the case?</b></p>"
        "<p><b>Step 2: is it published to outsiders or used for the bank's own decisions?</b></p>",
    ),
    q="<p>A bank starts using its corporate clients' emissions data to set internal credit limits and loan prices. "
      "None of this appears in its published reports. In the PhD project Anna Eitrem presented in the DNB guest "
      "lecture, which side of social and environmental accounting is this?</p>",
    alternativer=[
        R("The internal side: management accounting that informs decisions"),
        F("The external side: disclosure and reporting to outsiders",
          "The case says none of it is published. The data is used inside the bank."),
        F("The external side, because the data comes from clients outside the bank",
          "The side depends on how the information is used, not where it comes from. Here it steers internal "
          "decisions."),
        F("Neither side, because institutionalisation only covers what the law requires",
          "On the slide, institutionalisation means a taken-for-granted practice and a normative prescription for "
          "action, not only legal rules."),
    ],
    kort="<p><b>Internal management accounting.</b> The bank uses the data for its own credit decisions and "
         "pricing, not for disclosure.</p>",
    full="<p><b>The project.</b> «The institutionalisation of social and environmental accounting.» "
         "Institutionalisation is defined as a taken-for-granted practice and a normative prescription for action. "
         "Social and environmental accounting has an «external» side, disclosure and reporting and an «internal» "
         "side, management accounting.</p>"
         "<p><b>Here.</b> Emissions data shapes credit limits and loan prices but is never published. That is "
         "internal management accounting.</p>"
         "<p><b>Why it matters.</b> Reporting can stay a compliance exercise. Sustainability changes decisions only "
         "when it enters internal accounting and steering. PwC made the same point with its ladder from reporting "
         "to steering.</p>"
         "<p><b>The usual mix-up.</b> Deciding the side by where data comes from. What counts is its use.</p>"
         "<p><b>Remember:</b> external is what you disclose; internal is what you decide with.</p>",
)

statisk(
    "gst-n16", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about why a bank is held responsible for the projects its clients build.",
        "Lecture 11: a bank's own operations are small. Its material sustainability issues are indirect: they run "
        "through the clients and projects it finances.",
        "<p><b>Step 1: who builds and owns the pipeline?</b></p>"
        "<p><b>Step 2: what is the bank's link to it?</b></p>",
    ),
    q="<p>Indigenous groups and activists protest against an oil pipeline in North Dakota built by another company. "
      "Some carry a banner reading «DNB out of DAPL» and people post messages on DNB's Facebook page asking it to "
      "stop financing the pipeline. Using lecture 11, why is DNB a target at all?</p>",
    alternativer=[
        R("A bank's main impacts run through what it finances, so a client's project becomes its issue"),
        F("Banks own the projects they lend to until the loans are repaid",
          "A lender does not own the borrower's project. Its link is the financing."),
        F("Banks' own offices and travel are a major source of emissions",
          "A bank's direct footprint is small. The protest is about a project it helps finance."),
        F("Protests against banks are misdirected, since only shareholders bear responsibility",
          "DNB's speakers posed the question of how far a bank's responsibility goes. They did not say it stops at "
          "shareholders."),
    ],
    kort="<p><b>Impacts through financing.</b> A bank's material sustainability issues are indirect: they come "
         "from its clients. Financing a contested project makes the bank part of the controversy.</p>",
    full="<p><b>The case.</b> DNB's slides showed protests against the Dakota Access Pipeline (DAPL), a banner "
         "«DNB out of DAPL», a sit-in protest and Facebook messages such as «Please do not finance the "
         "Dakota pipeline». The speakers then asked: how far does a bank's responsibility go and should it hold "
         "customers to higher standards than the law requires?</p>"
         "<p><b>The link to lecture 11.</b> A bank's direct footprint is small. Its sustainability impact and its "
         "risk, sit in the loan book. That is why the course calls a bank's material issues indirect.</p>"
         "<p><b>Why the bank cares.</b> The protest threatens its reputation and licence to operate, two of DNB's "
         "reasons why banks should care about ESG.</p>"
         "<p><b>The usual mix-up.</b> Thinking a lender is neutral because it does not build the project. Money is "
         "what makes the project possible.</p>"
         "<p><b>Remember:</b> a bank's footprint is its loan book.</p>",
)

statisk(
    "gst-n17", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the reasons the DNB speakers gave for why banks should care about ESG.",
        "DNB listed four reasons: people and money, growth, lower risk and permission to operate. Ask what the bank "
        "gains or avoids in the case.",
        "<p><b>Step 1: is the bank avoiding a loss or chasing a gain?</b></p>"
        "<p><b>Step 2: is the gain about people, money, markets or permission to operate?</b></p>",
    ),
    q="<p>A Norwegian bank sees fast-rising demand for loans to heat-pump installers and for energy upgrades of "
      "older homes. It builds a dedicated team and new loan products to win this business. Which of the DNB "
      "speakers' reasons why banks should care about ESG does this illustrate?</p>",
    alternativer=[
        R("New growth opportunities"),
        F("Attract talent and capital",
          "That reason is about recruiting staff and funding the bank. Here the bank chases new lending "
          "business."),
        F("Risk mitigation",
          "Risk mitigation lowers losses on existing exposures. The case is about new demand and new products."),
        F("Licence to operate",
          "Licence to operate is about keeping society's acceptance. Nobody is threatening the bank here."),
    ],
    kort="<p><b>New growth opportunities.</b> The transition creates new demand for financing and the bank builds "
         "products to capture it.</p>",
    full="<p><b>DNB's reasons.</b> «Why should the banks care about ESG?» Attract talent and capital, new growth "
         "opportunities, risk mitigation and licence to operate, with «other» left open for discussion.</p>"
         "<p><b>Here.</b> Heat pumps and energy upgrades are a growing market. The bank's new team and products are "
         "about earning more, not avoiding losses. That is growth.</p>"
         "<p><b>The link.</b> DNB's own product range shows the same: green loans, transition loans and "
         "sustainability-linked loans and the global market for sustainable bonds and loans it charted.</p>"
         "<p><b>The usual mix-up.</b> Calling every ESG step risk mitigation. Ask whether the bank protects "
         "existing value or wins new business.</p>"
         "<p><b>Remember:</b> people and money, growth, risk, permission: four reasons.</p>",
)

statisk(
    "gst-n18", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the dilemmas the DNB speakers said must be handled responsibly in the transition.",
        "DNB listed six dilemmas, each a trade-off between two goods. They concern nature and land, the speed of "
        "decisions, energy prices, new or old assets, security of supply and human rights in mineral supply.",
        "<p><b>Step 1: what is traded away in the case?</b> Nature, process, price, supply or human rights?</p>"
        "<p><b>Step 2: name the dilemma on that axis.</b></p>",
    ),
    q="<p>To meet its climate targets faster, a government proposes to shorten public consultations and limit local "
      "appeals against new wind farms. Which of the dilemmas the DNB speakers presented is this?</p>",
    alternativer=[
        R("Democracy against pace"),
        F("Renewable energy against biodiversity and preserving land",
          "That dilemma is about nature and land. Here the trade-off is about who gets a say and how fast."),
        F("Security of supply against lower greenhouse gas emissions",
          "That dilemma weighs reliable energy against cleaner energy. The proposal changes the decision process."),
        F("Build new or retrofit",
          "That dilemma is about new assets against upgrading old ones. Nothing in the case concerns that choice."),
    ],
    kort="<p><b>Democracy against pace.</b> Faster building comes at the cost of public participation and local "
         "say.</p>",
    full="<p><b>DNB's dilemmas.</b> «Dilemmas we need to address responsibly»: renewable energy against "
         "biodiversity and preserving land; democracy against pace; affordable energy or social unrest; build new or "
         "retrofit; security of supply against lower emissions; local mineral extraction or import from countries "
         "with no human rights protection.</p>"
         "<p><b>Here.</b> Shorter consultations and fewer appeals speed up the build-out, but citizens lose say. "
         "That is democracy against pace.</p>"
         "<p><b>The link.</b> DNB's Fosen case, wind turbines on reindeer grazing land and the 2023 protests in "
         "Oslo, shows how such trade-offs land on banks that finance the projects.</p>"
         "<p><b>The usual mix-up.</b> Wind farms point to the nature dilemma, but read what is given up: here it "
         "is the process.</p>"
         "<p><b>Remember:</b> name the dilemma by what is sacrificed.</p>",
)

statisk(
    "gst-n19", tema=T, type="fakta",
    hjelp=hjelp3(
        "This is about the World Economic Forum's ranking of global risks that DNB showed.",
        "The Global Risks Report ranks risks by severity over two horizons, two years and ten years and sorts them "
        "into economic, environmental, geopolitical, societal and technological categories.",
        "<p><b>Step 1: which category dominates the long horizon?</b></p>"
        "<p><b>Step 2: which kind of risk tops the short horizon?</b></p>",
    ),
    q="<p>DNB showed the World Economic Forum's Global Risks Report 2026, which ranks risks over two years and over "
      "ten years. Which statement matches the ranking?</p>",
    alternativer=[
        R("Environmental risks lead over ten years, geoeconomic confrontation over two"),
        F("Extreme weather events lead both the two-year and the ten-year list",
          "Extreme weather leads only the ten-year list. A geopolitical risk tops the two-year list."),
        F("Misinformation leads the ten-year list, ahead of all environmental risks",
          "Misinformation is high on both lists but below several environmental risks over ten years."),
        F("Environmental risks appear only on the ten-year list, not on the two-year list",
          "Extreme weather and pollution are on the two-year list too, just lower."),
    ],
    kort="<p><b>Environment dominates the long run.</b> Extreme weather, biodiversity loss and critical change to "
         "Earth systems lead the ten-year list; geoeconomic confrontation leads over two years.</p>",
    full="<p><b>The ranking.</b> Two years: geoeconomic confrontation, misinformation and disinformation, societal "
         "polarisation, extreme weather events, state-based armed conflict and more. Ten years: extreme weather "
         "events, biodiversity loss and ecosystem collapse, critical change to Earth systems, misinformation, "
         "adverse outcomes of AI and natural resource shortages.</p>"
         "<p><b>The point.</b> Short-term worries are geopolitical and societal. Over a longer horizon environmental "
         "risks take over. PwC made the same point: the WEF sees climate change as the biggest risk over ten "
         "years.</p>"
         "<p><b>The link to the course.</b> Lecture 13: governments have short horizons, while climate risk builds "
         "over the long term. A firm or bank that looks only two years ahead will underweight the risks that matter "
         "most over its assets' lives.</p>"
         "<p><b>Remember:</b> over ten years, the top risks are environmental.</p>",
)

statisk(
    "gst-n20", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about which reason for caring about ESG and which type of climate risk, a bank's review "
        "reflects.",
        "DNB's reasons: talent and capital, growth, risk mitigation, licence to operate. Climate risk is physical "
        "(acute events or chronic shifts) or transition (policy, technology, markets).",
        "<p><b>Step 1: what caused the losses in the case?</b></p>"
        "<p><b>Step 2: what does the bank want from the review: a gain or a smaller loss?</b></p>",
    ),
    q="<p>DNB's slides showed that the storms «Hans» in 2023 and «Amy» in 2025 led to large natural disaster "
      "compensation payouts in Norway. After such events, a bank reviews how much of its mortgage collateral lies in "
      "flood-prone areas. What does the review reflect?</p>",
    alternativer=[
        R("Risk mitigation against acute physical climate risk"),
        F("Risk mitigation against transition risk from climate policy",
          "Floods and storms are physical events. Transition risk comes from policy, technology or market "
          "shifts."),
        F("Licence to operate against reputational risk",
          "The bank is checking the value of its collateral, not its standing in society."),
        F("New growth opportunities in chronic physical risk",
          "The review aims to limit losses. Storms and floods are sudden events, which makes them acute."),
    ],
    kort="<p><b>Risk mitigation, acute physical risk.</b> Storms and floods are acute physical events that can cut "
         "the value of collateral, so the bank reviews its exposure to limit losses.</p>",
    full="<p><b>The slides.</b> DNB showed extreme events in Nepal and southern France in 2026 and two "
         "Norwegian storms with natural disaster compensation of NOK 2 billion («Hans», 2023) and NOK 3 billion "
         "(«Amy», 2025). Physical climate risk is already hitting Norway.</p>"
         "<p><b>The risk type.</b> Physical risk is acute (sudden events such as storms and floods) or chronic "
         "(slow shifts such as rising sea levels). Transition risk comes from the move to a low-carbon economy.</p>"
         "<p><b>The reason.</b> A bank's exposure runs through credit: borrowers' ability to repay and the value of "
         "collateral (lecture 11). Mapping collateral in flood zones is risk mitigation. Pillar 3 also asks banks to "
         "disclose physical risk exposures by geography.</p>"
         "<p><b>The usual mix-up.</b> Calling every climate risk «transition».</p>"
         "<p><b>Remember:</b> storms are acute physical risk; for a bank they reach the collateral.</p>",
)

# ===========================================================================
# Folketrygdfondet
# ===========================================================================

statisk(
    "gst-n21", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about whether Folketrygdfondet's role as a responsible investor stops at shares.",
        "Folketrygdfondet said it reaches its goal through active management and by being a responsible owner and "
        "creditor. Its published expectations to companies list the topics it cares about.",
        "<p><b>Step 1: in which capacity does the fund hold this company's paper?</b></p>"
        "<p><b>Step 2: do its expectations cover that capacity?</b></p>",
    ),
    q="<p>Folketrygdfondet holds bonds issued by a listed Norwegian company but owns none of its shares. The company "
      "plans a new bond issue. Do Folketrygdfondet's expectations to companies apply to it?</p>",
    alternativer=[
        R("Yes: the fund is a responsible creditor too and its expectations cover bond issuance"),
        F("No: as a bondholder the fund leaves ESG questions to the company's shareholders",
          "The fund describes itself as a responsible owner and creditor and its expectations include a section on "
          "bond issuance."),
        F("Partly: bonds fall under ethical exclusion, while dialogue follows voting rights",
          "Its slide on instruments shows expectations and company dialogue in use for corporate bonds too."),
        F("Yes, but the bond section is addressed to the lead manager, not to the issuer",
          "The bond section covers both the issuer's role and the lead manager's role in the issue."),
    ],
    kort="<p><b>Yes.</b> Folketrygdfondet is a responsible owner and creditor. Its expectations cover bond "
         "issuance, both the issuer's role and the lead manager's role.</p>",
    full="<p><b>The fund's words.</b> «We have one goal: highest possible return over time. We achieve this through "
         "active management and by being a responsible owner and creditor.»</p>"
         "<p><b>The expectations.</b> Updated in December 2025, they cover strategy, capital structure and financial "
         "targets, anti-corruption, human and labour rights, climate, nature, remuneration and bond issuance, with "
         "the issuer's and the lead manager's roles. Its table of instruments shows expectations, company dialogue "
         "and voting marked for Norwegian corporate bonds as well as equities.</p>"
         "<p><b>Here.</b> The fund is a creditor and the issue is a bond. The expectations apply.</p>"
         "<p><b>The link to lecture 10.</b> Bond investors carry the downside of ESG risk, which is why creditor "
         "engagement matters even without votes at the general meeting.</p>"
         "<p><b>Remember:</b> owner and creditor: the fund's role covers both.</p>",
)

statisk(
    "gst-n22", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about one of the five points in Folketrygdfondet's approach to ESG.",
        "Folketrygdfondet's approach has five points: a financial approach to ESG, integration in the investment "
        "process, engagement first, protecting smaller owners and well-functioning markets through clear "
        "expectations.",
        "<p><b>Step 1: whose interests clash in the case?</b></p>"
        "<p><b>Step 2: which point in the approach speaks to that clash?</b></p>",
    ),
    q="<p>A listed Norwegian company's controlling owner holds 55% of the shares. He proposes that the company buy a "
      "business from him at a price an independent valuer finds too high. Folketrygdfondet holds 8%. Which point "
      "in Folketrygdfondet's approach is most directly at stake?</p>",
    alternativer=[
        R("Promoting the interests of minority shareholders"),
        F("Ethical exclusions of companies that breach fundamental norms",
          "An overpriced deal with the main owner is a governance conflict, not a breach of ethical norms that "
          "calls for exclusion."),
        F("A financial approach to ESG built on climate expectations",
          "Nothing in the case concerns climate. The issue is value moving from the company to its main owner."),
        F("Representation on the company's nomination committee",
          "Nomination committees propose board members. The case is about one transaction."),
    ],
    kort="<p><b>Minority shareholders.</b> The deal would move value from all owners to the controlling owner. "
         "Folketrygdfondet's approach includes promoting minority shareholders' interests.</p>",
    full="<p><b>The approach.</b> Folketrygdfondet summed up its approach to ESG: financial approach, ESG integrated "
         "into the investment process, prioritise engagement, promote the interests of minority shareholders, "
         "contribute to well-functioning markets.</p>"
         "<p><b>Here.</b> The controlling owner sits on both sides of the deal. If the company overpays, he gains "
         "and the other owners lose. A minority owner with 8% cannot block it alone but can use its voice.</p>"
         "<p><b>Why it is ESG.</b> The G in ESG covers how owners are treated. Its qualitative analysis looks at "
         "corporate governance, including ownership structure.</p>"
         "<p><b>The link to lecture 5.</b> Agency problems also arise between owners, not only between owners and "
         "managers. A large investor standing up for small ones supports well-functioning markets.</p>"
         "<p><b>Remember:</b> the G includes protecting minority owners.</p>",
)

statisk(
    "gst-n23", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about where sustainability enters Folketrygdfondet's equity management.",
        "Folketrygdfondet's slides show two levels of analysis, the company and the portfolio, each with a "
        "qualitative and a quantitative side.",
        "<p><b>Step 1: at which levels does the fund analyse its investments?</b></p>"
        "<p><b>Step 2: is sustainability a separate step or part of each analysis?</b></p>",
    ),
    q="<p>Which statement describes how Folketrygdfondet builds sustainability into its equity management?</p>",
    alternativer=[
        R("It sits in company and portfolio analysis, both qualitative and quantitative"),
        F("It is a separate ESG score added after the valuation is finished",
          "The fund says sustainability is integrated into its company analysis, not bolted on afterwards."),
        F("It works only through exclusion lists, while the analysis stays purely financial",
          "Exclusions are one of six tools. Sustainability is also part of the analysis itself."),
        F("It enters the qualitative assessment of strategy but never the cash flows or cost of capital",
          "The quantitative side covers cash flow, growth, cost of capital, capital return and multiples and "
          "sustainability is integrated there too."),
    ],
    kort="<p><b>Both levels, both sides.</b> Folketrygdfondet integrates sustainability into its investment "
         "philosophy: company analysis and portfolio analysis, each qualitative and quantitative.</p>",
    full="<p><b>The slides.</b> «Sustainability is integrated into our investment philosophy»: portfolio analysis "
         "and company analysis, each with a qualitative and a quantitative side. «Sustainability is integrated into "
         "our company analysis»: qualitative (strategy, corporate governance, competitive position) and "
         "quantitative (cash flow, growth, cost of capital, capital return, pricing multiples), framed by "
         "regulation, policy, sector dynamics, trends and macro.</p>"
         "<p><b>Details.</b> Under strategy the fund looks for a sustainable business model; under corporate "
         "governance it looks at board composition, remuneration, reporting and corporate social "
         "responsibility.</p>"
         "<p><b>The link.</b> This is ESG integration (lecture 8): sustainability as an input to valuation, "
         "consistent with the fund's financial approach and Edmans' line that considering long-term factors «isn't "
         "ESG investing; it's investing».</p>"
         "<p><b>Remember:</b> integration means inside the analysis, not beside it.</p>",
)

statisk(
    "gst-n24", tema=T, type="paastand",
    hjelp=hjelp3(
        "This is about what three guest speakers saw as the open questions after the ESG hype cycle.",
        "Folketrygdfondet, Fondsfinans and DNB each traced ESG from risk management through hype, greenwashing and "
        "regulation down to «End of ESG?». Each ended with questions for the next phase.",
        "<p><b>Step 1: did any speaker suggest dropping ESG?</b></p>"
        "<p><b>Step 2: which questions recur across their slides?</b></p>",
    ),
    q="<p>Folketrygdfondet, Fondsfinans and DNB all showed a version of the ESG hype cycle with a phase called "
      "«End of ESG?». Which questions did they point to for the phase that follows?</p>",
    alternativer=[
        R("What is financially material and is there a credible transition plan?"),
        F("Should ESG be dropped from investment analysis now that it has underperformed?",
          "None of the three called for dropping ESG. DNB and Fondsfinans called the phase a possible healthy "
          "recalibration."),
        F("How can firms raise their ESG ratings fastest to win back investors?",
          "The speakers focused on materiality and transition plans, not on ratings, whose weaknesses Fondsfinans "
          "stressed."),
        F("How can managers launch more ESG funds before the regulation tightens?",
          "Launching funds belongs to the hype phase. The open questions are about substance."),
    ],
    kort="<p><b>Materiality and transition plans.</b> All three ended with versions of «What is financially "
         "material?» and «What is our transition plan?»; Folketrygdfondet added real-world outcomes.</p>",
    full="<p><b>The curves.</b> The hype cycle (DNB Carnegie) runs from a trigger and ESG as risk management, "
         "through outperformance claims and «sustainability is in our DNA», to greenwashing, underperformance and a "
         "disclosure avalanche and then down to «End of ESG?». That is the low point of the curve, not its end: "
         "DNB and Fondsfinans let it climb again towards a «healthy recalibration».</p>"
         "<p><b>The questions.</b> Folketrygdfondet: financial materiality? Credible transition plans? Real world "
         "outcomes? DNB: what is financially material? What is our transition plan? Fondsfinans: healthy "
         "recalibration: what is financially material for our business, what does it mean commercially, what is "
         "our transition plan?</p>"
         "<p><b>Why it matters.</b> The «end» is of the hype, not of the issues. Firms and investors refocus on what "
         "moves cash flows and on whether net zero pledges have a path behind them.</p>"
         "<p><b>The link.</b> This is Starks' value side and Edmans' «it's investing».</p>"
         "<p><b>Remember:</b> after the hype: materiality and transition plans.</p>",
)

# ===========================================================================
# Fondsfinans
# ===========================================================================

statisk(
    "gst-n25", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the three «green» labels Fondsfinans used for how the market responded to ESG scrutiny.",
        "Fondsfinans showed a shift from greenwashing to greenhushing to greenwishing, each with a news headline. "
        "Ask whether the investor overclaims, underclaims or overestimates its own effect.",
        "<p><b>Step 1: does the fund make false claims, say too little or believe too much?</b></p>"
        "<p><b>Step 2: match that to the label.</b></p>",
    ),
    q="<p>A fund manager excludes oil companies from his fund and reports this accurately to clients. He sincerely "
      "believes the exclusion is enough for the fund to have «done its part» for the climate, so he takes no other "
      "steps, though engaging with high-emitting firms in the portfolio would have a larger effect. Which of the "
      "labels Fondsfinans used fits best?</p>",
    alternativer=[
        R("Greenwishing: overestimating the effect of what you do"),
        F("Greenwashing: making unfounded green claims",
          "The exclusion is real and he does not invent it. The problem is believing it achieves more than it "
          "does."),
        F("Greenhushing: saying less about green efforts to avoid scrutiny",
          "He talks about his exclusion openly. Greenhushing is the opposite, toning claims down."),
        F("Greenium: accepting lower returns for green holdings",
          "The greenium is a price effect (lecture 9), not a label for how investors talk about their efforts."),
    ],
    kort="<p><b>Greenwishing.</b> The exclusion makes him feel he has done his part, while measures with more "
         "effect go undone. That is wishful thinking, not a false claim.</p>",
    full="<p><b>The slide.</b> «How has the market responded so far?» From «greenwashing» (a headline about an asset "
         "manager's chief resigning after a police raid over greenwashing claims), to «greenhushing» (large managers "
         "downgrading billions of euros of Article 9 funds), to «greenwishing». The greenwishing headline says green "
         "wishful thinking must be replaced by real action: when we exclude companies, it can feel as if we have "
         "«done ours», while measures with greater effect are overlooked.</p>"
         "<p><b>Here.</b> His exclusion is real, so it is not greenwashing. He talks about it openly, so it is not "
         "greenhushing. He overrates its effect: greenwishing.</p>"
         "<p><b>The link.</b> Hart and Zingales and Starks both question how much divestment changes firms. "
         "Engagement keeps a voice.</p>"
         "<p><b>Remember:</b> washing overclaims, hushing underclaims, wishing overrates your own effect.</p>",
)

statisk(
    "gst-n26", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how Fondsfinans said an investor should choose its way of integrating ESG.",
        "Fondsfinans: there is no one-size-fits-all approach. The strategy depends on the investor's priorities, its "
        "organisation and its mandate.",
        "<p><b>Step 1: is there one best ESG strategy for everyone?</b></p>"
        "<p><b>Step 2: what must the manager settle before choosing one?</b></p>",
    ),
    q="<p>A newly started Nordic asset manager asks Melanie Brooks of Fondsfinans which ESG strategy is the best one "
      "to adopt. Based on her guest lecture, what is the best answer?</p>",
    alternativer=[
        R("Start by deciding what you are trying to achieve and what resources you have to achieve it"),
        F("Adopt best-in-class screening, since it is the most widely used approach",
          "Fondsfinans said there is no one-size-fits-all approach. Popularity does not make a strategy right for "
          "a given goal."),
        F("Exclude the worst sectors first, since exclusion is required for all funds",
          "Fondsfinans excludes in all its own funds, but did not present exclusion as the starting point for every "
          "investor."),
        F("Copy the approach of the largest manager in the market, since it has the most data",
          "The choice depends on the manager's own priorities, organisation and mandate, not on its size."),
    ],
    kort="<p><b>Start with the goal and resources.</b> Fondsfinans: no one-size-fits-all; first ask what you are "
         "trying to achieve and what resources you have.</p>",
    full="<p><b>The slide.</b> «How to integrate ESG in practice? No one-size-fits-all approach (sorry!)» The "
         "starting question is: what are you trying to achieve? Regulatory or mandate compliance, increased returns, "
         "risk reduction, thematic exposure, positive impact or a combination. And what resources do you have? The "
         "strategy depends on priorities, organisation and mandate.</p>"
         "<p><b>Why.</b> The approaches on the market, from exclusion and ESG integration to best-in-class and "
         "impact or thematic investing, serve different goals with different outcomes.</p>"
         "<p><b>The link.</b> This is Starks' lesson applied: value and values motives lead to different strategies "
         "and different expected returns.</p>"
         "<p><b>The usual mix-up.</b> Looking for the single best ESG strategy.</p>"
         "<p><b>Remember:</b> goal first, then strategy.</p>",
)

statisk(
    "gst-n27", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the options Fondsfinans listed for managing an ESG risk once it has been assessed.",
        "Fondsfinans' guide: decide what you screen for, identify the risk, assess severity, materiality, market "
        "pricing and desired outcome, then manage it. Managing can mean several different actions.",
        "<p><b>Step 1: how serious is the risk and does management already handle it?</b></p>"
        "<p><b>Step 2: is it already in the price?</b></p>",
    ),
    q="<p>A portfolio manager finds that a holding's exposure to water shortages is financially material. "
      "Management already has a credible plan to cut water use and the risk is reflected in consensus estimates "
      "and the stock's valuation. Following the guide Fondsfinans presented, what is a legitimate outcome?</p>",
    alternativer=[
        R("Take no action, since management addresses the risk and it is priced in"),
        F("Divest, since the water risk is financially material",
          "Materiality is one step of the assessment. Reducing exposure or divesting is one option; the guide also "
          "allows doing nothing when management handles the risk and it is priced in."),
        F("Underweight the stock, since the market has yet to price the water risk",
          "The case says the risk is already in consensus estimates and the valuation. A priced risk offers no "
          "edge."),
        F("Reclassify the fund under a different SFDR article",
          "SFDR classification depends on the fund's objective, not on one holding's risk."),
    ],
    kort="<p><b>No action.</b> Fondsfinans' guide lists «nothing» as a valid result when a risk is not serious "
         "enough, already addressed by management or priced in.</p>",
    full="<p><b>The guide.</b> For an ESG risk: decide what you screen for and why, identify the risk, assess it "
         "(severity, financial materiality, market reaction and pricing, desired outcome: reduce financial risk, "
         "reduce reputational risk or make a difference), manage it and disclose results. Managing can mean "
         "nothing (not serious enough, already addressed by management or priced in), reducing exposure or "
         "divesting, or dialogue with the company.</p>"
         "<p><b>Here.</b> The risk is material, but management handles it and the price reflects it. Doing nothing "
         "is a legitimate result.</p>"
         "<p><b>The link.</b> The four questions in Fondsfinans' cases: is it material, which channel, is it "
         "priced, what do we do? A known, priced risk offers no edge.</p>"
         "<p><b>Remember:</b> material does not automatically mean act.</p>",
)

statisk(
    "gst-n28", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about the considerations Fondsfinans listed before choosing active ownership as the approach to an "
        "ESG issue.",
        "Fondsfinans asked: information or change? A market that allows engagement? Access to management, alone or in "
        "a group? Honest about the ability to effect change? Knowledge? A receptive company? Markers of success and "
        "resources to follow up?",
        "<p><b>Step 1: go through the considerations one by one for this fund.</b></p>"
        "<p><b>Step 2: what do they say about how meaningful its engagement can be?</b></p>",
    ),
    q="<p>A small Nordic fund holds a tiny stake in a large foreign conglomerate, in a market with little tradition "
      "of shareholder engagement. It has no access to management and sends one standard letter a year so that it "
      "can report «engagement». Which conclusion fits the considerations Fondsfinans presented?</p>",
    alternativer=[
        R("It is close to box-checking; be honest about it and consider joining a group"),
        F("It is meaningful engagement, since the letter is documented and sent each year",
          "Fondsfinans asked whether you are honest about your ability to effect change. A letter without access "
          "or follow-up does not pass that test."),
        F("It counts as collaborative engagement, since other owners also write to the board",
          "Collaborative engagement means acting as part of a group, which gives access and weight. Separate "
          "letters are not that."),
        F("The fund should divest, since the market has little tradition of engagement",
          "The market setting is one consideration among seven. They help judge whether engagement is meaningful, "
          "not set an automatic exit."),
    ],
    kort="<p><b>Box-checking, so be honest and consider a group.</b> No access, a market that does not favour "
         "engagement and no follow-up make the letter aspirational at best.</p>",
    full="<p><b>The considerations.</b> Fondsfinans listed seven: are you engaging for information or to promote "
         "change? Does the market allow meaningful shareholder engagement? Do you have access to management, alone "
         "or as part of a group? Are you honest about your ability to effect change, or is it aspirational or "
         "box-checking? Do you have the knowledge? Is the company receptive? What are the markers of success and "
         "can you follow up over time?</p>"
         "<p><b>Here.</b> Most answers are no. A yearly standard letter that exists to fill a report is "
         "box-checking.</p>"
         "<p><b>The way forward.</b> Join a collaborative engagement to get access and weight, or choose another tool "
         "for the goal.</p>"
         "<p><b>The link.</b> Dimson, Karakaş and Li (lectures 8 and 13): coordinated engagements raise the success "
         "rate.</p>"
         "<p><b>Remember:</b> engagement must be able to change something.</p>",
)

statisk(
    "gst-n29", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about one of Fondsfinans' portfolio construction takeaways, drawn from its case on the backlash "
        "against data centres.",
        "Fondsfinans' takeaways: translate ESG into cash flows, quantify where you can, watch hidden correlation, "
        "know your hard constraints and engage before you exit.",
        "<p><b>Step 1: what do the holdings have in common beneath their sector labels?</b></p>"
        "<p><b>Step 2: what happens to all of them if that common driver turns?</b></p>",
    ),
    q="<p>A renewable energy fund holds a grid contractor, a utility, a solar panel maker, a solar tracker maker and a "
      "wind turbine maker. Their order growth all depends on new data centres. Local opposition then blocks or "
      "delays a record number of data-centre projects. What risk does this reveal?</p>",
    alternativer=[
        R("Hidden correlation: holdings that look diversified share one underlying driver"),
        F("Physical climate risk: extreme weather is damaging the companies' plants",
          "The case is about local opposition to data centres, not weather damage."),
        F("A hard SFDR constraint: the holdings have become ineligible under Article 9",
          "Nothing suggests the holdings stopped contributing to the fund's objective or caused significant harm."),
        F("Greenwashing: the companies have overstated their climate contribution",
          "Their products are real. The risk is that demand for them hangs on the same boom."),
    ],
    kort="<p><b>Hidden correlation.</b> Five holdings in different sectors depend on the same data-centre boom, so "
         "the portfolio is less diversified than it looks.</p>",
    full="<p><b>The case.</b> Fondsfinans' «AI backlash: when demand becomes risk»: in 2026, local opposition "
         "blocked or delayed record numbers of US data-centre projects over power bills, water, noise and land "
         "use. Suppliers such as grid contractors, utilities and solar and wind makers had been re-rated on AI "
         "demand. Delays push revenue to the right and multiples can de-rate fast if the narrative cracks.</p>"
         "<p><b>The question on the slide.</b> «If five holdings all depend on the same data-centre boom, how "
         "diversified is the portfolio really?»</p>"
         "<p><b>The takeaway.</b> «Watch hidden correlation: AI demand and copper prices can sit underneath many "
         "holdings that look diversified by sector.» The fix: check how much backlog depends on data centres "
         "against broad electrification and avoid stacking the same bet.</p>"
         "<p><b>The link.</b> Lecture 1: diversification only works when risks are not driven by the same "
         "factor.</p>"
         "<p><b>Remember:</b> different sectors can share one bet.</p>",
)

# ===========================================================================
# Heidelberg Materials
# ===========================================================================

statisk(
    "gst-n30", tema=T, type="tolkning",
    hjelp=hjelp3(
        "This is about how carbon capture at Brevik connects to Heidelberg Materials' products and business "
        "case.",
        "Heidelberg said CCS brings new and unique products to market. A low-carbon product earns its extra cost "
        "only if someone pays for it: customers, public buyers or regulation.",
        "<p><b>Step 1: what is the product made possible by capture at Brevik?</b></p>"
        "<p><b>Step 2: what must happen on the demand side for it to pay off?</b></p>",
    ),
    q="<p>Heidelberg Materials presented evoZero, which it called the world's first near-zero cement at scale, made "
      "possible by carbon capture at Brevik. What does evoZero mean for the business case of carbon capture?</p>",
    alternativer=[
        R("A new low-carbon product, which pays only if buyers or rules reward it"),
        F("It shows that cement can be decarbonised by switching the kilns to renewable energy",
          "Most of cement's CO<sub>2</sub> comes from calcination of the raw material, whatever the energy source. "
          "evoZero relies on capture, not on a fuel switch."),
        F("It means the plant no longer releases any CO<sub>2</sub> during production",
          "The process still releases CO<sub>2</sub>. Capture removes part of it before it reaches the air."),
        F("It ends the plant's exposure to policy, since its emissions are now near zero",
          "Demand for a premium low-carbon product depends on policy, as the Road Authorities' decision on ETS "
          "products showed."),
    ],
    kort="<p><b>A new product that needs paying customers.</b> Capture lets Heidelberg sell near-zero cement, but "
         "the extra cost pays off only if public buyers, customers or rules reward lower emissions.</p>",
    full="<p><b>The slide.</b> «CCS brings new and unique products to market. evoZero: world's first near zero "
         "cement at scale», «carbon captured near-zero cement».</p>"
         "<p><b>Why demand matters.</b> Brevik captures about 400,000 tonnes a year, half the plant's CO<sub>2</sub>. "
         "That costs money. Heidelberg's asks were about demand: count indirect emissions in procurement, compare "
         "solutions by euros per kilo of CO<sub>2</sub>, technology neutrality and a clear market signal. The EU's "
         "proposed Industrial Accelerator Act would create lead markets through low-carbon requirements in public "
         "procurement.</p>"
         "<p><b>The risk.</b> In October 2026 the Norwegian Road Authorities said contracting authorities should no "
         "longer pay a premium for extra emission reductions from products made in EU ETS sectors such as cement. "
         "Heidelberg showed the political backlash.</p>"
         "<p><b>The link.</b> Fondsfinans asked the same about Prysmian and Vestas: who pays the green premium?</p>"
         "<p><b>Remember:</b> a green product needs a buyer who pays for green.</p>",
)
