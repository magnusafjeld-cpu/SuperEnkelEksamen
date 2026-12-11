# -*- coding: utf-8 -*-
"""Flyt FIE459, skribent 3: nye formuleringer av begrepene i governance (forelesning 5)
   og forretningsmodell (forelesning 6). Ja/nei (-vjNN), korte flervalg (-vkNN) og
   del III-stil (-vdNN). Begrepet hvert spørsmål tester står i _begrep_var3.json.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 9."""
from trening_lib import *  # noqa: F401,F403

# ============================================================ GOVERNANCE (forelesning 5)

# ---------------------------------------------------------------- principal-agent problem

statisk(
    "gov-vk01", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the role of the principal in a principal-agent relationship.",
        "One party hands authority to another party, who then acts for the first party. Corporate governance issues arise from this separation of ownership and control.",
        "<p>Ask which party gives authority away and which party receives it.</p>",
    ),
    q="<p>In a principal-agent relationship, the principal:</p>",
    alternativer=[
        R("Delegates authority to act on her behalf"),
        F("Runs the company's operations from day to day", "Running the firm is what the agent (the manager) does with the authority."),
        F("Monitors the firm on behalf of regulators", "Regulators are outside the relationship. The principal is the owner."),
        F("Bears none of the costs of delegating", "Agency costs fall on the principal, who must make sure the agent acts in her interest."),
    ],
    kort="<p><b>Delegates authority to act on her behalf.</b> The owner is the principal and the manager is the agent.</p>",
    full="<p>In a principal-agent relationship the principal delegates authority to another party, the agent, to act on her behalf. In a corporation the owners (shareholders) are the principals and the managers are the agents. Because the agent may not act in the principal's interest, the principal incurs agency costs to keep the agent in line. The usual mistake is to mix up who delegates and who acts.</p>"
         "<p><b>Remember:</b> the principal delegates, the agent acts.</p>",
)

statisk(
    "gov-vk02", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about why the principal-agent problem arises in the first place.",
        "Three reasons are given: one about information and expertise, one about what the agent can do after the contract is signed and one about watching the agent.",
        "<p>Check each alternative against the three reasons and keep the one that would make the problem disappear.</p>",
    ),
    q="<p>Which of these does not help explain why the principal-agent problem arises?</p>",
    alternativer=[
        R("Principal and agent want the same outcomes"),
        F("The agent has superior information and expertise", "This is one of the three reasons. It may be why the principal hired the agent."),
        F("The agent chooses behaviour after the contract", "This is one of the three reasons. The agent can often conceal the outcome."),
        F("The agent is costly to monitor", "This is one of the three reasons. The agent cannot be monitored efficiently or costlessly."),
    ],
    kort="<p><b>Principal and agent want the same outcomes.</b> With aligned goals there is no conflict to manage. The problem comes from misaligned interests plus information, timing and monitoring gaps.</p>",
    full="<p>The principal-agent problem arises because the agent often has superior information and expertise, can choose behaviour after the contract is established (and often conceal the outcome) and cannot be monitored efficiently or costlessly. All three only matter because the interests of principal and agent may be misaligned. If they wanted the same outcomes, the information gap would do no harm. That is why the fix is to align interests.</p>"
         "<p><b>Remember:</b> misaligned interests plus information, timing and monitoring gaps.</p>",
)

statisk(
    "gov-vk03", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about what solves the principal-agent problem between shareholders and managers.",
        "The problem exists because the two parties have misaligned interests. The standard tools pay managers in a way that ties their wealth to what shareholders care about.",
        "<p>Separate the cause of the problem from its remedy.</p>",
    ),
    q="<p>The standard remedy for the principal-agent problem between shareholders and managers is to:</p>",
    alternativer=[
        R("Align managers' interests with theirs"),
        F("Separate ownership from control", "The separation of ownership and control is the cause of the problem, not the remedy."),
        F("Pay managers a fixed salary", "A fixed salary paid whatever the results gives little reason to exert effort."),
        F("Give founders extra voting rights per share", "Dual-class shares weaken the rights of ordinary shareholders. Good practice is to avoid them."),
    ],
    kort="<p><b>Align managers' interests with theirs.</b> For example by giving stocks or options, or by conditioning pay on EBIT.</p>",
    full="<p>The principal-agent problem exists because owners hand control to managers whose interests may differ from theirs. The remedy is to align the interests, most often by paying the CEO in stocks or options so that she gains when shareholders gain. An alternative is to condition compensation on a measure such as EBIT. A fixed salary does the opposite: the CEO is paid whatever she does.</p>"
         "<p><b>Remember:</b> the cause is separation, the cure is alignment.</p>",
)

janei(
    "gov-vj01", tema="governance",
    q="<p>Can the agent's superior expertise, often the very reason she was hired, also be a source of the principal-agent problem?</p>",
    ja=True,
    felle="<p>Superior information and expertise is the first reason the problem arises. The skill that makes the agent useful also lets her act against the principal unnoticed.</p>",
    kort="<p><b>Yes.</b> The agent often has superior information and expertise, which may be why the principal employs her. That gap is one cause of the problem.</p>",
    full="<p>The principal hires an agent because the agent knows more, for example a professional manager. But the same information advantage means the principal cannot easily judge whether the agent acts in her interest. Together with hidden behaviour after the contract and costly monitoring, it explains why the principal-agent problem arises.</p>"
         "<p><b>Remember:</b> the agent's expertise is both the reason to hire her and part of the problem.</p>",
    hjelp=hjelp3(
        "The question is about the reasons the principal-agent problem arises.",
        "One reason concerns information and expertise, one the agent's behaviour after the contract and one the cost of monitoring.",
        "<p>Ask whether more knowledge on the agent's side helps or hurts the principal.</p>",
    ),
)

janei(
    "gov-vj02", tema="governance",
    q="<p>Does the principal-agent problem arise mainly because owners know more about the firm than the managers they hire?</p>",
    ja=False,
    felle="<p>The information gap runs the other way. The agent often has superior information and expertise.</p>",
    kort="<p><b>No.</b> It is the agent (the manager) who often has superior information and expertise, not the owner.</p>",
    full="<p>The principal-agent problem arises because the agent often has superior information and expertise, can choose behaviour after the contract is signed and cannot be monitored efficiently or costlessly. The owners are the principals. If they knew more than their managers, they could easily check them and the problem would be small. The question turns the direction of the information gap around.</p>"
         "<p><b>Remember:</b> the agent knows more than the principal.</p>",
    hjelp=hjelp3(
        "The question is about which side of the principal-agent relationship has the information advantage.",
        "The principal delegates authority to an agent, often because the agent has expertise the principal lacks.",
        "<p>Check who is the principal, who is the agent and who knows more.</p>",
    ),
)

statisk(
    "gov-vd01", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a delegation of authority. Identify the roles in the principal-agent relationship.",
        "The principal delegates authority to another party to act on her behalf. The agent receives the authority and acts.",
        "<p>Ask who hands over the money and decisions and who acts on them.</p>",
    ),
    q="<p>A pension fund hires an asset manager to invest its savings on its behalf. The manager is paid a fixed fee whatever the results. In this relationship, the principal is:</p>",
    alternativer=[
        R("The pension fund"),
        F("The asset manager", "The asset manager receives authority and acts on someone else's behalf. That is the agent."),
        F("The companies the manager invests in", "The investee companies are not part of this delegation."),
        F("The financial supervisor", "A supervisor sets rules from outside. It does not delegate the investment decisions."),
    ],
    kort="<p><b>The pension fund.</b> It delegates authority over its savings to the asset manager, who is the agent.</p>",
    full="<p>The principal-agent framework applies wherever one party delegates authority to another. Here the pension fund delegates the investment of its savings to an asset manager, so the fund is the principal and the manager the agent. The fixed fee shows a misalignment: the manager earns the same whatever the results, so the fund may have to pay agency costs to monitor her or change her pay.</p>"
         "<p><b>Remember:</b> whoever delegates is the principal, whoever acts is the agent.</p>",
)

# ---------------------------------------------------------------- agency costs

janei(
    "gov-vj03", tema="governance",
    q="<p>Are the costs shareholders bear to monitor managers, such as paying for an audit committee, part of agency costs?</p>",
    ja=True,
    felle="<p>Monitoring is a way to make sure the agent acts in the principal's interest. Its cost is a textbook agency cost.</p>",
    kort="<p><b>Yes.</b> Agency costs are the costs principals incur to ensure their agents act in their interest. Monitoring managers is one of them.</p>",
    full="<p>Agency costs are the costs that principals (typically the owners) incur to ensure that their agents (the managers) make decisions in the owners' best interest. Because the agent cannot be monitored efficiently or costlessly, shareholders pay for boards, audit committees and regular reports. These outlays would not be needed if owners ran the firm themselves.</p>"
         "<p><b>Remember:</b> the cost of watching the agent is an agency cost.</p>",
    hjelp=hjelp3(
        "The question is about what counts as an agency cost.",
        "Agency costs are the costs that principals incur to make sure their agents act in the principals' interest.",
        "<p>Ask why shareholders pay for the audit committee and whom the cost falls on.</p>",
    ),
)

janei(
    "gov-vj04", tema="governance",
    q="<p>Does a firm run entirely by its single owner face large principal-agent agency costs?</p>",
    ja=False,
    felle="<p>Agency costs come from the separation of ownership and control. When the owner runs the firm herself, there is no one to delegate to.</p>",
    kort="<p><b>No.</b> With no separation of ownership and control there is no agent to monitor, so the principal-agent agency costs disappear.</p>",
    full="<p>Corporate governance issues arise from the separation of ownership and control. Agency costs are what owners pay to make sure the managers they hire act in their interest. A single owner who also runs the firm is both principal and agent. She bears the full cost of her own effort and perks, so there is no conflict to monitor. The problem grows when ownership and management are split.</p>"
         "<p><b>Remember:</b> no separation, no principal-agent agency cost.</p>",
    hjelp=hjelp3(
        "The question is about where agency costs come from.",
        "Agency costs arise when owners delegate control to managers whose interests may differ from theirs.",
        "<p>Ask whether there is any delegation when the owner manages the firm herself.</p>",
    ),
)

statisk(
    "gov-vk04", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question asks under which condition agency costs between owners and managers are smallest.",
        "Agency costs are the costs owners incur to make managers act in the owners' interest. They grow with misaligned interests, information gaps and costly monitoring.",
        "<p>For each alternative, ask whether it would make the conflict bigger or smaller.</p>",
    ),
    q="<p>Agency costs between owners and managers are lowest when:</p>",
    alternativer=[
        R("Their interests are closely aligned"),
        F("Managers know far more than owners", "A larger information gap makes monitoring harder and agency costs higher."),
        F("Ownership and control are separated", "Separation is the source of agency costs, not what keeps them low."),
        F("Managers are paid a fixed salary", "A fixed salary does not tie the manager's reward to the owners' interest."),
    ],
    kort="<p><b>Their interests are closely aligned.</b> Then the manager wants what the owner wants and there is less to monitor.</p>",
    full="<p>Agency costs are what principals pay to ensure that agents act in their interest. If interests are aligned, for example because the CEO holds shares or options, she gains when the owners gain and less monitoring is needed. Information gaps, separation of ownership and control and fixed pay all push agency costs up. That is why governance practices aim to align interests.</p>"
         "<p><b>Remember:</b> aligned interests mean low agency costs.</p>",
)

# ---------------------------------------------------------------- adverse selection vs moral hazard

janei(
    "gov-vj05", tema="governance",
    q="<p>Is debt overhang an example of moral hazard rather than adverse selection?</p>",
    ja=True,
    felle="<p>Debt overhang happens after the debt has been taken on, when the firm changes its investment behaviour. Problems after the transaction are moral hazard.</p>",
    kort="<p><b>Yes.</b> Debt overhang and asset substitution are the two examples of moral hazard. Both arise after the transaction.</p>",
    full="<p>Moral hazard arises after a transaction, when a party alters its behaviour because others bear the cost of its risk-taking. Its two examples are debt overhang and asset substitution. In debt overhang a heavily indebted firm passes up good projects because much of the gain would go to creditors. Adverse selection arises before the transaction, as in Akerlof's lemons problem.</p>"
         "<p><b>Remember:</b> debt overhang and asset substitution = moral hazard.</p>",
    hjelp=hjelp3(
        "The question is about which agency problem debt overhang belongs to.",
        "Adverse selection arises before the transaction, moral hazard after it. Each has its own examples.",
        "<p>Ask whether debt overhang happens before or after the firm has borrowed.</p>",
    ),
)

janei(
    "gov-vj06", tema="governance",
    q="<p>Is a borrower who hides poor credit quality before getting a loan an example of moral hazard?</p>",
    ja=False,
    felle="<p>Hidden information before the contract is the mark of the other problem. Moral hazard is about changed behaviour after it.</p>",
    kort="<p><b>No.</b> Hiding quality before the loan is adverse selection. The borrowers most likely to produce bad outcomes are the keenest to seek loans.</p>",
    full="<p>Adverse selection occurs when asymmetric information is exploited before the transaction. The standard example: potential borrowers most likely to produce adverse outcomes are the ones most likely to seek loans. Moral hazard occurs after the transaction, when a party alters its behaviour because others bear its risk, as in debt overhang or asset substitution. Timing is the test.</p>"
         "<p><b>Remember:</b> hidden information before = adverse selection. Hidden action after = moral hazard.</p>",
    hjelp=hjelp3(
        "The question is about telling adverse selection from moral hazard.",
        "The two problems differ in timing: one arises before the transaction and one after it.",
        "<p>Ask when the borrower's hiding takes place relative to the loan.</p>",
    ),
)

statisk(
    "gov-vk05", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the effect of debt overhang, one of the two examples of moral hazard.",
        "In debt overhang a firm has so much debt that much of the return on a new project would go to its creditors.",
        "<p>Ask what shareholders would do about a good project if creditors take most of the gain.</p>",
    ),
    q="<p>Debt overhang can lead a highly indebted firm to:</p>",
    alternativer=[
        R("Pass up projects with positive NPV"),
        F("Switch to riskier projects than creditors expect", "Switching to riskier assets is asset substitution, the other example of moral hazard."),
        F("Hide its quality before borrowing", "Hiding quality before the loan is adverse selection."),
        F("Issue dual-class shares", "Dual-class shares concern voting rights, not the investment decision under heavy debt."),
    ],
    kort="<p><b>Pass up projects with positive NPV.</b> Much of the gain would go to creditors, so the firm underinvests.</p>",
    full="<p>Debt overhang is an example of moral hazard. When a firm's debt level is very high, most of the return from a new project with positive NPV would go to the creditors. Managers acting for shareholders then have little reason to undertake it, which leads to underinvestment. Asset substitution is the other example: shareholders of a levered firm switch to riskier projects, keeping the upside while creditors bear the downside.</p>"
         "<p><b>Remember:</b> debt overhang = underinvestment. Asset substitution = too much risk.</p>",
)

statisk(
    "gov-vd02", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a change in behaviour once a contract is in place. Decide which agency problem it is.",
        "One problem arises before a transaction from hidden information. The other arises after it, when a party alters its behaviour because others bear the cost of its risk-taking.",
        "<p>Check when the owner's behaviour changes and who bears the cost.</p>",
    ),
    q="<p>Once its fire insurance is in place, a factory owner stops paying for regular safety checks, since the insurer now bears most of any loss. This is:</p>",
    alternativer=[
        R("Moral hazard"),
        F("Adverse selection", "Adverse selection is about hidden information before the contract. Here behaviour changes after it."),
        F("Debt overhang", "Debt overhang is about a heavily indebted firm passing up good projects."),
        F("The lemons problem", "The lemons problem is the used-car example of adverse selection, before any sale."),
    ],
    kort="<p><b>Moral hazard.</b> After the transaction the owner takes more risk because the insurer bears the cost.</p>",
    full="<p>Moral hazard occurs after a transaction, when individuals alter their behaviour because their risk-taking is borne by others. The factory owner was careful before the insurance existed. Once the insurer carries most of the loss, the owner cuts safety spending. Adverse selection would be a risky owner hiding that risk before signing. Timing and changed behaviour are the clues.</p>"
         "<p><b>Remember:</b> changed behaviour after the contract = moral hazard.</p>",
)

# ---------------------------------------------------------------- lemons problem (Akerlof) (nytt begrep)

statisk(
    "gov-vk06", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about Akerlof's lemons problem in the market for used cars.",
        "Only sellers know the quality of each car. Buyers know only the mix of good and bad cars in the market.",
        "<p>Ask what price a rational buyer offers when she cannot tell a good car from a bad one.</p>",
    ),
    q="<p>In Akerlof's (1970) lemons problem, buyers who cannot judge a used car's quality are willing to pay:</p>",
    alternativer=[
        R("An average price"),
        F("The price of a top-quality car", "Buyers cannot tell which car is top quality, so they will not pay for one."),
        F("The seller's asking price", "Buyers know the seller has better information, so they do not just accept the asking price."),
        F("Nothing until a regulator inspects it", "There is no regulator in the model. The problem is the information gap between buyer and seller."),
    ],
    kort="<p><b>An average price.</b> The buyer pays for the expected quality of all cars that might be offered.</p>",
    full="<p>In the lemons problem only sellers know the quality of their cars. A rational buyer therefore offers the average value of the cars that may show up. Owners of good cars get less than their car is worth, so they withdraw, the average quality falls and the price falls with it. In the end the market may fail. It is the classic example of adverse selection: hidden information before the transaction.</p>"
         "<p><b>Remember:</b> lemons: buyers pay the average, good sellers leave.</p>",
)

statisk(
    "gov-vk07", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the consequence of the lemons problem for sellers of good used cars.",
        "Buyers cannot see quality, so the price reflects the whole mix of cars. A seller compares that price with what her own car is worth.",
        "<p>Ask whether the market price is above or below the value of a good car.</p>",
    ),
    q="<p>In the lemons problem, what happens to the owners of high-quality used cars?</p>",
    alternativer=[
        R("They withdraw from the market"),
        F("They sell at a premium", "Buyers cannot tell their cars apart from bad ones, so no premium is paid."),
        F("They buy insurance against defects", "Insurance is not part of the model."),
        F("They take more risk after selling", "Changed behaviour after a transaction is moral hazard, not the lemons problem."),
    ],
    kort="<p><b>They withdraw from the market.</b> The price buyers offer is below what a good car is worth.</p>",
    full="<p>Since buyers cannot judge quality, the price reflects the average car. Owners of good cars would sell below value, so they keep their cars. The cars left are worse on average, buyers lower their offer again and the next tier of sellers leaves too. The market can unravel until it fails. This is how adverse selection destroys a market that looks as if it could work.</p>"
         "<p><b>Remember:</b> good cars leave, the market unravels.</p>",
)

statisk(
    "gov-vk08", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question asks for the root cause of the lemons problem.",
        "The lemons problem is an example of one of the two principal-agent problems. Those problems differ in timing and in whether information or action is hidden.",
        "<p>Ask what the buyer lacks at the moment of the sale.</p>",
    ),
    q="<p>The lemons problem arises from:</p>",
    alternativer=[
        R("Hidden information about quality"),
        F("Changes in behaviour after a contract", "Changed behaviour after a contract is moral hazard."),
        F("High debt in the selling firm", "High debt leads to debt overhang, an example of moral hazard."),
        F("Lobbying by incumbent dealers", "Lobbying by incumbents is a force that maintains the status quo, not the cause of the lemons problem."),
    ],
    kort="<p><b>Hidden information about quality.</b> Before the sale, sellers know quality and buyers do not.</p>",
    full="<p>Adverse selection occurs when asymmetric information is exploited before a transaction. In Akerlof's (1970) lemons problem the sellers know which cars are good and the buyers do not. Moral hazard is the other principal-agent problem: a party changes its behaviour after the contract because others bear the risk. The lemons problem is about hidden information, not hidden action.</p>"
         "<p><b>Remember:</b> lemons = hidden information before the sale.</p>",
)

janei(
    "gov-vj07", tema="governance",
    q="<p>Is Akerlof's lemons problem an example of adverse selection?</p>",
    ja=True,
    felle="<p>The lemons problem arises before any sale, from hidden information about quality. That is the mark of adverse selection.</p>",
    kort="<p><b>Yes.</b> The lemons problem (Akerlof, 1970) is the standard illustration of adverse selection.</p>",
    full="<p>The principal-agent problem is divided into adverse selection (before the transaction) and moral hazard (after it). The lemons problem is the textbook case of adverse selection: sellers know the quality of their used cars, buyers do not, so buyers offer an average price and good cars leave the market. The examples of moral hazard are debt overhang and asset substitution.</p>"
         "<p><b>Remember:</b> lemons = adverse selection.</p>",
    hjelp=hjelp3(
        "The question is about which agency problem the lemons problem illustrates.",
        "Adverse selection is about hidden information before a transaction. Moral hazard is about changed behaviour after it.",
        "<p>Ask whether the used-car problem arises before or after the sale.</p>",
    ),
)

janei(
    "gov-vj08", tema="governance",
    q="<p>In the lemons problem, does the buyer know more about a car's quality than the seller?</p>",
    ja=False,
    felle="<p>The information gap runs the other way. Only the seller knows the quality of the car.</p>",
    kort="<p><b>No.</b> The seller knows the quality and the buyer does not. That is why the buyer offers only an average price.</p>",
    full="<p>In Akerlof's (1970) second-hand car market only the sellers know the quality of the cars. Buyers know only the mix of good, mediocre and bad cars, so they offer the average value. Sellers of good cars refuse that price and withdraw. The market can fail. If buyers knew more than sellers, the problem would not arise in this form.</p>"
         "<p><b>Remember:</b> lemons: the seller knows, the buyer guesses.</p>",
    hjelp=hjelp3(
        "The question is about who has the information advantage in the lemons problem.",
        "The lemons problem is a case of asymmetric information in the market for used cars.",
        "<p>Ask who has driven the car and who is seeing it for the first time.</p>",
    ),
)

statisk(
    "gov-vd03", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a market where one side cannot tell good types from bad types. Find the problem it mirrors.",
        "When buyers cannot see quality, they offer an average price. The good types then find the deal unattractive and leave, so the remaining pool gets worse.",
        "<p>Ask which side has hidden information and when the problem arises.</p>",
    ),
    q="<p>A health insurer charges everyone the same premium. Mostly people who expect high medical bills sign up, while healthy people stay away. Which problem does this mirror?</p>",
    alternativer=[
        R("The lemons problem"),
        F("Moral hazard", "Moral hazard is about changed behaviour after the contract. Here the problem is who signs up in the first place."),
        F("Debt overhang", "Debt overhang is a heavily indebted firm passing up good projects."),
        F("Asset substitution", "Asset substitution is shareholders of a levered firm switching to riskier assets."),
    ],
    kort="<p><b>The lemons problem.</b> Hidden information before the contract drives the good risks out, as good cars leave the used-car market.</p>",
    full="<p>In the lemons problem buyers cannot judge quality, pay an average price and the owners of good cars withdraw. The insurer is in the buyer's position: it cannot tell healthy from unhealthy applicants, so it charges one price. Healthy people find that price too high and stay away, leaving the costly ones. This is adverse selection, before the transaction. Moral hazard would be insured people taking less care afterwards.</p>"
         "<p><b>Remember:</b> hidden information, average price, good types leave = lemons.</p>",
)

# ---------------------------------------------------------------- CEO-shareholder misaligned interests (nytt begrep)

statisk(
    "gov-vk09", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the ways in which a CEO's interests can differ from those of shareholders.",
        "Three sources of misaligned interests are given: effort is costly to the CEO, the CEO may use company resources for himself and the CEO may think shorter term than shareholders.",
        "<p>Find the alternative that is a shareholder tool rather than a source of conflict.</p>",
    ),
    q="<p>Which of these is not a source of misaligned interests between a CEO and shareholders?</p>",
    alternativer=[
        R("Shareholders' right to propose resolutions"),
        F("A private cost of exerting effort", "This is one of the three sources: effort costs the CEO, while the gain goes to shareholders."),
        F("Use of firm resources for personal benefit", "This is one of the three sources, for example private jets."),
        F("Short-termism in the CEO's choices", "This is one of the three sources: the CEO may be more short-termist than shareholders."),
    ],
    kort="<p><b>Shareholders' right to propose resolutions.</b> It is a shareholder right, a governance practice, not a source of conflict.</p>",
    full="<p>A CEO and shareholders may have misaligned interests in three ways. The CEO bears a private cost to exert effort. He may use company resources for personal benefit, such as private jets. He may be more short-termist than shareholders, for example to look good in the CEO job market during a fixed contract. The solution is to align interests, for example with stocks or options. The right to propose resolutions is a shareholder right.</p>"
         "<p><b>Remember:</b> effort, perks and short-termism.</p>",
)

statisk(
    "gov-vk10", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The scenario is an agency conflict between a CEO and shareholders. Name which of the three it is.",
        "The three conflicts: effort is privately costly to the CEO, the CEO may use company resources for himself and the CEO may be more short-termist than shareholders.",
        "<p>Ask who pays for the flight and who enjoys it.</p>",
    ),
    q="<p>A CEO flies the corporate jet to family holidays. Which conflict with shareholders does this show?</p>",
    alternativer=[
        R("Use of firm resources for personal benefit"),
        F("A private cost of exerting effort", "This conflict is about the CEO working too little, not about spending firm money on himself."),
        F("Short-termism in choosing the firm's projects", "Short-termism is favouring quick results over long-term value."),
        F("Adverse selection", "Adverse selection is hidden information before a contract, not a CEO's spending."),
    ],
    kort="<p><b>Use of firm resources for personal benefit.</b> Shareholders pay for the jet and the CEO enjoys it.</p>",
    full="<p>CEOs may have the incentive to use companies' resources for personal benefits, with private jets as the standard example. It is often easy for a CEO to argue that the jet is good for the firm and hard for shareholders to prove otherwise. The other two conflicts are the private cost of exerting effort and short-termism. All three call for aligning interests, for example with stock-based pay.</p>"
         "<p><b>Remember:</b> jets and holiday homes = private benefits from firm resources.</p>",
)

statisk(
    "gov-vk11", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question asks what follows when effort is costly to a CEO and her pay does not depend on results.",
        "Effort is a private cost for the CEO, while most of the gain from it goes to shareholders. Pay that does not depend on results gives no reward for the effort.",
        "<p>Compare what effort costs the CEO with what it earns her.</p>",
    ),
    q="<p>A CEO bears a private cost of exerting effort. On a fixed salary with no other incentives, she is likely to:</p>",
    alternativer=[
        R("Exert less effort than shareholders want"),
        F("Take on too much debt", "Too much debt is not what follows from costly effort. It belongs to capital structure."),
        F("Sell her shares in the firm", "She has no shares in this setup. Selling shares is exit, a shareholder tool."),
        F("Report results to shareholders more often", "Reporting costs effort. Nothing in her pay rewards it."),
    ],
    kort="<p><b>Exert less effort than shareholders want.</b> She bears the cost of the effort but is paid the same whatever she does.</p>",
    full="<p>If a CEO is paid a fixed amount every year regardless of how the firm does, working hard brings her a private cost and no private gain. She will tend to exert less effort than shareholders would like. Corporate governance exists partly to make sure that pay is not wasted. Linking pay to performance, through stocks, options or EBIT, gives her a reason to work for the owners.</p>"
         "<p><b>Remember:</b> fixed pay plus costly effort = too little effort.</p>",
)

janei(
    "gov-vj09", tema="governance",
    q="<p>Can conditioning part of a CEO's pay on EBIT help align her interests with those of shareholders?</p>",
    ja=True,
    felle="<p>EBIT-linked pay is named as an alternative to stocks and options for aligning interests.</p>",
    kort="<p><b>Yes.</b> Besides stocks and options, compensation can be conditioned on EBIT, so the CEO cares about operating performance.</p>",
    full="<p>The solution to misaligned interests between a CEO and shareholders is to align them. The most common way is to give the CEO stocks or options, so she gains when the share price rises. An alternative is to condition compensation on EBIT, so she also cares about operating performance. Both tie her reward to results that matter to the owners.</p>"
         "<p><b>Remember:</b> align interests with stocks, options or EBIT-linked pay.</p>",
    hjelp=hjelp3(
        "The question is about the tools that align a CEO's interests with shareholders'.",
        "The conflict comes from misaligned interests. The fix ties the CEO's pay to results shareholders care about.",
        "<p>Ask whether EBIT-linked pay rewards the CEO for results shareholders value.</p>",
    ),
)

janei(
    "gov-vj10", tema="governance",
    q="<p>Do CEOs on fixed-term contracts tend to care more about the firm's value after they leave than shareholders do?</p>",
    ja=False,
    felle="<p>The concern runs the other way. A CEO on a fixed contract may care most about results during her tenure.</p>",
    kort="<p><b>No.</b> CEOs may be more short-termist than shareholders. A fixed contract makes results during the tenure matter most to them.</p>",
    full="<p>One source of misaligned interests is that CEOs may be more short-termist than shareholders. A CEO on a five-year contract wants strong results during those five years to signal quality to the CEO job market. She may choose projects that pay off quickly but hurt the firm later. Long-term shareholders lose. That is why Schoenmaker and Schramade suggest paying executives in shares they must hold after they leave.</p>"
         "<p><b>Remember:</b> the CEO's horizon is often shorter than the long-term owner's.</p>",
    hjelp=hjelp3(
        "The question is about the time horizon of CEOs compared with shareholders.",
        "One of the three sources of conflict between CEOs and shareholders concerns how far ahead each party looks.",
        "<p>Ask what a CEO with a five-year contract gains from results after year five.</p>",
    ),
)

statisk(
    "gov-vd04", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a CEO whose choices hurt long-term shareholders. Decide which of the three CEO-shareholder conflicts it is.",
        "The three conflicts: effort is privately costly, company resources can be used for personal benefit and the CEO may look less far ahead than shareholders.",
        "<p>Look at the timing of the gains and the losses in the scenario.</p>",
    ),
    q="<p>A CEO on a five-year contract favours projects that lift results before it ends, even when they hurt the firm later, to impress future employers. Which conflict is this?</p>",
    alternativer=[
        R("Short-termism"),
        F("A private cost of exerting effort", "The CEO is working, not shirking. The problem is which projects she picks."),
        F("Use of firm resources for personal benefit", "She is not spending firm money on herself. She is choosing quick results."),
        F("Adverse selection", "Adverse selection is hidden information before the contract. Here the problem is her choices during it."),
    ],
    kort="<p><b>Short-termism.</b> The CEO may be more short-termist than shareholders and pick projects that pay off within her tenure.</p>",
    full="<p>CEOs may be more short-termist than shareholders. During a fixed contract the CEO wants to signal to the CEO labour market that she is doing well, so she may choose investments with a quick return that are detrimental to the firm in the long run. Long-term shareholders and society lose. Remedies include stock-based pay and, in Schoenmaker and Schramade's guidelines, shares that must be held after leaving.</p>"
         "<p><b>Remember:</b> quick wins for the CEO, long-term losses for owners = short-termism.</p>",
)

# ---------------------------------------------------------------- definition and purpose of corporate governance

statisk(
    "gov-vk12", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the role of the corporate governance system.",
        "Governance should mitigate the conflict of interest from the separation of ownership and control. It also has a limit: it should not shift too much of something onto managers.",
        "<p>Ask what burden managers should be spared while they are being controlled.</p>",
    ),
    q="<p>Corporate governance should mitigate the owner-manager conflict of interest without:</p>",
    alternativer=[
        R("Unduly burdening managers with the firm's risk"),
        F("Giving shareholders any voting rights", "Voting is a form of shareholder voice that governance supports."),
        F("Reporting to investors more than once a year", "Reporting supports transparency. Governance does not limit it."),
        F("Paying managers in stock or options", "Stock-based pay is a governance practice that aligns interests."),
    ],
    kort="<p><b>Unduly burdening managers with the firm's risk.</b> Governance trades off costs and benefits.</p>",
    full="<p>Corporate governance is the system of controls, regulations and incentives designed to minimise agency costs between managers and investors and to prevent corporate fraud. Its role is to mitigate the conflict of interest from the separation of ownership and control without unduly burdening managers with the risk of the firm. It is a system of checks and balances that trades off costs and benefits.</p>"
         "<p><b>Remember:</b> control the agent, but do not load the firm's risk onto her.</p>",
)

janei(
    "gov-vj11", tema="governance",
    q="<p>Is good corporate governance seen as value destroying because of what it costs?</p>",
    ja=False,
    felle="<p>Governance has costs, but the definition weighs them against its benefits and calls good governance value enhancing.</p>",
    kort="<p><b>No.</b> Good governance is value enhancing and something investors should strive for, even though it trades off costs and benefits.</p>",
    full="<p>Corporate governance is a system of checks and balances that trades off costs and benefits. Monitoring, boards and reporting cost money, but good governance is value enhancing and is something investors in the firm should strive for. The OECD adds that it builds trust, transparency and accountability for long-term investment, financial stability and business integrity.</p>"
         "<p><b>Remember:</b> governance costs something, but good governance adds value.</p>",
    hjelp=hjelp3(
        "The question is about how the definition of corporate governance judges its overall effect on value.",
        "Governance is described as a system of checks and balances that trades off costs and benefits.",
        "<p>Ask whether the definition ends with a positive or a negative verdict on good governance.</p>",
    ),
)

# ---------------------------------------------------------------- voice and exit

janei(
    "gov-vj12", tema="governance",
    q="<p>Can a passive index investor discipline managers through exit as easily as an active investor?</p>",
    ja=False,
    felle="<p>An index fund must hold the firms in the index, so it cannot sell when a manager destroys value.</p>",
    kort="<p><b>No.</b> A passive investor cannot sell an index stock, so it loses the threat of exit and keeps only voice.</p>",
    full="<p>Exit disciplines managers through the share price: if a manager destroys value, shareholders sell, the price falls and the manager is hurt ex post, so ex ante the threat of exit induces him to maximise value. An index investor must hold whatever is in the index. It cannot make that threat, so it relies on voice: voting at annual meetings and engagement with the company.</p>"
         "<p><b>Remember:</b> a passive investor cannot exit, only use voice.</p>",
    hjelp=hjelp3(
        "The question is about which type of investor can use exit as a governance mechanism.",
        "Exit means selling the shares. The threat of selling disciplines the manager before any sale happens.",
        "<p>Ask whether an index fund is free to sell a stock that stays in the index.</p>",
    ),
)

# ---------------------------------------------------------------- corporate governance practices

statisk(
    "gov-vk13", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about a board leadership structure that governance practice warns against.",
        "Good board leadership means the CEO is not also chair of the board. If she is, the board should have a lead independent director.",
        "<p>Find the term for one person holding both top roles.</p>",
    ),
    q="<p>A chief executive who also chairs the board is an example of:</p>",
    alternativer=[
        R("CEO duality"),
        F("Dual-class shares", "Dual-class shares give some shareholders more votes than others. They concern voting, not board roles."),
        F("Board independence", "Board independence is about directors who are not executives. One person holding both roles weakens it."),
        F("CEO short-termism", "Short-termism is a CEO favouring quick results, a conflict with shareholders, not a board structure."),
    ],
    kort="<p><b>CEO duality.</b> The CEO then oversees the managers she leads, which gives her a lot of power.</p>",
    full="<p>Board monitoring is the first group of governance practices. Board leadership should keep the CEO and chair roles apart. When the CEO is also chair of the board, this is called CEO duality: the CEO in effect oversees her own management team. If the roles are combined, the board should have a lead independent director. Board independence, diversity and committees for remuneration, audit and nominating complete the group.</p>"
         "<p><b>Remember:</b> CEO and chair in one person = CEO duality, weak board monitoring.</p>",
)

statisk(
    "gov-vd05", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a board. Decide which group of corporate governance practices it fails.",
        "The groups are board monitoring, compensation policies, shareholder rights, corporate culture and transparency and accountability. Each covers its own practices.",
        "<p>Match each problem in the scenario to the practice it breaks and find the group they share.</p>",
    ),
    q="<p>At a listed firm, most directors are former executives of the company and the board has no audit committee. Which group of governance practices is weakest?</p>",
    alternativer=[
        R("Board monitoring"),
        F("Shareholder rights", "Shareholder rights cover dual-class shares and the right to propose resolutions."),
        F("Compensation policies", "Compensation policies cover stock- and option-based executive pay."),
        F("Corporate culture", "Corporate culture covers compliance, anti-bribery policies and whistleblowing."),
    ],
    kort="<p><b>Board monitoring.</b> It covers board independence and board committees, including the audit committee.</p>",
    full="<p>Board monitoring covers board leadership (CEO not chair, otherwise a lead independent director), board independence, board diversity and board committees for remuneration, audit and nominating. Directors who are former executives are not independent. Without an audit committee nobody on the board oversees the accounts. Both failures sit in board monitoring, not in shareholder rights, pay or culture.</p>"
         "<p><b>Remember:</b> independence and committees = board monitoring.</p>",
)

# ---------------------------------------------------------------- benefits of governing sustainability

janei(
    "gov-vj13", tema="governance",
    q="<p>Is a lower cost of capital part of the risk mitigation benefit of governing sustainability?</p>",
    ja=False,
    felle="<p>A lower cost of capital belongs to another benefit, about confidence from banks and investors.</p>",
    kort="<p><b>No.</b> A lower cost of capital is part of improved capital flow. Risk mitigation is about fewer controversies, penalties and legal actions.</p>",
    full="<p>Governing sustainability issues has three benefits. Better decision making: understanding stakeholders, risks and opportunities leads to better decisions. Risk mitigation: the company is less likely to be involved in controversies, which can lead to penalties or legal actions. Improved capital flow: banks and investors gain confidence from its risk management and reporting, which may improve access to capital and reduce its cost.</p>"
         "<p><b>Remember:</b> cheaper capital = improved capital flow. Fewer lawsuits = risk mitigation.</p>",
    hjelp=hjelp3(
        "The question is about which of the three benefits of governing sustainability covers the cost of capital.",
        "The three benefits are about decisions, about controversies and about how banks and investors see the company.",
        "<p>Ask which benefit involves banks and investors.</p>",
    ),
)

janei(
    "gov-vj14", tema="governance",
    q="<p>Can governing sustainability issues well raise firm value even for investors who care only about financial returns?</p>",
    ja=True,
    felle="<p>The benefits are financial: better decisions, fewer costly controversies and cheaper capital all help shareholder value.</p>",
    kort="<p><b>Yes.</b> Better decisions, fewer controversies and legal costs and a lower cost of capital all raise firm value.</p>",
    full="<p>The benefits of governing sustainability are not only ethical. Better decision making raises firm value, all else equal. Risk mitigation avoids controversies, legal costs and the share price drop that follows a scandal, as in the child labour case. Improved capital flow lowers the cost of capital. Each of these matters even if shareholder value is the only thing an investor cares about.</p>"
         "<p><b>Remember:</b> governing sustainability pays in plain financial terms.</p>",
    hjelp=hjelp3(
        "The question is about whether the benefits of governing sustainability are financial.",
        "Three benefits are listed: better decision making, risk mitigation and improved capital flow.",
        "<p>Ask whether each benefit shows up in cash flows or the cost of capital.</p>",
    ),
)

statisk(
    "gov-vk14", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the first of the three benefits of governing sustainability.",
        "Better decision making leads, all else equal, to increased firm value. The benefit comes from a good understanding of certain things.",
        "<p>Match each alternative to one of the three benefits or to something else.</p>",
    ),
    q="<p>Better decision making, as a benefit of governing sustainability, comes from:</p>",
    alternativer=[
        R("Understanding stakeholders, risks and opportunities"),
        F("Banks and investors trusting the firm more", "Confidence from banks and investors is improved capital flow."),
        F("Fewer controversies and legal actions", "Fewer controversies and legal actions is risk mitigation."),
        F("Selling shares in badly run firms", "Selling shares is exit, a governance mechanism for shareholders."),
    ],
    kort="<p><b>Understanding stakeholders, risks and opportunities.</b> That leads to better decisions and, all else equal, higher firm value.</p>",
    full="<p>The three benefits of governing sustainability issues are better decision making, risk mitigation and improved capital flow. Better decision making: a good understanding of stakeholders, risks and opportunities leads to better decisions and, all else equal, increased firm value. The other two are about avoiding controversies and gaining the confidence of banks and investors.</p>"
         "<p><b>Remember:</b> better decisions come from understanding stakeholders, risks and opportunities.</p>",
)

# ---------------------------------------------------------------- finance as usual challenges

janei(
    "gov-vj15", tema="governance",
    q="<p>Is it a challenge of finance as usual that public policy does not fully incorporate major externalities?</p>",
    ja=True,
    felle="<p>This is the public policy challenge, one of the three challenges of shareholder value maximisation.</p>",
    kort="<p><b>Yes.</b> The public policy challenge: major externalities are not fully incorporated in public policy, so firms have little reason to cut them.</p>",
    full="<p>Finance as usual maximises shareholder value and faces three challenges. Business ethics: a narrow focus on shareholder value can create scope for morally dubious decisions. Public policy: major externalities, such as carbon emissions, are not fully incorporated in public policy. Contractual issues: it is impossible to cover all possible circumstances in contracts, externalities included.</p>"
         "<p><b>Remember:</b> finance as usual: ethics, public policy and contracts.</p>",
    hjelp=hjelp3(
        "The question is about the challenges of finance as usual.",
        "There are three: one about ethics, one about what public policy covers and one about contracts.",
        "<p>Check the question against the second challenge.</p>",
    ),
)

statisk(
    "gov-vd06", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes investors who keep finance as usual in place. Identify the force maintaining the status quo.",
        "Three forces maintain the status quo: lobbying by incumbent companies, agency problems between companies and investors and biases in how investors behave, such as chasing returns and herding.",
        "<p>Ask whose behaviour the scenario describes: firms', managers' or investors'.</p>",
    ),
    q="<p>Investors keep buying an oil major's stock because it has done well. Others copy them while ignoring warnings about climate risk. Which force maintaining the status quo is this?</p>",
    alternativer=[
        R("Behavioural biases of investors"),
        F("Lobbying by incumbent companies", "Lobbying is something firms do towards policymakers. Here investors drive the outcome."),
        F("Agency problems between companies and investors", "This force is about managers preferring a quiet life over acting for investors."),
        F("Incomplete contracts", "Incomplete contracts are a challenge of finance as usual, not one of the forces maintaining the status quo."),
    ],
    kort="<p><b>Behavioural biases of investors.</b> Chasing returns and herding keep money flowing to brown firms.</p>",
    full="<p>Three forces push to maintain the status quo instead of internalising externalities: lobbying by incumbent companies, agency problems between companies and investors and behavioural biases of investors, such as chasing returns and herding. Investors who buy a stock because it has done well chase returns. Those who copy them herd. If oil stocks still do well, return-chasing investors see no reason to switch.</p>"
         "<p><b>Remember:</b> chasing returns and herding = behavioural biases of investors.</p>",
)

# ---------------------------------------------------------------- governance challenges of SF 1.0 and SF 2.0

statisk(
    "gov-vk15", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about which model of sustainable finance brings conflicts between different stakeholder groups.",
        "The refined shareholder model maximises financial value subject to social and environmental constraints. The stakeholder model optimises integrated value across all stakeholders.",
        "<p>Separate conflicts between shareholders and stakeholders from conflicts among stakeholders.</p>",
    ),
    q="<p>Conflicts between stakeholder groups, such as consumers against workers, are a governance challenge mainly of:</p>",
    alternativer=[
        R("The stakeholder model (SF 2.0)"),
        F("The refined shareholder model (SF 1.0)", "SF 1.0's conflict is between shareholders and stakeholders, not among stakeholder groups."),
        F("Finance as usual", "Finance as usual maximises shareholder value only. Its challenges are ethics, public policy and contracts."),
        F("The efficient markets hypothesis", "The EMH is a view of prices, not a model of corporate objectives."),
    ],
    kort="<p><b>The stakeholder model (SF 2.0).</b> Its first challenge is how to balance the interests of all stakeholders.</p>",
    full="<p>SF 1.0 fails to resolve many conflicts of interest between shareholders and stakeholders. SF 2.0 brings all stakeholders into the objective, so the conflicts now also run between stakeholder groups. An example: antitrust action meant to protect consumers can trigger labour restructuring, so workers pay. Hence SF 2.0's challenge: how to balance the interests of all stakeholders, with more subjectivity and potentially higher agency costs.</p>"
         "<p><b>Remember:</b> SF 1.0: shareholders against stakeholders. SF 2.0: stakeholders against each other.</p>",
)

janei(
    "gov-vj16", tema="governance",
    q="<p>Is measuring social and environmental value a governance challenge under both SF 1.0 and SF 2.0?</p>",
    ja=True,
    felle="<p>The measurement question appears for both models. Under SF 2.0 it becomes how to measure integrated value.</p>",
    kort="<p><b>Yes.</b> SF 1.0 asks how to measure social and environmental value. SF 2.0 asks how to measure integrated value, which includes them.</p>",
    full="<p>SF 1.0's challenges: managers are left unaccountable, many shareholder-stakeholder conflicts are not resolved and it is unclear how to measure social and environmental value. SF 2.0's challenges: how to balance the interests of all stakeholders, increased subjectivity with the potential to raise agency costs and how to measure integrated value. Measurement is the challenge the two models share.</p>"
         "<p><b>Remember:</b> measurement is a problem in both SF 1.0 and SF 2.0.</p>",
    hjelp=hjelp3(
        "The question is about the governance challenges that SF 1.0 and SF 2.0 have in common.",
        "Each model has three challenges. One of them concerns how to measure value that is not financial.",
        "<p>Compare the two lists and look for a challenge on both.</p>",
    ),
)

# ---------------------------------------------------------------- EMH vs AMH

janei(
    "gov-vj17", tema="governance",
    q="<p>Under the efficient markets hypothesis, can a widely known climate risk stay unpriced for years?</p>",
    ja=False,
    felle="<p>Under the EMH stock prices incorporate all relevant information. A known risk is already in the price.</p>",
    kort="<p><b>No.</b> Under the EMH (Fama, 1970) prices incorporate all relevant information, so a known climate risk is priced at once.</p>",
    full="<p>The efficient markets hypothesis (Fama, 1970) says stock prices incorporate all relevant information and on average reflect the long-term fundamental value of the firm. A widely known risk cannot then stay out of the price for years. The adaptive markets hypothesis (Lo, 2017) is the alternative view: efficiency depends on how market participants adapt, so a new risk such as carbon may be priced only gradually.</p>"
         "<p><b>Remember:</b> EMH: known risk is in the price now.</p>",
    hjelp=hjelp3(
        "The question is about what the efficient markets hypothesis implies for a known risk.",
        "The EMH says stock prices incorporate all relevant information and on average reflect long-term fundamental value.",
        "<p>Ask whether a known risk counts as relevant information.</p>",
    ),
)

janei(
    "gov-vj18", tema="governance",
    q="<p>Does the adaptive markets hypothesis treat market efficiency as something that can change over time?</p>",
    ja=True,
    felle="<p>The AMH ties efficiency to individuals adapting to a changing environment, so efficiency is not fixed.</p>",
    kort="<p><b>Yes.</b> Under the AMH (Lo, 2017) the degree of efficiency depends on an evolutionary process of individuals adapting to a changing environment.</p>",
    full="<p>The adaptive markets hypothesis (Lo, 2017) sees the degree of market efficiency as the result of an evolutionary model of individuals adapting to a changing environment. As participants learn and new groups form, efficiency changes. The efficient markets hypothesis (Fama, 1970) instead treats prices as incorporating all relevant information. Schoenmaker and Schramade want the EMH challenged with the AMH.</p>"
         "<p><b>Remember:</b> AMH: efficiency evolves as participants adapt.</p>",
    hjelp=hjelp3(
        "The question is about how the adaptive markets hypothesis sees market efficiency.",
        "The AMH builds on an evolutionary model: individuals adapt to a changing environment.",
        "<p>Ask whether an evolutionary process gives a fixed or a changing result.</p>",
    ),
)

statisk(
    "gov-vk16", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about what limits how much information prices reflect under the adaptive markets hypothesis.",
        "Under the AMH, prices do not automatically reflect everything. How much they reflect depends on the market participants themselves.",
        "<p>Ask what the AMH says about the participants that set prices.</p>",
    ),
    q="<p>Under the adaptive markets hypothesis, prices reflect as much information as:</p>",
    alternativer=[
        R("The distinct groups of market participants allow"),
        F("Is publicly available at any point in time", "This is close to the efficient markets view, where prices reflect all relevant information."),
        F("Insiders choose to disclose", "Insider disclosure is not what the AMH ties efficiency to."),
        F("Regulators require listed firms to disclose publicly", "Reporting rules are not the limit the AMH points to."),
    ],
    kort="<p><b>The distinct groups of market participants allow.</b> With few groups or a new risk, the market is less efficient.</p>",
    full="<p>The adaptive markets hypothesis (Lo, 2017) says the degree of market efficiency depends on individuals adapting to a changing environment. Prices reflect as much information as the number and nature of distinct groups of market participants allow. If there are few groups, or the risk is new, the market is less efficient. That can explain why new risks such as carbon are not yet fully priced.</p>"
         "<p><b>Remember:</b> AMH: efficiency depends on the number and nature of participant groups.</p>",
)

statisk(
    "gov-vd07", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes an investor's view of how prices form. Decide which hypothesis she holds.",
        "One hypothesis says prices incorporate all relevant information. The other says efficiency depends on how market participants adapt, so new risks may be priced slowly.",
        "<p>Ask whether the investor thinks any information is still missing from prices.</p>",
    ),
    q="<p>An investor believes today's share prices already contain everything known about each firm's climate risk, so she sees no gain from extra ESG research. Which view does she hold?</p>",
    alternativer=[
        R("The efficient markets hypothesis"),
        F("The adaptive markets hypothesis", "The AMH says a new risk such as climate may not yet be fully priced, so research could pay."),
        F("Stakeholder theory", "Stakeholder theory is about whom firms serve, not how prices form."),
        F("Moral hazard", "Moral hazard is changed behaviour after a contract, not a view of market prices."),
    ],
    kort="<p><b>The efficient markets hypothesis.</b> If prices incorporate all relevant information, extra research cannot find mispriced climate risk.</p>",
    full="<p>The efficient markets hypothesis (Fama, 1970): stock prices incorporate all relevant information, on average reflect long-term fundamental value and serve as an indicator for asset selection and investor performance. An investor who holds it sees no gain in researching climate risk, since it is already priced. The adaptive markets hypothesis (Lo, 2017) leaves room for such research because new risks may be priced only gradually.</p>"
         "<p><b>Remember:</b> everything already in the price = EMH.</p>",
)

# ---------------------------------------------------------------- ESG-linked executive pay

statisk(
    "gov-vk17", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the concerns raised about linking executive pay to ESG or climate targets.",
        "Three concerns are listed: what kind of targets are used, how progress is measured and how open firms are about it.",
        "<p>Check each alternative: is it a concern, or the opposite of one?</p>",
    ),
    q="<p>Which of these is a criticism of ESG-linked executive pay?</p>",
    alternativer=[
        R("Lack of transparency"),
        F("Too much weight on long-term emissions goals", "The criticism is the opposite: targets focus on tactical, short-term goals rather than emissions reductions."),
        F("Scores mostly set by external parties", "Most firms judge their executives with self-evaluated scores. External evaluation is rare."),
        F("Measures that are too precise", "The criticism is the opposite: vague discretionary measures such as improving sustainability."),
    ],
    kort="<p><b>Lack of transparency.</b> It is one of three concerns, with tactical short-term targets and vague discretionary measures.</p>",
    full="<p>More firms link executive pay to ESG metrics, but there are three concerns. Targets concentrate on tactical, short-term goals such as operational efficiency rather than strategic, long-term ones such as emissions reductions. They rely on vague discretionary measures of progress, such as improving sustainability, sometimes mixed with other qualitative goals. And there is a lack of transparency. The correlation between ESG pay and ESG performance is weak and not causal.</p>"
         "<p><b>Remember:</b> short-term targets, vague measures and low transparency.</p>",
)

# ---------------------------------------------------------------- Schoenmaker and Schramade governance guidelines

janei(
    "gov-vj19", tema="governance",
    q="<p>Does lengthening executive horizons include paying chief executives in shares they must hold after they leave?</p>",
    ja=True,
    felle="<p>This is the guideline's own example of a longer-term incentive structure.</p>",
    kort="<p><b>Yes.</b> Longer-term reporting and incentives, for example shares chief executives must hold after they leave.</p>",
    full="<p>The second of Schoenmaker and Schramade's guidelines for governing sustainable finance is lengthening executive and investor horizons. It covers longer-term reporting and incentive structures (the example asks whether chief executives should be paid with shares they must hold after they leave), transparent social and environmental reporting and a longer-term focus in investment performance reporting. It answers CEO short-termism.</p>"
         "<p><b>Remember:</b> shares held after leaving = lengthening horizons.</p>",
    hjelp=hjelp3(
        "The question is about the content of the guideline on lengthening executive and investor horizons.",
        "The guideline asks for longer-term reporting and incentive structures, transparent reporting and longer-term performance reporting.",
        "<p>Ask whether holding shares after leaving lengthens or shortens a CEO's horizon.</p>",
    ),
)

janei(
    "gov-vj20", tema="governance",
    q="<p>Do Schoenmaker and Schramade's guidelines for governing sustainable finance call for moving from a stakeholder to a shareholder focus?</p>",
    ja=False,
    felle="<p>The direction is reversed. The company perspective guideline goes from a shareholder to a stakeholder focus.</p>",
    kort="<p><b>No.</b> The first guideline moves the company from a shareholder to a stakeholder focus, striving for long-term value creation.</p>",
    full="<p>Schoenmaker and Schramade's first guideline is the company perspective: a shift from a shareholder to a stakeholder focus (model), striving for long-term value creation, reflected in executive contracts. The other guidelines lengthen horizons, promote investor engagement, challenge the EMH with the AMH and change supervisory treatment of financial institutions.</p>"
         "<p><b>Remember:</b> company perspective: shareholder to stakeholder, not the reverse.</p>",
    hjelp=hjelp3(
        "The question is about the direction of the company perspective guideline.",
        "The first guideline describes a shift in the company's focus and links it to long-term value creation.",
        "<p>Ask which focus the course treats as the sustainable direction.</p>",
    ),
)

statisk(
    "gov-vk18", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about which of Schoenmaker and Schramade's five guidelines covers shareholders acting together towards companies.",
        "The five guidelines cover the company perspective, the horizons of executives and investors, how investors deal with companies, market efficiency and liquidity and supervisory treatments.",
        "<p>Ask which guideline is about what investors do towards firms.</p>",
    ),
    q="<p>Shareholders joining forces to press companies on social and environmental issues belong under which guideline?</p>",
    alternativer=[
        R("Investor engagement with corporates"),
        F("Lengthening executive and investor horizons", "This guideline is about longer-term reporting and incentives."),
        F("Market efficiency and liquidity", "This guideline is about challenging the EMH with the AMH."),
        F("Supervisory treatments", "This guideline is about regulators: buy-and-hold room and carbon stress tests."),
    ],
    kort="<p><b>Investor engagement with corporates.</b> Investor coalitions for long-term value creation and engagement on social and environmental issues.</p>",
    full="<p>Schoenmaker and Schramade's third guideline is investor engagement with corporates: investor coalitions for long-term value creation and engagement on social and environmental issues. Shareholders who join forces have more say than one small holder. It builds on voice, the form of direct action that includes engagement (jawboning).</p>"
         "<p><b>Remember:</b> investor coalitions = investor engagement with corporates.</p>",
)

statisk(
    "gov-vk19", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about where transparent social and environmental reporting sits among Schoenmaker and Schramade's guidelines.",
        "One guideline groups longer-term reporting and incentives, transparent social and environmental reporting and longer-term investment performance reporting.",
        "<p>Ask which guideline is about time horizons and reporting.</p>",
    ),
    q="<p>Transparent social and environmental reporting belongs to which of Schoenmaker and Schramade's governance guidelines?</p>",
    alternativer=[
        R("Lengthening executive and investor horizons"),
        F("Investor engagement with corporates", "This guideline is about investor coalitions and engagement."),
        F("Supervisory treatments", "This guideline is about how regulators treat financial institutions."),
        F("Market efficiency and liquidity", "This guideline is about challenging the EMH with the AMH."),
    ],
    kort="<p><b>Lengthening executive and investor horizons.</b> With longer-term incentives and longer-term performance reporting.</p>",
    full="<p>The guideline on lengthening executive and investor horizons has three parts: longer-term reporting and incentive structures (for example shares chief executives must hold after they leave), social and environmental transparent reporting and a longer-term focus in investment performance reporting. Reporting is grouped here because what is measured and reported shapes the horizon of executives and investors.</p>"
         "<p><b>Remember:</b> transparent S and E reporting = lengthening horizons.</p>",
)

# ---------------------------------------------------------------- stakeholder value objective and agency costs

janei(
    "gov-vj21", tema="governance",
    q="<p>Does making stakeholder value the firm's objective reduce managers' room for manipulation?</p>",
    ja=False,
    felle="<p>A stakeholder value objective is harder to measure, which gives managers more room for manipulation, not less.</p>",
    kort="<p><b>No.</b> It increases subjectivity and room for manipulation, such as moral hazard and greenwashing.</p>",
    full="<p>Focusing on stakeholder value can help create shareholder value, for example by internalising externalities ex ante. But defining the firm's objective as stakeholder value maximisation can increase agency costs: the objective is subjective, so managers can explain almost any choice as serving some stakeholder. That widens the room for manipulation. The transition requires rethinking governance to ensure shareholder protection.</p>"
         "<p><b>Remember:</b> stakeholder value as objective = more room for manipulation.</p>",
    hjelp=hjelp3(
        "The question is about the effect of a stakeholder value objective on managers' discretion.",
        "A broader objective is harder to measure and check. That affects how much managers can hide.",
        "<p>Ask whether a vaguer target makes it easier or harder to hold managers to account.</p>",
    ),
)

statisk(
    "gov-vk20", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question is about the conclusion on governance in the move towards a stakeholder focus.",
        "A stakeholder value objective can increase agency costs by adding subjectivity and room for manipulation. The conclusion says governance practices must be rethought to protect a certain group.",
        "<p>Ask which group bears the agency costs a vague objective creates.</p>",
    ),
    q="<p>The transition to a stakeholder focus requires careful rethinking of governance practices to ensure:</p>",
    alternativer=[
        R("Shareholder protection"),
        F("Stakeholder control of the board", "The conclusion is about protecting the owners from higher agency costs, not handing the board to stakeholders."),
        F("Higher short-term bonuses", "Short-term bonuses work against long-term value creation."),
        F("Faster exit by investors", "Exit is a shareholder tool, not the aim of rethinking governance."),
    ],
    kort="<p><b>Shareholder protection.</b> A broader objective raises agency costs, so owners need new safeguards.</p>",
    full="<p>The conclusion of the governance lecture has three steps. Focusing on stakeholder value can help firms create shareholder value, for example by internalising externalities ex ante. Defining the objective as stakeholder value maximisation can increase agency costs through more subjectivity and room for manipulation (moral hazard, greenwashing). So the transition requires careful rethinking of corporate governance practices to ensure shareholder protection.</p>"
         "<p><b>Remember:</b> broader objective, so protect shareholders.</p>",
)

statisk(
    "gov-vd08", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a CEO judged against a broad stakeholder objective. Find the governance problem it shows.",
        "Defining the firm's objective as stakeholder value maximisation adds subjectivity. A target that is hard to measure is hard to hold a manager to.",
        "<p>Ask whether the board can tell if the CEO did a good job.</p>",
    ),
    q="<p>A CEO told to maximise the welfare of all stakeholders explains each missed profit target as a gain for some other group. What does this illustrate?</p>",
    alternativer=[
        R("Subjectivity that raises agency costs"),
        F("Adverse selection before the CEO was hired", "Adverse selection is hidden information before the contract. The problem here arises during the job."),
        F("The threat of exit", "The threat of exit is a shareholder tool that disciplines managers."),
        F("Improved capital flow", "Improved capital flow is a benefit of governing sustainability, not a problem."),
    ],
    kort="<p><b>Subjectivity that raises agency costs.</b> A vague objective lets the CEO justify almost anything, so she is harder to hold to account.</p>",
    full="<p>Defining the firm's objective as stakeholder value maximisation can increase agency costs by increasing subjectivity and room for manipulation, such as moral hazard and greenwashing. When the target is the welfare of all stakeholders, every shortfall can be explained as a gain for someone else. Shareholders can no longer check performance against a clear yardstick, which is why governance must be rethought to protect them.</p>"
         "<p><b>Remember:</b> a vague objective is an excuse for any result.</p>",
)

# ============================================================ FORRETNINGSMODELL (forelesning 6)

# ---------------------------------------------------------------- DuPont formula

statisk(
    "bm-vk01", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about how return on assets relates to the ratios in the DuPont formula.",
        "ROE = (net profit / sales) x (sales / assets) x (assets / equity). Return on assets is net profit divided by assets.",
        "<p>Write net profit / assets as a product of two of the DuPont ratios and see which one is needed besides the margin.</p>",
    ),
    q="<p>Return on assets equals the net profit margin multiplied by:</p>",
    alternativer=[
        R("Asset turnover"),
        F("Financial leverage", "Multiplying by leverage (assets / equity) as well takes you all the way to return on equity."),
        F("Return on equity", "ROE is the product of all three DuPont ratios, not a factor in ROA."),
        F("Gross margin", "Gross margin is gross profit over revenue. It is not a DuPont ratio."),
    ],
    kort="<p><b>Asset turnover.</b> (Net profit / sales) x (sales / assets) = net profit / assets. "
         "<b>On the exam:</b> she calls sales / assets «return on assets» and writes ROE = net profit margin x return "
         "on assets x financial leverage. Follow her label if a question uses it.</p>",
    full="<p>The DuPont formula writes ROE as net profit margin x asset turnover x financial leverage. The first two terms together give return on assets: net profit / sales x sales / assets = net profit / assets. Asset turnover alone has no profit in it, so it is not a return. That is why the Oatly slide's label \"return on assets\" for 0.58 is a mistake: 0.58 is asset turnover.</p>"
         "<p><b>Remember:</b> ROA = margin x turnover. ROE = ROA x leverage.</p>",
)

janei(
    "bm-vj01", tema="forretningsmodell",
    q="<p>Does the net profit margin in the DuPont formula divide net profit by equity?</p>",
    ja=False,
    felle="<p>Net profit divided by equity is return on equity, the result of the whole formula. The margin divides by sales.</p>",
    kort="<p><b>No.</b> Net profit margin = net profit / sales. Net profit / equity is ROE itself.</p>",
    full="<p>The DuPont formula: ROE = (net profit / sales) x (sales / assets) x (assets / equity). The first term is the net profit margin, the second asset turnover and the third financial leverage. Sales and assets cancel, leaving net profit / equity. Dividing net profit by equity in the first step would skip the decomposition and give ROE at once.</p>"
         "<p><b>Remember:</b> margin over sales, turnover over assets, leverage over equity.</p>",
    hjelp=hjelp3(
        "The question is about the definition of the first ratio in the DuPont formula.",
        "The DuPont formula splits ROE into three ratios that chain from net profit to equity through sales and assets.",
        "<p>Ask what the margin is a margin on.</p>",
    ),
)

# ---------------------------------------------------------------- LTVC guidelines

statisk(
    "bm-vk02", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about Schoenmaker and Schramade's seven guidelines for a company pursuing long-term value creation.",
        "The guidelines cover purpose, integration of sustainability, communication, delivering on promises, long-term intangibles, long-term performance measurement and long-term incentives.",
        "<p>Check each alternative against the guidelines on integration, intangibles, performance measurement and incentives.</p>",
    ),
    q="<p>Which of these is not one of the guidelines for long-term value creation?</p>",
    alternativer=[
        R("Tie bonuses to annual sustainability targets"),
        F("Communicate long-term goals with all stakeholders", "This is one of the seven guidelines."),
        F("Build the key long-term intangibles", "This is one of the seven guidelines: intangibles needed for transformational change."),
        F("Focus performance measurement on the long term", "This is one of the seven guidelines."),
    ],
    kort="<p><b>Tie bonuses to annual sustainability targets.</b> An annual bonus is short-term variable pay, which the incentive guideline says to get rid of.</p>",
    full="<p>Schoenmaker and Schramade's seven guidelines for LTVC: make purpose a key part of strategy, integrate sustainability and externalities in all functional business areas, communicate long-term goals clearly with all stakeholders, deliver on what you promise, build and maintain the key long-term intangibles needed for transformational change, focus performance measurement on the long term and on meeting the purpose. The last guideline bases incentives on long-term objectives and gets rid of short-term variable pay. A bonus tied to annual sustainability targets is still short-term variable pay.</p>"
         "<p><b>Remember:</b> long-term incentives, not annual bonuses, even for sustainability.</p>",
)

statisk(
    "bm-vk03", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the guideline on integrating sustainability and externalities.",
        "One of the seven LTVC guidelines says where in the company sustainability and externalities should be integrated.",
        "<p>Ask whether the guideline places sustainability in one unit or across the business.</p>",
    ),
    q="<p>The guidelines for long-term value creation say sustainability and externalities should be integrated in:</p>",
    alternativer=[
        R("All functional business areas"),
        F("The sustainability department", "Putting it in one department is what the guideline argues against."),
        F("Investor relations", "Investor relations communicates with investors. The guideline is about how the whole business works."),
        F("The board's audit committee", "The audit committee oversees reporting. The guideline is about every function."),
    ],
    kort="<p><b>All functional business areas.</b> Sustainability is part of how every function works, not a side project.</p>",
    full="<p>The second of Schoenmaker and Schramade's seven LTVC guidelines is to integrate sustainability and externalities in all functional business areas. The idea is that long-term value creation cannot be delegated to one unit: purchasing, production, marketing and finance all affect stakeholders and externalities. The other guidelines concern purpose, communication, delivery, intangibles, performance measurement and incentives.</p>"
         "<p><b>Remember:</b> integrate sustainability in all functional business areas.</p>",
)

statisk(
    "bm-vd01", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a company's track record on its own goals. Decide which LTVC guideline it breaks.",
        "The seven guidelines include communicating long-term goals clearly and a separate guideline about whether the company does what it says.",
        "<p>Separate setting and announcing goals from meeting them.</p>",
    ),
    q="<p>A company announces bold climate pledges every year but repeatedly misses its earlier targets. Which guideline for long-term value creation does it break most clearly?</p>",
    alternativer=[
        R("Deliver on what you promise"),
        F("Communicate long-term goals clearly", "The company does communicate goals. Its problem is not meeting them."),
        F("Make purpose part of strategy", "Nothing in the scenario is about purpose and strategy."),
        F("Integrate externalities in all functions", "The scenario is about missed targets, not about where sustainability sits."),
    ],
    kort="<p><b>Deliver on what you promise.</b> Announcing goals is not enough. The company must meet them.</p>",
    full="<p>Schoenmaker and Schramade's LTVC guidelines include communicating long-term goals clearly with all stakeholders and, as a separate guideline, delivering on what you promise. A firm that keeps announcing pledges while missing earlier targets communicates but does not deliver. Stakeholders and investors lose trust. The long-term value the pledges promised does not appear.</p>"
         "<p><b>Remember:</b> communicate goals, then deliver on them.</p>",
)

statisk(
    "bm-vd02", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a firm investing in know-how and trust for a future change. Decide which LTVC guideline it follows.",
        "One guideline concerns the intangibles a company needs for transformational change. Others concern promises, communication and incentives.",
        "<p>Ask what kind of asset the firm is building.</p>",
    ),
    q="<p>A firm invests in employee know-how and brand trust it will need to shift its products to plant-based recipes. Which guideline for long-term value creation does this follow?</p>",
    alternativer=[
        R("Build the key long-term intangibles"),
        F("Deliver on what you promise", "This guideline is about meeting announced targets."),
        F("Communicate long-term goals clearly", "This guideline is about telling stakeholders the goals."),
        F("Get rid of short-term variable pay", "This guideline is about incentives for management and employees."),
    ],
    kort="<p><b>Build the key long-term intangibles.</b> Know-how and brand trust are intangibles needed for transformational change.</p>",
    full="<p>One of the seven LTVC guidelines is to build and maintain the key long-term intangibles needed for transformational change. Know-how and brand trust are intangible resources: they do not appear on the balance sheet, but they decide whether the firm can change its business model. The guideline links LTVC to the intangibles part of business model analysis.</p>"
         "<p><b>Remember:</b> transformational change needs long-term intangibles.</p>",
)

# ---------------------------------------------------------------- business model components (Johnson et al.)

janei(
    "bm-vj02", tema="forretningsmodell",
    q="<p>Does the profit formula in Johnson et al. (2008) include inventory turnover?</p>",
    ja=True,
    felle="<p>Inventory turnover is listed with the revenue model, cost structure and margins as part of the profit formula.</p>",
    kort="<p><b>Yes.</b> The profit formula generates value for the company through its revenue model, cost structure, margins and inventory turnover.</p>",
    full="<p>Johnson et al. (2008) give a successful business model three components. The customer value proposition helps customers do a job that alternative offerings do not address. The profit formula generates value for the company through revenue model, cost structure, margins and inventory turnover. Key resources and processes are people, products, facilities, equipment and brand.</p>"
         "<p><b>Remember:</b> profit formula: revenue model, cost structure, margins and inventory turnover.</p>",
    hjelp=hjelp3(
        "The question is about the content of the profit formula in Johnson et al.",
        "The profit formula is the component that explains how the business model generates value for the company itself.",
        "<p>Ask whether how fast stock is sold affects how the company earns money.</p>",
    ),
)

statisk(
    "bm-vk04", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about one of the three components of a successful business model in Johnson et al.",
        "The three components are a customer value proposition, a profit formula and key resources and processes. Each answers a different question.",
        "<p>Match each alternative to a component or to another framework.</p>",
    ),
    q="<p>In Johnson et al. (2008), the profit formula generates value for the company through:</p>",
    alternativer=[
        R("Revenue model, cost structure and margins"),
        F("People, products, facilities and brand", "These are key resources and processes, another component."),
        F("Doing a job rival offerings do not address", "This is the customer value proposition."),
        F("Arenas, vehicles and staging", "These are elements of strategy in Hambrick and Fredrickson (2001)."),
    ],
    kort="<p><b>Revenue model, cost structure and margins.</b> Plus inventory turnover.</p>",
    full="<p>Johnson et al. (2008) say a successful business model has three components. The customer value proposition helps customers perform a job that alternative offerings do not address. The profit formula generates value for the company through revenue model, cost structure, margins and inventory turnover. Key resources and processes are the people, products, facilities, equipment and brand that make it work.</p>"
         "<p><b>Remember:</b> value for customers, value for the company, resources to deliver both.</p>",
)

statisk(
    "bm-vd03", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes what a firm's success rests on. Match it to one of the three business model components in Johnson et al. (2008).",
        "The three components: the customer value proposition, the profit formula and the people, products, facilities, equipment and brand behind them.",
        "<p>Ask whether the scenario is about customers, about earning money or about what the firm has and does.</p>",
    ),
    q="<p>A firm's edge rests on its patented production process, skilled staff and modern plants rather than on its pricing. Which business model component is this?</p>",
    alternativer=[
        R("Key resources and processes"),
        F("Profit formula", "The profit formula is about revenue model, cost structure and margins. The scenario says pricing is not the source."),
        F("Customer value proposition", "The value proposition is the job the product does for customers."),
        F("Economic logic", "Economic logic is an element of strategy in Hambrick and Fredrickson."),
    ],
    kort="<p><b>Key resources and processes.</b> People, products, facilities, equipment and brand.</p>",
    full="<p>In Johnson et al. (2008) key resources and processes are the people, products, facilities, equipment and brand a firm relies on to create, deliver and capture value. A patented process, skilled staff and plants all fit here. Oatly's early technology for producing oat milk, which rivals lacked, is the same kind of component. The profit formula and the customer value proposition are the other two.</p>"
         "<p><b>Remember:</b> what the firm has and does = key resources and processes.</p>",
)

# ---------------------------------------------------------------- business model definition (Osterwalder and Pigneur)

janei(
    "bm-vj03", tema="forretningsmodell",
    q="<p>Is a business model defined as the set of markets in which a firm chooses to be active?</p>",
    ja=False,
    felle="<p>The markets a firm will be active in are the arenas of its strategy, not its business model.</p>",
    kort="<p><b>No.</b> Which markets to be active in is the arenas element of strategy. A business model describes how a firm creates, delivers and captures value.</p>",
    full="<p>Osterwalder and Pigneur (2010): a business model describes the rationale of how an organization creates, delivers and captures value. It is about how the firm makes money from what it offers. Hambrick and Fredrickson's (2001) strategy elements are a separate framework, where arenas answer in which markets the company will be active. The two are easy to blur because both describe the firm.</p>"
         "<p><b>Remember:</b> business model = how value is created and captured. Arenas = where to compete.</p>",
    hjelp=hjelp3(
        "The question is about the definition of a business model.",
        "Osterwalder and Pigneur define a business model by what it describes about value. Strategy frameworks have their own element for markets.",
        "<p>Ask whether the definition is about where the firm competes or how it makes money.</p>",
    ),
)

janei(
    "bm-vj04", tema="forretningsmodell",
    q="<p>Can two firms selling the same product have different business models?</p>",
    ja=True,
    felle="<p>A business model is about how value is created, delivered and captured, not just the product. These can differ for the same product.</p>",
    kort="<p><b>Yes.</b> They can deliver it through different channels and capture value through different profit formulas.</p>",
    full="<p>A business model describes the rationale of how an organization creates, delivers and captures value (Osterwalder and Pigneur, 2010). Two firms selling the same oat drink can deliver it differently, for example through coffee shops or supermarkets. They can also capture value differently, through a price premium or through low costs and high volume. The product is the same, the business model is not.</p>"
         "<p><b>Remember:</b> a business model is more than the product.</p>",
    hjelp=hjelp3(
        "The question is about what a business model contains besides the product.",
        "A business model describes how an organization creates, delivers and captures value.",
        "<p>Ask whether delivering and capturing value can differ for the same product.</p>",
    ),
)

statisk(
    "bm-vk05", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the difference between a business model and a firm's competitive position.",
        "A business model describes how an organization creates, delivers and captures value. Competitive position (Porter, 1985) asks whether the firm can keep its profits against rivals.",
        "<p>Ask which alternative describes the firm on its own and which describes it against rivals.</p>",
    ),
    q="<p>A firm's business model differs from its competitive position in that the business model describes:</p>",
    alternativer=[
        R("How the firm makes money from its offer"),
        F("Whether rivals can copy its profits", "This is what competitive position asks."),
        F("Which markets it will enter", "This is the arenas element of strategy."),
        F("Which sustainability issues are material", "This is materiality analysis, a later step."),
    ],
    kort="<p><b>How the firm makes money from its offer.</b> Competitive position asks whether it can keep those profits against rivals.</p>",
    full="<p>Business model analysis starts with the business model: how the organization creates, delivers and captures value (Osterwalder and Pigneur, 2010). Competitive position (Porter, 1985) comes next and asks whether the firm can keep those profits against rivals, through resources, knowledge, human capital and culture or networks and access. Oatly had a strong business model, but rivals copied the product and its competitive position weakened.</p>"
         "<p><b>Remember:</b> business model = how it earns. Competitive position = whether it can keep earning.</p>",
)

# ---------------------------------------------------------------- characteristics of intangibles (Haskel and Westlake)

janei(
    "bm-vj05", tema="forretningsmodell",
    q="<p>Do Haskel and Westlake (2017) say the benefits of intangibles stay fully with the firm that invests in them?</p>",
    ja=False,
    felle="<p>One of the four characteristics says the opposite: intangibles generate spillovers to others.</p>",
    kort="<p><b>No.</b> Intangibles generate spillovers: others can benefit from a firm's investment, as with innovation.</p>",
    full="<p>Haskel and Westlake (2017) list four economic characteristics of intangibles: they represent a sunk cost, they generate spillovers, they are often scalable and they tend to have synergies with each other. Spillovers mean that part of the benefit leaks to others, for example when rivals learn from an innovation. This is the positive externality of innovation from the externalities lecture.</p>"
         "<p><b>Remember:</b> intangibles spill over to others.</p>",
    hjelp=hjelp3(
        "The question is about one of the four economic characteristics of intangibles.",
        "Haskel and Westlake list sunk cost, scalability, synergies and a fourth characteristic about who benefits.",
        "<p>Ask whether rivals can learn from a firm's innovation.</p>",
    ),
)

janei(
    "bm-vj06", tema="forretningsmodell",
    q="<p>Does skilled staff making better use of a firm's technology illustrate how intangibles complement each other?</p>",
    ja=True,
    felle="<p>This is the synergies characteristic: human capital and technology are worth more together.</p>",
    kort="<p><b>Yes.</b> Intangibles tend to have synergies with each other. Human capital complements technology and innovation.</p>",
    full="<p>Haskel and Westlake (2017) say intangibles tend to have synergies with each other: different intangibles complement each other. Human capital makes a firm's technology more valuable. The technology in turn makes the staff more productive. The other characteristics are sunk cost, spillovers and scalability. Synergies help explain why intangible-rich firms can be worth far more than their book value.</p>"
         "<p><b>Remember:</b> intangibles are worth more together.</p>",
    hjelp=hjelp3(
        "The question is about one of Haskel and Westlake's four characteristics of intangibles.",
        "The four are sunk cost, spillovers, scalability and a fourth about how intangibles relate to each other.",
        "<p>Ask whether staff and technology add value separately or together.</p>",
    ),
)

statisk(
    "bm-vk06", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question asks which economic characteristic of intangibles a software example shows.",
        "Haskel and Westlake (2017): intangibles represent a sunk cost, generate spillovers, are often scalable and tend to have synergies with each other.",
        "<p>Ask what happens to the cost of each extra copy.</p>",
    ),
    q="<p>Software can be copied and sold again at almost no extra cost. Which characteristic of intangibles does this show?</p>",
    alternativer=[
        R("Scalability"),
        F("Sunk cost", "Sunk cost is about what is lost if the investment fails, not about extra copies."),
        F("Spillovers", "Spillovers are benefits that leak to others."),
        F("Synergies", "Synergies are intangibles complementing each other."),
    ],
    kort="<p><b>Scalability.</b> Once made, an intangible like software can serve many more customers at little extra cost.</p>",
    full="<p>Intangibles are often scalable. A machine serves one production line, but software, a recipe or a brand can be used again and again at little marginal cost. This is one of Haskel and Westlake's (2017) four characteristics, with sunk cost, spillovers and synergies. Scalability explains why a firm built on intangibles can grow fast once the first investment is made.</p>"
         "<p><b>Remember:</b> cheap to copy = scalable.</p>",
)

statisk(
    "bm-vd04", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a failed investment in an intangible. Decide which of Haskel and Westlake's characteristics it illustrates.",
        "The four characteristics are about what is left if the investment fails, benefits to others, use at little extra cost and complementarity.",
        "<p>Compare what is left after the failure with what a failed factory would leave.</p>",
    ),
    q="<p>A firm spends heavily developing a new drink recipe that fails. Unlike a factory, nothing from the project can be resold. Which characteristic of intangibles does this illustrate?</p>",
    alternativer=[
        R("They represent a sunk cost"),
        F("They generate spillovers", "Spillovers are benefits that go to others, not money lost on failure."),
        F("They are often scalable", "Scalability is about reuse at little extra cost, which helps only if the project succeeds."),
        F("They have synergies with each other", "Synergies are about intangibles complementing each other."),
    ],
    kort="<p><b>They represent a sunk cost.</b> A failed intangible leaves little to sell, unlike machines or buildings.</p>",
    full="<p>Intangibles represent a sunk cost. If a tangible investment fails, the firm can still sell the machines for some remaining value. If research or a new recipe fails, there is usually nothing to recover. That makes intangible investment riskier for the firm and for lenders. The other characteristics in Haskel and Westlake (2017) are spillovers, scalability and synergies.</p>"
         "<p><b>Remember:</b> a failed intangible is gone = sunk cost.</p>",
)

# ---------------------------------------------------------------- competitive position (Porter)

statisk(
    "bm-vk07", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the four sources of competitive advantage.",
        "The sources are resources (natural resources, data), knowledge (technology, processes), human capital and culture and networks or access (regulation, switching costs, scale).",
        "<p>Find the group that lists switching costs and scale.</p>",
    ),
    q="<p>Switching costs and scale belong to which source of competitive advantage?</p>",
    alternativer=[
        R("Networks and access"),
        F("Knowledge", "Knowledge covers technology and processes."),
        F("Resources", "Resources cover natural resources and data."),
        F("Human capital and culture", "This source is about the firm's people and how they work together."),
    ],
    kort="<p><b>Networks and access.</b> It covers regulation, switching costs and scale.</p>",
    full="<p>Competitive position (Porter, 1985) asks whether a firm can keep its profits against rivals. The sources of competitive advantage are resources (natural resources, data), knowledge (technology, processes), human capital and culture and networks or access (regulation, switching costs, scale). A brand and a head start last only while switching costs, scale or access keep rivals out, which is what Oatly found when large firms entered oat milk.</p>"
         "<p><b>Remember:</b> regulation, switching costs and scale = networks and access.</p>",
)

statisk(
    "bm-vk08", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about which source of competitive advantage a production technology belongs to.",
        "Resources cover natural resources and data. Knowledge covers technology and processes. The other two are human capital and culture and networks and access.",
        "<p>Ask whether a technology is something the firm owns as a raw input or something it knows how to do.</p>",
    ),
    q="<p>A firm has a production technology that rivals lack. Which source of competitive advantage is this?</p>",
    alternativer=[
        R("Knowledge"),
        F("Resources", "Resources are natural resources and data."),
        F("Networks and access", "Networks and access cover regulation, switching costs and scale."),
        F("Human capital and culture", "This source is about people and culture, not a technology."),
    ],
    kort="<p><b>Knowledge.</b> Technology and processes are the examples of knowledge as a source of advantage.</p>",
    full="<p>Porter's (1985) competitive position asks where a firm's edge comes from. Knowledge covers technology and processes. Oatly is the example: in the 1990s it had the technology for producing oat milk and rivals did not, which made it the first mover. When large beverage firms gained the technology too, the advantage faded and Oatly had to compete on cost.</p>"
         "<p><b>Remember:</b> technology and processes = knowledge.</p>",
)

statisk(
    "bm-vd05", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a firm's competitive strategy. Place it in Porter's matrix.",
        "Porter's matrix crosses market scope (the entire market or one segment) with the source of advantage (low cost or a distinctive product).",
        "<p>Read off the scope and the source of advantage from the scenario.</p>",
    ),
    q="<p>A firm sells to the whole market and wins by producing at lower cost than any rival. In Porter's matrix, which strategy is this?</p>",
    alternativer=[
        R("Cost leadership"),
        F("Cost focus", "Cost focus means competing on cost within one segment, not the whole market."),
        F("Differentiation", "Differentiation wins with a distinctive product, not low cost."),
        F("Differentiation focus", "Differentiation focus serves one segment with a distinctive product, as Oatly did."),
    ],
    kort="<p><b>Cost leadership.</b> Whole market as scope, low cost as the advantage.</p>",
    full="<p>Porter's matrix has two dimensions: market scope (the entire market or a segment) and the source of advantage (cost or differentiation). That gives cost leadership, differentiation, cost focus and differentiation focus. A firm serving the whole market with the lowest costs follows cost leadership. Oatly started in differentiation focus: one segment, a distinctive product. New entrants then pushed it to cut costs.</p>"
         "<p><b>Remember:</b> whole market plus low cost = cost leadership.</p>",
)

# ---------------------------------------------------------------- double materiality

janei(
    "bm-vj07", tema="forretningsmodell",
    q="<p>Under double materiality, must an issue be material both financially and for impact before it counts?</p>",
    ja=False,
    felle="<p>Double materiality looks through both lenses, but an issue counts if it is material through either one.</p>",
    kort="<p><b>No.</b> An issue is material if it moves the firm's cash flows, if the firm's effect on the world is significant, or both.</p>",
    full="<p>Double materiality combines financial materiality (outside-in: how sustainability issues affect the firm) and impact materiality (inside-out: how the firm affects the economy, environment and people). It widens the set of material issues. An issue that hurts communities but not profits is material. So is one that hits cash flows but has little effect on society. It does not require both at once.</p>"
         "<p><b>Remember:</b> double materiality: either lens is enough.</p>",
    hjelp=hjelp3(
        "The question is about how double materiality combines its two lenses.",
        "Double materiality looks at financial materiality and impact materiality. The question is whether it takes the union or the overlap.",
        "<p>Ask whether double materiality makes the set of material issues larger or smaller.</p>",
    ),
)

janei(
    "bm-vj08", tema="forretningsmodell",
    q="<p>Can a firm's impact on the environment or society later feed back into its own financial performance?</p>",
    ja=True,
    felle="<p>The two layers of double materiality are linked: impacts on society and the environment can come back as costs, lost sales or regulation.</p>",
    kort="<p><b>Yes.</b> A firm's activities affect society and the environment. Those effects can in turn affect the firm's financial performance.</p>",
    full="<p>Double materiality is described in two layers. Any economic activity of a firm affects the environment or society: that is the impact layer. That influence on the environment and society can in turn affect the firm's financial performance: the financial layer. Pollution today can bring fines, boycotts or regulation tomorrow. This is also why materiality can change over time.</p>"
         "<p><b>Remember:</b> today's impact can be tomorrow's cash flow risk.</p>",
    hjelp=hjelp3(
        "The question is about how the two layers of double materiality relate.",
        "One layer is the firm's effect on the environment and society. The other is the effect of sustainability issues on the firm.",
        "<p>Ask whether the first layer can lead to the second.</p>",
    ),
)

statisk(
    "bm-vk09", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question asks which issue double materiality captures that a purely financial definition misses.",
        "SASB's definition is financial: information reasonably likely to be important to investors. Double materiality adds the firm's impact on the economy, environment and people.",
        "<p>For each alternative, ask whether it would show up in the firm's cash flows.</p>",
    ),
    q="<p>Which issue would count as material under double materiality but not under SASB's definition?</p>",
    alternativer=[
        R("Pollution harming locals but not profits"),
        F("A carbon tax that raises costs", "A carbon tax hits cash flows, so investors care. It is financially material too."),
        F("A drought that cuts crop supply", "Supply disruption affects the firm's costs and sales. It is financially material too."),
        F("A consumer boycott that cuts sales", "Lost sales matter to investors. It is financially material too."),
    ],
    kort="<p><b>Pollution harming locals but not profits.</b> It is material through the impact lens only.</p>",
    full="<p>SASB uses a financial definition: information reasonably likely to be important to investors in making investment decisions. That covers outside-in issues that move cash flows, such as carbon taxes, droughts and boycotts. Double materiality adds GRI's impact lens: the firm's effect on the economy, environment and people. Pollution that hurts a community but costs the firm nothing is material only through that second lens.</p>"
         "<p><b>Remember:</b> double materiality adds what the firm does to the world.</p>",
)

statisk(
    "bm-vd06", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a firm's materiality disclosure. Decide which lens of double materiality is missing.",
        "Financial materiality looks outside-in, at how sustainability affects the firm. The other lens looks inside-out, at how the firm affects people and the environment.",
        "<p>Ask which direction the retailer's disclosure covers and which it leaves out.</p>",
    ),
    q="<p>A retailer discloses the climate risks that could hurt its earnings but says nothing about how its own emissions affect people. Which lens is missing for double materiality?</p>",
    alternativer=[
        R("Impact materiality"),
        F("Financial materiality", "Risks to earnings are the financial lens, which the retailer already covers."),
        F("Transformational impact", "Transformational is one of the three impact criteria, not a materiality lens."),
        F("Bottom-up sustainability", "Bottom-up sustainability rates how well the firm manages issues, not a materiality lens."),
    ],
    kort="<p><b>Impact materiality.</b> The retailer looks outside-in only. Double materiality also needs the inside-out view.</p>",
    full="<p>Double materiality looks through two lenses. Financial materiality (SASB) is outside-in: how sustainability issues affect the firm, aimed at investors. Impact materiality (GRI) is inside-out: how the firm affects the economy, environment and people, aimed at all stakeholders. Disclosing only risks to earnings covers the first. The retailer's effect on people through its emissions belongs to the second.</p>"
         "<p><b>Remember:</b> risks to the firm = financial. Effects of the firm = impact.</p>",
)

statisk(
    "bm-vd07", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The question asks for the difference between double materiality and financial materiality.",
        "Financial materiality covers information likely to be important to investors. Double materiality looks at that and at the firm's impact on the economy, environment and people.",
        "<p>For each alternative, ask whether it is true of double materiality and false of financial materiality.</p>",
    ),
    q="<p>Which statement correctly distinguishes double materiality from financial materiality?</p>",
    alternativer=[
        R("Double also counts the firm's effects on society"),
        F("Double applies only to listed firms", "Neither concept is limited to listed firms."),
        F("Financial also covers effects on stakeholders", "Financial materiality is aimed at investors, outside-in. Effects on stakeholders are the impact lens."),
        F("Double ignores effects on cash flows", "Double materiality keeps the financial lens and adds the impact lens."),
    ],
    kort="<p><b>Double also counts the firm's effects on society.</b> It keeps the financial lens and adds the impact lens.</p>",
    full="<p>Financial materiality (SASB) asks whether information is reasonably likely to be important to investors: an outside-in view of how sustainability affects the firm. Double materiality keeps that and adds impact materiality (GRI): the inside-out view of how the firm affects the economy, environment and people. It is the conclusion of the materiality section and returns in CSRD and ESRS reporting.</p>"
         "<p><b>Remember:</b> double = financial plus impact.</p>",
)

# ---------------------------------------------------------------- financial vs impact materiality (SASB vs GRI)

statisk(
    "bm-vk10", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the audience of impact materiality.",
        "Impact materiality follows GRI: topics that affect an organization's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large.",
        "<p>Ask whose interests the GRI definition names.</p>",
    ),
    q="<p>Impact materiality is aimed mainly at:</p>",
    alternativer=[
        R("All stakeholders"),
        F("Investors", "Investors are the audience of financial materiality (SASB)."),
        F("Tax authorities", "Tax authorities are not the audience of either materiality definition."),
        F("Credit rating agencies", "Rating agencies serve lenders, an investor audience."),
    ],
    kort="<p><b>All stakeholders.</b> GRI's definition covers value for the organization, its stakeholders and society at large.</p>",
    full="<p>Financial materiality (SASB) is aimed at investors: information reasonably likely to be important to them in making investment decisions. Impact materiality (GRI) is aimed at all stakeholders: topics that affect the organization's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. The audience follows the direction: outside-in for investors, inside-out for stakeholders.</p>"
         "<p><b>Remember:</b> SASB for investors, GRI for all stakeholders.</p>",
)

# ---------------------------------------------------------------- impact criteria

janei(
    "bm-vj09", tema="forretningsmodell",
    q="<p>Does the intentional impact criterion ask whether the company's impact can be measured and reported?</p>",
    ja=False,
    felle="<p>Measurement and reporting are a separate question after the three criteria. The intentional criterion asks whether the impact is a deliberate choice.</p>",
    kort="<p><b>No.</b> Intentional asks whether the impact is a deliberate choice, part of strategy and purpose. Measurement is asked separately.</p>",
    full="<p>The impact step scores a company on three criteria. Material: how relevant is the impact to the value drivers (sales, profits, investment and cost of capital)? Intentional: is the impact a deliberate choice, part of strategy and purpose? Transformational: does the company drive major change through its business model, technology, scale or standards? Only afterwards comes the question whether the impact can be measured and how reporting could improve.</p>"
         "<p><b>Remember:</b> intentional = deliberate. Measurement is a separate question.</p>",
    hjelp=hjelp3(
        "The question is about what the intentional impact criterion asks.",
        "The three impact criteria are material, intentional and transformational. A separate question afterwards asks about measurement and reporting.",
        "<p>Ask what the word intentional points to.</p>",
    ),
)

janei(
    "bm-vj10", tema="forretningsmodell",
    q="<p>Does an impact that drives a large part of a firm's sales and profits score high on the material criterion?</p>",
    ja=True,
    felle="<p>The material criterion asks exactly how relevant the impact is to the value drivers, such as sales and profits.</p>",
    kort="<p><b>Yes.</b> Material asks how relevant the impact is to the company's value drivers: sales, profits, investment and cost of capital.</p>",
    full="<p>The material impact criterion asks how relevant the impact is to the company's value drivers: sales, profits, investment and cost of capital. Oatly scores high: its impact (replacing dairy) and its revenue come from the same litre sold. Intentional asks whether the impact is deliberate. Transformational asks whether the firm drives major change at scale.</p>"
         "<p><b>Remember:</b> impact tied to the value drivers = material.</p>",
    hjelp=hjelp3(
        "The question is about one of the three impact criteria.",
        "One criterion asks how relevant the impact is to the company's value drivers. Another asks whether it is deliberate. The third asks whether it drives major change.",
        "<p>Match sales and profits to the right criterion.</p>",
    ),
)

statisk(
    "bm-vk11", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the three criteria for assessing a company's impact.",
        "The criteria are material (relevance to value drivers), intentional and transformational (major change through business model, technology, scale or standards).",
        "<p>Find the criterion that is about the company's own choice.</p>",
    ),
    q="<p>Which impact criterion asks whether the impact is part of the company's strategy and purpose?</p>",
    alternativer=[
        R("Intentional"),
        F("Material", "Material asks how relevant the impact is to the value drivers."),
        F("Transformational", "Transformational asks whether the company drives major change."),
        F("Scalable", "Scalable is a characteristic of intangibles in Haskel and Westlake."),
    ],
    kort="<p><b>Intentional.</b> Is the impact a deliberate choice, part of strategy and purpose?</p>",
    full="<p>The three impact criteria: material (how relevant is the impact to sales, profits, investment and cost of capital?), intentional (is the impact a deliberate choice, part of strategy and purpose?) and transformational (does the company drive major change for the better through its business model, technology, scale or standards?). Oatly is intentional: it presents the shift from dairy to plant-based diets as a central ambition.</p>"
         "<p><b>Remember:</b> deliberate and part of purpose = intentional.</p>",
)

statisk(
    "bm-vd08", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a firm whose technology changes a whole sector. Decide on which impact criterion it scores highest.",
        "Material: relevance to value drivers. Intentional: a deliberate choice, part of strategy and purpose. Transformational: driving major change through business model, technology, scale or standards.",
        "<p>Ask what the scenario stresses: the firm's profits, its intentions or the change in the sector.</p>",
    ),
    q="<p>A firm's low-cost technology becomes the industry standard and changes how the whole sector produces. On which impact criterion does it score highest?</p>",
    alternativer=[
        R("Transformational"),
        F("Material", "Material is about relevance to the firm's own value drivers. The scenario stresses change in the sector."),
        F("Intentional", "Intentional is about whether the impact is deliberate. The scenario says nothing about intent."),
        F("Measurable", "Whether impact can be measured is a separate question after the three criteria."),
    ],
    kort="<p><b>Transformational.</b> The company drives major change through technology and standards.</p>",
    full="<p>The transformational criterion asks whether the company drives major change for the better through its business model, technology, scale or standards. A technology that becomes the industry standard changes how the whole sector produces, far beyond the firm itself. For Oatly the question is whether it shifts diets at scale. Its lost market share shows that a strong impact story is not enough.</p>"
         "<p><b>Remember:</b> change across the sector through technology or standards = transformational.</p>",
)

# ---------------------------------------------------------------- intangible assets vs intangible resources

statisk(
    "bm-vk12", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the difference between intangible assets and intangible resources.",
        "Intangible assets, such as goodwill, show up in the balance sheet. Intangible resources, such as human capital, do not.",
        "<p>Sort the alternatives into tangible, intangible on the balance sheet and intangible off it.</p>",
    ),
    q="<p>Which of these is an intangible resource rather than an intangible asset?</p>",
    alternativer=[
        R("Employee know-how"),
        F("Goodwill", "Goodwill is the standard example of an intangible asset: it is on the balance sheet."),
        F("Capitalised software", "Capitalised software is recorded in the balance sheet, so it is an intangible asset."),
        F("Factory buildings", "Buildings are tangible assets."),
    ],
    kort="<p><b>Employee know-how.</b> It is human capital, which creates value but does not show up in the balance sheet.</p>",
    full="<p>The key distinction: intangible assets (for example goodwill) show up in the balance sheet, while intangible resources (for example human capital) do not. Employee know-how, brand trust and culture are intangible resources. They explain why most listed firms are priced above book value. Much of what sustainability changes, such as employee motivation, sits here.</p>"
         "<p><b>Remember:</b> on the balance sheet = asset. Off it = resource.</p>",
)

statisk(
    "bm-vd09", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario is an analyst who values a firm from its balance sheet only. Find what she misses.",
        "Intangible assets such as goodwill show up in the balance sheet. Intangible resources such as human capital do not.",
        "<p>Ask which alternative is missing from the balance sheet of a services firm.</p>",
    ),
    q="<p>An analyst values a consultancy using only its balance sheet. Which source of value is she most likely to miss?</p>",
    alternativer=[
        R("Its human capital"),
        F("Its goodwill", "Goodwill is an intangible asset recorded in the balance sheet."),
        F("Its cash holdings", "Cash is on the balance sheet."),
        F("Its office equipment", "Equipment is a tangible asset on the balance sheet."),
    ],
    kort="<p><b>Its human capital.</b> An intangible resource that does not show up in the balance sheet. It is the main asset of a consultancy.</p>",
    full="<p>As economies shift to services, value moves from tangible assets to intangibles such as human capital, processes and data. This matters most in R&amp;D-intense sectors and in services such as consultancy. Human capital is an intangible resource: it does not show up in the balance sheet. An analysis of the accounts alone therefore misses much of the value, which is one reason firms trade above book value.</p>"
         "<p><b>Remember:</b> the balance sheet misses intangible resources.</p>",
)

# ---------------------------------------------------------------- material vs immaterial issues (Khan, Serafeim and Yoon)

janei(
    "bm-vj11", tema="forretningsmodell",
    q="<p>Does Khan, Serafeim and Yoon's (2016) evidence support focusing sustainability analysis on the issues material to each industry?</p>",
    ja=True,
    felle="<p>Only performance on material issues is linked to outperformance, so material issues are where the analysis pays off.</p>",
    kort="<p><b>Yes.</b> Firms with good ratings on material issues outperform. Performance on immaterial issues does not matter for returns.</p>",
    full="<p>Khan, Serafeim and Yoon (2016) compare firms with good and poor ratings on material and immaterial sustainability issues. Firms with good ratings on material issues significantly outperform those with poor ratings. On immaterial issues there is no such difference. An analyst should therefore concentrate on the issues that are material for the industry, as the SASB Materiality Map sets out.</p>"
         "<p><b>Remember:</b> material issues pay, immaterial ones do not.</p>",
    hjelp=hjelp3(
        "The question is about what Khan, Serafeim and Yoon imply for sustainability analysis.",
        "The study separates performance on material issues from performance on immaterial issues and links each to stock returns.",
        "<p>Ask which kind of issue the study links to returns.</p>",
    ),
)

janei(
    "bm-vj12", tema="forretningsmodell",
    q="<p>According to Khan, Serafeim and Yoon (2016), is a high ESG score across every issue enough to expect outperformance?</p>",
    ja=False,
    felle="<p>A broad score mixes material and immaterial issues. Only performance on material issues is linked to outperformance.</p>",
    kort="<p><b>No.</b> What matters is performance on material issues. Good performance on immaterial issues is not linked to outperformance.</p>",
    full="<p>Khan, Serafeim and Yoon (2016) find that firms performing well on material sustainability issues outperform, while performance on immaterial issues does not matter. A high score built partly on immaterial issues says little about future returns. This is why the trap \"good ESG pays\" is wrong as stated: only good performance on what is material for the industry is linked to outperformance.</p>"
         "<p><b>Remember:</b> not good ESG in general, good ESG on material issues.</p>",
    hjelp=hjelp3(
        "The question is about what kind of sustainability performance Khan, Serafeim and Yoon link to returns.",
        "The study distinguishes material from immaterial issues.",
        "<p>Ask whether a score across every issue separates the two.</p>",
    ),
)

statisk(
    "bm-vd10", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario is a rating method that ignores industry differences. Judge it using Khan, Serafeim and Yoon.",
        "The study finds that good performance on material sustainability issues is linked to outperformance, while performance on immaterial issues is not.",
        "<p>Ask what happens to a score when issues that do not matter for an industry get the same weight as those that do.</p>",
    ),
    q="<p>A rating agency scores every firm on the same long list of issues, whatever its industry. Given Khan, Serafeim and Yoon (2016), what is the main weakness?</p>",
    alternativer=[
        R("Immaterial issues dilute the link to returns"),
        F("It ignores the firm's governance", "Nothing says governance is left out. The problem is weighting every issue the same."),
        F("It uses too few issues", "The list is already long. The problem is relevance, not length."),
        F("It rates firms too often", "Rating frequency is not what the study is about."),
    ],
    kort="<p><b>Immaterial issues dilute the link to returns.</b> Only material issues are linked to outperformance. Materiality also differs by industry.</p>",
    full="<p>Khan, Serafeim and Yoon (2016) find that firms with good ratings on material sustainability issues outperform, while performance on immaterial issues does not matter. Which issues are material differs by industry, as the SASB Materiality Map shows. A rating that gives the same weight to every issue in every industry mixes signal with noise, so it predicts returns less well than one built on material issues.</p>"
         "<p><b>Remember:</b> weight issues by industry materiality.</p>",
)

# ---------------------------------------------------------------- pathways to materiality

statisk(
    "bm-vk13", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about what moves a sustainability issue towards financial materiality in Rogers and Serafeim.",
        "Issues often start as externalities that everyone ignores. Awareness grows, some firms respond and laws and regulations may follow, so the issue starts to affect firms financially.",
        "<p>Find the alternative that is part of this process.</p>",
    ),
    q="<p>Which of these moves a sustainability issue along the pathway to financial materiality?</p>",
    alternativer=[
        R("Growing stakeholder awareness"),
        F("Falling interest rates", "Interest rates are not part of how an issue becomes material."),
        F("A switch to dual-class shares", "Dual-class shares concern voting rights, not the materiality of an issue."),
        F("Higher asset turnover", "Asset turnover is a DuPont ratio."),
    ],
    kort="<p><b>Growing stakeholder awareness.</b> As awareness grows, firms respond and regulation may follow.</p>",
    full="<p>Rogers and Serafeim describe pathways by which sustainability issues become financially material. An issue often starts as an externality that everyone turns a blind eye to. As awareness grows and some firms deviate from that equilibrium, firms begin to respond voluntarily. In the end laws and regulations may force all firms to take the issue into account. At that point it affects cash flows.</p>"
         "<p><b>Remember:</b> ignored, then noticed, then regulated.</p>",
)

statisk(
    "bm-vk14", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the later stages of the pathways to materiality in Rogers and Serafeim.",
        "An issue starts as an ignored externality. Awareness grows and some firms respond voluntarily. In the final stage something forces all firms to take the issue into account.",
        "<p>Ask what can force every firm in an industry to act on an issue.</p>",
    ),
    q="<p>Along the pathways to materiality, an issue often becomes clearly material once:</p>",
    alternativer=[
        R("Laws and regulations force firms to act"),
        F("Investors stop paying attention to it", "Less attention moves an issue away from materiality, not towards it."),
        F("Firms move it off the balance sheet", "The balance sheet is not what decides materiality."),
        F("Most firms first ignore it", "Being ignored is the starting point of the pathway, not the end."),
    ],
    kort="<p><b>Laws and regulations force firms to act.</b> Then the issue affects every firm's costs and cash flows.</p>",
    full="<p>Rogers and Serafeim's pathways to materiality start with an issue that exists but is ignored, often an externality. As awareness grows and some firms deviate, others respond voluntarily. In the end laws and regulations may be made that force companies to incorporate the issue in their operations. Materiality is therefore not fixed, which is why firms such as CCBJH keep reviewing their material issues.</p>"
         "<p><b>Remember:</b> regulation is often the last step to full materiality.</p>",
)

statisk(
    "bm-vd11", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes how an issue's importance to firms changes. Decide what it illustrates.",
        "Materiality is not fixed. Rogers and Serafeim describe how issues move from being ignored to affecting firms financially as awareness and regulation grow.",
        "<p>Compare how much the issue mattered to firms at the start and at the end.</p>",
    ),
    q="<p>Plastic packaging was long ignored by investors. After public campaigns and new rules, it now raises packaging firms' costs. What does this illustrate?</p>",
    alternativer=[
        R("A pathway to financial materiality"),
        F("An issue staying immaterial for the industry", "The issue now raises costs, so it has become material."),
        F("Impact materiality replacing financial materiality", "The issue has become financially material as well, not instead."),
        F("Goodwill being written down", "Goodwill is an accounting item, not the subject of the scenario."),
    ],
    kort="<p><b>A pathway to financial materiality.</b> An ignored issue becomes financially material as awareness and regulation grow.</p>",
    full="<p>Rogers and Serafeim describe pathways by which sustainability issues become financially material to corporations and their investors. Plastic packaging fits: first an externality investors ignored, then public campaigns raised awareness and new rules made firms pay. An issue that was immaterial for an industry can become material later, which is why materiality assessments must be reviewed.</p>"
         "<p><b>Remember:</b> materiality moves over time.</p>",
)

# ---------------------------------------------------------------- stakeholder analysis

statisk(
    "bm-vk15", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the three steps of stakeholder analysis.",
        "First all potential stakeholders are found, then they are grouped into types, then they are ranked with an interest versus power matrix.",
        "<p>Match sorting into internal and external to one of the steps.</p>",
    ),
    q="<p>In stakeholder analysis, sorting stakeholders into internal and external groups is the step of:</p>",
    alternativer=[
        R("Categorising"),
        F("Identifying", "Identifying is finding all the people, groups and organizations affected."),
        F("Prioritising", "Prioritising uses the interest versus power matrix."),
        F("Mapping impacts", "The stakeholder impact map shows how the company helps or hurts each stakeholder, a separate tool."),
    ],
    kort="<p><b>Categorising.</b> Internal versus external, grouped into types.</p>",
    full="<p>Stakeholder analysis has three steps. Identify all potential stakeholders: people, groups or organizations affected by the product or project. Categorise them: internal versus external, grouped into types. Prioritise them with an interest versus power matrix. The stakeholder impact map (Schoenmaker and Schramade, 2017) is a separate tool that shows goals and how the company helps or hurts each stakeholder.</p>"
         "<p><b>Remember:</b> identify, categorise, prioritise.</p>",
)

janei(
    "bm-vj13", tema="forretningsmodell",
    q="<p>Are suppliers usually classed as internal stakeholders?</p>",
    ja=False,
    felle="<p>Suppliers are outside the firm. Employees are the typical internal stakeholder group.</p>",
    kort="<p><b>No.</b> Suppliers are external stakeholders. Employees are the typical internal group.</p>",
    full="<p>In the categorising step of stakeholder analysis, stakeholders are split into internal and external groups and then into types. Employees are internal stakeholders. Suppliers, customers, governments and communities are external. Oatly, for example, lists suppliers as a stakeholder group it engages with to drive the food shift and mitigate supply chain risks.</p>"
         "<p><b>Remember:</b> employees inside, suppliers outside.</p>",
    hjelp=hjelp3(
        "The question is about the categorising step of stakeholder analysis.",
        "Stakeholders are sorted into internal and external groups.",
        "<p>Ask whether a supplier is part of the firm or outside it.</p>",
    ),
)

# ---------------------------------------------------------------- strategy elements (Hambrick and Fredrickson)

janei(
    "bm-vj14", tema="forretningsmodell",
    q="<p>In Hambrick and Fredrickson (2001), do arenas describe how the company will win against rivals?</p>",
    ja=False,
    felle="<p>How the company wins the marketplace is the differentiators element. Arenas are about where it will be active.</p>",
    kort="<p><b>No.</b> Arenas answer in which markets the company will be active. Differentiators answer how it can win.</p>",
    full="<p>Hambrick and Fredrickson (2001) list what a strategy must contain. Arenas: in which markets will the company be active? Vehicles: how will it get there? Differentiators: how can it win in the marketplace? Staging: what is the speed and sequence of moves? Economic logic: how will returns be obtained? Arenas and differentiators are easy to swap because both concern the market.</p>"
         "<p><b>Remember:</b> arenas = where. Differentiators = how to win.</p>",
    hjelp=hjelp3(
        "The question is about the arenas element in Hambrick and Fredrickson's strategy framework.",
        "The five elements answer where to be active, how to get there, how to win, the speed and sequence of moves and how returns are obtained.",
        "<p>Ask which of these five questions arenas answers.</p>",
    ),
)

statisk(
    "bm-vk16", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the five elements a strategy must contain in Hambrick and Fredrickson (2001).",
        "Arenas, vehicles, differentiators, staging and economic logic each answer one question about the strategy.",
        "<p>Find the element about how money is made.</p>",
    ),
    q="<p>Which element of a strategy answers how the company will obtain its returns?</p>",
    alternativer=[
        R("Economic logic"),
        F("Differentiators", "Differentiators answer how the company can win the marketplace."),
        F("Vehicles", "Vehicles answer how the company will get there."),
        F("Arenas", "Arenas answer in which markets the company will be active."),
    ],
    kort="<p><b>Economic logic.</b> How will returns be obtained?</p>",
    full="<p>Hambrick and Fredrickson (2001): arenas (which markets), vehicles (how to get there), differentiators (how to win), staging (speed and sequence of moves) and economic logic (how returns will be obtained). For Oatly the economic logic shifted: rivals drove margins down, so its 2025 priorities centred on cost efficiency to make returns possible at all.</p>"
         "<p><b>Remember:</b> economic logic = how the returns come.</p>",
)

statisk(
    "bm-vd12", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a strategic choice. Place it among Hambrick and Fredrickson's five elements.",
        "Arenas: which markets. Vehicles: how to get there, for example by building, partnering or acquiring. Differentiators: how to win. Staging: speed and sequence. Economic logic: how returns are obtained.",
        "<p>Separate the first decision (which market) from the second (the means of entry).</p>",
    ),
    q="<p>A drinks maker has chosen to enter Asia. It now decides to get there by acquiring a local producer rather than building plants. Which strategy element is this second decision about?</p>",
    alternativer=[
        R("Vehicles"),
        F("Arenas", "Arenas cover the first decision: which market to be active in."),
        F("Staging", "Staging is the speed and sequence of moves, not the means of entry."),
        F("Differentiators", "Differentiators are about how to win customers once there."),
    ],
    kort="<p><b>Vehicles.</b> How the company will get to the chosen market: build, partner or acquire.</p>",
    full="<p>In Hambrick and Fredrickson (2001) arenas say where the company will be active and vehicles say how it will get there. Choosing Asia is an arena decision. Choosing to acquire a local producer instead of building plants is a vehicle decision. Oatly's vehicle for entering the US was partnering with specialty coffee shops in New York.</p>"
         "<p><b>Remember:</b> where = arenas, by what means = vehicles.</p>",
)

# ---------------------------------------------------------------- value drivers and free cash flow

statisk(
    "bm-vk17", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the difference between operating cash flow and free cash flow.",
        "Operating cash flow is the cash the business generates from operations. Free cash flow is what remains after something the business needs to keep going and growing.",
        "<p>Ask what a firm must spend before cash is free for its investors.</p>",
    ),
    q="<p>Free cash flow differs from operating cash flow in that free cash flow:</p>",
    alternativer=[
        R("Deducts the investment the business needs"),
        F("Adds new borrowing to operating cash", "Borrowing is financing. Free cash flow is about operations minus investment."),
        F("Is measured before operating costs", "Both measures come after operating costs."),
        F("Leaves out capital spending", "It is the other way round: free cash flow subtracts capital spending."),
    ],
    kort="<p><b>Deducts the investment the business needs.</b> FCF = operating cash flow minus capital expenditure and other needed investment.</p>",
    full="<p>Operating cash flow (OCF) is the cash the business generates from its operations. Free cash flow (FCF) is what is left after paying for the investment the business needs, such as capital expenditure and working capital. The value driver questions ask how much of profit is converted into FCF and what explains the conversion rate. The goal of the analysis is to assess a company's ability to sustainably generate free cash flows.</p>"
         "<p><b>Remember:</b> FCF = OCF minus needed investment.</p>",
)

janei(
    "bm-vj15", tema="forretningsmodell",
    q="<p>Can a carbon tax reduce a firm's free cash flow through higher tax payments?</p>",
    ja=True,
    felle="<p>Taxes are a component of free cash flow. Sustainability rules such as a carbon tax can change what a firm pays.</p>",
    kort="<p><b>Yes.</b> Sustainability can affect every part of free cash flow, including taxes through a carbon tax.</p>",
    full="<p>Sustainability can affect free cash flow through each component. Revenues can fall with consumer boycotts. Margins can shrink when costs rise to cut emissions. Taxes can rise with a carbon tax or rules on water and toxic waste. Capital expenditure rises when a firm buys cleaner machines. Inventory and depreciation can change with climate risks. That is how ESG enters valuation through free cash flow.</p>"
         "<p><b>Remember:</b> ESG reaches FCF through revenues, costs, taxes, capex, working capital and depreciation.</p>",
    hjelp=hjelp3(
        "The question is about how sustainability can affect the components of free cash flow.",
        "Free cash flow depends on revenues, margins, taxes, capital expenditure, net working capital and depreciation.",
        "<p>Ask which component a carbon tax changes.</p>",
    ),
)

janei(
    "bm-vj16", tema="forretningsmodell",
    q="<p>Does sales growth that comes from price rises show that a firm is winning market share?</p>",
    ja=False,
    felle="<p>Market share gains show up in volume. Growth from pricing says nothing about winning customers from rivals.</p>",
    kort="<p><b>No.</b> Growth in volume shows rising demand or market share taken from rivals. Price-driven growth does not.</p>",
    full="<p>The value driver questions ask how important volume and pricing are as components of sales growth. Volume growth means the company is good at boosting demand or at seizing market share from competitors. Price growth can mean pricing power, but it does not show more customers and can even raise antitrust concerns. Separating the two tells you whether growth is likely to last.</p>"
         "<p><b>Remember:</b> volume = demand and market share. Price = pricing, not share.</p>",
    hjelp=hjelp3(
        "The question is about the components of sales growth as a value driver.",
        "Sales growth can be split into a volume component and a pricing component, which say different things.",
        "<p>Ask which component reflects selling more units than rivals.</p>",
    ),
)

statisk(
    "bm-vk18", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about which component of free cash flow a consumer boycott hits first.",
        "Free cash flow is built from revenues, margins, taxes, capital expenditure, net working capital and depreciation. Sustainability can affect each of them.",
        "<p>Ask what customers who refuse to buy change first.</p>",
    ),
    q="<p>A consumer boycott of a firm with a poor sustainability record would hit free cash flow first through:</p>",
    alternativer=[
        R("Lower revenues"),
        F("Higher depreciation", "Depreciation changes when physical assets are hit, not when customers stop buying."),
        F("Lower tax rates", "A boycott does not lower the tax rate."),
        F("Lower capital spending", "Lower capex would raise free cash flow. A boycott acts through sales."),
    ],
    kort="<p><b>Lower revenues.</b> Customers who boycott stop buying, so sales fall.</p>",
    full="<p>Sustainability affects free cash flow through its components. A firm that does badly on sustainability may face consumer boycotts that reduce revenue. Cutting emissions may raise costs and squeeze margins, at least in the short run. A carbon tax raises tax payments. Cleaner machines raise capital expenditure. Climate change can change inventory needs and depreciation.</p>"
         "<p><b>Remember:</b> boycott = revenue channel.</p>",
)

# ---------------------------------------------------------------- company purpose (nytt begrep)

janei(
    "bm-vj17", tema="forretningsmodell",
    q="<p>When judging long-term value creation, should an analyst check whether a firm's strategy is consistent with its purpose?</p>",
    ja=True,
    felle="<p>The closing questions of the analysis ask exactly this, together with whether the strategy addresses the most material ESG issues.</p>",
    kort="<p><b>Yes.</b> The LTVC step asks whether the strategy is consistent with the company's purpose and takes the material ESG issues into account.</p>",
    full="<p>The sustainability analysis starts with purpose: the company's raison d'être, how it creates value for society and how it gets paid for that value. The analysis closes by asking whether the strategy takes the most material ESG issues into account and whether it is consistent with the purpose. Schoenmaker and Schramade's first LTVC guideline says purpose should be a key part of corporate strategy.</p>"
         "<p><b>Remember:</b> strategy should fit the purpose.</p>",
    hjelp=hjelp3(
        "The question is about how purpose is used at the end of the analysis.",
        "The last step of the analysis asks whether the strategy addresses the material ESG issues and how it relates to the purpose.",
        "<p>Ask whether a strategy that ignores the purpose supports long-term value creation.</p>",
    ),
)

janei(
    "bm-vj18", tema="forretningsmodell",
    q="<p>Is a company's purpose mainly about how it will beat rivals in its markets?</p>",
    ja=False,
    felle="<p>Beating rivals is competitive position and the differentiators element of strategy. Purpose is about the company's reason to exist.</p>",
    kort="<p><b>No.</b> Purpose is the company's raison d'être: how it creates value for society and how it gets paid for that value.</p>",
    full="<p>Purpose opens the sustainability analysis. It asks for the company's raison d'être: in what way it creates value for society and how it gets paid for that value creation. Oatly, for example, states that its drive to help people and the planet comes before the reckless pursuit of profit. How the firm beats rivals is a separate question, answered by competitive position and the differentiators in its strategy.</p>"
         "<p><b>Remember:</b> purpose = why the firm exists, not how it beats rivals.</p>",
    hjelp=hjelp3(
        "The question is about what a company's purpose describes.",
        "Purpose is the company's raison d'être. Competitive position and strategy are separate parts of the analysis.",
        "<p>Ask whether purpose looks at rivals or at society.</p>",
    ),
)

janei(
    "bm-vj19", tema="forretningsmodell",
    q="<p>Is a company's purpose the same thing as its customer value proposition?</p>",
    ja=False,
    felle="<p>The two answer different questions. The value proposition is about the job the product does for customers. Purpose is about the firm's value for society.</p>",
    kort="<p><b>No.</b> The customer value proposition helps customers do a job. Purpose is the firm's raison d'être and its value for society.</p>",
    full="<p>The customer value proposition is a component of the business model in Johnson et al. (2008): it helps customers perform a job that alternative offerings do not address. Purpose belongs to the sustainability analysis: the company's raison d'être, how it creates value for society and how it gets paid for that value. A firm can have a strong value proposition and a weak purpose, or the reverse.</p>"
         "<p><b>Remember:</b> value proposition = for customers. Purpose = for society.</p>",
    hjelp=hjelp3(
        "The question is about the difference between purpose and the customer value proposition.",
        "The value proposition is part of the business model. Purpose opens the sustainability analysis.",
        "<p>Ask whom each concept is about: customers or society.</p>",
    ),
)

statisk(
    "bm-vk19", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the order of the sustainability analysis.",
        "The sustainability analysis has three parts. Stakeholder analysis and materiality analysis come second and third.",
        "<p>Ask what the analyst must know about the company before asking who its stakeholders are.</p>",
    ),
    q="<p>Which step opens the sustainability analysis, before stakeholder and materiality analysis?</p>",
    alternativer=[
        R("Company purpose"),
        F("Impact assessment", "The impact step comes after the sustainability analysis."),
        F("DuPont analysis", "The DuPont formula belongs to the value drivers in the business model part."),
        F("Long-term value creation", "LTVC is the last step of the whole analysis."),
    ],
    kort="<p><b>Company purpose.</b> Purpose, then stakeholder analysis, then materiality analysis.</p>",
    full="<p>The business model analysis has four parts: business model, sustainability analysis, impact and long-term value creation. The sustainability analysis has three steps: company purpose (raison d'être), stakeholder analysis and materiality analysis. Purpose comes first because it says what value the company creates for society, which frames who its stakeholders are and which issues are material.</p>"
         "<p><b>Remember:</b> purpose, stakeholders, materiality.</p>",
)

statisk(
    "bm-vk20", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the questions asked when analysing a company's purpose.",
        "Purpose is the company's raison d'être. The analysis asks about the value the company creates beyond its own profits and how it is paid for it.",
        "<p>Match each alternative to purpose, competitive position, stakeholder analysis or value drivers.</p>",
    ),
    q="<p>Which question belongs to analysing a company's purpose?</p>",
    alternativer=[
        R("How does it create value for society?"),
        F("How strong is its competitive edge over rivals?", "This is competitive position, part of the business model analysis."),
        F("Which stakeholders have most power?", "This is the prioritising step of stakeholder analysis."),
        F("How flexible is its cost base?", "This is a value driver question about margins."),
    ],
    kort="<p><b>How does it create value for society?</b> And how does it get paid for that value creation?</p>",
    full="<p>The purpose questions are: what is the company's purpose or raison d'être, in what way does it create value for society and how does it get paid for that value creation? They link the company's contribution to society with its business model. Competitive edge, stakeholder power and cost flexibility belong to other parts of the analysis.</p>"
         "<p><b>Remember:</b> purpose asks about value for society and how the firm is paid for it.</p>",
)

statisk(
    "bm-vd13", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario is a company statement. Decide which concept it sets out.",
        "Purpose is a company's raison d'être: how it creates value for society. The customer value proposition, profit formula and economic logic answer other questions.",
        "<p>Ask whether the statement is about customers' jobs, earning money or the company's reason to exist.</p>",
    ),
    q="<p>A dairy-alternative maker says its reason to exist is to deliver nutrition with minimal environmental impact, ahead of the pursuit of profit. This statement sets out its:</p>",
    alternativer=[
        R("Purpose"),
        F("Customer value proposition", "The value proposition is the job a product does for customers better than rivals, not the firm's reason to exist."),
        F("Profit formula", "The profit formula is about revenue model, cost structure and margins. The statement puts profit second."),
        F("Economic logic", "Economic logic is how returns will be obtained, an element of strategy."),
    ],
    kort="<p><b>Purpose.</b> The company's raison d'être and the value it aims to create for society.</p>",
    full="<p>Purpose opens the sustainability analysis: the company's raison d'être, how it creates value for society and how it gets paid for that. Oatly's statement is the example: to deliver products with maximum nutritional value and minimal environmental impact, with its drive to help people and the planet coming before the reckless pursuit of profit. The analysis later checks whether the strategy is consistent with that purpose.</p>"
         "<p><b>Remember:</b> reason to exist and value for society = purpose.</p>",
)

# ---------------------------------------------------------------- top-down vs bottom-up sustainability (nytt begrep)

janei(
    "bm-vj20", tema="forretningsmodell",
    q="<p>In the top-down versus bottom-up rating, does a score of 1 mean the company is very well positioned?</p>",
    ja=False,
    felle="<p>The scale runs the other way: 1 is very weak and 5 is very well positioned.</p>",
    kort="<p><b>No.</b> The scale is 5 = very well positioned, 4 above average, 3 average, 2 below average, 1 very weak.</p>",
    full="<p>In the materiality analysis the analyst rates the company on top-down sustainability (the exposure of its sector) and bottom-up sustainability (how well the company itself manages the issues), placing it in a cell of a table. Each dimension is scored from 1 (very weak) to 5 (very well positioned), with 3 as average. The scores are explained in words.</p>"
         "<p><b>Remember:</b> 5 is best, 1 is weakest.</p>",
    hjelp=hjelp3(
        "The question is about the scale used to rate top-down and bottom-up sustainability.",
        "Each dimension gets a score from 1 to 5, with 3 as average.",
        "<p>Ask which end of the scale is the good one.</p>",
    ),
)

janei(
    "bm-vj21", tema="forretningsmodell",
    q="<p>Is the top-down versus bottom-up rating part of the materiality analysis of a company?</p>",
    ja=True,
    felle="<p>The rating comes in the materiality analysis, after the material ESG factors have been identified.</p>",
    kort="<p><b>Yes.</b> The materiality analysis ends by rating the company on top-down and bottom-up sustainability.</p>",
    full="<p>The materiality analysis identifies the most material ESG factors, records how the company performs on each, whether it gives a competitive (dis)advantage and how it might affect the value drivers. It then asks about long-term trends and places the company in a table of top-down sustainability (sector exposure) against bottom-up sustainability (the company's own management of the issues), each scored 1 to 5.</p>"
         "<p><b>Remember:</b> top-down versus bottom-up closes the materiality analysis.</p>",
    hjelp=hjelp3(
        "The question is about where the top-down versus bottom-up rating sits in the analysis of a company.",
        "The analysis goes from business model to sustainability analysis (purpose, stakeholders, materiality) to impact and long-term value creation.",
        "<p>Ask which step deals with ESG factors and how the company and its sector are exposed to them.</p>",
    ),
)

janei(
    "bm-vj22", tema="forretningsmodell",
    q="<p>Is bottom-up sustainability the same as impact materiality?</p>",
    ja=False,
    felle="<p>Bottom-up sustainability rates how well the company manages its issues. Impact materiality is a lens for deciding which issues count.</p>",
    kort="<p><b>No.</b> Bottom-up sustainability rates the company's own management of the issues. Impact materiality is the inside-out view of which issues are material.</p>",
    full="<p>Impact materiality (GRI) is one of the two lenses that decide which sustainability issues are material: the inside-out effect of the firm on the economy, environment and people. Bottom-up sustainability is a rating: how well the company itself manages its issues, scored 1 to 5 against top-down sustainability, the exposure of its sector. One chooses the issues, the other rates performance on them.</p>"
         "<p><b>Remember:</b> materiality picks the issues, bottom-up rates the firm's handling of them.</p>",
    hjelp=hjelp3(
        "The question is about the difference between a materiality lens and a sustainability rating.",
        "Impact materiality helps decide which issues are material. Bottom-up and top-down sustainability are scores given to the company.",
        "<p>Ask whether each concept selects issues or rates the company.</p>",
    ),
)

statisk(
    "bm-vk21", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about what bottom-up sustainability measures.",
        "The rating has two dimensions: one looks at the sector the company is in, the other at the company itself.",
        "<p>Ask which alternative is about the company's own actions.</p>",
    ),
    q="<p>Bottom-up sustainability rates:</p>",
    alternativer=[
        R("How well the company manages its own issues"),
        F("How material an issue is to the firm's investors", "This is financial materiality, a way to select issues."),
        F("How the company affects society", "This is impact materiality, a way to select issues."),
        F("How the board oversees the CEO", "This is board monitoring, a governance practice."),
    ],
    kort="<p><b>How well the company manages its own issues.</b> Top-down sustainability rates the exposure of its sector.</p>",
    full="<p>The materiality analysis rates a company on two dimensions. Top-down sustainability looks at the sector: how exposed it is to sustainability issues and trends. Bottom-up sustainability looks at the company itself: how well it manages those issues. Each is scored from 1 (very weak) to 5 (very well positioned). Bottom-up is probably the more common approach, but both are useful.</p>"
         "<p><b>Remember:</b> bottom-up = the company itself.</p>",
)

statisk(
    "bm-vk22", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about what a top-down view of a company's sustainability looks at.",
        "Top-down and bottom-up are the two dimensions of the rating. One starts from the wider setting the company operates in.",
        "<p>Ask which alternative is about the company's setting rather than its own policies.</p>",
    ),
    q="<p>Which of these belongs to a top-down view of a company's sustainability?</p>",
    alternativer=[
        R("Its industry's exposure to carbon rules"),
        F("Its whistleblower policy", "A whistleblower policy is the company's own practice, a governance topic."),
        F("Its gross margin", "Gross margin is a value driver, not a sustainability rating."),
        F("Its own effect on customers and communities", "The firm's effect on customers is an impact question."),
    ],
    kort="<p><b>Its industry's exposure to carbon rules.</b> Top-down looks at the sector, bottom-up at the company itself.</p>",
    full="<p>Top-down sustainability rates the exposure of the company's sector to sustainability issues, such as carbon regulation for a steelmaker. Bottom-up sustainability rates how well the company itself manages those issues. The analyst places the company in a table with a score from 1 to 5 on each. A firm can sit in an exposed sector and still manage its issues well.</p>"
         "<p><b>Remember:</b> top-down = the sector's exposure.</p>",
)

statisk(
    "bm-vd14", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a firm in an exposed sector that handles its issues well. Decide on which dimension it scores well.",
        "Top-down sustainability rates the exposure of the sector. The other dimension rates how well the company itself manages the issues.",
        "<p>Separate what the sector faces from what the firm does.</p>",
    ),
    q="<p>An analyst rates a steelmaker. Its sector faces heavy carbon exposure, but the firm leads its peers in cutting emissions. On which dimension does it score well?</p>",
    alternativer=[
        R("Bottom-up sustainability"),
        F("Top-down sustainability", "Top-down rates the sector's exposure, which is heavy here, so it scores poorly."),
        F("Financial materiality", "Financial materiality selects issues, it does not score the firm."),
        F("Impact materiality", "Impact materiality selects issues, it does not score the firm."),
    ],
    kort="<p><b>Bottom-up sustainability.</b> The firm's own management of emissions is strong, while its sector is exposed.</p>",
    full="<p>Top-down sustainability rates the company's sector: steel is heavily exposed to carbon rules, so the top-down score is low. Bottom-up sustainability rates how well the company itself manages the issues: leading peers in cutting emissions gives a high score. The table places the company in the cell where the two meet. Weak top-down and strong bottom-up can describe a leader in a hard sector.</p>"
         "<p><b>Remember:</b> sector = top-down, own management = bottom-up.</p>",
)

# ---------------------------------------------------------------- materiality assessment and matrix (nytt begrep)

statisk(
    "bm-vk23", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about how SASB assesses the materiality of an issue.",
        "SASB asks two questions. One is how important the issue is to stakeholders. The other is the issue's potential to positively or negatively impact three things in the organization.",
        "<p>Recall the three things an issue can affect in SASB's first question.</p>",
    ),
    q="<p>SASB assesses an issue's materiality partly by its potential to affect a firm's growth, cost or:</p>",
    alternativer=[
        R("Trust"),
        F("Taxes", "Taxes are a component of free cash flow, not one of the three in SASB's question."),
        F("Voting rights", "Voting rights are a shareholder governance topic."),
        F("Leverage", "Leverage is a DuPont ratio."),
    ],
    kort="<p><b>Trust.</b> Growth, cost or trust, plus how important the issue is to stakeholders.</p>",
    full="<p>SASB assesses the materiality of an issue with two questions. What is the potential of the issue to positively or negatively impact organizational growth, cost or trust? How important is the issue to stakeholders? The SASB Materiality Map sets out the result by industry. Firms often show their own assessment as a materiality matrix with impact on the business on one axis and importance to stakeholders on the other.</p>"
         "<p><b>Remember:</b> SASB: growth, cost or trust plus importance to stakeholders.</p>",
)

statisk(
    "bm-vk24", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about the two axes of a materiality matrix.",
        "A materiality matrix places each sustainability issue on two scales. One of them is the issue's importance to stakeholders.",
        "<p>Ask what the other axis must measure for the matrix to show financial relevance.</p>",
    ),
    q="<p>A materiality matrix ranks issues by their importance to stakeholders and by their:</p>",
    alternativer=[
        R("Impact on the business"),
        F("Effect on board diversity", "Board diversity is a governance practice, not an axis of the matrix."),
        F("Share of total emissions", "Emissions are one issue in the matrix, not one of its axes."),
        F("Cost to measure", "Measurement cost is not one of the axes."),
    ],
    kort="<p><b>Impact on the business.</b> Issues high on both axes, in the top right corner, are the most material.</p>",
    full="<p>Firms often show their materiality assessment as a materiality matrix. One axis is the impact of the issue on the business, from low to very high. The other is its importance or impact on stakeholders. Unilever's example puts agricultural sourcing, water and deforestation in the top right corner, high on both. Farm animal welfare is high for stakeholders but lower for the business.</p>"
         "<p><b>Remember:</b> matrix axes: impact on business and importance to stakeholders.</p>",
)

statisk(
    "bm-vk25", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The question is about which topics fall under the G in a materiality analysis.",
        "Environmental topics include energy, water and waste. Social topics include employees, gender balance and health and safety. Governance topics include business conduct, ethics and related policies.",
        "<p>Sort the alternatives into E, S and G.</p>",
    ),
    q="<p>Which of these is a governance topic in a materiality analysis?</p>",
    alternativer=[
        R("Whistleblower policy"),
        F("Water use per litre", "Water use is an environmental topic."),
        F("Energy intensity", "Energy intensity is an environmental topic."),
        F("Gender balance in leadership", "Gender balance is a social topic."),
    ],
    kort="<p><b>Whistleblower policy.</b> Governance topics include business conduct and ethics, anti-bribery, whistleblower and sanctions policies and a code of conduct.</p>",
    full="<p>A materiality analysis covers E, S and G topics. Oatly's environmental topics include energy intensity, factory water use and waste. Its social topics include a co-worker index, leadership and gender distribution and health and safety. Governance topics that can be added: business conduct and ethics guidelines, anti-bribery and corruption policy, whistleblower policy, sanctions policy and a code of conduct.</p>"
         "<p><b>Remember:</b> policies on conduct, bribery and whistleblowing = G.</p>",
)

janei(
    "bm-vj23", tema="forretningsmodell",
    q="<p>Are the issues in the top right corner of a materiality matrix the least material ones?</p>",
    ja=False,
    felle="<p>The top right corner holds the issues that rank high on both axes, which makes them the most material.</p>",
    kort="<p><b>No.</b> The top right corner holds issues with high impact on both the business and stakeholders: the most material.</p>",
    full="<p>A materiality matrix plots issues by their impact on the business and their importance to stakeholders. Issues in the top right corner rank high on both, so they are the most material. In Unilever's example these are agricultural sourcing, water and deforestation. Issues that rank high on only one axis, such as farm animal welfare for Unilever, sit elsewhere.</p>"
         "<p><b>Remember:</b> top right = most material.</p>",
    hjelp=hjelp3(
        "The question is about how to read a materiality matrix.",
        "The matrix has impact on the business on one axis and importance to stakeholders on the other, both rising away from the origin.",
        "<p>Ask how an issue in the top right corner scores on each axis.</p>",
    ),
)

janei(
    "bm-vj24", tema="forretningsmodell",
    q="<p>Can the Sustainable Development Goals be used to help identify a company's material issues?</p>",
    ja=True,
    felle="<p>The SDGs are suggested as a tool in materiality analysis: ask which goal each topic relates to.</p>",
    kort="<p><b>Yes.</b> The 17 SDGs can help identify material issues, by asking which goals a topic helps or hurts.</p>",
    full="<p>Identifying material issues is the core of materiality analysis. Besides the SASB Materiality Map, the UN's 17 Sustainable Development Goals are a useful source: for each topic the analyst can ask which goal it relates to. The SDGs come back in the impact step, which asks which SDGs the company helps achieve and which negative SDG exposures it has.</p>"
         "<p><b>Remember:</b> SDGs help find material issues and assess impact.</p>",
    hjelp=hjelp3(
        "The question is about tools for identifying material issues.",
        "Materiality analysis can draw on the SASB Materiality Map and on a UN framework of 17 goals.",
        "<p>Ask whether a list of global goals can point to issues that matter for a company.</p>",
    ),
)

statisk(
    "bm-vd15", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario follows the materiality analysis after a material issue has been found. Decide what comes next.",
        "For each of the most material ESG factors, the analyst records how the company performs on it, whether it gives a competitive (dis)advantage and how it might affect something central to valuation.",
        "<p>Ask how a material issue is linked back to the company's value.</p>",
    ),
    q="<p>A food company finds deforestation is among its most material ESG issues. What should the analysis record about this issue next?</p>",
    alternativer=[
        R("How it might affect the value drivers"),
        F("Its share of the firm's goodwill", "Goodwill is an accounting item from acquisitions, not part of the materiality table."),
        F("Its place in the interest versus power matrix", "That matrix prioritises stakeholders, not issues."),
        F("Its effect on shareholder voting rights", "Voting rights are a governance practice, not part of the table."),
    ],
    kort="<p><b>How it might affect the value drivers.</b> Together with how the company performs on it and whether it gives a competitive (dis)advantage.</p>",
    full="<p>Once the most material ESG factors are identified, the analysis fills in a table for each: how the company performs on it, whether the company derives a competitive (dis)advantage from it and how it might affect the value drivers (sales growth, margins, capital and cash flows). This links materiality back to the goal of the whole analysis: the company's ability to sustainably generate free cash flows.</p>"
         "<p><b>Remember:</b> material issue, then performance, competitive effect and value drivers.</p>",
)
