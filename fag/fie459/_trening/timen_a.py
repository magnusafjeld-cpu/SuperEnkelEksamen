# -*- coding: utf-8 -*-
"""Eksamensuka FIE459, pakke A: flervalg fra det foreleseren sa i timen.

   sf-l01 … sf-l15 (opptak 01 og starten av opptak 02), eti-l01 … eti-l15
   (opptak 02) og ext-l01 … ext-l15 (opptak 03). Hvert spørsmål bygger på en
   forklaring, et eksempel eller en diskusjon fra forelesningen, og fasiten
   støttes av manualen (k1–k3) eller foilene (også bildefoilene: CFA-lista over
   ESG-temaer, smultringen, Bank of England-grafen, NGFS-tabellene og
   AFK-sammenligningen).

   Spesifikasjon: docs/fie459-eksamensuke-spek.md og docs/fie459-trening-spek.md.
"""
from trening_lib import *  # noqa: F401,F403


# ===========================================================================
# SF: forelesning 1 (opptak 01) og starten av opptak 02
# ===========================================================================
statisk(
    "sf-l01", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about the two kinds of principal-agent problem and how the lecturer told them apart in class.",
        "Both rest on information asymmetry between managers (agents) and investors (principals). One exploits "
        "undisclosed information when the contract is made. The other is extra risk or cost one party takes on, "
        "at the other's expense, once the contract is in place.",
        "<p><b>Step 1: when does the problem arise?</b> Before the CEO was hired, or after?</p>"
        "<p><b>Step 2: hidden what?</b> Is the issue what the CEO knew when he signed, or what he does with the "
        "firm's money later?</p>",
    ),
    q="<p>A listed company has its head office in Oslo. Two years after he was hired, its CEO, whose family lives "
      "in Bergen, persuades the board to open a regional office in Bergen. He presents it as a strategic move, but "
      "the main gain is that he can see his family more often. The office loses money.</p>"
      "<p>Which problem is this, in the terms lecture 1 used?</p>",
    alternativer=[
        R("Moral hazard: a hidden action taken after the contract was signed"),
        F("Adverse selection: hidden information used after the contract was signed",
          "Adverse selection is about information that is hidden when the contract is made. Here the harm comes "
          "from what the CEO chose to do later."),
        F("Adverse selection: hidden information used before the contract was signed",
          "Nothing in the case turns on what the CEO knew when he was hired. The damage comes from a decision he "
          "made two years into the job."),
        F("Moral hazard: hidden information used before the contract was signed",
          "The timing is wrong. Moral hazard arises once the contract is in place, not at the moment of hiring."),
    ],
    kort="<p><b>Moral hazard.</b> The CEO uses his position after he was hired to take a value-destroying decision "
         "that serves his private interest. Adverse selection would be about information hidden when the contract "
         "was made.</p>",
    full="<p><b>The idea.</b> In lecture 1 the lecturer stressed that information asymmetry is the core of the "
         "principal-agent problem and split it by timing. Adverse selection happens <i>before</i> a contract is "
         "signed: one side exploits information the other cannot see, as in the market for used cars. Moral hazard "
         "happens <i>after</i>: one side takes on extra risk or cost that falls on the other.</p>"
         "<p><b>Here.</b> This is the lecturer's own example. A CEO from Bergen running an Oslo firm justifies a "
         "regional office as strategy, but the real gain is private. Shareholders cannot see his motive, the "
         "decision is made long after he was hired and it lowers shareholder value. That is moral hazard.</p>"
         "<p><b>The usual confusion.</b> Both problems involve hidden information, so students mix them up. Ask "
         "when the problem arises and whether it concerns a hidden type or a hidden action. Corporate governance, "
         "disclosure and ratings are the remedies the lecture lists.</p>"
         "<p><b>Remember:</b> adverse selection before the contract, moral hazard after it.</p>",
)

statisk(
    "sf-l02", tema="sf", type="paastand",
    hjelp=hjelp3(
        "This is about Modigliani and Miller's Proposition II and the intuition the lecturer gave for it.",
        "In a perfect capital market firm value does not depend on the debt-equity mix (Proposition I). The cost of "
        "equity is a linear, rising function of leverage (Proposition II). Think about who is paid first if the firm "
        "fails.",
        "<p><b>Step 1: rank the claims.</b> Who gets paid first in a bankruptcy, creditors or shareholders?</p>"
        "<p><b>Step 2: add debt.</b> What happens to the risk carried by the claim that is paid last and what does "
        "that holder then demand?</p>",
    ),
    q="<p>A classmate asks: «If debt is cheaper than equity, why doesn't every firm finance itself with debt alone, "
      "even in a perfect capital market with no taxes?»</p>"
      "<p>Which answer matches the intuition the lecturer gave in lecture 1?</p>",
    alternativer=[
        R("Shareholders are paid after creditors, so more debt raises their risk and required return"),
        F("Creditors are paid after shareholders, so lenders demand more as debt rises",
          "The order of claims is reversed. Creditors have the first claim on the firm's assets."),
        F("Proposition I says firm value rises with debt, so firms already borrow as much as they can",
          "Proposition I says the opposite: in a perfect market, firm value does not depend on capital structure."),
        F("The cost of equity falls as leverage rises, so equity becomes the cheaper source for levered firms",
          "The direction is wrong. Proposition II says the cost of equity rises with leverage."),
    ],
    kort="<p><b>Shareholders are residual claimants.</b> With more debt, default becomes more likely and they bear "
         "more risk, so the cost of equity rises and offsets the cheap debt. Firm value stays the same.</p>",
    full="<p><b>The idea.</b> Lecture 1 covered Modigliani and Miller only for intuition. Proposition I: in a "
         "perfect capital market a firm with 30% debt is worth the same as an otherwise identical firm with 70% "
         "debt. Proposition II: the cost of equity is a linear function of leverage.</p>"
         "<p><b>Why.</b> The lecturer explained it through the order of claims. If a firm goes bankrupt, creditors "
         "take what they are owed first; shareholders get what is left. More debt makes default more likely, so "
         "shareholders carry more risk and ask for a higher return. The cheap debt is offset by dearer equity.</p>"
         "<p><b>The usual confusion.</b> Debt looks cheap in isolation, so it is tempting to think more debt adds "
         "value. In the real world taxes, bankruptcy costs and information asymmetry do make financing matter. The "
         "lecture uses those frictions as the opening for sustainability: if ESG changes risk or what investors "
         "know, it can change the cost of capital.</p>"
         "<p><b>Remember:</b> more debt makes the residual claim riskier, so the cost of equity rises.</p>",
)

statisk(
    "sf-l03", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about beta in the CAPM, which the lecturer explained with a market crash example.",
        "Beta measures systematic risk: how strongly a stock moves with the market. The CAPM says expected return "
        "rises with beta, because investors must be paid for risk they cannot diversify away.",
        "<p><b>Step 1: scale the market move.</b> Multiply the market's move by the stock's beta.</p>"
        "<p><b>Step 2: risk and return.</b> Does the CAPM reward or punish the extra systematic risk?</p>",
    ),
    q="<p>A stock has a beta of 2. In a crash the market index falls by 10%.</p>"
      "<p>Following the lecturer's illustration of the CAPM, which statement is correct?</p>",
    alternativer=[
        R("It tends to fall by about 20% and should offer a higher expected return than a beta-1 stock"),
        F("The stock tends to fall by about 20%, so its expected return should be lower than a beta-1 stock's",
          "The CAPM does the opposite: more systematic risk must be compensated with a higher expected return."),
        F("The stock tends to fall by about 5%, since a high beta shields it from market moves",
          "Beta scales the market move up, not down. A beta above 1 amplifies market swings."),
        F("Beta mainly reflects firm-specific risk, so a market crash tells us little about this stock",
          "Beta measures systematic risk, the part that moves with the market. Firm-specific risk can be "
          "diversified away."),
    ],
    kort="<p><b>About 20% down and a higher expected return.</b> Beta 2 doubles the market's move and the CAPM "
         "pays for systematic risk with a higher expected return.</p>",
    full="<p><b>The idea.</b> In lecture 1 the lecturer drew the security market line: expected return rises with "
         "beta. She explained beta with an example. If the market rises by 2%, a stock with beta 2 tends to rise by "
         "about 4%. If the market drops by 10% in a crash, the same stock tends to drop by about 20%.</p>"
         "<p><b>Here.</b> The stock doubles the market's fall. Because that risk is systematic, it cannot be "
         "diversified away, so investors demand a higher expected return for holding it. Higher risk, higher "
         "expected return.</p>"
         "<p><b>The usual confusion.</b> «Riskier stocks are worse investments, so they should earn less» mixes up "
         "realised and expected returns. In bad times the high-beta stock does lose more, which is exactly why it "
         "must promise more on average. The same logic is why the lecture meets claims of a free extra ESG return "
         "with suspicion: obvious bargains are rare.</p>"
         "<p><b>Remember:</b> beta scales market moves and the CAPM pays for beta with expected return.</p>",
)

statisk(
    "sf-l04", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about the tools lecture 1 lists for bringing ESG issues into financial decisions and which tool "
        "values flexibility.",
        "The list: externalities, intangibles, business models, stakeholder analysis, materiality, scenario "
        "analysis, sensitivity analysis and real options. One of them values the right to delay, expand or drop an "
        "investment as new information arrives.",
        "<p><b>Step 1: what is the decision?</b> Invest now or later.</p>"
        "<p><b>Step 2: what creates the value?</b> Is it weighing several futures, or keeping the choice open until "
        "the uncertainty is resolved?</p>",
    ),
    q="<p>A shipping company plans to buy a new vessel this year. It hears that a new engine technology, which would "
      "cut fuel use and emissions sharply, may reach the market in two to three years. Management asks what it is "
      "worth to keep the option of waiting and deciding when the technology question is settled.</p>"
      "<p>Which tool from lecture 1's list fits this question best?</p>",
    alternativer=[
        R("Real options"),
        F("Scenario analysis",
          "Scenario analysis builds several futures and weighs their probabilities. The question here is the value "
          "of being able to wait and choose later."),
        F("Sensitivity analysis",
          "Sensitivity analysis changes one input at a time to see how the result moves. It does not value the "
          "flexibility to delay."),
        F("Materiality analysis",
          "Materiality asks whether an issue matters for the firm or for people and planet. It is not a way to value "
          "the timing of an investment."),
    ],
    kort="<p><b>Real options.</b> The value lies in the right to defer the purchase until the uncertainty about the "
         "new technology is resolved.</p>",
    full="<p><b>The idea.</b> Lecture 1 lists tools for bringing ESG into finance: externalities, intangibles, "
         "business models, stakeholder analysis, materiality, scenario and sensitivity analysis and real options. "
         "A real option is the right, but not the duty, to invest, wait, expand or abandon.</p>"
         "<p><b>Here.</b> This is the lecturer's own example. A shipping company considering a ship now, while "
         "cleaner technology may arrive in a few years, should ask whether to defer the investment. Waiting keeps the "
         "choice open; buying now locks in the old technology. That flexibility has value and real options are the "
         "tool that measures it.</p>"
         "<p><b>The usual confusion.</b> Scenario analysis also deals with uncertainty, so it looks close. But it "
         "weighs futures for a decision already framed; real options put a value on keeping the decision open. In "
         "sustainable finance this matters because technology is one of the main sources of uncertainty "
         "(lecture 3).</p>"
         "<p><b>Remember:</b> the value of waiting to see is a real option.</p>",
)

statisk(
    "sf-l05", tema="sf", type="paastand",
    hjelp=hjelp3(
        "This is about why finance has a role in sustainability at all, as the lecturer argued in lecture 1.",
        "Schoenmaker and Schramade define sustainable finance as how finance, meaning investing and lending, "
        "interacts with economic, social and environmental issues. Think about which decision financial "
        "institutions actually control.",
        "<p><b>Step 1: what does finance decide?</b> Not how a factory runs, but something earlier.</p>"
        "<p><b>Step 2: test each claim.</b> Does it overstate or understate what finance can do?</p>",
    ),
    q="<p>A student objects: «Finance only deals with money. It does not build factories or burn coal, so it cannot "
      "affect sustainability.»</p>"
      "<p>Which reply matches the lecturer's answer in lecture 1?</p>",
    alternativer=[
        R("Investors and lenders decide where capital goes, so they can starve harmful activities"),
        F("Finance matters mainly because banks and funds are themselves among the largest emitters",
          "The lecture's point is not the institutions' own footprint. It is their influence over other firms "
          "through investing and lending."),
        F("Finance matters mainly by enforcing the climate rules that governments set for borrowers",
          "Regulation is one driver, but the lecture argues finance has influence on its own through where it puts "
          "money."),
        F("Finance matters mainly through ratings that measure firms' ESG performance",
          "Measurement is the ESG step. The lecturer stressed the investing and lending decisions themselves."),
    ],
    kort="<p><b>Capital allocation.</b> Finance decides where the money goes. If an industry or firm should not get "
         "investment, investors and lenders can withhold it.</p>",
    full="<p><b>The idea.</b> The lecturer took the cynical objection head on: finance does not run factories. Its "
         "power lies in the investment and lending decisions. Asset managers choose portfolios, banks choose whom to "
         "lend to and insurers choose which contracts to write. That is why the textbook defines sustainable finance "
         "as how finance (investing and lending) interacts with economic, social and environmental issues.</p>"
         "<p><b>Here.</b> If a sin industry or a harmful firm should not receive capital, finance can help prevent "
         "it from getting it and steer money to sustainable activities instead. That is the European Commission's "
         "intended result as well: more long-term investment in sustainable projects.</p>"
         "<p><b>The usual confusion.</b> Students look for finance's own emissions, or think only regulators "
         "matter. A bank's branches emit little. Its loan book can finance or refuse a coal mine.</p>"
         "<p><b>Remember:</b> finance shapes sustainability by deciding where capital goes.</p>",
)

statisk(
    "sf-l06", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about the list of E, S and G issues the lecturer went through in lecture 1, taken from the CFA "
        "Institute.",
        "Environmental issues concern the natural world. Social issues concern people and relationships, such as "
        "customers, privacy and employees. Governance issues concern the standards for running a company: board, "
        "audit, bribery, pay, lobbying and whistleblowing.",
        "<p><b>Step 1: what is the practice itself?</b> Not the goal it serves, but what is being designed.</p>"
        "<p><b>Step 2: find it on the list.</b> Which pillar covers how executives are paid?</p>",
    ),
    q="<p>A utility changes its CEO's bonus scheme: part of the bonus is now paid only if the company cuts its "
      "carbon emissions by a set percentage.</p>"
      "<p>Leave the carbon target aside and look at the pay scheme itself: the way the board sets the CEO's bonus. "
      "Under which ESG pillar did the lecturer place executive pay schemes in lecture 1?</p>",
    alternativer=[
        R("Governance, because it concerns how executives are paid"),
        F("Environmental, because the target is about carbon emissions",
          "The target is environmental, but the practice is the design of executive pay. The lecture's list places "
          "executive compensation elsewhere."),
        F("Social, because a bonus is part of an employee's working conditions",
          "The social pillar covers employees in general, such as engagement and diversity. Top executives' pay "
          "schemes are listed under another pillar."),
        F("None, since pay is a financial matter outside ESG",
          "Executive compensation is on the lecture's ESG list. It is one of the most debated items there."),
    ],
    kort="<p><b>Governance.</b> Executive compensation is a governance issue. The lecturer noted that many firms now "
         "build ESG targets, such as emission cuts, into executive pay.</p>",
    full="<p><b>The idea.</b> Lecture 1 went through the CFA Institute's list. Environmental: climate change, "
         "pollution, biodiversity, waste, energy efficiency. Social: customer satisfaction, data protection and "
         "privacy, gender and diversity, employee engagement. Governance: board composition, audit committee, "
         "bribery and corruption, executive compensation, lobbying, political contributions and whistleblower "
         "schemes.</p>"
         "<p><b>Here.</b> Under governance the lecturer said that pay packages are set by a compensation committee "
         "and that many companies now tie part of them to ESG targets, for example a cut in carbon emissions. The "
         "target is environmental, but the practice is about how the firm aligns its managers, which is "
         "governance.</p>"
         "<p><b>The usual confusion.</b> The source itself notes there is no definitive taxonomy: ESG issues are "
         "linked. Classify by what is being decided, here the pay contract, not by the goal it serves. Lecture 5 "
         "returns to sustainable governance and pay.</p>"
         "<p><b>Remember:</b> executive pay is governance, even when its targets are green.</p>",
)

statisk(
    "sf-l07", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about lecture 1's comparison of traditional and sustainable finance and what excluding stocks does "
        "to a portfolio.",
        "Traditional finance: efficient capital allocation, diversification and risk sharing, shareholder value. "
        "Sustainable finance keeps the same tasks but allocates for long-term sustainability, sometimes accepts less "
        "diversification for good reasons and aims at stakeholder welfare.",
        "<p><b>Step 1: what does exclusion do?</b> Does the fund hold more or fewer stocks?</p>"
        "<p><b>Step 2: how does the lecture judge that?</b> Is it an error, or an accepted cost?</p>",
    ),
    q="<p>A pension fund excludes tobacco and weapons makers. A finance student says: «That breaks the basic rule of "
      "portfolio theory: always diversify as widely as you can.»</p>"
      "<p>Which reply matches the way lecture 1 compared traditional and sustainable finance?</p>",
    alternativer=[
        R("The student is right that it narrows diversification; the fund accepts that cost"),
        F("Exclusion has little cost, because diversification mainly lowers systematic risk",
          "Diversification removes firm-specific risk, not systematic risk. Dropping stocks can leave more of it."),
        F("Exclusion tends to widen diversification, since the remaining stocks are less correlated",
          "Removing stocks shrinks the investable universe. Nothing in the lecture says the rest become less "
          "correlated."),
        F("Sustainable finance swaps capital allocation for stakeholder welfare as its task",
          "The lecture says sustainable finance deals with the same tasks, allocation included, but for long-term "
          "sustainability."),
    ],
    kort="<p><b>It narrows diversification and that can be accepted.</b> Lecture 1: sustainable finance sometimes "
         "accepts a lack of diversification for good reasons, such as avoiding sin stocks.</p>",
    full="<p><b>The idea.</b> The lecturer recalled modern portfolio theory: diversification can push firm-specific "
         "risk towards zero, which is why traditional finance diversifies. Sustainable finance deals with the same "
         "tasks, but she noted it may refrain from full diversification by avoiding sin stocks. In optimisation "
         "terms, the return objective gets an extra constraint, such as not holding polluters, on top of the "
         "budget constraint.</p>"
         "<p><b>Here.</b> The student is right that the fund is less diversified. The lecture's answer is that this "
         "can be a cost worth bearing: the fund pursues long-term sustainability and the welfare of more than its "
         "own shareholders.</p>"
         "<p><b>The usual confusion.</b> Either «exclusion is free» or «exclusion means abandoning finance». Both "
         "are wrong. The tools stay the same; the objective and constraints change. That is also how SF 1.0 is "
         "built: maximise financial value subject to social and environmental constraints.</p>"
         "<p><b>Remember:</b> excluding sin stocks adds a constraint and gives up some diversification.</p>",
)

statisk(
    "sf-l08", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about the drivers of sustainable finance as the lecturer grouped them in lecture 1.",
        "She grouped the drivers in three: materiality (climate change and pollution hurting firms), client demand "
        "(consumers who boycott) and regulation (with the EU leading). Take the manager's claims as given and ask "
        "which driver does not depend on them.",
        "<p><b>Step 1: what does the manager deny?</b> List the drivers his two claims rule out.</p>"
        "<p><b>Step 2: what is left?</b> Which driver binds him whatever he believes and whatever his customers "
        "want?</p>",
    ),
    q="<p>The manager of a packaging firm with plants in the EU says: «Climate change will not hurt our business and "
      "our customers do not care about sustainability. So none of this concerns us.»</p>"
      "<p>Take both claims as true. Which of the drivers the lecturer named still applies to him?</p>",
    alternativer=[
        R("Regulation, which he must comply with whatever he and his customers think"),
        F("Materiality, since climate change will hit his firm anyway",
          "That contradicts the first claim, which the question asks you to accept. The driver that remains must "
          "hold even if the risk is small."),
        F("Client demand, since some customers will boycott him in the end",
          "That contradicts his second claim. The question asks which driver works even if customers do not care."),
        F("None of them, since all drivers work through the firm's own profit",
          "One driver does not depend on his beliefs or his customers. It is imposed from outside."),
    ],
    kort="<p><b>Regulation.</b> The lecturer said that even a firm that ignores materiality and client demand must "
         "meet regulatory requirements and the EU leads in imposing them.</p>",
    full="<p><b>The idea.</b> In lecture 1 the lecturer grouped the drivers in three. Materiality: climate change and "
         "pollution can hurt firms, which pushes them to act. Client demand: consumers may boycott a firm that does "
         "badly on sustainability, which hurts profit. Regulation: «even if you don't care about any of those», "
         "firms must meet the requirements governments impose and the EU has led here (lecture 7).</p>"
         "<p><b>Here.</b> The manager denies the first two. Taking his word for it, regulation still applies: an EU "
         "firm must report and comply whether or not it believes climate risk is real.</p>"
         "<p><b>The usual confusion.</b> Students answer with the driver they think is objectively true. The "
         "question asks which driver survives his assumptions. The manual's fuller list adds science, global "
         "agreements, public awareness and investor demand; the three-way grouping is how she summed them up in "
         "class.</p>"
         "<p><b>Remember:</b> regulation binds even the firm that believes in neither materiality nor client "
         "demand.</p>",
)

statisk(
    "sf-l09", tema="sf", type="fakta",
    hjelp=hjelp3(
        "This is about the survey of investors' ESG beliefs by Giglio et al. (2025) and the caution the lecturer "
        "raised about it.",
        "Know who was surveyed: roughly 30,000 individual investors who are clients of Vanguard in the United States. "
        "Ask whether shares from one group of investors carry over to another.",
        "<p><b>Step 1: who answered the survey?</b> Country and type of investor.</p>"
        "<p><b>Step 2: who is the claim about?</b> Is it the same population?</p>",
    ),
    q="<p>A Norwegian fund manager tells a newspaper: «Research by Giglio et al. shows that almost half of Norwegian "
      "retail investors see no reason at all to invest in ESG.»</p>"
      "<p>What is the main problem with this use of the study, given what the lecturer said in class?</p>",
    alternativer=[
        R("The respondents were US investors; Nordic investors may care more about ESG"),
        F("The survey covered institutional investors, so it says nothing about retail investors",
          "The respondents were individual investors, Vanguard clients. The problem lies elsewhere."),
        F("The survey measured realised ESG fund returns, not investors' motives",
          "The survey asked investors about their beliefs and motives. That is its whole point."),
        F("Almost half of respondents named ethical motives, not «no reason at all»",
          "The largest group, 48%, saw no reason to invest in ESG. Ethical motives were the main reason for 24%."),
    ],
    kort="<p><b>Wrong population.</b> The respondents were about 30,000 US individual investors (Vanguard clients). "
         "The lecturer said the result may be context driven and that investors in the Nordic area may care more "
         "about ESG.</p>",
    full="<p><b>The study.</b> Giglio et al. (2025) surveyed roughly 30,000 US individual investors who are Vanguard "
         "clients. 48% saw no reason at all to invest in ESG, 24% were driven mainly by ethics, 22% by climate "
         "hedging and 6% by return expectations. On average they expected ESG to underperform by about 2% a "
         "year.</p>"
         "<p><b>What she said in class.</b> Presenting the 48%, the lecturer called the result very context driven: "
         "these are US investors, who may care less about ESG than investors in the Nordic area. The main lesson "
         "she drew is the split between value (financial) and values (ethical) motives, which organises Starks' "
         "framework.</p>"
         "<p><b>Here.</b> The manager applies a US share to Norwegian investors. The study cannot support that. It "
         "can support the general point that ESG demand is driven more by values than by expected return.</p>"
         "<p><b>Remember:</b> Giglio et al. surveyed US Vanguard clients; read the shares as US evidence.</p>",
)

statisk(
    "sf-l10", tema="sf", type="paastand",
    hjelp=hjelp3(
        "This is about Starks' spectrum of investment approaches and what it says about expected returns at "
        "the impact end.",
        "Starks' figure runs from impact investing through socially responsible and classic ESG investing to "
        "traditional investing. For each approach it describes what investors expect to earn. Impact investors are "
        "not one uniform group.",
        "<p><b>Step 1: find impact investing in the figure.</b> What does the label under it say about returns?</p>"
        "<p><b>Step 2: test the student's claim.</b> Is it true of all impact investors?</p>",
    ),
    q="<p>A student says: «Impact investing is really charity. Impact investors give up return to do good.»</p>"
      "<p>Which reply matches how the lecturer read Starks' (2023) figure in class?</p>",
    alternativer=[
        R("Not charity: some accept lower returns, but others expect risk-adjusted market returns"),
        F("Right: in Starks' figure impact investors as a group accept below-market returns for impact",
          "The figure splits impact investors. Some accept lower returns, but not the group as a whole."),
        F("Wrong: impact investors expect returns above the market because impact reduces risk",
          "Above-market expectations are attached to the traditional and classic ESG end of the figure, not to "
          "impact investing."),
        F("Wrong: impact investing is mainly value-motivated, like classic ESG investing",
          "Impact investing is driven by an intentional focus on E and S outcomes, the values end of the figure."),
    ],
    kort="<p><b>Not charity.</b> In Starks' figure some impact investors accept lower returns for impact, but some "
         "expect risk-adjusted market returns. The lecturer stressed that sustainable finance is not charity.</p>",
    full="<p><b>The figure.</b> Starks (2023) places four approaches side by side: impact investing, socially "
         "responsible investing, classic ESG investing and traditional investing. The lecturer read it from right "
         "to left: from pure value motives (traditional) towards more nonpecuniary preferences and an intentional "
         "focus on environmental and social outcomes (impact).</p>"
         "<p><b>Returns.</b> Under impact investing the figure says some are willing to accept lower returns for "
         "impact, but some expect risk-adjusted market returns. The lecturer drew the point out explicitly: "
         "sustainable finance is not charity. The further left you move, the more you care about E and S outcomes, "
         "but financial returns are not given up entirely.</p>"
         "<p><b>The usual confusion.</b> «ESG investing means sacrificing return» treats the whole spectrum as one. "
         "Only part of it accepts lower returns and even impact investors are split.</p>"
         "<p><b>Remember:</b> impact investors are split on returns; impact investing is not charity.</p>",
)

statisk(
    "sf-l11", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about the two kinds of climate risk the lecturer used when the class discussed whether ESG pays.",
        "Physical risk arises from climate and weather-related events, such as higher temperatures or floods. "
        "Transition risk arises from the process of adjusting to a low-carbon economy, such as new policy, "
        "technology or consumer preferences.",
        "<p><b>Step 1: for each threat, find the cause.</b> Is it the weather itself or a change made by society?</p>"
        "<p><b>Step 2: match the label.</b></p>",
    ),
    q="<p>A ski resort operator faces two threats. (i) Rising temperatures shorten the snow season. (ii) A new tax "
      "is levied on the diesel used by its snow groomers.</p>"
      "<p>How should the two threats be classified?</p>",
    alternativer=[
        R("(i) is physical risk and (ii) is transition risk"),
        F("(i) is transition risk and (ii) is physical risk",
          "The labels are swapped. Ask which threat comes from the weather and which from a policy change."),
        F("Both are physical risks, since both are caused by climate change",
          "The tax is not a weather event. It is part of society's adjustment to a low-carbon economy."),
        F("Both are transition risks, since both make the business harder to run",
          "Shorter snow seasons come straight from warming, not from any policy or technology change."),
    ],
    kort="<p><b>(i) physical, (ii) transition.</b> Warming itself is physical risk; a carbon-related tax is part of "
         "the transition to a low-carbon economy.</p>",
    full="<p><b>The idea.</b> When the class discussed whether firms with stronger ESG commitment earn more, a "
         "student argued that upfront investment hurts near-term cash flow. The lecturer added the long-run side. "
         "Physical risk: if temperatures rise by several degrees, a factory's current technology may no longer work. "
         "Transition risk: policy changes that a firm failed to plan for, whose cost it must then bear. Ignoring "
         "either can backfire later. The Bank of England chart in lecture 3 defines them the same way.</p>"
         "<p><b>Here.</b> A shorter snow season is a direct climate effect: physical. A tax on diesel is a policy "
         "step in the transition: transition risk.</p>"
         "<p><b>The usual confusion.</b> Both threats are «because of climate change», so students call both "
         "physical. Ask whether the cost comes from the weather or from society's response to it.</p>"
         "<p><b>Remember:</b> physical risk comes from the climate, transition risk from the response to it.</p>",
)

statisk(
    "sf-l12", tema="sf", type="paastand",
    hjelp=hjelp3(
        "This is about why lecture 1 lists ESG ratings among the remedies for the principal-agent problem.",
        "The lecture puts information asymmetry at the core of the principal-agent problem. Its remedies are "
        "corporate governance, disclosure requirements, regulation, auditing and ratings, with ESG ratings named "
        "next to credit ratings.",
        "<p><b>Step 1: what causes the problem?</b> Name the core of it.</p>"
        "<p><b>Step 2: what does a rating supply?</b> Ask which statement links the two without overstating.</p>",
    ),
    q="<p>Lecture 1 lists «credit ratings (ESG ratings)» among the ways to deal with the principal-agent problem.</p>"
      "<p>Which statement explains the place of ESG ratings in that list?</p>",
    alternativer=[
        R("They give investors outside information on what managers do, narrowing the information gap"),
        F("They tie managers' pay to the firm's ESG score, aligning interests through the contract",
          "A rating is information, not a pay contract. Pay design is a governance tool of its own."),
        F("They take over the board's monitoring role, since the agency watches managers more closely",
          "Ratings sit next to governance in the list. They do not replace it."),
        F("They work well because different agencies tend to agree closely on the same firm",
          "The lecturer stressed the opposite: ratings from different providers correlate weakly."),
    ],
    kort="<p><b>They reduce information asymmetry.</b> Like credit ratings, ESG ratings tell outsiders something about "
         "what managers do. Their weak agreement across providers limits how much they help.</p>",
    full="<p><b>The idea.</b> The lecturer said information asymmetry is the core of the principal-agent problem: "
         "shareholders cannot know everything managers decide. The remedies listed are corporate governance, "
         "disclosure requirements, regulation, auditing and ratings. In traditional finance that means credit "
         "ratings; in sustainable finance, ESG ratings.</p>"
         "<p><b>Here.</b> A rating is a third party's assessment that investors can use when they cannot observe the "
         "firm directly. That narrows the information gap.</p>"
         "<p><b>What she added in class.</b> There is a lot of discrepancy: if you compare ratings from different "
         "providers, the correlation is not high. So the remedy is imperfect, which is why the lecture says most "
         "empirical problems arise at the measurement step (lecture 7).</p>"
         "<p><b>The usual confusion.</b> Treating a rating as a contract or as a full fix. It is information and "
         "noisy information at that.</p>"
         "<p><b>Remember:</b> ESG ratings attack the information gap, but raters disagree.</p>",
)

statisk(
    "sf-l13", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about why sustainability reporting matters, using the lecturer's example of two milk brands in "
        "lecture 1.",
        "ESG-aware consumers may pay more for a product from a firm that takes responsibility for, say, its "
        "emissions. Think about what they need before they can act on that preference.",
        "<p><b>Step 1: what do consumers want to do?</b> Reward one producer over the other.</p>"
        "<p><b>Step 2: what stops them?</b> Can they see which producer is which?</p>",
    ),
    q="<p>Two dairies sell milk in the same shops. One has cut its emissions sharply; the other has done nothing. Many "
      "shoppers say they would pay more for milk from the cleaner dairy, yet sales of the two are about the same.</p>"
      "<p>Following the lecturer's milk example, what is most likely missing?</p>",
    alternativer=[
        R("Reporting that lets shoppers see which dairy has cut its emissions"),
        F("A carbon tax that makes the dirtier milk dearer than the clean one",
          "The shoppers already say they care. A tax is a different channel and is not what blocks them here."),
        F("A lower price for the cleaner milk, since green intentions seldom survive the checkout",
          "The case says shoppers would pay more. The obstacle is not their willingness to pay."),
        F("Nothing: equal sales prove that emissions are not financially material for dairies",
          "Equal sales can simply mean that buyers cannot tell the two apart. They prove nothing about materiality."),
    ],
    kort="<p><b>Information.</b> Shoppers can only reward the cleaner dairy if they know which one it is. That is the "
         "job of sustainability reporting.</p>",
    full="<p><b>The idea.</b> Previewing lecture 7, the lecturer used two milk brands: one takes care of its carbon "
         "emissions, the other does not care. An ESG-aware person may be happy to pay more for the first. But then "
         "the firm must make sure consumers know how it is doing. That is where reporting comes in.</p>"
         "<p><b>Here.</b> Shoppers want to reward the clean dairy, but sales do not differ. The likely reason is "
         "that they cannot tell the products apart. Without credible reporting, consumers' willingness to pay "
         "cannot turn into higher sales for the cleaner producer.</p>"
         "<p><b>The usual confusion.</b> Reading equal sales as proof that nobody cares. It is an information "
         "asymmetry problem, the same core problem as in the principal-agent relationship. It also returns in "
         "lecture 3, where greenwashing exploits exactly this gap.</p>"
         "<p><b>Remember:</b> consumers can only reward what they can see; reporting makes it visible.</p>",
)

statisk(
    "sf-l14", tema="sf", type="paastand",
    hjelp=hjelp3(
        "This is about Raworth's doughnut, shown in lecture 1 next to the planetary boundaries and the caution the "
        "lecturer attached to it.",
        "The doughnut has two rings. The outer ring is an ecological ceiling that should not be overshot. The inner "
        "ring is a social foundation: below it, people fall short of basics such as food, energy and housing.",
        "<p><b>Step 1: which ring does the activist look at?</b></p>"
        "<p><b>Step 2: what does the other ring add?</b> Who would bear the cost of the drastic measure?</p>",
    ),
    q="<p>A climate activist says: «Every country must cut emissions as fast as possible, whatever it costs. The "
      "planet comes first.»</p>"
      "<p>Using the doughnut, which caution did the lecturer stress in class?</p>",
    alternativer=[
        R("Many still live below the social foundation; drastic cuts can hurt them most"),
        F("The ceiling is overshot mainly on biodiversity, so climate cuts are less urgent than he thinks",
          "The figure shows climate change beyond the ceiling too. The caution is about a different ring."),
        F("The ceiling matters more than the foundation, so the activist has the order right",
          "The doughnut puts both rings on equal footing. The caution she drew points the other way."),
        F("The social foundation refers to firms' CSR budgets, which must be protected first",
          "The social foundation is about people's basic needs, not about corporate budgets."),
    ],
    kort="<p><b>Both rings matter.</b> The lecturer reminded the class that people and countries still live in "
         "deficiency. For some, the cheapest way to meet basic needs involves some pollution, so drastic measures "
         "need care rather than finger pointing.</p>",
    full="<p><b>The idea.</b> Lecture 1 showed the planetary boundaries (Steffen et al. 2015) and Raworth's (2017) "
         "doughnut. The outer ring is the ecological ceiling, where climate change and biodiversity loss overshoot. "
         "The inner ring is the social foundation: food, water, energy, housing, health and more.</p>"
         "<p><b>What she stressed.</b> While we hit the ceiling on climate, there are still humans below the "
         "foundation: without enough food or heating in winter. Some developing countries may find that the least "
         "costly way to a decent life involves some pollution. So when we ask for drastic measures, we should think "
         "about the best strategy instead of just pointing fingers at them.</p>"
         "<p><b>The usual confusion.</b> Reading the doughnut as a pure climate chart. It is a two-sided target: stay "
         "under the ceiling and above the foundation. That trade-off returns in lecture 3 as consumers who cannot "
         "afford green products.</p>"
         "<p><b>Remember:</b> the doughnut has a ceiling and a floor; policy must respect both.</p>",
)

statisk(
    "sf-l15", tema="sf", type="tolkning",
    hjelp=hjelp3(
        "This is about the Business Roundtable statement, which the lecturer previewed in lecture 1 and why "
        "it met pushback.",
        "The conventional goal is to maximise shareholder value, because shareholders are the firm's ultimate "
        "owners. Stakeholders such as customers and employees have interests that do not always line up with "
        "shareholders' or with each other's.",
        "<p><b>Step 1: pick one stakeholder.</b> What would serving it best require?</p>"
        "<p><b>Step 2: who pays?</b> Trace the effect on another group.</p>",
    ),
    q="<p>In 2019 the CEOs of the Business Roundtable stated that a corporation's purpose is to serve all its "
      "stakeholders. The statement drew pushback from both practitioners and academics.</p>"
      "<p>Which illustration did the lecturer give in lecture 1 of why the idea is harder than it sounds?</p>",
    alternativer=[
        R("Serving customers with lower prices cuts the profit owed to shareholders"),
        F("Stakeholder value is easy to measure, so firms would quickly abandon shareholder value",
          "The lecturer's point was the conflict between stakeholders, not ease of measurement, which is in fact "
          "hard."),
        F("Shareholders are not the owners of the firm, so they have no claim on its profit",
          "The lecture says the opposite: shareholders are the ultimate owners, which is why the conventional goal "
          "serves them."),
        F("Well-paid employees serve customers better, so the groups' interests line up",
          "Stakeholders' interests do not always align. That is exactly the problem she pointed to."),
    ],
    kort="<p><b>Stakeholders' interests conflict.</b> Serving customers with lower prices, or paying employees "
         "more, lowers profit. Balancing them is complicated, which is why the statement met pushback.</p>",
    full="<p><b>The idea.</b> The conventional goal of a company is to maximise shareholder value, which is "
         "essentially profit, because shareholders are the ultimate owners and managers work for them. In 2019 the "
         "Business Roundtable proposed changing the goal to serving all stakeholders, even to maximising stakeholder "
         "welfare.</p>"
         "<p><b>Her example.</b> If we take the customers' perspective and deliver the best thing to them, a "
         "manufacturer should lower its price and profit goes down. If we want to pay employees what they deserve, "
         "the same happens. Different stakeholders' interests do not always align, so «serve everyone» gives "
         "managers no clear rule. Lecture 4 treats the debate in full.</p>"
         "<p><b>The usual confusion.</b> Thinking stakeholder value is just a kinder version of the same goal. It "
         "means trading off groups against each other and that is the hard part. Edmans' growing pie (lecture 4) "
         "is one answer: look for actions that make the whole pie bigger.</p>"
         "<p><b>Remember:</b> serving all stakeholders means trading them off against each other.</p>",
)

# ===========================================================================
# ETIKK: forelesning 2 (opptak 02)
# ===========================================================================
statisk(
    "eti-l01", tema="etikk", type="paastand",
    hjelp=hjelp3(
        "This is about ethical egoism and the difference the lecturer drew between egoism and plain selfishness.",
        "Ethical egoism is a consequentialist theory: an act is right if it maximises the decision maker's own "
        "desires or interests. Ask what can count among those desires.",
        "<p><b>Step 1: what does the CEO maximise?</b> His own desires, which may include how he feels.</p>"
        "<p><b>Step 2: can others' suffering enter?</b> Only through what it does to him, or not at all?</p>",
    ),
    q="<p>A CEO keeps strict safety rules at his plant although they cost money. He explains: «If any of my workers "
      "fell seriously ill because of me, I would feel terrible. I simply could not live with that.»</p>"
      "<p>Which statement about ethical egoism matches what the lecturer said in class?</p>",
    alternativer=[
        R("It fits egoism: his workers count only through how their suffering would make him feel"),
        F("It is closer to ethics of care, since he speaks of his relationship with his workers",
          "Ethics of care starts from empathy with the other party. He reasons from what the outcome would do to "
          "him."),
        F("It is utilitarian, since he weighs the workers' health against the cost of the rules",
          "He does not weigh everyone's welfare. He weighs what the outcome would do to him."),
        F("His choice reflects ethics of duty, since he follows a rule that could become universal law",
          "He gives no rule or principle. He points to an outcome and how it would make him feel."),
    ],
    kort="<p><b>It can be egoism.</b> An egoist maximises his own desires and these can include not feeling guilty "
         "about others' suffering. Egoism is not the same as selfishness.</p>",
    full="<p><b>The theory.</b> Ethical egoism is consequentialist: it judges an act by its outcome for the decision "
         "maker. The right act maximises one's own desires or interests.</p>"
         "<p><b>What she stressed.</b> Applying it to Elon Musk, the lecturer said he might be maximising his wish "
         "to appear bold and decisive. But if an employee's suffering would make him feel bad and that feeling "
         "outweighed the gain, reopening would not maximise his self-interest. That, she said, is the major "
         "difference between ethical egoism and selfishness: a selfish person does not care how others feel, while "
         "an egoist can still care about others through his own feelings.</p>"
         "<p><b>Here.</b> The CEO keeps the safety rules because he could not live with harming his workers. The "
         "reason runs through his own wellbeing, so it fits egoism.</p>"
         "<p><b>The usual confusion.</b> Equating egoism with ignoring others, or calling any concern for others "
         "utilitarian. Ask whose outcome is maximised.</p>"
         "<p><b>Remember:</b> an egoist maximises his own desires, which may include caring about others.</p>",
)

statisk(
    "eti-l02", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about utilitarianism and the weakness of it that the lecturer pointed out in class.",
        "Utilitarianism judges an act by its outcomes for the collective welfare of all affected. To apply it, "
        "someone must decide which effects enter the welfare calculation and how much each one weighs.",
        "<p><b>Step 1: are both managers using the same theory?</b></p>"
        "<p><b>Step 2: where exactly do they differ?</b> In the theory, or in what they put into it?</p>",
    ),
    q="<p>Two managers at a cement company both try to choose the option that gives the best total outcome for "
      "everyone affected by a new kiln. One counts profit, jobs and dust in the nearby villages. The other also "
      "counts the climate harm from the kiln's carbon emissions. They reach opposite verdicts.</p>"
      "<p>Which weakness of utilitarianism, as the lecturer described it, does this show?</p>",
    alternativer=[
        R("What enters the welfare calculation is subjective"),
        F("Outcomes are uncertain, so the two managers disagree about how likely the harm is",
          "They could agree on every probability and still differ. They disagree about which effects count."),
        F("It puts the decision maker's own interest first, so each manager counts what suits him",
          "That is ethical egoism. Both managers try to count everyone affected."),
        F("It protects rights that cannot be traded, so the climate harm blocks the kiln",
          "Trading off benefits and harms is what utilitarianism does. Untradeable rights belong to rights and "
          "justice."),
    ],
    kort="<p><b>Subjectivity of the calculation.</b> Both managers are utilitarians, but they disagree on what "
         "enters the welfare function. The lecturer named this subjectivity as a key shortcoming.</p>",
    full="<p><b>The theory.</b> Utilitarianism is consequentialist like egoism, but it counts outcomes for "
         "everyone affected, not only oneself: the best total outcome is the right act.</p>"
         "<p><b>What she said.</b> The lecturer called subjectivity one shortcoming. We are subjective about what "
         "enters a utility function. Her example was a cement company: if only shareholder returns enter, emissions "
         "never show up and the decision ignores ESG; if carbon emissions enter, the same reasoning may favour "
         "carbon-reducing technology. She also remarked that most well-educated young people tend to be "
         "utilitarian.</p>"
         "<p><b>Here.</b> Both managers follow the theory. The verdicts differ only because one adds the climate "
         "harm. The method does not tell them who is right.</p>"
         "<p><b>The usual confusion.</b> Reading disagreement as a sign that one manager is not utilitarian. The "
         "weakness lies in the theory: it needs a list of what counts and that list is a judgement.</p>"
         "<p><b>Remember:</b> utilitarianism is only as good as the welfare calculation fed into it.</p>",
)

statisk(
    "eti-l03", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about matching arguments from the class discussion of Tesla's reopening to normative theories.",
        "Consequentialist theories judge an act by its outcomes (egoism for oneself, utilitarianism for all). "
        "Non-consequentialist theories judge by principles: duties or rights that hold whatever the outcome.",
        "<p><b>Step 1: does the argument add up results?</b> Wages, jobs, health effects.</p>"
        "<p><b>Step 2: or does it name something that holds regardless?</b> A right or a duty.</p>",
    ),
    q="<p>In the class discussion of Elon Musk reopening Tesla's factory against county orders, two students "
      "disagree.</p>"
      "<p>Student 1: «It was right. Thousands of workers need their wages to pay rent and mortgages and that "
      "outweighs the health risk.»</p>"
      "<p>Student 2: «It was wrong. The workers and the local community have a right to health that holds whatever "
      "the economic gain.»</p>"
      "<p>Which pair of theories do the two arguments reflect?</p>",
    alternativer=[
        R("Student 1 utilitarianism, student 2 rights and justice"),
        F("Student 1 rights and justice, student 2 utilitarianism",
          "The labels are swapped. Weighing wages against health risk is a calculation of outcomes."),
        F("Student 1 ethics of duty, student 2 ethical egoism",
          "Neither student talks about a universal duty or about his own interest. One weighs outcomes for many "
          "people; the other appeals to a right."),
        F("Both utilitarianism, since both refer to the workers' welfare",
          "Student 2 refuses to weigh the right to health against economic gain. That is not an outcome "
          "calculation."),
    ],
    kort="<p><b>Utilitarianism and rights and justice.</b> Student 1 adds up benefits and harms for everyone "
         "affected. Student 2 says a right holds regardless of the outcome.</p>",
    full="<p><b>The theories.</b> Under ethical absolutism the lecture splits theories by what they judge. "
         "Consequentialist theories look at outcomes: egoism for oneself, utilitarianism for collective welfare. "
         "Non-consequentialist theories look at principles: ethics of duty (Kant) and rights and justice.</p>"
         "<p><b>What she said.</b> When the class voted, most thought Musk acted wrongly, but the lecturer told "
         "them not to feel pressured, because by some theories the reopening can be considered right: a CEO "
         "taking care of employees who must pay rent and mortgages. Under rights and justice, she said, the right "
         "of employees and the community to stay healthy was violated, so the decision was wrong.</p>"
         "<p><b>Here.</b> Student 1 weighs wages against health risk: utilitarian. Student 2 treats health as a "
         "right that cannot be traded: rights and justice.</p>"
         "<p><b>The usual confusion.</b> Both arguments mention the workers, so students call both utilitarian. "
         "Ask whether the argument trades things off or names something that may not be traded.</p>"
         "<p><b>Remember:</b> one act, two verdicts: outcomes versus rights.</p>",
)

statisk(
    "eti-l04", tema="etikk", type="paastand",
    hjelp=hjelp3(
        "This is about virtue ethics and the limitation the lecturer attached to it when she applied it to Musk.",
        "Virtue ethics is a relativist theory that focuses on character: strive to be a good person and learn "
        "virtuous traits. A decision is judged by the character and motives of the one who makes it.",
        "<p><b>Step 1: what does the student judge?</b> The outcome, a rule or Musk's character?</p>"
        "<p><b>Step 2: what would you need to know to be sure?</b> Can an outsider observe it?</p>",
    ),
    q="<p>A student says: «Musk was not trying to be a good person. He reopened the plant to look bold and "
      "decisive, not out of care for anyone.»</p>"
      "<p>Which statement matches the lecturer's comment on this kind of argument?</p>",
    alternativer=[
        R("It is virtue ethics, but it rests on motives outsiders cannot see"),
        F("It applies virtue ethics, which judges a person by the measurable outcomes of his acts",
          "Virtue ethics focuses on character, not on measurable outcomes. That is what makes it hard to apply "
          "from outside."),
        F("It applies ethics of duty, since it asks whether Musk followed a universal law",
          "The student says nothing about a universal rule. The argument is about the kind of person Musk was "
          "trying to be."),
        F("It applies discourse ethics, since it judges Musk by how he argued with the county",
          "Discourse ethics is about resolving conflicts through open argument. The student judges character and "
          "motive."),
    ],
    kort="<p><b>Virtue ethics, with a subjectivity problem.</b> The argument judges Musk's character, but as the "
         "lecturer said, we are not him and cannot know his true motives.</p>",
    full="<p><b>The theory.</b> Virtue ethics is grouped under relativism in the lecture. Its focus is character: a "
         "good person, with virtuous traits, makes right decisions.</p>"
         "<p><b>What she said.</b> Some students argued that Musk was not trying to be a good person: he did not "
         "really care how employees paid their rent; he cared about shareholder value or about appearing decisive. "
         "By virtue ethics that makes the decision wrong. But the lecturer added that there is a lot of "
         "subjectivity here, because we are not him and cannot say he was definitely thinking this and not that. "
         "Business leaders are good at storytelling, so their true incentive is hard to read.</p>"
         "<p><b>Here.</b> The student judges Musk by his motive and character. That is virtue ethics and its "
         "weakness is that the motive is unobservable.</p>"
         "<p><b>The usual confusion.</b> Mixing virtue ethics with outcome theories. The question it asks is what "
         "a good person would do, not what produces the best result.</p>"
         "<p><b>Remember:</b> virtue ethics judges character and character is hard to see from outside.</p>",
)

statisk(
    "eti-l05", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about two relativist theories the lecturer applied to her example of a factory abroad where local "
        "children help out after school.",
        "Ethics of care: our first responsibility is to our relationships; decide with empathy and in context. "
        "Postmodern ethics: ethics is context and individual specific and rests on an inner moral impulse, with "
        "no consensus to appeal to.",
        "<p><b>Step 1: manager A.</b> What does she rely on: relationships or gut feeling?</p>"
        "<p><b>Step 2: manager B.</b> Same question.</p>",
    ),
    q="<p>A firm opens a factory abroad. In the area, families commonly let their children help in the workshop "
      "after school. Home-country law would call it child labour.</p>"
      "<p>Manager A spends weeks with the families, learns that the children attend school and are looked after "
      "and decides from her relationships with them what is right here.</p>"
      "<p>Manager B says: «There is no consensus on this. I go by my own gut feeling.»</p>"
      "<p>Which pair of theories do A and B reflect?</p>",
    alternativer=[
        R("A ethics of care, B postmodern ethics"),
        F("A discourse ethics, B virtue ethics",
          "Manager A does not stage an argument between opposing parties. She builds relationships and empathy. B "
          "does not talk about being a good person."),
        F("A postmodern ethics, B ethics of care",
          "The labels are swapped. Relationships and empathy point one way, gut feeling the other."),
        F("A utilitarianism, B ethical relativism in general, which has no named theories",
          "A does not add up total welfare. And the lecture names four relativist theories, one of which fits B."),
    ],
    kort="<p><b>A ethics of care, B postmodern ethics.</b> A decides through relationships and empathy in context. B "
         "relies on his moral impulse and accepts that there is no consensus.</p>",
    full="<p><b>The theories.</b> The lecture groups four theories under relativism: virtue ethics (character), "
         "ethics of care (relationships), discourse ethics (honest open argumentation to resolve conflicts) and "
         "postmodern ethics (moral impulse, context and individual specific).</p>"
         "<p><b>Her example.</b> From the textbook: a manager opens a plant where local families let their young "
         "children work in the factory, which is normal by local culture but illegal under child-labour law at "
         "home. Under ethics of care, the manager interacts with local people, empathises with them and might find "
         "the children go to school and are taken care of. A postmodern ethicist would at least acknowledge that "
         "there is no consensus: different people see it as right or wrong.</p>"
         "<p><b>Here.</b> A builds relationships and judges in context: care. B trusts his gut and denies any "
         "consensus: postmodern.</p>"
         "<p><b>The usual confusion.</b> Care and discourse both involve talking. Care is about the relationship "
         "itself; discourse is about argument as a method to settle a conflict.</p>"
         "<p><b>Remember:</b> care rests on relationships, postmodern ethics on the moral impulse.</p>",
)

statisk(
    "eti-l06", tema="etikk", type="paastand",
    hjelp=hjelp3(
        "This is about the four-stage framework for ethical decision-making and how the lecturer said it should be "
        "read.",
        "The stages are: recognise the moral issue, make a moral judgement, establish moral intent, engage in moral "
        "behaviour. Individual and situational factors influence them. The source calls the model a simple way to "
        "present a complex process.",
        "<p><b>Step 1: recall the status of the model.</b> A definitive account or a simplification?</p>"
        "<p><b>Step 2: test each claim.</b> Look for wording that is too strict.</p>",
    ),
    q="<p>Which statement about the four-stage model of ethical decision-making (Crane et al. 2019, based on Rest "
      "and Jones) matches how the lecturer presented it?</p>",
    alternativer=[
        R("It simplifies a complex process; people may skip stages or pass through them without noticing"),
        F("It is a rationalist model: people reason through each stage in turn before they act",
          "The lecturer said the stages are not clear-cut and people may not notice passing through them. The "
          "source calls the model a simple way to present a complex process."),
        F("Situational factors shape the stages, while individual factors mainly affect the first stage",
          "Both individual and situational factors feed into every stage of the model."),
        F("It starts with moral behaviour, since people act first and judge afterwards",
          "The order starts with recognising the moral issue and ends with moral behaviour."),
    ],
    kort="<p><b>A simplification.</b> The lecturer said the stages are not clear-cut: you may skip one or two and may "
         "not even be aware of going through them.</p>",
    full="<p><b>The model.</b> Crane et al. (2019), building on Rest (1986) and Jones (1991), describe four stages: "
         "recognise a moral issue, make a moral judgement, establish moral intent and engage in moral behaviour. "
         "Individual factors and situational factors influence every stage.</p>"
         "<p><b>What she said.</b> Using the Musk video, the lecturer said that whether to reopen was the moral "
         "issue; then comes the judgement, the intent and the behaviour. But she stressed that the steps are not "
         "really clear-cut: not every decision needs all four, you may skip one or two and you may not be aware "
         "that you went through them. She invited students to dissect their own next moral decision into the "
         "stages.</p>"
         "<p><b>Here.</b> Only the statement that treats the model as a simplification fits. The source itself says "
         "it is not intended as a definitive representation.</p>"
         "<p><b>The usual confusion.</b> Treating the model as a strict checklist. It is a lens for seeing where a "
         "decision can fail.</p>"
         "<p><b>Remember:</b> four stages, influenced by two kinds of factor and not a rigid sequence.</p>",
)

statisk(
    "eti-l07", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about locus of control, one of the individual factors in Crane et al.'s framework, which the "
        "lecturer explained with an exam example.",
        "Locus of control is how far you believe you control the events in your life. External: outcomes are "
        "caused by others or by circumstances. Internal: outcomes are caused by your own actions. Recall also what "
        "the evidence says about its influence.",
        "<p><b>Step 1: whom does the analyst blame?</b> Himself or others?</p>"
        "<p><b>Step 2: how strong is the evidence for this factor?</b></p>",
    ),
    q="<p>An analyst's earnings forecast turns out badly wrong. He says: «The market was irrational, my boss "
      "rushed me and the company's data were poor. There was nothing I could have done.»</p>"
      "<p>Which description fits, according to lecture 2?</p>",
    alternativer=[
        R("High external locus of control, with at most limited influence on ethics"),
        F("High internal locus of control; it is the individual factor with the strongest evidence",
          "He blames everything outside himself. And the evidence for this factor is weak, not strong."),
        F("High external locus of control; it is a context-related situational factor",
          "Locus of control is a belief the person holds. Crane et al. list it among the individual factors."),
        F("Denial of responsibility, a stage of cognitive moral development",
          "Denial of responsibility is a rationalisation tactic, not a stage of moral development. The case asks "
          "about his belief in who controls outcomes."),
    ],
    kort="<p><b>High external locus of control.</b> He attributes the outcome to others and circumstances. Crane et "
         "al. find its influence at most limited, though it can matter for how blame is apportioned.</p>",
    full="<p><b>The idea.</b> Locus of control is the extent to which you believe you control events in your life. "
         "The lecturer illustrated it with an exam. A student with a high external locus of control who does badly "
         "blames the professor, the textbook or slides uploaded late. A student with a high internal locus says: I "
         "did not study hard enough. She added that she was not saying which is better.</p>"
         "<p><b>Here.</b> The analyst blames the market, his boss and the data: a textbook external locus of "
         "control.</p>"
         "<p><b>The evidence.</b> In Crane et al.'s summary its influence on ethical decision-making is at most "
         "limited, but it can matter for how blame is apportioned. Personal values and national culture have "
         "stronger support.</p>"
         "<p><b>The usual confusion.</b> Locus of control is a trait of the person, so it is an individual factor, "
         "not situational. It also differs from a rationalisation tactic, which is a way of excusing a specific "
         "act.</p>"
         "<p><b>Remember:</b> external locus means blaming circumstances; the evidence on its effect is weak.</p>",
)

statisk(
    "eti-l08", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about Kohlberg's stages of cognitive moral development and the business example the lecturer gave "
        "for the lowest stage.",
        "Pre-conventional: stage 1, right is what avoids punishment and earns rewards; stage 2, what serves my "
        "interests in fair deals. Conventional: stage 3, what my peers expect; stage 4, what society expects. "
        "Post-conventional: stages 5 and 6, rights and universal principles.",
        "<p><b>Step 1: what stops or drives the executives?</b> Their peers, society, a principle or the risk of "
        "being caught?</p>"
        "<p><b>Step 2: place that on the ladder.</b></p>",
    ),
    q="<p>Executives at several building-materials firms keep fixing prices together although competition "
      "authorities impose heavy fines on cartels. Asked why, one says privately: «The chance that anyone finds out "
      "is tiny.»</p>"
      "<p>At which stage of cognitive moral development is this reasoning?</p>",
    alternativer=[
        R("Stage 1, obedience and punishment"),
        F("Stage 2, instrumental purpose and exchange",
          "Stage 2 is about a fair trade of favours. The reasoning here turns only on whether punishment will "
          "follow."),
        F("Stage 4, social accord and system maintenance",
          "Stage 4 means living up to what society expects. The executives break the rules society has set."),
        F("Stage 5, social contract and individual rights",
          "Stage 5 is guided by basic rights and the social contract. Nothing like that enters their reasoning."),
    ],
    kort="<p><b>Stage 1.</b> What counts is whether they will be punished. The lecturer used cartels that carry on "
         "because executives think they will not get caught as her example of stage 1 in business.</p>",
    full="<p><b>The ladder.</b> Kohlberg describes three levels of two stages each. At the pre-conventional level "
         "right is defined by rewards and punishment (stage 1) or by one's own interest in fair exchanges "
         "(stage 2). At the conventional level it is defined by peers (stage 3) or society (stage 4). At the "
         "post-conventional level it is defined by rights and the social contract (stage 5) or by universal "
         "principles (stage 6).</p>"
         "<p><b>What she said.</b> Stage 1 is common in small children, but the lecturer said it is also often seen "
         "in business. Her example was antitrust: cartels keep going even though they are fined heavily when "
         "discovered, potentially because executives think they will not get caught.</p>"
         "<p><b>Here.</b> The executives would stop only if punishment were likely. Right and wrong reduce to the "
         "risk of being caught: stage 1.</p>"
         "<p><b>The usual confusion.</b> Collusion looks like a deal between firms, so students pick stage 2. But "
         "the reason given is about avoiding punishment, not about a fair exchange.</p>"
         "<p><b>Remember:</b> «we won't get caught» is stage 1 reasoning, even in a boardroom.</p>",
)

statisk(
    "eti-l09", tema="etikk", type="paastand",
    hjelp=hjelp3(
        "This is about whistleblowing, which the lecture uses to illustrate one of the individual factors.",
        "Whistleblowing is an employee intentionally exposing perceived ethical or legal violations by the "
        "company. Ask which individual factor it shows and what the person risks by doing it.",
        "<p><b>Step 1: which factor?</b> Look at the list of individual factors for the one about acting on your "
        "principles.</p>"
        "<p><b>Step 2: what does the person risk?</b> And what do laws do about that?</p>",
    ),
    q="<p>An engineer discovers that her employer hides emissions test results from regulators. She reports it, "
      "knowing that it may end her career at the firm.</p>"
      "<p>Which statement matches how lecture 2 treats this kind of act?</p>",
    alternativer=[
        R("It shows personal integrity; such acts need legal protection"),
        F("It shows an external locus of control, since she lets the regulator decide what is right",
          "She acts on her own judgement against her own interest. That is not a belief that outside forces "
          "control events."),
        F("It is a situational factor, since the decision is caused by the firm's culture",
          "The lecture uses whistleblowing to illustrate an individual factor. She acts against her firm's "
          "culture."),
        F("It shows denial of injury, since she claims the hidden results harm no one",
          "Denial of injury is a tactic for excusing wrongdoing. She is exposing wrongdoing, not excusing it."),
    ],
    kort="<p><b>Personal integrity.</b> Whistleblowers act on their principles even at a cost to themselves. Because "
         "of that cost, laws such as Sarbanes-Oxley's anonymous reporting channels protect them.</p>",
    full="<p><b>The idea.</b> Personal integrity is one of the individual factors in Crane et al. (likely significant, "
         "but rarely included in models and tests). The lecture links it to whistleblowing: an employee "
         "intentionally exposing perceived ethical or legal violations by the company.</p>"
         "<p><b>What she said.</b> Whistleblowers tend to have high personal integrity: when they find the company "
         "doing something that hurts consumers or the public, they come out and tell the public, despite the harm "
         "to their own interests. Several countries have specific laws to protect whistleblowers and she "
         "asked students to check whether their own employers have such schemes. The Sarbanes-Oxley Act requires "
         "US-listed companies to provide anonymous reporting channels.</p>"
         "<p><b>Here.</b> The engineer exposes a violation at personal cost: integrity in action and the reason "
         "protection exists.</p>"
         "<p><b>The usual confusion.</b> Whistleblower schemes are also on the governance list in lecture 1. The "
         "act itself, in lecture 2, illustrates an individual factor.</p>"
         "<p><b>Remember:</b> whistleblowing shows integrity and needs protection to happen.</p>",
)

statisk(
    "eti-l10", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about how the lecturer explained Musk's decision with the situational factors in Crane et al.'s "
        "framework.",
        "Situational factors are either issue-related (moral intensity, moral framing) or context-related "
        "(rewards, authority, bureaucracy, work roles, organisational culture, national context). Individual "
        "factors belong to the person, such as values and integrity.",
        "<p><b>Step 1: is the explanation about Musk as a person, the issue itself or the setting?</b></p>"
        "<p><b>Step 2: find the matching category.</b></p>",
    ),
    q="<p>Explaining why Musk reopened the plant, the lecturer pointed to Tesla itself: a company that has always "
      "moved fast and wants to stay the industry leader, so it pushes to keep going.</p>"
      "<p>Into which category of Crane et al.'s framework does this explanation fall?</p>",
    alternativer=[
        R("A context-related situational factor: organisational culture"),
        F("An issue-related situational factor: moral intensity",
          "Moral intensity describes the issue, such as how large or immediate the harm is. Tesla's pace is a "
          "feature of the setting."),
        F("An individual factor: Musk's personal values",
          "The explanation is about the company he runs, not about the values he holds as a person."),
        F("A normative theory: ethical egoism applied to Tesla",
          "Normative theories judge whether the act was right. The question is what influenced it."),
    ],
    kort="<p><b>Organisational culture.</b> A fast-moving culture is part of the context in which the decision was "
         "made, so it is a context-related situational factor.</p>",
    full="<p><b>The framework.</b> Descriptive theories ask what influenced a decision. Crane et al. split the "
         "influences into individual factors (age, culture, values, integrity and more) and situational factors. "
         "The situational ones are issue-related (moral intensity, moral framing) or context-related (rewards, "
         "authority, bureaucracy, work roles, organisational culture, national context).</p>"
         "<p><b>What she said.</b> The lecturer applied several context factors to Musk. Work role: as CEO he wants "
         "to maximise shareholder value. Organisational culture: Tesla has always been fast moving and wants to keep "
         "its lead. National context: conspiracy theories and anti-lockdown sentiment at the time.</p>"
         "<p><b>Here.</b> Pointing to Tesla's culture explains the decision through the setting, not through Musk's "
         "own traits or the nature of the issue.</p>"
         "<p><b>The usual confusion.</b> Explanations that mention a person feel individual. Ask whether the factor "
         "would stay if you put someone else in the same job.</p>"
         "<p><b>Remember:</b> culture, roles, rewards and authority are the context; values and integrity are the "
         "person.</p>",
)

statisk(
    "eti-l11", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about the context-related situational factors in Crane et al.'s framework and one the lecturer "
        "explained with large institutions.",
        "Context-related factors: rewards, authority (orders from superiors), bureaucracy (standardised procedures "
        "that dilute responsibility), work roles, organisational culture and national context.",
        "<p><b>Step 1: did anyone order him to stay quiet?</b></p>"
        "<p><b>Step 2: what exactly makes him pass the problem on?</b> A reward, a boss, or a procedure?</p>",
    ),
    q="<p>A credit officer at a large bank notices that a loan client seems to be breaking its environmental permits. "
      "Senior managers like loans to move quickly. He approves his part of the "
      "file anyway: «My checklist covers cash flow and collateral. Permits are not on it and five more teams sign "
      "after me.»</p>"
      "<p>Which situational factor does this illustrate best?</p>",
    alternativer=[
        R("Bureaucracy"),
        F("Authority",
          "Managers want speed, but nobody ordered him to ignore the permits. His own reason is the checklist and "
          "the later sign-offs."),
        F("Organisational culture",
          "Nothing in the case describes shared norms among colleagues. The reason he gives is the procedure "
          "itself."),
        F("Moral framing",
          "Framing is about the language used to describe an issue. His reason is the structure of the process."),
    ],
    kort="<p><b>Bureaucracy.</b> Long standardised procedures let each employee assume someone else will decide, so "
         "nobody takes responsibility for the moral issue.</p>",
    full="<p><b>The idea.</b> Bureaucracy is one of the context-related situational factors. The lecturer explained "
         "it with large institutions: there are standardised processes you must follow through perhaps a hundred "
         "steps before a decision is made. Employees can then shy away from making any decision, because they do "
         "not need to; they just follow the procedure.</p>"
         "<p><b>Here.</b> The credit officer sees a problem but passes it down the line because his checklist "
         "leaves it out and later teams will sign. The procedure dilutes his sense of responsibility. The pressure "
         "for speed and the quiet colleagues are background; his own reason is the process.</p>"
         "<p><b>The usual confusion.</b> Authority also leads people to go along, but through an order: «a manager "
         "tells you to do something and you do it because you do not want to lose your job», as she put it. Rewards "
         "work through incentives and culture through shared norms. His stated reason is none of these, only the "
         "procedure.</p>"
         "<p><b>The evidence.</b> Crane et al. find strong support for rewards, authority and organisational "
         "culture and thinner support for bureaucracy.</p>"
         "<p><b>Remember:</b> bureaucracy lets everyone assume the process, not they, will decide.</p>",
)

statisk(
    "eti-l12", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about moral intensity (Jones 1991) and the factor the lecturer illustrated with harms that come "
        "soon versus in many years.",
        "Six factors: how large the harm is, how widely people agree it is wrong, how likely it is, how soon it "
        "comes, how close the victims are and how concentrated it is. Each changes how strongly an issue is perceived as a moral one.",
        "<p><b>Step 1: what differs between the two harms?</b> Size, likelihood, distance, spread or timing?</p>"
        "<p><b>Step 2: match the factor.</b></p>",
    ),
    q="<p>A chemicals firm's managers react at once to a leak that will poison a nearby river within weeks. They pay "
      "little attention to slow soil contamination at the same site, expected to damage local farmland in about "
      "twenty years. The two harms are of similar size and equally likely.</p>"
      "<p>Which moral intensity factor best explains the difference?</p>",
    alternativer=[
        R("Temporal immediacy"),
        F("Proximity",
          "Both harms hit the same local area. The difference lies elsewhere."),
        F("Magnitude of consequences",
          "The case says the harms are of similar size."),
        F("Probability of effect",
          "The case says both harms are equally likely."),
    ],
    kort="<p><b>Temporal immediacy.</b> A harm due within weeks feels more pressing than one twenty years away, so it "
         "is more readily seen as a moral issue.</p>",
    full="<p><b>The idea.</b> Jones (1991) says an issue's moral intensity varies with six factors. The more intense "
         "it is, the more likely people recognise it as a moral issue at all, which is the first stage of the "
         "decision model.</p>"
         "<p><b>What she said.</b> The lecturer gave an everyday example for each. Magnitude: polluting one city's "
         "water versus ten cities'. Probability: a cheap car technology that raises fatality risk by a small "
         "percentage may not sound bad. Temporal immediacy: an effect in twenty years versus one in a month, where "
         "the one-month effect draws more attention. Proximity: people in Bergen care less about harm in Oslo.</p>"
         "<p><b>Here.</b> Size, likelihood and place are the same. Only the timing differs, so temporal immediacy "
         "explains why one harm is acted on and the other is not.</p>"
         "<p><b>The usual confusion.</b> Proximity is about how close the affected people are to the decision "
         "maker, not how close in time the harm is.</p>"
         "<p><b>Remember:</b> harms far in the future score low on temporal immediacy; this is why climate harm "
         "feels morally weak.</p>",
)

statisk(
    "eti-l13", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about the rationalisation tactics in Crane et al.'s framework, which redescribe an act so it no "
        "longer looks wrong.",
        "The six tactics: denial of responsibility, denial of injury, denial of victim, social weighting, appeal "
        "to higher loyalties and metaphor of the ledger. One of them works by condemning the critics or by "
        "comparing oneself with others who are worse.",
        "<p><b>Step 1: whom does the speaker target?</b> The victims, the harm, himself, or the people criticising "
        "him?</p>"
        "<p><b>Step 2: match the tactic.</b></p>",
    ),
    q="<p>Criticised by environmental journalists, an airline's spokesperson says: «These journalists fly to every "
      "climate summit on the planet. Before they write about our emissions, they might count their own.»</p>"
      "<p>Which rationalisation tactic is this?</p>",
    alternativer=[
        R("Social weighting"),
        F("Denial of victim",
          "Denial of victim claims the injured party deserved it or chose it. The spokesperson attacks the critics, "
          "not any victims."),
        F("Denial of injury",
          "He does not claim that the emissions harm no one. He questions the critics' right to judge."),
        F("Metaphor of the ledger",
          "The ledger tactic claims that credit earned elsewhere excuses a lapse. He points to the critics' conduct, "
          "not to the airline's own good record."),
    ],
    kort="<p><b>Social weighting.</b> It condemns the condemners: the critics are told to look at themselves first. The other "
         "form is comparing oneself with others who are worse.</p>",
    full="<p><b>The tactic.</b> In Crane et al.'s table, social weighting moderates how bad an act looks in two "
         "ways: condemning the condemner (you have no right to criticise us) and selective social comparison "
         "(others are worse than we are). The lecturer read out both kinds of line in class.</p>"
         "<p><b>Here.</b> The spokesperson does not deny the emissions, the harm or the victims. He attacks the "
         "journalists' standing to criticise. That is condemning the condemner.</p>"
         "<p><b>What she stressed.</b> She showed the tactics not to give students lines to use if accused, but so "
         "that they are aware of them. Tactics like these are part of moral framing: they reframe an act so it no "
         "longer looks wrong.</p>"
         "<p><b>The usual confusion.</b> Denial of victim also shifts attention to other people, but to the injured "
         "party («they chose it»), not to the critics. The ledger also weighs one thing against another, but the "
         "speaker's own good deeds against his lapse.</p>"
         "<p><b>Remember:</b> «who are you to judge?» and «others are worse» are social weighting.</p>",
)

statisk(
    "eti-l14", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about the rationalisation tactics from lecture 2 and the one that plays down the harm itself.",
        "Denial of responsibility: I had no choice. Denial of injury: no one was really harmed, or it could have "
        "been worse. Denial of victim: they deserved it or chose it. Social weighting, appeal to higher loyalties "
        "and metaphor of the ledger complete the list.",
        "<p><b>Step 1: what does the statement deny?</b> That he chose, that there was harm, or that anyone was "
        "wronged?</p>"
        "<p><b>Step 2: match the tactic.</b></p>",
    ),
    q="<p>After a design fault in its scooters caused a series of falls, a manufacturer's head of product says: «A "
      "few riders had bruises and were back on their scooters within days. For a product we sell by the hundred "
      "thousand, that is a minor matter.»</p>"
      "<p>Which rationalisation tactic is this?</p>",
    alternativer=[
        R("Denial of injury"),
        F("Denial of responsibility",
          "He does not claim he had no choice or that someone else decided. He plays down the harm."),
        F("Denial of victim",
          "He does not say the riders deserved it or chose the risk."),
        F("Metaphor of the ledger",
          "The ledger tactic claims credit earned elsewhere entitles one to a lapse. He makes no such claim."),
    ],
    kort="<p><b>Denial of injury.</b> «A few bruises, a minor matter» plays down the harm so the fault no longer looks "
         "like real wrongdoing.</p>",
    full="<p><b>The tactic.</b> Crane et al. describe denial of injury as actors convinced that no one is really "
         "harmed by their actions, so the actions are not really wrong. Typical lines: «No one was really harmed» "
         "and «It could have been worse».</p>"
         "<p><b>What she said.</b> The lecturer gave a car example: a manufacturer using a cheaper technology that "
         "raises the risk of hurting people might say no one was hurt, so why couldn't it make that decision. That "
         "is denial of injury.</p>"
         "<p><b>Here.</b> The head of product admits the fault but minimises the harm: a few bruises, quickly "
         "healed, set against a large volume of sales.</p>"
         "<p><b>The usual confusion.</b> Denial of injury and denial of victim are easily mixed up. Injury denies "
         "the harm; victim admits the harm but blames the injured party. Responsibility admits both but says «I had "
         "no choice».</p>"
         "<p><b>Remember:</b> «no real harm done» is denial of injury.</p>",
)

statisk(
    "eti-l15", tema="etikk", type="tolkning",
    hjelp=hjelp3(
        "This is about Bénabou and Tirole's three economic views of CSR and the example the lecturer gave for one "
        "of them.",
        "Win-win: CSR pays for itself. Delegated philanthropy: stakeholders use the firm to act on their prosocial "
        "preferences. Insider-initiated corporate philanthropy: management spends other people's money on its own "
        "values. Ask whose values drive the spending.",
        "<p><b>Step 1: who wants this donation?</b> Customers, shareholders, the market or the CEO?</p>"
        "<p><b>Step 2: who pays?</b> Link that to the principal-agent problem.</p>",
    ),
    q="<p>The CEO of a listed retailer has a child with a disability. Without consulting shareholders, he starts "
      "large yearly donations in the company's name to charities for disabled children. There is no sign that "
      "customers or employees asked for it or that it helps sales.</p>"
      "<p>Which view of CSR does this fit and what problem does the lecture link it to?</p>",
    alternativer=[
        R("Insider-initiated corporate philanthropy, linked to the agency problem"),
        F("Delegated philanthropy, linked to stakeholders' prosocial preferences",
          "The case says customers and employees did not ask for it. The values driving it are the CEO's own."),
        F("Win-win, linked to long-run value maximisation",
          "There is no sign the donations pay off through reputation, staff or risk."),
        F("Insider-initiated corporate philanthropy, linked to moral muteness",
          "Moral muteness is about avoiding moral language. The problem here is spending shareholders' money on "
          "the manager's own values."),
    ],
    kort="<p><b>Insider-initiated philanthropy, an agency problem.</b> The CEO spends the owners' money on his own "
         "social preferences.</p>",
    full="<p><b>The views.</b> Bénabou and Tirole (2010) ask who wants the CSR and whose money pays for it. Win-win: "
         "CSR pays for itself through reputation, retention and lower risk. Delegated philanthropy: stakeholders "
         "use the firm as a vehicle for their prosocial preferences. Insider-initiated corporate philanthropy: "
         "management spends other people's money on its own values.</p>"
         "<p><b>Her example.</b> The lecturer connected the third view to the principal-agent problem with exactly "
         "this kind of case: a CEO with a disabled child who starts donating, in the company's name, to charities "
         "that help disabled children. The manager maximises his own social values through the company. She said "
         "it can be a good or a bad thing, to be discussed in lectures 4 and 5; the slide calls it an agency "
         "problem, not an ethical achievement.</p>"
         "<p><b>Here.</b> Nobody but the CEO asked for the donations and there is no business case.</p>"
         "<p><b>The usual confusion.</b> The same donation could be delegated philanthropy if shareholders wanted "
         "it. Ask whose values drive it.</p>"
         "<p><b>Remember:</b> CSR driven by the manager's own values is an agency problem.</p>",
)

# ===========================================================================
# EKSTERNALITETER: forelesning 3 (opptak 03)
# ===========================================================================
statisk(
    "ext-l01", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "This is about how to tell a production externality from a consumption externality, as the lecturer "
        "settled it in the Velsicol discussion.",
        "An externality is an effect on agents not involved in producing or consuming the good. Whether it is a "
        "production or a consumption externality depends on which activity the harm comes from.",
        "<p><b>Step 1: trace the harm back.</b> Which activity releases the pesticide into the water?</p>"
        "<p><b>Step 2: does demand change that?</b> Is the argument about why the good is made, or about where the "
        "harm arises?</p>",
    ),
    q="<p>Discussing the Velsicol case, where a chemical maker polluted drinking water with cancer-causing pesticides "
      "from its plant, a student argues: «Without customers buying the pesticide there would be no production. So "
      "this is really a consumption externality.»</p>"
      "<p>How did the lecturer settle the debate?</p>",
    alternativer=[
        R("A production externality, since the harm arises from making the product"),
        F("It is a consumption externality, since demand from buyers is what drives the output",
          "Demand drives every product. The classification looks at which activity causes the harm."),
        F("It is both, since every externality involves both a producer and a buyer",
          "The lecture's 2×2 puts each example in one cell. The pollution comes from one activity."),
        F("It is no longer an externality, since the lawsuit has internalised it",
          "The lawsuit is a way to internalise it. That does not change what kind of externality it was."),
    ],
    kort="<p><b>Production externality.</b> The lecturer said we classify by the root cause: the pollution comes from "
         "the firm producing the pesticide, so it sits in the production row.</p>",
    full="<p><b>The idea.</b> Lecture 3 sorts externalities in a 2×2: production or consumption, negative or "
         "positive. Pollution from a plant is the standard negative production externality; smoking is a negative "
         "consumption externality.</p>"
         "<p><b>What she said.</b> Some students in class debated this very point: if consumers did not buy, why "
         "would there be an externality? The lecturer answered that this is not how we identify it. We trace the "
         "externality back to its root cause. Here it comes from the production of the product by the company, so "
         "it is a production externality.</p>"
         "<p><b>Here.</b> The cancer-causing pesticide enters the water from Velsicol's plant. The people harmed "
         "neither make nor buy the product.</p>"
         "<p><b>The usual confusion.</b> Every good is made because someone buys it, so «demand causes it» would make "
         "everything a consumption externality. A consumption externality arises when the good is used, as with "
         "second-hand smoke.</p>"
         "<p><b>Remember:</b> classify an externality by the activity that causes the harm.</p>",
)

statisk(
    "ext-l02", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about the lecture's two-firm example and why a student in class called it a prisoner's dilemma.",
        "Option 1: revenue 100, own cost 20, imposes a cost of 10 on the other firm. Option 2: revenue 100, own cost "
        "25, no cost to anyone else. Each firm's profit depends on its own choice and on the other firm's.",
        "<p><b>Step 1: firm A's profit if it switches alone.</b> Subtract its own cost and the cost firm B still "
        "imposes on it.</p>"
        "<p><b>Step 2: compare with both polluting.</b> Then check whether polluting pays whatever the other does.</p>",
    ),
    q="<p>In lecture 3's two-firm example, both firms use option 1. Firm A wants to do the right thing and considers "
      "switching to option 2 on its own, while firm B keeps option 1.</p>"
      "<p>Which statement is correct?</p>",
    alternativer=[
        R("A earns 65, below the 70 when both pollute; polluting pays either way"),
        F("A's profit rises to 75, since a clean firm no longer bears any external cost",
          "Firm B still pollutes, so A keeps bearing the cost B imposes on it, on top of its own higher cost."),
        F("A's profit stays at 80, since the cost of 10 now falls only on firm B",
          "Switching raises A's own cost and does nothing about the cost B imposes on A."),
        F("A's profit falls to 65, but B must then follow, so both end up at 75",
          "Nothing forces B to switch. B earns more by staying on option 1, whatever A does."),
    ],
    kort="<p><b>65, below 70.</b> Alone, A pays its own cost of 25 and still bears B's 10: 100 − 25 − 10 = 65. "
         "Polluting is each firm's best choice whatever the other does, so both end up worse off than if both "
         "were clean.</p>",
    full="<p><b>The example.</b> Each firm chooses between option 1 (cost 20, plus a cost of 10 on the other firm) "
         "and option 2 (cost 25, no external cost). Both polluting gives each 100 − 20 − 10 = 70; both clean gives "
         "each 75.</p>"
         "<p><b>What was said in class.</b> A student framed it with game theory and the lecturer agreed: it is a "
         "prisoner's dilemma. Even if firm A wants to be the morally good firm, what if B does not follow? Then A "
         "bears a cost of 35 in total, which is value decreasing, so the equilibrium is that everyone chooses "
         "option 1.</p>"
         "<p><b>Here.</b> Switching alone gives A 100 − 25 − 10 = 65 instead of 70. If B were clean, A would earn 80 "
         "polluting against 75 clean. Polluting wins in both cases, so both pollute and society gets 140 instead "
         "of 150.</p>"
         "<p><b>The usual confusion.</b> Thinking that going clean removes your external costs. It removes the cost "
         "you impose, not the one imposed on you.</p>"
         "<p><b>Remember:</b> unilateral virtue does not pay here; internalisation must change everyone's "
         "incentives.</p>",
)

statisk(
    "ext-l03", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "This is about how the lecturer found the social optimum in each cell of the 2×2 by shifting one curve.",
        "A production externality shifts the supply (cost) side; a consumption externality shifts the demand "
        "(benefit) side. A negative externality means the true cost is higher or the true benefit lower; a positive "
        "one the reverse.",
        "<p><b>Step 1: production or consumption?</b> That tells you which curve moves.</p>"
        "<p><b>Step 2: positive or negative?</b> That tells you which way it moves and where the optimum lies.</p>",
    ),
    q="<p>During a pandemic, each person who gets vaccinated also lowers the chance that others are infected. People "
      "decide whether to get vaccinated by weighing only their own benefit and cost.</p>"
      "<p>Following the lecturer's diagrams, which statement is correct?</p>",
    alternativer=[
        R("Demand shifts up to include the benefit to others; too few get vaccinated"),
        F("The supply curve shifts up to include the external cost; the optimal quantity is below the market's",
          "That is the diagram for pollution, a negative production externality. Vaccines carry a benefit to "
          "others."),
        F("The demand curve shifts down to remove the private benefit; the optimal quantity is below the market's",
          "That is the smoking diagram, a negative consumption externality. Here the true benefit is larger, not "
          "smaller."),
        F("Supply shifts down as for research; the market ends up vaccinating more than is optimal",
          "Vaccines are a consumption externality, so the demand curve moves. A positive externality leaves the "
          "market producing too little."),
    ],
    kort="<p><b>Demand shifts up; too little is consumed.</b> Vaccination is a positive consumption externality, so "
         "the social benefit exceeds the private one and the social optimum lies to the right of the market.</p>",
    full="<p><b>The diagrams.</b> The lecturer went through all four cells of the 2×2. Pollution (negative "
         "production): supply shifts up to marginal societal cost, the optimum moves left. Smoking (negative "
         "consumption): demand shifts down, optimum to the left. Vaccines (positive consumption): demand shifts "
         "right or up, optimum to the right. R&amp;D (positive production): supply shifts down or right, optimum "
         "to the right.</p>"
         "<p><b>Here.</b> Getting vaccinated helps others by reducing the spread of the virus. The social benefit "
         "curve lies above private demand, so the socially optimal number of vaccinations is higher than the market "
         "outcome. The triangle between them is the welfare lost if too few get vaccinated.</p>"
         "<p><b>The usual confusion.</b> Learning only the pollution diagram and applying it everywhere. First ask "
         "which side, production or consumption, then which direction.</p>"
         "<p><b>Remember:</b> a positive externality means the market makes too little; a negative one, too "
         "much.</p>",
)

statisk(
    "ext-l04", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about why firms may do too little R&amp;D, which the lecturer explained with two effects from the "
        "research on innovation and competition.",
        "R&amp;D is a positive production externality: part of its benefit goes to others. One effect lets rivals "
        "learn from or copy the technology. The other lets rivals who adopt it take market share from the "
        "innovator.",
        "<p><b>Step 1: who else gains from the innovation?</b></p>"
        "<p><b>Step 2: what does that do to the innovator's incentive?</b></p>",
    ),
    q="<p>An electric-truck maker considers a costly research programme on batteries. Its managers worry that rivals "
      "will learn from the technology once it is out and then use it to win customers from them.</p>"
      "<p>Which statement matches the lecturer's explanation in lecture 3?</p>",
    alternativer=[
        R("Rivals free ride and take the innovator's share, so firms underinvest"),
        F("Spillovers make R&amp;D a negative externality, so the market tends to produce too much of it",
          "R&amp;D benefits others, which makes it a positive externality. The market produces too little of it."),
        F("Business stealing means the innovator steals rivals' customers, so firms overinvest in R&amp;D",
          "The direction is reversed. In the lecture, rivals who adopt the technology take share from the "
          "innovator."),
        F("Patents let the innovator keep most of the gain, so its R&amp;D sits close to the social optimum",
          "The lecturer named weak patent protection as a reason spillovers are large. The managers' worry is "
          "exactly a spillover, so the market outcome falls short."),
    ],
    kort="<p><b>Spillovers and business stealing cause underinvestment.</b> The innovator bears the cost but captures "
         "only part of the benefit, so the market does too little R&amp;D. Subsidies can help.</p>",
    full="<p><b>The idea.</b> R&amp;D is the lecture's example of a positive production externality: an innovation "
         "helps the whole industry and even other industries. Left to themselves, firms do too little of it.</p>"
         "<p><b>What she said.</b> The lecturer named two effects from the academic research. Technology spillover: "
         "when one firm invents a great technology, others can free ride and learn from it, especially where "
         "patent protection is weak. Business stealing: once competitors switch to the new technology, they can "
         "steal market share from the initial innovator. Together they make firms ask «why bother?».</p>"
         "<p><b>The remedy.</b> Government subsidies, which she tied to positive externalities and to technology "
         "uncertainty. Her other illustration: Tesla pushed the whole electric-car industry forward, a positive "
         "externality from innovation and competition.</p>"
         "<p><b>The usual confusion.</b> Reading business stealing as the innovator gaining. It is the innovator "
         "losing.</p>"
         "<p><b>Remember:</b> spillovers and business stealing leave R&amp;D below the social optimum.</p>",
)

statisk(
    "ext-l05", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "This is about the government tools for internalising externalities and how the lecturer matched them to "
        "different problems.",
        "Government tools: taxes, quotas, subsidies and awareness campaigns, plus outright bans at the strict end of "
        "the internalisation spectrum. Match the tool to how severe the harm is and to whether the externality is "
        "negative or positive.",
        "<p><b>Step 1: which problem is a benefit to others?</b> That one needs a different tool.</p>"
        "<p><b>Step 2: which harm is so severe the product should not be made at all?</b></p>",
    ),
    q="<p>A government faces three problems: (i) a pesticide that causes cancer is leaking into drinking water; "
      "(ii) factories emit large amounts of CO<sub>2</sub>; (iii) firms invest too little in research on clean "
      "technology.</p>"
      "<p>Which matching of tools fits the lecturer's discussion?</p>",
    alternativer=[
        R("(i) a ban, (ii) a carbon tax or quotas, (iii) subsidies"),
        F("(i) a tax on the pesticide, (ii) quotas, (iii) subsidies",
          "A tax suits harm that is less acute. For a carcinogen in drinking water the lecturer pointed to a strict "
          "ban on production."),
        F("(i) a ban, (ii) an awareness campaign, (iii) a tax on dirty technology",
          "A campaign alone is weak against large emissions, where she named taxes and quotas. Underinvestment in "
          "research is a positive externality, which calls for a reward."),
        F("(i) a tax on the pesticide, (ii) an awareness campaign, (iii) subsidies",
          "Both of the first two tools are too weak for the problems. A carcinogen calls for a ban; carbon for a "
          "price or a cap."),
    ],
    kort="<p><b>Ban, tax or quotas, subsidies.</b> Severe harm can justify a ban; carbon is handled with taxes and "
         "quotas; positive externalities such as research are encouraged with subsidies.</p>",
    full="<p><b>The idea.</b> The lecture lists government tools: taxes, quotas, subsidies and campaigns to raise "
         "awareness. At the strict end of Unerman et al.'s spectrum sits the legislative ban.</p>"
         "<p><b>What she said.</b> Discussing Velsicol, students proposed stopping the firm from producing the "
         "harmful product. The lecturer agreed a very strict law banning production can be effective. Taxes, she "
         "said, suit issues that are less acute than causing cancer, such as carbon emissions, where many countries "
         "use taxes and emission quotas. Subsidies are more about R&amp;D and positive production externalities.</p>"
         "<p><b>Here.</b> The carcinogen calls for a ban, CO<sub>2</sub> for a carbon price or quotas and "
         "underinvestment in clean research for subsidies.</p>"
         "<p><b>The usual confusion.</b> Treating all externalities as something to tax. A positive externality "
         "needs a reward, not a penalty.</p>"
         "<p><b>Remember:</b> tax or cap what is overproduced, subsidise what is underproduced and ban what is too "
         "dangerous.</p>",
)

statisk(
    "ext-l06", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "This is about the shareholder proposal on climate lobbying that the lecturer showed from Leippold, Sautner "
        "and Yu and what it illustrates.",
        "Five groups can push internalisation: government, civil society, investors (in investment and lending "
        "strategy and through engagement), corporates and consumers. Lobbying against climate policy is one of the "
        "political frictions that hold internalisation back.",
        "<p><b>Step 1: who acts in the case?</b></p>"
        "<p><b>Step 2: how do they act?</b> By selling, by voting, by regulating or by buying?</p>",
    ),
    q="<p>An asset manager files a proposal at a US utility's annual meeting asking for a report on its climate "
      "lobbying. The proposal argues that corporate lobbying inconsistent with the Paris Agreement presents "
      "increasingly material risks to companies and their shareholders.</p>"
      "<p>What does this illustrate in lecture 3's terms?</p>",
    alternativer=[
        R("Investor engagement pushing the firm to internalise"),
        F("Government internalisation through a mandatory tax on lobbying",
          "The proposal comes from an investor at an annual meeting. No government is involved."),
        F("Greenwashing, since the asset manager wants the firm to look greener than it is",
          "The proposal asks for disclosure of the lobbying. It works against hiding information, not for it."),
        F("Territoriality of jurisdiction, since the utility can move its lobbying abroad",
          "Territoriality is about shifting production to weaker regimes. The case is about shareholder pressure."),
    ],
    kort="<p><b>Investor engagement.</b> Large active shareholders can file proposals that push managers to recognise "
         "climate risks and stop lobbying against climate policy.</p>",
    full="<p><b>The idea.</b> Investors are one of the five groups that can push internalisation: by building "
         "externalities into investment and lending and by engaging with companies. Lobbying is part of the third "
         "limitation, political frictions: Leippold, Sautner and Yu (2024) find that firms on average spend more on "
         "anti-climate than on pro-climate lobbying.</p>"
         "<p><b>What she said.</b> The lecturer promised an example of what large active investors can do, then "
         "showed a shareholder proposal from that paper. Shareholders argued that lobbying inconsistent with the "
         "Paris Agreement presents increasingly material risks to the company and its shareholders. They were "
         "urging managers to recognise the risks of climate change and internalise them in daily operations.</p>"
         "<p><b>Here.</b> An asset manager uses its voice as a shareholder. That is engagement, aimed at a "
         "limitation of internalisation.</p>"
         "<p><b>The usual confusion.</b> Investors can also simply avoid such firms. Engagement means staying in and "
         "pushing for change.</p>"
         "<p><b>Remember:</b> shareholder proposals are investors' engagement channel for internalisation.</p>",
)

statisk(
    "ext-l07", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about quantifying the social cost of an externality, which students raised in the Velsicol "
        "discussion.",
        "To internalise or to price an externality, someone must put a number on the harm. Any proxy captures only "
        "the part of the harm that leaves a measurable trace.",
        "<p><b>Step 1: what does the proxy record?</b></p>"
        "<p><b>Step 2: which harm leaves no bill?</b> Does that push the estimate up or down?</p>",
    ),
    q="<p>To estimate the social cost of Velsicol's water pollution, an analyst adds up the medical bills and "
      "insurance claims of people living near the plant.</p>"
      "<p>Which limitation of this measure did the lecturer point out in class?</p>",
    alternativer=[
        R("It misses untreated harm such as lower quality of life, so it understates"),
        F("It overstates the cost, since medical bills include treatment that people would have needed anyway",
          "The lecturer's concern went the other way: harm that never shows up as a bill."),
        F("It double counts, since medical bills and insurance claims cover the same treatment",
          "Overlap can be removed from the sum. The lecturer's concern was harm that never shows up as a bill."),
        F("It measures private cost, since the victims pay their own medical bills",
          "Costs borne by people outside the firm are exactly the external cost. The gap is harm that is never "
          "billed."),
    ],
    kort="<p><b>It understates.</b> Bills capture treated illness, but some people suffer milder or not yet diagnosed "
         "harm, such as a lower quality of life, that never shows up as a bill.</p>",
    full="<p><b>The idea.</b> Before an externality can be internalised or valued with the integrated value approach, "
         "the harm needs a number. The lecturer agreed it is very difficult to measure.</p>"
         "<p><b>What was said in class.</b> Students suggested using health bills and the lecturer called that a "
         "great shout: bills collected from insurance companies give a rough number. But she added that it may not "
         "be perfect. Some people may suffer only mildly or have not developed cancer or a serious illness yet, but "
         "their quality of life has been reduced without their noticing.</p>"
         "<p><b>Here.</b> Adding up bills captures only the harm that has led to treatment. The rest is left out, so "
         "the estimate is a lower bound.</p>"
         "<p><b>Why it matters.</b> Students also named measurement as a limitation of internalisation itself: if the "
         "harm is hard to quantify, policymakers struggle to set the right tax.</p>"
         "<p><b>Remember:</b> measured costs are a floor; much of an externality's harm leaves no bill.</p>",
)

statisk(
    "ext-l08", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about how the lecturer suggested combining scenario analysis with a valuation.",
        "Scenario analysis: determine the key uncertainties, elaborate scenarios, present them and weigh the "
        "probability of each. A DCF values the firm from its expected cash flows. Ask how the two fit together.",
        "<p><b>Step 1: what does each scenario change?</b> The cash flows in the DCF.</p>"
        "<p><b>Step 2: how are the scenarios combined?</b> One scenario, an average or a weighted average?</p>",
    ),
    q="<p>An analyst values a manufacturer under three climate scenarios: severe warming, moderate warming and no "
      "warming. She has assigned each scenario a probability.</p>"
      "<p>How did the lecturer suggest combining scenario analysis with the valuation?</p>",
    alternativer=[
        R("Run a DCF in each scenario and weight the three values by the scenario probabilities"),
        F("Value the firm in the most likely scenario and treat the others as a sensitivity check",
          "Dropping scenarios throws away the very information scenario analysis is meant to bring in."),
        F("Value the firm in the severe scenario, since that is where the climate risk shows up",
          "Looking only at the drastic case is stress testing, the other tool the lecture names."),
        F("Take a simple average of the three values, since climate probabilities are hard to pin down",
          "Weighing the probability of each scenario is the last step of scenario analysis in the lecture."),
    ],
    kort="<p><b>A probability-weighted DCF.</b> Each scenario gives its own cash flows and value; the probabilities "
         "weight them into one valuation.</p>",
    full="<p><b>The idea.</b> Lecture 3 gives two tools for the uncertainty about internalisation. Scenario analysis: "
         "determine the most important uncertainties, elaborate scenarios, present them and weigh the probability "
         "of each. Stress testing: ask what happens if everything goes wrong.</p>"
         "<p><b>What she said.</b> The lecturer called scenario analysis one of the most important things in the "
         "course and explained why: it can be combined with DCF. You set up scenarios, for example a large "
         "temperature rise, a moderate one and none, give each a probability, do the DCF in each scenario and use "
         "the weights to get the firm's value.</p>"
         "<p><b>Here.</b> The analyst already has scenarios and probabilities. The last step is to value the firm in "
         "each and weight the results.</p>"
         "<p><b>The usual confusion.</b> Mixing scenario analysis and stress testing. Scenario analysis weighs "
         "several futures; a stress test asks only whether the firm survives the drastic one.</p>"
         "<p><b>Remember:</b> scenario analysis plus DCF gives a probability-weighted value.</p>",
)

statisk(
    "ext-l09", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "This is about the climate scenarios of the Network for Greening the Financial System (NGFS) and the "
        "Bank of England chart shown in lecture 3.",
        "Physical risk comes from climate and weather events and grows with warming. Transition risk comes from "
        "the adjustment to a low-carbon economy: policy, technology and preferences. NGFS groups its scenarios as "
        "orderly, disorderly and hot house world.",
        "<p><b>Step 1: how much warming does each world bring?</b></p>"
        "<p><b>Step 2: how much policy and technology change does each require?</b></p>",
    ),
    q="<p>A bank compares two NGFS scenarios for its loan book: an orderly path that reaches net zero around 2050 and "
      "a hot house world where only current policies are kept.</p>"
      "<p>Which statement matches how the lecturer explained the two?</p>",
    alternativer=[
        R("Orderly: low physical risk but real transition risk. Hot house: high physical risk, little transition"),
        F("Orderly: high physical and high transition risk. Hot house: low risk on both, since nothing changes",
          "Keeping current policies leads to more warming, so physical risk is high in the hot house world."),
        F("Orderly: high physical risk, little transition risk. Hot house: low physical risk, high transition risk",
          "The pattern is reversed. Strict policy limits warming but forces firms to adjust."),
        F("Both carry similar risks, since NGFS scenarios differ mainly in their carbon price path",
          "The scenarios differ in warming and in how much policy and technology must change, so their risk mixes "
          "differ."),
    ],
    kort="<p><b>A trade-off.</b> Less warming means low physical risk but more transition risk from policy and "
         "technology change. A hot house world brings little transition risk and high physical risk.</p>",
    full="<p><b>The idea.</b> The lecturer showed a Bank of England (2018) chart: the higher the future temperature, "
         "the higher the physical risks firms face; the lower the temperature increase, the higher the transition "
         "risks. Low warming usually means policy has done a great job, so firms must adjust their strategies to "
         "meet strict requirements.</p>"
         "<p><b>NGFS.</b> She then used the NGFS scenarios: orderly, disorderly and hot house world. Orderly is the "
         "ideal case, net zero 2050 with warming around 1.5 degrees: physical risk low, but firms face technology "
         "change and policy reaction. Hot house world keeps current policy: little transition risk, since policy "
         "does not change, but high physical risk in a hotter world.</p>"
         "<p><b>Here.</b> The bank faces mainly transition risk in the orderly case and mainly physical risk in the "
         "hot house case.</p>"
         "<p><b>The usual confusion.</b> Thinking a do-nothing world is low risk. It only swaps one risk for the "
         "other.</p>"
         "<p><b>Remember:</b> physical and transition risk trade off against each other across scenarios.</p>",
)

statisk(
    "ext-l10", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "This is about the NGFS chart in lecture 3 that traces climate risks through the economy to financial "
        "risks.",
        "Climate risks (physical and transition) pass through micro and macro channels to financial risks: credit "
        "risk (defaults, collateral depreciation), market risk (repricing of assets), underwriting risk (insured "
        "losses), operational risk (supply chain disruption) and liquidity risk.",
        "<p><b>Step 1: what is damaged?</b> And what role does that asset play for the bank?</p>"
        "<p><b>Step 2: which financial risk follows?</b></p>",
    ),
    q="<p>Severe floods damage thousands of homes in a coastal region. Many of the homes serve as collateral for a "
      "local bank's mortgages and their value falls.</p>"
      "<p>In the chart the lecturer showed, which financial risk does this create for the bank?</p>",
    alternativer=[
        R("Credit risk, through collateral depreciation and possible defaults by households"),
        F("Underwriting risk, through higher insured losses",
          "Underwriting risk is the insurer's risk of paying more claims. The bank is a lender here."),
        F("Transition risk, since the floods come from a change in climate policy",
          "Floods are an acute physical risk. Transition risk is a climate risk, not one of the financial risks in "
          "the chart."),
        F("Operational risk, through disruption of the bank's supply chain",
          "Nothing in the case disrupts the bank's operations. The hit is to the value behind its loans."),
    ],
    kort="<p><b>Credit risk.</b> A physical risk (flood) damages property; for a lender that means collateral "
         "depreciation and defaults.</p>",
    full="<p><b>The chart.</b> The NGFS chart in lecture 3 starts with climate risks, transition and physical (acute, "
         "such as floods and chronic, such as rising temperatures). They pass through economic channels. Micro: "
         "property damage and business disruption for firms, loss of income and property damage for households. "
         "Macro: capital depreciation and increased investment. They end as financial risks: credit, market, "
         "underwriting, operational and liquidity risk.</p>"
         "<p><b>What she said.</b> The lecturer walked through the channels and linked them to financial risks, "
         "noting that underwriting risk is especially an issue for insurers, as it gets harder for people to get "
         "damage covered.</p>"
         "<p><b>Here.</b> A flood is a physical risk. The homes lose value and some owners may default. For the bank "
         "that is credit risk, through defaults and collateral depreciation.</p>"
         "<p><b>The usual confusion.</b> Putting the climate risk label on the financial risk. Physical and "
         "transition risk are the causes; credit, market and underwriting risk are how they hit financial "
         "institutions.</p>"
         "<p><b>Remember:</b> for a lender, physical damage to collateral becomes credit risk.</p>",
)

statisk(
    "ext-l11", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about the peer comparison in the Air France-KLM case: carbon emissions relative to sales across "
        "airlines.",
        "A carbon-intensity ratio divides emissions by sales. Ask what, besides cleaner operations, can make one "
        "airline's ratio lower than another's and what the case says about the available data.",
        "<p><b>Step 1: what can lower emissions per unit of sales?</b> Think of the numerator and the "
        "denominator.</p>"
        "<p><b>Step 2: can the data tell these apart?</b></p>",
    ),
    q="<p>In the Air France-KLM case, the lecturer showed carbon emissions relative to sales for AFK and its peers. "
      "AFK looked worse than one rival and better than another.</p>"
      "<p>What does the case material warn about such a comparison?</p>",
    alternativer=[
        R("Differences may reflect flight mix, measurement or pricing power, not only efficiency"),
        F("A lower ratio points to higher carbon efficiency, since sales track the number of flights",
          "Sales depend on fares and route mix too. A higher fare raises sales without changing emissions."),
        F("The ratio flatters airlines, since scope 1 and 2 leave out the fuel burned in flight",
          "Fuel burned in the airline's own aircraft is a direct, scope 1 emission. The warning in the case is "
          "about comparability."),
        F("The ranking is reliable once all peers report under the same emissions standard",
          "A common standard helps with measurement, but flight mix and pricing power still differ between "
          "airlines."),
    ],
    kort="<p><b>The ratio is hard to read.</b> Lower emissions per unit of sales may reflect efficiency, but also "
         "short-haul versus long-haul flights, measurement or the ability to charge high prices. The data cannot "
         "tell.</p>",
    full="<p><b>The case.</b> Air France-KLM's large externality is its environmental impact. Before pricing it, the "
         "case compares the airline with peers using carbon emissions relative to sales, from Bloomberg and the "
         "authors' analysis.</p>"
         "<p><b>What she showed.</b> The lecturer pointed out that AFK did worse than some peers and better than "
         "others on this chart, but still aimed to improve. The case material adds a warning: data availability is "
         "limited and so is comparability. A difference in carbon intensity of sales might reflect a genuine "
         "difference in efficiency, but it might also come from the type of flights (short haul versus long haul), "
         "from measurement or from the ability to charge high prices.</p>"
         "<p><b>Here.</b> A ranking on this ratio cannot by itself tell you who flies cleaner.</p>"
         "<p><b>The usual confusion.</b> Reading a ratio as a pure efficiency measure. The denominator, sales, moves "
         "with prices, so a premium airline can look cleaner without being so.</p>"
         "<p><b>Remember:</b> peer data on carbon intensity are incomplete and hard to compare.</p>",
)

statisk(
    "ext-l12", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about pass-on in the Air France-KLM case: how much of a carbon charge an airline can shift to "
        "customers.",
        "The carbon charge is carbon price times emissions. The hit to EBIT is the charge times one minus the "
        "pass-on rate. Pass-on depends on how price competitive the industry is.",
        "<p><b>Step 1: what does the student assume about pass-on?</b></p>"
        "<p><b>Step 2: is that assumption realistic for airlines?</b> What happens to EBIT if it fails?</p>",
    ),
    q="<p>In class a student argued that a carbon tax would not really hurt airlines: «They will simply pass the cost "
      "on to their customers.»</p>"
      "<p>How does the Air France-KLM case treat this argument?</p>",
    alternativer=[
        R("It is one scenario; pass-on shrinks the EBIT hit but is likely low here"),
        F("It is the base case: in a competitive market airlines pass on most of the charge",
          "The case argues the opposite: in a price-competitive industry pass-on is likely low."),
        F("It misses the point: pass-on changes revenue, while the case measures the hit to emissions",
          "The case measures the hit to EBIT, which falls as the pass-on rate rises."),
        F("It is backwards: passing on the charge increases the hit to EBIT",
          "Passing on the charge shifts it to customers. That lowers the hit to EBIT."),
    ],
    kort="<p><b>Pass-on is a scenario, not a given.</b> The EBIT hit equals the charge times one minus the pass-on "
         "rate and in a price-competitive industry like airlines pass-on is likely low.</p>",
    full="<p><b>The case.</b> AFK's 2017 scope 1 and 2 emissions were 32.7 million tonnes. At EUR 100 per tonne the "
         "charge is about EUR 3.3 billion, more than twice EBIT. How much of that hits EBIT depends on the pass-on "
         "rate: zero pass-on means the full hit, full pass-on means none.</p>"
         "<p><b>What was said in class.</b> The lecturer recalled students saying that one limitation of "
         "internalisation is that companies will simply pass a tax on to consumers. But, she said, that is not the "
         "point here: the case looks at different scenarios for how much can be passed on and with no pass-on AFK "
         "suffers a huge loss. She also noted that ESG-aware consumers may simply choose not to fly with an airline, "
         "which is one reason AFK wants to improve.</p>"
         "<p><b>Here.</b> The student assumes full pass-on. The case treats that as one end of a range and the "
         "manual adds that pass-on is likely low in a price-competitive industry.</p>"
         "<p><b>Remember:</b> the EBIT hit is the charge times one minus pass-on.</p>",
)

statisk(
    "ext-l13", tema="eksternaliteter", type="tolkning",
    hjelp=hjelp3(
        "This is about the three sources of uncertainty about when and how hard an externality will be "
        "internalised.",
        "Lecture 3 names three: technology, policy and what consumers do and want. Match the case to the source "
        "whose outcome the firm cannot predict.",
        "<p><b>Step 1: what is the firm unsure about?</b> A law, an invention or what households will do?</p>"
        "<p><b>Step 2: match the source.</b></p>",
    ),
    q="<p>A maker of heat pumps cannot tell how fast its market will grow. Surveys show that many households would "
      "like greener heating but say they cannot afford it and some care more about social issues than about the "
      "environment.</p>"
      "<p>Which source of uncertainty from lecture 3 is this?</p>",
    alternativer=[
        R("Consumer behaviour and preferences"),
        F("Technology",
          "The heat pumps exist and work. The doubt is about whether households will buy them."),
        F("Policy",
          "No law or tax is in question in the case. The doubt comes from households."),
        F("Territoriality of jurisdiction",
          "That is one of the limitations of internalisation, not one of the three sources of uncertainty."),
    ],
    kort="<p><b>Consumer behaviour and preferences.</b> The lecturer noted consumers may not be able to afford "
         "ESG-friendly products and some prioritise S over E.</p>",
    full="<p><b>The idea.</b> Nobody knows when or how hard an externality will be internalised. Lecture 3 names three "
         "sources of uncertainty: technology, policy and consumer behaviour and preferences.</p>"
         "<p><b>What she said.</b> Technology: sometimes it is simply not there yet and subsidies can ease firms' "
         "worries about spillovers and business stealing. Policy: managers cannot tell how environmental policy "
         "will change, which makes strategy hard to set. Consumer behaviour: consumers may be limited by "
         "their budget and simply unable to afford ESG-friendly products and preferences differ, with some putting "
         "E first and others S, which she called completely fine.</p>"
         "<p><b>Here.</b> Both reasons in the case, budgets and differing priorities, are about consumers.</p>"
         "<p><b>The usual confusion.</b> The limitations of internalisation (territoriality, greenwashing, political "
         "frictions) are a different list from the sources of uncertainty.</p>"
         "<p><b>Remember:</b> technology, policy and consumers are the three sources of uncertainty.</p>",
)

statisk(
    "ext-l14", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about how the EU Emissions Trading System works, which the lecturer explained before discussing "
        "the limitations of internalisation.",
        "The EU ETS is a cap and trade system. The cap is a limit on total greenhouse gas emissions from the "
        "installations it covers. Ask what happens to the cap over time and what firms can do with allowances.",
        "<p><b>Step 1: what happens to the cap over the years?</b></p>"
        "<p><b>Step 2: what can a firm do with allowances it does not need?</b></p>",
    ),
    q="<p>Which statement about the EU Emissions Trading System matches the lecturer's explanation?</p>",
    alternativer=[
        R("The cap falls each year and firms can sell spare allowances"),
        F("Firms pay a tax per tonne that rises each year, while total emissions are left open",
          "That describes a rising carbon tax. The ETS caps the total quantity and lets the price form in trading."),
        F("The cap stays fixed while the regulator lowers the allowance price each year",
          "It is the cap that is lowered over time. The price comes from trading between firms."),
        F("The cap falls each year, but spare allowances go back to the regulator",
          "Spare allowances can be sold to firms that struggle to meet the cap. That trading is the point."),
    ],
    kort="<p><b>Cap and trade.</b> Total emissions are capped and the cap is reduced each year. Firms that cut more "
         "can sell their spare allowances to firms that struggle.</p>",
    full="<p><b>The system.</b> The lecturer explained the EU ETS as a cap and trade system. All firms covered are "
         "capped on carbon emissions and the cap is reduced gradually each year so that total EU emissions fall "
         "over time. A firm with allowances it does not need can sell them; firms struggling to meet the cap can buy "
         "from firms doing a better job.</p>"
         "<p><b>The limitation she drew from it.</b> She then asked: if you are purely profit driven and run a "
         "company in the EU, how do you respond? You can relocate outside the EU or outsource production to places "
         "with weaker environmental policy. That is territoriality of jurisdiction, shown for California's "
         "cap-and-trade programme by Bartram, Hou and Kim (2022).</p>"
         "<p><b>The usual confusion.</b> Mixing a carbon tax (fixed price, quantity free) with cap and trade (fixed "
         "quantity, price set by trading).</p>"
         "<p><b>Remember:</b> the ETS caps the quantity, cuts the cap each year and lets the price come from "
         "trading.</p>",
)

statisk(
    "ext-l15", tema="eksternaliteter", type="paastand",
    hjelp=hjelp3(
        "This is about the supply and demand diagram for a negative production externality and what internalisation "
        "means in it.",
        "The market settles where demand meets marginal production cost. The social optimum is where demand meets "
        "marginal societal cost, which lies above it. Every unit between the two quantities costs society more than "
        "buyers value it.",
        "<p><b>Step 1: what does the triangle between the two quantities measure?</b></p>"
        "<p><b>Step 2: what does internalisation do to the market outcome?</b></p>",
    ),
    q="<p>In lecture 3's diagram of a negative production externality, a triangle lies between the marginal societal "
      "cost curve, the demand curve and the two quantities Q<sub>so</sub> and Q<sub>e</sub>. A student asked the "
      "lecturer what internalising the externality means in this diagram.</p>"
      "<p>Which answer fits?</p>",
    alternativer=[
        R("Welfare lost to overproduction; internalising moves output to Q<sub>so</sub>"),
        F("The triangle is the polluter's extra profit; internalising transfers it to consumers",
          "The triangle is a loss to society, not a profit. Internalising removes the loss rather than moving it."),
        F("The triangle is the tax revenue; internalising means collecting it",
          "A tax is one way to internalise, but the triangle measures lost welfare, not revenue."),
        F("The triangle is the welfare lost to underproduction; internalising moves the market to Q<sub>e</sub>",
          "A negative externality makes the market produce too much. Q<sub>e</sub> is the market outcome you move "
          "away from."),
    ],
    kort="<p><b>Deadweight loss, removed by internalising.</b> The triangle is the welfare lost because the market "
         "produces too much. Internalisation means trying to shrink it by moving to the socially optimal "
         "equilibrium.</p>",
    full="<p><b>The diagram.</b> Supply is the marginal production cost. With a negative production externality the "
         "marginal societal cost lies above it, because the cost includes harm to others, such as Velsicol's cancer "
         "cases. The market settles at Q<sub>e</sub>; the social optimum is at the smaller Q<sub>so</sub>.</p>"
         "<p><b>What she said.</b> Incorporating the social cost moves the supply curve up and the equilibrium moves "
         "to the left. The triangle is the deadweight loss, or welfare loss, caused by the externality. When a "
         "student asked what internalising means, the lecturer answered: how we try to minimise this deadweight "
         "loss and move to the socially optimal equilibrium.</p>"
         "<p><b>Here.</b> Every unit between Q<sub>so</sub> and Q<sub>e</sub> costs society more than buyers value "
         "it. Internalising removes those units.</p>"
         "<p><b>The usual confusion.</b> Reading the triangle as someone's gain or as tax revenue. It is pure loss "
         "to society.</p>"
         "<p><b>Remember:</b> internalisation shrinks the deadweight loss by moving the market to the social "
         "optimum.</p>",
)
