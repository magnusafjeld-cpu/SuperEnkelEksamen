# -*- coding: utf-8 -*-
"""Eksamenstrening FIE459, pakke B: sant/usant.

   Forelesning 4 (stakeholder, stk-tf01 … stk-tf15), 5 (governance, gov-tf01 …
   gov-tf15) og 6 (forretningsmodell, bm-tf01 … bm-tf15). Hver påstand tester én
   skillelinje. Kilder: manualkapitlene k4, k5 og k6, foilene og tekstingen av
   opptak 04, 05 og 06. Fordeling per tema: 8 sanne og 7 usanne.
"""
from trening_lib import *  # noqa: F401,F403

# ============================================================== STAKEHOLDER (L4)

sant(
    "stk-tf01", tema="stakeholder",
    q="<p>According to Friedman (1970), managers may pursue profit by any means, including breaking the law, since "
      "their only responsibility is to shareholders.</p>",
    sann=False,
    felle="<p>Friedman's profit goal comes with a condition: the firm must stay within the rules of the game, without "
          "deception or fraud.</p>",
    kort="<p><b>False.</b> Friedman said to make as much money as possible while conforming to the basic rules of "
         "society, both law and ethical custom.</p>",
    full="<p><b>The concept.</b> Friedman's shareholder view: the one social responsibility of business is to increase its "
         "profits. In lecture 4 the lecturer stressed the second half of his sentence: so long as the firm stays within "
         "the rules of the game, engaging in open and free competition without deception or fraud. Hart and Zingales "
         "quote him as saying managers should conform to the basic rules of society, both law and ethical custom.</p>"
         "<p><b>The mix-up.</b> Reading the shareholder view as \"anything for profit\". It is narrow about the goal, not "
         "about the means.</p>"
         "<p><b>Remember:</b> Friedman's profit goal holds only within the rules of the game.</p>",
    hjelp=hjelp3(
        "This is about what Friedman's shareholder view allows.",
        "Friedman's sentence has two halves: the goal and a condition on how the goal may be pursued.",
        "<p>Recall the full sentence and check whether law-breaking fits its condition.</p>",
    ),
)

sant(
    "stk-tf02", tema="stakeholder",
    q="<p>In Freeman's stakeholder theory, shareholders are themselves one of the stakeholders whose interests a business "
      "should serve.</p>",
    sann=True,
    felle="<p>Freeman's own list ends with \"and, of course, shareholders\". Stakeholder theory widens the set of groups; it "
          "does not remove the owners.</p>",
    kort="<p><b>True.</b> Freeman lists employees, suppliers, the community, partners and, of course, shareholders.</p>",
    full="<p><b>The concept.</b> Edward Freeman's stakeholder theory says businesses exist to do more than make money for "
         "shareholders; they function best when their actions reflect what is best for all stakeholders: employees, "
         "suppliers, the community, partners and shareholders.</p>"
         "<p><b>The class point.</b> The lecturer noted that shareholders are also one type of stakeholder, but the debate "
         "usually names them separately to make the contrast clear.</p>"
         "<p><b>The mix-up.</b> Thinking stakeholder theory is \"everyone except shareholders\". It is everyone, owners "
         "included.</p>"
         "<p><b>Remember:</b> in stakeholder theory, shareholders are one stakeholder among several.</p>",
    hjelp=hjelp3(
        "This is about who counts as a stakeholder in Freeman's theory.",
        "Freeman's definition lists the groups a business should serve. Check whether the owners are on the list.",
        "<p>Recall the end of Freeman's list of stakeholders.</p>",
    ),
)

sant(
    "stk-tf03", tema="stakeholder",
    q="<p>The CEOs who signed the 2019 Business Roundtable statement justified serving all stakeholders mainly as the way "
      "to create long-term value.</p>",
    sann=True,
    felle="<p>The quotes the lecturer highlighted all stress long-term value; the case was not made as a sacrifice by "
          "shareholders.</p>",
    kort="<p><b>True.</b> Jamie Dimon called investing in workers and communities the only way to be successful over the "
         "long term; the other quotes also stress long-term value.</p>",
    full="<p><b>The statement.</b> In 2019 about 200 CEOs signed the Business Roundtable statement that a corporation's "
         "purpose is to serve all its stakeholders. The lecturer highlighted the phrase their quotes shared: long-term "
         "value.</p>"
         "<p><b>Why it matters.</b> The argument is instrumental: serving stakeholders is presented as good for the firm "
         "over time. She linked it to short-termism: a stakeholder focus can shift firms towards longer-term value "
         "creation.</p>"
         "<p><b>The mix-up.</b> Thinking the signatories asked shareholders to accept lower returns.</p>"
         "<p><b>Remember:</b> the Business Roundtable argued from long-term value.</p>",
    hjelp=hjelp3(
        "This is about how the Business Roundtable signatories argued for their statement.",
        "Look at the CEO quotes shown in lecture 4 and the words they had in common.",
        "<p>Ask whether the quotes present stakeholder care as a cost or as a source of value.</p>",
    ),
)

sant(
    "stk-tf04", tema="stakeholder",
    q="<p>The Accountable Capitalism Act, which obliges US corporations to let workers elect board members, has been law "
      "in the United States since the Business Roundtable statement.</p>",
    sann=False,
    felle="<p>The Act is Senator Warren's proposal for a federal law. It was presented as a way to make stakeholder duties "
          "binding, not as rules already in force.</p>",
    kort="<p><b>False.</b> The Accountable Capitalism Act is a proposed federal law. The Business Roundtable statement "
         "remained a non-binding pledge.</p>",
    full="<p><b>The concept.</b> Senator Elizabeth Warren called the Business Roundtable statement an empty publicity stunt "
         "and proposed the Accountable Capitalism Act: a federal charter for very large corporations obliging directors "
         "to consider all stakeholders, workers electing at least 40% of the board, limits on insider share sales and 75% "
         "approval for political spending.</p>"
         "<p><b>The class point.</b> The lecturer described the statement as non-binding: nothing happens if CEOs do not "
         "live up to it. The Act would make it binding if passed.</p>"
         "<p><b>The mix-up.</b> Treating a proposal as law. In lecture 4 worker board seats are law in Germany, Norway "
         "and Sweden, not in the US.</p>"
         "<p><b>Remember:</b> the Act is a proposal; codetermination is European law.</p>",
    hjelp=hjelp3(
        "This is about the status of the Accountable Capitalism Act.",
        "Lecture 4 contrasted a voluntary pledge, a proposed US law and European laws already in force.",
        "<p>Ask which of these the Act is.</p>",
    ),
)

sant(
    "stk-tf05", tema="stakeholder",
    q="<p>Jensen (2002) argues that replacing a measurable objective with a less measurable one, stakeholder value, can "
      "raise agency costs.</p>",
    sann=True,
    felle="<p>This is Jensen's critique as the slide states it: stakeholder theory lets managers design their own objective "
          "function.</p>",
    kort="<p><b>True.</b> Jensen says stakeholder theory lets managers design their own objective function and run the "
         "firm in their own interest, so agency costs can rise.</p>",
    full="<p><b>The concept.</b> Jensen (2002): a stakeholder orientation can increase agency costs by replacing a "
         "measurable objective (shareholder value) with a less measurable one (stakeholder value). Managers can then "
         "design their own objective function.</p>"
         "<p><b>The class explanation.</b> The lecturer used the objective function of economics. Shareholder value is one "
         "thing to maximise. With many stakeholders and no weights, almost any decision can be defended and nobody can "
         "check whether the goal was met.</p>"
         "<p><b>The mix-up.</b> Mixing up the authors. Jensen: own objective function. Mehrotra and Morck: bright line. "
         "Bebchuk and Tallarita: who counts, trade-offs, aggregation.</p>"
         "<p><b>Remember:</b> less measurable goals mean more room for managers.</p>",
    hjelp=hjelp3(
        "This is about Jensen's critique of the stakeholder view.",
        "Each critic of the Business Roundtable statement made one main point. Recall Jensen's.",
        "<p>Ask what happens to accountability when the goal becomes harder to measure.</p>",
    ),
)

sant(
    "stk-tf06", tema="stakeholder",
    q="<p>Mehrotra and Morck (2017) describe stakeholder welfare maximisation as a bright line for evaluating managers' "
      "performance.</p>",
    sann=False,
    felle="<p>The bright line is shareholder value. Stakeholder welfare is what they call an ill-defined charge.</p>",
    kort="<p><b>False.</b> The roles are swapped. Shareholder value is the bright line; stakeholder welfare is an "
         "\"ill-defined charge\" that gives insiders scope to extract private benefits.</p>",
    full="<p><b>The concept.</b> Mehrotra and Morck (2017): shareholder value maximisation constitutes a bright line to "
         "evaluate performance, whereas stakeholder welfare maximisation is an ill-defined charge that gives "
         "self-interested insiders broader scope for private benefits extraction.</p>"
         "<p><b>The class illustration.</b> The lecturer's CEO who opens a value-destroying branch in his home town and "
         "calls it regional development shows how a vague goal provides cover.</p>"
         "<p><b>The mix-up.</b> Swapping which objective is clear and which is vague.</p>"
         "<p><b>Remember:</b> shareholder value is the bright line; stakeholder welfare is ill-defined.</p>",
    hjelp=hjelp3(
        "This is about Mehrotra and Morck's critique of the stakeholder view.",
        "They contrast two objectives: one is easy to check, the other is vague. Recall which is which.",
        "<p>Ask which objective can be read off a share price.</p>",
    ),
)

sant(
    "stk-tf07", tema="stakeholder",
    q="<p>Bebchuk and Tallarita (2020) credit stakeholderists with providing a clear method for balancing the interests of "
      "different constituencies.</p>",
    sann=False,
    felle="<p>Their critique is the opposite: stakeholderists have generally not provided such a method and leave it to "
          "corporate leaders.</p>",
    kort="<p><b>False.</b> Bebchuk and Tallarita say stakeholderists avoid saying who counts, overlook trade-offs and give "
         "no method to aggregate or balance interests.</p>",
    full="<p><b>The concept.</b> Bebchuk and Tallarita (2020) argue that a stakeholder orientation insulates management "
         "from shareholders and reduces accountability. Stakeholderists have avoided deciding which groups are "
         "stakeholders, have overlooked how common trade-offs are and have generally not provided a method to aggregate "
         "or balance interests. All three are left to corporate leaders, which may lead to more agency issues.</p>"
         "<p><b>The class example.</b> A cartel investigation protects consumers but may trigger lay-offs. Without "
         "weights, nobody can say what the stakeholder-maximising choice is.</p>"
         "<p><b>Remember:</b> no list, no weights, no aggregation method: Bebchuk and Tallarita.</p>",
    hjelp=hjelp3(
        "This is about Bebchuk and Tallarita's critique of the stakeholder view.",
        "Their critique has three parts: who counts, trade-offs and how interests are combined.",
        "<p>Ask whether they praised or criticised stakeholderists on the third part.</p>",
    ),
)

sant(
    "stk-tf08", tema="stakeholder",
    q="<p>The Harvard Law School Forum argued that the Business Roundtable statement was legally incorrect because, under "
      "Delaware law, directors owe their fiduciary duty to shareholders.</p>",
    sann=True,
    felle="<p>This is the Forum's legal argument as the slide quotes it; its second argument was that the statement was "
          "unnecessary.</p>",
    kort="<p><b>True.</b> Under Delaware law directors have a fiduciary duty to act in the best interests of shareholders, "
         "so promising to serve other constituencies is legally incorrect.</p>",
    full="<p><b>The concept.</b> Many US public companies are incorporated in Delaware. Its law entrusts the business to the "
         "board and directors owe a fiduciary duty, care and loyalty, to the shareholders who own the company. The "
         "Forum concluded that a statement promising to further other constituencies is legally incorrect.</p>"
         "<p><b>The second point.</b> It is also unnecessary: the business judgement rule already presumes decisions are "
         "in the best interests of the firm and its shareholders if directors met their duties.</p>"
         "<p><b>The class point.</b> A student raised this in the opening discussion and the lecturer confirmed that "
         "shareholders could sue managers who serve stakeholders at their expense.</p>"
         "<p><b>Remember:</b> Delaware law points directors' duties at shareholders.</p>",
    hjelp=hjelp3(
        "This is about the legal critique of the Business Roundtable statement.",
        "Under Delaware corporate law, directors owe fiduciary duties of care and loyalty. Ask to whom.",
        "<p>Check whether the statement's promise fits that duty.</p>",
    ),
)

sant(
    "stk-tf09", tema="stakeholder",
    q="<p>Under the Norwegian rules shown in lecture 4, employee representation on the board is mandatory in every firm "
      "with more than 30 employees.</p>",
    sann=False,
    felle="<p>Above 30 employees the employees may elect board members; it becomes mandatory only above 200, unless the "
          "firm has a corporate assembly.</p>",
    kort="<p><b>False.</b> Above 30 employees representation is a right employees may use; it is mandatory only above 200 "
         "employees unless a corporate assembly exists.</p>",
    full="<p><b>The rules.</b> Lecture 4 showed worker representation laws in Europe. Germany: one-third of the "
         "supervisory board above 500 employees, half above 2,000. Norway, under the Companies Acts: employees may elect "
         "board representatives in firms with more than 30 employees; it becomes mandatory above 200 unless the firm has "
         "a corporate assembly. Sweden: the Board Representation Act.</p>"
         "<p><b>The distinction.</b> The lower threshold gives a right, the higher one a duty.</p>"
         "<p><b>The mix-up.</b> Treating \"may elect\" as \"must have\".</p>"
         "<p><b>Remember:</b> in Norway, a right above 30 employees, mandatory above 200.</p>",
    hjelp=hjelp3(
        "This is about codetermination in Norway as lecture 4 presented it.",
        "The Norwegian rule has two thresholds. One gives employees a right; the other makes representation mandatory.",
        "<p>Ask which threshold the statement uses and which kind of rule belongs to it.</p>",
    ),
)

sant(
    "stk-tf10", tema="stakeholder",
    q="<p>In the Duke CFO survey shown in lecture 4 (Graham, 2022), CFOs' answers to on whose behalf a company should be run "
      "moved towards stakeholders between the 2010 and 2022 waves.</p>",
    sann=True,
    felle="<p>The later wave shows fewer CFOs at the shareholders-only end and many more in the middle of the scale.</p>",
    kort="<p><b>True.</b> From 2010 to 2022 more CFOs said a company should take at least some account of stakeholders. "
         "Employees ranked first among them.</p>",
    full="<p><b>The survey.</b> Graham (2022) asked CFOs to place themselves from 0 (shareholders only) to 100 (other "
         "stakeholders only). The lecturer pointed to the clear trend between the two waves: more and more CFOs take "
         "account of some stakeholder value.</p>"
         "<p><b>The ranking.</b> Asked which stakeholders should rank above shareholders, CFOs put employees first and "
         "customers second; government came last.</p>"
         "<p><b>The mix-up.</b> Reading the shift as a move to the stakeholders-only end. Most of the change was into the "
         "middle of the scale.</p>"
         "<p><b>Remember:</b> CFOs moved towards a mix of shareholders and stakeholders.</p>",
    hjelp=hjelp3(
        "This is about the CFO survey the lecturer showed in lecture 4.",
        "The survey compared two waves on a scale from shareholders only to other stakeholders only.",
        "<p>Recall in which direction the distribution moved.</p>",
    ),
)

sant(
    "stk-tf11", tema="stakeholder",
    q="<p>Hart and Zingales agree with Friedman's separation argument when a social activity is separable from making "
      "money, as with corporate charity.</p>",
    sann=True,
    felle="<p>Hart and Zingales reject Friedman only for non-separable activities. For charity, paying out profit for "
          "shareholders to donate works as well.</p>",
    kort="<p><b>True.</b> If shareholders can do the good themselves as efficiently, the firm should maximise profit and "
         "let them. That is the separable case.</p>",
    full="<p><b>The concept.</b> Friedman's separation: firms make money, individuals and governments deal with "
         "externalities. Hart and Zingales (2017) accept this when the activity is separable, as with charity: paying out "
         "profit for shareholders to donate is as good as the firm donating.</p>"
         "<p><b>Where it fails.</b> When profit and damage are tied together by the firm's technology, shareholders cannot "
         "undo the damage themselves. Then the firm should follow shareholders' social preferences.</p>"
         "<p><b>The class summary.</b> The lecturer put it as: shareholders may have their own ESG values, so maximising "
         "shareholder welfare, not market value, already brings some stakeholder value in.</p>"
         "<p><b>Remember:</b> separable, Friedman holds; non-separable, he fails.</p>",
    hjelp=hjelp3(
        "This is about when Hart and Zingales agree with Friedman.",
        "Their argument turns on whether a social activity can be separated from the firm's money-making.",
        "<p>Ask whether shareholders could do the charity themselves just as well.</p>",
    ),
)

sant(
    "stk-tf12", tema="stakeholder",
    q="<p>Hart and Zingales recommend that prosocial investors divest from polluting firms rather than hold the shares and "
      "engage.</p>",
    sann=False,
    felle="<p>Hart and Zingales prefer invest and engage. Divested shares are bought by others and end up with the least "
          "prosocial investors.</p>",
    kort="<p><b>False.</b> They favour holding and voting. Unless prosocial investors hold vastly more wealth, others buy "
         "the shares and restore the price.</p>",
    full="<p><b>The concept.</b> Hart and Zingales (2017) want shareholders to vote on the broad outlines of corporate "
         "policy. On divestment they are sceptical: unless prosocial investors hold vastly more wealth than selfish ones, "
         "other investors buy the shares and restore the price and the divested stock ends up with the least prosocial "
         "owners. So they prefer invest and engage.</p>"
         "<p><b>The link.</b> A voter who might be pivotal feels responsible, which counters amoral drift.</p>"
         "<p><b>The mix-up.</b> Assuming anyone who cares about externalities favours divestment.</p>"
         "<p><b>Remember:</b> Hart and Zingales: engage and vote, do not just sell.</p>",
    hjelp=hjelp3(
        "This is about Hart and Zingales's view on divestment.",
        "Ask who buys the shares when prosocial investors sell and what that does to the firm's price and behaviour.",
        "<p>Compare selling with staying and voting.</p>",
    ),
)

sant(
    "stk-tf13", tema="stakeholder",
    q="<p>In the pie-splitting mentality that Edmans (2020) criticises, value is treated as fixed, so any gain for "
      "stakeholders always comes at shareholders' expense.</p>",
    sann=True,
    felle="<p>The statement describes the mentality Edmans criticises, not his own view. As a description of pie-splitting it "
          "is accurate.</p>",
    kort="<p><b>True.</b> Pie-splitting treats the pie as fixed. Edmans's alternative, pie-growing, says firms can deliver "
         "both purpose and profit.</p>",
    full="<p><b>The concept.</b> Edmans (2020) contrasts a pie-splitting mentality, where value is fixed so whatever "
         "stakeholders gain shareholders lose, with a pie-growing mentality, where companies deliver both purpose and "
         "profit.</p>"
         "<p><b>The class summary.</b> The lecturer said we used to think the pie was fixed, so giving shareholders more "
         "harms stakeholders. Being more ESG aware can grow the pie, so every party can gain however it is cut.</p>"
         "<p><b>The mix-up.</b> Reading \"always\" as a sign of a false statement. Here it correctly describes the "
         "mentality Edmans rejects.</p>"
         "<p><b>Remember:</b> pie-splitting is zero-sum; pie-growing is not.</p>",
    hjelp=hjelp3(
        "This is about Edmans's two mentalities.",
        "Edmans names one mentality where value is fixed and one where it can grow. The statement describes one of them.",
        "<p>Check that the description matches the mentality it is attached to.</p>",
    ),
)

sant(
    "stk-tf14", tema="stakeholder",
    q="<p>In the field experiment shown in lecture 4, job applicants asked for higher wages when told that the employer "
      "was socially responsible.</p>",
    sann=False,
    felle="<p>The direction is reversed: the mean wage bid was significantly higher in the control group.</p>",
    kort="<p><b>False.</b> Applicants told about the firm's social responsibility bid lower wages. They are willing to be "
         "paid less for the same job at a responsible firm.</p>",
    full="<p><b>The experiment.</b> Candidates for the same part-time job stated their wage. The treatment group was told "
         "the firm wanted a positive impact on the community and the environment; the control group was not. The mean "
         "bid was significantly higher in the control group.</p>"
         "<p><b>The lecturer's reading.</b> Applicants are willing to be paid less at a socially responsible firm, so even "
         "a purely profit-driven firm can do well by doing good. She noted that this lower wage is itself a cost to "
         "employees.</p>"
         "<p><b>The mix-up.</b> Reversing the direction.</p>"
         "<p><b>Remember:</b> people accept less pay to work for a responsible firm.</p>",
    hjelp=hjelp3(
        "This is about the employee field experiment in lecture 4.",
        "Applicants bid a wage for the same job, with or without being told about the firm's social responsibility.",
        "<p>Recall which group bid higher.</p>",
    ),
)

sant(
    "stk-tf15", tema="stakeholder",
    q="<p>In Hart and Zingales's model, a small shareholder may sell to a bidder who will make a clean firm dirty even if "
      "he opposes the switch, because he is rarely pivotal and does not feel responsible.</p>",
    sann=True,
    felle="<p>This is amoral drift as Hart and Zingales describe it: people weigh damage only when they feel responsible "
          "for it.</p>",
    kort="<p><b>True.</b> Each small shareholder is almost never pivotal, so he tenders. Unrestricted, public firms drift "
         "towards ignoring their externalities.</p>",
    full="<p><b>The concept.</b> In Hart and Zingales's model, people put weight on damage only when they feel responsible. "
         "A bidder offers a premium for a clean firm, planning to make it dirty. Each small shareholder knows he is almost "
         "never pivotal, so he tenders, even if a majority would have voted against the switch. The reverse deal does not "
         "happen, because a buyer who cleans up a dirty firm takes a loss.</p>"
         "<p><b>The remedy.</b> A shareholder vote on broad policy. A voter who might be pivotal feels responsible.</p>"
         "<p><b>Remember:</b> amoral drift comes from feeling non-pivotal; a vote restores responsibility.</p>",
    hjelp=hjelp3(
        "This is about amoral drift in Hart and Zingales's model.",
        "In the model, people weigh damage only when they feel responsible for the outcome.",
        "<p>Ask whether a small shareholder in a tender offer feels his choice decides the outcome.</p>",
    ),
)

# =============================================================== GOVERNANCE (L5)

sant(
    "gov-tf01", tema="governance",
    q="<p>Adverse selection concerns hidden information before a contract is signed, while moral hazard concerns hidden "
      "action after it.</p>",
    sann=True,
    felle="<p>Timing is exactly the test lecture 5 gives: adverse selection before the transaction, moral hazard after.</p>",
    kort="<p><b>True.</b> The lecturer said the difference is whether the problem happens before or after the contract.</p>",
    full="<p><b>The concept.</b> Lecture 5 splits the principal-agent problem into two. Adverse selection happens before the "
         "transaction: asymmetric information is exploited, as when the borrowers most likely to default are the keenest "
         "to borrow, or in Akerlof's lemons market. Moral hazard happens after: a party alters its behaviour because "
         "others bear the risk, as in debt overhang and asset substitution.</p>"
         "<p><b>The class point.</b> The lecturer said the difference between them is whether they happen before or after "
         "the contract is signed.</p>"
         "<p><b>The mix-up.</b> Classifying by whether information is asymmetric. It is in both; timing decides.</p>"
         "<p><b>Remember:</b> before the contract, adverse selection; after, moral hazard.</p>",
    hjelp=hjelp3(
        "This is about the two forms of the principal-agent problem in lecture 5.",
        "The lecture distinguishes the two by when the problem arises relative to the contract.",
        "<p>Check whether each is placed at the right time.</p>",
    ),
)

sant(
    "gov-tf02", tema="governance",
    q="<p>A firm that switches to a much riskier project right after obtaining a bank loan is an example of adverse "
      "selection.</p>",
    sann=False,
    felle="<p>The switch happens after the contract, so it is moral hazard; specifically asset substitution.</p>",
    kort="<p><b>False.</b> Changing behaviour after the loan, when the bank bears much of the risk, is moral hazard "
         "(asset substitution).</p>",
    full="<p><b>The concept.</b> Moral hazard: after a transaction, individuals alter their behaviour when their "
         "risk-taking is borne by others. Asset substitution is the lecture's example: shareholders of a levered firm "
         "switch to riskier assets, keeping the upside while creditors bear the downside.</p>"
         "<p><b>Why not adverse selection.</b> Adverse selection is about hidden information before the contract. Here the "
         "firm's choice is made after the loan.</p>"
         "<p><b>The mix-up.</b> Calling every lending problem adverse selection because banks know less than borrowers.</p>"
         "<p><b>Remember:</b> a riskier switch after the loan is moral hazard.</p>",
    hjelp=hjelp3(
        "This is about classifying a lending problem in lecture 5's terms.",
        "Adverse selection and moral hazard differ by timing relative to the contract.",
        "<p>Ask when the firm's switch happens.</p>",
    ),
)

sant(
    "gov-tf03", tema="governance",
    q="<p>Agency costs are the costs that agents incur to make sure that principals act in the agents' interest.</p>",
    sann=False,
    felle="<p>The roles are reversed. Principals, the owners, bear the costs of making agents act in the principals' "
          "interest.</p>",
    kort="<p><b>False.</b> Agency costs are borne by principals (typically owners) to ensure that their agents (managers) "
         "act in the principals' best interests.</p>",
    full="<p><b>The concept.</b> In a principal-agent relationship, the principal delegates authority to the agent to act "
         "on her behalf. Agency costs are the costs principals incur to ensure their agents make decisions consistent "
         "with the principals' interests: monitoring, audits, incentive pay and the reporting the lecturer described "
         "(annual, quarterly and event filings).</p>"
         "<p><b>Why they exist.</b> The agent has superior information, chooses her behaviour after the contract and "
         "cannot be monitored efficiently or costlessly.</p>"
         "<p><b>The mix-up.</b> Swapping principal and agent.</p>"
         "<p><b>Remember:</b> owners pay agency costs to keep managers in line.</p>",
    hjelp=hjelp3(
        "This is about the definition of agency costs in lecture 5.",
        "In the principal-agent relationship, one party delegates and the other acts. Ask who pays to control whom.",
        "<p>Check the direction of the roles in the statement.</p>",
    ),
)

sant(
    "gov-tf04", tema="governance",
    q="<p>Exit can discipline a manager even if no shareholder ever sells, because the threat of selling already pushes "
      "the manager to maximise value.</p>",
    sann=True,
    felle="<p>Lecture 5 says it in so many words: ex ante, the threat of exit induces the manager to maximise value.</p>",
    kort="<p><b>True.</b> Exit disciplines through the price. A manager who knows value destruction would trigger selling "
         "avoids it in advance.</p>",
    full="<p><b>The concept.</b> Shareholders have two forms of direct action: voice (voting and engagement) and exit "
         "(selling). If a manager destroys value, selling pushes down the price and hurts him ex post. Ex ante, the threat "
         "of exit induces him to maximise value.</p>"
         "<p><b>The class point.</b> The lecturer said exit is very effective for large shareholders and even the threat "
         "to sell puts pressure on managers.</p>"
         "<p><b>The consequence.</b> A passive index investor who cannot sell loses this tool and keeps only voice.</p>"
         "<p><b>Remember:</b> exit works through the threat, not only the sale.</p>",
    hjelp=hjelp3(
        "This is about how exit works as a governance mechanism.",
        "Exit can work ex post, through an actual sale and ex ante, through what the manager expects.",
        "<p>Ask what a manager does if he knows value destruction would trigger selling.</p>",
    ),
)

sant(
    "gov-tf05", tema="governance",
    q="<p>Engagement with a company's management, which the lecture calls \"jawboning\", is a form of exit.</p>",
    sann=False,
    felle="<p>Engagement means staying and talking. Lecture 5 lists it under voice, together with voting.</p>",
    kort="<p><b>False.</b> Engagement (\"jawboning\") is voice. Exit means selling the shares.</p>",
    full="<p><b>The concept.</b> Lecture 5 gives shareholders two forms of direct action. Voice: voting at the annual "
         "meeting and engagement with the company (\"jawboning\"). Exit: selling the shares, which pushes down the price.</p>"
         "<p><b>The class point.</b> The lecturer said large institutional shareholders have more power to engage, while "
         "individual investors find it hard. Engagement returns in lecture 8 as an investment strategy.</p>"
         "<p><b>The mix-up.</b> Thinking every investor action against management is exit. Exit means leaving; voice means "
         "staying and pushing.</p>"
         "<p><b>Remember:</b> talk is voice, selling is exit.</p>",
    hjelp=hjelp3(
        "This is about the two forms of direct action by shareholders.",
        "Voice means acting as an owner who stays; exit means leaving the firm's shareholder base.",
        "<p>Ask whether an engaging investor keeps or sells her shares.</p>",
    ),
)

sant(
    "gov-tf06", tema="governance",
    q="<p>Lecture 5's board leadership practice says the CEO should not also chair the board and if she does, the board "
      "should have a lead independent director.</p>",
    sann=True,
    felle="<p>This matches the slide: CEO not chair, otherwise a lead independent director.</p>",
    kort="<p><b>True.</b> CEO duality concentrates power, so the fallback is a lead independent director.</p>",
    full="<p><b>The practice.</b> Board monitoring in lecture 5 covers board leadership (CEO not chair, otherwise a lead "
         "independent director), board independence, board diversity and committees for remuneration, audit and "
         "nomination.</p>"
         "<p><b>The class explanation.</b> If the CEO also chairs the board, she oversees the managers, herself included. "
         "The lecturer called it CEO duality: it gives the CEO a lot of power, which is not what we want from a governance "
         "perspective.</p>"
         "<p><b>The mix-up.</b> Thinking duality is banned outright. The lecture allows it with a lead independent "
         "director.</p>"
         "<p><b>Remember:</b> split CEO and chair, or add a lead independent director.</p>",
    hjelp=hjelp3(
        "This is about board leadership in lecture 5.",
        "The practice has a main rule and a fallback for when the main rule is not followed.",
        "<p>Check both parts of the statement against the practice.</p>",
    ),
)

sant(
    "gov-tf07", tema="governance",
    q="<p>Lecture 5 recommends dual-class shares as a way to protect the rights of ordinary shareholders.</p>",
    sann=False,
    felle="<p>Lecture 5 recommends avoiding dual-class shares. They give some owners, such as founders, more votes than "
          "others.</p>",
    kort="<p><b>False.</b> Under shareholder rights, lecture 5 says avoid dual-class shares and protect the right to "
         "propose resolutions.</p>",
    full="<p><b>The practice.</b> Shareholder rights in lecture 5: avoid dual-class shares and protect the right to "
         "propose resolutions.</p>"
         "<p><b>The class explanation.</b> With dual-class shares some shareholders, often founders or a small group of "
         "managers, get more voting power per share. They can then shape strategy with a stake far smaller than their "
         "votes suggest, which can damage governance.</p>"
         "<p><b>The mix-up.</b> Thinking more voting classes means more protection. It protects the insiders, not ordinary "
         "shareholders.</p>"
         "<p><b>Remember:</b> one share, one vote protects ordinary owners.</p>",
    hjelp=hjelp3(
        "This is about shareholder rights in lecture 5.",
        "Dual-class shares give different shares different voting power. Ask who gains from that.",
        "<p>Check whether that helps or hurts ordinary shareholders.</p>",
    ),
)

sant(
    "gov-tf08", tema="governance",
    q="<p>According to lecture 5, good governance of sustainability issues can improve a company's access to capital and "
      "lower its cost of capital.</p>",
    sann=True,
    felle="<p>This is the third benefit on the slide: improved capital flow through more confidence from banks and "
          "investors.</p>",
    kort="<p><b>True.</b> Risk management and public reporting can give banks and investors more confidence, improving "
         "access to capital and reducing its cost.</p>",
    full="<p><b>The concept.</b> Lecture 5 lists three benefits of governing sustainability issues. Better decision making: "
         "understanding stakeholders, risks and opportunities leads to better decisions and higher firm value. Risk "
         "mitigation: fewer controversies, which can bring penalties or legal action. Improved capital flow: more "
         "confidence from banks and investors, which may improve access to capital and lower its cost.</p>"
         "<p><b>The class link.</b> In the cocoa case the lecturer noted that leaks bring share price falls, legal costs and "
         "media attention, which hurt shareholder value even if that is all you care about.</p>"
         "<p><b>Remember:</b> better decisions, less risk, cheaper capital.</p>",
    hjelp=hjelp3(
        "This is about the benefits of governing sustainability issues.",
        "Lecture 5 lists three benefits. One concerns the firm's relationship with banks and investors.",
        "<p>Recall what that benefit does to access to and the cost of capital.</p>",
    ),
)

sant(
    "gov-tf09", tema="governance",
    q="<p>Under the adaptive markets hypothesis (Lo, 2017), a new risk such as carbon may not yet be fully reflected in "
      "stock prices.</p>",
    sann=True,
    felle="<p>That is exactly what the adaptive view allows: with few groups of participants or a new risk, the market is "
          "less efficient.</p>",
    kort="<p><b>True.</b> Under the AMH, efficiency depends on market participants adapting, so carbon may not yet be "
         "fully priced. Under the EMH it would already be in the price.</p>",
    full="<p><b>The concept.</b> The efficient markets hypothesis (Fama, 1970) says prices incorporate all relevant "
         "information. The adaptive markets hypothesis (Lo, 2017) says the degree of efficiency depends on individuals "
         "adapting to a changing environment; prices reflect as much information as the number and nature of groups of "
         "participants allow.</p>"
         "<p><b>The class explanation.</b> The lecturer said climate risk is still fairly new and only a group of investors "
         "took it seriously at first. The market adapts slowly, so carbon risk may not be priced in yet.</p>"
         "<p><b>Remember:</b> AMH: new risks are priced gradually.</p>",
    hjelp=hjelp3(
        "This is about the adaptive markets hypothesis in lecture 5.",
        "The adaptive view ties market efficiency to how many groups of investors understand a risk.",
        "<p>Ask what that implies for a risk that is new.</p>",
    ),
)

sant(
    "gov-tf10", tema="governance",
    q="<p>Lecture 5 names lobbying by incumbent companies, agency problems between companies and investors and investors' "
      "behavioural biases as forces that maintain the status quo.</p>",
    sann=True,
    felle="<p>These are the three forces on the slide that push to maintain finance as usual.</p>",
    kort="<p><b>True.</b> All three keep firms from acting on externalities: lobbying, agency problems and biases such as "
         "chasing returns and herding.</p>",
    full="<p><b>The concept.</b> Lecture 5 asks how to go from identifying externalities to internalising them. Three "
         "forces push to maintain the status quo: lobbying by incumbent companies, agency problems between companies and "
         "investors and behavioural biases of investors (chasing returns, herding).</p>"
         "<p><b>The class explanation.</b> With climate litigation rising, the lecturer asked what stops firms: lobbying "
         "against climate policy, managers who prefer a quiet life and investors who keep buying oil stocks because they "
         "still do fine.</p>"
         "<p><b>The mix-up.</b> Adding incomplete contracts to the list. That is a challenge of finance as usual, listed "
         "separately.</p>"
         "<p><b>Remember:</b> lobbying, agency and biases keep finance as usual in place.</p>",
    hjelp=hjelp3(
        "This is about the forces that keep finance as usual in place.",
        "Lecture 5 lists three forces that push to maintain the status quo.",
        "<p>Check each item in the statement against that list.</p>",
    ),
)

sant(
    "gov-tf11", tema="governance",
    q="<p>Increased subjectivity, with the potential to raise agency costs, is listed in lecture 5 as a governance challenge "
      "of the stakeholder model (SF 2.0).</p>",
    sann=True,
    felle="<p>The SF 2.0 slide lists exactly this, next to balancing all stakeholders and measuring integrated value.</p>",
    kort="<p><b>True.</b> When managers must balance all stakeholders, subjectivity rises and with it the room for agency "
         "costs.</p>",
    full="<p><b>The concept.</b> The challenges of the stakeholder model (SF 2.0) in lecture 5: how to balance the interests "
         "of all stakeholders, increased subjectivity with the potential to increase agency costs and how to measure "
         "integrated value.</p>"
         "<p><b>The conclusion.</b> The lecture ends with the same point: defining the objective as stakeholder value "
         "maximisation can increase agency costs by adding subjectivity and room for manipulation (moral hazard, "
         "greenwashing). A stakeholder focus can still create shareholder value.</p>"
         "<p><b>The mix-up.</b> Thinking a broader objective makes managers more accountable.</p>"
         "<p><b>Remember:</b> the broader the objective, the harder to hold managers to it.</p>",
    hjelp=hjelp3(
        "This is about the governance challenges of SF 2.0.",
        "Lecture 5 lists challenges for each step on the ladder from finance as usual to the stakeholder model.",
        "<p>Recall the list for the stakeholder model.</p>",
    ),
)

sant(
    "gov-tf12", tema="governance",
    q="<p>The evidence shown in lecture 5 establishes that tying executive pay to ESG targets causes better ESG "
      "performance.</p>",
    sann=False,
    felle="<p>The correlation shown is weak and not causal; firms with high ESG ratings may simply be more likely to adopt "
          "ESG pay.</p>",
    kort="<p><b>False.</b> The slide says it: weak correlation between ESG pay and ESG performance, not causal.</p>",
    full="<p><b>The evidence.</b> Lecture 5 showed regressions of ESG ratings on ESG pay with a weakly positive correlation. "
         "The lecturer warned that it cannot be read as causal: it could be that firms with higher ESG ratings are more "
         "likely to put ESG metrics into pay.</p>"
         "<p><b>The concerns.</b> ESG-linked pay often uses tactical short-term targets, vague discretionary measures and "
         "little transparency; most firms judge performance with self-evaluated scores.</p>"
         "<p><b>The mix-up.</b> Reading a correlation as proof.</p>"
         "<p><b>Remember:</b> ESG pay is not proof of ESG performance.</p>",
    hjelp=hjelp3(
        "This is about the evidence on ESG-linked executive pay.",
        "Ask how strong the link was and whether the study could tell which way it runs.",
        "<p>Compare \"causes\" with what a correlation can show.</p>",
    ),
)

sant(
    "gov-tf13", tema="governance",
    q="<p>In the study of ESG-linked pay shown in lecture 5, most firms judged their executives' ESG performance with scores "
      "defined and measured by external parties.</p>",
    sann=False,
    felle="<p>Only a small minority used external evaluation. Most relied on self-evaluation, metrics the firm defines and "
          "measures itself.</p>",
    kort="<p><b>False.</b> Close to 900 firms used self-evaluation and fewer than 100 used external evaluation.</p>",
    full="<p><b>The study.</b> The lecturer showed an accounting paper on ESG metrics in executive pay. On how managers are "
         "judged, close to 900 firms rely on self-evaluation and fewer than 100 on external evaluation. Most firms also "
         "put ESG in short-term rather than long-term pay.</p>"
         "<p><b>Why it matters.</b> She linked the finding to the concern about lack of transparency: if the firm sets and "
         "scores its own targets, outsiders cannot tell how well managers did.</p>"
         "<p><b>The mix-up.</b> Assuming ESG pay rests on independent ratings.</p>"
         "<p><b>Remember:</b> most ESG pay is self-judged.</p>",
    hjelp=hjelp3(
        "This is about how firms measure ESG performance in executive pay.",
        "The study separated scores the firm defines itself from scores set by outsiders.",
        "<p>Recall which kind most firms used.</p>",
    ),
)

sant(
    "gov-tf14", tema="governance",
    q="<p>Schoenmaker and Schramade's guidelines for governing sustainable finance ask regulators to put more weight on "
      "liquid, listed assets in financial institutions.</p>",
    sann=False,
    felle="<p>The guideline asks for the reverse: less focus on liquid, listed assets and room for buy-and-hold "
          "investment.</p>",
    kort="<p><b>False.</b> The supervisory guideline asks regulators to reduce their focus on liquid assets, allow "
         "buy-and-hold investment and stress-test carbon exposure.</p>",
    full="<p><b>The guideline.</b> Supervisory treatment, the fifth guideline: reduce regulators' focus on liquid (listed) "
         "assets in financial institutions, allow buy-and-hold investments and introduce stress tests of exposure to "
         "carbon-intensive assets under alternative climate scenarios.</p>"
         "<p><b>The class explanation.</b> The lecturer said liquidity rules after the financial crisis push institutions "
         "into assets that are easy to buy and sell. Many sustainable projects are long-term and illiquid and may take ten "
         "years to pay off, so regulators could allow for them.</p>"
         "<p><b>The mix-up.</b> Assuming more liquidity is always safer and therefore what the guideline wants.</p>"
         "<p><b>Remember:</b> less liquidity focus, more buy-and-hold, carbon stress tests.</p>",
    hjelp=hjelp3(
        "This is about the supervisory guideline for governing sustainable finance.",
        "Sustainable projects are often long-term and illiquid. Ask what that means for rules that favour liquid assets.",
        "<p>Check the direction of the guideline.</p>",
    ),
)

sant(
    "gov-tf15", tema="governance",
    q="<p>The OECD describes the purpose of corporate governance as building an environment of trust, transparency and "
      "accountability.</p>",
    sann=True,
    felle="<p>This is the OECD wording the lecture quotes: trust, transparency and accountability, for long-term "
          "investment, financial stability and business integrity.</p>",
    kort="<p><b>True.</b> The OECD Principles say governance helps build an environment of trust, transparency and "
         "accountability needed for long-term investment.</p>",
    full="<p><b>The concept.</b> According to the OECD Principles of Corporate Governance, the purpose of corporate "
         "governance is to help build an environment of trust, transparency and accountability necessary for fostering "
         "long-term investment, financial stability and business integrity, supporting stronger growth and more "
         "inclusive societies.</p>"
         "<p><b>The class link.</b> The lecturer explained each word: trust between shareholders and managers, "
         "transparency to shareholders and the public, accountability for bad decisions. She tied the long-term focus "
         "back to the Business Roundtable CEOs.</p>"
         "<p><b>Remember:</b> OECD: trust, transparency, accountability.</p>",
    hjelp=hjelp3(
        "This is about the OECD's description of corporate governance.",
        "The OECD names three qualities that governance should build an environment of.",
        "<p>Recall the three words and compare.</p>",
    ),
)

# ======================================================== FORRETNINGSMODELL (L6)

sant(
    "bm-tf01", tema="forretningsmodell",
    q="<p>Intangible resources such as human capital appear on the balance sheet, just as goodwill does.</p>",
    sann=False,
    felle="<p>Lecture 6's key distinction: intangible assets such as goodwill show up on the balance sheet; intangible "
          "resources such as human capital do not.</p>",
    kort="<p><b>False.</b> Intangible assets (goodwill) are on the balance sheet. Intangible resources (human capital) are "
         "not.</p>",
    full="<p><b>The concept.</b> As economies shift from agriculture and industry to services, value moves from tangible "
         "assets to intangibles. Lecture 6 separates intangible assets, such as goodwill, which show up on the balance "
         "sheet, from intangible resources, such as human capital, which do not.</p>"
         "<p><b>Why it matters.</b> Much of what sustainability changes, such as brand trust, employee motivation and "
         "know-how, are intangible resources. An analysis of the accounts alone misses them. This is also why most listed "
         "firms trade above book value.</p>"
         "<p><b>The mix-up.</b> Treating \"intangible\" as one category.</p>"
         "<p><b>Remember:</b> assets on the balance sheet, resources off it.</p>",
    hjelp=hjelp3(
        "This is about the distinction between intangible assets and intangible resources.",
        "Lecture 6 separates the two by whether they appear in the accounts.",
        "<p>Ask where human capital and goodwill each belong.</p>",
    ),
)

sant(
    "bm-tf02", tema="forretningsmodell",
    q="<p>Goodwill, the price paid in an acquisition above the book value of the assets, need not reflect the value of the "
      "acquired firm's intangible resources.</p>",
    sann=True,
    felle="<p>The slide says goodwill is not necessarily a good reflection of the value of the intangible resources.</p>",
    kort="<p><b>True.</b> Goodwill is a premium paid in a deal. It may be more or less than what the target's people, "
         "know-how and brand are worth.</p>",
    full="<p><b>The concept.</b> Goodwill is the price paid in an acquisition in excess of the book value of assets. The "
         "lecturer described it as the premium on top of book value paid in M&amp;A deals, capturing things such as brand "
         "strength, technology and human capital, which are hard to value.</p>"
         "<p><b>The caveat.</b> The slide adds that goodwill is not necessarily a good reflection of the value of the "
         "intangible resources. It reflects what one buyer paid on one day.</p>"
         "<p><b>The mix-up.</b> Reading goodwill as a measure of a firm's human capital.</p>"
         "<p><b>Remember:</b> goodwill is a price paid, not a valuation of intangibles.</p>",
    hjelp=hjelp3(
        "This is about what goodwill does and does not measure.",
        "Goodwill arises only in an acquisition, as the price paid above book value.",
        "<p>Ask whether a price paid in one deal must equal the value of the people and know-how acquired.</p>",
    ),
)

sant(
    "bm-tf03", tema="forretningsmodell",
    q="<p>Haskel and Westlake (2017) describe intangibles as often scalable and as generating spillovers.</p>",
    sann=True,
    felle="<p>Both are on the list of four characteristics: sunk cost, spillovers, scalability and synergies.</p>",
    kort="<p><b>True.</b> The four characteristics are sunk cost, spillovers, scalability and synergies.</p>",
    full="<p><b>The concept.</b> Haskel and Westlake (2017) give four economic characteristics of intangibles: they are a "
         "sunk cost, they generate spillovers, they are often scalable and they tend to have synergies with each other.</p>"
         "<p><b>The class examples.</b> Spillovers: like the positive externality of innovation in lecture 3. Scalable: "
         "software can be copied and sold again at little extra cost, unlike machines. Sunk cost: a failed innovation "
         "often leaves nothing to sell. Synergies: human capital complements technology.</p>"
         "<p><b>The mix-up.</b> Thinking intangibles can be resold if a project fails. That would contradict sunk cost.</p>"
         "<p><b>Remember:</b> sunk, spill over, scale, combine.</p>",
    hjelp=hjelp3(
        "This is about Haskel and Westlake's four characteristics of intangibles.",
        "The four characteristics describe cost, effects on others, use at scale and combination.",
        "<p>Check whether both named features are on the list.</p>",
    ),
)

sant(
    "bm-tf04", tema="forretningsmodell",
    q="<p>In the DuPont decomposition, asset turnover (sales divided by assets) measures how profitable a firm's assets "
      "are.</p>",
    sann=False,
    felle="<p>Asset turnover contains no profit. It measures sales per dollar of assets; profitability enters through the "
          "net profit margin.</p>",
    kort="<p><b>False.</b> Asset turnover measures sales per dollar of assets. Return on assets is net profit / assets, "
         "margin times turnover.</p>",
    full="<p><b>The concept.</b> ROE = (net profit / sales) × (sales / assets) × (assets / equity): net profit margin, asset "
         "turnover and financial leverage.</p>"
         "<p><b>The slide error.</b> The lecture 6 slide labels Oatly's 0.58 \"return on assets\". It is asset turnover. "
         "Oatly's true 2022 return on assets was −0.4 / 1.2 = −33%. In class the turnover figure looked positive, as if "
         "all was fine, until the negative margin was considered.</p>"
         "<p><b>The mix-up.</b> Trusting the slide's label.</p>"
         "<p><b>Remember:</b> turnover is activity, not profitability.</p>",
    hjelp=hjelp3(
        "This is about what each DuPont ratio measures.",
        "Write the ratio out: what is in the numerator and in the denominator?",
        "<p>Ask whether a ratio without profit can measure profitability.</p>",
    ),
)

sant(
    "bm-tf05", tema="forretningsmodell",
    q="<p>When a firm's net profit margin is negative, higher financial leverage makes its return on equity more "
      "negative.</p>",
    sann=True,
    felle="<p>Leverage multiplies whatever the margin delivers. With a loss, it magnifies the loss per unit of equity, as "
          "Oatly's 2022 figures show.</p>",
    kort="<p><b>True.</b> ROE is margin × turnover × leverage. With a negative margin, a larger leverage factor gives a "
         "more negative ROE.</p>",
    full="<p><b>The concept.</b> In the DuPont formula, leverage (assets / equity) multiplies the return on assets. A "
         "positive return is magnified, but so is a loss.</p>"
         "<p><b>Oatly.</b> In 2022 losses ate equity, so leverage rose to 1.5. With a margin of −57% and turnover of 0.58, "
         "ROE was about −50%, worse than −17% in 2021. Higher turnover and higher leverage both made it more negative.</p>"
         "<p><b>The mix-up.</b> Thinking leverage always raises ROE. It raises its size in either direction.</p>"
         "<p><b>Remember:</b> leverage magnifies; with a negative margin, it magnifies the loss.</p>",
    hjelp=hjelp3(
        "This is about how leverage enters the DuPont formula.",
        "ROE is the product of three ratios. Ask what multiplying a negative number by a larger positive factor does.",
        "<p>Check the sign of the margin and the effect of the leverage factor.</p>",
    ),
)

sant(
    "bm-tf06", tema="forretningsmodell",
    q="<p>A rise in a company's gross margin is on its own enough to show that the company has become profitable.</p>",
    sann=False,
    felle="<p>Gross margin comes before operating costs, interest and tax. A firm can improve it and still make a loss, as "
          "Oatly did.</p>",
    kort="<p><b>False.</b> Gross margin is revenue minus cost of goods sold. Operating costs, interest and tax still come "
         "after it.</p>",
    full="<p><b>The concept.</b> Gross margin is gross profit over revenue: revenue minus cost of goods sold. Operating "
         "expenses, interest and tax are deducted later, so net profit can still be negative.</p>"
         "<p><b>Oatly.</b> Its gross margin rose from 19.4% in 2023 to 28.7% in 2024, yet its free cash flow stayed "
         "negative. The lecturer added that a higher gross margin could come from higher revenue or lower cost of goods "
         "sold and the data could not say which.</p>"
         "<p><b>The mix-up.</b> Treating any margin as proof of profit.</p>"
         "<p><b>Remember:</b> gross margin is only the first layer of profitability.</p>",
    hjelp=hjelp3(
        "This is about what gross margin includes and leaves out.",
        "Gross margin subtracts only one kind of cost from revenue.",
        "<p>List the costs that come after gross profit.</p>",
    ),
)

sant(
    "bm-tf07", tema="forretningsmodell",
    q="<p>SASB's financial materiality looks outside-in, at how sustainability issues affect the firm and is aimed at "
      "investors.</p>",
    sann=True,
    felle="<p>SASB defines material information as reasonably likely to be important to investors: the outside-in, "
          "investor lens.</p>",
    kort="<p><b>True.</b> SASB: information reasonably likely to be important to investors. The direction is outside-in, "
         "the audience investors.</p>",
    full="<p><b>The concept.</b> SASB's approach rests on a traditional, financially oriented definition: information "
         "reasonably likely to be important to investors in making investment decisions. That is outside-in: how "
         "sustainability affects the firm. GRI's impact materiality is inside-out: how the firm affects the economy, the "
         "environment and people, for all stakeholders.</p>"
         "<p><b>The class point.</b> The lecturer explained double materiality as both layers: a firm's activity affects "
         "the environment and society and that in turn affects the firm's financial performance.</p>"
         "<p><b>Remember:</b> SASB is outside-in for investors; GRI is inside-out for stakeholders.</p>",
    hjelp=hjelp3(
        "This is about SASB's definition of materiality.",
        "Each standard-setter has a direction (effect on the firm or effect of the firm) and an audience.",
        "<p>Recall SASB's definition and check both parts of the statement.</p>",
    ),
)

sant(
    "bm-tf08", tema="forretningsmodell",
    q="<p>GRI's materiality definition covers only information that is important to investors in making investment "
      "decisions.</p>",
    sann=False,
    felle="<p>That is SASB's definition. GRI looks at the organisation's effect on economic, environmental and social value "
          "for itself, its stakeholders and society.</p>",
    kort="<p><b>False.</b> The investor definition is SASB's. GRI covers topics that affect value \"for itself, its "
         "stakeholders and society at large\".</p>",
    full="<p><b>The concept.</b> GRI: material topics are those that have a direct or indirect impact on an organisation's "
         "ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders "
         "and society at large. That is impact materiality, inside-out, for all stakeholders.</p>"
         "<p><b>The contrast.</b> SASB uses the financial definition: information important to investors. Lecture 6 "
         "concludes with double materiality: look through both lenses.</p>"
         "<p><b>The mix-up.</b> Swapping SASB and GRI.</p>"
         "<p><b>Remember:</b> GRI is about impact on society; SASB is about investors.</p>",
    hjelp=hjelp3(
        "This is about GRI's definition of materiality.",
        "SASB and GRI give different definitions. Ask whose audience is investors only.",
        "<p>Match the definition in the statement to the right standard-setter.</p>",
    ),
)

sant(
    "bm-tf09", tema="forretningsmodell",
    q="<p>Khan, Serafeim and Yoon (2016) find that firms that perform well on immaterial sustainability issues also "
      "outperform.</p>",
    sann=False,
    felle="<p>Only performance on material issues is linked to outperformance; performance on immaterial issues shows no "
          "such difference.</p>",
    kort="<p><b>False.</b> Firms with good ratings on material issues outperform; performance on immaterial issues does not "
         "matter.</p>",
    full="<p><b>The finding.</b> Khan, Serafeim and Yoon (2016) compared firms by how well they perform on material and on "
         "immaterial sustainability issues. Firms with good ratings on material issues significantly outperform firms "
         "with poor ratings on them; on immaterial issues there is no such difference.</p>"
         "<p><b>The class point.</b> The lecturer presented it as the first evidence on materiality and as the reason "
         "materiality analysis matters.</p>"
         "<p><b>The mix-up.</b> \"Good ESG pays\" across the board. It pays only on the issues that matter for the "
         "business.</p>"
         "<p><b>Remember:</b> material issues pay; immaterial ones do not.</p>",
    hjelp=hjelp3(
        "This is about the materiality study by Khan, Serafeim and Yoon.",
        "The study split sustainability performance into material and immaterial issues.",
        "<p>Recall on which kind performance was linked to returns.</p>",
    ),
)

sant(
    "bm-tf10", tema="forretningsmodell",
    q="<p>A sustainability issue that is financially immaterial for an industry today can become material later.</p>",
    sann=True,
    felle="<p>Rogers and Serafeim's pathways to materiality describe exactly this: from status quo to an issue material for "
          "the entire industry.</p>",
    kort="<p><b>True.</b> Materiality moves. Rogers and Serafeim show how issues become financially material, which is why "
         "firms keep reviewing their assessments.</p>",
    full="<p><b>The concept.</b> Rogers and Serafeim describe pathways to materiality: status quo (immaterial), catalyst, "
         "stakeholder pressure, company response and regulatory response and innovation, when the issue is material for "
         "the entire industry.</p>"
         "<p><b>The class explanation.</b> The lecturer compared it to an externality everyone ignores until some firms "
         "deviate, awareness grows and rules finally force firms to act. The CCBJH case shows a firm that keeps reviewing "
         "its material issues as social conditions change.</p>"
         "<p><b>Remember:</b> materiality is not fixed.</p>",
    hjelp=hjelp3(
        "This is about whether materiality can change over time.",
        "Lecture 6 showed a framework describing how issues become financially material.",
        "<p>Recall where that pathway starts and where it ends.</p>",
    ),
)

sant(
    "bm-tf11", tema="forretningsmodell",
    q="<p>In Hambrick and Fredrickson's list of what a strategy must contain, \"staging\" concerns the speed and sequence "
      "of the company's moves.</p>",
    sann=True,
    felle="<p>That is the slide's wording for staging. Markets are arenas, entry routes are vehicles.</p>",
    kort="<p><b>True.</b> Staging: what will be the speed and sequence of moves.</p>",
    full="<p><b>The concept.</b> Hambrick and Fredrickson (2001): arenas (in which markets will the company be active), "
         "vehicles (how will it get there), differentiators (how can it win in the marketplace), staging (what will be "
         "the speed and sequence of moves) and economic logic (how will returns be obtained).</p>"
         "<p><b>The class explanation.</b> The lecturer asked of staging whether the company will move quickly or more "
         "slowly so that it can adapt to changes.</p>"
         "<p><b>The mix-up.</b> Confusing staging with vehicles. Vehicles are the route; staging is the timing and "
         "order.</p>"
         "<p><b>Remember:</b> staging is speed and sequence.</p>",
    hjelp=hjelp3(
        "This is about the five elements of a strategy.",
        "Each element answers one question: where, how to get there, how to win, when and in what order, how to earn.",
        "<p>Match staging to its question.</p>",
    ),
)

sant(
    "bm-tf12", tema="forretningsmodell",
    q="<p>In Porter's matrix shown in lecture 6, a firm that targets one segment of the market with a distinctive product "
      "follows a cost focus strategy.</p>",
    sann=False,
    felle="<p>A segment plus a distinctive product is differentiation focus. Cost focus means competing on cost within a "
          "segment.</p>",
    kort="<p><b>False.</b> One segment and a differentiated product is differentiation focus, the box where the lecturer "
         "placed Oatly.</p>",
    full="<p><b>The concept.</b> Porter's matrix crosses market scope (entire market or a segment) with competitive "
         "advantage (cost or differentiation): cost leadership, differentiation, cost focus and differentiation focus.</p>"
         "<p><b>The class example.</b> The lecturer placed Oatly in differentiation focus: it serves the oat-product segment "
         "and competes by being different, not cheap. When cheaper rivals entered, it had to cut costs as well.</p>"
         "<p><b>The mix-up.</b> Reading \"focus\" as \"cost\". Focus refers to the scope, a segment.</p>"
         "<p><b>Remember:</b> focus is the scope; cost or differentiation is the advantage.</p>",
    hjelp=hjelp3(
        "This is about Porter's generic strategies.",
        "The matrix has two dimensions: market scope and source of advantage.",
        "<p>Place the firm on each dimension, then name the box.</p>",
    ),
)

sant(
    "bm-tf13", tema="forretningsmodell",
    q="<p>Among the three impact criteria in lecture 6, \"intentional\" asks how relevant the impact is to the company's "
      "value drivers.</p>",
    sann=False,
    felle="<p>Relevance to the value drivers is the \"material\" criterion. \"Intentional\" asks whether the impact is a "
          "deliberate part of strategy and purpose.</p>",
    kort="<p><b>False.</b> That describes \"material\". \"Intentional\" asks whether the impact is a deliberate choice, part "
         "of strategy and purpose.</p>",
    full="<p><b>The concept.</b> The three impact criteria: material (how relevant is the impact to sales, profits, "
         "investment and cost of capital), intentional (is it a deliberate choice, part of strategy and purpose) and "
         "transformational (does the firm drive major change through its business model, technology, scale or "
         "standards).</p>"
         "<p><b>Oatly.</b> Material: yes, impact and revenue come from the same litre sold. Intentional: yes, the shift to "
         "plant-based diets is central to its purpose. Transformational: only if it shifts diets at scale.</p>"
         "<p><b>The mix-up.</b> Swapping material and intentional.</p>"
         "<p><b>Remember:</b> material is about value drivers; intentional is about purpose.</p>",
    hjelp=hjelp3(
        "This is about the three impact criteria.",
        "The criteria ask about relevance to value, deliberateness and scale of change.",
        "<p>Match the question in the statement to the right criterion.</p>",
    ),
)

sant(
    "bm-tf14", tema="forretningsmodell",
    q="<p>Schoenmaker and Schramade's guidelines for long-term value creation recommend getting rid of short-term variable "
      "pay.</p>",
    sann=True,
    felle="<p>The seventh guideline says it directly: base incentives on long-term objectives and get rid of short-term "
          "variable pay.</p>",
    kort="<p><b>True.</b> The seventh guideline: base incentives for management and employees on long-term objectives and "
         "get rid of short-term variable pay.</p>",
    full="<p><b>The concept.</b> Schoenmaker and Schramade (2019) give seven guidelines for long-term value creation: make "
         "purpose part of strategy; integrate sustainability and externalities in all functions; communicate long-term "
         "goals; deliver on promises; build key long-term intangibles; measure performance on the long term; base "
         "incentives on long-term objectives and get rid of short-term variable pay.</p>"
         "<p><b>The link.</b> It echoes lecture 5: lengthen executives' horizons, as Starbucks did by moving sustainability "
         "from the annual bonus into three-year equity awards.</p>"
         "<p><b>Remember:</b> LTVC means long-term incentives, not annual bonuses.</p>",
    hjelp=hjelp3(
        "This is about the guidelines for long-term value creation.",
        "The last of the seven guidelines concerns incentives for management and employees.",
        "<p>Recall what it says about short-term variable pay.</p>",
    ),
)

sant(
    "bm-tf15", tema="forretningsmodell",
    q="<p>In lecture 6's stakeholder analysis, stakeholders are prioritised with an interest-power matrix after they have "
      "been identified and categorised.</p>",
    sann=True,
    felle="<p>The order on the slide is identify, categorise, prioritise and the tool for the last step is the "
          "interest-power matrix.</p>",
    kort="<p><b>True.</b> Identify everyone affected, categorise (internal or external, by type), then prioritise with an "
         "interest-power matrix.</p>",
    full="<p><b>The concept.</b> Stakeholder analysis in lecture 6 has three steps: identify all potential stakeholders "
         "(people, groups or organisations affected), categorise them (internal versus external, by type) and prioritise "
         "them with an interest-power matrix.</p>"
         "<p><b>The class point.</b> The lecturer said there is no clear-cut answer to which group matters most; for some "
         "firms it is suppliers, for others consumers or employees. The steps let you reason it through.</p>"
         "<p><b>A related tool.</b> The stakeholder impact map records each group's short- and long-term goals and how the "
         "company helps or hurts it.</p>"
         "<p><b>Remember:</b> identify, categorise, prioritise.</p>",
    hjelp=hjelp3(
        "This is about the steps of stakeholder analysis.",
        "The analysis has three steps in a fixed order and the last one uses a matrix.",
        "<p>Check the order and the tool in the statement.</p>",
    ),
)
