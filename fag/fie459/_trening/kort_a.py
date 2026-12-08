# -*- coding: utf-8 -*-
"""Eksamensstil FIE459, pakke A: korte spørsmål etter foreleserens eksempler.
   Temaene sf, etikk og eksternaliteter (forelesning 1 til 3).
   Spesifikasjon: docs/fie459-eksempelstil-spek.md."""
from trening_lib import *  # noqa: F401,F403

# =====================================================================
# sf · forelesning 1
# =====================================================================

statisk(
    "sf-k01", tema="sf", type="fakta",
    hjelp=hjelp3(
        "Topic: the first of the two definitions of sustainable finance in lecture 1.",
        "Lecture 1 gives two definitions. One is broad and runs both ways between finance and "
        "the world around it. The other describes a process inside investment decisions.",
        "<p>Ask which wording is the broad two-way definition and which wording belongs to the "
        "process definition.</p>",
    ),
    q="<p>According to Schoenmaker and Schramade (2019), sustainable finance looks at how "
      "finance interacts with:</p>",
    alternativer=[
        R("Economic, social and environmental issues"),
        F("Shareholder value and dividend policy",
          "This is the objective of traditional finance, not what the definition names."),
        F("Monetary policy, fiscal policy and exchange rates",
          "Macroeconomic policy is not part of either definition in lecture 1."),
        F("Accounting standards and tax rules",
          "Reporting rules come later in the course and are not in this definition."),
    ],
    kort="<p><b>Economic, social and environmental issues.</b> That is the wording of the "
         "Schoenmaker and Schramade definition quoted in lecture 1.</p>",
    full="<p>Schoenmaker and Schramade (2019) define sustainable finance as looking at how "
         "finance (investing and lending) interacts with economic, social and environmental "
         "issues. The definition is broad and runs both ways: finance affects society and "
         "nature and they affect finance. Do not mix it up with the European Commission's "
         "definition, which is about taking ESG considerations into account in investment "
         "decisions.</p><p><b>Remember:</b> Schoenmaker and Schramade: finance interacts with "
         "economic, social and environmental issues.</p>",
)

statisk(
    "sf-k02", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the concept chain from sustainability to ESG in lecture 1.",
        "The chain runs: sustainability, stakeholder management, two ways of putting it into "
        "practice (one for firms, one for investors) and then the outcomes.",
        "<p>Decide whether ESG is something a firm or investor does, or something that comes "
        "after the doing.</p>",
    ),
    q="<p>In the lecture's concept chain, ESG is best described as:</p>",
    alternativer=[
        R("Measurement of stakeholder outcomes"),
        F("The corporate side of stakeholder management",
          "The corporate side is CSR, which is an action."),
        F("The investor side of stakeholder management",
          "The investor side is SRI, which is an action."),
        F("A legal reporting requirement",
          "The chain does not define ESG as a legal rule."),
    ],
    kort="<p><b>Measurement of stakeholder outcomes.</b> CSR and SRI are actions. ESG metrics "
         "try to measure what those actions lead to.</p>",
    full="<p>Lecture 1 fixes the relation between the acronyms. Sustainability requires that "
         "stakeholders' interests are taken care of. That is stakeholder management, put into "
         "practice through CSR on the corporate side and SRI on the investor side. The "
         "outcomes, stakeholder welfare, are what ESG metrics attempt to measure. Most "
         "empirical difficulties arise at this measurement step.</p><p><b>Remember:</b> CSR "
         "and SRI are actions; ESG is measurement.</p>",
)

statisk(
    "sf-k03", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the two ways stakeholder management is put into practice.",
        "The concept chain has one label for what firms do and another label for what "
        "investors do. A third label is used for measuring the outcomes.",
        "<p>Sort the three acronyms into corporate action, investor action and measurement.</p>",
    ),
    q="<p>In the concept chain, stakeholder management on the investor side is called:</p>",
    alternativer=[
        R("SRI"),
        F("CSR", "CSR is the corporate side of stakeholder management."),
        F("ESG", "ESG is the measurement of outcomes, not an action by investors."),
        F("SDG", "The Sustainable Development Goals are a global agreement from 2015."),
    ],
    kort="<p><b>SRI.</b> Socially responsible investing is the investor side. CSR is the "
         "corporate side.</p>",
    full="<p>Stakeholder management is put into practice in two ways. Firms do corporate "
         "social responsibility (CSR). Investors do socially responsible investing (SRI). "
         "ESG metrics then try to measure the outcomes of both. A firm cutting emissions "
         "does CSR, a fund excluding coal does SRI and a rating of either is ESG.</p>"
         "<p><b>Remember:</b> CSR is the corporate side, SRI is the investor side.</p>",
)

statisk(
    "sf-k04", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: double materiality and its two directions.",
        "Double materiality says an issue can matter in two directions: outside-in and "
        "inside-out. Each direction has its own name.",
        "<p>Decide which direction is about the firm's own finances and which is about the "
        "world around the firm.</p>",
    ),
    q="<p>Financial materiality refers to:</p>",
    alternativer=[
        R("How sustainability issues affect the firm"),
        F("How the firm affects people and planet",
          "This is the inside-out direction, which has another name."),
        F("How raters score the firm on ESG",
          "A rating is a measurement, not a direction of materiality."),
        F("How much the firm pays in dividends",
          "Dividends are part of valuation, not of double materiality."),
    ],
    kort="<p><b>How sustainability issues affect the firm.</b> Financial materiality is the "
         "outside-in direction.</p>",
    full="<p>Under double materiality an issue can matter in two directions. Financial "
         "materiality is outside-in: how sustainability issues affect the firm, for example "
         "climate change hitting the company. Impact materiality is inside-out: how the firm "
         "affects people and planet. The two are linked, because an impact can become "
         "financially material once regulation or customers make the firm pay.</p>"
         "<p><b>Remember:</b> financial is outside-in, impact is inside-out.</p>",
)

statisk(
    "sf-k05", tema="sf", type="fakta",
    hjelp=hjelp3(
        "Topic: the Giglio et al. survey of about 30,000 Vanguard clients.",
        "The survey asked individual investors for their main motive for ESG investing. Four "
        "groups came out and the shares were very uneven.",
        "<p>Recall which of the four groups was close to half of all respondents.</p>",
    ),
    q="<p>In the Giglio et al. (2025) survey, the largest group of investors:</p>",
    alternativer=[
        R("Saw no reason to invest in ESG"),
        F("Were motivated mainly by ethical considerations",
          "This was the second largest group, at 24%."),
        F("Wanted a hedge against climate risk",
          "Climate hedging was the main motive for 22%."),
        F("Expected higher returns from ESG",
          "Return expectations were the smallest group, at 6%."),
    ],
    kort="<p><b>Saw no reason to invest in ESG.</b> That group was 48%, ahead of ethics (24%), "
         "climate hedging (22%) and return expectations (6%).</p>",
    full="<p>Giglio et al. (2025) surveyed roughly 30,000 US individual investors. 48% saw no "
         "reason at all to invest in ESG, 24% were motivated mainly by ethical considerations, "
         "22% by climate hedging and only 6% by return expectations. On average respondents "
         "expected ESG investments to underperform by around 2% a year. Demand for ESG is "
         "driven far more by values than by expected value.</p><p><b>Remember:</b> 48, 24, "
         "22, 6: no reason, ethics, hedging, returns.</p>",
)

statisk(
    "sf-k06", tema="sf", type="fakta",
    hjelp=hjelp3(
        "Topic: Starks on value versus values.",
        "Starks separates two motives for ESG investing. One is about money: risks and return "
        "opportunities. The other is about what the investor personally finds acceptable.",
        "<p>Match the word without an s to the motive about risk and return.</p>",
    ),
    q="<p>In Starks (2023), the <i>value</i> motive (not values) means ESG matters because it is:</p>",
    alternativer=[
        R("Financially material"),
        F("In line with the investor's ethical beliefs",
          "Ethical beliefs describe the other motive, the one spelled with an s."),
        F("Required by regulation",
          "Starks' split is about investor motives, not about legal requirements."),
        F("A nonpecuniary preference",
          "Nonpecuniary preferences are how Starks describes the other motive."),
    ],
    kort="<p><b>Financially material.</b> Value investors use ESG to see risks and return "
         "opportunities. Values investors act on nonpecuniary preferences.</p>",
    full="<p>Starks (2023) argues that most confusion about ESG comes from mixing two motives. "
         "Value: ESG matters because it is financially material, shedding light on risks and "
         "return opportunities. Values: nonpecuniary preferences, such as not wanting to "
         "supply capital to firms tied to objectionable products. Many investors hold both, "
         "which is why the question of whether ESG pays has no single answer.</p>"
         "<p><b>Remember:</b> value is financial, values are nonpecuniary.</p>",
)

statisk(
    "sf-k07", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the Schoenmaker and Schramade typology from finance as usual to SF 3.0.",
        "Each of the four rows creates a different kind of value. The objective widens step "
        "by step from owners only to society as a whole.",
        "<p>Recall which row uses the triple bottom line, I = F + S + E.</p>",
    ),
    q="<p>In the Schoenmaker and Schramade framework, SF 2.0 creates:</p>",
    alternativer=[
        R("Stakeholder value"),
        F("Shareholder value", "This is the value created by finance as usual."),
        F("Refined shareholder value", "This is the value created by SF 1.0."),
        F("Common good value", "This is the value created by SF 3.0."),
    ],
    kort="<p><b>Stakeholder value.</b> SF 2.0 optimises integrated value I = F + S + E, the "
         "triple bottom line.</p>",
    full="<p>The framework has four rows. Finance as usual creates shareholder value. SF 1.0 "
         "creates refined shareholder value: still maximising F, with S and E as "
         "constraints. SF 2.0 creates stakeholder value by optimising integrated value "
         "I = F + S + E over the medium term. SF 3.0 creates common good value, optimising "
         "S and E subject to F over the long term.</p><p><b>Remember:</b> shareholder, "
         "refined shareholder, stakeholder, common good.</p>",
)

statisk(
    "sf-k08", tema="sf", type="fakta",
    hjelp=hjelp3(
        "Topic: Starks' spectrum of investment approaches.",
        "The spectrum has four approaches. They differ in motivation, from an intentional "
        "focus on E or S outcomes at one end to purely financial motives at the other.",
        "<p>Find the end of the spectrum where no nonpecuniary preference is involved.</p>",
    ),
    q="<p>In Starks' spectrum, which approach considers risk and return alone?</p>",
    alternativer=[
        R("Traditional investing"),
        F("Impact investing", "Impact investing has an intentional focus on E or S outcomes."),
        F("Socially responsible investing",
          "SRI is usually nonpecuniary and avoids firms that conflict with one's values."),
        F("Classic ESG investing",
          "Classic ESG investing mixes nonpecuniary preferences and value motivations."),
    ],
    kort="<p><b>Traditional investing.</b> It sits at the end of the spectrum where only risk "
         "and return count.</p>",
    full="<p>Starks' spectrum runs from impact investing (intentional focus on E or S "
         "outcomes) through socially responsible investing (usually nonpecuniary, negative "
         "screening) and classic ESG investing (a mix of both motives) to traditional "
         "investing, which looks at risk and return alone. Only part of the spectrum accepts "
         "lower returns, so ESG investing does not by itself imply sacrificing return.</p>"
         "<p><b>Remember:</b> impact, SRI, classic ESG, traditional.</p>",
)

statisk(
    "sf-k09", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the optimisation column of the Schoenmaker and Schramade table.",
        "Each typology has its own optimisation rule. They differ in which of F, S and E is "
        "maximised and which only enters as a constraint.",
        "<p>Ask whether SF 1.0 has already left profit maximisation or only added limits to it.</p>",
    ),
    q="<p>SF 1.0 is best described as:</p>",
    alternativer=[
        R("Maximising F subject to S and E"),
        F("Maximising F alone", "With no constraints at all this is finance as usual."),
        F("Optimising the sum F + S + E", "Optimising integrated value is SF 2.0."),
        F("Optimising S and E subject to F", "This reversed ranking is SF 3.0."),
    ],
    kort="<p><b>Maximising F subject to S and E.</b> SF 1.0 is still profit maximisation, "
         "only with constraints.</p>",
    full="<p>SF 1.0 creates refined shareholder value. Financial value still ranks far above "
         "social and environmental value, which enter only as minor constraints, such as "
         "excluding the worst offenders. The likely trap is to think SF 1.0 has left profit "
         "maximisation. It has not. That happens first in SF 2.0, where a unit of S or E "
         "counts like a unit of F.</p><p><b>Remember:</b> SF 1.0: max F subject to S and "
         "E.</p>",
)

statisk(
    "sf-k10", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: information asymmetry in the principal-agent problem.",
        "Lecture 1 names two forms of information asymmetry. One is about hidden information "
        "in a contract. The other is about extra risk that lands on the other party.",
        "<p>Decide which of the two forms is about information and which is about risk.</p>",
    ),
    q="<p>Adverse selection refers to:</p>",
    alternativer=[
        R("Taking advantage of undisclosed information in a contract"),
        F("Assuming additional risk that negatively affects the other party",
          "This is the other form of information asymmetry named in lecture 1."),
        F("Excluding sin stocks from a portfolio",
          "This is negative screening, an investment approach."),
        F("Selecting stocks with low ESG ratings",
          "Stock selection on ratings is not what the term means."),
    ],
    kort="<p><b>Taking advantage of undisclosed information in a contract.</b> Extra risk "
         "that falls on the other party is moral hazard.</p>",
    full="<p>Information asymmetry is at the core of the principal-agent problem. Lecture 1 "
         "names two forms. Adverse selection is taking advantage of undisclosed information "
         "in an economic contract. Moral hazard is when one party can assume additional "
         "risks that negatively affect the other party. Remedies include corporate "
         "governance, disclosure requirements, regulation, auditing and ratings.</p>"
         "<p><b>Remember:</b> adverse selection is hidden information, moral hazard is "
         "shifted risk.</p>",
)

statisk(
    "sf-k11", tema="sf", type="fakta",
    hjelp=hjelp3(
        "Topic: the global agreements listed as drivers of sustainable finance.",
        "Lecture 1 lists three global agreements. Two share a year and the third is newer. "
        "Each has its own subject.",
        "<p>Match each agreement to its subject: development goals, climate or biodiversity.</p>",
    ),
    q="<p>Which global agreement from 2022 concerns biodiversity?</p>",
    alternativer=[
        R("The Kunming-Montreal Framework"),
        F("The Paris Agreement", "The Paris Agreement is from 2015 and concerns climate."),
        F("The Sustainable Development Goals",
          "The SDGs are from 2015 and cover a broad set of goals."),
        F("The Sarbanes-Oxley Act",
          "This is a US law on listed companies, not a global agreement."),
    ],
    kort="<p><b>The Kunming-Montreal Framework.</b> The Kunming-Montreal Global Biodiversity "
         "Framework is from 2022. The SDGs and the Paris Agreement are from 2015.</p>",
    full="<p>Lecture 1 lists global agreements among the drivers of sustainable finance: the "
         "Sustainable Development Goals (2015), the Paris Climate Agreement (2015) and the "
         "Kunming-Montreal Global Biodiversity Framework (2022). The other drivers are "
         "science, regulation, public awareness among employees and consumers and investor "
         "demand.</p><p><b>Remember:</b> SDGs and Paris in 2015, Kunming-Montreal on "
         "biodiversity in 2022.</p>",
)

statisk(
    "sf-k12", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: traditional finance against sustainable finance.",
        "Lecture 1 compares the two on three lines: capital allocation, diversification and "
        "what is maximised. Sustainable finance changes each line a little.",
        "<p>Look for the option that widens the group whose interests are maximised.</p>",
    ),
    q="<p>In the lecture's comparison with traditional finance, sustainable finance deals "
      "with:</p>",
    alternativer=[
        R("Stakeholder welfare maximisation"),
        F("Shareholder value maximisation",
          "This is what the lecture lists under traditional finance."),
        F("Dividend maximisation", "Dividends are not the objective in either column."),
        F("Short-term shareholder profit maximisation",
          "Sustainable finance lengthens the horizon rather than shortening it."),
    ],
    kort="<p><b>Stakeholder welfare maximisation.</b> Traditional finance deals with "
         "shareholder value maximisation.</p>",
    full="<p>The lecture sets two columns side by side. Traditional finance deals with "
         "efficient resource and capital allocation, diversification and risk sharing and "
         "shareholder value maximisation. Sustainable finance deals with allocation for "
         "long-term sustainability, sometimes less diversification for good reasons such as "
         "avoiding sin stocks and stakeholder welfare maximisation.</p><p><b>Remember:</b> "
         "traditional: shareholder value. Sustainable: stakeholder welfare.</p>",
)

janei(
    "sf-j01", tema="sf",
    q="<p>Is CSR the investor side of stakeholder management in the lecture's concept chain?</p>",
    ja=False,
    felle="<p>The chain has one label for firms and one for investors. Check which side the "
          "word corporate points to.</p>",
    kort="<p><b>No.</b> CSR is the corporate side. The investor side is SRI.</p>",
    full="<p>Stakeholder management is put into practice through CSR (corporate social "
         "responsibility, the corporate side) and SRI (socially responsible investing, the "
         "investor side). ESG metrics then try to measure the outcomes. The question swaps "
         "the two sides.</p><p><b>Remember:</b> CSR is corporate, SRI is investor.</p>",
    hjelp=hjelp3(
        "Topic: the concept chain from sustainability to ESG.",
        "Stakeholder management is put into practice in two ways, one by firms and one by "
        "investors. Each has its own acronym.",
        "<p>Spell out the acronym and see which side it names.</p>",
    ),
)

janei(
    "sf-j02", tema="sf",
    q="<p>Does impact materiality describe how the firm affects people and planet?</p>",
    ja=True,
    felle="<p>Outside-in effects on the firm belong to the other direction of double "
          "materiality.</p>",
    kort="<p><b>Yes.</b> Impact materiality is the inside-out direction: the firm's effect on "
         "people and planet.</p>",
    full="<p>Double materiality has two directions. Financial materiality is outside-in: how "
         "sustainability issues affect the firm. Impact materiality is inside-out: how the "
         "firm affects people and planet. Its audience is wider than investors: consumers, "
         "civil society and employees too.</p><p><b>Remember:</b> impact is inside-out.</p>",
    hjelp=hjelp3(
        "Topic: the two directions of double materiality.",
        "One direction runs from the world to the firm. The other runs from the firm to the "
        "world. Each has its own name.",
        "<p>Decide which direction the word impact points in.</p>",
    ),
)

janei(
    "sf-j03", tema="sf",
    q="<p>Did respondents in Giglio et al. (2025) on average expect ESG investments to "
      "outperform?</p>",
    ja=False,
    felle="<p>Only 6% named return expectations as their main motive and the average "
          "expectation pointed the other way.</p>",
    kort="<p><b>No.</b> On average they expected ESG investments to underperform by around 2% "
         "a year.</p>",
    full="<p>Giglio et al. (2025) surveyed roughly 30,000 Vanguard clients. On average "
         "respondents expected ESG investments to underperform by around 2% a year, with "
         "large differences across investors. Only 6% were motivated by return expectations. "
         "The lecture's conclusion is that demand for ESG is driven far more by values than "
         "by expected value.</p><p><b>Remember:</b> expected underperformance of about 2% a "
         "year.</p>",
    hjelp=hjelp3(
        "Topic: what individual investors expect from ESG in the Giglio et al. survey.",
        "The survey asked about main motives and about expected returns on ESG investments "
        "compared with the market.",
        "<p>Recall the direction of the average expected return difference.</p>",
    ),
)

janei(
    "sf-j04", tema="sf",
    q="<p>In SF 3.0, are social and environmental value optimised subject to financial "
      "value?</p>",
    ja=True,
    felle="<p>Maximising F with S and E as constraints is a different row of the table.</p>",
    kort="<p><b>Yes.</b> SF 3.0 reverses the ranking: S and E come first and F is the "
         "constraint.</p>",
    full="<p>SF 3.0 creates common good value. It ranks S and E above F and optimises S and E "
         "subject to earning enough F, over a long horizon. SF 1.0 is the mirror image: it "
         "maximises F subject to S and E. SF 2.0 sits between them and optimises the sum "
         "I = F + S + E.</p><p><b>Remember:</b> SF 3.0: optimise S and E subject to F.</p>",
    hjelp=hjelp3(
        "Topic: the optimisation rule of SF 3.0.",
        "Across the Schoenmaker and Schramade table the ranking of F against S and E changes "
        "from row to row and so does what is the objective and what is the constraint.",
        "<p>Recall which value SF 3.0 ranks highest.</p>",
    ),
)

janei(
    "sf-j05", tema="sf",
    q="<p>Under Modigliani and Miller Proposition I, does firm value depend on capital "
      "structure in a perfect capital market?</p>",
    ja=False,
    felle="<p>Financing matters in reality because of taxes, bankruptcy costs and information "
          "asymmetry. The proposition assumes those away.</p>",
    kort="<p><b>No.</b> In a perfect capital market the value of a firm is independent of its "
         "capital structure.</p>",
    full="<p>Proposition I says that in a perfect capital market firm value does not depend on "
         "the mix of debt and equity. Proposition II says the cost of equity rises linearly "
         "with leverage. In reality taxes, bankruptcy costs and information asymmetry make "
         "financing matter and those frictions are where sustainability can enter.</p>"
         "<p><b>Remember:</b> MM I: value is independent of capital structure in a perfect "
         "market.</p>",
    hjelp=hjelp3(
        "Topic: financing decisions in the finance recap of lecture 1.",
        "Modigliani and Miller state two propositions for a perfect capital market. One is "
        "about firm value and one is about the cost of equity.",
        "<p>Recall what Proposition I says about the debt and equity mix.</p>",
    ),
)

# =====================================================================
# etikk · forelesning 2
# =====================================================================

statisk(
    "eti-k01", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the first split among normative ethical theories.",
        "Normative theories split on whether morality is universal or depends on the "
        "situation. The two positions are absolutism and relativism.",
        "<p>Decide which position says the same principles hold everywhere and always.</p>",
    ),
    q="<p>Ethical absolutism holds that:</p>",
    alternativer=[
        R("Eternal, universally applicable moral principles exist"),
        F("Morality is context-dependent and subjective",
          "This is the opposite position in the lecture's first split."),
        F("Only outcomes decide what is right",
          "This describes one branch of theories, not the position as a whole."),
        F("Ethical judgements follow from quick moral intuitions and emotion",
          "This is a descriptive perspective on how people decide."),
    ],
    kort="<p><b>Eternal, universally applicable moral principles exist.</b> Relativism holds "
         "that morality is context-dependent and subjective.</p>",
    full="<p>Lecture 2 first splits normative theories by whether morality is universal. "
         "Ethical absolutism holds that there are eternal, universally applicable moral "
         "principles. Ethical relativism holds that morality is context-dependent and "
         "subjective. Absolutist theories then split into consequentialist theories, which "
         "judge outcomes and non-consequentialist theories, which judge principles.</p>"
         "<p><b>Remember:</b> absolutism is universal, relativism is context-dependent.</p>",
)

statisk(
    "eti-k02", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: consequentialist and non-consequentialist theories.",
        "Consequentialist theories judge an act by its outcomes. Non-consequentialist "
        "theories judge it by the motivation or principle behind it.",
        "<p>For each theory ask whether it looks at results or at principles, duties and "
        "character.</p>",
    ),
    q="<p>Which of these is a consequentialist theory?</p>",
    alternativer=[
        R("Ethical egoism"),
        F("Ethics of duty", "Ethics of duty judges the principle behind an act."),
        F("Rights and justice", "Rights and justice is grouped with the theories of principle."),
        F("Virtue ethics", "Virtue ethics is about character and is grouped under relativism."),
    ],
    kort="<p><b>Ethical egoism.</b> It judges by outcomes for oneself, so it is "
         "consequentialist.</p>",
    full="<p>The lecture places two theories under consequentialism: ethical egoism and "
         "utilitarianism. Both judge by outcomes. They differ only in whose outcomes count: "
         "one's own or everyone's. Ethics of duty and rights and justice are "
         "non-consequentialist. Virtue ethics is one of the four contemporary theories "
         "grouped under relativism.</p><p><b>Remember:</b> egoism and utilitarianism judge "
         "outcomes.</p>",
)

statisk(
    "eti-k03", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: Kant's categorical imperative.",
        "The categorical imperative says: act only on principles that could become a "
        "universal law. It is not about outcomes at all.",
        "<p>Find the theory whose focus is what you are obliged to do, whatever the result.</p>",
    ),
    q="<p>The categorical imperative is the guiding tenet of:</p>",
    alternativer=[
        R("Ethics of duty"),
        F("Utilitarianism", "Utilitarianism is guided by the best total outcome."),
        F("Ethical egoism", "Ethical egoism is guided by one's own self-interest."),
        F("Ethics of care", "Ethics of care is guided by significant relationships."),
    ],
    kort="<p><b>Ethics of duty.</b> Kant's test is whether the principle could become a "
         "universal law.</p>",
    full="<p>Ethics of duty is a non-consequentialist theory. Its guiding tenet is Kant's "
         "categorical imperative: act according to principles that should become a universal "
         "law. In the Tesla case a Kantian asks whether every firm could ignore orders it "
         "disagrees with. It could not, so the act is wrong whatever the outcome.</p>"
         "<p><b>Remember:</b> categorical imperative means ethics of duty, Kant.</p>",
)

statisk(
    "eti-k04", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the four contemporary theories grouped under relativism.",
        "Each of the four theories has one focus word: character, relationships, deliberation "
        "or moral impulse.",
        "<p>Match each focus word to its theory and pick the one for ethics of care.</p>",
    ),
    q="<p>Ethics of care focuses on:</p>",
    alternativer=[
        R("Relationships"),
        F("Character", "Character is the focus of virtue ethics."),
        F("Deliberation", "Deliberation is the focus of discourse ethics."),
        F("Moral impulse", "Moral impulse is the focus of postmodern ethics."),
    ],
    kort="<p><b>Relationships.</b> Our first responsibility is to our significant "
         "relationships.</p>",
    full="<p>Ethics of care says our first responsibility is to our significant "
         "relationships. People are seen as relational and interdependent. The other three "
         "theories under relativism are virtue ethics (character), discourse ethics "
         "(deliberation) and postmodern ethics (moral impulse). In the Telenor case, ethics "
         "of care asks what the firm owes local employees and customers.</p>"
         "<p><b>Remember:</b> care means relationships.</p>",
)

statisk(
    "eti-k05", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the four contemporary theories grouped under relativism.",
        "One of the theories is about the process: how people reach agreement when they "
        "disagree about what is right.",
        "<p>Look for the theory whose name refers to talking and arguing.</p>",
    ),
    q="<p>Which theory resolves conflicts through honest, open exchange and argument?</p>",
    alternativer=[
        R("Discourse ethics"),
        F("Virtue ethics", "Virtue ethics is about striving to be a good person."),
        F("Postmodern ethics", "Postmodern ethics relies on an innate moral impulse."),
        F("Ethics of duty", "Ethics of duty tests principles against a universal law."),
    ],
    kort="<p><b>Discourse ethics.</b> Its focus is deliberation: conflict resolution through "
         "honest, open exchange.</p>",
    full="<p>Discourse ethics is deliberative. It holds that conflicts are resolved through "
         "honest, open exchange and discussion among rational individuals who can settle "
         "disagreements by a process of argumentation. It is one of four theories the lecture "
         "groups under relativism, with virtue ethics, ethics of care and postmodern "
         "ethics.</p><p><b>Remember:</b> discourse means deliberation.</p>",
)

statisk(
    "eti-k06", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: normative against descriptive ethical theories.",
        "Business ethics offers two kinds of theory. One kind says what is right. The other "
        "kind explains what people really do and what influences them.",
        "<p>Decide which kind prescribes and which kind explains.</p>",
    ),
    q="<p>Descriptive ethical theories describe:</p>",
    alternativer=[
        R("How ethical decisions are actually made"),
        F("What is morally right or wrong", "Saying what is right is the job of the other kind of theory."),
        F("Which moral principles are universal", "This is a question within normative ethics."),
        F("How regulators enforce ethical codes in business", "Enforcement is not what these theories are about."),
    ],
    kort="<p><b>How ethical decisions are actually made.</b> Normative theories say what is "
         "right.</p>",
    full="<p>Descriptive ethical theories describe how ethical decisions are actually made in "
         "business and explain what factors influence the process and outcomes. The lecture "
         "sorts those factors into individual and situational factors. Normative theories do "
         "something else: they give rules and principles that determine right and wrong.</p>"
         "<p><b>Remember:</b> normative says what is right, descriptive says how people "
         "decide.</p>",
)

statisk(
    "eti-k07", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the four-stage framework for ethical decision-making.",
        "The framework (Crane et al. 2019, based on Rest 1986 and Jones 1991) has four stages "
        "that follow each other. A person can fail at any of them.",
        "<p>Ask what must happen before anyone can judge, intend or act.</p>",
    ),
    q="<p>Which stage comes first in the ethical decision-making framework?</p>",
    alternativer=[
        R("Recognise the moral issue"),
        F("Make a moral judgement", "A judgement needs something to judge first."),
        F("Establish moral intent", "Intent follows after a judgement has been made."),
        F("Engage in moral behaviour", "Behaviour is the last stage."),
    ],
    kort="<p><b>Recognise the moral issue.</b> Then judgement, intent and behaviour.</p>",
    full="<p>The framework has four stages: recognise the moral issue, make a moral "
         "judgement, establish moral intent and engage in moral behaviour. Individual and "
         "situational factors influence every stage. Low moral intensity makes it less "
         "likely that an issue is recognised as moral at all, so the process can fail at the "
         "very first stage.</p><p><b>Remember:</b> recognise, judge, intend, behave.</p>",
)

statisk(
    "eti-k08", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: Kohlberg's levels of cognitive moral development.",
        "There are three levels with two stages each. What changes from level to level is "
        "what defines right.",
        "<p>Place the three sources of right in order: self, others, principles.</p>",
    ),
    q="<p>At the conventional level of cognitive moral development, right is defined by:</p>",
    alternativer=[
        R("The expectations of peers and society"),
        F("Rewards and punishment", "This defines right at the lowest level."),
        F("Self-chosen universal principles", "This defines right at the highest stage."),
        F("One's own immediate interests", "This belongs to the second stage of the lowest level."),
    ],
    kort="<p><b>The expectations of peers and society.</b> Stage 3 is about immediate peers "
         "and stage 4 about society more broadly.</p>",
    full="<p>Cognitive moral development has three levels. Pre-conventional: right is what "
         "is rewarded and not punished (stage 1) or what serves my immediate interests "
         "(stage 2). Conventional: right is what my peers expect (stage 3) or what society "
         "expects (stage 4). Post-conventional: right upholds basic rights and contracts "
         "(stage 5) or follows self-chosen universal principles (stage 6).</p>"
         "<p><b>Remember:</b> punishment, then expectations, then principles.</p>",
)

statisk(
    "eti-k09", tema="etikk", type="fakta",
    hjelp=hjelp3(
        "Topic: the author behind moral intensity.",
        "Moral intensity is an issue-related situational factor. The lecture credits one "
        "author with the claim that it varies with six factors.",
        "<p>Match each author to a concept: decision perspectives, CSR views, moral muteness "
        "and moral intensity.</p>",
    ),
    q="<p>Who proposed that the moral intensity of an issue varies with six factors?</p>",
    alternativer=[
        R("Jones (1991)"),
        F("Schwartz (2016)", "Schwartz contrasts the rationalist and intuitionist perspectives."),
        F("Bénabou and Tirole (2010)", "They identify three economic views on CSR."),
        F("Bird and Waters (1989)", "They are the source for moral muteness."),
    ],
    kort="<p><b>Jones (1991).</b> The six factors include magnitude of consequences, social "
         "consensus and proximity.</p>",
    full="<p>Jones (1991) proposes that the intensity of an issue varies with six factors: "
         "magnitude of consequences, social consensus, probability of effect, temporal "
         "immediacy, proximity and concentration of effect. The other names belong "
         "elsewhere: Schwartz (2016) on decision perspectives, Bird and Waters (1989) on "
         "moral muteness and Bénabou and Tirole (2010) on CSR.</p><p><b>Remember:</b> moral "
         "intensity is Jones (1991).</p>",
)

statisk(
    "eti-k10", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the six factors of moral intensity.",
        "Moral intensity belongs to the issue itself. The six factors are about the size, "
        "likelihood, timing, closeness and spread of the consequences and about agreement.",
        "<p>Look for the option that describes a person and not the issue.</p>",
    ),
    q="<p>Which of these is not one of the six moral intensity factors?</p>",
    alternativer=[
        R("Locus of control"),
        F("Proximity", "Proximity is on the list of six."),
        F("Social consensus", "Social consensus is on the list of six."),
        F("Temporal immediacy", "Temporal immediacy is on the list of six."),
    ],
    kort="<p><b>Locus of control.</b> It is an individual factor: how far you believe you "
         "control events in your life.</p>",
    full="<p>The six moral intensity factors are magnitude of consequences, social "
         "consensus, probability of effect, temporal immediacy, proximity and concentration "
         "of effect. Locus of control is not among them. It is an individual factor, the "
         "extent to which one believes to have control over events in life. Moral intensity "
         "is a situational, issue-related factor.</p><p><b>Remember:</b> locus of control "
         "describes the person, moral intensity describes the issue.</p>",
)

statisk(
    "eti-k11", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: moral framing and moral language.",
        "Using moral language is likely to trigger moral thinking. The lecture names the "
        "opposite behaviour and gives three concerns behind it: harmony, efficiency and "
        "image of power and effectiveness.",
        "<p>Take the word mute literally.</p>",
    ),
    q="<p>Moral muteness refers to managers:</p>",
    alternativer=[
        R("Avoiding moral talk at work"),
        F("Exposing violations by their own company", "This describes whistleblowing."),
        F("Redescribing an act so it looks acceptable", "This describes rationalisation tactics."),
        F("Believing they control events in life", "This describes locus of control."),
    ],
    kort="<p><b>Avoiding moral talk at work.</b> Managers see moral talk as a threat to "
         "harmony, efficiency and their image of power and effectiveness.</p>",
    full="<p>Moral framing means the same dilemma is perceived differently depending on how "
         "it is framed and moral language is likely to trigger moral thinking. Moral "
         "muteness (Bird and Waters 1989) is the opposite: managers avoid moral talk because "
         "of perceived threats to harmony, efficiency and their image of power and "
         "effectiveness. The slide misspells the source as Walters.</p>"
         "<p><b>Remember:</b> moral muteness is staying silent about ethics.</p>",
)

statisk(
    "eti-k12", tema="etikk", type="fakta",
    hjelp=hjelp3(
        "Topic: the three economic views on CSR in Bénabou and Tirole.",
        "The three views differ in whose values drive the CSR: nobody's (it pays for itself), "
        "the stakeholders' or the managers'.",
        "<p>Ask who wants the spending and whose money pays for it.</p>",
    ),
    q="<p>In Bénabou and Tirole (2010), management spending other people's money on its own "
      "values is:</p>",
    alternativer=[
        R("Insider-initiated corporate philanthropy"),
        F("Delegated philanthropy", "Here the firm acts on the stakeholders' preferences."),
        F("Win-win", "Here CSR pays for itself and no ethical tension arises."),
        F("Denial of responsibility", "This is a rationalisation tactic, not a view on CSR."),
    ],
    kort="<p><b>Insider-initiated corporate philanthropy.</b> The lecture calls it an agency "
         "problem, not an ethical achievement.</p>",
    full="<p>Bénabou and Tirole (2010) identify three views. Win-win: CSR pays for itself "
         "through reputation, employee retention and lower risk. Delegated philanthropy: "
         "stakeholders have prosocial preferences and use the firm as a vehicle. "
         "Insider-initiated corporate philanthropy: management spends other people's money "
         "on its own values, which is an agency problem.</p><p><b>Remember:</b> ask whose "
         "values drive the CSR.</p>",
)

janei(
    "eti-j01", tema="etikk",
    q="<p>Is moral intensity an individual factor in ethical decision-making?</p>",
    ja=False,
    felle="<p>Individual factors describe the person. Moral intensity describes the issue.</p>",
    kort="<p><b>No.</b> Moral intensity is a situational factor, tied to the issue itself.</p>",
    full="<p>The lecture sorts influences into individual and situational factors. "
         "Individual factors include cognitive moral development, locus of control, personal "
         "values and personal integrity. Situational factors are issue-related (moral "
         "intensity and moral framing) or context-related (rewards, authority, culture). "
         "Moral intensity belongs to the problem, not the person.</p>"
         "<p><b>Remember:</b> moral intensity and moral framing are situational.</p>",
    hjelp=hjelp3(
        "Topic: individual against situational factors.",
        "Individual factors belong to the decision maker. Situational factors belong to the "
        "issue or the setting.",
        "<p>Ask whether moral intensity changes with the person or with the problem.</p>",
    ),
)

janei(
    "eti-j02", tema="etikk",
    q="<p>Does the rationalist perspective assume logical reasoning, akin to a calculation, "
      "before an ethical judgement?</p>",
    ja=True,
    felle="<p>Quick intuitions and emotion belong to the other perspective that Schwartz "
          "describes.</p>",
    kort="<p><b>Yes.</b> The rationalist perspective assumes reasoning first, then "
         "judgement.</p>",
    full="<p>Schwartz (2016) distinguishes two perspectives on ethical decision-making. The "
         "rationalist perspective is the common approach and assumes logical reasoning, akin "
         "to a calculation, before an ethical judgement. The intuitionist or sentimentalist "
         "perspective stresses intuition, emotion and quick moral intuitions.</p>"
         "<p><b>Remember:</b> rationalist means reasoning, intuitionist means quick moral "
         "intuitions.</p>",
    hjelp=hjelp3(
        "Topic: Schwartz (2016) on two types of ethical decision-making.",
        "One perspective sees decisions as reasoned. The other gives the main role to "
        "intuition, emotion or sentiment.",
        "<p>Read the name of the perspective and ask what it puts first.</p>",
    ),
)

janei(
    "eti-j03", tema="etikk",
    q="<p>Is virtue ethics grouped under ethical absolutism in the lecture?</p>",
    ja=False,
    felle="<p>The absolutist table holds only egoism, utilitarianism, ethics of duty and "
          "rights and justice.</p>",
    kort="<p><b>No.</b> The lecture groups virtue ethics under ethical relativism.</p>",
    full="<p>The lecture's two tables split the theories. Under ethical absolutism: ethical "
         "egoism and utilitarianism (consequentialist) and ethics of duty and rights and "
         "justice (non-consequentialist). Under ethical relativism: virtue ethics, ethics of "
         "care, discourse ethics and postmodern ethics. Virtue ethics focuses on character "
         "and striving to be a good person.</p><p><b>Remember:</b> virtue, care, discourse "
         "and postmodern sit under relativism.</p>",
    hjelp=hjelp3(
        "Topic: how the lecture groups the normative theories.",
        "Four theories sit in the absolutism table and four in the relativism table.",
        "<p>List the four absolutist theories and see whether virtue ethics is among them.</p>",
    ),
)

janei(
    "eti-j04", tema="etikk",
    q="<p>Does the Sarbanes-Oxley Act require US-listed companies to provide channels for "
      "anonymous reporting of violations?</p>",
    ja=True,
    felle="<p>The lecture names this act as its example of protection for whistleblowers.</p>",
    kort="<p><b>Yes.</b> The lecture uses it as the example of protection that whistleblowing "
         "needs.</p>",
    full="<p>Whistleblowing is when an employee intentionally exposes perceived ethical or "
         "legal violations by a company. It is the lecture's illustration of personal "
         "integrity, an individual factor. Such acts can require protection. The "
         "Sarbanes-Oxley Act requires US-listed companies to provide channels for anonymous "
         "reporting and several countries have specific whistleblower protection laws.</p>"
         "<p><b>Remember:</b> Sarbanes-Oxley means anonymous reporting channels.</p>",
    hjelp=hjelp3(
        "Topic: whistleblowing and personal integrity.",
        "Whistleblowing is an important way ethical issues are reported and policed, but the "
        "employee can need protection.",
        "<p>Recall which law the lecture names in this context.</p>",
    ),
)

janei(
    "eti-j05", tema="etikk",
    q="<p>Is appeal to higher loyalties one of the rationalisation tactics in the lecture?</p>",
    ja=True,
    felle="<p>The tactic of saying you did it to protect the team is on the lecture's list.</p>",
    kort="<p><b>Yes.</b> It is one of six tactics that redescribe an act so it no longer "
         "looks wrong.</p>",
    full="<p>Rationalisation tactics are part of moral framing. The six are denial of "
         "responsibility, denial of injury, denial of victim, social weighting, appeal to "
         "higher loyalties and the metaphor of the ledger. Appeal to higher loyalties sounds "
         "like: I did it to protect the team.</p><p><b>Remember:</b> three denials, social "
         "weighting, higher loyalties and the ledger.</p>",
    hjelp=hjelp3(
        "Topic: rationalisation tactics under moral framing.",
        "The tactics redescribe an act so it no longer looks wrong. The lecture lists six of "
        "them.",
        "<p>Run through the six tactics and check the list.</p>",
    ),
)

# =====================================================================
# eksternaliteter · forelesning 3
# =====================================================================

statisk(
    "ext-k01", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the definition of an externality.",
        "An externality is a positive or negative effect. What makes it external is who it "
        "lands on.",
        "<p>Ask which group stands outside the deal between producer and buyer.</p>",
    ),
    q="<p>An externality is an effect on agents who are:</p>",
    alternativer=[
        R("Not involved in producing or consuming the product"),
        F("Shareholders of the producing firm", "Shareholders are a party to the production."),
        F("Buyers of the product", "Buyers consume the product, so they are inside the deal."),
        F("Employees of the producing firm", "Employees take part in the production."),
    ],
    kort="<p><b>Not involved in producing or consuming the product.</b> The effect lands "
         "outside the deal.</p>",
    full="<p>Lecture 3 defines an externality as a positive or negative effect on agents not "
         "involved in the production or consumption of the product or service. Because it "
         "lands outside the deal, the price ignores it. A cost that the firm or its own "
         "customers bear is not an externality. In the Velsicol case the harm falls on "
         "people who neither make nor buy the pesticides.</p><p><b>Remember:</b> external "
         "means outside production and consumption.</p>",
)

statisk(
    "ext-k02", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: market failure.",
        "In a free-market economy prices are set by supply and demand without government "
        "intervention. When prices leave out an effect, something goes wrong with the "
        "allocation.",
        "<p>Separate the definition of a free market from the definition of its failure.</p>",
    ),
    q="<p>Market failure means that the free market:</p>",
    alternativer=[
        R("Fails to allocate resources at the socially optimal level"),
        F("Sets prices without government intervention",
          "This is the definition of a free-market economy, not of its failure."),
        F("Passes all costs on to consumers", "Pass-on is about who pays a charge."),
        F("Produces too little of every good",
          "With a negative externality the market makes too much of the good."),
    ],
    kort="<p><b>Fails to allocate resources at the socially optimal level.</b> The result is "
         "a loss in social welfare.</p>",
    full="<p>Market failure is when the free market fails to allocate resources at the "
         "socially optimal level, which gives a loss in social welfare. Externalities are a "
         "cause: prices leave out the effect on outsiders. In the two-firm example both "
         "firms pick the polluting option and society ends at 140 where 150 was "
         "possible.</p><p><b>Remember:</b> market failure means allocation is not socially "
         "optimal.</p>",
)

statisk(
    "ext-k03", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the lecture's 2×2 of externality types.",
        "Externalities are sorted on two lines: production or consumption and negative or "
        "positive. The lecture gives one example in each of the four cells.",
        "<p>Ask whether the harm comes from making the product or from using it.</p>",
    ),
    q="<p>In the lecture's 2×2 of externalities, smoking is an example of a:</p>",
    alternativer=[
        R("Negative consumption externality"),
        F("Negative production externality", "The lecture's example in this cell is pollution."),
        F("Positive consumption externality", "The lecture's example in this cell is vaccines."),
        F("Positive production externality", "The lecture's example in this cell is R&amp;D."),
    ],
    kort="<p><b>Negative consumption externality.</b> The harm to others comes from using "
         "the product.</p>",
    full="<p>The 2×2 has four cells. Negative production: pollution. Positive production: "
         "R&amp;D. Negative consumption: smoking. Positive consumption: vaccines. Smoking "
         "harms others when the product is used, not when it is made, so it sits in the "
         "consumption row.</p><p><b>Remember:</b> pollution, R&amp;D, smoking, "
         "vaccines.</p>",
)

statisk(
    "ext-k04", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the lecture's 2×2 of externality types.",
        "A positive externality is a benefit to outsiders. A production externality arises "
        "from what the firm does, not from how the product is used.",
        "<p>Look for a firm activity whose benefits spill over to others.</p>",
    ),
    q="<p>Which is the lecture's example of a positive production externality?</p>",
    alternativer=[
        R("R&amp;D"),
        F("Vaccines", "Vaccines are the example of a positive consumption externality."),
        F("Pollution", "Pollution is the example of a negative production externality."),
        F("Smoking", "Smoking is the example of a negative consumption externality."),
    ],
    kort="<p><b>R&amp;D.</b> The benefit to others arises from what the firm does.</p>",
    full="<p>In the lecture's 2×2 the positive production cell holds R&amp;D. The benefit "
         "spills over to agents outside the deal. The other cells are pollution (negative "
         "production), smoking (negative consumption) and vaccines (positive consumption). "
         "By the same logic as for negative externalities, the market makes too little of a "
         "good with a positive externality.</p><p><b>Remember:</b> R&amp;D is positive "
         "production, vaccines are positive consumption.</p>",
)

statisk(
    "ext-k05", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the supply and demand diagram with a negative production externality.",
        "Supply is the marginal production cost. The marginal societal cost curve lies above "
        "it. The market settles where demand meets supply and the social optimum is where "
        "demand meets marginal societal cost.",
        "<p>Compare Q<sub>e</sub> with Q<sub>so</sub> in the diagram.</p>",
    ),
    q="<p>With a negative production externality, the free-market quantity is:</p>",
    alternativer=[
        R("Above the socially optimal quantity"),
        F("Below the socially optimal quantity", "This is the direction for a positive externality."),
        F("Equal to the socially optimal quantity", "Then no market failure would arise."),
        F("Set by the marginal societal cost", "The market settles on the producer's own cost."),
    ],
    kort="<p><b>Above the socially optimal quantity.</b> The good is too cheap, so buyers "
         "take too much of it.</p>",
    full="<p>The producer prices only its own cost. The gap between marginal societal cost "
         "and marginal production cost appears in nobody's price. So the price is too low "
         "(P<sub>e</sub> below P<sub>so</sub>) and the quantity too high (Q<sub>e</sub> "
         "above Q<sub>so</sub>). Every unit between the two quantities costs society more "
         "than it is worth to the buyer.</p><p><b>Remember:</b> negative externality: price "
         "too low, quantity too high.</p>",
)

statisk(
    "ext-k06", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the enlarged production function.",
        "The enlarged function q + w = F(K, L, N, S, H; r, e) adds waste and natural, social "
        "and human capital to the neoclassical Q = F(K, L).",
        "<p>Ask why the price of a product misses these extra terms.</p>",
    ),
    q="<p>The root cause of externalities is that waste and natural capital use are:</p>",
    alternativer=[
        R("Not physically embodied in the product"),
        F("Not reported to the tax authorities", "Tax reporting is not part of the argument."),
        F("Already taxed by governments", "A tax would internalise the effect, not cause it."),
        F("Fully reflected in market prices", "Then no externality would exist."),
    ],
    kort="<p><b>Not physically embodied in the product.</b> So they do not show up in its "
         "price.</p>",
    full="<p>The neoclassical production function Q = F(K, L) turns capital and labour into "
         "output. The enlarged function, based on ecological economics, adds waste and the "
         "use of natural, social and human capital. These are not physically embodied in the "
         "product, so they do not show up in its price. The lecture calls this the root "
         "cause of externalities.</p><p><b>Remember:</b> not embodied in the product means "
         "not in the price.</p>",
)

statisk(
    "ext-k07", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: internalisation of externalities.",
        "Internalisation brings the costs or benefits of external effects into the decisions "
        "and prices of the parties involved in the activity.",
        "<p>Ask who should end up carrying the cost once it is inside the price.</p>",
    ),
    q="<p>Internalisation of externalities aims to make:</p>",
    alternativer=[
        R("Those responsible bear the costs of their actions"),
        F("The government bear the costs of the damage", "That would leave the cost outside the firm's decision."),
        F("Affected third parties bear the costs", "That is the situation before internalisation."),
        F("Investors sell all their shares in heavily polluting firms", "Exit is an investor choice, not the aim in the definition."),
    ],
    kort="<p><b>Those responsible bear the costs of their actions.</b> Or enjoy the "
         "benefits, for a positive externality.</p>",
    full="<p>Internalisation is the process of incorporating the costs or benefits of "
         "external effects into the decision-making and pricing of the parties involved. "
         "The aim is to make those responsible bear the costs, or enjoy the benefits, of "
         "their actions. In the two-firm example, a firm that must pay the 10 it imposes on "
         "the other switches to the clean option.</p><p><b>Remember:</b> internalisation "
         "means the polluter pays.</p>",
)

statisk(
    "ext-k08", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: who can push internalisation.",
        "The lecture lists five groups: government, civil society, investors, corporates and "
        "consumers. Each has its own tools.",
        "<p>Ask which group has the power to set rules and prices for everyone.</p>",
    ),
    q="<p>Taxes, quotas and subsidies are internalisation tools used by:</p>",
    alternativer=[
        R("Government"),
        F("Civil society", "Civil society works through media attention."),
        F("Investors", "Investors work through investment and lending strategy and engagement."),
        F("Consumers", "Consumers work through buying sustainable products and services."),
    ],
    kort="<p><b>Government.</b> Its tools are taxes, quotas, subsidies and awareness "
         "campaigns.</p>",
    full="<p>Five groups can push internalisation. Government: taxes, quotas, subsidies and "
         "campaigns to raise awareness. Civil society: media attention. Investors: "
         "externalities in investment and lending strategy and engagement with corporates. "
         "Corporates: costs of externalities in business practices. Consumers: buying "
         "sustainable products. Innovation by competitors can also force it.</p>"
         "<p><b>Remember:</b> taxes, quotas and subsidies belong to government.</p>",
)

statisk(
    "ext-k09", tema="eksternaliteter", type="fakta",
    hjelp=hjelp3(
        "Topic: the internalisation spectrum of Unerman, Bebbington and O'Dwyer.",
        "The spectrum runs from an unrecognised externality through recognition and "
        "voluntary initiatives to mandatory partial internalisation and then full "
        "internalisation.",
        "<p>Ask which measure leaves no part of the impact outside the firm.</p>",
    ),
    q="<p>In Unerman, Bebbington and O'Dwyer (2018), full internalisation comes through:</p>",
    alternativer=[
        R("A legislative ban"),
        F("Voluntary initiatives", "Voluntary initiatives are an earlier step on the spectrum."),
        F("Taxes and fines", "Taxes and fines internalise only part of the impact."),
        F("Media attention", "Media attention is a tool of civil society, not the last step."),
    ],
    kort="<p><b>A legislative ban.</b> Taxes and fines are mandatory internalisation of only "
         "part of the impact.</p>",
    full="<p>Internalisation is a spectrum, not a switch. The steps are: an unrecognised "
         "externality; risks and opportunities recognised as values and science change; "
         "voluntary initiatives; mandatory internalisation of part of the impact through "
         "taxes and fines; and full internalisation through a legislative ban.</p>"
         "<p><b>Remember:</b> the last step on the spectrum is a ban.</p>",
)

statisk(
    "ext-k10", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the three limitations to internalising externalities.",
        "The lecture names three limitations. One is about borders, one about what outsiders "
        "can verify and one about politics.",
        "<p>Ask which limitation is about where a regulation applies.</p>",
    ),
    q="<p>Firms shifting production to regions with weaker regulation illustrates:</p>",
    alternativer=[
        R("Territoriality of jurisdiction"),
        F("Information asymmetry", "This limitation is about greenwashing."),
        F("Political frictions", "This limitation is about policy uncertainty and lobbying."),
        F("Moral hazard", "Moral hazard is not one of the three limitations."),
    ],
    kort="<p><b>Territoriality of jurisdiction.</b> A regulation only reaches as far as the "
         "regulator's territory.</p>",
    full="<p>The first limitation is territoriality of jurisdiction: firms can shift "
         "production to regions with weaker regulation. The lecture's evidence is Bartram, "
         "Hou and Kim (2022): after California adopted cap-and-trade in 2013, firms shifted "
         "production and emissions to other states. The other two limitations are "
         "information asymmetry (greenwashing) and political frictions.</p>"
         "<p><b>Remember:</b> relocation means territoriality.</p>",
)

statisk(
    "ext-k11", tema="eksternaliteter", type="fakta",
    hjelp=hjelp3(
        "Topic: Duchin, Gao and Xu on how public firms look greener.",
        "The study is the lecture's evidence for the information asymmetry limitation. "
        "Private firms are much less monitored than public firms.",
        "<p>Ask how a public firm can shrink its own footprint without the pollution "
        "stopping.</p>",
    ),
    q="<p>According to Duchin, Gao and Xu (2024), public firms commonly become greener by:</p>",
    alternativer=[
        R("Selling polluting assets to private firms"),
        F("Shifting production to other states", "This is the finding of another study, on California."),
        F("Spending more on pro-climate lobbying", "Lobbying is the subject of another study."),
        F("Paying a carbon tax on emissions", "A tax is a government tool, not the study's finding."),
    ],
    kort="<p><b>Selling polluting assets to private firms.</b> The buyers are much less "
         "monitored, so the pollution moves and does not stop.</p>",
    full="<p>Duchin, Gao and Xu (2024) show that one common way for public firms to become "
         "greener is to sell polluting assets to private firms, which are much less "
         "monitored. The seller's footprint shrinks, but the plant keeps running. The "
         "lecture files this under information asymmetry and greenwashing, next to the "
         "banned Shell adverts.</p><p><b>Remember:</b> a greener firm is not the same as "
         "lower total emissions.</p>",
)

statisk(
    "ext-k12", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the integrated value approach of Schoenmaker and Schramade.",
        "The approach measures a production process on three kinds of value at once. "
        "External costs enter as negative numbers.",
        "<p>Recall the three letters that add up to I.</p>",
    ),
    q="<p>Integrated value is:</p>",
    alternativer=[
        R("The sum of financial, social and environmental value"),
        F("Financial value after taxes", "This leaves out two of the three components."),
        F("The present value of future dividends", "This is the share price in ordinary finance."),
        F("Social and environmental value alone", "This leaves out the financial component."),
    ],
    kort="<p><b>The sum of financial, social and environmental value.</b> I = F + S + E.</p>",
    full="<p>Integrated value is I = F + S + E. External costs enter S and E as negative "
         "numbers. In the lecture's example the original process has I = 15 − 3 − 3 = 9 and "
         "the optimised process has I = 14 − 1 − 1 = 12: financial value falls by 1 and "
         "integrated value rises by 3. Optimising I is the SF 2.0 objective.</p>"
         "<p><b>Remember:</b> I = F + S + E.</p>",
)

janei(
    "ext-j01", tema="eksternaliteter",
    q="<p>Does a negative production externality make the free-market price too high?</p>",
    ja=False,
    felle="<p>Someone else pays part of the cost, so think about what that does to the "
          "producer's price.</p>",
    kort="<p><b>No.</b> The price is too low, because the external cost is in nobody's "
         "price.</p>",
    full="<p>With a negative production externality the producer prices only its own cost. "
         "The marginal societal cost lies above supply, so the market price is below the "
         "socially optimal price and the quantity is above the socially optimal quantity. "
         "The good is too cheap and too much of it is made.</p><p><b>Remember:</b> price "
         "too low, quantity too high.</p>",
    hjelp=hjelp3(
        "Topic: the direction of the distortion from a negative production externality.",
        "The market settles where demand meets marginal production cost. The social optimum "
        "is where demand meets marginal societal cost, which lies above.",
        "<p>Compare P<sub>e</sub> with P<sub>so</sub> in the diagram.</p>",
    ),
)

janei(
    "ext-j02", tema="eksternaliteter",
    q="<p>Is consumer behaviour one of the three sources of uncertainty about internalisation "
      "named in the lecture?</p>",
    ja=True,
    felle="<p>The lecture's three sources include how buyers act and what they prefer.</p>",
    kort="<p><b>Yes.</b> The three are technology, policy and consumer behaviour and "
         "preferences.</p>",
    full="<p>Nobody knows when, or how hard, an externality will be internalised. The "
         "lecture names three sources of uncertainty: technology, policy and consumer "
         "behaviour and preferences. Two tools handle them: scenario analysis and stress "
         "testing. For climate the lecture uses the scenarios of the Network for Greening "
         "the Financial System.</p><p><b>Remember:</b> technology, policy, consumers.</p>",
    hjelp=hjelp3(
        "Topic: sources of uncertainty when measuring the effect of internalisation.",
        "The lecture names three sources of uncertainty before it turns to scenario analysis "
        "and stress testing.",
        "<p>List the three and check whether buyers are among them.</p>",
    ),
)

janei(
    "ext-j03", tema="eksternaliteter",
    q="<p>Are stranded assets assets that lose financial value when an old process becomes "
      "obsolete?</p>",
    ja=True,
    felle="<p>Once others make the firm pay for its externalities, the old process and its "
          "assets are hit.</p>",
    kort="<p><b>Yes.</b> When externalities are charged to the firm, the old process becomes "
         "obsolete and its assets lose financial value.</p>",
    full="<p>In the integrated value approach, government (taxation, regulation), employees "
         "(strikes, talent drain) or the public (reputation, customer strikes) can make a "
         "firm pay for its externalities. The old process then becomes obsolete and its "
         "assets become stranded assets that lose financial value. To avoid that, a firm "
         "may internalise before others force it to.</p><p><b>Remember:</b> stranded assets "
         "lose value when internalisation arrives.</p>",
    hjelp=hjelp3(
        "Topic: stranded assets in the integrated value approach.",
        "A firm may give up some financial value today to protect itself against "
        "externalities being charged to it later.",
        "<p>Ask what happens to the assets tied to a process nobody can run profitably any "
        "more.</p>",
    ),
)

janei(
    "ext-j04", tema="eksternaliteter",
    q="<p>Do Leippold, Sautner and Yu (2024) find that firms on average spend more on "
      "pro-climate than on anti-climate lobbying?</p>",
    ja=False,
    felle="<p>The two averages in the study are USD 277k and USD 185k a year. Check which "
          "belongs to which side.</p>",
    kort="<p><b>No.</b> Firms spend on average USD 277k a year on anti-climate lobbying and "
         "USD 185k on pro-climate lobbying.</p>",
    full="<p>Leippold, Sautner and Yu (2024) are the lecture's evidence for political "
         "frictions, the third limitation to internalisation. Firms spend on average USD "
         "277k a year on anti-climate lobbying and USD 185k on pro-climate lobbying. So "
         "more money goes to working against climate policy than for it.</p>"
         "<p><b>Remember:</b> anti-climate lobbying is the larger amount.</p>",
    hjelp=hjelp3(
        "Topic: lobbying as a political friction.",
        "The study compares average yearly spending on lobbying for and against climate "
        "policy.",
        "<p>Recall which of the two averages is larger.</p>",
    ),
)

janei(
    "ext-j05", tema="eksternaliteter",
    q="<p>In the Air France-KLM case, does a higher pass-on rate increase the EBIT hit from a "
      "carbon charge?</p>",
    ja=False,
    felle="<p>Pass-on means customers pay part of the charge through higher fares.</p>",
    kort="<p><b>No.</b> The more of the charge the airline passes on to customers, the "
         "smaller the EBIT hit.</p>",
    full="<p>The case puts a carbon price on the airline's emissions: charge = carbon price "
         "× emissions. The EBIT hit is the charge × (1 − pass-on rate). At 0% pass-on the "
         "hit is the full charge and at 100% it is zero. Pass-on is likely low in a "
         "price-competitive industry.</p><p><b>Remember:</b> higher pass-on, smaller EBIT "
         "hit.</p>",
    hjelp=hjelp3(
        "Topic: the carbon charge in the Air France-KLM case.",
        "The EBIT hit depends on the size of the charge and on how much of it the airline "
        "can move to customers through higher fares.",
        "<p>Compare the hit at 0% pass-on with the hit at 100% pass-on.</p>",
    ),
)
