# -*- coding: utf-8 -*-
"""Eksamensstil FIE459, pakke B: korte spørsmål etter foreleserens eksempler.
   Temaer: stakeholder (forelesning 4), governance (5) og forretningsmodell (6).
   Spesifikasjon: docs/fie459-eksempelstil-spek.md."""
from trening_lib import *  # noqa: F401,F403

# ============================================================ STAKEHOLDER (forelesning 4)

statisk(
    "stk-k01", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Lecture 4 sets an old view of the purpose of business against a new view. Each view has one name attached to it.",
        "The new view says that firms function best and serve the greater good when their actions reflect what is best for employees, suppliers, the community, partners and shareholders.",
        "<p>Sort the four names by what each one argued in lecture 4, then pick the one behind the new view.</p>",
    ),
    q="<p>Which author is associated with stakeholder theory?</p>",
    alternativer=[
        R("Edward Freeman"),
        F("Milton Friedman", "Friedman (1970) stands for the old view: the responsibility of business is tied to profit for the owners."),
        F("Michael Jensen", "Jensen (2002) is a critic of stakeholder theory. He warns that it weakens the objective managers are held to."),
        F("Alex Edmans", "Edmans (2020) wrote about growing the pie. He is not the name the lecture puts on stakeholder theory."),
    ],
    kort="<p><b>Edward Freeman.</b> The lecture puts his name on the stakeholder theory slide: businesses exist to do more than make money for shareholders.</p>",
    full="<p>Lecture 4 contrasts two views. The old view, shareholder theory, belongs to Friedman (1970). The new view, stakeholder theory, is shown with Edward Freeman's name: firms serve the greater good when their actions reflect what is best for all stakeholders, meaning employees, suppliers, the community, partners and shareholders. Jensen is a critic of that view and Edmans adds the idea of growing the pie. The usual mistake is to mix up Freeman and Friedman because the names look alike.</p>"
         "<p><b>Remember:</b> Friedman is shareholders, Freeman is stakeholders.</p>",
)

statisk(
    "stk-k02", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "This is one of the three academic critiques of the Business Roundtable statement in lecture 4. Match the critique to its author.",
        "The critics share one worry: replacing a measurable objective (shareholder value) with a less measurable one (stakeholder value) can raise agency costs.",
        "<p>Ask what a manager gains when nobody can check the objective, then find the alternative that says so.</p>",
    ),
    q="<p>According to Jensen (2002), stakeholder theory allows managers to:</p>",
    alternativer=[
        R("Design their own objective functions"),
        F("Internalise externalities before regulators act", "This is a possible benefit of a stakeholder focus from lecture 5. It is not Jensen's critique."),
        F("Ignore the business judgement rule", "The business judgement rule belongs to the Harvard Law School Forum's legal argument and it protects directors."),
        F("Vote on the broad outlines of policy", "Voting on policy is what Hart and Zingales propose for shareholders, not what Jensen says about managers."),
    ],
    kort="<p><b>Design their own objective functions.</b> With no measurable objective, managers can run the firm in their own interest, which raises agency costs.</p>",
    full="<p>Jensen (2002) argues that stakeholder theory lets managers design their own objective functions and run firms in their own interests. Shareholder value can be measured. Stakeholder value is harder to measure, so almost any decision can be defended as good for someone. That is why a stakeholder orientation can increase agency costs. Do not confuse this with Mehrotra and Morck (the bright line) or with Bebchuk and Tallarita (who counts, trade-offs and how to balance interests).</p>"
         "<p><b>Remember:</b> Jensen: a less measurable objective lets managers set their own objective.</p>",
)

statisk(
    "stk-k03", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Lecture 4 lists three academic critiques of the Business Roundtable statement. Each has a phrase you can recognise it by.",
        "One critique contrasts a clear yardstick for performance with an 'ill-defined charge' that gives self-interested insiders broader scope to extract private benefits.",
        "<p>Go through the critics one by one and recall the key phrase of each.</p>",
    ),
    q="<p>Who called shareholder value maximisation a \"bright line\" to evaluate performance?</p>",
    alternativer=[
        R("Mehrotra and Morck (2017)"),
        F("Jensen (2002)", "Jensen's phrase is about managers and their objective functions. The quoted words are not his."),
        F("Bebchuk and Tallarita (2020)", "Their critique is that a stakeholder orientation insulates management and leaves key choices to corporate leaders."),
        F("Hart and Zingales (2017)", "They discuss shareholder welfare versus market value. They are not among the three critics on this slide."),
    ],
    kort="<p><b>Mehrotra and Morck (2017).</b> They set the bright line of shareholder value against stakeholder welfare as an ill-defined charge.</p>",
    full="<p>Mehrotra and Morck (2017) say that shareholder value maximisation is a bright line to evaluate performance, while stakeholder welfare maximisation is an ill-defined charge that gives self-interested insiders broader scope for private benefits extraction. The point is the same as Jensen's, but the phrase is theirs. Jensen (2002) talks about managers designing their own objective functions. Bebchuk and Tallarita (2020) talk about insulation from shareholders and reduced accountability.</p>"
         "<p><b>Remember:</b> bright line = Mehrotra and Morck.</p>",
)

statisk(
    "stk-k04", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Bebchuk and Tallarita criticise the stakeholder orientation in the Business Roundtable statement. The question asks who loses their grip on management.",
        "Their claim is that a stakeholder orientation reduces accountability by lessening financial performance as a disciplining mechanism and harms economic performance.",
        "<p>Ask which group uses financial performance to discipline managers.</p>",
    ),
    q="<p>According to Bebchuk and Tallarita (2020), a stakeholder orientation insulates management from:</p>",
    alternativer=[
        R("Shareholders"),
        F("Employees", "Employees are one of the groups a stakeholder orientation claims to serve, not the group that loses control."),
        F("Regulators", "The critique is about accountability inside the firm, not about escaping public supervision."),
        F("Customers", "Customers are stakeholders in the statement. The critique is about who can hold managers to account."),
    ],
    kort="<p><b>Shareholders.</b> When financial performance matters less as a disciplining mechanism, the owners can no longer hold management to account.</p>",
    full="<p>Bebchuk and Tallarita (2020) argue that a stakeholder orientation insulates management from shareholders, reduces accountability and harms economic performance. Financial performance is the tool owners use to discipline managers. If managers can point to other stakeholders, that tool becomes weaker. They add that stakeholderists avoid saying which groups count, overlook trade-offs with long-term shareholder value and give no method to balance interests. All three are left to corporate leaders.</p>"
         "<p><b>Remember:</b> Bebchuk and Tallarita: insulation from shareholders means less accountability.</p>",
)

statisk(
    "stk-k05", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "The Harvard Law School Forum on Corporate Governance asked whether the Business Roundtable statement is legally correct. The answer rests on Delaware law.",
        "In Delaware, where many US public companies are incorporated, the business and affairs of a company are entrusted to the oversight of its board of directors and the directors have a fiduciary duty.",
        "<p>Recall who the Forum says the directors and the CEO act on behalf of.</p>",
    ),
    q="<p>Under Delaware law, as the Harvard Law School Forum describes it, directors owe a fiduciary duty to:</p>",
    alternativer=[
        R("The shareholders"),
        F("All stakeholders", "This is what the Business Roundtable statement suggests and the Forum calls that legally incorrect."),
        F("The employees", "Employees get board seats under German and Norwegian rules, but that is not the Delaware duty."),
        F("The federal government", "A federal charter is the proposal in the Accountable Capitalism Act, not existing Delaware law."),
    ],
    kort="<p><b>The shareholders.</b> The Forum's point is that shareholders own the company, so a pledge to serve other constituencies is legally incorrect.</p>",
    full="<p>The Harvard Law School Forum on Corporate Governance notes that in Delaware, where many US public companies are incorporated, directors have a fiduciary duty to act in the best interests of the shareholders. Shareholders own the company and directors and CEOs act on their behalf. Stating that a corporation will further the interests of other constituencies is therefore legally incorrect. The Forum also calls the statement unnecessary because the business judgement rule already protects directors' decisions.</p>"
         "<p><b>Remember:</b> Delaware: the fiduciary duty runs to shareholders.</p>",
)

statisk(
    "stk-k06", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "The Harvard Law School Forum called the Business Roundtable statement unnecessary. The reason is a legal principle that already gives directors room.",
        "Decisions of directors are presumed to be in the best interests of the corporation and its shareholders if the directors have discharged their fiduciary duties of care and loyalty.",
        "<p>Ask which item gives directors room for judgement. The others add duties or board seats.</p>",
    ),
    q="<p>What protects directors' decisions when they have met their duties of care and loyalty?</p>",
    alternativer=[
        R("The business judgement rule"),
        F("The Accountable Capitalism Act", "This is a US proposal that adds duties for directors through a federal charter. It does not shield their decisions."),
        F("The Board Representation Act", "This is the Swedish law on employee representation on boards."),
        F("The Companies Act", "This is the Norwegian law that lets employees elect board representatives."),
    ],
    kort="<p><b>The business judgement rule.</b> It presumes directors' decisions are in the best interests of the corporation if they met their duties.</p>",
    full="<p>The Harvard Law School Forum says the Business Roundtable statement is unnecessary. Decisions of directors are in general protected by the business judgement rule: they are presumed to be in the best interests of the corporation and its shareholders if the directors have discharged their fiduciary duties of care and loyalty. Under this rule directors can already do what the statement intends. The Accountable Capitalism Act is a US proposal. The Companies Act (Norway) and the Board Representation Act (Sweden) are about employees on boards.</p>"
         "<p><b>Remember:</b> duties of care and loyalty met means the business judgement rule protects the decision.</p>",
)

statisk(
    "stk-k07", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Lecture 4 shows how some countries write worker representation into law. The German rule has two thresholds.",
        "In Germany the share of worker representatives on the supervisory board depends on the number of employees: one level above 500 employees and a higher level above 2,000.",
        "<p>Place each share with its rule: the lower German threshold, the higher German threshold and the two numbers from the US proposal.</p>",
    ),
    q="<p>In German firms with over 2,000 employees, what share of the supervisory board must be worker representatives?</p>",
    alternativer=[
        R("Half"),
        F("One-third", "This is the German rule for businesses with over 500 employees, the lower threshold."),
        F("At least 40%", "This is the share of board members workers would elect under the proposed US Accountable Capitalism Act."),
        F("75%", "This is the approval needed for political spending under the Accountable Capitalism Act."),
    ],
    kort="<p><b>Half.</b> Above 500 employees it is one-third of the supervisory board and above 2,000 employees it is 50%.</p>",
    full="<p>German worker representation laws mandate employee representation on the supervisory board. In businesses with over 500 employees, one-third of the members must be worker representatives. With over 2,000 employees, 50% must be. The other numbers in the lecture belong to the proposed US Accountable Capitalism Act: workers elect at least 40% of the board and political spending needs approval from 75% of directors and shareholders. In Norway employees may elect representatives above 30 employees and it is mandatory above 200.</p>"
         "<p><b>Remember:</b> Germany: over 500 gives one-third, over 2,000 gives half.</p>",
)

statisk(
    "stk-k08", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Hart and Zingales keep the idea that the firm serves its owners but change what the firm should maximise.",
        "Their starting point is that shareholders care about other things than money, so the firm should consider shareholders' preferences when it makes decisions.",
        "<p>Separate what they reject from what they propose. The title of their paper names both.</p>",
    ),
    q="<p>According to Hart and Zingales (2017), companies should maximise:</p>",
    alternativer=[
        R("Shareholder welfare"),
        F("Market value", "This is the objective they argue against. It leaves out what the owners care about besides money."),
        F("Stakeholder welfare", "They keep the owners as the party the firm serves. They are not stakeholder theorists."),
        F("Integrated value", "Integrated value is the SF 2.0 objective from Schoenmaker and Schramade, not from this paper."),
    ],
    kort="<p><b>Shareholder welfare.</b> The paper is titled \"Companies should maximize shareholder welfare not market value\".</p>",
    full="<p>Hart and Zingales (2017) argue that companies should maximise shareholder welfare, not market value. Shareholders are people who care about more than money and social implications are often non-separable from the business decision. The firm should therefore consider shareholders' preferences, including social ones. This is not stakeholder theory: the owners remain the party the firm serves. It is also not Friedman's view, because welfare is wider than market value.</p>"
         "<p><b>Remember:</b> Hart and Zingales: welfare of shareholders, not market value and not all stakeholders.</p>",
)

statisk(
    "stk-k09", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "Friedman's reply to social concerns is separation: let companies make money and let individuals and governments deal with externalities. Hart and Zingales say when this fails.",
        "With corporate charity the reply works: paying out profit for owners to donate is as good as the firm donating. The Walmart example with high-capacity magazines is the case where it does not work.",
        "<p>Ask whether the owners can undo the damage themselves with the profit they receive.</p>",
    ),
    q="<p>For Hart and Zingales, Friedman's separation argument fails when profit and social damage are:</p>",
    alternativer=[
        R("Non-separable"),
        F("Separable", "This is the case where they agree with Friedman, as with corporate charity."),
        F("Internalised by government", "If government has internalised the externality, Friedman's answer holds and no problem remains."),
        F("Immaterial", "Materiality is the concept from lecture 6 about which issues count. It is not the condition in this argument."),
    ],
    kort="<p><b>Non-separable.</b> When the firm's technology ties profit and damage together, shareholders cannot undo the damage with the profit.</p>",
    full="<p>Friedman's separation argument says companies should make money and leave externalities to individuals and governments. Hart and Zingales accept this when the social activity is separable from money-making, as with charity. It fails when profit and damage are non-separable. Their example is Walmart selling high-capacity magazines: giving shareholders the profit to spend on gun control might not be as efficient as not selling the magazines. The lecture slide says it in one line: social implications are often non-separable from the business decision.</p>"
         "<p><b>Remember:</b> separable: Friedman holds. Non-separable: he does not.</p>",
)

statisk(
    "stk-k10", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Lecture 4 ends the debate on the purpose of the firm with two contributions, each with its own author or authors.",
        "One contribution contrasts a pie-splitting mentality with a pie-growing mentality and defines purpose as the answer to how the world is a better place by your company being here.",
        "<p>Match each name to its idea: stakeholder theory, shareholder welfare, the objective function critique and the pie.</p>",
    ),
    q="<p>Who wrote \"Grow the Pie\" about companies delivering both purpose and profit?</p>",
    alternativer=[
        R("Alex Edmans"),
        F("Luigi Zingales", "Zingales wrote with Hart about shareholder welfare versus market value."),
        F("Edward Freeman", "Freeman is the name behind stakeholder theory."),
        F("Michael Jensen", "Jensen is a critic who warns that stakeholder theory raises agency costs."),
    ],
    kort="<p><b>Alex Edmans.</b> Edmans (2020), \"Grow the Pie: How Great Companies Deliver Both Purpose and Profit\".</p>",
    full="<p>Edmans (2020) wrote \"Grow the Pie\". He contrasts the pie-splitting mentality with the pie-growing mentality and argues that companies can deliver both purpose and profit. Purpose is the answer to the question \"how is the world a better place by your company being here?\". The lecture shows him next to Hart and Zingales, who argue for maximising shareholder welfare. Freeman stands for stakeholder theory and Jensen is one of its critics.</p>"
         "<p><b>Remember:</b> the pie is Edmans, shareholder welfare is Hart and Zingales.</p>",
)

statisk(
    "stk-k11", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Lecture 4 uses employees as the first example of stakeholders and shows a field experiment on job applicants and corporate social responsibility.",
        "Applicants bid a wage for the same job. One group saw information about the firm's social responsibility (the CSR treatment group) and the control group did not.",
        "<p>Recall which group had the higher mean wage bid, then turn that into what applicants accept.</p>",
    ),
    q="<p>The field experiment in lecture 4 shows that applicants to a socially responsible firm are willing to:</p>",
    alternativer=[
        R("Be paid less for the same job"),
        F("Demand a higher wage for the same job", "This turns the finding around. The mean bid was higher in the control group."),
        F("Bid the same wage as the control group", "The lecture says the two distributions are statistically different."),
        F("Accept the job without a wage bid", "The experiment compares wage bids in both groups, so every applicant made one."),
    ],
    kort="<p><b>Be paid less for the same job.</b> The mean wage bid was significantly higher in the control group than in the CSR treatment group.</p>",
    full="<p>In the field experiment in lecture 4, the distributions of wage bids in the control group and the CSR treatment group are statistically different. The mean bid was significantly higher in the control group. The lecture's conclusion is that applicants are willing to be paid less to take the same job in a socially responsible firm. Serving a social cause can therefore lower a cost that shareholders bear. The usual mistake is to turn the direction around.</p>"
         "<p><b>Remember:</b> CSR treatment gives lower wage bids.</p>",
)

statisk(
    "stk-k12", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "Lecture 4 uses supply chains as the second stakeholder example and shows a study of US imports from foreign suppliers.",
        "The study follows the relative number of containers US firms receive from a foreign supplier before and after an environmental or social (E&amp;S) incident at that supplier.",
        "<p>Decide the direction first, then the size.</p>",
    ),
    q="<p>Bisetti et al. (2024) find that after E&amp;S incidents at foreign suppliers, US firms:</p>",
    alternativer=[
        R("Cut their imports by around 30%"),
        F("Raised their imports by around 30%", "The size is right but the direction is turned around."),
        F("Kept their imports unchanged", "The lecture shows a clear change in containers received after the incidents."),
        F("Stopped all imports from them", "The change is partial. The lecture gives a share, not a full stop."),
    ],
    kort="<p><b>Cut their imports by around 30%.</b> Customers react to E&amp;S incidents at suppliers by buying less from them.</p>",
    full="<p>Bisetti et al. (2024) measure the relative number of containers received from a foreign supplier. After E&amp;S incidents happened to foreign suppliers, US firms cut their imports by around 30%. The lecture uses this to show that problems travel along the supply chain. Other examples in the same part: Nestlé stopped buying Brazilian soybeans from Cargill because they could not be traced and when a firm's exposure to heat increases, its customers' operating income also drops.</p>"
         "<p><b>Remember:</b> E&amp;S incident at a supplier: US imports down about 30%.</p>",
)

janei(
    "stk-j01", tema="stakeholder",
    q="<p>Did about 200 CEOs sign the Business Roundtable statement that a corporation should serve all its stakeholders?</p>",
    ja=True,
    felle="<p>The lecture slide on the Business Roundtable says \"ca. 200 signatories\" and the statement redefined the purpose of a corporation as serving all stakeholders.</p>",
    kort="<p><b>Yes.</b> The lecture gives about 200 signatories, among them the CEOs of Apple, Amazon, General Motors and BlackRock.</p>",
    full="<p>The Business Roundtable is a group of chief executives of large US companies. Around 200 of them signed the statement that the purpose of a corporation is to serve all its stakeholders: customers, employees, suppliers, communities and shareholders. The signatories argued in terms of long-term value. Jamie Dimon said investing in workers and communities is the only way to be successful over the long term. Critics pointed to hypocrisy and to weaker accountability.</p>"
         "<p><b>Remember:</b> Business Roundtable: about 200 CEOs, purpose is to serve all stakeholders.</p>",
    hjelp=hjelp3(
        "The Business Roundtable statement opens lecture 4 as the example of the new view on the purpose of business.",
        "Check two things in the question: who signed and roughly how many and what the statement said about the purpose of a corporation.",
        "<p>Compare both parts of the question with the lecture slide on the Business Roundtable.</p>",
    ),
)

janei(
    "stk-j02", tema="stakeholder",
    q="<p>Does Friedman's shareholder view allow managers to break the law in order to raise profits?</p>",
    ja=False,
    felle="<p>Friedman's rule has a limit. Managers should make as much money as possible while conforming to the basic rules of the society.</p>",
    kort="<p><b>No.</b> Friedman's managers make money \"while conforming to the basic rules of the society\", both law and ethical custom.</p>",
    full="<p>Friedman (1970) says the social responsibility of business is to increase its profits. That is not the same as profit at any price. As Hart and Zingales quote him, managers should make as much money as possible while conforming to the basic rules of the society, both those embodied in law and those embodied in ethical custom. A claim that the shareholder view permits illegal conduct is therefore false.</p>"
         "<p><b>Remember:</b> Friedman: profit within law and ethical custom.</p>",
    hjelp=hjelp3(
        "The question tests what Friedman's shareholder view actually says about the limits on profit seeking.",
        "Friedman's sentence has two parts: the goal managers should pursue and the rules of society they must conform to while pursuing it.",
        "<p>Recall the second half of Friedman's sentence and check the question against it.</p>",
    ),
)

janei(
    "stk-j03", tema="stakeholder",
    q="<p>Do Hart and Zingales (2017) equate shareholder welfare with the market value of the firm?</p>",
    ja=False,
    felle="<p>This is the step they reject. Their title sets shareholder welfare against market value.</p>",
    kort="<p><b>No.</b> They argue that companies should maximise shareholder welfare, not market value, because shareholders care about other things than money.</p>",
    full="<p>Hart and Zingales (2017) keep Friedman's premise that the firm should serve its shareholders. They reject the step from shareholder welfare to market value. Shareholders care about other things than money and social implications are often non-separable from the business decision. A firm that only maximises market value can therefore act against what its own shareholders want. The firm should consider shareholders' preferences when it makes decisions.</p>"
         "<p><b>Remember:</b> shareholder welfare is wider than market value.</p>",
    hjelp=hjelp3(
        "The question is about how Hart and Zingales relate two possible objectives for the firm.",
        "Their starting point: shareholders care about other things than money and social implications are often non-separable from the business decision.",
        "<p>Recall the title of their paper and see how it treats the two objectives.</p>",
    ),
)

janei(
    "stk-j04", tema="stakeholder",
    q="<p>Did Nestlé stop buying Brazilian soybeans from Cargill because they could not be traced to specific plantations?</p>",
    ja=True,
    felle="<p>The lecture says a review could not trace the oilseeds back to specific plantations, which raised concerns that they came from converted land.</p>",
    kort="<p><b>Yes.</b> A review could not trace the soybeans to specific plantations, so they might have been produced on converted land.</p>",
    full="<p>Nestlé aims to eliminate deforestation from its supply chain. It stopped buying Brazilian-produced soybeans from the trading firm Cargill after a review could not trace the oilseeds back to specific plantations. That raised concerns that they were produced on converted land. The lecture uses the case to show that a firm's responsibility to stakeholders reaches into its supply chain and it points to the EU Corporate Sustainability Due Diligence Directive.</p>"
         "<p><b>Remember:</b> Nestlé and Cargill: no traceability, no purchase.</p>",
    hjelp=hjelp3(
        "The question is about the supply chain example in lecture 4, where one large food company changed supplier.",
        "Nestlé aims to eliminate deforestation from its supply chain. Check what the review of the soybeans found.",
        "<p>Recall who stopped buying from whom and the reason the lecture gives.</p>",
    ),
)

janei(
    "stk-j05", tema="stakeholder",
    q="<p>Does the pie-splitting mentality hold that companies can deliver both purpose and profit?</p>",
    ja=False,
    felle="<p>The two mentalities are swapped here. Delivering both purpose and profit is the message of the other one.</p>",
    kort="<p><b>No.</b> That is the pie-growing mentality. Pie-splitting treats value as fixed, so one group's gain is another group's loss.</p>",
    full="<p>Edmans (2020) contrasts two mentalities. With a pie-splitting mentality, value is treated as fixed: whatever stakeholders gain, shareholders lose. With a pie-growing mentality, companies can deliver both purpose and profit, because serving society can make the whole pie larger. The question takes the message of pie-growing and puts it on pie-splitting.</p>"
         "<p><b>Remember:</b> splitting means a fixed pie. Growing means both purpose and profit.</p>",
    hjelp=hjelp3(
        "Edmans describes two mentalities about the value a company creates. The question names one of them.",
        "One mentality treats the value to be shared as fixed. The other says the total can become larger.",
        "<p>Decide which mentality the statement in the question belongs to, then check the name.</p>",
    ),
)

# ============================================================ GOVERNANCE (forelesning 5)

statisk(
    "gov-k01", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The principal-agent problem in lecture 5 has two roles. The question asks who typically holds one of them in a corporation.",
        "The principal delegates authority to another party, the agent, to act on his or her behalf.",
        "<p>Ask who delegates and who receives the authority in a corporation.</p>",
    ),
    q="<p>In the principal-agent problem within a corporation, the principals are typically the:</p>",
    alternativer=[
        R("Owners"),
        F("Managers", "Managers receive authority and act on behalf of someone else. That is the other role."),
        F("Regulators", "Regulators set rules from outside. They are not a party to the delegation in the lecture."),
        F("Auditors", "Auditors check the accounts. They do not delegate authority to the firm's management."),
    ],
    kort="<p><b>Owners.</b> The lecture defines agency costs as costs that principals, typically the owners, incur to control their agents, the managers.</p>",
    full="<p>Corporate governance issues arise from the separation of ownership and control. The principal delegates authority to the agent to act on his or her behalf. In a corporation the principals are typically the owners (the shareholders or investors) and the agents are the managers. The problem arises because the agent has superior information, chooses behaviour after the contract is set and cannot be monitored costlessly.</p>"
         "<p><b>Remember:</b> principal = owner who delegates, agent = manager who acts.</p>",
)

statisk(
    "gov-k02", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Agency costs are a core term in lecture 5. The question asks for the lecture's definition.",
        "The term builds on the principal-agent relationship: one party delegates authority and the other may have different interests.",
        "<p>Ask who pays the cost and what they are trying to achieve with it.</p>",
    ),
    q="<p>Agency costs are the costs that principals incur in order to:</p>",
    alternativer=[
        R("Ensure agents act in the principals' interests"),
        F("Compensate stakeholders for negative externalities", "That describes internalising an externality, a topic from lecture 3."),
        F("Comply with sustainability reporting rules", "Reporting costs belong to lecture 7. They are not the definition of agency costs."),
        F("Insure the firm against climate risk", "Insurance against climate risk is a topic from lecture 12 and has nothing to do with delegation."),
    ],
    kort="<p><b>Ensure agents act in the principals' interests.</b> The owners pay to make managers' financial decisions consistent with the owners' interests.</p>",
    full="<p>Agency costs are the costs that principals (typically the owners) have to incur in order to ensure that their agents (the managers) make financial decisions consistent with their best interests. They exist because the agent often has superior information, can choose behaviour after the contract is set and cannot be monitored efficiently or costlessly. Corporate governance is the system of controls, regulations and incentives designed to minimise these costs.</p>"
         "<p><b>Remember:</b> agency costs = what owners pay to keep managers aligned.</p>",
)

statisk(
    "gov-k03", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 opens with the reason corporate governance exists at all.",
        "In a corporation the people who own the firm and the people who run it from day to day are often not the same.",
        "<p>Name the two things that are held by different people in a corporation.</p>",
    ),
    q="<p>Corporate governance issues arise from the separation of:</p>",
    alternativer=[
        R("Ownership and control"),
        F("Debt and equity", "The mix of debt and equity is capital structure. It is not where the lecture places the source of governance issues."),
        F("Purpose and profit", "Purpose and profit is the pair from Edmans in lecture 4."),
        F("Voice and exit", "Voice and exit are the two forms of direct action by shareholders, a response to the problem."),
    ],
    kort="<p><b>Ownership and control.</b> Owners delegate the running of the firm to managers, which creates the principal-agent problem.</p>",
    full="<p>The lecture states that corporate governance issues arise from the separation of ownership and control, also called the principal-agent problem. The owners hold the shares, but the managers control the firm from day to day. The role of the corporate governance system is to mitigate the conflict of interest that results from this separation without unduly burdening managers with the risk of the firm. Voice and exit are tools owners use.</p>"
         "<p><b>Remember:</b> separation of ownership and control is the root of governance.</p>",
)

statisk(
    "gov-k04", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 splits the principal-agent problem into adverse selection and moral hazard. The test that separates them is timing.",
        "Adverse selection occurs when asymmetric information is exploited: individuals take part in the activities that benefit them the most at the expense of others.",
        "<p>Place the two problems on a timeline around the transaction.</p>",
    ),
    q="<p>Adverse selection differs from moral hazard in that adverse selection occurs:</p>",
    alternativer=[
        R("Before the transaction"),
        F("After the transaction", "This is the timing of the other problem, where behaviour changes once others bear the risk."),
        F("When information is symmetric", "Both problems need asymmetric information. With symmetric information neither arises."),
        F("When monitoring is costless", "Agency problems arise because monitoring is not costless."),
    ],
    kort="<p><b>Before the transaction.</b> Those most likely to produce bad outcomes are the keenest to take part, as with borrowers seeking loans.</p>",
    full="<p>Adverse selection occurs before the transaction: asymmetric information is exploited and those who benefit most at the expense of others are the keenest to take part. The lecture's example is that the borrowers most likely to produce adverse outcomes are the ones most likely to seek loans. Moral hazard occurs after the transaction: individuals alter their behaviour when their risk-taking is borne by others. Examples are debt overhang and asset substitution.</p>"
         "<p><b>Remember:</b> adverse selection before, moral hazard after.</p>",
)

statisk(
    "gov-k05", tema="governance", type="fakta",
    hjelp=hjelp3(
        "The lemons problem is the lecture's classic illustration of adverse selection. The question asks for its author.",
        "In the lemons problem, buyers who cannot tell good used cars from bad ones pay only an average price, so owners of good cars withdraw.",
        "<p>Match each name to its idea: used cars, efficient markets, profits and adaptive markets.</p>",
    ),
    q="<p>The lemons problem is associated with:</p>",
    alternativer=[
        R("Akerlof (1970)"),
        F("Fama (1970)", "Fama (1970) is the efficient markets hypothesis."),
        F("Friedman (1970)", "Friedman (1970) is the article on the social responsibility of business."),
        F("Lo (2017)", "Lo (2017) is the adaptive markets hypothesis."),
    ],
    kort="<p><b>Akerlof (1970).</b> The lecture slide is titled \"Adverse selection: the lemon problem (Akerlof, 1970)\".</p>",
    full="<p>Akerlof (1970) described the lemons problem, the lecture's example of adverse selection. Buyers cannot tell good used cars from bad ones (lemons), so they pay an average price. Owners of good cars then withdraw and the market is left with the bad ones. Three well-known texts in this course are from 1970: Akerlof on lemons, Fama on efficient markets and Friedman on the responsibility of business. Lo (2017) is the adaptive markets hypothesis.</p>"
         "<p><b>Remember:</b> lemons = Akerlof = adverse selection.</p>",
)

statisk(
    "gov-k06", tema="governance", type="begrep",
    hjelp=hjelp3(
        "The question asks you to place an example under moral hazard, one of the two parts of the principal-agent problem in lecture 5.",
        "Moral hazard arises after the transaction: individuals alter their behaviour when their risk-taking is borne by others.",
        "<p>For each alternative, ask whether it describes changed behaviour after a contract is in place.</p>",
    ),
    q="<p>Which of these is an example of moral hazard?</p>",
    alternativer=[
        R("Asset substitution"),
        F("The lemons problem", "The lemons problem is the lecture's example of the problem that arises before the transaction."),
        F("Jawboning", "Jawboning is engagement with companies, a form of shareholder voice."),
        F("Herding", "Herding is a behavioural bias of investors that helps maintain the status quo."),
    ],
    kort="<p><b>Asset substitution.</b> After borrowing, shareholders switch to riskier assets because creditors bear the downside.</p>",
    full="<p>The lecture gives two examples of moral hazard: debt overhang and asset substitution. In asset substitution, shareholders of a levered firm switch to riskier assets after the loan is in place. They keep the upside and creditors bear the downside. That is behaviour altered after the transaction because others bear the risk. The lemons problem is adverse selection, jawboning is voice and herding is a behavioural bias of investors.</p>"
         "<p><b>Remember:</b> moral hazard examples: debt overhang and asset substitution.</p>",
)

statisk(
    "gov-k07", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 lists two forms of direct action by shareholders. The term in the question is the nickname for one activity under one of them.",
        "Voice has two parts in the lecture: voting in shareholder annual meetings and one more activity. Exit is the other form of direct action.",
        "<p>Recall which activity the lecture puts the nickname next to.</p>",
    ),
    q="<p>In lecture 5, \"jawboning\" refers to shareholders:</p>",
    alternativer=[
        R("Engaging with companies"),
        F("Selling their shares", "Selling the shares is exit, the other form of direct action."),
        F("Lobbying against new regulation", "Lobbying is something incumbent companies do to maintain the status quo."),
        F("Chasing past returns", "Chasing returns is a behavioural bias of investors, not a governance mechanism."),
    ],
    kort="<p><b>Engaging with companies.</b> The lecture lists engagement (\"jawboning\") with companies under voice, next to voting at annual meetings.</p>",
    full="<p>Shareholders have two forms of direct action. Voice means voting in shareholder annual meetings and engagement with companies, which the lecture calls jawboning: talking to management to change its course. Exit means selling the shares, which pushes down the stock price and hurts the manager. Lobbying by incumbent companies and chasing returns are forces that maintain the status quo in finance as usual. They are not tools for shareholders.</p>"
         "<p><b>Remember:</b> voice = voting and jawboning (engagement). Exit = selling.</p>",
)

statisk(
    "gov-k08", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 lists voice and exit as direct action by shareholders. The question asks what exit is.",
        "Exit works through the stock price: it hurts the manager ex post and the threat of it induces the manager to maximise value ex ante.",
        "<p>Sort the four actions into the two forms of direct action.</p>",
    ),
    q="<p>As a governance mechanism, exit means that shareholders:</p>",
    alternativer=[
        R("Sell their shares"),
        F("Vote at the annual meeting", "Voting at the annual meeting is one of the two parts of voice."),
        F("Engage with the company", "Engagement with the company is the other part of voice."),
        F("Propose shareholder resolutions", "The right to propose resolutions is a shareholder right and a way of using voice."),
    ],
    kort="<p><b>Sell their shares.</b> Selling pushes down the stock price and hurts the manager, so the threat of it disciplines him in advance.</p>",
    full="<p>Exit means that shareholders sell their shares. If the manager destroys value, the selling pushes down the stock price and hurts the manager ex post. Ex ante, the threat of exit induces the manager to maximise value. Voice is the other form of direct action: voting in annual meetings and engagement with companies. The usual mistake is to think exit has no effect because the shareholder leaves. It works through the price.</p>"
         "<p><b>Remember:</b> exit = sell, voice = vote and engage.</p>",
)

statisk(
    "gov-k09", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 sorts corporate governance practices into groups: board monitoring, compensation policies, shareholder rights, corporate culture and transparency and accountability.",
        "Board monitoring covers board leadership, board independence, board diversity and board committees (remuneration, audit and nominating).",
        "<p>Place each alternative in its group and pick the one about the board itself.</p>",
    ),
    q="<p>Which of these belongs to board monitoring among the corporate governance practices?</p>",
    alternativer=[
        R("Separating the CEO and chair roles"),
        F("Stock and option based executive pay", "This belongs to compensation policies."),
        F("Avoiding dual-class shares", "This belongs to shareholder rights."),
        F("A whistleblowing procedure", "This belongs to corporate culture, next to compliance and ethics policies."),
    ],
    kort="<p><b>Separating the CEO and chair roles.</b> Board leadership (CEO not chair, otherwise a lead independent director) is part of board monitoring.</p>",
    full="<p>The lecture lists five groups of governance practices. Board monitoring: board leadership (CEO not chair, otherwise a lead independent director), board independence, board diversity and board committees. Compensation policies: stock and option based executive compensation. Shareholder rights: avoid dual-class shares and the right to propose resolutions. Corporate culture: compliance and ethics policies, anti-bribery and corruption policies and a whistleblowing procedure. Transparency and accountability is covered in lecture 7.</p>"
         "<p><b>Remember:</b> CEO not chair is board monitoring.</p>",
)

statisk(
    "gov-k10", tema="governance", type="fakta",
    hjelp=hjelp3(
        "Finance as usual rests on the efficient markets hypothesis. The question asks for its core claim about stock prices.",
        "Lecture 5 sets Fama against Lo. Under Fama's hypothesis the stock price is an indicator for asset selection and investor performance.",
        "<p>Separate what belongs to Fama's hypothesis from what belongs to Lo's.</p>",
    ),
    q="<p>According to the efficient markets hypothesis (Fama, 1970), stock prices:</p>",
    alternativer=[
        R("Incorporate all relevant information"),
        F("Depend on how investors adapt over time", "This describes the adaptive markets hypothesis of Lo (2017)."),
        F("Reflect only short-term sentiment", "Under the hypothesis, prices on average reflect the long-term fundamental value of the firm."),
        F("Leave new risks unpriced", "That new risks may not be fully priced is what Lo's hypothesis can explain."),
    ],
    kort="<p><b>Incorporate all relevant information.</b> Prices on average reflect the long-term fundamental value of the firm.</p>",
    full="<p>The efficient markets hypothesis (Fama, 1970) says that stock prices incorporate all relevant information and on average reflect the long-term fundamental value of the firm. The stock price is then an indicator for asset selection and investor performance. The adaptive markets hypothesis (Lo, 2017) says that the degree of market efficiency depends on individuals adapting to a changing environment. With few groups of participants or a new risk, the market is less efficient.</p>"
         "<p><b>Remember:</b> Fama: all relevant information is in the price. Lo: efficiency varies.</p>",
)

statisk(
    "gov-k11", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 is sceptical about linking executive pay to climate and ESG targets and lists three concerns.",
        "The concerns are about the kind of targets used, vague discretionary measures of progress and a lack of transparency.",
        "<p>Ask which kind of target the lecture says is used too much and which kind is used too little.</p>",
    ),
    q="<p>One criticism of ESG-linked executive pay is that the targets concentrate on:</p>",
    alternativer=[
        R("Tactical, short-term targets"),
        F("Strategic, long-term goals", "These are the goals the lecture says the targets should aim at but often do not."),
        F("Emissions reductions", "Emissions reductions are the lecture's example of the strategic goal that gets too little weight."),
        F("Transparent, quantitative measures", "The lecture criticises the opposite: vague discretionary measures and a lack of transparency."),
    ],
    kort="<p><b>Tactical, short-term targets.</b> Examples are operational efficiency targets, used instead of strategic long-term goals.</p>",
    full="<p>The lecture lists three concerns about linking executive compensation to climate performance. First, concentration on tactical, short-term targets such as operational efficiency, not on more strategic, long-term goals such as emissions reductions. Second, reliance on vaguer discretionary measures of progress such as \"improving sustainability\". Third, a lack of transparency. The lecture also notes that the correlation between ESG pay and ESG performance is weak and not causal.</p>"
         "<p><b>Remember:</b> ESG pay concerns: short-term targets, vague measures and low transparency.</p>",
)

statisk(
    "gov-k12", tema="governance", type="begrep",
    hjelp=hjelp3(
        "Lecture 5 lists governance challenges for each model in the typology: finance as usual, the refined shareholder model (SF 1.0) and the stakeholder model (SF 2.0).",
        "Finance as usual has three challenges: business ethics, public policy and contractual issues. The two sustainable models have their own lists.",
        "<p>Place each alternative under its model and pick the one on the SF 2.0 slide.</p>",
    ),
    q="<p>Which challenge does lecture 5 list for the stakeholder model (SF 2.0)?</p>",
    alternativer=[
        R("Balancing the interests of all stakeholders"),
        F("A narrow focus on shareholder value", "This is the business ethics challenge of finance as usual."),
        F("Externalities missing from public policy", "This is the public policy challenge of finance as usual."),
        F("Contracts that cannot cover all circumstances", "This is the contractual challenge of finance as usual."),
    ],
    kort="<p><b>Balancing the interests of all stakeholders.</b> The SF 2.0 slide also lists increased subjectivity and how to measure integrated value.</p>",
    full="<p>For the stakeholder model (SF 2.0) the lecture lists three challenges: how to balance the interests of all stakeholders, increased subjectivity with the potential to increase agency costs and how to measure integrated value. Finance as usual has three others: a narrow focus on shareholder value (business ethics), externalities not fully incorporated in public policy and contracts that cannot cover all circumstances. The refined shareholder model (SF 1.0) leaves managers unaccountable because several objectives are hard to measure and control.</p>"
         "<p><b>Remember:</b> SF 2.0: balance interests, more subjectivity and measuring integrated value.</p>",
)

janei(
    "gov-j01", tema="governance",
    q="<p>Does lecture 5 say the refined shareholder model (SF 1.0) makes managers easier to hold accountable?</p>",
    ja=False,
    felle="<p>The direction is turned around. The lecture's first challenge for SF 1.0 is about what several objectives do to accountability.</p>",
    kort="<p><b>No.</b> SF 1.0 leaves managers unaccountable, because optimising several objectives at once is difficult to measure and control.</p>",
    full="<p>The lecture lists three challenges for the refined shareholder model (SF 1.0). It leaves managers unaccountable, as simultaneously optimising several objectives is difficult to measure and control. It fails to resolve many conflicts of interest between shareholders and different stakeholders. It raises the question of how to measure social and environmental value. The same worry returns for SF 2.0 as increased subjectivity with the potential to increase agency costs.</p>"
         "<p><b>Remember:</b> more objectives make managers harder to hold to account.</p>",
    hjelp=hjelp3(
        "The question is about the governance challenges of the refined shareholder model (SF 1.0) in lecture 5.",
        "SF 1.0 maximises financial value subject to social and environmental constraints, so managers answer to more than one objective.",
        "<p>Ask whether one objective or several objectives is easier to measure and control.</p>",
    ),
)

janei(
    "gov-j02", tema="governance",
    q="<p>Does the threat of exit induce the manager to maximise value ex ante?</p>",
    ja=True,
    felle="<p>Exit works through the stock price. The manager knows that destroying value would trigger selling, so the threat disciplines him in advance.</p>",
    kort="<p><b>Yes.</b> Selling hurts the manager ex post through a lower stock price, so the threat of it induces value maximisation ex ante.</p>",
    full="<p>Exit is one of two forms of direct action by shareholders. If the manager destroys value, shareholders can sell their shares. That pushes down the stock price and hurts the manager ex post. Because the manager knows this, the threat of exit induces him to maximise value ex ante. Exit therefore disciplines even when nobody sells. Voice, the other form, is voting and engagement.</p>"
         "<p><b>Remember:</b> exit hurts ex post and disciplines ex ante.</p>",
    hjelp=hjelp3(
        "The question is about exit, one of the two forms of direct action by shareholders in lecture 5.",
        "If the manager destroys value, shareholders can sell their shares, which pushes down the stock price and hurts the manager.",
        "<p>Ask what a manager who expects this reaction will do before it happens.</p>",
    ),
)

janei(
    "gov-j03", tema="governance",
    q="<p>Does lecture 5 present the correlation between ESG pay and ESG performance as causal?</p>",
    ja=False,
    felle="<p>The slide says the opposite in plain words: the correlation is weak and not causal.</p>",
    kort="<p><b>No.</b> The lecture notes a weak correlation between ESG pay and ESG performance and adds \"not causal\".</p>",
    full="<p>The lecture shows data on linking executive compensation to climate performance and concludes: weak correlation between ESG pay and ESG performance, not causal. Firms that tie pay to ESG targets do not perform much better on ESG and the link that exists does not show that the pay caused the performance. The lecture adds three concerns: short-term tactical targets, vague discretionary measures and a lack of transparency.</p>"
         "<p><b>Remember:</b> ESG pay and ESG performance: weak correlation, not causal.</p>",
    hjelp=hjelp3(
        "The question is about the evidence on linking executive pay to ESG targets in lecture 5.",
        "A correlation says that two things move together. Whether one causes the other is a separate claim.",
        "<p>Recall the one-line conclusion on the slide with the ESG pay data.</p>",
    ),
)

janei(
    "gov-j04", tema="governance",
    q="<p>Did Starbucks move sustainability from its short-term annual bonus to executives' long-term equity awards?</p>",
    ja=True,
    felle="<p>The lecture says Starbucks removed sustainability from the annual bonus and made it a three-year modifier of performance-based equity awards.</p>",
    kort="<p><b>Yes.</b> Sustainability became a three-year modifier of performance-based equity awards, shifting the incentive from short-term to long-term pay.</p>",
    full="<p>Starbucks removed sustainability from its short-term annual bonus and introduced it as a three-year modifier of executives' performance-based equity awards. Sustainability incentives thereby shifted from short-term to long-term compensation. This answers the criticism that ESG targets concentrate on tactical, short-term goals and it fits the guideline from Schoenmaker and Schramade about lengthening executives' horizons.</p>"
         "<p><b>Remember:</b> Starbucks: sustainability out of the annual bonus and into three-year equity awards.</p>",
    hjelp=hjelp3(
        "The Starbucks case in lecture 5 is about where sustainability sits in executive compensation.",
        "Executive pay has a short-term part (the annual bonus) and a long-term part (performance-based equity awards).",
        "<p>Recall which part sustainability left and which part it entered.</p>",
    ),
)

janei(
    "gov-j05", tema="governance",
    q="<p>Can defining the firm's objective as stakeholder value maximisation increase agency costs?</p>",
    ja=True,
    felle="<p>The lecture's summary says it can, because a broader objective adds subjectivity and room for manipulation.</p>",
    kort="<p><b>Yes.</b> A stakeholder value objective increases subjectivity and room for manipulation, such as moral hazard and greenwashing.</p>",
    full="<p>The lecture sums up in three steps. Focusing on stakeholder value can help firms create shareholder value, for example when firms internalise externalities ex ante. Defining the objective of the firm as stakeholder value maximisation can increase agency costs, by increasing subjectivity and room for manipulation (moral hazard, greenwashing). The transition therefore requires careful rethinking of corporate governance practices to ensure shareholder protection.</p>"
         "<p><b>Remember:</b> stakeholder focus can create value, but stakeholder value as the objective can raise agency costs.</p>",
    hjelp=hjelp3(
        "The question is about the summary slide of lecture 5 and what a broader objective does to accountability.",
        "Agency costs depend on how easily owners can check what managers do. A broader objective is more subjective.",
        "<p>Ask whether managers become easier or harder to hold to account when the objective is broad.</p>",
    ),
)

# ============================================================ FORRETNINGSMODELL (forelesning 6)

statisk(
    "bm-k01", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Lecture 6 starts with a one-sentence definition of a business model from Osterwalder and Pigneur.",
        "The definition says a business model describes the rationale of how an organization does three things with value.",
        "<p>Look for the alternative that is about value from start to finish, not about reporting, stakeholders or financing.</p>",
    ),
    q="<p>According to Osterwalder and Pigneur (2010), a business model describes how an organization:</p>",
    alternativer=[
        R("Creates, delivers and captures value"),
        F("Identifies, categorises and prioritises stakeholders", "These are the three steps of stakeholder analysis."),
        F("Reports on its material sustainability issues", "Reporting on material issues is materiality analysis and lecture 7."),
        F("Combines margin, turnover and leverage", "These are the three ratios in the DuPont formula."),
    ],
    kort="<p><b>Creates, delivers and captures value.</b> This is the lecture's quoted definition of a business model.</p>",
    full="<p>Osterwalder and Pigneur (2010) define it this way: a business model describes the rationale of how an organization creates, delivers and captures value. Johnson et al. (2008) add that a successful business model has three components: a customer value proposition, a profit formula and key resources and processes. Do not mix the definition with the steps of stakeholder analysis (identify, categorise and prioritise) or with the DuPont formula.</p>"
         "<p><b>Remember:</b> business model = create, deliver and capture value.</p>",
)

statisk(
    "bm-k02", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Lecture 6 has two lists that are easy to mix: the components of a successful business model and the elements a strategy must contain.",
        "Johnson et al. give a successful business model three components. Hambrick and Fredrickson list five elements of a strategy.",
        "<p>Sort each alternative into the business model list or the strategy list.</p>",
    ),
    q="<p>Which of these is a component of a successful business model in Johnson et al. (2008)?</p>",
    alternativer=[
        R("Profit formula"),
        F("Arenas", "Arenas is an element of strategy in Hambrick and Fredrickson (2001)."),
        F("Staging", "Staging is an element of strategy: the speed and sequence of moves."),
        F("Vehicles", "Vehicles is an element of strategy: how the company gets there."),
    ],
    kort="<p><b>Profit formula.</b> The three components are a customer value proposition, a profit formula and key resources and processes.</p>",
    full="<p>Johnson et al. (2008) say a successful business model has three components. The customer value proposition helps customers perform a job that alternative offerings do not address. The profit formula generates value for the company through revenue model, cost structure, margins and inventory turnover. Key resources and processes are people, products, facilities, equipment and brand. Arenas, vehicles, differentiators, staging and economic logic are what a strategy needs to contain (Hambrick and Fredrickson, 2001).</p>"
         "<p><b>Remember:</b> business model: value proposition, profit formula and key resources and processes.</p>",
)

statisk(
    "bm-k03", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Lecture 6 attaches a name to each step of the business model analysis. The question asks for the name behind competitive position.",
        "The sources of competitive advantage in the lecture are resources, knowledge, human capital and culture and networks or access.",
        "<p>Match each name to its topic: business model definition, intangibles, strategy and competitive position.</p>",
    ),
    q="<p>In lecture 6, the analysis of competitive position is associated with:</p>",
    alternativer=[
        R("Porter (1985)"),
        F("Osterwalder and Pigneur (2010)", "They give the definition of a business model."),
        F("Haskel and Westlake (2017)", "They list the four economic characteristics of intangibles."),
        F("Hambrick and Fredrickson (2001)", "They list what a strategy needs to contain."),
    ],
    kort="<p><b>Porter (1985).</b> The slide is titled \"Competitive position (Porter, 1985)\".</p>",
    full="<p>The lecture names Porter (1985) for competitive position, which asks whether the firm can keep its profits against rivals. The sources of competitive advantage are resources (natural resources, data), knowledge (technology, processes), human capital and culture and networks or access (regulation, switching costs, scale). Osterwalder and Pigneur define the business model, Haskel and Westlake describe intangibles and Hambrick and Fredrickson describe strategy.</p>"
         "<p><b>Remember:</b> competitive position = Porter (1985).</p>",
)

statisk(
    "bm-k04", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Lecture 6 separates intangible assets from intangible resources. The two sound alike but are treated differently in the accounts.",
        "The lecture's example of an intangible asset is goodwill. Its example of an intangible resource is human capital.",
        "<p>Ask where you would look for goodwill and whether you would find human capital in the same place.</p>",
    ),
    q="<p>Intangible assets differ from intangible resources in that intangible assets:</p>",
    alternativer=[
        R("Show up in the balance sheet"),
        F("Consist mainly of human capital", "Human capital is the lecture's example of the other category."),
        F("Are left out of the accounts", "This describes the other category."),
        F("Exist only in service sectors", "Intangibles matter in many sectors, for example healthcare and information technology."),
    ],
    kort="<p><b>Show up in the balance sheet.</b> Intangible assets such as goodwill are recorded. Intangible resources such as human capital are not.</p>",
    full="<p>The lecture's distinction: intangible assets (for example goodwill) show up in the balance sheet and intangible resources (for example human capital) do not. Goodwill is the price paid in an acquisition in excess of the book value of assets and it is not necessarily a good reflection of the value of the intangible resources. Much of what sustainability changes, such as employee motivation, lies in the intangible resources and is missing from the accounts.</p>"
         "<p><b>Remember:</b> assets on the balance sheet, resources off it.</p>",
)

statisk(
    "bm-k05", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Goodwill is the lecture's example of an intangible asset. The question asks how it arises.",
        "Goodwill appears in the balance sheet of a buyer after it has taken over another company.",
        "<p>Ask which two amounts are compared when one company buys another.</p>",
    ),
    q="<p>Goodwill is best described as the:</p>",
    alternativer=[
        R("Acquisition price above the book value of assets"),
        F("Value of the firm's human capital", "Human capital is an intangible resource and is not in the balance sheet."),
        F("Book value of the acquired assets", "Book value is what goodwill is measured against. It is not goodwill itself."),
        F("Sunk cost of building intangibles", "Sunk cost is one of the four characteristics of intangibles in Haskel and Westlake."),
    ],
    kort="<p><b>Acquisition price above the book value of assets.</b> It arises only when one company buys another.</p>",
    full="<p>Goodwill is the price paid in an acquisition in excess of the book value of assets. It is an intangible asset, so it shows up in the balance sheet of the buyer. The lecture warns that goodwill is not necessarily a good reflection of the value of the intangible resources, such as human capital. It is also not the same as the gap between a listed firm's market value and book value, which exists without any acquisition.</p>"
         "<p><b>Remember:</b> goodwill = price paid in an acquisition minus book value of assets.</p>",
)

statisk(
    "bm-k06", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Haskel and Westlake list four economic characteristics of intangibles. The question asks you to recognise one.",
        "Intangibles such as knowledge and processes are hard to sell on once the money is spent, can be used again and again and can benefit other firms.",
        "<p>Test each alternative against these properties and drop the ones that contradict them.</p>",
    ),
    q="<p>Which of these is an economic characteristic of intangibles in Haskel and Westlake (2017)?</p>",
    alternativer=[
        R("They generate spillovers"),
        F("They are easy to resell", "The list says the opposite: intangibles represent a sunk cost."),
        F("They are rarely scalable", "The list says intangibles are often scalable."),
        F("They work independently of each other", "The list says intangibles tend to have synergies with each other."),
    ],
    kort="<p><b>They generate spillovers.</b> The four are: a sunk cost, spillovers, often scalable and synergies with each other.</p>",
    full="<p>Haskel and Westlake (2017) give four economic characteristics of intangibles. They represent a sunk cost, so the money is hard to recover. They generate spillovers, so other firms can benefit. They are often scalable, so they can be used again and again. They tend to have synergies with each other. The three wrong alternatives each turn one of the other characteristics around.</p>"
         "<p><b>Remember:</b> intangibles: sunk, spillovers, scalable and synergies.</p>",
)

statisk(
    "bm-k07", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Hambrick and Fredrickson list five elements a strategy needs to contain. Each element answers one question.",
        "The five elements are arenas, vehicles, differentiators, staging and economic logic.",
        "<p>Match each question in the alternatives to its element.</p>",
    ),
    q="<p>In Hambrick and Fredrickson's (2001) strategy framework, \"arenas\" answers:</p>",
    alternativer=[
        R("In which markets the company will be active"),
        F("How the company will get there", "This is the question for vehicles."),
        F("What the speed and sequence of moves are", "This is the question for staging."),
        F("How returns will be obtained", "This is the question for economic logic."),
    ],
    kort="<p><b>In which markets the company will be active.</b> Arenas is the where of the strategy.</p>",
    full="<p>Hambrick and Fredrickson (2001) say a strategy needs five elements. Arenas: in which markets is the company going to be active? Vehicles: how is it going to get there? Differentiators: how can the company win in the marketplace? Staging: what will be the speed and sequence of moves? Economic logic: how will returns be obtained? ESG megatrends can change the answer to each of them.</p>"
         "<p><b>Remember:</b> arenas = where, vehicles = how, staging = when, economic logic = how returns come.</p>",
)

statisk(
    "bm-k08", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The DuPont formula in lecture 6 splits return on equity (ROE) into three ratios. The question asks for the name of one of them.",
        "ROE = (net profit / sales) × (sales / assets) × (assets / equity).",
        "<p>Ask what it means for a firm to have many assets for each unit of equity.</p>",
    ),
    q="<p>In the DuPont formula, assets divided by equity is the:</p>",
    alternativer=[
        R("Financial leverage"),
        F("Net profit margin", "This ratio is net profit divided by sales."),
        F("Gross margin", "Gross margin is a profit measure relative to sales and is not one of the three DuPont ratios."),
        F("Return on equity", "This is the result of the whole formula: net profit divided by equity."),
    ],
    kort="<p><b>Financial leverage.</b> For Oatly in 2022 it is 1.2/0.8 = 1.5.</p>",
    full="<p>The DuPont formula writes ROE as net profit / sales × sales / assets × assets / equity. The first ratio is the net profit margin. The last ratio, assets divided by equity, is financial leverage: how many assets the firm holds for each unit of equity. For Oatly in 2022 the lecture gives −0.4/0.7 × 0.7/1.2 × 1.2/0.8 = −50%, with a net profit margin of −57% and financial leverage of 1.5.</p>"
         "<p><b>Remember:</b> assets / equity = financial leverage.</p>",
)

statisk(
    "bm-k09", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "Lecture 6 quotes two definitions of materiality, one from SASB and one from GRI. The question asks who SASB's definition is written for.",
        "SASB's approach is based on a traditional, financially oriented definition of materiality that is well accepted globally.",
        "<p>Ask whose decisions a financially oriented definition is meant to support.</p>",
    ),
    q="<p>SASB defines material information as information reasonably likely to be important to:</p>",
    alternativer=[
        R("Investors"),
        F("Society at large", "Society at large is part of the GRI definition, the broader one."),
        F("Regulators", "Neither definition in the lecture is written from the regulator's point of view."),
        F("Employees", "Employees are stakeholders and they belong under the broader GRI definition."),
    ],
    kort="<p><b>Investors.</b> SASB: information \"reasonably likely to be important to investors in making investment decisions\".</p>",
    full="<p>SASB's approach to materiality is based on a traditional, financially oriented definition: information that is reasonably likely to be important to investors in making investment decisions. This is financial materiality. GRI's definition is broader: topics that affect an organization's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. This is impact materiality. Using both lenses is double materiality.</p>"
         "<p><b>Remember:</b> SASB = investors (financial). GRI = stakeholders and society (impact).</p>",
)

statisk(
    "bm-k10", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Lecture 6 quotes two definitions of materiality from two standard-setters. The question describes the broader one.",
        "One definition is financially oriented and written for investment decisions. The other covers economic, environmental and social value.",
        "<p>Match the broader definition to its standard-setter and drop the organisations that do not define materiality in the lecture.</p>",
    ),
    q="<p>Which body defines materiality by value for the organization, its stakeholders and society at large?</p>",
    alternativer=[
        R("GRI"),
        F("SASB", "SASB uses the financially oriented definition aimed at investment decisions."),
        F("OECD", "The OECD appears in lecture 5 with its Principles of Corporate Governance."),
        F("CESGA", "CESGA is the source of the lecture's overview of ESG megatrends."),
    ],
    kort="<p><b>GRI.</b> The Global Reporting Initiative's definition covers economic, environmental and social value for the organization, stakeholders and society.</p>",
    full="<p>The Global Reporting Initiative (GRI) defines material topics as those that have a direct or indirect impact on an organization's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. This is impact materiality. SASB uses the financially oriented definition: information important to investors. The lecture's conclusion after both quotes is double materiality.</p>"
         "<p><b>Remember:</b> GRI = impact materiality. SASB = financial materiality.</p>",
)

statisk(
    "bm-k11", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "Khan, Serafeim and Yoon is the lecture's study on why materiality matters for returns.",
        "The study separates sustainability issues that are material for a firm's industry from issues that are immaterial for it.",
        "<p>Ask which kind of issue the study links to outperformance.</p>",
    ),
    q="<p>Khan, Serafeim and Yoon (2016) find outperformance for firms that perform well on:</p>",
    alternativer=[
        R("Material sustainability issues"),
        F("Immaterial sustainability issues", "The study finds that performance on these issues does not matter for returns."),
        F("All sustainability issues alike", "The point of the study is that the two kinds of issues give different results."),
        F("Governance issues alone", "The split in the study is by materiality, not by E, S or G."),
    ],
    kort="<p><b>Material sustainability issues.</b> Performance on immaterial issues does not matter for returns.</p>",
    full="<p>Khan, Serafeim and Yoon (2016) find that firms performing well on material sustainability issues outperform, while performance on immaterial issues does not matter. The lesson is that \"good ESG pays\" is too broad: only the issues that are material for the firm's business are linked to outperformance. Materiality can also change over time, which Rogers and Serafeim describe as pathways to materiality.</p>"
         "<p><b>Remember:</b> material issues pay, immaterial issues do not.</p>",
)

statisk(
    "bm-k12", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "The impact step in lecture 6 scores a company's impact on three criteria. The question asks you to recognise one.",
        "The criteria ask how relevant the impact is to the value drivers, whether it is a deliberate choice and whether the company drives major change for the better.",
        "<p>Separate the impact criteria from terms that belong to intangibles, strategy and stakeholder analysis.</p>",
    ),
    q="<p>Which of these is one of the three impact criteria in lecture 6?</p>",
    alternativer=[
        R("Transformational"),
        F("Scalable", "Scalable is a characteristic of intangibles in Haskel and Westlake."),
        F("Differentiated", "Differentiators are an element of strategy in Hambrick and Fredrickson."),
        F("Prioritised", "Prioritising is the third step of stakeholder analysis."),
    ],
    kort="<p><b>Transformational.</b> The three impact criteria are material, intentional and transformational.</p>",
    full="<p>The impact step asks how the company's impact scores on three criteria. Material: how relevant is the impact to the company's value drivers? Intentional: is the impact a deliberate choice and part of strategy and purpose? Transformational: does the company drive major change for the better through its business model, technology, scale or standards? Scalable belongs to intangibles, differentiators to strategy and prioritising to stakeholder analysis.</p>"
         "<p><b>Remember:</b> impact criteria: material, intentional and transformational.</p>",
)

janei(
    "bm-j01", tema="forretningsmodell",
    q="<p>Is identifying all potential stakeholders the last of the three steps in stakeholder analysis?</p>",
    ja=False,
    felle="<p>The order is turned around. You cannot categorise or prioritise stakeholders before you have identified them.</p>",
    kort="<p><b>No.</b> It is the first step. The order is identify, categorise and prioritise.</p>",
    full="<p>Stakeholder analysis in lecture 6 has three steps. First identify all the potential stakeholders: people, groups or organizations affected by the product or project. Then categorise them, internal versus external and by type. Last prioritise them with an interest versus power matrix. The stakeholder impact map (Schoenmaker and Schramade, 2017) then lists the main stakeholders, their goals and how the company helps or hurts them.</p>"
         "<p><b>Remember:</b> identify, categorise and prioritise, in that order.</p>",
    hjelp=hjelp3(
        "The question is about the order of the three steps in stakeholder analysis in lecture 6.",
        "The three steps are identifying, categorising and prioritising. The last one uses an interest versus power matrix.",
        "<p>Ask which step the other two cannot start without.</p>",
    ),
)

janei(
    "bm-j02", tema="forretningsmodell",
    q="<p>Does double materiality combine financial materiality and impact materiality?</p>",
    ja=True,
    felle="<p>Double refers to two lenses. The lecture writes it right after quoting the SASB definition and the GRI definition.</p>",
    kort="<p><b>Yes.</b> Double materiality looks through both lenses: the financially oriented one (SASB) and the impact one (GRI).</p>",
    full="<p>The lecture quotes two definitions of materiality. SASB's is financially oriented: information important to investors in making investment decisions. GRI's is about the organization's ability to create, preserve or erode economic, environmental and social value for itself, its stakeholders and society at large. The lecture's conclusion is double materiality: use both. An issue can be material because it moves the firm's cash flows, because of the firm's effect on the world or both.</p>"
         "<p><b>Remember:</b> double materiality = financial plus impact.</p>",
    hjelp=hjelp3(
        "The question is about the term the lecture writes after quoting two definitions of materiality.",
        "One definition comes from SASB and is written for investment decisions. The other comes from GRI and covers value for stakeholders and society.",
        "<p>Ask what the word double counts.</p>",
    ),
)

janei(
    "bm-j03", tema="forretningsmodell",
    q="<p>Does the customer value proposition describe how the firm earns money through revenue model and cost structure?</p>",
    ja=False,
    felle="<p>Two components are swapped. Revenue model, cost structure and margins belong to another of the three components.</p>",
    kort="<p><b>No.</b> That is the profit formula. The customer value proposition helps customers perform a job that alternative offerings do not address.</p>",
    full="<p>Johnson et al. (2008) give a successful business model three components. The customer value proposition helps customers perform a job that alternative offerings do not address. The profit formula generates value for the company through revenue model, cost structure, margins and inventory turnover. Key resources and processes are people, products, facilities, equipment and brand. The question describes the profit formula but names the value proposition.</p>"
         "<p><b>Remember:</b> value proposition = the customer's job. Profit formula = how the firm earns money.</p>",
    hjelp=hjelp3(
        "The question is about the three components of a successful business model in Johnson et al..",
        "One component is about what the customer gets, one is about how the company earns money and one is about resources and processes.",
        "<p>Decide which component the description in the question fits, then check the name.</p>",
    ),
)

janei(
    "bm-j04", tema="forretningsmodell",
    q="<p>Do Schoenmaker and Schramade's guidelines for long-term value creation recommend getting rid of short-term variable pay?</p>",
    ja=True,
    felle="<p>The last of the seven guidelines says incentives should rest on long-term objectives and that short-term variable pay should go.</p>",
    kort="<p><b>Yes.</b> Guideline seven: base incentives on meeting long-term objectives and get rid of short-term variable pay.</p>",
    full="<p>Schoenmaker and Schramade give seven guidelines for a company pursuing long-term value creation (LTVC). They start with making the company's purpose a key part of strategy and integrating sustainability in all business areas. The last one is about incentives: base incentives for management and employees on meeting long-term objectives and get rid of short-term variable pay. This echoes lecture 5, where Starbucks moved sustainability into long-term pay.</p>"
         "<p><b>Remember:</b> LTVC: long-term incentives in, short-term variable pay out.</p>",
    hjelp=hjelp3(
        "The question is about the seven guidelines for long-term value creation (LTVC) at the end of lecture 6.",
        "The guidelines cover purpose, integration of sustainability, communication, delivering on promises, intangibles, performance measurement and incentives.",
        "<p>Ask which kind of pay fits a company that measures performance on the long term.</p>",
    ),
)

janei(
    "bm-j05", tema="forretningsmodell",
    q="<p>Are most listed firms priced lower than their book values?</p>",
    ja=False,
    felle="<p>The direction is turned around. The balance sheet leaves out intangible resources, so the market sees more value than the book shows.</p>",
    kort="<p><b>No.</b> Most listed firms are priced higher than their book values, because much of their value lies in intangibles.</p>",
    full="<p>The lecture describes a shift from agriculture and basic industries to services and with it a shift from tangible assets (land, buildings, materials) to intangibles (human capital, processes, data, innovation). Most listed firms are therefore priced higher than their book values. This is particularly important in R&amp;D-intense sectors such as healthcare and information technology and in service sectors such as consultancy.</p>"
         "<p><b>Remember:</b> intangibles make market value exceed book value.</p>",
    hjelp=hjelp3(
        "The question is about intangibles in lecture 6 and what they do to the relation between market price and book value.",
        "Value has shifted from tangible assets to intangibles such as human capital, processes, data and innovation. Many of these are not in the balance sheet.",
        "<p>Ask whether the market or the balance sheet captures more of a firm's intangibles.</p>",
    ),
)
