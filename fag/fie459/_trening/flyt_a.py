# -*- coding: utf-8 -*-
"""Flyt FIE459, pakke A: eksamenslike spørsmål som fyller begrepshullene i
   forelesning 1 til 3 (temaene sf, etikk og eksternaliteter).

   Laget 10. desember 2026. Flyt trekker bare eksamenslike spørsmål (sant/usant,
   ja/nei, korte flervalg og del III-stil). Hvert begrep i _begrep_a.json skal ha
   minst ett ja/nei eller sant/usant og to flervalg. Denne modulen fyller det som
   manglet etter kort_a.py og tf_a.py:

     <prefiks>kNN  korte flervalg (stil 2), nummereringen fortsetter etter kort_a.py
     <prefiks>jNN  ja/nei (stil 1), fortsetter etter kort_a.py
     <prefiks>dNN  del III-stil (stil 3): halvparten kort scenario, halvparten
                   skille mellom to nære begreper

   Kilder: k1 til k3 i manualen og foilteksten til forelesning 1 til 3.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 8."""
from trening_lib import *  # noqa: F401,F403

# =====================================================================
# sf · forelesning 1
# =====================================================================

# --- finance in a nutshell ---
statisk(
    "sf-k13", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the investment decision in finance in a nutshell.",
        "Lecture 1 states one rule for investment decisions, based on discounting a project's "
        "cash flows at the required return and subtracting the investment.",
        "<p>Ask what the discounted cash flows minus the investment must be before a firm "
        "goes ahead.</p>",
    ),
    q="<p>In traditional finance, a firm should invest in a project when:</p>",
    alternativer=[
        R("Its net present value is above zero"),
        F("Cost of equity rises with leverage",
          "That is Modigliani and Miller Proposition II, a financing result."),
        F("The project's beta is below one",
          "Beta measures risk in the CAPM. It is not the investment rule."),
        F("Dividends exceed retained earnings",
          "Dividend policy is not the rule for choosing investments."),
    ],
    kort="<p><b>Its net present value is above zero.</b> Invest if NPV &gt; 0: the discounted "
         "cash flows exceed the investment.</p>",
    full="<p>Finance in a nutshell splits corporate finance into investment decisions, "
         "financing decisions and the principal-agent problem. The investment rule is to "
         "invest if NPV &gt; 0, where NPV is the cash flows discounted at the required "
         "return minus the investment I. Sustainable finance keeps this logic and changes "
         "the inputs, for example the cash flows once an externality is charged.</p>"
         "<p><b>Remember:</b> invest if NPV &gt; 0.</p>",
)

statisk(
    "sf-k14", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the CAPM slide in finance in a nutshell.",
        "The slide links expected return to beta and adds a warning about how often assets "
        "are clearly mispriced.",
        "<p>Ask what «no free lunch» says about bargains in the market.</p>",
    ),
    q="<p>In finance, “no free lunch” means that:</p>",
    alternativer=[
        R("Assets that are obvious bargains are rare"),
        F("Higher returns come without extra risk",
          "This is the opposite: higher returns usually come only with greater risk."),
        F("Capital structure does not affect value",
          "That is Modigliani and Miller Proposition I."),
        F("ESG funds earn a risk-free premium",
          "Nothing in lecture 1 says ESG is a free source of return."),
    ],
    kort="<p><b>Assets that are obvious bargains are rare.</b> The CAPM slide says it is rare to "
         "find assets so mispriced that they are obvious bargains.</p>",
    full="<p>The CAPM, E(R<sub>i</sub>) = R<sub>f</sub> + β<sub>i</sub>[E(R<sub>m</sub>) − "
         "R<sub>f</sub>], links expected return to risk. The slide adds that it is rare to find "
         "assets so mispriced as to be obvious bargains: no free lunch. The manual uses the "
         "same idea against any claim that ESG gives extra return for free.</p>"
         "<p><b>Remember:</b> no free lunch, so bargains are rare.</p>",
)

janei(
    "sf-j06", tema="sf",
    q="<p>Is a share's price the present value of its expected future dividends?</p>",
    ja=True,
    felle="<p>The shareholder value slide writes P<sub>0</sub> as a sum of discounted "
          "dividends per share.</p>",
    kort="<p><b>Yes.</b> P<sub>0</sub> is the sum of future dividends per share discounted at "
         "the cost of capital.</p>",
    full="<p>Lecture 1 says shareholders are the ultimate owners and the objective of the "
         "corporation is to maximise value for them. Share value is written as "
         "P<sub>0</sub> = Σ D<sub>i</sub> / (1 + r)<sup>i</sup>: the present value of future "
         "dividends at the required return.</p><p><b>Remember:</b> P<sub>0</sub> is the "
         "present value of dividends.</p>",
    hjelp=hjelp3("Topic: shareholder value in finance in a nutshell.",
                 "The lecture writes share value with a discounting formula.",
                 "<p>Recall what is discounted in the P<sub>0</sub> formula.</p>"),
)

# --- Modigliani-Miller propositions ---
statisk(
    "sf-k15", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: Modigliani and Miller's two propositions.",
        "Proposition I is about firm value and capital structure. Proposition II is about how "
        "the return shareholders demand changes when the firm uses more debt.",
        "<p>Think about what happens to the risk borne by shareholders when debt is added.</p>",
    ),
    q="<p>Modigliani and Miller Proposition II states that the cost of equity:</p>",
    alternativer=[
        R("Rises linearly with leverage"),
        F("Falls as the firm adds debt",
          "Debt makes the equity claim riskier, so this goes the wrong way."),
        F("Is independent of capital structure",
          "Independence of capital structure is Proposition I. It is about firm value."),
        F("Equals the risk-free rate",
          "Equity is risky, so its cost is above the risk-free rate."),
    ],
    kort="<p><b>Rises linearly with leverage.</b> More debt makes equity riskier, so "
         "shareholders demand a higher return.</p>",
    full="<p>Proposition I: in a perfect capital market, firm value does not depend on "
         "capital structure. Proposition II: the cost of equity is a linear function of "
         "leverage. It rises to offset the extra risk borne by equity holders. The two fit "
         "together: cheaper debt is offset by dearer equity, so value is unchanged.</p>"
         "<p><b>Remember:</b> MM I is about value, MM II is about the cost of equity.</p>",
)

statisk(
    "sf-k16", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the condition behind Modigliani and Miller Proposition I.",
        "Lecture 1 gives one condition under which capital structure does not matter and then "
        "lists factors that make it matter in reality.",
        "<p>Sort the options into the condition and the real-world frictions.</p>",
    ),
    q="<p>Modigliani and Miller Proposition I holds under which condition?</p>",
    alternativer=[
        R("A perfect capital market"),
        F("High bankruptcy costs", "Bankruptcy costs are a friction that makes financing matter."),
        F("Information asymmetry", "Information asymmetry is a friction that makes financing matter."),
        F("Corporate taxes", "Taxes are a friction that makes financing matter."),
    ],
    kort="<p><b>A perfect capital market.</b> Taxes, bankruptcy costs and information "
         "asymmetry are the frictions that make financing matter in reality.</p>",
    full="<p>Proposition I says that in a perfect capital market firm value is independent "
         "of capital structure. The lecture then lists taxes, bankruptcy costs, information "
         "asymmetry and other factors that influence capital structure in reality. The "
         "manual notes that these frictions are the opening for sustainability to affect the "
         "cost of capital.</p><p><b>Remember:</b> MM I needs a perfect capital market.</p>",
)

# --- principal-agent problem ---
statisk(
    "sf-k17", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the third block of finance in a nutshell.",
        "Managers act on behalf of investors and their priorities can differ. Lecture 1 names "
        "the problem and the thing at its core.",
        "<p>Ask which problem arises because one side knows more than the other.</p>",
    ),
    q="<p>Information asymmetry is at the core of:</p>",
    alternativer=[
        R("The principal-agent problem"),
        F("Modigliani and Miller Proposition I",
          "Proposition I assumes a perfect market, not hidden information."),
        F("The NPV rule", "The NPV rule is about which projects to invest in."),
        F("Double materiality", "Double materiality is about two directions of impact."),
    ],
    kort="<p><b>The principal-agent problem.</b> Managers (agents) know more than investors "
         "(principals), which gives adverse selection and moral hazard.</p>",
    full="<p>The principal-agent problem is a conflict in priorities between a person and "
         "the representative acting for them: managers act for investors. Lecture 1 says "
         "information asymmetry is at its core and splits it into adverse selection and moral "
         "hazard.</p><p><b>Remember:</b> information asymmetry is the core of the "
         "principal-agent problem.</p>",
)

statisk(
    "sf-k18", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: remedies for the principal-agent problem.",
        "Lecture 1 lists five ways to solve it: corporate governance, disclosure requirements, "
        "regulation, a form of independent checking and ratings.",
        "<p>Find the option that belongs on that list, not on another list from the "
        "lecture.</p>",
    ),
    q="<p>Which of these is a way to solve the principal-agent problem?</p>",
    alternativer=[
        R("Auditing"),
        F("Real options", "Real options are a tool for bringing ESG into valuation."),
        F("Negative screening", "Negative screening is an investment approach, not a remedy on the list."),
        F("Stress testing", "Stress testing deals with uncertainty in lecture 3."),
    ],
    kort="<p><b>Auditing.</b> The list is corporate governance, disclosure requirements, "
         "regulations, auditing and credit ratings, including ESG ratings.</p>",
    full="<p>Because information asymmetry drives the problem, the remedies make managers "
         "observable or bound by rules: corporate governance, disclosure requirements, "
         "regulations, auditing and credit ratings (ESG ratings among them). Real options and "
         "scenario analysis are on a different list in lecture 1, the tools for bringing ESG "
         "into finance.</p><p><b>Remember:</b> governance, disclosure, regulation, auditing "
         "and ratings.</p>",
)

# --- adverse selection and moral hazard (del III, scenario) ---
statisk(
    "sf-d01", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: the two forms of the principal-agent problem.",
        "One form exploits information hidden when a contract is made. The other is extra risk "
        "one party takes on that hurts the other party.",
        "<p>Check whether the problem arises before or after the contract is signed.</p>",
    ),
    q="<p>An investor hires a fund manager on a fixed fee. After the contract is signed, the "
      "manager takes on extra risk because the losses fall mainly on the investor. This is an "
      "example of:</p>",
    alternativer=[
        R("Moral hazard"),
        F("Adverse selection",
          "Adverse selection exploits information hidden when the contract is made."),
        F("Insider-initiated corporate philanthropy",
          "That is management spending other people's money on its own values."),
        F("Territoriality of jurisdiction",
          "That is firms moving production to regions with weaker rules."),
    ],
    kort="<p><b>Moral hazard.</b> One party assumes additional risk that negatively affects "
         "the other, after the contract is in place.</p>",
    full="<p>Lecture 1 defines moral hazard as one party in a transaction having the "
         "opportunity to assume additional risks that negatively affect the other party. "
         "Adverse selection is taking advantage of undisclosed information in a contract, so "
         "it happens when the deal is made. Here the contract is already signed and the "
         "manager changes behaviour.</p><p><b>Remember:</b> adverse selection before the "
         "contract, moral hazard after.</p>",
)

# --- definitions of sustainable finance ---
statisk(
    "sf-k19", tema="sf", type="fakta",
    hjelp=hjelp3(
        "Topic: the two definitions of sustainable finance in lecture 1.",
        "One definition is broad and runs both ways between finance and society. The other "
        "describes a process inside investment decisions with a long-term result.",
        "<p>Match the European Commission to the process definition.</p>",
    ),
    q="<p>The European Commission's definition of sustainable finance centres on:</p>",
    alternativer=[
        R("ESG considerations in investment decisions"),
        F("How finance interacts with economic, social and environmental issues",
          "That is the wording of Schoenmaker and Schramade (2019)."),
        F("Measuring stakeholder outcomes",
          "Measurement is the role of ESG metrics in the concept chain."),
        F("Maximising short-term shareholder value",
          "That is finance as usual, not a definition of sustainable finance."),
    ],
    kort="<p><b>ESG considerations in investment decisions.</b> The Commission describes a "
         "process that leads to more long-term sustainable investment.</p>",
    full="<p>The European Commission: sustainable finance is the process of taking ESG "
         "considerations into account when making investment decisions, leading to more "
         "long-term investments in sustainable activities. Schoenmaker and Schramade (2019) "
         "are broader: how finance interacts with economic, social and environmental issues. "
         "Mixing up the authors is the usual mistake.</p><p><b>Remember:</b> Commission = "
         "ESG in investment decisions; S and S = finance interacting with society.</p>",
)

janei(
    "sf-j07", tema="sf",
    q="<p>Does the European Commission's definition say ESG considerations should lead to more "
      "short-term investment?</p>",
    ja=False,
    felle="<p>The Commission's definition points the other way on the time horizon.</p>",
    kort="<p><b>No.</b> The Commission says ESG considerations should lead to more long-term "
         "investment in sustainable activities and projects.</p>",
    full="<p>The European Commission defines sustainable finance as taking ESG considerations "
         "into account in investment decisions, leading to more long-term investments in "
         "sustainable economic activities and projects. The question flips the horizon. "
         "Schoenmaker and Schramade's definition is the broader one about how finance "
         "interacts with society.</p><p><b>Remember:</b> the Commission's definition ends in "
         "long-term investment.</p>",
    hjelp=hjelp3("Topic: the European Commission's definition of sustainable finance.",
                 "The definition names a process and the result it should lead to.",
                 "<p>Recall the horizon of the result the Commission names.</p>"),
)

# --- integrating ESG into finance ---
statisk(
    "sf-k20", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: how ESG issues reach a valuation in lecture 1.",
        "The slide asks how ESG issues affect four ordinary lines of a valuation, all of them "
        "on the way from sales to profit after tax.",
        "<p>Pick the line that belongs with revenues, costs and taxation.</p>",
    ),
    q="<p>ESG issues affect a firm's value through revenues, costs, taxation and:</p>",
    alternativer=[
        R("Depreciation"),
        F("Dividend policy", "Dividend policy is not one of the four lines on the slide."),
        F("Share buybacks", "Buybacks are not on the slide."),
        F("Board composition", "Board composition is governance, not a valuation line."),
    ],
    kort="<p><b>Depreciation.</b> The slide lists revenues, costs, depreciation and "
         "taxation.</p>",
    full="<p>Lecture 1 asks how ESG issues affect a firm's numbers and answers with four "
         "lines: revenues, costs, depreciation and taxation. A carbon tax raises costs, a "
         "plant that becomes obsolete is depreciated faster and green products can lift "
         "revenues. This is the cash-flow route into valuation.</p><p><b>Remember:</b> "
         "revenues, costs, depreciation, taxation.</p>",
)

statisk(
    "sf-k21", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the concepts, tools and frameworks for integrating ESG in finance.",
        "Lecture 1 lists eight: externalities, intangibles, business models, stakeholder "
        "analysis, materiality, two kinds of analysis and an option-based tool.",
        "<p>Find the item that belongs to another list in lecture 1.</p>",
    ),
    q="<p>Which of these is not a valuation tool for integrating ESG issues?</p>",
    alternativer=[
        R("Credit ratings"),
        F("Real options", "Real options are on the list."),
        F("Scenario analysis", "Scenario analysis is on the list."),
        F("Intangibles", "Intangibles are on the list."),
    ],
    kort="<p><b>Credit ratings.</b> Ratings are on the list of remedies for the "
         "principal-agent problem, not the list of integration tools.</p>",
    full="<p>The integration tools are externalities, intangibles, business models, "
         "stakeholder analysis, materiality, scenario analysis, sensitivity analysis and real "
         "options. Credit ratings (ESG ratings) appear on a different slide, as a way to solve "
         "the principal-agent problem. Two lists in the same lecture are easy to mix.</p>"
         "<p><b>Remember:</b> ratings solve agency problems; real options and scenarios "
         "integrate ESG.</p>",
)

# --- traditional vs sustainable finance (del III, skille) ---
statisk(
    "sf-d02", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: the comparison of traditional and sustainable finance in lecture 1.",
        "Lecture 1 says sustainable finance deals with the same things as traditional finance "
        "but also different things. The comparison has three rows.",
        "<p>Discard statements that hold for both and statements that hold for neither.</p>",
    ),
    q="<p>Which of these is true of sustainable finance but not of traditional finance?</p>",
    alternativer=[
        R("It sometimes accepts less diversification for good reasons"),
        F("It deals with resource and capital allocation",
          "Both deal with allocation; sustainable finance adds the long-term angle."),
        F("Its objective is shareholder value maximisation",
          "Shareholder value maximisation is the traditional objective."),
        F("It gives up risk and return analysis",
          "Sustainable finance deals with the same things plus more; it drops nothing."),
    ],
    kort="<p><b>It sometimes accepts less diversification for good reasons.</b> Avoiding sin "
         "stocks is the lecture's example.</p>",
    full="<p>Traditional finance: efficient allocation, diversification and risk sharing, "
         "shareholder value maximisation. Sustainable finance deals with the same, but also "
         "with allocation for long-term sustainability, sometimes less diversification for "
         "good reasons (avoiding sin stocks) and stakeholder welfare maximisation. Allocation "
         "is common to both, so it does not separate them.</p><p><b>Remember:</b> sin-stock "
         "exclusion can cost diversification on purpose.</p>",
)

# --- CSR and SRI ---
statisk(
    "sf-k22", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the actions in the lecture's concept chain.",
        "Stakeholder management is put into practice by firms and by investors, each with its "
        "own label. A third label measures the outcomes.",
        "<p>Decide whether a fund that excludes firms is a firm, an investor or a rater.</p>",
    ),
    q="<p>In the concept chain, a fund excluding coal producers from its portfolio is an "
      "example of:</p>",
    alternativer=[
        R("SRI"),
        F("CSR", "CSR is what firms themselves do."),
        F("ESG", "ESG is measurement of outcomes, not an action."),
        F("Impact materiality", "Impact materiality is a direction of materiality."),
    ],
    kort="<p><b>SRI.</b> Socially responsible investing is stakeholder management on the "
         "investor side.</p>",
    full="<p>The chain: sustainability requires taking care of stakeholders, which is "
         "stakeholder management. Firms do it through CSR and investors through SRI. ESG "
         "metrics then measure the outcomes. A fund is an investor, so its exclusion is "
         "SRI.</p><p><b>Remember:</b> firms do CSR, investors do SRI.</p>",
)

# --- ESG as measurement ---
statisk(
    "sf-k23", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: where the concept chain runs into trouble.",
        "Lecture 1 separates actions from measurement and says where most empirical "
        "difficulties arise, pointing ahead to lecture 7.",
        "<p>Ask which step in the chain different raters can disagree about.</p>",
    ),
    q="<p>In the concept chain from sustainability to ESG, most empirical difficulties arise at:</p>",
    alternativer=[
        R("The measurement step"),
        F("The CSR step", "CSR is an action by firms."),
        F("The SRI step", "SRI is an action by investors."),
        F("The definition of sustainability", "The lecture does not place the difficulties there."),
    ],
    kort="<p><b>The measurement step.</b> ESG metrics try to measure outcomes. That is "
         "where most difficulties arise.</p>",
    full="<p>Keep the distinction: CSR and SRI are actions; ESG is measurement. The lecture "
         "says most empirical difficulties arise at the measurement step and refers to "
         "lecture 7, where different raters score the same firm very differently.</p>"
         "<p><b>Remember:</b> ESG is measurement. Measurement is the hard part.</p>",
)

# --- drivers of sustainable finance ---
statisk(
    "sf-k24", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: employees and consumers as a driver of sustainable finance.",
        "Lecture 1 says employees and consumers are increasingly aware and critical of "
        "misconduct and draws a conclusion about what firms then realise.",
        "<p>Ask why a firm would care about critical customers and staff.</p>",
    ),
    q="<p>Critical employees and consumers make firms realise that ESG issues are:</p>",
    alternativer=[
        R("Financially material"),
        F("Purely ethical matters", "The slide's conclusion is about money, not ethics alone."),
        F("Impossible to measure", "The slide says nothing about measurability."),
        F("Regulated by the SDGs", "The SDGs are a global agreement, not a regulation."),
    ],
    kort="<p><b>Financially material.</b> Misconduct now costs customers and staff, so it "
         "affects the firm's finances.</p>",
    full="<p>Lecture 1 lists drivers of sustainable finance: global agreements, regulatory "
         "pressure, public awareness, employees and consumers, investor demand. On employees "
         "and consumers the slide concludes that firms realise ESG issues are financially "
         "material. This links to the value motive in Starks (2023).</p>"
         "<p><b>Remember:</b> critical customers and staff make ESG financially material.</p>",
)

# --- double materiality ---
statisk(
    "sf-k25", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the two directions of double materiality.",
        "One direction is outside-in, the other inside-out. Each has its own name.",
        "<p>Ask which direction runs from the firm to people and planet.</p>",
    ),
    q="<p>Under double materiality, the inside-out direction is called:</p>",
    alternativer=[
        R("Impact materiality"),
        F("Financial materiality", "Financial materiality is the outside-in direction."),
        F("Integrated value", "Integrated value is F + S + E in Schoenmaker and Schramade."),
        F("Moral intensity", "Moral intensity is a situational factor in business ethics."),
    ],
    kort="<p><b>Impact materiality.</b> Inside-out: how the firm affects people and "
         "planet.</p>",
    full="<p>Double materiality says an issue can matter in two directions. Financial "
         "materiality is outside-in: how sustainability issues affect the firm. Impact "
         "materiality is inside-out: how the firm affects people and planet. The lecturer "
         "has said double materiality will come up on the exam.</p><p><b>Remember:</b> "
         "impact is inside-out, financial is outside-in.</p>",
)

statisk(
    "sf-d03", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: double materiality.",
        "Under double materiality an issue matters in two directions, each with its own "
        "primary audience. The two are linked: an impact can become financially material.",
        "<p>Discard statements true of both, statements about the other direction and "
        "statements that are false.</p>",
    ),
    q="<p>Which of these is true of impact materiality but not of financial "
      "materiality?</p>",
    alternativer=[
        R("Its primary audience includes consumers and civil society"),
        F("Investors are part of its audience",
          "Investors are an audience for both directions."),
        F("It covers climate change hitting the company",
          "An effect of climate on the company is the other direction."),
        F("It is unrelated to the firm's finances",
          "An impact can become financially material once regulation or customers make the "
          "firm pay."),
    ],
    kort="<p><b>Its primary audience includes consumers and civil society.</b> Financial "
         "materiality speaks mainly to investors.</p>",
    full="<p>Financial materiality is outside-in (how sustainability affects the firm), with "
         "investors as the primary audience. Impact materiality is inside-out (how the firm "
         "affects people and planet), with consumers, civil society, employees and investors "
         "as audience. Investors appear in both, so they do not separate the two. The "
         "directions are linked, since an impact can become financially material.</p>"
         "<p><b>Remember:</b> impact materiality has the wider audience.</p>",
)

# --- Giglio et al. (2025) ---
statisk(
    "sf-k26", tema="sf", type="fakta",
    hjelp=hjelp3(
        "Topic: how Starks reads the motives in the Vanguard survey.",
        "Starks sorts the survey's groups into value investors and values investors. One group "
        "does not fit neatly on either side.",
        "<p>Ask which motive could be about money or about beliefs.</p>",
    ),
    q="<p>Starks reads the Giglio et al. (2025) survey as value versus values. Which group "
      "could be either?</p>",
    alternativer=[
        R("The climate hedgers"),
        F("The ethically motivated", "Starks reads the ethical group as values investors."),
        F("The return-motivated", "Starks reads the return group as value investors."),
        F("Those who see no reason to invest", "This group has no ESG motive to classify."),
    ],
    kort="<p><b>The climate hedgers.</b> Hedging climate risk can be a financial aim or a "
         "values-driven one.</p>",
    full="<p>Giglio et al. (2025) found four groups: no reason at all, ethical "
         "considerations, climate hedging and return expectations. Starks reads the ethical "
         "group as values investors and the return group as value investors. The climate "
         "hedgers, who see ESG as insurance against climate risk, could be either.</p>"
         "<p><b>Remember:</b> ethics = values, returns = value, hedgers = either.</p>",
)

# --- value versus values ---
janei(
    "sf-j08", tema="sf",
    q="<p>Does Starks (2023) call a nonpecuniary preference to avoid firms with objectionable "
      "products a value motive?</p>",
    ja=False,
    felle="<p>A nonpecuniary preference is not about money. Starks puts it on the other side "
          "of her split.</p>",
    kort="<p><b>No.</b> Nonpecuniary preferences are values motives. Value motives treat ESG "
         "as financially material.</p>",
    full="<p>Starks (2023) separates two motives. Value: ESG matters because it is "
         "financially material for risk and return. Values: nonpecuniary preferences, such as "
         "not wanting to supply capital to firms tied to objectionable products. The question "
         "swaps the two labels.</p><p><b>Remember:</b> value is money, values is "
         "beliefs.</p>",
    hjelp=hjelp3("Topic: value versus values in Starks' framework.",
                 "One motive is financial, the other is nonpecuniary.",
                 "<p>Ask whether avoiding objectionable firms is about money.</p>"),
)

statisk(
    "sf-d04", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: the investor motives in Starks' framework.",
        "One motive treats ESG as information about risk and return. Others are about the "
        "investor's beliefs or about deliberate effects on outcomes.",
        "<p>Ask whether the fund's reason is about money or about its beliefs.</p>",
    ),
    q="<p>A pension fund uses data on firms' litigation and regulatory risk to pick stocks "
      "and engages managers to lower that risk. In Starks (2023), what drives this fund?</p>",
    alternativer=[
        R("ESG as financially material information"),
        F("A nonpecuniary preference", "The fund is after lower risk, which is about money."),
        F("An intentional focus on E or S outcomes",
          "That is the typical motivation of impact investing."),
        F("Ethical considerations about the firms", "The fund's reason is risk, not ethics."),
    ],
    kort="<p><b>ESG as financially material information.</b> The fund uses ESG to manage "
         "risk and return.</p>",
    full="<p>Starks lists the risks a value investor looks at: environmental, reputation, "
         "human capital, litigation, regulatory, corruption and climate. Such investors use "
         "this in stock selection and engage management to lower risk or raise returns. An "
         "investor driven by beliefs would instead avoid firms that conflict with them, "
         "whatever the return.</p><p><b>Remember:</b> ESG used for risk and return is the "
         "value motive.</p>",
)

# --- Starks' spectrum ---
statisk(
    "sf-k27", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: Starks' spectrum of investment approaches.",
        "The spectrum runs from traditional investing through classic ESG and socially "
        "responsible investing to impact investing. Each has a typical motivation.",
        "<p>Find the approach whose motivation is a deliberate effect on outcomes.</p>",
    ),
    q="<p>In Starks' spectrum, which approach has an intentional focus on environmental or "
      "social outcomes?</p>",
    alternativer=[
        R("Impact investing"),
        F("Traditional investing", "Traditional investing considers risk and return alone."),
        F("Classic ESG investing", "Classic ESG mixes value motives with some nonpecuniary preferences."),
        F("Socially responsible investing",
          "SRI usually avoids firms that conflict with one's values."),
    ],
    kort="<p><b>Impact investing.</b> Its typical motivation is an intentional focus on E or "
         "S outcomes.</p>",
    full="<p>Starks' Figure 1 orders the approaches. Traditional: risk and return alone. "
         "Classic ESG: some value, some nonpecuniary motives. SRI: usually nonpecuniary, "
         "negative screening. Impact investing: an intentional focus on E or S outcomes, "
         "where some accept lower returns and some expect market returns.</p>"
         "<p><b>Remember:</b> impact investing aims at outcomes on purpose.</p>",
)

# --- SF 1.0 (del III, scenario) ---
statisk(
    "sf-d05", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: the Schoenmaker and Schramade framework.",
        "The typologies differ in what is optimised: F alone, F subject to S and E, integrated "
        "value or S and E subject to F.",
        "<p>Ask what the manager still maximises and what role the exclusions play.</p>",
    ),
    q="<p>An asset manager maximises financial return for its clients but drops the few firms "
      "with the worst environmental records. In Schoenmaker and Schramade's framework, this "
      "is:</p>",
    alternativer=[
        R("SF 1.0"),
        F("Finance as usual", "Finance as usual has no constraints from S or E."),
        F("SF 2.0", "SF 2.0 optimises F + S + E, so S and E count like F."),
        F("SF 3.0", "SF 3.0 puts S and E first and needs only enough F."),
    ],
    kort="<p><b>SF 1.0.</b> The manager still maximises F, with S and E only as "
         "constraints.</p>",
    full="<p>SF 1.0 creates refined shareholder value: max F subject to S and E. Excluding "
         "the worst offenders is the typical constraint. It is still profit maximisation, "
         "which is the trap: excluding firms does not make it SF 2.0 or 3.0. SF 2.0 would let "
         "a unit of S or E count like a unit of F.</p><p><b>Remember:</b> SF 1.0 = max F "
         "with S and E as constraints.</p>",
)

# --- SF 2.0 ---
janei(
    "sf-j09", tema="sf",
    q="<p>In Schoenmaker and Schramade's table, is SF 2.0 linked to the triple bottom "
      "line?</p>",
    ja=True,
    felle="<p>The value-created column of the SF 2.0 row names the triple bottom line in "
          "brackets.</p>",
    kort="<p><b>Yes.</b> SF 2.0 creates stakeholder value, the triple bottom line.</p>",
    full="<p>In Schoenmaker and Schramade's table, finance as usual creates shareholder value, "
         "SF 1.0 refined shareholder value, SF 2.0 stakeholder value (triple bottom line) and "
         "SF 3.0 common good value. The triple bottom line counts financial, social and "
         "environmental value together.</p><p><b>Remember:</b> SF 2.0 = stakeholder value, "
         "the triple bottom line.</p>",
    hjelp=hjelp3("Topic: the value created in each typology of the framework.",
                 "Each row of the table names the kind of value it creates.",
                 "<p>Recall the value-created entry in the SF 2.0 row.</p>"),
)

statisk(
    "sf-k28", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the horizon column in the Schoenmaker and Schramade table.",
        "The horizon lengthens as you move down the table from finance as usual to the last typology.",
        "<p>Place the medium term between short and long.</p>",
    ),
    q="<p>In the Schoenmaker and Schramade framework, which typology has a medium-term "
      "horizon?</p>",
    alternativer=[
        R("SF 2.0"),
        F("SF 1.0", "SF 1.0 has a short-term horizon, like finance as usual."),
        F("SF 3.0", "SF 3.0 has a long-term horizon."),
        F("Finance as usual", "Finance as usual has a short-term horizon."),
    ],
    kort="<p><b>SF 2.0.</b> Short term for finance as usual and SF 1.0, medium term for SF "
         "2.0, long term for SF 3.0.</p>",
    full="<p>The table's last column is the horizon. Finance as usual and SF 1.0 are short "
         "term, SF 2.0 is medium term and SF 3.0 is long term. The horizon lengthens as S "
         "and E get more weight.</p><p><b>Remember:</b> short, short, medium, long.</p>",
)

# --- SF 3.0 ---
statisk(
    "sf-k29", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the ranking of factors in the Schoenmaker and Schramade table.",
        "Each typology ranks financial (F), social (S) and environmental (E) value "
        "differently, from F alone to S and E first.",
        "<p>Find the ranking for the typology that creates common good value.</p>",
    ),
    q="<p>In SF 3.0, the ranking of the factors is:</p>",
    alternativer=[
        R("S and E above F"),
        F("F well above S and E", "That is SF 1.0."),
        F("I = F + S + E", "That is SF 2.0."),
        F("F alone", "That is finance as usual."),
    ],
    kort="<p><b>S and E above F.</b> SF 3.0 optimises S and E subject to F and creates common "
         "good value.</p>",
    full="<p>The ranking column: finance as usual F; SF 1.0 F well above S and E; SF 2.0 "
         "I = F + S + E; SF 3.0 S and E above F. SF 3.0 reverses the order of finance as "
         "usual: social and environmental value come first, subject to earning enough "
         "financial value.</p><p><b>Remember:</b> SF 3.0 puts S and E first.</p>",
)

statisk(
    "sf-d06", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing an investor in the Schoenmaker and Schramade framework.",
        "The typologies differ in what comes first: financial value alone, financial value "
        "with constraints, all three values added up, or social and environmental value.",
        "<p>Ask what the foundation is after and what role money plays.</p>",
    ),
    q="<p>A foundation invests in clean-water projects because of their social effect. It "
      "only requires that it gets its money back. In Schoenmaker and Schramade's framework, "
      "this is:</p>",
    alternativer=[
        R("SF 3.0"),
        F("SF 2.0", "SF 2.0 adds up F, S and E and lets them trade off one for one."),
        F("SF 1.0", "SF 1.0 still maximises financial value."),
        F("Finance as usual", "Finance as usual looks at financial value alone."),
    ],
    kort="<p><b>SF 3.0.</b> The social effect comes first; financial value is only a "
         "condition.</p>",
    full="<p>SF 3.0 creates common good value over the long term. Social and environmental "
         "value rank above financial value, which only has to be sufficient, here a return "
         "of the capital. SF 2.0 would instead weigh a unit of S or E like a unit of F. "
         "SF 1.0 and finance as usual put F first.</p><p><b>Remember:</b> social aim first, "
         "money only as a condition = SF 3.0.</p>",
)


# =====================================================================
# etikk · forelesning 2
# =====================================================================

# --- normative vs descriptive theories ---
statisk(
    "eti-k13", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the two kinds of ethical theory in lecture 2.",
        "Lecture 2 splits ethical theories into normative and descriptive. One kind says what "
        "is right; the other explains how decisions are actually made.",
        "<p>Ask which kind gives a verdict on right and wrong.</p>",
    ),
    q="<p>Normative ethical theories are best described as:</p>",
    alternativer=[
        R("Principles and approaches that determine right and wrong"),
        F("Descriptions of how decisions are actually made", "That is what descriptive theories do."),
        F("Factors that influence an ethical decision",
          "Individual and situational factors belong to descriptive theories."),
        F("Stages of cognitive moral development",
          "Moral development is an individual factor in descriptive theory."),
    ],
    kort="<p><b>Principles and approaches that determine right and wrong.</b> Descriptive "
         "theories explain how decisions are actually made.</p>",
    full="<p>Lecture 2 defines normative theories as rules, guidelines, principles and "
         "approaches that determine right and wrong. They split into ethical absolutism and "
         "ethical relativism. Descriptive theories describe how ethical decisions are actually "
         "made and which individual and situational factors influence them.</p>"
         "<p><b>Remember:</b> normative says what is right, descriptive says how people "
         "decide.</p>",
)

# --- ethical absolutism vs relativism ---
statisk(
    "eti-k14", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the first split among normative theories.",
        "Lecture 2 splits normative theories by whether moral principles are universal or "
        "depend on the setting.",
        "<p>Match relativism to the view that is not universal.</p>",
    ),
    q="<p>Ethical relativism holds that morality is:</p>",
    alternativer=[
        R("Context-dependent and subjective"),
        F("Eternal and universally applicable", "That is ethical absolutism."),
        F("Decided by outcomes for everyone affected", "That is utilitarianism, an absolutist theory."),
        F("Set by the categorical imperative", "The categorical imperative belongs to ethics of duty."),
    ],
    kort="<p><b>Context-dependent and subjective.</b> Absolutism holds that eternal, "
         "universally applicable principles exist.</p>",
    full="<p>Ethical absolutism: there are eternal, universally applicable moral principles. "
         "It contains the consequentialist theories (egoism, utilitarianism) and the "
         "non-consequentialist ones (ethics of duty, rights and justice). Ethical relativism: "
         "morality is context-dependent and subjective. The lecture places virtue ethics, "
         "ethics of care, discourse ethics and postmodern ethics there.</p>"
         "<p><b>Remember:</b> absolutism is universal, relativism depends on context.</p>",
)

# --- consequentialist vs non-consequentialist ---
statisk(
    "eti-k15", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the split inside ethical absolutism.",
        "Absolutist theories are either consequentialist or non-consequentialist. The lecture's "
        "table gives each group a short label in brackets.",
        "<p>Ask what a theory looks at if it does not look at consequences.</p>",
    ),
    q="<p>Non-consequentialist theories judge an act by:</p>",
    alternativer=[
        R("Its underlying motivation or principles"),
        F("Its outcomes for the decision maker", "That is ethical egoism, a consequentialist theory."),
        F("Its outcomes for collective welfare", "That is utilitarianism, a consequentialist theory."),
        F("Its effect on firm value", "Firm value is an outcome, so this is not non-consequentialist."),
    ],
    kort="<p><b>Its underlying motivation or principles.</b> The table labels the group "
         "«motivation/principles» and the other group «outcomes».</p>",
    full="<p>Consequentialist theories (outcomes): ethical egoism and utilitarianism. "
         "Non-consequentialist theories (motivation and principles): ethics of duty and rights "
         "and justice. One act can pass one test and fail the other: a utilitarian adds up "
         "benefits and harms, a Kantian asks whether the principle could be a universal "
         "law.</p><p><b>Remember:</b> consequentialist = outcomes, non-consequentialist = "
         "principles.</p>",
)

# --- ethical egoism ---
statisk(
    "eti-k16", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: ethical egoism in the lecture's table.",
        "Each absolutist theory has a focus: one theory looks at the decision maker, another "
        "at everyone, a third at duties.",
        "<p>Ask whose interests an egoist looks at.</p>",
    ),
    q="<p>Ethical egoism focuses on:</p>",
    alternativer=[
        R("Individual desires or interests"),
        F("Outcomes and collective welfare", "That is the focus of utilitarianism."),
        F("Duties", "That is the focus of ethics of duty."),
        F("Relationships", "That is the focus of ethics of care."),
    ],
    kort="<p><b>Individual desires or interests.</b> Its guiding tenet is maximisation of "
         "desires or self-interest.</p>",
    full="<p>Ethical egoism is consequentialist: it judges by outcomes, but only the "
         "decision maker's own. Its guiding tenet is maximisation of desires or "
         "self-interest. Utilitarianism is also consequentialist but counts everyone's "
         "welfare.</p><p><b>Remember:</b> egoism counts my outcomes, utilitarianism counts "
         "everyone's.</p>",
)

statisk(
    "eti-k17", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the two consequentialist theories.",
        "Ethical egoism and utilitarianism both judge an act by its outcomes. They are "
        "separated by one thing.",
        "<p>Ask what the two theories share and then what differs.</p>",
    ),
    q="<p>Ethical egoism and utilitarianism differ mainly in:</p>",
    alternativer=[
        R("Whose outcomes count"),
        F("Whether outcomes count", "Both are consequentialist, so both judge by outcomes."),
        F("Whether rules must be universal", "Universal rules are the test in ethics of duty."),
        F("Whether character matters", "Character is the focus of virtue ethics."),
    ],
    kort="<p><b>Whose outcomes count.</b> Egoism counts the decision maker's; utilitarianism "
         "counts collective welfare.</p>",
    full="<p>Both theories are consequentialist and sit under ethical absolutism. Egoism "
         "focuses on individual desires or interests; utilitarianism on outcomes and "
         "collective welfare. Calling egoism non-consequentialist is a classic false "
         "statement.</p><p><b>Remember:</b> same test (outcomes), different scope (me or "
         "all).</p>",
)

# --- utilitarianism ---
statisk(
    "eti-k18", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the concept of human beings in the lecture's table.",
        "The last column of the absolutism table says how each theory sees people: obliged to "
        "self-interest, driven by pleasure and pain, rational with free will, or distinguished "
        "by dignity.",
        "<p>Find the view that fits a theory about collective welfare.</p>",
    ),
    q="<p>Utilitarianism sees human beings as motivated by:</p>",
    alternativer=[
        R("Avoidance of pain and gain of pleasure"),
        F("Duty as rational actors with free will", "That is ethics of duty."),
        F("Their significant relationships", "That is ethics of care."),
        F("An innate internal moral impulse", "That is postmodern ethics."),
    ],
    kort="<p><b>Avoidance of pain and gain of pleasure.</b> Utilitarianism focuses on outcomes "
         "and collective welfare.</p>",
    full="<p>The table: egoism sees people as obliged to serve their self-interest; "
         "utilitarianism as motivated by avoidance of pain and gain of pleasure; ethics of "
         "duty as rational moral actors with free will; rights and justice as distinguished by "
         "dignity. Utilitarianism adds up pleasure and pain for all affected.</p>"
         "<p><b>Remember:</b> utilitarianism = pleasure and pain, summed over everyone.</p>",
)

janei(
    "eti-j06", tema="etikk",
    q="<p>Are act and rule utilitarianism the guiding tenets of utilitarianism?</p>",
    ja=True,
    felle="<p>The guiding-tenets column of the utilitarianism row reads act/rule "
          "utilitarianism.</p>",
    kort="<p><b>Yes.</b> The guiding tenet of utilitarianism is act or rule "
         "utilitarianism.</p>",
    full="<p>In Crane et al.'s table, utilitarianism focuses on outcomes and collective "
         "welfare, with act and rule utilitarianism as guiding tenets. Act utilitarianism "
         "judges each act by its consequences; rule utilitarianism follows the rules that give "
         "the best consequences in general (the manual marks this as background).</p>"
         "<p><b>Remember:</b> utilitarianism comes in act and rule forms.</p>",
    hjelp=hjelp3("Topic: utilitarianism in the absolutism table.",
                 "Each theory has a focus, a guiding tenet and a concept of human beings.",
                 "<p>Recall the guiding tenet in the utilitarianism row.</p>"),
)

statisk(
    "eti-d01", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: classifying an argument by normative theory.",
        "The absolutist theories differ in what they look at: one's own interests, the total "
        "outcome for everyone, duties or rights. Ethics of care looks at relationships.",
        "<p>Ask whose outcomes the manager adds up.</p>",
    ),
    q="<p>A manager backs reopening a plant because the total benefits to workers, customers "
      "and owners outweigh the harms to everyone affected. Which theory is she applying?</p>",
    alternativer=[
        R("Utilitarianism"),
        F("Ethical egoism", "An egoist would count only her own interests."),
        F("Ethics of duty", "Ethics of duty asks whether the principle could be universal law."),
        F("Ethics of care", "Ethics of care starts from significant relationships."),
    ],
    kort="<p><b>Utilitarianism.</b> She adds up outcomes for everyone affected.</p>",
    full="<p>Utilitarianism focuses on outcomes and collective welfare: the act with the best "
         "total outcome for all affected is right. Ethical egoism also looks at outcomes, but "
         "only the decision maker's. Ethics of duty looks at the principle behind the act, "
         "not its results. Lecture 2's Tesla case shows the same act judged both ways.</p>"
         "<p><b>Remember:</b> adding up everyone's benefits and harms is utilitarian.</p>",
)

# --- ethics of duty ---
statisk(
    "eti-k19", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the concept of human beings in ethics of duty.",
        "Ethics of duty rests on respect for autonomy and rational reasons, with the "
        "categorical imperative as its tenet. The table's last column follows from that.",
        "<p>Ask what kind of person can follow a rule because reason requires it.</p>",
    ),
    q="<p>Ethics of duty sees human beings as:</p>",
    alternativer=[
        R("Rational moral actors with free will"),
        F("Distinguished by dignity", "That is rights and justice."),
        F("Relational and interdependent", "That is ethics of care."),
        F("Obliged to serve their self-interest", "That is ethical egoism."),
    ],
    kort="<p><b>Rational moral actors with free will.</b> Only such actors can act on "
         "principles that could become universal law.</p>",
    full="<p>Ethics of duty focuses on duties. Its guiding tenet is respect for autonomy and "
         "rational reasons: Kant's categorical imperative, act according to principles that "
         "should become a universal law. It sees people as rational moral actors with free "
         "will. It is non-consequentialist.</p><p><b>Remember:</b> duty = rational actors, "
         "universal law.</p>",
)

# --- rationalist vs intuitionist perspective ---
statisk(
    "eti-k20", tema="etikk", type="fakta",
    hjelp=hjelp3(
        "Topic: the two perspectives on ethical decision-making in lecture 2.",
        "Lecture 2 cites one author for the split between a calculating perspective and a "
        "perspective built on intuition and emotion.",
        "<p>Match each author in the options to what the lecture uses them for.</p>",
    ),
    q="<p>Who distinguished the rationalist and intuitionist perspectives on ethical "
      "decision-making?</p>",
    alternativer=[
        R("Schwartz (2016)"),
        F("Jones (1991)", "Jones proposed the six factors of moral intensity."),
        F("Bird and Waters (1989)", "Bird and Waters wrote about moral muteness."),
        F("Bénabou and Tirole (2010)", "Bénabou and Tirole gave three economic views of CSR."),
    ],
    kort="<p><b>Schwartz (2016).</b> He contrasts the rationalist and the "
         "intuitionist/sentimentalist perspective.</p>",
    full="<p>Schwartz (2016) distinguishes two types of ethical decision making. The "
         "rationalist perspective assumes logical reasoning, like a calculation, before a "
         "judgement. The intuitionist/sentimentalist perspective stresses intuition, emotion "
         "and quick moral intuitions. Jones (1991) is moral intensity; Bird and Waters (1989) "
         "is moral muteness.</p><p><b>Remember:</b> Schwartz = reason versus intuition.</p>",
)

statisk(
    "eti-k21", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the two perspectives on how ethical decisions are made.",
        "One perspective treats an ethical judgement as the result of reasoning. The other "
        "gives a role to something faster than reasoning.",
        "<p>Ask what could drive a judgement other than a calculation.</p>",
    ),
    q="<p>The alternative to the rationalist perspective on ethical decision-making "
      "stresses:</p>",
    alternativer=[
        R("Quick moral intuitions and emotion"),
        F("Careful weighing of costs and benefits", "Weighing costs and benefits is a calculation."),
        F("Eternal universal principles", "That is ethical absolutism, a normative view."),
        F("Rewards and punishment", "That is the pre-conventional level of moral development."),
    ],
    kort="<p><b>Quick moral intuitions and emotion.</b> That is the intuitionist/sentimentalist "
         "perspective.</p>",
    full="<p>Schwartz (2016): the rationalist perspective is the very common approach that "
         "assumes logical reasoning, akin to a calculation, before an ethical judgement. The "
         "intuitionist/sentimentalist perspective considers cognitive processes, intuition, "
         "emotion or sentiment, with quick moral intuitions as particularly important.</p>"
         "<p><b>Remember:</b> rationalist calculates, intuitionist feels.</p>",
)

# --- four-stage decision model ---
statisk(
    "eti-k22", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the order of the four stages in the ethical decision-making framework.",
        "Crane et al., based on Rest (1986) and Jones (1991), move from seeing a problem, "
        "through deciding what is right and deciding to act, to acting.",
        "<p>Put the four stages in order and find the one after judgement.</p>",
    ),
    q="<p>In the four-stage framework, which stage comes directly after making a moral "
      "judgement?</p>",
    alternativer=[
        R("Establish moral intent"),
        F("Recognise the moral issue", "Recognition is the first stage, before judgement."),
        F("Engage in moral behaviour", "Behaviour is the last stage, after intent."),
        F("Apply moral framing", "Moral framing is a situational factor, not a stage."),
    ],
    kort="<p><b>Establish moral intent.</b> The order is recognise, judge, intend, "
         "behave.</p>",
    full="<p>The framework: recognise the moral issue, make a moral judgement, establish "
         "moral intent, engage in moral behaviour. Individual and situational factors "
         "influence every stage. A person can judge correctly but not intend to act, which is "
         "why intent is its own stage.</p><p><b>Remember:</b> recognise, judge, intend, "
         "behave.</p>",
)

# --- individual factors ---
statisk(
    "eti-k23", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: individual versus situational factors.",
        "Individual factors belong to the person. Situational factors belong to the issue or "
        "to the context around the decision.",
        "<p>Ask for each option whether it travels with the person or with the setting.</p>",
    ),
    q="<p>Which of these is an individual factor in Crane et al.'s framework?</p>",
    alternativer=[
        R("Personal values"),
        F("Moral intensity", "Moral intensity is an issue-related situational factor."),
        F("Organisational culture", "Culture is a context-related situational factor."),
        F("Rewards", "Rewards are a context-related situational factor."),
    ],
    kort="<p><b>Personal values.</b> The evidence says their influence is significant.</p>",
    full="<p>Individual factors: age and gender, national and cultural characteristics, "
         "education and employment, cognitive moral development, locus of control, personal "
         "values, personal integrity and moral imagination. Situational factors are "
         "issue-related (moral intensity, moral framing) or context-related (rewards, "
         "authority, bureaucracy, work roles, culture, national context).</p>"
         "<p><b>Remember:</b> values belong to the person, culture to the setting.</p>",
)

statisk(
    "eti-k24", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: two individual factors that lecture 2 explains with a short definition.",
        "One factor is about how far you believe you control your life. The other is about "
        "seeing what your decisions could lead to.",
        "<p>Match moral imagination to the definition about consequences.</p>",
    ),
    q="<p>Moral imagination refers to:</p>",
    alternativer=[
        R("Seeing the possibilities and moral consequences of decisions"),
        F("Believing you control events in your life", "That is locus of control."),
        F("Exposing violations by your employer", "That is whistleblowing."),
        F("Avoiding moral talk at work", "That is moral muteness."),
    ],
    kort="<p><b>Seeing the possibilities and moral consequences of decisions.</b> The "
         "evidence calls it new and largely untested.</p>",
    full="<p>Lecture 2 defines two individual factors in words. Locus of control is the "
         "extent to which one believes to have control over events in life. Moral imagination "
         "is a sense of the variety of possibilities and moral consequences of one's "
         "decisions. The evidence on moral imagination is potential but largely untested.</p>"
         "<p><b>Remember:</b> imagination = seeing the moral consequences.</p>",
)

janei(
    "eti-j07", tema="etikk",
    q="<p>Is locus of control a situational factor in Crane et al.'s framework of ethical "
      "decision-making?</p>",
    ja=False,
    felle="<p>Locus of control is about what the person believes. Check which group of "
          "factors belongs to the person.</p>",
    kort="<p><b>No.</b> Locus of control is an individual factor: how far you believe you "
         "control events in your life.</p>",
    full="<p>Crane et al. split the influences into individual and situational factors. "
         "Locus of control, cognitive moral development, personal values and integrity are "
         "individual. Situational factors are issue-related (moral intensity, framing) or "
         "context-related (rewards, authority, culture). The evidence on locus of control is "
         "at most limited.</p><p><b>Remember:</b> locus of control is individual.</p>",
    hjelp=hjelp3("Topic: individual versus situational factors.",
                 "Individual factors belong to the person; situational factors to the issue "
                 "or the setting.",
                 "<p>Ask where a belief about control over your life sits.</p>"),
)

# --- cognitive moral development (viktig begrep ifølge foreleseren) ---
statisk(
    "eti-k25", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the top stage of cognitive moral development.",
        "Moral reasoning matures from rewards and punishment, through the expectations of "
        "others, to principles. Each level has two stages.",
        "<p>Ask what defines right at the very top of the ladder.</p>",
    ),
    q="<p>At stage 6 of cognitive moral development, right is defined by:</p>",
    alternativer=[
        R("Self-chosen universal ethical principles"),
        F("What immediate peers expect", "That is stage 3, at the conventional level."),
        F("What society more broadly expects", "That is stage 4, at the conventional level."),
        F("What authority figures reward", "That is stage 1, at the pre-conventional level."),
    ],
    kort="<p><b>Self-chosen universal ethical principles.</b> Justice and equality are the "
         "examples.</p>",
    full="<p>Cognitive moral development has three levels of two stages. Pre-conventional: "
         "obedience and punishment (1), instrumental exchange (2). Conventional: peers (3), "
         "society more broadly (4). Post-conventional: social contract and rights (5), "
         "universal ethical principles (6). The lecturer called it a very important "
         "concept.</p><p><b>Remember:</b> stage 6 = self-chosen universal principles.</p>",
)

statisk(
    "eti-k26", tema="etikk", type="fakta",
    hjelp=hjelp3(
        "Topic: the theory behind the stages of cognitive moral development.",
        "Crane et al. present a stage theory of how moral reasoning matures, from "
        "pre-conventional to post-conventional.",
        "<p>Match each name to what the course uses it for.</p>",
    ),
    q="<p>The stages of cognitive moral development are based on the work of:</p>",
    alternativer=[
        R("Kohlberg"),
        F("Jones", "Jones (1991) proposed the six factors of moral intensity."),
        F("Schwartz", "Schwartz (2016) contrasted rationalist and intuitionist perspectives."),
        F("Rest", "Rest (1986) is behind the four-stage decision framework."),
    ],
    kort="<p><b>Kohlberg.</b> His theory describes three levels of two stages each.</p>",
    full="<p>Cognitive moral development (Kohlberg) describes how moral reasoning matures "
         "through three levels: pre-conventional, conventional and post-conventional. Do not "
         "mix it up with Rest's four stages of a decision (recognise, judge, intend, behave): "
         "Kohlberg's stages describe a person, Rest's describe a decision.</p>"
         "<p><b>Remember:</b> Kohlberg = moral development, Rest = decision stages.</p>",
)

janei(
    "eti-j08", tema="etikk",
    q="<p>Is the conventional level the highest level of cognitive moral development?</p>",
    ja=False,
    felle="<p>There are three levels. The conventional one is in the middle.</p>",
    kort="<p><b>No.</b> The post-conventional level is the highest. The conventional level is "
         "the middle one.</p>",
    full="<p>The three levels are pre-conventional (rewards, punishment, own interests), "
         "conventional (expectations of peers and society) and post-conventional (rights, "
         "contracts and self-chosen universal principles). The conventional level is where "
         "right is what others expect, not the top.</p><p><b>Remember:</b> pre, "
         "conventional, post.</p>",
    hjelp=hjelp3("Topic: the levels of cognitive moral development.",
                 "Moral reasoning matures through three levels of two stages each.",
                 "<p>Put the three levels in order.</p>"),
)

statisk(
    "eti-d02", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing a reason on the ladder of cognitive moral development.",
        "What defines right changes with the level: rewards and punishment or own interests, "
        "then what peers and society expect, then principles.",
        "<p>Find whose view the manager is relying on: his own, others' or a principle's.</p>",
    ),
    q="<p>A sales manager decides not to mislead a client. His reason: “My team expects honest "
      "dealing from me. I do not want to let them down.” His reasoning is at which "
      "level?</p>",
    alternativer=[
        R("Conventional"),
        F("Pre-conventional", "He does not mention rewards, punishment or his own gain."),
        F("Post-conventional", "He does not appeal to rights or self-chosen principles."),
        F("Locus of control", "Locus of control is a separate individual factor, not a level."),
    ],
    kort="<p><b>Conventional.</b> Right is what his immediate peers expect of him, which is "
         "stage 3.</p>",
    full="<p>At the conventional level right is defined by others' expectations: immediate "
         "peers at stage 3, society more broadly at stage 4. The manager's reason is his "
         "team's expectations, so stage 3. If he had said compliance would punish him, it "
         "would be pre-conventional. If he had appealed to clients' right to the truth, it "
         "would be post-conventional.</p><p><b>Remember:</b> «others expect it» is "
         "conventional.</p>",
)

statisk(
    "eti-d03", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: the upper two levels of cognitive moral development.",
        "Three levels, two stages each. What defines right shifts from rewards, to others' "
        "expectations, to principles.",
        "<p>Check each statement for the right order and the right basis for each "
        "level.</p>",
    ),
    q="<p>Which statement correctly distinguishes the post-conventional level from the "
      "conventional level of cognitive moral development?</p>",
    alternativer=[
        R("Right rests on principles rather than others' expectations"),
        F("Right rests on rewards rather than punishment",
          "Rewards and punishment belong to the pre-conventional level."),
        F("The post-conventional level comes before the conventional one",
          "The order runs pre-conventional, conventional, post-conventional."),
        F("The post-conventional level has a single stage",
          "Each of the three levels has two stages."),
    ],
    kort="<p><b>Right rests on principles rather than others' expectations.</b> Rights and "
         "universal principles replace what peers and society expect.</p>",
    full="<p>Conventional reasoning asks what peers (stage 3) or society (stage 4) expect. "
         "Post-conventional reasoning asks what upholds basic rights, values and contracts "
         "(stage 5) or what self-chosen universal principles such as justice and equality "
         "require (stage 6). A post-conventional person can disagree with what everyone "
         "around them expects.</p><p><b>Remember:</b> conventional follows others, "
         "post-conventional follows principles.</p>",
)

# --- whistleblowing ---
statisk(
    "eti-k27", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: whistleblowing in lecture 2.",
        "Lecture 2 defines whistleblowing as an intentional act by an employee and calls it "
        "an important means by which ethical issues are reported and policed.",
        "<p>Find the option where an employee makes wrongdoing visible.</p>",
    ),
    q="<p>Whistleblowing is when an employee:</p>",
    alternativer=[
        R("Intentionally exposes perceived violations by the company"),
        F("Avoids moral language at work", "That is moral muteness."),
        F("Redescribes an act so it seems acceptable", "That is a rationalisation tactic."),
        F("Refuses an order from a superior", "Refusing an order exposes nothing to anyone."),
    ],
    kort="<p><b>Intentionally exposes perceived violations by the company.</b> The violations "
         "can be ethical or legal.</p>",
    full="<p>Whistleblowing is when an employee acts intentionally to expose perceived "
         "ethical or legal violations by the company. It is an important means of reporting "
         "and policing ethical issues, but it needs protection: the Sarbanes-Oxley Act "
         "requires US-listed companies to provide anonymous reporting channels.</p>"
         "<p><b>Remember:</b> whistleblowing exposes the company's violations.</p>",
)

statisk(
    "eti-k28", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the individual factor lecture 2 illustrates with whistleblowing.",
        "The slide on whistleblowing has a heading that names one of the individual factors.",
        "<p>Ask which individual factor means acting on your convictions at a cost.</p>",
    ),
    q="<p>Whistleblowing illustrates which individual factor in ethical decision-making?</p>",
    alternativer=[
        R("Personal integrity"),
        F("Locus of control", "Locus of control is a belief about control over your life."),
        F("Moral imagination", "Moral imagination is seeing the consequences of decisions."),
        F("Cognitive moral development", "That factor is about levels of moral reasoning."),
    ],
    kort="<p><b>Personal integrity.</b> The slide is titled «Personal integrity: "
         "whistleblowing».</p>",
    full="<p>Lecture 2 uses whistleblowing as the example of personal integrity. Crane et al. "
         "say integrity is likely significant but rarely included in models and tests. Such "
         "exercises of integrity can require protection, hence anonymous reporting channels "
         "and whistleblower laws.</p><p><b>Remember:</b> whistleblowing = personal "
         "integrity.</p>",
)

# --- situational factors ---
statisk(
    "eti-k29", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the two kinds of situational factors.",
        "Issue-related factors belong to the problem itself. Context-related factors belong to "
        "the setting in which the decision is made.",
        "<p>Sort each option into individual, issue-related or context-related.</p>",
    ),
    q="<p>Which of these is a context-related situational factor?</p>",
    alternativer=[
        R("Organisational culture"),
        F("Moral intensity", "Moral intensity is issue-related."),
        F("Moral framing", "Moral framing is issue-related."),
        F("Personal values", "Personal values are an individual factor."),
    ],
    kort="<p><b>Organisational culture.</b> It belongs to the setting, like rewards and "
         "authority.</p>",
    full="<p>Context-related factors: rewards, authority, bureaucracy, work roles, "
         "organisational culture and national context. The evidence is strongest for rewards, "
         "authority and culture. Issue-related factors are moral intensity and moral "
         "framing.</p><p><b>Remember:</b> issue = intensity and framing; context = rewards, "
         "authority, culture.</p>",
)

statisk(
    "eti-d04", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: the two groups of situational factors.",
        "Situational factors split into issue-related and context-related. Moral intensity and "
        "framing sit in one group; rewards, authority and culture in the other.",
        "<p>Check each statement for which factor it puts in which group.</p>",
    ),
    q="<p>Which statement correctly distinguishes issue-related from context-related "
      "situational factors?</p>",
    alternativer=[
        R("Issue-related factors belong to the problem, context-related to the setting"),
        F("Issue-related factors include rewards and authority",
          "Rewards and authority are context-related."),
        F("Context-related factors include moral intensity and framing",
          "Moral intensity and framing are issue-related."),
        F("Issue-related factors are features of the decision maker",
          "Features of the decision maker are individual factors."),
    ],
    kort="<p><b>Issue-related factors belong to the problem, context-related to the "
         "setting.</b> Intensity and framing versus rewards, authority and culture.</p>",
    full="<p>Crane et al. split situational factors in two. Issue-related: moral intensity "
         "(Jones 1991) and moral framing, both about the problem itself. Context-related: "
         "rewards, authority, bureaucracy, work roles, organisational culture and national "
         "context. Neither is an individual factor.</p><p><b>Remember:</b> the issue or the "
         "setting, never the person.</p>",
)

# --- moral intensity ---
janei(
    "eti-j09", tema="etikk",
    q="<p>Is concentration of effect one of the six moral intensity factors in Jones "
      "(1991)?</p>",
    ja=True,
    felle="<p>Jones lists magnitude of consequences, social consensus, probability of effect, "
          "temporal immediacy, proximity and concentration of effect.</p>",
    kort="<p><b>Yes.</b> It asks whether the harm falls heavily on a few or thinly on "
         "many.</p>",
    full="<p>Jones (1991) proposes that the intensity of an issue varies with six factors: "
         "magnitude of consequences, social consensus, probability of effect, temporal "
         "immediacy, proximity and concentration of effect. Climate harm scores low on "
         "concentration because it is spread over millions.</p><p><b>Remember:</b> six "
         "factors, concentration among them.</p>",
    hjelp=hjelp3("Topic: Jones's moral intensity factors.",
                 "Jones lists six factors that make an issue more or less morally "
                 "intense.",
                 "<p>Recall the six factors and check the one in the question.</p>"),
)

# --- moral framing and muteness ---
statisk(
    "eti-k30", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: moral framing as an issue-related factor.",
        "Lecture 2 says perception of a problem depends on how it is presented and that moral "
        "language matters.",
        "<p>Ask what changes when the same act gets a different label.</p>",
    ),
    q="<p>Moral framing means that the same dilemma:</p>",
    alternativer=[
        R("Is perceived differently depending on how it is framed"),
        F("Has the same moral intensity for everyone",
          "Framing is the idea that perception changes."),
        F("Should be judged by its outcomes alone",
          "Judging by outcomes is consequentialism, a normative theory."),
        F("Is avoided by managers to protect harmony",
          "Avoiding moral talk is moral muteness."),
    ],
    kort="<p><b>Is perceived differently depending on how it is framed.</b> Moral language "
         "makes moral thinking more likely.</p>",
    full="<p>Moral framing: the same problem or dilemma can be perceived very differently "
         "according to the way it is framed. Language is important: using moral language is "
         "likely to trigger moral thinking. Moral muteness (Bird and Waters 1989) is the "
         "opposite, managers avoiding moral talk.</p><p><b>Remember:</b> the label changes "
         "what people see.</p>",
)

# --- rationalisation tactics ---
statisk(
    "eti-k31", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: rationalisation tactics.",
        "Each tactic redescribes an act so it no longer looks wrong: by denying responsibility, "
        "injury or a victim, by comparing, by loyalty or by keeping a ledger.",
        "<p>Ask what the speaker claims did not happen.</p>",
    ),
    q="<p>“Nobody was really hurt by the late delivery.” Which rationalisation tactic is "
      "this?</p>",
    alternativer=[
        R("Denial of injury"),
        F("Denial of victim", "Denial of victim says the victim deserved it or accepted the risk."),
        F("Denial of responsibility", "Denial of responsibility says the speaker had no choice."),
        F("Metaphor of the ledger", "The ledger weighs past good deeds against the act."),
    ],
    kort="<p><b>Denial of injury.</b> The speaker claims no real harm was done.</p>",
    full="<p>The six tactics: denial of responsibility (no choice), denial of injury (no "
         "harm), denial of victim (they deserved it), social weighting (others are worse), "
         "appeal to higher loyalties (for the team) and metaphor of the ledger (I have earned "
         "it). The quote denies that anyone was harmed.</p><p><b>Remember:</b> «no harm "
         "done» is denial of injury.</p>",
)

statisk(
    "eti-d05", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: rationalisation tactics as part of moral framing.",
        "The tactics redescribe an act so it looks acceptable. One of them sets the act "
        "against credit the person feels they have built up.",
        "<p>Ask what the employee is weighing the act against.</p>",
    ),
    q="<p>An employee charges personal dinners to the company card. She says: “After years of "
      "hard work and weekends at the office, a few dinners are fair.” Which tactic is "
      "this?</p>",
    alternativer=[
        R("Metaphor of the ledger"),
        F("Appeal to higher loyalties", "That tactic says the act served a group, such as the team."),
        F("Social weighting", "Social weighting compares oneself with others who are worse."),
        F("Denial of responsibility", "She does not claim she had no choice."),
    ],
    kort="<p><b>Metaphor of the ledger.</b> Past good work is treated as credit that offsets "
         "the act.</p>",
    full="<p>Metaphor of the ledger keeps a mental account: enough good deeds earn the right "
         "to a bad one. Appeal to higher loyalties would say she did it for the team. Social "
         "weighting would say others are far worse. All rationalisation tactics redescribe an "
         "act so it no longer looks wrong.</p><p><b>Remember:</b> «I have earned it» is the "
         "ledger.</p>",
)

# --- Bénabou and Tirole (2010) ---
statisk(
    "eti-d06", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: Bénabou and Tirole's three economic views of CSR.",
        "The views differ in whose values drive the CSR: nobody's (it pays for itself), "
        "stakeholders' or management's own.",
        "<p>Ask who wants the programme and whether it pays for itself.</p>",
    ),
    q="<p>A firm's customers and shareholders want it to support local schools. The firm "
      "funds a school programme on their behalf, although it does not raise profits. In "
      "Bénabou and Tirole (2010), this is:</p>",
    alternativer=[
        R("Delegated philanthropy"),
        F("Win-win", "Win-win CSR pays for itself; this programme does not raise profits."),
        F("Insider-initiated corporate philanthropy",
          "Insider-initiated CSR follows management's own values."),
        F("Moral muteness", "Moral muteness is managers avoiding moral talk."),
    ],
    kort="<p><b>Delegated philanthropy.</b> Stakeholders with prosocial preferences use the "
         "firm as the vehicle for their values.</p>",
    full="<p>Bénabou and Tirole: win-win CSR pays for itself through reputation, retention "
         "or lower risk. Delegated philanthropy: stakeholders have prosocial preferences and "
         "use the firm as the vehicle; the firm is an agent for others' values. "
         "Insider-initiated philanthropy: management spends other people's money on its own "
         "values, an agency problem.</p><p><b>Remember:</b> stakeholders' values = "
         "delegated.</p>",
)

# --- Telenor in Myanmar ---
statisk(
    "eti-k32", tema="etikk", type="fakta",
    hjelp=hjelp3(
        "Topic: the Telenor Myanmar case in lecture 2.",
        "After the military coup Telenor sold its Myanmar business. Critics gave the exit a name "
        "that questions whether leaving was responsible.",
        "<p>Recall the heading of the criticism on the slide.</p>",
    ),
    q="<p>Telenor's exit from Myanmar in 2021 was criticised as:</p>",
    alternativer=[
        R("Irresponsible disengagement"),
        F("Greenwashing", "Greenwashing is about overstating how green a firm is."),
        F("Moral muteness", "Moral muteness is managers avoiding moral talk."),
        F("Delegated philanthropy", "Delegated philanthropy is CSR on behalf of stakeholders."),
    ],
    kort="<p><b>Irresponsible disengagement.</b> Telenor was accused of sharing user data with "
         "the junta and selling to a buyer closely linked to it.</p>",
    full="<p>Telenor entered Myanmar in 2014 to help build society. After the February 2021 "
         "coup it sold, saying it could not operate according to its values. Critics called "
         "it irresponsible disengagement: it was accused of sharing sensitive user data with "
         "the junta and sold to a company closely linked to it. Exit is not automatically "
         "responsible if the buyer continues the harm.</p><p><b>Remember:</b> leaving can "
         "move the harm instead of ending it.</p>",
)

statisk(
    "eti-k33", tema="etikk", type="fakta",
    hjelp=hjelp3(
        "Topic: Telenor's own reason for selling its Myanmar business.",
        "After the coup Telenor said it had no choice but to sell. Its statement refers to how "
        "it had come to Myanmar to operate.",
        "<p>Recall what Telenor said it could no longer do in Myanmar.</p>",
    ),
    q="<p>In August 2021, Telenor said it had no choice but to sell in Myanmar because:</p>",
    alternativer=[
        R("It could not operate by its values and laws"),
        F("The Myanmar business was no longer profitable enough", "Telenor's statement did not give profit as the reason."),
        F("Norwegian law banned telecom operations in Myanmar", "No Norwegian ban is mentioned in the case."),
        F("Its shareholders voted to leave the country", "The case mentions no shareholder vote."),
    ],
    kort="<p><b>It could not operate by its values and laws.</b> It said it could not operate "
         "according to its values and international laws and standards.</p>",
    full="<p>The slide quotes Telenor: it will not be possible to operate according to its "
         "values and international laws and standards in the way it came to Myanmar to do. "
         "The coup had brought surveillance pressures and an ethical conflict. The critics "
         "replied that the sale itself was irresponsible.</p><p><b>Remember:</b> Telenor "
         "cited its values and international law.</p>",
)


# =====================================================================
# eksternaliteter · forelesning 3
# =====================================================================

# --- definition of an externality ---
statisk(
    "ext-k13", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: recognising an externality.",
        "An externality is a positive or negative effect on agents not involved in producing "
        "or consuming the product.",
        "<p>Ask who bears the harm and whether the factory pays for it.</p>",
    ),
    q="<p>A factory's waste water harms fishermen downstream. The factory does not pay for the "
      "harm. For the factory, this is:</p>",
    alternativer=[
        R("A negative externality"),
        F("A private production cost", "The factory does not pay it, so it is not in its costs."),
        F("A stranded asset", "A stranded asset loses value when a process becomes obsolete."),
        F("An internalised cost", "It is not internalised until the factory has to bear it."),
    ],
    kort="<p><b>A negative externality.</b> The harm lands on people outside the factory's "
         "production and sales.</p>",
    full="<p>An externality is a positive or negative effect on agents not involved in the "
         "production or consumption of the product. The fishermen neither make nor buy the "
         "factory's goods, so the harm is external and the factory's price ignores it. A "
         "lawsuit or a tax would internalise it, as in the Velsicol case.</p>"
         "<p><b>Remember:</b> a cost on an outsider is an externality.</p>",
)

janei(
    "ext-j06", tema="eksternaliteter",
    q="<p>Can an externality be positive?</p>",
    ja=True,
    felle="<p>The definition says «positive or negative effect» on agents outside the "
          "activity.</p>",
    kort="<p><b>Yes.</b> An externality is a positive or negative effect on agents not "
         "involved in production or consumption.</p>",
    full="<p>Lecture 3 defines an externality as a positive or negative effect on agents not "
         "involved in the production or consumption of the product or service. The 2×2 has "
         "positive examples too: R&amp;D in production and vaccines in consumption.</p>"
         "<p><b>Remember:</b> externalities can be positive or negative.</p>",
    hjelp=hjelp3("Topic: the definition of an externality.",
                 "Lecture 3 defines an externality by who it affects and allows for both signs.",
                 "<p>Recall the first words of the definition.</p>"),
)

# --- market failure ---
statisk(
    "ext-k14", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: market failure in lecture 3.",
        "When the free market fails to allocate resources at the socially optimal level, the "
        "lecture names the consequence for society.",
        "<p>Ask what society loses when allocation is not optimal.</p>",
    ),
    q="<p>Market failure leads to:</p>",
    alternativer=[
        R("A loss in social welfare"),
        F("Higher profits for every firm", "In the two-firm example each firm earns less when both pollute."),
        F("A legislative ban", "A ban is a way to internalise, not a result of market failure."),
        F("Prices set by government", "A free market sets prices without government intervention."),
    ],
    kort="<p><b>A loss in social welfare.</b> The free market allocates resources at a level "
         "that is not socially optimal.</p>",
    full="<p>Market failure: the free market fails to allocate resources at the social "
         "optimal level, which gives a loss in social welfare. Externalities are one cause. In "
         "the two-firm example, welfare is 140 when both pollute and 150 when both use the "
         "clean technology.</p><p><b>Remember:</b> market failure = welfare loss.</p>",
)

janei(
    "ext-j07", tema="eksternaliteter",
    q="<p>In a free-market economy, does government policy set the prices of goods and services?</p>",
    ja=False,
    felle="<p>The definition says prices reach equilibrium without intervention by "
          "government policy.</p>",
    kort="<p><b>No.</b> Prices are set freely by supply and demand, without government "
         "intervention.</p>",
    full="<p>A free-market (liberal market) economy is one where prices are set freely by "
         "supply and demand and reach equilibrium without intervention by government policy. "
         "Externalities show why such prices can be wrong: they leave out effects on "
         "outsiders.</p><p><b>Remember:</b> free market = supply and demand, no "
         "government.</p>",
    hjelp=hjelp3("Topic: the free-market economy in lecture 3.",
                 "The lecture defines a free-market economy by who sets prices.",
                 "<p>Ask who sets prices in a free market.</p>"),
)

# --- two-firm example ---
statisk(
    "ext-k15", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the two-firm example in lecture 3.",
        "Each firm compares its own profit under the two technologies. Social welfare also "
        "counts the cost each firm imposes on the other.",
        "<p>Compare each firm's own profit under the two options.</p>",
    ),
    q="<p>Two profit-maximising firms can each use a polluting technology that imposes a cost on the other. Why do both choose it?</p>",
    alternativer=[
        R("Each firm's profit is higher with it"),
        F("Social welfare is higher with it", "Welfare is higher when both choose the clean technology."),
        F("The clean technology brings in less revenue", "Revenue is the same under both options."),
        F("Regulation requires the polluting technology", "No regulation appears in the example."),
    ],
    kort="<p><b>Each firm's profit is higher with it.</b> Profit is 80 against 75, because "
         "the cost of 10 lands on the other firm.</p>",
    full="<p>Option 1: revenue 100, cost 20, cost of 10 to the other firm. Option 2: revenue "
         "100, cost 25, no external cost. Each profit-maximising firm picks option 1 (80 "
         "against 75). Social welfare is 140 with option 1 and 150 with option 2. Private and "
         "social optimum differ because of the externality.</p><p><b>Remember:</b> firms "
         "pick on own profit, society loses.</p>",
)

statisk(
    "ext-k16", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: who bears the external cost in the two-firm example.",
        "In the example each polluting firm imposes a cost of toxic water waste on someone "
        "outside its own production.",
        "<p>Read the example: the cost is to whom?</p>",
    ),
    q="<p>In the two-firm example, the external cost of each firm's polluting technology is "
      "borne by:</p>",
    alternativer=[
        R("The other firm"),
        F("Its own customers", "The firm's customers are not the ones hit in the example."),
        F("Its own shareholders", "Shareholders keep the higher profit of the polluting option."),
        F("The government", "No public budget appears in the example."),
    ],
    kort="<p><b>The other firm.</b> Each firm's toxic water waste costs the other firm "
         "10.</p>",
    full="<p>In the example firm A's polluting option costs firm B 10 and vice versa. Each "
         "firm ignores the cost it imposes because it lands on the other. When both pollute, "
         "each ends up with 70 instead of 75: both are worse off than if both had chosen "
         "clean.</p><p><b>Remember:</b> the external cost falls on the other firm.</p>",
)

# --- market outcome with externalities ---
statisk(
    "ext-k17", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the price effect of a negative production externality.",
        "The market prices only the producer's own cost. The marginal societal cost curve lies "
        "above supply.",
        "<p>Compare the market price with the price at the social optimum.</p>",
    ),
    q="<p>With a negative production externality, the free-market price is:</p>",
    alternativer=[
        R("Below the socially optimal price"),
        F("Above the socially optimal price", "This reverses the direction of the distortion."),
        F("Equal to the socially optimal price", "The external cost is missing from the market price."),
        F("Set by the marginal societal cost", "The market price follows marginal production cost."),
    ],
    kort="<p><b>Below the socially optimal price.</b> Part of the cost is paid by others, so "
         "the good is too cheap.</p>",
    full="<p>Supply is the marginal production cost. With a negative production externality "
         "the marginal societal cost lies above it. The market settles where demand meets "
         "supply, so the price P<sub>e</sub> is below P<sub>so</sub> and the quantity "
         "Q<sub>e</sub> is above Q<sub>so</sub>.</p><p><b>Remember:</b> negative "
         "externality: price too low, quantity too high.</p>",
)

# --- enlarged production function ---
statisk(
    "ext-k18", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the enlarged production function in lecture 3.",
        "It adds three kinds of capital, waste and flows of resources and energy to the "
        "neoclassical Q = F(K, L).",
        "<p>Match each letter to the capital it stands for.</p>",
    ),
    q="<p>In the enlarged production function q + w = F(K, L, N, S, H; r, e), N stands "
      "for:</p>",
    alternativer=[
        R("Natural capital"),
        F("Human capital", "Human capital is H."),
        F("Social capital", "Social capital is S."),
        F("Net output", "Output is q and waste is w."),
    ],
    kort="<p><b>Natural capital.</b> N, S and H are natural, social and human capital.</p>",
    full="<p>The neoclassical function Q = F(K, L) uses only capital and labour. The enlarged "
         "function, based on ecological economics, adds natural (N), social (S) and human (H) "
         "capital, flows of natural resources and energy (r, e) and waste (w) on the output "
         "side. Waste and the use of natural capital are not physically embodied in the "
         "product: the root cause of externalities.</p><p><b>Remember:</b> N = natural "
         "capital.</p>",
)

janei(
    "ext-j08", tema="eksternaliteter",
    q="<p>Does the neoclassical production function Q = F(K, L) include natural capital?</p>",
    ja=False,
    felle="<p>K and L are capital and labour. Natural capital is added only in the enlarged "
          "production function.</p>",
    kort="<p><b>No.</b> It has only capital and labour. The enlarged function adds natural, "
         "social and human capital.</p>",
    full="<p>Lecture 3 contrasts the neoclassical Q = F(K, L) with the enlarged function "
         "q + w = F(K, L, N, S, H; r, e). The enlarged one adds natural, social and human "
         "capital, resource and energy flows and waste. What the neoclassical function leaves "
         "out is what ends up as externalities.</p><p><b>Remember:</b> neoclassical = K and "
         "L only.</p>",
    hjelp=hjelp3("Topic: the two production functions in lecture 3.",
                 "One production function has two inputs; the enlarged one adds more.",
                 "<p>Read off the inputs in Q = F(K, L).</p>"),
)

# --- internalisation ---
statisk(
    "ext-k19", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the definition of internalisation in lecture 3.",
        "Internalisation is a process that brings external costs or benefits into something "
        "belonging to the parties of the activity.",
        "<p>Ask where an external cost must appear for the polluter to react.</p>",
    ),
    q="<p>Internalisation incorporates the costs or benefits of external effects into:</p>",
    alternativer=[
        R("The decisions and prices of the parties involved"),
        F("The budgets of third parties who suffer the harm", "The aim is that those responsible bear the cost."),
        F("Shareholders' dividend payments", "Dividends are not part of the definition."),
        F("National statistics on the economy's total emissions", "Measurement alone does not change decisions or prices."),
    ],
    kort="<p><b>The decisions and prices of the parties involved.</b> Those responsible then "
         "bear the costs or enjoy the benefits.</p>",
    full="<p>Internalisation of externalities is the process of incorporating the costs or "
         "benefits of external effects into the decision-making and pricing mechanisms of "
         "the parties involved in an economic activity. The aim is to make those responsible "
         "bear the costs or enjoy the benefits of their actions.</p><p><b>Remember:</b> "
         "internalise = into the polluter's decisions and prices.</p>",
)

# --- who internalises externalities ---
statisk(
    "ext-k20", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the five groups that can push internalisation.",
        "Lecture 3 lists government, civil society, investors, corporates and consumers, each "
        "with its own tools.",
        "<p>Match media attention to one of the five groups.</p>",
    ),
    q="<p>Which group internalises externalities through media attention?</p>",
    alternativer=[
        R("Civil society"),
        F("The government", "Government uses taxes, quotas, subsidies and campaigns."),
        F("Investors", "Investors use investment and lending strategy and engagement."),
        F("Consumers", "Consumers buy sustainable products and services."),
    ],
    kort="<p><b>Civil society.</b> Its tools are media attention and sensibilisation.</p>",
    full="<p>Government: taxes, quotas, subsidies, awareness campaigns. Civil society: media "
         "attention and sensibilisation. Investors: externalities in investment and lending "
         "strategy, engagement. Corporates: costs of externalities in business practices. "
         "Consumers: buying sustainable products. Innovation by competitors can also force "
         "internalisation.</p><p><b>Remember:</b> media attention = civil society.</p>",
)

janei(
    "ext-j09", tema="eksternaliteter",
    q="<p>Can innovation by competitors force companies to internalise their externalities?</p>",
    ja=True,
    felle="<p>The slide on who internalises ends with a line on competitors' innovation.</p>",
    kort="<p><b>Yes.</b> A rival's cleaner product can make a firm's externalities a "
         "commercial problem before any law does.</p>",
    full="<p>Besides government, civil society, investors, corporates and consumers, lecture 3 "
         "notes that innovation by competitors may force companies to internalise their "
         "externalities. The manual's illustration is Tesla pushing other carmakers.</p>"
         "<p><b>Remember:</b> competition can internalise too.</p>",
    hjelp=hjelp3("Topic: what can force internalisation.",
                 "Lecture 3 lists five groups and adds one more force.",
                 "<p>Ask whether a rival's product can change what a firm must pay for.</p>"),
)

# --- Unerman spectrum ---
statisk(
    "ext-k21", tema="eksternaliteter", type="fakta",
    hjelp=hjelp3(
        "Topic: Unerman, Bebbington and O'Dwyer's (2018) spectrum of internalisation.",
        "The spectrum runs from an unrecognised externality, through recognised risks and "
        "voluntary initiatives, to steps where the law imposes costs or bans the activity.",
        "<p>Place taxes and fines on the spectrum.</p>",
    ),
    q="<p>On Unerman et al.'s spectrum, taxes and fines are:</p>",
    alternativer=[
        R("Mandatory partial internalisation"),
        F("Full internalisation of the impact", "Full internalisation comes through a legislative ban."),
        F("Voluntary initiatives by the firm", "Taxes and fines are not voluntary."),
        F("Recognised risks and opportunities", "That step comes before any cost is imposed."),
    ],
    kort="<p><b>Mandatory partial internalisation.</b> Only a ban internalises "
         "fully.</p>",
    full="<p>Unerman, Bebbington and O'Dwyer (2018) see internalisation as a spectrum: an "
         "unrecognised externality; risks and opportunities recognised as values and science "
         "change; voluntary initiatives; mandatory internalisation of part of the impact "
         "(taxes, fines); full internalisation through a legislative ban.</p>"
         "<p><b>Remember:</b> taxes and fines are partial and mandatory.</p>",
)

statisk(
    "ext-d01", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: two neighbouring steps on Unerman et al.'s spectrum.",
        "Moving up the spectrum, internalisation becomes stricter: from recognising risks, to "
        "voluntary steps, to costs imposed by law, to a ban.",
        "<p>Check each statement for order, content and what each step brings the firm.</p>",
    ),
    q="<p>Which of these is true of voluntary initiatives but not of mandatory "
      "internalisation on Unerman et al.'s spectrum?</p>",
    alternativer=[
        R("They can bring cost savings and new income"),
        F("They sit further along the spectrum", "Mandatory internalisation sits further along."),
        F("They amount to a full legislative ban", "A ban is full internalisation, the last step."),
        F("They are imposed on the firm by law",
          "Costs imposed by law are what makes internalisation mandatory."),
    ],
    kort="<p><b>They can bring cost savings and new income.</b> Voluntary initiatives cost "
         "money to mitigate, but can also pay back.</p>",
    full="<p>Unerman, Bebbington and O'Dwyer (2018): voluntary initiatives bring mitigation "
         "costs but also cost savings and new income. Further along, mandatory "
         "internalisation imposes part of the impact on the firm. Full internalisation "
         "comes only through a legislative ban. The steps grow stricter along the "
         "spectrum.</p><p><b>Remember:</b> voluntary steps can pay for themselves.</p>",
)

# --- territoriality of jurisdiction (del III, skille) ---
statisk(
    "ext-d02", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: the limitations to internalising externalities.",
        "Lecture 3 names three limitations, each with its own mechanism. All of them stop "
        "firms from bearing the full cost of their externalities.",
        "<p>Find the statement that holds for one limitation and not the other.</p>",
    ),
    q="<p>Which of these is true of territoriality of jurisdiction but not of "
      "greenwashing?</p>",
    alternativer=[
        R("Production moves to regions with weaker regulation"),
        F("Outsiders cannot verify how green the firm is",
          "That is the information asymmetry behind greenwashing."),
        F("It limits how far externalities are internalised",
          "Both are limitations to internalisation."),
        F("It makes the firm pay for its emissions",
          "Paying for emissions is internalisation; territoriality is a way to avoid it."),
    ],
    kort="<p><b>Production moves to regions with weaker regulation.</b> Greenwashing works "
         "through what outsiders can and cannot see.</p>",
    full="<p>Territoriality of jurisdiction: firms shift production to regions with weaker "
         "rules, as after California's cap-and-trade (Bartram, Hou and Kim 2022). "
         "Information asymmetry: greenwashing, where outsiders cannot verify claims. Both "
         "are limitations, so that shared feature cannot tell them apart.</p>"
         "<p><b>Remember:</b> territoriality moves the plant, greenwashing hides the "
         "facts.</p>",
)

# --- greenwashing (del III, scenario) ---
statisk(
    "ext-d03", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: the limitations to internalisation and Duchin, Gao and Xu (2024).",
        "A firm can look greener without the planet gaining, when outsiders cannot see what "
        "happens to the emissions.",
        "<p>Ask what the investors cannot see after the sale.</p>",
    ),
    q="<p>A listed utility sells its coal plant to a private buyer and reports much lower "
      "emissions. The plant keeps running under the less monitored owner. This illustrates "
      "which limitation?</p>",
    alternativer=[
        R("Information asymmetry: greenwashing"),
        F("Political frictions", "Political frictions are policy uncertainty and lobbying."),
        F("Stranded assets", "The plant keeps running and earning, so it has not lost its value."),
        F("Full internalisation", "Full internalisation is a ban, not a limitation."),
    ],
    kort="<p><b>Information asymmetry: greenwashing.</b> The firm looks greener but the "
         "emissions continue out of sight.</p>",
    full="<p>Duchin, Gao and Xu (2024): one common way for public firms to become greener is "
         "to sell polluting assets to private firms, which are much less monitored. The "
         "seller's footprint shrinks but total emissions need not fall. Lecture 3 lists this "
         "under information asymmetry: greenwashing.</p><p><b>Remember:</b> a greener firm "
         "is not a greener planet.</p>",
)

# --- political frictions ---
statisk(
    "ext-k22", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the third limitation to internalisation.",
        "Lecture 3 names three limitations: territoriality, information asymmetry and "
        "political frictions. The last one has two parts.",
        "<p>Find the pair that belongs to politics.</p>",
    ),
    q="<p>As a limitation to internalisation, political frictions refer to:</p>",
    alternativer=[
        R("Policy uncertainty and lobbying"),
        F("Weaker regulation in other regions", "That is territoriality of jurisdiction."),
        F("Greenwashing by listed firms", "That is information asymmetry."),
        F("Consumer behaviour and preferences", "That is a source of uncertainty."),
    ],
    kort="<p><b>Policy uncertainty and lobbying.</b> Firms spend more on anti-climate than on "
         "pro-climate lobbying.</p>",
    full="<p>The three limitations: territoriality of jurisdiction (firms move production), "
         "information asymmetry (greenwashing) and political frictions (policy uncertainty, "
         "lobbying). Leippold, Sautner and Yu (2024) find that firms on average spend more on "
         "anti-climate than on pro-climate lobbying.</p><p><b>Remember:</b> political "
         "frictions = uncertainty and lobbying.</p>",
)

statisk(
    "ext-k23", tema="eksternaliteter", type="fakta",
    hjelp=hjelp3(
        "Topic: the studies behind the three limitations in lecture 3.",
        "Each limitation has a study: one on firms moving production after cap-and-trade, one "
        "on selling polluting assets and one on lobbying.",
        "<p>Match lobbying to its study.</p>",
    ),
    q="<p>Who studied how much firms spend on pro-climate and anti-climate lobbying?</p>",
    alternativer=[
        R("Leippold, Sautner and Yu (2024)"),
        F("Duchin, Gao and Xu (2024)", "They studied public firms selling polluting assets."),
        F("Bartram, Hou and Kim (2022)", "They studied firms shifting production after cap-and-trade."),
        F("Unerman, Bebbington and O'Dwyer (2018)", "They gave the spectrum of internalisation."),
    ],
    kort="<p><b>Leippold, Sautner and Yu (2024).</b> Their study is the evidence for political "
         "frictions.</p>",
    full="<p>Lecture 3 gives one study per limitation. Territoriality: Bartram, Hou and Kim "
         "(2022). Greenwashing: Duchin, Gao and Xu (2024). Political frictions: Leippold, "
         "Sautner and Yu (2024), who find more spending on anti-climate than on pro-climate "
         "lobbying.</p><p><b>Remember:</b> lobbying = Leippold, Sautner and Yu.</p>",
)

# --- integrated value (del III, scenario) ---
statisk(
    "ext-d04", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: measuring the effect of internalisation in lecture 3.",
        "Schoenmaker and Schramade value a production process by counting its social and "
        "environmental effects next to its financial value.",
        "<p>Ask which approach can prefer a process with lower profit.</p>",
    ),
    q="<p>A chemicals firm compares two processes. The new one earns slightly less profit but "
      "does far less harm to people and nature. Counting that harm, it is worth more. Choosing "
      "it follows:</p>",
    alternativer=[
        R("The integrated value approach"),
        F("Shareholder value maximisation", "That approach would keep the more profitable process."),
        F("SF 1.0", "SF 1.0 still maximises F, with S and E only as constraints."),
        F("Pass-on of the carbon charge", "Pass-on is about who pays a carbon charge."),
    ],
    kort="<p><b>The integrated value approach.</b> I = F + S + E is higher, so the process "
         "with lower F wins.</p>",
    full="<p>Integrated value I = F + S + E counts external costs as negative S and E. In "
         "Schoenmaker and Schramade's figure the optimised process has lower F (14 against "
         "15) but higher I (12 against 9). Optimising I is the SF 2.0 objective.</p>"
         "<p><b>Remember:</b> with integrated value, lower profit can be the better "
         "choice.</p>",
)

# --- stranded assets ---
statisk(
    "ext-k24", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: stranded assets in lecture 3.",
        "Once government, employees or the public make a firm pay for its externalities, an "
        "old process can become obsolete. Its assets are then affected.",
        "<p>Ask what happens to the value of a plant nobody wants to run.</p>",
    ),
    q="<p>Stranded assets are assets that:</p>",
    alternativer=[
        R("Lose financial value when a process becomes obsolete"),
        F("Are sold to less monitored private firms", "That is the Duchin, Gao and Xu finding."),
        F("Are moved to regions with weaker regulation", "That is territoriality of jurisdiction."),
        F("Earn government subsidies for switching to clean technology", "Subsidies are a government tool to internalise."),
    ],
    kort="<p><b>Lose financial value when a process becomes obsolete.</b> Internalisation by "
         "others can strand a polluting process.</p>",
    full="<p>When government (taxation, regulation), employees (strikes, talent drain) or the "
         "public (reputation, customer strikes) make a firm pay for its externalities, the old "
         "process becomes obsolete and its assets become stranded: they lose financial "
         "value.</p><p><b>Remember:</b> stranded = value lost when the process is "
         "obsolete.</p>",
)

statisk(
    "ext-k25", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: why a firm may internalise before it is forced to.",
        "Read integrated value as what the firm would be worth if every externality were "
        "charged to it. Waiting for others to charge it carries a risk.",
        "<p>Ask what happens to an old polluting process once others make the firm pay.</p>",
    ),
    q="<p>Firms and their financiers may internalise early to avoid:</p>",
    alternativer=[
        R("Stranded assets"),
        F("Positive externalities", "Positive externalities are benefits to others, not a threat."),
        F("Higher integrated value", "Internalising early tends to raise integrated value."),
        F("Scenario analysis", "Scenario analysis is a tool for handling uncertainty."),
    ],
    kort="<p><b>Stranded assets.</b> If others force internalisation, the old process becomes "
         "obsolete and loses value.</p>",
    full="<p>The manual reads integrated value as what the firm would be worth if every "
         "externality were charged to it. Once government, employees or the public charge "
         "it, the old process becomes obsolete and its assets are stranded. Internalising "
         "first avoids that.</p><p><b>Remember:</b> early internalisation protects against "
         "stranded assets.</p>",
)

# --- sources of uncertainty ---
statisk(
    "ext-k26", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the sources of uncertainty about internalisation.",
        "Nobody knows when or how hard an externality will be internalised. Lecture 3 names "
        "three sources of that uncertainty.",
        "<p>Find the option that is on the lecture's list.</p>",
    ),
    q="<p>Which of these is one of the three sources of uncertainty about internalisation?</p>",
    alternativer=[
        R("Technology"),
        F("Interest rates", "Interest rates are not on the lecture's list."),
        F("Exchange rates", "Exchange rates are not on the lecture's list."),
        F("Territoriality of jurisdiction", "Territoriality is a limitation to internalisation."),
    ],
    kort="<p><b>Technology.</b> The three are technology, policy and consumer behaviour and "
         "preferences.</p>",
    full="<p>Lecture 3 names technology, policy and consumer behaviour and preferences as the "
         "sources of uncertainty about when and how hard an externality will be internalised. "
         "Territoriality is one of the three limitations, a different list. Scenario analysis "
         "and stress testing are the tools to handle the uncertainty.</p>"
         "<p><b>Remember:</b> technology, policy, consumers.</p>",
)

statisk(
    "ext-k27", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: classifying an uncertainty about internalisation.",
        "Lecture 3 names sources of uncertainty about when and how hard an externality will be "
        "internalised. It lists the limitations to internalisation.",
        "<p>Ask who decides when a carbon tax comes.</p>",
    ),
    q="<p>Uncertainty about when a carbon tax will be introduced is best described as:</p>",
    alternativer=[
        R("Policy uncertainty"),
        F("Technology uncertainty", "Technology uncertainty is about when cleaner technology becomes cheap enough."),
        F("Consumer behaviour uncertainty", "This is about how buyers act and what they prefer."),
        F("Information asymmetry", "Information asymmetry is about what outsiders can verify."),
    ],
    kort="<p><b>Policy uncertainty.</b> A carbon tax is a government decision.</p>",
    full="<p>A carbon tax is a policy choice, so its timing is policy uncertainty, one of "
         "lecture 3's three sources of uncertainty about internalisation. Technology and "
         "consumer behaviour are the other two sources, but neither is decided by government. "
         "Information asymmetry is a limitation to internalisation.</p><p><b>Remember:</b> "
         "government decisions = policy uncertainty.</p>",
)

# --- scenario analysis and stress testing ---
statisk(
    "ext-k28", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the steps of scenario analysis in lecture 3.",
        "Scenario analysis has four steps: one about what matters most, one about building "
        "scenarios, one about presenting them and one about how likely they are.",
        "<p>Ask what you need before you can build any scenario.</p>",
    ),
    q="<p>Which step comes first in scenario analysis?</p>",
    alternativer=[
        R("Determine the most important uncertainties"),
        F("Weigh the probability of each scenario", "Weighing probabilities is the last step."),
        F("Re-present the scenarios", "Presenting comes after the scenarios are built."),
        F("Elaborate the scenarios", "You need the key uncertainties before you can elaborate."),
    ],
    kort="<p><b>Determine the most important uncertainties.</b> Then elaborate, present and "
         "weigh the scenarios.</p>",
    full="<p>Scenario analysis in lecture 3: determine the most important uncertainties; "
         "elaborate scenarios (developments, trends, possible external actions); re-present "
         "the scenarios; weigh the probability of each. Stress testing instead looks only at "
         "a drastic case.</p><p><b>Remember:</b> uncertainties first, probabilities "
         "last.</p>",
)

statisk(
    "ext-d05", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: the tools for dealing with uncertainty about internalisation.",
        "Lecture 3 gives two tools: one builds and weighs several scenarios, the other looks "
        "at a single drastic case.",
        "<p>Ask whether the bank looks at several futures or only at one severe case.</p>",
    ),
    q="<p>A bank looks only at one drastic case: carbon prices spike and a recession hits at "
      "the same time. It asks how its loan book would fare. The bank is doing:</p>",
    alternativer=[
        R("A stress test"),
        F("A real option valuation", "A real option values the flexibility to wait or switch."),
        F("A pass-on analysis", "Pass-on is about how much of a charge reaches customers."),
        F("An integrated value analysis", "Integrated value adds F, S and E for one process."),
    ],
    kort="<p><b>A stress test.</b> It asks how the firm would fare in a single drastic "
         "scenario.</p>",
    full="<p>Scenario analysis determines the key uncertainties, elaborates scenarios and "
         "weighs the probability of each. Stress testing asks what if everything goes wrong: "
         "how the company would fare in a drastic scenario. The bank's single severe case is "
         "a stress test.</p><p><b>Remember:</b> one drastic case = stress test; several "
         "weighted = scenario analysis.</p>",
)

# --- climate scenarios ---
statisk(
    "ext-k29", tema="eksternaliteter", type="fakta",
    hjelp=hjelp3(
        "Topic: the source of the climate scenarios in lecture 3.",
        "The lecture's climate scenarios come from a network of central banks and supervisors.",
        "<p>Ask which organisation is built around the financial system.</p>",
    ),
    q="<p>The climate scenarios used by central banks and supervisors come from:</p>",
    alternativer=[
        R("The Network for Greening the Financial System"),
        F("The UN Principles for Responsible Investment", "The PRI is cited for investor demand in lecture 1."),
        F("The European Commission", "The Commission gives a definition in lecture 1."),
        F("The UK Advertising Standards Authority", "The ASA banned Shell adverts in the greenwashing example."),
    ],
    kort="<p><b>The Network for Greening the Financial System.</b> The NGFS scenarios are "
         "used to handle climate uncertainty.</p>",
    full="<p>Lecture 3 uses the NGFS (Network for Greening the Financial System) climate "
         "scenarios. They combine transition risk, from policy and technology changes, with "
         "physical risk, from the warming itself. Scenarios with less warming carry more "
         "transition risk; scenarios with more warming carry more physical risk.</p>"
         "<p><b>Remember:</b> climate scenarios = NGFS.</p>",
)

statisk(
    "ext-d06", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "Topic: the two kinds of climate risk in the climate scenarios.",
        "Climate scenarios trade off two risks: one from changes in policy and technology, the "
        "other from the warming itself.",
        "<p>Ask which risk comes from acting on climate and which from not acting.</p>",
    ),
    q="<p>Which statement correctly distinguishes transition risk from physical risk in climate scenarios?</p>",
    alternativer=[
        R("Transition risk is higher in paths with less warming"),
        F("Physical risk is higher in paths with less warming",
          "Less warming means less damage from climate change itself."),
        F("A hot house world carries the highest transition risk",
          "In a hot house world climate policy stays weak."),
        F("Transition risk comes from floods and heatwaves",
          "Floods and heatwaves are physical risk."),
    ],
    kort="<p><b>Transition risk is higher in paths with less warming.</b> Strong climate "
         "policy limits warming but changes the economy fast.</p>",
    full="<p>Transition risk comes from policy, technology and market changes on the way to a "
         "low-carbon economy, so it is high where warming is limited. Physical risk comes from "
         "climate change itself, so it is high where warming is large, as in a hot house "
         "world. The two risks move in opposite directions across scenarios.</p>"
         "<p><b>Remember:</b> less warming, more transition risk; more warming, more physical "
         "risk.</p>",
)

# --- Air France-KLM case ---
statisk(
    "ext-k30", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: the first step of the Air France-KLM case.",
        "The case puts a price on the airline's environmental impact by applying a carbon "
        "price to its scope 1 and 2 CO₂ emissions.",
        "<p>Ask which two numbers you multiply to price emissions.</p>",
    ),
    q="<p>In the Air France-KLM case, the CO₂ charge is calculated as:</p>",
    alternativer=[
        R("Carbon price times emissions"),
        F("Carbon price times sales", "The charge is applied to tonnes of CO₂, not to sales."),
        F("EBIT times the pass-on rate", "Pass-on comes in the second step and reduces the hit."),
        F("Emissions divided by EBIT", "Dividing by EBIT compares the charge with profit afterwards."),
    ],
    kort="<p><b>Carbon price times emissions.</b> The charge is then compared with EBIT and "
         "sales.</p>",
    full="<p>Step 1: CO₂ charge = carbon price × emissions, whether or not such a tax is in "
         "place. Step 2: the EBIT hit is the charge times one minus the pass-on rate. The "
         "exam asks for directions: the charge scales with carbon price and emissions; "
         "pass-on shrinks the EBIT hit.</p><p><b>Remember:</b> charge = price × "
         "tonnes.</p>",
)

statisk(
    "ext-k31", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "Topic: pass-on in the Air France-KLM case.",
        "How much of a carbon charge an airline can pass on depends on how its customers react "
        "to higher fares, which depends on the market it operates in.",
        "<p>Ask what kind of market makes higher fares hard to charge.</p>",
    ),
    q="<p>The Air France-KLM case suggests pass-on is likely low because the airline industry "
      "is:</p>",
    alternativer=[
        R("Price-competitive"),
        F("Heavily subsidised", "Subsidies are not the reason given in the case."),
        F("Free of carbon regulation", "The case is about a carbon charge being applied."),
        F("Dominated by one airline", "A single dominant airline would find it easier to raise fares."),
    ],
    kort="<p><b>Price-competitive.</b> Customers switch if fares rise, so little of the charge "
         "can be passed on.</p>",
    full="<p>The EBIT hit is the charge times one minus the pass-on rate. The more the "
         "airline can pass on, the smaller the hit. In a price-competitive industry fares are "
         "hard to raise, so pass-on is likely low and the hit large. Net income was already "
         "negative in the case year.</p><p><b>Remember:</b> competition limits pass-on.</p>",
)
