# -*- coding: utf-8 -*-
"""Flyt FIE459, pakke E: nye eksamenslike spørsmål om gjesteforelesningene og
   artiklene, skrevet for å tette hullene i begrepsdekningen.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 8.

   Flyt trekker bare eksamenslike spørsmål (-tf, -j, -k og -d). Hvert spørsmål
   her er merket med begrepet det tester i _begrep_e.json, sammen med de
   eksisterende spørsmålene i kort_e.py og tf_e.py. Målet er at hvert begrep
   har minst ett ja/nei eller sant/usant og to flervalg (stil 2 eller 3).

   gjest     gst-k18 … gst-k31 (korte flervalg), gst-j08 … gst-j14 (ja/nei),
             gst-d01 … gst-d06 (del III-stil: tre korte scenarioer og tre
             «skill mellom to nære begreper»). PwC, Folketrygdfondet,
             Fondsfinans, DNB og Heidelberg Materials. Kilde: foilene.
   artikler  art-k15 … art-k22, art-j05 … art-j08, art-d01 … art-d05.
             Starks (2023) og Hart og Zingales (2017). Kilde: artikkelteksten.
             Edmans, Flammer og Glossner (DEI) er ikke brukt: ingen forelesning
             eller foil viser til den.

   Skrevet 10. desember 2026.
"""
from trening_lib import *  # noqa: F401,F403

G = "gjest"
A = "artikler"

# ===========================================================================
# GJEST: PwC
# ===========================================================================

# Begrep: CSRD scope and reporting pressure
statisk(
    "gst-k18", tema=G, type="begrep",
    hjelp=hjelp3(
        "The standards behind the CSRD sustainability statement, as PwC showed it.",
        "PwC showed the new structure of the sustainability statement: ESRS 2 general disclosures, then E1, E5, S1, "
        "S2, S4 and G1. The letters name the standard-setter's region.",
        "<p>Ask two things: are the standards required or optional? Are they European or global?</p>",
    ),
    q="<p>According to PwC, the sustainability statement that CSRD requires in the management report follows:</p>",
    alternativer=[
        R("Mandatory European standards (ESRS)"),
        F("Voluntary global standards (GRI)", "GRI is a voluntary global framework from lecture 7. PwC's CSRD slides show the ESRS sections."),
        F("Mandatory global standards (ISSB)", "ISSB issues global standards for the investor's financial lens. PwC's CSRD slides show the ESRS sections."),
        F("Voluntary recommendations (TCFD)", "TCFD is a framework from lecture 7. PwC's CSRD slides show the ESRS sections."),
    ],
    kort="<p><b>Mandatory European standards (ESRS).</b> PwC: from free-text reporting «to a standardized structure "
         "based on mandatory standards».</p>",
    full="<p>PwC showed an old management report: emissions within the authorities' requirements and pollution no "
         "worse than the industry norm. Under CSRD the sustainability statement follows the European Sustainability "
         "Reporting Standards: ESRS 2 general disclosures, then environmental (E1 climate, E5 resource use), social "
         "(S1, S2, S4) and governance (G1) information. The usual mix-up is with frameworks such as GRI, ISSB or TCFD "
         "from lecture 7.</p><p><b>Remember:</b> CSRD = mandatory ESRS structure, not free text.</p>",
)

statisk(
    "gst-k19", tema=G, type="fakta",
    hjelp=hjelp3(
        "The effect of the EU Omnibus package on how many companies must report under CSRD.",
        "PwC compared the scope before the Omnibus (three waves) with the scope after it (at least 1000 employees "
        "and net turnover above 450 MEUR). The slide title said the scope changed «drastically».",
        "<p>Ask whether a drastic cut means a small or a large share of companies drops out.</p>",
    ),
    q="<p>According to PwC, the EU Commission estimates that after the Omnibus, the share of CSRD companies falling "
      "outside the scope is about:</p>",
    alternativer=[
        R("80 percent"),
        F("30 percent", "About 30% is PwC's share of early CSRD reports that were voluntary, a different slide."),
        F("8 percent", "About 8% is the cement industry's share of global emissions in the Heidelberg lecture."),
        F("50 percent", "This is not the figure on PwC's slide. The slide title calls the change drastic."),
    ],
    kort="<p><b>80 percent.</b> PwC: «The EU Commission estimates that 80 percent of the companies covered by the "
         "CSRD fall outside its scope post omnibus».</p>",
    full="<p>Before the Omnibus, CSRD came in three waves, down to small and medium-sized listed companies. After "
         "it, only companies with at least 1000 employees and net turnover above 450 MEUR must report, from "
         "financial year 2027. The Commission estimates that 80 percent of the companies once covered fall out. "
         "PwC's survey still found rising pressure to report.</p><p><b>Remember:</b> Omnibus = about 80 percent "
         "of CSRD companies out of scope.</p>",
)

# Begrep: reporting quality and best practice
statisk(
    "gst-k21", tema=G, type="begrep",
    hjelp=hjelp3(
        "The factors PwC said may affect the quality of sustainability reporting.",
        "PwC said immature reporting processes and weak technology support raise the inherent risk in this kind of "
        "reporting. Its list was about definitions, standardization, responsibility, systems, data control and "
        "documentation. Other PwC slides raised other problems.",
        "<p>Ask which option is about how the numbers themselves are produced.</p>",
    ),
    q="<p>Which of these is a pitfall for the quality of sustainability reporting?</p>",
    alternativer=[
        R("Manual spreadsheets due to weak system support"),
        F("High administrative costs of CSRD reporting", "PwC showed the costs on another slide (NOU 2023:15). They are a burden, not one of the quality pitfalls."),
        F("Fewer companies in scope after the Omnibus", "The Omnibus is about who must report, on another PwC slide, not about the quality of the data."),
        F("Treating climate change as a medium-term risk", "PwC called this a climate myth on another slide. It is not on the list of reporting pitfalls."),
    ],
    kort="<p><b>Manual spreadsheets due to weak system support.</b> PwC: lack of, or weak, system support can lead "
         "to common use of manual spreadsheets.</p>",
    full="<p>PwC's pitfalls: unclear definitions of indicators, low standardization across borders, many "
         "contributors with decentralized responsibility, fragmented systems, weak control of master data, little "
         "experience with internal controls, manual spreadsheets and thin documentation that made calculations hard "
         "to recreate. Costs, the Omnibus scope and climate myths were real PwC points, but on other slides.</p>"
         "<p><b>Remember:</b> weak systems and processes make sustainability data risky.</p>",
)

statisk(
    "gst-k22", tema=G, type="begrep",
    hjelp=hjelp3(
        "PwC's four reflections on best practice in sustainability reporting.",
        "The four points: ensure consistent reporting, remember the big picture, use digital tools wisely and "
        "establish multidisciplinary teams. Each comes with a short warning.",
        "<p>Ask what «the big picture» is set against.</p>",
    ),
    q="<p>PwC's best-practice advice “Remember the big picture” warns that companies tend to:</p>",
    alternativer=[
        R("Dive into details before the material matters"),
        F("Copy their peers' sustainability targets", "PwC did not give this warning under any of its four points."),
        F("Rely too much on financial reporting staff", "PwC wanted consistency with financial reporting and multidisciplinary teams, not less finance."),
        F("Trust new digital tools uncritically", "This is the warning under another point: use digital tools wisely."),
    ],
    kort="<p><b>Dive into details before the material matters.</b> PwC: companies tend to dive deep straight into "
         "the details and not focus on the material matters.</p>",
    full="<p>PwC's reflections on best practice: consistency between financial and sustainability reporting from "
         "the start; remember the big picture, since companies dive into details and lose sight of the material "
         "matters; be critical of new digital tools; and build multidisciplinary teams with a common language. "
         "Under all four stood the reminder that a just transition, not the statement itself, is the goal.</p>"
         "<p><b>Remember:</b> big picture = start with what is material.</p>",
)

# Begrep: greenwashing and greenhushing
janei(
    "gst-j09", tema=G,
    q="<p>Did PwC quote Bruno Le Maire saying that, with the new EU legislation, greenwashing is over?</p>",
    ja=True,
    felle="<p>PwC's slide quotes the French minister: «Greenwashing is over. With [the new legislation], Europe is at "
          "the forefront».</p>",
    kort="<p><b>Yes.</b> PwC used the quote to show that EU reporting rules are meant to stop unsupported "
         "sustainability claims.</p>",
    full="<p>Right after the investor survey (94% think corporate reporting contains unsupported sustainability "
         "claims), PwC showed Bruno Le Maire, then French minister for the economy and finance: «Greenwashing is "
         "over. With [the new legislation], Europe is at the forefront, setting high standards». The message: "
         "mandatory, standardized reporting under CSRD is meant to restore investors' trust.</p>"
         "<p><b>Remember:</b> Le Maire on PwC's slide: greenwashing is over.</p>",
    hjelp=hjelp3(
        "A quote about greenwashing on PwC's slides.",
        "PwC showed that investors distrust sustainability reports and then quoted a European politician on what "
        "the new EU rules would do.",
        "<p>Ask whether the politician expected the new rules to end or to tolerate greenwashing.</p>",
    ),
)

# ===========================================================================
# GJEST: Folketrygdfondet
# ===========================================================================

# Begrep: active ownership tools
statisk(
    "gst-k23", tema=G, type="begrep",
    hjelp=hjelp3(
        "Why Folketrygdfondet integrates its six ownership tools into its management.",
        "The slide says the tools are integrated because two things are crucial for the fund's return. One is that "
        "the companies it has invested in deliver good results over time.",
        "<p>Ask what an investor that owns a large part of one stock exchange depends on besides its companies.</p>",
    ),
    q="<p>Folketrygdfondet integrates its ownership tools because its return depends on good company results "
      "and:</p>",
    alternativer=[
        R("Efficient, well-functioning markets"),
        F("Low emissions in the portfolio", "Climate is one topic in its expectations, not one of the two reasons on the slide."),
        F("Rising ESG ratings of its holdings", "Ratings are not part of the reason the slide gives."),
        F("A growing list of exclusions", "Ethical exclusion is one of the tools, not what the return depends on."),
    ],
    kort="<p><b>Efficient, well-functioning markets.</b> The slide: it is crucial for the return that the companies "
         "deliver good results over time and that markets are efficient and well-functioning.</p>",
    full="<p>Folketrygdfondet has one goal: the highest possible return over time. It reaches it partly by being a "
         "responsible owner. Its six tools are expectations, company dialogue, voting, nomination committees, "
         "ethical exclusions and contribution to well-functioning markets. As the largest investor on the Oslo "
         "Stock Exchange it holds a slice of the whole market, so the quality of the market itself matters for "
         "its return.</p><p><b>Remember:</b> good companies and well-functioning markets.</p>",
)

# Begrep: from ESG issue to valuation
janei(
    "gst-j12", tema=G,
    q="<p>In the risk premium survey Folketrygdfondet showed, did some respondents adjust for weak sustainability "
      "performance through the discount rate?</p>",
    ja=True,
    felle="<p>The survey had four answers: through the cash flows, through the discount rate, through both or no "
          "adjustment.</p>",
    kort="<p><b>Yes.</b> The discount rate was one of the answers, next to the cash flows, both and no "
         "adjustment.</p>",
    full="<p>Folketrygdfondet showed a survey (PwC and Finance Society Norway) on the risk premium in the Norwegian "
         "market. It asked how valuers adjust for companies with weak performance on environment and sustainability: "
         "through the cash flows, through the discount rate, through both or not at all. All four answers had a "
         "share each year. The point: ESG enters valuation through the numbers, not as a separate score.</p>"
         "<p><b>Remember:</b> ESG can enter a valuation through cash flows, the discount rate or both.</p>",
    hjelp=hjelp3(
        "How valuers adjust for weak sustainability performance, in a survey shown by Folketrygdfondet.",
        "A valuation has two places to put a risk: the expected cash flows and the rate used to discount them.",
        "<p>Recall the answer categories on the survey slide.</p>",
    ),
)

# ===========================================================================
# GJEST: Fondsfinans
# ===========================================================================

# Begrep: double materiality
janei(
    "gst-j08", tema=G,
    q="<p>As Fondsfinans defined it, is the company's impact on the environment and society part of financial "
      "materiality?</p>",
    ja=False,
    felle="<p>This puts the outward direction into the wrong category. Financial materiality asks how ESG factors "
          "affect the company.</p>",
    kort="<p><b>No.</b> Financial materiality asks how ESG factors affect the company. The company's impact on "
         "environment and society is the other direction.</p>",
    full="<p>Fondsfinans listed several ways to think about materiality. Financial materiality: how ESG factors "
         "affect the company's financial position, outlook and valuation. Material or salient for the environment "
         "or society: what the company's activities do to the world, which may not be financially material. Double "
         "materiality combines both directions. Dynamic materiality adds that this changes over time.</p>"
         "<p><b>Remember:</b> financial = world to firm; impact = firm to world; double = both.</p>",
    hjelp=hjelp3(
        "The kinds of materiality on Fondsfinans' slide «What about materiality?».",
        "One kind looks from the outside in: what ESG factors do to the company. Another looks from the inside "
        "out: what the company does to the environment and society.",
        "<p>Ask which direction the question describes and which kind of materiality that direction belongs to.</p>",
    ),
)

statisk(
    "gst-d01", tema=G, type="tolkning",
    hjelp=hjelp3(
        "The two directions of materiality that CSRD asks companies to report on.",
        "Financial materiality looks outside-in: how sustainability matters affect the firm. The other direction "
        "looks inside-out: how the firm affects people and the environment, whether or not this costs the firm "
        "money.",
        "<p>Ask who is harmed in the scenario: the firm or someone outside it.</p>",
    ),
    q="<p>A salmon farmer reports how its lice treatments harm wild salmon in nearby rivers, although the harm does "
      "not affect its own profits. This reporting reflects:</p>",
    alternativer=[
        R("The impact side of double materiality"),
        F("The financial side of double materiality", "The financial side asks how an issue affects the firm's own finances. The scenario says the profits are not affected."),
        F("Dynamic materiality", "Dynamic materiality is about how material issues change over time. Nothing in the scenario is about change over time."),
        F("Transition risk", "Transition risk is a financial risk to the firm from policy, technology or market shifts."),
    ],
    kort="<p><b>The impact side of double materiality.</b> The firm reports what it does to the environment, even though it is not "
         "financially material to the firm.</p>",
    full="<p>Fondsfinans described an issue that is material or salient for the environment or society: it has "
         "consequences outside the firm and «may not be directly financially material to the company». Double "
         "materiality covers both directions: how ESG factors affect the company and how the company affects the "
         "environment and society. PwC's IRO list for CSRD starts with the same idea: impacts.</p>"
         "<p><b>Remember:</b> harm to others = the impact side; harm to the firm = the financial side.</p>",
)

# Begrep: greenwashing and greenhushing
statisk(
    "gst-k20", tema=G, type="begrep",
    hjelp=hjelp3(
        "How the market has responded to ESG regulation, according to Fondsfinans.",
        "Fondsfinans showed three headlines in a row, each a word built on «green». The sequence moves from "
        "claiming too much towards saying less.",
        "<p>Recall the last word in the sequence.</p>",
    ),
    q="<p>In Fondsfinans' account of how the market has responded to ESG regulation, what followed greenwashing and "
      "greenwishing?</p>",
    alternativer=[
        R("Greenhushing"),
        F("The greenium", "The greenium is the lower required return on green assets (lecture 9), not a market response on this slide."),
        F("The green premium", "The green premium is the extra cost of low-carbon products, from Fondsfinans' Prysmian and Vestas case."),
        F("Green competitiveness", "Green competitiveness is phase 3 (2015 to 2019) on DNB's timeline."),
    ],
    kort="<p><b>Greenhushing.</b> Fondsfinans: from «greenwashing» to «greenwishing» to «greenhushing».</p>",
    full="<p>Under the heading «How has the market responded so far?» Fondsfinans showed three steps. First "
         "greenwashing: claiming more than you do. Then greenwishing. Then greenhushing: saying less about "
         "sustainability work, for example to avoid scrutiny under new rules. PwC made the regulatory side of the "
         "same point with Le Maire's «greenwashing is over».</p><p><b>Remember:</b> washing, wishing, hushing.</p>",
)

# Begrep: SFDR fund categories
janei(
    "gst-j10", tema=G,
    q="<p>According to Fondsfinans, can a severe controversy make a stock ineligible for an Article 9 fund?</p>",
    ja=True,
    felle="<p>The slide says a severe controversy can make a stock ineligible, «whatever its climate "
          "contribution».</p>",
    kort="<p><b>Yes.</b> Article 9 adds hard constraints: contribution, do no significant harm and good "
         "governance.</p>",
    full="<p>Fondsfinans: Article 9 adds hard constraints. Every holding must contribute to the sustainable "
         "objective, do no significant harm and follow good governance. «A severe controversy can make a stock "
         "ineligible, whatever its climate contribution.» The BYD case asked exactly this: does a large climate "
         "contribution justify owning a company with a severe labour controversy? Would the answer change for "
         "an Article 9 fund?</p><p><b>Remember:</b> Article 9 = hard constraints that can override valuation.</p>",
    hjelp=hjelp3(
        "The hard constraints on an SFDR Article 9 fund, from the Fondsfinans lecture.",
        "Every holding in an Article 9 fund must meet three conditions. One of them is «do no significant harm».",
        "<p>Ask whether a strong climate contribution can outweigh a breach of these conditions.</p>",
    ),
)

statisk(
    "gst-d02", tema=G, type="tolkning",
    hjelp=hjelp3(
        "SFDR Article 8 against Article 9, as Fondsfinans presented its own funds.",
        "Article 6 funds integrate sustainability risk only. Article 8 funds also promote environmental and social "
        "characteristics. Article 9 funds integrate sustainability risk and have sustainable investments as their "
        "objective.",
        "<p>Check each statement against what the two categories have in common and where they differ.</p>",
    ),
    q="<p>Which statement correctly distinguishes an SFDR Article 9 fund from an Article 8 fund?</p>",
    alternativer=[
        R("Article 9 has sustainable investment as its objective; Article 8 promotes characteristics"),
        F("Article 8 integrates sustainability risk; Article 9 does not", "Both categories integrate sustainability risk. So does Article 6."),
        F("Article 8 has an objective; Article 9 promotes characteristics", "This swaps the two categories."),
        F("Article 8 covers bond funds; Article 9 covers equity funds", "Fondsfinans has both equity and bond funds under Article 8. The category depends on the sustainability claim, not the asset class."),
    ],
    kort="<p><b>Article 9 has sustainable investment as its objective; Article 8 promotes environmental and social "
         "characteristics.</b> Both integrate sustainability risk.</p>",
    full="<p>Fondsfinans sorted its own funds by SFDR. Article 6: integrates sustainability risk. Article 8: "
         "integrates sustainability risk and promotes environmental and social characteristics; most of its equity "
         "and bond funds are here. Article 9: integrates sustainability risk and has sustainable investments as its "
         "objective; its renewable energy fund is the example. The trap is to think the asset class decides the "
         "article.</p><p><b>Remember:</b> 8 promotes, 9 has the objective.</p>",
)

# Begrep: ESG rating divergence
statisk(
    "gst-k24", tema=G, type="begrep",
    hjelp=hjelp3(
        "The weaknesses of off-the-shelf ESG ratings, as Fondsfinans listed them.",
        "Fondsfinans named weaknesses in the data (self-reported, not standardized, backward-looking), the methods, "
        "the coverage, the agreement between providers and the link to sustainability. Other slides covered "
        "regulation, mandates and company-level ESG impacts.",
        "<p>Ask which option is about the ratings themselves.</p>",
    ),
    q="<p>Which of these is on Fondsfinans' list of weaknesses of off-the-shelf ESG ratings?</p>",
    alternativer=[
        R("Positive scoring bias towards large companies"),
        F("Rising costs from ESG regulation", "Fondsfinans raised costs under the regulatory perspective, not as a weakness of ratings."),
        F("Outflows when ESG risks are not managed", "This is the mandate perspective for investment managers, not a weakness of ratings."),
        F("Risk of fines and regulatory penalties", "This is one of the ESG impacts on a company that Fondsfinans listed, not a weakness of ratings."),
    ],
    kort="<p><b>Positive scoring bias towards large companies.</b> The slide: limited coverage and positive scoring "
         "bias towards large companies and developed markets.</p>",
    full="<p>Under «Aggregate Confusion» Fondsfinans listed the weaknesses: data mostly self-reported, not "
         "standardized and backward-looking; opaque methods reliant on models and estimates; limited coverage and a "
         "positive bias towards large companies and developed markets; low and inconsistent correlations between "
         "providers; and an insufficient link between ESG scores and sustainability. That is why it uses more "
         "granular data sources too.</p><p><b>Remember:</b> ratings favour the large and the developed.</p>",
)

janei(
    "gst-j11", tema=G,
    q="<p>Did Fondsfinans say that correlations between ESG data providers are high and consistent?</p>",
    ja=False,
    felle="<p>Fondsfinans listed low and inconsistent correlations between data providers as a weakness, citing "
          "«Aggregate Confusion».</p>",
    kort="<p><b>No.</b> Fondsfinans listed low and inconsistent correlations between data providers among the "
         "weaknesses of off-the-shelf ratings.</p>",
    full="<p>Fondsfinans cited Berg, Koelbel and Rigobon, «Aggregate Confusion: The Divergence of ESG Ratings». "
         "Different providers rate the same company very differently, so a single rating says little on its own. "
         "Starks (2023) cites the same study and adds that agreement is lowest on governance.</p>"
         "<p><b>Remember:</b> ESG raters disagree.</p>",
    hjelp=hjelp3(
        "Agreement between ESG rating providers, from the Fondsfinans lecture.",
        "Fondsfinans cited a study whose title contains the word «divergence».",
        "<p>Ask what divergence between providers means for their correlations.</p>",
    ),
)

# Begrep: ESG versus sustainability
statisk(
    "gst-k25", tema=G, type="begrep",
    hjelp=hjelp3(
        "How ESG performance is usually scored, according to Fondsfinans.",
        "Fondsfinans contrasted ESG (how a company is run) with sustainability (whether its products contribute to "
        "sustainable outcomes). The two are measured against different yardsticks.",
        "<p>Ask what a score must be compared with to be meaningful for a bank, a miner and a software firm alike.</p>",
    ),
    q="<p>According to Fondsfinans, ESG performance is usually scored relative to:</p>",
    alternativer=[
        R("Other companies in the same industry"),
        F("The goals of the Paris Agreement", "Contribution to goals such as the SDGs, Paris or the EU Taxonomy is how sustainability is measured, not ESG."),
        F("The company's own base year", "A base year is used for emission targets, not for ESG scores."),
        F("All listed companies worldwide", "Fondsfinans said the comparison is within an industry."),
    ],
    kort="<p><b>Other companies in the same industry.</b> That is why a tobacco firm can have a high ESG "
         "score.</p>",
    full="<p>Fondsfinans: ESG relates to how a company is run (resource use, HSE, governance) and «ESG performance "
         "is usually scored relative to other companies in the same industry». Whether a company is sustainable "
         "also depends on its products and is often measured as contribution to the SDGs, the Paris Agreement or the "
         "EU Taxonomy. DNB's FTSE 100 slide shows the result: tobacco and mining among the top ESG ratings.</p>"
         "<p><b>Remember:</b> ESG = relative to industry peers.</p>",
)

statisk(
    "gst-d03", tema=G, type="tolkning",
    hjelp=hjelp3(
        "The difference between «ESG» and «sustainability» in the Fondsfinans lecture.",
        "Fondsfinans said the terms are often used interchangeably but are not necessarily the same. One is about "
        "how the company is run. The other also asks what its products or services contribute.",
        "<p>Check each statement for a swap, a reversal or a claim the slide denies.</p>",
    ),
    q="<p>Which statement correctly distinguishes “ESG” from “sustainability”, as Fondsfinans used the terms?</p>",
    alternativer=[
        R("ESG concerns how a firm is run; sustainability also what it sells"),
        F("ESG concerns what a firm sells; sustainability how it is run", "This swaps the two terms."),
        F("Sustainability is scored against industry peers; ESG is not", "It is the other way round: ESG is usually scored relative to industry peers."),
        F("The two terms mean the same thing", "Fondsfinans said they are often used interchangeably but are not necessarily the same."),
    ],
    kort="<p><b>ESG concerns how a firm is run; sustainability also what it sells.</b> There is no such thing as "
         "an «ESG company».</p>",
    full="<p>Fondsfinans: every company has ESG considerations. ESG relates to how a company is run. Whether it "
         "is sustainable also depends on whether its products or services contribute to sustainable outcomes for "
         "society or the environment. So a well-run firm with a harmful product can score well on ESG without being "
         "sustainable. DNB's slide with tobacco and mining firms at the top of the FTSE 100 ESG ratings makes the "
         "same point.</p><p><b>Remember:</b> ESG = how; sustainability = also what.</p>",
)

# Begrep: from ESG issue to valuation
statisk(
    "gst-k26", tema=G, type="begrep",
    hjelp=hjelp3(
        "Fondsfinans' four questions from an ESG issue to an investment decision.",
        "The four questions are asked in every case, in a fixed order. They cover materiality, the channel to "
        "value, whether the market has priced the issue and what to do about it.",
        "<p>Ask which question must be answered before the others make sense.</p>",
    ),
    q="<p>In Fondsfinans' four questions from ESG issue to investment decision, which question comes first?</p>",
    alternativer=[
        R("Is it material?"),
        F("Which channel?", "This is the second question: through revenue, margins, capex, working capital, cost of capital or market access."),
        F("Is it priced?", "This is the third question: compare your view with consensus and the valuation multiple."),
        F("What do we do?", "This is the last question: position size, engage, diversify, set a watch trigger or exit."),
    ],
    kort="<p><b>Is it material?</b> Only an issue that touches cash flows, assets or licence to operate goes on to "
         "the other questions.</p>",
    full="<p>Fondsfinans' framework (Fornybar Energi): 1. Is it material? Does the issue touch the business model's "
         "cash flows, assets or licence to operate, not just its reputation? 2. Which channel? 3. Is it priced? "
         "Hidden risks are cheap to own until they are not. 4. What do we do? The order mirrors the course: "
         "materiality first, then the effect on value.</p><p><b>Remember:</b> material, channel, priced, "
         "action.</p>",
)

statisk(
    "gst-d04", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Fondsfinans' four questions from an ESG issue to an investment decision.",
        "The questions are: is it material, which channel, is it priced and what do we do. Each one has its own "
        "method on the slide.",
        "<p>Match the method in the scenario to the question that uses it.</p>",
    ),
    q="<p>A portfolio manager has found that summer heat cuts a firm's margins. She now compares her view with "
      "consensus estimates and the valuation multiple. Which of Fondsfinans' four questions is she answering?</p>",
    alternativer=[
        R("Is it priced?"),
        F("Is it material?", "She has already found that the issue touches margins. That settled materiality."),
        F("Which channel?", "Margins is the channel. She has already found it."),
        F("What do we do?", "This comes after the pricing question: position size, engagement, a watch trigger or exit."),
    ],
    kort="<p><b>Is it priced?</b> Comparing your own view with consensus estimates and the multiple is the method "
         "for the third question.</p>",
    full="<p>Fondsfinans' third question: «Is it priced? Compare our view with consensus estimates and the valuation "
         "multiple. Hidden risks are cheap to own until they aren't.» The Darling Ingredients case asked the same: "
         "is heat risk priced by the market, or buried in «seasonality»? Only after this does the manager decide "
         "what to do. Lecture 9 asks a related question: is ESG priced as risk, or "
         "mispriced?</p><p><b>Remember:</b> consensus and multiple = is it priced?</p>",
)

# ===========================================================================
# GJEST: DNB
# ===========================================================================

# Begrep: sustainable loan labels
janei(
    "gst-j13", tema=G,
    q="<p>According to DNB, can the proceeds of a green loan fund general corporate purposes?</p>",
    ja=False,
    felle="<p>This describes a sustainability-linked loan. A green loan's proceeds are earmarked for investments "
          "with an environmental benefit.</p>",
    kort="<p><b>No.</b> Green loan proceeds are earmarked for investments with an environmental benefit. General "
         "corporate purposes belong to sustainability-linked loans.</p>",
    full="<p>DNB split its labels into two groups. Financing earmarked for specific investments: green loans "
         "(environmental benefit, LMA Green Loan Principles) and transition loans (investments that aim to cut "
         "emissions). Financing for general operations: sustainability-linked loans, with no specific requirements "
         "on the use of proceeds and a margin tied to pre-agreed sustainability targets.</p>"
         "<p><b>Remember:</b> green = earmarked; linked = general purposes, target-based margin.</p>",
    hjelp=hjelp3(
        "The loan labels on DNB's slide.",
        "DNB put the labels in two groups: financing earmarked for specific investments and financing for general "
        "operations.",
        "<p>Ask which group the green loan sits in.</p>",
    ),
)

statisk(
    "gst-k27", tema=G, type="begrep",
    hjelp=hjelp3(
        "How a sustainability-linked loan is priced, from DNB's slide.",
        "A sustainability-linked loan has no requirements on the use of proceeds. Instead its margin rises or falls "
        "with the borrower's performance.",
        "<p>Ask what the performance is measured against.</p>",
    ),
    q="<p>The margin on a sustainability-linked loan is tied to:</p>",
    alternativer=[
        R("Pre-agreed sustainability targets"),
        F("How the proceeds are spent", "Use of proceeds is what matters for green and transition loans. A linked loan has no such requirement."),
        F("The value of pledged collateral", "Collateral is part of ordinary credit pricing, not the label on the slide."),
        F("The borrower's share price", "A market price is not the measure on DNB's slide."),
    ],
    kort="<p><b>Pre-agreed sustainability targets.</b> The margin rises or falls with performance against "
         "them.</p>",
    full="<p>DNB's slide: sustainability-linked loans have no specific requirements on the use of proceeds and can "
         "fund general corporate purposes. They follow the LMA Sustainability-Linked Loan Principles. The margin "
         "is tied to pre-agreed sustainability targets: it rises or falls with performance.</p><p><b>Remember:</b> linked loan = target-based margin, free use of "
         "proceeds.</p>",
)

# Begrep: avoided emissions
janei(
    "gst-j14", tema=G,
    q="<p>As defined by WBCSD, are avoided emissions a measured cut in the firm's own emissions?</p>",
    ja=False,
    felle="<p>Avoided emissions are an estimate against a reference scenario without the solution, not a cut in the "
          "firm's own emissions.</p>",
    kort="<p><b>No.</b> They are the estimated difference in life-cycle emissions between a scenario with the "
         "solution and a reference scenario without it.</p>",
    full="<p>WBCSD, on DNB's slide: avoided emissions are «the estimated difference in full life-cycle greenhouse gas "
         "emissions between a scenario where a solution is used and a reference scenario where it is not». The "
         "reference scenario is the most likely alternative without the solution. So the number is a "
         "counterfactual estimate about the solution's users, not a change in the firm's own Scope 1 or 2.</p>"
         "<p><b>Remember:</b> avoided = estimate against a world without the solution.</p>",
    hjelp=hjelp3(
        "The WBCSD definition of avoided emissions shown by DNB.",
        "The definition compares two scenarios over the full life cycle. One of them is a reference scenario.",
        "<p>Ask whether a comparison with a hypothetical world can be a measurement of the firm's own output.</p>",
    ),
)

statisk(
    "gst-d05", tema=G, type="tolkning",
    hjelp=hjelp3(
        "The WBCSD definition of avoided emissions on DNB's slide.",
        "The definition compares full life-cycle emissions in two scenarios: one where a solution is used and a "
        "reference scenario, the most likely alternative without it.",
        "<p>Ask whether the scenario measures emissions or a difference between two worlds.</p>",
    ),
    q="<p>A bank's client makes heat pumps. It estimates the difference in life-cycle emissions between buildings "
      "using its heat pumps and the most likely alternative without them. This estimate is:</p>",
    alternativer=[
        R("Avoided emissions"),
        F("Scope 3 emissions", "Scope 3 counts emissions in the value chain. The estimate is a difference against an alternative, not an emissions total."),
        F("A carbon offset", "An offset is a credit bought to compensate for one's own emissions. Nothing is bought here."),
        F("An emission allowance", "An allowance is a permit to emit under an emissions trading system."),
    ],
    kort="<p><b>Avoided emissions.</b> A solution scenario compared with a reference scenario without the solution, "
         "over the full life cycle.</p>",
    full="<p>DNB showed the WBCSD definition: the estimated difference in full life-cycle greenhouse gas emissions "
         "between a scenario where a solution is used and a reference scenario where it is not. The heat pump maker "
         "compares buildings with its product against the most likely alternative. Banks use such figures when they "
         "assess transition and green financing, which is why the estimate's reference scenario must be "
         "credible.</p><p><b>Remember:</b> avoided emissions = solution against reference scenario.</p>",
)

# Begrep: DNB ESG risk assessment
statisk(
    "gst-d06", tema=G, type="tolkning",
    hjelp=hjelp3(
        "Two of the four subjects in DNB's ESG risk assessment of its customers.",
        "Goal achievement asks to what degree the client delivers on its ESG targets, compared with peers. Action "
        "plans asks which ESG-related plans exist and whether there is knowledge and capacity to deliver on them.",
        "<p>Ask which subject looks at results and which looks at plans.</p>",
    ),
    q="<p>Which statement correctly distinguishes “goal achievement” from “action plans” in DNB's ESG risk "
      "assessment?</p>",
    alternativer=[
        R("Goal achievement checks delivery on targets; action plans check plans and capacity"),
        F("Goal achievement checks plans and capacity; action plans check delivery", "This swaps the two subjects."),
        F("Goal achievement checks controversies; action plans check legal compliance", "Controversies belong to responsible business conduct and laws to compliance."),
        F("Goal achievement compares with peers; action plans compare with the law", "Peers are part of goal achievement, but action plans are not about the law. That is compliance."),
    ],
    kort="<p><b>Goal achievement checks delivery on ESG targets against peers; action plans check whether plans "
         "exist and can be delivered.</b></p>",
    full="<p>DNB assesses each customer's inherent ESG risks and how well they are mitigated under four subjects. "
         "Goal achievement: to what degree is the client delivering on its ESG targets, compared with peers and best "
         "practice? Action plans: what ESG-related plans exist? Is there knowledge and capacity to deliver? "
         "Responsible business conduct: controversies and ESG work. Compliance: laws now and preparedness for coming "
         "rules.</p><p><b>Remember:</b> goals = results, plans = ability to deliver.</p>",
)

# Begrep: climate risk as a finance issue
statisk(
    "gst-k28", tema=G, type="fakta",
    hjelp=hjelp3(
        "The World Economic Forum's ranking of global risks over two and ten years, shown by DNB.",
        "The two lists differ. Environmental risks lead the ten-year list. The two-year list is led by risks of "
        "another category.",
        "<p>Ask which kind of risk dominates the short horizon.</p>",
    ),
    q="<p>In the WEF Global Risks Report 2026, the top risk over two years is:</p>",
    alternativer=[
        R("Geoeconomic confrontation"),
        F("Extreme weather events", "Extreme weather tops the ten-year list. Over two years it is number 4."),
        F("Biodiversity loss and ecosystem collapse", "This is number 2 over ten years, not the two-year top risk."),
        F("Cyber insecurity", "Cyber insecurity is on both lists, but not at the top."),
    ],
    kort="<p><b>Geoeconomic confrontation.</b> Over ten years, extreme weather events take first place.</p>",
    full="<p>DNB showed the WEF ranking by severity. Two years: geoeconomic confrontation, misinformation and "
         "disinformation, societal polarization, then extreme weather events. Ten years: extreme weather events, "
         "biodiversity loss and ecosystem collapse, critical change to Earth systems. PwC made the same point: the "
         "WEF identifies climate change as the biggest risk over a ten-year timeframe. Environmental risks grow as "
         "the horizon lengthens.</p><p><b>Remember:</b> short horizon = geopolitics; long horizon = climate.</p>",
)

statisk(
    "gst-k29", tema=G, type="begrep",
    hjelp=hjelp3(
        "PwC's slide «Climate change has already happened» and its list of climate myths to bust.",
        "PwC stated facts about physical climate risk on the left of the slide and listed beliefs it called myths on "
        "the right. The myths all play the risk down.",
        "<p>Rule out the statements that describe the risk as real and already present.</p>",
    ),
    q="<p>Which of these did PwC list as a climate myth to bust?</p>",
    alternativer=[
        R("Financial impact on business will be immaterial"),
        F("Exposure can arise through supply chains", "This is a fact on PwC's slide: exposure can arise through own operations, supply chains and customer markets."),
        F("Physical impacts will deteriorate exponentially", "This is a fact on PwC's slide: deterioration will be exponential rather than linear."),
        F("Clients already face business disruption", "This is a fact on PwC's slide: clients are experiencing significant business disruption already."),
    ],
    kort="<p><b>«Financial impact on business will be immaterial».</b> PwC called it a myth: the impacts will hit both "
         "the balance sheet and the P&amp;L.</p>",
    full="<p>PwC: the climate has already changed, impacts will deteriorate for decades and this is «a today issue, "
         "not 2050». Its myths to bust included «It is ages away, I think I heard 2050», «It will happen somewhere "
         "else», «Technology will solve the problem before it becomes too serious» and «Financial impact on business will be immaterial». Many "
         "businesses wrongly treat climate change as a medium-term risk.</p><p><b>Remember:</b> PwC: climate risk is "
         "financial and it is now.</p>",
)

# ===========================================================================
# GJEST: Heidelberg Materials
# ===========================================================================

# Begrep: Brevik CCS and Longship
statisk(
    "gst-k30", tema=G, type="fakta",
    hjelp=hjelp3(
        "The capacity of the Brevik CCS facility at Heidelberg Materials' cement plant.",
        "Brevik captures 400,000 tonnes of CO<sub>2</sub> a year, half of the plant's emissions. Capture needs "
        "energy. The slide names what that energy comes from and what limits the share.",
        "<p>Look for the energy source the facility recovers from the kiln and the compressor.</p>",
    ),
    q="<p>Brevik CCS captures about half of the plant's CO<sub>2</sub>. According to Heidelberg Materials, the share "
      "is limited by:</p>",
    alternativer=[
        R("Available waste heat"),
        F("Storage capacity in the North Sea", "Storage is at Northern Lights in the North Sea. The slide does not name it as the limit."),
        F("State funding for operation", "The state supports installation and 10 years of operation. The slide does not call this the limit."),
        F("Demand for evoZero cement", "evoZero is the product CCS makes possible, not the limit on capture."),
    ],
    kort="<p><b>Available waste heat.</b> The slide: capturing 50% of the plant's CO<sub>2</sub> emissions, limited "
         "by available waste heat.</p>",
    full="<p>Brevik CCS captures 400,000 tonnes of CO<sub>2</sub> a year (55 tonnes an hour), 50% of the plant's "
         "emissions. Capture runs on 46 MW of recovered waste heat: about 30 MW from the cement kiln and 16 MW from "
         "the CO<sub>2</sub> compressor. The CO<sub>2</sub> goes through Longship to Øygarden and on to storage in "
         "the North Sea.</p><p><b>Remember:</b> Brevik = half the CO<sub>2</sub>, limited by waste heat.</p>",
)

# Begrep: cement and concrete footprint
statisk(
    "gst-k31", tema=G, type="fakta",
    hjelp=hjelp3(
        "Why concrete matters for global emissions, from the Heidelberg Materials lecture.",
        "Heidelberg compared global production of materials such as copper, glass, timber, cement and concrete in "
        "million tonnes. One of them is in a class of its own.",
        "<p>Remember that cement is only one ingredient of another material on the chart.</p>",
    ),
    q="<p>According to Heidelberg Materials, the world's most produced material, by far, is:</p>",
    alternativer=[
        R("Concrete"),
        F("Cement", "Cement is on the chart, but it is only about 14% of concrete, which is produced in far larger volumes."),
        F("Iron", "Iron is on the chart, far below concrete."),
        F("Timber", "Timber is on the chart, far below concrete."),
    ],
    kort="<p><b>Concrete.</b> The slide: «Concrete is, by far, the most produced material in the world».</p>",
    full="<p>Heidelberg showed global production in million tonnes for copper, aluminium, glass, asphalt, lime, iron, "
         "ceramics, timber, cement and concrete. Concrete is far ahead. Cement is about 14% of concrete by weight but "
         "about 91% of its CO<sub>2</sub>. Huge volumes and a carbon-heavy binder help explain why the cement industry "
         "is about 8% of global emissions.</p><p><b>Remember:</b> concrete = most produced; cement = its CO<sub>2</sub> "
         "source.</p>",
)

# ===========================================================================
# ARTIKLER: Starks (2023)
# ===========================================================================

# Begrep: value versus values
statisk(
    "art-d01", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Starks' value and values motivations for divestment.",
        "Starks sorts divestment by why it happens. A value investor worries about financial risk. A values investor "
        "does not want to supply capital to or profit from harmful firms, or wants to force change.",
        "<p>Ask whether the reason given in the scenario is about risk and return or about beliefs.</p>",
    ),
    q="<p>A pension fund cuts its holdings of coal miners because it expects tighter regulation to leave their "
      "assets stranded. In Starks (2023), this divestment reflects:</p>",
    alternativer=[
        R("A value motivation"),
        F("A values motivation", "Values divestment comes from not wanting to supply capital to or profit from such firms. The reason here is financial."),
        F("A desire for noncomplicity", "Noncomplicity is a values reason: not wanting to be associated with the firm. The fund cites risk."),
        F("Impact investing", "Impact investors have an intentional focus on environmental and social outcomes. The fund is managing its own risk."),
    ],
    kort="<p><b>A value motivation.</b> Starks: a value investor may worry that an investment is too risky, «with "
         "the potential for the assets to become stranded».</p>",
    full="<p>Starks stresses that the same act can have different motives. A value investor divests because of "
         "financial implications such as stranded assets. A sovereign wealth fund may divest to diversify away from "
         "its source of funds. A values investor divests because it will not provide capital to or profit from "
         "firms that contribute to climate change, or to force them to change. Classify by the reason, not by the "
         "act.</p><p><b>Remember:</b> stranded-asset risk = value.</p>",
)

# Begrep: Starks' spectrum of approaches
janei(
    "art-j05", tema=A,
    q="<p>In Starks (2023), is negative screening the primary investment focus of SRI strategies?</p>",
    ja=True,
    felle="<p>Starks: SRI investors mainly intend to avoid supporting companies that do not reflect their values, so "
          "removing them from portfolios is the primary focus.</p>",
    kort="<p><b>Yes.</b> SRI investors want to avoid companies that do not reflect their values, so negative "
         "screening is their primary focus.</p>",
    full="<p>In Starks' spectrum (figure 1), impact investors focus intentionally on environmental and social "
         "outcomes. SRI investors mainly want to avoid supporting companies that do not reflect their values: "
         "«negative screening, therefore serves as the primary investment focus of SRI strategies». ESG investors "
         "may use positive screening or integration. Traditional investors look at risk and return alone. Starks "
         "adds that value investors can also use negative screens.</p><p><b>Remember:</b> SRI = avoid = negative "
         "screening.</p>",
    hjelp=hjelp3(
        "The SRI position in Starks' spectrum of investment approaches.",
        "Starks describes each approach by its main intent. For SRI investors the intent is to avoid companies that "
        "do not reflect their values.",
        "<p>Ask which tool follows from wanting to avoid companies.</p>",
    ),
)

# Begrep: processes versus outcomes
statisk(
    "art-k15", tema=A, type="fakta",
    hjelp=hjelp3(
        "Whom ESG rating services are designed for, according to Starks.",
        "Starks separates investors interested in firms' business processes from investors interested in the "
        "outcomes of those processes for the environment and communities.",
        "<p>Ask which of the two the rating services mainly examine.</p>",
    ),
    q="<p>According to Starks (2023), most ESG rating services are designed for investors interested in firms':</p>",
    alternativer=[
        R("Risk management processes"),
        F("Environmental outcomes", "Outcomes interest values investors most. Starks says the ratings mainly examine firm risks."),
        F("Impact on local communities", "Effects on communities are outcomes, the focus of values investors."),
        F("Contribution to the SDGs", "SDG adherence is an outcome that values investors often want."),
    ],
    kort="<p><b>Risk management processes.</b> The rating services primarily examine firm risks associated with ESG "
         "activities, which is what value investors want.</p>",
    full="<p>Starks: value investors who use ESG factors to understand firm risk are most interested in business "
         "processes, particularly risk management. «These are the investors for which most ESG rating services are "
         "designed». Values investors care about outcomes, impact investors in particular: the effects of "
         "firms' decisions on the environment and communities, often measured against the SDGs.</p>"
         "<p><b>Remember:</b> ratings measure processes, for value investors.</p>",
)

statisk(
    "art-d02", tema=A, type="tolkning",
    hjelp=hjelp3(
        "Processes against outcomes in Starks' section on firm outcomes.",
        "Starks links each investor group to what it looks at in a firm: business processes such as risk "
        "management, or the effects of the firm's decisions on the environment and communities.",
        "<p>Check each statement for a swap, or for a claim Starks contradicts elsewhere.</p>",
    ),
    q="<p>In Starks (2023), which statement correctly distinguishes value investors from values investors when they "
      "assess firms?</p>",
    alternativer=[
        R("Value investors focus on processes; values investors on outcomes"),
        F("Value investors focus on outcomes; values investors on processes", "This swaps the two groups."),
        F("Value investors screen negatively; values investors integrate ESG", "Starks names negative screening as the primary tool of SRI, a values approach. Integration is a value strategy."),
        F("Value investors avoid engagement; values investors engage", "Starks says both groups engage management, value investors to lower risk or raise returns."),
    ],
    kort="<p><b>Value investors focus on processes; values investors on outcomes.</b> That is why ratings, which "
         "measure processes, suit value investors.</p>",
    full="<p>Starks: many investors, particularly value investors, are most interested in business processes such "
         "as risk management. Other investors, particularly values investors, are most interested in the effects "
         "of firms' decisions on the environment and communities, for example negative externalities. Impact "
         "investors are values investors focused on outcomes. Both groups may engage management, but for different "
         "reasons.</p><p><b>Remember:</b> value = processes; values = outcomes.</p>",
)

# Begrep: climate risk in Starks
statisk(
    "art-k16", tema=A, type="fakta",
    hjelp=hjelp3(
        "Why climate risk is hard for investors to handle, according to Starks.",
        "Starks, citing Krueger, Sautner and Starks, gives one main reason why climate risk is difficult to assess. "
        "From that follow the problems with pricing and hedging it.",
        "<p>Ask what investors would need from firms to assess the risk.</p>",
    ),
    q="<p>Starks (2023) says climate risk is difficult to assess primarily because of:</p>",
    alternativer=[
        R("Insufficient disclosure"),
        F("Its diversifiable nature", "Starks says the opposite: climate risk is systematic."),
        F("Low regulatory attention", "Starks says climate risk is a major focus for policymakers, so regulatory risk can be significant."),
        F("Low investor interest", "Starks documents growing investor interest in ESG and climate risk."),
    ],
    kort="<p><b>Insufficient disclosure.</b> Starks: climate risk is difficult to assess, «primarily due to "
         "insufficient disclosure».</p>",
    full="<p>Starks: climate risk is difficult to assess, primarily due to insufficient disclosure. It is therefore "
         "difficult to price and to hedge, because it is systematic and suitable hedging instruments are hard to "
         "find. Since policymakers and activists focus on it, regulatory and reputational risks can be "
         "significant.</p>"
         "<p><b>Remember:</b> too little disclosure; systematic, so hard to hedge.</p>",
)

statisk(
    "art-k17", tema=A, type="begrep",
    hjelp=hjelp3(
        "The types of climate risk Starks lists where she calls for more research.",
        "Starks lists physical, transitional and reputational climate risks. She names four kinds of risk inside one "
        "of these groups.",
        "<p>Ask which group comes from the move to a low-carbon economy rather than from the weather.</p>",
    ),
    q="<p>Starks (2023) lists policy, regulatory, liability and technological risks as types of:</p>",
    alternativer=[
        R("Transitional climate risk"),
        F("Physical climate risk", "Physical risk comes from the climate itself, such as floods and heat."),
        F("Reputational climate risk", "Starks lists reputational risk as its own type, next to physical and transitional."),
        F("Governance risk", "Starks notes climate risk can be a governance risk through oversight, but this list is not that."),
    ],
    kort="<p><b>Transitional climate risk.</b> Starks: «physical, transitional [policy, regulatory, liability, "
         "technological], reputational».</p>",
    full="<p>Starks asks for more research on investors' and managers' views of different types of climate risk: "
         "physical, transitional (policy, regulatory, liability, technological) and reputational, along with "
         "differences in time horizons and between risk and uncertainty. Transition risks come from the shift to a "
         "low-carbon economy; physical risks from the changing climate itself.</p><p><b>Remember:</b> policy, regulation, liability, technology = transition.</p>",
)

# Begrep: E, S and G as separate issues
janei(
    "art-j06", tema=A,
    q="<p>Does Starks (2023) suggest it may be preferable to treat E, S and G as separate risk factors or preference "
      "points?</p>",
    ja=True,
    felle="<p>Starks asks whether there is a reason to keep the aggregate ESG term and suggests considering the parts "
          "separately.</p>",
    kort="<p><b>Yes.</b> From both a value and a values perspective, Starks says it may be preferable to consider E, "
         "S and G as separate risk factors or preference points.</p>",
    full="<p>In «The Framing of the ESG Issues» Starks asks whether it makes sense to treat ESG as one consolidated "
         "issue. Investor preferences are unlikely to link the issues, companies do not treat them equally and the "
         "term arose from a report from a meeting requested by Kofi Annan. Many investors look at single components such as "
         "carbon footprint or governance quality instead of a combined score.</p><p><b>Remember:</b> Starks: unbundle "
         "E, S and G.</p>",
    hjelp=hjelp3(
        "Starks' discussion of whether to keep the aggregate term «ESG».",
        "Starks notes that preferences, company behaviour and scores differ across E, S and G.",
        "<p>Ask what follows from that for one combined score.</p>",
    ),
)

# ===========================================================================
# ARTIKLER: Hart og Zingales (2017)
# ===========================================================================

# Begrep: shareholder welfare versus market value
statisk(
    "art-d04", tema=A, type="tolkning",
    hjelp=hjelp3(
        "The paper models a vote on a clean or a dirty technology. Ask what the shareholders care about.",
        "Hart and Zingales follow Friedman in letting the firm serve its shareholders. They break with him on what "
        "shareholders want: money and also ethical and social concerns.",
        "<p>Ask whose interests the firm serves in their paper and what those interests include.</p>",
    ),
    q="<p>Shareholders vote for a clean technology that lowers profit. Why should the firm follow the vote "
      "according to Hart and Zingales (2017)?</p>",
    alternativer=[
        R("Shareholder welfare includes more than money"),
        F("Managers should balance stakeholder interests", "This is stakeholder theory, not Hart and Zingales. In their paper other groups count only through what shareholders care about."),
        F("Clean technology always raises market value", "The scenario says profit falls. Their point is that shareholders may accept that."),
        F("Workers and customers set corporate policy", "They propose that shareholders vote on corporate policy."),
    ],
    kort="<p><b>Shareholder welfare includes more than money.</b> Their shareholders are prosocial, so a vote "
         "for the clean technology can raise their welfare even when market value falls.</p>",
    full="<p>Hart and Zingales follow Friedman in taking shareholder welfare as the objective. But the ultimate "
         "shareholders are ordinary people who care about money and about ethical and social concerns, so "
         "shareholder welfare is wider than market value. That is not stakeholder theory: workers, customers and "
         "others do not get their own weight. Their interests count only to the extent that shareholders care about "
         "them. Lecture 4 sets the two side by side.</p><p><b>Remember:</b> H&amp;Z = shareholder primacy with "
         "prosocial shareholders.</p>",
)

statisk(
    "art-k18", tema=A, type="begrep",
    hjelp=hjelp3(
        "How Hart and Zingales model a prosocial shareholder.",
        "They separate decision payoffs from final payoffs. A shareholder puts weight on social damage in some "
        "decisions but not in others. There is no warm glow afterwards.",
        "<p>Ask why the same shareholder may vote for clean yet hold shares in a dirty firm.</p>",
    ),
    q="<p>In Hart and Zingales (2017), a prosocial shareholder puts weight on social damage only when he:</p>",
    alternativer=[
        R("Feels responsible for the decision"),
        F("Holds shares in the firm", "He will hold shares in a dirty firm at full price if he had no role in the decision."),
        F("Is directly harmed by the damage", "In the model the damage falls on people outside the firm, not on the shareholders."),
        F("Gets a warm glow from avoiding it", "They assume there is no warm glow and no cold glow in the final payoff."),
    ],
    kort="<p><b>Feels responsible for the decision.</b> He weighs the damage when he votes, since he acts as if "
         "pivotal, but not when he just holds shares or tenders.</p>",
    full="<p>Hart and Zingales assume each person puts some weight on doing the socially efficient thing, «but only "
         "if he feels responsible for the action in question». So a prosocial investor may vote for clean, yet hold "
         "tobacco shares he had no say in. The damage enters the decision payoff, not the final payoff. Morgan and "
         "Tumlinson instead treat damage as a public bad in everyone's utility. The responsibility assumption is "
         "what produces amoral drift in tender offers.</p><p><b>Remember:</b> no responsibility, no weight on "
         "damage.</p>",
)

# Begrep: amoral drift
statisk(
    "art-d03", tema=A, type="tolkning",
    hjelp=hjelp3(
        "The market for corporate control in Hart and Zingales' model.",
        "In a tender offer each small shareholder is very unlikely to be pivotal, so he barely feels responsible "
        "for the outcome. Hart and Zingales give the resulting push a name.",
        "<p>Ask which term in their paper describes takeovers pushing clean firms towards dirty ones.</p>",
    ),
    q="<p>A board plans a clean policy. A bidder who cares only about money offers more than the clean share price "
      "and plans to switch to dirty. Prosocial shareholders tender anyway. Hart and Zingales (2017) call this:</p>",
    alternativer=[
        R("Amoral drift"),
        F("Greenwashing", "Greenwashing is about false sustainability claims. Here no claim is made; the policy changes."),
        F("Moral hazard", "Moral hazard is hidden action after a contract. Hart and Zingales use another term for this push."),
        F("Warm glow giving", "Warm glow is pleasure from giving. Hart and Zingales assume there is none in their model."),
    ],
    kort="<p><b>Amoral drift.</b> The market for corporate control pushes a board that wants clean into dirty.</p>",
    full="<p>A bidder offers a price above the clean value and plans to go dirty. Each shareholder is small, so the "
         "chance that his tender decides the bid is negligible and he barely feels responsible. Tendering becomes a "
         "dominant strategy even for prosocial shareholders, though a majority would have voted against. Hart and "
         "Zingales call this «amoral drift». Poison pills and voting reduce it today.</p><p><b>Remember:</b> "
         "takeover + no pivotality = amoral drift.</p>",
)

janei(
    "art-j08", tema=A,
    q="<p>Do Hart and Zingales (2017) predict that prosocial bidders will take over dirty firms and turn them "
      "clean?</p>",
    ja=False,
    felle="<p>They show an asymmetry: bidders turn clean firms dirty, but not the other way round.</p>",
    kort="<p><b>No.</b> A prosocial bidder must pay the dirty price, then makes a loss by going clean. He feels no "
         "warm glow. So the bid does not happen.</p>",
    full="<p>Hart and Zingales argue there is an important asymmetry. Removing an externality has a collective action "
         "problem: each prosocial person prefers someone else to pay. And a bidder who buys a dirty firm at the "
         "dirty price and switches to clean ends up with the lower clean profit, a loss, with no warm glow to make "
         "up for it. Baron (2007) reached the opposite result.</p><p><b>Remember:</b> takeovers go clean to dirty, not "
         "dirty to clean.</p>",
    hjelp=hjelp3(
        "The asymmetry in takeovers in Hart and Zingales' model.",
        "A bidder must offer at least the current market price. After the takeover he feels responsible for the "
        "choice, but in his final payoff there is no warm glow.",
        "<p>Compare what the bidder pays with what a clean firm earns.</p>",
    ),
)

# Begrep: shareholder voting
statisk(
    "art-k19", tema=A, type="begrep",
    hjelp=hjelp3(
        "Activist investors against hostile bidders in Hart and Zingales.",
        "Many see activists as a close substitute for hostile takeovers. Hart and Zingales point to a difference in "
        "how each gets its way, which matters for amoral drift.",
        "<p>Ask what an activist with a toehold needs from other shareholders.</p>",
    ),
    q="<p>Hart and Zingales (2017) argue activist investors, unlike hostile bidders, do not cause amoral drift because "
      "activists:</p>",
    alternativer=[
        R("Rely on other shareholders' votes"),
        F("Care more about social damage", "Activists are often hedge funds. The difference lies in the mechanism, not their preferences."),
        F("Pay above the clean share price", "Paying a premium is what the hostile bidder does in the amoral drift story."),
        F("Are bound by ERISA rules", "ERISA governs private pension funds' fiduciary duty, not activist campaigns."),
    ],
    kort="<p><b>Rely on other shareholders' votes.</b> Voting lets shareholders reject welfare-reducing decisions, "
         "even when they are wealth-maximizing.</p>",
    full="<p>An activist buys a toehold and challenges management through a vote on directors. He needs other "
         "shareholders to vote with him. A voter acts as if pivotal and feels responsible, so a majority that "
         "favours clean can stop a switch to dirty. One qualification: institutions may support a dirty switch if "
         "they think their fiduciary duty is to maximize value. Hart and Zingales argue it is to maximize "
         "welfare.</p><p><b>Remember:</b> votes protect clean firms; tender offers do not.</p>",
)

# Begrep: when Friedman is right
janei(
    "art-j07", tema=A,
    q="<p>Do Hart and Zingales (2017) treat Walmart's sale of high-capacity magazines as a separable activity?</p>",
    ja=False,
    felle="<p>Walmart is their example of an inseparable activity. Charity is their example of a separable one.</p>",
    kort="<p><b>No.</b> Profit and damage come from the same sale, so paying out the profit for gun control may be "
         "less efficient than not selling.</p>",
    full="<p>Friedman: let companies make money and let individuals and governments deal with externalities. Hart "
         "and Zingales accept this when the activity is separable, as with corporate charity: the firm can pay out "
         "the money and let each shareholder give. Walmart is the counterexample. If shareholders care about mass "
         "killings, transferring profit to them to spend on gun control may not be as efficient as banning the "
         "sales in the first place.</p><p><b>Remember:</b> charity = separable; Walmart = inseparable.</p>",
    hjelp=hjelp3(
        "Separable against inseparable activities in Hart and Zingales.",
        "An activity is separable when shareholders can undo the damage themselves with the money the firm pays out.",
        "<p>Ask whether gun control paid for by dividends undoes the damage as well as not selling.</p>",
    ),
)

# Begrep: invest and engage
statisk(
    "art-k20", tema=A, type="begrep",
    hjelp=hjelp3(
        "Hart and Zingales on what divestment by prosocial investors does.",
        "They argue divestment cannot move prices for long, since other investors buy the cheap stock. And if it did "
        "move prices, it would change who owns the stock.",
        "<p>Ask who is attracted when the price of a controversial stock falls.</p>",
    ),
    q="<p>Hart and Zingales (2017) argue that if divestment did lower prices, controversial stocks would move "
      "into the hands of:</p>",
    alternativer=[
        R("The least prosocial investors"),
        F("Index funds", "Index funds come up in their argument that investors cannot avoid companies' choices, not here."),
        F("Impact investors", "Impact investing is Starks' term. Hart and Zingales say the buyers would be those who care least."),
        F("Sovereign wealth funds", "Hart and Zingales do not name these as the buyers."),
    ],
    kort="<p><b>The least prosocial investors</b>, «who will maximize the negative externality».</p>",
    full="<p>Hart and Zingales: if prosocial investors divest and the price falls, non-socially concerned investors "
         "flock to the higher yield and push the price back, unless prosocial wealth vastly exceeds selfish wealth. "
         "If divestment did move prices, it would move controversial stocks to the least prosocial investors, who "
         "will maximize the negative externality. So divestment is at best ineffective and at worst "
         "counterproductive.</p><p><b>Remember:</b> divest and the least caring owner takes over.</p>",
)

statisk(
    "art-k21", tema=A, type="fakta",
    hjelp=hjelp3(
        "The alternative to divestment that Hart and Zingales propose.",
        "They argue divestment is at best ineffective and at worst counterproductive. Their alternative keeps the "
        "prosocial investor as an owner and needs moral issues to be put to a vote.",
        "<p>The answer is the title of their section 4.2.</p>",
    ),
    q="<p>Instead of divesting, Hart and Zingales (2017) recommend that prosocial investors:</p>",
    alternativer=[
        R("Invest and engage"),
        F("Tilt their portfolios", "Tilting is the approach Edmans, Levit and Schneemeier favour, as cited by Starks."),
        F("Buy green bonds instead", "Green bonds are not their recommendation."),
        F("Lobby for stricter regulation", "They are not sanguine about the political process; they want action at the corporate level."),
    ],
    kort="<p><b>Invest and engage.</b> But this works only if moral issues are regularly put to a shareholders' "
         "vote.</p>",
    full="<p>Hart and Zingales call «invest and engage» potentially much more successful than divestment. Prosocial "
         "investors stay owners and vote on moral issues. The obstacle is the US proxy access rules, which make it "
         "hard to put such issues to a vote. That is also why engaged index funds, voting against the sale of "
         "assault weapons for example, have not emerged.</p><p><b>Remember:</b> H&amp;Z: invest and engage, not "
         "divest.</p>",
)

# Begrep: asset managers' fiduciary duty
statisk(
    "art-k22", tema=A, type="fakta",
    hjelp=hjelp3(
        "How asset managers should learn their investors' preferences, in Hart and Zingales.",
        "Hart and Zingales say the solution depends on the type of institutional investor. Members of a mandatory "
        "plan cannot leave; members of an open fund can.",
        "<p>Ask what members who cannot leave the fund can still do.</p>",
    ),
    q="<p>For mandatory retirement plans, Hart and Zingales (2017) see which solution as the only viable one?</p>",
    alternativer=[
        R("Voting at the fund level"),
        F("Investors voting with their feet", "That is their solution for funds outside mandatory plans, where investors can switch."),
        F("Following ERISA's purely financial duty", "They argue that ignoring all but financial considerations leads to amoral drift."),
        F("Letting asset managers set ESG goals", "They warn this risks managers imposing their own preferences on investors."),
    ],
    kort="<p><b>Voting at the fund level.</b> Without a vote, managers either ignore investors' non-money preferences "
         "or impose their own.</p>",
    full="<p>Hart and Zingales see two opposite risks: allowing other considerations can turn asset managers into "
         "unaccountable political decision makers, while preventing them leads to amoral drift. For mandatory "
         "plans such as the California Public Employees Retirement fund, voting at the fund level is the only viable solution. In open funds, investors can "
         "vote with their feet if funds offer alternative approaches.</p><p><b>Remember:</b> mandatory plan = fund-level "
         "vote; open fund = exit.</p>",
)

statisk(
    "art-d05", tema=A, type="tolkning",
    hjelp=hjelp3(
        "The two US rules on fiduciary duty that Hart and Zingales compare.",
        "ERISA defines the fiduciary duty of private pension funds in financial terms. UPMIFA guides nonprofit and "
        "charitable institutions and gives more discretion.",
        "<p>Check each statement for a swap between the two rules.</p>",
    ),
    q="<p>Which statement correctly distinguishes UPMIFA from ERISA, as Hart and Zingales (2017) describe them?</p>",
    alternativer=[
        R("UPMIFA lets fiduciaries consider an institution's charitable purposes"),
        F("ERISA lets fiduciaries weigh members' social preferences", "ERISA requires acting solely in the interest of participants, generally expressed in financial terms."),
        F("UPMIFA governs the duty of private pension funds", "Private pension funds fall under ERISA. UPMIFA is for nonprofit and charitable organizations."),
        F("ERISA has been adopted by 49 US states", "That describes UPMIFA. ERISA is the 1974 act for private pension funds."),
    ],
    kort="<p><b>UPMIFA lets fiduciaries consider an institution's charitable purposes</b>, while ERISA's duty is "
         "generally expressed in financial terms.</p>",
    full="<p>ERISA (1974) defines private pension funds' fiduciary duty: act solely in the interest of participants "
         "and beneficiaries, for the exclusive purpose of providing benefits, which is generally read financially. "
         "UPMIFA, adopted in 49 states, lets the fiduciary of a nonprofit or charitable fund consider its charitable "
         "purposes. This ambiguity drives the debate on whether asset managers may weigh ESG.</p>"
         "<p><b>Remember:</b> ERISA = financial duty; UPMIFA = more discretion.</p>",
)
