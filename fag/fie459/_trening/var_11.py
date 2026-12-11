# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 11: hull fra dekningskontrollen 11. desember 2026.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9.

   Seks nye begreper (i _deler_var11.json) og et tillegg til et eksisterende:
     gjest         sustainability maturity path            PwC s. 26
     gjest         sustainability assurance                PwC s. 38-39
     gjest         EU ETS free allowances and CBAM         Heidelberg Materials s. 21 (og s. 28)
     gjest         qualitative and quantitative company analysis   Folketrygdfondet s. 12-14
     obligasjoner  sustainability derivatives and commodities      forelesning 10, lysbilde 22-23
     forsikring    Solvency II sustainability amendments           forelesning 12, lysbilde 25
     koalisjoner   motives for joining a coalition (tillegg: «reputation», forelesning 13, lysbilde 4)

   Id-ene starter på 81 for hvert prefiks. Stammene viser ikke til gjesten eller kurset.
   Spørsmålene holder seg til det lysbildene viser og det som ble sagt i timen.
"""
from trening_lib import *  # noqa: F401,F403

G = "gjest"
B = "obligasjoner"
I = "forsikring"
C = "koalisjoner"

# ===========================================================================
# gjest: sustainability maturity path (PwC s. 26)
# ===========================================================================

janei(
    "gst-vj81", tema=G,
    q="<p>On the sustainability maturity path, does a firm move from value protection towards value creation?</p>",
    ja=True,
    felle="<p>The path starts with protecting value (reducing risk) and climbs towards creating value. It does not run the "
          "other way.</p>",
    kort="<p><b>Yes.</b> The early stages protect value by reducing risk. The later stages create value.</p>",
    full="<p>The sustainability maturity path has four stages: Compliance (must do), Obligation (expected to do), "
         "Efficiency (smart to do) and Leadership (long-term viability). The curve beside them is labelled value "
         "protection at the bottom, then value creation, then increasing value. Sustainability is a journey and "
         "leadership can build increased value creation.</p>"
         "<p><b>Remember:</b> first protect value, then create it.</p>",
    hjelp=hjelp3(
        "The direction of the sustainability maturity path.",
        "The path has four stages. The lowest ones are about reducing risk. The highest ones are about savings, growth and "
        "new business.",
        "<p>Ask whether reducing risk protects value or creates it and which stages come first.</p>",
    ),
)

janei(
    "gst-vj82", tema=G,
    q="<p>On the sustainability maturity path, is the Efficiency stage about securing the licence to operate?</p>",
    ja=False,
    felle="<p>Licence to operate belongs to the Obligation stage. Efficiency is about cost savings.</p>",
    kort="<p><b>No.</b> Licence to operate is the Obligation stage. Efficiency means operational and value chain cost "
         "savings.</p>",
    full="<p>Each stage on the maturity path has its own gain. Compliance: reduce operational risk and compliance risk. "
         "Obligation: licence to operate and reduced reputational risk. Efficiency: operational cost savings and value "
         "chain cost savings. Leadership: innovation and growth, new business opportunities, new business models and brand "
         "enhancement. The question swaps two neighbouring stages.</p>"
         "<p><b>Remember:</b> Obligation = licence to operate. Efficiency = cost savings.</p>",
    hjelp=hjelp3(
        "What a firm gains at each stage of the sustainability maturity path.",
        "The four stages each have a typical gain: lower risk, acceptance from stakeholders, lower costs or new growth.",
        "<p>Ask which gain the word efficiency points to and which stage is about what others expect of the firm.</p>",
    ),
)

statisk(
    "gst-vk81", tema=G, type="begrep",
    hjelp=hjelp3(
        "The labels of the four stages on the sustainability maturity path.",
        "The stages run from what the law requires, through what stakeholders expect and what saves money, to what secures "
        "the firm's long-term future.",
        "<p>Ask who expects something of the firm when no law demands it. Then ask what the firm keeps by meeting that "
        "expectation.</p>",
    ),
    q="<p>On the sustainability maturity path, the stage labelled “Expected to do” is:</p>",
    alternativer=[
        R("Obligation"),
        F("Compliance", "Compliance is the “must do” stage: meeting the rules to reduce compliance risk."),
        F("Efficiency", "Efficiency is the “smart to do” stage: cost savings in operations and the value chain."),
        F("Leadership", "Leadership is the top stage, tied to long-term viability, innovation and growth."),
    ],
    kort="<p><b>Obligation.</b> It covers what stakeholders expect: licence to operate and lower reputational risk.</p>",
    full="<p>The maturity path names its stages Compliance: Must do, Obligation: Expected to do, Efficiency: Smart to do and "
         "Leadership: Long-term viability. Obligation is easy to confuse with Compliance. Compliance is what rules force "
         "the firm to do. Obligation is what society and stakeholders expect beyond the rules, which secures the licence "
         "to operate.</p><p><b>Remember:</b> must do, expected to do, smart to do, long-term viability.</p>",
)

statisk(
    "gst-vk82", tema=G, type="begrep",
    hjelp=hjelp3(
        "What the lowest stage of the sustainability maturity path is for.",
        "The lowest stage is called Compliance, the “must do” stage. Its gain is defensive: it protects value rather than "
        "creating it.",
        "<p>Sort the options into defensive gains and gains that come from savings or growth.</p>",
    ),
    q="<p>The first stage of the sustainability maturity path mainly serves to:</p>",
    alternativer=[
        R("Reduce operational and compliance risk"),
        F("Cut costs in the value chain", "Value chain cost savings belong to the Efficiency stage, two steps further up."),
        F("Enhance the brand", "Brand enhancement belongs to the Leadership stage at the top."),
        F("Open new business opportunities", "New business opportunities belong to the Leadership stage at the top."),
    ],
    kort="<p><b>Reduce operational and compliance risk.</b> The first stage is Compliance, the “must do” stage.</p>",
    full="<p>The path starts with Compliance: Must do, where the gain is lower operational risk and lower compliance risk. "
         "This is value protection. Cost savings come at the Efficiency stage. Brand enhancement and new business "
         "opportunities come at the Leadership stage, where value is created.</p>"
         "<p><b>Remember:</b> the path starts with risk reduction, not with growth.</p>",
)

statisk(
    "gst-vk83", tema=G, type="begrep",
    hjelp=hjelp3(
        "Which gains belong to the top stage of the sustainability maturity path.",
        "The top stage is about long-term viability. Its gains come from doing new things, not from doing the same things "
        "with less risk or at lower cost.",
        "<p>Ask which option needs the firm to change what it sells or how it earns money.</p>",
    ),
    q="<p>Which of these belongs to the Leadership stage of the sustainability maturity path?</p>",
    alternativer=[
        R("New business models"),
        F("Operational cost savings", "Operational cost savings belong to the Efficiency stage."),
        F("Reduced compliance risk", "Reduced compliance risk belongs to the Compliance stage at the bottom."),
        F("Licence to operate", "Licence to operate belongs to the Obligation stage."),
    ],
    kort="<p><b>New business models.</b> Leadership also covers innovation and growth, new business opportunities and "
         "brand enhancement.</p>",
    full="<p>Leadership: Long-term viability is the top of the maturity path. It lists innovation and growth, new business "
         "opportunities, new business models and brand enhancement. This is where sustainability creates the most value. "
         "The other three options sit lower on the path: compliance risk (Compliance), licence to operate (Obligation) and "
         "cost savings (Efficiency).</p><p><b>Remember:</b> Leadership = innovation, growth and new business.</p>",
)

statisk(
    "gst-vd81", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Placing a firm's action on the sustainability maturity path.",
        "The four stages differ in why the firm acts: because rules demand it, because stakeholders expect it, because it "
        "pays off in lower costs, or because it builds new growth.",
        "<p>Find the reason the firm acts in the scenario, then match it to the stage with that reason.</p>",
    ),
    q="<p>A retailer redesigns its packaging and truck routes. No rule or stakeholder demands it. The firm does it because "
      "it lowers spending across its value chain. On the sustainability maturity path, this is:</p>",
    alternativer=[
        R("Efficiency"),
        F("Compliance", "Compliance is what the rules require. The scenario says no rule demands the change."),
        F("Obligation", "Obligation is what stakeholders expect. The scenario says no stakeholder demands the change."),
        F("Leadership", "Leadership is about innovation, new business models and growth, not about saving on existing operations."),
    ],
    kort="<p><b>Efficiency.</b> This is the “smart to do” stage: operational and value chain cost savings.</p>",
    full="<p>The firm acts because it saves money, which is the Efficiency: Smart to do stage (operational cost savings and "
         "value chain cost savings). It is past Compliance (must do) and Obligation (expected to do), since nobody demands "
         "the change. It has not reached Leadership, which would mean new business opportunities, new business models or "
         "brand enhancement.</p><p><b>Remember:</b> saving costs through sustainability = smart to do.</p>",
)

# ===========================================================================
# gjest: sustainability assurance (PwC s. 38-39)
# ===========================================================================

janei(
    "gst-vj83", tema=G,
    q="<p>Do most assured CSRD sustainability reports so far carry limited rather than reasonable assurance?</p>",
    ja=True,
    felle="<p>Reasonable assurance is almost absent in the first CSRD reports. Limited assurance dominates by far.</p>",
    kort="<p><b>Yes.</b> About nine in ten of the reports analysed had limited assurance. Reasonable assurance was close to "
         "zero.</p>",
    full="<p>PwC's CSRD benchmark of 2025 reports shows the level of assurance work performed: limited assurance in about "
         "nine of ten reports, a few with none, a few mixed and almost none with reasonable assurance. Limited assurance is "
         "the lower of the two levels. The cost estimates for CSRD assurance in the Norwegian preparatory works are also "
         "based on limited assurance.</p><p><b>Remember:</b> sustainability reports today get limited assurance.</p>",
    hjelp=hjelp3(
        "The level of assurance given on the first CSRD sustainability reports.",
        "An external provider can give assurance at two levels: limited or reasonable. A report can also mix the two or "
        "have no assurance.",
        "<p>Ask which of the two levels a new and immature kind of reporting is likely to start with.</p>",
    ),
)

janei(
    "gst-vj84", tema=G,
    q="<p>Do most companies publish their CSRD sustainability statements without mentioning any reporting limitations?</p>",
    ja=False,
    felle="<p>It is the other way round: a clear majority of companies mention report limitations in their statements.</p>",
    kort="<p><b>No.</b> About seven in ten companies mention report limitations, such as a missing KPI or a partial "
         "parameter.</p>",
    full="<p>In PwC's CSRD benchmark, about 70 percent of companies mention report limitations. The types are missing KPI "
         "(the required data point is not disclosed at all), partial parameter (the data point is reported but incomplete, "
         "for example limited scope or missing disaggregations) and other limitations such as inconsistencies or "
         "non-comparable metrics. Almost all assured reports still got an unqualified conclusion.</p>"
         "<p><b>Remember:</b> stating limitations is the rule, not the exception.</p>",
    hjelp=hjelp3(
        "How common it is for companies to state limitations in their sustainability statements.",
        "A reporting limitation is a place where the company says its data are missing, incomplete or not comparable.",
        "<p>Think about how mature sustainability data and processes are, then judge how many firms can report everything "
        "in full.</p>",
    ),
)

statisk(
    "gst-vk84", tema=G, type="begrep",
    hjelp=hjelp3(
        "What a “mixed” level of assurance on a sustainability report means.",
        "Assurance comes at two levels, limited and reasonable. Benchmarks of sustainability reports sort each report by "
        "the level of assurance work performed.",
        "<p>Ask what could be mixed when there are two levels of assurance.</p>",
    ),
    q="<p>In benchmarks of CSRD reports, a “mixed” level of assurance means:</p>",
    alternativer=[
        R("Limited assurance, with reasonable assurance for some points"),
        F("Two assurance providers sharing the work", "Mixed is about the level of assurance, not about how many providers are involved."),
        F("An unqualified conclusion with an emphasis of matter", "Those describe the conclusion and its remarks, not the level of assurance work."),
        F("Assurance on only part of the group", "That would be a limited scope. Mixed is about combining the two levels of assurance."),
    ],
    kort="<p><b>Limited assurance, with reasonable assurance for some points.</b> The report combines the two levels.</p>",
    full="<p>PwC's CSRD benchmark sorts reports by the level of assurance work performed: limited, none, mixed or reasonable. "
         "Mixed refers to limited assurance with reasonable assurance for some points. Limited assurance dominates and "
         "pure reasonable assurance is almost absent. Do not confuse the level of assurance with the conclusion "
         "(unqualified or not) or with an emphasis of matter.</p>"
         "<p><b>Remember:</b> mixed = limited overall, reasonable on selected points.</p>",
)

statisk(
    "gst-vk85", tema=G, type="begrep",
    hjelp=hjelp3(
        "The conclusion external providers gave on the first CSRD reports.",
        "After its work, the assurance provider states a conclusion. It can be clean or it can carry reservations.",
        "<p>Ask whether providers mostly found the reports acceptable as they stood or mostly had reservations.</p>",
    ),
    q="<p>Nearly all CSRD reports assured by external providers received a conclusion that was:</p>",
    alternativer=[
        R("Unqualified"),
        F("Qualified", "A qualified conclusion carries a reservation. Almost none of the assured reports got one."),
        F("Adverse", "An adverse conclusion says the report is misstated. That is not what the benchmark shows."),
        F("Withheld", "Reports that were assured did get a conclusion. Only a few reports were not assured at all."),
    ],
    kort="<p><b>Unqualified.</b> Almost every externally assured report had an unqualified assurance conclusion.</p>",
    full="<p>In PwC's CSRD benchmark, 99 percent of the companies whose report was assured by an external provider had an "
         "unqualified assurance conclusion. Most reports also had no emphasis of matter. This sits beside two other "
         "findings: the assurance was nearly always limited and most companies still mention reporting limitations "
         "themselves.</p><p><b>Remember:</b> limited assurance, unqualified conclusion.</p>",
)

statisk(
    "gst-vk86", tema=G, type="begrep",
    hjelp=hjelp3(
        "The types of reporting limitations companies state in their sustainability statements.",
        "A reporting limitation is stated by the company itself. It says that a required data point is absent, incomplete "
        "or otherwise weak.",
        "<p>Separate what the company says about its own data from what the assurance provider says about the report.</p>",
    ),
    q="<p>Which of these is a type of reporting limitation stated by companies in sustainability statements?</p>",
    alternativer=[
        R("Missing KPI"),
        F("Emphasis of matter", "An emphasis of matter is a remark by the assurance provider, not a limitation stated by the company."),
        F("Unqualified conclusion", "This is the provider's clean conclusion, not a limitation in the company's data."),
        F("Mixed assurance", "This is a level of assurance work, not a limitation in the company's data."),
    ],
    kort="<p><b>Missing KPI.</b> The required data point is not disclosed at all.</p>",
    full="<p>PwC's benchmark lists the main reasons companies give for report limitations: missing KPI, partial parameter "
         "and other. They come from the companies' own sustainability statements. Emphasis of matter, unqualified "
         "conclusion and mixed assurance all belong to the assurance provider's side: what the provider highlights, "
         "concludes and how much work it did.</p>"
         "<p><b>Remember:</b> limitations are the company's own words; conclusions are the provider's.</p>",
)

statisk(
    "gst-vd82", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Telling two types of reporting limitation apart.",
        "Companies name different limitations in their sustainability statements. One is about a data point that is "
        "absent. Another is about a data point that is present but not complete.",
        "<p>Ask for each term whether the number exists in the report at all.</p>",
    ),
    q="<p>Which statement correctly distinguishes a missing KPI from a partial parameter in a sustainability statement?</p>",
    alternativer=[
        R("A missing KPI is not disclosed; a partial parameter is incomplete"),
        F("A missing KPI is immaterial; a partial parameter is material", "Neither term is about materiality. Both describe required data points the company could not fully report."),
        F("The auditor finds a missing KPI; the company finds a partial parameter", "Both are limitations the companies state themselves in their sustainability statements."),
        F("A missing KPI is restated later; a partial parameter is not", "Restatements of prior period figures are a separate matter from reporting limitations."),
    ],
    kort="<p><b>Not disclosed versus disclosed but incomplete.</b> A partial parameter has limited scope, missing "
         "disaggregations or too little methodological detail.</p>",
    full="<p>PwC's benchmark defines the types of reporting limitations. Missing KPI: the required data point is not "
         "disclosed at all. Partial parameter: the data point is reported but incomplete, for example limited scope, missing "
         "disaggregations or lack of methodological detail. Other: inconsistencies, ambiguous information or "
         "non-comparable metrics. About seven in ten companies mention at least one limitation.</p>"
         "<p><b>Remember:</b> missing = absent, partial = there but incomplete.</p>",
)

# ===========================================================================
# gjest: EU ETS free allowances and CBAM (Heidelberg Materials s. 21, s. 28)
# ===========================================================================

janei(
    "gst-vj85", tema=G,
    q="<p>Do the CBAM phase-in and the change in free EU ETS allowances run over the same years?</p>",
    ja=True,
    felle="<p>The two are designed as one package: as one is scaled down, the other is scaled up, year by year until 2034.</p>",
    kort="<p><b>Yes.</b> Both run from 2026 to 2034. The two shares always add up to 100 percent.</p>",
    full="<p>The EU is phasing out free allowances in the Emissions Trading System while it phases in CBAM, the carbon "
         "border adjustment mechanism. The free share goes from 100 percent in 2025 to zero in 2034. CBAM goes from zero to "
         "100 percent over the same years. The change is slow at first and speeds up from 2029. The two lines cross around "
         "2030.</p><p><b>Remember:</b> free allowances out, CBAM in, both done by 2034.</p>",
    hjelp=hjelp3(
        "The timing of two linked changes in EU carbon pricing.",
        "Sectors such as cement have received emission allowances for free. CBAM is a separate mechanism that is "
        "introduced step by step.",
        "<p>Ask whether the two changes are meant to replace each other or are unrelated.</p>",
    ),
)

janei(
    "gst-vj86", tema=G,
    q="<p>Does the share of free allowances in the EU ETS rise as CBAM is phased in?</p>",
    ja=False,
    felle="<p>The direction is wrong. The free share falls each year while CBAM grows.</p>",
    kort="<p><b>No.</b> Free allowances fall as CBAM is phased in. They mirror each other.</p>",
    full="<p>Free allowances in the EU Emissions Trading System are phased out as CBAM is phased in. In each year the two "
         "shares add up to 100 percent: for example about half each around 2030. By 2034 no allowances are handed out for "
         "free in the sectors concerned. For cement this means paying for a growing share of emissions.</p>"
         "<p><b>Remember:</b> one goes up as the other goes down.</p>",
    hjelp=hjelp3(
        "The direction of free allowances in the EU ETS while CBAM is introduced.",
        "Free allowances and CBAM are two parts of the same reform. One replaces the other step by step towards 2034.",
        "<p>Ask what would happen to the carbon price signal if both grew at the same time.</p>",
    ),
)

statisk(
    "gst-vk87", tema=G, type="fakta",
    hjelp=hjelp3(
        "What happens to free emission allowances in the EU ETS over the coming years.",
        "Heavy industry has received part of its emission allowances for free. The EU has set a yearly schedule for this "
        "share from 2026.",
        "<p>Ask where the schedule ends, not where it stands halfway.</p>",
    ),
    q="<p>Towards 2034, free allowances in the EU ETS are:</p>",
    alternativer=[
        R("Phased out completely"),
        F("Cut by half", "The free share is about half around 2030, but the schedule continues after that."),
        F("Kept at today's level", "The free share falls every year from 2026."),
        F("Extended to more sectors", "The schedule removes free allowances. It does not spread them to new sectors."),
    ],
    kort="<p><b>Phased out completely.</b> The free share goes from 100 percent in 2025 to zero in 2034.</p>",
    full="<p>The schedule for free allowances runs 100 percent (2025), 97.5, 95, 90, 77.5, 48.5, 39, 26.5, 14 and zero "
         "(2034). CBAM is phased in at the same pace, from zero to 100 percent. The cut is small in the first years and "
         "steep from 2029. “Cut by half” describes 2030 only.</p>"
         "<p><b>Remember:</b> no free allowances from 2034.</p>",
)

statisk(
    "gst-vk88", tema=G, type="begrep",
    hjelp=hjelp3(
        "What fewer free allowances mean for a firm inside the EU ETS.",
        "In a cap-and-trade system a firm must hold an allowance for each tonne it emits. Allowances are either handed out "
        "for free or bought.",
        "<p>Ask where the firm gets the allowances it no longer receives for free.</p>",
    ),
    q="<p>If a cement producer in the EU receives fewer free EU ETS allowances, it must:</p>",
    alternativer=[
        R("Pay for more of its emissions"),
        F("Leave the trading system", "The producer stays in the system. Cement is one of the sectors the EU ETS covers."),
        F("Stop reporting its emissions", "Reporting duties do not depend on whether allowances are free or bought."),
        F("Charge CBAM to its EU customers", "CBAM is not a fee an EU producer charges its own customers."),
    ],
    kort="<p><b>Pay for more of its emissions.</b> Allowances it does not get for free must be bought.</p>",
    full="<p>Cement, steel and aluminium are sectors covered by the EU Emissions Trading System. A producer needs an "
         "allowance for each tonne of CO2. With fewer free allowances it must buy more, so more of its emissions carry a "
         "real cost. This matters a lot for cement, where most of the CO2 comes from the limestone itself and cannot be "
         "removed by cleaner fuel. It strengthens the case for carbon capture.</p>"
         "<p><b>Remember:</b> fewer free allowances = a higher carbon cost for the producer.</p>",
)

statisk(
    "gst-vk89", tema=G, type="begrep",
    hjelp=hjelp3(
        "Which sectors the EU Emissions Trading System covers.",
        "The EU ETS covers emission-intensive production. Free allowances and CBAM concern the heavy materials among "
        "them.",
        "<p>Ask which option is a heavy, emission-intensive material.</p>",
    ),
    q="<p>Which of these sectors is covered by the EU Emissions Trading System?</p>",
    alternativer=[
        R("Cement"),
        F("Retail banking", "Banks are affected through their borrowers, but banking is not an emitting sector in the EU ETS."),
        F("Insurance", "Insurers carry climate risk, but insurance is not an emitting sector in the EU ETS."),
        F("Asset management", "Asset managers face SFDR disclosure rules, not emission allowances."),
    ],
    kort="<p><b>Cement.</b> Cement, steel and aluminium are named as sectors covered by the EU ETS.</p>",
    full="<p>Heidelberg Materials named cement, steel and aluminium as sectors covered by the EU Emissions Trading System. "
         "That is why the phase-out of free allowances towards 2034 matters for a cement producer. The three financial "
         "sectors in the options meet climate policy through other rules, such as SFDR and through their clients.</p>"
         "<p><b>Remember:</b> cement, steel and aluminium are inside the EU ETS.</p>",
)

statisk(
    "gst-vd83", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Why carbon costs can rise for an EU producer even when the allowance price is unchanged.",
        "A producer's carbon cost depends on the allowance price and on how many allowances it has to buy. The second "
        "part depends on how many it receives for free.",
        "<p>Hold the price fixed, as the scenario does. Then ask what else can change the bill.</p>",
    ),
    q="<p>A cement plant in the EU has so far received most of its emission allowances for free. Its finance team expects "
      "carbon costs to rise sharply by 2034 even if the allowance price stays flat. Why?</p>",
    alternativer=[
        R("Free allowances are being phased out"),
        F("The cap in the EU ETS is being removed", "The cap is not removed. Without a cap there would be no scarcity and no carbon cost."),
        F("CBAM exempts cement from carbon pricing", "CBAM does not exempt cement. It is phased in as free allowances disappear."),
        F("Calcination emissions fall outside the EU ETS", "The scenario gives no such exemption. It would lower the plant's cost, not raise it."),
    ],
    kort="<p><b>Free allowances are being phased out.</b> The plant must buy a growing share of its allowances, reaching "
         "all of them in 2034.</p>",
    full="<p>The carbon bill is the allowance price times the allowances the plant has to buy. With a flat price, the bill "
         "rises because the free share shrinks: from 100 percent in 2025 to zero in 2034, with the steepest cuts from 2029. "
         "CBAM is phased in over the same years. For a cement producer this turns emissions into a real cost and makes "
         "low-carbon cement and carbon capture more valuable.</p>"
         "<p><b>Remember:</b> same price, fewer free allowances, higher cost.</p>",
)

# ===========================================================================
# gjest: qualitative and quantitative company analysis (Folketrygdfondet s. 12-14)
# ===========================================================================

janei(
    "gst-vj87", tema=G,
    q="<p>In the qualitative evaluation of a company, is a sustainable business model assessed under strategy?</p>",
    ja=True,
    felle="<p>It is on the strategy list, next to a clear strategy for long-term value creation and a coherent risk "
          "assessment.</p>",
    kort="<p><b>Yes.</b> Strategy includes a sustainable business model, along with long-term value creation and risk "
         "assessment.</p>",
    full="<p>Folketrygdfondet splits company analysis into a qualitative and a quantitative side. The qualitative side has "
         "three headings: strategy, corporate governance and competitive position. Under strategy: a clear, well-founded "
         "strategy for long-term value creation, a goal for return on capital and growth, efficient capital structure, "
         "coherent risk assessment, sustainable business model and predictable dividend policy.</p>"
         "<p><b>Remember:</b> sustainability sits inside the strategy assessment, not beside it.</p>",
    hjelp=hjelp3(
        "Where sustainability enters an investor's qualitative evaluation of a company.",
        "The qualitative evaluation has three headings: strategy, corporate governance and competitive position. Each has "
        "its own list of points.",
        "<p>Ask which heading deals with how the firm plans to create value in the long run.</p>",
    ),
)

janei(
    "gst-vj88", tema=G,
    q="<p>Is cost of capital a qualitative factor in an investor's company analysis?</p>",
    ja=False,
    felle="<p>Cost of capital is a number. It sits on the quantitative side with cash flow, growth and multiples.</p>",
    kort="<p><b>No.</b> Cost of capital is quantitative. The qualitative factors are strategy, governance and competitive "
         "position.</p>",
    full="<p>Company analysis has two sides. Qualitative: strategy, corporate governance and competitive position. "
         "Quantitative: cash flow, growth, cost of capital, capital return and pricing multiples. Sustainability is "
         "integrated into both. Between them sit the framework conditions: regulations, policy, sector dynamics, trends "
         "and macro.</p><p><b>Remember:</b> judgement on the qualitative side, numbers on the quantitative side.</p>",
    hjelp=hjelp3(
        "Sorting the factors of company analysis into qualitative and quantitative.",
        "Qualitative factors are judged. Quantitative factors are measured or estimated as numbers.",
        "<p>Ask whether the factor is something you assess in words or something you calculate.</p>",
    ),
)

statisk(
    "gst-vk90", tema=G, type="begrep",
    hjelp=hjelp3(
        "The quantitative side of company analysis.",
        "Company analysis combines a qualitative evaluation with a quantitative one. The quantitative one works with "
        "numbers that feed a valuation.",
        "<p>Pick the option you would calculate rather than judge.</p>",
    ),
    q="<p>Which of these is a quantitative factor in company analysis?</p>",
    alternativer=[
        R("Pricing multiples"),
        F("Strategy", "Strategy is one of the three qualitative headings."),
        F("Competitive position", "Competitive position is one of the three qualitative headings."),
        F("Ownership structure", "Ownership structure is assessed under corporate governance on the qualitative side."),
    ],
    kort="<p><b>Pricing multiples.</b> The quantitative side is cash flow, growth, cost of capital, capital return and "
         "pricing multiples.</p>",
    full="<p>Folketrygdfondet lists five quantitative factors: cash flow, growth, cost of capital, capital return and "
         "pricing multiples. The qualitative factors are strategy, corporate governance and competitive position. "
         "Ownership structure is a point under corporate governance, together with board composition, remuneration, "
         "reporting and transparency and corporate social responsibility.</p>"
         "<p><b>Remember:</b> multiples are numbers, so they are quantitative.</p>",
)

statisk(
    "gst-vk91", tema=G, type="begrep",
    hjelp=hjelp3(
        "What belongs under each heading in the qualitative evaluation of a company.",
        "The three qualitative headings each ask a different question: where the firm is going, how it is run and how "
        "strong it is against rivals.",
        "<p>Ask which heading deals with rivals and market power.</p>",
    ),
    q="<p>Barriers to entry, pricing power and cost leadership are assessed under:</p>",
    alternativer=[
        R("Competitive position"),
        F("Corporate governance", "Governance covers the board, remuneration, transparency and ownership."),
        F("Strategy", "Strategy covers the plan for long-term value creation, capital structure and dividend policy."),
        F("Capital return", "Capital return is a quantitative factor, not a heading for competitive advantages."),
    ],
    kort="<p><b>Competitive position.</b> They are listed as competitive advantages, with the ability to change and "
         "adapt.</p>",
    full="<p>Under competitive position, the qualitative evaluation lists growth opportunities and competitive advantages: "
         "barriers to entry, pricing power, cost leadership and the ability to change or adapt. Governance is about how the "
         "firm is run and controlled. Strategy is about the plan and financial goals. Capital return belongs to the "
         "quantitative side.</p><p><b>Remember:</b> competitive position = growth opportunities plus competitive "
         "advantages.</p>",
)

statisk(
    "gst-vk92", tema=G, type="begrep",
    hjelp=hjelp3(
        "What an investor looks for under strategy in the qualitative evaluation.",
        "The strategy heading goes beyond the business plan. It also covers how the firm sets financial goals and treats "
        "its capital.",
        "<p>Ask which heading covers the firm's own plans for its capital and payouts.</p>",
    ),
    q="<p>An efficient capital structure and a predictable dividend policy are assessed under:</p>",
    alternativer=[
        R("Strategy"),
        F("Corporate governance", "Governance covers the board, remuneration, reporting, social responsibility and ownership structure."),
        F("Competitive position", "Competitive position covers growth opportunities and competitive advantages."),
        F("Sector dynamics", "Sector dynamics is a framework condition around the company, not a heading in its qualitative evaluation."),
    ],
    kort="<p><b>Strategy.</b> The strategy list includes capital structure, risk assessment and dividend policy.</p>",
    full="<p>The strategy heading has six points: a clear, well-founded strategy for long-term value creation, a goal for "
         "return on capital and growth, efficient capital structure, coherent risk assessment, sustainable business model "
         "and predictable dividend policy. Many would guess governance. Governance is about the board, management and "
         "executive remuneration, reporting and transparency, corporate social responsibility and ownership structure.</p>"
         "<p><b>Remember:</b> capital structure and dividend policy are strategy points here.</p>",
)

statisk(
    "gst-vd84", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Recognising which part of company analysis an analyst is doing.",
        "Company analysis has a qualitative side with three headings and a quantitative side with numbers such as cash "
        "flow and multiples.",
        "<p>Look at what the analyst reviews first, decide whether it is judged or calculated, then find its heading.</p>",
    ),
    q="<p>Before forecasting anything, an analyst reviews a firm's board composition, executive remuneration and "
      "ownership structure. This step is:</p>",
    alternativer=[
        R("Qualitative evaluation of corporate governance"),
        F("Qualitative evaluation of competitive position", "Competitive position is about growth opportunities and advantages over rivals."),
        F("Quantitative analysis of capital return", "No numbers are estimated yet. The analyst is judging how the firm is run."),
        F("Quantitative analysis of pricing multiples", "Multiples compare price with earnings or similar. The analyst has not come to valuation."),
    ],
    kort="<p><b>Qualitative evaluation of corporate governance.</b> Board, remuneration and ownership are governance "
         "points.</p>",
    full="<p>Corporate governance is one of three qualitative headings in Folketrygdfondet's company analysis. It covers "
         "the composition of the board of directors, management and executive remuneration, reporting and transparency, "
         "corporate social responsibility and ownership structure. The quantitative side comes with cash flow, growth, cost "
         "of capital, capital return and pricing multiples.</p>"
         "<p><b>Remember:</b> who runs the firm and how they are paid = governance, qualitative.</p>",
)

# ===========================================================================
# obligasjoner: sustainability derivatives and commodities (forelesning 10, lysbilde 22-23)
# ===========================================================================

janei(
    "bnd-vj81", tema=B,
    q="<p>Are catastrophe and weather derivatives included in the ISDA overview of ESG-related derivatives?</p>",
    ja=True,
    felle="<p>They are on the list, as its last category.</p>",
    kort="<p><b>Yes.</b> Catastrophe and weather derivatives are one of the categories in the ISDA overview.</p>",
    full="<p>The ISDA overview of ESG-related derivatives lists sustainability-linked derivatives, ESG-related credit "
         "derivatives, ESG-related exchange-traded derivatives, emissions trading, renewable energy and renewable fuels "
         "(power purchase agreements, renewable energy certificates, wind index futures, renewable identification numbers "
         "and low carbon fuel standards) and catastrophe and weather derivatives.</p>"
         "<p><b>Remember:</b> the list is wider than sustainability-linked swaps.</p>",
    hjelp=hjelp3(
        "How wide the family of ESG-related derivatives is.",
        "ISDA groups ESG-related derivatives into several categories. Some are tied to a firm's ESG targets. Others are "
        "tied to emissions, renewable energy or physical events.",
        "<p>Ask whether a contract that pays out on a storm or a heat wave has a link to climate.</p>",
    ),
)

janei(
    "bnd-vj82", tema=B,
    q="<p>Is sustainable sourcing of cocoa an example of sustainability in the infrastructure asset class?</p>",
    ja=False,
    felle="<p>Cocoa is a raw material that is traded. It belongs to another asset class than roads, grids and other "
          "infrastructure.</p>",
    kort="<p><b>No.</b> Cocoa is a commodity. Sustainable cocoa is the example of sustainability in commodities.</p>",
    full="<p>Besides bonds, the other asset classes are real estate, infrastructure, commodities and derivatives. "
         "Sustainable cocoa is the example for commodities: the concern is social issues such as human rights abuse where "
         "the cocoa is sourced. Infrastructure is about sustainable infrastructure projects and blended finance.</p>"
         "<p><b>Remember:</b> cocoa = commodities.</p>",
    hjelp=hjelp3(
        "Which asset class sustainable cocoa belongs to.",
        "Sustainability can be integrated in asset classes beyond equity and bonds: real estate, infrastructure, "
        "commodities and derivatives.",
        "<p>Ask what kind of asset cocoa is.</p>",
    ),
)

statisk(
    "bnd-vk81", tema=B, type="begrep",
    hjelp=hjelp3(
        "The sustainability concern in commodities, with cocoa as the example.",
        "For commodities, sustainability is about how the raw material is produced and sourced, far down the supply chain.",
        "<p>Ask what can go wrong where the raw material is grown and harvested.</p>",
    ),
    q="<p>For cocoa as a commodity, the sustainability concern is mainly:</p>",
    alternativer=[
        R("Human rights in sourcing"),
        F("Catastrophe losses", "Catastrophe losses are the concern of insurers and catastrophe bonds."),
        F("Green building certification", "Certification such as BREEAM belongs to real estate."),
        F("Credit rating downgrades", "Credit ratings belong to fixed income."),
    ],
    kort="<p><b>Human rights in sourcing.</b> Sustainable cocoa is about social issues in the supply chain.</p>",
    full="<p>Commodities are one of the other asset classes where sustainability is integrated. The example is sustainable "
         "cocoa. In class it was tied to the earlier cases about potential social issues and human rights abuse in "
         "supply chains: the question is how the cocoa is sourced. The other options belong to insurance, real estate and "
         "fixed income.</p><p><b>Remember:</b> commodities = how the raw material is sourced.</p>",
)

statisk(
    "bnd-vk82", tema=B, type="begrep",
    hjelp=hjelp3(
        "What is and is not on the ISDA list of ESG-related derivatives.",
        "The ISDA overview covers contracts linked to ESG targets, emissions, renewable energy and fuels as well as catastrophe "
        "and weather events.",
        "<p>Three options are contracts or tradable instruments. Find the one that is a label for a physical asset.</p>",
    ),
    q="<p>Which of these is not in the ISDA overview of ESG-related derivatives?</p>",
    alternativer=[
        R("Green building certifications"),
        F("Wind index futures", "Wind index futures are on the list, under renewable energy and renewable fuels."),
        F("Power purchase agreements", "Power purchase agreements are on the list, under renewable energy and renewable fuels."),
        F("Emissions trading", "Emissions trading is one of the categories on the list."),
    ],
    kort="<p><b>Green building certifications.</b> BREEAM and LEED belong to real estate, not to derivatives.</p>",
    full="<p>The ISDA overview lists sustainability-linked derivatives, ESG-related credit derivatives, ESG-related "
         "exchange-traded derivatives, emissions trading, renewable energy and renewable fuels (including power purchase "
         "agreements and wind index futures) and catastrophe and weather derivatives. Green building certifications such as "
         "BREEAM and LEED are tools in real estate.</p>"
         "<p><b>Remember:</b> certifications label buildings; derivatives are contracts.</p>",
)

statisk(
    "bnd-vk83", tema=B, type="begrep",
    hjelp=hjelp3(
        "The core idea behind sustainability-related derivatives.",
        "A sustainability-related derivative adds an ESG element to a normal contract, much as a sustainability-linked "
        "bond does to a normal bond.",
        "<p>Ask what makes a firm care about reaching an ESG target written into a contract.</p>",
    ),
    q="<p>Sustainability-related derivatives share the core idea of other sustainable products, which is to:</p>",
    alternativer=[
        R("Give firms financial incentives"),
        F("Remove credit risk", "No sustainable product removes credit risk. The aim is to reward or punish ESG performance."),
        F("Replace sustainability reporting", "Reporting is still needed to check whether targets are met."),
        F("Guarantee higher returns", "Nothing is guaranteed. Investors may be compensated through lower risk."),
    ],
    kort="<p><b>Give firms financial incentives.</b> Meet the ESG target and pay less; miss it and pay more.</p>",
    full="<p>In class the point was that the core idea of integrating sustainability is the same across products: give "
         "firms a financial incentive, or compensate investors with potentially lower risk. A sustainability-linked "
         "interest rate derivative works like a sustainability-linked bond. If the firm reaches its ESG target it pays a "
         "lower rate. If not, it pays more.</p><p><b>Remember:</b> same idea in every asset class: financial incentives.</p>",
)

statisk(
    "bnd-vd81", tema=B, type="tolkning",
    hjelp=hjelp3(
        "Sorting sustainable products into the asset classes beyond equity and bonds.",
        "The other asset classes are real estate, infrastructure, commodities and derivatives. Each has its own way of "
        "integrating sustainability.",
        "<p>Take the two desks one at a time: is the product a contract on something, or the raw material itself?</p>",
    ),
    q="<p>One desk trades emission allowances, wind index futures and weather contracts. Another buys cocoa sourced under a "
      "sustainability platform. Which asset classes are these, in order?</p>",
    alternativer=[
        R("Derivatives, then commodities"),
        F("Commodities, then infrastructure", "Allowances, futures and weather contracts are derivatives. Cocoa is not infrastructure."),
        F("Infrastructure, then real estate", "Neither desk invests in physical projects or buildings."),
        F("Fixed income, then derivatives", "The first desk holds no bonds. Cocoa is a raw material, not a derivative."),
    ],
    kort="<p><b>Derivatives, then commodities.</b> The first desk's products are on the ISDA list. Cocoa is a commodity.</p>",
    full="<p>Emissions trading, wind index futures and catastrophe and weather derivatives are all in the ISDA overview of "
         "ESG-related derivatives. Sustainable cocoa is the example of sustainability in commodities. Real estate "
         "(green building certifications) and infrastructure (sustainable infrastructure, blended finance) are the two "
         "remaining asset classes beyond equity and bonds.</p>"
         "<p><b>Remember:</b> real estate, infrastructure, commodities, derivatives.</p>",
)

# ===========================================================================
# forsikring: Solvency II sustainability amendments (forelesning 12, lysbilde 25)
# ===========================================================================

janei(
    "ins-vj81", tema=I,
    q="<p>Did delegated acts in force from August 2022 add sustainability risks and factors to Solvency II?</p>",
    ja=True,
    felle="<p>Solvency II is mainly about capital, but it was amended in 2022 to take in sustainability.</p>",
    kort="<p><b>Yes.</b> Two major delegated acts came into force on 2 August 2022.</p>",
    full="<p>Solvency II is the EU directive that codifies and harmonises insurance regulation, with a primary focus on "
         "capital requirements. On 2 August 2022, two major delegated acts came into force. They integrate sustainability "
         "risks and factors into insurance undertakings' risk management, rules of conduct and product governance "
         "obligations. The IDD was amended on the same date.</p>"
         "<p><b>Remember:</b> since 2022, Solvency II is about capital and sustainability risk.</p>",
    hjelp=hjelp3(
        "Whether Solvency II deals with sustainability.",
        "Solvency II is known for capital requirements. EU rules for insurers were later updated as part of the "
        "sustainable finance agenda.",
        "<p>Ask whether a capital-focused directive can still be amended to cover new kinds of risk.</p>",
    ),
)

janei(
    "ins-vj82", tema=I,
    q="<p>Do the 2022 sustainability amendments to Solvency II apply to banks and asset managers as well as insurers?</p>",
    ja=False,
    felle="<p>Solvency II is insurance regulation. Banks and asset managers meet sustainability rules elsewhere, for "
          "example in SFDR.</p>",
    kort="<p><b>No.</b> Solvency II and the IDD target insurance undertakings only.</p>",
    full="<p>The 2022 delegated acts integrate sustainability risks and factors into insurance undertakings' risk "
         "management, rules of conduct and product governance. Solvency II and the IDD are both specific to insurers. "
         "SFDR and the EU taxonomy are the rules that reach across the financial sector.</p>"
         "<p><b>Remember:</b> Solvency II and the IDD are for insurers only.</p>",
    hjelp=hjelp3(
        "Who the Solvency II sustainability amendments apply to.",
        "Some EU sustainable finance rules cut across sectors. Others are written for one sector.",
        "<p>Ask which sector Solvency II regulates in the first place.</p>",
    ),
)

statisk(
    "ins-vk81", tema=I, type="begrep",
    hjelp=hjelp3(
        "Which areas of an insurer the sustainability amendments to Solvency II reach.",
        "The amendments put sustainability risks and factors into three areas of an insurer's obligations under "
        "Solvency II. The IDD amendments cover partly different areas.",
        "<p>Separate what belongs to the IDD from what belongs to Solvency II, then drop what is not regulation at all.</p>",
    ),
    q="<p>Which of these did the 2022 Solvency II delegated acts integrate sustainability risks into?</p>",
    alternativer=[
        R("Risk management"),
        F("Suitability assessments", "Suitability assessments were amended through the IDD, not through Solvency II."),
        F("Catastrophe bond pricing", "Catastrophe bonds are a way to share risk with investors. The delegated acts do not regulate their pricing."),
        F("Microinsurance products", "Microinsurance is insurance for low-income people, not an area of the delegated acts."),
    ],
    kort="<p><b>Risk management.</b> The acts cover risk management, rules of conduct and product governance.</p>",
    full="<p>The two delegated acts of 2 August 2022 integrate sustainability risks and factors into insurance "
         "undertakings' risk management, rules of conduct and product governance obligations. In class the point was that "
         "insurers must integrate sustainability risks into their risk management plans. Suitability assessments belong to "
         "the IDD amendment of the same date.</p>"
         "<p><b>Remember:</b> Solvency II: risk management, conduct, product governance.</p>",
)

statisk(
    "ins-vk82", tema=I, type="begrep",
    hjelp=hjelp3(
        "The legal form of the sustainability changes to Solvency II.",
        "Solvency II is a directive. The EU can add detailed rules to a directive without replacing it.",
        "<p>Ask whether the change was binding law or a voluntary commitment. Then ask whether Solvency II itself was replaced.</p>",
    ),
    q="<p>The 2022 sustainability changes to Solvency II took the form of:</p>",
    alternativer=[
        R("Two delegated acts"),
        F("A new directive", "Solvency II stayed in place. The changes were added to it."),
        F("Voluntary principles for signatories", "That describes the UN Principles for Sustainable Insurance, which are not regulation."),
        F("A taxonomy of insurance activities", "The EU taxonomy classifies economic activities. It is a separate regulation."),
    ],
    kort="<p><b>Two delegated acts.</b> They came into force on 2 August 2022.</p>",
    full="<p>On 2 August 2022, two major delegated acts came into force under Solvency II. They integrate sustainability "
         "risks and factors into insurers' risk management, rules of conduct and product governance. They are mandatory "
         "regulation, unlike the UN Principles for Sustainable Insurance, which insurers sign voluntarily.</p>"
         "<p><b>Remember:</b> Solvency II got sustainability through delegated acts.</p>",
)

statisk(
    "ins-vk83", tema=I, type="begrep",
    hjelp=hjelp3(
        "Where the sustainability amendments to Solvency II and to the IDD overlap.",
        "Both frameworks were amended on the same date. Each amendment names the areas of an insurer it reaches. One area "
        "is named in both.",
        "<p>List the areas for each framework and look for the one that appears twice.</p>",
    ),
    q="<p>Which area is covered by the 2022 sustainability amendments to both Solvency II and the IDD?</p>",
    alternativer=[
        R("Product governance"),
        F("Capital requirements", "Capital requirements are the primary focus of Solvency II, but they are not what the 2022 sustainability amendments name."),
        F("Suitability assessments", "Suitability assessments are named in the IDD amendment only."),
        F("Rules of conduct", "Rules of conduct are named in the Solvency II delegated acts only."),
    ],
    kort="<p><b>Product governance.</b> It appears in both the Solvency II delegated acts and the IDD amendment.</p>",
    full="<p>Solvency II (2022 delegated acts): sustainability risks and factors in risk management, rules of conduct and "
         "product governance obligations. IDD (2022 amendment): sustainability considerations in product governance "
         "processes and suitability assessments. Product governance is the overlap. Risk management and rules of conduct "
         "are Solvency II only. Suitability assessments are IDD only.</p>"
         "<p><b>Remember:</b> product governance is in both.</p>",
)

statisk(
    "ins-vd81", tema=I, type="tolkning",
    hjelp=hjelp3(
        "Telling the sustainability amendments to Solvency II and to the IDD apart.",
        "Both amendments are mandatory and both apply to insurers. They differ in which parts of the insurer's work "
        "they reach.",
        "<p>Rule out the statements that get the scope or the binding force wrong, then check the areas named.</p>",
    ),
    q="<p>Which statement correctly distinguishes the 2022 sustainability amendments to Solvency II from those to the "
      "IDD?</p>",
    alternativer=[
        R("Only Solvency II's cover risk management; only the IDD's cover suitability assessments"),
        F("Solvency II's are voluntary; the IDD's are mandatory", "Both are mandatory EU regulation."),
        F("Solvency II's apply to banks; the IDD's apply to insurers", "Both apply to insurance undertakings."),
        F("Solvency II's cover capital only; the IDD's cover product governance", "The Solvency II acts name risk management, rules of conduct and product governance."),
    ],
    kort="<p><b>Risk management is Solvency II only; suitability assessments are IDD only.</b> Product governance is in "
         "both.</p>",
    full="<p>Solvency II focuses on capital requirements. Its 2022 delegated acts integrate sustainability risks and "
         "factors into risk management, rules of conduct and product governance. The IDD regulates how insurance products "
         "are designed and distributed. Its 2022 amendment integrates sustainability considerations into product "
         "governance processes and suitability assessments. Both are mandatory and both target insurers only.</p>"
         "<p><b>Remember:</b> Solvency II = inside the insurer (risk). IDD = towards the customer (suitability).</p>",
)

# ===========================================================================
# koalisjoner: motives for joining a coalition (tillegg: reputation, forelesning 13, lysbilde 4)
# ===========================================================================

statisk(
    "coa-vk81", tema=C, type="begrep",
    hjelp=hjelp3(
        "Naming the motive behind a firm's decision to join a coalition.",
        "There are six motives: collective advocacy, reputation, peer effect, outside pressure, risk avoidance and "
        "collective engagement.",
        "<p>Ask whether the firm reacts to others or wants to be seen in a certain way.</p>",
    ),
    q="<p>A firm joins a coalition to be identified as a leader in sustainability. This motive is:</p>",
    alternativer=[
        R("Reputation"),
        F("Peer effect", "The peer effect is joining because peers are members, to avoid a competitive disadvantage."),
        F("Collective advocacy", "Collective advocacy is lobbying together for policy-related issues."),
        F("Outside pressure", "Outside pressure comes from consumers, investors and NGOs pushing the firm to join."),
    ],
    kort="<p><b>Reputation.</b> The firm joins to be identified as a leader in sustainability.</p>",
    full="<p>The motives to join a coalition are collective advocacy (lobby for policy-related issues), reputation (being "
         "identified as a leader in sustainability), peer effect (membership of peers pushes firms to join), outside "
         "pressure (consumers, investors, NGOs), risk avoidance (avoid stranded assets) and collective engagement "
         "(coalitions raise the success rate of engagements). Reputation is the firm's own wish to be seen as a leader. "
         "Peer effect and outside pressure are reactions to others.</p>"
         "<p><b>Remember:</b> reputation = being seen as a sustainability leader.</p>",
)

janei(
    "coa-vj81", tema=C,
    q="<p>Can a firm's wish to build its reputation be a motive for joining a sustainability coalition?</p>",
    ja=True,
    felle="<p>Reputation is one of the listed motives, next to advocacy, peer effect, outside pressure, risk avoidance and "
          "engagement.</p>",
    kort="<p><b>Yes.</b> Reputation is one of the six motives to join a coalition.</p>",
    full="<p>The six motives to join a coalition are collective advocacy, reputation, peer effect, outside pressure, risk "
         "avoidance and collective engagement. Not all of them are about changing the world: reputation and peer effect "
         "are about how the firm stands compared with others. That is also why coalitions face free riding, where a member "
         "enjoys the benefits of membership without observing the rules.</p>"
         "<p><b>Remember:</b> six motives. Reputation is one of them.</p>",
    hjelp=hjelp3(
        "The motives firms have for joining a sustainability coalition.",
        "Firms join coalitions for several reasons. Some are about influence, some about risk and some about how the "
        "firm is seen.",
        "<p>Ask whether a motive has to be idealistic to count.</p>",
    ),
)
