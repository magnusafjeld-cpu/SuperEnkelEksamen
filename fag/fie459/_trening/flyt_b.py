# -*- coding: utf-8 -*-
"""Flyt FIE459, pakke B: nye eksamenslike spørsmål som fyller hullene i begrepslista.
   Temaer: stakeholder (forelesning 4), governance (5) og forretningsmodell (6).
   Korte flervalg (-kNN), ja/nei (-jNN) og del III-stil (-dNN: kort scenario eller
   skille mellom nære begreper). Begrepet hvert spørsmål tester står i _begrep_b.json.
   Spesifikasjon: docs/fie459-eksempelstil-spek.md § 8."""
from trening_lib import *  # noqa: F401,F403

# ============================================================ STAKEHOLDER (forelesning 4)

statisk(
    "stk-k13", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Friedman's shareholder view sets a goal for managers and a limit on how they may pursue it.",
        "Friedman's sentence has two halves. The first says what managers should maximise. The second names what they must conform to while doing it.",
        "<p>Recall the second half of Friedman's sentence as Hart and Zingales quote it.</p>",
    ),
    q="<p>Friedman (1970) says managers should make as much money as possible while conforming to:</p>",
    alternativer=[
        R("The basic rules of the society"),
        F("The interests of all stakeholders", "This is the stakeholder view that Friedman argues against."),
        F("Their shareholders' social preferences", "Following shareholders' social preferences is Hart and Zingales's proposal, not Friedman's limit."),
        F("The duties of a federal charter", "A federal charter is part of the proposed Accountable Capitalism Act."),
    ],
    kort="<p><b>The basic rules of the society.</b> Both those embodied in law and those embodied in ethical custom.</p>",
    full="<p>Friedman (1970) is the old view: the social responsibility of business is to increase its profits. The limit is in the second half of his sentence, as Hart and Zingales quote it: managers should make as much money as possible while conforming to the basic rules of the society, both law and ethical custom. The shareholder view is narrow about the goal, not about the means. Lecture 4.</p>"
         "<p><b>Remember:</b> Friedman: profit within the basic rules of the society.</p>",
)

statisk(
    "stk-k14", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "Lecture 4 opens with two answers to the purpose of business and labels them by age.",
        "One view says managers should make decisions that maximise shareholder value. The other says firms are also responsible for employees, creditors, customers, suppliers, the community and the environment.",
        "<p>Ask which of the two views came first in the lecture's timeline.</p>",
    ),
    q="<p>Which theory is the \"old view\" of the purpose of business?</p>",
    alternativer=[
        R("Shareholder theory"),
        F("Stakeholder theory", "The lecture puts this under the new view, also called the stakeholder society."),
        F("Shareholder welfare maximisation", "This is the later proposal of Hart and Zingales (2017)."),
        F("The pie-growing mentality", "This is Edmans (2020), shown at the end of the debate."),
    ],
    kort="<p><b>Shareholder theory.</b> The old view is Friedman (1970): managers should make decisions that maximise shareholder value.</p>",
    full="<p>Lecture 4 sets two views against each other. The old view is shareholder theory, Friedman (1970): the social responsibility of business is to increase its profits. The new view is stakeholder theory or the stakeholder society: firms are also responsible for other stakeholders, although their interests may be misaligned. Hart and Zingales and Edmans come later as ways out of the debate.</p>"
         "<p><b>Remember:</b> old view = shareholder theory (Friedman). New view = stakeholder theory (Freeman).</p>",
)

statisk(
    "stk-k15", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "Edward Freeman's stakeholder theory says businesses exist to do more than make money for shareholders.",
        "Freeman's slide says firms function best and serve the greater good when their actions reflect what is best for a group that he lists: employees, suppliers, the community, partners and shareholders.",
        "<p>Check each alternative against Freeman's list. Does it keep everyone on the list and does it leave the choice to managers?</p>",
    ),
    q="<p>In Freeman's stakeholder theory, businesses function best when their actions reflect:</p>",
    alternativer=[
        R("What is best for all stakeholders"),
        F("What is best for stakeholders other than shareholders", "Freeman's list ends with \"and, of course, shareholders\". Stakeholder theory does not remove the owners."),
        F("What the most powerful stakeholders want", "Ranking stakeholders by power is the interest versus power matrix from lecture 6, not Freeman's objective."),
        F("The stakeholders that managers choose to count", "Leaving the choice of stakeholders to corporate leaders is Bebchuk and Tallarita's criticism of stakeholderists."),
    ],
    kort="<p><b>What is best for all stakeholders.</b> Employees, suppliers, the community, partners and, of course, shareholders.</p>",
    full="<p>Edward Freeman's stakeholder theory: businesses exist to do more than just make profits for shareholders. They function best and serve the greater good when their actions reflect what is best for all stakeholders: employees, suppliers, the community, partners and shareholders. Shareholders are on the list, so stakeholder theory widens the set rather than removing the owners. Critics such as Bebchuk and Tallarita say stakeholderists leave it to managers to decide which groups count.</p>"
         "<p><b>Remember:</b> Freeman: what is best for all stakeholders, shareholders included.</p>",
)

statisk(
    "stk-k16", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "The Business Roundtable statement opens lecture 4 as the example of the new view.",
        "About 200 chief executives of large US companies signed a statement that redefined the purpose of a corporation. The signatories argued in terms of long-term value.",
        "<p>Ask which groups the statement names and whether shareholders are still among them.</p>",
    ),
    q="<p>The Business Roundtable statement redefined the purpose of a corporation as:</p>",
    alternativer=[
        R("Serving all its stakeholders"),
        F("Increasing its profits", "This is the title of Friedman (1970), the old view the statement moves away from."),
        F("Serving stakeholders other than shareholders", "The statement keeps shareholders among the groups a corporation serves."),
        F("Maximising shareholder welfare", "This is Hart and Zingales (2017), not the Business Roundtable."),
    ],
    kort="<p><b>Serving all its stakeholders.</b> Customers, employees, suppliers, communities and shareholders, signed by about 200 CEOs.</p>",
    full="<p>About 200 CEOs signed the Business Roundtable statement that the purpose of a corporation is to serve all its stakeholders, shareholders included. The signatories argued in terms of long-term value: Jamie Dimon said investing in workers and communities is the only way to be successful over the long term. Critics answered with accountability (Jensen, Mehrotra and Morck, Bebchuk and Tallarita), law (the Harvard Law School Forum) and hypocrisy.</p>"
         "<p><b>Remember:</b> Business Roundtable: the purpose of a corporation is to serve all stakeholders.</p>",
)

statisk(
    "stk-k17", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "One criticism of the Business Roundtable statement in lecture 4 is hypocrisy. It is quoted from an attorney who advised shareholder petitioners.",
        "The quote says it is hard to see how some companies can reconcile their commitment to stakeholders with what they finance.",
        "<p>Ask which activity of some signatories clashes with a commitment to stakeholders and the climate.</p>",
    ),
    q="<p>Critics saw hypocrisy in the Business Roundtable statement because some signatories:</p>",
    alternativer=[
        R("Fund major fossil fuel development"),
        F("Cut imports after supplier incidents", "This is the finding of Bisetti et al. (2024) about US importers, not a criticism of the statement."),
        F("Replaced customer-service agents with AI", "This is the Klarna case, a separate discussion in lecture 4."),
        F("Moved sustainability into long-term pay", "This is the Starbucks case from lecture 5. It answers a criticism rather than raising one."),
    ],
    kort="<p><b>Fund major fossil fuel development.</b> That makes them major financiers of climate change, which is hard to reconcile with serving all stakeholders.</p>",
    full="<p>Lecture 4 shows several criticisms of the Business Roundtable statement. One is hypocrisy. Sanford Lewis, an attorney who advised shareholder petitioners, said some of the companies are funding major amounts of fossil fuel development, so it is hard to see how they can reconcile their commitment to stakeholders with being major financiers of climate change. The other criticisms are about accountability and law.</p>"
         "<p><b>Remember:</b> hypocrisy: stakeholder pledge, fossil fuel funding.</p>",
)

statisk(
    "stk-k18", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Mehrotra and Morck are one of the three academic critics of the Business Roundtable statement.",
        "They compare two objectives: one gives a clear yardstick for performance and the other gives self-interested insiders broader scope for private benefits extraction.",
        "<p>Decide which phrase they attach to stakeholder welfare and which to shareholder value.</p>",
    ),
    q="<p>Mehrotra and Morck (2017) describe stakeholder welfare maximisation as:</p>",
    alternativer=[
        R("An ill-defined charge"),
        F("A bright line", "This is their phrase for the other objective, shareholder value maximisation."),
        F("A fiduciary duty", "Fiduciary duty is the Harvard Law School Forum's legal point about directors and shareholders."),
        F("A disciplining mechanism", "Bebchuk and Tallarita use this term for financial performance, which a stakeholder orientation weakens."),
    ],
    kort="<p><b>An ill-defined charge.</b> It gives self-interested insiders broader scope for private benefits extraction.</p>",
    full="<p>Mehrotra and Morck (2017) say shareholder value maximisation constitutes a bright line to evaluate performance, whereas stakeholder welfare maximisation is an ill-defined charge that gives self-interested insiders broader scope for private benefits extraction. The usual mistake is to swap the two phrases. Jensen (2002) makes a related point about managers designing their own objective functions.</p>"
         "<p><b>Remember:</b> Mehrotra and Morck: shareholder value is a bright line, stakeholder welfare an ill-defined charge.</p>",
)

statisk(
    "stk-k19", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "The Accountable Capitalism Act is a US proposal shown in lecture 4 to write stakeholder duties into law.",
        "The proposal concerns very large American corporations. It would make them a \"United States corporation\" whose directors must consider all corporate stakeholders.",
        "<p>Separate the US proposal from the European rules on worker representation and from board practices in lecture 5.</p>",
    ),
    q="<p>Under the proposed Accountable Capitalism Act, very large US corporations would need to obtain:</p>",
    alternativer=[
        R("A federal charter"),
        F("A corporate assembly", "A corporate assembly is the Norwegian exception to mandatory employee board representation."),
        F("A lead independent director", "This is a board monitoring practice from lecture 5."),
        F("A supervisory board that is half workers", "This is the German rule for firms with over 2,000 employees."),
    ],
    kort="<p><b>A federal charter.</b> It obliges directors to consider the interests of all corporate stakeholders.</p>",
    full="<p>The proposed Accountable Capitalism Act would require very large American corporations to obtain a federal charter as a \"United States corporation\", which obliges directors to consider all stakeholders. Workers would elect at least 40% of the board, share sales by directors would be restricted, political spending would need approval from 75% of directors and shareholders and the charter could be revoked after repeated, egregious illegal conduct. Germany and Norway instead mandate worker representation on boards.</p>"
         "<p><b>Remember:</b> Accountable Capitalism Act: federal charter and workers elect 40% of the board.</p>",
)

statisk(
    "stk-k20", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Hart and Zingales want firms to follow what their shareholders care about. The question asks for their practical remedy.",
        "They argue that shareholder welfare and market value are not the same. They propose a way for shareholders' preferences to reach corporate decisions.",
        "<p>Ask which tool lets shareholders express social preferences without leaving the firm.</p>",
    ),
    q="<p>To make companies maximise shareholder welfare, Hart and Zingales (2017) propose letting shareholders:</p>",
    alternativer=[
        R("Vote on the broad outlines of corporate policy"),
        F("Elect at least 40% of the board", "This is the right the Accountable Capitalism Act would give workers."),
        F("Sue directors who ignore stakeholders", "Lawsuits are not their remedy. Their tool works inside the company."),
        F("Sell their shares in polluting firms", "Hart and Zingales argue against divestment and prefer invest and engage."),
    ],
    kort="<p><b>Vote on the broad outlines of corporate policy.</b> A voter who might be pivotal feels responsible, which counters amoral drift.</p>",
    full="<p>Hart and Zingales (2017) conclude that shareholder welfare and market value are not the same and that one way to facilitate maximising welfare is to let shareholders vote on the broad outlines of corporate policy. If activities are separable, government has internalised the externality or shareholders are not prosocial, the vote simply returns Friedman's answer. They also prefer invest and engage to divestment.</p>"
         "<p><b>Remember:</b> Hart and Zingales: vote on corporate policy, invest and engage.</p>",
)

statisk(
    "stk-k21", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Edmans ends lecture 4 with a definition of purpose framed as a question.",
        "Edmans contrasts pie-splitting with pie-growing and argues that companies can deliver both purpose and profit.",
        "<p>Each alternative is a question from the course. Find the one about the company's contribution to the world.</p>",
    ),
    q="<p>Edmans (2020) defines purpose as the answer to which question?</p>",
    alternativer=[
        R("How is the world a better place by your company being here?"),
        F("On whose behalf should a company be run? Why?", "This is the group discussion question that opens lecture 4."),
        F("How will returns be obtained?", "This is economic logic in Hambrick and Fredrickson's strategy framework (lecture 6)."),
        F("Is it legally correct or necessary?", "This is the Harvard Law School Forum's question about the Business Roundtable statement."),
    ],
    kort="<p><b>How is the world a better place by your company being here?</b> That is Edmans's definition of purpose in \"Grow the Pie\".</p>",
    full="<p>Edmans (2020), \"Grow the Pie: How Great Companies Deliver Both Purpose and Profit\", defines purpose as the answer to the question: how is the world a better place by your company being here? He contrasts a pie-splitting mentality, where value is fixed, with a pie-growing mentality, where companies can deliver both purpose and profit. The lecture shows him next to Hart and Zingales.</p>"
         "<p><b>Remember:</b> Edmans: purpose = how the world is better because your company exists.</p>",
)

statisk(
    "stk-k22", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Lecture 4 uses supply chains to show that problems travel between firms.",
        "One slide shows that firm performance suffers when its exposure to heat increases. The slide then names a second group whose results fall too.",
        "<p>Ask which party sits downstream of a firm in the supply chain.</p>",
    ),
    q="<p>When a firm's exposure to extreme heat increases, what also drops?</p>",
    alternativer=[
        R("Its customers' operating income"),
        F("Its imports from foreign suppliers", "Falling imports come from a different study, Bisetti et al. (2024), after E&amp;S incidents at suppliers."),
        F("Its job applicants' wage bids", "Wage bids belong to the employee field experiment on CSR."),
        F("Its board's independence", "Board independence is a governance practice from lecture 5."),
    ],
    kort="<p><b>Its customers' operating income.</b> The firm's performance suffers and the damage is passed on to its customers.</p>",
    full="<p>In the supply chain part of lecture 4, firm performance suffers when its exposure to heat increases and its customers' operating income also drops. The same section shows Nestlé stopping purchases of untraceable Brazilian soybeans from Cargill and US firms cutting imports by around 30% after E&amp;S incidents at foreign suppliers (Bisetti et al., 2024). The point is that stakeholders are linked along the chain.</p>"
         "<p><b>Remember:</b> heat exposure hurts the firm and its customers.</p>",
)

janei(
    "stk-j06", tema="stakeholder",
    q="<p>Did Friedman (1970) argue that stakeholder theory lets managers design their own objective functions?</p>",
    ja=False,
    felle="<p>The author is wrong. This critique of stakeholder theory belongs to one of the three academic critics of the Business Roundtable statement.</p>",
    kort="<p><b>No.</b> That is Jensen (2002). Friedman (1970) is the shareholder view that business should increase its profits.</p>",
    full="<p>Jensen (2002) argues that stakeholder theory allows managers to design their own objective functions and run firms in their own interests, because a measurable objective (shareholder value) is replaced by a less measurable one (stakeholder value). Friedman (1970) wrote decades earlier and stands for the shareholder view. The two names are easy to mix because both defend shareholder value, but the objective function phrase is Jensen's.</p>"
         "<p><b>Remember:</b> own objective functions = Jensen, not Friedman.</p>",
    hjelp=hjelp3(
        "The question tests whether you can match a critique of stakeholder theory to its author.",
        "Lecture 4 shows three academic critics of the Business Roundtable statement, each with a key phrase. Friedman is shown earlier, as the old view.",
        "<p>Recall who uses the phrase about objective functions.</p>",
    ),
)

janei(
    "stk-j07", tema="stakeholder",
    q="<p>Do Hart and Zingales (2017) argue that shareholders care about other things than money?</p>",
    ja=True,
    felle="<p>This is their starting point. Shareholders are ordinary people who also internalise externalities in private life.</p>",
    kort="<p><b>Yes.</b> Because shareholders care about other things than money, the firm should consider their preferences when it makes decisions.</p>",
    full="<p>Hart and Zingales (2017) keep Friedman's premise that the firm serves its shareholders, but they note that shareholders care about other things than money. In private life they buy electric cars or fair-trade coffee. If social implications are non-separable from the business decision, the firm should consider shareholders' preferences. That is why they say maximise shareholder welfare, not market value.</p>"
         "<p><b>Remember:</b> Hart and Zingales: shareholders care about more than money.</p>",
    hjelp=hjelp3(
        "The question is about the starting point of Hart and Zingales's argument on lecture 4's slide.",
        "The slide lists three points under \"Maximizing Shareholder Welfare\": non-separability, what shareholders care about and considering their preferences.",
        "<p>Recall the middle point on that slide.</p>",
    ),
)

janei(
    "stk-j08", tema="stakeholder",
    q="<p>Did the Harvard Law School Forum call the Business Roundtable statement necessary to protect directors' decisions?</p>",
    ja=False,
    felle="<p>The Forum said the opposite: directors' decisions are already protected, which makes the statement superfluous.</p>",
    kort="<p><b>No.</b> The Forum called the statement unnecessary, because the business judgement rule already protects directors who meet their duties of care and loyalty.</p>",
    full="<p>The Harvard Law School Forum on Corporate Governance asked whether the statement is legally correct or necessary. It is legally incorrect, because Delaware directors owe a fiduciary duty to the shareholders. It is also unnecessary: the business judgement rule presumes directors' decisions are in the best interests of the corporation if they have discharged their duties of care and loyalty, so they can already do what the statement intends.</p>"
         "<p><b>Remember:</b> Forum: legally incorrect and unnecessary.</p>",
    hjelp=hjelp3(
        "The Harvard Law School Forum judged the Business Roundtable statement on two points: legal correctness and necessity.",
        "A legal principle already presumes directors' decisions are in the corporation's best interests if they met their duties of care and loyalty.",
        "<p>Ask whether the statement adds protection that directors lacked.</p>",
    ),
)

janei(
    "stk-j09", tema="stakeholder",
    q="<p>In Norway, is employee board representation mandatory in companies with more than 200 employees, unless a corporate assembly exists?</p>",
    ja=True,
    felle="<p>This is the lecture's Norwegian rule. The lower threshold of 30 employees only gives employees the right to elect representatives.</p>",
    kort="<p><b>Yes.</b> Under the Companies Act, employees may elect board representatives above 30 employees and it becomes mandatory above 200, unless a corporate assembly exists.</p>",
    full="<p>Lecture 4 lists worker representation rules. Norway: under the Companies Act, employees may elect board representatives in firms with more than 30 employees and it becomes mandatory in companies with more than 200 employees, unless a corporate assembly exists. Germany: one-third of the supervisory board above 500 employees and half above 2,000. Sweden has its Board Representation Act.</p>"
         "<p><b>Remember:</b> Norway: may above 30, must above 200.</p>",
    hjelp=hjelp3(
        "The question is about the Norwegian rule on employees on boards in lecture 4.",
        "The Norwegian rule has two thresholds: one where employees may elect representatives and one where it becomes mandatory.",
        "<p>Match 200 employees to one of the two thresholds.</p>",
    ),
)

statisk(
    "stk-d01", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes what can happen when a firm's objective is hard to measure. Lecture 4 attaches this warning to a named critic.",
        "One critic says stakeholder theory lets managers design their own objective functions, because a measurable objective is replaced by a less measurable one.",
        "<p>Drop the authors who defend a position in the debate and keep the one who criticises stakeholder theory.</p>",
    ),
    q="<p>A board pledges to serve all stakeholders but sets no weights. The CEO now defends every decision as good for some group, so the owners cannot tell whether he has failed. Which author warned of this?</p>",
    alternativer=[
        R("Jensen (2002)"),
        F("Friedman (1970)", "Friedman argues for profit within the rules of society. Lecture 4 does not show him criticising stakeholder theory."),
        F("Edmans (2020)", "Edmans argues that companies can deliver both purpose and profit. He is not a critic of the stakeholder view."),
        F("Hart and Zingales (2017)", "They argue for shareholder welfare. Their concern is market value, not managers escaping a vague objective."),
    ],
    kort="<p><b>Jensen (2002).</b> Stakeholder theory lets managers design their own objective functions and run firms in their own interests.</p>",
    full="<p>Jensen (2002) argues that a stakeholder orientation can increase agency costs by replacing a measurable objective (shareholder value) with a less measurable one (stakeholder value). With no list of stakeholders and no weights, almost any decision can be defended, so nobody is accountable. That is the CEO in the scenario. Mehrotra and Morck and Bebchuk and Tallarita make related points, which is why they are not among the alternatives.</p>"
         "<p><b>Remember:</b> Jensen: a vague objective lets managers set their own objective.</p>",
)

statisk(
    "stk-d02", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "The scenario tests Friedman's separation argument as Hart and Zingales discuss it.",
        "Friedman says: let companies make money and let individuals and governments deal with externalities. Hart and Zingales accept this in one kind of case and reject it in another.",
        "<p>Ask whether the shareholders can undo the harm themselves with the profit they receive.</p>",
    ),
    q="<p>A retailer earns high profits from a product that harms the public. If it paid the profits out, shareholders funding campaigns against the harm could not undo it. For Hart and Zingales, this case shows that:</p>",
    alternativer=[
        R("Friedman's separation argument breaks down"),
        F("Charity is best left to shareholders", "Leaving charity to shareholders works when the activity is separable, which is not this case."),
        F("The firm should maximise its market value", "Hart and Zingales argue against market value as the objective."),
        F("The damage is separable from the profit", "The scenario says the opposite: paying out the profit cannot undo the damage."),
    ],
    kort="<p><b>Friedman's separation argument breaks down.</b> Profit and damage are non-separable, so shareholders cannot fix the harm with the money afterwards.</p>",
    full="<p>Friedman's separation argument says companies should make money and leave externalities to individuals and governments. Hart and Zingales agree when the social activity is separable, as with charity. It fails when profit and damage are non-separable, tied together by the firm's business. Their example is Walmart selling high-capacity magazines: giving shareholders the profit to spend on gun control might not be as efficient as not selling them at all. The scenario is the same kind of case.</p>"
         "<p><b>Remember:</b> non-separable damage: Friedman's separation fails.</p>",
)

statisk(
    "stk-d03", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "Hart and Zingales are often confused with stakeholder theorists. The question asks what sets them apart.",
        "Stakeholder theory asks the firm to serve all stakeholders. Hart and Zingales ask the firm to maximise shareholder welfare and agree with Friedman for separable activities.",
        "<p>Ask who the firm ultimately answers to in each view.</p>",
    ),
    q="<p>Which statement correctly distinguishes Hart and Zingales (2017) from stakeholder theory?</p>",
    alternativer=[
        R("They keep shareholders as the party the firm serves"),
        F("They ask managers to balance stakeholders' interests", "Balancing all stakeholders is stakeholder theory itself, so it cannot be the difference."),
        F("They reject Friedman for every kind of activity", "They agree with Friedman for separable activities such as corporate charity."),
        F("They make market value the firm's objective", "Their title says the opposite: shareholder welfare, not market value."),
    ],
    kort="<p><b>They keep shareholders as the party the firm serves.</b> They widen what shareholders want, not whom the firm serves.</p>",
    full="<p>Hart and Zingales (2017) are not stakeholder theorists. They keep Friedman's premise that the firm should serve its shareholders and change only what that means: shareholders care about other things than money, so the firm should follow their preferences, including social ones. Stakeholder theory instead asks the firm to serve employees, suppliers, communities and others in their own right. For separable activities Hart and Zingales even agree with Friedman.</p>"
         "<p><b>Remember:</b> Hart and Zingales: shareholders still rule, but their welfare is wider than money.</p>",
)

statisk(
    "stk-d04", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "The question asks what Hart and Zingales add to Friedman. Some alternatives belong to Friedman, some to stakeholder theory.",
        "Hart and Zingales keep the shareholder as the party the firm serves and agree with Friedman for separable activities such as charity. They reject equating shareholder welfare with market value.",
        "<p>For each alternative, ask two things: do Hart and Zingales hold it and does Friedman hold it too?</p>",
    ),
    q="<p>Which of these is true of Hart and Zingales (2017) but not of Friedman (1970)?</p>",
    alternativer=[
        R("Shareholders' social preferences should guide company decisions"),
        F("Managers should balance the interests of all stakeholders", "This is stakeholder theory. Hart and Zingales keep shareholders as the party the firm serves."),
        F("Corporate charity is best done by the firm itself", "Hart and Zingales agree with Friedman here: charity is separable, so paying out profit for shareholders to donate is as good."),
        F("Externalities are best left to governments", "This is Friedman's own reply. Hart and Zingales say it fails when politics is inefficient or a goal is hard to regulate."),
    ],
    kort="<p><b>Shareholders' social preferences should guide company decisions.</b> Friedman counts only profit. Hart and Zingales count what shareholders care about.</p>",
    full="<p>Friedman (1970): increase profits within the basic rules of the society and leave externalities to individuals and governments. Hart and Zingales (2017) keep the shareholder as the principal and agree with Friedman for separable activities such as charity. What they add is that shareholders care about other things than money and that social implications are often non-separable, so the firm should consider shareholders' preferences when it makes decisions. Balancing all stakeholders is a different view, stakeholder theory.</p>"
         "<p><b>Remember:</b> Friedman: profit. Hart and Zingales: shareholders' preferences, social ones included.</p>",
)

statisk(
    "stk-d05", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "Lecture 4 lists three academic critics of the stakeholder statement. The question asks for a point that belongs to one of them only.",
        "One critic gave a longer list: who counts as a stakeholder, the many trade-offs with long-term shareholder value and the lack of a method to balance interests.",
        "<p>Match each alternative to its author, then keep the one that belongs to the critic named first.</p>",
    ),
    q="<p>Which point is made by Bebchuk and Tallarita (2020) but not by Jensen (2002)?</p>",
    alternativer=[
        R("Stakeholderists avoid saying which groups count as stakeholders"),
        F("Managers can design their own objective functions", "This is Jensen's own phrase, so it is true of him."),
        F("Shareholder value is a bright line for performance", "This is Mehrotra and Morck (2017), a third critic."),
        F("Delaware directors owe their duty to shareholders", "This is the Harvard Law School Forum's legal argument."),
    ],
    kort="<p><b>Stakeholderists avoid saying which groups count as stakeholders.</b> Bebchuk and Tallarita say this choice is left to corporate leaders.</p>",
    full="<p>Bebchuk and Tallarita (2020) say a stakeholder orientation insulates management from shareholders and reduces accountability. They add that stakeholderists have avoided determining which groups count, overlooked trade-offs with long-term shareholder value and given no method to balance the interests of different constituencies. All three are left to corporate leaders. Jensen (2002) makes the objective function point, Mehrotra and Morck the bright line point and the Forum the Delaware point.</p>"
         "<p><b>Remember:</b> Bebchuk and Tallarita: who counts, trade-offs and no method to balance.</p>",
)

statisk(
    "stk-d06", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "Hart and Zingales discuss what prosocial investors can achieve by selling the shares of polluting firms.",
        "Their argument assumes that some, but not all, investors are prosocial. They ask what the other investors do when the price of a divested stock falls.",
        "<p>Follow the shares: who buys them after the prosocial fund sells?</p>",
    ),
    q="<p>A prosocial pension fund sells its shares in a polluting firm to put pressure on it. Hart and Zingales expect this to achieve little. Why?</p>",
    alternativer=[
        R("Less prosocial investors buy the shares and restore the price"),
        F("Directors already owe duties to all stakeholders", "Under Delaware law, as the lecture presents it, directors owe their duty to shareholders."),
        F("Profit and damage are separable in polluting firms", "Separability decides whether Friedman's argument holds. It is not why divestment fails."),
        F("The business judgement rule protects the polluter", "The business judgement rule protects directors' decisions. It does not explain the price effect."),
    ],
    kort="<p><b>Less prosocial investors buy the shares and restore the price.</b> Unless prosocial wealth vastly exceeds selfish wealth, divestment has no lasting price effect.</p>",
    full="<p>Hart and Zingales argue that divestment is at best ineffective. When prosocial investors sell, investors who are not socially concerned buy the stock, attracted by the higher yield. They drive the price back. Unless prosocial investors hold vastly more wealth, divestment cannot move prices or the cost of capital for long. The stock also ends up with the least prosocial investors. They prefer invest and engage, with shareholder votes on the broad outlines of corporate policy.</p>"
         "<p><b>Remember:</b> Hart and Zingales: divestment hands the shares to others, so invest and engage.</p>",
)

statisk(
    "stk-d07", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "The scenario is the employee field experiment that lecture 4 uses to show how stakeholders respond to CSR.",
        "The experiment compares wage bids for the same job between a control group and a CSR treatment group.",
        "<p>Decide what a lower mean bid in the CSR group means for the firm's wage cost.</p>",
    ),
    q="<p>Two groups of job applicants bid wages for the same job. Only one group is told that the firm is socially responsible and its mean bid is lower. What does this suggest?</p>",
    alternativer=[
        R("Applicants accept lower pay at a socially responsible firm"),
        F("Socially responsible firms pay a wage premium", "This turns the result around. The CSR group bid lower, not higher."),
        F("Workers prefer firms that maximise profit", "The applicants who saw the CSR information asked for less, not more."),
        F("CSR information has no effect on wage bids", "The lecture says the two distributions are statistically different."),
    ],
    kort="<p><b>Applicants accept lower pay at a socially responsible firm.</b> The mean bid was significantly higher in the control group.</p>",
    full="<p>In the field experiment shown in lecture 4, the distributions of wage bids in the control group and the CSR treatment group are statistically different and the mean bid was significantly higher in the control group. The lecture concludes that applicants are willing to be paid less to take the same job in a socially responsible firm. Serving a social cause can therefore lower a cost that shareholders bear: employees are a stakeholder group that responds to CSR.</p>"
         "<p><b>Remember:</b> CSR firm: lower wage bids for the same job.</p>",
)

# ============================================================ GOVERNANCE (forelesning 5)

statisk(
    "gov-k13", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 gives an example of agency problems between a CEO and shareholders and ends it with one solution.",
        "CEOs bear a private cost of effort, may use company resources for personal benefit and may be more short-termist than shareholders. The slide's solution has two words in capitals: align the interests.",
        "<p>Ask which alternative ties the CEO's own wealth to what shareholders want.</p>",
    ),
    q="<p>In agency theory, a solution to misaligned interests between a CEO and shareholders is to:</p>",
    alternativer=[
        R("Give the CEO stocks or options"),
        F("Raise the CEO's fixed salary", "A fixed salary does not depend on firm value, so it does not align the CEO with shareholders."),
        F("Let workers elect 40% of the board", "This is the proposed US Accountable Capitalism Act from lecture 4."),
        F("Move the CEO onto the audit committee", "Board committees are part of board monitoring and should be independent of the CEO."),
    ],
    kort="<p><b>Give the CEO stocks or options.</b> The slide's solution is to align the interests. Conditioning pay on EBIT is an alternative.</p>",
    full="<p>Lecture 5's example: CEOs and shareholders may have misaligned interests because effort is privately costly, the CEO may use company resources for personal benefit (private jets) and the CEO may be more short-termist. The solution is to align the interests, for example by giving the CEO stocks or options. An alternative is to condition compensation on EBIT. The costs owners bear to achieve this are agency costs.</p>"
         "<p><b>Remember:</b> CEO agency problem: align interests with stocks or options.</p>",
)

statisk(
    "gov-k14", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 defines corporate governance as a system with a purpose. The question asks what the system is designed to minimise.",
        "The definition names the parties: managers (agent) and investors (principal). It also adds that the system should prevent corporate fraud.",
        "<p>Ask which cost arises between an agent and a principal.</p>",
    ),
    q="<p>Corporate governance is the system of controls, regulations and incentives designed to minimise:</p>",
    alternativer=[
        R("Agency costs"),
        F("Negative externalities", "Externalities are costs imposed on third parties, the topic of lecture 3."),
        F("Transaction costs", "Transaction costs are not the target in lecture 5's definition."),
        F("Market volatility", "Volatility is a property of prices. The definition is about managers and investors."),
    ],
    kort="<p><b>Agency costs.</b> Between managers (agent) and investors (principal), while also preventing corporate fraud.</p>",
    full="<p>Lecture 5 defines corporate governance as the system of controls, regulations and incentives designed to minimise agency costs between managers (agent) and investors (principal) and prevent corporate fraud. It should mitigate the conflict from the separation of ownership and control without unduly burdening managers with the risk of the firm. It is a system of checks and balances that trades off costs and benefits.</p>"
         "<p><b>Remember:</b> corporate governance minimises agency costs.</p>",
)

statisk(
    "gov-k15", tema="governance", type="fakta",
    hjelp=hjelp3(
        "Lecture 5 quotes the OECD Principles of Corporate Governance on the purpose of corporate governance.",
        "The OECD says governance helps build an environment needed for long-term investment, financial stability and business integrity.",
        "<p>Recall the three words that describe that environment. The question gives the first two.</p>",
    ),
    q="<p>According to the OECD, corporate governance helps build an environment of trust, transparency and:</p>",
    alternativer=[
        R("Accountability"),
        F("Profitability", "Profitability is not part of the OECD quote. The quote is about the environment governance builds, not about returns."),
        F("Liquidity", "Liquidity appears in lecture 5 in Schoenmaker and Schramade's guidelines, not in the OECD quote."),
        F("Independence", "Independence is a board monitoring practice, not part of the OECD quote."),
    ],
    kort="<p><b>Accountability.</b> Trust, transparency and accountability, necessary for long-term investment, financial stability and business integrity.</p>",
    full="<p>According to the OECD Principles of Corporate Governance, the purpose of corporate governance is \"to help build an environment of trust, transparency and accountability necessary for fostering long-term investment, financial stability and business integrity, thereby supporting stronger growth and more inclusive societies\". Accountability links back to the agency problem: owners must be able to hold managers to account.</p>"
         "<p><b>Remember:</b> OECD: trust, transparency and accountability.</p>",
)

statisk(
    "gov-k16", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 sorts corporate governance practices into five groups, each named after what it protects or covers.",
        "Dual-class shares give some shares more votes than others, which affects how much say ordinary owners have.",
        "<p>Ask whose say a dual-class structure weakens, then find the group named after them.</p>",
    ),
    q="<p>Avoiding dual-class shares belongs to which group of corporate governance practices?</p>",
    alternativer=[
        R("Shareholder rights"),
        F("Board monitoring", "Board monitoring covers board leadership, independence, diversity and committees."),
        F("Compensation policies", "Compensation policies cover stock and option based executive pay."),
        F("Corporate culture", "Corporate culture covers compliance, ethics, anti-bribery policies and whistleblowing."),
    ],
    kort="<p><b>Shareholder rights.</b> The lecture lists avoiding dual-class shares and the right to propose resolutions under it.</p>",
    full="<p>The lecture's governance practices: board monitoring (CEO not chair or a lead independent director, independence, diversity, committees), compensation policies (stock and option based pay), shareholder rights (avoid dual-class shares, the right to propose resolutions), corporate culture (compliance and ethics, anti-bribery and corruption policies, whistleblowing) and transparency and accountability (lecture 7). Dual-class shares give insiders extra votes, so avoiding them protects ordinary shareholders.</p>"
         "<p><b>Remember:</b> dual-class shares and resolutions = shareholder rights.</p>",
)

statisk(
    "gov-k17", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 lists three benefits of governing sustainability issues. The question describes one of them.",
        "The three benefits concern the quality of decisions, exposure to controversies and confidence among banks and investors.",
        "<p>Match the description in the question to the benefit about controversies.</p>",
    ),
    q="<p>Being less likely to face controversies, penalties or legal action is which benefit of governing sustainability?</p>",
    alternativer=[
        R("Risk mitigation"),
        F("Improved capital flow", "This benefit is about confidence from banks and investors and a lower cost of capital."),
        F("Better decision making", "This benefit is about understanding stakeholders, risks and opportunities."),
        F("Market efficiency", "Market efficiency is the EMH and AMH debate, not one of the three benefits."),
    ],
    kort="<p><b>Risk mitigation.</b> The company may be less likely to be involved in controversies, which can lead to penalties or legal action.</p>",
    full="<p>Lecture 5 lists three benefits of governance of sustainability issues. Better decision making: understanding stakeholders, risks and opportunities leads to better decisions and higher firm value. Risk mitigation: fewer controversies, which in severe cases lead to penalties or legal action. Improved capital flow: more confidence from banks and investors, which may improve access to capital and reduce its cost.</p>"
         "<p><b>Remember:</b> fewer controversies = risk mitigation.</p>",
)

statisk(
    "gov-k18", tema="governance", type="fakta",
    hjelp=hjelp3(
        "Lecture 5 asks how to go from identifying externalities to acting on them. It lists forces that push the other way.",
        "Three forces maintain the status quo in finance as usual. One comes from companies, one from the relation between companies and investors and one from investors' behaviour.",
        "<p>Separate the forces that keep things as they are from the guidelines that try to change them.</p>",
    ),
    q="<p>Which of these is a force maintaining the status quo?</p>",
    alternativer=[
        R("Lobbying by incumbent companies"),
        F("Investor coalitions for long-term value creation", "This is one of Schoenmaker and Schramade's guidelines for change."),
        F("Stress-testing exposure to carbon-intensive assets", "This is the supervisory guideline, a push for change."),
        F("Transparent social and environmental reporting", "This is part of the guideline on lengthening horizons."),
    ],
    kort="<p><b>Lobbying by incumbent companies.</b> The other two forces are agency problems between companies and investors and investors' behavioural biases.</p>",
    full="<p>Finance as usual struggles to internalise externalities. Lecture 5 names three forces that maintain the status quo: lobbying by incumbent companies, agency problems between companies and investors and behavioural biases of investors such as chasing returns and herding. The three wrong alternatives come from Schoenmaker and Schramade's guidelines, which aim to change the system.</p>"
         "<p><b>Remember:</b> status quo forces: lobbying, agency problems and behavioural biases.</p>",
)

statisk(
    "gov-k19", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 lists three governance challenges of finance as usual: business ethics, public policy and contractual issues.",
        "Each sustainable model has its own list of challenges. The question names one challenge of finance as usual and asks what it says.",
        "<p>Ask what no contract can do, then drop the challenges that belong to SF 1.0 and SF 2.0.</p>",
    ),
    q="<p>In finance as usual, the \"contractual issues\" challenge is that contracts:</p>",
    alternativer=[
        R("Cannot incorporate all possible circumstances"),
        F("Leave managers unaccountable to owners", "This is the first challenge of the refined shareholder model (SF 1.0)."),
        F("Increase subjectivity and agency costs", "This is a challenge of the stakeholder model (SF 2.0)."),
        F("Cannot measure integrated value", "Measuring integrated value is a challenge of the stakeholder model (SF 2.0)."),
    ],
    kort="<p><b>Cannot incorporate all possible circumstances.</b> It is impossible to write every circumstance, externalities included, into contracts.</p>",
    full="<p>Finance as usual maximises shareholder value and faces three challenges. Business ethics: a narrow focus on shareholder value can create scope for morally dubious decisions. Public policy: major externalities are not fully incorporated in public policy. Contractual issues: it is impossible to incorporate all possible circumstances in contracts, including externalities. SF 1.0 and SF 2.0 have their own lists.</p>"
         "<p><b>Remember:</b> finance as usual: ethics, public policy and incomplete contracts.</p>",
)

statisk(
    "gov-k20", tema="governance", type="fakta",
    hjelp=hjelp3(
        "Schoenmaker and Schramade's guidelines governing sustainable finance include one on market efficiency and liquidity.",
        "That guideline wants a view of markets that better reflects newly recognised risks.",
        "<p>Recall the two market hypotheses in lecture 5 and which one the guideline wants to challenge the other with.</p>",
    ),
    q="<p>Schoenmaker and Schramade suggest challenging the efficient market hypothesis with the:</p>",
    alternativer=[
        R("Adaptive market hypothesis"),
        F("Lemons problem", "The lemons problem (Akerlof, 1970) illustrates adverse selection."),
        F("Business judgement rule", "The business judgement rule protects directors' decisions (lecture 4)."),
        F("Pie-growing mentality", "The pie-growing mentality is Edmans (2020) in lecture 4."),
    ],
    kort="<p><b>Adaptive market hypothesis.</b> It better reflects newly recognised risks such as carbon.</p>",
    full="<p>Schoenmaker and Schramade's guidelines governing sustainable finance: company perspective (LTVC), lengthening executive and investor horizons, investor engagement, market efficiency and liquidity and supervisory treatments. The fourth says: challenge the efficient market hypothesis with the adaptive market hypothesis, which better reflects newly recognised risks. Under the AMH (Lo, 2017), efficiency depends on how market participants adapt.</p>"
         "<p><b>Remember:</b> guideline on market efficiency: challenge EMH with AMH.</p>",
)

statisk(
    "gov-k21", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 sums up with what happens when the firm's objective is defined as stakeholder value maximisation.",
        "Such an objective increases subjectivity and room for manipulation. The slide gives two examples in brackets.",
        "<p>Ask which alternative is a way a firm can manipulate how its sustainability looks.</p>",
    ),
    q="<p>A stakeholder value objective adds room for manipulation, such as moral hazard and:</p>",
    alternativer=[
        R("Greenwashing"),
        F("Herding", "Herding is a behavioural bias of investors that maintains the status quo."),
        F("Jawboning", "Jawboning is engagement with companies, a form of shareholder voice."),
        F("Exit", "Exit is shareholders selling their shares, a governance mechanism."),
    ],
    kort="<p><b>Greenwashing.</b> The summary slide gives moral hazard and greenwashing as examples of manipulation.</p>",
    full="<p>Lecture 5 sums up in three steps. Focusing on stakeholder value can help firms create shareholder value, for example by internalising externalities ex ante. Defining the objective as stakeholder value maximisation can increase agency costs by increasing subjectivity and room for manipulation (moral hazard, greenwashing). The transition therefore requires careful rethinking of governance practices to ensure shareholder protection.</p>"
         "<p><b>Remember:</b> stakeholder value objective: more subjectivity, moral hazard and greenwashing.</p>",
)

janei(
    "gov-j06", tema="governance",
    q="<p>Does the principal-agent problem arise partly because the agent cannot be monitored efficiently or costlessly?</p>",
    ja=True,
    felle="<p>Costly monitoring is one of the three reasons lecture 5 gives. If the principal could watch everything for free, there would be little agency problem.</p>",
    kort="<p><b>Yes.</b> The agent has superior information, chooses behaviour after the contract and cannot be efficiently or costlessly monitored.</p>",
    full="<p>Lecture 5 gives three reasons the principal-agent problem arises. The agent often has superior information and expertise, which may be why the principal hired him. The agent can choose his behaviour after the contract has been established and can often conceal the outcome. The agent cannot be efficiently or costlessly monitored. Agency costs are what the principal pays to deal with these problems.</p>"
         "<p><b>Remember:</b> agency problem: better information, later choices and costly monitoring.</p>",
    hjelp=hjelp3(
        "The question is about why the principal-agent problem arises in lecture 5.",
        "The lecture lists three reasons: one about information, one about timing and one about watching the agent.",
        "<p>Check the question against the third reason.</p>",
    ),
)

janei(
    "gov-j07", tema="governance",
    q="<p>Is corporate governance a system of checks and balances that trades off costs and benefits?</p>",
    ja=True,
    felle="<p>This is the lecture's own wording. Good governance is value enhancing, but it also has costs.</p>",
    kort="<p><b>Yes.</b> Corporate governance is a system of checks and balances that trades off costs and benefits. Good governance is value enhancing.</p>",
    full="<p>Lecture 5 defines corporate governance as the system of controls, regulations and incentives designed to minimise agency costs and prevent corporate fraud. It adds that governance is a system of checks and balances that trades off costs and benefits. Good governance is value enhancing and something investors should strive for, but it should not unduly burden managers with the risk of the firm.</p>"
         "<p><b>Remember:</b> governance: checks and balances, costs against benefits.</p>",
    hjelp=hjelp3(
        "The question is about how lecture 5 describes corporate governance.",
        "The lecture defines governance as a system of controls, regulations and incentives and then says what kind of system it is.",
        "<p>Ask whether governance in the lecture is free or comes at a cost.</p>",
    ),
)

janei(
    "gov-j08", tema="governance",
    q="<p>Among corporate governance practices, does a whistleblowing procedure belong to board monitoring?</p>",
    ja=False,
    felle="<p>A whistleblowing procedure is listed in another group, next to compliance, ethics and anti-bribery policies.</p>",
    kort="<p><b>No.</b> A whistleblowing procedure belongs to corporate culture. Board monitoring covers leadership, independence, diversity and committees.</p>",
    full="<p>Lecture 5 lists board monitoring as board leadership (CEO not chair, otherwise a lead independent director), board independence, board diversity and board committees (remuneration, audit and nominating). Corporate culture covers compliance and ethics policies, anti-bribery and corruption policies and a whistleblowing procedure. The two groups are easy to mix because both aim to prevent misconduct.</p>"
         "<p><b>Remember:</b> whistleblowing = corporate culture, not board monitoring.</p>",
    hjelp=hjelp3(
        "The question is about which group of governance practices a whistleblowing procedure belongs to.",
        "Board monitoring is about the board itself: who leads it, how independent and diverse it is and its committees.",
        "<p>Ask whether a whistleblowing procedure is about the board or about the firm's policies.</p>",
    ),
)

janei(
    "gov-j09", tema="governance",
    q="<p>Is herding a governance challenge of the refined shareholder model (SF 1.0)?</p>",
    ja=False,
    felle="<p>Herding appears in another part of the lecture: as a behavioural bias of investors that keeps finance as usual in place.</p>",
    kort="<p><b>No.</b> Herding is a behavioural bias that maintains the status quo in finance as usual. SF 1.0's challenges are about accountability, conflicts and measurement.</p>",
    full="<p>Lecture 5 lists three forces that maintain the status quo in finance as usual: lobbying by incumbent companies, agency problems between companies and investors and behavioural biases of investors (chasing returns, herding). The refined shareholder model (SF 1.0) has other challenges: it leaves managers unaccountable, fails to resolve many conflicts between shareholders and stakeholders and raises the question of how to measure social and environmental value.</p>"
         "<p><b>Remember:</b> herding is a status quo force, not an SF 1.0 challenge.</p>",
    hjelp=hjelp3(
        "The question is about where herding sits in lecture 5: under finance as usual or under SF 1.0.",
        "SF 1.0's challenges are about managers' accountability, conflicts of interest and measuring social and environmental value.",
        "<p>Ask whose behaviour herding describes and which model that discussion belongs to.</p>",
    ),
)

statisk(
    "gov-d01", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a shareholder reacting to a sustainability problem. Lecture 5 names two forms of direct action by shareholders.",
        "One form means voting at annual meetings and engagement with the company. The other means selling the shares.",
        "<p>Check whether the fund keeps its shares or sells them.</p>",
    ),
    q="<p>A pension fund is worried about child labour at a cocoa company's suppliers. It meets management repeatedly to press for change and keeps its shares. Which governance mechanism is this?</p>",
    alternativer=[
        R("Voice"),
        F("Exit", "Exit means selling the shares. The fund keeps them."),
        F("Board monitoring", "Board monitoring is a practice inside the firm. The fund acts as a shareholder from outside the board."),
        F("Adverse selection", "Adverse selection is an agency problem before a transaction, not a tool for shareholders."),
    ],
    kort="<p><b>Voice.</b> Engagement (\"jawboning\") with the company, together with voting at the annual meeting.</p>",
    full="<p>Lecture 5's discussion case is child labour in cocoa supply chains. Shareholders have two forms of direct action. Voice: voting in shareholder annual meetings and engagement (\"jawboning\") with companies. Exit: selling the shares, which pushes down the stock price and hurts the manager ex post, so the threat of it disciplines ex ante. A fund that meets management and keeps its shares uses voice.</p>"
         "<p><b>Remember:</b> keep and talk = voice. Sell = exit.</p>",
)

statisk(
    "gov-d02", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a gain from governing sustainability issues. Lecture 5 lists three such benefits.",
        "The benefits concern decisions, controversies and how banks and investors view the company.",
        "<p>Look at what changes in the scenario: the decisions, the controversies or the funding.</p>",
    ),
    q="<p>After improving its risk management and public reporting on sustainability, a firm finds that banks and investors trust it more and its funding becomes cheaper. Which benefit of governing sustainability is this?</p>",
    alternativer=[
        R("Improved capital flow"),
        F("Risk mitigation", "Risk mitigation is about fewer controversies, penalties or legal actions. The scenario is about funding."),
        F("Better decision making", "This benefit is about better decisions from understanding stakeholders and risks, not about funding."),
        F("Exit by shareholders", "Exit is shareholders selling their shares, a governance mechanism rather than a benefit."),
    ],
    kort="<p><b>Improved capital flow.</b> More confidence from banks and investors may improve access to capital and reduce the cost of capital.</p>",
    full="<p>Lecture 5's three benefits of governing sustainability issues: better decision making, risk mitigation and improved capital flow. Improved capital flow: the company may experience more confidence from banks and investors due to its risk management and public reporting, which may improve access to capital and reduce the cost of capital. The risk management in the scenario is the means. The cheaper funding is the benefit.</p>"
         "<p><b>Remember:</b> more trust from banks and investors, cheaper capital = improved capital flow.</p>",
)

statisk(
    "gov-d03", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes a public authority acting on climate risk. Schoenmaker and Schramade give five guidelines governing sustainable finance.",
        "The guidelines are about companies, the horizons of executives and investors, investor engagement, market efficiency and liquidity and how regulators treat financial institutions.",
        "<p>Ask who acts in the scenario and match that actor to a guideline.</p>",
    ),
    q="<p>A central bank starts stress-testing the banks it oversees for exposure to carbon-intensive assets under alternative climate scenarios. Which of Schoenmaker and Schramade's guidelines does this follow?</p>",
    alternativer=[
        R("Supervisory treatments"),
        F("Market efficiency and liquidity", "This guideline is about challenging the EMH with the AMH."),
        F("Investor engagement with corporates", "This guideline is about investor coalitions and engagement, not regulators."),
        F("Lengthening executive and investor horizons", "This guideline is about longer-term reporting and incentives."),
    ],
    kort="<p><b>Supervisory treatments.</b> It includes stress-testing financial institutions' exposure to carbon-intensive assets using alternative climate scenarios.</p>",
    full="<p>Schoenmaker and Schramade's guideline on supervisory treatments has two parts: reduce regulators' focus on liquid (listed) assets in financial institutions to allow for buy-and-hold investments and introduce stress-testing of financial institutions' exposure to carbon-intensive assets using alternative climate scenarios. A central bank that oversees banks acts as their supervisor. The other guidelines concern companies, horizons, investor engagement and market efficiency.</p>"
         "<p><b>Remember:</b> regulators and carbon stress tests = supervisory treatments.</p>",
)

statisk(
    "gov-d04", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "Lecture 5 sets the efficient markets hypothesis (Fama, 1970) against the adaptive markets hypothesis (Lo, 2017).",
        "One hypothesis treats prices as reflecting all relevant information. The other says efficiency depends on the number and nature of groups of market participants and on how they adapt.",
        "<p>For each alternative, ask whether Lo's hypothesis says it and whether Fama's hypothesis says it too.</p>",
    ),
    q="<p>Which statement is true of the adaptive markets hypothesis but not of the efficient markets hypothesis?</p>",
    alternativer=[
        R("Efficiency is lower with few groups of market participants"),
        F("Prices on average reflect long-term fundamental value", "This is part of the efficient markets hypothesis."),
        F("New risks such as carbon are already fully priced", "This is what the efficient markets hypothesis implies. The AMH says new risks may not yet be fully priced."),
        F("Efficiency stays the same as markets change", "The AMH says the opposite: efficiency depends on individuals adapting to a changing environment."),
    ],
    kort="<p><b>Efficiency is lower with few groups of market participants.</b> Under the AMH, few groups or a new risk make the market less efficient.</p>",
    full="<p>The efficient markets hypothesis (Fama, 1970): stock prices incorporate all relevant information, on average reflect long-term fundamental value and are an indicator for asset selection and investor performance. A new risk is then already in the price. The adaptive markets hypothesis (Lo, 2017): the degree of efficiency depends on individuals adapting to a changing environment. Prices reflect as much information as the number and nature of distinct groups of participants allow, so with few groups or a new risk the market is less efficient.</p>"
         "<p><b>Remember:</b> AMH: efficiency varies with the groups in the market.</p>",
)

statisk(
    "gov-d05", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "Lecture 5 lists governance challenges for each model: finance as usual, SF 1.0 and SF 2.0. Some challenges appear on more than one slide.",
        "SF 1.0 maximises financial value subject to social and environmental constraints. SF 2.0 optimises integrated value.",
        "<p>For each alternative, check the SF 1.0 slide and the SF 2.0 slide. Keep the one that is only on the SF 1.0 slide.</p>",
    ),
    q="<p>Which governance challenge applies to the refined shareholder model (SF 1.0) but not to the stakeholder model (SF 2.0)?</p>",
    alternativer=[
        R("Failing to resolve shareholder-stakeholder conflicts of interest"),
        F("Measuring social and environmental value", "This question appears on both slides, so it is not specific to SF 1.0."),
        F("Balancing the interests of all stakeholders", "This is listed for SF 2.0, not SF 1.0."),
        F("A narrow focus on shareholder value", "This is the business ethics challenge of finance as usual."),
    ],
    kort="<p><b>Failing to resolve shareholder-stakeholder conflicts of interest.</b> It appears only on the SF 1.0 slide.</p>",
    full="<p>SF 1.0's challenges: it leaves managers unaccountable, as optimising several objectives is hard to measure and control. It fails to resolve many conflicts of interest between shareholders and stakeholders. It raises the question of how to measure social and environmental value. SF 2.0's challenges: how to balance the interests of all stakeholders, increased subjectivity with the potential to raise agency costs and how to measure integrated value. Measurement appears in both.</p>"
         "<p><b>Remember:</b> SF 1.0: unaccountable, unresolved conflicts, measurement. SF 2.0: balancing, subjectivity, integrated value.</p>",
)

statisk(
    "gov-d06", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "Lecture 5's summary separates two ways a firm can relate to stakeholder value.",
        "One way uses attention to stakeholders as a means to create value. The other makes stakeholder value the firm's objective, which adds subjectivity and room for manipulation.",
        "<p>Ask which of the two the lecture says can raise agency costs.</p>",
    ),
    q="<p>Which statement correctly distinguishes focusing on stakeholder value from defining the firm's objective as stakeholder value maximisation?</p>",
    alternativer=[
        R("A focus can create value, while the objective can raise agency costs"),
        F("A focus raises agency costs, while the objective creates value", "The two effects are swapped."),
        F("Both reduce subjectivity and room for manipulation", "The lecture says the objective increases subjectivity and room for manipulation."),
        F("Neither has any effect on shareholder value", "The lecture says a stakeholder focus can help create shareholder value."),
    ],
    kort="<p><b>A focus can create value, while the objective can raise agency costs.</b> For example by internalising externalities ex ante.</p>",
    full="<p>Lecture 5 sums up: focusing on stakeholder value can help firms create shareholder value, for example when firms internalise externalities ex ante. Defining the objective of the firm as stakeholder value maximisation can increase agency costs by increasing subjectivity and room for manipulation (moral hazard, greenwashing). So the transition requires careful rethinking of governance to ensure shareholder protection. The same worry is Jensen's in lecture 4.</p>"
         "<p><b>Remember:</b> stakeholder focus helps, stakeholder objective can raise agency costs.</p>",
)

statisk(
    "gov-d07", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "Lecture 5 lists three concerns about linking executive pay to climate and ESG performance.",
        "The concerns are about tactical short-term targets, vague discretionary measures sometimes mixed with qualitative goals and a lack of transparency.",
        "<p>Look at how the bonus target in the scenario is measured.</p>",
    ),
    q="<p>A company ties part of its CEO's bonus to \"improving sustainability\", mixed with other qualitative goals. Which criticism of ESG-linked pay does this illustrate?</p>",
    alternativer=[
        R("Reliance on vague discretionary measures of progress"),
        F("Concentration on operational efficiency targets", "Operational efficiency is the example of a tactical, short-term target, a different concern."),
        F("Too much weight on emissions reductions", "The lecture says emissions reductions get too little weight, not too much."),
        F("Moving sustainability into long-term equity awards", "This is what Starbucks did in response to criticism. It is not a criticism."),
    ],
    kort="<p><b>Reliance on vague discretionary measures of progress.</b> The lecture's own example is \"improving sustainability\" mixed with other qualitative goals.</p>",
    full="<p>Lecture 5's concerns about ESG-linked executive pay: concentration on tactical, short-term targets such as operational efficiency rather than strategic goals such as emissions reductions. Reliance on vaguer discretionary measures of progress such as \"improving sustainability\", sometimes mixed with other qualitative goals. A lack of transparency. The lecture adds that the correlation between ESG pay and ESG performance is weak and not causal.</p>"
         "<p><b>Remember:</b> \"improving sustainability\" as a target = vague discretionary measure.</p>",
)

# ============================================================ FORRETNINGSMODELL (forelesning 6)

statisk(
    "bm-k13", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Lecture 6 attaches a name to each step of the business model analysis. The question asks who gave the definition of a business model.",
        "The definition is about the rationale of how an organization handles value from start to finish.",
        "<p>Match each name to its topic: definition, components, competitive position and strategy.</p>",
    ),
    q="<p>Who defined a business model as how an organization creates, delivers and captures value?</p>",
    alternativer=[
        R("Osterwalder and Pigneur (2010)"),
        F("Johnson et al. (2008)", "Johnson et al. give the three components of a successful business model."),
        F("Porter (1985)", "Porter is the name on competitive position."),
        F("Hambrick and Fredrickson (2001)", "They list what a strategy needs to contain."),
    ],
    kort="<p><b>Osterwalder and Pigneur (2010).</b> \"A business model describes the rationale of how an organization creates, delivers and captures value.\"</p>",
    full="<p>Lecture 6 quotes Osterwalder and Pigneur (2010): a business model describes the rationale of how an organization creates, delivers and captures value. Johnson et al. (2008) then give a successful business model three components: a customer value proposition, a profit formula and key resources and processes. Porter (1985) is competitive position and Hambrick and Fredrickson (2001) is strategy.</p>"
         "<p><b>Remember:</b> create, deliver and capture value = Osterwalder and Pigneur.</p>",
)

statisk(
    "bm-k14", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Lecture 6 lists four sources of competitive advantage under competitive position (Porter, 1985).",
        "The sources are about what the firm owns or controls, what it knows, its people and its position in networks.",
        "<p>Drop the alternatives that are financial ratios or strategy elements.</p>",
    ),
    q="<p>Which of these is a source of competitive advantage?</p>",
    alternativer=[
        R("Human capital and culture"),
        F("Financial leverage", "Financial leverage is a ratio in the DuPont formula."),
        F("Asset turnover", "Asset turnover is a ratio in the DuPont formula."),
        F("Staging", "Staging is an element of strategy in Hambrick and Fredrickson."),
    ],
    kort="<p><b>Human capital and culture.</b> The four sources are resources, knowledge, human capital and culture and networks or access.</p>",
    full="<p>Competitive position (Porter, 1985) asks whether the firm can keep its profits against rivals. The lecture's sources of competitive advantage are resources (natural resources, data), knowledge (technology, processes), human capital and culture and networks or access (regulation, switching costs, scale). Financial leverage and asset turnover are DuPont ratios and staging is part of strategy.</p>"
         "<p><b>Remember:</b> sources of advantage: resources, knowledge, human capital and culture, networks or access.</p>",
)

statisk(
    "bm-k15", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Haskel and Westlake give four economic characteristics of intangibles. Three alternatives are on their list.",
        "Their list is about cost, spillovers, scalability and how intangibles work together.",
        "<p>Find the alternative that describes accounting treatment rather than an economic characteristic.</p>",
    ),
    q="<p>Which of these is not an economic characteristic of intangibles in Haskel and Westlake (2017)?</p>",
    alternativer=[
        R("They show up in the balance sheet"),
        F("They represent a sunk cost", "This is one of the four characteristics."),
        F("They tend to have synergies with each other", "This is one of the four characteristics."),
        F("They are often scalable", "This is one of the four characteristics."),
    ],
    kort="<p><b>They show up in the balance sheet.</b> Not on their list. Intangible resources such as human capital do not show up there at all.</p>",
    full="<p>Haskel and Westlake (2017) list four economic characteristics of intangibles: they represent a sunk cost, generate spillovers, are often scalable and tend to have synergies with each other. Balance sheet treatment is a different topic in lecture 6: intangible assets such as goodwill show up in the balance sheet, intangible resources such as human capital do not.</p>"
         "<p><b>Remember:</b> Haskel and Westlake: sunk, spillovers, scalable and synergies.</p>",
)

statisk(
    "bm-k16", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Hambrick and Fredrickson list five elements a strategy needs to contain. Each element answers one question.",
        "The five elements cover where the company is active, how it gets there, how it wins, the speed and sequence of moves and how returns are obtained.",
        "<p>Match the question about winning to its element.</p>",
    ),
    q="<p>In Hambrick and Fredrickson (2001), which strategy element asks how the company can win the marketplace?</p>",
    alternativer=[
        R("Differentiators"),
        F("Arenas", "Arenas asks in which markets the company is going to be active."),
        F("Vehicles", "Vehicles asks how the company is going to get there."),
        F("Economic logic", "Economic logic asks how returns will be obtained."),
    ],
    kort="<p><b>Differentiators.</b> How can the company win the marketplace?</p>",
    full="<p>Hambrick and Fredrickson (2001): arenas (in which markets will the company be active?), vehicles (how will it get there?), differentiators (how can it win the marketplace?), staging (what is the speed and sequence of moves?) and economic logic (how will returns be obtained?). ESG megatrends can change the answer to each of them.</p>"
         "<p><b>Remember:</b> differentiators = how to win.</p>",
)

statisk(
    "bm-k17", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The DuPont formula in lecture 6 splits return on equity into three ratios. The question asks for the name of the middle one.",
        "ROE = (net profit / sales) × (sales / assets) × (assets / equity). The middle ratio has no profit in it.",
        "<p>Ask what sales per unit of assets measures.</p>",
    ),
    q="<p>In the DuPont formula, sales divided by assets is the:</p>",
    alternativer=[
        R("Asset turnover"),
        F("Net profit margin", "The net profit margin is net profit divided by sales."),
        F("Financial leverage", "Financial leverage is assets divided by equity."),
        F("Gross margin", "Gross margin is a profit measure relative to sales and is not one of the three DuPont ratios."),
    ],
    kort="<p><b>Asset turnover.</b> Sales per unit of assets. For Oatly in 2022 it is 0.7/1.2 = 0.58. "
         "<b>On the exam:</b> she calls this ratio «return on assets», on the slide and in class. If sales / assets "
         "is labelled return on assets in a question, follow her label.</p>",
    full="<p>DuPont: ROE = net profit margin × asset turnover × financial leverage. Asset turnover is sales divided by assets: how much the firm sells per unit of assets. The lecture slide labels Oatly's 0.58 \"return on assets\", but it contains no profit, so it is asset turnover. Return on assets would be net profit divided by assets, which is negative for Oatly.</p>"
         "<p><b>Remember:</b> sales / assets = asset turnover, not a return.</p>",
)

statisk(
    "bm-k18", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Lecture 6 opens with one goal for the whole business model analysis.",
        "The analysis is the first stage of ESG integration for valuation. It ends by forecasting sales growth, margins and capital spending.",
        "<p>Ask which measure a valuation is built on.</p>",
    ),
    q="<p>Business model analysis assesses a company's ability to sustainably generate:</p>",
    alternativer=[
        R("Free cash flows"),
        F("Accounting profits", "Profits can differ from the cash left after the investment the business needs."),
        F("Market share", "Market share matters for competitive position but is not the stated goal."),
        F("Positive impact", "Impact is one step of the analysis, not its goal."),
    ],
    kort="<p><b>Free cash flows.</b> The goal slide: assess a company's ability to sustainably generate free cash flows.</p>",
    full="<p>Lecture 6's goal is to assess a company's ability to sustainably generate free cash flows. It is the first stage of ESG integration for valuation. The order is business model, sustainability analysis, impact and long-term value creation. The analysis ends with forecasts of sales growth, margins and capital spending. Free cash flow is what is left of operating cash flow after the investment the business needs.</p>"
         "<p><b>Remember:</b> lecture 6 goal: sustainable free cash flows.</p>",
)

statisk(
    "bm-k19", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Lecture 6 shows a stakeholder impact map from Schoenmaker and Schramade (2017).",
        "The map lists the company's main stakeholders and their short-term and long-term goals. It then analyses one more thing for each of them.",
        "<p>Ask what an impact map would show about the company's effect on each stakeholder.</p>",
    ),
    q="<p>A stakeholder impact map outlines the main stakeholders, their goals and:</p>",
    alternativer=[
        R("How the company helps or hurts them"),
        F("Their voting rights at the annual meeting", "Voting rights are a governance topic from lecture 5."),
        F("Their place in the materiality matrix", "A materiality matrix ranks issues, not stakeholders."),
        F("Their share of free cash flow", "The map is about the company's effect on stakeholders, not a split of cash flow."),
    ],
    kort="<p><b>How the company helps or hurts them.</b> The map outlines stakeholders and their goals and analyses the company's effect on each.</p>",
    full="<p>Stakeholder analysis in lecture 6 has three steps: identify, categorise and prioritise with an interest versus power matrix. The stakeholder impact map (Schoenmaker and Schramade, 2017) outlines the company's main stakeholders and their short-term and long-term goals and analyses the way the company helps or hurts them. Where the company hurts a powerful stakeholder, you have a candidate material issue.</p>"
         "<p><b>Remember:</b> impact map: stakeholders, goals and help or hurt.</p>",
)

statisk(
    "bm-k20", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Double materiality looks at a sustainability issue through two lenses.",
        "One lens asks how the issue affects the firm's value. The other asks how the firm affects the economy, the environment and society.",
        "<p>Ask whether failing one lens is enough to drop an issue under double materiality.</p>",
    ),
    q="<p>Under double materiality, an issue that affects society but not the firm's cash flows is:</p>",
    alternativer=[
        R("Still material"),
        F("Immaterial", "That would follow from the financial lens alone. Double materiality adds the impact lens."),
        F("Financially material", "The issue does not affect the firm's cash flows, so it fails the financial lens."),
        F("Material only to investors", "The financial lens is the investors' lens. This issue passes the other one."),
    ],
    kort="<p><b>Still material.</b> It passes the impact lens (GRI) even though it fails the financial lens (SASB).</p>",
    full="<p>Lecture 6 quotes SASB's financially oriented definition (information important to investors) and GRI's broader definition (impact on economic, environmental and social value for the organization, its stakeholders and society at large) and concludes: double materiality. An issue can be material because it moves the firm's cash flows, because of the firm's effect on the world or both. An issue with a large social impact is material even if it does not touch cash flows today.</p>"
         "<p><b>Remember:</b> double materiality: either lens is enough.</p>",
)

statisk(
    "bm-k21", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Lecture 6 shows a paper by Jean Rogers and George Serafeim under materiality analysis.",
        "The paper's subtitle describes a process over time that ends with corporations and their investors.",
        "<p>Ask what a pathway leads to in a materiality analysis.</p>",
    ),
    q="<p>Rogers and Serafeim describe pathways by which sustainability issues become:</p>",
    alternativer=[
        R("Financially material to corporations and investors"),
        F("Intangible assets on the balance sheet", "Intangible assets such as goodwill are an accounting topic, not the subject of this paper."),
        F("Sources of competitive advantage", "Sources of competitive advantage belong to Porter (1985)."),
        F("Part of the company's profit formula", "The profit formula is a component of the business model in Johnson et al."),
    ],
    kort="<p><b>Financially material to corporations and investors.</b> Their title: \"Pathways to Materiality\".</p>",
    full="<p>Rogers and Serafeim, \"Pathways to Materiality: How Sustainability Issues Become Financially Material to Corporations and Their Investors\", show that materiality is not fixed. An issue that is immaterial for a firm today can become material later. That is why firms keep reviewing their assessments, as the CCBJH case does \"while monitoring for new issues that may arise with changing social conditions\".</p>"
         "<p><b>Remember:</b> pathways to materiality: issues can become financially material over time.</p>",
)

statisk(
    "bm-k22", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Schoenmaker and Schramade give seven guidelines for a company pursuing long-term value creation (LTVC).",
        "The seven guidelines start with the company's purpose and end with incentives for management and employees. All of them concern how the company itself is run.",
        "<p>Check each alternative against the seven guidelines and drop those that come from other parts of the course.</p>",
    ),
    q="<p>Which of these is one of Schoenmaker and Schramade's guidelines for long-term value creation?</p>",
    alternativer=[
        R("Deliver on what you promise"),
        F("Base incentives on short-term variable pay", "The guideline on incentives says the opposite: get rid of short-term variable pay."),
        F("Let shareholders vote on corporate policy", "This is Hart and Zingales's remedy in lecture 4, not an LTVC guideline."),
        F("Return free cash flow to shareholders", "The LTVC guidelines do not say what to do with free cash flow. They ask for building long-term intangibles."),
    ],
    kort="<p><b>Deliver on what you promise.</b> It is the fourth of the seven LTVC guidelines.</p>",
    full="<p>The seven LTVC guidelines: make the company's purpose a key part of strategy; integrate sustainability and externalities in all business areas; communicate long-term goals clearly with all stakeholders; deliver on what you promise; build and maintain the key long-term intangibles; focus performance measurement on the long term and on the purpose; base incentives on long-term objectives and get rid of short-term variable pay. Shareholder votes on policy belong to Hart and Zingales.</p>"
         "<p><b>Remember:</b> LTVC: purpose, integration, communication, delivery, intangibles, long-term measures and incentives.</p>",
)

janei(
    "bm-j06", tema="forretningsmodell",
    q="<p>Do Osterwalder and Pigneur (2010) also give the three components of a successful business model?</p>",
    ja=False,
    felle="<p>Lecture 6 uses two different sources here: one for the definition and another for the three components.</p>",
    kort="<p><b>No.</b> The definition is Osterwalder and Pigneur (2010). The three components are Johnson et al. (2008).</p>",
    full="<p>Lecture 6 opens the business model step with two sources. Osterwalder and Pigneur (2010) give the definition: a business model describes the rationale of how an organization creates, delivers and captures value. Johnson et al. (2008) give the three components of a successful business model: a customer value proposition, a profit formula and key resources and processes. Exam questions often swap the two names.</p>"
         "<p><b>Remember:</b> definition = Osterwalder and Pigneur, components = Johnson et al.</p>",
    hjelp=hjelp3(
        "The question is about the sources lecture 6 uses at the start of the business model step.",
        "The lecture first quotes a one-sentence definition and then lists three components of a successful business model, each with an author name.",
        "<p>Recall the name under the definition and the name under the components.</p>",
    ),
)

janei(
    "bm-j07", tema="forretningsmodell",
    q="<p>Do Schoenmaker and Schramade's guidelines for long-term value creation say a company should keep its purpose separate from strategy?</p>",
    ja=False,
    felle="<p>The first guideline says the opposite: purpose should be a key part of corporate strategy.</p>",
    kort="<p><b>No.</b> The first LTVC guideline is to make the company's purpose a key part of corporate strategy.</p>",
    full="<p>Schoenmaker and Schramade's first guideline for long-term value creation is to make the company's purpose a key part of corporate strategy. The analysis in lecture 6 ends by asking whether the strategy is consistent with the purpose and whether it takes into account the most material ESG issues. Purpose and strategy belong together.</p>"
         "<p><b>Remember:</b> LTVC: purpose inside strategy.</p>",
    hjelp=hjelp3(
        "The question is about the first of the seven guidelines for long-term value creation.",
        "The guidelines start with the company's purpose and say where it should sit in the company.",
        "<p>Ask whether a company pursuing LTVC would want purpose and strategy apart or together.</p>",
    ),
)

janei(
    "bm-j08", tema="forretningsmodell",
    q="<p>Are switching costs and scale sources of competitive advantage?</p>",
    ja=True,
    felle="<p>Both are on the slide, under networks and access, next to regulation.</p>",
    kort="<p><b>Yes.</b> Networks or access (regulation, switching costs, scale) is one of the four sources of competitive advantage.</p>",
    full="<p>Competitive position (Porter, 1985) has four sources of advantage in lecture 6: resources (natural resources, data), knowledge (technology, processes), human capital and culture and networks or access (regulation, switching costs, scale). The Oatly case shows why this matters: a brand and a head start last only while switching costs, scale or access keep rivals out.</p>"
         "<p><b>Remember:</b> switching costs and scale = networks and access.</p>",
    hjelp=hjelp3(
        "The question is about the sources of competitive advantage under competitive position in lecture 6.",
        "The lecture lists four sources: resources, knowledge, human capital and culture and a fourth about networks and access.",
        "<p>Recall what the lecture puts in brackets after networks and access.</p>",
    ),
)

janei(
    "bm-j09", tema="forretningsmodell",
    q="<p>Do Rogers and Serafeim argue that whether a sustainability issue is financially material stays fixed over time?</p>",
    ja=False,
    felle="<p>Their paper describes pathways, which means issues can move from immaterial to material.</p>",
    kort="<p><b>No.</b> Rogers and Serafeim describe pathways by which sustainability issues become financially material over time.</p>",
    full="<p>Rogers and Serafeim's \"Pathways to Materiality\" explains how sustainability issues become financially material to corporations and their investors. Materiality moves: an issue that is immaterial today can become material. The CCBJH case in lecture 6 shows the practice of reviewing material issues while monitoring for new ones as social conditions change.</p>"
         "<p><b>Remember:</b> materiality is not fixed.</p>",
    hjelp=hjelp3(
        "The question is about the paper by Rogers and Serafeim in lecture 6's materiality analysis.",
        "The paper's title uses the word pathways. A pathway leads from one state to another.",
        "<p>Ask what the word pathway implies about change over time.</p>",
    ),
)

statisk(
    "bm-d01", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes one part of a successful business model in Johnson et al.",
        "The three components are about what the customer gets, how the firm earns money and which resources and processes it uses.",
        "<p>Ask which component describes a job that the customer needs done.</p>",
    ),
    q="<p>A plant-based food company sells a dairy-free drink that foams like milk in coffee, a job rival products did not do well. In Johnson et al. (2008), this is the company's:</p>",
    alternativer=[
        R("Customer value proposition"),
        F("Profit formula", "The profit formula is about revenue model, cost structure, margins and inventory turnover."),
        F("Key resources and processes", "These are people, products, facilities, equipment and brand, not the customer's job."),
        F("Economic logic", "Economic logic is an element of strategy in Hambrick and Fredrickson."),
    ],
    kort="<p><b>Customer value proposition.</b> It helps customers perform a \"job\" that alternative offerings do not address.</p>",
    full="<p>Johnson et al. (2008) give a successful business model three components. The customer value proposition helps customers perform a job that alternative offerings do not address. The profit formula generates value for the company through revenue model, cost structure, margins and inventory turnover. Key resources and processes are people, products, facilities, equipment and brand. A drink that does a job rivals do not is a value proposition.</p>"
         "<p><b>Remember:</b> the customer's unmet job = customer value proposition.</p>",
)

statisk(
    "bm-d02", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario is about margins, one of the value drivers in lecture 6.",
        "Lecture 6 lists several profit measures: gross profit, EBIT, EBITDA and net income. They deduct different costs.",
        "<p>Ask which costs come after gross profit before you reach net income.</p>",
    ),
    q="<p>A plant-based drinks company's gross margin rises from 19% to 29% in a year, but it still reports a net loss. What explains this?</p>",
    alternativer=[
        R("Gross margin comes before operating costs, interest and tax"),
        F("The company has now become profitable", "A net loss means it has not. A higher gross margin does not show a profit on its own."),
        F("Gross margin already deducts interest and tax", "Interest and tax are deducted further down, after gross profit."),
        F("Its return on equity is now positive", "With a net loss, net profit is negative, so ROE is negative too."),
    ],
    kort="<p><b>Gross margin comes before operating costs, interest and tax.</b> A better gross margin can still leave a net loss.</p>",
    full="<p>Lecture 6's value drivers include margins: how profitable the company has been measured by gross profit, EBIT, EBITDA and net income and which metric is most meaningful. Gross margin deducts only the cost of the goods sold. Operating costs, interest and tax come later. Oatly's gross margin rose from 19.4% (2023) to 28.7% (2024), which on its own does not show that the company became profitable.</p>"
         "<p><b>Remember:</b> a better gross margin is not a profit.</p>",
)

statisk(
    "bm-d03", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario is about how an analyst decides that a sustainability issue is material.",
        "Lecture 6 quotes a financially oriented definition (SASB) and a broader impact definition (GRI). It then names the approach that uses both.",
        "<p>Count the reasons the analyst gives and match them to the lenses.</p>",
    ),
    q="<p>An analyst finds that a chemicals firm's water pollution could bring fines that cut its cash flows. It also harms nearby communities. She treats the issue as material for both reasons. This is:</p>",
    alternativer=[
        R("Double materiality"),
        F("Financial materiality", "Financial materiality covers the fines but not the harm to the communities."),
        F("Impact materiality", "Impact materiality covers the harm to the communities but not the fines."),
        F("Pathways to materiality", "Pathways describe how issues become material over time, not the use of two lenses."),
    ],
    kort="<p><b>Double materiality.</b> The fines are the financial lens (SASB). The harm to communities is the impact lens (GRI).</p>",
    full="<p>Lecture 6 quotes SASB (information important to investors, financial materiality) and GRI (impact on economic, environmental and social value for the organization, its stakeholders and society at large, impact materiality) and concludes: double materiality. The analyst uses both lenses: the fines affect the firm's cash flows and the pollution affects people outside the firm. Double materiality returns in lecture 7 with CSRD and ESRS.</p>"
         "<p><b>Remember:</b> both lenses at once = double materiality.</p>",
)

statisk(
    "bm-d04", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "Lecture 6 quotes two definitions of materiality from two standard-setters. The question asks what sets the impact definition apart.",
        "The financially oriented definition is about information important to investors. The impact definition is about value for the organization, its stakeholders and society at large.",
        "<p>Ask in which direction each lens looks: from the world to the firm or from the firm to the world.</p>",
    ),
    q="<p>Which statement correctly distinguishes impact materiality from financial materiality?</p>",
    alternativer=[
        R("Impact looks inside-out, at the firm's effect on the world"),
        F("Impact is SASB's definition, aimed at investors", "SASB is the financially oriented definition. The impact definition comes from GRI."),
        F("Impact looks outside-in, at how issues affect the firm", "This is the direction of financial materiality."),
        F("Impact covers governance issues but not environmental ones", "GRI's definition names economic, environmental and social value."),
    ],
    kort="<p><b>Impact looks inside-out, at the firm's effect on the world.</b> Financial materiality looks outside-in, at how issues affect the firm.</p>",
    full="<p>Financial materiality (SASB): information reasonably likely to be important to investors in making investment decisions. It looks outside-in, at how sustainability affects the firm. Impact materiality (GRI): topics that affect the organization's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. It looks inside-out, at the firm's effect on the economy, environment and people. Both together are double materiality.</p>"
         "<p><b>Remember:</b> SASB = financial, outside-in. GRI = impact, inside-out.</p>",
)

statisk(
    "bm-d05", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "The scenario describes an investment strategy that separates sustainability issues by how much they matter for each industry.",
        "Lecture 6 shows one study that compares performance on material and on immaterial sustainability issues.",
        "<p>Match the study to the split between material and immaterial issues.</p>",
    ),
    q="<p>An investor overweights firms that perform well on the sustainability issues most material for their industry and ignores scores on other issues. Which study supports expecting outperformance?</p>",
    alternativer=[
        R("Khan, Serafeim and Yoon (2016)"),
        F("Haskel and Westlake (2017)", "They describe the economic characteristics of intangibles, not returns on material issues."),
        F("Bisetti et al. (2024)", "They show US importers cutting imports after E&amp;S incidents at suppliers."),
        F("Osterwalder and Pigneur (2010)", "They define what a business model is."),
    ],
    kort="<p><b>Khan, Serafeim and Yoon (2016).</b> Firms that perform well on material issues outperform. Performance on immaterial issues does not matter.</p>",
    full="<p>Khan, Serafeim and Yoon (2016) find that firms performing well on material sustainability issues outperform, while performance on immaterial issues does not matter for returns. \"Good ESG pays\" is too broad: only the issues material for the firm's industry are linked to outperformance. The investor in the scenario follows exactly that split, using the kind of industry view the SASB Materiality Map gives.</p>"
         "<p><b>Remember:</b> material issues pay = Khan, Serafeim and Yoon.</p>",
)

statisk(
    "bm-d06", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "Lecture 6's stakeholder analysis uses two tools: an interest versus power matrix and a stakeholder impact map.",
        "Stakeholder analysis has three steps: identify, categorise and prioritise. The impact map lists stakeholders, their goals and the company's effect on them.",
        "<p>Ask which tool ranks stakeholders and which shows what the company does to them.</p>",
    ),
    q="<p>Which statement correctly distinguishes the interest versus power matrix from the stakeholder impact map?</p>",
    alternativer=[
        R("The matrix prioritises stakeholders, the map shows help or harm"),
        F("The map prioritises stakeholders, the matrix shows help or harm", "The two tools are swapped."),
        F("The matrix is used before stakeholders are identified", "Prioritising is the last step, after identifying and categorising."),
        F("Both are tools of SASB's materiality analysis", "Both belong to stakeholder analysis, not to SASB."),
    ],
    kort="<p><b>The matrix prioritises stakeholders, the map shows help or harm.</b> Prioritising is the third step of stakeholder analysis.</p>",
    full="<p>Stakeholder analysis in lecture 6: identify all potential stakeholders, categorise them (internal versus external, by type) and prioritise them with an interest versus power matrix. The stakeholder impact map (Schoenmaker and Schramade, 2017) outlines the main stakeholders and their short-term and long-term goals and analyses the way the company helps or hurts them. The matrix ranks, the map describes effects.</p>"
         "<p><b>Remember:</b> matrix = priority, map = help or hurt.</p>",
)

statisk(
    "bm-d07", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "Lecture 6 scores a company's impact on three criteria: material, intentional and transformational.",
        "One criterion asks how relevant the impact is to sales, profits, investment and cost of capital. Another asks whether the impact is part of strategy and purpose.",
        "<p>Pair each criterion with its question, then check which alternative pairs them correctly.</p>",
    ),
    q="<p>Which statement correctly distinguishes the \"material\" impact criterion from the \"intentional\" one?</p>",
    alternativer=[
        R("Material asks about value drivers, intentional about deliberate choice"),
        F("Material asks about deliberate choice, intentional about value drivers", "The two questions are swapped."),
        F("Material asks about major change through scale or technology", "Major change for the better is the transformational criterion."),
        F("Intentional asks whether the impact is reported", "Reporting is a separate question after the three criteria."),
    ],
    kort="<p><b>Material asks about value drivers, intentional about deliberate choice.</b> Transformational asks about major change for the better.</p>",
    full="<p>The impact step scores three criteria. Material: how relevant is the impact to the company's value drivers (sales, profits, investment and cost of capital)? Intentional: is the impact a deliberate choice, part of strategy and purpose? Transformational: does the company drive major change for the better through its business model, technology, scale or standards? Then come the questions on measuring and reporting impact.</p>"
         "<p><b>Remember:</b> material = value drivers, intentional = deliberate, transformational = major change.</p>",
)
