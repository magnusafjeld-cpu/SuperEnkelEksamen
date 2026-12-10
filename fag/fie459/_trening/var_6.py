# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 6: nye formuleringer av begrepene i bank (forelesning 11)
   og forsikring (forelesning 12), så Flyt kan spørre om et begrep på en ny måte.

     <prefiks>vjNN  ja/nei (stil 1)
     <prefiks>vkNN  kort flervalg (stil 2)
     <prefiks>vdNN  del III-stil (stil 3): kort scenario eller skille mellom nære begreper
   Begrepet hvert spørsmål tester står i _begrep_var6.json, nye begreper i _deler_var6.json.
   Kilder: k11.html, k12.html, foilteksten og Panopto-tekstingen til forelesning 11 og 12.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9."""
from trening_lib import *  # noqa: F401,F403

# ============================================================== bank
B = "bank"

# ---- EBA Pillar 3 and green asset ratio
janei(
    "bnk-vj01", tema=B,
    q="<p>Does Pillar 3 ask banks to disclose exposures to chronic and acute climate events by sector and geography?</p>",
    ja=True,
    felle="<p>Physical risk is one of the Pillar 3 blocks: exposures to chronic and acute climate events, by sector and geography.</p>",
    kort="<p><b>Yes.</b> That is the physical risk disclosure, next to the transition risk disclosure.</p>",
    full="<p>The EBA's implementing technical standards on Pillar 3 make listed banks disclose ESG risks in their own "
         "exposures. Transition risk covers fossil fuel exposures and real estate by energy performance. Physical risk "
         "covers exposures to chronic and acute climate events by sector and geography. Then come mitigating actions, "
         "the green asset ratio and qualitative disclosures.</p>"
         "<p><b>Remember:</b> Pillar 3 asks for both transition and physical risk.</p>",
    hjelp=hjelp3("This is about the risk disclosures banks make under Pillar 3.",
                 "Pillar 3 splits climate risk disclosures into two kinds of risk.",
                 "<p>Ask which kind of climate risk covers chronic and acute events.</p>"),
)

janei(
    "bnk-vj02", tema=B,
    q="<p>Are the EBA's Pillar 3 ESG disclosures aimed mainly at non-financial companies?</p>",
    ja=False,
    felle="<p>Pillar 3 is prudential disclosure by banks. Listed banks report the ESG risks in their own exposures.</p>",
    kort="<p><b>No.</b> Pillar 3 is the banks' own prudential disclosure of ESG risk.</p>",
    full="<p>EU sustainable finance regulation rests on four pillars: the taxonomy, SFDR, CSRD and the EBA's standards on "
         "Pillar 3. The last is the one written for banks: listed banks disclose transition and physical risk, "
         "mitigating actions, the green asset ratio and qualitative information. CSRD is the reporting rule for "
         "companies in general.</p>"
         "<p><b>Remember:</b> Pillar 3 is bank disclosure; CSRD is company reporting.</p>",
    hjelp=hjelp3("This is about who reports under Pillar 3.",
                 "The European Banking Authority sets prudential rules for one kind of institution.",
                 "<p>Ask which institutions the EBA supervises.</p>"),
)

statisk(
    "bnk-vk01", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the metrics in the Pillar 3 ESG disclosures.",
        "The green asset ratio covers large NFRD corporates and retail. A second ratio extends the same idea to firms outside the NFRD.",
        "<p>Ask which item is a ratio of aligned financing and not a risk disclosure.</p>",
    ),
    q="<p>Which Pillar 3 metric extends the green asset ratio to corporates that fall outside the NFRD?</p>",
    alternativer=[
        R("Banking book taxonomy alignment ratio"),
        F("Mitigating actions disclosure", "This shows financing that supports clients' transition without meeting taxonomy criteria."),
        F("Transition risk disclosure", "This shows exposures to fossil fuel firms and real estate by energy performance."),
        F("Return on assets", "This is a profitability measure, not a disclosure metric."),
    ],
    kort="<p><b>Banking book taxonomy alignment ratio (BTAR).</b> It does for non-NFRD corporates what the GAR does for NFRD corporates.</p>",
    full="<p>The green asset ratio (GAR) is the share of a bank's exposures to large NFRD corporates and retail that "
         "finances taxonomy-aligned activities. Many borrowers are smaller firms outside the NFRD, so the GAR misses "
         "them. The banking book taxonomy alignment ratio (BTAR) extends the measure to those corporates.</p>"
         "<p><b>Remember:</b> GAR for NFRD firms and retail, BTAR adds the rest.</p>",
)

statisk(
    "bnk-vk02", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the four pillars of EU sustainable finance regulation for banks.",
        "Three pillars are general EU rules on classification, investor disclosure and company reporting. The fourth is the banks' own Pillar 3.",
        "<p>Ask which rule is written for a different kind of financial institution.</p>",
    ),
    q="<p>Which of these is not one of the four pillars of EU sustainable finance regulation for banks?</p>",
    alternativer=[
        R("Solvency II"),
        F("The EU taxonomy", "The taxonomy is one of the four pillars."),
        F("The SFDR", "The SFDR is one of the four pillars."),
        F("The CSRD", "The CSRD is one of the four pillars."),
    ],
    kort="<p><b>Solvency II.</b> It is the EU insurance directive. The fourth bank pillar is the EBA's Pillar 3.</p>",
    full="<p>Sia Partners sums up EU sustainable finance regulation for banks in four pillars: the taxonomy (what counts "
         "as sustainable), SFDR (disclosure by financial market participants), CSRD (corporate reporting) and the "
         "EBA's implementing standards on Pillar 3 (banks' prudential ESG disclosures). Solvency II and the IDD are "
         "the insurance counterparts.</p>"
         "<p><b>Remember:</b> taxonomy, SFDR, CSRD and Pillar 3 for banks; Solvency II is for insurers.</p>",
)

statisk(
    "bnk-vk03", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the blocks of the Pillar 3 ESG disclosures.",
        "Pillar 3 has risk disclosures of two kinds, mitigating actions, the green asset ratio and qualitative disclosures.",
        "<p>Ask whether fossil fuel loans and energy-poor buildings are hit by the climate itself or by the shift to a low-carbon economy.</p>",
    ),
    q="<p>In Pillar 3, a bank's exposures to fossil fuel firms and to buildings by energy performance show its:</p>",
    alternativer=[
        R("Transition risk"),
        F("Physical risk", "Physical risk is exposure to chronic and acute climate events, by sector and geography."),
        F("Green asset ratio", "The GAR measures taxonomy-aligned financing, not exposure to fossil fuels."),
        F("Mitigating actions", "These are loans that support clients' transition without meeting taxonomy criteria."),
    ],
    kort="<p><b>Transition risk.</b> Fossil fuel firms and energy-poor buildings lose value as the economy decarbonises.</p>",
    full="<p>Pillar 3 splits climate risk in two. Transition risk comes from the shift to a low-carbon economy: exposures "
         "to fossil fuel companies and real estate by the energy performance of the collateral. Physical risk comes from "
         "the climate itself: exposures to chronic and acute events by sector and geography.</p>"
         "<p><b>Remember:</b> fossil fuels and energy labels are transition risk; floods and heat are physical risk.</p>",
)

# ---- Equator Principles
janei(
    "bnk-vj03", tema=B,
    q="<p>Do the Equator Principles commit a bank to align its whole strategy with the SDGs and the Paris Agreement?</p>",
    ja=False,
    felle="<p>Strategy alignment is the first of the UN Principles for Responsible Banking. The Equator Principles deal with environmental and social risk in projects.</p>",
    kort="<p><b>No.</b> The Equator Principles are a benchmark for managing environmental and social risk in projects.</p>",
    full="<p>The Equator Principles cover the project cycle: review and categorisation, assessment, standards, management "
         "systems, stakeholder engagement, grievance mechanism, independent review, covenants, monitoring and "
         "reporting. Aligning the whole bank with the SDGs and the Paris Agreement belongs to the UN Principles for "
         "Responsible Banking.</p>"
         "<p><b>Remember:</b> Equator works project by project; the PRB work on the whole bank.</p>",
    hjelp=hjelp3("This is about the scope of the Equator Principles.",
                 "Two voluntary bank frameworks differ in what they cover: single financed projects or the bank's overall strategy.",
                 "<p>Ask which of the two frameworks the question describes.</p>"),
)

statisk(
    "bnk-vk04", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about what kind of rule the Equator Principles are.",
        "Bank rules come as voluntary benchmarks and principles or as mandatory regulation and capital requirements.",
        "<p>Ask whether a bank must follow them by law and what they cover.</p>",
    ),
    q="<p>The Equator Principles are best described as:</p>",
    alternativer=[
        R("A voluntary industry benchmark for project risk"),
        F("An EU disclosure regulation for listed banks", "That is Pillar 3, which is mandatory."),
        F("A Basel capital requirement", "Basel sets how much capital a bank must hold."),
        F("A UN framework for a bank's whole strategy", "That describes the UN Principles for Responsible Banking."),
    ],
    kort="<p><b>A voluntary industry benchmark for project risk.</b> Banks adopt them for environmental and social risk in projects.</p>",
    full="<p>The Equator Principles are “a financial industry benchmark for determining, assessing and managing "
         "environmental and social risk in projects”. Banks adopt them voluntarily: 116 financial institutions in 37 "
         "countries had done so by March 2021. They are not law and they do not set capital. The UN Principles for "
         "Responsible Banking are also voluntary but cover the whole bank.</p>"
         "<p><b>Remember:</b> voluntary, industry-made, project by project.</p>",
)

statisk(
    "bnk-vk05", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the ten Equator Principles.",
        "They follow a financed project from review and assessment through standards, engagement and covenants to monitoring and reporting.",
        "<p>Ask which item belongs to the steps a UN framework for the whole bank asks signatories to follow.</p>",
    ),
    q="<p>Which of these is not one of the Equator Principles?</p>",
    alternativer=[
        R("Target setting"),
        F("Covenants", "Covenants are one of the ten Equator Principles."),
        F("Independent review", "Independent review is one of the ten Equator Principles."),
        F("Stakeholder engagement", "Stakeholder engagement is one of the ten Equator Principles."),
    ],
    kort="<p><b>Target setting.</b> It is a step under the UN Principles for Responsible Banking, not an Equator Principle.</p>",
    full="<p>The ten Equator Principles: review and categorisation; environmental and social assessment; applicable "
         "standards; management system and action plan; stakeholder engagement; grievance mechanism; independent "
         "review; covenants; independent monitoring and reporting; reporting and transparency. Impact analysis, target "
         "setting and reporting are the three steps for signatories of the UN Principles for Responsible Banking.</p>"
         "<p><b>Remember:</b> Equator follows one project; target setting is for the whole bank.</p>",
)

statisk(
    "bnk-vk06", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the order of the Equator Principles.",
        "The principles follow a project from the first look at its risks to reporting after the loan.",
        "<p>Ask what a bank must do before it can assess, set terms or monitor.</p>",
    ),
    q="<p>Which Equator Principle comes first when a bank assesses a project?</p>",
    alternativer=[
        R("Review and categorisation"),
        F("Independent monitoring and reporting", "Monitoring follows after the loan is made."),
        F("Covenants", "Covenants go into the loan once the risks are known."),
        F("Grievance mechanism", "This gives affected communities a channel while the project runs."),
    ],
    kort="<p><b>Review and categorisation.</b> The bank first sorts the project by the size of its environmental and social risk.</p>",
    full="<p>Principle 1 is review and categorisation: the bank sorts the project by how large its environmental and "
         "social risks and impacts are. The category decides how deep the assessment in principle 2 must go. "
         "Covenants, independent monitoring and reporting come later in the project cycle.</p>"
         "<p><b>Remember:</b> categorise first, then assess, then set covenants and monitor.</p>",
)

# ---- GABV values-based banks
janei(
    "bnk-vj04", tema=B,
    q="<p>In the GABV data, did values-based banks fund a larger share of their assets with deposits than global banks?</p>",
    ja=True,
    felle="<p>Deposits funded 81.7% of values-based banks' assets in 2015 against 52.2% for global banks.</p>",
    kort="<p><b>Yes.</b> 81.7% against 52.2% of assets in 2015.</p>",
    full="<p>The Global Alliance for Banking on Values (GABV 2016) data, cited in Schoenmaker and Schramade (2019), "
         "compare values-based banks with global systemically important banks. Values-based banks lend more of their "
         "balance sheet to the real economy and fund it with deposits rather than trading liabilities and market "
         "debt. That simple model is one reason their returns vary less.</p>"
         "<p><b>Remember:</b> values-based banks: more loans, more deposits.</p>",
    hjelp=hjelp3("This is about the balance sheets in the GABV comparison.",
                 "Values-based banks run a simple model: take deposits, lend to the real economy.",
                 "<p>Ask which funding source fits that model.</p>"),
)

statisk(
    "bnk-vk07", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about where the GABV banks sit on the sustainable finance ladder.",
        "The lower rungs of the ladder manage risk for a financial return. The top rung starts from social and environmental value.",
        "<p>Ask what such banks put first when they decide whom to lend to.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's typology, banks in the Global Alliance for Banking on Values sit at:</p>",
    alternativer=[
        R("SF 3.0"),
        F("SF 1.0", "SF 1.0 is exclusion, a risk-based approach."),
        F("SF 2.0", "SF 2.0 is ESG integration, also risk-based."),
        F("Finance as usual", "Finance as usual ignores social and environmental value."),
    ],
    kort="<p><b>SF 3.0.</b> They lend to create social and environmental value and need only enough return to stay viable.</p>",
    full="<p>The GABV gathers values-based banks such as Triodos. They practise value-based banking: lending to create "
         "social and environmental value, with a financial return just high enough to stay viable. That is SF 3.0. "
         "Exclusion (SF 1.0) and ESG integration (SF 2.0) are risk-based, the approach most banks use today.</p>"
         "<p><b>Remember:</b> values-based banks are SF 3.0.</p>",
)

statisk(
    "bnk-vk08", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about the benchmark in the GABV comparison.",
        "The values-based banks are compared with the large banks whose failure would shake the whole system.",
        "<p>Ask which group of banks regulators label by their importance to the financial system.</p>",
    ),
    q="<p>In the GABV comparison, values-based banks are set against:</p>",
    alternativer=[
        R("Global systemically important banks"),
        F("Microfinance institutions", "Microfinance is part of value-based banking, not the benchmark."),
        F("Norwegian savings banks", "These appear in the Østergaard, Schindele and Vale study."),
        F("Central banks", "Central banks do not lend to firms and households."),
    ],
    kort="<p><b>Global systemically important banks.</b> The benchmark is the largest banks in the world.</p>",
    full="<p>The GABV (2016) table, cited in Schoenmaker and Schramade (2019), sets values-based banks against global "
         "systemically important banks for 2006 to 2015. Values-based banks have more loans and deposits relative to "
         "assets, a higher return on assets, a similar return on equity and a much lower standard deviation of "
         "return on equity.</p>"
         "<p><b>Remember:</b> values-based banks against the global giants.</p>",
)

statisk(
    "bnk-vd01", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about why ROA is the better measure in the GABV comparison.",
        "Return on equity is return on assets scaled up by leverage. More borrowing lifts ROE without the assets earning more.",
        "<p>Ask which measure is not inflated by borrowing.</p>",
    ),
    q="<p>Bank X has a higher return on equity than Bank Y but borrows far more relative to its equity. Which measure gives the fairer comparison of underlying profitability?</p>",
    alternativer=[
        R("Return on assets"),
        F("Return on equity", "ROE rises with leverage, so it flatters the bank that borrows more."),
        F("Deposits to assets", "This is a funding ratio, not a profitability measure."),
        F("Loans to assets", "This shows how much the bank lends, not how profitable it is."),
    ],
    kort="<p><b>Return on assets.</b> ROE depends on financial leverage, so it flatters the bank that borrows more.</p>",
    full="<p>This is the point made about the GABV data. Global banks have a slightly higher ROE (8.7% against 8.3%), "
         "but values-based banks have less leverage, a higher ROA (0.65% against 0.53%) and a far lower standard "
         "deviation of ROE. Since ROE depends on leverage, ROA is the measure to look at.</p>"
         "<p><b>Remember:</b> compare ROA; ROE is pushed up by leverage.</p>",
)

# ---- UN Principles for Responsible Banking
janei(
    "bnk-vj05", tema=B,
    q="<p>Are the UN Principles for Responsible Banking a binding regulation for banks?</p>",
    ja=False,
    felle="<p>They are voluntary principles from UNEP FI. Banks choose to sign them.</p>",
    kort="<p><b>No.</b> They are voluntary principles that banks sign, like the PRI for investors.</p>",
    full="<p>The UN Principles for Responsible Banking were launched by UNEP FI in 2019. Banks join as signatories: the "
         "number has grown from 132 founding signatories to more than 200. Binding EU rules for banks are things like "
         "the taxonomy, SFDR, CSRD and Pillar 3. The PRB sit on the voluntary side, with the Equator Principles.</p>"
         "<p><b>Remember:</b> PRB and Equator are voluntary; Pillar 3 is mandatory.</p>",
    hjelp=hjelp3("This is about what kind of rule the PRB are.",
                 "Sustainability rules for banks are either voluntary principles with signatories or mandatory regulation.",
                 "<p>Ask whether banks sign up or are required by law.</p>"),
)

statisk(
    "bnk-vk09", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the six UN Principles for Responsible Banking.",
        "The six run from alignment and impact over clients, stakeholders and governance to transparency.",
        "<p>Ask which item is a term written into a single project loan.</p>",
    ),
    q="<p>Which of these is not one of the UN Principles for Responsible Banking?</p>",
    alternativer=[
        R("Covenants"),
        F("Clients and customers", "This is one of the six principles."),
        F("Stakeholders", "This is one of the six principles."),
        F("Transparency and accountability", "This is one of the six principles."),
    ],
    kort="<p><b>Covenants.</b> Covenants are one of the Equator Principles for project finance.</p>",
    full="<p>The six PRB principles: alignment, impact and target setting, clients and customers, stakeholders, "
         "governance and culture, transparency and accountability. Covenants are loan terms. They are one of the ten "
         "Equator Principles, which work project by project.</p>"
         "<p><b>Remember:</b> six PRB principles for the whole bank; covenants are Equator.</p>",
)

statisk(
    "bnk-vd02", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about two voluntary frameworks for banks.",
        "One is a benchmark for environmental and social risk in financed projects. The other is six UN principles for the bank as a whole.",
        "<p>For each framework, ask what level it works at: one project or the whole bank.</p>",
    ),
    q="<p>Which statement correctly distinguishes the Equator Principles from the UN Principles for Responsible Banking?</p>",
    alternativer=[
        R("Equator manages risk in projects; the PRB steer the whole bank"),
        F("Equator is EU law; the PRB are voluntary", "Both are voluntary."),
        F("Equator covers lending; the PRB cover insurance", "The insurance counterpart is the Principles for Sustainable Insurance."),
        F("Equator sets capital buffers; the PRB set disclosure rules", "Neither sets capital. That is Basel."),
    ],
    kort="<p><b>Equator manages risk in projects; the PRB steer the whole bank.</b> Both are voluntary.</p>",
    full="<p>The Equator Principles are an industry benchmark for environmental and social risk in projects, from review "
         "and categorisation to monitoring. The UN Principles for Responsible Banking ask the whole bank to align "
         "with the SDGs and the Paris Agreement, analyse its impact, set targets and report. Both are voluntary.</p>"
         "<p><b>Remember:</b> Equator is project level, PRB is bank level.</p>",
)

# ---- Weber (2010)
janei(
    "bnk-vj06", tema=B,
    q="<p>Does Weber's (2010) finding suggest that sustainability risks were not yet fully reflected in credit assessments?</p>",
    ja=True,
    felle="<p>If those risks had been fully reflected, adding sustainability criteria could not have improved the predictions.</p>",
    kort="<p><b>Yes.</b> The criteria improved the predictions, so the risks were not already in the ratings.</p>",
    full="<p>Weber (2010) finds that sustainability criteria help predict a debtor's financial performance and improve "
         "the predictive validity of the credit rating process. One might expect banks to price all relevant risks "
         "already. The finding says they did not: sustainability risks carried information the ratings were missing.</p>"
         "<p><b>Remember:</b> better predictions mean the risks were not fully priced.</p>",
    hjelp=hjelp3("This is about what Weber's result implies.",
                 "New information can only improve a forecast if the forecast did not already contain it.",
                 "<p>Ask what it means that the criteria made the ratings better.</p>"),
)

statisk(
    "bnk-vk11", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about where Weber's study fits in the bank typology.",
        "One approach prices ESG into credit decisions. The other lends to create social and environmental value.",
        "<p>Ask what Weber studies: the pricing of credit or the creation of impact.</p>",
    ),
    q="<p>Weber (2010) is evidence for which approach to sustainability in bank lending?</p>",
    alternativer=[
        R("Risk-based banking"),
        F("Value-based banking", "Value-based banks lend to create impact; Weber studies how well ratings predict repayment."),
        F("Impact lending", "Impact lending is SF 3.0, the value-based side."),
        F("Microfinance", "Microfinance is value-based lending to the poor."),
    ],
    kort="<p><b>Risk-based banking.</b> Weber studies sustainability criteria in credit risk management.</p>",
    full="<p>Weber's (2010) paper is about incorporating sustainability criteria into credit risk management. That is "
         "risk-based banking: sustainability enters the credit rating and so the risk premium. The finding is that "
         "it makes the ratings better at predicting repayment. Value-based banking (impact lending, microfinance) "
         "starts from the value the loan creates.</p>"
         "<p><b>Remember:</b> Weber is about better credit risk, so risk-based.</p>",
)

statisk(
    "bnk-vd03", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the logic behind Weber's (2010) finding.",
        "Adding information improves a forecast only if the forecast did not contain it already.",
        "<p>Ask what new criteria can add if the ratings already price everything they capture.</p>",
    ),
    q="<p>Suppose sustainability risks were already fully priced into a bank's credit ratings. What would adding sustainability criteria to the rating model then achieve?</p>",
    alternativer=[
        R("Little extra predictive power"),
        F("Higher margins for weak ESG borrowers", "If the risk is already priced, margins already reflect it. The new criteria change nothing."),
        F("Worse predictions than before", "Repeating known information does not make a forecast worse."),
        F("A switch to value-based banking", "The bank would still be pricing risk, which is risk-based."),
    ],
    kort="<p><b>Little extra predictive power.</b> Weber found the opposite, which suggests the risks were not fully priced.</p>",
    full="<p>If the ratings already contained all sustainability risk, the new criteria would repeat known information "
         "and the predictions would hardly improve. Weber (2010) finds that they do improve: sustainability criteria "
         "help predict a debtor's financial performance. So the risks were not fully priced before.</p>"
         "<p><b>Remember:</b> only missing information can improve a prediction.</p>",
)

# ---- bank business model
statisk(
    "bnk-vk12", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the income side of a bank's P&amp;L.",
        "Income is interest income plus fee-based income from capital market work. Interest paid, loan losses and expenses are costs.",
        "<p>Ask which item is neither interest nor a cost.</p>",
    ),
    q="<p>Which of these is fee-based income for a bank?</p>",
    alternativer=[
        R("Underwriting a share issue"),
        F("Interest on mortgages", "This is interest income, the spread business."),
        F("Interest paid on deposits", "This is a cost in the P&amp;L."),
        F("Loan losses", "This is a cost in the P&amp;L."),
    ],
    kort="<p><b>Underwriting a share issue.</b> Fees come from capital market work such as underwriting and securities transactions.</p>",
    full="<p>A bank's P&amp;L: interest income plus fee-based income, minus interest paid, loan losses and expenses. The "
         "traditional bank earns mainly on the spread between lending and deposit rates. Fee income comes from "
         "capital market transactions such as underwriting and securities trading. For investment banks fees matter "
         "more than the spread.</p>"
         "<p><b>Remember:</b> spread from loans and deposits, fees from capital market work.</p>",
)

# ---- bank monitoring role
janei(
    "bnk-vj07", tema=B,
    q="<p>Is analysing sector-wide sustainability trends part of a bank's monitoring role?</p>",
    ja=True,
    felle="<p>Besides screening, monitoring and verification, banks can analyse sector-wide sustainability trends and uncover best practices.</p>",
    kort="<p><b>Yes.</b> Banks see many firms in a sector, so they can spot trends and best practice.</p>",
    full="<p>The monitoring role of banks has several parts: screening before the loan against adverse selection, "
         "monitoring during the project against moral hazard, reducing information asymmetries and costly state "
         "verification. Because a bank lends to many firms in a sector, it can also analyse sector-wide "
         "sustainability trends and uncover best practices.</p>"
         "<p><b>Remember:</b> a bank sees the whole sector, not just one borrower.</p>",
    hjelp=hjelp3("This is about the parts of a bank's monitoring role.",
                 "Banks reduce information asymmetries. They also see many borrowers in the same industry.",
                 "<p>Ask what a lender to a whole sector can learn that a single investor cannot.</p>"),
)

janei(
    "bnk-vj08", tema=B,
    q="<p>Is moral hazard in lending a problem that arises before the loan contract is signed?</p>",
    ja=False,
    felle="<p>Moral hazard is opportunistic behaviour during the project, after the loan is granted. The problem before the contract is adverse selection.</p>",
    kort="<p><b>No.</b> Moral hazard arises after the loan is granted, while the borrower runs the project.</p>",
    full="<p>Each part of the monitoring role has its own timing. Adverse selection is hidden information before the "
         "contract, so banks screen applicants ex ante. Moral hazard is opportunistic behaviour of the borrower during "
         "the project, so banks monitor after the loan is granted. In corporate finance terms it shows up as asset "
         "substitution or underinvestment when leverage is high.</p>"
         "<p><b>Remember:</b> adverse selection before, moral hazard after.</p>",
    hjelp=hjelp3("This is about the timing of the two information problems in lending.",
                 "One problem is hidden information before the deal, the other hidden action after it.",
                 "<p>Ask whether moral hazard is about who the borrower is or what the borrower does with the money.</p>"),
)

statisk(
    "bnk-vk13", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the information problem behind the used-car example.",
        "Only the seller knows the car's quality. Buyers pay an average price, so the best cars leave the market.",
        "<p>Ask whether the hidden information exists before or after the deal.</p>",
    ),
    q="<p>Akerlof's market for lemons is the classic illustration of:</p>",
    alternativer=[
        R("Adverse selection"),
        F("Moral hazard", "Moral hazard is hidden action after the contract is signed."),
        F("Costly state verification", "This is the cost of auditing a borrower who fails to pay."),
        F("Credit risk", "Credit risk is the counterparty's default risk, not an information problem."),
    ],
    kort="<p><b>Adverse selection.</b> Hidden quality before the deal drives the good cars, or borrowers, out.</p>",
    full="<p>In Akerlof's used-car market only sellers know the quality. Buyers offer an average price, owners of good "
         "cars withdraw, the price falls again and the market can fail. In lending, the firms that most want a loan "
         "may be the weakest. Banks screen applicants before lending to sort the lemons from the good borrowers.</p>"
         "<p><b>Remember:</b> lemons means adverse selection, before the contract.</p>",
)

statisk(
    "bnk-vk14", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about what goes wrong without screening.",
        "If a lender cannot tell good from bad borrowers, it charges an average rate. That rate is too high for the good ones.",
        "<p>Ask who stays in the market at an average price.</p>",
    ),
    q="<p>If banks could not screen loan applicants, who would tend to dominate the pool of borrowers?</p>",
    alternativer=[
        R("Borrowers with the weakest prospects"),
        F("Large listed companies", "They can raise money by selling shares, so they need bank loans least."),
        F("Borrowers with the best projects", "Good borrowers are the first to drop out at an average price."),
        F("Households with large savings", "They have the least need to borrow."),
    ],
    kort="<p><b>Borrowers with the weakest prospects.</b> That is adverse selection, the lemons problem in lending.</p>",
    full="<p>Without screening the bank must charge every applicant the same rate. Good borrowers find it too expensive "
         "or already have funds, so the pool tilts towards firms with poor growth prospects and individuals with a bad "
         "credit history. The bank raises its rate and the pool gets worse still. Screening breaks the spiral.</p>"
         "<p><b>Remember:</b> no screening, more lemons.</p>",
)

statisk(
    "bnk-vd04", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about what a bank guards against after the loan is granted.",
        "One information problem arises before the loan, another while the borrower uses the money.",
        "<p>Ask when the bank's checks take place and what the borrower could do in that period.</p>",
    ),
    q="<p>After lending to a construction firm, a bank reviews its quarterly accounts and limits further borrowing through covenants. Which problem is the bank mainly guarding against?</p>",
    alternativer=[
        R("Moral hazard"),
        F("Adverse selection", "Adverse selection arises before the loan is granted."),
        F("Liquidity risk", "Liquidity risk is depositors withdrawing their money."),
        F("Costly state verification", "This is the cost of auditing a borrower who has already failed to pay."),
    ],
    kort="<p><b>Moral hazard.</b> Monitoring during the loan stops the borrower from acting opportunistically.</p>",
    full="<p>Once the loan is granted, the borrower may take on riskier projects or neglect the business at the "
         "lender's expense: moral hazard. With high leverage this can show up as asset substitution or "
         "underinvestment. Banks monitor during the project and use covenants to limit it. Screening before the loan "
         "is the defence against adverse selection.</p>"
         "<p><b>Remember:</b> monitoring after the loan targets moral hazard.</p>",
)

# ---- bank risk types
janei(
    "bnk-vj09", tema=B,
    q="<p>Is a run by depositors on a bank mainly an operational risk?</p>",
    ja=False,
    felle="<p>Depositors withdrawing their money is liquidity risk. Operational risk covers failures such as cyber attacks.</p>",
    kort="<p><b>No.</b> A bank run is liquidity risk: depositors withdraw faster than the bank can pay.</p>",
    full="<p>Banks face macroeconomic and market risk, credit risk, liquidity risk, operational, reputational and "
         "political risk. A bank run is liquidity risk: the bank lends long and funds itself with deposits that can be "
         "withdrawn at short notice. Operational risk is about failures in the bank's own processes and systems, such "
         "as cyber attacks.</p>"
         "<p><b>Remember:</b> withdrawals are liquidity risk; system failures are operational risk.</p>",
    hjelp=hjelp3("This is about which risk type a bank run belongs to.",
                 "Banks fund long-term loans with short-term deposits.",
                 "<p>Ask what the bank runs out of when depositors queue up.</p>"),
)

statisk(
    "bnk-vk15", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the risk types a bank faces.",
        "The list covers macro and market, credit, liquidity, operational, reputational and political risk.",
        "<p>Ask whether the loss starts with a borrower, the depositors, the state or the bank's own systems.</p>",
    ),
    q="<p>For a bank, a cyber attack that leaks client data is mainly:</p>",
    alternativer=[
        R("Operational risk"),
        F("Credit risk", "Credit risk is a borrower failing to repay."),
        F("Liquidity risk", "Liquidity risk is depositors withdrawing their money."),
        F("Political risk", "Political risk comes from governments and policy changes."),
    ],
    kort="<p><b>Operational risk.</b> A failure in the bank's own systems, such as a cyber attack.</p>",
    full="<p>Operational risk is the risk of loss from failures in the bank's own processes and systems. With AI and "
         "cyber attacks it is growing: a hack that leaks client data can hit both the P&amp;L and the bank's "
         "reputation. Data security is also on SASB's list of material issues for commercial banks.</p>"
         "<p><b>Remember:</b> the bank's own systems fail, so operational risk.</p>",
)

statisk(
    "bnk-vk16", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the risk types a bank faces.",
        "One risk type covers the interest rate environment, inflation, competition and the equity market.",
        "<p>Ask whether the cause lies with one borrower or with the whole economy.</p>",
    ),
    q="<p>A rise in central bank rates that squeezes a bank's lending spread is an example of:</p>",
    alternativer=[
        R("Macroeconomic and market risk"),
        F("Operational risk", "Operational risk is failure in the bank's own systems."),
        F("Reputational risk", "Reputational risk is damage to the bank's standing."),
        F("Credit risk", "Credit risk is a borrower failing to repay."),
    ],
    kort="<p><b>Macroeconomic and market risk.</b> The interest rate environment, inflation and competition fall here.</p>",
    full="<p>Macroeconomic and market risk covers the interest rate environment, inflation, competition and the equity "
         "market. When the central bank raises its rate, commercial banks must adjust their deposit and lending rates. "
         "The spread they earn can then shrink. Competition for deposits works the same way.</p>"
         "<p><b>Remember:</b> rates, inflation and competition are macro and market risk.</p>",
)

statisk(
    "bnk-vd05", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the risk types a bank faces.",
        "Credit risk starts with a borrower, liquidity risk with depositors, political risk with governments, reputational risk with how the public sees the bank.",
        "<p>Ask where the damage starts in this story.</p>",
    ),
    q="<p>Activists target a bank for financing a pipeline. The story spreads in the media and clients start to question the bank's values. For the bank, this is mainly:</p>",
    alternativer=[
        R("Reputational risk"),
        F("Credit risk", "Credit risk would be the pipeline company failing to repay."),
        F("Liquidity risk", "Nobody is withdrawing deposits yet."),
        F("Political risk", "No government action is involved."),
    ],
    kort="<p><b>Reputational risk.</b> The damage is to how clients and the public see the bank.</p>",
    full="<p>A bank's financing choices can hurt its standing with clients, employees and the public even if every loan "
         "is repaid. That is reputational risk. It can later feed into other risks, for example if clients move their "
         "money. Because a bank's ESG issues sit in its clients' activities, controversial clients are a typical "
         "source.</p>"
         "<p><b>Remember:</b> damage to standing is reputational risk, even with no default.</p>",
)

# ---- green loans vs sustainability-linked loans
statisk(
    "bnk-vk17", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the labels for sustainable loans.",
        "Some labels tie what the money is used for. One label ties the loan's price to the borrower's performance.",
        "<p>Ask whether the money or the price is tied here.</p>",
    ),
    q="<p>A firm borrows for general purposes. Its margin falls if it meets agreed emission targets. This is a:</p>",
    alternativer=[
        R("Sustainability-linked loan"),
        F("Green loan", "A green loan earmarks the proceeds for green projects."),
        F("Social loan", "A social loan earmarks the proceeds for social projects."),
        F("Microfinance loan", "Microfinance lends small amounts to low-income borrowers."),
    ],
    kort="<p><b>Sustainability-linked loan.</b> The money is free; the interest rate follows the targets.</p>",
    full="<p>Green and social loans are use-of-proceeds loans: the money is tracked and allocated to eligible projects. "
         "A sustainability-linked loan works the other way round. The money can go to general corporate purposes, "
         "but the interest rate is linked to the borrower's ESG score or sustainability KPIs. Meet the targets and "
         "the margin falls; miss them and it rises.</p>"
         "<p><b>Remember:</b> green ties the money, linked ties the price.</p>",
)

statisk(
    "bnk-vk18", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about why a firm might take a sustainability-linked loan.",
        "Labelled bonds and loans tell the market something about the issuer or borrower.",
        "<p>Ask what the market may read into a firm's decision to tie its loan to targets.</p>",
    ),
    q="<p>Beyond the price terms, taking a sustainability-linked loan can benefit a firm by:</p>",
    alternativer=[
        R("Signalling commitment to its targets"),
        F("Removing the need for collateral", "The label does not change the bank's collateral demands."),
        F("Exempting it from CSRD reporting", "Reporting duties follow from law, not from loan labels."),
        F("Lowering its default risk to zero", "No loan removes default risk."),
    ],
    kort="<p><b>Signalling commitment to its targets.</b> Like labelled bonds, labelled loans can signal that a firm is serious.</p>",
    full="<p>Sustainable loans work much like the labelled bonds. Green bonds and sustainability-linked bonds can signal "
         "that the issuer takes sustainability seriously. The same holds for loans: a firm that ties its interest "
         "rate to targets shows the market it is willing to pay if it falls short.</p>"
         "<p><b>Remember:</b> labelled loans, like labelled bonds, can signal.</p>",
)

statisk(
    "bnk-vd06", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about choosing between sustainable loan labels.",
        "A green loan ties the use of proceeds. A sustainability-linked loan ties the price to performance targets and leaves the money free.",
        "<p>Ask what the company wants the money for and what it can promise.</p>",
    ),
    q="<p>An oil company has credible targets to cut its emissions intensity. It wants bank financing for its general operations, not for one project. Which loan fits best?</p>",
    alternativer=[
        R("A sustainability-linked loan, as proceeds need not be earmarked"),
        F("A green loan, as its margin follows the ESG score", "A green loan ties the use of proceeds; its price need not follow performance."),
        F("A green loan, as oil firms qualify by sector", "No firm qualifies by sector. Green loans fund eligible projects."),
        F("No sustainable loan, as oil firms are excluded", "The labels do not exclude sectors. An SLL can go to an oil company with credible targets."),
    ],
    kort="<p><b>A sustainability-linked loan.</b> The money can fund general operations; the price follows the targets.</p>",
    full="<p>The label tells you what is tied, not how green the borrower is. A green loan earmarks proceeds for green "
         "projects, so it does not fit general operations. A sustainability-linked loan leaves the money free and "
         "ties the interest rate to KPIs. That suits a high-emitting firm with credible targets.</p>"
         "<p><b>Remember:</b> general purposes plus targets means sustainability-linked.</p>",
)

# ---- indirect material issues of banks
statisk(
    "bnk-vk19", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about SASB's material issues for commercial banks.",
        "The list has data security, access and affordability, product design, business ethics and one governance issue about the financial system.",
        "<p>Ask which issue is about the system as a whole rather than the bank's own clients.</p>",
    ),
    q="<p>Which SASB material issue for commercial banks concerns contagion, where one bank's failure drags others down?</p>",
    alternativer=[
        R("Systemic risk management"),
        F("Business ethics", "Business ethics is about conduct such as collusion and financial crime."),
        F("Data security", "Data security is about protecting client data."),
        F("Product design and lifecycle management", "This is about how products such as loans are designed."),
    ],
    kort="<p><b>Systemic risk management.</b> One bank's failure can set off a domino effect through the system.</p>",
    full="<p>SASB lists data security, access and affordability, product design and lifecycle management, business "
         "ethics and systemic risk management for commercial banks. The last is arguably the most important: crises "
         "have shown that when one bank goes down, others can follow. None of the issues is environmental, because a "
         "bank's environmental issues sit in its loans.</p>"
         "<p><b>Remember:</b> domino effect, so systemic risk management.</p>",
)

statisk(
    "bnk-vk20", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about how financial institutions differ from ordinary companies.",
        "Schoenmaker and Schramade compare focus, stakeholders, freedom and where ESG sits.",
        "<p>Ask where a bank's business shows up: in sales and costs or in assets and liabilities.</p>",
    ),
    q="<p>Compared with an ordinary company, a financial institution's main focus is on its:</p>",
    alternativer=[
        R("Balance sheet"),
        F("Profit and loss account", "That is the focus of an ordinary company."),
        F("Supply chain", "A bank's ESG issues sit in its clients, not a supply chain of inputs."),
        F("Product range", "Products and processes are where an ordinary company's ESG issues sit."),
    ],
    kort="<p><b>Balance sheet.</b> Interest exposure and asset-liability management drive a financial institution.</p>",
    full="<p>Schoenmaker and Schramade (2019) contrast the two. An ordinary company focuses on its P&amp;L, has limited "
         "public interest and no formal limits on its strategy. A financial institution focuses on its balance sheet, "
         "interest exposure and asset-liability management. Everyone is a stakeholder and the rules limit its capital "
         "structure and risk taking. Its ESG issues sit mainly in its clients' activities.</p>"
         "<p><b>Remember:</b> companies run on the P&amp;L, banks on the balance sheet.</p>",
)

statisk(
    "bnk-vd07", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about where a bank's ESG issues sit.",
        "For a financial institution, ESG issues sit primarily in clients' activities, so only indirectly in the bank itself.",
        "<p>Compare the size of the bank's own footprint with that of the activities it finances.</p>",
    ),
    q="<p>A bank halves the energy use of its own offices, while its loan book still funds coal power. Critics say its ESG profile has barely changed. Why?</p>",
    alternativer=[
        R("Its main ESG issues sit in its loans"),
        F("Its coal loans are excluded under SF 1.0", "The bank still funds coal; nothing has been excluded."),
        F("Energy savings matter only for insurers", "Energy savings matter for any firm; for a bank they are just small."),
        F("Its own emissions outweigh its clients'", "The reverse: the clients' activities dominate."),
    ],
    kort="<p><b>Its main ESG issues sit in its loans.</b> A bank's material issues are indirect: credits and investments.</p>",
    full="<p>A bank's own offices are a small part of its footprint. Its big ESG issues sit in its credits and "
         "investments: the firms it lends to and invests in. That is why the SASB list for banks has no environmental "
         "issue. It is also why the bank's indirect material issues matter most.</p>"
         "<p><b>Remember:</b> a bank's footprint is its loan book.</p>",
)

# ---- risk-based vs value-based banking
janei(
    "bnk-vj10", tema=B,
    q="<p>Is microfinance an example of value-based banking?</p>",
    ja=True,
    felle="<p>Impact lending and microfinance are SF 3.0, the value-based approach.</p>",
    kort="<p><b>Yes.</b> Microfinance lends to create social value, which is value-based banking (SF 3.0).</p>",
    full="<p>Schoenmaker and Schramade (2019) map bank loans onto the SF ladder. Exclusion (SF 1.0) and ESG integration "
         "(SF 2.0) are risk-based: sustainability enters credit risk and the risk premium. Impact lending and "
         "microfinance (SF 3.0) are value-based: the bank lends to create social and environmental value and needs "
         "only enough return to stay viable.</p>"
         "<p><b>Remember:</b> impact lending and microfinance are value-based.</p>",
    hjelp=hjelp3("This is about the two approaches to sustainable bank lending.",
                 "Risk-based banking prices ESG into credit risk. Value-based banking lends to create value.",
                 "<p>Ask what microfinance is trying to achieve.</p>"),
)

janei(
    "bnk-vj11", tema=B,
    q="<p>Do most banks today follow a value-based approach to lending?</p>",
    ja=False,
    felle="<p>Most banks still use the risk-based approach. Value-based lending is done mainly by specific institutions.</p>",
    kort="<p><b>No.</b> Most banks are risk-based; value-based lending sits mainly in specialised banks.</p>",
    full="<p>Most banks still use the risk-based approach: they exclude some sectors or integrate ESG into credit risk "
         "and the risk premium. Value-based banking, such as microfinance and impact lending, is done mainly by "
         "specific institutions like Triodos. Some large banks do a little of it, but it is not universal.</p>"
         "<p><b>Remember:</b> most banks are risk-based; value-based is the exception.</p>",
    hjelp=hjelp3("This is about how widespread each approach is.",
                 "Risk-based means exclusion or ESG integration; value-based means impact lending or microfinance.",
                 "<p>Ask which approach a large mainstream bank uses.</p>"),
)

statisk(
    "bnk-vd08", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about placing a lending practice on the SF ladder.",
        "Exclusion is SF 1.0, ESG integration SF 2.0; both are risk-based. Impact lending and microfinance are SF 3.0, value-based.",
        "<p>Ask whether the bank still lends and whether the goal is pricing risk or creating value.</p>",
    ),
    q="<p>A bank finds that borrowers with weak ESG management default more often. It now charges them a higher margin, but still lends to them. Which approach is this?</p>",
    alternativer=[
        R("ESG integration, a risk-based approach"),
        F("Exclusion, a value-based approach", "Exclusion would mean not lending at all. It is also risk-based."),
        F("Impact lending, a value-based approach", "Impact lending aims to create value, not to price risk."),
        F("Microfinance, a risk-based approach", "Microfinance is value-based lending to the poor."),
    ],
    kort="<p><b>ESG integration, a risk-based approach.</b> ESG goes into the risk premium; the bank still lends.</p>",
    full="<p>In risk-based banking, sustainability criteria enter credit risk management and show up in the risk "
         "premium. A bank that still lends but charges more for weak ESG management is integrating ESG (SF 2.0). Had "
         "it refused to lend, it would be exclusion (SF 1.0). Both are risk-based. Value-based banking lends to create "
         "social and environmental value.</p>"
         "<p><b>Remember:</b> higher margin for weak ESG is integration, risk-based.</p>",
)

# ---- social impact of banks
janei(
    "bnk-vj12", tema=B,
    q="<p>Did more bank branches in Indian districts go with better household health, according to Cramer?</p>",
    ja=True,
    felle="<p>Cramer finds that districts with more branches saw households fall ill less often.</p>",
    kort="<p><b>Yes.</b> After a Reserve Bank of India policy added branches, households suffered less illness.</p>",
    full="<p>Cramer uses a 2005 Reserve Bank of India policy that gave some districts more bank branches. Household "
         "employment and access to savings accounts rose. Hospitals used more credit. Six years after the policy, "
         "households were 19 percentage points less likely to suffer a non-chronic illness in a given month. Banks "
         "can have a social impact beyond the loan itself.</p>"
         "<p><b>Remember:</b> more branches, better health.</p>",
    hjelp=hjelp3("This is about a study of bank presence and health.",
                 "The study follows Indian districts that got more bank branches after a policy change.",
                 "<p>Ask which way health outcomes moved.</p>"),
)

janei(
    "bnk-vj13", tema=B,
    q="<p>Did commercial banks in Norway gain the same survival advantage from their local communities as savings banks?</p>",
    ja=False,
    felle="<p>The link holds for savings banks, which are governed by their stakeholders. Commercial banks showed no such effect.</p>",
    kort="<p><b>No.</b> The survival effect was found for savings banks, not for commercial banks.</p>",
    full="<p>Østergaard, Schindele and Vale study Norwegian savings banks after deregulation. Savings banks, governed by "
         "their stakeholders, were more likely to survive in communities with high social capital. Commercial banks "
         "showed no such effect. The local community matters for the bank whose governance is tied to it.</p>"
         "<p><b>Remember:</b> the effect is for savings banks only.</p>",
    hjelp=hjelp3("This is about a Norwegian study of banks and their communities.",
                 "The study compares two kinds of bank with different owners and governance.",
                 "<p>Ask which kind of bank is tied to its local community through its governance.</p>"),
)

statisk(
    "bnk-vk21", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about how bank branches could improve health in Cramer's study.",
        "With a branch nearby, households and hospitals can borrow and save.",
        "<p>Ask what a bank branch actually provides.</p>",
    ),
    q="<p>Cramer links bank branches in India to better health mainly through households':</p>",
    alternativer=[
        R("Access to credit and savings"),
        F("Lower tax payments", "Bank branches do not change tax payments."),
        F("Health clinics run by banks", "Banks provide credit and savings, not clinics."),
        F("Higher deposit rates", "The study is about access to finance, not rates."),
    ],
    kort="<p><b>Access to credit and savings.</b> Households could borrow and save for health needs. Hospitals also used more credit.</p>",
    full="<p>In Cramer's study, more branches raised household employment and access to savings accounts. Hospitals "
         "used more credit. When households need money for health, they can borrow or draw on savings. Six years on, "
         "households fell ill less often. The channel is access to finance.</p>"
         "<p><b>Remember:</b> branches give access to credit and savings, which helps health.</p>",
)

statisk(
    "bnk-vk22", tema=B, type="fakta",
    hjelp=hjelp3(
        "This is about the governance of Norwegian savings banks.",
        "Savings banks are not owned by shareholders in the usual way; their governance reflects the local community.",
        "<p>Ask who has a say in a savings bank.</p>",
    ),
    q="<p>In Østergaard, Schindele and Vale, Norwegian savings banks are governed by their:</p>",
    alternativer=[
        R("Stakeholders"),
        F("Shareholders", "Shareholder governance describes the commercial banks in the study."),
        F("Central bank", "The central bank regulates but does not govern savings banks."),
        F("Bondholders", "Creditors do not govern the bank."),
    ],
    kort="<p><b>Stakeholders.</b> That tie to the community is why local social capital matters for them.</p>",
    full="<p>Østergaard, Schindele and Vale describe Norwegian savings banks as governed by their stakeholders. After "
         "deregulation, they were more likely to survive in communities with high social capital, while commercial "
         "banks showed no such effect. The study links a bank's governance to its social setting.</p>"
         "<p><b>Remember:</b> savings banks are stakeholder-governed.</p>",
)

statisk(
    "bnk-vd09", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about local communities and the survival of Norwegian savings banks.",
        "The study links the survival of stakeholder-governed banks after deregulation to a feature of their community.",
        "<p>Ask which community feature the trust and networks in the question describe.</p>",
    ),
    q="<p>Two Norwegian savings banks face deregulation. One operates where local trust and civic networks are strong, the other where they are weak. Which outcome does the evidence point to?</p>",
    alternativer=[
        R("The first is more likely to survive"),
        F("Survival depends only on bank size", "The study finds a role for the community, not size alone."),
        F("Both convert into commercial banks", "The study is about survival, not conversion."),
        F("The weaker community attracts more deposits", "The study does not find this."),
    ],
    kort="<p><b>The first is more likely to survive.</b> High social capital helped stakeholder-governed savings banks.</p>",
    full="<p>Local trust and civic networks are social capital. Østergaard, Schindele and Vale find that Norwegian "
         "savings banks, governed by their stakeholders, were more likely to survive after deregulation in "
         "communities with high social capital. Commercial banks showed no such effect.</p>"
         "<p><b>Remember:</b> strong social capital, better survival for savings banks.</p>",
)

# ---- sustainability credit score
janei(
    "bnk-vj14", tema=B,
    q="<p>In the sustainability credit score, is weighting the ESG issues into one assessment the first step?</p>",
    ja=False,
    felle="<p>Weighting comes last. The score starts with the industry and ends by combining the issues into a credit assessment.</p>",
    kort="<p><b>No.</b> Weighting into an overall credit assessment is the fourth and last step.</p>",
    full="<p>Schoenmaker and Schramade's sustainability credit score has four steps: (1) analyse the company's industry, "
         "(2) sketch paths for the average company, (3) determine the material ESG issues with the firm's "
         "vulnerabilities and opportunities, (4) weight them and combine them into an overall credit assessment. You "
         "can only weight issues once you know them.</p>"
         "<p><b>Remember:</b> industry, paths, material issues, weighting.</p>",
    hjelp=hjelp3("This is about the order of the sustainability credit score.",
                 "The score moves from the sector to the typical firm to this firm and then to a final number.",
                 "<p>Ask whether you can weight issues before you know them.</p>"),
)

statisk(
    "bnk-vk23", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about the steps of the sustainability credit score.",
        "The steps go from industry to the average company to the firm itself and then to an overall assessment.",
        "<p>Ask in which step the analysis turns to this particular firm.</p>",
    ),
    q="<p>In the sustainability credit score, a firm's vulnerabilities and opportunities are assessed when:</p>",
    alternativer=[
        R("Determining its material ESG issues"),
        F("Analysing its industry", "This is step one, at sector level, before the firm itself."),
        F("Sketching paths for the average company", "Step two looks at the typical firm, not this one."),
        F("Combining scores into a credit assessment", "The last step weights what was found."),
    ],
    kort="<p><b>Determining its material ESG issues.</b> Step three, where the firm's own vulnerabilities and opportunities are set out.</p>",
    full="<p>Step one analyses the industry and its sustainability trends. Step two sketches paths for the average "
         "company: business as usual, sustainable and future sustainable business. Step three turns to the firm: its "
         "material ESG issues, with its vulnerabilities and opportunities. Step four weights them into an overall "
         "credit assessment.</p>"
         "<p><b>Remember:</b> the firm's own vulnerabilities come in step three.</p>",
)

statisk(
    "bnk-vd10", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the order of the sustainability credit score.",
        "Four steps: industry, paths for the average company, the firm's material ESG issues, weighting into one assessment.",
        "<p>Find which steps the bank has done and take the next one.</p>",
    ),
    q="<p>A bank assessing a cement producer studies trends across the cement sector. It then sketches how a typical producer could develop. What comes next?</p>",
    alternativer=[
        R("Determine this producer's material ESG issues"),
        F("Set the loan's interest rate", "Pricing follows the credit assessment, which is not done yet."),
        F("Exclude the sector from lending", "The score assesses firms; it does not exclude sectors."),
        F("Weight the issues into one score", "This is the last step, after the firm's issues are known."),
    ],
    kort="<p><b>Determine this producer's material ESG issues.</b> Industry and average paths are done; step three is the firm.</p>",
    full="<p>The bank has done step one (industry analysis) and step two (paths for the average company). Step three "
         "turns to the producer itself: its material ESG issues, vulnerabilities and opportunities. Only then can step "
         "four weight them into an overall credit assessment.</p>"
         "<p><b>Remember:</b> sector, typical firm, this firm, weighting.</p>",
)

# ---- bank equity and capital requirements (nytt begrep)
janei(
    "bnk-vj15", tema=B,
    q="<p>Can news of heavy loan losses trigger a run on a bank's deposits?</p>",
    ja=True,
    felle="<p>If depositors fear the bank has lost too much, they race to withdraw before the money runs out.</p>",
    kort="<p><b>Yes.</b> Depositors who learn of large losses may rush to withdraw, which can bring the bank down.</p>",
    full="<p>A bank funds long-term loans with deposits that can be withdrawn at short notice. If borrowers default and "
         "depositors hear of it, they may panic and race to withdraw. That bank run drives up liquidity risk and can "
         "make the bank fail. This is why regulators set capital requirements: equity is the cushion that keeps the "
         "bank standing.</p>"
         "<p><b>Remember:</b> loan losses plus panic make a bank run.</p>",
    hjelp=hjelp3("This is about how loan losses and deposits are linked.",
                 "Deposits can be withdrawn at short notice, while loans are long-term.",
                 "<p>Ask what depositors do if they fear the bank cannot pay them back.</p>"),
)

janei(
    "bnk-vj16", tema=B,
    q="<p>Is equity usually the largest source of funding on a bank's balance sheet?</p>",
    ja=False,
    felle="<p>Deposits and debt fund most of a bank. Equity is a thin layer, about 7 to 8% of assets in the GABV data.</p>",
    kort="<p><b>No.</b> Deposits, trading liabilities and debt fund most of it; equity is a thin layer.</p>",
    full="<p>A typical bank's assets are mostly loans and trading assets. They are funded by deposits, trading "
         "liabilities and debt, with a thin layer of equity: 7.3% of assets for global banks and 8.1% for "
         "values-based banks in 2015. Because the layer is thin, regulators watch it closely.</p>"
         "<p><b>Remember:</b> banks run on deposits; equity is the thin cushion.</p>",
    hjelp=hjelp3("This is about how a bank is funded.",
                 "A bank borrows from depositors and markets and lends the money on.",
                 "<p>Ask how much of that money belongs to the owners.</p>"),
)

statisk(
    "bnk-vk24", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about why regulators set capital requirements for banks.",
        "Equity is the owners' money. It takes the first losses before depositors and creditors are hit.",
        "<p>Ask what equity does when loans go bad.</p>",
    ),
    q="<p>Regulators require banks to hold a minimum of equity mainly so that it can:</p>",
    alternativer=[
        R("Absorb losses when borrowers default"),
        F("Fund the bank's green lending", "Capital requirements are about loss absorption, not green lending."),
        F("Replace deposits as funding", "Equity is a thin layer; deposits remain the main funding."),
        F("Raise the bank's lending spread", "The spread is set by lending and deposit rates."),
    ],
    kort="<p><b>Absorb losses when borrowers default.</b> Equity is the cushion that keeps the bank and the system stable.</p>",
    full="<p>When borrowers default, the bank loses assets. If losses exceed its equity, depositors may not get their "
         "money back. Fear of that can start a bank run. Capital requirements make the bank hold enough equity "
         "to absorb such losses. That stabilises the bank and the wider system. Insurers hold equity for the same "
         "reason: to cover unexpected claims.</p>"
         "<p><b>Remember:</b> equity absorbs losses first.</p>",
)

statisk(
    "bnk-vk25", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about what the Basel accords regulate.",
        "Basel I, II and III set prudential rules for banks. The talk of a green asset requirement is a separate debate.",
        "<p>Ask which item is the cushion against losses.</p>",
    ),
    q="<p>The Basel accords mainly set a minimum for a bank's:</p>",
    alternativer=[
        R("Capital"),
        F("Green assets", "A green asset requirement has been discussed, but Basel sets capital."),
        F("Deposits", "Deposits are what customers bring; no minimum applies."),
        F("Fee income", "Fee income is a business choice."),
    ],
    kort="<p><b>Capital.</b> Basel sets how much capital, or equity, a bank must hold.</p>",
    full="<p>The Basel accords (Basel I, II and III) are the requirements on how much capital a bank must keep. Equity is "
         "the cushion against loan losses and runs. There has been debate on whether a green asset ratio should also "
         "be imposed on banks, but the GAR in Pillar 3 is a disclosure, not a Basel minimum.</p>"
         "<p><b>Remember:</b> Basel is about capital.</p>",
)

statisk(
    "bnk-vk26", tema=B, type="begrep",
    hjelp=hjelp3(
        "This is about why a single bank's failure worries regulators.",
        "Banks are linked to each other and to depositors across the economy.",
        "<p>Ask what can happen to other banks when one fails.</p>",
    ),
    q="<p>Why do bank failures worry regulators beyond the single bank that fails?</p>",
    alternativer=[
        R("One failure can spread to other banks"),
        F("Its shareholders lose their equity", "That loss stays within the failed bank itself."),
        F("Its fee income falls", "That is a loss for the failed bank, not for the system."),
        F("Its loan book must be written down", "That happens inside the failed bank."),
    ],
    kort="<p><b>One failure can spread to other banks.</b> The domino effect is why capital rules aim at the whole system.</p>",
    full="<p>Banks are part of society's infrastructure. The global financial crisis showed that if one bank goes down, "
         "others can follow in a domino effect. Capital requirements are meant to make each bank strong enough to "
         "absorb losses and so stabilise the whole system. Systemic risk management is also a SASB material issue for "
         "banks.</p>"
         "<p><b>Remember:</b> one bank's failure can become the system's problem.</p>",
)

statisk(
    "bnk-vd11", tema=B, type="tolkning",
    hjelp=hjelp3(
        "This is about the two main items on the funding side of a bank's balance sheet.",
        "Deposits are the bank's debt to customers. Equity is the owners' stake and the cushion regulators watch.",
        "<p>For each item, ask who owns the money and who loses first.</p>",
    ),
    q="<p>Which statement correctly distinguishes a bank's equity from its customer deposits?</p>",
    alternativer=[
        R("Deposits are owed to customers; equity is the loss buffer"),
        F("Deposits are assets; equity is a liability", "Deposits are liabilities; equity is the owners' claim."),
        F("Both are liabilities repaid on demand", "Only deposits can be withdrawn on demand; equity is the owners' stake."),
        F("Deposits absorb losses first; equity is repaid first", "Reversed: equity takes losses first."),
    ],
    kort="<p><b>Deposits are owed to customers; equity is the loss buffer.</b> The bank must repay deposits; equity takes losses first.</p>",
    full="<p>A deposit is money the bank must repay when the customer asks, so it is a liability. Equity is the owners' "
         "stake. When loans go bad, equity takes the loss first, which protects depositors. That is why regulators set "
         "a minimum. A non-bank firm would put cash in the bank on its asset side; for the bank, the deposit is debt.</p>"
         "<p><b>Remember:</b> deposits are owed, equity absorbs.</p>",
)

# ============================================================== forsikring
I = "forsikring"

# ---- DNB (2017) scenario analysis
statisk(
    "ins-vk01", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about the components of climate-related claims in the Dutch central bank's study.",
        "Climate-related claims on Dutch homeowner's insurance are split into storm, hail and rain. One component stays the same in every estimate.",
        "<p>Ask which components grow in the projections.</p>",
    ),
    q="<p>In the DNB (2017) projections for Dutch homeowner's insurance, the rise in climate-related claims comes from:</p>",
    alternativer=[
        R("Rain and hail"),
        F("Storm damage", "Storm claims stay at 187 in every estimate."),
        F("Earthquakes", "Earthquakes are not a climate-related claim in the study."),
        F("Sea-level rise", "The study splits climate-related claims into storm, hail and rain."),
    ],
    kort="<p><b>Rain and hail.</b> Storm claims stay at EUR 187 million in every estimate.</p>",
    full="<p>In 2016 climate-related claims were EUR 409 million: storm 187, hail 108 and rain 114. DNB, the Dutch "
         "central bank, projects them to 2085 under 1.5 °C and 3.5 °C of warming. They rise in every estimate, up to "
         "945 at the high end for 3.5 °C. The storm component stays at 187, so the increase comes from rain and "
         "hail.</p>"
         "<p><b>Remember:</b> in DNB (2017), rain and hail drive the rise.</p>",
)

statisk(
    "ins-vd01", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about what rising climate claims mean for an insurer's margins.",
        "Premiums pay for claims, other costs and profit. If claims grow and premiums do not, something else must shrink.",
        "<p>Follow the extra claims through the premium income.</p>",
    ),
    q="<p>An insurer projects that climate-related claims on its home policies will rise sharply under 3.5 °C of warming. It keeps premiums unchanged. What follows for the business?</p>",
    alternativer=[
        R("Claims take a larger share of premiums, squeezing margins"),
        F("Claims fall as policyholders adapt to warming", "The projection is that claims rise."),
        F("Equity is no longer needed as a buffer", "Larger claims make the equity buffer more important, not less."),
        F("Technical provisions can shrink over time", "Higher expected claims need larger provisions."),
    ],
    kort="<p><b>Claims take a larger share of premiums.</b> Other costs and profit get squeezed unless premiums rise.</p>",
    full="<p>In the DNB (2017) study, climate-related claims were 13% of premiums in 2016 (409 of 3,096). At 945, the "
         "high estimate for 3.5 °C, they would be about 31% of today's premiums. With premiums unchanged, the gap comes "
         "out of other costs and profit margins. So premiums must rise or margins shrink.</p>"
         "<p><b>Remember:</b> rising claims and flat premiums mean thinner margins.</p>",
)

# ---- Gatzert, Reichel and Zitzmann (2020)
statisk(
    "ins-vk02", tema=I, type="fakta",
    hjelp=hjelp3(
        "This is about the main message of the Gatzert, Reichel and Zitzmann paper.",
        "The paper maps sustainability risks and opportunities across the insurer, not just climate.",
        "<p>Ask how much weight the paper gives to climate compared with other sustainability risks.</p>",
    ),
    q="<p>Gatzert, Reichel and Zitzmann (2020) see climate change, for insurers, as:</p>",
    alternativer=[
        R("Important but far from the only factor"),
        F("The sole sustainability risk that matters", "The paper calls for a broader approach than climate alone."),
        F("A risk for banks rather than insurers", "The paper is about insurers."),
        F("A purely reputational issue", "Climate hits both assets and claims."),
    ],
    kort="<p><b>Important but far from the only factor.</b> Insurers should take a broader approach to sustainability risk.</p>",
    full="<p>Gatzert, Reichel and Zitzmann (2020) map sustainability risks and opportunities in insurance on the asset "
         "side, the liability side and from a broader corporate perspective. Climate change is an important factor but "
         "by far not the only one, so social and other issues matter too. A key barrier is a lack of data and "
         "knowledge.</p>"
         "<p><b>Remember:</b> climate matters, but insurers should look wider.</p>",
)

statisk(
    "ins-vk03", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the three places Gatzert, Reichel and Zitzmann look for sustainability risk.",
        "An insurer invests premiums, underwrites claims and is a company in its own right.",
        "<p>Ask whether the coal shares are something the insurer owns or something it insures.</p>",
    ),
    q="<p>In Gatzert, Reichel and Zitzmann (2020), a fall in the value of an insurer's coal shares is a sustainability risk on the:</p>",
    alternativer=[
        R("Asset side"),
        F("Liability side", "The liability side is the claims the insurer underwrites."),
        F("Corporate perspective", "This covers the insurer as a firm: strategy, reputation and governance."),
        F("Premium side", "Premiums are income from underwriting, not investments."),
    ],
    kort="<p><b>Asset side.</b> The shares are investments of the premiums, so the risk sits with the assets.</p>",
    full="<p>Insurers invest premiums until claims fall due, which makes them large asset owners. A loss on coal shares "
         "hits those investments: the asset side. More frequent floods that raise claims hit the liability side. "
         "Reputation and strategy belong to the broader corporate perspective.</p>"
         "<p><b>Remember:</b> investments are assets, claims are liabilities.</p>",
)

# ---- Principles for Sustainable Insurance
janei(
    "ins-vj01", tema=I,
    q="<p>Under the Principles for Sustainable Insurance, does Principle 2 involve working with clients and business partners?</p>",
    ja=True,
    felle="<p>Principle 2 is about working with clients and business partners to raise awareness, manage risk and develop solutions.</p>",
    kort="<p><b>Yes.</b> Principle 2 works with clients and business partners on ESG issues.</p>",
    full="<p>The four PSI principles run outwards. Principle 1: embed ESG issues in the insurer's own decision-making. "
         "Principle 2: work with clients and business partners to raise awareness, manage risk and develop solutions. "
         "Principle 3: work with governments, regulators and other stakeholders for action across society. Principle "
         "4: disclose progress publicly.</p>"
         "<p><b>Remember:</b> own decisions, clients, society, reporting.</p>",
    hjelp=hjelp3("This is about the order of the four Principles for Sustainable Insurance.",
                 "The principles move outwards from the insurer itself to society and then to reporting.",
                 "<p>Ask which circle comes right after the insurer's own decisions.</p>"),
)

statisk(
    "ins-vk04", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the fourth Principle for Sustainable Insurance.",
        "The four principles cover own decisions, clients and partners, society and public reporting.",
        "<p>Ask what an insurer shows when it publishes how far it has come.</p>",
    ),
    q="<p>Under the Principles for Sustainable Insurance, regularly disclosing progress in public serves:</p>",
    alternativer=[
        R("Accountability and transparency"),
        F("Risk management with clients", "This is part of Principle 2."),
        F("Widespread action across society", "This is Principle 3, with governments and regulators."),
        F("Embedding ESG in decisions", "This is Principle 1."),
    ],
    kort="<p><b>Accountability and transparency.</b> Principle 4: disclose progress in implementing the principles.</p>",
    full="<p>Principle 4 of the PSI: “We will demonstrate accountability and transparency in regularly disclosing "
         "publicly our progress in implementing the Principles.” The same idea of reporting on progress appears in "
         "the PRI for investors and the PRB for banks.</p>"
         "<p><b>Remember:</b> Principle 4 is public reporting for accountability.</p>",
)

statisk(
    "ins-vd02", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the four Principles for Sustainable Insurance.",
        "Principle 1 is the insurer's own decisions, 2 its clients and partners, 3 governments, regulators and society, 4 public disclosure.",
        "<p>Ask who the insurer is working with in the question.</p>",
    ),
    q="<p>An insurer joins city governments and regulators in a public campaign for flood resilience across society. Which Principle for Sustainable Insurance is it acting on?</p>",
    alternativer=[
        R("Principle 3"),
        F("Principle 1", "Principle 1 is about the insurer's own decision-making."),
        F("Principle 2", "Principle 2 is about clients and business partners."),
        F("Principle 4", "Principle 4 is about disclosing progress."),
    ],
    kort="<p><b>Principle 3.</b> Working with governments, regulators and other stakeholders to promote action across society.</p>",
    full="<p>Principle 3 commits insurers to work with governments, regulators and other key stakeholders to promote "
         "widespread action across society on ESG issues. A joint campaign with city governments fits there. Working "
         "with its own clients would be Principle 2; changing its own underwriting would be Principle 1.</p>"
         "<p><b>Remember:</b> governments and society are Principle 3.</p>",
)

# ---- SASB material issues for insurers
janei(
    "ins-vj02", tema=I,
    q="<p>Besides SASB's list, should an insurer also weigh the material issues of its investment portfolio?</p>",
    ja=True,
    felle="<p>On top of SASB's issues come the material issues of the insurer's investments.</p>",
    kort="<p><b>Yes.</b> Insurers are large investors, so their investments bring material issues too.</p>",
    full="<p>SASB lists four material issues for insurers: selling practices and product labelling, product design and "
         "lifecycle management, physical impacts of climate change and systemic risk management. Because insurers "
         "invest the premiums, the material issues of those investments come on top, just as for an asset "
         "manager.</p>"
         "<p><b>Remember:</b> SASB's list plus the investments.</p>",
    hjelp=hjelp3("This is about where an insurer's material issues come from.",
                 "An insurer both underwrites risks and invests the premiums.",
                 "<p>Ask whether the investment side brings issues of its own.</p>"),
)

statisk(
    "ins-vk05", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about SASB's material issues for banks and insurers side by side.",
        "Banks: data security, access and affordability, product design, business ethics, systemic risk. Insurers: selling practices, product design, physical climate impacts, systemic risk.",
        "<p>Check each option against both lists.</p>",
    ),
    q="<p>Which material issue appears on SASB's lists for both commercial banks and insurers?</p>",
    alternativer=[
        R("Systemic risk management"),
        F("Data security", "This is on the banks' list only."),
        F("Selling practices and product labelling", "This is on the insurers' list only."),
        F("Access and affordability", "This is on the banks' list only."),
    ],
    kort="<p><b>Systemic risk management.</b> Both banks and insurers are part of the financial system.</p>",
    full="<p>Both lists have systemic risk management (and product design and lifecycle management). Banks and insurers "
         "are linked to the rest of the financial system, so one failure can spread. Data security and access and "
         "affordability are bank issues; selling practices and product labelling and physical impacts of climate "
         "change are insurer issues.</p>"
         "<p><b>Remember:</b> systemic risk is material for both.</p>",
)

statisk(
    "ins-vd03", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about SASB's material issues for insurers.",
        "SASB's four insurer issues cover how products are sold, how they are designed, climate damage to insured property and the stability of the system.",
        "<p>Ask whether the problem is the cover itself or how it is presented to buyers.</p>",
    ),
    q="<p>An insurer markets a home policy as “climate-friendly”, but its cover and pricing are identical to its standard policy. Which SASB material issue does this raise?</p>",
    alternativer=[
        R("Selling practices and product labelling"),
        F("Physical impacts of climate change", "This is about climate damage to insured property."),
        F("Systemic risk management", "This is about failures spreading through the financial system."),
        F("Data security", "This is a bank issue about protecting client data."),
    ],
    kort="<p><b>Selling practices and product labelling.</b> The label promises something the product does not deliver.</p>",
    full="<p>Selling practices and product labelling is the social capital issue on SASB's list for insurers. It covers "
         "how insurers market their products: is a policy labelled social or environmental really so? Does the "
         "cover match what buyers were told? A green label on a standard product is a labelling problem.</p>"
         "<p><b>Remember:</b> misleading labels fall under selling practices and product labelling.</p>",
)

# ---- Solvency II and IDD
statisk(
    "ins-vk06", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the EU rules in the sustainable finance package for insurers.",
        "The package has Solvency II, the IDD, the EU taxonomy and the SFDR. Two of them are written for insurers.",
        "<p>Ask which institutions each rule targets.</p>",
    ),
    q="<p>Solvency II and the IDD differ from the SFDR and the EU taxonomy in that they:</p>",
    alternativer=[
        R("Are specific to the insurance sector"),
        F("Are voluntary principles", "Both are EU law."),
        F("Apply to life insurance alone", "The SFDR is the rule limited to life insurance."),
        F("Cover banks as well as insurers", "Banks fall under Basel and Pillar 3, not these two."),
    ],
    kort="<p><b>Are specific to the insurance sector.</b> The SFDR and the taxonomy reach across the financial sector.</p>",
    full="<p>EY groups four rules into a sustainable finance package for insurers. The taxonomy defines which economic "
         "activities are sustainable. The SFDR governs sustainability disclosure for financial market "
         "participants such as asset managers. Solvency II and the IDD target insurance companies only. Solvency II, "
         "the IDD and the taxonomy apply to life and non-life; the SFDR to life only.</p>"
         "<p><b>Remember:</b> Solvency II and the IDD are the insurance-only rules.</p>",
)

statisk(
    "ins-vk07", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about where sustainability entered the two EU insurance directives.",
        "One directive got sustainability in risk management, conduct and product governance. The other got it in product governance and suitability assessments.",
        "<p>Ask which rule governs how products are sold to customers.</p>",
    ),
    q="<p>Since August 2022, sustainability considerations enter insurers' suitability assessments through the:</p>",
    alternativer=[
        R("Insurance Distribution Directive"),
        F("Solvency II capital requirements", "Solvency II's 2022 acts cover risk management, conduct and product governance."),
        F("Principles for Sustainable Insurance", "These are voluntary UN principles."),
        F("EU taxonomy", "The taxonomy classifies economic activities."),
    ],
    kort="<p><b>Insurance Distribution Directive.</b> It now includes sustainability in product governance and suitability assessments.</p>",
    full="<p>On 2 August 2022 both EU insurance rules were amended. Solvency II's delegated acts put sustainability risks "
         "into risk management, rules of conduct and product governance. The IDD, which regulates how insurance "
         "products are designed and distributed, now integrates sustainability into product governance and "
         "suitability assessments.</p>"
         "<p><b>Remember:</b> suitability for the customer is the IDD.</p>",
)

# ---- catastrophe bonds
janei(
    "ins-vj03", tema=I,
    q="<p>After a catastrophe, do cat bond holders keep receiving their scheduled payments in full?</p>",
    ja=False,
    felle="<p>The issuer may skip or defer scheduled payments after a catastrophic loss, so investors carry part of the loss.</p>",
    kort="<p><b>No.</b> The issuer may skip or defer payments, so bondholders bear part of the loss.</p>",
    full="<p>A catastrophe bond is a corporate bond that allows the issuer to skip or defer scheduled payments if a "
         "catastrophic loss occurs. In a mild case the investors lose coupons; in a severe one they may lose part of "
         "the principal. That is how cat bonds move catastrophe risk off the insurer and onto investors.</p>"
         "<p><b>Remember:</b> catastrophe hits, payments to bondholders shrink.</p>",
    hjelp=hjelp3("This is about what happens to a cat bond when disaster strikes.",
                 "A cat bond lets the issuer change its scheduled payments if a catastrophe occurs.",
                 "<p>Ask who carries the loss after the event.</p>"),
)

statisk(
    "ins-vk08", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the risk and return of a catastrophe bond.",
        "Investors may lose coupons or principal after a disaster. Higher risk must be paid for.",
        "<p>Ask what investors get in return for that risk.</p>",
    ),
    q="<p>Investors accept the risk in a catastrophe bond in return for:</p>",
    alternativer=[
        R("A higher coupon"),
        F("A government guarantee", "No guarantee: investors may lose payments after a disaster."),
        F("Priority over policyholders", "Bondholders absorb losses; they are not paid first."),
        F("Shares in the insurer", "A cat bond is debt, not equity."),
    ],
    kort="<p><b>A higher coupon.</b> Higher return compensates for the risk of losing payments after a disaster.</p>",
    full="<p>A cat bond pays a higher coupon than a plain vanilla bond. The price is the risk: if a catastrophe occurs, "
         "the issuer may skip or defer payments. Investors may also lose part of the principal. Higher return comes with "
         "higher risk.</p>"
         "<p><b>Remember:</b> cat bonds pay more because investors share the catastrophe.</p>",
)

statisk(
    "ins-vk09", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the three ways to share catastrophe risk.",
        "Risk can go to other insurers, to taxpayers through government programmes, or to the capital markets.",
        "<p>Ask which tool sells the risk to investors.</p>",
    ),
    q="<p>Which risk-sharing tool passes catastrophe risk to capital market investors rather than to other insurers?</p>",
    alternativer=[
        R("Catastrophe bonds"),
        F("Reinsurance", "Reinsurance passes risk to other insurance companies."),
        F("Government programmes", "These put the risk on taxpayers."),
        F("Parametric insurance", "This is a policy that pays on a trigger; the insurer keeps the risk."),
    ],
    kort="<p><b>Catastrophe bonds.</b> Bond investors take part of the loss when payments are skipped or deferred.</p>",
    full="<p>Catastrophe risk can be too big for one insurer. It can be divided among insurers and reinsurers, partly "
         "covered by government programmes such as the US National Flood Insurance Programme, or sold to investors "
         "through cat bonds. Cat bonds bring in money from outside the insurance industry.</p>"
         "<p><b>Remember:</b> reinsurers, taxpayers or bond investors.</p>",
)

# ---- catastrophe model components
janei(
    "ins-vj04", tema=I,
    q="<p>Does the catastrophe model estimate the monetary loss before insurance is applied?</p>",
    ja=True,
    felle="<p>The financial loss component turns physical damage into total monetary loss before the application of insurance.</p>",
    kort="<p><b>Yes.</b> The financial loss component gives the total loss before insurance terms are applied.</p>",
    full="<p>The catastrophe model has five components: hazard (extent and intensity), vulnerability (relative damage to "
         "assets), exposure (building, contents and business interruption values), financial loss (physical damage "
         "translated into total monetary loss before insurance) and platform (which integrates the four).</p>"
         "<p><b>Remember:</b> financial loss is before insurance.</p>",
    hjelp=hjelp3("This is about the financial loss component of the catastrophe model.",
                 "The model goes from the event to the damage to a money amount.",
                 "<p>Ask whether that money amount is gross or net of insurance.</p>"),
)

janei(
    "ins-vj05", tema=I,
    q="<p>Is the platform the catastrophe model component that measures damage to buildings?</p>",
    ja=False,
    felle="<p>The platform integrates the four other components. Damage to assets is vulnerability.</p>",
    kort="<p><b>No.</b> The platform integrates the other four components; vulnerability captures relative damage.</p>",
    full="<p>The five components: hazard, vulnerability, exposure, financial loss and platform. Vulnerability is the "
         "relative damage to property and infrastructure. The platform does not measure anything itself; it brings "
         "the four other components together into one model.</p>"
         "<p><b>Remember:</b> the platform ties the model together.</p>",
    hjelp=hjelp3("This is about the role of the platform in the catastrophe model.",
                 "Four components each model one thing. The fifth has a different job.",
                 "<p>Ask what the last component does with the other four.</p>"),
)

statisk(
    "ins-vk10", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about which catastrophe model component a change affects.",
        "Hazard is the event, vulnerability the damage per asset, exposure the values in harm's way, financial loss the money amount.",
        "<p>Ask what changes: the storm, the building or the amount of value in the area.</p>",
    ),
    q="<p>More homes are built on a flood plain. Which catastrophe model component rises?</p>",
    alternativer=[
        R("Exposure"),
        F("Hazard", "The flood itself is no more likely or intense."),
        F("Vulnerability", "Each home is no weaker; there are just more of them."),
        F("Platform", "The platform integrates the components; it does not measure risk."),
    ],
    kort="<p><b>Exposure.</b> More value now sits in the flood's path.</p>",
    full="<p>Exposure is the value in harm's way, split into building values, contents values and business interruption "
         "values. Building more homes on a flood plain adds value in the path of the same flood. Climate change "
         "works on the hazard; stricter building codes work on vulnerability.</p>"
         "<p><b>Remember:</b> more value in the way means more exposure.</p>",
)

statisk(
    "ins-vk11", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the order of the catastrophe model components.",
        "The model starts with the natural event, then damage, then values, then money, then integration.",
        "<p>Ask what must be known before damage can be estimated.</p>",
    ),
    q="<p>Which component comes first in the catastrophe model?</p>",
    alternativer=[
        R("Hazard"),
        F("Exposure", "Exposure comes third, after hazard and vulnerability."),
        F("Financial loss", "Financial loss comes fourth."),
        F("Platform", "The platform comes last and integrates the rest."),
    ],
    kort="<p><b>Hazard.</b> The model starts with the extent and intensity of the natural catastrophe.</p>",
    full="<p>Schoenmaker and Schramade's catastrophe model runs: hazard (extent and intensity of the event), "
         "vulnerability (relative damage to assets), exposure (building, contents and business interruption values), "
         "financial loss (monetary loss before insurance) and platform (integration).</p>"
         "<p><b>Remember:</b> hazard, vulnerability, exposure, financial loss, platform.</p>",
)

statisk(
    "ins-vd04", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about where climate change enters the catastrophe model.",
        "Hazard is the event, vulnerability the damage per asset, exposure the values in harm's way.",
        "<p>Ask what has changed: the event, the buildings or the values.</p>",
    ),
    q="<p>Warming makes hurricanes in a coastal region stronger and more frequent. Buildings and their values stay the same. Which catastrophe model component changes?</p>",
    alternativer=[
        R("Hazard"),
        F("Vulnerability", "Vulnerability is damage per asset for a given event; building codes change it."),
        F("Exposure", "Exposure is the value in harm's way, unchanged here."),
        F("Platform", "The platform integrates the components."),
    ],
    kort="<p><b>Hazard.</b> Climate change makes the natural events themselves more frequent or intense.</p>",
    full="<p>Hazard is the extent and intensity of the natural catastrophe. Climate change acts on it: more frequent or "
         "stronger storms and floods. With the same buildings and values, vulnerability and exposure are unchanged, "
         "but the loss estimate still rises because the hazard input is larger.</p>"
         "<p><b>Remember:</b> climate change shifts the hazard.</p>",
)

# ---- catastrophe risk measures and VaR
janei(
    "ins-vj06", tema=I,
    q="<p>Is an insurer's 99% value at risk the largest loss it can suffer in a year?</p>",
    ja=False,
    felle="<p>Losses beyond the VaR happen with probability 1%. VaR is a threshold, not a maximum.</p>",
    kort="<p><b>No.</b> With 1% probability the loss exceeds the 99% VaR.</p>",
    full="<p>On the loss distribution, VaR at a chosen confidence level equals expected loss plus unexpected loss. Only "
         "the tail lies beyond it, with probability 100% minus the confidence level. A 99% VaR of 100 million means a "
         "1% chance of losing more than 100 million in that year.</p>"
         "<p><b>Remember:</b> VaR is a threshold with a tail beyond it.</p>",
    hjelp=hjelp3("This is about what value at risk measures.",
                 "VaR is set at a confidence level. Some probability is left in the tail beyond it.",
                 "<p>Ask what happens in the remaining 1%.</p>"),
)

statisk(
    "ins-vk12", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the measures of catastrophe risk.",
        "One measure is an average of yearly losses. Others describe how often large losses are exceeded or set a high percentile.",
        "<p>Ask which measure is an average.</p>",
    ),
    q="<p>Which catastrophe risk measure is the mean of the loss distribution?</p>",
    alternativer=[
        R("Average annual loss"),
        F("Value at risk", "VaR is a high percentile of the loss distribution."),
        F("Return period loss", "This is the loss tied to a given annual probability of being exceeded."),
        F("Exceedance frequency", "This is the probability that losses exceed a given amount."),
    ],
    kort="<p><b>Average annual loss.</b> On average, how much the insurer expects to lose per year.</p>",
    full="<p>Catastrophes are low-probability but high-impact events, so one measure is not enough. Average annual loss "
         "(and its standard deviation) gives the expected loss per year. Exceedance frequency and return period loss "
         "describe how often large losses are exceeded. Value at risk gives the loss at a chosen confidence level. "
         "The average belongs in premiums; the tail needs equity.</p>"
         "<p><b>Remember:</b> AAL is the average; VaR is the tail threshold.</p>",
)

# ---- insurance and climate change
janei(
    "ins-vj07", tema=I,
    q="<p>When insurers stop covering a high-risk activity, does the underlying climate risk disappear?</p>",
    ja=False,
    felle="<p>The risk stays with the uninsured: the firm self-insures, households carry it or society bears it.</p>",
    kort="<p><b>No.</b> The risk does not go away; it moves to those left without cover.</p>",
    full="<p>When claims rise, insurers can raise premiums or stop insuring certain activities. The second option takes "
         "the risk off the insurer's books, but the floods and storms still happen. A coal miner may self-insure; "
         "households in risky areas carry the losses themselves. This is the outcome society does not want to see.</p>"
         "<p><b>Remember:</b> withdrawing cover moves risk; it does not remove it.</p>",
    hjelp=hjelp3("This is about insurers' responses to rising climate claims.",
                 "Insurers can raise premiums or stop covering some activities. Either way the hazard itself remains.",
                 "<p>Ask who carries the risk once the insurer leaves.</p>"),
)

statisk(
    "ins-vk13", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about why insurers' models can lag behind climate change.",
        "Loss models are calibrated on decades of past data.",
        "<p>Ask what the models assume about the climate in that period.</p>",
    ),
    q="<p>Why may catastrophe models calibrated on decades of past losses underestimate today's climate risk?</p>",
    alternativer=[
        R("They assume a stable climate that no longer exists"),
        F("Past data overstate how often storms occur", "Extreme events have become more frequent, not less."),
        F("Insurers ignore weather data in their models", "They use weather data; the problem is that the past is no guide."),
        F("Climate change lowers claims over time", "Claims are rising with climate change."),
    ],
    kort="<p><b>They assume a stable climate.</b> Models built on past decades look at a world that no longer exists.</p>",
    full="<p>Insurers' models often look at 30 to 40 years of data and assume the environment in that period was "
         "stable. With climate change, extreme events have become more frequent, so the models describe a world that "
         "no longer exists. Risk is underpriced and premiums later jump. Insurers now invest in satellite imaging, AI "
         "and geospatial data to predict climate risk better.</p>"
         "<p><b>Remember:</b> past data assume a stable climate.</p>",
)

statisk(
    "ins-vd05", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the social side of rising premiums.",
        "Insurers respond to rising claims by raising premiums. Disasters often hit places where people can least afford to pay.",
        "<p>Ask who drops out first when cover gets more expensive.</p>",
    ),
    q="<p>Premiums for home insurance in a coastal region rise year after year as storm claims grow. Which group is most likely to end up without cover?</p>",
    alternativer=[
        R("Low-income households"),
        F("Reinsurers", "Reinsurers insure insurers, not homes."),
        F("Large commercial property owners", "They can most easily afford higher premiums."),
        F("Cat bond investors", "They invest in catastrophe risk; they do not buy home cover."),
    ],
    kort="<p><b>Low-income households.</b> They are the first to find the premiums unaffordable.</p>",
    full="<p>As climate claims grow, insurers raise premiums. At some point cover becomes unaffordable, especially where "
         "people can least afford high premiums. Low-income households drop out first and carry the losses "
         "themselves. This is the gap microinsurance tries to fill for low-income people and micro-enterprises.</p>"
         "<p><b>Remember:</b> higher premiums push the poorest out of cover.</p>",
)

# ---- insurer balance sheet and value drivers
janei(
    "ins-vj08", tema=I,
    q="<p>If claims outgrow an insurer's technical provisions, do its shareholders end up bearing the shortfall?</p>",
    ja=True,
    felle="<p>The gap is covered from equity, which belongs to the shareholders.</p>",
    kort="<p><b>Yes.</b> Equity covers unexpected claims, so shareholders pay for the gap.</p>",
    full="<p>Technical provisions cover expected claims; equity covers unexpected claims. If claims grow beyond the "
         "provisions, for example after a run of natural disasters, the gap is taken from equity. Shareholders bear "
         "the cost. In the worst case equity is squeezed to zero and the insurer fails.</p>"
         "<p><b>Remember:</b> claims beyond provisions eat into equity.</p>",
    hjelp=hjelp3("This is about the two buffers on an insurer's balance sheet.",
                 "One buffer is set aside for claims the insurer expects. The other belongs to the owners.",
                 "<p>Ask which buffer is used once the first is exhausted.</p>"),
)

statisk(
    "ins-vk14", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about insurers as investors.",
        "Premiums come in before claims go out.",
        "<p>Ask what the insurer does with the money in between.</p>",
    ),
    q="<p>Insurers are among the largest investors in the world because:</p>",
    alternativer=[
        R("Premiums are invested until claims fall due"),
        F("They take deposits like banks", "Insurers collect premiums, not deposits."),
        F("Regulators require them to own shares", "No such rule; they invest premiums held for future claims."),
        F("Claims are paid before premiums arrive", "The order is the reverse."),
    ],
    kort="<p><b>Premiums are invested until claims fall due.</b> The assets behind the provisions make insurers large asset owners.</p>",
    full="<p>An insurer collects premiums first and pays claims later. In between it invests the money, which gives it "
         "investment income on top of premium income. The assets behind the technical provisions make insurers large "
         "asset managers and asset owners in the investment chain.</p>"
         "<p><b>Remember:</b> premiums in first, claims out later, invested in between.</p>",
)

# ---- microinsurance
statisk(
    "ins-vk15", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the impacts of microinsurance.",
        "Schoenmaker and Schramade separate an economic impact for the firms from a social impact for the insured.",
        "<p>Ask which effect is felt by the low-income people who are insured.</p>",
    ),
    q="<p>Which of these is a social impact of microinsurance?</p>",
    alternativer=[
        R("Reduced catastrophic expenditures"),
        F("Firms that are hard to make profitable", "That is the economic impact."),
        F("Higher premiums for wealthy clients", "Microinsurance serves low-income people."),
        F("Lower capital requirements for insurers", "Microinsurance does not change capital rules."),
    ],
    kort="<p><b>Reduced catastrophic expenditures.</b> With better access to healthcare, that is the social impact.</p>",
    full="<p>Microinsurance is financial protection of low-income people and micro-enterprises. Its social impact is "
         "improved access to healthcare and reduced catastrophic expenditures. Its economic impact is that "
         "microinsurance firms are difficult to sustain and make profitable. Suppliers include commercial insurers, "
         "community-based organisations and cooperatives as well as microfinance institutions.</p>"
         "<p><b>Remember:</b> social impact for the insured, economic difficulty for the firms.</p>",
)

statisk(
    "ins-vd06", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about cover for people who cannot afford ordinary insurance.",
        "Some products lend money to the poor; others protect them against shocks.",
        "<p>Ask whether the cooperative offers a loan or protection.</p>",
    ),
    q="<p>A farmers' cooperative offers low-cost crop and health cover to smallholders, so that one bad harvest or illness does not ruin them. This is an example of:</p>",
    alternativer=[
        R("Microinsurance"),
        F("Microfinance", "Microfinance is lending to the poor; here the product is cover."),
        F("Reinsurance", "Reinsurance is insurance for insurers."),
        F("Impact lending", "Impact lending is a bank loan made to create value."),
    ],
    kort="<p><b>Microinsurance.</b> Cover for low-income people, here supplied by a cooperative.</p>",
    full="<p>Microinsurance protects low-income people and micro-enterprises against health and property risks, in forms "
         "such as crop and health insurance. It helps them deal with unexpected shocks and avoid the poverty trap. "
         "Community-based organisations and cooperatives are among the suppliers. Microfinance is the lending "
         "counterpart.</p>"
         "<p><b>Remember:</b> micro cover is microinsurance; micro loans are microfinance.</p>",
)

# ---- role of insurers and life vs non-life
janei(
    "ins-vj09", tema=I,
    q="<p>Is directors' and officers' liability insurance a type of life insurance?</p>",
    ja=False,
    felle="<p>Liability cover is non-life insurance. Life insurance covers death, disability and retirement.</p>",
    kort="<p><b>No.</b> D&amp;O cover is liability insurance, which is non-life.</p>",
    full="<p>Life insurance covers death, disability and retirement and is fairly stable to predict. Non-life insurance "
         "covers natural catastrophes, accidents, fire and liability. Directors' and officers' insurance protects board "
         "members if shareholders sue them, for example in a derivative lawsuit. It is liability cover, so "
         "non-life.</p>"
         "<p><b>Remember:</b> liability is non-life.</p>",
    hjelp=hjelp3("This is about the two types of insurance.",
                 "Life insurance covers risks tied to a person's life; non-life covers catastrophes, accidents, fire and liability.",
                 "<p>Ask what a D&amp;O policy pays for.</p>"),
)

statisk(
    "ins-vk16", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about how pooling works.",
        "Many clients pay premiums into one pool. Only a few suffer a loss in a given year.",
        "<p>Ask who pays for the few losses.</p>",
    ),
    q="<p>By pooling many clients' risks, an insurer:</p>",
    alternativer=[
        R("Spreads each loss over all clients"),
        F("Removes the chance of a catastrophe", "Pooling shares the cost; it does not stop disasters."),
        F("Bears every loss out of its own equity", "Equity is for unexpected claims; expected claims are covered by provisions funded by premiums."),
        F("Shifts losses to the government", "Government programmes are a separate layer for very large catastrophes."),
    ],
    kort="<p><b>Spreads each loss over all clients.</b> Everyone pays a premium; the few who suffer a loss are paid from the pool.</p>",
    full="<p>Risk transfer, pricing and management is the insurer's core role. By combining the risks of many clients "
         "in a pool, the insurer spreads the financial impact of each loss over all of them. If one car in a hundred "
         "crashes, the premiums of all hundred pay for the repair. Pooling cannot stop one event hitting a whole "
         "region at once.</p>"
         "<p><b>Remember:</b> pooling spreads losses; it does not remove them.</p>",
)

statisk(
    "ins-vk17", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the roles of insurers in the financial system.",
        "Insurers transfer, price and manage risk. They also accumulate capital.",
        "<p>Ask which role is about the money rather than the risks.</p>",
    ),
    q="<p>Which role of insurers explains why they hold such large portfolios of shares and bonds?</p>",
    alternativer=[
        R("Capital accumulation and investment"),
        F("Risk pricing", "Pricing sets the premium; it does not build up assets by itself."),
        F("Risk transfer", "Transfer moves risk from clients to the insurer."),
        F("Risk management", "Risk management controls the risks taken on."),
    ],
    kort="<p><b>Capital accumulation and investment.</b> Premiums are invested until claims fall due.</p>",
    full="<p>Insurers have two roles. The first is risk transfer, risk pricing and risk management: taking over clients' "
         "risks and pooling them. The second is capital accumulation and investment: premiums are invested until "
         "claims fall due. That second role makes insurers some of the largest investors in the world.</p>"
         "<p><b>Remember:</b> pooling risk is one role, investing premiums the other.</p>",
)

# ---- sharing catastrophe risk
janei(
    "ins-vj10", tema=I,
    q="<p>Can reinsurance links let one insurer's failure spread to other insurers?</p>",
    ja=True,
    felle="<p>Insurers connected through reinsurance are hit when one of them fails: a domino effect.</p>",
    kort="<p><b>Yes.</b> Reinsurance ties insurers together, so one failure can spread through the network.</p>",
    full="<p>Reinsurance spreads catastrophe risk among insurance companies, often within one group where information "
         "flows better. But it is not a solution to everything. If one company goes down, others connected through "
         "the reinsurance network are affected. That is why systemic risk management is a material issue for "
         "insurers.</p>"
         "<p><b>Remember:</b> reinsurance shares risk but also links failures.</p>",
    hjelp=hjelp3("This is about the limits of reinsurance.",
                 "Reinsurance spreads risk among insurers, which ties them to each other.",
                 "<p>Ask what happens to the others when one link breaks.</p>"),
)

statisk(
    "ins-vk18", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about government programmes in catastrophe risk sharing.",
        "Such programmes step in when insurance and reinsurance do not suffice. A government has no money of its own.",
        "<p>Ask where the government's money comes from.</p>",
    ),
    q="<p>When government programmes cover part of a catastrophe, the money ultimately comes from:</p>",
    alternativer=[
        R("Taxpayers"),
        F("Reinsurers", "Reinsurers are the layer before government programmes."),
        F("Cat bond investors", "Cat bond investors carry risk through the bonds they hold."),
        F("Insurers' shareholders", "Shareholders bear losses through equity, not through government programmes."),
    ],
    kort="<p><b>Taxpayers.</b> Government backing is ultimately taxpayers' money.</p>",
    full="<p>Government programmes such as the US National Flood Insurance Programme may cover part of the risk when "
         "insurance and reinsurance do not suffice. The money eventually comes from taxpayers. State-backed schemes "
         "have grown as private insurers raise prices or withdraw.</p>"
         "<p><b>Remember:</b> government cover is taxpayer cover.</p>",
)

# ---- parametric insurance (nytt begrep)
janei(
    "ins-vj11", tema=I,
    q="<p>Does parametric insurance remove the risk that a policyholder is left uncompensated after a disaster?</p>",
    ja=False,
    felle="<p>If the measured index stays just below the trigger, the policyholder gets nothing, however large the damage.</p>",
    kort="<p><b>No.</b> If the trigger is not reached, there is no payout even after heavy damage.</p>",
    full="<p>Parametric insurance pays a set amount when a measured parameter, such as wind speed, rainfall or "
         "temperature, passes an agreed threshold. It does not look at the actual damage. When Hurricane Beryl hit "
         "Jamaica, it narrowly missed an air pressure threshold, so the policy did not pay. Every product has two "
         "sides.</p>"
         "<p><b>Remember:</b> no trigger, no payout.</p>",
    hjelp=hjelp3("This is about what parametric insurance pays on.",
                 "A parametric policy pays when a measured index passes a threshold, not when damage is assessed.",
                 "<p>Ask what happens when damage is heavy but the index stays below the threshold.</p>"),
)

janei(
    "ins-vj12", tema=I,
    q="<p>Can parametric insurance help keep premiums down for policyholders?</p>",
    ja=True,
    felle="<p>Paying on a simple trigger cuts the insurer's costs, which can bring premiums down.</p>",
    kort="<p><b>Yes.</b> It is simple and cheap to run, which can lower premiums.</p>",
    full="<p>A parametric policy is simple to put in place: the insurer monitors a parameter and pays a lump sum when it "
         "passes the threshold. There is no loss adjustment, so costs fall and premiums can come down. The price of "
         "that simplicity is the risk that real damage goes uncompensated.</p>"
         "<p><b>Remember:</b> parametric is cheap and fast, but blunt.</p>",
    hjelp=hjelp3("This is about the cost of parametric insurance.",
                 "The insurer pays on a measured index and does not need to assess each claim.",
                 "<p>Ask what that does to the insurer's costs.</p>"),
)

statisk(
    "ins-vk19", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the downside of parametric insurance for the buyer.",
        "The policy pays on a measured index, not on the damage actually suffered.",
        "<p>Ask what happens if the two do not match.</p>",
    ),
    q="<p>The main drawback of parametric insurance for the buyer is:</p>",
    alternativer=[
        R("Damage without the trigger being met"),
        F("Payouts that take years to arrive", "Parametric policies pay out quickly once the trigger is hit."),
        F("Premiums paid by the government", "Parametric policies are bought by the policyholder."),
        F("Cover limited to earthquakes", "Triggers can be wind speed, rainfall, temperature and more."),
    ],
    kort="<p><b>Damage without the trigger being met.</b> Heavy damage with the index just below the threshold pays nothing.</p>",
    full="<p>Parametric insurance pays when a measured parameter passes a preset threshold. That makes it fast and cheap. "
         "But the buyer can suffer heavy damage while the index stays just below the trigger. It then receives "
         "nothing. The product trades precision for speed and simplicity.</p>"
         "<p><b>Remember:</b> the risk is a near miss on the trigger.</p>",
)

statisk(
    "ins-vk20", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about the upside of parametric insurance.",
        "No loss adjuster is needed: the payout depends on a measured index.",
        "<p>Ask what that does to the time between the event and the payout.</p>",
    ),
    q="<p>One advantage of parametric insurance is that it:</p>",
    alternativer=[
        R("Pays out quickly after the event"),
        F("Matches the payout to the actual damage", "It pays a set sum on a trigger, whatever the actual damage."),
        F("Is backed by government programmes", "Parametric policies are private products."),
        F("Needs no premium", "Policyholders still pay premiums."),
    ],
    kort="<p><b>Pays out quickly after the event.</b> The trigger is measured, so no damage has to be assessed first.</p>",
    full="<p>Supporters of parametric insurance say it is cheaper and pays out immediately after a crisis. The insurer "
         "monitors a parameter such as rainfall or temperature and pays a lump sum when it passes the threshold. "
         "Traditional insurance must first assess the damage.</p>"
         "<p><b>Remember:</b> parametric pays fast because nobody has to assess the damage.</p>",
)

statisk(
    "ins-vd07", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about insurance products that pay on a measured parameter.",
        "Traditional insurance pays for assessed damage. Another kind pays a set sum when an index passes a threshold.",
        "<p>Ask what decides the payout in the example.</p>",
    ),
    q="<p>Olive farmers receive a fixed sum per hectare when the temperature passes an agreed level. No one inspects the damage. This is:</p>",
    alternativer=[
        R("Parametric insurance"),
        F("Microinsurance", "Microinsurance is defined by who it serves, low-income people, not by how it pays."),
        F("A catastrophe bond", "A cat bond is a bond whose payments can be skipped after a catastrophe."),
        F("Reinsurance", "Reinsurance is insurance bought by insurers."),
    ],
    kort="<p><b>Parametric insurance.</b> The payout depends on a measured parameter, not on assessed damage.</p>",
    full="<p>Parametric insurance pays a lump sum when a parameter, such as rainfall or temperature, passes an agreed "
         "threshold. A Lloyd's of London policy pays Spanish olive farmers per hectare once temperatures reach a set "
         "level. It is simple, cheap and fast, but it can miss real damage that does not trip the trigger.</p>"
         "<p><b>Remember:</b> pays on a trigger, not on damage.</p>",
)

statisk(
    "ins-vd08", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the trade-off in parametric insurance.",
        "Paying on a measured index makes cover fast and cheap. It also cuts the link to the actual damage.",
        "<p>Name one gain and one risk. Then check both halves of each option.</p>",
    ),
    q="<p>A farmers' group chooses parametric drought cover over traditional crop insurance. What does it gain and what does it risk?</p>",
    alternativer=[
        R("Faster payouts, but nothing if the trigger is missed"),
        F("Full cover of losses, but higher premiums", "Parametric cover pays a set sum rather than the full loss. It also tends to be cheaper."),
        F("Government backing, but slower payouts", "Parametric cover is private and pays fast."),
        F("Lower premiums, but cover only for floods", "Triggers can be rainfall, temperature, wind and more."),
    ],
    kort="<p><b>Faster payouts, but nothing if the trigger is missed.</b> Speed and low cost against the risk of a near miss.</p>",
    full="<p>Parametric insurance pays when a measured parameter passes a threshold. That makes it simple, cheap and "
         "fast, with no damage assessment. The downside is that a drought just short of the trigger pays nothing, "
         "however bad the harvest. Each product has two sides. Parametric cover trades precision for speed.</p>"
         "<p><b>Remember:</b> fast and cheap, but blunt.</p>",
)

# ---- scenario analysis vs catastrophe modelling (nytt begrep)
janei(
    "ins-vj13", tema=I,
    q="<p>Is catastrophe modelling mainly about an insurer's claims in an average year?</p>",
    ja=False,
    felle="<p>Catastrophe modelling looks at the extreme end: losses from earthquakes, hurricanes and floods.</p>",
    kort="<p><b>No.</b> It estimates losses from rare, extreme events, not the average year.</p>",
    full="<p>Catastrophes are low-probability but high-impact events. Catastrophe modelling estimates what such events "
         "would cost the insurer, much like a sensitivity analysis of extreme cases. The average year is captured by the "
         "average annual loss, which is priced into premiums. Scenario analysis compares a range of possible outcomes.</p>"
         "<p><b>Remember:</b> catastrophe modelling is about the extreme, not the average.</p>",
    hjelp=hjelp3("This is about what catastrophe modelling covers.",
                 "Catastrophes are low-probability but high-impact events.",
                 "<p>Ask whether such a model is built around normal years or rare ones.</p>"),
)

janei(
    "ins-vj14", tema=I,
    q="<p>Can scenario analysis show positive as well as negative outcomes for an insurer?</p>",
    ja=True,
    felle="<p>Scenario analysis evaluates a range of possible outcomes, both positive and negative.</p>",
    kort="<p><b>Yes.</b> It looks at a range of outcomes, good and bad, not only the worst case.</p>",
    full="<p>Scenario analysis evaluates the impact of a range of possible outcomes, both positive and negative, on an "
         "insurer's risk exposure. The DNB (2017) study is the example: claims under 1.5 °C and 3.5 °C of warming, with "
         "a lower and a higher estimate. Catastrophe modelling instead asks how much a specific extreme event would "
         "cost.</p>"
         "<p><b>Remember:</b> scenarios span good and bad outcomes.</p>",
    hjelp=hjelp3("This is about what scenario analysis covers.",
                 "Scenario analysis compares several possible futures.",
                 "<p>Ask whether those futures must all be bad ones.</p>"),
)

statisk(
    "ins-vk21", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about how catastrophe modelling relates to other risk tools.",
        "Catastrophe modelling asks what extreme events would cost. Other tools start from a goal, rank issues or screen out sectors.",
        "<p>Ask which other tool also asks how bad things get in an extreme case.</p>",
    ),
    q="<p>Catastrophe modelling is closest in spirit to which other tool?</p>",
    alternativer=[
        R("Sensitivity analysis of extreme cases"),
        F("Backcasting", "Backcasting starts from a desired end state and works backwards."),
        F("A materiality matrix", "A materiality matrix ranks issues by importance."),
        F("Exclusionary screening", "Screening removes sectors from a portfolio; it does not estimate losses."),
    ],
    kort="<p><b>Sensitivity analysis of extreme cases.</b> Both ask what happens when things go badly wrong.</p>",
    full="<p>Catastrophe modelling looks at extreme cases: how much would a flood, earthquake or hurricane cost the "
         "insurer? That resembles the sensitivity analysis or stress test of extreme scenarios: can the firm survive? "
         " Scenario analysis instead compares a range of outcomes. Average annual loss describes the "
         "normal year.</p>"
         "<p><b>Remember:</b> catastrophe modelling is a sensitivity test of the extremes.</p>",
)

statisk(
    "ins-vk22", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about what catastrophe modelling is for.",
        "Insurers use average annual loss for the normal year and other tools for the tail.",
        "<p>Ask which kind of event it is built around.</p>",
    ),
    q="<p>Catastrophe modelling is mainly used to estimate:</p>",
    alternativer=[
        R("Losses from rare, extreme natural events"),
        F("Average claims in a normal year", "The average is the average annual loss, priced into premiums."),
        F("Positive and negative outcomes alike", "That describes scenario analysis."),
        F("Clients' ESG performance", "That is an underwriting or investment question, not catastrophe modelling."),
    ],
    kort="<p><b>Losses from rare, extreme natural events.</b> Earthquakes, hurricanes and floods.</p>",
    full="<p>Catastrophe modelling helps an insurer understand the losses it may incur from catastrophic events such as "
         "earthquakes, hurricanes and floods. It resembles a sensitivity analysis: it looks at the extreme cases and asks what "
         "they would cost. Its components are hazard, vulnerability, exposure, financial loss and platform.</p>"
         "<p><b>Remember:</b> catastrophe models price the extreme event.</p>",
)

statisk(
    "ins-vk23", tema=I, type="begrep",
    hjelp=hjelp3(
        "This is about what risk modelling in insurance does.",
        "Insurers price premiums from estimates of how likely and how costly events are.",
        "<p>Ask what the models put a number on.</p>",
    ),
    q="<p>Risk modelling in insurance uses mathematical models to estimate:</p>",
    alternativer=[
        R("Potential losses in various scenarios"),
        F("Clients' carbon footprints", "That is emissions accounting, not risk modelling."),
        F("Clients' willingness to pay", "That is a pricing and marketing question, not risk modelling."),
        F("The insurer's credit rating", "Rating agencies set credit ratings."),
    ],
    kort="<p><b>Potential losses in various scenarios.</b> Including catastrophic events such as natural disasters.</p>",
    full="<p>Risk modelling uses mathematical models to estimate potential losses in various scenarios, including "
         "catastrophes such as natural disasters. Everything comes down to estimating how likely an event is and what "
         "it costs, so the insurer can set premiums. The two tools are scenario analysis and catastrophe "
         "modelling.</p>"
         "<p><b>Remember:</b> risk models estimate potential losses.</p>",
)

statisk(
    "ins-vd09", tema=I, type="tolkning",
    hjelp=hjelp3(
        "This is about the risk modelling tools insurers use.",
        "Scenario analysis compares a range of possible futures. Catastrophe modelling estimates the loss from extreme events.",
        "<p>Ask whether the insurer compares several futures or prices one extreme event.</p>",
    ),
    q="<p>An insurer compares how its claims and investments would develop under a smooth low-carbon transition, a delayed transition and unchecked warming. Which tool is it using?</p>",
    alternativer=[
        R("Scenario analysis"),
        F("Catastrophe modelling", "Catastrophe modelling estimates losses from extreme events, not a set of alternative futures."),
        F("Value at risk", "VaR is one threshold on a loss distribution."),
        F("Backcasting", "Backcasting starts from a desired end state and works backwards."),
    ],
    kort="<p><b>Scenario analysis.</b> It compares several possible futures and their effect on the insurer.</p>",
    full="<p>Scenario analysis evaluates the impact of a range of possible outcomes on an insurer's risk exposure. "
         "Comparing a smooth transition, a delayed one and unchecked warming is a typical climate scenario set. "
         "Catastrophe modelling would instead ask what one extreme storm or flood would cost.</p>"
         "<p><b>Remember:</b> several futures side by side is scenario analysis.</p>",
)
