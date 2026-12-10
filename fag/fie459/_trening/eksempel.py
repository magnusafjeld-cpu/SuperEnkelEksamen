# -*- coding: utf-8 -*-
"""Foreleserens egne eksempelspørsmål («Sample MCQ», Mentimeter, vist i de to
   siste gjesteforelesningene). Magnus fikk tak i dem 7. desember 2026.

   Spørsmålene og alternativene står ordrett som hun skrev dem, og fasiten er
   hennes. Tre ja/nei (id -x med janei) og fem flervalg. Hvert spørsmål ligger
   under temaet til forelesningen det hører til, og alle åtte står dessuten i
   runden «Foreleserens eksempelspørsmål» (temaer.py, SJEKKER).

   Merk esg-x02: forelesning 9 har både cash flow-kanalen og cost of
   capital-kanalen, men fasiten hennes er bare cash flow. Gjennomgangen sier
   det rett ut, så Magnus lærer regelen for eksamen.

   Spesifikasjon: docs/fie459-eksempelstil-spek.md.
"""
from trening_lib import *  # noqa: F401,F403

_KILDE = "<p><i>This is one of the lecturer's own sample questions, word for word.</i></p>"


# ===========================================================================
# Ja/nei (del I-stil)
# ===========================================================================
janei(
    "eti-x01", tema="etikk",
    q="<p>Is utilitarianism classified as a non-consequentialist ethical theory?</p>",
    ja=False,
    felle="<p>Read the negation. Utilitarianism judges an act by its outcomes. A theory that judges by "
          "outcomes is not on the non-consequentialist side.</p>",
    kort="<p><b>No.</b> Utilitarianism judges an act by its consequences for everyone affected, so it is a "
         "consequentialist theory.</p>",
    full="<p>Lecture 2 sorts the ethical theories in two groups. Consequentialist theories judge an act by its "
         "results: ethical egoism (your own outcome) and utilitarianism (the best total outcome for all affected). "
         "Non-consequentialist theories judge the principle behind the act: the ethics of duties (Kant) and the "
         "ethics of rights and justice. The question is easy to miss because of the prefix <i>non</i>. You know "
         "that utilitarianism is consequentialist. The question asks the opposite.</p>"
         "<p><b>Remember:</b> egoism and utilitarianism judge outcomes. Kant, rights and justice judge principles.</p>"
         + _KILDE,
    hjelp=hjelp3("This is about the two families of ethical theories in lecture 2.",
                 "Consequentialist theories judge an act by its results. Non-consequentialist theories judge it by "
                 "the principle behind it.",
                 "<p>Decide what utilitarianism looks at, then read the question again and watch the prefix.</p>"),
)

janei(
    "coa-x01", tema="koalisjoner",
    q="<p>Does backcasting start from a desired future end-state and work backwards to define the pathway?</p>",
    ja=True,
    felle="<p>Starting from today and extending current trends is forecasting. Backcasting goes the other way.</p>",
    kort="<p><b>Yes.</b> Backcasting fixes the end point first and then works back to pathways and actions for "
         "today.</p>",
    full="<p>Lecture 13 presents backcasting as planning «from long-term thinking to short-term action». First "
         "describe the vision and ambitions for the end point (around 2050 in the figure). Then create pathways "
         "with stepping stones from today to that point. Last, formulate concrete actions for now. Forecasting "
         "does the opposite: it starts from today and extrapolates current trends. The lecture's example is "
         "McKinsey's 1.5-degree pathway.</p>"
         "<p><b>Remember:</b> backcasting is destination first, pathway second, action now third.</p>" + _KILDE,
    hjelp=hjelp3("This is about one of the two planning tools for a long transition in lecture 13.",
                 "One way to plan starts from where we are and extends the trend. The other starts from where we "
                 "want to end up.",
                 "<p>Look at the word itself: which direction does the planning run?</p>"),
)

janei(
    "gov-x01", tema="governance",
    q="<p>Can the adaptive markets hypothesis help explain why carbon risk may not yet be fully priced?</p>",
    ja=True,
    felle="<p>«Already in the price» is what the efficient markets hypothesis would say about carbon risk, not "
          "the adaptive markets hypothesis.</p>",
    kort="<p><b>Yes.</b> Under the adaptive markets hypothesis (Lo 2017) a market is less efficient for a new "
         "risk that few investor groups follow, so carbon risk may not be fully priced yet.</p>",
    full="<p>Lecture 5 sets two views of market efficiency side by side. The efficient markets hypothesis (Fama "
         "1970) says prices incorporate all relevant information, so a risk such as carbon is already in the "
         "price. The adaptive markets hypothesis (Lo 2017) says the degree of efficiency depends on how market "
         "participants adapt to a changing environment. Prices reflect as much information as the number and "
         "nature of the groups in the market allow. With few groups or a new risk, the market is less efficient. "
         "That is why carbon risk may be only partly priced.</p>"
         "<p><b>Remember:</b> EMH: already priced. AMH: efficiency varies, so a new risk can be underpriced.</p>"
         + _KILDE,
    hjelp=hjelp3("This is about the two hypotheses on market efficiency in lecture 5.",
                 "One hypothesis says prices always hold all relevant information. The other says efficiency "
                 "depends on how investors adapt to a changing environment.",
                 "<p>Ask which of the two leaves room for a risk that the market has not fully understood yet.</p>"),
)


# ===========================================================================
# Flervalg (del II-stil)
# ===========================================================================
statisk(
    "gov-x02", tema="governance", type="begrep",
    hjelp=hjelp3(
        "This is about the roles in the principal-agent relationship from lecture 5.",
        "One party owns and delegates authority. The other party is hired to act on the owner's behalf.",
        "<p>Ask who delegates and who acts for someone else.</p>",
    ),
    q="<p>In the principal-agent problem within a corporation, the manager acts as the:</p>",
    alternativer=[
        R("Agent"),
        F("Principal", "The principal is the party who delegates authority, that is, the owner."),
        F("Beneficiary", "This is not one of the two roles in the principal-agent relationship."),
        F("Regulator", "A regulator stands outside the firm. It is not a party to the contract between owners and "
                       "managers."),
    ],
    kort="<p><b>Agent.</b> The owner (principal) delegates authority to the manager (agent), who acts on the "
         "owner's behalf.</p>",
    full="<p>Corporate governance issues arise from the separation of ownership and control. In a principal-agent "
         "relationship the principal (the owner or investor) delegates authority to an agent (the manager). The "
         "problem arises because the agent has superior information, chooses her behaviour after the contract "
         "is set and cannot be monitored costlessly. Agency costs are what principals pay to make agents act in "
         "their interest. In class 19 of 79 answered «Principal», so the two roles are easy to swap.</p>"
         "<p><b>Remember:</b> shareholders are principals, managers are agents.</p>" + _KILDE,
)

statisk(
    "stk-x01", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "This is about the shareholder view in lecture 4 and the article it comes from.",
        "Lecture 4 sets the old view (shareholder theory) against the new view (stakeholder theory, Freeman).",
        "<p>Place Friedman on one of the two sides and recall the title of his article.</p>",
    ),
    q="<p>According to Milton Friedman (1970), the social responsibility of business is to:</p>",
    alternativer=[
        R("Increase its profits"),
        F("Maximize stakeholder welfare", "This is the stakeholder view (Freeman), the view Friedman argued "
                                          "against."),
        F("Fund social programmes chosen by managers", "Friedman objected to exactly this: managers spending "
                                                       "shareholders' money on causes of their own choice."),
        F("Eliminate all externalities", "Friedman left externalities to the law and the rules of society, not to "
                                         "the firm."),
    ],
    kort="<p><b>Increase its profits.</b> That is the title of Friedman's 1970 article and the core of "
         "shareholder theory.</p>",
    full="<p>Friedman (1970), «The Social Responsibility of Business Is to Increase Its Profits», is the "
         "shareholder theory, the old view in lecture 4: managers should maximise shareholder value while "
         "conforming to the basic rules of society, both law and ethical custom. The stakeholder theory (Freeman) "
         "is the new view: firms are also responsible to employees, customers, suppliers, the community and the "
         "environment. In class only 25 of 76 chose the right answer and 43 chose «Maximize stakeholder welfare», "
         "so this is the name to drill.</p>"
         "<p><b>Remember:</b> Friedman is profits and shareholders. Freeman is stakeholders.</p>" + _KILDE,
)

statisk(
    "ext-x01", tema="eksternaliteter", type="begrep",
    hjelp=hjelp3(
        "This is about the two tools for handling uncertainty in lecture 3.",
        "One tool sets up several possible developments and weighs the probability of each. The other looks at "
        "one severe case.",
        "<p>Ask which tool looks at many outcomes and which looks at the worst one.</p>",
    ),
    q="<p>Stress-testing differs from scenario analysis in that stress-testing asks:</p>",
    alternativer=[
        R("How the firm would be like if everything goes wrong in a drastic scenario"),
        F("How a firm would be like in each scenario", "Looking at the firm in each of several scenarios is "
                                                       "scenario analysis."),
        F("What the average outcome will be", "Neither tool asks for an average. A stress test looks at the "
                                              "severe end."),
        F("How competitors will react in a drastic scenario", "The test is about the firm itself, not about its "
                                                              "competitors."),
    ],
    kort="<p><b>What if everything goes wrong?</b> A stress test asks how the firm would fare in one drastic "
         "scenario. Scenario analysis looks at several scenarios and weighs their probabilities.</p>",
    full="<p>Nobody knows when or how hard an externality will be internalised. Lecture 3 names three sources of "
         "uncertainty (technology, policy and consumer behaviour) and two tools. Scenario "
         "analysis determines the most important uncertainties, elaborates scenarios and weighs the probability "
         "of each. Stress testing asks «what if everything goes wrong?», that is, how the company would fare in "
         "a drastic scenario. For climate the lecture uses the NGFS scenarios.</p>"
         "<p><b>Remember:</b> scenario analysis is several outcomes weighed. A stress test is the severe one "
         "only.</p>" + _KILDE,
)

statisk(
    "esg-x01", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "This is about what ESG integration is, compared with the other ESG strategies in lectures 8 and 9.",
        "The strategies run from exclusion and screening through integration to engagement and impact. Each one "
        "does something different with ESG information.",
        "<p>Ask which option changes the valuation model itself.</p>",
    ),
    q="<p>Full ESG integration means:</p>",
    alternativer=[
        R("Building ESG issues into the fundamental analysis and valuation itself"),
        F("Excluding all controversial sectors", "That is exclusion, or negative screening. Integration excludes "
                                                 "nothing by itself."),
        F("Voting at shareholder meetings", "That is engagement and voting, a separate strategy."),
        F("Adding an ESG logo to fund marketing", "A label changes nothing in the analysis. That is closer to "
                                                  "greenwashing."),
    ],
    kort="<p><b>ESG inside the valuation.</b> Material ESG issues go into the cash-flow forecasts and possibly the "
         "cost of capital, not next to them.</p>",
    full="<p>ESG integration means asking which value driver each material ESG issue moves: sales growth, "
         "margins, capital expenditures or the cost of capital. Each issue lands in a specific line of the DCF. "
         "That is the difference from an ESG score placed next to the valuation. It is also different from "
         "exclusion (dropping sectors) and from engagement (voting and dialogue). Integration excludes nothing "
         "by itself: a low-ESG firm can still be bought if the price is low enough.</p>"
         "<p><b>Remember:</b> integration changes the model. Exclusion changes the menu. Engagement changes the "
         "firm.</p>" + _KILDE,
)

statisk(
    "esg-x02", tema="esg-priser", type="begrep",
    hjelp=hjelp3(
        "This is about how ESG issues reach firm value in lecture 9.",
        "In a DCF, value is the present value of free cash flows discounted at the cost of capital.",
        "<p>Two options are not channels in the course at all. Between the other two, pick the one the lecture "
        "puts first.</p>",
    ),
    q="<p>ESG issues can affect firm value through which channel:</p>",
    alternativer=[
        R("Cash flow channel"),
        F("Cost of capital channel", "The lecturer's key marks this as wrong, even though lecture 9 also names a "
                                     "cost of capital channel. See the full walkthrough."),
        F("Tax channel", "This is not one of the channels in lecture 9."),
        F("Dividend channel", "This is not one of the channels in lecture 9."),
    ],
    kort="<p><b>Cash flow channel.</b> This is the lecturer's key. Note that her key marks «Cost of capital "
         "channel» as wrong here.</p>",
    full="<p>Lecture 9 names two channels. The cash flow channel runs through revenues, costs (including "
         "litigation), capital expenditures and stranded assets. The cost of capital channel runs through the "
         "discount rate. Both are in the slides. In class 19 of 73 chose cost of capital. Still, the "
         "lecturer's key accepts only the cash flow channel. So her key is stricter than her slides.</p>"
         "<p><b>Rule for the exam:</b> if both channels are options and there is no «both», choose the cash flow "
         "channel. If only one of them is an option, choose that one.</p>"
         "<p><b>Remember:</b> cash flows first: revenues, costs, capex and stranded assets.</p>" + _KILDE,
)
