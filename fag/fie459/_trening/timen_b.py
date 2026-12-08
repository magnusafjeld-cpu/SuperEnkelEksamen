# -*- coding: utf-8 -*-
"""Eksamenstrening FIE459, pakke B: spørsmål fra det foreleseren sa i timen.

   Forelesning 4 (stakeholder, stk-l01 … stk-l15), 5 (governance, gov-l01 …
   gov-l15) og 6 (forretningsmodell, bm-l01 … bm-l15). Kilder: tekstingen av
   opptak 04, 05 og 06, foilene (også bildefoilene i pptx-filene) og
   manualkapitlene k4, k5 og k6. Hvert svar er støttet av foilene eller
   manualen; tekstingen gir vinkelen og eksemplene hun brukte.
"""
from trening_lib import *  # noqa: F401,F403

# ============================================================== STAKEHOLDER (L4)

statisk(
    "stk-l01", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about what Friedman's shareholder view actually allows, as the lecturer read his sentence aloud in lecture 4.",
        "Friedman's one responsibility of business, to increase its profits, comes with a condition: the firm must stay "
        "within the rules of the game. Ask what those rules are.",
        "<p><b>Step 1: the condition.</b> Recall the second half of Friedman's sentence.</p>"
        "<p><b>Step 2: the case.</b> Ask whether a secret price agreement between rivals is open and free competition.</p>",
    ),
    q="<p>Three cement producers in one region secretly agree to keep prices above the competitive level. Their CEOs "
      "defend it: \"Friedman said the one social responsibility of business is to increase its profits.\" In lecture 4 "
      "the lecturer read out Friedman's full sentence and stressed its condition. How does it apply here?</p>",
    alternativer=[
        R("The cartel breaks his condition of open and free competition without deception or fraud"),
        F("His view allows the cartel, since the higher prices increase profits for the owners",
          "This drops the condition in Friedman's sentence. Profit is the goal only within the rules of the game."),
        F("His view allows the cartel as long as the extra profit is paid out to the shareholders",
          "Paying out the profit does not change how it was earned. The condition concerns how the firm competes."),
        F("His view cannot judge the cartel, since it only covers environmental damage",
          "Friedman's condition is about competition, deception and fraud. It is not limited to the environment."),
    ],
    kort="<p><b>The cartel breaks Friedman's own condition.</b> Profit is the goal only while the firm stays within the "
         "rules of the game: open and free competition without deception or fraud.</p>",
    full="<p><b>The concept.</b> Friedman (1970) said business has one social responsibility: to increase its profits. "
         "In lecture 4 the lecturer stressed the second half of the sentence: so long as the firm stays within the rules "
         "of the game, that is, engages in open and free competition without deception or fraud. Hart and Zingales "
         "quote him the same way: make as much money as possible while conforming to the basic rules of society, both "
         "law and ethical custom.</p>"
         "<p><b>The case.</b> A secret price agreement is the opposite of open and free competition. She used exactly "
         "this example, collusion and noted that competition policy exists to fine and correct it.</p>"
         "<p><b>The usual mix-up.</b> Reading Friedman as \"anything for profit\". The shareholder view is narrow about "
         "the goal, not about the means.</p>"
         "<p><b>Remember:</b> Friedman's profit goal holds only within the rules of the game.</p>",
)

statisk(
    "stk-l02", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about how the CEOs behind the Business Roundtable statement justified serving all stakeholders.",
        "The lecturer highlighted the words the CEO quotes had in common. Ask whether the case was made as a sacrifice "
        "by shareholders, as a legal duty or as a source of value over time.",
        "<p><b>Step 1: the quotes.</b> Recall what Jamie Dimon and the other CEOs said investing in workers and "
        "communities leads to.</p>"
        "<p><b>Step 2: the match.</b> Pick the argument built on the same idea.</p>",
    ),
    q="<p>In lecture 4 the lecturer showed quotes from CEOs who defended the 2019 Business Roundtable statement and "
      "highlighted the words they shared. A board member of a Nordic bank uses the same reasoning to back a pledge to "
      "serve all stakeholders. Which argument is she most likely making?</p>",
    alternativer=[
        R("Investing in workers, customers and communities is the way to create long-term value"),
        F("Shareholders should accept permanently lower returns so that society as a whole gains",
          "The CEOs did not argue for a sacrifice. They argued that serving stakeholders pays over time."),
        F("Directors are legally bound to put the other stakeholders ahead of the shareholders",
          "The legal critics argued the opposite: under Delaware law directors owe their fiduciary duty to shareholders."),
        F("Stakeholder value can be measured more precisely than the share price can",
          "This reverses the critics' point. Jensen called stakeholder value the less measurable objective."),
    ],
    kort="<p><b>Serving stakeholders creates long-term value.</b> The CEO quotes shared one phrase: long-term value. The "
         "case for the statement was made in terms of value, not sacrifice.</p>",
    full="<p><b>The statement.</b> In 2019 about 200 CEOs in the Business Roundtable signed a statement that the purpose "
         "of a corporation is to serve all its stakeholders. In lecture 4 the lecturer highlighted the words their "
         "quotes had in common: long-term value. Jamie Dimon said investing in workers and communities is \"the only "
         "way to be successful over the long term\".</p>"
         "<p><b>Why it matters.</b> The argument is instrumental: stakeholders are served because it builds value. She "
         "also linked it to short-termism. Managers who may soon move on care about the short-run share price and a "
         "stakeholder focus can push the firm towards longer-term value creation.</p>"
         "<p><b>The usual mix-up.</b> Thinking the statement asked shareholders to give up returns or claimed a legal "
         "duty to stakeholders. The legal analysis said the reverse.</p>"
         "<p><b>Remember:</b> the Business Roundtable CEOs argued from long-term value.</p>",
)

statisk(
    "stk-l03", tema="stakeholder", type="paastand",
    hjelp=hjelp3(
        "This is about the difference between a CEO pledge and a proposed law, as lecture 4 contrasted them.",
        "Ask what happens to a signatory who does not live up to the statement and what the Accountable Capitalism "
        "Act would require of very large US corporations.",
        "<p><b>Step 1: the statement.</b> Is anything enforced if a signatory breaks it?</p>"
        "<p><b>Step 2: the Act.</b> What would a federal charter oblige directors to do?</p>",
    ),
    q="<p>One month after Amazon's CEO signed the 2019 Business Roundtable statement, Whole Foods, owned by Amazon, cut "
      "health benefits for part-time workers. Senator Elizabeth Warren later called the statement an empty publicity "
      "stunt and pointed to her Accountable Capitalism Act. Which contrast did lecture 4 draw?</p>",
    alternativer=[
        R("The statement was a voluntary pledge; the Act would make stakeholder duties binding through a federal charter"),
        F("The statement was binding on all of its signatories; the Act would only be a voluntary code of conduct for large firms",
          "This reverses the two. Nothing happened to signatories who broke the pledge."),
        F("Both are laws in force, but the Act applies only to firms incorporated in Delaware",
          "The statement is not a law and the Act was a proposal. Delaware belongs to the legal critique."),
        F("The statement required worker seats on boards; the Act would only ask for better reporting",
          "Worker-elected board members are a term of the Act, not of the statement."),
    ],
    kort="<p><b>Pledge against law.</b> The statement bound nobody, as the Whole Foods cut showed. The Act would require "
         "a federal charter that obliges directors to consider all stakeholders.</p>",
    full="<p><b>The point.</b> In lecture 4 the lecturer described the Business Roundtable statement as a proposal that "
         "is not binding: CEOs say they aim to serve all stakeholders, but nothing happens if they do not. She showed "
         "the Whole Foods case one month after the signing and Senator Warren's verdict that it was an empty publicity "
         "stunt.</p>"
         "<p><b>The Act.</b> Warren's Accountable Capitalism Act would require very large corporations to obtain a federal "
         "charter as a \"United States corporation\", obliging directors to consider all stakeholders, letting workers "
         "elect at least 40% of the board and letting the government revoke the charter after repeated illegal conduct. "
         "If passed, it would make the stakeholder model binding.</p>"
         "<p><b>The usual mix-up.</b> Treating the 2019 statement as a rule. It was a declaration.</p>"
         "<p><b>Remember:</b> the statement was voluntary; the Act would make stakeholder duties law.</p>",
)

statisk(
    "stk-l04", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "This is about one term of the Accountable Capitalism Act and the incentive idea the lecturer tied it to.",
        "When insiders hold the firm's shares, their wealth moves with the firm's results. Ask which problem between "
        "owners and managers that is meant to reduce.",
        "<p><b>Step 1: the term.</b> What changes for a director who cannot sell her shares?</p>"
        "<p><b>Step 2: the link.</b> Recall why firms pay executives in shares or options.</p>",
    ),
    q="<p>The Accountable Capitalism Act proposal would restrict sales of company shares by directors and officers. In "
      "lecture 4 the lecturer explained this term with a phrase from executive pay design and tied it to the "
      "principal-agent problem. What is its purpose?</p>",
    alternativer=[
        R("To keep insiders' wealth tied to the firm, so that they have skin in the game"),
        F("To raise the share price by reducing the number of shares for sale",
          "The lecture did not present it as a price-support measure. It was about the incentives of insiders."),
        F("To make it easier for workers to buy shares and elect directors",
          "Worker-elected directors are a separate term of the Act. This term concerns what insiders may sell."),
        F("To stop directors from holding any equity in the firms they oversee",
          "This reverses the idea. The term keeps insiders holding equity, it does not ban it."),
    ],
    kort="<p><b>Skin in the game.</b> If directors and officers must keep their shares, their wealth follows the firm's "
         "results, which aligns their interests with the owners'.</p>",
    full="<p><b>The concept.</b> The principal-agent problem arises because owners delegate control to managers whose "
         "interests may differ. The standard fix in lecture 5 is to align interests, for example by paying executives "
         "in stocks or options.</p>"
         "<p><b>The term.</b> In lecture 4 the lecturer read the Act's restriction on insider share sales the same way. "
         "Equity pay only works if the manager keeps the shares; once sold, the link to the firm's performance is gone. "
         "By restricting sales, directors and officers keep skin in the game and care more about how the company "
         "does.</p>"
         "<p><b>The usual mix-up.</b> Thinking the term is about the share supply or about workers. It is about the "
         "incentives of the people in control.</p>"
         "<p><b>Remember:</b> keeping insiders invested ties their wealth to the firm and eases the agency problem.</p>",
)

statisk(
    "stk-l05", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about one term of the Accountable Capitalism Act and the evidence from lecture 3 it was linked to.",
        "Ask what kind of corporate spending a political-spending rule would touch and what lecture 3 showed about how "
        "firms spend money to influence policy.",
        "<p><b>Step 1: the term.</b> Which decisions would need broad approval from directors and shareholders?</p>"
        "<p><b>Step 2: the link.</b> Recall the evidence on corporate spending aimed at climate policy.</p>",
    ),
    q="<p>Another term of the Accountable Capitalism Act would forbid political spending without the approval of 75% of "
      "the corporation's directors and shareholders. Which evidence from lecture 3 did the lecturer link this term "
      "to?</p>",
    alternativer=[
        R("Firms spend large sums lobbying for and against climate policy"),
        F("Applicants accept lower wages at socially responsible firms",
          "That is the employees evidence from lecture 4 itself and has nothing to do with political spending."),
        F("Carbon taxes have already internalised most externalities in the economy",
          "Lecture 3 showed the opposite: policy is often too weak and firms lobby to shape it."),
        F("Heat at suppliers' plants lowers their customers' income",
          "That is supply-chain evidence from lecture 4 and says nothing about political spending."),
    ],
    kort="<p><b>Corporate lobbying.</b> Lecture 3 showed that firms spend heavily on lobbying, for and against climate "
         "policy. The Act would make such spending need broad approval.</p>",
    full="<p><b>The evidence.</b> Lecture 3 showed that a large share of firms spend considerable sums on lobbying, both "
         "anti-climate and pro-climate and a shareholder proposal at NextEra asking the firm to be careful with its "
         "climate lobbying.</p>"
         "<p><b>The link.</b> In lecture 4 the lecturer tied the Act's political-spending term to this evidence. If "
         "managers alone decide how to spend money on politics, they may use it against what owners or other "
         "stakeholders want. Requiring approval by a large majority of directors and shareholders puts that decision "
         "under control. Lecture 5 adds that lobbying by incumbent firms is one of the forces that keep finance as usual "
         "in place.</p>"
         "<p><b>The usual mix-up.</b> Confusing the lecture 4 evidence on employees and suppliers with the lecture 3 "
         "evidence on lobbying.</p>"
         "<p><b>Remember:</b> the political-spending term answers the lobbying evidence.</p>",
)

statisk(
    "stk-l06", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about the critiques of the stakeholder view and which author made which point.",
        "Jensen, Mehrotra and Morck, Bebchuk and Tallarita and the Harvard Law School Forum each made a different "
        "criticism. One of them concerns how to weigh one group against another.",
        "<p><b>Step 1: the problem.</b> Is the director complaining about his own motives, the law or the lack of a "
         "weighting rule?</p>"
        "<p><b>Step 2: the author.</b> Find the critique about aggregating interests.</p>",
    ),
    q="<p>To show why stakeholder value is hard to write as one objective function, the lecturer used antitrust: a "
      "cartel investigation protects consumers, but the punished firm may then restructure and lay off workers. A "
      "director says: \"Our stakeholder mandate gives me no rule for how much the consumers' gain should count against "
      "the workers' loss.\" Which critique does he restate?</p>",
    alternativer=[
        R("Bebchuk and Tallarita: no method is given to aggregate or balance the groups' interests"),
        F("Mehrotra and Morck: shareholder value is a bright line for judging how managers perform",
          "The bright line is about how measurable the shareholder goal is, not about weighing two stakeholder groups."),
        F("Harvard Law School Forum: directors owe fiduciary duties to shareholders",
          "That is a legal argument about whom directors serve, not about weighing consumers against workers."),
        F("Hart and Zingales: shareholders care about more than money",
          "Hart and Zingales defend shareholder welfare. They do not criticise a missing weighting rule."),
    ],
    kort="<p><b>Bebchuk and Tallarita.</b> Stakeholderists give no method to aggregate or balance interests when groups "
         "conflict, leaving it to corporate leaders.</p>",
    full="<p><b>The critique.</b> Bebchuk and Tallarita (2020) say stakeholderists avoid deciding which groups count, "
         "overlook how often interests trade off and give no method to aggregate or balance the interests of different "
         "constituencies. All three decisions are left to corporate leaders, which can raise agency costs.</p>"
         "<p><b>The class example.</b> In lecture 4 the lecturer explained this with an objective function. Shareholder "
         "value is one number to maximise. Writing consumers, workers and suppliers into one function is hard because "
         "their interests conflict: a cartel investigation helps consumers but can trigger lay-offs. Without weights, "
         "nobody can say whether a decision maximised stakeholder value.</p>"
         "<p><b>The usual mix-up.</b> Jensen's critique is close, but his emphasis is managers running the firm in "
         "their own interest. Here the director names the missing weighting rule.</p>"
         "<p><b>Remember:</b> no weights, no aggregation: Bebchuk and Tallarita.</p>",
)

statisk(
    "stk-l07", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about how a stakeholder label can hide a manager's own interest, using the lecturer's Oslo and Bergen story.",
        "Mehrotra and Morck call stakeholder welfare an ill-defined charge. Ask what such a vague goal lets insiders do.",
        "<p><b>Step 1: whose interest.</b> Who gains from the new branch?</p>"
        "<p><b>Step 2: the cover.</b> Why is it hard for owners to object?</p>",
    ),
    q="<p>The lecturer's example: a CEO runs a company in Oslo but lives in Bergen. Instead of paying for his own flights, "
      "he opens a value-destroying branch in Bergen and calls it \"developing Western Norway for our stakeholders\". "
      "Which problem does the example show?</p>",
    alternativer=[
        R("A vague stakeholder goal gives insiders cover to extract private benefits"),
        F("Friedman's separation fails because the harm is tied to the firm's technology",
          "That is Hart and Zingales's non-separable case. Here a manager is serving himself."),
        F("Small shareholders tender to a bidder because none of them feels pivotal",
          "That is amoral drift in a takeover. No bidder is involved in this case."),
        F("The CEO hid information about himself before he was hired",
          "That would be adverse selection before the contract. The self-dealing here happens after he is in the job."),
    ],
    kort="<p><b>Private benefits under a stakeholder label.</b> An ill-defined stakeholder goal lets the CEO dress up "
         "self-dealing as serving stakeholders, which raises agency costs.</p>",
    full="<p><b>The concept.</b> Mehrotra and Morck (2017) call shareholder value a bright line and stakeholder welfare "
         "an ill-defined charge that gives self-interested insiders broader scope for private benefits extraction. "
         "Jensen (2002) makes a related point: stakeholder theory lets managers design their own objective function.</p>"
         "<p><b>The case.</b> In lecture 4 the lecturer told this Bergen story. The branch destroys value, but the CEO "
         "can phrase it as developing the region. It sounds like stakeholder value, yet the real gain is his own and "
         "employees in Oslo or the owners may lose. Because almost any choice can be defended in stakeholder terms, it "
         "is hard to prove him wrong.</p>"
         "<p><b>The usual mix-up.</b> Calling it adverse selection. The problem is hidden action after hiring, made easier "
         "by a vague objective.</p>"
         "<p><b>Remember:</b> a vague goal is a cover for self-dealing.</p>",
)

statisk(
    "stk-l08", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about conflicts between shareholders and stakeholders, illustrated with takeovers in lecture 4.",
        "Bebchuk and Tallarita say trade-offs between some stakeholders and long-term shareholder value are everywhere. "
        "Ask who gains and who loses when a merger cannot cut overlapping jobs.",
        "<p><b>Step 1: the gain.</b> Where do merger synergies often come from?</p>"
        "<p><b>Step 2: the conflict.</b> Which group is protected and which group pays for it?</p>",
    ),
    q="<p>The lecturer cited evidence that takeovers in countries with strong labour rights get lower announcement "
      "returns, because after a merger it is harder to close overlapping plants and lay off redundant workers. She also "
      "noted that managers can make employees natural allies against a takeover. What do these findings illustrate?</p>",
    alternativer=[
        R("A trade-off between one stakeholder group and shareholder value"),
        F("Pie-growing, since workers and shareholders both gain from the merger",
          "The returns are lower, so shareholders lose what workers keep. That is splitting, not growing."),
        F("Amoral drift, since small shareholders sell without feeling responsible",
          "Amoral drift is about shareholders tendering to a polluting bidder, not about labour protection."),
        F("Adverse selection, since bidders know less about the target than its managers",
          "The findings are about labour protection and job cuts, not about hidden information before the deal."),
    ],
    kort="<p><b>A shareholder-stakeholder trade-off.</b> Protecting workers' jobs lowers the value shareholders get from "
         "the merger.</p>",
    full="<p><b>The concept.</b> Bebchuk and Tallarita (2020) criticise stakeholderists for overlooking how common "
         "trade-offs are between the interests of some stakeholders and long-term shareholder value.</p>"
         "<p><b>The class example.</b> In lecture 4 the lecturer gave takeovers as the typical case. Synergies in a "
         "horizontal merger often come from closing overlapping establishments. Where labour rights are strong, that "
         "is harder, so announcement returns are lower. Managers can also design employment contracts that make "
         "workers allies who help block a takeover. Employees gain, shareholders lose.</p>"
         "<p><b>Why it matters.</b> A mandate to serve all stakeholders does not remove such conflicts. It only leaves "
         "managers to decide them.</p>"
         "<p><b>The usual mix-up.</b> Assuming stakeholder and shareholder interests always line up. Sometimes they do, "
         "often they trade off.</p>"
         "<p><b>Remember:</b> stakeholder protection can cost shareholders value.</p>",
)

statisk(
    "stk-l09", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about the legal critique of the Business Roundtable statement in lecture 4.",
        "The Harvard Law School Forum said the statement was legally incorrect and also unnecessary. Ask which rule "
        "already shields directors' good-faith decisions from lawsuits.",
        "<p><b>Step 1: the situation.</b> A risky decision failed. Are directors liable for every loss?</p>"
        "<p><b>Step 2: the rule.</b> Recall the presumption that protects decisions made with care and loyalty.</p>",
    ),
    q="<p>The board of Nordkapp Robotics backs an expensive research programme that fails. Some shareholders want to sue "
      "the directors for the loss. The lecturer used this kind of case to explain why lawyers called the Business "
      "Roundtable statement unnecessary. Which rule did she mean?</p>",
    alternativer=[
        R("The business judgement rule, presuming decisions were made in good faith"),
        F("The duty of loyalty, which makes directors personally liable for any loss",
          "The duty of loyalty forbids self-dealing. It does not make directors pay for honest decisions that fail."),
        F("Codetermination, which lets worker directors approve risky projects",
          "Codetermination is about who sits on the board, not about protecting directors from lawsuits."),
        F("The bright-line rule, which judges directors only by the share price",
          "There is no such legal rule. \"Bright line\" is Mehrotra and Morck's description of shareholder value."),
    ],
    kort="<p><b>The business judgement rule.</b> Decisions made with due care and loyalty are presumed to be in the best "
         "interests of the firm and its shareholders, so directors already have room to act.</p>",
    full="<p><b>The legal critique.</b> The Harvard Law School Forum said that under Delaware law directors owe a "
         "fiduciary duty to shareholders, so the statement was legally incorrect. It was also unnecessary: the business "
         "judgement rule presumes directors' decisions are in the best interests of the firm and its shareholders if "
         "they have met their duties of care and loyalty.</p>"
         "<p><b>The class example.</b> The lecturer used innovation. Research is costly and may not pay off. If a board "
         "takes such a bet in good faith and it fails, the rule protects the directors from paying for the loss. In "
         "the same way, directors can already pursue what the statement intends without changing the principles.</p>"
         "<p><b>The usual mix-up.</b> Thinking fiduciary duty makes directors liable for every bad outcome. It requires "
         "care and loyalty, not success.</p>"
         "<p><b>Remember:</b> the business judgement rule protects good-faith decisions, so the statement adds nothing.</p>",
)

statisk(
    "stk-l10", tema="stakeholder", type="paastand",
    hjelp=hjelp3(
        "This is about the practical part of the Harvard Law School Forum's critique of the 2019 statement.",
        "Besides the legal point, the analysis described how hard directors' work already is. Ask what adding "
        "stakeholder principles would do to that work.",
        "<p><b>Step 1: the workload.</b> What do directors already have to balance among shareholders?</p>"
        "<p><b>Step 2: the effect.</b> What would new decision principles add?</p>",
    ),
    q="<p>Beyond legality, the Harvard Law School Forum analysis made a practical point that the lecturer illustrated "
      "with competing shareholder proposals on climate lobbying and with directors who sit on several boards. What was "
      "the point?</p>",
    alternativer=[
        R("Directors already struggle to balance diverse shareholder demands; new principles would add confusion"),
        F("Directors have plenty of spare capacity, so they could easily take on stakeholder duties as well",
          "This reverses the analysis, which stressed how much time monitoring already takes."),
        F("Shareholders all want the same thing, so stakeholders are the only real source of conflict in boards",
          "The point was the opposite: shareholders themselves hold increasingly diverse views."),
        F("Directors should leave climate questions to governments, as Friedman argued",
          "The analysis did not appeal to Friedman. It was about the difficulty of reaching decisions."),
    ],
    kort="<p><b>Diverse shareholder demands are hard enough.</b> Changing the principles behind decisions would cause "
         "confusion and make directors' work harder.</p>",
    full="<p><b>The point.</b> The Harvard Law School Forum noted that directors devote considerably more time to "
         "monitoring and must balance increasingly diverse views and demands of shareholders. Reaching a decision is "
         "difficult enough. Changing the principles would cause confusion and greatly increase the difficulty.</p>"
         "<p><b>The class illustration.</b> In lecture 4 the lecturer said that even maximising shareholder value is "
         "hard when large institutions and individual investors want different things. One group may file a proposal "
         "on climate lobbying, as at NextEra, while another opposes it. Many directors also sit on several boards.</p>"
         "<p><b>The usual mix-up.</b> Assuming the shareholder side is simple and only stakeholders disagree. Shareholders "
         "disagree among themselves.</p>"
         "<p><b>Remember:</b> directors already juggle diverse shareholders; stakeholder principles add confusion.</p>",
)

statisk(
    "stk-l11", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "This is about the Duke CFO survey by Graham that the lecturer showed in lecture 4.",
        "The survey asked CFOs to place themselves on a scale from shareholders only to other stakeholders only, in two "
        "waves and asked which stakeholders should rank above shareholders.",
        "<p><b>Step 1: the trend.</b> Did answers move towards or away from stakeholders over time?</p>"
        "<p><b>Step 2: the ranking.</b> Which group did CFOs rank highest after shareholders?</p>",
    ),
    q="<p>The lecturer showed a Duke survey of CFOs (Graham, 2022) asking on whose behalf a company should be run, "
      "comparing an early wave with a later one and which stakeholders should rank above shareholders. What did it "
      "show?</p>",
    alternativer=[
        R("A shift towards stakeholders, with employees ranked as the most important group"),
        F("A shift back towards shareholders, with creditors ranked as the most important group",
          "The later answers moved towards stakeholders and creditors were not at the top."),
        F("No change over time, with the environment ranked as the most important group",
          "The distribution moved clearly and the environment came after two other groups."),
        F("A shift towards stakeholders, with government ranked as the most important group",
          "Government was ranked last of the groups listed."),
    ],
    kort="<p><b>More stakeholder weight, employees first.</b> From 2010 to 2022 more CFOs said firms should take some "
         "account of stakeholders and employees ranked highest, then customers.</p>",
    full="<p><b>The survey.</b> Graham (2022) asked CFOs in whose interests a company should be run, from 0 "
         "(shareholders only) to 100 (other stakeholders only), in 2010 and in 2022. The lecturer pointed to a clear "
         "trend: more CFOs placed themselves in the middle, taking at least some account of stakeholders.</p>"
         "<p><b>The ranking.</b> Asked which stakeholders should rank above shareholders, CFOs put employees first, "
         "followed by customers, then the environment, creditors, the local community, suppliers and government. The "
         "lecturer explained employees' place by their role as the firm's labour input.</p>"
         "<p><b>Why it matters.</b> It links to the second half of lecture 4, which zooms in on exactly the top groups: "
         "employees and the supply chain with its customers.</p>"
         "<p><b>The usual mix-up.</b> Expecting creditors or the environment at the top.</p>"
         "<p><b>Remember:</b> CFOs moved towards stakeholders; employees rank first, customers second.</p>",
)

statisk(
    "stk-l12", tema="stakeholder", type="fakta",
    hjelp=hjelp3(
        "This is about the Klarna mini case on replacing customer-service agents with AI in lecture 4.",
        "The case had three dates: the AI claim, the shrinking workforce and the CEO's admission. Ask how the headcount "
        "fell and what the firm did once customers' experience suffered.",
        "<p><b>Step 1: the method.</b> Did Klarna fire staff or stop replacing those who left?</p>"
        "<p><b>Step 2: the ending.</b> What did the CEO admit and do afterwards?</p>",
    ),
    q="<p>In the Klarna case discussed in lecture 4, the workforce shrank from about 5,000 towards 3,000 after the CEO "
      "said the firm's AI assistant did the work of hundreds of agents. How did the reduction happen and how did the "
      "story end?</p>",
    alternativer=[
        R("Through a hiring freeze and attrition; later Klarna began rehiring human agents"),
        F("Through mass layoffs; later Klarna replaced the remaining agents with AI",
          "The headcount fell because Klarna stopped hiring and people left. The story ended with rehiring."),
        F("Through a hiring freeze and attrition; later Klarna cut its staff even further",
          "The CEO admitted Klarna went too far and reversed course."),
        F("Through mass layoffs; later regulators ordered Klarna to rehire its agents",
          "There were no mass layoffs and no regulatory order. The reversal was Klarna's own choice."),
    ],
    kort="<p><b>Hiring freeze and attrition, then rehiring.</b> In May 2025 the CEO said Klarna went too far, having "
         "weighted cost over quality and began rehiring so customers can always reach a person.</p>",
    full="<p><b>The case.</b> In February 2024 Klarna's AI assistant handled two-thirds of customer-service chats and "
         "the CEO said it did the work of 700 agents. Klarna had stopped hiring and with natural attrition the workforce "
         "shrank towards 3,000. In May 2025 the CEO admitted \"we went too far\": cost had been weighted too heavily over "
         "quality and Klarna began rehiring human agents.</p>"
         "<p><b>The lecture's reading.</b> From the shareholder view, automating cuts costs. From the stakeholder view, "
         "employees lose jobs and customers, especially in services, still want a human. The lecturer said students "
         "largely agreed on this split. The premise that AI does the job \"just as well\" failed for the customers.</p>"
         "<p><b>The usual mix-up.</b> Remembering it as mass layoffs. The cut came through not replacing people.</p>"
         "<p><b>Remember:</b> Klarna shrank by freezing hiring, then reversed when customers suffered.</p>",
)

statisk(
    "stk-l13", tema="stakeholder", type="begrep",
    hjelp=hjelp3(
        "This is about supply-chain discipline in lecture 4 and the governance tool the lecturer compared it to.",
        "Shareholders have two forms of direct action: voice and exit. Ask which of them a customer uses when it simply "
        "stops buying.",
        "<p><b>Step 1: what customers did.</b> Did they negotiate with the supplier or walk away?</p>"
        "<p><b>Step 2: the parallel.</b> Which shareholder action works the same way?</p>",
    ),
    q="<p>When the lecturer presented the finding that US firms cut imports from foreign suppliers after environmental "
      "and social incidents (Bisetti et al., 2024), she compared the customers' behaviour to a governance tool that "
      "shareholders have. Which one?</p>",
    alternativer=[
        R("Exit: walking away, as a shareholder does by selling"),
        F("Voice: voting at the supplier's annual meeting",
          "Customers do not vote at a supplier's meeting. They stopped buying."),
        F("Engagement: pressing the supplier's board for change",
          "Engagement is a form of voice. The finding is that customers cut their purchases."),
        F("Codetermination: electing members of the supplier's board",
          "Codetermination gives workers board seats. It has nothing to do with customers' purchases."),
    ],
    kort="<p><b>Exit.</b> Customers discipline suppliers by walking away, just as shareholders can sell their shares.</p>",
    full="<p><b>The finding.</b> Bisetti et al. (2024) show that after environmental and social incidents at foreign "
         "suppliers, US firms cut their imports from them by around 30%. Nestlé stopping its purchases of untraceable "
         "Cargill soy is the same pattern.</p>"
         "<p><b>The parallel.</b> In lecture 4 the lecturer said you can see this as the counterpart of divestment by "
         "shareholders: one way for shareholders to govern a firm is to exit and customers can likewise stop buying from "
         "problematic suppliers. Lecture 5 then develops exit and voice as the two forms of direct action.</p>"
         "<p><b>The usual mix-up.</b> Calling it engagement. Engagement means staying and talking, which is voice.</p>"
         "<p><b>Remember:</b> a customer who stops buying is using exit.</p>",
)

statisk(
    "stk-l14", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about employees as stakeholders in the second half of lecture 4.",
        "The lecture showed two kinds of employee evidence: what applicants accept when they join and what staff do when "
        "an employer behaves badly. Ask which kind the case shows.",
        "<p><b>Step 1: the trigger.</b> What did the firm do?</p>"
        "<p><b>Step 2: the response.</b> What did employees do and what does it cost the firm?</p>",
    ),
    q="<p>Fjordgass, an energy firm, drops its climate targets to protect short-term profits. Within months several "
      "experienced traders resign and join firms with cleaner records. Which point from the employees part of "
      "lecture 4 does this match?</p>",
    alternativer=[
        R("Staff are more willing to quit when the employer commits stakeholder violations"),
        F("Applicants ask for lower wages at firms that drop their costly social commitments",
          "This reverses the wage evidence: applicants accept less pay at responsible firms."),
        F("Worker directors can veto a change in the firm's climate strategy",
          "Board representation does not give workers a veto and the case is about people leaving."),
        F("Employees ranked lowest among stakeholders in the CFO survey",
          "Employees ranked highest. The case is about talent loss, not survey rankings."),
    ],
    kort="<p><b>Talent loss after stakeholder violations.</b> Staff are more willing to leave an employer that does harm, "
         "so bad conduct can cost a firm its talent.</p>",
    full="<p><b>The evidence.</b> After the wage experiment, the lecturer showed newer evidence: Cornell research finds "
         "employees are more willing to leave when their employers engage in stakeholder violations and a BBC story on "
         "\"climate quitters\" described an energy trader who resigned when the parent company abandoned its climate "
         "promises.</p>"
         "<p><b>The lecturer's reading.</b> If firms do not do good to society, they may lose talent. Together with the "
         "wage experiment, this shows that how a firm treats its stakeholders feeds back into its own costs.</p>"
         "<p><b>The usual mix-up.</b> Mixing up the two employee findings. The wage experiment is about joining a "
         "responsible firm; talent loss is about leaving an irresponsible one.</p>"
         "<p><b>Remember:</b> stakeholder violations drive good people out.</p>",
)

statisk(
    "stk-l15", tema="stakeholder", type="tolkning",
    hjelp=hjelp3(
        "This is about the business case for community spending, raised in the opening discussion of lecture 4.",
        "Ask whether spending on the local community can serve shareholders too and how Friedman and Hart and Zingales "
        "would classify it.",
        "<p><b>Step 1: the channel.</b> How could sponsorship affect workers and customers?</p>"
        "<p><b>Step 2: the check.</b> Rule out readings that misstate Friedman, Hart and Zingales or the law.</p>",
    ),
    q="<p>In the opening discussion of lecture 4, a group used the example of a Norwegian energy company that sponsors "
      "local football clubs. The lecturer explained the business case for such spending. Which reading fits the "
      "course?</p>",
    alternativer=[
        R("It may raise firm value by attracting talent and earning customers' trust"),
        F("Friedman would forbid it, since any spending on the community breaks his rule",
          "Friedman objects to spending that lowers profit. Spending that pays off is consistent with his view."),
        F("It is a non-separable activity in Hart and Zingales's sense",
          "Sponsorship is like charity: shareholders could do it themselves. Hart and Zingales call that separable."),
        F("It is required by the Norwegian Companies Act above a certain size",
          "The Companies Act rule in lecture 4 is about employee board seats, not sponsorship."),
    ],
    kort="<p><b>It can pay off.</b> Doing good can attract employees and win customers' trust, so a stakeholder focus can "
         "create shareholder value.</p>",
    full="<p><b>The discussion.</b> The first group argued that a company can be run for society too, with sponsorship of "
         "local sports as the example. The lecturer said the main strength, from a utilitarian point of view, is that it "
         "works as advertisement: the firm can attract better employees and talent and customers may trust it more, "
         "which can be value enhancing.</p>"
         "<p><b>The course's frame.</b> Lecture 5 sums up the same idea: focusing on stakeholder value can help firms "
         "create shareholder value. The wage experiment later in lecture 4 is another example.</p>"
         "<p><b>The usual mix-up.</b> Thinking Friedman rules out all community spending. He rules out spending that "
         "sacrifices profit. Corporate charity is also Hart and Zingales's separable case.</p>"
         "<p><b>Remember:</b> a stakeholder focus can create shareholder value.</p>",
)

# =============================================================== GOVERNANCE (L5)

statisk(
    "gov-l01", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about the first discussion question in lecture 5: why firms end up linked to human rights abuses.",
        "Think about the cost side of production in low-wage countries and how a long chain of suppliers affects who "
        "feels responsible.",
        "<p><b>Step 1: the money.</b> What does a firm save on plantations with poor labour conditions?</p>"
        "<p><b>Step 2: the chain.</b> Why is it easy for the firm at the end to look away?</p>",
    ),
    q="<p>Lecture 5 opened with the lawsuit over child labour on cocoa plantations that supplied Nestlé and Cargill. The "
      "first discussion question asked why companies end up linked to such abuses. Which answer did the class and the "
      "lecturer arrive at?</p>",
    alternativer=[
        R("Cheap labour cuts costs and a long supply chain dilutes responsibility"),
        F("Strict local laws in producing countries force firms to employ children on farms",
          "The lecture pointed to weaker, not stricter, legal requirements in those countries."),
        F("Shareholders vote for such practices at the annual meeting of the company",
          "Shareholders do not vote on plantation labour. The incentive is cost, not an owners' decision."),
        F("A collapse in cocoa demand pushes prices below the cost of paying adult workers",
          "The lecture did not mention falling demand. The incentive discussed was lower costs."),
    ],
    kort="<p><b>Lower costs and diluted responsibility.</b> Cheap labour and capital and weaker legal requirements save "
         "money and a long supply chain spreads responsibility thin.</p>",
    full="<p><b>The discussion.</b> Students answered that labour is much cheaper in producing countries. The lecturer "
         "added lower capital costs and the chance to avoid some legal requirements. A show of hands found that nearly "
         "everyone thought the companies knew something, perhaps turning a blind eye.</p>"
         "<p><b>Why it matters.</b> She used the question to introduce corporate governance: abuses in the supply chain "
         "are a governance issue, rooted in the separation of ownership and control. Managers may profit from cheap "
         "inputs while owners and society bear the risk.</p>"
         "<p><b>The link.</b> The manual reads the case the same way: cheap labour lowers costs and a long supply chain "
         "spreads responsibility thin, which is why owners need direct action and preventive practices.</p>"
         "<p><b>The usual mix-up.</b> Looking for a single villain. The incentive is economic and built into the chain.</p>"
         "<p><b>Remember:</b> abuse persists because it is cheap and responsibility is diluted.</p>",
)

statisk(
    "gov-l02", tema="governance", type="fakta",
    hjelp=hjelp3(
        "This is about the outcome of the cocoa child-labour case discussed in lecture 5.",
        "The court dismissed the claim for lack of a traceable connection. The defendants also argued about who else "
        "would be liable if the plaintiffs' theory were accepted.",
        "<p><b>Step 1: the logic.</b> If buying cocoa from abusive farms made a firm liable, who else buys the product?</p>"
        "<p><b>Step 2: the match.</b> Pick the argument that widens liability along the chain.</p>",
    ),
    q="<p>In the cocoa case, the court dismissed the claim because the plaintiffs showed no \"traceable connection\" "
      "between the seven defendants and the plantations where they worked. The lecturer read out one more argument from "
      "the defendants that she found striking. What was it?</p>",
    alternativer=[
        R("Such a broad theory could make consumers and retailers liable too"),
        F("Child labour is legal in every country where the cocoa is grown",
          "The defendants said they strongly condemn forced labour. They did not claim it was legal."),
        F("Shareholders, not managers, decide where a company buys its cocoa",
          "Sourcing is a management decision. This was not the defendants' argument."),
        F("Their suppliers had all been certified free of forced labour",
          "The defendants said they were working to address child labour, not that it was absent."),
    ],
    kort="<p><b>Consumers and retailers would be liable too.</b> The defendants said the plaintiffs' over-broad theory "
         "could make everyone who benefits from lower prices liable.</p>",
    full="<p><b>The outcome.</b> A US district judge found that the plaintiffs lacked standing because they had not shown a "
         "traceable connection between the seven defendants and the specific plantations. In court papers the "
         "defendants said they strongly condemn forced labour and were working to address child labour in cocoa supply "
         "chains.</p>"
         "<p><b>The argument.</b> They also said the plaintiffs' over-broad legal theory could leave too many people "
         "liable, including consumers and retailers who might benefit from lower prices. The lecturer highlighted it: "
         "we all want cheap products, so the market may push firms in this direction. She linked it to the ethical "
         "theories of lecture 2.</p>"
         "<p><b>The usual mix-up.</b> Thinking the case was won on the facts. It was dismissed on traceability, the same "
         "lack of traceability that made Nestlé drop untraceable Cargill soy in lecture 4.</p>"
         "<p><b>Remember:</b> dismissed for no traceable connection; the defence pointed at consumers too.</p>",
)

statisk(
    "gov-l03", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about why the principal-agent problem arises, one of the three reasons in lecture 5.",
        "The reasons are the agent's superior information and expertise, her choice of behaviour after the contract and "
        "the cost of monitoring her. Ask which one the reports illustrate.",
        "<p><b>Step 1: the situation.</b> Why do shareholders rely on periodic reports at all?</p>"
        "<p><b>Step 2: the reason.</b> Pick the reason about watching the agent.</p>",
    ),
    q="<p>Shareholders of a listed firm cannot watch its managers every day. Instead they rely on annual and quarterly "
      "reports and on filings when important news arises, which are themselves costly to produce. Which reason for the "
      "principal-agent problem did the lecturer illustrate this way?</p>",
    alternativer=[
        R("The agent cannot be monitored efficiently or costlessly"),
        F("The agent has superior information and expertise",
          "That reason explains why the agent was hired. The reports illustrate how costly it is to watch her."),
        F("The principal chooses her behaviour after the contract is set",
          "It is the agent, not the principal, who acts after the contract."),
        F("The agent's pay is tied too closely to the share price",
          "Equity pay is a fix for the agency problem, not a reason it arises."),
    ],
    kort="<p><b>Costly monitoring.</b> Shareholders cannot watch managers all the time, so they rely on periodic reports "
         "that cost money to produce.</p>",
    full="<p><b>The concept.</b> Lecture 5 gives three reasons for the principal-agent problem: the agent has superior "
         "information and expertise, often the very reason she was hired; she chooses her behaviour after the contract "
         "and can conceal the outcome; and she cannot be monitored efficiently or costlessly.</p>"
         "<p><b>The class example.</b> The lecturer explained the third reason with the reporting system: instead of daily "
         "monitoring, US investors get the 10-K (annual report), the 10-Q (quarterly report) and 8-K filings for "
         "important news. All of this reporting itself incurs cost, which is part of agency costs.</p>"
         "<p><b>The usual mix-up.</b> Choosing superior information. That is a separate reason; the reports are the "
         "costly substitute for watching.</p>"
         "<p><b>Remember:</b> monitoring is never free, so agency problems remain.</p>",
)

statisk(
    "gov-l04", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about the conflicts between CEOs and shareholders listed in lecture 5 and the proposed fix.",
        "The conflicts are private cost of effort, personal use of company resources and short-termism. The fix is to "
        "align interests. Ask which conflict a pay plan with no link to results creates.",
        "<p><b>Step 1: the incentive.</b> What does the CEO gain from working hard under this contract?</p>"
        "<p><b>Step 2: the fix.</b> What kind of pay would change that?</p>",
    ),
    q="<p>The board of Sunnfjord Hotels pays its CEO a fixed salary of 1 million kroner a year, whatever the results. The "
      "lecturer used this kind of example to explain one of the conflicts between CEOs and shareholders. Which conflict "
      "and what fix does lecture 5 propose?</p>",
    alternativer=[
        R("Effort is privately costly to the CEO; tie pay to shares, options or EBIT"),
        F("The CEO may use company resources for himself; ban all perks",
          "Perks such as private jets are a different conflict. A fixed salary is about effort."),
        F("The CEO is more short-termist than shareholders; shorten his contract",
          "Short-termism is a different conflict and a shorter contract would make it worse."),
        F("Effort is privately costly to the CEO; raise the fixed salary",
          "A higher fixed salary still does not depend on results, so it does not change the incentive."),
    ],
    kort="<p><b>Private cost of effort; align interests.</b> With pay fixed whatever happens, working hard brings the CEO "
         "nothing. Equity or EBIT-linked pay ties his reward to results.</p>",
    full="<p><b>The concept.</b> Lecture 5 lists three conflicts between CEOs and shareholders: effort is privately costly, "
         "the CEO may use company resources for personal benefit and the CEO may be more short-termist than "
         "shareholders. The solution is to align the interests, for example with stocks or options, or with pay "
         "conditional on EBIT.</p>"
         "<p><b>The class example.</b> The lecturer's CEO is paid the same amount every year regardless of how he does. "
         "Then it is not in his interest to work hard, or at all. Governance exists to make sure that money is not "
         "wasted.</p>"
         "<p><b>The usual mix-up.</b> Thinking a higher salary motivates. Only pay that moves with results changes the "
         "incentive.</p>"
         "<p><b>Remember:</b> effort is costly to the agent, so pay must depend on results.</p>",
)

statisk(
    "gov-l05", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about Akerlof's lemon problem, which the lecturer worked through step by step in lecture 5.",
        "Buyers who cannot see quality pay the average value of the cars offered. Sellers whose cars are worth more than "
        "that price withdraw. Then buyers recompute the average.",
        "<p><b>Step 1: the first price.</b> Compute the average of all cars and see who withdraws.</p>"
        "<p><b>Step 2: repeat.</b> Recompute the average of what is left and see who withdraws next.</p>",
    ),
    q="<p>In a used-car market only sellers know quality. A third of the cars are worth 10, a third 5 and a third 0 and "
      "buyers pay only the average value of the cars still on offer. Following the lecturer's walk-through of Akerlof's "
      "lemon problem, where does the market end up?</p>",
    alternativer=[
        R("Only worthless cars are offered, so the market fails"),
        F("All cars trade at the average price of 5",
          "At a price of 5 the owners of the best cars would rather keep them, so they leave the market."),
        F("Only the cars worth 5 and 0 trade, at a price of 2.5",
          "At 2.5 the owners of the middle cars also lose by selling, so they leave as well."),
        F("Owners of worthless cars leave, so average quality rises",
          "It runs the other way: the best cars leave first because the average price is too low for them."),
    ],
    kort="<p><b>The market unravels.</b> The price falls to 5, the best cars leave, the price falls to 2.5, the middle "
         "cars leave and only lemons remain.</p>",
    full="<p><b>The concept.</b> Adverse selection happens before the transaction: hidden information is exploited. "
         "Akerlof (1970) is the classic case.</p>"
         "<p><b>The walk-through.</b> The lecturer used three qualities of car. Buyers pay the average value: here "
         "(10 + 5 + 0) / 3 = 5. Owners of cars worth 10 will not sell for 5, so they withdraw. Rational buyers expect "
         "this and recompute: only cars worth 5 and 0 remain, so the average is 2.5. Now owners of the middle cars "
         "withdraw too. Only worthless cars are left and the market fails.</p>"
         "<p><b>The usual mix-up.</b> Stopping after the first round. Buyers keep adjusting and each round drives out "
         "the best remaining cars.</p>"
         "<p><b>Remember:</b> under adverse selection the good quality leaves first and the market can collapse.</p>",
)

statisk(
    "gov-l06", tema="governance", type="begrep",
    hjelp=hjelp3(
        "This is about the two examples of moral hazard in lecture 5.",
        "Moral hazard happens after a contract: a party changes behaviour when others bear the risk. Debt overhang means "
        "passing up good projects; asset substitution means switching to riskier ones.",
        "<p><b>Step 1: timing.</b> Did the change happen before or after the loan?</p>"
        "<p><b>Step 2: the behaviour.</b> Did the firm skip a project or swap a safe one for a risky one?</p>",
    ),
    q="<p>Havbris Shipping has just borrowed heavily from its bank. It now drops a safe project and picks a riskier one "
      "with a lower expected return: if the gamble pays off the owners keep the gain; if it fails the bank bears much of "
      "the loss. Which concept from lecture 5 is this?</p>",
    alternativer=[
        R("Asset substitution, a form of moral hazard"),
        F("Debt overhang, a form of moral hazard",
          "Debt overhang means passing up a good project because creditors would get the gain. Here the firm swaps projects."),
        F("The lemons problem, a form of adverse selection",
          "The lemons problem is hidden quality before a sale. This change happens after the loan."),
        F("Asset substitution, a form of adverse selection",
          "The switch happens after the contract, so it is not adverse selection."),
    ],
    kort="<p><b>Asset substitution, which is moral hazard.</b> After borrowing, owners switch to riskier assets, keeping "
         "the upside while creditors bear the downside.</p>",
    full="<p><b>The concept.</b> Moral hazard occurs after a transaction: individuals alter their behaviour when their "
         "risk-taking is borne by others. Lecture 5 gives two corporate finance examples. In debt overhang, a heavily "
         "indebted firm passes up a positive NPV project because most of the gain would go to creditors, which leads to "
         "underinvestment. In asset substitution, the firm switches to a high-risk project even when a low-risk one "
         "would give a higher return, as the lecturer put it.</p>"
         "<p><b>The case.</b> Havbris swaps a safe project for a riskier, worse one right after borrowing. Owners keep "
         "the gain if it works; the bank bears much of the loss if not.</p>"
         "<p><b>The usual mix-up.</b> Calling every debt problem debt overhang. Overhang is about not investing, "
         "substitution about investing in too much risk.</p>"
         "<p><b>Remember:</b> after the loan, a swap to more risk is asset substitution.</p>",
)

statisk(
    "gov-l07", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about board leadership, one of the governance practices listed in lecture 5.",
        "The practices fall under board monitoring, compensation, shareholder rights, corporate culture and "
        "transparency. Ask which heading deals with who chairs the board.",
        "<p><b>Step 1: the problem.</b> Why is it a problem if the person being overseen leads the overseers?</p>"
        "<p><b>Step 2: the fix.</b> What does lecture 5 recommend and what is the fallback?</p>",
    ),
    q="<p>At Vesterålen Seafood the CEO also chairs the board that is meant to oversee her. The lecturer called this CEO "
      "duality. Which governance practice from lecture 5 addresses it?</p>",
    alternativer=[
        R("Separate the roles, or else appoint a lead independent director"),
        F("Avoid dual-class shares, so that every share carries one vote",
          "That protects shareholder rights. It does not change who leads the board."),
        F("Pay the CEO in options, so her interests follow the share price",
          "Equity pay aligns incentives but leaves her overseeing herself."),
        F("Adopt a whistleblowing procedure as part of corporate culture",
          "Whistleblowing helps uncover wrongdoing but does not fix the board's leadership."),
    ],
    kort="<p><b>CEO not chair, otherwise a lead independent director.</b> A CEO who chairs the board oversees her own "
         "work, which gives her too much power.</p>",
    full="<p><b>The practice.</b> Under board monitoring, lecture 5 lists board leadership: the CEO should not also be "
         "chair and if she is, the board should have a lead independent director. The list continues with board "
         "independence, diversity and committees.</p>"
         "<p><b>The lecturer's explanation.</b> If the CEO is simultaneously chair, she is still overseeing what the "
         "managers, herself included, are doing. That gives the CEO a lot of power, which is not what we want to see "
         "from a governance perspective. Independent directors who are not also executives add a check.</p>"
         "<p><b>The usual mix-up.</b> Reaching for shareholder rights or pay. Those are other headings; CEO duality is "
         "about the board's leadership.</p>"
         "<p><b>Remember:</b> split CEO and chair, or add a lead independent director.</p>",
)

statisk(
    "gov-l08", tema="governance", type="begrep",
    hjelp=hjelp3(
        "This is about the board committees listed under board monitoring in lecture 5.",
        "Lecture 5 names three committees: remuneration, audit and nominating. Match each to what it oversees: pay, "
        "reports or the choice of new directors.",
        "<p><b>Step 1: the report.</b> Which committee checks the firm's reporting?</p>"
        "<p><b>Step 2: the rest.</b> Which designs pay and which proposes new directors?</p>",
    ),
    q="<p>A board wants one committee to check the annual report before it is published, another to design the CEO's pay "
      "plan and a third to propose who should join the board next. Which committees does lecture 5 name for these three "
      "tasks, in that order?</p>",
    alternativer=[
        R("Audit, remuneration, nominating"),
        F("Remuneration, audit, nominating",
          "The first two are swapped: pay belongs to remuneration, reports to audit."),
        F("Nominating, remuneration, audit",
          "Nominating proposes directors. It does not check the annual report."),
        F("Audit, nominating, remuneration",
          "The last two are swapped: nominating chooses directors, remuneration designs pay."),
    ],
    kort="<p><b>Audit, remuneration, nominating.</b> Audit checks reports, remuneration designs executive pay, nominating "
         "proposes future directors.</p>",
    full="<p><b>The practice.</b> Board committees are part of board monitoring in lecture 5. The lecturer explained what "
         "directors do when they sit on each one: the remuneration committee designs the executive compensation plan, "
         "the audit committee checks the reports and disclosures the company publishes and the nominating committee "
         "decides who will be nominated as the next director. In the Starbucks case she also pointed to an impact "
         "committee overseeing sustainability.</p>"
         "<p><b>Why it matters.</b> Committees let independent directors oversee the areas where managers' interests "
         "most often clash with owners': their own pay, the numbers they report and who sits on the board that "
         "monitors them.</p>"
         "<p><b>The usual mix-up.</b> Swapping audit and remuneration.</p>"
         "<p><b>Remember:</b> audit for reports, remuneration for pay, nominating for directors.</p>",
)

statisk(
    "gov-l09", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about the forces that keep finance as usual in place, from lecture 5.",
        "Lecture 5 lists three forces: lobbying by incumbents, frictions in the relationship between firms and the "
        "people who own them and investors' behavioural biases. Ask which one is about managers' own preferences.",
        "<p><b>Step 1: whose behaviour.</b> Is the friction with managers, with investors' psychology or with politics?</p>"
        "<p><b>Step 2: the force.</b> Match it to the list.</p>",
    ),
    q="<p>Explaining why firms are slow to act on climate risk despite a sharp rise in climate litigation, the lecturer "
      "said managers may prefer \"a quiet life\": changing strategy takes effort that they bear privately. Which force "
      "that keeps finance as usual in place does this belong to?</p>",
    alternativer=[
        R("Agency problems between companies and investors"),
        F("Behavioural biases of investors, such as herding",
          "Herding and chasing returns are investors' biases. The quiet life is a manager's preference."),
        F("Lobbying by incumbent companies",
          "Lobbying is about influencing policy, not about managers avoiding effort inside the firm."),
        F("Incomplete contracts that cannot list every case",
          "Incomplete contracts are a challenge of finance as usual, but not one of the three forces listed."),
    ],
    kort="<p><b>Agency problems.</b> A manager who bears the effort of change privately prefers the status quo, even when "
         "investors want action.</p>",
    full="<p><b>The concept.</b> Lecture 5 asks how to go from understanding externalities to acting on them. Three forces "
         "push to maintain the status quo: lobbying by incumbent companies, agency problems between companies and "
         "investors and investors' behavioural biases such as chasing returns and herding.</p>"
         "<p><b>The class example.</b> Showing the rise in climate change litigation (Setzer and Higham, LSE), the "
         "lecturer asked what stops firms from internalising the risk. One answer was the quiet life: effort is privately "
         "costly to the CEO, so doing nothing is in his interest. That is the CEO-shareholder conflict from the start of "
         "the lecture.</p>"
         "<p><b>The usual mix-up.</b> Choosing behavioural biases. Those describe investors who keep buying brown stocks "
         "because they still perform.</p>"
         "<p><b>Remember:</b> the quiet life is an agency problem.</p>",
)

statisk(
    "gov-l10", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about the governance challenges of each step from finance as usual towards the stakeholder model in lecture 5.",
        "The lecturer placed conflicts between shareholders and stakeholders under one model and conflicts among "
        "stakeholders under the next. Ask which groups conflict in this case.",
        "<p><b>Step 1: the groups.</b> Who loses if the CEO protects the workers near headquarters?</p>"
        "<p><b>Step 2: the model.</b> Which model lists that kind of conflict as a challenge?</p>",
    ),
    q="<p>The lecturer cited evidence that CEOs are less likely to divest units or lay off workers near the firm's "
      "headquarters, even when it would raise shareholder value, perhaps because they know those workers. Under which "
      "model did she place this as a governance challenge?</p>",
    alternativer=[
        R("SF 1.0: it fails to resolve conflicts between shareholders and stakeholders"),
        F("Finance as usual: major externalities are not fully reflected in public policy",
          "The case is not about externalities and policy. It is about workers against shareholders."),
        F("SF 2.0: there is no agreed way to measure integrated value",
          "Measurement is an SF 2.0 challenge, but this case is a conflict between owners and employees."),
        F("SF 1.0: the market already prices every new risk such as carbon",
          "Pricing of new risks belongs to the EMH and AMH debate, not to this conflict."),
    ],
    kort="<p><b>SF 1.0, the refined shareholder model.</b> It fails to resolve many conflicts of interest between "
         "shareholders and stakeholders, here owners against workers near headquarters.</p>",
    full="<p><b>The framework.</b> Lecture 5 walks up the typology. Finance as usual faces business ethics, public policy "
         "and incomplete contracts. The refined shareholder model (SF 1.0) leaves managers unaccountable, fails to "
         "resolve many conflicts between shareholders and stakeholders and struggles to measure social and "
         "environmental value. The stakeholder model (SF 2.0) must balance all stakeholders, adds subjectivity and must "
         "measure integrated value.</p>"
         "<p><b>The class example.</b> For the SF 1.0 conflict, the lecturer cited a paper: CEOs avoid divestitures "
         "and lay-offs near headquarters. Divesting may raise shareholder value, but it hurts employees the CEO feels "
         "responsible for. Shareholders and a stakeholder group conflict.</p>"
         "<p><b>The usual mix-up.</b> Putting it under SF 2.0. She used SF 2.0 for conflicts among stakeholders.</p>"
         "<p><b>Remember:</b> shareholders against stakeholders is the SF 1.0 challenge.</p>",
)

statisk(
    "gov-l11", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about the governance challenges of the stakeholder model (SF 2.0) in lecture 5.",
        "SF 2.0 must balance the interests of all stakeholders, which adds subjectivity and can raise agency costs. Ask "
        "who decides the weights in the case.",
        "<p><b>Step 1: the groups.</b> Which two stakeholder groups are in conflict?</p>"
        "<p><b>Step 2: the decision.</b> What does it mean that management alone sets the weights?</p>",
    ),
    q="<p>Elvebyen Paper adopts the SF 2.0 objective of maximising integrated value. Closing its old mill would improve the "
      "health of people living downstream but cost many local jobs. Management alone decides how to weigh the two "
      "groups. Which governance challenge of the stakeholder model does this show?</p>",
    alternativer=[
        R("Balancing stakeholders adds subjectivity, which can raise agency costs"),
        F("Only financial value enters the objective, so social value is ignored",
          "That describes finance as usual. Under SF 2.0 social and environmental value enter the objective."),
        F("Shareholders can no longer sell, so exit stops working as discipline",
          "Nothing in the case stops shareholders from selling. The problem is how managers weigh groups."),
        F("The share price already reflects the health damage, so no choice is needed",
          "That would be the efficient markets view. It does not remove the conflict between the groups."),
    ],
    kort="<p><b>Balancing stakeholders, with more subjectivity.</b> Managers decide how to weigh residents against workers, "
         "which leaves room for manipulation and higher agency costs.</p>",
    full="<p><b>The concept.</b> SF 2.0 optimises integrated value, so social and environmental value enter the objective. "
         "Lecture 5 lists its challenges: how to balance the interests of all stakeholders, increased subjectivity with "
         "the potential to raise agency costs and how to measure integrated value.</p>"
         "<p><b>The class example.</b> For SF 2.0 the lecturer moved from conflicts between shareholders and stakeholders "
         "to conflicts among stakeholders. Her example was antitrust: cartel investigations protect consumers but can "
         "trigger labour restructuring, so workers pay. Here residents and workers conflict in the same way.</p>"
         "<p><b>Why it matters.</b> The lecture's conclusion: defining the objective as stakeholder value can increase "
         "agency costs by adding subjectivity and room for manipulation.</p>"
         "<p><b>The usual mix-up.</b> Thinking a wider objective makes managers more accountable. It makes them less.</p>"
         "<p><b>Remember:</b> SF 2.0 must weigh stakeholders against each other and that weighing is subjective.</p>",
)

statisk(
    "gov-l12", tema="governance", type="fakta",
    hjelp=hjelp3(
        "This is about the study of ESG metrics in executive pay that the lecturer showed in lecture 5.",
        "The study counted how firms judge ESG performance (scores they define themselves or external ones) and which pay "
        "vehicle the metrics enter (annual bonus or long-term incentive plans).",
        "<p><b>Step 1: the judge.</b> Who usually measures the CEO's ESG performance?</p>"
        "<p><b>Step 2: the vehicle.</b> Is ESG mostly in annual or long-term pay?</p>",
    ),
    q="<p>The lecturer showed a study of firms that put ESG metrics into executive pay and pointed out how performance is "
      "judged and which part of pay is affected. Which pattern did it show?</p>",
    alternativer=[
        R("Most firms use self-evaluated scores and put ESG mainly in short-term pay"),
        F("Most firms use external ESG ratings and put ESG mainly in long-term pay",
          "Both halves are reversed: few firms use external scores and few use long-term plans."),
        F("Most firms use self-evaluated scores and put ESG mainly in long-term pay",
          "Far more firms put ESG in the annual bonus than in long-term incentive plans."),
        F("Most firms use external ESG ratings and put ESG mainly in short-term pay",
          "Only a small minority rely on scores defined and measured by external parties."),
    ],
    kort="<p><b>Self-evaluated and short-term.</b> Most firms judge ESG performance with scores they define themselves "
         "and most put ESG in the annual bonus rather than long-term plans.</p>",
    full="<p><b>The study.</b> The lecturer showed an accounting paper on ESG metrics in executive pay. The share of firms "
         "using them rose steeply over the decade. Carbon and other environmental metrics, safety and employee "
         "satisfaction were common.</p>"
         "<p><b>What she stressed.</b> How managers are judged: close to 900 firms rely on self-evaluation, metrics defined "
         "and measured by the firm and fewer than 100 on external evaluation. And which pay: more than 1,300 firms put "
         "ESG in short-term compensation and only about 300 in long-term plans.</p>"
         "<p><b>Why it matters.</b> Both patterns match the concerns on the next slide: short-term, tactical targets and a "
         "lack of transparency. They also explain why the Starbucks change towards long-term equity was an "
         "improvement.</p>"
         "<p><b>Remember:</b> ESG pay is mostly self-judged and short-term.</p>",
)

statisk(
    "gov-l13", tema="governance", type="paastand",
    hjelp=hjelp3(
        "This is about what the evidence on ESG-linked pay can and cannot show, as discussed in lecture 5.",
        "The regressions found a correlation between ESG pay and ESG ratings. Ask how strong it was and whether a "
        "correlation tells you which variable drives the other.",
        "<p><b>Step 1: strength.</b> Was the link strong or weak?</p>"
        "<p><b>Step 2: direction.</b> Could the causality run the other way?</p>",
    ),
    q="<p>A consultant tells a board: \"Firms with ESG-linked pay have better ESG ratings, so adding ESG to your CEO's pay "
      "will raise your rating.\" Why did the lecturer warn against this kind of conclusion?</p>",
    alternativer=[
        R("The link is weak and may run the other way: highly rated firms adopt ESG pay"),
        F("The study found that ESG-linked pay steadily lowers a firm's ESG rating over time",
          "The correlation found was weakly positive, not negative."),
        F("ESG pay was too rare in the sample to estimate any link at all",
          "A large and growing share of firms had ESG pay, so the link could be estimated."),
        F("The link is strong and causal, but only for firms in the US",
          "The lecturer said the link is weak and cannot be read as causal."),
    ],
    kort="<p><b>Weak and not causal.</b> The positive correlation is weak and firms that already have high ESG ratings may "
         "simply be more likely to adopt ESG pay.</p>",
    full="<p><b>The evidence.</b> Lecture 5 showed regressions of ESG ratings on ESG pay: a weakly positive correlation. "
         "The slide says it plainly: weak correlation between ESG pay and ESG performance, not causal.</p>"
         "<p><b>The lecturer's warning.</b> We cannot say that a firm which includes ESG in its pay scheme will therefore "
         "perform better on ESG. It can be vice versa: firms with higher ESG ratings may be more likely to put such "
         "metrics into executive pay. A correlation does not tell you the direction.</p>"
         "<p><b>Why it matters.</b> Together with the concerns about short-term targets, vague measures and low "
         "transparency, it means ESG pay is not proof of ESG performance.</p>"
         "<p><b>The usual mix-up.</b> Reading a positive correlation as proof that the tool works.</p>"
         "<p><b>Remember:</b> ESG pay and ESG ratings move together weakly; causality is unproven.</p>",
)

statisk(
    "gov-l14", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about the concerns with linking executive pay to climate performance, from lecture 5.",
        "The concerns are tactical short-term targets instead of strategic long-term goals, vague discretionary measures "
        "and lack of transparency. Compare how checkable the two disclosures are.",
        "<p><b>Step 1: compare.</b> Could an outsider tell whether each target was met?</p>"
        "<p><b>Step 2: the concern.</b> Name the weakness of the less checkable one.</p>",
    ),
    q="<p>The lecturer compared climate-linked bonus disclosures. Firm X ties the bonus to \"a robust ESG programme, "
      "including improving sustainability of company operations\". Firm Y ties it to a stated share of renewable "
      "electricity and a stated tonnage of CO<sub>2</sub> saved by customers. Which concern does Firm X illustrate?</p>",
    alternativer=[
        R("Vague discretionary measures that are hard to check"),
        F("Targets focused on strategic, long-term emission goals",
          "Strategic long-term goals are what critics want more of, not the concern."),
        F("Too much reliance on externally verified ratings",
          "Nothing in the disclosure points to external verification; the problem is the wording."),
        F("Pay that depends only on the share price",
          "The bonus is tied to an ESG programme, not to the share price."),
    ],
    kort="<p><b>Vague discretionary measures.</b> \"Improving sustainability\" cannot be measured, so nobody can tell "
         "whether the target was met. Firm Y's quantified targets can be checked.</p>",
    full="<p><b>The concerns.</b> Lecture 5 lists three criticisms of ESG-linked pay: targets concentrate on tactical, "
         "short-term goals such as operational efficiency rather than strategic long-term goals such as emissions "
         "reductions; they rely on vague discretionary measures such as \"improving sustainability\", sometimes mixed "
         "with other qualitative goals; and they lack transparency.</p>"
         "<p><b>The class example.</b> The lecturer compared Financial Times extracts from three firms' pay disclosures. "
         "Of the wording about \"improving sustainability of company operation\" she said she did not know what it means "
         "or how to measure anything against it. A disclosure with a renewable electricity share and tonnes of CO<sub>2</sub> "
         "saved was her good example, because it is quantitative.</p>"
         "<p><b>The usual mix-up.</b> Confusing vagueness with lack of transparency. Here the target is published but "
         "unmeasurable.</p>"
         "<p><b>Remember:</b> an ESG target must be measurable to discipline pay.</p>",
)

statisk(
    "gov-l15", tema="governance", type="tolkning",
    hjelp=hjelp3(
        "This is about the Starbucks pay case at the end of lecture 5.",
        "Starbucks changed where sustainability enters executive pay. Ask whether it disappeared or moved and from "
        "which kind of pay to which.",
        "<p><b>Step 1: the old design.</b> Where were the ESG goals before?</p>"
        "<p><b>Step 2: the new design.</b> Where are they now and over what horizon?</p>",
    ),
    q="<p>An analyst compares Starbucks' executive pay in 2023 and 2024. In 2023 the annual cash bonus listed ESG goals "
      "separately; in 2024 they are gone from the bonus. He concludes that Starbucks has dropped ESG from executive "
      "pay. Why did the lecturer say this reading is wrong?</p>",
    alternativer=[
        R("Sustainability became a three-year modifier of performance-based equity awards"),
        F("Sustainability moved into the CEO's fixed salary, which cannot be cut",
          "A fixed salary does not depend on results, so it could not carry a sustainability target."),
        F("The goals were replaced by an impact committee with a veto over strategy",
          "The board committee existed already and has no such veto. The goals moved within pay."),
        F("The ESG goals were moved to the bonuses of store managers instead",
          "The change concerned the executives' own pay, not store managers."),
    ],
    kort="<p><b>It moved, it did not disappear.</b> Sustainability left the short-term cash bonus and became a three-year "
         "modifier of performance-based equity awards.</p>",
    full="<p><b>The case.</b> In 2023 Starbucks' annual bonus plan listed ESG goals separately, with detailed benchmarks "
         "such as the number of certified greener stores. In 2024 the lecturer warned that at first sight it may look "
         "like Starbucks was ditching ESG. It was not: sustainability became a three-year modifier of executives' "
         "performance-based equity awards, paid in shares instead of a cash bonus. She called it an improvement.</p>"
         "<p><b>Why it is an improvement.</b> It answers the first concern about ESG pay, short-term tactical targets "
         "and follows the guideline of lengthening executives' horizons.</p>"
         "<p><b>The usual mix-up.</b> Reading the removal from the bonus as removal from pay.</p>"
         "<p><b>Remember:</b> Starbucks moved sustainability from short-term cash to long-term equity.</p>",
)

# ======================================================== FORRETNINGSMODELL (L6)

statisk(
    "bm-l01", tema="forretningsmodell", type="paastand",
    hjelp=hjelp3(
        "This is about how sustainability affects the parts of free cash flow, the walk-through that opened lecture 6.",
        "Free cash flow depends on revenue, margins, the tax rate, capital expenditure, net working capital and "
        "depreciation. Check for each event which part moves and in which direction.",
        "<p><b>Step 1: the part.</b> For each event, name the line of the formula it hits.</p>"
        "<p><b>Step 2: the sign.</b> Does free cash flow go up or down?</p>",
    ),
    q="<p>Lecture 6 opened with the free cash flow formula and showed how sustainability can hit each of its parts. Which "
      "pairing of an event with its effect matches her walk-through?</p>",
    alternativer=[
        R("A new carbon tax raises the tax the firm pays, lowering free cash flow"),
        F("A consumer boycott raises capital expenditure, lowering free cash flow",
          "A boycott hits revenue, not investment spending."),
        F("Buying low-emission machines lowers capital expenditure now, raising free cash flow",
          "New machines raise capital expenditure today, which lowers free cash flow now."),
        F("Holding extra inventory against climate shocks lowers working capital, raising free cash flow",
          "More inventory raises net working capital, which ties up cash and lowers free cash flow."),
    ],
    kort="<p><b>Carbon tax and the tax line.</b> A carbon tax raises what the firm pays in tax, so less of its profit "
         "becomes free cash flow.</p>",
    full="<p><b>The goal.</b> Lecture 6 aims to assess a company's ability to sustainably generate free cash flows, the "
         "first stage of ESG integration for valuation.</p>"
         "<p><b>The walk-through.</b> The lecturer took the formula part by part. Revenue: poor sustainability can bring "
         "consumer boycotts. Margin: new low-carbon technology can raise costs now and lower them later. Tax: carbon taxes "
         "and rules on emissions and waste. Capital expenditure: investing in machines that cut emissions raises it "
         "today. Net working capital: climate shocks may force higher inventories. Depreciation: climate damage can "
         "change how fast physical assets lose value.</p>"
         "<p><b>The usual mix-up.</b> Getting the sign of investment and working capital wrong. Spending more on either "
         "lowers free cash flow now.</p>"
         "<p><b>Remember:</b> sustainability reaches value through each line of free cash flow.</p>",
)

statisk(
    "bm-l02", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about the sources of competitive advantage in lecture 6 (Porter).",
        "The four sources are resources, knowledge, human capital and culture and networks or access. Ask which one a "
        "production technology belongs to.",
        "<p><b>Step 1: the asset.</b> What exactly did Oatly have that rivals lacked?</p>"
        "<p><b>Step 2: the source.</b> Match it to the four sources.</p>",
    ),
    q="<p>In the 1990s Oatly had a technology for producing oat drinks that rivals did not have, which made it the first "
      "mover in the market. Which source of competitive advantage in lecture 6's list is this?</p>",
    alternativer=[
        R("Knowledge, such as technology and processes"),
        F("Resources, such as natural resources and data",
          "Oats are freely available to rivals. The edge lay in how to process them."),
        F("Human capital and corporate culture",
          "The advantage described is a production technology, not the staff or the culture."),
        F("Networks and access, such as regulation and scale",
          "Oatly was small at the start; its edge did not come from scale, regulation or access."),
    ],
    kort="<p><b>Knowledge.</b> A production technology that rivals lack is an advantage in knowledge: technology and "
         "processes.</p>",
    full="<p><b>The concept.</b> Lecture 6 lists four sources of competitive advantage: resources (natural resources, "
         "data), knowledge (technology, processes), human capital and culture and networks or access (regulation, "
         "switching costs, scale).</p>"
         "<p><b>The case.</b> The lecturer said Oatly had the technology to produce oat milk in the 1990s and other firms "
         "did not, which allowed it to become the first mover. That is knowledge. It is also one of the key resources "
         "and processes in Johnson et al.'s three components of a business model.</p>"
         "<p><b>The catch.</b> Knowledge can spread. Large beverage producers later got the technology and entered with "
         "lower costs, so the edge shrank.</p>"
         "<p><b>The usual mix-up.</b> Calling it a natural resource. The raw material is common; the know-how was not.</p>"
         "<p><b>Remember:</b> a technology edge is knowledge and it lasts only until rivals catch up.</p>",
)

statisk(
    "bm-l03", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about Porter's generic strategies, shown as a two-by-two matrix in lecture 6.",
        "One axis is market scope: the entire market or a segment. The other is the source of advantage: cost or "
        "differentiation.",
        "<p><b>Step 1: scope.</b> Does Oatly serve the whole beverage market or one part?</p>"
        "<p><b>Step 2: advantage.</b> Does it win on low cost or on being different?</p>",
    ),
    q="<p>Using Porter's matrix of market scope against competitive advantage, the lecturer placed Oatly in one of four "
      "boxes: it serves only the oat-drink part of the beverage market and competes by being different rather than "
      "cheap. Which box?</p>",
    alternativer=[
        R("Differentiation focus"),
        F("Cost leadership",
          "Cost leadership means the lowest cost in the entire market. Oatly neither had the lowest cost nor served everyone."),
        F("Cost focus",
          "Oatly targets a segment, but it did not compete on cost."),
        F("Broad differentiation",
          "Oatly is different, but it serves one segment, not the entire market."),
    ],
    kort="<p><b>Differentiation focus.</b> A segment of the market (oat products) and an advantage built on being "
         "different, not on cost.</p>",
    full="<p><b>The matrix.</b> Porter's competitive position combines market scope (entire market or a segment) with the "
         "source of advantage (costs or differentiation): cost leadership, differentiation, cost focus and "
         "differentiation focus.</p>"
         "<p><b>The case.</b> The lecturer said Oatly occupies one segment, oat products, not the whole beverage market. "
         "It is not, or not yet, trying to win on cost. It differentiates, with a wide product range, a cool brand and "
         "sustainability credentials. A firm that does not earn margins through efficient costs must earn them by making "
         "its product different.</p>"
         "<p><b>The twist.</b> When cheaper rivals entered, Oatly had to cut costs too, or its margin would be "
         "squeezed.</p>"
         "<p><b>The usual mix-up.</b> Choosing broad differentiation. Oatly's scope is a segment.</p>"
         "<p><b>Remember:</b> segment plus being different is differentiation focus.</p>",
)

statisk(
    "bm-l04", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about how competition changed Oatly's position and strategy in lecture 6.",
        "A differentiated product earns a margin only while rivals cannot match it. Ask what happens to the margin when "
        "larger firms enter with lower costs and how the firm must respond.",
        "<p><b>Step 1: the entry.</b> What did the new entrants do better?</p>"
        "<p><b>Step 2: the response.</b> What did Oatly's later strategy priorities focus on?</p>",
    ),
    q="<p>As oat drinks took off, large beverage producers entered the market and produced oat drinks more cheaply than "
      "Oatly. According to lecture 6, what did this do to Oatly's strategy?</p>",
    alternativer=[
        R("Margin pressure pushed Oatly to cut costs as well as differentiate"),
        F("Oatly raised its prices, since the entrants proved demand was strong",
          "Cheaper rivals make price rises harder, not easier. Oatly lost market share instead."),
        F("Oatly left oat drinks to focus only on frozen desserts",
          "Oatly widened its range but kept its core drinks; it did not leave the market."),
        F("Nothing changed, since its brand created high switching costs",
          "Shoppers could switch easily to cheaper oat drinks. The brand did not keep rivals out."),
    ],
    kort="<p><b>Margin pressure forced cost cutting.</b> Cheaper entrants squeezed Oatly's margin, so its strategy turned "
         "to cost efficiency alongside differentiation.</p>",
    full="<p><b>The story.</b> In lecture 6 the lecturer called it a blessing that turned into a curse. Demand for Oatly was "
         "so strong that large beverage firms saw the opportunity, got the technology and entered. They were even better "
         "at reducing the cost of producing oat milk and Oatly lost market share.</p>"
         "<p><b>The response.</b> Instead of only differentiating, Oatly had to cut costs, or its margin would be "
         "completely suppressed. Its later reports promised to stay aggressive on cost management: reduce the cost of "
         "goods sold, cut overhead and find more savings. Cost efficiency topped its strategy priorities.</p>"
         "<p><b>The lesson.</b> A brand and a head start are an advantage only while switching costs, scale or access "
         "keep rivals out.</p>"
         "<p><b>Remember:</b> when rivals can copy the product, the margin is under pressure and cost matters.</p>",
)

statisk(
    "bm-l05", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about the four economic characteristics of intangibles (Haskel and Westlake, 2017) in lecture 6.",
        "Intangibles are a sunk cost, generate spillovers, are often scalable and tend to have synergies with each "
        "other. Ask which one describes two intangibles making each other more valuable.",
        "<p><b>Step 1: the two intangibles.</b> Which two does the case combine?</p>"
        "<p><b>Step 2: the effect.</b> Does the value leak to others, copy cheaply or grow when combined?</p>",
    ),
    q="<p>Lindås Analytics finds that its proprietary data are worth far more since it hired a team of skilled data "
      "scientists and the team is far more productive because it works on those data. Which of Haskel and Westlake's "
      "characteristics of intangibles does this show?</p>",
    alternativer=[
        R("They tend to have synergies with each other"),
        F("They represent a sunk cost",
          "Sunk cost is about losing the outlay if a project fails. Nothing failed here."),
        F("They generate spillovers",
          "Spillovers are benefits that leak to others. Here the extra value stays inside the firm."),
        F("They are often scalable",
          "Scalability means using the same intangible many times at low extra cost, not two intangibles combining."),
    ],
    kort="<p><b>Synergies.</b> Data and human capital each become more valuable together than apart.</p>",
    full="<p><b>The concept.</b> Haskel and Westlake (2017) list four economic characteristics of intangibles. The lecturer "
         "explained each. Sunk cost: a failed machine can be sold for something, a failed innovation often for nothing. "
         "Spillovers: like the positive externality of innovation in lecture 3. Scalable: software can be copied and sold "
         "again at little extra cost. Synergies: different intangibles complement each other and her example was that "
         "human capital complements a firm's innovation or technology.</p>"
         "<p><b>The case.</b> Lindås's data and its data scientists raise each other's value. That is synergy.</p>"
         "<p><b>Why it matters.</b> Much of what sustainability changes, such as know-how and employee motivation, consists "
         "of intangible resources that do not appear on the balance sheet.</p>"
         "<p><b>The usual mix-up.</b> Confusing synergies with spillovers. Spillovers benefit others; synergies benefit "
         "the combination.</p>"
         "<p><b>Remember:</b> intangibles are worth more together.</p>",
)

statisk(
    "bm-l06", tema="forretningsmodell", type="fakta",
    hjelp=hjelp3(
        "This is about the study of employee satisfaction and stock returns shown in the intangibles part of lecture 6.",
        "Edmans followed the firms on a public list of the best places to work and asked whether their returns "
        "beat benchmarks after adjusting for risk.",
        "<p><b>Step 1: the direction.</b> Did the listed firms do better or worse than benchmarks?</p>"
        "<p><b>Step 2: the meaning.</b> What does that say about how the market values employee satisfaction?</p>",
    ),
    q="<p>In the intangibles part of lecture 6, the lecturer showed a study by Edmans (2011) of the firms on the \"100 Best "
      "Companies to Work For\" list. What did it find?</p>",
    alternativer=[
        R("Higher abnormal returns: treating staff well created value for shareholders"),
        F("Lower returns, since generous treatment of staff is a pure cost to the shareholders",
          "The returns were higher, not lower. Treating staff well paid off for shareholders."),
        F("Normal returns, since the list was public and its value was already in the price",
          "The listed firms beat their benchmarks even though the list was public."),
        F("Lower wages, since staff accept less pay to work at the listed firms",
          "That is the wage experiment from lecture 4. This study measured stock returns."),
    ],
    kort="<p><b>Higher abnormal returns.</b> Firms with high employee satisfaction outperformed their benchmarks, so treating "
         "staff well created value for shareholders.</p>",
    full="<p><b>The study.</b> Edmans (2011), by the author of Grow the Pie, as the lecturer pointed out, studied the "
         "\"100 Best Companies to Work For\". These firms earned significantly higher abnormal returns than benchmarks. "
         "In class the lecturer drew the plain lesson: treating the workforce well generates value and investors value it. "
         "The paper itself adds a sharper point: because the list was public and the returns were still abnormal, the "
         "stock market did not fully value employee satisfaction in advance.</p>"
         "<p><b>Why it is in lecture 6.</b> Employee satisfaction is an intangible resource: it creates value but does not "
         "appear on the balance sheet. The lecturer also linked it to competitive advantage through human capital and "
         "culture: workers want employers who treat them with respect.</p>"
         "<p><b>The usual mix-up.</b> Thinking good treatment of staff only costs shareholders. Here it went with higher "
         "returns, which is pie-growing in practice.</p>"
         "<p><b>Remember:</b> happy employees, higher abnormal returns.</p>",
)

statisk(
    "bm-l07", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about the ESG megatrends affecting companies, shown in three pillars in lecture 6.",
        "The three pillars cover digital change, energy and ecological change and social change. Ask which pillar "
        "contains cyber security.",
        "<p><b>Step 1: the risk.</b> What kind of risk caused the empty shelves?</p>"
        "<p><b>Step 2: the pillar.</b> Which pillar lists it?</p>",
    ),
    q="<p>The lecturer told of a supermarket chain whose systems were hacked: its shelves stood empty for about a week, at "
      "great cost to the company. Which of the three ESG megatrend pillars she presented does this risk belong to?</p>",
    alternativer=[
        R("The digital transition"),
        F("The energy and ecological transition",
          "That pillar covers climate change, clean energy and pollution, not cyber attacks."),
        F("The sociological transition",
          "That pillar covers ageing, inequality and consumer preferences, not cyber attacks."),
        F("The governance transition",
          "There is no governance pillar among the three megatrends shown."),
    ],
    kort="<p><b>The digital transition.</b> Cyber and data security sit in the digital pillar, next to e-commerce and AI.</p>",
    full="<p><b>The framework.</b> Lecture 6 showed three pillars of megatrends that create risks and opportunities for "
         "companies and their stakeholders: the digital transition (new technologies, cyber and data security, "
         "e-commerce, automation and AI), the energy and ecological transition (climate change, energy transition, "
         "pollution, biodiversity, circular economy) and the sociological transition (ageing population, inequality, "
         "urbanisation, changing consumer preferences).</p>"
         "<p><b>The class story.</b> The lecturer told two personal stories: a colleague stranded for a night after his "
         "phone provider was hacked and her own supermarket in London with empty shelves for about a week after an "
         "attack, which cost the company a fortune. Firms must build such risks into operations and valuation, or "
         "investors will price them in.</p>"
         "<p><b>Remember:</b> cyber risk is part of the digital transition megatrend.</p>",
)

statisk(
    "bm-l08", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about what a strategy must contain according to Hambrick and Fredrickson, applied to Oatly in lecture 6.",
        "The five elements are arenas, vehicles, differentiators, staging and economic logic. Ask which element answers "
        "how the firm wins customers against rivals.",
        "<p><b>Step 1: the behaviour.</b> What is Oatly doing with its image and packaging?</p>"
        "<p><b>Step 2: the element.</b> Which of the five questions does that answer?</p>",
    ),
    q="<p>Oatly presented itself as the cool new product, with playful packaging that stood out on the shelf. In Hambrick "
      "and Fredrickson's (2001) list of what a strategy must contain, which element does this describe?</p>",
    alternativer=[
        R("Differentiators: how the company can win in the marketplace"),
        F("Arenas: in which markets the company will be active",
          "Arenas is the choice of market. Image and packaging are about winning within it."),
        F("Vehicles: how the company will get there",
          "Vehicles are the means of entry, such as buying a firm or building a sales force. Packaging is how it stands out."),
        F("Economic logic: how the company is going to obtain its returns",
          "Economic logic is about how the firm earns its returns, such as through cost or price."),
    ],
    kort="<p><b>Differentiators.</b> A distinctive brand and packaging answer how the company can win in the "
         "marketplace.</p>",
    full="<p><b>The framework.</b> Hambrick and Fredrickson (2001): arenas (which markets), vehicles (how to get there), "
         "differentiators (how to win in the marketplace), staging (speed and sequence of moves) and economic logic (how "
         "returns are obtained).</p>"
         "<p><b>Oatly in class.</b> The lecturer applied each element. Arena: the oat-product market. Vehicle: the "
         "route into each new market. Differentiators: it presented itself as the new cool "
         "product, with distinctive packaging that signalled innovation. Staging: how fast to move. Economic logic: her "
         "slide of Oatly's later priorities showed a turn to cost efficiency as entrants pushed margins down.</p>"
         "<p><b>The usual mix-up.</b> Confusing vehicles with differentiators. Vehicles are the route in; "
         "differentiators are why customers choose you.</p>"
         "<p><b>Remember:</b> how you win against rivals is your differentiator.</p>",
)

statisk(
    "bm-l09", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "This is about the DuPont decomposition of ROE and a known error on the lecture 6 slide.",
        "ROE is net profit margin times sales divided by assets times assets divided by equity. Ask whether the middle "
        "ratio contains any profit.",
        "<p><b>Step 1: the ratio.</b> Write out the numerator and denominator of the ratio.</p>"
        "<p><b>Step 2: the name.</b> A ratio with no profit in it cannot be a return.</p>",
    ),
    q="<p>For 2021, Oatly had revenue of 0.6 and assets of 1.6 (USD billion). The lecture slide called the ratio 0.38 "
      "\"return on assets\" and the lecturer remarked that it looked positive, as if everything seemed fine. What does "
      "0.38 actually measure?</p>",
    alternativer=[
        R("Asset turnover: sales per dollar of assets, with no profit"),
        F("Return on assets: net profit per dollar of assets",
          "Oatly had a net loss, so its true return on assets was negative. This ratio uses sales."),
        F("Financial leverage: assets per dollar of equity",
          "Leverage divides assets by equity. This ratio divides revenue by assets."),
        F("Net profit margin: net profit earned per dollar of sales revenue",
          "The margin divides net profit by sales and was negative for Oatly."),
    ],
    kort="<p><b>Asset turnover.</b> Revenue divided by assets says how much the firm sells per dollar of assets. It contains "
         "no profit, so it says nothing about profitability.</p>",
    full="<p><b>The decomposition.</b> ROE = (net profit / sales) × (sales / assets) × (assets / equity): net profit margin "
         "× asset turnover × financial leverage. The sales and assets terms cancel.</p>"
         "<p><b>The slide error.</b> The lecture 6 slide labels the middle ratio \"return on assets\" and in class the "
         "lecturer said it looked positive, so everything seemed fine, until you look at the margin. It is asset "
         "turnover. True return on assets is net profit / assets, which for 2021 is −0.2 / 1.6, about −13%.</p>"
         "<p><b>The real story.</b> Oatly's margin was negative in both years (−33% in 2021, −57% in 2022). With a negative "
         "margin, higher turnover and leverage make ROE more negative: −17% and −50%.</p>"
         "<p><b>Remember:</b> sales over assets is turnover, not a return.</p>",
)

statisk(
    "bm-l10", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about reading free cash flow as a value driver, using Oatly in lecture 6.",
        "Free cash flow is the cash left after the investment the business needs. The value-driver questions ask, if it is "
        "negative, whether an inflection point to positive is expected.",
        "<p><b>Step 1: the level.</b> Is the firm generating or using cash?</p>"
        "<p><b>Step 2: the trend.</b> What does a smaller deficit each year tell you and what does it not?</p>",
    ),
    q="<p>Oatly's free cash flow was negative in 2022, 2023 and 2024, but less negative each year, while its gross margin "
      "rose. How did the lecturer read this?</p>",
    alternativer=[
        R("Improving but still burning cash: no turn to positive free cash flow yet"),
        F("Proof of profitability, since gross margin already deducts all of the costs",
          "Gross margin comes before operating costs, interest and tax and free cash flow was still negative."),
        F("A warning sign, since a smaller deficit means investment has stopped",
          "A smaller deficit can come from better margins; the lecturer read the trend as reassuring."),
        F("Irrelevant, since valuation uses accounting profit rather than cash flow",
          "Lecture 6 builds valuation on free cash flow; its goal is sustainable free cash flow."),
    ],
    kort="<p><b>A reassuring trend, not a turnaround.</b> Free cash flow was negative every year but improving, in line with "
         "the higher gross margin.</p>",
    full="<p><b>The value driver.</b> The textbook questions in lecture 6 ask how much operating cash flow the firm generates, "
         "how much becomes free cash flow once the needed investment is paid and, if free cash flow is negative, whether "
         "an inflection point to positive is expected.</p>"
         "<p><b>The class reading.</b> The lecturer noted that the numbers in brackets were negative throughout, which is "
         "worrying, but less negative each year, consistent with the rising gross margin. Thinking positively, it is a "
         "reassuring trend. Oatly itself was aware and focused on cutting costs and boosting revenue growth.</p>"
         "<p><b>Caution.</b> A higher gross margin may come from higher revenue or lower cost of goods sold; she said "
         "there is not enough information to tell. And gross margin alone does not show a profit.</p>"
         "<p><b>Remember:</b> improving but negative free cash flow is progress, not yet sustainability.</p>",
)

statisk(
    "bm-l11", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about the three steps of stakeholder analysis in lecture 6.",
        "The steps are identify, categorise and prioritise. Each has its own tool: a full list, a grouping by type and "
        "position and an interest-power matrix.",
        "<p><b>Step 1: what she has.</b> Is the list of affected parties already done?</p>"
        "<p><b>Step 2: what she does now.</b> Is she grouping them or ranking them?</p>",
    ),
    q="<p>Following lecture 6, an analyst has listed everyone affected by a new ferry route. She now sorts them: crew and "
      "managers on one side; passengers, suppliers and the municipality on the other. Which step of stakeholder "
      "analysis is she doing?</p>",
    alternativer=[
        R("Categorise: internal versus external, grouped by type"),
        F("Identify: list all people, groups and organisations affected",
          "The list already exists. She is now sorting it."),
        F("Prioritise: place them in an interest-power matrix",
          "Sorting into inside and outside the firm does not rank them by interest and power."),
        F("Impact mapping: record how the firm helps or hurts each one",
          "The impact map records goals and effects. Sorting by inside and outside is a different step."),
    ],
    kort="<p><b>Categorise.</b> Crew and managers are internal stakeholders; passengers, suppliers and the municipality are "
         "external.</p>",
    full="<p><b>The steps.</b> Lecture 6 sets out stakeholder analysis in three steps: identify all potential stakeholders, "
         "that is, people, groups or organisations affected by the product or project; categorise them, internal versus "
         "external and by type; prioritise them with an interest-power matrix.</p>"
         "<p><b>The class explanation.</b> The lecturer said there is no clear-cut answer to which groups matter most. For "
         "some firms suppliers are the most important, for others consumers or employees. What you can do is reason it "
         "through: first identify everyone, then categorise, for example employees as internal and suppliers as "
         "external and finally decide how the company will prioritise.</p>"
         "<p><b>The usual mix-up.</b> Calling any sorting \"prioritising\". Prioritising ranks by interest and power.</p>"
         "<p><b>Remember:</b> identify, categorise, prioritise.</p>",
)

statisk(
    "bm-l12", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "This is about the stakeholder impact map (Schoenmaker and Schramade, 2017) shown in lecture 6.",
        "The map is a table with one row per main stakeholder. Ask what its columns record about each stakeholder and "
        "about the company's effect on it.",
        "<p><b>Step 1: the stakeholder.</b> What does the map say about what each group wants?</p>"
        "<p><b>Step 2: the company.</b> What does it say about the company's effect?</p>",
    ),
    q="<p>The lecturer showed the textbook's stakeholder impact map for a social media company, with users, advertisers, "
      "shareholders, employees and governments. What does such a map record for each stakeholder?</p>",
    alternativer=[
        R("Its short- and long-term goals and how the company helps or hurts it"),
        F("Its voting power at the annual meeting and its share of the profits",
          "Voting and profit shares concern owners only. The map covers every stakeholder's goals."),
        F("Its financial materiality score under the SASB standard",
          "SASB scores issues, not stakeholders and the map is not a materiality rating."),
        F("Its interest and its power, so that it can be ranked against the others",
          "That is the interest-power matrix used to prioritise, a different tool."),
    ],
    kort="<p><b>Goals and effects.</b> The map lists the main stakeholders, their short- and long-term goals and how the "
         "company helps or hurts each one.</p>",
    full="<p><b>The tool.</b> The stakeholder impact map (Schoenmaker and Schramade, 2017) outlines the company's main "
         "stakeholders and their goals, short-term and long-term and analyses the way the company helps or hurts them.</p>"
         "<p><b>The class example.</b> The lecturer showed the textbook's map for a social media company with five groups: "
         "users, advertisers, shareholders, employees and governments. For each you think about the positive and "
         "negative impact the company has and the goals over short and long horizons. She then showed Oatly's own "
         "stakeholder table, with nine groups and the purpose and method of engagement for each and recommended the "
         "tool for the group project.</p>"
         "<p><b>Why it matters.</b> Where the map shows the firm hurting a stakeholder with power, you have a candidate for "
         "internalisation and a likely material issue.</p>"
         "<p><b>Remember:</b> the impact map shows goals and whether the firm helps or hurts.</p>",
)

statisk(
    "bm-l13", tema="forretningsmodell", type="tolkning",
    hjelp=hjelp3(
        "This is about reading a materiality matrix, using Unilever's example from lecture 6.",
        "A materiality matrix places each issue by its impact on the business and its impact on stakeholders. The most "
        "material issues score high on both.",
        "<p><b>Step 1: the axes.</b> What does each axis measure?</p>"
        "<p><b>Step 2: the corner.</b> Which issues sit high on both?</p>",
    ),
    q="<p>In Unilever's materiality matrix shown in lecture 6, farm animal welfare sits high on impact on stakeholders but "
      "lower on impact on the business, while agricultural sourcing, water and deforestation sit high on both. What does "
      "this tell an analyst?</p>",
    alternativer=[
        R("Sourcing, water and deforestation are the priority issues on both axes"),
        F("Animal welfare is the most material issue, since stakeholders care most about it",
          "One high score is not enough. The priority issues sit high on both axes."),
        F("Animal welfare can be ignored, since it has no impact on the business at all",
          "Lower impact is not zero and the issue still matters greatly to stakeholders."),
        F("The matrix ranks issues only by their effect on Unilever's share price",
          "One axis is the impact on stakeholders, so the matrix is not only about the share price."),
    ],
    kort="<p><b>The top-right corner is the priority.</b> Issues high on both impact on the business and impact on "
         "stakeholders, here sourcing, water and deforestation, are the most material.</p>",
    full="<p><b>The tool.</b> Firms often show their materiality assessment as a matrix. In Unilever's, the horizontal axis "
         "is impact on the business, from low to very high and the vertical axis is impact on stakeholders.</p>"
         "<p><b>The class reading.</b> The lecturer pointed to farm animal welfare: very important to stakeholders who care "
         "about animals, but not identified as a high impact on the business. In the top-right corner she pointed to "
         "agricultural sourcing, water and deforestation, high on both.</p>"
         "<p><b>The link.</b> This mirrors the two SASB questions: the potential to affect growth, cost or trust and how "
         "important the issue is to stakeholders. It also mirrors double materiality.</p>"
         "<p><b>The usual mix-up.</b> Ranking issues on one axis only.</p>"
         "<p><b>Remember:</b> high on both axes means most material.</p>",
)

statisk(
    "bm-l14", tema="forretningsmodell", type="begrep",
    hjelp=hjelp3(
        "This is about Rogers and Serafeim's pathways to materiality, shown in lecture 6.",
        "The pathway runs through five stages: a tolerated status quo, a catalyst, a reaction by NGOs and media, "
        "self-regulation by firms and finally regulation or innovation. Ask who is acting at this point.",
        "<p><b>Step 1: the actors.</b> Are firms, NGOs and media, or regulators moving?</p>"
        "<p><b>Step 2: the stage.</b> Match it to the five stages in order.</p>",
    ),
    q="<p>In Rogers and Serafeim's pathways to materiality, shown in lecture 6, NGOs and the media start attacking the firms "
      "that profit most from a harmful practice. Politicians stir but do not act yet and firms have not yet responded "
      "with self-regulation. Which stage is this?</p>",
    alternativer=[
        R("Stakeholder pressure"),
        F("Catalyst",
          "The catalyst is when some firms deviate to capture more rents or new information appears. NGOs and media are not yet reacting."),
        F("Company response",
          "In that stage firms try to regain trust through self-regulation, which has not happened yet here."),
        F("Regulatory response and innovation",
          "In the last stage new rules or innovation create a new equilibrium. Politicians have not acted yet."),
    ],
    kort="<p><b>Stakeholder pressure.</b> NGOs, media and other stakeholders react to the offending firms; the issue is "
         "becoming financially material for some companies.</p>",
    full="<p><b>The framework.</b> Rogers and Serafeim describe how a sustainability issue becomes financially material: "
         "status quo (misalignment tolerated, issue immaterial), catalyst (some firms deviate to capture rents, or new "
         "information appears), stakeholder pressure (NGOs and media react, the issue becomes material for some firms), "
         "company response (self-regulation, the first sign it could become material for the whole industry) and "
         "regulatory response and innovation (material for the entire industry).</p>"
         "<p><b>The class explanation.</b> The lecturer compared it to externalities: the problem exists but everyone turns "
         "a blind eye. Then some firms deviate, awareness grows, firms respond and finally laws force them to act.</p>"
         "<p><b>The usual mix-up.</b> Jumping to regulation. Pressure comes first.</p>"
         "<p><b>Remember:</b> materiality moves from status quo to regulation and stakeholder pressure is the middle "
         "stage.</p>",
)

statisk(
    "bm-l15", tema="forretningsmodell", type="paastand",
    hjelp=hjelp3(
        "This is about the governance part of a materiality analysis, discussed with Oatly's disclosure in lecture 6.",
        "A materiality analysis covers environmental, social and governance topics. Ask which set consists of policies on "
        "how the firm conducts itself.",
        "<p><b>Step 1: sort the sets.</b> Which set is environmental, which social, which financial?</p>"
        "<p><b>Step 2: the remaining set.</b> Check that it is about conduct and ethics.</p>",
    ),
    q="<p>The lecturer noted that Oatly's materiality disclosure says little on governance. Which set of topics did she list "
      "as typical governance items to add to a materiality analysis?</p>",
    alternativer=[
        R("Business ethics, a whistleblower policy and an anti-bribery policy"),
        F("Energy intensity, factory water use and the handling of waste and by-products",
          "These are the environmental topics Oatly already reports."),
        F("Health and safety, gender distribution and a co-worker index",
          "These are social topics from Oatly's disclosure."),
        F("Revenue growth, gross margin and free cash flow",
          "These are value drivers, not governance topics in a materiality analysis."),
    ],
    kort="<p><b>Conduct and ethics policies.</b> Typical governance topics are business conduct and ethics, whistleblowing, "
         "anti-bribery and corruption, sanctions and a code of conduct.</p>",
    full="<p><b>The disclosure.</b> The lecturer showed Oatly's materiality analysis by E, S and G. On the environmental side "
         "Oatly reports energy intensity, factory water use and waste. On the social side, a co-worker index, leadership, "
         "gender distribution and health and safety. She noted there is not much on governance.</p>"
         "<p><b>Her list.</b> Governance topics you can add: business conduct and ethics guidelines, a whistleblower "
         "policy, an anti-bribery and corruption policy, a sanctions policy and a code of conduct. These echo the "
         "corporate culture practices from lecture 5.</p>"
         "<p><b>Why it matters.</b> SASB's topic list also includes business ethics, competitive behaviour and the "
         "management of the legal and regulatory environment, so governance issues can be as material as E and S.</p>"
         "<p><b>Remember:</b> governance materiality is about conduct, ethics and anti-corruption policies.</p>",
)
