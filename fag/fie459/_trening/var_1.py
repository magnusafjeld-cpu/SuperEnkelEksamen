# -*- coding: utf-8 -*-
"""Nye formuleringer FIE459, skribent 1: temaene sf (forelesning 1) og etikk (forelesning 2).

   Laget 10. desember 2026. Flyt skal kunne spørre om et begrep på en ny måte når det
   repeteres, så hvert begrep får spørsmål fra vinkler det ikke hadde fra før
   (definisjon, kategori, skille, anvendelse, konsekvens, nektelse). Id-ene er et eget
   navnerom som bare er med i Flyt:

     <prefiks>vjNN  ja/nei (stil 1)
     <prefiks>vkNN  korte flervalg (stil 2)
     <prefiks>vdNN  del III-stil (stil 3)

   Begrepet står i kommentaren «# --- begrep ---» over hver blokk og i
   _begrep_var1.json. Nye begreper («finance as usual», «ESG issue categories»,
   «rights and justice») står i _deler_var1.json.

   Kilder: k1 og k2 i manualen, foilteksten til forelesning 1 og 2 og
   Panopto-tekstingen. Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9."""
from trening_lib import *  # noqa: F401,F403

# =====================================================================
# sf · forelesning 1
# =====================================================================

# --- finance in a nutshell ---
janei(
    "sf-vj01", tema="sf",
    q="<p>Under the CAPM, does a stock with a higher beta have a lower expected return?</p>",
    ja=False,
    felle="<p>The security market line slopes upwards: more systematic risk means a higher "
          "expected return, not a lower one.</p>",
    kort="<p><b>No.</b> A higher beta means more systematic risk, so investors expect a higher "
         "return.</p>",
    full="<p>The CAPM writes E(R<sub>i</sub>) = R<sub>f</sub> + β<sub>i</sub>[E(R<sub>m</sub>) "
         "− R<sub>f</sub>]. Beta is the risk measure and the market risk premium is positive, "
         "so a higher beta raises the expected return. The general rule behind it: higher returns "
         "usually come only at the price of greater risk.</p>"
         "<p><b>Remember:</b> higher beta, higher expected return.</p>",
    hjelp=hjelp3("Topic: risk and return in the CAPM.",
                 "Expected return equals the risk-free rate plus beta times the market risk "
                 "premium.",
                 "<p>Ask which way expected return moves when beta rises.</p>"),
)

statisk(
    "sf-vk01", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the risk measure in the CAPM.",
        "The CAPM prices one kind of risk: the part that cannot be removed by holding many "
        "assets, because it moves with the market as a whole.",
        "<p>Ask which risk a market-wide model can reward.</p>",
    ),
    q="<p>In the CAPM, beta measures:</p>",
    alternativer=[
        R("Systematic risk"),
        F("Idiosyncratic risk", "Firm-specific risk can be diversified away, so the CAPM does "
                                "not price it."),
        F("The risk-free rate", "The risk-free rate is its own term in the formula."),
        F("The market risk premium", "The premium is the market return minus the risk-free "
                                     "rate. Beta scales it."),
    ],
    kort="<p><b>Systematic risk.</b> Beta shows how much a stock moves with the market.</p>",
    full="<p>In E(R<sub>i</sub>) = R<sub>f</sub> + β<sub>i</sub>[E(R<sub>m</sub>) − "
         "R<sub>f</sub>], beta is the risk measure. It captures market-wide risk: a beta of 2 "
         "means the stock tends to move twice as much as the market. Firm-specific risk can be "
         "diversified away and earns no premium.</p>"
         "<p><b>Remember:</b> beta is systematic risk.</p>",
)

statisk(
    "sf-vk02", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the three questions of finance in a nutshell.",
        "Investment decisions are about which real assets to buy. Financing decisions are about "
        "how to pay for them: retained earnings, debt or equity.",
        "<p>Ask whether the option chooses an asset or a source of money.</p>",
    ),
    q="<p>Which of these is a financing decision rather than an investment decision?</p>",
    alternativer=[
        R("Choosing between bonds and shares"),
        F("Building a new factory abroad", "A factory is a tangible real asset: an investment "
                                           "decision."),
        F("Buying a rival's patents", "Patents are intangible real assets: an investment "
                                      "decision."),
        F("Funding research on cleaner engines", "Research is an intangible investment that may "
                                                 "cut future costs."),
    ],
    kort="<p><b>Choosing between bonds and shares.</b> The debt and equity mix is the "
         "capital structure, a financing decision.</p>",
    full="<p>Corporations invest in real assets, tangible and intangible, which generate income: "
         "investment decisions, judged by NPV. They pay for them with retained earnings, debt "
         "(bank loans, bonds) or equity: financing decisions. The third question is the "
         "principal-agent problem between investors and managers.</p>"
         "<p><b>Remember:</b> investment is what to buy; financing is how to pay.</p>",
)

# --- Modigliani-Miller propositions ---
janei(
    "sf-vj02", tema="sf",
    q="<p>In reality, can taxes, bankruptcy costs and information asymmetry make capital "
      "structure matter for a firm?</p>",
    ja=True,
    felle="<p>The irrelevance result holds only in a perfect capital market. Real frictions "
          "break it.</p>",
    kort="<p><b>Yes.</b> Modigliani and Miller assume no frictions. With taxes, bankruptcy costs "
         "and information asymmetry, financing can matter.</p>",
    full="<p>Proposition I says firm value does not depend on capital structure in a perfect "
         "capital market. In reality, taxes, bankruptcy costs, information asymmetry and other "
         "factors influence capital structure decisions. These frictions open the door for "
         "sustainability: if ESG changes risk or what investors know, it can change the cost of "
         "capital.</p><p><b>Remember:</b> irrelevance needs a perfect market.</p>",
    hjelp=hjelp3("Topic: Modigliani and Miller outside the perfect market.",
                 "The propositions rest on a frictionless world.",
                 "<p>Ask what happens to the result when the assumptions fail.</p>"),
)

statisk(
    "sf-vk03", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: what breaks Modigliani and Miller's irrelevance result.",
        "Firm value is independent of the debt and equity mix only when markets have no "
        "frictions. Look for a real-world friction.",
        "<p>Ask which option is a market imperfection.</p>",
    ),
    q="<p>Which of these can make a firm's value depend on its mix of debt and equity?</p>",
    alternativer=[
        R("Bankruptcy costs"),
        F("A positive net present value", "NPV is the investment rule. It says nothing about how "
                                          "the project is financed."),
        F("The risk-free rate", "The risk-free rate exists in a perfect market too."),
        F("Diversification across stocks", "Diversification lowers firm-specific risk for "
                                           "investors. It is not a financing friction."),
    ],
    kort="<p><b>Bankruptcy costs.</b> A friction like this breaks the perfect-market result of "
         "Proposition I.</p>",
    full="<p>Modigliani and Miller show that in a perfect capital market the value of a firm is "
         "independent of its capital structure, while the cost of equity rises linearly with "
         "leverage. Taxes, bankruptcy costs and information asymmetry are the frictions that "
         "make financing matter in practice.</p>"
         "<p><b>Remember:</b> frictions make capital structure matter.</p>",
)

# --- principal-agent problem ---
janei(
    "sf-vj03", tema="sf",
    q="<p>In the principal-agent problem, are shareholders the agents who act on the managers' "
      "behalf?</p>",
    ja=False,
    felle="<p>The roles are reversed: managers act on behalf of the investors who own the "
          "firm.</p>",
    kort="<p><b>No.</b> Shareholders are the principals. Managers are the agents who act for "
         "them.</p>",
    full="<p>The principal-agent problem is a conflict in priorities between a person or group "
         "and the representative authorised to act on their behalf. In a corporation the "
         "investors own the firm (principals) and hire managers to run it (agents). Information "
         "asymmetry lets the agent pursue private benefits.</p>"
         "<p><b>Remember:</b> owners are principals, managers are agents.</p>",
    hjelp=hjelp3("Topic: the roles in the principal-agent problem.",
                 "The principal delegates; the agent acts on the principal's behalf.",
                 "<p>Ask who owns the firm and who runs it.</p>"),
)

janei(
    "sf-vj04", tema="sf",
    q="<p>Can a principal-agent problem arise when managers' priorities differ from those of "
      "the investors they act for?</p>",
    ja=True,
    felle="<p>Differing priorities between the representative and those they represent are "
          "exactly what the problem is about.</p>",
    kort="<p><b>Yes.</b> The problem is a conflict in priorities between investors and the "
         "managers acting for them.</p>",
    full="<p>Shareholders own the firm but do not run it. Managers do and their interests may "
         "be misaligned: they may pursue private benefits. Because investors cannot see "
         "everything managers do, information asymmetry lets the conflict persist. Governance, "
         "disclosure, regulation, auditing and ratings try to reduce it.</p>"
         "<p><b>Remember:</b> different priorities plus hidden information.</p>",
    hjelp=hjelp3("Topic: the source of the principal-agent problem.",
                 "The problem is defined as a conflict between a principal and the agent "
                 "authorised to act for them.",
                 "<p>Ask whether misaligned priorities fit that definition.</p>"),
)

statisk(
    "sf-vk04", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: naming a conflict between a person and their representative.",
        "One concept from finance in a nutshell describes the conflict that arises when someone "
        "authorises another to act for them and their priorities differ.",
        "<p>Ask which option is about delegation inside a firm.</p>",
    ),
    q="<p>A conflict in priorities between a person and the representative authorised to act "
      "for them is called:</p>",
    alternativer=[
        R("The principal-agent problem"),
        F("Moral muteness", "Moral muteness is managers avoiding moral talk at work."),
        F("Delegated philanthropy", "Here stakeholders use the firm to act on their values. "
                                    "There is no conflict in priorities."),
        F("Denial of responsibility", "Denial of responsibility is a rationalisation tactic: “I "
                                      "had no choice”."),
    ],
    kort="<p><b>The principal-agent problem.</b> Managers (agents) act for investors "
         "(principals) and their priorities can differ.</p>",
    full="<p>Corporate finance has three questions: investment, financing and the "
         "principal-agent problem. The last arises from the separation of ownership and "
         "control: shareholders own, managers run. Information asymmetry is its core and "
         "adverse selection and moral hazard are its two forms.</p>"
         "<p><b>Remember:</b> conflict between owner and representative.</p>",
)

statisk(
    "sf-vk05", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: remedies for the principal-agent problem.",
        "The remedies reduce information asymmetry or align managers' incentives: corporate "
        "governance, disclosure requirements, regulations, auditing and ratings.",
        "<p>Ask which option does neither.</p>",
    ),
    q="<p>Which of these is not a way to address the principal-agent problem?</p>",
    alternativer=[
        R("Diversifying the portfolio"),
        F("Disclosure requirements", "Disclosure reduces information asymmetry, so it is a "
                                     "remedy."),
        F("Corporate governance", "Boards and voting rights let owners monitor managers, so it "
                                  "is a remedy."),
        F("Credit and ESG ratings", "Ratings give investors outside information about the firm, "
                                    "so they are a remedy."),
    ],
    kort="<p><b>Diversifying the portfolio.</b> Diversification spreads risk across firms. It "
         "does nothing about managers' hidden actions.</p>",
    full="<p>The remedies are corporate governance, disclosure requirements, regulations, "
         "auditing and credit ratings, among them ESG ratings. Each either gives the principal "
         "more information or limits what the agent can do unobserved. Diversification belongs "
         "to risk and return, not to agency.</p>"
         "<p><b>Remember:</b> remedies reduce information asymmetry.</p>",
)

statisk(
    "sf-vd01", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: recognising a finance concept in a short case.",
        "Ask who owns the firm, who runs it and whether the owners can observe what the people "
        "running it do.",
        "<p>Match the relationship in the case to the concept that describes it.</p>",
    ),
    q="<p>Shareholders of a firm cannot see how the managers they hired make decisions. They "
      "suspect the managers favour projects that bring them prestige rather than value. Which "
      "concept describes this?</p>",
    alternativer=[
        R("The principal-agent problem"),
        F("Delegated philanthropy", "Delegated philanthropy is stakeholders using the firm for "
                                    "their prosocial values. Prestige-seeking is not that."),
        F("Financial materiality of ESG issues", "Financial materiality is about sustainability "
                                                 "issues affecting the firm."),
        F("Stakeholder management", "Stakeholder management is taking care of stakeholders' "
                                    "interests, not a conflict with owners."),
    ],
    kort="<p><b>The principal-agent problem.</b> Managers (agents) may pursue private benefits "
         "that owners (principals) cannot observe.</p>",
    full="<p>Owners delegate control to managers, whose priorities can differ. Information "
         "asymmetry lets managers make value-decreasing choices for their own benefit, like a "
         "CEO opening an office near his home town. Governance, disclosure and auditing exist to "
         "limit this.</p><p><b>Remember:</b> hidden actions by hired managers point to the "
         "principal-agent problem.</p>",
)

# --- adverse selection and moral hazard ---
janei(
    "sf-vj05", tema="sf",
    q="<p>Is a used-car seller who hides a known defect from buyers an example of adverse "
      "selection?</p>",
    ja=True,
    felle="<p>The seller exploits information the buyer does not have before the deal is made. "
          "That is the textbook case.</p>",
    kort="<p><b>Yes.</b> The seller takes advantage of undisclosed information in the "
         "contract: adverse selection.</p>",
    full="<p>Adverse selection arises before a contract is signed: one side knows something the "
         "other does not and uses it. In the used-car market, buyers cannot verify quality, so "
         "sellers of poor cars gain and the market can fail. Moral hazard, by contrast, is about "
         "taking risks after the deal.</p><p><b>Remember:</b> hidden information before the "
         "deal.</p>",
    hjelp=hjelp3("Topic: the two forms of information asymmetry.",
                 "One form is about hidden information before a contract, the other about "
                 "behaviour after it.",
                 "<p>Ask whether the problem is a hidden fact or a hidden action.</p>"),
)

janei(
    "sf-vj06", tema="sf",
    q="<p>Under moral hazard, does the party that takes on the extra risk also bear most of the "
      "losses?</p>",
    ja=False,
    felle="<p>The risk-taker can act this way exactly because the losses fall on the other "
          "party.</p>",
    kort="<p><b>No.</b> Moral hazard is taking extra risk whose losses fall on the other "
         "party.</p>",
    full="<p>Moral hazard means one party has the opportunity to assume additional risks that "
         "negatively affect the other party. A fund manager on a fixed fee who gambles with "
         "clients' money is the classic case: the upside may help him, the downside hits the "
         "clients. It typically arises after the contract is signed.</p>"
         "<p><b>Remember:</b> moral hazard shifts losses to others.</p>",
    hjelp=hjelp3("Topic: who bears the cost under moral hazard.",
                 "Moral hazard is defined by risk that negatively affects someone other than "
                 "the risk-taker.",
                 "<p>Ask who loses when the extra risk goes wrong.</p>"),
)

statisk(
    "sf-vk06", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the family that adverse selection and moral hazard belong to.",
        "Both arise because one party knows more than the other. Information asymmetry is the "
        "core of a wider problem in corporate finance.",
        "<p>Ask which option is built on information asymmetry.</p>",
    ),
    q="<p>Adverse selection and moral hazard are both forms of:</p>",
    alternativer=[
        R("Principal-agent problems"),
        F("Rationalisation tactics", "Rationalisation tactics redescribe a wrong act, such as "
                                     "denial of injury."),
        F("Moral intensity factors", "Moral intensity has six factors, such as proximity. These "
                                     "two are not among them."),
        F("Negative externalities", "An externality is a cost borne by third parties outside a "
                                    "transaction, not a contract problem."),
    ],
    kort="<p><b>Principal-agent problems.</b> Both come from information asymmetry between the "
         "parties to a contract.</p>",
    full="<p>Information asymmetry is at the core of the principal-agent problem. It takes two "
         "forms: adverse selection, taking advantage of undisclosed information in a contract "
         "and moral hazard, taking extra risks that hurt the other party. Both are later met "
         "with governance tools.</p><p><b>Remember:</b> two forms, one root: information "
         "asymmetry.</p>",
)

statisk(
    "sf-vk07", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: what sets moral hazard apart from adverse selection.",
        "One is about using undisclosed information in a contract; the other is about one party "
        "taking risks that hurt the other.",
        "<p>Ask what the moral hazard party does that the other party pays for.</p>",
    ),
    q="<p>Moral hazard differs from adverse selection in that moral hazard:</p>",
    alternativer=[
        R("Lets one party shift risk onto another"),
        F("Concerns information hidden before the deal", "Hidden information before the deal is "
                                                        "adverse selection."),
        F("Arises in insurance markets alone", "Moral hazard arises in firms too, for example "
                                               "between managers and owners."),
        F("Is a form of moral muteness", "Moral muteness is about avoiding moral language. It is "
                                         "not an agency problem."),
    ],
    kort="<p><b>Lets one party shift risk onto another.</b> Adverse selection is "
         "about undisclosed information instead.</p>",
    full="<p>Both are principal-agent problems rooted in information asymmetry. Adverse "
         "selection is exploiting undisclosed information in a contract, as in the used-car "
         "market. Moral hazard is one party taking additional risks that negatively affect the "
         "other, as with a manager spending on a value-decreasing pet project.</p>"
         "<p><b>Remember:</b> adverse selection hides facts, moral hazard shifts risk.</p>",
)

statisk(
    "sf-vd02", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: classifying an information problem in a short case.",
        "Ask when the problem arises, before or after the contract and whether it is about "
        "hidden facts or about extra risk-taking.",
        "<p>Place the case on that line and pick the matching concept.</p>",
    ),
    q="<p>A firm sells new shares. Its managers know the main product has a serious hidden "
      "defect but do not tell the investors before they buy. This is an example of:</p>",
    alternativer=[
        R("Adverse selection"),
        F("Moral hazard", "Moral hazard is extra risk-taking after the contract. Here the "
                          "problem is hidden facts before the sale."),
        F("Delegated philanthropy", "Delegated philanthropy is stakeholders using the firm for "
                                    "their values."),
        F("Denial of victim", "Denial of victim is a rationalisation tactic: “they deserved "
                              "it”."),
    ],
    kort="<p><b>Adverse selection.</b> The sellers take advantage of undisclosed information "
         "before the contract is signed.</p>",
    full="<p>Adverse selection happens before a deal: one side exploits information the other "
         "lacks. Buyers who cannot verify quality may pay too much and markets can fail, as in "
         "the market for used cars. Moral hazard comes after the deal, when one party takes "
         "risks the other bears.</p><p><b>Remember:</b> hidden facts before signing are "
         "adverse selection.</p>",
)

# --- definitions of sustainable finance ---
janei(
    "sf-vj07", tema="sf",
    q="<p>Does Schoenmaker and Schramade's definition limit sustainable finance to environmental "
      "issues?</p>",
    ja=False,
    felle="<p>The definition is broader: it covers how finance interacts with economic and "
          "social issues as well.</p>",
    kort="<p><b>No.</b> Sustainable finance looks at how finance interacts with economic, "
         "social and environmental issues.</p>",
    full="<p>Schoenmaker and Schramade (2019) define sustainable finance broadly: how finance "
         "(investing and lending) interacts with economic, social and environmental issues. "
         "Climate is a large part of it, but labour conditions, human rights and the wider "
         "economy count too. The European Commission speaks of ESG considerations.</p>"
         "<p><b>Remember:</b> sustainable finance is more than green finance.</p>",
    hjelp=hjelp3("Topic: the scope of the textbook definition.",
                 "The definition lists the kinds of issues finance interacts with.",
                 "<p>Recall how many kinds it lists.</p>"),
)

statisk(
    "sf-vk08", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: comparing the two definitions of sustainable finance.",
        "The Commission's definition speaks of ESG considerations in investment decisions. The "
        "textbook definition describes finance in brackets with two activities.",
        "<p>Ask which item only the textbook definition names.</p>",
    ),
    q="<p>Schoenmaker and Schramade's definition of sustainable finance differs from the "
      "European Commission's in that it explicitly names:</p>",
    alternativer=[
        R("Lending as well as investing"),
        F("Governance considerations", "Governance is named by the Commission, in ESG."),
        F("Long-term investment as the result", "The intended long-term result is in the "
                                                "Commission's definition."),
        F("Investment decisions in the financial sector", "That phrase is the Commission's."),
    ],
    kort="<p><b>Lending as well as investing.</b> The textbook defines finance as “investing and "
         "lending”; the Commission speaks of investment decisions.</p>",
    full="<p>Schoenmaker and Schramade: sustainable finance looks at how finance (investing and "
         "lending) interacts with economic, social and environmental issues. European "
         "Commission: taking ESG considerations into account when making investment decisions "
         "in the financial sector, leading to more long-term investment in sustainable "
         "activities. So banks' lending decisions are named explicitly only in the first.</p>"
         "<p><b>Remember:</b> the textbook names lending.</p>",
)

janei(
    "sf-vj25", tema="sf",
    q="<p>Does the European Commission's definition of sustainable finance include governance "
      "considerations as well as environmental and social ones?</p>",
    ja=True,
    felle="<p>The definition names all three: environmental, social and governance "
          "considerations.</p>",
    kort="<p><b>Yes.</b> It speaks of environmental, social and governance (ESG) "
         "considerations in investment decisions.</p>",
    full="<p>The European Commission: sustainable finance refers to the process of taking "
         "environmental, social and governance (ESG) considerations into account when making "
         "investment decisions in the financial sector, leading to more long-term investments "
         "in sustainable economic activities and projects. Governance is not left out.</p>"
         "<p><b>Remember:</b> the Commission's definition covers E, S and G.</p>",
    hjelp=hjelp3("Topic: the content of the European Commission's definition.",
                 "The definition names the considerations to take into account with a "
                 "three-letter acronym.",
                 "<p>Spell out the acronym.</p>"),
)

# --- integrating ESG into finance ---
janei(
    "sf-vj08", tema="sf",
    q="<p>Would a new carbon tax on a firm's emissions tend to raise the firm's valuation?</p>",
    ja=False,
    felle="<p>A tax on emissions is a cost to the firm, so it lowers expected cash flows and "
          "value.</p>",
    kort="<p><b>No.</b> ESG issues reach value through revenues, costs, depreciation and "
         "taxation. A carbon tax raises taxation and cuts value.</p>",
    full="<p>Sustainable finance asks how ESG issues affect revenues, costs, depreciation and "
         "taxation. A carbon tax or a cap-and-trade scheme makes the firm pay for its "
         "emissions, so its future cash flows fall and so does its value. That is one reason "
         "regulation drives sustainable finance.</p>"
         "<p><b>Remember:</b> taxing emissions lowers the polluter's value.</p>",
    hjelp=hjelp3("Topic: how an ESG issue reaches a firm's value.",
                 "ESG issues change the inputs of valuation: revenues, costs, depreciation and "
                 "taxation.",
                 "<p>Ask what the tax does to the firm's cash flows.</p>"),
)

janei(
    "sf-vj09", tema="sf",
    q="<p>Is scenario analysis one of the tools for bringing ESG issues into financial "
      "analysis?</p>",
    ja=True,
    felle="<p>Scenario analysis is on the list, next to sensitivity analysis and real "
          "options.</p>",
    kort="<p><b>Yes.</b> Scenario analysis asks how a firm would fare under different futures, "
         "for example 1.5 or 2 degrees of warming.</p>",
    full="<p>The tools for integrating ESG issues are externalities, intangibles, business "
         "models, stakeholder analysis, materiality, scenario analysis, sensitivity analysis and "
         "real options. Scenario analysis tests strategy against alternative futures, such as "
         "different warming paths or new climate policy.</p>"
         "<p><b>Remember:</b> scenario analysis is an ESG integration tool.</p>",
    hjelp=hjelp3("Topic: tools for ESG integration.",
                 "The list mixes economic concepts and analytical techniques.",
                 "<p>Ask whether testing a firm under alternative futures helps value ESG "
                 "risk.</p>"),
)

statisk(
    "sf-vk09", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: what externalities, materiality and real options have in common.",
        "Sustainable finance lists a set of concepts and techniques for getting ESG issues into "
        "the numbers.",
        "<p>Ask which group all three belong to.</p>",
    ),
    q="<p>Stakeholder analysis, materiality and real options are all:</p>",
    alternativer=[
        R("Tools for ESG integration"),
        F("Types of ESG rating", "ESG ratings are scores from rating agencies. These are "
                                 "analytical tools."),
        F("Remedies for the principal-agent problem", "The remedies are governance, disclosure, "
                                                     "regulation, auditing and ratings."),
        F("Drivers of sustainable finance", "Drivers are forces such as regulation and client "
                                            "demand, not analytical tools."),
    ],
    kort="<p><b>Tools for ESG integration.</b> They help bring ESG issues into "
         "valuation and decisions.</p>",
    full="<p>The concepts, tools and frameworks for integrating ESG issues in finance are "
         "externalities, intangibles, business models, stakeholder analysis, materiality, "
         "scenario analysis, sensitivity analysis and real options. Each returns in a later "
         "topic, for example materiality with business models.</p>"
         "<p><b>Remember:</b> eight tools for getting ESG into the numbers.</p>",
)

# --- traditional vs sustainable finance ---
janei(
    "sf-vj10", tema="sf",
    q="<p>Can excluding sin stocks leave a portfolio with more firm-specific risk than a fully "
      "diversified one?</p>",
    ja=True,
    felle="<p>Fewer holdings means less diversification and diversification is what removes "
          "firm-specific risk.</p>",
    kort="<p><b>Yes.</b> Avoiding sin stocks narrows the portfolio, so less idiosyncratic risk "
         "is diversified away.</p>",
    full="<p>Traditional finance stresses diversification and risk sharing: holding many assets "
         "drives firm-specific risk towards zero. Sustainable finance sometimes accepts less "
         "diversification for good reasons, such as avoiding sin stocks. The price can be more "
         "idiosyncratic risk for the same expected return.</p>"
         "<p><b>Remember:</b> exclusion can cost diversification.</p>",
    hjelp=hjelp3("Topic: diversification in traditional and sustainable finance.",
                 "Diversification removes risk that is specific to single firms.",
                 "<p>Ask what dropping a group of stocks does to diversification.</p>"),
)

janei(
    "sf-vj11", tema="sf",
    q="<p>Is stakeholder welfare maximisation a goal of traditional finance?</p>",
    ja=False,
    felle="<p>Traditional finance maximises shareholder value. Stakeholder welfare is what "
          "sustainable finance adds.</p>",
    kort="<p><b>No.</b> Traditional finance aims at shareholder value maximisation.</p>",
    full="<p>Traditional finance deals with efficient resource and capital allocation, "
         "diversification and risk sharing and shareholder value maximisation. Sustainable "
         "finance deals with the same questions but also different things: allocation for "
         "long-term sustainability, sometimes less diversification for good reasons and "
         "stakeholder welfare maximisation.</p>"
         "<p><b>Remember:</b> shareholders in traditional, stakeholders in sustainable "
         "finance.</p>",
    hjelp=hjelp3("Topic: the objective in traditional finance.",
                 "Traditional finance has one value objective, tied to the firm's owners.",
                 "<p>Ask whose value traditional finance maximises.</p>"),
)

statisk(
    "sf-vk10", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the role of diversification in traditional finance.",
        "Traditional finance pairs diversification with one other idea about how investors "
        "deal with uncertainty.",
        "<p>Ask what spreading money over many assets does.</p>",
    ),
    q="<p>In traditional finance, diversification mainly serves to:</p>",
    alternativer=[
        R("Reduce firm-specific risk"),
        F("Raise expected returns", "Diversification removes risk that earns no premium. It does "
                                    "not raise expected return."),
        F("Avoid sin stocks", "Avoiding sin stocks is a sustainable finance choice that reduces "
                              "diversification."),
        F("Maximise stakeholder welfare", "Stakeholder welfare is a sustainable finance "
                                          "objective."),
    ],
    kort="<p><b>Reduce firm-specific risk.</b> Traditional finance pairs diversification with risk "
         "sharing.</p>",
    full="<p>Traditional finance deals with efficient capital allocation, diversification and "
         "risk sharing and shareholder value maximisation. Holding many assets drives "
         "firm-specific risk towards zero. Sustainable finance sometimes gives up some "
         "diversification for good reasons, such as avoiding sin stocks.</p>"
         "<p><b>Remember:</b> diversification is about risk, not extra return.</p>",
)

# --- CSR and SRI ---
janei(
    "sf-vj12", tema="sf",
    q="<p>Is a firm donating to a local charity an example of CSR?</p>",
    ja=True,
    felle="<p>A firm acting on its own to take care of stakeholders is the corporate side of "
          "stakeholder management.</p>",
    kort="<p><b>Yes.</b> CSR is how a firm itself puts stakeholder management into "
         "practice.</p>",
    full="<p>Sustainability requires that the interests of the firm's stakeholders are taken "
         "care of. Stakeholder management is put into practice through CSR, the corporate side "
         "and SRI, the investor side. A firm donating to charity or cutting its own emissions is "
         "doing CSR; a fund choosing which firms to hold is doing SRI.</p>"
         "<p><b>Remember:</b> firms do CSR, investors do SRI.</p>",
    hjelp=hjelp3("Topic: the concept chain from sustainability to ESG.",
                 "Stakeholder management has a corporate side and an investor side.",
                 "<p>Ask who acts in the example: a firm or an investor.</p>"),
)

statisk(
    "sf-vk11", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: telling the corporate side from the investor side.",
        "In the concept chain, stakeholder management is done by firms through one acronym and "
        "by investors through another. Measurement is a third step.",
        "<p>Ask who acts in each option and what they do.</p>",
    ),
    q="<p>Which of these is an example of CSR?</p>",
    alternativer=[
        R("A brewer paying a living wage"),
        F("A fund dropping tobacco makers", "A fund choosing what to hold is the investor side: "
                                            "SRI."),
        F("An investor buying green bonds", "An investor choosing what to hold is the investor "
                                             "side: SRI."),
        F("A pension fund voting on climate", "Shareholder voting is something investors do: "
                                              "SRI."),
    ],
    kort="<p><b>A brewer paying a living wage.</b> A firm taking care of its "
         "stakeholders is CSR, the corporate side.</p>",
    full="<p>The concept chain: sustainability requires taking care of stakeholders, which is "
         "stakeholder management. Firms put it into practice through CSR, investors through "
         "SRI. ESG metrics then try to measure the outcomes. CSR and SRI are actions; ESG is "
         "measurement.</p><p><b>Remember:</b> the firm acts on itself: CSR.</p>",
)

statisk(
    "sf-vd03", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing an action in the concept chain.",
        "The chain has stakeholder management, put into practice on the corporate side and the "
        "investor side and a measurement step at the end.",
        "<p>Ask whether the insurer acts as a firm or as an investor here.</p>",
    ),
    q="<p>An insurer's board decides to cut the energy use of its own offices and to pay its "
      "cleaners a living wage. Its investment portfolio is unchanged. In the concept chain, "
      "this is:</p>",
    alternativer=[
        R("CSR"),
        F("SRI", "SRI is the investor side. The insurer's portfolio is unchanged."),
        F("ESG", "ESG is the measurement of outcomes, not an action."),
        F("Impact investing", "Impact investing is an investment approach. No investment is "
                              "made here."),
    ],
    kort="<p><b>CSR.</b> The insurer acts as a firm towards its own stakeholders: the corporate "
         "side of stakeholder management.</p>",
    full="<p>A financial firm can do both. When it changes its own operations, such as energy "
         "use or wages, it does CSR. When it changes what it invests in, it does SRI. A rating "
         "agency scoring either is ESG. Ask who acts and on what.</p>"
         "<p><b>Remember:</b> own operations: CSR; own portfolio: SRI.</p>",
)

# --- ESG as measurement ---
janei(
    "sf-vj13", tema="sf",
    q="<p>In the concept chain, does ESG come after CSR and SRI?</p>",
    ja=True,
    felle="<p>CSR and SRI produce outcomes. The chain ends with the step that tries to capture "
          "those outcomes.</p>",
    kort="<p><b>Yes.</b> ESG metrics try to measure the outcomes of CSR and SRI, so ESG comes "
         "last.</p>",
    full="<p>The chain runs: sustainability requires taking care of stakeholders, which is "
         "stakeholder management; it is put into practice through CSR (firms) and SRI "
         "(investors); the outcomes, stakeholder welfare, are what ESG metrics attempt to "
         "measure. ESG is not something you do.</p>"
         "<p><b>Remember:</b> actions first, measurement last.</p>",
    hjelp=hjelp3("Topic: the order of the concept chain.",
                 "The chain moves from a goal, to actions, to the measurement of results.",
                 "<p>Ask where the measurement step sits.</p>"),
)

statisk(
    "sf-vk12", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: what counts as ESG in the concept chain.",
        "In the chain, two acronyms are actions by firms and investors. A third is the "
        "measurement of the outcomes.",
        "<p>Ask which option measures rather than acts.</p>",
    ),
    q="<p>In the concept chain, which of these is an example of ESG?</p>",
    alternativer=[
        R("A rater's score of emissions cuts"),
        F("A firm cutting its own emissions", "A firm acting on its own operations is CSR."),
        F("A fund excluding coal producers", "An investor choosing what to hold is SRI."),
        F("A charity's call for greener banks", "A campaign is pressure from the public, a "
                                                "driver, not measurement."),
    ],
    kort="<p><b>A rater's score of emissions cuts.</b> ESG is the measurement of "
         "outcomes, not the action itself.</p>",
    full="<p>CSR and SRI are actions; ESG is measurement. A firm cutting emissions does CSR, a "
         "fund excluding coal does SRI and a rating agency's score of either is ESG. Most "
         "empirical difficulties arise at this measurement step: different raters can score "
         "the same firm very differently.</p>"
         "<p><b>Remember:</b> a score is ESG; the act behind it is CSR or SRI.</p>",
)

# --- drivers of sustainable finance ---
janei(
    "sf-vj14", tema="sf",
    q="<p>Were the Sustainable Development Goals and the Paris Climate Agreement both adopted "
      "in 2022?</p>",
    ja=False,
    felle="<p>Both date from 2015. The agreement from 2022 is about biodiversity.</p>",
    kort="<p><b>No.</b> The SDGs and the Paris Agreement are from 2015.</p>",
    full="<p>Global agreements are one driver of sustainable finance: the Sustainable "
         "Development Goals (17 goals) and the Paris Climate Agreement, both from 2015 and the "
         "Kunming-Montreal Global Biodiversity Framework from 2022, which moves the focus from "
         "carbon to other species and ecosystems.</p>"
         "<p><b>Remember:</b> SDGs and Paris 2015, Kunming-Montreal 2022.</p>",
    hjelp=hjelp3("Topic: global agreements as drivers of sustainable finance.",
                 "Two agreements came in the same year; a biodiversity framework came later.",
                 "<p>Recall when the SDGs and Paris were adopted.</p>"),
)

statisk(
    "sf-vk13", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the three groups of drivers.",
        "The drivers can be grouped as materiality (ESG issues hit the firm), client demand "
        "(customers react) and regulation (rules bind).",
        "<p>Ask which option comes from customers.</p>",
    ),
    q="<p>Which of these drives sustainable finance through client demand?</p>",
    alternativer=[
        R("Consumers boycotting a firm's products"),
        F("New EU disclosure rules", "Rules imposed by government are regulation."),
        F("Floods damaging a firm's plants", "Physical damage to the firm is materiality."),
        F("Stricter emission limits", "Emission limits are regulation."),
    ],
    kort="<p><b>Consumers boycotting a firm's products.</b> Customers who refuse to buy hurt "
         "profits: client demand.</p>",
    full="<p>Three perspectives on the drivers: materiality (climate change and pollution hurt "
         "firms), client demand (consumers boycott, employees protest) and regulation (rules "
         "bind even a firm that cares about neither). The EU has led on regulation.</p>"
         "<p><b>Remember:</b> materiality, client demand, regulation.</p>",
)

statisk(
    "sf-vk14", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: evidence for one driver of sustainable finance.",
        "The UN-backed Principles for Responsible Investment are signed by asset owners and "
        "managers who commit to invest responsibly.",
        "<p>Ask whose behaviour a growing list of signatories reflects.</p>",
    ),
    q="<p>The rising number of PRI signatories is evidence of which driver of sustainable "
      "finance?</p>",
    alternativer=[
        R("Investor demand"),
        F("Regulatory pressure", "Signing the PRI is voluntary. It is not a rule imposed by "
                                 "government."),
        F("Planetary boundaries", "Planetary boundaries are the scientific background, not "
                                  "investor behaviour."),
        F("Employee activism", "Employees pressure their own firms. PRI signatories are "
                               "investors."),
    ],
    kort="<p><b>Investor demand.</b> More and more investors commit to the Principles for "
         "Responsible Investment.</p>",
    full="<p>Investor demand for ESG products shows in the growth of PRI signatories, in most "
         "investment companies claiming to integrate ESG and in over USD 37.5 trillion of SRI "
         "assets globally by 2021. Science, global agreements, regulation and public pressure "
         "are the other drivers.</p>"
         "<p><b>Remember:</b> PRI signatories show investor demand.</p>",
)

# --- double materiality ---
janei(
    "sf-vj15", tema="sf",
    q="<p>Can a firm's impact on the environment later become financially material to the "
      "firm?</p>",
    ja=True,
    felle="<p>The two directions are linked: regulation or customers can make the firm pay for "
          "the harm it causes.</p>",
    kort="<p><b>Yes.</b> Impact can turn into a financial effect, for example once regulation "
         "or customers make the firm pay.</p>",
    full="<p>Double materiality has two directions. Financial materiality is outside-in: how "
         "sustainability issues affect the firm. Impact materiality is inside-out: how the firm "
         "affects people and planet. They are linked: pollution may later bring fines, "
         "boycotts or carbon costs and then the impact backfires on financial "
         "performance.</p><p><b>Remember:</b> impact today can be financial tomorrow.</p>",
    hjelp=hjelp3("Topic: the link between the two directions of materiality.",
                 "One direction runs from the firm to the world, the other from the world to "
                 "the firm.",
                 "<p>Ask whether harm the firm causes can come back to it.</p>"),
)

janei(
    "sf-vj16", tema="sf",
    q="<p>A firm reports how a future carbon tax could cut its profits. Is this impact "
      "materiality?</p>",
    ja=False,
    felle="<p>The effect runs from a sustainability issue to the firm's profits. That is the "
          "outside-in direction.</p>",
    kort="<p><b>No.</b> How sustainability issues affect the firm is financial "
         "materiality.</p>",
    full="<p>Financial materiality (outside-in) asks how sustainability issues, such as climate "
         "policy, affect the firm; its primary audience is investors. Impact materiality "
         "(inside-out) asks how the firm affects people and planet; its audience also includes "
         "consumers, civil society and employees. A carbon tax hitting profits is the first "
         "kind.</p><p><b>Remember:</b> effect on the firm is financial materiality.</p>",
    hjelp=hjelp3("Topic: the two directions of double materiality.",
                 "Ask which way the effect runs: from the world to the firm or from the firm to "
                 "the world.",
                 "<p>Trace the effect in the example.</p>"),
)

statisk(
    "sf-vk15", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: classifying a disclosure under double materiality.",
        "Ask whether the disclosure shows how the world affects the firm or how the firm "
        "affects the world.",
        "<p>Trace the direction of the effect in the disclosure.</p>",
    ),
    q="<p>A mining firm discloses how its waste dams pollute nearby rivers and villages. This "
      "disclosure covers:</p>",
    alternativer=[
        R("Impact materiality"),
        F("Financial materiality", "Financial materiality is how sustainability issues affect "
                                   "the firm. Here the firm affects others."),
        F("Transition risk", "Transition risk is the risk to a firm from policy or technology "
                             "change."),
        F("Physical risk", "Physical risk is damage to the firm from climate events."),
    ],
    kort="<p><b>Impact materiality.</b> The firm's effect on people and planet is the "
         "inside-out direction.</p>",
    full="<p>Under double materiality, impact materiality (inside-out) covers how the company's "
         "activities affect people and the environment. Its audience includes consumers, civil "
         "society and employees. If the pollution later brings fines or lawsuits, it also "
         "becomes financially material.</p>"
         "<p><b>Remember:</b> harm the firm causes is impact materiality.</p>",
)

statisk(
    "sf-vk16", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the feature that separates the two materialities.",
        "Both cover the same sustainability topics, such as climate. They differ in which way "
        "the effect runs.",
        "<p>Ask what changes when you switch from one to the other.</p>",
    ),
    q="<p>Financial materiality differs from impact materiality mainly in:</p>",
    alternativer=[
        R("The direction of the effect"),
        F("Whether climate is covered", "Climate appears in both: climate hits the firm and the "
                                        "firm affects the climate."),
        F("Whether the issue is legal", "Legality is not what separates them."),
        F("The size of the firm", "Both apply to firms of any size."),
    ],
    kort="<p><b>The direction of the effect.</b> Financial is outside-in; impact is "
         "inside-out.</p>",
    full="<p>Financial materiality asks how sustainability issues affect the firm "
         "(outside-in); impact materiality asks how the firm affects people and planet "
         "(inside-out). The climate example: climate change hits the company, or the company's "
         "activities affect the climate. Considering both is double materiality.</p>"
         "<p><b>Remember:</b> same topics, opposite directions.</p>",
)

statisk(
    "sf-vd04", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: a firm reporting effects in two directions.",
        "One materiality concept covers how issues affect the firm, another how the firm "
        "affects the world. A third concept combines the two.",
        "<p>Ask which concept requires both parts of the report.</p>",
    ),
    q="<p>A firm reports how heat waves could raise its cooling costs. It also reports how its "
      "own emissions add to global warming. Which concept asks a firm to report like this?</p>",
    alternativer=[
        R("Double materiality"),
        F("Financial materiality", "Financial materiality covers the cooling costs, not the "
                                   "firm's own emissions."),
        F("Impact materiality", "Impact materiality covers the emissions, not the cooling "
                                "costs."),
        F("The triple bottom line", "The triple bottom line adds up financial, social and "
                                    "environmental value. It is not a reporting principle."),
    ],
    kort="<p><b>Double materiality.</b> The cooling costs are financial materiality, the "
         "emissions impact materiality.</p>",
    full="<p>Double materiality means an issue can matter in two directions: outside-in "
         "(financial materiality, how climate hits the firm) and inside-out (impact "
         "materiality, how the firm affects the climate). A report that covers only one "
         "direction is single materiality. The idea returns with reporting standards.</p>"
         "<p><b>Remember:</b> both directions together is double materiality.</p>",
)

# --- Giglio et al. (2025) ---
janei(
    "sf-vj17", tema="sf",
    q="<p>In Giglio et al. (2025), did about a quarter of investors name ethical considerations "
      "as their main ESG motive?</p>",
    ja=True,
    felle="<p>Ethical considerations were the main motive for 24% of respondents.</p>",
    kort="<p><b>Yes.</b> 24% were motivated primarily by ethical considerations.</p>",
    full="<p>Giglio et al. (2025) surveyed roughly 30,000 Vanguard clients. 48% saw no reason "
         "at all to invest in ESG, 24% were motivated mainly by ethics, 22% by climate hedging "
         "and 6% by return expectations. On average they expected ESG to underperform by about "
         "2% a year.</p><p><b>Remember:</b> about one in four invest in ESG for ethical "
         "reasons.</p>",
    hjelp=hjelp3("Topic: the motives in the Vanguard survey.",
                 "The survey split investors into four groups by main motive.",
                 "<p>Recall the size of the ethics group.</p>"),
)

statisk(
    "sf-vk17", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the climate hedging motive in the Vanguard survey.",
        "One group in Giglio et al. holds ESG assets as protection against a particular risk, "
        "rather than for ethics or returns.",
        "<p>Ask what a hedge does for an investor.</p>",
    ),
    q="<p>In Giglio et al. (2025), investors in the climate hedging group see ESG investments "
      "as:</p>",
    alternativer=[
        R("Insurance against climate risk"),
        F("A bet on climate winners", "Betting on higher returns is the small return "
                                      "expectations group."),
        F("A moral duty to protect the climate", "A moral motive is the ethical considerations "
                                                 "group."),
        F("A route to climate tax relief", "No group in the survey invests in ESG for tax "
                                           "reasons."),
    ],
    kort="<p><b>Insurance against climate risk.</b> 22% held ESG to hedge climate risk.</p>",
    full="<p>The four groups: 48% see no reason to invest in ESG, 24% are motivated by ethics, "
         "22% by climate hedging and 6% by expected returns. The hedgers pay for protection "
         "against climate shocks. Starks would place them on either side of value versus "
         "values.</p><p><b>Remember:</b> climate hedging means ESG as insurance.</p>",
)

# --- value versus values ---
janei(
    "sf-vj18", tema="sf",
    q="<p>Can the same investor hold both value and values motives for ESG investing?</p>",
    ja=True,
    felle="<p>The two motives are not exclusive. Many investors hold both.</p>",
    kort="<p><b>Yes.</b> Starks notes that many investors are driven by both.</p>",
    full="<p>Starks (2023): value means ESG matters because it is financially material; values "
         "means nonpecuniary preferences, such as not wanting to profit from objectionable "
         "products. The two can coexist in one investor. Confusion about ESG comes from mixing "
         "them up, not from people holding both.</p>"
         "<p><b>Remember:</b> value and values can coexist.</p>",
    hjelp=hjelp3("Topic: the two ESG motives in Starks (2023).",
                 "One motive is about financial risk and return, the other about nonpecuniary "
                 "preferences.",
                 "<p>Ask whether one investor can care about both.</p>"),
)

statisk(
    "sf-vk18", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: classifying an investor's motive.",
        "One motive treats ESG as financially material; the other is a nonpecuniary preference "
        "about what one's money supports.",
        "<p>Ask whether the investor expects a financial gain from the choice.</p>",
    ),
    q="<p>An investor avoids alcohol producers because of her religion, even if it costs some "
      "return. In Starks (2023), her motive is:</p>",
    alternativer=[
        R("Values"),
        F("Value", "Value means ESG matters because it is financially material. She accepts a "
                   "cost instead."),
        F("Climate hedging", "Climate hedging is protection against climate risk."),
        F("Return expectations", "She expects to give up return, not gain it."),
    ],
    kort="<p><b>Values.</b> A nonpecuniary preference not to profit from objectionable products "
         "is a values motive.</p>",
    full="<p>Values investors do not want to supply capital to, or profit from, firms tied to "
         "objectionable products or conduct, or want to back firms that reflect their own, for "
         "example religious, values. Value investors use ESG because it sheds light on risk and "
         "return.</p><p><b>Remember:</b> willing to pay for principles: values.</p>",
)

statisk(
    "sf-vk19", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: what belongs to the value motive.",
        "The value motive uses ESG information to judge risks and return opportunities, such as "
        "environmental, reputation, human capital and regulatory risk.",
        "<p>Ask which option is about the firm's financial risk.</p>",
    ),
    q="<p>Which of these fits the value motive for ESG rather than the values motive?</p>",
    alternativer=[
        R("Managing human capital risk"),
        F("Avoiding objectionable products", "Not wanting to profit from objectionable products "
                                             "is a nonpecuniary preference."),
        F("Following religious beliefs", "Investing by one's religious beliefs is a values "
                                         "motive."),
        F("Refusing to fund weapons", "Refusing on moral grounds is a values motive."),
    ],
    kort="<p><b>Managing human capital risk.</b> Value investors use ESG because it reveals "
         "financially material risks.</p>",
    full="<p>Starks lists the risks ESG can shed light on: environmental, reputation, human "
         "capital, litigation, regulatory, corruption and climate. Value investors use that "
         "information in stock selection and engage management to lower risk. Values investors "
         "care about what their capital supports.</p>"
         "<p><b>Remember:</b> risk management is value.</p>",
)

statisk(
    "sf-vd05", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: why average ESG fund performance is hard to read.",
        "Starks separates funds that may knowingly give up return from funds that aim to earn "
        "more by using ESG information.",
        "<p>Ask what happens when both kinds are put in one average.</p>",
    ),
    q="<p>A study finds that ESG funds on average earn about the market return. Why does Starks "
      "argue such an average says little about whether ESG pays?</p>",
    alternativer=[
        R("It lumps together funds with value and values aims"),
        F("ESG ratings never measure anything useful", "Starks criticises how ratings fit "
                                                       "different investors, not that they are "
                                                       "useless."),
        F("Fund returns cannot be observed", "Fund returns are observable. The problem is "
                                             "comparing unlike funds."),
        F("Values funds are too few to matter", "Many funds screen on values, so they are not "
                                                "negligible."),
    ],
    kort="<p><b>It lumps together funds with value and values aims.</b> A values fund may "
         "accept lower returns while a value fund aims for more.</p>",
    full="<p>Studies of ESG funds mix funds that screen on religious values with funds that "
         "integrate ESG to manage risk. The first may knowingly give up return; the second aims "
         "to earn more. The average describes neither, so Starks argues performance cannot be "
         "judged until motives are separated.</p>"
         "<p><b>Remember:</b> separate the motives before judging returns.</p>",
)

# --- Starks' spectrum ---
statisk(
    "sf-vk20", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the order of approaches in Starks' spectrum.",
        "The spectrum runs from impact investing at one end to traditional investing at the "
        "other, with two approaches in between.",
        "<p>Ask which approach is next to traditional investing.</p>",
    ),
    q="<p>In Starks' spectrum, which approach lies between socially responsible investing and "
      "traditional investing?</p>",
    alternativer=[
        R("Classic ESG investing"),
        F("Impact investing", "Impact investing is at the far end, beyond socially responsible "
                              "investing."),
        F("Negative screening of sin stocks", "Negative screening is a method used in socially "
                                              "responsible investing, not a separate approach."),
        F("Delegated philanthropy", "Delegated philanthropy is a view of CSR, not an investment "
                                    "approach."),
    ],
    kort="<p><b>Classic ESG investing.</b> The order is impact, socially responsible, classic "
         "ESG, traditional.</p>",
    full="<p>Starks' spectrum: impact investing (intentional focus on E or S outcomes), socially "
         "responsible investing (usually nonpecuniary, negative screening), classic ESG "
         "investing (some nonpecuniary preferences, some value motivations) and traditional "
         "investing (risk and return alone). Moving towards traditional, value motives "
         "dominate.</p><p><b>Remember:</b> impact, SRI, classic ESG, traditional.</p>",
)

statisk(
    "sf-vk21", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the typical method of socially responsible investing.",
        "In Starks' spectrum, socially responsible investing is usually driven by nonpecuniary "
        "preferences: avoiding firms that conflict with one's values.",
        "<p>Ask which method keeps such firms out of a portfolio.</p>",
    ),
    q="<p>In Starks' spectrum, socially responsible investing typically relies on:</p>",
    alternativer=[
        R("Negative screening"),
        F("Measuring social outcomes", "An intentional focus on E or S outcomes is impact "
                                       "investing."),
        F("Risk and return alone", "Risk and return alone is traditional investing."),
        F("Climate hedging", "Climate hedging is a motive in the Vanguard survey, not the SRI "
                             "method."),
    ],
    kort="<p><b>Negative screening.</b> SRI usually avoids firms that conflict with the "
         "investor's values.</p>",
    full="<p>Socially responsible investing is usually nonpecuniary: investors avoid firms that "
         "conflict with their values. Expected returns are closer to risk-adjusted market "
         "returns, though some will accept lower. The trap: negative screening is the main tool "
         "of values investors, but value investors can use it too.</p>"
         "<p><b>Remember:</b> SRI screens out.</p>",
)

statisk(
    "sf-vd06", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing an investor in Starks' spectrum.",
        "The approaches differ in motive and in expected return. One end has an intentional "
        "focus on environmental or social outcomes.",
        "<p>Ask what the foundation targets first and what return it accepts.</p>",
    ),
    q="<p>A foundation backs a fund that builds affordable housing. It sets measurable social "
      "targets and accepts a return slightly below market. Where does this sit in Starks' "
      "spectrum?</p>",
    alternativer=[
        R("Impact investing"),
        F("Socially responsible investing", "SRI is mainly about avoiding firms that conflict "
                                            "with one's values. This fund creates outcomes."),
        F("Classic ESG investing", "Classic ESG investing mixes some preferences with value "
                                   "motives. It does not target outcomes."),
        F("Traditional investing", "Traditional investing looks at risk and return alone."),
    ],
    kort="<p><b>Impact investing.</b> An intentional focus on social outcomes, with some "
         "investors accepting lower returns.</p>",
    full="<p>Impact investing is the far end of Starks' spectrum: an intentional focus on "
         "environmental or social outcomes. Some impact investors accept lower returns for "
         "impact; others expect risk-adjusted market returns. It is not charity: returns still "
         "matter.</p><p><b>Remember:</b> targeted outcomes mean impact investing.</p>",
)

# --- finance as usual ---
janei(
    "sf-vj19", tema="sf",
    q="<p>In Schoenmaker and Schramade's framework, does finance as usual maximise financial "
      "value without any social or environmental constraint?</p>",
    ja=True,
    felle="<p>Finance as usual ranks F alone. Constraints on S and E arrive with the next "
          "typology.</p>",
    kort="<p><b>Yes.</b> Finance as usual maximises F, shareholder value, with no S or E "
         "constraint.</p>",
    full="<p>The framework's first row is finance as usual: shareholder value, ranking F, "
         "optimisation max F, short term. SF 1.0 keeps maximising F but adds S and E as "
         "constraints; SF 2.0 optimises F + S + E; SF 3.0 optimises S and E subject to F.</p>"
         "<p><b>Remember:</b> finance as usual is max F, nothing else.</p>",
    hjelp=hjelp3("Topic: the baseline in Schoenmaker and Schramade's framework.",
                 "Each typology is defined by its objective and its constraints.",
                 "<p>Ask what the baseline maximises and what it is subject to.</p>"),
)

janei(
    "sf-vj20", tema="sf",
    q="<p>Does finance as usual have a medium-term horizon in Schoenmaker and Schramade's "
      "framework?</p>",
    ja=False,
    felle="<p>The medium term belongs to a later typology. Finance as usual is short term.</p>",
    kort="<p><b>No.</b> Finance as usual has a short-term horizon.</p>",
    full="<p>The horizon lengthens down the table: finance as usual and SF 1.0 are short term, "
         "SF 2.0 medium term and SF 3.0 long term. The lengthening horizon follows the shift "
         "in what counts as value, from shareholder value to common good value.</p>"
         "<p><b>Remember:</b> short, short, medium, long.</p>",
    hjelp=hjelp3("Topic: horizons in Schoenmaker and Schramade's framework.",
                 "The horizon lengthens as the typology moves away from pure financial value.",
                 "<p>Place finance as usual at the start of that path.</p>"),
)

statisk(
    "sf-vk22", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the first two rows of Schoenmaker and Schramade's framework.",
        "Both rows maximise financial value and share a horizon. One of them adds something to "
        "the optimisation.",
        "<p>Ask what is missing from finance as usual.</p>",
    ),
    q="<p>Finance as usual differs from SF 1.0 in that finance as usual:</p>",
    alternativer=[
        R("Puts no S or E constraint on F"),
        F("Has a longer horizon", "Both are short term."),
        F("Optimises integrated value", "Optimising I = F + S + E is SF 2.0."),
        F("Ranks S and E above F", "Ranking S and E above F is SF 3.0."),
    ],
    kort="<p><b>Puts no S or E constraint on F.</b> SF 1.0 maximises F subject to S and E; "
         "finance as usual just maximises F.</p>",
    full="<p>Finance as usual creates shareholder value by maximising F. SF 1.0 creates refined "
         "shareholder value: still maximising F, but with S and E as constraints, such as "
         "excluding the worst offenders. Both are short term. The real shift in the objective "
         "comes with SF 2.0.</p>"
         "<p><b>Remember:</b> SF 1.0 is finance as usual plus constraints.</p>",
)

statisk(
    "sf-vk23", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the value created by the baseline typology.",
        "Each row of Schoenmaker and Schramade's table names the value it creates. The baseline "
        "serves the firm's owners alone.",
        "<p>Ask whose value the baseline maximises.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's framework, finance as usual creates:</p>",
    alternativer=[
        R("Shareholder value"),
        F("Refined shareholder value", "This value comes with S and E constraints: SF 1.0."),
        F("Stakeholder value", "Stakeholder value is SF 2.0."),
        F("Common good value", "Common good value is SF 3.0."),
    ],
    kort="<p><b>Shareholder value.</b> Finance as usual maximises F for the owners.</p>",
    full="<p>The value created by row: finance as usual, shareholder value; SF 1.0, refined "
         "shareholder value; SF 2.0, stakeholder value (the triple bottom line); SF 3.0, common "
         "good value. The ranking of factors moves from F alone to S and E above F.</p>"
         "<p><b>Remember:</b> finance as usual serves shareholders.</p>",
)

statisk(
    "sf-vd07", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing an investor in Schoenmaker and Schramade's framework.",
        "The typologies differ in whether social and environmental value enter at all and "
        "whether as constraints, as part of the objective or as the main goal.",
        "<p>Ask whether S and E play any role for this fund.</p>",
    ),
    q="<p>A hedge fund picks stocks purely on expected risk and return. It applies no "
      "exclusions and gives no weight to social or environmental effects. In Schoenmaker and "
      "Schramade's framework, this is:</p>",
    alternativer=[
        R("Finance as usual"),
        F("SF 1.0", "SF 1.0 adds S and E constraints, such as exclusions. This fund has none."),
        F("SF 2.0", "SF 2.0 gives S and E the same weight as F."),
        F("SF 3.0", "SF 3.0 puts S and E above F."),
    ],
    kort="<p><b>Finance as usual.</b> Max F with no social or environmental constraint.</p>",
    full="<p>Finance as usual maximises financial value alone, over a short horizon. As soon as "
         "the fund excludes the worst offenders it moves to SF 1.0, because S and E then enter "
         "as constraints. The trap is to call any profit-maximiser SF 1.0.</p>"
         "<p><b>Remember:</b> no S or E at all is finance as usual.</p>",
)

statisk(
    "sf-vk31", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: how the horizon changes across Schoenmaker and Schramade's framework.",
        "The table moves from shareholder value to common good value. The horizon follows the "
        "shift in what counts as value.",
        "<p>Compare the first row with the last.</p>",
    ),
    q="<p>Moving down Schoenmaker and Schramade's table from finance as usual to SF 3.0, the "
      "horizon:</p>",
    alternativer=[
        R("Lengthens"),
        F("Shortens", "The direction is reversed: the last row has the longest horizon."),
        F("Stays short term", "Only the first two rows are short term."),
        F("Stays medium term", "Medium term belongs to one row, SF 2.0."),
    ],
    kort="<p><b>Lengthens.</b> Short term for finance as usual and SF 1.0, medium for SF 2.0, "
         "long for SF 3.0.</p>",
    full="<p>As the objective moves from F alone towards S and E, the horizon lengthens: "
         "finance as usual and SF 1.0 are short term, SF 2.0 is medium term and SF 3.0 is long "
         "term. Social and environmental value takes longer to show than quarterly "
         "profit.</p><p><b>Remember:</b> more S and E, longer horizon.</p>",
)

# --- SF 1.0 ---
janei(
    "sf-vj21", tema="sf",
    q="<p>Under SF 1.0, can a project with lower financial value win because it creates more "
      "social value?</p>",
    ja=False,
    felle="<p>Trading F for S is what a later typology allows. SF 1.0 still picks the highest "
          "F that meets the constraints.</p>",
    kort="<p><b>No.</b> SF 1.0 maximises F; S and E only rule out the worst projects.</p>",
    full="<p>SF 1.0 creates refined shareholder value: max F subject to S and E. Social and "
         "environmental value are constraints, not goals. Among the projects that pass, the one "
         "with the highest F wins. Under SF 2.0, by contrast, a lower-profit project can win "
         "if F + S + E is higher.</p>"
         "<p><b>Remember:</b> SF 1.0 is still profit maximisation.</p>",
    hjelp=hjelp3("Topic: the objective under SF 1.0.",
                 "Ask what SF 1.0 maximises and what role S and E play.",
                 "<p>Check whether extra S can make up for lower F.</p>"),
)

statisk(
    "sf-vk24", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the value SF 1.0 creates.",
        "SF 1.0 keeps the shareholder objective but adds a few social and environmental limits. "
        "The table names this value with one extra word.",
        "<p>Ask how the baseline value changes when constraints are added.</p>",
    ),
    q="<p>SF 1.0 creates which type of value?</p>",
    alternativer=[
        R("Refined shareholder value"),
        F("Common good value", "Common good value is SF 3.0."),
        F("Stakeholder value", "Stakeholder value, the triple bottom line, is SF 2.0."),
        F("Integrated value", "Integrated value is what SF 2.0 optimises."),
    ],
    kort="<p><b>Refined shareholder value.</b> Shareholder value, refined by S and E "
         "constraints.</p>",
    full="<p>Schoenmaker and Schramade's rows: finance as usual creates shareholder value; SF "
         "1.0 refined shareholder value (F ranked far above S and E, max F subject to S and E, short term); SF "
         "2.0 stakeholder value; SF 3.0 common good value.</p>"
         "<p><b>Remember:</b> SF 1.0 refines shareholder value; it does not replace it.</p>",
)

statisk(
    "sf-vk25", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: horizons in Schoenmaker and Schramade's framework.",
        "The horizon lengthens from short to medium to long as the typology moves away from "
        "pure financial value. Two rows share the shortest horizon.",
        "<p>Ask which rows still maximise F.</p>",
    ),
    q="<p>Which two typologies share a short-term horizon?</p>",
    alternativer=[
        R("Finance as usual and SF 1.0"),
        F("SF 1.0 and SF 2.0", "SF 2.0 is medium term."),
        F("SF 2.0 and SF 3.0", "These are medium and long term."),
        F("Finance as usual and SF 3.0", "SF 3.0 is long term."),
    ],
    kort="<p><b>Finance as usual and SF 1.0.</b> Both maximise F and are short term.</p>",
    full="<p>Horizon by row: finance as usual, short term; SF 1.0, short term; SF 2.0, medium "
         "term; SF 3.0, long term. That SF 1.0 shares the short horizon with finance as usual "
         "fits the point that it is still profit maximisation, only with constraints.</p>"
         "<p><b>Remember:</b> both max-F rows are short term.</p>",
)

# --- SF 2.0 ---
janei(
    "sf-vj22", tema="sf",
    q="<p>Under SF 2.0, does a unit of social value count for less than a unit of financial "
      "value?</p>",
    ja=False,
    felle="<p>SF 2.0 adds F, S and E with equal weight, so a unit of each counts the same.</p>",
    kort="<p><b>No.</b> SF 2.0 optimises I = F + S + E, so a unit of S counts like a unit of "
         "F.</p>",
    full="<p>SF 2.0 creates stakeholder value, the triple bottom line, by optimising integrated "
         "value I = F + S + E over a medium-term horizon. Because the three are simply added, a "
         "project with lower profit can win if it creates more social and environmental value. "
         "SF 3.0 goes further and ranks S and E above F.</p>"
         "<p><b>Remember:</b> in SF 2.0 the three values weigh the same.</p>",
    hjelp=hjelp3("Topic: the objective in SF 2.0.",
                 "SF 2.0 optimises one combined measure of value.",
                 "<p>Ask how F, S and E are combined in it.</p>"),
)

statisk(
    "sf-vk26", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: what SF 2.0 optimises.",
        "SF 2.0 combines financial, social and environmental value into one measure called "
        "integrated value.",
        "<p>Ask how the three values enter the objective.</p>",
    ),
    q="<p>In SF 2.0, the firm optimises:</p>",
    alternativer=[
        R("F, S and E together"),
        F("F subject to S and E", "Max F subject to S and E is SF 1.0."),
        F("S and E subject to F", "Optimising S and E subject to F is SF 3.0."),
        F("F alone", "Max F alone is finance as usual."),
    ],
    kort="<p><b>F, S and E together.</b> Integrated value, I = F + S + E.</p>",
    full="<p>The optimisation column: finance as usual, max F; SF 1.0, max F subject to S and "
         "E; SF 2.0, optimise I = F + S + E; SF 3.0, optimise S and E subject to F. SF 2.0 is "
         "the triple bottom line, with a medium-term horizon.</p>"
         "<p><b>Remember:</b> SF 2.0 adds the three values.</p>",
)

statisk(
    "sf-vd08", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing a choice in Schoenmaker and Schramade's framework.",
        "Ask whether the choice maximises F, adds F, S and E, or puts S and E first.",
        "<p>Check what decided the choice in the case.</p>",
    ),
    q="<p>A utility must choose between a gas plant and a wind farm. The gas plant earns more, "
      "but the wind farm's financial, social and environmental value added together is higher. "
      "It picks the wind farm. This is:</p>",
    alternativer=[
        R("SF 2.0"),
        F("SF 1.0", "SF 1.0 would pick the higher F among acceptable projects: the gas plant."),
        F("SF 3.0", "SF 3.0 puts S and E above F. Here the total of the three decided."),
        F("Finance as usual", "Finance as usual picks the highest F."),
    ],
    kort="<p><b>SF 2.0.</b> The utility optimises integrated value, F + S + E.</p>",
    full="<p>Under SF 2.0, a unit of S or E counts like a unit of F, so a project with lower "
         "profit can win if it creates more social and environmental value. Had the utility "
         "maximised F with an emissions cap, it would be SF 1.0; had it put S and E first, SF "
         "3.0.</p><p><b>Remember:</b> highest total of F, S and E: SF 2.0.</p>",
)

# --- SF 3.0 ---
statisk(
    "sf-vk27", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the value SF 3.0 creates.",
        "SF 3.0 serves society and the planet first. The table names its value after what "
        "everyone shares.",
        "<p>Ask whose value comes first in SF 3.0.</p>",
    ),
    q="<p>In Schoenmaker and Schramade's framework, SF 3.0 creates:</p>",
    alternativer=[
        R("Common good value"),
        F("Refined shareholder value", "Refined shareholder value is SF 1.0."),
        F("Stakeholder value", "Stakeholder value is SF 2.0."),
        F("Shareholder value", "Shareholder value is finance as usual."),
    ],
    kort="<p><b>Common good value.</b> SF 3.0 optimises S and E subject to F, over the long "
         "term.</p>",
    full="<p>SF 3.0 reverses the ranking: S and E above F. It optimises social and "
         "environmental value subject to earning enough financial value and has a long-term "
         "horizon. The value it creates is common good value. Impact investing is the portfolio "
         "version of SF 3.0.</p><p><b>Remember:</b> SF 3.0 creates common good value.</p>",
)

# --- ESG issue categories ---
janei(
    "sf-vj23", tema="sf",
    q="<p>Are lobbying and political contributions governance issues in ESG?</p>",
    ja=True,
    felle="<p>Lobbying and political contributions are about how the firm is run and "
          "controlled, which is governance.</p>",
    kort="<p><b>Yes.</b> They sit under G, with board composition, executive pay and "
         "bribery.</p>",
    full="<p>ESG issues fall into three groups. Environmental: climate change, air and water "
         "pollution, biodiversity, waste management, energy efficiency. Social: customer "
         "satisfaction, data protection and privacy, gender diversity, employee engagement. "
         "Governance: board composition, audit committee structure, bribery and corruption, "
         "executive compensation, lobbying, political contributions, whistleblower schemes.</p>"
         "<p><b>Remember:</b> how the firm is run is G.</p>",
    hjelp=hjelp3("Topic: the three pillars of ESG issues.",
                 "Environmental issues concern nature, social issues concern people, governance "
                 "issues concern how the firm is run.",
                 "<p>Ask which pillar covers the firm's dealings with politics.</p>"),
)

janei(
    "sf-vj24", tema="sf",
    q="<p>Is employee engagement an environmental issue in ESG?</p>",
    ja=False,
    felle="<p>Employee engagement concerns people, so it is a social issue.</p>",
    kort="<p><b>No.</b> Employee engagement is a social issue.</p>",
    full="<p>Social issues concern the firm's people and the people it affects: customer "
         "satisfaction, data protection and privacy, gender diversity and employee engagement. "
         "Environmental issues concern nature: climate, pollution, biodiversity, waste and "
         "energy efficiency. Governance concerns how the firm is run.</p>"
         "<p><b>Remember:</b> employees are S.</p>",
    hjelp=hjelp3("Topic: sorting ESG issues.",
                 "Each issue belongs to one pillar: nature, people or how the firm is run.",
                 "<p>Ask what employee engagement is about.</p>"),
)

statisk(
    "sf-vk28", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the governance pillar of ESG.",
        "Governance issues concern how a firm is directed and controlled: its board, its "
        "committees, its pay and its integrity.",
        "<p>Ask which option is about the firm's own control structures.</p>",
    ),
    q="<p>Which of these is a governance issue?</p>",
    alternativer=[
        R("Executive compensation"),
        F("Water pollution", "Pollution of air and water is an environmental issue."),
        F("Data protection and privacy", "Data protection is a social issue: it concerns "
                                         "customers."),
        F("Energy efficiency", "Energy efficiency is an environmental issue."),
    ],
    kort="<p><b>Executive compensation.</b> How top managers are paid is decided by the board's "
         "compensation committee: governance.</p>",
    full="<p>Governance covers board composition, audit committee structure, bribery and "
         "corruption, executive compensation, lobbying, political contributions and "
         "whistleblower schemes. Many firms now tie executive pay to ESG targets, such as "
         "cutting carbon emissions. Governance links back to the principal-agent problem.</p>"
         "<p><b>Remember:</b> pay, boards and integrity are G.</p>",
)

statisk(
    "sf-vk29", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: sorting an issue into an ESG pillar.",
        "Environmental issues concern nature, social issues concern people such as customers "
        "and employees, governance issues concern how the firm is run.",
        "<p>Ask whose interests data protection serves.</p>",
    ),
    q="<p>Data protection and privacy is which kind of ESG issue?</p>",
    alternativer=[
        R("Social"),
        F("Environmental", "Environmental issues concern nature, such as pollution or "
                           "biodiversity."),
        F("Governance", "Governance concerns boards, pay and integrity. Customers' data is a "
                        "people issue."),
        F("Financial", "Financial is not one of the three ESG pillars."),
    ],
    kort="<p><b>Social.</b> Protecting customers' data concerns people affected by the firm.</p>",
    full="<p>Social issues include customer satisfaction, data protection and privacy, gender "
         "diversity and employee engagement. With the spread of AI, leaks of personal "
         "information have become a larger risk for firms. Governance is about how the firm is "
         "run, environment about nature.</p>"
         "<p><b>Remember:</b> customers' data is S.</p>",
)

statisk(
    "sf-vk30", tema="sf", type="begrep",
    hjelp=hjelp3(
        "Topic: the environmental pillar of ESG.",
        "Environmental issues concern nature: climate, pollution, biodiversity, waste and "
        "energy. One option belongs to a different pillar.",
        "<p>Ask which option is about how the firm is run.</p>",
    ),
    q="<p>Which of these is not an environmental issue?</p>",
    alternativer=[
        R("Board composition"),
        F("Biodiversity", "Protecting species and ecosystems is an environmental issue."),
        F("Waste management", "Waste management is an environmental issue."),
        F("Air pollution", "Air pollution is an environmental issue."),
    ],
    kort="<p><b>Board composition.</b> Who sits on the board is a governance issue.</p>",
    full="<p>Environmental issues: climate change, air and water pollution, biodiversity, waste "
         "management and energy efficiency. Board composition, such as Norway's gender "
         "requirement for directors of public companies, is a governance issue.</p>"
         "<p><b>Remember:</b> the board is G, not E.</p>",
)

statisk(
    "sf-vd09", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "Topic: sorting a shareholder concern into an ESG pillar.",
        "Environmental issues concern nature, social issues concern people, governance issues "
        "concern how the firm is directed and controlled.",
        "<p>Ask what the shareholders are objecting to.</p>",
    ),
    q="<p>Shareholders vote against a pay package that would reward the CEO generously even "
      "though the share price has fallen. Which ESG pillar does their concern belong to?</p>",
    alternativer=[
        R("Governance"),
        F("Social", "Social issues concern customers, employees and communities. Top managers' "
                    "pay is a control issue."),
        F("Environmental", "Nothing in the case concerns nature."),
        F("None, since it is purely financial", "Executive pay is a named ESG issue, so it is "
                                                "not outside ESG."),
    ],
    kort="<p><b>Governance.</b> Executive compensation is a core governance issue.</p>",
    full="<p>Governance asks how the firm is directed and controlled. Executive compensation is "
         "set by a compensation committee and is often criticised when pay rises while the "
         "share price falls. It links to the principal-agent problem: pay should align managers "
         "with owners.</p><p><b>Remember:</b> executive pay is G.</p>",
)

# =====================================================================
# etikk · forelesning 2
# =====================================================================

# --- normative vs descriptive theories ---
janei(
    "eti-vj01", tema="etikk",
    q="<p>Is the four-stage model of ethical decision-making a normative ethical theory?</p>",
    ja=False,
    felle="<p>The model describes how decisions are actually made. It does not say what is "
          "right.</p>",
    kort="<p><b>No.</b> It is a descriptive theory: it explains how ethical decisions are made "
         "and what influences them.</p>",
    full="<p>Normative theories are rules, principles and approaches that determine right and "
         "wrong, such as utilitarianism or ethics of duty. Descriptive theories describe how "
         "ethical decisions are actually made in business and what factors influence them: the "
         "four-stage model with its individual and situational factors.</p>"
         "<p><b>Remember:</b> normative says what is right, descriptive says how people "
         "decide.</p>",
    hjelp=hjelp3("Topic: the two families of ethical theory.",
                 "One family judges right and wrong; the other explains how decisions come "
                 "about.",
                 "<p>Ask which job the four-stage model does.</p>"),
)

statisk(
    "eti-vk01", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: what belongs to descriptive ethical theory.",
        "Descriptive theories explain how ethical decisions are actually made and what "
        "influences them. Normative theories say what is right.",
        "<p>Ask which option explains a decision rather than judging it.</p>",
    ),
    q="<p>Which of these belongs to descriptive rather than normative ethical theory?</p>",
    alternativer=[
        R("Situational factors"),
        F("Utilitarianism", "Utilitarianism judges acts by their outcomes: a normative "
                            "theory."),
        F("Ethics of duty", "Ethics of duty judges acts by principles: a normative theory."),
        F("Virtue ethics", "Virtue ethics is a normative theory under relativism."),
    ],
    kort="<p><b>Situational factors.</b> They help explain why a decision was made, which is "
         "descriptive.</p>",
    full="<p>Descriptive theories cover the rationalist and intuitionist perspectives, the "
         "four-stage model and the individual and situational factors that influence it. "
         "Normative theories split into absolutism (egoism, utilitarianism, duty, rights and "
         "justice) and relativism (virtue, care, discourse, postmodern).</p>"
         "<p><b>Remember:</b> factors and stages are descriptive.</p>",
)

statisk(
    "eti-vk02", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: telling normative from descriptive work.",
        "Normative theories answer whether a decision was right. Descriptive theories answer "
        "how and why it was actually made.",
        "<p>Ask which question the researcher is trying to answer.</p>",
    ),
    q="<p>A researcher studies why traders bend rules when targets are tight. Which type of "
      "ethical theory is she using?</p>",
    alternativer=[
        R("Descriptive"),
        F("Normative", "Normative theory would ask whether bending the rules is right, not why "
                       "it happens."),
        F("Absolutist", "Absolutism is a branch of normative theory."),
        F("Relativist", "Relativism is a branch of normative theory."),
    ],
    kort="<p><b>Descriptive.</b> Explaining why people act as they do is descriptive ethics.</p>",
    full="<p>Descriptive ethical theories describe how ethical decisions are actually made and "
         "what influences them, such as rewards and authority. Normative theories, absolutist "
         "or relativist, judge whether the act was right. Tight targets are a context-related "
         "situational factor.</p>"
         "<p><b>Remember:</b> why it happens is descriptive; whether it is right is "
         "normative.</p>",
)

# --- ethical absolutism vs relativism ---
statisk(
    "eti-vk03", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: which theories fall under ethical absolutism.",
        "Absolutism holds that universal principles exist and splits into consequentialist and "
        "non-consequentialist theories. Relativism holds that morality depends on context.",
        "<p>Ask which option claims a rule that holds everywhere.</p>",
    ),
    q="<p>Which of these is classed under ethical absolutism?</p>",
    alternativer=[
        R("Utilitarianism"),
        F("Virtue ethics", "Virtue ethics is a relativist theory focused on character."),
        F("Discourse ethics", "Discourse ethics is a relativist theory focused on "
                              "deliberation."),
        F("Postmodern ethics", "Postmodern ethics is a relativist theory focused on moral "
                               "impulse."),
    ],
    kort="<p><b>Utilitarianism.</b> It is a consequentialist theory under ethical "
         "absolutism.</p>",
    full="<p>Ethical absolutism: eternal, universally applicable principles. Its theories are "
         "ethical egoism and utilitarianism (consequentialist) and ethics of duty and rights "
         "and justice (non-consequentialist). Ethical relativism: morality is context-dependent "
         "and subjective; virtue, care, discourse and postmodern ethics.</p>"
         "<p><b>Remember:</b> four absolutist, four relativist.</p>",
)

statisk(
    "eti-vd01", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: recognising a view about whether morality is universal.",
        "One view says a right act is right everywhere. The other says morality depends on "
        "context and is subjective.",
        "<p>Ask whether the manager's verdict changes with the place.</p>",
    ),
    q="<p>A manager argues that a small payment to an official is wrong at home but acceptable "
      "abroad, where it is local custom. Her view reflects:</p>",
    alternativer=[
        R("Ethical relativism"),
        F("Ethical absolutism", "Absolutism holds that a wrong act is wrong in every "
                                "context."),
        F("Ethics of duty", "Ethics of duty asks whether a rule could hold universally. She "
                            "rejects that."),
        F("Utilitarianism", "She does not weigh outcomes; she points to local custom."),
    ],
    kort="<p><b>Ethical relativism.</b> Morality depends on context: the same act is judged "
         "differently in different places.</p>",
    full="<p>Ethical relativism holds that morality is context-dependent and subjective. "
         "Ethical absolutism holds that there are eternal, universally applicable principles, "
         "so a right act is always right whatever the context. National and cultural "
         "differences are also an individual factor in the descriptive models.</p>"
         "<p><b>Remember:</b> right here, wrong there is relativism.</p>",
)

# --- consequentialist vs non-consequentialist ---
janei(
    "eti-vj02", tema="etikk",
    q="<p>Can the same act pass a consequentialist test and fail a non-consequentialist one?</p>",
    ja=True,
    felle="<p>The two families judge different things, outcomes and principles, so their "
          "verdicts can differ.</p>",
    kort="<p><b>Yes.</b> An act with good results can rest on a principle that could not hold "
         "universally.</p>",
    full="<p>Consequentialist theories judge an act by its results; non-consequentialist "
         "theories by the principle or motivation behind it. A CEO reopening a plant against "
         "orders may save jobs, which a utilitarian counts in favour, while a Kantian asks "
         "whether every firm could ignore orders it dislikes. It could not.</p>"
         "<p><b>Remember:</b> one act, two verdicts.</p>",
    hjelp=hjelp3("Topic: outcomes versus principles.",
                 "The two families of absolutist theory look at different features of an act.",
                 "<p>Ask whether good results guarantee a sound principle.</p>"),
)

janei(
    "eti-vj03", tema="etikk",
    q="<p>Is the categorical imperative a consequentialist principle?</p>",
    ja=False,
    felle="<p>The categorical imperative asks about the principle behind an act, not its "
          "results.</p>",
    kort="<p><b>No.</b> It is the guiding tenet of ethics of duty, a non-consequentialist "
         "theory.</p>",
    full="<p>Kant's categorical imperative: act only on principles that could become a "
         "universal law. It judges the rule behind the act, whatever the outcome, so it is "
         "non-consequentialist. The consequentialist theories are ethical egoism and "
         "utilitarianism, which judge outcomes.</p>"
         "<p><b>Remember:</b> Kant asks about principles, not outcomes.</p>",
    hjelp=hjelp3("Topic: classifying Kant's principle.",
                 "Consequentialist theories judge outcomes; non-consequentialist theories judge "
                 "motivation or principles.",
                 "<p>Ask what the categorical imperative tests.</p>"),
)

statisk(
    "eti-vk04", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the two non-consequentialist theories.",
        "Absolutism has two consequentialist theories, which judge outcomes and two "
        "non-consequentialist theories, which judge motivation or principles.",
        "<p>Ask which pair judges principles rather than outcomes.</p>",
    ),
    q="<p>Which pair are both non-consequentialist theories?</p>",
    alternativer=[
        R("Ethics of duty and rights and justice"),
        F("Ethical egoism and utilitarianism", "Both judge outcomes: they are the "
                                               "consequentialist pair."),
        F("Utilitarianism and ethics of duty", "Utilitarianism judges outcomes."),
        F("Ethical egoism and rights and justice", "Ethical egoism judges outcomes for the "
                                                   "decision maker."),
    ],
    kort="<p><b>Ethics of duty and rights and justice.</b> Both judge acts by principles.</p>",
    full="<p>Under ethical absolutism: consequentialist theories (outcomes) are ethical egoism "
         "and utilitarianism; non-consequentialist theories (motivation or principles) are "
         "ethics of duty, with Kant's categorical imperative and rights and justice, with "
         "universalisable rules and respect for human dignity.</p>"
         "<p><b>Remember:</b> duty and rights judge principles.</p>",
)

statisk(
    "eti-vd13", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: what separates the two families of absolutist theory.",
        "Consequentialist theories judge an act by its results. Non-consequentialist theories "
        "judge it by the motivation or principle behind it.",
        "<p>Ask which statement can hold only if outcomes are not what decides.</p>",
    ),
    q="<p>Which of these is true of non-consequentialist theories but not of consequentialist "
      "ones?</p>",
    alternativer=[
        R("An act with good results can still be wrong"),
        F("They judge acts by their results", "Judging by results is what consequentialist "
                                              "theories do."),
        F("They include ethical egoism", "Ethical egoism judges outcomes for the decision "
                                         "maker: it is consequentialist."),
        F("They maximise the welfare of all affected", "Maximising total welfare is "
                                                       "utilitarianism, a consequentialist "
                                                       "theory."),
    ],
    kort="<p><b>An act with good results can still be wrong.</b> If the principle behind it "
         "fails, the outcome does not save it.</p>",
    full="<p>Non-consequentialist theories, ethics of duty and rights and justice, judge an act "
         "by its motivation or principles. So a profitable act that breaks a universal rule or "
         "violates someone's rights is wrong whatever it achieves. Consequentialist theories, "
         "ethical egoism and utilitarianism, judge by outcomes: for the decision maker or for "
         "everyone.</p><p><b>Remember:</b> good outcomes do not settle it for duty or "
         "rights.</p>",
)

# --- ethical egoism ---
janei(
    "eti-vj04", tema="etikk",
    q="<p>Is ethical egoism a form of ethical absolutism?</p>",
    ja=True,
    felle="<p>Ethical egoism sits with utilitarianism among the consequentialist theories of "
          "absolutism.</p>",
    kort="<p><b>Yes.</b> Ethical egoism is a consequentialist theory under ethical "
         "absolutism.</p>",
    full="<p>Ethical absolutism holds that universal principles exist. It contains "
         "consequentialist theories (ethical egoism, utilitarianism) and non-consequentialist "
         "ones (ethics of duty, rights and justice). Ethical egoism's universal rule is that "
         "each person is obliged to maximise their own self-interest.</p>"
         "<p><b>Remember:</b> egoism is absolutist and consequentialist.</p>",
    hjelp=hjelp3("Topic: where ethical egoism sits among normative theories.",
                 "Normative theories split into absolutism and relativism and absolutism "
                 "splits again by what it judges.",
                 "<p>Ask whether egoism claims a rule that holds for everyone.</p>"),
)

janei(
    "eti-vj05", tema="etikk",
    q="<p>Is ethical egoism the same as plain selfishness?</p>",
    ja=False,
    felle="<p>An egoist maximises his own interest, but that interest can include feeling bad "
          "when others suffer. Pure selfishness ignores others.</p>",
    kort="<p><b>No.</b> An ethical egoist can still care about others when that matters to his "
         "own interests.</p>",
    full="<p>Ethical egoism focuses on individual desires or interests: an act is right if it "
         "maximises the decision maker's self-interest. If seeing others suffer makes him feel "
         "bad, their suffering enters his calculation. A purely selfish person would not care "
         "at all. Egoism differs from utilitarianism in whose outcomes count.</p>"
         "<p><b>Remember:</b> egoism is not the same as not caring.</p>",
    hjelp=hjelp3("Topic: what ethical egoism maximises.",
                 "Ethical egoism maximises the decision maker's own desires or interests.",
                 "<p>Ask whether those interests can include concern for others.</p>"),
)

statisk(
    "eti-vk05", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: recognising a normative theory in a short case.",
        "Ask whose outcome the CEO is weighing: his own, everyone's, or none, because he "
        "follows a principle.",
        "<p>Match the CEO's reason to the theory that judges by it.</p>",
    ),
    q="<p>A CEO defies a lockdown order mainly to look bold, which matters most to him. Which "
      "theory would call this right?</p>",
    alternativer=[
        R("Ethical egoism"),
        F("Utilitarianism", "Utilitarianism counts the welfare of everyone affected, not only "
                            "the CEO's."),
        F("Ethics of care", "Ethics of care starts from significant relationships, not "
                            "self-image."),
        F("Virtue ethics", "Virtue ethics asks whether he acts as a good person would."),
    ],
    kort="<p><b>Ethical egoism.</b> An act is right if it maximises the decision maker's own "
         "desires or interests.</p>",
    full="<p>Ethical egoism focuses on individual desires or interests. If reopening maximises "
         "what the CEO himself values, here his image as a bold leader, the egoist calls it "
         "right. A utilitarian would add up the effects on workers, customers and the local "
         "community.</p><p><b>Remember:</b> his own interest only: egoism.</p>",
)

# --- utilitarianism ---
janei(
    "eti-vj06", tema="etikk",
    q="<p>Does utilitarianism judge an act by the welfare of everyone affected rather than the "
      "decision maker alone?</p>",
    ja=True,
    felle="<p>Counting only the decision maker's welfare is ethical egoism.</p>",
    kort="<p><b>Yes.</b> Utilitarianism focuses on outcomes and collective welfare.</p>",
    full="<p>Utilitarianism is consequentialist: it looks at outcomes and collective welfare, "
         "with act and rule utilitarianism as guiding tenets. It sees people as motivated by "
         "avoiding pain and gaining pleasure. One weakness is subjectivity: what enters the "
         "welfare calculation is up to the person doing it.</p>"
         "<p><b>Remember:</b> everyone's outcomes count.</p>",
    hjelp=hjelp3("Topic: whose welfare utilitarianism counts.",
                 "The two consequentialist theories differ in whose outcomes count.",
                 "<p>Ask which of them is about collective welfare.</p>"),
)

janei(
    "eti-vj07", tema="etikk",
    q="<p>Is utilitarianism a theory of ethical relativism?</p>",
    ja=False,
    felle="<p>Utilitarianism applies one universal rule, maximise total welfare, so it belongs "
          "to absolutism.</p>",
    kort="<p><b>No.</b> Utilitarianism is a consequentialist theory under ethical "
         "absolutism.</p>",
    full="<p>Ethical absolutism holds that universally applicable principles exist. Its "
         "consequentialist branch has ethical egoism and utilitarianism; its "
         "non-consequentialist branch has ethics of duty and rights and justice. The relativist "
         "theories are virtue ethics, ethics of care, discourse ethics and postmodern "
         "ethics.</p><p><b>Remember:</b> utilitarianism is absolutist.</p>",
    hjelp=hjelp3("Topic: placing utilitarianism among normative theories.",
                 "Absolutist theories claim a universal principle; relativist theories say "
                 "morality depends on context.",
                 "<p>Ask whether utilitarianism's rule changes with context.</p>"),
)

statisk(
    "eti-vk06", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: a known weakness of utilitarianism.",
        "Utilitarianism adds up the welfare of all affected. The question is who decides what "
        "goes into that sum.",
        "<p>Ask what makes two utilitarians reach different verdicts.</p>",
    ),
    q="<p>A common criticism of utilitarianism is that:</p>",
    alternativer=[
        R("What counts as welfare is subjective"),
        F("It ignores the outcomes of acts", "Utilitarianism judges acts precisely by their "
                                             "outcomes."),
        F("It counts the decision maker alone", "Counting only oneself is ethical egoism."),
        F("It rests on one's significant relationships", "Relationships are the focus of "
                                                         "ethics of care."),
    ],
    kort="<p><b>What counts as welfare is subjective.</b> Whether emissions enter the sum "
         "depends on who does the counting.</p>",
    full="<p>A utilitarian maximises collective welfare, but the content of that welfare is up "
         "to the person: a cement firm that counts only shareholder returns ignores its carbon "
         "emissions, while one that counts the emissions may invest in cleaner technology. "
         "Same theory, different verdicts.</p>"
         "<p><b>Remember:</b> utilitarianism is only as good as what goes into the sum.</p>",
)

# --- ethics of duty ---
janei(
    "eti-vj08", tema="etikk",
    q="<p>Does ethics of duty judge an act mainly by its outcomes?</p>",
    ja=False,
    felle="<p>Ethics of duty judges the principle behind the act. Outcomes are the focus of "
          "consequentialist theories.</p>",
    kort="<p><b>No.</b> Ethics of duty is non-consequentialist: it judges by duties and "
         "principles.</p>",
    full="<p>Ethics of duty focuses on duties. Its guiding tenet is respect for autonomy and "
         "rational reasons: Kant's categorical imperative, act only on principles that could "
         "become a universal law. It sees humans as rational moral actors with free will. An "
         "act can be wrong even if its outcome is good.</p>"
         "<p><b>Remember:</b> duty judges principles, not results.</p>",
    hjelp=hjelp3("Topic: what ethics of duty judges.",
                 "Absolutist theories judge either outcomes or motivation and principles.",
                 "<p>Ask which side Kant's theory is on.</p>"),
)

statisk(
    "eti-vk07", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the guiding tenet of ethics of duty.",
        "Ethics of duty is built on Kant. Its tenet concerns how a rational person should "
        "choose the principles they act on.",
        "<p>Ask which option fits a theory of rational moral actors.</p>",
    ),
    q="<p>Ethics of duty rests on respect for:</p>",
    alternativer=[
        R("Autonomy and rational reasons"),
        F("Collective welfare", "Collective welfare is the focus of utilitarianism."),
        F("Significant relationships", "Relationships are the focus of ethics of care."),
        F("Personal character", "Character is the focus of virtue ethics."),
    ],
    kort="<p><b>Autonomy and rational reasons.</b> The tenet is expressed in the categorical "
         "imperative.</p>",
    full="<p>Ethics of duty: focus on duties; guiding tenet respect for autonomy and rational "
         "reasons (the categorical imperative: act on principles that should become a universal "
         "law); humans as rational moral actors with free will. Utilitarianism focuses on "
         "collective welfare, ethics of care on relationships, virtue ethics on "
         "character.</p><p><b>Remember:</b> duty rests on rational autonomy.</p>",
)

statisk(
    "eti-vd02", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: recognising a normative theory in a short case.",
        "Ask whether the manager weighs results, relationships or character, or tests the rule "
        "behind the act.",
        "<p>Match the manager's test to the theory that uses it.</p>",
    ),
    q="<p>A manager refuses to backdate a contract, although it would save jobs and nobody "
      "would find out. His reason: if every firm backdated contracts, no contract could be "
      "trusted. Which theory is he applying?</p>",
    alternativer=[
        R("Ethics of duty"),
        F("Utilitarianism", "Utilitarianism would weigh the jobs saved, which favour "
                            "backdating."),
        F("Ethics of care", "Ethics of care starts from significant relationships, not "
                            "universal rules."),
        F("Ethical egoism", "He does not ask what serves his own interest."),
    ],
    kort="<p><b>Ethics of duty.</b> He asks whether the principle behind the act could become a "
         "universal law: the categorical imperative.</p>",
    full="<p>Kant's categorical imperative tests the rule behind an act: could everyone act on "
         "it? A rule that destroys trust if universalised fails, whatever the outcome in this "
         "case. That makes ethics of duty non-consequentialist, unlike utilitarianism, which "
         "would count the jobs saved.</p>"
         "<p><b>Remember:</b> what if everyone did it: duty.</p>",
)

# --- rights and justice ---
janei(
    "eti-vj09", tema="etikk",
    q="<p>Is rights and justice a form of ethical absolutism?</p>",
    ja=True,
    felle="<p>Rights and justice rests on universalisable rules, so it sits under "
          "absolutism.</p>",
    kort="<p><b>Yes.</b> It is a non-consequentialist theory under ethical absolutism.</p>",
    full="<p>Rights and justice focuses on rights and the nature of justice. Its guiding tenet "
         "is universalisable rules for justice and respect for human beings, who are "
         "distinguished by dignity. Rights must be respected whatever the circumstances, which "
         "makes it absolutist and non-consequentialist.</p>"
         "<p><b>Remember:</b> rights hold universally.</p>",
    hjelp=hjelp3("Topic: placing rights and justice among normative theories.",
                 "Absolutist theories claim rules that apply everywhere.",
                 "<p>Ask whether rights depend on context in this theory.</p>"),
)

janei(
    "eti-vj10", tema="etikk",
    q="<p>Under rights and justice, can a person's basic rights be set aside when total welfare "
      "would rise?</p>",
    ja=False,
    felle="<p>Trading rights for total welfare is a utilitarian move. Rights and justice "
          "requires respect for each person's dignity.</p>",
    kort="<p><b>No.</b> Rights must be respected universally, whatever the welfare gain.</p>",
    full="<p>Rights and justice is non-consequentialist: it judges acts by whether they respect "
         "rights and universalisable rules of justice. A utilitarian might accept harm to a few "
         "if the total gain is larger. Rights theory does not: the right of workers and "
         "neighbours to stay healthy cannot be outweighed by profits.</p>"
         "<p><b>Remember:</b> rights are not traded for totals.</p>",
    hjelp=hjelp3("Topic: rights versus total welfare.",
                 "Consequentialist theories weigh totals; non-consequentialist theories respect "
                 "principles.",
                 "<p>Ask which side rights and justice is on.</p>"),
)

statisk(
    "eti-vk08", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the view of human beings in each normative theory.",
        "Each absolutist theory comes with a concept of human beings: obliged to self-interest, "
        "motivated by pleasure and pain, rational actors, or bearers of dignity.",
        "<p>Ask which theory grounds respect for people in their dignity.</p>",
    ),
    q="<p>Which theory sees human beings as distinguished by their dignity?</p>",
    alternativer=[
        R("Rights and justice"),
        F("Ethics of duty", "Ethics of duty sees humans as rational moral actors with free "
                            "will."),
        F("Utilitarianism", "Utilitarianism sees humans as motivated by avoiding pain and "
                            "gaining pleasure."),
        F("Ethics of care", "Ethics of care sees humans as relational and interdependent."),
    ],
    kort="<p><b>Rights and justice.</b> Respect for human beings rests on their dignity.</p>",
    full="<p>Rights and justice focuses on rights and the nature of justice, with "
         "universalisable rules of justice and respect for human beings as its tenet. People "
         "are distinguished by dignity. It is non-consequentialist, like ethics of duty, but "
         "centres on rights rather than duties.</p>"
         "<p><b>Remember:</b> dignity belongs to rights and justice.</p>",
)

statisk(
    "eti-vk09", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: how a rights theorist judges an act.",
        "A utilitarian adds up welfare. A rights and justice theorist judges whether the act "
        "respects universal rules of justice and people's dignity.",
        "<p>Ask what the rights theorist checks first.</p>",
    ),
    q="<p>A utilitarian and a rights theorist judge the same act. The rights theorist asks "
      "mainly:</p>",
    alternativer=[
        R("Whether anyone's rights are violated"),
        F("Whether total welfare rises", "Total welfare is the utilitarian's question."),
        F("Whether the decision maker gains", "Own gain is the egoist's question."),
        F("Whether peers would approve", "Peer approval is a conventional-level reason, not a "
                                         "normative theory."),
    ],
    kort="<p><b>Whether anyone's rights are violated.</b> Rights and justice judges principles, "
         "not totals.</p>",
    full="<p>Rights and justice is non-consequentialist. It asks whether an act respects "
         "rights and the nature of justice, such as the right to health or privacy. A "
         "utilitarian may accept a violation if the total benefit is large; the rights "
         "theorist does not.</p><p><b>Remember:</b> rights first, totals second.</p>",
)

statisk(
    "eti-vd03", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: recognising a normative theory in a critique.",
        "Ask whether the critics weigh total costs and benefits, test a universal rule, or "
        "point to something people are entitled to whatever the benefits.",
        "<p>Match the critics' argument to the theory.</p>",
    ),
    q="<p>Critics of a CEO who reopened a factory during a lockdown say he violated workers' "
      "and neighbours' right to stay healthy, whatever the gains to the firm. Which theory are "
      "they using?</p>",
    alternativer=[
        R("Rights and justice"),
        F("Utilitarianism", "A utilitarian would weigh the gains against the harms. The critics "
                            "refuse to weigh."),
        F("Ethical egoism", "Egoism judges by the CEO's own interests."),
        F("Discourse ethics", "Discourse ethics resolves conflict through open argument, not by "
                              "appeal to rights."),
    ],
    kort="<p><b>Rights and justice.</b> The critics hold that a right must be respected "
         "whatever the outcome.</p>",
    full="<p>Rights and justice focuses on rights and the nature of justice: human rights must "
         "be respected universally, regardless of circumstances. The right of employees and the "
         "local community to stay healthy was violated, so under this theory the decision was "
         "wrong. A utilitarian might still approve if the gains were large.</p>"
         "<p><b>Remember:</b> a right that outweighs gains: rights and justice.</p>",
)

statisk(
    "eti-vk31", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: classifying a quoted argument.",
        "Ask whether the speaker weighs outcomes, follows self-interest, looks to character, or "
        "claims something people are owed whatever the cost.",
        "<p>Match the reason in the quote to a theory.</p>",
    ),
    q="<p>“Every customer has a right to privacy, whatever it costs us.” Which normative theory "
      "does this reflect?</p>",
    alternativer=[
        R("Rights and justice"),
        F("Utilitarianism", "A utilitarian would weigh the cost against the benefit. The "
                            "speaker refuses to."),
        F("Ethical egoism", "The speaker accepts a cost to the firm, so self-interest is not the "
                            "reason."),
        F("Virtue ethics", "Virtue ethics asks what a good person would do, not what people are "
                           "owed."),
    ],
    kort="<p><b>Rights and justice.</b> A right that holds whatever the cost is the core of this "
         "theory.</p>",
    full="<p>Rights and justice focuses on rights and the nature of justice, with "
         "universalisable rules and respect for human dignity. Rights are not traded against "
         "costs or total welfare, which separates it from utilitarianism. It is a "
         "non-consequentialist theory under ethical absolutism.</p>"
         "<p><b>Remember:</b> owed whatever the cost: rights and justice.</p>",
)

# --- ethical relativism theories ---
janei(
    "eti-vj11", tema="etikk",
    q="<p>Is postmodern ethics classed under ethical relativism?</p>",
    ja=True,
    felle="<p>Postmodern ethics treats ethics as specific to context and individual, which is "
          "relativist.</p>",
    kort="<p><b>Yes.</b> It is one of the four contemporary theories under relativism.</p>",
    full="<p>Ethical relativism holds that morality is context-dependent and subjective. Its "
         "four theories: virtue ethics (character), ethics of care (relationships), discourse "
         "ethics (deliberation) and postmodern ethics (moral impulse, an innate internal "
         "guide). Postmodern ethics accepts that there may be no consensus on right and "
         "wrong.</p><p><b>Remember:</b> postmodern ethics is relativist.</p>",
    hjelp=hjelp3("Topic: the theories under ethical relativism.",
                 "Relativist theories hold that morality depends on context and the "
                 "individual.",
                 "<p>Ask whether postmodern ethics claims universal rules.</p>"),
)

statisk(
    "eti-vk10", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the focus of virtue ethics.",
        "Each relativist theory has one focus: character, relationships, deliberation or moral "
        "impulse.",
        "<p>Ask which focus fits striving to be a good person.</p>",
    ),
    q="<p>Virtue ethics focuses on:</p>",
    alternativer=[
        R("Character"),
        F("Relationships", "Relationships are the focus of ethics of care."),
        F("Deliberation", "Deliberation is the focus of discourse ethics."),
        F("Moral impulse", "Moral impulse is the focus of postmodern ethics."),
    ],
    kort="<p><b>Character.</b> Strive to be a good person and learn virtuous traits.</p>",
    full="<p>Virtue ethics: focus on character; guiding tenet strive to be a good person and "
         "learn virtuous traits to lead a good life. A decision is right if it comes from a "
         "good person, which makes judging others hard: we cannot see their true "
         "motives.</p><p><b>Remember:</b> virtue ethics is about who you are.</p>",
)

statisk(
    "eti-vk11", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: recognising a relativist theory from its description.",
        "The four relativist theories focus on character, relationships, deliberation and "
        "moral impulse.",
        "<p>Ask which theory relies on an inner guide rather than argument or character.</p>",
    ),
    q="<p>Which theory sees ethics as specific to context and the individual, guided by an "
      "innate inner impulse?</p>",
    alternativer=[
        R("Postmodern ethics"),
        F("Discourse ethics", "Discourse ethics resolves conflicts through honest, open "
                              "argument."),
        F("Virtue ethics", "Virtue ethics focuses on character and becoming a good person."),
        F("Ethical egoism", "Ethical egoism is absolutist: maximise self-interest."),
    ],
    kort="<p><b>Postmodern ethics.</b> Its focus is moral impulse, an innate internal guide to "
         "ethics.</p>",
    full="<p>Postmodern ethics: focus on moral impulse; ethics is context and individual "
         "specific; humans have an innate internal guide, a gut feeling. Faced with a hard case "
         "it at least acknowledges that there may be no consensus on right and wrong.</p>"
         "<p><b>Remember:</b> gut feeling is postmodern ethics.</p>",
)

statisk(
    "eti-vd04", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: recognising a relativist theory in a short case.",
        "Ask whether the manager relies on character, on relationships, on open argument or on "
        "a universal rule.",
        "<p>Match what decides the case to a theory's focus.</p>",
    ),
    q="<p>A plant manager abroad finds that local children help their families in the factory "
      "after school. She decides by asking what she owes the families she has come to know, not "
      "by a universal rule. Which theory fits?</p>",
    alternativer=[
        R("Ethics of care"),
        F("Ethics of duty", "Ethics of duty applies a universal rule. She sets that aside."),
        F("Discourse ethics", "Discourse ethics resolves conflict through structured argument "
                              "between parties."),
        F("Utilitarianism", "She does not add up total welfare."),
    ],
    kort="<p><b>Ethics of care.</b> Our first responsibility is to our significant "
         "relationships.</p>",
    full="<p>Ethics of care focuses on relationships and sees humans as relational and "
         "interdependent. Decisions are made in context, with empathy for the people one deals "
         "with. Child labour law at home might forbid it, but a care perspective starts from "
         "what the manager owes the families in front of her.</p>"
         "<p><b>Remember:</b> what I owe those close to me: care.</p>",
)

# --- rationalist vs intuitionist perspective ---
janei(
    "eti-vj12", tema="etikk",
    q="<p>Is the intuitionist perspective on ethical decision-making the same as postmodern "
      "ethics?</p>",
    ja=False,
    felle="<p>Both mention intuition, but one describes how decisions are made and the other "
          "says what is right.</p>",
    kort="<p><b>No.</b> The intuitionist perspective is descriptive; postmodern ethics is a "
         "normative relativist theory.</p>",
    full="<p>Schwartz (2016) contrasts two descriptive perspectives: the rationalist (logical "
         "reasoning, like a calculation, before a judgement) and the "
         "intuitionist/sentimentalist (intuition, emotion, quick moral intuitions). Postmodern "
         "ethics is a normative theory that says ethics rests on moral impulse.</p>"
         "<p><b>Remember:</b> similar words, different families of theory.</p>",
    hjelp=hjelp3("Topic: telling a descriptive perspective from a normative theory.",
                 "Descriptive theories explain how people decide; normative theories say what "
                 "is right.",
                 "<p>Ask which family each belongs to.</p>"),
)

statisk(
    "eti-vk12", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the family Schwartz's two perspectives belong to.",
        "Schwartz (2016) contrasts two views of how people reach ethical judgements: by "
        "reasoning or by intuition.",
        "<p>Ask whether the perspectives judge acts or explain decisions.</p>",
    ),
    q="<p>The rationalist and intuitionist perspectives are both:</p>",
    alternativer=[
        R("Accounts of how ethical decisions are made"),
        F("Normative theories of right and wrong", "They do not say what is right. They explain "
                                                   "how judgements arise."),
        F("Forms of ethical relativism", "Relativism is a branch of normative theory."),
        F("Rationalisation tactics", "Rationalisation tactics redescribe a wrong act after the "
                                     "fact."),
    ],
    kort="<p><b>Accounts of how ethical decisions are made.</b> They are descriptive "
         "perspectives.</p>",
    full="<p>Descriptive ethical theories describe how ethical decisions are actually made. "
         "Schwartz (2016) distinguishes the rationalist perspective (reasoning like a "
         "calculation) from the intuitionist or sentimentalist perspective (intuition, emotion, "
         "quick moral intuitions).</p>"
         "<p><b>Remember:</b> both perspectives are descriptive.</p>",
)

statisk(
    "eti-vk13", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: recognising a perspective on ethical decision-making.",
        "One perspective assumes logical reasoning before a judgement; the other stresses "
        "intuition and emotion.",
        "<p>Ask how the officer reaches her judgement.</p>",
    ),
    q="<p>A compliance officer lists the costs and benefits of each option before judging "
      "which is right. Which perspective fits her process?</p>",
    alternativer=[
        R("The rationalist perspective"),
        F("The intuitionist perspective", "The intuitionist perspective stresses quick "
                                          "intuitions, not step-by-step reasoning."),
        F("Postmodern ethics", "Postmodern ethics relies on moral impulse."),
        F("Moral framing", "Moral framing is how the issue is described, not how it is "
                           "reasoned through."),
    ],
    kort="<p><b>The rationalist perspective.</b> Logical reasoning, like a calculation, before "
         "the judgement.</p>",
    full="<p>The rationalist perspective is the very common approach that assumes logical "
         "reasoning, akin to a calculation, before an ethical judgement. The intuitionist or "
         "sentimentalist perspective stresses cognitive processes, intuition and emotion. Both "
         "are descriptive.</p><p><b>Remember:</b> calculating first is rationalist.</p>",
)

# --- four-stage decision model ---
janei(
    "eti-vj13", tema="etikk",
    q="<p>Is establishing moral intent the final stage of the four-stage model of ethical "
      "decision-making?</p>",
    ja=False,
    felle="<p>Intent is not yet action. One more stage follows it.</p>",
    kort="<p><b>No.</b> The final stage is engaging in moral behaviour.</p>",
    full="<p>Crane et al. (2019), based on Rest (1986) and Jones (1991): recognise the moral "
         "issue, make a moral judgement, establish moral intent, engage in moral behaviour. A "
         "person can fail at any link, for example intend to act but never follow "
         "through.</p><p><b>Remember:</b> recognise, judge, intend, act.</p>",
    hjelp=hjelp3("Topic: the order of the four stages.",
                 "The model runs from seeing an issue to doing something about it.",
                 "<p>Ask what must come after intending to act.</p>"),
)

janei(
    "eti-vj14", tema="etikk",
    q="<p>Do individual and situational factors influence the stages of the four-stage "
      "model?</p>",
    ja=True,
    felle="<p>The framework draws both kinds of factor as influences on the decision "
          "process.</p>",
    kort="<p><b>Yes.</b> Individual and situational factors shape every stage.</p>",
    full="<p>In the framework, individual factors (such as personal values or cognitive moral "
         "development) and situational factors (issue-related such as moral intensity, "
         "context-related such as authority) influence each stage, from recognising the issue "
         "to acting on it.</p><p><b>Remember:</b> two sets of factors act on four stages.</p>",
    hjelp=hjelp3("Topic: what influences ethical decisions in the framework.",
                 "The framework adds two groups of influences to the stages.",
                 "<p>Recall which groups they are.</p>"),
)

statisk(
    "eti-vk14", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: locating a failure in the four-stage model.",
        "The stages run from recognising an issue, to judging it, to intending to act, to "
        "acting.",
        "<p>Ask how far the manager got.</p>",
    ),
    q="<p>A manager never sees that skipping a safety check raises an ethical question at all. "
      "At which stage did he fail?</p>",
    alternativer=[
        R("Recognising the moral issue"),
        F("Making a moral judgement", "He never got to judging, because he did not see the "
                                      "issue."),
        F("Establishing moral intent", "Intent comes after judgement. He did not get that "
                                       "far."),
        F("Engaging in moral behaviour", "Behaviour is the last stage."),
    ],
    kort="<p><b>Recognising the moral issue.</b> If the issue is not seen as moral, the other "
         "stages never start.</p>",
    full="<p>The first stage is recognising that an issue is moral at all. Low moral intensity "
         "and non-moral framing make that less likely. Without recognition there is no moral "
         "judgement, intent or behaviour.</p>"
         "<p><b>Remember:</b> no recognition, no ethical decision.</p>",
)

statisk(
    "eti-vd05", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: locating a failure in the four-stage model.",
        "A person can see the issue, judge it correctly and intend to act and still fail. Ask "
        "which stage she has completed.",
        "<p>Follow the analyst through the stages in order.</p>",
    ),
    q="<p>An analyst sees that a client's accounts are misleading and judges that reporting it "
      "is right. She plans to report it, but under deadline pressure she never does. At which "
      "stage did she fail?</p>",
    alternativer=[
        R("Engaging in moral behaviour"),
        F("Recognising the moral issue", "She saw the issue."),
        F("Making a moral judgement", "She judged correctly that reporting was right."),
        F("Establishing moral intent", "She planned to report, so the intent was there."),
    ],
    kort="<p><b>Engaging in moral behaviour.</b> She intended to act but did not follow "
         "through.</p>",
    full="<p>The four stages: recognise the moral issue, make a moral judgement, establish "
         "moral intent, engage in moral behaviour. Situational factors such as deadline "
         "pressure, rewards or authority can break the last link even when the first three "
         "hold.</p><p><b>Remember:</b> intent without action fails at the last stage.</p>",
)

# --- individual factors ---
janei(
    "eti-vj15", tema="etikk",
    q="<p>Are national and cultural characteristics an individual factor in ethical "
      "decision-making?</p>",
    ja=True,
    felle="<p>Crane et al. list national and cultural characteristics among the individual "
          "factors, with significant evidence.</p>",
    kort="<p><b>Yes.</b> They are an individual factor with a significant influence.</p>",
    full="<p>Individual factors: age and gender, national and cultural characteristics, "
         "education and employment, cognitive moral development, locus of control, personal "
         "values, personal integrity and moral imagination. National context also appears as "
         "a context-related situational factor: the setting, not the person.</p>"
         "<p><b>Remember:</b> a person's own culture is an individual factor.</p>",
    hjelp=hjelp3("Topic: individual versus situational factors.",
                 "Individual factors belong to the person; situational factors belong to the "
                 "issue or the setting.",
                 "<p>Ask whether a person's cultural background belongs to the person.</p>"),
)

statisk(
    "eti-vk15", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: an individual factor defined by belief about control.",
        "Crane et al. define one individual factor as the extent to which a person believes "
        "they control the events in their life.",
        "<p>Pick the factor that matches that definition.</p>",
    ),
    q="<p>The extent to which a person believes they control events in their life is:</p>",
    alternativer=[
        R("Locus of control"),
        F("Moral imagination", "Moral imagination is a sense of the possibilities and moral "
                               "consequences of decisions."),
        F("Personal integrity", "Personal integrity is acting on one's principles, as in "
                                "whistleblowing."),
        F("Moral intensity", "Moral intensity is a property of the issue, not a belief."),
    ],
    kort="<p><b>Locus of control.</b> An internal locus means believing you shape events; an "
         "external locus means believing outside forces do.</p>",
    full="<p>Locus of control is an individual factor. Its influence on ethical decisions is at "
         "most limited, but it can matter for how blame is apportioned. A student with a high "
         "external locus blames the hard exam; one with a high internal locus blames his own "
         "preparation.</p><p><b>Remember:</b> who controls events: locus of control.</p>",
)

statisk(
    "eti-vk16", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the evidence on individual factors.",
        "Crane et al. rate the evidence for each individual factor, from significant to mixed "
        "to not yet tested.",
        "<p>Ask which factor is the newest idea.</p>",
    ),
    q="<p>Which individual factor is described as new, with potential but largely untested?</p>",
    alternativer=[
        R("Moral imagination"),
        F("Personal values", "Personal values have a significant influence."),
        F("National and cultural characteristics", "The evidence for these is significant."),
        F("Cognitive moral development", "Its influence is small but significant."),
    ],
    kort="<p><b>Moral imagination.</b> A recent concept with potential that has not yet been "
         "tested much.</p>",
    full="<p>Evidence on individual factors: age and gender very mixed; national and cultural "
         "characteristics significant; education and employment somewhat unclear; cognitive "
         "moral development small but significant; locus of control at most limited; personal "
         "values significant; personal integrity likely significant; moral imagination new and "
         "largely untested.</p><p><b>Remember:</b> moral imagination is the new one.</p>",
)

statisk(
    "eti-vd06", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: recognising an individual factor in a short case.",
        "Locus of control is how far a person believes they control events. It can be internal "
        "or external.",
        "<p>Ask where the student places the cause of his result.</p>",
    ),
    q="<p>After a poor exam result, a student blames the hard questions and an unclear "
      "textbook, not his own preparation. Which individual factor does this illustrate?</p>",
    alternativer=[
        R("An external locus of control"),
        F("An internal locus of control", "An internal locus would make him blame his own "
                                          "preparation."),
        F("Weak moral imagination", "Moral imagination is about foreseeing the moral "
                                    "consequences of decisions."),
        F("Low personal integrity", "Integrity is about acting on principle, not where one "
                                    "places blame."),
    ],
    kort="<p><b>An external locus of control.</b> He believes outside forces, not he, control "
         "the outcome.</p>",
    full="<p>Locus of control is the extent to which one believes one controls events in one's "
         "life. A high external locus puts the cause outside: the exam, the textbook. A high "
         "internal locus puts it inside: I did not study enough. Its effect on ethics is at "
         "most limited, but it matters for how blame is apportioned.</p>"
         "<p><b>Remember:</b> blaming outside forces is an external locus.</p>",
)

# --- cognitive moral development ---
janei(
    "eti-vj16", tema="etikk",
    q="<p>Is obedience and punishment a stage at the conventional level of cognitive moral "
      "development?</p>",
    ja=False,
    felle="<p>Obedience and punishment is stage 1, which belongs to the first level.</p>",
    kort="<p><b>No.</b> Obedience and punishment is stage 1, at the pre-conventional "
         "level.</p>",
    full="<p>Kohlberg's three levels, two stages each. Pre-conventional: 1 obedience and "
         "punishment, 2 instrumental purpose and exchange. Conventional: 3 interpersonal accord "
         "and conformity, 4 social accord and system maintenance. Post-conventional: 5 social "
         "contract and individual rights, 6 universal ethical principles.</p>"
         "<p><b>Remember:</b> rewards and punishment come first, before expectations.</p>",
    hjelp=hjelp3("Topic: the levels of cognitive moral development.",
                 "Three levels with two stages each. What defines right changes from level to "
                 "level.",
                 "<p>Ask what defines right at stage 1.</p>"),
)

statisk(
    "eti-vk17", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: placing reasoning on Kohlberg's ladder.",
        "At the conventional level, right is what others expect: first one's immediate peers, "
        "then society more broadly.",
        "<p>Ask whose expectations the manager is meeting.</p>",
    ),
    q="<p>A manager pays above the minimum wage because society expects it. Which stage of "
      "cognitive moral development is this?</p>",
    alternativer=[
        R("Social accord and system maintenance"),
        F("Interpersonal accord and conformity", "Stage 3 is about what immediate peers expect, "
                                                 "not society."),
        F("Social contract and individual rights", "Stage 5 rests on basic rights and "
                                                   "contracts, not on what is expected."),
        F("Instrumental purpose and exchange", "Stage 2 is about fair deals that serve one's "
                                               "own interests."),
    ],
    kort="<p><b>Social accord and system maintenance.</b> Stage 4: right is what society more "
         "broadly expects.</p>",
    full="<p>The conventional level defines right by others' expectations. Stage 3: what "
         "immediate peers expect (“everyone on the desk does it”). Stage 4: what society more "
         "broadly expects, such as paying above the minimum because that is expected of a "
         "decent employer. Stage 5 moves to rights and social contracts.</p>"
         "<p><b>Remember:</b> society's expectations are stage 4.</p>",
)

statisk(
    "eti-vd07", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing reasoning on Kohlberg's ladder.",
        "At the pre-conventional level, right is defined by rewards and punishment or by one's "
        "immediate interests in fair deals.",
        "<p>Ask what keeps the executives in or out of the cartel.</p>",
    ),
    q="<p>Executives keep a price cartel going. The only thing that would stop them, they say, "
      "is a real chance of being caught and fined. Which stage of cognitive moral development "
      "fits their reasoning?</p>",
    alternativer=[
        R("Obedience and punishment"),
        F("Social accord and system maintenance", "Stage 4 rests on what society expects. "
                                                  "Society condemns cartels."),
        F("Interpersonal accord and conformity", "Stage 3 rests on what peers expect, not on the "
                                                 "risk of a fine."),
        F("Social contract and individual rights", "Stage 5 rests on basic rights and "
                                                   "contracts, which cartels break."),
    ],
    kort="<p><b>Obedience and punishment.</b> Stage 1: right is avoiding punishment from "
         "authority.</p>",
    full="<p>Stage 1 is common in small children but also in business: managers who break the "
         "law because they think they will not be caught. Cartels persist although competition "
         "authorities fine them heavily. Stage 2 adds fair exchange that serves one's own "
         "interests.</p><p><b>Remember:</b> only the fear of being caught is stage 1.</p>",
)

# --- whistleblowing ---
janei(
    "eti-vj17", tema="etikk",
    q="<p>Is whistleblowing mainly a situational factor rather than an individual factor in "
      "ethical decision-making?</p>",
    ja=False,
    felle="<p>Whistleblowing shows a trait of the person who acts, so it belongs with the "
          "individual factors.</p>",
    kort="<p><b>No.</b> It is the clearest expression of personal integrity, an individual "
         "factor.</p>",
    full="<p>Whistleblowing is when an employee acts intentionally to expose perceived ethical "
         "or legal violations by a company. It is an important means by which ethical issues "
         "are reported and policed. It shows personal integrity, which is an individual factor "
         "and likely significant, though rarely included in models.</p>"
         "<p><b>Remember:</b> whistleblowing is about the person.</p>",
    hjelp=hjelp3("Topic: where whistleblowing sits in the framework.",
                 "Individual factors belong to the person; situational factors to the issue or "
                 "the setting.",
                 "<p>Ask what whistleblowing reveals about the person.</p>"),
)

statisk(
    "eti-vk18", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: why whistleblowing matters for business ethics.",
        "Whistleblowing exposes violations inside a firm to outsiders. Ask what role that plays "
        "for the wider system of ethics and law.",
        "<p>Pick the option that describes its function.</p>",
    ),
    q="<p>Whistleblowing matters for business ethics because it is:</p>",
    alternativer=[
        R("A key way violations are reported and policed"),
        F("A substitute for a code of ethics", "It complements a code of ethics. It does not "
                                      "replace it."),
        F("A way to shift liability to employees", "Liability stays with the firm. Whistleblowing "
                                      "exposes violations."),
        F("A legal duty for all employees", "The law protects whistleblowers. It does not "
                                            "oblige everyone to blow the whistle."),
    ],
    kort="<p><b>A key way violations are reported and policed.</b> That is why it often needs "
         "legal protection.</p>",
    full="<p>Whistleblowing is an important means by which ethical issues are reported and "
         "policed. Because it can harm the whistleblower's own career, it may need protection: "
         "the Sarbanes-Oxley Act requires US-listed companies to provide channels for anonymous "
         "reporting and several countries have whistleblower protection laws.</p>"
         "<p><b>Remember:</b> whistleblowing polices from the inside.</p>",
)

statisk(
    "eti-vd08", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: recognising an act from business ethics.",
        "Ask whether the employee stays silent, excuses the act or exposes it and whether she "
        "does so on purpose.",
        "<p>Name what the engineer does.</p>",
    ),
    q="<p>An engineer learns that her firm falsifies safety tests. Knowing it may hurt her "
      "career, she deliberately reports it to the authorities through an anonymous channel. "
      "This is:</p>",
    alternativer=[
        R("Whistleblowing"),
        F("Moral muteness", "Moral muteness is avoiding moral talk. She speaks out."),
        F("Denial of responsibility", "Denial of responsibility is an excuse for one's own "
                                      "wrongdoing."),
        F("Delegated philanthropy", "Delegated philanthropy is stakeholders using the firm for "
                                    "prosocial aims."),
    ],
    kort="<p><b>Whistleblowing.</b> An employee intentionally exposing perceived violations by "
         "the company.</p>",
    full="<p>Whistleblowing is an important means by which ethical and legal violations are "
         "reported and policed. It reflects personal integrity. Since it can cost the "
         "whistleblower dearly, laws protect it and listed US firms must offer anonymous "
         "reporting channels.</p><p><b>Remember:</b> deliberate exposure from inside is "
         "whistleblowing.</p>",
)

# --- situational factors ---
janei(
    "eti-vj18", tema="etikk",
    q="<p>Is bureaucracy a context-related situational factor in ethical decision-making?</p>",
    ja=True,
    felle="<p>Bureaucracy belongs to the setting in which the decision is made, which makes it "
          "context-related.</p>",
    kort="<p><b>Yes.</b> Bureaucracy is a context-related situational factor.</p>",
    full="<p>Situational factors split into issue-related (moral intensity, moral framing) and "
         "context-related (rewards, authority, bureaucracy, work roles, organisational culture, "
         "national context). In a bureaucracy, standard procedures can let employees shy away "
         "from making moral decisions themselves. The evidence for bureaucracy is thinner than "
         "for rewards, authority and culture.</p>"
         "<p><b>Remember:</b> the setting is context-related.</p>",
    hjelp=hjelp3("Topic: the two kinds of situational factor.",
                 "Issue-related factors belong to the problem; context-related factors to the "
                 "setting.",
                 "<p>Ask whether bureaucracy belongs to the problem or the setting.</p>"),
)

statisk(
    "eti-vk19", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: context-related situational factors.",
        "Context-related factors belong to the setting: rewards, authority, bureaucracy, work "
        "roles, organisational culture and national context. Issue-related factors belong to "
        "the problem.",
        "<p>Ask which option belongs to the problem itself.</p>",
    ),
    q="<p>Which of these is not a context-related situational factor?</p>",
    alternativer=[
        R("Moral framing"),
        F("Rewards", "Rewards come from the setting: context-related."),
        F("Authority", "Pressure from superiors is part of the setting: context-related."),
        F("Work roles", "A person's role in the organisation is context-related."),
    ],
    kort="<p><b>Moral framing.</b> Framing belongs to the issue: it is issue-related.</p>",
    full="<p>Issue-related situational factors are moral intensity and moral framing. "
         "Context-related factors are rewards, authority, bureaucracy, work roles, "
         "organisational culture and national context. The evidence is strongest for rewards, "
         "authority and organisational culture.</p>"
         "<p><b>Remember:</b> intensity and framing are issue-related.</p>",
)

statisk(
    "eti-vk20", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: recognising a situational factor in a short case.",
        "Context-related factors include rewards, authority, bureaucracy, work roles, "
        "organisational culture and national context.",
        "<p>Ask what pushes the employee to sign.</p>",
    ),
    q="<p>An employee signs a doubtful report because his manager ordered it and he fears for "
      "his job. Which factor is at work?</p>",
    alternativer=[
        R("Authority"),
        F("Moral framing", "Nothing in the case is about how the issue is worded."),
        F("Locus of control", "Locus of control is an individual belief, not pressure from a "
                              "superior."),
        F("Moral imagination", "Moral imagination is foreseeing the consequences of "
                               "decisions."),
    ],
    kort="<p><b>Authority.</b> Pressure from superiors is a context-related situational "
         "factor.</p>",
    full="<p>Authority, from immediate superiors and top management, is one of the "
         "context-related factors with the strongest evidence, together with rewards and "
         "organisational culture. An employee who obeys to keep his job is shaped by the "
         "setting, not only by his own values.</p>"
         "<p><b>Remember:</b> a boss's order is authority.</p>",
)

# --- moral intensity ---
janei(
    "eti-vj19", tema="etikk",
    q="<p>Is temporal immediacy about how widely people agree that an act is wrong?</p>",
    ja=False,
    felle="<p>Agreement about wrongness is social consensus. Temporal immediacy is about "
          "time.</p>",
    kort="<p><b>No.</b> Temporal immediacy is how soon the consequences will happen.</p>",
    full="<p>Jones (1991) lists six moral intensity factors: magnitude of consequences, social "
         "consensus, probability of effect, temporal immediacy, proximity and concentration of "
         "effect. Harm in one month weighs more than harm in twenty years: that is temporal "
         "immediacy. Agreement that something is wrong is social consensus.</p>"
         "<p><b>Remember:</b> immediacy is about when.</p>",
    hjelp=hjelp3("Topic: the six moral intensity factors.",
                 "Each factor asks one question about the issue: how big, how agreed, how "
                 "likely, how soon, how close, how concentrated.",
                 "<p>Ask which question temporal immediacy asks.</p>"),
)

statisk(
    "eti-vk21", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: naming a moral intensity factor.",
        "Jones' six factors ask how big, how agreed, how likely, how soon, how close and how "
        "concentrated the effects are.",
        "<p>Match the stem's question to one factor.</p>",
    ),
    q="<p>Which moral intensity factor asks how close those affected are to the decision "
      "maker?</p>",
    alternativer=[
        R("Proximity"),
        F("Temporal immediacy", "Temporal immediacy is how soon the effects come."),
        F("Concentration of effect", "Concentration is whether the harm falls on few or many."),
        F("Social consensus", "Social consensus is how widely people agree it is wrong."),
    ],
    kort="<p><b>Proximity.</b> Harm to people nearby feels more intense than harm far away.</p>",
    full="<p>Proximity: people in Bergen may care less about harm in Oslo and the other way "
         "round. Together with magnitude, consensus, probability, immediacy and concentration, "
         "it sets how intense a moral issue is and so how likely it is to be recognised.</p>"
         "<p><b>Remember:</b> closeness is proximity.</p>",
)

statisk(
    "eti-vk22", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: naming a moral intensity factor in a short case.",
        "Jones' six factors ask how big, how agreed, how likely, how soon, how close and how "
        "concentrated the harm is.",
        "<p>Ask which feature of the harm the manager points to.</p>",
    ),
    q="<p>A manager dismisses a design flaw because it causes harm in very few cases. Which "
      "moral intensity factor is low?</p>",
    alternativer=[
        R("Probability of effect"),
        F("Magnitude of consequences", "Magnitude is how much harm, not how likely it is."),
        F("Temporal immediacy", "Immediacy is how soon the harm comes."),
        F("Proximity", "Proximity is how close those affected are."),
    ],
    kort="<p><b>Probability of effect.</b> A low chance of harm makes the issue feel less "
         "intense.</p>",
    full="<p>Probability of effect asks how likely the harm is. A car maker using a cheaper "
         "design that raises the chance of fatal accidents by a little may treat it lightly, "
         "although the magnitude, death, is extreme. That is why one factor alone can hide a "
         "serious moral issue.</p><p><b>Remember:</b> how likely is probability of "
         "effect.</p>",
)

statisk(
    "eti-vd09", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: moral intensity applied to climate harm.",
        "Low immediacy, low proximity and low concentration make an issue less intense. Less "
        "intense issues are less likely to be recognised as moral.",
        "<p>Score the firm's emissions on those factors.</p>",
    ),
    q="<p>A firm's emissions will harm people far away, mostly decades from now and the harm "
      "is spread thinly over millions. What follows for the issue's moral intensity?</p>",
    alternativer=[
        R("It is low, so the issue may go unrecognised"),
        F("It is high, because the total harm is large", "Magnitude is one factor, but "
                                                         "immediacy, proximity and "
                                                         "concentration all point low."),
        F("It does not apply to environmental issues", "Moral intensity applies to any "
                                                       "issue."),
        F("It depends on social consensus alone", "Social consensus is one of six factors."),
    ],
    kort="<p><b>Low intensity.</b> Distant, delayed and diffuse harm makes the issue less likely "
         "to be recognised as moral.</p>",
    full="<p>Climate harm from one firm scores low on temporal immediacy (decades away), "
         "proximity (distant people) and concentration of effect (spread over millions). Low "
         "intensity means the first stage of the four-stage model, recognising the moral "
         "issue, is less likely. It helps explain why externalities persist.</p>"
         "<p><b>Remember:</b> far, late and thin means low intensity.</p>",
)

# --- moral framing and muteness ---
janei(
    "eti-vj20", tema="etikk",
    q="<p>Does using moral language make moral thinking less likely?</p>",
    ja=False,
    felle="<p>The direction is reversed: moral language tends to trigger moral thinking.</p>",
    kort="<p><b>No.</b> Moral language is likely to trigger moral thinking.</p>",
    full="<p>Moral framing: the same dilemma can be perceived very differently depending on how "
         "it is framed and language is an important part of it. Using moral words makes "
         "people more likely to think morally. Managers who avoid such words show moral "
         "muteness.</p><p><b>Remember:</b> moral words trigger moral thinking.</p>",
    hjelp=hjelp3("Topic: language in moral framing.",
                 "Framing changes how an issue is perceived. Ask what moral words do to the "
                 "listener.",
                 "<p>Decide the direction of the effect.</p>"),
)

statisk(
    "eti-vk23", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: recognising a situational factor from the wording of an issue.",
        "The same act can be described in neutral or moral terms, which changes how people "
        "perceive it.",
        "<p>Ask what differs between the two managers.</p>",
    ),
    q="<p>One manager calls a scheme “tax optimisation”; another calls the same scheme “dodging "
      "tax”. This difference illustrates:</p>",
    alternativer=[
        R("Moral framing"),
        F("Moral imagination", "Moral imagination is foreseeing the consequences of decisions, "
                               "not how they are worded."),
        F("Locus of control", "Locus of control is a belief about who controls events."),
        F("Social consensus", "Social consensus is how widely people agree an act is wrong."),
    ],
    kort="<p><b>Moral framing.</b> The words chosen change whether the act is seen as a moral "
         "issue.</p>",
    full="<p>Moral framing is an issue-related situational factor: the same dilemma is "
         "perceived differently depending on how it is framed. “Dodging tax” uses moral "
         "language and invites moral thinking; “tax optimisation” sounds technical. Avoiding "
         "moral language altogether is moral muteness.</p>"
         "<p><b>Remember:</b> same act, different words: framing.</p>",
)

statisk(
    "eti-vk24", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: where moral framing sits in the framework.",
        "Factors are either individual (the person) or situational. Situational factors are "
        "either issue-related (the problem) or context-related (the setting).",
        "<p>Ask what framing describes: the person, the problem or the setting.</p>",
    ),
    q="<p>Moral framing is which kind of factor in ethical decision-making?</p>",
    alternativer=[
        R("Issue-related situational factor"),
        F("Context-related situational factor", "Context-related factors are the setting, such "
                                                "as rewards and culture."),
        F("Individual factor", "Individual factors belong to the person, such as personal "
                               "values."),
        F("Normative theory", "Normative theories say what is right. Framing is part of a "
                              "descriptive model."),
    ],
    kort="<p><b>Issue-related situational factor.</b> It belongs to the issue, like moral "
         "intensity.</p>",
    full="<p>Situational factors split into issue-related (moral intensity and moral framing) "
         "and context-related (rewards, authority, bureaucracy, work roles, organisational "
         "culture, national context). Individual factors are traits of the person.</p>"
         "<p><b>Remember:</b> framing and intensity belong to the issue.</p>",
)

statisk(
    "eti-vd10", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: the consequence of moral muteness.",
        "Managers may avoid moral talk because they fear for harmony, efficiency and their "
        "image. Link this to the first stage of the four-stage model.",
        "<p>Ask what happens to issues nobody calls moral.</p>",
    ),
    q="<p>Managers in a firm avoid calling problems “ethical” in meetings, fearing it will "
      "upset harmony and make them look weak. What is one likely result?</p>",
    alternativer=[
        R("Moral issues are less likely to be recognised"),
        F("Moral intensity of the issues rises", "Intensity is a property of the issue itself, "
                                                 "not of how often it is discussed."),
        F("Whistleblowing becomes unnecessary", "Silence inside the firm makes whistleblowing "
                                                "more needed, not less."),
        F("The firm moves to SF 3.0", "SF 3.0 is an investment objective, unrelated to "
                                      "meeting language."),
    ],
    kort="<p><b>Moral issues are less likely to be recognised.</b> Without moral language, "
         "moral thinking is less likely to start.</p>",
    full="<p>Moral muteness (Bird and Waters, 1989) is managers avoiding moral talk because "
         "they see it as a threat to harmony, efficiency and their image of power and "
         "effectiveness. Since moral language triggers moral thinking, muteness makes the first "
         "stage, recognising the moral issue, less likely.</p>"
         "<p><b>Remember:</b> silence hides moral issues.</p>",
)

# --- rationalisation tactics ---
janei(
    "eti-vj21", tema="etikk",
    q="<p>Is “Others are far worse than we are” an example of denial of victim?</p>",
    ja=False,
    felle="<p>Comparing oneself with worse offenders is social weighting. Denial of victim says "
          "the victim deserved it.</p>",
    kort="<p><b>No.</b> It is social weighting: “who are you to judge, others are worse”.</p>",
    full="<p>The six tactics: denial of responsibility (I had no choice), denial of injury "
         "(nobody was hurt), denial of victim (they deserved it or chose it), social weighting "
         "(others are worse), appeal to higher loyalties (I did it for the team) and metaphor "
         "of the ledger (I have earned it).</p>"
         "<p><b>Remember:</b> comparing with worse rivals is social weighting.</p>",
    hjelp=hjelp3("Topic: telling rationalisation tactics apart.",
                 "Each tactic redescribes the act in its own way: no choice, no harm, no "
                 "victim, others are worse, higher loyalty, earned credit.",
                 "<p>Ask what the quote shifts attention to.</p>"),
)

statisk(
    "eti-vk25", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: naming a rationalisation tactic from a quote.",
        "The tactics deny responsibility, injury or the victim, compare with others, appeal to "
        "a higher loyalty or claim earned credit.",
        "<p>Ask whom the speaker blames for the harm.</p>",
    ),
    q="<p>“They knew the risks when they signed the contract.” Which rationalisation tactic is "
      "this?</p>",
    alternativer=[
        R("Denial of victim"),
        F("Denial of injury", "Denial of injury says nobody was really harmed. Here harm is "
                              "admitted."),
        F("Denial of responsibility", "Denial of responsibility says “I had no choice”."),
        F("Social weighting", "Social weighting says others are worse."),
    ],
    kort="<p><b>Denial of victim.</b> The harmed party chose to take part, so they are not a "
         "real victim.</p>",
    full="<p>Denial of victim: “they deserved it” or “they chose to participate”. It admits "
         "harm but says the victim has no claim. Denial of injury denies the harm; denial of "
         "responsibility shifts the cause to circumstances or superiors.</p>"
         "<p><b>Remember:</b> they chose it: denial of victim.</p>",
)

statisk(
    "eti-vk26", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: naming a rationalisation tactic from a quote.",
        "The tactics deny responsibility, injury or the victim, compare with others, appeal to "
        "a higher loyalty or claim earned credit.",
        "<p>Ask what the speaker says about his own freedom to act.</p>",
    ),
    q="<p>“I had no real choice; head office set the targets.” Which rationalisation tactic is "
      "this?</p>",
    alternativer=[
        R("Denial of responsibility"),
        F("Appeal to higher loyalties", "Appeal to higher loyalties says “I did it for the team "
                                        "or my boss”."),
        F("Metaphor of the ledger", "The ledger says “I have earned this”."),
        F("Denial of injury", "Denial of injury says nobody was hurt."),
    ],
    kort="<p><b>Denial of responsibility.</b> The speaker says his arm was twisted, so the act "
         "is not his fault.</p>",
    full="<p>Denial of responsibility shifts the cause to circumstances or superiors: “what can "
         "I do, I am just an employee”. It is one of six tactics that redescribe an act so it "
         "no longer looks wrong. Learning them helps you spot them, not use them.</p>"
         "<p><b>Remember:</b> no choice: denial of responsibility.</p>",
)

statisk(
    "eti-vk27", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: what rationalisation tactics do.",
        "The tactics, such as denial of injury or the metaphor of the ledger, are told after "
        "or during a questionable act.",
        "<p>Ask what the speaker gains from them.</p>",
    ),
    q="<p>Rationalisation tactics are best described as ways to:</p>",
    alternativer=[
        R("Redescribe an act so it no longer looks wrong"),
        F("Measure the moral intensity of an issue", "Moral intensity is measured by six "
                                                     "factors, not by excuses."),
        F("Report misconduct through anonymous channels", "Anonymous reporting is "
                                                          "whistleblowing."),
        F("Resolve conflicts through open argument", "Open argument is discourse ethics."),
    ],
    kort="<p><b>Redescribe an act so it no longer looks wrong.</b> They neutralise the moral "
         "content of the act.</p>",
    full="<p>Rationalisation tactics belong to moral framing: denial of responsibility, denial "
         "of injury, denial of victim, social weighting, appeal to higher loyalties and "
         "metaphor of the ledger. Each reframes the act so the speaker can live with it.</p>"
         "<p><b>Remember:</b> rationalisation reframes wrong as acceptable.</p>",
)

# --- Bénabou and Tirole (2010) ---
janei(
    "eti-vj22", tema="etikk",
    q="<p>Is Bénabou and Tirole's win-win view of CSR consistent with long-run value "
      "maximisation?</p>",
    ja=True,
    felle="<p>Under win-win, CSR pays for itself, so there is no tension with value.</p>",
    kort="<p><b>Yes.</b> Win-win sees CSR as long-run value maximisation: doing well by doing "
         "good.</p>",
    full="<p>Bénabou and Tirole (2010) give three economic views of CSR. Win-win: CSR pays for "
         "itself through reputation, employee retention and lower risk, so there is no ethical "
         "tension. Delegated philanthropy: stakeholders use the firm for their prosocial "
         "preferences. Insider-initiated philanthropy: managers spend others' money on their "
         "own values.</p><p><b>Remember:</b> win-win is just smart business.</p>",
    hjelp=hjelp3("Topic: the win-win view of CSR.",
                 "The three views differ in who wants the CSR and whether it costs the "
                 "owners.",
                 "<p>Ask whether win-win CSR costs shareholders anything in the long run.</p>"),
)

statisk(
    "eti-vk28", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: the three economic views of CSR.",
        "One view sees no ethical tension at all; one sees the firm as an agent for "
        "stakeholders; one sees an agency problem.",
        "<p>Ask which view needs no one's values to justify CSR.</p>",
    ),
    q="<p>Which view of CSR sees no ethical tension, because CSR pays for itself?</p>",
    alternativer=[
        R("Win-win"),
        F("Delegated philanthropy", "Delegated philanthropy rests on stakeholders' prosocial "
                                    "preferences."),
        F("Insider-initiated philanthropy", "Here managers spend others' money on their own "
                                            "values."),
        F("Ethical egoism", "Ethical egoism is a normative theory, not one of the three "
                            "views."),
    ],
    kort="<p><b>Win-win.</b> Doing well by doing good: reputation, retention and lower risk "
         "repay the cost.</p>",
    full="<p>Win-win matches the value motive: CSR is long-run value maximisation. Delegated "
         "philanthropy matches the values motive: the firm acts for stakeholders' prosocial "
         "preferences. Insider-initiated philanthropy is an agency problem, not an ethical "
         "achievement.</p><p><b>Remember:</b> CSR that pays is win-win.</p>",
)

statisk(
    "eti-vk29", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: what insider-initiated corporate philanthropy really is.",
        "In this view, managers use the firm's money for causes they care about personally. "
        "Link it to a finance problem between owners and managers.",
        "<p>Ask whose money is spent and on whose values.</p>",
    ),
    q="<p>Bénabou and Tirole see insider-initiated corporate philanthropy as:</p>",
    alternativer=[
        R("An agency problem"),
        F("An ethical achievement", "They stress the opposite: it is not an ethical "
                                    "achievement."),
        F("Long-run value maximisation", "Value maximisation is the win-win view."),
        F("Stakeholders acting through the firm", "That is delegated philanthropy."),
    ],
    kort="<p><b>An agency problem.</b> Management spends other people's money on its own "
         "values.</p>",
    full="<p>Insider-initiated corporate philanthropy is management's own values driving CSR, "
         "paid for by shareholders. A CEO with a disabled child who has the firm fund charities "
         "for disabled children is the example. It links back to the principal-agent "
         "problem.</p><p><b>Remember:</b> managers' values, owners' money: agency "
         "problem.</p>",
)

statisk(
    "eti-vd11", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: placing a CSR decision among Bénabou and Tirole's three views.",
        "Ask who wants the CSR and whether it pays for itself. If it raises long-run value, no "
        "one's values are needed to justify it.",
        "<p>Check what the case says about profits.</p>",
    ),
    q="<p>A retailer trains its staff in sustainable sourcing. Staff turnover falls and the "
      "brand improves enough to raise long-run profits. In Bénabou and Tirole's terms, this "
      "is:</p>",
    alternativer=[
        R("Win-win CSR"),
        F("Delegated philanthropy", "No stakeholder asked the firm to act for them. The "
                                    "programme pays for itself."),
        F("Insider-initiated philanthropy", "Nothing suggests managers spend owners' money on "
                                            "their own values."),
        F("Moral hazard", "Moral hazard is one party taking risks borne by another."),
    ],
    kort="<p><b>Win-win CSR.</b> Doing well by doing good: retention and reputation repay the "
         "cost.</p>",
    full="<p>Under win-win, CSR pays for itself through reputation, employee retention and "
         "lower risk, so the firm is just maximising long-run value. The same programme would "
         "be delegated philanthropy if customers wanted it at a cost and insider-initiated if "
         "only the CEO wanted it.</p><p><b>Remember:</b> it pays: win-win.</p>",
)

# --- Telenor in Myanmar ---
janei(
    "eti-vj23", tema="etikk",
    q="<p>Did Telenor sell its Myanmar business before the military coup?</p>",
    ja=False,
    felle="<p>The coup came first, in February 2021. The sale followed in August 2021.</p>",
    kort="<p><b>No.</b> The coup was in February 2021; Telenor announced the sale in August "
         "2021.</p>",
    full="<p>Telenor launched in Myanmar in 2013 and 2014 with a mission to help build society. "
         "After the February 2021 coup it faced surveillance pressure and an ethical conflict. "
         "In August 2021 it said it could no longer operate by its values and international "
         "laws and sold to a company closely linked to the junta.</p>"
         "<p><b>Remember:</b> coup first, sale after.</p>",
    hjelp=hjelp3("Topic: the Telenor timeline.",
                 "The case runs from entry, to a political shock, to exit.",
                 "<p>Put the coup and the sale in order.</p>"),
)

statisk(
    "eti-vk30", tema="etikk", type="begrep",
    hjelp=hjelp3(
        "Topic: Myanmar before Telenor entered.",
        "Telenor launched in Myanmar in 2013 and 2014. By 2021 the whole population had access "
        "to mobile telephony.",
        "<p>Recall how widespread phones were before the launch.</p>",
    ),
    q="<p>Before Telenor entered Myanmar, how many people there had a mobile phone?</p>",
    alternativer=[
        R("Fewer than one in ten"),
        F("About half", "Far fewer had phones. The share was very low."),
        F("About three in four", "Mobile phones were rare before the launch."),
        F("Nearly everyone", "Near-full access came by 2021, after Telenor's expansion."),
    ],
    kort="<p><b>Fewer than one in ten.</b> In 2012 under 10% had a phone; by 2021 the whole "
         "population had access.</p>",
    full="<p>Telenor's mission on entering was to help build society and mobile access rose "
         "from under one in ten to the whole population. That is why leaving was hard: staying "
         "kept a network many relied on, while leaving handed it and its user data to a "
         "junta-linked buyer.</p><p><b>Remember:</b> from under 10% to everyone.</p>",
)

statisk(
    "eti-vd12", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "Topic: applying a normative theory to the Telenor case.",
        "Ask whether the reasoning weighs total benefits and harms, tests a universal rule, or "
        "starts from relationships.",
        "<p>Match the board's method to a theory.</p>",
    ),
    q="<p>After the coup, a Telenor board member adds up the welfare of the millions who rely on "
      "the network and sets it against the harm from surveillance. Which theory is she "
      "applying?</p>",
    alternativer=[
        R("Utilitarianism"),
        F("Ethics of duty", "Ethics of duty tests the principle behind an act, not totals."),
        F("Ethics of care", "Ethics of care starts from significant relationships."),
        F("Ethical egoism", "She weighs the welfare of everyone affected, not her own."),
    ],
    kort="<p><b>Utilitarianism.</b> She compares total welfare across everyone affected.</p>",
    full="<p>A utilitarian compares total welfare: staying keeps a network many rely on but may "
         "mean serving surveillance; leaving ends Telenor's role but hands the network and its "
         "data to the junta's side. A rights view would centre on users' privacy and safety, "
         "an ethics of care view on what Telenor owes local staff and customers.</p>"
         "<p><b>Remember:</b> adding up everyone's welfare is utilitarianism.</p>",
)
